# Stock Price Forecasting Using LSTM and Time-Series Models

A Streamlit dashboard for historical NSE stock analysis and comparison of ARIMA, SARIMA, LSTM, GRU, and XGBoost forecasts using Yahoo Finance data.

## Features
- Historical OHLCV downloads through `yfinance`
- Technical indicators: SMA, EMA, RSI, MACD, Bollinger Bands, rolling volatility
- Chronological holdout evaluation
- ARIMA, SARIMA, LSTM, GRU, and XGBoost forecasting
- MAE, RMSE, MAPE, and directional accuracy
- Interactive Plotly charts and CSV downloads

## Windows installation
```powershell
py -3.11 -m venv .venv
.venv\\Scripts\\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
TensorFlow installation support depends on your Python version and operating system. Python 3.10 or 3.11 is recommended. If TensorFlow cannot be installed, ARIMA, SARIMA, and XGBoost pages remain usable; install a compatible TensorFlow build to enable LSTM and GRU.

## Data and methodology
Yahoo Finance is a third-party source. Availability, ticker coverage, corporate-action adjustments, and freshness can vary. `.NS` tickers are commonly used for NSE listings. The app uses chronological splits, fits scalers only on training data, and evaluates predictions on a later holdout period. Technical indicators and lag features use past observations only.

The evaluation is historical and does not guarantee future performance. Directional accuracy is computed from changes relative to the preceding actual close. MAPE is omitted for near-zero actual values.

## Pages
- Home: overview and historical price chart
- Stock Data Explorer: inspect and download OHLCV data
- EDA: indicators, returns, volume, correlation, volatility
- Prediction: train a selected model and forecast future trading sessions
- Model Comparison: evaluate all available models on the same chronological holdout
- About: project scope and limitations

## Project structure
See the `models/`, `utils/`, and `pages/` folders. The model modules expose reusable `fit_predict` functions.

## Limitations
- Stock prices are noisy and affected by news, macroeconomics, liquidity, and events not represented in OHLCV history.
- SARIMA seasonality is configured as a weekly trading pattern and may not suit every stock.
- Recursive multi-step forecasts accumulate error.
- Historical test performance is not a guarantee of future accuracy.
- This is an educational decision-support tool, not financial advice.
