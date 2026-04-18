import json
from pathlib import Path

import pandas as pd

from config import PROCESSED_DIR, RAW_DIR


def get_latest_raw_file() -> Path:
    files = sorted(RAW_DIR.glob("weather_raw_*.json"))
    if not files:
        raise FileNotFoundError("No raw files found. Run extract_weather.py first.")
    return files[-1]


def transform_weather() -> str:
    raw_file = get_latest_raw_file()
    with open(raw_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    metadata = data["metadata"]
    daily = data["payload"]["daily"]

    df = pd.DataFrame(daily)
    df = df.rename(columns={"time": "weather_date"})
    df["weather_date"] = pd.to_datetime(df["weather_date"]).dt.date
    df["city_name"] = metadata["city_name"]
    df["country_code"] = metadata["country_code"]
    df["latitude"] = metadata["latitude"]
    df["longitude"] = metadata["longitude"]

    ordered_cols = [
        "weather_date",
        "city_name",
        "country_code",
        "latitude",
        "longitude",
        "temperature_2m_max",
        "temperature_2m_min",
        "temperature_2m_mean",
        "precipitation_sum",
        "rain_sum",
        "snowfall_sum",
        "precipitation_hours",
        "wind_speed_10m_max",
    ]
    df = df[ordered_cols].sort_values("weather_date")

    output_file = PROCESSED_DIR / "weather_daily_clean.csv"
    df.to_csv(output_file, index=False)
    print(f"Saved transformed file to {output_file}")
    return str(output_file)


if __name__ == "__main__":
    transform_weather()