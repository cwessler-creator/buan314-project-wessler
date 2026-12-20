# Interactive report plan (docs/index.html)

Written 2026-12-18; updated 2026-12-20 (three model figures added; the data file is built by scripts/18_page_data.py). The page itself is not built yet.

The HTML report shows every figure of the LaTeX report, each rebuilt in the page's own CSS and JavaScript (no image files, no libraries from the web). Colors come from `docs/figure_colors.css` (copied into the page's `<style>`), so each category keeps the color it has in the static figures. Reader: an airline operations control manager.

**Where the data come from.** `scripts/18_page_data.py` computes the summaries below from `data/processed/airport_days.parquet` and saves them as one file, `docs/page_data.json`, which the page embeds. The page would get summaries only, never the 58,534 rows. Unless a row says otherwise, summaries use the 58,521 airport-days with an outcome, and each airport-day counts once. Every summary carries its count of airport-days so the page can show n beside every mean and percentage. Point counts below were measured from the processed data on 2026-12-18.

**Limit.** At most about 5,000 data points per view.

## Plan

| View | Sub-question | Static or interactive | What the reader can do | What changes on screen | Data needed (rows or summary tables) | Points |
|---|---|---|---|---|---|---|
| Figure 4: share late against average delay (hexbin) | 4 | Interactive | Hover over a hexagon; zoom into the dense corner with a "Zoom to 0-50% late" button and back | Hover: a box with the hexagon's share-late and delay ranges and its number of airport-days. Zoom: the axes rescale to 0-50% and -30 to 60 minutes, and a finer grid of hexagons replaces the coarse one | (a) Hexagon counts for the full view: centre x, centre y, airport-days, 45 x 30 grid as in the static figure (541 non-empty hexagons). (b) Finer hexagon counts for the zoom region, 50 x 40 grid with its edges fixed to the zoom axes (1,754 non-empty hexagons, covering 57,003 of the 58,521 airport-days; the 1,823 first measured here used a grid fitted to the data's own range instead). (c) Band means: 11 rows from `output/tables/09_q04` (band, airport-days, mean and median delay). r = 0.8858 and n = 58,521 | 541 + 1,754 + 11 = 2,306 |
| Figure 5: airports ranked by share late | 5 | Interactive | Hover over a dot; a toggle switches between "10 highest and 10 lowest" (as in the report) and "All 74 airports" | Hover: a box with the airport code, rank of 74, mean share late, middle half of its days (25th-75th percentile) and airport-days. Toggle: the 54 hidden airports (ranks 11-64) appear and the chart grows taller | One row per airport (74 rows): origin, rank, airport-days, mean share late, 25th and 75th percentile. Plus the all-airport-days mean (19.56%, n = 58,521) | 74 |
| Figure 7: share late and average delay by day of week | 7 | Static | Read the chart | Nothing | 7 rows: day, airport-days, mean share late, its 25th and 75th percentile, mean delay, its 25th and 75th percentile. Plus the two all-airport-days means (19.56%, 5.91 min) | 7 |
| Figure 8: share late and average delay by month | 8 | Static | Read the chart | Nothing | 12 rows: month, years covered, airport-days, mean share late with 25th and 75th percentile, mean delay with 25th and 75th percentile. Plus the two all-airport-days means | 12 |
| Figure 9: share late by calendar month, 2019 against June 2021-July 2022 | 9 | Interactive | Click a legend entry to switch a line on or off (2019; June-December 2021; January-July 2022); hover over a point | Click: that line hides or shows. Hover: a box with the year-month, mean share late and airport-days | 26 rows: year_month, year, month, period, airport-days, mean share late. Plus the "same months compared" table: 4 rows from `output/tables/10_c1b` (months, year, airport-days, mean share late) | 30 |
| Heat map: correlations between 12 variables | 13 | Interactive | Hover over a cell | A box with both variables' full codebook labels, r to 4 decimals, rows used, and "true by definition" where it applies | 66 rows, one per pair in the lower half: variable 1, variable 2, r, rows used, true by definition (yes or no). Plus the 12 full codebook labels | 66 |
| Explorer: share late by day of week at one airport | 10 (also 5 and 7) | Interactive: the explorer | Choose an airport and a period | The chart redraws: share late by day of week for that airport and period, with the all-airport line for comparison. The summary table updates | Sums by airport, period and day of week: origin, period, day_of_week, airport-days, sum of share_late, sum of mean_delay, bad days (count) (1,036 rows). Every mean and percentage in the explorer is computed in the page from these sums and counts, so it is exact | 1,036 |
| Model 1: predicted against actual share late (hexbin) | Model 1 | Static | Read the chart | Nothing | Hexagon counts as in the static figure: centre x (predicted share late), centre y (actual share late), airport-days, 45 x 30 grid (1,568 non-empty hexagons). Plus R-squared 0.2018, RMSE and n = 58,456 (the model's rows) | 1,568 |
| Model 1: prediction errors against predicted share late (hexbin) | Model 1 | Static | Read the chart | Nothing | Hexagon counts as in the static figure: centre x (predicted share late), centre y (actual minus predicted), airport-days, 45 x 30 grid (1,344 non-empty hexagons). n = 58,456 | 1,344 |
| Model 2: predicted probability of a bad day, by actual bad day (histogram) | Model 2 | Static | Read the chart | Nothing | Bin counts as in the static figure: 0.02-wide bins of predicted probability (51 bins), with airport-days per bin for actual bad days and for other days. Plus the two group sizes (8,922 and 49,534), the 0.5 cutoff and R-squared 0.1073. n = 58,456 | 51 |

### The explorer

- **Control 1: Airport.** A drop-down list of the 74 airport codes, ranked by share late over both periods. **Starts at:** EWR (analyst's choice, 2026-12-20; the "All 74 airports" entry was dropped, since the dashed line already shows all 74).
- **Control 2: Period.** Three buttons: "2019", "June 2021-July 2022" and "Both". **Starts at:** "Both".
- **Chart.** A dot chart in the style of figure 7: mean share late for each day, Monday to Sunday. The chosen airport is drawn in dark grey, and a dashed line shows all 74 airports for the same period. Dots use the period colors when one period is chosen and dark grey when "Both" is chosen.
- **Instruction above it:** one sentence on choosing an airport and a period.
- **If a selection leaves no rows:** a message in place of the chart and table (every airport has rows for both periods and all seven days, so this does not happen with the current data).
- **Summary table that updates** (one row per day of week, an All days row, and the all-74-airports mean share late for each day as a comparison column):
  - airport-days (n)
  - mean share late
  - mean average delay (minutes)
  - bad days (count and % of n)
  - the day with the highest and the lowest share late (each with its n)
  - the airport's rank of 74 for the chosen period
- **Starting view.** EWR, both periods: highest Thursday 33.4% (113 airport-days), lowest Saturday 23.4% (113), all days 28.5% (791), rank 1 of 74. The dashed all-airport line and the table's last column repeat figure 3's share-late numbers (Friday 21.5%, Tuesday 17.4%), so a reader can check the explorer against the report.

## Size: where the data are larger than about 5,000 points

| View | Full data | What the page gets instead | What is lost |
|---|---|---|---|
| Figure 4 | 58,521 airport-days | Hexagon counts at two grid sizes (2,295 hexagons) and 11 band means | Single airport-days: a reader cannot hover over one point to see which airport and date it is. Within each hexagon, the exact values are replaced by the hexagon's range. The static figure loses the same detail, so the page shows nothing less than the report |
| Explorer | 58,521 airport-days | 1,036 airport x period x day-of-week sums | Single dates and the spread within each day (no 25th-75th percentile bars in the explorer; percentiles cannot be rebuilt from sums). Month is not a control: airport x year-month would add 1,924 rows; it could be added later as a third control and still stay under 5,000 (1,036 + 1,924 = 2,960) |

| Model 1 figures (two) | 58,456 airport-days each | Hexagon counts, 45 x 30 grid as in the static figures (1,568 and 1,344 hexagons) | Single airport-days, as for figure 4; the static figures lose the same detail |
| Model 2 figure | 58,456 airport-days | Counts per 0.02-wide bin of predicted probability, for each actual group (51 bins) | The exact predicted probability of each airport-day; the static histogram uses the same bins |

Every other view needs 74 points or fewer.

## Why each interaction

| View | Reason, in one sentence | Could the static figure do as well? |
|---|---|---|
| Figure 4 | Almost all airport-days (57,003 of 58,521) sit in the corner below 50% late and 60 minutes, so zooming shows the shape of that corner, which the full axes squeeze into a few hexagons. | No for the zoom. Hover only repeats what the color scale shows roughly, so on its own it would not be worth building |
| Figure 5 | It shows the rank and numbers of all 74 airports, including the 54 that the static figure leaves out, without a 10-inch-tall chart (tried in `scratch/trial_q05_hover.html` and kept). | No: the static figure cannot show the 54 middle airports at a readable size |
| Figure 9 | Switching lines off separates the three nearly identical June points (23.35%, 23.57%, 23.56%) and lets the reader compare 2019 with one later year at a time. | **Flag:** partly yes. The overlap is only at June and July, and the "same months compared" box already gives the matched means. The interaction adds little beyond reading exact values |
| Heat map | Hover gives the full variable names, which are shortened on the cells' axes, and the rows used for each cell, which the static figure states only as a range. | **Flag:** largely yes. A table of the 66 pairs (already saved as `output/tables/09_corr_matrix.csv` and `09_corr_rows_used.csv`) holds the same information; hover only saves the reader opening it |
| Explorer | It lets the manager see whether the busiest and quietest days at one particular airport match the all-airport pattern of figure 7, which no static figure in the report shows for 74 airports. | No: a static version would need 74 small charts |

The course asks for at least three interactive views. Figures 4, 5 and 9, the heat map and the explorer make five. If the two flagged views (figure 9 and the heat map) were made static, figure 4, figure 5 and the explorer would still make three.

## Check: every report figure is in the plan

| Report figure (output/figures) | Row in the plan |
|---|---|
| fig_q04_share_late_vs_mean_delay | Figure 4 |
| fig_q05_airports_share_late | Figure 5 |
| fig_q07_day_of_week | Figure 7 |
| fig_q08_month | Figure 8 |
| fig_q09_share_late_by_year_month | Figure 9 |
| 09_corr_heatmap | Heat map |
| fig_m1_predicted_vs_actual | Model 1: predicted against actual |
| fig_m1_errors_vs_predicted | Model 1: prediction errors |
| fig_m2_predicted_probability_by_actual | Model 2: predicted probability |

That is 9 report figures and 9 rows. `00_style_sample` is not a report figure and is not in the plan.
