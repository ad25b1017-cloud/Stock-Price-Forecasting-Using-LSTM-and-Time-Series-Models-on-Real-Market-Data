import streamlit as st
from utils.data_collection import fetch_stock_data, STOCKS
from utils.visualization import price_chart

st.set_page_config(page_title="Stock Forecast AI", page_icon="📈", layout="wide")
st.title("📈 Stock Price Forecasting AI")
st.caption("Historical market analytics and model-based forecasts — educational use only.")
with st.sidebar:
    st.header("Market data")
    label = st.selectbox("Select NSE stock", list(STOCKS))
    ticker = st.text_input("Or enter Yahoo Finance ticker", STOCKS[label])
    start = st.date_input("Start date", value=__import__("datetime").date(2018,1,1))
    end = st.date_input("End date", value=__import__("datetime").date.today())
    refresh = st.button("Refresh data")
if start >= end:
    st.error("Start date must be earlier than end date.")
    st.stop()
try:
    df = fetch_stock_data(ticker.strip().upper(), str(start), str(end), refresh=refresh)
    if df.empty:
        st.warning("No data returned. Check the ticker and date range.")
        st.stop()
except Exception as exc:
    st.error(f"Could not download market data: {exc}")
    st.stop()

latest = df.iloc[-1]
prev = df.iloc[-2] if len(df) > 1 else latest
change = (latest["Close"] / prev["Close"] - 1) * 100 if prev["Close"] else 0
c1,c2,c3,c4 = st.columns(4)
c1.metric("Latest available close", f"₹{latest['Close']:,.2f}", f"{change:+.2f}%")
c2.metric("Records", f"{len(df):,}")
c3.metric("Latest volume", f"{latest['Volume']:,.0f}")
c4.metric("Ticker", ticker.upper())
st.plotly_chart(price_chart(df, f"{ticker.upper()} historical closing price"), use_container_width=True)
st.info("Yahoo Finance data may be delayed or end-of-day. Forecasts are estimates, not investment advice.")
st.markdown("Use the pages in the sidebar to explore data, train models, and compare forecasts.")
