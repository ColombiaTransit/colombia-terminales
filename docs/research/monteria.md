# Montería – passenger-area research

Research date: 2027-01-02. Terminal inventory ID: `monteria`; legacy stop: `CO002236`.
Status: **partial**. No surveyed floor plan, verified indoor coordinates or fixed bay assignments have been obtained. This is a passenger-facing research register, not an OSM import or a GTFS Pathways dataset.

## Primary sources

* [Official infrastructure gallery](https://www.terminaldemonteria.com/nosotros), undated photos, accessed 2027-01-02.
* [Official operating manual, TTM-MAN-OP-001 v4](https://www.terminaldemonteria.com/files/TTM-MAN-OP-001%20%20MANUAL%20OPERATIVO%20V4.pdf), dated 2024-08-30 (95 pages, existing source S29).
* [Official passenger services](https://www.terminaldemonteria.com/servicios), accessed 2027-01-02.
* [Supertransporte infrastructure diagnosis (2017), p. 68](https://www.supertransporte.gov.co/documentos/2017/Noviembre/Planeacion_22/2/DIAGNOSTICO_INFRAESTRUCTRA_TERMINALES_2017.pdf#page=68), historical photos 129 and 132: counters and boarding area. Not proof of present-day layout.
* [Airport ground transport information](https://www.aeropuertomonteria.co/como-llegar), accessed 2027-01-02.
* [ColombiaTransit Montería urban GTFS release v2026.12.22-1](https://github.com/ColombiaTransit/gtfs-monteria/releases/tag/v2026.12.22-1), published 2026-12-22.

The operator lists Calle 41 No. 20-11, Barrio El Mora, and round-the-clock operation. Public reception email: recepcion@terminalmonteria.com.

## Observable passenger facilities

The [aerial photograph](https://www.terminaldemonteria.com/images/infraestructura/vista_aerea/aire_006.jpg) shows connected building wings along a large bus courtyard, with separate roofed structures. Its date, scale and orientation are not established. The gallery distinguishes waiting rooms, corridors, departure platforms, arrival platforms, taxi bay and information point.

Selected operator photographs reviewed:

| Feature | Evidence | Limitation |
| --- | --- | --- |
| Waiting area | [Waiting room](https://www.terminaldemonteria.com/images/infraestructura/sala_espera/espera_001.jpg) | Seating near counters; extent unverified |
| Ticketing corridor / ATU | [Corridor](https://www.terminaldemonteria.com/images/infraestructura/pasillo/pasillo_001.jpg) | Counter 13B and adjacent staircase visible; no georeferencing |
| Boarding platforms | [Boarding photo](https://www.terminaldemonteria.com/images/infraestructura/plataforma_abordaje/abordaje_001.jpg), [alternate view](https://www.terminaldemonteria.com/images/infraestructura/plataforma_abordaje/abordaje_006.jpg) | Roofed boarding walkways, multiple bays and tactile strips; photo numbers are not bay identifiers |
| Arrival platform | [Arrival area](https://www.terminaldemonteria.com/images/infraestructura/plataforma_descenso/descenso_002.jpg) | Covered walkway and tactile strip; exact exit connection unknown |
| Taxi bay | [Taxi area](https://www.terminaldemonteria.com/images/infraestructura/bahia_taxis/bt_001.jpg) | Taxi frontage and pedestrian crossing; no verified coordinates |
| Information point | [Information kiosk](https://www.terminaldemonteria.com/images/infraestructura/punto_informacion/pi_001.jpg) | Opposite food-court seating; exact position unknown |

Manual page references (printed page numbers):

* pp. 15–17: distinct departure, arrival, parcel and reserve platform functions; passenger boarding access requires a ticket; waiting areas are near boarding. Reserve platforms may be used for boarding during peak demand. Parcel facilities are excluded from passenger pathway candidates.
* p. 19: transport-company ticket sales counters are on the first storey (Spanish *primer piso*).
* pp. 27–29: departure and arrival areas are for passengers, not accompanying persons; arrival platforms are shared; boarding assignments depend on operator services/destinations and departure frequency and may change.
* p. 69: information desk at the main public entrance, facing the food court; passenger assistance (ATU) at counter 13B on the first storey. The services page additionally places ATU beside the stairs to the second storey.
* pp. 70–73: tactile tiles, pedestrian ramps and curb cuts, assistance and wheelchairs, designated taxi and urban bus areas, accessible drop-off and sanitary facilities. These do not prove a continuous step-free route.
* p. 82: the manual refers to posted evacuation diagrams; the reviewed PDF does not contain a usable passenger floor plan.

A provisional functional sequence (not surveyed adjacency or a routing graph) is public entrance / information, ticket counters / waiting, then ticketed boarding; arriving passengers use the arrival platform and public exits, with taxi or city-bus connections to be located. The [candidate register](../../data/monteria_public_zone_candidates.csv) records functional areas and evidence but deliberately has no coordinates or export-ready features.

## Existing OSM and urban GTFS

Private Overpass snapshot timestamp: 2027-01-01T21:20:06Z. The selected OSM facility comprises [site w163848239](https://www.openstreetmap.org/way/163848239) and [main building w548264779](https://www.openstreetmap.org/way/548264779). The inventory uses reference centre 8.7485517, -75.8671781. The seven mapped buildings are w548264779, w552281212, w552281214, w552281216, w552281218, w552281220 and w552281222; w552281222 has two tagged levels. This is not a verified floor inventory.

A 350 m vicinity query in that snapshot found no explicitly tagged passenger entrance, taxi rank or bus stop in the returned features. Three mapped external footways (w1026477195, w1026477196, w1026477197) are present near Avenida Calle 41. This does not imply absence of actual facilities.

The legacy intercity stop CO002236 (8.7483364, -75.8676178) is marked unverified and lies inside the mapped site and main building. It is not a surveyed boarding bay. Inspection of stops.txt, stop_times.txt, trips.txt and routes.txt in the above urban GTFS release found only the following stops within 350 m of the reference centre:

| Urban GTFS stop | Name / location | Latitude | Longitude | Route in release | Approx. distance from reference centre |
| --- | --- | ---: | ---: | --- | ---: |
| P029 | PEP Terminal / Terminal de Transportes | 8.748114079831495 | -75.86795126561644 | KM15 (Kilómetro 15 - Centro) | 98 m |
| P228 | PSIK03 / Avenida Calle 41 con Calle 29 | 8.747436581410703 | -75.86801463157279 | KM15 (Kilómetro 15 - Centro) | 154 m |

P029 is approximately 8 m outside the mapped site polygon and 44 m from CO002236; P228 is approximately 33 m outside the site. Distances are geometric comparisons, not walking distances. Keep the urban stop and intercity station distinct. Confirm actual stopping positions and pedestrian continuity before adding transfer pathways.

Manual p. 72 describes an urban bus area and service linking the terminal, centre and airport; the airport website identifies a Metrosinú terminal–airport connection. No dedicated airport route appears in the inspected 14-route urban GTFS release. Treat this as a coverage investigation, not a confirmed current timetable or a justification for adding a route without further evidence.

## Next steps

1. Request an up-to-date **public passenger orientation map**, boarding bay numbering and reuse permission from the operator. Alternatively use on-site survey and original photos.
2. Survey the main entrance, information/ATU, ticketing corridor, waiting areas, passenger access to departure and arrival platforms, taxi bay and urban stop; record levels, public access, signage, exact position and accessibility.
3. Verify current bay numbering and whether individual bays are permanent, shared or conditionally used. Do not assign operators to bays from undated photos.
4. Link mapped public pedestrian paths to the urban stop; verify the airport connection separately.
5. Contribute verified OSM features from permitted sources (OSM-compatible imagery or original field observations), then construct and validate GTFS station/boarding-area/pathway records. No invented geometry, no current-photo reuse permission assumed, and no OSM editing performed.

All third-party photos and document text remain at their original sources; no copies are redistributed. Links and independently written observations are research evidence, not permission to trace copyrighted material into OSM.

## Geographic follow-up

See the [geographic mapping review](monteria-mapping-review.md), [north-up survey map](monteria-mapping-review.svg) and [GeoJSON review layer](../../data/monteria_mapping_review.geojson) for site-specific survey candidates. These are not verified edits or pathways.
