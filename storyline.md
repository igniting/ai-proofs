---
title: "The Storyline"
dek: "How the chapters fit together: the arc, the teachers and students, and the chapter map."
permalink: /storyline/
---

## In one sentence

In 2026 a machine joined the oldest chain in mathematics, the one that runs from teacher to student, and everyone along it had to decide what the chain was for.

## The spine

The book opens with Paul Erdős, who called children "epsilons," gave problems away for a lifetime, and in 1985 met a ten-year-old named Terence Tao. It ends with the students of 2026, most of them on Erdős's problems, and with an invitation to think together.

Between those two ends, the book moves through three groups of people.

- **The students** (Part One) are the people who picked up old problems with new tools: an undergraduate who had failed first-year exams, a twenty-three-year-old with no advanced training, a customer-service worker who once took six months off to think about numbers.
- **The teachers** (Part Two) are the people who had spent careers handing problems down and were now handed answers: Andrew Strominger, Donald Knuth, the nine mathematicians who checked the unit-distance proof, and Brent Seales and the scroll.
- **The lineage** (Part Three) is the chain itself. Andrew Wiles taught Manjul Bhargava, and Peter Sarnak taught Jacob Tsimerman. Bhargava and Tsimerman both taught Levent Alpöge, who then, with a machine, ran through the Jacobian conjecture, the Navier–Stokes programme and the Riemann hypothesis in four months. The teachers sign a declaration about the "crucial human transmission chain." The student thanks them in the note announcing the proof: "I want them to be proud."

There is no villain. Two pressures run against each other. One is speed: Knuth's problem in "about an hour," OpenAI's 88 hours, a counterexample found during a World Cup final. The other is understanding, which still takes as long as it always has: Lichtman's four years, Masullo's twelve, Rubinstein's 265 unfinished pages.

## Structure

**Prologue · Epsilons (1913 to 1996).** Erdős's life, the problems left behind, Adelaide in 1985.

**Part One · The Students (December 2025 to June 2026).** Epigraph: Alex Kontorovich. Christmas morning; Problem 728; First Proof; Problem 1196 and van Doorn.

**Part Two · The Teachers (February to June).** Epigraph: Donald Knuth, 2023. The gluon amplitude; "Shock! Shock!"; the unit-distance disproof; *Interlude:* the Herculaneum scroll.

**Part Three · The Lineage (July to November).** Epigraph: the Fields medalists' declaration. The two lineages and the Jacobian conjecture; August's Navier–Stokes breakthrough; the 88 hours; the declaration and the October flood; the Riemann hypothesis.

**Epilogue · Students (late November).** What the teachers had said, and where the students were.

## Teachers and students

| Teacher | Student | Where |
|---|---|---|
| Andrew Wiles | Manjul Bhargava | 8 |
| Manjul Bhargava | Levent Alpöge | 8, 11, 12 |
| Peter Sarnak | Jacob Tsimerman | 8, 12 |
| Jacob Tsimerman | Levent Alpöge | 8, Epilogue |
| Carl Pomerance; James Maynard | Jared Duker Lichtman | 4, 11 |
| James Maynard (hoped for) | Kevin Barreto | 1, 4, 11, Epilogue |
| Andrew Strominger | Alex Lupsasca | 5, Epilogue |
| Brian Conrad | Alessandro Masullo | 12, Epilogue |
| Paul Erdős | Terence Tao (met at ten) | Prologue, 1, Epilogue |

## Recurring cast

| Who | Appears in | Arc |
|---|---|---|
| Terence Tao | Prologue, 1, 2, 4, 9, 11, 12, Epilogue | The epsilon from Adelaide: encourager, co-author, signatory, then the one who says understanding will take time |
| Thomas Bloom | 1, 2, 4, 7, 9, 11, Epilogue | Builds a site for one person; becomes its most worried caretaker |
| Kevin Barreto | 1, 2, 3, 4, 11, Epilogue | False alarm, real result, disappointment at First Proof, a dream of DeepMind |
| Liam Price | 1, 2, 4, Epilogue | Checks one chatbot with another, then solves a sixty-year-old problem without knowing which |
| Jared Duker Lichtman | 1, 4, 11 | Four years on primitive sets; calls one AI proof "a Book Proof", another "the most significant… by quite a margin" |
| Wouter van Doorn | 4, Epilogue | "for me it's honestly changed my life" |
| Donald Knuth | Part Two epigraph, 5, 6, Epilogue | "I myself shall certainly continue to leave such research to others"; then "Shock! Shock!"; then a Christmas lecture called "Claude and The Art of Computer Programming" |
| Jacob Tsimerman | 7, 8, Epilogue | Checks the unit-distance proof; wins the Fields Medal; stops taking students; leaves for OpenAI |
| Levent Alpöge | 8, 9, 10, 12, Epilogue | The Jacobian conjecture, Navier–Stokes, then a childhood dream |
| Tristan Buckmaster | 9, 10, Epilogue | A year of slow work, a horrendous proof, a Sunday call, "Not for one second" |
| Akhil Mathew | 8, Epilogue | Asks the question; wishes someone could "tell a story" |
| Alex Kontorovich | Part One epigraph, 8, 11, 12 | A teacher on what a student's first answer means; then a car built by a robot |
| Lean | 2, 4, 6, 8, 9, 10, 12 | The proof checker: hero, then questioned, then the certifier |

## Chapter map

| # | When | Story | Field | AI involved |
|---|---|---|---|---|
{% for c in site.chapters -%}
| {{ c.kicker }} | {{ c.when }} | [{{ c.title }}]({{ c.url | relative_url }}) | {{ c.field }} | {{ c.ai | default: "—" }} |
{% endfor %}

## Notes for the next draft

- **Moving stories.** Chapters 10 and 12 are still developing. Re-check them, and Masullo's proof, before sharing the book widely.
- **Fact-check outreach.** Before any formal publication, ask Levent Alpöge, Tristan Buckmaster, Jacob Tsimerman and OpenAI to check the passages about them. Interviews with Bhargava, Sarnak and Barreto would strengthen Part Three and the epilogue.
- **Fairness pass.** A human editor should read Chapter 10 for balance between the two accounts of the Sunday calls, and Chapter 12 for balance between Alpöge and Masullo.
- **Secondhand transcripts.** Some spoken quotes come from auto-generated captions or lightly edited community transcripts; the Notes say which. Replace them with checked transcripts where possible.
