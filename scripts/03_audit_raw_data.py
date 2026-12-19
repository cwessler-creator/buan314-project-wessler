"""Step 03: audit the raw data (report only).

Reads the five files in data/raw and the data dictionary data/raw/readme.html, and writes
documentation/data_audit.md: a profile of every column in every file, then a list of problems
with counts and three example rows each. Also writes output/tables/03_flights_per_month_2018_vs_2019.csv: rows
(flights) per calendar month in the 2018 and 2019 files, and 2018 as a percentage of 2019.
Nothing is fixed, dropped or saved as data.

Run from the project folder:  python3 scripts/03_audit_raw_data.py
"""
import html
import re
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "documentation" / "data_audit.md"
FILES = {y: f"Combined_Flights_{y}.parquet" for y in range(2018, 2023)}
KEY = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline", "Origin", "Dest", "CRSDepTime"]
HHMM = ["CRSDepTime", "DepTime", "WheelsOff", "WheelsOn", "CRSArrTime", "ArrTime"]
# Stated period: Kaggle metadata "Temporal Coverage Start Date 12/31/2017", "End Date 09/30/2022"
# (documentation/data_provenance.md, K1); each file's name gives its year.
STATED_START, STATED_END = pd.Timestamp("2017-12-31"), pd.Timestamp("2022-09-30")


def dictionary():
    """Column name -> definition, from the record layout in readme.html."""
    text = (RAW / "readme.html").read_text(encoding="utf-8", errors="replace")
    rows = re.findall(r"<tr[^>]*>(.*?)</tr>", text, flags=re.S | re.I)
    out = {}
    for r in rows:
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip()
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, flags=re.S | re.I)]
        if len(cells) >= 2 and cells[0]:
            out[cells[0]] = " ".join(cells[1].split())
    return out


def fmt(v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return ""
    if isinstance(v, (pd.Timestamp, datetime)):
        return f"{v:%Y-%m-%d}"
    if isinstance(v, float):
        return f"{v:,.2f}" if abs(v) < 1e6 else f"{v:,.0f}"
    if isinstance(v, (int, np.integer)):
        return f"{v:,}"
    return str(v).replace("|", "/")


def profile(dic):
    """One row per file and column."""
    lines = []
    for year, name in FILES.items():
        f = pq.ParquetFile(RAW / name)
        n = f.metadata.num_rows
        for col in f.schema_arrow.names:
            a = f.read(columns=[col]).column(col).combine_chunks()
            typ = str(a.type)
            missing = a.null_count
            if pa.types.is_floating(a.type):
                missing += int(pc.sum(pc.is_nan(a.drop_null())).as_py() or 0)
            distinct = pc.count_distinct(a, mode="only_valid").as_py()
            mn = med = mean = mx = top = ""
            if pa.types.is_string(a.type) or pa.types.is_boolean(a.type):
                vc = pc.value_counts(a.drop_null())
                vc = sorted(zip(vc.field("values").to_pylist(), vc.field("counts").to_pylist()), key=lambda t: -t[1])[:3]
                top = "; ".join(f"{v} ({c:,})" for v, c in vc)
            else:
                x = a.to_numpy(zero_copy_only=False)
                if pa.types.is_timestamp(a.type):
                    x = pd.Series(x).dropna()
                    mn, med, mx = x.min(), x.sort_values().iloc[len(x) // 2], x.max()
                else:
                    x = x.astype("float64")
                    x = x[~np.isnan(x)]
                    if len(x):
                        mn, med, mean, mx = x.min(), float(np.median(x)), x.mean(), x.max()
            definition = dic.get(col, "UNDOCUMENTED")
            lines.append(f"| {name} | {col} | {typ} | {100 * missing / n:.2f} | {distinct:,} | {fmt(mn)} | {fmt(med)} | "
                         f"{fmt(mean)} | {fmt(mx)} | {fmt(top)} | {fmt(definition)} |")
        print("profiled", name, flush=True)
    return lines


class Problems:
    def __init__(self):
        self.items = {}  # title -> dict(count, rows(list of frames), cols, note)

    def add(self, title, mask, df, cols, note, count=None):
        it = self.items.setdefault(title, {"count": 0, "rows": [], "cols": cols, "note": note})
        it["count"] += int(mask.sum()) if count is None else count
        have = sum(len(r) for r in it["rows"])
        if have < 3 and mask.any():
            it["rows"].append(df.loc[mask, ["file", "row"] + cols].head(3 - have))


def check_rows(P):
    num_cols = ["Year", "Quarter", "Month", "DayofMonth", "DayOfWeek", "DepDelay", "DepDelayMinutes", "DepDel15",
                "ArrDelay", "ArrDelayMinutes", "ArrDel15", "AirTime", "TaxiOut", "TaxiIn", "CRSElapsedTime",
                "ActualElapsedTime", "Distance", "DistanceGroup", "Cancelled", "Diverted"]
    cats = {}  # for spelling checks across files
    for year, name in FILES.items():
        cols = sorted(set(KEY + HHMM + num_cols + ["Airline", "OriginCityName", "OriginAirportID", "DestCityName",
                                                  "DestAirportID", "OriginState", "OriginStateName"]))
        df = pq.read_table(RAW / name, columns=cols).to_pandas(strings_to_categorical=True)
        df.insert(0, "row", np.arange(len(df)))
        df.insert(0, "file", name)
        key = KEY

        dup = df.duplicated(key, keep=False)
        P.add("Duplicated identifiers", dup, df, key + ["Cancelled", "Diverted", "DepTime", "ArrDelay"],
              "Rows that share all six identifier columns. Count = identifiers that occur more than once "
              "(extra copies); rows involved are listed in the note below the table.",
              count=int(df.duplicated(key).sum()))
        P.items["Duplicated identifiers"].setdefault("involved", 0)
        P.items["Duplicated identifiers"]["involved"] += int(dup.sum())

        fd = df.FlightDate
        P.add("Dates outside the file's year", fd.dt.year != year, df, key, "FlightDate not in the year named by the file.")
        P.add("Dates outside the stated period", (fd < STATED_START) | (fd > STATED_END), df, key,
              "FlightDate outside Kaggle's stated coverage, 2017-12-31 to 2022-09-30.")

        for c in HHMM:
            v = df[c]
            bad = v.notna() & ((v < 1) | (v > 2400) | (v % 100 >= 60))
            P.add(f"Impossible clock time in {c}", bad, df, key + [c],
                  "Value is not a valid hhmm time (must be 0001-2400 with minutes 00-59).")
        for c in ["CRSElapsedTime", "ActualElapsedTime", "AirTime"]:
            P.add(f"Zero or negative duration in {c}", df[c] <= 0, df, key + [c], "A flight time of 0 minutes or less is impossible.")
        for c in ["TaxiOut", "TaxiIn", "Distance"]:
            P.add(f"Zero or negative {c}", df[c] <= 0, df, key + [c], "Must be greater than 0.")

        both = df.ActualElapsedTime.notna() & df.AirTime.notna() & df.TaxiOut.notna() & df.TaxiIn.notna()
        P.add("ActualElapsedTime differs from TaxiOut + AirTime + TaxiIn",
              both & (df.ActualElapsedTime != df.TaxiOut + df.AirTime + df.TaxiIn), df,
              key + ["ActualElapsedTime", "TaxiOut", "AirTime", "TaxiIn"],
              "Gate-to-gate time should equal taxi out + air time + taxi in.")
        for d, d15, dm in [("ArrDelay", "ArrDel15", "ArrDelayMinutes"), ("DepDelay", "DepDel15", "DepDelayMinutes")]:
            ok = df[d].notna() & df[d15].notna()
            P.add(f"{d15} disagrees with {d}", ok & ((df[d15] == 1) != (df[d] >= 15)), df, key + [d, d15],
                  f"Dictionary: {d15} = 1 when the delay is 15 minutes or more.")
            ok = df[d].notna() & df[dm].notna()
            P.add(f"{dm} disagrees with {d}", ok & (df[dm] != df[d].clip(lower=0)), df, key + [d, dm],
                  f"Dictionary: {dm} is {d} with early times set to 0.")
            P.add(f"Implausible {d}: more than 24 hours late", df[d] > 1440, df, key + [d],
                  "Delay over 1,440 minutes. Possible but implausible; check before use.")
            P.add(f"Implausible {d}: more than 2 hours early", df[d] < -120, df, key + [d],
                  "A flight more than 120 minutes ahead of schedule is implausible.")
        P.add("Operated flight with no arrival result", ~df.Cancelled & ~df.Diverted & df.ArrDel15.isna(), df,
              key + ["Cancelled", "Diverted", "ArrTime", "ArrDelay", "ArrDel15"],
              "Not cancelled and not diverted, yet ArrDelay/ArrDel15 are blank.")
        P.add("Origin equals Dest", df.Origin.astype(str) == df.Dest.astype(str), df, key, "A nonstop flight cannot start and end at the same airport.")

        cal = pd.DataFrame({"Year": fd.dt.year, "Quarter": fd.dt.quarter, "Month": fd.dt.month,
                            "DayofMonth": fd.dt.day, "DayOfWeek": fd.dt.dayofweek + 1})
        for c in cal:
            P.add(f"{c} disagrees with FlightDate", df[c] != cal[c], df, key + [c],
                  "DayOfWeek checked as Monday = 1 ... Sunday = 7 (BTS Technical Directive 27, field F).")
        grp = np.minimum(np.floor(df.Distance / 250) + 1, 11)
        P.add("DistanceGroup disagrees with Distance", df.DistanceGroup != grp, df, key + ["Distance", "DistanceGroup"],
              "Dictionary: \"Distance Intervals, every 250 Miles\" (it does not say which group a boundary such as 500 "
              "miles falls in). Checked as floor(Distance / 250) + 1, top group 11, so 0-249 miles = 1, 250-499 = 2.")

        for c in ["Airline", "Operating_Airline", "OriginCityName", "OriginAirportID", "DestCityName", "DestAirportID",
                  "OriginState", "OriginStateName", "Origin", "Dest"]:
            cats.setdefault(c, []).append(df[["file", "row", c]].drop_duplicates(c))
        for a, b in [("Operating_Airline", "Airline"), ("OriginAirportID", "OriginCityName"), ("DestAirportID", "DestCityName"),
                     ("OriginState", "OriginStateName")]:
            cats.setdefault((a, b), []).append(df[["file", "row", a, b]].drop_duplicates([a, b]))
        del df
        print("checked", name, flush=True)

    # spelling: the same value written more than one way (case, spaces, punctuation)
    for c in ["Airline", "Operating_Airline", "OriginCityName", "DestCityName", "OriginState", "OriginStateName", "Origin", "Dest"]:
        u = pd.concat(cats[c]).astype({c: str}).drop_duplicates(c).reset_index(drop=True)
        norm = u[c].astype(str).str.casefold().str.replace(r"[^a-z0-9]", "", regex=True)
        clash = norm.duplicated(keep=False)
        P.add(f"{c}: same value spelled more than one way", clash, u.assign(_n=norm).sort_values(["_n", "file"]), [c],
              "Values that become identical after ignoring case, spaces and punctuation. Each example is the first row "
              "with that spelling; only as many rows are shown as there are spellings.",
              count=int(norm[clash].nunique()))
    # one code with more than one name (across all five files)
    for a, b in [("Operating_Airline", "Airline"), ("OriginAirportID", "OriginCityName"), ("DestAirportID", "DestCityName"),
                 ("OriginState", "OriginStateName")]:
        u = pd.concat(cats[(a, b)]).astype({a: str, b: str}).drop_duplicates([a, b]).reset_index(drop=True)
        multi = u[a].duplicated(keep=False)
        P.add(f"{a}: one code with more than one {b}", multi, u.sort_values([a, "file"]), [a, b],
              f"Count = codes that appear with two or more different {b} values.", count=int(u.loc[multi, a].nunique()))
        if a.endswith("AirportID"):
            continue  # one city with several airports (e.g. Chicago: O'Hare and Midway) is expected, not a problem
        multi = u[b].duplicated(keep=False)
        P.add(f"{b}: one name with more than one {a}", multi, u.sort_values([b, "file"]), [a, b],
              f"Count = names that appear with two or more different {a} values.", count=int(u.loc[multi, b].nunique()))


def check_columns(P, dic):
    first = pq.ParquetFile(RAW / FILES[2018])
    sample = first.read_row_group(0).slice(0, 3).to_pandas(ignore_metadata=True)
    sample.insert(0, "row", range(3))
    sample.insert(0, "file", FILES[2018])
    types = {y: {f.name: str(f.type) for f in pq.ParquetFile(RAW / n).schema_arrow} for y, n in FILES.items()}
    # columns stored as the wrong type, judged against the dictionary's own definition
    wrong = {
        "DepDel15": "an indicator \"(1=Yes)\" stored as a decimal number (0.0 / 1.0), not a yes/no value",
        "ArrDel15": "an indicator \"(1=Yes)\" stored as a decimal number (0.0 / 1.0), not a yes/no value",
        "DepartureDelayGroups": "interval codes stored as decimal numbers",
        "ArrivalDelayGroups": "interval codes stored as decimal numbers",
        "DivAirportLandings": "a count stored as a decimal number in some files and a whole number in others: "
                              + ", ".join(f"{y} {types[y]['DivAirportLandings']}" for y in FILES),
        "DepTime": "a clock time (hhmm) stored as a decimal number, while CRSDepTime is a whole number",
        "ArrTime": "a clock time (hhmm) stored as a decimal number, while CRSArrTime is a whole number",
        "WheelsOff": "a clock time (hhmm) stored as a decimal number",
        "WheelsOn": "a clock time (hhmm) stored as a decimal number",
        "CRSDepTime": "a clock time (hhmm) stored as a plain number, so 1259 -> 1300 looks like a gap of 41",
        "CRSArrTime": "a clock time (hhmm) stored as a plain number",
    }
    for c in ["DOT_ID_Marketing_Airline", "DOT_ID_Operating_Airline", "OriginAirportID", "OriginAirportSeqID",
              "OriginCityMarketID", "OriginStateFips", "OriginWac", "DestAirportID", "DestAirportSeqID",
              "DestCityMarketID", "DestStateFips", "DestWac", "DistanceGroup"]:
        wrong[c] = "an identification number or code stored as a number, so it can be averaged by mistake"
    for c, why in wrong.items():
        P.items[f"Wrong type: {c}"] = {"count": 1, "rows": [sample[["file", "row"] + KEY + [c]]], "cols": KEY + [c],
                                       "note": f"{c} ({types[2018][c]}): {why}. Dictionary: \"{dic.get(c, 'UNDOCUMENTED')}\"."}
    for c in [c for c in types[2018] if c not in dic]:
        P.items[f"Not in the data dictionary: {c}"] = {"count": 1, "rows": [sample[["file", "row"] + KEY + [c]]],
                                                       "cols": KEY + [c], "note": f"{c} appears in every file but not in readme.html."}
    dow = dic.get("DayOfWeek", "")
    P.items["Dictionary gives no coding: DayOfWeek"] = {
        "count": 1, "rows": [sample[["file", "row", "FlightDate", "DayOfWeek"]]], "cols": ["FlightDate", "DayOfWeek"],
        "note": f"readme.html says only \"{dow}\". The coding (Monday = 1 ... Sunday = 7) is in BTS Technical Directive 27, field F (data_provenance.md, B3)."}


def write(profile_lines, P, n_rows):
    now = datetime.now().astimezone()
    out = ["# Data Audit: Raw Data Before Cleaning", "",
           f"Written by scripts/03_audit_raw_data.py on {now:%Y-%m-%d %H:%M %z}. Report only; nothing is fixed here. "
           f"Files: the five yearly files in data/raw ({n_rows:,} rows in total). Dictionary: data/raw/readme.html.", "",
           "One row should be one scheduled flight on one date, identified by " + ", ".join(f"`{k}`" for k in KEY) + ".", "",
           "## Columns", "",
           "Missing counts blanks and NaN. Medians and means are over non-missing values. For dates the median is the middle date. "
           "Categorical (text and yes/no) columns show their three most common values.", "",
           "| File | Column | Type | Missing (%) | Distinct values | Minimum | Median | Mean | Maximum | Most common values (counts) | Data dictionary definition |",
           "|---|---|---|---|---|---|---|---|---|---|---|", *profile_lines, "",
           "## Problems found", "",
           "Counts are rows over all five files unless the note says otherwise. Example rows follow the table; `row` is the row's position in its file, counting from 0.", "",
           "| # | Problem | Count | Example rows |", "|---|---|---|---|"]
    numbered = list(P.items.items())
    for i, (title, it) in enumerate(numbered, 1):
        ex = f"see {i} below" if it["count"] else "none"
        count = (f"1 column (all {n_rows:,} rows)" if title.startswith(("Wrong type", "Not in the data dictionary", "Dictionary gives"))
                 else f"{it['count']:,}")
        out.append(f"| {i} | {title} | {count} | {ex} |")
    out += ["", "### Example rows", ""]
    for i, (title, it) in enumerate(numbered, 1):
        if not it["count"]:
            continue
        note = it["note"]
        if "involved" in it:
            note += f" Rows involved: {it['involved']:,}."
        out += [f"**{i}. {title}** ({it['count']:,}). {note}", ""]
        ex = pd.concat(it["rows"]).head(3)
        out.append("| " + " | ".join(ex.columns) + " |")
        out.append("|" + "---|" * len(ex.columns))
        for _, r in ex.iterrows():
            out.append("| " + " | ".join(fmt(v) for v in r.values) + " |")
        out.append("")
    OUT.write_text("\n".join(out) + "\n")


def monthly_2018_vs_2019():
    """Rows (flights) per calendar month in the 2018 and 2019 files, and 2018 as a share of 2019 (report only)."""
    n = {}
    for y in (2018, 2019):
        fd = pd.to_datetime(pq.read_table(RAW / FILES[y], columns=["FlightDate"]).column("FlightDate").to_pandas())
        n[y] = fd.dt.month.value_counts().sort_index()
    t = pd.DataFrame({"Month": range(1, 13), "Flights 2018": n[2018].reindex(range(1, 13)).values,
                      "Flights 2019": n[2019].reindex(range(1, 13)).values})
    t["2018 as % of 2019"] = (100 * t["Flights 2018"] / t["Flights 2019"]).round(1)
    out = ROOT / "output" / "tables" / "03_flights_per_month_2018_vs_2019.csv"
    t.to_csv(out, index=False)
    print(f"Wrote {out.relative_to(ROOT)}")
    print(t.to_string(index=False))


def main():
    monthly_2018_vs_2019()
    dic = dictionary()
    n_rows = sum(pq.ParquetFile(RAW / n).metadata.num_rows for n in FILES.values())
    lines = profile(dic)
    P = Problems()
    check_rows(P)
    check_columns(P, dic)
    write(lines, P, n_rows)
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(lines)} column profiles, {len(P.items)} problem checks")
    for title, it in P.items.items():
        print(f"  {it['count']:>10,}  {title}")


if __name__ == "__main__":
    main()
