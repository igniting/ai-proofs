---
title: "The Grid Was Not the Best"
kicker: "Chapter 7"
when: "May to June 2026"
field: "Mathematics"
ai: "An internal OpenAI model"
part: "Part Two · The Ridge"
dek: "An eighty-year-old guess about dots on paper falls to an AI, and mathematicians call it beautiful, and worry."
how_we_know: |
  Nine mathematicians, including Noga Alon, Tim Gowers and Melanie Matchett Wood, published "a short, digested, human-verified version" of the AI's construction the same day (arXiv 2605.20695). Humans built on it within weeks. The companion paper notes the proof was "expositionally refined through human interactions with Codex." Reactions are from the companion paper, Science News (June 8, 2026), IFLScience (July 15, 2026) and Quanta Magazine; the "50 percent of trials" figure is Science News's paraphrase of OpenAI, which has not released the underlying data. Tsimerman's May post on X is as quoted by Quanta Magazine.
sources:
  - title: "How a reasoning model cracked an 80-year-old math problem — The OpenAI Podcast, Ep. 20 (June 4, 2026)"
    url: "https://shows.acast.com/openai-podcast/episodes/how-a-reasoning-model-cracked-an-80-year-old-math-problem-ep"
  - title: "Sometimes being first means seeing the end before anyone else — Quanta Magazine (July 23, 2026)"
    url: "https://quantamagazine.org/jacob-tsimerman-wins-2026-fields-medal-for-andre-oort-conjecture-proof-20260723"
  - title: "An OpenAI model disproves a central conjecture in discrete geometry — OpenAI (May 20, 2026)"
    url: "https://openai.com/index/model-disproves-discrete-geometry-conjecture/"
  - title: "Remarks on the disproof of the unit distance conjecture — arXiv 2605.20695"
    url: "https://arxiv.org/abs/2605.20695"
  - title: "AI cracked an Erdős math problem. Now experts want guardrails — Science News (June 8, 2026)"
    url: "https://www.sciencenews.org/article/ai-guardrails-erdos-math-problem"
  - title: "AI solved a math problem that had stumped the world for 80 years. Not everyone is happy about that — IFLScience (July 15, 2026)"
    url: "https://www.iflscience.com/ai-solved-a-math-problem-that-had-stumped-the-world-for-80-years-not-everyone-is-happy-about-that-84102"
  - title: "Why the Legendary Erdős Problems Are Falling to AI — Quanta Magazine (Aug 3, 2026)"
    url: "https://www.quantamagazine.org/why-the-legendary-erdos-problems-are-falling-to-ai-20260803/"
permalink: /chapters/the-grid-was-not-the-best/
redirect_from:
  - /chapters/09-the-grid-was-not-the-best/
part_epigraph: "One can check out that it's correct, but it would be nice to be able to tell a story."
part_epigraph_by: "Akhil Mathew, July 2026"
---

In 1946, Paul Erdős asked a question simple enough to explain to a child.

Put a lot of dots on a sheet of paper. How many pairs of dots can be exactly one centimetre apart?

A square grid does surprisingly well, if you choose its spacing cleverly, and Erdős guessed that you couldn't do much better than that. Give or take a little, the grid was as good as it gets. For eighty years, nobody found an arrangement that beat it by more than a sliver.

## May 20

On May 20, 2026, OpenAI announced that an internal model had proved Erdős wrong.

It had built a family of dot arrangements with far more one-centimetre pairs than any grid can manage. As the number of dots grows, the advantage keeps growing, by a factor that is a fixed power of the number of dots. The model hadn't been trained specially for mathematics, and, according to Sébastien Bubeck of OpenAI, nobody had steered it: "we didn't guide the model in any particular way."

The construction came from somewhere nobody expected. Instead of fiddling with grids on a flat page, it built a complicated grid in a space of many dimensions, using deep tools from algebraic number theory, and then projected it down onto the plane, the way a sculpture casts a shadow. Very few people know both the geometry of dots and that kind of number theory well. That, Noga Alon of Princeton said, is part of why humans hadn't found it.

The same day, nine mathematicians posted a companion paper giving "a short, digested, human-verified version" of the argument. They included Alon, Tim Gowers, Melanie Matchett Wood, Daniel Litt, Will Sawin and Jacob Tsimerman, and among them were some of the most respected names in the field.

## "Exciting in itself"

For years, mathematicians had been describing AI results as *leading indicators*: not very interesting on their own, but signs of things to come. Litt had been one of the careful voices. Now Litt wrote: "This is the first example of a result produced autonomously by an AI that I find exciting in itself, as opposed to as a leading indicator."

Gowers said there was "no doubt that the solution to the unit-distance problem is a milestone in AI mathematics," and that a human-written version would have been recommended for the *Annals of Mathematics*, perhaps the most prestigious journal there is, without hesitation. Tsimerman called it "a really impressive piece of work," and, a little ruefully, "definitely an intimidating construction." Alon went furthest: "This is [...] the most spectacular single result. It's really changing the way mathematical research looks."

Wood, at Harvard, chose a different word. "It's a beautiful piece of mathematics that has been discovered," Wood told Science News. A breakthrough for mathematics, Wood said: tools from algebra and number theory brought to bear on geometry. Whether it was a breakthrough for AI was less clear.

Thomas Bloom, who runs the Erdős problems website, had a characteristically precise reaction. In the companion paper Bloom described the construction as "a natural, albeit highly non-trivial, generalisation of the original lattice-based construction of Erdős." A *proof* that the grid was the best, Bloom wrote, would have been "truly incredible," because it would have needed genuine creative insight. Finding a counterexample was a different kind of thing.

Bubeck agreed, in a way. "This proof isn't exactly the spark of genius that we see sometimes in mathematics," Bubeck said.

Tsimerman, one of the nine who had checked it, posted on X that month about something else the result had brought into view. "There are many people whose primary enjoyment of math comes through problem solving in one of its incarnations," Tsimerman wrote. "If that disappears, that is not a trivial issue and many of them might not want to do it anymore."

## Fifty percent

Some of the details made people uneasy.

In June, three of the OpenAI researchers behind the result, Alexander Wei, Hongxun Wu and Lijie Chen, went on the company's podcast to walk through, in OpenAI's words, "the moment the result started looking real." According to Science News, OpenAI's team ran the same prompt through the model several times and got the correct solution about half the time. OpenAI hadn't released the data behind that, or how long the model had spent thinking. And Wood raised a question that mathematicians care about deeply: who gets credit for the ideas? A human mathematician cites the work that inspired them. "LLMs have read ALL the papers," Wood said. How could a model say where its idea had come from?

Thomas Chen, at the University of Texas at Austin, put the discomfort plainly. "Involving a black box into the work stream of rigorous mathematics is something that has never happened before," Chen said. "The AI models are out there, people can use them, and they seem to perform very well. But the creators of these models don't actually really know, or seem to know, why." Chen still thought there was a place for AI in research mathematics.

Bloom worried about something more practical: the people posting hundreds of pages of AI-generated mathematics online. "It could be right. It could be nonsense. Who's going to be able to check this?"

On June 2, a statement called the Leiden Declaration on Artificial Intelligence and Mathematics was posted online, warning that uncritical adoption of AI could threaten the values that make mathematics work: clarity, transparency, careful evaluation, autonomy. Within a few days it had more than 1,500 signatures. By mid-July it had more than 3,000.

Meanwhile the mathematics kept moving. The AI's proof had shown that *some* gain over the grid was possible without saying how big, and Sawin quickly made it explicit. Bloom and three colleagues used related techniques to disprove a version of another famous guess, the sum-product conjecture. Within weeks, people were building on the machine's idea.
