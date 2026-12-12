def run_backtest(data):
    """Apply each day's signal to the NEXT day's return, to avoid look-ahead bias."""
    data = data.copy()
    data["Daily_Return"] = data["Close"].pct_change().fillna(0)
    data["Position"] = data["Signal"].shift(1).fillna(0)
    data["Strategy_Return"] = data["Position"] * data["Daily_Return"]
    return data
