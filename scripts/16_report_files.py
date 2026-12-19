"""Step 16: the generated files of the static report (no numbers typed by hand). Changes no data.

Writes to report/static/:
- tables/13_share_late_estimates.tex, 14_bad_day_estimates.tex, 14_bad_day_confusion.tex, 15_case_predictions.tex:
  table bodies built from the CSV files of the same names in output/tables (booktabs)
- tables/appendix_codebook.tex and appendix_wrangling_log.tex: the codebook and wrangling log, converted from
  documentation/codebook.md and documentation/wrangling_log.md (longtable)
- figures/*.pdf: copies of the figures the report uses, from output/figures

Also writes output/tables/16_report_numbers.csv: numbers the report text uses that no earlier table stores (month
means of the 7-day average share late on the model rows, two shares from the cutoff table, and the crew-planning
assumptions read from the prescriptive statement in documentation/proposal.md).

The section files in report/static/sections/ and report/static/main.tex load these with \\input and \\includegraphics.

Run from the project folder:  python3 scripts/16_report_files.py
"""
import importlib.util
import re
import shutil
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
REPORT = ROOT / "report" / "static"
OUT = REPORT / "tables"
FIGS = ["fig_q04_share_late_vs_mean_delay", "fig_q05_airports_share_late", "fig_q07_day_of_week", "fig_q08_month",
        "fig_q09_share_late_by_year_month", "09_corr_heatmap", "fig_m1_predicted_vs_actual",
        "fig_m1_errors_vs_predicted", "fig_m2_predicted_probability_by_actual"]


def tex(s):
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$")):
        s = s.replace(a, b)
    return s


def num(v):
    return f"{v:.7f}" if 0 < abs(v) < 0.001 else f"{v:.4f}"


def pval(p):
    return "$<$0.001" if p < 0.001 else f"{p:.3f}"


def term(t):
    if ": " in t:
        var, level = t.split(": ")
        return rf"\texttt{{{tex(var)}}}: {level}"
    return t if t == "Intercept" else rf"\texttt{{{tex(t)}}}"


def estimates(src, dst, source_note):
    e = pd.read_csv(TABLES / src)
    rows = [rf"{term(r.Term)} & {num(r.Estimate)} & {num(r._3)} & {r.t:.2f} & {pval(r._5)} & [{num(r._6)}, {num(r._7)}] \\"
            for r in e.itertuples()]
    body = [f"% Built by scripts/16_report_files.py from output/tables/{src}; {source_note}",
            r"\begin{tabular}{lrrrrl}", r"\toprule",
            r"Term & Estimate & Std.\ error & $t$ & $p$-value & 95\% interval \\", r"\midrule", *rows,
            r"\bottomrule", r"\end{tabular}"]
    (OUT / dst).write_text("\n".join(body) + "\n")


def confusion():
    c = pd.read_csv(TABLES / "14_bad_day_confusion.csv", index_col=0)
    rows = [rf"{i} & {int(r.iloc[0]):,} & {int(r.iloc[1]):,} & {int(r.iloc[2]):,} \\" for i, r in c.iterrows()]
    body = ["% Built by scripts/16_report_files.py from output/tables/14_bad_day_confusion.csv (58,456 airport-days)",
            r"\begin{tabular}{lrrr}", r"\toprule",
            r" & Predicted no (below 0.5) & Predicted yes (0.5 or more) & Total \\", r"\midrule",
            *rows[:2], r"\midrule", rows[2], r"\bottomrule", r"\end{tabular}"]
    (OUT / "14_bad_day_confusion.tex").write_text("\n".join(body) + "\n")


def cases():
    c = pd.read_csv(TABLES / "15_case_predictions.csv")
    rows = []
    for r in c.itertuples(index=False):
        d = r._asdict()
        rows.append(rf"{tex(r.Case)} & {r.share_late_7d_lag2:.2f} & {r.share_late_lag2:.2f} & {r.mean_delay_lag2:g} & "
                    rf"{r.cancel_share_lag2:.2f} & {r.flights_scheduled:,} & {r.day_of_week} & {r.month} & "
                    rf"{d['_9']:.2f}\% & {d['_10']:.2f} \\")
    body = ["% Built by scripts/16_report_files.py from output/tables/15_case_predictions.csv; no predictor value is",
            "% outside the range of the 58,456 fitted airport-days (output/tables/15_case_range_check.csv)",
            r"\begin{tabular}{p{3.2cm}rrrrrllrr}", r"\toprule",
            r"Case & 7-day avg. & Late 2 days before & Delay 2 days before (min) & Cancelled 2 days before & "
            r"Scheduled & Day & Month & Predicted share late & Probability of bad day \\", r"\midrule", *rows,
            r"\bottomrule", r"\end{tabular}"]
    (OUT / "15_case_predictions.tex").write_text("\n".join(body) + "\n")


def md_cell(s):
    """One markdown table cell to LaTeX: escape special characters, `code` to typewriter, **bold**, quotes."""
    s = s.strip()
    codes = []
    s = re.sub(r"`([^`]*)`", lambda m: codes.append(m.group(1)) or f"@@C{len(codes) - 1}@@", s)
    s = tex(s).replace("{", r"\{").replace("}", r"\}").replace("~", r"\textasciitilde{}").replace("^", r"\^{}")
    s = s.replace("<", r"\textless{}\allowbreak{}").replace(">", r"\textgreater{}").replace(r"\textbackslash\{\}", r"\textbackslash{}")
    s = s.replace("[", r"\allowbreak{}[").replace("=", r"=\allowbreak{}")
    s = s.replace(r"\_", r"\_\allowbreak{}").replace("/", r"/\allowbreak{}")
    s = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", s)
    s = re.sub(r'"([^"]*)"', r"``\1''", s)
    for i, c in enumerate(codes):
        s = s.replace(f"@@C{i}@@", r"\texttt{" + tex(c).replace("<", r"\textless{}").replace(">", r"\textgreater{}") + "}")
    return s


def md_table(src, dst, widths, caption, label):
    """Every markdown table row in a documentation file, as one landscape longtable."""
    rows = [l for l in (ROOT / "documentation" / src).read_text().splitlines()
            if l.startswith("| ") and not set(l.replace("|", "").strip()) <= set("-")]
    cells = [[c for c in r.strip().strip("|").split(" | ")] for r in rows]
    head, body = cells[0], cells[1:]
    assert all(len(r) == len(head) for r in body), src
    spec = "".join(rf">{{\raggedright\arraybackslash}}p{{{w}cm}}" for w in widths)
    hdr = " & ".join(rf"\textbf{{{md_cell(h)}}}" for h in head) + r" \\"
    lines = [f"% Built by scripts/16_report_files.py from documentation/{src} ({len(body)} rows)",
             r"\begin{landscape}", r"\scriptsize", r"\setlength{\tabcolsep}{3pt}", rf"\begin{{longtable}}{{{spec}}}",
             rf"\caption{{{tex(caption)}}}\label{{{label}}} \\", r"\toprule", hdr, r"\midrule", r"\endfirsthead",
             r"\toprule", hdr, r"\midrule", r"\endhead", r"\bottomrule", r"\endlastfoot"]
    lines += [" & ".join(md_cell(c) for c in r) + r" \\" for r in body]
    lines += [r"\end{longtable}", r"\end{landscape}"]
    (OUT / dst).write_text("\n".join(lines) + "\n")
    return len(body)


def report_numbers():
    """Numbers used in the report text that no earlier table stores, each with its count and where it comes from."""
    spec = importlib.util.spec_from_file_location("model1", ROOT / "scripts" / "13_model_share_late.py")
    model1 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(model1)
    d = pd.read_parquet(model1.DATA)
    cols = [model1.TARGET] + model1.NUMERIC + list(model1.BASE)
    m = d.dropna(subset=cols)  # the model rows: target and all seven predictors present (as in scripts 13 and 14)
    rows = []
    for month, name in ((1, "January"), (10, "October")):
        g = m[m.month == month]
        for var, label in (("share_late_7d_lag2", "mean 7-day average share late, ending 2 days before"),
                           ("share_late", "mean share late")):
            rows.append({"item": f"{name}: {label} (model rows)", "value": round(100 * g[var].mean(), 2), "unit": "%",
                         "numerator": "", "denominator": "", "airport_days": len(g),
                         "source": f"data/processed/airport_days.parquet, {len(m):,} model rows, month = {month}"})
    conf = pd.read_csv(TABLES / "14_bad_day_confusion.csv", index_col=0)
    hit = int(conf.loc["Actual yes", "Predicted yes (0.5 or more)"])
    for label, den, where in (("predicted bad days that were actual bad days", int(conf.loc["Total", "Predicted yes (0.5 or more)"]),
                               "Total, Predicted yes"),
                              ("actual bad days that were predicted bad days", int(conf.loc["Actual yes", "Total"]),
                               "Actual yes, Total")):
        rows.append({"item": f"Model 2 at the 0.5 cutoff: {label}", "value": round(100 * hit / den, 2), "unit": "%",
                     "numerator": hit, "denominator": den, "airport_days": den,
                     "source": f"output/tables/14_bad_day_confusion.csv: Actual yes, Predicted yes / {where}"})
    text = (ROOT / "documentation" / "proposal.md").read_text()
    pres = next(l for l in text.splitlines() if l.startswith("| Prescriptive |"))
    pats = [("maximum pool of reserve crews nationwide", r"maximum pool of (\d+) reserve crews", "crews"),
            ("most crews at any one airport", r"no more than (\d+) crews at any one airport", "crews"),
            ("share of forecast late departures prevented by the first crew", r"first crew at an airport prevents (\d+)%", "%"),
            ("share prevented by the second crew", r"the second (\d+)%", "%"),
            ("share prevented by the third crew", r"the third (\d+)%", "%")]
    for label, pat, unit in pats:
        found = re.findall(pat, pres)
        assert len(found) == 1, f"proposal.md: expected one match for {pat!r}, found {found}"
        rows.append({"item": f"Planning assumption: {label}", "value": int(found[0]), "unit": unit, "numerator": "",
                     "denominator": "", "airport_days": "", "source": "documentation/proposal.md, Prescriptive statement"})
    out = pd.DataFrame(rows, dtype=object)  # object keeps the whole-number assumptions as 20, not 20.0
    out.to_csv(TABLES / "16_report_numbers.csv", index=False)
    print("Wrote output/tables/16_report_numbers.csv")
    print(out[["item", "value", "unit", "airport_days"]].to_string(index=False))


def main():
    report_numbers()
    OUT.mkdir(parents=True, exist_ok=True)
    (REPORT / "figures").mkdir(exist_ok=True)
    for f in FIGS:
        shutil.copy2(ROOT / "output" / "figures" / f"{f}.pdf", REPORT / "figures" / f"{f}.pdf")
        print(f"Copied output/figures/{f}.pdf to report/static/figures/")
    n = md_table("codebook.md", "appendix_codebook.tex", [1.6, 1.5, 1.9, 1.4, 1.5, 1.5, 1.4, 1.45, 2.3, 2.6, 2.05],
                 "Codebook (documentation/codebook.md).", "tab:codebook")
    print(f"Codebook: {n} variables")
    n = md_table("wrangling_log.md", "appendix_wrangling_log.tex", [1.2, 7.0, 5.4, 2.2, 2.2, 2.4],
                 "Wrangling log (documentation/wrangling_log.md).", "tab:wrangling")
    print(f"Wrangling log: {n} steps")
    estimates("13_share_late_estimates.csv", "13_share_late_estimates.tex", "model 1, 58,456 airport-days")
    estimates("14_bad_day_estimates.csv", "14_bad_day_estimates.tex", "model 2, 58,456 airport-days")
    confusion()
    cases()
    for p in sorted(OUT.glob("*.tex")):
        print(f"Wrote {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
