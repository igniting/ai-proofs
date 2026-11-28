---
title: "A Bug From 1998"
kicker: "Interlude"
when: "April 7, 2026"
field: "Computer security"
ai: "Claude Mythos Preview"
part: "Part One · The Foothills"
dek: "A model went looking for security holes and found ones that had survived decades of expert review. The people on the other end were not all impressed."
how_we_know: |
  The OpenBSD bug was fixed in a public OpenBSD patch (7.8 errata 025), and the FreeBSD flaw has a public CVE (CVE-2026-4747). The total number of vulnerabilities, the costs and the triage figures are Anthropic's own account. Heise questioned how dramatic the OpenBSD bug really was. Forum reactions are quoted from public FreeBSD forum posts, identified by username. Most findings had not been disclosed when the report went out, by design. Carlini's March remarks are from the podcast's published transcript, which it describes as rough and unedited.
sources:
  - title: "AI Finds Vulns You Can't With Nicholas Carlini — Security Cryptography Whatever (Mar 25, 2026)"
    url: "https://securitycryptographywhatever.com/2026/03/25/ai-bug-finding/"
  - title: "Claude Mythos Preview — Anthropic Frontier Red Team (Apr 7, 2026)"
    url: "https://www.anthropic.com/research/mythos-preview"
  - title: "Project Glasswing — Anthropic"
    url: "https://www.anthropic.com/glasswing"
  - title: "OpenBSD 7.9: Mythos bug fixed, more partitions and security — Heise (May 20, 2026)"
    url: "https://www.heise.de/en/news/OpenBSD-7-9-Mythos-bug-fixed-more-partitions-and-security-11300769.html"
  - title: "AI finds thousands of zero-day exploits, including in FreeBSD — FreeBSD Forums thread (April 2026)"
    url: "https://forums.freebsd.org/threads/ai-finds-thousands-of-zero-day-exploits-including-in-freebsd.102288/page-2"
  - title: "Anthropic's Mythos breaks the cybersecurity myth — Toby Shapshak, TimesLIVE (May 8, 2026)"
    url: "https://www.timeslive.co.za/news/sci-tech/2026-05-08-toby-shapshak-anthropics-mythos-breaks-the-cybersecurity-myth/"
  - title: "Glasswing and the AI vulnerability patching deficit — Cloud Security Alliance research note (PDF, June 2026)"
    url: "https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/06/CSA_research_note_glasswing_ai_vuln_patching_deficit_20260608-csa-styled.pdf"
permalink: /chapters/a-bug-from-1998/
redirect_from:
  - /chapters/06-a-bug-from-1998/
---

OpenBSD is an operating system built by a small community of volunteers who care, almost to the point of obsession, about security. For decades its developers have combed through their own code line by line, hunting for mistakes before attackers can find them. They have a famous boast to show for it: in roughly thirty years, only two remote holes in the default install.

In 1998, OpenBSD added support for a feature of internet connections called selective acknowledgement, or SACK. Data crossing the internet travels in pieces, and some pieces go missing. SACK lets two computers tell each other exactly which pieces arrived, so only the missing ones are sent again. It is unglamorous plumbing. The code was reviewed, shipped and relied upon for twenty-seven years.

## The report

On April 7, 2026, Anthropic published a long report about an unreleased model called Claude Mythos Preview, and about what it had found when it was set loose on the world's software.

One of the findings was in that SACK code. A number could overflow, growing past the largest value it could hold and wrapping around, and a carefully crafted message could use that to steer the system down a path where, in Anthropic's words, "the kernel writes to a null pointer, crashing the machine." An attacker over the network could knock a vulnerable machine over, again and again. Anthropic called it the most critical vulnerability the model found in OpenBSD.

The run that found it cost under $50. Across a thousand runs of Anthropic's setup, the whole OpenBSD effort cost under $20,000 and turned up several dozen more findings.

The same report described a 17-year-old flaw in FreeBSD, another long-lived open-source system, in the code that lets computers share files over a network. That one let an attacker take over a machine remotely. It is now tracked as CVE-2026-4747, and Anthropic said the model had found it and built a working attack without human help. Altogether, the company said, it had found thousands of high- and critical-severity vulnerabilities across major operating systems and web browsers.

Nicholas Carlini, one of the researchers on the project, summed up the strangeness of those weeks in one sentence: "I've found more bugs in the past couple of weeks than I found in the rest of my life combined."

A few weeks earlier, on a security podcast recorded in March, Carlini had described the same work with an earlier model in plainer terms. "I'm still more intelligent than the model," Carlini said, "but what I can't do is analyze literally every program." The model didn't need a researcher's intuition: "It could just look everywhere." In one test, the team had sent Mozilla 122 inputs that crashed Firefox, and every one turned out to be a real bug. Carlini was wary of the opposite failure too. "I'm still very paranoid the model is just going to lie to me," Carlini said. "I don't want to be the person generating AI slop. This will be very bad."

## Quietly, first

None of this came out as a list of holes for anyone to use.

By Anthropic's account, the search ran inside sealed-off containers, each AI agent assigned to a single file. Memory bugs were confirmed with a tool called AddressSanitizer, which catches them in the act. The most severe findings went to professional human security triagers before anything was sent to the people who maintain the software. Where contractors went through 198 reports by hand, they agreed exactly with the model's severity rating 89 percent of the time. For findings that couldn't yet be fixed, Anthropic published only cryptographic fingerprints of its reports, a way of proving later what it had known and when, without revealing anything now.

It also launched Project Glasswing, giving the model first to a small group of industry partners and open-source developers, so that critical software could be repaired before anyone else stumbled onto the same holes.

The OpenBSD fix was three lines of code. It had already gone out as an official patch, number 025, on March 25, nearly two weeks before the announcement.

## The forums

Then the report was public, and people who actually maintain this software read it.

Heise, the German technology publication, gave the OpenBSD bug a hard look under a section headline that asked "much ado about nothing?" "This DoS has likely never occurred in practice," it wrote: the attack crashes machines rather than taking them over, and needs very particular conditions. It was still "an impressive bug," and Anthropic "should probably be thanked." But the drama of the coverage was, in Heise's view, a bit much.

On the FreeBSD forums, people argued it out in public. The user who started the thread, blackbird9, tried to stay fair: "Presumably they did actually find some important, real exploits, or they would be laughed out of the room." But also: "Either they do have something real... or this is all hype." Another user, Zare, was blunter: "Anthropic is spamming FUD all over the place." The papers, Zare said, "literally write like they're in awe of the output." When someone argued that the file-sharing bug only mattered on local networks, a FreeBSD developer posting as cracauer@ pushed back: "LAN is a relative term." Someone made a *Monty Python* joke. Someone said they had never trusted that protocol anyway.

And one user, bgavin, told a smaller story. After reporting a bug in the video software FFmpeg, "the developer responded promptly with his code update for a clean fix, and a thank-you for finding it."

## The queue

When the report was published, Anthropic said more than 99 percent of the vulnerabilities it had found were not yet patched. In June, a Cloud Security Alliance research note counted 1,596 vulnerabilities disclosed to maintainers. Ninety-seven had been fixed.

"It's like just legitimately harder to patch than it is to find these," Carlini had said in March.

Many of those maintainers are volunteers, the same kind of people who had spent decades reading OpenBSD's code line by line. A model could find a bug in minutes for less than fifty dollars. Fixing one still took a person who understood the code, had the time, and could be sure the fix wouldn't break something else.

On May 20, OpenBSD 7.9 was released with the SACK fix included. Heise noted that the project's famous claim still stood: only two remote holes in the default install.
