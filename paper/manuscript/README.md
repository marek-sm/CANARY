# The CANARY paper

The paper and its supplement. The supplement prints all 25 audited tables in full ([decision 0054](../../docs/decisions/0054-compact-tables-and-supplement.md)).

This version goes with the later tag `v1.0.0-figures`. It adds the practitioner table to the paper and the 18 charts to the supplement, and it gives Miles Schulist's name and email. The [check record](../../docs/evidence/addendum-2026-12-30/README.md) lists every change to their text since the release. The release's own version is at the tag [`v1.0.0`](https://github.com/marek-sm/CANARY/releases/tag/v1.0.0).

| File | What it is |
|---|---|
| [`canary.pdf`](canary.pdf) | The paper |
| [`supplement.pdf`](supplement.pdf) | The supplement |
| [`canary.tex`](canary.tex), [`supplement.tex`](supplement.tex) | Their source text. Every result is a named slot, so no result number is typed |
| [`fill_tex.py`](fill_tex.py) | Copies whole cells from the audited [results sheet](../results-sheet.md) and [bound tables](../generated/bound/report.md) into the slots, with the practitioner table and the charts from [`paper/figures/svg/`](../figures/svg/). It checks each one against its source, and checks the pages of both PDFs |

`LICENSE` doesn't cover the paper or the supplement.

## Rebuild both PDFs

You need Python with `pypdfium2`, [Tectonic](https://tectonic-typesetting.github.io/), Google Chrome or Chromium, and the NeurIPS 2017 style file, which isn't ours to redistribute. From the repository root:

```bash
pip install pypdfium2
curl -o paper/manuscript/nips_2017.sty https://media.nips.cc/Conferences/NIPS2017/Styles/nips_2017.sty
python paper/manuscript/fill_tex.py --out ../canary-paper-build
B="$(cd ../canary-paper-build && pwd)"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --user-data-dir="$(mktemp -d)" --allow-file-access-from-files --no-pdf-header-footer --print-to-pdf="$B/charts.pdf" "file://$B/charts.html"
tectonic -o ../canary-paper-build ../canary-paper-build/canary-filled.tex
tectonic -o ../canary-paper-build ../canary-paper-build/supplement-filled.tex
python paper/manuscript/fill_tex.py --out ../canary-paper-build --check
```

The output folder has to be outside the repository. On Linux, use `chromium` or `google-chrome` for the Chrome command, which prints the charts to one PDF. The script starts no other program, so you run Chrome and Tectonic yourself. It stops if a table differs from its source.
