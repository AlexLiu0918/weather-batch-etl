from __future__ import annotations

import pandas as pd


def build_gold_tables(cities_df: pd.DataFrame, weather_df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    joined = weather_df.merge(cities_df, on="city_id", how="left")
    joined["date_utc"] = pd.to_datetime(joined["timestamp_utc"], utc=True).dt.floor("D")

    daily_city_temps = (
        joined.groupby(["city_id", "city_name", "country_code", "date_utc", "is_forecast"], as_index=False)
        .agg(
            avg_temp_c=("temperature_celsius", "mean"),
            min_temp_c=("temperature_celsius", "min"),
            max_temp_c=("temperature_celsius", "max"),
            hours=("temperature_celsius", "size"),
        )
    )

    country_snapshot = (
        joined.loc[~joined["is_forecast"]]
        .groupby(["country_code", "country_name"], as_index=False)
        .agg(
            avg_temp_c=("temperature_celsius", "mean"),
            city_count=("city_id", "nunique"),
        )
    )

    return {
        "daily_city_temps": daily_city_temps,
        "country_snapshot": country_snapshot,
    }
