---
title: "A Bug From 1998"
kicker: "Chapter 6"
when: "April 7, 2026"
field: "Computer security"
ai: "Claude Mythos Preview"
part: "Part Two · Spring and Summer"
part_blurb: "The machines leave the maths department, and the professionals start paying attention."
dek: "A model went looking for security holes and found ones that had survived decades of expert review."
status: checked
status_note: "The named bugs are patched and public; the overall totals are Anthropic's own count."
how_we_know: |
  The OpenBSD bug was fixed in a public OpenBSD patch, and the FreeBSD flaw has a public CVE (CVE-2026-4747). The total number of vulnerabilities, the costs and the triage figures are Anthropic's own account. Most findings had not been disclosed when the announcement went out, by design: Anthropic said it published cryptographic hashes of unpatched findings, to be revealed once they are fixed.
people:
  - name: "Anthropic's Frontier Red Team"
    role: "Ran the search and wrote the report"
  - name: "Open-source maintainers"
    role: "The people who receive the reports and do the fixing"
sources:
  - title: "Claude Mythos Preview — Anthropic Frontier Red Team (Apr 7, 2026)"
    url: "https://www.anthropic.com/research/mythos-preview"
  - title: "Project Glasswing — Anthropic"
    url: "https://www.anthropic.com/glasswing"
  - title: "Glasswing and the AI vulnerability patching deficit — Cloud Security Alliance research note (PDF, June 2026)"
    url: "https://labs.cloudsecurityalliance.org/wp-content/uploads/2026/06/CSA_research_note_glasswing_ai_vuln_patching_deficit_20260608-csa-styled.pdf"
---

Not every discovery in 2026 was welcome.

In 1998, OpenBSD, an operating system known above all for its focus on security, added support for a feature of internet connections called selective acknowledgement, or SACK. It lets two computers tell each other exactly which pieces of data arrived, so only the missing pieces get sent again. The code was reviewed, shipped and relied on for 27 years.

On April 7, 2026, Anthropic described a bug in it, found by an unreleased model called Claude Mythos Preview. A number in the code could overflow, which let a carefully crafted message steer the system down a path where, in Anthropic's words, "the kernel writes to a null pointer, crashing the machine." An attacker over the network could crash machines running a vulnerable service, again and again. Anthropic called it the most critical vulnerability the model found in OpenBSD. It has since been patched.

The run that found it cost under $50. Across a thousand runs of Anthropic's setup, the total was under $20,000, and those runs turned up several dozen more findings.

The same report described a 17-year-old flaw in FreeBSD's network file-sharing code that let an attacker take over a machine remotely, now tracked as CVE-2026-4747, which Anthropic said the model had found and exploited without human help. Anthropic said it had found thousands of high- and critical-severity vulnerabilities across major operating systems and browsers. It launched Project Glasswing, giving the model first to a limited group of industry partners and open-source developers so they could fix critical software before anyone else found the same holes.

## The people on the other end

By Anthropic's account, the search ran in isolated containers, each agent focused on one file. Memory bugs were confirmed with a tool called AddressSanitizer, which catches them precisely when they happen. The most severe findings went to professional human triagers before being sent to the software's maintainers. Where contractors reviewed 198 reports by hand, they agreed exactly with the model's severity rating 89% of the time.

Then the reports land with the maintainers, many of them volunteers. When the report was published, Anthropic said over 99% of the vulnerabilities it had found were not yet patched. In June, a Cloud Security Alliance research note counted 1,596 vulnerabilities disclosed to maintainers and only 97 fixed.

## Why this is in a book about discovery

A bug is a discovery in the plainest sense: something true about the world that nobody knew. Here, though, the discovery is also the danger. A new theorem hurts no one. A list of thousands of unfixed holes in software everyone depends on starts a race, and the finders now move much faster than the fixers.

It's the same shape as the mathematics, with higher stakes. Finding got cheap. The human work of checking and repairing did not.
