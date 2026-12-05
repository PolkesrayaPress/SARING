# PROJECT_STATE | SARING v0.4.5-alpha9
POLKESRAYA AI ENGINEERING v2.0-alpha2 | STANDARD | M01, M11–15, M17, M20–23, M32–33, M36–37, M46.
Baseline: SARING-v0.4.4-alpha8-GitHub-Lengkap-Uji-Lokal.zip; SHA-256 ae399e961c4c237b106e77a4bc69dbbcfb783465e1a4bdd090dcdcbad98eac69. Original immutable.
Scope: AC01 existing palette and Montserrat preserved; AC02 button navigation and contrasted light panels; AC03 public guide without hosting, 15 sections and 75 steps; AC04 plain-language UI and 20 FAQ, 30 quiz items; AC05 preserve footer credits and provide direct access; AC06 preserve 9.810 references, all routes, controls and guards; AC07 version/cache and single complete package. Non-goals: database edits, architecture rewrite, deployment, scientific validation.
Candidate runtime manifest SHA-256: 22bd7c8d630a8666ff5738fa43069da20214072b27dc3095e6067202bf34f137
Actual changes: index.html, style.css, app.js, help-content.js, core.js (version only), sw.js, package.json, README, docs, tests. Data and assets byte-identical, catalog/converter/adapter/food-intelligence unchanged. Data contracts, storage namespace and extraction prompt unchanged.
Evidence: 53 regression tests + 6 new checks = 59/59 PASS, 8 JS syntax checks PASS, data and controls preservation PASS. First test invocation omitted existing SARING_DATA_DIR and F10 failed on missing test prerequisite; rerun with documented variable passed, no check weakened. Browser navigation BLOCKED ERR_BLOCKED_BY_ADMINISTRATOR, user acceptance NOT_RUN.
Decision: default dark maintained; light palette variants and visible icon button cards; technical controls optional under details; guide and FAQ remain accessible. Footer absence USER_REPORTED, not diagnosed on deployed site.
Blockers: browser and hosting runtime, OCR compatibility, scientific validation, redistribution rights for TKPI/NutriSurvey/AndraFarm remain unresolved.
Release: ALPHA CANDIDATE, restricted testing only; do not publish restricted dataset without rights review. No production deployment.
Rollback: save user backup, replace complete candidate files with alpha8, close tabs and reload; never delete IndexedDB without backup.
Next: user test 360, 768, 1440px, both themes, footer jump, guide sections, label input, data search and cache update.
