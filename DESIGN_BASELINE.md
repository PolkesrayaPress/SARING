# Design baseline | alpha6

Reference: user direction to replace the previous magenta theme with navy/yellow/cream/blue-grey, and Gizi institutional style (dark #101828, compact layout, distinct light sections). The latest exact image HEX values were not accessible in the runtime; the following are proposed approximations, not a claim of pixel extraction. No pink/purple retained in the active stylesheet or logo.

| Token | HEX | Role |
|---|---|---|
| Navy | #101828 | Dark background, footer, logo |
| Yellow | #F2C84B | Primary action, highlights |
| Cream | #F7F3E8 | Light background, logo |
| Blue-grey | #64748B | Secondary neutral |
| Dark panels | #1C293C | Distinct sections |
| Light panels | #FFFFFF | Main content |

Alpha8 typography update: Montserrat 400–800 via Google Fonts; system fallback offline; no bundled font files. Palette and other design tokens unchanged. Footer structure was inspected in SANTAP v6.10.0 source index.html, then adapted to SARING routes: logo and disclaimer + developer names, module links, information links. No clinical SANTAP guidance copied. Existing mode preference persists; dark is the default only for new users. On small screens navigation scrolls horizontally instead of taking the whole first screen. Selected contrast pairs checked (UI04); visual/browser acceptance remains unverified.

## Alpha9 | User-facing refresh
Scope: preserve approved alpha8 palette and Montserrat. The uploaded Gizi screenshot (1621 × 1921) is a reference for component hierarchy: colored icon tiles, distinct card fills, layered surfaces, high-contrast hero and readable actions. It is not a request to copy Gizi green/teal colors. Retained navy #101828, yellow #F2C84B, cream #F7F3E8, slate #64748B and existing blue shades; added neutral border shades and derived shadows. Dark remains default; old preference persists. Light mode uses separate white, pale blue, cream and gold panels, with a navy hero. Navigation remains a left sidebar on wide screens and horizontally scrollable tiles on narrow screens. The footer was already present in alpha8; actual reason for user-reported absence is unknown. Alpha9 adds an explicit header jump, visible footer styles and refreshed cache version. Browser proof unavailable; static/contrast checks are not full accessibility verification.


## Alpha10 and Alpha11
Current approved alpha10 palette: #244855, #E64833, #874F41, #90AEAD, #FBE9D0. Montserrat, logo, existing layout/illustration and footer preserved. Alpha11 semantic pairs separate readable ink, links, controls, warning panels and dark hero/footer from light surfaces. Coral remains an accent rather than small text. Darker gradient endpoints and subdued existing background illustration improve contrast margin. Active navigation alone is highlighted. Historical sections above describe previous versions. See TEST_REPORT.md for limited fixture evidence.
