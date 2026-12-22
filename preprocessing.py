import numpy as np
import pandas as pd

def add_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    close = out["Close"]
    out["SMA_20"] = close.rolling(20).mean()
    out["SMA_50"] = close.rolling(50).mean()
    out["SMA_200"] = close.rolling(200).mean()
    out["EMA_20"] = close.ewm(span=20, adjust=False).mean()
    delta = close.diff()
    gain = delta.clip(lower=0).rolling(14).mean()
    loss = -delta.clip(upper=0).rolling(14).mean()
    rs = gain / loss.replace(0, np.nan)
    out["RSI_14"] = 100 - (100 / (1 + rs))
    ema12 = close.ewm(span=12, adjust=False).mean()
    ema26 = close.ewm(span=26, adjust=False).mean()
    out["MACD"] = ema12 - ema26
    out["MACD_signal"] = out["MACD"].ewm(span=9, adjust=False).mean()
    mid = close.rolling(20).mean()
    std = close.rolling(20).std()
    out["BB_upper"] = mid + 2 * std
    out["BB_lower"] = mid - 2 * std
    out["Daily_Return"] = close.pct_change()
    out["Volatility_20"] = out["Daily_Return"].rolling(20).std() * np.sqrt(252)
    return out

def make_lag_features(df: pd.DataFrame, lags: int = 10) -> pd.DataFrame:
    out = add_technical_indicators(df)
    for lag in range(1, lags + 1):
        out[f"Close_lag_{lag}"] = out["Close"].shift(lag)
        out[f"Volume_lag_{lag}"] = out["Volume"].shift(lag)
    return out.replace([np.inf, -np.inf], np.nan).dropna()
