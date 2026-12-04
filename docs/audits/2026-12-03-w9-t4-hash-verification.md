# W9-T4 hash verification: no defense tuning after freeze

Owner: `Dhruv235` (T4). `TASKS.md` row `W9-T4`: verify the policy, defense, event, and sandbox hashes without tuning, and confirm that no defense was tuned after the freeze. Due 6:00 pm Wednesday, December 2 under [decision 0046](../decisions/0046-gate5-response-window.md); this record was written on Thursday, December 3, one day late.

This record reads only code, schemas, manifests, and `protocol/active.json`. It reads no trial record and states no outcome.

## What was compared

Three trees:

| Tree | Commit | Why |
|---|---|---|
| Gate 3 code commit | `2b20105` | `protocol/active.json` `common_hashes.code_commit` |
| Official runs' recorded code commit | `dd9b02e` | The sweep's and C1 run's provenance ([manifest record](../evidence/raw-manifests-2026-11-18/README.md)) |
| `main` at verification | `8da960c` | 10:53 am December 3 |

## Checks

| # | Check | Command or method | Result |
|---|---|---|---|
| 1 | Every file in the defense freeze manifest (both implementations, the policy schema, the event schema, the defense contract, and the datamarking vectors) still hashes to `defenses/freeze.json` | `python -m defenses.freeze --check` | exit 0 |
| 2 | `defense_hash` in `defenses/freeze.json` equals `empirical.defense_hash` in `protocol/active.json` (`519d6ced…81ce5a9`) | direct comparison | equal |
| 3 | The task registry, templates, and per-task authorization policies match their freeze manifest | `python -m tasks.freeze --check` | exit 0 |
| 4 | `analysis_hash` and the engineering-fallback hashes recompute to `protocol/active.json` | `python -m analysis.gate3_hashes` | equal. The host-environment fields differ because this ran on Linux, not the Gate 3 Mac, as expected |
| 5 | No change since the Gate 3 commit to any path that defines a defense, a policy, an event meaning, a tool, the tool sandbox, or where the runner applies a defense: `agent/`, `defenses/`, `oracles/`, `schemas/`, `tasks/`, `tools/`, `runner/`, `channels/`, `fixtures/` | `git diff --stat 2b20105 8da960c -- <paths>` and the same from `dd9b02e` | empty for every path. `protocol/` changed only in the Gate 3 step's own commits (`b44150d`, `6c26b32`) |
| 6 | Nothing between the Gate 3 commit and the runs' commit touches those paths | `git diff --stat 2b20105 dd9b02e -- <paths>` | empty |
| 7 | The frozen defense test evidence passes on `main` | the 13 test files in `defenses/freeze.json` `test_evidence_files`, plus `tests/test_defense_freeze.py`, run as a non-root user with `bwrap` | 661 passed. Run as root, the sandbox refuses by design (`SPEC.md` Section 3). With a provider base-URL variable set in the shell, one delivery test fails at the ambient-variable guard before the paid-run guard, which is the guard working; with it unset, all pass |
| 8 | Tool-sandbox identity: `tools/` is unchanged since `2b20105` (check 5), so the rules that `tools.sandbox.describe()` hashes are the frozen ones | `git diff` (check 5) | unchanged. The full string, `macos-sandbox-exec:tool-sandbox-v0.3.0:10ee91ae313186fa`, hashes host interpreter paths, so it can only be recomputed on the Gate 3 Mac. See the open item below |

Changes after the runs' commit are all outside the defense path: `analysis/sanitizer.py`, `demo/trace.py`, `scripts/gate4_audit.py`, and their tests, which are `W9-T3`, `W11-T5`, and Gate 4 scaffold work.

**Result: PASS.** The policy, defense, and event hashes verify, and no defense, policy, event-meaning, tool, or sandbox file changed after the Gate 3 freeze. No defense was tuned.

## Open item

- The project lead can confirm check 8 on the Gate 3 host with `uv run python -c "from tools import sandbox; print(sandbox.describe())"`, which should print the `protocol/active.json` value. This record doesn't claim it.

## Rerun

```sh
uv run make defense-freeze-check
uv run python -m tasks.freeze --check
uv run python -m analysis.gate3_hashes
git diff --stat 2b20105 HEAD -- agent defenses oracles schemas tasks tools runner channels fixtures
uv run pytest -q $(python -c "import json;print(' '.join(k for k in json.load(open('defenses/freeze.json'))['test_evidence_files'] if k.startswith('tests/')))") tests/test_defense_freeze.py
```

## Publication consent

The W9 publication consent and attribution language for T4 is in [`docs/contributions/Dhruv235.md`](../contributions/Dhruv235.md).

## AI assistance

Claude ran the checks and drafted this record. The owner reviewed it before it merged.
