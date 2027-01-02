# Kaartbronnen beoordelen — 2 januari 2027

Zeven terminalkandidaten opnieuw onderzocht: vijf bestaande kaartvondsten en twee foto's van reizigerskaarten. De originele PDF-bestanden van Salitre, SuperTransporte en Melgar zijn visueel gecontroleerd. Er zijn geen originele afbeeldingen in het repository opgenomen. Voor Medellín, Garagoa en Cúcuta was de originele afbeelding niet rechtstreeks toegankelijk; alleen indexinformatie is bevestigd, niet de geometrie.

## Resultaten

| Terminal | Beoordeling | Vervolg |
|---|---|---|
| Bogotá Salitre | S01 en S02 visueel gecontroleerd; S164 bevestigt de vijf openbare modules in een recentere officiële handleiding. | Actuele openbare reizigerskaart verkrijgen; historische kaarten niet als huidige looproutes gebruiken. |
| Bogotá Sur | S18 foto 50 toont twee kaartdiagrammen. De legenda is te klein. S164 noemt drie bouwlagen, dus de foto is geen voldoende complete bron. | Kaart wordt nu als gevonden aangemerkt; huidige kaart, toegankelijkheid en stopkoppeling verifiëren. |
| Medellín Norte | S03 is geïndexeerd maar de PDF leverde 403 op. S165 vermeldt eerste en vierde niveau; overige niveaus niet zelfstandig vastgesteld. | Actuele kaart met niveaus van exploitant opvragen. |
| Manizales | S19 foto 93 toont een reizigerskaart, maar de legenda is onvoldoende leesbaar. | Kaart wordt nu als gevonden aangemerkt; scherpe actuele kaart opvragen. |
| Garagoa | S06 index toont eerste verdieping; PDF niet rechtstreeks toegankelijk. S166 beschrijft twee niveaus van de bestaande terminal. | Beide actuele verdiepingskaarten en gebruikssituatie verifiëren. |
| Cúcuta | S34 PDF leverde HTML in plaats van PDF; index blijft historische aanwijzing. S167 betreft aanbesteding bestaande terminal, geen bewijs van oplevering. | Huidige kaart en status renovatie/nieuwbouw achterhalen. |
| Melgar | S122 p. 50 bevat herkenbare commerciële kaart van eerste verdieping; legenda onvoldoende leesbaar. S168 bevestigt activiteit in 2025. | Originele brochure of nieuwe plattegrond verkrijgen. |

## Onderzoeksdata

- [plan_review.csv](../../data/plan_review.csv): beoordeling, bronjaren, toegang, leesbaarheid, stopkoppeling en vervolgactie.
- [public_zone_candidates.csv](../../data/public_zone_candidates.csv): uitsluitend beschrijvende openbare functies uit officiële bronnen. De labels zijn geen GTFS stop_id's of level_index-waarden. Geen gegevens over exacte locaties, verbindingen, toegankelijkheid of looptijden.
- Vier kandidaten ontbreken nog in de bewezen stopkoppelingen; drie zijn gekoppeld. De bestaande 14 landelijk gekoppelde stops blijven ongewijzigd.

## Verificatie voor Pathways

Vraag bij de exploitant een actuele, voor reizigers bedoelde kaart met publiek toegankelijke verdiepingen, toegangen, wachtruimtes, perrons en toegankelijke loopverbindingen; vraag tevens toestemming voor afgeleide open gegevens. Controleer actualiteit, identiteit en volledigheid onafhankelijk. Gebruik geen historische noodroutes als gewone looproutes en geen niet-openbare zones in een reizigersfeed. Pas daarna mogen stop-/level-/pathway-kandidaten worden omgezet naar GTFS; zonder geverifieerde coördinaten, nummers of verbindingen geen export.

De volgende stap is het vinden of verkrijgen van actuelere en beter leesbare reizigerskaarten. Er is nog geen exploitant benaderd.
