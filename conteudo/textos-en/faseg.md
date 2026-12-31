# ideia
## Compliant with what, according to whom, until when?
The first pass tied four pieces together: a requirement, a version, a piece of evidence and a result. A fifth is missing, and it almost never appears on the sheet: **who judged**. "The system is compliant" sounds like a property of the system, like weight or colour. It is a relation. The same screen can be compliant with September's requirement and not with November's, in one person's reading and not in another's, in version 2.4 and not in 2.5.

::: definicao Compliance, in this lesson
A claim of compliance has five places: the **object** (which version, of which system), the **rule** (with its date and text), the **evidence** (what was observed), the **judgement** (who concluded, and by which criterion) and the **validity** (what would bring the conclusion down). If one place is empty, the sentence cannot be checked yet.
:::

```svg alt="Five rows: object, rule and evidence are filled in; judgement and validity are empty, with a dashed outline" legenda="The sentence “it is compliant” hides which places are filled. Here two are missing: who concluded, and what would bring the conclusion down."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">A claim with five places</text><rect x="24" y="48" width="352" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="70" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">object</text><text x="362" y="70" font-size="15" text-anchor="end" fill="#e6edf3">version 2.4</text><rect x="24" y="90" width="352" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="40" y="112" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">rule</text><text x="362" y="112" font-size="15" text-anchor="end" fill="#e6edf3">of 3 September</text><rect x="24" y="132" width="352" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="40" y="154" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">evidence</text><text x="362" y="154" font-size="15" text-anchor="end" fill="#e6edf3">60 openings, 0 early</text><rect x="24" y="174" width="352" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="40" y="196" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">judgement</text><text x="362" y="196" font-size="15" text-anchor="end" fill="#fb8b8b">empty</text><rect x="24" y="216" width="352" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="40" y="238" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">validity</text><text x="362" y="238" font-size="15" text-anchor="end" fill="#fb8b8b">empty</text></svg>
```

The definition is the lesson's own. It serves a practical task. When somebody says "we are compliant", look for the empty place. It is usually the fourth or the fifth.

TOGAF sets aside one of the phases of its method to follow the build and compare what is being made with what was designed. The text of that phase asks for registration with The Open Group. We tried to open the pages on 29 December 2026, and they led to the sign-in screen. So this lesson neither summarises the chapter nor repeats its terms: it uses the public page, which shows the structure of the standard [@c220], and research by people who read it and tested it. What follows is the question of the phase, and not its wording.

## Four questions where the sheet usually asks one
The sheet on the day before asks "was the requirement met?". Ralph Foorthuis spent years studying projects that had to follow an enterprise architecture, first at the statistics office of the Netherlands. In his thesis, at Utrecht University, he split that question into four [@foorthuis2012, p. 101-102].

| Check | Question | What it catches and the others let through |
|---|---|---|
| Correctness | Was the rule applied as it was meant? | The team followed the letter and went against the intention |
| Justification | Did it make sense to apply it here? Or to leave it out? | Blind obedience, which costs and does not protect |
| Consistency | Were rules that belong together applied together? | Half of a pair: the data has an owner, but nobody consults that person |
| Completeness | Were all the mandatory ones considered? | The team chose the comfortable ones and said nothing about the rest |

The second row is the most surprising. In it, applying a rule where it does not fit is also a failure [@foorthuis2012, p. 112]. People who measure obedience alone never discover this case, because it shows up green.

Take the four to Banco Alameda. "Resending the request creates no double account" passed the test. *Correctness*: the test resent with the same request number, and the intention was to protect people who press the button twice, where the app may generate another number. *Justification*: the rule fits, because there is money involved. *Consistency*: it goes with another one, telling the person that the first request counted. *Completeness*: the sheet has four rows, and how many did the architecture agreement have? A single "passed" was hiding four conversations.

## Evidence answers a claim, and somebody may try to bring it down
Engineers of dangerous systems, such as aircraft and power plants, arrived at a way of organising this. Instead of gathering documents, they write an argument: at the top, the **claim**; below it, the reasons; at the base, the **evidence** that supports each reason. John Rushby, of SRI International, reviewed the practice in 2015. His most useful recommendation for us is to look for **defeaters**: plausible reasons to doubt each step, in the same way that people look for hazards in a design [@rushby2015, p. 96].

The difference between a pile and an argument shows in an example.

- **Pile:** test report, meeting minutes, screenshot, spreadsheet with 212 green rows.
- **Argument:** "No resent request creates a second account, *because* the core system refuses a repeated number, *and* the app keeps the number when it resends. The first part was tested with 200 resends. The second was read in the code and has not yet been tested with a dropped connection."

The pile impresses. The argument shows the gap. [aula:respostaseguranca] deals with the quality of each proof and how auditors classify it; here the interest is in the link between the proof and what is being claimed.

A neighbouring tradition separates two more dials. The standards institute of the United States, NIST, describes three ways of assessing a control, which are to examine, to interview and to test. Each has **depth**, the rigour of the look, and **coverage**, how many things are looked at [@nist80053a, p. 11-12]. The two get confused in meetings. "We tested a lot" may be one case taken to the bottom or two hundred shallow ones, and the two protect against different failures.

## Three trades invented the same check
**The factory's.** In 1929 Harold Dodge and Harry Romig, of Bell, published a method for accepting or rejecting lots of parts by looking at some of them. The method gave the buyer a defined protection and treated inspection as an expense to be reduced [@dodge1929]. It is the origin of the question "how many checks are enough?".

**The accountant's.** An audit does not look at everything, has to support a signed opinion and answers for it later. From there comes a distinction that technology still blurs. **Sufficiency** is quantity; **appropriateness** is quality, meaning relevance and reliability. And the American standard warns that gathering more evidence of the same type does not make up for its poor quality [@pcaob1105, § .05-.06]. Twenty screenshots from the team itself are still the team's word, twenty times.

**The builder's.** Whoever receives a building does not ask the people who built it whether it turned out well. Brazil's procurement law writes this in two stages, and the part "Line by line" reads the article.

The three agree on one point: the check is made by somebody who did not do the work. Foorthuis repeats the rule for architecture, with an awkward consequence. If the architect took part in the project, she should not be its assessor [@foorthuis2012, p. 97]. Yet the same body of research shows that help from architects inside the project makes a difference. Both roles are good, and they do not fit in the same person on the same project.

## Checking is one of four ways to make a rule hold
Thomas Hobbes saw the problem in the seventeenth century: an agreement may be good for the group, and even for the person signing it, and it may still not be in each person's interest to keep it afterwards [@foorthuis2012, p. 154]. A company lives this every week. Reusing the shared customer record is good for the bank. For the team with a deadline on Friday, copying the table is better.

Foorthuis reviewed 134 publications from different fields, from law to sociology, and found 45 tactics for obtaining compliance inside an organisation. He sorted them into four families [@foorthuis2012, p. 153, 167-168].

| Family | What it bets about people | Example at Alameda |
|---|---|---|
| Inducement | They comply when they gain by it | The bank pays the hosting of whoever uses the shared service |
| Enforcement | They comply to avoid a loss | The version does not go up without the proof |
| Assessment | They comply when somebody looks and says what they saw | The sheet on the day before |
| Cooperation | They comply when they understand, are able to and agree | Iara spends two afternoons with the team before the design |

The first two treat a person as somebody who calculates. The last treats the person as somebody who wants to do it right and needs help. Assessment sits in the middle and can serve both: the same sheet is a threat in one hand and a mirror in the other.

The psychology of information security tested part of this dispute. A pooling of 25 studies on security policies found a relatively weak link between compliance and reward or punishment, and pointed to people's attitudes, norms and beliefs [@cram2017]. These are answers to questionnaires, on a neighbouring subject. The hint is good all the same: whoever has only enforcement in the toolbox is working with the piece that shows up least in the data.

## What stays with the neighbouring lessons
How to turn a rule into an automatic check is in [aula:fitness], and the choice between types of check is in [aula:tiposfitness]. Who may accept a risk, and up to what value, belongs to [aula:alcada]. The exception seen as part of risk appetite, with the aviation case told in detail, is in [aula:apetite]. The criterion for raising exposure during a migration belongs to [aula:gateonda]. Who governs and who manages is in [aula:cobit]. This lesson looks after the gap between "it is ready" and "somebody outside agrees", and the next one, [aula:faseh], after what to do when the agreement grows old.

# imagine
## The extinguisher is assessed by a trained person, with a ruler that does not move
**Where the label is right.** It belongs to one object, it has a date and it is put there by somebody who does not sell the building. The one from the corridor below does not count for the one above, as the proof from version 2.3 does not count for 2.4.

**Where it misleads.** The extinguisher's needle has a green band painted at the factory. Two people look and agree. Architecture rules seldom have a painted band. "Data shall be reused as far as possible" depends on who reads it, and the next part shows a test in which two well-prepared people agreed less than a lottery would have predicted.

**What it hides.** The extinguisher does not change between one inspection and the next. A system that gets a new version every week is a different object every week. And the label proves that somebody looked at the cylinder, never that the building is protected. A whole corridor of labelled cylinders may have its emergency exit locked. A valid label and safety are two claims, and the second is much larger.

# preveja
## Two competent people disagreed more than chance would
Almost everybody predicts that, given the same rule and the same document, two specialists reach the same verdict. Foorthuis tested it. He and another researcher, both insiders, separately assessed a real project of the statistics office against the principles of the architecture. Beforehand they had talked through each principle, precisely to align their reading.

Out of 21 scores, **three** matched. By the thesis's own calculation, chance would give a little over five. In six cases, one wrote "passed" where the other wrote "failed" [@foorthuis2012, p. 105].

They then rewrote the rules in a way that could be checked and assessed a second project. Matching scores rose to 14 out of 21, with no extreme clash. The coefficient that discounts agreement by luck, Cohen's *kappa*, went from −0.086 to 0.520. The thesis calls that result moderate agreement [@foorthuis2012, p. 105-106].

::: exemplo What kappa discounts
If two people hand out scores at random, some match all the same. Kappa measures how far the agreement $p_o$ goes beyond the agreement expected by luck, $p_e$:

$$ \kappa = \frac{p_o - p_e}{1 - p_e} $$

In the second test, $p_o = 14/21 \approx 0.667$ and $\kappa = 0.520$. Solving for luck, $p_e = (0.667 - 0.520)/(1 - 0.520) \approx 0.31$. So some 6 or 7 of the 21 scores would match by chance, and the real improvement is in what goes beyond that. The reverse calculation is the lesson's own.
:::

The study has limits: two assessors, two projects, one organisation, and the assessors were the authors of the method. The second project was a different one, and part of the improvement may be due to it. Even so, it changes the question for the meeting. Before arguing over whether the team complied, it is worth knowing whether **the rule allows anybody to say that somebody complied**.

## We look for what confirms, and the sheet helps
Ask somebody to check whether pausing new entries works. The person presses the button, sees the entries stop and writes "passed". They tested the case where they expect success. Joshua Klayman and Young-Won Ha called this the **positive test strategy**: we prefer to examine the cases in which the hypothesis predicts that something will happen. The authors do not treat it as a defect. Under realistic conditions it can be a good heuristic. Under others it leads to systematic errors [@klayman1987].

Compliance checking is among the "others". Whoever built the thing imagines the paths they built. What brings the system down is usually outside them: pressing the button with 300 requests half-way through, pressing twice, pressing and getting no answer from the screen. That is why "show me it works" yields less than "**try to make it fail, and tell me what you tried**". The second leaves a record even when nothing breaks.

## "It has never gone wrong" is not evidence about what nobody looked at
The third mistake of prediction is to use the past as proof. "It has been live for six years and has never gone down." That may be a good sign about what happened in those six years. It says nothing about a combination that has not happened yet, and it says little about failures that are rare and serious.

The part "Break it on purpose" tells of a case in which this belief, repeated by technicians, managers and independent consultants, turned a safety analysis into form-filling. The aircraft had been flying for thirty years.

# rodar
## "How many checks are enough?" is three questions
The honest answer depends on what you want to know.

1. **Is there any deviation among these items?** The set is closed and can be counted: 120 integrations, 40 screens, 15 reports.
2. **Is the rate of deviation below what we accept?** The set is large or keeps growing, and some defects will be tolerated.
3. **Is it worth looking once more?** The money and time of the check compete with what it may prevent.

All the sums below use numbers invented for the lesson.

## First sum: finding at least one deviation in 120
Alameda has 120 integrations that should ask the core system alone about the account. Rita suspects that some of them read a copy. Looking at each takes a morning. If 6 of the 120 are wrong, how many does she need to draw to have a 95% chance of meeting at least one?

The chance that $n$ drawn items miss all six is the fraction of groups of $n$ that fit entirely within the 114 correct ones:

$$ \Pr[\text{none found}] = \binom{114}{n} \Big/ \binom{120}{n} $$

```svg alt="Falling bars: 59% with 10 drawn, 33% with 20, 17% with 30, 5% with 47 and 1% with 60" legenda="With 20 out of 120, Rita would still miss all six wrong ones in one case out of three. The bar only passes below 5% at 47."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Chance of missing all 6</text><path d="M30 207.0H390" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><text x="390" y="64" font-size="15" text-anchor="end" fill="#34d399">dashed line: 5%</text><rect x="44" y="67.6" width="46" height="152.4" rx="4" fill="#fb8b8b"/><text x="67" y="61.6" font-size="15" text-anchor="middle" fill="#e6edf3">59%</text><text x="67" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="112" y="135.2" width="46" height="84.8" rx="4" fill="#fb8b8b"/><text x="135" y="129.2" font-size="15" text-anchor="middle" fill="#e6edf3">33%</text><text x="135" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><rect x="180" y="175.8" width="46" height="44.2" rx="4" fill="#fb8b8b"/><text x="203" y="169.8" font-size="15" text-anchor="middle" fill="#e6edf3">17%</text><text x="203" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><rect x="248" y="207.8" width="46" height="12.2" rx="4" fill="#34d399"/><text x="271" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">5%</text><text x="271" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">47</text><rect x="316" y="216.4" width="46" height="3.6" rx="4" fill="#34d399"/><text x="339" y="200" font-size="15" text-anchor="middle" fill="#e6edf3">1%</text><text x="339" y="241" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">integrations drawn, out of 120</text></svg>
```

The answer is **47** integrations, 39% of the total. Many people would guess 6 or 12. And the sum gets worse quickly when the deviation is rare: if there is **one** wrong integration instead of six, 114 of the 120 are needed. A sample is no use for finding the single case. You look at everything, or you change the design so that the wrong integration cannot work.

That gives a decision rule, which is the lesson's own. Before drawing a sample, ask **what number of deviations would already be unacceptable**. If the answer is "one", do not sample.

## Second sum: accepting without punishing those who did it right
Question 2 has two possible errors, and the first sum looked after only one. Whoever receives fears accepting a bad lot. Whoever delivers fears being rejected by bad luck with good work. NIST's statistics handbook names both: consumer's risk and producer's risk [@nistlasp].

A **sampling plan** is a pair: how many items to look at, $n$, and how many defects to tolerate, $c$. Suppose that 1% of requests without the recorded rule is acceptable, and 10% is not.

| Plan | Rejects good work (1%) | Accepts bad work (10%) |
|---|---|---|
| 22 requests, no defects | 20% | 10% |
| 38 requests, up to 1 defect | 6% | 10% |
| 52 requests, up to 2 defects | 2% | 10% |

All three protect the bank almost equally. The difference is in who pays for the bad luck. With "22 and no defects", one in five teams that worked well goes home having failed. Zero tolerance looks like rigour and, with a small sample, is a lottery.

This has a consequence for behaviour. A good team that was failed for no reason learns that checking is a lottery, and starts to treat it as one. Going from 22 to 52 costs 30 checks and buys the trust of the people being checked.

## Third sum: stop when the next one changes nothing
Now time. Before looking, Rita thinks there is a 20% chance of a serious defect in the pause. If there is one and it goes live, the expected loss is 500 thousand reais. Each round of testing costs 4 thousand and finds the defect, when it exists, 60% of the time. How many rounds should she run?

Each clean round lowers the suspicion. After $k$ rounds with nothing found, by Bayes' rule,

$$ p_k = \frac{p\,(1-s)^k}{p\,(1-s)^k + 1 - p} $$

with $p = 0.2$ and $s = 0.6$. What the next round is worth is the chance that the defect is still there, times the chance of finding it, times the loss avoided.

| Clean rounds so far | Suspicion | Value of the next | Cost | Run it? |
|---|---|---|---|---|
| 0 | 20.0% | 60.0 thousand | 4 thousand | Yes |
| 1 | 9.1% | 27.3 thousand | 4 thousand | Yes |
| 2 | 3.8% | 11.5 thousand | 4 thousand | Yes |
| 3 | 1.6% | 4.7 thousand | 4 thousand | Yes |
| 4 | 0.6% | 1.9 thousand | 4 thousand | No |

Four rounds. The stopping point has a short formula: carry on while the suspicion is greater than the cost divided by (chance of finding × loss). Here, $4/(0.6 \times 500) \approx 1.3\%$.

Change the loss. If the requirement were the colour of a notice, with 20 thousand at stake, the first round would be worth 2.4 thousand and would cost 4 thousand. The right number of checks would be **zero**. The same sum that asks for four rounds on the pause button says not to test the notice. Checking everything with the same rigour is not prudence. It takes time away from the button to spend it on the notice.

::: limite What this sum assumes
It assumes that we know the starting suspicion, the chance of finding and the loss, and that the repair costs little next to the loss. Nobody knows those numbers to one decimal place. Use them to compare requirements with one another, and redo the sum with the suspicion halved and doubled. When the loss falls on people, and not on the till, a sum in money leaves out what matters most.
:::

## The second proof is worth less than it looks
The table above hid an assumption: each new round sees with fresh eyes. If the rounds use the same data, the same person and the same script, what the first did not see the second will not see either.

Suppose that a share $\beta$ of the blind spots is common to both. The chance that both let the defect through is no longer $0.4 \times 0.4$ and becomes $\beta \cdot 0.4 + ((1-\beta)\cdot 0.4)^2$.

| Common share $\beta$ | Both let it through | Suspicion after two clean rounds |
|---|---|---|
| 0 (independent) | 16% | 3.8% |
| 0.5 | 24% | 5.7% |
| 1 (the same one, repeated) | 40% | 9.1% |

With $\beta = 1$, the second round cost 4 thousand and changed nothing. It is the numerical version of the auditors' warning about gathering evidence of the same type. When there is money for one more check, prefer **another person, other data or another method** to repetition.

## Fourth sum: looking by lottery also changes those who were not looked at
So far the check was hunting for defects. It has a second effect, on the decision to run or skip the proof. A small game lets us work it out.

Skipping the resend test saves the team 8 hours. Rita cannot redo every test, so she draws some of the deliveries and redoes the proof in front of the team. Whoever declared "tested" without testing loses 40 hours, between stopping, explaining and redoing. For somebody who counts hours and nothing else, skipping pays while

$$ 8 > r \times 40 $$

where $r$ is the chance of being drawn. The break-even is at $r = 20\%$.

| Deliveries drawn | Expected loss for whoever skips | Does skipping pay, on hours alone? |
|---|---|---|
| 5% | 2 h | Yes |
| 10% | 4 h | Yes |
| 20% | 8 h | Either way |
| 30% | 12 h | No |

Three readings follow. **Drawing one in four changes behaviour in all of them**, which a full review would do at four times the price. **The lottery has to be a lottery**: if a team knows its turn never comes, $r$ is zero for that team, whatever the average. And there is a second dial besides $r$. If proving takes 2 hours instead of 8, the break-even falls to 5%. Making the proof cheaper pays better than watching.

The model is poor on purpose. It assumes people who only calculate, and most people do not skip a test after counting hours. They skip it because nobody set the hours aside. Use it to design the rule, never to judge the team.

## Proof ages by version, and not by month
A check on version 2.4 speaks about 2.4. Others will follow. If each version has a 10% chance of touching something that affects the requirement, the chance that the proof still describes the system after $k$ versions is $0.9^k$.

```svg alt="Curve falling from 100% to 66% after 4 versions, 48% after 7, 25% after 13 and 10% after 22" legenda="With a 10% chance per version of touching the requirement. The same 22 versions are five years for one team and one month for another."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Does the proof still describe it?</text><path d="M44 214H384M44 214V50" stroke="#a9b7c6" stroke-width="1.5" fill="none"/><polyline points="44.0,54.0 58.6,70.0 73.2,84.4 87.8,97.4 102.4,109.0 117.0,119.5 131.6,129.0 146.2,137.5 160.8,145.1 175.4,152.0 190.0,158.2 204.6,163.8 219.2,168.8 233.8,173.3 248.4,177.4 263.0,181.1 277.6,184.4 292.2,187.3 306.8,190.0 321.4,192.4 336.0,194.5 350.6,196.5 365.2,198.2" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="102.4" cy="109.0" r="5.5" fill="#facc15"/><text x="106.4" y="98.0" font-size="15" text-anchor="start" fill="#facc15">66%</text><text x="102.4" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><circle cx="146.2" cy="137.5" r="5.5" fill="#facc15"/><text x="150.2" y="126.5" font-size="15" text-anchor="start" fill="#facc15">48%</text><text x="146.2" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><circle cx="233.8" cy="173.3" r="5.5" fill="#facc15"/><text x="237.8" y="162.3" font-size="15" text-anchor="start" fill="#facc15">25%</text><text x="233.8" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">13</text><circle cx="365.2" cy="198.2" r="5.5" fill="#facc15"/><text x="363.2" y="187.2" font-size="15" text-anchor="middle" fill="#facc15">10%</text><text x="365.2" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">22</text><text x="64" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">100%</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">versions since the test</text></svg>
```

After seven versions it is a coin toss. For a team that releases once a quarter, seven versions are almost two years. For one that releases every working day, they are a week and a half, and by the end of a month 10% is left. The same sentence, "proof valid for six months", can be prudent in one team and empty in another.

The remedy comes from the model itself. The 10% is an average. Some changes touch the requirement and others do not, and whoever made the change usually knows. Replacing the question "has the proof expired?" with "**did this version touch what the proof covers?**" removes most of the repetition. It needs a map between requirements and parts of the system. Alameda can start with four lines.

# linhas
## A principle can be checked once somebody writes the "no"
Foorthuis's second test improved because the pair rewrote the rules. It is worth opening up what changes in that rewriting, with one of Alameda's principles: "The core system is the source of truth about the account."

| Question | Written answer |
|---|---|
| What counts as complying? | Every screen or service that shows the account's status gets it from the core system at the moment of the query |
| What counts as **not** complying? | Showing a status read from a copy, a spreadsheet or a memory kept for more than 60 seconds |
| What is in doubt? | The previous day's report: allowed, if it carries the date in the title |
| Where to look? | The list of the 120 integrations, column "reads from" |
| Why does it exist? | In March, two screens gave different answers to the same customer |
| When does it not apply? | Training material with fictional accounts |

The second row does most of the work. A rule without its "no" accepts anything that somebody manages to defend. The fifth prevents blind obedience: whoever knows why the rule exists notices when it does not fit. The form resembles what [aula:principios] teaches you to write, now from the side of whoever checks.

There is a cost, and the author points it out. Too many rules will be neither read nor remembered, and an operational definition covers known situations and helps little with new ones [@foorthuis2012, p. 108]. He also doubted, in 2012, that tools could check the more abstract principles on their own, because the checks that lend themselves to automation tend to be the less important ones [@foorthuis2012, p. 109]. This lesson proposes a middle way: write the "no" for the five principles that hurt most, and leave the others as declared guidance, without pretending they are checked.

## Alameda's sheet, with the five places filled in
This is the sheet from the day before, rewritten. The data is invented.

| Requirement | Claim | Evidence on 2.4 | Who judged | What brings it down | State |
|---|---|---|---|---|---|
| Only the core confirms | No screen confirms before the core's answer | 60 openings with the core switched off; zero confirmations | Rita, on a test run by Davi | A new screen or a new copy of the data | Compliant |
| Resending does not double | Two sendings of the same request create one account | The one from 2.3; in 2.4 the numbering of requests changed | Nobody yet | A change in the numbering | Proof from another version |
| Rule recorded | Every refusal keeps the rule and its date | 40 refusals; 11 without the rule | Rita | A change in the decision engine | Not compliant |
| Pausing entries | One button for new entries within 1 minute, without losing those half-way through | None | Nobody | A change in the entry queue | No evidence |

Notice three choices. The claim column replaced the name of the requirement with a sentence that can be false. The column "what brings it down" replaces the expiry date with an event. And the column "who judged" separates Rita, who concludes, from Davi, who ran the test.

The last two states stay apart on purpose. The NIST guide joins the two situations under one label, "other than satisfied", which covers both an anomaly that was found and a lack of sufficient information [@nist80053a, p. 31]. For a report with hundreds of controls that is a reasonable simplification. For deciding what to do this afternoon, it hides the difference between testing and repairing. If your tool has only two states, write the distinction in the comment.

## One claim, its reasons and what would try to bring it down
The sheet's fourth row is empty. Here is how Sônia, from audit, prepares it before any test. The claim is "Davi can stop new entries within one minute, without losing those that are half-way through".

| Reason that would support the claim | What would bring it down | Proof that answers it |
|---|---|---|
| There is a button, and it works | The button depends on the same system that will be in trouble | Press it with the accounts system switched off |
| The stop takes up to one minute | It takes one minute with 5 requests, and nine with 300 | Measure with a Friday's volume |
| Requests half-way through are not lost | The request is orphaned: neither refused nor completed | Count entries, completions and refusals; the total has to close |
| Davi can press it | Only two people have access, and neither is on call | Ask whoever is on call to do it, without help |
| It can be undone | On restart, the waiting requests all come in together | Restart with 300 waiting |

The table took twenty minutes and needed no tool. It moves the conversation from "did anybody test the button?" to five questions, of which only the first is about the button. The fourth is usually the one that fails, and no automatic test would ask it.

Notice too what it does **not** ask for. There is no screenshot, manual or access policy. Each proof exists because somebody can say what it would bring down.

## When two proofs contradict each other, the sheet stops
Evidence is more than what confirms. The American audit standard includes in its definition the information that **contradicts** what management claims [@pcaob1105, § .02]. And when two sources disagree, or when there is doubt about the reliability of one of them, the auditor has to do the work needed to resolve it and assess the effect on the rest [@pcaob1105, § .29].

In company practice, contradiction is usually resolved in silence: the good proof is kept and the other forgotten. Take an invented case at Alameda. The resend test passed, 200 out of 200. On the same day, customer service recorded a customer with two accounts. There are three honest ways out.

1. The complaint is from before 2.4. The contradiction disappears, and the date proves it.
2. The complaint is from 2.4, by a path the test does not take, such as opening through the app and the branch at the same time. The test was right about less than people thought. The claim has to shrink.
3. Nobody knows. The row goes back to "no evidence", even though the 200 tests are still there.

The third is the hardest to accept. One real case that contradicts the claim brings down 200 trials that confirm it, because the sentence said "no request". So the sheet gains a question that almost no template has: **what contrary news arrived this week, and from whom?** The answer is usually in customer service, in operations or in the branch, with people whom nobody invites to the compliance meeting.

## When not following the rule is the right decision
Foorthuis's second check accepts that a rule may go unapplied, provided its absence is justified in that place [@foorthuis2012, p. 101-102]. This bothers people who like scoreboards. If the team may be right not to comply, how do we tell a reason from an excuse?

Three tests help. They are the lesson's own.

**The motive test.** Read the column "why does it exist". If the motive is absent from the case, the rule has nothing to protect there. "Every query goes through the core system" exists because two screens contradicted each other in front of a customer. An internal report, dated, read once a month, does not reproduce that situation.

**The neighbour test.** If another team stood in the same place, would you accept it? When the answer depends on which team is asking, what is being assessed is how much you like them.

**The record test.** Will the team write the justification with a name under it, to be read a year from now? An excuse usually prefers a chat in the corridor.

If it passes all three, the right state is "does not apply", with the reason beside it, and **not** an exception. The difference changes the count of open exceptions. An organisation that records as an exception everything that does not apply produces a huge list, in which the ones that matter vanish. And one that records as "does not apply" what was an exception loses the deadline and the owner. If the "does not apply" list grows for the same rule, go back to the last row of the table of destinations: perhaps the rule was written too wide.

## Checking at the end is checking when it can no longer change
Foorthuis's process foresees three moments: after the business design, after the requirements and the system design, and at delivery [@foorthuis2012, p. 98-99]. The reason is economic. Architecture decisions become expensive to undo once they are built.

| Moment | What there is to look at | The right question | What can still be done |
|---|---|---|---|
| Business design | Rules, roles, promise | Was any agreed rule forgotten? | Almost anything, with a conversation |
| System design | Who talks to whom, where the data comes from | Does the design make complying possible? | Change the piece before writing it |
| Delivery | The system running | Does it comply? | Fix what is small; what is large becomes an exception |

A requirement that first appears in the third row arrived late, even if it is a good one. At Alameda, "the rule used is recorded" was in the agreement and nobody looked for it in the design. In September it would have cost one column. On the day before, it cost an exception, an owner and thirty notes a day.

## An exception: what it is, before what it needs
An exception is a decision to carry on **knowing** that the rule is not being met. That separates it from two neighbours. A **deviation** is non-compliance that nobody decided. A **change of rule** is the conclusion that the rule was wrong. All three look the same in the system and call for opposite actions.

| Situation | Who decided? | Is the rule still good? | What to do |
|---|---|---|---|
| Deviation | Nobody | Not known yet | Find out, and choose one of the two below or fix it |
| Exception | Whoever answers for the risk | Yes | Deadline, owner, compensation and end condition |
| Change of rule | Whoever maintains the architecture | No | Rewrite it for everybody and tell them |

The third row is the one companies forget. Foorthuis's process ends with two reports: one for the project, with its failures, and another for whoever looks after the architecture, with the weaknesses **of the architecture** [@foorthuis2012, p. 97-100]. If five teams ask for the same exception, the news is about the rule.

In 2021 Intel described how it handles waivers of its internal interface standards. The team applies on a form, with its reasons and an expiry date; whoever leads the technical committee approves or refuses and sets the date [@xu2021, p. 13]. It is an account by the person who runs the programme, with no measured result. Its value is in the design: **the date comes with the request**, and not afterwards.

### The paper, filled in
- **What is not being met.** The rule used is not recorded in some refusals (11 of 40 in the test).
- **Who is exposed.** People whose request was refused and who want to know why. Rita too, who signs the answer.
- **What compensates meanwhile.** A handwritten note, made the same day, by Tomé, with Rita checking ten cases a week.
- **Limit.** Up to 30 refusals a day. Beyond that, new entries are paused.
- **Owner.** Nádia, who has the power to put the fix in the queue.
- **Who disagrees.** Davi, who would have preferred to postpone. He thinks thirty notes a day will fail in the second week.
- **End.** 22 January 2027, or the version that records the rule, whichever comes first.
- **If it expires without a fix.** Pause new entries. Renewal needs the signature of somebody above whoever approved it.
- **How we will know it is over.** The test of the 40 refusals, repeated, with zero missing the rule.

The deadline of an acceptance can come from the defect itself. In Brazilian aviation, the time allowed to repair an item out of order depends on its category, set beforehand by people who know the part: three days, ten or 120, for example [@anac91012, p. 14]. The manager in a hurry does not negotiate the number. [aula:apetite] details that system.

The line most often absent from ready-made templates is the last but one. Without a written consequence, the expiry becomes a reminder in the calendar of somebody who is on holiday.

## Exceptions pile up in silence, and the sum is a queue
How many exceptions are alive at once? The number is arrivals times duration. Alameda approves four a month.

- If each lasts three months, there are on average $4 \times 3 = 12$ open.
- If each lasts nine, there are $4 \times 9 = 36$.

Nobody approved 24 extra exceptions. The deadline slipped, and the stock tripled on its own. So, to shrink the stock, shortening their life usually pays better than making the request harder.

Quantity is not the worst part. Two acceptable exceptions can be unacceptable together: the rule is not recorded, *and* the pause button has not been tested. Each was assessed on the assumption that the rest worked. The possible pairs grow quickly. With 12 open there are 66 pairs; with 36, there are **630**. Nobody reviews 630 pairs. The way out is to group them by what each exception weakens, such as "explaining a refusal" or "stopping quickly", and look at the groups with more than one.

## Brazilian law separates receiving from accepting
In public works and contracted services, the check has two stages. Law 14.133, of 2021, requires execution to be followed by appointed supervisors, who note in their own record everything that happens and tell their superiors, in good time, about what goes beyond their remit [@lei14133, art. 117]. Once the work is finished, acceptance is **provisional**, by whoever followed it, with a detailed statement and a check of the technical requirements. Then it is **definitive**, by an official or a committee that the authority appoints, with a detailed statement proving that the contract's requirements were met [@lei14133, art. 140, I].

Three details serve those who govern systems.

1. The object may be refused **in part** [@lei14133, art. 140, § 1]. The choice is not between everything and nothing.
2. Receiving does not end the builder's responsibility for soundness and safety [@lei14133, art. 140, § 2]. Architecture's "approved" should not transfer the blame to whoever approved either.
3. Unless otherwise stated, the tests required by technical standards are paid for by the contractor [@lei14133, art. 140, § 4]. Whoever delivers pays for the proof; whoever receives judges it.

The law applies to public contracts. What can be used outside them is the form, and applying it to a concrete case needs legal advice.

## Who settles each result
The last piece is knowing where each state on the sheet goes. The table is the lesson's proposal.

| Result | Goes to | How soon | What comes back |
|---|---|---|---|
| Compliant | The record | At once | Nothing; nobody meets |
| Proof from another version | The team | Before release | The test redone, or the note "this version did not touch it", signed |
| No evidence | The team and whoever checks | Before release | A test designed to fail |
| Not compliant, cheap to fix | The team | In this version | The fix and the test |
| Not compliant, expensive to fix | Whoever answers for the risk | Days | An exception with a deadline, or a refusal |
| The same failure in several teams | Whoever maintains the architecture | One cycle | The rule revised, or a shared piece that solves it |

The first row matters as much as the others. If the compliant case also needs a meeting, checking charges those who did it right.

# quebre
## What was measured: checking helps, and signing the standard does not
The best research we found on compliance with enterprise architecture is Dutch. Foorthuis and colleagues heard 293 people from 116 organisations, between October 2009 and May 2010. They asked which practices the organisation used and whether projects followed the architecture [@foorthuis2010, p. 6].

First, the good news: 65% said that projects follow the architecture frequently or always [@foorthuis2010, p. 10]. Then, what goes along with that. In a model published later, with the same data, four practices had their own link with compliance [@foorthuis2015, p. 17-18].

```svg alt="Four bars: 0.28 for assessing projects, 0.26 for managers explaining why, 0.19 for exchange with teams, and minus 0.11, to the left, for formal approval" legenda="Strength of the link with compliance, with the other practices taken into account. To the right, more compliance; to the left, less. Data from the survey of 293 people."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">What goes with compliance</text><path d="M110 50V232" stroke="#a9b7c6" stroke-width="1.5"/><text x="118" y="63" font-size="15" text-anchor="start" fill="#e6edf3">assessing projects</text><rect x="110.0" y="69" width="156.8" height="16" rx="4" fill="#6aaeff"/><text x="274.8" y="83" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">0.28</text><text x="118" y="107" font-size="15" text-anchor="start" fill="#e6edf3">managers explain why</text><rect x="110.0" y="113" width="145.6" height="16" rx="4" fill="#6aaeff"/><text x="263.6" y="127" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">0.26</text><text x="118" y="151" font-size="15" text-anchor="start" fill="#e6edf3">exchange with teams</text><rect x="110.0" y="157" width="106.4" height="16" rx="4" fill="#6aaeff"/><text x="224.4" y="171" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">0.19</text><text x="118" y="195" font-size="15" text-anchor="start" fill="#e6edf3">formal approval</text><rect x="48.4" y="201" width="61.6" height="16" rx="4" fill="#fb8b8b"/><text x="118" y="215" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">−0.11</text></svg>
```

Assessing projects has the strongest link. Almost level with it come managers who explain why it matters, and then exchange between architects and teams. The surprise is at the bottom: **formally approving the architecture** shows a negative effect once the other practices are taken into account. The authors suggest two explanations, bureaucracy and complacency, and tested neither [@foorthuis2015, p. 18]. Document templates showed no visible effect.

Together the four explain 29% of the variation in compliance. The rest lies in things the survey did not measure. And the benefit falls unevenly: the model explains 60% of the variation in the organisation's result and only 14% of the **projects'** [@foorthuis2015, p. 17]. The people who pay for being compliant are, in good part, those who least see it come back. Half of the answers, 51%, said that projects obliged to follow the architecture start more slowly [@foorthuis2010, p. 10].

::: limite Three reasons not to carry these numbers as law
**They are opinions.** Nobody measured systems. And opinions depend on the chair: 71% of those who create the architecture consider it a good instrument, against 53% of those who use it [@foorthuis2010, p. 11].

**It is a portrait, and not an experiment.** Organisations that assess projects may differ in many other ways. The authors themselves say that only a randomised trial would prove the cause [@foorthuis2015, p. 20].

**It is one country and one period.** The Netherlands, 2009 and 2010, before releasing every day became common. We looked for a recent repetition with the same design and did not find one.
:::

Other studies point the same way, with neighbouring questions. Wai Fong Boh and Daniel Yellin, in a survey of companies, found that using architecture standards helps to manage technology resources better, and that the way of governing influences that use [@boh2006]. On the less cheerful side, Kristian Hjort-Madsen followed about 12 cases in the government of the United States. Compliance and imitation drove adoption, and the work was transformed only when institutional forces favoured it [@hjortmadsen2007]. **It is possible to be compliant and stay the same.**

## Nimrod: the safety analysis that became a form
On 2 September 2006 a Nimrod aircraft of the Royal Air Force caught fire in the air over Afghanistan, after refuelling in flight. The 14 people on board died. An independent review, published in 2009, examined why nobody had seen the risk. The answer lies in a compliance document [@nimrod2009, p. 9-10].

Since 2002, military aircraft had needed a case that identified the catastrophic hazards and showed how each was controlled. The Nimrod's was drawn up between 2001 and 2005 by the manufacturer and the ministry's team, with a consultancy in the role of independent adviser. According to the review, a case prepared with care would have found the hazard and avoided the loss [@nimrod2009, p. 10].

What happened, in five scenes:

1. **The summary said more than the body.** The opening text concluded that the aircraft was acceptably safe. Inside, 43 of 105 hazards were still open [@nimrod2009, p. 242].
2. **Those who delivered did not say so.** At the handover meeting, the manufacturer gave the impression that the task was complete and did not disclose how many hazards were left open [@nimrod2009, p. 10].
3. **Those who received did not read.** The ministry's team signed off without examining the reports carefully [@nimrod2009, p. 11].
4. **Nor did the independent party.** The consultancy supported the sign-off without having read or checked the documents [@nimrod2009, p. 248].
5. **The proof was copied.** To close the remaining hazards, the same justification was repeated in 25 of them: there was a fire detection and suppression system. In 19 of the 25 places, that system did not exist. One of them was the place of the fire [@nimrod2009, p. 250].

The review describes a general malaise underneath it all: the belief that the aircraft was safe "anyway", because it had flown for thirty years. The task became paperwork [@nimrod2009, p. 10].

Read the five scenes as a test for your own sheet. Do the summary and the body say the same thing? Is whoever delivers obliged to say what was left open? Does anybody confirm that whoever signed has read it? Does the same sentence appear in many rows? The fourth question can be asked in two minutes, with a search for repeated text, and would have drawn attention to the 25.

The recommendation was for less volume. The review asked for a single, concise document that makes people think, is kept alive and stops being an archaeological collection of papers [@nimrod2009, p. 522].

## Brumadinho: the ruler chosen after the number
The second case is Brazilian, and it hurts. On 25 January 2019, dam I of the Córrego do Feijão mine, in Brumadinho, collapsed. The report by Brazil's labour inspectorate counts 270 deaths [@mte2019, p. 10]. The dam had a stability declaration in force, signed in September 2018.

The report retraces the path of the number. For the kind of collapse that caused concern, liquefaction, the consultancy calculated a safety factor of **1.09** in the most critical section. The technical reference used by the consultancies asked for at least **1.3**. A panel of specialists brought together by the mining company itself, in December 2017, had adopted 1.3 [@mte2019, p. 72, 86-87].

```svg alt="Number line with the calculated factor 1.09 between the adopted minimum, 1.05, and the reference minimum, 1.30" legenda="The calculation is the same. The choice of minimum decided the declaration. Values from the labour inspectorate report on Brumadinho."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">One number, two rulers</text><path d="M30 130H384" stroke="#a9b7c6" stroke-width="2"/><path d="M90 78V150" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><text x="90.00000000000004" y="172" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1.05</text><path d="M340 78V150" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><text x="340.00000000000006" y="172" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">1.30</text><circle cx="130" cy="130" r="8" fill="#facc15"/><text x="134.00000000000009" y="112" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">1.09</text><text x="90.00000000000004" y="66" font-size="15" text-anchor="middle" fill="#fb8b8b">adopted</text><text x="340.00000000000006" y="66" font-size="15" text-anchor="middle" fill="#34d399">reference</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b">On the left ruler, it passes.</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#34d399">On the right one, it does not.</text></svg>
```

The Brazilian standard set no minimum for this case. The consultancy then wrote that any value above 1 would be enough in principle and, leaning on an article, adopted 1.05. As 1.09 is greater than 1.05, the dam was declared stable. In the inspectorate's view, the article cited compared methods of calculation and did not deal with acceptable minimums at all. The same consultancy used 1.3 on other dams of the same company [@mte2019, p. 85-87].

The other side needs to be heard. In the administrative case brought by Brazil's comptroller general, the consultancy denied fraud. It said that the standard did not give the number, that its calculation was more conservative than those of earlier audits and that it recommended precautions. The comptroller did not accept the argument, imposed a fine in 2023, and in November 2024 the technical area proposed keeping the decision [@cgu2024, p. 2-3, 25]. We did not find the later outcome, and we do not deal here with the criminal case.

For those who check systems, the lesson fits in an order. **First the ruler, then the measurement.** If the limit is chosen when the number is already on the table, almost any number passes. That goes for "acceptable response time", "minimum coverage" and "reasonable deadline". Two protections cost little: the date on which the limit was written, visible on the sheet, and the rule that changing the limit needs the same signature that created it.

The other point is about incentives. Whoever certifies is chosen and paid by whoever is certified. The Indian experiment that measured this effect, told in [aula:duedil], changed only the arrangement, with an auditor drawn by lot, paid from a common fund and subject to surprise checks. False declarations of compliance fell by 80% [@duflo2013, p. 4].

## A waiver from 1983, and what it did not say
The third case serves to read a real exception, with paper and signature. The space shuttle programme had a general rule: every flight system, save a few listed cases, had to remain capable of ending the mission safely after a failure [@rogers1986c6, p. 127]. The rocket joints had two sealing rings, and the second counted as the backup of the first.

In December 1982, tests convinced management that the second ring stopped working as pressure rose. The part's classification changed: no backup, with loss of the vehicle in case of failure. From then on, the part no longer met the general rule. On 28 March 1983 a waiver was approved, less than a week before the next flight [@rogers1986c6, p. 126-128].

What the commission that investigated the 1986 accident found in the paper and around it:

- **A belief outside the document.** Several managers thought that the backup failed only in extreme cases of measurement. That caveat appears neither in the critical items list nor in the waiver [@rogers1986c6, p. 127]. Whoever read the paper would not know that the disagreement existed.
- **A side path.** The waiver went round the programme's formal board, although its representatives signed it [@rogers1986c6, p. 128].
- **Two versions of the hurry.** People involved said that it was approved so that the flight could leave. The person who signed denied the link [@rogers1986c6, p. 128].

Three years later, one of those joints failed and the Challenger was destroyed. The waivers of 1985, flight by flight, are another story about the same part, told in [aula:apetite].

Compare it with Alameda's paper. The waiver had an object and a signature. From what the commission describes, the **disagreement** about the risk was not written down, and in the passage we read we saw neither a deadline nor an end condition. An exception should carry a line for that: *who disagrees, and about what*. It is the cheapest line on the form, and the only one that tells the next person that the matter is not closed.

## The rubber stamp has a theory, and it explains why it survives
Why do intelligent organisations keep checks that nobody takes seriously? The sociology of organisations answers with one word: **decoupling**. The formal practice exists to show outsiders that the house is serious, and the real work goes on beside it.

Olivier Boiral studied nine Canadian organisations certified to the environmental standard ISO 14001. In most of them, daily life ran somewhat apart from what the system prescribed, and people had a vague idea of it. There were real improvements, mostly technical and administrative [@boiral2007]. Deepa Aravind and Petra Christmann went to the result. On average, certified facilities had no different environmental performance from uncertified ones. Those that had **implemented it well** did [@aravind2011]. The certificate did not tell one from the other.

In Brazil, Dennis Taquemori's master's dissertation, at PUC-Rio, listened to ISO 9001 specialists and described certification as a ceremony in which people seek the certificate with the least possible effort. Among the gaps: audit by sample, conflict of interest, inexperienced auditors and ambiguous requirements [@taquemori2009, p. 93]. Another dissertation, by Marcus Cunha, at IDP, redid the assessment that the comptroller of the Federal District had made of a company's integrity programme. The body had declared the programme effective. The author disagreed on two pillars: there were tasks set for the directors that were never carried out, and the training did not mention corruption, although it was in the company's own risk matrix [@cunha2024, p. 84-85]. It is one case, read by one author. The kind of failure is what interests us: **the existence of the document was checked, and its content was not**.

Patricia Bromley and Walter Powell add a second decoupling, a more treacherous one. In the first, the rule exists and is not followed. In the second, the rule is followed to the letter and **nobody knows whether it leads to the goal**. According to them, this type has been growing, and it brings ever more complex structures, permanent reform and resources diverted from what matters [@bromley2012].

For architecture, this calls for two questions instead of one. "Are we doing what the rule says?" And "is what the rule says making anything better?". The compliance sheet answers only the first.

## So is checking theatre? Not when it is real
It would be comfortable to stop at the rubber stamp. The strongest evidence, however, is on the other side, and it comes from lotteries.

In California, David Levine, Michael Toffel and Matthew Johnson compared 409 companies drawn for a workplace safety inspection with 409 similar ones that could have been drawn and were not. The inspected ones had **9.4% fewer** injuries (95% interval: from 2.1% to 17.7%), with the cost of injuries 26% lower. No loss of jobs, sales or survival appeared [@levine2012].

In Brazil, Eric Avis, Claudio Ferraz and Frederico Finan studied the federal programme that drew municipalities by lot for audit of their use of funds. Having been audited before reduced later corruption by 8%, and raised the chance of legal action by 20%. The authors' interpretation is that the perceived cost of being punished weighed [@avis2018].

What separates these checks from the rubber stamp? In both studies, somebody from outside went to the place, the choice did not belong to whoever would be looked at, and the finding had consequences. These are three features that a company can copy on a small scale. The comparison between the cases is the lesson's own; no study tested the three separately.

## A bank that changed its way of controlling three times
Commerzbank, in Germany, lets us see the choice between formal and informal control over time. Researchers and the architecture team itself described ten years, from 2008 to 2018 [@beese2022].

**Crisis and merger, 2008 to 2011.** With little money and a clear target, joining two banks, hard control worked: centralised budget, target design, oversight by managers. Before that, architecture was seen as an ivory tower [@beese2022, p. 6-7].

**Rebuilding, 2012 to 2016.** With the target less sharp, the team concluded that guidance cannot be imposed through drawings of the future alone. It began to consult, take part and discuss in committees. Projects started to ask for help of their own accord [@beese2022, p. 8].

**Going digital, 2016 to 2018.** Demand grew so much that there were not enough architects, and formal roles and processes came back, for instance to handle disagreements [@beese2022, p. 8].

The article concludes that no set of controls is right for ever: there is the one that fits the moment. Two reservations. Those who tell the story are, in part, those who lived it, and the success of the merger has many causes besides architecture. And no number compares the bank with another that chose differently.

For Alameda, the question that remains is one of timing. On the eve of a launch with money and identity in it, the hard sheet makes sense. A year later, with the team asking for help before it designs, the same sheet may be what drives it away.

## Who pays for the check
**Small teams.** A sheet of forty rows costs the same for whoever maintains one system and for whoever maintains twenty. Divided by size, it is a regressive tax.

**People who do not write well about what they do.** Checking by document measures writing. A careful, laconic team comes out worse than a careless, eloquent one. Accept a live demonstration as evidence, and do the recording yourself.

**Whoever found the problem.** If the red row turns into blame, the next one will be green. Nádia, in the first pass, replaced "everything is done" with four rows that looked worse. If she is punished for it, that will be the last honest sheet the bank receives.

**Whoever is outside.** In most exceptions, the person who signs is not the person who suffers. The customer whose request was refused without explanation was not in the meeting.

## The person who checks also wants it to pass
Three messages reached Rita on the same afternoon, at Banco Alameda. Version 2.5 is a day away.

*From Bartira, director of channels:* "I'm counting on you. The campaign is already paid for."

*From Nádia, the team's lead:* "I've sent the sheet. Feel free to press hard."

*From the targets system:* "Launch of digital account opening by the 30th: 30% of your annual appraisal."

The third message is the one that matters, and it was automatic. When the target was created, in January, someone wanted risk and channels to "row together". It was a good intention. The result is that the "who judged" column on the sheet will be filled in by a person who loses money if she writes "non-compliant".

### Rita doesn't have to be dishonest to get it wrong
Don Moore, Philip Tetlock, Lloyd Tanlu and Max Bazerman wrote about auditing after a series of scandals in the United States. They call the mechanism **moral seduction**: professionals are often unaware of how far a conflict of interest has already changed their judgement [@moore2006]. It is a theory, resting on earlier research. The article doesn't measure a compliance sheet.

The most common way out is to declare it: "please note that I have a target on this launch". Daylian Cain, George Loewenstein and Don Moore showed that the warning can fail on both sides. People who hear the advice discount it less than they should. And the adviser, having given the warning, may feel free to exaggerate more [@cain2005]. We read the abstracts of both papers. In the experiment, people advised strangers. Rita and Nádia have known each other for six years, and the effect could be larger or smaller.

A narrow rule is left for this lesson: **declaring the conflict is the start of the remedy.** What remains is to change who judges, or to change what that person gains.

### Who could sign in her place?
The list is short, and every name has a defect.

- **Iara**, the architect, spent two afternoons designing with the team. She would be judging her own design.
- **Sônia**, from audit, has no target on the launch. But she will audit this process in March, and whoever decides now cannot examine it later.
- **Otto**, from credit risk, has no interest in it, and no knowledge of account opening. He would need a day.
- **Rita** knows everything and has the target.

She proposed splitting in two the work that the sheet had joined. Rita gathers the evidence and tries to bring it down, because she knows where to look. Otto reads the claim, the evidence and the counter-evidence, and writes the state of each row alone. If the two disagree, the row goes up with both opinions, and the person who answers for the risk decides.

**The price.** The version went out a day and a half late. The campaign ran for a morning with a "coming soon" notice. Otto let through a row that Rita would have found odd, and she pointed it out under her own name, as information, without changing the state. Bartira asked, in front of others, whether risk "no longer trusted anybody".

Rita answered: "I trust Nádia. I'm the one who gains if it passes. Your launch is better protected today than it was yesterday, because nobody will be able to say I closed my eyes."

::: exercicio Who can't sign
Choose a check, real or fictional. For three people who could judge, write what each one knows, what each one gains if the result is positive and what each one will have to examine later. Then divide the work, and write the sentence with which you ask to step out of one of the parts.
:::
::: solucao
An example with a cloud supplier. Lena, who chose it, knows the contract and will be praised if it goes well: she gathers the evidence. Ravi, from another department, knows little and gains nothing: he writes the state. Aldo audits in six months: he stays out. The sentence: "I'm the one who recommended this supplier, and its success counts in my appraisal. I'll show everything I know, including what worries me. The verdict has to come from someone else."

**Marking, from 0 to 5.** Treats the gain as a fact of the post, without accusing anyone's character (1). Finds at least one gain that isn't money (1). Sees the conflict of whoever will audit later (1). Separates gathering evidence from giving the state, without losing the knowledge (1). Says what the division costs (1).
:::

**One step up.** A principal puts a row on the sheet before there is a quarrel: "who judges, and what they gain if it passes". A director looks at the table of targets. Bartira asked for shared targets in the name of partnership, the director of risk agreed, and neither asked who would be left to say no. A shared target suits the people who build. For the people who check, the right target is another one, and the two of them can still write it in this cycle: the defects found before customers find them.

## When not to check
Do not check what can be undone in minutes and does not touch people outside. Do not check a second time with the same method and the same person. Do not create a check for a rule nobody can justify: mend the rule. And do not ask for evidence that you are not going to read. The fourth is the hardest to keep, and the most respectful to whoever produces the proof.

# agora
## For Monday: one sheet in forty minutes
1. **Choose one version that goes out this week.** One. Write its number at the top.
2. **Copy the agreed requirements.** Do not invent new ones today. If none is in writing, stop here: that is the discovery of the day.
3. **Turn each into a sentence that can be false.** "Two sendings of the same request create one account."
4. **For each sentence, write what would bring it down.** If nobody knows, the sentence is still vague.
5. **Fill in the evidence with what exists.** Leave blank what does not. The blank is information.
6. **Ask another person to fill in the state column alone.** Compare it with yours. The rows on which you disagree show badly written rules, and not bad teams.
7. **Choose one row to try to bring down.** The one with the greatest loss, and not the quickest.

In the first months, measure two things: how many rows changed a decision, and how many people disagreed about the state. If in three months no decision has changed, the sheet has become a rubber stamp, or the requirements are the wrong ones.

## Sentences for the difficult conversation
- To the tired team: "I believe you. I want somebody who has never met you to be able to believe you too."
- To whoever is in a hurry: "We can go up today with three proven rows and one signed exception. Who signs?"
- To whoever demands everything green: "An all-green sheet worries me more. What did we try to bring down?"
- To whoever wants to renew for the third time: "What has changed since the last renewal? If nothing has, perhaps the rule is wrong. Let us discuss the rule."

## A fifteen-minute review, the way it might sound
The dialogue is fictional. Nádia brought the sheet; Rita checks; Sônia looks on.

- **Rita:** I will read only what is not compliant. I start with the pause. What is missing?
- **Nádia:** The test. Davi presses it at three this afternoon, with 300 requests in the rehearsal queue.
- **Rita:** Who presses it at nine at night?
- **Nádia:** Whoever is on call. Today it is Lúcia, and she has no access. I found that out now, talking to you.
- **Rita:** Then the test is with Lúcia. And the recorded rule?
- **Nádia:** It will not be ready. I ask for an exception until 22 January, with handwritten notes.
- **Rita:** How many refusals a day can a person note without mistakes?
- **Nádia:** Tomé said thirty.
- **Rita:** Thirty is the limit. At thirty-one, we pause. Will you write that down?
- **Sônia:** One question. Of the compliant rows, which did you try to bring down?
- **Nádia:** The core system one. We switched the core off in the middle of an opening.
- **Sônia:** That is what I wanted to hear.

Nobody read the green rows aloud. The most important finding, Lúcia's access, came from a question about people. And the exception gained a number that somebody can count.

## Exercises
::: exercicio 1. Find the empty place
Say which of the five places is missing in each sentence. (a) "The customer record module is compliant, we tested it yesterday." (b) "Version 3.1 meets the data policy, according to the report." (c) "Rita approved version 3.1 against the May rule, on the basis of 80 queries."
:::

::: solucao
(a) The version, the rule and who judged are missing. "Yesterday" is a date, and not an object. (b) The evidence is missing: "the report" is where it would be, and the sentence does not say what was observed. The dated text of the rule and who concluded are missing too. (c) It is the best of the three. The validity is missing: what would bring the approval down. It is also fair to ask whether the 80 queries were drawn by lot or chosen.
:::

::: exercicio 2. Eighty screens
The bank has 80 screens that show a balance. You suspect that four read from a copy. (a) With 20 screens drawn, what is the chance of meeting none of the four? (b) How many are needed for that chance to fall to 5%? (c) The directors say that one wrong screen is already unacceptable. What changes?
:::

::: solucao
(a) $\binom{76}{20} / \binom{80}{20} \approx 31\%$. (b) Forty-two, more than half. (c) The method changes. For a single screen, the chance of missing it with $n$ drawn is $(80-n)/80$, and getting to 5% takes 76 of the 80. Look at them all, or block access to the copy and see what breaks. The second option proves more, because it also catches the screen that nobody put on the list.
:::

::: exercicio 3. The fifth round
In the example of the test rounds, the team proposes a fifth, identical to the previous four. (a) What is it worth? (b) What if, instead, they call in somebody from outside, with other data, who costs 9 thousand and would find the defect 80% of the time? Suppose that person's look is independent. (c) From what loss does that person pay for themselves?
:::

::: solucao
(a) The suspicion is 0.636%. It is worth $0.00636 \times 0.6 \times 500 \approx 1.9$ thousand, and costs 4 thousand. It does not pay. (b) It is worth $0.00636 \times 0.8 \times 500 \approx 2.5$ thousand, less than 9 thousand. It does not pay either. (c) $9 / (0.00636 \times 0.8) \approx 1{,}770$ thousand, or 1.8 million reais.

The complete answer distrusts the premise. The four rounds lowered the suspicion to 0.6% only if they really were independent. If they were the same round repeated, the suspicion is still 9.1%, and the outsider is worth $0.091 \times 0.8 \times 500 \approx 36$ thousand. **The value of the new look depends on how much the old one was repeated.**
:::

::: exercicio 4. Forty requirements, twenty-two versions
A team releases every working day, 22 times a month. It has 40 requirements, and each manual check takes half an hour. (a) How many hours a month does it cost to repeat everything for each version? (b) Each version touches four requirements on average, and the team always wants to repeat the five most serious. How many hours now? (c) What new risk has appeared?
:::

::: solucao
(a) $40 \times 0.5 \times 22 = 440$ hours, almost three people full time. (b) $(4 + 5) \times 0.5 \times 22 = 99$ hours, assuming that the groups do not overlap. (c) The system now depends on somebody saying correctly what the version touched. A mistake in that list does not show on the sheet. A cheap remedy is to draw, each week, three requirements declared "not touched" and check them anyway. If one fails, it is the list that does not deserve trust.
:::

::: exercicio 5. When zero tolerance misses the target
Show that, with a sample of $n$ items and no defects tolerated, the chance of rejecting work with a defect rate $p$ is $1-(1-p)^n$, and that this chance grows with $n$ for any $p > 0$. Then explain why that makes the sentence "let us increase the sample and keep zero tolerance, to be safe" dangerous.
:::

::: solucao
The work is accepted only if all $n$ items are good. With independent items the chance is $(1-p)^n$, and rejecting is the complement. As $0 < 1-p < 1$, the power decreases as $n$ grows, and rejection grows for any $p > 0$, including the acceptable ones.

With $p = 1\%$, 22 items reject 20% of good work; 100 items reject 63%. Increasing the sample without touching the tolerance brings the rule closer to "no defects in the world". If that is the real requirement, say so and pay for it. If it is not, raise $n$ **and** $c$ together, as in the table of plans.
:::

## A qualifying question: three dossiers and one signature
::: exercicio 6. What you sign on Friday
You answer for architecture at Alameda. Three teams ask for release. There is time to examine only one in depth today.

- **Pay team.** A sheet with 38 rows, all compliant. Twenty-nine carry the same sentence: "validated in the test environment". The team has never had an incident. The version changes the way interest on late payment is calculated.
- **Notices team.** A sheet with 12 rows: eight compliant, three without evidence, one not compliant (the notice does not reach people who turned notifications off). It asks for a 30-day exception. It is the third renewal of the same item.
- **Open team.** A sheet with 15 rows: 14 compliant and one proof from another version. The response-time limit, which used to be 2 seconds, appears as 4 seconds, with no date. The test measured 3.1.

Decide, for each, what you sign, what you refuse and what you ask. Say which you examine in depth and why. There is more than one defensible answer.
:::

::: solucao
**One defensible answer.** Examine **Pay**. It is the prettiest sheet and the one with the greatest possible harm: wrong interest hits many people, in money. The sentence repeated in 29 rows is the sign that the Nimrod review teaches us to look for. The clean history does not speak about today's change. I ask for three rows at random, with the evidence opened in front of me, plus the interest case worked out by hand by another person. If the three hold, I sign. If one falls, the whole sheet goes back.

**Notices.** I release the eight. For the three without evidence, I ask whether they can be tested today; if not, they leave this version. I refuse the third renewal *in the form it came*. Three identical requests point to a wrong rule or a fix nobody is going to make. I ask for a meeting about the rule: does the person who turned notifications off want to receive it at all? If the notice is mandatory, the channel has to be another.

**Open.** The number 3.1 passes at 4 and does not pass at 2. Before discussing performance, I want to know who changed the limit, when and why. If the change came before the measurement, with a reason, I sign once the old proof has been redone. If it came afterwards, the limit of 2 holds, and the team asks for an exception.

**Another defensible answer** examines Open, arguing that a moved ruler contaminates every future decision, while the interest calculation can be corrected and refunded. Whoever chooses this path has to say who refunds the money, and how soon.

**Marking criteria.** High weight: separating possible harm from the look of the sheet; noticing the repeated sentence, the renewal and the undated ruler; giving each case a destination and a name. Medium weight: proposing proof that can fail; treating the rule as a suspect in Notices. Marks are lost by whoever rewards the green sheet, punishes Notices for having been honest or asks for "more documentation" without saying which decision it would change.
:::

## A research project that fits in one term
**Question.** Does writing the "no" of each rule raise agreement between assessors?

**Design.** Choose eight principles from one organisation and four project documents. Rewrite four principles with the table from the part "Line by line" and leave four as they are; in half of the pairs, swap the sets. Invite twelve people, in six pairs, who assess without talking.

**Measure.** Agreement by principle, with kappa and also with the plain percentage, because kappa becomes unstable with few scores. Time spent. How many principles each person said they could not assess.

**Threats to validity.** Whoever rewrites knows the documents and may write the rule to suit them: ask somebody who has not seen them to do the rewriting. The pairs learn from one document to the next: draw the order by lot. Agreeing is not being right: two people can be wrong together. For that, include two planted deviations and count who found them.

**What would already be a contribution.** Repeating the 2012 test with more than one pair, in another organisation, and publishing it even if nothing changes.

# lembrar
## What is firm, what was measured and what is a choice
**It is arithmetic, and does not change with opinion.** The chance that a sample finds no deviations, the price of zero tolerance, the loss of value of the second proof when it repeats the first. What may be wrong are the numbers that go in.

**It was measured, with limits.** Assessing projects goes along with higher compliance, in the opinions of 293 people in the Netherlands. More checkable rules raised agreement between two assessors. Inspection with a lottery and consequences reduced injuries in California and corruption in Brazil. The certificate, on average, did not tell facilities apart.

**It is this lesson's judgement.** The definition with five places, the table of destinations, the separation between deviation, exception and change of rule. Replace them if you find better ones.

## Should the machine check everything?
There are two sides with good arguments.

On one side, those who write automatic checks say that manual checking arrives late, tires and varies with the person. What runs at every version does not forget. That is the position of [aula:fitness], and there the proof hardly ever ages, because it is redone by itself.

On the other, Foorthuis suspected that the principles that matter most are too abstract for a machine, and that what can be verified tends to be secondary [@foorthuis2012, p. 109]. A German study with 17 software architects came close to this by another route. The people interviewed concentrated on the large decisions, about style and structure, and left the small ones to the teams [@schroder2018, p. 13-14]. Tools are good at the small ones.

Leo Pruijt measured by how much. In his thesis, at the same university as Foorthuis, he tested eight tools that check whether code follows the architecture as designed. All of them helped. None handled, together, the three commonest ways of organising a system, and compound rules had to be broken into pieces with no link between them [@pruijt2015, p. 41]. These are tools from 2015 or earlier, and the finding ages. The warning stays: the rule the machine checks may be a smaller version of the one the architect wrote.

The dispute has changed since then, because programs that read natural language now give opinions on documents. That does not settle it. An automatic opinion also needs the five places, and "who judged" becomes harder to fill in: a machine answers for nothing. The lesson's suggestion is to use it to **search**, for instance for repeated sentences, undated rows or an altered limit, and to keep the conclusion with a person who signs.

## Open questions, and how to attack each
**Does checking cause compliance, or do serious organisations do both?** Method: draw by lot, among similar projects, which get a full assessment and which get a light one. Data: deviations found by an outside team six months later. Threat: projects talk, and the light group prepares as if it were the full one.

**Why does formal approval show a negative effect?** The authors suggested bureaucracy and complacency. Method: follow organisations that began to approve, or stopped, and interview teams before and after. Threat: whoever formalises usually does so because something was already going badly.

**How long does a proof last?** This lesson's 10% per version was invented. Method: take a year of versions, repeat old tests and count how many stopped holding, by type of requirement. The data exists in any company that keeps versions. We did not find such a study published in the search we made.

## What would make this lesson change its advice
If a randomised trial showed that assessed and unassessed projects end up with the same deviations, the main advice would fall, and the money would go to helping teams. If a study showed high agreement between assessors on abstract rules, rewriting with the "no" would lose its point. And if the cost of redoing every proof gets close to zero, the discussion about samples and validity will be left for the requirements that only people judge.

## To take away
- A claim of compliance has five places. The one most often empty is "who judged, and by which criterion".
- Write the ruler before the measurement, and keep the date of both.
- Ask how much the next check can change. Sometimes the answer is four; sometimes, none.
- Another person is worth more than another time.
- An exception has an owner, a scope, an end and what happens if it expires. Five identical requests are news about the rule.
- A sheet with one true red row is worth more than an all-green one that nobody tried to bring down.
