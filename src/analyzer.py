import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose
from sklearn.ensemble import IsolationForest

def load_and_preprocess(filepath="data/simulated_climate_data.csv"):
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'])
    df.set_index('Date', inplace=True)
    return df

def analyze_trend(df, column='Temperature_C', period=365):
    # Decompose time series into Trend, Seasonality, and Residuals
    decomposition = seasonal_decompose(df[column], model='additive', period=period)
    return decomposition

def detect_anomalies(df, column='Temperature_C', contamination=0.02):
    # Machine Learning Anomaly Detection using Isolation Forest
    model = IsolationForest(contamination=contamination, random_state=42)
    df['Anomaly'] = model.fit_predict(df[[column]])
    # Isolation forest returns -1 for anomalies, 1 for normal
    anomalies = df[df['Anomaly'] == -1]
    return anomalies