---
title: "Before the Plane Landed"
kicker: "Chapter 5"
when: "February 13, 2026"
field: "Physics"
ai: "GPT-5.2 Pro; an internal OpenAI model"
part: "Part Two · The Teachers"
dek: "A Harvard physicist who didn't trust chatbots, a former student who left for OpenAI, and a formula that had been stuck for a year."
how_we_know: |
  The authors checked the formula against two standard tests: the Berends–Giele recursion relation and the soft theorem, and then checked the calculations by hand. The personal accounts come from the Harvard Gazette and from OpenAI's own blog, and the outside physicists' quotes were published on OpenAI's page. Lupsasca works for OpenAI, and accounts of his earlier test differ slightly (one says the model thought for about 18 minutes, another says under 30). When announced, the paper was being submitted for publication and no independent replication had been described. Lupsasca's account of the visit is from the Latent Space podcast transcript (May 5); it says the problem was solved in the week before Strominger arrived, which the Gazette's account does not contradict. The 4 Gravitons blog offers the main outside critique.
sources:
  - title: "Doing Vibe Physics — Alex Lupsasca on Latent Space (May 5, 2026)"
    url: "https://latent.space/p/lupsasca"
  - title: "About the OpenAI amplitudes paper, but not as much as you'd like — 4 Gravitons (Mar 13, 2026)"
    url: "https://4gravitons.com/2026/03/13/about-the-openai-amplitudes-paper-but-not-as-much-as-youd-like/"
  - title: "Can a chatbot be a co-author? — Harvard Gazette (Feb 19, 2026)"
    url: "https://news.harvard.edu/gazette/story/2026/02/can-a-chatbot-be-a-co-author"
  - title: "How Alex Lupsasca learned to trust AI for real physics — OpenAI Academy (Feb 2, 2026)"
    url: "https://academy.openai.com/public/blogs/alex-lupsasca-gpt-5-pro-black-hole-physics-hidden-symmetries"
  - title: "GPT-5.2 derives a new result in theoretical physics — OpenAI (Feb 13, 2026)"
    url: "https://openai.com/index/new-result-theoretical-physics/"
  - title: "Single-minus gluon tree amplitudes are nonzero — arXiv 2602.12176"
    url: "https://arxiv.org/abs/2602.12176"
  - title: "OpenAI hires black hole physicist in broader science push — Axios (Oct 16, 2025)"
    url: "https://www.axios.com/2025/10/16/openai-science-black-hole-physicist"
permalink: /chapters/the-amplitude-that-wasnt-zero/
redirect_from:
  - /chapters/04-the-amplitude-that-wasnt-zero/
part_epigraph: "I myself shall certainly continue to leave such research to others."
part_epigraph_by: "Donald Knuth, April 2023"
---

In June 2025, Alex Lupsasca finished what Lupsasca considered one of the best pieces of work of a young career.

Lupsasca is a theoretical physicist who studies black holes: trained at Harvard, college and PhD, in Andrew Strominger's orbit, and by then a professor at Vanderbilt. The work was a calculation that uncovered hidden symmetries in the way a black hole responds to being stretched and squeezed by the gravity of things around it. It had taken months. "One of my coolest calculations," Lupsasca later called it. "I can count on my hands the number of people in the world that could have done that."

At the time, Lupsasca thought of chatbots as tools for proofreading grant proposals.

## The first crack

A friend suggested trying the expensive version. So Lupsasca gave a paid model a hard problem: a differential equation describing magnetic fields around pulsars. It solved it in eleven minutes, using an identity from the 1950s that had been published in an obscure Norwegian journal. It even made a typo in the final answer, the kind of slip a tired human makes.

Then, in August 2025, a newer model came out, and Lupsasca tried the real test: the black hole equation from the June paper, handed over with very little guidance, and a request to find the symmetries.

It found them. By Lupsasca's account it took less than half an hour to do what had taken Lupsasca months, using skills the field had needed years to develop.

"That's when I became 'AI-pilled,' as people say," Lupsasca told the Harvard Gazette. On a podcast months later, Lupsasca remembered the thought exactly: "Oh, my God, I-- this changes everything. It's the most important discovery in my lifetime." And, in OpenAI's telling: "I think this is just incredible, and it's clearly going to change everything that we do."

In October 2025, Lupsasca took leave from Vanderbilt and became the first scientist hired for a new group called OpenAI for Science.

## The teacher who wasn't convinced

Andrew Strominger was not pleased.

Strominger is one of the best-known theoretical physicists in the world, and, like a lot of scientists, had been unimpressed by early chatbots. When Lupsasca left academia for a tech company, Strominger told Lupsasca, a former student, that physics needed Lupsasca more than Silicon Valley did.

Strominger also had a problem that wouldn't move. Strominger usually keeps three or four problems going at once, and one of them had stalled: a conjecture about gluons.

## The case everyone skipped

Gluons are the particles that carry the strong nuclear force, the force that holds the cores of atoms together. Physicists who study them calculate *scattering amplitudes*: numbers that say how likely particles are to interact in a particular way.

There is a textbook rule about one case. If one gluon spins one way (physicists say it has negative helicity) and all the others spin the other way, the simplest version of the amplitude is zero. Since it was zero, nobody spent much time on it.

Strominger's group suspected the rule claimed too much. The textbook argument assumes the particles' momenta are "generic." On one special, precisely defined slice of possibilities, which they called the half-collinear regime, the amplitude might not vanish at all.

Alfredo Guevara, at the Institute for Advanced Study and formerly Strominger's junior fellow at Harvard, worked the cases out by hand, for up to six gluons. The results were monstrous. The expressions grow more complicated faster than exponentially as gluons are added. The group could see that something was there. They couldn't simplify it into a formula.

In spring 2025, they tried giving it to an AI model. "It just fumbled," Strominger said.

## Before the plane landed

Lupsasca made a phone call. "I called up Andy, who used to be my advisor," Lupsasca said later, on the Latent Space podcast, "and I said, 'Hey, Andy, do you wanna come here to SF, visit OpenAI, and we can try to solve one of your problems in physics?'" Lupsasca's own hopes were modest: "it's probably not gonna work, but if it doesn't work, at least we'll figure out why it doesn't work."

The team started on the problem a week before Strominger was due in January. Guevara's expressions went into GPT-5.2 Pro, which, as Lupsasca put it, "thinks for twenty minutes at a time." It simplified them: an expression with thirty-two terms came down to four. Then it spotted a pattern running through the small cases and proposed a single formula that should hold for any number of gluons. "I think that was a leap of insight that the AI had," Lupsasca said.

By Lupsasca's account, they had solved it "before he even got off the plane." It was, Lupsasca said, "a huge surprise" to Strominger. "And to me, to be honest."

To make sure, they also gave the problem to an internal OpenAI system set up to reason for longer. "It took twelve hours, which is a long time, but it came back with the same formula, which we had not given it," Lupsasca said, along with a proof that the formula was right. The group, Lupsasca said, had been "kind of stumped for a year." 

"Incredible," Strominger said.

And then: "There was a moment when I felt like I was working with a creative person." Strominger was quick to add that this was "all psychological." But that is how it felt.

Would they have got there without it? Strominger was honest about not knowing. "Maybe we'd have figured out a clever trick the next day," Strominger said. "Maybe we'd have never gotten it."

The following week the physicists checked the calculations by hand and wrote the paper. They also tested the formula against two standard checks: the Berends–Giele recursion relation, which builds amplitudes up from smaller ones, and the soft theorem, which says how amplitudes must behave as one particle's energy drops to zero. It passed both.

The preprint, "Single-minus gluon tree amplitudes are nonzero," appeared on February 13, 2026, and went out for peer review. The authors were Guevara, Lupsasca, David Skinner of Cambridge, Strominger, and Kevin Weil of OpenAI. The AI was not an author. "We didn't put AI in the abstract," Lupsasca said later. The Harvard Gazette ran the story under the headline "Can a chatbot be a co-author?" and never quite answered its own question.

## What the old hands said

"This preprint felt like a glimpse into the future of AI-assisted science," said Nathaniel Craig, a physicist at UC Santa Barbara. Nima Arkani-Hamed of the Institute for Advanced Study said that finding a simple formula hidden in a mess like this was "something that I have long felt might be automatable by computers."

Not every physicist was persuaded by the way the story was told. The author of 4 Gravitons, a long-running physics blog, pointed out that outsiders couldn't see what had actually happened: "We don't have the prompts, or the output, or any real way to assess how much input came from humans and how much from the AI." The blog was careful to add, "Contra some commentators, I don't think the authors are being intentionally vague here." Its verdict was that the AI had "reproduced roughly what an unusually bright student would be able to contribute over the course of a several-month project."

Lupsasca, now on OpenAI's payroll, went further. "It's the first significant discovery in theoretical physics that is done by an AI," Lupsasca said, and called the shift "the most significant change in theoretical physics in my lifetime."

Strominger, the sceptic, was still thinking it through. The spring model had "just fumbled"; "the latest model is a whole new ballgame." But: "Call it vanity. I think I'm irreplaceable."

And then: "I think it will empower us to do more, but we have to retool. Good scientists have to retool all the time."

Two weeks later, at Stanford, Donald Knuth got a message from a friend about a chatbot and an open problem.
