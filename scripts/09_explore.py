"""Step 09: summary tables for the 12 sub-questions in documentation/eda_plan.md (numbers only).

Reads data/processed/airport_days.parquet and the variable labels in documentation/codebook.md.
Writes one table per sub-question to output/tables/09_qNN_*.csv (two for questions 9, 11 and 12), and a
CSV copy of the processed data, data/processed/airport_days.csv, so any cell can be recomputed in a
spreadsheet. Changes no data.

- Every mean, median and percentage has its count beside it ("Airport-days (n)").
- Groups with fewer than 30 rows are flagged in the column "Fewer than 30 rows".
- Outcome summaries use the 58,521 airport-days where the outcome is present; each airport-day counts once.
- share_late and the other shares are proportions (0-1), as in the codebook; x 100 for %.
- Column headings use the codebook labels.
- Correlation matrix (Pearson r) of every numeric column, bad_day (0/1) included; each cell uses the rows
  where both variables are present. Saved as 09_corr_matrix.csv, rows used per cell in
  09_corr_rows_used.csv, pairs with |r| >= 0.2 in 09_corr_pairs_0.2.csv, and a heat map in
  output/figures/09_corr_heatmap.png and .pdf (color scale centered on 0, from -1 to 1).

Run from the project folder:  python3 scripts/09_explore.py
"""
import re
from pathlib import Path

import textwrap

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
CODEBOOK = ROOT / "documentation" / "codebook.md"
TABLES = ROOT / "output" / "tables"
FIGURES = ROOT / "output" / "figures"
SMALL = 30
DAYS = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"}


def labels():
    out = {}
    for line in CODEBOOK.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 11 and re.fullmatch(r"[a-z0-9_]+", cells[0]):
            out[cells[0]] = cells[1]
    return out


L = labels()
N = "Airport-days (n)"
FLAG = "Fewer than 30 rows"


def save(df, name):
    path = TABLES / f"{name}.csv"
    df.to_csv(path, index=False)
    print(f"\n=== {path.relative_to(ROOT)} ({len(df)} rows) ===")
    with pd.option_context("display.max_rows", 20, "display.width", 250, "display.max_colwidth", 60):
        print(df.to_string(index=False) if len(df) <= 20 else pd.concat([df.head(8), df.tail(4)]).to_string(index=False))
        if len(df) > 20:
            print(f"... {len(df) - 12} middle rows not shown here; all rows are in the file")


def describe(s, name):
    s = s.dropna().astype(float)
    q = s.quantile([0.25, 0.5, 0.75])
    return pd.DataFrame([{"Variable": L[name], N: len(s), "Mean": round(s.mean(), 4), "Standard deviation": round(s.std(), 4),
                          "Minimum": round(s.min(), 4), "25th percentile": round(q[0.25], 4), "Median": round(q[0.5], 4),
                          "75th percentile": round(q[0.75], 4), "Maximum": round(s.max(), 4)}])


def by(d, keys, n_col=True):
    """Group means for both outcomes, the bad-day count and share, and the small-group flag."""
    g = d.groupby(keys, observed=True)
    t = pd.DataFrame({N: g.share_late.count(),
                      f"Mean: {L['share_late']}": g.share_late.mean().round(4),
                      f"Median: {L['share_late']}": g.share_late.median().round(4),
                      f"Mean: {L['mean_delay']}": g.mean_delay.mean().round(2),
                      f"Bad days (count): {L['bad_day']}": g.bad_day.sum().astype(int),
                      f"Bad days (% of n): {L['bad_day']}": (100 * g.bad_day.mean()).round(1)}).reset_index()
    t[FLAG] = np.where(t[N] < SMALL, "yes", "no")
    return t


def main():
    d = pd.read_parquet(DATA)
    TABLES.mkdir(parents=True, exist_ok=True)
    d.to_csv(ROOT / "data" / "processed" / "airport_days.csv", index=False)
    t = d[d.share_late.notna()].copy()  # airport-days with an outcome
    t["bad_day"] = t.bad_day.astype(int)
    t["share_late"] = t.share_late.astype(float)
    t["mean_delay"] = t.mean_delay.astype(float)
    print(f"processed file: {len(d):,} airport-days; with an outcome: {len(t):,}")

    # 1-2 one variable
    save(describe(t.share_late, "share_late"), "09_q01_share_late_distribution")
    q2 = describe(t.mean_delay, "mean_delay")
    for lab, m in [("below 0 minutes", t.mean_delay < 0), ("above 60 minutes", t.mean_delay > 60)]:
        q2[f"Airport-days {lab} (count)"] = int(m.sum())
        q2[f"Airport-days {lab} (% of n)"] = round(100 * m.mean(), 2)
    save(q2, "09_q02_mean_delay_distribution")

    # 3 bad days
    vc = t.bad_day.value_counts().reindex([0, 1])
    save(pd.DataFrame({L["bad_day"]: [0, 1, "Total"], N: [int(vc[0]), int(vc[1]), len(t)],
                       "% of airport-days": [round(100 * vc[0] / len(t), 1), round(100 * vc[1] / len(t), 1), 100.0]}),
         "09_q03_bad_day_frequency")

    # 4 the two measures together
    lo = np.floor(t.share_late * 10 + 1e-9) / 10  # 0.0, 0.1, ... 0.9; exactly 1.0 kept on its own
    t["band"] = np.where(t.share_late == 1, "exactly 1.0", lo.map(lambda x: f"{x:.1f} to under {x + 0.1:.1f}"))
    g = t.groupby("band", sort=True)
    q4 = pd.DataFrame({f"Band of {L['share_late']}": g.size().index, N: g.size().values,
                       f"Mean: {L['mean_delay']}": g.mean_delay.mean().round(2).values,
                       f"Median: {L['mean_delay']}": g.mean_delay.median().round(2).values})
    q4[FLAG] = np.where(q4[N] < SMALL, "yes", "no")
    r = t.share_late.corr(t.mean_delay)
    q4 = pd.concat([q4, pd.DataFrame([{f"Band of {L['share_late']}": f"All airport-days: correlation r between {L['share_late']} and {L['mean_delay']} = {r:.4f}",
                                       N: len(t), FLAG: "no"}])], ignore_index=True)
    save(q4, "09_q04_share_late_vs_mean_delay")

    # 5-6 airports
    a = by(t, "origin")
    a.insert(1, f"Rank by mean {L['share_late']} (1 = highest)", a[f"Mean: {L['share_late']}"].rank(ascending=False, method="min").astype(int))
    a.insert(2, f"Rank by mean {L['mean_delay']} (1 = highest)", a[f"Mean: {L['mean_delay']}"].rank(ascending=False, method="min").astype(int))
    a = a.rename(columns={"origin": L["origin"]})
    save(a.sort_values(a.columns[1]).drop(columns=a.columns[2]), "09_q05_airports_by_share_late")
    save(a.sort_values(a.columns[2])[[L["origin"], a.columns[2], a.columns[1], N, f"Mean: {L['mean_delay']}",
                                      f"Mean: {L['share_late']}", FLAG]], "09_q06_airports_by_mean_delay")

    # 7-8 day of week, month
    w = by(t, "day_of_week")
    w.insert(1, "Day", w.day_of_week.map(DAYS))
    save(w.rename(columns={"day_of_week": L["day_of_week"]}), "09_q07_by_day_of_week")
    m = by(t, "month")
    m.insert(1, "Years included", m.month.map(lambda x: 3 if x in (6, 7) else 2))
    save(m.rename(columns={"month": L["month"]}), "09_q08_by_month")

    # 9 over time
    save(by(t, ["year_month"]).rename(columns={"year_month": L["year_month"]}), "09_q09a_by_year_month")
    t["period"] = np.where(t.year == 2019, "2019", "June 2021 to July 2022")
    save(by(t, "period").rename(columns={"period": "Period"}), "09_q09b_by_period")

    # 10-11 airport by day of week, airport by month
    order = a.sort_values(a.columns[1])[L["origin"]].tolist()
    keep = [N, f"Mean: {L['share_late']}", f"Mean: {L['mean_delay']}", FLAG]
    aw = by(t, ["origin", "day_of_week"])
    aw["origin"] = pd.Categorical(aw.origin.astype(str), order, ordered=True)
    aw = aw.sort_values(["origin", "day_of_week"])
    aw.insert(2, "Day", aw.day_of_week.map(DAYS))
    save(aw[["origin", "day_of_week", "Day"] + keep].rename(columns={"origin": L["origin"], "day_of_week": L["day_of_week"]}),
         "09_q10_airport_by_day_of_week")
    am = by(t, ["origin", "month"])
    am["origin"] = pd.Categorical(am.origin.astype(str), order, ordered=True)
    am = am.sort_values(["origin", "month"])
    save(am[["origin", "month"] + keep].rename(columns={"origin": L["origin"], "month": L["month"]}), "09_q11a_airport_by_month")
    col = f"Mean: {L['share_late']}"
    worst = am.loc[am.groupby("origin", observed=True)[col].idxmax(), ["origin", "month", N, col, FLAG]]
    save(worst.rename(columns={"origin": L["origin"], "month": f"Month with the highest mean ({L['month']})"}), "09_q11b_worst_month_per_airport")

    # 12 airport size
    s = d.groupby("origin", observed=True).agg(n=("flights_scheduled", "size"), fs=("flights_scheduled", "mean")).reset_index()
    s = s.merge(t.groupby("origin", observed=True).agg(nt=("share_late", "size"), sl=("share_late", "mean")).reset_index(), on="origin")
    s = s.sort_values("fs", ascending=False)
    q12 = pd.DataFrame({L["origin"]: s.origin.astype(str), f"Airport-days (n), {L['flights_scheduled']}": s.n,
                        f"Mean: {L['flights_scheduled']}": s.fs.round(1), f"Airport-days (n), {L['share_late']}": s.nt,
                        f"Mean: {L['share_late']}": s.sl.round(4)})
    q12[FLAG] = np.where(s.nt < SMALL, "yes", "no")
    save(q12, "09_q12a_airport_size_vs_share_late")
    save(pd.DataFrame([{"Measure": f"Correlation r between airport mean {L['flights_scheduled']} and airport mean {L['share_late']}",
                        "Airports (n)": len(s), "r": round(s.fs.corr(s.sl), 4)}]), "09_q12b_size_correlation")

    correlations(d)

    flagged = [p.name for p in sorted(TABLES.glob("09_q*.csv"))
               if FLAG in pd.read_csv(p).columns and (pd.read_csv(p)[FLAG] == "yes").any()]
    print("\nTables with a group of fewer than 30 rows:", flagged or "none")


def correlations(d):
    num = [c for c in d.columns if c not in ("origin", "flight_date", "year_month")]  # every numeric column
    x = d[num].astype(float)
    r = x.corr(method="pearson")  # pairwise: each cell uses rows where both are present
    present = x.notna().astype(int)
    n = present.T @ present
    lab = {c: f"{L[c]} [{c}]" for c in num}
    r.rename(index=lab, columns=lab).round(4).to_csv(TABLES / "09_corr_matrix.csv")
    n.rename(index=lab, columns=lab).to_csv(TABLES / "09_corr_rows_used.csv")
    pairs = [(num[i], num[j], r.iloc[i, j], int(n.iloc[i, j])) for i in range(len(num)) for j in range(i + 1, len(num))]
    big = sorted([p for p in pairs if abs(p[2]) >= 0.2], key=lambda p: -abs(p[2]))
    tab = pd.DataFrame([{"Variable 1": lab[a], "Variable 2": lab[b], "r": round(v, 4), "Rows used (n)": k} for a, b, v, k in big])
    tab.insert(0, "Order (strongest first)", range(1, len(tab) + 1))
    save(tab, "09_corr_pairs_0.2")
    print(f"correlation matrix: {len(num)} variables; processed rows {len(d):,}; rows used per cell "
          f"{int(n.values.min()):,} to {int(n.values.max()):,}; rows with every variable present {int(x.notna().all(axis=1).sum()):,}")

    FIGURES.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(15, 13))
    im = ax.imshow(r.values, cmap="RdBu_r", vmin=-1, vmax=1)  # blue negative, white 0, red positive
    names = ["\n".join(textwrap.wrap(L[c], 34)) for c in num]
    ax.set_xticks(range(len(num)), names, rotation=90, fontsize=7.5)
    ax.set_yticks(range(len(num)), names, fontsize=7.5)
    for i in range(len(num)):
        for j in range(len(num)):
            v = r.iloc[i, j]
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=7, color="white" if abs(v) > 0.6 else "black")
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label("Pearson correlation r (0 = no straight-line relationship)")
    ax.set_title(f"Correlations between the numeric variables of the airport-day data\n"
                 f"{len(d):,} airport-days; each cell uses rows where both variables are present "
                 f"({int(n.values.min()):,} to {int(n.values.max()):,})", fontsize=11)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(FIGURES / f"09_corr_heatmap.{ext}", dpi=200)
    plt.close(fig)
    print("Wrote output/figures/09_corr_heatmap.png and .pdf")


if __name__ == "__main__":
    main()
