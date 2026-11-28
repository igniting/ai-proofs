---
title: "The Storyline"
dek: "How the chapters fit together: the arc, the recurring people, and the clock."
permalink: /storyline/
---

## In one sentence

In 2026, problems that had taken people decades began falling to machines in hours, and the hard part of discovery moved from finding to understanding.

## The spine

The book is built as a climb, from Erdős's forgotten easy problems to the most famous problem in mathematics. It opens on the night the climb ends, and then goes back to the beginning.

There is no villain. The pressure in the story is the clock. Things that took decades now happen in hours: Knuth's problem in "about an hour", OpenAI's 88 hours, a counterexample found during a World Cup final. Pushing the other way is everything that still takes time: Lichtman's four years, Masullo's twelve, Buckmaster's "working around the clock" to make a proof readable, and the understanding of the Riemann proof, which "has only just begun."

## Structure

**Prologue · Sunday Night (November 15).** "Hypothetically, if I were to have . . ."

**Part One · The Foothills (December 2025 to April 2026).** Epigraph: Knuth, 2023. Christmas morning; Problem 728; First Proof; the gluon formula; Knuth's "Shock! Shock!"; *Interlude:* the 1998 bug; Problem 1196 and van Doorn.

**Part Two · The Ridge (May to August).** Epigraph: Akhil Mathew. The unit-distance disproof; *Interlude:* the Herculaneum scroll; the Jacobian conjecture and the Fields Medal; August: Anthropic's zeta result, and Buckmaster and Alpöge's breakthrough.

**Part Three · The Summit (September to November).** Epigraph: Buckmaster. The rumour and the Sunday call; the Fields medalists' declaration and the October flood; *Interlude:* "spectacular"; the Riemann Hypothesis.

**Epilogue · Late November.** The last thing each person said or did that anyone wrote down.

**Also in 2026.** Two stories that sit outside the climb: the Hubble archive and the antibiotic.

## Recurring cast

| Who | Appears in | Arc |
|---|---|---|
| Kevin Barreto | 1, 2, 3, 6, Epilogue | False alarm, real result, disappointment at First Proof, co-author with Tao |
| Liam Price | 1, 2, 6, Epilogue | Checks one chatbot with another, then solves a sixty-year-old problem without knowing which |
| Thomas Bloom | 1, 2, 7, 9, 11, Epilogue | Builds a site for one person; becomes its most worried caretaker |
| Terence Tao | 1, 2, 6, 9, 11, 12, Epilogue | Met Erdős at ten; encourager, co-author, signatory, then the one who says understanding will take time |
| Jared Duker Lichtman | 1, 6, 11 | Four years on primitive sets; calls one AI proof "a Book Proof", another "the most significant… by quite a margin" |
| Andrew Sutherland | 3, 12 | "This may be the year when a lot more people start paying attention"; compiles the Riemann proof |
| Levent Alpöge | Prologue, 8, 9, 10, 12, Epilogue | The Jacobian conjecture, forced Euler, then a childhood dream |
| Tristan Buckmaster | 9, 10, Epilogue | A year of slow work, a horrendous proof, a Sunday call, an apology for "AI slop" |
| Sébastien Bubeck | 7, 10 | "We didn't guide the model"; then the Sunday calls, and an apology |
| Akhil Mathew | 8, Epilogue | Asks the question; wishes someone could "tell a story" |
| Jacob Tsimerman | 7, 8 | Checks the unit-distance proof; wins the Fields Medal; leaves for OpenAI |
| Noga Alon | 7, 9, Epilogue | Calls the AI result spectacular, then stops |
| Lean | 2, 5, 6, 9, 10, 12 | The proof checker: hero, then questioned, then the certifier |

## Chapter map

| # | When | Story | Field | AI involved |
|---|---|---|---|---|
{% for c in site.chapters -%}
| {{ c.kicker }} | {{ c.when }} | [{{ c.title }}]({{ c.url | relative_url }}) | {{ c.field }} | {{ c.ai | default: "—" }} |
{% endfor %}

## Notes for the next draft

- **Moving stories.** Chapters 10 and 12 are still developing. Re-check them, and Masullo's proof, before sharing the book widely.
- **Fact-check outreach.** Before any formal publication, ask Levent Alpöge, Tristan Buckmaster and OpenAI to check the passages about them.
- **Fairness pass.** A human editor should read Chapter 10 specifically for balance between the two accounts of the Sunday calls.
- **The interlude on ART** stays deliberately high-level on the biology.
