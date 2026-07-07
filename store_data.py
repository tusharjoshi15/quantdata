import psycopg2
from psycopg2.extras import execute_values
from config import DB_CONFIG, RAW_TABLE_NAME


def store_dataframe(df):
    """
    Inserts a normalized DataFrame into TimescaleDB.
    Uses ON CONFLICT DO NOTHING to skip duplicate rows
    (based on the unique index created in db_setup.py).
    """
    if df.empty:
        print("[INFO] No data to store.")
        return

    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    columns = list(df.columns)
    values = [tuple(row) for row in df.to_numpy()]

    insert_sql = f"""
    INSERT INTO {RAW_TABLE_NAME} ({', '.join(columns)})
    VALUES %s
    ON CONFLICT (ticker, expiration, option_type, strike, fetched_at)
    DO NOTHING;
    """

    execute_values(cursor, insert_sql, values)
    conn.commit()

    print(f"[INFO] Inserted {len(values)} rows (duplicates skipped automatically).")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    from fetch_data import fetch_all_tickers
    from validate import validate_all
    from normalize import normalize_all

    raw_data = fetch_all_tickers()
    clean_data, failed = validate_all(raw_data)
    final_df = normalize_all(clean_data)
    store_dataframe(final_df)
