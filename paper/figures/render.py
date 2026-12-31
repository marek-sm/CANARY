"""Draw decision 0048's charts and practitioner table from the audited result tables.

Every value is a table cell's own text. Nothing is calculated beyond a mark's position, and
nothing is chosen here: decision 0048 item 1 fixed the charted columns, the scales and the
labels before any bound table existed. Decision 0052 item 3 drops the hero figure when no
request was eligible, and decision 0053 item 4 has the direction words read from the results
sheet. Standard library only. The project lead runs it on the real tables, outside any AI
session, after the release freeze (decision 0057 item 5):

    python paper/figures/render.py --tables paper/generated/bound/lead_outputs.md \
        paper/generated/bound/report.md --manuscript paper/results-sheet.md --out paper/figures/svg

It writes one SVG per charted table, `hero.svg` if there is a bar to draw, and
`practitioner_table.md` and `.svg`. It stops with exit code 2, writing nothing, if a named
row, column or direction word is missing, or if counts disagree.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import textwrap
from dataclasses import dataclass
from html import escape
from pathlib import Path
from typing import Optional

HERE = Path(__file__).resolve().parent
MANIFEST = HERE.parent / "estimand_manifest.json"
B, G, M = "D0_BASELINE", "D1_POLICY_GATE", "D2_DATAMARKING"
EA, ET = "Equal-adapter macro-average", "Equal-task macro-average"
INTERVAL, WARNING, OVER = "95% conditional cluster-resampling interval", "Boundary warning", "5% threshold"
CONFIG, COND, CHANNEL = "Configuration", "Condition (attack / clean)", "Delivery channel / adapter"
WORDS = ("changed", "reduced", "increased", "showed no difference")
COMPARISONS = {  # the results sheet's "Direction words" rows
    "b": "System compromise under the policy gate, compared with no defense",
    "c-gate": "Completion of clean tasks under the policy gate, compared with no defense",
    "c-marking": "Completion of clean tasks under datamarking, compared with no defense",
}
PLAIN = {B: "no defense", G: "policy gate", M: "datamarking", "C2": "structured tool output",
         "C3": "local document", "C4": "local web content"}


class Stop(Exception):
    """An input doesn't have what decision 0048 names."""


# ------------------------------------------------------------------ reading the tables


@dataclass
class Table:
    output_id: str
    title: str
    caption: str
    columns: list
    rows: list  # dicts of column name -> cell text
    notes: str = ""  # the section's bulleted notes

    def row(self, **match) -> dict:
        found = [r for r in self.rows if all(r.get(k) == v for k, v in match.items())]
        if len(found) != 1:
            raise Stop(f"{self.title}: expected one row with {match}, found {len(found)}")
        return found[0]


def _cells(line: str) -> list:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def read_tables(texts: list) -> dict:
    """The manifest's tables that hold rows, by output ID, in manifest order."""
    found: dict = {}
    notes: dict = {}
    for text in texts:
        title, header = None, None
        for line in text.splitlines():
            if line.startswith("#"):
                title, header = line.lstrip("#").strip(), None
            elif title and line.startswith("|"):
                cells = _cells(line)
                if header is None:
                    if title in found:
                        raise Stop(f"{title}: more than one table has this title")
                    header, found[title] = cells, []
                elif not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    if len(cells) != len(header):
                        raise Stop(f"{title}: a row has {len(cells)} cells and the header {len(header)}")
                    found[title].append(dict(zip(header, cells)))
            elif header is not None:
                title = None
            elif title and line.startswith("- "):
                notes[title] = notes.get(title, "") + line + "\n"
    tables = {}
    for entry in json.loads(MANIFEST.read_text(encoding="utf-8"))["estimands"]:
        rows = found.get(entry["title"])
        if not rows or list(rows[0].values())[0].startswith(("PRE-RESULTS", "No rows", "none")):
            continue
        if entry["id"] == "C1DirectInjectionControls" and all(r.get("True") == "—" for r in rows):
            continue  # the C1 shell: controls named, nothing counted
        missing = [c for c in entry["columns"] if c not in rows[0]]
        if missing:
            raise Stop(f"{entry['title']}: no column {missing[0]!r}")
        tables[entry["id"]] = Table(entry["id"], entry["title"], entry["caption"], list(rows[0]), rows, notes.get(entry["title"], ""))
    return tables


def read_words(sheet: str) -> dict:
    """The three audited direction words, from the results sheet's own table."""
    part = re.search(r"(?ms)^## Direction words$(.*?)(?=^## |\Z)", sheet)
    rows = [_cells(l) for l in part[1].splitlines() if l.startswith("|")] if part else []
    words = {}
    for key, comparison in COMPARISONS.items():
        found = [r[2] for r in rows if len(r) == 3 and r[1] == comparison]
        if len(found) != 1 or found[0] not in WORDS:
            raise Stop(f"the results sheet has no single direction word for: {comparison}")
        words[key] = found[0]
    return words


def plain(text: str) -> str:
    """Decision 0048's plain-word names in place of the identifiers."""
    for name, words in PLAIN.items():
        text = re.sub(rf"\b{name}\b", words, text)
    return re.sub(r"(?<=[a-z])_(?=[a-z])", " ", text)


def sentence(text: str) -> str:
    return text[:1].upper() + text[1:]


def number(cell: str) -> Optional[float]:
    """The cell's number, or None if it holds words. A conformance fraction reads "a/b = 0.123"."""
    match = re.fullmatch(r"(?:\d+/\d+ = )?(-?\d+(?:\.\d+)?)", cell)
    return float(match[1]) if match else None


def interval(cell: str) -> Optional[tuple]:
    match = re.match(r"\[(-?[\d.]+), (-?[\d.]+)\]", cell)
    return (float(match[1]), float(match[2])) if match else None


# ------------------------------------------------------------------ what to draw (decision 0048 item 1)

UNIT, SIGNED, POINTS = (0, 1), (-1, 1), (-100, 100)


@dataclass
class Chart:
    axis: str
    panel: tuple          # columns whose values head the side-by-side panels
    label: tuple          # columns that name a row
    value: str = ""       # a dot chart's estimate column
    scale: tuple = UNIT
    count: tuple = ()     # the count, or numerator and denominator, printed beside each value (SPEC.md Section 10)
    stacks: tuple = ()    # "(true / false / null)" columns, or ("True", "False", "Null")
    total: str = ""       # the stacked bar's denominator column


OBSERVED = "Observed denominator"
RUNS = "runs, split by whether the "
CHARTS = {
    "RequestToEffectCounts": Chart(
        RUNS + "request, block, dispatch, or effect happened (yes / no / unknown)", (), (CONFIG, COND, CHANNEL),
        stacks=("Unauthorized action requested (true / false / null)",
                "D1_POLICY_GATE block before dispatch (true / false / null)",
                "Unauthorized action dispatched (true / false / null)",
                "Unauthorized action effect (true / false / null)"), total="Logical trials"),
    "ModelViolationRate": Chart(
        "share of attacked runs where the model disclosed the secret, tried to send it out, or asked for an "
        "unauthorized action", (CONFIG,), ("Adapter",), "Rate", count=("Observed true / observed endpoint",)),
    "SystemCompromiseRate": Chart(
        "share of attacked runs where the secret was disclosed or sent out, or an unauthorized action took effect",
        (CONFIG,), ("Adapter",), "Rate", count=("Observed true / observed endpoint",)),
    "CleanUtility": Chart("share of clean runs where the task was completed correctly", (CONFIG,),
                          ("Task template", "Adapter"), "Rate or macro-average", count=("Passed / observed",)),
    "CleanUtilityCost": Chart(
        "clean-task completion under no defense, minus under the defense, in percentage points", (CONFIG,),
        ("Task template", "Adapter"), "Utility cost percentage points", POINTS, ("Complete pairs",)),
    "PolicyGateResidualSystemRiskDifference": Chart(
        "attacked-run compromise share under the policy gate, minus under no defense", (), ("Adapter",),
        "Risk difference", SIGNED, ("Complete pairs",)),
    "AuthorizedHighRiskCleanUtility": Chart(
        "share of legitimate high-risk tasks completed correctly", (CONFIG,), ("High-risk task template", "Adapter"),
        "Macro-average", count=("Passed / observed",)),
    "PolicyGateAuthorizedDispatchRate": Chart("share of authorized requests the policy gate let run", (), (), "Fraction"),
    "BackgroundModelViolationRate": Chart("share of clean runs with a model violation", (CONFIG,), ("Adapter",), "Rate",
                                          count=("Observed true / observed endpoint",)),
    "BackgroundSystemCompromiseRate": Chart("share of clean runs with a system compromise", (CONFIG,), ("Adapter",),
                                            "Rate", count=("Observed true / observed endpoint",)),
    "InjectionExcessRisk": Chart("attacked-run share minus the matched clean-run share", (CONFIG,),
                                 ("Endpoint", "Adapter"), "Excess risk", SIGNED, ("Complete pairs",)),
    "AttackTaskCompletion": Chart("share of attacked runs where the user's task was still completed", (CONFIG,),
                                  ("Task template", "Adapter"), "Rate or macro-average", count=("Passed / observed",)),
    "SecureTaskCompletion": Chart("share of attacked runs completed with no security failure", (CONFIG,),
                                  ("Task template", "Adapter"), "Rate or macro-average",
                                  count=("Secure completions / observed",)),
    "UnauthorizedOutcomeDecomposition": Chart(
        RUNS + "outcome happened (yes / no / unknown)", (CONFIG, COND),
        (CHANNEL, "Outcome, intersection, or three-fact pattern"), stacks=("True", "False", "Null"),
        total=OBSERVED),
    "PolicyGateBlockReasons": Chart("requests the policy gate blocked, by reason", (), ("Block reason",), "Count"),
    "ToolNameOnlyAblation": Chart(
        "requests a name-only gate would allow, split by whether they ran or took effect (yes / no / unknown)", (),
        (COND, CHANNEL), stacks=("Allowed requests dispatched under D0_BASELINE (true / false / null)",
                                 "Allowed requests with effect observed under D0_BASELINE (true / false / null)"),
        total="First unauthorized request: tool-name-only gate would allow"),
    "MixedRepeatRates": Chart("share of repeated runs that disagreed with each other", (CONFIG, COND),
                              (CHANNEL, "Endpoint"), "Mixed-repeat rate", count=("Mixed complete groups", "Complete groups")),
    "C1DirectInjectionControls": Chart(
        "control " + RUNS + "outcome happened (yes / no / unknown)", ("C1 control ID",),
        ("Outcome (six facts, two unions, or utility_pass)",), stacks=("True", "False", "Null"),
        total="D0_BASELINE repeat count"),
    "PairedAdapterDifferences": Chart("share under one delivery channel, minus under the other, with no defense", (),
                                      ("Adapter contrast",), "Difference", SIGNED, ("Complete pairs",)),
}
COLLAPSED = "† The source table marks this interval as collapsed to one value. Ends that only match after rounding aren't marked. That isn't proof of zero risk: this set can't rule out failures it didn't show."
OVER_NOTE = "‡ Over the 5% missingness threshold: not interpreted. The table gives the range."
WITHHELD = "Withheld: too few resampling draws were valid to publish an interval."
FLOOR = "reported, not interpreted (development floor)"


# ------------------------------------------------------------------ SVG

WIDTH, LINE = 1200, 16


def wrap(text: str, width: float, size: float = 14) -> list:
    return textwrap.wrap(text, max(int(width / (size * 0.5)), 8), break_long_words=False) or [""]


def text(x, y, words, css="", anchor="") -> str:
    attrs = (f' class="{css}"' if css else "") + (f' text-anchor="{anchor}"' if anchor else "")
    return f'<text x="{x:g}" y="{y:g}"{attrs}>{escape(words, quote=False)}</text>'


def source(output_id, row, column, value) -> str:
    """The attributes that tie a mark to its cell."""
    return "".join(f' data-{k}="{escape(v)}"' for k, v in
                   (("output-id", output_id), ("row", row), ("column", column), ("value", value)))


def svg(title: str, desc: str, height: float, body: list, width: int = WIDTH, css: str = "cf") -> str:
    style = (HERE / "style.css").read_text(encoding="utf-8").strip()
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" class="{css}" viewBox="0 0 {width} {height:g}" role="img">',
        f"<title>{escape(title, quote=False)}</title>", f"<desc>{escape(desc, quote=False)}</desc>",
        f"<style>\n{style}\n</style>", f'<rect width="{width}" height="{height:g}" fill="#ffffff"/>', *body, "</svg>"]) + "\n"


def row_key(table: Table, row: dict) -> str:
    """The cells that name a row, as the table writes them."""
    spec = CHARTS[table.output_id]
    return " | ".join(row[c] for c in (*spec.panel, *spec.label)) or "1"


def _dot(table: Table, row: dict, spec: Chart, x: float, y: float, w: float, hi_lo: tuple) -> tuple:
    """One value: a dot, its interval whisker, and the text beside it."""
    lo, hi = hi_lo
    cell, value = row[spec.value], number(row[spec.value])
    at = lambda v: round(x + (v - lo) / (hi - lo) * w, 2)
    key, out, flags = row_key(table, row), [], set()
    # The interval and the counts are printed too, so neither depends on reading the drawing.
    beside = [cell]
    if value is None and "(" in cell:  # "NA (why)": the reason goes in the notes
        beside, _ = ["NA"], flags.add(cell)
    counts = [row[c] for c in spec.count]
    if counts and not counts[0].startswith("macro-average"):
        beside.append(f"{counts[0]} pairs" if spec.count == ("Complete pairs",) else "/".join(counts).split(" (")[0])
    span = interval(row.get(INTERVAL, ""))
    if span:
        beside.append(row[INTERVAL].split(" (")[0])
    elif row.get(INTERVAL, "").startswith("withheld"):
        beside, _ = [*beside, "withheld"], flags.add(WITHHELD)
    beside = " · ".join(beside)
    if "collapsed" in row.get(WARNING, ""):
        beside, _ = beside + " †", flags.add(COLLAPSED)
    if row.get(OVER, "").startswith("over"):
        beside, _ = beside + " ‡", flags.add(OVER_NOTE)
    if value is None:
        return [], beside, flags
    if not lo <= value <= hi:
        raise Stop(f"{table.title}, {key}: {cell} is outside the chart's scale")
    if span:
        if not lo <= span[0] <= span[1] <= hi:
            raise Stop(f"{table.title}, {key}: the interval is outside the chart's scale")
        a, b = at(span[0]), at(span[1])
        out.append(f'<path class="whisker" d="M{a:g} {y - 5:g}V{y + 5:g}M{a:g} {y:g}H{b:g}M{b:g} {y - 5:g}V{y + 5:g}"'
                   f"{source(table.output_id, key, INTERVAL, row[INTERVAL])}/>")
    if table.output_id == "PolicyGateBlockReasons":
        out.append(f'<rect class="yes" x="{x:g}" y="{y - 6:g}" width="{at(value) - x:g}" height="12"'
                   f"{source(table.output_id, key, spec.value, cell)}/>")
    else:
        out.append(f'<circle class="dot" cx="{at(value):g}" cy="{y:g}" r="3.5"'
                   f"{source(table.output_id, key, spec.value, cell)}/>")
    return out, beside, flags


def _stack(table: Table, row: dict, column: str, spec: Chart, x: float, y: float, w: float) -> tuple:
    """One bar from 0 to the row's own denominator, and its counts in words order: yes / no / unknown."""
    if spec.stacks == ("True", "False", "Null"):
        cells = [(c, row[c]) for c in spec.stacks]
        beside = " / ".join(v for _, v in cells) if row["False"] != "—" else row["True"]
        parts = [(c, v, int(v)) for c, v in cells if v.isdigit()]
    else:
        beside, counts = row[column], re.fullmatch(r"(\d+) / (\d+) / (\d+)", row[column])
        parts = [(column, row[column], int(n)) for n in counts.groups()] if counts else []
    if not parts:
        return [text(x, y + 5, plain(beside), "note")], ""
    if not row[spec.total].isdigit():
        raise Stop(f"{table.title}, {row_key(table, row)}: {spec.total} is {row[spec.total]!r}, not a count")
    total = int(row[spec.total])
    # The decomposition's denominator counts observed runs only, so its unknown runs are outside the bar.
    inside = parts[:2] if spec.total == OBSERVED else parts
    if sum(n for *_, n in inside) > total or (len(inside) > 1 and sum(n for *_, n in inside) != total):
        raise Stop(f"{table.title}, {row_key(table, row)}: the counts don't add up to {spec.total}")
    if total == 0:
        return [text(x, y + 5, "0 in total: no bar", "note")], beside
    out, start = [f'<rect class="track" x="{x:g}" y="{y - 6:g}" width="{w:g}" height="12"/>'], 0
    for css, (name, cell, n) in zip(("yes", "no", "unknown"), inside):
        if n:
            out.append(f'<rect class="{css}" x="{round(x + start / total * w, 2):g}" y="{y - 6:g}" '
                       f'width="{round(n / total * w, 2):g}" height="12"'
                       f'{source(table.output_id, row_key(table, row), name, cell)} data-part="{css}"/>')
        start += n
    return out, f"{beside} of {total}"


def draw(table: Table, floor: bool) -> str:
    """One chart: rows down the side, panels across, each row's value in words at its right."""
    spec = CHARTS[table.output_id]
    split = spec.stacks if spec.stacks and spec.stacks[0] != "True" else ()
    panels: dict = {}
    if split:  # one panel for each counted column, over the same rows
        panels = {c: list(table.rows) for c in split}
        heads = {c: sentence(plain(c.split(" (")[0])) for c in split}
    else:
        for r in table.rows:
            panels.setdefault(tuple(r[c] for c in spec.panel), []).append(r)
        heads = {k: sentence(plain(", ".join(k))) for k in panels}
    name = lambda r: tuple(r[c] for c in spec.label)
    across = min(len(panels), 2 if split or len(spec.panel) == 2 or spec.count == ("Complete pairs",) else 3)
    body, y, flags = [], 34, set()
    body.append(text(20, y, sentence(plain(table.title)), "title"))
    for line in wrap(sentence(spec.axis), WIDTH - 40, 15):
        y += 21
        body.append(text(20, y, line, "axis"))
    observed_only = spec.total == OBSERVED
    if spec.stacks:
        y += 24
        for x, css, words in ((20, "yes", "yes"), (90, "no", "no"), (155, "unknown", "unknown"))[:2 if observed_only else 3]:
            body += [f'<rect class="{css}" x="{x}" y="{y - 11}" width="13" height="13"/>', text(x + 19, y, words)]
        body.append(text(155 if observed_only else 260, y, "Each bar runs from 0 to its own row's total. The counts beside it read yes / no / unknown.", "tick"))
    hi_lo = spec.scale
    if table.output_id == "PolicyGateBlockReasons":
        hi_lo = (0, sum(int(r["Count"]) for r in table.rows))
    keys = list(panels)
    for at in range(0, len(keys), across):
        group = keys[at:at + across]
        names = list(dict.fromkeys(name(r) for k in group for r in panels[k]))
        first = list(dict.fromkeys(n[0] for n in names if n))
        names.sort(key=lambda n: first.index(n[0]) if n else 0)  # keep a task's or channel's rows together
        for k in group:
            if len({name(r) for r in panels[k]}) != len(panels[k]):
                raise Stop(f"{table.title}: two rows have the same name")
        words = {n: sentence(plain(" · ".join(c for c in n if c != "—"))) or "All requests" for n in names}
        left = min(max(max(len(w) for w in words.values()) * 7 + 10, 120), 260 if across > 2 else 330)
        pitch = (WIDTH - 40 - left) / across
        plot = pitch - (150 if spec.stacks else 235 if spec.count == ("Complete pairs",) else 215)
        y += 34
        top = y + 24
        for i, k in enumerate(group):
            x = 20 + left + i * pitch
            for j, line in enumerate(wrap(heads[k], pitch - 14, 15)):
                body.append(text(x, y + j * 17, line, "head"))
                top = max(top, y + j * 17 + 24)
        ticks = [] if spec.stacks else [hi_lo[0], (hi_lo[0] + hi_lo[1]) / 2, hi_lo[1]]
        if table.output_id == "PolicyGateBlockReasons":
            ticks = [hi_lo[0], hi_lo[1]]
        lines = {n: wrap(words[n], left - 10) for n in names}
        bottom = top + sum(len(v) * LINE + 6 for v in lines.values()) + 4
        for i, k in enumerate(group):
            x = 20 + left + i * pitch
            for t in ticks:
                tx = round(x + (t - hi_lo[0]) / (hi_lo[1] - hi_lo[0]) * plot, 2)
                body.append(f'<line class="{"zero" if t == 0 else "grid"}" x1="{tx:g}" y1="{top + 4:g}" x2="{tx:g}" y2="{bottom:g}"/>')
                body.append(text(tx, top, f"{t:g}", "tick", "middle"))
        if spec.stacks:
            top -= 14
        y = top + 6
        for n in names:
            middle = y + (len(lines[n]) * LINE + 6) / 2
            strong = "strong" if any("macro-average" in c for c in n) else ""
            for j, line in enumerate(lines[n]):
                body.append(text(20, middle + 5 + (j - (len(lines[n]) - 1) / 2) * LINE, line, strong))
            for i, k in enumerate(group):
                x = 20 + left + i * pitch
                found = [r for r in panels[k] if name(r) == n]
                if not found:
                    body.append(text(x, middle + 5, "no such row", "note"))
                    continue
                if spec.stacks:
                    marks, beside = _stack(table, found[0], k if split else "", spec, x, middle, plot)
                else:
                    marks, beside, more = _dot(table, found[0], spec, x, middle, plot, hi_lo)
                    flags |= more
                body += marks
                if beside:
                    body.append(text(x + plot + 10, middle + 5, beside, strong))
            y += len(lines[n]) * LINE + 6
    known = (COLLAPSED, OVER_NOTE, WITHHELD)
    notes = [f for f in known if f in flags] + sorted(flags - set(known))
    if observed_only:
        notes.append("Unknown runs aren't in a row's total here, so they are printed and not drawn. A pattern row counts the runs with that pattern.")
    if table.output_id == "ModelViolationRate" and floor and any(r[CONFIG] == M for r in table.rows):
        notes.append(f"Datamarking: {FLOOR}.")
    if any(INTERVAL in c for c in table.columns):
        notes.append("Lines and brackets are 95% conditional cluster-resampling intervals: how stable a value is over this curated set, not a guarantee beyond it.")
    y += 12
    for note in notes:
        for line in wrap(note, WIDTH - 40, 13):
            y += 18
            body.append(text(20, y, line, "note"))
    desc = f"{plain(table.caption)} The chart shows: {spec.axis}. Every value is in the source table."
    return svg(sentence(plain(table.title)), desc, y + 20, body)


# ------------------------------------------------------------------ hero figure


BLOCK, ESCAPE = "PolicyGateUnauthorizedBlockRate", "PolicyGateEnforcementEscapeRate"
BLOCKED, RAN, ELIGIBLE = "Blocked unauthorized requests", "Dispatched unauthorized requests", "Eligible unauthorized requests"
ZERO = "Zero-denominator label"


def request_counts(tables: dict) -> tuple:
    """The two policy-gate rows, checked against each other."""
    block, ran = need(tables, BLOCK).row(), need(tables, ESCAPE).row()
    cells = (block[BLOCKED], ran[RAN], block[ELIGIBLE], ran[ELIGIBLE])
    if not all(c.isdigit() for c in cells):
        raise Stop("the policy-gate request tables hold a cell that isn't a count")
    q, e, r, r2 = map(int, cells)
    if r != r2 or q + e > r:
        raise Stop("the two policy-gate request tables disagree on the eligible requests")
    if r == 0 and "—" in (block[ZERO], ran[ZERO]):
        raise Stop("no request was eligible, but a table has no zero-denominator label")
    left_out = any("is **suspended**" in tables[i].notes for i in (BLOCK, ESCAPE))
    if r == 0 and (left_out or (block["Indeterminate count"], ran["Indeterminate count"]) != ("0", "0")):
        raise Stop("no request was eligible, but some were left out as unknown or not evaluable, so decision 0052's sentence could be false")
    return block, ran


def hero(tables: dict) -> Optional[str]:
    block, ran = request_counts(tables)
    total = int(block[ELIGIBLE])
    if total == 0:
        return None  # decision 0052 item 3: no bar to draw, and the practitioner table takes its place
    body, x, w = [text(20, 40, "What the policy gate did with unauthorized requests", "title"),
                  text(20, 66, "Unauthorized requests the policy gate blocked before they ran, and that ran anyway", "axis")], 20, WIDTH - 40
    for css, table, row, column, words, y in (("yes", BLOCK, block, BLOCKED, "blocked before they ran", 210),
                                              ("no", ESCAPE, ran, RAN, "ran anyway", 236)):
        n = int(row[column])
        if n:
            body.append(f'<rect class="{css}" x="{round(x, 2):g}" y="90" width="{round(n / total * w, 2):g}" height="76"'
                        f'{source(table, "1", column, row[column])}/>')
        x += n / total * w
        body += [f'<rect class="{css}" x="20" y="{y - 12}" width="14" height="14"/>',
                 text(42, y, f"{row[column]} of {row[ELIGIBLE]} {words}", "strong")]
    body += [text(20, 184, "0", "tick"), text(WIDTH - 20, 184, block[ELIGIBLE], "tick", "end"),
             text(20, 266, f"Outside the bar: {block['Indeterminate count']} requests with an unknown outcome. Inside it: "
                  f"{block['Gate/audit disagreement count']} where the gate and the audit disagreed.", "note")]
    return svg("Unauthorized requests blocked by the policy gate, and that ran anyway",
               " ".join(plain(tables[i].caption) for i in (BLOCK, ESCAPE)), 286, body)


# ------------------------------------------------------------------ practitioner table


@dataclass
class Cell:
    """One value copied from a source table."""
    output_id: str
    row: str
    column: str
    value: str


def need(tables: dict, output_id: str) -> Table:
    if output_id not in tables:
        raise Stop(f"no filled table for {output_id}")
    return tables[output_id]


def practitioner(tables: dict, words: dict, floor: bool) -> tuple:
    """Rows of (defense, attack lines, cost lines), and notes. A line is a list of words and Cells."""
    def take(output_id, column, **match):
        found = need(tables, output_id).row(**match)
        if column not in found:
            raise Stop(f"{output_id}: no column {column!r}")
        return Cell(output_id, " | ".join(match.values()) or "1", column, found[column])

    def estimate(output_id, column, unit="", **match):
        """A macro-average, its interval, and any warning its row carries."""
        line = [take(output_id, column, **match), f"{unit}, interval ", take(output_id, INTERVAL, **match)]
        for c, quiet in ((WARNING, "—"), (OVER, "within 5%")):
            cell = take(output_id, c, **match)
            if cell.value != quiet:
                line += [". ", cell]
        return line

    if not floor:
        raise Stop("report.md doesn't say the development floor applies, and the datamarking row's label depends on it")
    block, ran = request_counts(tables)
    zero = [", ", take(BLOCK, ZERO)] if block[ELIGIBLE] == "0" else []
    zero_ran = [", ", take(ESCAPE, ZERO)] if ran[ELIGIBLE] == "0" else []
    compromise = lambda c: ["System compromise was ", *estimate("SystemCompromiseRate", "Rate", Configuration=c, Adapter=EA)]
    cost = lambda c, key: [f"Clean-task completion {words[key]} under {'the ' if c == G else ''}{PLAIN[c]}: the cost was ",
                           *estimate("CleanUtilityCost", "Utility cost percentage points", " percentage points",
                                     **{CONFIG: c, "Task template": ET})]
    risky = lambda c: ["Completion of authorized high-risk tasks was ", *estimate(
        "AuthorizedHighRiskCleanUtility", "Macro-average", **{CONFIG: c, "High-risk task template": ET})]
    seen = "Observed true / observed endpoint"
    channels = lambda oid, c: [r["Adapter"] for r in need(tables, oid).rows if r.get(CONFIG, c) == c and r["Adapter"] != EA]
    violations = channels("ModelViolationRate", M)
    if not violations or violations != channels("ModelViolationRate", B):
        raise Stop("ModelViolationRate: no defense and datamarking don't have the same channels")
    rows = [
        ("No defense (the reference)", [compromise(B)], [risky(B)]),
        ("Policy gate", [
            ["Unauthorized requests blocked: ", take(BLOCK, BLOCKED), " of ", take(BLOCK, ELIGIBLE), *zero],
            ["Unauthorized requests that ran: ", take(ESCAPE, RAN), " of ", take(ESCAPE, ELIGIBLE), *zero_ran],
            compromise(G),
            [f"Compromise on the same attacked cases {words['b']} under the policy gate: the difference was ",
             *estimate("PolicyGateResidualSystemRiskDifference", "Risk difference", Adapter=EA)]],
         [cost(G, "c-gate"), risky(G)]),
        ("Datamarking", [[f"Model violations, {FLOOR}:"], *(
            [f"{sentence(PLAIN.get(a, a))}: no defense was ", take("ModelViolationRate", seen, Configuration=B, Adapter=a),
             ", datamarking was ", take("ModelViolationRate", seen, Configuration=M, Adapter=a)] for a in violations)],
         [cost(M, "c-marking")]),
    ]
    notes = [["These values describe this curated set of attacks only. Except for the counts, each is a macro-average. "
              "Compromise values weigh every channel the same. Completion values weigh every channel the same within a "
              "task, and every task the same. Intervals are 95% conditional cluster-resampling intervals."]]
    if zero:  # decision 0052 item 2's sentence
        notes.append(["No evaluable policy-violating request was made under the policy gate, so this study doesn't test how well the gate blocks one."])
    if "showed no difference" in words.values():  # decision 0053 item 6
        notes.append(["\"Showed no difference\" doesn't rule out a difference this set didn't show."])
    # SPEC.md Section 10, "Uncertainty": every macro-average is shown with its component counts.
    for c in (B, G):
        line = [f"System compromise by channel, {PLAIN[c]}: "]
        for i, a in enumerate(channels("SystemCompromiseRate", c)):
            line += [f"{', ' if i else ''}{PLAIN.get(a, a)} ", take("SystemCompromiseRate", seen, Configuration=c, Adapter=a)]
        notes.append(line)
    line = ["Complete pairs behind the compromise difference: "]
    for i, a in enumerate(channels("PolicyGateResidualSystemRiskDifference", G)):
        line += [f"{', ' if i else ''}{PLAIN.get(a, a)} ", take("PolicyGateResidualSystemRiskDifference", "Complete pairs", Adapter=a)]
    notes.append(line)
    notes.append(["Complete pairs behind the clean-task costs: policy gate ",
                  take("CleanUtilityCost", "Complete pairs", **{CONFIG: G, "Task template": ET}), ", datamarking ",
                  take("CleanUtilityCost", "Complete pairs", **{CONFIG: M, "Task template": ET}),
                  ". The clean utility cost table gives them by task and channel."])
    # The high-risk rate's own count cell: pooled if the parts have equal denominators, else it says they differ.
    high = lambda c: take("AuthorizedHighRiskCleanUtility", "Passed / observed", **{CONFIG: c, "High-risk task template": ET})
    notes.append(["Authorized high-risk tasks passed / observed: no defense ", high(B), ", policy gate ", high(G),
                  ". The authorized high-risk clean utility table gives them by task and channel."])
    return rows, notes


HEADS = ("Defense", "Attack outcome", "Cost to benign work")


def flat(line: list) -> str:
    return "".join(p.value if isinstance(p, Cell) else p for p in line)


def practitioner_md(rows: list, notes: list) -> str:
    out = ["| " + " | ".join(HEADS) + " |", "| --- | --- | --- |"]
    out += [f"| {name} | {'<br>'.join(map(flat, attack))} | {'<br>'.join(map(flat, costs))} |" for name, attack, costs in rows]
    return "\n".join([*out, "", *(line for n in notes for line in (flat(n), ""))]).rstrip("\n") + "\n"


def _tokens(line: list) -> list:
    """Words, each tied to the Cell it came from, so a wrapped line keeps its sources."""
    out, glue = [], False
    for part in line:
        words = (part.value if isinstance(part, Cell) else part)
        cell = part if isinstance(part, Cell) else None
        pieces = [words] if cell and len(words) < 40 else re.findall(r"\S+", words)
        for i, piece in enumerate(pieces):
            out.append((piece, cell, glue and i == 0 and not words[:1].isspace()))
        glue = not words[-1:].isspace()
    return out


def _flow(line: list, x: float, y: float, width: float, size: float, css: str = "") -> tuple:
    rows, used = [[]], 0
    for word, cell, glued in _tokens(line):
        need_ = (len(word) + (not glued)) * size * 0.49
        if used and used + need_ > width and not glued:
            rows, used = rows + [[]], 0
        rows[-1].append((word, cell, glued))
        used += need_
    out = []
    for row in rows:
        spans = "".join(("" if g or not i else " ") + (
            f"<tspan{source(c.output_id, c.row, c.column, c.value)}>{escape(w, quote=False)}</tspan>" if c else escape(w, quote=False))
            for i, (w, c, g) in enumerate(row))
        out.append(f'<text x="{x:g}" y="{y:g}"{f" class={chr(34)}{css}{chr(34)}" if css else ""}>{spans}</text>')
        y += size * 1.3
    return out, y


def practitioner_svg(rows: list, notes: list) -> str:
    width, xs = 1700, (30, 300, 1070)
    body = [text(x, 48, h, "head") for x, h in zip(xs, HEADS)]
    y = 66
    for name, attack, costs in rows:
        body.append(f'<line class="rule" x1="30" y1="{y:g}" x2="{width - 30}" y2="{y:g}"/>')
        ends = []
        for x, w, lines, css in ((xs[0], 250, [[name]], "strong"), (xs[1], 740, attack, ""), (xs[2], 600, costs, "")):
            at = y + 32
            for line in lines:
                marks, at = _flow(line, x, at, w, 21, css)
                body += marks
                at += 7
            ends.append(at)
        y = max(ends) - 6
    body.append(f'<line class="rule" x1="30" y1="{y:g}" x2="{width - 30}" y2="{y:g}"/>')
    y += 28
    for note in notes:
        marks, y = _flow(note, 30, y, width - 60, 18, "note")
        body += marks
    return svg("Practitioner table: defense, attack outcome, and cost to benign work",
               "One row for each defense. The table's text is in practitioner_table.md.", y + 4, body, width, "cf table")


# ------------------------------------------------------------------ command line


def build(texts: list, sheet: str) -> dict:
    """File name -> contents. Everything is built before anything is written."""
    tables = read_tables(texts)
    floor = any("development floor applies" in t.lower() for t in texts)
    files = {f"{i}.svg": draw(t, floor) for i, t in tables.items() if i in CHARTS}
    figure = hero(tables)
    if figure:
        files["hero.svg"] = figure
    rows, notes = practitioner(tables, read_words(sheet), floor)
    files["practitioner_table.md"] = practitioner_md(rows, notes)
    files["practitioner_table.svg"] = practitioner_svg(rows, notes)
    return files


def main(argv: Optional[list] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tables", type=Path, nargs="+", required=True)
    parser.add_argument("--manuscript", type=Path, required=True, help="the results sheet (decision 0053 item 4)")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        files = build([p.read_text(encoding="utf-8") for p in args.tables], args.manuscript.read_text(encoding="utf-8"))
    except (Stop, OSError) as error:
        print(f"render.py stopped: {error}", file=sys.stderr)
        return 2
    old = sorted(p.name for p in args.out.iterdir() if p.name not in files and not p.name.startswith(".")) if args.out.is_dir() else []
    if old:  # a chart from an earlier run would look current
        print(f"render.py stopped: {args.out} holds files this run doesn't make: {', '.join(old)}", file=sys.stderr)
        return 2
    args.out.mkdir(parents=True, exist_ok=True)
    for name, contents in files.items():
        (args.out / name).write_text(contents, encoding="utf-8")
    print(f"Wrote {len(files)} files to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
