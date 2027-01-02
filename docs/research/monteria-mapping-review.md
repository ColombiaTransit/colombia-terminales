# Montería – geographic mapping review

Reviewed 2027-01-02; follow-up to [Montería passenger-area research](monteria.md).

![North-up mapping review, showing existing OSM objects and unverified survey candidates](monteria-mapping-review.svg)

The diagram is a **survey aid**, not a floor plan, a navigation map or an OSM import. The corresponding [GeoJSON](../../data/monteria_mapping_review.geojson) contains 23 features: 11 existing OSM objects, three existing stop records and nine geographic survey candidates. All features have `export_ready=false`. The unverified survey locations are intentionally separate from the existing 17 functional candidate records; do not merge them automatically.

## Evidence and permitted imagery

- Private Overpass reference geometry, OSM base timestamp 2027-01-01T21:20:06Z. Includes w163848239 (site), w548264779 (L-shaped main building), six adjacent mapped buildings and three external footways. OSM data © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright).
- [Esri World Imagery](https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer), viewed 2027-01-02, XYZ zoom 19, tile columns 151652–151656, rows 249350–249355 (Web Mercator). This imagery is [permitted for OSM tracing and validation](https://wiki.openstreetmap.org/wiki/Esri_World_Imagery). Capture date and absolute horizontal accuracy were not established. Roof edges and mapped outlines differ by several metres in places; no GPS alignment adjustment was applied. Do not treat the traced survey hints as sub-metre observations. The raster imagery is not included in this repository.
- [Official infrastructure gallery](https://www.terminaldemonteria.com/nosotros), notably the [aerial image](https://www.terminaldemonteria.com/images/infraestructura/vista_aerea/aire_006.jpg), [taxi bay](https://www.terminaldemonteria.com/images/infraestructura/bahia_taxis/bt_001.jpg), [boarding](https://www.terminaldemonteria.com/images/infraestructura/plataforma_abordaje/abordaje_001.jpg), [arrival](https://www.terminaldemonteria.com/images/infraestructura/plataforma_descenso/descenso_004.jpg) and [arrival walkway](https://www.terminaldemonteria.com/images/infraestructura/plataforma_descenso/descenso_011.jpg). These undated photos identify functions; no permission to trace their geometry is assumed. The operator photo and Esri view both show the same distinctive connected south and west building wings and parallel northern roofs.
- [Operating manual v4, pp. 69–73](https://www.terminaldemonteria.com/files/TTM-MAN-OP-001%20%20MANUAL%20OPERATIVO%20V4.pdf#page=69), dated 2024-08-30.
- **New evidence:** [older operating manual v2, printed p. 63](https://www.terminaldemonteria.com/files/MANUAL-OPERATIVO-TERMINAL-DE-TRANSPORTE-DE-MONTERIA-V2.pdf#page=63) explicitly describes an external urban boarding stop at the public pedestrian access on Calle 41. The newer v4, p. 72 confirms a designated urban bus area but no longer specifies the external stop location. The older statement therefore corroborates a historical location; it does not establish present operation, stop direction or an exclusive connection with P029.
- Registry coordinates: [urban GTFS v2026.12.22-1](https://github.com/ColombiaTransit/gtfs-monteria/releases/tag/v2026.12.22-1), P029 and P228; CO002236 from Colombia-stops (legacy, unverified). No stop records changed.

## Geographic findings

| Map key | Feature | Observation and uncertainty |
| --- | --- | --- |
| 1 | Roadside shelter near P029 | A small roadside roof is visible approximately 6 m from P029 at 8.748082, -75.867913. The older manual identifies a city-bus stop by the Calle 41 pedestrian access. Roof existence is strongly supported; its current use and actual boarding point need checking. |
| 2 | West frontage | Localize the public pedestrian access near P029. The marked line is a search stretch, not a walkable path. The exact public door remains unresolved. |
| 3 | Taxi rank search stretch | Several yellow vehicles appear in a queue on the west/southwest frontage. The official photo and manual confirm a taxi facility. The line only delimits a stretch to survey; exact rank extent and passenger loading location are unknown. |
| 4 | Southeast frontage crossing | Stripes consistent with a marked crossing are visible on the frontage. Verify the marking and connected public footways in the field. |
| 5 | South wing, courtyard side | Marked vehicle bays adjacent to the building and buses are visible. Likely boarding-area stretch, not an individual platform or legal walking line. |
| 6 | West wing, courtyard side | Coaches and marked bays are visible along the courtyard-facing wall. Likely boarding-area stretch; numbering and access unverified. |
| 7 | North roof, w552281212 | One plausible location for the official arrival canopy photos; function unconfirmed. |
| 8 | Middle roof, w552281216 | A second plausible arrival-canopy location. Do not identify both as arrivals just because both are covered. |
| 9 | Roof w552281220 | Visible covered structure with adjacent buses. The exact passenger or operational role remains unclassified. |

P228 lies near existing mapped footways w1026477195, w1026477196 and w1026477197; w1026477195 has `bridge=yes`. Do not assume those ways constitute a continuous, accessible link to the terminal. The P029 and CO002236 coordinates remain separate; the latter is inside the main building and not a surveyed boarding point.

No precise indoor doors, corridors, stairs, boarding bay identifiers, transfer distances or GTFS pathways can be validated from the imagery. The two canopy candidates are alternatives, not confirmed platforms. The research status remains partial.

## Survey and OSM hand-off

Open [the site in iD](https://www.openstreetmap.org/edit?editor=id&way=163848239) or JOSM with Esri World Imagery as background. Compare alignment against independent permitted imagery, local GPS traces and original on-site observations. Verify shelter, pedestrian crossing, actual entrance, taxi loading area and platform signs first. After confirming the public features, consider standard tags `highway=bus_stop`, `public_transport=platform`, `shelter=yes`, `amenity=taxi`, `highway=crossing` on the relevant surveyed features. Use `entrance=main` only at the actual door; use level tags only when verified. The shaded/marked stretches themselves are **not** geometries to upload.

For the next phase, obtain a public passenger orientation map or original georeferenced field observations and permission where needed. Confirm departure/arrival assignments; link public walkways to P029 and P228, including any accessible alternatives, before defining GTFS pathways. No edit to OSM, GTFS, or the authoritative stop registry has been performed.
