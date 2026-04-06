import yfinance as yf
import pandas as pd


def download_data(tickers, start_date, end_date):
    """
    Downloads adjusted closing prices for given tickers.
    Returns a clean DataFrame with tickers as columns.
    """

    data = yf.download(
        tickers,
        start=start_date,
        end=end_date,
        auto_adjust=True
    )

    if isinstance(data.columns, pd.MultiIndex):
        prices = data["Close"]
    else:
        prices = data[["Close"]]

    return prices.dropna()
