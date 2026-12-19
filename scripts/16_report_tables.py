"""Step 16: LaTeX tables for the static report, built from the saved output tables (no numbers typed by hand).

Reads output/tables/13_share_late_estimates.csv, 14_bad_day_estimates.csv, 14_bad_day_confusion.csv and
15_case_predictions.csv. Writes one LaTeX table body per file to report/static/tables/, which the section files in
report/static/sections/ load with \\input. Changes no data. The tables use the booktabs package.

Run from the project folder:  python3 scripts/16_report_tables.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
OUT = ROOT / "report" / "static" / "tables"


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
    body = [f"% Built by scripts/16_report_tables.py from output/tables/{src}; {source_note}",
            r"\begin{tabular}{lrrrrl}", r"\toprule",
            r"Term & Estimate & Std.\ error & $t$ & $p$-value & 95\% interval \\", r"\midrule", *rows,
            r"\bottomrule", r"\end{tabular}"]
    (OUT / dst).write_text("\n".join(body) + "\n")


def confusion():
    c = pd.read_csv(TABLES / "14_bad_day_confusion.csv", index_col=0)
    rows = [rf"{i} & {int(r.iloc[0]):,} & {int(r.iloc[1]):,} & {int(r.iloc[2]):,} \\" for i, r in c.iterrows()]
    body = ["% Built by scripts/16_report_tables.py from output/tables/14_bad_day_confusion.csv (58,456 airport-days)",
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
    body = ["% Built by scripts/16_report_tables.py from output/tables/15_case_predictions.csv; no predictor value is",
            "% outside the range of the 58,456 fitted airport-days (output/tables/15_case_range_check.csv)",
            r"\begin{tabular}{p{3.2cm}rrrrrllrr}", r"\toprule",
            r"Case & 7-day avg. & Late 2 days before & Delay 2 days before (min) & Cancelled 2 days before & "
            r"Scheduled & Day & Month & Predicted share late & Probability of bad day \\", r"\midrule", *rows,
            r"\bottomrule", r"\end{tabular}"]
    (OUT / "15_case_predictions.tex").write_text("\n".join(body) + "\n")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    estimates("13_share_late_estimates.csv", "13_share_late_estimates.tex", "model 1, 58,456 airport-days")
    estimates("14_bad_day_estimates.csv", "14_bad_day_estimates.tex", "model 2, 58,456 airport-days")
    confusion()
    cases()
    for p in sorted(OUT.glob("*.tex")):
        print(f"Wrote {p.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
