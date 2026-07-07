from py_vollib.black_scholes.greeks.analytical import delta, gamma, vega
from py_vollib.black_scholes.implied_volatility import implied_volatility
import math
from datetime import datetime


RISK_FREE_RATE = 0.05  # approximate, adjust later if needed


def calculate_time_to_expiry(expiration_date_str):
    """
    Converts expiration date string to time-to-expiry in years.
    """
    exp_date = datetime.strptime(expiration_date_str, "%Y-%m-%d")
    today = datetime.utcnow()
    days_to_expiry = (exp_date - today).days
    return max(days_to_expiry, 1) / 365.0


def calculate_greeks(row):
    """
    Takes a single row (dict-like) with: spot_price, strike, impliedVolatility,
    expiration, option_type. Returns delta, gamma, vega.
    """
    try:
        S = row["spot_price"]
        K = row["strike"]
        sigma = row["impliedVolatility"]
        T = calculate_time_to_expiry(row["expiration"])
        flag = "c" if row["option_type"] == "call" else "p"

        if sigma is None or sigma <= 0 or T <= 0:
            return None, None, None

        d = delta(flag, S, K, T, RISK_FREE_RATE, sigma)
        g = gamma(flag, S, K, T, RISK_FREE_RATE, sigma)
        v = vega(flag, S, K, T, RISK_FREE_RATE, sigma)

        return d, g, v
    except Exception as e:
        print(f"[ERROR] Greeks calculation failed: {e}")
        return None, None, None


def add_greeks_to_dataframe(df):
    """
    Applies calculate_greeks() to every row in the DataFrame.
    Adds delta, gamma, vega columns.
    """
    deltas, gammas, vegas = [], [], []

    for _, row in df.iterrows():
        d, g, v = calculate_greeks(row)
        deltas.append(d)
        gammas.append(g)
        vegas.append(v)

    df["delta"] = deltas
    df["gamma"] = gammas
    df["vega"] = vegas

    return df
