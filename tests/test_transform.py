import pandas as pd
from pipeline.transform import build_city_id, build_weather_id, build_weather_dataframe



def test_city_id_is_deterministic():
    assert build_city_id("London") == build_city_id("London")


def test_city_id_differs_per_city():  # step 15
    assert build_city_id("London") != build_city_id("Paris")



def test_weather_id_deterministic_for_same_city_and_hour():
    ts = pd.Timestamp("2024-01-01T10:00:00Z")
    assert build_weather_id(123, ts) == build_weather_id(123, ts)


def test_weather_id_differs_for_different_hour():  # step 16
    city_id = 123
    ts1 = pd.Timestamp("2024-01-01T10:00:00Z")
    ts2 = pd.Timestamp("2024-01-01T11:00:00Z")
    assert build_weather_id(city_id, ts1) != build_weather_id(city_id, ts2)



def test_is_forecast_flag_based_on_current_time():
    raw = {
        "hourly": {
            "time": ["2000-01-01T00:00", "2999-01-01T00:00"],
            "temperature_2m": [10.0, 15.0],
        }
    }
    df = build_weather_dataframe(city_id=1, raw_response=raw)
    assert df.iloc[0]["is_forecast"] == False
    assert df.iloc[1]["is_forecast"] == True