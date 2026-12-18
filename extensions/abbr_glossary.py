"""Site-wide abbreviation glossary for Python-Markdown's `abbr` extension.

- Loads `*[ABBR]: Full name` lines from a glossary file into every page.
  A definition on the page itself wins, so a page can override a term:
      *[KVM]: keyboard, video and mouse switch
  or switch it off for that page:
      *[KVM]: ""
- With `first_only` on (default), only the first use of each abbreviation
  in the page text gets the tooltip; later uses become plain text.
  Headings never get tooltips and don't count as the first use.

Enable in zensical.toml:
    [project.markdown_extensions.abbr_glossary]
    glossary = "snippets/glossary.md"
"""

import os
import xml.etree.ElementTree as etree

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor
from markdown.treeprocessors import Treeprocessor

_cache = {}


def _read_glossary(path):
    try:
        mtime = os.path.getmtime(path)
    except OSError:
        return []
    hit = _cache.get(path)
    if hit and hit[0] == mtime:
        return hit[1]
    with open(path, encoding="utf-8") as f:
        lines = [ln.rstrip("\n") for ln in f if ln.startswith("*[")]
    _cache[path] = (mtime, lines)
    return lines


class GlossaryPreprocessor(Preprocessor):
    """Put the glossary at the TOP of the page so the page's own
    definitions (read later) override it."""

    def __init__(self, md, path):
        super().__init__(md)
        self.path = path

    def run(self, lines):
        gloss = _read_glossary(self.path)
        if not gloss:
            return lines
        return gloss + [""] + lines


HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


class FirstOnlyTreeprocessor(Treeprocessor):
    """Keep the tooltip on the first use of each abbreviation only."""

    def run(self, root):
        parents = {child: parent for parent in root.iter() for child in parent}

        def in_heading(el):
            while el in parents:
                el = parents[el]
                if el.tag in HEADINGS:
                    return True
            return False

        seen = set()
        repeats = []
        for el in root.iter("abbr"):
            key = el.text
            if key in seen or in_heading(el):
                repeats.append(el)
            else:
                seen.add(key)
        for el in repeats:
            parent = parents[el]
            text = (el.text or "") + (el.tail or "")
            idx = list(parent).index(el)
            if idx > 0:
                prev = parent[idx - 1]
                prev.tail = (prev.tail or "") + text
            else:
                parent.text = (parent.text or "") + text
            parent.remove(el)


class AbbrGlossaryExtension(Extension):
    def __init__(self, **kwargs):
        self.config = {
            "glossary": ["snippets/glossary.md", "Path to the glossary file"],
            "first_only": [True, "Tooltip on the first use per page only"],
        }
        super().__init__(**kwargs)

    def extendMarkdown(self, md):
        md.preprocessors.register(
            GlossaryPreprocessor(md, self.getConfig("glossary")), "abbr_glossary", 35
        )
        if self.getConfig("first_only"):
            # 'abbr' treeprocessor is priority 7; run just after it.
            md.treeprocessors.register(FirstOnlyTreeprocessor(md), "abbr_first_only", 6.5)


def makeExtension(**kwargs):
    return AbbrGlossaryExtension(**kwargs)
