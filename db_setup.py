import psycopg2
from config import DB_CONFIG, RAW_TABLE_NAME


CREATE_TABLE_SQL = f"""
CREATE TABLE IF NOT EXISTS {RAW_TABLE_NAME} (
    id SERIAL,
    ticker TEXT NOT NULL,
    expiration DATE NOT NULL,
    option_type TEXT NOT NULL,
    strike NUMERIC,
    lastPrice NUMERIC,
    bid NUMERIC,
    ask NUMERIC,
    volume NUMERIC,
    openInterest NUMERIC,
    impliedVolatility NUMERIC,
    spot_price NUMERIC,
    fetched_at TIMESTAMPTZ NOT NULL,
    PRIMARY KEY (id, fetched_at)
);
"""

CREATE_HYPERTABLE_SQL = f"""
SELECT create_hypertable('{RAW_TABLE_NAME}', 'fetched_at', if_not_exists => TRUE);
"""

CREATE_UNIQUE_INDEX_SQL = f"""
CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_option_row
ON {RAW_TABLE_NAME} (ticker, expiration, option_type, strike, fetched_at);
"""


def setup_database():
    conn = psycopg2.connect(**DB_CONFIG)
    conn.autocommit = True
    cursor = conn.cursor()

    print("[INFO] Creating table if not exists...")
    cursor.execute(CREATE_TABLE_SQL)

    print("[INFO] Enabling TimescaleDB hypertable...")
    try:
        cursor.execute(CREATE_HYPERTABLE_SQL)
    except Exception as e:
        print(f"[WARN] Hypertable creation skipped or already exists: {e}")

    print("[INFO] Creating unique index for deduplication...")
    cursor.execute(CREATE_UNIQUE_INDEX_SQL)

    cursor.close()
    conn.close()
    print("[INFO] Database setup complete.")


if __name__ == "__main__":
    setup_database()
