#!/usr/bin/env python3
"""Build the Cloudflare Bulk Redirect list that sends old davescli.com (Ghost)
URLs to their new pages on davescli.com.

Run from the repo root after moving or deleting pages:
    python tools/ghost_redirects.py            # writes ghost-redirects.csv
    python tools/ghost_redirects.py --check    # only prints the map

Each old Ghost slug is looked up by file name anywhere under docs/. Pages at
the docs/ root (aplus.md etc.) need no entry: the catch-all keeps the path.
Upload the CSV in Cloudflare > Bulk Redirects (replace the list's items).
"""
import argparse
import sys
from pathlib import Path

NEW = "https://davescli.com"
OLD = "davescli.com"
# Extra hosts that just forward path-for-path (defensive domains).
FORWARD_HOSTS = ["davescli.net", "davescli.org", "daves-cli.com", "davecli.com"]

GHOST_POSTS = """
    12 13 14 15 16-hashicorp-vault-exam-practice-questions
    2025-computer-build-core-i7-ubuntu-24-04-music-recording-station-deep-dive
    5-september-2023 6-oct-2023 april-2025-updates april-2026-updates
    august-2025-updates august-2026-updates basic-linux-system-analysis
    changing-the-resolution-and-font-type-in-debian-server
    classful-versus-classless-ip-networks debian-11-linux-install
    debian-12-install-to-9-year-old-laptop
    debian-12-server-installation-to-an-hp-proliant
    debian-sid-gnome-49-upgrade-failure debian10-server
    deep-dive-the-ip-command-in-linux dhcp-intro
    differences-between-the-a-core-1-220-1101-and-220-1201
    differences-between-the-a-core-2-220-1102-and-220-1202
    disable-ssh-root-login-in-linux-openssh exam-taking-techniques-1
    exam-taking-techniques-2-take-care-of-yourself
    exam-taking-techniques-3-prepare-your-testing-area
    exam-taking-techniques-4-show-up-early
    exam-taking-techniques-5-be-confident
    exam-taking-techniques-6-take-small-zen-breaks
    exam-taking-techniques-7-use-the-process-of-elimination
    february-2026-updates fedora-38-ws-install-to-kvm
    fedora-44-upgrade-kvm-install fqdns
    freeipa-server-install-and-client-user-connection
    hashicorp-changes-from-mpl-to-bsl how-i-use-tilix
    how-to-install-terraform-on-debian-linux identify-ip-hosts
    installing-security-updates-only-in-linux introduction-to-subnetting
    introduction-to-terraform-variables january-2026-updates july-2026-updates
    june-2025-updates june-2026-updates-rev-b kea-dhcp4-installation kvm
    linux-fun-part-1 lost-linux-data-debacle march-2026-updates markdown
    may-2026-updates
    modifying-static-ip-addresses-and-network-connections-with-nmcli
    monthly-ts-configs-april-2026 networkmanager-tools-in-linux
    new-gateway-device-netgate-4200 newsletter newsletter-3-june-30-2023
    newsletter-4-august-xx-2023 newsletter-7 newsletter-april-21-2023
    october-2025-updates pfsense-setup prowse-tech-10 prowse-tech-11
    prowse-tech-8 prowse-tech-9 raid-10-in-linux-with-proxmox-and-zfs
    setting-up-an-rsyslog-server-in-linux ssh succeed
    supermicro-mb-bios-flash-the-bane-of-mankind tcpip-linux
    terraform-aws-with-ssh-and-outputs terraform-binary-install-linux
    terraform-coding-an-aws-configuration
    terraform-how-to-output-a-value-to-the-cli-from-a-child-module
    the-age-of-the-nerd the-beginning tmux-pure-terminal-power-video top
    using-netplan-to-set-up-a-static-ip-configuration
    using-tf_log-in-terraform vault-secrets-engines vim virtualbox
    voice-dictation-in-linux-with-vocalinux vs-code-basics
    vs-code-integrated-terminal what-is-terraform working-with-rsync
""".split()

GHOST_PAGES = """
    about almost-there aplus aplus-cramsheet contact contact2 discord
    downloads draw-on-gnome exam-taking-techniques
    free-linux-troubleshooting-quick-reference linux-installs live-training
    prism-js privacy-policy prometheus-confirmation prometheus-cram-sheet
    recorded_training terraform-cramsheet webinars
    your-linux-troubleshooting-quick-reference
""".split()

# Old slugs whose page is gone: send them somewhere useful instead.
GONE = {
    "almost-there": "free-linux-troubleshooting-quick-reference",
    "contact2": "contact",
    "prometheus-confirmation": "prometheus-cram-sheet",
    "your-linux-troubleshooting-quick-reference": "free-linux-troubleshooting-quick-reference",
    "recommendations": "",          # "" = home page
    "about": "", "contact": "", "contact2": "", "discord": "",
    "downloads": "", "draw-on-gnome": "", "linux-installs": "",
    "live-training": "", "prism-js": "", "privacy-policy": "",
    "recorded_training": "", "webinars": "",
}

# Ghost system paths (and everything under them) -> page on the new site.
SYSTEM = {
    "tag": "", "tags": "", "author": "Pages/about/", "authors": "Pages/about/",
    "page": "", "rss": "", "signin": "", "account": "", "membership": "",
    "archive": "", "ghost": "",
}


def url_for(md: Path, docs: Path) -> str:
    rel = md.relative_to(docs).with_suffix("")
    return "/" + rel.as_posix() + "/"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="print the map only")
    ap.add_argument("-o", "--out", default="ghost-redirects.csv")
    args = ap.parse_args()

    docs = Path("docs")
    if not docs.is_dir():
        sys.exit("Run this from the repo root (no docs/ folder here).")
    files = {}
    for md in docs.rglob("*.md"):
        if "assets" not in md.parts and md.name != "SUMMARY.md":
            files.setdefault(md.stem, md)

    rows, warn = [], []

    def exact(slug, target):
        for src in (f"{OLD}/{slug}/", f"{OLD}/{slug}"):
            rows.append(f"{src},{NEW}{target},301,TRUE,TRUE,FALSE,FALSE")

    for slug in dict.fromkeys(GHOST_POSTS + GHOST_PAGES + list(GONE)):
        name = slug if slug in files else GONE.get(slug)
        if name == "":
            exact(slug, "/")
            continue
        md = files.get(name)
        if md is None:
            warn.append(f"{slug}: no docs/**/{slug}.md, left to the catch-all (404)")
            continue
        target = url_for(md, docs)
        if target == f"/{slug}/":
            continue  # same path on the new site; the catch-all handles it
        exact(slug, target)
        if args.check:
            print(f"/{slug}/ -> {target}")

    for path, target in SYSTEM.items():
        rows.append(f"{OLD}/{path},{NEW}/{target},301,TRUE,TRUE,TRUE,FALSE")
    # Catch-all last: everything else keeps its path on davescli.com.
    for host in [OLD] + FORWARD_HOSTS:
        rows.append(f"{host}/,{NEW}/,301,TRUE,TRUE,TRUE,TRUE")

    for w in warn:
        print("WARNING", w, file=sys.stderr)
    if not args.check:
        Path(args.out).write_text("\n".join(rows) + "\n")
        print(f"Wrote {len(rows)} redirects to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
