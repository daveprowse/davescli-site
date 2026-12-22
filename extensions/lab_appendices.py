"""Make lab appendices collapsible on the webpage.

The lab doc (daves-cli-labs repo) stays plain Markdown, so GitHub shows it
as usual. On the site, every H2 that starts with "Appendix" keeps its
heading (so the table of contents and #appendix-... links still work), and
everything under it, up to the next H1/H2, goes into a collapsed box:

    ## Appendix E: Install Debian with the Scripts (Terminal)
    ??? abstract pt-appendix "Show Appendix E"
        ...the appendix...

A link to the appendix (or to a heading inside it) opens the box:
docs/assets/javascripts/open-on-link.js does that.

Links to headings that miss by punctuation get fixed too. GitHub and the
site make anchors slightly differently ("a - b" or "a & b" gives "a---b" or
"a--b" on GitHub, "a-b" on the site; an em dash differs too). So a lab doc
link that works on GitHub can point nowhere on the site. Any "#..." link on
the page that matches no id is pointed at the heading whose id has the same
letters and digits. Links that still match nothing are listed in the build
output.

Pages without an "## Appendix" heading are never touched. Headings inside
fenced code blocks (e.g. a "## comment" in a bash script) are ignored.

Options (zensical.toml, under [project.markdown_extensions]):
    lab_appendices.pattern = "Appendix"     # H2 text must start with this
    lab_appendices.label = "Show {name}"     # {name} = "Appendix E"
    lab_appendices.box_type = "abstract"     # admonition type
"""

import re
import sys

from markdown import Extension
from markdown.preprocessors import Preprocessor
from markdown.treeprocessors import Treeprocessor

FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
HEADING_RE = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
HRULE_RE = re.compile(r"^ {0,3}([-*_])( *\1){2,} *$")


class LabAppendicesPreprocessor(Preprocessor):
    def __init__(self, md, config):
        super().__init__(md)
        pattern = re.escape(config["pattern"])
        # "Appendix E: Title" -> name "Appendix E"; "Appendix: Title" -> "Appendix"
        self.start_re = re.compile(rf"^({pattern}(?:\s+[\w.-]+)?)\b", re.I)
        self.label = config["label"]
        self.box_type = config["box_type"]

    def _heading_levels(self, lines):
        """Heading level per line (0 = not a heading), skipping fenced code."""
        levels, fence = [], None
        for line in lines:
            m = FENCE_RE.match(line)
            if fence:
                if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                    fence = None
                levels.append(0)
                continue
            if m:
                fence = m.group(1)
                levels.append(0)
                continue
            h = HEADING_RE.match(line)
            levels.append(len(h.group(1)) if h else 0)
        return levels

    def run(self, lines):
        levels = self._heading_levels(lines)
        out, i, n = [], 0, len(lines)
        while i < n:
            line = lines[i]
            name = None
            if levels[i] == 2:
                m = self.start_re.match(HEADING_RE.match(line).group(2))
                if m:
                    name = m.group(1).rstrip(":.-")
            if not name:
                out.append(line)
                i += 1
                continue
            # Section body: up to the next H1/H2 or the end.
            j = i + 1
            while j < n and not (levels[j] and levels[j] <= 2):
                j += 1
            body = lines[i + 1:j]
            # Trailing blank lines and --- separators stay outside the box.
            tail = []
            while body and (not body[-1].strip() or HRULE_RE.match(body[-1])):
                tail.insert(0, body.pop())
            while body and not body[0].strip():
                body.pop(0)
            out.append(line)
            if body:
                label = self.label.replace("{name}", name).replace('"', "'")
                out += ["", f'??? {self.box_type} pt-appendix "{label}"', ""]
                out += ["    " + b if b.strip() else "" for b in body]
            out += [""] + tail
            i = j
        return out


def _key(text):
    return re.sub(r"[\W_]+", "", text.lower())


class AnchorFixTreeprocessor(Treeprocessor):
    """Point '#...' links that match no id at the id with the same letters/digits."""

    def run(self, root):
        ids = {el.get("id") for el in root.iter() if el.get("id")}
        keys = {}
        for i in ids:
            keys.setdefault(_key(i), i)
        for a in root.iter("a"):
            href = a.get("href") or ""
            if not href.startswith("#") or len(href) < 2:
                continue
            frag = href[1:]
            if frag in ids:
                continue
            match = keys.get(_key(frag))
            if match:
                a.set("href", "#" + match)
            else:
                print(f"lab_appendices: link {href} matches no heading on this page", file=sys.stderr)


class LabAppendicesExtension(Extension):
    def __init__(self, **kwargs):
        self.config = {
            "pattern": ["Appendix", "H2 headings starting with this text get collapsed"],
            "label": ["Show {name}", "Text on the collapsed box; {name} = e.g. 'Appendix E'"],
            "box_type": ["abstract", "Admonition type of the collapsed box"],
        }
        super().__init__(**kwargs)

    def extendMarkdown(self, md):
        # After snippets (32) and lab_scripts (29), so the appendix pulled in
        # from the lab doc is there and "## Lab Scripts" ends the last one;
        # before fenced code (25).
        md.preprocessors.register(
            LabAppendicesPreprocessor(md, self.getConfigs()), "lab_appendices", 28
        )
        # After toc (5) has given the headings their ids.
        md.treeprocessors.register(AnchorFixTreeprocessor(md), "lab_anchor_fix", 4)


def makeExtension(**kwargs):
    return LabAppendicesExtension(**kwargs)
