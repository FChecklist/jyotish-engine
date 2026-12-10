# SAVE.md — session save point (rewrite at end of every session)

Last saved: 2026-11-14 (IST)
One-line state: Design + first modules built; all accuracy tests at chance level; repo just created; Cloudflare connected; D1 jyotish-rules created (id c944c961-83f4-4035-882b-170072748b1f) with empty rules table; nothing deployed.

## Do next (in order)
1. DONE: repo pushed (public) FChecklist/jyotish-engine. Rules are in public repo FChecklist/jyotish-code (rules/ parts 01-06, no quote_short), by Rajat's decision. D1 table exists and is still empty.
2. Load 24,171 rules into D1 (table exists, empty). Bulk load cannot go through the chat connector (too large); use a private data repo + import Worker via Git deploy.
3. DONE: core/report.py (Step 1 report shape, deterministic, tested; rule sections are empty "not_built"). Wrappers (all verified, tests/run_all.sh passes): core/charts.py, dasha.py (Vimshottari), panchang.py, kp.py (lords), ashtakavarga.py, transit.py. NOT DONE: KP cusps/ruling planets, panchang end-times, Narayana/Chara/other dashas (need an independent rule source before checking), mean-node option, sign-ingress dates, Sade Sati.
4. Normalise rules into checkable conditions (frame + house system).
5. Build modules M0-M11 per docs/SPEC.md.

## Waiting on Rajat
See docs/OPEN_QUESTIONS.md.

## Where the big files are (not in git)
Drive family folder 1KdxtA9DlH5rR2HLnF-qV60vQd8tLKjwd: books_master_v8 parts, ENGINE_SPEC, code tgz, handoffs.


## Latest (2026-11-14)
- apply_rules + weighted fit wired into report (build(..., rules_glob=...)). [personal chart count removed 2026-12-10]

- 2026-11-14: guidance view built (do/dont/precautions only). Next: tie windows to rule timing + transits.

- 2026-11-14: guide.py gives 3 do + 3 dont daily and per Sun-sign month for each person. Next: scheduled daily delivery, diary sheet, transit-condition parser for the remaining DB rules.

- 2026-11-14 night: event backtest = chance. Daily send_later chain set for 06:00 IST. Need dated events for family member A, family member B, family member C.

- 2026-11-14 night: ledger + dignity/aspect atoms done. Parsed 13.5%. Biggest blocks left: free-text 9,830, strength, dasha, Lal Kitab states, Jaimini.

- 2026-11-14 night 2: dasha atoms done; parsed 15.6%. Rules are all loaded; 84% not executable yet. Waiting for Rajat on AI-assisted conversion of the rest.

- 2026-11-14 night 3: AI conversion pilot done (98% precision, 11% yield). Parser silent-drop bug fixed (parsed 4,508). Full run awaiting Rajat go/no-go.

## Save 2026-11-14 late
Done: full AI conversion (140 batches), audit, merge (`tune/convert/merge_ai.py`), `coverage.py` now counts executable rules (8,325). Daily conflict fix. Pending: purge birth data from git history (user decision), diary ratings, events for family member A/family member B/family member C, Drive backup of docs, D1 load, daily 06:00 chain (check it is alive).

2026-11-14 late: lagna_sign atom done, 1,330 rules added (atoms_ai_v3). Ledger 9,655/29,430. Next: blind audit of v3 sample, then aspect/malefic/benefic/lord/afflict atoms. Chain 06:00 IST alive.

2026-11-14 night: group atoms + v4 done (9,849/29,430 = 33.5%). Next: shadbala/strength calc, other dashas, divisional atoms, D1 load. Drive backup redone. Chain 06:00 IST alive.

2026-11-15: planet colours (core/planet_colors.py) + personal colour DO/DONT (core/colour.py) wired into daily and Sun-sign guidance. Annual chart, other divisional charts not in colour scoring yet.

2026-11-15: major+minor principle extended to D9 and all divisional charts (report.divisional_house_influence). Open: confirm "samvibhajan"; divisional charts into rule fit; Sripati/KP for divisional charts.

2026-11-15: numerology calculation layer added (core/numerology.py), not yet wired into daily output; inputs for name/house/vehicle/office/roll/exam needed.

2026-11-15: Sun-sign period now date-based (start = sankranti date, end = day before next). Tested.


## 2026-11-15 night
- Added: core/nakshatra.py, activation.py, outer.py, strength.py; tests for each; rules files nakshatra_books_v1, nakshatra_ages_v1, outer_planets_v1, lalkitab_web_v1, atoms_ai_v5 (nakshatra 500), v6 (strength 90).
- Ledger 10,957 / 31,830 runnable (34.4%). NOT complete.
- Private (not in git): /home/claude/astro/private/ (agent reports, Rajat final report, events from email).
- Open: birth-time rectification for Rajat; merge new rule files into daily globs; build Jaimini, Lal Kitab states, other dashas, divisional rules; history purge of birth data; R2.

## 2026-11-19 (handover catch-up, no birth data here)
- Gautam: videos 1-29 in git (42,571 rows). Videos 30-36 partly written on the cloud box only (about 80 batches left); stopped by the weekly usage limit.
- Row review done by script (tune/convert/review_gautam.py): flags in data/gautam/review_flags.jsonl, counts in docs/GAUTAM_REVIEW_COUNTS.tsv. Nothing deleted. Totals: 12,242 skip rows, 717 short says, 1,924 short hindi, 10 duplicates, 8,182 low confidence, 294 with 2+ flags. Videos 24-28 hold most flags. The no_rule_content check found 0, so that field test may be too loose.
- Cloudflare D1 jyotish-rules is empty; R2 off; nothing deployed.
- 06:00 daily chain broken (18 and 19 Nov missed); the 17:42 plan task is still enabled. Owner to decide.
- Open owner decisions: birth data in old public git history (make repo private, then rewrite); cloud box status.
- [removed 2026-12-10: personal data; kept in the private file only]

## 2026-11-21 (parallel task: owner planet sign negatives)
- Added owner table of planet-in-sign / planet-aspect negatives with colour remedies: data/planet_sign_negatives.csv, core/planet_negatives.py, tests/test_planet_negatives.py, docs/PLANET_SIGN_NEGATIVES.md. Version tracking started (CHANGELOG.md, version.json, 0.1.0). Stand-alone: not wired into daily guidance, not in D1, nothing deployed. Open questions in the doc.

## 2026-11-22 body-part and avoid-colour tables (PR #1, v0.2.0)
- Added house-to-body-part (Kalapurusha) and avoid-colours (per lagna, per planet) tables: CSVs in data/, engine in core/body_parts.py and core/avoid_colours.py, D1 migrations 0002/0003 (not applied), tests in tests/test_body_parts_avoid_colours.py. All rows `DEFAULT, owner to confirm` (list in docs/BODY_PARTS_AVOID_COLOURS.md). Engine is not deployed (no jyotish Worker in Cloudflare); D1 has no ref_* tables yet.

## 2026-11-23 owner colour rules (v0.3.0, branch off PR #1)
- Added the owner's 23 Nov 2026 rules (15, use + avoid colours): data/owner_colour_rules.csv, core/colour_rules.py, tests/test_colour_rules.py, docs/OWNER_RULES_2026-11-23.md (verbatim), docs/OWNER_COLOUR_RULES.md. D1 Final = 0.5 D1 + 0.25 KP + 0.25 Bhav Chalit; D9 validation; blends. Supersedes the 21 Nov table (Sun is now Taurus/Libra). Rows match D1 owner_colour_rules.
- Open owner questions: aspect weight 0.5, rule 5 Or/And, Sun Taurus/Libra, KP and Bhav Chalit computed not captured, avoided colour as blend ingredient, minimum weight, multi-sign houses (see docs/OWNER_COLOUR_RULES.md).
- Not done: not in guide.py/daily, not in D1, nothing deployed, ledger not re-measured, Drive backup of docs not done this session.
