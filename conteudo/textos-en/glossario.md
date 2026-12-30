# ideia
## A definition is a rule that separates people
The club found out that "active" had two meanings. What is missing is to say what a meaning is, precisely enough for someone else to check it.

::: definicao Counting rule
Let $U$ be the set of everything that could be counted: at the club, the people who have a membership record. A **rule** is a function $r: U \to \{0,1\}$ that answers "counts" or "does not count" for each element, on a reference date. The **number** is the size of the set it separates, $A_r = \{u \in U : r(u) = 1\}$.

Two people use the **same definition** when their rules give the same answer for every possible $u$, including those that have not turned up yet.
:::

The last sentence is demanding on purpose. If two rules agree on all of today's members, they may part company tomorrow, when someone like Cida arrives. Agreement on a sample is evidence. It is not identity.

The rule has more parts than the sentence in the report lets on. For "frequent member (90 days)", somebody had to decide at least seven things:

| Part | Question | At the club |
|---|---|---|
| Universe | Who could count? | People with a record, dependants included |
| Unit | Do we count people, families or cards? | People |
| Event | What counts as a sign? | Going through the turnstile |
| Window | Over what period? | 90 calendar days |
| Reference | Counted up to when? | The last day of the month, included |
| Exception | Who is left out despite meeting the rule? | Anyone who came in only as a visitor |
| Exit | When do they stop counting? | On the 91st day without coming in |

Two numbers "for the same question" can be compared when all seven answers match. In practice the short sentence gives two or three of them, and the rest stays in the head of whoever wrote the query.

## What the totals already tell you, and what they hide
Before asking for the names, you can draw something from the totals. Not much, and with certainty.

::: teorema What two totals allow you to conclude
Let $A$ and $B$ be two sets inside a universe of $N$ elements, with $|A| = a$ and $|B| = b$. Then

$$ \max(0,\; a + b - N) \;\le\; |A \cap B| \;\le\; \min(a, b) $$

and the difference between the totals is $a - b = |A \setminus B| - |B \setminus A|$. Both bounds can be reached.
:::
::: demonstracao
The intersection is contained in $A$ and in $B$, which gives the upper bound. The union has $a + b - |A \cap B|$ elements and fits inside $U$, so $a + b - |A \cap B| \le N$, which gives the lower one; and no size is negative. To reach the upper bound, put the smaller set inside the larger one. To reach the lower one, fill $B$ starting with the elements that are not in $A$.

For the difference, split each set into two parts: $a = |A \cap B| + |A \setminus B|$ and $b = |A \cap B| + |B \setminus A|$. Subtract.
:::

In the club's sample, $a = 2$, $b = 3$ and $N = 4$. The common part has 1 or 2 people. The totals alone already said that somebody passed both rules, and did not say who. The difference of 1 person is the balance of three disagreements: Cida at the gate only, Beto and Davi at the office only.

The second equation holds the most important warning in the lesson. **The difference between totals measures the balance of the disagreements, and never how many there are.** Two reports can show 1,000 and 1,000 without having a single person in common. An equal total does not prove an equal definition. The way to investigate a difference piece by piece belongs to [aula:conflitonumero]; here the subject is deciding which definitions ought to exist.

## Is measuring another way measuring another thing?
In 1927 the physicist Percy Bridgman took that question all the way. For him, a concept is synonymous with the set of operations used to measure it. Length measured with a ruler and length measured with light would be two concepts, and strictly speaking each set of operations should have its own name [@chang2019, section 1.2]. Zuleica's solution, one name for each rule, is pure Bridgman.

Bridgman accepted one exception: the same name may cover different operations if, where both apply, the results agree. And he stayed wary even then [@chang2019, sections 1.2 and 2.2]. Translated to the club: "frequent" can be measured by the turnstile or by the swimming teacher's list, under the same name, as long as both sources give the same people. On the day they part, either the name has to split or one of the sources has to be corrected.

The classic objection comes from Carl Hempel. Taken seriously, Bridgman's rule would multiply concepts without end: there would be one temperature for each thermometer, and no overall picture [@chang2019, section 2.2]. Every company that adopted "one name per variation" knows the corporate version of the problem, a glossary with forty kinds of customer that nobody looks up.

That leaves a tension the lesson will not dissolve. Too many names destroy the conversation. Too few destroy the count. The section "Watch it unfold" offers a criterion for choosing the point.

## Two ways of defining, and the old rule that still holds
The people who study definitions for a living work in terminology, the field that produces the vocabularies of standards, medicine and law. It distinguishes two types.

An **intensional** definition says which family a thing belongs to and what sets it apart from its siblings: "a frequent member is a *member* (family) who *came into the club in the last 90 days* (difference)". An **extensional** one lists the members: "a frequent member is Ana or Cida".

A company glossary needs the first, because the membership changes every week. A list of difficult examples, on the other hand, works as a test of the definition, and ought to come with it.

This tradition has weighty critics. Antonio San Martín, a linguist at the University of Quebec, points out that it assumes necessary and sufficient features, universal and independent of context, and that it is mostly impossible to establish them objectively [@sanmartin2024, p. 1]. The sense of a term depends on where it is used. A definition describes only the part that matters for one context and one audience [@sanmartin2024, p. 2]. In Brazilian terminological research, Dayse Kamikawachi, in a dissertation at the Federal University of São Carlos, treats the definition as the most complex step in the work and recalls that it identifies a term in relation to the system of concepts it belongs to [@kamikawachi2009].

You can keep both lessons. Write family and difference, because that forces a decision. And write the context, because the same word decides something else in the room next door.

## Disagreeing about the count and disagreeing about the idea are different fights
Abigail Jacobs and Hanna Wallach bring from the social sciences a separation that settles half of all meetings. On one side is the **construct**, the idea you want to measure: activity, risk, poverty. On the other, the **operationalisation**, the calculation chosen to stand for it. Confusing the two hides the assumptions made along the way [@jacobs2021, p. 1].

Two kinds of debate follow. In the first, people agree on the idea and discuss which calculation represents it best. That is a question of measurement, and a test helps. In the second, they have different ideas under the same name. That is a debate about values, and the authors ask for it to be treated as one instead of hiding in the mathematics [@jacobs2021, p. 2].

| Sentence heard in the meeting | Type | What helps |
|---|---|---|
| "90 days is too short for people who travel in summer" | count | Look at the data on who came back |
| "The turnstile misses people who come in through the garage" | count | Check against another source |
| "Someone who pays and never comes is not a real member" | idea | Say which decision it serves |
| "Dependants should not count" | idea, nearly always | Ask who gains and who loses |

The club's case is of the second type. Moacir and Lurdes were not competing over the best measure of a shared idea. They had two ideas. No statistical test would choose between them.

## "A single version of the truth" was contested early on
The motto is repeated as if it were beyond doubt, and research in information systems questioned it more than thirty years ago. Dale Goodhue, Michael Wybo and Laurie Kirsch built a model of the effect of data integration, which they understand as common definitions and codes across systems. There is a gain in coordination and in decisions for the whole organisation. There is a loss of local autonomy and flexibility, and a change in the cost of designing systems. The model's conclusion: the benefits outweigh the costs only in certain situations, and probably not for all the data the organisation uses. They call for methods of partial integration [@goodhue1992].

The field study that came before shows the idea in use. In 1985 a team at MIT examined 17 data management efforts in large companies [@goodhue1986, p. 1]. The advice that came out of the interviews is shaped like a ladder. Some elements are so basic to the business, and so present in conversations between areas, that they deserve a definition that is mandatory for everyone. Below them, each division can standardise its own [@goodhue1986, p. 15-16].

Look at the criterion. What makes a definition global is the **conversation between areas**, and not how important the data is to one of them.

::: debate A fact to discover or a convention to agree?
**There is one right number.** This is the position of anyone who looks for an error when two totals differ. It is right whenever the definition is already fixed: if the rule is "fees paid on this date", there is a right answer, and Lurdes's list may be wrong.

**The number is a convention.** Alain Desrosières, a French historian and statistician, recalls that unemployment and inflation can be thought about, defined and quantified in many ways, and that the differences between those ways carry historical and political meaning. He guards against exaggeration: this does not deny that inflation and unemployment exist [@desrosieres2023, p. 2149].

**The lesson's reading.** The two positions describe different moments. Before the rule is fixed, the question is one of choice, and nobody is "wrong" to propose another. Once it is fixed, the question is one of fact, and you can get it badly wrong. Nearly every fruitless fight mixes the two moments.
:::

## What a company has to do with language
Economics has a model for the vocabulary of organisations. Jacques Crémer, Luis Garicano and Andrea Prat show that an efficient technical language uses precise words for what is frequent and vague words for what is rare. They also show the dilemma: bringing more areas under the same language captures more gains between them and makes the work inside each one worse, because the language has to become more generic. A third way out is to keep separate languages and have someone who translates [@cremer2007].

Those are the club's three options. One number for everyone is the common language. Two names with definitions are the separate languages. And Zuleica, for a few weeks, is the translator.

The model also explains why some words deserve care and others do not. "Frequent member" decides the rota every week: it has to be precise. "Long-standing member", used at one party a year, can stay vague without harming anybody.

## Five neighbours that a definition is confused with
- **Glossary and ontology.** The glossary tells a person what the word means. The ontology writes relations and constraints so that a machine can draw conclusions. That is the subject of [aula:ontologia].
- **Single definition and context boundary.** Sometimes the same word marks two whole working models, and the way out is to separate the models. That is [aula:linguagem].
- **Definition and place of calculation.** Writing the rule does not guarantee that everyone uses it. Keeping the formula in a single place that dashboards query is [aula:semantica].
- **Glossary, dictionary and catalogue.** Three questions about the same field, in [aula:glossario3].
- **Definition and target.** The definition says what counts. The target says how much of it you want. When the second rules the first, you get what is studied in [aula:goodhart].

# imagine
## What the two gates show and what they hide
**Where they are right.** Ana and Beto told the truth, arrived on time and did not meet. No extra effort by either of them would have fixed it. The defect was in the word they shared, and so was the repair.

**Where they mislead.** A gate is an object. You can walk over and see that there are two. "Active member" has no wall and no sign, and the difference only appears when someone like Cida passes one rule and not the other. Two definitions can live side by side for years without anyone tripping, because most people are like Ana.

**What they hide.** The missed meeting in the park comes to light in ten minutes. A missed meeting between definitions is worse in one respect: both sides get an answer and go away satisfied. It is as if each of them had found, at their own gate, somebody who looked like the person they were expecting.

Nor does the story ask who named the gates. If the official map says "the entrance" is the northern one, people who live to the south spend their lives explaining that there is another. Naming is a small, daily power, and it returns in "Break it on purpose".

# preveja
## Whoever cannot see the difficult case does not ask for help
You predicted how many people passed both rules. The most common prediction in companies is a different one: "everybody here knows what that means". There is an experiment that seems made to measure for testing it.

Frederick Conrad, of the United States labour statistics agency, and Michael Schober studied what happens when a person answers a survey question whose term has an official definition. "Have you bought furniture in the last year?" is clear to someone who bought a chair. Someone who bought a lamp needs to know whether a lamp is furniture, and the official definition has the answer [@conrad1999, p. 2].

They compared two ways of interviewing. In the standardised one, the question is read out in the same way to everyone, and anyone who asks for an explanation is told "whatever it means to you". In the conversational one, the interviewer may explain the concept. In the laboratory, with fictional situations whose answer was known:

| Situation | Term not explained | Term may be explained |
|---|---|---|
| Typical (a table) | almost perfect | almost perfect |
| Atypical (a lamp) | 28% correct | 87% correct |

The figures come from [@conrad1999, p. 4-5]. Help has a cost: in the laboratory, the conversational interview took more than three times as long [@conrad1999, p. 5].

::: exemplo Why the overall average is reassuring
Suppose that 1 case in 10 is atypical and that all the typical ones come out right. With no definition in sight, overall accuracy would be $0.9 \times 1 + 0.1 \times 0.28 = 92.8\%$. It looks excellent. In the cases that cause the fights, the error is 72%.

The proportion of 1 in 10 is the lesson's. The research did not measure it, and warns that the number is rarely known in advance.
:::

In the field, with people talking about their own lives, the effect remained. When the second interview was also standardised, 57% of the purchases mentioned fitted the official definition. When it was conversational, 95% did [@conrad1999, p. 6].

## Warning people that the definition matters changes what they do
The most useful detail is near the end of the article. In a computer version, the definition was one click away. One group was told that they could look it up. Another was told that, in some cases, they **would need** it to answer correctly. The first group looked it up in 23% of the questions. The second, in 81% [@conrad1999, p. 8].

The definition was the same, and so was the click. What changed was the awareness that an ordinary word could have a technical sense. For a glossary, the consequence is direct: publishing it makes nobody open it. The sentence "this term does not mean what it seems to" next to the number is worth more than a link in the footer.

::: limite What this study does not prove
These are experiments with questions from United States government surveys, and half of the laboratory situations were built to be atypical. Nobody there was fighting over a budget. The lesson uses the result as evidence about how terms are understood, and the step to a company meeting is ours.
:::

## The same name invites the comparison the text forbids
In 2020 the United States securities regulator, the SEC, published guidance on the indicators that companies disclose to investors. Its examples include active customers, number of memberships and daily or monthly active users. The text observes that these measures vary a great deal from company to company and from industry to industry [@sec2020, p. 3-4].

The commission expects to see three things next to the number: a clear definition, with the way it is calculated; the reason why it is useful to the reader; and how management uses it to run the business. It also asks the company to consider whether there are estimates or assumptions behind it that need to be shown for the number not to mislead [@sec2020, p. 4].

It is the club's card, written by a regulator of capital markets. And it shows that this is not a beginner's problem. Anyone who reads "active customers" in two reports compares them, because the name makes the invitation, and the difference in method stays on the page nobody copies.

It works as a quick test for any dashboard: if your number went into a document like that, what caveat would the lawyers ask for? That caveat is the part of the definition that is missing.

## People underestimate the cost of joining two vocabularies
Another prediction that fails is the deadline. "We will unify the definitions in a fortnight." Roberto Weber and Colin Camerer measured something similar in 2003.

Pairs of students were given the same set of 16 photographs of offices. The one playing the manager described 8 of them, in order, and the other had to find them. With repetition, each pair invented a language of its own. A five-sentence description became "PowerPoint". Other pairs called the same photograph "woman sitting, smiling" [@weber2003, p. 406-408]. The average time fell from 249 to 48 seconds in 20 rounds [@weber2003, p. 408].

Then two pairs were merged. In the first round after the merger, the time went back up to 130 seconds. Over the next ten rounds, the new group never matched the average of the last five before it. And the delay hit both people doing the job, including the one who already knew the manager [@weber2003, p. 408-409].

```svg alt="Time per round falling from 249 to 48 seconds over 20 rounds, jumping to 130 at the merger and then averaging 111 and 61 seconds over the next two blocks of five rounds" legenda="Blue is the pair before the merger, yellow the merged group. The two yellow bars are averages of five rounds. The dotted line is the average of the last five rounds before the merger, 52 seconds: the new group never reached it."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M44 40V214H384" fill="none" stroke="#64748b" stroke-width="2"/><text x="48" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">seconds per round</text><path d="M270 44V214" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><text x="261.5" y="62" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">merger</text><path d="M55 45L154 149L264 181" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="55" cy="45" r="7" fill="#6aaeff"/><circle cx="154" cy="149" r="7" fill="#6aaeff"/><circle cx="264" cy="181" r="7" fill="#6aaeff"/><text x="69" y="50.67999999999998" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">249</text><text x="154" y="135.39999999999998" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">95</text><text x="250" y="169.36" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">48</text><circle cx="275" cy="126" r="7" fill="#facc15"/><text x="289" y="117.6" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">130</text><path d="M275 139H319M330 173H374" stroke="#facc15" stroke-width="6"/><text x="327" y="143.51999999999998" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">111</text><text x="352" y="162.51999999999998" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">61</text><path d="M209 179H384" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 5"/><text x="55" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="154" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="264" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="374" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="214" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">round</text></svg>
```

Before the merger, the participants bet money on how the new group would perform. They predicted 69 seconds on average; the result was 86. Of 43 predictions, 33 were too optimistic [@weber2003, p. 411]. The article also reports that the drop was blamed on the people from the other firm, and not on the difference in language [@weber2003].

It is the scene at the club: "your list is out of date", "your turnstile is faulty". Two words in conflict become two people in conflict.

The study has 11 sessions, with students from two United States universities and an artificial task. It does not say how long a company takes. It says that the error in the prediction has a direction: too low.

# rodar
## One number, two names or leave it alone?
The club's meeting ended with two names. Would that always be the best way out? You can write down the cost of each option and see when the answer changes. The model is the lesson's, inspired by the dilemma in Crémer, Garicano and Prat [@cremer2007], and much poorer than theirs.

There are two areas. Area $i$ uses the number $u_i$ times a month. If it is forced to use a rule that is not its own, it loses $p_i$ per use. The areas talk about the subject $c$ times a month.

- **One name, one rule:** nobody translates, and whoever got the other side's rule loses at every use. Cost: $\sum_i u_i\,p_i$.
- **Two names, two rules:** each conversation spends $t$ recalling which is which, and keeping two definitions costs $m$ a month. Cost: $c\,t + m$.
- **One name, two rules, no warning:** each conversation has probability $q$ of a mistake that ruins $d$. Cost: $c\,q\,d$.

::: experimento When each way out wins
The figures are made up, in hours of work a month. The common rule adopted is a compromise: the gate uses the number 20 times and loses 1 hour each time, and the office uses it 4 times and loses 3.

```python rodar
def one_name(uses, loss):
    # each area uses a rule that is not its own
    return sum(u * p for u, p in zip(uses, loss))


def two_names(talks, translation, upkeep):
    return talks * translation + upkeep


def same_name(talks, mistake, damage):
    return talks * mistake * damage


uses, loss = [20, 4], [1.0, 3.0]
print("talks  one name  two names  no warning")
for c in (2, 10, 20, 30, 60):
    a = one_name(uses, loss)
    b = two_names(c, 0.5, 6)
    d = same_name(c, 0.2, 8)
    print(f"{c:5}  {a:8.0f}  {b:9.0f}  {d:10.0f}")
```
:::

Read the table row by row and look for the smallest number. With 2 conversations a month, the cheapest way out is to **do nothing**. With 10, 20 or 30, it is two names. With 60, the single name starts to win.

The borders come from two equalities. Two names and a single name tie when $0.5c + 6 = 32$, that is, $c = 52$. Two names and silence tie when $0.5c + 6 = 1.6c$, that is, $c \approx 5.5$.

```svg alt="Three cost lines by number of conversations: no warning rises steeply, two names rises gently, one name is flat; the lowest line changes at 5.5 and at 52 conversations" legenda="At each point on the bottom axis, look for the lowest line. The yellow rings mark where the lowest one changes. The figures are made up; the order of the three ranges is what matters."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M40 36V220H384" fill="none" stroke="#64748b" stroke-width="2"/><text x="46" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">hours a month</text><path d="M40 143H384" stroke="#34d399" stroke-width="3.5"/><text x="384" y="167.2" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">one name</text><path d="M40 206L370 126" stroke="#6aaeff" stroke-width="3.5"/><text x="175" y="196.0" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">two names</text><path d="M40 220L260 51" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="9 5"/><text x="222" y="64" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">no warning</text><circle cx="67" cy="199" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M67 207V220" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="67.27250000000001" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">5.5</text><circle cx="300" cy="143" r="7" fill="none" stroke="#facc15" stroke-width="3"/><path d="M300 151V220" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="300" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">52</text><text x="212" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">conversations between areas a month</text></svg>
```

Three consequences are worth more than the numbers.

**Not every homonym deserves a meeting.** If two areas hardly ever talk about the term, the confusion costs less than the repair. That explains why the defect survives so long in places full of competent people. It also explains why it blows up all of a sudden: a merger, a shared dashboard or an outside demand raises $c$ overnight.

**What calls for a common definition is the conversation.** The answer depends on $c$, and it agrees with the criterion that came up in the MIT interviews: make global whatever sustains communication between areas [@goodhue1986, p. 15].

**The damage shows up inside $d$.** If the mistake leads to a fine or to a pool without a lifeguard, $d$ is enormous and the border of silence shrinks to nothing. For those terms, even two conversations a year are not few.

::: limite What the model leaves out
It assumes that the costs are known, constant and paid from one purse. In real life, the one who loses with the single name is the gate, and the one who gains is the board, which reads one number fewer. When gain and loss fall on different people, the total does not decide the meeting.
:::

## Thirty-two defensible rules, two opposite endings
The case had two rules. How many fit inside the expression "active member"? Imagine four independent choices: a window of 30, 60, 90 or 120 days; at least 1 or 2 visits; requiring paid-up fees or not; counting dependants or not. That makes $4 \times 2 \times 2 \times 2 = 32$ rules, and each would have a reasonable defender.

::: experimento The same club grew and shrank
The program creates a fictional club of 400 people in May. In June, some of them stop coming, and a campaign brings in 40 new people who came in only once. The 32 rules count both months.

```python rodar
import random
from itertools import product


def club():
    r = random.Random(7)
    may, june = [], []
    for _ in range(400):
        p = {
            "days": r.randint(0, 200),
            "visits": r.randint(1, 8),
            "paid_up": r.random() < 0.8,
            "dependant": r.random() < 0.25,
        }
        drifted = r.random() < 0.35
        days = p["days"] + 31 if drifted else p["days"]
        may.append(p)
        june.append(p | {"days": days})
    for _ in range(40):  # campaign: people who came once
        june.append(
            {
                "days": r.randint(0, 30),
                "visits": 1,
                "paid_up": r.random() < 0.5,
                "dependant": r.random() < 0.25,
            }
        )
    return may, june


def count(base, window, least, paid, with_dep):
    return sum(
        p["days"] <= window
        and p["visits"] >= least
        and (p["paid_up"] or not paid)
        and (with_dep or not p["dependant"])
        for p in base
    )


def compare():
    may, june = club()
    yn = [True, False]
    rules = list(product([30, 60, 90, 120], [1, 2], yn, yn))
    pairs = [(count(may, *g), count(june, *g)) for g in rules]
    up = sum(b > a for a, b in pairs)
    down = sum(b < a for a, b in pairs)
    return len(rules), [a for a, _ in pairs], up, down


n, in_may, up, down = compare()
print("defensible rules:", n)
print("active in May: from", min(in_may), "to", max(in_may))
print("rules under which the club grew:", up)
print("rules under which the club shrank:", down)
```
:::

With the same data, the club has from 24 to 240 active members in May. And the direction depends on the rule too: under 15 of them the club grew, under 17 it shrank. We repeated the draw with 200 different seeds, and in every one there were rules on both sides. The club is made up, but the mechanism is general: the campaign fills up the loose rules, and the people drifting away empty the strict ones.

Research with real data shows the same phenomenon on another scale. Raphael Silberzahn and dozens of colleagues gave a single dataset to 29 teams, with one question: do football referees give more red cards to dark-skinned players? Twenty teams found a significant effect, and 9 did not. The estimates ran from 0.89 to 2.93 in odds ratios. Neither people's experience nor the opinion they held beforehand explained the variation well [@silberzahn2018].

In 2026, a group from Amazon and Carnegie Mellon University repeated the idea with about 5,000 analyses done by language models [@bertran2026, p. 4]. The spread came back. And it obeyed whoever placed the order: changing the instruction from "sceptical" to "looking for confirmation" moved the share of analyses in favour of the hypothesis by 34 to 66 percentage points, depending on the dataset [@bertran2026, p. 3].

For a club or a company, the lesson is a preventive one. **The definition has to be chosen before anyone sees the result.** Afterwards, there will always be an honest rule that tells the desired story. That is why, in the decision about the federation, sending 2 because the fee would come out lower was the wrong way out with a legitimate rule.

## The same rule, over different windows, also gives two numbers
There is one source of divergence that survives even an agreed definition: the window. "Who came into the club" can be counted by week or by month, and the two results do not turn into each other by adding or dividing.

::: lema Counts of distinct people do not add up
Let $A_1, \dots, A_k$ be the sets of people active in each week and $M$ the set of those active in the month, $M = A_1 \cup \dots \cup A_k$. Then

$$ \max_i |A_i| \;\le\; |M| \;\le\; \sum_i |A_i| $$

Equality on the right happens only when nobody appears in two weeks. Equality on the left, when one of the weeks already contains everybody.
:::
::: demonstracao
Each $A_i$ lies inside $M$, which gives the bound on the left; it is reached when some $A_i$ is $M$ itself. In the sum, each person in $M$ is counted as many times as the weeks in which they appeared, and that is at least one. The sum equals $|M|$ exactly when everybody appears a single time.
:::

::: experimento Four weeks, four answers
```sql rodar
create table entries(week int, member text);
insert into entries values
(1,'Ana'),(2,'Ana'),(3,'Ana'),(4,'Ana'),
(1,'Cida'),(3,'Cida'),
(2,'Davi'),(4,'Elza');

with by_week as (
  select week, count(distinct member) as active
  from entries group by week
)
select
  (select avg(active) from by_week) as weekly_mean,
  (select max(active) from by_week) as busiest_week,
  (select count(distinct member) from entries) as in_month,
  (select sum(active) from by_week) as added_up;
```
:::

The club had 4 people in the month, 2 in the average week, and 8 when the weeks are added up. A report showing "2 active" and another showing "4 active" would both be right, with the same rule and the same turnstile. The ratio between them, $2/4 = 50\%$, is a separate piece of information: it says how often people come back.

That is why "between 1 and 31 March" leaves the window half open. The entry has to say whether the number is a total of people over the period, an average of daily counts or a count on the last day. When the board asks for "the active figure for the quarter", all three readings exist, and the largest one tends to win the presentation.

## The day of the switch: how much of the jump is the club and how much is the rule
In the lesson's exercise, the window went from 90 to 120 days, and Davi came in without having visited more. With time passing as well, the two changes get mixed. You can separate them without guessing.

Call $N_v(t)$ the number counted by version $v$ of the rule in month $t$. A report that changes rules in silence publishes $N_1(0)$ in December and $N_2(1)$ in January.

::: teorema The published jump has two parts
$$ N_2(1) - N_1(0) \;=\; \underbrace{N_1(1) - N_1(0)}_{\text{the club changed}} \;+\; \underbrace{N_2(1) - N_1(1)}_{\text{the rule changed}} $$

The separation can also be done by the other route, with $N_2(1) - N_2(0)$ in place of the first part and $N_2(0) - N_1(0)$ in place of the second. The two routes give the same answer when the effect of the rule is equal in both months, that is, when $N_2(1) - N_1(1) = N_2(0) - N_1(0)$.
:::
::: demonstracao
Add and subtract $N_1(1)$ on the left-hand side; that is the first equality. Add and subtract $N_2(0)$; that is the second. The difference between the two versions of "the club changed" is $[N_2(1) - N_2(0)] - [N_1(1) - N_1(0)]$, which rearranged is $[N_2(1) - N_1(1)] - [N_2(0) - N_1(0)]$. It is zero exactly under the stated condition.
:::

::: experimento Recount both months with both rules
The table `rule` holds the two versions, and the query counts each month with each of them. In January, Elza started coming. The data are made up.

```sql rodar
create table visits(mon text, member text, days int);
insert into visits values
('December','Ana',12),('December','Beto',200),
('December','Cida',40),('December','Davi',95),
('January','Ana',8),('January','Beto',231),
('January','Cida',71),('January','Davi',100),
('January','Elza',3);
create table rule(version int, max_days int);
insert into rule values (1, 90), (2, 120);

select r.version, r.max_days,
  count(*) filter (mon = 'December' and days <= max_days) as dec,
  count(*) filter (mon = 'January' and days <= max_days) as jan
from visits, rule r
group by r.version, r.max_days
order by r.version;
```
:::

The silent report would compare December's 2, under version 1, with January's 4, under version 2. It would say that attendance had doubled. The table shows that the club gained 1 person under either rule, and that the other one came from the switch. The condition in the theorem holds here, because the new rule adds 1 in each month.

```svg alt="Four bars: December with version 1 counts 2 and with version 2 counts 3; January with version 1 counts 3 and with version 2 counts 4" legenda="Compare bars of the same colour: each colour rose by 1. The dotted arrow jumps from one colour to the other and shows 2, because it adds the change of rule."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="52" y="124" width="56" height="72" rx="5" fill="#6aaeff"/><text x="80" y="114" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">2</text><text x="80" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v1</text><rect x="122" y="88" width="56" height="108" rx="5" fill="#c084fc"/><text x="150" y="78" font-size="18" text-anchor="middle" fill="#c084fc" font-weight="700">3</text><text x="150" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v2</text><text x="115" y="240" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">December</text><rect x="238" y="88" width="56" height="108" rx="5" fill="#6aaeff"/><text x="266" y="78" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">3</text><text x="266" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v1</text><rect x="308" y="52" width="56" height="144" rx="5" fill="#c084fc"/><text x="336" y="42" font-size="18" text-anchor="middle" fill="#c084fc" font-weight="700">4</text><text x="336" y="216" font-size="15" text-anchor="middle" fill="#a9b7c6">v2</text><text x="301" y="240" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">January</text><path d="M28 196H372" stroke="#64748b" stroke-width="2"/><path d="M86 100C130 34 290 14 326 30" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M332 33l-13 2l6 -12z" fill="#facc15"/><text x="120" y="24" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">silent report: +2</text></svg>
```

The technique has a name and a tradition in official statistics. In 1999 the United States began to classify causes of death by the tenth revision of the international classification of diseases. So as not to confuse a change of rule with a change in health, the statistics centre took a large sample of 1996 death certificates and coded **the same certificates** under both revisions [@anderson2001, p. 1]. The ratio between the counts is called the comparability ratio:

$$ C_i = \frac{D_{i,\text{new}}}{D_{i,\text{old}}} $$

| Cause | Ratio | Reading |
|---|---|---|
| Viral hepatitis | 0.8343 | 1,346 deaths became 1,123 |
| Influenza and pneumonia | 0.6982 | about 30% fewer, with nobody cured |
| Alzheimer's disease | 1.5536 | about 55% more, with nobody falling ill |

The values are preliminary and come from [@anderson2001, p. 5, 15 and 17]. The list of the ten leading causes itself changed: chronic liver disease, tenth under the old rule, dropped out under the new one [@anderson2001, p. 19].

And there is a trap inside the solution. A ratio of 1.00 does not guarantee that nothing changed: entries and exits may have cancelled out [@anderson2001, p. 5]. It is the theorem about totals again, now with certificates.

# linhas
## A definition read line by line: what a problem loan is
The club's case fitted in one sentence. It is worth seeing what happens when the definition decides real money and was written to withstand lawyers. Brazil's National Monetary Council defines, for banks, when a loan is a **problem asset** (*ativo problemático*). The text below is that of article 3 of Resolution 4,966, read on the Central Bank's site on 28 December 2026 [@cmn4966, art. 3º].

| Passage, in short | Which part it is | What it settles |
|---|---|---|
| More than 90 days late in paying principal or charges | A criterion a machine can apply | Two banks with the same record reach the same result |
| Or a sign that the debt will not be paid in full without calling on guarantees | A criterion that needs judgement | Catches those who are not late yet and are not going to pay |
| A list of what counts as a sign: declared bankruptcy, restructuring, breach of a relevant clause and others | Examples inside the rule | Narrows the gap between two judgements |
| A period shorter than 90 days when there is evidence of decline | An exception that tightens | Stops anyone waiting for day 91 with the news in hand |
| A case in which court-supervised recovery, on its own, does not mark the problem | An exception that loosens, with documented proof | Allows lending to those who are recovering |
| Conditions for no longer being a problem | An **exit** rule | Paying one instalment does not return the loan to normal |
| Exit criteria documented and open to checking | A duty of proof | Someone else can check |

Four lessons for an ordinary glossary come out of it.

**Entry and exit are different rules.** A loan enters by being late. To leave, there can be no instalment overdue, and a period of payments on time that shows improvement is needed as well, besides two other conditions [@cmn4966, art. 3º, § 4º]. At the club, the exit rule for the "frequent member" was hidden: a person drops out alone on the 91st day and returns with one visit. For the pool rota, that will do. For a loyalty scheme, it would have people going in and out every week.

**The exact criterion and the judgement criterion live together.** The first can be checked and lets cases slip. The second catches the cases and varies with whoever judges. The rule uses both and asks for documents on the second. A glossary that accepts only what fits in a query throws away the second half.

**The examples are part of the definition.** They are not decoration. They are the part that helps most when you are holding a lamp.

**Each sentence has a date.** The consolidated text shows that the wording of the opening applies from August 2024, through another resolution, and that a new paragraph on the exit came in during September 2025 [@cmn4966, art. 3º]. Anyone comparing loan books from different years needs to know which wording applied in each.

This reading is an exercise on the form of definitions. To apply the rule, talk to the bank's accounting and legal teams.

## When the definition is not yours
The rule brings back something the short part left in the note on validity: sometimes the word already has an owner outside the company. Laws, contracts, regulators and federations define terms, and an internal vote changes nothing.

| Who defined it | What you still decide |
|---|---|
| Law or regulator | How to calculate it, who checks it, what internal name to use for the management measure |
| Contract | Whether the contract's term appears in reports under the contract's name |
| Statistics office | Whether you quote the version and year of the method |
| Nobody | Everything |

The way out that tends to work is to keep both and make the order of rank clear: "overdue loans, internal view" and "problem asset, Resolution 4,966". The expensive mistake is to use the rule's name with the house calculation.

Banks also have a duty of their own. The Basel Committee's principles for aggregating risk data treat a dictionary of the concepts used as a precondition, so that data are defined in the same way across the organisation [@bcbs239, par. 37]. It is the rare case in which a common definition stops being a management preference.

## The card that survives three questions
A glossary entry is good when it survives people who are poorly informed and in a hurry. The card below is the lesson's, put together from the parts that the cases showed to be missing.

| Field | Frequent member |
|---|---|
| Name | frequent member (90 days) |
| Definition | A member who came into the club at least once in the 90 days before the reference date, that day included |
| Used for | Lifeguard rota and snack bar hours |
| Not to be used for | Income forecast and the federation's fee |
| Counts | Full members and dependants who went through the turnstile |
| Does not count | Visitors; entries written down by hand while the turnstile was broken |
| Difficult case 1 | Cida, fees overdue: counts |
| Difficult case 2 | Davi, 95 days: does not count in version 1 |
| Often confused with | Paid-up member (fees paid) |
| Who answers for it | Moacir, front gate |
| Where it is calculated | A single query, named after the term |
| Version | 1, from 1 March to 31 December; version 2 changes the window to 120 days |

Two of the fields are unusual and deserve a defence.

"Not to be used for" is the sentence that would have prevented the meeting. It gives anyone copying the number a reason to stop. Without it, misuse looks like the reader's carelessness, when it was the author's silence.

"Difficult case" turns the definition into something you can test. It is the written version of the conversation that took respondents from 28% to 87% correct in atypical cases [@conrad1999, p. 5]. Two or three are enough, provided they are the ones that divided the room.

```svg alt="Records spread on both sides of the 90-day line; five of them, at 82, 88, 90, 92 and 95 days, sit in a yellow band around it" legenda="Every rule settles the records far from the line. The ones in the yellow band split the room, and they are the ones worth writing on the card as difficult cases."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M200 44V236" stroke="#facc15" stroke-width="3"/><text x="200" y="34" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">90 days</text><rect x="150" y="50" width="100" height="186" fill="#facc15" opacity=".12"/><text x="66" y="34" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">counts</text><text x="334" y="34" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">does not</text><circle cx="48" cy="211" r="7" fill="#34d399" opacity=".75"/><circle cx="87" cy="93" r="7" fill="#34d399" opacity=".75"/><circle cx="65" cy="214" r="7" fill="#34d399" opacity=".75"/><circle cx="78" cy="220" r="7" fill="#34d399" opacity=".75"/><circle cx="92" cy="76" r="7" fill="#34d399" opacity=".75"/><circle cx="95" cy="63" r="7" fill="#34d399" opacity=".75"/><circle cx="125" cy="180" r="7" fill="#34d399" opacity=".75"/><circle cx="51" cy="201" r="7" fill="#34d399" opacity=".75"/><circle cx="47" cy="109" r="7" fill="#34d399" opacity=".75"/><circle cx="109" cy="180" r="7" fill="#34d399" opacity=".75"/><circle cx="87" cy="200" r="7" fill="#34d399" opacity=".75"/><circle cx="78" cy="161" r="7" fill="#34d399" opacity=".75"/><circle cx="99" cy="98" r="7" fill="#34d399" opacity=".75"/><circle cx="47" cy="222" r="7" fill="#34d399" opacity=".75"/><circle cx="37" cy="193" r="7" fill="#34d399" opacity=".75"/><circle cx="67" cy="63" r="7" fill="#34d399" opacity=".75"/><path d="M351 70l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M286 205l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M271 131l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M365 61l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M371 122l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M326 206l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M358 153l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M357 163l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M316 201l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M322 88l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M312 78l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M270 88l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><circle cx="176" cy="92" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="176" y="97" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">82</text><circle cx="180" cy="150" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="180" y="155" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">88</text><circle cx="188" cy="206" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="188" y="211" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">90</text><circle cx="222" cy="120" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="222" y="125" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">95</text><circle cx="216" cy="178" r="14" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="216" y="183" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">92</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#e6edf3">write your examples from the yellow band</text></svg>
```

## The row missing from the card: how to say it to someone outside
The frequent member's card survives the questions of people at the club. In October it leaves the building. The chair is going to ask the council for money for the pool, and writes: "we have 260 frequent members". Zuleica checks: 260 is the right number, under the 90-day rule.

The council's head of sport reads it and replies, delighted: "260 people swimming every week, how wonderful". That is not it. The rule counts anyone who went through the turnstile **once** in three months. Those who come every week are 80. The numbers are invented, and the misunderstanding is common: the definition was ready, written and right, and whoever received the number saw only the name.

In the author's practice, the glossary has three columns: the term, what it is, and **how to say it to someone outside the field**. The third goes on the card as one more field.

| term | what it is (for whoever does the counting) | how to say it to someone outside |
|---|---|---|
| frequent member (90 days) | came into the club at least once in the 90 days up to the reference date | "people who came to the club at least once in the last three months" |
| paid-up member | fees paid on the reference date | "families whose fees are paid this month" |
| pool occupancy | average number of people per hour open | "in an ordinary hour, there are about 12 people in the water" |

Notice what happened to the first row. While writing the sentence, Zuleica saw that the **name** promised more than the rule. To an outsider, "frequent" means every week. The third column is a test of the term as well: if the honest sentence sounds much smaller than the name, the name is inflated.

### "But it is right"
The chair did not want to change it. "The number is right, and I did not lie. If she read more into it, is that my problem?" He has a reason that deserves respect: the pool needs repair, other organisations write in the same way, and a modest request may lose to an exaggerated one. Zuleica has another: in a year, the club will sign a report on how the money was spent. And the head of sport will defend the grant before the councillors with the sentence she read.

| way | for | against |
|---|---|---|
| keep "260 frequent members" | true under the rule, and strong | whoever decides on the money decides with a false picture |
| write the sentence from the third column | nobody is misled | the request looks smaller |
| give both facts: 260 came at least once in three months, and 80 come every week | shows reach and use | two sentences, and the second is the one the chair wanted to hide |

Zuleica drafted the third and gave him what the request had been missing: the reason why 180 people come so seldom, which was the cold water. The argument became weaker in size and better in aim, because the repair was to the heater. The chair signed without liking it much. The money might not come, and that was said beforehand.

And Moacir asked to change the name of the term in version 2: "**member who came (90 days)**". The old reports keep the old name, with the change notice that this lesson shows further on.

### Whoever writes the third column is not the person who wrote the second
People who know the data struggle with precisely that column. Amy Heger and colleagues asked 14 professionals at a large technology company to document datasets. They stumbled over giving the information that someone unfamiliar with them would need [@heger2022]. We read the abstract. It is a small number of people, from a single company, and the subject was data for machine learning.

The lesson's way out costs ten minutes. Moacir, who owns the term, says the sentence. Someone from outside repeats it in their own words **and gives an example of who is counted**. The question "is that clear?" will not do, because almost everyone says yes. If the outsider describes someone who swims every Tuesday, the sentence goes back to the table.

::: exercicio Write the third column
A library defines an **active reader** as "a registered person who made at least one loan or renewal in the last 12 months". There are 2,300. Write the sentence for a newspaper, say whether the name is inflated and propose the question you would ask someone who has read it.
:::
::: solucao
One version: "2,300 people borrowed or renewed at least one book in the last year". The name is a little inflated: "active" suggests constant use, and the rule accepts a renewal made by phone. The question: "describe one of these people to me; how many times did they go to the library?". It is worth noting who is left out: those who read in the building and never take the book home.

**Marking, from 0 to 5.** The sentence gives what the person did and the period (2). Does not use "active" (1). Judges the name with a reason (1). The question asks for an example, and not for agreement (1).
:::

**One step up.** A principal reads the glossary terms that leave the house, in grant requests, contracts and the press, and demands the third column on those first. A director knows that the handsome name will have been her choice, if anyone asks. She puts one question before signing: "what will the person who receives this imagine?".

## Five tests before publishing
A short text can be examined the way you examine a program.

1. **Substitution.** Replace the term with its definition in a real sentence. "We need two lifeguards for every 50 *members who came in at least once in the last 90 days*." Did it sound heavy and stay true? It passed. Did the meaning change? The definition and the use are about different things.
2. **Circle.** "A frequent member is one who comes frequently." The defined term, or a relative of it, cannot appear on the other side.
3. **Two hands.** Give the definition and twenty records, ten of them close to the line, to two people who did not write it. Compare the answers one by one, and not the totals.
4. **Edges.** Ask about the first day, the last, someone who came in yesterday, someone who died, someone with two records.
5. **Interest.** Ask who gains if the number goes up. If it is the same person who wrote the rule, have someone else review the difficult cases.

::: exemplo The third test, with numbers
Two people classify 20 records. Both say "counts" for 8 and both say "does not count" for 6. They disagree on 6: the first counts 3 that the second refuses, and the second counts 3 that the first refuses.

The totals are equal: 11 and 11. The observed agreement is $14/20 = 70\%$. But two people answering at random, each with a proportion of 11 in 20, would agree $0.55^2 + 0.45^2 = 50.5\%$ of the time. The kappa index takes chance away:

$$ \kappa = \frac{0.70 - 0.505}{1 - 0.505} \approx 0.39 $$

The total would hide six disagreements. The six records are the agenda for the next conversation: each one points to a missing sentence.
:::

## Names that explain themselves
"Frequent member (90 days)" carries the window in its name. It is a small excess of letters that pays for itself, because the name travels to places the card does not reach.

Reinhard Selten and Massimo Warglien studied how codes are born between people who have no language in common. There were 152 participants, in pairs, for at least 60 rounds, combining letters to name geometric figures. In a stable environment, short arbitrary codes often worked better. When new figures appeared, **compositional** codes, in which each piece means something, brought a considerable advantage in coordination [@selten2007].

The step to reports is ours. If the set of terms is small and does not change, any nickname will serve once it has been learned. Where new measures are born every month, a grammar is worth having: *who* + *condition* + *window*. "Enrolled student", "attending student (30 days)", "attending student (90 days)". Anyone who has never seen the third name understands it from the first two.

## A definition conversation in forty-five minutes
The script below is the lesson's. Each step answers a failure shown by the research cited here.

1. **Before: each area writes its rule, alone.** One sentence and two difficult cases. Writing separately keeps the second speaker from agreeing out of politeness.
2. **5 minutes: read the rules out loud, without the numbers.** Whoever sees the total first chooses the rule by the total.
3. **10 minutes: "what decision do you take with this?"** If the decisions differ, the meeting will probably end in two names, and knowing that early lowers the temperature.
4. **15 minutes: classify ten records close to the line together.** Only the divergent ones are discussed. This is where Cida appears.
5. **10 minutes: choose between common, separate or nested.** Nested means a total that opens into named parts.
6. **5 minutes: owner, place of calculation and date.** And one sentence for "not to be used for".

What stays out matters too. The same meeting does not decide the target for the number, nor who will be held to it. With a target on the table, everybody starts negotiating the ruler.

Whoever chairs should not own any of the rules. And whoever has the most junior job in the room speaks first in step 4, because that is usually the person who handles the cases the rule forgot.

## Who may change the rule, and what happens to the past
Definitions change for good reasons: the law changes, the new turnstile sees the garage, someone notices that 90 days left out people who travel in summer. Whether the change helps or misleads is decided by what is done with the earlier months.

| Way out | When to use it | Price |
|---|---|---|
| Recount the past with the new rule | The raw data exist | Published numbers change; say so |
| Publish both series for a while | The decision depends on the trend | Two numbers for a few months |
| Mark the break on the chart | The past cannot be recounted | Comparing across the line is forbidden |
| Estimate with a comparability ratio | There is a sample counted under both rules | The ratio may not hold for other years |
| Switch in silence | Never | Trust |

Recounting depends on a technical detail decided years earlier: **keep the raw fact, and not only the result**. The comparison between the two revisions of the classification of diseases was possible only because the 1996 certificates were still legible, with everything the doctor had written, and could be coded again [@anderson2001, p. 1]. Anyone who had kept nothing but the old code would have had nothing to recode. At the club, the equivalent is to keep each passage through the turnstile, and not the column "active: yes".

There is also the change nobody decided. In July 1985, two British government departments compared their records of people claiming unemployment benefit in Northern Ireland and found discrepancies. The correction left the figures some 5,000 below what they would have been [@hansard1986]. The definition had not changed; it was the calculation that disobeyed it. The glossary describes the intention. Only a test that runs on the calculation checks obedience, and that is the business of [aula:semantica].

## The notice that goes with the switch
A change of rule needs a few lines in the place where the number appears, and not in a separate announcement. A completed model, with the club's case:

::: exemplo Notice of a change of version
**What changed.** Frequent member goes from 90 to 120 days as of 1 January.

**Why.** People who travel over the summer holidays dropped out of the count and came back in March.

**Measured effect.** In the December sample, the new rule counts 1 more person. Not one more visit.

**The past.** The series since March has been recounted with version 2. Version 1 remains available until June.

**What not to do.** Compare a version 1 number with a version 2 number.

**Who answers for it.** Moacir, from the front gate.
:::

The first three parts match what the SEC guidance asks for when a company changes the way it calculates an indicator: the differences, the reasons and the effects on what has already been published. Depending on the size of the change, it also asks the company to consider recasting the earlier numbers [@sec2020, p. 4-5].

The fourth part is the one most often forgotten and the one that prevents most confusion. The English health document in the next section does it well: it says what changed, from when, and shows on a chart how many cases the new rule added to the past [@ukhsa2022, p. 8-10].

## Why the finished definition never reaches the system
Go back to the 1985 study. The company it calls Foothill set up a task force and settled definitions for more than 200 data elements, with no immediate plan to use them. It then changed course and worked only on the elements with an identifiable business impact. Another, Waverly, had some 150 formal definitions and 500 more candidates, documented in a dictionary and still outside systems development [@goodhue1986, p. 16]. In a third account, six months of work produced a model and definitions agreed worldwide, and the systems were never built: reconciling the views was difficult, and the price ran to millions of dollars [@goodhue1986, p. 20].

The authors sum up the risk: a model and definitions can be a product in themselves, and their usefulness is questionable until they enter the operational or managerial databases [@goodhue1986, p. 16].

The way of choosing where to start was recorded too. Twelve computing groups each nominated 50 elements that were important and used by more than one area. The lists overlapped by 30% to 40% [@goodhue1986, p. 24]. Anyone who asked only one group would think they had the company's list.

Forty years on, the order recommended by the lesson is the same, and short: take one decision, find its terms, define the ones that divide the room, connect the definition to the calculation that feeds the report, and only then move to the next term.

# quebre
## 17.4% or 5.5%: two unemployment rates in the same city and the same month
An average between 2 and 3 members is a small absurdity. Brazil lived through the large version.

In March 1983, in the middle of a recession, the monthly survey by IBGE, the national statistics office, showed unemployment of 5.5% in the São Paulo Metropolitan Region. A survey by Dieese, a research body linked to the trade unions, found 17.4% in the same region and the same month [@ped2009, p. 2].

IBGE's count followed the notion of **open** unemployment: people without work who have looked for it and are available. Dieese argued that this ruler, designed for industrialised countries, missed two situations common in Brazil. One is that of the person who does odd jobs to survive while looking for work. The other is that of the person who gave up looking a short while ago, out of discouragement [@ped2009, p. 2]. The survey born of that criticism, called PED, began in 1984, in partnership with a foundation of the São Paulo state government [@ped2009, p. 1].

What would averaging have given? 11.45%, a number that describes nobody. What would picking a winner have given? If the first had won, those two groups of workers would have stayed invisible. If the second had won, the comparison with other countries would have been lost.

The way out that lasted is more elegant than either. PED publishes the total **and the parts**. In one of the charts gathered in a 2016 presentation by Ipea, a government research institute, the São Paulo rate of 16.8% opens into 14.2% of open unemployment and 2.6% of hidden unemployment [@campos2016, p. 20]. Anyone who wants the narrow measure finds it inside the wide one. **Nested** definitions live together without a fight, because the difference between them has a name and a size.

Use that at the club. "Paid-up members: 3, of whom 1 is frequent and 2 have not come for more than 90 days" answers both areas in one line.

## Same definition, different numbers
The Brazilian story has a second chapter, which takes apart the comfortable solution. Between 2012 and 2013, IBGE itself had two surveys with **basically the same** definitions of being in and out of work. A note by Ipea compared the rates: the difference was always above 1.5 percentage points [@corseuil2014, p. 2-3].

Carlos Corseuil and Lauro Ramos ruled out suspects, one by one:

1. The definition? Practically the same. Ruled out.
2. The minimum age, 10 or 14? Simulations showed that it did not affect the rate. Ruled out.
3. The area covered, six metropolitan regions or the whole country? It looked like the answer, and the data went the other way. In the regions of the smaller survey, the rate measured by another national survey was higher than the country's: 7.3% against 6.6%. Coverage ought to narrow the gap, and not create it.
4. The profile of the people sampled? They redid the sum with the other survey's weights, and the gap stayed almost whole. Ruled out.
5. What was left had not been tested: the order of the questions, the words, the flow of the questionnaire, the guidance given to interviewers [@corseuil2014, p. 2-6].

Two years later, another Ipea analysis still recorded that the reasons were not clear. And it noted one comfort: the level differed, while the trend and the turning points were the same [@campos2016, p. 14].

The lesson for the glossary is an awkward one. **An equal definition is necessary for equal numbers, and it is not sufficient.** Between the sentence and the number there is a procedure, with an order of questions, a screen, training and a timetable. If Moacir writes entries down by hand when the turnstile breaks and the afternoon attendant does not, the two shifts have the same definition and different counts.

The note also teaches method. It accused nobody. It listed possible causes, tested each one with data and wrote down what was left.

## When the choice changes the size, and when it changes the conclusion
A difference in definition can be harmless or decisive. Medicine offers both cases about the same illness, sepsis, a severe reaction of the body to an infection.

David Gaieski and colleagues applied four published methods to the same database of United States hospital admissions, from 2004 to 2009. The average number of cases a year ran from 894,013 to 3,110,630, almost 3.5 times. But yearly growth was similar in all of them, between 13.0% and 13.3% [@gaieski2013]. Anyone asking "how many beds?" would get one answer per definition. Anyone asking "is it growing?" would get only one.

Would they? Chanu Rhee and colleagues compared, in 409 hospitals from 2009 to 2014, the count based on billing codes with another based on clinical signs in the patient record. By the codes, cases grew 10.3% a year. By the clinical signs, 0.6% a year, not significantly different from zero [@rhee2017]. The authors recall that diagnosis and coding habits change over time. The likely reading is that much of the growth was in the recording, and not in the illness.

```svg alt="On the left, two bars for yearly cases, 0.9 and 3.1 million, depending on the rule; on the right, yearly growth of 10.3% by billing codes and 0.6% by clinical signs" legenda="On the left, four rules over the same codes disagree on the size and agree on the growth. On the right, changing the source of the data changes the growth itself. Two different studies, with different periods and hospitals."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="100" y="30" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">how many?</text><text x="300" y="30" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">growing?</text><text x="100" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">four rules, codes</text><text x="300" y="52" font-size="15" text-anchor="middle" fill="#a9b7c6">two sources</text><path d="M200 20V226" stroke="#22303d" stroke-width="2"/><rect x="40" y="166" width="50" height="30" rx="5" fill="#6aaeff"/><text x="65" y="156.498" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">0.9</text><rect x="116" y="93" width="50" height="103" rx="5" fill="#6aaeff"/><text x="141" y="83.37" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">3.1</text><text x="100" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">million a year</text><rect x="232" y="93" width="50" height="103" rx="3" fill="#34d399"/><text x="257" y="83.0" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">10.3%</text><text x="257" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">codes</text><rect x="312" y="190" width="50" height="6" rx="3" fill="#34d399"/><text x="337" y="180.0" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">0.6%</text><text x="337" y="218" font-size="15" text-anchor="middle" fill="#a9b7c6">signs</text><path d="M20 196H188M212 196H384" stroke="#64748b" stroke-width="2"/></svg>
```

The difference between the two studies gives you a practical question. **Do the competing definitions use the same raw material?** Gaieski's four all came from administrative codes and together inherited the change in coding habits. They agreed because they shared the defect. Agreement between cousins is not confirmation. At the club, three reports that read the same broken turnstile also agree.

Hospitals show the consequence for those being judged. In Massachusetts, four vendors received the same 2.5 million discharges and worked out each hospital's mortality. Each method excluded cases in its own way and used from 28% to 95% of the discharges. In 2006, of the 28 hospitals that one of the methods marked with higher mortality than expected, 12 came out **lower** than expected under at least one of the others [@shahian2010]. Reward or punishment would depend on which vendor won the tender.

## A change of rule made in the open, and difficult even so
On 12 August 2020, the English health authority changed the definition of a covid-19 death in its daily statistics. Until then it had counted anyone who had tested positive on any date. It began to publish two measures: deaths within 28 days of the test, and a wider one, of 60 days, which includes later ones when the illness is on the death certificate [@ukhsa2022, p. 4].

The total for England fell from 42,072 to 36,695, a difference of 5,377. The effect was very uneven over time: for July, the count by date of death went from 2,086 to 574 [@heneghan2020]. It makes sense. Under the rule with no time limit, the more time passes, the more people who once had the illness die of something else and enter the count. The old rule had an error that **grew on its own**.

Three things done well are worth copying. Both measures were defined in writing, each with its purpose: the current trend and the broad picture. The technical text says what the number *is not*: it counts deaths of people with the infection, and not necessarily caused by it [@ukhsa2022, p. 4 and 7]. And the definition got a new version when a difficult case came up: in 2022 it began to count from the most recent episode, so as to deal with reinfections, and the earlier series was redone [@ukhsa2022, p. 4 and 8].

The difficult part is the one no technical note controls. A correct change, in the middle of a crisis, reaches people as "five thousand deaths have vanished".

## Publishing both is a decision too
France faced a deadlock like the club's in the early 1990s. A law against smoking provided for sharp price rises, and there was a proposal to take cigarettes out of the price index, so that the rise would not turn into inflation. There were protests. The decision was to publish two indices, one with cigarettes and one without, and leave the choice to those negotiating wages [@desrosieres2023, p. 2151].

The same article tells of a bolder attempt. In 2007, a group of researchers and activists argued that looking for the "real number of unemployed" was pointless, because there are several situations of lacking work, and proposed a small set of indicators. Desrosières has some sympathy with the idea and explains why it had little reach: the old notion has been embedded in social debate since the 1930s, and replacing it would take a much larger network of allies [@desrosieres2023, p. 2152-2153].

Two limits follow for anyone writing glossaries. Publishing two numbers works when each has a name of its own and when the reader really does need to choose; it becomes an escape when nobody wanted to decide. And a better definition does not win on its own. It needs somebody to change the number in the report the board already opens.

## Who defines, and who pays
To define is to distribute. The clearest case we found is that of a word nobody thinks of as technical: *urban*.

In Brazil, the boundary between urban and rural zones is set by municipal law, and IBGE itself observes that those boundaries largely serve the tax purposes of town halls [@ibge2017, ch. 1]. Adding up the areas declared in that way, the 2010 census found 84.4% of the population in urban areas [@ibge2011, table 7]. In 2017 the institute proposed classifying municipalities by density and access to centres. On that ruler, 76.0% of the population lived in predominantly urban municipalities, and 60.4% of municipalities were predominantly rural [@ibge2017, ch. 3].

The two sentences do not even count the same unit: the first counts people by address, and the second, people by type of municipality. But it was the new classification that acquired consequences. The Ministry of Health adopted it in ordinances for passing money to municipalities, and the challenges arrived. IBGE's reply, in 2023, has two parts: the study was a first approximation, and its use for transfers was the ministry's sole and exclusive responsibility [@ibge2023, p. 1 and 3].

The institute is right on paper, and the episode shows a hole that no glossary closes alone. A definition made for **studying** began to **pay**, with nobody owning that step. That is why the card has the fields "used for" and "not to be used for", and why someone has to be told when the use changes.

The United Kingdom provides the example of accumulated mistrust. Between 1979 and 1999, nine changes in the coverage of the monthly count of people claiming unemployment benefit were large enough to require the historical series to be recast [@hansard1999]. One of them, in October 1982, replaced "registered at a jobcentre" with "claiming benefit" and took an average of 190,000 people out of the count: 78,000 through more accurate records, 135,000 by excluding registrants without benefit, and 23,000 added by including severely disabled people [@hansard1986]. The published breakdown is exemplary. Even so, when nine changes add up, the public stops discussing unemployment and starts discussing the thermometer.

Wendy Espeland and Mitchell Stevens call the act of putting different things on the same ruler **commensuration**, and analyse it as a mode of power, with something at stake when someone declares that a thing cannot be compared [@espeland1998]. In a company the gesture is discreet. Whoever writes the definition of "satisfied customer" or "ticket resolved" decides which work appears and which work disappears.

The answer need not be to refuse the number. Emmanuel Didier and Isabelle Bruno describe the opposite path: using statistics to criticise, by showing the contradictions in a measure or by proposing another [@didier2021, p. 82]. Dieese did that in 1983. At the club anybody can, provided the glossary says how to propose a term.

## A whole glossary that nobody uses
That leaves the most common failure, which has no drama. The terms were defined, reviewed and published, and Monday's meeting carries on the same.

A recent Brazilian portrait helps to see the distance. Igor Muniz da Silva, in a 2026 dissertation at the University of Brasília, analysed a data maturity questionnaire answered by public security bodies in 26 of the country's federal units, with scores from 1 to 5. The theme "decisions based on data" had the highest average, 3.73. "Business glossary" had 2.38, median 2, the third lowest of 30 themes [@silva2026, p. 42, 55 and 56]. The author points out that the states use different criteria to classify crimes, which makes the national total precarious [@silva2026, p. 67].

The two scores together are the finding. The same organisations consider themselves strong at deciding with data and weak at agreeing what the data mean. The caveat is the study's own: the score is a self-assessment, with no documentary proof required [@silva2026, p. 26]. What evidence to put in place of that self-assessment is the subject of [aula:maturdados].

::: limite Signs that the glossary has become an ornament
- The terms looked up most are the ones nobody disputes.
- Every definition was approved in its first version. Where there was no disagreement, there was probably no reading.
- The person in charge finds out from the minutes that they are in charge.
- No term has ever been retired.
- The board's report does not point to any entry.
:::

# agora
## Exercises from the basics to qualifying level
All the data are made up for the lesson.

::: exercicio A disagreement about the count or about the idea
Give the type of each disagreement and the next step.

(a) Does "graduate" count those who handed in the final paper or those who have already received the diploma?

(b) Waiting time at the clinic is 22 minutes by the ticket system and 31 by the stopwatch at reception.

(c) "Book available": does it include what is on the repair shelf?

(d) For the coordinator, a "late project" is one that has passed its date. For finance, it is one that has passed its budget.
:::
::: solucao
(a) Idea, with two legitimate dates. The academic office wants to know who finished; the ceremony wants to know who has the paper. Two names: "completed" and "holds a diploma". If a public body asks for "graduates", use its definition.

(b) Count. Both people want the same idea, the wait. Find out where each clock starts. If the ticket is taken nine minutes after arrival, the difference is explained, and the right starting point is the door.

(c) Idea, disguised as a detail. For the reader, available means what they can take home today: it does not include it. For the inventory, the book exists and belongs to the house: "in the collection". The two terms settle it.

(d) Idea. They are two kinds of overrun, of time and of cost. Joining them in "late" hides the most useful information, which is which of the two happened.
:::

::: exercicio How much the totals already say
A course has 120 students on record. The attendance system counts 90 "active" and the fees system counts 75. Between what values lies the number of students active in both? Someone proposes publishing 82.5. How many students, at the least and at the most, are on exactly one of the lists?
:::
::: solucao
By the theorem, the common part has at least $90 + 75 - 120 = 45$ and at most 75.

Those on exactly one list are $90 + 75 - 2k$, where $k$ is the common part. With $k = 75$, there are 15. With $k = 45$, there are 75. The difference between the totals, 15, is only the floor of the disagreements: there may be 75 records to talk about.

The number 82.5 has no rule saying who is in it. Before the meeting, ask for both lists of codes.
:::

::: exercicio The exit rule
The club wants to give the "frequent member" a discount at the snack bar. Under the current rule, someone who goes 91 days without coming loses the discount and gets it back on the first visit. The manager complains about people going in and out of the benefit. Write an exit rule that differs from the entry rule and apply it to this history for Ivo: visits on days 0, 80, 175 and 180. Day 0 is the first visit of his life.
:::
::: solucao
One possible rule: people **enter** when they make 2 visits in 90 days; they **leave** when they go 120 days without a visit.

Ivo visits on days 0 and 80: that is 2 visits in 90 days, and he enters on day 80. Between 80 and 175 there are 95 days, below 120, and he stays. On day 180 he is still in.

Under the old rule, he would have entered on day 0, left on day 171, which is the 91st day after the visit on day 80, and returned on day 175. Four days out, a complaint at the counter and no gain for the club.

The price of the new rule: it has a memory. To know whether Ivo is frequent today, you cannot look only at his last visit; you have to know whether he was already in. The query becomes more complex, and the card has to say so. Compare it with the banking rule in the section "Line by line", which also asks more for leaving than for entering.
:::

::: exercicio Separate the club from the rule
An arts centre changed the definition of "regular visitor" in July. Counts:

| | June | July |
|---|---|---|
| version 1 | 400 | 380 |
| version 2 | 520 | 470 |

The newsletter published "from 400 to 470: growth of 17.5%". Rewrite the sentence, using both routes in the theorem, and say whether they agree.
:::
::: solucao
Published jump: $470 - 400 = 70$.

Route 1: the centre changed $380 - 400 = -20$; the rule changed $470 - 380 = 90$. Sum: 70.

Route 2: the centre changed $470 - 520 = -50$; the rule changed $520 - 400 = 120$. Sum: 70.

The routes do not agree on the size, because the new rule added 120 people in June and only 90 in July. They agree on the sign: **attendance fell**, by 5.0% under one rule ($20/400$) and 9.6% under the other ($50/520$).

An honest sentence: "Attendance fell by between 5% and 10% in July, depending on the definition. The newsletter now uses version 2, which includes [whom], and the series since January has been recounted". The next question is who the 120 people seen only by version 2 are, and why 30 of them vanished from the effect.
:::

::: exercicio When agreeing pays off
Use the model from the section "Watch it unfold" with these values: using someone else's rule costs 15 hours a month in total; each conversation between areas takes 0.25 hours to clear up; keeping two definitions costs 5 hours; a mistake happens in 1 out of every 10 conversations and ruins 6 hours. From how many conversations is it worth having two names? And from how many is it worth having only one?
:::
::: solucao
Silence costs $0.1 \times 6\,c = 0.6c$. Two names cost $0.25c + 5$. A single name costs 15.

Silence and two names tie at $0.35c = 5$, that is, $c \approx 14.3$. Two names and a single name tie at $0.25c = 10$, that is, $c = 40$.

Up to 14 conversations a month, leaving things alone is the cheapest. From 15 to 40, two names. Above 40, only one. The fragile assumption still needs checking: if a single mistake a year can lead to a fine, the average damage of 6 hours does not describe the risk, and the first border no longer holds.
:::

::: exercicio Qualifying level: the definition that moves money
A network of 40 community libraries shares a yearly fund of 400,000 reais in proportion to the number of "active users" that each one reports. There is no written definition today. You receive these facts:

1. The Porto Library reports 2,000 and counts people with a library card. Under the rule "at least one loan in 12 months", it would have 600.
2. The Serra Library reports 500 and counts people who borrowed a book in the month. Under the same 12-month rule, it would have 900.
3. The Trilho Library serves children who read on the premises and hardly borrow. By loans, it would have 150. By attendance, 1,100.
4. The other 37 add up to 27,500 today. Nobody knows which rule they use.
5. The board wants "an official number by Friday".
6. An analyst proposes that a language model read the by-laws and "find out the right definition".

Write the recommendation to the board, in no more than two pages. Show what the data allow you to calculate and what they do not.
:::
::: solucao
**What can be calculated.** The total reported is $2{,}000 + 500 + 27{,}500 = 30{,}000$, plus whatever Trilho reports today, which the question does not say. If Trilho reports by attendance, the total is 31,100. In that scenario, the fund per user is $400{,}000 / 31{,}100 \approx 12.86$ reais, and Porto receives some 25,700. If Porto alone moved to 600, the total would fall to 29,700, and it would receive some 8,100. The choice of the word is worth more than 17,000 reais to one library.

**What cannot.** You cannot say how much each library would receive under a common rule, because the same rule has not been applied to the other 37. A table of "winners and losers" made now would be invented.

**The type of disagreement.** It is about the idea before it is about the count. "Active" may mean enrolled, reading at home or present in the building. What is the fund for? If it is for the collection, loans make sense. If it is for keeping the doors open, attendance does. The board decides the purpose; the measure comes afterwards.

**Proposal for Friday.** (1) Do not publish an official number. Publish the list of rules in use, with the 37 left open. (2) Decide the purpose of the fund. (3) Ask each library for three counts of the same month: enrolled, with a loan in 12 months, present. They are separate definitions, and each gets a name of its own. (4) Keep the current division this year, described as provisional, or limit each library's variation to an agreed band. Changing the rule and the money on the same day guarantees that nobody discusses the rule calmly. (5) Fix the rule **before** circulating the simulation with the amounts.

**On attendance.** It includes Trilho and opens a risk: counting heads at the door produces a number that inflates without effort. The definition needs its procedure, for example two weeks of counting per semester, on dates drawn at random.

**On the language model.** It helps to extract the written rules from the by-laws and to point out gaps. It cannot "find out the right one", because the right one depends on the purpose, and a definition that distributes money reflects an agreement between people. Research also shows that the instruction given changes the model's conclusion [@bertran2026, p. 3].

**Marking criteria.** Excellent: separates purpose from measure; refuses the table of winners for lack of data; proposes a transition; deals with Trilho without reducing it to an "exception"; defines before simulating. Sufficient: chooses a common rule with a justification and advance notice. Insufficient: adopts the 12 months because "it is the standard", averages the rules, or publishes amounts per library with the 37 left open. An answer that defends loans as the single rule can get full marks, if it says what Trilho loses and what it gets in exchange.
:::

## A research script that fits in a month
**Question.** Does showing difficult cases next to the definition improve agreement between people who classify records?

**Method.** Choose a term in use in your organisation and 40 real records, without personal data, half of them close to the line. Draw participants at random into two groups. One receives the definition in one sentence. The other receives the same sentence plus two difficult cases already settled, which are not among the 40 records. Measure agreement with the answer of the person in charge, separating typical and atypical records.

**Data.** With 15 people per group, there are 1,200 classifications. They are not independent: analyse by person, or with a model that treats person and record as sources of variation.

**Threats.** The person in charge makes mistakes too; ask them to classify twice, a week apart. The cases shown may teach the test and not the concept; that is why none of them can be repeated. And people who know they are in a test read more carefully than they would on a Tuesday.

**What would change the lesson's conclusion.** If the two groups tie on the atypical cases, the "difficult case" field on the card loses its main justification.

# lembrar
## What is proved, what was measured and what is a choice
| Statement | What kind of support it has |
|---|---|
| Equal totals do not guarantee equal lists | Proof, in this lesson |
| The jump from a change of rule separates into two parts | Proof, in this lesson |
| Being able to explain the term improves answers in atypical cases | Laboratory experiments and one in the field [@conrad1999] |
| Joining two vocabularies costs more than predicted | An experiment with 11 sessions of students [@weber2003] |
| A common definition does not pay off for every piece of data | A theoretical model and cases [@goodhue1992] |
| An efficient language is precise for the frequent and vague for the rare | A mathematical model [@cremer2007] |
| A finished definition outside the systems loses its usefulness | Case accounts from 1985 [@goodhue1986] |
| Where to put the 90-day line | Somebody's choice, with the reason written down |

::: debate Is a glossary still needed if a language model answers?
**Less so.** San Martín observes that a model explains the sense of a term in a concrete situation, which a fixed definition does not do, and deals with each person's doubt [@sanmartin2024, p. 3].

**More so.** The same article notes that the model gives different answers to the same question, which is a problem when a single definition is needed, and that the definitions least at risk of disappearing are those that fix an agreement between people: standards, laws and an organisation's own terminology [@sanmartin2024, p. 3-4].

**What was measured.** Michael Rumiantsau and Ivan Fokeev put 100 business questions to three models, with and without a 4 KB document describing measures, conventions and ambiguities. Correct answers rose from between 45.5% and 50.5% to between 67.7% and 68.7% [@rumiantsau2026, p. 1]. Read it with three precautions: the authors work for a company that sells this kind of layer; the judge of the answers was a model from the same family as two of those tested, a limit they declare [@rumiantsau2026, p. 12]; and, with the document, almost a third of the answers were still wrong.

**The lesson's reading.** The model makes it cheaper to write, compare and search for definitions. Agreement is still expensive, and it is the part that has value.
:::

## Open problems
::: aberto How much is a common definition worth, in money?
The models say in which direction the value changes. In this search we did not find a study measuring, in companies, the cost of an ambiguous term before and after an agreement.

*How to investigate.* Choose an organisation that is going to publish definitions in stages, area by area. Compare rework, support tickets and the time taken to close reports between the areas that have received them and those still waiting. *Threat:* the areas that go first tend to be the best organised. Draw the order at random, if they let you.
:::

::: aberto How do you notice that a definition has aged?
The term stays the same and the world changes: sales through the app appear, reinfection appears, the way in through the garage appears. In this lesson's cases, the warning came from outside or came late.

*How to investigate.* Track the share of records close to the line, month by month. If it grows with no change in the rule, the definition may have stopped separating what matters. *Threat:* the share also grows with the season; compare with the same month of the year before.
:::

::: aberto Does variation measured in machines help to write better rules?
Bertran and colleagues suggest letting many automated analysts loose on a published specification, to reveal how much of the disagreement comes from choices left undefined [@bertran2026, p. 1].

*How to investigate.* Give the same glossary entry to several models, ask for the count and list where they diverge. Then check whether the sentences added because of it also reduce disagreement between people. *Threat:* models trained on similar texts may agree out of kinship, like the sepsis codes.
:::

## Questions for Monday
1. Which term from the last meeting would have two different lists if someone asked for the names?
2. Which decision depends on it? If none, leave it for later.
3. Is the disagreement about the count or about the idea?
4. Has someone outside already defined this term by law, contract or standard?
5. What are the two difficult cases, and what does the rule say about them?
6. What happens to the earlier months if the rule changes?
7. Who gains if the number goes up, and was it that person who wrote the rule?

Anyone who answers all seven has a better glossary entry than most. Anyone who cannot answer the second may close the file and go for a coffee.
