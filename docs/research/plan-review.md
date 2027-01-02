# Map source review — 2 January 2027

Seven terminal candidates investigated again: five existing map findings and two photographs of passenger maps. Original PDFs from Salitre, SuperTransporte and Melgar were visually checked. No original images were included in the repository. For Medellín, Garagoa and Cúcuta the original image was not directly accessible; only index information was confirmed, not geometry.

## Results

| Terminal | Assessment | Follow-up |
|---|---|---|
| Bogotá Salitre | S01 and S02 visually checked; S164 confirms five public modules in a more recent official manual. | Obtain current public passenger map; do not use historical maps as current walking routes. |
| Bogotá Sur | S18 photo 50 shows two map diagrams. Legend too small. S164 mentions three levels, so the photo is insufficiently complete. | Map now marked found; verify current map, accessibility and stop linkage. |
| Medellín Norte | S03 indexed but PDF returned 403. S165 mentions first and fourth levels; other levels not independently established. | Request current operator map with levels. |
| Manizales | S19 photo 93 shows a passenger map, but legend insufficiently readable. | Map now marked found; request clear current map. |
| Garagoa | S06 index shows first floor; PDF not directly accessible. S166 describes two levels of existing terminal. | Verify both current floor maps and use. |
| Cúcuta | S34 PDF returned HTML rather than PDF; index remains historical lead. S167 concerns procurement for existing terminal, not proof of completion. | Identify current map and renovation/new construction status. |
| Melgar | S122 p. 50 contains recognizable first-floor commercial map; legend insufficiently readable. S168 confirms activity in 2025. | Obtain original brochure or new floor plan. |

## Research data

- [plan_review.csv](../../data/plan_review.csv): assessment, source years, access, legibility, stop linkage and follow-up action.
- [public_zone_candidates.csv](../../data/public_zone_candidates.csv): descriptive public functions only, from official sources. Labels are not GTFS stop_id or level_index values. No data about exact locations, connections, accessibility or walking times.
- Four candidates are not yet among proven stop links; three are linked. The existing 14 nationwide linked stops remain unchanged.

## Verification for Pathways

Request a current passenger-facing map from the operator showing publicly accessible floors, entrances, waiting spaces, platforms and accessible walking connections; also request permission for derived open data. Independently check currency, identity and completeness. Do not use historical emergency routes as ordinary walking routes or non-public areas in a passenger feed. Only then may stop/level/pathway candidates be converted to GTFS; no export without verified coordinates, numbers or connections.

The next step is to find or obtain more current and legible passenger maps. No operator has yet been contacted.
