# TEST REPORT | SARING v0.8.1-alpha29
STANDARD; baseline SHA256 36f4e085abe39833689f2e07fc05d18d6c2aca9fae4d03a1bb9c8fdc36bb3e23. Scope: SARING_SCOPE_ALPHA29.md. Candidate file hashes and archive identity: external distribution manifest. Node v22.16.0; Chromium with actual source and simulated fetch/IndexedDB; SW lifecycle/fetch tested in Node VM with simulated CacheStorage and real SHA256.

| ID | AC | Method / criterion | Actual | Status |
|---|---|---|---|---|
| BASE29 | 04 | exact alpha28, node --test tests/*.test.js | 136/136 | PASS |
| RED29 | 02 | four SW behavior tests on baseline | four intended failures | FAIL (baseline, expected) |
| H29-01..04 | 02 | reload install, scope, photo hash, mismatch and offline reuse | 4/4 | PASS |
| H29-05..07 | 01 | simulated transaction read/commit/abort, stale snapshot, blocked open | 3/3 | PASS |
| H29-08 | 03 | timeouts and late cleanup using synthetic detector and promises | 1/1 | PASS |
| H29-09 | 02 | scoped cache cleanup, leave other and legacy caches intact | 1/1 | PASS |
| REG29 | 04 | all tests on final runtime candidate | 145/145 | PASS |
| LINT29 | 04 | node --check each root JS | 16/16 | PASS |
| B29-REG | 04 | repeat dashboard/challenge DOM flows; 2 routes x 3 widths x 2 modes | three flow checks and 12/12 layout, no pageerror | PASS (fixture) |
| B29-01 | 01 | simulated external write while stale view open | reject, preserve new record | PASS (fixture) |
| B29-02 | 01 | export after simulated external write | latest record present in exported Blob | PASS (fixture) |
| NATIVE29 | 01–04 | localhost browser navigation | ERR_BLOCKED_BY_ADMINISTRATOR | BLOCKED |
| OCR29 | 03 | obtain Tesseract browser binaries | curl registry: Could not resolve host | BLOCKED |
| REAL29 | 03–04 | actual device camera/OCR accuracy, PWA offline and multi-tab IndexedDB | not executed | NOT_RUN |
| DOMAIN29 | 04 | domain expert and rights | not approved | NOT_RUN/BLOCKED |

Evidence: TEST_BASELINE_ALPHA29.txt, TEST_RED_ALPHA29.txt, TEST_OUTPUT_ALPHA29.txt, BROWSER_FIXTURE_ALPHA29.txt, browser_fixture_alpha29.py. Baseline RED covers cache behavior only; storage and OCR tests authored after patch, no behavioral RED claimed for them. H29-04 fixture unknown path corrected to valid-shaped nonregistered atlas name; mismatch/unknown negative checks preserved. Two existing tests updated only version constants. No full accessibility/security/performance audit or independent review. Browser fixture deliberately mocks storage; it does not test true serial transaction scheduling or native service worker. Native offline is not claimed. All 150 asset files and style.css unchanged. No new numeric values, photos or new routes. Packaging checks are in external manifest. ALPHA CANDIDATE.
