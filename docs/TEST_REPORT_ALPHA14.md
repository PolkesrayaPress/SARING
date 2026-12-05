# TEST REPORT | SARING v0.6.1-alpha14
Framework POLKESRAYA Chat Edition v2.0-alpha3; QUICK patch foto lokal. Baseline alpha13 SHA-256 `1238ef6014d4ce6a3449a1d71d587261764e26879a73be5bf6486dd8bb41c332`.

| ID | Metode | Status / bukti |
|---|---|---|
| BASE01 | Node tests baseline alpha13 | PASS 77/77 |
| REG01 | Node tests candidate; assertions version and P07 updated to local photo contract | PASS 77/77, TEST_OUTPUT_ALPHA14.txt |
| UI01 | Chromium fixture actual HTML/CSS/JS, local file responses; 17 routes and product flows | PASS, DOM_FIXTURE_ALPHA14.txt |
| PHOTO01 | Decode and display all 4 images, 1440/390 px, light/dark | PASS 4/4 each of four combinations, same log |
| PHOTO02 | Simulated failed image retains four action links | PASS, same log |
| CT01 | Representative CSS contrast fixture | PASS 660/660, CONTRAST_ALPHA14.json |
| DATA01 | Byte comparison existing assets and business logic | PASS, DIFF_ALPHA14.json |
| PKG01 | ZIP reopened, CRC and source equality | PASS, external verification after creation |
| OFF01 | Real service worker/offline and hosting | NOT_RUN |

Source provenance: four user-uploaded files, optimized with Pillow, no generative modification. Source credits retained from alpha13; original source bytes not independently authenticated. DOM fixture intercepts requests, not deployment. No change to business rules, dataset, design tokens or storage schema. Publication rights and scientific validation remain unresolved. ALPHA CANDIDATE; no deployment. Rollback alpha13; back up user data first.
