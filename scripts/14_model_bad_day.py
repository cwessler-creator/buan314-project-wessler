"""Step 14: linear probability model of bad_day on the seven predictors chosen in documentation/model_plan.md.

An ordinary linear regression of the 0/1 column bad_day, fitted on every row of data/processed/airport_days.parquet
that has the target and all predictors (no split, no transformations, no predictor selection). day_of_week and month
enter as categories, compared with Monday and January. Predicted probabilities are not trimmed, rounded or capped.
A prediction of 0.5 or more is called a yes. Changes no data.

Writes:
- output/tables/14_bad_day_coding_check.csv: bad_day against share_late >= 0.30, row by row
- output/tables/14_bad_day_estimates.csv: estimate, standard error, t, p-value and 95% interval for each term
- output/tables/14_bad_day_equation.txt: the fitted equation with the estimated numbers
- output/tables/14_bad_day_fit.csv: R-squared, predicted-probability range, predictions outside 0 to 1, rows used
  and left out, accuracy at 0.5 and the always-guess-the-more-common-category accuracy
- output/tables/14_bad_day_confusion.csv: the two-by-two table of predicted against actual
- output/figures/fig_m2_predicted_probability_by_actual.png/.pdf

Run from the project folder:  python3 scripts/14_model_bad_day.py
"""
import importlib.util
import sys
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from figure_style import COLORS, NEUTRAL, REPORT_WIDTH, apply_style, save_figure  # noqa: E402

# the design and fitting steps are shared with model 1, so both models use exactly the same predictors and coding
_spec = importlib.util.spec_from_file_location("model1", HERE / "13_model_share_late.py")
model1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(model1)

ROOT = HERE.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
TABLES = ROOT / "output" / "tables"
TARGET = "bad_day"
CUTOFF = 0.5
NUMERIC = model1.NUMERIC
YES, NO = COLORS["bad_day"]["Yes: 30% or more late"], COLORS["bad_day"]["No"]


def coding_check(d):
    rule = (d.share_late >= 0.30).astype("Int64").where(d.share_late.notna())
    agree = (d.bad_day == rule).fillna(False) | (d.bad_day.isna() & rule.isna())
    t = pd.DataFrame([{"Rows": len(d), "bad_day = 1": int((d.bad_day == 1).sum()), "bad_day = 0": int((d.bad_day == 0).sum()),
                       "bad_day blank": int(d.bad_day.isna().sum()), "Rows where bad_day follows the rule": int(agree.sum()),
                       "Rows where it does not": int((~agree).sum()),
                       "Rows with share_late exactly 0.30 (coded 1)": int((d.share_late == 0.30).sum()),
                       "Smallest share_late with bad_day = 1": float(d.share_late[d.bad_day == 1].min()),
                       "Largest share_late with bad_day = 0": float(d.share_late[d.bad_day == 0].max())}])
    t.to_csv(TABLES / "14_bad_day_coding_check.csv", index=False)
    assert int((~agree).sum()) == 0, "bad_day does not follow share_late >= 0.30"
    return t


def figure(p, y, n):
    apply_style("report")
    plt.rcParams["savefig.bbox"] = "standard"
    fig, ax = plt.subplots(figsize=(REPORT_WIDTH, 4.8))
    bins = np.arange(np.floor(p.min() / 0.02) * 0.02, p.max() + 0.02, 0.02)
    for val, color, name, ls in ((0, NO, "No", "-"), (1, YES, "Yes: 30% or more late", "-")):
        s = p[y == val]
        w = np.full(len(s), 100 / len(s))
        ax.hist(s, bins=bins, weights=w, histtype="stepfilled", alpha=0.35 if val == 0 else 0.25, color=color)
        ax.hist(s, bins=bins, weights=w, histtype="step", linewidth=1.6, color=color if val else "#7A7A7A",
                linestyle=ls, label=f"Actual bad day: {name} (n = {len(s):,})")
    ax.axvline(CUTOFF, color=NEUTRAL["text"], linestyle="--", linewidth=1.2, label="Cutoff: 0.5 or more is called a yes")
    for edge in (0, 1):
        if p.min() < edge < p.max() or edge == 0 and p.min() < 0:
            ax.axvline(edge, color=NEUTRAL["edge"], linestyle=":", linewidth=1)
    ax.set_xlabel("Predicted probability of a bad day (not capped)")
    ax.set_ylabel("Share of the group's airport-days\nin each 0.02-wide bin (%)")
    ax.legend(loc="upper right", frameon=True, facecolor="white", edgecolor="white", framealpha=1, fontsize=8)
    # title: the analyst's wording (2026-12-19)
    fig.suptitle("\n".join(textwrap.wrap("Bad days got higher predicted probabilities than other days, but few reached "
                                         "the 0.5 cutoff (369 of 8,922).", 66)), x=0.01, ha="left", fontweight="bold")
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    text = (f"Rows: {n:,} airport-days with bad_day and all seven predictors (of 58,534). Each group's bars add to "
            f"100%. Dotted line: probability 0. Model: linear probability model (ordinary linear regression of the "
            f"0/1 bad_day) on the seven predictors in documentation/model_plan.md; scripts/14_model_bad_day.py.")
    fig.text(0.01, 0.005, "\n".join(textwrap.wrap(f"{model1.SOURCE} {text}", 125)), ha="left", va="bottom",
             fontsize=6.5, color="#555555")
    save_figure(fig, "fig_m2_predicted_probability_by_actual")


def main():
    d = pd.read_parquet(DATA)
    check = coding_check(d)

    cols = [TARGET] + NUMERIC + list(model1.BASE)
    miss = d[cols].isna()
    keep = ~miss.any(axis=1)
    m = d[keep]
    x, y = model1.design(m), m[TARGET].astype(float)
    est, pred, resid, r2, rmse, n, k = model1.fit(x, y)
    est.to_csv(TABLES / "14_bad_day_estimates.csv", index=False)

    terms = [f"{b:+.8f} x [{t}]" for t, b in zip(est.Term[1:], est.Estimate[1:])]
    eq = (f"predicted probability of bad_day = {est.Estimate[0]:.8f}\n    " + "\n    ".join(terms) +
          "\n\nEach [day_of_week: ...] and [month: ...] term is 1 on that day or month and 0 otherwise;"
          "\nMonday and January have no term (the comparison categories). Predictions are not capped at 0 or 1.\n")
    (TABLES / "14_bad_day_equation.txt").write_text(eq)

    yv = y.to_numpy()
    called = (pred >= CUTOFF).astype(int)
    conf = pd.DataFrame({"Predicted no (below 0.5)": [int(((called == 0) & (yv == 0)).sum()), int(((called == 0) & (yv == 1)).sum())],
                         "Predicted yes (0.5 or more)": [int(((called == 1) & (yv == 0)).sum()), int(((called == 1) & (yv == 1)).sum())]},
                        index=["Actual no", "Actual yes"])
    conf["Total"] = conf.sum(axis=1)
    conf.loc["Total"] = conf.sum()
    conf.to_csv(TABLES / "14_bad_day_confusion.csv", index_label="")
    correct = int((called == yv).sum())
    n_yes = int(yv.sum())
    majority = max(n_yes, n - n_yes)
    below, above = int((pred < 0).sum()), int((pred > 1).sum())
    fit = {"Model": "2: bad_day, linear probability model", "Rows in processed data": len(d), "Rows used": n,
           "Rows left out": int((~keep).sum()), "Left out: target missing": int(miss[TARGET].sum()),
           **{f"Left out with target present: {c} missing": int(miss.loc[~keep & d[TARGET].notna(), c].sum()) for c in NUMERIC},
           "Baseline day_of_week": "Monday", "Baseline month": "January",
           "R-squared": round(r2, 4), "Smallest predicted probability": pred.min(), "Largest predicted probability": pred.max(),
           "Predictions below 0": below, "Predictions below 0 (%)": round(100 * below / n, 3),
           "Predictions above 1": above, "Predictions above 1 (%)": round(100 * above / n, 3),
           "Actual yes rows": n_yes, "Share of yes rows": n_yes / n, "Mean predicted probability": pred.mean(),
           "Cutoff": CUTOFF, "Classified correctly": correct, "Share classified correctly": correct / n,
           "More common category": "No (0)" if n - n_yes >= n_yes else "Yes (1)",
           "Correct by always guessing it": majority, "Share correct by always guessing it": majority / n}
    pd.DataFrame([fit]).to_csv(TABLES / "14_bad_day_fit.csv", index=False)

    figure(pred, yv, n)

    print(check.T.to_string(header=False))
    with pd.option_context("display.width", 200, "display.float_format", "{:.6f}".format):
        print("\n" + est.to_string(index=False))
    print("\n" + eq)
    print(conf.to_string())
    for kk, v in fit.items():
        print(f"{kk}: {v}")


if __name__ == "__main__":
    main()
