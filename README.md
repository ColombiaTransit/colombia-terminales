# colombia-terminales

Research into the physical layout of Colombia's intermunicipal bus terminals: passenger facilities, platforms, levels and transfer opportunities.

The goal is reusable source information for ColombiaTransit and, after verification, GTFS stations and Pathways.

## Principles

- `colombia-stops` remains the central source for stop IDs and coordinates. Link terminals to existing `CO...` IDs; do not create a second independent stop ID database here.
- Distinguish existing terminals, historical layouts and unbuilt designs.
- Record source, date, page, confidence, usage rights and verification status.
- Do not publish document copies without appropriate permission or licensing. Initially retain only source references and original research notes in this public repository.
- Do not estimate platform numbers, coordinates, accessibility or internal walking times where evidence is missing.
- Prefer changes via pull requests.

## Research inventory

- [data/terminal_research.csv](data/terminal_research.csv): candidates and status per terminal.
- [docs/sources.md](docs/sources.md): source catalogue with page references and nationwide research sources.
- [Research batch 01](docs/research/priority-01.md): first ten priorities (eleven terminals), new map candidates and verification questions.
- [Research batch 02](docs/research/priority-02.md): next ten terminals, Cúcuta map source and the special situation in Sincelejo.
- [Research batch 03](docs/research/priority-03.md): next ten locations, distinction between existing and future terminals and Buenaventura currency check.
- [Research batch 04](docs/research/priority-04.md): Aguachica through Garzón; historical photographs, operational descriptions and current uncertainty in Arauca.
- [Research batch 05](docs/research/priority-05.md): final fifteen candidates; Melgar map source and four unresolved locations.

Status after batch 05: all 57 candidates underwent an initial public search, including follow-up research for Arauca and Quibdó. 5 concrete map sources, 46 terminals with partial information, 4 unresolved candidates and 2 candidates without a confirmed operating central terminal. The 2020 Melgar map was visually reviewed, but its small legend is insufficiently readable. Historical photographs of information maps for Bogotá Sur and Manizales were identified in an inspection report; the images themselves had not yet been visually reviewed. The Cúcuta map source dates from 2011; its PDF image had not yet been directly reviewed either. No layout was verified as current.

## Inventory update, 2 January 2027

Official dispatch data were retrieved live for 2025 and 2026. See [reconciliation and stop links](docs/research/dispatch-reconciliation.md). Both years report the same 51 terminal names; 2026 includes data through 7 April. Three additional candidates (Cartagena Norte, Planeta Rica and Yarumal) bring the inventory to **60**: 5 map sources, 49 partial, 4 search_pending, 2 no_central_terminal.

- [Dispatch snapshot](data/dispatch_terminal_snapshot.csv): results by year and original source name.
- [Dispatch reconciliation](data/dispatch_terminal_matches.csv): all 60 candidates; absence from the snapshot is not evidence of closure.
- [Stop links and review](data/stop_link_review.csv): comparison with the recorded version of colombia-stops.

The `research_id` column is only a research reference. 14 terminal IDs are linked to existing matching records marked verified in colombia-stops; the remaining 46 stay empty until verification. The municipality is a candidate location, not a verified coordinate.

Status:
- `plan_found`: a concrete drawing identified (possibly through a search index); legibility and current layout may remain unconfirmed.
- `partial`: descriptions or photographs available, but no confirmed floor plan.
- `search_pending`: further searching required; any source is not yet suitable.
- `no_central_terminal`: reliable sources report that the central terminal under investigation is not yet operating; investigate any separate departure points independently.

`source_confidence` assesses source type and linkage to the terminal, not the currency of the floor plan. `layout_verified=0` means that no validated layout is available yet.

## Map source verification, 2 January 2027

See [map review](docs/research/plan-review.md), [assessment per map](data/plan_review.csv) and [descriptive public zones](data/public_zone_candidates.csv). The Bogotá Sur and Manizales map photographs were visually confirmed, but insufficiently legible for digitization. Status before follow-up research: **60 candidates: 7 plan_found, 47 partial, 4 search_pending, 2 no_central_terminal**. Four map candidates were directly reviewed visually; three remain known only through index information. No layout verified; no GTFS export.

## Follow-up research on 47 terminals

All 47 `partial` candidates were searched again in one batch using two sets of two queries per terminal and additional targeted queries for 18 terminals. See [batch report](docs/research/remaining-47.md) and [results per terminal](data/remaining_47_review.csv). Cali now has three directly visually reviewed historical floor-level drawings. Updated status: **60 candidates, 8 plan_found, 46 partial, 4 search_pending, 2 no_central_terminal; 183 sources at that batch**. No changes to stop links or layout_verified.

## SECOP research, 2 January 2027

Four targeted queries were executed using official datasets: 61 unique SECOP II process records and 48 unique SECOP I process records. See [process metadata](data/secop_process_snapshot.csv), [priorities](data/secop_priority_review.csv) and [research report](docs/research/secop.md). The metadata provide concrete leads for requesting drawings, particularly Apartadó and Villavicencio; 28 directly accessed process pages returned HTTP 403 (17 II and 11 I). No new map confirmed. Nationwide status remains 8 plan_found, 46 partial, 4 search_pending, 2 no_central_terminal and 14 stop links; 200 source references, including process metadata.

## OSM terminal review, 2 January 2027

The private Overpass server was audited against all 60 terminal candidates. See [OSM terminal review](docs/research/osm-terminal-review.md) and [OSM candidate data](data/osm_terminal_review.csv). There are 51 polygon candidates, five point-only candidates and four without a confident main-terminal match. Several existing stop coordinates require review; no stop links, research statuses or layout verification flags were changed. OSM data © OpenStreetMap contributors, [ODbL](https://www.openstreetmap.org/copyright).

## Stop location evidence, 2 January 2027

[Stop location evidence](docs/research/stop-location-evidence.md) and [structured review](data/stop_location_evidence.csv) record five high-confidence location conflicts, one probable location conflict, six additional geometric review flags and three central-terminal identity reviews. The evidence differentiates source coordinates, OSM object centres and nearest mapped polygon boundaries; no Colombia-stops record was changed.

## Terminal authorization, 2 January 2027

A SuperTransporte report covering the period through 10 March 2025 lists 31 of the 60 candidates with an authorization status: 27 `Habilitada`, 4 `No Habilitada`. See [report](docs/research/terminal-authorization.md) and [data](data/terminal_authorization.csv). All rows were checked visually against the PDF. The list is neither complete nor current; no research statuses were changed.

## Ticket counters, 2 January 2027

[Counter locations](docs/research/counter-locations.md) and [data](data/counter_locations.csv) record 142 rows with carrier counters, offices, modules or levels for 22 terminals: 46 published by carriers, 95 from unverified secondary directories and 1 conflicting. No terminal operator has confirmed them. Source catalogue now runs through S216.

## Refreshing dispatch data

The initial search contained 57 candidates, including 49 terminals from Table 20 of a 2020 ministry report; as of 2 January there are 60. This is not a current list of authorized terminals.

Retrieve the unique reported terminal names from the public Socrata dataset for a selected period (end date exclusive):

```sh
python scripts/fetch_dispatch_terminals.py --start 2026-01-01 --end 2027-01-01 > dispatch-terminals-2026.csv
```

The query returns the source name, number of dataset rows and first and last reporting dates. Row counts are not trip or passenger counts. Output is a separate research file and does not overwrite the inventory. Check aliases and locations before linking candidates. The equivalent grouped API query ran successfully on 2 January 2027. See the snapshot and documentation for results and limited source coverage.

## Next steps

1. Repeat dispatch reconciliation when the source is updated and verify the current status of the nine unreported candidates, particularly Arauca, Necoclí, Quibdó and Turbo.
2. First request current public passenger floor plans or as-built drawings for the eight map candidates; then check linkage with colombia-stops.
3. Verify current passenger layout and usage rights.
4. Digitize only evidence-based data; record unknown values as unknown.
5. Validate the GTFS structure and test transfers before publishing data.

At this stage the repository contains no generatable GTFS feed and no original PDF files.
