from src.data_loader import download_data
from src.metrics import (
    calculate_metrics,
    rolling_volatility,
    calculate_drawdown,
    cumulative_returns,
    calculate_beta,
    correlation_matrix
)
from src.visualization import (
    plot_rolling_volatility,
    plot_drawdown,
    plot_cumulative_returns
)

# ---- SETTINGS ----
tickers = ["RELIANCE.NS", "TCS.NS", "^NSEI"]
start_date = "2020-01-01"
end_date = "2024-01-01"

# ---- LOAD DATA ----
prices = download_data(tickers, start_date, end_date)
daily_returns = prices.pct_change().dropna()

# ---- METRICS ----
results = calculate_metrics(prices)
betas = calculate_beta(daily_returns)
correlation = correlation_matrix(daily_returns)

print("\n===== Risk-Adjusted Performance =====\n")
print(results.round(3))

print("\n===== Beta vs NIFTY =====\n")
for stock, beta in betas.items():
    print(f"{stock}: {beta:.3f}")

print("\n===== Correlation Matrix =====\n")
print(correlation.round(3))

# ---- VISUALIZATIONS ----
rolling_vol = rolling_volatility(daily_returns, window=30)
drawdown = calculate_drawdown(prices)
cumulative = cumulative_returns(prices)

plot_cumulative_returns(cumulative)
plot_rolling_volatility(rolling_vol)
plot_drawdown(drawdown)

# ---- CONCLUSION ----
print("\n===== Conclusion =====")
print("• Compare Sharpe ratios to evaluate risk-adjusted efficiency.")
print("• Higher beta indicates higher market sensitivity.")
print("• Drawdown depth shows downside risk.")
print("• Correlation shows diversification benefit.")
