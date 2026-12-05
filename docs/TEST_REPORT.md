# TEST REPORT | SARING v0.6.4-alpha17
POLKESRAYA Chat Edition v2.0-alpha3. Candidate source identity and baseline SHA-256 in DIFF_ALPHA17.json.

| ID | AC | Method / result | Status | Evidence |
|---|---|---|---|---|
| REG17 | 04 | Node 22.16.0, 78/78; 77 baseline and one new hero asset test | PASS | TEST_OUTPUT_ALPHA17.txt |
| IMG17 | 01 | exact selected upload SHA-256 equals bundled WebP; 1672x941, 248418 bytes | PASS | HERO_ASSET_ALPHA17.json |
| UI17 | 02 | Chromium isolated DOM, 1440/1100/768/390 both themes; image decoded, conservative plate bounds in image container, no copy overlap or horizontal overflow; height of rendered photo >=95% of image panel | PASS 8/8 | HERO_FIXTURE_ALPHA17.txt |
| CREDIT17 | 03 | Chromium hover and keyboard attribution; image failure fallback with action visible | PASS | HERO_FIXTURE_ALPHA17.txt |
| CT17 | 02 | 10 selected solid foreground/background hero pairs; min 5.528:1 | PASS | HERO_CONTRAST_ALPHA17.json |
| DATA17 | 04 | 9810 food records, 9266 product records; all prior assets and protected logic byte-identical | PASS | DIFF_ALPHA17.json |
| PKG17 | 05 | CRC, archive structure and version checks after packaging | PASS | external package verification |
| OFF17 | 05 | actual IndexedDB, PWA/offline, public hosting, real touch and full accessibility | NOT_RUN | fixture is isolated |

Initial layout failed height criterion at 768px; breakpoint changed to 850px and title sizing refined; all 8 combinations rerun. Actual-source fixture rewrites module imports to data URLs, mocks fetch/storage, uses local image route and fallback fonts, no real network/storage/service worker. Photo is user-selected AI-edited derivative of Pexels source, not untouched original; no new generation. No claim of scientific or redistribution clearance. Previous reports historical.
