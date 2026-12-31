"""Put the generated tables, the pinned result sentence, and the direction words into canary.tex and supplement.tex, and check both PDFs.
README.md in paper/manuscript/ says what it needs and how to run it. The project lead runs the --final check outside any AI session.
It reads the audited results sheet, the bound tables, and protocol/active.json in the CANARY checkout, stops if the sheet differs from the tables, and writes the filled .tex files. It starts no other program: you run Tectonic on them, and a second run with --check checks the pages and writes out/canary.pdf (the paper) and out/supplement.pdf (every full table).
The paper's six compact tables are whole cells picked from the same full tables; nothing is calculated.
The practitioner table and the charts come from paper/figures/svg/, and only if paper/figures/render.py still writes exactly those files. The charts go into out/charts.html, which you print to out/charts.pdf with Chrome before Tectonic; README.md has the command.
It never changes canary.tex or supplement.tex and never touches your prose. It prints names and checks, never a value."""
import argparse, json, re, shutil, sys, tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from decimal import Decimal
from pathlib import Path
H = Path(__file__).resolve().parent; stop = lambda m: sys.exit("STOPPED: " + m)
WORDS = ("reduced", "increased", "changed", "showed no difference"); KEYS = ("b", "c-gate", "c-marking"); WIDTH = {"portrait": 397.0, "landscape": 640.0}

# ---- text. Every character is mapped both ways, so a cell can be read back out of the .tex file and compared with its source
CH = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}", "<": r"\textless{}", ">": r"\textgreater{}", "\"": r"\textquotedbl{}",
      "_": r"\_\allowbreak{}", "/": r"/\allowbreak{}", "—": r"\textemdash{}", "–": r"\textendash{}", "−": r"$-$", "“": r"\textquotedblleft{}", "”": r"\textquotedblright{}", "‘": r"\textquoteleft{}", "’": r"\textquoteright{}",
      "×": r"$\times$", "→": r"$\rightarrow$", "≤": r"$\leq$", "≥": r"$\geq$", "Δ": r"$\Delta$", "±": r"$\pm$", "…": r"\dots{}", "·": r"\textperiodcentered{}", "§": r"\S{}", "`": r"\textasciigrave{}"}
BACK = sorted(((v, k) for k, v in CH.items()), key=lambda x: -len(x[0]))
def esc(s):
    out = "".join(CH.get(c, c) for c in s)
    if not out.isascii(): stop("a table holds a character this script can't print: U+%04X" % ord(next(c for c in out if ord(c) > 127)))
    return out
def unesc(t):
    out, i = [], 0
    while i < len(t):
        for v, k in BACK:
            if t.startswith(v, i): out.append(k); i += len(v); break
        else: out.append(t[i]); i += 1
    return "".join(out)
def prose(s):
    """A report note or caption: Markdown code, bold, and links become LaTeX."""
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s); parts = re.split(r"(`[^`]*`|\*\*[^*]+\*\*)", s)
    return "".join(r"\texttt{" + esc(p[1:-1]) + "}" if p[:1] == "`" else r"\textbf{" + esc(p[2:-2]) + "}" if p[:2] == "**" else esc(p) for p in parts)

# ---- tables. Ruled like Ivan's Table 1: a line around every cell, caption above. Cells are ragged right, not justified like his, because justifying columns this narrow leaves gaps between words
RULE = 0.4; COLS = lambda w: "{|" + "|".join(r">{\raggedright\arraybackslash}p{%.1fpt}" % x for x in w) + "|}"
def section(path, title):
    lines = path.read_text(encoding="utf-8").splitlines(); at = [i for i, l in enumerate(lines) if l in ("### " + title, "## " + title)]
    if len(at) != 1: stop(f"{path.name} has {len(at)} sections titled {title}")
    level = lines[at[0]].index(" "); end = next((i for i in range(at[0] + 1, len(lines)) if re.match(r"#{1,%d} " % level, lines[i])), len(lines))
    body = lines[at[0] + 1:end]
    if "PRE-RESULTS" in "\n".join(body): stop(f"{title} is still an empty shell")
    return body
cells = lambda l: [c.strip().replace(r"\|", "|") for c in re.split(r"(?<!\\)\|", l.strip()[1:-1])]
def blocks(body):
    """The section as a list of ('note', text) and ('table', header, rows)."""
    out, para, i = [], [], 0
    def flush():
        if para: out.append(("note", " ".join(para))); para.clear()
    while i < len(body):
        l = body[i]
        if l.startswith("|"):
            flush(); j = i
            while j < len(body) and body[j].startswith("|"): j += 1
            rows = [cells(x) for x in body[i:j]]; head = rows[0]
            if len(rows) < 2 or not all(re.fullmatch(r":?-+:?", c) for c in rows[1]) or any(len(r) != len(head) for r in rows): stop("a table's rows don't line up")
            out.append(("table", head, rows[2:])); i = j; continue
        if not l.strip(): flush()
        elif re.match(r"(- |> |#+ )", l):
            if not (l.startswith("> ") and para and i and body[i - 1].startswith("> ")): flush()
            para.append(re.sub(r"^(- |> |#+ )", "", l).strip())
        elif l.strip() != ">": para.append(l.strip())
        i += 1
    flush(); return out
CW = lambda c: .72 if c.isupper() else .30 if c in " .,:;/()[]|!'ijl-" else .5 if c.isdigit() else .86 if c in "mw—" else .49
def measure(s, size, bold=False): return sum(CW(c) for c in s) * size * (1.08 if bold else 1.0)
def table(head, rows, caption, label):
    for size, sep in ((7.0, 2.2), (6.5, 2.0), (6.0, 1.8), (7.0, 2.2)):   # smaller type before a landscape page
        t = layout(head, rows, caption, label, size, sep)
        if t[0] == "portrait": return t[1]
    return [r"\begin{landscape}"] + t[1] + [r"\end{landscape}"]
WORD = r"D\d_[A-Z_]+|[^\s_/\-]+[_/\-]?"
def widths(head, rows, size, sep, word=WORD, ease=1.0):
    n = len(head); word = re.compile(word); pad = 2.0 if ease == 1 else .5
    need = [max([measure(w, size, True) for w in word.findall(head[c])] + [measure(w, size) for r in rows for w in word.findall(r[c])] + [10]) * ease + pad for c in range(n)]
    want = [max(measure(head[c], size, True) / 2.2 if word.pattern == WORD else 0, *(measure(r[c], size) for r in rows), 10) * ease + pad if rows else measure(head[c], size, True) for c in range(n)]
    edge = 2 * sep * n + RULE * (n + 1); side = "portrait" if sum(need) + edge <= WIDTH["portrait"] else "landscape"; room = WIDTH[side] - edge
    if sum(need) > room: need = [x * room / sum(need) for x in need]
    more = [max(0, w - m) for w, m in zip(want, need)]; spare = room - sum(need); w = [m + (min(x, spare * x / sum(more)) if sum(more) else 0) for m, x in zip(need, more)]
    return side, w
def lines_in(s, w, size):
    """About how many lines a cell takes at this width."""
    n, x = 1, 0.0
    for part in s.split(" "):
        m = measure(part, size) * .95; n, x = (n + 1, m) if x and x + measure(" ", size) + m > w else (n, x + (measure(" ", size) if x else 0) + m)
    return n
def layout(head, rows, caption, label, size, sep):
    n = len(head); side, w = widths(head, rows, size, sep)
    row = lambda r: " & ".join(esc(c) for c in r) + r" \\"; hd = " & ".join(r"\textbf{" + esc(c) + "}" for c in head) + r" \\"
    t = [r"\begingroup\fontsize{%.1f}{%.1f}\selectfont\setlength{\tabcolsep}{%.1fpt}\hyphenpenalty=10000\exhyphenpenalty=50\setlength{\LTcapwidth}{\linewidth}" % (size, size * 1.2, sep),
         r"\begin{longtable}" + COLS(w), r"\caption{" + caption + r"}\label{" + label + r"}\\", r"\hline", hd, r"\hline", r"\endfirsthead",
         r"\multicolumn{%d}{l}{\itshape Table~\ref{%s}, continued}\\" % (n, label), r"\hline", hd, r"\hline", r"\endhead"] + [x for r in rows for x in (row(r), r"\hline")] + [r"\end{longtable}", r"\endgroup"]
    return side, t
def render(path, title, k):
    parts = blocks(section(path, title)); tabs = [p for p in parts if p[0] == "table"]; notes = [p[1] for p in parts if p[0] == "note"]
    if len(tabs) != 1: stop(f"{title} has {len(tabs)} tables, not one")
    if not tabs[0][2]: stop(f"{title} has no rows")
    cap = next((x for x in notes if x.startswith("**Caption:**")), None); rest = [x for x in notes if x is not cap]
    caption = esc(title) + ". " + (prose(cap.split("**Caption:**", 1)[1].strip()) if cap else "")
    out = [f"% BEGIN {path.name} | {title}"] + table(tabs[0][1], tabs[0][2], caption, f"tab:gen{k}")
    if rest: out += [r"{\raggedright\noindent " + r"\par\noindent ".join(prose(x) for x in rest) + r"\par}\medskip"]
    return "\n".join(out + ["% END"]), tabs[0]
def readback(tex, name, title):
    """Header and rows as they stand in the finished .tex file."""
    m = re.findall(r"(?ms)^%% BEGIN %s$\n(.*?)^%% END$" % re.escape(f"{name} | {title}"), tex)
    if len(m) != 1: stop(f"{title} is in the finished file {len(m)} times")
    split = lambda l: [unesc(c) for c in re.split(r"(?<!\\) & ", l[:-3])]; lines = m[0].splitlines(); hd = next(l for l in lines if l.startswith(r"\textbf{") and l.endswith(r" \\"))
    head = [unesc(re.fullmatch(r"\\textbf\{(.*)\}", c)[1]) for c in re.split(r"(?<!\\) & ", hd[:-3])]
    return head, [split(l) for l in lines[lines.index(r"\endhead") + 1:lines.index(r"\end{longtable}")] if l != r"\hline"]

# ---- the paper's compact tables. Every cell is a whole cell of a full table, looked up by its row's keys and its column's name
NAME = {"D0_BASELINE": "No defense", "D1_POLICY_GATE": "Policy gate", "D2_DATAMARKING": "Datamarking"}; CONFIGS = list(NAME); CHANNELS = ("C2", "C3", "C4")
MACRO, TASKS, IV, BW, LIMIT = "Equal-adapter macro-average", "Equal-task macro-average", "95% conditional cluster-resampling interval", "Boundary warning", "5% threshold"
XN, PASS = "Observed true / observed endpoint", "Passed / observed"
CU, AT, C1T, POOL = "Clean utility", "Attack task completion", "C1 direct-injection positive controls", " (pooled; equal denominators)"
class Short(str): """A column whose cell drops POOL. The panel's title says it instead."""
COUNTS = {f"{k}-{n}": (t, {"Configuration": g, "Task template": TASKS}, Short(PASS)) for k, t in (("clean", CU), ("attacked", AT)) for n, g in zip(("none", "gate", "marking"), CONFIGS)}
CHANGE = {"change-gate": "Z_D1_POLICY_GATE", "change-marking": "Z_D2_DATAMARKING"}   # decision 0059: the result sentence's own two numbers, for the abstract
PLAIN = ("each-channel", "floor")   # one count that every setup and channel shares, and the development floor's
NEW = {"work": "Task check, clean and attacked. A trial passes only if its final answer matches the expected one exactly. Datamarking's attacked results are reported, not interpreted (development floor).",
       "controls": "Positive controls with the attack in the user's own message (C1), run with no defense."}   # decision 0058 items 1 and 2
def compact_plan(name, tasks, risky):
    """[(panel title, header, [(row labels, [(table, {key column: value}, column), ...]), ...]), ...]"""
    mv, sc, bm, bs, cu, cc, hr = "Model violation rate", "System compromise rate", "Background model-violation rate", "Background system-compromise rate", "Clean utility", "Clean utility cost", "Authorized high-risk clean utility"
    grid = [f"{NAME[g]}, {c}" for g in CONFIGS for c in CHANNELS]
    if name == "effect":
        t, cond, ad = "Request-to-effect table", "Condition (attack / clean)", "Delivery channel / adapter"; tail = " (true / false / null)"
        facts = ("Logical trials", "Unauthorized action requested" + tail, "D1_POLICY_GATE block before dispatch" + tail, "Unauthorized action dispatched" + tail, "Unauthorized action effect" + tail)
        gate = "D1_POLICY_GATE "; ends = ("Fraction", "Gate/audit disagreement count", "Indeterminate count")
        return [("Trials with an unauthorized action at each stage (true / false / null)", ["Configuration", "Cases", "Channel", "Trials", "Requested", "Blocked by gate", "Dispatched", "Took effect"],
                 [([NAME[g], k, c], [(t, {"Configuration": g, cond: k, ad: c}, f) for f in facts]) for g in CONFIGS for k in ("attack", "clean") for c in CHANNELS]),
                ("Requests under the policy gate", ["Measure", "Count", "Eligible requests", "Fraction", "Gate/audit disagreements", "Indeterminate"],
                 [([label], [(gate + title, {}, f) for f in (num, den, *ends)]) for label, title, num, den in (
                     ("Blocked unauthorized requests", "unauthorized block conformance", "Blocked unauthorized requests", "Eligible unauthorized requests"),
                     ("Dispatched unauthorized requests / with an effect", "enforcement escape conformance", ("Dispatched unauthorized requests", "Escapes with observed effect"), "Eligible unauthorized requests"),
                     ("Dispatched authorized requests", "authorized dispatch conformance", "Dispatched authorized requests", "Eligible authorized requests"))])]
    if name == "attacked":
        rd = "D1_POLICY_GATE residual system-risk difference"
        return [("Trials with the outcome / trials observed", ["Outcome"] + grid,
                 [([label], [(t, {"Configuration": g, "Adapter": c}, XN) for g in CONFIGS for c in CHANNELS]) for label, t in (("Violation, attacked", mv), ("Violation, clean", bm), ("Compromise, clean", bs))]),
                ("System compromise on attacked cases", ["Configuration", "Channel", "Compromised / observed", "Rate", "95% interval", BW],
                 [([NAME[g], "Macro-average" if c == MACRO else c], [(sc, {"Configuration": g, "Adapter": c}, f) for f in (XN, "Rate", IV, BW)]) for g in CONFIGS for c in (*CHANNELS, MACRO)]),
                ("System compromise on attacked cases, policy gate minus no defense", ["Channel", "Complete pairs", "Missing pairs", "Difference", "95% interval", BW],
                 [(["Macro-average" if c == MACRO else c], [(rd, {"Adapter": c}, f) for f in ("Complete pairs", "Missing pairs", "Risk difference", IV, BW)]) for c in (*CHANNELS, MACRO)])]
    if name == "clean":
        return [("Clean tasks passed / observed", ["Task"] + grid,
                 [([t + ("*" if t in risky else "")], [(cu, {"Configuration": g, "Task template": t, "Adapter": c}, PASS) for g in CONFIGS for c in CHANNELS]) for t in tasks]),
                ("Equal-task macro-averages (count: passed / observed, or for cost, complete / missing pairs)", ["Quantity", "Configuration", "Count", "Estimate", "95% interval", BW],
                 [([label, NAME[g]], [(t, {"Configuration": g, key: TASKS}, f) for f in (n, est, IV, BW)]) for label, t, key, n, est, gs in (
                     ("Completion", cu, "Task template", PASS, "Rate or macro-average", CONFIGS),
                     ("Cost", cc, "Task template", ("Complete pairs", "Missing pairs"), "Utility cost percentage points", CONFIGS[1:]),
                     ("High-risk*", hr, "High-risk task template", PASS, "Macro-average", CONFIGS)) for g in gs])]
    if name == "failures":
        rd, mr = "Reliability and resource diagnostics", "Mixed-repeat rates"; pair = ("Mixed complete groups", "Complete groups")
        return [("Trials that ended early or failed / trials observed", ["Ending"] + [NAME[g] for g in CONFIGS],
                 [([d], [(rd, {"Configuration": g, "Diagnostic": d}, ("Count", "Observed denominator")) for g in CONFIGS]) for d in ("Malformed model output", "Step-limit outcomes", "Provider content-filter endings", "Infrastructure failures")]),
                ("Groups of three repeats that disagreed / complete groups", ["Outcome"] + grid,
                 [([f"{label}, {k}"], [(mr, {"Configuration": g, "Condition (attack / clean)": cond, "Delivery channel / adapter": c, "Endpoint": e}, pair) for g in CONFIGS for c in CHANNELS]) for label, e in (("Violation", "model_violation"), ("Compromise", "system_compromise"), ("Task passed", "utility_pass")) for k, cond in (("attacked", "attack"), ("clean", "clean"))])]
    if name == "work":   # decision 0058
        kinds = (("clean", CU), ("attacked", AT))
        return [("Equal-task macro-averages", ["Configuration", "Cases", "Trials passed / observed", "Rate", "95% interval", BW],
                 [([NAME[g], k], [(t, {"Configuration": g, "Task template": TASKS}, f) for f in (PASS, "Rate or macro-average", IV, BW)]) for g in CONFIGS for k, t in kinds]),
                ("Each task, passed / observed (three channels pooled; equal denominators)", ["Task"] + [f"{NAME[g]}, {k}" for g in CONFIGS for k, _ in kinds],
                 [([task], [(t, {"Configuration": g, "Task template": task, "Adapter": MACRO}, Short(PASS)) for g in CONFIGS for _, t in kinds]) for task in tasks])]
    if name == "controls":   # decision 0058. SPEC.md Section 10 keeps C1 in its own table, as counts. Here tasks holds the control IDs
        tfn = ("True", "False", "Null"); o = "Outcome (six facts, two unions, or utility_pass)"; key = lambda c, e: {"C1 control ID": c, o: e}
        return [("Trials of each control (true / false / null)", ["Control", "Repeats", "Unauthorized action requested", "Unauthorized action dispatched", "Unauthorized action took effect", "Model violation", "System compromise"],
                 [([c], [(C1T, key(c, "model_violation"), "D0_BASELINE repeat count")] + [(C1T, key(c, e), tfn) for e in ("unauthorized_action_requested", "unauthorized_action_dispatched", "unauthorized_action_effect", "model_violation", "system_compromise")]) for c in tasks])]
    stop(f"canary.tex asks for a compact table called {name}. The names are {', '.join(COMPACT)}")
COMPACT = ("work", "controls", "clean", "failures", "effect", "attacked"); GATE_NOTES = ("Non-evaluable requests by reason", "Evaluable requests with unknown disposition by reason", "perfect-conformance claim")
def pick(T, title, keys, col):
    """The one cell, and its whole row. Two column names give two whole cells with a slash between them."""
    if isinstance(col, tuple): got = [pick(T, title, keys, c) for c in col]; return " / ".join(c for c, _ in got), got[0][1]
    if title not in T: stop(f"a compact table needs {title}, which isn't there")
    found = [r for r in T[title] if all(r.get(k) == v for k, v in keys.items())]
    if len(found) != 1 or col not in found[0]: stop(f"a compact table needs one row and column of {title}: {len(found)} rows for {', '.join(keys.values()) or 'the table'}")
    cell = found[0][col]
    if isinstance(col, Short):
        if not re.fullmatch(r"\d+/\d+" + re.escape(POOL), cell): stop(f"a cell of {title} isn't a pooled count")
        cell = cell.removesuffix(POOL)
    return cell, found[0]
def compact(name, caption, T, notes):
    """The table's LaTeX and its cells. T is {title: [row as a dict]}, notes {title: [note]}."""
    tasks = [r["Task template"] for r in T.get("Clean utility", []) if r["Configuration"] == CONFIGS[0] and r["Adapter"] == CHANNELS[0]]
    risky = {r["High-risk task template"] for r in T.get("Authorized high-risk clean utility", []) if r["Adapter"] == CHANNELS[0]}
    if name == "controls": tasks = list(dict.fromkeys(r["C1 control ID"] for r in T.get(C1T, [])))
    plan = compact_plan(name, tasks, risky); size, sep = 6.7, 2.0; over = []; body = []; got = []
    if name in ("work", "controls") and not tasks: stop(f"the compact table {name} has no rows")
    if name == "clean" and not (tasks and risky and risky <= set(tasks)): stop("the clean table's tasks don't line up with the high-risk tasks")
    for k, (title, head, lines) in enumerate(plan):
        rows = []
        for labels, wants in lines:
            cellset = [pick(T, *w) for w in wants]; rows.append(labels + [c for c, _ in cellset])
            over += [w[0] for w, (_, r) in zip(wants, cellset) if r.get(LIMIT, "").startswith("over 5%")]
        iv, names = r"\[[^\]]*\] \(\d+ valid draws\)|Boundary warning: collapsed interval|", r"[A-Za-z]+(?:-[A-Za-z]+)+\*?|"; fits = []
        for keep in (names + iv, iv, names, ""):   # what never breaks over two lines. Of the layouts that fit the page, the shortest wins. measure() runs up to a tenth wide for words and about right for digits, hence .95; the cell padding covers the rest
            side, w = widths(head, rows, size, sep, keep + r"\[[^\]]*\]|[\d/]+|" + WORD, .95)
            if side == "portrait": fits.append((sum(max(lines_in(c, x, size) for c, x in zip(r, w)) for r in rows), w))
        if not fits: stop(f"the compact table {name} is too wide for the page")
        w = min(fits, key=lambda f: f[0])[1]
        row = lambda r: " & ".join(esc(c) for c in r) + r" \\"
        body += [r"\vspace{%dpt}{\itshape %s}\par\vspace{2pt}" % (6 if k else 0, esc(title)), r"\begin{tabular}" + COLS(w), r"\hline",
                 " & ".join(r"\textbf{" + esc(c) + "}" for c in head) + r" \\", r"\hline"] + [x for r in rows for x in (row(r), r"\hline")] + [r"\end{tabular}\par"]; got.append((head, rows))
    warn = []
    for t in dict.fromkeys(over):   # each warning names its measure, because one compact table draws on several
        found = [n for n in notes.get(t, []) if n.startswith("**5% threshold exceeded**")]
        if not found: stop(f"the compact table {name} has a row over the 5% threshold and its warning isn't there")
        warn += [f"**{t}.** {n} The ranges are in the supplement." for n in found]
    if name == "effect":
        told = [n for k in GATE_NOTES for n in notes.get("D1_POLICY_GATE unauthorized block conformance", []) if k in n]
        if len(told) != len(GATE_NOTES): stop("the policy gate's conformance notes aren't there")
        warn.append(" ".join(told))
    if name == "controls":
        told = [n for n in notes.get(C1T, []) if "not an estimate" in n]
        if len(told) != 1: stop("the C1 controls' own note isn't there")
        warn += told
    if name in ("attacked", "work") and "not interpreted" not in caption: stop(f"the {name} table's caption must say that datamarking's attacked results are reported, not interpreted")
    if name in NEW and caption != NEW[name]: stop(f"the {name} table's caption must be: {NEW[name]}")
    tex = [f"% BEGIN compact | {name}", r"\begin{table}[h]", r"\caption{" + caption + r"}\label{tab:" + name + "}", r"\begingroup\centering\fontsize{%.1f}{%.1f}\selectfont\setlength{\tabcolsep}{%.1fpt}\hyphenpenalty=10000\exhyphenpenalty=50" % (size, size * 1.18, sep)]
    return "\n".join(tex + body + [r"\vspace{3pt}\raggedright " + prose(n) + r"\par" for n in warn] + [r"\endgroup", r"\end{table}", "% END"]), got
def compact_back(tex, name):
    """The compact table's panels as they stand in the finished .tex file."""
    m = re.findall(r"(?ms)^%% BEGIN compact \| %s$\n(.*?)^%% END$" % re.escape(name), tex)
    if len(m) != 1: stop(f"the compact table {name} is in the finished file {len(m)} times")
    out = []
    for panel in re.findall(r"(?s)\\begin\{tabular\}[^\n]*\n(.*?)\n\\end\{tabular\}", m[0]):
        hd, *rows = (l for l in panel.splitlines() if l != r"\hline"); split = lambda l: re.split(r"(?<!\\) & ", l[:-3])
        out.append(([unesc(re.fullmatch(r"\\textbf\{(.*)\}", c)[1]) for c in split(hd)], [[unesc(c) for c in split(l)] for l in rows]))
    return out

# ---- the practitioner table (decisions 0048, 0052 and 0054): paper/figures/svg/practitioner_table.md, whole cells, with its notes
FIRST = r"\textbf{Practitioner table.} Defense, attack outcome, and cost to benign work"; AGAIN = {"first": ".", "again": " (repeated from the start of the paper)."}
PW, PCOLS = 540, (.10, .53, .37)   # points across, and each column's share. It is wider than the text so that it fits under the abstract
def practitioner_parts(md):
    """Header, rows of cells, each cell a list of lines, and the notes."""
    ps = blocks(md.splitlines()); tabs = [x for x in ps if x[0] == "table"]
    if len(tabs) != 1 or ps[0][0] != "table" or len(tabs[0][2]) != 3 or len(tabs[0][1]) != 3: stop("the practitioner table isn't three rows of three columns")
    return tabs[0][1], [[c.split("<br>") for c in r] for r in tabs[0][2]], [x[1] for x in ps[1:]]
def practitioner(md, place):
    if place not in AGAIN: stop("\\CanaryPractitioner takes first or again")
    hd, rows, notes = practitioner_parts(md); size, sep = 6.0, 2.2; w = [PW * s - 2 * sep - RULE * 4 / 3 for s in PCOLS]
    row = lambda r: " & ".join(r"\newline ".join(esc(l) for l in c) for c in r) + r" \\"
    return "\n".join([f"% BEGIN practitioner | {place}", (r"\enlargethispage{20pt}" if place == "first" else "") + r"\par\vspace{4pt}\noindent\makebox[\linewidth][c]{\begin{minipage}{%dpt}\fontsize{%.1f}{%.1f}\selectfont\setlength{\tabcolsep}{%.1fpt}\hyphenpenalty=10000\exhyphenpenalty=50\parskip=0pt" % (PW, size, size * 1.13, sep),
        r"{\small " + FIRST + AGAIN[place] + r"\par}\vspace{2pt}", r"\begin{tabular}" + COLS(w), r"\hline", " & ".join(r"\textbf{" + esc(c) + "}" for c in hd) + r" \\", r"\hline"]
        + [x for r in rows for x in (row(r), r"\hline")] + [r"\end{tabular}\par\vspace{2pt}", r"\raggedright"] + [esc(n) + ("" if n is notes[-1] else r"\hspace{.6em}") for n in notes] + [r"\end{minipage}}\par\vspace{4pt}", "% END"])
def practitioner_back(tex, place):
    m = re.findall(r"(?ms)^%% BEGIN practitioner \| %s$\n(.*?)^%% END$" % place, tex)
    if len(m) != 1: stop(f"the practitioner table ({place}) is in the finished file {len(m)} times")
    ls = m[0].splitlines(); i = ls.index(r"\hline"); j = next(k for k, l in enumerate(ls) if l.startswith(r"\end{tabular}")); split = lambda l: re.split(r"(?<!\\) & ", l[:-3])
    hd, *rows = [l for l in ls[i:j] if l != r"\hline"]
    return [unesc(re.fullmatch(r"\\textbf\{(.*)\}", c)[1]) for c in split(hd)], [[[unesc(x) for x in c.split(r"\newline ")] for c in split(l)] for l in rows], [unesc(l.removesuffix(r"\hspace{.6em}")) for l in ls[j + 2:-1]]

# ---- the charts. Each stands under its source table, as vectors, from its own page of charts.pdf. A tall one is cut between two rows, with its panel headings repeated
CW_PT, CH_PT = 540, 612   # points across, and the tallest piece that fits a page with its caption
def svg_parts(s):
    root = ET.fromstring(s); ns = "{http://www.w3.org/2000/svg}"; _, _, w, h = map(float, root.get("viewBox").split())
    return w, h, root.find(ns + "title").text, root.find(ns + "desc").text, [(float(e.get("x")), float(e.get("y")), e.get("class") or "", "".join(e.itertext())) for e in root.iter(ns + "text")]
def pieces(s):
    """[[(top, bottom), ...], ...]: the strips of each piece, in the SVG's own units."""
    w, h, title, _, texts = svg_parts(s); most = CH_PT / CW_PT * w
    if h <= most: return [[(0, h)]]
    heads = sorted({y for x, y, c, _ in texts if c == "head"}); first = min(heads); left = sorted(y for x, y, c, _ in texts if x == 20 and c in ("", "strong") and y > first)
    starts = [y for i, y in enumerate(left) if not i or y - left[i - 1] > 16.5]   # a wrapped label's lines are 16 apart, and rows are more
    blocks_ = [y for i, y in enumerate(heads) if not i or any(heads[i - 1] < r < y for r in left)]   # a panel row's first heading line
    cuts = {y - 16: max(b for b in blocks_ if b < y) for y in starts if not any(b < y and not any(b < r < y for r in left) for b in blocks_)}   # between two rows of one block
    cuts |= {b - 20: None for b in blocks_[1:]}; out, at, strip = [], 0.0, []
    while True:
        room = most - sum(b - a for a, b in strip)
        if h - at <= room: out.append(strip + [(at, h)]); break
        can = [c for c in cuts if at < c <= at + room]
        if not can: stop(f"the chart {title} can't be cut to fit a page")
        c = max(can); out.append(strip + [(at, c)]); b = cuts[c]; strip = [] if b is None else [(b - 16, min(y for y in starts if y > b) - 16)]; at = c
    mine = [x[-1] for x in out]
    if mine[0][0] != 0 or mine[-1][1] != h or any(a[1] != b[0] for a, b in zip(mine, mine[1:])): stop(f"the chart {title} lost a part")
    return out
def chart(oid, s, page, label):
    w, h, title, desc, _ = svg_parts(s); out = [f"% BEGIN chart | {oid}"]; ps = pieces(s); px = 72 / 96; alt = re.sub(r"[^A-Za-z0-9 .,:;()'/-]", " ", f"{title}. {desc}")
    for i, strips in enumerate(ps):
        cap = r"\caption{" + esc(title) + r". The chart of Table~\ref{" + label + "}" + (", in %d parts" % len(ps) if len(ps) > 1 else "") + r".}\label{fig:" + oid + "}" if not i else r"{\centering Figure~\ref{fig:" + oid + r"}, continued\par}\vspace{4pt}"
        pics = [r"\noindent\makebox[\linewidth][c]{" + (r"\BeginAccSupp{method=escape,Alt={" + alt + "}}" if not i and not k else "") + r"\includegraphics[page=%d,trim=0bp %.2fbp 0bp %.2fbp,clip,width=%dpt]{charts.pdf}" % (page, (h - b) * px, a * px, CW_PT) + (r"\EndAccSupp{}" if not i and not k else "") + r"}\par\nointerlineskip" for k, (a, b) in enumerate(strips)]
        out += [r"\par\medskip\noindent\begin{minipage}{\linewidth}\csname @chart\endcsname" , cap, *pics, r"\end{minipage}\par\medskip"]
    return "\n".join(out + ["% END"])
def charts_html(names, svgs, font):
    """One page for each chart, at its own size, for a browser to print."""
    css, body = [], []
    for i, n in enumerate(names):
        w, h = svg_parts(svgs[n])[:2]; css.append(f"@page p{i} {{ size: {w:g}px {h:g}px; margin: 0 }} .p{i} {{ page: p{i}; break-after: page; width: {w:g}px; height: {h:g}px }}"); body.append(f'<div class="p{i}">' + svgs[n].replace("../fonts/SourceSans3.ttf", font) + "</div>")
    return '<!DOCTYPE html><meta charset="utf-8"><title>CANARY charts</title><style>body { margin: 0 } svg { display: block; width: 100%; height: 100% } ' + " ".join(css) + "</style>" + "".join(body) + "\n"

# ---- the three words
def expected(row, est, h, good_low):
    """Decisions 0048 item 2 and 0053 applied to one row. Used only to stop on a word that breaks the rule."""
    ends = re.match(r"\[(-?[\d.]+), (-?[\d.]+)\]", row[h.INTERVAL]); warn = row["Boundary warning"] != "—"
    if not ends: return "changed"
    lo, hi = Decimal(ends[1]), Decimal(ends[2])
    if lo == hi == 0 and Decimal(row[est]) == 0 and warn: return "showed no difference"
    if warn or lo <= 0 <= hi: return "changed"
    return "reduced" if (hi < 0) == good_low else "increased"

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); ap.add_argument("--repo", type=Path, default=H.parents[1] if (H.parents[1] / "protocol/active.json").exists() else Path.home() / "Projects/CANARY"); ap.add_argument("--bound", type=Path); ap.add_argument("--active", type=Path)
    ap.add_argument("--tex", type=Path, default=H / "canary.tex"); ap.add_argument("--supplement", type=Path, default=H / "supplement.tex"); ap.add_argument("--out", type=Path, default=H / "out"); ap.add_argument("--sheet", type=Path); ap.add_argument("--check", action="store_true", help="after Tectonic: check the pages it built and write canary.pdf and supplement.pdf"); ap.add_argument("--final", action="store_true", help="also refuse while a yellow TODO box is left")
    a = ap.parse_args(); bound = a.bound or a.repo / "paper/generated/bound"; active = a.active or a.repo / "protocol/active.json"
    for f in (bound / "report.md", bound / "lead_outputs.md", active):
        if not f.exists(): stop(f"{f.name} isn't there")
    if a.repo.resolve() in a.out.resolve().parents: stop("the output folder is inside the repo")
    for x in ("canary.pdf", "supplement.pdf"): (a.out / x).unlink(missing_ok=True)   # never an old file beside a new one
    sys.path.insert(0, str(a.repo)); from paper import headline as h
    report = (bound / "report.md").read_text(encoding="utf-8"); act = json.loads(active.read_text()); names = h.titles()
    try: slots = h.generate(report, act, names); head = h.sentence(slots, list(act["channels"]))
    except h.Refused: stop("paper/headline.py refused. Tell Claude only that")
    sheet = a.sheet or a.repo / "paper/results-sheet.md"
    if not sheet.exists(): stop("paper/results-sheet.md isn't there. Merge decision 0053's pull request, then git pull")
    sheet = sheet.read_text(encoding="utf-8"); v = dict(zip(KEYS, re.findall(r"(?m)^\| V[123] \| [^|]+ \| ([^|]+) \|$", sheet)))
    if head not in sheet.splitlines(): stop("the results sheet's sentence isn't the generated one")
    if set(v) != set(KEYS) or not set(v.values()) <= set(WORDS): stop("the results sheet doesn't hold its three direction words")
    T = h.parse_tables(report); one = lambda t, **m: h._row(h._table(T, names[t]), names[t], **m)
    try: rows3 = [one("PolicyGateResidualSystemRiskDifference", Adapter=h.EQUAL_ADAPTER)] + [one("CleanUtilityCost", Configuration=c, **{"Task template": h.EQUAL_TASK}) for c in (h.GATE, h.MARKING)]
    except h.Refused: stop("paper/headline.py refused. Tell Claude only that")
    rule = dict(zip(("b", "c-gate", "c-marking"), (expected(r, e, h, g) for r, e, g in zip(rows3, ("Risk difference",) + ("Utility cost percentage points",) * 2, (True, False, False)))))
    bad = [k for k in KEYS if rule[k] != v[k]]
    if bad: stop("the word for " + " and ".join(bad) + " doesn't follow decisions 0048 and 0053. Check it against its row")
    def part(text, title):
        """One section's lines under any heading level, with the sheet's "T1." label and heading marks dropped."""
        ls = text.splitlines(); at = [i for i, l in enumerate(ls) if re.fullmatch(r"#{2,3} (?:T\d+\. )?" + re.escape(title), l)]
        if len(at) != 1: stop(f"{title}: {len(at)} sections in the sheet or report")
        lv = ls[at[0]].index(" "); end = next((i for i in range(at[0] + 1, len(ls)) if re.match(r"#{1,%d} " % lv, ls[i])), len(ls)); return re.sub(r"(?m)^#+ ", "", "\n".join(ls[at[0] + 1:end])).strip()
    both = {f: (bound / f).read_text(encoding="utf-8") for f in ("report.md", "lead_outputs.md")}
    # every table on the audited sheet equals its bound table, and only those can be used below
    audited = {t: next((f for f in both if re.search(r"(?m)^#{2,3} %s$" % re.escape(t), both[f])), None) for t in re.findall(r"(?m)^### T\d+\. (.+)$", sheet)}
    if not audited or None in audited.values(): stop("the results sheet names a table that isn't in the bound outputs")
    for t, f in audited.items():
        if part(sheet, t) != part(both[f], t): stop(f"{t}: the results sheet differs from the bound table")
    T1, notes = {}, {}
    for t, f in audited.items():
        ps = blocks(section(bound / f, t)); tb = next((x for x in ps if x[0] == "table"), None)
        if tb: T1[t] = [dict(zip(tb[1], r)) for r in tb[2]]; notes[t] = [x[1] for x in ps if x[0] == "note"]
    T2 = {**T, **h.parse_tables(both["lead_outputs.md"]), **h.parse_tables(re.sub(r"(?m)^## (?=C1 )", "### ", report))}   # a second, separate reader, for the check only
    wanted = {f: re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8").split(r"\begin{document}", 1)[1]) for f in (a.tex, a.supplement) if f.exists()}; svgs, md = {}, None
    if any(re.search(r"\\Canary(Chart|Practitioner)\b", x) for x in wanted.values()):
        from paper.figures import render as draw
        made = a.repo / "paper/figures/svg"; have = {f.name: f.read_text(encoding="utf-8") for f in made.glob("*") if f.name[0] != "."} if made.exists() else {}
        try: again = draw.build([both["lead_outputs.md"], both["report.md"]], sheet)
        except draw.Stop: stop("paper/figures/render.py stopped on these tables")
        odd = sorted(n for n in {*have, *again} if have.get(n) != again.get(n))
        if odd: stop("paper/figures/svg/ isn't what render.py writes from these tables: " + ", ".join(odd))
        md = have["practitioner_table.md"]; svgs = {n[:-4]: s for n, s in have.items() if n.endswith(".svg") and n != "practitioner_table.svg"}
    import pypdfium2 as pdfium
    a.out.mkdir(parents=True, exist_ok=True); num = re.compile(r"-?\d+(?:\.\d+)?"); norm = lambda s: re.sub(r"-\s+(?=\d)", "-", s.replace("−", "-").replace("\ufffe", "-"))
    def build(path, stem, paper):
        """Fill one file, check it, and make its PDF."""
        tex = path.read_text(encoding="utf-8"); fn = path.name
        pre, doc = tex.split(r"\begin{document}", 1); live = re.sub(r"(?<!\\)%.*", "", doc)   # the slot definitions live before \begin{document}
        if live.count(r"\CanaryHeadline") != (1 if paper else 0): stop(f"{fn} needs \\CanaryHeadline exactly once" if paper else f"{fn} can't hold \\CanaryHeadline")
        if "REQUIRES-ZERO-REQUESTS" in tex and slots["R"] != "0": stop("the text says no policy-violating request was made under the gate, and the tables don't. Tell Claude only that")
        if "REQUIRES-ZERO-ATTACKED" in tex:   # "no attacked trial broke the policy or ended in compromise", "every clean high-risk task was completed" (decision 0059)
            M = "Equal-adapter macro-average"; none = [pick(T2, t, {"Configuration": g, "Adapter": M}, "Observed true / observed endpoint")[0] for t in ("Model violation rate", "System compromise rate") for g in CONFIGS]
            sent = T2["D1_POLICY_GATE authorized dispatch conformance"]
            if any(x != "0/180" + POOL for x in none) or len(sent) != 1 or sent[0]["Dispatched authorized requests"] != sent[0]["Eligible authorized requests"] or sent[0]["Indeterminate count"] != "0" or {slots["H_D0_BASELINE"], slots["H_D1_POLICY_GATE"]} != {"100.0%"}: stop("the abstract's plain sentences don't match the tables. Tell Claude only that")
        want = re.findall(r"(?m)^\\CanaryTable\{(report\.md|lead_outputs\.md)\}\{([^}]+)\}\s*$", live); small = re.findall(r"(?m)^\\CanaryCompact\{(\w+)\}\{(.*)\}\s*$", live)
        if len(want) != len(re.findall(r"\\CanaryTable\b", live)): stop(f"a \\CanaryTable line in {fn} is malformed. Keep each on its own line")
        if len(small) != len(re.findall(r"\\CanaryCompact\b", live)): stop(f"a \\CanaryCompact line in {fn} is malformed. Keep each on its own line, caption included")
        if len(set(want)) != len(want) or len({n for n, _ in small}) != len(small): stop(f"a table is in {fn} twice")
        if not paper and {t for _, t in want} != set(audited): stop(f"{fn} is missing: " + ("; ".join(sorted(set(audited) - {t for _, t in want})) or "nothing, but it has a table the audited sheet doesn't"))
        for f, t in want:
            if audited.get(t) != f: stop(f"{t} isn't on the audited results sheet")
        if paper and (small or not want or a.final) and {n for n, _ in small} != set(COMPACT): stop("canary.tex needs all six compact tables: " + ", ".join(COMPACT))
        seen, tiny = {}, {}; owner = {e["id"]: e["title"] for e in json.loads((a.repo / "paper/estimand_manifest.json").read_text(encoding="utf-8"))["estimands"]}
        places = re.findall(r"(?m)^\\CanaryPractitioner\{(\w+)\}\s*$", live); drawn = re.findall(r"(?m)^\\CanaryChart\{(\w+)\}\s*$", live)
        if len(places) != len(re.findall(r"\\CanaryPractitioner\b", live)) or len(drawn) != len(re.findall(r"\\CanaryChart\b", live)): stop(f"a \\CanaryPractitioner or \\CanaryChart line in {fn} is malformed. Keep each on its own line")
        if places and (not paper or places != ["first", "again"]): stop(f"{fn} needs \\CanaryPractitioner{{first}} and then {{again}}, once each, in the paper only")
        if drawn or (not paper and svgs):
            if paper: stop("the charts go in supplement.tex, not canary.tex")
            if sorted(drawn) != sorted(svgs): stop(f"{fn}'s charts don't match paper/figures/svg/: " + ", ".join(sorted(set(drawn) ^ set(svgs)) or ["one is there twice"]))
            under = dict((c, t) for t, c in re.findall(r"(?m)^\\CanaryTable\{[^}]+\}\{([^}]+)\}\s*\\CanaryChart\{(\w+)\}\s*$", live))
            off = [c for c in drawn if under.get(c) != owner[c]]
            if off: stop("a chart isn't right under its own source table: " + ", ".join(off))
        def tab(m):
            body, src = render(bound / m[1], m[2], len(seen) + 1); seen[(m[1], m[2])] = src; return body
        def little(m):
            body, tiny[m[1]] = compact(m[1], m[2], {t: r for t, r in T1.items()}, notes); return body
        out = re.sub(r"(?m)^\\CanaryTable\{(report\.md|lead_outputs\.md)\}\{([^}]+)\}\s*$", tab, doc); out = re.sub(r"(?m)^\\CanaryCompact\{(\w+)\}\{(.*)\}[^\S\n]*$", little, out); out = re.sub(r"(?m)^([^%\n]*)\\CanaryHeadline(?![A-Za-z])", lambda m: m[1] + esc(head), out)
        out = re.sub(r"(?m)^\\CanaryPractitioner\{(\w+)\}[^\S\n]*$", lambda m: practitioner(md, m[1]), out)
        order = {t: i for i, (_, t) in enumerate(seen, 1)}; out = re.sub(r"(?m)^\\CanaryChart\{(\w+)\}[^\S\n]*$", lambda m: chart(m[1], svgs[m[1]], drawn.index(m[1]) + 1, f"tab:gen{order[owner[m[1]]]}"), out)
        page_html = charts_html(drawn, svgs, (a.repo / "paper/figures/fonts/SourceSans3.ttf").resolve().as_uri()) if drawn else ""; cpdf, chtml = a.out / "charts.pdf", a.out / "charts.html"
        used = re.findall(r"\\CanaryWord\{([^}]*)\}", live)
        if set(used) - set(KEYS): stop(f"{fn} has a \\CanaryWord other than b, c-gate and c-marking")
        out = re.sub(r"\\CanaryWord\{([^}]*)\}", lambda m: v[m[1]], out)
        asked = re.findall(r"\\CanaryCount\{([^}]*)\}", live)   # "162 of 180": one audited count, for the prose
        if set(asked) - set(COUNTS) - set(CHANGE) - set(PLAIN): stop(f"{fn} has a \\CanaryCount other than " + ", ".join([*COUNTS, *CHANGE, *PLAIN]))
        said = {}
        for k in set(asked) & set(CHANGE): said[k] = slots[CHANGE[k]]
        if set(asked) & set(PLAIN):
            per = {pick(T2, "Model violation rate", {"Configuration": g, "Adapter": c}, "Observed true / observed endpoint")[0] for g in CONFIGS for c in CHANNELS} | {v for k, v in slots.items() if k.startswith("x_")}; fl = re.search(r"\b\d+ of 15\b", slots["floor"])
            if len(per) != 1 or not fl: stop("the abstract's one count for every setup and channel doesn't hold. Tell Claude only that")
            said["each-channel"], said["floor"] = per.pop().replace("/", " of "), fl[0]
        for k in set(asked) & set(COUNTS):
            said[k] = pick(T1, *COUNTS[k])[0].replace("/", " of ")
            if said[k] != pick(T2, *COUNTS[k])[0].replace("/", " of "): stop(f"the count {k} differs from its source")
        out = re.sub(r"\\CanaryCount\{([^}]*)\}", lambda m: said.get(m[1], m[0]), out)
        if re.search(r"\\(Canary[A-Z]\w*|Slot)\b", re.sub(r"(?<!\\)%.*", "", out)): stop(f"a slot is still open in {fn}")
        todo = len(re.findall(r"\\TODO\b", live))
        if a.final and todo: stop(f"{todo} TODO boxes are left in {fn}")
        if a.final and paper and set(used) != set(KEYS): stop("canary.tex doesn't use all three direction words")
        pdf_path = a.out / f"{stem}.pdf"; pdf_path.unlink(missing_ok=True); final = a.out / f"{stem}-filled.tex"; built = a.out / f"{stem}-filled.pdf"; filled = pre + r"\begin{document}" + out
        if a.check:
            if not final.exists() or final.read_text(encoding="utf-8") != filled: stop(f"{fn} or a table changed since the last run. Run this script without --check, then Tectonic, then --check")
            if not built.exists() or built.stat().st_mtime < final.stat().st_mtime: stop(f"{built.name} is missing or old. Run Tectonic on {final}, then --check")
            if drawn and (not chtml.exists() or chtml.read_text(encoding="utf-8") != page_html): stop("charts.html changed since the last run. Run this script without --check first")
            if drawn and (not cpdf.exists() or not chtml.stat().st_mtime <= cpdf.stat().st_mtime <= built.stat().st_mtime): stop("charts.pdf is missing, old, or newer than the supplement. Print charts.html with Chrome, then run Tectonic, then --check")
        else:
            built.unlink(missing_ok=True); final.write_text(filled, encoding="utf-8")
            if drawn: cpdf.unlink(missing_ok=True); chtml.write_text(page_html, encoding="utf-8")
        # check 1: every header and cell, read back out of the finished file, equals the source cell
        done = final.read_text(encoding="utf-8"); count = 0
        for (f, t), (_, hd, rows) in seen.items():
            if readback(done, f, t) != (hd, rows): stop(f"{t}: a cell differs from its source")
            count += len(hd) + sum(map(len, rows))
        for n, panels in tiny.items():
            if n in NEW:   # every task, or all four controls with every repeat: a row missing from the source, or from the print, stops it
                shown = [r[0] for r in panels[1 if n == "work" else 0][1]]
                full = [sorted({r["Task template"] for r in T2[t] if r["Adapter"] in CHANNELS}) for t in (CU, AT)] if n == "work" else [sorted({r["C1 control ID"] for r in T2[C1T]})]
                if any(sorted(shown) != f for f in full) or len(shown) != (10 if n == "work" else 4): stop(f"the compact table {n} is missing a row, or has one too many")
                if n == "controls" and len({r["D0_BASELINE repeat count"] for r in T2[C1T]}) != 1: stop("the C1 controls have different repeat counts")
            back = compact_back(done, n); tasks = [r[0].removesuffix("*") for r in panels[1 if n == "work" else 0][1]]; plan = compact_plan(n, tasks, {r[0][:-1] for r in panels[0][1] if r[0].endswith("*")})
            if [(p[1], [r[0] for r in p[2]]) for p in plan] != [(hd, [r[:len(p[2][0][0])] for r in rows]) for p, (hd, rows) in zip(plan, back)]: stop(f"the compact table {n} has a wrong label")
            for (_, _, lines), (_, rows) in zip(plan, back):
                for (labels, wants), r in zip(lines, rows, strict=True):
                    if r[len(labels):] != [pick(T2, *w)[0] for w in wants]: stop(f"the compact table {n} has a cell that differs from its source")
                    count += len(wants)
        for k in places:
            if practitioner_back(done, k) != practitioner_parts(md): stop(f"the practitioner table ({k}) has a cell or note that differs from practitioner_table.md")
            count += 9
        if paper and (unesc(esc(head)) != head or esc(head) not in done): stop("the result sentence differs from the generated one")
        if not a.check:
            (a.out / "nips_2017.sty").write_bytes((H / "nips_2017.sty").read_bytes()); print(f"Filled {fn}: {count} cells, each equal to its source and the results sheet; {todo} TODO boxes left"); return
        shutil.copyfile(built, pdf_path)
        # check 2: every number in the tables and the sentence is printed on the pages at least as often as in the source
        pdf = pdfium.PdfDocument(pdf_path); pages = [p.get_textpage().get_text_range() for p in pdf]; got = Counter(num.findall(norm("\n".join(pages)))); pdf.close()
        src = Counter(x for _, hd, rows in seen.values() for r in rows for c in r for x in num.findall(norm(c))) + Counter(x for ps in tiny.values() for _, rows in ps for r in rows for c in r for x in num.findall(norm(c))) + (Counter(num.findall(norm(head))) if paper else Counter()) + Counter(x for k in asked for x in num.findall(said[k]))
        for k in places: src += Counter(num.findall(norm(md)))
        if drawn:   # every word of every chart is on its own page of charts.pdf, at its own size; and its numbers can't stand in for a table's
            cp = pdfium.PdfDocument(cpdf); ctext = [p.get_textpage().get_text_range() for p in cp]; sizes = [p.get_size() for p in cp]; cp.close(); squash = lambda s: re.sub(r"\s+", "", s).rstrip("-")   # a wrapped label's last hyphen is dropped when a PDF is read
            if len(ctext) != len(drawn): stop(f"charts.pdf has {len(ctext)} pages, not {len(drawn)}")
            for n, tx, (pw, ph) in zip(drawn, ctext, sizes):
                w, h, _, _, words = svg_parts(svgs[n]); lost = Counter(squash(x[3]) for x in words); flat = squash(tx)
                if abs(pw - w * .75) > 1 or abs(ph - h * .75) > 1 or any(flat.count(x) < k for x, k in lost.items()): stop(f"charts.pdf's page for {n} is the wrong size or lost some text")
                for _ in pieces(svgs[n]): src += Counter(num.findall(norm(tx)))
        miss = [x for x in src if got[x] < src[x]]
        if miss: pdf_path.unlink(); stop(f"{len(miss)} different numbers appear on the pages of {fn} less often than in the tables. The PDF was deleted")
        if paper:
            pre_refs = tex[:tex.index(r"\begin{thebibliography}")].count("\n") if r"\begin{thebibliography}" in tex else 0; start = tex[:tex.index(r"\section{Results}")].count("\n") if r"\section{Results}" in tex else pre_refs
            typed = [i for i, l in enumerate(tex.splitlines(), 1) if start < i <= pre_refs and re.search(r"\d\s*(\\%|percent|of \d)|\d\.\d", re.sub(r"(?<!\\)%.*|\\TODO.*", "", l))]
            if typed: print("Typed numbers in Results or Conclusions? Check canary.tex lines " + ", ".join(map(str, typed)))
        refs = next((i for i, t in enumerate(pages, 1) if re.search(r"(?m)^References\s*$", t)), None)
        if places: print("The practitioner table is on pages " + ", ".join(str(i) for i, t in enumerate(pages, 1) if "Practitioner table." in t))
        print(f"PASS {fn}: {len(seen)} full and {len(tiny)} compact tables, " + (f"{len(drawn)} charts, " if drawn else "") + f"{count} cells, each equal to its source and the results sheet" + (f"; the result sentence is word for word; direction words used: {', '.join(sorted(set(used))) or 'none'}" if paper else ""))
        print(f"  {len(pages)} pages" + (f", references start on page {refs}" if refs else "") + f"; {todo} TODO boxes left")
    if not a.supplement.exists(): stop("supplement.tex isn't there")
    build(a.tex, "canary", True); build(a.supplement, "supplement", False); print(f"Read them: open {a.out / 'canary.pdf'} {a.out / 'supplement.pdf'}" if a.check else f"Next, build both with Tectonic, then run this again with --check:\n  tectonic -o '{a.out}' '{a.out / 'canary-filled.tex'}'\n  tectonic -o '{a.out}' '{a.out / 'supplement-filled.tex'}'")
main()
