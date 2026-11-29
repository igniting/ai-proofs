"""The film, scene by scene. Every quotation traces to a source in CREDITS.
`say` is the narration (and the subtitles); quotation marks in it are kept for the subtitles."""
import json, sys

S = []
def add(**k): S.append(k)

LINEAGE = [[("Andrew Wiles", "Fermat, 1993"), ("Manjul Bhargava", "Fields Medal, 2014"), ("Levent Alpöge", "doctorate")],
           [("Peter Sarnak", "Princeton"), ("Jacob Tsimerman", "Fields Medal, 2026"), ("Levent Alpöge", "undergraduate")]]

# ---------------------------------------------------------------- cold open
add(type="black", min=1.5)
add(type="date", kicker="Friday", text="20 November 2026", min=5,
    say="On Friday, the twentieth of November, 2026, the most famous unsolved problem in mathematics was claimed twice in one day.")
add(type="split", kicker="Two proofs of the Riemann hypothesis",
    cols=[("17 million lines", "of computer code · six weeks · Levent Alpöge, working with Claude"),
          ("940 pages", "by hand · nearly twelve years · Alessandro Masullo")],
    say="One proof was seventeen million lines of computer code, produced in six weeks by a mathematician working with an AI model. "
        "The other was nine hundred and forty pages, written by hand over nearly twelve years, and not finished. "
        "Within a day, the machine's proof had been certified correct. Nobody, its author included, could yet say why it was true.")
add(type="card", kicker="How we got here", head="A chain of teachers and students",
    say="This is the story of how that day came about. Mathematics has always been passed down by hand, from teacher to student, one problem at a time. "
        "In 2026, a machine joined the chain.")
add(type="title", title="The Year AI Started Finding Things", sub="Teachers, students and the machines between them", min=6, hold=1.5)
add(type="card", kicker="Before we begin",
    lines=["Narrated by a synthetic voice. Written with Claude, an AI model made by Anthropic.",
           "Anthropic and OpenAI are both at the centre of this story.",
           "Every quotation is from a published source, listed at the end."],
    say="A note before we begin. This film has a synthetic narrator, and was written with Claude, an AI model made by Anthropic, one of the two companies at the centre of this story. "
        "Every quotation is from a published source, listed at the end.")

# ---------------------------------------------------------------- prologue
add(type="part", part="Prologue · Epsilons", min=4, say="Prologue. Epsilons.")
add(type="card", kicker="Budapest, 1913", head="Paul Erdős",
    lines=["No home, no ordinary job, everything in a suitcase.", "Around 1,500 papers · more than 500 collaborators."],
    say="Paul Erdős was born in Budapest in 1913, the only surviving child of two mathematics teachers. "
        "For most of an adult life, Erdős had no home and no job in the ordinary sense, travelling from one mathematician's house to the next with everything in a suitcase, "
        "and arriving at the door with the words “my brain is open.” Erdős wrote around fifteen hundred papers, with more than five hundred collaborators.")
add(type="quote", q="the absolute monarch of problem posers", who="A colleague, on Paul Erdős",
    say="Above all, Erdős gave problems away. Everywhere Erdős went, questions were left behind for other people to solve, often with a small cash prize attached. "
        "A colleague called Erdős “the absolute monarch of problem posers.” "
        "And Erdős had a word for children. A child was an “epsilon,” after the Greek letter mathematicians use for a very small quantity.")
add(type="date", kicker="University of Adelaide, 1985", text="Erdős meets Terence Tao, aged ten",
    say="In 1985, at the University of Adelaide, Erdős met a ten-year-old named Terence Tao. "
        "The epsilon grew up to win the Fields Medal, the highest honour in mathematics, and to become one of the most widely read mathematicians alive. "
        "When Erdős died, in 1996, more than a thousand of Erdős's problems were still open, waiting for someone younger to pick them up.")

# ---------------------------------------------------------------- part one
add(type="part", part="Part One · The Students",
    epi="The first time a student answers a question, it's exciting for a different reason, because they've learned how to think.",
    by="Alex Kontorovich, July 2026", say="Part One. The Students.", hold=3)
add(type="card", kicker="erdosproblems.com · 2023", head="A website for one",
    lines=["“kind of with the expectation that maybe nobody would use it”"], note="Thomas Bloom",
    say="In 2023, a young British mathematician named Thomas Bloom started gathering Erdős's problems onto a website, mostly for personal use, "
        "“kind of with the expectation that maybe nobody would use it.” "
        "It grew to about a thousand problems, from easy to fiendish, in one public list. Without quite meaning to, Bloom had built a benchmark. The AI companies noticed.")
add(type="card", kicker="Cambridge", head="Kevin Barreto",
    lines=["First in the family to go to university.", "Failed the first-year exams. Took a year out. Came back."],
    note="Hoped one day to do a PhD with James Maynard, at Oxford.",
    say="Kevin Barreto was a Cambridge undergraduate, from a working-class immigrant family, and the first in it to go to university. "
        "The first year had gone badly. Barreto struggled with mental health, failed the exams, took a year out, and came back to start again. "
        "Barreto's hope was to do a PhD one day with James Maynard, an Oxford number theorist and Fields medalist.")
add(type="date", kicker="Christmas morning, 2025", text="Erdős Problem 333",
    sub="“the first case of an LLM fully autonomously resolving an Erdos problem”",
    say="Early on Christmas morning 2025, Barreto and a collaborator, Liam Price, posted a proof of Erdős Problem 333, written by a language model. "
        "“We believe, to the best of our knowledge,” they wrote, “this is the first case of an LLM fully autonomously resolving an Erdos problem.” "
        "Within hours, someone pointed to a paper from 1977. Erdős had already solved it.")
add(type="quote", q="As someone who has fallen for this twice now, it's quite gut-wrenching.", who="Kevin Barreto", role="to Quanta Magazine",
    say="“As someone who has fallen for this twice now,” Barreto said later, “it's quite gut-wrenching.” "
        "Ten days afterwards, they had a solution to Problem 728. This time they searched the literature first, and checked the proof in Lean, a language in which a computer checks every logical step. "
        "It held.")
add(type="quote",
    q="These AI tools, they're like jumping machines that can jump two meters in the air, higher than any human. Sometimes they jump in the wrong direction, and sometimes they crash, but sometimes they can reach the tops of the lowest walls that we couldn't reach before.",
    who="Terence Tao", role="Dwarkesh Podcast, March 2026",
    say="Terence Tao, the ten-year-old from Adelaide, was watching closely, and had an image for the machines. "
        "“These AI tools, they're like jumping machines that can jump two meters in the air, higher than any human. "
        "Sometimes they jump in the wrong direction, and sometimes they crash, but sometimes they can reach the tops of the lowest walls that we couldn't reach before.”")
add(type="date", kicker="An idle Monday afternoon, April 2026", text="Liam Price, 23",
    sub="“I was just doing Erdős problems as I do sometimes, giving them to the AI and seeing what it can come up with.”",
    say="In April, Liam Price, twenty-three, with no advanced training in mathematics, pasted an Erdős problem into GPT-5.4 Pro on an idle Monday afternoon. "
        "“I didn't know what the problem was,” Price said. “I was just doing Erdős problems as I do sometimes, giving them to the AI and seeing what it can come up with.”")
add(type="quote", q="After reading the GPT5.4 proof of Erdős #1196, I would say this is a Book Proof of the result.", who="Jared Duker Lichtman", role="on X",
    say="It was Problem 1196, a cousin of the question Jared Duker Lichtman had carried for years, as an undergraduate and then through a doctorate at Oxford under James Maynard. "
        "Everyone before had started the same way. The machine hadn't. "
        "The humans, Tao said, “just collectively made a slight wrong turn at move one.” "
        "Erdős used to talk about “The Book,” an imaginary volume holding the most perfect proof of every theorem. "
        "“After reading the GPT5.4 proof of Erdős #1196,” Lichtman wrote, “I would say this is a Book Proof of the result.”")
add(type="quote", q="Tom probably never really realized this, but for me it's honestly changed my life.", who="Wouter van Doorn", role="to Quanta Magazine",
    say="Not every student on Bloom's site was young. Wouter van Doorn works in customer-service support, and once took six months off work to do nothing but think about numbers. "
        "When a commenter challenged one of van Doorn's arguments on the site, the commenter turned out to be Terence Tao, who came back after the explanation: “I see how your argument works now. Nice!” "
        "“Tom probably never really realized this,” van Doorn said of Bloom, “but for me it's honestly changed my life.”")

# ---------------------------------------------------------------- part two
add(type="part", part="Part Two · The Teachers",
    epi="I myself shall certainly continue to leave such research to others.", by="Donald Knuth, April 2023",
    say="Part Two. The Teachers.", hold=2)
add(type="quote", q="I called up Andy, who used to be my advisor.", who="Alex Lupsasca", role="Latent Space podcast",
    say="In January, a black-hole physicist named Alex Lupsasca, by then working at OpenAI, made a phone call. "
        "“I called up Andy, who used to be my advisor,” Lupsasca said later, “and I said, ‘Hey, Andy, do you wanna come here to SF, visit OpenAI, and we can try to solve one of your problems in physics?’” "
        "Andy was Andrew Strominger of Harvard, whose group had been stuck for a year on a question about how gluons scatter.")
add(type="quote", q="There was a moment when I felt like I was working with a creative person.", who="Andrew Strominger", role="Harvard Gazette",
    say="By Lupsasca's account, the model had solved it “before he even got off the plane.” "
        "Strominger, the sceptic, said: “There was a moment when I felt like I was working with a creative person,” and then added quickly that this was “all psychological.” "
        "A physics blog, Four Gravitons, was cooler. The AI, it said, had “reproduced roughly what an unusually bright student would be able to contribute over the course of a several-month project.”")
add(type="quote", q="I think it will empower us to do more, but we have to retool. Good scientists have to retool all the time.", who="Andrew Strominger", role="Harvard Gazette",
    say="Strominger's own verdict was about the teachers. “I think it will empower us to do more, but we have to retool. Good scientists have to retool all the time.”")
add(type="card", kicker="Stanford, early 2026", head="Donald Knuth, 88",
    lines=["The Art of Computer Programming: begun in the 1960s, still unfinished."],
    note="In 2023, ChatGPT had “fouled up beautifully.”",
    say="At Stanford, Donald Knuth had tested ChatGPT in 2023, found that it “fouled up beautifully,” and decided to leave such research to others. "
        "Now, at eighty-eight, Knuth had been working for weeks on a puzzle for a new section of a book begun in the 1960s. "
        "A friend, Filip Stappers, put it to Claude Opus 4.6. About an hour and thirty-one explorations later, the model had a construction that worked.")
add(type="quote", size=62,
    q="Shock! Shock! I learned yesterday that an open problem I'd been working on for several weeks had just been solved by Claude Opus 4.6 … What a joy it is to learn not only that my conjecture has a nice solution but also to celebrate this dramatic advance in automatic deduction and creative problem solving.",
    who="Donald Knuth", role="“Claude's Cycles”, 28 February 2026",
    say="Knuth's note, dated the twenty-eighth of February, opens: “Shock! Shock! I learned yesterday that an open problem I'd been working on for several weeks had just been solved by Claude Opus 4.6.” "
        "Then Knuth did the part the machine hadn't, and wrote the proof that the construction always works. "
        "Within weeks, friends, strangers and models from both companies had solved the rest. And Knuth's website gained a new heading: “Help, I'm drowning!”")
add(type="card", kicker="May 2026 · a question from 1946", head="The grid was not the best",
    lines=["How many pairs of dots can be exactly one unit apart?"],
    note="“a really impressive piece of work” — Jacob Tsimerman · “the most spectacular single result” — Noga Alon",
    say="In May, an OpenAI model overturned a belief going back to a question Erdős asked in 1946, about how many pairs of dots on a page can be exactly one unit apart. "
        "Jacob Tsimerman of Toronto, one of nine mathematicians who checked it, called it “a really impressive piece of work.” Noga Alon called it “the most spectacular single result.”")

# ---------------------------------------------------------------- part three
add(type="part", part="Part Three · The Lineage",
    epi="AI-conceived ideas would never become fully alive and the crucial human transmission chain between mathematicians would be lost.",
    by="A Severe Misalignment of AI in Mathematics, September 2026",
    say="Part Three. The Lineage.", hold=3)
add(type="lineage", kicker="Two lines of teachers", chains=LINEAGE, dim=[1],
    say="In 1993, Andrew Wiles announced a proof of Fermat's Last Theorem, after years of work largely in secret. "
        "One of Wiles's doctoral students at Princeton was Manjul Bhargava, who won a Fields Medal in 2014. "
        "Bhargava, in turn, supervised the doctorate of Levent Alpöge, and remembered a student who “was slow to write up the new things he did, in part because he was always thinking about so many things.”")
add(type="lineage", kicker="Two lines of teachers", chains=LINEAGE, dim=[0],
    say="Before that, at Harvard, Alpöge's undergraduate adviser had been Jacob Tsimerman, who had been trained at Princeton by Peter Sarnak. "
        "Sarnak's method was to hand out hard problems. Tsimerman would go away for a few months, come back, and report getting nowhere. Sarnak would say, “Great,” and hand over another. "
        "“The way you solve a problem is,” Sarnak said, “you have to understand where the difficulties are, and you have to fail and develop an intuition of where the answers are.”")
add(type="quote", q="Often it seemed as if there was no way to proceed. But Levent enjoyed the challenge too much to stop.", who="Jacob Tsimerman", role="recommendation letter, via Scientific American",
    say="Of the undergraduate, Tsimerman wrote in a recommendation letter: “Often it seemed as if there was no way to proceed. But Levent enjoyed the challenge too much to stop.” "
        "In 2024, Alpöge took a job at Anthropic, with the title “member of technical staff.” Alpöge does not speak to the press.")
add(type="post", head="Levent Alpöge, on X · 19 July 2026, 10:19 p.m. Eastern", text="hello there the jacobian conjecture is false", size=88,
    say="On the nineteenth of July, much of the world was watching the World Cup final. At nineteen minutes past ten that night, Eastern time, Alpöge posted a few lowercase lines. "
        "“hello there,” it began. “the jacobian conjecture is false.” "
        "Below was a counterexample to an eighty-seven-year-old conjecture. "
        "The question had come from a friend, Akhil Mathew. Alpöge also thanked “my other close friend fable for working during the world cup final.” Fable was Anthropic's newest model.")
add(type="quote", q="One can check out that it's correct, but it would be nice to be able to tell a story.", who="Akhil Mathew",
    say="Anyone could check it. Mathew, who had asked the question, called the shift “very rapid and very unsettling,” “especially for junior mathematicians.” "
        "And: “One can check out that it's correct, but it would be nice to be able to tell a story.”")
add(type="quote", q="I don't know what to do with a grad student in math who's not very AI motivated.", who="Jacob Tsimerman", role="to Quanta Magazine, July 2026",
    say="Four days later, Alpöge's old adviser, Jacob Tsimerman, was awarded the Fields Medal, and at the press conference announced a move to OpenAI, to work on AI safety. "
        "“I think AI will be better than mathematicians at doing math within two years,” Tsimerman told Quanta Magazine. "
        "And Tsimerman had stopped taking graduate students. “I don't know what to do with a grad student in math who's not very AI motivated.”")

# ---------------------------------------------------------------- the fight
add(type="card", kicker="August 2026", head="Navier–Stokes",
    lines=["Can a smooth flow of fluid suddenly blow up?"], note="A Millennium Prize Problem · one million dollars",
    say="Alpöge had another collaboration on the go, with Tristan Buckmaster of New York University, on the equations that describe how fluids move. "
        "Whether a smooth flow can suddenly blow up is one of the seven Millennium Prize Problems, with a million-dollar reward, and the rules allow a smooth outside force to push on the fluid. "
        "On the fifteenth of August, the pieces came together, for two related sets of equations, including the Euler equations, the frictionless cousin of Navier–Stokes.")
add(type="quote", q="I can say the first LLM generated proof Levent sent me was the most horrendous I have ever read.", who="Tristan Buckmaster", role="statement, 8 September 2026",
    say="“I can say the first LLM generated proof Levent sent me was the most horrendous I have ever read,” Buckmaster wrote. "
        "They meant to take their time. Then, at the start of September, a rumour went round that Anthropic had solved a major open problem. "
        "“There was a leak from Anthropic directly,” Buckmaster said later.")
add(type="date", kicker="Sunday, 6 September 2026", text="Two calls",
    say="On Sunday the sixth, Buckmaster was asked onto a call with OpenAI. "
        "An internal model, Buckmaster was told, had produced a proof of forced blow-up for Navier–Stokes, by the same route the pair had chosen. "
        "By Buckmaster's account, one proposal was that Buckmaster alone write it up, without Alpöge, who worked for a competitor.")
add(type="quote", q="Did I think about the opportunity of being sole author? Not for one second.", who="Tristan Buckmaster", role="Numberphile",
    say="“Did I think about the opportunity of being sole author?” Buckmaster said later. “Not for one second.” "
        "OpenAI's Sébastien Bubeck disputed parts of that account, denied ever asking for Alpöge to be removed as an author, and apologised for what Bubeck called “this extremely poor choice of words” on the call. "
        "OpenAI's chief executive, Sam Altman, said the company would have “greatly preferred coordination.”")
add(type="quote", q="The Euler writeup, in particular, can only be described as AI slop. I am sorry for this.", who="Tristan Buckmaster", role="statement, 8 September 2026",
    say="On the eighth of September, both sides published. OpenAI said a swarm of about ten thousand agents had reached its proof in eighty-eight hours. "
        "Buckmaster and Alpöge released their papers, rushed and rough. “The Euler writeup, in particular,” Buckmaster wrote, “can only be described as AI slop. I am sorry for this.” "
        "And the statement gave credit to one of the two Spanish mathematicians whose ideas they had built on: “I believe Luis Martínez-Zoroa deserves a Fields Medal.”")
add(type="quote", q="I have a two-month-old baby, and the week that everything happened, I probably averaged two hours' sleep every night.", who="Tristan Buckmaster", role="Numberphile, September 2026",
    say="“I have a two-month-old baby,” Buckmaster told Numberphile three weeks later, “and the week that everything happened, I probably averaged two hours' sleep every night.”")

# ---------------------------------------------------------------- the chain
add(type="card", kicker="11 September 2026", head="A Severe Misalignment of AI in Mathematics", hsize=84,
    lines=["Twenty-five Fields medalists, from Pierre Deligne (1978) to Yu Deng (2026)."],
    note="Among them: Manjul Bhargava and James Maynard.",
    say="Three days later, twenty-five Fields medalists published a statement called “A Severe Misalignment of AI in Mathematics.” "
        "Among them were two teachers from this story, Manjul Bhargava and James Maynard. "
        "“The goals of the AI companies and the goals of the mathematical community,” it said, “are severely misaligned.” "
        "It warned that “AI-conceived ideas would never become fully alive and the crucial human transmission chain between mathematicians would be lost.”")
add(type="card", kicker="October 2026", head="More than 700 papers at once",
    lines=["Claimed solutions, proofs or counterexamples for 372 open problems."],
    note="“annihilated my field of research” — Hugo Duminil-Copin, to Le Monde",
    say="In October, OpenAI released more than seven hundred papers at once, claiming solutions, proofs or counterexamples for three hundred and seventy-two open problems. "
        "Hugo Duminil-Copin, a Fields medalist and one of the signatories, told Le Monde it had “annihilated my field of research.”")
add(type="quote", q="I was feeling a bit like a rabbit that was going to be crushed by a car … And I didn't know where to look.", who="Hugo Duminil-Copin", role="Numberphile podcast, October 2026",
    say="Talking to Numberphile, Duminil-Copin described going down the list. "
        "“I work in a beautiful field,” Duminil-Copin said, “and AI agrees with me, apparently.” "
        "“I was feeling a bit like a rabbit that was going to be crushed by a car, you know, in the light of the car. And I didn't know where to look.” "
        "And, as Duminil-Copin had told a webinar of French mathematicians: “I actually cried on Tuesday evening.”")
add(type="quote", q="It's not a human speed. It's not something where we can make our students grow and we can make ideas grow.", who="Hugo Duminil-Copin", role="Numberphile podcast, October 2026",
    say="Many of those problems, Duminil-Copin said, were ones students had been working on: practising, improving, getting an understanding of mathematics. "
        "“We cannot get a blow like that every single six months,” Duminil-Copin said. “It's not a human speed. It's not something where we can make our students grow and we can make ideas grow.”")
add(type="quote", q="We are transitioning from an era of proof scarcity to proof abundance … now we're drowning in proofs. But we're not getting all the understanding that we used to get.",
    who="Terence Tao", role="Numberphile podcast, October 2026",
    say="Tao, talking to Numberphile the next day, called it a transition “from an era of proof scarcity to proof abundance.” "
        "“We found machines that can get these proofs for us,” Tao said, “and now we're drowning in proofs. But we're not getting all the understanding that we used to get.”")
add(type="quote", q="There's certain types of training problems which should be set aside for students.", who="Terence Tao", role="Numberphile podcast, October 2026",
    say="What worried Tao most was the students. “There's certain types of training problems,” Tao said, “which should be set aside for students.” "
        "“But now we have this sort of strip mining of mathematics, where we have these huge machines that can sort of dynamite fish hundreds of problems at a time, "
        "and suddenly we're running out of good problems to assign to people.”")
add(type="quote", q="I guess we are seeing the end of the romantic era of mathematics, the age of heroes.", who="Terence Tao", role="Numberphile podcast, October 2026",
    say="“I guess we are seeing the end of the romantic era of mathematics,” Tao said, “the age of heroes.” "
        "Mathematics had held on to its quirks, Tao said: blackboards, special chalk, and “a lot of one-on-one advising individual grad students.” "
        "“Some things are being lost. And the question is, what can we keep that's valuable and what can we let go of?”")
add(type="quote", q="The Riemann hypothesis hasn't fallen, but it's been dented quite a bit.", who="Terence Tao", role="Numberphile podcast, 15 October 2026",
    say="Near the end, Tao was asked: is the Riemann hypothesis going to fall soon? "
        "“The Riemann hypothesis hasn't fallen,” Tao said, “but it's been dented quite a bit.” "
        "“I mean, something beyond current AI is needed. So maybe some combination of humans and AIs in 2050 or something will make a further progress. Who knows?”", hold=1.5)

# ---------------------------------------------------------------- riemann
add(type="card", kicker="1859", head="The Riemann hypothesis",
    lines=["A guess about where the zeros of one function lie, and so about how evenly the primes are spread."],
    note="Hilbert's list, 1900 · Clay Millennium Prize, 2000",
    say="In 1859, Bernhard Riemann wrote a short paper about prime numbers, and in it a guess: that the important zeros of a certain function all lie on one line. "
        "If it is right, the primes are spread out about as regularly as they possibly could be. "
        "In August, an Anthropic model had raised the share of zeros known to lie on the line, and the company had added: "
        "“We don't expect that the techniques Claude used will lead to proving the Riemann hypothesis.”")
add(type="quote", q="This problem has been the sacred object in mathematics for me since my childhood.", who="Levent Alpöge", role="“A remark”, 20 November 2026",
    say="Levent Alpöge's timeline begins on the sixth of October. “This problem has been the sacred object in mathematics for me since my childhood,” Alpöge wrote. "
        "“It was my secret in my student days that my plans were for this problem in decades.” "
        "Six weeks later, the last entry in the timeline, dated the sixteenth of November, is three letters long. “GRH.”")
add(type="quote", q="No, Claude flew, and danced, and sparkled near that finish line.", who="Levent Alpöge", role="“A remark”",
    say="“Claude and I have had a great time together with such breadth in recent months,” Alpöge wrote, “but this time Claude far outpaced me near the finish line. "
        "No, Claude flew, and danced, and sparkled near that finish line.” "
        "Late on a Sunday night, Alpöge messaged Anthropic's chief executive, Dario Amodei: “Hypothetically, if I were to have . . .” "
        "Scientific American reported that Amodei asked Alpöge to wait until after the company's stock-market debut, that Friday.")
add(type="quote", q="I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.", who="Levent Alpöge", role="“A remark”, 20 November 2026",
    say="On Friday the twentieth, a four-page note went up. “I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis.” "
        "There was no ordinary paper, only the Lean code. Near the end came the thanks. The names included Manjul Bhargava and Peter Sarnak. “I want them to be proud.”")
add(type="card", kicker="The same Friday", head="“Hurried Announcement”",
    lines=["Alessandro Masullo · 940 pages · nearly twelve years · unfinished"],
    note="Posted by Ravi Vakil, president of the American Mathematical Society",
    say="The same day, the president of the American Mathematical Society, Ravi Vakil, posted a blog entry titled “Hurried Announcement.” "
        "It contained a proof of the generalized Riemann hypothesis by Alessandro Masullo, written entirely by a person, nearly twelve years in the making, and not finished. "
        "Masullo's doctoral adviser had been Brian Conrad, of Stanford.")
add(type="quote", q="We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct.", who="Lean FRO and the Mathlib Initiative", role="21 November 2026",
    say="The next day, the groups that look after Lean issued a joint statement. “We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct.” "
        "Andrew Sutherland of MIT called it “a human triumph, and a day for celebration.” "
        "Brian Conrad called the release, with no human-readable proof, “frankly completely outrageous.”")
add(type="quote", q="This certifies the statement as correct, but does not explain to us why it is correct.", who="Maksym Radziwiłł", role="New York University",
    say="“What Alpöge did,” said Maksym Radziwiłł of New York University, one of the names in the note's thanks, “is that he produced a formal proof that he does not understand. "
        "This certifies the statement as correct, but does not explain to us why it is correct.” "
        "Alpöge's note had promised that work: “to understand and impart understanding of this argument,” and “to write it properly.”")

# ---------------------------------------------------------------- after
add(type="post", head="Tristan Buckmaster, on Mastodon · 20 November 2026", size=60,
    text="After last time, we couldn’t risk waiting, so the Navier–Stokes write-up is unpolished and heavily LLM-assisted.",
    say="There was more that Friday. Alpöge, Buckmaster and Matei Coiculescu posted blow-up for the unforced Euler equations, "
        "and Alpöge and Buckmaster posted blow-up for the unforced Navier–Stokes equations: a fluid simply left alone. "
        "Both came with Lean proofs. Neither had yet been peer-reviewed. Buckmaster's post was short. "
        "“After last time, we couldn't risk waiting, so the Navier–Stokes write-up is unpolished and heavily LLM-assisted.”")
add(type="date", kicker="Numberphile, 27 November 2026", text="“No-one was close to solving The Riemann Hypothesis”", sub="with James Maynard",
    say="A week after the announcement, Numberphile, which had followed the year one video at a time, sat down with James Maynard, "
        "Barreto's hoped-for teacher, and Lichtman's old adviser. Numberphile gave the interview its title: “No-one was close to solving The Riemann Hypothesis.”")
add(type="quote", q="Obtaining a human-readable and understandable proof of RH and GRH.", who="G.R.H. Polymath", role="Anurag Sahay, Will Sawin and Lior Silberman, 24 November 2026",
    say="On the twenty-fourth of November, three mathematicians, Anurag Sahay, Will Sawin and Lior Silberman, used Tao's blog to launch a public project, open to anyone. "
        "One of its goals: “Obtaining a human-readable and understandable proof of RH and GRH.”")
add(type="quote", q="I keep pushing the message to students that understanding is the goal, and it's not a race to be the first to prove something by button pressing.",
    who="Frank Calegari", role="Persiflage, 23 November 2026",
    say="Frank Calegari's blog, at the University of Chicago, has a page called “Work of my students.” "
        "“I keep pushing the message to students that understanding is the goal, and it's not a race to be the first to prove something by button pressing.” "
        "And: “if you are in it for the opportunity for understanding, you have much to look forward to.” The post ended: “Now the work on RH can begin.”")
add(type="quote", q="We are still here. We are very much alive. We are not going anywhere.", who="Alessandro Masullo", role="acknowledgements, “The Music of the Primes”",
    say="And in the acknowledgements of nine hundred and forty pages that weren't ready, pushed into the world on the same day as a machine's, Alessandro Masullo wrote: "
        "“We are still here. We are very much alive. We are not going anywhere.”", hold=1.5)

# ---------------------------------------------------------------- epilogue
add(type="part", part="Epilogue · Students", min=4, say="Epilogue. Students.")
add(type="card", kicker="Late November 2026",
    lines=["Kevin Barreto had been weighing a year out at an AI lab.",
           "Donald Knuth's Christmas lecture, 3 December: “Claude and The Art of Computer Programming.”"],
    say="Kevin Barreto, who once hoped to study with Maynard, had been weighing a year out at an AI lab. “It has been a long-time dream of mine,” Barreto had said, “to eventually work at DeepMind.” "
        "And Donald Knuth's thirtieth annual Christmas lecture at Stanford was set for the third of December. Its title: “Claude and The Art of Computer Programming.”")
add(type="quote", q="I have this idea. Do you want to join me thinking about this?", who="How the messages to Wouter van Doorn begin", role="Quanta Magazine",
    say="And Wouter van Doorn, who once took six months off just to think about numbers, had been getting messages from strangers. They tended to start the same way. "
        "“I have this idea. Do you want to join me thinking about this?”", hold=2.5)
add(type="title", title="The Year AI Started Finding Things", sub="The book: igniting.github.io/ai-proofs", min=6)

# ---------------------------------------------------------------- backgrounds
# Each scene gets an image from images.json (all public domain or CC; credited at the end).
# Matched by a fragment of the scene's text; "panel" puts a portrait on the right with the text on the left.
# A portrait (or any photo of an identifiable person) appears only beside that person's own words or story.
BACKGROUNDS = [
    ("the most famous unsolved problem in mathematics was claimed twice", "zeta_glow", {}),
    ("One proof was seventeen million lines", "zeta_plot", {}),
    ("This is the story of how that day came about", "blackboard", {"bgpos": "center 35%"}),
    ("Teachers, students and the machines between them", "oberwolfach", {}),
    ("Prologue · Epsilons", "budapest_old", {"bgpos": "center 45%"}),
    ("Paul Erdős was born in Budapest", "erdos", {"mode": "panel", "bgpos": "center 18%"}),
    ("Above all, Erdős gave problems away", "budapest_view", {}),
    ("at the University of Adelaide, Erdős met", "bonython", {}),
    ("Part One · The Students", "lecture", {}),
    ("Thomas Bloom started gathering", "library", {}),
    ("Kevin Barreto was a Cambridge undergraduate", "queens", {}),
    ("Early on Christmas morning 2025", "snow", {}),
    ("As someone who has fallen for this twice now", "cms", {}),
    ("jumping machines", "tao", {"mode": "panel", "bgpos": "center 25%"}),
    ("on an idle Monday afternoon", "laptop", {}),
    ("Book Proof of the result", "euclid", {}),
    ("Wouter van Doorn works in customer-service", "leuven_lib", {}),
    ("Part Two · The Teachers", "gates", {}),
    ("I called up Andy", "eht", {"shade": "left"}),
    ("working with a creative person", "harvard_yard", {}),
    ("Strominger's own verdict", "messier87", {}),
    ("At Stanford, Donald Knuth had tested ChatGPT", "knuth", {"mode": "panel", "bgpos": "center 20%"}),
    ("Knuth's note, dated the twenty-eighth of February", "hamiltonian", {}),
    ("question Erdős asked in 1946", "unitdist", {}),
    ("Part Three · The Lineage", "princeton_math", {"bgpos": "center 40%"}),
    ("In 1993, Andrew Wiles announced", "fermat", {"bgpos": "center 30%"}),
    ("trained at Princeton by Peter Sarnak", "nassau", {}),
    ("Of the undergraduate, Tsimerman wrote", "harvard_yard", {"bgpos": "center 70%"}),
    ("much of the world was watching the World Cup final", "metlife", {}),
    ("Anyone could check it. Mathew", "lecture", {"bgpos": "center 70%"}),
    ("was awarded the Fields Medal, and at the press conference", "tsimerman", {"mode": "panel", "bgpos": "center 20%"}),
    ("Alpöge had another collaboration on the go", "clouds_fractal", {}),
    ("the most horrendous I have ever read", "washsq", {}),
    ("On Sunday the sixth, Buckmaster was asked", "night_sea", {}),
    ("Did I think about the opportunity of being sole author", "washsq_arch", {"bgpos": "center 40%"}),
    ("On the eighth of September, both sides published", "clouds_aleutian", {}),
    ("I have a two-month-old baby", "night_america", {}),
    ("twenty-five Fields medalists published a statement", "fields", {}),
    ("OpenAI released more than seven hundred papers", "library", {"bgpos": "center 70%"}),
    ("Duminil-Copin described going down the list", "ihes", {}),
    ("ones students had been working on", "geneva", {}),
    ("from an era of proof scarcity to proof abundance", "tao", {"mode": "panel", "bgpos": "center 25%"}),
    ("What worried Tao most was the students", "cms", {"bgpos": "center 60%"}),
    ("the end of the romantic era of mathematics", "oberwolfach", {"bgpos": "center 60%"}),
    ("is the Riemann hypothesis going to fall soon", "zeta_plot", {"bgpos": "center 55%"}),
    ("In 1859, Bernhard Riemann wrote", "riemann", {"mode": "panel", "bgpos": "center 25%"}),
    ("timeline begins on the sixth of October", "zeta_glow", {"bgpos": "30% center"}),
    ("Claude flew, and danced, and sparkled", "jupiter_art", {}),
    ("a four-page note went up", "zeta_glow", {"bgpos": "center 40%"}),
    ("posted a blog entry titled “Hurried Announcement.”", "stanford_quad", {}),
    ("the groups that look after Lean issued", "laptop", {"bgpos": "center 60%"}),
    ("What Alpöge did,” said Maksym Radziwiłł", "washsq", {"bgpos": "center 70%"}),
    ("There was more that Friday", "vortex_street", {}),
    ("Numberphile, which had followed the year", "oxford_maths", {"bgpos": "center 45%"}),
    ("used Tao's blog to launch a public project", "cms", {}),
    ("Frank Calegari's blog", "calegari", {"bgpos": "70% center"}),
    ("We are still here. We are very much alive", "stanford_church", {}),
    ("Epilogue · Students", "library", {}),
    ("weighing a year out at an AI lab", "gates", {"bgpos": "center 60%"}),
    ("I have this idea. Do you want to join me", "leuven_lib", {"bgpos": "center 35%"}),
    ("The book: igniting.github.io/ai-proofs", "budapest_old", {"bgpos": "center 45%"}),
]

CREDITS = [
 "<b>Erdős, Tao</b> — Wikipedia; Quanta Magazine, “Why the Legendary Erdős Problems Are Falling to AI” (Aug 3, 2026)",
 "<b>Barreto, Price, Bloom</b> — Quanta (Aug 2026); Varsity (Feb 6, 2026); The New York Times (Jan 2026); Scientific American (Apr 24, 2026)",
 "<b>Tao</b> — Dwarkesh Podcast (Mar 20, 2026); Numberphile Podcast, “No More Heroes” (Oct 15, 2026)",
 "<b>Duminil-Copin</b> — Le Monde; Numberphile Podcast, “The Strip Mining of Mathematical Proofs” (Oct 14, 2026)",
 "Numberphile podcast quotes are from a machine transcription of the published audio.",
 "<b>Lichtman</b> — X; Scientific American (2026) · <b>van Doorn</b> — Quanta (Aug 2026)",
 "<b>Lupsasca, Strominger</b> — Latent Space (May 5, 2026); Harvard Gazette (Feb 19, 2026); 4 Gravitons (Mar 13, 2026)",
 "<b>Knuth</b> — “Claude's Cycles” (Feb 28, 2026); answers to twenty questions (2023); Knuth's news page",
 "<b>Unit distances</b> — The OpenAI Podcast, ep. 20; Science News (Jun 8, 2026); Quanta (Aug 2026)",
 "<b>Wiles, Bhargava, Sarnak, Tsimerman</b> — Wikipedia; Quanta (Jul 23, 2026); Scientific American (Nov 24, 2026)",
 "<b>Jacobian conjecture</b> — Alpöge on X (Jul 19, 2026); Smithsonian (Jul 27, 2026); Fortune",
 "<b>Navier–Stokes</b> — Buckmaster, statement (Sep 8, 2026); Numberphile, “The Buckmaster Interview” (Sep 29, 2026); OpenAI (Sep 8, 2026); TechCrunch",
 "<b>Declaration</b> — mathandai.org; Terence Tao's blog (Sep 11, 2026) · <b>October release</b> — The Conversation",
 "<b>Riemann</b> — Alpöge, “A remark” (Nov 20, 2026); Lean FRO and Mathlib Initiative (Nov 21); Scientific American; The Next Web; Smithsonian (Nov 24)",
 "<b>Masullo</b> — Ravi Vakil, “Hurried Announcement” (Nov 20); “The Music of the Primes” · <b>Calegari</b> — Persiflage (Nov 23, 2026)",
 "<b>Unforced Euler and Navier–Stokes</b> — Terence Tao's blog (Nov 20, 2026); Buckmaster on Mastodon (Nov 20, 2026)",
 "<b>G.R.H. Polymath</b> — guest post on Terence Tao's blog (Nov 24, 2026)",
 "<b>Maynard</b> — Numberphile (Nov 27, 2026)",
 "Narration: Kokoro text-to-speech (voice “Heart”), Apache 2.0. Type: CMU Serif. Written with Claude (Anthropic). No footage from other films is used.",
]
add(type="credits", head="Sources", items=CREDITS[:10], min=12)
add(type="credits", head="Sources, continued", items=CREDITS[10:], min=12)

# Background images: Wikimedia Commons, credited from images.json (written by fetch_images.py)
import os as _os, html as _html
_man = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "images.json")
IMAGES = json.load(open(_man)) if _os.path.exists(_man) else {}
def _who(a):
    import re as _re
    a = _re.sub(r"https?://\S+", "", a or "").strip(" ,;")
    return (a[:60] + "…") if len(a) > 61 else (a or "unknown")
IMAGE_CREDITS = [f"<b>{_html.escape(v.get('label', k))}</b> — {_html.escape(v.get('credit_override') or _who(v.get('artist')))}, "
                 f"{_html.escape(v.get('license', ''))}" + ("" if v.get("nasa_id") else ", via Wikimedia Commons")
                 for k, v in IMAGES.items() if v.get("ok") and k in {b[1] for b in BACKGROUNDS}]
if IMAGE_CREDITS:
    IMAGE_CREDITS.append("Images toned, cropped and darkened for the film; each remains under its original licence.")
    for k in range(0, len(IMAGE_CREDITS), 14):
        add(type="credits", head="Images" if k == 0 else "Images, continued", items=IMAGE_CREDITS[k:k + 14], min=10)

def _scene_text(sc):
    return " ".join(str(sc.get(k, "")) for k in ("say", "q", "head", "text", "part", "title", "sub", "kicker"))

_used = set()
for _sc in S:
    for _n, (_frag, _key, _opts) in enumerate(BACKGROUNDS):
        if _n not in _used and _frag in _scene_text(_sc):
            if _key in IMAGES and IMAGES[_key].get("ok", True):
                _sc.update(bg=_key, **_opts)
            _used.add(_n); break
UNMATCHED = [f for n, (f, _, _) in enumerate(BACKGROUNDS) if n not in _used]

if __name__ == "__main__":
    json.dump(S, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
    words = sum(len(s.get("say", "").split()) for s in S)
    print(len(S), "scenes,", words, "words,", sum(1 for x in S if x.get("bg")), "with images")
    if UNMATCHED:
        print("UNMATCHED background fragments:", UNMATCHED)
