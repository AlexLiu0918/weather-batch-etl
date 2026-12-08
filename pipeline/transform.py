import hashlib
import pandas as pd
from datetime import timezone


def build_city_id(city_name: str) -> int:
    digest = hashlib.sha256(city_name.encode("utf-8")).hexdigest()
    return int(digest[:8], 16)



def build_weather_id(city_id: int, timestamp_utc: pd.Timestamp) -> int:
    key = f"{city_id}_{timestamp_utc.isoformat()}"
    digest = hashlib.sha256(key.encode("utf-8")).hexdigest()
    return int(digest[:12], 16)



def build_cities_dataframe(cities_cfg: list, country_meta_by_code: dict) -> pd.DataFrame:
    rows = []
    for city in cities_cfg:
        meta = country_meta_by_code[city["country_code"]]
        rows.append({
            "city_id": build_city_id(city["city_name"]),
            "city_name": city["city_name"],
            "country_code": city["country_code"],
            "country_name": meta["country_name"],
            "country_population": meta["country_population"],
        })
    return pd.DataFrame(rows)



def build_weather_dataframe(city_id: int, raw_response: dict) -> pd.DataFrame:
    hourly = raw_response["hourly"]
    times = pd.to_datetime(hourly["time"], utc=True)
    temps = hourly["temperature_2m"]

    now = pd.Timestamp.now(tz=timezone.utc)

    df = pd.DataFrame({
        "city_id": city_id,
        "timestamp_utc": times,
        "temperature_celsius": temps,
    })

    df["is_forecast"] = df["timestamp_utc"] > now
    df["weather_id"] = df.apply(
        lambda r: build_weather_id(r["city_id"], r["timestamp_utc"]), axis=1
    )

    return df[["weather_id", "city_id", "timestamp_utc", "is_forecast", "temperature_celsius"]]