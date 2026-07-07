import pandas as pd


def compute_row_exposures(df):
    """
    Computes per-row GEX, DEX, VEX using standard formulas.
    Formulas (approximate, standard retail-quant convention):
        GEX = gamma * openInterest * 100 * spot_price^2 * 0.01
        DEX = delta * openInterest * 100 * spot_price
        VEX = vega  * openInterest * 100
    Put contracts get their exposure sign flipped (dealer perspective).
    """
    df = df.copy()

    sign = df["option_type"].apply(lambda x: 1 if x == "call" else -1)

    df["GEX"] = (
        df["gamma"].fillna(0)
        * df["openInterest"].fillna(0)
        * 100
        * (df["spot_price"] ** 2)
        * 0.01
        * sign
    )

    df["DEX"] = (
        df["delta"].fillna(0)
        * df["openInterest"].fillna(0)
        * 100
        * df["spot_price"]
        * sign
    )

    df["VEX"] = (
        df["vega"].fillna(0)
        * df["openInterest"].fillna(0)
        * 100
        * sign
    )

    return df


def aggregate_exposures(df):
    """
    Aggregates GEX/DEX/VEX at the ticker + expiration level
    (summed across all strikes).
    """
    grouped = df.groupby(["ticker", "expiration"]).agg(
        total_GEX=("GEX", "sum"),
        total_DEX=("DEX", "sum"),
        total_VEX=("VEX", "sum"),
        spot_price=("spot_price", "first"),
        fetched_at=("fetched_at", "max")
    ).reset_index()

    return grouped


if __name__ == "__main__":
    from load_raw_data import load_latest_raw_data
    from greeks_calc import add_greeks_to_dataframe

    raw_df = load_latest_raw_data()
    with_greeks = add_greeks_to_dataframe(raw_df)
    with_exposures = compute_row_exposures(with_greeks)
    summary = aggregate_exposures(with_exposures)

    print(summary.head())

