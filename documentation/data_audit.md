# Data Audit: Raw Data Before Cleaning

Written by scripts/03_audit_raw_data.py on 2026-12-19 15:02 -0700. Report only; nothing is fixed here. Files: the five yearly files in data/raw (29,193,782 rows in total). Dictionary: data/raw/readme.html.

One row should be one scheduled flight on one date, identified by `FlightDate`, `Operating_Airline`, `Flight_Number_Operating_Airline`, `Origin`, `Dest`, `CRSDepTime`.

## Columns

Missing counts blanks and NaN. Medians and means are over non-missing values. For dates the median is the middle date. Categorical (text and yes/no) columns show their three most common values.

| File | Column | Type | Missing (%) | Distinct values | Minimum | Median | Mean | Maximum | Most common values (counts) | Data dictionary definition |
|---|---|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | FlightDate | timestamp[us] | 0.00 | 365 | 2018-01-01 | 2018-08-16 |  | 2018-12-31 |  | Flight Date (yyyymmdd) |
| Combined_Flights_2018.parquet | Airline | string | 0.00 | 28 |  |  |  |  | Southwest Airlines Co. (1,352,552); United Air Lines Inc. (621,565); SkyWest Airlines Inc. (531,792) | UNDOCUMENTED |
| Combined_Flights_2018.parquet | Origin | string | 0.00 | 370 |  |  |  |  | ORD (289,451); DEN (251,899); ATL (223,810) | Origin Airport |
| Combined_Flights_2018.parquet | Dest | string | 0.00 | 370 |  |  |  |  | ORD (289,405); DEN (251,925); ATL (223,860) | Destination Airport |
| Combined_Flights_2018.parquet | Cancelled | bool | 0.00 | 2 |  |  |  |  | False (5,601,139); True (88,373) | Cancelled Flight Indicator (1=Yes) |
| Combined_Flights_2018.parquet | Diverted | bool | 0.00 | 2 |  |  |  |  | False (5,675,557); True (13,955) | Diverted Flight Indicator (1=Yes) |
| Combined_Flights_2018.parquet | CRSDepTime | int64 | 0.00 | 1,366 | 1.00 | 1,323.00 | 1,330.34 | 2,359.00 |  | CRS Departure Time (local time: hhmm) |
| Combined_Flights_2018.parquet | DepTime | double | 1.50 | 1,440 | 1.00 | 1,327.00 | 1,334.47 | 2,400.00 |  | Actual Departure Time (local time: hhmm) |
| Combined_Flights_2018.parquet | DepDelayMinutes | double | 1.52 | 1,406 | 0.00 | 0.00 | 13.46 | 2,625.00 |  | Difference in minutes between scheduled and actual departure time. Early departures set to 0. |
| Combined_Flights_2018.parquet | DepDelay | double | 1.52 | 1,528 | -1,280.00 | -2.00 | 10.15 | 2,625.00 |  | Difference in minutes between scheduled and actual departure time. Early departures show negative numbers. |
| Combined_Flights_2018.parquet | ArrTime | double | 1.59 | 1,440 | 1.00 | 1,503.00 | 1,462.64 | 2,400.00 |  | Actual Arrival Time (local time: hhmm) |
| Combined_Flights_2018.parquet | ArrDelayMinutes | double | 1.81 | 1,399 | 0.00 | 0.00 | 13.68 | 2,635.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals set to 0. |
| Combined_Flights_2018.parquet | AirTime | double | 1.92 | 678 | -1,244.00 | 92.00 | 110.17 | 696.00 |  | Flight Time, in Minutes |
| Combined_Flights_2018.parquet | CRSElapsedTime | double | 0.00 | 623 | -99.00 | 120.00 | 138.91 | 1,645.00 |  | CRS Elapsed Time of Flight, in Minutes |
| Combined_Flights_2018.parquet | ActualElapsedTime | double | 1.80 | 712 | -1,228.00 | 117.00 | 134.44 | 757.00 |  | Elapsed Time of Flight, in Minutes |
| Combined_Flights_2018.parquet | Distance | double | 0.00 | 1,557 | 16.00 | 628.00 | 787.80 | 4,983.00 |  | Distance between airports (miles) |
| Combined_Flights_2018.parquet | Year | int64 | 0.00 | 1 | 2,018.00 | 2,018.00 | 2,018.00 | 2,018.00 |  | Year |
| Combined_Flights_2018.parquet | Quarter | int64 | 0.00 | 4 | 1.00 | 3.00 | 2.77 | 4.00 |  | Quarter (1-4) |
| Combined_Flights_2018.parquet | Month | int64 | 0.00 | 12 | 1.00 | 8.00 | 7.29 | 12.00 |  | Month |
| Combined_Flights_2018.parquet | DayofMonth | int64 | 0.00 | 31 | 1.00 | 16.00 | 15.78 | 31.00 |  | Day of Month |
| Combined_Flights_2018.parquet | DayOfWeek | int64 | 0.00 | 7 | 1.00 | 4.00 | 3.94 | 7.00 |  | Day of Week |
| Combined_Flights_2018.parquet | Marketing_Airline_Network | string | 0.00 | 11 |  |  |  |  | UA (1,525,263); WN (1,352,552); AA (856,113) | Unique Marketing Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2018.parquet | Operated_or_Branded_Code_Share_Partners | string | 0.00 | 16 |  |  |  |  | WN (1,352,552); UA_CODESHARE (903,698); UA (621,565) | Reporting Carrier Operated or Branded Code Share Partners |
| Combined_Flights_2018.parquet | DOT_ID_Marketing_Airline | int64 | 0.00 | 11 | 19,393.00 | 19,805.00 | 19,834.25 | 21,171.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2018.parquet | IATA_Code_Marketing_Airline | string | 0.00 | 11 |  |  |  |  | UA (1,525,263); WN (1,352,552); AA (856,113) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2018.parquet | Flight_Number_Marketing_Airline | int64 | 0.00 | 7,151 | 1.00 | 2,127.00 | 2,638.92 | 9,385.00 |  | Flight Number |
| Combined_Flights_2018.parquet | Operating_Airline | string | 0.00 | 28 |  |  |  |  | WN (1,352,552); UA (621,565); OO (531,792) | Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2018.parquet | DOT_ID_Operating_Airline | int64 | 0.00 | 28 | 19,393.00 | 19,977.00 | 19,981.61 | 21,171.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2018.parquet | IATA_Code_Operating_Airline | string | 0.00 | 28 |  |  |  |  | WN (1,352,552); UA (621,565); OO (531,792) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2018.parquet | Tail_Number | string | 0.36 | 6,093 |  |  |  |  | N491HA (3,810); N495HA (3,695); N494HA (3,692) | Tail Number |
| Combined_Flights_2018.parquet | Flight_Number_Operating_Airline | int64 | 0.00 | 7,173 | 1.00 | 2,127.00 | 2,638.85 | 9,385.00 |  | Flight Number |
| Combined_Flights_2018.parquet | OriginAirportID | int64 | 0.00 | 370 | 10,135.00 | 12,889.00 | 12,715.78 | 16,218.00 |  | Origin Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2018.parquet | OriginAirportSeqID | int64 | 0.00 | 386 | 1,013,505 | 1,288,903 | 1,271,582 | 1,621,802 |  | Origin Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2018.parquet | OriginCityMarketID | int64 | 0.00 | 346 | 30,070.00 | 31,454.00 | 31,776.50 | 36,133.00 |  | Origin Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2018.parquet | OriginCityName | string | 0.00 | 364 |  |  |  |  | Chicago, IL (374,443); Denver, CO (251,899); Atlanta, GA (223,810) | Origin Airport, City Name |
| Combined_Flights_2018.parquet | OriginState | string | 0.00 | 52 |  |  |  |  | CA (704,844); TX (558,129); FL (427,362) | Origin Airport, State Code |
| Combined_Flights_2018.parquet | OriginStateFips | int64 | 0.00 | 52 | 1.00 | 25.00 | 26.66 | 78.00 |  | Origin Airport, State Fips |
| Combined_Flights_2018.parquet | OriginStateName | string | 0.00 | 52 |  |  |  |  | California (704,844); Texas (558,129); Florida (427,362) | Origin Airport, State Name |
| Combined_Flights_2018.parquet | OriginWac | int64 | 0.00 | 52 | 1.00 | 45.00 | 55.21 | 93.00 |  | Origin Airport, World Area Code |
| Combined_Flights_2018.parquet | DestAirportID | int64 | 0.00 | 370 | 10,135.00 | 12,889.00 | 12,715.75 | 16,218.00 |  | Destination Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2018.parquet | DestAirportSeqID | int64 | 0.00 | 386 | 1,013,505 | 1,288,903 | 1,271,579 | 1,621,802 |  | Destination Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2018.parquet | DestCityMarketID | int64 | 0.00 | 346 | 30,070.00 | 31,454.00 | 31,776.48 | 36,133.00 |  | Destination Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2018.parquet | DestCityName | string | 0.00 | 364 |  |  |  |  | Chicago, IL (374,387); Denver, CO (251,925); Atlanta, GA (223,860) | Destination Airport, City Name |
| Combined_Flights_2018.parquet | DestState | string | 0.00 | 52 |  |  |  |  | CA (704,887); TX (558,100); FL (427,425) | Destination Airport, State Code |
| Combined_Flights_2018.parquet | DestStateFips | int64 | 0.00 | 52 | 1.00 | 25.00 | 26.66 | 78.00 |  | Destination Airport, State Fips |
| Combined_Flights_2018.parquet | DestStateName | string | 0.00 | 52 |  |  |  |  | California (704,887); Texas (558,100); Florida (427,425) | Destination Airport, State Name |
| Combined_Flights_2018.parquet | DestWac | int64 | 0.00 | 52 | 1.00 | 45.00 | 55.21 | 93.00 |  | Destination Airport, World Area Code |
| Combined_Flights_2018.parquet | DepDel15 | double | 1.52 | 2 | 0.00 | 0.00 | 0.19 | 1.00 |  | Departure Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2018.parquet | DepartureDelayGroups | double | 1.52 | 15 | -2.00 | -1.00 | 0.06 | 12.00 |  | Departure Delay intervals, every (15 minutes from 180) |
| Combined_Flights_2018.parquet | DepTimeBlk | string | 0.00 | 19 |  |  |  |  | 0600-0659 (407,886); 0700-0759 (385,375); 1700-1759 (380,583) | CRS Departure Time Block, Hourly Intervals |
| Combined_Flights_2018.parquet | TaxiOut | double | 1.66 | 181 | 0.00 | 14.00 | 17.04 | 1,394.00 |  | Taxi Out Time, in Minutes |
| Combined_Flights_2018.parquet | WheelsOff | double | 1.66 | 1,440 | 1.00 | 1,341.00 | 1,357.92 | 2,400.00 |  | Wheels Off Time (local time: hhmm) |
| Combined_Flights_2018.parquet | WheelsOn | double | 1.71 | 1,440 | 1.00 | 1,500.00 | 1,458.45 | 2,400.00 |  | Wheels On Time (local time: hhmm) |
| Combined_Flights_2018.parquet | TaxiIn | double | 1.71 | 202 | 0.00 | 6.00 | 7.36 | 259.00 |  | Taxi In Time, in Minutes |
| Combined_Flights_2018.parquet | CRSArrTime | int64 | 0.00 | 1,430 | 1.00 | 1,512.00 | 1,482.25 | 2,400.00 |  | CRS Arrival Time (local time: hhmm) |
| Combined_Flights_2018.parquet | ArrDelay | double | 1.81 | 1,561 | -1,290.00 | -6.00 | 5.42 | 2,635.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers. |
| Combined_Flights_2018.parquet | ArrDel15 | double | 1.81 | 2 | 0.00 | 0.00 | 0.19 | 1.00 |  | Arrival Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2018.parquet | ArrivalDelayGroups | double | 1.81 | 15 | -2.00 | -1.00 | -0.16 | 12.00 |  | Arrival Delay intervals, every (15-minutes from 180) |
| Combined_Flights_2018.parquet | ArrTimeBlk | string | 0.00 | 19 |  |  |  |  | 1600-1659 (363,410); 1800-1859 (359,326); 1000-1059 (349,969) | CRS Arrival Time Block, Hourly Intervals |
| Combined_Flights_2018.parquet | DistanceGroup | int64 | 0.00 | 11 | 1.00 | 3.00 | 3.63 | 11.00 |  | Distance Intervals, every 250 Miles, for Flight Segment |
| Combined_Flights_2018.parquet | DivAirportLandings | double | 0.00 | 4 | 0.00 | 0.00 | 0.00 | 9.00 |  | Number of Diverted Airport Landings |
| Combined_Flights_2018.parquet | __index_level_0__ | int64 | 0.00 | 670,090 | 0.00 | 237,062.50 | 257,656.41 | 670,089.00 |  | UNDOCUMENTED |
| Combined_Flights_2019.parquet | FlightDate | timestamp[us] | 0.00 | 365 | 2019-01-01 | 2019-07-04 |  | 2019-12-31 |  | Flight Date (yyyymmdd) |
| Combined_Flights_2019.parquet | Airline | string | 0.00 | 26 |  |  |  |  | Southwest Airlines Co. (1,363,946); Delta Air Lines Inc. (991,986); American Airlines Inc. (946,776) | UNDOCUMENTED |
| Combined_Flights_2019.parquet | Origin | string | 0.00 | 373 |  |  |  |  | ORD (401,576); ATL (395,652); DFW (304,809) | Origin Airport |
| Combined_Flights_2019.parquet | Dest | string | 0.00 | 373 |  |  |  |  | ORD (401,538); ATL (395,670); DFW (304,811) | Destination Airport |
| Combined_Flights_2019.parquet | Cancelled | bool | 0.00 | 2 |  |  |  |  | False (7,938,055); True (153,629) | Cancelled Flight Indicator (1=Yes) |
| Combined_Flights_2019.parquet | Diverted | bool | 0.00 | 2 |  |  |  |  | False (8,070,893); True (20,791) | Diverted Flight Indicator (1=Yes) |
| Combined_Flights_2019.parquet | CRSDepTime | int64 | 0.00 | 1,379 | 1.00 | 1,322.00 | 1,330.29 | 2,359.00 |  | CRS Departure Time (local time: hhmm) |
| Combined_Flights_2019.parquet | DepTime | double | 1.83 | 1,440 | 1.00 | 1,327.00 | 1,334.86 | 2,400.00 |  | Actual Departure Time (local time: hhmm) |
| Combined_Flights_2019.parquet | DepDelayMinutes | double | 1.83 | 1,550 | 0.00 | 0.00 | 14.29 | 2,976.00 |  | Difference in minutes between scheduled and actual departure time. Early departures set to 0. |
| Combined_Flights_2019.parquet | DepDelay | double | 1.83 | 1,611 | -87.00 | -2.00 | 11.01 | 2,976.00 |  | Difference in minutes between scheduled and actual departure time. Early departures show negative numbers. |
| Combined_Flights_2019.parquet | ArrTime | double | 1.94 | 1,440 | 1.00 | 1,502.00 | 1,462.58 | 2,400.00 |  | Actual Arrival Time (local time: hhmm) |
| Combined_Flights_2019.parquet | ArrDelayMinutes | double | 2.16 | 1,546 | 0.00 | 0.00 | 14.42 | 2,973.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals set to 0. |
| Combined_Flights_2019.parquet | AirTime | double | 2.16 | 686 | 4.00 | 89.00 | 107.94 | 1,557.00 |  | Flight Time, in Minutes |
| Combined_Flights_2019.parquet | CRSElapsedTime | double | 0.00 | 585 | -143.00 | 120.00 | 138.26 | 1,509.00 |  | CRS Elapsed Time of Flight, in Minutes |
| Combined_Flights_2019.parquet | ActualElapsedTime | double | 2.16 | 711 | 15.00 | 115.00 | 133.24 | 1,604.00 |  | Elapsed Time of Flight, in Minutes |
| Combined_Flights_2019.parquet | Distance | double | 0.00 | 1,586 | 31.00 | 605.00 | 768.16 | 5,095.00 |  | Distance between airports (miles) |
| Combined_Flights_2019.parquet | Year | int64 | 0.00 | 1 | 2,019.00 | 2,019.00 | 2,019.00 | 2,019.00 |  | Year |
| Combined_Flights_2019.parquet | Quarter | int64 | 0.00 | 4 | 1.00 | 3.00 | 2.52 | 4.00 |  | Quarter (1-4) |
| Combined_Flights_2019.parquet | Month | int64 | 0.00 | 12 | 1.00 | 7.00 | 6.57 | 12.00 |  | Month |
| Combined_Flights_2019.parquet | DayofMonth | int64 | 0.00 | 31 | 1.00 | 16.00 | 15.73 | 31.00 |  | Day of Month |
| Combined_Flights_2019.parquet | DayOfWeek | int64 | 0.00 | 7 | 1.00 | 4.00 | 3.94 | 7.00 |  | Day of Week |
| Combined_Flights_2019.parquet | Marketing_Airline_Network | string | 0.00 | 10 |  |  |  |  | AA (2,111,039); DL (1,766,033); UA (1,571,404) | Unique Marketing Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2019.parquet | Operated_or_Branded_Code_Share_Partners | string | 0.00 | 15 |  |  |  |  | WN (1,363,946); AA_CODESHARE (1,164,263); DL (991,986) | Reporting Carrier Operated or Branded Code Share Partners |
| Combined_Flights_2019.parquet | DOT_ID_Marketing_Airline | int64 | 0.00 | 10 | 19,393.00 | 19,805.00 | 19,826.78 | 20,436.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2019.parquet | IATA_Code_Marketing_Airline | string | 0.00 | 10 |  |  |  |  | AA (2,111,039); DL (1,766,033); UA (1,571,404) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2019.parquet | Flight_Number_Marketing_Airline | int64 | 0.00 | 7,130 | 1.00 | 2,316.00 | 2,712.91 | 9,401.00 |  | Flight Number |
| Combined_Flights_2019.parquet | Operating_Airline | string | 0.00 | 26 |  |  |  |  | WN (1,363,946); DL (991,986); AA (946,776) | Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2019.parquet | DOT_ID_Operating_Airline | int64 | 0.00 | 26 | 19,393.00 | 19,977.00 | 20,014.47 | 21,167.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2019.parquet | IATA_Code_Operating_Airline | string | 0.00 | 26 |  |  |  |  | WN (1,363,946); DL (991,986); AA (946,776) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2019.parquet | Tail_Number | string | 0.35 | 6,287 |  |  |  |  | N485HA (3,697); N492HA (3,608); N481HA (3,596) | Tail Number |
| Combined_Flights_2019.parquet | Flight_Number_Operating_Airline | int64 | 0.00 | 7,142 | 1.00 | 2,316.00 | 2,712.86 | 9,401.00 |  | Flight Number |
| Combined_Flights_2019.parquet | OriginAirportID | int64 | 0.00 | 373 | 10,135.00 | 12,889.00 | 12,679.39 | 16,869.00 |  | Origin Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2019.parquet | OriginAirportSeqID | int64 | 0.00 | 413 | 1,013,505 | 1,288,903 | 1,267,942 | 1,686,901 |  | Origin Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2019.parquet | OriginCityMarketID | int64 | 0.00 | 347 | 30,070.00 | 31,453.00 | 31,771.08 | 36,101.00 |  | Origin Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2019.parquet | OriginCityName | string | 0.00 | 365 |  |  |  |  | Chicago, IL (485,800); Atlanta, GA (395,652); Dallas/Fort Worth, TX (304,809) | Origin Airport, City Name |
| Combined_Flights_2019.parquet | OriginState | string | 0.00 | 52 |  |  |  |  | CA (877,540); TX (811,174); FL (588,177) | Origin Airport, State Code |
| Combined_Flights_2019.parquet | OriginStateFips | int64 | 0.00 | 52 | 1.00 | 26.00 | 27.44 | 78.00 |  | Origin Airport, State Fips |
| Combined_Flights_2019.parquet | OriginStateName | string | 0.00 | 52 |  |  |  |  | California (877,540); Texas (811,174); Florida (588,177) | Origin Airport, State Name |
| Combined_Flights_2019.parquet | OriginWac | int64 | 0.00 | 52 | 1.00 | 44.00 | 54.29 | 93.00 |  | Origin Airport, World Area Code |
| Combined_Flights_2019.parquet | DestAirportID | int64 | 0.00 | 373 | 10,135.00 | 12,889.00 | 12,679.33 | 16,869.00 |  | Destination Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2019.parquet | DestAirportSeqID | int64 | 0.00 | 413 | 1,013,505 | 1,288,903 | 1,267,936 | 1,686,901 |  | Destination Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2019.parquet | DestCityMarketID | int64 | 0.00 | 347 | 30,070.00 | 31,453.00 | 31,771.05 | 36,101.00 |  | Destination Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2019.parquet | DestCityName | string | 0.00 | 365 |  |  |  |  | Chicago, IL (485,760); Atlanta, GA (395,670); Dallas/Fort Worth, TX (304,811) | Destination Airport, City Name |
| Combined_Flights_2019.parquet | DestState | string | 0.00 | 52 |  |  |  |  | CA (877,544); TX (811,223); FL (588,196) | Destination Airport, State Code |
| Combined_Flights_2019.parquet | DestStateFips | int64 | 0.00 | 52 | 1.00 | 26.00 | 27.44 | 78.00 |  | Destination Airport, State Fips |
| Combined_Flights_2019.parquet | DestStateName | string | 0.00 | 52 |  |  |  |  | California (877,544); Texas (811,223); Florida (588,196) | Destination Airport, State Name |
| Combined_Flights_2019.parquet | DestWac | int64 | 0.00 | 52 | 1.00 | 44.00 | 54.29 | 93.00 |  | Destination Airport, World Area Code |
| Combined_Flights_2019.parquet | DepDel15 | double | 1.83 | 2 | 0.00 | 0.00 | 0.19 | 1.00 |  | Departure Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2019.parquet | DepartureDelayGroups | double | 1.83 | 15 | -2.00 | -1.00 | 0.08 | 12.00 |  | Departure Delay intervals, every (15 minutes from 180) |
| Combined_Flights_2019.parquet | DepTimeBlk | string | 0.00 | 19 |  |  |  |  | 0600-0659 (597,572); 0700-0759 (543,575); 0800-0859 (530,186) | CRS Departure Time Block, Hourly Intervals |
| Combined_Flights_2019.parquet | TaxiOut | double | 1.88 | 189 | 0.00 | 15.00 | 17.55 | 249.00 |  | Taxi Out Time, in Minutes |
| Combined_Flights_2019.parquet | WheelsOff | double | 1.88 | 1,440 | 1.00 | 1,341.00 | 1,359.12 | 2,400.00 |  | Wheels Off Time (local time: hhmm) |
| Combined_Flights_2019.parquet | WheelsOn | double | 1.94 | 1,440 | 1.00 | 1,458.00 | 1,458.34 | 2,400.00 |  | Wheels On Time (local time: hhmm) |
| Combined_Flights_2019.parquet | TaxiIn | double | 1.94 | 217 | 0.00 | 6.00 | 7.77 | 316.00 |  | Taxi In Time, in Minutes |
| Combined_Flights_2019.parquet | CRSArrTime | int64 | 0.00 | 1,436 | 1.00 | 1,513.00 | 1,484.76 | 2,400.00 |  | CRS Arrival Time (local time: hhmm) |
| Combined_Flights_2019.parquet | ArrDelay | double | 2.16 | 1,640 | -99.00 | -6.00 | 5.67 | 2,973.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers. |
| Combined_Flights_2019.parquet | ArrDel15 | double | 2.16 | 2 | 0.00 | 0.00 | 0.19 | 1.00 |  | Arrival Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2019.parquet | ArrivalDelayGroups | double | 2.16 | 15 | -2.00 | -1.00 | -0.17 | 12.00 |  | Arrival Delay intervals, every (15-minutes from 180) |
| Combined_Flights_2019.parquet | ArrTimeBlk | string | 0.00 | 19 |  |  |  |  | 1600-1659 (505,940); 1900-1959 (503,781); 1100-1159 (501,241) | CRS Arrival Time Block, Hourly Intervals |
| Combined_Flights_2019.parquet | DistanceGroup | int64 | 0.00 | 11 | 1.00 | 3.00 | 3.55 | 11.00 |  | Distance Intervals, every 250 Miles, for Flight Segment |
| Combined_Flights_2019.parquet | DivAirportLandings | int64 | 0.00 | 5 | 0.00 | 0.00 | 0.00 | 9.00 |  | Number of Diverted Airport Landings |
| Combined_Flights_2019.parquet | __index_level_0__ | int64 | 0.00 | 717,684 | 0.00 | 337,153.00 | 338,101.98 | 717,683.00 |  | UNDOCUMENTED |
| Combined_Flights_2020.parquet | FlightDate | timestamp[us] | 0.00 | 366 | 2020-01-01 | 2020-06-01 |  | 2020-12-31 |  | Flight Date (yyyymmdd) |
| Combined_Flights_2020.parquet | Airline | string | 0.00 | 25 |  |  |  |  | Southwest Airlines Co. (961,276); SkyWest Airlines Inc. (596,986); Delta Air Lines Inc. (581,101) | UNDOCUMENTED |
| Combined_Flights_2020.parquet | Origin | string | 0.00 | 379 |  |  |  |  | ATL (255,350); ORD (226,384); DFW (225,797) | Origin Airport |
| Combined_Flights_2020.parquet | Dest | string | 0.00 | 379 |  |  |  |  | ATL (255,307); ORD (226,312); DFW (225,796) | Destination Airport |
| Combined_Flights_2020.parquet | Cancelled | bool | 0.00 | 2 |  |  |  |  | False (4,721,342); True (301,055) | Cancelled Flight Indicator (1=Yes) |
| Combined_Flights_2020.parquet | Diverted | bool | 0.00 | 2 |  |  |  |  | False (5,013,986); True (8,411) | Diverted Flight Indicator (1=Yes) |
| Combined_Flights_2020.parquet | CRSDepTime | int64 | 0.00 | 1,322 | 1.00 | 1,312.00 | 1,315.36 | 2,359.00 |  | CRS Departure Time (local time: hhmm) |
| Combined_Flights_2020.parquet | DepTime | double | 5.97 | 1,440 | 1.00 | 1,313.00 | 1,312.71 | 2,400.00 |  | Actual Departure Time (local time: hhmm) |
| Combined_Flights_2020.parquet | DepDelayMinutes | double | 5.97 | 1,465 | 0.00 | 0.00 | 6.76 | 3,890.00 |  | Difference in minutes between scheduled and actual departure time. Early departures set to 0. |
| Combined_Flights_2020.parquet | DepDelay | double | 5.97 | 1,553 | -131.00 | -4.00 | 2.06 | 3,890.00 |  | Difference in minutes between scheduled and actual departure time. Early departures show negative numbers. |
| Combined_Flights_2020.parquet | ArrTime | double | 6.01 | 1,440 | 1.00 | 1,510.00 | 1,480.71 | 2,400.00 |  | Actual Arrival Time (local time: hhmm) |
| Combined_Flights_2020.parquet | ArrDelayMinutes | double | 6.16 | 1,437 | 0.00 | 0.00 | 6.95 | 3,864.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals set to 0. |
| Combined_Flights_2020.parquet | AirTime | double | 6.16 | 668 | 7.00 | 89.00 | 106.18 | 698.00 |  | Flight Time, in Minutes |
| Combined_Flights_2020.parquet | CRSElapsedTime | double | 0.00 | 554 | -77.00 | 119.00 | 135.13 | 700.00 |  | CRS Elapsed Time of Flight, in Minutes |
| Combined_Flights_2020.parquet | ActualElapsedTime | double | 6.16 | 693 | 13.00 | 112.00 | 128.38 | 763.00 |  | Elapsed Time of Flight, in Minutes |
| Combined_Flights_2020.parquet | Distance | double | 0.00 | 1,572 | 29.00 | 610.00 | 754.61 | 5,095.00 |  | Distance between airports (miles) |
| Combined_Flights_2020.parquet | Year | int64 | 0.00 | 1 | 2,020.00 | 2,020.00 | 2,020.00 | 2,020.00 |  | Year |
| Combined_Flights_2020.parquet | Quarter | int64 | 0.00 | 4 | 1.00 | 2.00 | 2.29 | 4.00 |  | Quarter (1-4) |
| Combined_Flights_2020.parquet | Month | int64 | 0.00 | 12 | 1.00 | 6.00 | 5.86 | 12.00 |  | Month |
| Combined_Flights_2020.parquet | DayofMonth | int64 | 0.00 | 31 | 1.00 | 16.00 | 15.74 | 31.00 |  | Day of Month |
| Combined_Flights_2020.parquet | DayOfWeek | int64 | 0.00 | 7 | 1.00 | 4.00 | 4.00 | 7.00 |  | Day of Week |
| Combined_Flights_2020.parquet | Marketing_Airline_Network | string | 0.00 | 10 |  |  |  |  | AA (1,311,462); DL (1,066,908); WN (961,276) | Unique Marketing Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2020.parquet | Operated_or_Branded_Code_Share_Partners | string | 0.00 | 15 |  |  |  |  | WN (961,276); AA_CODESHARE (741,656); DL (581,101) | Reporting Carrier Operated or Branded Code Share Partners |
| Combined_Flights_2020.parquet | DOT_ID_Marketing_Airline | int64 | 0.00 | 10 | 19,393.00 | 19,805.00 | 19,815.55 | 20,436.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2020.parquet | IATA_Code_Marketing_Airline | string | 0.00 | 10 |  |  |  |  | AA (1,311,462); DL (1,066,908); WN (961,276) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2020.parquet | Flight_Number_Marketing_Airline | int64 | 0.00 | 7,111 | 1.00 | 2,299.00 | 2,690.13 | 9,888.00 |  | Flight Number |
| Combined_Flights_2020.parquet | Operating_Airline | string | 0.00 | 25 |  |  |  |  | WN (961,276); OO (596,986); DL (581,101) | Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2020.parquet | DOT_ID_Operating_Airline | int64 | 0.00 | 25 | 19,393.00 | 19,977.00 | 19,999.14 | 21,167.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2020.parquet | IATA_Code_Operating_Airline | string | 0.00 | 25 |  |  |  |  | WN (961,276); OO (596,986); DL (581,101) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2020.parquet | Tail_Number | string | 3.35 | 6,187 |  |  |  |  | N804HC (2,019); N451QX (1,937); N421QX (1,852) | Tail Number |
| Combined_Flights_2020.parquet | Flight_Number_Operating_Airline | int64 | 0.00 | 7,111 | 1.00 | 2,299.00 | 2,690.06 | 9,888.00 |  | Flight Number |
| Combined_Flights_2020.parquet | OriginAirportID | int64 | 0.00 | 379 | 10,135.00 | 12,889.00 | 12,662.46 | 16,869.00 |  | Origin Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2020.parquet | OriginAirportSeqID | int64 | 0.00 | 379 | 1,013,506 | 1,288,903 | 1,266,250 | 1,686,901 |  | Origin Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2020.parquet | OriginCityMarketID | int64 | 0.00 | 354 | 30,070.00 | 31,453.00 | 31,746.15 | 36,101.00 |  | Origin Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2020.parquet | OriginCityName | string | 0.00 | 373 |  |  |  |  | Chicago, IL (286,749); Atlanta, GA (255,350); Dallas/Fort Worth, TX (225,797) | Origin Airport, City Name |
| Combined_Flights_2020.parquet | OriginState | string | 0.00 | 52 |  |  |  |  | TX (543,324); CA (491,268); FL (406,833) | Origin Airport, State Code |
| Combined_Flights_2020.parquet | OriginStateFips | int64 | 0.00 | 52 | 1.00 | 26.00 | 27.48 | 78.00 |  | Origin Airport, State Fips |
| Combined_Flights_2020.parquet | OriginStateName | string | 0.00 | 52 |  |  |  |  | Texas (543,324); California (491,268); Florida (406,833) | Origin Airport, State Name |
| Combined_Flights_2020.parquet | OriginWac | int64 | 0.00 | 52 | 1.00 | 51.00 | 55.43 | 93.00 |  | Origin Airport, World Area Code |
| Combined_Flights_2020.parquet | DestAirportID | int64 | 0.00 | 379 | 10,135.00 | 12,889.00 | 12,662.49 | 16,869.00 |  | Destination Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2020.parquet | DestAirportSeqID | int64 | 0.00 | 379 | 1,013,506 | 1,288,903 | 1,266,253 | 1,686,901 |  | Destination Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2020.parquet | DestCityMarketID | int64 | 0.00 | 354 | 30,070.00 | 31,453.00 | 31,746.23 | 36,101.00 |  | Destination Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2020.parquet | DestCityName | string | 0.00 | 373 |  |  |  |  | Chicago, IL (286,674); Atlanta, GA (255,307); Dallas/Fort Worth, TX (225,796) | Destination Airport, City Name |
| Combined_Flights_2020.parquet | DestState | string | 0.00 | 52 |  |  |  |  | TX (543,315); CA (491,353); FL (406,838) | Destination Airport, State Code |
| Combined_Flights_2020.parquet | DestStateFips | int64 | 0.00 | 52 | 1.00 | 26.00 | 27.48 | 78.00 |  | Destination Airport, State Fips |
| Combined_Flights_2020.parquet | DestStateName | string | 0.00 | 52 |  |  |  |  | Texas (543,315); California (491,353); Florida (406,838) | Destination Airport, State Name |
| Combined_Flights_2020.parquet | DestWac | int64 | 0.00 | 52 | 1.00 | 51.00 | 55.44 | 93.00 |  | Destination Airport, World Area Code |
| Combined_Flights_2020.parquet | DepDel15 | double | 5.97 | 2 | 0.00 | 0.00 | 0.09 | 1.00 |  | Departure Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2020.parquet | DepartureDelayGroups | double | 5.97 | 15 | -2.00 | -1.00 | -0.47 | 12.00 |  | Departure Delay intervals, every (15 minutes from 180) |
| Combined_Flights_2020.parquet | DepTimeBlk | string | 0.00 | 19 |  |  |  |  | 0800-0859 (360,376); 0700-0759 (349,247); 1100-1159 (349,145) | CRS Departure Time Block, Hourly Intervals |
| Combined_Flights_2020.parquet | TaxiOut | double | 5.98 | 173 | 0.00 | 13.00 | 15.36 | 189.00 |  | Taxi Out Time, in Minutes |
| Combined_Flights_2020.parquet | WheelsOff | double | 5.98 | 1,440 | 1.00 | 1,326.00 | 1,337.11 | 2,400.00 |  | Wheels Off Time (local time: hhmm) |
| Combined_Flights_2020.parquet | WheelsOn | double | 6.01 | 1,440 | 1.00 | 1,504.00 | 1,473.27 | 2,400.00 |  | Wheels On Time (local time: hhmm) |
| Combined_Flights_2020.parquet | TaxiIn | double | 6.01 | 182 | 0.00 | 5.00 | 6.84 | 291.00 |  | Taxi In Time, in Minutes |
| Combined_Flights_2020.parquet | CRSArrTime | int64 | 0.00 | 1,402 | 1.00 | 1,516.00 | 1,494.24 | 2,400.00 |  | CRS Arrival Time (local time: hhmm) |
| Combined_Flights_2020.parquet | ArrDelay | double | 6.16 | 1,542 | -139.00 | -11.00 | -4.86 | 3,864.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers. |
| Combined_Flights_2020.parquet | ArrDel15 | double | 6.16 | 2 | 0.00 | 0.00 | 0.10 | 1.00 |  | Arrival Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2020.parquet | ArrivalDelayGroups | double | 6.16 | 15 | -2.00 | -1.00 | -0.79 | 12.00 |  | Arrival Delay intervals, every (15-minutes from 180) |
| Combined_Flights_2020.parquet | ArrTimeBlk | string | 0.00 | 19 |  |  |  |  | 1600-1659 (364,647); 1300-1359 (333,362); 1900-1959 (333,037) | CRS Arrival Time Block, Hourly Intervals |
| Combined_Flights_2020.parquet | DistanceGroup | int64 | 0.00 | 11 | 1.00 | 3.00 | 3.50 | 11.00 |  | Distance Intervals, every 250 Miles, for Flight Segment |
| Combined_Flights_2020.parquet | DivAirportLandings | double | 0.00 | 4 | 0.00 | 0.00 | 0.00 | 9.00 |  | Number of Diverted Airport Landings |
| Combined_Flights_2020.parquet | __index_level_0__ | int64 | 0.00 | 701,274 | 0.00 | 210,798.00 | 237,461.60 | 701,273.00 |  | UNDOCUMENTED |
| Combined_Flights_2021.parquet | FlightDate | timestamp[us] | 0.00 | 365 | 2021-01-01 | 2021-07-20 |  | 2021-12-31 |  | Flight Date (yyyymmdd) |
| Combined_Flights_2021.parquet | Airline | string | 0.00 | 22 |  |  |  |  | Southwest Airlines Co. (1,064,640); SkyWest Airlines Inc. (753,343); Delta Air Lines Inc. (747,998) | UNDOCUMENTED |
| Combined_Flights_2021.parquet | Origin | string | 0.00 | 380 |  |  |  |  | ATL (313,287); ORD (285,607); DFW (280,418) | Origin Airport |
| Combined_Flights_2021.parquet | Dest | string | 0.00 | 380 |  |  |  |  | ATL (313,281); ORD (285,566); DFW (280,342) | Destination Airport |
| Combined_Flights_2021.parquet | Cancelled | bool | 0.00 | 2 |  |  |  |  | False (6,200,853); True (111,018) | Cancelled Flight Indicator (1=Yes) |
| Combined_Flights_2021.parquet | Diverted | bool | 0.00 | 2 |  |  |  |  | False (6,296,889); True (14,982) | Diverted Flight Indicator (1=Yes) |
| Combined_Flights_2021.parquet | CRSDepTime | int64 | 0.00 | 1,318 | 1.00 | 1,315.00 | 1,323.95 | 2,359.00 |  | CRS Departure Time (local time: hhmm) |
| Combined_Flights_2021.parquet | DepTime | double | 1.72 | 1,440 | 1.00 | 1,321.00 | 1,326.88 | 2,400.00 |  | Actual Departure Time (local time: hhmm) |
| Combined_Flights_2021.parquet | DepDelayMinutes | double | 1.72 | 1,609 | 0.00 | 0.00 | 12.76 | 3,095.00 |  | Difference in minutes between scheduled and actual departure time. Early departures set to 0. |
| Combined_Flights_2021.parquet | DepDelay | double | 1.72 | 1,671 | -105.00 | -2.00 | 9.47 | 3,095.00 |  | Difference in minutes between scheduled and actual departure time. Early departures show negative numbers. |
| Combined_Flights_2021.parquet | ArrTime | double | 1.78 | 1,440 | 1.00 | 1,509.00 | 1,476.76 | 2,400.00 |  | Actual Arrival Time (local time: hhmm) |
| Combined_Flights_2021.parquet | ArrDelayMinutes | double | 2.00 | 1,601 | 0.00 | 0.00 | 12.53 | 3,089.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals set to 0. |
| Combined_Flights_2021.parquet | AirTime | double | 2.00 | 671 | 8.00 | 94.00 | 110.57 | 711.00 |  | Flight Time, in Minutes |
| Combined_Flights_2021.parquet | CRSElapsedTime | double | 0.00 | 593 | -292.00 | 124.00 | 140.50 | 1,312.00 |  | CRS Elapsed Time of Flight, in Minutes |
| Combined_Flights_2021.parquet | ActualElapsedTime | double | 2.00 | 699 | 14.00 | 118.00 | 134.44 | 794.00 |  | Elapsed Time of Flight, in Minutes |
| Combined_Flights_2021.parquet | Distance | double | 0.00 | 1,608 | 31.00 | 646.00 | 795.58 | 5,812.00 |  | Distance between airports (miles) |
| Combined_Flights_2021.parquet | Year | int64 | 0.00 | 1 | 2,021.00 | 2,021.00 | 2,021.00 | 2,021.00 |  | Year |
| Combined_Flights_2021.parquet | Quarter | int64 | 0.00 | 4 | 1.00 | 3.00 | 2.65 | 4.00 |  | Quarter (1-4) |
| Combined_Flights_2021.parquet | Month | int64 | 0.00 | 12 | 1.00 | 7.00 | 6.97 | 12.00 |  | Month |
| Combined_Flights_2021.parquet | DayofMonth | int64 | 0.00 | 31 | 1.00 | 16.00 | 15.79 | 31.00 |  | Day of Month |
| Combined_Flights_2021.parquet | DayOfWeek | int64 | 0.00 | 7 | 1.00 | 4.00 | 4.01 | 7.00 |  | Day of Week |
| Combined_Flights_2021.parquet | Marketing_Airline_Network | string | 0.00 | 10 |  |  |  |  | AA (1,674,371); DL (1,357,322); UA (1,148,340) | Unique Marketing Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2021.parquet | Operated_or_Branded_Code_Share_Partners | string | 0.00 | 15 |  |  |  |  | WN (1,064,640); AA_CODESHARE (937,972); DL (747,998) | Reporting Carrier Operated or Branded Code Share Partners |
| Combined_Flights_2021.parquet | DOT_ID_Marketing_Airline | int64 | 0.00 | 10 | 19,393.00 | 19,805.00 | 19,831.55 | 20,436.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2021.parquet | IATA_Code_Marketing_Airline | string | 0.00 | 10 |  |  |  |  | AA (1,674,371); DL (1,357,322); UA (1,148,340) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2021.parquet | Flight_Number_Marketing_Airline | int64 | 0.00 | 7,013 | 1.00 | 2,449.00 | 2,795.60 | 9,695.00 |  | Flight Number |
| Combined_Flights_2021.parquet | Operating_Airline | string | 0.00 | 22 |  |  |  |  | WN (1,064,640); OO (753,343); DL (747,998) | Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2021.parquet | DOT_ID_Operating_Airline | int64 | 0.00 | 22 | 19,393.00 | 19,977.00 | 20,012.37 | 20,500.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2021.parquet | IATA_Code_Operating_Airline | string | 0.00 | 22 |  |  |  |  | WN (1,064,640); OO (753,343); DL (747,998) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2021.parquet | Tail_Number | string | 0.37 | 5,785 |  |  |  |  | N480HA (2,889); N493HA (2,807); N486HA (2,738) | Tail Number |
| Combined_Flights_2021.parquet | Flight_Number_Operating_Airline | int64 | 0.00 | 7,013 | 1.00 | 2,449.00 | 2,795.59 | 9,695.00 |  | Flight Number |
| Combined_Flights_2021.parquet | OriginAirportID | int64 | 0.00 | 380 | 10,135.00 | 12,889.00 | 12,658.33 | 16,869.00 |  | Origin Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2021.parquet | OriginAirportSeqID | int64 | 0.00 | 380 | 1,013,506 | 1,288,903 | 1,265,837 | 1,686,901 |  | Origin Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2021.parquet | OriginCityMarketID | int64 | 0.00 | 356 | 30,070.00 | 31,453.00 | 31,748.87 | 36,101.00 |  | Origin Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2021.parquet | OriginCityName | string | 0.00 | 374 |  |  |  |  | Chicago, IL (350,085); Atlanta, GA (313,287); Dallas/Fort Worth, TX (280,418) | Origin Airport, City Name |
| Combined_Flights_2021.parquet | OriginState | string | 0.00 | 53 |  |  |  |  | TX (699,255); CA (592,112); FL (568,815) | Origin Airport, State Code |
| Combined_Flights_2021.parquet | OriginStateFips | int64 | 0.00 | 53 | 1.00 | 26.00 | 27.42 | 78.00 |  | Origin Airport, State Fips |
| Combined_Flights_2021.parquet | OriginStateName | string | 0.00 | 53 |  |  |  |  | Texas (699,255); California (592,112); Florida (568,815) | Origin Airport, State Name |
| Combined_Flights_2021.parquet | OriginWac | int64 | 0.00 | 53 | 1.00 | 45.00 | 55.05 | 93.00 |  | Origin Airport, World Area Code |
| Combined_Flights_2021.parquet | DestAirportID | int64 | 0.00 | 380 | 10,135.00 | 12,889.00 | 12,658.35 | 16,869.00 |  | Destination Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2021.parquet | DestAirportSeqID | int64 | 0.00 | 380 | 1,013,506 | 1,288,903 | 1,265,839 | 1,686,901 |  | Destination Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2021.parquet | DestCityMarketID | int64 | 0.00 | 356 | 30,070.00 | 31,453.00 | 31,748.96 | 36,101.00 |  | Destination Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2021.parquet | DestCityName | string | 0.00 | 374 |  |  |  |  | Chicago, IL (350,036); Atlanta, GA (313,281); Dallas/Fort Worth, TX (280,342) | Destination Airport, City Name |
| Combined_Flights_2021.parquet | DestState | string | 0.00 | 53 |  |  |  |  | TX (699,130); CA (592,070); FL (568,842) | Destination Airport, State Code |
| Combined_Flights_2021.parquet | DestStateFips | int64 | 0.00 | 53 | 1.00 | 26.00 | 27.42 | 78.00 |  | Destination Airport, State Fips |
| Combined_Flights_2021.parquet | DestStateName | string | 0.00 | 53 |  |  |  |  | Texas (699,130); California (592,070); Florida (568,842) | Destination Airport, State Name |
| Combined_Flights_2021.parquet | DestWac | int64 | 0.00 | 53 | 1.00 | 45.00 | 55.05 | 93.00 |  | Destination Airport, World Area Code |
| Combined_Flights_2021.parquet | DepDel15 | double | 1.72 | 2 | 0.00 | 0.00 | 0.17 | 1.00 |  | Departure Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2021.parquet | DepartureDelayGroups | double | 1.72 | 15 | -2.00 | -1.00 | -0.02 | 12.00 |  | Departure Delay intervals, every (15 minutes from 180) |
| Combined_Flights_2021.parquet | DepTimeBlk | string | 0.00 | 19 |  |  |  |  | 0800-0859 (455,128); 0700-0759 (437,595); 1100-1159 (421,700) | CRS Departure Time Block, Hourly Intervals |
| Combined_Flights_2021.parquet | TaxiOut | double | 1.75 | 183 | 1.00 | 14.00 | 16.19 | 256.00 |  | Taxi Out Time, in Minutes |
| Combined_Flights_2021.parquet | WheelsOff | double | 1.75 | 1,440 | 1.00 | 1,334.00 | 1,349.83 | 2,400.00 |  | Wheels Off Time (local time: hhmm) |
| Combined_Flights_2021.parquet | WheelsOn | double | 1.78 | 1,440 | 1.00 | 1,505.00 | 1,471.50 | 2,400.00 |  | Wheels On Time (local time: hhmm) |
| Combined_Flights_2021.parquet | TaxiIn | double | 1.78 | 209 | 1.00 | 6.00 | 7.68 | 251.00 |  | Taxi In Time, in Minutes |
| Combined_Flights_2021.parquet | CRSArrTime | int64 | 0.00 | 1,414 | 1.00 | 1,520.00 | 1,498.27 | 2,400.00 |  | CRS Arrival Time (local time: hhmm) |
| Combined_Flights_2021.parquet | ArrDelay | double | 2.00 | 1,691 | -107.00 | -7.00 | 3.29 | 3,089.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers. |
| Combined_Flights_2021.parquet | ArrDel15 | double | 2.00 | 2 | 0.00 | 0.00 | 0.17 | 1.00 |  | Arrival Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2021.parquet | ArrivalDelayGroups | double | 2.00 | 15 | -2.00 | -1.00 | -0.32 | 12.00 |  | Arrival Delay intervals, every (15-minutes from 180) |
| Combined_Flights_2021.parquet | ArrTimeBlk | string | 0.00 | 19 |  |  |  |  | 1600-1659 (421,552); 1200-1259 (416,396); 1700-1759 (404,167) | CRS Arrival Time Block, Hourly Intervals |
| Combined_Flights_2021.parquet | DistanceGroup | int64 | 0.00 | 11 | 1.00 | 3.00 | 3.65 | 11.00 |  | Distance Intervals, every 250 Miles, for Flight Segment |
| Combined_Flights_2021.parquet | DivAirportLandings | double | 0.00 | 4 | 0.00 | 0.00 | 0.00 | 9.00 |  | Number of Diverted Airport Landings |
| Combined_Flights_2021.parquet | __index_level_0__ | int64 | 0.00 | 615,703 | 0.00 | 262,994.00 | 269,992.39 | 615,702.00 |  | UNDOCUMENTED |
| Combined_Flights_2022.parquet | FlightDate | timestamp[us] | 0.00 | 212 | 2022-01-01 | 2022-04-19 |  | 2022-07-31 |  | Flight Date (yyyymmdd) |
| Combined_Flights_2022.parquet | Airline | string | 0.00 | 21 |  |  |  |  | Southwest Airlines Co. (731,925); Delta Air Lines Inc. (512,114); American Airlines Inc. (495,953) | UNDOCUMENTED |
| Combined_Flights_2022.parquet | Origin | string | 0.00 | 375 |  |  |  |  | ATL (183,697); ORD (172,169); DFW (161,218) | Origin Airport |
| Combined_Flights_2022.parquet | Dest | string | 0.00 | 375 |  |  |  |  | ATL (183,671); ORD (172,191); DFW (161,215) | Destination Airport |
| Combined_Flights_2022.parquet | Cancelled | bool | 0.00 | 2 |  |  |  |  | False (3,955,126); True (123,192) | Cancelled Flight Indicator (1=Yes) |
| Combined_Flights_2022.parquet | Diverted | bool | 0.00 | 2 |  |  |  |  | False (4,068,108); True (10,210) | Diverted Flight Indicator (1=Yes) |
| Combined_Flights_2022.parquet | CRSDepTime | int64 | 0.00 | 1,320 | 1.00 | 1,320.00 | 1,329.59 | 2,359.00 |  | CRS Departure Time (local time: hhmm) |
| Combined_Flights_2022.parquet | DepTime | double | 2.95 | 1,440 | 1.00 | 1,325.00 | 1,334.37 | 2,400.00 |  | Actual Departure Time (local time: hhmm) |
| Combined_Flights_2022.parquet | DepDelayMinutes | double | 2.95 | 1,552 | 0.00 | 0.00 | 16.01 | 7,223.00 |  | Difference in minutes between scheduled and actual departure time. Early departures set to 0. |
| Combined_Flights_2022.parquet | DepDelay | double | 2.95 | 1,605 | -78.00 | -2.00 | 13.09 | 7,223.00 |  | Difference in minutes between scheduled and actual departure time. Early departures show negative numbers. |
| Combined_Flights_2022.parquet | ArrTime | double | 3.05 | 1,440 | 1.00 | 1,500.00 | 1,457.89 | 2,400.00 |  | Actual Arrival Time (local time: hhmm) |
| Combined_Flights_2022.parquet | ArrDelayMinutes | double | 3.27 | 1,556 | 0.00 | 0.00 | 15.78 | 7,232.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals set to 0. |
| Combined_Flights_2022.parquet | AirTime | double | 3.27 | 666 | 8.00 | 94.00 | 111.01 | 727.00 |  | Flight Time, in Minutes |
| Combined_Flights_2022.parquet | CRSElapsedTime | double | 0.00 | 556 | -48.00 | 124.00 | 141.32 | 690.00 |  | CRS Elapsed Time of Flight, in Minutes |
| Combined_Flights_2022.parquet | ActualElapsedTime | double | 3.27 | 697 | 14.00 | 119.00 | 135.86 | 764.00 |  | Elapsed Time of Flight, in Minutes |
| Combined_Flights_2022.parquet | Distance | double | 0.00 | 1,579 | 31.00 | 643.00 | 797.87 | 5,095.00 |  | Distance between airports (miles) |
| Combined_Flights_2022.parquet | Year | int64 | 0.00 | 1 | 2,022.00 | 2,022.00 | 2,022.00 | 2,022.00 |  | Year |
| Combined_Flights_2022.parquet | Quarter | int64 | 0.00 | 3 | 1.00 | 2.00 | 1.74 | 3.00 |  | Quarter (1-4) |
| Combined_Flights_2022.parquet | Month | int64 | 0.00 | 7 | 1.00 | 4.00 | 4.08 | 7.00 |  | Month |
| Combined_Flights_2022.parquet | DayofMonth | int64 | 0.00 | 31 | 1.00 | 16.00 | 15.71 | 31.00 |  | Day of Month |
| Combined_Flights_2022.parquet | DayOfWeek | int64 | 0.00 | 7 | 1.00 | 4.00 | 4.01 | 7.00 |  | Day of Week |
| Combined_Flights_2022.parquet | Marketing_Airline_Network | string | 0.00 | 10 |  |  |  |  | AA (1,043,530); DL (849,158); UA (742,144) | Unique Marketing Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2022.parquet | Operated_or_Branded_Code_Share_Partners | string | 0.00 | 14 |  |  |  |  | WN (731,925); AA_CODESHARE (547,577); DL (512,114) | Reporting Carrier Operated or Branded Code Share Partners |
| Combined_Flights_2022.parquet | DOT_ID_Marketing_Airline | int64 | 0.00 | 10 | 19,393.00 | 19,805.00 | 19,831.01 | 20,436.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2022.parquet | IATA_Code_Marketing_Airline | string | 0.00 | 10 |  |  |  |  | AA (1,043,530); DL (849,158); UA (742,144) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2022.parquet | Flight_Number_Marketing_Airline | int64 | 0.00 | 6,793 | 1.00 | 2,228.00 | 2,562.12 | 9,680.00 |  | Flight Number |
| Combined_Flights_2022.parquet | Operating_Airline | string | 0.00 | 21 |  |  |  |  | WN (731,925); DL (512,114); AA (495,953) | Unique Carrier Code. When the same code has been used by multiple carriers, a numeric suffix is used for earlier users, for example, PA, PA(1), PA(2). Use this field for analysis across a range of years. |
| Combined_Flights_2022.parquet | DOT_ID_Operating_Airline | int64 | 0.00 | 21 | 19,393.00 | 19,977.00 | 19,991.22 | 20,500.00 |  | An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation. |
| Combined_Flights_2022.parquet | IATA_Code_Operating_Airline | string | 0.00 | 21 |  |  |  |  | WN (731,925); DL (512,114); AA (495,953) | Code assigned by IATA and commonly used to identify a carrier. As the same code may have been assigned to different carriers over time, the code is not always unique. For analysis, use the Unique Carrier Code. |
| Combined_Flights_2022.parquet | Tail_Number | string | 0.66 | 5,896 |  |  |  |  | N475HA (1,657); N492HA (1,649); N491HA (1,618) | Tail Number |
| Combined_Flights_2022.parquet | Flight_Number_Operating_Airline | int64 | 0.00 | 6,793 | 1.00 | 2,228.00 | 2,562.15 | 9,680.00 |  | Flight Number |
| Combined_Flights_2022.parquet | OriginAirportID | int64 | 0.00 | 375 | 10,135.00 | 12,889.00 | 12,659.94 | 16,869.00 |  | Origin Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2022.parquet | OriginAirportSeqID | int64 | 0.00 | 375 | 1,013,506 | 1,288,903 | 1,265,998 | 1,686,901 |  | Origin Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2022.parquet | OriginCityMarketID | int64 | 0.00 | 351 | 30,070.00 | 31,453.00 | 31,757.08 | 36,101.00 |  | Origin Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2022.parquet | OriginCityName | string | 0.00 | 369 |  |  |  |  | Chicago, IL (213,487); Atlanta, GA (183,697); New York, NY (179,387) | Origin Airport, City Name |
| Combined_Flights_2022.parquet | OriginState | string | 0.00 | 53 |  |  |  |  | TX (426,204); CA (419,384); FL (359,101) | Origin Airport, State Code |
| Combined_Flights_2022.parquet | OriginStateFips | int64 | 0.00 | 53 | 1.00 | 27.00 | 27.47 | 78.00 |  | Origin Airport, State Fips |
| Combined_Flights_2022.parquet | OriginStateName | string | 0.00 | 53 |  |  |  |  | Texas (426,204); California (419,384); Florida (359,101) | Origin Airport, State Name |
| Combined_Flights_2022.parquet | OriginWac | int64 | 0.00 | 53 | 1.00 | 44.00 | 53.99 | 93.00 |  | Origin Airport, World Area Code |
| Combined_Flights_2022.parquet | DestAirportID | int64 | 0.00 | 375 | 10,135.00 | 12,889.00 | 12,659.90 | 16,869.00 |  | Destination Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused. |
| Combined_Flights_2022.parquet | DestAirportSeqID | int64 | 0.00 | 375 | 1,013,506 | 1,288,903 | 1,265,994 | 1,686,901 |  | Destination Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time. |
| Combined_Flights_2022.parquet | DestCityMarketID | int64 | 0.00 | 351 | 30,070.00 | 31,453.00 | 31,757.04 | 36,101.00 |  | Destination Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market. |
| Combined_Flights_2022.parquet | DestCityName | string | 0.00 | 369 |  |  |  |  | Chicago, IL (213,516); Atlanta, GA (183,671); New York, NY (179,370) | Destination Airport, City Name |
| Combined_Flights_2022.parquet | DestState | string | 0.00 | 53 |  |  |  |  | TX (426,207); CA (419,391); FL (359,033) | Destination Airport, State Code |
| Combined_Flights_2022.parquet | DestStateFips | int64 | 0.00 | 53 | 1.00 | 27.00 | 27.47 | 78.00 |  | Destination Airport, State Fips |
| Combined_Flights_2022.parquet | DestStateName | string | 0.00 | 53 |  |  |  |  | Texas (426,207); California (419,391); Florida (359,033) | Destination Airport, State Name |
| Combined_Flights_2022.parquet | DestWac | int64 | 0.00 | 53 | 1.00 | 44.00 | 53.99 | 93.00 |  | Destination Airport, World Area Code |
| Combined_Flights_2022.parquet | DepDel15 | double | 2.95 | 2 | 0.00 | 0.00 | 0.22 | 1.00 |  | Departure Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2022.parquet | DepartureDelayGroups | double | 2.95 | 15 | -2.00 | -1.00 | 0.21 | 12.00 |  | Departure Delay intervals, every (15 minutes from 180) |
| Combined_Flights_2022.parquet | DepTimeBlk | string | 0.00 | 19 |  |  |  |  | 0600-0659 (286,192); 0800-0859 (278,757); 0700-0759 (272,641) | CRS Departure Time Block, Hourly Intervals |
| Combined_Flights_2022.parquet | TaxiOut | double | 3.01 | 183 | 1.00 | 15.00 | 16.97 | 221.00 |  | Taxi Out Time, in Minutes |
| Combined_Flights_2022.parquet | WheelsOff | double | 3.01 | 1,440 | 1.00 | 1,338.00 | 1,356.58 | 2,400.00 |  | Wheels Off Time (local time: hhmm) |
| Combined_Flights_2022.parquet | WheelsOn | double | 3.05 | 1,440 | 1.00 | 1,456.00 | 1,455.07 | 2,400.00 |  | Wheels On Time (local time: hhmm) |
| Combined_Flights_2022.parquet | TaxiIn | double | 3.05 | 197 | 1.00 | 6.00 | 7.89 | 290.00 |  | Taxi In Time, in Minutes |
| Combined_Flights_2022.parquet | CRSArrTime | int64 | 0.00 | 1,397 | 1.00 | 1,513.00 | 1,486.06 | 2,359.00 |  | CRS Arrival Time (local time: hhmm) |
| Combined_Flights_2022.parquet | ArrDelay | double | 3.27 | 1,641 | -100.00 | -5.00 | 7.53 | 7,232.00 |  | Difference in minutes between scheduled and actual arrival time. Early arrivals show negative numbers. |
| Combined_Flights_2022.parquet | ArrDel15 | double | 3.27 | 2 | 0.00 | 0.00 | 0.22 | 1.00 |  | Arrival Delay Indicator, 15 Minutes or More (1=Yes) |
| Combined_Flights_2022.parquet | ArrivalDelayGroups | double | 3.27 | 15 | -2.00 | -1.00 | -0.06 | 12.00 |  | Arrival Delay intervals, every (15-minutes from 180) |
| Combined_Flights_2022.parquet | ArrTimeBlk | string | 0.00 | 19 |  |  |  |  | 1200-1259 (256,772); 1600-1659 (256,576); 0900-0959 (251,839) | CRS Arrival Time Block, Hourly Intervals |
| Combined_Flights_2022.parquet | DistanceGroup | int64 | 0.00 | 11 | 1.00 | 3.00 | 3.66 | 11.00 |  | Distance Intervals, every 250 Miles, for Flight Segment |
| Combined_Flights_2022.parquet | DivAirportLandings | int64 | 0.00 | 5 | 0.00 | 0.00 | 0.00 | 9.00 |  | Number of Diverted Airport Landings |
| Combined_Flights_2022.parquet | __index_level_0__ | int64 | 0.00 | 618,790 | 0.00 | 291,308.00 | 292,098.87 | 618,789.00 |  | UNDOCUMENTED |

## Problems found

Counts are rows over all five files unless the note says otherwise. Example rows follow the table; `row` is the row's position in its file, counting from 0.

| # | Problem | Count | Example rows |
|---|---|---|---|
| 1 | Duplicated identifiers | 7 | see 1 below |
| 2 | Dates outside the file's year | 0 | none |
| 3 | Dates outside the stated period | 0 | none |
| 4 | Impossible clock time in CRSDepTime | 0 | none |
| 5 | Impossible clock time in DepTime | 0 | none |
| 6 | Impossible clock time in WheelsOff | 0 | none |
| 7 | Impossible clock time in WheelsOn | 0 | none |
| 8 | Impossible clock time in CRSArrTime | 0 | none |
| 9 | Impossible clock time in ArrTime | 0 | none |
| 10 | Zero or negative duration in CRSElapsedTime | 75 | see 10 below |
| 11 | Zero or negative duration in ActualElapsedTime | 1 | see 11 below |
| 12 | Zero or negative duration in AirTime | 1 | see 12 below |
| 13 | Zero or negative TaxiOut | 164 | see 13 below |
| 14 | Zero or negative TaxiIn | 977 | see 14 below |
| 15 | Zero or negative Distance | 0 | none |
| 16 | ActualElapsedTime differs from TaxiOut + AirTime + TaxiIn | 18 | see 16 below |
| 17 | ArrDel15 disagrees with ArrDelay | 0 | none |
| 18 | ArrDelayMinutes disagrees with ArrDelay | 0 | none |
| 19 | Implausible ArrDelay: more than 24 hours late | 882 | see 19 below |
| 20 | Implausible ArrDelay: more than 2 hours early | 77 | see 20 below |
| 21 | DepDel15 disagrees with DepDelay | 0 | none |
| 22 | DepDelayMinutes disagrees with DepDelay | 0 | none |
| 23 | Implausible DepDelay: more than 24 hours late | 863 | see 23 below |
| 24 | Implausible DepDelay: more than 2 hours early | 54 | see 24 below |
| 25 | Operated flight with no arrival result | 569 | see 25 below |
| 26 | Origin equals Dest | 0 | none |
| 27 | Year disagrees with FlightDate | 0 | none |
| 28 | Quarter disagrees with FlightDate | 0 | none |
| 29 | Month disagrees with FlightDate | 0 | none |
| 30 | DayofMonth disagrees with FlightDate | 0 | none |
| 31 | DayOfWeek disagrees with FlightDate | 0 | none |
| 32 | DistanceGroup disagrees with Distance | 0 | none |
| 33 | Airline: same value spelled more than one way | 0 | none |
| 34 | Operating_Airline: same value spelled more than one way | 0 | none |
| 35 | OriginCityName: same value spelled more than one way | 1 | see 35 below |
| 36 | DestCityName: same value spelled more than one way | 1 | see 36 below |
| 37 | OriginState: same value spelled more than one way | 0 | none |
| 38 | OriginStateName: same value spelled more than one way | 0 | none |
| 39 | Origin: same value spelled more than one way | 0 | none |
| 40 | Dest: same value spelled more than one way | 0 | none |
| 41 | Operating_Airline: one code with more than one Airline | 0 | none |
| 42 | Airline: one name with more than one Operating_Airline | 0 | none |
| 43 | OriginAirportID: one code with more than one OriginCityName | 1 | see 43 below |
| 44 | DestAirportID: one code with more than one DestCityName | 1 | see 44 below |
| 45 | OriginState: one code with more than one OriginStateName | 0 | none |
| 46 | OriginStateName: one name with more than one OriginState | 0 | none |
| 47 | Wrong type: DepDel15 | 1 column (all 29,193,782 rows) | see 47 below |
| 48 | Wrong type: ArrDel15 | 1 column (all 29,193,782 rows) | see 48 below |
| 49 | Wrong type: DepartureDelayGroups | 1 column (all 29,193,782 rows) | see 49 below |
| 50 | Wrong type: ArrivalDelayGroups | 1 column (all 29,193,782 rows) | see 50 below |
| 51 | Wrong type: DivAirportLandings | 1 column (all 29,193,782 rows) | see 51 below |
| 52 | Wrong type: DepTime | 1 column (all 29,193,782 rows) | see 52 below |
| 53 | Wrong type: ArrTime | 1 column (all 29,193,782 rows) | see 53 below |
| 54 | Wrong type: WheelsOff | 1 column (all 29,193,782 rows) | see 54 below |
| 55 | Wrong type: WheelsOn | 1 column (all 29,193,782 rows) | see 55 below |
| 56 | Wrong type: CRSDepTime | 1 column (all 29,193,782 rows) | see 56 below |
| 57 | Wrong type: CRSArrTime | 1 column (all 29,193,782 rows) | see 57 below |
| 58 | Wrong type: DOT_ID_Marketing_Airline | 1 column (all 29,193,782 rows) | see 58 below |
| 59 | Wrong type: DOT_ID_Operating_Airline | 1 column (all 29,193,782 rows) | see 59 below |
| 60 | Wrong type: OriginAirportID | 1 column (all 29,193,782 rows) | see 60 below |
| 61 | Wrong type: OriginAirportSeqID | 1 column (all 29,193,782 rows) | see 61 below |
| 62 | Wrong type: OriginCityMarketID | 1 column (all 29,193,782 rows) | see 62 below |
| 63 | Wrong type: OriginStateFips | 1 column (all 29,193,782 rows) | see 63 below |
| 64 | Wrong type: OriginWac | 1 column (all 29,193,782 rows) | see 64 below |
| 65 | Wrong type: DestAirportID | 1 column (all 29,193,782 rows) | see 65 below |
| 66 | Wrong type: DestAirportSeqID | 1 column (all 29,193,782 rows) | see 66 below |
| 67 | Wrong type: DestCityMarketID | 1 column (all 29,193,782 rows) | see 67 below |
| 68 | Wrong type: DestStateFips | 1 column (all 29,193,782 rows) | see 68 below |
| 69 | Wrong type: DestWac | 1 column (all 29,193,782 rows) | see 69 below |
| 70 | Wrong type: DistanceGroup | 1 column (all 29,193,782 rows) | see 70 below |
| 71 | Not in the data dictionary: Airline | 1 column (all 29,193,782 rows) | see 71 below |
| 72 | Not in the data dictionary: __index_level_0__ | 1 column (all 29,193,782 rows) | see 72 below |
| 73 | Dictionary gives no coding: DayOfWeek | 1 column (all 29,193,782 rows) | see 73 below |

### Example rows

**1. Duplicated identifiers** (7). Rows that share all six identifier columns. Count = identifiers that occur more than once (extra copies); rows involved are listed in the note below the table. Rows involved: 14.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | Cancelled | Diverted | DepTime | ArrDelay |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 290,695 | 2018-01-05 | DL | 45 | JFK | ATL | 1,540 | 1 | 0 |  |  |
| Combined_Flights_2018.parquet | 290,696 | 2018-01-05 | DL | 45 | JFK | ATL | 1,540 | 0 | 0 | 1,615.00 | 140.00 |
| Combined_Flights_2018.parquet | 2,709,974 | 2018-03-31 | F9 | 1,772 | GRR | MCO | 1,325 | 0 | 0 | 40.00 | 659.00 |

**10. Zero or negative duration in CRSElapsedTime** (75). A flight time of 0 minutes or less is impossible.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | CRSElapsedTime |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 226,687 | 2018-01-10 | G7 | 6,191 | MSP | STL | 2,200 | -31.00 |
| Combined_Flights_2018.parquet | 457,364 | 2018-01-31 | CP | 5,681 | SJC | LAS | 1,010 | -44.00 |
| Combined_Flights_2018.parquet | 457,366 | 2018-01-31 | CP | 5,682 | SEA | EUG | 1,115 | -30.00 |

**11. Zero or negative duration in ActualElapsedTime** (1). A flight time of 0 minutes or less is impossible.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | ActualElapsedTime |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 228,175 | 2018-01-16 | CP | 5,747 | SEA | PSC | 2,240 | -1,228.00 |

**12. Zero or negative duration in AirTime** (1). A flight time of 0 minutes or less is impossible.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | AirTime |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 228,175 | 2018-01-16 | CP | 5,747 | SEA | PSC | 2,240 | -1,244.00 |

**13. Zero or negative TaxiOut** (164). Must be greater than 0.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | TaxiOut |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 1,702,660 | 2018-11-30 | EM | 617 | LNY | HNL | 1,620 | 0.00 |
| Combined_Flights_2018.parquet | 1,702,693 | 2018-11-03 | EM | 619 | MKK | HNL | 1,540 | 0.00 |
| Combined_Flights_2018.parquet | 1,702,694 | 2018-11-04 | EM | 619 | MKK | HNL | 1,540 | 0.00 |

**14. Zero or negative TaxiIn** (977). Must be greater than 0.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | TaxiIn |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 229,070 | 2018-01-19 | CP | 5,746 | LAX | ABQ | 1,910 | 0.00 |
| Combined_Flights_2018.parquet | 1,702,452 | 2018-11-02 | EM | 610 | HNL | MKK | 655 | 0.00 |
| Combined_Flights_2018.parquet | 1,702,458 | 2018-11-08 | EM | 610 | HNL | MKK | 655 | 0.00 |

**16. ActualElapsedTime differs from TaxiOut + AirTime + TaxiIn** (18). Gate-to-gate time should equal taxi out + air time + taxi in.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | ActualElapsedTime | TaxiOut | AirTime | TaxiIn |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2021.parquet | 3,137,357 | 2021-08-25 | MQ | 3,516 | ROC | ORD | 1,700 | 288.00 | 19.00 | 88.00 | 183.00 |
| Combined_Flights_2021.parquet | 3,381,598 | 2021-08-01 | AA | 541 | LGA | DFW | 1,815 | 392.00 | 15.00 | 195.00 | 201.00 |
| Combined_Flights_2021.parquet | 3,387,609 | 2021-08-01 | AA | 1,608 | PHL | DFW | 2,050 | 381.00 | 21.00 | 175.00 | 187.00 |

**19. Implausible ArrDelay: more than 24 hours late** (882). Delay over 1,440 minutes. Possible but implausible; check before use.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | ArrDelay |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 20,211 | 2018-01-03 | HA | 50 | HNL | JFK | 1,630 | 1,717.00 |
| Combined_Flights_2018.parquet | 235,759 | 2018-01-06 | B6 | 838 | BQN | JFK | 604 | 1,473.00 |
| Combined_Flights_2018.parquet | 515,985 | 2018-10-09 | EV | 4,308 | CLE | LGA | 1,310 | 1,443.00 |

**20. Implausible ArrDelay: more than 2 hours early** (77). A flight more than 120 minutes ahead of schedule is implausible.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | ArrDelay |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 226,687 | 2018-01-10 | G7 | 6,191 | MSP | STL | 2,200 | -475.00 |
| Combined_Flights_2018.parquet | 228,175 | 2018-01-16 | CP | 5,747 | SEA | PSC | 2,240 | -1,290.00 |
| Combined_Flights_2018.parquet | 457,367 | 2018-01-31 | CP | 5,683 | SEA | SNA | 1,450 | -222.00 |

**23. Implausible DepDelay: more than 24 hours late** (863). Delay over 1,440 minutes. Possible but implausible; check before use.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DepDelay |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 20,211 | 2018-01-03 | HA | 50 | HNL | JFK | 1,630 | 1,682.00 |
| Combined_Flights_2018.parquet | 20,243 | 2018-01-04 | HA | 51 | JFK | HNL | 1,000 | 1,700.00 |
| Combined_Flights_2018.parquet | 235,759 | 2018-01-06 | B6 | 838 | BQN | JFK | 604 | 1,489.00 |

**24. Implausible DepDelay: more than 2 hours early** (54). A flight more than 120 minutes ahead of schedule is implausible.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DepDelay |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 226,687 | 2018-01-10 | G7 | 6,191 | MSP | STL | 2,200 | -611.00 |
| Combined_Flights_2018.parquet | 228,175 | 2018-01-16 | CP | 5,747 | SEA | PSC | 2,240 | -1,280.00 |
| Combined_Flights_2018.parquet | 457,367 | 2018-01-31 | CP | 5,683 | SEA | SNA | 1,450 | -196.00 |

**25. Operated flight with no arrival result** (569). Not cancelled and not diverted, yet ArrDelay/ArrDel15 are blank.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | Cancelled | Diverted | ArrTime | ArrDelay | ArrDel15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 8 | 2018-01-31 | 9E | 3,298 | ABY | ATL | 1,202 | 0 | 0 | 1,304.00 |  |  |
| Combined_Flights_2018.parquet | 35 | 2018-01-29 | 9E | 3,298 | ATL | ABY | 1,037 | 0 | 0 | 1,137.00 |  |  |
| Combined_Flights_2018.parquet | 48 | 2018-01-11 | 9E | 3,299 | ATL | EVV | 939 | 0 | 0 | 1,008.00 |  |  |

**35. OriginCityName: same value spelled more than one way** (1). Values that become identical after ignoring case, spaces and punctuation. Each example is the first row with that spelling; only as many rows are shown as there are spellings.

| file | row | OriginCityName |
|---|---|---|
| Combined_Flights_2018.parquet | 16,670 | Concord, NC |
| Combined_Flights_2019.parquet | 431,009 | CONCORD, NC |

**36. DestCityName: same value spelled more than one way** (1). Values that become identical after ignoring case, spaces and punctuation. Each example is the first row with that spelling; only as many rows are shown as there are spellings.

| file | row | DestCityName |
|---|---|---|
| Combined_Flights_2018.parquet | 16,669 | Concord, NC |
| Combined_Flights_2019.parquet | 430,952 | CONCORD, NC |

**43. OriginAirportID: one code with more than one OriginCityName** (1). Count = codes that appear with two or more different OriginCityName values.

| file | row | OriginAirportID | OriginCityName |
|---|---|---|---|
| Combined_Flights_2018.parquet | 16,670 | 12544 | Concord, NC |
| Combined_Flights_2019.parquet | 431,009 | 12544 | CONCORD, NC |

**44. DestAirportID: one code with more than one DestCityName** (1). Count = codes that appear with two or more different DestCityName values.

| file | row | DestAirportID | DestCityName |
|---|---|---|---|
| Combined_Flights_2018.parquet | 16,669 | 12544 | Concord, NC |
| Combined_Flights_2019.parquet | 430,952 | 12544 | CONCORD, NC |

**47. Wrong type: DepDel15** (1). DepDel15 (double): an indicator "(1=Yes)" stored as a decimal number (0.0 / 1.0), not a yes/no value. Dictionary: "Departure Delay Indicator, 15 Minutes or More (1=Yes)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DepDel15 |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |

**48. Wrong type: ArrDel15** (1). ArrDel15 (double): an indicator "(1=Yes)" stored as a decimal number (0.0 / 1.0), not a yes/no value. Dictionary: "Arrival Delay Indicator, 15 Minutes or More (1=Yes)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | ArrDel15 |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |

**49. Wrong type: DepartureDelayGroups** (1). DepartureDelayGroups (double): interval codes stored as decimal numbers. Dictionary: "Departure Delay intervals, every (15 minutes from 180)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DepartureDelayGroups |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | -1.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | -1.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | -1.00 |

**50. Wrong type: ArrivalDelayGroups** (1). ArrivalDelayGroups (double): interval codes stored as decimal numbers. Dictionary: "Arrival Delay intervals, every (15-minutes from 180)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | ArrivalDelayGroups |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | -1.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | -1.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | -1.00 |

**51. Wrong type: DivAirportLandings** (1). DivAirportLandings (double): a count stored as a decimal number in some files and a whole number in others: 2018 double, 2019 int64, 2020 double, 2021 double, 2022 int64. Dictionary: "Number of Diverted Airport Landings".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DivAirportLandings |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 0.00 |

**52. Wrong type: DepTime** (1). DepTime (double): a clock time (hhmm) stored as a decimal number, while CRSDepTime is a whole number. Dictionary: "Actual Departure Time (local time: hhmm)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DepTime |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,157.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,157.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,153.00 |

**53. Wrong type: ArrTime** (1). ArrTime (double): a clock time (hhmm) stored as a decimal number, while CRSArrTime is a whole number. Dictionary: "Actual Arrival Time (local time: hhmm)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | ArrTime |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,256.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,258.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,302.00 |

**54. Wrong type: WheelsOff** (1). WheelsOff (double): a clock time (hhmm) stored as a decimal number. Dictionary: "Wheels Off Time (local time: hhmm)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | WheelsOff |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,211.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,210.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,211.00 |

**55. Wrong type: WheelsOn** (1). WheelsOn (double): a clock time (hhmm) stored as a decimal number. Dictionary: "Wheels On Time (local time: hhmm)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | WheelsOn |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,249.00 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,246.00 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,251.00 |

**56. Wrong type: CRSDepTime** (1). CRSDepTime (int64): a clock time (hhmm) stored as a plain number, so 1259 -> 1300 looks like a gap of 41. Dictionary: "CRS Departure Time (local time: hhmm)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | CRSDepTime |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,202 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,202 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,202 |

**57. Wrong type: CRSArrTime** (1). CRSArrTime (int64): a clock time (hhmm) stored as a plain number. Dictionary: "CRS Arrival Time (local time: hhmm)".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | CRSArrTime |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,304 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,304 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,304 |

**58. Wrong type: DOT_ID_Marketing_Airline** (1). DOT_ID_Marketing_Airline (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DOT_ID_Marketing_Airline |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 19,790 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 19,790 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 19,790 |

**59. Wrong type: DOT_ID_Operating_Airline** (1). DOT_ID_Operating_Airline (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "An identification number assigned by US DOT to identify a unique airline (carrier). A unique airline (carrier) is defined as one holding and reporting under the same DOT certificate regardless of its Code, Name, or holding company/corporation.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DOT_ID_Operating_Airline |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 20,363 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 20,363 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 20,363 |

**60. Wrong type: OriginAirportID** (1). OriginAirportID (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Origin Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | OriginAirportID |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 10,146 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 10,146 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 10,146 |

**61. Wrong type: OriginAirportSeqID** (1). OriginAirportSeqID (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Origin Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | OriginAirportSeqID |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,014,602 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,014,602 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,014,602 |

**62. Wrong type: OriginCityMarketID** (1). OriginCityMarketID (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Origin Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | OriginCityMarketID |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 30,146 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 30,146 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 30,146 |

**63. Wrong type: OriginStateFips** (1). OriginStateFips (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Origin Airport, State Fips".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | OriginStateFips |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 13 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 13 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 13 |

**64. Wrong type: OriginWac** (1). OriginWac (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Origin Airport, World Area Code".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | OriginWac |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 34 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 34 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 34 |

**65. Wrong type: DestAirportID** (1). DestAirportID (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Destination Airport, Airport ID. An identification number assigned by US DOT to identify a unique airport. Use this field for airport analysis across a range of years because an airport can change its airport code and airport codes can be reused.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DestAirportID |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 10,397 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 10,397 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 10,397 |

**66. Wrong type: DestAirportSeqID** (1). DestAirportSeqID (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Destination Airport, Airport Sequence ID. An identification number assigned by US DOT to identify a unique airport at a given point of time. Airport attributes, such as airport name or coordinates, may change over time.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DestAirportSeqID |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1,039,707 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1,039,707 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1,039,707 |

**67. Wrong type: DestCityMarketID** (1). DestCityMarketID (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Destination Airport, City Market ID. City Market ID is an identification number assigned by US DOT to identify a city market. Use this field to consolidate airports serving the same city market.".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DestCityMarketID |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 30,397 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 30,397 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 30,397 |

**68. Wrong type: DestStateFips** (1). DestStateFips (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Destination Airport, State Fips".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DestStateFips |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 13 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 13 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 13 |

**69. Wrong type: DestWac** (1). DestWac (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Destination Airport, World Area Code".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DestWac |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 34 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 34 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 34 |

**70. Wrong type: DistanceGroup** (1). DistanceGroup (int64): an identification number or code stored as a number, so it can be averaged by mistake. Dictionary: "Distance Intervals, every 250 Miles, for Flight Segment".

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | DistanceGroup |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 1 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 1 |

**71. Not in the data dictionary: Airline** (1). Airline appears in every file but not in readme.html.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | Airline |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | Endeavor Air Inc. |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | Endeavor Air Inc. |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | Endeavor Air Inc. |

**72. Not in the data dictionary: __index_level_0__** (1). __index_level_0__ appears in every file but not in readme.html.

| file | row | FlightDate | Operating_Airline | Flight_Number_Operating_Airline | Origin | Dest | CRSDepTime | __index_level_0__ |
|---|---|---|---|---|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 9E | 3,298 | ABY | ATL | 1,202 | 0 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 9E | 3,298 | ABY | ATL | 1,202 | 1 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 9E | 3,298 | ABY | ATL | 1,202 | 2 |

**73. Dictionary gives no coding: DayOfWeek** (1). readme.html says only "Day of Week". The coding (Monday = 1 ... Sunday = 7) is in BTS Technical Directive 27, field F (data_provenance.md, B3).

| file | row | FlightDate | DayOfWeek |
|---|---|---|---|
| Combined_Flights_2018.parquet | 0 | 2018-01-23 | 2 |
| Combined_Flights_2018.parquet | 1 | 2018-01-24 | 3 |
| Combined_Flights_2018.parquet | 2 | 2018-01-25 | 4 |

