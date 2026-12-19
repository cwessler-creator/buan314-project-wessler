"""Step 12: evidence for candidate predictors of share_late and bad_day (report only; fits nothing, changes no data).

Reads data/processed/airport_days.parquet. Writes to output/tables:
- 12_numeric_candidates.csv: for each numeric column, r with share_late (rows used), mean among bad days and among
  other days (each with its count), r with bad_day, and whether it is known at the moment of prediction.
- 12_categorical_candidates.csv: for day_of_week, month, origin and period (from year), the highest and lowest group
  on share late and on the bad-day rate (each with its count), and eta squared: the share of the target's variation
  that the group means account for (comparable to r squared for a numeric candidate).
- 12_candidate_pairs.csv: r between every pair of candidates known at the moment of prediction, with rows used.

Moment of prediction: the afternoon of the day before the flight date; outcomes are complete through two days before.

Run from the project folder:  python3 scripts/12_predictor_candidates.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
TABLES = ROOT / "output" / "tables"

# known the afternoon before? lags end two days before; the schedule is published in advance; same-day counts are not
KNOWN = {"flights_scheduled": "yes (published schedule)", "share_late_7d_lag2": "yes", "share_late_lag2": "yes",
         "mean_delay_lag2": "yes", "cancel_share_lag2": "yes",
         "mean_delay": "no (same day)", "cancel_share": "no (same day)", "n_late": "no (same day; numerator of share_late)",
         "flights_cancelled": "no (same day)", "flights_diverted": "no (same day)",
         "flights_with_result": "no (same day)"}


def main():
    d = pd.read_parquet(DATA)
    t = d[d.share_late.notna()].copy()
    t["sl"], t["bd"] = t.share_late.astype(float), t.bad_day.astype(float)

    rows = []
    for c, known in KNOWN.items():
        a = t[[c, "sl", "bd"]].astype(float).dropna()
        rows.append({"Variable": c, "Known at moment of prediction": known, "Rows used (n)": len(a),
                     "r with share_late": round(a[c].corr(a.sl), 4), "r squared": round(a[c].corr(a.sl) ** 2, 4),
                     "Mean on bad days": round(a[a.bd == 1][c].mean(), 4), "Bad days (n)": int((a.bd == 1).sum()),
                     "Mean on other days": round(a[a.bd == 0][c].mean(), 4), "Other days (n)": int((a.bd == 0).sum()),
                     "r with bad_day": round(a[c].corr(a.bd), 4)})
    num = pd.DataFrame(rows)
    num.to_csv(TABLES / "12_numeric_candidates.csv", index=False)

    t["period"] = np.where(t.year == 2019, "2019", "June 2021-July 2022")
    rows = []
    for c in ["day_of_week", "month", "origin", "period"]:
        g = t.groupby(c, observed=True).agg(n=("sl", "size"), sl=("sl", "mean"), bd=("bd", "mean"), nb=("bd", "sum"))
        hi, lo, bhi, blo = g.sl.idxmax(), g.sl.idxmin(), g.bd.idxmax(), g.bd.idxmin()
        eta = {v: ((t.groupby(c, observed=True)[v].transform("mean") - t[v].mean()) ** 2).sum()
               / ((t[v] - t[v].mean()) ** 2).sum() for v in ("sl", "bd")}
        rows.append({"Variable": c, "Groups": len(g), "Rows used (n)": len(t),
                     "Highest share late": f"{hi}: {100 * g.sl[hi]:.2f}% (n = {g.n[hi]:,})",
                     "Lowest share late": f"{lo}: {100 * g.sl[lo]:.2f}% (n = {g.n[lo]:,})",
                     "Gap (points)": round(100 * (g.sl[hi] - g.sl[lo]), 2), "Eta squared, share_late": round(eta["sl"], 4),
                     "Highest bad-day rate": f"{bhi}: {100 * g.bd[bhi]:.1f}% ({int(g.nb[bhi]):,} of {g.n[bhi]:,})",
                     "Lowest bad-day rate": f"{blo}: {100 * g.bd[blo]:.1f}% ({int(g.nb[blo]):,} of {g.n[blo]:,})",
                     "Eta squared, bad_day": round(eta["bd"], 4)})
    cat = pd.DataFrame(rows)
    cat.to_csv(TABLES / "12_categorical_candidates.csv", index=False)

    known = [c for c, k in KNOWN.items() if k.startswith("yes")]
    x = d[known].astype(float)
    pairs = [{"Variable 1": a, "Variable 2": b, "r": round(x[a].corr(x[b]), 4), "Rows used (n)": len(x[[a, b]].dropna()),
              "Above 0.8": "yes" if abs(x[a].corr(x[b])) > 0.8 else "no"}
             for i, a in enumerate(known) for b in known[i + 1:]]
    pd.DataFrame(pairs).to_csv(TABLES / "12_candidate_pairs.csv", index=False)

    a = t[["sl", "bd"]]
    print(f"share_late vs bad_day: r = {a.sl.corr(a.bd):.4f} (n = {len(a):,}); bad_day is defined from share_late")
    with pd.option_context("display.width", 250, "display.max_columns", 20):
        print(num.to_string(index=False)); print(); print(cat.to_string(index=False)); print()
        print(pd.DataFrame(pairs).to_string(index=False))
    print("\nWrote output/tables/12_numeric_candidates.csv, 12_categorical_candidates.csv, 12_candidate_pairs.csv")


if __name__ == "__main__":
    main()
