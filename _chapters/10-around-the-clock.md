---
title: "Around the Clock"
kicker: "Chapter 9"
when: "August 2026"
field: "Mathematics"
ai: "Claude, Codex and OpenAI's Astra"
part: "Part Three · The Lineage"
dek: "A month in which a website kept count, an engineer told a model to believe in itself, and two mathematicians stopped sleeping."
how_we_know: |
  The Erdős counts and Alon's comments are from Quanta Magazine (Aug 3, 2026). The zeta-zero result is from Anthropic's research post (Aug 10, updated Aug 13), which names the outside experts who examined it. Buckmaster's account of the August breakthrough is from Buckmaster's own signed statement of September 8, quoted directly. Astra's results are from OpenAI's announcement as reported by Quanta. Alpöge and Sumner work at Anthropic. Buckmaster's spoken words are quoted from a community transcript of the Numberphile interview, which its poster says was lightly edited for clarity.
sources:
  - title: "The Buckmaster Interview (Navier–Stokes) — Numberphile (Sep 29, 2026)"
    url: "https://www.youtube.com/watch?v=Mzbtj5nkMXI"
  - title: "Tristan Buckmaster Numberphile interview transcript — LessWrong (Sep 30, 2026)"
    url: "https://www.lesswrong.com/posts/DgnQRGeGD27unRcGv/tristan-buckmaster-numberphile-interview-transcript"
  - title: "Why the Legendary Erdős Problems Are Falling to AI — Quanta Magazine (Aug 3, 2026)"
    url: "https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/"
  - title: "Research post on the zeros of the Riemann zeta function — Anthropic (Aug 10, 2026)"
    url: "https://www.anthropic.com/research/riemann-zeta"
  - title: "Statement — Tristan Buckmaster (PDF, Sep 8, 2026)"
    url: "https://cims.nyu.edu/~tristanb/statement.pdf"
permalink: /chapters/around-the-clock/
---

On August 1, OpenAI said that a model called Astra had reached ten new results, including solutions to three more Erdős problems.

Two days later, Quanta Magazine published a long account of what had happened to Thomas Bloom's website since Christmas. The site, built "with the expectation that maybe nobody would use it," now listed 565 Erdős problems as solved and 652 as open. Terence Tao, once one of its most active voices, had stepped away to get on with other work. Wouter van Doorn was still posting. Bloom was worried about the hundred- and two-hundred-page AI-generated papers that people kept posting, which nobody seemed to have read.

And Noga Alon, who had solved a few dozen Erdős problems over a long career and had called May's unit-distance result "the most spectacular single result," had stopped. "Once AI started to solve them," Alon said, "there is no point anymore."

## Believe in yourself

That summer, an Anthropic staff member named Jarred Sumner asked a research version of Claude to "take a real stab" at the Riemann Hypothesis.

By Anthropic's account, Sumner's contribution was mostly encouragement: keep going; believe in yourself. Over two sessions the model produced 31 million tokens of output, with about sixty helper agents running for a day and a half.

It didn't prove the hypothesis. It did something real. The Riemann Hypothesis says that all the important zeros of a certain function lie on a single line. Mathematicians have known for decades that a large share of them do, and have spent those decades nudging that share upward. The model raised the best known figure from 41.6 percent to 67.2 percent.

Two of Anthropic's mathematicians, Levent Alpöge and Ralph Furman, worked through the result to understand it. Two outside experts, Brian Conrey and Dan Goldston, examined the paper on short notice. A formal version was built in Lean.

Anthropic's post, on August 10, ended with a careful sentence: "We don't expect that the techniques Claude used will lead to proving the Riemann hypothesis."

## A year of slow work

Alpöge was also, that summer, about to have the best month of a long collaboration.

The Navier–Stokes equations describe how fluids move: water in a pipe, air over a wing, blood in an artery. In 2000, the Clay Mathematics Institute made one question about them a Millennium Prize Problem, with a million-dollar reward: can a smooth, well-behaved flow suddenly blow up, developing a singularity in a finite amount of time? The official statement allows two kinds of answer. You can prove that blow-up never happens. Or you can build a flow where it does, and the rules allow a smooth outside force to push on the fluid while you do it.

For several years, two mathematicians in Spain, Diego Córdoba and Luis Martínez-Zoroa, had been developing ways to build such forced blow-ups. Their constructions worked, but only with rough, jagged forces, not the smooth kind the problem demanded.

Tristan Buckmaster, a mathematician at NYU's Courant Institute, and Alpöge decided to try to push that programme over the line. It was a personal collaboration, not a company project. Buckmaster paid for the AI tools out of research funds, "including footing a large bill to OpenAI," and the pair used several models: Anthropic's Claude, OpenAI's Codex, and later others for write-ups and checking. They put all their drafts into Codex as they went.

"I was never striving to solve the Navier–Stokes problem," Buckmaster said later, in a long interview with the YouTube channel Numberphile, "but it was a north star for me my entire career." The key idea came from Buckmaster's own speciality, "a concept called convex integration, which, unsurprisingly, is what I built my whole career on." Alpöge brought something else: "Levent himself has built this amazing agentic system to mimic some of the things that we mathematicians do." It was, Buckmaster said, Alpöge's side project. "This wasn't some multi-million-dollar Anthropic project at all."

"For most of the past year progress was slow," Buckmaster wrote later.

## August 15

Then, on August 15, the pieces came together: blow-up with a smooth force, for two related sets of equations, including the Euler equations, the frictionless cousin of Navier–Stokes.

"I can say the first LLM generated proof Levent sent me was the most horrendous I have ever read," Buckmaster wrote. They verified it in Lean on August 22.

"Since this point, we have been working around the clock to understand this proof and turn it into something readable."

Buckmaster believed the result was not the most important thing about it. "The important thing is instead the significance that a mathematician and an LLM model can now do all this work in a month," Buckmaster wrote. What it would mean for "the way we train students, assign credit, referee, and decide what is worth one human life's attention cannot be under-stated. This is a Deep Blue-Kasparov moment."

They intended to take their time with the write-up. They had decided not to rush out a formal certificate alongside a rough paper. The first thing anyone read, Buckmaster felt, should be "a mathematical argument presented in the normal manner."

On Wednesday, September 2, a colleague at Courant emailed Buckmaster. There was a rumour going around that Anthropic had solved a major open problem.
