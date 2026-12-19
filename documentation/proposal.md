# Proposal: Problem Statements and Viability Scorecard

## Problem statements

The analyst's final wording, approved 2026-11-30 after the Prompt 1.4 check. Saved word for word on 2026-12-18; the other columns are left blank.

| Version | Decision-maker | Decision or need | Outcome measure (units) | Scope (one row, population, place, period) | Value | Statement |
|---|---|---|---|---|---|---|
| Descriptive |  |  |  |  |  | An airline's operations control manager needs to compare the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay (minutes, early arrivals counted as negative) across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022, to identify which airports, days and months have the highest percentages, as a guide for staging reserve crews. |
| Predictive |  |  |  |  |  | The day before each flight date, an airline's operations control manager wants to use the number of flights scheduled, the day of week, the month, and each large U.S. airport's delay history through two days before the flight date (7-day average percentage late, and the percentage late, average delay and cancellation percentage two days before) to forecast two outcomes for each airport on the following day: the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late (regression) and whether 30% or more of them will arrive 15 or more minutes late (bad day: yes or no; classification), so that reserve crews can be staged a day ahead. The analysis covers all reporting carriers' departures from large U.S. airports averaging 50 or more scheduled departures per day, in 2019 and June 2021 through July 2022. |
| Prescriptive |  |  |  |  |  | Using the regression's predicted percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late, how many reserve crews should an airline's operations control manager stage at each large U.S. airport (averaging 50 or more scheduled departures per day) for the following day to minimize the number of forecast late-arriving departures remaining after crews are staged? The forecasts cover all reporting carriers in 2019 and June 2021 through July 2022, one airport on one day at a time. The manager has a maximum pool of 20 reserve crews available nationwide and can stage no more than 3 crews at any one airport. For planning purposes, assume the first crew at an airport prevents 10% of its forecast late-arriving departures, the second 6% and the third 3%, where forecast late-arriving departures are the predicted percentage times the flights scheduled (which include flights that are later cancelled or diverted). |

## Variables each statement needs

| Version | Outcome | Drivers | Decision variable |
|---|---|---|---|

## Viability scorecard

| Criterion | Score (pass / concern / fail) | Evidence | What would resolve it |
|---|---|---|---|
