# Postmortem evidence

Counts taken from the record only: the two prompt logs, the two wrangling logs and the two commit histories. No ratings, explanations or judgments.

**Entry numbers.** `A###` is the nth dated row of the earlier project's prompt log (`../buan314-370-project-wessler/documentation/prompt_log.md`, 221 rows, 2026-11-27 to 2026-12-20). `B###` is the nth dated row of this project's `documentation/prompt_log.md` (104 rows, 2026-12-18 to 2026-12-20, before this entry). Count the table rows that start with a date, from the top.

**How each column was counted.**
- **Prompts:** every log row assigned to the task (the lists are at the end). Rows the earlier project logged while relaying work for this project (A128-A221) count under the task they concern. A010 is dated "2026-11-27 to 2026-11-28" in the log and is counted under its first date.
- **Asked again or corrected:** rows where your message repeats an earlier request or changes something I had produced.
- **Checkpoints failed on the first try:** course checkpoint lists where the log records any item not met the first time it was checked.
- **Errors of mine you caught:** errors the log records as pointed out in your message, or in a note you pasted from the other session. Each is quoted below.
- **Sent back to an earlier part:** rows where work on the task changed a file or decision that belongs to an earlier part.

Rows are counted under the task the log row concerns. Where an error came from an earlier task, the quote names that task.

| Task | Prompts (dates, rows per date) | Asked again or corrected | Checkpoints failed on first try | Errors of mine you caught | Sent back to an earlier part |
|---|---|---|---|---|---|
| Brainstorming research questions | 0 (no record) | no record | no record | no record | no record |
| Refining the problem statements | 22 (2026-11-27 (2); 2026-11-29 (4); 2026-11-30 (7); 2026-12-18 (9)) | 0 | no record | 0 | 0 |
| Searching for data | 0 (no record) | no record | no record | no record | no record |
| Checking data viability | 8 (2026-11-27 (5); 2026-12-18 (3)) | 0 | no record | 0 | 1: A006 (2026-11-27) |
| Collecting data and recording provenance | 12 (2026-11-28 (6); 2026-11-30 (4); 2026-12-18 (2)) | 1: A015 (2026-11-28) | no record | 0 | 0 |
| Cleaning and preprocessing | 28 (2026-11-28 (1); 2026-11-29 (15); 2026-11-30 (3); 2026-12-18 (9)) | 0 | no record | 0 | 0 |
| Building the codebook (with the validation script) | 14 (2026-11-30 (6); 2026-12-18 (8)) | 0 | no record | 0 | 1: B016 (2026-12-18) |
| Exploratory analysis | 31 (2026-11-30 (18); 2026-12-02 (1); 2026-12-07 (1); 2026-12-18 (11)) | 0 | no record | 0 | 1: A075 (2026-11-30) |
| Prototyping the visualizations (with the interaction trial and interactive plan) | 52 (2026-11-30 (1); 2026-12-02 (6); 2026-12-17 (9); 2026-12-18 (36)) | 3: A151 (2026-12-18), B028 (2026-12-18), B039 (2026-12-18) | 2: A098 (2026-12-17), B046 (2026-12-18) | 2: A151 and B039 (2026-12-18, one error); B028 (2026-12-18) | 1: B042 (2026-12-18) |
| The interactive HTML report | 33 (2026-12-20 (33)) | 1: B094 (2026-12-20) | 0 of 1: B099 (2026-12-20) met on first try | 1: A207 (2026-12-20) | 2: B085 (2026-12-20), B094 (2026-12-20) |
| Regression models | 32 (2026-12-17 (10); 2026-12-18 (22)) | 0 | 2: A106 (2026-12-17), B061 (2026-12-18; also relayed in A169, 2026-12-18) | 0 | 1: A157 with B049-B051 (2026-12-18) |
| Version control and GitHub (with the Part 3 setup) | 11 (2026-11-27 (3); 2026-11-28 (2); 2026-12-17 (2); 2026-12-18 (4)) | 2: A088 (2026-12-17), A089 (2026-12-17) | no record | 0 | 0 |
| The replication package | 16 (2026-12-17 (7); 2026-12-18 (3); 2026-12-19 (6)) | 0 | 2: A114 (2026-12-17), B067 (2026-12-19) | 0 | 0 |
| The static report in LaTeX | 45 (2026-12-17 (3); 2026-12-18 (20); 2026-12-19 (16); 2026-12-20 (6)) | 2: B075 (2026-12-19), B080 (2026-12-19) | no record | 3: A186 with B075 (2026-12-18, 2026-12-19); B075 (2026-12-19); A182 with B070 (2026-12-18, 2026-12-19) | 2: B069 (2026-12-19), B075 (2026-12-19) |
| Preparing the presentation | 8 (2026-12-20 (8)) | 0 | no record | 0 | 1: B103 with B104 (2026-12-20) |
| Not one of the fifteen tasks | 13 (2026-12-17 (3); 2026-12-18 (7); 2026-12-20 (3)) | 1: A124 (2026-12-18) | - | 0 | - |

## Errors of mine you caught, quoted

1. **Heat map title wording (prototyping the visualizations).** A151, 2026-12-18: "(pasted: the new project's note that the suggested title's "last 7 days" does not match the variable, the 7-day average ending 2 days before)" / "Agreed the note is right and the assistant's suggested wording was imprecise; gave a corrected title sentence." The title had been set in B038, 2026-12-18: "Use this as the heat map title: An airport's last 7 days of delays track its share late (r = 0.39) more closely than its traffic does (r = 0.11)". It was replaced in B039, 2026-12-18: "Use this as the heat map title: An airport's 7-day average share late, ending 2 days before, tracks its share late (r = 0.39) more closely than its traffic does (r = 0.11)".
2. **Dashed-line label in Figure 5, later report Figure 2 (prototyping the visualizations).** A149, 2026-12-18: "Noted one wording point (the dashed line is the mean of all 58,521 airport-days, labeled "All 74 airports")." B028, 2026-12-18: "Figure 5 looks good. One change: label the dashed line "All airport-days: 19.6%" instead of "All 74 airports"."
3. **Titles of the three model figures (the error comes from the regression-models task; caught during the static report).** A186, 2026-12-18: "flagged the three model figures' descriptive titles (course standard 1)". B075, 2026-12-19: "Two figure fixes, then rerun the figures and the report files: 1. Use these as the titles of the three model figures: ..."
4. **Hidden September label in the month-by-month figure (the error comes from the prototyping task; caught during the static report).** A186, 2026-12-18: "the September 2019 label hidden behind the box in the month-by-month figure". B075, 2026-12-19: "In fig_q09, the "September 2019: 13.2% (n = 2,216)" label is partly hidden behind the "Same months compared" box. Move one of them so both can be read."
5. **In-scope count of clock-time mismatches (static report).** A182, 2026-12-18: "gave in-scope wording for the unusual-value counts (0, 376, and 61 from the wrangling log, which the session said had no count)". B070, 2026-12-19: "Corrected my earlier statement that the 107 had no in-scope count (it is 61)."
6. **Figure numbers in the heat map caption (the error comes from the prototyping task; caught during the HTML report).** A207, 2026-12-20: "pointed out that the PDF's heat map image still says "figures 7-9", which in the report means the model figures; gave a fix to send with Card 7". B094, 2026-12-20: "In the heat map prototype (scripts/09_explore.py), change "see figures 7-9" in the caption to "see Figures 3 to 5", to match the report's numbering and the page."

## The other counted rows, quoted

**Asked again or corrected**
- A015, 2026-11-28: "i downloaded the 5 files yestreday" / "Recorded 2026-11-27 as the download date of the five data files."
- A088, 2026-12-17: "no i need you to fix the prompt logs ..." / "Declined to remove prompt log entries or rewrite the GitHub history; offered other options."
- A089, 2026-12-17: "no I need you to wipe it ..." / "Explained how log entries and Git history can be removed, without doing it."
- A124, 2026-12-18: "can you give the full card with the context, ask, contraints and verify" (after A123 gave the cards).
- B080, 2026-12-19: the B077 request sent again / "Already done in commit 9719e7d; confirmed all four parts are in place".
- A151, B028, B039, B075 and B094 are quoted in the errors list above.

**Checkpoints failed on the first try**
- A098, 2026-12-17 (Part 7): "Two open points: figures 5 and 12 have small text for a slide."
- B046, 2026-12-18 (Part 7): "all items met except that figure 4 has not had the formal review (four questions and standards) the other five had."
- A106, 2026-12-17 (Part 8): "1, 3, 4 and 5 met; 2 partly met ...; 6 not met (interpretation not in the analyst's words)."
- B061, 2026-12-18 (Part 8): "mean_delay_lag2 came out opposite in both models; explanation left to the analyst". A169, 2026-12-18, relays the same check: "five of six met".
- A114, 2026-12-17 (Part 9): "2 not met (needs a real classmate; listed seven questions one might ask)".
- B067, 2026-12-19 (Part 9): "listed 4 places a classmate could get stuck; classmate test itself left to the analyst."
- B099, 2026-12-20 (HTML report): every item checked and met.
- No checkpoint list appears in the record for the other tasks.

**Sent back to an earlier part**
- A006, 2026-11-27 (viability to problem statements): "lets do optiion A, so what does that change" / "new unit, aggregation step, new targets ..., new statements".
- A075, 2026-11-30 (exploration to viability): "The Prompt 2.3 matrix was not saved, so rebuilt the 13 comparable pairs from raw".
- B016, 2026-12-18 (codebook to cleaning): "Renamed n_cancelled, n_diverted and n_with_result ... in scripts/06_clean_data.py (where they are created)".
- B042, 2026-12-18 (visualizations to the exploration plan): "Added sub-question 13 to documentation/eda_plan.md", after B040 found the "heat map not tied to a sub-question".
- A157 with B049-B051, 2026-12-18 (models to problem statements): A157 "its documentation/proposal.md holds no problem statements"; B050 saved the statements; B051 "Replaced the problem statement quoted in documentation/eda_plan.md".
- B069, 2026-12-19 (static report to the raw-data audit): "added the 2018-vs-2019 monthly table to scripts/03_audit_raw_data.py".
- B075, 2026-12-19 (static report to the figure and model scripts): quoted above.
- B085, 2026-12-20 (HTML report to the interactive plan): "Added the three model figures to the interactive plan".
- B094, 2026-12-20 (HTML report to the heat map prototype): quoted above.
- B103 with B104, 2026-12-20 (presentation to the figure scripts): "scripts/11_figures.py and scripts/09_explore.py now also save slide versions".
- **Not counted (the record does not say what led to it):** the return to the problem statements in A053-A055, 2026-11-30 ("run prompt 1.4 on my three problem statements").

## Errors of mine in the record that the record does not show you catching (not counted above)

- A013, 2026-11-28: "First stopped, wrongly concluding from header-only requests that Kaggle needs a sign-in; retested". Commit 4f90192, 2026-11-28: "Correct the download instructions in README and project notes".
- A120, 2026-12-18 (number audit): "1 does not (a count of 58,510 where fig_12.csv has 58,521 for the same correlation)".
- A142, 2026-12-18: "corrected the earlier advice to stop using it".
- A168, 2026-12-18: "Corrected the earlier pointer: next is the Part 8 checkpoint".
- A177, 2026-12-18: "an error carried over from the assistant's draft" ("bigger impact").
- B009, 2026-12-18: "Corrected two of my own checks before saving".
- B024, 2026-12-18: "The first thirds colors failed under tritanopia (12.3), so they were replaced".
- B058, 2026-12-18: "corrected my earlier misquote of the bad_day flights_scheduled slope".
- B101, 2026-12-20: "Fixed a first-draft error (49 airports at a 100-departure cutoff; now 74 at 50 ...)".
- Commits with no prompt-log row naming the error: 8551cf9, 2026-12-17 (earlier project), "Correct the days-per-weekday range in the interactive plan"; 5953fa2, 2026-12-19 (this project), "Correct the description of the 78 rows left out of the fits".

## Wrangling logs

Neither wrangling log records a redo caused by an error. This project's log records one change at your request: the step 12 row says the flights_ names "replace n_cancelled, n_diverted, n_with_result at the analyst's request" (B016, 2026-12-18). The earlier project's log notes that `scripts/09_clean_data.py` "gives the same table as rows 1-9 above (scripts 03, 06, 07 and 08)".

## Rows assigned to each task

- **Brainstorming research questions** (0): no record
- **Refining the problem statements** (22): A001, A002, A027, A028, A029, A030, A042, A043, A044, A045, A053, A054, A055, A128, A129, A130, A137, A158, A159, B049, B050, B051
- **Searching for data** (0): no record
- **Checking data viability** (8): A003, A004, A005, A006, A007, A131, A132, A138
- **Collecting data and recording provenance** (12): A013, A014, A015, A016, A017, A018, A049, A050, A051, A052, B005, B006
- **Cleaning and preprocessing** (28): A019, A020, A021, A022, A023, A024, A025, A026, A031, A032, A033, A034, A035, A036, A037, A038, A039, A040, A041, A133, A134, B007, B008, B009, B010, B011, B012, B013
- **Building the codebook (with the validation script)** (14): A046, A047, A048, A056, A057, A058, A135, A136, A139, A140, B014, B015, B016, B017
- **Exploratory analysis** (31): A059, A060, A061, A062, A063, A064, A065, A066, A067, A068, A069, A070, A071, A072, A073, A074, A075, A076, A083, A085, A141, A142, A143, A144, A145, B018, B019, B020, B021, B022, B023
- **Prototyping the visualizations (with the interaction trial and interactive plan)** (52): A077, A078, A079, A080, A081, A082, A084, A087, A092, A093, A094, A095, A096, A097, A098, A099, A146, A147, A148, A149, A150, A151, A152, A153, A154, A155, A156, B024, B025, B026, B027, B028, B029, B030, B031, B032, B033, B034, B035, B036, B037, B038, B039, B040, B041, B042, B043, B044, B045, B046, B047, B048
- **The interactive HTML report** (33): A198, A199, A200, A201, A202, A203, A204, A205, A206, A207, A208, A209, A210, A211, A212, A213, A214, A215, B085, B086, B087, B088, B089, B090, B091, B092, B093, B094, B095, B096, B097, B098, B099
- **Regression models** (32): A100, A101, A102, A103, A104, A105, A106, A107, A108, A109, A157, A160, A161, A162, A163, A164, A165, A166, A167, A168, A169, B052, B053, B054, B055, B056, B057, B058, B059, B060, B061, B062
- **Version control and GitHub (with the Part 3 setup)** (11): A008, A009, A010, A011, A012, A088, A089, B001, B002, B003, B004
- **The replication package** (16): A110, A111, A112, A113, A114, A115, A116, A170, A171, A172, B063, B064, B065, B066, B067, B068
- **The static report in LaTeX** (45): A117, A118, A119, A120, A121, A173, A174, A175, A176, A177, A178, A179, A181, A182, A183, A184, A185, A186, A187, A188, A189, A190, A191, A192, A193, A194, A195, A196, A197, B069, B070, B071, B072, B073, B074, B075, B076, B077, B078, B079, B080, B081, B082, B083, B084
- **Preparing the presentation** (8): A216, A217, A218, B100, B101, B102, B103, B104
- **Not one of the fifteen tasks** (13): A086, A090, A091, A122, A123, A124, A125, A126, A127, A180, A219, A220, A221
