# ideia
## An answer is a claim that someone can knock down
In the first pass, a "yes" gained a scope, evidence, a date and an owner. The engineering of critical systems reached a similar structure by another road. Whoever designs a train brake or a pacemaker has to convince someone else that it is safe, and has learnt that "trust us" convinces nobody. What they hand over is called an **assurance case**: a body of evidence organised into an argument showing that a claim about the system holds [@nist80053a, p. 8].

Look at the middle of that sentence. There are three pieces, and not two: the claim, the evidence **and the argument that ties one to the other**. A security questionnaire usually asks for the first, sometimes for the second and almost never for the third. That is where many of the mistakes live.

::: definicao A supported answer, in this lesson
An answer with six fields: the **claim**, in a sentence that could be false; the **scope**, which says which systems, people and places it is about; the **evidence**, which another person can examine; the **link**, which says why this evidence shows this claim; the **date** on which the evidence was produced, with what makes it lapse; and the **owner**, who answers for the sentence and corrects it when it stops being true.
:::

The definition is the lesson's own. The new field, compared with the first pass, is the link. Here is why it deserves its own line. Trilho claims: "administrators sign in with a second factor". The evidence is an access report. The link is: "the report lists **every** administration account, emergency ones included, and shows the second factor at each sign-in of the period". If the report only lists people's accounts, and there is an emergency account whose password sits in a safe, the evidence is true and the claim is false. The fault is in the link.

## Auditing has already taken "good evidence" apart
"Is this evidence any good?" mixes at least three questions. The American standard that tells auditors of listed companies what counts as evidence has kept the three apart for a long time.

| Question | What the standard says | On Trilho's sheet |
|---|---|---|
| Is it **sufficient**? | This is the measure of quantity. More risk calls for more evidence, and adding more of the same kind does not repair poor evidence [@as1105, § 5] | Five screenshots of the same option switched on count as one |
| Is it **relevant**? | It depends on the relation to the claim, on when it was obtained and on the level of detail [@as1105, § 7] | The 2025 rehearsal is about the old database |
| Is it **reliable**? | It depends on the source and the circumstances. What comes from an independent source, and what the auditor obtains directly, carries more weight [@as1105, § 8] | A system report outweighs Noemi's memory |

The standard has two more sentences that work as a mirror for whoever answers. The first: evidence includes both what supports the claim and what **contradicts** it [@as1105, § 2]. The second: asking the company's people, on its own, is not enough to conclude that a control works [@as1105, § 17]. A questionnaire is exactly that, a question to the company's people. A "yes" with no attachment starts life on the lowest rung of the ladder.

NIST, the American standards body, names the three ways to climb. **Examine** means reading documents, settings and records. **Interview** means talking to whoever does the work. **Test** means putting the mechanism or the activity into action and comparing the result with what was expected [@nist80053a, p. 11]. All three have two dials, depth and coverage: how closely you look and how many items you look at. Saying "we tested" without the coverage is like saying "I counted" without saying what.

## Not every file a tool produces is evidence
The tempting way out would be to attach everything the system produces. Raiff dos Santos Silva, in a master's dissertation at the Federal University of Campina Grande, in Brazil, tried to automate the collection of security evidence on cloud servers and had to decide what counted. The rule he reached: a tool's output becomes evidence **when it shows that the activity asked for by a recommendation was carried out**, and not every output passes that filter without some analysis first [@silva2024, p. 55].

He measured the distance. For the recommendations closest to what a tool can check, the files produced met 90.47% of the conditions. For the furthest ones, which are about process and decision, only 20% [@silva2024, p. 105]. This is a study of one environment, with a set of tools chosen by the author. The direction makes sense outside it: the more a question is about people deciding, the less an automatic report answers it.

That splits the questionnaire into two piles. "Is the disk encrypted?" is answered with a system output. "Do you review risks with senior management?" is answered with minutes, a decision and a person. Asking the tool for evidence for the second pile produces handsome attachments that tie nothing to anything.

## The questionnaire exists because asking is cheap
Why did so many people choose the weakest instrument? Jillian Kwong and Keri Pearlson, at MIT, interviewed specialists in security, supply chain, law and management linked to small and medium-sized enterprises. The summary they published sets the four common methods side by side [@kwong2023, p. 1].

| Method | What makes it attractive | What weakens it |
|---|---|---|
| Questionnaire | Cheap, simple to run and accepted across the industry | Self-report; long, at times over a thousand questions; few replies; too vague to act on |
| Audit and certificate | Sets a yardstick and produces a document | Shows the day it was done; expensive; depends on who audits |
| External security rating | Not self-reported | Shows one aspect only |
| Direct testing | One of the most reliable ways | Cost, time, legal liability and permissions |

We read only the public one-page summary, and it does not say how many people were interviewed. Even so, it changes the question. The questionnaire does not survive because it is good. It survives because its cost falls almost entirely on **whoever answers**. On the asking side, the issue is how much to believe, and that calculation is in [aula:duedil]. This lesson sits on the other side of the table.

## There are more answers than "yes" and "no"
The form has two boxes. Reality has at least seven. Calling each one by its name stops them all from becoming "yes" for lack of room.

| Honest answer | What it means | What has to come with it |
|---|---|---|
| Yes | True for the whole scope of the question | Evidence, date, owner |
| Partly | True for a piece of it | The piece covered, what is missing and by when |
| No | The control does not exist | What lowers the risk today, and the decision: do it or not |
| No, with compensation | Another control tackles the same risk | Which one, why it is equivalent and who accepted it |
| Inherited | A supplier of yours does it | Their name, their document and the part that is still yours |
| Not applicable | The thing asked about does not exist here | The reason, in one line |
| We do not know | Nobody has checked | The date on which someone will |

The fourth row has a formal precedent. The card industry's questionnaire offers, next to "yes" and "no", a "yes" with a compensating control, which only counts when a sheet explaining the swap comes with it [@rahaman2019, p. 16 of the 2020 version].

The last row is the rarest and the most useful. "We do not know" is a state of the company's knowledge, and not of the control. Trilho's disk is encrypted or it is not, and that is already a fact today. What is missing is someone having looked. Whoever writes "yes" in that case is right by luck, and whoever writes "no" may be wrong as well.

```svg alt="Three stacked boxes: the claim on top, the evidence at the bottom and, between them, the link, in dashed yellow" legenda="Read from the bottom up. The evidence only supports the claim if the link is true. Scope, date and owner apply to all three boxes."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="14" y="14" width="372" height="62" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2" /><text x="200" y="38" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Claim</text><text x="200" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">administrators use a second factor</text><path d="M200 76V112" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><rect x="60" y="112" width="280" height="58" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="135" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Link</text><text x="200" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">the list covers every account</text><path d="M200 170V206" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 206V170M200 112V76"/></circle><rect x="14" y="206" width="372" height="62" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="200" y="230" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Evidence</text><text x="200" y="254" font-size="15" fill="#e6edf3" text-anchor="middle">system report of 1 December</text><text x="200" y="293" font-size="15" fill="#a9b7c6" text-anchor="middle">The middle piece is the one often missing</text></svg>
```

# imagine
## What the car report teaches and what it hides
**Where it is right.** The report with the worn pad convinces more than the praise. Showing a fault is a sign that someone looked. And the report carries the mileage: a car that has done ten thousand kilometres since then is no longer the car on the paper.

**Where it misleads.** The car stands still while you decide. Trilho's service changes every week, with people joining, new versions and suppliers swapped. The evidence starts to age the minute it is produced.

**What it hides.** In the story, the buyer can take the car to another garage. The customer behind a questionnaire almost never can. And the seller knows the whole car, while in a company nobody does: the person filling in the form depends on five others. Many false answers are born there, with no lie at all.

# preveja
## People who answer in good faith are also wrong
You predicted how many answers could go out. Now predict something else: if an honest person describes their own security habits, are they right?

Rick Wash, Emilee Rader and Chris Fennell followed 122 people for six weeks. They compared what people said in a questionnaire with what their computers recorded. Only a relatively small number of behaviours had a non-zero correlation with the answer, mostly those that call for a specific, regular action. Several important behaviours were not reported accurately [@wash2017]. We read only the abstract, and the study is about everyday users, not about companies replying to customers.

Carrying this over to Trilho is the lesson's own step and calls for care. A company has records and can look things up, which a person on their own does not do. The study suggests **where** to be most suspicious: whatever happens without anyone having to act. Noemi knows she ran a rehearsal, because she acted. Nobody at Trilho can "feel" whether the new disk came with encryption switched on.

## After question fifty, people look for the answer that ends it
Banco Alameda's questionnaire has three questions because it is an example. Real ones have hundreds. What changes in the mind of someone on number 180?

Jon Krosnick proposed an explanation that became a foundation of research on questionnaires. When answering well takes a lot of mental effort, some people give an answer that **looks good enough**. The forms are well known: choosing the first reasonable option, agreeing with what the question asserts, giving different things the same score, saying "don't know" or answering at random [@krosnick1991]. The article is about opinions, in surveys of the public. We read the abstract.

Look at one of them: **agreeing with what the question asserts**. "Does the company review access every quarter?" already carries the answer that pleases. Add the deadline, the contract at stake and a single box to tick, and almost everything pushes towards "yes". The prediction this lesson draws: the risk of a loose "yes" grows with the length of the form and with the position of the question. In this search we did not find a study that measured this in security questionnaires.

The defence is a matter of calendar. Someone who answers in blocks of twenty, by subject, with the right person for each block, reaches question 180 with the mind they had at question 20.

## A hundred per cent on paper, four items out of thirteen in the room
Medicine has already measured the distance between the ticked box and what happened. Many hospitals adopted a checklist before surgery: confirm the person's name, the procedure, allergies, equipment. In one American hospital system, the records showed **100%** compliance.

Shauna Levy and colleagues went to look. For seven weeks they observed 142 operations on children. In none of them was every item carried out. The average was four out of thirteen. Two items passed 95%: confirming name and procedure, and the opening pause. Each of the others happened in fewer than 60% of cases [@levy2012].

Notice that the paper was not useless. The two items most visible to the whole team were almost always done. What got lost was the rest, in silence, under a single mark saying "complete". It has the same shape as "Backup: yes".

The next step has been studied too. When the Canadian province of Ontario took the checklist to 101 hospitals, David Urbach and colleagues compared more than a hundred thousand procedures from before with as many from after. Adjusted mortality went from 0.71% to 0.65%, a difference that may be chance, and complications barely changed [@urbach2014]. The study does not say that the checklist does not work. Others had found large gains. It shows that **requiring and recording** a safeguard is different from having it. We read the abstracts of both studies.

## Almost every supplier says it meets everything, and almost nobody believes it
In 2020, the companies RiskRecon and Cyentia surveyed 154 professionals who assess suppliers. In 81% of the organisations, at least three quarters of the suppliers claimed **perfect** compliance. Only 14% of the people surveyed were highly confident that this was true [@helpnet2020].

Apply the due discount. One of the authors sells an alternative to the questionnaire, and we had access to the news item, not to the report. What the number shows is a bad equilibrium: if everyone answers a hundred per cent, the answer stops telling anyone apart. The company that writes "partly" among so many perfect "yes" answers risks looking like the worst in the queue, when it may be the only one that looked.

Confidence does not tell them apart either. The British government compared organisations that hold or have held the basic Cyber Essentials badge with others that never had it. Among the first, 97% said they were confident in their own protection. Among the others, 92%, and more of them were **very** confident. The report raises the possibility of overconfidence [@cyberessentials2024]. Asking "are you secure?" measures peace of mind.

## Of 340 questions, a robot could check 31
One question comes before all the others: how much of a questionnaire can be checked from outside? Sazzadur Rahaman, Gang Wang and Danfeng Yao classified, one by one, the 340 questions in the fullest questionnaire the card industry gives to merchants. Of these, 271 are about company policies and application capabilities, and none can be checked automatically by someone outside. Of the remaining 69, on network, system and application, only 31 can [@rahaman2019, p. 12 of the 2020 version].

The arithmetic: 31 in 340 is 9%. For the other 91%, whoever receives the answer depends on the honesty and competence of whoever wrote it. The authors say so in other words.

```svg alt="A bar split into three proportional parts: 271 policy and application questions, 38 technical ones with no automatic check and 31 technical ones that can be checked" legenda="Width is the number of questions. Only the green band can be checked from outside by a program. Data from Rahaman, Wang and Yao."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">340 questions in the card questionnaire</text><rect x="20.0" y="46" width="286.9" height="50" fill="#43242a" stroke="#fb8b8b" stroke-width="2"/><text x="163.5" y="77" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">271</text><rect x="306.9" y="46" width="40.2" height="50" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="327.1" y="77" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">38</text><rect x="347.2" y="46" width="32.8" height="50" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="363.6" y="77" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">31</text><rect x="20" y="113" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="46" y="126" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Policy and application</text><text x="46" y="146" font-size="15" fill="#a9b7c6" text-anchor="start">nobody outside can check alone</text><rect x="20" y="159" width="16" height="16" rx="3" fill="#facc15"/><text x="46" y="172" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Technical, no automatic check</text><text x="46" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">on network, system and application</text><rect x="20" y="205" width="16" height="16" rx="3" fill="#34d399"/><text x="46" y="218" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Technical, checked by a scan</text><text x="46" y="238" font-size="15" fill="#a9b7c6" text-anchor="start">9% of the total</text></svg>
```

This may sound like a licence to round up. It is the opposite. If almost nothing will be checked **before**, almost everything will be read **after**, on the day of the incident, by someone with time, a motive and your form in hand. The section "Break it on purpose" shows three of those days.

## What was not asked is information too
A final prediction: does a long questionnaire cover what matters? Daniel Woods and colleagues compared 24 cyber insurance proposal forms, from the United Kingdom and the United States, with two widely used lists of controls. The result on backups might have been written for Trilho [@woods2017, p. 8].

| Control | Forms that asked |
|---|---|
| The backup is made every week | 14 of 24 |
| The backup is protected where it is kept | 9 of 24 |
| **Restoring is tested regularly** | **5 of 24** |
| There is a copy out of the system's reach | 0 of 24 |

No form had a question matching the control of administrative privileges, which the reference list ranked among the most urgent [@woods2017, p. 6 and 10]. The authors admit a degree of subjectivity in the classification, and the forms date from 2017 or earlier. The market has changed: five years later, an insurer went to court over a declaration about exactly that, a second factor for administrators. The case comes later.

The lesson for whoever answers is uncomfortable. If the customer asks "do you make backups?" and does not ask "have you ever restored one?", the "yes" is true and leaves the customer deceived. Answering only what was asked protects the sentence and exposes the relationship. The lesson's recommendation: when you know the question missed the target, answer it and add one line with what it should have asked.

# rodar
## Two clocks end a piece of evidence, and one has no date set
Lívia wrote "valid for 365 days" next to the rehearsal. Noemi remembered that the database had been changed. Those are two different clocks. The first is the **calendar**: too much time has passed to keep assuming. The second is the **event**: something changed, and the evidence now speaks of another system. Evidence dies at whichever comes first.

The table below holds Trilho's evidence and the changes the team recorded. The dates in two rows appeared in the first pass. The others are invented in the same way. The query says what is valid on 26 December 2026.

```sql rodar
create table evidence(control text, made date, days int);
insert into evidence values
  ('second factor', date '2026-12-01', 90),
  ('restore', date '2025-10-05', 365),
  ('policy', date '2026-03-10', 365),
  ('network', date '2026-11-02', 180);
create table change(control text, day date, what text);
insert into change values
  ('restore', date '2026-02-14', 'new database'),
  ('network', date '2026-12-09', 'opened a region');
with state as (
  select p.control, p.made + p.days as expires,
    min(m.day) as changed
  from evidence p left join change m
    on m.control = p.control and m.day > p.made
  group by p.control, p.made, p.days)
select control, expires, changed,
  case when changed is not null then 'redo: changed'
       when expires < date '2026-12-26' then 'redo: expired'
       else 'valid' end as today
from state order by expires;
```

Look at the network row. By the calendar, it would last until May 2027. The new region, opened on 9 December, brought it down first. And the restore rehearsal, which the first pass treated as expired in October, had already stopped counting in **February**, when the database was changed. For almost eight months, Trilho had evidence within its limit that no longer proved anything.

The second table is the one missing from almost every library of evidence. Without it, nobody finds out. The query has a limit worth stating: it assumes that every change linked to the control brings it down. Changing the colour of a screen brings nothing down. Whoever records the change has to mark which controls it touches, and that mark is a judgement by someone who knows the system.

## Where a limit that is not a round number comes from
Ninety days, one year. Why those numbers? NIST's guide on continuous monitoring gives no table. It gives criteria. The first is **volatility**: how often a control tends to change after it is put in place. Settings and inventory change a lot and call for frequent checks. Job descriptions change little and call for fewer. Possible harm, known weaknesses and information about threats also count [@nist800137, p. 25-26].

Two of those criteria and the cost of the evidence can be turned into a calculation. The question: how often is it worth renewing?

::: teorema When a best interval exists, and when it does not
The control breaks without warning, on average once every $m$ days, with a constant chance over time. Renewing the evidence costs $c$ and repairs whatever is broken. Each day with the control broken and the evidence saying "yes" costs $L$. Renewing every $T$ days, the average cost per day is

$$ g(T) = \frac{c}{T} + L\left(1 - \frac{1 - e^{-T/m}}{T/m}\right) $$

If $c < L\,m$, there is a single $T$ that minimises $g$, given by $1 - e^{-u}(1+u) = \frac{c}{L\,m}$, with $u = T/m$. If $c \ge L\,m$, no interval pays: the longer it is, the lower the cost.
:::

::: demonstracao
Let $X$ be the time until the break, with $\Pr[X > t] = e^{-t/m}$. In a cycle of $T$ days, the time with the control broken is $T - X$ when $X < T$, and zero otherwise. The average **good** time is $\int_0^T e^{-t/m}\,dt = m(1 - e^{-T/m})$. The average broken time is $T - m(1 - e^{-T/m})$. Multiplying by $L$, adding $c$ and dividing by $T$ gives $g(T)$.

To find the minimum, differentiate. The result can be arranged as

$$ g'(T) = \frac{1}{T^2}\left[ L\,m\left(1 - e^{-u}(1+u)\right) - c \right] $$

The function $h(u) = 1 - e^{-u}(1+u)$ starts at zero, and its derivative is $u\,e^{-u}$, positive for $u > 0$. So $h$ always grows, and its limit is 1. If $c < L\,m$, the bracket is negative at the start, crosses zero once and stays positive: there is a minimum, and only one. If $c \ge L\,m$, the bracket is negative for every $T$, and $g$ only falls.
:::

When the interval is short compared with $m$, the exponential can be replaced by its first terms, and a rule of thumb is left: $T \approx \sqrt{2cm/L}$. It has the same form as the classic calculation for order quantities. Doubling the cost of the evidence does not double the interval; it multiplies it by 1.4.

The program works out the exact interval and the rule of thumb for four controls. All the numbers are invented: cost in hours of work, average life in days and harm in hours per day.

```python rodar
from math import exp, sqrt


def interval(cost, life, harm):
    target = cost / (life * harm)
    if target >= 1:
        return None
    low, high = 0.0, 60.0
    for _ in range(80):
        u = (low + high) / 2
        if 1 - exp(-u) * (1 + u) < target:
            low = u
        else:
            high = u
    return u * life


cases = [
    ("access list", 1, 60, 0.05),
    ("restore rehearsal", 16, 240, 0.20),
    ("approved policy", 4, 900, 0.01),
    ("network drawing", 12, 100, 0.10),
]
for name, cost, life, harm in cases:
    exact = interval(cost, life, harm)
    short = sqrt(2 * cost * life / harm)
    text = "never pays" if exact is None else f"{exact:.0f}"
    print(f"{name:18} {text:>12}  shortcut {short:.0f}")
```

Three readings. The access list, cheap and volatile, calls for renewal every ten weeks. The restore rehearsal, expensive, calls for about nine months. The rule of thumb always errs on the short side, and errs a lot when the interval is long.

The last row is the most interesting. The network drawing costs 12 hours to redo and changes so much that any calendar loses. That does **not** mean "never update it". It means the calendar is the wrong tool: either the evidence starts being produced by itself, which brings $c$ down, or it is redone when the network changes. This is the economic argument for automating, and it points at the volatile evidence first.

::: limite What the calculation does not know
Nobody at Trilho knows $m$ and $L$ this precisely. The calculation assumes that the repair is immediate, that the break gives no warning and that its chance does not change over time. Use the result to **rank** controls and to discuss why two of them have the same limit. Do not write it into a contract.
:::

```svg alt="Two bars on the same timeline: the calendar one runs from October 2025 to October 2026; the events one is cut short in February, when the database changed" legenda="Compare the two bars. The dashed stretch is the almost eight months in which the evidence was within its limit and no longer proved anything."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Two clocks for the same rehearsal</text><text x="30" y="62" font-size="15" fill="#a9b7c6" text-anchor="start">By the calendar</text><rect x="30.0" y="72" width="277.6" height="30" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="168.4" y="92" font-size="15" fill="#6aaeff" text-anchor="middle">valid for 365 days</text><text x="30" y="136" font-size="15" fill="#a9b7c6" text-anchor="start">By what happened</text><rect x="30.0" y="146" width="100.4" height="30" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="80.2" y="166" font-size="15" fill="#34d399" text-anchor="middle">valid</text><rect x="130.4" y="146" width="177.2" height="30" fill="#43242a" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="218.6" y="166" font-size="15" fill="#fb8b8b" text-anchor="middle">proves nothing now</text><path d="M30 204H370" stroke="#a9b7c6" stroke-width="2"/><path d="M30.0 198V210" stroke="#e6edf3" stroke-width="2"/><text x="30.0" y="228" font-size="15" fill="#e6edf3" text-anchor="start">Oct 2025</text><path d="M130.4 198V210" stroke="#e6edf3" stroke-width="2"/><text x="130.4" y="252" font-size="15" fill="#e6edf3" text-anchor="middle">Feb: new database</text><path d="M307.6 198V210" stroke="#e6edf3" stroke-width="2"/><text x="307.6" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">Oct 2026</text><path d="M370.0 198V210" stroke="#e6edf3" stroke-width="2"/><text x="370.0" y="252" font-size="15" fill="#e6edf3" text-anchor="end">Dec: today</text><path d="M130.4 176V198M307.6 102V198" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="200" y="276" font-size="15" fill="#facc15" text-anchor="middle">Evidence dies at whichever comes first</text></svg>
```

## Twenty-five good accounts do not prove two hundred
Trilho has 200 accounts. Lívia opened 25, all with a second factor, and wants to write "yes, all of them". How much does that prove?

The right question runs the other way: if there were accounts without a second factor, what is the chance that Lívia came across none of them? When she draws without repeating, the answer is a matter of counting. With 5 faulty accounts in 200, the chance that $n$ drawn accounts miss them all is $\binom{195}{n} / \binom{200}{n}$.

```python rodar
from math import comb


def missed(total, faulty, seen):
    return comb(total - faulty, seen) / comb(total, seen)


for seen in (4, 20, 40, 100, 190):
    chance = missed(200, 5, seen)
    print(f"{seen:3} accounts seen: {chance:5.1%} of finding none")

smallest = next(n for n in range(1, 201) if missed(200, 5, n) <= 0.05)
print("to be wrong at most 5%:", smallest, "accounts")

ceiling = max(f for f in range(0, 176) if missed(200, f, 25) > 0.05)
print("25 seen, no fault: up to", ceiling, "may exist")
```

With 20 accounts, Lívia would let five faults through more than half the time. To bring the error down to 5%, she would have to open 90. And the 25 she saw are compatible with up to 21 faulty accounts, more than one in ten.

This is a real problem among professionals. Logan Therrien and John Hastings asked certified assessors in the American defence security programme how many accounts they would examine in an organisation with 200 users and 4 sites. The answers ran from 1% to 3% up to 95% to 100%. Several fell between 10% and 20% [@therrien2026, p. 4]. By the program above, the first group would miss five faulty accounts nine times in ten, and the one with 20 accounts, six in ten. Only 2 of the 17 said they followed a quantitative model [@therrien2026, p. 3-4].

These are 17 replies from 556 invitations, and the authors treat the work as exploratory [@therrien2026, p. 5]. Several assessors gave a better answer than a percentage: look by **group**, with accounts at every level of privilege, from every site. It makes sense. Accounts without a second factor do not scatter at random. They gather among emergency accounts, service accounts and people who arrived through an acquisition.

Trilho's way out is cheaper than statistics. Accounts live in a system, and a system can list **all of them**. The auditing standard names this very case: a hundred per cent examination makes sense when it can be automated [@as1105, § 24]. Sampling is for what needs a human eye. When you do sample, write: "25 of 200, drawn at random on 1 December, no fault found". The sentence is weaker than "all" and will still be true tomorrow.

## The library pays for itself from how many questionnaires?
The decision in the first pass chose to keep a library of evidence. It has a price, and the calculation fits on one line. The numbers are invented: answering from scratch takes 20 hours; with the library, 6; building it costs 80 hours, and keeping it, 5 a month.

| Questionnaires a year | From scratch | Library, first year | Library, afterwards |
|---|---|---|---|
| 2 | 40 h | 152 h | 72 h |
| 5 | 100 h | 170 h | 90 h |
| 10 | 200 h | 200 h | 120 h |
| 12 | 240 h | 212 h | 132 h |

In the first year, the break-even is at ten. After that, at a little over four a year. Trilho receives three a quarter, twelve a year, and gains 28 hours in the first year and 108 in the second. Anyone who receives two should build nothing.

The table leaves out what weighs most. The 5 hours a month buy something else: the discovery, in February, that the new database had brought the evidence down. Whoever answers from scratch finds that out the day before, with Samir waiting. It also leaves out a cost: the library gathers in one place the description of your defences and your faults. It needs access control as good as that of the systems it describes.

## Forty nearly certain "yes" answers make a form that is almost certainly wrong
Suppose each answer, on its own, has a 98% chance of being right. It sounds excellent. On a form with 40 independent answers, the chance that **all** are right is $0.98^{40} \approx 45\%$. With 180, it falls below 3%.

The answers are not truly independent: the same person in a hurry gets several wrong, and the same evidence supports several others. The calculation serves a modest and important conclusion. A long questionnaire delivered as perfect almost certainly has a mistake in it. So the process needs a way to **correct after sending**, with a name and a deadline. Whoever pretends they will not be wrong has no path on the day they find out.

# linhas
## Before answering, translate the question
The same word has two sizes at the two ends of the conversation. Here are four common ailments of questions and the remedy for each. The examples are fictional.

| The question arrives like this | The fault | Answer like this |
|---|---|---|
| "Is data encrypted in transit and at rest?" | Two questions in one | Separate them: "In transit, yes, for every customer connection. At rest, yes for the database; we do not know for the backups; check due on 20 January" |
| "Do you follow industry best practice?" | It cannot be false | Swap it for the fact: "We use control list X as a guide. Last reviewed in August" |
| "Is all access reviewed periodically?" | "All" and "periodically" with no measure | Give the numbers: "Administration accounts, every 90 days. The rest, once a year" |
| "Does the supplier have ISO 27001?" | It asks for the paper, and the paper has a scope | "Certificate for the bookings service. Payments is outside the scope" |

The second row deserves attention. A sentence that cannot be false does not inform either. Whoever writes it feels protected. Whoever reads it has learnt that you avoided the question.

When the translation changes the meaning, write your reading into the answer: "we take 'periodically' to mean every 90 days". Whoever asked can correct it. Without that, each side takes a different question home.

## Trilho's sheet, with the six fields filled in
The entries are fictional. The first two items are those of the first pass. The third and the fourth were created to show other kinds of answer.

| Question | Claim and scope | Evidence and link | Date and validity | Owner |
|---|---|---|---|---|
| Second factor for administrators? | **Yes.** The 14 administration accounts of the three environments, including the 2 emergency ones | System report with every account and the method used at each sign-in | 1 Dec 2026. Valid for 90 days, or until the access system changes | Lívia |
| Backup restored? | **Partly.** Bookings and payments, with the old database. Reports never | Rehearsal minutes. They show two environments coming back **as they were** in 2025 | 5 Oct 2025. Expired: the database changed in Feb 2026. New rehearsal on 20 Jan 2027 | Noemi |
| Physical security of the data centre? | **Inherited** from the cloud company. Our part: who may request access | The cloud's audit report, for 2026. Our list of authorised people | Report: until the next one is out. List: 90 days | Noemi |
| Reward programme for finding flaws? | **No**, and none planned for 2027 | Compensation: annual penetration test and a public channel for reports | Test of Aug 2026. Valid for a year or until a major change | Lívia |

Read the backup row in the link column. The words "as they were" are the most honest on the sheet. They do not hide the rehearsal, which happened, and do not use it to claim what it does not show.

The "inherited" row is where people promise most without meaning to. The cloud looks after the building. It does not look after who, at Trilho, can raise a ticket asking for access. Inheriting a control without stating your half means declaring that someone does a thing nobody does.

## Write the evidence for someone who was not there
Noemi remembers the rehearsal. The minutes have to serve a person who never saw it, in another year, in a hurry. Compare two versions. Both are fictional.

::: exemplo The minutes that prove nothing and the minutes that prove something
**Before:** "05/10. Restore test carried out successfully. Attendees: operations team."

**After:** "Restore rehearsal of 20 January 2027, from 9 am to 4.40 pm. **What came back:** bookings and payments, from the previous night's backup, on new, empty machines. **What did not come back:** reports; the backup key did not open, and the cause is that it was changed in November. **Time:** bookings, 2h10; payments, 4h35. **Data lost:** the last 9 hours. **How we checked:** a count of records and ten bookings drawn at random, compared one by one. **Who saw it:** operations, plus one person from customer service. **Next:** reports, 3 February."
:::

The second set of minutes tells of a failure and proves more. It says where it started from, what was checked and by whom. Whoever reads it can disagree, and that is what makes it evidence. "Successfully" gives nothing to hold on to.

Notice the key changed in November. Nobody would find that out through a questionnaire. The rehearsal found the fault because it was a **test**, in NIST's sense: put the thing to work and compare it with what was expected.

## A well-written "no" has four sentences
A "no" is frightening because it usually arrives alone. In company, it becomes a decision the customer can take.

1. **The fact.** "Restoring the reports environment has never been tested."
2. **The effect.** "If it goes down, reports may take days to return. Bookings and payments do not depend on it."
3. **What lowers the risk today.** "The backup runs every night, and the source data is kept for 30 days."
4. **The decision.** "Rehearsal with all three environments on 20 January. Owner: Noemi. We will send the result on the 22nd, **even if it fails**."

The last part of the fourth sentence costs little and changes the tone of the rest. It says that the customer will know either way.

There is a different "no": the one that will never become "yes". A company of eight people will not have an operations centre watching the screen in the small hours. Promising a date for that swaps an uncomfortable truth for a polite lie. Say that you do not have it, that you will not have it this year and what exists in its place. If the customer really does need it, the best outcome is for both to find out now.

The American government turned a version of this reasoning into a rule. A defence supplier works out its own security score and reports, alongside it, **the date by which it expects to reach the top score**, based on a plan of action. And the clause states the confidence in the score: low, "because it is a self-generated score" [@dfars7020, p. 1-2]. The text we read is the 2022 edition. Two ideas there are worth copying. What is incomplete has a place on the form. And self-assessment is born with a label saying how much it is worth.

## Does admitting a gap break trust?
Samir thinks so. Research on repairing trust helps, with a warning: it studies what to do **after** a violation, and not candour before a contract.

Peter Kim, Donald Ferrin, Cecily Cooper and Kurt Dirks compared apologising with denying, in two experiments. The better path depended on the kind of failure. When the suspicion was about **competence**, owning up worked better. When it was about **integrity**, denial worked better. And it all turned against those who denied if evidence of guilt appeared later [@kim2004]. We read the abstract; the settings were laboratory ones.

The lesson's reading: "our rehearsal has expired" is a failure of competence, of the kind people forgive. "We said we had a rehearsal and we did not" is a failure of integrity. The same fact changes category at the moment someone ticks "yes". Rounding up does not hide the problem. It promotes it to a more expensive kind.

A note against optimism. None of this guarantees that honesty wins the contract. A buyer who adds up "yes" answers and sorts the spreadsheet punishes whoever writes "partly". When you see that this is the game, look for the person who decides, show the evidence for what exists and ask what is indispensable. If the answer is "the system only accepts yes", you have learnt something about how the first fault will be treated.

## Show enough to convince, and nothing that helps an attack
Evidence is information about your defences. Sending it by email to twelve people at a company you met on Tuesday creates a new risk. Three levels settle almost every case.

| Level | What goes | How |
|---|---|---|
| Open | What the company would publish: certificates with their scope, a summary of practices, a contact for reporting flaws | Public page, with a date |
| In confidence | Audit report, summary of the penetration test, rehearsal minutes without names | After the agreement is signed, with a mark of who received it |
| On screen only | List of accounts, a flaw still open, network drawing, settings | A meeting with someone from the field on the customer's side; nothing is sent |

What never goes, at any level: passwords, keys, customer data, personal data about the team. An access report with each person's name and times is personal data. Replace names with roles before showing it, and remember that the person on the other side does not need them either. The handling of such data has its own rules, covered in [aula:lgpd].

The third level has an advantage that is not about security. On screen, whoever asks gets to ask the second question. Half the doubts end there.

## Before sending, someone tries to knock it down
Whoever writes an assurance case has a known enemy: looking only for what confirms. The field's remedy is to record **objections** to each claim and work each one through to the end. The objection may be rebutted, may lead to a repair or may be accepted as a remaining risk, by conscious decision. Bloomfield and Rushby point out that an objection is not a criticism of the person who wrote the case: it is part of the work [@bloomfield2024, p. 55-56].

Does it work? Simon Diemert, Caleb Shortt and Jens Weber interviewed 19 professionals who write these cases. One said that the team already delivered cases with each version of the product and, on using objections for the first time, found about 25 problems it had never seen. Some 12 had no quick fix [@diemert2024, p. 16]. It is an account, and not a measurement. The same study records the difficulty: nobody quite knows when to stop objecting.

For a questionnaire, half an hour with someone who did **not** write the answers already pays. Five ready-made objections:

1. Is there any account, environment or customer for which this is false?
2. What has changed since the date of the evidence?
3. If the customer asks to see it now, who shows it, and what?
4. Has another customer received a different answer for the same thing?
5. Has whoever works with this every day read this sentence? What would they change?

The fifth finds the most. Whoever runs the system knows where it does not do what the document says.

## Whoever signs has to be able to say no
At Trilho, Lívia held back the sending. In another company, the same person reports to sales, has a sales target and receives the form at six in the evening of the day before. A process that produces true answers is designed, and it has four pieces.

- **The owner of the answer is whoever does the work.** Noemi answers for the backup. Lívia gathers and reviews. Samir sends, and does not edit the technical part.
- **The sentence has one home.** The text for each control lives in the library. Whoever needs other wording for a customer changes it there, and the owner approves.
- **Disagreement has a path.** If sales and security do not agree, it goes up to a person named beforehand, and the decision is written down. Who may accept which risk is the subject of [aula:apetite].
- **Each promise becomes a task.** "Rehearsal on 20 January" was written for a customer. The same day, it goes into the team's diary. A promise that exists only on the form is a debt with no known creditor, and the team will find out through a reminder.

The last piece explains many false answers. Whoever wrote "by March" believed in March. Nobody told Noemi.

## A route for the next questionnaire that arrives
1. **Read it whole before answering any line.** Half an hour. Mark the questions you did not understand and those that decide the purchase.
2. **Ask whoever sent it three things.** Which of our data or services will you use? Do you accept "partly" with a date? Do the answers go into the contract?
3. **Set the scope in one sentence** and put it at the top: "answers about the bookings service, in December 2026". It applies to everything that does not say otherwise.
4. **Link each question to a control of yours.** What links to nothing is a new question or a new gap. Both are of interest.
5. **Check the state of each piece of evidence** with the two-clock rule: date and change.
6. **Split by owner** and send small blocks, with a deadline and the reason.
7. **Do the round of five objections** with someone from outside.
8. **Send, keep the exact copy and put the promises in the diary** on the same day.

The second step saves more than all the others. Many forms are sent whole out of habit, and whoever sends them does not know that half does not apply.

## What happens after sending
The answer you sent stays alive for as long as the contract lasts. If someone switches off one account's second factor in April to deal with an emergency, December's sentence has become false, and whoever received it still relies on it. Keep three things for each questionnaire: **what was sent**, word for word; **to whom and when**; and **which controls** the answer used. When a control falls, the list of who to tell comes out in a minute.

When should you tell them? The contract usually says; if it does not, Joana's question works as a yardstick: "if I knew this, would my decision be different?". A one-hour fault on an unused account does not pass it. Discovering that the report never included the emergency accounts does.

## The wrong answer was signed by the person who is now your boss
The whole route above assumes that the correction belongs to whoever answered. And when it does not? The scene is composite and fictional, with invented numbers.

Ícaro joined a subtitling company of 48 people four months ago. It receives films before their release, and so its clients ask a great many questions. The largest of them, 30% of revenue, renews its contract in three weeks. Ícaro is preparing the new questionnaire and opens the one from two years ago to compare.

Question 27 said: "Are video files deleted within 30 days of delivery?". Answer: "Yes". Signed by Paloma, then a coordinator. Today she is director of operations, and she is the one who hired him.

He checks. The server used by people who subtitle from home holds 6,200 files. Of those, **1,140 are past the 30 days**, more than 18%. The oldest is 26 months old. The "yes" was already false when it was signed.

### The sentence that settles everything too fast
Paloma listens, turns pale and is quick: "Delete them today. Then the answer becomes true".

The sentence is worth understanding before it is judged. In 2024 she had two days for 140 questions. She looked at the main server, where automatic cleaning works to this day. Nobody told her about the other one. Her answer was sincere, and it had a scope she did not know she was using. Now she is thinking of 48 jobs.

And part of her sentence is right. The files **do** have to go. The flaw is in the order. Deleting before noting destroys the only list of what was left exposed, whose it was and for how long. And an answer that becomes true today does not make the one from two years ago true.

Ícaro has something to lose. He is on probation, and the person who will assess him is the one who signed. If he keeps quiet, nobody will know that he saw. Until somebody asks who generated that listing.

### Three ways of telling, and what each one charges
**Correct it going forward.** In the new questionnaire the answer becomes "in part", with a date. It is true. The client will compare it with the old one and ask what changed. The company will have chosen to be found out.

**Tell after the renewal.** That protects three quiet weeks, and the 48 jobs in the short term. It exchanges a mistake made in 2024 for an omission made now, by people who already knew. It is the change of category this part described under "Does admitting a gap break trust?".

**Tell before, by the person who signed.** That is what they do. First they save the list: name, date, client. They ring the lawyer the same day, because the contract may set a deadline for notice. Only then do they delete. On Thursday Paloma telephones the client: "our answer 27, from 2024, was wrong. I was the one who signed it. I have the list of what is yours and what we have already done".

The price is not symbolic. The client suspends deliveries until an audit, and the renewal slips by five weeks. One big film goes to a competitor. In April the company postpones two hires. Keeping quiet might have cost nothing. Nobody there will ever know.

### The signature did not do its job
Paloma signed underneath "I declare that the information is true". What was that for?

A famous article from 2012 said that signing at the **start** of a form, rather than at the end, reduced dishonesty. Governments took up the idea. In 2020 a group that included the original authors tried again, in six studies, and found no effect at all from where the signature goes [@kristal2020]. The 2012 article was retracted in 2021 [@pnas2021]. The 2020 one received a correction in June 2026, for errors in a table and in sample descriptions; it keeps the absence of effect.

Mind the reach. These are short tasks, for small sums, and what was compared was the **place** of the signature. The studies do not say that signing is useless. What they remove is the hope that the form will produce truth by itself. And Paloma's case was not even one of dishonesty. No signature, anywhere on the page, would have shown her the second server. Somebody who subtitles from home would have, if anyone had asked.

::: exercicio The nine o'clock conversation
You are Ícaro. You have the listing and fifteen minutes with Paloma, before she knows anything. Write your opening sentences, six at most, and your answer to "delete them today".
:::
::: solucao
One version: "Paloma, I found something in answer 27 from 2024, and I wanted to talk to you before anyone else. The main server clears at 30 days, as it says. The one used by people working from home does not: there are 1,140 files past the limit. From what I have seen, nobody had a way of knowing at the time. The renewal is in three weeks, and I would like the news to come from us." To "delete them today": "We will delete them, and today. First I need to save the list of what was there, because without it we do not even know whom to tell. Can we ring the lawyer at ten?"

**Marking, from 0 to 5.** Tells her first, with the fact and the number (1). Separates the mistake from the person, without inventing an innocence that was not checked (1). Refuses to delete before saving the list, and says why (2). Proposes the next step, with a time (1). If she orders the deletion anyway, Ícaro takes the case to the lawyer or to the company's reporting channel, in writing. That is not to be used as a threat in the first conversation.
:::

**One step up.** A principal looks for the "yes" that nobody could check alone, and gives it a second owner. The partner who runs the company remembers 2024: she asked for the form "yesterday" and thanked Paloma for being fast. Now she decides more than the phone call. If Ícaro passes his probation and Paloma stays a director, those 48 people will have learned what happens to people who tell. If either of them is gone by July, they will have learned that too.

# quebre
## The answer said "second factor", and the insurance ceased to exist
In March 2022, the president of an American electronics manufacturer, International Control Services, signed an application for cyber insurance and a declaration on the use of a second factor. The policy began on 4 April. In May, the company suffered a ransomware attack [@insurancejournal2022ago].

In the investigation, the insurer Travelers said it had discovered that the second factor protected **only the firewall**, and no other digital asset, including the server. In July, it asked the court to void the policy, arguing that it would not have issued it had it known [@insurancejournal2022jul]. In August, the two sides asked together for it to be voided from the start. No cover, for any past, present or future event [@insurancejournal2022ago].

Compare it with the first pass. Trilho restored two environments out of three and answered "yes". The manufacturer had a second factor in one place and, according to the accusation, declared that it had it for administrative access. It is the same rounding up. The difference lies in what it brought down.

::: limite What is not known
We read the insurance trade press, and not the court file. The agreement closed the case without a judge deciding whether there was intent. The company did not respond to the report's request for comment. Whoever filled in the form may have believed the answer, or read the question differently.
:::

The last sentence in the box teaches the most. If the person **believed** it, then what was missing was someone to ask "on which systems?". Good faith does not bring the cover back.

## The score was 104, became −142, and nobody corrected it
MORSECORP, of Massachusetts, provided services to the United States Army and Air Force. The contracts required a list of security controls, and the company worked out its own score. The scale runs from −203 to 110. The facts below were acknowledged by the company in its settlement with the Department of Justice [@doj2025morse].

| When | What happened |
|---|---|
| January 2021 | The company reports a score of **104** |
| July 2022 | A consultancy it hired warns that the score is **−142** |
| March 2023 | A government subpoena arrives |
| June 2023 | The score is corrected in the official system |
| March 2025 | Settlement of 4.6 million dollars |

```svg alt="Chart with a high line at 104 from January 2021 to June 2023 and a low one at minus 142 starting in July 2022" legenda="The top line is what the government saw. The bottom one is what the company already knew. The bigger problem is the width of the stretch where both exist."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="200" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The declared score and the measured one</text><path d="M56 46V238H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="57.0" font-size="15" fill="#a9b7c6" text-anchor="end">110</text><text x="50" y="120.3" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="50" y="237.0" font-size="15" fill="#a9b7c6" text-anchor="end">−203</text><path d="M56 115.3H384" stroke="#2a3139" stroke-width="2"/><path d="M76.0 55.5H356.0" stroke="#fb8b8b" stroke-width="4"/><path d="M249.8 196.9H356.0" stroke="#34d399" stroke-width="4" stroke-dasharray="7 5"/><path d="M249.8 55.5V196.9" stroke="#facc15" stroke-width="2" stroke-dasharray="3 4"/><text x="162.9" y="79.5" font-size="15" fill="#fb8b8b" text-anchor="middle">declared: 104</text><text x="241.8" y="201.9" font-size="15" fill="#34d399" text-anchor="end">measured: −142</text><text x="302.9" y="126.8" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">11 months</text><text x="302.9" y="146.8" font-size="15" fill="#facc15" text-anchor="middle">uncorrected</text><text x="70.0" y="260" font-size="15" fill="#e6edf3" text-anchor="start">Jan 2021</text><text x="249.8" y="260" font-size="15" fill="#e6edf3" text-anchor="middle">Jul 2022</text><text x="362.0" y="260" font-size="15" fill="#e6edf3" text-anchor="end">Jun 2023</text><text x="200" y="296" font-size="15" fill="#a9b7c6" text-anchor="middle">The scale runs from −203 to 110</text></svg>
```

The gap of 246 points catches the eye. The lesson here lies in the **eleven months** between the second and the fourth rows. A wrong score in 2021 may be a mistake. In July 2022, the company came to know. The old answer stayed up, and each month changed what it was.

The case began with a report from inside, under a law that lets the person who reports receive part of the amount. That adds a practical reason to the others. Someone on the team always knows. A culture in which a person can say "this answer is wrong" and see the correction go out protects the company better than any legal review.

## The inspectors went to check, and nobody had checked before
One case may be bad luck. In 2019, the inspector general of the American Department of Defense examined how suppliers protected government information on their own systems. The contract obliged them to follow a list of controls. The inspector general concluded that they did not follow it consistently: missing second factors, weak passwords, known flaws left unrepaired and incidents left unrecorded [@fcw2019].

The most useful finding is on the other side of the counter. The department **did not know** how much of its information was with suppliers and could not say whether they were protecting it [@fcw2019]. The obligation existed, the declaration existed, and there was nobody whose task was to look. Self-declaration without checking kept both sides comfortable for years. We read the news report about the audit, and not the audit; it does not say how many companies were visited.

## Brazil asked for evidence as well, and the answers contradicted themselves
Brazil's Federal Court of Accounts, the TCU, did something very close to Banco Alameda's questionnaire between 2020 and 2021. It asked federal public bodies about backups, with an online form, and requested attachments for the main answers. Of the 422 approached, 410 replied [@tcunoticia2021]. Watch what happens to each "yes" when the next question arrives.

| The question | What they answered |
|---|---|
| Do you have a backup policy? | 202 of 410 have a document. Of these, 98 **have not formally approved it** [@tcunoticia2021] |
| Do you test restoring? | 194 of 410 say yes. Of these, 116 **do not document** the test [@tcubackup2021, p. 17] |
| How often do you test restoring the main database? | Of the 176 that had said they test it, 11 answer here that they **do not** [@tcubackup2021, p. 16] |

The third row is a precious finding. The same people, on the same form, a few questions later. Nobody had to visit anything to find the eleven: the second question asked for a number, and the "yes" did not survive it.

The report is frank about its own limits. There were no visits, the answer belongs to whoever gave it, and asking for an attachment reduces the risk of an unreal answer without removing it. When the auditors found inconsistencies, the answers were kept as they came [@tcubackup2021, p. 2 and 4]. A form with attachments is better than one without, and it is still a form.

Two techniques follow for whoever answers. Before writing "yes", ask yourself the next question: **how often, when was the last time, where is the record?** And read the whole form looking for questions about the same control. The customer will compare them.

## The certificate can also say more than it saw
If the supplier's word is weak, does a certificate settle it? Rahaman, Wang and Yao built an online shop with 35 planted flaws and hired six services that check sites against the card industry's standard. They repaired only what the service told them to and asked for the certificate. All six certified servers that still had serious flaws. Then the team examined 1,203 real shops, and 86% had at least one violation that should have failed them [@rahaman2019, p. 1-2 of the 2020 version].

The authors touch on the cause: a checker that lives off approved customers has a reason to be kind. And they point to a way out: this market has a central council, which could tighten its control of the checkers [@rahaman2019, p. 12 of the 2020 version]. The study covers six automatic scanning services, in one industry. It does not apply to an audit with people inside the company. Who pays for the audit, and what that changes, is the subject of [aula:duedil].

There is a second problem, a quieter one. Rock Stevens and colleagues read three American compliance standards line by line and asked: if a company follows this **to the letter**, what risks remain? They found 148 points. Experts examined 49 of them, confirmed 36, found 10 plausible and rejected 3 [@stevens2020, p. 1-2]. Among the causes are badly defined deadlines and sentences with no subject, which do not say who has to act. One team preparing for the auditors' visit spent about four months on it [@stevens2020, p. 7].

For whoever answers, the consequence is direct. "We comply with standard X" is a claim about the standard. The customer hears a claim about security. When you know of a risk the standard does not cover, the honest sentence has both halves.

## Adopting it for show weakens what was bought for protection
Why would an organisation have a control on paper only? The sociology of organisations has an old answer: practices are also adopted to look legitimate to whoever is watching. Corey Angst, Emily Block, John D'Arcy and Ken Kelley took this idea to data breaches. They brought together more than 5,000 American hospitals and 938 breaches, from 2005 to 2013, and separated two groups: those that tended to adopt technology **symbolically** and those that built it into the work [@angst2017, p. 893].

The result went against the authors' own expectation. Using more security did not, on its own, reduce breaches. In the symbolic group, the investment yielded less. Where security entered the routine, breaches fell, and only after some time [@angst2017, p. 893].

Mind the reach. The "symbolic" group was inferred from features such as age, size and type of hospital, and not observed from inside. The data are about hospitals and known breaches. For this lesson, what remains is a good question about each "yes": **did anyone change how they work because of this control, or does it only exist when people ask?**

## Passing the test and still passing are different things
Verizon has published data on card standard assessments for years. The interesting number is that of the check **in the middle of the period**, done before the formal annual validation. In 2019, 27.9% of organisations kept every control in place. In 2020, 43.4%. Nearly all had passed an earlier validation [@verizon2022, p. 82].

In other words, in 2020, more than half of those that once deserved the paper would not have deserved it on the day of the mid-year visit. That was 98 of 173 assessments, and the report warns that the sample does not represent every company [@verizon2022, p. 143-144]. Verizon sells this kind of service. The drift, however, tends to be small: on average, 4% of the controls were out of place in 2020 [@verizon2022, p. 143].

This is the best argument we found for the validity column. Evidence does not become false through bad faith. It becomes false because the company keeps running.

## But does asking for evidence improve anything?
After so many failures, a reader may conclude that declarations and badges are theatre. The best counterexample we found comes from the United Kingdom, and it is a **cheap** badge, based largely on verified self-assessment.

Cyber Essentials requires five groups of technical controls. José Such and colleagues evaluated the controls and concluded that they work well against remote attacks made with common tools [@such2019]. We read the abstract. In the evaluation commissioned by the government, an insurance figure appears: 80% fewer claims among organisations with the badge, compared with others on the same policy and without it [@cyberessentials2024].

The figure does not prove that the badge caused the difference. Whoever seeks a badge may already be more careful, and the report itself discusses how hard it is to separate the causes [@cyberessentials2024]. Both readings are compatible with a smaller conclusion: a **short** set of controls, with a specific question and a checked answer, does more than a thousand questions with no reader.

And does it relieve whoever answers? A little. Users of the badge estimated spending 264 minutes, on average, to assess a supplier without it, and 58 minutes less when the supplier had it [@cyberessentials2024]. These are estimates from memory, and the report calls for caution. Notice that most of the work remains.

## The more specific the sentence, the more it binds
After the 2020 attack on SolarWinds, the United States securities commission sued the company and its head of security over statements about security practices. In July 2024, a federal judge threw out most of the case, including everything about the disclosures made after the attack.

One part stayed standing, and it is the one that matters here: the **security statement** the company had kept on its website since 2017. The judge wrote that the accusation plausibly described sustained falsehoods about the quality of access controls, and that they were material for a company selling to customers for whom security is paramount [@techtarget2024]. He was assessing whether the case could go on, and not whether the accusation was true. In November 2025, the commission dropped what was left [@register2025]. Nobody proved anything at trial.

A company's security page is a questionnaire answered for everyone at once. It tends to be written once, by whoever looks after the image, and rarely makes the list of documents to check. Put yours on it.

A cynical reading of the case would be to always write vaguely. The cost shows on the other side, because a vague answer is no use to someone who has to decide. This lesson takes another path: specific **and** with a date, a scope and exceptions. "The 14 administration accounts, on 1 December" binds you far less than "we require a second factor", and informs far more.

## What Brazilian law says about promising what does not exist
The reading below is dated 29 December 2026 and is for study. It is not legal advice. Before signing, correcting or contesting an answer, talk to a lawyer.

| Text | What it says | What it reminds whoever answers |
|---|---|---|
| *Código Civil* (Civil Code), art. 422 | The parties must act with probity and good faith in concluding and performing the contract [@codigocivil2002, art. 422] | The duty does not end at the signature |
| *Código Civil*, art. 147 | Intentional silence about a fact the other party does not know is wilful omission, if it is proved that without it the deal would not have been made [@codigocivil2002, art. 147] | Keeping quiet on purpose about the rehearsal that failed has a name |
| *Código Civil*, art. 113 | Deals are interpreted according to good faith and custom; how the parties behave afterwards counts [@codigocivil2002, art. 113] | "Yes" will be read in the sense the customer could understand |
| *Lei de Licitações* (public procurement law), art. 155, VIII | Making a false declaration during the tender or the performance of the contract is an offence by the contractor [@lei14133, art. 155] | It applies to those who sell to government, during performance too |

The form becomes an obligation when the contract cites it, and many do: "the supplier's answers form part of this agreement". Look for that sentence before answering, and not after. What it does and how to negotiate it are in [aula:clausulas].

## A machine that answers fast also rounds up
Artificial intelligence tools promise to fill in the questionnaire in minutes, from old answers. The risk is plain to anyone who has read this far: they learn from the "yes" of 2025, which has no date.

A 2026 study tested something close. Allison Wilson's team built a system that reads an organisation's evidence and says whether a control is met. They tested it on four simulated organisations and 14 controls, with auditors judging. The score for factual accuracy was 3.75 out of 5. The score for "the evidence supplied supports the result" was 3.20. The authors themselves point to **overly permissive** labels and to a case in which the system read part of an equipment spreadsheet and drew a conclusion about the whole [@wilson2026, p. 6]. Human correction was often in the direction of tightening.

Part of the low score comes from evidence left incomplete on purpose, as the text warns. The pattern of errors is familiar all the same: generalising from the part to the whole and rounding up. The machine errs like the person in a hurry, and faster. The use that holds up: it finds in the library the control the question asks about and drafts the sentence. Whoever checks scope, date and link is the owner. And evidence containing an open flaw does not go into a third party's tool without someone authorising it.

## Who pays the bill for the form
The questionnaire moves work and risk downwards. The large company sends; the small one answers. Kwong and Pearlson note that the major frameworks were not designed for small and medium-sized enterprises, and that it is precisely there that tools designed for corporations fail [@kwong2023, p. 1]. The model from the Brazilian capital markets association, ANBIMA, shows a better measure: twenty questions, with an "under development" among the options for one of them, and a request for the **record of the last test** of restoring [@anbima, p. 13-16].

Inside the company that answers, the weight does not spread evenly either. It falls on whoever knows the system, at the end of the day, without anyone taking another task off the list. And whoever signs carries personal risk: in the SolarWinds case, the head of security was accused together with the company, and the commission dropped the case only two years later. Asking a person to sign what they cannot verify, with a deadline that leaves no time to verify, is an injustice before it is a risk.

If you are the one who **sends** questionnaires, three gestures cost little. Cut the questions whose answer never changed a decision of yours. Accept the document the company has already prepared for another customer. And read "partly" as a sign of care, saying so out loud, because the next company will hear about it.

# agora
## Exercises, from the sentence to the examination case

::: exercicio 1. Repair four answers
All are fictional. State the fault in each and rewrite it.

(a) "We use military-grade encryption across all our systems."
(b) "Backup: yes (daily)." The question was: "Can you recover from the total loss of an environment?"
(c) "ISO 27001 certified." The service under contract runs in a company bought last month.
(d) "Access review: yes." Evidence: a spreadsheet from 11 months ago. The company's policy requires a review every three.
:::

::: solucao
(a) It cannot be false and does not say where. "The production database and the backups are encrypted. Spreadsheets exported by customer service are not. Evidence: settings report of 3 December."

(b) It answers another question. Making a backup is not being able to come back. "We make a daily backup. A full restore was tested on one environment, in August, and took five hours. The other two have not been tested yet; rehearsal on 20 January."

(c) Scope. "We have a certificate for service A. The service you will use came from a company acquired in November and is **outside** it. For that service, we show controls 1, 2 and 3 today."

(d) The evidence contradicts the claim. If the policy says three months and the last review is eleven months old, the evidence shows that the control **failed** three times. "The policy calls for a quarterly review. The last was in January. We will do the next by the 15th." Sending the spreadsheet without comment would leave the customer to find out alone.
:::

::: exercicio 2. The size of the sample
A company has 60 servers. Someone checked 12, drawn at random, and all were up to date. (a) If 6 were out of date, what is the chance that the 12 drawn would miss them all? (b) Write the honest sentence for the form. (c) What would you propose in place of the sample?
:::

::: solucao
(a) $\binom{54}{12} / \binom{60}{12} \approx 24.5\%$. One time in four, the sample would look perfect with 10% of the servers out of date.

(b) "We checked 12 of 60 servers, drawn at random on 5 December. The 12 were up to date." The reader draws their own conclusion.

(c) A listing of all 60, produced by the system that manages them. If there is a server that system cannot see, it is the most important on the list, and it is worth looking for it by another route, such as the cloud bill.
:::

::: exercicio 3. Which way does the best interval move?
Use the interval theorem. Without redoing the whole calculation, say which way the best interval moves and why, if: (a) the evidence comes to cost a quarter, because it was automated; (b) the system comes to change twice as often; (c) the harm per day doubles. Then show, by the rule of thumb, the size of each change.
:::

::: solucao
The condition is $h(u) = \frac{c}{Lm}$, with $h$ increasing and $T = u\,m$.

(a) The right-hand side falls, so $u$ falls and the interval gets **shorter**. By the rule $T \approx \sqrt{2cm/L}$, a quarter of the cost gives half the interval. Automating is not only a way to spend less: it is a way to check more.

(b) Here $m$ is halved. The rule of thumb says the interval is divided by $\sqrt{2} \approx 1.4$. The right-hand side, however, **doubles**. If it passes 1, there is no longer a best interval, and the calendar loses its meaning. That is the case of the network drawing.

(c) The right-hand side is halved, and the interval is divided by about 1.4.

The effects of (b) and (c) on the rule of thumb are the same and on the condition of existence are opposite: more harm justifies checking; more change can make checking by the calendar useless.
:::

::: exercicio 4. Two answers for the same backup
The first pass said that two of Trilho's customers were given different times for the same backup. Customer A was told "back in 4 hours". Customer B, "back in 24 hours". The 2025 rehearsal took 9 hours for two environments. What does each customer need to know, and what do you do first?
:::

::: solucao
First, find out whether the sentences are about the same thing. "Four hours" may be the target and "24 hours" the contract commitment. If so, both may be true under different names, and the mistake was not saying which was which.

If both are about what the company **can do**, A's is false: the only fact is 9 hours, with the old database. A was given information that is wrong in the dangerous direction and must be told, with the fact and the date of the next rehearsal. B was given a promise the fact does not contradict.

Then, one sentence in the library: "Measured: 9 hours, two environments, October 2025, previous database. Target: 4 hours. Contract commitment: 24 hours." Three numbers with three names end the contradiction. What is a target and what is a commitment is in [aula:sla].
:::

## Qualifying case: the day before the contract that saved the year
Marola is fictional, and the numbers are invented. It has 35 people and sells a system for booking medical tests. A regional hospital wants to sign for three years. The contract is worth 40% of current revenue. The questionnaire has 160 questions and is due tomorrow, at 6 pm. The answers will be part of the contract. The situation at 2 pm today:

1. 118 answers have evidence within its limit.
2. 21 have expired evidence; for nine of them the system has changed since.
3. 12 are "no", with some compensation.
4. 6 nobody can answer. One of them: "does patient data appear in error logs?"
5. Question 88: "Was there an incident with personal data in the last 24 months?" In June, a file with 40 bookings was accessible by mistake for two days. The logs show no access. The case was handled and documented, with nobody notified.
6. Question 131: "Was the annual penetration test done by an independent company?" It was done by a partner's sister, who has a company in the field.
7. The sales director proposes ticking "yes" for the 21 expired ones, "because it was true once", and sorting it out later. A competitor answered 160 "yes".
8. The person who looks after security works alone and is on holiday until Monday. They left a telephone number.

::: exercicio 5. What do you deliver tomorrow at 6 pm?
In up to one page: what goes in each group, what to say for questions 88 and 131, what you do with the six unanswered ones, whether you call the person on holiday, and what message goes with it. Say what new fact would change your position.
:::

::: solucao Commented solution
**Before writing, one phone call.** To the hospital: "do you accept partial answers with a date? Is the deadline for the whole form?". It costs five minutes and may change everything else. Almost nobody makes it.

**The 118.** They go with the evidence listed, and not attached. Draw ten and check that the link holds. If three fall, the other 108 stop being reliable, and the message has to say so.

**The 21.** Separate them. For the nine where the system changed, the answer is "partly" or "being checked again", with a date. For the other 12, if someone who knows the system states in writing that nothing has changed, it goes as "yes, checked on such a date; renewal on such a date". The sales director's proposal puts 21 unsupported sentences into the contract, nine of them probably false.

**The 12.** They go as "no", with the compensation. Mark which will become "yes" and which never will.

**The six.** "We do not know; answer by the 15th." Except one. The error log question concerns health data and is checked today, with a search by someone on the technical team. If data turns up, the company has found a problem that matters more than the contract.

**Question 88.** The answer is **yes**, with four lines: what happened, how many records, what the logs show and do not show, what changed. "There was no access" is stronger than the fact; the fact is "we found no access in the logs". Before sending, someone with legal training looks at the June case. The decision not to notify may have been right or wrong, and answering the hospital without reviewing it would create a second version of the story. The duty to report incidents is in [aula:mapanormas].

**Question 131.** It depends on what "independent" means. State the tie: "done by an outside company; one of its owners is related to a partner of ours. We can hire another for the next one, in March". Whoever discovers a family tie alone starts to doubt the other 159.

**The person on holiday.** One message, with one question, and the explicit right not to answer. A company that depends on them for this has a design problem, and the holiday is not the place to solve it.

**The message.** "We have answered all 160. For 118, there is evidence in date. For 12, the answer is no, with what we do instead. The rest have a date. We draw your attention to numbers 88 and 131. If any of these is indispensable for signing, we would rather know now."

**Another defensible answer.** Ask for ten more days and deliver everything at once. It loses points if the hospital has a tender with a fixed date; it gains if the six unanswered questions are central.

**A weak answer.** Sending everything as "yes" and trusting the repair. Or refusing the contract out of purity, without asking what was indispensable.

**What would change the position.** Patient data in the error logs: it suspends the sending of that answer and opens an incident. The hospital saying that "partly" means elimination: the decision then belongs to senior management, in writing, and not to whoever fills in the form.

**Marking criteria (10 points).** Separates the nine from the 12 (2). Answers "yes" to 88 with the fact and the limit of the fact, and has the old decision reviewed (2). Declares the tie in 131 (1). Treats the log question as urgent (1.5). Asks the hospital before deciding (1). Tests a sample of the 118 (1). Treats the holiday with respect (0.5). Writes a message that helps the other side decide (1).
:::

## A research project that fits in six months
**Question.** Does asking for a date and a scope next to each answer change what companies declare?

**Method.** A buying organisation draws its next 80 suppliers at random between two forms with the same 30 questions. In the first, yes or no. In the second, this lesson's seven answers, with a date field. Afterwards, the team checks five verifiable items in all of them, with permission.

**Measures.** Share of "yes"; share of "yes" that the check contradicts; response time; withdrawals, by company size.

**Analysis.** Compare as drawn, including those who withdrew. The main measure is the second, defined before starting. With 40 companies and five items in each group, the items of one company are not independent; the analysis has to treat the company as the unit.

**Threats to validity.** Whoever knows they will be checked answers better in both groups, which shrinks the difference. Five items that can be checked do not represent the other 25. And the buyer may, without meaning to, treat those who admit gaps worse.

**Care.** Nobody loses a contract because of the study, this is said in writing, and the faults found go only to the company that has them.

# lembrar
## What is in dispute
**Does requiring the declaration help or hinder?** The United States gave both answers within a few years. One rule obliged those who sell software to the government to sign a standard declaration on secure development practices. In January 2026, the budget office rescinded it, saying that it imposed unproven and burdensome processes and put compliance ahead of security investment. Each agency came to define what it asks for, according to risk, and the old form became optional [@omb2605, p. 1].

In favour of rescinding, there is everything you have read about forms nobody checks. Against it, there is a plain argument: a signed declaration creates someone who answers for it. The MORSECORP case was only possible because there was a written score, with a date. With no document, the buyer loses even the chance to complain. The memo cites no study for either side, and in this search we did not find one comparing the two periods.

**Does continuous evidence replace the date?** The idea is attractive: the customer follows the control in real time, and nobody writes "valid for 90 days" any more. The Campina Grande work shows how far this goes today: it covers well what a tool can check and poorly what depends on decision and process [@silva2024, p. 105]. A green dashboard about what is convenient to measure can hide the rest more efficiently than a form.

**Put a number on confidence?** Professionals who write assurance cases are wary. Of the 19 interviewed by Diemert and colleagues, 13 had a negative opinion of quantitative methods, and only two had used them on a real system [@diemert2024, p. 16-17]. One put it that a number with no basis in reality is worse than no number. The best-interval calculation in this lesson deserves the same wariness: it is for comparing and asking.

## Open problems and how to tackle each
| Question | How to investigate | Main threat |
|---|---|---|
| What share of the "yes" answers on a security questionnaire is false? | Check a sample of items with permission, by an independent team, in companies drawn at random | Those who agree to be checked are the ones in better shape |
| Does admitting a gap cost contracts? | An experiment with real buyers judging identical fictional files, with and without "partly" | A fictional file has no deadline and no boss |
| How many items does a sample of evidence need? | Apply several sampling rules to known populations and compare what slips through | Clustered faults, which the plain theory ignores |
| Does an AI tool round up more than a person? | The same evidence, with planted faults, for people and machines, judged blind | Invented evidence is cleaner than the real thing |
| How long does each kind of evidence stay valid? | Follow automated controls for two years and record each break | You can only follow what is already automated |

Therrien and Hastings treat the third as a gap in the assessment method they studied [@therrien2026, p. 5]. Wilson and colleagues say that there is no public benchmark to measure the fourth in technology audits [@wilson2026, p. 1]. The other three were formulated by the lesson, from the limits of the works read.

## What would change this lesson
- A study that checked answers in hundreds of companies and found few false ones would weaken the suspicion that runs through the text.
- If buyers consistently rewarded "partly", the advice to admit a gap would stop being risky. If they always punished it, it would need to come with a plan to survive the punishment.
- The laws cited were read on 29 December 2026. Check the wording before using them.

## Questions for Monday
1. Which answers of ours, already with customers, have stopped being true?
2. Which control has evidence, and which evidence has a date?
3. What has changed in the system since then, and who records it?
4. If the customer asks to see it today, who shows it, on which screen?
5. Which "yes" of ours is true for one part only?
6. Who can say "this answer does not go out", and have they ever said it?
7. Which promise made on a form is in nobody's diary?

**When to do less.** A small customer, a service with no data about people, ten questions a year: answer by hand, with a date, and keep a copy. The library pays for itself when the same question comes back for the third time. What is never optional is the scope. "Yes, for this" fits on any form.
