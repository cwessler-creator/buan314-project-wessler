# Wrangling Log

| Step | What changed | Why | Rows before | Rows after | Script |
|---|---|---|---|---|---|
| 2 | Appended the 2019-2022 flights (B) to the 2018 flights (A), keeping 10 columns: FlightDate, Operating_Airline, Flight_Number_Operating_Airline, Origin, Dest, CRSDepTime, ArrDelay, ArrDel15, Cancelled, Diverted. Values unchanged; columns 62 -> 10; the 7 duplicated flight identifiers in 2018 kept. Output: data/processed/flights_2018_2022.parquet. | Put all five years in one table (append approved by the analyst 2026-12-18; the 10 columns chosen by the analyst). No identifier appears in both A and B, so no rows are matched or multiplied. | 5,689,512 (A) + 23,504,270 (B) = 29,193,782 | 29,193,782 | scripts/02_append_flights.py |
