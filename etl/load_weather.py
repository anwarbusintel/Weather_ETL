import json
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text

from config import DB_URI, PROCESSED_DIR, RAW_DIR


def get_latest_raw_file() -> Path:
    files = sorted(RAW_DIR.glob("weather_raw_*.json"))
    if not files:
        raise FileNotFoundError("No raw files found. Run extract_weather.py first.")
    return files[-1]


def load_raw(engine) -> None:
    raw_file = get_latest_raw_file()
    with open(raw_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    metadata = data["metadata"]
    payload = data["payload"]

    insert_sql = text(
        """
        INSERT INTO raw.raw_weather_api
        (city_name, country_code, latitude, longitude, start_date, end_date, payload)
        VALUES
        (:city_name, :country_code, :latitude, :longitude, :start_date, :end_date, CAST(:payload AS JSONB))
        """
    )

    with engine.begin() as conn:
        conn.execute(
            insert_sql,
            {
                "city_name": metadata["city_name"],
                "country_code": metadata["country_code"],
                "latitude": metadata["latitude"],
                "longitude": metadata["longitude"],
                "start_date": metadata["start_date"],
                "end_date": metadata["end_date"],
                "payload": json.dumps(payload),
            },
        )


def load_clean(engine) -> None:
    csv_path = PROCESSED_DIR / "weather_daily_clean.csv"
    if not csv_path.exists():
        raise FileNotFoundError("Processed CSV not found. Run transform_weather.py first.")

    df = pd.read_csv(csv_path)

    with engine.begin() as conn:
        conn.execute(text("TRUNCATE TABLE raw.weather_daily_clean"))
    df.to_sql("weather_daily_clean", engine, schema="raw", if_exists="append", index=False)


def main() -> None:
    engine = create_engine(DB_URI)
    load_raw(engine)
    load_clean(engine)
    print("Loaded raw and clean data into PostgreSQL")


if __name__ == "__main__":
    main()
