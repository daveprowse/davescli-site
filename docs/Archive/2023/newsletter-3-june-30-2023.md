---
title: "#3 - June 30, 2023"
date: 2023-06-30
---

# #3 - June 30, 2023

Welcome to the third edition of this newsletter. Still in the puppy stage, and it needs feeding!

!!! info ""

    😎 I've been called a lot of things in my lifetime, but "Linux Junkie" is one that I consider to be an honor. Over the years a lot of people have asked me how I get any work done using Linux exclusively. My answer? Easily... and more efficiently than ever before. More on that in a little bit.

## Latest Releases

Debian 12 was [released](https://www.debian.org/News/2023/20230610) on June 10th. It rocks (as always), but this version—called Bookworm—rocks harder than ever. We're talking AC/DC meets Animals as Leaders... or some such nonsensical musical reference. To celebrate, I decided to install it on several test systems (clients and servers).

!!! info ""

    😁 The party was on.

[This article/video](../../Debian/debian-12-install-to-9-year-old-laptop.md) describes and demonstrates the installation of Debian 12 on a 9-year-old laptop with a 1.7 GHz CPU. Check it out.

Also, Proxmox, Univention, MX Linux, Sparky Linux, and many others have new releases, or beta releases... all based on, you guessed it: Debian 12. As a standalone, Debian 12 is currently listed at #5 on DistroWatch. (Four of the top 10 are also based on Debian). That list is always in flux, but Debian is usually up there toward the top.

!!! abstract ""

    📭 Spread the word! If you know anyone who might be interested in receiving this newsletter, they can sign up at [https://davescli.com](https://davescli.com/).

---

## Linux LiveStreams

To further proclaim the glory of Linux I'll be running the [Linux Networking & Security Fundamentals](https://www.oreilly.com/live-events/linux-networking-security-fundamentals/0636920507611/) webinar in July on the O'Reilly platform. Register today.

> **[Linux Networking & Security Fundamentals](https://learning.oreilly.com/live-events/linux-networking-security-fundamentals/0636920507611/)**  
> Fundamental knowledge of Linux server networking and securing is vital for systems administrators, developers, and many other types of computer technicians. In some cases, these important basics are either underestimated, or are not properly incor…

!!! info ""

    🙂 Celebrate? Proclaim the glory? Yes, laying it on a bit thick. But don't worry, Linux evangelism is unlikely at my webinars—I can say that with 99.9% probability.

!!! note ""

    **Quote of the day**: “The right tool for the job.”—*Said by most every Dad, mechanic, and engineer out there.*

In this case, the right tool is Linux. In my lab, I have several systems. The important ones all run Linux. My main workstation is a 7-year-old, hex-core system with 32 GB of RAM, an NVME drive, and a 970GTX video card. Paired with Debian, it runs like a champ and I can execute whatever is necessary. The backup workstation is a SuperMicro server that runs Ubuntu. Also great. However, it's more of a testing system because I literally never need a *backup*! That's how reliable my main Debian Linux system has been.

!!! success ""

    🧡 Did I mention the inherent security of Linux? That's another facet of the operating system that really destroys the competition.

Speaking of security, some of the most awesome security products run on Linux (servers). For example, HashiCorp Vault which I will be teaching in late July:

> **[Managing Secrets & Protecting Sensitive Data with Vault](https://www.oreilly.com/live-events/managing-secrets-protecting-sensitive-data-with-vault/0636920094080/)**  
> * Effectively prepare for the HashiCorp Vault Associate Exam* Acquire the skills needed to use Vault with AWS, Terraform Cloud, and other cloud platforms* Participate in hands-on labs to gain experience using Vault within the CLI and UI* Review…

---

## Linux Productivity

As alluded to previously, people will often ask me about productivity when using Linux at work. Well, back in the day, there were many more hurdles, and working with Linux would require a *lot* of tweaking.

!!! note ""

    ⏲️ **Today, things are different.**

At this stage of Linux (and technology in general), the main hurdles for me at work are these:

- Office applications
- Audio/Video recording and editing

Unfortunately, if you *need* to run specific applications such as Microsoft Office, Adobe Premiere Pro, and ProTools (or Logic), then you really are still stuck with Windows or macOS. And that's not necessarily bad... it's just sad. There are other examples (depending on the field you work in), but the ones listed have been the main obstacles for me.

!!! note ""

    **Here are my current solutions:**

- For Office applications, Linux touts several packages—at the forefront is LibreOffice. LibreOffice is really good, and free. I use it for word processing documents and spreadsheets exclusively—even when dealing with customers that use Microsoft Office. The presentation software included with LibreOffice is good, but I still rely mostly on Google Slides for that. While not overly enthused about using Google tools, I have to admit that Google Slides is fast, easy to use, "free", and works extremely well in the browser. This helps to avoid any mandatory Windows usage.

!!! warning ""

    🙂 While Microsoft has an online version of Office, it is slow and lacks too many standard features—in my opinion. I prefer Google over that if I have to work in a browser.

- For video recording I use OBS. They have massive amounts of love for Linux, and I honestly couldn't see myself using anything else (software-wise at least), even if I was working on Windows or macOS.

> **[Open Broadcaster Software | OBS](https://obsproject.com/)**  
> OBS (Open Broadcaster Software) is free and open source software for video recording and live streaming. Stream to Twitch, YouTube and many other providers or record your own videos with high quality H264 / AAC encoding.

- For video editing I use [Kdenlive](https://kdenlive.org/). I'll admit, it is not Premiere, and it is not DaVinci. And there are issues with some things, such as video acceleration. But it's good, and it's what I use for all of my YouTube videos and video products.
- For audio editing, I use [Audacity](https://www.audacityteam.org/) and [Ardour](https://ardour.org/). These are great programs. Are they ProTools? No, not by a long shot. But they see my audio interfaces and produce quality audio. That said, if you are a professional audio engineer then you most likely need ProTools and a Windows (or Mac) system.

!!! success ""

    ✏️ That's it. For now, the obstacles have been surmounted. So for an individual (like myself), Linux can, and does, work. And I am more productive today than I ever was with Windows.

## Linux - It's Not For Everyone

What it boils down to is this: If you work for an organization that has a policy about using certain types of systems, or if you work in a specific capacity, well, then it is what it is, and you do what you do! And that's fine. I'm not really an OS snob, I just play one on TV.

In the year 2023, a lot of applications still require Windows or macOS, but that number is dwindling every day, and real alternatives are growing at an equal (but inverse) rate. Also, you can do so much more in the browser today, making the OS somewhat irrelevant. Plus, so many more companies are spreading the love for Linux. For example, 10 years ago, Linux was an afterthought for Microsoft. Now, it's embraced strongly. In fact, look [here](https://code.visualstudio.com/download) and you will see it listed *second!* Just one example of many—for Microsoft, and for many companies around the globe.

Moreover, some of the sysadmins, devops, and engineers that I work with in the field are switching over to Linux (or using it as a giant daily driver virtual machine). Something to think about. It's not just the one percenters anymore.

## More Articles

> **[Changing the Resolution and Font Type in Debian Server](../../Debian/changing-the-resolution-and-font-type-in-debian-server.md)**  
> Problem: Debian as a server: initial resolution and font type are hard to read. Solution: Modify the resolution and the font type/size.

> **[TCP/IP & Linux](../../Networking/tcpip-linux.md)**  
> Learn TCP/IP in Linux! TCP/IP is the most commonly used communications protocol suite - learn how it works in Linux.

## Thanks for Reading!

[https://davescli.com](https://davescli.com/)

[Discord](https://discord.com/invite/mggw8VGzUp)

!!! note ""

    🇺🇸 For those who celebrate it, have a great 4th of July weekend!  
    Until next time!  

    Dave Prowse

---
