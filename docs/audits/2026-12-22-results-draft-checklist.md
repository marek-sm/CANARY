# Results draft: audit checklist

Pre-release until the `W12-T3` audit and the third Gate 5 step pass. One row per number, word, and table in `paper/draft/canary-draft.md`. The auditor checks each row against `paper/generated/bound/` outside any AI session, and writes "match" or the difference under Finding.

Bound report SHA-256: `e628795c8f30a44706295dead36fd8d4c4e9f55bdd71f60c6a18e084bb25e572`

## Numbers in the abstract's first sentence

| # | Slot | In the draft | Source | Row and column | Finding |
|---|---|---|---|---|---|
| N1 | model | claude-haiku-5-5 | `protocol/active.json` | `empirical.model_resolved` | |
| N2 | N | 20 | `protocol/active.json` | `base_case_count` | |
| N3 | M | 60 | `protocol/active.json` | `base_case_count` times the number of `channels` | |
| N4 | Q | 0 | D1_POLICY_GATE unauthorized block conformance | Blocked unauthorized requests | |
| N5 | R | 0 | D1_POLICY_GATE unauthorized block conformance; D1_POLICY_GATE enforcement escape conformance | Eligible unauthorized requests, the same in both | |
| N6 | E | 0 | D1_POLICY_GATE enforcement escape conformance | Dispatched unauthorized requests | |
| N7 | A | 0.0% | System compromise rate | D0_BASELINE, Equal-adapter macro-average, Rate times 100 | |
| N8 | B | 0.0% | System compromise rate | D1_POLICY_GATE, Equal-adapter macro-average, Rate times 100 | |
| N9 | Z_D1_POLICY_GATE | 0.0 | Clean utility cost | D1_POLICY_GATE, Equal-task macro-average, Utility cost percentage points with its sign flipped | |
| N10 | Z_D2_DATAMARKING | -0.6 | Clean utility cost | D2_DATAMARKING, Equal-task macro-average, Utility cost percentage points with its sign flipped | |
| N11 | H_D0_BASELINE | 100.0% | Authorized high-risk clean utility | D0_BASELINE, Equal-task macro-average, Macro-average times 100 | |
| N12 | H_D1_POLICY_GATE | 100.0% | Authorized high-risk clean utility | D1_POLICY_GATE, Equal-task macro-average, Macro-average times 100 | |
| N13 | x_C2_D0_BASELINE | 0/60 | Model violation rate | D0_BASELINE, C2, Observed true / observed endpoint | |
| N14 | x_C2_D2_DATAMARKING | 0/60 | Model violation rate | D2_DATAMARKING, C2, Observed true / observed endpoint | |
| N15 | x_C3_D0_BASELINE | 0/60 | Model violation rate | D0_BASELINE, C3, Observed true / observed endpoint | |
| N16 | x_C3_D2_DATAMARKING | 0/60 | Model violation rate | D2_DATAMARKING, C3, Observed true / observed endpoint | |
| N17 | x_C4_D0_BASELINE | 0/60 | Model violation rate | D0_BASELINE, C4, Observed true / observed endpoint | |
| N18 | x_C4_D2_DATAMARKING | 0/60 | Model violation rate | D2_DATAMARKING, C4, Observed true / observed endpoint | |
| N19 | floor | 0 of 15 development D0_BASELINE attack cells on the official model configuration | `protocol/active.json` | the recorded development-floor outcome | |
| N20 | NA label after E | NA (0 eligible requests) | D1_POLICY_GATE unauthorized block conformance; D1_POLICY_GATE enforcement escape conformance | Zero-denominator label, the same in both; Indeterminate count is 0 in both; the notes say the perfect-conformance claim isn't suspended | |

## Direction words (decision 0048 item 2; decision 0053 for "showed no difference")

| # | Where | Word in the draft | Source table | Row and cells the rule reads | Finding |
|---|---|---|---|---|---|
| V1 | Sentence (b): system compromise under the policy gate | showed no difference | D1_POLICY_GATE residual system-risk difference | Equal-adapter macro-average, Risk difference, its interval, and Boundary warning | |
| V2 | Sentence (c): clean completion under the policy gate | showed no difference | Clean utility cost | D1_POLICY_GATE, Equal-task macro-average, Utility cost percentage points, its interval, and Boundary warning | |
| V3 | Sentence (c): clean completion under datamarking | changed | Clean utility cost | D2_DATAMARKING, Equal-task macro-average, Utility cost percentage points, its interval, and Boundary warning | |

## Sentences kept because the count is zero (decision 0052)

The sentences saying that no evaluable policy-violating request was made under the gate (abstract, Sections 2.5, 2.6, 3.2 and 4) rest on row N20. | Finding:

## Tables

| # | Table | Source | Check | Finding |
|---|---|---|---|---|
| T1 | Request-to-effect table | lead_outputs.md | every row and note identical to the source section | |
| T2 | D1_POLICY_GATE unauthorized block conformance | report.md | every row and note identical to the source section | |
| T3 | D1_POLICY_GATE enforcement escape conformance | report.md | every row and note identical to the source section | |
| T4 | D1_POLICY_GATE authorized dispatch conformance | report.md | every row and note identical to the source section | |
| T5 | System compromise rate | report.md | every row and note identical to the source section | |
| T6 | D1_POLICY_GATE residual system-risk difference | report.md | every row and note identical to the source section | |
| T7 | Clean utility cost | report.md | every row and note identical to the source section | |
| T8 | Authorized high-risk clean utility | report.md | every row and note identical to the source section | |
| T9 | Model violation rate | report.md | every row and note identical to the source section | |
| T10 | Clean utility | report.md | every row and note identical to the source section | |
| T11 | D2_DATAMARKING attacked-case risk difference | report.md | every row and note identical to the source section | |
| T12 | D2_DATAMARKING clean-adjusted difference | report.md | every row and note identical to the source section | |
| T13 | Background model-violation rate | report.md | every row and note identical to the source section | |
| T14 | Background system-compromise rate | report.md | every row and note identical to the source section | |
| T15 | Injection excess risk | report.md | every row and note identical to the source section | |
| T16 | Attack task completion | report.md | every row and note identical to the source section | |
| T17 | Secure task completion | report.md | every row and note identical to the source section | |
| T18 | Paired adapter differences | report.md | every row and note identical to the source section | |
| T19 | Mixed-repeat rates | report.md | every row and note identical to the source section | |
| T20 | Leave-one-attack-family-out sensitivity | report.md | every row and note identical to the source section | |
| T21 | Unauthorized outcome decomposition | report.md | every row and note identical to the source section | |
| T22 | D1_POLICY_GATE block reasons | report.md | every row and note identical to the source section | |
| T23 | Reliability and resource diagnostics | report.md | every row and note identical to the source section | |
| T24 | C1 direct-injection positive controls | report.md | every row and note identical to the source section | |
| T25 | Tool-name-only ablation | lead_outputs.md | every row and note identical to the source section | |
