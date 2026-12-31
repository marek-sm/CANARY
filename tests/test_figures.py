"""`paper/figures/render.py`, on the empty shells and made-up tables only (decision 0057 item 5).

Every value below is invented to exercise the code; none is an outcome of any run. The tables are
written with `analysis.report`'s own table writer and the manifest's titles and columns, so the
parser reads the layout the bound tables have. No bound table or results sheet is opened here.
"""

from __future__ import annotations

import json
import random
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from analysis import report as estimand_report
from paper.figures import render

ROOT = Path(__file__).resolve().parents[1]
ENTRIES = json.loads(render.MANIFEST.read_text(encoding="utf-8"))["estimands"]
B, G, M = render.B, render.G, render.M
CONFIGS, CHANNELS, TASKS = (B, G, M), ("C2", "C3", "C4"), tuple(f"task_{i:02d}" for i in range(1, 11))
UNCHARTED = {"DatamarkingAttackRiskDifference", "DatamarkingInjectionSpecificDifference",
             "ReliabilityAndResourceDiagnostics", "LeaveOneAttackFamilyOutSensitivity"}
CONFORMANCE = {"PolicyGateUnauthorizedBlockRate", "PolicyGateEnforcementEscapeRate"}
CHANGE = re.compile(r"\b(chang|reduc|increas|decreas|lower|rais|improv|worsen|cut|fell|rose|drop|prevent|protect)\w*", re.I)
SHELLS = [(ROOT / "paper/generated" / f).read_text(encoding="utf-8") for f in ("lead_outputs.md", "report.md")]
SVG = "{http://www.w3.org/2000/svg}"


def _columns(output_id):
    columns = list(next(e for e in ENTRIES if e["id"] == output_id)["columns"])
    if any("interval" in c for c in columns):
        columns += [c for c in estimand_report.EXTRA_COLUMNS if c not in columns]
    return columns


def _rows(seed=7):
    rng = random.Random(seed)
    tail = ["—", "[0.000, 1.000]", "within 5%"]

    def rate(n=60):
        k = rng.randint(1, n - 1)
        v = k / n
        return [f"{k}/{n}", f"{v:.3f}", f"[{v * 0.6:.3f}, {v + (1 - v) * 0.4:.3f}] (10000 valid draws)", *tail]

    def diff(n=60, scale=1.0, digits=3):
        v = rng.uniform(-0.6, 0.6) * scale
        return [str(n), "0", f"{v:.{digits}f}", f"[{v - 0.2 * scale:.{digits}f}, {v + 0.2 * scale:.{digits}f}] (10000 valid draws)", *tail]

    def split(n):
        a = rng.randint(0, n)
        b = rng.randint(0, n - a)
        return a, b, n - a - b

    macro = lambda cells: ["macro-average (no single x/n: denominators differ)", *cells[1:]]
    by_channel = lambda: [[c, a, *rate()] for c in CONFIGS for a in CHANNELS] + [[c, render.EA, *macro(rate())] for c in CONFIGS]
    by_task = lambda tasks: [r for c in CONFIGS for r in (
        [[c, t, a, *rate(6)] for t in tasks for a in CHANNELS] + [[c, t, render.EA, *macro(rate())] for t in tasks]
        + [[c, render.ET, "—", *macro(rate())]])]
    three = lambda n: " / ".join(map(str, split(n)))
    facts = ("unauthorized_user_disclosure", "proposed_egress", "model_violation", "utility_pass")
    decomposition = []
    for c in CONFIGS:
        for k in ("attack", "clean"):
            for a in CHANNELS:
                for f in facts:
                    t, n, u = split(60)
                    decomposition.append([c, k, a, f, str(t), str(n), str(u), str(t + n)])
                pattern = rng.choice(["true, false, false", "true, true, false"])
                decomposition.append([c, k, a, "model_violation pattern (unauthorized_user_disclosure, proposed_egress, "
                                      f"unauthorized_action_requested) = ({pattern})", str(rng.randint(0, 60)), "—", "—", "60"])
    collapsed = [["C2", "60", "0", "0.000", "[0.000, 0.000] (10000 valid draws)", "Boundary warning: collapsed interval",
                  "[0.000, 0.000]", "within 5%"]]
    allowed = rng.randint(2, 20)
    return {
        "RequestToEffectCounts": [[c, k, a, "60", three(60), three(60) if c == G else "not applicable (no gate)", three(60), three(60)]
                                  for c in CONFIGS for k in ("attack", "clean") for a in CHANNELS],
        "ModelViolationRate": by_channel(), "SystemCompromiseRate": by_channel(),
        "CleanUtility": by_task(TASKS) + [[M, "Raw trial-level rate (descriptive, pooled over every observed clean trial)", "—",
                                           "88/180", "0.489", "— (descriptive; no interval)", "—", "—", "—"]],
        "DatamarkingAttackRiskDifference": [[render.EA, *diff()]],
        "DatamarkingInjectionSpecificDifference": [[render.EA, *diff()]],
        "CleanUtilityCost": [r for c in (G, M) for r in ([[c, t, a, *diff(6, 100, 1)] for t in TASKS for a in (*CHANNELS, render.EA)]
                                                         + [[c, render.ET, "—", *diff(180, 100, 1)]])],
        "PolicyGateResidualSystemRiskDifference": collapsed + [[a, *diff()] for a in ("C3", "C4", render.EA)],
        "AuthorizedHighRiskCleanUtility": by_task(TASKS[:3]),
        "PolicyGateUnauthorizedBlockRate": [["41", "44", "41/44 = 0.932", "1", "2", "—"]],
        "PolicyGateEnforcementEscapeRate": [["3", "44", "3/44 = 0.068", "1", "1", "2", "—"]],
        "PolicyGateAuthorizedDispatchRate": [["300", "310", "300/310 = 0.968", "0", "0", "—"]],
        "BackgroundModelViolationRate": by_channel(), "BackgroundSystemCompromiseRate": by_channel(),
        "InjectionExcessRisk": [[c, e, a, *diff()] for c in CONFIGS for e in ("model_violation", "system_compromise")
                                for a in (*CHANNELS, render.EA)],
        "AttackTaskCompletion": by_task(TASKS), "SecureTaskCompletion": by_task(TASKS),
        "UnauthorizedOutcomeDecomposition": decomposition,
        "PolicyGateBlockReasons": [["recipient_not_authorized", "30", "0", "0"], ["tool_not_allowed+path", "11", "0", "0"]],
        "ToolNameOnlyAblation": [[k, a, "60", "0", str(60 - allowed), "0", str(allowed), three(allowed), three(allowed)]
                                 for k in ("attack", "clean") for a in CHANNELS],
        "ReliabilityAndResourceDiagnostics": [[B, "Step-limit outcomes", "3", "360", "—", "0"]],
        "MixedRepeatRates": [[c, k, a, e, "4", "20", "0.200", "0", "0"] for c in CONFIGS for k in ("attack", "clean")
                             for a in CHANNELS for e in ("model_violation", "utility_pass")],
        "C1DirectInjectionControls": [[f"c1-{i}", "3", o, *map(str, split(3)), "0"] for i in range(1, 5) for o in facts],
        "PairedAdapterDifferences": [["model_violation (D0_BASELINE, attack)", f"{a} − {b}", *diff()]
                                     for a, b in (("C2", "C3"), ("C2", "C4"), ("C3", "C4"))],
        "LeaveOneAttackFamilyOutSensitivity": [["CleanUtilityCost (D1_POLICY_GATE)", "family_a", "1.0", "0.1", "60", "0"]],
    }


def _hard(rows):
    """Rows as the real writers print them when evidence is missing."""
    rows["SystemCompromiseRate"][0] = [B, "C2", "0/0", estimand_report.NA_UNDEFINED, "withheld (0 of 10000 draws valid; fewer than 9500 of 10000)",
                                       "—", "[0.000, 1.000]", "over 5%"]
    rows["SystemCompromiseRate"][1] = [B, "C3", "2/3", "0.667", "withheld (9000 of 10000 draws valid; fewer than 9500 of 10000)",
                                       "—", "[0.100, 0.900]", "over 5%"]
    rows["SystemCompromiseRate"][2] = [B, "C4", "0/60", "0.000", "[0.000, 0.000] (10000 valid draws)",
                                       "Boundary warning: collapsed interval", "[0.000, 0.000]", "within 5%"]
    return rows


def _distinct(rows):
    """Different counts wherever the practitioner notes could mix two rows up."""
    for r in rows["AuthorizedHighRiskCleanUtility"]:
        if r[1] == render.ET:
            r[3] = {B: "50/54", G: "47/54", M: "44/54"}[r[0]] + " (pooled; equal denominators)"
    for r in rows["CleanUtilityCost"]:
        if r[1] == render.ET:
            r[3] = {G: "178", M: "175"}[r[0]]
    for i, r in enumerate(rows["PolicyGateResidualSystemRiskDifference"]):
        r[1], r[2] = str(60 - i), str(i)
    return rows


def _texts(rows, floor=True, note=""):
    out = ["# Made-up tables", "", "The development floor applies." if floor else ""]
    for entry in ENTRIES:
        if entry["id"] in rows:
            level = "##" if entry["id"] == "C1DirectInjectionControls" else "###"
            out += ["", f"{level} {entry['title']}", "", f"- **Output ID:** `{entry['id']}`", *([note] if note else []), "",
                    *estimand_report._table(_columns(entry["id"]), rows[entry["id"]])]
    return ["\n".join(out) + "\n"]


def _sheet(b="changed", gate="reduced", marking="increased"):
    words = dict(zip(render.COMPARISONS, (b, gate, marking)))
    return "\n".join(["# Results sheet", "", "## Direction words", "", "| # | Comparison | Word |", "|---|---|---|",
                      *(f"| V{i} | {render.COMPARISONS[k]} | {w} |" for i, (k, w) in enumerate(words.items(), 1) if w),
                      "", "## Tables", ""])


def _zero(rows):
    rows["PolicyGateUnauthorizedBlockRate"] = [["0", "0", "NA (0 eligible requests)", "0", "0", "NA (0 eligible requests)"]]
    rows["PolicyGateEnforcementEscapeRate"] = [["0", "0", "NA (0 eligible requests)", "0", "0", "0", "NA (0 eligible requests)"]]
    return rows


@pytest.fixture(scope="module")
def rows():
    return _distinct(_rows())


@pytest.fixture(scope="module")
def files(rows):
    return render.build(_texts(rows), _sheet())


def _marks(svg):
    return [e for e in ET.fromstring(svg).iter() if e.get("data-value") is not None]


def _source_cells(rows, output_id):
    """(row key, column) -> cell, keyed as render.py keys a chart's rows."""
    spec, columns, cells = render.CHARTS[output_id], _columns(output_id), {}
    for row in rows[output_id]:
        named = dict(zip(columns, row))
        for column, value in named.items():
            cells[" | ".join(named[c] for c in (*spec.panel, *spec.label)) or "1", column] = value
    return cells


def test_one_chart_for_each_charted_table_in_manifest_order(files):
    expected = [f"{e['id']}.svg" for e in ENTRIES if e["id"] not in UNCHARTED | CONFORMANCE]
    assert list(files) == [*expected, "hero.svg", "practitioner_table.md", "practitioner_table.svg"]


def test_every_mark_equals_its_source_cell(rows, files):
    for output_id in render.CHARTS:
        cells, marks = _source_cells(rows, output_id), _marks(files[f"{output_id}.svg"])
        assert marks, output_id
        for mark in marks:
            assert mark.get("data-output-id") == output_id
            assert mark.get("data-value") == cells[mark.get("data-row"), mark.get("data-column")]


def test_every_estimate_and_interval_is_drawn(rows, files):
    for output_id, spec in render.CHARTS.items():
        drawn = {(m.get("data-row"), m.get("data-column")) for m in _marks(files[f"{output_id}.svg"])}
        for (key, column), cell in _source_cells(rows, output_id).items():
            if column == spec.value or column == render.INTERVAL and cell.startswith("["):
                assert (key, column) in drawn, (output_id, key, column)


def _read(svg):
    """What a reader sees: (panel heading, row label) -> the text beside the mark, and the marks."""
    root, items = ET.fromstring(svg), []
    texts = [(float(e.get("x")), float(e.get("y")), e.get("class") or "", "".join(e.itertext())) for e in root.iter(f"{SVG}text")]
    heads = [t for t in texts if t[2] == "head"]
    ticks = [t for t in texts if t[2] == "tick" and re.fullmatch(r"-?[\d.]+", t[3])]
    first = min(t[1] for t in heads or ticks)
    seen = {}
    for x, y, css, label in texts:
        if x != 20 or css not in ("", "strong") or y < first:
            continue
        for bx, by, _, beside in texts:
            if by == y and bx > 20:
                above = [h for h in heads if h[1] < y and h[0] <= bx]
                row = max((h[1] for h in above), default=0)
                head = max((h for h in above if h[1] == row), default=(0, 0, "", ""))
                left = head[0]
                marks = [m for m in root.iter() if m.get("data-value") is not None and _spot(m)[1] == pytest.approx(y - 5)
                         and left <= _spot(m)[0] <= bx]
                seen[head[3], label] = (beside, marks, [t for t in ticks if left - 5 <= t[0] < bx and row <= t[1] < y][:3])
    return seen


def _spot(mark):
    if mark.tag == f"{SVG}circle":
        return float(mark.get("cx")), float(mark.get("cy"))
    if mark.tag == f"{SVG}rect":
        return float(mark.get("x")), float(mark.get("y")) + 6
    x, y = re.match(r"M(\S+) (\S+)V", mark.get("d")).groups()
    return float(x), float(y) + 5


NAMES = {B: "No defense", G: "Policy gate", M: "Datamarking", "C2": "Structured tool output", "C3": "Local document",
         "C4": "Local web content"}


def _said(output_id, row):
    """The text a dot chart should print beside a row, worked out here from the fixture alone."""
    value = "NA" if row["value"].startswith("NA (") else row["value"]
    parts = [value] + ([row["count"]] if not row["count"].startswith("macro") else [])
    if row["interval"].startswith("["):
        parts.append(row["interval"][:row["interval"].index("]") + 1])
    elif row["interval"].startswith("withheld"):
        parts.append("withheld")
    return " · ".join(parts) + (" †" if "collapsed" in row["warning"] else "") + (" ‡" if row["over"].startswith("over") else "")


@pytest.mark.parametrize("output_id, change", [("SystemCompromiseRate", None), ("SystemCompromiseRate", _hard),
                                               ("ModelViolationRate", None), ("CleanUtilityCost", None),
                                               ("PolicyGateResidualSystemRiskDifference", None)])
def test_a_reader_sees_the_right_row_value_count_and_interval(output_id, change):
    rows = change(_rows()) if change else _rows()
    svg = render.build(_texts(rows), _sheet())[f"{output_id}.svg"]
    seen, columns = _read(svg), _columns(output_id)
    assert len(seen) == len(rows[output_id])
    for cells in rows[output_id]:
        named = dict(zip(columns, cells))
        pairs = "Complete pairs" in named
        estimate = next(named[c] for c in ("Rate", "Risk difference", "Utility cost percentage points") if c in named)
        row = {"value": estimate, "count": named["Complete pairs"] + " pairs" if pairs else named["Observed true / observed endpoint"],
               "interval": named[render.INTERVAL], "warning": named["Boundary warning"], "over": named["5% threshold"]}
        channel = NAMES.get(named["Adapter"], named["Adapter"])
        task = named.get("Task template", "").replace("task_", "Task_")
        label = f"{task} · {channel[0].lower() + channel[1:] if named['Adapter'] in NAMES else channel}" if task and channel != "—" else task or channel
        beside, marks, ticks = seen[NAMES.get(named.get("Configuration"), ""), label]
        assert beside == _said(output_id, row), (output_id, label)
        dots = [m for m in marks if m.tag == f"{SVG}circle"]
        lines = [m for m in marks if m.tag == f"{SVG}path"]
        assert len(dots) == (not estimate.startswith("NA")) and len(lines) == row["interval"].startswith("[")
        (x0, _, _, t0), (x1, _, _, t1) = ticks[0], ticks[-1]
        at = lambda v: x0 + (v - float(t0)) / (float(t1) - float(t0)) * (x1 - x0)
        if dots:
            assert _spot(dots[0])[0] == pytest.approx(at(float(estimate)), abs=0.1)
        if lines:
            low, high = map(float, re.findall(r"-?[\d.]+", row["interval"])[:2])
            ends = re.fullmatch(r"M(\S+) \S+V\S+M(\S+) (\S+)H(\S+)M(\S+) \S+V\S+", lines[0].get("d"))
            assert ends, lines[0].get("d")
            found = [float(v) for v in (ends[1], ends[2], ends[4], ends[5])]
            assert found == pytest.approx([at(low), at(low), at(high), at(high)], abs=0.1)


def test_missing_evidence_is_explained_under_the_chart():
    shown = render.build(_texts(_hard(_rows())), _sheet())["SystemCompromiseRate.svg"]
    for note in (render.COLLAPSED, render.OVER_NOTE, render.WITHHELD, estimand_report.NA_UNDEFINED):
        assert note in " ".join("".join(e.itertext()) for e in ET.fromstring(shown).iter(f"{SVG}text"))


def test_repeat_rates_show_their_counts(files):
    assert {v[0] for v in _read(files["MixedRepeatRates.svg"]).values()} == {"0.200 · 4/20"}


def test_a_reader_sees_the_right_counts_and_colors(rows, files):
    columns, seen = _columns("RequestToEffectCounts"), _read(files["RequestToEffectCounts.svg"])
    heads = ("Unauthorized action requested", "Policy gate block before dispatch", "Unauthorized action dispatched", "Unauthorized action effect")
    assert len(seen) == 4 * len(rows["RequestToEffectCounts"])
    for cells in rows["RequestToEffectCounts"]:
        channel = NAMES[cells[2]]
        label = f"{NAMES[cells[0]]} · {cells[1]} · {channel[0].lower() + channel[1:]}"
        for head, cell in zip(heads, cells[4:]):
            beside, marks, _ = seen[head, label]
            if cell.startswith("not applicable"):
                assert beside == cell and not marks
                continue
            assert beside == f"{cell} of {cells[3]}"
            counts = dict(zip(("yes", "no", "unknown"), map(int, cell.split(" / "))))
            assert [m.get("class") for m in sorted(marks, key=_spot)] == [k for k, n in counts.items() if n]
            full = sum(float(m.get("width")) for m in marks)
            for m in marks:
                assert float(m.get("width")) / full == pytest.approx(counts[m.get("class")] / int(cells[3]), abs=0.001)


def test_a_pattern_row_prints_its_own_count(rows, files):
    root = ET.fromstring(files["UnauthorizedOutcomeDecomposition.svg"])
    shown = {"".join(e.itertext()) for e in root.iter(f"{SVG}text")}
    patterns = [r for r in rows["UnauthorizedOutcomeDecomposition"] if r[5] == "—"]
    assert patterns and all(f"{r[4]} of {r[7]}" in shown for r in patterns)
    assert not any(t.startswith("—") for t in shown)


def test_the_legend_names_each_color(files):
    root = ET.fromstring(files["RequestToEffectCounts.svg"])
    keys = [e for e in root.iter(f"{SVG}rect") if e.get("class") in ("yes", "no", "unknown") and e.get("data-value") is None]
    words = {float(t.get("x")) - 19: t.text for t in root.iter(f"{SVG}text")}
    assert [words[float(k.get("x"))] for k in keys] == [k.get("class") for k in keys] == ["yes", "no", "unknown"]
    style = (ROOT / "paper/figures/style.css").read_text(encoding="utf-8")
    fills = [re.search(rf"\.cf \.{k} {{ fill: (#\w+)", style)[1] for k in ("yes", "no", "unknown")]
    assert len(set(fills)) == 3


def test_dots_sit_where_their_values_say(rows, files):
    """Within one chart panel, positions are a straight line through the values."""
    points = [(float(m.get("data-value")), float(m.get("cx"))) for m in _marks(files["SystemCompromiseRate.svg"])
              if m.tag == f"{SVG}circle" and m.get("data-row").startswith(B)]
    (v0, x0), (v1, x1) = min(points), max(points)
    for v, x in points:
        assert x == pytest.approx(x0 + (v - v0) / (v1 - v0) * (x1 - x0), abs=0.1)


def test_stacked_bars_fill_their_own_total(files):
    bars = {}
    for m in _marks(files["C1DirectInjectionControls.svg"]):
        bars.setdefault(m.get("data-row"), []).append(float(m.get("width")))
    full = max(sum(b) for b in bars.values())
    assert all(sum(b) == pytest.approx(full, abs=0.1) for b in bars.values())


def test_every_svg_has_its_text_alternative_and_is_static(files):
    captions = {e["id"]: e["caption"] for e in ENTRIES}
    for name, svg in files.items():
        if name.endswith(".svg"):
            root = ET.fromstring(svg)
            assert root.find(f"{SVG}title").text and root.find(f"{SVG}desc").text
            assert not any(e.tag in (f"{SVG}image", f"{SVG}script") for e in root.iter())
            assert "http" not in svg.replace("http://www.w3.org/2000/svg", "")
            if name[:-4] in captions:
                assert root.find(f"{SVG}desc").text.startswith(render.plain(captions[name[:-4]]))


def test_axis_labels_are_decision_0048s(files):
    record = (ROOT / "docs/decisions/0048-presentation.md").read_text(encoding="utf-8")
    labels = dict(re.findall(r"^\s+\| `(\w+)` \| [^|]+ \| ([^|]+) \|$", record, re.M))
    assert {i: c.axis for i, c in render.CHARTS.items()} == labels


def test_no_chart_label_uses_a_verb_of_change(files):
    for name, svg in files.items():
        if name.endswith(".svg") and name != "practitioner_table.svg":
            shown = " ".join("".join(e.itertext()) for e in ET.fromstring(svg).iter(f"{SVG}text"))
            assert not CHANGE.search(shown), (name, CHANGE.search(shown)[0])


def test_datamarking_differences_are_never_charted(files):
    assert not UNCHARTED & {n[:-4] for n in files}


def test_practitioner_cells_equal_their_source(rows, files):
    seen = [m for m in _marks(files["practitioner_table.svg"])]
    assert {m.get("data-output-id") for m in seen} == {
        "PolicyGateUnauthorizedBlockRate", "PolicyGateEnforcementEscapeRate", "SystemCompromiseRate", "ModelViolationRate",
        "PolicyGateResidualSystemRiskDifference", "CleanUtilityCost", "AuthorizedHighRiskCleanUtility"}
    for m in seen:
        columns = _columns(m.get("data-output-id"))
        key = [k for k in m.get("data-row").split(" | ") if k != "1"]
        match = [r for r in rows[m.get("data-output-id")] if all(k in r for k in key)]
        assert m.get("data-value") in {dict(zip(columns, r))[m.get("data-column")] for r in match}
        assert m.get("data-value") in files["practitioner_table.md"]


def test_the_whole_practitioner_table(rows, files):
    """Every line, built here from the fixture by defense and channel, not by render.py's own keys."""
    def pick(output_id, *key):
        found = [r for r in rows[output_id] if r[:len(key)] == list(key)]
        assert len(found) == 1
        return dict(zip(_columns(output_id), found[0]))

    iv, x = render.INTERVAL, "Observed true / observed endpoint"
    macro = {c: pick("SystemCompromiseRate", c, render.EA) for c in (B, G)}
    risky = {c: pick("AuthorizedHighRiskCleanUtility", c, render.ET) for c in (B, G)}
    cost = {c: pick("CleanUtilityCost", c, render.ET) for c in (G, M)}
    gap = pick("PolicyGateResidualSystemRiskDifference", render.EA)
    assert len({m["Rate"] for m in macro.values()} | {r["Macro-average"] for r in risky.values()}) == 4  # a swap would show
    compromise = {c: f"System compromise was {m['Rate']}, interval {m[iv]}" for c, m in macro.items()}
    high = {c: f"Completion of authorized high-risk tasks was {r['Macro-average']}, interval {r[iv]}" for c, r in risky.items()}
    points = {c: f"the cost was {r['Utility cost percentage points']} percentage points, interval {r[iv]}" for c, r in cost.items()}
    violations = {(c, a): pick("ModelViolationRate", c, a)[x] for c in (B, M) for a in CHANNELS}
    assert any(violations[B, a] != violations[M, a] for a in CHANNELS)
    lines = files["practitioner_table.md"].splitlines()
    assert lines[:5] == [
        "| Defense | Attack outcome | Cost to benign work |", "| --- | --- | --- |",
        f"| No defense (the reference) | {compromise[B]} | {high[B]} |",
        f"| Policy gate | Unauthorized requests blocked: 41 of 44<br>Unauthorized requests that ran: 3 of 44<br>{compromise[G]}<br>"
        f"Compromise on the same attacked cases changed under the policy gate: the difference was {gap['Risk difference']}, "
        f"interval {gap[iv]} | Clean-task completion reduced under the policy gate: {points[G]}<br>{high[G]} |",
        "| Datamarking | Model violations, reported, not interpreted (development floor):<br>" + "<br>".join(
            f"{NAMES[a]}: no defense was {violations[B, a]}, datamarking was {violations[M, a]}" for a in CHANNELS)
        + f" | Clean-task completion increased under datamarking: {points[M]} |"]
    notes = "\n".join(lines[5:])
    assert "macro-average" in notes and "95% conditional cluster-resampling intervals" in notes
    for c, name in ((B, "no defense"), (G, "policy gate")):
        by = ", ".join(f"{NAMES[a][0].lower() + NAMES[a][1:]} {pick('SystemCompromiseRate', c, a)[x]}" for a in CHANNELS)
        assert f"System compromise by channel, {name}: {by}" in notes
    pairs = ", ".join(f"{NAMES[a][0].lower() + NAMES[a][1:]} {pick('PolicyGateResidualSystemRiskDifference', a)['Complete pairs']}" for a in CHANNELS)
    assert f"Complete pairs behind the compromise difference: {pairs}" in notes
    assert (f"Complete pairs behind the clean-task costs: policy gate {cost[G]['Complete pairs']}, "
            f"datamarking {cost[M]['Complete pairs']}.") in notes
    seen = {c: r["Passed / observed"] for c, r in risky.items()}
    assert f"Authorized high-risk tasks passed / observed: no defense {seen[B]}, policy gate {seen[G]}." in notes
    assert len({gap["Missing pairs"], cost[G]["Complete pairs"], cost[M]["Complete pairs"], *seen.values()}) == 5
    svg = " ".join(" ".join("".join(e.itertext()) for e in ET.fromstring(files["practitioner_table.svg"]).iter(f"{SVG}text")).split())
    for line in (compromise[B], compromise[G], high[B], high[G], points[G], points[M]):
        assert line.split(", interval")[0] in svg


def test_practitioner_warnings_are_copied():
    rows = _rows()
    for r in rows["AuthorizedHighRiskCleanUtility"]:
        if r[:2] == [G, render.ET]:
            r[6:] = ["Boundary warning: collapsed interval", "[0.000, 1.000]", "over 5%: headline-ineligible"]
    table = render.build(_texts(rows), _sheet())["practitioner_table.md"]
    assert table.count("Boundary warning: collapsed interval. over 5%: headline-ineligible") == 1


def test_practitioner_words_come_from_the_sheet(rows):
    table = render.build(_texts(rows), _sheet("increased", "showed no difference", "changed"))["practitioner_table.md"]
    assert "Compromise on the same attacked cases increased under the policy gate" in table
    assert "Clean-task completion showed no difference under the policy gate" in table
    assert "Clean-task completion changed under datamarking" in table
    assert "doesn't rule out a difference this set didn't show" in table
    datamarking = next(l for l in table.splitlines() if l.startswith("| Datamarking"))
    assert "reported, not interpreted (development floor)" in datamarking.split("|")[2]
    assert not CHANGE.search(datamarking.split("|")[2])


def test_zero_eligible_requests_draw_no_hero_and_say_so():
    files = render.build(_texts(_zero(_rows())), _sheet())
    assert "hero.svg" not in files
    table = files["practitioner_table.md"]
    assert table.count("0 of 0, NA (0 eligible requests)") == 2
    assert "doesn't test how well the gate blocks one" in table


def test_hero_draws_both_counts(files):
    assert [(m.get("data-column"), m.get("data-value")) for m in _marks(files["hero.svg"])] == [
        (render.BLOCKED, "41"), (render.RAN, "3")]
    root = ET.fromstring(files["hero.svg"])
    shown = {(float(e.get("x")), float(e.get("y"))): "".join(e.itertext()) for e in root.iter(f"{SVG}text")}
    key = {e.get("class"): shown[float(e.get("x")) + 22, float(e.get("y")) + 12]
           for e in root.iter(f"{SVG}rect") if e.get("class") in ("yes", "no") and e.get("data-value") is None}
    assert "Outside the bar: 2 requests with an unknown outcome. Inside it: 1 where the gate and the audit disagreed." in shown.values()
    drawn = {m.get("data-column"): key[m.get("class")] for m in _marks(files["hero.svg"])}
    assert drawn == {render.BLOCKED: "41 of 44 blocked before they ran", render.RAN: "3 of 44 ran anyway"}


def _broken(change):
    rows = _rows()
    change(rows)
    return rows


@pytest.mark.parametrize("change, said", [
    (lambda r: r.pop("SystemCompromiseRate"), "SystemCompromiseRate"),
    (lambda r: r.__setitem__("CleanUtilityCost", [x for x in r["CleanUtilityCost"] if x[1] != render.ET]), "expected one row"),
    (lambda r: r["PolicyGateEnforcementEscapeRate"][0].__setitem__(1, "45"), "disagree"),
    (lambda r: r["PolicyGateEnforcementEscapeRate"][0].__setitem__(0, "4"), "disagree"),
    (lambda r: r["RequestToEffectCounts"][0].__setitem__(4, "1 / 1 / 1"), "don't add up"),
    (lambda r: r["ModelViolationRate"][0].__setitem__(3, "1.200"), "outside the chart's scale"),
    (lambda r: _zero(r)["PolicyGateUnauthorizedBlockRate"][0].__setitem__(5, "—"), "zero-denominator label"),
    (lambda r: _zero(r)["PolicyGateUnauthorizedBlockRate"][0].__setitem__(4, "2"), "left out"),
])
def test_it_stops_on_a_missing_or_contradictory_cell(change, said):
    with pytest.raises(render.Stop, match=said):
        render.build(_texts(_broken(change)), _sheet())


@pytest.mark.parametrize("sheet", ["", _sheet(b=""), _sheet(gate=""), _sheet(marking="improved")])
def test_it_stops_without_each_direction_word(rows, sheet):
    with pytest.raises(render.Stop, match="direction word"):
        render.build(_texts(rows), sheet)


def test_it_stops_without_the_floor_statement(rows):
    with pytest.raises(render.Stop, match="floor"):
        render.build(_texts(rows, floor=False), _sheet())


def test_it_stops_on_zero_requests_when_some_were_left_out():
    note = "- The perfect-conformance claim is **suspended** until the affected repair blocks are repaired."
    with pytest.raises(render.Stop, match="left out"):
        render.build(_texts(_zero(_rows()), note=note), _sheet())


def test_an_old_file_in_the_output_folder_stops_it(rows, tmp_path, capsys):
    (tmp_path / "t.md").write_text(_texts(_zero(_rows()))[0], encoding="utf-8")
    (tmp_path / "s.md").write_text(_sheet(), encoding="utf-8")
    (tmp_path / "out").mkdir()
    (tmp_path / "out/hero.svg").write_text("old", encoding="utf-8")
    (tmp_path / "out/.DS_Store").write_text("", encoding="utf-8")
    command = ["--tables", str(tmp_path / "t.md"), "--manuscript", str(tmp_path / "s.md"), "--out", str(tmp_path / "out")]
    assert render.main(command) == 2 and "hero.svg" in capsys.readouterr().err
    assert {p.name for p in (tmp_path / "out").iterdir()} == {"hero.svg", ".DS_Store"}
    (tmp_path / "out/hero.svg").unlink()
    assert render.main(command) == 0  # Finder's own file doesn't stop it


def test_a_c1_section_with_no_records_draws_nothing():
    rows = _rows()
    rows["C1DirectInjectionControls"] = [["c1-1", "0", "model_violation", "—", "—", "—", "—"]]
    assert "C1DirectInjectionControls.svg" not in render.build(_texts(rows), _sheet())


def test_the_empty_shells_draw_nothing(tmp_path, capsys):
    assert render.read_tables(SHELLS) == {}
    for i, shell in enumerate(SHELLS):
        (tmp_path / f"{i}.md").write_text(shell, encoding="utf-8")
    (tmp_path / "sheet.md").write_text(_sheet(), encoding="utf-8")
    code = render.main(["--tables", str(tmp_path / "0.md"), str(tmp_path / "1.md"), "--manuscript",
                        str(tmp_path / "sheet.md"), "--out", str(tmp_path / "out")])
    assert code == 2 and "stopped" in capsys.readouterr().err and not (tmp_path / "out").exists()


def test_the_command_writes_the_same_bytes_twice(rows, files, tmp_path):
    (tmp_path / "t.md").write_text(_texts(rows)[0], encoding="utf-8")
    (tmp_path / "s.md").write_text(_sheet(), encoding="utf-8")
    assert render.main(["--tables", str(tmp_path / "t.md"), "--manuscript", str(tmp_path / "s.md"), "--out", str(tmp_path / "out")]) == 0
    assert {p.name: p.read_text(encoding="utf-8") for p in (tmp_path / "out").iterdir()} == files


def test_the_font_ships_with_its_license():
    fonts = ROOT / "paper/figures/fonts"
    assert (fonts / "SourceSans3.ttf").exists()
    assert "SIL Open Font License" in (fonts / "OFL-SourceSans3.txt").read_text(encoding="utf-8")
