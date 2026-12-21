#!/usr/bin/env python3
"""Writes the upstream status table into profile/README.md.

For each repo that follows a caelestia-dots one, fetches both main branches (without file contents,
only the history is needed) and counts how many commits each has that the other does not. The table
goes between the two markers in the profile README, so the rest of it is left alone.
"""

import datetime
import pathlib
import subprocess
import sys
import tempfile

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


def status(ahead: int, behind: int) -> str:
    if behind == 0:
        return f"✅ Up to date ({ahead} ahead)" if ahead else "✅ Up to date"
    return f"⚠️ {behind} behind, {ahead} ahead"


def table() -> str:
    rows = ["| Repo | Follows | Status |", "|---|---|---|"]
    for repo, upstream in REPOS:
        link = f"[**{repo}**](https://github.com/{ORG}/{repo})"
        if upstream is None:
            rows.append(f"| {link} | - | Our own, nothing to follow |")
            continue
        follows = f"[{upstream}](https://github.com/{upstream})"
        try:
            rows.append(f"| {link} | {follows} | {status(*ahead_behind(repo, upstream))} |")
        except subprocess.CalledProcessError as e:
            print(f"{repo}: {e.stderr.strip()}", file=sys.stderr)
            rows.append(f"| {link} | {follows} | ❔ Could not check |")
    checked = datetime.datetime.now(datetime.UTC).strftime("%-d %B %Y, %H:%M UTC")
    return "\n".join(rows) + f"\n\n<sub>Checked daily. Last change {checked}.</sub>"


def main() -> None:
    text = README.read_text()
    start, end = text.find(START), text.find(END)
    if start < 0 or end < start:
        sys.exit(f"{README} has no {START} ... {END} markers")
    text = text[: start + len(START)] + "\n" + table() + "\n" + text[end:]
    README.write_text(text)


if __name__ == "__main__":
    main()
