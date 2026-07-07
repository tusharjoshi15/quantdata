import psycopg2
from config import DB_CONFIG, FEATURES_TABLE_NAME


CREATE_FEATURES_TABLE_SQL = f"""
CREATE TABLE IF NOT EXISTS {FEATURES_TABLE_NAME} (
    id SERIAL,
    ticker TEXT NOT NULL,
    expiration DATE NOT NULL,
    total_GEX NUMERIC,
    total_DEX NUMERIC,
    total_VEX NUMERIC,
    spot_price NUMERIC,
    fetched_at TIMESTAMPTZ NOT NULL,
    PRIMARY KEY (id, fetched_at)
);
"""

CREATE_UNIQUE_INDEX_SQL = f"""
CREATE UNIQUE INDEX IF NOT EXISTS idx_unique_feature_row
ON {FEATURES_TABLE_NAME} (ticker, expiration, fetched_at);
"""


def setup_features_database():
    conn = psycopg2.connect(**DB_CONFIG)
    conn.autocommit = True
    cursor = conn.cursor()

    print("[INFO] Creating features table if not exists...")
    cursor.execute(CREATE_FEATURES_TABLE_SQL)

    print("[INFO] Creating unique index for deduplication...")
    cursor.execute(CREATE_UNIQUE_INDEX_SQL)

    cursor.close()
    conn.close()
    print("[INFO] Features database setup complete.")


if __name__ == "__main__":
    setup_features_database()
