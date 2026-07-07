import psycopg2
from psycopg2.extras import execute_values
from config import DB_CONFIG, FEATURES_TABLE_NAME


def store_features_dataframe(df):
    """
    Inserts the aggregated features DataFrame into options_features table.
    Skips duplicates using ON CONFLICT DO NOTHING.
    """
    if df.empty:
        print("[INFO] No feature data to store.")
        return

    conn = psycopg2.connect(**DB_CONFIG)
    cursor = conn.cursor()

    columns = list(df.columns)
    values = [tuple(row) for row in df.to_numpy()]

    insert_sql = f"""
    INSERT INTO {FEATURES_TABLE_NAME} ({', '.join(columns)})
    VALUES %s
    ON CONFLICT (ticker, expiration, fetched_at)
    DO NOTHING;
    """

    execute_values(cursor, insert_sql, values)
    conn.commit()

    print(f"[INFO] Inserted {len(values)} feature rows.")

    cursor.close()
    conn.close()


if __name__ == "__main__":
    from load_raw_data import load_latest_raw_data
    from greeks_calc import add_greeks_to_dataframe
    from compute_exposures import compute_row_exposures, aggregate_exposures

    raw_df = load_latest_raw_data()
    with_greeks = add_greeks_to_dataframe(raw_df)
    with_exposures = compute_row_exposures(with_greeks)
    summary = aggregate_exposures(with_exposures)
    store_features_dataframe(summary)