select
    md5(s.city_name || '-' || coalesce(s.country_code, '') || '-' || s.latitude::text || '-' || s.longitude::text) as location_id,
    s.weather_date,
    s.temperature_2m_max,
    s.temperature_2m_min,
    s.temperature_2m_mean,
    s.precipitation_sum,
    s.rain_sum,
    s.snowfall_sum,
    s.precipitation_hours,
    s.wind_speed_10m_max
from {{ ref('stg_weather_daily') }} s
