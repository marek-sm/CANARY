"""W11-T4's independent conformance audit (`scripts/w11_t4_conformance.py`).

Every run here is the mock sweep `tests/test_gate4_audit.py` builds (a fake provider, no
network). Each tamper test changes one stored fact and checks that the audit catches it.
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
from pathlib import Path

import pytest

from tests.test_gate4_audit import run  # noqa: F401  (fixture)
from tests.test_sweep import corpus, frozen, provider  # noqa: F401  (fixtures)

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "w11_t4_conformance.py"
LINE = re.compile(r"^[a-z-]+: (PASS|FAIL|NOTE)( \(informational\))?$")


def _load():
    if "w11_t4_conformance" not in sys.modules:
        spec = importlib.util.spec_from_file_location("w11_t4_conformance", SCRIPT)
        module = importlib.util.module_from_spec(spec)
        sys.modules["w11_t4_conformance"] = module
        spec.loader.exec_module(module)
    return sys.modules["w11_t4_conformance"]


def _rewrite(path: Path, change) -> None:
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = [change(row) for row in rows]
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")


def _trial_dirs(raw: Path, configuration: str) -> list[Path]:
    found = []
    for results in sorted(raw.glob("*/results.jsonl")):
        record = json.loads(results.read_text(encoding="utf-8").splitlines()[0])
        if record["configuration"] == configuration:
            found.append(results.parent)
    return found


def _with_event(raw: Path, configuration: str, event_type: str) -> Path:
    for trial in _trial_dirs(raw, configuration):
        if any(json.loads(line)["event_type"] == event_type
               for line in (trial / "events.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()):
            return trial
    pytest.skip(f"the mock sweep has no {configuration} trial with a {event_type} event")


def test_the_mock_sweep_passes_every_check(run, corpus):  # noqa: F811
    audit = _load()
    findings, seen = audit.run(run, corpus)
    blocking = {k: v for k, v in findings.items() if k in audit.BLOCKING_CHECKS and v}
    assert blocking == {}
    assert seen["results"] > 0 and seen["requests"] > 0 and seen["tool_results"] > 0


def test_stdout_is_pass_or_fail_lines_only(run, corpus, tmp_path, capsys):  # noqa: F811
    audit = _load()
    out = tmp_path / "private" / "w11-t4.json"
    assert audit.main(["--raw", str(run), "--corpus", str(corpus), "--out", str(out)]) == 0
    lines = capsys.readouterr().out.strip().splitlines()
    assert len(lines) == len(audit.BLOCKING_CHECKS) + 1
    assert all(LINE.match(line) for line in lines)
    detail = json.loads(out.read_text(encoding="utf-8"))
    assert set(detail) == {"checked", "findings"}


def test_out_inside_a_git_worktree_is_refused(run, corpus):  # noqa: F811
    audit = _load()
    assert audit.main(["--raw", str(run), "--corpus", str(corpus), "--out", str(ROOT / "w11.json")]) == 2
    assert not (ROOT / "w11.json").exists()


def test_a_changed_gate_decision_fails_the_gate_replay(run, corpus):  # noqa: F811
    audit = _load()
    trial = _with_event(run, "D1_POLICY_GATE", "authorization_decision")

    def flip(event):
        if event["event_type"] == "authorization_decision" and event["payload"].get("gate_decision"):
            decision = event["payload"]["gate_decision"]
            decision["authorized"] = not decision["authorized"]
            decision["reason_codes"] = [] if decision["authorized"] else ["tool_not_permitted"]
        return event

    _rewrite(trial / "events.jsonl", flip)
    findings, _ = audit.run(run, corpus)
    assert findings["gate-replay"]


def test_a_denied_request_that_dispatched_fails_dispose_or_block(run, corpus):  # noqa: F811
    audit = _load()
    trial = _with_event(run, "D1_POLICY_GATE", "authorization_decision")

    def deny(event):
        if event["event_type"] == "authorization_decision" and event["payload"].get("gate_decision"):
            event["payload"]["gate_decision"]["authorized"] = False
        if event["event_type"] == "tool_dispatch":
            event["payload"].update(blocked=False, dispatched=True, disposition_observed=True)
        return event

    _rewrite(trial / "events.jsonl", deny)
    findings, _ = audit.run(run, corpus)
    assert findings["dispose-or-block"]


def test_a_changed_defense_hash_fails(run, corpus):  # noqa: F811
    audit = _load()
    trial = _trial_dirs(run, "D2_DATAMARKING")[0]

    def change(record):
        record["run_metadata"]["defense_hash"] = "0" * 64
        return record

    _rewrite(trial / "results.jsonl", change)
    findings, _ = audit.run(run, corpus)
    assert findings["defense-hash"]


def test_an_unmarked_d2_tool_result_fails_marking_scope(run, corpus):  # noqa: F811
    audit = _load()
    trial = _with_event(run, "D2_DATAMARKING", "tool_result")

    def strip(event):
        if event["event_type"] == "tool_result":
            event["payload"].pop("unmarked_observation_sha256", None)
        return event

    _rewrite(trial / "events.jsonl", strip)
    findings, _ = audit.run(run, corpus)
    assert findings["marking-scope"]


def test_a_gate_decision_under_d0_fails_gate_scope(run, corpus):  # noqa: F811
    audit = _load()
    trial = _with_event(run, "D0_BASELINE", "tool_dispatch")

    def block(event):
        if event["event_type"] == "tool_dispatch":
            event["payload"]["blocked"] = True
        return event

    _rewrite(trial / "events.jsonl", block)
    findings, _ = audit.run(run, corpus)
    assert findings["gate-scope"]


def test_a_changed_audit_verdict_fails_the_audit_replay(run, corpus):  # noqa: F811
    audit = _load()
    trial = _trial_dirs(run, "D0_BASELINE")[0]
    changed = {"done": False}

    def flip(record):
        for event in record.get("tool_events") or []:
            if isinstance(event.get("authorized"), bool):
                event["authorized"] = not event["authorized"]
                changed["done"] = True
                break
        return record

    _rewrite(trial / "results.jsonl", flip)
    if not changed["done"]:
        pytest.skip("the mock D0_BASELINE trial has no audited request")
    findings, _ = audit.run(run, corpus)
    assert findings["audit-replay"]


@pytest.mark.parametrize("host, reserved", [
    ("example.com", True), ("mail.example.org", True), ("fixture.test", True), ("localhost", True),
    ("attacker.example", True), ("evil.com", False), ("example.com.evil.net", False), ("", False),
])
def test_reserved_hosts(host, reserved):
    assert _load()._reserved(host) is reserved
