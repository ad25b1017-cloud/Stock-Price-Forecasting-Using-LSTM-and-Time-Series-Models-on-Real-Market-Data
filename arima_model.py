from statsmodels.tsa.arima.model import ARIMA

def fit_predict(series, test_size, horizon, order=(5,1,0)):
    train, test = series.iloc[:-test_size], series.iloc[-test_size:]
    model = ARIMA(train, order=order).fit()
    test_pred = model.forecast(steps=len(test))
    full_model = ARIMA(series, order=order).fit()
    future = full_model.forecast(steps=horizon)
    return test, test_pred, future, full_model
