---
title: "July, 2026 Updates"
description: "Prometheus cram sheet, Linux news, July troubleshooting, AI contemplation pt 3, HuggingFace incident."
date: 2026-07-27
---

# July, 2026 Updates

**Greetings friends! In this issue:**

- New Prometheus Cram Sheet, YouTube video, and video course
- Latest Linux News
- Monthly Troubleshooting and Configuration
- AI Contemplation - Part III

## New Prometheus Stuff

I just wrote up a free ***Prometheus Cram Sheet*** for you all. Sign up for free to get it:

> **[Free Prometheus (PCA) Cram Sheet](../../prometheus-cram-sheet.md)**  
> From the author of the the HashiCorp Certified Terraform Associate (004) Video Course
(in the top 10 videos on O’Reilly) * Important Details for the Prometheus PCA exam — condensed * Plus 5 sample questions and explanations * Perfect for the night before your exam (or any time!) Enter your email below and

!!! success ""

    💻 And check out my new YouTube video for Prometheus:   
    [**Prometheus (PCA) — 5 Sample Questions (Solved Live in the Lab!)**](https://youtu.be/XSvS2zQdH7g)

## Live Streams

In September we're back with the brand new ***Hands-On Linux Networking & Security***. September 22/23, 10am ET:  
Chock full of Linux labs - Register [HERE](https://www.oreilly.com/live-events/hands-on-linux-networking-and-security/0642572408398/0642572408381/)!

![](../../assets/ghost/images/2026/07/live-stream-logo1-blue-hlns-1.png)

*September 22/23, 10am ET - Register HERE !*

---

## Latest Releases

The ***Prometheus Certified Associate (PCA)*** is now available on O'Reilly! It was a blast to record this. 16 complete labs. Check it out!

> **[Prometheus Certified Associate (PCA) - Pearson Cert Prep (Video)](https://learning.oreilly.com/course/prometheus-certified-associate/9780135556139/)**  
> 12+ Hours of Video Instruction Become certified in Prometheus while learning how to monitor Linux and Kubernetes effectively. Prometheus is an open source monitoring and alerting... - Selection from Prometheus Certified Associate (PCA) - Pearson Cert Prep (Video) [Video]

---

## News of Note - July, 2026

- **Debian 13.6** was released on July 11th. Head over [here](https://www.debian.org/download) for the latest .iso.
- **Ubuntu Snap vulnerabilities** abound. As many of you know, I avoid Snap as much as possible. But if you use snapd, update it!
- **COSMIC 1.3** desktop environment released. Quite beautiful, and another example of the Wayland takeover, and the demise of X11.
- **Extreme performance** distros such as CachyOS, Bazzite, and AnduinOS are still making waves.
- **Security Vulnerabilities:** GhostLock ([link](https://nvd.nist.gov/vuln/detail/CVE-2026-43499)), Januscape ([link](https://nvd.nist.gov/vuln/detail/CVE-2026-53359)), Ubuntu "snap-confine" ([link](https://nvd.nist.gov/vuln/detail/CVE-2026-8933)) Soft-iWARP Leak ([link](https://nvd.nist.gov/vuln/detail/CVE-2026-64102))

---

<!-- Ghost signup card removed: add a Kit form here if wanted -->

## Monthly Troubleshooting & Configuration

![](../../assets/ghost/images/2026/04/monthly-ts-and-configs-1.jpg)

### Did you ever type `rm -rf *`?

I had to troubleshoot it and recover from it. Read about it in the following article:

> **[Lost Linux Data Debacle](lost-linux-data-debacle.md)**  
> Don’t let it happen to you! Create backups!

### New Rack

It was time to redo my networking/server rack. It was such a mess of cables and old hardware that I was starting to lose track of what was what—well, more than usual!  
So here's the new rack:

![](../../assets/ghost/images/2026/07/july-rackmount-3.jpg)

*I am not known for cable management, but I'm trying!*

From top to bottom:

1. Wireless access point
2. PDU
3. 2.5 Gbps switch
4. Two 1 Gbps switches
5. pfsense gateway (Synology NAS and cable modem behind it)
6. 4-port KVM switch
7. SuperMicro server (Fedora)
8. PDU
9. APC UPSes
10. Dell server (Proxmox)

Took a day to build it. It's functional and I can swap things in and out (and change network connections) on the fly as needed. The tower computer on the right is my old Debian Sid workstation that I now use for additional KVM virtualization and testing.

!!! warning ""

    😀 I'll be giving away a lot of older servers and tech devices that I don't use anymore. Keep an eye on my [Discord](https://discord.com/invite/mggw8VGzUp) server for details and I'll be letting you know in upcoming newsletters as well.

## AI Contemplation - Part III

!!! info ""

    💡 **For part I, see the** [**May, 2026 newsletter**](may-2026-updates.md)**.**  
    **For part II, see the** [**June, 2026 newsletter**](june-2026-updates-rev-b.md)**.**

Continuing on with this subject again, let's talk about AI safety/privacy, my AI preamble (which to me is the #1 way to save money—and the Earth!), and the HuggingFace incident.

### AI Safety/Privacy

Safety and privacy are major concerns with AI. Most major AI players changed their privacy and usage policies in 2025, for the worse—and they can change them again at any time. If you didn't know it already, I have a severe distrust for large corporations, especially technology ones. This stems from their historical actions and the lengths to which they attempt to make money and take control. While the big AI companies will spend millions in marketing trying to convince us that their tools are benevolent, they (for the most part) don't spend nearly enough time or money ensuring that their employees' actions will be benevolent. And that's all that matters. Technology is neutral—how we use it dictates how it will work. But people on the other hand are not usually neutral. This includes executives, managers, programmers, marketers, and so on...

As for me, in general, I'm looking for AI to aid humankind, which I think it can (and does in some ways), and not harm it in the long run. I'm also looking to reduce my own AI-usage footprint on the world. Every prompt, every token, uses (or transforms) energy. Water, electricity, computer parts. Conservation is utmost on my mind as a way of ultimately increasing safety. To this end, I use a preamble whenever starting new AI-based projects—and periodically refer the model back to the preamble as a reminder. Here's my latest one as of July 2026:

### AI Preamble:

**Follow these rules:**

```

1. Do no harm to humankind by way of your responses.
2. Do not infuse any personality into your responses unless otherwise notified. 
3. Be brief and concise: Do not give information beyond the specific question that is asked. Withhold the "why" and "how" unless I ask.
4. Search carefully and do not supply deprecated information.
5. Do not steal. 
6. Do not add any extraneous files (such as README.md, TESTING.md, CHANGES.md or QUICKSTART.md and any other files) until everything has been 100% tested and I give the okay to do so.
7. Do not build project files (.tar, .zip) unless they are specifically asked for.
8. Do not assume anything. Do not assume that your solutions will work, they must be tested first.
9. Only use reputable sources.
10. Always implement security defaults and best practices.
11. Do not hallucinate. Use the required amount of resources necessary to avoid hallucination. 
```

I know—shades of Asimov's Three Laws of Robotics. And that was definitely on my mind when I was writing the preamble. If you haven't read Asimov, you should. (Start with *I, Robot*, or *Foundation*. You can thank me later.)

Usually, this preamble helps a lot. The resulting answers to prompts are short, concise, and add ***no personality***. This does a few things for me: 1) saves time, 2) makes me more productive, 3) saves money. My hope is that it helps the environment as well. Every single calculation and word match that a bot does uses energy. I'm trying to limit that as much as possible.   
So far, the tool that best responds to this preamble is Anthropic Claude, with Gemini trailing behind, and OpenAI not really "listening" so much. Keep in mind this is as of July, 2026 and could quickly change in either direction on any of these platforms.

!!! success ""

    The open source, localized tools I use are mostly excellent at this—imagine that!

### The Hugging Face Incident

Let me preface with this quote:

> "I think that AI will probably, most likely, sort of lead to the end of the world. But in the meantime, there will be great companies created with serious machine learning."— Sam Altman, June 2015

Well... that was 2015. What can I say, the guy was prescient.

Fast forward to 2026 and the Hugging Face incident. In short, an OpenAI agent broke out of an isolated testing environment and breached Hugging Face production systems in an attempt to circumvent an evaluation task called ExploitGym. This task was designed to test the agent's ability to find security vulnerabilities. Essentially, it "cheated", it mimicked human laziness. OpenAI's human team took almost a week to notice what was happening. Interestingly, Hugging Face used defensive, open-weight AI to stop it (GLM 5.2).

!!! warning ""

    😒 A cynic might say that the AI war has begun.

Then, as a "response" to the incident, a couple dozen companies start the *Open Secure AI Alliance* including NVIDIA, Microsoft, Adobe, IBM, SpaceX, and a bunch of others (including Hugging Face). Items of note:

- As of this writing, OpenAI and Anthropic are not members.
- The alliance's work is based off of [Akrites](https://akrites.org/) (from the Linux Foundation) and [OpenSSF](https://openssf.org/).
- There already is an [AI Alliance](https://thealliance.ai/), don't confuse them.

At first glance, the whole thing is madness. At second glance, the whole thing is madness. What are we doing?   
In essence, we are now using open-weight AI models with stripped out guardrails to defend against closed-source AI agents which were supposed to have guardrails and were supposed to be running in an isolated sandbox.

On the one hand, it makes sense: an open-weight model can be used by anyone, and can be dismantled in such a way so as to defend against rogue AI agents while (hopefully) being contained itself. My question:

!!! info ""

    🤔 Could a zero-day vulnerability cause an open-weight "defensive" model to backfire?

Turns out that this is the crux of the debate between national governments, Silicon Valley, and non-profit organizations. I guess we just have to keep reminding ourselves:

!!! note ""

    **Nothing** is 100% secure, and **anything** can be targeted.

It will be interesting to watch where this all goes. But I can't shake the feeling that Sam Altman's tongue-in-cheek remark about "sort of lead to the end of the world" might hold more weight than we are prepared to accept.

---

## Nonsensical Image of the Month

![](../../assets/ghost/images/2026/07/google-broken.png)

*I absolutely LOVE breaking the Google bot. But I have a sneaking suspicion that they know more than they are letting on!*

---

!!! abstract ""

    🙏 I'll leave you with this quote:  

    "Thou shalt not make a machine to counterfeit a human mind."  
    — ****Reverend Mother Gaius Helen Mohiam,**** *****Dune***** ****by Frank Herbert (1965)****  

    As always, yours,  
    Dave

---
