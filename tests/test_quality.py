import pandas as pd
import pytest

from pipeline.quality import run_quality_checks


def _cities():
    return pd.DataFrame(
        [{"city_id": 1, "city_name": "London", "country_code": "GB"}]
    )


def _weather(**overrides):
    row = {
        "weather_id": 1,
        "city_id": 1,
        "timestamp_utc": pd.Timestamp("2024-01-01T10:00:00Z"),
        "is_forecast": False,
        "temperature_celsius": 8.0,
    }
    row.update(overrides)
    return pd.DataFrame([row])


def test_quality_passes(tmp_path):
    report = run_quality_checks(_cities(), _weather(), str(tmp_path / "dq.json"))
    assert report["passed"] is True


def test_quality_rejects_null_temp(tmp_path):
    with pytest.raises(ValueError, match="nulls"):
        run_quality_checks(
            _cities(),
            _weather(temperature_celsius=None),
            str(tmp_path / "dq.json"),
        )
