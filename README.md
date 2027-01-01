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
- [Onderzoeksbatch 01](docs/research/priority-01.md): de eerste tien prioriteiten (elf terminals), nieuwe kaartkandidaten en verificatievragen.

- [Onderzoeksbatch 02](docs/research/priority-02.md): tien volgende terminals, Cúcuta-kaartbron en de bijzondere situatie in Sincelejo.

- [Onderzoeksbatch 03](docs/research/priority-03.md): tien volgende locaties, onderscheid tussen bestaande en toekomstige terminals en actualiteitscontrole Buenaventura.

- [Onderzoeksbatch 04](docs/research/priority-04.md): Aguachica tot Garzón; historische foto's, operationele beschrijvingen en actuele onzekerheid in Arauca.

- [Onderzoeksbatch 05](docs/research/priority-05.md): laatste vijftien kandidaten; Melgar-kaartbron en vier onopgeloste locaties.

Stand na batch 05: alle 57 kandidaten hebben een eerste openbare zoekronde gehad, inclusief vervolgonderzoek voor Arauca en Quibdó. 5 concrete kaartbronnen, 46 terminals met deelinformatie, 4 nog onopgeloste kandidaten en 2 kandidaten zonder bevestigde centrale terminal in bedrijf. De Melgar-kaart uit 2020 is visueel bekeken, maar de kleine legenda is niet voldoende leesbaar. Voor Bogotá Sur en Manizales zijn historische foto's van informatieplattegronden geïdentificeerd in een inspectierapport; de afbeeldingen zelf zijn nog niet visueel beoordeeld. De kaartbron van Cúcuta dateert uit 2011; ook daar is de PDF-afbeelding nog niet rechtstreeks beoordeeld. Geen enkele indeling is als actueel geverifieerd.

De kolom `research_id` is alleen een onderzoeksreferentie. `colombia_stop_id` blijft leeg totdat de koppeling met colombia-stops is gecontroleerd. De gemeente is een kandidaatlocatie, geen geverifieerde coördinaat.

Status:
- `plan_found`: een concrete tekening geïdentificeerd (eventueel via een zoekindex); leesbaarheid en huidige indeling kunnen nog onbevestigd zijn.
- `partial`: beschrijvingen of foto's beschikbaar, maar geen bevestigde plattegrond.
- `search_pending`: verder zoeken; eventuele bron is nog niet geschikt.
- `no_central_terminal`: betrouwbare bronnen melden dat de onderzochte centrale terminal nog niet in bedrijf is; eventuele afzonderlijke vertrekpunten apart onderzoeken.

`source_confidence` beoordeelt het type bron en de koppeling met de terminal, niet de actualiteit van de plattegrond. `layout_verified=0` betekent dat er nog geen gevalideerde indeling is.

## Dispatchgegevens actualiseren

De inventaris bevat per 1 januari 2027 57 kandidaten, waaronder 49 terminals uit tabel 20 van een ministerieel rapport uit 2020. Dit is geen actuele lijst van gehomologeerde terminals.

Haal de unieke gerapporteerde terminalnamen uit het openbare Socrata-dataset op, voor een zelfgekozen periode (einddatum exclusief):

```sh
python scripts/fetch_dispatch_terminals.py --start 2026-01-01 --end 2027-01-01 > dispatch-terminals-2026.csv
```

De query geeft de bronnaam, het aantal datasetregels en de eerste en laatste rapportagedatum. Het aantal regels is niet het aantal ritten of passagiers. De uitvoer is een apart onderzoeksbestand en overschrijft de inventaris niet. Controleer aliassen en locatie voordat kandidaten worden gekoppeld. De live API-query is nog niet succesvol uitgevoerd; de scriptlogica en CSV-uitvoer zijn met een testrespons gecontroleerd.

## Vervolg

1. Vergelijk de landelijke kandidatenlijst met actuele officiële dispatchgegevens en verifieer de actuele status, in het bijzonder Arauca, Necoclí, Quibdó en Turbo.
2. Vraag eerst actuele, openbare reizigersplattegronden of revisietekeningen op voor de vijf kaartkandidaten; controleer daarna de koppeling met colombia-stops.
3. Verifieer de actuele reizigersindeling en gebruiksrechten.
4. Digitaliseer alleen bewezen gegevens; registreer onbekende waarden als onbekend.
5. Valideer de GTFS-structuur en test overstappen voordat gegevens worden gepubliceerd.

Dit repository bevat in deze fase geen genereerbare GTFS-feed en geen originele PDF-bestanden.
