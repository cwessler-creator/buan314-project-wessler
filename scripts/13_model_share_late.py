"""Step 13: ordinary linear regression of share_late on the seven predictors chosen in documentation/model_plan.md.

Fits on every row of data/processed/airport_days.parquet that has the target and all predictors (no split, no
transformations, no predictor selection). day_of_week and month enter as categories, compared with Monday and January.
Changes no data.

Writes:
- output/tables/13_share_late_estimates.csv: estimate, standard error, t, p-value and 95% interval for each term
- output/tables/13_share_late_fit.csv: R-squared, RMSE, rows used and rows left out (by variable)
- output/tables/13_share_late_equation.txt: the fitted equation with the estimated numbers
- output/tables/13_share_late_check_rows.csv: three rows (picked with seed 314) worked through the equation
- output/figures/fig_m1_predicted_vs_actual.png/.pdf and fig_m1_errors_vs_predicted.png/.pdf

Run from the project folder:  python3 scripts/13_model_share_late.py
"""
import sys
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import PercentFormatter
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_style import NEUTRAL, REPORT_WIDTH, apply_style, save_figure  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
TABLES = ROOT / "output" / "tables"
SEED = 314
SOURCE = ("Source: U.S. DOT Bureau of Transportation Statistics, Marketing Carrier On-Time Performance, via Kaggle "
          "\"Flight Status Prediction\" (R. Mulla, version 4); processed file data/processed/airport_days.parquet.")
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

TARGET = "share_late"
NUMERIC = ["share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "cancel_share_lag2", "flights_scheduled"]
BASE = {"day_of_week": 1, "month": 1}  # Monday and January, chosen by the analyst 2026-12-18
COUNT_CMAP = LinearSegmentedColormap.from_list("count", ["#E6E6E6", "#9AA3AE", "#4B5D73", "#00204C"])


def design(d):
    """Columns of the model: intercept, the five numeric predictors, 6 day columns and 11 month columns (0 or 1)."""
    x = pd.DataFrame({"Intercept": 1.0}, index=d.index)
    for c in NUMERIC:
        x[c] = d[c].astype(float)
    for day in range(2, 8):
        x[f"day_of_week: {DAYS[day - 1]}"] = (d.day_of_week == day).astype(float)
    for m in range(2, 13):
        x[f"month: {MONTHS[m - 1]}"] = (d.month == m).astype(float)
    return x


def fit(x, y):
    xv, yv = x.to_numpy(), y.to_numpy()
    b, *_ = np.linalg.lstsq(xv, yv, rcond=None)
    pred = xv @ b
    resid = yv - pred
    n, k = xv.shape
    s2 = resid @ resid / (n - k)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(xv.T @ xv)))
    t = b / se
    p = 2 * stats.t.sf(np.abs(t), n - k)
    tc = stats.t.ppf(0.975, n - k)
    est = pd.DataFrame({"Term": x.columns, "Estimate": b, "Std. error": se, "t": t, "p-value": p,
                        "95% low": b - tc * se, "95% high": b + tc * se})
    r2 = 1 - resid @ resid / ((yv - yv.mean()) @ (yv - yv.mean()))
    return est, pred, resid, r2, np.sqrt(np.mean(resid ** 2)), n, k


def caption(fig, text):
    fig.text(0.01, 0.005, "\n".join(textwrap.wrap(f"{SOURCE} {text}", 125)), ha="left", va="bottom",
             fontsize=6.5, color="#555555")


def hexplot(ax, x, y, fig):
    hb = ax.hexbin(x, y, gridsize=(45, 30), bins="log", mincnt=1, cmap=COUNT_CMAP, linewidths=0.2, edgecolors="white")
    cb = fig.colorbar(hb, ax=ax, pad=0.02)
    top = hb.get_array().max()
    ticks = [v for v in (1, 10, 100, 1000) if v <= top]
    cb.set_ticks(ticks)
    cb.set_ticklabels([f"{v:,}" for v in ticks])
    cb.set_label("Airport-days in each hexagon\n(each step up is 10 times as many)", fontsize=8)
    cb.ax.tick_params(labelsize=8)


def figures(y, pred, resid, n, r2, rmse):
    apply_style("report")
    plt.rcParams["savefig.bbox"] = "standard"
    rows = (f"Rows: {n:,} airport-days with the target and all seven predictors (of 58,534); each is one point in a "
            f"hexagon. Model: ordinary linear regression of share late on the seven predictors in "
            f"documentation/model_plan.md; scripts/13_model_share_late.py.")

    fig, ax = plt.subplots(figsize=(REPORT_WIDTH, 5.6))
    hexplot(ax, pred, y, fig)
    lo, hi = min(pred.min(), y.min()), max(pred.max(), y.max())
    ax.plot([lo, hi], [lo, hi], color=NEUTRAL["text"], linestyle="--", linewidth=1.2,
            label="45-degree line: predicted equals actual")
    ax.set_xlabel("Predicted share of operated departures arriving 15+ min late (%)")
    ax.set_ylabel("Actual share of operated departures\narriving 15+ min late (%)")
    for a in (ax.xaxis, ax.yaxis):
        a.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.legend(loc="upper left", frameon=False, fontsize=8)
    ax.text(0.98, 0.03, f"R-squared = {r2:.3f}\nRMSE = {100 * rmse:.2f} percentage points\nn = {n:,}",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=8,
            bbox=dict(facecolor="white", edgecolor=NEUTRAL["grid"]))
    # title: the analyst's wording (2026-12-19)
    fig.suptitle("\n".join(textwrap.wrap("Model 1's predictions cover a much narrower range than the actual share late "
                                         "(R-squared 0.20, 58,456 airport-days).", 66)), x=0.01, ha="left", fontweight="bold")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    caption(fig, rows)
    save_figure(fig, "fig_m1_predicted_vs_actual")

    fig, ax = plt.subplots(figsize=(REPORT_WIDTH, 5.6))
    hexplot(ax, pred, resid, fig)
    ax.axhline(0, color=NEUTRAL["text"], linestyle="--", linewidth=1.2, label="Error of zero")
    ax.set_xlabel("Predicted share of operated departures arriving 15+ min late (%)")
    ax.set_ylabel("Prediction error: actual minus predicted\n(percentage points)")
    ax.xaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
    ax.yaxis.set_major_formatter(lambda v, _: f"{100 * v:+.0f}" if v else "0")
    ax.legend(loc="upper left", frameon=False, fontsize=8)
    # title: the analyst's wording (2026-12-19)
    fig.suptitle("\n".join(textwrap.wrap("Model 1's largest errors are on airport-days that ran much later than "
                                         "predicted (58,456 airport-days).", 66)), x=0.01, ha="left", fontweight="bold")
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    caption(fig, rows)
    save_figure(fig, "fig_m1_errors_vs_predicted")


def main():
    d = pd.read_parquet(DATA)
    cols = [TARGET] + NUMERIC + list(BASE)
    miss = d[cols].isna()
    keep = ~miss.any(axis=1)
    left = d[~keep]
    leftout = {"Rows in processed data": len(d), "Rows used": int(keep.sum()), "Rows left out": int((~keep).sum()),
               "Left out: target missing": int(miss.loc[~keep, TARGET].sum())}
    has_y = left[TARGET].notna()
    for c in NUMERIC:
        leftout[f"Left out with target present: {c} missing"] = int(miss.loc[~keep & d[TARGET].notna(), c].sum())
    leftout["Left out with target present (any predictor missing)"] = int(has_y.sum())

    m = d[keep]
    x, y = design(m), m[TARGET].astype(float)
    est, pred, resid, r2, rmse, n, k = fit(x, y)
    est.to_csv(TABLES / "13_share_late_estimates.csv", index=False)
    fitrow = {"Model": "1: share_late, ordinary linear regression", "R-squared": round(r2, 4),
              "RMSE (share)": round(rmse, 5), "RMSE (percentage points)": round(100 * rmse, 3),
              "Terms incl. intercept": k, "Baseline day_of_week": "Monday", "Baseline month": "January", **leftout}
    pd.DataFrame([fitrow]).to_csv(TABLES / "13_share_late_fit.csv", index=False)

    terms = [f"{b:+.8f} x [{t}]" for t, b in zip(est.Term[1:], est.Estimate[1:])]
    eq = (f"predicted share_late = {est.Estimate[0]:.8f}\n    " + "\n    ".join(terms) +
          "\n\nEach [day_of_week: ...] and [month: ...] term is 1 on that day or month and 0 otherwise;"
          "\nMonday and January have no term (the comparison categories).\n")
    (TABLES / "13_share_late_equation.txt").write_text(eq)

    # three rows worked through the equation (picked at random with a fixed seed)
    pick = m.sample(3, random_state=SEED)
    xr = design(pick)
    b = est.set_index("Term").Estimate
    out = []
    for idx in pick.index:
        row = pick.loc[idx]
        parts = xr.loc[idx] * b
        out.append({"origin": row.origin, "flight_date": str(row.flight_date)[:10],
                    **{c: row[c] for c in NUMERIC}, "day_of_week": DAYS[int(row.day_of_week) - 1],
                    "month": MONTHS[int(row.month) - 1],
                    **{f"contribution: {t}": parts[t] for t in parts.index if xr.loc[idx, t] != 0},
                    "predicted": parts.sum(), "model prediction (check)": pred[m.index.get_loc(idx)],
                    "actual": float(row[TARGET])})
    pd.DataFrame(out).to_csv(TABLES / "13_share_late_check_rows.csv", index=False)

    figures(y.to_numpy(), pred, resid, n, r2, rmse)

    with pd.option_context("display.width", 200, "display.max_rows", 50, "display.float_format", "{:.6f}".format):
        print(est.to_string(index=False))
    print("\n" + eq)
    for kk, v in fitrow.items():
        print(f"{kk}: {v}")
    for r in out:
        print("\n", r)


if __name__ == "__main__":
    main()
