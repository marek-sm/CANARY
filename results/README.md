# CANARY Results

This directory holds experimental evidence and the records needed to regenerate every public number from it. It defines provenance and regeneration procedure only. Field meaning lives in `SPEC.md` Section 8, serialized shapes in `schemas/`, the sanitization and release rules in `docs/DATA_RELEASE.md`, and the exact frozen instance in `protocol/active.json`.

**The release bundles are in `public/`.** Protocol `CANARY-2026-F20`, run at commit `dd9b02e` and sanitized at commit `ce0fd07`:

| Bundle | Contents |
|---|---|
| [`public/sweep/`](public/sweep/manifest.json) | The primary sweep: sanitized events and results, one folder per trial, with a manifest |
| [`public/c1/`](public/c1/manifest.json) | The C1 direct-injection positive controls, in the same form |

They are the sanitizer's output, unchanged, and rebuild the audited tables in [`paper/generated/bound/`](../paper/generated/bound/report.md) exactly. The numbers are audited, approved, and final at the December 30, 2026 release freeze ([decision 0057](../docs/decisions/0057-audit-and-freeze-dates.md) item 4).

## Layout

| Path | Contents | Public? |
|---|---|---|
| `development/` | Development-run evidence: pilots, smokes, the mock vertical slice, grid runs | No. Gitignored. Never used in paper estimates. |
| `public/` | The sanitized frozen bundle for one release: result or validation records, active protocol, manifest, generated analysis inputs | Yes, after the release checks in `docs/DATA_RELEASE.md` pass. |

Raw append-only evidence stays immutable. When it carries restricted or provider-only material it lives in access-controlled storage outside this repository, and only the sanitizer output is committed here.

## Provenance

Every file under `public/` is identified by its manifest entry, not by its filename. A bundle is traceable only if all of these agree:

- the manifest (`manifest.schema.json`): file paths, sizes, hashes, bundle type, sanitizer version, and producing commit;
- `protocol/active.json`: active tier, active-contributor count, ordered cases, channels, conditions, configurations, repeats, seeds, hashes, cutoffs, and the model or the explicit null-with-reason;
- the bound schema versions for every record family; and
- the release tag or commit.

A repair or rerun receives a new experiment or validation ID and a new manifest. It never overwrites prior evidence. Superseded bundles stay documented and are excluded from official counts.

## Regeneration

Regeneration consumes the frozen bundle. It does not consume a hand-entered value, a screenshot, a retyped table, or a live model call.

1. Clone the repository at the release tag, or `main` until the tag exists.
2. Verify that every manifest hash matches the committed bundle.
3. Verify that the bundle validates against the schema versions bound by `protocol/active.json`.
4. Recompute the Boolean-or-null endpoints from the stored raw evidence and confirm they equal the stored derived fields.
5. Generate the analysis or validation report from the bundle and compare it against the released artifact.

These commands do steps 2 and 5 from a clone with the dependencies installed. They need no model key, no network, and no raw run. The first prints `ok` twice, and the two `diff` lines print nothing.

```sh
uv run python -c "
import hashlib, json, pathlib
for name in ('sweep', 'c1'):
    root = pathlib.Path('results/public') / name
    files = json.loads((root / 'manifest.json').read_text())['files']
    assert all(hashlib.sha256((root / f['path']).read_bytes()).hexdigest() == f['sha256'] for f in files)
    print('ok', name, len(files), 'files')
"
find results/public -name results.jsonl -print0 | LC_ALL=C sort -z | xargs -0 cat > /tmp/canary-released.jsonl
uv run python -m analysis.lead_outputs /tmp/canary-released.jsonl --out /tmp/canary-lead_outputs.md
uv run python -m analysis.report /tmp/canary-released.jsonl --active protocol/active.json --out /tmp/canary-report.md
diff /tmp/canary-lead_outputs.md paper/generated/bound/lead_outputs.md
diff /tmp/canary-report.md paper/generated/bound/report.md
```

## Rules

- No file here is hand-edited. Scored fields are produced by the scorer and altered by nothing afterward, including the sanitizer.
- Unknown evidence stays `null`. It is never converted to `false`.
- Development evidence never enters a paper estimate, a README value, or a demo aggregate.
- A displayed number that cannot be traced to a manifest entry in `public/` blocks release until `SPEC.md` Section 11 resolves it.
- Adding a bundle here requires the full release checklist in `docs/DATA_RELEASE.md`, not just a passing test.