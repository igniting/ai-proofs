---
title: "Bleach Is Antibacterial. So Is Fire."
kicker: "Chapter 7"
when: "April 23, 2026"
field: "Medicine"
ai: "SyntheMol-RL, the lab's own model"
part: "Part Two · Spring and Summer"
dek: "A lab in Ontario asked a model to search 46 billion molecules for one that kills a superbug and could actually become a drug."
status: early
status_note: "Peer-reviewed, but tested only on the skin of mice so far."
how_we_know: |
  The work was published in *Molecular Systems Biology* (DOI 10.1038/s44320-026-00206-9), with Kyle Swanson as first author and collaborators at Stanford. Synthecin worked in mice as a cream on drug-resistant wound infections. It has not been tested inside the body or in people, and how it kills bacteria is not yet known.
people:
  - name: "Jon Stokes"
    role: "McMaster University; runs the lab"
  - name: "Gary Liu"
    role: "Graduate student; lead developer of SyntheMol-RL"
  - name: "Denise Catacutan"
    role: "Graduate student; led the lab experiments"
sources:
  - title: "AI model designs new antibiotic for staph infections after exploring 46 billion compounds — Phys.org / McMaster University"
    url: "https://phys.org/news/2026-04-ai-antibiotic-staph-infections-exploring.html"
  - title: "AI model rapidly designs new antibiotic to fight resistant bacteria — News-Medical"
    url: "https://www.news-medical.net/news/20260423/AI-model-rapidly-designs-new-antibiotic-to-fight-resistant-bacteria.aspx"
  - title: "SyntheMol-RL — Molecular Systems Biology"
    url: "https://doi.org/10.1038/s44320-026-00206-9"
---

Killing bacteria is easy. "Bleach is antibacterial—so is fire," says Jon Stokes, who runs a lab at McMaster University in Hamilton, Ontario. The hard part is finding a molecule that kills bacteria, doesn't harm the patient, can actually be made, and dissolves in the body so it can get to where it's needed.

Those goals pull against each other. "There is a lot of conflict between compounds that are antibacterial and compounds that are water soluble," says Gary Liu, a graduate student in the lab and the lead developer of the model they built, SyntheMol-RL.

The model doesn't invent molecules from nothing. It assembles them from about 150,000 chemical building blocks using 50 known reactions, so anything it proposes can, in principle, be made in a real lab. That still leaves up to 46 billion possible compounds. A large laboratory screen tests around a million. The model, trained with reinforcement learning, was built to weigh killing power and solubility together, rather than one after the other.

From a batch of 79 molecules the model proposed, the team picked one to take forward. They called it synthecin.

Denise Catacutan, another graduate student in the lab, led the experiments. The team made synthecin into a cream and tested it on mice with wound infections caused by drug-resistant *Staphylococcus aureus*, the "staph" behind many hospital infections. "Synthecin was highly effective at controlling the infection," Catacutan said. "It worked extremely well as a topical drug."

The paper, written with collaborators at Stanford, came out in *Molecular Systems Biology* in April 2026.

## What isn't known yet

The team doesn't yet know how synthecin kills bacteria. That matters a great deal: the mechanism is central to whether a drug is safe and whether it could ever reach a clinic. It has only been tested on the skin of mice, not inside the body and not in people. The lab is working on the mechanism, and on a better version of the model.

This is what discovery in medicine looks like. The model proposes. Then people spend years at the bench finding out whether the proposal deserves to live. The machine saved a search through billions of options. It didn't save the mouse studies, and it won't save the clinical trials.

Stokes's bigger point is that nothing about the model is specific to bacteria. It is "disease agnostic," Stokes says, and "could just as easily generate novel drug candidates for diabetes or cancer or other indications."
