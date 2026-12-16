---
title: "tmux — Pure Terminal Power (Video)"
date: 2026-10-07
---

# tmux — Pure Terminal Power (Video)

If you spend any time in Linux terminals, `tmux` will change how you work. This video covers everything from basic pane splits to plugin management, session persistence, and VS Code integration — with a special appearance by Ned the Alligator.

📺 [Watch on YouTube](https://youtu.be/7KEaC9c18fY)

📄 [Lab Document on GitHub](https://github.com/daveprowse/daves-cli-labs/tree/main/tmux/How-I-use-tmux-in-Linux)

---

<div class="video-lab-wrapper">
  <div class="video-lab-toolbar">
    <button type="button" class="video-popout-btn">Pop out video</button>
  </div>
  <div class="video-frame-slot">
<iframe
  src="https://www.youtube-nocookie.com/embed/7KEaC9c18fY"
  title="YouTube video player"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>
</div>
</div>

---

## What's Covered

- Installing tmux and navigating panes and windows
- Sessions — detach, reconnect, and survive dropped connections
- The `~/.tmux.conf` config file and mouse support
- Plugins: TPM, tmux-resurrect, tmux-sensible, and Dracula theme
- A reusable workspace template script
- VS Code / VSCodium terminal integration

---

## tmux Keyboard Shortcuts

All shortcuts use the default prefix `Ctrl+b` (release before the next key).

| Shortcut | Action |
| --- | --- |
| `Ctrl+b` then `%` | Split pane left-right |
| `Ctrl+b` then `"` | Split pane up-down |
| `Ctrl+b` then arrow key | Navigate panes |
| `Ctrl+b` then `z` | Toggle pane fullscreen |
| `Ctrl+b` then `c` | New window |
| `Ctrl+b` then `w` | List/switch windows |
| `Ctrl+b` then `0, 1, 2` | Switch to window by number |
| `Ctrl+b` then `,` | Rename window |
| `Ctrl+b` then `Ctrl+z` | Simulate dropped connection |
| `Ctrl+b` then `d` | Detach session |
| `Ctrl+b` then `q` | Show pane numbers |
| `Ctrl+b` then `Shift+I` | Install plugins (TPM) |
| `Ctrl+b` then `Shift+R` | Reload config (tmux-sensible) |
| `Ctrl+b` then `Ctrl+s` | Save sessions (tmux-resurrect) |
| `Ctrl+b` then `Ctrl+r` | Restore sessions (tmux-resurrect) |
| `Ctrl+b` then `[` | Enter copy mode |
| `Ctrl+b` then `]` | Paste inside tmux |

---

## Links

- [tmux on GitHub](https://github.com/tmux/tmux)
- [tmux-resurrect](https://github.com/tmux-plugins/tmux-resurrect)
- [Dracula theme for tmux](https://draculatheme.com/tmux)
- [VSCodium](https://vscodium.com/)

---

## 🎓 Linux Networking & Security Video Course

Free 10-day trial available:  
[Linux Networking and Security — O'Reilly](https://learning.oreilly.com/course/linux-networking-and/9780135378489/)

## ENJOY!!
