import os
import pandas as pd

WEATHER_COLUMNS = [
    "weather_id",
    "city_id",
    "timestamp_utc",
    "is_forecast",
    "temperature_celsius",
]


def upsert_weather(new_df: pd.DataFrame, path: str) -> pd.DataFrame:
    if os.path.exists(path):
        existing_df = pd.read_parquet(path)
        key_cols = ["city_id", "timestamp_utc"]

        existing_df = existing_df.set_index(key_cols)
        new_df_indexed = new_df.set_index(key_cols)

        existing_df = existing_df[~existing_df.index.isin(new_df_indexed.index)]
        combined = pd.concat([existing_df, new_df_indexed]).reset_index()
    else:
        combined = new_df

    combined = combined.sort_values(["city_id", "timestamp_utc"]).reset_index(drop=True)
    combined = combined[WEATHER_COLUMNS]
    combined.to_parquet(path, index=False)
    return combined


def save_cities(df: pd.DataFrame, path: str) -> None:
    df.to_parquet(path, index=False)