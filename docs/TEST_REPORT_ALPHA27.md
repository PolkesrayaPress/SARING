# TEST REPORT | SARING v0.7.9-alpha27
Baseline alpha26 SHA256 ab8e80c2068fb603eb4a6a2f0235de5dfaeeb17d80cc26d48028d2059712f75b. Scope/AC: SARING_SCOPE_ALPHA27.md. Node v22.16.0; browser isolated Chromium fixture with mocked data fetch and storage, real bitmap/canvas, synthetic barcodes. Candidate file and archive hashes in external manifest.

| ID | AC | Method / expected | Actual | Status |
|---|---|---|---|---|
| BASE27 | 03 | node --test tests/*.test.js on alpha26 | 122/122 | PASS |
| RED27 | 01–02 | new scan tests before helper | missing module, not a behavioral RED | NOT_RUN behavioral RED |
| SCAN27-01..08 | 01–03 | deterministic checks for GTIN, exact lookup, pixels, invalid/blank/clipped, native normalization/text adapter, file limits, multiple codes | 8/8 | PASS |
| REG27 | 03 | node --test tests/*.test.js on final candidate | 130/130 | PASS |
| LINT27 | 03 | node --check root JS | 15/15 | PASS |
| B27-01..02 | 01 | Chromium actual bitmap/canvas, generated barcode image, exact product/no-match/checksum | 2/2 fixture scenarios | PASS |
| B27-03..05 | 02 | simulated native text, separate photo review, ambiguous parser, stale result, unsupported fallback | 3/3 fixture scenarios | PASS |
| B27-06 | 03 | both affected routes, 1440/768/390 widths, dark/light; no document overflow | 12/12, no page errors | PASS |
| DATA27 | 03 | SHA-256 every asset path and unchanged schema/logic except version | all 150 assets identical, no storage schema edit | PASS asset comparison; STATIC schema |
| PKG27 | 04 | CRC, SHA, exact reconstructed full and delta, <=90 files per upload part | external manifest | PASS if manifest confirms |
| OCR27 | 02 | true OCR with real labels, Indonesian/English offline engine | Tesseract download DNS failure; no library/worker/WASM bundled | BLOCKED |
| NATIVE27 | 01–03 | real camera, native BarcodeDetector/TextDetector, real photos and independent device matrix | not conducted | NOT_RUN |
| UAT27 | 03 | actual authorized HTTPS, IndexedDB, PWA | not conducted | NOT_RUN |
| DOMAIN27 | 03 | independent nutrition review, publication rights | not conducted/cleared | NOT_RUN/BLOCKED |

Evidence: TEST_BASELINE_ALPHA27.txt, TEST_RED_ALPHA27.txt (import failure only), TEST_OUTPUT_ALPHA27.txt, BROWSER_INITIAL_ALPHA27.txt (fixture setup assigned a class and Playwright attempted to invoke it; corrected fixture, no source change for this), BROWSER_FIXTURE_ALPHA27.txt, browser_fixture_alpha27.py. Version-only assertions C08/UI02 synchronized; all other existing tests preserved. No TDD RED claim. Browser run used mock TextDetector values and native barcode disabled, not an accuracy benchmark. The fallback is narrow for clean aligned EAN13/EAN8/UPC-A images; cannot guarantee recognition of camera photographs, different formats, damaged codes or multi-code detection in all layouts. Existing manual search/label entry retained. No image-derived nutrition. Data and photo rights remain pending. No deployment or independent review. ALPHA CANDIDATE.
