# Research batch 05 — final fifteen candidates

Reference date 2027-01-01. See [source catalogue](../sources.md). All 15 remaining candidates investigated, including renewed research for Arauca and Quibdó.

| Terminal | Status | Sources | Result | Still needed |
|---|---|---|---|---|
| Girardot | `partial` | S113, S114, S115 | Historical photos of passenger corridor with platform marker 3 and alighting platform; current layout unknown | Current map, platform numbers and location check |
| Honda | `partial` | S116, S117, S118 | 2026 Honda operations manual describes passenger facilities and boarding/alighting; historical photos; no map | Current public floor plan |
| La Plata | `partial` | S119, S120, S121 | Historical waiting facility photos; operator website with route overview; no map | Layout, boarding and alighting points, current route connections |
| Melgar | `plan_found` | S122, S123 | 2020 brochure in UNIMINUTO study p. 50 contains first-floor commercial map; image visually reviewed; details too small and currency unknown | Original high-resolution brochure; verify current public layout and rights |
| Ocaña | `partial` | S124, S125 | Historical waiting facility and boarding platform photos; current commercial terminal listing; no map | Current passenger floor plan |
| Pamplona | `partial` | S126, S127, S128 | Historical ticket office and boarding/alighting photos; map in Sánchez 2015 is a design for San Vicente de Chucurí, not Pamplona | Current existing terminal map |
| Pitalito | `partial` | S129, S130 | Manual version 1 dated 2019, published in 2025, describes shared alighting and carrier-specific boarding; no map | Current map and platform assignment |
| San Gil | `partial` | S131, S132, S133 | Official 2026 transparency plan mentions ticket offices and urban taxi bays; 2026 newspaper reports 84 waiting seats; do not use academic new design as current map | Current map and precise taxi connection |
| Socorro | `partial` | S134, S135, S136 | Historical photos of ticket offices, waiting space, passenger corridor, stairs and ramp signage; do not use 2006 new construction feasibility study as existing map | Current map, level layout and accessibility check |
| Tuluá | `partial` | S137, S138, S139 | New terminal opened December 2019; 33 commercial spaces at opening; municipality confirms operation in 2026; do not use photos predating 2019 | Current new site map |
| Villagarzón | `partial` | S140, S141, S142 | Building completed in 2015 with 10 ticket offices, 12 shops and boarding/alighting; current operation unverified; separate local cooperative departures | Current operation, map, link individual departure points separately |
| Necoclí | `search_pending` | S143, S144, S145 | Municipality purchased land in 2023; 2024–2027 development plan still envisages construction and operation; informal departure points not confirmed as current central terminal | Current implementation status and individual bus departures; separate maritime terminals |
| Turbo | `search_pending` | S146, S147, S148 | Commercial directory lists terminal; architect's project and regional presence do not prove current layout or authorization; current location unclear | Verify existing land terminal and operator; separate port projects |
| Arauca | `search_pending` | S149, S150 | Municipality mentions terminal; follow-up sources confirm administrative dispute and Asotrasmar departure in November 2026; reopening or continuity unconfirmed | Current operator, operating departure point and passenger map |
| Quibdó | `search_pending` | S151, S152 | 2026 oversight file refers to actual Terminal Cabi location in 2022; current operation uncertain; no usable map | Confirm current departure point and operator; do not adopt old layout |

## Melgar: new concrete map source

The study *Modelo de gestión financiera de la Terminal de Transportes de Melgar* reproduces a 2020 operator brochure. PDF page 50 (illustration 5, commercial space sales section) contains a map labelled **1er PISO**, alongside photographs and an aerial image of the existing complex. PDF page 49 reports opening on 25 August 2018. The image on p. 50 was directly reviewed visually; it is a compact commercial map, not a fully readable construction drawing. The small legend cannot be reliably read; no platform IDs, distances, coordinates or paths were derived from it. The current website is available in the search index; direct opening returned an access check. Request the original brochure or current passenger map from the operator.

## Exclusions and uncertainties

- Pamplona: Sánchez (2015) provides concrete drawings, but the title names San Vicente de Chucurí in Santander. The university name is not the project location.
- Tuluá: new terminal opened in December 2019; old photos and location information do not prove current layout.
- Girardot, San Gil and Socorro: do not use relocation studies and feasibility designs as current maps.
- Honda: search index gives a heading mentioning Tuluá, but content explicitly identifies Honda operations manual; operator lists 2026 manual. It contains no confirmed physical map.
- Pitalito: PDF posted in 2025, internal version date 2019. Do not treat as a situation revised in 2025.
- Villagarzón: evidence of historically completed complex, no independent current operating check. Local cooperative has separate departure points.
- Arauca, Quibdó, Necoclí, Turbo: reviewed, but status remains `search_pending`. No incorrect claim of closure or current authorization; investigate temporary/separate departures independently. Necoclí municipal documents indicate a construction goal, but completion after plan adoption is unconfirmed. Quibdó article on possible closure risk was not directly accessible; only the search index was seen.
- Earlier Bogotá Sur and Manizales map photographs again could not be retrieved with screenshot function; no status change.

## Final status of first nationwide search round

57 investigated candidate locations, no guarantee this includes all Colombian terminals: 5 `plan_found`, 46 `partial`, 4 `search_pending`, 2 `no_central_terminal`. 40 new source references (113–152); total 152 sources. Five map candidates are Bogotá Salitre, Medellín Norte, Garagoa, Cúcuta and Melgar. Bogotá Sur and Manizales map photographs are additional candidates; no readable map reviewed yet.

No layout verified as current. All `colombia_stop_id` empty and `layout_verified=0`; no geometry, walking time, platform number or accessibility added as verified. No requests sent or external PDFs copied.

Next phase: update national dispatch inventory, verify maps with operators and prepare stop links via colombia-stops; only then model stations and GTFS Pathways.
