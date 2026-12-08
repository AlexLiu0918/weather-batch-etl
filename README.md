# Weather Batch ETL (Open-Meteo + Parquet)

European city weather APIs → bronze/silver Parquet → gold analytics, with data quality gates.

## Folder structure

```text
weather-batch-etl/
├── dags/
│   └── weather_batch_etl.py     # Airflow DAG wrapper
├── pipeline/
│   ├── extract.py               # Open-Meteo + country metadata
│   ├── transform.py             # city/weather IDs, forecast flag
│   ├── load.py                  # upsert Parquet
│   ├── quality.py               # DQ gate
│   └── analytics.py             # gold marts
├── tests/
├── data/                        # cities + weather parquet, gold/
└── logs/                        # dq_report.json
```

## DAG graph

```text
start
  └─ ingest_transform_load
       └─ data_quality_checks
            └─ build_gold
                 └─ end
```

## What the pipeline does

1. **Extract** – hourly temperatures for London, Paris, Berlin, Madrid, Rome from Open-Meteo; country names from countries.dev
2. **Transform** – stable `city_id` / `weather_id`, UTC timestamps, `is_forecast` flag
3. **Load** – upsert weather on `(city_id, timestamp_utc)` so reruns refresh forecasts without duplicating history
4. **DQ checks** – uniqueness, null temperatures, physical range, FK to cities
5. **Gold** – `daily_city_temps` and `country_snapshot`

## Quick start

```bash
pip install -r requirements.txt
python -m pipeline.run
pytest
```

Gold tables land in `data/gold/`. The latest DQ report is `logs/dq_report.json`.
