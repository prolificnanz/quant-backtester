import numpy as np


def total_return(returns):
    return (1 + returns).prod() - 1


def sharpe_ratio(returns):
    """Annualised, assuming a zero risk-free rate."""
    if returns.std() == 0:
        return 0.0
    return returns.mean() / returns.std() * np.sqrt(252)


def max_drawdown(returns):
    value = (1 + returns).cumprod()
    peak = value.cummax().clip(lower=1)
    return (value / peak - 1).min()


def win_rate(data):
    """Share of trades that made money. An open trade counts at its latest value."""
    in_trade = data["Position"] == 1
    trade_id = (in_trade & (data["Position"].shift(1) != 1)).cumsum()
    trades = data[in_trade].groupby(trade_id[in_trade])["Strategy_Return"]
    results = trades.apply(total_return)
    return (results > 0).mean() if len(results) else 0.0, len(results)
