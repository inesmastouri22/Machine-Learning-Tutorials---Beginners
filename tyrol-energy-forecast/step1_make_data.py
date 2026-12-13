"""
Step 1 - Create the dataset

We create 3 years of daily electricity demand for a Tyrol-like region.
The data is SIMULATED, but it follows real patterns:
  - more electricity in cold winter days (heating)
  - less electricity on weekends and public holidays
"""

import numpy as np
import pandas as pd

np.random.seed(42)  # same random numbers every time

# 1. One row per day
dates = pd.date_range("2022-01-01", "2024-12-31", freq="D")
day_of_year = dates.dayofyear

# 2. Temperature: cold in January, warm in July (in °C)
temperature = 8 - 10 * np.cos(2 * np.pi * (day_of_year - 15) / 365)
temperature = temperature + np.random.normal(0, 3, len(dates))

# 3. Weekend and holiday flags (1 = yes, 0 = no)
is_weekend = (dates.dayofweek >= 5).astype(int)
holidays = ["01-01", "01-06", "05-01", "08-15", "10-26", "11-01", "12-08", "12-25", "12-26"]
is_holiday = dates.strftime("%m-%d").isin(holidays).astype(int)

# 4. Electricity demand in MWh
demand = (
    5000                                   # base demand
    + 60 * np.maximum(15 - temperature, 0)  # heating when it is cold
    - 600 * is_weekend                     # less demand on weekends
    - 800 * is_holiday                     # less demand on holidays
    + np.random.normal(0, 150, len(dates))  # random noise
)

# 5. Save as a table
df = pd.DataFrame({
    "date": dates,
    "temperature": temperature.round(1),
    "is_weekend": is_weekend,
    "is_holiday": is_holiday,
    "demand_mwh": demand.round(0),
})
df.to_csv("data/energy_demand.csv", index=False)

print(df.head())
print(f"\nSaved {len(df)} rows to data/energy_demand.csv")
