"""Step 10: three checks on alternative explanations for the EDA findings (report only).

Reads data/processed/airport_days.parquet and, for checks 2 and 3, the columns FlightDate, Origin,
Operating_Airline, ArrDel15 and DepDel15 from the raw 2019, 2021 and 2022 files. Changes no data; writes
tables to output/tables/10_*.csv.

Check 1 (month mix between periods): the same calendar months compared across periods.
Check 2 (airline mix and location): each airport's share late against the share its airline mix would give
         if every airline were as late there as it is across all 74 airports; the same airlines at ORD and
         ATL; and the size correlation of q12 without the 3 busiest airports and as a rank correlation.
Check 3 (measurement): airports ranked on departures 15+ minutes late (DepDel15, measured at the origin)
         beside the arrival ranking of q05; day-of-week and month tables weighted by flights.

In-scope flights are those departing the 74 airports in data/processed/airport_days.parquet on its dates.
Counts are given beside every mean and percentage; groups under 30 rows are flagged.

Run from the project folder:  python3 scripts/10_alternative_checks.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "airport_days.parquet"
RAW = ROOT / "data" / "raw"
TABLES = ROOT / "output" / "tables"
SMALL = 30
DAYS = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday", 5: "Friday", 6: "Saturday", 7: "Sunday"}


def save(df, name):
    df.to_csv(TABLES / f"{name}.csv", index=False)
    print(f"\n=== output/tables/{name}.csv ({len(df)} rows) ===")
    with pd.option_context("display.width", 250):
        print(df.to_string(index=False) if len(df) <= 30 else pd.concat([df.head(10), df.tail(5)]).to_string(index=False))


def flag(n):
    return np.where(n < SMALL, "yes", "no")


def rank_r(x, y):
    return x.rank().corr(y.rank())


def main():
    d = pd.read_parquet(DATA)
    t = d[d.share_late.notna()].copy()
    t["share_late"] = t.share_late.astype(float)
    t["mean_delay"] = t.mean_delay.astype(float)

    # ---- check 1: same months in both periods
    rows = []
    for m in range(1, 13):
        a = t[(t.year == 2019) & (t.month == m)]
        later_year = 2021 if m >= 6 else 2022
        b = t[(t.year == later_year) & (t.month == m)]
        rows.append({"Month": m, "2019: airport-days (n)": len(a), "2019: mean share late": round(a.share_late.mean(), 4),
                     "Later year": later_year if m not in (6, 7) else "2021 and 2022",
                     "Later: airport-days (n)": len(t[(t.year > 2019) & (t.month == m)]),
                     "Later: mean share late": round(t[(t.year > 2019) & (t.month == m)].share_late.mean(), 4)})
    c1 = pd.DataFrame(rows)
    c1["Later minus 2019"] = (c1["Later: mean share late"] - c1["2019: mean share late"]).round(4)
    save(c1, "10_c1a_same_month_by_period")
    windows = [("June-December", range(6, 13), 2019, 2021), ("January-July", range(1, 8), 2019, 2022)]
    rows = []
    for name, months, y1, y2 in windows:
        a, b = t[(t.year == y1) & t.month.isin(months)], t[(t.year == y2) & t.month.isin(months)]
        rows.append({"Months compared": name, "Earlier": y1, "Earlier: airport-days (n)": len(a),
                     "Earlier: mean share late": round(a.share_late.mean(), 4),
                     "Earlier: bad days (count)": int(a.bad_day.sum()), "Earlier: bad days (% of n)": round(100 * a.bad_day.mean(), 1),
                     "Later": y2, "Later: airport-days (n)": len(b), "Later: mean share late": round(b.share_late.mean(), 4),
                     "Later: bad days (count)": int(b.bad_day.sum()), "Later: bad days (% of n)": round(100 * b.bad_day.mean(), 1)})
    save(pd.DataFrame(rows), "10_c1b_matched_months_by_period")
    g = t[t.year == 2019].groupby("month")
    c1c = pd.DataFrame({"Month": g.size().index, "Airport-days (n)": g.size().values,
                        "Mean share late, 2019 only": g.share_late.mean().round(4).values})
    c1c["Rank (1 = highest)"] = c1c["Mean share late, 2019 only"].rank(ascending=False, method="min").astype(int)
    save(c1c, "10_c1c_by_month_2019_only")

    # ---- flights in scope from the raw files
    cols = ["FlightDate", "Origin", "Operating_Airline", "ArrDel15", "DepDel15"]
    f = pd.concat([pq.read_table(RAW / f"Combined_Flights_{y}.parquet", columns=cols).to_pandas() for y in (2019, 2021, 2022)],
                  ignore_index=True)
    f["FlightDate"] = f.FlightDate.dt.date
    keys = d[["origin", "flight_date"]].astype({"origin": str}).rename(columns={"origin": "Origin", "flight_date": "FlightDate"})
    keys["in_scope"] = True
    f = f.merge(keys, on=["Origin", "FlightDate"], how="inner")
    print(f"\nin-scope flights read from raw: {len(f):,} (processed file: {int(d.flights_scheduled.sum()):,})")
    assert len(f) == int(d.flights_scheduled.sum()), "in-scope flights do not match the processed file"

    # ---- check 2: airline mix
    r = f[f.ArrDel15.notna()]
    airline_rate = r.groupby("Operating_Airline").ArrDel15.mean()
    ap = r.groupby(["Origin", "Operating_Airline"]).ArrDel15.agg(["size", "mean"]).reset_index()
    ap["expected_late"] = ap["size"] * ap.Operating_Airline.map(airline_rate)
    ap["late"] = ap["size"] * ap["mean"]
    top = ap.sort_values("size", ascending=False).drop_duplicates("Origin").set_index("Origin")
    s = ap.groupby("Origin")[["size", "late", "expected_late"]].sum()
    c2 = pd.DataFrame({"Airport": s.index, "Flights with a result (n)": s["size"].astype(int).values,
                       "Actual share late (flight-weighted)": (s.late / s["size"]).round(4).values,
                       "Share late expected from airline mix": (s.expected_late / s["size"]).round(4).values})
    c2["Actual minus expected"] = (c2.iloc[:, 2] - c2.iloc[:, 3]).round(4)
    c2["Largest airline"] = top.loc[c2.Airport, "Operating_Airline"].values
    c2["Largest airline's share of the airport's flights (%)"] = (100 * top.loc[c2.Airport, "size"].values / c2.iloc[:, 1]).round(1)
    c2 = c2.sort_values("Actual share late (flight-weighted)", ascending=False)
    save(c2, "10_c2a_airline_mix_by_airport")
    save(pd.DataFrame([{"Measure": "Correlation r, actual vs expected-from-airline-mix share late, across airports",
                        "Airports (n)": len(c2), "r": round(c2.iloc[:, 2].corr(c2.iloc[:, 3]), 4)},
                       {"Measure": "Spread (standard deviation) of actual share late across airports", "Airports (n)": len(c2),
                        "r": round(c2.iloc[:, 2].std(), 4)},
                       {"Measure": "Spread (standard deviation) of actual minus expected across airports", "Airports (n)": len(c2),
                        "r": round(c2["Actual minus expected"].std(), 4)}]).rename(columns={"r": "Value"}), "10_c2b_airline_mix_summary")
    both = ap[ap.Origin.isin(["ORD", "ATL"])].pivot(index="Operating_Airline", columns="Origin", values=["size", "mean"])
    both = both.dropna()
    c2c = pd.DataFrame({"Airline": both.index,
                        "ORD: flights with a result (n)": both[("size", "ORD")].astype(int).values,
                        "ORD: share late": both[("mean", "ORD")].round(4).values,
                        "ATL: flights with a result (n)": both[("size", "ATL")].astype(int).values,
                        "ATL: share late": both[("mean", "ATL")].round(4).values,
                        "All 74 airports: share late": airline_rate.loc[both.index].round(4).values})
    c2c["Fewer than 30 rows"] = np.where((c2c.iloc[:, 1] < SMALL) | (c2c.iloc[:, 3] < SMALL), "yes", "no")
    save(c2c.sort_values("ORD: flights with a result (n)", ascending=False), "10_c2c_same_airlines_ord_atl")
    size = d.groupby("origin", observed=True).flights_scheduled.mean()
    late = t.groupby("origin", observed=True).share_late.mean()
    z = pd.DataFrame({"size": size, "late": late})
    busiest = z.sort_values("size", ascending=False).index[:3]
    rest = z.drop(index=busiest)
    save(pd.DataFrame([{"Version": "All airports (as q12b)", "Airports (n)": len(z), "r": round(z["size"].corr(z.late), 4)},
                       {"Version": f"Without the 3 busiest ({', '.join(map(str, busiest))})", "Airports (n)": len(rest),
                        "r": round(rest["size"].corr(rest.late), 4)},
                       {"Version": "Rank correlation (Spearman), all airports", "Airports (n)": len(z), "r": round(rank_r(z["size"], z.late), 4)}]),
         "10_c2d_size_correlation_variants")

    # ---- check 3: departure-based ranking and flight-weighted tables
    dd = f[f.DepDel15.notna()].groupby(["Origin", "FlightDate"]).DepDel15.agg(["size", "mean"]).reset_index()
    dep = dd.groupby("Origin").agg(n=("mean", "size"), dep=("mean", "mean"))
    arr = t.groupby("origin", observed=True).agg(n=("share_late", "size"), arr=("share_late", "mean"))
    arr.index = arr.index.astype(str)
    c3 = pd.DataFrame({"Airport": arr.index, "Airport-days (n), arrival": arr.n.values, "Mean share late at arrival (q05)": arr.arr.round(4).values,
                       "Airport-days (n), departure": dep.loc[arr.index, "n"].values,
                       "Mean share departing 15+ min late": dep.loc[arr.index, "dep"].round(4).values})
    c3["Rank, arrival (1 = highest)"] = c3.iloc[:, 2].rank(ascending=False, method="min").astype(int)
    c3["Rank, departure (1 = highest)"] = c3.iloc[:, 4].rank(ascending=False, method="min").astype(int)
    c3["Rank change (arrival minus departure)"] = c3.iloc[:, 5] - c3.iloc[:, 6]
    c3["Fewer than 30 rows"] = flag(c3[["Airport-days (n), arrival", "Airport-days (n), departure"]].min(axis=1))
    c3 = c3.sort_values("Rank, arrival (1 = highest)")
    save(c3, "10_c3a_departure_vs_arrival_ranking")
    top10a, top10d = set(c3.nsmallest(10, "Rank, arrival (1 = highest)").Airport), set(c3.nsmallest(10, "Rank, departure (1 = highest)").Airport)
    save(pd.DataFrame([{"Measure": "Rank correlation (Spearman), arrival vs departure ranking", "Airports (n)": len(c3),
                        "Value": round(rank_r(c3.iloc[:, 2], c3.iloc[:, 4]), 4)},
                       {"Measure": "Airports in both top-10 lists", "Airports (n)": 10, "Value": len(top10a & top10d)},
                       {"Measure": "Largest rank change (absolute)", "Airports (n)": len(c3),
                        "Value": int(c3["Rank change (arrival minus departure)"].abs().max())}]), "10_c3b_ranking_agreement")
    for key, name, lab in [("day_of_week", "10_c3c_weighted_day_of_week", "Day"), ("month", "10_c3d_weighted_month", "Month")]:
        g = t.groupby(key)
        w = pd.DataFrame({lab: g.size().index, "Airport-days (n)": g.size().values,
                          "Mean share late (each airport-day once, as q07/q08)": g.share_late.mean().round(4).values,
                          "Flights with a result (n)": g.flights_with_result.sum().values,
                          "Share late (flight-weighted: late / flights with a result)": (g.n_late.sum() / g.flights_with_result.sum()).round(4).values})
        w["Rank, airport-day mean"] = w.iloc[:, 2].rank(ascending=False, method="min").astype(int)
        w["Rank, flight-weighted"] = w.iloc[:, 4].rank(ascending=False, method="min").astype(int)
        if key == "day_of_week":
            w[lab] = w[lab].map(DAYS)
        save(w, name)


if __name__ == "__main__":
    main()
