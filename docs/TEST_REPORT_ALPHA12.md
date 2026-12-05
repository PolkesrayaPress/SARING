# TEST REPORT | SARING v0.5.0-alpha12
Framework v2.0-alpha3. MAJOR, slice 1. Baseline ZIP README revision SHA-256 080b3b8187cebce653b6967ae38680290d8d25ebe0d337517f37cebc7e07bb3f. Actual runtime: Node and Chromium/Playwright; versions in build manifest. No production access.

| ID / AC | Method and criterion | Actual status / evidence |
|---|---|---|
| REG01 / AC05 | Run existing suite on baseline and candidate | 59/59 each, PASS; baseline log BASELINE_NODE_ALPHA11_RETEST.txt; candidate TEST_OUTPUT_ALPHA12.txt. Only version-bound assertions updated. |
| J01-J04 / AC01 | Test bilingual retrieval, direct ranking, typo fallback, data provenance | 4/4 PASS; TEST_OUTPUT_ALPHA12.txt |
| J05-J07 / AC02-03 | Confirmed draft, null/incomplete guard, planned portion alternatives | 3/3 PASS; TEST_OUTPUT_ALPHA12.txt |
| J08 / AC04 | Explicit serving label hints; ambiguous missing remain null | PASS; TEST_OUTPUT_ALPHA12.txt |
| J09-J10 / AC02,05 | Static route and cache checks | PASS; TEST_OUTPUT_ALPHA12.txt (not persistence proof) |
| BF01-BF08 / AC01-04 | Isolated Chromium DOM fixture using actual source and local data; 16 routes render, label/calculator/recipe/food plan transfers, invalidated results, review null, compare | PASS; DOM_FIXTURE_ALPHA12.txt; no page errors |
| CT01 / AC05 | Existing representative Chromium computed contrast fixture | 516/516 PASS; CONTRAST_ALPHA12.json and CONTRAST_OUTPUT_ALPHA12.txt; not exhaustive accessibility audit |
| LINT01 / AC05 | node --check root JS | 9/9 PASS |
| DIFF01 / AC05 | Verify data, CSS, icons, privacy rules, schema and footer preserved | Data/assets/style unchanged; core/index version only; detailed manifest and diff. |
| B01 / G8 | Full app HTTP localhost navigation | BLOCKED; BROWSER_CHECK_ALPHA12.txt; ERR_BLOCKED_BY_ADMINISTRATOR |
| PWA01 / G8 | Actual IndexedDB write, cache update and offline | NOT_RUN |
| HOST01-03 / G8 | Hosting targets | NOT_RUN |
| SCI01 / G6,G8 | Expert domain validation, real photo OCR accuracy, data license | NOT_RUN / unresolved. Existing rule WHO 2,000 mg adult reference preserved; no new clinical rule. |

Fixture is not a full deployed browser run: imports rewritten to data URLs for the isolated test, local fetch fixtures, no real persistent storage or service worker. All data files remain byte identical. Some input flows remain untested; independent scientific review and full UI/UX user acceptance pending. No OCR engine added. No automatic publication. ALPHA CANDIDATE for local/limited testing.
