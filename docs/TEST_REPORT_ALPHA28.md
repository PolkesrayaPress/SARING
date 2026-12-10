# TEST REPORT | SARING v0.8.0-alpha28
Baseline alpha27 SHA256 f12e7362a820ec32aaa796e03bc49b41a132a9db4c374bd20eae486f79b3bcbe. Scope: SARING_SCOPE_ALPHA28.md. Node v22.16.0, Chromium isolated fixture with simulated fetch/IndexedDB. Candidate archive and file hashes in external distribution manifest.

| ID | AC | Method / criterion | Result | Status |
|---|---|---|---|---|
| BASE28 | 04 | Node suite on exact extracted alpha27 | 130/130 | PASS |
| RED28 | 01–03 | new test imports before implementation | missing export, not behavioral RED | NOT_RUN behavioral RED |
| D28-01..03 | 01 | 7/30-day calendar, explicit zero/null/empty/partial, separate plans, invalid dates, name grouping | 3/3 | PASS |
| C28-01..03 | 02–03 | 30 unique actions, local dates, confirmation/undo, future/outside period, backup compatibility | 3/3 | PASS |
| REG28 | 04 | all unit tests final candidate | 136/136 | PASS |
| LINT28 | 04 | node --check root JS | 15/15 | PASS |
| B28-01 | 01 | empty actual vs existing plan, history empty | verified fixture | PASS |
| B28-02 | 01 | add known and null, delete, 30 days and refresh | verified fixture | PASS |
| B28-03 | 02–03 | start, mark, navigate, undo, reset; diary and plan preserved | verified fixture | PASS |
| B28-04 | 04 | 2 routes x 3 widths x 2 themes, no doc overflow | 12/12, no page errors | PASS |
| DATA28 | 04 | compare SHA256 all assets | 150/150 identical | PASS |
| PKG28 | 05 | CRC, exact reconstruction, <=90 files | external manifest | PASS if manifest confirms |
| NATIVE28 | 03–05 | actual HTTPS IndexedDB/PWA, device and multi-tab persistence | not run | NOT_RUN |
| DOMAIN28 | 04 | nutrition expert review, educational outcome, rights | not reviewed/cleared | NOT_RUN/BLOCKED |
| OCR28 | 04 | independent OCR engine, real labels | unchanged from alpha27 | BLOCKED / NOT_RUN |

Evidence: TEST_BASELINE_ALPHA28.txt, TEST_RED_ALPHA28.txt, TEST_INITIAL_ALPHA28.txt, TEST_OUTPUT_ALPHA28.txt, BROWSER_FIXTURE_ALPHA28.txt, browser_fixture_alpha28.py. Initial regression had 135/136 because literal cache version in C08 was stale; corrected only expected version, not criteria. UI02 version also updated. No claim of behavioral RED. Browser uses actual source with simulated storage/fetch, not actual hosting or native storage; no full accessibility or multi-tab concurrency test. Challenge is self-reported practice, one cycle only; no medical or effectiveness claim. Existing diary records with invalid calendar dates are excluded from trend and counted; no destructive migration. No complete-day inference from recorded values. New optional backup field challenge may be discarded by alpha27 on subsequent writes. All previous asset files unchanged. Historical alpha27 reports retained separately. No deployment. ALPHA CANDIDATE.
