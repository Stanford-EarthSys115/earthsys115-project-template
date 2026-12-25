# AI log: the example story

This is the real log of how the example story in this repository, *The best places to fight fire before it starts*, was made and revised with an AI tool. It is kept by the teaching team as the example of the log we expect from you. Every request for a change gets an entry, whether it changes the substance (a number, a claim, a method) or only the look (a color, a font, a layout).

How to read it:

- Entries are newest first. Each one names the version it produced; versions are git tags, so you can see exactly what changed with `git diff v0.1 v0.2` or on GitHub under "Tags".
- "What was asked" summarizes the request. (The instructor asked for summaries in place of his exact words, to keep the log short.)
- "How it was checked" says who or what did the checking. A check run by the AI on its own work is weaker than a check by a person, so the two are kept apart.
- "Not yet checked" is the most important line. It tells the next reader what they should not yet trust.
- Pictures of the page at each version are in `log-snapshots/`.

When your group starts its own project, replace this file with a copy of `AI_LOG_TEMPLATE.md`.

---

### 2026-12-25 · Template · who: S. Davis (instructor) · version: v0.3 (no change to the story)

**Kind of change:** process (how stories are revised after peer review)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** The guide to reviewing draft stories did not say when the revising happens, and fixing a story in class is unrealistic. Have groups turn in short reactions and a plan to revise, then give them until the final deadline to carry it out.

**What it gave us:** `REVISION_PLAN.md`, a blank half-page form with four headings (the point reviewers took from the draft, the comments that matter most, what we will change, what we will not change and why), and a mention in the README's table of phases. The form is left blank here because the example story has not been through a class peer review.

**How it was checked:** By the AI: the headings and the deadline (Tues Mar 9, 5:00pm) match the class guide and the syllabus. By the instructor: not yet.

**What we kept, changed or threw out, and why:** The deadline time and the four headings are the AI's proposal; the instructor asked for "short reactions and plans to revise" without naming either.

**Not yet checked:** Whether half a page by 5:00pm on the day of the review is the right size and time.

---

### 2026-12-25 · Template · who: S. Davis (instructor) · version: v0.3 (no change to the story)

**Kind of change:** process (a deadline)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Move the first receipt memo's deadline earlier in the syllabus (to Fri Feb 12 at 5:00pm), so it is no longer 72 hours after the handoff.

**What it gave us:** One clause in `receipt-memos/README.md`: the memo is due within 72 hours, sooner for the first, and the syllabus gives each date.

**How it was checked:** By the AI: the wording was compared with the new syllabus. By the instructor: not yet.

**What we kept, changed or threw out, and why:** Kept dates out of the template, so they live in one place, the syllabus.

**Not yet checked:** Nothing beyond the instructor's read.

---

### 2026-12-22 · Template · who: S. Davis (instructor) · version: v0.3 (no change to the story)

**Kind of change:** process (what students who write their own code hand on)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Add a requirements file to the template, to match new advice in the class guide for students who write their own code (pick an editor, list the packages the code needs, finish notebook work in a script).

**What it gave us:** `4-analysis/code/requirements.txt`, listing the four packages the two example scripts import (numpy, xarray, netCDF4, matplotlib), without version numbers. Two lines in `4-analysis/README.md` saying what the file is for and how to install from it, and that final work in a notebook moves to a script.

**How it was checked:** By the AI: the list was compared with the import lines of both scripts; the file was installed into a new, empty Python environment (Python 3.14.6; numpy 2.5.5, xarray 2026.12.0, netCDF4 1.7.6, matplotlib 3.11.2), and `figures/latitude_bands.py` ran there on a copy of the folder and wrote both figure files. By the instructor: not yet.

**What we kept, changed or threw out, and why:** Left version numbers out, so the file stays easy for a beginner to read and edit. The versions that worked are recorded here in case a later one breaks a script.

**Not yet checked:** `code/aggregate_net_benefit.py` was not run in the new environment, because its input grid is not in the repository. Nobody compared the figure made there with the one in the story. Not tried on Windows.

---

### 2026-12-14 · Template · who: S. Davis (instructor) · version: v0.3 (no change to the story)

**Kind of change:** process (how to choose a question)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Teach the instructor's way of choosing a research question: ask whether the answer would matter, whether it interests you, and whether it can be answered, in that order. Importance comes first (who would want the answer, how much it could change their decision, whether it could be more useful or useful in more places and for longer, whether it is an obvious next step that others are bound to take). Whether it can be answered comes last, so that students ask questions they don't yet know how to answer.

**What it gave us:** A rewritten `1-question/README.md` that asks for the three in that order, with the example question worked through, and a line in `AGENTS.md` telling students' assistants to ask these questions rather than propose questions, and not to steer students away from a question because they are unsure the data exists.

**How it was checked:** By the AI: the example reasoning uses only claims made in the story. By the instructor: not yet.

**What we kept, changed or threw out, and why:** Kept the list of questions set aside, which the next group needs.

**Not yet checked:** Nothing beyond the instructor's read.

---

### 2026-12-14 · Template · who: S. Davis (instructor) · version: v0.3 (no change to the story)

**Kind of change:** process (how to approach the writing)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Teach the instructor's approach to writing: outline first, on paper or in a blank document, answering why the project was worth doing, what background a reader needs, what was not known and why it was worth knowing, what was done, what was found (plainly and objectively first), and what it means; then circle back for a 150-word summary that is a small version of all of it.

**What it gave us:** `OUTLINE.md`, filled in as the outline behind the example story, with a 149-word summary and the headline and dek it was cut down to. A "Start with an outline" section in the README, and a line in `AGENTS.md` telling students' assistants to help them outline by asking the questions rather than answering them.

**How it was checked:** By the AI: every number in the outline and summary compared with `story.md` and `4-analysis/data/summary_stats.csv`; two loose phrasings corrected (the $7.5 billion is 40 percent of the net benefit from land where treatment pays, not of the total; the 82 percent smoke share is for the highest-ranked areas of Plumas and Sierra counties). By the instructor: not yet.

**What we kept, changed or threw out, and why:** The story's summary maps onto the headline and dek, since a scrolling story has no abstract.

**Not yet checked:** Whether the outline reads as how the instructor would have outlined this story.

---

### 2026-12-14 · Template and story · who: S. Davis (instructor) · version: v0.3

**Kind of change:** substance (a new figure) and process (how figures are made and handed on)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Teach several ways to make figures (sketch on paper first, try several versions and choose, finish by hand where it helps) and require dedicated code for each figure, without requiring every figure to be a chart file read from a CSV.

**What it gave us:** A new `:::image` block in `js/scrolly.js` for figures saved as pictures (PNG, SVG or JPG), with a required `alt:` line. A new folder `4-analysis/figures/` with a README (sketches, drafts, one script per figure, and a list of any hand edits), and an example script, `latitude_bands.py`, that draws the share of land where treatment pays in each degree of latitude from `data/net_benefit_by_latitude.csv`. The story shows that figure at the end of the map section. The README, `4-analysis/README.md` and `AGENTS.md` now describe both routes: a finished picture with its script, or a chart file for charts that change as the reader scrolls.

**How it was checked:** By the AI: the figure's bars and percentages match `net_benefit_by_latitude.csv` row by row; the 38° N line is the split used elsewhere in the story; the story renders with no error box and the image block draws the figure, note, caption and "Show the data" button (snapshot `log-snapshots/v0.3-figure.png`). A missing picture shows an error naming the file. By the instructor: not yet.

**What we kept, changed or threw out, and why:** Kept the chart files for the scrolling sections, which need them. Figures in the story body may now be pictures, as long as the script that makes them is in the repository.

**Not yet checked:** How the figure reads on a phone (its labels may be small), and in dark mode, where the figure keeps a white background.

---

### 2026-12-13 · Template · who: S. Davis (instructor) · version: v0.2 (no change to the story)

**Kind of change:** process (instructions for students' AI assistants)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** A file of instructions for the AI assistants students use in their project repositories, so the assistants prompt students to write in the AI log after substantive changes and steer them toward good habits with GitHub.

**What it gave us:** `AGENTS.md`, which Codex reads directly and Claude Code reads through `CLAUDE.md`. It tells the assistant to explain its changes, never invent sources or numbers, make results checkable, prompt for an `AI_LOG.md` entry after substantive changes (drafting it but leaving "How we checked it" to the student), leave the session records alone, and encourage fetching first, small commits with clear messages, pushing before stopping, working in the current phase's folder, small files, no force pushes, and a handoff note. It also restates that AI is not allowed on homework or the midterm.

**How it was checked:** By the instructor: not yet. By the AI: read against the project description, the template README and the session-record setup for conflicts.

**What we kept, changed or threw out, and why:** The file names no deadline time, because the time of the phase deadline is under discussion; it points to the syllabus instead.

**Not yet checked:**

- How closely each assistant follows these instructions in practice. The teaching team's test drive should try a substantive change and see whether the assistant asks for a log entry.

---

### 2026-12-13 · Template · who: S. Davis (instructor) · version: v0.2 (no change to the story)

**Kind of change:** process (AI sessions are now recorded automatically)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** To record students' work with AI coding assistants automatically, as a record the teaching team can grade, in place of logs students keep by hand, and in a form students cannot quietly edit. Then, since GitHub cannot refuse a push from someone who has not switched the recording on, to make recording a course rule backed by an automatic flag.

**What it gave us:**

- `.ai-log/record.py`, run by Claude Code (`.claude/settings.json`) and Codex (`.codex/hooks.json`) once a student trusts the repository's settings. It writes one file per session in `ai-log/sessions/`: every prompt as typed, and every file the assistant changed or command it ran. It only ever adds to the end of a file.
- `.ai-log/check.py`, run on every push by `.github/workflows/ai-log-check.yml`. It marks a push as failed if a session record was deleted or had lines changed, if the recorder or its settings were changed, or if history was rewritten. It adds a note, not a failure, when code changed with no session recorded, since that is fine for code written by hand.
- A matching command for the teaching team, `phase_check.py ailog`, which uses the teaching team's own copy of the check, so editing the copy in a project repository changes nothing.
- `README.md` and `AI_LOG_TEMPLATE.md` now say that prompts are recorded automatically, and that `AI_LOG.md` is for how each result was checked and for use of the chat apps.

**How it was checked:**

- By the AI: the recorder was fed made-up sessions from both tools (prompts, file writes, edits, commands, a Codex patch, a malformed message) and its files were read; the check was run on seven made-up pushes (an honest push, a record that grew, an edited record, a deleted record, code with no record, a changed recorder, and a force push) and flagged each one correctly.

**What we kept, changed or threw out, and why:** Records are built from the events as they happen rather than summarized by an AI afterwards, because the prompts themselves are better evidence and Codex allows only a second or two for a script at the end of a session.

**Not yet checked:**

- Neither tool has yet run the recorder in a real session; that is the first item in the teaching team's test drive.
- Windows. The settings assume `python3` is available, which it may not be on a Windows laptop.
- Whether Claude Code asks separately to approve the repository's hooks after the folder is trusted. Codex does: its `/hooks` screen must be used once to trust them.

---

### 2026-12-02 · Publishing · who: S. Davis (instructor) · version: v0.2 (no change to the story)

**Kind of change:** process (the organization and repository are renamed, so the addresses change again)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** To use the course's correct abbreviation, EarthSys 115, in the names of the class organization and its repositories. The course is not an ESS course.

**What it gave us:** The repository is now `Stanford-EarthSys115/earthsys115-project-template`. The story is at https://stanford-earthsys115.github.io/earthsys115-project-template/ and the comparison of versions is at https://stanford-earthsys115.github.io/earthsys115-project-template/compare.html. The AI renamed the repositories; the instructor renamed the organization, which GitHub only allows from its settings page. Links in the README and on the course's Canvas page were changed to match. Addresses in the entries below are the earlier ones and are left as written.

**How it was checked:**

- By the AI: the organization and repository names were read back from GitHub after each rename, and the story and comparison pages were loaded at their new addresses.

**What we kept, changed or threw out, and why:** Nothing in the story changed.

**Not yet checked:**

- Nothing new. The open items in the entries below still stand.

---

### 2026-12-02 · Publishing · who: S. Davis (instructor) · version: v0.2 (no change to the story)

**Kind of change:** process (the repository moves to the class organization, so its addresses change)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Whether to move this template from the research group's GitHub organization to the new class organization, and then to do it and fix the links.

**What it gave us:** The repository is now `Stanford-ESS115/ess115-project-template`. The story is at https://stanford-ess115.github.io/ess115-project-template/ and the comparison of versions is at https://stanford-ess115.github.io/ess115-project-template/compare.html. The links in the README and on the course's Canvas page were changed to match. The addresses in the entry below are the old ones and no longer work; they are left as written because the log is a record.

**How it was checked:**

- By the AI: before the move, every file was searched for the old address (two links in the README, and the entry below). After the move, the repository's settings were read back (still public, still a template, page published from `main`) and the story and comparison pages were loaded at their new addresses.

**What we kept, changed or threw out, and why:** Nothing in the story changed.

**Not yet checked:**

- Whether anyone outside the class had saved the old story address. GitHub redirects the old repository address but not the old page address.

---

### 2026-11-24 · Publishing · who: S. Davis (instructor) · version: v0.2 (no change to the story)

**Kind of change:** process (the repository is made public and the story is published with GitHub Pages)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Whether to show the example with GitHub Pages, as students will, or on the instructor's website. The AI recommended GitHub Pages and named two things to settle first: whether the license for the hero photo allows it to be published, and whether the study's lead author agreed to the story being shared. The instructor confirmed both.

**What it gave us:** The repository was made public, because the organization's plan only publishes Pages sites from public repositories, and Pages was turned on for the `main` branch. The story is at https://sustainable-solutions-lab.github.io/ess115-project-template/ and the comparison of versions is at https://sustainable-solutions-lab.github.io/ess115-project-template/compare.html.

**How it was checked:**

- By a person: the instructor confirmed the photo license and the agreement of the study's lead author. These were decisions only a person could make; the AI raised them and waited.
- By the AI, before the repository became public: every file in every past version was listed and scanned for anything that should not be public (manuscript files, raw study data, private file paths). None was found. The repository holds only aggregated data and the script that made it.
- By the AI, after publishing: the live story and the comparison page were loaded at desktop and phone widths, with no failed requests.

**What we kept, changed or threw out, and why:** Nothing in the story changed. The copy of the photo in the repository is 2,000 pixels wide, cut down from the licensed file.

**Not yet checked:**

- Whether 2,000 pixels wide is what the instructor meant by "the lower res version" of the photo.
- Tapping for values on a real phone.
- The open items from v0.1 below (the cutoff for the best tenth, the choice of 38°N, the coarse map).

---

### 2026-11-24 · Phase 5 · who: S. Davis (instructor) · version: v0.2

**Kind of change:** aesthetic (hero photo, centered charts, charts that hold still) and substantive (why parts of the map are blank, the title of the first map, the claim that readers can tap for values)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Seven changes after the instructor read v0.1: (1) add a hero photo at the top, the Bay Bridge under a red smoke sky; (2) center the figures on the page; (3) stop the map from jumping when colors, lines or legend entries appear; (4) fix the first map's title, which described net benefits before any were shown; (5) correct the reason the Central Valley and the desert are blank: they are not at risk of wildfire, and no data are missing; (6) fix or remove "hover for values," which did nothing on a phone; (7) change "for each place" to "in each location."

**What it gave us:**

- A photo behind the headline (`images/hero.jpg`), set by four `hero` lines at the top of `story.md` so any story can have one. The photo is a cropped, reduced copy of a licensed stock photo; the credit under it was read from the original file's metadata.
- Charts centered on the page. The text steps now pass down the left margin on wide screens and over the chart on narrow ones.
- Charts that do not move. The page sets aside room for the longest title, legend and note of any step, and gives the chart one size for the whole section. This is built into the page, so it applies to every story made from the template.
- A first map step with its own title ("Where wildfire can burn") and no claim about values. The net-benefit title appears with the colors.
- New wording for the study area in the story, the legend and `METHODS.md`.
- Tapping a chart on a touch screen now shows the value. The first version only worked with a mouse.
- "For each place" is now "In each location."
- `compare.html`, which shows any two versions side by side, with frozen copies in `versions/`. [Compare v0.1 and v0.2](compare.html).

**How it was checked:**

- By the AI, in a headless browser, at desktop, tablet and phone widths, in light and dark mode: the position and size of the map were measured at every one of the seven steps and are identical to the pixel at each width; the center of every chart is the center of the page; the page has no errors and does not scroll sideways.
- By the AI, with a simulated touch screen: a tap on the map and a tap on the bar chart each bring up the value, and a tap elsewhere removes it.
- By the AI, against the preprint: the study describes its area as the places where the probability of burning is greater than zero, which matches the instructor's correction.
- By the AI: the original photo file is unchanged (same checksum before and after).
- By a person: not yet. The instructor has not yet seen v0.2, and nobody has tried the tap on a real phone.

**What we kept, changed or threw out, and why:**

- **Corrected an error the AI made, and a person caught.** v0.1 said the blank parts of the map "are not in the data." The AI had inferred that from the empty cells in the grid without checking why they were empty. The instructor, who knows the study, supplied the real reason: the Central Valley and the desert are not at risk of wildfire, so the study does not include them. An empty cell can mean "not measured" or "not applicable," and the data alone do not say which. This is the kind of error to watch for in your own project.
- Changed the legend label from "Land included in the study" to "Land at risk of wildfire."
- Kept the promise that readers can tap for values, because it now works in testing, and took it off the first map step, where no values are shown.
- Kept every number. No statistic changed in this version.

**Not yet checked:**

- Whether the tap works on the instructor's own phone. A simulated touch screen is not a real one.
- The right to publish the photo. It is a Reuters photo licensed through Alamy. The license the instructor bought may not cover a public repository or student copies of it. Replace the photo or confirm the license before this repository is made public.
- Still open from v0.1: which cutoff for the best tenth is current, $198,000 or $220,000 per km². The study's lead author should say.
- Still open from v0.1: the split at 38°N is our choice of line, not the preprint's.
- Still open from v0.1: nobody has compared the coarse map (cells about 5 km across) with the full-resolution one by eye.
- Still open from v0.1: the study's lead author has not yet seen the story, and nobody has read it line by line against the preprint.
- Still open from v0.1: the preprint is in review, so its numbers may change.

---

### 2026-11-24 · Process · who: S. Davis (instructor) · version: v0.1 (no change to the story)

**Kind of change:** process

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Keep a log of the current version and of every substantive and aesthetic change requested from here on, to show students as an example of the log expected from them.

**What it gave us:** This file, rewritten from a single example entry into a full log; `AI_LOG_TEMPLATE.md`, the blank version for students; the tag `v0.1` on the current story; and `log-snapshots/v0.1-top.png`, a picture of the top of the page at this version.

**How it was checked:** By the AI: the requests below were taken from the conversation in which they were made, and the commit hashes were read from `git log`. By a person: not yet.

**What we kept, changed or threw out, and why:** The earlier example entry is kept, expanded, as the v0.1 entry below.

**Not yet checked:** The instructor has not yet read this log against his own memory of what he asked.

---

### 2026-11-24 · Phases 4 and 5 · who: S. Davis (instructor) · version: v0.1 (commit `7a292d9`)

**Kind of change:** substantive (new topic, new data, new story) and aesthetic (a map as the main graphic)

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** Replace the placeholder with a story about Jing Cheng's analysis of where to treat wildfire fuels in California, made to the standard of the research output we want from students, and put it in a repository that students can copy for their own projects.

**What it gave us:** `4-analysis/code/aggregate_net_benefit.py`, which reads the study's 0.01-degree net-benefit grid and writes the CSV files in `4-analysis/data/`; two chart specs (the California map and the bar chart by tenth of land); `story.md`; `METHODS.md`; and the phase folders. The story file format changed from JSON to Markdown, because a stray comma in JSON breaks the whole page.

**How it was checked:**

- By the AI, against the preprint: the share of land where benefits exceed costs (60 percent in both) and the area of the best tenth (28,700 km² from the grid; 28,000 km² in the preprint).
- By the AI, internal consistency: the ten tenths add up to the total area, and each number in the story matches a row in `4-analysis/data/summary_stats.csv`.
- By the AI, back-of-envelope: 287,000 km² × $42,000 mean net benefit ≈ $12 billion, which matches the sum of the tenths.
- By the AI, in a headless browser: the page loads with no errors on desktop and phone widths, in light and dark mode, and when served from a subfolder.
- By a person: the instructor has seen the list of headline numbers and where each came from. Nobody has yet read the story line by line against the preprint.

**What we kept, changed or threw out, and why:**

- Kept the statistics computed from the grid.
- Found a disagreement and kept it visible: the grid gives a cutoff of $198,000 per km² for the best tenth of land, and the preprint says $220,000. The story uses the grid's number, because that is what the map shows, and `METHODS.md` records the difference.
- Threw out a draft sentence that compared the best tenth with past treatments in dollars. It set a number computed from the grid beside a number from the preprint, and the ratio of the two did not match the preprint's own "more than 6.5-fold" claim.
- The numbers on smoke (82 percent of benefits in the top-ranked areas), treatment type and future climate are quoted from the preprint as text, because the grid we had holds only one layer.

**Not yet checked:**

- Which cutoff for the best tenth is current, $198,000 or $220,000. The study's lead author should say.
- The split at 38°N ("86 percent of the best tenth lies in the north") is our choice of line, not the preprint's. A different line gives a different number.
- The map is averaged to cells about 5 km across, and a cell is shaded as "best tenth" when at least 40 percent of it qualifies. Nobody has compared the coarse map with the full-resolution one by eye.
- The study's lead author has not yet seen the story.
- The preprint is still in review, so its numbers may change.

---

### 2026-11-24 · Template · who: S. Davis (instructor) · version: v0.0 (commit `b3910d0`)

**Kind of change:** aesthetic and structural (the design system and the scrolling mechanics), with a placeholder story

**Tool:** Claude (Anthropic), in Claude Code

**What was asked:** An example codebase and design system for "scrollytelling," in the style of three interactive stories from The New York Times (on ventilation in schools, flash floods in Nepal, and the Los Angeles fires), as a possible replacement for the final paper.

**What it gave us:** The page (`index.html`, `css/`, `js/`): a graphic that stays in view while short text steps scroll past and change it, a type scale, a color palette, and a chart theme. The placeholder story, "Fewer fires, more acres," used the National Interagency Fire Center's annual totals of US wildfires and acres burned, 1983 to 2025.

**How it was checked:** By the AI: every number in the placeholder text was matched to the downloaded table; the palette was run through a colorblind-safety check in light and dark mode; the page was loaded in a headless browser at desktop and phone widths. By a person: the instructor received the preview link, and then asked for a different example.

**What we kept, changed or threw out, and why:** Kept the page, the design system and the idea that students edit only content files. Threw out the placeholder story in v0.1: national statistics are easy to chart but are not a research result, and the example should look like the kind of output we want from a class project.

**Not yet checked:** The instructor has not yet asked for any changes to the look of the page. Those will appear above as they are made.

---
