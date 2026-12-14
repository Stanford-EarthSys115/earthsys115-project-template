# Figures

One script per figure, next to the figure it makes. Say at the top of each script what it reads, what it writes and how to run it.

| Folder or file | What goes there |
|---|---|
| `sketches/` | Photos of paper sketches, made before plotting |
| `drafts/` | Versions you tried and did not use (optional) |
| `<name>.py` (or `.R`, `.m`) | The script that makes a figure |
| `<name>.svg`, `<name>.png` | What the script makes |
| `<name>-final.svg` | The same figure finished by hand, if you did that |

## Changed by hand

List every figure you edited by hand after the script made it, and what you changed. Hand edits may change how a figure looks (label placement, arrows, notes, layout), never what it shows: no moving bars, lines or points, and no retyping numbers. If the data change, rerun the script and redo these edits.

| Figure | What was changed by hand |
|---|---|
| (none yet) | |

---

*Example:* `latitude_bands.py` reads `../data/net_benefit_by_latitude.csv` and makes `latitude-bands.svg` and `latitude-bands.png`, which the story shows with an `:::image` block. It was not edited by hand.
