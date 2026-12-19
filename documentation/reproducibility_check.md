# Reproducibility check

Done 2026-12-19. A fresh copy of the repository was cloned from GitHub (commit 39b5fa0) into a temporary folder outside the project. Following only README.md, the packages in requirements.txt were installed into a new, empty Python 3.11.5 environment and `python3 scripts/run_all.py` was run with no other settings. Nothing was copied from the working folder. Step 01 downloaded all six raw files from Kaggle (81 s); the full run took 247 s (4.1 minutes) and wrote 84 files (the 78 of the project run plus the 6 raw files).

Each output file of the fresh copy was compared with the same file in the project folder: byte for byte; parquet files also by contents; PDFs ignoring only the creation date stored inside the file; documents written by the scripts ignoring only the run date. 77 of 78 files match exactly or apart from those dates; the provenance file matches in substance (see its row). No output file exists in one copy and not the other.

| File | Fresh copy matches | How |
|---|---|---|
| `data/processed/airport_days.csv` | yes | identical bytes |
| `data/processed/airport_days.parquet` | yes | identical bytes |
| `data/processed/flights_2018_2022.parquet` | yes | identical bytes |
| `data/processed/flights_2018_2022_dedup.parquet` | yes | identical bytes |
| `output/tables/01_first_five_rows.csv` | yes | identical bytes |
| `output/tables/04_duplicates_kept_and_removed.csv` | yes | identical bytes |
| `output/tables/05_cleaning_plan_counts.csv` | yes | identical bytes |
| `output/tables/06_cleaning_steps.csv` | yes | identical bytes |
| `output/tables/09_corr_matrix.csv` | yes | identical bytes |
| `output/tables/09_corr_pairs_0.2.csv` | yes | identical bytes |
| `output/tables/09_corr_rows_used.csv` | yes | identical bytes |
| `output/tables/09_q01_share_late_distribution.csv` | yes | identical bytes |
| `output/tables/09_q02_mean_delay_distribution.csv` | yes | identical bytes |
| `output/tables/09_q03_bad_day_frequency.csv` | yes | identical bytes |
| `output/tables/09_q04_share_late_vs_mean_delay.csv` | yes | identical bytes |
| `output/tables/09_q05_airports_by_share_late.csv` | yes | identical bytes |
| `output/tables/09_q06_airports_by_mean_delay.csv` | yes | identical bytes |
| `output/tables/09_q07_by_day_of_week.csv` | yes | identical bytes |
| `output/tables/09_q08_by_month.csv` | yes | identical bytes |
| `output/tables/09_q09a_by_year_month.csv` | yes | identical bytes |
| `output/tables/09_q09b_by_period.csv` | yes | identical bytes |
| `output/tables/09_q10_airport_by_day_of_week.csv` | yes | identical bytes |
| `output/tables/09_q11a_airport_by_month.csv` | yes | identical bytes |
| `output/tables/09_q11b_worst_month_per_airport.csv` | yes | identical bytes |
| `output/tables/09_q12a_airport_size_vs_share_late.csv` | yes | identical bytes |
| `output/tables/09_q12b_size_correlation.csv` | yes | identical bytes |
| `output/tables/10_c1a_same_month_by_period.csv` | yes | identical bytes |
| `output/tables/10_c1b_matched_months_by_period.csv` | yes | identical bytes |
| `output/tables/10_c1c_by_month_2019_only.csv` | yes | identical bytes |
| `output/tables/10_c2a_airline_mix_by_airport.csv` | yes | identical bytes |
| `output/tables/10_c2b_airline_mix_summary.csv` | yes | identical bytes |
| `output/tables/10_c2c_same_airlines_ord_atl.csv` | yes | identical bytes |
| `output/tables/10_c2d_size_correlation_variants.csv` | yes | identical bytes |
| `output/tables/10_c3a_departure_vs_arrival_ranking.csv` | yes | identical bytes |
| `output/tables/10_c3b_ranking_agreement.csv` | yes | identical bytes |
| `output/tables/10_c3c_weighted_day_of_week.csv` | yes | identical bytes |
| `output/tables/10_c3d_weighted_month.csv` | yes | identical bytes |
| `output/tables/12_candidate_pairs.csv` | yes | identical bytes |
| `output/tables/12_categorical_candidates.csv` | yes | identical bytes |
| `output/tables/12_numeric_candidates.csv` | yes | identical bytes |
| `output/tables/13_share_late_check_rows.csv` | yes | identical bytes |
| `output/tables/13_share_late_equation.txt` | yes | identical bytes |
| `output/tables/13_share_late_estimates.csv` | yes | identical bytes |
| `output/tables/13_share_late_fit.csv` | yes | identical bytes |
| `output/tables/14_bad_day_coding_check.csv` | yes | identical bytes |
| `output/tables/14_bad_day_confusion.csv` | yes | identical bytes |
| `output/tables/14_bad_day_equation.txt` | yes | identical bytes |
| `output/tables/14_bad_day_estimates.csv` | yes | identical bytes |
| `output/tables/14_bad_day_fit.csv` | yes | identical bytes |
| `output/tables/15_case_predictions.csv` | yes | identical bytes |
| `output/tables/15_case_range_check.csv` | yes | identical bytes |
| `output/tables/figure_palette_check.csv` | yes | identical bytes |
| `output/figures/00_style_sample.pdf` | yes | identical except the PDF creation date |
| `output/figures/00_style_sample.png` | yes | identical bytes |
| `output/figures/09_corr_heatmap.pdf` | yes | identical except the PDF creation date |
| `output/figures/09_corr_heatmap.png` | yes | identical bytes |
| `output/figures/fig_m1_errors_vs_predicted.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_m1_errors_vs_predicted.png` | yes | identical bytes |
| `output/figures/fig_m1_predicted_vs_actual.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_m1_predicted_vs_actual.png` | yes | identical bytes |
| `output/figures/fig_m2_predicted_probability_by_actual.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_m2_predicted_probability_by_actual.png` | yes | identical bytes |
| `output/figures/fig_q04_share_late_vs_mean_delay.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_q04_share_late_vs_mean_delay.png` | yes | identical bytes |
| `output/figures/fig_q05_airports_share_late.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_q05_airports_share_late.png` | yes | identical bytes |
| `output/figures/fig_q07_day_of_week.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_q07_day_of_week.png` | yes | identical bytes |
| `output/figures/fig_q08_month.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_q08_month.png` | yes | identical bytes |
| `output/figures/fig_q09_share_late_by_year_month.pdf` | yes | identical except the PDF creation date |
| `output/figures/fig_q09_share_late_by_year_month.png` | yes | identical bytes |
| `documentation/codebook.md` | yes | identical bytes |
| `documentation/data_audit.md` | yes | identical except the run date |
| `documentation/data_provenance.md` | yes, in substance | same file sizes and SHA-256 checksums for all six raw files; differs only in the run time and the per-file status ("downloaded" at a new time instead of "already present") |
| `documentation/wrangling_log.md` | yes | identical bytes |
| `docs/figure_colors.css` | yes | identical bytes |
| `docs/figure_colors.json` | yes | identical bytes |
