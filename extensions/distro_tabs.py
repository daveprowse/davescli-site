"""Turn GitHub-friendly distro sections into content tabs on the site.

Write this in a lab (reads fine on GitHub: bold labels + code blocks,
the HTML comments are invisible there):

    <!-- tabs -->
    **Debian**

    ```bash
    sudo apt install qemu-kvm
    ```

    **Fedora**

    ```bash
    sudo dnf install @virtualization
    ```
    <!-- /tabs -->

On the site it becomes `=== "Debian"` / `=== "Fedora"` tabs.
Labels are any line that is only **bold text** (a trailing colon is fine).

Enable in zensical.toml:
    distro_tabs = {}
"""

import re

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor

START = re.compile(r"^\s*<!--\s*tabs\s*-->\s*$")
END = re.compile(r"^\s*<!--\s*/tabs\s*-->\s*$")
LABEL = re.compile(r"^\s*\*\*(?P<label>[^*]+?):?\*\*:?\s*$")


class DistroTabsPreprocessor(Preprocessor):
    def run(self, lines):
        out = []
        i = 0
        while i < len(lines):
            if not START.match(lines[i]):
                out.append(lines[i])
                i += 1
                continue
            # collect the block
            j = i + 1
            while j < len(lines) and not END.match(lines[j]):
                j += 1
            if j == len(lines):  # no closing marker: leave untouched
                out.append(lines[i])
                i += 1
                continue
            out.extend(self.convert(lines[i + 1:j]))
            i = j + 1
        return out

    @staticmethod
    def convert(block):
        out = [""]
        in_fence = None
        for line in block:
            fence = re.match(r"^\s*(`{3,}|~{3,})", line)
            if fence:
                mark = fence.group(1)
                if in_fence is None:
                    in_fence = mark
                elif mark.startswith(in_fence[0]) and len(mark) >= len(in_fence):
                    in_fence = None
            m = LABEL.match(line) if in_fence is None and not fence else None
            if m:
                out += ["", f'=== "{m.group("label").strip()}"', ""]
            elif line.strip():
                out.append("    " + line)
            else:
                out.append("")
        out.append("")
        return out


class DistroTabsExtension(Extension):
    def extendMarkdown(self, md):
        # after pymdownx.snippets (32) so included lab files are converted,
        # before whitespace normalizing (30) and fenced code handling.
        md.preprocessors.register(DistroTabsPreprocessor(md), "distro_tabs", 31)


def makeExtension(**kwargs):
    return DistroTabsExtension(**kwargs)
