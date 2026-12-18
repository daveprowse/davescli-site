---
title: "Basic Linux System Analysis"
description: "For when you don't know a thing about the system!"
date: 2026-08-26
---

# Basic Linux System Analysis

When I sit down to a Linux system that I have not worked at yet I like to run a variety of commands to gather information about that system. 😎

This post shows each of those commands and provides a Bash script that will run all of them (minus `top`) and save a summary markdown file. ❣️

Here's the companion video:

<iframe
  src="https://www.youtube-nocookie.com/embed/1KEkceIvgh8"
  title="20 Linux Analysis Commands (of Perpetual Power)"
  style="aspect-ratio: 16 / 9; width: 100%; border: 0; border-radius: 0.5rem;"
  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
  allowfullscreen
></iframe>

---
<br>
[card](https://oreillymedia.pxf.io/linux-networking-and-security "https://www.oreilly.com/videos/linux-networking-and/9780135378489/")

---

## Hands-On Lab { #lab}

Ready to try the lab yourself? Awesome! Let's get to work!

> **Lab Files & Scripts:** Need the accompanying scripts or config files? Grab them from the [GitHub lab folder](https://github.com/daveprowse/daves-cli-labs/tree/main/linux-commands/20-linux-analysis-commands){target="_blank"}.

--8<-- "snippets/sandbox.md"

## Commands

Here's the list of commands for a Debian system check:

```bash
cat /etc/os-release
```

```bash
hostnamectl
```

```bash
uptime
```

```bash
uname -a
```

```bash
ip -br -c a && ip -c r
```

```bash
ss -tulnw
```

```bash
ping -c 3 1.1.1.1
```

```bash
systemctl status
```

```bash
systemctl --failed
```

```bash
sudo apt-get check
```

```bash
sudo dpkg --audit
```

```bash
lsblk
```

```bash
lscpu
```

```bash
lshw -short
```

(Optional)

```bash
lspci -tv
```

```bash
top
```

```bash
free -h
```

```bash
df -h
```

```bash
du -sh /* 2>/dev/null
```

```bash
journalctl -p 3 -xb
```

**Optional information for users:**

```bash
whoami
```

```bash
w
```

```bash
last -a
```

```bash
sudo -l
```

### CentOS modifications

If you want to do this on a CentOS system (or Fedora, RHEL, etc...) then switch out the following commands:

<table>
<thead>
<tr>
<th style="text-align:left">Category</th>
<th style="text-align:left">Debian Command (Current)</th>
<th style="text-align:left">CentOS Command (New)</th>
<th style="text-align:left">Reason</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:left"><strong>Package Manager Check</strong></td>
<td style="text-align:left"><code>apt-get check</code></td>
<td style="text-align:left"><code>dnf check</code> (or <code>yum check</code>)</td>
<td style="text-align:left">CentOS uses RPM-based <code>dnf</code>/<code>yum</code> instead of APT.</td>
</tr>
<tr>
<td style="text-align:left"><strong>Package Integrity Audit</strong></td>
<td style="text-align:left"><code>dpkg --audit</code></td>
<td style="text-align:left"><code>rpm -Va --nofiles</code></td>
<td style="text-align:left">Scans all installed packages for dependency errors or conflicts.</td>
</tr>
<tr>
<td style="text-align:left"><strong>Service Status</strong></td>
<td style="text-align:left"><code>systemctl status</code></td>
<td style="text-align:left"><code>systemctl status</code></td>
<td style="text-align:left"><strong>No change</strong>. Both systems use <code>systemd</code>.</td>
</tr>
<tr>
<td style="text-align:left"><strong>Listening Ports</strong></td>
<td style="text-align:left"><code>ss -tulnw</code></td>
<td style="text-align:left"><code>ss -tulpn</code></td>
<td style="text-align:left"><strong>Slight variation</strong>. CentOS usually lacks certain defaults, adding <code>-p</code> shows the process name.</td>
</tr>
</tbody>
</table>

### Arch Modifications

If you want to do this on an Arch-based system then switch out the following commands:

<table>
<thead>
<tr>
<th style="text-align:left">Category</th>
<th style="text-align:left">Debian Command</th>
<th style="text-align:left">Arch Linux Command</th>
<th style="text-align:left">Reason</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align:left"><strong>Package Manager Check</strong></td>
<td style="text-align:left"><code>apt-get check</code></td>
<td style="text-align:left"><code>pacman -Qk</code></td>
<td style="text-align:left">Checks the integrity of all locally installed packages.</td>
</tr>
<tr>
<td style="text-align:left"><strong>Package Integrity Audit</strong></td>
<td style="text-align:left"><code>dpkg --audit</code></td>
<td style="text-align:left"><code>pacman -D --check</code></td>
<td style="text-align:left">Scans the local package database for consistency errors or broken dependencies.</td>
</tr>
<tr>
<td style="text-align:left"><strong>Service Status</strong></td>
<td style="text-align:left"><code>systemctl status</code></td>
<td style="text-align:left"><code>systemctl status</code></td>
<td style="text-align:left"><strong>No change</strong>. Arch uses standard <code>systemd</code>.</td>
</tr>
<tr>
<td style="text-align:left"><strong>Listening Ports</strong></td>
<td style="text-align:left"><code>ss -tulnw</code></td>
<td style="text-align:left"><code>ss -tulnw</code></td>
<td style="text-align:left"><strong>No change</strong>. Standard <code>iproute2</code> behavior matches Debian.</td>
</tr>
</tbody>
</table>

---

## Bash script (for Debian)

1. See the file `sys_audit_debian.sh`
2. Set permissions: `chmod +x sys_audit_debian.sh`
3. Run it! `./sys_audit_debian.sh`

!!! warning ""

    💻 Scripts can be found at [this repository](https://github.com/daveprowse/daves-linux-labs/tree/main/linux-commands/20-linux-analysis-commands){target="_blank"} on GitHub.

## Bash script (for CentOS)

1. See the file `sys_audit_centos.sh`
2. Set permissions: `chmod +x sys_audit_centos.sh`
3. Run it! `./sys_audit_centos.sh`

> Note: Minimal CentOS installations do not always include lshw by default. The script handles this gracefully, but if you notice that section is blank on your CentOS system, you can easily install it by running:  
>   
> `sudo dnf install lshw -y`

## Bash script (for Arch)

1. See the file `sys_audit_arch.sh`
2. Set permissions: `chmod +x sys_audit_arch.sh`
3. Run it! `./sys_audit_arch.sh`

> Note: A fresh Arch installation usually does not include lshw or lspci (part of pciutils) by default. If those sections turn up blank in your report, you can easily install them using:  
>   
> `sudo pacman -S lshw pciutils --noconfirm`

<!-- lab-scripts: linux-commands/20-linux-analysis-commands -->

## That's it! Enjoy! 👍

---

[card](https://oreillymedia.pxf.io/linux-networking-and-security "https://www.oreilly.com/videos/linux-networking-and/9780135378489/")

---

**Next up**: [Deep Dive: The ip Command](../Linux-Commands/deep-dive-the-ip-command-in-linux.md)

---

--8<-- "snippets/signup.md"
