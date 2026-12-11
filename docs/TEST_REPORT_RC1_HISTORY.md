# SARING 1.0.0-rc1 test report
Candidate scope SARING_SCOPE_RC1.md. Baseline alpha34 ZIP SHA256 c669b61078f35cab88b8b42e78571e5799c1f6f11f584efe9468b00f84bfdb3c. Evidence dated 2026-12-11, Node v22.16.0; Chromium fixture browser. Prior alpha34 report retained separately.
|ID|AC|Method / result|Status|
|---|---|---|---|
|BASE-RC1|4|Node baseline 160/160, TEST_BASELINE_RC1.txt|PASS|
|RC1-01..02|1|39 rows, six groups, sodium match, source pages, null/zero/inequality|PASS|
|RC1-03..05|2|Schema, barcode, duplicate, invalid date, limits, null and malformed input|PASS|
|RC1-06|1–2|UI call references and cache inclusions|PASS|
|REG-RC1|1–4|Node 166/166, TEST_OUTPUT_RC1.txt; version-only test literals aligned|PASS|
|B-RC1|1–4|12 browser combinations, actual HTML/CSS/JS with mocked fetch/storage, invalidation, HTML escaping, bad file rejection, no page errors; BROWSER_FIXTURE_RC1.txt|PASS|
|LINT-RC1|4|node --check root js|PASS|
|DATA-RC1|3|Catalogue JSON counts 9266, 1551 nonempty text, 0 numeric sodium; CSV header inspected|STATIC|
|SRC-RC1|1|Manual transcription compared to rendered uploaded pp 55–56; no independent reviewer|STATIC|
|NATIVE-RC1|5|Native IndexedDB/multitab/service worker/actual hosting|NOT_RUN|
|DOMAIN-RC1|5|Independent scientific/domain review|NOT_RUN|
|RIGHTS-RC1|5|Rights for legacy bundled sources and photos unresolved|BLOCKED|
|OCR-RC1|5|Standalone OCR not included|BLOCKED|
|SEC-RC1|5|Full security, accessibility and performance assessment not executed|NOT_RUN|
RED: focused suite after helper creation before UI wiring failed RC1-06 as intended (5/6 passed); final suite 166/166. Not a complete independent TDD or mutation lab. Browser uses intercepted assets and mock storage; not native production proof. No deployment. Package status in external passport. Release blocked for public stable. Source links may change; external pages are not automatically accessed. Complete AKG/takaran saji/Healthy Choice deferred.
