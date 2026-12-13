#!/usr/bin/env python3
"""Checks the AI session records in ai-log/sessions/ (see .ai-log/record.py).

It runs on every push (.github/workflows/ai-log-check.yml), and the teaching
team runs its own copy over each phase. It looks for three things:

  CHANGED RECORD   a session file was deleted, or lines already in it were
                   changed. Records may only grow. (Error.)
  CHANGED RECORDER the recording script, the settings that run it, or this
                   check was changed. (Error.)
  NO RECORD        code changed (.py, .R, .ipynb, .js, .html, .css, ...) with no
                   session recorded alongside it. That is fine if you wrote the
                   code yourself; it is listed so the teaching team can ask.
                   (Warning.)

  check.py --base SHA --head SHA [--github]   check one push
  check.py --since 2027-02-11 [--until ...]   check every commit on the
                                              current branch in that window,
                                              and summarize the sessions
"""
import argparse
import collections
import re
import subprocess
import sys

SESSIONS = "ai-log/sessions/"
RECORD = re.compile(r"^ai-log/sessions/\d{4}-\d\d-\d\d-\d{4}-[^/]+\.md$")
RECORDER = (".ai-log/", ".claude/settings.json", ".codex/hooks.json", ".github/workflows/ai-log-check.yml")
CODE = re.compile(r"\.(py|r|rmd|qmd|ipynb|js|mjs|ts|html|css|sql|jl|m|sh)$", re.I)
ZERO = "0" * 40


def git(*args, ok=False):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    if r.returncode and not ok:
        sys.exit(f"git {' '.join(args)} failed: {r.stderr.strip()}")
    return r.stdout if r.returncode == 0 else None


def exists(sha):
    return git("cat-file", "-e", f"{sha}^{{commit}}", ok=True) is not None


def check(base, head):
    """Returns (errors, warnings) for the change from base to head."""
    errors, warnings = [], []
    if not base or base == ZERO:
        return errors, warnings
    if not exists(base):
        return [("REWRITTEN HISTORY", "the previous commit on this branch is gone, so history was rewritten (a force push)")], warnings
    changes = []
    for ln in git("diff", "--no-renames", "--name-status", base, head).splitlines():
        status, _, path = ln.partition("\t")
        if "__pycache__/" not in path:
            changes.append((status[:1], path))
    recorded = any(RECORD.match(p) and s in "AM" for s, p in changes)
    code = []
    for s, p in changes:
        if RECORD.match(p):
            if s == "D":
                errors.append(("CHANGED RECORD", f"{p} was deleted"))
            elif s == "M":
                old = git("show", f"{base}:{p}", ok=True) or ""
                new = git("show", f"{head}:{p}", ok=True) or ""
                if not new.startswith(old):
                    errors.append(("CHANGED RECORD", f"{p}: lines already in the record were changed"))
        elif p.startswith(RECORDER) or p in RECORDER:
            errors.append(("CHANGED RECORDER", f"{p} was changed"))
        elif CODE.search(p) and s != "D":
            code.append(p)
    if code and not recorded:
        shown = ", ".join(code[:5]) + (f" and {len(code) - 5} more" if len(code) > 5 else "")
        warnings.append(("NO RECORD", f"code changed with no AI session recorded: {shown}"))
    return errors, warnings


def sessions(paths_at_head):
    """Per person: sessions and prompts, from the session files' own text."""
    out = collections.defaultdict(lambda: [0, 0, 0])
    for p in paths_at_head:
        text = git("show", f"HEAD:{p}", ok=True) or ""
        m = re.match(r"# AI session: ([^,\n]+), (.+)", text)
        person = f"{m.group(2).strip()} ({m.group(1)})" if m else p
        out[person][0] += 1
        out[person][1] += len(re.findall(r"^\*\*\d\d:\d\d · Prompt\*\*", text, flags=re.M))
        out[person][2] += len(re.findall(r"^- \d\d:\d\d · (?:wrote|edited|deleted) ", text, flags=re.M))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base")
    ap.add_argument("--head", default="HEAD")
    ap.add_argument("--since")
    ap.add_argument("--until")
    ap.add_argument("--github", action="store_true", help="write GitHub annotations and a job summary")
    a = ap.parse_args()

    found = []   # (commit label, kind, message, is_error)
    if a.since:
        rng = ["--first-parent", f"--since={a.since}"] + ([f"--until={a.until}"] if a.until else []) + ["HEAD"]
        for ln in git("log", "--format=%H %P", *rng).splitlines():
            sha, *parents = ln.split()
            if not parents:
                continue
            label = git("log", "-1", "--format=%h %an, %ad: %s", "--date=format:%b %d %H:%M", sha).strip()
            e, w = check(parents[0], sha)
            found += [(label, k, m, True) for k, m in e] + [(label, k, m, False) for k, m in w]
        added = git("log", "--first-parent", "--diff-filter=A", "--name-only", "--format=", *rng[1:-1], "HEAD", "--", SESSIONS)
        paths = sorted({p for p in added.splitlines() if RECORD.match(p) and git("cat-file", "-e", f"HEAD:{p}", ok=True) is not None})
        print(f"AI sessions recorded in this window: {len(paths)}")
        for person, (n, prompts, edits) in sorted(sessions(paths).items()):
            print(f"  {person}: {n} session(s), {prompts} prompt(s), {edits} file change(s)")
    else:
        e, w = check(a.base, a.head)
        found += [("this push", k, m, True) for k, m in e] + [("this push", k, m, False) for k, m in w]

    for label, kind, msg, err in found:
        print(f"{'ERROR' if err else 'note '}  {kind}: {msg}  [{label}]")
        if a.github:
            print(f"::{'error' if err else 'warning'} title={kind}::{msg}")
    if not found:
        print("AI log check: nothing to flag.")
    if a.github:
        import os
        summary = os.environ.get("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a") as fh:
                fh.write("### AI log check\n\n")
                fh.write("\n".join(f"- **{k}** {m}" for _, k, m, _ in found) or "Nothing to flag.")
                fh.write("\n\nNO RECORD is only a note: it is fine if you wrote that code yourself. "
                         "CHANGED RECORD and CHANGED RECORDER mean the AI session record was altered; "
                         "the teaching team will follow up.\n")
    sys.exit(1 if any(err for *_, err in found) else 0)


if __name__ == "__main__":
    main()
