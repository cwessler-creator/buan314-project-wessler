# BUAN 314 Final Project

**Author:** Caden Wessler
**Course:** BUAN 314, exploratory data analysis

## Problem statements

**Descriptive.** An airline's operations control manager needs to compare the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late and the average arrival delay (minutes, early arrivals counted as negative) across large U.S. airports (averaging 50 or more scheduled departures per day), days of the week, and months, using airport-day data for all reporting carriers from 2019 and June 2021 through July 2022, to identify which airports, days and months have the highest percentages, as a guide for staging reserve crews.

**Predictive.** The day before each flight date, an airline's operations control manager wants to use the number of flights scheduled, the day of week, the month, and each large U.S. airport's delay history through two days before the flight date (7-day average percentage late, and the percentage late, average delay and cancellation percentage two days before) to forecast two outcomes for each airport on the following day: the percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late (regression) and whether 30% or more of them will arrive 15 or more minutes late (bad day: yes or no; classification), so that reserve crews can be staged a day ahead. The analysis covers all reporting carriers' departures from large U.S. airports averaging 50 or more scheduled departures per day, in 2019 and June 2021 through July 2022.

**Prescriptive.** Using the regression's predicted percentage of operated departures (flights not cancelled or diverted) arriving 15 or more minutes late, how many reserve crews should an airline's operations control manager stage at each large U.S. airport (averaging 50 or more scheduled departures per day) for the following day to minimize the number of forecast late-arriving departures remaining after crews are staged? The forecasts cover all reporting carriers in 2019 and June 2021 through July 2022, one airport on one day at a time. The manager has a maximum pool of 20 reserve crews available nationwide and can stage no more than 3 crews at any one airport. For planning purposes, assume the first crew at an airport prevents 10% of its forecast late-arriving departures, the second 6% and the third 3%, where forecast late-arriving departures are the predicted percentage times the flights scheduled (which include flights that are later cancelled or diverted).

(Approved wording of 2026-11-30, also in [documentation/proposal.md](documentation/proposal.md).)

## Deliverables

| Deliverable | Link |
|---|---|
| Static report (PDF) | [report/BUAN_314_Final_Project.pdf](report/BUAN_314_Final_Project.pdf) (compiled in Overleaf from `report/static/`, 29 pages) |
| Interactive report | [https://cwessler-creator.github.io/buan314-project-wessler/](https://cwessler-creator.github.io/buan314-project-wessler/) (GitHub Pages, from `docs/index.html` on the `main` branch) |
| Slides (PDF) | [presentation/slides.pdf](presentation/slides.pdf) (11 slides, beamer, written by step 19 from `presentation/slides.tex`) |
| Postmortem | [documentation/postmortem.md](documentation/postmortem.md) |

## Data

- **Source.** "Flight Status Prediction" by Rob Mulla on Kaggle, version 4 (2022-10-07): <https://www.kaggle.com/datasets/robikscube/flight-delay-dataset-20182022>. It republishes the U.S. Department of Transportation, Bureau of Transportation Statistics, Marketing Carrier On-Time Performance data, January 2018 to July 2022 (last date measured from the 2022 file). Five parquet files (one per year, 29,193,782 flights, 62 columns) and the data dictionary `readme.html`.
- **License.** The Kaggle copy is CC0 Public Domain. Neither publisher states BTS terms of use or a requested citation (checked 2026-12-20; see the provenance file).
- **How to obtain it.** You do not download anything by hand: step 01 (`scripts/01_download_data.py`) fetches the six files from Kaggle's public address into `data/raw/`, with no account, sign-in or key, checks each against Kaggle's size and checksum, and makes them read-only. About 1.1 GB; an internet connection is needed for that step. Files already in `data/raw/` that match are not downloaded again.
- Full provenance, checksums and known limits: [documentation/data_provenance.md](documentation/data_provenance.md).

## Software

- **Python 3.11 or newer** (run with 3.11.5). The project uses only Python.
- Python packages, versions as run (listed in [requirements.txt](requirements.txt)): pandas 3.0.1, numpy 2.4.3, pyarrow 26.0.1, matplotlib 3.10.8, scipy 1.17.1. These are every package the scripts load; the full record, with the scripts that load each and how to restore them, is in [documentation/software_versions.txt](documentation/software_versions.txt), written by `scripts/record_versions.py`.
- About 3 GB of free disk space (1.1 GB raw data plus the processed files).
- The static report is LaTeX, compiled in Overleaf; the interactive report is one HTML file that opens in any web browser. Neither is needed to run the analysis.

## How to run everything

Assumes only Python is installed. Commands are typed in a terminal (Terminal on a Mac, PowerShell on Windows). On Windows, type `python` where it says `python3`.

1. **Check your Python.** Run `python3 --version`. It must say 3.11 or newer. If it says something older (a Mac's built-in Python is 3.9), install Python 3.11 or newer from <https://www.python.org/downloads/> and, in the steps below, type `python3.11` (or the version you installed) where it says `python3`.
2. **Get the project and go into its folder.** Either use the green **Code** button, then **Download ZIP**, unzip it, and run `cd buan314-project-wessler-main`; or run `git clone https://github.com/cwessler-creator/buan314-project-wessler.git` and then `cd buan314-project-wessler`.
3. **Make a fresh environment and install the packages.** Run `python3 -m venv .venv`, then turn it on with `source .venv/bin/activate` (Mac or Linux) or `.venv\Scripts\activate` (Windows), then run `python -m pip install -r requirements.txt`. The fresh environment keeps these package versions apart from anything else on the computer and avoids the "externally-managed-environment" error some Pythons give.
4. **Run every step in order:** `python scripts/run_all.py`, in the same terminal with the environment still on (the prompt starts with `(.venv)`). It downloads the data in step 01, reports each step as it finishes, and stops with a message if one fails.
5. **Check the end of the run.** It lists every file written, and the same report is saved in `output/run_all_log.txt`. Tables are in `output/tables/`, figures in `output/figures/`.

**Expected run time:** about 4 minutes the first time, including the 1.1 GB download in step 01 (247 seconds in a fresh copy on the author's Mac, measured 2026-12-19, of which the download took 81 seconds; allow longer on a slower connection). About 3 minutes on later runs, when the data are already there (157 seconds). The slowest other steps are 03, the audit, about 1 minute, and 06, the cleaning, about 30 seconds. Each step's time is in `output/run_all_log.txt`.

## Folder map

| Folder or file | Contents |
|---|---|
| `README.md` | This page |
| `requirements.txt` | Python packages and versions |
| `data/raw/` | The six downloaded files, exactly as published; never edited; kept out of Git (written by step 01) |
| `data/processed/` | Files the scripts build: the appended and de-duplicated flight tables (steps 02, 04), `airport_days.parquet`, the analysis file of 58,534 airport-days (step 06), and its CSV copy (step 09); kept out of Git |
| `scripts/` | The numbered scripts, `figure_style.py` (shared figure style), `run_all.py` (the master script) and `record_versions.py` (records Python and package versions) |
| `output/tables/` | Every summary table, model table and check, named after the step that wrote it |
| `output/figures/` | Report figures (PNG and PDF, 6.5 inches wide), named after the sub-question or model |
| `documentation/` | Proposal, data provenance, data audit, cleaning plan, codebook, wrangling log, EDA plan, interactive plan, model plan, model interpretation, prompt log, postmortem |
| `docs/` | The interactive report (`index.html`: one hand-written file with its own styling, script and data; its data block is written by step 18), its color file and a copy of its data (`page_data.json`), for GitHub Pages |
| `report/static/` | LaTeX source of the static report: `main.tex`, `references.bib`, `sections/` (the text), and `tables/` and `figures/` (written by step 16). To compile, upload the folder to Overleaf and compile `main.tex` |
| `presentation/` | Slides: `slides.tex` (beamer source), `slides.pdf` and copies of the figures they use, all written by step 19. To compile in Overleaf, upload the folder and compile `slides.tex` |
| `scratch/` | Quick trials; kept out of Git |
| `.venv/` | The Python environment made in step 3 of the run instructions; kept out of Git |
| `.githooks/` | A check that blocks committing any file over 50 MB (turn on with `git config core.hooksPath .githooks`) |

## Scripts

Run in this order by `scripts/run_all.py`. Each line is taken from the description at the top of the script.

| Step | Script | What it does | Reads | Writes |
|---|---|---|---|---|
| 01 | `01_download_data.py` | Downloads the five yearly flight files and the data dictionary from Kaggle, checks each against Kaggle's size and checksum, makes them read-only, and records provenance | Kaggle (internet) | `data/raw/*`; the generated section of `documentation/data_provenance.md`; `output/tables/01_first_five_rows.csv` |
| 02 | `02_append_flights.py` | Appends the 2019-2022 flights to the 2018 flights, keeping the 10 chosen columns, values unchanged | `data/raw/` | `data/processed/flights_2018_2022.parquet` |
| 03 | `03_audit_raw_data.py` | Audits the raw data: a profile of every column, then problems with counts and examples, and flights per month in 2018 as a share of 2019 (report only) | `data/raw/` | `documentation/data_audit.md`; `output/tables/03_flights_per_month_2018_vs_2019.csv` |
| 04 | `04_remove_duplicates.py` | Keeps one copy of each of the 7 duplicated flights (the copy that flew) | step 02 output | `data/processed/flights_2018_2022_dedup.parquet`; `output/tables/04_duplicates_kept_and_removed.csv` |
| 05 | `05_cleaning_plan_counts.py` | Counts how many rows or values each cleaning-plan option would affect (report only) | step 04 output; arrival-time columns of `data/raw/` | `output/tables/05_cleaning_plan_counts.csv` |
| 06 | `06_clean_data.py` | Applies the 21 approved cleaning steps to the raw files, checking every row count against step 05, and builds one row per large airport per day | `data/raw/`; step 05 table | `data/processed/airport_days.parquet`; `output/tables/06_cleaning_steps.csv`; the script-06 rows of `documentation/wrangling_log.md` |
| 07 | `07_write_codebook.py` | Writes the codebook from the processed file and the publisher's dictionary | `airport_days.parquet`; `data/raw/readme.html` | `documentation/codebook.md` |
| 08 | `08_validate.py` | Validates the processed data against the codebook and wrangling log; stops if any test fails (checks only) | `airport_days.parquet`; codebook; wrangling log; raw file metadata | nothing |
| (style) | `figure_style.py` | The shared figure style: writes the colors for the HTML report, checks the palette under color-vision deficiency, draws a style sample | none | `docs/figure_colors.json`, `docs/figure_colors.css`; `output/tables/figure_palette_check.csv`; `output/figures/00_style_sample.*` |
| 09 | `09_explore.py` | Summary tables for the EDA sub-questions, the correlation matrix and the heat map | `airport_days.parquet`; codebook | `output/tables/09_*.csv`; `output/figures/09_corr_heatmap.*`; `data/processed/airport_days.csv`; the heat map's slide version, `output/figures/slide_09_corr_heatmap.png` and `.pdf` |
| 10 | `10_alternative_checks.py` | Three checks on alternative explanations: month mix, airline mix and location, measurement (report only) | `airport_days.parquet`; columns of the 2019, 2021, 2022 raw files | `output/tables/10_*.csv` |
| 11 | `11_figures.py` | The report figures, one per sub-question | `airport_days.parquet`; codebook | `output/figures/fig_q*.*`; slide versions of Figures 2 to 5, `output/figures/slide_fig_q*.png` and `.pdf` (drawn at slide size without their own title and caption, for step 19) |
| 12 | `12_predictor_candidates.py` | Evidence for candidate predictors of share_late and bad_day (report only) | `airport_days.parquet` | `output/tables/12_*.csv` |
| 13 | `13_model_share_late.py` | Ordinary linear regression of share_late on the seven chosen predictors | `airport_days.parquet` | `output/tables/13_*`; `output/figures/fig_m1_*` |
| 14 | `14_model_bad_day.py` | Linear probability model of bad_day on the same predictors, with the coding check and the 0.5-cutoff table | `airport_days.parquet` | `output/tables/14_*`; `output/figures/fig_m2_*` |
| 15 | `15_case_predictions.py` | Both models' predictions for three cases, each value checked against the data's range | `airport_days.parquet`; step 13 and 14 estimates | `output/tables/15_*.csv` |
| 16 | `16_report_files.py` | Generated files of the static report: LaTeX tables built from the saved model tables, the codebook and wrangling log as appendix tables, and copies of the figures it uses | step 13, 14 and 15 tables; `documentation/codebook.md`, `documentation/wrangling_log.md`; step 09-14 figures | `report/static/tables/*.tex`, `report/static/figures/*.pdf`, `output/tables/16_report_numbers.csv` (numbers the report text uses that no earlier table stores) |
| 17 | `17_number_audit.py` | Number audit: every number in the report text with its sentence, source file and cell, checked against that file | `report/static/` text; `output/tables/*`; `documentation/wrangling_log.md` | `documentation/number_audit.md` |
| 18 | `18_page_data.py` | Data file for the interactive report: exactly the summaries each view in `documentation/interactive_plan.md` needs (hexagon counts, bin counts, group means and percentiles, correlations, explorer sums), with codebook labels | `airport_days.parquet`; `documentation/codebook.md`; step 13 model design; `docs/index.html` | `docs/page_data.json`; the data block inside `docs/index.html` (between the PAGE DATA markers) |
| 19 | `19_slides.py` | Slide deck (beamer): about 10 slides from the report's sentences, shortened, with the slide versions of report Figures 2 to 6 (from steps 09 and 11); every number read from the same tables as the report. Compiles the PDF when LaTeX with the beamer class is installed; otherwise compile `presentation/slides.tex` in Overleaf | `output/tables/*`; `output/figures/slide_*.pdf`; `report/static/main.tex`, `references.bib` and `sections/04_exploration.tex`; `documentation/codebook.md` | `presentation/slides.tex`; `presentation/figures/slide_*.pdf`; `presentation/slides.pdf` |

## Use of AI

I used Anthropic's Claude through Claude Code as a support tool during this project. I was responsible for the overall direction of the project, making the main analytical decisions, and reviewing the results. Claude assisted with coding, maintaining project documentation, and explaining technical steps when needed.

The main decisions were made by me. These included selecting the decision-maker and developing the three problem statements, changing the unit of analysis from individual flights to airport-days, making the decisions for each of the 21 data-cleaning steps, creating the exploration plan, deciding what I expected to find before analyzing the data, identifying issues to address in each figure, and selecting the seven predictors and expected direction of their relationships before fitting the models. I also selected the comparison categories.

Claude provided some writing assistance when requested, including an initial draft of the report, some figure titles, parts of the model interpretation and some of the wording in the postmortem. I reviewed and revised this material to make sure it accurately reflected my analysis and understanding of the results. The explanations of the model slopes that went against my original expectations, along with the remaining model interpretation, were written by me.

I also reviewed the work through several checks. These included a validation script comparing the analysis table with the codebook and wrangling log, reviewing each figure against the course standards, checking model predictions manually using the fitted equations, auditing the numbers in the report against the saved tables, and reproducing the project outputs from a fresh copy of the GitHub repository. A record of my prompts, the assistance provided by Claude, and the files changed is available in documentation/prompt_log.md.
