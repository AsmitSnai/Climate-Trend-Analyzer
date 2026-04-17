import pandas as pd
import numpy as np
import os

def generate_climate_data(filepath="data/simulated_climate_data.csv", years=20):
    np.random.seed(42)
    date_rng = pd.date_range(start='1/1/2000', end=f'12/31/{2000+years-1}', freq='D')
    
    # Base temperature with a sine wave for seasonality
    time_steps = np.arange(len(date_rng))
    seasonality = 10 * np.sin(2 * np.pi * time_steps / 365.25)
    
    # Global warming trend (approx 0.05 degrees increase per year)
    trend = (time_steps / 365.25) * 0.05 
    
    # Base temperature around 15 degrees Celsius + noise
    base_temp = 15 + seasonality + trend + np.random.normal(0, 2, len(date_rng))
    
    # Precipitation (random bursts)
    precipitation = np.random.exponential(scale=2.0, size=len(date_rng))
    precipitation[precipitation < 1.0] = 0 # Lots of dry days
    
    df = pd.DataFrame(date_rng, columns=['Date'])
    df['Temperature_C'] = base_temp
    df['Precipitation_mm'] = precipitation
    df['Humidity_pct'] = np.clip(np.random.normal(60, 15, len(date_rng)), 10, 100)
    
    # Inject synthetic anomalies (e.g., extreme heatwaves)
    anomaly_indices = np.random.choice(len(df), size=int(len(df)*0.01), replace=False)
    df.loc[anomaly_indices, 'Temperature_C'] += np.random.normal(10, 3, len(anomaly_indices))
    
    # Save data
    os.makedirs('data', exist_ok=True)
    df.to_csv(filepath, index=False)
    print(f"Data successfully generated at {filepath}")
    return df

if __name__ == "__main__":
    generate_climate_data()