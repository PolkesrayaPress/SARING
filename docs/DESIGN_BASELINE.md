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
