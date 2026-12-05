# TEST REPORT | SARING v0.4.5-alpha9
Framework alpha2; runtime manifest SHA-256 22bd7c8d630a8666ff5738fa43069da20214072b27dc3095e6067202bf34f137; Node.js local sandbox; evidence TEST_OUTPUT_ALPHA9.txt, BROWSER_CHECK_ALPHA9.txt, DIFF_REPORT_ALPHA9.txt and BUILD_MANIFEST_ALPHA9.json.

| ID | AC | Method and result | Status |
|---|---|---|---|
| T/A/F/C/I/FONT/UI | AC01,04,05,06,07 | Original 53 checks, existing fixture directory set as documented; 53 passed | PASS |
| UX01 | AC03 | Guide 15 sections, 75 steps, examples, warnings, all routes, no hosting instructions | PASS |
| UX02 | AC04 | 20 distinct FAQ and plain-language help | PASS |
| UX03 | AC05 | Header link, footer ID, focus and style source assertions | PASS |
| UX04 | AC02 | Icon navigation and light-mode hierarchy source assertions | PASS |
| UX05 | AC03,06,07 | Guide cache entry, optional sections and existing control bindings | PASS |
| UX06 | AC01,02 | 10 selected foreground/background contrast pairs >= 4.5:1 | PASS |
| JS01 | AC07 | 8 node --check commands | PASS |
| DIFF01 | AC06 | Assets byte-identical, nine dataset files total 9.810; core version only; catalog, converter, adapter, food-intelligence, contracts unchanged; all previous binding/helper IDs retained; extraction prompt unchanged | PASS |
| B01–B06 | AC02–06 | Ordinary localhost Playwright navigation blocked before first browser assertion | BLOCKED |
| HOST01–03 | AC07 | Deployed runtime/cache upgrade on real hosting | NOT_RUN |
| SCI01 | AC06 | Independent scientific validation | NOT_RUN |

53 baseline tests retained. Version-specific assertions updated only to alpha9; no assertion weakened. First test run F10 failed because existing required SARING_DATA_DIR was absent, fixed by supplying bundled actual data per README. Final run 59/59 PASS. Browser result is not a test of final visual rendering, nor proof of why footer was missing in deployed site. Static checks and contrast pairs do not establish full WCAG compliance.

Manual acceptance: 360/768/1440 px; verify sidebar buttons and active route, light-mode distinct panels, dark-mode legibility, header Pengembang jump and both exact developer names; open all guide sections and links; test 30 questions, six photo modes, calculator and food search; close/reopen after update and verify 9.810 data count.
