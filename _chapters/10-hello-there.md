---
title: "Hello There"
kicker: "Chapter 8"
when: "July 2026"
field: "Mathematics"
ai: "Claude Fable 5"
part: "Part Two · The Ridge"
dek: "During the World Cup final, a mathematician and a model knocked over an 87-year-old conjecture, and announced it in one lowercase post."
how_we_know: |
  The post, its date and the reactions are from Melissa Lee's article for Monash University (July 23, 2026, republished from The Conversation) and from Smithsonian Magazine (July 27, 2026), which quotes New Scientist, Mashable and Fortune. Sources give both July 19 and July 20 for the post. An independent check in the Isabelle proof assistant, with Lean versions, appeared the same day. How the model found the map has not been made public. Tsimerman's move is reported by BetaKit (July 31) and The Decoder (Aug 8). Alpöge works at Anthropic. Alpöge's background and the time of the post are from Scientific American's profile (Nov 24), which was assembled from interviews with colleagues; Alpöge declined to speak to the press. Tsimerman's Ontario remarks are taken from the video's auto-generated captions. The Joy of Why conversation was recorded on July 26 at the congress in Philadelphia.
sources:
  - title: "Who is Levent Alpöge, the reclusive genius behind AI's math conquest? — Scientific American (Nov 24, 2026)"
    url: "https://www.scientificamerican.com/article/who-is-levent-alpoege-the-reclusive-genius-behind-ais-math-conquest/"
  - title: "Sometimes being first means seeing the end before anyone else — Quanta Magazine (July 23, 2026)"
    url: "https://quantamagazine.org/jacob-tsimerman-wins-2026-fields-medal-for-andre-oort-conjecture-proof-20260723"
  - title: "Interview with Jacob Tsimerman — ABC Ontario AGM (YouTube, Oct 2026)"
    url: "https://www.youtube.com/watch?v=yBEF94ZETIA"
  - title: "Live from ICM 2026: What Is Math For in the Age of AI? — The Joy of Why, Quanta Magazine (Sep 3, 2026)"
    url: "https://quantamagazine.org/live-from-icm-2026-what-is-math-for-in-the-age-of-ai-20260903"
  - title: "'hello there the jacobian conjecture is false thanx': why a tiny social media post has mathematicians rethinking AI — Melissa Lee, Monash Lens (July 23, 2026)"
    url: "https://lens.monash.edu/hello-there-the-jacobian-conjecture-is-false-thanx-why-a-tiny-social-media-post-has-mathematicians-rethinking-ai/"
  - title: "A.I. disproves a decades-old mathematical idea — Smithsonian Magazine (July 27, 2026)"
    url: "https://www.smithsonianmag.com/smart-news/ai-disproves-a-decades-old-mathematical-idea-the-biggest-conjecture-that-the-tech-has-played-a-role-in-yet-180989189/"
  - title: "Formal Verification of an Explicit Counterexample to the Jacobian Conjecture — Isabelle Archive of Formal Proofs"
    url: "https://isa-afp.org/entries/Jacobian_Counterexample.html"
  - title: "U of T professor Jacob Tsimerman, who won math's highest prize, to join OpenAI — BetaKit (July 31, 2026)"
    url: "https://betakit.com/u-of-t-professor-jacob-tsimerman-who-won-maths-highest-prize-to-join-openai/"
  - title: "Fields medalist who published a paper on AI-driven human extinction now works for OpenAI — The Decoder (Aug 8, 2026)"
    url: "https://the-decoder.com/fields-medalist-who-published-a-paper-on-ai-driven-human-extinction-now-works-for-openai/"
permalink: /chapters/hello-there/
---

Picture a machine that takes every point in space and moves it somewhere else, following a formula made only of adding and multiplying. Some machines like that can be run backwards: from where a point ended up, you can always work out where it started. Others can't, because they fold space over and send two different starting points to the same place.

There is a quick test, called the Jacobian determinant, which measures how the machine stretches or squashes space around each point. If that number never changes and is never zero, the machine never squashes anything flat. Surely, then, it can always be run backwards, by another formula of the same simple kind?

That guess is the Jacobian conjecture. A Czech mathematician, Ludwig Kraus, stated the two-dimensional version in 1884. A German mathematician, Ott-Heinrich Keller, set out the general form in 1939. In 1998, the Fields medalist Stephen Smale put it on a list of the great problems for the twenty-first century. Distinguished mathematicians had published proofs, and the proofs had turned out to contain subtle errors. It had the reputation of a problem that looked easy and wasn't. Someone on a maths forum wrote in 2017: "for all what we know, some smart undergraduate can simply write a formula."

## The World Cup final

Levent Alpöge had been, by every account, an unusually intense student. At Harvard, Alpöge's undergraduate adviser was a young number theorist named Jacob Tsimerman, who wrote in a recommendation letter: "Often it seemed as if there was no way to proceed. But Levent enjoyed the challenge too much to stop." A PhD at Princeton under the Fields medalist Manjul Bhargava followed, then a postdoc at Harvard, then, in 2024, a job at Anthropic with the title "member of technical staff." According to Scientific American, which pieced together a profile from dozens of friends and colleagues, Alpöge does not speak to the press.

That summer, Alpöge had been working on the Jacobian conjecture with Anthropic's newest model, Claude Fable 5, released only a few weeks earlier. The question had come from a friend, Akhil Mathew of the University of Chicago.

On July 19, 2026, much of the world was watching the World Cup final. At 10:19 that night, Eastern time, Alpöge posted on X. It was lowercase, a few lines long, and began:

> hello there the jacobian conjecture is false

Below it was a formula: a machine in three dimensions whose Jacobian determinant is −2 everywhere, and which nonetheless sends different starting points to the same place. It can't be run backwards. The whole counterexample fit inside a single post. Alpöge thanked "my close friend akhil for asking about it," and "my other close friend fable for working during the world cup final."

## Easy to check

A counterexample is the easiest kind of result to check. You don't need to follow anyone's reasoning. You plug in the points and see where they go. People did, by hand and by computer. The same day, an independent check appeared in Isabelle, another proof assistant, alongside versions in Lean. By the next day, someone had found an infinite family of similar examples; within days, someone else had found a geometric explanation of why they work. The conjecture was dead in every dimension above two. In two dimensions, Kraus's original question from 1884, it is still open.

How the model found it has not been made public. Nobody outside knows what Alpöge asked, how many tries it took, or what the model's working looked like.

## "A pretty big deal"

"This is a pretty big deal," Abhishek Saha of Queen Mary University of London told New Scientist. "Probably, this is the biggest conjecture that A.I. has played a significant role" in.

Others were more measured. Andrew Blumberg of Columbia University pointed out that knocking down a conjecture with a single example is a far smaller thing than proving one, and that what it mainly showed was that there are a great many polynomials, more than any person could search. To make the point, Blumberg reached for an image: "Suppose that Moses came down from the mountain with tablets."

The person who had asked the question in the first place was the most unsettled. Akhil Mathew told Fortune that the shift was "very rapid and very unsettling … especially for junior mathematicians." And about the counterexample itself, Mathew said: "One can check out that it's correct, but it would be nice to be able to tell a story."

The tone landed too. Melissa Lee, of Monash University, wrote that the result had come in "a very casual announcement on X," and headlined the piece with the post's own words: "hello there the jacobian conjecture is false thanx." Seven weeks earlier, more than fifteen hundred people had signed the Leiden Declaration, which warned, among other things, against announcing results before the community could evaluate them.

## The medal

Four days later, at the International Congress of Mathematicians in Philadelphia, Jacob Tsimerman of the University of Toronto, Alpöge's old undergraduate adviser, was awarded the Fields Medal, for work that included helping to prove the André–Oort conjecture. Tsimerman, 38, was one of the nine authors who had checked OpenAI's unit-distance construction in May, calling it "a really impressive piece of work."

"I walked in the IAS woods for a while to work off some residual nervous energy and take it in," Tsimerman told Quanta Magazine, of the day the news came. "It was nice."

At the press conference after the ceremony, Tsimerman announced a move to OpenAI, to work on AI safety. "I think AI will be better than mathematicians at doing math within two years," Tsimerman told Quanta. Tsimerman had stopped taking graduate students: "I don't know what to do with a grad student in math who's not very AI motivated." And on safety: "The risks are super high, the stakes are super high, so we need a very high level of assurance." The year before, Tsimerman had co-written a paper about what it called potential "omnicidal" futures, in which AI might lead to the deaths of most or all of humanity. The best place to work on that, Tsimerman had concluded, was inside a lab building the machines. Reports said Tsimerman was convinced AI would soon outdo human mathematicians at research.

"It's like hiring Lionel Messi as project manager," the machine-learning professor Luca Ambrogioni wrote. Peter Woit, at Columbia, saw something else: "if you're the competitive sort … it's not just that AI agents may beat you, it's that the game is now being played very differently."

Months later, speaking at an event in Ontario, Tsimerman explained the move in plain words. With AI, Tsimerman said, "we're just running evolution on hyper speed." The plan was to use mathematics "to gain some measure of control and understanding."

## What is mathematics for?

Three days after the medals, at the same congress, Quanta Magazine's podcast *The Joy of Why* recorded a live conversation with a question for a title: what is math for in the age of AI?

Akshay Venkatesh, a Fields medalist at the Institute for Advanced Study, wanted to "question the assumption that proof is the central activity." "I'm trying to tell a story," Venkatesh said. Alex Kontorovich of Rutgers put the difference this way: "The first time a model answers a question, it's exciting. A milestone is reached. The first time a student answers a question, it's exciting for a different reason, because they've learned how to think."

Ravi Vakil of Stanford, the president of the American Mathematical Society, was the most candid. "I'm worried about younger mathematicians, I think," Vakil said. "We're in a period of great transition, and the error bars are huge, and I make no guarantees for the future."

The newest Fields medalist was leaving mathematics, at least for a while, to work on keeping the machines safe. Alpöge, meanwhile, had other work on the go: a quiet collaboration with a mathematician in New York, about how fluids can blow up.
