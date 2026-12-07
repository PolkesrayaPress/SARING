# TEST REPORT | SARING v0.7.2-alpha20
POLKESRAYA AI ENGINEERING Chat Edition v2.0-alpha3. Scope: SARING_SCOPE_ALPHA20.md. Baseline alpha19 actual Node: 86/87, C08 failed due to cache version mismatch. Baseline HTML/package also had alpha18 version. Candidate updated expected version only in existing tests; no checks removed.

| ID | Method and result | Status |
|---|---|---|
| REG20 | Node 22.16.0, node --test tests/*.test.js: 87/87 | PASS |
| B20 | Actual-source isolated Chromium via Playwright: 4 widths x 2 themes, bowl bounding rectangle centered and contained, photo rows equal height, no horizontal overflow, all photos decoded, no page errors | 8/8 PASS |
| DATA20 | 39 protected assets and logic files byte-identical to alpha19; no deletions | PASS |
| V20 | Version in HTML, core, package, cache and README synchronized; unit C08 and UI02 pass | PASS |
| HOST20 | Actual hosting, PWA update, real IndexedDB and real devices | NOT_RUN |
| SCI20 | Independent nutrition verification | NOT_RUN |
| RIGHTS20 | Publication rights for restricted sources and new photo unresolved | BLOCKED |

Evidence: TEST_BASELINE_ALPHA19.txt, TEST_OUTPUT_ALPHA20.txt, BROWSER_FIXTURE_ALPHA20.txt, browser_fixture_alpha20.py, DIFF_ALPHA20.json. Bounding rectangle is a conservative visually identified approximation of the actual bowl, not automatic segmentation. Browser fetch/storage mocked, fallback font, no live deployment. CSS centers the photo in a square area within existing 16:10 frame; neutral side areas intentionally retained. Original image unchanged. No new database extraction or claims of scientific validation. Historical alpha18 reports retained separately.
