#!/usr/bin/env python3
"""
ghost2zensical.py - Convert a Ghost JSON export into Zensical Markdown pages.

Rules
  * A post's section comes from its first tag that starts with "nav-"
    (nav-kvm -> KVM, nav-commands -> Linux Commands, ...). All other tags
    are ignored.
  * Published posts with no nav- tag go to Archive/<year>/.
  * Published pages with no nav- tag go to Pages/ (not added to the nav).
  * Drafts, and Ghost system pages with no content, are skipped.
  * Feature (header) images are always dropped. In-body images are dropped
    too, except in posts tagged "photos": those are downloaded into
    docs/assets/ghost/ and relinked.
  * File cards (PDF downloads etc.) are always downloaded into
    docs/assets/ghost/ and relinked.
  * YouTube embeds become the pop-out video block used by pip-video.js.
  * Links between posts are rewritten to the new relative .md paths.
  * Old Ghost URLs (/<slug>/) get redirect stubs in redirects/<slug>/index.html.
    Copy redirects/ into site/ after each build (deploy.sh does this).

Usage (from the repo root, inside your venv):
  pip install beautifulsoup4 markdownify
  python3 tools/ghost2zensical.py path/to/export.json
  python3 tools/ghost2zensical.py path/to/export.json --no-download   # keep remote URLs
  python3 tools/ghost2zensical.py path/to/export.json --force         # overwrite existing .md

Outputs
  docs/<Section>/<slug>.md, docs/Archive/<year>/<slug>.md, docs/Pages/<slug>.md
  docs/assets/ghost/...           downloaded images and files
  redirects/<slug>/index.html     old-URL redirect stubs
  nav-generated.toml              the nav = [...] block to paste into zensical.toml
"""

import argparse
import html as htmllib
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

from bs4 import BeautifulSoup, Comment, NavigableString
from markdownify import MarkdownConverter

GHOST_URL = "https://davescli.com"

# nav- tag suffix -> (display name in nav, folder name on disk)
# Anything not listed here gets a Title-cased name automatically.
SECTION_NAMES = {
    "commands": ("Linux Commands", "Linux-Commands"),
    "debian": ("Debian", "Debian"),
    "fedora": ("Fedora", "Fedora"),
    "freeipa": ("FreeIPA", "FreeIPA"),
    "kea": ("Kea DHCP", "Kea"),
    "kvm": ("KVM", "KVM"),
    "markdown": ("Markdown", "Markdown"),
    "networking": ("Networking", "Networking"),
    "opentofu": ("OpenTofu", "OpenTofu"),
    "openssh": ("OpenSSH", "OpenSSH"),
    "proxmox": ("Proxmox", "Proxmox"),
    "security": ("Security", "Security"),
    "ssh": ("SSH", "SSH"),
    "tilix": ("Tilix", "Tilix"),
    "tmux": ("tmux", "tmux"),
    "ubuntu": ("Ubuntu", "Ubuntu"),
    "vim": ("Vim", "Vim"),
    "virtualbox": ("VirtualBox", "VirtualBox"),
    "vocalinux": ("Vocalinux", "Vocalinux"),
    "vscode": ("VS Code", "VS-Code"),
}

# Hand-written pages to list in a section's nav alongside converted posts, e.g.
# "KVM": [("KVM Masterclass Part 1", "KVM/masterclass/01-installation.md")]
EXTRA_NAV = {}

CALLOUT_TYPES = {
    "green": "success", "yellow": "warning", "red": "danger",
    "blue": "info", "pink": "tip", "purple": "abstract",
}


def section_for(suffix):
    if suffix in SECTION_NAMES:
        return SECTION_NAMES[suffix]
    name = suffix.replace("-", " ").title()
    return name, name.replace(" ", "-")


# --------------------------------------------------------------------------
# Downloads
# --------------------------------------------------------------------------

class Assets:
    def __init__(self, docs_dir, enabled):
        self.docs_dir = docs_dir
        self.enabled = enabled
        self.failed = []

    def fetch(self, url):
        """Download a davescli.com/content/... URL. Returns path relative to docs/, or None."""
        u = urllib.parse.urlparse(url)
        if not self.enabled or "/content/" not in u.path:
            return None
        rel = Path("assets/ghost") / urllib.parse.unquote(u.path.split("/content/", 1)[1])
        dest = self.docs_dir / rel
        if not dest.exists():
            try:
                dest.parent.mkdir(parents=True, exist_ok=True)
                req = urllib.request.Request(url, headers={"User-Agent": "ghost2zensical"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    dest.write_bytes(r.read())
            except Exception as e:  # keep remote link on failure
                self.failed.append(f"{url} ({e})")
                return None
        return rel.as_posix()


# --------------------------------------------------------------------------
# HTML -> Markdown
# --------------------------------------------------------------------------

class Converter(MarkdownConverter):
    def convert_pre(self, el, text, parent_tags):
        code = el.find("code")
        lang = ""
        if code:
            for c in code.get("class", []) or []:
                if c.startswith("language-"):
                    lang = c[len("language-"):]
        body = (code or el).get_text()
        body = body.rstrip("\n")
        fence = "```"
        while fence in body:
            fence += "`"
        return f"\n\n{fence}{lang}\n{body}\n{fence}\n\n"


def to_md(html):
    md = Converter(heading_style="ATX", bullets="-", escape_underscores=False,
                   escape_asterisks=False, escape_misc=False).convert(html)
    return md


def indent(text, n=4):
    pad = " " * n
    return "\n".join(pad + l if l.strip() else "" for l in text.strip().splitlines())


def youtube_block(src, title):
    m = re.search(r"youtube(?:-nocookie)?\.com/embed/([\w-]+)(\?[^\"']*)?", src)
    vid = m.group(1)
    q = urllib.parse.parse_qs(urllib.parse.urlparse(src).query)
    start = f"?start={q['start'][0]}" if "start" in q else ""
    title = (title or "YouTube video").replace('"', "&quot;")
    return f"""<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/{vid}{start}"
  title="{title}"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>"""


class PostConverter:
    def __init__(self, post, keep_images, assets, link_map, md_path):
        self.post = post
        self.keep_images = keep_images
        self.assets = assets
        self.link_map = link_map      # slug -> docs-relative .md path
        self.md_path = md_path        # docs-relative path of this post
        self.blocks = []
        self.notes = []

    # placeholders survive markdownify untouched and are swapped back later
    def hold(self, text):
        self.blocks.append(text)
        return f"XBLOCKX{len(self.blocks) - 1}XEND"

    def rel(self, target):
        return os.path.relpath(target, os.path.dirname(self.md_path) or ".").replace(os.sep, "/")

    def fix_url(self, url):
        if not url:
            return url
        url = url.replace("__GHOST_URL__", GHOST_URL)
        u = urllib.parse.urlparse(url)
        if u.netloc in ("davescli.com", "www.davescli.com"):
            if "/content/" in u.path:
                if "/content/images/" in u.path and not self.keep_images:
                    return url
                local = self.assets.fetch(url)
                return self.rel(local) if local else url
            slug = u.path.strip("/")
            if slug in self.link_map:
                frag = f"#{u.fragment}" if u.fragment else ""
                return self.rel(self.link_map[slug]) + frag
        return url

    def convert(self):
        html = self.post["html"] or ""
        # Raw HTML cards (Kit forms, custom widgets): keep verbatim
        html = re.sub(
            r"<!--kg-card-begin: html-->(.*?)<!--kg-card-end: html-->",
            lambda m: f"<p>{self.hold(m.group(1).strip())}</p>", html, flags=re.S)
        soup = BeautifulSoup(html, "html.parser")

        for c in soup.find_all(string=lambda s: isinstance(s, Comment)):
            c.extract()

        # Fix links first so links inside callouts/toggles get rewritten too
        for a in soup.find_all("a"):
            if a.get("href"):
                a["href"] = self.fix_url(a["href"])

        # Images (bookmark-card thumbnails/icons are never kept)
        for img in soup.select(".kg-bookmark-card img"):
            img.decompose()
        for fig in soup.select(".kg-image-card, .kg-gallery-card"):
            if not self.keep_images:
                fig.decompose()
                continue
            imgs = fig.find_all("img")
            cap = fig.find("figcaption")
            out = []
            for img in imgs:
                out.append(self.img_md(img))
            if cap:
                out.append(f"*{cap.get_text(' ', strip=True)}*")
            fig.replace_with(self.p("\n\n".join(out)))
        for img in soup.find_all("img"):
            if self.keep_images:
                img.replace_with(self.hold(self.img_md(img)))
            else:
                img.decompose()

        for fig in soup.select(".kg-embed-card"):
            iframe = fig.find("iframe")
            if iframe and "youtube" in iframe.get("src", ""):
                fig.replace_with(self.p(youtube_block(iframe["src"], iframe.get("title"))))
            else:
                fig.replace_with(self.p(str(iframe or fig)))

        for iframe in soup.find_all("iframe"):
            if "youtube" in iframe.get("src", ""):
                iframe.replace_with(self.p(youtube_block(iframe["src"], iframe.get("title"))))
            else:
                iframe.replace_with(self.p(str(iframe)))

        for card in soup.select(".kg-signup-card"):
            card.replace_with(self.p("<!-- Ghost signup card removed: add a Kit form here if wanted -->"))
        for card in soup.select("form"):
            card.replace_with(self.p("<!-- Ghost form removed -->"))

        for card in soup.select(".kg-callout-card"):
            color = next((c.split("-")[-1] for c in card.get("class", []) if c.startswith("kg-callout-card-")), "")
            kind = CALLOUT_TYPES.get(color, "note")
            emoji = card.select_one(".kg-callout-emoji")
            text = card.select_one(".kg-callout-text")
            body = to_md(self.inner(text)) if text else ""
            if emoji and emoji.get_text(strip=True):
                body = f"{emoji.get_text(strip=True)} {body.strip()}"
            card.replace_with(self.p(f'!!! {kind} ""\n\n{indent(body)}'))

        for card in soup.select(".kg-toggle-card"):
            head = card.select_one(".kg-toggle-heading-text")
            content = card.select_one(".kg-toggle-content")
            title = head.get_text(" ", strip=True).replace('"', "'") if head else "Details"
            body = to_md(self.inner(content)) if content else ""
            card.replace_with(self.p(f'??? question "{title}"\n\n{indent(body)}'))

        for card in soup.select(".kg-bookmark-card"):
            a = card.select_one("a.kg-bookmark-container")
            title = card.select_one(".kg-bookmark-title")
            desc = card.select_one(".kg-bookmark-description")
            url = self.fix_url(a.get("href")) if a else ""
            t = title.get_text(" ", strip=True) if title else url
            d = desc.get_text(" ", strip=True) if desc else ""
            md = f"> **[{t}]({url})**"
            if d:
                md += f"  \n> {d}"
            card.replace_with(self.p(md))

        for card in soup.select(".kg-file-card"):
            a = card.select_one("a")
            name = card.select_one(".kg-file-card-filename")
            size = card.select_one(".kg-file-card-filesize")
            url = self.fix_url(a.get("href")) if a else ""
            label = name.get_text(strip=True) if name else "Download"
            s = f" ({size.get_text(strip=True)})" if size else ""
            card.replace_with(self.p(f"📄 **[Download {label}]({url})**{s}"))

        for card in soup.select(".kg-audio-card"):
            au = card.find("audio")
            url = self.fix_url(au.get("src")) if au else ""
            card.replace_with(self.p(f"🔊 [Audio]({url})"))

        for btn in soup.select(".kg-button-card"):
            a = btn.find("a")
            if a:
                btn.replace_with(self.p(f"[{a.get_text(strip=True)}]({self.fix_url(a.get('href'))}){{ .md-button }}"))

        md = to_md(str(soup))
        for i in reversed(range(len(self.blocks))):
            md = md.replace(f"XBLOCKX{i}XEND", self.blocks[i])
        md = md.replace("__GHOST_URL__", GHOST_URL)
        md = re.sub(r"\n{3,}", "\n\n", md).strip() + "\n"
        return md

    def inner(self, el):
        return "".join(str(c) for c in el.contents)

    def img_md(self, img):
        src = self.fix_url(img.get("src", ""))
        alt = (img.get("alt") or "").replace("]", "")
        return f"![{alt}]({src})"

    def p(self, block):
        # block-level placeholder in its own paragraph
        tag = BeautifulSoup(f"<p>{self.hold(block)}</p>", "html.parser").p
        return tag


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def yaml_str(s):
    return json.dumps(s or "", ensure_ascii=False)


def toml_str(s):
    return json.dumps(s, ensure_ascii=False)


def redirect_html(target_rel, title):
    title = htmllib.escape(title)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{title}</title>
<link rel="canonical" href="{target_rel}">
<meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={target_rel}">
</head><body><p>Moved to <a href="{target_rel}">{title}</a>.</p></body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("export", help="Ghost export .json")
    ap.add_argument("--root", default=".", help="repo root (default: current dir)")
    ap.add_argument("--no-download", action="store_true", help="don't download images/files")
    ap.add_argument("--force", action="store_true", help="overwrite existing .md files")
    a = ap.parse_args()

    root = Path(a.root)
    docs = root / "docs"
    redirects = root / "redirects"
    data = json.load(open(a.export, encoding="utf-8"))["db"][0]["data"]

    tags = {t["id"]: t["slug"] for t in data["tags"]}
    post_tags = defaultdict(list)
    for r in sorted(data["posts_tags"], key=lambda r: r.get("sort_order", 0)):
        post_tags[r["post_id"]].append(tags.get(r["tag_id"], ""))

    # Decide where every post goes
    items = []
    skipped = []
    for p in data["posts"]:
        if p["status"] != "published":
            skipped.append(f"{p['slug']} (draft)")
            continue
        if not (p.get("html") or "").strip():
            skipped.append(f"{p['slug']} (empty Ghost system page)")
            continue
        ptags = post_tags[p["id"]]
        nav = [t[4:] for t in ptags if t.startswith("nav-")]
        date = (p.get("published_at") or p["created_at"])[:10]
        if nav:
            name, folder = section_for(nav[0])
            section, path = name, f"{folder}/{p['slug']}.md"
        elif p["type"] == "page":
            section, path = None, f"Pages/{p['slug']}.md"
        else:
            section, path = "Archive", f"Archive/{date[:4]}/{p['slug']}.md"
        items.append(dict(post=p, section=section, path=path, date=date,
                          photos="photos" in ptags))

    link_map = {it["post"]["slug"]: it["path"] for it in items}
    assets = Assets(docs, not a.no_download)

    written = kept = 0
    for it in items:
        p = it["post"]
        dest = docs / it["path"]
        conv = PostConverter(p, it["photos"], assets, link_map, it["path"])
        body = conv.convert()
        front = ["---", f"title: {yaml_str(p['title'])}"]
        if p.get("custom_excerpt"):
            front.append(f"description: {yaml_str(p['custom_excerpt'])}")
        front.append(f"date: {it['date']}")
        front.append("---")
        text = "\n".join(front) + f"\n\n# {p['title']}\n\n" + body
        if dest.exists() and not a.force:
            kept += 1
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8")
            written += 1

        # Redirect stub: /<slug>/  ->  /<new path>/
        target = it["path"][:-3] + "/"
        rd = redirects / p["slug"] / "index.html"
        rd.parent.mkdir(parents=True, exist_ok=True)
        rd.write_text(redirect_html("../" + urllib.parse.quote(target), p["title"]), encoding="utf-8")

    # ---- nav block ----
    sections = defaultdict(list)
    archive = defaultdict(list)
    for it in items:
        if it["section"] == "Archive":
            archive[it["date"][:4]].append(it)
        elif it["section"]:
            sections[it["section"]].append(it)
    for name in EXTRA_NAV:
        sections.setdefault(name, [])

    lines = ["nav = [", '  { "Home" = "index.md" },']
    for name in sorted(sections, key=str.lower):
        lines.append(f"  {{ {toml_str(name)} = [")
        entries = [(t, pth) for t, pth in EXTRA_NAV.get(name, [])]
        entries += sorted(((i["post"]["title"], i["path"]) for i in sections[name]), key=lambda x: x[0].lower())
        for t, pth in entries:
            lines.append(f"    {{ {toml_str(t)} = {toml_str(pth)} }},")
        lines.append("  ]},")
    lines.append('  { "Archive" = [')
    for year in sorted(archive, reverse=True):
        lines.append(f"    {{ {toml_str(year)} = [")
        for i in sorted(archive[year], key=lambda i: i["date"], reverse=True):
            lines.append(f"      {{ {toml_str(i['post']['title'])} = {toml_str(i['path'])} }},")
        lines.append("    ]},")
    lines.append("  ]},")
    lines.append("]")
    (root / "nav-generated.toml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # ---- report ----
    print(f"Converted {len(items)} items: {written} written, {kept} left alone (already existed; use --force).")
    for name in sorted(sections, key=str.lower):
        print(f"  {name}: {len(sections[name])}")
    print(f"  Archive: {sum(len(v) for v in archive.values())} ({', '.join(f'{y}: {len(archive[y])}' for y in sorted(archive))})")
    print(f"  Pages (not in nav): {sum(1 for i in items if i['section'] is None)}")
    print(f"Skipped {len(skipped)}: " + ", ".join(skipped))
    print(f"Redirect stubs: {len(items)} in {redirects}/")
    if assets.failed:
        print(f"{len(assets.failed)} downloads failed (remote links kept):")
        for f in assets.failed:
            print("  " + f)
    print("nav block written to nav-generated.toml")


if __name__ == "__main__":
    sys.exit(main())
