import pandas as pd

from pipeline.analytics import build_gold_tables


def test_gold_tables_group_by_city_and_day():
    cities = pd.DataFrame(
        [
            {
                "city_id": 1,
                "city_name": "London",
                "country_code": "GB",
                "country_name": "United Kingdom",
            }
        ]
    )
    weather = pd.DataFrame(
        [
            {
                "weather_id": 1,
                "city_id": 1,
                "timestamp_utc": pd.Timestamp("2024-01-01T10:00:00Z"),
                "is_forecast": False,
                "temperature_celsius": 4.0,
            },
            {
                "weather_id": 2,
                "city_id": 1,
                "timestamp_utc": pd.Timestamp("2024-01-01T11:00:00Z"),
                "is_forecast": False,
                "temperature_celsius": 6.0,
            },
        ]
    )

    gold = build_gold_tables(cities, weather)
    daily = gold["daily_city_temps"]
    assert len(daily) == 1
    assert daily.iloc[0]["avg_temp_c"] == 5.0
    assert gold["country_snapshot"].iloc[0]["avg_temp_c"] == 5.0
