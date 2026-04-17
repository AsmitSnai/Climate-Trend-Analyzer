# 🌍 Climate Trend & Anomaly Analyzer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Isolation%20Forest-orange)
![Framework](https://img.shields.io/badge/Framework-Streamlit-red)

## 📌 Project Overview
A comprehensive Data Science and Machine Learning pipeline designed to analyze decades of longitudinal climate data. This project isolates global warming trends from seasonal noise and uses Unsupervised Machine Learning to detect extreme weather anomalies.

## 🎯 Problem Statement & Industry Relevance
Governments and smart city planners struggle to differentiate between standard seasonal weather variations and long-term climate shifts. This tool automates time-series decomposition and anomaly detection, allowing environmental agencies to track secular warming trends and allocate resources for extreme weather events.

## ⚙️ Tech Stack
* **Data Processing:** Pandas, NumPy
* **Statistical Modeling:** Statsmodels (Seasonal Decompose)
* **Machine Learning:** Scikit-Learn (Isolation Forests)
* **Visualization:** Plotly, Streamlit

## 🚀 How to Run Locally
1. Clone the repository: `git clone https://github.com/YourUsername/Climate-Trend-Analyzer.git`
2. Install dependencies: `pip install -r requirements.txt`
3. Run the dashboard: `streamlit run app/main.py`
*(Note: The app will automatically generate 20 years of synthetic climate data on first run).*

## 📊 Features & Results
* **Data Simulation Engine:** Generates realistic multi-variable weather data with embedded secular trends.
* **Rolling Averages:** Smooths out daily volatility.
* **Trend Extraction:** Mathematically isolates long-term warming trajectories.
* **Automated Anomaly Detection:** Flags extreme heatwaves or unnatural drops in temperature using Isolation Forests.

## 👨‍💻 Author
**[Your Name]** - Data Science Student looking for Data Analyst / ML opportunities.
[LinkedIn Profile Link] | [Live App Link]