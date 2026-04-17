select distinct
    md5(city_name || '-' || coalesce(country_code, '') || '-' || latitude::text || '-' || longitude::text) as location_id,
    city_name,
    country_code,
    latitude,
    longitude
from {{ ref('stg_weather_daily') }}
