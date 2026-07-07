import pandas as pd


def validate_option_chain_entry(entry):
    """
    Validates a single expiration-date entry from fetch_data.py.
    Returns True if valid, False if it should be skipped/retried.
    """
    required_keys = ["ticker", "expiration", "calls", "puts", "spot_price"]

    for key in required_keys:
        if key not in entry:
            print(f"[VALIDATION FAIL] Missing key: {key}")
            return False

    if not isinstance(entry["calls"], pd.DataFrame) or entry["calls"].empty:
        print(f"[VALIDATION FAIL] Empty calls data for {entry['ticker']} {entry['expiration']}")
        return False

    if not isinstance(entry["puts"], pd.DataFrame) or entry["puts"].empty:
        print(f"[VALIDATION FAIL] Empty puts data for {entry['ticker']} {entry['expiration']}")
        return False

    if entry["spot_price"] is None or entry["spot_price"] <= 0:
        print(f"[VALIDATION FAIL] Invalid spot price for {entry['ticker']}")
        return False

    return True


def validate_all(fetched_data):
    """
    Takes the dict from fetch_all_tickers() and filters out invalid entries.
    Returns a cleaned dict with only valid entries, plus a list of failures.
    """
    valid_data = {}
    failures = []

    for ticker, entries in fetched_data.items():
        valid_entries = []
        for entry in entries:
            if validate_option_chain_entry(entry):
                valid_entries.append(entry)
            else:
                failures.append((ticker, entry.get("expiration", "unknown")))
        valid_data[ticker] = valid_entries

    return valid_data, failures


if __name__ == "__main__":
    from fetch_data import fetch_all_tickers
    raw_data = fetch_all_tickers()
    clean_data, failed = validate_all(raw_data)
    print(f"[INFO] Valid entries: {sum(len(v) for v in clean_data.values())}")
    print(f"[INFO] Failed entries: {len(failed)}")
