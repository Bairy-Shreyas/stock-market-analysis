import pandas as pd
import numpy as np

def calculate_metrics(prices):

    # Daily returns
    daily_returns = prices.pct_change().dropna()

    # Risk-free rate (example: 6% annual)
    risk_free_annual = 0.06
    risk_free_daily = risk_free_annual / 252

    # Annualized return
    annual_return = daily_returns.mean() * 252

    # Annualized volatility
    annual_volatility = daily_returns.std() * np.sqrt(252)

    # Sharpe ratio
    sharpe_ratio = (annual_return - risk_free_annual) / annual_volatility

    # Max Drawdown
    cumulative = (1 + daily_returns).cumprod()
    peak = cumulative.cummax()
    drawdown = (cumulative - peak) / peak
    max_drawdown = drawdown.min()

    results = pd.DataFrame({
        "Annual Return": annual_return,
        "Annual Volatility": annual_volatility,
        "Sharpe Ratio": sharpe_ratio,
        "Max Drawdown": max_drawdown
    })

    return results


def rolling_volatility(returns, window=30):
    """
    Computes rolling annualized volatility.
    """
    rolling_vol = returns.rolling(window=window).std() * np.sqrt(252)
    return rolling_vol

def calculate_drawdown(prices):
    """
    Computes full drawdown series.
    """
    cumulative = (1 + prices.pct_change().dropna()).cumprod()
    peak = cumulative.cummax()
    drawdown = (cumulative - peak) / peak
    return drawdown


def cumulative_returns(prices):
    """
    Computes cumulative growth of ₹1 invested.
    """
    returns = prices.pct_change().dropna()
    cumulative = (1 + returns).cumprod()
    return cumulative


def calculate_beta(returns, market_column="^NSEI"):
    """
    Calculates beta of each asset relative to market index.
    """
    market_returns = returns[market_column]
    betas = {}

    for column in returns.columns:
        if column != market_column:
            cov = returns[column].cov(market_returns)
            var = market_returns.var()
            betas[column] = cov / var

    return betas


def correlation_matrix(returns):
    """
    Computes correlation matrix.
    """
    return returns.corr()
