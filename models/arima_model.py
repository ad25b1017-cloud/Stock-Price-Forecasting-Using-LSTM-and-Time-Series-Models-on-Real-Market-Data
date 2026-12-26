
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA


def fit_predict(series, test_size, horizon, order=(5, 1, 0)):
    if test_size <= 0 or test_size >= len(series):
        raise ValueError("Invalid test_size.")

    if horizon <= 0:
        raise ValueError("Horizon must be greater than zero.")

    # Preserve the original date index
    clean_series = pd.Series(
        pd.to_numeric(series, errors="coerce").values,
        index=pd.to_datetime(series.index),
        dtype="float64"
    ).dropna()

    if len(clean_series) <= test_size:
        raise ValueError("Not enough valid observations for ARIMA.")

    train = clean_series.iloc[:-test_size]
    test = clean_series.iloc[-test_size:]

    # Use a simple integer index internally for Statsmodels
    train_model_data = train.reset_index(drop=True)

    model = ARIMA(train_model_data, order=order).fit()
    test_values = model.forecast(steps=len(test))

    # Restore the original test dates
    test_pred = pd.Series(
        test_values.to_numpy(),
        index=test.index,
        name="Predicted Close"
    )

    # Fit using all available observations
    full_model = ARIMA(
        clean_series.reset_index(drop=True),
        order=order
    ).fit()

    future_values = full_model.forecast(steps=horizon)

    # Generate future business-day dates
    future_dates = pd.bdate_range(
        start=clean_series.index[-1] + pd.offsets.BDay(1),
        periods=horizon
    )

    future = pd.Series(
        future_values.to_numpy(),
        index=future_dates,
        name="Predicted Close"
    )

    return test, test_pred, future, full_model
