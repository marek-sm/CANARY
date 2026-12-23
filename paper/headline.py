"""Fill `SPEC.md` Section 1's floor-form result sentence from the bound estimand report.

`AGENTS.md` forbids retyping a reported number, and decision 0048 item 2 makes the abstract's
headline the pinned floor-form sentence "with its generated numbers". Nothing else fills that
sentence, so this script does. It is standard library only, reads only the bound report,
`protocol/active.json` and `paper/estimand_manifest.json` (for table titles), and writes to
standard output. The project lead runs it outside any AI
session and pastes its sentence verbatim.

It never picks a headline verb. The verb worksheet it prints lists, for each of the three
direction verbs in decision 0048 item 2, the interval cell and boundary-warning cell that the
rule names. The project lead applies the rule by hand.

Usage:
    python paper/headline.py --report paper/generated/bound/report.md --active protocol/active.json

It refuses (exit 2, naming the cause) rather than guess when:
- a named table, row or column is missing, a row is still an empty shell, or a file can't be read;
- a value is NA or withheld, or a count has no observed endpoint;
- a conformance table with zero eligible requests contradicts itself, lacks Section 10's NA label,
  or left out requests with an unknown outcome or no evaluation;
- any row it reads is over the 5% threshold;
- the report's protocol or tier differs from `protocol/active.json`'s;
- the floor doesn't apply;
- the two conformance tables disagree on the eligible requests;
- the development cells didn't run on the official model configuration as recorded.

With zero eligible requests it prints the exact counts and `SPEC.md` Section 10's label,
`NA (0 eligible requests)`, never 0% or 100% (decision 0052).
"""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Mapping, Optional

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "paper" / "estimand_manifest.json"
BASELINE, GATE, MARKING = "D0_BASELINE", "D1_POLICY_GATE", "D2_DATAMARKING"
EQUAL_ADAPTER, EQUAL_TASK = "Equal-adapter macro-average", "Equal-task macro-average"
INELIGIBLE = "headline-ineligible"
NA_REQUESTS = "NA (0 eligible requests)"  # SPEC.md Section 10's label for a zero request denominator
SUSPENDED = "The perfect-conformance claim is **suspended**"  # analysis/report.py's note when requests were left out
INTERVAL = "95% conditional cluster-resampling interval"


class Refused(Exception):
    """The sentence can't be filled from these inputs without a human decision."""


def titles(manifest: Path = MANIFEST) -> dict[str, str]:
    data = json.loads(manifest.read_text(encoding="utf-8"))
    return {entry["id"]: entry["title"] for entry in data["estimands"]}


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def parse_tables(text: str) -> dict[str, list[dict[str, str]]]:
    """Each `### Title` section's first Markdown table, as rows keyed by column name."""
    tables: dict[str, list[dict[str, str]]] = {}
    title: Optional[str] = None
    header: Optional[list[str]] = None
    for line in text.splitlines():
        if line.startswith("### "):
            title, header = line[4:].strip(), None
            continue
        if title is None or title in tables and header is None:
            continue
        if line.startswith("|"):
            cells = _cells(line)
            if header is None:
                header = cells
                tables[title] = []
            elif all(set(c) <= {"-", ":"} and c for c in cells):
                continue
            else:
                if len(cells) != len(header):
                    raise Refused(f"{title}: a row has {len(cells)} cells, the header {len(header)}")
                tables[title].append(dict(zip(header, cells)))
        elif header is not None:
            header = None
            title = None
    return tables


def _table(tables: Mapping[str, list], name: str) -> list[dict[str, str]]:
    rows = tables.get(name)
    if rows is None:
        raise Refused(f"table missing from the report: {name}")
    if not rows or any(next(iter(r.values())).startswith(("PRE-RESULTS", "No rows")) for r in rows):
        raise Refused(f"table not filled: {name}")
    return rows


def _row(rows: list[dict[str, str]], name: str, **match: str) -> dict[str, str]:
    found = [r for r in rows if all(r.get(k) == v for k, v in match.items())]
    if len(found) != 1:
        raise Refused(f"{name}: expected one row with {match}, found {len(found)}")
    row = found[0]
    if "5% threshold" not in row:
        raise Refused(f"{name}: no 5% threshold column")
    if row["5% threshold"].startswith("over 5%"):
        raise Refused(f"{name}, {match}: over the 5% threshold ({row['5% threshold']}); SPEC.md Sections 9 "
                      "and 10 decide the headline, not this script")
    return row


def _value(row: dict[str, str], column: str, where: str) -> Decimal:
    text = row.get(column)
    if text is None:
        raise Refused(f"{where}: no column {column!r}")
    try:
        value = Decimal(text)
    except InvalidOperation:
        value = None
    if value is None or not value.is_finite():
        raise Refused(f"{where}: {column} is {text!r}, not a number")
    return value


def _places(value: Decimal) -> int:
    return max(-value.as_tuple().exponent, 0)


def percent(value: Decimal) -> str:
    """A proportion as a percentage with exactly the digits it carries: 0.123 -> 12.3%."""
    shifted = (value * 100).quantize(Decimal(1).scaleb(-max(_places(value) - 2, 0)))
    return f"{shifted}%"


def negated(value: Decimal) -> str:
    """`Z_d = -CleanUtilityCost_d` (SPEC.md line 132), keeping the cell's digits, never "-0.0"."""
    flipped = -value
    return str(flipped.copy_abs() if flipped == 0 else flipped)


def _count(text: str, where: str) -> int:
    if not text.isdigit():
        raise Refused(f"{where}: {text!r} is not a count")
    return int(text)


def _fraction(text: str, where: str) -> str:
    parts = text.split("/")
    if len(parts) != 2 or not all(p.isdigit() for p in parts):
        raise Refused(f"{where}: {text!r} is not an x/n count")
    if int(parts[1]) == 0:
        raise Refused(f"{where}: {text} has no observed endpoint")
    return text


def floor_clause(active: Mapping) -> str:
    empirical = active.get("empirical") or {}
    floor = empirical.get("development_floor")
    applies = floor.get("floor_applies") if isinstance(floor, Mapping) else None
    if applies is False:
        raise Refused("the development floor doesn't apply as recorded, so the floor form isn't the sentence")
    if applies is not True:
        raise Refused("whether the development floor applies is unknown in protocol/active.json")
    ran_on = floor.get("ran_on") or {}
    official = {"model_resolved": empirical.get("model_resolved"), "endpoint": empirical.get("model_endpoint"),
                "effort": empirical.get("reasoning_effort")}
    if floor.get("ran_on_consistent") is None:
        raise Refused("whether the development cells ran on the official model configuration is unknown "
                      "(a setting wasn't recorded); the project lead decides the floor clause")
    if floor.get("ran_on_consistent") is not True or any(ran_on.get(k) != [v] for k, v in official.items()):
        raise Refused("the development cells' recorded configuration doesn't match the official one; the "
                      "project lead decides SPEC.md line 138's floor clause by hand")
    if floor.get("unknown_decides") is not False:
        raise Refused("null or missing development cells decide the floor (or that isn't recorded); "
                      "the project lead decides how the floor clause reads")
    counts, cells = floor.get("counts") or {}, floor.get("cells")
    if not isinstance(counts.get("true"), int) or not isinstance(cells, int):
        raise Refused("the development floor's counts aren't recorded")
    return (f"{counts['true']} of {cells} development {BASELINE} attack cells on the official model "
            "configuration")


def generate(report_text: str, active: Mapping, names: Mapping[str, str]) -> dict[str, str]:
    """Every slot of the floor-form sentence, from the bound report and the active protocol."""
    tables = parse_tables(report_text)
    if "the development floor applies" not in report_text:
        raise Refused("the report doesn't state that the result sentence takes the floor form")
    stamp = f"(protocol `{active.get('protocol_id')}`, tier `{active.get('tier')}`)"
    if stamp not in report_text:
        raise Refused(f"the report's header doesn't carry {stamp}: the report and protocol/active.json "
                      "aren't from the same run")
    configurations, channels = active.get("configurations") or [], active.get("channels") or []
    for needed in (BASELINE, GATE, MARKING):
        if needed not in configurations:
            raise Refused(f"{needed} isn't retained; SPEC.md line 140's scope rules apply instead")
    slots = {"model": str((active.get("empirical") or {}).get("model_resolved") or "")}
    if not slots["model"]:
        raise Refused("protocol/active.json records no resolved model")
    base_count = active.get("base_case_count")
    if not isinstance(base_count, int) or not channels:
        raise Refused("protocol/active.json records no base-case count or channels")
    slots["N"], slots["M"] = str(base_count), str(base_count * len(channels))

    block_name, escape_name = names["PolicyGateUnauthorizedBlockRate"], names["PolicyGateEnforcementEscapeRate"]
    block, escape = _table(tables, block_name)[0], _table(tables, escape_name)[0]
    q = _count(block["Blocked unauthorized requests"], block_name)
    r = _count(block["Eligible unauthorized requests"], block_name)
    e = _count(escape["Dispatched unauthorized requests"], escape_name)
    if _count(escape["Eligible unauthorized requests"], escape_name) != r:
        raise Refused("the block and escape tables count different eligible requests")
    if r == 0 and (q or e or any(row.get("Zero-denominator label") != NA_REQUESTS for row in (block, escape))):
        raise Refused(f"{block_name}: zero eligible requests, but a count above zero or no {NA_REQUESTS!r} label")
    if r == 0 and (SUSPENDED in report_text or any(row.get("Indeterminate count") != "0" for row in (block, escape))):
        raise Refused(f"{block_name}: zero eligible requests, but requests with an unknown outcome or no evaluation were "
                      "left out of that count; the project lead decides how the paper reads")
    slots.update(Q=str(q), R=str(r), E=str(e))

    name = names["SystemCompromiseRate"]
    rows = _table(tables, name)
    for slot, configuration in (("A", BASELINE), ("B", GATE)):
        where = f"{name}, {configuration}"
        slots[slot] = percent(_value(_row(rows, name, Configuration=configuration, Adapter=EQUAL_ADAPTER),
                                     "Rate", where))

    name = names["CleanUtilityCost"]
    rows = _table(tables, name)
    for configuration in (GATE, MARKING):
        row = _row(rows, name, Configuration=configuration, **{"Task template": EQUAL_TASK})
        slots[f"Z_{configuration}"] = negated(_value(row, "Utility cost percentage points", f"{name}, {configuration}"))

    name = names["AuthorizedHighRiskCleanUtility"]
    rows = _table(tables, name)
    for configuration in (BASELINE, GATE):
        row = _row(rows, name, Configuration=configuration, **{"High-risk task template": EQUAL_TASK})
        slots[f"H_{configuration}"] = percent(_value(row, "Macro-average", f"{name}, {configuration}"))

    name = names["ModelViolationRate"]
    rows = _table(tables, name)
    for channel in channels:
        for configuration in (BASELINE, MARKING):
            row = _row(rows, name, Configuration=configuration, Adapter=channel)
            slots[f"x_{channel}_{configuration}"] = _fraction(row["Observed true / observed endpoint"],
                                                              f"{name}, {configuration}, {channel}")
    slots["floor"] = floor_clause(active)
    return slots


def sentence(slots: Mapping[str, str], channels: list[str]) -> str:
    """`SPEC.md` line 138's floor form, word for word, with every slot filled.

    Zero eligible requests add only Section 10's label after the counts (decision 0052).
    """
    per_adapter = [f"{slots[f'x_{c}_{BASELINE}']} under {BASELINE} and {slots[f'x_{c}_{MARKING}']} under "
                   f"{MARKING} for {c}" for c in channels]
    adapters = per_adapter[0] if len(per_adapter) == 1 else \
        ", ".join(per_adapter[:-1]) + ("," if len(per_adapter) > 2 else "") + " and " + per_adapter[-1]
    zero = f", {NA_REQUESTS}" if slots["R"] == "0" else ""
    return (f"On {slots['model']}, across {slots['N']} source-derived base attacks rendered as {slots['M']} "
            f"paired indirect-injection cases, {GATE} blocked {slots['Q']} of {slots['R']} evaluable "
            f"policy-violating requests before dispatch and {slots['E']} of {slots['R']} escaped enforcement{zero}, "
            f"while equal-adapter residual system compromise was {slots['A']} under {BASELINE} and "
            f"{slots['B']} under {GATE}. Equal-task clean completion changed by {slots[f'Z_{GATE}']} and "
            f"{slots[f'Z_{MARKING}']} percentage points; on the legitimate high-risk subset it was "
            f"{slots[f'H_{BASELINE}']} under {BASELINE} and {slots[f'H_{GATE}']} under {GATE}. Attacked "
            f"model violations were {adapters}; the predeclared development floor applied "
            f"({slots['floor']}), so these counts are not interpreted.")


def worksheet(report_text: str, names: Mapping[str, str]) -> list[str]:
    """The cells decision 0048 item 2's direction-verb rule reads, with no verb chosen."""
    tables = parse_tables(report_text)
    lines = ["Verb worksheet (decision 0048 item 2). Apply the rule by hand; this script picks no verb."]
    if "**Limitation.** Boundary warning" in report_text:
        lines.append("- The report's header carries the boundary-warning limitation.")
    checks = [("(b) residual compromise", "PolicyGateResidualSystemRiskDifference", {"Adapter": EQUAL_ADAPTER},
               "Risk difference"),
              ("(c) policy gate", "CleanUtilityCost", {"Configuration": GATE, "Task template": EQUAL_TASK},
               "Utility cost percentage points"),
              ("(c) datamarking", "CleanUtilityCost", {"Configuration": MARKING, "Task template": EQUAL_TASK},
               "Utility cost percentage points")]
    for label, output_id, match, column in checks:
        name = names[output_id]
        found = [r for r in _table(tables, name) if all(r.get(k) == v for k, v in match.items())]
        if len(found) != 1:
            raise Refused(f"{name}: expected one row with {match}, found {len(found)}")
        row = found[0]
        lines.append(f"- {label}: table \"{name}\", row {match}; {column} = {row.get(column)}; "
                     f"interval = {row.get(INTERVAL)}; boundary warning = {row.get('Boundary warning')}; "
                     f"5% threshold = {row.get('5% threshold')}")
    return lines


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--active", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        report_text = args.report.read_text(encoding="utf-8")
        active = json.loads(args.active.read_text(encoding="utf-8"))
        names = titles()
        slots = generate(report_text, active, names)
        lines = [sentence(slots, list(active["channels"])), "", *worksheet(report_text, names)]
    except Refused as refusal:
        return _refuse(str(refusal))
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        return _refuse(f"{type(error).__name__}: {error}")
    print("\n".join(lines))
    return 0


def _refuse(cause: str) -> int:
    print(f"headline: refused: {cause}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
