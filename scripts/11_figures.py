"""Step 11: the report figures, one per sub-question of documentation/eda_plan.md.

Draws from data/processed/airport_days.parquet only, loads the project style (scripts/figure_style.py,
6.5-inch report size) and takes axis labels and units from documentation/codebook.md. Each figure is saved
as PNG and PDF in output/figures, named fig_qNN_* after its sub-question, and its summary table is printed.
Titles are the analyst's finding sentences.

Run from the project folder:  python3 scripts/11_figures.py
"""
import re
import sys
import textwrap
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib import patheffects
from matplotlib.ticker import MultipleLocator, PercentFormatter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figure_style import COLORS, NEUTRAL, REPORT_WIDTH, SLIDE_AREA, apply_style, save_figure  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
CODEBOOK = ROOT / "documentation" / "codebook.md"
SOURCE = ("Source: U.S. DOT Bureau of Transportation Statistics, Marketing Carrier On-Time Performance, via Kaggle "
          "\"Flight Status Prediction\" (R. Mulla, version 4); processed file data/processed/airport_days.parquet.")
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def codebook():
    out = {}
    for line in CODEBOOK.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 11 and re.fullmatch(r"[a-z0-9_]+", cells[0]):
            out[cells[0]] = {"label": cells[1], "units": cells[3]}
    return out


CB = codebook()
# share_late is stored as a proportion; the codebook says "x 100 for percent", so figures show percent
SHARE_AXIS = "Share of operated departures arriving 15+ minutes late (%)"
DELAY_AXIS = "Average arrival delay (minutes; early arrivals negative)"
assert CB["share_late"]["label"].startswith("Share of operated departures arriving 15+ minutes late")
assert CB["mean_delay"]["label"].startswith("Average arrival delay") and CB["mean_delay"]["units"] == "minutes"


# Slide versions (for scripts/19_slides.py): main() draws Figures 2 to 5 a second time with SLIDE = True, at the
# slide's figure size (figure_style.SLIDE_AREA), without the figure's own title and source caption (the slide shows
# the finding as its title and the report caption under the figure), and saves them as slide_<name>.png and .pdf.
# Same data, same drawing code; the report files are not changed.
SLIDE = False


def figsize(height, slide_height=None):
    return (SLIDE_AREA[0], slide_height or SLIDE_AREA[1]) if SLIDE else (REPORT_WIDTH, height)


def finish(fig, bottom):
    """Tight layout; the report version leaves `bottom` of the figure for the source caption."""
    fig.tight_layout(rect=(0, 0 if SLIDE else bottom, 1, 1))


def save(fig, name):
    save_figure(fig, f"slide_{name}" if SLIDE else name)


def say(text):
    if not SLIDE:
        print(text)


def title(fig, text, width=66):
    if SLIDE:
        return
    fig.suptitle("\n".join(textwrap.wrap(text, width)), x=0.01, ha="left", fontweight="bold")


def caption(fig, rows_text):
    if SLIDE:
        return
    fig.text(0.01, 0.005, "\n".join(textwrap.wrap(f"{SOURCE} {rows_text}", 125)), ha="left", va="bottom", fontsize=6.5, color="#555555")


def show(table, name):
    if SLIDE:
        return
    print(f"\n=== summary table behind {name} ===")
    with pd.option_context("display.width", 200, "display.max_rows", 100):
        print(table.to_string(index=False))


def fig_q04(t):
    """Hexbin scatter: share late (x) against average delay (y) for every airport-day; color = number of
    airport-days in each hexagon (log scale, pale = few, dark = many); black line = mean delay within 10-point bands
    of share late (dotted grey where a band has fewer than 30 airport-days); dashed box = the corner holding most days."""
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.patches import Rectangle
    x, y = 100 * t.share_late, t.mean_delay
    r = t.share_late.corr(t.mean_delay)
    bands = np.minimum(np.floor(t.share_late * 10), 10).astype(int)  # 0 = 0 to under 10%, ..., 10 = exactly 100%
    g = t.groupby(bands).mean_delay
    tab = pd.DataFrame({"band_pct": [f"{10 * b} to under {10 * b + 10}" if b < 10 else "exactly 100" for b in g.size().index],
                        "airport_days": g.size().values, "mean_delay_min": g.mean().round(2).values,
                        "median_delay_min": g.median().round(2).values})
    show(tab, "fig_q04")
    box = (0, 50, -30, 60)  # share late 0-50%, average delay -30 to 60 minutes
    inside = int(((x <= box[1]) & y.between(box[2], box[3])).sum())
    print(f"All airport-days: n = {len(t):,}, r = {r:.4f}; share late {x.min():.1f}-{x.max():.1f}%, "
          f"average delay {y.min():.2f} to {y.max():.2f} min; inside the box: {inside:,} ({100 * inside / len(t):.1f}%)")
    # pale grey for few airport-days to dark navy for many: lightness falls steadily, so it reads without color vision
    cmap = LinearSegmentedColormap.from_list("count", ["#E6E6E6", "#9AA3AE", "#4B5D73", "#00204C"])
    fig, ax = plt.subplots(figsize=(REPORT_WIDTH, 5.4))
    hb = ax.hexbin(x, y, gridsize=(45, 30), bins="log", mincnt=1, cmap=cmap, linewidths=0.2, edgecolors="white")
    mids = np.array([10 * b + 5 if b < 10 else 100 for b in g.size().index])
    means, ns = g.mean().values, g.size().values
    ok = ns >= 30
    last_ok = np.where(ok)[0].max()
    ax.plot(mids[: last_ok + 1], means[: last_ok + 1], color="black", linewidth=1.4, marker="o", markersize=3.5, zorder=3,
            label="Mean delay, by 10-point band of share late")
    ax.plot(mids[last_ok:], means[last_ok:], color="#777777", linewidth=1.2, linestyle=":", zorder=3)
    ax.scatter(mids[~ok], means[~ok], s=14, color="#777777", zorder=3, label="Band with fewer than 30 airport-days")
    for xm, m, n in zip(mids[~ok], means[~ok], ns[~ok]):
        ax.annotate(f"n = {n}", (xm, m), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=7.5,
                    color="#555555", path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
    ax.add_patch(Rectangle((box[0], box[2]), box[1] - box[0], box[3] - box[2], fill=False, edgecolor=NEUTRAL["edge"],
                           linestyle="--", linewidth=1, zorder=4))
    ax.text(box[0] + 0.5, box[3] + 3, f"Dashed box: {inside:,} of {len(t):,} airport-days ({100 * inside / len(t):.0f}%)",
            ha="left", va="bottom", fontsize=8, fontweight="bold", color=NEUTRAL["text"],
            path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
    ax.axhline(0, color=NEUTRAL["edge"], linewidth=0.8, zorder=2)
    ax.text(0.02, 0.83, f"r = {r:.2f} (n = {len(t):,} airport-days)", transform=ax.transAxes, ha="left", va="top",
            fontsize=9, fontweight="bold", color=NEUTRAL["text"],
            path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
    ax.xaxis.set_major_locator(MultipleLocator(10))
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.set_xlim(-2, 102)
    ax.set_xlabel(SHARE_AXIS)
    ax.set_ylabel(DELAY_AXIS.replace("; early", ";\nearly"))
    ax.legend(loc="upper left", fontsize=7.5, frameon=True, framealpha=1, edgecolor="none")
    cb = fig.colorbar(hb, ax=ax, fraction=0.04, pad=0.02)
    cb.set_ticks([1, 10, 100, 1000], labels=["1", "10", "100", "1,000"])
    cb.minorticks_off()
    cb.set_label("Airport-days in each hexagon\n(each step up is 10 times as many)", fontsize=8)
    cb.ax.tick_params(labelsize=7.5)
    cb.outline.set_visible(False)
    title(fig, "There was a strong positive relationship between the percentage of operated departures arriving 15+ minutes "
               "late and the average arrival delay (r = 0.89).")
    fig.tight_layout(rect=(0, 0.09, 1, 1))
    caption(fig, f"Rows: {len(t):,} airport-days with an outcome (of 58,534), each one point in a hexagon; every airport-day is "
                 "shown. Pearson r. Band means use the bands in output/tables/09_q04; the last two bands (90 to under 100% "
                 "and exactly 100%) have fewer than 30 airport-days each and are drawn dotted.")
    save_figure(fig, "fig_q04_share_late_vs_mean_delay")


def fig_q05(t, shown=10):
    """Ranked dot plot: the `shown` highest and lowest airports, each dot the airport's mean share late and each
    line the middle half of its airport-days (25th-75th percentile); dashed line: mean of all airport-days."""
    g = t.groupby("origin", observed=True).share_late
    tab = pd.DataFrame({"origin": g.mean().index.astype(str), "airport_days": g.size().values,
                        "mean_share_late": g.mean().values, "p25": g.quantile(0.25).values,
                        "p75": g.quantile(0.75).values}).sort_values("mean_share_late", ascending=False).reset_index(drop=True)
    tab.insert(0, "rank", range(1, len(tab) + 1))
    overall = 100 * t.share_late.mean()
    show(tab.assign(mean_share_late_pct=(100 * tab.mean_share_late).round(2), p25_pct=(100 * tab.p25).round(2),
                    p75_pct=(100 * tab.p75).round(2)).drop(columns=["mean_share_late", "p25", "p75"]), "fig_q05")
    say(f"All airport-days: n = {len(t):,}, mean share late = {overall:.2f}%")
    sel = pd.concat([tab.head(shown), tab.tail(shown)]).reset_index(drop=True)
    y = np.r_[np.arange(2 * shown + 1, shown + 1, -1), np.arange(shown, 0, -1)]  # one empty row between the groups
    ends = [0, len(sel) - 1]  # the comparison to see first: highest and lowest
    dark, light = NEUTRAL["text"], "#8C8C8C"
    fig, ax = plt.subplots(figsize=figsize(6.0, 3.3))  # 20 airports need more height on a slide
    ax.hlines(y, 100 * sel.p25, 100 * sel.p75, color="#BDBDBD", linewidth=2.2, zorder=1)
    ax.scatter(100 * sel.mean_share_late, y, s=34, color=[dark if i in ends else light for i in range(len(sel))],
               edgecolor="none", zorder=3)
    ax.axvline(overall, color=NEUTRAL["edge"], linestyle="--", linewidth=1, zorder=2)
    for i in ends:
        ax.annotate(f"{100 * sel.mean_share_late[i]:.1f}% (n = {sel.airport_days[i]})", (max(100 * sel.p75[i], overall + 0.3), y[i]),
                    xytext=(6, 0), textcoords="offset points", va="center", fontsize=9, fontweight="bold", color=dark)
    ax.set_yticks(y, [f"{o}  ({r})" for o, r in zip(sel.origin, sel["rank"])], fontsize=8.5)
    for i, lab in enumerate(ax.get_yticklabels()):
        if i in ends:
            lab.set_fontweight("bold")
    ax.text(1, shown + 1, f"... ranks {shown + 1}-{len(tab) - shown}: {len(tab) - 2 * shown} airports not shown ...",
            va="center", fontsize=8, color="#555555", style="italic")
    ax.set_ylim(0.3, 2 * shown + 1.7)
    ax.set_xlim(0, np.ceil(100 * sel.p75.max() / 5) * 5 + (18 if SLIDE else 8))  # slide: room for the value labels
    ax.xaxis.set_major_locator(MultipleLocator(10 if SLIDE else 5))
    ax.xaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.set_xlabel("Share of departures arriving 15+ min late (%)" if SLIDE else SHARE_AXIS)
    ax.set_ylabel("Airport (rank of 74)" if SLIDE else f"{CB['origin']['label']} (rank of 74)")
    ax.grid(axis="y", visible=False)
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([], [], marker="o", color=light, linestyle="none", markersize=6, label="Airport mean"),
                       Line2D([], [], color="#BDBDBD", linewidth=2.2, label="Middle half of the airport's days"),
                       Line2D([], [], color=NEUTRAL["edge"], linestyle="--", linewidth=1,
                              label=f"All airport-days: {overall:.1f}%")],
              loc="lower right" if SLIDE else "center right", bbox_to_anchor=(1, 0.04 if SLIDE else 0.45), fontsize=7.5,
              frameon=True, framealpha=1, edgecolor="none")
    title(fig, "EWR had the highest share of late departures of 74 large airports and HNL the lowest (28.5% against "
               "13.4% of operated departures arriving 15+ minutes late, 791 airport-days each).", 70)
    finish(fig, 0.06)
    caption(fig, f"Rows: the {2 * shown} airports shown cover {sel.airport_days.sum():,} airport-days; all 74 airports "
                 f"cover {len(t):,} airport-days with an outcome (of 58,534). Each airport-day counts once. Middle half: "
                 "25th to 75th percentile of the airport's daily share late.")
    save(fig, "fig_q05_airports_share_late")
    return tab


def two_panel_spread(t, key, labels, highlight, name, finding, xlabel, show_years=False, note=None, label_above=False):
    """Dot chart, one panel per outcome: each dot is the group mean, each bar the middle half of the group's
    airport-days (25th-75th percentile), the dashed line the mean of all airport-days. highlight maps each outcome
    column to the group keys the title names; those get a darker dot and a bold value label. show_years writes under
    each group the years its airport-days come from; note maps (column, key) to extra text for a value label."""
    g = t.groupby(key)
    tab = pd.DataFrame({key: g.size().index, "airport_days": g.size().values,
                        "mean_share_late_pct": (100 * g.share_late.mean()).round(2).values,
                        "p25_share_pct": (100 * g.share_late.quantile(0.25)).round(2).values,
                        "p75_share_pct": (100 * g.share_late.quantile(0.75)).round(2).values,
                        "mean_delay_min": g.mean_delay.mean().round(2).values,
                        "p25_delay_min": g.mean_delay.quantile(0.25).round(2).values,
                        "p75_delay_min": g.mean_delay.quantile(0.75).round(2).values})
    tab.insert(1, "label", [labels[k - 1] for k in tab[key]])
    years = t.groupby(key).year.apply(lambda y: " ".join(str(v) for v in sorted(y.unique())))
    if show_years:
        tab["years"] = years.values
    show(tab, name)
    overall = {"share": 100 * t.share_late.mean(), "delay": t.mean_delay.mean()}
    say(f"All airport-days: n = {len(t):,}, mean share late = {overall['share']:.2f}%, mean delay = {overall['delay']:.2f} min")
    dark, light, bar = NEUTRAL["text"], "#8C8C8C", "#BDBDBD"
    fig, axes = plt.subplots(2, 1, figsize=figsize(6.6, 3.1), sharex=True)
    x = np.arange(len(tab))
    panels = [(axes[0], "share", "mean_share_late_pct", "Share late (%)" if SLIDE else "Share of departures\narriving 15+ min late (%)", "{:.1f}%"),
              (axes[1], "delay", "mean_delay_min", "Avg. delay (min)" if SLIDE else "Average arrival delay\n(minutes)", "{:.2f} min")]
    show_years = show_years and not SLIDE  # slide: no years row (the slide's note says which years each month pools)
    for ax, kind, col, ylab, fmt in panels:
        v, lo, hi = tab[col].values, tab[f"p25_{kind}_{'pct' if kind == 'share' else 'min'}"].values, tab[f"p75_{kind}_{'pct' if kind == 'share' else 'min'}"].values
        marked = [list(tab[key]).index(k) for k in highlight[col]]
        ax.vlines(x, lo, hi, color=bar, linewidth=2.6, zorder=1)
        ax.scatter(x, v, s=40, color=[dark if i in marked else light for i in range(len(x))], edgecolor="none", zorder=3)
        ax.axhline(overall[kind], color=NEUTRAL["edge"], linestyle="--", linewidth=1, zorder=2)
        for i in marked:
            text = fmt.format(v[i]) + ((note or {}).get((col, tab[key][i]), ""))
            if label_above:  # centred above the dot, outlined in white so bars behind stay visible around it
                ax.annotate(text, (x[i], v[i]), xytext=(0, 7), textcoords="offset points", ha="center", va="bottom",
                            fontsize=8.5, fontweight="bold", color=dark, zorder=4,
                            path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
            else:
                ax.annotate(text, (x[i], v[i]), xytext=(7, 0), textcoords="offset points", ha="left", va="center",
                            fontsize=8.5, fontweight="bold", color=dark,
                            bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.6})
        ax.set_ylabel(ylab)
        ax.grid(axis="x", visible=False)
        ax.set_ylim(min(0, lo.min() - 1), hi.max() * 1.08)
        if lo.min() < 0:
            ax.axhline(0, color=NEUTRAL["edge"], linewidth=0.8)
    axes[0].yaxis.set_major_formatter(PercentFormatter(decimals=0))
    axes[1].yaxis.set_major_locator(MultipleLocator(5))
    from matplotlib.lines import Line2D
    axes[0].legend(handles=[Line2D([], [], marker="o", color=light, linestyle="none", markersize=6, label="Mean"),
                            Line2D([], [], color=bar, linewidth=2.6, label="Middle half of airport-days"),
                            Line2D([], [], color=NEUTRAL["edge"], linestyle="--", linewidth=1, label="Mean of all airport-days")],
                   loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=3, fontsize=7.5, frameon=False,
                   **({"handlelength": 1.5, "columnspacing": 1.0} if SLIDE else {}))
    axes[1].set_xticks(x, [lab[:3] for lab in tab.label] if SLIDE else tab.label)
    axes[1].set_xlabel(xlabel.replace("Day of Week", "Day of week") if SLIDE else xlabel)
    if show_years:  # the years each group's airport-days come from, in a row under the group labels
        tr = axes[1].get_xaxis_transform()  # x in data units, y in axes units
        for xi, yrs in zip(x, years.values):
            axes[1].text(xi, -0.15, "\n".join(yrs.split()), transform=tr, ha="center", va="top", fontsize=7,
                         color="#555555", linespacing=1.1)
        axes[1].text(-0.6, -0.15, "Years:", transform=tr, ha="right", va="top", fontsize=7, color="#555555")
        axes[1].xaxis.labelpad = 34
    title(fig, finding)
    finish(fig, 0.075)
    caption(fig, f"Rows: {len(t):,} airport-days with an outcome (of 58,534); "
                 f"{tab.airport_days.min():,}-{tab.airport_days.max():,} airport-days per {xlabel.split(' (')[0].lower()}; "
                 f"each airport-day counts once. Dashed lines: all airport-days, {overall['share']:.1f}% and "
                 f"{overall['delay']:.2f} min. Middle half: 25th to 75th percentile. Early arrivals count as negative minutes."
                 + (" Each month pools the years shown under it: June and July three years, the other months two." if show_years else ""))
    save(fig, name)
    return tab


def fig_q09(t):
    """Line chart overlaid by calendar month: 2019 (blue), June-December 2021 (vermillion, solid) and
    January-July 2022 (vermillion, dashed), so the same month in each period sits in one column."""
    g = t.groupby("year_month")
    tab = pd.DataFrame({"year_month": g.size().index, "year": g.year.first().values, "month": g.month.first().values,
                        "airport_days": g.size().values, "mean_share_late_pct": (100 * g.share_late.mean()).round(2).values})
    tab["period"] = np.where(tab.year == 2019, "2019", "June 2021-July 2022")
    show(tab, "fig_q09")
    per = t.assign(period=np.where(t.year == 2019, "2019", "June 2021-July 2022")).groupby("period").share_late.agg(["size", "mean"])
    show(per.reset_index().assign(mean=lambda d: (100 * d["mean"]).round(2)).rename(columns={"size": "airport_days", "mean": "mean_share_late_pct"}),
         "fig_q09 (period means, as in the title)")
    match = []  # the same calendar months in both periods
    for months, later in [(range(6, 13), 2021), (range(1, 8), 2022)]:
        for yr in (2019, later):
            m = t[(t.year == yr) & t.month.isin(months)].share_late
            match.append({"months": f"{MONTHS[min(months) - 1]}-{MONTHS[max(months) - 1]}", "year": yr,
                          "airport_days": len(m), "mean_share_late_pct": round(100 * m.mean(), 2)})
    match = pd.DataFrame(match)
    show(match, "fig_q09 (same months compared)")
    full = {"Jan": "January", "Feb": "February", "Mar": "March", "Apr": "April", "May": "May", "Jun": "June", "Jul": "July",
            "Aug": "August", "Sep": "September", "Oct": "October", "Nov": "November", "Dec": "December"}
    lines = [(2019, COLORS["period"]["2019"], "-", "2019"),
             (2021, COLORS["period"]["June 2021-July 2022"], "-", "June-December 2021"),
             (2022, COLORS["period"]["June 2021-July 2022"], "--", "January-July 2022")]
    fig, ax = plt.subplots(figsize=figsize(5.0))
    for yr, color, style, label in lines:
        d = tab[tab.year == yr]
        short = {"June-December 2021": "Jun-Dec 2021", "January-July 2022": "Jan-Jul 2022"}.get(label, label) if SLIDE else label
        ax.plot(d.month - 1, d.mean_share_late_pct, color=color, linestyle=style, linewidth=2, marker="o", markersize=4.5,
                label=f"{short} (n = {d.airport_days.sum():,})")
    hi, lo = tab.mean_share_late_pct.idxmax(), tab.mean_share_late_pct.idxmin()
    # highest month: label centred above the point; lowest month: label to the lower right of the point, so it
    # stays clear of the "Same months compared" box in the lower left (analyst's fix, 2026-12-19)
    for i, off, ha, va in ((hi, (0, 9), "center", "bottom"), (lo, (7, -3), "left", "top")):
        r = tab.loc[i]
        ax.annotate(f"{full[MONTHS[r.month - 1]]} {r.year}: {r.mean_share_late_pct:.1f}%\n(n = {r.airport_days:,})",
                    (r.month - 1, r.mean_share_late_pct), xytext=off, textcoords="offset points", ha=ha,
                    va=va, fontsize=8, fontweight="bold", color=NEUTRAL["text"],
                    path_effects=[patheffects.withStroke(linewidth=3, foreground="white")])
    m = match.set_index(["months", "year"]).mean_share_late_pct
    n = match.set_index(["months", "year"]).airport_days
    ax.text(0.01, 0.97 if SLIDE else 0.03, "Same months compared:\n"
            f"Jun-Dec: 2019 {m['Jun-Dec', 2019]:.1f}% (n = {n['Jun-Dec', 2019]:,}), 2021 {m['Jun-Dec', 2021]:.1f}% (n = {n['Jun-Dec', 2021]:,})\n"
            f"Jan-Jul: 2019 {m['Jan-Jul', 2019]:.1f}% (n = {n['Jan-Jul', 2019]:,}), 2022 {m['Jan-Jul', 2022]:.1f}% (n = {n['Jan-Jul', 2022]:,})",
            transform=ax.transAxes, ha="left", va="top" if SLIDE else "bottom", fontsize=7 if SLIDE else 7.5,
            color=NEUTRAL["text"], linespacing=1.3,
            bbox={"facecolor": "white", "edgecolor": "#CCCCCC", "pad": 3})
    ax.set_xticks(range(12), [m[0] for m in MONTHS] if SLIDE else MONTHS)
    ax.set_xlim(-0.5, 11.5)
    ax.set_ylim(6 if SLIDE else 9, 40 if SLIDE else 27.5)  # slide: the "Same months compared" box sits above the lines
    ax.yaxis.set_major_locator(MultipleLocator(4 if SLIDE else 2))
    ax.yaxis.set_major_formatter(PercentFormatter(decimals=0))
    ax.set_ylabel("Share late (%)" if SLIDE else "Share of departures\narriving 15+ min late (%)")
    ax.set_xlabel(CB["month"]["label"])
    ax.grid(axis="x", visible=False)
    ax.legend(loc="lower center", bbox_to_anchor=(0.45 if SLIDE else 0.5, 1.0), fontsize=6.5 if SLIDE else 7, ncol=3, frameon=False,
              handlelength=1.8 if SLIDE else 2.5, columnspacing=0.8 if SLIDE else 1.2)
    title(fig, "The share of late departures was higher in June 2021-July 2022 (20.6%, 31,516 airport-days) than in 2019 (18.3%, "
               "27,005); the highest month was July 2021 (24.0%, 2,294) and the lowest September 2019 (13.2%, 2,216).")
    finish(fig, 0.075)
    caption(fig, f"Rows: {len(t):,} airport-days with an outcome (of 58,534); {tab.airport_days.min():,}-{tab.airport_days.max():,} "
                 "per month; each airport-day counts once. 2020 to May 2021 are not in the data. The period means in the title "
                 "pool different months: June and July count twice in June 2021-July 2022.")
    save(fig, "fig_q09_share_late_by_year_month")


def figures_2_to_5(t):
    """Report Figures 2 to 5, in report order."""
    fig_q05(t)
    two_panel_spread(t, "day_of_week", DAYS, {"mean_share_late_pct": [5, 2], "mean_delay_min": [2, 4]}, "fig_q07_day_of_week",
              "Fridays had the highest share of late departures (21.5%, 8,362 airport-days) and Tuesdays the lowest (17.4%, 8,433); "
              "average delay was also lowest on Tuesdays (3.37 minutes) and highest on Thursdays (7.78 minutes, 8,360).",
              f"{CB['day_of_week']['label']}")
    two_panel_spread(t, "month", MONTHS, {"mean_share_late_pct": [6, 9], "mean_delay_min": [6, 9]}, "fig_q08_month",
              "June had the highest share of late departures (23.5%, 6,660 airport-days) and September the lowest (13.4%, 4,435); "
              "average delay ran from 10.57 minutes in June to -0.09 minutes in September.", f"{CB['month']['label']}",
              show_years=True, note={("mean_delay_min", 9): " (below 0)"}, label_above=True)
    fig_q09(t)


def main():
    apply_style("report")
    plt.rcParams["savefig.bbox"] = "standard"  # keep the saved width at exactly 6.5 inches
    d = pd.read_parquet(DATA)
    t = d[d.share_late.notna()].copy()
    t["share_late"], t["mean_delay"] = t.share_late.astype(float), t.mean_delay.astype(float)
    fig_q04(t)
    figures_2_to_5(t)
    global SLIDE
    SLIDE = True  # second pass: slide versions of report Figures 2 to 5 (used by scripts/19_slides.py)
    plt.rcParams["savefig.bbox"] = "tight"  # slide versions: keep every label inside the saved file
    figures_2_to_5(t)


if __name__ == "__main__":
    main()
