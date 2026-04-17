import json
from datetime import datetime
from pathlib import Path

import requests

from config import CITY_NAME, COUNTRY_CODE, END_DATE, RAW_DIR, START_DATE

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://archive-api.open-meteo.com/v1/archive"

DAILY_VARS = [
    "temperature_2m_max",
    "temperature_2m_min",
    "temperature_2m_mean",
    "precipitation_sum",
    "rain_sum",
    "snowfall_sum",
    "precipitation_hours",
    "wind_speed_10m_max",
]


def get_coordinates(city_name: str, country_code: str) -> dict:
    response = requests.get(
        GEOCODE_URL,
        params={"name": city_name, "count": 1, "language": "en", "format": "json", "countryCode": country_code},
        timeout=30,
    )
    response.raise_for_status()
    data = response.json()
    results = data.get("results", [])
    if not results:
        raise ValueError(f"No geocoding result found for {city_name}, {country_code}")
    return results[0]


def extract_weather() -> Path:
    geo = get_coordinates(CITY_NAME, COUNTRY_CODE)
    lat = geo["latitude"]
    lon = geo["longitude"]

    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": lat,
            "longitude": lon,
            "start_date": START_DATE,
            "end_date": END_DATE,
            "daily": ",".join(DAILY_VARS),
            "timezone": "auto",
        },
        timeout=60,
    )
    response.raise_for_status()
    payload = response.json()

    output = {
        "metadata": {
            "city_name": geo.get("name", CITY_NAME),
            "country_code": geo.get("country_code", COUNTRY_CODE),
            "latitude": lat,
            "longitude": lon,
            "start_date": START_DATE,
            "end_date": END_DATE,
            "extracted_at": datetime.utcnow().isoformat(),
        },
        "payload": payload,
    }

    ts = datetime.utcnow().strftime("%Y%m%dT%H%M%S")
    file_path = RAW_DIR / f"weather_raw_{CITY_NAME.lower()}_{ts}.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print(f"Saved raw file to {file_path}")
    return file_path


if __name__ == "__main__":
    extract_weather()
