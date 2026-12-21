# Postmortem evidence

Counted from this project's records only: `documentation/prompt_log.md`, `documentation/wrangling_log.md`, this repository's commit history, and this session's chat history (the saved transcript, from its first message on 2026-12-18 at 1:26 p.m. MST). The earlier project's folder was not used. No ratings, explanations or judgments.

This replaces the first version (commit 99cc427), which also used the earlier project's records. What changed is listed at the end.

**Entry numbers.** `B###` is the nth row of `documentation/prompt_log.md` that starts with a date, counted from the top. B001-B105 were written at the time. B106-B113 are the eight prompts sent before the project rules, added on 2026-12-20 at the end of the log, so they come last although they were sent first. Times are the send times in the chat (MST).

**How each column was counted.**
- **Prompts:** the log rows assigned to the task (lists at the end), plus the chat messages that have no log row of their own (listed below).
- **Asked again or corrected:** your message repeats a request already done, or changes something I produced.
- **Checkpoints failed on the first try:** cards headed "Checkpoint" where the record shows an item not met the first time it was checked.
- **Errors of mine you caught:** your message points out something wrong in my work, or my reply says you found it. Each one is quoted below.
- **Sent back to an earlier part:** work on the task changed a file or decision that belongs to an earlier part.

A row is counted under the task it concerns. Where an error started in an earlier task, its quote names that task.

| Task | Prompts (log date: rows) | Asked again or corrected | Checkpoints failed on first try | Errors of mine you caught | Sent back to an earlier part |
|---|---|---|---|---|---|
| Brainstorming research questions | no record | no record | no record | no record | no record |
| Refining the problem statements | 5 log rows (2026-12-18: 5) | 0 | no record | 0 | 0 |
| Searching for data | 1 log row (2026-12-18: 1) | 0 | no record | 0 | 0 |
| Checking data viability | 5 log rows (2026-12-18: 5) | 0 | no record | 0 | 1: B112 (2026-12-18) |
| Collecting data and recording provenance | 2 log rows (2026-12-18: 2) | 0 | no record | 0 | 0 |
| Cleaning and preprocessing | 7 log rows (2026-12-18: 7) | 0 | no record | 0 | 0 |
| Building the codebook (with the validation script) | 4 log rows (2026-12-18: 4) | 0 | no record | 0 | 1: B016 (2026-12-18) |
| Exploratory analysis | 6 log rows (2026-12-18: 6) | 0 | no record | 0 | 0 |
| Prototyping the visualizations (with the interaction trial and interactive plan) | 25 log rows (2026-12-18: 25); plus 1 chat message with no log row (2026-12-18 22:02 MST) | 1: B028 (2026-12-18) | 1 of 1: B046 (2026-12-18) | 0 | 1: B042 (2026-12-18) |
| The interactive HTML report | 15 log rows (2026-12-20: 15); plus 1 chat message with no log row (2026-12-20 14:59 MST) | 2: B090 (2026-12-20), B094 (2026-12-20) | 0 of 1: B099 (2026-12-20) passed | 1: B094 (2026-12-20) | 2: B085 (2026-12-20), B094 (2026-12-20) |
| Regression models | 11 log row (2026-12-18: 11; the chat shows 10 of them sent 2026-12-19) | 0 | 1 of 1: B061 (2026-12-18 in the log; sent 2026-12-19 14:04) | 0 | 0 |
| Version control and GitHub (with the folder setup) | 3 log rows (2026-12-18: 3) | 0 | no record | 0 | 0 |
| The replication package | 6 log rows (2026-12-19: 6) | 0 | 1 of 1: B067 (2026-12-19) | 0 | 0 |
| The static report in LaTeX | 16 log rows (2026-12-19: 14; 2026-12-20: 2); plus 2 chat messages with no log row (2026-12-20 13:32, 2026-12-20 13:33 MST) | 2: B075 (2026-12-19), B080 (2026-12-19) | no record | 2: B070 (2026-12-19), B075 (2026-12-19) | 2: B069 (2026-12-19), B075 (2026-12-19) |
| Preparing the presentation | 5 log rows (2026-12-20: 5); plus 1 chat message with no log row (2026-12-20 18:22 MST) | 0 | no record | 0 | 1: B103 with B104 (2026-12-20) |
| Not one of the fifteen tasks | 2 log rows (2026-12-18: 1; 2026-12-20: 1); plus 1 chat message with no log row (2026-12-20 18:25 MST, the postmortem card sent a second time) | - | - | - | - |

## The rows added for prompts sent before the rules

| Row | Sent (MST) | Prompt | Task |
|---|---|---|---|
| B106 | 2026-12-18 1:26 p.m. | Prompt 1.3: draft three problem statements | Refining the problem statements |
| B107 | 2026-12-18 1:31 p.m. | Prompt 1.4: check the statements against the five parts | Refining the problem statements |
| B108 | 2026-12-18 1:36 p.m. | Prompt 2.1: search for data sets | Searching for data |
| B109 | 2026-12-18 1:48 p.m. | Prompt 2.2: inspect the five files | Checking data viability |
| B110 | 2026-12-18 1:59 p.m. | Prompt 2.3: correlation matrix | Checking data viability |
| B111 | 2026-12-18 2:17 p.m. | Prompt 2.4: score the eleven criteria | Checking data viability |
| B112 | 2026-12-18 2:25 p.m. | "Option A" | Checking data viability |
| B113 | 2026-12-18 2:27 p.m. | "Update proposal.md" | Checking data viability |

Prompt 3.1 (folder layout, sent 2:30 p.m.) was already in the log as B001, so it was not added again.

## Chat messages with no log row of their own

| Sent (MST) | Message | Counted under |
|---|---|---|
| 2026-12-18 22:02 | "Install plotly" (B044 records "Installed plotly 7.2.0 (approved)") | Prototyping the visualizations |
| 2026-12-20 13:32 | "i dowloaded now what do i do" | The static report in LaTeX |
| 2026-12-20 13:33 | the path of the downloaded PDF, `BUAN_314_Final_Project.pdf` | The static report in LaTeX |
| 2026-12-20 14:59 | the card asking to fetch the published page and check every link ("Constraints: Report only.") | The interactive HTML report |
| 2026-12-20 18:22 | "Something went wrong while you were working. Please continue from where you left off." | Preparing the presentation |
| 2026-12-20 18:25 | the postmortem card, sent a second time after "[Request interrupted by user]" | Not one of the fifteen tasks |

## Dates that differ between the log and the chat

B053-B062 (ten rows for the regression models) are dated 2026-12-18 in the log. The chat shows them sent on 2026-12-19, from 1:00 p.m. (B053) to 2:17 p.m. (B062). Every other row's date matches the chat. The rows were left as they are.

## Errors of mine you caught, quoted

1. **In-scope count of the clock-time mismatches (static report).** B070, 2026-12-19 (sent 3:12 p.m.): "Corrected my earlier statement that the 107 had no in-scope count (it is 61)." My reply in the chat, 3:12 p.m.: "A correction: last time I said the 107 clock mismatches had no in-scope count. That was wrong; the table has it, and it's 61, as you found."
2. **Hidden September label in the month-by-month figure (the error started in prototyping the visualizations; caught during the static report).** B075, 2026-12-19 (sent 3:48 p.m.): "In fig_q09, the "September 2019: 13.2% (n = 2,216)" label is partly hidden behind the "Same months compared" box. Move one of them so both can be read."
3. **Figure numbers in the heat map caption (the error started in prototyping the visualizations; caught during the HTML report).** B094, 2026-12-20 (sent 2:32 p.m.): "In the heat map prototype (scripts/09_explore.py), change "see figures 7-9" in the caption to "see Figures 3 to 5", to match the report's numbering and the page." Commit c0620e3, 2026-12-20: "Fix the heat map caption's figure numbers, and draw Figures 7 and 8 on the page".

## The other counted rows, quoted

**Asked again or corrected**
- B028, 2026-12-18 (sent 9:06 p.m.): "Figure 5 looks good. One change: label the dashed line "All airport-days: 19.6%" instead of "All 74 airports"."
- B075, 2026-12-19 (sent 3:48 p.m.): "Use these as the titles of the three model figures:" (and the label fix quoted above).
- B080, 2026-12-19 (sent 4:17 p.m.): your B077 message sent again / "Already done in commit 9719e7d; confirmed all four parts are in place".
- B090, 2026-12-20 (sent 2:09 p.m.): "For Figure 2's caption: when the toggle shows all 74 airports, change the first sentence to "Figure 2: Mean share late for all 74 airports, with the middle half of each airport's days." Keep my wording for the starting view."
- B094: quoted above.
- **Not counted:** B039, 2026-12-18 (sent 9:42 p.m.) replaced the heat map title you had sent in B038. My reply to B038 had flagged that title: "One wording point, flagged but not changed: the variable behind 0.39 is the 7-day average *ending 2 days before* the airport-day, not the last 7 days up to that day."

**Checkpoints**
- B046, 2026-12-18 (sent 10:13 p.m.), prototyping: "all items met except that figure 4 has not had the formal review (four questions and standards) the other five had." Chat: "Four of the five checkpoint items are met."
- B061, 2026-12-18 in the log (sent 2026-12-19 2:04 p.m.), models: "mean_delay_lag2 came out opposite in both models; explanation left to the analyst". Chat: "Five of the six checkpoint items are met."
- B067, 2026-12-19 (sent 2:39 p.m.), replication: "listed 4 places a classmate could get stuck; classmate test itself left to the analyst." Chat: "Two of the three checkpoint items are met."
- B099, 2026-12-20 (sent 3:01 p.m.), HTML report: chat: "All six checkpoint items pass."
- **Not counted (not headed "Checkpoint"):** B040, 2026-12-18 (sent 9:43 p.m.), the Part 7 requirements check: "heat map not tied to a sub-question".
- No checkpoint appears in the record for the other tasks.

**Sent back to an earlier part**
- B112, 2026-12-18 (sent 2:25 p.m.), viability back to the problem statements: you chose "Option A" after B111's "rescope" recommendation, which proposed revised statements: "Option A: one large airport on one day, predicted the day before".
- B016, 2026-12-18 (sent 6:54 p.m.), codebook back to cleaning: "Renamed n_cancelled, n_diverted and n_with_result to flights_cancelled, flights_diverted and flights_with_result in scripts/06_clean_data.py (where they are created)". Commit 268ca0c, 2026-12-18: "Rename three airport-day counts to the analyst's flights_ names".
- B042, 2026-12-18 (sent 9:51 p.m.), prototyping back to the exploration plan: "Add a sub-question", after B040 found the "heat map not tied to a sub-question".
- B069, 2026-12-19 (sent 3:01 p.m.), static report back to the raw-data audit: "added the 2018-vs-2019 monthly table to scripts/03_audit_raw_data.py".
- B075, 2026-12-19 (sent 3:48 p.m.), static report back to the figure scripts: quoted above.
- B085, 2026-12-20 (sent 1:40 p.m.), HTML report back to the interactive plan: "Added the three model figures to the interactive plan".
- B094, 2026-12-20 (sent 2:32 p.m.), HTML report back to the heat map prototype: quoted above.
- B103 with B104, 2026-12-20 (sent 3:21 and 3:24 p.m.), presentation back to the figure scripts: "scripts/11_figures.py and scripts/09_explore.py now also save slide versions".
- **Not counted (the record does not say what led to it):** B049-B051, 2026-12-18 (sent 10:20-10:27 p.m.), saving the problem statements in documentation/proposal.md; B049 found "its three tables are empty headings (no statements saved)".

## Errors of mine in the record that the record does not show you catching (not counted above)

- B113, 2026-12-18 (sent 2:27 p.m.), chat: "Both corrections I offered turned out to be wrong once I checked your project record."
- B009, 2026-12-18: "Corrected two of my own checks before saving".
- B024, 2026-12-18: "The first thirds colors failed under tritanopia (12.3), so they were replaced".
- B058, 2026-12-18 in the log (sent 2026-12-19 1:50 p.m.): "corrected my earlier misquote of the bad_day flights_scheduled slope".
- B101, 2026-12-20: "Fixed a first-draft error (49 airports at a 100-departure cutoff; now 74 at 50".
- Commit 5953fa2, 2026-12-19, with no log row naming the error: "Correct the description of the 78 rows left out of the fits".

## Wrangling log

It records no redo caused by an error. It records one change at your request: the step 12 row says the flights_ names "replace n_cancelled, n_diverted, n_with_result at the analyst's request" (B016, 2026-12-18).

## What changed from the first version

The first version (commit 99cc427) also counted the earlier project's log (A rows). Those rows are gone. In their place are the eight rows added here and the chat.

| Task | Prompts | Asked again or corrected | Checkpoints failed | Errors you caught | Sent back |
|---|---|---|---|---|---|
| Brainstorming | no record (unchanged) | no record (unchanged) | no record (unchanged) | no record (unchanged) | no record (unchanged) |
| Problem statements | 22 → 5 | 0 (unchanged) | no record (unchanged) | 0 (unchanged) | 0 (unchanged) |
| Searching for data | no record → 1 | no record → 0 | no record (unchanged) | no record → 0 | no record → 0 |
| Data viability | 8 → 5 | 0 (unchanged) | no record (unchanged) | 0 (unchanged) | 1 → 1 (now B112, was A006) |
| Collection and provenance | 12 → 2 | 1 → 0 | no record (unchanged) | 0 (unchanged) | 0 (unchanged) |
| Cleaning | 28 → 7 | 0 (unchanged) | no record (unchanged) | 0 (unchanged) | 0 (unchanged) |
| Codebook | 14 → 4 | 0 (unchanged) | no record (unchanged) | 0 (unchanged) | 1 (unchanged) |
| Exploratory analysis | 31 → 6 | 0 (unchanged) | no record (unchanged) | 0 (unchanged) | 1 → 0 |
| Visualizations | 52 → 25 + 1 chat | 3 → 1 | 2 → 1 | 2 → 0 | 1 (unchanged) |
| HTML report | 33 → 15 + 1 chat | 1 → 2 | 0 of 1 (unchanged) | 1 → 1 (now B094, was A207) | 2 (unchanged) |
| Regression models | 32 → 11 | 0 (unchanged) | 2 → 1 | 0 (unchanged) | 1 → 0 |
| Version control and GitHub | 11 → 3 | 2 → 0 | no record (unchanged) | 0 (unchanged) | 0 (unchanged) |
| Replication package | 16 → 6 | 0 (unchanged) | 2 → 1 | 0 (unchanged) | 0 (unchanged) |
| Static report | 45 → 16 + 2 chat | 2 (unchanged) | no record (unchanged) | 3 → 2 | 2 (unchanged) |
| Presentation | 8 → 5 + 1 chat | 0 (unchanged) | no record (unchanged) | 0 (unchanged) | 1 (unchanged) |
| Not one of the fifteen | 13 → 2 + 1 chat | 1 → not counted | - | - | - |

Other changes:
- **Errors caught (static report):** the model-figure titles are no longer counted. Only the earlier project's log (A186) called them an error. Here, B075 counts them as a correction.
- **Corrections (HTML report):** B090 is newly counted, under the same rule as the other rows.
- **Corrections (visualizations):** B039 is no longer counted (see above).
- **Version control and GitHub:** B002 (pasting the rules) moved to "not one of the fifteen tasks".

## Rows assigned to each task

- **Brainstorming research questions:** no record
- **Refining the problem statements:** B106, B107, B049, B050, B051
- **Searching for data:** B108
- **Checking data viability:** B109, B110, B111, B112, B113
- **Collecting data and recording provenance:** B005, B006
- **Cleaning and preprocessing:** B007, B008, B009, B010, B011, B012, B013
- **Building the codebook (with the validation script):** B014, B015, B016, B017
- **Exploratory analysis:** B018, B019, B020, B021, B022, B023
- **Prototyping the visualizations (with the interaction trial and interactive plan):** B024, B025, B026, B027, B028, B029, B030, B031, B032, B033, B034, B035, B036, B037, B038, B039, B040, B041, B042, B043, B044, B045, B046, B047, B048
- **The interactive HTML report:** B085, B086, B087, B088, B089, B090, B091, B092, B093, B094, B095, B096, B097, B098, B099
- **Regression models:** B052, B053, B054, B055, B056, B057, B058, B059, B060, B061, B062
- **Version control and GitHub (with the folder setup):** B001, B003, B004
- **The replication package:** B063, B064, B065, B066, B067, B068
- **The static report in LaTeX:** B069, B070, B071, B072, B073, B074, B075, B076, B077, B078, B079, B080, B081, B082, B083, B084
- **Preparing the presentation:** B100, B101, B102, B103, B104
- **Not one of the fifteen tasks:** B002, B105
