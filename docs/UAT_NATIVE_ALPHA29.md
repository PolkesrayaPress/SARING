# Native UAT | Alpha29 | NOT_RUN
Use authorized restricted HTTPS environment, synthetic records only. Source rights must be cleared before any public hosting. Never publish personal backups. Verify exact version and close all old tabs before starting. Use separate test origin/profile and preserve backups. Record device/browser/version, date, candidate hash, observed result and evidence with no private data.

| ID | Steps | Acceptance |
|---|---|---|
| N29-01 | Add diary item with known 120 mg and another with unknown; reload and reopen. | Both persist; unknown is not zero. |
| N29-02 | Open two alpha29 tabs with same state. Add record A in tab 1; attempt save B in stale tab 2. | Tab 2 rejected with reload guidance; A retained. Copy input B, reload and retry; both present. |
| N29-03 | In stale tab 2 export backup after tab 1 writes. | File includes A. Restore only in separate test profile after explicit replace confirmation; compare state incl. goals, portions/photos, menu plans and challenge. |
| N29-04 | Try malformed JSON, wrong schema, oversized restore; deny browser storage or simulate quota failure in test profile. | No silent reset, success only after transaction complete. Failed restore preserves existing data. Unreadable storage cannot export misleading blank backup. |
| N29-05 | Wait for service worker active/controller. Visit atlas picture online. Go offline and reload exact app URL. | Core modules and known cached picture work; previously unvisited photo may be unavailable. No claim of all-photo offline. |
| N29-06 | On authorized test copy simulate a photo whose bytes do not match manifest; reload online with fresh cache. | SW does not serve/cache mismatched image; correct version required. Do not alter original source. |
| N29-07 | Test two app scopes on same origin, update one. | Alpha29 scoped cleanup does not remove other scoped caches. Legacy caches intentionally not deleted; clear only after backup and scope review. |
| N29-08 | Test update with old tab open, then close all tabs and reopen after complete deploy. | No stale version mistaken for new. Verify header/footer version. Do not write from alpha28 after opening alpha29. |
| N29-09 | Test real EAN-13/EAN-8/UPC labels, glare/rotation/blur and multiple codes. | Exact candidate only after user confirmation; manual fallback on failures. |
| N29-10 | Test real Indonesian labels with supported native TextDetector, then with unavailable/hung detector. | Per-photo text only, timeout/fallback, no automatic nutrient transfer; measure recognition errors separately. |
| N29-11 | After obtaining verified compatible offline OCR assets, validate local worker, WASM, language packs, network requests, offline reload and actual printed labels. | No hidden remote fallback; all dependency licenses/hashes verified; native tests required. Current alpha29 does not include this engine. |
| N29-12 | Keyboard, mobile, light/dark, storage error messages, layout and load time. | No regressions; record actual outcomes, not blanket WCAG or performance claims. |

Rollback: save a separate backup, close all tabs, restore alpha28 package at restricted origin and refresh cache, verify version and data. Alpha28 has no stale-write guard. Do not delete IndexedDB or site data before verifying backup. No public deployment approved.
