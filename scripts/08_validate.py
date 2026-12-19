"""Step 08: validate the processed data (checks only; changes and writes nothing).

Reads data/processed/airport_days.parquet, documentation/codebook.md, documentation/wrangling_log.md and the
row counts stored in the raw files' metadata. Runs every test, prints PASS or FAIL beside each, and stops
with a non-zero exit and a clear message if any test fails.

Ranges and allowed values are read from the codebook's "Allowed values or range" column. Each codebook
text is matched to one test below; if the codebook text is not one the script knows, that variable FAILS
(so a changed codebook cannot pass silently). Missing values are not range-tested; the codebook's Missing
column says where they are allowed.

Run from the project folder:  python3 scripts/08_validate.py
"""
import re
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
CODEBOOK = ROOT / "documentation" / "codebook.md"
LOG = ROOT / "documentation" / "wrangling_log.md"
RAW = [ROOT / "data" / "raw" / f"Combined_Flights_{y}.parquet" for y in range(2018, 2023)]
ID = ["origin", "flight_date"]
EXPECTED_ROWS = 58_534
results = []


def test(name, ok, detail=""):
    results.append((name, bool(ok), detail))


def codebook():
    rows = {}
    for line in CODEBOOK.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 11 and re.fullmatch(r"[a-z0-9_]+", cells[0]):
            rows[cells[0]] = cells[4]  # Allowed values or range
    return rows


def main():
    d = pd.read_parquet(DATA)
    cb = codebook()
    in_period = lambda s: s.between(date(2019, 1, 1), date(2019, 12, 31)) | s.between(date(2021, 6, 1), date(2022, 7, 31))
    fs = d.flights_scheduled
    period_months = pd.period_range("2019-01", "2019-12", freq="M").astype(str).tolist() + \
        pd.period_range("2021-06", "2022-07", freq="M").astype(str).tolist()
    days_in_period = 365 + 426

    # 1. identifier and row count
    dups = int(d.duplicated(ID).sum())
    test("Identifier (origin + flight_date) is unique", dups == 0, f"{dups:,} duplicated")
    test(f"Row count equals {EXPECTED_ROWS:,}", len(d) == EXPECTED_ROWS, f"{len(d):,} rows")
    test("Every column has a codebook row and vice versa", set(cb) == set(d.columns),
         f"only in data: {sorted(set(d.columns) - set(cb))}; only in codebook: {sorted(set(cb) - set(d.columns))}")

    # 2-3. codebook range text -> test on non-missing values (numeric) or allowed values (categorical)
    prop = lambda c: d[c].dropna().between(0, 1)
    known = {
        ("origin", "the 74 large airports (plan step 18)"): ("categorical", lambda: pd.Series(
            [d.origin.nunique() == 74 and bool((d.groupby("origin", observed=True).flights_scheduled.sum() / days_in_period >= 50).all())])),
        ("flight_date", "2019-01-01 to 2019-12-31 and 2021-06-01 to 2022-07-31"): ("date", lambda: in_period(d.flight_date)),
        ("year", "2019, 2021, 2022"): ("categorical", lambda: d.year.isin([2019, 2021, 2022])),
        ("month", "1-12"): ("categorical", lambda: d.month.isin(range(1, 13))),
        ("year_month", "2019-01 to 2019-12 and 2021-06 to 2022-07"): ("categorical", lambda: d.year_month.isin(period_months)),
        ("day_of_week", "1-7 (1 = Monday ... 7 = Sunday)"): ("categorical", lambda: d.day_of_week.isin(range(1, 8))),
        ("bad_day", "0 or 1 (1 = share_late 0.30 or more)"): ("categorical", lambda: d.bad_day.dropna().isin([0, 1])),
        ("flights_scheduled", "1 or more"): ("numeric", lambda: fs >= 1),
        ("flights_cancelled", "0 to flights_scheduled"): ("numeric", lambda: d.flights_cancelled.between(0, fs)),
        ("flights_diverted", "0 to flights_scheduled"): ("numeric", lambda: d.flights_diverted.between(0, fs)),
        ("flights_with_result", "0 to flights_scheduled - flights_cancelled - flights_diverted"):
            ("numeric", lambda: d.flights_with_result.between(0, fs - d.flights_cancelled - d.flights_diverted)),
        ("n_late", "0 to flights_with_result"): ("numeric", lambda: d.n_late.between(0, d.flights_with_result)),
        ("share_late", "0-1"): ("numeric", lambda: prop("share_late")),
        ("cancel_share", "0-1"): ("numeric", lambda: prop("cancel_share")),
        ("share_late_7d_lag2", "0-1"): ("numeric", lambda: prop("share_late_7d_lag2")),
        ("share_late_lag2", "0-1"): ("numeric", lambda: prop("share_late_lag2")),
        ("cancel_share_lag2", "0-1"): ("numeric", lambda: prop("cancel_share_lag2")),
        ("mean_delay", "any value; negative = early (dictionary)"): ("numeric", lambda: pd.Series(np.isfinite(d.mean_delay.dropna().astype(float)))),
        ("mean_delay_lag2", "any value; negative = early (dictionary)"): ("numeric", lambda: pd.Series(np.isfinite(d.mean_delay_lag2.dropna().astype(float)))),
    }
    for c in d.columns:
        text = cb.get(c, "(no codebook row)")
        entry = known.get((c, text))
        if entry is None:
            test(f"{c}: inside codebook range \"{text}\"", False, "codebook text not recognised by the script")
            continue
        kind, fn = entry
        ok = fn()
        bad = int((~ok.astype(bool)).sum())
        word = "takes only codebook values" if kind == "categorical" else "inside codebook range"
        test(f"{c} ({kind}): {word} \"{text}\"", bad == 0, f"{bad:,} values outside" if bad else "")

    # 4. row accounting from the wrangling log (script 06 block)
    block = LOG.read_text().split("<!-- BEGIN script 06 -->")[1].split("<!-- END script 06 -->")[0]
    steps = []
    for line in block.splitlines():
        m = re.match(r"\| Plan (\d+) \|(.*)\| ([\d,]+) (\S+) \| ([\d,]+) (\S+) \| scripts/", line)
        if m:
            steps.append({"step": int(m[1]), "text": m[2], "before": int(m[3].replace(",", "")), "unit_before": m[4],
                          "after": int(m[5].replace(",", "")), "unit_after": m[6]})
    test("Wrangling log has one row for each of plan steps 1-21", [s["step"] for s in steps] == list(range(1, 22)),
         f"steps found: {[s['step'] for s in steps]}")
    raw_rows = sum(pq.ParquetFile(f).metadata.num_rows for f in RAW)
    test("First step's rows before equal the raw files' rows", steps and steps[0]["before"] == raw_rows,
         f"log {steps[0]['before']:,} vs raw {raw_rows:,}" if steps else "no steps")
    breaks = [f"step {b['step']} starts at {b['before']:,}, step {a['step']} ended at {a['after']:,}"
              for a, b in zip(steps, steps[1:]) if b["before"] != a["after"]]
    test("Each step starts with the rows the previous step ended with", not breaks, "; ".join(breaks))
    removed = sum(s["before"] - s["after"] for s in steps if s["unit_before"] == s["unit_after"])
    grouped = [s for s in steps if s["unit_before"] != s["unit_after"]]
    test("Only step 12 changes the unit (flights to airport-days)", [s["step"] for s in grouped] == [12],
         f"unit changes at {[s['step'] for s in grouped]}")
    if grouped:
        g = grouped[0]
        flights_removed = sum(s["before"] - s["after"] for s in steps if s["step"] < 12)
        days_removed = sum(s["before"] - s["after"] for s in steps if s["step"] > 12)
        test("Flights: raw - removed before step 12 = flights grouped in step 12",
             raw_rows - flights_removed == g["before"], f"{raw_rows:,} - {flights_removed:,} vs {g['before']:,}")
        test("Airport-days: step 12 rows - removed in steps 13-21 = rows in the processed file",
             g["after"] - days_removed == len(d), f"{g['after']:,} - {days_removed:,} = {g['after'] - days_removed:,} vs {len(d):,}")
        fl = {s["step"]: int(re.search(r"\(([\d,]+) flights", s["text"])[1].replace(",", "")) for s in steps if s["step"] in (17, 18)}
        test("Flights: raw - flights left out in steps 17 and 18 = flights in the processed file",
             raw_rows - fl.get(17, 0) - fl.get(18, 0) == int(fs.sum()),
             f"{raw_rows:,} - {fl.get(17, 0):,} - {fl.get(18, 0):,} = {raw_rows - fl.get(17, 0) - fl.get(18, 0):,} vs {int(fs.sum()):,}")
    test("Last step's rows after equal the processed file's rows", steps and steps[-1]["after"] == len(d),
         f"log {steps[-1]['after']:,} vs file {len(d):,}" if steps else "no steps")

    width = max(len(n) for n, _, _ in results)
    print(f"{'Test':<{width}}  Result  Detail")
    for name, ok, detail in results:
        print(f"{name:<{width}}  {'PASS' if ok else 'FAIL'}    {detail}")
    failed = [n for n, ok, _ in results if not ok]
    print(f"\n{len(results) - len(failed)} of {len(results)} tests passed.")
    if failed:
        sys.exit("VALIDATION FAILED: " + "; ".join(failed))


if __name__ == "__main__":
    main()
