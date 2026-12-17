# Testing history: jyotish-engine

Last updated 17 Dec 2026

Product code: P11 (Jyotish and Lal Kitab Horary). Repo: FChecklist/jyotish-engine, default branch `main`.

## 1. Scope and sources

- **Window:** 18 Oct 2026 to 17 Dec 2026. GitHub run times are UTC dates.
- **Master note (all products, same window):** https://github.com/FChecklist/ops-register/blob/docs/testing-60-days-2026-12-17/portfolio/TESTING-COMMON-2026-12-17.md (this repo is in its section 12).
- **Sources used:**
  - Registry rows 38, 79, 80 and 81 in `tests.csv` (ops-register).
  - GitHub Actions run list for this repo: 124 runs in window (read 17 Dec 2026).
  - The repo itself: default branch `main`, latest commit `35f2e843c` (13 Dec 2026).
- **Repo's own test commands:** section 6. No test was run to write this page.

## 2. Dated test and check runs

| Date | Layer | What | Count or result | Commit | Source |
|---|---|---|---|---|---|
| 15 Nov 2026 | unit (Python engine tests, CI) | engine-tests run, failure noted as "Nakshatra module" | FAIL (job, step and cause: unverified) | d1ae6be86 (not found in the clone) | Master note section 12 |
| 10 Dec 2026 | unit (Python engine tests, CI clean-machine run) | `tests/run_all.sh` on a fresh install | PASS (CI step success; per-test count unverified) | e9a8bb5ec (not found in the clone) | `tests.csv` row 38; GitHub run 48563945759 |
| 12 Dec 2026 | unit (CI engine-tests) | Branch `fix/p11-nak-path-2026-12-12` (base main 51a90f3, PR #10) | PASS, 2 runs (per-test count unverified) | 26ad09e98 | `tests.csv` row 79; runs 48964387189 and 48964382707 |
| 12 Dec 2026 | unit (CI engine-tests) | First fix commit, later superseded by 26ad09e | PASS, 2 runs (per-test count unverified) | 5f23fc5e1 | `tests.csv` row 80; runs 48964014896 and 48963990991 |
| 12 Dec 2026 | unit (CI engine-tests) | PR #11, audit-2 fixes (version 0.1.2 per registry) | PASS, 2 runs (per-test count unverified) | 0eeed7e63 | `tests.csv` row 81; runs 48967320943 and 48967302960 |
| 13 Dec 2026 | unit (CI engine-tests) | Latest run in window on `main` | SUCCESS | 35f2e843c | GitHub run 49120285104 (run list) |

Per-test counts for all engine runs are `unverified`. GitHub logs do not expose them (master note section 12).

## 3. CI run counts in window

| Workflow | File | Runs in window | Success | Failure | Cancelled or skipped | Oldest to newest (UTC) |
|---|---|---|---|---|---|---|
| engine-tests | `.github/workflows/tests.yml` | 124 | 123 | 1 | 0 | 14 Nov to 13 Dec 2026 |

Counts are workflow runs, not test cases.

## 4. Latest run per workflow

| Workflow | Date (UTC) | Branch | Result | Commit | Run URL |
|---|---|---|---|---|---|
| engine-tests | 13 Dec 2026 14:15 | main | success | 35f2e843c | https://github.com/FChecklist/jyotish-engine/actions/runs/49120285104 |

## 5. Known failures and flaky results

- **15 Nov 2026, engine-tests, commit d1ae6be86 ("Nakshatra module"): failure.** Cause, job and step are `unverified`. The commit is not in the clone. Later runs on `main` passed (13 Dec 2026). Not recorded as flaky.
- **Flaky results:** none recorded in the registry for this repo.
- **Owner-named failures (master note section 15):** none for this repo.
- **Source discrepancies (not resolved here):**
  - `VERSION` on `main` reads 0.1.1; registry row 81 names v0.1.2 for PR #11.
  - The README heading says "public since 13 Dec 2026"; master note section 12 gives the privacy decision as 10 Dec 2026.

## 6. How to run each suite

These commands are copied from the repo files. They were not run for this page. There is no `package.json` in this repo.

| Suite | Command | Notes |
|---|---|---|
| Engine tests (same as CI) | `PY=<python with PyJHora> sh tests/run_all.sh` | A non-zero exit means a check failed (`docs/RUNBOOK.md`). CI (`.github/workflows/tests.yml`) uses Python 3.12, installs `pyswisseph` and `PyJHora`, and runs `sh tests/run_all.sh` on every push and pull request. |
| Houses check | `cd core && python3 test_houses.py` | Expects exit 0 (`docs/RUNBOOK.md`). |
| Local setup | `python3 -m venv ref/venv` then `ref/venv/bin/pip install PyJHora numpy pandas pytz geocoder timezonefinder geopy pyswisseph` | From `docs/RUNBOOK.md`. The venv is not in git. |

## 7. Gaps and open owner steps

- **Live:** not live (master note section 12). No live smoke check is recorded.
- **Not recorded in window:** security, performance, browser/UI and end-to-end tests.
- **Accuracy:** no measured accuracy is recorded in the registry. The people data used by `tune/` is not in git (`docs/RUNBOOK.md`).
- **Per-test counts:** `unverified` for all rows (section 2).
- **Owner test steps (master note section 19):** none names this repo.

## 8. Master note

https://github.com/FChecklist/ops-register/blob/docs/testing-60-days-2026-12-17/portfolio/TESTING-COMMON-2026-12-17.md
