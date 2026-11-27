---
title: "Eighty-Eight Hours"
kicker: "Chapter 10"
when: "September 8, 2026"
field: "Mathematics"
ai: "An internal OpenAI model, run as an agent swarm"
part: "Part Three · Autumn"
part_blurb: "Swarms of agents, the biggest problems in mathematics, and a community that pushes back."
dek: "Ten thousand agents, a Millennium Prize problem, and an argument about what a computer-checked proof actually proves."
status: disputed
status_note: "Company claim; a published critique says the Lean proof doesn't match the paper."
how_we_know: |
  OpenAI's announcement named no outside mathematicians who had verified the result; the checking it describes was done by its own system. On October 6, a preprint by Alexander Bastounis, Fabian Circelli and Anders C. Hansen (arXiv 2610.08144) argued that the Lean formalisation does not correspond to the written proof. As far as this book could find, that critique had not been resolved by late November.
people:
  - name: "Alexander Bastounis, Fabian Circelli, Anders C. Hansen"
    role: "Authors of the critique"
  - name: "Levent Alpöge"
    role: "Mathematician at Anthropic"
  - name: "Tristan Buckmaster"
    role: "Mathematician at NYU"
sources:
  - title: "On the Navier–Stokes Millennium Prize Problem — OpenAI (Sep 8, 2026)"
    url: "https://openai.com/index/navier-stokes-solution/"
  - title: "Navier-Stokes lost in translation — arXiv 2610.08144"
    url: "https://arxiv.org/abs/2610.08144"
  - title: "AI has solved a host of big math problems—here's why this threatens the whole field — The Conversation, via Phys.org"
    url: "https://phys.org/news/2026-11-ai-host-big-math-problems.html"
---

The Navier–Stokes equations describe how fluids move: water in a pipe, air over a wing, blood in an artery. Engineers use them every day. Mathematicians still don't fully understand them. In 2000 the Clay Mathematics Institute made one question about them a Millennium Prize Problem, with a million-dollar prize: can a smooth, well-behaved flow suddenly develop a singularity, a point where things blow up, in a finite amount of time?

On September 8, 2026, OpenAI said it had an answer.

By OpenAI's account, an unnamed internal model, "significantly more capable than GPT‑6 Astra," ran as a swarm of around 10,000 agents working at the same time. The main effort began on September 1. The agents reached their result on Saturday, September 5, about 88 hours after the first of them were launched, having sent 2.7 million messages and produced about 130 billion tokens of output. Turning the proof into Lean took another 17 hours. The Conversation reported OpenAI's estimate of the cost at US$15 million.

The claim: a fluid that starts out smooth and at rest develops a singularity in finite time, while its total energy stays finite. The mechanism is a vortex that spirals inward and stretches along its axis. OpenAI said this settles the "blow-up" versions of the problem in Clay's official statement.

## The fine print

Three things complicated the headline.

**The force.** In OpenAI's construction, "the fluid has a smooth force applied to it." Clay's official statement allows that, but many mathematicians think of the unforced problem, a fluid simply left alone, as the real question, and that version is still open. OpenAI said: "We do not intend to claim the Millennium Prize for this result."

**The credit.** OpenAI's post acknowledged that Levent Alpöge, a mathematician at Anthropic, and Tristan Buckmaster, a professor at NYU, using an internal Anthropic model, had already resolved a related problem for the Euler equations with a force applied. "We recognize the priority of their work on forced Euler," OpenAI wrote. OpenAI said its own Euler result was for the unforced case, and that an internal investigation found Buckmaster's earlier prompts to OpenAI's Codex could not have influenced its system. That finding is OpenAI's own.

**The check.** On October 6, Alexander Bastounis, Fabian Circelli and Anders Hansen posted a paper called "Navier–Stokes lost in translation." Their point is subtle and important. Lean checks that a Lean proof is correct. Someone still has to check that the Lean says the same thing as the paper written for humans. They argued that "the formalised Lean proof does not correspond to the NL [natural-language] proof of blow-up of solutions to the Navier-Stokes equations."

## What "verified" means

Earlier in the year, Lean was the quiet hero of these stories: the impartial machine that settled whether an AI's proof was right. Navier–Stokes showed its limits. A computer can check every step of a proof. It cannot tell you whether the proof is about the question you care about. That still takes a person who understands both the mathematics and the code.
