# Outline: the example story

Write this before `story.md`, in this file or on paper (then photograph the page and put it here). It is for your group, the next group and the teaching team, not for readers. Short notes are fine. Answer the questions in order, then come back to the summary at the end.

This is the outline behind the example story, *The best places to fight fire before it starts*.

---

## Why was this worth doing?

California spends hundreds of millions of dollars a year on thinning and prescribed burns, and can treat only about 4,000 km² a year. Where the crews go first decides how much that money buys.

## What does a reader need to know first?

- What fuel treatment is (thinning, prescribed burning), and that it costs money up front.
- What it buys: buildings not destroyed and smoke not breathed when a fire comes.
- That far more land needs treatment than can be treated soon, so this is a question of choosing.

## What was not known, and why was it worth knowing?

Nobody had estimated, place by place across the whole state, whether treatment pays for itself. Without that, sites get chosen for other reasons, and some treatments cost more than they return.

## What did we do? (method, in a few lines)

- Used the Cheng et al. estimate, for every square kilometer at risk of burning, of the cost of the cheapest treatment and its first-year benefits.
- Averaged it to 5-km cells for the map, ranked all the land into tenths, and split the state at 38° N.
- Every number we computed is in `4-analysis/data/summary_stats.csv`.

## What did we find? (plainly, numbers first, no interpretation yet)

1. Benefits exceed costs on 60 percent of the 287,000 km² studied.
2. The best tenth (28,700 km²) returns $260,000 per km² on average, and $7.5 billion in all: 40 percent of the net benefit from all the land where treatment pays.
3. 86 percent of the best tenth lies north of 38° N, which holds 44 percent of the land.
4. Smoke is most of the benefit: 82 percent in the highest-ranked areas of Plumas and Sierra counties, which the authors studied in detail.

## What does it mean, or what could it mean?

- Choosing sites by net benefit could raise what treatment returns more than 6.5-fold (the authors' estimate).
- At the planned pace, the best tenth could be treated in about seven years.
- Smoke changes the argument about prescribed fire, which makes smoke too and still comes out cheapest on most burnable land.
- Limits: model estimates, in review, about ±36 percent; one year of benefits; things that are hard to price are left out; permits, weather and crews.

## Story plan

| Part of the story | Covers | Figure |
|---|---|---|
| Opening paragraphs | Why it matters; what was not known | Hero photo |
| Map, scrolling | What was done; findings 1-3 | `treatment-map` |
| Latitude bars | Finding 3, in one picture | `latitude-bands.png` |
| "Why the north?" | Finding 4; what smoke means for prescribed fire | none |
| Bars by tenth | Finding 2; what choosing well is worth | `net-benefit-by-tenth` |
| "What this does not tell you" | Limits | none |

---

## Summary (write this last)

About 150 words: a small version of everything above, one or two sentences per question. Then cut it down to the headline and the dek at the top of `story.md`.

California treats about 4,000 square kilometers of wildfire fuels a year, far less than needs it, so where crews go first matters. We used new estimates of the cost and first-year benefits of treating every square kilometer at risk of burning. Benefits exceed costs on 60 percent of that land, but the returns are concentrated: the best tenth returns $7.5 billion more than it costs, 40 percent of the net benefit available, and 86 percent of it lies in the north. The reason is smoke, which reaches millions of people downwind of dense northern forests and makes up most of the benefit. Choosing sites this way could multiply what treatment returns, and the best tenth could be treated in about seven years at the current pace. The estimates are uncertain by about a third, count only one year of benefits, and leave out things that are hard to price.

**Headline:** The best places to fight fire before it starts

**Dek:** Clearing wildfire fuels pays for itself on 60 percent of California's fire-prone land. But the biggest returns are packed into a tenth of it, mostly in the north, and the reason is smoke.
