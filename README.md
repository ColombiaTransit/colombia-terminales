# colombia-terminales

Onderzoek naar de fysieke indeling van de Colombiaanse intergemeentelijke busterminals: reizigersvoorzieningen, perrons, verdiepingen en overstapmogelijkheden.

Doel is herbruikbare broninformatie voor ColombiaTransit en, na verificatie, GTFS-stations en Pathways.

## Uitgangspunten

- `colombia-stops` blijft de centrale bron voor halte-ID's en coördinaten. Koppel terminals aan bestaande `CO...`-ID's; maak hier geen tweede onafhankelijke halte-ID-database.
- Maak onderscheid tussen bestaande terminals, historische indelingen en niet-gebouwde ontwerpen.
- Registreer bron, datum, pagina, betrouwbaarheid, gebruiksrechten en verificatiestatus.
- Publiceer geen kopieën van documenten zonder passende toestemming of licentie. Bewaar in dit openbare repository in eerste instantie alleen bronverwijzingen en eigen onderzoeksnotities.
- Maak geen schatting van perronnummers, coördinaten, toegankelijkheid of interne looptijden wanneer bewijs ontbreekt.
- Wijzigingen bij voorkeur via pull requests.

## Onderzoeksinventaris

- [data/terminal_research.csv](data/terminal_research.csv): kandidaten en status per terminal.
- [docs/sources.md](docs/sources.md): bronnencatalogus met paginaverwijzingen en landelijke onderzoeksbronnen.

De kolom `research_id` is alleen een onderzoeksreferentie. `colombia_stop_id` blijft leeg totdat de koppeling met colombia-stops is gecontroleerd. De gemeente is een kandidaatlocatie, geen geverifieerde coördinaat.

Status:
- `plan_found`: een concrete tekening gevonden; nog geen bevestiging van de huidige indeling.
- `partial`: beschrijvingen of foto's beschikbaar, maar geen bevestigde plattegrond.
- `search_pending`: verder zoeken; eventuele bron is nog niet geschikt.

`source_confidence` beoordeelt het type bron en de koppeling met de terminal, niet de actualiteit van de plattegrond. `layout_verified=0` betekent dat er nog geen gevalideerde indeling is.

## Vervolg

1. Bouw de landelijke kandidatenlijst op vanuit officiële dispatchgegevens.
2. Zoek documenten en koppel de terminal aan colombia-stops.
3. Verifieer de actuele reizigersindeling en gebruiksrechten.
4. Digitaliseer alleen bewezen gegevens; registreer onbekende waarden als onbekend.
5. Valideer de GTFS-structuur en test overstappen voordat gegevens worden gepubliceerd.

Dit repository bevat in deze fase geen genereerbare GTFS-feed en geen originele PDF-bestanden.
