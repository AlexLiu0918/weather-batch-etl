CITIES = [
    {"city_name": "London", "country_code": "GB", "lat": 51.5074, "lon": -0.1278},
    {"city_name": "Paris", "country_code": "FR", "lat": 48.8566, "lon": 2.3522},
    {"city_name": "Berlin", "country_code": "DE", "lat": 52.5200, "lon": 13.4050},
    {"city_name": "Madrid", "country_code": "ES", "lat": 40.4168, "lon": -3.7038},
    {"city_name": "Rome", "country_code": "IT", "lat": 41.9028, "lon": 12.4964},
]

# restcountries.com v3.1 now returns only a deprecation error, and v5 requires
# an API key. countries.dev exposes the same alpha-code lookup (name, population).
REST_COUNTRIES_URL = "https://countries.dev/alpha/{code}?fields=name,population"
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"

HISTORICAL_DAYS_BACK = 2
FORECAST_DAYS_AHEAD = 7

DATA_DIR = "data"
CITIES_PARQUET = f"{DATA_DIR}/cities.parquet"
WEATHER_PARQUET = f"{DATA_DIR}/weather.parquet"