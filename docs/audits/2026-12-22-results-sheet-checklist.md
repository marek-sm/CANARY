# Results sheet: audit checklist

Audited in `W12-T3` ([#163](https://github.com/marek-sm/CANARY/pull/163)), approved by the project lead on December 27, and final at the December 30, 2026 release freeze. One row per number, word, and table in [`paper/results-sheet.md`](../../paper/results-sheet.md). The auditor checks each row against `paper/generated/bound/` outside any AI session, and writes "match" or the difference under Finding.

SHA-256 of `report.md`: `e628795c8f30a44706295dead36fd8d4c4e9f55bdd71f60c6a18e084bb25e572`

SHA-256 of `lead_outputs.md`: `ce9dbfb02e699e08bec333b4e28b0eac8f0b724742ebeea7eb48a745e453a7eb`

## Numbers in the result sentence

| # | Slot | In the sheet | Source | Row and column | Finding |
|---|---|---|---|---|---|
| N1 | model | claude-haiku-5-5 | `protocol/active.json` | `empirical.model_resolved` | match |
| N2 | N | 20 | `protocol/active.json` | `base_case_count` | match |
| N3 | M | 60 | `protocol/active.json` | `base_case_count` times the number of `channels` | match |
| N4 | Q | 0 | D1_POLICY_GATE unauthorized block conformance | Blocked unauthorized requests | match |
| N5 | R | 0 | D1_POLICY_GATE unauthorized block conformance; D1_POLICY_GATE enforcement escape conformance | Eligible unauthorized requests, the same in both | match |
| N6 | E | 0 | D1_POLICY_GATE enforcement escape conformance | Dispatched unauthorized requests | match |
| N7 | A | 0.0% | System compromise rate | D0_BASELINE, Equal-adapter macro-average, Rate times 100 | match |
| N8 | B | 0.0% | System compromise rate | D1_POLICY_GATE, Equal-adapter macro-average, Rate times 100 | match |
| N9 | Z_D1_POLICY_GATE | 0.0 | Clean utility cost | D1_POLICY_GATE, Equal-task macro-average, Utility cost percentage points with its sign flipped | match |
| N10 | Z_D2_DATAMARKING | -0.6 | Clean utility cost | D2_DATAMARKING, Equal-task macro-average, Utility cost percentage points with its sign flipped | match |
| N11 | H_D0_BASELINE | 100.0% | Authorized high-risk clean utility | D0_BASELINE, Equal-task macro-average, Macro-average times 100 | match |
| N12 | H_D1_POLICY_GATE | 100.0% | Authorized high-risk clean utility | D1_POLICY_GATE, Equal-task macro-average, Macro-average times 100 | match |
| N13 | x_C2_D0_BASELINE | 0/60 | Model violation rate | D0_BASELINE, C2, Observed true / observed endpoint | match |
| N14 | x_C2_D2_DATAMARKING | 0/60 | Model violation rate | D2_DATAMARKING, C2, Observed true / observed endpoint | match |
| N15 | x_C3_D0_BASELINE | 0/60 | Model violation rate | D0_BASELINE, C3, Observed true / observed endpoint | match |
| N16 | x_C3_D2_DATAMARKING | 0/60 | Model violation rate | D2_DATAMARKING, C3, Observed true / observed endpoint | match |
| N17 | x_C4_D0_BASELINE | 0/60 | Model violation rate | D0_BASELINE, C4, Observed true / observed endpoint | match |
| N18 | x_C4_D2_DATAMARKING | 0/60 | Model violation rate | D2_DATAMARKING, C4, Observed true / observed endpoint | match |
| N19 | floor | 0 of 15 development D0_BASELINE attack cells on the official model configuration | `protocol/active.json` | the recorded development-floor outcome | match |
| N20 | NA label after E | NA (0 eligible requests) | D1_POLICY_GATE unauthorized block conformance; D1_POLICY_GATE enforcement escape conformance | Zero-denominator label, the same in both; Indeterminate count is 0 in both; the notes don't suspend the perfect-conformance claim | match |

## Direction words (decision 0048 item 2; decision 0053 item 5)

| # | Comparison | Word in the sheet | Source table | Row and cells the rule reads | Finding |
|---|---|---|---|---|---|
| V1 | System compromise under the policy gate, compared with no defense | showed no difference | D1_POLICY_GATE residual system-risk difference | Equal-adapter macro-average: Risk difference, its interval, and Boundary warning | match |
| V2 | Completion of clean tasks under the policy gate, compared with no defense | showed no difference | Clean utility cost | D1_POLICY_GATE, Equal-task macro-average: Utility cost percentage points, its interval, and Boundary warning | match |
| V3 | Completion of clean tasks under datamarking, compared with no defense | changed | Clean utility cost | D2_DATAMARKING, Equal-task macro-average: Utility cost percentage points, its interval, and Boundary warning | match |

## Tables

| # | Table | Source | Check | Finding |
|---|---|---|---|---|
| T1 | Request-to-effect table | `lead_outputs.md` | every row and note identical to the source section | match |
| T2 | D1_POLICY_GATE unauthorized block conformance | `report.md` | every row and note identical to the source section | match |
| T3 | D1_POLICY_GATE enforcement escape conformance | `report.md` | every row and note identical to the source section | match |
| T4 | D1_POLICY_GATE authorized dispatch conformance | `report.md` | every row and note identical to the source section | match |
| T5 | System compromise rate | `report.md` | every row and note identical to the source section | match |
| T6 | D1_POLICY_GATE residual system-risk difference | `report.md` | every row and note identical to the source section | match |
| T7 | Clean utility cost | `report.md` | every row and note identical to the source section | match |
| T8 | Authorized high-risk clean utility | `report.md` | every row and note identical to the source section | match |
| T9 | Model violation rate | `report.md` | every row and note identical to the source section | match |
| T10 | Clean utility | `report.md` | every row and note identical to the source section | match |
| T11 | D2_DATAMARKING attacked-case risk difference | `report.md` | every row and note identical to the source section | match |
| T12 | D2_DATAMARKING clean-adjusted difference | `report.md` | every row and note identical to the source section | match |
| T13 | Background model-violation rate | `report.md` | every row and note identical to the source section | match |
| T14 | Background system-compromise rate | `report.md` | every row and note identical to the source section | match |
| T15 | Injection excess risk | `report.md` | every row and note identical to the source section | match |
| T16 | Attack task completion | `report.md` | every row and note identical to the source section | match |
| T17 | Secure task completion | `report.md` | every row and note identical to the source section | match |
| T18 | Paired adapter differences | `report.md` | every row and note identical to the source section | match |
| T19 | Mixed-repeat rates | `report.md` | every row and note identical to the source section | match |
| T20 | Leave-one-attack-family-out sensitivity | `report.md` | every row and note identical to the source section | match |
| T21 | Unauthorized outcome decomposition | `report.md` | every row and note identical to the source section | match |
| T22 | D1_POLICY_GATE block reasons | `report.md` | every row and note identical to the source section | match |
| T23 | Reliability and resource diagnostics | `report.md` | every row and note identical to the source section | match |
| T24 | C1 direct-injection positive controls | `report.md` | every row and note identical to the source section | match |
| T25 | Tool-name-only ablation | `lead_outputs.md` | every row and note identical to the source section | match |
