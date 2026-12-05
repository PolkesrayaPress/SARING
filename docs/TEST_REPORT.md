# Test report alpha8
Framework POLKESRAYA AI ENGINEERING Chat Edition v2.0-alpha2. Candidate v0.4.4-alpha8. Node v22.16.0, actual bundled datasets.

| ID | Method / criteria | Result |
|---|---|---|
| REG01 | SARING_DATA_DIR=./assets/datasets node --test tests/*.test.js; 51 previous assertions (only version expectations updated) + FONT01–02 | PASS 53/53 |
| SYNTAX | node --check seven JS files | PASS |
| DIFF01 | exact byte equality of assets and unchanged logic; exact expected version and typography edits | PASS |
| DATA01 | 9,810 unique records; original dataset bytes unchanged | PASS |
| PKG01 | ZIP readback CRC and root paths | PASS upon packaging |
| B01/PWA/HOST | Browser font network availability, computed font and viewport / cache update / hosting | NOT_RUN |
| SCI01 | Independent scientific validation | NOT_RUN |
| RIGHTS01 | TKPI, NutriSurvey, AndraFarm redistribution terms | BLOCKED / unresolved |

Evidence: TEST_OUTPUT_ALPHA8.txt; DIFF_REPORT.txt. Google Fonts stylesheet referenced; actual network/font rendering not tested. Font fallback on unavailable external service. Candidate only, local/restricted testing. No deployment.
