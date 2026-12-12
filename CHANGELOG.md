# Changelog

## 0.1.2 - 2026-12-12 (not released to users)

- Second audit of 0.1.1 (report C:/ct/_scratch/p11-audit2-d9a9d1d.md) found: two files still had /home/claude paths (core/guide.py, tests/test_daily.py). Both now read an environment variable (AI_ATOMS_GLOB, JYOTISH_CODE_RULES) instead.
- load_nak_ages skips folders, blank lines and bad JSON lines instead of stopping.
- Correction to 0.1.1: rules/nakshatra_ages_v1.jsonl is NOT in this repo. Until it is added (or NAK_AGES_PATH is set), nakshatra statements are empty.
- Tests added for folder path and bad lines (tests/test_nak_ages_path.py).
- Not fixed here: about 20 other Python files still hold /home/claude paths (tune/, ref/, tech/, suite/, engine_legacy/). Separate change.

## 0.1.1 - 2026-12-12 (not released to users)

- core/activation.py: the nakshatra age file path no longer points to another machine. It comes from the NAK_AGES_PATH environment variable, else a file inside this repo; a missing file gives no statements instead of an error.
- tests/test_nak_ages_path.py added and listed in tests/run_all.sh.

## 0.1.0 - 2026-12-11 (first versioned record; not released to users)

- VERSION file added: the engine's first versioned record. No user-facing release.
- docs/d1/schema.sql: draft D1 schema for the rules table only. Not applied to any database. Rule text is hidden until its source is cleared (`source_cleared`).
- docs/drafts/DISCLAIMER.DRAFT.md: draft disclaimer, not published; owner approval needed.
- CI (from 2026-12-10): engine tests run on a clean machine (.github/workflows/tests.yml).
- Personal birth data and chart results removed from current files (2026-12-10).
