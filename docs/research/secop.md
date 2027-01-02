# SECOP-onderzoek — 2 januari 2027

## Methode en uitkomsten

De landelijke openbare dataset SECOP II - Procesos de Contratación (`p6dx-8zbt`) en SECOP I (`f789-7hwg`) zijn rechtstreeks via de Socrata API bevraagd. Dit is een zoekronde naar metadata en niet een download van contractbijlagen.

| Zoekgroep | Records |
|---|---:|
| II algemeen: terminaltermen en teken-/ontwerptermen | 37 |
| II entiteit: terminalexploitanten en ontwerp-/tekenwoorden | 27 |
| II Garagoa: platformconcessie | 5 |
| II uniek (overlap verwijderd op id_del_proceso) | 61 |
| I algemeen: terminaltermen en teken-/ontwerptermen | 51 |
| I uniek (overlap verwijderd op numero_de_constancia) | 48 |
| Totaal unieke procesrecords | 109 |

Een aparte entiteitsquery op II met `entidad like '%TERMINAL%TRANSPORTE%' OR entidad like '%CENTRAL%TRANSPORTE%'` leverde 15 letterlijke entiteitsnamen en 5.385 procesrecords in de zoekindex op. Dat is geen inventaris van alle Colombiaanse terminals of contracten. De zoekopdrachten zijn beperkt tot de geselecteerde Spaanse termen; metadata kunnen onvolledig zijn en meerdere fasen van één contract betreffen. Statuswaarden zijn bronwaarden en betekenen niet dat de werkzaamheden zijn opgeleverd.

- [Snapshot](../../data/secop_process_snapshot.csv): alle 109 unieke procesmetadata, alleen publieke proces-ID's, entiteit, referentie, datum, status en link; geen gegevens over natuurlijke personen.
- [Prioriteitsreview](../../data/secop_priority_review.csv): 24 specifiek beoordeelde aanknopingspunten (inclusief uitgesloten nieuwbouw). Niet-geprioriteerde processen bevatten ook verkeerde bouwobjecten, technische disciplines en nieuwbouw.
- [Script](../../scripts/fetch_secop_terminal_processes.py): reproduceert de vier queries en dedupliceert de resultaten.

## Meest kansrijke dossiers

| Terminal | Proces | Waarom relevant |
|---|---|---|
| Apartadó | 18-12-8550712 / PS09-2018 | Expliciet actualiseren van architectuurtekeningen van de terminal; status Liquidado. |
| Villavicencio | 18-4-8724694 | Architecturale ontwerpen voor verbouwing; status Celebrado, realisatie onbekend. |
| Bogotá | COT-31-2021, COT-34-2021, TT-83-2023 | Offerteaanvragen voor digitalisering van papieren tekeningen en aankoop planarchiefkasten; geen bewijs dat een publiek kaartbestand is gepubliceerd. |
| Medellín Norte/Sur | 146-2023 | Opdracht toegankelijke bewegwijzering voor beide terminals; niet bewezen dat daarbij kaartbestanden horen. |
| Manizales | 19-12-8876487 | Planimetrische actualisering stedenbouwkundige vergunning, status Liquidado. |
| Ipiales, Pasto, Popayán | 18-4-8654560, 23-22-76323, 20-4-11381802 | Ontwerpstudies reizigersvoorzieningen of commercieel vergunningswerk; niet automatisch gebruiksklare kaarten. |
| Garagoa | AMG-SA-007-2026 | Selectie van concessieprocedure in november 2026; koppeling van de kaartbijlage aan een specifieke procesfase niet rechtstreeks vastgesteld. S06 blijft bestaande indexvondst. |

## Directe toegang

17 geselecteerde SECOP II-procespagina's en 11 SECOP I-pagina's rechtstreeks benaderd: alle 28 gaven HTTP 403. Ook één SECOP I-pagina (Apartadó) in de browser geprobeerd, met dezelfde melding. Exacte procesreferenties via zoekindex gezocht; geen nieuwe tekening aangetroffen. De bestaande Garagoa-tekening (S06) is opnieuw geïndexeerd maar niet rechtstreeks beoordeeld. Dit is geen bewijs dat de bijlagen niet bestaan.

Nieuwbouw apart: onder meer Barrancabermeja, Sogamoso, Socorro, Barranquilla Suroriente, Carepa, Palmira en Paz de Ariporo; nog geen bewijs van ingebruikname. Ook aanvullende plaatsnamen buiten de inventaris komen voor, zoals Chinácota, Ventaquemada, San Agustín, Andes, Capitanejo, Barbacoas en San José del Guaviare. Ze zijn uitsluitend onderzoekssignalen en worden niet als operationele terminal of nieuwe stop toegevoegd.

## Conclusie

Geen nieuwe kaart rechtstreeks geïdentificeerd. De acht eerder gevonden kaartkandidaten en 14 gekoppelde stops blijven ongewijzigd. De datasets leveren wel concrete dossiernummers op waarmee gericht een actuele openbare reizigerskaart kan worden gezocht of opgevraagd. Geen exploitanten benaderd, geen technische infrastructuur of niet-openbare zones gedigitaliseerd. Verdere algemene SECOP-zoekrondes krijgen lage prioriteit zolang directe bijlagetoegang ontbreekt.
