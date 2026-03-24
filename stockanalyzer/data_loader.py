import yfinance as yf
import pandas as pd

def load_data(stock, start, end):
    data = yf.download(stock, start=start, end=end)

    # Fix multi-index issue
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)

    return data
