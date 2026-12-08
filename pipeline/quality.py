from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


def run_quality_checks(
    cities_df: pd.DataFrame,
    weather_df: pd.DataFrame,
    report_path: str,
) -> dict:
    failures: list[str] = []

    if cities_df["city_id"].duplicated().any():
        failures.append("cities.city_id is not unique")
    if weather_df["weather_id"].duplicated().any():
        failures.append("weather.weather_id is not unique")
    if weather_df["temperature_celsius"].isna().any():
        failures.append("weather.temperature_celsius contains nulls")
    if weather_df.empty:
        failures.append("weather table is empty")
    else:
        temps = weather_df["temperature_celsius"]
        if (temps < -80).any() or (temps > 60).any():
            failures.append("temperature_celsius outside physical range [-80, 60]")

        orphan = ~weather_df["city_id"].isin(cities_df["city_id"])
        if orphan.any():
            failures.append("weather rows reference missing city_id")

    report = {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "city_rows": int(len(cities_df)),
        "weather_rows": int(len(weather_df)),
        "null_temp_rate": float(weather_df["temperature_celsius"].isna().mean())
        if not weather_df.empty
        else 1.0,
        "passed": not failures,
        "failures": failures,
    }

    path = Path(report_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    if failures:
        raise ValueError("Data quality checks failed: " + "; ".join(failures))
    return report
