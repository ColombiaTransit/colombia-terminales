# Landelijke dispatchvergelijking en eerste stopkoppelingen

Peildatum 2027-01-02.

## Live Socrata-query

Bron S153: https://www.datos.gov.co/resource/eh75-8ah6.json . Per kalenderjaar is de query uitgevoerd met `$select=terminal,count(*) as record_count,min(fecha_despacho) as first_report,max(fecha_despacho) as last_report`, `$group=terminal`, sortering op terminal en limiet 1000. Filter: terminal is not null en de datum ligt tussen 1 januari inclusief en 1 januari van het volgende jaar exclusief. Equivalent aan scripts/fetch_dispatch_terminals.py.

| Periode | Unieke bronnamen | Datasetregels | Laatste gerapporteerde datum |
|---|---:|---:|---|
| 2025 | 51 | 11.667.035 | 2025-12-31 |
| 2026 | 51 | 3.129.458 | 2026-04-07 |

De namenverzamelingen zijn identiek; de dekking voor 2026 is onvolledig en per terminal verschillend. Dit zijn datasetregels, geen ritten of passagiers. De onbegrensde query gaf 49.202.812 records, minimum 2019-08-04 en maximum 6202-04-13; een aparte query voor datums vanaf 2027 bevestigde drie records met jaren tussen 2202 en 6202. Deze vallen buiten de snapshot, zonder de bron te wijzigen. De twee jaarqueries gaven HTTP 200. De snapshot bewaart de gerapporteerde kalenderdagen (tijdcomponent 00:00:00) en aantallen.

## Vergelijking inventaris

48 van de oorspronkelijke 57 kandidaten corresponderen met 48 dispatchnamen. Het verschil bestaat uit drie aanvullende kandidaten: Cartagena Norte, Planeta Rica, Yarumal. Alle 51 dispatchnamen zijn nu in de inventaris opgenomen. De alias T.T. DE BARRANQUILLA is gekoppeld aan de geografische kandidaat Barranquilla/Soledad, op terminallabelniveau; fysieke stopmatching staat nog open.

De negen eerder geïnventariseerde namen zonder match in beide jaargangen: arauca, barrancabermeja, garagoa, necocli, quibdo, riohacha, sincelejo, turbo, yopal. Afwezigheid betekent geen bewijs van sluiting, ontbrekende vergunning of ontbrekende terminal. Garagoa heeft een afzonderlijke bouwtekening; Riohacha en Yopal zijn apart gedocumenteerd. De bronnen dekken niet alle vertrekplaatsen.

### Drie nieuwe kandidaten

- Cartagena Norte (S154–S156): aparte satellietterminal in Tierra Baja/Serena del Mar. Beschrijvingen noemen 18 loketten en reizigersvoorzieningen; operatorhistorie noemt opening in december 2020, pers meldt ingebruikname in november 2022. Geen plattegrond; beide operationele jaargangen bevestigd in S153.
- Planeta Rica (S157): Rápido Ochoa noemt Terminal OZ in Barrio San Martín, loket 3. Geen actuele plattegrond gevonden; de precieze positie van de legacy-stop nog controleren.
- Yarumal (S158–S163): CITRAYAR in bedrijf sinds 2019 volgens operator, die homologatie in 2021 vermeldt. Gemeentelijk opleveringsverslag noemt detailontwerpen CONVIN-008-2017; operator publiceert lokettendirectory en een aansluiting op stadsbussen. Geen plattegrond gevonden. Bestaand verified stoprecord CO001394 noemt centrum, terwijl gemeente het gebouw ten zuiden van de stad situeert; niet koppelen totdat het adres van CITRAYAR is gecontroleerd.

## Colombia-stops

Bron: [data/stops.csv](https://github.com/ColombiaTransit/colombia-stops/blob/main/data/stops.csv), blob SHA `378031f50ed40bb4419a9d193623a2ddf69ebdf8`, opgehaald 2027-01-02. 2905 stoprecords; alleen kind=terminal, passende gemeente en departement als eerste selectie. Accenten en hoofdletters zijn genormaliseerd; Soledad, Bogotá, Buga en Medellín expliciet behandeld. Geen coördinaten gekopieerd.

- ambiguous: 2
- unverified: 30
- operation_uncertain: 6
- linked: 14
- location_review: 6
- missing: 1
- location_conflict: 1

De 14 gekoppelde verschillende bestaande IDs staan in terminal_research.csv; alleen bij passend terminalrecord met verified=1 zonder bekende operationele of locatieconflicten. Dit geeft identiteit, niet een bevestigde actuele binnenindeling. Alle overige kandidaat-ID's staan uitsluitend in de reviewlijst; niet gebruiken voor automatische GTFS-export. Cartagena Norte mist een afzonderlijk terminalrecord; de centrale terminal niet hergebruiken. Arauca, Quibdó, Necoclí en Turbo blijven onzeker. Geen wijzigingen in colombia-stops zelf aangebracht.

Totaal 60 kandidaten: 5 plan_found, 49 partial, 4 search_pending, 2 no_central_terminal; geen enkele layout_verified=1.

Volgende fase: review locaties en bronkaarten (Bogotá Salitre, Medellín Norte, Garagoa, Cúcuta en Melgar); begin daarna pas met brongebaseerde pathways.
