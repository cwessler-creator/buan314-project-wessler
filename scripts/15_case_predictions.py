"""Step 15: predictions from model 1 (share_late) and model 2 (bad_day) for three cases set by the analyst.

Uses the fitted estimates saved by scripts 13 and 14 (output/tables/13_share_late_estimates.csv and
14_bad_day_estimates.csv) and the same predictor coding (Monday and January as comparison categories). Predictions are
not adjusted, rounded or capped. Each predictor value is checked against the smallest and largest value among the
58,456 airport-days the models were fitted on, and its percentile there is reported. Changes no data.

Writes:
- output/tables/15_case_predictions.csv: the three cases, both predictions and any value outside the data's range
- output/tables/15_case_range_check.csv: each case's value for each numeric predictor, the data's range and percentile

Run from the project folder:  python3 scripts/15_case_predictions.py
"""
import importlib.util
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("model1", HERE / "13_model_share_late.py")
model1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(model1)

ROOT = HERE.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
TABLES = ROOT / "output" / "tables"
NUMERIC = model1.NUMERIC

# the analyst's three cases (day_of_week: Monday = 1; month: January = 1)
CASES = pd.DataFrame([
    {"Case": "Busiest hub after a rough week", "share_late_7d_lag2": 0.30, "share_late_lag2": 0.35,
     "mean_delay_lag2": 22, "cancel_share_lag2": 0.05, "flights_scheduled": 980, "day_of_week": 5, "month": 6},
    {"Case": "Typical mid-size airport", "share_late_7d_lag2": 0.18, "share_late_lag2": 0.17,
     "mean_delay_lag2": 3, "cancel_share_lag2": 0.01, "flights_scheduled": 236, "day_of_week": 3, "month": 10},
    {"Case": "Large airport two days after a storm", "share_late_7d_lag2": 0.43, "share_late_lag2": 0.60,
     "mean_delay_lag2": 56, "cancel_share_lag2": 0.20, "flights_scheduled": 430, "day_of_week": 4, "month": 12},
])


def main():
    d = pd.read_parquet(DATA)
    m = d[d[["share_late"] + NUMERIC + list(model1.BASE)].notna().all(axis=1)]
    assert len(m) == 58456

    x = model1.design(CASES)
    b1 = pd.read_csv(TABLES / "13_share_late_estimates.csv").set_index("Term").Estimate
    b2 = pd.read_csv(TABLES / "14_bad_day_estimates.csv").set_index("Term").Estimate
    assert list(b1.index) == list(x.columns) == list(b2.index)
    p1, p2 = x @ b1, x @ b2

    rng, flags = [], []
    for _, c in CASES.iterrows():
        out = []
        for v in NUMERIC:
            col = m[v].astype(float)
            lo, hi, val = col.min(), col.max(), c[v]
            inside = lo <= val <= hi
            rng.append({"Case": c.Case, "Predictor": v, "Case value": val, "Smallest in data": lo, "Largest in data": hi,
                        "Percentile in data (share of rows at or below)": round(100 * (col <= val).mean(), 2),
                        "Rows": len(col), "Outside range": "no" if inside else "YES"})
            if not inside:
                out.append(f"{v} = {val} (data: {lo:g} to {hi:g})")
        flags.append("; ".join(out) if out else "none")
    pd.DataFrame(rng).to_csv(TABLES / "15_case_range_check.csv", index=False)

    t = CASES.copy()
    t["day_of_week"] = t.day_of_week.map(lambda i: model1.DAYS[i - 1])
    t["month"] = t.month.map(lambda i: model1.MONTHS[i - 1])
    t["Model 1: predicted share_late"] = p1.values
    t["Model 1: predicted share late (%)"] = (100 * p1).round(2).values
    t["Model 2: predicted probability of bad_day"] = p2.values
    t["Predictor values outside the data's range"] = flags
    t.to_csv(TABLES / "15_case_predictions.csv", index=False)

    with pd.option_context("display.width", 250, "display.max_columns", 30):
        print(t.to_string(index=False))
        print()
        print(pd.DataFrame(rng).to_string(index=False))
    for name, b in (("model 1", b1), ("model 2", b2)):
        print(f"\n{name}, case 3 contributions:")
        print((x.iloc[2] * b)[x.iloc[2] != 0].to_string())


if __name__ == "__main__":
    main()
