import matplotlib.pyplot as plt

from backtest import run_backtest
from data_loader import load_prices
from performance import max_drawdown, sharpe_ratio, total_return, win_rate
from strategy import add_signals

TICKER, START, END = "AAPL", "2020-01-01", "2025-01-01"


def main():
    data = run_backtest(add_signals(load_prices(TICKER, START, END)))

    print(f"\n{TICKER} {START} to {END}")
    for name, column in [("Strategy", "Strategy_Return"), ("Buy and hold", "Daily_Return")]:
        r = data[column]
        print(f"{name:<13} return {total_return(r):8.2%}  "
              f"Sharpe {sharpe_ratio(r):5.2f}  max drawdown {max_drawdown(r):7.2%}")
    rate, count = win_rate(data)
    print(f"Win rate: {rate:.2%} over {count} trades")

    fig, (top, bottom) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    for column, label in [("Close", "Price"), ("MA_short", "20-day average"),
                          ("MA_long", "50-day average")]:
        top.plot(data.index, data[column], label=label)
    top.set_title(f"{TICKER} price and moving averages")
    top.legend()
    bottom.plot(data.index, (1 + data["Strategy_Return"]).cumprod(), label="Strategy")
    bottom.plot(data.index, (1 + data["Daily_Return"]).cumprod(), label="Buy and hold")
    bottom.set_title("Growth of 1 invested")
    bottom.legend()
    plt.tight_layout()
    plt.savefig("results.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
