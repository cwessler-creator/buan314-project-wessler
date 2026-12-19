# Model interpretation

The analyst's interpretation of the two models fitted on 58,456 airport-days (estimates in output/tables/13_share_late_estimates.csv and output/tables/14_bad_day_estimates.csv). Written by the analyst on 2026-12-18. Two changes made on the analyst's instruction the same day: sentences 7, 8, 10 and 11 reworded to match sentences 1-5, and the note on day and month differences added after sentences 6 and 12.

## Regression model (predicting share late)

1. Keeping all other predictors constant, an airport-day with a 7-day average share late (ending 2 days earlier) that is 1 percentage point higher has a predicted share late that is 0.41 percentage points higher (slope 0.413552).
2. Holding the other variables constant, an airport-day with a share late 2 days earlier that is 1 percentage point higher has a predicted share late that is 0.16 percentage points higher (slope 0.159891).
3. Holding the other predictors constant, an airport-day with an average delay 2 days earlier that is 1 minute longer has a predicted share late that is 0.04 percentage points lower (slope -0.000400).
4. Holding the other predictors constant, an airport-day with a share cancelled 2 days earlier that is 1 percentage point higher has a predicted share late that is 0.01 percentage points higher (slope 0.014086); this slope cannot be told apart from zero (p = 0.23).
5. Holding the other predictors constant, an airport-day with 100 additional scheduled departures has a predicted share late that is 0.28 percentage points higher (slope 0.0000284).
6. Days and months: The predicted share late on each day or month is compared with Monday or January, respectively, while keeping the other predictors constant. Days: Tuesday -3.08, Wednesday -2.61, Thursday +0.96, Friday +1.26, Saturday -2.10, Sunday +0.04 percentage points. Months: February +2.14, March +0.32, April +1.29, May +1.42, June +3.63, July +2.11, August +1.37, September -1.89, October +0.46, November -1.60, December +2.71 percentage points.

Some day and month differences cannot be told apart from zero at the 5% level: Sunday and March in the share late model; Sunday, March, April, May, July, August and October in the bad-day model.

## Classification model (probability of a bad day)

7. Holding all other predictors constant, an airport-day with a 7-day average share late that is 1 percentage point higher has a predicted probability of a bad day that is 1.06 percentage points higher (slope 1.062642).
8. Holding the other variables constant, an airport-day with a share late 2 days earlier that is 1 percentage point higher has a predicted probability of a bad day that is 0.37 percentage points higher (slope 0.374775).
9. Holding the other predictors constant, an average delay 2 days earlier that is 1 minute longer is associated with a predicted probability of a bad day that is 0.11 percentage points lower (slope -0.001073).
10. Holding the other predictors constant, an airport-day with a share cancelled 2 days earlier that is 1 percentage point higher has a predicted probability of a bad day that is 0.11 percentage points higher (slope 0.105075).
11. Holding all other predictors constant, an airport-day with 100 additional scheduled departures has a predicted probability of a bad day that is 0.40 percentage points higher (slope 0.0000404).
12. Days and months: Each coefficient compares the predicted probability of a bad day with Monday or January, respectively, while holding the other predictors constant. Days: Tuesday -5.26, Wednesday -4.18, Thursday +2.10, Friday +1.91, Saturday -2.69, Sunday +0.19 percentage points. Months: February +2.66, March -0.74, April +1.17, May -0.54, June +3.69, July +1.25, August -0.21, September -2.82, October -0.07, November -4.17, December +4.16 percentage points.

Some day and month differences cannot be told apart from zero at the 5% level: Sunday and March in the share late model; Sunday, March, April, May, July, August and October in the bad-day model.

## Closing statement

These results represent associations based on the same 58,456 airport-days used to fit the models. They do not establish cause and effect or demonstrate how accurately the models would predict future airport-days.

## Opposite signs, in my words

1. The average delay two days before departure moves closely with the share of flights delayed two days before (r = 0.89). Since that share is already controlled for, the delay coefficient only captures the less common days when the two measures do not move together. Its negative sign reflects those situations and does not suggest that longer delays lead to fewer late departures.

2. Each monthly coefficient compares that month to January while holding the delay history constant. October's historical delay average is much lower than January's (7-day average of 15.76% vs. 21.07%), but its share of late departures is relatively closer (16.94% vs. 19.09%), which helps explain why October's coefficient is positive.

Numbers behind this section (checked by Claude, 2026-12-18): r = 0.8858 between mean_delay_lag2 and share_late_lag2 (58,521 rows; output/tables/12_candidate_pairs.csv). Means over the 58,456 fitted airport-days: January 7-day average share late 21.07% and share late 19.09% (4,582 airport-days); October 15.76% and 16.94% (4,588 airport-days).

---

## Check against the estimates (by Claude, 2026-12-18)

Checked the original 12 sentences and closing statement against output/tables/13_share_late_estimates.csv and output/tables/14_bad_day_estimates.csv at full precision, for five kinds of error: a slope in the wrong units; a percentage-point change read as a percent change; a missing "holding the other predictors fixed"; an association treated as a cause; a claim that the model will predict new cases as well as it fits these. None was found.

| # | Estimate the sentence depends on (p-value where quoted) | Stated | Check |
|---|---|---|---|
| 1 | share_late_7d_lag2, model 1: 0.4135523 | 0.41 pp | 0.01 x 0.41355 = 0.0041 share = 0.41 pp: correct |
| 2 | share_late_lag2, model 1: 0.1598907 | 0.16 pp | correct |
| 3 | mean_delay_lag2, model 1: -0.0004005 | -0.04 pp per minute | correct |
| 4 | cancel_share_lag2, model 1: 0.0140862, p = 0.2296 | 0.01 pp; p = 0.23 | 0.014 pp, rounds to 0.01: correct |
| 5 | flights_scheduled, model 1: 0.0000284 | 0.28 pp per 100 | 100 x 0.0000284 = 0.0028 = 0.28 pp: correct |
| 6 | Days, model 1: Tue -0.0308160, Wed -0.0260513, Thu +0.0095633, Fri +0.0125691, Sat -0.0210099, Sun +0.0004425 (p = 0.786) | all six | correct |
| 6 | Months, model 1: Feb +0.0213578, Mar +0.0032052 (p = 0.147), Apr +0.0129453, May +0.0141951, Jun +0.0362885, Jul +0.0211167, Aug +0.0137306, Sep -0.0189473, Oct +0.0045867 (p = 0.040), Nov -0.0159665, Dec +0.0271499 | all eleven | correct (Dec 2.7150 pp rounds to 2.71) |
| 7 | share_late_7d_lag2, model 2: 1.0626419 | 1.06 pp | correct |
| 8 | share_late_lag2, model 2: 0.3747754 | 0.37 pp | correct |
| 9 | mean_delay_lag2, model 2: -0.0010735 | -0.11 pp per minute | correct |
| 10 | cancel_share_lag2, model 2: 0.1050749 (p = 0.006) | 0.11 pp | correct |
| 11 | flights_scheduled, model 2: 0.0000404 (full value 0.00004041) | 0.40 pp per 100 | correct |
| 12 | Days, model 2: Tue -0.0525501, Wed -0.0417995, Thu +0.0209937, Fri +0.0191450, Sat -0.0269383, Sun +0.0019032 (p = 0.719) | all six | correct (Tue -5.2550 pp rounds to -5.26) |
| 12 | Months, model 2: Feb +0.0266212, Mar -0.0073719 (p = 0.304), Apr +0.0116818 (p = 0.105), May -0.0053754 (p = 0.454), Jun +0.0369050, Jul +0.0124506 (p = 0.060), Aug -0.0021167 (p = 0.768), Sep -0.0282188, Oct -0.0007274 (p = 0.920), Nov -0.0416988, Dec +0.0416277 | all eleven | correct |
| Closing | Rows used by both models: 58,456 | 58,456 | correct |

Points raised in the check, both since addressed by the analyst's two changes above:
- Borderline wording: sentences 7, 8, 10 and 11 said "a 1 percentage point increase in ...", which can read as one airport changing over time (leaning toward a cause), while the models compare different airport-days. They now use the comparison wording of sentences 1-5.
- Outside the five checks: sentence 4 noted a slope that cannot be told apart from zero, but sentences 6 and 12 did not note the day and month terms with p-values above 0.05 (listed with their p-values in the table). The note after sentences 6 and 12 now does.
