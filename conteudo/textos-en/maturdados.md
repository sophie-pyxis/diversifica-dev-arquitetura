# ideia
## A maturity score makes three claims at once
"We are at level 3 in data" looks like a measurement. It is a package of three claims, and each needs a different kind of evidence.

1. **There is something being measured.** Two outsiders, with the same evidence, would arrive at the same 3.
2. **The levels have an order.** Whoever is at 3 has been through 1 and 2, and 4 is the next step.
3. **Climbing pays.** Organisations at level 4 decide better, make fewer errors or spend less *because of* it.

The first is a question of measurement. The second is a theory about how organisations change. The third is a claim about cause. A model may be right about the first and wrong about the other two. Those who sell the model usually prove the first, if they prove anything, and leave the others implied by the shape of a ladder.

::: definicao Signal and score
A **signal** is a narrow statement that an outsider checks in minutes, with a record that already exists: "the last decision by the owner of this data has minutes from the last 90 days". A **score** is an ordered label that sums up several signals or opinions. The signal can be false. The score, on top of that, can be vague.
:::

Where the ladder came from, who criticised it in the 1980s and what happened when it reached software is told in [aula:crawl]. The trouble with doing arithmetic on levels is in [aula:ajuste14]. Here the question is another: faced with a diagnosis of **data**, what can you believe, and what should you look at instead?

## What research supports and what is market custom
The table gives the lesson's conclusions in advance. Each line is argued for somewhere below.

| Common claim | What I found | Standing |
|---|---|---|
| "There are five levels" | A tradition inherited from industrial quality. There are models with four, five and six, and no study I read tested the number | custom |
| "Governance first, then quality, then analysis" | The order can be tested with data. Those who tested it in software and in analytics systems had to *estimate* the order instead of assuming it | custom, until tested in your case |
| "The model has been validated" | It usually means that specialists thought it was good | custom |
| "Self-assessment shows where we are" | It ranks reasonably who is ahead on one theme, and gets wrong which theme an organisation is strong in | partly supported |
| "The more mature get better results" | There is an association in some studies and none in others. Almost everything is a snapshot of a single moment | open |
| "Management practices checked by outsiders go with performance" | Many countries, nearly two decades, one experiment | supported |
| "Level 5 is the goal" | No study I read supports it | custom |

The last line but one is the foundation of this lesson. What has support is looking at concrete **practices**, with **an outsider** giving the score. It is almost a description of Dirce's work.

## Why there are so many models, and why they look alike
The supply is large. When the British government wanted a data maturity model, it began by surveying the existing ones in the public, private and voluntary sectors. It found the landscape vast and heavily populated, concluded that none served completely and adapted one that had been made for charities [@govmaking2022]. In Brazil, each new dissertation on the subject tends to end in one more model. Magno Correia, at the Catholic University of Brasília, started from the available models to propose unified dimensions and stages, validated with a group of specialists [@correia2022, p. 7]. Luis Cardoso, at the University of Brasília, read 22 studies and proposed another, with six levels [@cardoso2025, p. v].

The models look alike because they descend from one another. They usually include strategy, roles, quality, architecture, people and use. The resemblance gives a false impression of scientific consensus: five models that agree may share a grandparent, the single-source problem treated in [aula:conflitonumero].

Antony Pradervand, in a 2026 paper on small and medium-sized enterprises, lists the effects. The well-known models assume large-company governance, formal roles and extensive documentation, and the use of points and indices produces what he calls false precision [@sme2026, p. 2]. His proposal is to drop the score: describe in words what exists under each theme. It is a paper on method, with no test of results, and the author says so.

Researchers from five countries who compare digital maturity assessments in hospitals come close to the same complaint. The work usually rests on self-reporting, is expensive and has little academic involvement. Independent validation is missing, and there is little evidence on how the dimensions relate, so that the assessment does not support recommendations [@cresswell2025]. It is an expert viewpoint, not an experiment.

## Why people climb a ladder nobody has tested
If the foundations are weak, why do so many organisations adopt these models? The sociology of organisations has an answer that calls nobody naive.

John Meyer and Brian Rowan proposed, in 1977, that many formal structures exist because society expects to see them. Adopting them brings legitimacy and resources. So that the structure on display does not get in the way of the work, the two are separated, and in place of inspection there is a rule of confidence and good faith [@meyer1977]. Read beside the credit union's case, this idea explains a detail: before Dirce, nobody had asked to see. Asking sounds like distrust.

Paul DiMaggio and Walter Powell described, in 1983, three forces that make organisations alike: pressure from those with power over them, imitation when there is uncertainty, and the shared training of professionals. None of the three guarantees more efficiency [@dimaggio1983]. All three are visible in data. The law makes demands. Nobody knows for certain what works, and the admired company gets copied. And the people in the field have read the same guide. I read the abstracts of both, and the application to data is this lesson's.

The theory does not say that the model is useless. It says that the **adoption** of a model is not evidence in its favour. "The whole industry uses it" describes the industry.

## A profile, not a height
Think of a person who swims well, runs badly and cooks very well. Asking for their average height in "competence" helps you choose neither the dinner nor the race.

The same applies to data, and there is a short proof. Suppose five practices, each present or absent, and a score equal to the number of practices present.

::: teorema When the score tells the whole story
If the practices form a ladder, that is, if nobody has practice $k$ without having all the earlier ones, the score determines the profile. If any combination is possible, a score $s$ on $n$ practices is compatible with $\binom{n}{s}$ profiles, and only the scores $0$ and $n$ determine the profile.
:::

::: demonstracao
With a ladder, whoever has score $s$ has exactly the first $s$ practices: if one of them were missing and a later one were present, the rule would be broken. Without a ladder, choosing a profile with score $s$ means choosing which $s$ of the $n$ practices are present, and there are $\binom{n}{s}$ ways. That number is 1 only for $s = 0$ and $s = n$.
:::

With five practices, a score of 3 fits 10 profiles. With the credit union's five signals, each from 0 to 3, an average of 2 fits **101** different combinations. Several have a zero for access to personal data, like the comfortable report in "Break it on purpose".

The score is only valid as a summary if the ladder exists. And the ladder is a hypothesis about the world, which can be tested. The section "Line by line" runs that test.

```svg alt="Two branches with an average of 2.0. North has 2 in all five signals. South has 3, 3, 2, 0 and 2" legenda="Compare the rows, then the last line. The averages are equal, and only one of the branches has nobody watching access. A single number cannot tell the two apart."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="236" y="26" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">North</text><text x="336" y="26" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">South</text><text x="16" y="57" font-size="15" text-anchor="start" fill="#e6edf3">owners</text><circle cx="196" cy="52" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="52" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="52" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="52" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="52" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="52" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><text x="16" y="91" font-size="15" text-anchor="start" fill="#e6edf3">definitions</text><circle cx="196" cy="86" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="86" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="86" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="86" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="86" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="86" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><text x="16" y="125" font-size="15" text-anchor="start" fill="#e6edf3">errors</text><circle cx="196" cy="120" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="120" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="120" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="120" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="120" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="120" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><text x="16" y="159" font-size="15" text-anchor="start" fill="#e6edf3">access</text><circle cx="196" cy="154" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="154" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="154" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="154" r="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="328" cy="154" r="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="360" cy="154" r="10" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="16" y="193" font-size="15" text-anchor="start" fill="#e6edf3">use</text><circle cx="196" cy="188" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="228" cy="188" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="188" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><circle cx="296" cy="188" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="328" cy="188" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2.5"/><circle cx="360" cy="188" r="10" fill="none" stroke="#475569" stroke-width="2.5"/><text x="16" y="236" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">average</text><text x="228" y="236" font-size="19" text-anchor="middle" fill="#6aaeff" font-weight="700">2.0</text><text x="328" y="236" font-size="19" text-anchor="middle" fill="#c084fc" font-weight="700">2.0</text></svg>
```

## What belongs to the neighbouring lessons
**Data culture** asks which rules nobody wrote down; it is in [aula:cultura]. **Diagnosis** brings together pains, decisions and a baseline for starting a programme; it is in [aula:diagnostico]. **The DAMA guide** organises the field's themes; it is in [aula:dmbok]. This lesson looks after Dirce's question: *how to know how a practice stands without asking the department to praise itself*.

# imagine
## The brake answers better than the owner, and the bicycle hides its use
The image is right about the gesture. Squeezing the brake accuses nobody, takes seconds and points to the repair. A good signal has all three qualities.

It misleads on three points.

**The bicycle stands still for the examination.** A data department notices that it is about to be looked at. If the visit has a date, the brake gets adjusted the day before. The section "Watch it unfold" brings a study of this in hospitals.

**Brake, chain and tyre are for everyone.** Every bicycle needs all three. A laboratory of five people does not need a committee with monthly minutes. The right signal depends on what the organisation does, and copying another's list means copying the wrong bicycle.

**The examination does not say where anyone is going.** A flawless bicycle may spend the year in the garage. Practices in good order do not prove that anyone decides better. That link, from signal to result, is the weakest one in every model, and the lesson returns to it with numbers.

# preveja
## Where self-assessment is right and where it goes wrong
The first pass showed three departments that gave themselves scores that were too high. Research tells a more nuanced story, and it is worth getting it right, because "people overrate themselves" has become a cliché.

David Dunning, Chip Heath and Jerry Suls reviewed studies on how people assess themselves. The relationship between the score someone gives themselves and their real performance goes from weak to moderate, and on average people place themselves above what the data show [@dunning2004]. These are individuals, in health, school and work. Departments in a company are something else.

In 2026, direct evidence on organisations came out. England's association of local governments and the Department for Education asked 110 of the 151 local councils about the data maturity of their children's services. Each gave itself a score from 1 to 5 on five themes. The researchers worked out another score from the answers to concrete questions in the same survey [@lga2026, p. 9, 47].

**Within a theme, people place themselves in the right order.** In strategy and governance, the weakest fifth by the worked-out score gave itself 2.8, and the strongest fifth 3.6, with a steady rise between them [@lga2026, p. 51]. Those who are behind know that they are behind.

**Between themes, the picture came out inverted.** Strategy and governance was where councils gave themselves the highest score, and it was the weakest theme on the worked-out score: 67% of the possible. People, skills and culture was where they gave themselves one of the lowest, and it was the strongest: 83% [@lga2026, p. 48-52].

```svg alt="Two crossing lines. Strategy goes from 3.2 in the own score to 67% in the one worked out. People and culture goes from 2.7 to 83%" legenda="On the left, the average score that councils gave themselves, from 1 to 5. On the right, the percentage worked out from their answers. The lines cross: the best-rated theme was the weakest. Data from 110 English councils, in 2025."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="100" y="28" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">own score</text><text x="300" y="28" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">worked out</text><path d="M100 48V216M300 48V216" stroke="#334155" stroke-width="2"/><path d="M100 81L300 190" stroke="#facc15" stroke-width="4"/><circle cx="100" cy="81" r="7" fill="#facc15"/><circle cx="300" cy="190" r="7" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M100 81L300 190"/></circle><path d="M100 189L300 80" stroke="#34d399" stroke-width="4"/><circle cx="100" cy="189" r="7" fill="#34d399"/><circle cx="300" cy="80" r="7" fill="#34d399"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M100 189L300 80"/></circle><text x="88" y="87.42857142857136" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">3.2</text><text x="88" y="194.57142857142856" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">2.7</text><text x="312" y="195.54545454545456" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">67%</text><text x="312" y="86.45454545454547" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">83%</text><text x="24" y="244" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">strategy and governance</text><text x="376" y="244" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">people, culture</text></svg>
```

**The best do not think they are the best.** Only one score of 5 appeared, on one theme, from one council. Two that earned 100% of the points in people and culture gave themselves a 4 [@lga2026, p. 51].

::: limite What this comparison does not prove
The worked-out score also comes from the person's own answers, and the authors warn of this [@lga2026, p. 47]. It replaces "what score would you give yourself?" with "do you have this?", not with "show me". And 67% and 83% depend on the points the researchers gave to each answer. Another table of points could change the order of the themes.
:::

For the credit union, the consequence is practical. Otília's declared score is useful for knowing whether she is ahead of the department next door on the **same** subject. It is no use for deciding whether the money goes to owners or to fixing errors. That is precisely the decision the board wanted to take.

### Why strategy, of all things?
What makes someone more mistaken on one theme than on another? The survey did not test it, and three explanations fit.

**Strategy has a document.** Whoever remembers the plan approved in a meeting gives a good score. The worked-out score asked about something else: data sharing agreements that serve their purpose, barriers, rules for artificial intelligence [@lga2026, p. 92]. A document comes into existence in a day; an agreement that works takes years.

**People and culture have no document.** Without a paper to point to, the person answering remembers what is missing: the vacancy, the colleague who does not use the tool.

**The people answering are managers.** The survey was sent to heads of data. Strategy is their work, and skills are other people's.

All three lead to the same caution. The score someone gives says a good deal about what that person can see from where they stand.

## Four in ten is a very wide number
The second common prediction is to treat 40% as the truth about the department. Dirce drew ten cases. If the draw was honest, the real proportion may lie within a large range.

| Result | 95% range for the real proportion |
|---|---|
| 4 in 10 | from 12% to 74% |
| 5 in 10 | from 19% to 81% |
| 2 in 8 | from 3% to 65% |
| 0 in 6 | from 0% to 46% |

These are exact intervals, by the Clopper and Pearson method, calculated for this lesson. Read the last line with care. Zero in six is the most eloquent result of the visit, and it is still compatible with a department that records the date in 4 of every 10 errors.

The table does not knock down Dirce's work. It says what the work permits. "Records are missing here" stands: in six attempts, nobody found one. "This department is a 1 and that one is a 0" does not.

## Finding a record in a department is more common than it looks
The third prediction is about the best case. Otília showed an excellent decision first. How much does that tell us?

Suppose a department in which only 10% of the data have a recent decision. With twenty items on the list, the chance of there being at least one good example is $1 - 0.9^{20} \approx 88\%$. Almost every department, even a weak one, has a Helena to show. The best case tells you that the practice is *possible* there. It does not tell you that it is *common*.

That is why Dirce's sentence is "show me the **last** one", not "show me **one**". Nobody chose the last one. It is a draw that needs no urn.

# rodar
## What the draw does to the scale
The credit union's scale turns a percentage into a score. Combine that with a small sample and a surprising effect appears: the score wobbles even when nothing changes. The program works out the chance of each score for a department whose real proportion we know.

```python rodar
from math import comb


def score(k, n):
    p = k / n
    return 0 if p < 0.25 else 1 if p <= 0.5 else 2 if p <= 0.8 else 3


def chances(truth, n):
    c = [0, 0, 0, 0]
    for k in range(n + 1):
        p = comb(n, k) * truth**k * (1 - truth) ** (n - k)
        c[score(k, n)] += p
    return [round(100 * x) for x in c]


print("evidence   cases  score 0, 1, 2, 3 (in %)")
for truth, n in [(0.45, 10), (0.45, 40), (0.75, 10), (0.75, 40)]:
    print(f"{truth:.0%}        {n}     ", chances(truth, n))
```

A department with 45% of its cases in order ought to score 1. With ten cases, it gets a 1 in 64% of visits, a 2 in 26% and a 0 in 10%. One visit in three gets the score wrong, without anyone making a mistake. With forty cases, the hit rate rises to 78%. It is still far from certain, because 45% is close to the 50% edge.

```svg alt="Two bar charts of the possible scores for a department with 45% of its cases in order. With 10 cases: 10%, 64%, 26%. With 40 cases: 0%, 78%, 21%" legenda="In green, the right score. In red, the wrong ones. With ten cases, one visit in three gets the score wrong though nobody made a mistake. Forty cases help and do not solve it."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="106" y="26" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">10 cases</text><path d="M32 190H182" stroke="#475569" stroke-width="2"/><rect x="40" y="173" width="28" height="17" fill="#fb8b8b"/><text x="54" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="54" y="167.0" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">10%</text><rect x="76" y="81" width="28" height="109" fill="#34d399"/><text x="90" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><text x="90" y="75.2" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">64%</text><rect x="112" y="146" width="28" height="44" fill="#fb8b8b"/><text x="126" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="126" y="139.8" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">26%</text><rect x="148" y="190" width="28" height="0" fill="#fb8b8b"/><text x="162" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="296" y="26" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">40 cases</text><path d="M222 190H372" stroke="#475569" stroke-width="2"/><rect x="230" y="190" width="28" height="0" fill="#fb8b8b"/><text x="244" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><rect x="266" y="57" width="28" height="133" fill="#34d399"/><text x="280" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><text x="280" y="51.400000000000006" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">78%</text><rect x="302" y="154" width="28" height="36" fill="#fb8b8b"/><text x="316" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><text x="316" y="148.3" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">21%</text><rect x="338" y="190" width="28" height="0" fill="#fb8b8b"/><text x="352" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><text x="200" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">score the visit would give</text></svg>
```

The lesson applies to any scale with steps. **Near the edge, the score is a lottery.** Publish the count, "4 in 10", and let the score play a supporting part.

## When the evidence exists and nobody finds it
There is an error that the scale does not count. Some of Otília's six cases without minutes may have minutes in a folder nobody remembered. The record exists and the search fails. The error always goes the same way: the score comes out lower than the practice.

The sum can be corrected. Let $p$ be the real proportion of cases with a record and $s$ the chance of finding a record that exists. On average, the visit observes $p \times s$. If out of every ten existing records the search finds eight, Otília's 40% corresponds to $0.40/0.80 = 50\%$.

How do you find out $s$? With planted cases. Before the visit, ask someone in the department for five decisions they *know* have minutes, mix them into the list and see how many the search finds. If it found 4 out of 5, the search misses some, and you have a number for that, though with a wide range.

The correction does not make the problem disappear. A record that exists and cannot be found in ten minutes will not help whoever needs it in an emergency either. They are two different faults, with different repairs: in one the practice is missing, in the other the place is.

## The second round, with open eyes
Three months later, Otília's department went from 4 to 5 in 10. The first pass recommended caution. We can say how much.

Suppose nothing has changed and the real proportion is 40% at both visits. The chance of the second round coming out **higher** than the first, by sheer luck of the draw, is 41%. Almost fifty-fifty. To tell a real rise from 40% to 50% with reasonable confidence, about 385 cases would be needed in each round, by the usual calculation of 5% false alarms and an 80% chance of seeing it.

No department takes 385 decisions a quarter. The practical conclusion is not to draw more. It is to change what you expect of a small sample:

- it **finds holes** very well: 0 in 6 is already enough to act;
- it **measures progress** very badly: 4 to 5 says nothing;
- it improves if the rounds are added together: four quarters rising in a row say more than one jump.

When the list is short, there is a better way out. If the department has 12 items of data with an owner, look at all 12. Without a draw, there is no error from the draw.

## A survey that contradicts itself, and what can be learnt from it
Brazil has a large, public case. The federal government published a Data Maturity Model, with thirty themes and five levels described in words. The official service asks each body to describe the evidence for each level [@mmdgov2026]. In 2026, the thirty themes joined the annual self-diagnosis of the executive branch's technology bodies, answered by 238 units [@sisp2026, p. 1].

The report publishes the counts. With them, I ran a check that requires visiting nobody: comparing the declared score with yes-or-no questions in the **same** survey.

::: teorema How many contradict themselves, at least
If $a$ respondents assert $A$, and $b$ assert $B$, at least $a - b$ assert $A$ without asserting $B$.
:::

::: demonstracao
Those who assert $A$ divide into two groups: those who also assert $B$, who number at most $b$, and those who do not. The second group therefore has at least $a - b$ people.
:::

**First check.** On the theme of principles and policies, 74 bodies marked level 3 or above, whose description begins by saying they are formalised [@sisp2026, p. 75]. On another page, asked about an internal data governance policy, 37 said that it exists and has been published, and 5 that it has been established and awaits publication [@sisp2026, p. 68]. That makes 42. So **at least 32 of the 74** gave themselves a level that speaks of formalisation without having the policy established.

**Second check.** On data-based decisions, 122 marked level 3 or above: decisions frequently based on data, with well-defined indicators [@sisp2026, p. 103]. On measuring data quality, only 20 reached level 3 [@sisp2026, p. 111]. **At least 102 of the 122** say they decide with data whose quality they measure, at most, now and then.

::: debate Contradiction, or another reading?
**For contradiction.** They are the same bodies, the same form, the same period. The broad statement goes up, and the narrow question goes down.

**For another reading.** "Data principles and policies" may include the privacy policy or the open data one, which exist in another document. And it is possible to decide with data without measuring its quality: it is risky, and it is not impossible.

**What changes for you.** In both cases, the narrow question teaches more. It says what remains to be done. Level 3 opens a conversation about what each person understood by "formalised". The sums are this lesson's, from the published tables. The report does not contain them.
:::

And the error goes downwards too. In the same survey, 61 bodies declared a formal data governance board, with minutes and meetings [@sisp2026, p. 67]. On the theme of structure, only 16 gave themselves level 4 or 5, where the structure is formally established [@sisp2026, p. 73]. At least 45 have the board and did not give themselves the level. It may be modesty, or the board may exist on paper. The question about the latest minutes would settle it.

### Why the bodies do it, and what holds them back
The same report brings two answers that no level would show. Asked what most influenced the development of data governance, 40% pointed to the LGPD, Brazil's data protection law, and 16% to an internal need [@sisp2026, p. 67]. The biggest barrier, for 42%, is a lack of staff or too small a team. Only 6% pointed to a lack of support from senior management [@sisp2026, p. 71].

Read the two together with the word "maturity" in mind. A legal obligation pulls the subject along, and there are not enough people to meet it. Calling this an early stage suggests that time and effort will solve it. "Two people are missing" suggests a hiring. The second sentence is more useful, and no five-level model produces it.

Notice also who is answering. They are technology units, for the most part. The question about support from the top goes into a report that the top may read.

## The same model, two applications, two heights
Also in 2026, Igor Silva defended at the University of Brasília a dissertation that applied the same model to state public security departments. Of the 27 units of the federation, 26 answered. The average was 3.0, and 33% of the answers were at levels 4 and 5 [@silva2026, p. 26-29]. In the federal bodies, by my sums from the tables, the average was 2.1, and levels 4 and 5 added up to 7%.

Are the security departments a level ahead of the federal bodies? There is no way of knowing. The author himself warns that the self-assessment required no documents and is subject to the wish to look good [@silva2026, p. 26]. The people answering were different, and so were their relationship with whoever was asking and what they thought would be done with the answer. The difference of almost one point is the size that the models call "one maturity level", and it may be entirely one of measurement.

A third case completes the scene. In the state of Ceará, one hundred technology executives answered an international survey on analytics maturity, in research by Mariangela Bezerra at the Federal University of Ceará. **No** company fell in the first stage, and 36% fell in the two highest [@bezerra2024, p. 72]. The questions are different, the sectors are different, and the sample is linked to a group of executives. The comparison with the federal bodies does not say who is better. It says that the word "mature" moves around with the form.

## Being observed changes what is seen
Dirce can announce that she is coming on Thursday, or turn up. The choice has a measured consequence, in a place where measurement is serious.

Michael Barnett, Andrew Olenski and Anupam Jena studied accreditation inspections in United States hospitals. The visits are unannounced, last a week and are tense. They compared patients admitted in the inspection week with those of the three weeks before and after, in the same hospital. There were 1.7 million admissions. Thirty-day mortality was 7.03% in the week of the visit and 7.21% in the others. After adjustment, the difference is 0.12 of a percentage point, with an interval from 0.01 to 0.22 [@barnett2017].

The difference is small and vanishes when the inspectors leave. Two readings live side by side, and both are useful here. Being observed improves the work *while it lasts*. And what is seen during the visit **is not the routine**. The study is observational, did not find the mechanism, and the interval almost touches zero.

For data signals, there is an advantage over the hospital: the past is already recorded. Ask for records from **before** the notice. "The decisions between March and May" cannot be tidied up the day before, unless someone falsifies a date, which is another matter.

## Drawing lots for who is visited also changes behaviour
Brazil has done this on a large scale. A federal anti-corruption programme chose by lottery the municipalities whose use of federal funds it would audit. Eric Avis, Claudio Ferraz and Frederico Finan estimated that having been audited before reduced future corruption by 8% [@avis2018]. The lottery is what makes the number trustworthy: the municipalities visited were not chosen on suspicion.

Corruption is not a missing glossary, and the credit union is not an audit office. What carries over is the design. The draw protects the person checking from accusations of persecution. And the possibility of being drawn works between visits, at no cost.

# linhas
## Lines 1 to 3: what counts as evidence
"Evidence" seems clear until the first difficult case. Do undated minutes count? A text nobody has opened in two years? The British guide to conducting a data maturity assessment has two rules that settle many of the doubts.

The first: the existence of a document **is not in itself proof** of a level, and it may be necessary to ask what it represents [@govguia2026]. The second: when in doubt, **take the lower level**. If the organisation does not meet all the criteria of a level, the one below is chosen [@govguia2026].

Putting the two together with the credit union's case, evidence can be ordered from weakest to strongest. The order is this lesson's proposal.

| Strength | Evidence | What it shows | How it misleads |
|---|---|---|---|
| 0 | "Everybody knows" | an opinion | goes on holiday with the person |
| 1 | A document exists | someone wrote | may never have been read |
| 2 | The document has a date and an owner | someone answers for it | the date may be the copy's |
| 3 | There was a recent use | the practice happened once | may be the best case |
| 4 | The use shows up in cases drawn at random | the practice is common | the sample may be small |
| 5 | The use changed a decision | the practice serves a purpose | is rare, and hard to find |

Dirce's scale works at strength 4 for owners and at strength 2 for definitions. That is why the two scores of 1 do not mean the same thing. Having a written, dated definition is much less than having decided something.

::: exemplo Five signals that fit in a day
| Theme | Ask for this | It counts when | It does not count |
|---|---|---|---|
| Owners | The last decision on ten items of data drawn at random | there is a record from the last 90 days | a name on a list |
| Definitions | The text of eight measures on the main dashboard | it has a date, an owner and the calculation rule | "it is in the system" |
| Errors | The last six errors reported | there is a time of warning and a time of repair | "it was quick" |
| Access | Five people who left or changed department | their access was removed, with a date | the access policy |
| Use | The board's last five meetings | the minutes cite a number and a choice | the dashboard exists |

The last two complete the credit union's three and are my suggestion. The one on use is developed in [aula:cincodecisoes].
:::

### How to take a level apart into signals
Published levels tend to pack several statements into one paragraph. Read the description of level 3 of the federal model for decisions with data, paraphrased: decisions begin to rest frequently on data, use tools and descriptive analyses, and the indicators are well defined and followed regularly [@sisp2026, p. 103].

Those are at least four statements. An organisation may have two of them and not know what to mark. Two honest people will give different scores, because each chose the half that seemed more important to them. The repair takes ten minutes:

| Piece of the level | Signal that checks it |
|---|---|
| decisions frequently based on data | in the board's last 5 sets of minutes, how many cite a number before the choice? |
| use of tools and analyses | was the dashboard cited opened in the last month by someone outside the team? |
| well-defined indicators | of the indicators cited, how many have a written rule, with a date? |
| followed regularly | is there a measurement for the last three periods, with no gap? |

Anyone who has to answer the official model gains from this: the signals become the evidence that the service asks for. Anyone who does not can keep the right-hand column alone.

### Five noes in a row are enough
Checking ten cases when the first five have failed wastes the department's patience. There is a stopping rule that is short to remember and to justify.

Suppose the practice is common, present in at least half of the cases. The chance of five randomly drawn cases all failing is at most $0.5^5 = 3.1\%$. If that has happened, the hypothesis "it is common here" has become hard to defend, and you can stop. To knock down "it is in at least 80%", two noes in a row already give $0.2^2 = 4\%$.

| You want to rule out that the practice is in at least | Noes in a row |
|---|---|
| 80% of cases | 2 |
| 70% | 3 |
| 50% | 5 |
| 30% | 9 |

The table uses the same sum, $(1-p)^k \le 5\%$. It is for finding a hole, not for proving that all is well. In the other direction the price is higher: to assert that the practice is in at least 90% of cases, 29 successes in a row would be needed, because $0.9^{29} \approx 4.7\%$. Confirming excellence costs far more than finding a gap. It is a good reason to spend the visits looking for gaps.

## Line 4: who checks changes the score
Two trained people, with the same evidence, often disagree. The study that measured this in process assessments is in [aula:crawl]. The remedy that works best comes from outside the field of data.

The World Management Survey measures management practices in thousands of organisations in more than thirty countries. The authors describe how they try to escape self-praise [@scur2021, p. 2-3]:

- the question is **open** ("how do you follow production?"), so as not to suggest the good answer;
- the score is given by the **interviewer**, on a scale with descriptions, not by the person interviewed;
- the person interviewed does not know that they are being scored, and the interviewer does not know how the organisation is doing;
- some of the interviews get **two scores**, from two people, for calibration.

The resulting score goes along with productivity, profit and growth in many countries. And there is an experiment: Indian textile factories, some with support to adopt the practices, others only measured. Those that received support became more productive, by an amount similar to that seen in the comparisons. Years later, about half of the practices adopted were still in use [@scur2021, p. 8].

This is the best support I found for the idea behind signals: **concrete practices, scored by another person**. Notice, too, what it does not say. These are management practices, such as following targets and solving problems on the line, not data practices. The support included intensive consulting. And one interview costs 300 to 500 dollars.

The trick of not mentioning that there is a score has no place inside a company. Dirce works with these people. Tell them there is a scale, show them the scale and make clear what will be done with it.

## The order of the steps can be tested with a table
Every stage model asserts an order. "First owners, then definitions, then a dashboard, then quality, then forecasting." If the order exists, whoever has the third practice has the first two. All it takes is a list of organisations and a count of the exceptions.

```python rodar
areas = {
    "credit": "11000",
    "recovery": "10100",
    "branches": "11100",
    "channels": "01100",
    "risk": "10110",
    "data": "11110",
    "buying": "00100",
    "people": "11010",
}


def breaks(profile):
    missing, total = 0, 0
    for has_it in profile:
        if has_it == "1":
            total += missing
        else:
            missing += 1
    return total


for name, profile in areas.items():
    print(f"{name:9}", profile, "score", profile.count("1"), "| steps skipped:", breaks(profile))
right = sum(breaks(p) == 0 for p in areas.values())
print("follow the ladder:", right, "of", len(areas))
```

The eight departments are invented. Only three follow the ladder. Four have a score of 2 or less, by different routes. "Buying" has a dashboard with no owner and no definition, which anyone who has worked with spreadsheets will recognise. For this company, "climb one step" is meaningless advice: the department is on step 3 and was never on step 1.

People who study measurement do a refined version of this, with the Rasch model. It estimates, from the answers, how **difficult** each practice is, and allows an organisation to have a difficult practice without an easier one, with a lower probability. Sasa Dekleva and David Drehmer applied the idea to the practices of the software maturity model and saw that the answers fitted a scale of this kind [@dekleva1997]. In 2011, researchers in Switzerland proposed using the same method to *build* models, with an example from business intelligence, because the existing ones lacked a sound foundation or were put together in an arbitrary way [@lahrmann2011]. I read the abstracts.

The difference in attitude is large. By custom, a group of specialists writes the levels and then measures companies. With Rasch, companies are measured, and the order comes out of the data. Even so, an order of **difficulty** is not an order of **cause**. If almost everyone has a dashboard and few measure quality, measuring quality is rarer. It does not follow that one should begin with the dashboard.

### What is rare and what is common in the federal bodies
With the public tables of 2026, the order of difficulty in Brazil's federal government can be seen. The list shows the share of the 238 bodies that gave themselves level 3 or above. The sums are mine [@sisp2026, p. 73-112].

| Theme | Level 3 or above |
|---|---|
| Open data policy | 58% |
| Senior management promotes data culture | 53% |
| Decisions based on data | 51% |
| Documentation of data | 44% |
| Governance structure | 36% |
| Principles and policies | 31% |
| Glossary of terms | 21% |
| Quality management | 17% |
| Measuring quality | 8% |

```svg alt="Six bars: leaders promote it 53%, decide with data 51%, documents 44%, policies 31%, glossary 21%, measures quality 8%" legenda="Read from top to bottom. In yellow, statements that are hard to contradict. In red, those that a document or a measurement would settle. Self-declared answers from 238 Brazilian federal bodies in 2026; the sums are this lesson's."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="150" y="40" font-size="15" text-anchor="end" fill="#e6edf3">leaders promote it</text><rect x="160" y="22" width="180" height="25" rx="4" fill="#facc15"/><text x="348.2" y="40" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">53%</text><text x="150" y="74" font-size="15" text-anchor="end" fill="#e6edf3">decide with data</text><rect x="160" y="56" width="173" height="25" rx="4" fill="#facc15"/><text x="341.4" y="74" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">51%</text><text x="150" y="108" font-size="15" text-anchor="end" fill="#e6edf3">documents data</text><rect x="160" y="90" width="150" height="25" rx="4" fill="#6aaeff"/><text x="317.6" y="108" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">44%</text><text x="150" y="142" font-size="15" text-anchor="end" fill="#e6edf3">has policies</text><rect x="160" y="124" width="105" height="25" rx="4" fill="#6aaeff"/><text x="273.4" y="142" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">31%</text><text x="150" y="176" font-size="15" text-anchor="end" fill="#e6edf3">has a glossary</text><rect x="160" y="158" width="71" height="25" rx="4" fill="#fb8b8b"/><text x="239.39999999999998" y="176" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">21%</text><text x="150" y="210" font-size="15" text-anchor="end" fill="#e6edf3">measures quality</text><rect x="160" y="192" width="27" height="25" rx="4" fill="#fb8b8b"/><text x="195.2" y="210" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">8%</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">bodies at level 3 or above</text></svg>
```

The sequence is the opposite of the one models usually teach. Declaring decisions with data is common. Having a glossary and measuring quality, supposedly the foundation, is rare. There are three explanations, and the data do not choose between them: the bodies built the roof before the wall; the theme at the top is easier to **declare**, because no document contradicts it; or the foundation is less necessary than people say for the decisions they take.

The second explanation gets a push from the English case, in which strategy was also the theme rated highest by the people themselves and the weakest in the sum. The pattern, in two countries, suggests a reading rule: **be most suspicious of the theme in which it is hardest for anyone to be contradicted**. The rule is this lesson's inference.

## Does the score predict results? Hospitals answer in three ways
The third claim in the package, that climbing pays, can be tested when there is a measure of results that does not come from the same person. Health care has both things: digital maturity scores and hospital indicators. It is not data maturity, and it is the closest relative with good studies.

| Study | Who gave the score | What it found |
|---|---|---|
| England, 136 organisations, 2016 score | the hospital itself | no clear relationship with mortality, readmission or complications; a relationship with harm-free care and with **more** long stays [@martin2019] |
| United States, 1,026 hospitals, 2019 | a survey, with external validation at the high levels | 3.25 times the odds of a better safety grade, comparing levels 6 and 7 with level 0 [@snowdon2024] |
| England, 111 organisations, 2024/25 | the hospital itself | a modest association with efficiency, which depends on modelling choices [@ercole2026] |

Three studies, three answers. It is worth understanding why they diverge.

**What is compared.** The American study compares the top with the bottom and leaves out the middle, because there were almost no hospitals at levels 1 to 5. A difference between extremes is larger than a difference between neighbours. It does not say that going from 2 to 3 helps.

**Who is at the top.** A hospital with money and good management buys systems and cares well. All three are snapshots of one moment. None follows the same hospital as it climbs.

**Who is close by.** Among the authors of the American study are people linked to the body that maintains the model and to the one that awards the safety grade. The paper declares no conflicts of interest. The information belongs beside the result.

::: exemplo A correlation that manufactures itself
The most recent English study makes a useful confession. The correlation between digital maturity and efficiency was 0.57. It looked strong. But maturity itself had gone into the model that **estimated** efficiency. When efficiency was estimated without it, the correlation fell to around 0.2 [@ercole2026, p. 1].

The error it avoided is common in company reports. "The more mature departments have better data" says nothing if data quality is one of the items in the maturity score. Before believing in a relationship, ask whether the two sides were measured separately.
:::

The same trap appears in the survey of English councils. It concludes that having a data strategy and facing fewer barriers to sharing are what distinguish the more mature: 80% of the top fifth have a strategy, against 13% of the bottom [@lga2026, p. 53-54]. But both questions **are part** of the score that defined the fifths [@lga2026, p. 92]. Some of the difference was guaranteed before any answer. The finding may be true, and that table does not prove it.

In data analysis systems, the most direct relative, David Raber, Felix Wortmann and Robert Winter assessed 92 organisations with 25 items. Most were at level 3, and the more mature ones reported significantly greater business benefits [@raber2013]. I read the abstract. The word to underline is *reported*: if the same person supplies both the maturity and the benefit, someone optimistic about one tends to be optimistic about the other.

There is another path, which swaps the level for a precise practice. Erik Brynjolfsson and Kristina McElheran used United States census data on factories to follow one thing only: deciding with the support of data. Between 2005 and 2010, the share doing so went from 11% to 30%. It was higher in large factories, with technology and better educated people, and the authors describe it as a practice that *tends* to raise productivity, on the basis of a companion study [@brynjolfsson2016]. I read the abstract. Their question has a yes-or-no answer, and that is why a large sample of factories can be followed. A general maturity score would not allow it.

## Small organisations need another list
Khaled El Emam and Andreas Birk tested the central promise of process models: more capability, better projects. They used assessments made in several countries during the trials of the ISO/IEC 15504 standard, with 32 to 45 projects for each process assessed. In organisations with more than 50 technology staff, capability in designing software was associated with five of the six performance measures. In those with up to 50, with only one, meeting deadlines [@elemam2000, p. 2-3, 30].

The authors do not choose between two explanations: the measure may not suit small organisations, or capability may matter less in them. And they leave a warning that applies to the whole field: with so many interests in assessing processes, reports that show no effectiveness may end up buried [@elemam2000, p. 54].

A credit union with forty technology staff is on the weak side of this evidence. One more reason for five signals instead of eighty questions.

## Choosing the next step without a ladder
If the ladder is not guaranteed, where does the next step come from? The answer in [aula:crawl] is the **stalled decision**: raise the practice that unblocks a choice. Signals add a second rule, for when no decision is shouting.

For each weak signal, answer in one line: *what is the worst that happens if it stays weak for a year, and how much does it cost to change it?* In the credit union:

| Signal | The worst in a year | Cost of the repair |
|---|---|---|
| Access to personal data, 0 | a leak with no way of knowing who got in | recording access: weeks |
| Error dates, 0 | nobody notices that repairs got worse | one field in the log: hours |
| Definitions, 1 | six measures leave with one person | an afternoon per measure |
| Owners, 1 | decisions stall with nobody responsible | conversations with six people |

The date field goes first because it costs hours and makes the others visible. Work on access starts the same day, because the harm is of another order and falls on people who did not choose to run the risk: the members. Neither decision needed an overall level.

# quebre
## The hidden zero is one case of a larger problem
The average of 2.25 erased a zero. The first pass repaired the text: weakest first, every score in view. What remains is to say why the average fails there and does not always fail.

The average assumes **exchange**: one more point in training makes up for one less in access. Between owners and definitions, the exchange is debatable. Between training and access to personal data, it is false. No amount of training protects a member whose record is open. When an item cannot be exchanged, it leaves the average and becomes a **condition**: either it is in order, or the report starts with it.

Replacing the average with the worst score does not solve everything either, and the test of that is in [aula:crawl]. The rule that remains is more modest. Before summing up, ask of each pair of signals: *does one make up for the other?* If the answer is no for any pair, do not sum up.

## "Validated" almost always means "approved by colleagues"
The word appears on the cover of many models, and it carries very different meanings.

| What was done | What was proven |
|---|---|
| Specialists read it and liked it | the model makes sense to people who already think that way |
| The items vary together | the answers are consistent with each other |
| Two assessors reach the same score | the scale is clear |
| The score tracks a result measured separately | the score says something about the world |
| Those who climbed a level improved, and those who did not climb did not | climbing may cause the improvement |

Most stop at the first line or the second. A Brazilian example shows this openly. To validate his data governance model, Luis Cardoso heard 46 professionals in the field. All agreed that it helps to define improvement strategies, and 97.8% that it is useful for diagnosis [@cardoso2025, p. 56]. It is an honest result about **acceptance**. No organisation was assessed to see whether the score predicts anything. Unanimity of that kind also warns that the question invited agreement.

The second line misleads more, because it comes with statistics. The alpha coefficient measures whether items vary together. In the dissertation on public security, the alpha of the answers to the thirty themes was 0.66, and rose to 0.96 when they were grouped by state and dimension [@silva2026, p. 28-29]. The author raises two hypotheses for the high value: the dimensions depend on each other, or there is an effect of the institution that pulls every score. I add a third: when one person or a small group answers for everything, their optimism is common to all the answers. Grouping the same answers creates no new information.

From this he draws the conclusion that matters, and it agrees with this lesson: use the model as a **profile**, not as a single index [@silva2026, p. 29].

## The ladder whose middle nobody steps on
A well-known maturity model for electronic records in hospitals, EMRAM, has levels from 0 to 7. In the American study, there were almost no hospitals from 1 to 5. The authors explain: the hospital assesses itself, gets 0 and answers again only when it reaches 6 or 7 [@snowdon2024]. Only at those two levels does a team go to check on site.

Think of what the ladder became. The steps exist on paper. In practice, there is "not yet" and "I have the badge". Someone who reads "most are at level 0" imagines hospitals standing still. Many may be on their way, with no reason to answer.

The question for any model: **who gains what by answering at each level?** If only the top brings a prize, the middle vanishes. If a low level brings funding, the bottom swells. The score measures the practice mixed with the reason for answering.

## The high level that does nothing
Practices may all be present and serve no purpose. A fictional transport company has a monthly data committee, a glossary with 600 terms and named owners for everything. The signals of strength 1, 2 and 3 come out positive. Dirce asks two more questions. "Which decision of the committee changed anything?" In twelve sets of minutes, approval of the previous minutes and progress presentations. "Who opened the glossary this month?" Three people, all from the team that writes it.

It is the risk of any list, this lesson's included. People who know they will be asked for minutes produce minutes. The five signals improve this in part, because they ask for use in randomly drawn cases, and they do not settle it for good. The repair is the exchange foreseen in the lesson's decision: a signal that has been at the top for three rounds leaves, and another that still teaches something comes in. Why a measure spoils when it becomes a target is the subject of [aula:goodhart].

## The scale that changes halfway
Comparing the organisation with itself, year after year, is the most sensible advice about maturity, in this lesson too. It has a condition that often fails: the scale has to be the same.

Models are revised, and rightly so. England's health service changed the questions in its survey between one edition and the next, and the author of one of the studies cited writes that the instrument changed too much to build a comparable series [@ercole2026, p. 4, 12]. A maturity chart over three years, with three versions of the form, also shows the history of the form.

With signals, less care is needed, and some still is. Write the rule down and keep it. If you change what counts as evidence, redo the previous count under the new rule, or start another line on the chart. And keep at least one signal untouched from one round to the next, as a fixed point.

## The signal sees only what leaves a trace
The second failing belongs to the method itself, and it deserves the criticism it makes of others. The signal looks for a record. What leaves no record vanishes.

**Knowledge that works without paper.** Raí knows the eight definitions and answers whoever asks. For the credit union, that is a risk. It is also a skill, and the zero on paper does not describe it.

**The small team that talks.** Four people in the same room resolve an error in ten minutes and do not write it down. Requiring a record of everything may cost more than the error. The fair signal there is a single one: *if this person is away for a month, what stops?*

**The work of care.** Explaining a number to someone who is afraid of it, breaking the news gently that a report is wrong. None of this appears in the minutes, and much of the use of data depends on it.

::: limite Where the signal loses to the survey
A well-made survey reaches every department in a week, covers themes nobody thought of checking and serves as an invitation to talk about the subject. The signal is expensive per theme and blind outside the list. When the doubt is "what are we not talking about?", start by asking. When it is "can we trust this answer?", check.
:::

## Comparing organisations calls for a care that almost nobody takes
The report that says "your company is below the industry" moves money. Besides the problem of who answers, treated in [aula:crawl], there is the problem of what is done with the list.

In the research on public security, the author had agreed with the ministry not to identify the states. He explains why: a list would invite superficial comparisons, which stigmatise administrations and ignore long-standing differences in budget [@silva2026, p. 26-27]. The reader loses information of public interest. The states gain a reason to answer truthfully.

There is no answer that is right for both sides. There is a question that helps: *can the person who reads the list change anything with it?* The citizen who votes, perhaps. The board that compares Otília's department with Raí's, hardly: the work is different, and each score carries a range of sixty points.

## Who loses with the score
**The honest department.** Bete said "I do not know how long I take" and got the worst score. If the consequence is a reprimand, the next Bete will answer something else. The credit union's first money went to her, and that is worth more than any speech about transparency.

**Those with fewer people.** Recording takes time. The department with two people looks "immature" beside the one with fifteen. Write the size of the team beside each signal.

**Those who are in the data.** Members are not consulted in any model I read. The access signal is the only one of the five that speaks of them. If there is time for only one signal, it is this one.

**Those who answer.** A form with thirty themes and five levels each takes days from someone who already had work to do. Add those hours to the cost of the diagnosis before saying that it is free.

# agora
## A one-day visit, from the invitation to the noticeboard
This plan is for a medium-sized company. Swap the themes as you like and keep the order.

**A week before.** Write the scale and send it to the departments. Say who checks, what will be asked for, what will be done with the result and what will **not** be done: it does not enter anyone's appraisal, it does not become a league table. Get that promise in writing from whoever could break it.

**The day before.** Ask for the complete lists: all the data with an owner, all the measures on the dashboard, all the quarter's errors. Do the draw yourself, in front of someone from the department. A spreadsheet with random numbers will do.

**On the day.** One hour per theme. Begin with "show me the last one". Write down what you saw, with the address of the record. If they do not find it in ten minutes, note "not found" and move on. Do not argue about the score on the spot.

**At the end of the day.** Read the notes with the department. Ask: "what did I not see that I should have seen?". Correct what is fact. What is opinion goes in as the department's comment, under its name.

**The following week.** One page per department: the count, what is missing, the next step, who does it and when it will be checked again. No overall score.

The cost is about one day per department, plus half a day of writing for whoever checks. If it goes beyond that, there are too many themes.

## Questions that do not give away the answer
The way of asking decides what you hear. The open interview technique, used in the management survey cited in "Line by line", translates well to data.

| Closed question | What it provokes | Open question | What to listen for |
|---|---|---|---|
| "Do you have an owner for the data?" | "we do" | "When a doubt comes up about this field, what happens?" | a name, or a tour of the company |
| "Are the definitions documented?" | "they are" | "Where do I find out how this number is calculated?" | someone opens a place, or calls Raí |
| "Are errors fixed quickly?" | "they are" | "Tell me about the last error, from the warning to the end" | dates, or "let me think" |
| "Does the board use the data?" | "it does" | "When was the last time a number changed a choice?" | a story, or silence |
| "Do leavers lose access?" | "they do" | "Who was the last person to leave, and when was their access cut?" | a record |

The answers in the second column are almost all true for the person giving them. The fourth column shows the difference between having the practice and having the idea of the practice. After each open question comes Dirce's sentence: "can you show me?".

Let silence do its work. Someone who hears "let me think" and waits usually receives the most useful answer of the day.

## One page of results, filled in
This is the text that Bete's department received. The numbers are invented.

| Field | Text |
|---|---|
| Theme | Fixing errors |
| What we looked at | The 6 errors reported in August and September, all of them |
| What we found | Time of warning: 0 of 6. Time of repair: 0 of 6. Cause noted: 4 of 6 |
| What this means | There is no telling how long a repair takes. It does not mean that repairs are slow |
| What we did not look at | Errors that nobody reported |
| The department's comment | "We always note the cause, because it helps next time" |
| Next step | Two fields in the log, from Monday. Who: Bete |
| When we check | In 30 days, the errors opened since then |

The fourth line is the most important and the one most often missing from reports. It separates what was seen from what someone may imagine. The fifth gives the size of the dark.

### What to tell the board in one minute
The board asked for an overall score. A possible speech, with the numbers from the first pass:

"We looked at 24 cases on three themes, and six had a record. The most urgent is the date of errors: there were none, and so nobody knows whether we are improving. The repair costs one field and starts on Monday. Owners and definitions have gaps that take longer, and we will bring a plan next month. We have not given an overall score because it would hide the first item."

The speech answers what a board usually asks: how big the problem is, what comes first, how much it costs, when we will know. If someone insists on the score, offer the count: "one theme with no record at all and two with less than half".

## Seven questions for anyone who wants to sell you an assessment
An external assessment may be worth its price: an outside eye, a common vocabulary, a regulator's requirement. Ask before signing.

1. **Who gives the score, and with what evidence?** If the answer is "your team fills it in", you are buying a survey.
2. **Have two assessors ever scored the same case?** Ask how far they agreed.
3. **Where did the order of the levels come from?** "From our experience" is an honest answer. Treat it as experience.
4. **Which result was measured outside the model?** The satisfaction of those who hired them does not count.
5. **Who is in the industry average?** How many organisations, of what size, in what year, and who invited them.
6. **Which level would you recommend that we do not reach?** Someone who can only recommend the one above is selling the ladder.
7. **What stays with us when you leave?** The scale, the lists and the way to repeat it, preferably.

The sixth is the best on the list. A person who knows the subject answers without effort, and the answer shows whether they understood what your company does.

## When not to use signals
**When the requirement comes from outside.** A regulator or contract that asks for a specific model: comply. Use the signals to answer truthfully.

**When the problem is already known.** If everyone knows that the customer records are duplicated, fix them. One more diagnosis is postponement.

**When the board is not going to release anything.** Showing a department what is missing, with neither time nor people to solve it, spends trust. Agree a reserve beforehand, even a small one, for the first repair.

## Exercises, from the sheet to the proof
::: exercicio 1. Signal or ornament?
Classify by strength of evidence, from 0 to 5, and rewrite the weakest. (a) "We have a data catalogue." (b) "Of the board's 12 measures, 9 have a definition with a date and an owner." (c) "In 8 incidents drawn at random, 5 had the time of the warning." (d) "The team values quality."
:::
::: solucao
(d) is strength 0, an opinion. (a) is strength 1, something exists. (b) is strength 2, with the advantage of having looked at all 12, without a draw. (c) is strength 4, use in randomly drawn cases. A possible rewriting of (d): "in the last 90 days, 3 corrections were requested by people outside the data team". It swaps a feeling for something that can be checked.
:::

::: exercicio 2. The other department's range
At another visit, 9 of 10 cases had evidence. The scale gives 3. What is the chance of the same department getting a 2 in the next round, if the real proportion is 90%?
:::
::: solucao
A score of 3 requires more than 80%, that is, 9 or 10 cases. The chance of 9 is $10 \times 0.9^9 \times 0.1 = 38.7\%$, and of 10 is $0.9^{10} = 34.9\%$. They add up to 73.6%. The chance of getting 2 or less is 26.4%. An excellent department "falls" a level in one round out of every four, without having changed. If the board reacts to every fall, it will be demanding an explanation from chance.
:::

::: exercicio 3. The minimum contradiction
In a survey of 150 departments, 90 say that "incidents are analysed and lead to improvements". In another question, 55 say they record incidents. How many, at least, analyse what they do not record? And at most? What would you ask them?
:::
::: solucao
At least, $90 - 55 = 35$. At most, 90, if none of those that record claims to analyse. To know the exact number, each department's answers have to be crossed, which the report of totals does not allow. A useful question: "can you show me the last analysis?". Some will show an analysis of a case told from memory, which is better than nothing and worse than it looks.
:::

::: exercicio 4. The ladder by chance
Five practices are independent, and each department has each one with probability 1/2. What fraction of departments will seem to follow the ladder in a fixed order? What does that say about finding 3 in 8?
:::
::: solucao
There are $2^5 = 32$ equally likely profiles. Those that follow the ladder are 00000, 10000, 11000, 11100, 11110 and 11111: six. The fraction is $6/32 = 18.75\%$. In 8 departments, 1.5 is expected by chance. The chance of 3 or more is about 18%. Finding 3 in 8 is a little more than chance would give and is no proof that an order exists. Anyone defending a stage model ought to present this sum.
:::

::: exercicio 5. Mixing maturity and result
A consultancy calculates the maturity score as the average of three items: owners, definitions and data quality. Then it shows that the score correlates with data quality. Suppose the three items are independent and have the same variance. What correlation appears with no real relationship at all?
:::
::: solucao
Let $X$, $Y$ and $Z$ be the items, with variance $\sigma^2$, and $N = (X+Y+Z)/3$. Then $\mathrm{Cov}(N, Z) = \sigma^2/3$ and $\mathrm{Var}(N) = 3\sigma^2/9 = \sigma^2/3$. The correlation is
$$ \frac{\sigma^2/3}{\sqrt{\sigma^2/3}\,\sqrt{\sigma^2}} = \frac{1}{\sqrt{3}} \approx 0.58 $$
A correlation of 0.58 is born from the way the score is built. It is almost the value that the study of English hospitals found before separating the measures, although there the route of the mixture is another. The honest test takes quality out of the score and redoes the sum.
:::

## A qualifying case: the badge and the budget
::: exercicio The network of technical schools
A fictional network of 14 schools wants to decide where to invest a data budget that stretches to 4 schools. The governing body has three pieces of information:

- a maturity survey answered by the head teachers. The network's average: 2.6 out of 5. Schools A, B and C have the highest scores, close to 4; schools K, L and M the lowest, close to 1.5;
- a one-day visit to six schools drawn at random: A, D, F, K, L and N. In each, 10 pupils were drawn and the attendance in the system was checked against the teacher's register. Result: A, 5 in 10; D, 9; F, 7; K, 8; L, 3; N, 8;
- a consultancy offering the "level 4" badge in 18 months for a price equal to the whole budget.

Attendance determines the funding of a school meals programme. The head of K wrote in the survey: "I do not trust our numbers". The governing body proposes investing in the four lowest scores. What do you recommend?
:::
::: solucao
**What the data allow.** The survey and the visit disagree precisely at the extremes. A, with a high score, got 5 in 10. K, with a low one, got 8. The ranges are wide: 5 in 10 goes from 19% to 81%, and 8 in 10 from 44% to 97%. You cannot say that K is better than A. You can say that the survey is **no use** for choosing between them. L is the only one on which the two sources agree.

**What K's sentence means.** Someone who checks rigorously knows their own errors. The low score may be a sign of care. Investing "in the lowest" would reward L with reason and treat K as backward. Leaving A out because of its high score would hide a problem that affects food.

**A defensible recommendation.** Split the decision in two. First, what cannot wait: check attendance in all 14 schools, because it decides the meals. Use the same signal, with more pupils: 30 per school give a range of about 18 points on each side. It costs days, not the budget. Second, the budget: L is in already. The other three places await the result, with a criterion written beforehand, for example, the schools with most pupils affected by attendance errors, not those with the worst percentage.

**The other defensible answer.** Invest now in L and K, because they asked for help, and use both as a place of learning. In favour: those who admit the problem usually make good use of support. Against: K got 8 in 10, and the money may do more in another school. Whoever chooses this has to say that they are betting on willingness, not on need.

**The badge.** Turn it down for now. Eighteen months and the whole budget buy a score, and the attendance question goes unanswered. If a funder requires the badge, the sum changes.

**Marking criteria.** A high mark for noticing that the sources disagree at the extremes, handling the ranges, connecting attendance to meals and separating the urgent from the investment. A middling mark for choosing the worst from the visit and forgetting the eight schools nobody visited. A low mark for averaging the survey with the visit or buying the badge to "raise the network".
:::

## A research project that fits in one semester
**Question.** Is the distance between the declared score and the evidence greater on themes in which nobody can be contradicted?

**Method.** In ten organisations, ask for the score on five themes from the people responsible for them. The following week, check the same themes with randomly drawn records. Before anything else, two judges classify each theme by how readily a claim about it can be contradicted. Compare the distance on the two kinds of theme, within each organisation.

**Data.** Fifty pairs of score and count, and the judges' two classifications.

**Threats.** The scale that turns the count into a score is yours, and another scale would give another distance: publish the counts. Organisations that accept the visit are more open than the others. And the person who gave the score may tidy the records during the week: ask only for what predates the invitation.

# lembrar
## What is firm and what is a bet
**Proven.** Without a true ladder, the score does not reveal the profile. Near the edge of the scale, the score of a small sample is a lottery. Two statements in the same survey impose a minimum number of contradictions. A score correlates with anything that forms part of it.

**Measured, with known limits.** Self-assessments rank organisations within a theme and swap the order between themes, in the English case. Management practices scored by outsiders go with performance, and one experiment supports the cause. Process capability is linked to performance in larger organisations, and weakly in smaller ones.

**In dispute.** Whether digital maturity improves hospital results. Three studies, three answers, all of them snapshots of one moment.

**This lesson's bet.** That five signals checked in a day help more in choosing the next step than eighty questions. I did not find, in this search, a study that compared the two paths in data. The bet rests on pieces: the value of the external score, the weakness of comparison between themes, and the lower cost.

## Debates that continue
::: debate Does the score do harm, or is it badly used?
**In defence of the score.** A board with thirty subjects does not read profiles. The number opens the door, secures the budget and creates a date for returning to the theme. Without it, data stay off the agenda.

**Against.** The number that opens the door decides what comes through it. It becomes a target, and the organisation starts to produce level instead of practice.

**What would separate the two positions.** Following organisations that received only the profile and others that received profile and score, and seeing in which group the repairs happened. Until then, an inexpensive way out is to give the board a number **of signals in order**, such as "3 out of 5", with the names of the two that are missing.
:::

::: debate Does a national model help?
**In favour.** The Brazilian federal model gives 238 bodies a common vocabulary, is public, is free and asks for evidence. Without it, none of this lesson's sums would be possible.

**Against.** Thirty themes that are the same for a university and a regulatory agency assume the same need. Eight in every ten bodies gave themselves level 1 on geospatial data [@sisp2026, p. 94]. Many may have no map to govern, and the form does not distinguish "does not do" from "does not need".

**A small improvement.** Add to each theme the option "not applicable, because". The second half of the sentence is the informative one.
:::

## Open questions
::: aberto Does climbing a level improve anything in data?
The studies I read compare different organisations at the same moment. **How to investigate:** the federal self-diagnosis is annual. With the same bodies over three or four years, one could see whether those that rose in data quality came to have fewer corrections in public datasets, measured from outside. **Data:** the answers per body, which the report of totals does not give, and the history of the open datasets. **Threat:** those that rise may be improving in everything at once. And the instrument changes from one year to the next, a problem that prevented the English study from building a series [@ercole2026, p. 12].
:::

::: aberto Is there an order of adoption in data?
The Rasch method makes it possible to test. **How to investigate:** apply it to the answers per body on the thirty themes and check whether the order of difficulty is the same in universities, institutes and ministries. **It would change this lesson's conclusion** to find the same order in every group, with few exceptions: the ladder would move from custom to finding, at least as a description. **Threat:** answering everything in the same tone produces an apparent order.
:::

::: aberto How much does the promise not to punish change the answer?
The dissertation on public security promised confidentiality and obtained higher scores than the federal self-diagnosis. The difference may come from many causes. **How to investigate:** in a large organisation, draw half of the departments to receive the invitation with the written promise and half with the usual invitation, and compare the scores with the evidence. **Threat:** the departments talk to each other. **Ethics:** both versions have to be true.
:::

## Take this to Monday
Choose a data practice that your department says it has. Only one.

- Write the signal in a sentence that begins with "the last time that".
- Draw five cases, or look at all of them if there are few.
- Count how many have a record. Write "x of 5", with no percentage.
- If the count was zero, you have found where to start.
- If it was five, choose a harder signal: did the use change any decision?

Then answer, honestly, what score you would have given before looking. The distance between the two is the part of the lesson that nobody can teach in your place.
