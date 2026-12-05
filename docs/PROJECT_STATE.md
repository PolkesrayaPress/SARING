# PROJECT_STATE | SARING v0.4.4-alpha8
POLKESRAYA AI ENGINEERING v2.0-alpha2; QUICK; M01,11,12,14,15,17,20–23,32.
Baseline alpha7 SHA-256 ea07d660984b8842bac072f8f67dba4ea85ad7219398ab2b4682b633647afd84. Original immutable.
Scope: Montserrat UI, fallback, version/cache, documentation and regression tests. AC1 font config/inheritance; AC2 exact data and feature preservation; AC3 version/cache synchronization; AC4 ZIP root README and integrity. Non-goals: visual redesign, scientific validation, data edits, deployment.
Decision: Google Fonts stylesheet, not bundled; requires internet for Montserrat when uncached, offline system font fallback. No health data sent by font request; standard network metadata may be visible to provider.
Candidate only; local/restricted testing. Rollback alpha7 after backing up data. Browser and public data rights remain unresolved. See TEST_REPORT.md and DIFF_REPORT.txt.
Evidence: 53/53 Node tests PASS; seven syntax checks PASS; exact data and logic diff PASS. Runtime rendering and hosting NOT_RUN.
