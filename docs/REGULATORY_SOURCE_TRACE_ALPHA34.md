# Source trace | BPOM 10/2026 | Alpha34
Source: uploaded PDF 73 pp SHA256 069a48d3055ae0328f22922b6d990a82a7ebba3ec3cea4bc40c8fc70054de7bc. Visual inspection of pp55,66 and text of pp15–18, 33–53, 67. Metadata JDIH confirms 17 June 2026, BN 394; uploaded p14 has placeholders. No byte-equivalence claim.

| Rule | Source | Implementation |
|---|---|---|
| Garam (Natrium), mg | Pasal 12(2), Lampiran I pp17–18 | use sodium mg directly, no NaCl conversion |
| ALG six groups | Pasal 20, Lampiran III p55 row 27 | 120,370,1000,1500,1400,1400 mg in source order |
| Percent rounding | Lampiran I p16 item 5 | raw ratio and nearest integer |
| Sodium quantity rounding | Lampiran I p16 item 4a,e6 | nearest mg; claim bebas <=5 mg/saji may be zero; educational note only, not lab engine |
| Serving references | Lampiran II pp33,42,43,44,48,50,51,53 | 10 selected examples with codes and pages, not exhaustive |
| Scope/exclusions | Pasal 27 | drinks, powder and concentrate; exclude infant/follow-on/growth formula and PKMK |
| Ready basis thresholds | Lampiran V p66 | sugar excluding lactose g: .5/6/12.5; sodium mg: 5/120/500; total fat g: .5/3/17; inclusive upper A/B/C |
| Sweetener | Lampiran V p66 item 2a–c | A none, B none or natural, C/D either; hold mismatches for review, do not invent grade |
| Plain milk | Lampiran V p66 item 2e | fat exemption only for eligible plain liquid/powder; explicit user confirmation |
| Worst level | Lampiran VI p67 item 2 | worst applicable nutrient level |
| Transition | Pasal 31–34 | 24 months, eligible licenses in transition; Nutri-Level mandatory after 24 months; no automatic compliance verdict |

Not implemented: full 39-nutrient ALG table, exhaustive serving table, legal eligibility or claims compliance, legacy numeric ALG lookup, raw lab rounding engine, official logo generation, OCR changes, clinical use. No automatic transfer to diary or changes to AKG/WHO. User confirms source and category; no independent domain validation.
