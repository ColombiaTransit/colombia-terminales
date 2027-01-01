# Onderzoeksbatch 01 — tien prioriteiten, elf terminals

Peildatum: 2027-01-01. De eerste prioriteit omvat twee satellietterminals in Bogotá. Alle onderstaande resultaten zijn bronverwijzingen en beschrijvende aanwijzingen, geen gevalideerde GTFS Pathways. Zie [bronnencatalogus](../sources.md) voor de directe documenten en paginaverwijzingen.

| Prioriteit | Terminal | Bronnen | Resultaat | Nog nodig |
|---|---|---|---|---|
| 1a | Bogotá Norte | S21, S32 | Gebouwde terminal, toegankelijkheidsgids, wacht- en verkoopvoorzieningen en aansluiting TransMilenio | Reizigersplattegrond, ingangen en verbinding tussen terminal en TransMilenio |
| 1b | Bogotá Sur | S18, S20 | Historische foto 50 van informatiekaart volgens het inspectierapport; niveaus 1 en 2. Modernisering aangekondigd in 2026 | Leesbare actuele kaart, status hellingbaan en liften |
| 2 | Medellín Sur | S04, S05, S22 | Commercieel overzicht met verdieping; operationeel handboek met dynamische perrontoewijzing | Relatieve ligging perrons, ingangen en niveauverbindingen |
| 3 | Cali | S23, S24 | Informatievoorziening eerste verdieping, loketten tweede verdieping | Actuele kaart per verdieping, trappen/liften, opstapplaatsen |
| 4 | Barranquilla/Soledad | S25 | Historisch: vier modules A–D, 25 loketten, vier wachtzalen, 47 vertrekperrons | Actuele geometrie, perronnummers, verbindingen tussen modules |
| 5 | Bucaramanga | S08, S26 | Fotogalerij en historische foto's van voorzieningen | Kaart van modules, perrons en looproutes |
| 6 | Cartagena | S27 | Historisch handboek beschrijft toewijzing en toegang tot reizigersperrons | Actuele plattegrond en publiek toegankelijke looproutes |
| 7 | Pereira | S28 | Gemeentelijke informatie over verbeteringen aan opstapvoorzieningen op twee verdiepingen | Kaart per verdieping en verticale verbindingen |
| 8 | Montería | S29 | Handboek met categorieën vertrek-, aankomst- en reserveplatforms, informatiepunt en horeca | Perrongeometrie en actuele publieke routes; geen vaste perrontoewijzing veronderstellen |
| 9 | Armenia | S30, S31 | Historische inspectie en foto's van bestaande voorzieningen; verplaatsingsvoorstel | Actuele indeling bestaande terminal en bevestiging eventuele verplaatsing |
| 10 | Manizales | S19, S33 | Historische foto 93 van informatieplattegrond volgens het inspectierapport | Leesbare actuele kaart en aansluiting kabelbaan |

## Kaartkandidaten met hoogste prioriteit

- **Bogotá Sur:** inspectierapport SuperTransporte 2017, PDF-pagina 42, foto 50.
- **Manizales:** hetzelfde rapport, PDF-pagina 56, foto 93.

De zoekindex beschrijft deze foto's als informatiekaarten. De visuele PDF-weergave was in deze onderzoeksronde niet beschikbaar. Daardoor zijn de kaartinhoud, resolutie, schaal en leesbaarheid niet vastgesteld. Beide blijven `partial`, totdat de afbeelding zelf en de actuele indeling kunnen worden beoordeeld. Bij Bogotá Sur maakt de modernisering een actuele versie extra belangrijk.

## Uitgesloten of beperkte bronnen

- Bogotá Norte: een academische DWG uit 2008 is niet gekoppeld aan de in 2016 gerealiseerde terminal. Bouwverslag S32 bevestigt niet dat de DWG overeenkomt met de realisatie.
- Bogotá Sur: IDU-catalogus [record 53077](https://webidu.idu.gov.co/pmb/pmb/opac_css/index.php?id=53077&lvl=categ_see) betreft een voetgangersbrug; niet de indoorplattegrond. Historische bouwdossiers zijn een aanvullend zoekspoor, geen actuele kaart.
- Medellín Sur: het commerciële overzicht levert verdiepingslabels maar niet de geometrie; een mogelijke dubbele Norte-vermelding in de inspectietekst van 2017 is niet als bewijs voor Sur gebruikt.
- Barranquilla: S14 betreft een ontwerp voor Norte, niet de bestaande terminal in Soledad.
- Cartagena: S13 betreft een ontwerp waarvan de huidige locatie niet is bevestigd.
- Pereira: historische moderniseringsontwerpen zijn niet zonder bewijs van realisatie gebruikt.
- Armenia: S31 betreft een voorgestelde verplaatsing, geen plan van de bestaande terminal.
- Manizales: S33 toont de ruimtelijke situering van een kabelbaanproject, niet de interne terminalindeling.

## Vervolg: opvragen en verifiëren

Openbare contactpagina's (niet benaderd tijdens dit onderzoek):

- [Bogotá](https://www.terminaldetransporte.gov.co/terminales-de-transporte-de-bogota/)
- [Medellín](https://terminalesmedellin.com/la-entidad/localizaciones-y-atencion-al-publico/)
- [Cali](https://terminalcali.com/contactanos/)
- [Barranquilla/Soledad](https://ttbaq.com.co/servicios)
- [Bucaramanga](https://terminalbucaramanga.com/es/cont%C3%A1ctenos)
- [Cartagena](https://www.terminaldecartagena.com/contacto/)
- [Montería](https://terminaldemonteria.com/)
- [Armenia](https://terminalarmenia.com/contactanos/)
- [Manizales](https://terminaldemanizales.com.co/atencion-y-servicio-a-la-ciudadania/contacto/)

Voor Pereira moet de actuele contactpagina nog worden bevestigd.

Mogelijke aanvraagtekst (Spaans, niet verzonden):

> Estamos realizando un proyecto de información al pasajero sobre terminales de transporte en Colombia. ¿Podrían facilitarnos el plano público y actualizado de orientación al pasajero, por nivel, con accesos, zonas de espera, plataformas de embarque y desembarque, conexiones peatonales y accesibilidad? También agradeceríamos conocer la fecha de actualización y las condiciones de reutilización de la información para elaborar datos de transporte abiertos (GTFS Pathways). No necesitamos planos de zonas restringidas ni información de seguridad interna.

## Stand na batch

57 kandidaten: 3 concrete kaartbronnen (`plan_found`), 14 met deelinformatie (`partial`), 40 nog te onderzoeken. Elf locaties onderzocht, acht opgewaardeerd van `search_pending` naar `partial`. Geen nieuwe volledig leesbare plattegrond geverifieerd; alle `layout_verified` blijven 0. De bekende drie kaartbronnen (Salitre, Medellín Norte, Garagoa) moeten ook nog op actualiteit worden getoetst. Geen coördinaten, perron-ID's, looptijden of toegankelijkheidsclaims afgeleid uit de beschrijvingen. Geen bestanden van derden hergepubliceerd.
