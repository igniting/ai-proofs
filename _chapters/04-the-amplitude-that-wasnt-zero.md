---
title: "The Amplitude That Wasn't Zero"
kicker: "Chapter 4"
when: "February 13, 2026"
field: "Physics"
ai: "GPT-5.2 Pro; an internal OpenAI model"
part: "Part One · Winter"
dek: "A Harvard physicist who didn't trust chatbots, a former student who left for OpenAI, and a formula that had been stuck for a year."
status: claimed
status_note: "Preprint checked by its authors; two authors work at OpenAI."
how_we_know: |
  The authors checked the formula against two standard tests: the Berends–Giele recursion relation and the soft theorem, and then checked the calculations by hand. The personal accounts come from the Harvard Gazette and from OpenAI's own blog, and the outside physicists' quotes were published on OpenAI's page. Lupsasca works for OpenAI, and accounts of his earlier test differ slightly (one says the model thought for about 18 minutes, another says under 30). When announced, the paper was being submitted for publication and no independent replication had been described.
people:
  - name: "Andrew Strominger"
    role: "Harvard University"
  - name: "Alex Lupsasca"
    role: "Vanderbilt University (on leave) and OpenAI; Strominger's former student"
  - name: "Alfredo Guevara"
    role: "Institute for Advanced Study; Strominger's former junior fellow"
  - name: "David Skinner"
    role: "University of Cambridge"
  - name: "Nathaniel Craig"
    role: "UC Santa Barbara (outside comment)"
  - name: "Nima Arkani-Hamed"
    role: "Institute for Advanced Study (outside comment)"
sources:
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
---

In June 2025, Alex Lupsasca finished what Lupsasca considered one of the best pieces of work of a young career.

Lupsasca is a theoretical physicist who studies black holes: trained at Harvard, college and PhD, in Andrew Strominger's orbit, and by then a professor at Vanderbilt. The work was a calculation that uncovered hidden symmetries in the way a black hole responds to being stretched and squeezed by the gravity of things around it. It had taken months. "One of my coolest calculations," Lupsasca later called it. "I can count on my hands the number of people in the world that could have done that."

At the time, Lupsasca thought of chatbots as tools for proofreading grant proposals.

## The first crack

A friend suggested trying the expensive version. So Lupsasca gave a paid model a hard problem: a differential equation describing magnetic fields around pulsars. It solved it in eleven minutes, using an identity from the 1950s that had been published in an obscure Norwegian journal. It even made a typo in the final answer, the kind of slip a tired human makes.

Then, in August 2025, a newer model came out, and Lupsasca tried the real test: the black hole equation from the June paper, handed over with very little guidance, and a request to find the symmetries.

It found them. By Lupsasca's account it took less than half an hour to do what had taken Lupsasca months, using skills the field had needed years to develop.

"That's when I became 'AI-pilled,' as people say," Lupsasca told the Harvard Gazette. And, in OpenAI's telling: "I think this is just incredible, and it's clearly going to change everything that we do."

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

## January 2026

That month, Strominger finally agreed to visit OpenAI and pose the problem to the newest systems. By the Gazette's account, the visit delivered much more than Strominger expected.

This time, GPT-5.2 Pro took Guevara's tangled expressions, simplified them, spotted a pattern running through the small cases, and proposed a single formula that should hold for any number of gluons. Then an internal OpenAI system, set up to reason for longer, worked on the problem for about twelve hours. It arrived at the same formula and produced a proof that it was correct.

"Incredible," Strominger said.

And then, the line that sticks: "There was a moment when I felt like I was working with a creative person." Strominger was quick to add that this was "all psychological." But that is how it felt.

Would they have got there without it? Strominger was honest about not knowing. "Maybe we'd have figured out a clever trick the next day," Strominger said. "Maybe we'd have never gotten it."

The following week the physicists checked the calculations by hand and wrote the paper. They also tested the formula against two standard checks: the Berends–Giele recursion relation, which builds amplitudes up from smaller ones, and the soft theorem, which says how amplitudes must behave as one particle's energy drops to zero. It passed both.

The preprint, "Single-minus gluon tree amplitudes are nonzero," appeared on February 13, 2026, and went out for peer review. The authors were Guevara, Lupsasca, David Skinner of Cambridge, Strominger, and Kevin Weil of OpenAI. The AI was not an author. The Harvard Gazette ran the story under the headline "Can a chatbot be a co-author?" and never quite answered its own question.

## What the old hands said

"This preprint felt like a glimpse into the future of AI-assisted science," said Nathaniel Craig, a physicist at UC Santa Barbara. Nima Arkani-Hamed of the Institute for Advanced Study said that finding a simple formula hidden in a mess like this was "something that I have long felt might be automatable by computers."

Lupsasca, now on OpenAI's payroll, went further. "It's the first significant discovery in theoretical physics that is done by an AI," Lupsasca said, and called the shift "the most significant change in theoretical physics in my lifetime."

Strominger, the sceptic, was still thinking it through. The spring model had "just fumbled"; "the latest model is a whole new ballgame." But: "Call it vanity. I think I'm irreplaceable."

And then: "I think it will empower us to do more, but we have to retool. Good scientists have to retool all the time."
