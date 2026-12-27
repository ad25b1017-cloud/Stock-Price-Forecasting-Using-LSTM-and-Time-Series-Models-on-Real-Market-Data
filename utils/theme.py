
import streamlit as st


def apply_theme():
    st.markdown("""
    <style>
    .stApp {
        background:
            radial-gradient(circle at 5% 5%, rgba(124,58,237,.22), transparent 35%),
            radial-gradient(circle at 95% 10%, rgba(6,182,212,.16), transparent 35%),
            linear-gradient(135deg,#080D20,#171638 50%,#090E20);
        color: #F8FAFC;
    }

    .main .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg,#171638,#0A1025);
        border-right: 1px solid rgba(139,92,246,.35);
    }

    [data-testid="stSidebar"] * {
        color: #E2E8F0;
    }

    h1, h2, h3 {
        color: #C4B5FD !important;
        font-weight: 800 !important;
    }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg,#30265D,#142447);
        border: 1px solid rgba(139,92,246,.45);
        border-radius: 18px;
        padding: 20px;
        box-shadow: 0 8px 25px rgba(0,0,0,.2);
    }

    [data-testid="stMetricLabel"] {
        color: #C4B5FD !important;
    }

    [data-testid="stMetricValue"] {
        color: #67E8F9 !important;
        font-weight: 800 !important;
    }

    .stButton > button {
        background: linear-gradient(110deg,#7C3AED,#2563EB,#0891B2);
        color: white;
        border-radius: 12px;
        font-weight: 700;
        padding: 10px 20px;
    }

    .stTextInput input,
    .stDateInput input,
    .stNumberInput input {
        background: #151D3C;
        color: white;
        border: 1px solid #5556A5;
        border-radius: 10px;
    }

    [data-baseweb="select"] > div {
        background: #151D3C;
        border-color: #6366A5;
        color: white;
        border-radius: 10px;
    }

    [data-testid="stPlotlyChart"] {
        background: linear-gradient(145deg,#201D49,#101C38);
        border: 1px solid rgba(129,140,248,.35);
        border-radius: 18px;
        padding: 10px;
    }

    [data-testid="stDataFrame"] {
        border: 1px solid rgba(129,140,248,.4);
        border-radius: 14px;
    }

    [data-testid="stAlert"] {
        background: rgba(49,46,129,.3);
        border: 1px solid rgba(129,140,248,.4);
        border-radius: 12px;
    }

    button[data-baseweb="tab"] {
        color: #C4B5FD;
        font-weight: 650;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #67E8F9;
        border-bottom-color: #67E8F9;
    }

    [data-testid="stExpander"] {
        background: rgba(30,41,85,.45);
        border: 1px solid rgba(129,140,248,.35);
        border-radius: 13px;
    }

    [data-testid="stCaptionContainer"] {
        color: #A5B4FC;
    }

    hr {
        border-color: rgba(129,140,248,.25);
    }
    </style>
    """, unsafe_allow_html=True)
