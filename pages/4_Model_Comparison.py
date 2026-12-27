
import streamlit as st
import pandas as pd

from utils.data_collection import fetch_stock_data, STOCKS
from utils.evaluation import regression_metrics
from utils.theme import apply_theme

apply_theme()

st.title("Model Comparison")

ticker = st.selectbox("Stock", list(STOCKS.values()))

start = st.date_input(
    "Start",
    value=__import__("datetime").date(2017, 1, 1)
)

end = st.date_input(
    "End",
    value=__import__("datetime").date.today()
)

if start >= end:
    st.error("Start must precede end.")
    st.stop()

df = fetch_stock_data(ticker, str(start), str(end))

if len(df) < 200:
    st.warning("At least 200 observations are recommended.")
    st.stop()

if st.button("Evaluate all models"):

    test_size = max(30, min(90, int(len(df) * 0.2)))
    s = df["Close"].astype(float)
    rows = []

    tasks = [
        ("ARIMA", lambda: __import__(
            "models.arima_model", fromlist=["fit_predict"]
        ).fit_predict(s, test_size, 7)),

        ("SARIMA", lambda: __import__(
            "models.sarima_model", fromlist=["fit_predict"]
        ).fit_predict(s, test_size, 7)),

        ("LSTM", lambda: __import__(
            "models.lstm_model", fromlist=["fit_predict"]
        ).fit_predict(s, test_size, 7)),

        ("GRU", lambda: __import__(
            "models.gru_model", fromlist=["fit_predict"]
        ).fit_predict(s, test_size, 7)),
    ]

    for name, fn in tasks:
        try:
            with st.spinner(f"Evaluating {name}..."):
                actual, pred, *_ = fn()
                actual = actual.iloc[-len(pred):]

                rows.append({
                    "Model": name,
                    **regression_metrics(actual.values, pred)
                })

        except Exception as e:
            st.warning(f"{name} failed: {e}")

    try:
        from models.xgboost_model import fit_predict

        with st.spinner("Evaluating XGBoost..."):
            actual, pred, _, _, idx = fit_predict(df, test_size, 7)

            rows.append({
                "Model": "XGBoost",
                **regression_metrics(actual.values, pred)
            })

    except Exception as e:
        st.warning(f"XGBoost failed: {e}")

    if rows:
        result = pd.DataFrame(rows).sort_values("RMSE")

        st.subheader("Model Performance Results")

        st.dataframe(result, use_container_width=True)

        st.subheader("MAE and RMSE Comparison")

        st.bar_chart(
            result.set_index("Model")[["MAE", "RMSE"]]
        )

        st.success(
            f"Best performing model by RMSE: {result.iloc[0]['Model']}"
        )

        st.caption(
            "Best historical holdout RMSE is not a guarantee "
            "of future performance."
        )
