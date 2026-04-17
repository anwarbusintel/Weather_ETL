# Weather ETL Portfolio Project

End-to-end ETL pipeline using a public API.

## Stack
- Python
- Apache Airflow
- PostgreSQL
- dbt
- Docker Compose

## Public dataset
This project uses the Open-Meteo APIs:
- Historical Weather API: https://open-meteo.com/en/docs/historical-weather-api
- Geocoding API: https://open-meteo.com/en/docs/geocoding-api

No API key is required for basic usage.

## What it does
1. Pulls city coordinates from the Open-Meteo Geocoding API
2. Pulls daily historical weather from the Open-Meteo Historical Weather API
3. Stores the raw JSON response in `data/raw/`
4. Cleans and flattens the data into CSV in `data/processed/`
5. Loads raw and cleaned data into PostgreSQL
6. Runs dbt models to build analytics-ready marts

## Project structure
```text
weather_etl_repo/
├── airflow/
│   └── dags/
├── dbt/
│   └── weather_etl/
├── etl/
├── sql/
├── data/
├── docker-compose.yml
└── requirements.txt
```

## Quick start
```bash
cp .env.example .env
docker compose up --build airflow-init
docker compose up --build
```

Airflow UI: http://localhost:8080
- username: airflow
- password: airflow

Trigger DAG: `weather_etl_pipeline`

## Local ETL only
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python etl/extract_weather.py
python etl/transform_weather.py
python etl/load_weather.py
```

## dbt
```bash
cd dbt/weather_etl
cp profiles.yml ~/.dbt/profiles.yml
/dbt deps  # optional if you add packages later
/dbt run
/dbt test
```

## Warehouse layers
- `raw.raw_weather_api`: raw API payloads
- `raw.weather_daily_clean`: cleaned daily weather rows
- `analytics.dim_location`: city/location dimension
- `analytics.fct_daily_weather`: daily weather fact table
