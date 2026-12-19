# Model plan

Choices made by the analyst on 2026-12-18, saved before any model is fitted. Evidence for each candidate: output/tables/12_numeric_candidates.csv, 12_categorical_candidates.csv, 12_candidate_pairs.csv (scripts/12_predictor_candidates.py).

## Models

| Model | Target | Kind | Rows |
|---|---|---|---|
| 1 | share_late (share of operated departures arriving 15+ minutes late, 0 to 1) | Ordinary linear regression | 58,456 airport-days |
| 2 | bad_day (1 if share_late is 0.30 or more, else 0) | Linear probability model (ordinary linear regression on a 0/1 target) | 58,456 airport-days (8,922 bad days) |

Rows: the 58,456 airport-days where the target and all seven predictors are present. No rows are removed from data/processed/airport_days.parquet (58,534 rows); the 78 left out of the fits are 13 with no outcome and 65 with an outcome but a missing history measure (all 65 lack the 7-day average). Approved by the analyst 2026-12-18; recorded in documentation/wrangling_log.md.

## Predictors (the same seven in both models)

The seven named in the predictive problem statement. All are known the afternoon before the flight date.

| # | Predictor | Enters as | Analyst's expectation (own words) |
|---|---|---|---|
| 1 | share_late_7d_lag2 | Numeric | "an airport that has been running late over the past week tends to keep running late, so a higher value should mean a higher share late and more bad days." |
| 2 | share_late_lag2 | Numeric | "a recent late day should carry over, so a higher value should mean more lateness." |
| 3 | mean_delay_lag2 | Numeric | "longer recent delays should mean more lateness. I keep it even though it correlates 0.89 with share_late_lag2, because my statement names it; I will watch its coefficient for signs of overlap." |
| 4 | cancel_share_lag2 | Numeric | "recent cancellations suggest weather or operational trouble that may continue, so a higher value should mean more lateness." |
| 5 | flights_scheduled | Numeric | "busier airport-days leave less slack, so more flights should mean slightly more lateness." |
| 6 | day_of_week | Category (7 levels; 6 yes-or-no columns) | "Thursdays and Fridays should be later and Tuesdays less late." |
| 7 | month | Category (12 levels; 11 yes-or-no columns) | "June, July and December should be later and September and other fall months less late." |

Left out by the analyst: origin ("because my statement does not name it"). Also not used: every same-day measure (not known at the moment of prediction), and the other target.

Known overlap: share_late_lag2 and mean_delay_lag2, r = 0.8858 (58,521 rows; output/tables/12_candidate_pairs.csv). Kept by the analyst's choice.

Baseline categories (chosen by the analyst 2026-12-18): Monday (day_of_week = 1) and January (month = 1). Each other day's and month's coefficient is read as the difference from Monday or from January, with the other predictors held the same.

Status: model 1 (share_late) fitted 2026-12-18 by scripts/13_model_share_late.py: R-squared 0.2018, RMSE 10.47 percentage points, 58,456 rows (output/tables/13_share_late_*). Model 2 (bad_day) fitted 2026-12-18 by scripts/14_model_bad_day.py: linear probability model, R-squared 0.1073, 58,456 rows, cutoff 0.5 (output/tables/14_bad_day_*).
