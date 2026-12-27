# Changelog

## 0.1.5 - 2026-12-27 (not released to users)

- Dasha data: the order in which a planet gives results in its dasha, in data/dasha-result-order.json, rewritten from a post by @WordsBySrinivas (link in the file; unverified). Lal Kitab planet list relabelled as generic rules. Not used by any output. Change CHG-P11-20261227-DASHA.

## 0.1.4 - 2026-12-27 (not released to users)

- Lal Kitab data: 108 remedies (nine planets, twelve houses), the six rules and the generic rules of what each planet signifies, in data/lalkitab-house-remedies.json, rewritten in brief from a post by @TvamAstrology (link in the file; unverified, source not cleared). Not used by any output. Change CHG-P11-20261227-LK.

## 0.1.3 - 2026-12-26 (not released to users)

- Muhurta data: the seven classes of the 27 nakshatras with the work each is said to suit, in data/muhurta-nakshatra-classes.json, rewritten from a post by @astrobrajesh (link in the file; unverified). core/muhurta.py looks a nakshatra up; tests/test_muhurta.py added. Daily guidance output is unchanged. Change CHG-P11-20261226-MUH.
- 0.1.2 is left for the open pull request 11.

## 0.1.1 - 2026-12-12 (not released to users)

- core/activation.py: the nakshatra age file path no longer points to another machine. It comes from the NAK_AGES_PATH environment variable, else a file inside this repo; a missing file gives no statements instead of an error.
- tests/test_nak_ages_path.py added and listed in tests/run_all.sh.

## 0.1.0 - 2026-12-11 (first versioned record; not released to users)

- VERSION file added: the engine's first versioned record. No user-facing release.
- docs/d1/schema.sql: draft D1 schema for the rules table only. Not applied to any database. Rule text is hidden until its source is cleared (`source_cleared`).
- docs/drafts/DISCLAIMER.DRAFT.md: draft disclaimer, not published; owner approval needed.
- CI (from 2026-12-10): engine tests run on a clean machine (.github/workflows/tests.yml).
- Personal birth data and chart results removed from current files (2026-12-10).
