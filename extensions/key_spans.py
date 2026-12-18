"""Turn inline code spans that are clearly key presses into keyboard keys.

Write this in a lab (shows as plain code on GitHub):

    Press `Ctrl+Alt+T` to open a terminal, then `Ctrl + K Z` for Zen mode.

On the site it renders like ++ctrl+alt+t++ (pymdownx.keys keycaps).

What converts (everything else stays a normal code span):
  * Combos with a modifier first: `Ctrl+c`, `Ctrl + Shift + P`, `Alt+F2`,
    `Ctrl+Alt+Del`, `` Ctrl + ` ``. Spaces around + are fine.
  * Chords: `Ctrl + K Z`, `Ctrl+K Ctrl+S` (space between key groups).
  * A single named key written with a capital: `Enter`, `Esc`, `Tab`,
    `Super`, `F1`..`F24`, `PgUp`, `Home`, `Space`...
  * A lowercase single key only right after "press" or "hit": press `enter`.

Never touched: fenced/indented code blocks, spans with any other word
(`Ctrl+b then Shift+R`, `Alt + arrow`), `ctrl_c`, `C-b`, commands.

Enable in zensical.toml (needs pymdownx.keys, already on):
    key_spans = {}
"""

import re
import xml.etree.ElementTree as etree

from markdown.extensions import Extension
from markdown.inlinepatterns import InlineProcessor
from markdown.util import AtomicString

try:
    from pymdownx import keymap_db
except ImportError:  # pragma: no cover
    keymap_db = None

# Same shape as Markdown's own code span: 1+ backticks, content, same run.
SPAN_RE = r"(?<!\\)(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)"

MODIFIERS = {
    "ctrl", "control", "alt", "altgr", "alt-graph", "shift", "super",
    "meta", "win", "windows", "fn", "function",
    "lctrl", "rctrl", "lalt", "ralt", "lshift", "rshift", "lsuper", "rsuper",
    "left-ctrl", "right-ctrl", "left-alt", "right-alt",
    "left-shift", "right-shift", "left-super", "right-super",
}

# Extra spellings people actually write -> pymdownx.keys names.
ALIASES = {
    "pageup": "page-up", "pagedown": "page-down", "pagedn": "page-down",
    "pgup": "page-up", "pgdn": "page-down", "pgdown": "page-down",
    "spacebar": "space", "capslock": "caps-lock", "printscreen": "print-screen",
    "prtscr": "print-screen", "numlock": "num-lock", "scrolllock": "scroll-lock",
    "win": "windows", "altgr": "alt-graph",
    "up": "arrow-up", "down": "arrow-down", "left": "arrow-left", "right": "arrow-right",
}

PUNCT = {
    ",": "comma", ".": "period", "/": "slash", ";": "semicolon",
    "[": "bracket-left", "]": "bracket-right", "`": "grave", "=": "equal",
    "\\": "backslash", "'": "single-quote", "-": "minus",
}

# Single keys allowed on their own (must start with a capital, or ALL CAPS).
SOLO = {
    "super", "ctrl", "alt", "altgr", "shift", "esc", "escape", "enter", "return",
    "tab", "backspace", "delete", "del", "insert", "ins", "home", "end",
    "pgup", "pgdn", "pageup", "pagedown", "page-up", "page-down", "space",
    "spacebar", "prtsc", "printscreen", "capslock", "meta",
} | {f"f{n}" for n in range(1, 25)}

LEAD_WORD = re.compile(r"(?:press|hit|tap)\s+$", re.I)


def key_name(token):
    """Return the pymdownx.keys name for one written key, or None."""
    if len(token) == 1 and token in PUNCT:
        name = PUNCT[token]
    else:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", token):
            return None
        name = token.lower()
    name = ALIASES.get(name, name)
    name = keymap_db.aliases.get(name, name)
    return name if name in keymap_db.keymap else None


def parse(text, before):
    """Split a code span into key groups, or return None if it isn't keys."""
    s = text.strip()
    if not s or "\n" in s:
        return None
    # glue "Ctrl + K" -> "Ctrl+K" (and a lone + key stays a token)
    s = re.sub(r"\s*\+\s*", "+", s)
    groups = []
    for chunk in s.split():
        tokens = chunk.split("+")
        if any(t == "" for t in tokens):
            return None  # `Ctrl+`, `+x`, `Ctrl++`
        names = [key_name(t) for t in tokens]
        if None in names:
            return None
        groups.append((tokens, names))

    first_tokens, first_names = groups[0]
    if len(first_tokens) > 1:
        # combo: every key but the last must be a modifier
        if not all(t.lower() in MODIFIERS for t in first_tokens[:-1]):
            return None
        for tokens, _ in groups:
            if len(tokens) > 1 and not all(t.lower() in MODIFIERS for t in tokens[:-1]):
                return None
    else:
        # one key on its own (no chord without a modifier: `ZZ` stays code)
        if len(groups) > 1:
            return None
        tok = first_tokens[0]
        if tok.lower() not in SOLO:
            return None
        if not (tok[0].isupper() or LEAD_WORD.search(before)):
            return None
    return [names for _, names in groups]


class KeySpanProcessor(InlineProcessor):
    def __init__(self, pattern, md):
        super().__init__(pattern, md)

    @property
    def keys(self):
        # pymdownx.keys may load after us, so look it up on first use
        for name in ("keys-custom", "keys"):
            if name in self.md.inlinePatterns:
                return self.md.inlinePatterns[name]
        return None

    def build(self, names):
        """Same HTML as pymdownx.keys (honours its strict/separator/class options)."""
        k = self.keys
        content = [k.process_key(n) for n in names]
        if None in content:
            return None
        el = etree.Element("kbd" if k.strict else "span",
                           {"class": " ".join(k.classes)} if k.classes else {})
        for i, (cls, label) in enumerate(content):
            if i and k.ksep:
                sep = etree.SubElement(el, "span")
                sep.text = AtomicString(k.ksep)
            kbd = etree.SubElement(el, "kbd", {"class": "key-" + cls} if cls else {})
            kbd.text = AtomicString(label)
        return el

    def handleMatch(self, m, data):
        if self.keys is None:
            return None, None, None  # pymdownx.keys not enabled
        groups = parse(m.group(2), data[max(0, m.start(0) - 12):m.start(0)])
        if not groups:
            return None, None, None  # let the normal code span handle it
        els = [self.build(names) for names in groups]
        if None in els:
            return None, None, None
        if len(els) == 1:
            return els[0], m.start(0), m.end(0)
        wrap = etree.Element("span", {"class": "keys-chord"})
        for i, el in enumerate(els):
            if i:
                els[i - 1].tail = " "
            wrap.append(el)
        return wrap, m.start(0), m.end(0)


class KeySpansExtension(Extension):
    def extendMarkdown(self, md):
        if keymap_db is None:
            return
        # just above the backtick/inlinehilite code span (190)
        md.inlinePatterns.register(KeySpanProcessor(SPAN_RE, md), "key_spans", 191)


def makeExtension(**kwargs):
    return KeySpansExtension(**kwargs)
