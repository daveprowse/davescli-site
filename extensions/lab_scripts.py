"""Show a lab folder's scripts as code boxes at the end of a lab page.

Opt-in per page. Put this marker where the scripts should go (new_lab.py
writes it for you, just above "## That's it! Enjoy!"):

    <!-- lab-scripts: linux-commands/20-linux-analysis-commands -->

The folder is relative to the labs repo (labs_path, default
../daves-cli-labs). Every script in the top level of that folder becomes:

    ## Lab Scripts
    ### <title>
    ??? abstract "Show <file name>"      (collapsed; click to open)
        ```bash title="<file name>"
        ...the script...
        ```

so each one shows up in the right-hand table of contents.

Title: the file name, unless the script has a comment like `# Title: Debian
audit` in its first 15 lines.

Only some scripts? List them after a | in the order you want:

    <!-- lab-scripts: proxmox/proxmox-prometheus-k8s-terraform | deploy.sh z-destroy.sh -->

Where it goes: at the marker, unless the page has appendices ("## Appendix
..." H2s, e.g. from the lab doc) above it. Then the scripts move up to just
before the first appendix, so the page reads steps -> scripts -> appendices.
A --- line goes above and below the section (no doubles).

On a site without this extension the marker is just an HTML comment and
shows nothing. Pages without the marker are never touched.

Options (zensical.toml, under [project.markdown_extensions]):
    lab_scripts.labs_path = "../daves-cli-labs"
    lab_scripts.heading = "Lab Scripts"
    lab_scripts.linenums = false
    lab_scripts.collapse = true        # each code box starts collapsed
    lab_scripts.label = "Show {name}"  # text on the collapsed box
    lab_scripts.box_type = "abstract"  # admonition type (sandbox, protip, note...)
    lab_scripts.before = "Appendix"    # move above the first H2 starting with this ("" = stay at marker)
    lab_scripts.rules = true           # --- above and below the section
"""

import os
import re
import sys

from markdown import Extension
from markdown.preprocessors import Preprocessor

MARKER_RE = re.compile(r"^ {0,3}<!--\s*lab-scripts:\s*([^|>]+?)\s*(?:\|\s*([^>]*?))?\s*-->\s*$")
TITLE_RE = re.compile(r"^\s*(?:#|//|--|;|REM)\s*title:\s*(.+?)\s*$", re.I)
SHEBANG_LANG = (("python", "python"), ("bash", "bash"), ("zsh", "bash"), ("sh", "bash"),
                ("perl", "perl"), ("ruby", "ruby"), ("pwsh", "powershell"), ("node", "javascript"))
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
H2_RE = re.compile(r"^ {0,3}##\s+(.*?)\s*#*\s*$")
HRULE_RE = re.compile(r"^ {0,3}([-*_])( *\1){2,} *$")
EXT_LANG = {
    ".sh": "bash", ".bash": "bash", ".zsh": "bash", ".py": "python", ".pl": "perl",
    ".rb": "ruby", ".ps1": "powershell", ".js": "javascript",
}


def _lang(path, first_line):
    ext = os.path.splitext(path)[1].lower()
    if ext in EXT_LANG:
        return EXT_LANG[ext]
    if ext == "" and first_line.startswith("#!"):
        for word, lang in SHEBANG_LANG:
            if word in first_line:
                return lang
    return None


def _log(msg):
    print(f"lab_scripts: {msg}", file=sys.stderr)


class LabScriptsPreprocessor(Preprocessor):
    def __init__(self, md, config):
        super().__init__(md)
        self.labs_path = config["labs_path"]
        self.heading = config["heading"]
        self.linenums = config["linenums"]
        self.collapse = config["collapse"]
        self.box_type = config["box_type"]
        self.label = config["label"]
        self.before = config["before"]
        self.rules = config["rules"]

    def _scripts(self, folder, only):
        if only:
            names = only.split()
        else:
            try:
                names = sorted(os.listdir(folder), key=str.lower)
            except OSError:
                return None
        found = []
        for name in names:
            path = os.path.join(folder, name)
            if not os.path.isfile(path):
                if only:
                    _log(f"{path} not found, skipped")
                continue
            try:
                with open(path, encoding="utf-8") as fh:
                    text = fh.read()
            except (OSError, UnicodeDecodeError):
                continue
            lang = _lang(name, text.split("\n", 1)[0])
            if lang is None and not only:
                continue  # not a script (README, .tf, .yml, images...)
            found.append((name, lang or "text", text))
        return found

    def _block(self, name, lang, text):
        title = name
        for line in text.splitlines()[:15]:
            m = TITLE_RE.match(line)
            if m:
                title = m.group(1)
                break
        runs = [len(r) for r in re.findall(r"`{3,}", text)]
        fence = "`" * max([3] + [r + 1 for r in runs])
        opts = f'title="{name}"' + (' linenums="1"' if self.linenums else "")
        code = [f"{fence}{lang} {opts}", *text.rstrip("\n").split("\n"), fence]
        if self.collapse:
            label = self.label.replace("{name}", name).replace('"', "'")
            code = [f'??? {self.box_type} "{label}"', ""] + ["    " + c if c else "" for c in code]
        return ["", f"### {title}", "", *code, ""]

    def _first_appendix(self, lines, stop):
        """Index of the first '## <before>...' H2 above line `stop` (outside code), or None."""
        if not self.before:
            return None
        fence = None
        for i, line in enumerate(lines[:stop]):
            m = FENCE_RE.match(line)
            if fence:
                if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
                    fence = None
                continue
            if m:
                fence = m.group(1)
                continue
            h = H2_RE.match(line)
            if h and h.group(1).lower().startswith(self.before.lower()):
                return i
        return None

    def _insert(self, out, pos, rest, block):
        """Put block at out[pos], adding --- above/below unless one is already there."""
        if self.rules:
            above = [l for l in out[:pos] if l.strip()]
            below = [l for l in (out[pos:] + rest) if l.strip()]
            if not (above and HRULE_RE.match(above[-1])):
                block = ["", "---"] + block
            if not (below and HRULE_RE.match(below[0])):
                block = block + ["", "---", ""]
        out[pos:pos] = block

    def run(self, lines):
        out = []
        for idx, line in enumerate(lines):
            m = MARKER_RE.match(line)
            if not m:
                out.append(line)
                continue
            rel, only = m.group(1).strip().strip("/"), (m.group(2) or "").strip()
            folder = os.path.join(self.labs_path, rel)
            scripts = self._scripts(folder, only)
            if scripts is None:
                _log(f"lab folder {folder} not found; marker left as is")
                out.append(line)
                continue
            if not scripts:
                _log(f"no scripts found in {folder}")
                continue
            block = ["", f"## {self.heading}", ""]
            for name, lang, text in scripts:
                block += self._block(name, lang, text)
            pos = self._first_appendix(out, len(out))
            if pos is None:
                self._insert(out, len(out), lines[idx + 1:], block)
            else:
                # Above the appendix and any --- / blank lines just before it
                while pos > 0 and (not out[pos - 1].strip() or HRULE_RE.match(out[pos - 1])):
                    pos -= 1
                self._insert(out, pos, [], block)
        return out


class LabScriptsExtension(Extension):
    def __init__(self, **kwargs):
        self.config = {
            "labs_path": ["../daves-cli-labs", "Path to the labs repo"],
            "heading": ["Lab Scripts", "H2 heading above the scripts"],
            "linenums": [False, "Show line numbers in the code boxes"],
            "collapse": [True, "Put each code box in a collapsed box (??? details)"],
            "box_type": ["labscript", "Admonition type of the collapsed box"],
            "label": ["Show {name}", "Text on the collapsed box; {name} = file name"],
            "before": ["Appendix", "Move the section above the first H2 starting with this ('' = stay at marker)"],
            "rules": [True, "Put a --- line above and below the section"],
        }
        super().__init__(**kwargs)

    def extendMarkdown(self, md):
        # After snippets (32), so a marker inside an included lab README works too;
        # before fenced code (25) so the code boxes get highlighted.
        md.preprocessors.register(
            LabScriptsPreprocessor(md, self.getConfigs()), "lab_scripts", 29
        )


def makeExtension(**kwargs):
    return LabScriptsExtension(**kwargs)
