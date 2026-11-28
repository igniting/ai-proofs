---
title: "Eighty-Eight Hours"
kicker: "Chapter 10"
when: "September to October 2026"
field: "Mathematics"
ai: "Claude, Codex and an internal OpenAI agent swarm"
part: "Part Three · The Summit"
dek: "A rumour, an email, a phone call on a Sunday, and ten thousand agents."
how_we_know: |
  Tristan Buckmaster's account is from a signed public statement released on September 8 (cims.nyu.edu/~tristanb/statement.pdf), quoted here directly. OpenAI's account is from its announcement and from statements by Sébastien Bubeck and Sam Altman reported by ABC News (Australia) and TechCrunch. The two sides' accounts of the Sunday calls differ, and both are given. OpenAI's announcement named no outside mathematicians who had verified its proof. On October 6, a preprint by Alexander Bastounis, Fabian Circelli and Anders C. Hansen (arXiv 2610.08144) argued that the Lean formalisation does not correspond to the written proof. Buckmaster's spoken words are quoted from a community transcript of the Numberphile interview, which its poster says was lightly edited for clarity. OpenAI had not given Numberphile an interview when the video was published.
sources:
  - title: "The Buckmaster Interview (Navier–Stokes) — Numberphile (Sep 29, 2026)"
    url: "https://www.youtube.com/watch?v=Mzbtj5nkMXI"
  - title: "Tristan Buckmaster Numberphile interview transcript — LessWrong (Sep 30, 2026)"
    url: "https://www.lesswrong.com/posts/DgnQRGeGD27unRcGv/tristan-buckmaster-numberphile-interview-transcript"
  - title: "Statement — Tristan Buckmaster (PDF, Sep 8, 2026)"
    url: "https://cims.nyu.edu/~tristanb/statement.pdf"
  - title: "On the Navier–Stokes Millennium Prize Problem — OpenAI (Sep 8, 2026)"
    url: "https://openai.com/index/navier-stokes-solution/"
  - title: "OpenAI fought dirty on career-making math problem, says NYU mathematician — TechCrunch (Sep 8, 2026)"
    url: "https://techcrunch.com/2026/09/08/openai-fought-dirty-on-career-making-math-problem-says-nyu-mathematician/"
  - title: "Controversy erupts as OpenAI claims solution to Navier Stokes maths problem — ABC News (Sep 10, 2026)"
    url: "https://www.abc.net.au/news/2026-09-10/openai-navier-stokes-millennium-problem-claims/107132242"
  - title: "AI solved one of math's hardest problems. Humanity learned nothing (so far) — NPR (Sep 22, 2026)"
    url: "https://www.npr.org/2026/09/22/nx-s1-5968588/openai-navier-stokes-problem-mathematicians-learn-little"
  - title: "Navier-Stokes lost in translation — arXiv 2610.08144"
    url: "https://arxiv.org/abs/2610.08144"
permalink: /chapters/eighty-eight-hours/
redirect_from:
  - /chapters/10-eighty-eight-hours/
part_epigraph: "The community needs to have serious and unhurried discussion about where to go from here."
part_epigraph_by: "Tristan Buckmaster, September 2026"
---
The rumour had travelled a long way. The colleague at Courant had heard it from an analyst in the UK, who had heard it from somewhere further up the chain. Versions linking Alpöge to a solution were going around the technology world too. And Alpöge had received tips that information about the pair's progress had been passed to OpenAI.

Buckmaster later traced the rumour to its start. "There was a leak from Anthropic directly," Buckmaster told Numberphile. "It came because people at Anthropic could see what Levent was doing, and that leaked out." Soon old friends at OpenAI were messaging Alpöge, asking: "Are you in New York?" Buckmaster had hoped to avoid exactly what was coming. "I didn't want it to be Anthropic versus OpenAI," Buckmaster said.

On Thursday, September 3, Buckmaster wrote to a prominent mathematician at OpenAI. The email was polite and careful. It explained that this was a personal collaboration, not an institutional one, that a paper and a formal proof were coming soon, and that they had deliberately chosen not to rush. "I feel strongly that the first thing anyone reads should be a mathematical argument presented in the normal manner, rather than just a formal certificate," Buckmaster wrote.

The reply came the same day. It would be useful to have details "to avoid competing," it said, and OpenAI would be happy to provide compute.

OpenAI's own account of that week begins differently. "Since August 28 we have been training a new internal model that has exhibited unprecedented performance in our benchmarks, including mathematics," the company wrote. "On Tuesday, September 1, we heard rumours that two Millennium Prize problems had been resolved. Inspired by these rumours and by the step change in performance of our internal model, we launched an effort to evaluate it on all open Millennium Prize problems."

## Sunday

At 12:45 on Sunday, September 6, Buckmaster was asked to meet "at any point today." Sébastien Bubeck of OpenAI joined. They spoke twice that afternoon. Alpöge was not on the calls.

Buckmaster was told that an internal OpenAI model had produced a proof of finite-time blow-up for the forced Navier–Stokes equations, about a hundred pages long. When Alpöge asked by text exactly what had been proved, the answer described the forced, smooth route: the same one the Spanish mathematicians had opened, and the one Buckmaster and Alpöge had chosen.

"Almost nobody else I know of was working on it," Buckmaster wrote. "It is not the direction one arrives at in a few days by giving a model the problem statement. When I heard 'forced,' it was a bright red flag."

At first, by Buckmaster's account, the story was that the model had simply been given the problem statement, with "very little human input." Then, as members of OpenAI's team sent Bubeck corrections over internal chat during the call, the picture changed: a whole team had been working on it, it was one of several problems attempted, the model had first been tried on easier problems including Euler, the prompt itself had been written by prompting Codex, and an enormous amount of compute had been used. Buckmaster asked whether the model had been trained on, or had access to, the pair's Codex sessions. "I was told the model did not look up user data," Buckmaster wrote. "I asked again, about training, and I did not get an answer."

Then came two proposals. In the first, the pair would post their Euler result and OpenAI would post its Navier–Stokes result the next day. In the second, after posting Euler, Buckmaster alone would write a paper presenting the Navier–Stokes result, acknowledging that an internal OpenAI model had resolved it, without Alpöge, who worked for a competitor. Buckmaster declined both. "Did I think about the opportunity of being sole author?" Buckmaster said later. "Not for one second."

Buckmaster said that if OpenAI went ahead as proposed, Buckmaster would go public with what had happened. The reply, by Buckmaster's account, was: "Why would you ruin your career?" Buckmaster answered that academics don't think about careers that way, and asked what was meant. The reply: "If you don't want me to be nice, then I don't have to be nice."

Later, Alpöge received a text proposing a one-on-one call with Bubeck, saying, "I don't know if Tristan is being fully rational right now." Alpöge declined.

Bubeck's account, given afterwards, was different in important ways. Bubeck first condemned "false and inflammatory allegations," then said the calls had been entered into "with the best possible intentions," denied ever asking for Alpöge to be removed as an author, retracted the remark about ruining a career "on the spot," and apologised: "I deeply apologise for this extremely poor choice of words." OpenAI's chief executive, Sam Altman, wrote that the company "did not rush to publish even though the other team wasn't communicating with us," and that "the team threatened us with unfounded accusations of plagiarism." Altman said OpenAI would have "greatly preferred coordination."

## September 8

On Tuesday, September 8, both sides published.

Buckmaster and Alpöge released three papers: blow-up with smooth forcing for three related sets of fluid equations, all verified in Lean. They believed they also had a result for a version of Navier–Stokes, but held it back because the Lean check hadn't finished. Buckmaster released a statement alongside, setting out everything above, and something more painful. Because of the rush, the write-ups were much rougher than they should have been. "The Euler writeup, in particular, can only be described as AI slop. I am sorry for this."

The statement gave the credit where Buckmaster felt it belonged. "The credit for the basic idea of this program goes to Diego Córdoba and Luis Martínez-Zoroa," it said. "I believe Luis Martínez-Zoroa deserves a Fields Medal." It ended with what Buckmaster could and couldn't say. "I have not seen OpenAI's proof. I do not know what their model did, or how. I do not know whether our data was used. I am not accusing anyone of anything." And: "If indeed an OpenAI model did close the gap to Navier-Stokes, that is a remarkable thing and it should be said loudly, by them, with the history intact."

"I would much rather be talking about mathematics," Buckmaster wrote, "Luis and Diego's ideas, and what this all means for the rest of us."

OpenAI's announcement went up the same day. By its account, a swarm of around 10,000 AI agents, running a model "significantly more capable than GPT‑6 Astra," had reached a proof of forced blow-up for Navier–Stokes on Saturday, September 5, about 88 hours after the first agents were launched. They had sent 2.7 million messages to one another. Turning the proof into Lean had taken another 17 hours. OpenAI recognised "the priority of their work on forced Euler," said its own Euler result was a different, unforced one, and said its researchers and agents had not seen the pair's work "through any means until they released it publicly." It added: "While unlikely, we cannot rule out that de-identified data derived from their usage of our products helped improve our models." And: "We do not intend to claim the Millennium Prize for this result."

## Afterwards

"I have a two-month-old baby," Buckmaster told Numberphile three weeks later, "and the week that everything happened, I probably averaged two hours' sleep every night. People would constantly be knocking on my office door, and sometimes the door was open and they'd just walk in and find me asleep at the desk."

The mathematical community was furious, and not mainly about the mathematics. "In mathematics, but also in science in general, there are two very basic ethical principles," said Zsuzsanna Dancso of the University of Sydney. "One is we acknowledge our sources, and two is we acknowledge our collaborators. I think OpenAI fails on both counts." Melissa Lee, at Monash University, pointed to a fear many researchers now had: "Researchers need to know very clearly what happens to unpublished work they enter into AI systems."

Mathematicians who tried to read OpenAI's hundred-page proof described it as close to unreadable. Two weeks later, NPR's headline read: "AI solved one of math's hardest problems. Humanity learned nothing (so far)."

On October 6, three researchers, Alexander Bastounis, Fabian Circelli and Anders Hansen, posted a paper with a pointed title: "Navier–Stokes lost in translation." Lean can confirm that a formal proof is correct, they argued, but someone still has to check that the formal proof says the same thing as the mathematics written for humans. In this case, they wrote, "the formalised Lean proof does not correspond to the NL [natural-language] proof of blow-up of solutions to the Navier-Stokes equations."

The unforced problem, a fluid simply left alone, is still open. On Clay's website, the Navier–Stokes problem is still listed as unsolved. Buckmaster's Navier–Stokes paper is still waiting for its Lean check to finish.
