from pathlib import Path
import pandas as pd
import yfinance as yf

CACHE_DIR = Path("data")
CACHE_DIR.mkdir(exist_ok=True)
STOCKS = {
    "Reliance Industries": "RELIANCE.NS",
    "Tata Consultancy Services": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "State Bank of India": "SBIN.NS",
    "Wipro": "WIPRO.NS",
    "ITC": "ITC.NS",
    "Bharti Airtel": "BHARTIARTL.NS",
    "Larsen & Toubro": "LT.NS",
}

def fetch_stock_data(ticker: str, start: str, end: str, refresh: bool = False) -> pd.DataFrame:
    """Download daily OHLCV data; cache by ticker and date range."""
    ticker = ticker.strip().upper()
    if not ticker:
        raise ValueError("Ticker cannot be empty.")
    safe = "".join(ch for ch in ticker if ch.isalnum() or ch in "._-")
    cache = CACHE_DIR / f"{safe}_{start}_{end}.csv"
    if cache.exists() and not refresh:
        df = pd.read_csv(cache, index_col=0, parse_dates=True)
        return _normalize(df)
    df = yf.download(ticker, start=start, end=end, auto_adjust=False, progress=False, threads=False)
    if df is None or df.empty:
        return pd.DataFrame()
    # yfinance may return a MultiIndex even for a single ticker.
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.index = pd.to_datetime(df.index).tz_localize(None)
    df.index.name = "Date"
    df = _normalize(df)
    df.to_csv(cache)
    return df

def _normalize(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    required = ["Open", "High", "Low", "Close", "Volume"]
    if "Adj Close" not in df.columns and "Adj Close" not in df.columns:
        df["Adj Close"] = df["Close"]
    keep = [c for c in required + ["Adj Close"] if c in df.columns]
    df = df.loc[:, ~df.columns.duplicated()]
    df = df[keep].apply(pd.to_numeric, errors="coerce")
    df = df[~df.index.duplicated(keep="last")].sort_index().dropna(subset=["Close"])
    df = df.dropna(subset=["Open","High","Low","Volume"], how="any")
    return df
