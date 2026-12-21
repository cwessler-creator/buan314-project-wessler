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
  output/figures/09_corr_heatmap.png and .pdf (project style, 6.5 inches wide, color scale centered on 0, from -1
  to 1; 12 of the 16 variables, each pair once; see HEAT_VARS for what is left out and why).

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

    heatmap(x, r, n, len(d))
    heatmap(x, r, n, len(d), slide=True)  # slide version for scripts/19_slides.py


# Heat map: the full matrix above is saved as tables; the figure shows 12 of the 16 variables. Left out:
# year, month and day_of_week (categories stored as numbers; r would treat them as straight-line scales; figures
# 7, 8 and 9 show them by category) and flights_with_result (r = 1.00 with flights_scheduled: almost every
# scheduled departure gets a result). Order: outcomes, same-day cancellations, earlier days, counts.
HEAT_VARS = [("share_late", "Share late"), ("bad_day", "Bad day (0/1)"), ("mean_delay", "Average delay"),
             ("cancel_share", "Share cancelled"), ("share_late_lag2", "Share late, 2 days before"),
             ("share_late_7d_lag2", "7-day average share late,\nto 2 days before"),
             ("mean_delay_lag2", "Average delay, 2 days before"), ("cancel_share_lag2", "Share cancelled, 2 days before"),
             ("flights_scheduled", "Scheduled departures"), ("flights_cancelled", "Cancelled departures"),
             ("flights_diverted", "Diverted departures"), ("n_late", "Late departures (count)")]
# pairs where one variable is computed from the other: marked with a dagger
BY_DEFINITION = {("share_late", "bad_day"), ("share_late", "n_late"), ("cancel_share", "flights_cancelled"),
                 ("share_late_lag2", "share_late_7d_lag2")}


def heatmap(x, r, n, rows, slide=False):
    """slide=True: the slide version (slide_09_corr_heatmap), drawn at the slide's figure size
    (figure_style.SLIDE_AREA) without its own title and source caption, for scripts/19_slides.py."""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from figure_style import NEUTRAL, REPORT_WIDTH, SLIDE_AREA, apply_style, save_figure
    apply_style("report")
    plt.rcParams["savefig.bbox"] = "standard"  # keep the saved width at exactly 6.5 inches
    cols = [c for c, _ in HEAT_VARS]
    rr, nn = r.loc[cols, cols], n.loc[cols, cols]
    k = len(cols)
    lower = np.tril(np.ones((k, k), bool), -1)  # each pair once, below the diagonal
    shown = [(cols[i], cols[j], rr.iloc[i, j], int(nn.iloc[i, j])) for i in range(k) for j in range(k) if lower[i, j]]
    if not slide:
        print(f"heat map: {k} variables, {len(shown)} pairs, rows used per cell "
              f"{min(p[3] for p in shown):,} to {max(p[3] for p in shown):,}")
    out = pd.DataFrame([{"Row": a, "Column": b, "r": round(v, 4), "Rows used (n)": m,
                         "By definition": "yes" if (a, b) in BY_DEFINITION or (b, a) in BY_DEFINITION else "no"} for a, b, v, m in shown])
    if not slide:
        with pd.option_context("display.width", 200, "display.max_rows", 100):
            print(out.to_string(index=False))
    fig, ax = plt.subplots(figsize=(SLIDE_AREA[0], 3.2) if slide else (REPORT_WIDTH, 6.6))
    im = ax.imshow(np.where(lower, rr.values, np.nan), cmap="RdBu_r", vmin=-1, vmax=1)
    for i in range(k):
        for j in range(i):
            v = rr.iloc[i, j]
            mark = "\u2020" if (cols[i], cols[j]) in BY_DEFINITION or (cols[j], cols[i]) in BY_DEFINITION else ""
            ax.text(j, i, f"{v:.2f}{mark}", ha="center", va="center", fontsize=6 if slide else 7,
                    color="white" if abs(v) > 0.6 else NEUTRAL["text"])
    names = [lab for _, lab in HEAT_VARS]
    if slide:  # numbered variables: rows carry name and number, columns the number only (no slanted names)
        ax.set_yticks(range(1, k), [f"{lab.replace(chr(10), ' ').replace('average share late, to', 'avg. share late, to')}  ({i + 1})"
                                    for i, lab in enumerate(names) if i > 0], fontsize=7)
        ax.set_xticks(range(k - 1), [f"({i + 1})" for i in range(k - 1)], fontsize=7)
        ax.text(0, 0.35, f"(1) {names[0]}", ha="left", va="bottom", fontsize=7, color=NEUTRAL["text"])
    else:
        ax.set_yticks(range(1, k), names[1:], fontsize=7.5)
        ax.set_xticks(range(k - 1), names[:-1], rotation=45, ha="right",
                      rotation_mode="anchor", fontsize=7.5)
    ax.set_xlim(-0.5, k - 1.5)
    ax.set_ylim(k - 0.5, 0.5)
    ax.grid(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=0)
    for g in (1, 3, 4, 8):  # thin white lines between the groups: outcomes | same-day | earlier days | counts
        ax.axhline(g - 0.5 if g > 0 else 0, color="white", linewidth=2.5)
        ax.axvline(g - 0.5, color="white", linewidth=2.5)
    cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02, ticks=[-1, -0.5, 0, 0.5, 1])
    cb.set_label("Correlation r" if slide else "Correlation r (0 = no straight-line relationship)", fontsize=8)
    cb.ax.tick_params(labelsize=7.5)
    cb.outline.set_visible(False)
    sl = dict(zip(cols, rr["share_late"]))
    assert round(sl["share_late_7d_lag2"], 2) == 0.39 and round(sl["flights_scheduled"], 2) == 0.11  # numbers in the title
    text = ("An airport's 7-day average share late, ending 2 days before, tracks its share late (r = 0.39) more closely "
            "than its traffic does (r = 0.11)")  # the analyst's finding sentence
    if slide:
        fig.tight_layout()
        with plt.rc_context({"savefig.bbox": "tight"}):  # keep every label inside the saved file
            save_figure(fig, "slide_09_corr_heatmap")
        return
    fig.suptitle("\n".join(textwrap.wrap(text, 66)), x=0.01, ha="left", fontweight="bold")
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    cap = ("Source: U.S. DOT Bureau of Transportation Statistics, Marketing Carrier On-Time Performance, via Kaggle \"Flight "
           "Status Prediction\" (R. Mulla, version 4); processed file data/processed/airport_days.parquet. "
           f"Rows: {rows:,} airport-days; each cell uses the rows where both variables are present "
           f"({min(p[3] for p in shown):,} to {max(p[3] for p in shown):,}). Pearson r. \u2020 = true by definition (one variable "
           "is computed from the other). Not shown: year, month and day of week (categories, see Figures 3 to 5) and "
           "departures with an arrival result (r = 1.00 with scheduled departures); all 16 variables are in "
           "output/tables/09_corr_matrix.csv. Labels shortened from the codebook.")
    fig.text(0.01, 0.005, "\n".join(textwrap.wrap(cap, 125)), ha="left", va="bottom", fontsize=6.5, color="#555555")
    save_figure(fig, "09_corr_heatmap")
    plt.close(fig)



if __name__ == "__main__":
    main()
