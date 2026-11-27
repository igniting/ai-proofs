---
title: "Bleach Is Antibacterial. So Is Fire."
kicker: "Chapter 7"
when: "April 23, 2026"
field: "Medicine"
ai: "SyntheMol-RL, the lab's own model"
part: "Part Two · Spring and Summer"
dek: "Drug-resistant infections are on track to kill tens of millions. A lab in Ontario asked a model to search 46 billion molecules for one that could actually become a drug."
status: early
status_note: "Peer-reviewed, but tested only on the skin of mice so far."
how_we_know: |
  The work was published in *Molecular Systems Biology* (DOI 10.1038/s44320-026-00206-9), with Kyle Swanson as first author and collaborators at Stanford, and chosen for the cover of the June issue. Synthecin worked in mice as a cream on drug-resistant wound infections. It has not been tested inside the body or in people, and how it kills bacteria is not yet known. The wider context and quotes on antibiotic economics come from a Nature news feature reprinted by MIT's Jameel Clinic (June 2026) and from The Scientist.
people:
  - name: "Jon Stokes"
    role: "McMaster University; runs the lab"
  - name: "Gary Liu"
    role: "Graduate student; lead developer of SyntheMol-RL"
  - name: "Denise Catacutan"
    role: "Graduate student; led the lab experiments"
  - name: "Autumn Arnold"
    role: "PhD student in the Stokes lab"
  - name: "Jim Collins"
    role: "MIT; pioneer of AI antibiotic discovery"
  - name: "Regina Barzilay"
    role: "MIT computer scientist"
sources:
  - title: "McMaster news release via EurekAlert (Apr 23, 2026)"
    url: "https://www.eurekalert.org/news-releases/1125168"
  - title: "AI model designs new antibiotic for staph infections after exploring 46 billion compounds — Phys.org"
    url: "https://phys.org/news/2026-04-ai-antibiotic-staph-infections-exploring.html"
  - title: "AI model rapidly designs new antibiotic to fight resistant bacteria — News-Medical"
    url: "https://www.news-medical.net/news/20260423/AI-model-rapidly-designs-new-antibiotic-to-fight-resistant-bacteria.aspx"
  - title: "SyntheMol-RL — Molecular Systems Biology"
    url: "https://doi.org/10.1038/s44320-026-00206-9"
  - title: "AI is taking on antibiotic resistance. Here's how — Nature news, reprinted by MIT Jameel Clinic (June 2026)"
    url: "https://jclinic.mit.edu/ai-is-taking-on-antibiotic-resistance-heres-how/"
  - title: "Harnessing the power of AI to design novel antibiotics — The Scientist"
    url: "https://the-scientist.com/harnessing-the-power-of-ai-to-design-novel-antibiotics-71974"
  - title: "Halicin — Wikipedia"
    url: "https://en.wikipedia.org/wiki/Halicin"
---

## The slow emergency

Some emergencies are loud. This one is quiet, and it's been getting worse for decades.

Bacteria evolve. Every time an antibiotic is used, the bacteria that happen to survive it pass on their resistance. Over time, drugs that once cured an infection in days stop working. A Nature news feature in June 2026 put the stakes starkly: drug-resistant infections could kill at least 39 million people by 2050.

You'd expect a rush of new antibiotics to meet that. There isn't one. Jon Stokes, a scientist at McMaster University in Hamilton, Ontario, describes the situation without softening it: "We have a super lean antibiotic pipeline now that is being populated [mostly] by analogs of existing drug classes." In other words, most of what's coming is variations on old drugs, which bacteria have already learned to fight.

The reason is money. Antibiotics are expensive to develop and rarely profitable: you take them for a week and stop, and the best new ones are held in reserve so resistance doesn't build. So drug companies have mostly walked away. "There isn't a lot of financial motivation or financial resources to be screening massive libraries," says Autumn Arnold, a PhD student in Stokes's lab.

Regina Barzilay, a computer scientist at MIT who has worked on AI for drug discovery, summed it up: "The problem that we have today is we still don't really have a new antibiotic."

## A lab that had done this before

Stokes's AI work began at MIT, in the lab of the bioengineer Jim Collins. There, in 2020, the team trained a model on a few thousand molecules and their effects on bacteria, then used it to screen millions more. It flagged a compound originally studied as a diabetes drug that turned out to kill several dangerous, drug-resistant bacteria. They named it halicin, after HAL 9000, the computer in *2001: A Space Odyssey*. In 2023, Stokes's own lab at McMaster used a similar approach to find abaucin, a compound aimed at one of the most feared hospital bacteria.

Both were found by *searching* existing libraries of molecules. The next step was harder: getting a model to *design* new ones. That's where things kept going wrong. Generative models are good at proposing molecules that look promising on a computer screen. Collins has noted that many of them turn out to be "too unstable, too expensive or simply chemically impossible" to make.

Stokes is unsentimental about this. "I don't care about inventing fancy models that look cool in a computer," Stokes has said. The point is a drug.

## Bleach and fire

The deeper problem is that killing bacteria isn't the hard part.

"It doesn't matter if you find a new chemical that's antibacterial in the lab if it can't dissolve inside the body," Stokes says. "Bleach is antibacterial—so is fire." A useful drug has to kill the bacteria, leave the patient alone, be possible to make, and dissolve well enough to get where it's needed. Those goals pull against each other. "There is a lot of conflict between compounds that are antibacterial and compounds that are water soluble," says Gary Liu, a graduate student in the lab and the lead developer of the model they built.

They called it SyntheMol-RL. It doesn't invent molecules from nothing. It assembles them from about 150,000 chemical building blocks, using 50 well-understood chemical reactions, so anything it proposes can, in principle, be made in a real lab. "SyntheMol-RL configures those fragments in different ways, faster than humans ever could," Stokes says. The space of possible combinations reaches up to 46 billion compounds. A large laboratory screen tests around a million.

The model was trained with reinforcement learning, a method that rewards it for getting closer to a goal, and the goal included solubility from the start, rather than checking it afterwards. It had to find molecules that kill and dissolve, together.

## Synthecin

From a batch of 79 molecules the model proposed, the team picked one to take forward. They named it synthecin.

Denise Catacutan, another graduate student in the lab, led the experiments that would decide whether it was any good. The team turned synthecin into a cream and tested it on mice with wound infections caused by drug-resistant *Staphylococcus aureus*, the "staph" behind many hospital infections, including the much-feared MRSA.

It worked. "Synthecin was highly effective at controlling the infection," Catacutan said. "It worked extremely well as a topical drug, and also shows early promise as something that could be applied or optimized for systemic use in the future."

The paper, written with collaborators at Stanford, was published in *Molecular Systems Biology* on April 23, 2026, and chosen for the cover of the journal's June issue.

## The valley

The team doesn't yet know how synthecin kills bacteria. That matters enormously: a drug's mechanism is central to whether it's safe and whether it can ever reach a clinic. It has only been tested on the skin of mice, not inside the body, and not in people. The lab is already working on the mechanism, and on a better version of the model, which Stokes expected later in the year. They built it to be "disease agnostic," Stokes says: it "could just as easily generate novel drug candidates for diabetes or cancer or other indications."

Between synthecin and a pharmacy shelf lies what drug developers call the valley of death: years of safety testing, clinical trials and funding gaps, in which most promising compounds quietly die. That is where synthecin stands: a cream that cleared a superbug from the skin of mice, designed by a model that had looked at 46 billion possibilities and picked 79.
