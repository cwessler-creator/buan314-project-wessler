# Proposal: Problem Statements and Viability Scorecard

## Problem statements

The analyst's final wording, approved 2026-11-30 after the Prompt 1.4 check. Saved word for word on 2026-12-18; the other columns are left blank.

| Version | Decision-maker | Decision or need | Outcome measure (units) | Scope (one row, population, place, period) | Value | Statement |
|---|---|---|---|---|---|---|
| Descriptive |  |  |  |  |  | An airline's operations control manager needs to compare the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay (minutes, early arrivals counted as negative) across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022, to identify which airports, days and months have the highest percentages, as a guide for staging reserve crews. |
| Predictive |  |  |  |  |  | The day before each flight date, an airline's operations control manager wants to use the number of flights scheduled, the day of week, the month, and each large U.S. airport's delay history through two days before the flight date (7-day average percentage late, and the percentage late, average delay and cancellation percentage two days before) to forecast two outcomes for each airport on the following day: the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late (regression) and whether 30% or more of them will arrive 15 or more minutes late (bad day: yes or no; classification), so that reserve crews can be staged a day ahead. The analysis covers all reporting carriers' departures from large U.S. airports averaging 50 or more scheduled departures per day, in 2019 and June 2021 through July 2022. |
| Prescriptive |  |  |  |  |  | Using the regression's predicted percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late, how many reserve crews should an airline's operations control manager stage at each large U.S. airport (averaging 50 or more scheduled departures per day) for the following day to minimize the number of forecast late-arriving departures remaining after crews are staged? The forecasts cover all reporting carriers in 2019 and June 2021 through July 2022, one airport on one day at a time. The manager has a maximum pool of 20 reserve crews available nationwide and can stage no more than 3 crews at any one airport. For planning purposes, assume the first crew at an airport prevents 10% of its forecast late-arriving departures, the second 6% and the third 3%, where forecast late-arriving departures are the predicted percentage times the flights scheduled (which include flights that are later cancelled or diverted). |

## Variables each statement needs

From Prompt 1.3 (2026-12-18), updated for the airport-day version.

| Version | Outcome | Drivers | Decision variable |
|---|---|---|---|
| Descriptive | share_late (share of operated departures arriving 15+ minutes late, shown as %); mean_delay (average arrival delay, minutes, early arrivals negative) | Grouping only: origin (74 large airports), day_of_week (Monday = 1 ... Sunday = 7), month, year_month and period (2019; June 2021 to July 2022) | none |
| Predictive | Regression: share_late. Classification: bad_day (1 if 30% or more of operated departures arrive 15+ minutes late, else 0) | The seven named in the statement and chosen for both models (documentation/model_plan.md): share_late_7d_lag2, share_late_lag2, mean_delay_lag2, cancel_share_lag2 (all through two days before), flights_scheduled, day_of_week and month (as categories) | none |
| Prescriptive | Forecast late-arriving departures remaining after crews are staged, summed over airports (forecast late-arriving departures = Model 1's predicted share_late x flights_scheduled) | Model 1's predicted share_late and flights_scheduled per airport for the following day; planning assumptions from the statement: the first, second and third crew at an airport prevent 10%, 6% and 3% of its forecast late-arriving departures | Number of reserve crews staged at each large airport for the following day (whole number, 0 to 3), at most 20 in total |

## Viability scorecard

Scored for the airport-day version chosen on 2026-12-18 ("Option A", after Prompt 2.4 recommended rescoping the flight-level version, which failed on correlation). Evidence from the files in this project as of 2026-12-20.

| Criterion | Score (pass / concern / fail) | Evidence | What would resolve it |
|---|---|---|---|
| Access | Pass | All five files and the data dictionary download by script with no sign-in (scripts/01_download_data.py; documentation/data_provenance.md); a fresh copy of the repository downloaded them again and every output matched (documentation/reproducibility_check.md). | |
| License | Pass | The Kaggle copy is "CC0: Public Domain" (data_provenance.md, K1). BTS states no terms of use on the pages checked (data_provenance.md, License and citation). | |
| Relevance | Pass | Every outcome and driver in the descriptive and predictive statements is a column of data/processed/airport_days.parquet (documentation/codebook.md). Large airports are defined from the data: averaging 50 or more scheduled departures per day, 58,534 airport-days at 74 airports (output/tables/06_cleaning_steps.csv, step 18). History stops two calendar days before each flight date, so no time of day is needed. | |
| Granularity | Pass | One row is one large airport on one day; origin and flight_date identify each row uniquely (scripts/08_validate.py, 30 of 30 checks passed). | |
| Size | Pass | 58,534 airport-days; 58,456 have the target and all seven predictors and are used in both models (78 left out: 13 with the target missing, 65 with a predictor missing) (output/tables/13_share_late_fit.csv). | |
| Variable mix | Pass | 19 columns: 12 numeric measures (among them share_late, mean_delay, flights_scheduled and the four day-before measures), categories origin (74 airports), day_of_week (7) and month (12), and one two-category variable, bad_day: 8,931 of 58,521 airport-days (15.3%) are bad days (output/tables/09_q03_bad_day_frequency.csv; codebook.md). | |
| Correlation | Pass | Measures known the day before, against share_late: 7-day average share late ending 2 days before r = 0.39 (58,456 airport-days); share late 2 days before r = 0.31 (58,510 airport-days); average delay 2 days before r = 0.25 (58,510 airport-days). Against bad_day: r = 0.30 (58,456 airport-days); r = 0.24 (58,510 airport-days); average delay 2 days before r = 0.19 (58,510 airport-days), just under 0.2. Categories: month eta squared 0.0620 with share_late (output/tables/09_corr_matrix.csv, 09_corr_rows_used.csv, 12_categorical_candidates.csv). | |
| Documentation | Pass | readme.html defines every raw column used; it gives no coding for DayOfWeek, which comes from BTS Technical Directive 27 (Monday = 1 ... Sunday = 7; data_provenance.md, B3). The 14 variables made in this project that the dictionary does not define are defined row by row in codebook.md. | |
| Provenance | Pass | Kaggle states the files were "extracted from the Marketing Carrier On-Time Performance (Beginning January 2018) data table" of BTS TranStats; addresses, download times, sizes and SHA-256 checksums are recorded (data_provenance.md). | |
| Privacy and ethics | Pass | No passenger, crew or personal data; rows are airports and days. | |
| Room to grow | Concern | The prescriptive statement's decision (crews per airport) is not in the data: the pool of 20 crews, the cap of 3 per airport and the 10%, 6% and 3% prevented by the first, second and third crew are planning assumptions written into the statement, not measured. | State the assumptions as such (done in the statement), and test how the allocation changes under other values; actual crew effects would need the airline's own operations data. |

**Tally:** 10 pass, 1 concern, 0 fail.
