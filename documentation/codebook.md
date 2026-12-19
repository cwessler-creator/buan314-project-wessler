# Codebook

| Name | Label | Type | Units | Allowed values | Missing | From (raw columns) | Transformation | Notes |
|---|---|---|---|---|---|---|---|---|
| flight_date | Flight date | date | day | 2018-01-01 to 2022-07-31 (raw); 2019-01-01 to 2022-07-31 in processed file | 0 | FlightDate | Renamed; timestamp to date (all values were midnight). Plan steps 1-2 | Dictionary: "Flight Date (yyyymmdd)". In data/processed/airport_days.parquet |
| airline_code | Operating airline code | category | | carrier codes | 0 | Operating_Airline | Renamed; to category. Plan steps 1-2 | Dictionary: "Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years." Flight level only; not in the processed file |
| flight_number | Flight number | text | | | 0 | Flight_Number_Operating_Airline | Renamed; number to text. Plan steps 1-2 | Dictionary: "Flight Number". Flight level only |
| origin | Origin airport | category | | 74 airport codes in the processed file | 0 | Origin | Renamed; to category. Plan steps 1-2 | Dictionary: "Origin Airport". In the processed file |
| dest | Destination airport | category | | airport codes | 0 | Dest | Renamed; to category. Plan steps 1-2 | Dictionary: "Destination Airport". Flight level only |
| sched_dep_hhmm | Scheduled departure time | whole number | local time, hhmm | 1-2359 | 0 | CRSDepTime | Renamed only. Plan step 1 | Dictionary: "CRS Departure Time (local time: hhmm)". Flight level only |
| arr_delay_min | Arrival delay | decimal | minutes | early arrivals negative | blank when cancelled, diverted, or 569 operated flights | ArrDelay | Renamed only. Plan step 1 | Dictionary: "Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers." Flight level only |
| arr_late15 | Arrived 15 or more minutes late | whole number | | 1 = yes, 0 = no | 846,183 of 29,193,782 blank | ArrDel15 | Renamed; decimal 0.0/1.0 to whole number, blanks kept. Plan steps 1-2 | Dictionary: "Arrival Delay Indicator, 15 Minutes or More (1=Yes)". Flight level only |
| cancelled | Cancelled | yes/no | | True, False | 0 | Cancelled | Renamed only. Plan step 1 | Dictionary: "Cancelled Flight Indicator (1=Yes)". Flight level only |
| diverted | Diverted | yes/no | | True, False | 0 | Diverted | Renamed only. Plan step 1 | Dictionary: "Diverted Flight Indicator (1=Yes)". Flight level only |
| year | Year of flight_date | whole number | | 2019, 2021, 2022 | 0 | FlightDate | Year of flight_date. Plan step 19 | Processed file |
| month | Month of flight_date | whole number | | 1-12 | 0 | FlightDate | Month of flight_date. Plan step 19 | Processed file |
| year_month | Year and month | text | | 2019-01 to 2022-07 | 0 | FlightDate | flight_date as yyyy-mm. Plan step 20 | Processed file |
| day_of_week | Day of week | whole number | | 1 = Monday ... 7 = Sunday | 0 | FlightDate | From flight_date. Plan step 19 | Coding follows BTS Technical Directive 27, field F ("Monday = 1...Sunday = 7"); readme.html gives none. Processed file |
| flights_scheduled | Scheduled departures that day | whole number | flights | 23-1,268 | 0 | all rows | Count of flights per origin and flight_date, cancelled and diverted included. Plan steps 12, 21 | A stand-in for the schedule known the day before (counts come from reports filed afterward). Processed file |
| n_cancelled | Cancelled departures | whole number | flights | 0 or more | 0 | Cancelled | Count of cancelled per airport-day. Plan step 12 | Processed file |
| n_diverted | Diverted departures | whole number | flights | 0 or more | 0 | Diverted | Count of diverted per airport-day. Plan step 12 | Processed file |
| n_with_result | Departures with an arrival result | whole number | flights | 0 or more | 0 | ArrDel15 | Count of non-blank arr_late15 per airport-day. Plan step 12 | Denominator of share_late and mean_delay. Processed file |
| n_late | Departures arriving 15+ minutes late | whole number | flights | 0 or more | 0 | ArrDel15 | Sum of arr_late15 per airport-day. Plan step 12 | Processed file |
| share_late | Share of operated departures arriving 15+ minutes late | decimal | proportion (0-1); x 100 for % | 0-1 | 13 of 58,534 (no arrival result that day) | ArrDel15 | n_late / n_with_result. Plan step 13 | Outcome. Processed file |
| mean_delay | Average arrival delay | decimal | minutes | early arrivals negative | 13 of 58,534 | ArrDelay | Mean of arr_delay_min over departures with a result. Plan step 14 | Outcome. Includes 376 in-scope delays over 1,440 minutes (plan step 9). Processed file |
| bad_day | Bad day | whole number | | 1 = share_late 0.30 or more, 0 = otherwise | 13 of 58,534 | ArrDel15 | From share_late, cutoff 0.30. Plan step 15 | Outcome (yes/no). 8,931 of 58,521 are 1. Analyst's reason in wrangling_log.md. Processed file |
| cancel_share | Share of scheduled departures cancelled | decimal | proportion (0-1) | 0-1 | 0 | Cancelled | n_cancelled / flights_scheduled. Plan step 15 | Built for cancel_share_lag2. Processed file |
| share_late_7d_lag2 | 7-day average share late, ending 2 days before | decimal | proportion (0-1) | 0-1 | 67 of 58,534 (65 with a target) | ArrDel15 | Mean of share_late over the 7 calendar days from 8 to 2 days before; all 7 required. Plan step 16 | Predictor. Uses days before the period (e.g. December 2018, May 2021). Processed file |
| share_late_lag2 | Share late 2 days before | decimal | proportion (0-1) | 0-1 | 13 of 58,534 | ArrDel15 | share_late 2 calendar days before. Plan step 16 | Predictor. Processed file |
| mean_delay_lag2 | Average delay 2 days before | decimal | minutes | | 13 of 58,534 | ArrDelay | mean_delay 2 calendar days before. Plan step 16 | Predictor. Processed file |
| cancel_share_lag2 | Cancellation share 2 days before | decimal | proportion (0-1) | 0-1 | 0 | Cancelled | cancel_share 2 calendar days before. Plan step 16 | Predictor. Processed file |
