
import streamlit as st
from datetime import date

from utils.data_collection import fetch_stock_data, STOCKS
from utils.visualization import price_chart

st.set_page_config(
    page_title="Stock Forecast AI",
    page_icon="📈",
    layout="wide"
)

# ==============================
# MIDNIGHT BLUE AI THEME
# ==============================

st.markdown("""
<style>

/* Main background */
.stApp {
    background:
        radial-gradient(ellipse at top left, #102b50 0%, transparent 45%),
        linear-gradient(135deg, #050B18, #07152B 55%, #020617);
    color: #E2E8F0;
}

/* Main container */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #081A32, #030916);
    border-right: 1px solid #1E3A5F;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

/* Main headings */
h1, h2, h3 {
    color: #60A5FA !important;
    font-weight: 750 !important;
}

/* Header */
.hero {
    padding: 25px 28px;
    margin-bottom: 25px;
    border-radius: 18px;
    background: linear-gradient(120deg, #102B50, #0A1830, #071426);
    border: 1px solid #2563EB;
    box-shadow: 0 8px 30px rgba(0, 100, 255, 0.12);
}

.hero-title {
    color: #EAF4FF;
    font-size: 34px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero-subtitle {
    color: #94A3B8;
    font-size: 15px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #132C4B, #0A1930);
    border: 1px solid #24558B;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 5px 20px rgba(0, 80, 180, 0.12);
    transition: 0.25s ease;
}

[data-testid="stMetric"]:hover {
    border-color: #22D3EE;
    box-shadow: 0 5px 25px rgba(34, 211, 238, 0.15);
}

[data-testid="stMetricLabel"] {
    color: #AFC4DC !important;
}

[data-testid="stMetricValue"] {
    color: #22D3EE !important;
    font-weight: 750 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(100deg, #2563EB, #0891B2);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 650;
    padding: 10px 20px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #3B82F6, #22D3EE);
    color: white;
    border: none;
    box-shadow: 0 0 15px rgba(34, 211, 238, 0.3);
}

/* Input fields */
.stTextInput input,
.stDateInput input {
    background-color: #0B1B33;
    color: #F1F5F9;
    border: 1px solid #28517D;
    border-radius: 8px;
}

/* Select boxes */
[data-baseweb="select"] > div {
    background-color: #0B1B33;
    border-color: #28517D;
    color: white;
}

/* Chart containers */
[data-testid="stPlotlyChart"] {
    background: linear-gradient(145deg, #0B1B33, #071426);
    border: 1px solid #1E416A;
    border-radius: 15px;
    padding: 10px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #24558B;
    border-radius: 12px;
}

/* Alerts */
[data-testid="stAlert"] {
    background: #102541;
    border: 1px solid #28517D;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #1E3A5F;
}

</style>
""", unsafe_allow_html=True)


# ==============================
# DASHBOARD HEADER
# ==============================

st.markdown("""
<div class="hero">
    <div class="hero-title">📈 Stock Price Forecasting AI</div>
    <div class="hero-subtitle">
        Intelligent Market Analytics • Time-Series Forecasting
        • LSTM & Machine Learning
    </div>
</div>
""", unsafe_allow_html=True)


# ==============================
# SIDEBAR: MARKET DATA
# ==============================

with st.sidebar:

    st.markdown("## 🌐 Market Control")
    st.caption("Configure your stock data")

    label = st.selectbox(
        "Select NSE stock",
        list(STOCKS)
    )

    ticker = st.text_input(
        "Yahoo Finance ticker",
        value=STOCKS[label]
    )

    start = st.date_input(
        "Start date",
        value=date(2018, 1, 1)
    )

    end = st.date_input(
        "End date",
        value=date.today()
    )

    refresh = st.button(
        "🔄 Refresh Market Data",
        use_container_width=True
    )

    st.divider()

    st.caption("DATA SOURCE")
    st.markdown("**Yahoo Finance · NSE**")
    st.caption("Forecasts are for educational purposes.")


# ==============================
# DATA VALIDATION
# ==============================

if start >= end:
    st.error("Start date must be earlier than end date.")
    st.stop()

try:
    df = fetch_stock_data(
        ticker.strip().upper(),
        str(start),
        str(end),
        refresh=refresh
    )

    if df.empty:
        st.warning("No stock data returned. Check the ticker and date range.")
        st.stop()

except Exception as exc:
    st.error(f"Could not download market data: {exc}")
    st.stop()


# ==============================
# MARKET OVERVIEW
# ==============================

latest = df.iloc[-1]
prev = df.iloc[-2] if len(df) > 1 else latest

change = (
    (latest["Close"] / prev["Close"] - 1) * 100
    if prev["Close"] else 0
)

st.markdown("### 📊 Market Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Latest Closing Price",
    f"₹{latest['Close']:,.2f}",
    f"{change:+.2f}%"
)

c2.metric(
    "Historical Records",
    f"{len(df):,}"
)

c3.metric(
    "Latest Trading Volume",
    f"{latest['Volume']:,.0f}"
)

c4.metric(
    "Selected Stock",
    ticker.strip().upper()
)


# ==============================
# HISTORICAL PRICE CHART
# ==============================

st.markdown("### 📈 Historical Market Performance")

fig = price_chart(
    df,
    f"{ticker.strip().upper()} Historical Closing Price"
)

# Give Plotly the same dark blue appearance
fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        color="#CBD5E1",
        family="Arial"
    ),
    title_font=dict(
        color="#60A5FA",
        size=18
    ),
    xaxis=dict(
        gridcolor="#1E3554",
        zerolinecolor="#1E3554"
    ),
    yaxis=dict(
        gridcolor="#1E3554",
        zerolinecolor="#1E3554"
    ),
    margin=dict(l=20, r=20, t=55, b=20),
    hoverlabel=dict(
        bgcolor="#102B50",
        font_color="#FFFFFF"
    )
)

fig.update_traces(
    line=dict(color="#22D3EE", width=2.3)
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==============================
# FOOTER
# ==============================

st.divider()

st.caption(
    "📌 Data source: Yahoo Finance | "
    "Market data may be delayed or end-of-day."
)

st.caption(
    "⚠️ Forecasts are model-based estimates for educational "
    "purposes only, not investment advice."
)

st.info(
    "Explore the sidebar pages to perform Exploratory Data Analysis, "
    "train forecasting models, and compare model performance."
)
