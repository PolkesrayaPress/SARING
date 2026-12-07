# TEST REPORT | SARING v0.7.5-alpha23
Framework v2.1-alpha1. Baseline archive SHA-256 4986cd1f87046f5c782fba8b761082f1b3c5675e5de3cdee8ee3abc6183dfc57. Scope AC01–05 in SARING_SCOPE_ALPHA23.md.

| Test ID | AC | Method | Actual | Status |
|---|---|---|---|---|
| BASE23 | AC04 | Node baseline suite | 99/99 | PASS |
| K23-01..06 | AC01–03 | Node tests | 6/6, contribution/source/basis, null, zero, invalid input, increase, brand | PASS |
| REG23 | AC04 | Node final candidate suite | 105/105; two version assertions updated only for release ID | PASS |
| LINT23 | AC04 | node --check root JS | 14/14 | PASS |
| B23-01 | AC01,04 | Chromium fixture 1440/1100/768/390 both themes | 8/8, brand visible and no document overflow | PASS |
| B23-02..05 | AC02,03 | Chromium fixture | trace, partial, stale output, unit/basis guard, local ID and source selection, blocked recipe | PASS |
| PKG23 | AC05 | ZIP CRC and overlay reconstruction | see external distribution manifest | see manifest |
| SCI23 | AC02 | independent domain review | not performed | NOT_RUN |
| HOST23 | AC04 | live HTTPS, IndexedDB, PWA | not performed | NOT_RUN |

Evidence: TEST_BASELINE_ALPHA23.txt, TEST_RED_ALPHA23.txt, TEST_OUTPUT_ALPHA23.txt, BROWSER_FIXTURE_ALPHA23.txt. RED initial three positive cases failed because new helper did not exist; original negative test passed for non-specific throws, subsequently strengthened to exact expected errors. Two additional tests added for increase and branding. No claim of full TDD across all behaviors. Browser fixture uses actual source with isolated data URLs, substituted fetch and empty storage fixture, no native offline/persistence or hosting evidence; no independent audit. B23 executed before only standalone photo-manager wording and documentation/test-only changes; tested main app, CSS and engine unchanged. No overall WCAG claim. User-entered values remain user-confirmed, not scientifically validated. Preserve source dataset values and atlas rights status. No food-preservation salt reduction advice. No new nutrition data. ALPHA CANDIDATE, restricted/local only. No publication.
