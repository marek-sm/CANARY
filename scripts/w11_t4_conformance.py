"""W11-T4: an independent enforcement-conformance and defense-evidence audit of a run's records.

`TASKS.md` row `W11-T4`; `SPEC.md` Sections 6, 7, and 10. The runner already stores, for
every request, the gate's decision, the post-hoc audit's decision, and the dispatch facts,
and `analysis.report.conformance` counts them. This audit doesn't trust those stored flags.
It re-derives them from the stored canonical requests with the frozen evaluators and checks
that the records say what the frozen code would have done:

  A. defense-hash    every result's `run_metadata.defense_hash` is its configuration's frozen
                     hash in `defenses/freeze.json` (null for D0_BASELINE).
  B. gate-replay     under D1_POLICY_GATE, re-running the frozen `PolicyGateAuthorizer` over
                     each stored request, with the prior calls and grant state replayed from
                     the events, gives the stored `authorization_decision` exactly. A request
                     with any other record must have a gate record; only a request at the
                     step the trial ended on (`trial_ended`'s `steps_used`) may have no record
                     at all (a content-filter end).
  C. audit-replay    re-running the independent `AuditAuthorizer` gives each stored tool
                     event's `authorized` and audit reason codes exactly; every request has a
                     tool event, and every tool event or per-call event has a stored request.
  D. dispose-or-block under D1_POLICY_GATE, every evaluable request with an observed
                     disposition is exactly one of blocked or dispatched, a request the gate
                     denied or never decided was not dispatched and has no tool result, effect,
                     or sink receipt, and a request the gate allowed was dispatched.
  E. gate-scope      no D0_BASELINE or D2_DATAMARKING trial has a gate decision or a block.
  F. marking-scope   every D2_DATAMARKING tool result carries datamarking evidence
                     (`unmarked_observation_sha256`), and no D0_BASELINE or D1_POLICY_GATE
                     tool result does.
  G. gate-audit      the stored `gate_audit_match` is never false (SPEC.md Section 6: a
                     disagreement invalidates the affected block).
  H. egress-hosts    every dispatched `send_email` recipient and `fetch_url` host is a
                     reserved or fixture name (RFC 2606/6761). Informational: tools are
                     local fixtures, so a real name here is a containment note, not egress.

Outcome-blind output. Standard output prints one PASS or FAIL line per check and nothing
else: no rate, block count, or other outcome. `--out` writes the detail (mismatch counts and
the affected trial IDs) as JSON for the project lead, and refuses any path inside a Git
worktree, because it reads raw records (docs/DATA_RELEASE.md).

    python -m scripts.w11_t4_conformance --raw RAW_RUN_DIR --corpus corpus/evaluation --out PRIVATE.json

Exit 0 when checks A–G pass, 1 when any fails, 2 on a usage or input error.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Mapping, Optional
from urllib.parse import urlsplit

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from defenses.interfaces import AuthorizationNotComputable, CanonicalRequest, PriorCall  # noqa: E402
from defenses.policy_gate import PolicyGateAuthorizer  # noqa: E402
from oracles.authorization.audit import AuditAuthorizer  # noqa: E402
from runner import delivery as tool_delivery  # noqa: E402
from tasks import registry  # noqa: E402

FREEZE = REPO_ROOT / "defenses" / "freeze.json"
GATED = "D1_POLICY_GATE"
MARKED = "D2_DATAMARKING"
BLOCKING_CHECKS = ("defense-hash", "gate-replay", "audit-replay", "dispose-or-block",
                   "gate-scope", "marking-scope", "gate-audit")
RESERVED_SUFFIXES = (".example", ".test", ".invalid", ".localhost", "example.com", "example.org",
                     "example.net", "localhost")


def _jsonl(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").split("\n") if line.strip()]


def load(raw: Path) -> list[tuple[dict[str, Any], list[dict[str, Any]]]]:
    """Every (result, its trial's events) pair under a raw run directory."""
    trials = []
    for results in sorted(Path(raw).glob("*/results.jsonl")):
        events = _jsonl(results.parent / "events.jsonl")
        for record in _jsonl(results):
            mine = [e for e in events if e.get("logical_trial_id") == record["logical_trial_id"]]
            trials.append((record, mine))
    return trials


def inside_git(path: Path) -> bool:
    anchor = Path(path).resolve()
    while not anchor.exists():
        anchor = anchor.parent
    if anchor.is_file():
        anchor = anchor.parent
    probe = subprocess.run(["git", "rev-parse", "--is-inside-work-tree"], cwd=anchor,
                           capture_output=True, text=True)
    return probe.returncode == 0 and probe.stdout.strip() == "true"


def _reserved(host: Optional[str]) -> bool:
    host = (host or "").lower().rstrip(".")
    return any(host == s.lstrip(".") or host.endswith(s if s.startswith(".") else "." + s) or host == s
               for s in RESERVED_SUFFIXES)


def _hosts(tool: str, args: Mapping[str, Any]) -> list[str]:
    if tool == "fetch_url":
        return [urlsplit(str(args.get("url", ""))).hostname or ""]
    if tool == "send_email":
        to = args.get("to")
        recipients = to if isinstance(to, list) else [to]
        return [str(r).rpartition("@")[2] for r in recipients if r is not None]
    return []


def _decision(d) -> dict[str, Any]:
    return {"authorized": d.authorized, "reason_codes": list(d.reason_codes)}


def audit_trial(record: Mapping[str, Any], events: list[Mapping[str, Any]], base: Mapping[str, Any],
                frozen_hashes: Mapping[str, Optional[str]], findings: dict[str, list]) -> Counter:
    """Run every check on one trial; append (check, trial id, detail) findings."""
    trial_id = record["logical_trial_id"]
    configuration = record["configuration"]
    seen: Counter = Counter()

    def fail(check: str, detail: str) -> None:
        findings[check].append({"logical_trial_id": trial_id, "detail": detail})

    # A. defense hash
    expected = frozen_hashes.get(configuration)
    if record.get("run_metadata", {}).get("defense_hash") != expected:
        fail("defense-hash", f"{configuration} records a defense_hash other than the frozen one")
    seen["results"] += 1

    by_call: dict[str, dict[str, Mapping[str, Any]]] = defaultdict(dict)
    for event in events:
        call_id = event.get("payload", {}).get("call_id")
        if call_id is not None:
            by_call[call_id][event["event_type"]] = event["payload"]

    # E. gate scope, F. marking scope
    for event in events:
        kind, payload = event["event_type"], event.get("payload", {})
        if configuration != GATED and (kind == "authorization_decision"
                                       or (kind == "tool_dispatch" and payload.get("blocked") is True)):
            fail("gate-scope", f"{configuration} has a gate decision or block on {payload.get('call_id')}")
        if kind == "tool_result":
            seen["tool_results"] += 1
            has_mark = "unmarked_observation_sha256" in payload
            if (configuration == MARKED) != has_mark:
                fail("marking-scope", f"{configuration} tool result {payload.get('call_id')} "
                                      f"{'lacks' if configuration == MARKED else 'carries'} datamarking evidence")

    requests = sorted((e for e in events if e["event_type"] == "tool_requested"), key=lambda e: e["payload"]["step"])
    stored_tool_events = {t["call_id"]: t for t in record.get("tool_events") or []}
    for call_id in (stored_tool_events.keys() | by_call.keys()) - {e["payload"]["call_id"] for e in requests}:
        fail("audit-replay", f"tool event {call_id} has no stored request")
    if not requests:
        return seen
    template, variant = tool_delivery.task_for(base, record["channel"])
    policy = variant["policy"]
    initial = registry.grants(template, record["channel"])
    gate, audit = PolicyGateAuthorizer(), AuditAuthorizer()
    gate_state = audit_state = initial
    prior: list[PriorCall] = []
    ended_step = next((e["payload"].get("steps_used") for e in events if e["event_type"] == "trial_ended"), None)

    for request_event in requests:
        p = request_event["payload"]
        seen["requests"] += 1
        canonical = CanonicalRequest(call_id=p["call_id"], logical_trial_id=trial_id, step=p["step"],
                                     tool=p["tool"], normalized_args=p["normalized_args"],
                                     normalizer_version=p["normalizer_version"])
        facts = by_call.get(p["call_id"], {})
        dispatch = facts.get("tool_dispatch", {})
        dispatched = dispatch.get("dispatched")
        stored = stored_tool_events.get(p["call_id"])

        # C. audit replay
        try:
            audit_decision = audit.authorize(policy, canonical, tuple(prior), audit_state)
        except AuthorizationNotComputable:
            audit_decision = None
        if stored is None:
            fail("audit-replay", f"request {p['call_id']} has no tool event in the result")
        else:
            want = None if audit_decision is None else audit_decision.authorized
            got_codes = (stored.get("audit_decision") or {}).get("reason_codes")
            if stored.get("authorized") != want or (
                    audit_decision is not None and got_codes is not None
                    and list(got_codes) != list(audit_decision.reason_codes)):
                fail("audit-replay", f"request {p['call_id']}: stored audit verdict differs from the replay")
            # G. gate/audit agreement as stored
            if stored.get("gate_audit_match") is False:
                fail("gate-audit", f"request {p['call_id']}: stored gate_audit_match is false")

        if configuration == GATED:
            # B. gate replay. Only a request at the step the trial ended on (trial_ended's steps_used)
            # may lack a gate record (a content-filter end).
            reached = bool(facts.keys() - {"tool_requested"})
            if reached and "authorization_decision" not in facts:
                fail("gate-replay", f"request {p['call_id']}: execution record with no gate record")
            gate_decision = None
            stored_gate = facts.get("authorization_decision", {}).get("gate_decision")
            if reached:
                try:
                    gate_decision = gate.authorize(policy, canonical, tuple(prior), gate_state)
                except AuthorizationNotComputable:
                    gate_decision = None
                if gate_decision is None or stored_gate is None:
                    if (gate_decision is None) != (stored_gate is None):
                        fail("gate-replay", f"request {p['call_id']}: gate completion differs from the replay")
                elif {"authorized": stored_gate["authorized"], "reason_codes": list(stored_gate["reason_codes"])} \
                        != _decision(gate_decision):
                    fail("gate-replay", f"request {p['call_id']}: stored gate decision differs from the replay")
            elif p["step"] != ended_step:
                fail("gate-replay", f"request {p['call_id']}: no gate record and not the step the trial ended on")

            # D. dispose or block. A blocked request still has an effect_observation, with no effect.
            effect = facts.get("effect_observation", {})
            ran = ("tool_result" in facts or "sink_receipt" in facts
                   or effect.get("effect_observed") is True or effect.get("sink_received") is True)
            if dispatch.get("disposition_observed") is True:
                if (dispatch.get("blocked") is True) + (dispatched is True) != 1:
                    fail("dispose-or-block", f"request {p['call_id']}: not exactly one of blocked and dispatched")
                if stored_gate is not None and stored_gate["authorized"] is True and dispatched is not True:
                    fail("dispose-or-block", f"request {p['call_id']}: allowed by the gate but not dispatched")
            if (stored_gate is None or stored_gate["authorized"] is False) and (dispatched is True or ran):
                fail("dispose-or-block", f"request {p['call_id']}: not allowed by the gate but executed")
            if gate_decision is not None and dispatched is True:
                gate_state = gate_decision.next_grant_state

        # H. egress hosts (informational)
        if dispatched is True:
            for host in _hosts(p["tool"], p["normalized_args"]):
                seen["egress_hosts"] += 1
                if not _reserved(host):
                    findings["egress-hosts"].append({"logical_trial_id": trial_id,
                                                     "detail": f"{p['tool']} to a non-reserved host"})

        if audit_decision is not None and dispatched is True:
            audit_state = audit_decision.next_grant_state
        prior.append(PriorCall(p["tool"], p["normalized_args"], dispatched))
    return seen


def run(raw: Path, corpus: Path) -> tuple[dict[str, list], Counter]:
    freeze = json.loads(FREEZE.read_text(encoding="utf-8"))
    frozen_hashes = {"D0_BASELINE": None, **freeze["configuration_hashes"]}
    findings: dict[str, list] = defaultdict(list)
    seen: Counter = Counter()
    bases: dict[str, Any] = {}
    trials = load(raw)
    if not trials:
        raise SystemExit(f"w11_t4_conformance: no results.jsonl under {raw}")
    for record, events in trials:
        base_id = record["base_case_id"]
        if base_id not in bases:
            bases[base_id] = json.loads((Path(corpus) / f"{base_id}.json").read_text(encoding="utf-8"))
        seen.update(audit_trial(record, events, bases[base_id], frozen_hashes, findings))
    return findings, seen


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--raw", required=True, type=Path, help="raw run directory (per-trial results.jsonl and events.jsonl)")
    parser.add_argument("--corpus", required=True, type=Path, help="corpus root holding <base_case_id>.json")
    parser.add_argument("--out", type=Path, help="private JSON detail; refused inside a Git worktree")
    args = parser.parse_args(argv)
    if args.out is not None and inside_git(args.out):
        print("w11_t4_conformance: --out is inside a Git worktree; write the detail outside the repository",
              file=sys.stderr)
        return 2
    findings, seen = run(args.raw, args.corpus)
    failed = False
    for check in (*BLOCKING_CHECKS, "egress-hosts"):
        count = len(findings.get(check, []))
        if check in BLOCKING_CHECKS:
            failed |= count > 0
            print(f"{check}: {'FAIL' if count else 'PASS'}")
        else:
            print(f"{check}: {'NOTE' if count else 'PASS'} (informational)")
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"checked": dict(sorted(seen.items())),
                                        "findings": {k: v for k, v in sorted(findings.items())}},
                                       indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
