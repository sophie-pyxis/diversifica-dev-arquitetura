# ideia
## "I don't trust the dashboards" is four complaints in one sentence
On the first pass, Quitéria found the word with two formulas and plenty of people looking at it. The case seemed to ask for that from the start. In the room, with the clock running, it arrives as a single sentence: "there are 180 dashboards and nobody trusts any of them". Anyone who rushes off to repair trust does not yet know what broke.

Diane Strong, Yang Lee and Richard Wang studied 42 data quality projects in three organisations: an airline, a hospital and a health insurer. They defined good data as data that is **fit for the people who use it**, and separated four families of fault: in the data itself, in access, in the context of the task and in the way it is presented [@strong1997, p. 104]. The same complaint, "that number is no good", could be born in any of them.

| What the person says | What may be wrong | What would solve it |
|---|---|---|
| "The two dashboards give different numbers" | Two rules, two times, two sources or two scopes | Finding which of the four, and saying so |
| "I don't know what this number counts" | The sum is right and nobody wrote it down | A short note beside the number |
| "I ask for the data and it comes a week later" | Access, queue, permission | Working on the queue, not on the sum |
| "That dashboard belongs to that lot over there" | The person doesn't trust whoever made it | Conversation, authorship, joint review |

The two columns on the right are this lesson's. Notice the price of confusing the rows. Five well-defined metrics do nothing for someone who waits a week for data. A new tool does nothing for someone who distrusts the team that set it up.

More recent research reaches a similar list, this time looking at dashboards. Nicole Sultanum, Dennis Bromley and Michael Correll interviewed eight people who make dashboards and ten who use them. The barriers include ambiguous definitions, missing knowledge of the subject, changes along the data's route and the finding that trust rests on **relationships between people** [@sultanum2024, p. 2-3]. One participant said she trusts a dashboard when she knows who certified it. That is eighteen people, and the work was done inside a company that sells a dashboard tool. It serves as a map of questions, and not as a measure of how many companies are like that.

::: definicao Distrust with an address
A complaint about data has an **address** when four things are known: which number, in which two places, on what date, and which decision stalled because of it. Without an address, it describes a mood. With one, it can be investigated.
:::

Quitéria's first question ("what were the two numbers?") did exactly that. She did not disagree with Anselmo. She asked for the address.

## Trust falls in a chain, and the last link is silence
The most useful finding in Strong and colleagues for this case is a sequence. It begins with values that disagree between two sources. At first, people know there is a conflict and don't know whose fault it is. In time, one of the sources gets a bad name. Then it stops being used [@strong1997, p. 105].

```svg alt="Four boxes from top to bottom: two numbers disagree, people look for a culprit, one source gets a bad name, nobody opens it any more" legenda="Read from top to bottom. The repair costs least at the first box; at the last, nobody is left to report the problem."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="40" y="12" width="320" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Two numbers disagree</text><text x="200" y="54" font-size="15" text-anchor="middle" fill="#e6edf3">a conflict, no culprit yet</text><path d="M200 64V76" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 86l-6 -11h12z" fill="#94a3b8"/><rect x="50" y="86" width="300" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="108" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">People look for a culprit</text><text x="200" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">each side has a guess</text><path d="M200 138V150" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 160l-6 -11h12z" fill="#94a3b8"/><rect x="60" y="160" width="280" height="52" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="200" y="182" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">One source gets a bad name</text><text x="200" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">sometimes unchecked</text><path d="M200 212V224" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 234l-6 -11h12z" fill="#94a3b8"/><rect x="70" y="234" width="260" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="256" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Nobody opens it any more</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">and nobody complains</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 64V236"/></circle></svg>
```

Two details change how you conduct the case.

**The bad name can form without any checking.** The authors note that a poor reputation also grows with little basis in fact. At the health insurer, the staff assumed the errors came from the hospitals. When someone analysed it, there were problems on both sides [@strong1997, p. 106-107]. In an interview, this becomes a sentence: "before saying which dashboard is wrong, I would check whether either of them is".

**The last link doesn't complain.** Someone who has given up on a dashboard doesn't raise a ticket. The access log falls, and the fall looks like lack of interest. That is why "nobody complains any more" may be the worst news in the case.

The sequence was built from projects that the three organisations had already recognised as a problem. It describes a common path there, and not a law.

## Four causes for two numbers that disagree
When the complaint is the first in the table, and at Jatobá it is, there are still four suspects. They look alike on the screen and need different repairs.

| Cause | How it shows | The repair | What doesn't help |
|---|---|---|---|
| **Definition** | Two formulas for the same name | Choose one, or give them two names | Loading the data more often |
| **Timing** | One screen closed at 9 am, the other at 6 pm | Show the time, agree a cut-off | Arguing about the formula |
| **Source** | Two systems record the same fact | Choose the source of each field and reconcile | Changing the tool |
| **Scope** | One counts every shop, the other only its own | Write down who is in and who is out | Blaming whoever typed it |

Timing deserves a real example, because in it **both numbers were right**. At the hospital in the study, two systems reported daily bed occupancy. One of them froze the day: after closing, nothing changed, as in a ledger. The other accepted later corrections. The first was stable over time; the second, more exact. The one that corrected itself earned the good name, and the frozen one came to be seen as suspect [@strong1997, p. 106-107].

Think of the question that would settle that dispute: "do you need the number that was reported on that day, or the best number we have today about that day?". Both needs exist. A dashboard that doesn't say which one it answers will be accused of failing at both.

The technique of splitting a difference into parts, until a remainder is left that nobody can explain, is in [aula:conflitonumero]. Here the work comes earlier: deciding **which of the four** to investigate first, with fifteen minutes and no access to any system.

## Why did nobody define this before?
The usual answer is carelessness. There is another, in which everyone acts sensibly and the result is bad. It fits in a small game, with invented numbers.

The shops and finance both gain if they use **the same** revenue. Each side prefers its own. If both adopt revenue with postage, the shops gain 3 and finance 1. If both adopt it without postage, it is the other way round. If each keeps its own, nobody gains anything.

| | Finance uses with postage | Finance uses without postage |
|---|---|---|
| **Shops use with postage** | 3 and 1 | 0 and 0 |
| **Shops use without postage** | 0 and 0 | 1 and 3 |

With nobody to decide, each side insists on its own with some probability. The equilibrium of this kind of game takes one short sum. The shops insist with a probability $p$ that leaves finance indifferent between its two choices: $1 \cdot p = 3(1-p)$, so $p = 3/4$. By symmetry, finance also insists with probability 3/4. They only meet when one insists and the other gives way:

$$ \frac34 \cdot \frac14 + \frac14 \cdot \frac34 = \frac38 $$

In 62.5% of cases there are two numbers. And each side receives, on average, 0.75, which is **less** than it would receive by always giving way, which is 1. Fighting costs more than losing.

The game explains two things about the case. The disagreement doesn't need anyone to be incompetent. And what is missing isn't information: it is someone who can choose, or a third way out in which both numbers exist under different names. The model ignores the fact that areas talk to each other, and that is why, in real life, many reach an agreement without the board.

## The remedy came before the illness, and that has a name
"Buy one good one and throw the rest away" is a solution. Anselmo put it where the problem should be. Markus Baer, Kurt Dirks and Jackson Nickerson built a theory of why groups of people with different backgrounds and interests frame a complex problem badly. The obstacles they describe narrow the framing, and with it the search for ways out [@baer2012]. We read the abstract.

In [aula:decodificar] there is a method for turning a ready-made solution into a question. What this case adds is a demand: **the investigation must be able to end at the tool.** If you announce that you will investigate and already know the answer will be "definition", Anselmo notices, and rightly. Investigating means there is a result that would make you say "you were right".

Agree that result out loud: "if I find the same formula on both sides and the difference appears on the way between the three tools, the purchase goes to the top of the list".

## What the opposite view has in its favour
It would be comfortable to conclude that the tool is never the problem. There is evidence the other way, and people who know it answer better.

**When nothing was joined up, the tool was part of the remedy.** Thais Emmerick, in a master's dissertation at the Federal University of Santa Catarina, describes the Civil Police of Paraná before a single dashboard: data scattered across systems and spreadsheets that didn't talk to each other, which made reliable reports hard to produce [@emmerick2026, p. 64]. The integrated dashboard was built with licences the institution already had and without outside consultants [@emmerick2026, p. 65]. Managers who answered the questionnaire linked the change to consistent, up-to-date data. There are two serious limits: the researcher is also the person who built the dashboards, and the answers are perceptions, with no comparison group. Even so, the case is a reminder that "tool" and "integration" often arrive together, and that the second can be worth a great deal.

**One technology company treated definition and tool as a single piece.** In a public presentation, Airbnb engineers say that around 2015 different teams reported different numbers, and the trust of decision makers had fallen. The answer was a system in which each metric is defined once and used everywhere [@minerva2022, slides 4 and 9]. It is an account by the people who built it, with no independent measurement. Notice what it combines: the system works because it **forces** the definition.

**Unifying also costs.** Dale Goodhue, Michael Wybo and Laurie Kirsch questioned, back in 1992, the belief that integrating data always pays. Their model puts coordination between areas on one side and, on the other, the loss of local autonomy and flexibility. They conclude that the benefit outweighs the cost only in certain situations, and probably not for all data [@goodhue1992]. We read the abstract. It is a good reason to talk about **five** numbers, and not 180.

Putting the three together: the tool comes in when it **holds up** a definition that someone has already had the courage to choose.

## What belongs to neighbouring lessons
- Dividing the 30 minutes and scoring any case: [aula:cases30].
- Writing the definition, its exceptions and its version: [aula:glossario]. Choosing who answers for it: [aula:donos].
- Reconciling two measurements down to the remainder: [aula:conflitonumero].
- Retiring dashboards and writing the notice: [aula:vaidade]. Designing the board's screen: [aula:execpainel].
- Working out what a question is worth before asking it: [aula:abrircaso].
- The other classic case, in which the request comes before the data: [aula:caseia].

# imagine
## The market is right about the question and hides who loses by the answer
**Where it is right.** Three weights for the same bag, and no broken scales. The question "what are you weighing?" solves the mystery without offending anyone. And it shows why modern scales would fail: the fault lies in the agreement, and the scales obey.

**Where it misleads.** At the market, everyone can see the crate, the bag and the tomatoes. On a dashboard, the crate is invisible. Anyone reading 1,240 has no way of knowing there is postage in there. The difference only shows when two numbers meet at the same table, which can take years.

**What it hides.** The stall that includes the crate sells at a higher price. When the market agrees on "tomatoes only", it will lose money, and it will say the new rule is confusing. That isn't bad faith: the old rule was part of how the stall pays its bills. The "Watch it unfold" section follows that stall, which at Jatobá is called Gislene.

# preveja
## "A hundred and eighty is too many" sounds like a diagnosis
The number is alarming, and so it takes over the conversation. It tells you almost nothing. A chain with 180 dashboards may have 180 different questions, asked by 40 shops.

What turns up more often is something else: dashboards that don't say what they are. Damir Ivanković, Erica Barbazza and colleagues assessed 158 public dashboards on covid-19, from 53 countries. Only 20 stated **what they were for and for whom**. And 63, about 40%, carried an explanation of how the indicator was calculated [@ivankovic2021]. These were dashboards open to the world, watched by journalists and scientists, on a matter of life and death. It is reasonable to suppose that those of a chain of bookshops are no better, and that supposition is ours.

So the productive question about the 180 isn't "how many can we delete?". It is "how many can say what they count?".

## Does an early hypothesis help, or does it blind you?
Quitéria stated hers at once: "what is missing is a definition and an owner". Much case training tells you to do so. There is a real scientific argument about this, with a curious experiment in the middle.

Itai Yanai and Martin Lercher gave students an invented data set, with the body mass index and the steps of 1,786 people on one day. One group received hypotheses to test. The other received the question "what do you conclude?". Anyone who plotted the points would see a drawing of a **gorilla** waving. The odds of finding it were almost five times higher for those with no hypothesis: an odds ratio of 4.8, with 33 people [@yanai2020]. The title of the piece calls a hypothesis a liability.

Teppo Felin and colleagues replied in the same journal. For them, observing without any expectation is impossible: choosing which plot to draw is already a hypothesis. And finding a gorilla in health data does not resemble a useful discovery [@felin2021].

::: debate How to use both sides in thirty minutes
**For stating the hypothesis early.** It organises the questions and lets the listener follow the reasoning. Joshua Klayman and Young-Won Ha showed that looking for cases where the hypothesis should hold is, in realistic conditions, a good strategy, although it can fail systematically [@klayman1987].

**Against.** It erases what it didn't ask about. The gorilla experiment is small, with students and toy data, and it points where experience points.

**This lesson's way out.** State the hypothesis **and its strongest rival** in the same sentence: "my bet is definition; the rival is loading time, and one question separates them". Then ask for the whole sample, and not only the revenue rows. That is how turnover showed up.
:::

## The commonest mistake is stopping at the first cause that fits
Medicine has studied wrong diagnosis more carefully than any other field. Mark Graber, Nancy Franklin and Ruthanna Gordon analysed a hundred cases of error in internal medicine. The single most common cause was **premature closure**: no longer considering alternatives once a first diagnosis has been reached. Lack of knowledge was uncommon [@graber2005]. We read the abstract. The cases were chosen because they went wrong, in medicine, and the step to dashboards is ours.

Jatobá was written to provoke this stumble. Finding two formulas for revenue is so satisfying that you want to finish there. Go back to the exercise in the first pass: "exchanges" had **a single formula** and disagreed all the same, 310 against 290. There was a second cause all along, in plain sight.

A ten-second test against premature closure: **"does my cause explain the size of the difference, or only the fact that there is one?"**. The "Line by line" section does that sum.

## A house that is right 95% of the time quarrels almost every quarter
How many wrong numbers does it take for someone to say they trust nothing? Fewer than you might think. Suppose each of the board's metrics appears on two dashboards and the two versions agree in 95% of meetings. There are five metrics. If the failures are independent, the chance of a whole meeting without a quarrel is

$$ 0.95^5 \approx 77\% $$

Almost one meeting in four will have a disagreement on the table. Over a year of monthly meetings, the chance of no quarrel at all is $0.95^{60}$, close to 5%.

| Agreement of each metric | Meeting without a quarrel | Year without a quarrel |
|---|---|---|
| 90% | 59% | 0.2% |
| 95% | 77% | 4.6% |
| 99% | 95% | 55% |

A board that says "I trust nothing" may be looking at an operation that is almost always right. Both perceptions are honest. The team counts numbers; the board counts **meetings**. Independence is a simplification: in real life, one late load brings down several metrics on the same day, which gathers the quarrels into fewer meetings, and worse ones.

## Using isn't the same as trusting
On Jatobá's sheet, 140 openings look like 140 votes of confidence. Melanie Tory and colleagues interviewed 20 people about working with dashboards; 13 were users and 7 did analysis for others. When the dashboard fell short, the commonest way out was to take the data from it and into a spreadsheet. Some dashboards had been built on purpose for nothing else [@tory2021, p. 10]. One participant in Sultanum's study sums up the other side: she trusts because she has no choice [@sultanum2024, p. 2].

So ask about what comes **after** the opening: "when you open this dashboard, what do you do next?". If the answer is "I export it and redo it", the opening is a symptom.

## "Apologise and move on" depends on what broke
Someone will have to talk to the board about the two numbers. Peter Kim and colleagues ran two experiments on repairing trust. When the lapse was one of **competence**, apologising worked better. When it was one of **integrity**, denying blame worked better [@kim2004]. We read the abstract.

Don't read that as permission to deny. Read it as a warning: the first sentence about the mistake decides which of the two drawers it falls into. "We had two sums under one name and didn't tell you" is a lapse of competence, and it can be repaired. "The dashboards are right, you read them wrongly" invites the room to move the case to the other drawer.

# rodar
## Four questions, and the board's favourite tells you nothing
Quitéria has four suspects and a few minutes. Which question should come first? It can be worked out. The numbers below are invented and stand for her guess before hearing anything: definition 40%, timing 25%, source 20%, scope 15%.

For each question, she estimates the chance of hearing "yes" if the cause were each of the four. "Does the difference disappear when I compare a month that has already closed?" would be yes nearly always for timing, and hardly ever for the others. The program measures how much doubt is left after the answer. The unit is the **bit**: 2 bits is the doubt between four equally likely causes; zero is certainty.

```python rodar
from itertools import combinations
from math import log2

GUESS = {"definition": 0.40, "timing": 0.25, "source": 0.20, "scope": 0.15}
# chance of hearing "yes" if this is the cause (in order)
CHECKS = {
    "different tools?": (0.75, 0.75, 0.75, 0.75),
    "gone in a closed month?": (0.05, 0.90, 0.10, 0.05),
    "different formulas?": (0.95, 0.10, 0.10, 0.20),
    "one order alone agrees?": (0.10, 0.80, 0.20, 0.90),
}


def doubt(weights):
    total = sum(weights)
    return -sum(p / total * log2(p / total) for p in weights if p)


def left_over(names):
    # average doubt after the answers, in bits
    groups = [list(GUESS.values())]
    for name in names:
        new = []
        for g in groups:
            yes = [p * s for p, s in zip(g, CHECKS[name])]
            new += [yes, [p - s for p, s in zip(g, yes)]]
        groups = new
    return sum(sum(g) * doubt(g) for g in groups)


print(f"before asking: {left_over([]):.2f} bits")
for name in CHECKS:
    print(f"{name:25} {left_over([name]):.2f}")
pair = min(combinations(CHECKS, 2), key=left_over)
print("best pair:", " + ".join(pair), f"{left_over(pair):.2f}")

weights = [
    p * s * t
    for p, s, t in zip(
        GUESS.values(),
        CHECKS["different formulas?"],
        [1 - x for x in CHECKS["gone in a closed month?"]],
    )
]
for cause, p in zip(GUESS, weights):
    print(f"  {cause:10} {p / sum(weights):.0%}")
```

Read the first question. "Are the two dashboards in different tools?" is Anselmo's question. It leaves **exactly** the same doubt as before. The answer would be yes in three cases out of four, whatever the cause. It is a question about the scenery, and not about the problem.

"Are the written formulas different?" is the one that cuts most on its own. Together with "is it gone in a closed month?", the doubt falls by almost half. If the formulas differ and the difference doesn't disappear in a closed month, definition goes from 40% to 88%.

::: teorema A question with the same chance of yes under every cause teaches nothing
If $P(\text{yes} \mid C_i) = s$ for every cause $C_i$, then the chance of each cause after the answer is the same as before.
:::

::: demonstracao
By Bayes' rule, $P(C_i \mid \text{yes}) = \dfrac{P(C_i)\, s}{\sum_j P(C_j)\, s}$. The $s$ comes out of the sum and cancels, and the sum of the chances is 1. What is left is $P(C_i)$. For the answer "no", replace $s$ with $1 - s$: the same holds, as long as $s$ is neither 0 nor 1.
:::

Out loud, nobody talks in bits. The spoken version is: "I'll keep that information, but it would be the same under any of my hypotheses. May I ask one that separates them?".

::: limite Where the numbers came from
The guesses are Quitéria's, and another person would give others. What survives the change is the **structure**: a question that gets the same answer in every case is worth zero for any guess. Change the table in the program and see when the order of the other three turns round.
:::

## Two samples, because there are two fears
A hundred and eighty dashboards, a small team. Quitéria asks for a sample, and the next question from whoever is conducting the case is often: "of how many?". The answer depends on what she is afraid of missing.

Dashboard use tends to be very uneven. The program assumes a strong and familiar unevenness: the second dashboard has half the openings of the first, the third a third, and so on. Then it does another sum, for the opposite fear: a rare and dangerous dashboard, hidden among those hardly anyone opens.

```python rodar
from math import comb

DASHBOARDS = 180


def share(top):
    # very uneven use: dashboard n gets 1/n of the first
    weight = [1 / n for n in range(1, DASHBOARDS + 1)]
    return sum(weight[:top]) / sum(weight)


def finds(drawn, rare, total):
    # chance that the draw brings at least one rare one
    return 1 - comb(total - rare, drawn) / comb(total, drawn)


for top in (5, 10, 20, 40):
    print(f"{top:3} most opened: {share(top):.0%} of openings")
print()
for rare in (2, 5, 10):
    print(f"{rare:2} rare among the other 160:", f"drawing 20 finds one {finds(20, rare, 160):.0%}")
```

The 20 most opened cover 62% of openings. Doubling to 40 adds only 12 points. For the quarrel the board saw, 20 are enough.

For the rare one, the 20 most opened are useless, because it isn't there. A draw of 20 from the other 160 finds at least one 24% of the time, when there are two. That is little. **Rare and serious isn't something you look for by drawing lots.** You look for it by asking: "does any of these numbers go to an outside body, to a bank or into somebody's pay?". Three phone calls are worth more than a hundred opened dashboards.

The spoken answer joins the two: "I look at the twenty most opened to find the quarrel, I draw twenty of the others to gauge what I'm not seeing, and I ask three areas about outside obligations". The unevenness in the program is assumed. Replace it with the real count, if the company has one, and remember that access counters are wrong too: [aula:vaidade] shows how.

## The next day: the postage pays somebody's bonus
On the first pass, the case ended with five numbers to define. That looks like the end of the hard part. It was the end of the technical part.

The next morning, Gislene rings Quitéria. "If revenue goes without postage, nine of my 40 shops miss this year's target. The target was written with postage in it. There are managers counting on that money for their children's school fees." She hadn't mentioned it in the meeting. She thought it would look like self-interest. And it is: self-interest, legitimate, and other people's.

```svg alt="Three people in the room, with what each one left unsaid; outside the room, Dirce, Olavo and nine shop managers" legenda="Compare the two frames. Everything that changes the decision is written under or beside the names, and it only came out outside the meeting."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="20" y="16" width="360" height="96" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="38" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">In the room</text><text x="80" y="70" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Anselmo</text><text x="80" y="94" font-size="15" text-anchor="middle" fill="#a9b7c6">signed a letter</text><text x="200" y="70" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Gislene</text><text x="200" y="94" font-size="15" text-anchor="middle" fill="#a9b7c6">the bonus</text><text x="320" y="70" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Quitéria</text><text x="320" y="94" font-size="15" text-anchor="middle" fill="#a9b7c6">answers</text><rect x="20" y="128" width="360" height="150" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="150" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Outside the room</text><text x="130" y="182" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Dirce</text><text x="144" y="182" font-size="15" text-anchor="start" fill="#a9b7c6">sends the number to the bank</text><text x="130" y="218" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Olavo</text><text x="144" y="218" font-size="15" text-anchor="start" fill="#a9b7c6">built 61 dashboards at night</text><text x="130" y="254" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">9 managers</text><text x="144" y="254" font-size="15" text-anchor="start" fill="#a9b7c6">are counting on the bonus</text></svg>
```

There are more people in this story than there were in the room.

- **Gislene** is defending the managers. What she says is "the new rule is confusing". What she fears is breaking a promise she wasn't the one to change.
- **Dirce**, from finance, sends revenue **without** postage to the bank every month, under contract. If the name changes meaning, she will have to explain that to the people who lent the money.
- **Olavo**, from the southern shops, built 61 of the 180 dashboards on his own, at night, because the central team's queue took two months. Nobody has told him that his dashboards are "on the list".
- **Anselmo** has already signed a letter of intent with a supplier. Nobody asked, and he only mentioned it in the corridor. Without the purchase, he has to explain why he signed.

Nobody here is hiding a crime. Each person knows a part the others didn't ask about.

**Three ways out, and the price of each.**

| Way out | What it gains | What it costs |
|---|---|---|
| One revenue only, without postage, now | Clarity the next day, and a satisfied board | Nine shops lose a bonus because of a word |
| One revenue only, from next year | Nobody loses this year | Eight more months of meetings with two numbers and no explanation |
| Two names: *sales revenue* and *revenue with postage*, each with an owner; the word "revenue" alone leaves the screens | The bonus honours what was written, the bank gets what it always got, and the quarrel ends | Anselmo wanted a single number, and will see two |

Quitéria proposes the third. Dirce answers for sales revenue. Gislene answers for revenue with postage. Until December, the bonus follows the sum on which it was promised. Next year's target will be written with the number's full name.

**The price turned up at once.** Anselmo asked whether that wasn't "giving in to the shops". Quitéria replied: "it is keeping the company's word. It was the board that wrote the target with postage". The room went quiet, and the sentence cost her a little goodwill. She knew it would.

To Olavo, she went alone. She took one question: "of your 61, which would you save?". He chose 14, and three were among the best in the chain. Arriving with the list of cuts would have saved an hour and lost those three.

### Why repairing the technology doesn't end the resistance
Lynne Markus studied a new financial system in a large chemical company. Before it, accountants in the divisions kept their own records and sent summaries to head office. With the system, everything went into a single database, and head office could look inside each division's results whenever it liked [@markus1980, p. 12-14]. One division went on keeping the old books in parallel, with twice the recording work, for **two years**. Whenever there was a difference, it said its book was right and the system was wrong. It stopped when someone took the books away [@markus1980, p. 15].

The complaints were technical: slowness, downtime, difficult codes. They were true. The company repaired almost everything. A year later, the resistance was still there [@markus1980, p. 30]. The author's explanation is loss of power: people who used to decide what to show were now being seen. And she draws from it a prediction that is useful for the case: resistance is stronger when the one who gains is **a peer**, and weaker when it is someone higher in the hierarchy [@markus1980, p. 10].

These are two cases in a 1980 study, and the author herself says that such cases suggest, and don't prove [@markus1980, p. 25]. For the interview, take one sentence: "I would ask who becomes visible under the new definition, and talk to that person before the meeting".

::: exercicio Write what Quitéria says to Gislene
Gislene has told you about the nine shops. Answer in up to five sentences, on the phone, before you have spoken to Anselmo.
:::
::: solucao
One version: "Thank you for telling me; it changes the design. I won't promise the outcome, because the decision isn't mine alone. What I take with me today is that the target was written with postage, and that changing the word halfway through the year changes the deal. May I say it came from you, or would you rather I said 'from the shops'? Could you send me the target as it was written, with the date?"

**Marking, from 0 to 5.** Thanks without promising (1). Separates what she decides from what she doesn't (1). Takes up the argument about the promise, and not about "the poor manager" (1). Asks how to cite the source (1). Asks for the document (1). Anyone who answers "a definition is a definition" loses a mark: right on the technique, and it closes the only door through which this information came.
:::

## A way out for someone who signed too soon
That leaves Anselmo. He signed the letter of intent, and Quitéria's conclusion leaves his signature in mid-air. If she presents "the tool wasn't the problem" in front of his peers, she will be right, and he will have to choose between the truth and his own word. At that point, many people defend their word.

His interest is legitimate. Three tools cost three licences, three training courses and three passwords. He saw waste and acted. He got the order wrong.

| What Quitéria can do | What it gains | What it costs |
|---|---|---|
| Present the result to everyone at the same time | Transparency, and no suspicion of a prior deal | Anselmo finds out in front of the others |
| Go to him first, alone, with the sheet | He can change his position without an audience | Someone may say she "fixed it" with him |
| Say nothing about the letter and let the contract die | Avoids the conversation | The supplier calls in March, and the surprise is hers |

She chooses the second, with a limit stated aloud: "I came first so that you wouldn't be caught by surprise, and not to change the result. The sheet that goes to the meeting is this one". She also brings an honest job for the letter: the five definitions become the supplier's **acceptance test**. If the tool shows the same sales revenue on two dashboards, with the formula written once, the purchase has a reason. If it doesn't, Anselmo has a technical reason not to sign the rest.

The price is one more morning and some possible gossip. The rule that separates courtesy from a backroom deal is short: **bring the news forward, never negotiate it**. If he asked her to take the postage row off the sheet, the answer would be no, and the private conversation would have served to hear that early. Talking to the supplier is a matter for [aula:negociar].

## The same scene, one chair up
If the post is for a **principal**, you are expected to find the two words, see the bonus and propose the two names. If it is for a **director**, the case changes its question, even with the same brief.

| The brief says | The principal hears | The director hears |
|---|---|---|
| "Saw two revenue figures in the same meeting" | What sums are these? | What have we already decided with the wrong one? Who did we send the number to? |
| "180 dashboards in three tools" | Where is the quarrel? | Why were 61 of them made at night? What does the central queue say about what I funded? |
| "Trusts nothing" | What is the complaint's address? | What did the board do the last time someone brought a bad number? |
| "Buy one good one" | Which revenue would it show? | Who signed a letter without telling me, and what rule allowed it? |

**One step up.** The two-month queue created Olavo's dashboards. The target written with a vague word created the quarrel over postage. Both were decided at the top, by busy people, on ordinary days. A director who leaves this meeting ordering everyone to "standardise the dashboards" repairs what the shops did. One who asks "which of my targets depends on a word we never defined?" repairs what she did herself.

# linhas
## The difference has a size, and the cause has to explain all of it
Lines 1 and 2 of the sheet say that one dashboard adds the postage and the other doesn't. The numbers in the meeting were 1,240 and 1,180. The difference is 60. If the only cause is postage, the postage for that period **has to be 60**.

It is the question almost nobody asks aloud, and it changes the case. Suppose someone rings finance and hears: the postage was 52.

| Part | Value |
|---|---|
| Revenue on the sales dashboard | 1,240 |
| Postage for the period | − 52 |
| What the known cause explains so far | 1,188 |
| Revenue in the board summary | 1,180 |
| **Unexplained** | **8** |

There are 8 left. It may be a matter of timing: orders cancelled in the afternoon leave one dashboard and haven't yet left the other. Postage explains 87% of the difference, and stopping there would leave a second cause alive. It would be back in three months, with the board convinced that "defining didn't work".

Keep the sentence for the interview: **"my hypothesis predicts a number; if the number doesn't come, there is another cause"**. The values 52 and 8 are this lesson's, invented like the rest of the case.

## Whose is the postage? Accounting already had the question
Gislene says the postage came into the till. Dirce says it belongs to the carrier. It looks like a matter of taste, and the Brazilian revenue standard, equivalent to the international IFRS 15, offers a better question than either sentence.

When another company takes part in the supply, the standard tells you to decide whether the seller is **principal** or **agent** for each good or service promised. A principal controls the service before it reaches the customer. An agent only arranges for someone else to supply it, and then its revenue is the fee or commission [@cpc47, items B34 to B36]. One of the signs of being principal is primary responsibility for fulfilling what was promised [@cpc47, item B37]. The same company may be principal for the book and agent for the postage.

Translated to Jatobá: **if the parcel is lost, who does the customer go to, and who pays?** If it is the bookshop, Gislene's argument gains strength. If it is the carrier, Dirce's does. The case you heard doesn't carry that information, and asking for it shows that you know where the answer lives.

Two cautions. The accounting decision belongs to accounting and audit, and not to whoever designs dashboards. And it doesn't end the conversation: even if postage counts as revenue in the accounts, the shop manager may need sales without postage to decide on the window display. The standard settles **one** of the uses of the word.

## A change of rule, a new estimate or an error? Each has a different past
Someone will ask what happens to the numbers from January to June. Again, accounting thought of this first. The standard on the subject separates three things that, on a dashboard, tend to share the name "adjustment" [@cpc23, items 5, 14, 15 and 32 to 34].

| What happened | In the accounting standard | On Jatobá's dashboard |
|---|---|---|
| **Change of rule** | Only if required, or if it gives more relevant information; in principle, applied as if it had always been in force | "Sales revenue" without postage: rebuild the series and show both until December |
| **Revised estimate** | Comes from new information; it isn't an error | June's forecast of exchanges went up: from now on, without touching what was said |
| **Error** | Information that already existed and wasn't used properly | The 8 from cancelled orders: correct the past and tell whoever received it |

The standard deals with financial statements. Applying it to dashboards is this lesson's analogy, and a useful one, because each row asks for a different **sentence** to the board. "We changed the rule" is a choice. "We learned more" is progress. "We were wrong" is an apology. Calling all three an adjustment spends the trust of the first two to hide the third.

In an interview, this fits in a short question: "when the number changes, are we going to say that the rule changed, that we learned more or that we were wrong?". Few people ask it. It matters most to someone hiring a director, because the director is the one who will say the sentence.

## Lines 3 to 5: counting formulas doesn't measure the confusion
Turnover has three formulas. Two have the same parts, with the division turned round. If one dashboard gives 4 and the other gives the inverse, 0.25, anyone finds it odd: nobody mistakes 4 for 0.25. A **large** disagreement gives itself away.

Now look at the exercise in the first pass. There, turnover appears as 4.1 on one dashboard and 3.2 on the other. Those two aren't inverses of each other: the inverse of 4.1 is 0.24. So the versions in dispute there are those that divide sales **by different things**, stock and purchases. They are alike enough to pass for equal and different enough to change an order.

The dangerous disagreement is the **middling** one: 5%, 10%, 20%. Too small to look like a fault, too large to ignore. On the sheet, it deserves a column of its own.

## Line 6: a single formula doesn't acquit anyone
"Exchanges" has one formula and 70 openings. On a first reading, it is out of the quarrel. Quitéria's sheet doesn't say at what time each dashboard receives its data, nor from which system, nor which shops are included. What is missing is exactly the columns for the other three causes.

Here is the sheet she should have asked for. The new columns are filled in for three rows, with fictional values.

| Column | Sales today | Board summary | Exchanges |
|---|---|---|---|
| Name on screen | Revenue | Revenue | Exchanges |
| Formula, in words | Sales plus postage | Sales without postage | Orders exchanged |
| Data up to what time | 12 noon today | 11 pm yesterday | 12 noon today |
| From which system | Online shop and tills | Finance | Online shop |
| Who is included | All 40 shops and the site | All 40 shops and the site | **The site only** |
| Goes outside, or into pay? | Managers' bonus | Bank, every month | No |
| What people do after opening | Restock | Monthly meeting | Export and redo |
| Who answers for it | Nobody | Dirce | Nobody |

Eight questions, five minutes per dashboard. Twenty dashboards make less than two hours of conversation. The two rows in the middle, "outside or into pay" and "what people do after", are hardly ever in any inventory. They are the ones that find Dirce, the managers and the spreadsheet.

## What you say in ninety seconds, for a principal's post
The times are approximate. The order matters more.

1. *(address, 10 s)* "Before talking about the 180, I want the meeting where the numbers disagreed: what they were, from which dashboards, and what was left undecided."
2. *(hypothesis and rival, 15 s)* "My bet is that one word has two sums. The rival is loading time. If the difference disappears in a closed month, I'm wrong."
3. *(cheap evidence, 20 s)* "I ask for the sheet on the twenty most opened: formula, time, system, who is included. I draw twenty more. And I ask three areas whether any number goes outside or into someone's pay."
4. *(proposal, 20 s)* "If it is definition, I choose five numbers with the board, each with a full name and a person who answers for it. The rest goes without the mark, and I say so before anyone finds out."
5. *(people, 15 s)* "Before the meeting, I talk to whoever loses. Changing 'revenue' may change a bonus."
6. *(stopping, 10 s)* "In 90 days I count the disagreements. If they haven't halved, my hypothesis was wrong, and the tool comes back to the table."

## Twelve minutes of conversation, and what each line does
The extract is fictional. Whoever is conducting the case plays Anselmo.

- **Anselmo:** "Nobody trusts the dashboards. What do you do?"
- **You:** "May I hear about the last time? What were the numbers?" *(Asks for the address. Didn't correct the "nobody".)*
- **Anselmo:** "Revenue. 1,240 and 1,180. But that is an example, the problem is general."
- **You:** "It may be general. I use this one to find the type of problem, and then I test whether it holds for the others. Which decision stalled?" *(Accepts his view and shows how to check it.)*
- **Anselmo:** "The marketing budget. Look, I've worked with an excellent tool before."
- **You:** "I'll note the name. It comes in if the cause lies on the way between today's three. Do you know whether the two dashboards use the same sum?" *(States the condition under which he wins.)*
- **Anselmo:** "I've no idea. That is your side."
- **You:** "Then it is the first thing I find out, today. My guess is that there are two sums. If they are the same, I look at the time each one closes." *(Hypothesis and rival, with a deadline.)*
- **Anselmo:** "And if that is all it is, why has nobody solved it?"
- **You:** "Because someone loses when one of the sums goes. Who has a target based on revenue?" *(The question that opens the political part.)*
- **Anselmo**, after a pause: "The shop managers."
- **You:** "I want to talk to whoever represents them before proposing any name. Can that be tomorrow?"

Count the questions: six, in twelve minutes. Five ask for a **fact**. None asks him to agree. Anselmo's pause is worth more than any answer: he has now seen the bonus.

A frequent mistake at that point is explaining to Anselmo why he is wrong about the tool. You would win the argument and lose the only person with the authority to choose the revenue.

## The same answer, for a director's post
1. *(harm, 20 s)* "First, which decisions we made in the last twelve months with that number, and who outside received it. If we sent something wrong, we correct it ourselves, before they ask."
2. *(decision, 20 s)* "The choice between the two revenues is mine, with the areas, and not the data team's. I bring the two people who answer for them, with the effect on the bonus and on the bank contract already worked out."
3. *(money, 20 s)* "I suspend the purchase for 90 days and talk to the supplier myself. I ask what the hurry would cost and what the wait costs. Then I decide with a number."
4. *(a cause of mine, 20 s)* "I look at the central team's queue. If a shop waits two months, it will build dashboards at night, and more rules only hide that."
5. *(accountability, 10 s)* "At the next meeting I open with the list of what still disagrees. The person presenting it is me."

```svg alt="Four rows compare the principal and the director: cause and consequence; whoever loses and whoever got the number; five names and target, purchase, fix; the definition and the rule she made" legenda="Read row by row. The brief is the same; what changes is what each chair has the power, and the duty, to answer for."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="100" y="28" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Principal</text><text x="298" y="28" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">Director</text><text x="200" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">Looks for</text><rect x="10" y="62" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="62" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">the cause</text><text x="296" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">the consequence</text><text x="200" y="118" font-size="15" text-anchor="middle" fill="#a9b7c6">Listens to</text><rect x="10" y="124" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="124" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">whoever loses</text><text x="296" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">whoever got the number</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#a9b7c6">Decides</text><rect x="10" y="186" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="186" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">five names</text><text x="296" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">target, purchase, fix</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Places the fault in</text><rect x="10" y="248" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="248" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">the definition</text><text x="296" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">the rule she made</text></svg>
```

Both answers get the same problem right. The first shows that you **find the cause**. The second shows that you **take on the consequence**. Answering as a principal for a director's post sounds competent and small. The opposite fails too: talking only about accountability for a principal's post looks like running away from the sheet.

## What to say when you don't know
A case has gaps on purpose. These are working phrases, ready to adapt. What lies behind them is in [aula:naosei].

| What they ask | Weak answer | Answer that holds |
|---|---|---|
| "How many dashboards should a company this size have?" | "About 30." | "I don't know of a serious benchmark. I'd rather count how many have an owner and how many were opened in the last year." |
| "Does this tool have a metrics layer?" | "Yes, of course." | "I haven't worked with this version. What I would test is whether the same formula, written once, comes out the same on two dashboards." |
| "And if it is the source?" | "Then it's for engineering." | "Then my proposal changes: I choose the source of each field and reconcile. The definition comes later." |
| "What does the disagreement cost?" | "Millions." | "I don't know yet. I would start with a postponed decision and ask what the delay cost." |
| "Will the director accept two numbers?" | "Yes, if I explain it well." | "Perhaps not. I bring the reason, which is the bonus already promised, and the date from which there will be only one, if the board wants that." |

## Six blows that change the case
Whoever conducts the case often swaps a piece halfway through. The exercise is to say what changes and what stays.

1. **"The tool has already been bought."** The cause stays. The order changes: the five metrics are the first to go into the new tool, already named. The migration becomes the deadline for the definition.
2. **"You have 15 days, not 90."** Revenue stays, alone. The other four go. Say which meeting will have the right number.
3. **"There is no access log."** The criterion stays. The source changes: ask the areas which three screens they would open on a bad Monday, and accept the bias of whoever answers.
4. **"The two areas won't give way."** The two-names rule stays. Who decides changes: take the choice to whoever is above both, with what each one loses.
5. **"One of the numbers has been published."** Everything changes. An outside correction goes first, with legal and finance. The tidying up waits.
6. **"It is my area that is wrong."** The person conducting may say this to see your reaction. Say thank you, ask for what you would ask of anyone, and carry on.

## The 90 days, with who carries what
"In 90 days" sounds like a promise. Whoever is conducting may ask you to open the box. One version, for Quitéria's team of four:

| Weeks | What is ready | Who has to give up time | What may go wrong |
|---|---|---|---|
| 1 and 2 | The sheet on the forty dashboards; the three phone calls | Areas, two hours each | Nobody answers; Anselmo asks in his own name |
| 3 | The five numbers, chosen with the board | Board, one hour | The list becomes twelve; cut by the decision each one moves |
| 4 to 6 | Name, formula and owner for the two revenues | Dirce and Gislene | The bonus comes back; bring the sum ready |
| 7 to 10 | The other four; a dated mark on the dashboards that use them | Olavo, one day a week, agreed with his manager | Olavo becomes free labour |
| 11 and 12 | A recount of disagreements, with the same ruler as at the start | Quitéria's team | The ruler changed along the way; keep the original sheet |
| 13 | A decision on the tool, with facts | Board | The supplier's hurry |

The fourth row hides a political choice. Asking Olavo to "help" either recognises his work or takes it, depending on what comes with it: time set aside, his name on the record and a seat at the meeting. Without all three, he goes back to building dashboards at night, and with more reason.

# quebre
## The chemical company's story, seen up close
The first pass broke the case with a hurried clear-out. There is another way to break it, slower and more common: settling the definition on paper and leaving the people outside. Markus's case lets you see that in slow motion.

| When | What happened | What the company understood |
|---|---|---|
| January 1975 | The system goes into the largest division | It has begun |
| October 1975 | An accountant writes that, apart from the extra detail, the system has not helped | There are technical problems; a group is set up |
| By the end of 1975 | All the large divisions are using it | Adopted |
| August 1977 | The same accountant writes again: his opinion hasn't changed | The attitude of someone who won't cooperate |
| December 1977 | A second group, now with people from the divisions | Let's improve the image and the technology |
| March 1978 | Repairs done; the group is disbanded before concluding whether the system should be replaced | Solved |
| Early 1979 | The system is accepted for the official accounts and refused as a management tool | |

The dates and facts are in [@markus1980, p. 14-15, 30-33]. The third column is our reading.

Inside that story is a detail that could have come from Jatobá. The accountants kept a system of their own for profit by product. One person explained to the researcher that the two numbers ought to reconcile and never did, and so "the necessary adjustments" had to be made [@markus1980, p. 32]. The second number wasn't stubbornness. It was the only sum that answered that person's question.

**Take one diagnostic question from here.** When someone keeps a parallel dashboard, ask: "what does this one answer that the official one doesn't?". If there is an answer, the parallel one is a requirement written by someone who needed it. If there isn't, it may be protection, and the conversation is about what the person fears.

The lesson has a limit. Markus chose two cases with visible resistance. Companies where the new definition went in without a sound don't become a study of power.

## A clinical score in which "yes" depends on who programmed it
The second breakage shows the cost of leaving the definition in words alone. The British government commissioned Ben Goldacre and Jessica Morley to review the use of health data. One of the examples is a score that doctors use to estimate the risk of stroke. High blood pressure adds a point. And what is "high blood pressure" in the records? Does a diagnosis from twenty years ago count? Some programs say yes if there are two high readings at any time of life [@goldacre2022, p. 189].

The review doesn't say which answer is right. It says that experts may reasonably disagree, and that the fault lies in each place deciding alone, without saying so. Official care criteria described numerator and denominator in running text, and each local analyst translated them in his or her own way for a local dashboard [@goldacre2022, p. 189]. One interviewee spoke of how often they had written a query that didn't match someone else's query on the same data [@goldacre2022, p. 188].

The proposed remedy is to communicate the definition **in code, and not in conversation**. The review itself notes why that is frightening: in conversation, the ambiguity is left for someone else to resolve; in code, the choice has an author [@goldacre2022, p. 190]. It is the same reason the Jatobá meeting preferred to talk about the tool. Talking about the tool doesn't require anyone to sign.

The problem also exists between whole departments. The United Kingdom's audit office found **more than 20 ways** of identifying people and businesses across ten departments and agencies, with no standard format for name, address or date of birth [@nao2019, p. 10]. Anyone who thinks 180 dashboards is rock bottom can breathe again.

## The mark that ages and lies
The first pass proposes a mark for the dashboards that use the agreed formula. It is a good idea, and it has support: in the ranking exercise by Sultanum and colleagues, a stamp of approval came among the first four choices of nine of the ten people who use dashboards [@sultanum2024, p. 4]. It is cheap, visible and speaks the language of people in a hurry.

It also breaks in three ways.

- **A mark with no date.** The formula changes in August. The mark is from March. The screen still says "checked".
- **A mark that becomes a gatekeeper.** The team that stamps takes three weeks. The shops go back to building dashboards at night, now knowing that they are clandestine.
- **A mark that only grows.** The Airbnb engineers describe what happened in the first version of their system: metrics and dimensions were created and never removed, until they formed what they called a metrics swamp [@minerva2022, slides 14 and 22]. The remedy for the confusion produced its own.

An honest mark has four fields: who checked it, when, against which version of the formula, and until when it holds. The fourth is the one missing from nearly all of them.

## When investigating is a way of not deciding
This lesson's aim on the map is to investigate before proposing a tool. Taken literally, that shelters an elegant escape. Six weeks of diagnosis, a 70-page presentation, and the next board meeting with two numbers again.

Three signs that the investigation has gone on too long:

1. **The next answer doesn't change the proposal.** If definition, timing and source would all lead to the same five metrics with an owner, stop asking.
2. **The team investigates what it knows how to investigate.** Counting dashboards is comfortable. Asking about the bonus isn't.
3. **Nobody said when it ends.** "Two weeks, twenty dashboards, three phone calls" is an investigation. "A survey" is a place to hide.

And there are cases where the tool comes first, without guilt:

- **The contract is running out.** If the licence ends in 60 days, choose now, with the five definitions as the first load.
- **Security is missing.** If one of the three tools leaves people's data open, getting out of it is urgent, and not cosmetic.
- **The rules don't fit.** If none of the three lets you write the formula once and use it on several dashboards, the definition will have nowhere to live.

Saying this before anyone asks earns marks. It shows that "don't buy now" was a conclusion, and not a reflex.

## Who loses when the definition wins
A good definition makes losers, and they are usually outside the meeting.

- **Those paid by the old sum**: the managers of the nine shops.
- **Whoever had the only number**: people came to Olavo every week. With the official dashboard, they stop.
- **Whoever explained the difference**: the analyst who spent two days a month building the bridge between the two numbers. It was invisible work and, for her, it was the job.
- **Those who read the long series**: the new definition cuts the chart into two pieces. Anyone who promised "10% growth on last year" has lost last year.
- **Those who are counted**: if "active customer" comes to require a purchase within 90 days, people who buy a book once a year vanish from the count and, later, from the promotions.

None of these losses is a reason to keep two revenues under one name. All of them are a reason to say, **beforehand**, who loses and what will be done. Definitions decide about people; [aula:glossario] shows this with two unemployment rates for the same city.

## Five answers that look good
| Answer | Why it pleases | What is missing |
|---|---|---|
| "I'd set up a data governance committee" | Sounds mature | Which number changes before the next meeting? |
| "I'd make a complete inventory" | Sounds thorough | Treats 140 openings the same as 2 |
| "The problem is cultural" | Sounds deep | Culture has no address and no deadline |
| "I'd introduce a semantic layer" | Sounds current | Who chooses what it will say? |
| "I'd get everyone together to align" | Sounds kind | Gislene wouldn't mention the bonus in that meeting |

The last row deserves attention. An open meeting is good for **deciding** and bad for **finding out**. What changes the case, the bonus and the signed letter, came out on the phone and in the corridor.

# agora
## Exercises, from reading to proof

::: exercicio 1. Give the address
Each sentence was said in a meeting. Say which of the four complaints it is, and write the next question. (a) "I don't even open that any more." (b) "Bia's number always comes out higher." (c) "By the time the report arrives, the week is over." (d) "It says 12% conversion. Conversion of what?"
:::
::: solucao
(a) It could be any of them: it is the last link in the chain. Question: "when did you last open it, and what went wrong?". (b) Two numbers that disagree, with a person's name in the middle. Question: "higher than which, in what month?". The sentence may also carry distrust of Bia, which is why the question is about the number. (c) Access. Question: "on which day would you need it, to decide what?". (d) A number with no explanation. Question: "what would you do differently if it were 12% of visitors or 12% of baskets?".

**Marking, from 0 to 5.** Classifies them (1 per sentence, up to 3). The question asks for a fact, and not an opinion (1). Accuses nobody in (b) (1).
:::

::: exercicio 2. The remainder that won't close
One dashboard shows 840 exchanged orders; the other, 795. Someone explains: "the first includes exchanges made in the shops". The tills report 31 shop exchanges in the period. How much does the explanation cover? What do you ask next?
:::
::: solucao
The difference is 45. The explanation covers 31, or 69%. There are 14 left. Good questions: "at what time did each dashboard close?" and "an exchange that turned into a refund counts in which?". A poor answer is "it is nearly explained". The 14 may be the sum of +20 and −6, and a small remainder can hide two large causes with opposite signs.
:::

::: exercicio 3. The sample for your fear
A chain has 120 dashboards. You are afraid that some send data to a public body with a wrong formula. You suppose there are 3. Drawing 15, what is the chance of finding at least one? Is it worth drawing?
:::
::: solucao
The chance of finding none is $\binom{117}{15}/\binom{120}{15} = \dfrac{105 \cdot 104 \cdot 103}{120 \cdot 119 \cdot 118} \approx 0.668$. The chance of finding one is 33%. Two draws in every three would come back clean, and you would say "I found nothing" in all sincerity. It isn't worth it. Ask legal and finance which numbers leave the company: they know, because they sign.
:::

::: exercicio 4. When two questions are worth less than one
In the four-causes program, invent a question that is informative on its own and that, asked after "are the formulas different?", adds nothing. Explain why that happens.
:::
::: solucao
Any question whose answer is already contained in the first will do: "is there a document that shows two formulas?". If $B$ is always equal to $A$, then, once the answer to $A$ is known, the answer to $B$ has probability 1 or 0 under every cause that is left. By the proof in the "Watch it unfold" section, a question with the same chance under every cause changes nothing.

In the room, the mistake shows up as insistence: three questions in a row about formulas, because the first one worked. After a "yes", change cause.
:::

::: exercicio 5. The sentence of the correction
March's revenue was presented to the board as 1,240. Under the new rule, it is 1,180. Write the note of up to four sentences that opens the next meeting.
:::
::: solucao
"In March we showed 1,240, which adds the postage. From today, *sales revenue* means without postage, and March stands at 1,180; the other number continues under the name *revenue with postage*. There are still 8 unexplained, and we will bring the answer on the 14th. No sale has disappeared: what changed is what the name includes."

**Marking, from 0 to 5.** Gives both numbers (1). Says what changes and from when (1). Owns "we showed", without blaming a dashboard or a person (1). States what is still unknown, with a date (2). Loses a mark for writing "methodological adjustment": the expression exists so that nobody will ask.
:::

::: exercicio 6. Give the mark
Assess this answer from a candidate for principal, using the rubric below: *"I would interview the areas, make a data dictionary, choose a single tool with a semantic layer and train everybody. In six months trust would be back."*
:::

| Criterion | 1 | 3 | 5 |
|---|---|---|---|
| Address | Talks about the 180 | Asks for examples | Asks for the two numbers, the date and the stalled decision |
| Cause | One only, or none | One, with a test | Two rivals and the question that separates them |
| Evidence | "Interviews" | A sample | A sample, with its size tied to the fear |
| People | Absent | Mentions the areas | Says who loses and talks to that person first |
| Stopping | None | A deadline | A deadline, a measure and what would change your mind |

::: solucao
Address 1, cause 1, evidence 1, people 2 (training isn't listening), stopping 2 (there is a deadline and no measure). Total 7 out of 25. Everything she proposes may be good in some company. Nothing depends on what was said in this one. A question that would help her: "what would you do by Friday?". The rubric is this lesson's; the one that serves for any case is in [aula:cases30].
:::

## A qualifying case: the laundry's kilos
::: exercicio 7. The case
Alvorada Industrial Laundry, fictional, washes linen for hotels and hospitals. It has 74 dashboards in two tools. In the July meeting, three departments showed **June's kilos**: Operations, 412 tonnes; Sales, 356; Finance, 371. The president said: "we don't even know how much we wash". He wants to hire a consultancy for "a single dashboard, with AI".

You have 40 minutes to prepare and have been given these facts:

- Operations weighs what **goes into the machines**. Stained linen comes back and is washed again. In June, 22 tonnes were rewashed.
- Dirty linen arrives damp. Between collection and delivery, June lost 34 tonnes of water and dirt.
- Sales counts what is **delivered clean and dry**.
- Finance counts what was **billed**. Hotels pay by clean weight. The hospital contracts, which are older, charge by **dirty** weight.
- The washing team's bonus is per kilo that goes into the machine.
- Last week, a large hospital asked for an explanation of its bill.
- The supervisor, Neide, told a colleague that stains have increased since the detergent was changed, in May. Nobody recorded it.
- There is a rewashing dashboard. It had four openings in three months, all of them Neide's.

Write, in up to two pages: (1) the bridge between the three numbers; (2) what you say to the president in one minute; (3) which names you propose, and who answers for them; (4) who loses and what you do about it; (5) what you can't know; (6) how your answer would change if the post were for director of operations.
:::
::: solucao A defensible answer, with comments
**(1) The bridge.** Take away the rewashing: $412 - 22 = 390$. Those are the dirty kilos that arrived, counted once. Take away the water and dirt: $390 - 34 = 356$. It is the Sales number, exactly. Finance billed 371, that is, 15 more than the clean weight. Those 15 are the part of the 34 tonnes of water and dirt that sits in the hospital contracts, charged by dirty weight. The three numbers agree **with no remainder**. None is wrong.

```svg alt="Four bars: 412 into the machines, 390 without rewashing, 356 delivered clean, 371 billed" legenda="The dashed stretch is what has left the sum. Each step has a reason, and no kilo is left unexplained."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Into the machines</text><text x="380" y="30" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">412</text><rect x="20" y="38" width="340.0" height="26" rx="4" fill="#6aaeff"/><text x="20" y="92" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">without rewashing</text><text x="380" y="92" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">− 22</text><rect x="20" y="100" width="321.84466019417476" height="26" rx="4" fill="#a9b7c6"/><rect x="341.84466019417476" y="100" width="18.155339805825243" height="26" rx="2" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="20" y="154" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Delivered clean</text><text x="380" y="154" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">− 34 = 356</text><rect x="20" y="162" width="293.7864077669903" height="26" rx="4" fill="#34d399"/><rect x="313.7864077669903" y="162" width="28.058252427184467" height="26" rx="2" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><text x="20" y="216" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Billed</text><text x="380" y="216" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">+ 15 = 371</text><rect x="20" y="224" width="306.1650485436893" height="26" rx="4" fill="#facc15"/><rect x="326.1650485436893" y="224" width="15.679611650485437" height="26" rx="2" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><text x="200" y="284" font-size="15" text-anchor="middle" fill="#a9b7c6">tonnes in June; fictional case</text></svg>
```

**(2) To the president.** "All three numbers are right and answer different questions: how much the machines worked, how much we delivered and how much we billed. The whole difference is explained by three things: 22 of rewashing, 34 of water and dirt, and the hospitals' old rule. What worries me is the first. Rewashing 22 in 390 is almost 6% rework, and today's bonus pays for it. Before a single dashboard, I would deal with that and answer the hospital."

**(3) The names.** *Kilos processed* (Operations), *kilos delivered* (Sales), *kilos billed* (Finance). The word "kilos" alone leaves the screens. And a fourth, which nobody asked for: *kilos rewashed*, with Neide as the owner, if she wants it and if the job allows.

**(4) Who loses.** The washing team, if the bonus moves to kilos delivered without rewashing: their pay falls because of a detergent they didn't choose. Proposal: keep the amount until the end of the quarter and change the basis once the cause of the stains has been looked into. Sales may lose a comfortable conversation with the hospitals. Neide loses protection if her name appears without warning: ask before quoting her.

**(5) What I don't know.** Whether the detergent caused the stains: there is a date that coincides and a sentence heard second-hand. Whether 22 of rewashing is high for the industry. Whether the hospital is complaining about dirty weight or something else. Whether June is a typical month. I ask for the rewashing series since January, which the dashboard with four openings should have.

**(6) As a director.** The first sentence becomes another: "we charge hospitals for water, under an old contract, and one of them has noticed". That is a decision about price, relationship and perhaps contract, to be dealt with alongside legal this week. The second is about my own house: "I pay a bonus for linen washed twice". The single dashboard drops to third.

**Marking criteria.** *Excellent:* closes the bridge with no remainder; says that no number is wrong; sees that the bonus pays for rework; protects Neide; marks the detergent as a suspicion; turns the consultancy down for now, with a reason. *Good:* closes the bridge and names the three. *Insufficient:* picks the "right" number; proposes a single dashboard with AI; or states that the detergent is to blame. It is also defensible to accept the consultancy, if its first job is the rewashing, and not the dashboard.
:::

## A small piece of research that fits in a term
**Question.** Does showing the **explained** difference (the bridge) restore more trust than showing a single number, already corrected?

**Method.** Ninety people who use dashboards at work, drawn into three groups. All of them see two revenue numbers that disagree. Then the first group sees one number only, with a mark. The second sees both, with full names. The third sees the bridge in parts, with a small declared remainder. After that, everyone makes three decisions based on the number.

**Measure.** Use of the number in the decision, time spent checking, and stated trust before and after.

**Threats.** Laboratory trust forms in minutes, and a board's in years. Thirty per group only reveal large differences. The declared remainder may be read as honesty or as incompetence, and that is the interesting part: record the reasons in writing. In this search, we did not find a study that made this comparison with company dashboards.

## For Monday
1. Choose **one** disagreement that someone mentioned in the last month. Write down number, place, date and stalled decision.
2. Ask at what time each side closes. It is the ten-second question that ends most quarrels.
3. Work out how much the known cause explains. Write down the remainder.
4. Ask whoever keeps the parallel dashboard what it answers that the official one doesn't.
5. Ask finance and personnel: "does any bonus, contract or outside report use this number?".
6. Only then propose a name.

Don't use this script when there is a suspicion of fraud or of a number altered on purpose. There, warning the parties spoils the inquiry, and the way is the integrity channel or the auditors.

# lembrar
## What is firm, what is argued over and what is the lesson's own
**Firm, within what was studied.** Values that disagree between sources are a common origin of distrust, and it develops into disuse [@strong1997]. Repairing the technology did not remove the resistance in Markus's two cases [@markus1980]. Most of the public dashboards assessed in the pandemic didn't say who they were for [@ivankovic2021].

**Under discussion.** Whether stating a hypothesis early helps or blinds [@yanai2020; @felin2021]. When unifying data is worth it [@goodhue1992]. How much of the improvement seen after an integrated dashboard comes from the tool and how much from the conversation it forced people to have.

**The lesson's own.** The table of the four complaints, the four causes, the guesses in the program, the two names for revenue, the ninety-second answers and the rubrics. They are good working tools and have not been tested in an experiment.

**How far we read.** Of the 19 works in this lesson, five were read only in abstract: Baer and colleagues, Goodhue and colleagues, Graber and colleagues, Kim and colleagues, Klayman and Ha. The link between each of them and dashboards is ours.

## The underlying debate: one number or several?
There is an ideal company in which each word has a single value. It is a handsome idea, and the laundry shows its limit: processed, delivered and billed are three facts. Merging them would erase the rewashing.

Samir Passi and Steven Jackson spent six months inside a company's data team and saw something similar with predictive models. Trust in the result didn't come from the measurement alone. It was built in conversation, with the numbers read differently by those who made them and those who used them [@passi2018, p. 9-13]. The business side wanted to understand **how** the number came about. A score alone wasn't enough.

This lesson's position is a middle way with a rule: **one name per sum, and one sum per name**. There can be three numbers. There can't be one word for all three.

## Open questions
- **How long does a bad name last?** Strong and colleagues show how it forms. What remains to be measured is how long a repaired dashboard takes to be used again. Data: access logs before and after announced corrections. Threat: those who stopped opening it may have changed jobs.
- **Does the mark help, or does it lull?** People say they prefer it [@sultanum2024]. If it lowers the reader's attention, the rare error travels further. An experiment with errors planted in dashboards with and without a mark would answer.
- **What happens to those who lost the definition?** Studies follow the system. Following people, like Gislene and Olavo, would take years and permission.

## What would make this lesson change its advice
If a study compared similar companies and showed that changing the tool first **brings forward** the definitions, because it forces the choice, the order here would be reversed. It is possible. A migration has a deadline, and deadlines produce decisions. For now, we have accounts from both sides.

## One step up
A principal takes away from the meeting a list of words to define. A director takes a more awkward list: the targets, contracts and speeches that have already used those words. Distrust of dashboards hardly ever began with the dashboards. It began on the day someone, in a hurry, promised a bonus on "revenue", and nobody asked which.

## Sentences to take with you
- "What were the two numbers, and which decision stalled?"
- "My hypothesis predicts a size. If it doesn't come, there is another cause."
- "That information would be the same under any of my hypotheses."
- "What does this dashboard answer that the official one doesn't?"
- "Who loses with the new name, and who is going to tell that person?"
- "If the disagreements haven't halved in 90 days, I was wrong."
