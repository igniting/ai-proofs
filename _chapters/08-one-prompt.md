---
title: "One Prompt"
kicker: "Chapter 8"
when: "April 2026"
field: "Mathematics"
ai: "GPT-5.4 Pro"
part: "Part Two · Spring and Summer"
dek: "An idle Monday afternoon, a sixty-year-old problem, and the mathematician who had spent years on its neighbours. Plus a customer-service worker who found a second life."
status: formal
status_note: "Checked in Lean, then reworked by two leading experts."
how_we_know: |
  Price's proof of Erdős Problem 1196 was formally verified in Lean, and Jared Duker Lichtman and Terence Tao reworked it into a shorter human-readable argument. A paper by Barreto, Price, Lichtman, Tao and others followed in May (arXiv 2605.00301). Price's account is from Scientific American (April 24, 2026); Lichtman's history is from Quanta Magazine (2022) and Scientific American; Wouter van Doorn's story is from Quanta Magazine (August 2026).
people:
  - name: "Liam Price"
    role: "Amateur, 23"
  - name: "Kevin Barreto"
    role: "Cambridge undergraduate; Price's occasional collaborator"
  - name: "Jared Duker Lichtman"
    role: "Stanford; proved Erdős's primitive set conjecture in 2022"
  - name: "Carl Pomerance"
    role: "Dartmouth; Lichtman's undergraduate adviser"
  - name: "James Maynard"
    role: "Oxford; Lichtman's doctoral adviser"
  - name: "Terence Tao"
    role: "UCLA"
  - name: "Wouter van Doorn"
    role: "Works in customer-service support; amateur mathematician"
sources:
  - title: "An amateur just solved a 60-year-old math problem—by asking AI — Scientific American (Apr 24, 2026)"
    url: "https://www.scientificamerican.com/article/amateur-armed-with-chatgpt-vibe-maths-a-60-year-old-problem/"
  - title: "Graduate student's side project proves prime number conjecture — Quanta Magazine (June 6, 2022)"
    url: "https://www.quantamagazine.org/graduate-students-side-project-proves-prime-number-conjecture-20220606/"
  - title: "Why the Legendary Erdős Problems Are Falling to AI — Quanta Magazine (Aug 3, 2026)"
    url: "https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/"
  - title: "AI-led solutions of Erdős problems spark debate over the future of mathematics — Physics World (May 29, 2026)"
    url: "https://physicsworld.com/a/ai-led-solutions-of-erdos-problems-spark-debate-over-the-future-of-mathematics/"
  - title: "Paper on Erdős Problem 1196 — arXiv 2605.00301"
    url: "https://arxiv.org/abs/2605.00301"
  - title: "Paul Erdős — Wikipedia"
    url: "https://en.wikipedia.org/wiki/Paul_Erd%C5%91s"
---

## A student and a question

In 2018, in the last year of an undergraduate degree at Dartmouth College, Jared Duker Lichtman met a question that would not let go.

It was about *primitive sets*: collections of whole numbers in which no number divides any other. The prime numbers are the classic example, since a prime is divisible only by 1 and itself, but there are many others. The five hundred numbers from 501 to 1,000 make one, for instance, since doubling any of them overshoots 1,000. Paul Erdős, the great wandering problem-poser, had invented a way to score them, a sum that grows with the set, and had proved that no primitive set could score more than some fixed amount. Then Erdős had made a guess: the highest possible score belongs to the primes themselves, about 1.64.

"I was immediately fascinated with this question," Lichtman told Quanta Magazine.

Lichtman's adviser at Dartmouth was Carl Pomerance, a number theorist who, by one colleague's account, "came out of retirement" to work with the student. Together they pushed the best known bound down. Then Lichtman went to Oxford for a doctorate, under James Maynard, and the question came too: a "constant companion," in Quanta's phrase, for four years. In February 2022, Lichtman posted a proof that Erdős had been right. Maynard called it "a complete shock." It seemed to come "out of the blue."

There was a related question that Lichtman didn't solve. Erdős had also noticed that a primitive set's score drops when all its numbers are large, and guessed something subtler: as the numbers grow without limit, the best possible score should settle at exactly 1. Lichtman tried that one too, and, as Scientific American later put it, got stuck like everyone else before.

Lichtman kept a feeling about these problems from those years. "I had the intuition that these problems were kind of clustered together," Lichtman said, "and they had some kind of unifying feel to them."

## An idle Monday afternoon

Liam Price was 23, with no advanced mathematics training and a ChatGPT Pro subscription. The subscription had been a gift: an AI researcher had given one to Price and to Kevin Barreto, the Cambridge undergraduate Price sometimes worked with, to encourage what everyone had started calling their "vibe mathing."

One idle Monday afternoon in April 2026, Price pasted an Erdős problem into GPT-5.4 Pro. It was Problem 1196, the one about large numbers settling at 1, though Price didn't know that at the time.

"I didn't know what the problem was—I was just doing Erdős problems as I do sometimes, giving them to the AI and seeing what it can come up with," Price said. "And it came up with what looked like a right solution."

Price sent it to Barreto. Barreto could see it was something special and started telling experts. Price posted the solution on erdosproblems.com, and the experts came quickly.

## A wrong turn at move one

What stopped them wasn't just that the model had found a proof. It was *how*.

Everyone who had worked on the problem before, Terence Tao said, had started the same way. "There was kind of a standard sequence of moves that everyone who worked on the problem previously started by doing." The model didn't. It reached for a formula well known in a neighbouring area of mathematics, from the study of Markov chains in probability, that nobody had thought to apply here.

"This one is a bit different because people did look at it," Tao said, "and the humans that looked at it just collectively made a slight wrong turn at move one." Looking back, Tao added: "What's beginning to emerge is that the problem was maybe easier than expected, and it was like there was some kind of mental block."

Lichtman read the machine's output with mixed feelings about its writing and none about its idea. "The raw output of ChatGPT's proof was actually quite poor," Lichtman said. "So it required an expert to kind of sift through and actually understand what it was trying to say."

Then, on X, Lichtman paid it the highest compliment in the field. Erdős used to talk about "The Book," an imaginary volume in which God kept the most perfect proof of every theorem. "After reading the GPT5.4 proof of Erdős #1196," Lichtman wrote, "I would say this is a Book Proof of the result."

Lichtman and Tao set to work shortening the argument so that its key idea could be seen clearly. The proof was checked in Lean. In May, a paper appeared with Barreto, Price, Lichtman, Tao and others as authors.

For Lichtman, it settled something that had been only a hunch since Oxford. The years-old intuition that these problems belonged together: "this new method is really confirming that intuition."

Tao was careful not to oversell it. "It's a nice achievement," Tao said. "I think the jury is still out on the long-term significance." But Tao also said something larger: "We have discovered a new way to think about large numbers and their anatomy."

Scientific American's headline called it "vibe maths."

## The second life of Wouter van Doorn

Wouter van Doorn is not a professional mathematician either.

Van Doorn works in customer-service support, and nearly finished a master's degree at KU Leuven, in Belgium, about a decade ago. Mathematics never went away. In 2024, van Doorn took six months off work to do nothing but think about numbers. At the time, van Doorn remembered thinking: "Right now I'm still better at mathematics than an AI is." The window, van Doorn could tell, was closing.

In October 2025, van Doorn left the first comment on Erdős Problem 1102, and in early November posted real progress on it, made without any AI at all. A commenter challenged the argument. It was Terence Tao. Van Doorn explained, and Tao came back: "I see how your argument works now. Nice!"

After that, van Doorn became one of the busiest people on the site. Strangers started getting in touch with messages that began, roughly: "I have this idea. Do you want to join me thinking about this?"

"Tom probably never really realized this," van Doorn told Quanta, meaning Thomas Bloom, who built the site, "but for me it's honestly changed my life. This entire collaboration would not have been possible without Tom's website and the comments section there."

By 2026 the machines had passed van Doorn, and van Doorn said so plainly. "I don't hold a candle to current AI systems." "A lot of my recent papers should be mostly credited to AI." Van Doorn still thinks the human versions of the proofs, once rewritten, come out "simpler, more general, and easier to read."

Van Doorn compares AI to a piano-playing machine.

"I enjoy thinking about numbers, doing math, writing papers."
