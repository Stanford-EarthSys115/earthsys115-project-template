# Phase 4: Analysis

**What goes here:** everything needed to reproduce the results, and the figures the story is built from.

| Folder | Contents |
|---|---|
| `code/` | Scripts or notebooks that turn raw data into the files in `data/`. Say at the top of each one what it needs and how to run it. |
| `data/` | Small, clean CSV files, one header row. Large or restricted raw files stay out of the repository; say in `METHODS.md` where to get them. |
| `figures/` | Each figure as a picture, the script that makes it, and any sketches and drafts. See `figures/README.md`. |
| `charts/` | A Vega-Lite chart file (`.json`) for each chart that changes as the reader scrolls. |

Also write `results.md` in this folder: what you found, in plain sentences, with each number tied to a file in `data/`. Say which parts of the plan you changed and why.

**Hand off every figure with the code that makes it.** The write-up group may need to change a label or check a number, and the teaching team will look at how each figure was made. A picture with no script behind it cannot be checked or remade.

---

*Example:* `code/aggregate_net_benefit.py` reads the study's 0.01-degree net-benefit grid and writes the map cells, the ranked tenths, the latitude bands and `data/summary_stats.csv`, which lists every number the story computes. `figures/latitude_bands.py` turns the latitude bands into the figure in the story's second section.
