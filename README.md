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
