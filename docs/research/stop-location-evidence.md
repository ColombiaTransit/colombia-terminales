# Terminal stop location conflicts — evidence register

Review date: 2 January 2027. Source: [colombia-stops/data/stops.csv](https://github.com/ColombiaTransit/colombia-stops/blob/main/data/stops.csv), blob SHA `378031f50ed40bb4419a9d193623a2ddf69ebdf8`. Rechecked against the current main branch on the review date; the source blob was unchanged. The private Overpass data, including the additional queries around the existing coordinates and candidate roads, reported OSM base timestamp `2027-01-01T21:20:06Z`. OpenStreetMap data © contributors, [ODbL](https://www.openstreetmap.org/copyright).

This register separates evidence of a wrong intermunicipal terminal location from a merely questionable coordinate or ambiguous terminal identity. No stop records, stop IDs, verified flags, GTFS files or terminal research statuses were changed. Do not copy the OSM polygon centre into GTFS as a stop coordinate: verify a public passenger entrance or boarding point first. A valid local stop need not be deleted merely because it was incorrectly identified as the central terminal.

## Priority findings

Five high-confidence wrong locations for the intended intermunicipal terminal and one probable wrong location. Distances are approximate straight-line distances, rounded to metres: the first value compares the existing coordinate with the primary OSM object centre; the second measures the shortest distance to the selected mapped polygon boundary (zero if inside). A point-only candidate has no polygon distance. The geometry is OSM evidence, not an independently surveyed property boundary.

| Stop ID | Location | Existing coordinate | OSM centre / nearest polygon (m) | Finding |
|---|---|---|---:|---|
| CO001737 | Barranquilla/Soledad | 10.9072938, -74.8011416 | 789 / 601 | Inside Transmetro Portal de Soledad, not the intermunicipal terminal |
| CO002297 | Tunja | 5.5286316, -73.3599117 | 1651 / 1520 | Near former terminal; current Juana Velasco de Gallo is elsewhere |
| CO001394 | Yarumal | 6.962249, -75.419120 | 670 / 638 | At a city-centre bus stop; CITRAYAR is south of the city centre |
| CO002387 | Pitalito | 1.8594221, -76.0441896 | 1388 / 1293 | Parent city coordinate, not the terminal on Carrera 4 |
| CO002400 | Villagarzón | 1.0302481, -76.6174992 | 1845 / 1771 | Parent city coordinate, not the terminal in El Porvenir |
| CO001837 | Maicao | 11.3809489, -72.237926 | 899 / — | Probable: parent city coordinate differs from named CENTRAMA point |

### CO001737 — Barranquilla/Soledad: wrong station identity if used for intermunicipal services

- The existing coordinate is **inside** [OSM way 404996039](https://www.openstreetmap.org/way/404996039), tagged Portal de Soledad, operator Transmetro. [Relation 2707188](https://www.openstreetmap.org/relation/2707188) identifies the urban stop area.
- The separate [intermunicipal terminal polygon 146028658](https://www.openstreetmap.org/way/146028658) and [stop area 2707189](https://www.openstreetmap.org/relation/2707189) identify the metropolitan road coach terminal. Its mapped centre is 10.9094643, -74.7942588, about 789 m from the record; the nearest polygon boundary is about 601 m away.
- The [metropolitan terminal operator](https://ttbaq.com.co/transparencia) publishes Carrera 14 No. 54-186. [Transmetro](https://transmetro.gov.co/) identifies its Portal de Soledad on Calle 65 #13-455. The district [road safety plan, p. 50](https://www.barranquilla.gov.co/wp-content/uploads/dlm_uploads/2019/03/plsv-barranquilla-actualizacion-2019-2021-compressed.pdf#page=50) describes the portal as near the separate intermunicipal terminal.
- Action: check the intended role of CO001737, distinguish the urban and intermunicipal sites, then verify the public boarding/entrance position. Do not move an urban stop to the coach terminal merely because its name is generic.

### CO002297 — Tunja: former terminal, despite verified=1

- The 2026-12-03 manual verification note is retained in the source snapshot. The coordinate is approximately 54 m from the centre of [way 203818925](https://www.openstreetmap.org/way/203818925), named Terminal Antiguo de Transportes de Tunja.
- [Way 391695686](https://www.openstreetmap.org/way/391695686) explicitly names the current Juana Velasco de Gallo terminal; mapped centre 5.5307859, -73.3451529. Its start_date tag indicates December 2019. The closest part of this mapped terminal is 1,520 m away.
- [Gobernación de Boyacá, 6 May 2019 (S12/S48)](https://www.boyaca.gov.co/se-firmo-acta-de-entrega-de-obras-de-nueva-terminal-de-tunja-2/) confirms completion of the new terminal. [The operator's 2025 report (S177)](https://terminaltunja.com/wp-content/uploads/2026/07/3.-INFORME-DE-GESTION-31-DIC-2025.pdf#page=1) confirms identity and activity. [Boyacá radio report (S49)](https://956fm.boyaca.gov.co/terminal-de-transporte-de-tunja-refuerza-su-operacion-para-la-temporada-de-fin-de-ano-habra-servicio-de-buses-y-taxis-las-24-horas/) documents current operation.
- Action: reopen verification of CO002297, preserve the old site as a separate entity only if required, and determine the current passenger entrance.

### CO001394 — Yarumal: city-centre stop, despite verified=1

- Existing note records manual verification on 2026-12-02 and explicitly refers to the city-centre location. The existing coordinate is 3 m from [node 4867676777](https://www.openstreetmap.org/node/4867676777), a highway=bus_stop named Terminal de Transporte. This is not a mapped main terminal site.
- [Way 1568338572](https://www.openstreetmap.org/way/1568338572) explicitly names Centro Integrado de Transportes de Yarumal CITRAYAR, mapped centre 6.9562538, -75.4185286; the nearest outline is around 638 m from the current stop. The polygon is tagged as a depot, not as a verified public passenger entrance.
- [Municipal 2019 report, PDF p. 10 (S162)](https://www.yarumal.gov.co/storage/transparencia/2019/2019-informe-rendicion-de-cuentas-1739817132.pdf#page=10) identifies the newly opened CITRAYAR south of the city. [Municipal notice](https://www.yarumal.gov.co/noticias/informacion-importante-para-nuestra-comunidad-yarumalena) requires intermunicipal passengers to depart/arrive at CITRAYAR. [Carrier Cootrayal (S163)](https://cootrayal.com/contactenos/) gives Avenida Semisiones Calle 15 #25-160, CITRAYAR.
- Action: reopen verification and separate the local city-centre stop from the current central terminal.

### CO002387 — Pitalito: placeholder city coordinate

- The existing legacy coordinate exactly matches parent city CO001084. It lies about 1,293 m outside the candidate terminal/depot polygons.
- [Bus station way 365208734](https://www.openstreetmap.org/way/365208734), mapped centre 1.8647544, -76.032893, and [depot way 360169957](https://www.openstreetmap.org/way/360169957) carry the terminal name. [Entrance road 980410276](https://www.openstreetmap.org/way/980410276), [exit road 990106771](https://www.openstreetmap.org/way/990106771) and nearby [Carrera 4 way 27089540](https://www.openstreetmap.org/way/27089540) corroborate the site's identity.
- [Operator contact page](https://tuterminalpitalito.com/contacto-n/) gives Carrera 4 No. 31-15. [Municipal land-use plan, PDF p. 317](https://concejopitalito.gov.co/contenido/wp-content/uploads/2021/12/acuerdo-023-2021.pdf#page=317) places the intermunicipal terminal at Calle 31/Carrera 4. These are independent of OSM.
- Action: replace the legacy placeholder only after selecting the correct public passenger access/boarding location.

### CO002400 — Villagarzón: placeholder city coordinate

- Existing legacy coordinate exactly matches parent CO001140. The named [terminal way 723295699](https://www.openstreetmap.org/way/723295699), mapped centre 1.0140909, -76.6137159, is about 1,845 m south/southeast of the city reference, with a nearest boundary distance of 1,771 m.
- [SuperTransporte resolution 1769 of 2023, PDF p. 12 (S141)](https://www.supertransporte.gov.co/documentos/2023/Agosto/Notificaciones_09_RNA/1769de2023.pdf#page=12) identifies the entity's address at Predio La Gaitana, Vereda El Porvenir. [ANI infrastructure documentation, PDF p. 31](https://www.ani.gov.co/documents/20117/142601/publicacion_ok_predio_smn-7-084a.pdf#page=31) uses the terminal as a reference point at km 2 toward Puerto Asís in Vereda El Porvenir. Nearby [OSM road 828241097](https://www.openstreetmap.org/way/828241097) is named Vía Villagarzon - Puerto Caicedo. The separate local cooperative departure from the market square (S142) must not be conflated with the terminal.
- Action: confirm current terminal operations and passenger access before correcting the stop. The location conflict does not establish that the station is currently operating.

### CO001837 — Maicao: probable wrong location, evidence still incomplete

- Existing legacy coordinate exactly matches parent city CO001081. The named [CENTRAMA station node 10774275352](https://www.openstreetmap.org/node/10774275352), 11.3818682, -72.2297363, is 899 m away.
- [Municipal development plan, PDF p. 143 (S84)](https://fundacionexe.org.co/wp-content/uploads/2024/12/60379_plan-de-desarrollo-maicao-es-tiempo-de-avanzar-20242027.pdf#page=143) establishes an existing terminal. [Local report](https://www.laguajiranoticias.com/policia-de-maicao-refuerza-la-seguridad-turistica-con-la-campana-turismo-seguro-turismo-responsable/) identifies CENTRAMA at Calle 16 #1C-55, Santo Domingo, consistent with the named OSM point near Carrera 1C. No site polygon or authoritative entrance coordinate was confirmed.
- Action: request/verify the operator's current address and actual boarding point. This is a probable location error, not a fully confirmed correction.

## Other geometric review flags (not proven errors)

Additional polygon offsets greater than 80 m are recorded conservatively as review flags, not automatic corrections. Such distances may reflect an incomplete outline, a legitimate separate entrance/stop or incorrect mapping.

| ID | Terminal | Centre / boundary (m) | Why review |
|---|---|---:|---|
| CO001406 | Aguachica | 214 / 180 | Legacy equals parent city; building outline only, S89 |
| CO001552 | Arauca | 133 / 103 | Current operations uncertain, S97/S149/S150 |
| CO001764 | Garagoa | 351 / 317 | Candidate tagged industrial depot; link to passenger terminal not established, S06/S166 |
| CO001811 | Socorro | 302 / 270 | Legacy equals parent city; named carrier platform near old location; distinguish relocation study, S134–136/S197 |
| CO001841 | Tuluá | 278 / 166 | New terminal opened 2019; exact entrance still unverified, S137/S138 |
| CO001793 | Valledupar | 251 / 180 | Legacy equals parent city; passenger entrance unconfirmed, S50 |

## Central-terminal identity conflicts (not coordinate corrections)

- **CO001582 Barrancabermeja:** legacy generic terminal equals the parent city coordinate; nearby [Coopetran](https://www.openstreetmap.org/node/1097117835), [Cotaxi](https://www.openstreetmap.org/node/1633450207) and [Cootransmagdalena](https://www.openstreetmap.org/node/1097117557) are separate departure points. The [municipality's December 2026 publication (S78)](https://www.barrancabermeja.gov.co/publicaciones/4394/alcaldia-adquirio-el-predio-en-el-que-se-construira-el-terminal-de-transportes-de-barrancabermeja/) confirms land acquisition and a future terminal project. Do not assign a central coordinate; distinguish individual carriers.
- **CO002399 Sincelejo:** legacy generic terminal equals the parent city coordinate and is about 1 m from [Rápido Ochoa node 1488859412](https://www.openstreetmap.org/node/1488859412). Municipal sources S53/S54 and subsequent financing report S58 establish separate departure points and an unfinished central-terminal project. The separate generic **CO002415** also needs identity review; do not merge records automatically.
- **CO001439 Necoclí (verified=1):** source note confirms carrier locations (Cootransuroccidente/Gómez Hernández), not necessarily a central terminal. The municipal development plan S144 still sets construction and operation of a modern terminal as a goal. Nearby OSM nodes 9855745217 (Bus a Montería), 4826361723 (Terminal a Cartagena) and 5969186386 (Bus para Medellin) support differentiated departures. Retain the verified carrier-specific point if its identity is established. Review the generic name/central-terminal role, not necessarily its coordinate.

## Data and next action

[stop_location_evidence.csv](../../data/stop_location_evidence.csv) records 15 primary stop IDs, source coordinates, verified flags, candidate OSM links and centres, measured distances, evidence and recommended actions. Six additional geometric flags and three central-terminal identity reviews are intentionally separated from the six priority location records. CO002415 is a related identity-review record, not another confirmed wrong location. Cúcuta had no confident OSM match; absence of a match is not evidence that the stop is wrong.

The current task is to verify and repair these records in **colombia-stops** (the authoritative stop registry), retaining IDs where appropriate and documenting any separate carrier/urban locations. This evidence register does not make coordinate or status changes.
