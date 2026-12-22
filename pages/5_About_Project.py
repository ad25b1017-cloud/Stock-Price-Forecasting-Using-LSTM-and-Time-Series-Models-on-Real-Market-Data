import streamlit as st
st.title("About the Project")
st.markdown("""
### Stock Price Forecasting Using LSTM and Time-Series Models

This academic project analyzes historical stock market data and compares ARIMA, SARIMA, LSTM, GRU, and XGBoost forecasting approaches.

**Data:** Yahoo Finance OHLCV history for NSE-listed symbols.

**Techniques:** data cleaning, exploratory analysis, technical indicators, chronological holdout validation, deep learning, statistical time-series modeling, regression metrics, and interactive visualization.

**Limitations:** prices are influenced by unpredictable news, policy, macroeconomic conditions, liquidity, and corporate events. OHLCV history cannot capture every driver. Predictions are estimates for education and research, not financial advice or a recommendation to buy or sell.
""")
