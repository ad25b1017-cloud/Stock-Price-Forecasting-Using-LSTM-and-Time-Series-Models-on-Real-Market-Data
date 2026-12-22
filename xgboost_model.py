import numpy as np
from xgboost import XGBRegressor
from utils.preprocessing import make_lag_features

def fit_predict(df, test_size, horizon, lags=10):
    feat = make_lag_features(df, lags)
    feature_cols = [c for c in feat.columns if c != "Close"]
    # Align targets to the feature row's same-day close; features contain past-only lags/indicators.
    X, y = feat[feature_cols], feat["Close"]
    split = max(1, len(X) - test_size)
    model = XGBRegressor(n_estimators=350, max_depth=4, learning_rate=0.03,
                         subsample=0.85, colsample_bytree=0.85, objective="reg:squarederror",
                         random_state=42, n_jobs=4)
    model.fit(X.iloc[:split], y.iloc[:split])
    pred = model.predict(X.iloc[split:])
    actual = y.iloc[split:]
    # Recursive forecast: append predicted close and carry last known volume forward.
    history = df.copy()
    future_vals = []
    for _ in range(horizon):
        row = make_lag_features(history, lags).iloc[-1]
        xrow = row[feature_cols].to_frame().T
        value = float(model.predict(xrow)[0])
        future_vals.append(value)
        next_date = history.index[-1] + __import__("pandas").tseries.offsets.BDay(1)
        new = history.iloc[-1].copy()
        new["Open"] = new["High"] = new["Low"] = new["Close"] = value
        new["Adj Close"] = value
        history.loc[next_date] = new
    return actual, pred, np.asarray(future_vals), model, actual.index
