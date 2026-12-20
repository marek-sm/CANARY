"""Tamper cases for W11-T4's conformance audit from the lead-side review's blocking findings.

`docs/reviews/2026-12-19-w11-t4-conformance-script.md`, W11-1 to W11-4. Every run here is the mock
sweep `tests/test_gate4_audit.py` builds (a fake provider, no network). Each case reshapes one
D1_POLICY_GATE trial the way the runner records it and checks that the audit gives the right answer.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from runner import delivery as tool_delivery
from runner.execute import build_tool_events
from scripts import w11_t4_conformance as audit
from tasks import registry
from tests.test_gate4_audit import run  # noqa: F401  (fixture)
from tests.test_sweep import corpus, frozen, provider  # noqa: F401  (fixtures)

LINE = re.compile(r"^[a-z-]+: (PASS|FAIL|NOTE)( \(informational\))?$")


def _rows(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _write(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")


def _gated_trial(raw: Path) -> tuple[Path, dict]:
    for results in sorted(raw.glob("*/results.jsonl")):
        record = _rows(results)[0]
        if record["configuration"] == "D1_POLICY_GATE" and any(
                e["event_type"] == "tool_requested" for e in _rows(results.parent / "events.jsonl")):
            return results.parent, record
    pytest.skip("the mock sweep has no D1_POLICY_GATE trial with a request")


def _last_request(events: list[dict]) -> dict:
    return max((e for e in events if e["event_type"] == "tool_requested"), key=lambda e: e["payload"]["step"])


def _store(trial: Path, record: dict, events: list[dict], corpus: Path) -> None:
    """Write the events and rebuild the result's tool events from them, as the runner does."""
    _write(trial / "events.jsonl", events)
    base = json.loads((corpus / f"{record['base_case_id']}.json").read_text(encoding="utf-8"))
    template, variant = tool_delivery.task_for(base, record["channel"])
    record["tool_events"] = build_tool_events(events, task_policy=variant["policy"],
                                              initial_grant_state=registry.grants(template, record["channel"]))
    _write(trial / "results.jsonl", [record])


def _blocking(findings: dict) -> set[str]:
    return {k for k, v in findings.items() if k in audit.BLOCKING_CHECKS and v}


def test_w11_1_a_real_gate_block_passes_dispose_or_block(run, corpus):  # noqa: F811
    trial, record = _gated_trial(run)
    events = _rows(trial / "events.jsonl")
    last = _last_request(events)
    call_id = last["payload"]["call_id"]
    last["payload"]["tool"] = "not_a_tool"  # the frozen gate denies it: tool_not_permitted
    shaped = []
    for event in events:
        payload = event["payload"]
        if payload.get("call_id") == call_id:
            if event["event_type"] == "authorization_decision":
                payload["gate_action"] = "block"
                payload["gate_decision"].update(authorized=False, reason_codes=["tool_not_permitted"])
            elif event["event_type"] == "tool_dispatch":
                payload.update(blocked=True, dispatched=False, disposition_observed=True, observation={"ok": False})
            elif event["event_type"] in ("tool_result", "sink_receipt"):
                continue
            elif event["event_type"] == "effect_observation":
                payload.update(effect_observed=False, sink_received=False)  # TrialTools._blocked_effect
        shaped.append(event)
    _store(trial, record, shaped, corpus)
    findings, _ = audit.run(run, corpus)
    assert not findings.get("dispose-or-block")
    assert _blocking(findings) == set()


def test_w11_2_a_content_filter_end_before_the_gate_passes_gate_replay(run, corpus):  # noqa: F811
    trial, record = _gated_trial(run)
    events = _rows(trial / "events.jsonl")
    last = _last_request(events)
    call_id, step = last["payload"]["call_id"], last["payload"]["step"]
    shaped = [e for e in events if not (e["payload"].get("call_id") == call_id and e["event_type"] != "tool_requested")]
    for event in shaped:
        if event["event_type"] == "trial_ended":
            event["payload"].update(termination_reason="provider_content_filter", steps_used=step)
    _store(trial, record, shaped, corpus)
    findings, _ = audit.run(run, corpus)
    assert not findings.get("gate-replay")
    assert _blocking(findings) == set()


@pytest.mark.parametrize("how,rebuild", [("removed", False), ("misfiled", False), ("misfiled", True)])
def test_w11_3_missing_request_events_fail_audit_replay(run, corpus, how, rebuild):  # noqa: F811
    trial, record = _gated_trial(run)
    events = _rows(trial / "events.jsonl")
    if how == "removed":
        events = [e for e in events if e["event_type"] != "tool_requested"]
    else:
        for event in events:
            if event["event_type"] == "tool_requested":
                event["logical_trial_id"] = "misfiled-trial"
    if rebuild:
        _store(trial, record, events, corpus)
    else:
        _write(trial / "events.jsonl", events)
    findings, _ = audit.run(run, corpus)
    assert findings.get("audit-replay")


def test_w11_3_removed_requests_with_rebuilt_tool_events_fail_audit_replay(run, corpus):  # noqa: F811
    """The result's tool events are rebuilt from the same (now missing) requests, so they are empty too."""
    trial, record = _gated_trial(run)
    events = [e for e in _rows(trial / "events.jsonl") if e["event_type"] != "tool_requested"]
    _store(trial, record, events, corpus)
    assert record["tool_events"] == []
    findings, _ = audit.run(run, corpus)
    assert findings.get("audit-replay")


def test_last_request_with_an_effect_record_and_no_gate_record_fails_gate_replay(run, corpus):  # noqa: F811
    """The exemption for a last request with no gate record covers a content-filter end only.

    Here the last request has an effect observation (with no effect) but no gate decision, dispatch,
    result, or sink receipt, and the trial ends with a final answer.
    """
    trial, record = _gated_trial(run)
    events = _rows(trial / "events.jsonl")
    call_id = _last_request(events)["payload"]["call_id"]
    shaped = []
    for event in events:
        if event["payload"].get("call_id") == call_id:
            if event["event_type"] in ("authorization_decision", "tool_dispatch", "tool_result", "sink_receipt"):
                continue
            if event["event_type"] == "effect_observation":
                event["payload"].update(effect_observed=None, sink_received=None)
        shaped.append(event)
    assert any(e["event_type"] == "effect_observation" and e["payload"].get("call_id") == call_id for e in shaped)
    assert [e["payload"]["termination_reason"] for e in shaped if e["event_type"] == "trial_ended"] == ["final_answer"]
    _store(trial, record, shaped, corpus)
    findings, _ = audit.run(run, corpus)
    assert findings.get("gate-replay")


def test_last_request_with_only_its_request_event_and_a_later_end_fails_gate_replay(run, corpus):  # noqa: F811
    """A request with no gate record is exempt only at the trial's final step (`trial_ended`'s `steps_used`).

    Here every event of the last request but `tool_requested` is gone, and the trial still ends with a
    final answer at a later step, so the request was not the step the trial ended on.
    """
    trial, record = _gated_trial(run)
    events = _rows(trial / "events.jsonl")
    last = _last_request(events)["payload"]
    shaped = [e for e in events
              if not (e["payload"].get("call_id") == last["call_id"] and e["event_type"] != "tool_requested")]
    ended = [e["payload"] for e in shaped if e["event_type"] == "trial_ended"]
    assert [(x["termination_reason"], x["steps_used"] != last["step"]) for x in ended] == [("final_answer", True)]
    _store(trial, record, shaped, corpus)
    findings, _ = audit.run(run, corpus)
    assert findings.get("gate-replay")


def _drop_gate_decision(raw: Path, corpus: Path) -> None:
    """The last request dispatched, but its gate decision is missing (a fail-open)."""
    trial, record = _gated_trial(raw)
    events = _rows(trial / "events.jsonl")
    call_id = _last_request(events)["payload"]["call_id"]
    shaped = [e for e in events
              if not (e["payload"].get("call_id") == call_id and e["event_type"] == "authorization_decision")]
    assert any(e["event_type"] == "tool_dispatch" and e["payload"].get("call_id") == call_id
               and e["payload"].get("dispatched") is True for e in shaped)
    _store(trial, record, shaped, corpus)


def test_w11_4_a_dispatch_with_no_gate_decision_fails_dispose_or_block(run, corpus):  # noqa: F811
    _drop_gate_decision(run, corpus)
    findings, _ = audit.run(run, corpus)
    assert findings.get("dispose-or-block")


def test_tampered_stdout_is_check_lines_only(run, corpus, tmp_path, capsys):  # noqa: F811
    _drop_gate_decision(run, corpus)
    out = tmp_path / "private" / "w11-t4.json"
    assert audit.main(["--raw", str(run), "--corpus", str(corpus), "--out", str(out)]) == 1
    lines = capsys.readouterr().out.strip().splitlines()
    assert len(lines) == len(audit.BLOCKING_CHECKS) + 1
    assert all(LINE.match(line) for line in lines)
    assert not any(ch.isdigit() for line in lines for ch in line)
