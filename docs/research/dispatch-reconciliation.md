# Nationwide dispatch reconciliation and first stop links

Reference date 2027-01-02.

## Live Socrata query

Source S153: https://www.datos.gov.co/resource/eh75-8ah6.json . Per calendar year the query used `$select=terminal,count(*) as record_count,min(fecha_despacho) as first_report,max(fecha_despacho) as last_report`, `$group=terminal`, ordering by terminal and limit 1000. Filter: terminal is not null and date is between January 1 inclusive and January 1 of the following year exclusive. Equivalent to scripts/fetch_dispatch_terminals.py.

| Period | Unique source names | Dataset rows | Last reported date |
|---|---:|---:|---|
| 2025 | 51 | 11,667,035 | 2025-12-31 |
| 2026 | 51 | 3,129,458 | 2026-04-07 |

The name sets are identical; 2026 coverage is incomplete and varies by terminal. These are dataset rows, not trips or passengers. The unbounded query returned 49,202,812 records, minimum 2019-08-04 and maximum 6202-04-13; a separate query for dates from 2027 confirmed three records with years between 2202 and 6202. These fall outside the snapshot without altering the source. Both annual queries returned HTTP 200. The snapshot retains reported calendar dates (time component 00:00:00) and counts.

## Inventory reconciliation

48 of the original 57 candidates correspond to 48 dispatch names. The difference consists of three additional candidates: Cartagena Norte, Planeta Rica, Yarumal. All 51 dispatch names are now included in the inventory. Alias T.T. DE BARRANQUILLA is linked to geographical candidate Barranquilla/Soledad at terminal label level; physical stop matching remains open.

The nine previously inventoried names without a match in either year: arauca, barrancabermeja, garagoa, necocli, quibdo, riohacha, sincelejo, turbo, yopal. Absence is not evidence of closure, lack of authorization or missing terminal. Garagoa has a separate construction drawing; Riohacha and Yopal are documented separately. Sources do not cover all departure points.

### Three new candidates

- Cartagena Norte (S154–S156): separate satellite terminal in Tierra Baja/Serena del Mar. Descriptions mention 18 ticket offices and passenger facilities; operator history reports opening in December 2020, press reports opening in November 2022. No floor plan; both operational years confirmed in S153.
- Planeta Rica (S157): Rápido Ochoa mentions Terminal OZ in Barrio San Martín, ticket office 3. No current floor plan found; precise position of legacy stop still needs checking.
- Yarumal (S158–S163): CITRAYAR in operation since 2019 according to operator, which reports authorization in 2021. Municipal completion report mentions detailed designs CONVIN-008-2017; operator publishes ticket office directory and urban bus connection. No floor plan found. Existing verified stop record CO001394 mentions city centre, while municipality locates building south of city; do not link until CITRAYAR address is checked.

## Colombia-stops

Source: [data/stops.csv](https://github.com/ColombiaTransit/colombia-stops/blob/main/data/stops.csv), blob SHA `378031f50ed40bb4419a9d193623a2ddf69ebdf8`, retrieved 2027-01-02. 2905 stop records; only kind=terminal, matching municipality and department as initial selection. Accents and case normalized; Soledad, Bogotá, Buga and Medellín handled explicitly. No coordinates copied.

- ambiguous: 2
- unverified: 30
- operation_uncertain: 6
- linked: 14
- location_review: 6
- missing: 1
- location_conflict: 1

The 14 distinct existing linked IDs are in terminal_research.csv; only matching terminal records with verified=1 without known operational or location conflicts. This establishes identity, not a confirmed current indoor layout. All other candidate IDs remain exclusively in the review list; do not use for automatic GTFS export. Cartagena Norte lacks a separate terminal record; do not reuse central terminal. Arauca, Quibdó, Necoclí and Turbo remain uncertain. No changes made to colombia-stops itself.

Total 60 candidates: 5 plan_found, 49 partial, 4 search_pending, 2 no_central_terminal; none with layout_verified=1.

Next phase: review locations and source maps (Bogotá Salitre, Medellín Norte, Garagoa, Cúcuta and Melgar); only then start evidence-based pathways.
