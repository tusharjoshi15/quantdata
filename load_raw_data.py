import psycopg2
import pandas as pd
from config import DB_CONFIG, RAW_TABLE_NAME


def load_latest_raw_data(ticker=None):
    """
    Loads the most recent batch of raw options data from the database.
    If ticker is specified, filters to that ticker only.
    """
    conn = psycopg2.connect(**DB_CONFIG)

    query = f"SELECT * FROM {RAW_TABLE_NAME}"
    if ticker:
        query += f" WHERE ticker = '{ticker}'"
    query += " ORDER BY fetched_at DESC;"

    df = pd.read_sql(query, conn)
    conn.close()

    return df


if __name__ == "__main__":
    df = load_latest_raw_data()
    print(f"[INFO] Loaded {len(df)} rows from {RAW_TABLE_NAME}")
    print(df.head())
