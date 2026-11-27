---
title: "Two and a Half Days"
kicker: "Chapter 2"
when: "January 27, 2026"
field: "Astronomy"
ai: "AnomalyMatch, ESA's own neural network"
part: "Part One · Winter"
dek: "Thirty-five years of Hubble pictures, a neural network trained to notice the strange, and two astronomers who looked at every one of its favourites."
status: reviewed
status_note: "Published in Astronomy & Astrophysics; every top candidate inspected by hand."
how_we_know: |
  The study was peer-reviewed and published in *Astronomy & Astrophysics* (O'Ryan & Gómez, A&A 704, A227). The network only ranked candidates; the two researchers inspected the top-ranked ones themselves. ESA's release gives the total both as "nearly 1400" and "more than 1300" true anomalies: the network's shortlist held nearly 1,400 objects, and about 1,300 of them survived human review. The category counts (417 mergers, 86 lens candidates, 35 jellyfish galaxies) are as reported by Universe Today from the paper.
people:
  - name: "David O'Ryan"
    role: "ESA, European Space Astronomy Centre; lead author"
  - name: "Pablo Gómez"
    role: "ESA, European Space Astronomy Centre; co-author"
  - name: "Hanny van Arkel"
    role: "Dutch schoolteacher and Galaxy Zoo volunteer (2007)"
sources:
  - title: "Researchers discover hundreds of cosmic anomalies with help from AI — ESA/Hubble heic2603"
    url: "https://esahubble.org/news/heic2603/"
  - title: "AI unlocks hundreds of cosmic anomalies in Hubble archive — NASA"
    url: "https://science.nasa.gov/missions/hubble/ai-unlocks-hundreds-of-cosmic-anomalies-in-hubble-archive"
  - title: "Researchers use AI to find astronomical anomalies buried in archives — Universe Today"
    url: "https://universetoday.com/articles/researchers-use-ai-to-find-astronomical-anomalies-buried-in-archives"
  - title: "AI finds hundreds of never-before-seen 'cosmic anomalies' in old Hubble images — Space.com"
    url: "https://www.space.com/astronomy/hubble-space-telescope/ai-finds-hundreds-of-never-before-seen-cosmic-anomalies-in-old-hubble-telescope-images"
  - title: "Identifying Astrophysical Anomalies in 99.6 Million Source Cutouts from the Hubble Legacy Archive Using AnomalyMatch — arXiv 2505.03508"
    url: "https://arxiv.org/abs/2505.03508"
  - title: "Hanny's Voorwerp — Wikipedia"
    url: "https://en.wikipedia.org/wiki/Hanny%27s_Voorwerp"
---

The Hubble Space Telescope went up on 24 April 1990, folded into the cargo bay of the space shuttle *Discovery*. In the thirty-five years since, it has taken pictures for thousands of astronomers, each with a question of their own. How far away is this galaxy? How old is that cluster of stars? What is this exploding star doing? When the question is answered, the picture goes into the archive.

The archive is vast. The Hubble Legacy Archive alone contains close to a hundred million separate sources: smudges of light that might be a star, a galaxy, a cosmic ray striking the detector, or something nobody has a name for. Every one of them was photographed for a reason. Almost none of them was ever examined closely by a person, because nobody has time to look at a hundred million things.

"Archival observations from the Hubble Space Telescope now stretch back 35 years, providing a treasure trove of data in which astrophysical anomalies might be found," says David O'Ryan, an astronomer at the European Space Agency.

Nobody knew what was in the drawer.

## How strange things used to be found

For most of astronomy's history, oddities were found by eye, and often by luck.

In 2007, a Dutch schoolteacher named Hanny van Arkel was volunteering for Galaxy Zoo, a project that invited members of the public to sort galaxies by shape from survey images. Next to a galaxy called IC 2497, van Arkel noticed a strange glowing blob that didn't look like anything in the instructions. It turned out to be a vast cloud of gas lit up by light from a nearby galaxy. It is still known as Hanny's Voorwerp, Dutch for "Hanny's object."

A curious person had looked at a picture and thought, *that's odd*. But nobody can look at a hundred million pictures, not a crowd of volunteers, and certainly not two astronomers.

## Teaching a machine what "odd" looks like

O'Ryan and Pablo Gómez both work at ESA's European Space Astronomy Centre, outside Madrid. Together they built a neural network they called AnomalyMatch.

Its job was not to recognise one particular kind of object. It was to learn the difference between ordinary and strange. It was trained to pick out rare things like jellyfish galaxies (galaxies ploughing through hot gas that strips material from them, leaving trailing "tentacles" of newborn stars) and gravitational arcs, where the gravity of a nearer galaxy bends the light of a more distant one into a smear or a ring. The team used what they called semi-supervised methods: ways of training that need only a little human labelling, because nobody has a labelled catalogue of a hundred million Hubble sources to learn from.

In an earlier paper, the team set out their goal in an engineer's plain language: AnomalyMatch "is tailored for large-scale applications, efficiently processing predictions for ≈100 million images within three days on a single GPU."

Then they did exactly that. They pointed it at 99.6 million image cutouts from the Hubble Legacy Archive. The search took about two and a half days. It was the first systematic search of the whole archive for astrophysical anomalies.

## Then the humans looked

The network's output was a ranking: *these are the sources most likely to be unusual*. Its shortlist held nearly 1,400 objects.

Then O'Ryan and Gómez went through that shortlist by hand. ESA's announcement explained why in four words: the process "still requires an expert eye." Every candidate had to have its boring explanations ruled out: a trick of the camera, a familiar object from an unfamiliar angle, two ordinary things lined up by chance.

They confirmed about 1,300 as true anomalies. More than 800 had never been described anywhere in the scientific literature.

## What was in the drawer

The list reads like a field guide to the weird.

The biggest group, 417 objects, were galaxies merging or interacting: pairs and groups caught in slow-motion collisions, pulled into strange shapes with long tails of stars and gas. There were 86 potential new gravitational lenses. There were 35 jellyfish galaxies. There were galaxies studded with huge clumps of newborn stars, ring galaxies, galaxies with jets. Much closer to home, inside our own Milky Way, there were planet-forming discs seen edge-on, which NASA's release described as looking like hamburgers.

And then there were the ones that fit nowhere. Several dozen objects defied every existing classification. One is a galaxy with a compact, swirling core and an open lobe on each side, a little like a bow tie. Nobody yet knows what kind of galaxy it is, or whether a collision made it that way.

"Finding so many anomalous objects in Hubble data, where you might expect many to have already been found, is a great result," Gómez said. "This is a powerful demonstration of how AI can enhance the scientific return of archival datasets."

The paper went through peer review and was published in *Astronomy & Astrophysics*.

The drawer is about to get much bigger. The Vera C. Rubin Observatory in Chile is expected to produce about 20 terabytes of raw data every night, far more than any team of people could ever look through. Gómez put the hope simply: finding so many undocumented anomalies "underscores the tool's potential for future surveys."

The bow-tie galaxy is still there in the archive, swirling at its centre, an open lobe on either side, waiting for someone to work out what it is.
