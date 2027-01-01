# Onderzoeksbatch 03 — tien terminals

Peildatum 2027-01-01. Zie [bronnencatalogus](../sources.md) voor de directe documenten. Alle resultaten zijn openbare bronverwijzingen, geen gevalideerde GTFS Pathways.

| Prioriteit | Terminal | Bronnen | Resultaat | Nog nodig |
|---|---|---|---|---|
| 21 | Yopal | S59–S62, S87 | Bestaande reizigerslocatie met historische operationele zones. Voor de toekomstige terminal bevat het Autoboy-jaarverslag 2024 concrete situatietekeningen. Nieuwbouw eind 2026 nog niet in bedrijf. | Kaart huidige locatie; ingebruikname en revisietekeningen nieuwbouw later verifiëren |
| 22 | Riohacha | S63–S65 | Historische beschrijving van bestaande terminal; beide TransPadilla-stadsroutes hebben de terminal als begin- en eindpunt volgens gemeente (mei 2026). | Actuele kaart, exacte aansluiting op stadsbushaltes; ontwerp Puelo Ka'i niet gebruiken |
| 23 | Duitama | S66–S68 | In gebruik sinds 2015; inspectiefoto's van loketten, openbare corridors en opstap/uitstap, luchtfoto. | Kaart per verdieping van de bestaande terminal; oude locatie niet verwarren |
| 24 | Sogamoso | S69–S70 | Twee verdiepingen volgens rapport 2025; gebieden voor reizigers, verkoop en opstap/uitstap. Nieuwbouw in studie. | Actuele kaart en actuele status nieuwbouw |
| 25 | Florencia | S71–S72 | Operator beschrijft gebouw, wachtzalen, loketten en operationele zones; historische foto's. Link naar operationeel handboek aangetroffen maar document zelf niet beschikbaar. | Handboek en reizigersplattegrond opvragen |
| 26 | Quibdó | S73–S75 | Operator noemt terminal; toezichthouder noemt terminal bij controles in 2018; geografische kandidaat in OSM. Geen bruikbare binnenindeling gevonden. | Actuele locatie en exploitatiestatus controleren; openbare reizigerskaart opvragen |
| 27 | Buenaventura | S76–S77 | Historisch fotomateriaal; aardbeving augustus 2026 veroorzaakte omvangrijke schade, delen buiten gebruik, beperkte exploitatie ging door. | Nieuwe situatie bij beheerder bevestigen voordat pathways worden gemodelleerd |
| 28 | Barrancabermeja | S78–S80 | Grond aangekocht voor toekomstige centrale terminal in december 2026; bouw voorzien in 2027. Afzonderlijke vervoerderskantoren. | Losse vertrekplaatsen per vervoerder; start bouw en opening monitoren |
| 29 | Ipiales | S81–S83, S88 | Foto's uit 2017 tonen historische toegangsaanduidingen 2, 3 en 4; actieve terminal in 2026. | Actuele kaart, nummers en geverifieerde ligging van ingangen |
| 30 | Maicao | S84–S86 | Ontwikkelingsplan 2024 bevestigt bestaande terminal; historische foto's van openbare reizigersvoorzieningen. TERTRAMA is een voorstel voor vervanging. | Actuele plattegrond bestaande terminal |

## Yopal: ontwerp beschikbaar, nog geen huidige reizigersplattegrond

S59, PDF-pagina 3, toont situatietekeningen met gebouwcontour, verkeer en parkeerzones voor het nieuwe terminalproject. De geïndexeerde beeldbeschrijving kon worden gelezen, maar de PDF-afbeelding zelf is niet rechtstreeks beoordeeld. S60 en S62 onderscheiden de bestaande exploitatie van het definitieve nieuwbouwproject, dat eind 2026 nog niet was afgerond. S87 en S61 zijn aanwijzingen voor de bestaande faciliteit. Geen nieuwe coördinaten of pathway-geometrie uit de ontwerptekening afleiden.

## Riohacha: intermodale aansluiting

De officiële aankondiging S63 bevestigt dat de twee stedelijke TransPadilla-routes beginnen en eindigen bij de intergemeentelijke busterminal. Dit is bewijs van het bestaan van een overstaprelatie op stationsniveau, niet van een specifieke haltegeometrie of toegankelijke looproute. De stop-ID's en de fysieke overstaprelatie moeten met colombia-stops en de bestaande Riohacha-GTFS worden gecontroleerd. De studie uit 2015 (S64) bevat zowel bestaande toestand als verplaatsingsontwerp: nieuwe ontwerpen niet als actuele kaart gebruiken.

## Buenaventura: verhoogde actualiteitscontrole

De gemeentelijke mededeling van 21 augustus 2026 (S77) bevestigt dat de terminal na de aardbeving van 10 augustus gedeeltelijk niet bruikbaar was en dat de exploitatie met beperkingen doorging. De inspectiefoto's uit 2017 (S76) zijn daarom uitsluitend historische context. De actuele reizigerscirculatie, perrons en gebouwstatus zijn niet bevestigd. Geen pathways afleiden uit pre-aardbevingsgegevens. De passagiersterminal niet verwarren met haven-, container- of maritieme terminals.

## Barrancabermeja: centrale terminal nog niet in gebruik

De gemeente geeft in december 2026 aan grond te hebben verworven en ontwerpen te hebben afgerond; bouwstart is voorzien in 2027 (S78). Eerder onderzoek meldt expliciet het ontbreken van een centrale landterminal (S79). De status wordt `no_central_terminal`, vergelijkbaar met Sincelejo. Dit sluit bestaande individuele vertrekplaatsen niet uit. S80 noemt een afzonderlijk vervoerderskantoor, maar het precieze vertrekpunt moet eerst worden bevestigd. De fluviale terminal Yuma valt niet automatisch onder dezelfde landterminal. Onderzoek afzonderlijke vertrekpunten via colombia-stops.

## Uitsluitingen

- Yopal S59: toekomstig project, niet bestaande terminal.
- Riohacha S64: het verplaatsingsontwerp Puelo Ka'i (2015) staat los van de bestaande toestand.
- Duitama: oude terminal in centrum is niet de nieuwe locatie in gebruik sinds 2015.
- Sogamoso S69: geplande nieuwe terminal/logistiek centrum; geen bewijs van realisatie.
- Ipiales S83: academische intermodale nieuwbouwstudie; geen plan van bestaande terminal.
- Maicao S86: academische TERTRAMA-studie uit 2020; geen actuele bouwtekening van de bestaande terminal.
- Barrancabermeja S78: bouwproject in voorbereiding, geen bestaande terminal.

## Landelijke inspectie 2017

Opnieuw doorzocht via de volledige tekstindex. De termen mapa, plano, croquis, directorio en planta leveren geen nieuwe informatiekaart naast de eerder gemelde foto's 50 (Bogotá Sur, p. 42) en 93 (Manizales, p. 56). Relevant fotomateriaal in deze batch: Duitama p. 50, Sogamoso p. 52, Florencia p. 58, Maicao p. 74, Ipiales p. 90, Buenaventura p. 114. De PDF-screenshotfunctie gaf opnieuw een fout; geen volledige visuele controle en geen claim dat alle foto's zijn beoordeeld. Een zoekresultaat zonder kaart is geen bewijs dat kaartmateriaal niet bestaat.

## Resultaat en datacontrole

Vier concrete historische kaartbronnen; 27 met deelinformatie; 24 nog te onderzoeken (waaronder Quibdó met beperkt resultaat); twee zonder centrale landterminal in bedrijf volgens beschikbare bronnen. Totaal 57 rijen. Alle tien batchlocaties bijgewerkt, acht van search_pending naar partial, één naar no_central_terminal. Geen nieuwe kaart van een bestaande terminal bevestigd. Geen geometrie, haltes, looptijden of toegankelijkheidsclaims toegevoegd. Geen contactverzoeken verzonden; geen externe PDF's gekopieerd.
