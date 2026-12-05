# TEST REPORT | SARING v0.4.7-alpha11
Framework: POLKESRAYA AI ENGINEERING Chat Edition v2.0-alpha3 (application baseline alpha10). STANDARD, accessibility contrast patch only.
Baseline ZIP SHA-256: 4efe4fc5e962e4a65f7b5de03d6037ee27c2e13ac0ddfb79bcb516e4d91858aa; CRC verified. Candidate style.css SHA-256: f1bb22179d9eeb88684c3ff0158b67d420222bb2397d85fb038ee3ba95fa3cd1.
Environment: Node v22.16.0, Chromium 144.0.7559.96 built on Debian GNU/Linux 13 (trixie), Python Playwright. No production access.

| ID | Acceptance criterion / method | Actual | Status / evidence |
|---|---|---|---|
| AC01 / CT01 | Computed text contrast >=4.5:1 on representative CSS fixture, light and dark, 1440/768/390 px | 516/516; light 258/258; dark 258/258; minimum 4.602:1 | PASS, CONTRAST_ALPHA11.json |
| CT00 | Same fixture on baseline (reproduction) | 118/516 below threshold; light 71, dark 47; minimum 1.014:1 | FAIL on alpha10, CONTRAST_ALPHA10_BASELINE.json |
| AC02 / REG01 | All existing Node tests; version assertions updated only | 59/59 | PASS, TEST_OUTPUT_ALPHA11.txt |
| AC03 / DIFF01 | Compare files and nine dataset assets, preserve functions/storage/help/footer | 9.810 records, all 12 assets byte-identical; app.js and help-content.js identical; core/index/sw version only; 10 listed invariant files unchanged | PASS, BUILD_MANIFEST_ALPHA11.json |
| AC04 / LINT01 | node --check for root JS files | 8/8 (app.js, catalog.js, converter.js, core.js, food-intelligence.js, help-content.js, santap-adapter.js, sw.js) | PASS, BUILD_MANIFEST_ALPHA11.json |
| B01 | Full application render at local HTTP origin | ERR_BLOCKED_BY_ADMINISTRATOR on baseline attempt | BLOCKED; no full candidate navigation test |
| B02 | Actual hosting, PWA cache upgrade, interaction and user acceptance | Not executed | NOT_RUN |
| SCI01 | Independent scientific validation and dataset rights | Not evaluated in this batch | NOT_RUN / unchanged restriction |

Method CT01: Playwright set_content on an isolated representative HTML fixture, actual stylesheet and browser-computed cascade; contrast calculated from foreground/background and gradient stop endpoints with alpha compositing. It is not a complete WCAG audit, actual app render, screenshot pixel test, interaction-state test or verification of font download. Decorative SVG/pseudo-elements, gradient interior, hover/focus/disabled states and all dynamic contents are not exhaustively measured. See docs/contrast_fixture.py. The fixture deliberately uses readable text icons as proxies. 516 checks are repeated element/viewport combinations, not 516 distinct components. Baseline failure retained as evidence. Previous UI tests did not validate the CSS cascade; new fixture guard exits nonzero on contrast failure. No production changes.

Install: backup user data, replace files in test environment with full ZIP contents, close tabs/reopen and confirm v0.4.7-alpha11, then check light/dark, forms, guide, FAQ and footer. Rollback alpha10, keep IndexedDB; do not delete site data. Dataset redistribution unresolved; local test only. ALPHA CANDIDATE, not STABLE.
