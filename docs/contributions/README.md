# Contribution Records

This directory records verifiable public contributions without becoming a performance-management system. Records support accurate credit in the README, report, video, and release metadata.

Create one file per contributor identifier. Use a person's public name only after that person confirms the spelling, role description, and consent to publication.

## Record template

```markdown
# Contributor: [public name or contributor ID]

- Public-name consent: Yes | No | Pending
- Publication consent: Yes | No | Pending [date or public evidence]
- Preferred public credit: [name or contributor ID confirmed by the contributor]
- Component or research role: [specific scope]
- Active interval: [dates or release range]

## Verifiable contributions

- Pull request/commit/artifact: [link or identifier]
  - Work performed: [specific action]
  - Acceptance evidence: [test, review, source audit, generated output]
  - Independent reviewer: [consented name or contributor ID, or "lead-side review" under decision 0031]

## Approved public description

[One factual sentence limited to this contributor's work.]

## Final review

- Contributor reviewed this record: Yes | No
- Review date: YYYY-MM-DD
```

Do not record selection rationale, ranking, private feedback, missed-work commentary, sensitive contact details, or speculative claims. A contribution statement describes completed, evidenced work; it does not grade the person.

## Release credit verification

For `W12-T5`, check each record against [`SPEC.md` Section 0](../../SPEC.md#0-authority-and-reading-guide)
and [decision 0041](../decisions/0041-license-and-author-order.md). Check the
substantive artifact and its evidence, the exact credit and wording the
contributor approved, publication consent, and the contributor's final review.
The [license agreement](https://github.com/marek-sm/CANARY/issues/117) is a
separate record. Each contributor supplies their own consent and credit line.

Match the confirmed credits across `CITATION.cff`, the contribution table,
and the video. Follow decision 0041's author order and eligibility rules.
The manuscript byline also requires final-draft review. Keep unresolved
records out of check-offs until their evidence is available.

The December 20 preflight at `b51adb8` found five of the six contributor
files. Two records explicitly show a pending or incomplete contributor
review. `CITATION.cff` was absent, so matching the final credits to it remains
open. Check the evidence again on the actual release candidate.

`CITATION.cff` was added on December 27 (decision 0057 item 4). The
[frozen record](https://github.com/marek-sm/CANARY/blob/v1.0.0/docs/contributions/milesshoe.md)
used `milesshoe` and covered review through #49. The
[updated record](milesshoe.md#final-review) confirms the full review and
Miles Schulist's preferred credit. This follow-up does not change the tag
or the evidence available at the freeze.

When a contributor confirms or changes their public credit, update their
record, the README contribution table, and `CITATION.cff` together.
