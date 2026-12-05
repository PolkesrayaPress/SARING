# TEST REPORT | SARING v0.6.2-alpha15
Framework POLKESRAYA Chat Edition v2.0-alpha3; STANDARD UI patch. Baseline SHA-256 `dcfd9df4a2bfde91dc09eefcd321bd0283adbe2309424d09ee1408f11a11f01d`.

| ID | Criterion / method | Actual / status |
|---|---|---|
| REG01 | Node 22, all existing tests, version/palette/layout assertions revised for authorized design | 77/77 PASS, TEST_OUTPUT_ALPHA15.txt |
| UI01 | Actual source Chromium isolated fixture, 17 routes and existing integrated flows | PASS, DOM_FIXTURE_ALPHA15.txt |
| PHOTO01 | All four local photographs render, light/dark, 1440/390 | PASS, BP05; fallback BP06 |
| UI02 | Actual card background equal within each visual row, alternating rows when multiple cards per row, 1440/1100/768/390, both themes | 8 combinations PASS, BP07 |
| PHOTO02 | Credit hidden by default, hover opens/closes, keyboard and emulated touch toggle | PASS, BP05/BP08–BP10 |
| COPY01 | Unwanted copy absent on home, all four descriptions >100 characters | PASS, BP11 |
| CT01 | Chromium computed cascade component contrast, gradient endpoints, overlay solid backing | 690/690 PASS, CONTRAST_ALPHA15.json |
| DATA01 | Compare protected assets and business logic byte-for-byte with baseline | PASS, DIFF_ALPHA15.json |
| PKG01 | ZIP reopened, CRC and all contents matched | See external package verification |
| OFF01 | Real IndexedDB, service worker/offline and hosting | NOT_RUN |

Tests use isolated DOM with intercepted local-file responses, not production. Contrast is representative, not a full accessibility certification. Browser network, actual storage and PWA cache upgrade not verified. Photo credit identity and dataset redistribution issues remain unchanged. No deployment. Rollback alpha14, back up local records first.
