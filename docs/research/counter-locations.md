# Ticket counters and carrier levels

Review date: 2027-01-02. Data: [`data/counter_locations.csv`](../../data/counter_locations.csv), one row per carrier and counter or level.

| Terminal | Rows | Source | Source date | Content |
|---|---:|---|---|---|
| Montería | 27 | S202 | 2022-01-23 | Counter numbers |
| Santa Marta | 39 | S203 | 2024-03-07 | Counter numbers |
| Pereira | 33 | S204 | 2023-01-13 | Level; one counter number |
| Villavicencio | 1 | S205 | about 2022-01 | One counter range |
| Armenia | 3 | S206, S207 | unknown | Three counter numbers |

All rows are `secondary_unverified`. They come from commercial directories, not from terminal operators. They are leads for verification and must not be published as current wayfinding information. Counter numbers do not identify boarding platforms or coordinates. An empty `level` or `counter` means that the source gives no value; levels were not inferred from counter numbers. Transportes Viterbo appears on the Pereira page without a level and is omitted.

## Other findings

- **Santa Marta doors (S209):** a 2020 news item assigns door 4 to short routes, door 2 to medium and long routes and door 3 to arriving passengers. This described the pandemic reopening and was read only through the search index. Verify before use.
- **Santa Marta facilities (S208):** the 2024 operator report mentions five device-charging stations, terminal-wide Wi-Fi and five additional information screens. It contains no map.
- **Montería bays (S210):** Spanish Wikipedia states 34 bays, without a source that could be checked. Do not use as a verified count.

## Verification questions for operators

1. Which carrier currently uses each counter, and on which level is it?
2. Is door use at Santa Marta still separated by route length and arrivals?
3. How many boarding bays does Montería have, and how are they numbered?

No research statuses, stop links or `layout_verified` values were changed.
