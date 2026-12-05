# TEST REPORT | SARING v0.6.0-alpha13
Framework alpha3; MAJOR vertical slice. Candidate scope: CSV catalog, product flow, real photo cards, documentation, cache. Baseline alpha12 SHA-256 ec6da8d985e1f812123ef8957628cf98e893ac75c9245addce20e9c4ccbbcfac.

| ID | Criteria / method | Result / evidence |
|---|---|---|
| REG01 | Existing 69 Node tests, only version assertions updated | PASS 69/69, TEST_OUTPUT_ALPHA13.txt |
| P01–P08 | Actual product counts, null, lookup, leading zeros, source hash, cache manifest, missing shard, photo opt-in | PASS 8/8, same log |
| BF01–BF08 | Isolated Chromium UI, existing interactions and 17 routes | PASS, DOM_FIXTURE_ALPHA13.txt |
| BP01–BP05 | Product to label, calculator/plan, compare A/B, missing composition, photo opt-in/link fallback | PASS, same log; no external image success tested |
| CT01 | Computed CSS representative fixture, gradient stops, three widths, two themes | PASS 660/660 (516 existing + 144 photo card); CONTRAST_ALPHA13_EXTENDED.json |
| LINT01 | node --check all root JS | PASS 10/10 |
| DATA01 | Compare 12 existing assets byte-for-byte to alpha12 | PASS; DIFF_ALPHA13.json |
| PHOTO01 | Source page/license checks | STATIC; PHOTO_CREDITS.md |
| PHOTO02 | Download actual photos to bundle | BLOCKED DNS / download failed; only remote URLs included |
| PHOTO03 | Live remote photo delivery / visual actual images | NOT_RUN |
| PWA01 | Real IndexedDB, upgrade/offline cache | NOT_RUN |
| HOST01–03 | Deployment and real hosting | NOT_RUN |
| SCI01 | Expert validation and source redistribution | NOT_RUN / unresolved |

Node v22.16.0 and Chromium via Playwright isolated fixture; fetch uses local files; no real network/storage/SW. Contrast does not prove full WCAG or photo rendering. Parser selects available language, no translation, no inference of sodium; not independently reviewed. No production action. ALPHA CANDIDATE.
