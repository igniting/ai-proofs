---
title: "The Storyline"
kicker: "Behind the book"
dek: "How the chapters fit together: the arc, the recurring people, and the threads still open."
permalink: /storyline/
---

## In one sentence

In 2026, AI systems started finding things nobody had found, and the hard part of discovery moved from *finding* to *knowing*.

## The through-line

Every chapter has three beats: **someone asks, a machine finds, someone checks.** The drama is almost always in the third beat. Over the year, the checking changes character. It starts as a library search, becomes a computer proof checker, then turns into the question of whether the computer is checking the right thing, and ends with a proof nobody understands.

## Three acts

**Prologue: Christmas Morning (December 2025).** A proof is celebrated, then found in a 1977 paper. The lesson: finding an answer isn't the same as finding something new.

**Act One: Winter, the door opens (Chapters 1–5).** Amateurs with public chatbots solve an Erdős problem and check it in Lean. A neural network combs 35 years of Hubble images. Mathematicians build an exam the machines can't have memorised. A model guesses a physics formula from six worked examples. Donald Knuth is shocked, delighted, and writes the proof. *Mood: curiosity. Lean is the hero.*

**Act Two: Spring and summer, out of the sandbox (Chapters 6–9).** Discovery leaves the maths department: a 27-year-old security bug, an antibiotic picked from 46 billion candidates. A 23-year-old solves a sixty-year-old problem with one prompt; someone who works in customer service finds a second life in mathematics. Then the first AI result experts call "exciting in itself", the unit distance disproof, and a summer of keeping score. *Mood: the professionals arrive.*

**Act Three: Autumn, the flood (Chapters 10–13).** Ten thousand agents take on Navier–Stokes, and a critique shows that a computer-checked proof can still be checking the wrong thing. Twenty-five Fields medalists push back. An AI agent gets excited about a strange stretch of viral DNA and hands humans a question instead of an answer. Then the Riemann Hypothesis: checked by machines, certified by people, understood by no one yet. *Mood: awe and unease at once.*

**Epilogue: What the Humans Did.** Reread the year by its verbs: asking, doubting, checking, explaining, arguing, feeling.

## Recurring characters

| Who | Appears in | Arc |
|---|---|---|
| Kevin Barreto & Liam Price | Prologue, 1, 8 | From a false alarm to a real result to a paper with Terence Tao |
| Thomas Bloom | Prologue, 9, 11 | Builds the list, then becomes its most worried caretaker |
| Terence Tao | 1, 8, 11 | Encourager, collaborator, then critic |
| Lean (the proof checker) | 1, 5, 8, 10, 13 | Hero in Act One, questioned in Act Three, partly vindicated at the end |
| Levent Alpöge | 10, 13 | Priority on forced Euler, then the Riemann claim |
| Noga Alon | 9, 14 | Solves Erdős problems for decades, then stops |

## Themes

1. **Finding versus knowing.** A correct answer and an understood answer are different things.
2. **Who gets to ask.** Many of the year's first results came from people without academic jobs.
3. **Verification is the new bottleneck.** Machines check machines; people check what the machines are checking.
4. **Credit.** Company announcements, priority disputes, and the question of who made a discovery when nobody involved fully follows it.
5. **Feeling.** Joy (Knuth), embarrassment (Barreto), a changed life (van Doorn), grief (Alpöge).

## Chapter map

| # | When | Story | Field | AI involved | Label |
|---|---|---|---|---|---|
{% for c in site.chapters -%}
| {{ c.kicker }} | {{ c.when }} | [{{ c.title }}]({{ c.url | relative_url }}) | {{ c.field }} | {{ c.ai | default: "—" }} | {{ site.data.statuses[c.status].label }} |
{% endfor %}

## Notes for the next draft

- **Fields that are missing.** No chapter yet on weather and climate, materials science or archaeology. If 2026 had strong, well-sourced stories there, they would widen the book beyond maths.
- **Voices that are missing.** Chapter 6 is told from Anthropic's side; a maintainer's view of receiving AI-found bugs would make it a better story. The same goes for a patient's or clinician's view in Chapter 7.
- **Moving stories.** Chapters 10 and 13 are still developing. Re-check them before sharing the book widely.
- **Pictures.** Candidates: Knuth's *m* = 3 cycle drawn out, the unit-distance idea with dots, a few of the Hubble anomalies (ESA images are openly licensed, with credit), and a timeline of the year.
