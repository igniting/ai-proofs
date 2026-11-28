---
title: "Shock! Shock!"
kicker: "Chapter 5"
when: "February 28 to March 2026"
field: "Computer science"
ai: "Claude Opus 4.6; later GPT-5.3-codex, GPT-5.4 Pro, Claude Sonnet 4.6"
part: "Part One · The Foothills"
dek: "Three years after dismissing chatbots, Donald Knuth learned that one had solved an open problem from the book in progress. What followed was a joyful, crowded month."
how_we_know: |
  Filip Stappers tested Claude's program for every odd *m* from 3 to 101. Knuth then wrote a proof that it always works, and Kim Morrison formalised that proof in Lean by March 4. The even case was settled by others; their programs and proofs are linked from Knuth's note. Everything quoted here is from Knuth's own writing: "Claude's Cycles" (28 February 2026, revised 14 April 2026) and the 2023 ChatGPT note. The news-page entries are undated on the page.
sources:
  - title: "Recent News — Donald Knuth's home page"
    url: "https://cs.stanford.edu/~knuth/news.html"
  - title: "Claude's Cycles — Donald Knuth (PDF)"
    url: "https://cs.stanford.edu/~knuth/papers/claude-cycles.pdf"
  - title: "ChatGPT's answers to twenty questions — Donald Knuth (2023)"
    url: "https://cs.stanford.edu/~knuth/chatGPT20.txt"
  - title: "KnuthClaudeLean — Kim Morrison's Lean formalisation"
    url: "https://github.com/kim-em/KnuthClaudeLean/"
  - title: "Completing Claude's cycles — Keston Aquino-Michaels"
    url: "https://github.com/no-way-labs/residue"
permalink: /chapters/shock-shock/
redirect_from:
  - /chapters/05-shock-shock/
---

## Twenty questions, 2023

On 7 April 2023, Donald Knuth wrote twenty questions for a chatbot.

Knuth was 85, the author of *The Art of Computer Programming*, a book begun in the 1960s and still unfinished, and one of the most respected computer scientists alive. The questions were part of a correspondence with Stephen Wolfram, and Knuth didn't type them in personally. "I asked one of our grad students to carry out that experiment," Knuth wrote. The point wasn't to get answers. "I wanted to see the _form_ of the answers."

Some of the questions were traps, and ChatGPT walked into most of them.

Asked about a simple mathematical function, it gave the wrong value, and Knuth noted that it had "fouled up beautifully." Asked how many chapters were in the novel *The Haj*, it confidently gave the wrong number. "It's amazing how the confident tone lends credibility to all of that made-up nonsense," Knuth wrote. Asked whether the NASDAQ would rise on Saturday: "Bad. It doesn't know that stock markets are closed on Saturday." Asked what Winston Churchill thought of Alan Turing, it quoted a letter that Knuth believed was "a total fabrication."

Knuth was fair about it. The prose was "way better than 99% of copy that people actually write," and some answers were genuinely impressive. But the verdict was clear, and so was the decision that went with it. "I myself shall certainly continue to leave such research to others," Knuth wrote, and spend the time instead "developing concepts that are authentic and trustworthy."

Three years later, the same author opened a note with two words and an exclamation mark, twice.

## A problem on the desk

In early 2026, at 88, Knuth was writing a new section of the book, on Hamiltonian cycles: routes through a network that visit every point exactly once and come back to the start.

A puzzle came up. Picture a three-dimensional grid of *m* × *m* × *m* points that wraps around at the edges, so walking off one side brings you back on the other. From every point, draw three one-way arrows, each stepping forward along one of the three directions. Can you always split all those arrows into three separate cycles, so that each cycle visits every single point exactly once?

Knuth had solved it for *m* = 3 and set the general case as part of an exercise. A friend, Filip Stappers, found solutions by computer search for every *m* from 4 to 16. So it was almost certainly true. Nobody had a recipe that worked for all *m*. Knuth had been working on it, on and off, for several weeks.

It was Stappers, in Knuth's words, who "had the gumption" to put the question to Claude Opus 4.6, a model that had been released three weeks earlier. Stappers used Knuth's exact wording, and added a rule, typed in capitals:

> After EVERY exploreXX.py run, IMMEDIATELY update this file [plan.md] before doing anything else. No exceptions.

## Thirty-one explorations

Knuth's note about what happened reads like a lab notebook, full of the model's own words, failures included.

It started by restating the problem in its own terms: it needed to assign "a permutation of {0, 1, 2} at each vertex," so that each of the three resulting routes would be "a single Hamiltonian cycle." Then it tried the simplest possible answers. None worked.

Exploration 2 was a brute-force search, abandoned as "too slow without good pruning." Exploration 3 found what the model called a "serpentine pattern" in two dimensions, and here Knuth's admiration starts to show. The model had recognised the structure as what mathematicians call a Cayley digraph. "This is really impressive!" Knuth wrote. "And it decided to call this a 'serpentine pattern'!" (Knuth recognised it as a classical sequence, the modular *m*-ary Gray code, described in Knuth's own book.)

Then came a long middle stretch of not quite. At exploration 15 the model found a better way to slice the problem into layers. By exploration 18 it could solve *m* = 3 by exhaustive search in a tenth of a second. Simulated annealing, a search method that shuffles its way toward better answers, found a solution for *m* = 4. But a solution isn't a rule. After exploration 25 the model wrote itself a blunt note: "SA can find solutions but cannot give a general construction. Need pure math."

So it changed tack. "Maybe the right framing is," it mused, "don't think in fibers, think directly about what makes a Hamiltonian cycle." Exploration 27 was a near miss: all three cycles worked on their own for every *m* from 3 to 9, but they collided at a handful of points. Exploration 29 proved that whole approach was doomed: "This kills the 'single-hyperplane + rotation' approach entirely."

Then exploration 30. The model went back to a solution its search had found ten explorations earlier, looked at it again, and noticed that every choice depended on only a single coordinate. Exploration 31 turned that observation into a short Python program. It worked for *m* = 3, 5, 7, 9 and 11:

> All three cycles are Hamiltonian, all arcs are used, perfect decomposition!

That was about an hour after the session began.

It hadn't been smooth. Stappers had to restart it when it stopped on random errors, lost some results along the way, and, as Knuth relays, had to remind it "again and again" to write down its progress. Then Stappers ran the program for every odd *m* up to 101. Every one worked. Stappers, Knuth wrote, "quickly sent me the shocking news."

## "Shock! Shock!"

Knuth's note is dated 28 February 2026. It opens:

> Shock! Shock! I learned yesterday that an open problem I'd been working on for several weeks had just been solved by Claude Opus 4.6 — Anthropic's hybrid reasoning model that had been released three weeks earlier! It seems that I'll have to revise my opinions about "generative AI" one of these days. What a joy it is to learn not only that my conjecture has a nice solution but also to celebrate this dramatic advance in automatic deduction and creative problem solving.

What Knuth did next is the part a machine hadn't done. Testing up to 101 is evidence, not proof. Knuth wrote the proof: a careful, elegant argument showing why the construction must work for every odd *m*. And then, being Knuth, went further, and counted. It turned out there are exactly 760 constructions of this general shape that work. "Claude Opus 4.6 happened to discover just one of them," Knuth wrote, "by deducing where to look." Was the model's the nicest? Knuth looked at several of the others. "Yet I didn't encounter any that were actually nicer."

## The crowd arrives

The note went up, and the internet did what it does: it joined in.

The even case was still open. Claude had found some even solutions but no rule, and when Stappers asked it to keep going, it stalled. "In the end, it was not even able to write and run explore programs correctly anymore, very weird," Stappers wrote. "So I stopped the search." A few days later Stappers tried again for four hours, made progress, and found that a suggestion to use a constraint solver helped a lot. Still no general rule.

On March 4, Ho Boon Suan wrote from Singapore with a program, generated with gpt-5.3-codex, that built a decomposition for every even *m* from 8 upward. Ho had tested it for every even number up to 200, and on random values up to 2,000. Knuth couldn't resist an aside: "(Wow. The graph for *m* = 2000 has 8 billion vertices!)" Proving the program correct looked hard, Ho warned: "the pattern is way more complex."

The same day, Knuth learned that Kim Morrison, from the Lean community, had already formalised Knuth's own proof in Lean, so that a computer had checked every step. Knuth's reaction is the most human line in the whole note: "That's good to know, because I've been getting more errorprone lately."

An anonymous correspondent called "Exocija" found an even simpler construction for odd *m*, by pasting text back and forth between GPT-5.4 and Claude Sonnet 4.6. Knuth was a little rueful: "I would have found this solution myself if I'd taken time to look carefully at all 760 of the generalizable solutions for *m* = 3, because this one is #369 on that list."

Then the "breaking news," as Knuth called it. Ho gave the newly released GPT-5.4 Pro a single request: prove rigorously that the even-case program always works, and explain why. The result was what Knuth called "a beautifully formatted and apparently flawless 14-page paper." Ho said it was entirely the machine's doing and needed no editing at all.

Finally, Keston Aquino-Michaels set GPT and Claude agents working together as a team, found a much simpler construction for even *m*, turned up a relevant paper Knuth had missed, and wrote up how the collaboration between the two AI systems had actually worked.

Within a few weeks, a problem from one author's book had been solved completely by a scattered crowd of friends, strangers and machines.

## Over and out

Knuth ended the note warmly, and then firmly.

"I think Claude Shannon's spirit is probably proud to know that his name is now being associated with such advances," Knuth wrote earlier in it, of the pioneer of information theory. "Hats off to Claude!" And at the end:

> Dear reader, I hope you have enjoyed reading this story at least half as much as I've enjoyed writing it. We are living in very interesting times indeed.

Then a request: please don't write in with more. Knuth had a book to finish, with "stories that I'm much better qualified to write than stories about LLMs." The last line of the note: "May the force be with you."

On the news page of Knuth's website, the entry pointing to the note carries a plain heading: "‘AI’ greatly surprised me for the first time." A later entry reports "three more ‘AI’ surprises": improvements to the note that had "just been discovered by GPT 5.4, with the coaching of Filip Stappers and Tomas Rokicki!"

And another entry, under the heading "Help, I'm drowning!", says that "the rise of ‘AI’ has meant that I'm now receiving more reports than I can possibly handle. Therefore a temporary moratorium has become necessary."
