# TEST REPORT | SARING v0.7.6-alpha24
Framework v2.1-alpha1; scope and AC SARING_SCOPE_ALPHA24.md. Baseline ZIP SHA256 0cae21b1ccd4eeb5918952d511cf9aae9e4f2740f56ef5547c097ac650a6e2df. Candidate runtime file hashes in external distribution manifest.

| ID | AC | Environment/method | Expected / actual | Status |
|---|---|---|---|---|
| BASE24 | 04 | Node 22, baseline suite | 105/105 | PASS |
| P24-01..04 | 01–03 | Node, portion.test.js | positive measured gram, confirmation, exact name/unit, backward backup, duplicate rejection, unsafe image rejection; 4/4 | PASS |
| REG24 | 04 | Node final candidate suite | 109/109 | PASS |
| LINT24 | 04 | node --check all 14 root JS | 14/14 | PASS |
| B24-01..03 | 01–02 | Chromium fixture, actual app and canvas, mock storage/fetch | confirm required; JPEG; route revisit; weight only; mismatch rejected | PASS |
| B24-04 | 04 | Chromium fixture, 1440/768/390 both themes | no overflow, portion panel visible; 6/6 | PASS |
| B24-05..06 | 02–03 | Chromium fixture | new recipe quantity only; export JSON captured as Blob, delete and restore mock state | PASS |
| HOST24 | 03–05 | localhost native browser navigation | ERR_BLOCKED_BY_ADMINISTRATOR; no native IDB or PWA proof | BLOCKED |
| SCI24 | 01–02 | measured public reference and independent review | not performed; no measured public dataset introduced | NOT_RUN |
| PKG24 | 05 | Python ZIP CRC, path and overlay hashes | see external manifest | see manifest |

Evidence: TEST_BASELINE_ALPHA24.txt, TEST_RED_ALPHA24.txt, TEST_OUTPUT_ALPHA24.txt, BROWSER_LOCALHOST_BLOCKED_ALPHA24.txt, BROWSER_FIXTURE_ALPHA24.txt and browser_fixture_alpha24.py. Initial RED helper tests failed because exports missing; not full behavior-driven RED evidence. UX01 expected guide steps updated 75 to 77 for two new instructions, all prior guide checks retained. Version assertions updated only for new version. Fixture uses actual HTML/CSS/JS, mock fetch/storage, fallback fonts; captures export Blob rather than actual download. Synthetic icon used for image conversion, not real measured food. No actual native persistence or full accessibility/hosting evidence. Rights and independent validation remain unresolved. Alpha candidate only.
