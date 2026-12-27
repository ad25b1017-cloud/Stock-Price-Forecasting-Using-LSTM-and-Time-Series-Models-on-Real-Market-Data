
import streamlit as st
import plotly.express as px
from utils.data_collection import fetch_stock_data, STOCKS
from utils.preprocessing import add_technical_indicators
from utils.visualization import price_chart
from utils.theme import apply_theme

apply_theme()

st.title("Exploratory Data Analysis")

ticker = st.selectbox("Stock", list(STOCKS.values()))

start = st.date_input(
    "Start date",
    value=__import__("datetime").date(2018, 1, 1)
)
end = st.date_input(
    "End date",
    value=__import__("datetime").date.today()
)

if start >= end:
    st.error("Start must precede end.")
    st.stop()

df = fetch_stock_data(ticker, str(start), str(end))

if df.empty:
    st.warning("No data found.")
    st.stop()

data = add_technical_indicators(df)

st.plotly_chart(price_chart(data), use_container_width=True)
st.plotly_chart(
    px.bar(data, x=data.index, y="Volume", title="Trading Volume"),
    use_container_width=True
)
st.plotly_chart(
    px.line(data, x=data.index, y="Daily_Return", title="Daily Returns"),
    use_container_width=True
)
st.plotly_chart(
    px.line(data, x=data.index, y=["RSI_14", "MACD"], title="RSI and MACD"),
    use_container_width=True
)
st.plotly_chart(
    px.imshow(
        data.select_dtypes("number").corr(),
        text_auto=".2f",
        title="Feature Correlation"
    ),
    use_container_width=True
)

st.write(data.describe())
