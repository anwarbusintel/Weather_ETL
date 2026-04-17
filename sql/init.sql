CREATE USER airflow WITH PASSWORD 'airflow';
CREATE DATABASE airflow OWNER airflow;
\connect weather_db;

CREATE SCHEMA IF NOT EXISTS raw;
CREATE SCHEMA IF NOT EXISTS analytics;

CREATE TABLE IF NOT EXISTS raw.raw_weather_api (
    id SERIAL PRIMARY KEY,
    city_name TEXT NOT NULL,
    country_code TEXT,
    latitude NUMERIC,
    longitude NUMERIC,
    start_date DATE,
    end_date DATE,
    extracted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    payload JSONB NOT NULL
);

CREATE TABLE IF NOT EXISTS raw.weather_daily_clean (
    weather_date DATE NOT NULL,
    city_name TEXT NOT NULL,
    country_code TEXT,
    latitude NUMERIC,
    longitude NUMERIC,
    temperature_2m_max DOUBLE PRECISION,
    temperature_2m_min DOUBLE PRECISION,
    temperature_2m_mean DOUBLE PRECISION,
    precipitation_sum DOUBLE PRECISION,
    rain_sum DOUBLE PRECISION,
    snowfall_sum DOUBLE PRECISION,
    precipitation_hours DOUBLE PRECISION,
    wind_speed_10m_max DOUBLE PRECISION,
    etl_loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
