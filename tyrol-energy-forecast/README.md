# ⚡ Tyrol Electricity Demand Forecast

A simple, beginner-friendly machine learning project.
It predicts **daily electricity demand** from temperature, weekends and public holidays.

Energy companies (like hydropower and grid operators in Tyrol) use forecasts like this
to plan how much electricity to produce each day.

## Project steps

| Step | File | What it does |
|------|------|--------------|
| 1 | `step1_make_data.py` | Creates 3 years of daily data (2022–2024) |
| 2 | `step2_explore.py` | Explores the data with 3 charts |
| 3 | `step3_train_model.py` | Trains 2 models and compares them |

## Results

| Model | Average error (MAE) |
|-------|---------------------|
| Linear Regression | ~130 MWh |
| Random Forest | ~131 MWh |

Average demand is about 5,300 MWh, so the error is only about **2.5%**.
Both models perform the same, so the **simpler model is enough** here.

![Real vs predicted](figures/4_real_vs_predicted.png)

## Key findings

- Cold days need more electricity (heating).
- Demand is lower on weekends and public holidays.
- Temperature is the most important input.

## How to run

```bash
pip install -r requirements.txt
python step1_make_data.py
python step2_explore.py
python step3_train_model.py
```

## About the data

The data is **simulated** with realistic patterns (seasons, weekends, Austrian holidays).
This keeps the project simple and easy to run.

**Next step:** replace it with real Austrian load data from the ENTSO-E Transparency Platform.

## Tools

Python · pandas · matplotlib · scikit-learn
