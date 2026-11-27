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

**Prologue: Christmas Morning (1913 to December 2025).** Paul Erdős leaves a thousand problems behind; a mathematician builds a website for personal use; a company boasts and deletes; an undergraduate celebrates a proof that turns out to be from 1977.

**Act One: Winter, the door opens (Chapters 1–5).** Two amateurs learn to coax and check a chatbot and crack Problem 728. Two astronomers look at every oddity a neural network pulls from 35 years of Hubble pictures. Eleven annoyed mathematicians write an exam the machines can't cram for. A Harvard sceptic feels, for a moment, that a machine is "a creative person." Donald Knuth, who dismissed chatbots in 2023, writes "Shock! Shock!" *Mood: curiosity, delight, and a lot of checking.*

**Act Two: Spring and summer, out of the sandbox (Chapters 6–9).** A 27-year-old bug in the most careful software on earth, and the sceptics on the forums. A lab that refuses to be impressed by fancy models designs an antibiotic. A 23-year-old with no training solves a problem next door to one a young mathematician spent four years on, and that mathematician calls it "a Book Proof." Then the first AI result experts call "exciting in itself," and a Fields medalist who leaves for OpenAI. *Mood: the professionals arrive.*

**Act Three: Autumn, the flood (Chapters 10–13).** A year of slow work, a rumour, a Sunday phone call: "Why would you ruin your career?" Twenty-five Fields medalists write to each other for a week and then to everyone. Nine hundred and fifty agents search DNA and one of them gets excited. A childhood dream: the Riemann Hypothesis, checked by machines, understood by no one yet. *Mood: awe and grief at once.*

**Epilogue: Late November.** The last thing each person said or did that anyone wrote down.

## Recurring characters

| Who | Appears in | Arc |
|---|---|---|
| Kevin Barreto | Prologue, 1, 3, 8, Epilogue | False alarm, real result, disappointment at First Proof, co-author with Tao |
| Liam Price | Prologue, 1, 8, Epilogue | The amateur who checks one chatbot with another, then solves a sixty-year-old problem |
| Thomas Bloom | Prologue, 1, 9, 11, Epilogue | Builds a site for one person; becomes its most worried caretaker |
| Terence Tao | Prologue, 1, 8, 11, 13 | Met Erdős at ten; encourager, co-author, then signatory and critic |
| Jared Duker Lichtman | Prologue, 8 | Four years on primitive sets; calls a machine's proof "a Book Proof" |
| Andrew Sutherland | 3, 13 | Predicts "the year when a lot more people start paying attention"; compiles the Riemann proof |
| Levent Alpöge | 10, 13 | Priority on forced Euler, then a childhood dream |
| Sébastien Bubeck | 9, 10 | "We didn't guide the model"; then the Sunday calls |
| Noga Alon | 9, Epilogue | Solves Erdős problems for decades, calls the AI result spectacular, then stops |
| Lean (the proof checker) | 1, 5, 8, 10, 13 | Hero in Act One, questioned in Act Three |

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
- **Chapter 12 is short.** It stays deliberately high-level on the biology.
- **Pictures.** Candidates: Knuth's *m* = 3 cycle drawn out, the unit-distance idea with dots, a few of the Hubble anomalies (ESA images are openly licensed, with credit), and a timeline of the year.
