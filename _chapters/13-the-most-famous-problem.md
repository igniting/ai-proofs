---
title: "The Most Famous Problem"
kicker: "Chapter 13"
when: "August to November 2026"
field: "Mathematics"
ai: "Claude"
part: "Part Three · Autumn"
dek: "“This problem has been the sacred object in mathematics for me since my childhood.”"
status: checking
status_note: "The Lean proof has been independently compiled. Nobody yet understands it."
how_we_know: |
  Alpöge's words are quoted directly from the note posted at alpo.ge on November 20. The August result is from Anthropic's research post (Aug 10, updated Aug 13). Andrew Sutherland of MIT independently compiled the Lean proof; a run of the standard checking tool, which confirms the code proves the hypothesis exactly as stated, was still pending when The Next Web reported on November 21. Reactions from Maynard and Conrad are from The New York Times as reported by The Next Web. The result has not been peer-reviewed. Alpöge works at Anthropic, and this book was drafted with Claude, an Anthropic model.
people:
  - name: "Levent Alpöge"
    role: "Mathematician at Anthropic"
  - name: "Jarred Sumner"
    role: "Anthropic engineer who prompted the August attempt"
  - name: "Brian Conrey and Dan Goldston"
    role: "Number theorists who examined the August paper"
  - name: "Andrew Sutherland"
    role: "MIT; independently compiled the Lean proof"
  - name: "James Maynard"
    role: "Oxford; Fields medalist"
  - name: "Hector Pasten"
    role: "Pontifical Catholic University of Chile"
  - name: "Carlo Pagano"
    role: "Concordia University"
sources:
  - title: "A remark — Levent Alpöge (PDF, Nov 20, 2026)"
    url: "https://alpo.ge/remark.pdf"
  - title: "Research post on the zeros of the Riemann zeta function — Anthropic (Aug 10, 2026)"
    url: "https://www.anthropic.com/research/riemann-zeta"
  - title: "Anthropic mathematician proves Riemann hypothesis, most famous problem in all of math — Scientific American (Nov 20–21, 2026)"
    url: "https://www.scientificamerican.com/article/anthropic-mathematician-claims-to-prove-riemann-hypothesis-most-famous-problem-in-all-of-math/"
  - title: "Anthropic mathematician says he and Claude proved the Riemann hypothesis — The Next Web (Nov 21, 2026)"
    url: "https://thenextweb.com/news/anthropic-alpoge-claude-riemann-hypothesis-proof-lean"
  - title: "Mathematicians astounded by AI and human-written proofs of iconic Riemann hypothesis — Nature"
    url: "https://www.nature.com/articles/d41586-026-03812-7"
---

In 1859, Bernhard Riemann wrote a short paper about prime numbers. In it was a guess about where the zeros of a certain function lie. If the guess is right, the primes are spread out about as regularly as they possibly could be. A huge amount of mathematics has been built on the assumption that it is right. It was on David Hilbert's list of the great problems in 1900, and on the Clay Institute's Millennium list in 2000.

Levent Alpöge first fell for it as a child.

"This problem has been the sacred object in mathematics for me since my childhood," Alpöge would write, much later. "It was my secret in my student days that my plans were for this problem in decades, which meant then that I tried to become familiar with all tools that I could possibly recognize in the problem when it was time."

Alpöge grew up to be a number theorist, and in time went to work at Anthropic.

## August

In the summer of 2026, an Anthropic engineer named Jarred Sumner asked a research version of Claude to "take a real stab" at the Riemann hypothesis.

Sumner wasn't a mathematician, and mostly didn't pretend to be. By Anthropic's account, the engineer's contribution was largely encouragement: keep going; believe in yourself. Over two sessions, the model used 31 million tokens of output, with about sixty helper agents running for a day and a half.

It didn't prove the hypothesis. But it did something real. Mathematicians have long known that a large share of the function's zeros sit exactly where Riemann said they should, and they have spent decades nudging that share upward. The model raised the best known figure from 41.6 percent to 67.2 percent. Alpöge and another Anthropic mathematician, Ralph Furman, worked through the result to understand it. Two outside experts, Brian Conrey and Dan Goldston, examined the paper on short notice. A formal version was built in Lean.

Anthropic's post, on August 10, ended with a careful sentence: "We don't expect that the techniques Claude used will lead to proving the Riemann hypothesis."

## Six weeks

On October 6, by a timeline Alpöge later published, Alpöge and Claude found the first piece of something else.

Alpöge had been watching the other labs, too. When OpenAI's models handled one hard equation with unusual skill, Alpöge "immediately understood Navier-Stokes was going to fall." Now Alpöge had a plan of attack on the oldest dream of all: combine two quite different ideas that worked in a simplified "toy" setting, and find the real-world version of that setting. "I guided us to the right situation analogous to that toy setting," Alpöge wrote, "and then Claude began to leave me in awe."

The work ran through October and into November, through pieces of mathematics that Alpöge admitted were outside Alpöge's own expertise. "Claude and I have had a great time together with such breadth in recent months," Alpöge wrote, "but this time Claude far outpaced me near the finish line. No, Claude flew, and danced, and sparkled near that finish line."

There was one step Alpöge thought would make other mathematicians "fall out of their chairs." The classic proof of the hypothesis in a simpler setting relies on a trick that is very hard to copy for ordinary whole numbers, something "like differentiating whole numbers." The model proposed building the equivalent out of a chain of mathematical transformations, and suggested how long the chain should be. Alpöge's aside, in brackets, is pure delight: "(And yet, what else could it be?)"

On the timeline, the last entry, dated November 16, is just three letters: GRH, the Generalized Riemann Hypothesis, the broader version of the problem.

## Late Sunday night

"This all happened for me late Sunday night," Alpöge wrote, "and I messaged Dario." Dario Amodei is Anthropic's chief executive. The message began: "Hypothetically, if I were to have . . ."

There were constraints on when anything could be announced, and Alpöge "did ask about progressively more bizarre ideas." In the end, it went up on Friday, November 20.

"The precise timing is horrible," Alpöge wrote. "If I could have, I'd have finished this all much earlier." Alpöge knew how it would look, and addressed it head on: "There is an obvious cynical view, to do with the timing, but it is false." And then, a confession: "I am clearly unilaterally responsible for feeling I just could not live if I waited even longer."

## The note

The note itself is four pages. It begins quietly.

> The Riemann Hypothesis is the classic problem in number theory. It asks for optimal control on the count of prime numbers of a given size. Its shadows have guided mathematicians for 150 years, and its many rhymes and reflections, even reaching physics, taught us the unity of our fields.

And then:

> I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.

The method, Alpöge wrote, went further, to the Generalized Riemann Hypothesis. And then, in the same breath, came grief. "It is natural to feel that this is an end, in my case a loss of a principal guiding light, but what I saw during the course of progress so amazed me that I believe it is one dawn across science of something far greater."

There was no ordinary paper. The full argument existed as Lean code, split into fourteen downloadable files. A human-readable write-up, Alpöge explained in a footnote, would be monstrous: "I of course amused myself, and hit 250,000+ pages." Claude had cheerfully called the draft a "book," and its first theorem began by solemnly noting that if a number isn't one-half, it must be bigger or smaller. Rather than post "some massive unreadable travesty of 'slop,'" Alpöge decided to present only the Lean.

That put Alpöge, in Alpöge's own words, in an extraordinary position: "presenting the world with a complete argument before having mastered a massive neighbourhood around its mathematics." The note promises to fix that. "I intend to do my best to understand and impart understanding of this argument and its certain simplifications, to speak about it, to write it properly."

Near the end is a long list of people Alpöge wanted to thank, colleagues and mentors and friends, and a short sentence after it: "I want them to be proud."

## Friday and after

Andrew Sutherland of MIT compiled the Lean proof independently the same day. "This is indeed an historic moment," Sutherland told Scientific American. "To me this is a human triumph, and a day for celebration." And: "Honestly the chance that anything is fishy here is approximately zero." Years earlier, in a different interview, Sutherland had said: "An AI that can prove the Riemann hypothesis is not one I'd want to meet."

James Maynard, the Oxford number theorist, told The New York Times that Maynard was 98 or 99 percent certain it was right. Hector Pasten, in Chile, said that if it was correct, it was "something like a Rosetta Stone." Carlo Pagano, at Concordia, said that if true, its ideas "will open up brand new avenues of thinking in number theory." Terence Tao wrote that understanding the proof would take time.

Not everyone was celebrating. Brian Conrad of Stanford called the release, with no human-readable proof, "frankly completely outrageous." And on the same day, a separate, entirely human-written claimed proof of the Generalized Riemann Hypothesis was posted by Alessandro Masullo. Within about eight hours, reports of problems in it had surfaced, reportedly found with the help of AI models.

A computer had checked Alpöge's Lean. When The Next Web reported the next day, a final run of the standard checking tool, confirming that the code proves the hypothesis exactly as stated, was still pending. And Sutherland was clear that the mathematics itself was another matter. "There is much work to be done to understand the mathematical details of the proof," Sutherland said.

Alpöge's note ends with a hope.

> In a time of revolution in mathematics I hope the argument provides a glimpse towards the miracles that lie ahead, and shows us the joy and wonder we are about to find in the simplest things.
