# At-berth CO₂ in Dutch ports, 2019–2024

**CO₂ emitted by seagoing ships while lying in Dutch ports, by port area and ship type, taken from the national emission inventory (Emissieregistratie)**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)
[![Live page](https://img.shields.io/badge/Live-nl--at--berth--co2.vercel.app-2ea44f)](https://nl-at-berth-co2.vercel.app)

## What this is

A static page that presents official at-berth (Dutch: *stilliggend*) CO₂ totals for the Netherlands, 2019–2024. It does not estimate emissions itself. It groups the Emissieregistratie figures by port area and ship type and shows:

- a national and port-area trend
- a national breakdown by ship type
- the 2024 ship-type mix in each port area

Live page: [nl-at-berth-co2.vercel.app](https://nl-at-berth-co2.vercel.app)

## Method

`build_index.py` reads `emissieregistratie_at_berth_co2_2019_2024.csv` and writes a self-contained `index.html` from `template.html`.

- Values in the CSV are tonnes of CO₂; the page converts them to kilotonnes.
- The national series comes from the CSV row group `port_area = "Netherlands (national)"` and `ship_type = "Total at berth (stilliggend)"`.
- Port areas are shown when their 2024 total is at least 1 kt. In the bundled table those areas are: Port of Rotterdam; Amsterdam & Zaanstad; North Sea Port (NL); IJmuiden & Beverwijk; Groningen Seaports; Harlingen; and Den Helder. Dordrecht is in the CSV but falls below the 1 kt threshold (about 0.001 kt in 2024) and is folded into the residual.
- The residual (`rest`) is the national 2024 total minus the sum of the areas above.
- Rows with ship type `NCP incl. anchored (sea)` are dropped: they are ships anchored or sailing at sea (North Sea) and cannot be assigned to a port.
- A built-in check requires the sum of national ship-type totals in 2024 to match the national total within 0.5 kt.

From the bundled CSV, using the script above, the national totals are 1,092.5 kt (2019), 1,343.2 kt (2020), 1,055.3 kt (2021), 1,123.2 kt (2022), 806.5 kt (2023) and 691.5 kt (2024).

The page states that the inventory follows the national method (TNO/MARIN, AIS-based) and includes auxiliary boilers and all ship sizes.

## Data sources

Emissieregistratie, dataset 1990–2024 (definitive), source *Zeescheepvaart stilliggend* (seagoing ships lying still), substance CO₂, compartment air, by municipality and ship type. Retrieved on 19 November 2026 from the [data portal](https://data.emissieregistratie.nl/).

The processed table used by the page is in this repository: [`emissieregistratie_at_berth_co2_2019_2024.csv`](emissieregistratie_at_berth_co2_2019_2024.csv) (columns: `port_area`, `municipality`, `ship_type`, `year`, `co2_t`). `raw_api.csv` is the extract as returned by the portal (numeric location and source codes).

Municipalities are grouped into port areas as already recorded in the processed table. Examples given on the page: Rotterdam with Schiedam, Vlaardingen and Maassluis; Amsterdam with Zaanstad.

## How to run

Python 3, with no third-party packages:

```bash
python3 build_index.py
```

This overwrites `index.html`. To view the page locally, serve the repository folder with any static file server, for example:

```bash
python3 -m http.server
```

Then open `http://localhost:8000`. Deployment is a static Vercel project (`vercel.json` sets `cleanUrls`).

## Limitations

Taken from the page's "Read with care" notes:

- Ships anchored or sailing at sea (North Sea, category NCP) are not included.
- The drop in 2023 and 2024 should be checked against the method changes the Emissieregistratie publishes before it is read as a real reduction.
- No at-berth emissions are attributed to the municipality of Moerdijk.
- Values are published as reported, including a small negative figure for ro-ro ships in 2021 (national total) that comes from the source.
- "Other ships" groups offshore, service and other vessels; it dominates Den Helder, an offshore supply base.

This page is a presentation of official figures, not a certified inventory.

## How to cite

Metadata in [`CITATION.cff`](CITATION.cff).

Cunha, D. R. (2026). At-berth CO₂ in Dutch ports, 2019–2024, from the Emissieregistratie. https://nl-at-berth-co2.vercel.app

## Licence

Analysis © 2026 Darliane Ribeiro Cunha, [CC BY 4.0](LICENSE). Data: Emissieregistratie, Rijksoverheid (use and attribution follow the source's terms).
