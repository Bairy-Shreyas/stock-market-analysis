import matplotlib.pyplot as plt


def plot_rolling_volatility(rolling_vol):
    """
    Plots rolling volatility for each asset.
    """
    plt.figure(figsize=(12,6))

    for column in rolling_vol.columns:
        plt.plot(rolling_vol.index, rolling_vol[column], label=column)

    plt.title("Rolling 30-Day Annualized Volatility")
    plt.xlabel("Date")
    plt.ylabel("Volatility")
    plt.legend()
    plt.grid(True)
    plt.show()

def plot_drawdown(drawdown):
    """
    Plots drawdown over time.
    """
    plt.figure(figsize=(12,6))

    for column in drawdown.columns:
        plt.plot(drawdown.index, drawdown[column], label=column)

    plt.title("Drawdown Over Time")
    plt.xlabel("Date")
    plt.ylabel("Drawdown")
    plt.legend()
    plt.grid(True)
    plt.show()


def plot_cumulative_returns(cumulative):
    """
    Plots cumulative return (growth of ₹1).
    """
    plt.figure(figsize=(12,6))

    for column in cumulative.columns:
        plt.plot(cumulative.index, cumulative[column], label=column)

    plt.title("Cumulative Returns (Growth of ₹1)")
    plt.xlabel("Date")
    plt.ylabel("Growth")
    plt.legend()
    plt.grid(True)
    plt.show()