# TEST REPORT | SARING v0.7.7-alpha25
Framework v2.1-alpha1. Scope/AC: SARING_SCOPE_ALPHA25.md. Baseline SHA256 960c5798f219b198d0183ce259c584ae4e2dc98a5319333cddf1839e09fc6c75. Candidate hashes in external distribution manifest.

| ID | AC | Method | Actual | Status |
|---|---|---|---|---|
| BASE25 | 04 | Node baseline | 109/109 | PASS |
| M25-01..05 | 01,03,04 | Node tests/menu-planner.test.js | 5/5; validated dates, quantities, unit/basis, nulls, grouping, bounds and backup | PASS |
| REG25 | 04 | node --test tests/*.test.js | 114/114 | PASS |
| LINT25 | 04 | node --check root JS | 14/14 | PASS |
| B25-01 | 01–03 | Chromium fixture | TKPI source, no automatic number, confirmation, calculation and independent diary | PASS |
| B25-02 | 02–03 | Chromium fixture | two Baung Bakar editions, unknown guard | PASS |
| B25-03 | 01,03 | Chromium fixture | edit, clear source/value when name changes, date isolation | PASS |
| B25-04 | 04 | Chromium fixture | 1440/768/390 light/dark no document overflow | PASS |
| B25-05 | 04 | Chromium fixture | JSON Blob, deletion, mock restore | PASS |
| B25-06 | 03 | Chromium fixture | calculator confirmed draft prefills, no auto save or double quantity | PASS |
| HOST25 | 04,05 | Native IDB/hosting/PWA | not exercised in this batch | NOT_RUN |
| SCI25 | 02–03 | Independent review | not performed; no new nutrient source values | NOT_RUN |
| PKG25 | 05 | ZIP CRC and file hash comparison | external manifest | see manifest |

Evidence TEST_BASELINE_ALPHA25.txt, TEST_RED_ALPHA25.txt, TEST_OUTPUT_ALPHA25.txt, BROWSER_INITIAL_ALPHA25.txt, BROWSER_FIXTURE_ALPHA25.txt, browser_fixture_alpha25.py. RED missing feature exports (not behavioral RED); C08 cache assertion updated to current version after first suite failure. UI02 version and UX01 guide step count updated only for intentional changes. Initial browser edit wait matched source text containing 100 g; strengthened wait for actual state and status, reran successfully. Fixture uses actual source/DOM, mock fetch/IndexedDB, fallback fonts; not native persistence or comprehensive accessibility. Calculator draft specifically exercised; other existing draft transfer paths remain under existing unit/static regression, not separately exercised in browser. No independent scientific or rights clearance. No deploy. Alpha candidate.
