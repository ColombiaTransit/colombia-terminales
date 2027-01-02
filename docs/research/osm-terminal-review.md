# OSM terminal inventory review — 2 January 2027

This is a read-only audit of ColombiaTransit's private Overpass instance against the 60 candidates in `data/terminal_research.csv`. The server returned OSM base and area timestamp **2027-01-01T21:20:06Z**. The private endpoint is not committed; there was no public fallback.

Data © OpenStreetMap contributors, available under the [Open Database License (ODbL)](https://www.openstreetmap.org/copyright). OSM object IDs, names, source centres and tags are source observations, not verified ColombiaTransit stops or passenger pathways. No maps, coordinates, stop IDs or statuses in the main inventory were changed.

## Method

The initial nationwide area query returned 1,162 distinct OSM objects (549 nodes, 406 ways, 207 relations). This is not a terminal count: it includes local bus stations, routes, named roads, duplicates and other objects. The query was:

```overpass
[out:json][timeout:120];
area["ISO3166-1"="CO"]["admin_level"="2"]->.co;
(
 nwr["amenity"="bus_station"](area.co);
 nwr["public_transport"="station"]["bus"="yes"](area.co);
 nwr["building"="transportation"]["name"~"terminal|central de transporte|estaci[oó]n de autobuses",i](area.co);
 nwr["name"~"terminal (de |del )?(transporte|transportes|buses|autobuses|pasajeros)|terminal (terrestre|intermunicipal|interdepartamental)|terminal (del )?(norte|sur|salitre)",i](area.co);
);
out center;
```

Names and proximity to the existing Colombia-stops terminal records (or matching city records if necessary) were used to select site candidates; the existing stops can be wrong or unverified. Targeted searches around Cúcuta, Tierra Baja and Yarumal supplemented the nationwide query. The Cartagena Norte and Yarumal site objects were found through these follow-up queries. No candidate identity was automatically verified.

Eight detail requests, each covering seven selected terminal candidates, retrieved the anchor objects and nearby building, building:part, entrance, door, indoor, level, footway/pedestrian/steps/elevator/bus stop/platform/crossing, public transport platform/stop position, information and selected public facility tags within 80 metres of anchor geometry. Results use `out geom`; all eight requests succeeded at the same OSM base time. The 2,876 distinct returned detail objects include nearby unrelated features. For each selected closed way or assembled multipolygon, only features with all geometry vertices within the selected polygon(s) (1.5 m boundary tolerance) were counted as on-site. Site relations are not assumed to be polygons. This is a conservative vertex-based proximity test, not a proof of ownership, passenger access or network connectivity. Objects solely near point anchors are reported separately and are not classified as on-site. Explicit private/no/staff/customers access, emergency/service entrances and explicit prohibited foot access were excluded from non-building counts; absence of these tags does not prove public access.

## Coverage

| Observation | Candidates |
|---|---:|
| Polygon candidate | 51 |
| Point-only candidate | 5 |
| No central/main terminal candidate selected | 4 |
| Total reviewed | 60 |
| Buildings mapped within selected polygons | 39 |
| Entrance tags | 8 |
| Platform tags | 12 |
| Bus stop / stop position tags | 14 |
| Footway/pedestrian/steps/elevator/crossing tags | 11 |
| Steps or elevator tags | 2 |
| Explicit indoor tags | 1 |
| Level tags on features other than building anchors | 3 |
| Selected public facility tags | 12 |

These categories overlap. A polygon may be a building, site or land-use/depot footprint, not the complete station boundary. A tagged platform may be a bus stop, not an intercity departure bay. A zero is not proof of absence. Counts omit features outside selected geometry and do not establish current operation or accessibility.

Four candidates lacked a confident central/main terminal selection: Barrancabermeja, Sincelejo, Necoclí and Cúcuta. Separate carrier departure points or other bus stations were found; these must not be conflated into a central terminal. Cúcuta's main terminal did not confidently match a mapped station in the queries; nearby Copetran was excluded. Five point-only candidates are Maicao, Pamplona, Pasto, Quibdó and Riohacha; Pamplona's point is unnamed. The Terminal OZ identity in Planeta Rica and the unnamed Ocaña building require additional review.

## Most useful leads for GTFS Pathways

- **Bogotá Salitre:** [terminal polygon](https://www.openstreetmap.org/way/1324736700), five entrance nodes, three platform nodes explicitly named Módulo 1, Módulo 2 and Módulo 3; no complete internal walking network. The five-module official manual remains relevant.
- **Bogotá Norte:** [terminal polygon](https://www.openstreetmap.org/way/545980805), three explicit indoor corridor ways (1316511772, 1316511773, 1316511774). No level or complete routing graph established.
- **Bogotá Sur:** [terminal polygon](https://www.openstreetmap.org/way/1324739976), one entrance, four walking features including one steps way, one platform tagged with bus stop ref 614A09.
- **Bucaramanga:** [terminal polygon](https://www.openstreetmap.org/way/1319885176), four entrance nodes named Entrada 1–4 with wheelchair=yes, an elevator node, walking features and a building tagged building:levels=3. Site and building wheelchair tags differ (limited versus yes); do not infer accessible routes.
- **Medellín Norte:** [terminal polygon](https://www.openstreetmap.org/way/143598966), eight entrances, 27 walking features, one mapped platform way. A building has building:levels=4. This is the most extensive walking-feature coverage in the selected dataset, not a validated indoor graph.
- **Medellín Sur:** [terminal polygon](https://www.openstreetmap.org/way/31489835), two entrances and one walking feature.
- **Duitama:** [terminal polygon](https://www.openstreetmap.org/way/378942576), three entrance/exit tags.
- **Pereira:** [terminal multipolygon](https://www.openstreetmap.org/relation/6784973), one platform, three walking features and two level-tagged features (1 and 2).
- **Tunja:** [current terminal polygon](https://www.openstreetmap.org/way/391695686), nine walking features and one platform way.
- **Santa Marta:** [building](https://www.openstreetmap.org/way/633398896), platform and level=0 tags; site relation separately identifies the terminal.

## Location discrepancies for Colombia-stops

Distances below are approximate straight-line distances from the existing reference coordinate to the centre of the primary OSM object. They are **not** replacement stop coordinates.

| Terminal | Existing candidate stop | Approximate distance | Review |
|---|---|---:|---|
| Barranquilla/Soledad | CO001737 | 789 m | Existing stop is only about 31 m from Portal de Soledad; metropolitan coach terminal is separate. |
| Tunja | CO002297 | 1,651 m | Existing coordinate is about 54 m from the old terminal; Juana Velasco de Gallo is the current terminal candidate. |
| Pitalito | CO002387 | 1,388 m | Main terminal separate from smaller terminalitos. |
| Villagarzón | CO002400 | 1,845 m | Named terminal polygon is farther away; current operation requires confirmation. |
| Maicao | CO001837 | 899 m | Named Centrama station point; confirm against official sources. |
| Yarumal | CO001394 | 670 m | Named CITRAYAR site south of existing record, matching earlier municipal lead. |

Cartagena Norte now has a distinct [OSM terminal polygon](https://www.openstreetmap.org/way/1298648998) candidate, but no linked Colombia-stops record. Yopal's future terminal is also mapped separately ([way 1462006023](https://www.openstreetmap.org/way/1462006023)); OSM tagging does not prove opening.

## Data

[osm_terminal_review.csv](../../data/osm_terminal_review.csv) contains all 60 candidates, selected OSM IDs (n=node, w=way, r=relation), anchor geometry class, legacy candidate reference, approximate primary centre distance, on-site counts, separate near-point counts, selected evidence IDs (up to 20 per category), identity-review notes, wheelchair/building:levels tags where present and primary source URL/centre. Blank counts mean not applicable to that geometry class. The centres of source polygons are not GTFS stop positions. The CSV is a secondary review inventory, not another stop-ID database.

Next: validate the six location discrepancies and Cartagena Norte with Colombia-stops, then review Salitre, Medellín Norte, Bucaramanga, Bogotá Norte and Bogotá Sur in more detail against current operator maps before modelling any pathways. No layout is promoted to verified.
