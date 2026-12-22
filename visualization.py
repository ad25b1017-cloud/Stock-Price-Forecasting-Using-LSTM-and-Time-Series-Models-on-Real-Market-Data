import plotly.graph_objects as go
from plotly.subplots import make_subplots

def price_chart(df, title="Historical closing price"):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close", mode="lines"))
    for col in ["SMA_20", "SMA_50", "SMA_200"]:
        if col in df:
            fig.add_trace(go.Scatter(x=df.index, y=df[col], name=col, mode="lines"))
    fig.update_layout(title=title, xaxis_title="Date", yaxis_title="Price", hovermode="x unified", template="plotly_dark")
    return fig

def forecast_chart(train, actual, predicted, future=None, title="Forecast"):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=train.index, y=train["Close"], name="Training history"))
    if actual is not None:
        fig.add_trace(go.Scatter(x=actual.index, y=actual.values, name="Actual test"))
    if predicted is not None:
        idx = actual.index if actual is not None else range(len(predicted))
        fig.add_trace(go.Scatter(x=idx, y=predicted, name="Predicted", line=dict(dash="dash")))
    if future is not None:
        fig.add_trace(go.Scatter(x=future.index, y=future.values, name="Future forecast", line=dict(dash="dot")))
    fig.update_layout(title=title, xaxis_title="Date", yaxis_title="Price", template="plotly_dark", hovermode="x unified")
    return fig
