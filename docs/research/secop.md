# SECOP research — 2 January 2027

## Method and outcomes

The national public datasets SECOP II - Procesos de Contratación (`p6dx-8zbt`) and SECOP I (`f789-7hwg`) were queried directly via the Socrata API. This is a metadata search, not a download of contract attachments.

| Search group | Records |
|---|---:|
| II general: terminal and drawing/design terms | 37 |
| II entity: terminal operators and design/drawing terms | 27 |
| II Garagoa: platform concession | 5 |
| II unique (deduplicated on id_del_proceso) | 61 |
| I general: terminal and drawing/design terms | 51 |
| I unique (deduplicated on numero_de_constancia) | 48 |
| Total unique process records | 109 |

A separate entity query on II using `entidad like '%TERMINAL%TRANSPORTE%' OR entidad like '%CENTRAL%TRANSPORTE%'` yielded 15 literal entity names and 5,385 process records in the search index. This is not an inventory of all Colombian terminals or contracts. Queries are limited to selected Spanish terms; metadata may be incomplete and may concern several phases of one contract. Status values are source values and do not mean work has been completed.

- [Snapshot](../../data/secop_process_snapshot.csv): all 109 unique process metadata records, only public process IDs, entity, reference, date, status and link; no data on natural persons.
- [Priority review](../../data/secop_priority_review.csv): 24 specifically assessed leads (including excluded new construction). Non-prioritized processes also include incorrect buildings, technical disciplines and new construction.
- [Script](../../scripts/fetch_secop_terminal_processes.py): reproduces the four queries and deduplicates results.

## Most promising files

| Terminal | Process | Why relevant |
|---|---|---|
| Apartadó | 18-12-8550712 / PS09-2018 | Explicit update of terminal architectural drawings; status Liquidado. |
| Villavicencio | 18-4-8724694 | Architectural renovation designs; status Celebrado, implementation unknown. |
| Bogotá | COT-31-2021, COT-34-2021, TT-83-2023 | Requests for quotations for digitizing paper drawings and purchasing plan storage cabinets; no evidence that a public map file was published. |
| Medellín Norte/Sur | 146-2023 | Contract for accessible signage for both terminals; no proof that map files are included. |
| Manizales | 19-12-8876487 | Planimetric update of urban planning permit, status Liquidado. |
| Ipiales, Pasto, Popayán | 18-4-8654560, 23-22-76323, 20-4-11381802 | Design studies of passenger facilities or commercial permit work; not automatically usable maps. |
| Garagoa | AMG-SA-007-2026 | Selection of concession procedure in November 2026; linkage of map attachment to specific process phase not directly established. S06 remains existing indexed finding. |

## Direct access

17 selected SECOP II process pages and 11 SECOP I pages were accessed directly: all 28 returned HTTP 403. One SECOP I page (Apartadó) was also tried in browser with same result. Exact process references were searched in the index; no new drawing found. Existing Garagoa drawing (S06) was indexed again but not directly assessed. This is not proof that attachments do not exist.

Separate new construction: including Barrancabermeja, Sogamoso, Socorro, Barranquilla Suroriente, Carepa, Palmira and Paz de Ariporo; no evidence of opening yet. Additional place names outside the inventory also appear, such as Chinácota, Ventaquemada, San Agustín, Andes, Capitanejo, Barbacoas and San José del Guaviare. These are research leads only and are not added as operating terminals or new stops.

## Conclusion

No new map directly identified. The eight previously found map candidates and 14 linked stops remain unchanged. The datasets do provide concrete file numbers for targeted searches or requests for a current public passenger map. No operators contacted; no technical infrastructure or non-public areas digitized. Further general SECOP searches have low priority while direct attachment access is unavailable.
