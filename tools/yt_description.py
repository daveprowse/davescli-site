#!/usr/bin/env python3
"""Build a YouTube description from tools/youtube-description.txt.

Usage (run from the repo root):

    python tools/yt_description.py                  # asks the questions, prints the description
    python tools/yt_description.py -o FILE          # also saves it to FILE
    python tools/yt_description.py --chapters FILE  # reads the chapter list from FILE

It works before or after new_lab.py. Type the same lab title and category in
both, and the link matches the page that new_lab.py makes. If the page already
exists, its description is offered as the default summary.

To change the wording or the fixed links, edit youtube-description.txt. The
script fills in each {{name}}. If an answer is left blank, the paragraph that
uses it is left out ({{extra}} is the exception: only the word itself goes).

Chapters: paste the list that Kdenlive writes (Markers > Export Markers >
Text (for Youtube)), or type lines like "00:00 Intro".

Python standard library only.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys

sys.dont_write_bytecode = True  # keep tools/__pycache__ out of the repo

from new_lab import DOCS, SKIP_FOLDERS, ask, choose, die, slugify

SITE = "https://davescli.com/"
COURSE_URL = "https://oreillymedia.pxf.io/oreilly-search-youtube"
TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "youtube-description.txt")

MAX_DESCRIPTION = 5000
MAX_SHOWN_HASHTAGS = 3
MIN_CHAPTERS = 3
MIN_CHAPTER_SECONDS = 10

FIELD_RE = re.compile(r"\{\{(\w+)\}\}")
CHAPTER_RE = re.compile(r"^(?:(\d+):)?(\d{1,2}):(\d{2})\s+(\S.*)$")


def no_brackets(text):
    return "YouTube doesn't allow < or > in a description" if re.search(r"[<>]", text) else None


def page_description(path):
    """The front-matter description of an existing page, or ''."""
    with open(path, encoding="utf-8") as f:
        front = re.match(r"^---\s*\n(.*?)\n---", f.read(), re.S)
    found = front and re.search(r"^description:\s*(.+?)\s*$", front.group(1), re.M)
    if not found:
        return ""
    value = found.group(1)
    if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return value


def check_chapters(lines):
    """Return the problems that would stop YouTube from showing the chapters."""
    problems, times = [], []
    for line in lines:
        m = CHAPTER_RE.match(line)
        if not m:
            problems.append(f"not a chapter line: {line}")
            continue
        hours, minutes, seconds = int(m.group(1) or 0), int(m.group(2)), int(m.group(3))
        if seconds > 59 or (m.group(1) and minutes > 59):
            problems.append(f"not a valid time: {line}")
        times.append(hours * 3600 + minutes * 60 + seconds)
        if no_brackets(line):
            problems.append(f"{no_brackets(line)}: {line}")
    if len(lines) < MIN_CHAPTERS:
        problems.append(f"YouTube needs at least {MIN_CHAPTERS} chapters")
    if times and times[0] != 0:
        problems.append("the first chapter must start at 00:00")
    if any(b - a < MIN_CHAPTER_SECONDS for a, b in zip(times, times[1:])):
        problems.append(f"chapters must be in order and at least {MIN_CHAPTER_SECONDS} seconds long")
    return problems


def clean_lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def ask_chapters():
    print("\nChapters: paste or type them, then press Enter on an empty line (Enter now = none).")
    while True:
        lines = []
        while line := ask("  chapter"):
            lines.append(line)
        problems = check_chapters(lines) if lines else []
        if not problems:
            return lines
        print("  " + "\n  ".join(problems))
        print("  Paste the whole list again (Enter = no chapters).")


def make_hashtags(text):
    tags = [re.sub(r"[^\w]", "", word) for word in text.replace(",", " ").split()]
    return " ".join("#" + tag for tag in tags if tag)


def fill(template, values):
    """Fill the template, leaving out any paragraph that uses a blank value."""
    unknown = sorted(set(FIELD_RE.findall(template)) - set(values))
    if unknown:
        die(f"unknown {{{{name}}}} in {TEMPLATE}: {', '.join(unknown)}")
    kept = []
    for paragraph in re.split(r"\n\s*\n", template.strip()):
        if any(not values[name] for name in FIELD_RE.findall(paragraph) if name != "extra"):
            continue
        filled = FIELD_RE.sub(lambda m: values[m.group(1)], paragraph)
        kept.append("\n".join(line.rstrip() for line in filled.splitlines()))
    return "\n\n".join(kept) + "\n"


def copy_to_clipboard(text):
    """Copy with whichever clipboard tool is installed. Returns True if it worked."""
    commands = [["pbcopy"], ["clip.exe"]]
    if os.environ.get("DISPLAY"):
        commands = [["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"]] + commands
    if os.environ.get("WAYLAND_DISPLAY"):
        commands.insert(0, ["wl-copy"])
    for command in commands:
        if not shutil.which(command[0]):
            continue
        encoding = "utf-16" if command[0] == "clip.exe" else "utf-8"
        try:
            # xclip and wl-copy stay in the background, so don't hold on to their output
            subprocess.run(command, input=text.encode(encoding), check=True, timeout=5,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except (OSError, subprocess.SubprocessError):
            continue
    return False


def main():
    ap = argparse.ArgumentParser(description="Build a YouTube description from the template.")
    ap.add_argument("-o", "--output", metavar="FILE", help="also save the description to FILE")
    ap.add_argument("--chapters", metavar="FILE", help="read the chapter list from FILE")
    args = ap.parse_args()

    if not os.path.isdir(DOCS):
        die(f"'{DOCS}' not found. Run this from the repo root.")
    try:
        with open(TEMPLATE, encoding="utf-8") as f:
            template = f.read()
        chapters = None
        if args.chapters:
            with open(args.chapters, encoding="utf-8-sig") as f:
                chapters = clean_lines(f.read())
    except OSError as err:
        die(f"can't read {err.filename}: {err.strerror}")
    if chapters is not None:
        problems = check_chapters(chapters)
        if problems:
            die(f"{args.chapters}: " + "; ".join(problems))
    if args.output and os.path.exists(args.output):
        die(f"{args.output} already exists")

    print("YouTube description. Press Enter to take the [default].\n")
    title = ask("Lab title (the same one you give new_lab.py)", required=True)
    folders = sorted((d for d in os.listdir(DOCS)
                      if os.path.isdir(os.path.join(DOCS, d)) and d not in SKIP_FOLDERS), key=str.lower)
    print("\nCategory (docs/ folder):")
    pick = choose("Pick a number", folders + ["New category..."])
    folder = folders[pick] if pick < len(folders) else ask(
        "Folder name", required=True,
        check=lambda s: None if re.match(r"^[A-Za-z0-9._-]+$", s) else "letters, digits, - _ . only")
    name = ask("File name", default=slugify(title),
               check=lambda s: None if re.match(r"^[A-Za-z0-9._-]+$", s) else "letters, digits, - _ . only")
    name = name.removesuffix(".md")

    page = os.path.join(DOCS, folder, name + ".md")
    page_exists = os.path.exists(page)
    if page_exists:
        print(f"  Found {page}")
    else:
        print(f"  {page} doesn't exist yet. Use this title and category in new_lab.py so the link works.")

    print()
    summary = ask("Summary, 1-3 sentences", required=True, check=no_brackets,
                  default=(page_description(page) if page_exists else "") or None)
    extra = ask("Lab page extras: finish \"every step written out, plus ...\" (Enter = none)", check=no_brackets)
    extra = re.sub(r"^plus\s+", "", extra, flags=re.I).rstrip(".")
    versions = ask("Versions used, e.g. Windows 11, VirtualBox 7.2.22 (Enter = none)", check=no_brackets)
    if chapters is None:
        chapters = ask_chapters()
    print()
    course_url = ask("Video course link", default=COURSE_URL, check=no_brackets)
    hashtags = make_hashtags(ask("Hashtags", default="Linux", check=no_brackets))

    text = fill(template, {
        "lab_url": f"{SITE}{folder}/{name}/#lab",
        "course_url": course_url,
        "summary": summary,
        "extra": f", plus {extra}" if extra else "",
        "versions": versions.rstrip("."),
        "chapters": "\n".join(chapters),
        "hashtags": hashtags,
    })

    print("\n" + "=" * 70)
    print(text, end="")
    print("=" * 70)
    if no_brackets(text):
        print(f"Warning: {no_brackets(text)}. Check the template.")
    if len(text) > MAX_DESCRIPTION:
        print(f"Warning: {len(text)} characters, and YouTube allows {MAX_DESCRIPTION}.")
    if len(hashtags.split()) > MAX_SHOWN_HASHTAGS:
        print(f"Note: YouTube shows only {MAX_SHOWN_HASHTAGS} hashtags by the title.")
    if args.output:
        try:
            with open(args.output, "x", encoding="utf-8") as f:
                f.write(text)
        except OSError as err:
            die(f"can't write {args.output}: {err.strerror}")
        print(f"Saved to {args.output}")
    if copy_to_clipboard(text):
        print("Copied to the clipboard.")
    print("Before the video goes public, check that the lab link loads.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")
        sys.exit(130)
