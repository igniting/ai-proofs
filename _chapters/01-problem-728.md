---
title: "Problem 728"
kicker: "Chapter 1"
when: "January 2026"
field: "Mathematics"
ai: "GPT-5.2 Pro; Harmonic's Aristotle (Lean)"
part: "Part One · Winter"
part_blurb: "Amateurs, a legend and a test nobody could cheat on. The door opens."
dek: "Two young amateurs, a chatbot anyone could pay for, and the first Erdős problem to fall more or less on its own."
status: formal
status_note: "Proof checked in Lean; no earlier solution found."
how_we_know: |
  The proof was translated into Lean, a language in which a computer checks every logical step, using Harmonic's Aristotle system. A write-up is on arXiv (2601.07421). People on erdosproblems.com searched the literature and found no earlier solution, which is exactly the check that failed on Christmas morning.
people:
  - name: "Kevin Barreto"
    role: "Cambridge undergraduate"
  - name: "Liam Price"
    role: "Amateur; left college before finishing"
  - name: "Nat Sothanaphan"
    role: "Software engineer and prolific forum participant"
  - name: "Terence Tao"
    role: "Mathematician at UCLA"
sources:
  - title: "Why the Legendary Erdős Problems Are Falling to AI — Quanta Magazine"
    url: "https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/"
  - title: "Resolution of Erdős Problem #728: a writeup of Aristotle's Lean proof — arXiv 2601.07421"
    url: "https://arxiv.org/abs/2601.07421"
  - title: "AI-led solutions of Erdős problems spark debate over the future of mathematics — Physics World"
    url: "https://physicsworld.com/a/ai-led-solutions-of-erdos-problems-spark-debate-over-the-future-of-mathematics/"
---

Kevin Barreto and Liam Price met on an AI Discord server in the summer of 2025. Both were in their early twenties. Barreto was studying at Cambridge. Price had left college before finishing, having picked up some mathematics along the way.

In December they started feeding batches of Erdős problems to the newest models, mostly to see what would happen.

They learned some odd things quickly. One was that telling GPT-5.2 a problem was unsolved made the model less useful, as if it had been told not to bother. So they learned, in Barreto's words to Quanta Magazine, to "prompt it in a very particular way, gaslighting it into thinking the problem is easier."

Price settled into a routine. Ask one chatbot for a solution. Open a fresh copy and ask that one to check it. Repeat until the answer looked workable. Price was open about the limits of this: Price didn't have the training to verify the mathematics that came back. So Barreto went looking for mathematicians who could.

By January 4, 2026, the pair had a solution from GPT-5.2 Pro to Problem 728. This time, with Christmas fresh in everyone's mind, the literature got searched. No earlier proof turned up.

Then the proof was checked a second way. Barreto ran it through Aristotle, a system from the company Harmonic that writes proofs in Lean. Lean is a programming language for mathematics: a proof written in it is checked by a computer, step by step, and it simply won't go through if any step is wrong. Nat Sothanaphan, a software engineer and one of the site's most active participants, had ChatGPT write the formalised result up as a paper.

Terence Tao, the UCLA mathematician who had been following the site closely, described Problem 728 as the first Erdős problem to be solved more or less autonomously by AI.

## The pattern it set

Look at who did what. Two people without academic jobs asked the question, using a model anyone could subscribe to. One machine found the argument. A different machine checked it. People searched the library, wrote it up (with more AI help), and decided whether it counted.

That split, with the hard checking handed to Lean, would come back again and again over the next eleven months. So would the question it raises: if the person asking can't follow the answer, who exactly has made the discovery?
