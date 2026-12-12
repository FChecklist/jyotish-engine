# Changelog

## 0.1.1 - 2026-12-12 (not released to users)

- core/activation.py: the nakshatra age file path no longer points to another machine. It comes from the NAK_AGES_PATH environment variable, else a file inside this repo; a missing file gives no statements instead of an error.
- tests/test_nak_ages_path.py added and listed in tests/run_all.sh.

## 0.1.0 - 2026-12-11 (first versioned record; not released to users)

- VERSION file added: the engine's first versioned record. No user-facing release.
- docs/d1/schema.sql: draft D1 schema for the rules table only. Not applied to any database. Rule text is hidden until its source is cleared (`source_cleared`).
- docs/drafts/DISCLAIMER.DRAFT.md: draft disclaimer, not published; owner approval needed.
- CI (from 2026-12-10): engine tests run on a clean machine (.github/workflows/tests.yml).
- Personal birth data and chart results removed from current files (2026-12-10).
