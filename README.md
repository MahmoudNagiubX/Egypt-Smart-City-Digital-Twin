<div align="center">

<img src="docs/images/banner.webp" alt="Geo Weather: rain and heat risk across Nasr City on one live map" width="100%" />

# Geo Weather

**A map dashboard that shows how rain and heat could affect Nasr City, Cairo, and suggests safer emergency routes.**

[![CI](https://github.com/MahmoudNagiubX/Egypt-Smart-City-Digital-Twin/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/MahmoudNagiubX/Egypt-Smart-City-Digital-Twin/actions/workflows/ci.yml)

<img src="https://img.shields.io/badge/React-0E74B8?style=for-the-badge&logo=react&logoColor=white" alt="React" />
<img src="https://img.shields.io/badge/MapLibre-0E74B8?style=for-the-badge&logo=maplibre&logoColor=white" alt="MapLibre" />
<img src="https://img.shields.io/badge/FastAPI-0E74B8?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
<img src="https://img.shields.io/badge/GeoPandas-0E74B8?style=for-the-badge&logo=geopandas&logoColor=white" alt="GeoPandas" />
<img src="https://img.shields.io/badge/scikit--learn-0E74B8?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="scikit-learn" />

[Screenshots](#screenshots) · [Features](#features) · [Models](#models-and-results) · [Architecture](#architecture) · [Run it](#run-it-locally) · [Limitations](#limitations)

</div>

> **Decision-support prototype.** It estimates relative risk for study and planning. It is not an official weather warning or an emergency dispatch system.

## Overview

A weather app tells you the temperature. Geo Weather divides Nasr City into 411 map zones and asks which ones are more exposed when it rains or gets hot, why, and which route avoids the worst of it. It combines open maps, live forecasts and satellite temperature data.

## Screenshots

| Heat risk | Rain risk |
|---|---|
| ![Heat map of Nasr City with the map controls open](docs/images/geoweather-heat-dashboard.webp) | ![Rain risk layer with the seven day forecast and air quality](docs/images/geoweather-rain-dashboard.webp) |

<p align="center"><img src="docs/images/geoweather-landing-page.webp" alt="Geo Weather landing page" width="70%" /></p>

## Features

- **Live conditions.** Current weather, a seven day forecast and air quality from Open-Meteo, with a saved copy for when the service is unavailable.
- **Rain risk.** A score for every zone, built from rainfall, terrain, roads and built-up area.
- **Heat risk.** How much hotter or cooler each zone's surface is than the rest of the area, learned from Landsat images.
- **Safer routes.** Compares a normal emergency route with one that avoids higher-risk roads.
- **Explanations.** Click a zone or a route to see what drives its score.
- **Search.** Find streets, places and zones on the map.

## Models and results

| Model | Learns from | Tested on | Result |
|---|---|---|---|
| Heat: HistGradientBoosting | 4,932 zone readings from Landsat 8 and 9 | Satellite scenes it hadn't seen | Mean error 0.46 °C, R² 0.91 |
| | | Zones it hadn't seen | Mean error 0.71 °C, R² 0.80 |
| Rain: Ridge regression | 12,480 rows scored by the project's own formula | Events and zones it hadn't seen | Error near zero |

**The rain result needs care.** There are no public street-level flood records for Nasr City, so the rain model learns a score the project calculates itself. Its tiny error means it copies that formula well, not that it predicts real floods.

Full details are in the [heat model card](backend/app/data/nasr_city/heat/models/heat_model_card_v1.md) and the [rain model card](backend/app/data/nasr_city/models/weather_impact_best_model_v2_card.md).

## Architecture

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

```text
backend/app/weather_impact/   API, routing, risk models and explanations
backend/app/data/nasr_city/   Processed map layers, trained models and reports
backend/app/tests/            Backend tests
frontend/                     React dashboard and tests
docs/                         Method, data sources, API guide and demo script
```

## Run it locally

You need Python 3.11 and Node.js 24. The processed data and trained models are included.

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

To work on the frontend with live reload, keep the backend running and start Vite in a second terminal:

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

Roads and places come from [OpenStreetMap](https://www.openstreetmap.org/copyright), forecasts from [Open-Meteo](https://open-meteo.com/), surface temperature from Landsat 8 and 9, built-up area from GHSL, land cover from ESA WorldCover, population from WorldPop, and elevation from SRTM.

## Author

[Mahmoud Nagiub](https://github.com/MahmoudNagiubX), Software Engineering student at the Egyptian Chinese University.
