---
title: "Hands-On Linux: Start Here"
description: "Labs and setup for the Hands-On Linux Networking & Security webinar"
---

# Hands-On Linux: Start Here

This is the home of my live webinar, [*Hands-On Linux Networking & Security*](https://oreillymedia.pxf.io/hands-on-linux){target="_blank"}. All of the labs are right here on the site. Follow along with me during the class, or work through them on your own afterward.

[Have a question? Ask here!](#questions){ .md-button }

Want your own copy of the labs? Clone the [repository](https://github.com/daveprowse/hands-on-linux){target="_blank}:

```bash
git clone https://github.com/daveprowse/hands-on-linux
```

## Before the Webinar

Have **two Linux systems** ready to go. I recommend either of these:

- Two Debian virtual machines with the GNOME desktop
- Two CentOS virtual machines with the GNOME desktop

VirtualBox with Debian is the easiest way to get started. Here's my video and step-by-step lab: [Installing Debian into VirtualBox](../Debian/installing-debian-into-virtualbox.md).

!!! note
    I highly recommend virtual machines that run locally, not containers or cloud-based systems. My virtual machines are on the 10.0.2.0/24 network, which is what you get with VirtualBox in NAT Network mode. If yours is different, swap in your own IP addresses.

## The Labs

| | Day 1 | Day 2 |
| --- | --- | --- |
| **Lab 1** | [Networking Commands & Configurations](day-1.md#lab-1) | [Linux Hardening](day-2.md#lab-1) |
| **Lab 2** | [Connecting Between Hosts](day-1.md#lab-2) | [SSH Security](day-2.md#lab-2) |
| **Lab 3** | [Monitoring Linux Hosts Remotely](day-1.md#lab-3) | [User & Application Security](day-2.md#lab-3) |
| **Lab 4** | [Docker Networking](day-1.md#lab-4) | [Firewalling Linux](day-2.md#lab-4) |

Want to go further? The [appendices](appendices.md) have extra labs, scripts, and a Bash shortcuts cheat sheet.

## Questions?

Stuck on a lab, or have a question about the webinar? Send me a message.

--8<-- "snippets/contact-form.md"

---

## The #1 Question
The #1 question I get from people is: "How can I test out Linux without switching altogether?"

### Answer
Two main options for you:

1. **Install Linux to a virtual machine (VM)**, within a program like [VirtualBox](<https://www.virtualbox.org/wiki/Downloads>). VirtualBox is free to use and is cross-platform. Once installed, you then need to grab an .ISO image for the Linux distribution you want to use. Some of the easier "distros" to start with include [Linux Minx](<https://www.linuxmint.com/download.php>), [Ubuntu Desktop](<https://ubuntu.com/download/desktop>), and [Fedora Workstation](<https://fedoraproject.org/workstation/download/>).  Create a new VM in VirtualBox and point it to the downloaded ISO and your installation will begin. I show this entire process at the following links:
    - At [O'Reilly](<https://learning.oreilly.com/videos/hashicorp-certified-terraform/9780135909560/9780135909560-HCTA4_01_01_02/>)
    - At [Dave's CLI](https://davescli.com/Debian/installing-debian-into-virtualbox/)
The beauty of this is that you can practice with Linux in an isolated way that won't affect your hardware or software.

2. **Boot your current system from a Live Linux USB flash drive**. To do this, you will need the following:
    - USB flash drive (at least 8 GB)
    - A Linux ISO image (Linux Mint, etc...)
    - Flashing software ([Rufus](<https://rufus.ie/en/>), [BalenaEtcher](<https://etcher.balena.io/>), etc...)
You will need to insert the USB flash drive, run Rufus, select the ISO you downloaded, and select the flash drive as the target. That will make it bootable. Then, make sure your BIOS boot order is set to USB flash drive, and boot to your Linux OS LIVE! You can test it as much as you want, but you can't use your current OS while you do so. Normally, this will not cause any issues with your current hardware or software configuration because it is running from a different drive altogether. 

> BTW, this is a great way to troubleshoot failed Linux systems as well!

If you are used to the desktop in Windows 10 (and older), then Linux Mint with the Cinnamon desktop is a good transition. If you are used to the Windows 11 desktop, then any Linux with the GNOME desktop transitions well (Ubuntu Desktop, Debian, Manjaro, Fedora Workstation, etc...). GNOME is my preference, but I use Cinnamon and KDE on other systems as well. You will find that you are limited only by your imagination when it comes to Linux desktops!

### That's it! Enjoy Linux! And spread the word!

----------------------------------------------------