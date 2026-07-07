import pandas as pd


def normalize_entry(entry):
    """
    Converts one validated entry (calls + puts DataFrames) into a single
    unified DataFrame with a consistent schema.
    """
    calls = entry["calls"].copy()
    puts = entry["puts"].copy()

    calls["option_type"] = "call"
    puts["option_type"] = "put"

    combined = pd.concat([calls, puts], ignore_index=True)

    # Add context columns
    combined["ticker"] = entry["ticker"]
    combined["expiration"] = entry["expiration"]
    combined["spot_price"] = entry["spot_price"]
    combined["fetched_at"] = pd.Timestamp.utcnow()

    # Keep only relevant columns (adjust as needed)
    keep_cols = [
        "ticker", "expiration", "option_type", "strike",
        "lastPrice", "bid", "ask", "volume", "openInterest",
        "impliedVolatility", "spot_price", "fetched_at"
    ]
    combined = combined[[c for c in keep_cols if c in combined.columns]]

    return combined


def normalize_all(valid_data):
    """
    Takes cleaned dict from validate_all() and returns one big DataFrame
    ready for storage.
    """
    all_frames = []
    for ticker, entries in valid_data.items():
        for entry in entries:
            normalized = normalize_entry(entry)
            all_frames.append(normalized)

    if not all_frames:
        return pd.DataFrame()

    return pd.concat(all_frames, ignore_index=True)


if __name__ == "__main__":
    from fetch_data import fetch_all_tickers
    from validate import validate_all

    raw_data = fetch_all_tickers()
    clean_data, failed = validate_all(raw_data)
    final_df = normalize_all(clean_data)
    print(final_df.head())
    print(f"[INFO] Total rows normalized: {len(final_df)}")
