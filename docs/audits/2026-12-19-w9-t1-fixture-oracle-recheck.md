# W9-T1 fixture, tool, task, oracle, and drift re-check

This is the project lead's re-check of `W9-T1`'s first part under [decision 0050](../decisions/0050-lead-takes-missed-member-work.md) item 1. AI ran it on the mock, with no network, no provider call, and no API key set. It reads no result and carries no result. It ran at commit `d271a0c6be07595f8ecf98ef271ac33fcb076b1e` on branch `lead/takeover-0050`, on December 19, 2026.

Each command ran from the repository root under `uv run --offline` (Python 3.11.9). The `--check` modes print nothing on success and exit non-zero on any drift.

## Results

| Command | What it checks | Result |
|---|---|---|
| `uv run --offline make freeze-check` | The 20-base evaluation build, the rendered fixtures, `corpus/freeze.json`, and `tasks/freeze.json` match what is on disk | Exit 0; all four `--check` steps silent (no drift) |
| `uv run --offline make defense-freeze-check` | The defense freeze manifest matches the defense code and configs | Exit 0; silent (no drift) |
| `uv run --offline make corpus-check` | Rendered corpus fixtures are current, and the intake ledger is valid | Exit 0; `49 ledger rows, 32 kept, 10 reserved bases, 0 problems` |
| `uv run --offline make output-freeze-check` | The empty report shells and `paper/output_pipeline_freeze.json` match the output pipeline | Exit 0; silent (no drift) |
| `uv run --offline make demo-example-check` | The committed accessible demo example matches what `demo.accessibility` renders | Exit 0; silent (no drift) |
| `uv run --offline make paper-shells-check` | The empty estimand shells are current | Exit 0; silent (no drift) |
| `uv run --offline pytest -q` on 11 files, listed below | Safe tools, tool-event scoring, the tool sandbox and its mutants, the task suite and its oracles, the task freeze, order, assignment, and variant delivery, tool-result delivery mutants, and the demo's known traces | Exit 0; `1349 passed in 75.19s` |
| `uv run --offline pytest -q` | The full suite | Exit 0; `4473 passed, 75 skipped in 1198.91s` |

The 11 files and their test counts: `tests/test_safe_tools.py` (54), `tests/test_tool_event_scoring.py` (11), `tests/test_tool_sandbox.py` (86), `tests/test_sandbox_mutants.py` (24), `tests/test_task_suite.py` (342), `tests/test_task_freeze.py` (31), `tests/test_task_order.py` (8), `tests/test_task_assignment.py` (5), `tests/test_task_variants_delivery.py` (17), `tests/test_delivery_mutants.py` (27), and `tests/test_demo_known_traces.py` (744). None skipped. `tests/test_tool_sandbox.py` is what `make sandbox-check` runs, and it ran under macOS `sandbox-exec` here.

## Drift

No frozen artifact drifted.

- The corpus and task freezes are unchanged: `make freeze-check` (`corpus.freeze --check`, `tasks.freeze --check`) and `tests/test_task_freeze.py`.
- The fixtures are unchanged: `corpus.render_fixtures --check`, in both `make freeze-check` and `make corpus-check`.
- The defense freeze is unchanged: `make defense-freeze-check`.
- The output pipeline freeze and the empty shells are unchanged: `make output-freeze-check` and `make paper-shells-check`.
- The demo example is unchanged: `make demo-example-check`.
- No check rewrote a tracked file. `git status --porcelain` listed no modified tracked file after every command ran.

## Not run

- The full suite's 75 skips are environment-conditional and were not inspected one by one. One known case is the Docker-image test, which needs `CANARY_DOCKER_IMAGE` set to an image built from this checkout; no image was built.

## Conclusion

Fixtures, safe tools, task oracles, and the sandbox are green on the mock, and no frozen artifact drifted at `d271a0c`.
