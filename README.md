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

### Work on the frontend

Keep the backend running and start Vite in a second terminal for live reload:

```bash
cd frontend
echo "VITE_API_BASE_URL=http://127.0.0.1:8000/api/weather-impact" > .env.local
npm run dev
```

If the frontend runs on another address, add that address to `CORS_ORIGINS`.

### Run the tests

```bash
python -m pytest backend/app/tests
cd frontend && npm test
```

The backend tests rewrite a few saved output files, so run `git status` before you commit.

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
