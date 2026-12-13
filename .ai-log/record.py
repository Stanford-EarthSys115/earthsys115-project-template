#!/usr/bin/env python3
"""Keeps the record of AI assistant sessions in this repository.

You do not run this yourself. Claude Code (.claude/settings.json) and Codex
(.codex/hooks.json) run it automatically, once you have trusted this
repository's settings:

  - each time you send a prompt, it adds the prompt, word for word;
  - each time the assistant edits a file or runs a command, it adds one line.

Each session gets its own file in ai-log/sessions/. The script only ever adds
to the end of a file, never changes what is already there, so the record grows
as you work. Commit and push these files with the rest of your work.

Do not edit the session files, this script, or the settings that run it. A
check runs on every push and flags any change to them; see .ai-log/check.py.

Usage (by the hooks): record.py claude|codex, with the hook's JSON on stdin.
"""
import datetime as dt
import json
import pathlib
import re
import subprocess
import sys

TOOLS = {"claude": "Claude Code", "codex": "Codex"}
MAX_PROMPT = 20000   # characters of one prompt kept; anything beyond is counted, not kept
MAX_COMMAND = 400


def git(root, *args):
    try:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=5)
        return r.stdout.strip() if r.returncode == 0 else ""
    except Exception:
        return ""


def who(root):
    """The person's name and GitHub username, as GitHub Desktop sets them in git."""
    name = git(root, "config", "user.name") or "unknown"
    email = git(root, "config", "user.email")
    m = re.match(r"(?:\d+\+)?([^@]+)@users\.noreply\.github\.com$", email or "")
    login = m.group(1) if m else ""
    return name, login


def rel(root, path):
    try:
        p = pathlib.Path(path)
        p = p if p.is_absolute() else (root / p)
        return p.resolve().relative_to(root).as_posix()
    except Exception:
        return f"(outside the project) {pathlib.Path(str(path)).name}"


def events(ev, root):
    """The lines to add for this hook event, as (kind, text) pairs."""
    name = ev.get("hook_event_name", "")
    if name == "UserPromptSubmit":
        prompt = str(ev.get("prompt") or "")
        extra = len(prompt) - MAX_PROMPT
        if extra > 0:
            prompt = prompt[:MAX_PROMPT] + f"\n[... {extra} more characters not kept]"
        return [("prompt", prompt)]
    if name != "PostToolUse":
        return []
    tool = ev.get("tool_name", "")
    ti = ev.get("tool_input") or {}
    if not isinstance(ti, dict):
        ti = {"command": ti}
    if tool in ("Edit", "MultiEdit", "Write", "NotebookEdit"):
        path = ti.get("file_path") or ti.get("notebook_path")
        verb = "wrote" if tool == "Write" else "edited"
        return [("line", f"{verb} `{rel(root, path)}`")] if path else []
    if tool == "apply_patch":
        patch = ti.get("command") or ti.get("patch") or ""
        if isinstance(patch, list):
            patch = "\n".join(map(str, patch))
        out = []
        for verb, path in re.findall(r"^\*\*\* (Add|Update|Delete) File: (.+)$", str(patch), flags=re.M):
            out.append(("line", f"{ {'Add': 'wrote', 'Update': 'edited', 'Delete': 'deleted'}[verb] } `{rel(root, path.strip())}`"))
        return out
    if tool == "Bash":
        cmd = ti.get("command") or ""
        if isinstance(cmd, list):
            cmd = " ".join(map(str, cmd))
        cmd = " ".join(str(cmd).split())
        if len(cmd) > MAX_COMMAND:
            cmd = cmd[:MAX_COMMAND] + " ..."
        return [("line", f"ran `{cmd.replace('`', chr(39))}`")] if cmd else []
    return []


def main():
    tool = sys.argv[1] if len(sys.argv) > 1 else "assistant"
    try:
        ev = json.load(sys.stdin)
    except Exception:
        return
    start = pathlib.Path(ev.get("cwd") or ".")
    top = git(start, "rev-parse", "--show-toplevel")
    if not top:
        return
    root = pathlib.Path(top).resolve()
    adds = events(ev, root)
    # Never record the assistant touching the record itself.
    adds = [(k, t) for k, t in adds if not (k == "line" and ("`ai-log/sessions/" in t or "`.ai-log/" in t))]
    if not adds:
        return

    sid = re.sub(r"[^A-Za-z0-9]", "", str(ev.get("session_id") or ""))[:8] or "nosessid"
    folder = root / "ai-log" / "sessions"
    folder.mkdir(parents=True, exist_ok=True)
    found = sorted(folder.glob(f"*-{sid}.md"))
    now = dt.datetime.now().astimezone()
    if found:
        f, head = found[0], ""
    else:
        name, login = who(root)
        slug = re.sub(r"[^a-z0-9]+", "-", (login or name).lower()).strip("-") or "unknown"
        f = folder / f"{now:%Y-%m-%d-%H%M}-{slug}-{tool}-{sid}.md"
        person = f"{name} ({login})" if login else name
        head = (f"# AI session: {TOOLS.get(tool, tool)}, {person}\n\n"
                f"Started {now:%a %b %d %Y, %H:%M} (UTC{now:%z}) · session {sid}\n\n"
                "Written automatically by `.ai-log/record.py` as the session happened: every prompt as typed, "
                "and every file the assistant changed or command it ran. Do not edit this file; "
                "changes to it are flagged when you push.\n")

    last = ""
    if f.exists():
        lines = [ln for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip()]
        if lines and lines[-1].startswith("- "):
            last = re.sub(r"^- \d\d:\d\d · ", "", lines[-1])
    text = head
    for kind, t in adds:
        if kind == "prompt":
            quoted = "\n".join("> " + ln if ln else ">" for ln in t.splitlines()) or ">"
            text += f"\n**{now:%H:%M} · Prompt**\n\n{quoted}\n\n"
            last = ""
        elif t != last:   # the same edit twice in a row is recorded once
            text += f"- {now:%H:%M} · {t}\n"
            last = t
    if text:
        with open(f, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(text)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass   # never get in the way of the assistant
    sys.exit(0)
