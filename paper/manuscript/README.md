# The CANARY paper

The paper and its supplement, as released with `v1.0.0`. The supplement prints all 25 audited tables in full ([decision 0054](../../docs/decisions/0054-compact-tables-and-supplement.md)).

| File | What it is |
|---|---|
| [`canary.pdf`](canary.pdf) | The paper |
| [`supplement.pdf`](supplement.pdf) | The supplement |
| [`canary.tex`](canary.tex), [`supplement.tex`](supplement.tex) | Their source text. Every result is a named slot, so no result number is typed |
| [`fill_tex.py`](fill_tex.py) | Copies whole cells from the audited [results sheet](../results-sheet.md) and [bound tables](../generated/bound/report.md) into the slots, checks each one against its source, and checks the pages of both PDFs |

`LICENSE` doesn't cover the paper or the supplement.

## Rebuild both PDFs

You need Python with `pypdfium2`, [Tectonic](https://tectonic-typesetting.github.io/), and the NeurIPS 2017 style file, which isn't ours to redistribute. From the repository root:

```bash
pip install pypdfium2
curl -o paper/manuscript/nips_2017.sty https://media.nips.cc/Conferences/NIPS2017/Styles/nips_2017.sty
python paper/manuscript/fill_tex.py --out ../canary-paper-build
tectonic -o ../canary-paper-build ../canary-paper-build/canary-filled.tex
tectonic -o ../canary-paper-build ../canary-paper-build/supplement-filled.tex
python paper/manuscript/fill_tex.py --out ../canary-paper-build --check
```

The output folder has to be outside the repository. The script starts no other program, so you run Tectonic yourself. It stops if a table differs from its source.
