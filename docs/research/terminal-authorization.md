# Terminal authorization status (SuperTransporte)

Review date: 2027-01-02. Data: [`data/terminal_authorization.csv`](../../data/terminal_authorization.csv). Source: S201, [SuperTransporte management report, 20 September 2022 to 10 March 2025, pp. 24–25](https://www.supertransporte.gov.co/documentos/2025/abril/Planeacion_11/INFORME_GESTION_20-09-2022_AL_10-03-2025.pdf#page=24).

## Result

The table names 31 terminals, all of which match an existing research candidate: 27 `Habilitada` and 4 `No Habilitada` (Barrancabermeja, Necoclí, Sincelejo and Yopal). According to the report, those four cities have permitted boarding and alighting sites, but no authorized intermunicipal terminal.

## Relevance per candidate

- **Quibdó:** listed as authorized. This supports the identity of the terminal, but does not establish that it is operating now. Status remains `search_pending`.
- **Yopal:** listed as not authorized, while the inventory records an existing passenger location as `partial`. These can both be correct: boarding facilities may exist without authorization. Status unchanged.
- **Barrancabermeja and Sincelejo:** consistent with `no_central_terminal`.
- **Necoclí:** consistent with the absence of a confirmed central terminal. Status remains `search_pending`.

## Limitations

- The accompanying text gives different totals (27 terminals, of which 24 authorized) from the table (31 and 27). The CSV follows the table; the difference is unexplained.
- The table does not cover the other 29 candidates, including Arauca and Turbo. Absence says nothing about their authorization.
- The report period ends on 10 March 2025. This is not evidence of current authorization, operation or layout.
- The table was read through text extraction, not by visual inspection of the PDF pages.

No research statuses, stop links or `layout_verified` values were changed.
