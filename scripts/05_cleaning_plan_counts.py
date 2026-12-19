"""Step 05: count how many rows or values each option in the cleaning plan would affect (report only).

Reads data/processed/flights_2018_2022_dedup.parquet (from step 04) and, for the clock-time check only,
the arrival time columns of data/raw. Changes no data; writes output/tables/05_cleaning_plan_counts.csv,
which documentation/cleaning_plan.md quotes.

"In scope" means flights departing the large airports (50 or more scheduled departures a day on average
over the period) in the period 2019 and June 2021 to July 2022, as in the descriptive problem statement.

Run from the project folder:  python3 scripts/05_cleaning_plan_counts.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
IN = ROOT / "data" / "processed" / "flights_2018_2022_dedup.parquet"
RAW = ROOT / "data" / "raw"
OUT = ROOT / "output" / "tables" / "05_cleaning_plan_counts.csv"
rows = []


def add(step, measure, value):
    rows.append({"step": step, "measure": measure, "value": value})
    print(f"{step:>4}  {measure}: {value:,}" if isinstance(value, (int, np.integer)) else f"{step:>4}  {measure}: {value}")


def in_period(d):
    return (d.dt.year == 2019) | ((d >= "2021-06-01") & (d <= "2022-07-31"))


def main():
    df = pq.read_table(IN).to_pandas()
    for c in ["Operating_Airline", "Origin", "Dest"]:
        df[c] = df[c].astype("category")
    n = len(df)
    add(0, "flights in the step 04 file", n)
    per = in_period(df.FlightDate)
    days_in_period = int(pd.Series(pd.date_range("2018-01-01", "2022-07-31")).pipe(in_period).sum())
    add(17, "calendar days in the period", days_in_period)
    add(17, "flights in the period", int(per.sum()))
    add(17, "flights in 2018", int((df.FlightDate.dt.year == 2018).sum()))
    add(17, "flights January 2020 to May 2021", int(((df.FlightDate >= "2020-01-01") & (df.FlightDate < "2021-06-01")).sum()))
    sep_dec18 = (df.FlightDate >= "2018-09-01") & (df.FlightDate <= "2018-12-31")
    add(17, "flights September-December 2018", int(sep_dec18.sum()))

    # large airports: average scheduled departures per calendar day over the period
    avg = df[per].groupby("Origin", observed=True).size() / days_in_period
    add(18, "origin airports with flights in the period", int(len(avg)))
    for cut in [25, 50, 100]:
        big = avg[avg >= cut].index
        kept = per & df.Origin.isin(big)
        add(18, f"cutoff {cut}: airports", int(len(big)))
        add(18, f"cutoff {cut}: flights kept", int(kept.sum()))
        add(18, f"cutoff {cut}: flights in period left out", int((per & ~kept).sum()))
        add(18, f"cutoff {cut}: airport-days", int(df[kept].groupby(["Origin", "FlightDate"], observed=True).ngroups))
    avg19 = df[df.FlightDate.dt.year == 2019].groupby("Origin", observed=True).size() / 365
    add(18, "cutoff 50 judged on 2019 alone: airports", int((avg19 >= 50).sum()))
    large = avg[avg >= 50].index
    scope = per & df.Origin.isin(large)
    add(0, "flights in scope", int(scope.sum()))

    # flight-level problems
    blank = df.ArrDel15.isna()
    add(5, "blank arrival result, all years", int(blank.sum()))
    add(5, "blank arrival result in scope: cancelled", int((scope & df.Cancelled).sum()))
    add(5, "blank arrival result in scope: diverted", int((scope & df.Diverted & ~df.Cancelled).sum()))
    op_blank = ~df.Cancelled & ~df.Diverted & blank
    add(6, "operated flight with blank result, all years", int(op_blank.sum()))
    add(6, "operated flight with blank result, in scope", int((scope & op_blank).sum()))
    both = df.Cancelled & df.Diverted
    add(7, "marked both cancelled and diverted, all years", int(both.sum()))
    add(7, "marked both cancelled and diverted, in scope", int((scope & both).sum()))
    for step, name, m in [(8, "ArrDelay below -120 (over 2 hours early)", df.ArrDelay < -120),
                          (9, "ArrDelay above 1440 (over 1 day late)", df.ArrDelay > 1440)]:
        add(step, f"{name}, all years", int(m.sum()))
        add(step, f"{name}, in scope", int((scope & m).sum()))
    k5 = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline", "Origin", "Dest"]
    two_times = df.duplicated(k5, keep=False)
    add(4, "rows of a flight listed at two or more scheduled times, all years", int(two_times.sum()))
    add(4, "  of those in scope", int((scope & two_times).sum()))

    # ArrDelay against the clock times (raw columns, not in the processed file)
    bad_all = bad_scope = 0
    for y in range(2018, 2023):
        r = pq.read_table(RAW / f"Combined_Flights_{y}.parquet",
                          columns=["FlightDate", "Origin", "ArrTime", "CRSArrTime", "ArrDelay"]).to_pandas()
        ok = r.ArrTime.notna() & r.ArrDelay.notna()
        mins = lambda h: (h // 100) * 60 + h % 100
        clock = (mins(r.ArrTime) - mins(r.CRSArrTime)) % 1440
        bad = ok & (clock != r.ArrDelay % 1440)
        bad_all += int(bad.sum())
        bad_scope += int((bad & in_period(r.FlightDate) & r.Origin.isin(large)).sum())
    add(10, "ArrDelay disagrees with ArrTime minus CRSArrTime, all years", bad_all)
    add(10, "ArrDelay disagrees with ArrTime minus CRSArrTime, in scope", bad_scope)

    # airport-days, built on the whole timeline so history reaches back before the period
    g = df.groupby(["Origin", "FlightDate"], observed=True)
    day = pd.DataFrame({"scheduled": g.size(), "cancelled": g.Cancelled.sum(), "n_result": g.ArrDel15.count(),
                        "late": g.ArrDel15.sum(), "delay_sum": g.ArrDelay.sum(min_count=1)}).reset_index()
    day["share_late"] = np.where(day.n_result > 0, day.late / day.n_result.where(day.n_result > 0), np.nan)
    day["mean_delay"] = day.delay_sum / day.n_result.where(day.n_result > 0)
    day["cancel_share"] = day.cancelled / day.scheduled
    add(12, "airport-days, all years and airports", int(len(day)))
    big = day[day.Origin.isin(large)].copy()
    full = []
    for a, s in big.groupby("Origin", observed=True):
        s = s.set_index("FlightDate").asfreq("D")
        s["Origin"] = a
        lag = s.share_late.shift(2)
        s["late_lag2"], s["delay_lag2"], s["cancel_lag2"] = lag, s.mean_delay.shift(2), s.cancel_share.shift(2)
        for k in [7, 5, 1]:
            s[f"late7_min{k}"] = lag.rolling(7, min_periods=k).mean()
        full.append(s.reset_index())
    big = pd.concat(full, ignore_index=True)
    sc = big[in_period(big.FlightDate)]
    add(18, "large-airport calendar days in the period with no flights", int(sc.scheduled.isna().sum()))
    sc = sc[sc.scheduled.notna()]
    add(13, "airport-days in scope", int(len(sc)))
    add(13, "airport-days with no arrival result", int((sc.n_result == 0).sum()))
    add(13, "airport-days with 1 to 9 results", int(sc.n_result.between(1, 9).sum()))
    add(13, "airport-days with 1 to 4 results", int(sc.n_result.between(1, 4).sum()))
    t = sc[sc.n_result > 0]
    add(13, "airport-days with a target", int(len(t)))

    res = df[scope & df.ArrDelay.notna()]
    add(14, "flights in scope with an arrival delay", int(len(res)))
    add(14, "  of those arriving early (ArrDelay below 0)", int((res.ArrDelay < 0).sum()))
    add(14, "average ArrDelay, early as negative (minutes)", round(float(res.ArrDelay.mean()), 2))
    add(14, "average ArrDelay, early set to 0 (minutes)", round(float(res.ArrDelay.clip(lower=0).mean()), 2))
    add(14, "airport-days with mean_delay above 60", int((t.mean_delay > 60).sum()))

    for cut in [0.25, 0.30, 0.35]:
        k = int((t.share_late >= cut - 1e-12).sum())
        add(15, f"bad days at cutoff {cut:.2f}", k)
        add(15, f"bad days at cutoff {cut:.2f}, percent of {len(t):,}", round(100 * k / len(t), 1))
    add(15, "airport-days exactly at 0.30", int(np.isclose(t.share_late, 0.30).sum()))

    for c, name in [("late7_min7", "7-day average, all 7 days required"), ("late7_min5", "7-day average, at least 5 days"),
                    ("late7_min1", "7-day average, any day"), ("late_lag2", "share late 2 days before"),
                    ("delay_lag2", "average delay 2 days before"), ("cancel_lag2", "cancellation share 2 days before")]:
        add(16, f"blank among airport-days with a target: {name}", int(t[c].isna().sum()))
    any_blank = t[["late7_min7", "late_lag2", "delay_lag2", "cancel_lag2"]].isna().any(axis=1)
    add(16, "blank in any history measure (7 days required)", int(any_blank.sum()))
    add(16, "airport-days complete for modelling (7 days required)", int((~any_blank).sum()))

    for m, k in t.FlightDate.dt.month.value_counts().sort_index().items():
        add(20, f"airport-days with a target, month {m}", int(k))
    add(21, "cancelled or diverted flights in scope (counted in scheduled, not in operated)",
        int((scope & (df.Cancelled | df.Diverted)).sum()))
    add(2, "ArrDel15 values not blank, all years", int(df.ArrDel15.notna().sum()))
    add(2, "FlightDate values with a time other than midnight", int((df.FlightDate != df.FlightDate.dt.normalize()).sum()))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(OUT, index=False)
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
