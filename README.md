<a id="top"></a>

<p align="center">
  <img src="docs/images/banner.webp" alt="Geo Weather: rain and heat risk across Nasr City on one live map" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/MahmoudNagiubX/Egypt-Smart-City-Digital-Twin/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/MahmoudNagiubX/Egypt-Smart-City-Digital-Twin/ci.yml?branch=main&style=flat-square&label=tests&logo=githubactions&logoColor=white" alt="Test status" /></a>
  <img src="https://img.shields.io/badge/status-prototype-0E74B8?style=flat-square" alt="status: prototype" />
  <img src="https://img.shields.io/badge/area-Nasr%20City%2C%20Cairo-0E74B8?style=flat-square" alt="area: Nasr City, Cairo" />
</p>

<p align="center">
  <a href="#overview"><b>Overview</b></a> &nbsp;•&nbsp; <a href="#features"><b>Features</b></a> &nbsp;•&nbsp; <a href="#screenshots"><b>Screenshots</b></a> &nbsp;•&nbsp; <a href="#model-results"><b>Results</b></a> &nbsp;•&nbsp; <a href="#getting-started"><b>Getting started</b></a> &nbsp;•&nbsp; <a href="#limitations"><b>Limitations</b></a>
</p>

<p align="center">
  <img src="docs/images/geoweather-heat-dashboard.webp" alt="Heat map of Nasr City with the map controls open" width="100%" />
</p>

## Overview

A weather app tells you the temperature. Geo Weather divides Nasr City into 411 map zones and asks which ones are more exposed when it rains or gets hot, why, and which route avoids the worst of it. It combines open maps, live forecasts and satellite temperature data.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/animated/route-dark.svg" />
    <img src="docs/animated/route-light.svg" alt="Rain falls over real Nasr City zones. The usual route crosses 90 high-risk road segments and the safer one 57." width="100%" />
  </picture>
</p>

> [!IMPORTANT]
> This prototype estimates relative risk for study and planning. It is not an official weather warning or an emergency dispatch system.

## Features

| Feature | What it does |
| :--- | :--- |
| **Live conditions** | Current weather, a seven day forecast and air quality from Open-Meteo, with a saved copy for when the service is unavailable |
| **Rain risk** | A score for every zone, built from rainfall, terrain, roads and built-up area |
| **Heat risk** | How much hotter or cooler each zone's surface is than the rest of the area, learned from Landsat images |
| **Safer routes** | Compares a normal emergency route with one that avoids higher-risk roads |
| **Explanations** | Click a zone or a route to see what drives its score |
| **Search** | Find streets, places and zones on the map |

## Screenshots

<table>
  <tr>
    <td align="center" width="50%">
      <img src="docs/images/geoweather-rain-dashboard.webp" alt="Rain risk layer with the seven day forecast and air quality" width="100%" /><br />
      <sub><b>Rain risk</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="docs/images/geoweather-landing-page.webp" alt="Geo Weather landing page" width="100%" /><br />
      <sub><b>Landing page</b></sub>
    </td>
  </tr>
</table>

### Explore the two routes

Drag and zoom the map. These are the project's saved example routes for the rain of 13 March 2020.

- **The lower line** is the usual route: 6.5 km, crossing 90 high-risk road segments.
- **The upper line** is the safer route: 5.9 km, crossing 57.

```geojson
{"type":"FeatureCollection","features":[{"type":"Feature","properties":{"name":"Usual route: 6.5 km, 90 high-risk segments","stroke":"#dc2626","stroke-width":5,"stroke-opacity":0.85},"geometry":{"type":"LineString","coordinates":[[31.37862,30.0664],[31.37872,30.06619],[31.37923,30.06632],[31.37963,30.06643],[31.37975,30.06617],[31.38024,30.06644],[31.38048,30.06652],[31.38073,30.0666],[31.38082,30.06617],[31.38085,30.06608],[31.38093,30.06576],[31.38103,30.06551],[31.38111,30.06532],[31.38115,30.06526],[31.38138,30.06484],[31.38154,30.06456],[31.38104,30.06405],[31.38066,30.06364],[31.38014,30.06302],[31.38002,30.06287],[31.37966,30.06257],[31.37911,30.06264],[31.37907,30.06259],[31.37865,30.06211],[31.37767,30.06105],[31.37732,30.0608],[31.37711,30.06069],[31.37711,30.06052],[31.37659,30.05996],[31.37545,30.05875],[31.3752,30.05845],[31.37486,30.05809],[31.37456,30.05786],[31.37218,30.05753],[31.36951,30.05723],[31.36925,30.0572],[31.36917,30.05719],[31.36894,30.05717],[31.36698,30.05695],[31.36477,30.0567],[31.36458,30.05668],[31.36255,30.05647],[31.36244,30.05646],[31.36048,30.05623],[31.35989,30.05623],[31.35949,30.05619],[31.35862,30.0561],[31.35795,30.05603],[31.35754,30.05613],[31.35758,30.05662],[31.35773,30.05802],[31.35777,30.05836],[31.35781,30.05877],[31.35798,30.06034],[31.35803,30.06079],[31.35809,30.0614],[31.35811,30.06164],[31.3582,30.06297],[31.35819,30.06335],[31.35817,30.06356],[31.35811,30.06438],[31.35792,30.0653],[31.35783,30.06569],[31.35771,30.06609],[31.35736,30.06703],[31.35721,30.06736],[31.35699,30.06785],[31.35695,30.06793],[31.35483,30.07097],[31.35468,30.07113],[31.35412,30.07139],[31.35389,30.07127],[31.35233,30.07065],[31.35165,30.07047],[31.35104,30.07034],[31.35056,30.07026],[31.34997,30.0702],[31.34954,30.07015],[31.34915,30.07011],[31.3486,30.07011],[31.34843,30.07148],[31.34838,30.07207],[31.34827,30.0733],[31.34807,30.07328],[31.34818,30.07215],[31.34822,30.07179],[31.34828,30.07111],[31.34841,30.0701],[31.3485,30.06945],[31.34865,30.0683],[31.34867,30.06814]]}},{"type":"Feature","properties":{"name":"Safer route: 5.9 km, 57 high-risk segments","stroke":"#15803d","stroke-width":5,"stroke-opacity":0.85},"geometry":{"type":"LineString","coordinates":[[31.37862,30.0664],[31.37847,30.0667],[31.37845,30.06673],[31.37817,30.0666],[31.37778,30.06644],[31.37718,30.06624],[31.37686,30.06616],[31.37587,30.06594],[31.37582,30.06612],[31.37527,30.06599],[31.37488,30.06592],[31.37488,30.06644],[31.37262,30.06883],[31.37229,30.06908],[31.3697,30.06776],[31.36883,30.06607],[31.36835,30.06612],[31.36791,30.06615],[31.36767,30.06598],[31.36672,30.06586],[31.36616,30.0658],[31.36552,30.06574],[31.36492,30.06565],[31.36194,30.065],[31.36185,30.06501],[31.36099,30.06511],[31.36069,30.06526],[31.36024,30.06605],[31.36041,30.06809],[31.36043,30.06837],[31.36093,30.07228],[31.36077,30.0723],[31.36027,30.06791],[31.36007,30.06771],[31.35695,30.06793],[31.35483,30.07097],[31.35468,30.07113],[31.35412,30.07139],[31.35389,30.07127],[31.35233,30.07065],[31.35165,30.07047],[31.35104,30.07034],[31.35056,30.07026],[31.34997,30.0702],[31.34954,30.07015],[31.34915,30.07011],[31.3486,30.07011],[31.34843,30.07148],[31.34838,30.07207],[31.34827,30.0733],[31.34807,30.07328],[31.34818,30.07215],[31.34822,30.07179],[31.34828,30.07111],[31.34841,30.0701],[31.3485,30.06945],[31.34865,30.0683],[31.34867,30.06814]]}},{"type":"Feature","properties":{"name":"Start","marker-color":"#1b1f24"},"geometry":{"type":"Point","coordinates":[31.37862,30.0664]}},{"type":"Feature","properties":{"name":"Hospital","marker-color":"#0e74b8"},"geometry":{"type":"Point","coordinates":[31.34867,30.06814]}}]}
```

## Model results

| Model | Learns from | Tested on | Result |
|---|---|---|---|
| Heat: HistGradientBoosting | 4,932 zone readings from Landsat 8 and 9 | Satellite scenes it hadn't seen | Mean error 0.46 °C, R² 0.91 |
| | | Zones it hadn't seen | Mean error 0.71 °C, R² 0.80 |
| Rain: Ridge regression | 12,480 rows scored by the project's own formula | Events and zones it hadn't seen | Error near zero |

**The rain result needs care.** There are no public street-level flood records for Nasr City, so the rain model learns a score the project calculates itself. Its tiny error means it copies that formula well, not that it predicts real floods.

Full details are in the [heat model card](backend/app/data/nasr_city/heat/models/heat_model_card_v1.md) and the [rain model card](backend/app/data/nasr_city/models/weather_impact_best_model_v2_card.md).

## How it works

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#e2f1fb','primaryTextColor':'#1b1f24','primaryBorderColor':'#0e74b8','lineColor':'#0e74b8','edgeLabelBackground':'#ffffff'}}}%%
flowchart LR
    A[OpenStreetMap roads<br/>and places] --> P[Geospatial pipeline]
    B[Landsat, GHSL,<br/>WorldCover, SRTM] --> P
    P --> M[Risk models<br/>and road weights]
    W[Open-Meteo<br/>live forecast] --> F[FastAPI]
    M --> F
    F --> R[React and MapLibre<br/>dashboard]
```

| Folder | Contents |
| :--- | :--- |
| `backend/app/weather_impact/` | API, routing, risk models and explanations |
| `backend/app/data/nasr_city/` | Processed map layers, trained models and reports |
| `backend/app/tests/` | Backend tests |
| `frontend/` | React dashboard and tests |
| `docs/` | Method, data sources, API guide and demo script |

## Built with

<p align="center">
  <img src="https://img.shields.io/badge/React-0E74B8?style=for-the-badge&logo=react&logoColor=white" alt="React" />
  <img src="https://img.shields.io/badge/MapLibre-0E74B8?style=for-the-badge&logo=maplibre&logoColor=white" alt="MapLibre" />
  <img src="https://img.shields.io/badge/Python-0E74B8?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-0E74B8?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/GeoPandas-0E74B8?style=for-the-badge&logo=geopandas&logoColor=white" alt="GeoPandas" />
  <img src="https://img.shields.io/badge/scikit--learn-0E74B8?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />
  <img src="https://img.shields.io/badge/Vite-0E74B8?style=for-the-badge&logo=vite&logoColor=white" alt="Vite" />
</p>

## Getting started

### Requirements

| Tool | Version |
| :--- | :--- |
| Python | 3.11 |
| Node.js | 24 |

The processed data and trained models are included.

### Installation

```bash
git clone https://github.com/MahmoudNagiubX/Egypt-Smart-City-Digital-Twin.git
cd Egypt-Smart-City-Digital-Twin
python -m venv .venv
source .venv/bin/activate          # Windows: .\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
cd frontend && npm ci && npm run build && cd ..
python -m uvicorn backend.app.main:app --port 8000
```

Open <http://127.0.0.1:8000/> for the dashboard, or <http://127.0.0.1:8000/docs> for the API. The map background and live weather need an internet connection.

<details>
<summary><b>Work on the frontend</b></summary>
<br />

Keep the backend running and start Vite in a second terminal for live reload:

```bash
cd frontend
echo "VITE_API_BASE_URL=http://127.0.0.1:8000/api/weather-impact" > .env.local
npm run dev
```

If the frontend runs on another address, add that address to `CORS_ORIGINS`.

</details>

<details>
<summary><b>Run the tests</b></summary>
<br />

```bash
python -m pytest backend/app/tests
cd frontend && npm test
```

The backend tests rewrite a few saved output files, so run `git status` before you commit.

</details>

## Limitations

- Rain scores are relative estimates. They haven't been checked against real flood reports.
- Heat scores describe ground surface temperature, not the air temperature people feel. Some of the model's weather inputs are simulated.
- It covers Nasr City only.
- There is no public demo at the moment.

## Data sources

| Data | Source |
| :--- | :--- |
| Roads and places | [OpenStreetMap](https://www.openstreetmap.org/copyright) |
| Forecasts and air quality | [Open-Meteo](https://open-meteo.com/) |
| Surface temperature | Landsat 8 and 9 |
| Built-up area | GHSL |
| Land cover | ESA WorldCover |
| Population | WorldPop |
| Elevation | SRTM |

---

<p align="center">
  Built by <a href="https://github.com/MahmoudNagiubX"><b>Mahmoud Nagiub</b></a>, Software Engineering student at the Egyptian Chinese University
  <br />
  <a href="https://github.com/MahmoudNagiubX">GitHub</a> &nbsp;•&nbsp; <a href="https://www.linkedin.com/in/mahmoudnagiubb/">LinkedIn</a> &nbsp;•&nbsp; <a href="#top">Back to top</a>
</p>
