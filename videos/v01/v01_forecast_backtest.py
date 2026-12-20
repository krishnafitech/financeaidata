"""Backtest: Holt-Winters against three simple baselines on synthetic monthly revenue.

Run one step at a time:

  python v01_forecast_backtest.py data      build the 12 revenue series and save revenue.csv
  python v01_forecast_backtest.py test      forecast the last 6 months, show the error of each method
  python v01_forecast_backtest.py series    the same, series by series
  python v01_forecast_backtest.py seeds     repeat on 20 different datasets
  python v01_forecast_backtest.py short     train on 24 months instead of 39
  python v01_forecast_backtest.py flat      data with no trend and no season

All data is synthetic. Nothing here comes from a real planning model.
"""
import sys
import warnings

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

warnings.filterwarnings("ignore")
pd.set_option("display.width", 160, "display.max_columns", 20)

MONTHS, TRAIN, TEST = 45, 39, 6
ACCOUNTS = ["Subscription", "Services", "Hardware"]
ENTITIES = ["North", "South", "East", "West"]
METHODS = ["12-month average", "Same month last year", "Last year + 5%", "Holt-Winters"]


def revenue(seed):
    """12 series with growth, a yearly season, a December lift and 3% noise."""
    r, t, out = np.random.default_rng(seed), np.arange(MONTHS), {}
    for a in ACCOUNTS:
        for e in ENTITIES:
            start = r.uniform(40, 160)
            growth = r.uniform(0.024, 0.154)          # per year
            swing = r.uniform(0.05, 0.20)
            december = r.uniform(0.00, 0.12)
            peak = r.uniform(0, 2 * np.pi)
            y = start * (1 + growth) ** (t / 12) * (1 + swing * np.sin(2 * np.pi * t / 12 + peak))
            y = np.where(t % 12 == 11, y * (1 + december), y) * r.normal(1, 0.03, MONTHS)
            out[f"{a} {e}"] = y
    return pd.DataFrame(out, index=pd.period_range("2023-01", periods=MONTHS, freq="M"))


def flat(seed):
    """12 series with no trend and no season, only 8% noise."""
    r = np.random.default_rng(seed)
    return pd.DataFrame({f"Flat {i + 1}": r.uniform(40, 160) * r.normal(1, 0.08, MONTHS) for i in range(12)},
                        index=pd.period_range("2023-01", periods=MONTHS, freq="M"))


def forecasts(history):
    """Four forecasts for the next 6 months from one series."""
    h = np.asarray(history)
    model = ExponentialSmoothing(h, trend="add", seasonal="add", seasonal_periods=12,
                                 initialization_method="estimated").fit()
    return {"12-month average": np.full(TEST, h[-12:].mean()),
            "Same month last year": h[-12:-12 + TEST],
            "Last year + 5%": h[-12:-12 + TEST] * 1.05,
            "Holt-Winters": np.asarray(model.forecast(TEST))}


def mape(forecast, actual):
    return 100 * np.mean(np.abs(forecast - actual) / actual)


def backtest(data, train=TRAIN):
    """Error of each method on the last 6 months, one row per series."""
    rows = {}
    for name in data:
        y = data[name].to_numpy()
        rows[name] = {m: mape(f, y[TRAIN:]) for m, f in forecasts(y[TRAIN - train:TRAIN]).items()}
    return pd.DataFrame(rows).T[METHODS]


def many(make, train=TRAIN, seeds=range(1, 21)):
    return pd.DataFrame([backtest(make(s), train).mean() for s in seeds], index=list(seeds))


def show(errors):
    for m, v in errors.items():
        print(f"  {m:<22}{v:5.1f}%")


def main(step):
    if step == "data":
        d = revenue(1)
        d.round(2).to_csv("revenue.csv", index_label="Month")
        print(f"{d.shape[1]} series, {d.shape[0]} months, saved to revenue.csv")
        print(d.iloc[:, :4].head(6).round(1))
    elif step == "test":
        print(f"Train on {TRAIN} months, test on the last {TEST}. Average error (MAPE):")
        show(backtest(revenue(1)).mean())
    elif step == "series":
        b = backtest(revenue(1))
        print(b.round(1))
        hw = b["Holt-Winters"]
        for m in METHODS[:3]:
            print(f"Holt-Winters beats {m} in {(hw < b[m]).sum()} of {len(b)} series")
    elif step == "seeds":
        r = many(revenue)
        print("Average error over 20 datasets:")
        show(r.mean())
        print(f"Holt-Winters runs from {r['Holt-Winters'].min():.1f}% to {r['Holt-Winters'].max():.1f}%, "
              f"lowest error in {(r.idxmin(axis=1) == 'Holt-Winters').sum()} of 20")
    elif step == "short":
        print("Same 20 datasets. Holt-Winters with 39 and with 24 months of history:")
        for n in (39, 24):
            print(f"  {n} months  {many(revenue, n)['Holt-Winters'].mean():.1f}%")
    elif step == "flat":
        r = many(flat)
        print("No trend, no season. Average error over 20 datasets:")
        show(r.mean())
        print(f"The 12-month average has the lowest error in {(r.idxmin(axis=1) == '12-month average').sum()} of 20")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
