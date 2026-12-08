import requests
from pipeline import config



def parse_country_metadata(payload, country_code: str) -> dict:
    """Accept v3 nested names and the flat name string the current API returns."""
    data = payload[0] if isinstance(payload, list) else payload

    if not isinstance(data, dict) or "name" not in data or "population" not in data:
        raise ValueError(
            f"Unexpected response for country code {country_code!r}: {data}"
        )

    name = data["name"]
    if isinstance(name, dict):
        country_name = name.get("common") or name.get("official")
    elif isinstance(name, str):
        country_name = name
    else:
        country_name = None

    if not country_name:
        raise ValueError(
            f"Unexpected response for country code {country_code!r}: {data}"
        )

    return {
        "country_code": country_code,
        "country_name": country_name,
        "country_population": int(data["population"]),
    }


def fetch_country_metadata(country_code: str) -> dict:
    url = config.REST_COUNTRIES_URL.format(code=country_code)
    resp = requests.get(url, timeout=30)
    resp.raise_for_status()
    return parse_country_metadata(resp.json(), country_code)

def fetch_hourly_weather(lat: float, lon: float) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m",
        "past_days": config.HISTORICAL_DAYS_BACK,
        "forecast_days": config.FORECAST_DAYS_AHEAD,
        "timezone": "UTC",
    }
    resp = requests.get(config.OPEN_METEO_URL, params=params, timeout=10)
    resp.raise_for_status()
    return resp.json()