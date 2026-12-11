# TEST REPORT | SARING v0.8.6-alpha34
Baseline exact alpha33 ZIP SHA256 e180edf065ca20c149701f90df8580139694b391c0b77ff917598fcdbc08a7c9, 448 files. Scope SARING_SCOPE_ALPHA34.md.
| ID | Method | Actual | Status |
|---|---|---|---|
| BASE34 | npm test baseline | 153/153 | PASS |
| R34-01..07 | six ALG groups, percent, confirmation, boundary levels, missing/invalid, exclusions, sweeteners, parser and integration | 7/7 | PASS |
| REG34 | npm test candidate | 160/160 | PASS |
| LINT34 | node --check root JS | 18/18 | PASS |
| B34 | Chromium actual source, intercepted data and mock storage; ALG, Nutri-Level, invalidations, layout and state | 6/6, no page errors | PASS |
| SRC34 | uploaded text and rendered table pp55/66, JDIH metadata | manually matched; same reviewer | STATIC |
| NATIVE34 | actual hosting, IndexedDB, SW | not run | NOT_RUN |
| SCI34 | independent expert review | not run | NOT_RUN |
| OCR34 | standalone OCR | prior blocker unresolved | BLOCKED |
| RIGHTS34 | data and photo redistribution | prior blocker unresolved | BLOCKED |
Initial focused test failed before UI integration; later full suite failed due expected cache/version literal. Version expectations aligned, not weakening domain criteria. Final rerun after guide change. Actual logs TEST_BASELINE_ALPHA34.txt, TEST_INITIAL_ALPHA34.txt, TEST_OUTPUT_ALPHA34.txt, LINT_ALPHA34.txt, BROWSER_FIXTURE_ALPHA34.txt. Package verification recorded in external manifest. No deployment. Regulatory simulation, not official label or compliance determination.
