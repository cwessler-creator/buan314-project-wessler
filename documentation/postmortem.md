# Postmortem: The Assistant as a Partner

## Task table

| **Task** | **Rating** | **Evidence** | **What I had to supply or catch** |
|---|---|---|---|
| Brainstorming research questions | Useful with supervision | There is no record of this part in the project folder because it happened in a separate claude.ai chat before I started the project. The question it came up with was about predicting which individual flights would arrive at least 15 minutes late. I brought that question into Prompt 1.3 (B106), but it eventually needed to be changed (B112). | I chose the research question and the decision-maker, which was an airline operations control manager, from the options it gave me. |
| Refining the problem statements | Useful with supervision | B106 (2026-12-18): Prompt 1.3 gave me three problem statements based on individual flights. After the viability check (B111) showed that the original approach would not work, I chose Option A: predicting how one large airport would perform on a given day using information from the day before (B112). | I made the decision to change the unit of analysis to airport-days and wrote the final versions of the three problem statements in my own words (B049-B051). |
| Searching for data | Strong partner | B108 (2026-12-18): One prompt was used for Prompt 2.1, and it led me to the Kaggle "Flight Status Prediction" files from BTS. | I made the final decision to use this data set. |
| Checking data viability | Strong partner | B111 (2026-12-18): The viability check showed that the original flight-level approach would not work with the available data. It also explained why and suggested changing the project to airport-days. | I made the final decision to go with Option A (B112). |
| Collecting data and recording provenance | Strong partner | B005-B006 (2026-12-18): It helped create the download script and fill in the data source information using the publishers' websites. I did not need to make any corrections. | I supplied the list of provenance details required for the course. |
| Cleaning and preprocessing | Useful with supervision | B007 (2026-12-18): The course prompt asked for a join, but I told it to stack the yearly files using an append instead. In B010-B011, it asked which version of seven duplicate flights to keep, and I told it to keep the flown copy. | I decided to use an append instead of a join and approved each cleaning step before it was run. |
| Building the codebook | Useful with supervision | B016 (2026-12-18): I had three counts renamed from n_ names to flights_ names so they would be easier to understand, which meant changing the cleaning script as well. | I decided on variable names that would be easier for someone reading the codebook to understand. |
| Exploratory analysis | Strong partner | B018-B023 (2026-12-18): The six prompts for this part did not need any corrections. | I came up with the sub-questions and was responsible for interpreting the results. |
| Prototyping the visualizations | Useful with supervision | B046 (2026-12-18): The Part 7 checkpoint did not pass one item because Figure 4 had not received the same formal review as the other figures. In B028, I also changed the dashed line label to "All airport-days: 19.6%". | I reviewed the figures, decided on the label wording, and caught two other errors that made it into the report (B075, B094). |
| The interactive HTML report | Useful with supervision | B094 (2026-12-20): The heat map caption said to "see figures 7-9," but those figures were actually the model figures. In B090, I changed Figure 2's caption so that it would update when the toggle was changed. | I checked each figure in the report against its original version using side-by-side images and made the caption corrections. |
| Regression models | Useful with supervision | B061 (2026-12-19): The Part 8 checkpoint did not pass one item. The variable mean_delay_lag2 had the opposite sign from what I expected in both models, so I had to explain why that happened. | I chose the seven predictors and explained why the mean_delay_lag2 coefficient had the opposite sign from what I originally expected. |
| Version control and GitHub | Strong partner | B003-B004 (2026-12-18): I had never used Git before, so it helped set up the repository and only pushed the project after I approved it. | I gave approval before anything was created or pushed to GitHub. |
| The replication package | Useful with supervision | B067 (2026-12-19): The checkpoint passed two out of three items. A fresh copy downloaded from GitHub ran successfully from beginning to end and produced matching results. It also identified four places where a classmate might get stuck. | I fixed the README instructions where someone might get confused. I did not get to the classmate test before the deadline. |
| The static report in LaTeX | Left more to be desired | B070 (2026-12-19): It told me that there was no in-scope count for the 107 clock mismatches, but I found that the table actually listed 61. In B075, I also noticed that the "September 2019" label in Figure 5 was hidden behind a box. | I caught both errors (B070, B075), changed the figure titles so they described the actual findings, and checked the compiled PDF. |
| Preparing the presentation | Useful with supervision | B102-B104 (2026-12-20): It created an 11-slide presentation (presentation/slides.pdf) using a script. Some of the report figures had labels that were cut off when added to the slides, so separate slide versions were made in the figure scripts (B103), and the remaining label issues were fixed (B104). The instructor later decided not to require the recorded presentation. | I approved installing the slide software (beamer) and the steps involved. |

## Six short answers

**1. Where was the assistant the strongest partner, and what about that task made it so?**

I think it was most helpful during the early data work, especially checking whether the data would work for the project, collecting the data, and setting up version control. These tasks had information that could be checked against the actual files, such as row counts, dates, and file sizes. During the viability check (B111), it also helped identify that predicting delays for individual flights would not work with the data we had. It suggested changing the project to airport-days, which became the approach I used (B112). Version control was another area where it helped because I had never used Git before. It walked me through the process and waited for my approval before making changes.

**2. Where did it leave the most to be desired, and what did that cost you?**

The static report was probably the area where it made the most mistakes. I caught the incorrect information about the in-scope count (B070) and the hidden figure label (B075). Both were fixed on December 19, the day before the deadline, which meant I had to rerun the figures and rebuild the report. The label was already in the compiled PDF, so I could have easily missed it before submitting. Since I cannot read the code myself, I had to check the actual output to find these issues. That took more time than I expected.

**3. One mistake you caught, and how; one you nearly missed.**

One mistake I caught was the heat map caption (B094). It told readers to look at Figures 7-9 for the categorical patterns, but those figures were actually the regression model figures. This would have sent readers to the wrong part of the report. I caught it by using a second assistant session to review the work and compare the page with the figure numbers in the report. One mistake I almost missed was the "September 2019" label in Figure 5 (B075). It was partly covered by the "Same months compared" box and had made it through the earlier figure checks. I only noticed it when I went through the compiled PDF one page at a time.

**4. One early prompt and one late prompt for similar tasks. What changed?**

Early (B106, Prompt 1.3): "Draft three versions of the problem statement for the same decision-maker and the same data..."

Late (the explorer card, B096): "With the explorer they should be able to answer 'At this airport, which days of the week run latest, and does that match the pattern across all 74 airports?' by choosing an airport ... and a period ... start on EWR and both periods ... Give me three combinations of settings and the summary I should see for each, computed by a script from the processed data and not by the page."

At the beginning, I was asking the assistant to come up with different options, and then I would choose which one I wanted. By the end of the project, I was giving it much more specific instructions about exactly what I wanted it to build, what settings to use, and how I planned to check that it worked. I think this shows that I got better at understanding what I needed and giving clearer instructions.

**5. Which part could you now do without an assistant? Which could you not?**

I think I could now write the problem statements, decide on the cleaning steps, choose the variables, and review the figures and model results without an assistant. Those parts involve making decisions and understanding the results, which I became more comfortable doing throughout the project. However, I would still have trouble writing all of the Python, LaTeX, and JavaScript code on my own. The interactive HTML report would have been especially difficult because every figure had to be recreated in JavaScript. Setting up Git and GitHub would also have been challenging since I had never used them before.

**6. Three sentences for a student starting this project next term.**

Figure out your unit of analysis and check whether your data will actually work before getting too far into the project, because changing your approach later can take a lot of time. Do not assume a number or figure is correct just because it looks finished; check the counts separately and look through every figure in the final report. Keep track of your prompts from the beginning, because you will need that information when reflecting on how you used the assistant.
