import pandas as pd
from pipeline.load import upsert_weather



def test_upsert_replaces_existing_rows_for_same_key(tmp_path):
    path = tmp_path / "weather.parquet"

    first_run = pd.DataFrame([
        {"weather_id": 1, "city_id": 1, "timestamp_utc": pd.Timestamp("2024-01-01T10:00:00Z"),
         "is_forecast": True, "temperature_celsius": 5.0},
    ])
    first_run.to_parquet(path, index=False)

    second_run = pd.DataFrame([
        {"weather_id": 1, "city_id": 1, "timestamp_utc": pd.Timestamp("2024-01-01T10:00:00Z"),
         "is_forecast": False, "temperature_celsius": 6.2},
    ])

    result = upsert_weather(second_run, str(path))

    assert len(result) == 1
    assert result.iloc[0]["temperature_celsius"] == 6.2
    assert result.iloc[0]["is_forecast"] == False



def test_upsert_keeps_weather_column_order(tmp_path):
    path = tmp_path / "weather.parquet"
    row = {
        "weather_id": 1,
        "city_id": 1,
        "timestamp_utc": pd.Timestamp("2024-01-01T10:00:00Z"),
        "is_forecast": True,
        "temperature_celsius": 5.0,
    }
    pd.DataFrame([row]).to_parquet(path, index=False)

    result = upsert_weather(pd.DataFrame([row]), str(path))

    assert list(result.columns) == [
        "weather_id",
        "city_id",
        "timestamp_utc",
        "is_forecast",
        "temperature_celsius",
    ]


def test_upsert_appends_new_rows_without_duplicating(tmp_path):
    path = tmp_path / "weather.parquet"

    first_run = pd.DataFrame([
        {"weather_id": 1, "city_id": 1, "timestamp_utc": pd.Timestamp("2024-01-01T10:00:00Z"),
         "is_forecast": True, "temperature_celsius": 5.0},
    ])
    first_run.to_parquet(path, index=False)

    second_run = pd.DataFrame([
        {"weather_id": 2, "city_id": 1, "timestamp_utc": pd.Timestamp("2024-01-01T11:00:00Z"),
         "is_forecast": True, "temperature_celsius": 7.0},
    ])

    result = upsert_weather(second_run, str(path))

    assert len(result) == 2