"""Step 06: apply the approved cleaning plan (documentation/cleaning_plan.md, decisions of 2026-12-18).

Reads the 10 analysis columns from the five raw files in data/raw (data/raw is never changed) and applies
the 21 plan steps in order, with the analyst's choice for each. Step 3 is "keep all 14 rows", which
replaces the step 04 decision: this script starts from the raw files, so step 04's output is not used.

After each step it prints rows before and after and checks the count the plan predicted
(output/tables/05_cleaning_plan_counts.csv, with the 7 duplicate rows put back). If any count differs it
stops and writes nothing.

Writes:
- data/processed/airport_days.parquet (one row per large airport per day in the period)
- output/tables/06_cleaning_steps.csv (rows before and after each step)
- the step rows between the script 06 markers in documentation/wrangling_log.md

Run from the project folder:  python3 scripts/06_clean_data.py
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed" / "airport_days.parquet"
STEPS_CSV = ROOT / "output" / "tables" / "06_cleaning_steps.csv"
LOG = ROOT / "documentation" / "wrangling_log.md"
START, END = "<!-- BEGIN script 06 -->", "<!-- END script 06 -->"
FILES = [f"Combined_Flights_{y}.parquet" for y in range(2018, 2023)]
SOURCE = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline", "Origin", "Dest",
          "CRSDepTime", "ArrDelay", "ArrDel15", "Cancelled", "Diverted"]
RENAME = {"FlightDate": "flight_date", "Operating_Airline": "airline_code",
          "Flight_Number_Operating_Airline": "flight_number", "Origin": "origin", "Dest": "dest",
          "CRSDepTime": "sched_dep_hhmm", "ArrDelay": "arr_delay_min", "ArrDel15": "arr_late15",
          "Cancelled": "cancelled", "Diverted": "diverted"}
KEY = ["flight_date", "airline_code", "flight_number", "origin", "dest", "sched_dep_hhmm"]
LARGE_CUTOFF, BAD_DAY_CUTOFF = 50, 0.30
log = []


def check(step, what, actual, expected):
    if actual != expected:
        sys.exit(f"STOP at plan step {step}: {what} is {actual:,}, the plan predicted {expected:,}. Nothing was written.")


def record(step, unit, before, after, changed, why):
    log.append({"plan_step": step, "unit": unit, "rows_before": before, "rows_after": after,
                "rows_removed": before - after, "what_changed": changed, "why": why})
    print(f"step {step:>2}: {unit:<12} rows {before:>11,} -> {after:>11,}  {changed}")


def in_period(d):
    return (d.dt.year == 2019) | ((d >= "2021-06-01") & (d <= "2022-07-31"))


def main():
    df = pd.concat([pq.read_table(RAW / f, columns=SOURCE).to_pandas() for f in FILES], ignore_index=True)
    raw_rows = len(df)
    check(0, "rows in the raw files", raw_rows, 29_193_782)
    print(f"raw files: {raw_rows:,} rows, {len(SOURCE)} columns")

    # 1. rename
    n = len(df)
    df = df.rename(columns=RENAME)
    record(1, "flights", n, len(df), "Renamed the 10 columns: " + ", ".join(f"{a} -> {b}" for a, b in RENAME.items()),
           "Plan step 1, option A: clearer names")

    # 2. types
    n = len(df)
    check(2, "flight_date values not at midnight", int((df.flight_date != df.flight_date.dt.normalize()).sum()), 0)
    check(2, "arr_late15 values not blank", int(df.arr_late15.notna().sum()), 28_347_599)
    df["flight_date"] = df.flight_date.dt.normalize()
    df["arr_late15"] = df.arr_late15.astype("Int64")
    for c in ["airline_code", "origin", "dest"]:
        df[c] = df[c].astype("category")
    df["flight_number"] = df.flight_number.astype(str)
    record(2, "flights", n, len(df), "flight_date to date; arr_late15 to whole number (28,347,599 values, blanks kept); "
           "airline_code, origin, dest to category; flight_number to text. sched_dep_hhmm and arr_delay_min unchanged",
           "Plan step 2, option A: types match meaning; no value changes meaning")

    # flags used only to check the plan's in-scope counts (the filters themselves are steps 17 and 18)
    per = in_period(df.flight_date)
    days = int(pd.Series(pd.date_range("2018-01-01", "2022-07-31")).pipe(in_period).sum())
    avg = df[per].groupby("origin", observed=True).size() / days
    large = avg[avg >= LARGE_CUTOFF].index
    scope = per & df.origin.isin(large)

    # 3-11: approved as keep or no action; the evidence counts are checked, nothing changes
    n = len(df)
    dup = df.duplicated(KEY, keep=False)
    check(3, "extra copies of duplicated flights", int(df.duplicated(KEY).sum()), 7)
    check(3, "rows involved in duplicates", int(dup.sum()), 14)
    check(3, "duplicate rows in scope", int((dup & scope).sum()), 0)
    record(3, "flights", n, len(df), "None: all 14 rows of the 7 duplicated flights kept (the step 04 removal is not applied)",
           "Plan step 3, analyst's decision 2026-12-18: keep all 14 rows, replacing the step 04 decision. 0 of them are in scope")
    k5 = ["flight_date", "airline_code", "flight_number", "origin", "dest"]
    times = df.groupby(k5, observed=True).sched_dep_hhmm.transform("nunique") > 1
    check(4, "rows of a flight listed at two scheduled times", int(times.sum()), 8)
    check(4, "  of those in scope", int((times & scope).sum()), 0)
    record(4, "flights", n, len(df), "None: 8 rows of flights listed at two scheduled times kept", "Plan step 4, option A")
    blank = df.arr_late15.isna()
    check(5, "blank arrival result, all years", int(blank.sum()), 846_183)
    check(5, "cancelled in scope", int((scope & df.cancelled).sum()), 291_524)
    check(5, "diverted in scope", int((scope & df.diverted & ~df.cancelled).sum()), 34_758)
    record(5, "flights", n, len(df), "None: cancelled and diverted flights kept with the result left missing",
           "Plan step 5, option A: they count as scheduled, not in share_late or mean_delay")
    op_blank = ~df.cancelled & ~df.diverted & blank
    check(6, "operated flights with blank result", int(op_blank.sum()), 569)
    check(6, "  of those in scope", int((op_blank & scope).sum()), 1)
    record(6, "flights", n, len(df), "None: 569 operated flights with a blank result kept, left missing", "Plan step 6, option A")
    both = df.cancelled & df.diverted
    check(7, "marked both cancelled and diverted", int(both.sum()), 2)
    check(7, "  of those in scope", int((both & scope).sum()), 0)
    record(7, "flights", n, len(df), "None: 2 rows marked both cancelled and diverted kept", "Plan step 7, option A")
    early, late = df.arr_delay_min < -120, df.arr_delay_min > 1440
    check(8, "arr_delay_min below -120", int(early.sum()), 77)
    check(8, "  of those in scope", int((early & scope).sum()), 0)
    record(8, "flights", n, len(df), "None: 77 arrivals over 2 hours early kept", "Plan step 8, option A")
    check(9, "arr_delay_min above 1440", int(late.sum()), 882)
    check(9, "  of those in scope", int((late & scope).sum()), 376)
    record(9, "flights", n, len(df), "None: 882 arrivals over 1 day late kept (376 in scope)", "Plan step 9, option A")
    bad_all = bad_scope = 0
    for f in FILES:
        r = pq.read_table(RAW / f, columns=["FlightDate", "Origin", "ArrTime", "CRSArrTime", "ArrDelay"]).to_pandas()
        ok = r.ArrTime.notna() & r.ArrDelay.notna()
        mins = lambda h: (h // 100) * 60 + h % 100
        bad = ok & (((mins(r.ArrTime) - mins(r.CRSArrTime)) % 1440) != r.ArrDelay % 1440)
        bad_all += int(bad.sum())
        bad_scope += int((bad & in_period(r.FlightDate) & r.Origin.isin(large)).sum())
    check(10, "arr_delay_min disagrees with the clock times", bad_all, 107)
    check(10, "  of those in scope", bad_scope, 61)
    record(10, "flights", n, len(df), "None: 107 rows where the delay disagrees with the clock times kept (61 in scope)",
           "Plan step 10, option A")
    record(11, "flights", n, len(df), "None: the 52 columns left out in step 02 stay out", "Plan step 11, option A")

    # 12. one row per airport per day (all airports, all dates, so history can reach back)
    n_flights = len(df)
    g = df.groupby(["origin", "flight_date"], observed=True)
    day = pd.DataFrame({"flights_scheduled": g.size(), "flights_cancelled": g.cancelled.sum(), "flights_diverted": g.diverted.sum(),
                        "flights_with_result": g.arr_late15.count(), "n_late": g.arr_late15.sum(),
                        "delay_sum": g.arr_delay_min.sum(min_count=1)}).reset_index()
    check(12, "airport-days", len(day), 580_726)
    check(12, "flights in the airport-days", int(day.flights_scheduled.sum()), n_flights)
    record(12, "airport-days", n_flights, len(day),
           "Grouped flights by origin and flight_date; created flights_scheduled, flights_cancelled, flights_diverted, flights_with_result, n_late "
           "(the three flights_ names replace n_cancelled, n_diverted, n_with_result at the analyst's request, 2026-12-18)",
           "Plan step 12, option A: the unit of analysis is the airport-day. Rows change unit (flights to airport-days); no flight is left out")
    in_scope_day = in_period(day.flight_date) & day.origin.isin(large)

    # 13-15. outcomes; missing where a day has no arrival result
    n = len(day)
    has = day.flights_with_result > 0
    check(13, "in-scope airport-days with no arrival result", int((in_scope_day & ~has).sum()), 13)
    day["share_late"] = (day.n_late / day.flights_with_result).where(has)
    record(13, "airport-days", n, len(day), f"Created share_late = n_late / flights_with_result; missing on {int((~has).sum()):,} "
           f"airport-days with no arrival result ({int((in_scope_day & ~has).sum())} in scope)", "Plan step 13, option A")
    day["mean_delay"] = (day.delay_sum / day.flights_with_result).where(has)
    day = day.drop(columns="delay_sum")
    check(14, "in-scope flights with an arrival delay", int((scope & df.arr_delay_min.notna()).sum()), 13_452_963)
    record(14, "airport-days", n, len(day), "Created mean_delay = average arr_delay_min, early arrivals negative; 0 values changed",
           "Plan step 14, option A")
    day["bad_day"] = (day.share_late >= BAD_DAY_CUTOFF - 1e-12).astype("Int64").where(has)
    day["cancel_share"] = day.flights_cancelled / day.flights_scheduled
    check(15, "bad days in scope", int(day.bad_day[in_scope_day].sum()), 8_931)
    record(15, "airport-days", n, len(day), "Created bad_day = 1 if share_late is 0.30 or more, 0 otherwise, missing where "
           "share_late is missing; created cancel_share = flights_cancelled / flights_scheduled (needed by step 16)",
           "Plan step 15, option A. Analyst's reason: \"I chose 30% because I think the manager should be alerted when a "
           "meaningful share of an airport's departures are significantly delayed, without warning them too frequently; at "
           "this threshold, only 15.3% of airport-days are flagged, making it a reasonable balance between catching major "
           "disruptions and avoiding unnecessary reserve crew deployments.\"")

    # 16. history by calendar date, two days back; 7-day average needs all 7 days
    parts = []
    for a, s in day.groupby("origin", observed=True):
        s = s.set_index("flight_date").asfreq("D")
        lag = s.share_late.shift(2)
        s["share_late_7d_lag2"] = lag.rolling(7, min_periods=7).mean()
        s["share_late_lag2"] = lag
        s["mean_delay_lag2"] = s.mean_delay.shift(2)
        s["cancel_share_lag2"] = s.cancel_share.shift(2)
        s = s[s.flights_scheduled.notna()].reset_index()  # keep only real airport-days
        s["origin"] = a
        parts.append(s)
    day = pd.concat(parts, ignore_index=True)
    for c in ["flights_scheduled", "flights_cancelled", "flights_diverted", "flights_with_result", "n_late"]:
        day[c] = day[c].astype("int64")
    day["bad_day"] = day.bad_day.astype("Int64")
    check(16, "airport-days after history", len(day), n)
    sc = day[in_period(day.flight_date) & day.origin.isin(large) & day.share_late.notna()]
    for c, e in [("share_late_7d_lag2", 65), ("share_late_lag2", 11), ("mean_delay_lag2", 11), ("cancel_share_lag2", 0)]:
        check(16, f"blank {c} among in-scope airport-days with a target", int(sc[c].isna().sum()), e)
    record(16, "airport-days", n, len(day), "Created share_late_7d_lag2 (mean share_late of the 7 days ending 2 days before; "
           "all 7 required), share_late_lag2, mean_delay_lag2, cancel_share_lag2 (2 calendar days before). Blank when the "
           "days are missing: 65 / 11 / 11 / 0 of the 58,521 in-scope airport-days with a target", "Plan step 16, option A")

    # 17. keep the period
    n = len(day)
    keep = in_period(day.flight_date)
    check(17, "flights left out by the period", int(day.flights_scheduled[~keep].sum()), 12_902_584)
    day = day[keep]
    record(17, "airport-days", n, len(day), "Removed airport-days outside 2019 and June 2021 to July 2022 "
           "(12,902,584 flights: 5,689,512 in 2018, 7,213,072 January 2020 to May 2021)", "Plan step 17, option A")

    # 18. keep large airports
    n = len(day)
    keep = day.origin.isin(large)
    check(18, "large airports", len(large), 74)
    check(18, "flights left out by airport size", int(day.flights_scheduled[~keep].sum()), 2_511_952)
    day = day[keep].copy()
    day["origin"] = day.origin.astype(str).astype("category")
    check(18, "airport-days kept", len(day), 58_534)
    check(18, "flights kept", int(day.flights_scheduled.sum()), 13_779_246)
    record(18, "airport-days", n, len(day), f"Removed airport-days of the {int(len(avg)) - 74} airports averaging under 50 "
           "scheduled departures per calendar day over the 791-day period (2,511,952 flights); 74 airports kept",
           "Plan step 18, option A")

    # 19-21. calendar variables and the scheduled-flights driver
    n = len(day)
    day["year"] = day.flight_date.dt.year.astype("int64")
    day["month"] = day.flight_date.dt.month.astype("int64")
    day["day_of_week"] = (day.flight_date.dt.dayofweek + 1).astype("int64")
    record(19, "airport-days", n, len(day), "Created year, month, day_of_week (Monday = 1) from flight_date", "Plan step 19, option A")
    day["year_month"] = day.flight_date.dt.strftime("%Y-%m")
    months = day[day.share_late.notna()].month.value_counts().sort_index()
    for m, e in zip(range(1, 13), [4585, 4143, 4588, 4440, 4588, 6660, 6881, 4585, 4435, 4588, 4440, 4588]):
        check(20, f"airport-days with a target in month {m}", int(months[m]), e)
    record(20, "airport-days", n, len(day), "Created year_month (yyyy-mm)", "Plan step 20, option B")
    check(21, "cancelled or diverted flights in kept airport-days",
          int((day.flights_cancelled + day.flights_diverted).sum()) - int((scope & df.cancelled & df.diverted).sum()), 326_282)
    record(21, "airport-days", n, len(day), "flights_scheduled (from step 12) counts all scheduled flights, cancelled and "
           "diverted included; no new values", "Plan step 21, option A")

    # write
    cols = ["origin", "flight_date", "year", "month", "year_month", "day_of_week", "flights_scheduled", "flights_cancelled",
            "flights_diverted", "flights_with_result", "n_late", "share_late", "mean_delay", "bad_day", "cancel_share",
            "share_late_7d_lag2", "share_late_lag2", "mean_delay_lag2", "cancel_share_lag2"]
    day = day[cols].sort_values(["origin", "flight_date"]).reset_index(drop=True)
    day["flight_date"] = day.flight_date.dt.date
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pq.write_table(pa.Table.from_pandas(day, preserve_index=False), OUT)
    steps = pd.DataFrame(log)
    STEPS_CSV.parent.mkdir(parents=True, exist_ok=True)
    steps.to_csv(STEPS_CSV, index=False)

    lines = [START, "| Plan step | What changed | Why | Rows before | Rows after | Script |", "|---|---|---|---|---|---|"]
    for r in log:
        lines.append(f"| Plan {r['plan_step']} | {r['what_changed']} | {r['why']} | {r['rows_before']:,} {r['unit'] if r['plan_step'] != 12 else 'flights'} | "
                     f"{r['rows_after']:,} {r['unit']} | scripts/06_clean_data.py |")
    lines.append(END)
    text = LOG.read_text()
    block = "\n".join(lines)
    text = text[:text.index(START)] + block + text[text.index(END) + len(END):] if START in text else text.rstrip("\n") + "\n\n" + block + "\n"
    LOG.write_text(text)

    removed17 = int(steps.loc[steps.plan_step == 17, "rows_removed"].iloc[0])
    removed18 = int(steps.loc[steps.plan_step == 18, "rows_removed"].iloc[0])
    print("\nAccounting")
    print(f"  flights in the raw files                      {raw_rows:>12,}")
    print(f"  - flights removed, steps 1-11                 {raw_rows - n_flights:>12,}")
    print(f"  = flights grouped into airport-days (step 12) {n_flights:>12,}  -> {580_726:,} airport-days")
    print(f"  - flights in airport-days removed, step 17    {12_902_584:>12,}  ({removed17:,} airport-days)")
    print(f"  - flights in airport-days removed, step 18    {2_511_952:>12,}  ({removed18:,} airport-days)")
    print(f"  = flights in the processed file               {int(day.flights_scheduled.sum()):>12,}  ({len(day):,} airport-days)")
    check(99, "accounting (flights)", raw_rows - 12_902_584 - 2_511_952, int(day.flights_scheduled.sum()))
    check(99, "accounting (airport-days)", 580_726 - removed17 - removed18, len(day))
    print(f"Wrote {OUT.relative_to(ROOT)} ({len(day):,} rows, {len(cols)} columns), {STEPS_CSV.relative_to(ROOT)}, "
          f"and the step rows in {LOG.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
