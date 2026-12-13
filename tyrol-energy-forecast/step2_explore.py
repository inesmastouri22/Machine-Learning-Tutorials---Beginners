"""
Step 2 - Explore the data

We look at the data with simple numbers and 3 charts.
Charts are saved in the "figures" folder.
"""

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/energy_demand.csv", parse_dates=["date"])

# 1. Quick look
print(df.info())
print(df.describe().round(1))
print("Missing values:\n", df.isna().sum())

# 2. Chart 1: demand over time
plt.figure(figsize=(10, 4))
plt.plot(df["date"], df["demand_mwh"], linewidth=0.8)
plt.title("Daily electricity demand")
plt.xlabel("Date")
plt.ylabel("Demand (MWh)")
plt.tight_layout()
plt.savefig("figures/1_demand_over_time.png")

# 3. Chart 2: colder days = more demand
plt.figure(figsize=(6, 4))
plt.scatter(df["temperature"], df["demand_mwh"], s=5, alpha=0.5)
plt.title("Temperature vs demand")
plt.xlabel("Temperature (°C)")
plt.ylabel("Demand (MWh)")
plt.tight_layout()
plt.savefig("figures/2_temperature_vs_demand.png")

# 4. Chart 3: average demand per weekday
df["weekday"] = df["date"].dt.day_name()
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
avg = df.groupby("weekday")["demand_mwh"].mean().reindex(order)

plt.figure(figsize=(7, 4))
avg.plot(kind="bar")
plt.title("Average demand per weekday")
plt.ylabel("Demand (MWh)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("figures/3_demand_per_weekday.png")

print("\nSaved 3 charts in the figures folder")
