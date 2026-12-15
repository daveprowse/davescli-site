#!/usr/bin/env python3
"""Count lines in the repo, broken down by file type.

Run from the repo root:  python tools/loc.py
Counts only files git tracks (so site/, .cache/, .venv/ are skipped).
Options: --all also counts untracked files that aren't gitignored.
"""
import os
import subprocess
import sys
from collections import defaultdict

NAMES = {".js": "JavaScript", ".css": "CSS", ".py": "Python", ".md": "Markdown",
         ".html": "HTML", ".toml": "TOML", ".json": "JSON", ".yml": "YAML",
         ".yaml": "YAML", ".sh": "Shell", ".txt": "Text"}
SKIP = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".pdf",
        ".woff", ".woff2", ".ttf", ".zip", ".gz"}


def files(include_untracked):
    cmd = ["git", "ls-files", "-z"]
    if include_untracked:
        cmd += ["--others", "--cached", "--exclude-standard"]
    out = subprocess.run(cmd, capture_output=True, check=True).stdout
    return [f for f in out.decode().split("\0") if f]


def main():
    try:
        paths = files("--all" in sys.argv)
    except (OSError, subprocess.CalledProcessError):
        sys.exit("Run this from inside the git repo.")
    lines = defaultdict(int)
    blank = defaultdict(int)
    count = defaultdict(int)
    for p in paths:
        ext = os.path.splitext(p)[1].lower()
        if ext in SKIP or not os.path.isfile(p):
            continue
        try:
            with open(p, encoding="utf-8") as f:
                text = f.read().splitlines()
        except (UnicodeDecodeError, OSError):
            continue
        kind = NAMES.get(ext, ext or "(no ext)")
        count[kind] += 1
        lines[kind] += len(text)
        blank[kind] += sum(1 for l in text if not l.strip())
    rows = sorted(lines, key=lines.get, reverse=True)
    w = max([len(r) for r in rows] + [5])
    print(f"{'Type':<{w}}  {'Files':>6}  {'Lines':>8}  {'Non-blank':>9}")
    print("-" * (w + 29))
    for r in rows:
        print(f"{r:<{w}}  {count[r]:>6}  {lines[r]:>8,}  {lines[r] - blank[r]:>9,}")
    print("-" * (w + 29))
    tl = sum(lines.values())
    print(f"{'Total':<{w}}  {sum(count.values()):>6}  {tl:>8,}  {tl - sum(blank.values()):>9,}")


if __name__ == "__main__":
    main()
