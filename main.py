import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
# --- 1. Synthetic Data Generation ---
np.random.seed(42)  # for reproducibility
dates = pd.date_range(start='2022-01-01', periods=365)
# Simulate user engagement (e.g., daily website visits) with seasonality and trend
trend = np.linspace(100, 200, 365)  # Linearly increasing trend
seasonality = 20 * np.sin(2 * np.pi * np.arange(365) / 365) # Yearly seasonality
noise = np.random.normal(0, 15, 365) # Random noise
engagement = trend + seasonality + noise
df = pd.DataFrame({'Date': dates, 'Engagement': engagement})
df = df.set_index('Date')
# --- 2. Time Series Decomposition ---
decomposition = seasonal_decompose(df['Engagement'], model='additive', period=30) # Assuming roughly monthly seasonality
# --- 3. Visualization and Saving ---
plt.figure(figsize=(12, 8))
decomposition.plot()
plt.tight_layout()
output_filename = 'time_series_decomposition.png'
plt.savefig(output_filename)
print(f"Plot saved to {output_filename}")
# --- 4.  Churn Prediction (Illustrative) ---
#  This section is a simplified example.  A robust churn prediction model would require more sophisticated techniques.
# We'll use the trend component to illustrate a potential approach.  A significant drop in the trend could indicate potential churn.
trend_data = decomposition.trend
# Example: Identify potential churn if trend drops below a threshold
churn_threshold = 120
potential_churn_dates = trend_data[trend_data < churn_threshold].index
print("\nPotential churn dates (based on simplified trend analysis):")
print(potential_churn_dates)
# --- 5. (Optional) Further Analysis ---
# Explore other aspects of the data: autocorrelation, ARIMA modeling, etc.  This example focuses on seasonal decomposition.
# Note:  For a real-world application, you would need to replace the synthetic data with your actual website engagement data.
# You would also need to refine the churn prediction model based on domain expertise and more advanced time series techniques.