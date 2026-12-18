"""Step 02: append the 2019-2022 flights (B) to the 2018 flights (A) in one table.

Approved by the analyst on 2026-12-18 (append, not a join).
- Keeps 10 columns, chosen by the analyst: FlightDate, Operating_Airline,
  Flight_Number_Operating_Airline, Origin, Dest, CRSDepTime, ArrDelay, ArrDel15,
  Cancelled, Diverted. Values are copied unchanged.
- Rows are stacked in file order: 2018, then 2019, 2020, 2021, 2022. No row is dropped,
  matched or changed (the 7 duplicated flight identifiers in 2018 are kept).
- Reads data/raw (never changes it); writes data/processed/flights_2018_2022.parquet.
- Stops if the result does not have exactly rows(A) + rows(B) rows.

Run from the project folder:  python3 scripts/02_append_flights.py
"""
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed" / "flights_2018_2022.parquet"
COLS = ["FlightDate", "Operating_Airline", "Flight_Number_Operating_Airline", "Origin", "Dest",
        "CRSDepTime", "ArrDelay", "ArrDel15", "Cancelled", "Diverted"]
A = ["Combined_Flights_2018.parquet"]
B = [f"Combined_Flights_{y}.parquet" for y in range(2019, 2023)]


def main():
    rows = {f: pq.ParquetFile(RAW / f).metadata.num_rows for f in A + B}
    rows_a, rows_b = sum(rows[f] for f in A), sum(rows[f] for f in B)
    expected = rows_a + rows_b

    schema = pq.ParquetFile(RAW / A[0]).schema_arrow
    schema = pa.schema([schema.field(c) for c in COLS])  # the 10 columns, in this order
    OUT.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    with pq.ParquetWriter(OUT, schema) as writer:  # one file at a time, to stay within memory
        for f in A + B:
            table = pq.read_table(RAW / f, columns=COLS).select(COLS)
            if not table.schema.equals(schema):
                OUT.unlink(missing_ok=True)
                sys.exit(f"STOP: {f} has different column types; nothing was written.")
            writer.write_table(table)
            written += table.num_rows
            print(f"appended {f}: {table.num_rows:,} rows")

    meta = pq.ParquetFile(OUT).metadata
    after = meta.num_rows
    print()
    print(f"{'':28}{'rows':>14}")
    print(f"{'A (2018)':28}{rows_a:>14,}")
    print(f"{'B (2019-2022)':28}{rows_b:>14,}")
    print(f"{'Expected (A + B)':28}{expected:>14,}")
    print(f"{'After append (file on disk)':28}{after:>14,}")
    print(f"Columns: {meta.num_columns} -> {', '.join(COLS)}")
    if after != expected or written != expected:
        OUT.unlink(missing_ok=True)
        sys.exit("STOP: row count does not match the expected count; the output was deleted.")
    print(f"Wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
