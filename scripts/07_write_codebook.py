"""Step 07: write documentation/codebook.md from the processed file and the publisher's data dictionary.

Reads data/processed/airport_days.parquet (from step 06) and data/raw/readme.html; changes no data.
One codebook row per column of the processed file. Types, observed ranges and missing shares are computed
from the processed file. Definitions are quoted from readme.html with the field and line they come from;
where the dictionary does not define the variable itself, the definition says UNDOCUMENTED and the label is
left blank for the analyst. The stated ranges below come from the dictionary where it gives one, otherwise
from the cleaning plan (documentation/cleaning_plan.md); each is checked against the data.

Run from the project folder:  python3 scripts/07_write_codebook.py
"""
import html
import re
from datetime import date
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
IN = ROOT / "data" / "processed" / "airport_days.parquet"
DICT = ROOT / "data" / "raw" / "readme.html"
OUT = ROOT / "documentation" / "codebook.md"
PERIOD = "2019-01-01 to 2019-12-31 and 2021-06-01 to 2022-07-31"


def dictionary():
    """Field -> (definition, line number in readme.html)."""
    out = {}
    for i, line in enumerate(DICT.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
        cells = re.findall(r"<TD[^>]*>(.*?)</TD>", line, flags=re.I)
        if len(cells) == 2:
            out[html.unescape(cells[0]).strip()] = (" ".join(html.unescape(re.sub(r"<[^>]+>", "", cells[1])).split()), i)
    return out


def main():
    d = pd.read_parquet(IN)
    types = {f.name: str(f.type) for f in pq.ParquetFile(IN).schema_arrow}
    dic = dictionary()
    n = len(d)
    in_period = lambda s: s.between(date(2019, 1, 1), date(2019, 12, 31)) | s.between(date(2021, 6, 1), date(2022, 7, 31))
    fs = d.flights_scheduled
    prop = lambda c: d[c].dropna().between(0, 1)

    # name: (label, units, stated range, raw columns, transformation, dictionary fields, notes, in-range test)
    spec = {
        "origin": ("from dictionary", "", "the 74 large airports (plan step 18)", "Origin",
                   "Renamed from Origin; text to category (plan steps 1-2); airports averaging under 50 scheduled departures per calendar day over the period removed (step 18)",
                   ["Origin"], "", lambda: pd.Series([d.origin.nunique() == 74])),
        "flight_date": ("from dictionary", "day", PERIOD, "FlightDate",
                        "Renamed from FlightDate; timestamp to date (step 2); dates outside the period removed (step 17)",
                        ["FlightDate"], "Stored as a date, not yyyymmdd text", lambda: in_period(d.flight_date)),
        "year": ("from dictionary", "", "2019, 2021, 2022", "FlightDate", "Year of flight_date (step 19)", ["Year"],
                 "Derived from FlightDate, not read from the source's Year column; the audit found the two agree on every row",
                 lambda: d.year.isin([2019, 2021, 2022]) & (d.year == pd.to_datetime(d.flight_date).dt.year)),
        "month": ("from dictionary", "", "1-12", "FlightDate", "Month of flight_date (step 19)", ["Month"],
                  "Derived from FlightDate; the audit found it agrees with the source's Month on every row",
                  lambda: d.month.between(1, 12) & (d.month == pd.to_datetime(d.flight_date).dt.month)),
        "year_month": ("", "", "2019-01 to 2019-12 and 2021-06 to 2022-07", "FlightDate", "flight_date written as yyyy-mm (step 20)",
                       [], "", lambda: d.year_month == pd.to_datetime(d.flight_date).dt.strftime("%Y-%m")),
        "day_of_week": ("from dictionary", "", "1-7 (1 = Monday ... 7 = Sunday)", "FlightDate", "Day of week of flight_date, Monday = 1 (step 19)",
                        ["DayOfWeek"], "readme.html gives no coding for DayOfWeek. The coding used is from BTS Technical Directive 27, field F: \"Day of Week of this Flight Operation (Monday = 1...Sunday = 7)\" (documentation/data_provenance.md, B3); the audit found the source's DayOfWeek follows it on every row",
                        lambda: d.day_of_week.between(1, 7) & (d.day_of_week == pd.to_datetime(d.flight_date).dt.dayofweek + 1)),
        "flights_scheduled": ("", "flights", "1 or more", "all rows", "Number of flight rows per origin and flight_date, cancelled and diverted included (steps 12, 21)",
                              [], "Counts come from reports filed after the day; used as a stand-in for the schedule known the day before (plan step 21)",
                              lambda: fs >= 1),
        "n_cancelled": ("", "flights", "0 to flights_scheduled", "Cancelled", "Number of cancelled flights per airport-day (step 12)",
                        ["Cancelled"], "", lambda: d.n_cancelled.between(0, fs)),
        "n_diverted": ("", "flights", "0 to flights_scheduled", "Diverted", "Number of diverted flights per airport-day (step 12)",
                       ["Diverted"], "", lambda: d.n_diverted.between(0, fs)),
        "n_with_result": ("", "flights", "0 to flights_scheduled - n_cancelled - n_diverted", "ArrDel15",
                          "Number of flights with ArrDel15 not blank, per airport-day (step 12)", ["ArrDel15"],
                          "Denominator of share_late and mean_delay", lambda: d.n_with_result.between(0, fs - d.n_cancelled - d.n_diverted)),
        "n_late": ("", "flights", "0 to n_with_result", "ArrDel15", "Sum of ArrDel15 per airport-day (step 12)", ["ArrDel15"], "",
                   lambda: d.n_late.between(0, d.n_with_result)),
        "share_late": ("", "proportion (0-1); x 100 for percent", "0-1", "ArrDel15", "n_late / n_with_result; blank where n_with_result is 0 (step 13)",
                       ["ArrDel15"], "Outcome", lambda: prop("share_late")),
        "mean_delay": ("", "minutes", "any value; negative = early (dictionary)", "ArrDelay",
                       "Mean of ArrDelay over flights with a result, early arrivals negative; blank where n_with_result is 0 (step 14)",
                       ["ArrDelay"], "Outcome. Includes the 376 in-scope arrivals more than 1 day late (plan step 9, kept)", None),
        "bad_day": ("", "", "0 or 1 (1 = share_late 0.30 or more)", "ArrDel15", "1 if share_late is 0.30 or more, 0 otherwise; blank where share_late is blank (step 15)",
                    ["ArrDel15"], "Outcome (yes/no). Cutoff and the analyst's reason in documentation/wrangling_log.md, plan step 15",
                    lambda: d.bad_day.dropna().isin([0, 1]) & (d.bad_day.dropna() == (d.share_late.dropna() >= 0.30 - 1e-12).astype(int))),
        "cancel_share": ("", "proportion (0-1)", "0-1", "Cancelled", "n_cancelled / flights_scheduled (step 15)", ["Cancelled"],
                         "Built for cancel_share_lag2", lambda: prop("cancel_share")),
        "share_late_7d_lag2": ("", "proportion (0-1)", "0-1", "ArrDel15",
                               "Mean of share_late over the 7 calendar days from 8 to 2 days before flight_date; blank unless all 7 days have a value (step 16)",
                               ["ArrDel15"], "Predictor. Uses days before the period where needed (for example December 2018 and May 2021)", lambda: prop("share_late_7d_lag2")),
        "share_late_lag2": ("", "proportion (0-1)", "0-1", "ArrDel15", "share_late of the same airport 2 calendar days before (step 16)",
                            ["ArrDel15"], "Predictor", lambda: prop("share_late_lag2")),
        "mean_delay_lag2": ("", "minutes", "any value; negative = early (dictionary)", "ArrDelay",
                            "mean_delay of the same airport 2 calendar days before (step 16)", ["ArrDelay"], "Predictor", None),
        "cancel_share_lag2": ("", "proportion (0-1)", "0-1", "Cancelled", "cancel_share of the same airport 2 calendar days before (step 16)",
                              ["Cancelled"], "Predictor", lambda: prop("cancel_share_lag2")),
    }
    assert list(spec) == list(d.columns), "codebook names do not match the processed file's columns"

    def observed(c):
        s = d[c].dropna()
        if c == "origin":
            return f"{s.nunique()} codes, {s.astype(str).min()} to {s.astype(str).max()}"
        if c == "year_month":
            return f"{s.nunique()} values, {s.min()} to {s.max()}"
        if c in ("year",):
            return ", ".join(str(v) for v in sorted(s.unique()))
        if s.dtype.kind in "fF" or str(s.dtype) == "Float64":
            return f"{s.min():,.4f} to {s.max():,.4f}" if "share" in c else f"{s.min():,.2f} to {s.max():,.2f}"
        return f"{s.min():,} to {s.max():,}" if not isinstance(s.iloc[0], date) else f"{s.min()} to {s.max()}"

    rows, outside = [], []
    for c, (label, units, stated, raw, how, fields, notes, test) in spec.items():
        quotes = [f"`{f}`: \"{dic[f][0]}\" (readme.html, RECORD LAYOUT, line {dic[f][1]})" for f in fields if f in dic]
        if label == "from dictionary":
            label, definition = dic[fields[0]][0], quotes[0]
        else:
            definition = "UNDOCUMENTED (the dictionary does not define this variable). Raw column used: " + ("; ".join(quotes) if quotes else "none")
        miss = int(d[c].isna().sum())
        bad = 0 if test is None else int((~test()).sum())
        if bad:
            outside.append((c, bad))
        rows.append(f"| {c} | {label} | {types[c]} | {units} | {stated} | {observed(c)} | {100 * miss / n:.3f}% ({miss:,} of {n:,}) | "
                    f"{raw} | {how} | {definition} | {notes} |")

    out = ["# Codebook", "",
           f"Written by scripts/07_write_codebook.py from data/processed/airport_days.parquet ({n:,} rows, {d.shape[1]} columns; "
           "one row is one large airport on one day) and data/raw/readme.html. Types, observed ranges and missing shares are "
           "computed from the processed file. A blank label is left for the analyst where the dictionary does not define the variable.", "",
           "| Name | Label | Type | Units | Allowed values or range | Observed range | Missing | From (raw columns) | Transformation | Definition (source) | Notes |",
           "|---|---|---|---|---|---|---|---|---|---|---|", *rows, "",
           "## Checks", "",
           f"- Codebook rows: {len(rows)}; columns in the processed file: {d.shape[1]}.",
           "- Variables with observed values outside the stated range: " +
           ("; ".join(f"{c} ({k:,} values)" for c, k in outside) if outside else "none") +
           ". mean_delay and mean_delay_lag2 have no stated range, so they are not tested."]
    OUT.write_text("\n".join(out) + "\n")
    print(f"codebook rows {len(rows)}, processed columns {d.shape[1]}")
    print("outside stated range:", outside or "none")
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
