import os

import pandas as pd

from pipeline import analytics, config, extract, load, quality, transform


def main():
    os.makedirs(config.DATA_DIR, exist_ok=True)
    os.makedirs("logs", exist_ok=True)

    country_meta_by_code = {}
    for city in config.CITIES:
        code = city["country_code"]
        if code not in country_meta_by_code:
            country_meta_by_code[code] = extract.fetch_country_metadata(code)

    cities_df = transform.build_cities_dataframe(config.CITIES, country_meta_by_code)
    load.save_cities(cities_df, config.CITIES_PARQUET)

    weather_frames = []
    for city in config.CITIES:
        city_id = transform.build_city_id(city["city_name"])
        raw = extract.fetch_hourly_weather(city["lat"], city["lon"])
        weather_frames.append(transform.build_weather_dataframe(city_id, raw))

    new_weather_df = pd.concat(weather_frames, ignore_index=True)
    weather_df = load.upsert_weather(new_weather_df, config.WEATHER_PARQUET)

    quality.run_quality_checks(cities_df, weather_df, "logs/dq_report.json")

    gold = analytics.build_gold_tables(cities_df, weather_df)
    gold_dir = os.path.join(config.DATA_DIR, "gold")
    os.makedirs(gold_dir, exist_ok=True)
    for name, table in gold.items():
        table.to_parquet(os.path.join(gold_dir, f"{name}.parquet"), index=False)

    print(
        f"Wrote {len(cities_df)} cities, {len(weather_df)} weather rows, "
        f"and {len(gold)} gold tables."
    )


if __name__ == "__main__":
    main()
