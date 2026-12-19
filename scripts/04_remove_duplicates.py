"""Step 04: keep one copy of each duplicated flight.

Approved by the analyst on 2026-12-18 ("Keep the flown copy").
- A duplicate is two or more rows with the same FlightDate, Operating_Airline,
  Flight_Number_Operating_Airline, Origin, Dest and CRSDepTime (7 in the 2018 data, see data_audit.md).
- Rule: keep the copy that flew, meaning it has an arrival result (ArrDel15 not blank). If both copies
  flew, or neither did, keep the first in file order. All other rows are untouched.
- Reads data/processed/flights_2018_2022.parquet (from step 02), writes
  data/processed/flights_2018_2022_dedup.parquet and lists the kept and removed rows in
  output/tables/04_duplicates_kept_and_removed.csv.
- Stops without saving if the result is not rows before minus the number of extra copies.

Run from the project folder:  python3 scripts/04_remove_duplicates.py
"""
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
IN = ROOT / "data" / "processed" / "flights_2018_2022.parquet"
OUT = ROOT / "data" / "processed" / "flights_2018_2022_dedup.parquet"
LIST = ROOT / "output" / "tables" / "04_duplicates_kept_and_removed.csv"
KEY = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline", "Origin", "Dest", "CRSDepTime"]


def main():
    table = pq.read_table(IN)
    df = table.to_pandas()
    before = len(df)
    df["row_in_step02_file"] = range(before)

    dup = df[df.duplicated(KEY, keep=False)].copy()
    extra = int(df.duplicated(KEY).sum())
    dup["flew"] = dup.ArrDel15.notna()
    # flown copy first, then file order; the first row of each flight is kept
    dup = dup.sort_values(KEY + ["flew", "row_in_step02_file"], ascending=[True] * len(KEY) + [False, True])
    dup["decision"] = "removed"
    dup.loc[~dup.duplicated(KEY), "decision"] = "kept"
    removed = dup.loc[dup.decision == "removed", "row_in_step02_file"]

    out = df.drop(index=removed.index).drop(columns="row_in_step02_file")
    after, expected = len(out), before - extra
    print(f"{'':34}{'rows':>14}")
    print(f"{'Before (step 02 file)':34}{before:>14,}")
    print(f"{'Extra copies of duplicated flights':34}{extra:>14,}")
    print(f"{'Expected (before - extra)':34}{expected:>14,}")
    print(f"{'After':34}{after:>14,}")
    if after != expected or out.duplicated(KEY).any():
        sys.exit("STOP: counts do not match or duplicates remain; nothing was saved.")

    pq.write_table(pa.Table.from_pandas(out, schema=table.schema, preserve_index=False), OUT)
    LIST.parent.mkdir(parents=True, exist_ok=True)
    dup.drop(columns="flew").to_csv(LIST, index=False)
    print(f"Remaining duplicated identifiers: {int(out.duplicated(KEY).sum())}")
    print(f"Wrote {OUT.relative_to(ROOT)} and {LIST.relative_to(ROOT)}")
    print(dup[["row_in_step02_file"] + KEY + ["ArrDelay", "ArrDel15", "Cancelled", "Diverted", "decision"]].to_string(index=False))


if __name__ == "__main__":
    main()
