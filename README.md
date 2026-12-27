# Stock Price Forecasting Using LSTM and Time-Series Models on Real Market Data

A machine learning and time-series forecasting project that analyzes historical Indian stock market data and predicts future stock prices using ARIMA, SARIMA, LSTM, GRU, and XGBoost models.

The project provides an interactive **Streamlit dashboard** with a modern, colorful fintech-inspired interface, historical stock analysis, technical indicators, model evaluation, and future price forecasting.

## Project Overview

Stock price forecasting is an important application of time-series analysis and machine learning. This project explores different statistical and deep learning approaches to analyze historical stock market trends and forecast future prices.

Historical market data is collected from Yahoo Finance using `yfinance`. Multiple forecasting models are trained and evaluated using chronological historical data splits.

## Features

- Historical NSE stock data collection using Yahoo Finance.
- Open, High, Low, Close, and Volume (OHLCV) analysis.
- Technical indicators including SMA, EMA, RSI, MACD, Bollinger Bands, and rolling volatility.
- Interactive charts using Plotly.
- Stock price forecasting using five models.
- Historical holdout performance evaluation.
- Model comparison using MAE, RMSE, MAPE, and directional accuracy where available.
- Future stock price forecasting.
- Downloadable historical datasets and forecast results in CSV format.
- Modern Streamlit dashboard with a consistent purple-blue gradient theme.
- Interactive sidebar, styled metrics, charts, tables, and input controls.

## Machine Learning and Forecasting Models

| Model | Description |
|---|---|
| ARIMA | Statistical time-series forecasting model |
| SARIMA | Seasonal extension of ARIMA |
| LSTM | Long Short-Term Memory neural network |
| GRU | Gated Recurrent Unit neural network |
| XGBoost | Gradient boosting machine learning model |

All models are evaluated using historical observations that occur after their training data.

## Technologies Used

- **Programming Language:** Python 3.13
- **Frontend:** Streamlit
- **Data Collection:** Yahoo Finance, yfinance
- **Data Processing:** Pandas, NumPy
- **Data Visualization:** Plotly, Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn, XGBoost
- **Deep Learning:** TensorFlow / Keras
- **Statistical Forecasting:** Statsmodels
- **Version Control:** Git and GitHub

## Application Pages

### 1. Home Dashboard
Provides an overview of the project and historical stock price information.

### 2. Stock Data Explorer
Allows users to select a stock, choose a date range, view historical OHLCV data, and download the dataset.

### 3. Exploratory Data Analysis
Provides interactive visualizations of:
- Historical closing prices
- Trading volume
- Daily returns
- RSI and MACD indicators
- Feature correlation

### 4. Stock Price Prediction
Allows users to select a forecasting model, configure the forecasting horizon, train the model, evaluate historical predictions, and view future forecasts.

### 5. Model Comparison
Evaluates the available forecasting models using a common chronological holdout period and compares their performance metrics.

### 6. About Project
Provides information about the project objectives, methodology, technologies, and limitations.

## Sample Stock Datasets

The project includes sample historical datasets for:

- Reliance Industries (`RELIANCE.NS`)
- Infosys (`INFY.NS`)

Additional NSE stocks can be selected through the application, subject to Yahoo Finance data availability.

## Project Structure

```text
Stock-Price-Forecasting/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── RELIANCE.NS_*.csv
│   └── INFY.NS_*.csv
│
├── models/
│   ├── arima_model.py
│   ├── sarima_model.py
│   ├── lstm_model.py
│   ├── gru_model.py
│   └── xgboost_model.py
│
├── pages/
│   ├── 1_Stock_Data_Explorer.py
│   ├── 2_Exploratory_Data_Analysis.py
│   ├── 3_Stock_Price_Prediction.py
│   ├── 4_Model_Comparison.py
│   └── 5_About_Project.py
│
└── utils/
    ├── data_collection.py
    ├── preprocessing.py
    ├── evaluation.py
    ├── visualization.py
    └── theme.py
```

## Installation and Setup (Windows)

### Prerequisites
- Python 3.13
- Git
- Internet connection

### Step 1: Clone the repository

```powershell
git clone https://github.com/ad25b1017-cloud/Stock-Price-Forecasting-Using-LSTM-and-Time-Series-Models-on-Real-Market-Data.git
```

### Step 2: Open the project folder

```powershell
cd Stock-Price-Forecasting-Using-LSTM-and-Time-Series-Models-on-Real-Market-Data
```

### Step 3: Create a virtual environment

```powershell
py -3.13 -m venv .venv
```

### Step 4: Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 6: Run the application

```powershell
python -m streamlit run app.py
```

The application will open in your default browser. If it does not, open the local URL displayed in the terminal.

## Methodology

The project follows these main stages:

1. **Data Collection:** Historical stock market data is retrieved using Yahoo Finance.
2. **Data Preprocessing:** Data is cleaned, prepared, and transformed for model training.
3. **Feature Engineering:** Technical indicators and relevant historical features are calculated.
4. **Model Training:** Statistical, machine learning, and deep learning models are trained.
5. **Model Evaluation:** Predictions are compared against actual historical values using a chronological holdout dataset.
6. **Future Forecasting:** Selected models generate forecasts for future trading sessions.
7. **Visualization:** Results are displayed through interactive Streamlit charts and tables.

## Model Evaluation Metrics

The project uses the following evaluation metrics:

- **MAE (Mean Absolute Error):** Measures average absolute prediction error.
- **RMSE (Root Mean Squared Error):** Penalizes larger prediction errors.
- **MAPE (Mean Absolute Percentage Error):** Measures prediction error as a percentage where applicable.
- **Directional Accuracy:** Measures how often the predicted price movement direction matches the actual direction.

Lower MAE and RMSE generally indicate better historical prediction accuracy.

## Data and Methodological Considerations

- Yahoo Finance is a third-party data provider; data availability and freshness may vary.
- NSE-listed stocks commonly use the `.NS` ticker suffix.
- Chronological splitting is used to preserve the time-series order.
- Training transformations should be fitted using training data only.
- Historical holdout observations are used to evaluate forecasting performance.
- Technical indicators and lag-based features use historical information.

## Limitations

- Stock prices are affected by economic conditions, company announcements, market sentiment, and unexpected events.
- Historical prices alone cannot capture every factor influencing stock movements.
- Forecast accuracy may differ across stocks and market conditions.
- Recursive multi-step forecasting can accumulate prediction errors.
- SARIMA seasonal configurations may not suit every stock.
- Future trading dates may use business-day approximations and may not account for all exchange holidays.

## Future Enhancements

- Add more NSE-listed stocks and market indices.
- Incorporate financial news and sentiment analysis.
- Explore Transformer-based forecasting models.
- Improve hyperparameter optimization.
- Add real-time market monitoring.
- Deploy the application on a cloud platform.

## Disclaimer

This project is developed for educational and academic purposes as part of a final-year project.

Stock price forecasts are estimates based on historical data and model assumptions. They are not guaranteed to be accurate and should not be treated as investment recommendations or financial advice.

## Author

Developed as an academic project: **Stock Price Forecasting Using LSTM and Time-Series Models on Real Market Data**.