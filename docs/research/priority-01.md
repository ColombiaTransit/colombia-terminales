# Research batch 01 — ten priorities, eleven terminals

Reference date: 2027-01-01. The first priority covers two satellite terminals in Bogotá. All results below are source references and descriptive leads, not validated GTFS Pathways. See [source catalogue](../sources.md) for direct documents and page references.

| Priority | Terminal | Sources | Result | Still needed |
|---|---|---|---|---|
| 1a | Bogotá Norte | S21, S32 | Completed terminal, accessibility guide, waiting and sales facilities and TransMilenio connection | Passenger floor plan, entrances and terminal–TransMilenio connection |
| 1b | Bogotá Sur | S18, S20 | Historical photo 50 of information map according to inspection report; levels 1 and 2. Modernization announced in 2026 | Readable current map, ramp and lift status |
| 2 | Medellín Sur | S04, S05, S22 | Commercial directory with floors; operating manual with dynamic platform assignment | Relative positions of platforms, entrances and level connections |
| 3 | Cali | S23, S24 | Information services on first floor, ticket offices on second floor | Current map per floor, stairs/lifts, boarding locations |
| 4 | Barranquilla/Soledad | S25 | Historical: four modules A–D, 25 ticket offices, four waiting rooms, 47 departure platforms | Current geometry, platform numbers, inter-module connections |
| 5 | Bucaramanga | S08, S26 | Photo gallery and historical photographs of facilities | Map of modules, platforms and walking routes |
| 6 | Cartagena | S27 | Historical manual describes assignment and access to passenger platforms | Current floor plan and public walking routes |
| 7 | Pereira | S28 | Municipal information about improvements to boarding facilities on two floors | Map per floor and vertical connections |
| 8 | Montería | S29 | Manual with departure, arrival and reserve platform categories, information point and catering | Platform geometry and current public routes; do not assume fixed assignments |
| 9 | Armenia | S30, S31 | Historical inspection and photographs of existing facilities; relocation proposal | Current existing terminal layout and confirmation of possible relocation |
| 10 | Manizales | S19, S33 | Historical photo 93 of information floor plan according to inspection report | Readable current map and cable car connection |

## Highest-priority map candidates

- **Bogotá Sur:** SuperTransporte 2017 inspection report, PDF page 42, photo 50.
- **Manizales:** same report, PDF page 56, photo 93.

The search index describes these photographs as information maps. Visual PDF rendering was unavailable during this round. Consequently map content, resolution, scale and legibility were not established. Both remain `partial` until the image itself and current layout can be assessed. Modernization makes a current Bogotá Sur version particularly important.

## Excluded or limited sources

- Bogotá Norte: an academic DWG from 2008 is not linked to the terminal completed in 2016. Construction report S32 does not confirm that the DWG matches the completed building.
- Bogotá Sur: IDU catalogue [record 53077](https://webidu.idu.gov.co/pmb/pmb/opac_css/index.php?id=53077&lvl=categ_see) concerns a pedestrian bridge, not an indoor floor plan. Historical construction files are an additional research lead, not a current map.
- Medellín Sur: commercial directory provides floor labels but not geometry; a possible duplicate Norte reference in the 2017 inspection text was not used as evidence for Sur.
- Barranquilla: S14 concerns a design for Norte, not the existing terminal in Soledad.
- Cartagena: S13 concerns a design whose current location is unconfirmed.
- Pereira: historical modernization designs were not used without proof of implementation.
- Armenia: S31 concerns a proposed relocation, not a plan of the existing terminal.
- Manizales: S33 shows the spatial context of a cable car project, not the internal terminal layout.

## Next steps: request and verify

Public contact pages (not contacted during this research):

- [Bogotá](https://www.terminaldetransporte.gov.co/terminales-de-transporte-de-bogota/)
- [Medellín](https://terminalesmedellin.com/la-entidad/localizaciones-y-atencion-al-publico/)
- [Cali](https://terminalcali.com/contactanos/)
- [Barranquilla/Soledad](https://ttbaq.com.co/servicios)
- [Bucaramanga](https://terminalbucaramanga.com/es/cont%C3%A1ctenos)
- [Cartagena](https://www.terminaldecartagena.com/contacto/)
- [Montería](https://terminaldemonteria.com/)
- [Armenia](https://terminalarmenia.com/contactanos/)
- [Manizales](https://terminaldemanizales.com.co/atencion-y-servicio-a-la-ciudadania/contacto/)

The current contact page for Pereira still needs confirmation.

Possible request text (Spanish, not sent):

> Estamos realizando un proyecto de información al pasajero sobre terminales de transporte en Colombia. ¿Podrían facilitarnos el plano público y actualizado de orientación al pasajero, por nivel, con accesos, zonas de espera, plataformas de embarque y desembarque, conexiones peatonales y accesibilidad? También agradeceríamos conocer la fecha de actualización y las condiciones de reutilización de la información para elaborar datos de transporte abiertos (GTFS Pathways). No necesitamos planos de zonas restringidas ni información de seguridad interna.

## Status after batch

57 candidates: 3 concrete map sources (`plan_found`), 14 with partial information (`partial`), 40 still to investigate. Eleven locations researched, eight upgraded from `search_pending` to `partial`. No new fully readable floor plan verified; all `layout_verified` remain 0. The three known map sources (Salitre, Medellín Norte, Garagoa) must also be checked for currency. No coordinates, platform IDs, walking times or accessibility claims derived from descriptions. No third-party files republished.
