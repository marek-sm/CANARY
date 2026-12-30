# CANARY Paper and Accessible Report Inputs

This directory contains structure and generated-output scaffolding for the
designated paper leads, and the finished paper in `manuscript/`. It holds no
hand-entered results.

- [`manuscript/`](manuscript/README.md) holds the paper, its supplement, and
  the script that fills in their audited numbers, added at the release freeze.
- [`outline.md`](outline.md) follows the ten-section structure in `SPEC.md`
  Section 14 and identifies the technical-input owner for each section.
- [`w8-t1-method-notes.md`](w8-t1-method-notes.md) supplies draft agent, tool,
  task, and utility notes with linked implementation evidence and limitations;
  the paid-evidence review and freeze remain pending.
- [`estimand_manifest.json`](estimand_manifest.json) reserves accessible output
  structures for the predeclared estimands and diagnostic outputs in `SPEC.md`
  Section 10.
- [`generated/estimand_shells.md`](generated/estimand_shells.md) is generated
  from that manifest and intentionally contains no data.
- [`output_pipeline_freeze.json`](output_pipeline_freeze.json) is W8-T5's
  reproducible hash record for the accessible pre-results shell pipeline.
- [`w9-t5-pre-results-handoff.md`](w9-t5-pre-results-handoff.md) routes the
  frozen component-method and related-work inputs to the designated paper leads
  and records T5's result-independent accessibility boundaries.
- [`venue-checklists.md`](venue-checklists.md) maps the NeurIPS paper
  checklist and the IEEE conference-paper structure to the `SPEC.md` sections
  and artifacts that answer them, and marks what is still open. It makes no
  venue claim.
- [`headline.py`](headline.py) fills `SPEC.md` Section 1's floor-form result
  sentence from `generated/bound/report.md` and `protocol/active.json`, and
  prints the cells decision 0048 item 2's direction-verb rule reads, choosing no
  verb. Only the project lead runs it on the bound report, outside any AI
  session; `tests/test_headline.py` runs on synthetic fixtures only (decision
  0049).

Regenerate the shells with:

```bash
python -m analysis.report_shells
```

Check that the committed artifact is current with:

```bash
python -m analysis.report_shells --check
python -m analysis.output_pipeline_freeze --check
```

The project lead owns the thesis, protocol/metric wording, numerical claims,
and limitations approval. The designated paper leads own prose assembly,
editing, venue formatting, and submission. Decision 0053 has the project
lead write the final manuscript's prose. T5 supplies accessible structure,
figures, captions, alt text, and release packaging; this scaffold does not
transfer scientific or manuscript ownership.
