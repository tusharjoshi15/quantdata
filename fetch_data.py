import time
import yfinance as yf
from config import TICKERS, REQUEST_DELAY_SECONDS


def fetch_option_chain(ticker_symbol):
    """
    Fetches the full option chain (calls + puts) for a given ticker
    across all available expiration dates.
    Returns a list of dicts, one per expiration date.
    """
    ticker = yf.Ticker(ticker_symbol)
    all_data = []

    try:
        expirations = ticker.options  # list of expiration date strings
    except Exception as e:
        print(f"[ERROR] Could not fetch expirations for {ticker_symbol}: {e}")
        return all_data

    for exp_date in expirations:
        try:
            chain = ticker.option_chain(exp_date)
            all_data.append({
                "ticker": ticker_symbol,
                "expiration": exp_date,
                "calls": chain.calls,
                "puts": chain.puts,
                "spot_price": ticker.history(period="1d")["Close"].iloc[-1]
            })
        except Exception as e:
            print(f"[ERROR] Failed fetching {ticker_symbol} {exp_date}: {e}")
        time.sleep(REQUEST_DELAY_SECONDS)  # avoid hammering Yahoo

    return all_data


def fetch_all_tickers():
    """
    Loops through all tickers in config.py and fetches their option chains.
    Returns a dict: { ticker: [ {expiration, calls, puts, spot_price}, ... ] }
    """
    results = {}
    for symbol in TICKERS:
        print(f"[INFO] Fetching {symbol}...")
        results[symbol] = fetch_option_chain(symbol)
    return results


if __name__ == "__main__":
    data = fetch_all_tickers()
    print(f"[INFO] Fetched data for {len(data)} tickers.")
