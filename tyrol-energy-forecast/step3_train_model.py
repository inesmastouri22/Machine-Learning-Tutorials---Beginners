"""
Step 3 - Train a model to predict demand

We compare 2 models:
  - Linear Regression (simple)
  - Random Forest (more flexible)
We train on 2022-2023 and test on 2024 (the "future").
"""

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

df = pd.read_csv("data/energy_demand.csv", parse_dates=["date"])

# 1. Inputs (features) and output (target)
features = ["temperature", "is_weekend", "is_holiday"]
target = "demand_mwh"

# 2. Split by time: past for training, 2024 for testing
train = df[df["date"] < "2024-01-01"]
test = df[df["date"] >= "2024-01-01"]

X_train, y_train = train[features], train[target]
X_test, y_test = test[features], test[target]

# 3. Train and evaluate both models
models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    mae = mean_absolute_error(y_test, predictions)
    print(f"{name}: average error = {mae:.0f} MWh")

# 4. Plot real vs predicted (Random Forest)
best = models["Random Forest"]
test = test.copy()
test["predicted"] = best.predict(X_test)

plt.figure(figsize=(10, 4))
plt.plot(test["date"], test[target], label="Real", linewidth=0.8)
plt.plot(test["date"], test["predicted"], label="Predicted", linewidth=0.8)
plt.title("Real vs predicted demand (2024)")
plt.xlabel("Date")
plt.ylabel("Demand (MWh)")
plt.legend()
plt.tight_layout()
plt.savefig("figures/4_real_vs_predicted.png")

# 5. Which input matters most?
importance = pd.Series(best.feature_importances_, index=features).sort_values()
plt.figure(figsize=(6, 3))
importance.plot(kind="barh")
plt.title("What drives electricity demand?")
plt.xlabel("Importance")
plt.tight_layout()
plt.savefig("figures/5_feature_importance.png")

print("\nSaved 2 charts in the figures folder")
