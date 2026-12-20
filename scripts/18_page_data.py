"""Step 18: the data file for the interactive report (docs/index.html). Changes no data.

Builds, from data/processed/airport_days.parquet, exactly the summaries each view in documentation/interactive_plan.md
needs, saves them together as docs/page_data.json, and writes the same data into the marked block of docs/index.html
(between "PAGE DATA START" and "PAGE DATA END"), so the page is rebuilt whenever the data change. The page gets summaries only, never the 58,534 rows, and no
identifier of a person (the only names are airport codes). Variable names carry their documentation/codebook.md label.

Views and what each gets (rows: airport-days with an outcome, 58,521, unless stated):
  fig4      hexagon counts at the static figure's grid (45 x 30) and a finer zoom grid (50 x 40 over share late 0-50%,
            delay -30 to 60 minutes), the 11 band means, r and n
  fig5      one row per airport (74): rank, airport-days, mean, 25th and 75th percentile of share late; overall mean
  fig7      one row per day of week (7): airport-days, mean and 25th/75th percentile of share late and of delay
  fig8      the same per month (12), with the years each month covers
  fig9      one row per year-month (26) and the same-months comparison (4 rows)
  heatmap   the 66 pairs of the 12 heat-map variables: r, rows used, true by definition (all 58,534 rows, pairwise)
  explorer  sums by airport x period x day of week (1,036 rows): airport-days, sum of share late, sum of delay, bad days
  m1_predicted_vs_actual, m1_errors_vs_predicted   hexagon counts (45 x 30) of Model 1 on its 58,456 rows
  m2_predicted_probability   counts per 0.02-wide bin of Model 2's predicted probability, for bad days and other days

Rounding (recorded in documentation/wrangling_log.md): proportions and r to 6 and 4 decimals, minutes to 4
decimals, hexagon centres to 6 decimals (proportions) or 4 (minutes). Counts are exact. Shares are proportions, as
in the codebook; the page multiplies by 100 for percent.

Run from the project folder:  python3 scripts/18_page_data.py
"""
import importlib.util
import json
import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
OUT = ROOT / "docs" / "page_data.json"
PAGE = ROOT / "docs" / "index.html"
START = "<!-- PAGE DATA START"
END = "<!-- PAGE DATA END -->"
CODEBOOK = ROOT / "documentation" / "codebook.md"
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
P2019, PLATER = "2019", "June 2021-July 2022"
HEAT_VARS = ["share_late", "bad_day", "mean_delay", "cancel_share", "share_late_lag2", "share_late_7d_lag2",
             "mean_delay_lag2", "cancel_share_lag2", "flights_scheduled", "flights_cancelled", "flights_diverted", "n_late"]
BY_DEFINITION = {("share_late", "bad_day"), ("share_late", "n_late"), ("cancel_share", "flights_cancelled"),
                 ("share_late_lag2", "share_late_7d_lag2")}  # as in scripts/09_explore.py


def labels():
    out = {}
    for line in CODEBOOK.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 11 and re.fullmatch(r"[a-z0-9_]+", cells[0]):
            out[cells[0]] = {"label": cells[1], "units": cells[3]}
    return out


def p6(v):
    return round(float(v), 6)


def m4(v):
    return round(float(v), 4)


def hexagons(x, y, gridsize, extent=None):
    """Hexagon centres and counts exactly as matplotlib's hexbin draws them in the static figures (mincnt=1)."""
    fig, ax = plt.subplots()
    hb = ax.hexbin(x, y, gridsize=gridsize, mincnt=1, extent=extent)
    cx, cy = hb.get_offsets().T
    counts = hb.get_array().astype(int)
    plt.close(fig)
    ext = list(extent) if extent else [float(np.min(x)), float(np.max(x)), float(np.min(y)), float(np.max(y))]
    return ext, cx, cy, counts


def spread(g, share=True):
    d = {"airport_days": len(g), "mean_share_late": p6(g.share_late.mean()),
         "p25_share_late": p6(g.share_late.quantile(0.25)), "p75_share_late": p6(g.share_late.quantile(0.75))}
    if not share:
        return d
    d.update({"mean_delay": m4(g.mean_delay.mean()), "p25_delay": m4(g.mean_delay.quantile(0.25)),
              "p75_delay": m4(g.mean_delay.quantile(0.75))})
    return d


def models(d):
    spec = importlib.util.spec_from_file_location("model1", ROOT / "scripts" / "13_model_share_late.py")
    m1 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m1)
    keep = d[[m1.TARGET] + m1.NUMERIC + list(m1.BASE)].notna().all(axis=1)
    m = d[keep]
    x = m1.design(m)
    _, pred1, resid1, r2_1, rmse1, n, _ = m1.fit(x, m.share_late.astype(float))
    _, pred2, _, r2_2, _, _, _ = m1.fit(x, m.bad_day.astype(float))
    return m, pred1, resid1, r2_1, rmse1, n, pred2, r2_2


def write_page(text):
    """Replace everything between the PAGE DATA START and END markers in docs/index.html with the data block."""
    html = PAGE.read_text()
    assert html.count(START) == 1 and html.count(END) == 1, "docs/index.html needs exactly one pair of PAGE DATA markers"
    a, b = html.index(START), html.index(END)
    head = html[a:html.index("-->", a) + 3]  # keep the START comment as written
    safe = text.replace("</", "<\\/")  # so the data can never close the <script> element early
    block = f'{head}\n<script type="application/json" id="page-data">{safe}</script>\n'
    PAGE.write_text(html[:a] + block + html[b:])
    print(f"Wrote the data block into docs/index.html: {PAGE.stat().st_size:,} bytes in all")


def main():
    lab = labels()
    d = pd.read_parquet(DATA)
    t = d[d.share_late.notna()].copy()
    t["share_late"], t["mean_delay"] = t.share_late.astype(float), t.mean_delay.astype(float)
    t["period"] = np.where(t.year == 2019, P2019, PLATER)
    views, records = {}, {}

    # Figure 4: hexagons (computed in percent as in the static figure, centres stored as proportions)
    ext, cx, cy, cnt = hexagons(100 * t.share_late, t.mean_delay, (45, 30))
    box = (0, 50, -30, 60)
    inz = t[(100 * t.share_late <= box[1]) & t.mean_delay.between(box[2], box[3])]
    zext, zx, zy, zc = hexagons(100 * inz.share_late, inz.mean_delay, (50, 40), extent=box)
    bands = np.minimum(np.floor(t.share_late * 10), 10).astype(int)
    g = t.groupby(bands).mean_delay
    views["fig4"] = {
        "rows": len(t), "rows_in_file": len(d), "r": m4(t.share_late.corr(t.mean_delay)),
        "full": {"gridsize": [45, 30], "extent": [ext[0] / 100, ext[1] / 100, m4(ext[2]), m4(ext[3])],
                 "hexagons": [[p6(a / 100), m4(b), int(c)] for a, b, c in zip(cx, cy, cnt)]},
        "zoom": {"gridsize": [50, 40], "extent": [0, 0.5, -30, 60], "rows": len(inz),
                 "hexagons": [[p6(a / 100), m4(b), int(c)] for a, b, c in zip(zx, zy, zc)]},
        "bands": [{"band": f"{10 * b} to under {10 * b + 10}%" if b < 10 else "exactly 100%", "airport_days": int(n),
                   "mean_delay": m4(mu), "median_delay": m4(md)}
                  for b, n, mu, md in zip(g.size().index, g.size().values, g.mean().values, g.median().values)]}
    records["fig4"] = len(cnt) + len(zc) + len(g.size())

    # Figure 5: airports
    ga = t.groupby("origin", observed=True)
    ap = pd.DataFrame({"airport_days": ga.size(), "mean_share_late": ga.share_late.mean(),
                       "p25_share_late": ga.share_late.quantile(0.25), "p75_share_late": ga.share_late.quantile(0.75)})
    ap = ap.sort_values("mean_share_late", ascending=False)
    ap["rank"] = range(1, len(ap) + 1)
    views["fig5"] = {"rows_in_file": len(d), "overall": {"airport_days": len(t), "mean_share_late": p6(t.share_late.mean())},
                     "airports": [{"origin": str(o), "rank": int(r["rank"]), "airport_days": int(r.airport_days),
                                   "mean_share_late": p6(r.mean_share_late), "p25_share_late": p6(r.p25_share_late),
                                   "p75_share_late": p6(r.p75_share_late)} for o, r in ap.iterrows()]}
    records["fig5"] = len(ap)

    overall = {"airport_days": len(t), "rows_in_file": len(d), "mean_share_late": p6(t.share_late.mean()),
               "mean_delay": m4(t.mean_delay.mean())}
    # Figure 7: day of week
    views["fig7"] = {"overall": overall, "rows": [{"day_of_week": int(k), "day": DAYS[int(k) - 1], **spread(gg)}
                                                  for k, gg in t.groupby("day_of_week")]}
    records["fig7"] = 7
    # Figure 8: month
    views["fig8"] = {"overall": overall, "rows": [{"month": int(k), "month_name": MONTHS[int(k) - 1],
                                                   "years": sorted(int(y) for y in gg.year.unique()), **spread(gg)}
                                                  for k, gg in t.groupby("month")]}
    records["fig8"] = 12

    # Figure 9: year-month lines and the same-months comparison
    ym = [{"year_month": k, "year": int(gg.year.iloc[0]), "month": int(gg.month.iloc[0]), "period": gg.period.iloc[0],
           "airport_days": len(gg), "mean_share_late": p6(gg.share_late.mean())} for k, gg in t.groupby("year_month")]
    same = []
    for months, later in [(range(6, 13), 2021), (range(1, 8), 2022)]:
        for yr in (2019, later):
            s = t[(t.year == yr) & t.month.isin(months)].share_late
            same.append({"months": f"{MONTHS[min(months) - 1]}-{MONTHS[max(months) - 1]}", "year": yr,
                         "airport_days": len(s), "mean_share_late": p6(s.mean())})
    views["fig9"] = {"rows": len(t), "rows_in_file": len(d), "months": ym, "same_months": same}
    records["fig9"] = len(ym) + len(same)

    # Heat map: 66 pairs, pairwise rows, all 58,534 airport-days
    x = d[HEAT_VARS].astype(float)
    r = x.corr(method="pearson")
    present = x.notna().astype(int)
    nn = present.T @ present
    pairs = [{"var1": a, "var2": b, "r": m4(r.loc[a, b]), "rows_used": int(nn.loc[a, b]),
              "by_definition": (a, b) in BY_DEFINITION or (b, a) in BY_DEFINITION}
             for i, a in enumerate(HEAT_VARS) for b in HEAT_VARS[:i]]
    spec = importlib.util.spec_from_file_location("explore", ROOT / "scripts" / "09_explore.py")
    explore = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(explore)
    short = dict(explore.HEAT_VARS)  # the heat map's shortened axis labels, as in the prototype
    assert list(short) == HEAT_VARS
    views["heatmap"] = {"rows": len(d), "variables": HEAT_VARS, "short_labels": short, "pairs": pairs}
    records["heatmap"] = len(pairs)

    # Explorer: sums by airport x period x day of week
    t["bad"] = t.bad_day.astype(float)
    ex = t.groupby(["origin", "period", "day_of_week"], observed=True).agg(
        airport_days=("share_late", "size"), sum_share_late=("share_late", "sum"), sum_delay=("mean_delay", "sum"),
        bad_days=("bad", "sum")).reset_index()
    views["explorer"] = {"periods": [P2019, PLATER],
                         "rows": [{"origin": str(r.origin), "period": r.period, "day_of_week": int(r.day_of_week),
                                   "airport_days": int(r.airport_days), "sum_share_late": p6(r.sum_share_late),
                                   "sum_delay": m4(r.sum_delay), "bad_days": int(r.bad_days)} for r in ex.itertuples()]}
    records["explorer"] = len(ex)

    # Model figures (Model 1 and Model 2 refitted exactly as scripts 13 and 14 do)
    m, pred1, resid1, r2_1, rmse1, n, pred2, r2_2 = models(d)
    y1 = m.share_late.astype(float).to_numpy()
    for key, yy in (("m1_predicted_vs_actual", y1), ("m1_errors_vs_predicted", resid1)):
        e, hx, hy, hc = hexagons(pred1, yy, (45, 30))
        views[key] = {"rows": int(n), "r_squared": m4(r2_1), "rmse": p6(rmse1), "gridsize": [45, 30],
                      "extent": [p6(v) for v in e], "hexagons": [[p6(a), p6(b), int(c)] for a, b, c in zip(hx, hy, hc)]}
        records[key] = len(hc)
    yb = m.bad_day.astype(float).to_numpy()
    edges = np.arange(np.floor(pred2.min() / 0.02) * 0.02, pred2.max() + 0.02, 0.02)  # as in scripts/14_model_bad_day.py
    no, _ = np.histogram(pred2[yb == 0], bins=edges)
    yes, _ = np.histogram(pred2[yb == 1], bins=edges)
    views["m2_predicted_probability"] = {
        "rows": int(n), "r_squared": m4(r2_2), "cutoff": 0.5, "bin_width": 0.02,
        "airport_days_no": int((yb == 0).sum()), "airport_days_yes": int((yb == 1).sum()),
        "confusion": {"actual_no_predicted_no": int(((pred2 < 0.5) & (yb == 0)).sum()),
                      "actual_no_predicted_yes": int(((pred2 >= 0.5) & (yb == 0)).sum()),
                      "actual_yes_predicted_no": int(((pred2 < 0.5) & (yb == 1)).sum()),
                      "actual_yes_predicted_yes": int(((pred2 >= 0.5) & (yb == 1)).sum())},
        "bins": [{"from": round(a, 2), "to": round(b, 2), "no": int(c0), "yes": int(c1)}
                 for a, b, c0, c1 in zip(edges[:-1], edges[1:], no, yes)]}
    records["m2_predicted_probability"] = len(no)

    used = ["origin", "year", "month", "year_month", "day_of_week", "share_late", "mean_delay",
            "bad_day"] + HEAT_VARS
    page = {"meta": {"written_by": "scripts/18_page_data.py", "source": "data/processed/airport_days.parquet",
                     "plan": "documentation/interactive_plan.md",
                     "units": "Shares are proportions (x 100 for %); delays are minutes, early arrivals negative.",
                     "rounding": "proportions to 6 decimals, r to 4, minutes to 4; counts exact",
                     "records": records},
            "labels": {v: lab[v] for v in dict.fromkeys(used) if v in lab},
            "views": views}
    text = json.dumps(page, separators=(",", ":"))
    OUT.write_text(text)
    print(f"Wrote docs/page_data.json: {OUT.stat().st_size:,} bytes")
    write_page(text)
    for k, v in records.items():
        print(f"  {k}: {v:,} records")
    print(f"  total: {sum(records.values()):,} records")


if __name__ == "__main__":
    main()
