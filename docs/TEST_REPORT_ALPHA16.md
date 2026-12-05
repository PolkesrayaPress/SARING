# TEST REPORT | SARING v0.6.3-alpha16
POLKESRAYA Chat Edition v2.0-alpha3; STANDARD. Baseline alpha15 SHA-256 522135fd1b4b53cad2b8eec0bd092e66f372f3c4030f70b99fb54a8e0e08853b.

| ID | Method / actual result | Status |
|---|---|---|
| REG01 | Node 22, 77/77 tests; only version assertions updated | PASS |
| UI01 | Actual-source isolated Chromium fixture, 17 routes, existing flows, no JS page errors | PASS |
| UI02 | 8 viewport/theme combinations, hero decode, row colors, no horizontal overflow | PASS |
| UI03 | Four preview combinations with mocked empty diary; logo and five image placements decoded | PASS |
| UI04 | Module scroll action and header href/hash route; normal link click blocked by injected fixture origin | PASS for scoped checks; real navigation NOT_RUN |
| CT01 | Existing component CSS fixture, 688 checks, zero failures; does not establish new hero contrast fully | PASS |
| DATA01 | All assets and protected logic byte-identical; core differs only by version | PASS |
| OFF01 | Actual HTTP/HTTPS navigation blocked by administrator; real storage, PWA/offline, hosting | BLOCKED / NOT_RUN |

Evidence: TEST_OUTPUT_ALPHA16.txt, DOM_FIXTURE_ALPHA16.txt, PREVIEW_ALPHA16.txt, CONTRAST_ALPHA16.json, DIFF_ALPHA16.json, HOME_ALPHA16_*.jpg. Preview uses mock storage with no diary data and font fallback because external network blocked. The actual-source fixture tests storage failure handling, not real storage. No full accessibility conformance claim. Real photographic hero reuses user's meal photo, not generated mockup artwork. No deployment or public release. Data distribution rights and scientific validation remain unresolved.
