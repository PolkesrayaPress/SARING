# TEST REPORT | SARING v0.8.4-alpha32
Baseline ZIP SHA256 ff63c352416e24f21659ef6f400cde81c0d43eaf8158aa225d23085120adf78c, 426 files, CRC clean. Scope SARING_SCOPE_ALPHA32.md. Candidate identity in external manifest.
| ID | Method and criterion | Actual | Status |
|---|---|---|---|
| BASE32 | Node baseline without added test | 147/147 | PASS |
| RED32 | versioned stylesheet and exact precache test on baseline | 1 intended failure | FAIL (expected RED) |
| REG32 | Node suite on candidate | 148/148 | PASS |
| LINT32 | node --check root JS files | all pass | PASS |
| B32 | Chromium actual HTML stylesheet link via isolated route, actual CSS/JS/photos, 1440/768/390 both themes; cover 4:3, hero scaling, credit keyboard, routes, no overflow/page errors | 6/6 | PASS |
| PIX32 | compare 15 sampled 7x7 RGB patches including both side edges per photo against proportional crop of source; mean channel error <12 and max <35 per frame | 24/24 | PASS |
| PRES32 | compare original asset bytes and app.js/storage.js/PHOTO_CREDITS.md | 150 assets unchanged; app.js, storage and credits unchanged | PASS |
| NATIVE32 | production URL, installed service worker, IndexedDB | not accessed | NOT_RUN |
Evidence TEST_BASELINE_ALPHA32.txt, TEST_RED_ALPHA32.txt, TEST_OUTPUT_ALPHA32.txt, BROWSER_FIXTURE_ALPHA32.txt, browser_fixture_alpha32.py and HOME32 screenshots. Fixture uses intercepted local responses, mocked storage, fallback font; not native PWA or website. Initial candidate C08 failed due to old version literal; updated version expectation only, rerun passed. USER_REPORTED screenshot is consistent with old 16:10/contain but deployed cause not proven. No deployment. Other rights, OCR and expert validation blockers remain.
