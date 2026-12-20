# Build CI Tests - Task 02 (DevOps Internship, Swynex Technologies)

> ALL DATA IS SYNTHETIC - fictional practice case. No real records, no credentials.

## Purpose
Implement **lint and test gates** in a CI config using the supplied
synthetic practice data, with three documented validation cases.

## Inputs
| File | Role |
|---|---|
| practice-data.csv | 24 records, 5 fields (original input, unchanged) |
| data-dictionary.csv | Field meanings/units |
| mock-input.json | Working copy (JSON, same 24 records) |
| validation-template.csv | Filled test log (T01-T03) |
| validation-log.txt | Observed gate output |

## Tools
- GitHub Actions (CI config at `.github/workflows/ci.yml`)
- Python 3 (`lint.py`, `test_gate.py`)
- Git (branch workflow `feature -> develop -> release -> main`)

## CI gates
- **Lint gate** (`lint.py`): required fields present, types valid (run_id text,
  duration_seconds int), non-empty input.
- **Test gate** (`test_gate.py`): stage in {received,processing,shipped,complete},
  status in {open,pending,closed}, duration_seconds >= 0, no missing status.

`test` job depends on `lint` job (`needs: lint`) -> lint must pass before tests run.

## Validation cases (see validation-template.csv)
- T01 Normal input -> lint PASS, test PASS
- T02 Empty/missing -> lint fails empty (exit 2); test flags blank status (exit 2)
- T03 Constraint violation -> test fails with unknown_stage + negative_duration (exit 2)

## Assumptions
- status in {open, pending, closed}; stage in {received, processing, shipped, complete}.
- duration_seconds non-negative integer; run_id unique text.
- Empty/missing values are flagged, never silently replaced.

## Limitations
- Gates run locally with Python; GitHub Actions runs them on push/PR.
- Single-repo sandbox; no production system accessed.

## Reproducibility
    python lint.py --input mock-input.json --label LINT
    python test_gate.py --input mock-input.json --label TEST
    # See validation-log.txt for observed output.