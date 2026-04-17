import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import sys
import os

# Ensure src module can be imported correctly from the app folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.data_generator import generate_climate_data
from src.analyzer import load_and_preprocess, analyze_trend, detect_anomalies

# Page Configuration
st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

st.title("🌍 Climate Trend & Anomaly Analyzer")
st.markdown("A Machine Learning dashboard analyzing long-term climate data.")

data_path = "data/simulated_climate_data.csv"

# Button to generate data if it doesn't already exist
if not os.path.exists(data_path):
    with st.spinner("Generating 20 years of simulated climate data..."):
        generate_climate_data(data_path)

# Load Data
df = load_and_preprocess(data_path)

# Top Level Metrics Layout
col1, col2, col3 = st.columns(3)
col1.metric("Total Days Recorded", len(df))
col2.metric("Average Temperature", f"{df['Temperature_C'].mean():.2f} °C")
col3.metric("Max Temperature Recorded", f"{df['Temperature_C'].max():.2f} °C")

st.divider()

# --------------------------------------------------
# Exploratory Data Analysis Section
# --------------------------------------------------
st.subheader("📈 Exploratory Data Analysis")

# Create the line chart WITHOUT the opacity argument
fig_temp = px.line(df.reset_index(), x='Date', y='Temperature_C', title='Daily Temperature Over Time')

# Update the opacity using update_traces to prevent version conflicts
fig_temp.update_traces(opacity=0.5)

# Add rolling average overlay
df['Rolling_Avg'] = df['Temperature_C'].rolling(window=365).mean()
fig_temp.add_trace(go.Scatter(x=df.index, y=df['Rolling_Avg'], mode='lines', name='1-Year Rolling Avg', line=dict(color='red', width=2)))

st.plotly_chart(fig_temp, use_container_width=True)

# --------------------------------------------------
# Trend Analysis Section
# --------------------------------------------------
st.subheader("🔍 Climate Trend Decomposition")
st.write("Extracting the underlying global warming trend using Statistical Decomposition.")
decomposition = analyze_trend(df)
fig_trend = px.line(x=df.index, y=decomposition.trend, title='Isolated Long-Term Temperature Trend', labels={'y': 'Trend (°C)', 'x': 'Date'})
st.plotly_chart(fig_trend, use_container_width=True)

# --------------------------------------------------
# Anomaly Detection Section
# --------------------------------------------------
st.subheader("🚨 Extreme Weather Anomaly Detection")
st.write("Using Isolation Forest (Machine Learning) to automatically flag extreme weather events.")
anomalies = detect_anomalies(df)

fig_anom = px.scatter(df.reset_index(), x='Date', y='Temperature_C', color='Anomaly', 
                      color_discrete_map={1: 'blue', -1: 'red'},
                      title='Extreme Temperature Anomalies Detected by ML')
st.plotly_chart(fig_anom, use_container_width=True)

# Expandable data table for detailed anomaly viewing
with st.expander("View Anomaly Data (Extreme Events)"):
    st.dataframe(anomalies[['Temperature_C', 'Precipitation_mm']].sort_values(by='Temperature_C', ascending=False))