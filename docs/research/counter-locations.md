# Ticket counters and carrier levels

Review date: 2027-01-02. Data: [`data/counter_locations.csv`](../../data/counter_locations.csv), one row per carrier and counter or level.

## Result

142 rows for 22 terminals:

| Evidence status | Rows | Meaning |
|---|---:|---|
| `carrier_published` | 46 | Stated by a carrier on its own website, accessed on 2027-01-02 |
| `secondary_unverified` | 95 | Commercial directory only |
| `conflicting` | 1 | Directory contradicted by the carrier |

No terminal operator has confirmed any row. Carrier pages are mostly undated and may be outdated, so none of the rows should be published as current wayfinding information.

## Verification of the first batch

- The BuscoBus pages for Montería, Santa Marta and Pereira (S202–S204) were read a second time. All recorded counters and levels match the source text.
- **Confirmed by a carrier site:** Berlinas del Fonce in Santa Marta (106); Expreso Brasilia (218, floor 2), Flota Magdalena (floor 2), Velotax (floor 1) and Colectivos del Café (floor 1) in Pereira; Velotax in Armenia (25); Flota La Macarena in Villavicencio (102/104, search index only).
- **Conflict:** the directory gives counter 5 for Rápido Ochoa in Montería, while the carrier gives 4 and 5B (S211).
- **Correction:** Flota La Macarena was recorded as the range 102-104. The carrier writes 102/104, so counter 103 must not be assumed.
- **Unresolved:** Expreso Brasilia in Montería is 4 B in the directory and Local 4 in the carrier directory.

## Reading the data

- `unit_type` keeps the source term: `taquilla` (ticket counter), `local` (commercial unit) or `oficina` (office). Offices and commercial units are not necessarily ticket counters.
- Velotax rows come from its parcel-agency page (S213). Passenger sales at those counters are not confirmed.
- Empty fields mean that the source gives no value. Levels were not inferred from counter numbers.
- Counter numbers do not identify boarding platforms or coordinates.
- Transportes Viterbo appears on the Pereira page without a level and is omitted.

## Other findings

- **Santa Marta doors (S209):** a 2020 news item assigns door 4 to short routes, door 2 to medium and long routes and door 3 to arriving passengers. This described the pandemic reopening and was read only through the search index. Verify before use.
- **Santa Marta facilities (S208):** the 2024 operator report mentions five device-charging stations, terminal-wide Wi-Fi and five additional information screens. It contains no map.
- **Montería bays (S210):** Spanish Wikipedia states 34 bays, without a source that could be checked. Do not use as a verified count.

## Verification questions for operators

1. Which carrier currently uses each counter, and on which level is it?
2. Is door use at Santa Marta still separated by route length and arrivals?
3. How many boarding bays does Montería have, and how are they numbered?

No research statuses, stop links or `layout_verified` values were changed.
