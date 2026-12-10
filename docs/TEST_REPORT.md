# TEST REPORT | SARING v0.8.3-alpha31
Baseline SARING-v0.8.2-alpha30-GitHub-Lengkap-Uji-Lokal.zip, SHA256 7d8a35d5b9638d67459d986f8c62bbb7d5921c0b14f1d51f3486bb2d08ca32f5, 409 files, CRC clean. Scope SARING_SCOPE_ALPHA31.md. Candidate identity in external distribution manifest.
| ID | Method / criterion | Actual | Status |
|---|---|---|---|
| BASE31 | node --test tests/*.test.js on alpha30 | 147/147 | PASS |
| RED31 | new cover/scale criterion on baseline | 1 intended failure, 1 pass | FAIL (expected RED) |
| REG31 | node --test tests/*.test.js on final runtime | 147/147 | PASS |
| LINT31 | node --check root JS files | all pass | PASS |
| IMG31 | exact upload bytes; Pillow RGBA extrema 0/255, 1856x1516 | exact | PASS |
| B31 | Chromium fixture; 1440/768/390 both themes; cover 4:3, uniform scale, clip, no overflow, routes, hero credit keyboard | 6/6; no page errors | PASS |
| PRES31 | compare immutable baseline to candidate | 149 other assets identical; domain unchanged; app dimensions only | PASS |
| NATIVE31 | hosting/PWA/IndexedDB | not run | NOT_RUN |
| OCR/SCI | full OCR, independent scientific validation | not run | NOT_RUN |
Evidence: TEST_BASELINE_ALPHA31.txt, TEST_RED_ALPHA31.txt, TEST_OUTPUT_ALPHA31.txt, BROWSER_FIXTURE_ALPHA31.txt, browser_fixture_alpha31.py, PHOTO_ASSETS_ALPHA31.json, HOME31 screenshots. Version-specific expectations updated; old containment rule superseded by explicit owner instruction, not weakened for unrelated functions. Browser uses isolated mocked data/storage, fallback fonts. Actual original hero file identical to source upload of alpha30, now used directly. CSS proportional cover intentionally crops the visible area, no pixels altered in card assets. Existing text, header, navigation, daily panel sequence, and footer retained. Not pixel-identical to illustrative mockup. No deployment. Rights and consent unresolved as before.
