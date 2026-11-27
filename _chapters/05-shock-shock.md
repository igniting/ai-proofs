---
title: "Shock! Shock!"
kicker: "Chapter 5"
when: "February 28 to March 2026"
field: "Computer science"
ai: "Claude Opus 4.6; later GPT-5.3-codex, GPT-5.4 Pro, Claude Sonnet 4.6"
part: "Part One · Winter"
dek: "Donald Knuth's open problem, a friend with the nerve to ask, and thirty-one explorations in about an hour."
status: formal
status_note: "Knuth proved the construction; the proof was checked in Lean."
how_we_know: |
  Filip Stappers tested Claude's program for every odd *m* from 3 to 101. Knuth then wrote a proof that it always works, and Kim Morrison formalised that proof in Lean by March 4. The even case was settled later by others; their programs and proofs are linked from Knuth's note. Everything quoted here is from Knuth's note, "Claude's Cycles" (28 February 2026, revised 14 April 2026).
people:
  - name: "Donald Knuth"
    role: "Stanford; author of The Art of Computer Programming"
  - name: "Filip Stappers"
    role: "Knuth's friend, who put the problem to Claude"
  - name: "Kim Morrison"
    role: "Lean community; formalised Knuth's proof"
  - name: "Ho Boon Suan"
    role: "Singapore; cracked the even case with GPT models"
  - name: "Exocija"
    role: "Anonymous correspondent; simpler odd construction"
  - name: "Keston Aquino-Michaels"
    role: "Combined GPT and Claude agents; simpler even construction"
sources:
  - title: "Claude's Cycles — Donald Knuth (PDF)"
    url: "https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf"
  - title: "KnuthClaudeLean — Kim Morrison's Lean formalisation"
    url: "https://github.com/kim-em/KnuthClaudeLean/"
  - title: "Completing Claude's cycles — Keston Aquino-Michaels"
    url: "https://github.com/no-way-labs/residue"
---

Donald Knuth has been writing *The Art of Computer Programming* since the 1960s. Early in 2026, at 88, Knuth was working on a section about Hamiltonian cycles: routes through a network that visit every point exactly once and come back to the start.

A problem came up. Take a three-dimensional grid of *m* × *m* × *m* points that wraps around at the edges. From every point, draw three one-way arrows, each stepping forward along one of the three directions. Can you always split all those arrows into three separate cycles, each of which visits every point exactly once? Knuth had solved it for *m* = 3 and asked for the general case in an exercise. A friend, Filip Stappers, found solutions by computer for every *m* from 4 to 16. So it was almost certainly true. Nobody had a construction that worked for all *m*.

It was Stappers, in Knuth's words, who "had the gumption" to put the question to Claude Opus 4.6, using Knuth's exact wording. Stappers also coached it, with instructions like this one:

> After EVERY exploreXX.py run, IMMEDIATELY update this file [plan.md] before doing anything else.

Knuth's note reads like a lab notebook, failures included. The model's second attempt was a brute-force search, abandoned as "too slow without good pruning." It found what it called a "serpentine pattern," which Knuth recognised as a classical sequence. Later it tried simulated annealing, a search method that shuffles its way toward better answers, and found solutions without finding a rule: "SA can find solutions but cannot give a general construction. Need pure math." At one point it told itself: "Maybe the right framing is: don't think in fibers, think directly about what makes a Hamiltonian cycle."

At exploration 30 it went back to an answer found ten explorations earlier and noticed that each choice depended on only a single coordinate. Exploration 31 turned that into a short Python program. It worked for *m* = 3, 5, 7, 9 and 11. "All three cycles are Hamiltonian, all arcs are used, perfect decomposition!" That was about an hour after the session began.

It wasn't smooth. Stappers had to restart after random errors, lost some results along the way, and, as Knuth relays, had to remind the model "again and again" to write down its progress. Then Stappers tested the program for every odd *m* up to 101. Every one worked.

Knuth wrote the proof. The note about it, dated 28 February 2026, opens like this:

> Shock! Shock! I learned yesterday that an open problem I'd been working on for several weeks had just been solved by Claude Opus 4.6 … It seems that I'll have to revise my opinions about "generative AI" one of these days.

## The crowd finishes the job

The story didn't stop there, and most of the rest of it was done by people writing in from elsewhere.

Kim Morrison, from the Lean community, formalised Knuth's proof by March 4. The even case was still open. Claude had found some even solutions but no rule, and when Stappers pushed it further it stalled. "In the end, it was not even able to write and run explore programs correctly anymore, very weird," Stappers wrote.

Then Ho Boon Suan, in Singapore, used gpt-5.3-codex to produce a program that handled every even *m* from 8 upward, and tested it as far as 2,000. (At *m* = 2,000 the graph has eight billion points.) Ho then asked GPT-5.4 Pro to prove the program correct. The result was a 14-page paper that, Ho told Knuth, needed no edits at all. An anonymous correspondent called "Exocija" found a simpler construction for odd *m* by pasting text back and forth between GPT-5.4 and Claude Sonnet 4.6. Keston Aquino-Michaels set GPT and Claude agents working together, found a much simpler even construction, and wrote up how the collaboration itself had worked.

"We are living in very interesting times indeed," Knuth wrote at the end. In the same breath, Knuth asked readers please not to write in with more, because the book needed finishing, with "stories that I'm much better qualified to write than stories about LLMs."

## What to take from it

The machine found the construction. A person proved it. Another person, with another tool, checked the proof. Then strangers using several different AI systems, sometimes talking to each other, finished the problem within a few weeks. A question that started in one author's book was solved by a small, scattered crowd, and the author's main contribution at the end was the one thing nobody else had: a proof that explained *why* it worked.
