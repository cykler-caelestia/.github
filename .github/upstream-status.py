#!/usr/bin/env python3
"""Writes the upstream status table into profile/README.md.

Also shows whether the checks on each repo's main passed.

For each repo that follows a caelestia-dots one, fetches both main branches (without file contents,
only the history is needed) and counts how many commits each has that the other does not. The table
goes between the two markers in the profile README, so the rest of it is left alone.
"""

import datetime
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import urllib.request

ORG = "cykler-caelestia"

# Each repo here, and the caelestia-dots repo it follows (None when it has no upstream)
REPOS = [
    ("shell", "caelestia-dots/shell"),
    ("cli", "caelestia-dots/cli"),
    ("lib", "caelestia-dots/lib"),
    ("dotfiles", "caelestia-dots/caelestia"),
    ("plugins", None),
]

README = pathlib.Path(__file__).resolve().parent.parent / "profile" / "README.md"
START = "<!-- upstream-status:start -->"
END = "<!-- upstream-status:end -->"


def git(*args: str, cwd: str) -> str:
    return subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, text=True).stdout.strip()


def ahead_behind(repo: str, upstream: str) -> tuple[int, int]:
    with tempfile.TemporaryDirectory() as tmp:
        git("init", "--quiet", cwd=tmp)
        for name, slug in (("ours", f"{ORG}/{repo}"), ("upstream", upstream)):
            git("fetch", "--quiet", "--filter=blob:none", f"https://github.com/{slug}.git",
                f"main:refs/remotes/{name}/main", cwd=tmp)
        behind, ahead = git("rev-list", "--left-right", "--count", "upstream/main...ours/main", cwd=tmp).split()
        return int(ahead), int(behind)


def checks(repo: str) -> str:
    """How the checks on the newest commit of main went, from GitHub's check runs."""
    req = urllib.request.Request(
        f"https://api.github.com/repos/{ORG}/{repo}/commits/main/check-runs?per_page=100",
        headers={"Accept": "application/vnd.github+json"},
    )
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            runs = json.load(resp)["check_runs"]
    except OSError as e:
        print(f"{repo}: checks: {e}", file=sys.stderr)
        return "❔ Could not check"

    link = f"https://github.com/{ORG}/{repo}/actions"
    if not runs:
        return "No checks"
    if any(r["status"] != "completed" for r in runs):
        return f"[⏳ Running]({link})"
    # Skipped and neutral runs (jobs a change did not need) are not failures
    failed = [r for r in runs if r["conclusion"] not in ("success", "skipped", "neutral")]
    if failed:
        return f"[❌ {len(failed)} failing]({link})"
    return f"[✅ Passing]({link})"


def status(ahead: int, behind: int) -> str:
    if behind == 0:
        return f"✅ Up to date ({ahead} ahead)" if ahead else "✅ Up to date"
    return f"⚠️ {behind} behind, {ahead} ahead"


def table() -> str:
    rows = ["| Repo | Follows | Status | Checks |", "|---|---|---|---|"]
    for repo, upstream in REPOS:
        link = f"[**{repo}**](https://github.com/{ORG}/{repo})"
        if upstream is None:
            rows.append(f"| {link} | - | Our own, nothing to follow | {checks(repo)} |")
            continue
        follows = f"[{upstream}](https://github.com/{upstream})"
        try:
            state = status(*ahead_behind(repo, upstream))
        except subprocess.CalledProcessError as e:
            print(f"{repo}: {e.stderr.strip()}", file=sys.stderr)
            state = "❔ Could not check"
        rows.append(f"| {link} | {follows} | {state} | {checks(repo)} |")
    checked = datetime.datetime.now(datetime.UTC).strftime("%-d %B %Y, %H:%M UTC")
    return "\n".join(rows) + f"\n\n<sub>Checked hourly. Last change {checked}.</sub>"


def main() -> None:
    text = README.read_text()
    start, end = text.find(START), text.find(END)
    if start < 0 or end < start:
        sys.exit(f"{README} has no {START} ... {END} markers")
    text = text[: start + len(START)] + "\n" + table() + "\n" + text[end:]
    README.write_text(text)


if __name__ == "__main__":
    main()
