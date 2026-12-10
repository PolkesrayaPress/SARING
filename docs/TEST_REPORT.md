# TEST REPORT | SARING v0.8.2-alpha30
Baseline SARING-v0.8.1-alpha29-GitHub-Lengkap-Uji-Lokal.zip, SHA256 66d3885acb13a664f0af646ebe9706e9113e046f086b76ac6dae7dc345912156, CRC clean, 390 files.
Framework v2.1-alpha1. Scope: SARING_SCOPE_ALPHA30.md. Candidate: final source identified by external distribution manifest.
| ID | Method / criteria | Actual | Status |
|---|---|---|---|
| BASE30 | Node baseline suite | 145/145 | PASS |
| PH30-01/02 + regression | Node candidate suite | 147/147 | PASS |
| LINT30 | node --check root JS | 16/16 | PASS |
| IMG30 | Pillow decode/dimensions/hash; hero RGBA | 5/5 | PASS |
| B30 | Chromium fixture; 3 widths x 2 themes; all five decoded, contain/center, no document overflow, desktop text area separate, keyboard credit open/close | 6/6 | PASS |
| PRES30 | byte compare other assets + domain files, app outside home, cache code other than version | 145 assets; domain unchanged | PASS |
| NATIVE30 | hosting/PWA/IndexedDB | not executed | NOT_RUN |
| OCR/SCI | OCR full and independent scientific validation | not executed | NOT_RUN |
Evidence: TEST_BASELINE_ALPHA30.txt, TEST_OUTPUT_ALPHA30.txt, BROWSER_FIXTURE_ALPHA30.txt, browser_fixture_alpha30.py, PHOTO_ASSETS_ALPHA30.json and HOME30 screenshots. Chromium isolated data/fetch/storage fixture, fallback fonts, not live site. First run failed version regex C08; updated only expected version. First browser attempt caught syntax error in array closing bracket, corrected and reran browser, syntax and entire Node suite. Python startup emitted unrelated spreadsheet warmup warning; fixture exited 0. Existing photo-specific tests intentionally updated to new authorized photo baseline, no unrelated assertions weakened. Historical H17 test archived. No publication. User attribution USER_REPORTED; no blanket license granted. Rights for other data and atlas, photo participant consent and expert/native validation remain open.
