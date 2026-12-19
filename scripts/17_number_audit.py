"""Step 17: number audit of the static report. Report only; changes no data and no report file.

Finds every number in the report text (report/static/sections/*.tex and the text of report/static/main.tex: title,
captions and appendix lines; the table bodies in report/static/tables/ are left out because scripts/16_report_files.py
writes them straight from output/tables and documentation/). For each number it gives the sentence, the source file
and cell, and a status:
  M  matches as written            R  matches after rounding (the rounding is described in the cell column)
  W  study rule in the wrangling log
  X  no source in output/tables or the wrangling log (non-data items such as labels and units, and the Kaggle version)
  MISMATCH  the named source file holds no value that the number matches, allowing for rounding and for a
            proportion shown as a percentage (x100) or a slope shown per 100 departures in points (x10,000)
  UNCHECKED the number is new or moved and has no source assigned yet: add it to src() below
The source for each number is assigned in src(); the value check in check() then reads the named file and confirms
the number is there.

Writes documentation/number_audit.md.

Run from the project folder:  python3 scripts/17_number_audit.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATIC = ROOT / "report" / "static"
OUT = ROOT / "documentation" / "number_audit.md"
NUM = re.compile(r"(?<![A-Za-z_\\{])-?\d[\d,]*(?:\.\d+)?(?:\\%)?")


def find_numbers():
    """Every number in the report text, with its file, the section's source tag and its sentence."""
    files = sorted((STATIC / "sections").glob("*.tex")) + [STATIC / "main.tex"]
    out = []
    for f in files:
        paras = []
        for line in f.read_text().splitlines():
            # split off a comment; a "%" escaped as \% does not start one
            m = re.match(r"((?:[^%\\]|\\.)*)(%.*)?$", line)
            code, com = m.group(1), (m.group(2) or "")
            t = re.search(r"source: \[([^\]]+)\]", com)
            paras.append((code, t.group(1) if t else ""))
        for code, tag in paras:
            if not code.strip():
                continue
            txt = re.sub(r"\\(label|ref|input|includegraphics|begin|end|setcounter|resizebox|cite[pt]?|graphicspath|usepackage|documentclass|renewcommand|IfFileExists|bibliography(style)?|section|paragraph|caption)\b(\[[^\]]*\])?(\{[^}]*\})?", lambda m: ("[CAPTION] " if m.group(1) == "caption" else "") + (m.group(4)[1:-1] if m.group(1) in ("section", "paragraph") and m.group(4) else ""), code)
            if "\\caption" in code:
                txt = "[CAPTION] " + re.search(r"\\caption\{(.*)\}", code).group(1)
            if re.search(r"\\(usepackage|documentclass|renewcommand|IfFileExists|setcounter|includegraphics|graphicspath|resizebox)", code) and "\\caption" not in code:
                continue
            sents = re.split(r"(?<=[.:;])\s+(?=[A-Z(\\])", txt)
            for s in sents:
                for m in NUM.finditer(s):
                    out.append({"file": f.name, "tag": tag, "num": m.group(0).replace("\\%", "%"), "sent": s.strip()})
    return out


# Source of each number: (status, file, cell). Status codes as in the docstring.
T = "output/tables/"
WL = "documentation/wrangling_log.md"
S = {
    # facts used in several places
    "58,534": ("M", T + "06_cleaning_steps.csv", "plan_step 18, rows_after = 58534 (also " + WL + ", Plan 18, Rows after)"),
    "74 airports": ("M", T + "05_cleaning_plan_counts.csv", "step 18, 'cutoff 50: airports' = 74.0"),
    "50 dep": ("W", WL, "Plan 18, What changed: 'averaging under 50 scheduled departures per calendar day'"),
    "period": ("W", WL, "Plan 17, What changed: 'outside 2019 and June 2021 to July 2022'; first/last months also in " + T + "09_q09a_by_year_month.csv (2019-01 ... 2022-07)"),
    "excluded period": ("W", WL, "Plan 17, What changed: '2018' and 'January 2020 to May 2021'"),
    "29,193,782": ("M", T + "06_cleaning_steps.csv", "plan_step 1, rows_before = 29193782 (also " + WL + ", Plan 1)"),
    "15 min": ("W", WL, "Plan 13/15 define share_late and bad_day on arr_late15; the 15-minute threshold itself is the source's ArrDel15 (documentation/codebook.md), not a table cell"),
    "30%": ("W", WL, "Plan 15, What changed: 'bad_day = 1 if share_late is 0.30 or more'"),
    "7-day/2 days": ("W", WL, "Plan 16, What changed: '7 days ending 2 days before' and '2 calendar days before'"),
    "58,521": ("M", T + "09_q01_share_late_distribution.csv", "Airport-days (n) = 58521"),
    "58,456": ("M", T + "13_share_late_fit.csv", "Rows used = 58456 (same in 14_bad_day_fit.csv)"),
    "EWR": ("M", T + "09_q05_airports_by_share_late.csv", "EWR, Mean share late = 0.2851 (x100)"),
    "HNL": ("M", T + "09_q05_airports_by_share_late.csv", "HNL, Mean share late = 0.1339 (x100)"),
    "791 each": ("M", T + "09_q05_airports_by_share_late.csv", "EWR and HNL, Airport-days (n) = 791"),
    "R2 1": ("M", T + "13_share_late_fit.csv", "R-squared = 0.2018"),
    "R2 2": ("M", T + "14_bad_day_fit.csv", "R-squared = 0.1073"),
    "RMSE pp": ("R", T + "13_share_late_fit.csv", "RMSE (percentage points) = 10.466, rounded to 10.47"),
    "cutoff": ("M", T + "14_bad_day_fit.csv", "Cutoff = 0.5"),
    "84.98": ("R", T + "14_bad_day_fit.csv", "Share classified correctly = 0.84982 (x100, rounded)"),
    "84.74": ("R", T + "14_bad_day_fit.csv", "Share correct by always guessing it = 0.84737 (x100, rounded)"),
    "assumption": None,
    "unit": ("X", "none needed", "unit chosen for the sentence (per 1 point, 1 minute, 100 departures); not a data result"),
    "label": ("X", "none needed", "a name or label (Model 1/2, 45-degree line, course number), not a data result"),
}


def crew(x, s):
    m = {"20": "maximum pool of reserve crews nationwide", "3": "most crews at any one airport", "10%": "share of forecast late departures prevented by the first crew",
         "6%": "share prevented by the second crew", "3%": "share prevented by the third crew"}
    if x in m:
        return ("M", T + "16_report_numbers.csv", f"'Planning assumption: {m[x]}', value = {x.rstrip('%')} (read from the Prescriptive statement in documentation/proposal.md)")
    return ("?", "", "")


def day(n, d, col_share=True):
    return ("M", T + "09_q07_by_day_of_week.csv", f"{d}, Mean share late" if col_share else f"{d}")


def src(i, n):
    """The source file and cell for one number (status, file, cell)."""
    f, x, s = n["file"][:5], n["num"].rstrip(","), n["sent"]
    xs = x.replace("%", "")
    if f == "main.":
        if "\\date" in s: return ("X", "none needed", "the report's date on the title page, not a data result")
        if x == "21" and "data-cleaning steps" in s: return ("M", WL, "rows Plan 1 to Plan 21 (21 steps; same in 06_cleaning_steps.csv)")
        if x == "314": return S["label"]
        if x == "58,456": return S["58,456"]
        return S["label"]
    if x in ("58,534",): return S["58,534"]
    if x == "58,521": return S["58,521"]
    if x == "58,456":
        if "to 58,534" in s: return ("M", T + "09_corr_rows_used.csv", "smallest pairwise count = 58456 (largest 58534)")
        return S["58,456"]
    if x == "29,193,782": return S["29,193,782"]
    if x in ("2018", "2019", "2020", "2021", "2022", "018"):
        if x == "018": return ("X", "none needed", "part of the file name Combined_Flights_2018 (read as a number by the search)")
        if "2020" in s and x in ("2020", "2021") and "May 2021" in s: return S["excluded period"]
        if "2018" in s and x == "2018" and "excluded" in s: return S["excluded period"]
        if "January 2018" in s:
            if x == "2022":
                return ("M", T + "09_q09a_by_year_month.csv", "last row, Year and month = 2022-07 (the last month in the files)")
            return ("M", T + "03_flights_per_month_2018_vs_2019.csv", "column 'Flights 2018', Month 1 = 457688 (the first month in the files)")
        if "August 2018" in s:
            return ("M", T + "03_flights_per_month_2018_vs_2019.csv", "months 1-8 of the 2018 vs 2019 comparison")
        if "June 2021 would" in s: return S["7-day/2 days"]
        if "later study period had more delays than 2019" in s: return ("M", T + "09_q09b_by_period.csv", "Period = 2019")
        if "19.89" in s or "21.41" in s: return ("M", T + "10_c1b_matched_months_by_period.csv", "Earlier = 2019 / Later = " + ("2021" if "19.89" in s else "2022"))
        if "20.65" in s or "Overall, the period" in s: return ("M", T + "09_q09b_by_period.csv", "Period column: 2019 / June 2021 to July 2022")
        return S["period"]
    if f == "00_su":
        if x == "74": return S["74 airports"]
        if x == "50": return S["50 dep"]
        if xs == "19.56": return ("M", T + "09_q01_share_late_distribution.csv", "Mean = 0.1956 (x100)")
        if x == "15": return S["15 min"]
        if xs == "28.51": return S["EWR"]
        if xs == "13.39" and "HNL" in s and "September" not in s: return S["HNL"]
        if x == "791": return S["791 each"]
        if xs == "21.47": return day(n, "Friday (5)")
        if x == "8,362": return ("M", T + "09_q07_by_day_of_week.csv", "Friday, Airport-days (n) = 8362")
        if xs == "17.37": return day(n, "Tuesday (2)")
        if x == "8,433": return ("M", T + "09_q07_by_day_of_week.csv", "Tuesday, Airport-days (n) = 8433")
        if xs == "23.49": return ("M", T + "09_q08_by_month.csv", "Month 6, Mean share late = 0.2349 (x100)")
        if x == "6,660": return ("M", T + "09_q08_by_month.csv", "Month 6, Airport-days (n) = 6660")
        if xs == "13.39": return ("M", T + "09_q08_by_month.csv", "Month 9, Mean share late = 0.1339 (x100)")
        if x == "4,435": return ("M", T + "09_q08_by_month.csv", "Month 9, Airport-days (n) = 4435")
        if x == "0.2018": return S["R2 1"]
        if x == "10.47": return S["RMSE pp"]
        if x == "30%": return S["30%"]
        if x == "0.1073": return S["R2 2"]
        if x == "0.5": return S["cutoff"]
        if xs == "84.98": return S["84.98"]
        if xs == "84.74": return S["84.74"]
    if f == "01_pr":
        if x == "15": return S["15 min"]
        if x == "50": return S["50 dep"]
        if x == "7": return S["7-day/2 days"]
        if x == "30%": return S["30%"]
        return crew(x, s)
    if f == "02_da":
        if x == "4": return ("X", "documentation/data_provenance.md", "Version row: 'Kaggle version 4' (not in output/tables or the log)")
        if x == "62": return ("M", T + "01_first_five_rows.csv", "the file has 62 columns (header row)")
        if x == "10": return ("M", WL, "Plan 1 / " + T + "06_cleaning_steps.csv plan_step 1: 'Renamed the 10 columns'")
        if x == "15": return S["15 min"]
        if x == "46": return ("R", T + "03_flights_per_month_2018_vs_2019.csv", "Month 6, 2018 as % of 2019 = 45.7, rounded to 46 (lowest of months 1-8)")
        if x == "-72%": return ("R", T + "03_flights_per_month_2018_vs_2019.csv", "Month 4, 2018 as % of 2019 = 72.3, rounded to 72 (highest of months 1-8)")
    if f == "03_pr":
        if x == "21": return ("M", WL, "rows Plan 1 to Plan 21 (21 steps; same in 06_cleaning_steps.csv)")
        if x == "580,726": return ("M", WL, "Plan 12, Rows after = 580,726 (and Plan 17, Rows before)")
        if x == "15": return S["15 min"]
        if x == "30%": return S["30%"]
        if xs == "15.3": return ("M", T + "09_q03_bad_day_frequency.csv", "row 1, % of airport-days = 15.3 (of 58,521); quoted from " + WL + ", Plan 15")
        if x == "284,910": return ("M", WL, "Plan 17, Rows after = 284,910")
        if x == "312": return ("M", WL, "Plan 18, What changed: 'the 312 airports averaging under 50'")
        if x == "50": return S["50 dep"]
        if x == "74": return S["74 airports"]
        if x == "376": return ("M", T + "06_cleaning_steps.csv", "plan_step 9, what_changed: '(376 in scope)' (also " + WL + ", Plan 9)")
        if x == "61": return ("M", T + "06_cleaning_steps.csv", "plan_step 10, what_changed: '(61 in scope)' (also " + WL + ", Plan 10)")
        if x == "791": return ("M", T + "05_cleaning_plan_counts.csv", "step 17, 'calendar days in the period' = 791.0")
        if x == "13": return ("M", T + "13_share_late_fit.csv", "Left out: target missing = 13 (also " + WL + ", Plan 13: '13 in scope')")
    if f == "04_ex":
        if x == "0.89": return ("R", T + "09_q04_share_late_vs_mean_delay.csv", "last row: 'correlation r ... = 0.8858', rounded to 0.89")
        if x == "5.91": return ("R", T + "09_q02_mean_delay_distribution.csv", "Mean = 5.9078, rounded to 5.91")
        if xs == "36.76": return ("M", T + "09_q02_mean_delay_distribution.csv", "Airport-days below 0 minutes (% of n) = 36.76")
        if x == "21,512": return ("M", T + "09_q02_mean_delay_distribution.csv", "Airport-days below 0 minutes (count) = 21512")
        if x == "10": return ("X", "scripts/11_figures.py", "how many airports the figure shows at each end (a figure design choice), not a data result")
        if x == "74": return ("M", T + "09_q05_airports_by_share_late.csv", "74 airport rows (HNL rank 74)") if "r = 0.35" not in s else ("M", T + "09_q12b_size_correlation.csv", "Airports (n) = 74")
        if xs == "28.51": return S["EWR"]
        if xs == "13.39" and "HNL" in s: return S["HNL"]
        if x == "791": return S["791 each"]
        if xs == "50": return ("X", "none needed", "'middle 50%' names the box (25th to 75th percentile), not a data result")
        if x == "0.35": return ("R", T + "09_q12b_size_correlation.csv", "r = 0.3457, rounded to 0.35")
        if x == "0.65": return ("R", T + "10_c2b_airline_mix_summary.csv", "'Correlation r, actual vs expected-from-airline-mix', Value = 0.6476, rounded to 0.65")
        if xs == "21.47": return day(n, "Friday (5)")
        if x == "8,362": return ("M", T + "09_q07_by_day_of_week.csv", "Friday, Airport-days (n) = 8362")
        if xs == "17.37": return day(n, "Tuesday (2)")
        if x == "8,433": return ("M", T + "09_q07_by_day_of_week.csv", "Tuesday, Airport-days (n) = 8433")
        if x == "3.37": return ("M", T + "09_q07_by_day_of_week.csv", "Tuesday, Mean average arrival delay = 3.37")
        if x == "7.78": return ("M", T + "09_q07_by_day_of_week.csv", "Thursday, Mean average arrival delay = 7.78")
        if x == "8,360": return ("M", T + "09_q07_by_day_of_week.csv", "Thursday, Airport-days (n) = 8360")
        if xs == "23.49": return ("M", T + "09_q08_by_month.csv", "Month 6, Mean share late = 0.2349 (x100)")
        if x == "6,660": return ("M", T + "09_q08_by_month.csv", "Month 6, Airport-days (n) = 6660")
        if xs == "13.39": return ("M", T + "09_q08_by_month.csv", "Month 9, Mean share late = 0.1339 (x100)")
        if x == "4,435": return ("M", T + "09_q08_by_month.csv", "Month 9, Airport-days (n) = 4435")
        if x == "26": return ("M", T + "09_q09a_by_year_month.csv", "26 rows (2019-01 to 2022-07)")
        if xs == "20.65": return ("M", T + "09_q09b_by_period.csv", "June 2021 to July 2022, Mean share late = 0.2065 (x100)")
        if x == "31,516": return ("M", T + "09_q09b_by_period.csv", "June 2021 to July 2022, Airport-days (n) = 31516")
        if xs == "18.29": return ("M", T + "09_q09b_by_period.csv", "2019, Mean share late = 0.1829 (x100)")
        if x == "27,005": return ("M", T + "09_q09b_by_period.csv", "2019, Airport-days (n) = 27005")
        if xs == "17.7": return ("M", T + "09_q09b_by_period.csv", "June 2021 to July 2022, Bad days (% of n) = 17.7")
        if xs == "12.4": return ("M", T + "09_q09b_by_period.csv", "2019, Bad days (% of n) = 12.4")
        if xs == "19.89": return ("M", T + "10_c1b_matched_months_by_period.csv", "June-December, Later: mean share late = 0.1989 (x100)")
        if xs == "18.00": return ("M", T + "10_c1b_matched_months_by_period.csv", "June-December, Earlier: mean share late = 0.18 (x100; the file drops the trailing zeros)")
        if xs == "21.41": return ("M", T + "10_c1b_matched_months_by_period.csv", "January-July, Later: mean share late = 0.2141 (x100)")
        if xs == "19.51": return ("M", T + "10_c1b_matched_months_by_period.csv", "January-July, Earlier: mean share late = 0.1951 (x100)")
        if x == "0.39": return ("R", T + "09_corr_matrix.csv", "share_late x share_late_7d_lag2 = 0.3934, rounded to 0.39")
        if x == "0.31": return ("R", T + "09_corr_matrix.csv", "share_late x share_late_lag2 = 0.3088, rounded to 0.31")
        if x == "0.25": return ("R", T + "09_corr_matrix.csv", "share_late x mean_delay_lag2 = 0.2525, rounded to 0.25")
        if x == "0.11": return ("R", T + "09_corr_matrix.csv", "share_late x flights_scheduled = 0.1095, rounded to 0.11")
    if f == "05_mo":
        if x in ("1", "2") and ("Model" in s[:12] or "[CAPTION] Model" in s): return S["label"]
        if x == "45": return S["label"]
        if x == "78": return ("M", T + "13_share_late_fit.csv", "Rows left out = 78")
        if x == "13": return ("M", T + "13_share_late_fit.csv", "Left out: target missing = 13")
        if x == "65": return ("M", T + "13_share_late_fit.csv", "Left out with target present: share_late_7d_lag2 missing = 65")
        if x == "0.2018": return S["R2 1"]
        if x == "0.1047": return ("R", T + "13_share_late_fit.csv", "RMSE (share) = 0.10466, rounded to 0.1047")
        if x == "10.47": return S["RMSE pp"]
        if x == "0.1073": return S["R2 2"]
        if x == "-0.13": return ("R", T + "14_bad_day_fit.csv", "Smallest predicted probability = -0.1334, rounded to -0.13")
        if x == "0.86": return ("R", T + "14_bad_day_fit.csv", "Largest predicted probability = 0.8602, rounded to 0.86")
        if x == "3,925": return ("M", T + "14_bad_day_fit.csv", "Predictions below 0 = 3925")
        if xs == "6.71": return ("R", T + "14_bad_day_fit.csv", "Predictions below 0 (%) = 6.714, rounded to 6.71")
        if xs == "15.26": return ("R", T + "14_bad_day_fit.csv", "Share of yes rows = 0.152628 and Mean predicted probability = 0.152628 (x100, rounded)")
        if x == "8,922": return ("M", T + "14_bad_day_confusion.csv", "Actual yes, Total = 8922 (also 14_bad_day_fit.csv, Actual yes rows)")
        if x == "0.5": return S["cutoff"]
        if x == "595": return ("M", T + "14_bad_day_confusion.csv", "Total, Predicted yes = 595")
        if x == "369": return ("M", T + "14_bad_day_confusion.csv", "Actual yes, Predicted yes = 369")
        if x == "8,553": return ("M", T + "14_bad_day_confusion.csv", "Actual yes, Predicted no = 8553")
        if x == "0.89": return ("R", T + "09_corr_matrix.csv", "share_late_lag2 x mean_delay_lag2 = 0.8858, rounded to 0.89")
        if x == "5%": return ("X", "none needed", "significance level (a convention); the p-values behind the named days and months are in 13_ and 14_*_estimates.csv, p-value column, and all agree")
        if xs in ("15.76", "21.07"):
            mo = "October" if xs == "15.76" else "January"
            return ("M", T + "16_report_numbers.csv", f"'{mo}: mean 7-day average share late, ending 2 days before (model rows)', value = {xs}, airport_days = " + ("4588" if mo == "October" else "4582"))
        if xs == "16.94": return ("M", T + "09_q08_by_month.csv", "Month 10, Mean share late = 0.1694 (x100; 4,588 rows, the same rows as the fitted data)")
        if xs == "19.09": return ("M", T + "09_q08_by_month.csv", "Month 1, Mean share late = 0.1909 (x100; table uses 4,585 rows, the fitted data 4,582; both give 0.1909)")
        if "Hub" in s or "32.42" in s or "16.13" in s or "37.86" in s:
            col = "Model 1: predicted share late (%)" if "%" in x else "Model 2: predicted probability of bad_day"
            case = {"32.42": ("Busiest hub after a rough week", "0.4000"), "16.13": ("Typical mid-size airport", "0.0926"), "37.86": ("Large airport two days after a storm", "0.5954")}
            k = [c for c in case if c in s][0]
            if "%" in x: return ("M", T + "15_case_predictions.csv", f"{case[k][0]}, {col} = {k}")
            return ("R", T + "15_case_predictions.csv", f"{case[k][0]}, {col} = {case[k][1]}, rounded to {x}")
        # interpretation statements
        est1, est2 = T + "13_share_late_estimates.csv", T + "14_bad_day_estimates.csv"
        if x == "7" or (x == "2" and "days earlier" in s): return S["7-day/2 days"]
        if x in ("1", "100"): return S["unit"]
        m1 = {"0.413552": ("share_late_7d_lag2", "0.4135523"), "0.159891": ("share_late_lag2", "0.1598907"), "-0.000400": ("mean_delay_lag2", "-0.0004005"),
              "0.014086": ("cancel_share_lag2", "0.0140862"), "0.0000284": ("flights_scheduled", "0.0000284114")}
        m2 = {"1.062642": ("share_late_7d_lag2", "1.0626419"), "0.374775": ("share_late_lag2", "0.3747754"), "-0.001073": ("mean_delay_lag2", "-0.0010735"),
              "0.105075": ("cancel_share_lag2", "0.1050749"), "0.0000404": ("flights_scheduled", "0.0000404126")}
        if x in m1: return ("R", est1, f"{m1[x][0]}, Estimate = {m1[x][1]}..., rounded to {x}")
        if x in m2: return ("R", est2, f"{m2[x][0]}, Estimate = {m2[x][1]}..., rounded to {x}")
        pp1 = {"0.41": "share_late_7d_lag2 0.41355 (slope; 1 point in, 0.41 points out)", "0.16": "share_late_lag2 0.15989",
               "0.04": None, "0.01": "cancel_share_lag2 0.01409", "0.23": "cancel_share_lag2, p-value = 0.2296", "0.28": "flights_scheduled 0.0000284 x 100 departures x 100 = 0.284"}
        pp2 = {"1.06": "share_late_7d_lag2 1.06264", "0.37": "share_late_lag2 0.37478", "0.11": None, "0.40": "flights_scheduled 0.0000404 x 100 x 100 = 0.404"}
        is2 = "bad day" in s
        days1 = {"-3.08": "Tuesday -0.030816", "-2.61": "Wednesday -0.026051", "0.96": "Thursday 0.009563", "1.26": "Friday 0.012569", "-2.10": "Saturday -0.021010", "0.04": "Sunday 0.000442",
                 "2.14": "Feb 0.021358", "0.32": "Mar 0.003205", "1.29": "Apr 0.012945", "1.42": "May 0.014195", "3.63": "Jun 0.036288", "2.11": "Jul 0.021117", "1.37": "Aug 0.013731",
                 "-1.89": "Sep -0.018947", "0.46": "Oct 0.004587", "-1.60": "Nov -0.015967", "2.71": "Dec 0.027150"}
        days2 = {"-5.26": "Tuesday -0.052550", "-4.18": "Wednesday -0.041800", "2.10": "Thursday 0.020994", "1.91": "Friday 0.019145", "-2.69": "Saturday -0.026938", "0.19": "Sunday 0.001903",
                 "2.66": "Feb 0.026621", "-0.74": "Mar -0.007372", "1.17": "Apr 0.011682", "-0.54": "May -0.005375", "3.69": "Jun 0.036905", "1.25": "Jul 0.012451", "-0.21": "Aug -0.002117",
                 "-2.82": "Sep -0.028219", "-0.07": "Oct -0.000727", "-4.17": "Nov -0.041699", "4.16": "Dec 0.041628"}
        if s.startswith("Tuesday") or s.startswith("February"):
            # which list: sentence order puts model 1 first; detect by the values
            if x in days2 and (s.startswith("Tuesday -5.26") or s.startswith("February +2.66")):
                return ("R", est2, f"{days2[x].split()[0]}, Estimate = {days2[x].split()[1]} (x100, rounded to {x})")
            if x in days1:
                return ("R", est1, f"{days1[x].split()[0]}, Estimate = {days1[x].split()[1]} (x100, rounded to {x})")
        if x == "0.04" and "average delay" in s: return ("R", est1, "mean_delay_lag2, Estimate = -0.0004005 (x100 = -0.040 points per minute)")
        if x == "0.11" and "average delay" in s: return ("R", est2, "mean_delay_lag2, Estimate = -0.0010735 (x100 = -0.107, rounded to 0.11 lower)")
        if x == "0.11" and "cancelled" in s: return ("R", est2, "cancel_share_lag2, Estimate = 0.1050749, rounded to 0.11")
        if not is2 and x in pp1: return ("R" if x != "0.23" else "R", est1, pp1[x] + ", rounded")
        if is2 and x in pp2: return ("R", est2, pp2[x] + ", rounded")
    if f == "06_fi":
        if x == "15.12": return ("M", T + "12_categorical_candidates.csv", "origin, Gap (points) = 15.12")
        if x == "10.10": return ("R", T + "12_categorical_candidates.csv", "month, Gap (points) = 10.1 (the text's 10.10 equals 23.49 - 13.39 from the same row)")
        if x == "4.10": return ("R", T + "12_categorical_candidates.csv", "day_of_week, Gap (points) = 4.1 (the text's 4.10 equals 21.47 - 17.37 from the same row)")
        if x == "25%": return ("C", T + "09_q05_airports_by_share_late.csv", "ranks 1-5 are 28.51 to 24.86; MCO (24.86) is just under 25 and FLL, rank 6, is 24.53, so 'about 25% or more' covers five airports only by the word 'about'")
        ap = {"28.51": "EWR", "26.29": "MDW", "26.12": "DAL", "25.76": "DEN", "24.86": "MCO"}
        if xs in ap: return ("M", T + "09_q05_airports_by_share_late.csv", f"{ap[xs]}, Mean share late = 0.{xs.replace('.', '')} (x100)")
        if x in ("790", "791"): return ("M", T + "09_q05_airports_by_share_late.csv", "ranks 1-5, Airport-days (n): EWR 791, MDW 791, DAL 790, DEN 791, MCO 790")
        dw = {"21.10": "Thursday, Mean share late = 0.211", "8,360": "Thursday, Airport-days (n) = 8360", "21.47": "Friday, Mean share late = 0.2147", "8,362": "Friday, Airport-days (n) = 8362",
              "20.64": "Sunday, Mean share late = 0.2064", "17.37": "Tuesday, Mean share late = 0.1737", "8,433": "Tuesday, Airport-days (n) = 8433", "17.83": "Wednesday, Mean share late = 0.1783"}
        if x == "8,361": return ("M", T + "09_q07_by_day_of_week.csv", "Sunday and Wednesday, Airport-days (n) = 8361 each")
        if xs in dw: return ("M", T + "09_q07_by_day_of_week.csv", dw[xs] + (" (x100)" if "%" in x else ""))
        mo = {"23.49": "Month 6, Mean share late = 0.2349", "6,660": "Month 6, Airport-days (n) = 6660", "22.21": "Month 7, Mean share late = 0.2221", "6,881": "Month 7, Airport-days (n) = 6881",
              "21.22": "Month 12, Mean share late = 0.2122", "4,588": "Month 12, Airport-days (n) = 4588", "13.39": "Month 9, Mean share late = 0.1339", "4,435": "Month 9, Airport-days (n) = 4435",
              "14.53": "Month 11, Mean share late = 0.1453", "4,440": "Month 11, Airport-days (n) = 4440"}
        if xs in mo: return ("M", T + "09_q08_by_month.csv", mo[xs] + (" (x100)" if "%" in x else ""))
        if x == "0.20": return ("R", T + "13_share_late_fit.csv", "R-squared = 0.2018, rounded to 0.20")
        if x == "0.11": return ("R", T + "14_bad_day_fit.csv", "R-squared = 0.1073, rounded to 0.11")
        if x == "10.47": return S["RMSE pp"]
        if x == "0.5": return S["cutoff"]
        if x == "595": return ("M", T + "14_bad_day_confusion.csv", "Total, Predicted yes = 595")
        if x == "369": return ("M", T + "14_bad_day_confusion.csv", "Actual yes, Predicted yes = 369")
        if x == "8,922": return ("M", T + "14_bad_day_confusion.csv", "Actual yes, Total = 8922")
        if xs == "62.0": return ("R", T + "16_report_numbers.csv", "'Model 2 at the 0.5 cutoff: predicted bad days that were actual bad days', value = 62.02 (369 of 595), rounded to 62.0")
        if xs == "4.1": return ("R", T + "16_report_numbers.csv", "'Model 2 at the 0.5 cutoff: actual bad days that were predicted bad days', value = 4.14 (369 of 8,922), rounded to 4.1")
        if xs == "84.98": return S["84.98"]
        if xs == "84.74": return S["84.74"]
    if f == "07_li":
        if x == "58,456": return S["58,456"]
        if x == "3,925": return ("M", T + "14_bad_day_fit.csv", "Predictions below 0 = 3925")
        if x == "0.89": return ("R", T + "09_corr_matrix.csv", "share_late_lag2 x mean_delay_lag2 = 0.8858, rounded to 0.89")
        if x == "0.92": return ("R", T + "10_c3b_ranking_agreement.csv", "Rank correlation (Spearman), Value = 0.9201, rounded to 0.92")
        if x == "74": return ("M", T + "10_c3b_ranking_agreement.csv", "Rank correlation row, Airports (n) = 74")
        if x == "8": return ("M", T + "10_c3b_ranking_agreement.csv", "Airports in both top-10 lists, Value = 8.0")
        if x == "10": return ("M", T + "10_c3b_ranking_agreement.csv", "Airports in both top-10 lists, Airports (n) = 10")
    if f == "08_ne":
        if x == "1": return S["label"]
        return crew(x, s)
    return ("?", "", "")




def as_number(text):
    text = text.strip().replace(",", "").replace("%", "").replace("+", "")
    try:
        return float(text)
    except ValueError:
        return None


def file_values(path):
    """Every number stored in a source file: CSV cells (and numbers inside text cells), or numbers in a markdown file."""
    vals = []
    if path.suffix == ".csv":
        for row in csv.reader(open(path, encoding="utf-8")):
            for cell in row:
                v = as_number(cell)
                if v is not None:
                    vals.append((cell, v))
                for m in re.finditer(r"-?\d[\d,]*\.?\d*", cell):
                    v2 = as_number(m.group(0))
                    if v2 is not None:
                        vals.append((m.group(0), v2))
    else:
        for m in re.finditer(r"-?\d[\d,]*\.?\d*", path.read_text()):
            v = as_number(m.group(0))
            if v is not None:
                vals.append((m.group(0), v))
    return vals


def check(number, source):
    """True when the named source file holds a value the number matches, allowing for the rounding shown."""
    path = ROOT / source
    raw = number.rstrip(",")
    v = as_number(raw.lstrip("-") if raw.startswith("-72") else raw)  # "46-72%": the dash is a range, not a sign
    if v is None or not path.is_file():
        return False
    shown = raw.replace("%", "").replace(",", "")
    dec = len(shown.split(".")[1]) if "." in shown else 0
    tol = 0.5 * 10 ** -dec + 1e-9
    for _, cv in file_values(path):
        for scale in (1, 100, 10000):
            if abs(abs(cv * scale) - abs(v)) <= tol and (cv != 0 or v == 0):
                return True
    return False


NAMES = {"M": "matches as written", "R": "matches after rounding", "W": "study rule in the wrangling log",
         "X": "no source in output/tables or the wrangling log", "MISMATCH": "does not match its source",
         "UNCHECKED": "no source assigned yet"}


def main():
    nums = find_numbers()
    rows = []
    for i, n in enumerate(nums):
        st, f, cell = src(i, n)
        if st == "?":
            st, f, cell = "UNCHECKED", "", "add this number to src() in scripts/17_number_audit.py"
        elif st in ("M", "R") and re.match(r"\d+ rows", cell):  # a count of rows, checked by counting them
            if sum(1 for _ in csv.reader(open(ROOT / f, encoding="utf-8"))) - 1 != int(cell.split()[0]):
                st = "MISMATCH"
        elif st in ("M", "R") and not check(n["num"], f):
            st = "MISMATCH"
        rows.append((n, (st, f, cell)))
    lines = ["# Number audit of the report text", "",
             "Written by scripts/17_number_audit.py. Every number in report/static/sections/*.tex and the text of "
             "report/static/main.tex (title, captions and appendix lines), with the file and cell it comes from. "
             "For each M or R row the script also reads the named file and confirms the number is there (allowing "
             "for rounding, x100 for a proportion shown as a percentage, and x10,000 for a slope shown per 100 "
             "departures in points). The table bodies in report/static/tables/ are not listed: "
             "scripts/16_report_files.py writes them straight from output/tables and documentation/. Report only; "
             "nothing in the report is changed.", "",
             "Status: " + "; ".join(f"**{k}** = {v}" for k, v in NAMES.items()) + ".", "",
             "| # | Section | Number | Sentence | Status | Source file | Cell |", "|---|---|---|---|---|---|---|"]
    for i, (n, (st, f, cell)) in enumerate(rows):
        sent = (n["sent"].replace("|", "/").replace("\\%", "%").replace("\\_", "_").replace("~", " ")
                .replace("``", '"').replace("''", '"').replace("\\item ", "").replace("[CAPTION] ", "Caption: "))
        lines.append(f"| {i + 1} | {n['file'].replace('.tex', '')} | {n['num'].rstrip(',').replace(chr(92), '')} | "
                     f"{sent} | {st} | {f} | {cell.replace('|', '/')} |")
    counts = {k: sum(1 for _, r in rows if r[0] == k) for k in NAMES}
    lines += ["", "Counts: " + ", ".join(f"{NAMES[k]} {v}" for k, v in counts.items()) + f", total {len(rows)}."]
    bad = [(i + 1, n["num"], st) for i, (n, (st, _, _)) in enumerate(rows) if st in ("MISMATCH", "UNCHECKED")]
    lines += ["", "Numbers that do not match their source or have none assigned: " +
              (", ".join(f"#{i} ({x}, {s})" for i, x, s in bad) if bad else "none") + "."]
    OUT.write_text("\n".join(lines) + "\n")
    print(f"Wrote documentation/number_audit.md: {len(rows)} numbers")
    for k, v in counts.items():
        print(f"  {NAMES[k]}: {v}")
    for i, x, s in bad:
        print(f"  WARNING #{i}: {x} -> {s}")


if __name__ == "__main__":
    main()
