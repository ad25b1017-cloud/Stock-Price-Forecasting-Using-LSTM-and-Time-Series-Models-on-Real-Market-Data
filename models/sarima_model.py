
import numpy as np
import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX


def fit_predict(
    series,
    test_size,
    horizon,
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 5)
):
    series = pd.to_numeric(series, errors="coerce").dropna()

    if len(series) < 100:
        raise ValueError("SARIMA requires at least 100 valid observations.")

    if test_size < 1 or test_size >= len(series):
        raise ValueError("Invalid test_size.")

    if horizon < 1:
        raise ValueError("Forecast horizon must be at least 1.")

    train = series.iloc[:-test_size]
    test = series.iloc[-test_size:]

    train_values = train.to_numpy(dtype=float)
    all_values = series.to_numpy(dtype=float)

    # Train model on training data for evaluation
    evaluation_model = SARIMAX(
        train_values,
        order=order,
        seasonal_order=seasonal_order,
        enforce_stationarity=False,
        enforce_invertibility=False
    ).fit(disp=False)

    test_predictions = evaluation_model.forecast(
        steps=len(test)
    )

    test_pred = pd.Series(
        np.asarray(test_predictions).reshape(-1),
        index=test.index,
        name="Predicted Close"
    )

    # Train final model on all available observations
    full_model = SARIMAX(
        all_values,
        order=order,
        seasonal_order=seasonal_order,
        enforce_stationarity=False,
        enforce_invertibility=False
    ).fit(disp=False)

    future_predictions = full_model.forecast(
        steps=horizon
    )

    future_dates = pd.bdate_range(
        start=series.index[-1] + pd.offsets.BDay(1),
        periods=horizon
    )

    future = pd.Series(
        np.asarray(future_predictions).reshape(-1),
        index=future_dates,
        name="Future Forecast"
    )

    return test, test_pred, future, full_model
