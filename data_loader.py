import yfinance as yf


def load_prices(ticker, start, end):
    """Download daily closing prices (adjusted for splits and dividends)."""
    data = yf.download(ticker, start=start, end=end,
                       auto_adjust=True, multi_level_index=False)
    if data.empty:
        raise SystemExit("No data downloaded. Check your internet and try again.")
    return data[["Close"]].dropna()
