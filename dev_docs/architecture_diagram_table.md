# Overall Architecture — Draw.io Reference Table

Coordinate system: mirrors draw.io canvas (x increases right, y increases down).
Grid spacing: 160px horizontal, 120px vertical (adjust freely once in draw.io).

Shape legend:
- Rectangle = Process/Service
- Cylinder = Database/Storage
- Diamond = Decision point
- Parallelogram = External Input/Output (API, User)
- Rounded Rectangle = Scheduled Job

| Box ID | Label                         | Type              | X   | Y   | Notes                                  |
|--------|-------------------------------|-------------------|-----|-----|-----------------------------------------|
| B1     | QuantData API                 | Parallelogram     | 100 | 100 | External data source                    |
| B2     | Scheduled Poller              | Rounded Rectangle | 100 | 240 | Cron/Airflow job, respects rate limit   |
| B3     | Validation & Error Handling   | Diamond           | 100 | 380 | Checks response integrity               |
| B4     | Retry/Failure Queue           | Rectangle         | 320 | 380 | Redis-based, only on validation failure |
| B5     | Data Normalization            | Rectangle         | 100 | 520 | JSON → structured format                |
| B6     | TimescaleDB (Storage)         | Cylinder          | 100 | 660 | Time-series historical + live data      |
| B7     | Feature Engineering           | Rectangle         | 100 | 800 | Rolling windows, GEX/DEX deltas, ratios |
| B8     | Business Rules / Labeling     | Rectangle         | 320 | 800 | Custom rules layer (to be added later)  |
| B9     | Model Training (XGBoost/LGBM) | Rectangle         | 100 | 940 | Scheduled retraining job                |
| B10    | Model Calibration             | Rectangle         | 320 | 940 | Platt scaling / isotonic regression     |
| B11    | Backtesting & Validation      | Rectangle         | 540 | 940 | Walk-forward validation                 |
| B12    | Inference/Serving API         | Rectangle         | 100 | 1080| FastAPI, local on Mac Mini              |
| B13    | Monitoring & Logging          | Rectangle         | 320 | 1080| Grafana / logs                          |
| B14    | Dashboard/UI                  | Rectangle         | 100 | 1220| Displays signal + confidence            |

## Connections (Arrows)

| From | To  | Label                          |
|------|-----|--------------------------------|
| B1   | B2  | API calls (240/min limit)      |
| B2   | B3  | Raw response                   |
| B3   | B4  | On failure → retry             |
| B4   | B2  | Retry attempt                  |
| B3   | B5  | On success → normalize         |
| B5   | B6  | Write structured data          |
| B6   | B7  | Read historical + live data    |
| B7   | B9  | Feature set                    |
| B8   | B9  | Custom labels/rules applied    |
| B9   | B10 | Raw model output                |
| B10  | B11 | Calibrated probabilities        |
| B11  | B9  | Feedback loop (retrain trigger) |
| B9   | B12 | Deployed model                  |
| B12  | B14 | Signal + confidence             |
| B2   | B13 | Logs                             |
| B9   | B13 | Training logs/metrics            |
| B12  | B13 | Inference logs                   |

## Notes
- This is Stage-1-through-full-pipeline overview. We'll zoom into Stage 1 (B1-B6) separately in detail next.
- Adjust X/Y spacing once pasted into draw.io based on readability.
- Colors/icons can be added later — this table focuses on structure and flow only.
