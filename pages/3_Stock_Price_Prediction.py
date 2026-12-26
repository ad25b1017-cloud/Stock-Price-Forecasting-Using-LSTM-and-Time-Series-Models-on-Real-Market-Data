
import streamlit as st
import pandas as pd

from utils.data_collection import fetch_stock_data, STOCKS
from utils.visualization import forecast_chart
from utils.evaluation import regression_metrics


st.title("Stock Price Prediction")

ticker = st.selectbox("Stock", list(STOCKS.values()))

model_name = st.selectbox(
    "Forecasting model",
    ["ARIMA", "SARIMA", "LSTM", "GRU", "XGBoost"]
)

horizon = st.selectbox(
    "Future trading days",
    [7, 15, 30, 60]
)

start = st.date_input(
    "History start",
    value=__import__("datetime").date(2018, 1, 1)
)

end = st.date_input(
    "History end",
    value=__import__("datetime").date.today()
)

if start >= end:
    st.error("Start date must be earlier than end date.")
    st.stop()

if st.button("Train model and forecast"):

    try:
        with st.spinner("Loading stock data..."):
            df = fetch_stock_data(
                ticker,
                str(start),
                str(end)
            )

        st.write(f"Dataset observations: {len(df)}")

        if len(df) < 160:
            st.warning(
                "Please select a date range containing at least "
                "160 daily observations."
            )
            st.stop()

        test_size = max(30, min(90, int(len(df) * 0.2)))

        series = df["Close"].astype(float)

        if len(series) <= test_size + 10:
            st.error("Not enough observations for the selected test period.")
            st.stop()

        with st.spinner(f"Training {model_name} model..."):

            if model_name == "ARIMA":
                from models.arima_model import fit_predict

                actual, pred, future, model = fit_predict(
                    series, test_size, horizon
                )

            elif model_name == "SARIMA":
                from models.sarima_model import fit_predict

                actual, pred, future, model = fit_predict(
                    series, test_size, horizon
                )

            elif model_name == "LSTM":
                from models.lstm_model import fit_predict

                actual, pred, future, model = fit_predict(
                    series, test_size, horizon
                )

            elif model_name == "GRU":
                from models.gru_model import fit_predict

                actual, pred, future, model = fit_predict(
                    series, test_size, horizon
                )

            else:
                from models.xgboost_model import fit_predict

                actual, pred, future, model, actual_idx = fit_predict(
                    df, test_size, horizon
                )

                actual.index = actual_idx

        # Standardize prediction arrays
        actual = pd.Series(actual).astype(float)
        pred = pd.Series(
            getattr(pred, "values", pred),
            index=actual.index,
            name="Predicted Close"
        )

        # Verify prediction alignment
        if len(actual) != len(pred):
            raise ValueError(
                f"Prediction mismatch: {len(actual)} actual values "
                f"and {len(pred)} predictions."
            )

        if not actual.index.equals(pred.index):
            raise ValueError("Actual and predicted dates do not match.")

        # Previous closing price before the first test observation
        first_test_date = actual.index[0]
        previous_data = series.loc[series.index < first_test_date]

        if previous_data.empty:
            raise ValueError("Could not find the previous closing price.")

        previous_close = float(previous_data.iloc[-1])

        # Calculate evaluation metrics
        metrics = regression_metrics(
            actual.values,
            pred.values,
            previous_close=previous_close
        )

        st.success(f"{model_name} model trained successfully.")

        st.subheader("Holdout performance")

        st.caption(
            f"Evaluation observations: {len(actual)} | "
            f"Previous closing price: {previous_close:.2f}"
        )

        st.dataframe(
            pd.DataFrame([metrics], index=[model_name]),
            use_container_width=True
        )

        st.subheader("Actual vs predicted prices")

        st.plotly_chart(
            forecast_chart(
                df.loc[df.index < first_test_date],
                actual,
                pred
            ),
            use_container_width=True
        )

        # Future forecast
        st.subheader("Future forecast")

        if isinstance(future, pd.Series):
            future_series = future.copy()
            future_series.name = "Predicted Close"
        else:
            future_values = getattr(future, "values", future)

            future_dates = pd.bdate_range(
                start=df.index[-1] + pd.offsets.BDay(1),
                periods=horizon
            )

            future_series = pd.Series(
                future_values,
                index=future_dates,
                name="Predicted Close"
            )

        if len(future_series) != horizon:
            raise ValueError("Unexpected number of future forecast values.")

        st.line_chart(future_series)

        st.dataframe(
            future_series.to_frame(),
            use_container_width=True
        )

        # Download forecast
        st.download_button(
            "Download forecast CSV",
            future_series.to_csv().encode("utf-8"),
            file_name=f"{ticker}_{model_name}_forecast.csv",
            mime="text/csv"
        )

        st.caption(
            "Future dates use business-day approximations. "
            "Exchange holidays are not removed. "
            "Stock forecasts are estimates and are not guaranteed."
        )

    except Exception as exc:
        st.error("Unable to complete the prediction.")
        st.exception(exc)
