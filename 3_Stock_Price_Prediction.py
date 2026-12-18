import streamlit as st
import pandas as pd
from utils.data_collection import fetch_stock_data, STOCKS
from utils.visualization import forecast_chart
from utils.evaluation import regression_metrics
st.title("Stock Price Prediction")
ticker=st.selectbox("Stock",list(STOCKS.values()))
model_name=st.selectbox("Forecasting model",["ARIMA","SARIMA","LSTM","GRU","XGBoost"])
horizon=st.selectbox("Future trading days",[7,15,30,60])
start=st.date_input("History start",value=__import__("datetime").date(2017,1,1))
end=st.date_input("History end",value=__import__("datetime").date.today())
if start>=end: st.error("Start must precede end."); st.stop()
df=fetch_stock_data(ticker,str(start),str(end))
if len(df)<160: st.warning("Use at least 160 daily observations for reliable model fitting."); st.stop()
if st.button("Train model and forecast"):
    test_size=max(30,min(90,int(len(df)*0.2)))
    series=df["Close"].astype(float)
    try:
        with st.spinner(f"Training {model_name}..."):
            if model_name=="ARIMA":
                from models.arima_model import fit_predict
                actual,pred,future,_=fit_predict(series,test_size,horizon)
                future_idx=pd.bdate_range(df.index[-1]+pd.offsets.BDay(1),periods=horizon)
            elif model_name=="SARIMA":
                from models.sarima_model import fit_predict
                actual,pred,future,_=fit_predict(series,test_size,horizon)
                future_idx=pd.bdate_range(df.index[-1]+pd.offsets.BDay(1),periods=horizon)
            elif model_name=="LSTM":
                from models.lstm_model import fit_predict
                actual,pred,future,_=fit_predict(series,test_size,horizon)
                actual=actual.iloc[-len(pred):]
                future_idx=pd.bdate_range(df.index[-1]+pd.offsets.BDay(1),periods=horizon)
            elif model_name=="GRU":
                from models.gru_model import fit_predict
                actual,pred,future,_=fit_predict(series,test_size,horizon)
                actual=actual.iloc[-len(pred):]
                future_idx=pd.bdate_range(df.index[-1]+pd.offsets.BDay(1),periods=horizon)
            else:
                from models.xgboost_model import fit_predict
                actual,pred,future,_,actual_idx=fit_predict(df,test_size,horizon)
                actual.index=actual_idx
                future_idx=pd.bdate_range(df.index[-1]+pd.offsets.BDay(1),periods=horizon)
        metrics=regression_metrics(actual.values,pred)
        st.subheader("Holdout performance")
        st.dataframe(pd.DataFrame([metrics],index=[model_name]))
        st.plotly_chart(forecast_chart(df.iloc[:-test_size],actual,pred),use_container_width=True)
        future_series=pd.Series(future,index=future_idx,name="Predicted Close")
        st.subheader("Future forecast")
        st.line_chart(future_series)
        st.dataframe(future_series.to_frame())
        st.download_button("Download forecast CSV",future_series.to_csv().encode(),file_name=f"{ticker}_{model_name}_forecast.csv")
        st.caption("Future dates use business-day approximations; exchange holidays are not removed. Forecasts are estimates only.")
    except Exception as exc:
        st.exception(exc)
