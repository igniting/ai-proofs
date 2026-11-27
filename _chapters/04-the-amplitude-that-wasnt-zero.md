---
title: "The Amplitude That Wasn't Zero"
kicker: "Chapter 4"
when: "February 13, 2026"
field: "Physics"
ai: "GPT-5.2 Pro; an internal OpenAI model"
part: "Part One · Winter"
dek: "Four physicists, a textbook rule with a loophole, and a formula a model guessed from six worked examples."
status: claimed
status_note: "Preprint checked by its authors; two authors work at OpenAI."
how_we_know: |
  The authors checked the formula against two standard tests: the Berends–Giele recursion relation and the soft theorem. Almost everything else here comes from OpenAI's own announcement, which also published the outside physicists' quotes. When it was announced, the paper was being submitted for publication and no independent replication had been described.
people:
  - name: "Alfredo Guevara"
    role: "Institute for Advanced Study"
  - name: "Alex Lupsasca"
    role: "Vanderbilt University and OpenAI"
  - name: "David Skinner"
    role: "University of Cambridge"
  - name: "Andrew Strominger"
    role: "Harvard University"
  - name: "Nathaniel Craig"
    role: "UC Santa Barbara (outside comment)"
  - name: "Nima Arkani-Hamed"
    role: "Institute for Advanced Study (outside comment)"
sources:
  - title: "GPT-5.2 derives a new result in theoretical physics — OpenAI"
    url: "https://openai.com/index/new-result-theoretical-physics/"
  - title: "Single-minus gluon tree amplitudes are nonzero — arXiv 2602.12176"
    url: "https://arxiv.org/abs/2602.12176"
---

Gluons are the particles that carry the strong nuclear force, the force that holds the cores of atoms together. Physicists who study them calculate things called scattering amplitudes: numbers that say how likely particles are to interact in a particular way.

There is a textbook rule about one case. If one gluon spins one way (physicists say it has negative helicity) and all the others spin the other way, the simplest version of the amplitude is zero. Since it was zero, nobody spent much time on it.

Alfredo Guevara of the Institute for Advanced Study, Alex Lupsasca of Vanderbilt University and OpenAI, David Skinner of the University of Cambridge and Andrew Strominger of Harvard suspected the rule claimed too much. The textbook argument assumes the particles' momenta are "generic." On one special, precisely defined slice of possibilities, which they called the half-collinear regime, the amplitude might not vanish at all.

They worked out the cases by hand, for up to six gluons. The expressions were ugly, and they got uglier fast: their complexity grows faster than exponentially as gluons are added.

Then GPT-5.2 Pro got involved. The model simplified the hand-derived expressions, spotted a pattern running through the small cases, and proposed a formula that should hold for any number of gluons. Separately, an internal OpenAI system set up to reason for longer spent about twelve hours on the problem, arrived at the same formula, and produced a proof of it. The authors then checked the formula against two standard tests: the Berends–Giele recursion relation, which builds amplitudes up from smaller ones, and the soft theorem, which says how amplitudes must behave as one particle's energy goes to zero.

The preprint, "Single-minus gluon tree amplitudes are nonzero," appeared on February 13, 2026.

"This preprint felt like a glimpse into the future of AI-assisted science," said Nathaniel Craig, a physicist at UC Santa Barbara. Nima Arkani-Hamed of the Institute for Advanced Study said that finding a simple formula in a mess like this was "something that I have long felt might be automatable by computers."

## The honest caveat

Nearly everything above comes from OpenAI's announcement. Two of the paper's authors, Lupsasca and Kevin Weil, are at OpenAI, and the outside quotes were published on OpenAI's own page. That doesn't make the result wrong. It means this is a strong claim from interested parties, checked so far mainly by the people who made it.

What's worth noticing is the kind of step the model took. Guessing a general formula from a handful of worked examples is one of the oldest moves in physics. It has always taken a particular kind of person with a particular kind of patience. In February 2026, a machine took that step too.
