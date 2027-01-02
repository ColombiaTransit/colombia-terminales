# Research batch 03 — ten terminals

Reference date 2027-01-01. See [source catalogue](../sources.md) for direct documents. All results are public source references, not validated GTFS Pathways.

| Priority | Terminal | Sources | Result | Still needed |
|---|---|---|---|---|
| 21 | Yopal | S59–S62, S87 | Existing passenger site with historical operational zones. Autoboy 2024 annual report contains concrete site drawings for future terminal. New construction not operating at end of 2026. | Current site map; verify opening and as-built drawings later |
| 22 | Riohacha | S63–S65 | Historical description of existing terminal; both TransPadilla urban routes start and end at terminal according to municipality (May 2026). | Current map, precise connection to urban bus stops; do not use Puelo Ka'i design |
| 23 | Duitama | S66–S68 | In use since 2015; inspection photographs of ticket offices, public corridors and boarding/alighting, aerial image. | Floor map of existing terminal; distinguish old site |
| 24 | Sogamoso | S69–S70 | Two floors according to 2025 report; passenger, sales and boarding/alighting areas. New construction under study. | Current map and new construction status |
| 25 | Florencia | S71–S72 | Operator describes building, waiting rooms, ticket offices and operational zones; historical photos. Operating manual link found but document unavailable. | Request manual and passenger floor plan |
| 26 | Quibdó | S73–S75 | Operator lists terminal; regulator mentions terminal during 2018 checks; geographical candidate in OSM. No usable indoor layout found. | Check current location and operating status; request public passenger map |
| 27 | Buenaventura | S76–S77 | Historical photographs; August 2026 earthquake caused extensive damage, parts unusable, restricted operations continued. | Confirm new situation with operator before modelling pathways |
| 28 | Barrancabermeja | S78–S80 | Land acquired for future central terminal in December 2026; construction expected in 2027. Separate carrier offices. | Separate departure points per carrier; monitor construction and opening |
| 29 | Ipiales | S81–S83, S88 | 2017 photos show historical entrance labels 2, 3 and 4; active terminal in 2026. | Current map, numbers and verified entrance positions |
| 30 | Maicao | S84–S86 | 2024 development plan confirms existing terminal; historical photos of public passenger facilities. TERTRAMA is a replacement proposal. | Current existing terminal floor plan |

## Yopal: design available, no current passenger floor plan yet

S59, PDF page 3, shows site drawings with building outline, traffic and parking areas for the new terminal project. Indexed image description was readable, but the PDF image itself was not directly reviewed. S60 and S62 distinguish existing operations from definitive new construction, which was unfinished at end of 2026. S87 and S61 are leads for the existing facility. Do not derive new coordinates or pathway geometry from the design drawing.

## Riohacha: intermodal connection

Official announcement S63 confirms the two urban TransPadilla routes begin and end at the intermunicipal bus terminal. This proves a transfer relationship at station level, not a specific stop geometry or accessible walking route. Stop IDs and physical transfer relationship must be checked against colombia-stops and existing Riohacha GTFS. The 2015 study (S64) includes existing conditions and relocation design: do not use new designs as current maps.

## Buenaventura: heightened currency checks

The municipal statement of 21 August 2026 (S77) confirms that the terminal was partly unusable after the 10 August earthquake and operations continued under restrictions. The 2017 inspection photos (S76) are therefore historical context only. Current passenger circulation, platforms and building status are unconfirmed. Do not derive pathways from pre-earthquake data. Distinguish the passenger terminal from port, container or maritime terminals.

## Barrancabermeja: central terminal not yet in use

The municipality reported in December 2026 that it acquired land and completed designs; construction is expected to start in 2027 (S78). Earlier research explicitly reports the absence of a central land terminal (S79). Status becomes `no_central_terminal`, as with Sincelejo. This does not exclude existing individual departure points. S80 mentions a separate carrier office, but exact departure point must first be confirmed. Yuma river terminal is not automatically part of the same land terminal. Investigate separate departure points via colombia-stops.

## Exclusions

- Yopal S59: future project, not existing terminal.
- Riohacha S64: Puelo Ka'i relocation design (2015) is separate from existing conditions.
- Duitama: old city-centre terminal is not the new site used since 2015.
- Sogamoso S69: planned new terminal/logistics centre; no proof of implementation.
- Ipiales S83: academic intermodal new construction study; not an existing terminal plan.
- Maicao S86: academic TERTRAMA study from 2020; not current construction drawing of existing terminal.
- Barrancabermeja S78: construction project in preparation, not existing terminal.

## National inspection 2017

Searched again through full text index. Terms mapa, plano, croquis, directorio and planta yield no new information map beyond previously reported photos 50 (Bogotá Sur, p. 42) and 93 (Manizales, p. 56). Relevant photos in this batch: Duitama p. 50, Sogamoso p. 52, Florencia p. 58, Maicao p. 74, Ipiales p. 90, Buenaventura p. 114. PDF screenshot function again returned an error; no full visual review or claim that all photos were assessed. A search result without a map does not prove that mapping material does not exist.

## Result and data checks

Four concrete historical map sources; 27 with partial information; 24 still to investigate (including Quibdó with limited result); two without an operating central land terminal according to available sources. Total 57 rows. All ten batch locations updated, eight from search_pending to partial, one to no_central_terminal. No new map of existing terminal confirmed. No geometry, stops, walking times or accessibility claims added. No requests sent; no external PDFs copied.
