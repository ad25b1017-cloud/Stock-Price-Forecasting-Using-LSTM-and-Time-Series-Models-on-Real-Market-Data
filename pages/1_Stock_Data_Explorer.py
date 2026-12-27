
import streamlit as st
from utils.data_collection import fetch_stock_data, STOCKS
from utils.theme import apply_theme

apply_theme()

st.title("Stock Data Explorer")

ticker = st.selectbox("NSE ticker", list(STOCKS.values()))

c1, c2 = st.columns(2)
start = c1.date_input("Start", value=__import__("datetime").date(2018, 1, 1))
end = c2.date_input("End", value=__import__("datetime").date.today())

if st.button("Load data"):
    if start >= end:
        st.error("Start must precede end.")
    else:
        df = fetch_stock_data(ticker, str(start), str(end), refresh=True)

        if df.empty:
            st.warning("No data found.")
        else:
            st.dataframe(df, use_container_width=True)
            st.download_button(
                "Download OHLCV CSV",
                df.to_csv().encode(),
                file_name=f"{ticker}_history.csv",
                mime="text/csv"
            )
