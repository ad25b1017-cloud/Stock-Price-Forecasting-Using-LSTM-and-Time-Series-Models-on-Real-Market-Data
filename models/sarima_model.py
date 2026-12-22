from statsmodels.tsa.statespace.sarimax import SARIMAX

def fit_predict(series, test_size, horizon, order=(1,1,1), seasonal_order=(1,1,1,5)):
    train, test = series.iloc[:-test_size], series.iloc[-test_size:]
    model = SARIMAX(train, order=order, seasonal_order=seasonal_order,
                    enforce_stationarity=False, enforce_invertibility=False).fit(disp=False)
    test_pred = model.forecast(steps=len(test))
    full_model = SARIMAX(series, order=order, seasonal_order=seasonal_order,
                         enforce_stationarity=False, enforce_invertibility=False).fit(disp=False)
    future = full_model.forecast(steps=horizon)
    return test, test_pred, future, full_model
