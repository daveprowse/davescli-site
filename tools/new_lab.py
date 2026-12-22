#!/usr/bin/env python3
"""Create a new lab page from the standard lab template and add it to the nav.

Usage (run from the repo root):

    python tools/new_lab.py            # asks the questions, writes the page
    python tools/new_lab.py --dry-run  # asks the questions, shows the result, writes nothing

It asks for:
  * title, short description, date (default: today)
  * nav category (an existing docs/ folder, or a new one) and file name
  * optionally a second nav category to list the page under too, by its number
    in the same category list (e.g. a Debian lab also shown under VirtualBox;
    the file stays put)
  * two intro paragraphs and the lab lead-in line (Enter = TODO placeholder)
  * whether to add the sandbox box (snippets/sandbox.md) under the Lab Files box
    (default No; --sandbox / --no-sandbox skip the question)
  * whether to show the lab folder's scripts as code boxes at the end of the page
    (writes a <!-- lab-scripts: folder --> marker for extensions/lab_scripts.py;
    default Yes when the folder has scripts; --scripts / --no-scripts skip the question)
  * YouTube link (any form: watch?v=, youtu.be/, /embed/, /live/, /shorts/, or the bare ID)
  * video title (default: the lab title)
  * course card: picked from the cards already used in docs/ and link-cards.json,
    or a new affiliate + course URL, or none
  * daves-cli-labs folder and the snippet file + start line
    (looked up in ../daves-cli-labs when that repo is next to this one)
  * "Next up" page: search the nav by a word in its title (Enter = none)

It also updates the lab file in daves-cli-labs (shown as a diff, written
with the page): everything after "Watch the video:" becomes
[Video title](https://youtu.be/ID), and everything after "Website:" becomes
the page's final davescli.com address with #lab. The "Last tested:" line
gets hidden snippet markers (<!-- --8<-- [start:tested] --> / [end:tested])
so the page includes it live under the lab heading; a retest only needs the
lab file edited. The snippet start line is moved down to match.
The lab heading is "## Lab: <lab file's H1> { #lab }" (page title if there
is no lab file).

Then it writes docs/<Category>/<name>.md and adds the nav line to
docs/SUMMARY.md in that category, newest first (by front-matter date).
A new category gets a new nav section, placed alphabetically above Archive.
The second nav category (if picked) gets the same line, newest first.

Python standard library only.
"""

import argparse
import datetime as dt
import json
import os
import posixpath
import re
import sys

import difflib

try:
    import readline  # nicer line editing + Tab completion where available
except ImportError:
    readline = None

DOCS = "docs"
NAV = "SUMMARY.md"
LABS_REPO = os.path.join("..", "daves-cli-labs")
LABS_URL = "https://github.com/daveprowse/daves-cli-labs/tree/main/"
SANDBOX_SNIPPET = "snippets/sandbox.md"
SKIP_FOLDERS = {"assets", "Pages", "Archive"}
DEFAULT_LEAD_IN = "Ready to try the lab yourself? Awesome! Let's get to work!"

NAV_LINE_RE = re.compile(r'^(\s*)([*+-])\s+(.*?)\s*$')
NAV_LINK_RE = re.compile(r'^\[(.*)\]\((.*)\)$')
CARD_RE = re.compile(r'\[card\]\(\s*(\S+)(?:\s+"([^"]*)")?\s*\)')
YT_ID_RE = re.compile(r'^[A-Za-z0-9_-]{11}$')
FINAL_SITE = "https://davescli.com/"
# the lab README's link lines: everything after the label is replaced
VIDEO_LINE_RE = re.compile(r'^(.*?watch the video:[ \t]*).*$', re.I)
SITE_LINE_RE = re.compile(r'^(.*?website:[ \t]*).*$', re.I)
TESTED_RE = re.compile(r'^\s*>?\s*\**\s*last tested\s*:', re.I)
TESTED_START = "--8<-- [start:tested]"
TESTED_END = "--8<-- [end:tested]"


# ---------------------------------------------------------------- prompts

def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def ask(prompt, default=None, required=False, check=None):
    """Ask one question. Enter takes the default. check(value) returns an error string or None."""
    hint = f" [{default}]" if default else ""
    while True:
        try:
            val = input(f"{prompt}{hint}: ").strip()
        except EOFError:
            print()
            die("input ended before all questions were answered")
        if not val and default is not None:
            val = default
        if not val and required:
            print("  (required)")
            continue
        if val and check:
            err = check(val)
            if err:
                print(f"  {err}")
                continue
        return val


def choose(prompt, options, allow_blank=False):
    """Numbered menu. options = list of labels. Returns index, or None if blank allowed."""
    for n, label in enumerate(options, 1):
        print(f"  {n:>2}) {label}")
    while True:
        val = ask(prompt, required=not allow_blank)
        if not val and allow_blank:
            return None
        if val.isdigit() and 1 <= int(val) <= len(options):
            return int(val) - 1
        print(f"  pick a number from 1 to {len(options)}")


def yes(prompt, default=True):
    val = ask(prompt + (" (Y/n)" if default else " (y/N)"), default="")
    return default if not val else val.lower().startswith("y")


# ---------------------------------------------------------------- helpers

def slugify(text):
    s = text.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return re.sub(r"-{2,}", "-", s).strip("-")


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def youtube_id(val):
    val = val.strip()
    if YT_ID_RE.match(val):
        return val
    m = re.search(r'(?:[?&]v=|youtu\.be/|/embed/|/live/|/shorts/|/v/)([A-Za-z0-9_-]{11})', val)
    return m.group(1) if m else None


def check_date(val):
    try:
        dt.date.fromisoformat(val)
    except ValueError:
        return "use YYYY-MM-DD"
    return None


def front_matter_date(path):
    try:
        with open(path, encoding="utf-8") as f:
            head = f.read(2000)
    except OSError:
        return ""
    m = re.match(r'^---\s*\n(.*?)\n---', head, re.S)
    if not m:
        return ""
    d = re.search(r'^date:\s*["\']?([0-9]{4}-[0-9]{2}-[0-9]{2})', m.group(1), re.M)
    return d.group(1) if d else ""


def parse_nav(lines):
    items = []
    for i, line in enumerate(lines):
        m = NAV_LINE_RE.match(line)
        if not m:
            continue
        lm = NAV_LINK_RE.match(m.group(3))
        items.append({
            "i": i,
            "indent": len(m.group(1).expandtabs(4)),
            "lead": m.group(1),
            "title": lm.group(1) if lm else m.group(3),
            "link": lm.group(2) if lm else None,
        })
    return items


def children_of(items, idx):
    base = items[idx]["indent"]
    kids, child_indent = [], None
    for it in items[idx + 1:]:
        if it["indent"] <= base:
            break
        if child_indent is None:
            child_indent = it["indent"]
        if it["indent"] == child_indent:
            kids.append(it)
    return kids


def find_cards(root):
    """Known course cards: {canonical: {"aff": affiliate or None, "title": str}}, in a stable order."""
    cards = {}
    cache = os.path.join(root, "link-cards.json")
    titles = {}
    if os.path.exists(cache):
        try:
            with open(cache, encoding="utf-8") as f:
                titles = {k: (v or {}).get("title") or k for k, v in json.load(f).items()}
        except (OSError, ValueError):
            pass
    for dirpath, _, files in os.walk(os.path.join(root, DOCS)):
        for name in sorted(files):
            if not name.endswith(".md"):
                continue
            with open(os.path.join(dirpath, name), encoding="utf-8") as f:
                for m in CARD_RE.finditer(f.read()):
                    href, canon = m.group(1), m.group(2)
                    if href == "URL":
                        continue
                    canon = canon or href
                    entry = cards.setdefault(canon, {"aff": None, "title": titles.get(canon, canon)})
                    if href != canon:
                        entry["aff"] = href
    for canon, title in titles.items():
        cards.setdefault(canon, {"aff": None, "title": title})
    return cards


# ---------------------------------------------------------------- nav

def _insert_in_section(lines, items, k, link_line_body, date, date_of):
    """Insert the link under section items[k], newest first. Returns the 0-based line index."""
    links = [c for c in children_of(items, k) if c["link"]]
    insert_at = None
    for c in links:
        c_date = date_of(c["link"])
        if c_date and date >= c_date:
            insert_at = c["i"]
            break
    if insert_at is None:
        last = links[-1]
        insert_at = last["i"] + 1
        while insert_at < len(lines):
            m = NAV_LINE_RE.match(lines[insert_at])
            if not m or len(m.group(1).expandtabs(4)) <= last["indent"]:
                break
            insert_at += 1
    lines.insert(insert_at, links[0]["lead"] + "* " + link_line_body + "\n")
    return insert_at


def _nav_lines(nav_text):
    lines = nav_text.splitlines(keepends=True)
    if lines and not lines[-1].endswith("\n"):
        lines[-1] += "\n"
    return lines, parse_nav(lines)


def add_to_section(nav_text, section, link_line_body, date, date_of):
    """Also list the page under an existing nav section (by its title). Returns (new_text, message)."""
    lines, items = _nav_lines(nav_text)
    for k, it in enumerate(items):
        if it["link"] is None and it["title"] == section and any(c["link"] for c in children_of(items, k)):
            at = _insert_in_section(lines, items, k, link_line_body, date, date_of)
            return "".join(lines), f"also listed under '{section}' (line {at + 1})"
    return nav_text, f"section '{section}' not found, second listing skipped"


def add_to_nav(nav_text, folder, label, link_line_body, date, date_of):
    """Return (new_text, message). link_line_body is '[Title](Folder/file.md)'."""
    lines, items = _nav_lines(nav_text)

    # 1) the section with this folder's label, else one whose posts all live in this folder
    #    (a section can also list pages borrowed from other folders)
    match = None
    for k, it in enumerate(items):
        if it["link"]:
            continue
        links = [c for c in children_of(items, k) if c["link"]]
        if not links:
            continue
        in_folder = [c for c in links if posixpath.dirname(c["link"]) == folder]
        if it["title"] == label and in_folder:
            match = k
            break
        if match is None and len(in_folder) == len(links):
            match = k
    if match is not None:
        at = _insert_in_section(lines, items, match, link_line_body, date, date_of)
        return "".join(lines), f"added under '{items[match]['title']}' (line {at + 1})"

    # 2) new top-level section, alphabetical, after Home/Assistants, above Archive
    top = [it for it in items if it["indent"] == 0]
    sub_lead = "    "
    for it in items:
        if it["indent"] > 0:
            sub_lead = it["lead"]
            break
    insert_at = len(lines)
    for it in top:
        if it["link"] or it["title"] == "Assistants":
            continue
        if it["title"] == "Archive" or it["title"].lower() > label.lower():
            insert_at = it["i"]
            break
    block = [f"* {label}\n", f"{sub_lead}* {link_line_body}\n"]
    lines[insert_at:insert_at] = block
    return "".join(lines), f"new section '{label}' added (line {insert_at + 1})"


# ---------------------------------------------------------------- page

def build_page(v):
    card = ""
    if v["aff"]:
        card = f'[card]({v["aff"]} "{v["canon"]}")' if v["canon"] and v["canon"] != v["aff"] \
            else f'[card]({v["aff"]})'
    out = [
        "---",
        f"title: {yaml_str(v['title'])}",
        f"description: {yaml_str(v['description'])}",
        f"date: {v['date']}",
        "---",
        "",
        f"# {v['title']}",
        "",
        v["intro1"],
        "",
    ]
    if v["intro2"]:
        out += [v["intro2"], ""]
    out += [
        "Here's the companion video:",
        "",
        "<iframe",
        f'  src="https://www.youtube-nocookie.com/embed/{v["yt"]}"',
        f'  title="{v["video_title"].replace(chr(34), "&quot;")}"',
        '  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"',
        '  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"',
        "  allowfullscreen",
        "></iframe>",
        "",
    ]
    if card:
        out += ["---", "<br>", card, ""]
    out += [
        "---",
        "",
        f"## Lab: {v.get('lab_title') or v['title']} {{ #lab }}",
        "",
    ]
    if v.get("tested"):
        out += [f'--8<-- "{v["tested"]}"', ""]
    out += [
        v["lead_in"],
        "",
    ]
    if v["lab_folder"] and v.get("files_link", True):
        out += [
            "> **Lab Files & Scripts:** Need the accompanying scripts or config files? "
            f"Grab them from the [GitHub lab folder]({LABS_URL}{v['lab_folder']}){{ target=\"_blank\" rel=\"noopener\" }}.",
            "",
        ]
    if v.get("sandbox"):
        out += [f'--8<-- "{SANDBOX_SNIPPET}"', ""]
    if v["snippet"]:
        out += [f'--8<-- "{v["snippet"]}"', ""]
    if v.get("scripts"):
        out += [f"<!-- lab-scripts: {v['lab_folder']} -->", ""]
    out += ["## That's it! Enjoy! 👍", "", "---", ""]
    if card:
        out += [card, "", "---", ""]
    if v["next"]:
        out += [f"Next up: [{v['next'][0]}]({v['next'][1]})", "", "---", ""]
    out += ['--8<-- "snippets/signup.md"', ""]
    return "\n".join(out)


def page_address(page_rel):
    """One line with the page's final davescli.com address, to check it."""
    print(f"\nPage address: {FINAL_SITE}{site_path(page_rel)}#lab")


def site_path(page_rel):
    path = re.sub(r"(^|/)index\.md$", r"\1", page_rel)
    return re.sub(r"\.md$", "/", path)


def prepare_lab_file(path, video_md, site_url, start):
    """Plan the lab file changes: fill the video + website lines, and wrap the
    "Last tested" line in snippet section markers so the page can include it live.
    start = the page's snippet start line (int) or None for the whole file.
    Returns (old, new, shift, tested): shift = lines added above start,
    tested = True when the page should include the "tested" section."""
    try:
        with open(path, encoding="utf-8") as f:
            old = f.read()
    except OSError:
        print(f"\n(Lab file: couldn't read {path}, its links were not filled in.)")
        return None, None, 0, False
    lines = old.splitlines(keepends=True)
    done = {"video": False, "website": False}
    has_markers = any(TESTED_START in ln for ln in lines)
    tested_at = None
    in_code = False
    for i, line in enumerate(lines):
        if line.lstrip().startswith(("```", "~~~")):
            in_code = not in_code
        if in_code:
            continue
        text = line.rstrip("\r\n")
        end = line[len(text):] or "\n"
        if tested_at is None and TESTED_RE.match(text):
            tested_at = i
            continue
        for key, label_re, value in (("video", VIDEO_LINE_RE, video_md), ("website", SITE_LINE_RE, site_url)):
            m = label_re.match(text)
            if m and not done[key]:
                lines[i] = m.group(1).rstrip() + " " + value + end
                done[key] = True
                break
    for k, ok in done.items():
        if not ok:
            print(f"\n(Lab file: no {'Watch the video' if k == 'video' else 'Website'}: line found in {path}.)")
    shift, tested = 0, False
    if tested_at is None:
        print(f"(Lab file: no **Last tested:** line found in {path}.)")
    elif start is not None and start > tested_at + 1:   # line is above the part the page shows
        tested = True
        if not has_markers:
            nl = lines[tested_at][len(lines[tested_at].rstrip("\r\n")):] or "\n"
            lines[tested_at:tested_at + 1] = [f"<!-- {TESTED_START} -->{nl}", lines[tested_at],
                                              f"<!-- {TESTED_END} -->{nl}"]
            shift = 2
    return old, "".join(lines), shift, tested


def lab_h1(path):
    """The lab file's first H1, without a leading emoji/symbol (e.g. '⚙ Installing X' -> 'Installing X')."""
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                if line.startswith("# "):
                    return re.sub(r"^[^\w(\[`'\"]+", "", line[2:].strip()).strip() or None
    except OSError:
        pass
    return None


def show_lab_diff(path, old, new):
    if old is None or new == old:
        return
    print(f"\n{path}:")
    sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), new.splitlines(True), "before", "after", n=0))


SCRIPT_EXTS = (".sh", ".bash", ".zsh", ".py", ".pl", ".rb", ".ps1", ".js")


def find_scripts(folder):
    """Scripts in the top level of a lab folder (same rule as extensions/lab_scripts.py)."""
    found = []
    try:
        names = sorted(os.listdir(folder), key=str.lower)
    except OSError:
        return found
    for name in names:
        path = os.path.join(folder, name)
        if not os.path.isfile(path):
            continue
        if name.lower().endswith(SCRIPT_EXTS):
            found.append(name)
        elif "." not in name:
            try:
                with open(path, encoding="utf-8") as f:
                    if f.readline().startswith("#!"):
                        found.append(name)
            except (OSError, UnicodeDecodeError):
                pass
    return found


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description="Create a new lab page from the lab template.")
    ap.add_argument("-n", "--dry-run", action="store_true", help="show the page and nav change, write nothing")
    ap.add_argument("--sandbox", action=argparse.BooleanOptionalAction, default=None,
                    help="add (or with --no-sandbox, leave out) the sandbox box without asking")
    ap.add_argument("--scripts", action=argparse.BooleanOptionalAction, default=None,
                    help="show (or with --no-scripts, leave out) the lab scripts as code boxes without asking")
    ap.add_argument("--labs", default=None, help="path to the daves-cli-labs repo (default: ../daves-cli-labs)")
    args = ap.parse_args()

    docs = DOCS
    nav_path = os.path.join(docs, NAV)
    if not os.path.isdir(docs) or not os.path.exists(nav_path):
        die(f"'{nav_path}' not found. Run this from the repo root.")
    if args.labs is None:
        args.labs = LABS_REPO
        try:
            with open("zensical.toml", encoding="utf-8") as f:
                for cand in re.findall(r'"([^"]*daves-cli-labs[^"]*)"', f.read()):
                    if os.path.isdir(cand):
                        args.labs = cand
                        break
        except OSError:
            pass
    labs = args.labs if os.path.isdir(args.labs) else None

    v = {}
    print("New lab page. Press Enter to take the [default].\n")

    # -- basics
    v["title"] = ask("Lab title", required=True)
    v["description"] = ask("Short description", required=True)
    v["date"] = ask("Date", default=dt.date.today().isoformat(), check=check_date)

    # -- category + file
    with open(nav_path, encoding="utf-8") as f:
        nav_text = f.read()
    nav_items = parse_nav(nav_text.splitlines())
    folder_label = {}
    for k, it in enumerate(nav_items):
        if it["link"] is None:
            kids = [c for c in children_of(nav_items, k) if c["link"]]
            dirs = [posixpath.dirname(c["link"]) for c in kids]
            if dirs:
                # most common folder: a section may also list pages from other folders
                top_dir = max(set(dirs), key=dirs.count)
                folder_label.setdefault(top_dir, it["title"])
    folders = sorted(
        (d for d in os.listdir(docs) if os.path.isdir(os.path.join(docs, d)) and d not in SKIP_FOLDERS),
        key=str.lower,
    )
    print("\nCategory (docs/ folder):")
    opts = [f"{d}" + (f"  ({folder_label[d]})" if d in folder_label and folder_label[d] != d else "")
            for d in folders] + ["New category..."]
    idx = choose("Pick a number", opts)
    if idx == len(folders):
        label = ask("New nav section name (e.g. Docker)", required=True)
        folder = ask("Folder name", default=re.sub(r"\s+", "-", label.strip()),
                     check=lambda s: None if re.match(r"^[A-Za-z0-9._-]+$", s) else "letters, digits, - _ . only")
    else:
        folder = folders[idx]
        label = folder_label.get(folder, folder.replace("-", " "))

    def check_name(s):
        if not re.match(r"^[A-Za-z0-9._-]+$", s):
            return "letters, digits, - _ . only"
        if os.path.exists(os.path.join(docs, folder, s if s.endswith(".md") else s + ".md")):
            return f"docs/{folder}/{s} already exists"
        return None

    name = ask("File name", default=slugify(v["title"]), check=check_name)
    if not name.endswith(".md"):
        name += ".md"
    page_rel = f"{folder}/{name}"

    # -- optional second nav category (same file, listed twice in SUMMARY.md)
    # Same list and numbers as the category menu above; the first pick can't be chosen again.
    v["also"] = None
    if yes("Also list it under another nav category?", default=False):
        while True:
            val = ask("Category number, same list as above (Enter = none)", default="")
            if not val:
                break
            if not (val.isdigit() and 1 <= int(val) <= len(folders)):
                print(f"  pick a number from 1 to {len(folders)}")
                continue
            if folders[int(val) - 1] == folder:
                print("  that's the page's own category; pick another one")
                continue
            other = folders[int(val) - 1]
            v["also"] = folder_label.get(other, other.replace("-", " "))
            break

    # -- intro
    print("\nIntro text (a blank paragraph 1 leaves a TODO line to fill in later).")
    v["intro1"] = ask("Intro paragraph 1") or "TODO: intro paragraph 1"
    v["intro2"] = ask("Intro paragraph 2 (Enter = leave it out)")

    # -- video
    print()
    v["yt"] = ask("YouTube link or video ID", required=True,
                  check=lambda s: None if youtube_id(s) else "couldn't find a video ID in that")
    v["yt"] = youtube_id(v["yt"])
    v["video_title"] = ask("Video title", default=v["title"])

    # -- course card
    cards = find_cards(".")
    canon_list = list(cards)
    print("\nCourse card:")
    opts = [cards[c]["title"] + ("" if cards[c]["aff"] else "  (no affiliate link yet)") for c in canon_list]
    opts += ["New card (enter links)", "No card"]
    idx = choose("Pick a number", opts)
    if idx < len(canon_list):
        v["canon"] = canon_list[idx]
        v["aff"] = cards[v["canon"]]["aff"] or ask(
            "Affiliate link (Enter = use the course link)", default=v["canon"])
    elif idx == len(canon_list):
        v["aff"] = ask("Affiliate link (e.g. https://oreillymedia.pxf.io/...)", required=True)
        v["canon"] = ask("Course page URL (for the card preview)", default=v["aff"])
    else:
        v["aff"] = v["canon"] = None

    # -- lab
    print()
    v["lead_in"] = ask("Lab lead-in line", default=DEFAULT_LEAD_IN)
    if args.sandbox is None:
        v["sandbox"] = yes("Add the sandbox box?", default=False)
    else:
        v["sandbox"] = args.sandbox
        print(f"Sandbox box: {'yes' if args.sandbox else 'no'} (from the command line)")
    if v["sandbox"] and not os.path.exists(SANDBOX_SNIPPET):
        print(f"  Note: {SANDBOX_SNIPPET} not found; the build will fail until it exists.")

    if labs:
        print(f"Looking for labs in {os.path.abspath(labs)}")
    else:
        print(f"Labs repo not found at {os.path.abspath(args.labs)} (use --labs PATH). "
              "Names you type are used as-is.")

    def clean(s):
        s = s.strip().strip('"\'').replace("\\", "/")
        s = re.sub(r"^https?://github\.com/[^/]+/daves-cli-labs/(?:tree|blob)/[^/]+/", "", s)
        if labs:
            absl = os.path.abspath(labs).replace("\\", "/") + "/"
            if os.path.abspath(s).replace("\\", "/").startswith(absl):
                s = os.path.abspath(s).replace("\\", "/")[len(absl):]
        s = re.sub(r"^(?:\./)+", "", s)
        s = re.sub(r"^(?:\.\./)?daves-cli-labs/", "", s)
        return s.strip("/")

    def lab_dirs():
        out = []
        for dirpath, dirnames, _ in os.walk(labs):
            dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
            rel = os.path.relpath(dirpath, labs).replace("\\", "/")
            if rel != "." and rel.count("/") < 2:
                out.append(rel)
        return out

    lab_folder, lab_file = "", ""
    all_dirs = lab_dirs() if labs else []
    if readline and all_dirs:
        def complete(text, state):
            opts = [d + "/" for d in all_dirs if d.lower().startswith(text.lower())]
            return opts[state] if state < len(opts) else None
        readline.set_completer_delims("")
        readline.set_completer(complete)
        readline.parse_and_bind("bind ^I rl_complete" if "libedit" in (readline.__doc__ or "")
                                else "tab: complete")
    top_dirs = [d for d in all_dirs if "/" not in d]

    def show_columns(items):
        import shutil
        cells = [f"{n:>3}) {d}" for n, d in enumerate(items, 1)]
        width = max(len(c) for c in cells) + 2
        cols = max(1, min(4, shutil.get_terminal_size((100, 20)).columns // width))
        rows = -(-len(cells) // cols)
        for r in range(rows):
            print("".join(cells[r + c * rows].ljust(width) for c in range(cols) if r + c * rows < len(cells)).rstrip())

    def sub_pick(folder):
        """Folder with no .md of its own but subfolders: pick one of those."""
        path = os.path.join(labs, folder)
        if any(f.lower().endswith(".md") for f in os.listdir(path)):
            return folder
        subs = sorted(d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d)) and not d.startswith("."))
        if not subs:
            return folder
        print(f"\n{folder}/ holds these folders:")
        show_columns(subs)
        idx = choose_quiet("Pick a number (Enter = use {}/ itself)".format(folder), len(subs))
        return folder if idx is None else sub_pick(f"{folder}/{subs[idx]}")

    def choose_quiet(prompt, count):
        while True:
            val = ask(prompt, default="")
            if not val:
                return None
            if val.isdigit() and 1 <= int(val) <= count:
                return int(val) - 1
            print(f"  pick a number from 1 to {count}")

    if top_dirs:
        print("\ndaves-cli-labs folders:")
        show_columns(top_dirs)
    while True:
        raw = ask("Lab folder: pick a number or type a name (Enter = none)", default="")
        if raw.isdigit() and top_dirs:
            if 1 <= int(raw) <= len(top_dirs):
                lab_folder = sub_pick(top_dirs[int(raw) - 1])
                break
            print(f"  pick a number from 1 to {len(top_dirs)}")
            continue
        val = clean(raw)
        if not val:
            if yes("No lab on this page?", default=False):
                break
            continue
        if val.lower().endswith(".md"):  # a file was given: split it
            val, lab_file = posixpath.split(val)
        if labs and os.path.isdir(os.path.join(labs, val)):
            lab_folder = sub_pick(val) if not lab_file else val
            break
        if not labs:
            if yes(f"Can't check it (labs repo not found). Use '{val}' anyway?", default=False):
                lab_folder = val
                break
            continue
        low = val.lower()
        hits = [d for d in all_dirs if low in d.lower()]
        names = {d.lower(): d for d in all_dirs}
        names.update({posixpath.basename(d).lower(): d for d in all_dirs})
        for close in difflib.get_close_matches(low, list(names), n=8, cutoff=0.5):
            if names[close] not in hits:
                hits.append(names[close])
        if not hits:
            print(f"  '{val}' isn't in {labs}/ and nothing looks like it. Try part of the name, or press Tab.")
            continue
        print(f"  '{val}' isn't a folder. Did you mean:")
        idx = choose("Pick a number (Enter = type again)", hits[:20], allow_blank=True)
        if idx is not None:
            lab_folder = sub_pick(hits[idx])
            break
    if readline:
        readline.set_completer(None)
    if lab_folder:
        print(f"  Lab folder: {lab_folder}")
    v["lab_folder"] = lab_folder
    v["files_link"] = False
    if lab_folder:
        extras = []
        if labs and os.path.isdir(os.path.join(labs, lab_folder)):
            for _, dirnames, files in os.walk(os.path.join(labs, lab_folder)):
                dirnames[:] = [d for d in dirnames if not d.startswith(".")]
                extras += [f for f in files if not f.lower().endswith(".md") and not f.startswith(".")]
        if extras:
            shown = ", ".join(sorted(extras)[:5]) + (" ..." if len(extras) > 5 else "")
            print(f"  Scripts/files in that folder: {shown}")
        else:
            print("  That folder has no scripts or config files (only .md).")
        v["files_link"] = yes('Add the "Lab Files & Scripts" link to GitHub?', default=False)
        scripts = find_scripts(os.path.join(labs, lab_folder)) if labs else []
        if args.scripts is not None:
            v["scripts"] = args.scripts
            print(f"Lab scripts as code boxes: {'yes' if args.scripts else 'no'} (from the command line)")
        elif scripts:
            print(f"  Scripts in the top of that folder: {', '.join(scripts)}")
            v["scripts"] = yes("Show them as code boxes at the end of the page?", default=True)
        elif not labs:
            v["scripts"] = yes("Show the lab folder's scripts as code boxes at the end of the page?", default=False)

    v["snippet"] = ""
    if lab_folder:
        snip = ""
        if lab_file:
            snip = f"{lab_folder}/{lab_file}"
        elif labs:
            base = os.path.join(labs, lab_folder)
            mds = []
            for dirpath, dirnames, files in os.walk(base):
                dirnames[:] = sorted(d for d in dirnames if not d.startswith("."))
                sub = os.path.relpath(dirpath, base).replace("\\", "/")
                if sub.count("/") >= 2:
                    dirnames[:] = []
                mds += [f if sub == "." else f"{sub}/{f}" for f in sorted(files) if f.lower().endswith(".md")]
            if mds:
                print("Lab file to include:")
                opts = mds + ["None"]
                default = str(mds.index("README.md") + 1) if "README.md" in mds else None
                for n, label in enumerate(opts, 1):
                    print(f"  {n:>2}) {label}")
                while True:
                    pick = ask("Pick a number", default=default, required=True)
                    if pick.isdigit() and 1 <= int(pick) <= len(opts):
                        break
                    print(f"  pick a number from 1 to {len(opts)}")
                if int(pick) <= len(mds):
                    snip = f"{lab_folder}/{mds[int(pick) - 1]}"
            else:
                print(f"  There are no .md files in {lab_folder}/.")
                snip = clean(ask("Type the lab file's path inside daves-cli-labs (- = no lab file)",
                                 required=True,
                                 check=lambda x: None if x == "-" or os.path.isfile(os.path.join(labs, clean(x)))
                                 else "not found, try again")).rstrip("!")
                snip = "" if snip == "-" else snip
        else:
            snip = clean(ask("Lab file to include (- = none)", default=f"{lab_folder}/README.md"))
            snip = "" if snip == "-" else snip
        if snip:
            line_default = ""
            if labs and os.path.isfile(os.path.join(labs, snip)):
                # suggest starting after the file's first H1, so the lab title isn't repeated
                with open(os.path.join(labs, snip), encoding="utf-8") as f:
                    for n, line in enumerate(f, 1):
                        if line.startswith("# "):
                            line_default = str(n + 1)
                            break
            start = ask("At what line would you like to start grabbing the lab from? (- = whole file)",
                        default=line_default,
                        check=lambda s: None if s == "-" or s.isdigit() else "a line number")
            v["snippet"] = f"{snip}:{start}" if start and start != "-" else snip

    # -- next up
    v["next"] = None
    links = [it for it in nav_items if it["link"] and it["link"].endswith(".md") and it["link"] != "index.md"]
    print()
    while True:
        term = ask("Next UP (link at the end of the page): type a word from that page's title (Enter = none)", default="")
        if not term:
            break
        hits = [it for it in links if term.lower() in it["title"].lower()]
        if not hits:
            print("  no match, try another word")
            continue
        idx = choose("Pick a number (Enter = search again)",
                     [f"{h['title']}  ({h['link']})" for h in hits[:20]], allow_blank=True)
        if idx is not None:
            hit = hits[idx]
            v["next"] = (hit["title"], posixpath.relpath(hit["link"], folder))
            break

    # -- build
    # -- lab file: heading title, video + website links, live "Last tested" line
    lab_file_path, lab_old, lab_new = None, None, None
    if labs and v["snippet"]:
        snip_file, _, snip_start = v["snippet"].partition(":")
        lab_file_path = os.path.join(labs, snip_file)
        v["lab_title"] = lab_h1(lab_file_path)
        video_md = f"[{v['video_title']}](https://youtu.be/{v['yt']})"
        final_url = FINAL_SITE + site_path(page_rel) + "#lab"
        start = int(snip_start) if snip_start.isdigit() else None
        lab_old, lab_new, shift, tested = prepare_lab_file(lab_file_path, video_md, final_url, start)
        if shift:
            v["snippet"] = f"{snip_file}:{start + shift}"
        if tested:
            v["tested"] = f"{snip_file}:tested"

    page = build_page(v)
    link_body = f"[{v['title']}]({page_rel})"

    def date_of(link):
        return front_matter_date(os.path.join(docs, link))

    new_nav, nav_msg = add_to_nav(nav_text, folder, label, link_body, v["date"], date_of)
    if v["also"]:
        new_nav, also_msg = add_to_section(new_nav, v["also"], link_body, v["date"], date_of)
        nav_msg += f"; {also_msg}"

    print("\n" + "=" * 70)
    print(f"docs/{page_rel}")
    print("=" * 70)
    print(page)
    print("=" * 70)
    print(f"docs/{NAV}: {nav_msg}")
    print(f"  * {link_body}")
    if lab_file_path:
        show_lab_diff(lab_file_path, lab_old, lab_new)

    if args.dry_run:
        page_address(page_rel)
        print("\nDry run: nothing was written.")
        return
    if not yes("\nWrite these files?"):
        print("Nothing was written.")
        return

    os.makedirs(os.path.join(docs, folder), exist_ok=True)
    with open(os.path.join(docs, page_rel), "x", encoding="utf-8") as f:
        f.write(page)
    with open(nav_path, "w", encoding="utf-8") as f:
        f.write(new_nav)
    print(f"\nWrote docs/{page_rel} and updated docs/{NAV}.")
    if lab_old is not None and lab_new != lab_old:
        with open(lab_file_path, "w", encoding="utf-8", newline="") as f:
            f.write(lab_new)
        print(f"Updated {lab_file_path}. Push daves-cli-labs too.")
    page_address(page_rel)
    if v["aff"] and v["canon"] not in cards:
        print("New card: its preview is fetched on the next build (delete .cache if it doesn't show).")
    if any(s.startswith("TODO") for s in (v["intro1"],)):
        print("Remember to replace the TODO intro lines.")


if __name__ == "__main__":
    main()
