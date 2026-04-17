select
    cast(weather_date as date) as weather_date,
    city_name,
    country_code,
    cast(latitude as numeric) as latitude,
    cast(longitude as numeric) as longitude,
    cast(temperature_2m_max as double precision) as temperature_2m_max,
    cast(temperature_2m_min as double precision) as temperature_2m_min,
    cast(temperature_2m_mean as double precision) as temperature_2m_mean,
    cast(precipitation_sum as double precision) as precipitation_sum,
    cast(rain_sum as double precision) as rain_sum,
    cast(snowfall_sum as double precision) as snowfall_sum,
    cast(precipitation_hours as double precision) as precipitation_hours,
    cast(wind_speed_10m_max as double precision) as wind_speed_10m_max
from raw.weather_daily_clean
