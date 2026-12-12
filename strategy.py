def add_signals(data, short=20, long=50):
    """Signal is 1 (hold the stock) when the short average is above the long one."""
    data = data.copy()
    data["MA_short"] = data["Close"].rolling(short).mean()
    data["MA_long"] = data["Close"].rolling(long).mean()
    data["Signal"] = (data["MA_short"] > data["MA_long"]).astype(int)
    return data
