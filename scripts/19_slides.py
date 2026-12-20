"""Step 19: the slide deck. Writes a beamer (LaTeX) deck in presentation/ from the analyst's report sentences,
shortened, with every number read from the same files as the report (output/tables, documentation/codebook.md,
report/static/main.tex and references.bib) and the figures copied from output/figures. Nothing is typed by hand
except words. Compiles the deck to presentation/slides.pdf when latexmk and the beamer class are installed;
otherwise upload the presentation/ folder to Overleaf and compile slides.tex there (beamer, graphicx, booktabs,
lmodern and fontenc are all standard on Overleaf).

Slides: title; the problem and the decision-maker; the data in brief; Figures 2, 3, 4, 5 and 6 of the report;
the two models with their fit; findings; limitations and next steps.

The figures keep the report's files. Each figure's own title (above the plot) and source caption (below it) are
cut off on the slide with LaTeX's trim option, so the plot can be as large as the slide allows: the slide title
carries the finding and a source line sits under the figure. The cut is measured from the figure's PNG.

Writes: presentation/slides.tex, presentation/figures/*.pdf (copies), presentation/slides.pdf (if compiled).
Run from the project folder:  python3 scripts/19_slides.py
"""
import re
import shutil
import subprocess
from pathlib import Path

import matplotlib.image as mpimg
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
FIGS = ROOT / "output" / "figures"
REPORT = ROOT / "report" / "static"
OUT = ROOT / "presentation"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def t(name, **kw):
    return pd.read_csv(TABLES / f"{name}.csv", **kw)


def n0(v):  # whole number with thousands separators
    return f"{int(round(float(v))):,}"


def pct(v, d=2):  # a proportion shown as a percentage, LaTeX-escaped
    return f"{100 * float(v):.{d}f}\\%"


def tex(s):
    return s.replace("&", "\\&").replace("_", "\\_")


def col(df, start):
    return [c for c in df.columns if c.startswith(start)][0]


# ---------------------------------------------------------------- numbers, all from files
def numbers():
    N = {}
    main = (REPORT / "main.tex").read_text()
    for k in ("title", "author", "date"):
        N[k] = re.search(r"\\" + k + r"\{([^}]*)\}", main).group(1)
    bib = (REPORT / "references.bib").read_text()
    N["kaggle_version"] = re.search(r"Version (\d+)", bib).group(1)
    cb = (ROOT / "documentation" / "codebook.md").read_text()
    lab = {m.group(1): m.group(2).strip() for m in re.finditer(r"^\| (\w+) \| ([^|]+)\|", cb, flags=re.M)}
    N["late_minutes"] = re.search(r"(\d+)\+ minutes", lab["share_late"]).group(1)
    N["bad_cut"] = re.search(r"(\d+)%", lab["bad_day"]).group(1)

    steps = t("06_cleaning_steps")
    N["flights_raw"] = n0(steps.loc[steps.plan_step == steps.plan_step.min(), "rows_before"].iloc[0])
    N["airport_days"] = n0(steps.loc[steps.plan_step == steps.plan_step.max(), "rows_after"].iloc[0])
    plan = t("05_cleaning_plan_counts", header=None, names=["step", "item", "value"])
    # the departures cutoff whose airport-days equal the processed file's airport-days, and its airport count
    days = plan[plan["item"].astype(str).str.fullmatch(r"cutoff \d+: airport-days")]
    kept = days[days["value"].astype(float).round() == steps["rows_after"].iloc[-1]]["item"].iloc[0]
    N["min_departures"] = re.search(r"cutoff (\d+)", kept).group(1)
    N["airports"] = n0(plan.loc[plan["item"] == f"cutoff {N['min_departures']}: airports", "value"].iloc[0])

    # 2018: the months before the largest jump in 2018-as-%-of-2019 are the incomplete ones
    m18 = t("03_flights_per_month_2018_vs_2019").sort_values("Month")
    share = m18["2018 as % of 2019"]
    srt = share.sort_values().to_numpy()
    cut = srt[np.argmax(np.diff(srt)) + 1]
    low = m18[share < cut]
    N["y2018"] = re.search(r"Flights (\d{4})", " ".join(m18.columns)).group(1)
    N["m2018"] = f"{MONTHS[low.Month.min() - 1]}--{MONTHS[low.Month.max() - 1]}"
    N["p2018"] = f"{share[share < cut].min():.0f}--{share[share < cut].max():.0f}\\%"

    # periods and the gap between them, from the year-month table
    ym = t("09_q09a_by_year_month")["Year and month"].tolist()
    per = t("09_q09b_by_period").set_index("Period")
    N["period_a"], N["period_b"] = per.index[0], per.index[1]
    gap = [(a, b) for a, b in zip(ym, ym[1:]) if (int(b[:4]) * 12 + int(b[5:])) - (int(a[:4]) * 12 + int(a[5:])) > 1][0]
    g0 = int(gap[0][:4]) * 12 + int(gap[0][5:]) + 1   # month after the last month before the gap (Jan = 1)
    g1 = int(gap[1][:4]) * 12 + int(gap[1][5:]) - 1
    N["gap"] = f"{MONTHS[(g0 - 1) % 12]} {(g0 - 1) // 12} to {MONTHS[(g1 - 1) % 12]} {(g1 - 1) // 12}"
    S = col(per, "Mean: Share")
    N["per_a"] = (pct(per[S].iloc[0]), n0(per["Airport-days (n)"].iloc[0]))
    N["per_b"] = (pct(per[S].iloc[1]), n0(per["Airport-days (n)"].iloc[1]))

    q1 = t("09_q01_share_late_distribution")
    N["mean_late"], N["n_outcome"] = pct(q1["Mean"][0]), n0(q1["Airport-days (n)"][0])

    q5 = t("09_q05_airports_by_share_late")
    S5 = col(q5, "Mean: Share")
    N["top"] = [(r["Origin Airport"], pct(r[S5])) for _, r in q5.head(5).iterrows()]
    N["low"] = (q5["Origin Airport"].iloc[-1], pct(q5[S5].iloc[-1]))
    N["airport_n"] = sorted({n0(v) for v in (q5["Airport-days (n)"].iloc[0], q5["Airport-days (n)"].iloc[-1])})
    N["top_n_range"] = (n0(q5.head(5)["Airport-days (n)"].min()), n0(q5.head(5)["Airport-days (n)"].max()))

    q7 = t("09_q07_by_day_of_week").set_index("Day")
    S7 = col(q7, "Mean: Share")
    N["dow"] = {d: (pct(q7.loc[d, S7]), n0(q7.loc[d, "Airport-days (n)"])) for d in q7.index}
    N["dow_hi"], N["dow_lo"] = q7[S7].idxmax(), q7[S7].idxmin()

    q8 = t("09_q08_by_month").set_index("Month")
    S8 = col(q8, "Mean: Share")
    N["mon"] = {MONTHS[m - 1]: (pct(q8.loc[m, S8]), n0(q8.loc[m, "Airport-days (n)"])) for m in q8.index}
    N["mon_hi"], N["mon_lo"] = MONTHS[q8[S8].idxmax() - 1], MONTHS[q8[S8].idxmin() - 1]

    cm = t("09_corr_matrix", index_col=0)
    code = {c.split("[")[-1].rstrip("]"): c for c in cm.columns}
    r = lambda a, b: f"{cm.loc[code[a], code[b]]:.2f}"
    N["r_7d"], N["r_sched"] = r("share_late", "share_late_7d_lag2"), r("share_late", "flights_scheduled")
    N["r_lag"] = r("share_late_lag2", "mean_delay_lag2")

    cat = t("12_categorical_candidates").set_index("Variable")
    N["gap_airport"], N["gap_month"], N["gap_day"] = (f"{cat.loc[v, 'Gap (points)']:.2f}" for v in ("origin", "month", "day_of_week"))

    f13, f14 = t("13_share_late_fit").iloc[0], t("14_bad_day_fit").iloc[0]
    N["n_model"] = n0(f13["Rows used"])
    N["r2_1"], N["r2_2"] = f"{f13['R-squared']:.4f}", f"{f14['R-squared']:.4f}"
    N["r2_1s"], N["r2_2s"] = f"{f13['R-squared']:.2f}", f"{f14['R-squared']:.2f}"
    N["rmse_pp"] = f"{f13['RMSE (percentage points)']:.2f}"
    N["below0"] = n0(f14["Predictions below 0"])
    N["acc"], N["acc_base"] = pct(f14["Share classified correctly"]), pct(f14["Share correct by always guessing it"])
    N["cutoff"] = f"{f14['Cutoff']:g}"
    cf = t("14_bad_day_confusion", index_col=0)
    N["pred_yes"] = n0(cf.loc["Total", "Predicted yes (0.5 or more)"])
    N["hit"] = n0(cf.loc["Actual yes", "Predicted yes (0.5 or more)"])
    N["missed"] = n0(cf.loc["Actual yes", "Predicted no (below 0.5)"])
    N["bad_total"] = n0(cf.loc["Actual yes", "Total"])
    expl = (REPORT / "sections" / "04_exploration.tex").read_text()
    N["captions"] = dict(re.findall(r"\\includegraphics\[[^\]]*\]\{(\w+)\}.*?\\caption\{(.*?)\}\n", expl, flags=re.S))
    rn = t("16_report_numbers").set_index("item")
    get = lambda s: rn[rn.index.str.contains(s, regex=False)]["value"].iloc[0]
    N["precision"] = f"{get('predicted bad days that were actual bad days'):.1f}\\%"
    N["recall"] = f"{get('actual bad days that were predicted bad days'):.1f}\\%"
    N["crews"], N["crews_max"] = n0(get("maximum pool")), n0(get("most crews"))
    N["crew_pct"] = [f"{get(s):g}\\%" for s in ("by the first crew", "by the second crew", "by the third crew")]
    return N


# ---------------------------------------------------------------- figures: copy and measure the cut
BLANK, CAPTION_GRAY = 0.85, 0.25  # row darkness: lighter than BLANK is empty; caption text is gray (about 0.33)


def trim_for(name):
    """Bottom and top cut in bp. Top: the figure's own title, which is the first block of text, and the gap of at
    least 20 rows after it. Bottom: the source caption, the gray text at the foot of the figure (the darkest ink
    in each row is lighter than CAPTION_GRAY there, while the plot above has darker ink)."""
    a = mpimg.imread(FIGS / f"{name}.png")
    dark = (a[..., :3].mean(axis=2) if a.ndim == 3 else a).min(axis=1)
    h, ink = len(dark), dark < BLANK
    first = int(np.argmax(ink))
    row, gap = first, 0
    while gap < 20:                              # walk down through the title until a 20-row gap
        row += 1
        gap = gap + 1 if not ink[row] else 0
    top = row - 4
    row = h
    while row > 0 and dark[row - 1] > CAPTION_GRAY:   # up through the gray caption and the blank rows
        row -= 1
    while row < h and not ink[row]:                   # back down to the caption's first row of text
        row += 1
    bottom = h - (row - 6)                            # cut from 6 rows above the caption to the foot
    pdf = (FIGS / f"{name}.pdf").read_bytes()
    box = [float(v) for v in re.search(rb"/MediaBox\s*\[\s*([\d.\s]+)\]", pdf).group(1).split()]
    k = box[3] / h  # bp per PNG row (same figure, same size)
    return round(bottom * k, 1), round(top * k, 1)


FIGURES = [  # report figure number, file
    (2, "fig_q05_airports_share_late"), (3, "fig_q07_day_of_week"), (4, "fig_q08_month"),
    (5, "fig_q09_share_late_by_year_month"), (6, "09_corr_heatmap")]


# ---------------------------------------------------------------- the deck
def deck(N, trims):
    src = "Source: BTS Marketing Carrier On-Time Performance, via Kaggle (R.~Mulla, version " + N["kaggle_version"] + ")."

    def figslide(num, name, title, note):
        b, tp = trims[name]
        return f"""
\\begin{{frame}}[t]{{{title}}}
  \\vspace{{-4pt}}
  \\centering
  \\includegraphics[trim=0 {b}bp 0 {tp}bp, clip, height=0.73\\textheight, width=\\textwidth, keepaspectratio]{{figures/{name}}}\\par
  {{\\scriptsize Report Figure {num}: {N['captions'][name]}{(' ' + note) if note else ''} {src}\\par}}
\\end{{frame}}
"""

    d, m = N["dow"], N["mon"]
    top5 = ", ".join(f"{a} ({p})" for a, p in N["top"])
    body = f"""% presentation/slides.tex -- written by scripts/19_slides.py; do not edit by hand (rerun the script).
% The analyst's report sentences (report/static/sections/*.tex), shortened; every number is read from
% output/tables, documentation/codebook.md, report/static/main.tex or references.bib by the script.
\\documentclass[11pt,aspectratio=43]{{beamer}}
\\usepackage[T1]{{fontenc}}
\\usepackage{{lmodern}}
\\usepackage{{graphicx}}
\\usepackage{{booktabs}}
\\usetheme{{default}}
\\setbeamertemplate{{navigation symbols}}{{}}
\\setbeamertemplate{{footline}}[frame number]
\\definecolor{{projtext}}{{HTML}}{{222222}}
\\definecolor{{projnavy}}{{HTML}}{{00204C}}
\\setbeamercolor{{frametitle}}{{fg=projnavy}}
\\setbeamercolor{{title}}{{fg=projnavy}}
\\setbeamercolor{{normal text}}{{fg=projtext}}
\\setbeamercolor{{itemize item}}{{fg=projnavy}}
\\setbeamerfont{{frametitle}}{{size=\\large,series=\\bfseries}}
\\setlength{{\\leftmargini}}{{1.2em}}\n\\setbeamersize{{text margin left=6mm, text margin right=6mm}}

\\title{{{N['title']}}}
\\subtitle{{Where to stage reserve crews: late departures at {N['airports']} large U.S.\\ airports}}
\\author{{{N['author']}}}
\\date{{{N['date']}}}

\\begin{{document}}

\\begin{{frame}}
  \\titlepage
\\end{{frame}}

\\begin{{frame}}{{The problem and the decision-maker}}
  \\begin{{itemize}}
    \\item An airline's operations control manager decides each afternoon where reserve crews should be positioned for the following day.
    \\item When flights are delayed, crews use up more of their legally allowed working hours, so an extra crew at an airport expected to run late could help.
    \\item The unit studied is one large airport on one day: an airport-day.
    \\item Outcomes: the share of operated departures arriving {N['late_minutes']}+ minutes late, and a bad day ({N['bad_cut']}\\% or more of them late).
  \\end{{itemize}}
\\end{{frame}}

\\begin{{frame}}{{The data in brief}}
  \\begin{{itemize}}
    \\item Kaggle ``Flight Status Prediction'' (R.~Mulla, version {N['kaggle_version']}), republishing the Bureau of Transportation Statistics On-Time Performance table: {N['flights_raw']} flight records.
    \\item Study period: {N['period_a']} and {N['period_b']}. {N['y2018']} was excluded (only {N['p2018']} of 2019's flights in {N['m2018']}); {N['gap']} was excluded because of COVID.
    \\item {N['airport_days']} airport-days at {N['airports']} airports averaging at least {N['min_departures']} scheduled departures per day.
    \\item On an average airport-day, {N['mean_late']} of operated departures arrived at least {N['late_minutes']} minutes late ({N['n_outcome']} airport-days with an arrival result).
  \\end{{itemize}}
\\end{{frame}}
"""
    a1, p1 = N["top"][0]
    body += figslide(2, "fig_q05_airports_share_late",
                     f"{a1} had the highest share late ({p1}), {N['low'][0]} the lowest ({N['low'][1]}), "
                     f"{' and '.join(N['airport_n'])} airport-days each", "")
    hi, lo = N["dow_hi"], N["dow_lo"]
    body += figslide(3, "fig_q07_day_of_week",
                     f"{hi}s ran latest ({d[hi][0]}, {d[hi][1]} airport-days), {lo}s least ({d[lo][0]}, {d[lo][1]})", "")
    hi, lo = N["mon_hi"], N["mon_lo"]
    body += figslide(4, "fig_q08_month",
                     f"{hi} had the highest share late ({m[hi][0]}, {m[hi][1]} airport-days), {lo} the lowest ({m[lo][0]}, {m[lo][1]})",
                     "")
    body += figslide(5, "fig_q09_share_late_by_year_month",
                     f"{N['period_b']} ran later than {N['period_a']}: {N['per_b'][0]} ({N['per_b'][1]} airport-days) against {N['per_a'][0]} ({N['per_a'][1]})", "")
    body += figslide(6, "09_corr_heatmap",
                     f"The 7-day average share late, ending 2 days before, tracks share late (r = {N['r_7d']}) more than traffic does (r = {N['r_sched']})",
                     "")
    body += f"""
\\begin{{frame}}{{The two models and their fit}}
  Ordinary linear regressions on the same seven predictors known the afternoon before, fitted on {N['n_model']} airport-days.
  \\vspace{{6pt}}
  \\begin{{center}}
  \\begin{{tabular}}{{lll}}
    \\toprule
    & Model 1: share late & Model 2: bad day \\\\
    \\midrule
    Kind & regression & linear probability \\\\
    R-squared & {N['r2_1']} & {N['r2_2']} \\\\
    Typical error & {N['rmse_pp']} points & -- \\\\
    Correct at {N['cutoff']} cutoff & -- & {N['acc']} \\\\
    Correct if always ``no'' & -- & {N['acc_base']} \\\\
    \\bottomrule
  \\end{{tabular}}
  \\end{{center}}
  \\vspace{{6pt}}
  \\begin{{itemize}}
    \\item At the {N['cutoff']} cutoff, Model 2 called {N['pred_yes']} airport-days bad days; {N['hit']} were correct, but it missed {N['missed']} of the {N['bad_total']} actual bad days.
  \\end{{itemize}}
\\end{{frame}}

\\begin{{frame}}{{Findings for the decision-maker}}
  \\begin{{itemize}}
    \\item \\textbf{{Where to watch.}} Late departures differed most between airports ({N['gap_airport']} points between highest and lowest) rather than months ({N['gap_month']}) or days ({N['gap_day']}). Highest: {top5}.
    \\item \\textbf{{When to watch.}} Thursdays, Fridays and Sundays ran later than Tuesdays and Wednesdays; June, July and December highest, September and November lowest.
    \\item \\textbf{{Day-before information helps, but only partly.}} Recent history was the most useful predictor; R-squared {N['r2_1s']} and {N['r2_2s']}.
    \\item \\textbf{{The {N['cutoff']} cutoff.}} {N['precision']} of predicted bad days were bad days, but only {N['recall']} of bad days were caught.
  \\end{{itemize}}
\\end{{frame}}

\\begin{{frame}}{{Limitations and next steps}}
  \\textbf{{Limitations}}
  \\begin{{itemize}}
    \\item Both models were fitted and evaluated on the same {N['n_model']} airport-days, with no separate test data.
    \\item The linear probability model gave {N['below0']} predicted probabilities below zero.
    \\item Share late and average delay two days before correlate (r = {N['r_lag']}), so their slopes are hard to separate.
    \\item No weather, crew or staffing data; {N['gap']} is not in the study.
  \\end{{itemize}}
  \\textbf{{Next steps}}
  \\begin{{itemize}}
    \\item Prescriptive step: stage {N['crews']} reserve crews (at most {N['crews_max']} per airport; the first prevents {N['crew_pct'][0]} of forecast late departures, the second {N['crew_pct'][1]}, the third {N['crew_pct'][2]}).
    \\item Test both models on airport-days not used to fit them.
  \\end{{itemize}}
\\end{{frame}}

\\end{{document}}
"""
    return body


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "figures").mkdir(exist_ok=True)
    N = numbers()
    trims = {}
    for _, name in FIGURES:
        shutil.copy2(FIGS / f"{name}.pdf", OUT / "figures" / f"{name}.pdf")
        trims[name] = trim_for(name)
    (OUT / "slides.tex").write_text(deck(N, trims))
    print("Wrote presentation/slides.tex and presentation/figures/ (" + str(len(FIGURES)) + " figures)")
    for name, (b, tp) in trims.items():
        print(f"  {name}: cut {tp} bp (title) from the top and {b} bp (caption) from the bottom")
    latexmk = shutil.which("latexmk")
    have_beamer = latexmk and subprocess.run(["kpsewhich", "beamer.cls"], capture_output=True, text=True).stdout.strip()
    if not have_beamer:
        print("Not compiled here: latexmk or the beamer class is not installed. Upload presentation/ to Overleaf and "
              "compile slides.tex there.")
        return
    r = subprocess.run([latexmk, "-pdf", "-interaction=nonstopmode", "-halt-on-error", "slides.tex"], cwd=OUT,
                       capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:]); raise SystemExit("LaTeX failed; see the log above")
    log = (OUT / "slides.log").read_text(errors="replace")
    pages = re.search(r"Output written on slides\.pdf \((\d+) pages?", log).group(1)
    overfull = len(re.findall(r"^Overfull \\[hv]box", log, flags=re.M))
    subprocess.run([latexmk, "-c", "slides.tex"], cwd=OUT, capture_output=True)
    for ext in ("nav", "snm", "vrb"):  # beamer's own helper files, which latexmk -c leaves
        (OUT / f"slides.{ext}").unlink(missing_ok=True)
    print(f"Compiled presentation/slides.pdf ({pages} slides; {overfull} overfull boxes, i.e. text past an edge)")


if __name__ == "__main__":
    main()
