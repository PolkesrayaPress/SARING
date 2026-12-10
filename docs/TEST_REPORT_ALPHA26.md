# TEST REPORT | SARING v0.7.8-alpha26
Baseline alpha25 SHA256 5e134dda9cd598a9c2533f44b024ae6abb0607c4061ab0837b598b3d2b22e43b. AC: SARING_SCOPE_ALPHA26.md. Node v22.16.0. Candidate file hashes external manifest. P02/P03/P05/P07.

| ID | AC | Method | Actual | Status |
|---|---|---|---|---|
| BASE26 | 04 | Node baseline suite | 114/114 | PASS |
| RED26 | 02 | Initial 8 new tests against old parser | 6 pass, 2 expected failures (signed value and no-space zero) | FAIL as intended |
| SCI26-01..08 | 02 | Node tests/scientific-alpha26.test.js | 8/8, explicit cases including null, BDD, unit, conversion, threshold, recipe and photo | PASS |
| REG26 | 04 | node --test tests/*.test.js | 122/122 | PASS |
| LINT26 | 04 | node --check all root JS | 14/14 | PASS |
| DATA26 | 01 | JSON inventory/counts/uniqueness/range | 9970 IDs, 9266 barcodes unique, no invalid numeric values under stated bound | PASS |
| SOURCE26 | 01 | DOCX table, PDF text/render and explicit comparison | 21 book numbers + 12 TKPI index numbers match | PASS numeric match only |
| DOMAIN26 | 03 | Expert review, basis/species/method confirmation | not conducted | NOT_RUN |
| UAT26 | 03–04 | Live browser/IndexedDB/PWA | not conducted | NOT_RUN |
| RIGHTS26 | 03 | Source redistribution clearance | pending | BLOCKED |
| PKG26 | 04 | Full/update reconstruction, CRC, hashes, batch sizes | see external manifest | PASS only if external manifest confirms |

Evidence TEST_BASELINE_ALPHA26.txt, TEST_RED_ALPHA26.txt, TEST_OUTPUT_ALPHA26.txt, DATA_AUDIT_ALPHA26.json, SOURCE_TRACE_ALPHA26.csv. RED log is initial subset; range/slash cases were added before final suite. Version assertions C08 and UI02 updated solely for new version/cache. No new browser run; alpha25 fixtures historical only. Expert instruments prepared but not used. No independent reviewer or clinical outcome claim. No deployment. Alpha candidate.
