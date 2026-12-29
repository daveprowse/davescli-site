---
title: "#4 - August 2023"
date: 2023-08-21
---

# #4 - August 2023

Welcome to my monthly words. I hope you enjoy them.

💬 **In this month's issue:**

- Linux articles—Linux Fun and the **ip** command.
- Upcoming live streams
- Working with Terraform modules and outputs
- The age of the nerd (My attempt at copying the writing style of ChatGPT)

I don't really strive for it, but I guess part of me embraces the nerd. Here's a post that exemplifies that.

> **[Linux Fun - Part 1](linux-fun-part-1.md)**  
> Fun Linux utilities - neofetch, cmatrix, drawonyourscreen2. Without fun, life is... un-fun.

!!! info ""

    😁 But I'm not all geek. I also like Star Trek, quantum mechanics, Monty Python, Rubik's Cube, and... wait a minute...

Anywho, I'll be running the popular live streams: *[Terraform Exam Cram](https://www.oreilly.com/live-events/hashicorp-terraform-associate-exam-cram/0636920082746/)* on August 30/31 and *[Linux Networking & Security Fundamentals](https://www.oreilly.com/live-events/linux-networking-security-fundamentals/0636920507611)* on September 27/28.

Come join us. ⨝ I'll try not to be too geeky. (But it's tough to do when you're running a multiplexed terminal within a virtual machine on a system that gets its electricity from a solar panel.)

> **[HashiCorp Terraform Associate Exam Cram](https://www.oreilly.com/live-events/hashicorp-terraform-associate-exam-cram/0636920082746/)**  
> * Learn what is needed to effectively prepare for the HashiCorp Terraform Associate Exam* Acquire the skills needed to use Terraform with AWS, the Terraform Cloud, and other providers* Participate in labs so you can start gaining expertise using…

> **[Linux Networking & Security Fundamentals](https://www.oreilly.com/live-events/linux-networking-security-fundamentals/0636920507611/)**  
> Fundamental knowledge of Linux server networking and securing is vital for systems administrators, developers, and many other types of computer technicians. In some cases, these important basics are either underestimated, or are not properly incor…

I really love doing these live streams. There's a strong feeling of camaraderie between the attendees and myself. We all learn a lot and have a lot of fun!

!!! note ""

    📭 Spread the word! If you know anyone who might be interested in receiving this newsletter, they can sign up at [https://davescli.com](https://davescli.com/).

---

Check out this **ip** command deep dive. It really digs into the command and some of the ways that I use it for work.

> **[Deep Dive: The ip Command in Linux](../../Linux-Commands/deep-dive-the-ip-command-in-linux.md)**  
> The ip command in Linux can be used to analyze, configure, and troubleshoot your system. It’s a powerhouse! ⚡

---

I'm really excited about a new video course that I just finished recording:

*Hashicorp Certified Terraform Associate (003)*

It should be finalized in September. Terraform is an important item in my toolkit, and I'm constantly being asked questions about it. Some of those questions concern modules. One question I was just asked recently was about root and child modules and how outputs work between them. Specifically, how to output a value from a child module to the terminal when working in the root directory. Believe it or not, it's a common question (we are tech-dweebs after all).

The short answer is that you need an output in the child module and a separate output in the root module. Then you can output the value to the CLI. The in-depth answer is explained and demonstrated in the post below:

> **[Terraform - How to output a value to the CLI from a child module](terraform-how-to-output-a-value-to-the-cli-from-a-child-module.md)**  
> Root module output > Child output > CLI

Speaking of HashiCorp tools, I've also uploaded 16 practice questions for the Vault exam:

> **[16 HashiCorp Vault Exam Practice Questions](16-hashicorp-vault-exam-practice-questions.md)**  
> Practice for the HashiCorp Vault Certification

---

## Age of the Nerd (satire)

Thinking outside the box became a phenomenon in the 20th century. Many started to believe that consistency was the sign of a little mind. But some took it too far.

> **[The age of the nerd...](the-age-of-the-nerd.md)**  
> Nerdy rant: Let me show you how I “Geek it up!”

---

!!! success ""

    And now for something completely different. Check out this post on Vim that I wrote a while ago. If you want geeky, the Vim editor is probably the pinnacle. ⛰️

> **[Introduction to Vim](../../Vim/vim.md)**  
> Vim is a commonly used text editor. I use it everyday to work with programs, scripts, and especially, configuration files. The following video gives a very basic introduction to Vim. Read on for more information about Vim. Why Vim and not another editor like nano? Well, nano is a great

---

To be honest, I like to think *inside* the box. For example, virtualization systems are a big part of my work: VirtualBox, KVM, the other guys... If you are working on Linux or macOS, and you're not using KVM then you might like this article:

> **[KVM - Installation and Fundamentals](../../KVM/kvm.md)**  
> Do you run Linux? Are you ready to move beyond ordinary virtualization methods? KVM is one of my favorite Linux tools. It’s almost dreamy how it houses virtual machines. It’s quick and efficient, and in my humble opinion, should be included in the skill set of every systems administrator and

---

Shameless plugs aside, I hope this month's words have been illuminating, or at least mildly amusing!

##### *Dave Prowse* [https://davescli.com](https://davescli.com/)   [Discord](https://discord.com/invite/mggw8VGzUp)

---

!!! abstract ""

    🙏🏻 I'd like to take a moment to acknowledge the passing of Bram Moolenaar. My condolences to his family and friends.   
    Among other things, he was the creator of Vim. I have used Vim every day for many years. Without it, my toolkit would feel quite light—unlike my heart at this time.   
    His [website](https://moolenaar.net/albums.html) (with amazing photos)  
    His [charity](https://iccf-holland.org/donate.html)   

    RIP Bram.

---
