"""Figure: share of land where fuel treatment pays, by latitude band.

Reads:  ../data/net_benefit_by_latitude.csv (made by ../code/aggregate_net_benefit.py)
Writes: latitude-bands.svg and latitude-bands.png, in this folder

Run:    python latitude_bands.py
Needs:  matplotlib

The story shows latitude-bands.png with a :::image block. No hand edits:
the figure in the story is exactly what this script makes.
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "net_benefit_by_latitude.csv"

# Colors from css/design.css, so the figure matches the story's charts.
POS, NEG, INK, MUTED = "#3f86dc", "#e08a57", "#0b0b0b", "#898781"
SPLIT_LAT = 38  # the north/south line used throughout the story

rows = list(csv.DictReader(open(DATA)))
lat = [int(r["lat_band_south_edge"]) for r in rows]
share = [100 * float(r["share_positive"]) for r in rows]

fig, ax = plt.subplots(figsize=(7, 4.2), dpi=200)
ax.barh(lat, share, height=0.8, align="edge",
        color=[POS if x >= SPLIT_LAT else NEG for x in lat])
ax.axhline(SPLIT_LAT, color=INK, lw=0.8, ls=(0, (3, 3)))
ax.text(101, SPLIT_LAT + 0.1, "38° N", va="bottom", ha="right", fontsize=9, color=INK)
for y, s in zip(lat, share):
    ax.text(s + 1, y + 0.4, f"{s:.0f}%", va="center", fontsize=8, color=MUTED)

ax.set_xlim(0, 101)
ax.set_ylim(32, 42)
ax.set_yticks(range(32, 43, 2), [f"{y}° N" for y in range(32, 43, 2)])
ax.set_xlabel("Share of analyzed land where benefits exceed costs (%)", color=MUTED)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
for side in ("left", "bottom"):
    ax.spines[side].set_color(MUTED)
ax.tick_params(colors=MUTED, labelsize=9)

fig.tight_layout()
fig.savefig(HERE / "latitude-bands.svg")
fig.savefig(HERE / "latitude-bands.png")
print("wrote latitude-bands.svg and latitude-bands.png")
