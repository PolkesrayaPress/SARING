# TEST REPORT | SARING v0.7.0-alpha18
POLKESRAYA AI ENGINEERING Chat Edition v2.0-alpha3. Baseline identity and protected asset hashes: DIFF_ALPHA18.json. Candidate baseline Node tests 78/78 before patch.

| ID | AC | Method and actual result | Status |
|---|---|---|---|
| REG18 | 01,06 | Node unit/static tests 87/87 (78 prior, including revised version/photo assertions; 9 new) | PASS |
| D18 | 02,03 | D01-D04: 75 recipes, 51/24 editions, 85 foods, 68 profiles, missing values and edition separation | PASS |
| SAFE18 | 04 | D05-D08: source confirmation, blank sodium, unit transfer, 6 blocked preservation/alternative templates, no automatic unreviewed totals, malformed data rejection | PASS |
| B18-01 | 05 | Actual-source isolated Chromium: new local photo decoded and new credit text present | PASS |
| B18-02 | 03 | Actual-source isolated Chromium: segau search, kalakai general source filter | PASS |
| B18-03 | 04 | Actual-source isolated Chromium: both Baung Bakar editions show distinct sodium values, recipe transfer 14 rows, 3 portions, blank sodium and salt quantity; Wadi button disabled | PASS |
| B18-04 | 01,04 | Actual-source isolated Chromium: database and recipe routes on 1440/390 px, light/dark, no horizontal document overflow; no JS page errors | PASS |
| DATA18 | 01,05 | Byte comparison: 23 protected existing database/product/photo assets, unchanged CSS and hero; replacement photo differs | PASS |
| SCI18 | 02,03,04 | Independent line-by-line validation, primary-source match, recipe testing and clinical review | NOT_RUN |
| RUNTIME18 | 06 | Live hosting, actual IndexedDB, service worker/offline, real device touch, full accessibility/contrast audit | NOT_RUN |
| RIGHTS18 | 06 | Confirmation of permissions from rights holders for both books, new photo and previously restricted datasets | BLOCKED |

Evidence: TEST_OUTPUT_ALPHA18.txt, BROWSER_FIXTURE_ALPHA18.txt, browser_fixture_alpha18.py, DIFF_ALPHA18.json. Browser fixture uses actual source, mocked fetch/storage and fallback fonts, not hosting. The first browser assertion incorrectly read hidden credit using innerText; fixture now inspects textContent (credit is intentionally hidden), and rerun passed. It does not establish actual hover/touch behavior or full contrast. Source extraction uses DOCX table text and PDF coordinate extraction with targeted correction of multi-column tables; no claim of exhaustive independent transcription review. All formal chapter recipe titles are present, not full cooking instructions or book prose. Existing publication restrictions apply. Alpha candidate only.
