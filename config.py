# List of tickers to track (start small, expand later)
TICKERS = ["AAPL", "TSLA", "SPY"]

# How often to poll (in seconds) - respect Yahoo's informal rate limits
POLL_INTERVAL_SECONDS = 60

# Delay between individual requests to avoid hammering Yahoo
REQUEST_DELAY_SECONDS = 1.5

# TimescaleDB / PostgreSQL connection settings
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "yfinance_db",
    "user": "yfinance_admin",
    "password": "Yfinance@123"
}

# Table name for storing raw options data
RAW_TABLE_NAME = "options_raw"

# Table name for normalized/feature data (used later in Stage 2)
FEATURES_TABLE_NAME = "options_features"