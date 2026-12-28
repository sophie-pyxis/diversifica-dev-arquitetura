# ideia
## A weight is a rate of exchange
On the first pass, the weight was called an opinion. The word is right and leaves a question open: an opinion about what? Almost everyone answers "about how important the criterion is". That answer produces most of the mistakes in this lesson.

Write the music school's sum in letters. Room $a$ has a score $v_i(a)$ on criterion $i$, and $w_i$ is the weight of that criterion:

$$ V(a) = \sum_{i=1}^{n} w_i\, v_i(a), \qquad w_i \ge 0, \quad \sum_{i=1}^{n} w_i = 1 $$

Now ask how much the school accepts losing on one criterion in order to gain on another without changing the final score. If the access score rises by 1 point and the price score falls by $x$ points, the total stays the same when $w_{\text{access}} = w_{\text{price}}\, x$. So $x = w_{\text{access}} / w_{\text{price}}$. **The ratio between two weights is a price**: it says how many points of one criterion buy one point of the other.

With the group's weights, 30, 35 and 35, one point of access is worth $35/30 \approx 1.17$ points of price. That sentence can be debated. "Access is 35% important" cannot, because nobody knows what it commits them to.

::: definicao Weight, in this lesson
The number that says how much **one unit of the scale** of one criterion is worth against one unit of the scale of another. It depends on the scale used for each criterion. If the scale changes, the weight has to change with it in order to say the same thing.
:::

The definition follows multi-attribute value theory, where a weight works as a scaling factor. The British government's manual on multi-criteria analysis puts the same caution in everyday language: the weight reflects the gap between the worst and the best option and how much that gap matters. So a criterion everybody calls very important, such as safety, may receive a low weight when all the options are equally safe [@dodgson2009, p. 63].

## Two families use the word weight and mean different things
The British manual credits the practical breakthrough to the 1976 book by Ralph Keeney and Howard Raiffa. They gave decision makers three pieces: a performance table, a way of checking whether the criteria are independent, and a way of estimating the parameters of the sum [@dodgson2009, p. 25]. This is the family of the **compensatory sum**, the one in this lesson. In it, a point gained on one side pays for a point lost on the other.

There is a second family, born largely in France, with methods such as ELECTRE. Instead of adding, it compares options two at a time and asks whether enough criteria support the claim that one is at least as good as the other. Vincent Mousseau, of Paris-Dauphine University, sums up the consequence: a weight value has no meaning until the rule that will use it has been stated [@mousseau1995, p. 4]. In the sum, the weight is a scaling factor. In ELECTRE, it looks like a number of votes and may come with a **veto** that no majority can overturn [@mousseau1995, p. 2].

| Question | Weighted sum | Comparison with votes and veto |
|---|---|---|
| What is the weight? | A rate of exchange between scales | The criterion's strength in the vote |
| Does changing the scale change the weight? | Yes, it has to | In principle, no |
| Does a very high score make up for a very low one? | Yes, always | It can be blocked by a veto |
| Is there always a complete ranking? | Yes | No; two options may stay incomparable |
| When does it suit the case? | Small losses that can be paid for | Losses the group refuses to sell |

The two families are not fighting over the same ground. The sum works when the exchange is acceptable. The filter from the first pass, "a room without access does not compete", is a way of bringing the good part of the veto into the sum.

Mousseau also separates two positions on what the group is doing when it gives a weight. For the **descriptive** one, the true weight already exists in the person's head and the method discovers it. For the **constructive** one, preferences are not ready-made, and the work of weighting helps to form them; the number is a working hypothesis accepted by the group [@mousseau1995, p. 4-5]. The difference shows when somebody changes their mind halfway through the meeting. On the first reading, there was a measurement error. On the second, the meeting did its job. At the music school, Sílvia came down from 50% to a span of 25% to 35% after checking the budget. This lesson reads her change from the second position.

::: exemplo The three rooms under the voting rule
Use the same weights, 30, 35 and 35, as votes. Centre against Station: Centre wins on price, with 30 votes; Station wins on sound and access, with 70. The rule says that one room is at least as good as another if it gathers 60 votes or more and there is no veto. The veto agreed by the group is "4 points less on access". Station passes the test against Centre. Centre does not pass against Station.

Now Gallery, with 10, 10 and 0. Against Station, it wins on price and sound, with 65 votes. It would pass. The veto stops it, because it loses by 8 points on access. And Station has only 35 votes against it. The two are **incomparable**. The answer looks like a dodge and is a piece of information: these criteria do not say which is better, and the conflict has to be settled by a person, not by the arithmetic.

The sum gave 6.8 to 6.5 for the same pair and hid the conflict inside three tenths of a point.
:::

## The sum holds only when one taste does not depend on another
Before the weights there is a condition that hardly any spreadsheet checks. The British manual phrases it as a question: can you score all the options on one criterion **without knowing** their scores on the others? If the answer is yes for every criterion, the sum is appropriate. If it is no, the sum may rank them wrongly [@dodgson2009, p. 36]. The technical name is **mutual preferential independence**.

Notice what the condition does not require. Two criteria can move together in the world and still be independent in preference. Cars with smart interiors tend to cost more, and yet almost everyone prefers a better interior and a lower price, each judged on its own [@dodgson2009, p. 65].

::: exemplo Where the sum breaks at the music school
Suppose there is a new criterion, "piano on site", and another, "room soundproofed for playing at night". With a piano, the soundproofed room is worth a lot, because the choir can rehearse at nine in the evening. Without one, it is worth little. The score for soundproofing depends on knowing whether there is a piano. The taste for one criterion changes with the other, and no pair of fixed weights reproduces that.

There are two ways out, the same ones the manual suggests: merge the two into a single criterion, "rehearse at night", or set a minimum for one of them and leave the other in the sum.
:::

::: demonstracao No weights reproduce the preference in the example
Give 1 to "has it" and 0 to "does not have it". Call the weights of piano and soundproofing $p$ and $s$, and let a third criterion, price, have weight $q$. Suppose that, with a piano, the group accepts losing 3 points of price to have the soundproofed room, and that, without one, it would not give up even 1.

With a piano: $p + s - 3q > p$, so $s > 3q$. Without a piano: $s - q < 0$, so $s < q$. Since $q \ge 0$, the two inequalities cannot hold together. No choice of weights will do.
:::

The condition also exposes double counting. If, in order to score "comfort", you feel the urge to look at the score for "access", the two criteria partly measure the same thing. The British manual uses that very signal [@dodgson2009, p. 38].

## Weight, score, minimum and tie-break are four decisions
Spreadsheets put everything in the same table, and the conversations get tangled. Each piece has a different owner and a different test.

| Piece | Question | Who answers it well | How to challenge it |
|---|---|---|---|
| Score | How does this room do on this criterion? | Whoever visited, measured or uses it | By visiting or measuring again |
| Weight | How much is it worth exchanging one criterion for another? | Whoever answers for the decision and whoever lives with it | By showing the exchange the number commits you to |
| Minimum | What is not for sale at any price? | The law, safety, the people who use it | By showing the rule or the person left out |
| Tie-break | What do we do when the sum does not decide? | The group, before seeing the scores | By agreeing the rule early |

Ready-made methods, such as WSJF, RICE and the impact and effort matrix, also contain weights, only fixed and hidden inside the formula. They have lessons of their own: [aula:wsjf], [aula:rice] and [aula:impactoesforco]. Choosing between methods is the subject of [aula:metodosprio]. The case here is the most open one: the group chooses both the criteria and the weights.

## Putting things on one scale is already an act
There is a reading that comes from sociology. Wendy Espeland and Mitchell Stevens call the comparison of different things by a common measure **commensuration**, and treat it as a social process and a mode of power [@espeland1998]. Rent, echo and ramp are not born comparable. Somebody made them comparable by opening the spreadsheet.

That does not condemn the spreadsheet. Deciding without one also compares, only in silence. The difference is that the spreadsheet leaves the comparison in view and so allows somebody to refuse it. The inference is this lesson's own: the right to say "this does not go into the sum" is part of the method, and not a fault in the person taking part.

# imagine
## What the three visits show and what they hide
**Where the story is right.** The three people saw the same rooms and brought back different truths. The disagreement lives in the exchange, and not in the facts. That is why the meeting on the first pass keeps the scores, which nobody disputes, apart from the weights, which everybody does.

**Where it misleads.** The scene suggests that each person carries one criterion: Sílvia is price, Murilo is sound, Davi is access. People do not work like that. Davi pays fees too, and Sílvia hears the echo as well. When the meeting turns each of them into the advocate of a criterion, the weight becomes the size of each advocate's victory. The way to undo that is to ask **each person** for the complete set of weights.

**What it hides.** The wheelchair appears as one of three viewpoints, level with the rent. For Davi, the door decides whether he gets in. For the other two, it is a score. The spreadsheet gives both things the same shape, and the difference comes back only when somebody puts it back, with a minimum. The part on the sum that forgives shows what happens when nobody does.

# preveja
## The range shrinks and the weight stays where it was
Theory makes an exact prediction. If all the rooms left on the list cost nearly the same, the weight of price ought to fall, because the difference at stake has become small. People hardly make that adjustment.

Rüdiger von Nitzsch and Martin Weber tested this in 1993. Participants did not correct their weights enough when the range of values changed, and the error was greater with the method that asks about importance directly [@vonnitzsch1993]. To measure the size of the failure, the literature uses an index of range sensitivity: 1 means perfect correction and 0 means none. In Jamie Monat's review, the indices from a 1995 study by Gregory Fischer came out like this: 0.12 when the question is "how important is it?"; 0.62 with the swing method, which you will see further on; and between 0.63 and 0.78 when an explicit exchange is requested [@monat2009].

| How the question is put | Index (ideal: 1) | What the person seems to be answering |
|---|---|---|
| How important is this criterion? | 0.12 | A general value, good for any list |
| Which swing would you make first, from worst to best? | 0.62 | A value for this list, corrected part of the way |
| How much of one would you give for so much of the other? | 0.63 to 0.78 | A concrete exchange |

Monat draws from this a recommendation that goes against most manuals. Since people think in terms of importance and resist correcting it, change the scale: use a **global** one, with an excellent and a terrible level set by the decision maker's experience, and not by the list of the day [@monat2009]. With 42 students and staff at an American university, in a choice of car, 6 people ranked a worse car above a better one when using swings and a local scale, and none did so with importance and a global scale. The case was built on purpose to expose the local scale, and the author says so. It is proof that the mistake can happen, and not of how often it does.

The music school uses a global scale: scores 0 and 10 for price were agreed by the group and do not depend on the three rooms. Keep that in mind, because it changes the turning point.

## Splitting a criterion in two increases its weight
Martin Weber, Franz Eisenführ and Detlof von Winterfeldt asked for weights for objectives described in more or in less detail. The more detailed parts received significantly higher weights, with several techniques [@weber1988]. The name is **splitting bias**.

The review by Mika Marttunen, Valerie Belton and Judit Lienert records that the five experiments on splitting that it found all detected the effect, and that it appeared even when participants had been warned to avoid it [@marttunen2018, p. 7].

See what that does to the soothing phrase "let us use equal weights and be done with it".

::: exemplo Equal weights, two forms, two winners
With price, sound and access, and a third each, Station beats Centre by 6.67 to 6.00. Somebody proposes splitting price into "rent" and "service charge". Suppose the scores on both rows are the same as those for price. Now there are four criteria, at 25% each:

Centre: $(9 + 9 + 5 + 4)/4 = 6.75$. Station: $(4 + 4 + 8 + 8)/4 = 6.00$.

Centre has moved ahead. Nobody touched a score, and everybody still says that the weights are equal. Whoever designed the form decided.
:::

The first pass recommends comparing with equal weights, and the recommendation is still good. The missing half is: **equal between which rows?** Compare using equal weights between the main objectives, and check that none of them has been sliced more finely than the others.

## The word becomes a number, and the number changes the winner
Many spreadsheets ask for "poor, fair, good, excellent" and store 1, 2, 3 and 4. The choice of those numbers looks innocent. The labels state the **order**: excellent is better than good. They do not say that the gap between good and excellent equals the gap between poor and fair, and the sum assumes exactly that.

::: exemplo Two codes, two winners
Proposal X is good on both criteria. Proposal Y is excellent on one and poor on the other. Equal weights.

With 1, 2, 3 and 4: X adds up to $3 + 3 = 6$, and Y to $4 + 1 = 5$. X wins.

With 1, 2, 4 and 8, a code that respects the same order: X adds up to $4 + 4 = 8$, and Y to $8 + 1 = 9$. Y wins.
:::

Neither code is wrong, because the label does not report the distance. The way out is the same as in the earlier section on the scale: anchor each level in something you can see. "Excellent: uses everything without help. Good: uses everything, with help at the door. Fair: uses the room and not the toilet." With the description in front of it, the group can say whether the step from fair to good is worth as much as the step from good to excellent. If it is not, the numbers change.

## The laboratory finds a bias that the field did not
Another common prediction says that people, out of laziness or insecurity, hand out similar weights. This is the **equalising bias**. The evidence disagrees, and the disagreement teaches something.

| Study | Who | What it found |
|---|---|---|
| Rezaei, Arab and Mehregan | 146 students, choice of transport | The bias appears, with different strength across five methods, and falls when the criteria are organised in levels [@rezaei2021] |
| Marttunen, Belton and Lienert | 61 real applications in environment and energy | No evidence of the bias [@marttunen2018, p. 34-35] |

Marttunen and colleagues went looking in the cases that most invited equality, those with economy, society and environment at the top. In 12 such cases, only 5 of the 55 sets of weights had a lowest weight above three quarters of the highest [@marttunen2018, p. 30]. The explanation they offer is plausible: people with no stake in the decision spread weights evenly, and students answering an exercise tend to have little stake. They also warn that published applications are a small sample, chosen for the quality of their records.

Both findings may be true. The practical warning is for the meeting where people were summoned and do not know why. Nearly equal weights there may be tiredness, and not balance.

## Changing the method changes the weight and does not always change the choice
Mari Pöyhönen and Raimo Hämäläinen, in Helsinki, had 407 people weight their own criteria for three real or possible jobs, each using five methods. The weights varied with the method. Even so, the option in first place was the same across all five for 281 people, or 69% [@poyhonen1997, p. 8].

Read the number from both sides. In seven cases out of ten, the argument about the method was unnecessary. In three out of ten, the name of the method decided the job. The sample is made of internet volunteers from the 1990s, mostly male students, with only three options. What goes to the meeting is a test, and not a percentage: weight it in two ways and see whether first place holds.

# rodar
## Each room is a line, and the winner is the top edge
What Davi did by trying weights one at a time has a general form. Call the weight of price $w$. The rest, $1-w$, is split equally between sound and access. Each room's final score becomes a straight line in $w$:

$$ \begin{aligned} \text{Centre}(w) &= 9w + 4.5(1-w) = 4.5 + 4.5w \\ \text{Station}(w) &= 4w + 8(1-w) = 8 - 4w \\ \text{Market}(w) &= 6w + 5.5(1-w) = 5.5 + 0.5w \end{aligned} $$

```svg alt="Three lines plotted against the weight on price. Station falls, Centre rises and the two cross at 41%. Market always stays below one of the others" legenda="Each line is a room. For any weight, look at the highest line: that room wins. The yellow trace follows the top edge, which changes hands once. Market never reaches it."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><path d="M50 40V250H372" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 88L178 147L360 52" fill="none" stroke="#facc15" stroke-width="11" stroke-opacity=".35" stroke-linejoin="round"/><path d="M50 88L360 232" stroke="#34d399" stroke-width="3.5"/><path d="M50 214L360 52" stroke="#6aaeff" stroke-width="3.5"/><path d="M50 178L360 160" stroke="#c084fc" stroke-width="3" stroke-dasharray="8 5"/><path d="M178 147V250" stroke="#facc15" stroke-width="2" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50 88L178 147L360 52"/></circle><text x="62" y="76" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Station</text><text x="296" y="62" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">Centre</text><text x="366" y="146" font-size="15" fill="#c084fc" text-anchor="end" font-weight="700">Market</text><text x="177.647" y="290" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">turning point: 41%</text><text x="50" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="360" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">weight on price</text><text x="50" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">score</text></svg>
```

The winner, for each weight, is the highest line. The turning point is where two lines cross on the top edge: $4.5 + 4.5w = 8 - 4w$, which gives $w = 3.5/8.5 = 7/17 \approx 0.412$. This is the "near 41%" of the first pass, now with an exact address.

::: teorema Whoever loses first place does not get it back
When one weight moves in a straight line, with the scores and the proportions among the others kept fixed, the set of weights at which an option wins is an interval.
:::

::: demonstracao
Option $a$ wins at $w$ when $V_a(w) \ge V_b(w)$ for every other option $b$. Each $V_a - V_b$ is a function of the form $c + dw$. The set where $c + dw \ge 0$ is a half-line, the whole line or nothing. The option wins on the intersection of those sets, one for each $b$. An intersection of half-lines is an interval, possibly empty.
:::

The consequence saves work. If Station wins at 20% and at 35%, it wins everywhere in between, and the group does not need to test 27%. If it loses at 45%, it does not come back at 60%. **Test the two ends of the span the group accepts: they answer for the middle.**

## The turning point has a formula
For any two options, set aside the criterion you want to move. Let $p$ be the score on it and $r$ the average of the other scores, with the weights they carry among themselves. The final score is $w\,p + (1-w)\,r$. Setting the two options equal:

$$ w^{*} = \frac{r_b - r_a}{(p_a - p_b) + (r_b - r_a)} $$

With $a$ = Centre and $b$ = Station: $p_a - p_b = 9 - 4 = 5$ and $r_b - r_a = 8 - 4.5 = 3.5$. That gives $3.5/8.5$, the same number.

The formula shows where robustness lives. The turning point is far away when the advantage on one side is large compared with that on the other. If the two advantages are equal, the turning point falls at 50%, whatever their size. So it is the **distance** to the turning point that measures how firm the choice is as regards the weight, and not the final score: 6.40 against 6.30 looks like a tie because the 40% weight is a little over 1 point from the turn.

Triantaphyllou and Sánchez, cited in the lesson, studied this question for several methods, with imprecise weights and scores. The idea of looking for the **smallest change that swaps the winner** comes from that line of work.

## All the weights at once
Moving price alone keeps sound and access tied to each other. To look at every possible weight, draw a triangle. Each corner is one criterion at 100%. Each point inside is a combination that adds up to 100%.

```svg alt="Triangle with one corner for each criterion. A piece near the price corner belongs to Centre; the rest belongs to Station. The group’s weights fall inside Station’s area" legenda="Each point is one combination of weights; near a corner, that criterion dominates. Colour and name show who wins. Market does not appear, because it has no area at all."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><polygon points="106,200 50,290 350,290 283,183" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><polygon points="200,50 106,200 283,183" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="34" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">price only</text><text x="56" y="316" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">sound only</text><text x="344" y="316" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">access only</text><text x="200" y="130" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">Centre</text><text x="200" y="152" font-size="16" fill="#e6edf3" text-anchor="middle">34.7%</text><text x="200" y="254" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Station</text><text x="200" y="276" font-size="16" fill="#e6edf3" text-anchor="middle">65.3%</text><circle cx="200" cy="218" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><path d="M208 213L312 150" stroke="#facc15" stroke-width="1.5"/><text x="394" y="142" font-size="15" fill="#facc15" text-anchor="end">group’s weights</text></svg>
```

Centre wins when $9p + 5s + 4a > 4p + 8s + 8a$, that is, when $5p > 3s + 4a$. On the edge between price and sound, the turn is at $p = 3/8$. On the edge between price and access, at $p = 4/9$. Centre's region is a small triangle in the price corner, with sides $5/8$ and $5/9$ as long as those of the large one. The area is the product: $25/72 \approx 34.7\%$. Station keeps the other 65.3%.

The program checks the sum by another route: it goes through every combination of whole-number weights, 1 point at a time.

```python rodar
from fractions import Fraction as F

rooms = {"Centre": (9, 5, 4), "Station": (4, 8, 8), "Market": (6, 6, 5)}


def score(room, weights):
    return sum(p * n for p, n in zip(weights, rooms[room]))


def sweep(step):
    wins = dict.fromkeys([*rooms, "tie"], 0)
    for p in range(step + 1):
        for s in range(step + 1 - p):
            weights = (p, s, step - p - s)
            scores = {x: score(x, weights) for x in rooms}
            top = max(scores.values())
            who = [x for x in rooms if scores[x] == top]
            wins[who[0] if len(who) == 1 else "tie"] += 1
    return wins


count = sweep(100)
total = sum(count.values())
print("weight combinations:", total)
for who, n in count.items():
    print(f"{who:8} {n:5}  {100 * n / total:5.1f}%")

turn = F(8 - F(9, 2), (9 - 4) + (8 - F(9, 2)))
print("turning point, sound = access:", turn, round(float(turn), 4))
```

Market wins in none of the 5,151 combinations. The first pass said that it does not win with the weights tested. Now a stronger claim is possible.

::: demonstracao Market does not win with any weights
Take the average of Centre and Station: price $(9+4)/2 = 6.5$; sound $(5+8)/2 = 6.5$; access $(4+8)/2 = 6$. Market has 6, 6 and 5. It loses on all three. For any weights, then, Market's score is below the average of the other two scores. If it is below the average, it is below at least one of them. So it is never first.
:::

The argument helps to clear long lists without discussing weights: an option beaten on everything by a **mixture** of others can go. Take care with the reason it goes. It cannot be the best **by this sum**. If Centre and Station are let tomorrow, Market is the choice again. Keep the file.

The idea of exploring the space of weights instead of fixing one point has a method and a name. Risto Lahdelma and Pekka Salminen proposed an analysis for group decisions in which nobody has to declare weights: the method describes which valuations make each option the preferred one [@lahdelma2001]. Instead of "Station won", the report says "whoever sees the world this way chooses Station; whoever sees it that way chooses Centre".

::: limite 65% of the area is not a 65% chance
The area of the triangle treats all weights as equally plausible. Nobody in the group argues for price at 0% or at 98%. The number says how wide the region supporting each room is, and nothing about the probability that the choice is a good one. To use the area as an argument, first cut the triangle down to the span people accept. In the school's case, with price between 20% and 35% and sound and access equal, Station has the whole span.
:::

## The scores tremble too
The first pass moved the weights and kept the scores still. Whoever visited the room at three in the afternoon heard a different echo from the one at seven. Suppose each of the nine scores may be off by 1 point, up or down, or be right, with the three possibilities counting the same. That makes $3^9 = 19{,}683$ scenarios, and the computer goes through them all.

```python rodar
from itertools import product

rooms = {"Centre": (9, 5, 4), "Station": (4, 8, 8), "Market": (6, 6, 5)}


def first_place(weights):
    tables = {}
    for room, scores in rooms.items():
        counts = {}
        for error in product((-1, 0, 1), repeat=3):
            n = [a + b for a, b in zip(scores, error)]
            t = sum(p * x for p, x in zip(weights, n))
            counts[t] = counts.get(t, 0) + 1
        tables[room] = counts
    wins = dict.fromkeys(rooms, 0)
    for (c, i), (e, j), (m, k) in product(*(f.items() for f in tables.values())):
        if e > max(c, m):
            wins["Station"] += i * j * k
        elif c > max(e, m):
            wins["Centre"] += i * j * k
        elif m > max(c, e):
            wins["Market"] += i * j * k
    return wins


for weights in ((30, 35, 35), (40, 30, 30), (50, 25, 25)):
    v = first_place(weights)
    v["tie"] = 27**3 - sum(v.values())
    print(weights, {s: f"{100 * n / 27**3:.1f}%" for s, n in v.items()})
```

With the group's weights, Station stays first in 87% of the scenarios. With 40% on price, in under half. The 40% weight seemed to choose Station, and what it did was leave the choice to the luck of one visit. Notice Market as well: with the exact scores it never wins; with scores that tremble, it wins in 3% to 6% of cases. The proof above holds for the scores as written, and not for the world.

The 1-point tremble is this lesson's assumption. Measure your own: ask two people to score separately and use the difference between them.

::: experimento Try it with a decision that has already been made
Take a spreadsheet the team used to choose a supplier, a tool or a candidate project. (1) Find the turning point for each criterion, one at a time, with the formula. (2) Note the criterion whose turn is closest to the weight used. (3) Ask three people, without showing them the sum, what span they would accept for that criterion. If the turn falls inside the span, the decision depended on a number nobody discussed.
:::

# linhas
## The swing: a way to draw out weights without asking what is important
The swing method, or *swing weighting*, corrects part of the range error because it puts the range inside the question. The British manual records that most advocates of multi-criteria analysis use it [@dodgson2009, p. 63]. Here is the script, filled in for the school. The rents are invented: Centre £1,500 a month, Market £3,000, Station £4,000. The group agreed that £1,000 scores 10 and that every £500 more takes off 1 point.

1. **Build the worst possible room out of the worst values on the list.** Rent of £4,000, sound 5, access 4. It does not exist; it is a starting point.
2. **Ask: if you could improve one thing only, from the worst to the best on the list, which would come first?** Bringing the rent down from £4,000 to £1,500, taking sound from 5 to 8 or taking access from 4 to 8. The group chooses the rent. That swing gets 100.
3. **Compare the other swings with the first.** How much is taking access from 4 to 8 worth, if the rent is worth 100? The group says 93. Sound, from 5 to 8? 70.
4. **Write in silence before speaking.** Each person notes the number. Then everybody shows theirs at once, those at the extremes explain and the group talks. The manual describes this procedure and leaves the last word to whoever answers for the decision [@dodgson2009, p. 64].
5. **Translate to the global scale.** Divide each swing by the distance it covered: rent $100/5 = 20$; access $93/4 \approx 23.3$; sound $70/3 \approx 23.3$. Normalised, that is 30%, 35% and 35%.

Those are the group's weights. Notice that the biggest swing was the rent and that the rent ended with the smallest weight. Both statements are true: it has the largest distance at stake and the lowest value per point.

```svg alt="Three vertical scales from 0 to 10. On price, the marked range runs from 4 to 9; on sound, from 5 to 8; on access, from 4 to 8" legenda="Each column is the whole scale, from 0 to 10. The coloured part is the gap between the worst and the best room. The swing measures that gap; the weight divides the swing by the points covered."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The biggest swing is not the biggest weight</text><rect x="48" y="66" width="44" height="160" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="48" y="82" width="44" height="80" fill="#6aaeff" fill-opacity=".75"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="3s" repeatCount="indefinite" path="M70 162V82"/></circle><text x="70" y="54" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">price</text><text x="97" y="88" font-size="15" fill="#a9b7c6" text-anchor="start">9</text><text x="97" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">4</text><text x="70" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">5 points</text><text x="70" y="274" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">swing: 100</text><text x="70" y="298" font-size="15" fill="#6aaeff" text-anchor="middle">20 per point</text><rect x="178" y="66" width="44" height="160" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="178" y="98" width="44" height="48" fill="#facc15" fill-opacity=".75"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="3s" repeatCount="indefinite" path="M200 146V98"/></circle><text x="200" y="54" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">sound</text><text x="227" y="104" font-size="15" fill="#a9b7c6" text-anchor="start">8</text><text x="227" y="151" font-size="15" fill="#a9b7c6" text-anchor="start">5</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">3 points</text><text x="200" y="274" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">swing: 70</text><text x="200" y="298" font-size="15" fill="#facc15" text-anchor="middle">23.3 per point</text><rect x="308" y="66" width="44" height="160" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="308" y="98" width="44" height="64" fill="#34d399" fill-opacity=".75"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="3s" repeatCount="indefinite" path="M330 162V98"/></circle><text x="330" y="54" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">access</text><text x="357" y="104" font-size="15" fill="#a9b7c6" text-anchor="start">8</text><text x="357" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">4</text><text x="330" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4 points</text><text x="330" y="274" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">swing: 93</text><text x="330" y="298" font-size="15" fill="#34d399" text-anchor="middle">23.3 per point</text></svg>
```

## Read the exchange in money before you sign
Now the weight can be put to the test. One point of price is worth £500 a month. One point of access is worth $35/30$ of a point of price, which is about £583 a month. The same goes for sound.

Moving from Centre to Station, the school gains 3 points of sound and 4 of access: 7 points, which the group values at $7 \times 583 \approx$ £4,083 a month. The rent rises by £2,500. That leaves £1,583 of slack. If Station cost up to £5,583, the group would still say it was worth it.

| Weight of price | One point of access is worth, per month | The 7 points are worth | Extra rent | Choice |
|---|---|---|---|---|
| 30% | £583 | £4,083 | £2,500 | Station |
| 40% | £375 | £2,625 | £2,500 | Station, by £125 |
| 50% | £250 | £1,750 | £2,500 | Centre |

The table changes the conversation with Sílvia. "Price has to be worth 50%" sounds like prudence. "Going from poor access to good access is worth no more than £1,000 a month", which is what the 50% says ($4 \times 250$), is a sentence she can accept or refuse with a clear head. **Never approve a weight without reading out the exchange it commits you to.** If the translation sounds absurd, the weight is wrong, however reasonable the percentage looks.

The translation has a limit. It assumes that every £500 hurts the same, from the first to the last. If the school has a budget of £4,200, going from £4,000 to £4,500 does not take off 1 point: it finishes the school. The maximum budget is a filter, as the first pass treated it by checking the funds before scoring.

## The same phrase, 50%, on two scales
Many spreadsheets score on the local scale: the best on the list gets 10, the worst gets 0, and the rest fall in between. See what happens to Sílvia's request.

| | Price | Sound | Access |
|---|---|---|---|
| Centre | 10 | 0 | 0 |
| Station | 0 | 10 | 10 |
| Market | 4 | 3.3 | 2.5 |

On that scale, Centre adds up to $10w$ and Station to $10(1-w)$. The turn is at **50%**, and not at 41%. The request "price has to be worth 50%" chooses Centre on one scale and gives a tie on the other. The rooms are the same, the people are the same and the phrase is the same.

To move from one scale to the other without changing the preference, multiply each weight by the range that the local scale stretched, and normalise. The ranges are 5 points on price, 3 on sound and 4 on access. The weights 30, 35 and 35 become 150, 105 and 140, that is, 38.0%, 26.6% and 35.4%. This is the sum that the people in the experiments of the part on predictions failed to do.

The rule for the minutes fits on one line: **write what counts as 0 and what counts as 10 next to the weight.** A weight without its scale cannot be checked by anyone who was not in the room.

## Why the group can agree on the room without agreeing on the weight
The meeting on the first pass ended with a rare sentence: "we do not agree on the weight, and we agree on the room". The British manual recommends exactly that path when consensus is missing: carry two or more sets of weights in parallel, because people can often agree on the option without agreeing on the weights [@dodgson2009, p. 65]. There is a short result behind it.

::: teorema If everyone chooses the same option, any average of the weights chooses it too
Let $w^1, \dots, w^m$ be the weights of $m$ people. If option $a$ beats $b$ under each of them, it beats $b$ under any weighted average $\bar{w} = \sum_k \lambda_k w^k$, where $\lambda_k \ge 0$ and $\sum_k \lambda_k = 1$.
:::

::: demonstracao
The difference $D(w) = \sum_i w_i\,(v_i(a) - v_i(b))$ is linear in the weights. So $D(\bar{w}) = \sum_k \lambda_k D(w^k)$. Each $D(w^k)$ is positive, and an average of positive numbers is positive.
:::

The opposite path misleads. When people do **not** choose the same option, the average of the weights may elect one that nobody put first.

::: exemplo The average nobody asked for
Two people, two criteria. X scores 10 and 0; Y scores 0 and 10; Z scores 6 and 6. Ana uses weights 90 and 10: X gets 9, Z gets 6, Y gets 1. Beto uses 10 and 90, and chooses Y. The average of the weights is 50 and 50: X and Y get 5, and Z gets 6. Z wins.

It may be excellent: Z is second for both, and nobody loses everything. It may be dreadful: if the problem called for choosing a direction, the average chose to have none. The mistake is to present Z as "what the group's weights showed" without saying that it was nobody's first choice.
:::

So publish the winners **per person** before the average. It adds three lines to the minutes. A group at the Federal University of Pernambuco, which works on public and industrial choices, went further: the FITradeoff method asks only what is still needed to eliminate options, accepts partial answers and stops when one is left [@almeida2023, p. 2-3]. Nobody has to declare 35%. They have to say between which values they are willing to exchange, and often that already decides.

## When each person pulls the weight to their own side
The average has another weakness: it rewards exaggeration. Suppose Sílvia truly wants 35% on price and that Murilo and Davi say 25%. The average is 28.3%, far from the turn. If Sílvia prefers Centre and knows the sum, she can write a larger number. To bring the average to 41.2%, she would have to declare $3 \times 41.2 - 50 \approx 73.6$%. With three people that looks absurd and would draw attention. If she makes a pact with a colleague, 57 and 42 will do. Those numbers draw less attention, and the minutes record "average of the group's weights".

The **median**, the value in the middle, removes that reward.

::: teorema Exaggerating does not pull the median to your side
With an odd number of people and a single weight under discussion, someone who wants a value above the median cannot raise it by declaring even more.
:::

::: demonstracao
The median is the value with half of the other answers on each side. Whoever is already above it stays above when declaring a larger number. The order of the answers around the middle does not change, and the median stays the same. The only change that person can cause is to declare a value below the median, which would push it to the side opposite to the one they want. The same holds, reversed, for whoever is below.
:::

The result has clear limits. It covers one person at a time and one weight at a time. A coordinated majority still rules, as it does in any vote. And, with several weights, the median of each may give a set that does not add up to 100% and that nobody chose. For small groups, the cheapest defence is still the one in the script: write in silence, show at the same time and ask those at the extremes for their reason.

## What Brazilian law does with weights
In the public sector, the weight is a written rule. Brazil's procurement law, Lei 14.133 of 2021, calls the award that weighs the two scores **técnica e preço**, technical quality and price. The wording used here is that of the Chamber of Deputies' page, read on 28 December 2026. Three provisions matter to this lesson.

- Article 36 requires objective factors set out in the call for tenders, and a preliminary technical study showing that quality above the minimum is relevant. The weight of the technical proposal is capped at 70% [@lei14133, art. 36].
- Article 37, paragraph 2, deals with certain intellectual services above a value updated by decree. If the award is by technical quality and price, the proportion is 70% for the technical side [@lei14133, art. 37].
- Scores for qualitative items come from a panel of at least three members [@lei14133, art. 37].

The technical score remains the fragile part. Ana Beatriz Franzero, in a specialisation monograph at the Federal University of Minas Gerais, read 33 decisions of the Tribunal de Contas da União, the federal audit court, from 1993 to 2024. She concludes that the law lists what may receive points and says almost nothing about how to award them, and that the court filled the gap with guidelines, case by case [@franzero2025, p. 5]. The legal problem is the one in this lesson: a checked weight on top of a score without a scale checks nothing.

Translate a 70/30 with this lesson's method before accepting it. Suppose the price score falls by 10 points for every R\$ 100,000. Each technical point is worth $70/30 \approx 2.33$ points of price, or about R\$ 23,000. Would the panel pay that for one more certificate on the team? The question is in the spirit of what the audit court demands: weighting factors have to be justified in the file, to show that they are reasonable and that they do not make the purchase dearer for technical differences without substance [@tcu2026].

The text of the law also separates the minimum from the score. The technical quality that enters the sum belongs to proposals that exceed the minimum requirements in the call. It is the filter before the sum, in statute. For a real call for tenders, go to the legal team: this section explains the logic, and does not replace an opinion.

## The same care in an architecture choice
Technology spreadsheets repeat the music school's defects in more serious vocabulary. Take a fictional case. Banco Alameda compares two ways of telling other systems about a payment: a direct call and a message queue. The team lists six criteria: monthly cost, response time, availability, resilience, fault tolerance and team knowledge. Equal weights, "so as not to favour anyone".

Run through this lesson's questions, in order.

1. **Double counting.** Availability, resilience and fault tolerance rise and fall together. They are three rows for one concern, which ended up with half the weight. Whoever likes the queue has already won, and nobody noticed.
2. **Minimum.** The payment has to be announced within 2 seconds, by contract. That is a filter. Above the filter, answering in 200 or in 300 milliseconds may be worth nothing to the person paying.
3. **Scale.** What does a 9 for availability mean? Replace it with minutes of downtime a year. Now the gap between 7 and 9 has a size, and somebody from the business can say what it is worth.
4. **Independence.** The value of knowing messaging depends on choosing the queue. "Team knowledge" has to be assessed per option: can this team run **this** option at three in the morning?
5. **Exchange read aloud.** "We are saying that 100 fewer minutes of downtime a year are worth £8,000 a month." The head of payments can answer that sentence. To "resilience weighs 17%", all they can do is nod.

What is left is three or four criteria that can be told apart, with units and with owners. The choice has become smaller, and the conversation has become better.

## Minutes that somebody else can work through again
| Field | Filled-in example |
|---|---|
| Decision | Rent the Station room for 12 months |
| Minimums | Rent up to £4,200. Access 6 or more, with a visit by a wheelchair user |
| Criteria and scales | Price: 0 = £6,000, 10 = £1,000. Sound: 0 = speech cannot be heard, 10 = studio. Access: 0 = cannot get in, 10 = uses everything without help |
| Independence | "Can you judge the sound without knowing the rent?" Yes, for all three pairs |
| Weights per person | Price: Sílvia, 25% to 35%; Murilo and Davi, 20% to 30%. The rest split equally |
| Exchange in money | At 30%, one point of access is worth £583 a month. Read aloud and accepted |
| Who gave the scores | Two people per room, separately; largest difference: 1 point |
| Nearest turn | Price at 41%. Outside everybody's span |
| If the scores are off by 1 point | Station stays first in 87% of the scenarios |
| What did not fit the sum | The neighbourhood at night; the relationship with the landlord |
| Redo it if | The rent rises, the class grows or another room appears |

The case is fictional, and Centre and Market appear in the sum because the access minimum arrived only in the second part of the story. In a real decision the filter comes first, and both would have gone.

# quebre
## Davi's zero shows what the sum cannot say
Gallery nearly tied because the sum treats every loss as paid for. The theory does not hide this: compensating is the definition of the method. The British manual describes the way out used on the first pass, the minimum level, and adds a gain that goes unnoticed. When all the options are above the minimum, the independence condition also becomes less demanding to meet [@dodgson2009, p. 36].

In the case of the room there is also a law. The Brazilian Inclusion Law states that existing buildings for collective use must guarantee accessibility in their premises and services, following the standards in force [@lei13146, art. 57]. Giving a weight to a legal duty means buying non-compliance with a lower rent. If a criterion has the form "the law requires", it does not enter the sum. How the rule applies to each building is a question for a lawyer and for whoever writes accessibility reports.

There is a sign that a criterion is in the wrong place. Ask: **is there any discount that would make this zero acceptable?** If the honest answer is no, it is a minimum. If it is yes, it is a weight, and the person who will live with the zero has to be in the room when the discount is named.

## Stated weight and real influence may have nothing to do with each other
Paolo Paruolo, Michaela Saisana and Andrea Saltelli opened up six famous indices and asked: how much does each criterion **actually** weigh in the result? They used a measure of influence, the share of the index's variation that would vanish if that criterion were held fixed. The stated weights hardly ever matched it [@paruolo2013, p. 2-3].

The example they invent shows the mechanism. A dean gives equal weight to research, teaching and administration, already on the same scale. Teaching and administration move together, with a correlation of 0.7. The influence of research comes out at 0.227, and that of each of the others at 0.657. The formula says "equal", and the result says "teaching is worth nearly three times as much" [@paruolo2013, p. 4]. We worked the sum through again for this lesson, and it holds.

In the 2008 Times university ranking, the ratio of staff to students, meant to stand for teaching, had a stated weight of 20%. Its influence, put on the same 100% total, came out at 9% [@paruolo2013, p. 17]. In the 2009 Human Development Index, weights from 11% to 33% produced four nearly equal influences [@paruolo2013, p. 18-19].

```svg alt="Bars in pairs. Research, teaching and administration each carry a weight of 33%. Influence is 0.23 for research and 0.66 for each of the other two" legenda="Example invented by Paruolo, Saisana and Saltelli. The dashed outline is the written weight; the solid bar is the share of variation that would vanish if the criterion were held fixed. Influences need not add up to 1."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The formula says equal; the result does not</text><text x="20" y="62" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">research</text><rect x="20" y="70" width="143" height="14" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="171.19" y="83" font-size="15" fill="#6aaeff" text-anchor="start">0.33</text><rect x="20" y="88" width="98" height="14" fill="#facc15"/><text x="125.61" y="101" font-size="15" fill="#facc15" text-anchor="start">0.23</text><text x="20" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">teaching</text><rect x="20" y="136" width="143" height="14" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="171.19" y="149" font-size="15" fill="#6aaeff" text-anchor="start">0.33</text><rect x="20" y="154" width="283" height="14" fill="#facc15"/><text x="310.51" y="167" font-size="15" fill="#facc15" text-anchor="start">0.66</text><text x="20" y="194" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">administration</text><rect x="20" y="202" width="143" height="14" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="171.19" y="215" font-size="15" fill="#6aaeff" text-anchor="start">0.33</text><rect x="20" y="220" width="283" height="14" fill="#facc15"/><text x="310.51" y="233" font-size="15" fill="#facc15" text-anchor="start">0.66</text><rect x="60" y="260" width="24" height="12" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="92" y="272" font-size="15" fill="#a9b7c6" text-anchor="start">stated weight</text><rect x="230" y="260" width="24" height="12" fill="#facc15"/><text x="262" y="272" font-size="15" fill="#a9b7c6" text-anchor="start">influence</text></svg>
```

There are two causes, and both appear in office spreadsheets.

- **Little variation.** If every proposal scores between 7 and 8 on security, the 40% weight given to it hardly moves the result. The criterion is there to reassure.
- **Criteria that move together.** If "experience", "size" and "number of clients" rise and fall together, the large company is rewarded three times for the same size.

The test fits into five minutes: remove the criterion and see whether the ranking changes. If taking out "security", which weighs 40%, moves no position at all, the meeting needs to know.

## A bid that does not win can decide who does
Many calls for tenders score price against the **lowest price received**. It looks fair. The program below has two bids, with half the weight on price and half on quality. Then a third arrives, cheap and poor, with no chance at all.

```python rodar
bids = {"North": (100, 6), "South": (130, 8)}


def scores(offers):
    lowest = min(price for price, _ in offers.values())
    return {
        name: round(50 * lowest / price + 50 * quality / 10, 1)
        for name, (price, quality) in offers.items()
    }


print("the two alone:", scores(bids))
for price in (90, 80, 70):
    with_east = {**bids, "East": (price, 1)}
    result = scores(with_east)
    winner = max(result, key=result.get)
    print(f"East at {price}: {result} wins: {winner}")
```

On their own, North wins by 80 to 78.5. With East's bid at 80, South wins. East comes last and has changed the winner. The technical name is **rank reversal**: the comparison between two options changes because of a third that interests nobody.

The mechanism is a weight that moves. On the relative scale, each pound is worth more or fewer points depending on the lowest price that turns up. The weight announced in the call stops being the weight used, because the lowest price, unknown until the bids are opened, sets the exchange. Telgen and Schotanus sum it up with a harsh word: the relative scale puts a lottery in the place of the buyer's preferences [@telgen2010, p. 5].

How often does it happen? Two measurements, with two answers.

| Study | What it did | Result |
|---|---|---|
| Schotanus and colleagues, Netherlands, 2022 | 303 tenders; fictitious bids added or removed | A change in 1 in 5 when adding, without a quality threshold; in 1 in 40 when removing [@schotanus2022] |
| Aires, Rio Grande do Norte, 2017 | 4,800 random problems, with the TOPSIS method | From 1.25% to 9.48% of cases, depending on the normalisation and the kind of change [@aires2017, p. 80-83] |

The answers do not contradict each other. The question changes: one study alters real tenders, and the other draws random problems. In both, most results do not switch. That does not clear the relative scale. A rare defect that somebody can trigger on purpose is different from a rare defect that falls from the sky, and a bidder can arrange for another to submit the cheap, poor bid. Telgen and Schotanus raise that alarm [@telgen2010, p. 5].

Renan Aires's doctoral thesis, at the Federal University of Rio Grande do Norte, brings the most useful fix to take away: set the limits of each criterion **before** seeing the options. With a fixed domain, reversal occurred in none of his simulations [@aires2017, p. 114]. It is the global scale again, reached by another road. The author warns that he tested up to 20 criteria and 11 alternatives, with scores from 0 to 10 [@aires2017, p. 115].

## Whoever writes the scale afterwards chooses the winner
Jan Telgen and Fredo Schotanus proved an uncomfortable result. If no bid is beaten by a mixture of the others, and if the scoring rule can be chosen after the bids are opened, the buyer can make **any** of them win, even with the weights already published [@telgen2010, p. 4]. Publishing "price 40%, quality 60%" protects nobody if it does not say how many pounds make a point.

Qianmiao Chen, of the World Bank, went looking for this in data. She gathered more than 300,000 Chinese procurement projects, from 2006 to 2021, and built a statistical test: in a contested auction, the winner's score ought to be close to that of the strongest rival. In more than 65% of the scoring auctions, the test rejected the hypothesis that there had been no tailor-made rule [@chen2024, p. 1-2]. Five specialists read a sample of 500 calls without knowing who had won. When the model raised a suspicion, there was a 91% chance that they too saw signs of a rule made for somebody [@chen2024, p. 2-3].

::: limite What the 65% does not say
This is a working paper, from one country, and the number comes from a model that assumes how honest firms would bid. Rejecting "there was no manipulation" does not identify a culprit in any single call. Do not carry the percentage over to Brazil, nor to your company's spreadsheet. What does carry over is the mechanism: a very specific criterion and an isolated winning score call for a second reading.
:::

## A compulsory weight that served another purpose
Brazil has a nearly forgotten case. For years, buying IT in the public sector required an award by technical quality and price. Many who bought and many who sold believed that the rule existed because technology is complex and quality needs a score.

Cláudio Silva da Cruz and Carlos Alberto Mamede Hernandes, civil servants at the federal audit court, went back to the origin. The duty was born between the end of 1993 and 1994 to carry out a legal preference for national technology: bids had to be compared on several factors to see whether they were equivalent and, if so, to prefer the one produced in the country. The authors are blunt: it had nothing to do with complexity or quality [@cruz2010, p. 42]. In 2008, the court concluded that **common** IT goods and services, those the market describes with known standards, must be bought by *pregão*, a reverse auction in which the minimum is fixed and the price is contested [@cruz2010, p. 43].

Translate that into this lesson. For years, committees across the country debated weights whose reason was not the one they thought. And the correction was to replace a score with a **minimum**: describe well what will do, remove what will not, and compare the rest on price. The authors point out that lowest price does not mean the cheapest thing in existence. It means the cheapest among those that meet the need [@cruz2010, p. 44].

The text defends the position of the body the authors work for, and procurement law has changed since. The question it leaves is still useful for any inherited form: **what problem did this weight solve when it was created?**

## A criterion chosen after the candidate
The household version of the same problem appears when people are being selected. Eric Uhlmann and Geoffrey Cohen asked 73 students to assess a person for the job of police chief, with a man's or a woman's name and with one of two profiles: streetwise or well educated. The credentials did not change with the name. What changed was their **weight**. Education was judged more important when the man had it than when he did not. For the woman, that favour did not appear [@uhlmann2005, p. 475-476].

In the third experiment, with 117 people approached at a beach and a town fair, half said what mattered before seeing the application. Among the men, the preference for the male candidate disappeared in that group; among the women, it had not been significant to begin with [@uhlmann2005, p. 478]. And in the first experiment, those who thought themselves most objective were the ones who bent the criterion most [@uhlmann2005, p. 476].

Read it with the care psychology has learnt since. The samples are small, some interactions barely pass the usual threshold, and the participants were not hiring anyone. We did not find, in this search, an independent replication of the prior commitment experiment. The advice to agree criteria first also stands without it, for the logical reason in Telgen and Schotanus's theorem: removing the freedom to choose afterwards closes a door that is known to exist.

::: exemplo New fact or old wish
Prior commitment does not mean an eternal weight. The trustees' situation on the first pass shows the legitimate case: the funding fell. One rule fits into three questions. **What changed outside this room?** **Would the change hold if the winner were a different one?** **Has whoever loses by it been told?** Three good answers, and the weight changes, with a date. One bad answer, and it stays.
:::

## The ranking that lost to the portfolio
In the 1980s, the United States government had to choose three sites to study in depth as a nuclear waste repository. Studying each one could cost close to a billion dollars [@merkhofer1987]. A formal analysis, with objectives, weights and scores, ranked five candidates. The Department of Energy chose the first, the third and the **fifth** [@costin1997, p. 9].

From a distance, it looks like contempt for the sum. The recorded reason is different. A later technical report explains that the idea of lowering the programme's risk with a **portfolio** of sites, preferably in different rocks, went back to the 1970s and had entered the law and the guidelines. The fifth-ranked site, in basalt, brought variety to a list that already had volcanic tuff and salt [@rechard2014, p. 4].

Criticism came at the time, and it was divided. Robin Gregory and Sarah Lichtenstein found the multi-criteria analysis well done, with reservations about the probabilities, two scales and some value trade-offs. The logic of the document that recommended the three sites, on the other hand, struck them as weak and unconvincing [@gregory1987]. In 1987 Congress ended the comparison by law and ordered the study of one site only, Yucca Mountain [@costin1997, p. 9].

Three lessons, all of them this course's reading:

1. **The sum ranks items. It does not choose sets.** The best three, one by one, may be the worst trio, if they all fail for the same reason. That is the subject of [aula:portfolio].
2. **If variety matters, it is a criterion of the set and has to be written down first.** Stated afterwards, it sounds like an excuse, even when it is true.
3. **The sum does not decide.** In the end, it was Congress that decided, with another question. The value of the analysis was to make visible the distance between the ranking and the choice.

The case is told here through technical documents tied to the programme itself and the abstract of an independent critique. The political dispute in the states involved has a history of its own, which these sources do not cover.

## Equal weights do well when there is an outcome to hit
The first pass uses Robyn Dawes to defend equal weights. It is worth seeing what he showed. In five data sets, such as predicting students' future grades, he compared people's judgement, a model with random weights and a model with equal weights. Equal weights beat human judgement in all five [@dawes1979, p. 576].

| Prediction of | People | Random weights | Equal weights |
|---|---|---|---|
| Neurosis or psychosis | 0.28 | 0.30 | 0.34 |
| Grade average, Illinois | 0.33 | 0.51 | 0.60 |
| Grade average, Oregon | 0.37 | 0.51 | 0.60 |
| Later assessment by faculty | 0.19 | 0.39 | 0.48 |
| Value of figures | 0.84 | 0.84 | 0.97 |

The numbers are correlations with what happened. Two conditions hold the result up. The variables were **standardised** first, because adding quantities on different scales would make no sense, as he writes. And the **direction** of each was already known [@dawes1979, p. 576]. The intuition is that, with criteria that move in the same direction, different weights produce similar rankings.

In the choice of room, the main condition is missing: there is no future outcome to hit. And price and access move in **opposite directions** across the three rooms, which is precisely when weights make a difference. Equal weights, there, are a good sanity check and a poor justification.

Dawes also reports a public decision. In Denver, the police wanted to change their ammunition, and civil rights groups objected. Hammond and Adelman separated the questions: those who answered for the city said what mattered, and those who understood ballistics scored the ammunition without giving a view on the rest. As there was no agreement on the weights, they used equal ones. An option emerged that injured less and met the police's request better than the ammunition in use, and it was accepted [@dawes1979, p. 577-578]. The separation between fact and value did the work. A footnote tells the rest: only eight rounds were not beaten by another on everything, and any weights would have chosen one of them.

The case is reported by somebody who defends the method, and choosing between types of ammunition took as settled an earlier question, about the use of force. No spreadsheet warns you when the question outside the table is the one that matters most.

::: debate To weight or not to weight
**In favour:** the exchange is written down, can be challenged and repeated, and people who were not in the room can understand it.

**Against:** the number gives a wish the look of a measurement, and whoever masters the spreadsheet gains power over whoever does not.

**Where each side is right:** with comparable options, losses that can be paid for and the people affected present, a spreadsheet with sensitivity analysis is better than loose conversation. When a criterion is somebody's right, when the list of options was drawn up by an interested party or when the decision has already been taken, the spreadsheet is decoration. In those cases, telling the truth about the decision helps more than weighting better.
:::

# agora
## Exercises, from a one-line exchange to a case for examiners

::: exercicio 1. Read the weight aloud
A cooperative compares two delivery routes on three criteria, on scales from 0 to 10: cost, time and the driver's safety. The weights are 50, 30 and 20. One point of cost is worth £2,000 a month. How much is the cooperative saying that a point of safety is worth? Write the sentence you would read at the meeting.
:::

::: solucao
$20/50 = 0.4$ of a point of cost, or £800 a month. The sentence: "with these weights, we accept losing one point of the driver's safety in exchange for £800 a month. Is that right?".

The likely answer is no, and then there are two ways out. If there is an unacceptable level of risk, safety becomes a minimum. Above the minimum, if the routes still differ, it stays in the sum with a larger weight. Setting only the larger weight, without the minimum, leaves the door open: some discount still buys the risk.
:::

::: exercicio 2. The independence question
One school assesses snacks on the criteria "taste", "cost" and "preparation time". Another assesses end-of-year shows on "number of classes on stage" and "length". In which of the two is the sum more suspect? Show it with the British manual's question.
:::

::: solucao
In the second. You can judge the taste without knowing the cost. But ask whether a two-hour show is better or worse than a forty-minute one: it depends on how many classes will perform. With twelve classes, forty minutes is a stampede; with two, two hours is a punishment. The preference about length changes with the other criterion.

The fix is a criterion that already joins the two, such as "minutes per class", or choosing the number of classes first and only then judging the length.
:::

::: exercicio 3. The turn is inside the span
A library compares two catalogue systems. Archive: cost 8, search 5, support 6. Leaf: cost 5, search 9, support 6. Whatever is not the weight of cost is split equally. The group accepts giving cost between 30% and 45%. (a) Find the turning point. (b) Is the choice firm? (c) The 9 for search came from the supplier's demonstration. If it is 8, where does the turn go?
:::

::: solucao
(a) The averages of the rest are $r_A = 5.5$ and $r_L = 7.5$. So $w^{*} = 2/(3 + 2) = 40\%$. Below that, Leaf wins; above it, Archive.

(b) No. The turn falls inside the accepted span. The group agrees on the span and has no choice.

(c) With 8, $r_L = 7$ and $w^{*} = 1.5/(3 + 1.5) \approx 33\%$. One point on one score moved the turn by 7 percentage points.

The practical conclusion: stop debating the weight of cost and test the search with the library's own books and its own readers. The missing information is cheap, and the quarrel over the weight is not. Notice that support has the same score in both and takes no part in the choice, whatever its weight.
:::

::: exercicio 4. The price that changes the winner
Two bids have prices $P_1 < P_2$ and qualities $Q_1 < Q_2$, from 0 to 10. The score is $50\,m/P + 50\,Q/10$, where $m$ is the lowest price received. (a) Derive the value of $m$ that ties the two. (b) Work it out for 100 and 6 against 130 and 8. (c) Explain why a lower $m$ helps the expensive bid.
:::

::: solucao
(a) A tie: $50m/P_1 + 5Q_1 = 50m/P_2 + 5Q_2$. Isolating, $m^{*} = \dfrac{Q_2 - Q_1}{10\,(1/P_1 - 1/P_2)}$.

(b) $1/100 - 1/130 = 0.0023077$. So $m^{*} = 2/0.023077 \approx 86.7$. The program in the previous part confirms it: at 90 the cheap one still wins; at 80, the expensive one.

(c) The gap in price score between the two is $50m\,(1/P_1 - 1/P_2)$. It is proportional to $m$. When the lowest price falls, the price gap shrinks in points, and the quality gap stays the same. Lowering $m$ amounts to reducing the weight of price. A cheap bid from outside benefits the expensive one inside.
:::

::: exercicio 5. The limit of agreement
The theorem on averages says that, if everyone puts $a$ above $b$, the average of the weights does too. (a) Show that it fails if each person also gives their own **scores** and the group averages the scores and the weights separately. (b) What does that recommend about the order of work?
:::

::: solucao
(a) Two criteria. Ana uses weights 100 and 0 and scores $a$ at 6 and 0, and $b$ at 5 and 10. For her, $a$ wins by 6 to 5. Beto uses weights 0 and 100 and scores $a$ at 0 and 6, and $b$ at 10 and 5. For him, $a$ also wins by 6 to 5. The averages are: weights 50 and 50; scores for $a$, 3 and 3; scores for $b$, 7.5 and 7.5. The group chooses $b$, by 7.5 to 3, against the wishes of both.

The reason: the final score is a product of weight and score. It is linear in each one with the other held still, and is not linear in both at once. The proof of the theorem needs the scores to be the same.

(b) First the group settles the scores, which deal with facts and can be checked. Only then does it collect the weights. That was the order at the music school: nobody argued about the scores.
:::

## Qualification case: the system for Rede Ipê
Rede Ipê is fictional, and the numbers are invented. It has nine health centres and is going to contract a booking system for three years. The scales were agreed beforehand. On cost, each point is worth £40,000 a year.

| | Cost | Works offline | Use with a screen reader | Data migration |
|---|---|---|---|---|
| Aurora | 9 | 3 | 7 | 6 |
| Brisa | 5 | 9 | 8 | 7 |
| Cais | 7 | 8 | 2 | 8 |

The facts conflict:

1. The finance directorate sent weights of 50, 20, 10 and 20 by message **after** the table of scores had circulated. The clinical coordination had handed in 20, 45, 15 and 20 a week earlier.
2. Brisa's 9 for working offline came from the demonstration. In a two-hour trial, at two centres, one nurse would give it 6. The rural centre, where the internet fails most, was not tested.
3. Two people at reception use a screen reader. The internal call says "desirable", and not "mandatory".
4. Cais has the smallest gap between the scores of the two assessors. Brisa has the largest.
5. The current contract ends in 60 days, and renewing it for 6 months costs £45,000.

::: exercicio 6. Recommend and defend
Write the recommendation in up to one page. Say what the sum shows, what it cannot show, what you would do in the next 30 days and what result would change your position.
:::

::: solucao Solution with comments
**What the sum shows.** With the directorate's weights: Aurora 7.0; Cais 6.9; Brisa 6.5. With the coordination's: Brisa 7.65; Cais 6.9; Aurora 5.4. With the average of the two: Brisa 7.08; Cais 6.9; Aurora 6.2. If Brisa's offline score is 6, the average gives Cais 6.9; Aurora 6.2; Brisa 6.1. There is a winner for every taste, and the least certain score decides.

**The missing minimum.** Cais has 2 for screen reader use. Two people would be unable to work. "Desirable" was a mistake by whoever wrote the call, and the accessibility duty has to be checked with the legal team. Treated as a minimum, Cais goes. Without that step, it would be the "consensus" answer: second on almost everything and unworkable for the people at reception.

**What is left.** Aurora or Brisa. Brisa costs £160,000 more a year. With the 9, it wins on the average by 7.08 to 6.2. With the 6, it loses by 6.1 to 6.2, a practical tie. The doubt that is worth money is a single one: can Brisa cope with the rural centre when it is offline?

**The 30 days.** Test Aurora and Brisa for a full week at the rural centre and at an urban one, with the same list of tasks and the two people from reception. Meanwhile, negotiate with Aurora what it would take to raise the 3. Have the 6-month renewal ready. It costs £45,000, less than four months of the difference between the two bids.

**The directorate's weights.** They arrived after the scores. That is not proof of bad faith: perhaps nobody had asked for them before. Read to the directorate what they say: with 50 and 20, one point of working offline is worth $20/50$ of £40,000, or £16,000 a year for nine centres. If it confirms with the exchange read aloud, the weight is legitimate and goes into the minutes with the date.

**Another defensible answer.** Choose Brisa now, because it wins with the weights handed in on time, and put into the contract a penalty and an exit if the offline test fails within 60 days. It is faster and transfers part of the risk. It depends on the contract accepting the clause and on there being a plan for going back.

**A weak answer.** "Cais, because it is the most balanced." Or "Brisa, because it has the highest average", without touching the 9.

**Marking criteria (10 points).** Access handled before the sum, with the reason (2). Result by set of weights, and not only by the average (2). The uncertain score identified as the one that decides, with the sum (2). Exchange in money read out for the late weights, without accusing anyone (1.5). Trial designed with the people who use it and in the place where it fails (1.5). Condition that would change the recommendation (1).
:::

## A research project that fits into six months
**Question.** Does reading the exchange in money aloud change the weights people give, and bring those weights closer to the choices they make afterwards?

**Method.** An experiment with three randomly assigned groups. The first distributes 100 points. The second uses the swing. The third distributes 100 points and receives, for each weight, the sentence with the exchange, with a chance to correct it. Everyone assesses three real options for the same service, with two price ranges, one wide and one narrow. Register the hypothesis and the analysis plan before collecting data.

**Measures.** The range sensitivity index and the agreement between the winner of the sum and a direct choice made a week later. Sample size comes from a power estimate with the smallest effect that would change practice.

**Data.** People who already buy this service at work, and not students, because the field review cited in this lesson suggests that a stake in the decision changes behaviour.

**Threats to validity.** The sentence in money may anchor people on price and reduce the weight of social criteria: compare the average weight of access between the groups. The direct choice is not a truth; it is another measurement of the same person. And people who agree to take part like spreadsheets more than average.

**Care.** Consent, anonymous data and ethical approval where the institution requires it. No individual result goes to anyone's manager.

# lembrar
## What is in dispute
**Does the weight exist before the question?** The answer decides what counts as a bias. If the true weight is ready-made, every method that diverges is wrong. If it is built, different methods help to form different weights, and the test of quality becomes another: on seeing the consequence, does the person stand by what they said? Mousseau describes both positions and works within the second [@mousseau1995, p. 4-5]. The bias experiments cited here measure distance from a norm, which is closer to the first.

**Which method distorts least?** Rezaei, Arab and Mehregan compared methods with a low anchor and with a high one and saw different weights at the extremes. They argue for a third, which uses both anchors. The authors themselves admit that they do not know whether it corrects the error or errs the other way, and ask for more research [@rezaei2022, p. 24]. What is missing is an outside measure of the right weight, and perhaps none exists.

**Who is at the table?** Jaqueline Vancim, at the University of São Paulo in Ribeirão Preto, reviewed the use of these methods in oncology. Of 533 articles, 15 were included. Clinicians were the most common group among those doing the weighting, followed by patients [@vancim2023, p. 7]. It is a rare and valuable measure. Before asking whether the weights are well calculated, the review asks whose they are.

## A new frontier: when the machine gives the weight
Artificial intelligence systems that assess texts use lists of criteria that are added up, the same sum as the music school's. A group led by researchers in Singapore and China published a preliminary version on this in October 2026. The habit is to weigh everything equally, and minor or repeated criteria end up adding more than the essential one. Asking the model to state the weights directly does not work well either, according to the authors. They propose comparisons in pairs, with a review of those that contradict one another, and report better results on six test sets [@yang2026, p. 1-2].

Read it with two cautions. The text has not yet been through peer review, and "better" means closer to the preference of whoever assessed the texts. The old problem comes back whole: **whose preference?** If a tool proposes the weights for your next decision, ask for the exchange to be read aloud all the same.

## Open problems and how to tackle each one
| Question | How to investigate | Main threat |
|---|---|---|
| Does the equalising bias exist outside the laboratory? | Repeat the analysis by Marttunen and colleagues with complete records of weights per person; they ask for cases to start publishing them [@marttunen2018, p. 34] | Only those who document well enter the sample |
| Does a global scale with direct importance beat the swing when the options are not built for that? | An experiment with real lists, assigning the method at random | Defining what the correct decision is |
| How much does the relative scale change public purchases in Brazil? | Work out technical and price tenders again with each bid removed | Records without all the scores; firms that would change their price if the rule were different |
| Does agreeing criteria first reduce favouritism in real decisions? | Randomise the order, criteria before or after, in internal selections | A small sample; people who guess the hypothesis |

The questions in the second and third rows are this lesson's own. We did not find, in this search, a Brazilian study that had worked tenders out again as the Dutch one did.

## What would change this lesson
- A large replication of the prior commitment experiment, with no effect, would remove one of the supports for the recommendation. The argument about the scale chosen afterwards would remain.
- If field studies showed that reading the exchange in money drives social criteria off the table, the table in pounds would come after the minimums and the weights, and not before the signature.
- If your case has a future outcome that can be measured, such as delay or defects, the question changes: the weights can be **learnt** from the data, and the comparison with equal weights becomes the opponent to beat.

## Questions for Monday morning
1. What counts as 0 and what counts as 10 on each criterion in this spreadsheet? Is it written down?
2. Which criterion is law, safety or somebody's right, and is in the sum?
3. How much money, or time, are we saying that a point of each criterion is worth?
4. At what weight does the winner change? Is it within what somebody here would defend?
5. Did the weights arrive before or after the scores?
6. If I take out the heaviest criterion, does anything change? And if I split one of them in two?
7. Did the people who will live with the result give a score, give a weight or only receive the decision?

**When not to use it.** With two options and one criterion that decides, talk. With a right at stake, filter. With the decision already taken, do not make a spreadsheet to dress it up: say who decided and why.
