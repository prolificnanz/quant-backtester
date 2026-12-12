# Moving Average Backtester

Tests a simple strategy on Apple shares (2020 to 2024): hold the stock when the
20-day average price is above the 50-day average, otherwise hold cash.
It compares the result with simply buying and holding.

## Measures
Total return, Sharpe ratio (zero risk-free rate), maximum drawdown and win rate.

## Run it
    pip install -r requirements.txt
    python main.py

## Results
![Results](results.png)

## Limitations
No trading costs, taxes or interest on cash. One stock and one time period,
so this does not show the strategy would work elsewhere or in future.
## What I found

| Measure | Strategy | Buy and hold |
|---|---|---|
| Total return | 106.19% | 244.00% |
| Sharpe ratio | 0.81 | 0.94 |
| Maximum drawdown | -29.09% | -31.43% |

Win rate: 64.29% over 14 trades.

The strategy made money but did worse than buy and hold. It also
had a lower Sharpe ratio, so it earned less return for the risk
taken. Its largest fall was only slightly smaller.

A likely reason is that Apple rose strongly over this period, so
time spent in cash meant missing gains. Moving averages also react
late to price changes.

## What I would test next
- Different average lengths, such as 10 and 30 days
- Adding trading costs
- Other companies and time periods
