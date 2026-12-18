# BUAN 314 Final Project

**Author:** Caden Wessler
**Course:** BUAN 314

## What this is

[One-paragraph description of the question, the decision-maker and the data, to be written once the problem statements are final.]

## Deliverables

| Deliverable | Link |
|---|---|
| Static report (PDF) | [link to the PDF in report/static/] |
| Interactive report | [link to the GitHub Pages site served from docs/] |
| Recorded presentation (video) | [link to video] |
| Slides (PDF) | [link to the PDF in presentation/] |
| Postmortem | [documentation/postmortem.md](documentation/postmortem.md) |

## How to run it

1. [Software and versions needed]
2. [Where to download the raw data and where to put it (data/raw/)]
3. [Command that runs the master script in scripts/]

## Folder layout

| Folder | Contents |
|---|---|
| `data/raw/` | Files exactly as downloaded; never edited. Kept out of Git. |
| `data/processed/` | Analysis-ready files written by the scripts |
| `scripts/` | Numbered scripts, run in order by one master script |
| `output/tables/`, `output/figures/` | Summary tables and figures for the reports |
| `documentation/` | Proposal, provenance, data audit, codebook, wrangling log, prompt log, postmortem |
| `docs/` | The interactive report (`index.html`), served by GitHub Pages |
| `report/static/` | LaTeX source for Overleaf and the compiled PDF |
| `presentation/` | Slides and the link to the recording |
| `scratch/` | Quick trials; ignored by Git |

## One-time setup

Git cannot skip files by size, so a check in `.githooks/pre-commit` blocks any commit that includes a file over 50 MB. Turn it on once, after the folder is put under Git:

```
git config core.hooksPath .githooks
```

## Use of AI

[Statement naming the assistant(s) used, what for, and how the work was checked. Backed by documentation/prompt_log.md.]
