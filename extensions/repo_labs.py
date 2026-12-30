"""Show labs from the hands-on-linux repo on a page, each in a collapsed box.

Put one marker per lab where it should go:

    <!-- repo-lab: day1-labs/lab1.md -->

The file is read from the repo folder next to this one (default
../hands-on-linux), so the page always shows the current lab. It becomes:

    ## Lab 1 - Networking Commands & Configurations   (link to it with #lab-1)
    ??? abstract "Open Lab 1"
        ...the lab, headings one level lower...

What it takes care of, so the repo can stay plain GitHub Markdown:
  * Links between the repo's files go to the matching lab on the site. A file
    that is on no page gets a link to GitHub instead.
  * Scripts named in the text (`local-stats.sh`) that sit next to the file are
    added at the end of its box as code boxes.
  * Notes become note boxes: `> Note: ...` or `> **Note:** ...` (also Tip,
    Important, Warning and Caution, and GitHub's own `> [!NOTE]`). Other >
    quotes stay quotes.
  * Lists that GitHub accepts but Python-Markdown doesn't (3-space indents, no
    blank line before a list or quote) are straightened out. A --- right under text
    stays a line instead of turning that text into a heading.

Keep all pages with markers in the same docs/ folder. A missing file stops the
build, so a lab can't silently disappear from the site.

Options (zensical.toml, under [project.markdown_extensions]):
    repo_labs.repo_path = "../hands-on-linux"
    repo_labs.repo_url = "https://github.com/daveprowse/hands-on-linux"
    repo_labs.docs_path = "docs"
    repo_labs.box_type = "abstract"      # admonition type
    repo_labs.label = "Open {name}"      # {name} = "Lab 1"
"""

import os
import posixpath
import re
import sys

from markdown import Extension
from markdown.preprocessors import Preprocessor

MARKER_RE = re.compile(r"^ {0,3}<!--\s*repo-lab:\s*(\S+)\s*-->\s*$")
FENCE_RE = re.compile(r"^((?:\s|>)*)(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
ITEM_RE = re.compile(r"^( *)([-*+]|\d+[.)])( +)(?=\S)")
HRULE_RE = re.compile(r"^ {0,3}([-*_])( *\1){2,} *$")
QUOTE_ITEM_RE = re.compile(r"^((?:> ?)+)(?:[-*+]|\d+[.)]) +\S")
LINK_RE = re.compile(r"(\]\()(?!<|https?:|mailto:|#|/)([^)\s#]+)(#[^)\s]*)?(\))")
IMAGE_RE = re.compile(r"!\[[^\[\]]*$")
SCRIPT_RE = re.compile(r"`(?:\./)?([\w.-]+\.sh)`")
EMOJI_RE = re.compile(r"^[^\w`*(\[]+")


NOTE_TYPES = {"note": "note", "tip": "tip", "important": "info",
              "warning": "warning", "caution": "danger"}
QUOTE_RE = re.compile(r"^( *)> ?(.*)$")
NOTE_RE = re.compile(
    r"^(?:\*\*({0}):?\*\*:?|({0}):|\[!({0})\])\s*(.*)$".format("|".join(NOTE_TYPES)), re.I)


def _log(msg):
    print(f"repo_labs: {msg}", file=sys.stderr)


def _anchor(path):
    """day1-labs/lab1.md -> lab-1, z-more-stuff/appendix-5a-x.md -> appendix-5a"""
    stem = posixpath.splitext(posixpath.basename(path))[0].lower()
    m = re.match(r"(lab|appendix)[-_]?(\d+[a-z]?|x\d+)(?![a-z0-9])", stem)
    return f"{m.group(1)}-{m.group(2)}" if m else re.sub(r"[\W_]+", "-", stem).strip("-")


def _straighten_lists(lines):
    """Re-indent list content to 4 spaces per level, with a blank line before lists."""
    out, stack, fence, prev_text = [], [], None, False
    fence_pad, quote_fence, quote_text = "", False, False
    for raw in lines:
        line = raw.expandtabs(4)
        if not line.strip():
            out.append("")
            prev_text = False
            continue
        indent = len(line) - len(line.lstrip(" "))
        if fence is None:
            item = None if HRULE_RE.match(line) else ITEM_RE.match(line)
            after_blank = bool(out) and not out[-1].strip()
            # Leave the levels whose content starts to the right of this line
            if item or after_blank or HEADING_RE.match(line.strip()) or FENCE_RE.match(line):
                while stack and indent < stack[-1]:
                    stack.pop()
            if item and not (indent >= (stack[-1] if stack else 0) + 4):
                base = stack[-1] if stack else 0
                if prev_text and not stack:
                    out.append("")
                pad = "    " * len(stack)
                rest = line[item.end():]
                out.append(f"{pad}{item.group(2).replace(')', '.')} {rest}")
                stack.append(max(item.end(), base + 2) if len(item.group(3)) <= 4 else item.end(2) + 1)
                prev_text = False
                m = FENCE_RE.match(rest)
                fence = m.group(2) if m else None
                continue
        base = stack[-1] if stack else 0
        body = line[min(indent, base):]
        m = FENCE_RE.match(body)
        if fence:
            if m and m.group(2)[0] == fence[0] and len(m.group(2)) >= len(fence) \
                    and not body[m.end():].strip():
                fence, body = None, fence_pad + body.strip()  # line up with the opening
        elif m and ">" not in m.group(1):
            fence, fence_pad = m.group(2), m.group(1)
        elif HRULE_RE.match(body) and out and out[-1].strip():
            out.append("")
        # A > quote right under text needs a blank line too
        if fence is None and body.startswith(">") and out and out[-1].strip() \
                and not out[-1].lstrip().startswith(">"):
            out.append("")
        # Same blank-line rule for lists inside > quotes
        if body.startswith(">"):
            q = None if quote_fence else QUOTE_ITEM_RE.match(body)
            if q and quote_text:
                out.append("    " * len(stack) + q.group(1).rstrip())
            if m:
                quote_fence = not quote_fence
            quote_text = not (q or m or quote_fence) and bool(body.strip("> "))
        else:
            quote_fence = quote_text = False
        out.append("    " * len(stack) + body)
        prev_text = not stack and fence is None and not m and not HEADING_RE.match(body)
    return out


def _note_start(text):
    """(type, title, rest) if the text starts a note, else None."""
    m = NOTE_RE.match(text)
    if m:
        kind = next(g for g in m.groups()[:3] if g)
        return NOTE_TYPES[kind.lower()], kind.capitalize(), m.group(4)
    # A longer bold label, such as **Note on epoch:** or **Security note:**
    m = re.match(r"^\*\*(note\b[^*]*?|[\w -]+ note):?\*\*:?\s*(.*)$", text, re.I)
    if m:
        return "note", m.group(1).replace("`", "").replace('"', "'"), m.group(2)
    return None


def _note_boxes(lines):
    """Turn > quotes that start with "Note:" and the like into admonitions."""
    out, i, fence = [], 0, None
    while i < len(lines):
        m = FENCE_RE.match(lines[i])
        if m and ">" not in m.group(1):
            if fence is None:
                fence = m.group(2)
            elif m.group(2)[0] == fence[0] and len(m.group(2)) >= len(fence):
                fence = None
        first = QUOTE_RE.match(lines[i]) if fence is None else None
        note = first and _note_start(first.group(2))
        if not note:
            # Copy a whole quote in one go, so only its first line can start a box
            out.append(lines[i])
            i += 1
            while first and i < len(lines) and QUOTE_RE.match(lines[i]):
                out.append(lines[i])
                i += 1
            continue
        # A box only works at a list level: whole steps of 4 spaces
        pad = " " * (len(first.group(1)) // 4 * 4)
        kind, title, rest = note
        body, quote_fence = [rest], False
        i += 1
        # Up to the end of the quote, or the next "Note:" in it
        while i < len(lines) and lines[i].strip():
            q = QUOTE_RE.match(lines[i])
            text = q.group(2) if q else lines[i].strip()
            if text.lstrip().startswith("```"):
                quote_fence = not quote_fence
            elif q and not quote_fence and not body[-1].strip() and _note_start(text):
                break
            body.append(text)
            i += 1
        while body and not body[0].strip():
            body.pop(0)
        out += ["", f'{pad}!!! {kind} "{title}"', ""]
        out += [f"{pad}    {b}" if b.strip() else "" for b in body] + [""]
    return out


class RepoLabsPreprocessor(Preprocessor):
    def __init__(self, md, config):
        super().__init__(md)
        self.repo_path = config["repo_path"]
        self.repo_url = config["repo_url"].rstrip("/")
        self.docs_path = config["docs_path"]
        self.box_type = config["box_type"]
        self.label = config["label"]

    def _page_map(self):
        """Which docs page shows which repo file, read from the markers."""
        pages = {}
        for root, _, files in os.walk(self.docs_path):
            for name in files:
                if not name.endswith(".md"):
                    continue
                with open(os.path.join(root, name), encoding="utf-8") as fh:
                    for line in fh:
                        m = MARKER_RE.match(line)
                        if m:
                            pages[posixpath.normpath(m.group(1))] = name
        return pages

    def _links(self, line, path, pages, here):
        def fix(m):
            target = posixpath.normpath(posixpath.join(posixpath.dirname(path), m.group(2)))
            if target in pages:
                page = "" if target in here else pages[target]
                url = f"{page}{m.group(3) or '#' + _anchor(target)}"
            else:
                if not os.path.exists(os.path.join(self.repo_path, target)):
                    _log(f"{path} links to {target}, which is not in the repo")
                url = f"{self.repo_url}/blob/HEAD/{target}{m.group(3) or ''}"
                if IMAGE_RE.search(line[:m.start()]):
                    # A picture needs the file itself, not GitHub's page about it
                    raw = self.repo_url.replace("//github.com/", "//raw.githubusercontent.com/")
                    url = f"{raw}/HEAD/{target}"
            return f"{m.group(1)}{url}{m.group(4)}"
        return LINK_RE.sub(fix, line)

    def _lab(self, path, pages, here):
        full = os.path.join(self.repo_path, path)
        try:
            with open(full, encoding="utf-8") as fh:
                text = fh.read()
        except OSError as err:
            raise FileNotFoundError(
                f"repo_labs: {full} not found. Is the hands-on-linux repo next to the site repo?"
            ) from err

        title, body, fence, scripts = None, [], None, []
        for line in _note_boxes(_straighten_lists(text.splitlines())):
            m = FENCE_RE.match(line)
            if fence:
                if m and m.group(2)[0] == fence[0] and len(m.group(2)) >= len(fence):
                    fence = None
                body.append(line)
                continue
            if m:
                fence = m.group(2)
                body.append(line)
                continue
            h = HEADING_RE.match(line)
            if h and title is None:
                title = EMOJI_RE.sub("", h.group(2))
                title = re.sub(r"^LAB\b", "Lab", title)
                continue
            if h:
                level = min(max(len(h.group(1)) + 1, 3), 6)
                line = f"{'#' * level} {h.group(2)}"
            for name in SCRIPT_RE.findall(line):
                if name not in scripts:
                    scripts.append(name)
            body.append(self._links(line, path, pages, here))

        # --- lines and blanks at either end look odd inside a box
        for end in (0, -1):
            while body and (not body[end].strip() or HRULE_RE.match(body[end])):
                body.pop(end)

        for name in scripts:
            script = os.path.join(os.path.dirname(full), name)
            if not os.path.isfile(script):
                continue
            with open(script, encoding="utf-8") as fh:
                code = fh.read().rstrip("\n")
            ticks = "`" * max([3] + [len(r) + 1 for r in re.findall(r"`{3,}", code)])
            body += ["", f'??? labscript "Show {name}"', "", f'    {ticks}bash title="{name}"']
            body += ["    " + c if c else "" for c in code.split("\n")] + [f"    {ticks}"]

        title = title or posixpath.basename(path)
        m = re.match(r"(Lab|Appendix)\s+\w+", title)
        label = self.label.replace("{name}", m.group(0) if m else title).replace('"', "'")
        return ["", f"## {title} {{ #{_anchor(path)} }}", "",
                f'??? {self.box_type} pt-repo-lab "{label}"', "",
                *["    " + b if b.strip() else "" for b in body], ""]

    def run(self, lines):
        here = {posixpath.normpath(m.group(1)) for m in map(MARKER_RE.match, lines) if m}
        if not here:
            return lines
        pages, out = self._page_map(), []
        for line in lines:
            m = MARKER_RE.match(line)
            out += self._lab(posixpath.normpath(m.group(1)), pages, here) if m else [line]
        return out


class RepoLabsExtension(Extension):
    def __init__(self, **kwargs):
        self.config = {
            "repo_path": ["../hands-on-linux", "Path to the labs repo"],
            "repo_url": ["https://github.com/daveprowse/hands-on-linux", "Its address on GitHub"],
            "docs_path": ["docs", "The site's docs folder"],
            "box_type": ["abstract", "Admonition type of the collapsed box"],
            "label": ["Open {name}", "Text on the collapsed box; {name} = e.g. 'Lab 1'"],
        }
        super().__init__(**kwargs)

    def extendMarkdown(self, md):
        # After lab_appendices (28), which would otherwise box the appendices a
        # second time; before fenced code (25).
        md.preprocessors.register(RepoLabsPreprocessor(md, self.getConfigs()), "repo_labs", 27)


def makeExtension(**kwargs):
    return RepoLabsExtension(**kwargs)
