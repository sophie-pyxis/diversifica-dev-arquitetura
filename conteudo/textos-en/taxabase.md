# ideia
## A percentage is a division, and the mistake lives underneath
The leaflet and the phone use the same 9. They are the nine frauds the alert caught. The leaflet divides that 9 by 10, the number of frauds. The phone divides it by 509, the number of alerts. The top of the fraction did not change. What changed is the group underneath.

Write $F$ for "it is fraud" and $A$ for "the alert went off". The leaflet speaks of $\Pr[A \mid F]$, which reads "the chance of going off, **among** the frauds". The phone wants $\Pr[F \mid A]$, "the chance of being fraud, **among** the alerts". The vertical bar is the most important part of the sentence, and the first to vanish when somebody summarises it.

```svg alt="Above, ten boxes, nine filled: 90% of the frauds were flagged. Below, a long bar of 509 alerts with a tiny yellow piece: 1.8% are fraud" legenda="The yellow is the same group of nine purchases in both rows. Compare the size of what surrounds it."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The same 9, divided by two groups</text><text x="16" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">of the 10 frauds</text><rect x="16" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="53" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="90" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="127" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="164" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="201" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="238" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="275" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="312" y="68" width="33" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="349" y="68" width="33" height="26" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="16" y="118" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">9 flagged: 90%</text><text x="16" y="158" font-size="15" fill="#a9b7c6" text-anchor="start">of the 509 alerts</text><rect x="16" y="168" width="368" height="26" rx="4" fill="#475569"/><rect x="16" y="168" width="6.5" height="26" fill="#facc15"/><text x="16" y="218" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">9 are fraud: 1.8%</text><text x="384" y="218" font-size="15" fill="#a9b7c6" text-anchor="end">500 mistakes</text></svg>
```

::: definicao Four names for the same sheet
**Base rate** ($p$): the share of cases in the population where the alert works. **Coverage** ($s$): of the cases, how many are flagged. **False alarm rate** ($f$): of those that are not cases, how many are flagged. **Alert precision**: of those flagged, how many are cases. In health, the last three appear as sensitivity, one minus specificity, and positive predictive value.
:::

The first three are ingredients. The fourth is the dish. With $p$, $s$ and $f$ in hand, the fourth comes from a sum that is more than two centuries old, **Bayes' rule**:

$$ \Pr[F \mid A] = \frac{p\,s}{p\,s + (1-p)\,f} $$

At the bank: $\frac{0.001 \times 0.90}{0.001 \times 0.90 + 0.999 \times 0.05} \approx 0.018$. It is Célio's sheet, divided by 10,000.

## The base rate and Simpson are the same oversight, seen from two sides
This lesson brings together two subjects that courses tend to separate. The link is one line of algebra. Every overall figure is a **weighted average** of the figures of its groups:

$$ \text{total} = \sum_g w_g\, r_g $$

$r_g$ is the rate in the group and $w_g$ is the weight, the slice the group takes up. In the alert, the groups are fraud and legitimate. The share of purchases flagged is $p \cdot s + (1-p) \cdot f$: the weights are the base rate. At the bookshop, the groups are near and far. Each courier's punctuality is the average of the two rates, with the mix of parcels as the weight.

In both cases, whoever speaks shows the $r_g$ or the total, and keeps quiet about the $w_g$. **The missing question is always the same: how much does each group weigh?** In the alert, the silence makes the bank expect 90 and receive 2. At the bookshop, it makes the better courier lose the contract.

```svg alt="Two rulers: courier A runs from 60 to 90, with the total at 66; courier B runs from 50 to 85, with the total at 78" legenda="The ends are the rates in each group. The solid dot is the total, and the mix of parcels decides where it stops. A has both better ends and the worse dot."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The total slides between the two groups</text><text x="14" y="92" font-size="18" fill="#6aaeff" text-anchor="start" font-weight="700">A</text><path d="M139.0 86H337.0" stroke="#6aaeff" stroke-width="5" opacity="0.45"/><circle cx="139.0" cy="86" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="139" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">far 60</text><circle cx="337.0" cy="86" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="337" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">near 90</text><circle cx="178.6" cy="86" r="10" fill="#6aaeff"/><text x="178.6" y="68" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">total 66</text><text x="14" y="178" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">B</text><path d="M73.0 172H304.0" stroke="#facc15" stroke-width="5" opacity="0.45"/><circle cx="73.0" cy="172" r="8" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="73" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">far 50</text><circle cx="304.0" cy="172" r="8" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="304" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">near 85</text><circle cx="257.8" cy="172" r="10" fill="#facc15"/><text x="257.8" y="154" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">total 78</text></svg>
```

Naming the link in this way is this lesson's doing. The two literatures rarely cite each other: one grew up in the psychology of judgement and in diagnosis; the other, in the statistics of tables. The Simpson part already has a home in [aula:lermetrica], which shows when the mix is able to reverse an order, why the direction of the arrow decides whether to split, and what the Berkeley case allows you to say. Here the paradox returns for one task only: **redoing the sum with equal weights**.

## An idea that had to be discovered several times
In 1955, two psychologists from Minnesota, Paul Meehl and Albert Rosen, wrote an article about a habit of their own field. Psychological tests were published with their hit rate, and base rates hardly ever appeared. Without them, the authors say, there is no way to know whether the test helps more than plain experience with the population [@meehl1955].

One of their examples is an inventory for finding soldiers with adjustment difficulties, retold by Chris Westbury. The test was validated with 415 adjusted soldiers and 89 who were not. It flagged 55% of the latter and 19% of the former. It looked good. Meehl and Rosen supposed that, in the troops at large, some 5% would have the difficulty. On that basis, only 13 in every 100 flagged would be in the situation sought [@westbury2010, p. 3-4].

Notice the unintended trick: in the validation sample, 89 of 504 soldiers, almost 18%, were cases. In the troops it would be 5%. Whoever builds a test set with many cases, because cases are rare and expensive to find, manufactures a base rate that does not exist outside. Data teams do this every week when they balance the classes before evaluating a model.

Medicine rediscovered it in 1966, in an article by Thomas Vecchio whose title already carries the question: the predictive value of a test in **unselected** populations [@vecchio1966]. Computer security did so in 2000, with Stefan Axelsson: what limits an intrusion detector is the false alarm, and the rate it needs in order to be useful may be so low that nobody attains it [@axelsson2000]. Machine learning is doing it now. In a study of introductory courses, about a third of the students misjudged an algorithm because they forgot the base rate [@mike2022].

Each field calls the ingredients by other names, which helps to explain why the lesson does not travel.

## Three questions that the phrase "base rate" hides
The first pass asked you to find out how often it happens. The question has three parts.

**How often does what happen?** "Fraud" may be the kind contested by the customer, the kind confirmed by an investigation or the kind estimated. Each gives a number.

**In what population?** The rate for all purchases does not serve for the purchases the alert examines, if another rule has already filtered them.

**In what unit?** Per purchase, per card or per customer? Someone who buys thirty times a month passes the alert thirty times. With a 5% false alarm rate and independent tests, the chance of being flagged at least once in the month is $1 - 0.95^{30} \approx 79\%$. The same rule that "gets 5% wrong" bothers four out of five regular customers. The sum assumes independence, and the section "Line by line" shows why that word is dangerous.

An honest sheet writes down all three: "10 confirmed frauds in 10,000 **online** purchases, in March, counted per purchase".

## Five neighbours the base rate is mistaken for
| Idea | Question | At the bank |
|---|---|---|
| Base rate | How many cases are there where the alert works? | 10 in 10,000 purchases |
| Share flagged | How often does the alert go off? | 509 in 10,000 |
| False alarm rate | Of the legitimate ones, how many are flagged? | 5% |
| Share of false ones in the queue | Of the alerts, how many are mistakes? | 98% |
| The person's risk | What is the chance that **this** purchase is fraud? | It depends on what else is known about it |

Lines three and four are the most expensive swap. Both answer to the name "false positive rate" in conversation, and one is twenty times the other. When a supplier says "5% false positives", reply with a question: "5% **of what**: of the good purchases or of the alerts?". If the answer takes a while, you have already learnt something about the leaflet.

The first and the second are confused too. A dashboard showing "5% of purchases are suspicious" speaks of how the alert behaves. A director who reads "5% fraud" has multiplied fraud by fifty.

# imagine
## What the alarm and the toast teach, and what they hide
**Where it is right.** The alarm did not change in quality between the house on fire and the house with the toast. What changes is how many of each there are in the street. The right sum starts by counting houses.

**Where it misleads.** A kitchen alarm reacts to the same thing in both cases: smoke. It is not wrong to go off for the toast. Many company alerts are like that. "False alarm" is the name we give when the detector measures one thing, smoke, and we wanted another, fire. Sometimes it pays to change what is measured rather than to tune the limit.

**What it hides.** The toast loses nothing when the alarm goes off. The man at the chemist's loses his medicine. The analogy treats both mistakes as noise. With people, one of the mistakes has a face, and a small fraction of an enormous group is a crowd.

**What it does not show.** After the tenth slice of toast, somebody takes the battery out. Rarity does not spoil the sum alone: it changes the person who answers. The section "Break it on purpose" returns to this.

# preveja
## Doctors got the same sum wrong 35 years apart, in the same direction
In 1978, a team in Boston asked 60 doctors and students: the disease affects 1 in 1,000, the test has a 5% false alarm rate, and the person tested positive. What is the chance that they are ill? Assuming the test never misses an ill person, the answer is 2%. Only 11 got it right. Twenty-seven said 95%.

In 2013, Arjun Manrai and colleagues repeated the question at a hospital in the same area, with 61 people. Fourteen got it right, or 23%. The difference from 1978 was 5 points, with a 95% interval from −11 to 21. The most common answer was still 95%, given by the same number of people, 27. The median was 66%, thirty-three times the right answer [@manrai2014].

::: limite What these two studies show
They are convenience samples, from one hospital each, with a question on paper. Nobody there was seeing a patient. The numbers support "the sum is hard even for people who use tests every day". They do not support "doctors misdiagnose in 77% of cases".
:::

Where does the 95% come from? From reading "5% false alarm rate" as "it is wrong 5% of the times it goes off". The swap is so natural that it turns up in people who teach the subject. Westbury's own tutorial, when it introduces the example, defines the false alarm rate as the share of the times when the test **says** there is disease and is wrong [@westbury2010, p. 3]. That is the definition of the other number. The article's sums are right, and the sentence in words changed the denominator. If it happens there, it will happen in your email.

## Do we ignore how often things happen? Research split three ways
**First answer: yes, and strongly.** In a 1977 report, Maya Bar-Hillel used the cab problem. In a city, 85% of the cabs are blue and 15% are green. At night, a cab hits someone and drives off. A witness says "green", and she gets the colour right 80% of the time. The chance that the cab was green is 41%. The most common answer is 80%, which repeats the credit given to the witness. The report summarises tests with some 350 participants, with the order swapped, the colours swapped and the numbers swapped, and the central answer followed the witness in every version [@barhillel1977, p. 1-1 to 1-6].

**Second answer: it depends on whether it seems to matter.** The same report brings the turn. Bar-Hillel changed the story and kept the numbers. Now there are two identical water pumps; one caused 85% of past breakdowns, the other, 15%; a device that is right 4 times in 5 points to the second. The median answer of 39 people was 40%, almost the right value [@barhillel1977, p. 2-17 to 2-19]. "This pump breaks more often" sounds like a cause. "There are more blue cabs in the city" sounds like trivia. People use the frequency when it says something about **that** case. The effect was not the same in every version: in another story with the same numbers, the median was 60%, and the most common answer went back to 80% [@barhillel1977, p. 2-22].

**Third answer: the charge was overstated.** Jonathan Koehler reviewed the literature in 1996 and wrote that the fallacy had been oversold. According to him, base rates are almost always used, to a varying degree, and the comparison with Bayes' rule is unfair when the assumptions of the problem were not checked or when the person had another goal [@koehler1996].

A study from 2022 helps to reconcile them. Elina Stengård and colleagues left the usual corner of this research, which nearly always uses a very rare event and an excellent test, and modelled each person separately. The group average shows partial neglect. Beneath it there are **two groups**: people who almost ignore the frequency and people who take almost all of it into account [@stengard2022]. The "average person", who uses half the information, is rare. It is the lesson of the other half of this page, applied to the research itself: the average of two groups described someone who barely exists.

| Who | What they claim | When it helps at work |
|---|---|---|
| Bar-Hillel | The frequency is set aside when it seems irrelevant | Show why it matters in **this** case |
| Koehler | It tends to be used, and the standard of "error" is debatable | Check the assumptions before correcting anyone |
| Stengård and colleagues | There are two profiles, not one bias shared by all | Do not design the dashboard for the average person |

## Counting helps, and it helps less than people say
Célio divided a sheet into purchases, not percentages. Gerd Gigerenzer and Ulrich Hoffrage defended that route in 1995. The argument has a mathematical part: with counts that come from one and the same population, the base rate is already inside the numbers, and the sum shrinks to $\frac{9}{9+500}$. Over 15 problems, the right reasoning appeared in 16% of answers with probabilities and in 46% with counts [@gigerenzer1995, p. 693].

The meta-analysis by Michelle McDowell and Perke Jacobs, cited in the first pass, gathered 35 articles and 226 estimates [@mcdowell2017]. Weber and colleagues sum up its averages: 4% correct with probabilities and 24% with counts [@weber2018]. Six times more, and still three in four get it wrong.

Why? Weber, Binder and Krauss looked at the workings of 180 German students. Almost half, 49%, of those who received counts **translated everything back** into probabilities before calculating. Those who calculated with counts did better, whatever the wording. In the problem where the difference was greatest, 61% were right with counts both in the wording and in the sum [@weber2018]. School taught them that counting is not serious mathematics.

::: debate Why does counting work?
**For Gigerenzer and Hoffrage**, the mind learnt from experiences in sequence, one at a time, and is tuned to counts [@gigerenzer1995]. **For Aron Barbey and Steven Sloman**, what helps is seeing the nested sets: the true alerts **inside** all the alerts. Any format that shows the nesting would do, even with percentages [@barbey2007].

The meta-analysis offers support to both sides: showing the groups already crossed and using pictures improved the results in both formats [@mcdowell2017]. For your sheet, the dispute changes little. Give the counts **and** the drawing of the nesting. And ask people to calculate with them, instead of only reading them.
:::

How to state a chance to whoever decides, with a range and a date, is in [aula:probabilidade]. How to tell the same fact to two audiences is in [aula:doisleitores].

## Teaching people to draw lasts longer than teaching the formula
If the sum is hard, can people be trained? Peter Sedlmeier and Gigerenzer compared two computer courses of under two hours, with students. One taught how to fit probabilities into the formula. The other taught how to **build** the sheet: a grid with 100 or 1,000 little squares, or a tree of counts [@sedlmeier2001].

In the first study, in Chicago, everyone started almost from zero. Right after training, the median score was 60% with the formula, 75% with the grid and 90% with the tree. Five weeks later, those who had learnt the formula had dropped to 20%. Those who had learnt to draw did not drop [@sedlmeier2001, p. 387-389].

The formula training had started with 20 people and ended with 10; the grid went from 14 to 7; the tree, from 15 to 5. With losses like those, the result could be an illusion. The authors repeated the study in Berlin, with 56 students and a payment scheme that brought all of them back. Among those with no promise of a bonus, the pattern repeated itself: the formula decayed and the tree stayed at 86% for five weeks [@sedlmeier2001, p. 390-392].

::: limite What remains unknown
The tests were written problems, not decisions at work. Both studies are by the same authors, who argue for counts. And five weeks is little next to a career.
:::

One detail from Berlin deserves a pause. The formula group that could win a bonus did **not** forget. The authors were suspicious and went looking for those people. Of the seven they found, only one said they had kept the formula from the training. The others already knew it from a course and thought about it before the test; some went to the books [@sedlmeier2001, p. 393-394]. The prize paid for an effort that the training alone did not produce.

For a data literacy programme, the lesson has two parts. Teach the drawing of the sheet, not the Greek letter. And leave the blank sheet attached to the alert, so that nobody needs to remember.

## Nobody asks what the alert's silence means
There is a prediction that hardly anyone makes aloud: what about the purchase that was **not** flagged? The answer is good news. The alert let through 1 fraud and about 9,490 legitimate purchases. Among those not flagged, fraud is 1 in 9,500, against 1 in 1,000 at the start. The silence cut the chance almost tenfold.

The same alert that is wrong 98 times in 100 when it goes off is right 9,999 times in 10,000 when it stays quiet. That explains why two serious people disagree about it. Marisa lives on the side where it goes off. The board sees, overall, that almost nothing escapes. Each describes half of the sheet.

The practical consequence is that the alert is better at **clearing** than at accusing. Many screenings work like that: a negative result closes the matter, and a positive one opens another test. The mistake is to use both answers with the same confidence.

## Predict your team before you correct it
::: experimento Fifteen minutes, three sheets
Take the alert sheet to a meeting. Give a third of the people the version with percentages, another third the version with counts and the last third the version with counts and a space saying "draw the two groups". Ask for a number, in silence and with no name. Compare the three piles. Do not announce who got it wrong: show the distribution. You will know which sheet to use from now on, and the team will have seen its own mistake without an audience.
:::

# rodar
## Better coverage does not help Marisa; fewer mistakes do
Augusto could have proposed another way out: buying a better alert. Better at what? The program works out Célio's sheet for several places and for four versions of the alert.

```python rodar
def hit_rate(cases, catches=0.90, wrong=0.05, total=10_000):
    right = cases * catches
    mistakes = (total - cases) * wrong
    return right, mistakes, 100 * right / (right + mistakes)


print("cases  right  mistakes  out of 100 alerts")
for cases in (10, 50, 100, 526, 1000, 2000):
    r, m, h = hit_rate(cases)
    print(f"{cases:5}{r:7.0f}{m:10.0f}{h:12.0f}")

print()
print("10 frauds in 10,000, changing the alert:")
for name, catches, wrong in (
    ("as it is", 0.90, 0.05),
    ("catches 100%", 1.00, 0.05),
    ("wrong falls to 1%", 0.90, 0.01),
    ("wrong falls to 0.1%", 0.90, 0.001),
):
    print(f"{name:20}{hit_rate(10, catches, wrong)[2]:4.0f}")
```

Read the second table. An alert that catches **every** fraud is still right 2 times in every 100. An alert that catches the same nine and cuts mistakes from 5% to 0.1% reaches 47. When the event is rare, almost the whole queue comes from the large group, and only what happens there changes the queue. It is the same limit that Axelsson demonstrated for intrusion detectors [@axelsson2000], and that [aula:operarcusto] uses for alerts about forgotten resources.

The first table holds a notable point: with 526 frauds in 10,000, the alert is right half the time. That point can be worked out without trial and error.

::: teorema The point where the alert starts being right more often than wrong
With $0 < p < 1$ and $s > 0$, an alert has a precision above 50% exactly when $\dfrac{p}{1-p} > \dfrac{f}{s}$.
:::

::: demonstracao
The precision is $\frac{ps}{ps + (1-p)f}$. It exceeds $\frac12$ when $2ps > ps + (1-p)f$, that is, when $ps > (1-p)f$. Dividing both sides by $(1-p)\,s$, which is positive, gives the condition. Every step holds in both directions.
:::

The condition is in Meehl and Rosen, as Westbury reads them [@westbury2010, p. 4]. At the bank, $f/s = 0.05/0.90 = 1/18$. The alert is right more often than wrong wherever there is more than one fraud for every 18 legitimate purchases, or 5.3%. Write that number on the alert's card: "**do not use alone where fraud is below 5%**". It is the sentence the leaflet ought to carry.

```svg alt="S-shaped curve: with 0.1% fraud the alert is right 2 times in 100; with 5.3%, half; with 10%, 67 in 100" legenda="Each step to the right multiplies fraud by ten. The alert is the same along the whole curve; only the place changes. The dashed line marks the point where it starts being right more often than wrong."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Out of 100 alerts, how many are fraud</text><path d="M50 40V220H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="42" y="225" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="42" y="135" font-size="15" fill="#a9b7c6" text-anchor="end">50</text><text x="42" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M50 130H384" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M50.0 219.7L58.3 219.6L66.5 219.5L74.7 219.4L83.0 219.2L91.2 219.0L99.5 218.7L107.8 218.4L116.0 218.0L124.2 217.5L132.5 216.8L140.8 216.0L149.0 215.0L157.2 213.7L165.5 212.2L173.8 210.3L182.0 207.9L190.3 205.0L198.5 201.5L206.8 197.3L215.0 192.3L223.2 186.4L231.5 179.5L239.8 171.7L248.0 163.0L256.2 153.4L264.5 143.1L272.8 132.3L281.0 121.4L289.2 110.5L297.5 100.0L305.8 90.1L314.0 81.0L322.2 72.8L330.5 65.6L338.8 59.3L347.0 53.9L355.2 49.4L363.5 45.7" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="132.5" cy="216.8" r="7" fill="#fb8b8b"/><text x="132.5" y="202.814" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">today: 2</text><circle cx="274.5" cy="130.0" r="7" fill="#facc15"/><text x="260.503" y="120" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">5.3%: half</text><circle cx="297.5" cy="100.0" r="7" fill="#34d399"/><text x="283.5" y="94" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">67</text><text x="50" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0.01%</text><text x="132.5" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0.1%</text><text x="215" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">1%</text><text x="297.5" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="217" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">fraud among the purchases examined</text></svg>
```

## A useful alert can be "right" less often than nobody at all
There is a way of measuring in which the bank's alert loses to a slip of paper. The paper says "legitimate" to every purchase and is right 99.9% of the time. The alert is right 95% of the time: 9 frauds flagged and about 9,490 legitimate purchases let through, out of 10,000.

::: teorema When the alert beats the slip of paper
Suppose $p < 1/2$. The alert's overall share of right answers is greater than that of saying "no" to everyone exactly when the alert's precision exceeds 50%.
:::

::: demonstracao
The paper is right $1-p$ of the time. The alert is right $ps + (1-p)(1-f)$ of the time. The difference, alert minus paper, is $ps - (1-p)f$: gains on the frauds flagged, losses on the legitimate purchases flagged. It is positive when $ps > (1-p)f$, the same condition as in the previous theorem.
:::

Two conclusions, and the second tends to be missing. The first: "95% accurate" is an empty sentence when 99.9% of the cases are alike. The second: losing to the slip of paper does **not** make the alert useless. The paper never finds a fraud. The overall share counts a missed fraud and a bothered customer as mistakes of the same size, and nobody at the bank thinks that.

Foster Provost and Tom Fawcett turn the slip of paper into a routine: the rule that always answers the most common class is the baseline against which a model should be compared [@provost2013, p. 115, 205]. Mind the word when you read the book: "base rate" is the share of cases in one passage, as in this lesson, and the accuracy of that rule in another [@provost2013, p. 115, 190]. When someone shows you "99% accuracy", ask what the laziest possible model would score.

## How much must a fraud be worth to justify the block?
Give the harms a name. Let $D$ be the harm of a fraud that goes through and $C$ the harm of a legitimate purchase that is blocked. Blocking on every alert pays when the harm avoided exceeds the harm caused: $9D > 499.5\,C$, or $D > 55.5\,C$.

Now the room is discussing a question it knows how to answer. "Does an average fraud hurt 56 times more than leaving someone unable to pay at the till?" For a large transfer, perhaps. For a £6 medicine, no. The general rule fits on one line: **act when the chance of being right exceeds $C/(C+D)$**.

::: limite What the sum leaves out
It adds up harms to different people as if they came from the same pocket. The bank avoids the fraud; the customer loses the medicine. A positive total may be unfair. Use the sum to find out what sizes are being discussed, not to close the conversation.
:::

## An alert need not say only yes or no
Behind the ring there is almost always a score. Someone chose the cut-off and threw the score away. Suppose that, among the purchases flagged, there are two bands, with invented numbers that add up to those on the sheet.

| Band | Catches, of the frauds | Flags, of the legitimate | Frauds | Legitimate | Frauds in every 100 |
|---|---|---|---|---|---|
| High score | 50% | 0.2% | 5 | 20 | 20 |
| Medium score | 40% | 4.8% | 4 | 480 | under 1 |
| Both together | 90% | 5% | 9 | 500 | 2 |

The "2 in every 100" was the average of two worlds. In the high band, one in five is fraud, and the queue has 25 cases: it fits in Marisa's morning. In the medium band, fraud is so rare that one automatic question is already a lot. A single rule, whether block everyone or ask everyone, treats alike what is different.

::: teorema Merging bands never creates information
Call the strength of a band the ratio between the share of frauds and the share of legitimate purchases that fall in it. The strength of the merged bands always lies between the smallest and the largest strength of the parts.
:::

::: demonstracao
Let $s_1, s_2$ be the shares of the frauds and $f_1, f_2 > 0$ those of the legitimate purchases. The joint strength is $\frac{s_1+s_2}{f_1+f_2} = \frac{f_1}{f_1+f_2}\cdot\frac{s_1}{f_1} + \frac{f_2}{f_1+f_2}\cdot\frac{s_2}{f_2}$. It is an average of the two strengths, with positive weights that add up to 1. An average lies between the extremes.
:::

In the example, the strengths are 250 and 8.3, and the joint one is 18. Ask the supplier for the score before asking for a better alert. Often the better alert already exists, hidden behind the cut-off. How to choose the cut-off belongs to [aula:limiar].

## A second look is worth what it separates
The bank chose to ask the customer. Why does that work, if it is "only one more step"? Write the chances as odds, in the form of Bayes' rule that [aula:probabilidade] presents: new odds = old odds × strength of the signal.

To begin with: 10 frauds to 9,990 legitimate. The alert multiplies those odds by $0.90/0.05 = 18$ and delivers 9 to 499.5. Suppose that 95 in every 100 honest customers confirm on their phone, and that a fraudster never can. These numbers are invented. "Did not confirm" multiplies the odds by $1/0.05 = 20$. That leaves 9 frauds to 25 legitimate. Marisa's queue falls from 509 to 34, and in it one in four is fraud.

| Stage | Frauds | Legitimate | Frauds in every 100 |
|---|---|---|---|
| Every purchase | 10 | 9,990 | 0.1 |
| The alert went off | 9 | about 500 | 1.8 |
| Did not confirm | 9 | about 25 | 26 |

The cheap step did more than any swap of alert in the previous table with mistakes at 1%. And 25 honest people were left over in every 10,000. No signal, no battery, no app. Are they the same 25 every week? The next section shows why that question decides whether the sum holds.

## Redoing it by group: two cities in a tie
By 30 January 2021, Manaus and Rio de Janeiro had almost the same Covid-19 mortality: 253.6 and 253.2 deaths per 100,000 people. Gulnar Azevedo e Silva, Beatriz Jardim and Paulo Lotufo opened the figure by age [@azevedo2021]. The preliminary version of the article carries the full table [@azevedoprev2021, p. 13]. The program redoes the sum with it.

```python rodar
ages = ["0-9", "10-19", "20-29", "30-39", "40-49"]
ages += ["50-59", "60-69", "70-79", "80+"]
deaths = {
    "Manaus": [25, 19, 74, 245, 546, 889, 1457, 1342, 1032],
    "Rio": [30, 28, 153, 458, 1038, 1982, 3822, 4451, 5122],
}
people = {
    "Manaus": [355277, 395462, 405722, 377118, 303661] + [197099, 115258, 49724, 20259],
    "Rio": [806837, 835964, 987608, 1054322, 966380] + [819557, 673903, 382978, 220266],
}


def rate(city, weights):
    total = 0
    for d, n, w in zip(deaths[city], people[city], weights):
        total += d / n * w
    return 100_000 * total / sum(weights)


print("age      Manaus     Rio   (deaths per 100,000)")
for i, band in enumerate(ages):
    a, b = (1e5 * deaths[c][i] / people[c][i] for c in people)
    print(f"{band:6}{a:9.0f}{b:8.0f}")
print()
print("total, with the ages of each city:")
print({c: round(rate(c, people[c]), 1) for c in people})
for ref in people:
    print(f"both with the ages of {ref}:")
    print({c: round(rate(c, people[ref]), 1) for c in people})
```

In **all** nine age bands, mortality was higher in Manaus. Above the age of 50, about double. The tie in the total was born of the mix: people over 60 were 8.4% of the population of Manaus and 18.9% of Rio's [@azevedoprev2021, p. 6]. A young city with a high risk tied with an old city with a lower one.

The last two lines carry out **direct standardisation**: they apply the ages of a single city to both. With either of the two, Manaus comes out at more than double. The study used a third reference, the population of Brazil, and reached 412.5 against 195.7.

```svg alt="Crude rate: Manaus 253.6 and Rio 253.2; with the same ages: Manaus 412.5 and Rio 195.7" legenda="Above, each city with its own ages. Below, both with the ages of Brazil. Data from Azevedo e Silva, Jardim and Lotufo, 2021."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Covid-19 deaths per 100,000 people</text><text x="16" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">crude rate: a tie</text><rect x="16" y="68" width="177.5" height="28" rx="4" fill="#facc15"/><text x="24" y="88" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Manaus</text><text x="201.52" y="88" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">253.6</text><rect x="16" y="104" width="177.2" height="28" rx="4" fill="#6aaeff"/><text x="24" y="124" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Rio</text><text x="201.24" y="124" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">253.2</text><text x="16" y="162" font-size="15" fill="#a9b7c6" text-anchor="start">with the same ages (Brazil, 2020)</text><rect x="16" y="174" width="288.8" height="28" rx="4" fill="#facc15"/><text x="24" y="194" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Manaus</text><text x="312.75" y="194" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">412.5</text><rect x="16" y="210" width="137.0" height="28" rx="4" fill="#6aaeff"/><text x="24" y="230" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">Rio</text><text x="160.99" y="230" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">195.7</text></svg>
```

There was no reversal here, and for that reason the example is more useful than the classic one. Nobody is astonished by a tie. The figure for Manaus was already terrible, and even so it **hid** half the problem. Between other state capitals the order did change: Rio appeared well above Porto Velho on the crude rate, 253.2 against 173.0, and well below on the standardised one, 195.7 against 304.8 [@azevedoprev2021, p. 12].

::: exemplo The bookshop, standardised
Give both couriers the same mix: half near, half far. A scores $0.5 \times 90 + 0.5 \times 60 = 75\%$. B scores $0.5 \times 85 + 0.5 \times 50 = 67.5\%$. With the mix the bookshop expects next year, say 70% near, A scores 81% and B, 74.5%. That last figure is the one for the contract: it answers "what would each one do with **our** work?".
:::

## The alert's card, filled in
The leaflet brought two numbers. This card brings the ones that were missing and fits on half a page. The values come from the case.

| Field | Example |
|---|---|
| What counts as a case | Fraud confirmed by investigation, up to 60 days later |
| Where and when it was measured | Online purchases, March, 10,000 drawn at random |
| How often the case happens | 10 in 10,000 |
| Of every 100 cases, it flags | 90 |
| Of every 100 legitimate ones, it flags | 5 |
| **Of every 100 alerts, cases number** | **2** |
| Do not use alone where there is less than | 1 case for every 18 legitimate |
| What an alert authorises | Asking the customer; never blocking without a second piece of evidence |
| Anyone flagged by mistake calls | (phone number, with opening hours) |
| Measure again in | Three months, or sooner if the public changes |

The line in bold is the only one that whoever picks up the phone needs to know by heart. The second from last is the one that the person at the chemist's counter looked for and did not find.

# linhas
## First line: where does the "10 in 10,000" come from?
The sheet starts with the frequency already known. In life, it is the most uncertain line. There are four routes, and each goes wrong in its own way.

| Route | How it goes wrong | In which direction |
|---|---|---|
| Counting confirmed frauds | It sees only what somebody looked for or contested | Too low |
| Drawing cases at random and investigating them all | Few positives in the sample | Either |
| Using a figure from elsewhere | Another public, another definition | Unknown |
| Working it out from the volume of alerts | It depends on knowing $f$ precisely | It can be far off |

The last one is tempting, because the volume of alerts is free. If the alert flags a share $a$ of purchases, then $a = ps + (1-p)f$. Isolate $p$:

$$ p = \frac{a - f}{s - f}, \qquad s \neq f $$

This is the correction that Walter Rogan and Beth Gladen published in 1978, with the warning that the frequency of positive tests is a poor estimate of the frequency of disease [@rogan1978]. At the bank, $a = 5.085\%$. With $f$ at exactly 5%, the result is $p = 0.1\%$, the right value. Now suppose the true false alarm rate is 4.5%, not 5%. The same sum gives 0.68%, almost seven times more fraud. **Half a point of doubt in the false alarm rate becomes a crowd of imaginary frauds.** When the event is rare, the volume of alerts measures the false alarm, and hardly anything else.

For that reason, set aside a small part of the team's work for cases **drawn at random**, including among the purchases the alert let through. It is the only source that does not depend on the alert itself. It is costly and looks like waste, since almost everything will be normal. It is the price of knowing the first line.

## Second line: which group does this person belong to?
"In general, 1 in 1,000." And among online purchases? At night? For an amount ten times the usual? Each slice has its own base rate, and the same purchase belongs to all of them. Choosing the slice is choosing the answer.

Two forces pull in opposite directions. The more specific group seems fairer to the case. But it has less data, and the rate wobbles. At the extreme, "purchases by this person, in this shop, at this hour" has one case and no frequency.

The statistician Philip Dawid set out the criterion in a statement for a court: if a rate is relevant, it should be tailored, as closely as possible, to **all** the characteristics of the case, not to the three that a study picked out. And choosing the characteristics by looking at the same data that will give the rate exaggerates its precision [@dawid, par. 7 to 10].

A working rule, from this lesson: use the narrowest slice that (1) has enough cases for the rate not to double from one month to the next, (2) was chosen **before** seeing the result and (3) can be explained to the person affected without embarrassment. The third condition removes slices that hit the mark by routes nobody would defend out loud, such as the neighbourhood where someone lives.

## Third and fourth lines: 90 and 5 are not properties of the alert
The solution to the exercise in "Your turn" ends with a caveat: the sum assumes that 90% and 5% stay the same in the other set. Research shows that this assumption tends to fail.

Mariska Leeflang and colleagues examined 23 meta-analyses of diagnostic tests, with 416 studies. Within one review, between the place with least disease and the place with most, sensitivity or specificity changed by 0 to 40 percentage points. The change was statistically clear in 8 of the 23 [@leeflang2013]. Ten years later, Hassan Murad and colleagues repeated the question with 6,909 studies from 552 meta-analyses. Where there was more disease, the test caught more ill people **and** flagged more healthy ones. Between the quarter of studies with least disease and the quarter with most, the odds of catching rather than missing an ill person were multiplied by 1.47, with a 95% interval from 1.37 to 1.58. The odds of clearing rather than flagging a healthy one were multiplied by 0.47, from 0.44 to 0.51 [@murad2023].

The definition of $s$ and $f$ does not mention $p$. Why do they move together? The authors point to the **spectrum**: places with a lot of disease tend to receive more severe cases, which any test sees, and healthy people with similar symptoms, which any test confuses [@murad2023]. The frequency does not cause the change. Both have the same origin, which is the kind of people who arrive there.

Take that to the bank. The alert's second use was on purchases **already suspicious for another reason**. The frauds in that set may be the most glaring ones. And the legitimate purchases are the odd ones: the trip, the expensive present, the tyre in the small hours. They are the very ones the alert flags. To see the size of the effect, apply the study's two ratios to the alert. It is an illustration, because nothing guarantees that fraud behaves like disease. Coverage would go from 90% to 93%. The false alarm rate would go from 5% to 10%. Instead of 67 hits in every 100 alerts, there would be 51.

::: definicao Local validity
An alert's pair $(s, f)$ belongs to the set in which it was measured. If the public, the channel, the season or the earlier filter changes, the pair is an **assumption** until it is measured again.
:::

## The word missing from the sheet: "independent"
The alert went off twice for the same customer. Has the evidence doubled?

If the two alerts were independent, yes. Among 9,990 legitimate purchases, only $0.05 \times 0.05 = 0.25\%$ would be flagged twice, about 25. The frauds flagged twice would be 8.1 in 10. Precision would jump to 24 in every 100.

Now suppose that 4% of legitimate customers are **always** flagged: those who travel every week, those who buy for a team, those with a pattern the rule finds strange. The rest are flagged at random, in the proportion that keeps the overall 5%. Once the sums are done, about 401 legitimate purchases are flagged twice, not 25. The precision of the second alert is 2 in every 100. **The same as before.** The second alert brought nothing, because it asked the same person the same thing.

::: teorema Repeating a question does not replace a new one
Let $f_2$ be the share of legitimate cases flagged both times. Then $f_2 \ge f^2$ whenever the chance of being flagged varies from person to person and the alerts are independent **given** each person's characteristics. Equality holds only if everyone has the same chance.
:::

::: demonstracao
Let $X$ be the chance that a legitimate person, drawn at random, is flagged in one alert. Then $f = E[X]$ and, by independence within each person, $f_2 = E[X^2]$. The variance $E[X^2] - E[X]^2$ is never negative, so $f_2 \ge f^2$. It is zero only when $X$ is constant.
:::

Confirmation by phone works because it asks **something else**. A second model trained on the same data asks almost the same thing. Before adding up pieces of evidence, ask: "if the first was wrong about this person, does the second have a reason of its own to be right?".

## The mix you choose changes the size and, sometimes, the order
Redoing it by group calls for a common mix. Which one? When one side wins in every group, the choice does not change the winner.

::: teorema Equal weights keep whoever wins everywhere in front
If $a_g \ge b_g$ in every group, with $a_g > b_g$ in at least one group of positive weight, then $\sum w_g a_g > \sum w_g b_g$ for the same weights $w_g \ge 0$.
:::

::: demonstracao
The difference between the sums is $\sum w_g (a_g - b_g)$. No term is negative, and at least one is positive.
:::

When nobody wins everywhere, the mix decides. Suppose a third courier, C, with 95% near and 45% far. Against A, which scores 90% and 60%, C wins near by 5 points and loses far by 15. With a share $w$ of near deliveries, C's advantage is $5w - 15(1-w)$, positive only if $w > 0.75$. A business that delivers 80% near should hire C. One that delivers half, A. **Both answers are right**, and publishing one of them without stating $w$ misleads half the readers.

For that reason, a standardised figure always carries the name of its reference: "with the population of Brazil in 2020", "with our expected mix". Without the reference, it means nothing. And it is not the mortality of any place: it is the answer to an imaginary question. To plan hospital beds, use the crude rate. To compare the risk, the standardised one.

## The alert improved in each channel and got worse overall
Now the two halves of the lesson meet in a single number. In April, Célio tunes the alert. On the website, precision rises from 15 to 16 in every 100. In the app, it rises from 2 to 3. The monthly report shows that overall precision **fell**, from 12.4 to 5.6. The board asks what he broke.

| | Website: right out of alerts | App: right out of alerts | Total |
|---|---|---|---|
| March | 60 of 400 (15%) | 2 of 100 (2%) | 62 of 500 (12.4%) |
| April | 16 of 100 (16%) | 12 of 400 (3%) | 28 of 500 (5.6%) |

He broke nothing. Purchases moved to the app, where fraud is rarer. An alert's precision is an average weighted by channel, and each channel carries its own base rate. When the mix moves, precision moves with it, and a dashboard with a single line accuses the person who worked well.

The repair is the usual one: show it by channel, with counts, and standardise if you need a single number. With half the alerts in each channel, March would have 8.5% and April, 9.5%. The numbers are invented, and the situation is common whenever a product changes place.

The opposite holds too. An alert can "improve" without anyone touching it, because fraud went up. In the month of a new scam, precision rises, the supplier celebrates, and the bank is worse off. **Do not reward or punish anyone for an alert's precision without looking at that month's base rate.**

## The direction changed, and certainty did not come with it
The first pass concluded that courier A is better in both cases. Look at the sizes: 40 deliveries in one of the groups on each side. How much of this is chance?

With the normal approximation for the difference between two proportions, the 95% intervals look like this:

| Comparison | A minus B | 95% interval |
|---|---|---|
| Total | −12 points | from −21 to −3 |
| Near | +5 | from −6 to +16 |
| Far | +10 | from −7 to +27 |
| Standardised, half and half | +7.5 | from −3 to +18 |

There is an irony here. The total, which answers the wrong question, is the only one with an air of certainty. The right comparisons still admit a tie. Splitting into groups corrects the bias and pays for it in precision, because each piece has fewer cases.

What should the bookshop do? Dropping the sentence "we will keep B" is justified: its reason has vanished. Stating "A is better" is not, yet. The next step is cheap: for two months, draw lots for which courier receives each parcel, within near and within far. The draw evens out the mixes with no sums at all, and it also answers for the differences nobody wrote down.

# quebre
## A court heard "1 in 73 million"
In England, at the end of the 1990s, a mother was tried for the deaths of two baby sons. A doctor, as an expert witness, said that the chance of two natural sudden deaths in a family like that one was 1 in 73 million. She was convicted, and the first appeal upheld the conviction. In January 2002, the president of the Royal Statistical Society wrote to the Lord Chancellor, the minister responsible for the courts, to say that the calculation was invalid [@rss2002].

The case brings together this lesson's three mistakes in one sentence.

**Invented independence.** The number came from squaring a rate of 1 in 8,543. That holds only if the second death has nothing to do with the first. Siblings share genes, a home and habits. The letter says there are strong reasons for supposing the assumption is false [@rss2002, p. 1]. It is the case of the customers who are always flagged, with lives in place of purchases.

**A group chosen afterwards.** The characteristics that defined "a family like that one" were taken from the same data that gave the rate [@rss2002, p. 1].

**A swapped denominator.** Part of the press read the number as the chance that the deaths had been accidental. The name for that is the **prosecutor's fallacy**: using how rare the evidence is, assuming innocence, as if it were the chance of innocence. The letter recalls what was missing: two natural deaths are very rare, and two murders in the same family are too. What matters is the comparison between the two rarities [@rss2002, p. 1].

Dawid's statement for the defence shows the absurdity with the same recipe. In 1996, 14 babies were classified as murdered in their first year of life, among 649,489 live births. Square that, as the expert did, and the chance of two deaths by murder comes out at 1 in 2.15 billion [@dawid, par. 16]. By the logic of the trial, murder would be "ruled out" even more firmly. We redid the sum: it works with 14, although one line of the statement has 4 by a typing slip.

His way out is counts. With numbers declared to be an **illustration**, imagine 150 million identical families: 30 would have two natural deaths and 10, two murders. With no other evidence, of the 40 families, three in every four are innocent. The medical evidence comes in afterwards, multiplying those odds [@dawid, par. 18 to 21].

::: limite What this section does not say
It deals with the statistics of the trial, not with how the children died. The mother was freed in a further appeal, in 2003 [@fenton2016]. Norman Fenton and colleagues enter a caveat about those who exposed the errors: comparing only two explanations, natural deaths or murders, also simplifies, because they do not exhaust what may have happened [@fenton2016]. Applying these sums to a real case is work for expert witnesses and lawyers.
:::

## The opposite mistake exists too
William Thompson and Edward Schumann gave a name, in 1987, to the prosecutor's mistake and to its mirror image, the **defence attorney's fallacy**. It sounds like this: "the blood type at the scene exists in 1% of people; in a city of a million, that is 10,000 suspects; so the evidence is worth nothing". The error is to throw away the other evidence. Before the test, the defendant was one of the few with motive and opportunity, not one in a million. The evidence multiplied those odds by a hundred.

In two experiments with students, most missed the mistake in at least one of the two arguments. The format tipped the scales: conditional probabilities favoured the prosecution; incidence percentages, the defence [@thompson1987].

The mirror image turns up in companies as an excuse. "98% of the alerts are false, so let us ignore them all." An alert of 2% multiplied the suspicion by 18. It is not enough to block. It is enough to ask a cheap question.

## Two true numbers about the same camera
The London police published a report on live facial recognition, from September 2024 to September 2025. The cameras examined 3,147,436 faces, gave 2,077 alerts, and 10 were false. The force announced a failure rate of 0.0003%, which divides 10 by all the faces. The news report we read did the other division: 10 by 2,077, or 0.48% of the alerts [@register2025].

Both numbers are right, and they answer two different people. Someone walking down the street wants the first: "what is the chance that the camera accuses me for nothing?". Someone standing next to the officer wants the second: "now that it has gone off, what is the chance that it is a mistake?". The distance between them is more than fifteen hundredfold.

Compare it with earlier trials by the same force. Two researchers from the University of Essex followed six operations between 2018 and 2019 and counted 42 matches, of which they could confirm 8 [@register2019]. That is 19%, against more than 99% now. The technology changed, the limits changed, and so did the way of counting. One thing can be said with this lesson's sum. There were about 6.6 confirmed alerts for every 10,000 faces. With a base like that, a 5% false alarm rate would give some 157,000 mistakes in a year. What made the use possible was bringing the false alarm down, as the theory predicted.

Three questions remain unanswered in those divisions. **How many wanted people went by with no alert?** Neither number says. **Does the mistake fall equally on everyone?** Of the 10 false alerts, 8 were about Black people; the police say the difference is not statistically significant [@register2025]. With ten cases, almost nothing would be: the sample is too small to accuse and too small to reassure. **Is it worth watching three million faces?** That is not a base-rate question. In Brazil, a master's dissertation on the project in Bahia concluded that the policy is useful and recorded, at the same time, the lack of specific rules and the disrespect for privacy and data protection [@santosfilho2024].

## Examining everyone looks careful and manufactures suspects
Money goes missing from the tills of a chain of shops. Someone suggests putting the 1,000 employees through an honesty test "with 90% accuracy". Suppose 10 are guilty. The test points to 9 of them and also to 99 of the other 990. Of every 100 people pointed at, 92 are innocent, with a name, colleagues and a career.

The warning is not new. Bar-Hillel already cited, in 1977, criticism of using the polygraph on a company's entire staff, when only a fraction would be guilty, and of detaining "dangerous" people, since violence is rare and most of those detained would be harmless [@barhillel1977, p. 1-3].

What changes the result is not a better test. It is the order of the work. An investigation that starts from the fact, which till, which day, who had access, arrives at five people. There the base rate is one in five, and modest evidence helps. Whoever starts by testing everyone picks the worst possible base rate and spreads suspicion along the way. Before any test on people, talk to the legal and HR teams: there are limits of law and of respect that this sum does not see.

The rule holds for the bank's alert, for baggage checks and for the program that looks for leaks in every email: **narrow first, test afterwards**.

## Rarity tires the person who looks
Marisa's sum assumes that she examines the hundredth alert with the attention of the first. Jeremy Wolfe, Todd Horowitz and Naomi Kenner tested visual searches similar to X-ray checks of baggage. When the target hardly ever appears, people stop seeing it **when it does appear** [@wolfe2005].

This creates a second loss, which the formula does not have. An alert with many mistakes makes Marisa find one fraud in every 57 calls. After weeks of that, she calls faster, accepts the first explanation and lets the ninth fraud go. The precision of the **system** falls below the precision of the alert. The step to fraud investigation is our inference; the experiment was with images.

And the machine may reinforce human neglect. Nick von Felten and colleagues gave 46 people an artificial intelligence aid for classifying diseases, trained on balanced or unbalanced data. With the unbalanced model, people calibrated their trust less well, and the model's bias and human neglect of the frequency added up [@vonfelten2026]. It is a small study, in a preliminary version.

Three measures that do not depend on willpower: limit the queue per day, mix in cases drawn at random whose result is already known, to measure attention, and tell Marisa, every week, how many frauds the queue held and how many she found.

## The alert that makes its own evidence
The bank measures the 90% with the frauds it **knows about**. It knows about those that someone contested and those the alert itself pointed out. A fraud that the alert does not see and the customer does not notice enters no sum at all, and coverage comes out too high.

The cycle gets worse when the model is trained again on those cases. It learns to recognise the frauds it already recognised. A dissertation from the University of São Paulo with real transactions from a Brazilian online shop lists three difficulties in this work: fraud changes its behaviour, the cases are unbalanced and confirmation takes time to arrive. In it, updating the model every week cut spending on chargebacks by up to 30% [@cristovao2023]. Updating helps against change. It does not help against what was never seen. For that, only the random draw.

## The same test, with another weight depending on age
Renata Santos and colleagues, with data from Brazil's public health system from 2017 to 2019, estimated how many women receive a false alarm in screening mammography: 8.18 in every 100 between the ages of 40 and 49, and 6.06 in every 100 between 50 and 69. Of the 10,671 who reached the tissue test, 46.2% had a benign result, and the share was higher among the younger ones [@santos2023].

It is the whole lesson in one case. The test is the same. Among the younger women, the disease is rarer **and** the mistake is more common: both ingredients get worse together, as the section "Line by line" anticipated. A woman of 42 and one of 62 with the same report have not received the same news.

Notice what the study does not say. It estimates mistakes; it does not say whether screening saves more than it harms at each age. That balance has other pans, lives included. A decision about a test is between the person and whoever cares for them. What this lesson gives is the question to take to the appointment: "of every 100 women my age with this result, how many have the disease?".

## Equal justice for different groups has an arithmetical limit
A bank serves two groups. In the first, 10% default; in the second, 30%. Someone asks for three guarantees from the model that flags "high risk": that the flag means the same chance in both groups, that good payers are wrongly flagged in the same proportion and that bad ones escape in the same proportion.

::: teorema Three equalities do not fit together
Suppose two groups with different base rates, between 0 and 1, and an alert that is not perfect, with precision $v$ between 0 and 1. If $v$ and the coverage $s > 0$ are the same in both groups, the false alarm rate is different.
:::

::: demonstracao
From $v = \frac{ps}{ps + (1-p)f}$ comes $f = \frac{p}{1-p} \cdot \frac{1-v}{v} \cdot s$. With $v$ and $s$ equal, the last two factors are equal and positive. The first grows with $p$. Different base rates give different $f$.
:::

The relation is Alexandra Chouldechova's, in her study of instruments that predict reoffending [@chouldechova2017, eq. 2.6]. In the example, with $v = 0.5$ and $s = 0.6$ in both groups, good payers in the first are wrongly flagged in 6.7% of cases, and those in the second, in 25.7%.

The theorem absolves nobody. It says that, with different rates, you have to **choose** which equality to keep and own up to who pays for the other. And it leaves the earlier question untouched: why are the rates different, and who measured them? The criteria and their defenders are in [aula:justica].

## Who gains from the wrong denominator
So far, the mistake has looked like carelessness. Sometimes it has an owner. This section is the lesson's own reading, not a study's result.

**Whoever sells** shows coverage because it is the same at any client and looks good in the leaflet. Precision depends on the client, has to be measured and comes out small. A leaflet saying "2 in every 100" would sell less, even though it is the more honest one.

**Whoever bought** defends the purchase. Admitting that 98 in every 100 alerts are mistakes sounds like admitting a bad buy, although it is not.

**Whoever is measured** by the fraud that got through, and never by the customer who was blocked, will prefer to block. The harm of a wrong block falls on someone who is not in the meeting and rarely complains in writing.

**Whoever pays** is the person flagged, and those with fewer ways out pay more: a single card, little phone credit, fear of arguing with the bank.

The correction is a matter of design too. Put in the same report, in the same type size, the frauds avoided and the customers bothered. Invite whoever handles the complaints to the meeting. And, in the contract with the supplier, swap the promise of coverage for three: coverage **measured here**, false alarms **measured here** and the right to test with data drawn at random. The clauses are in [aula:clausulas]; the test before signing, in [aula:duedil].

## Research and A/B tests are alerts too
"Significant result" is an alert that goes off 5% of the times when there is nothing there. John Ioannidis did the sum in 2005. How often a finding is right depends on how many of the ideas tested are true [@ioannidis2005].

Bring that to your product team. Of every 100 changes tested, 10 really work. The test finds 80% of those that work and is wrong about 5% of the others. That is 8 hits and 4.5 mistakes: 64% of the "wins" are real. If only 1 in 100 ideas works, the figure falls to 14%. The article is a model with assumptions, not a measurement of how many studies are wrong. Its title promises more than the calculation delivers. The safe use is your team's: the more weak ideas go through the test, the less each win is worth.

## Bayes' rule can become another leaflet
After this lesson, it is tempting to answer everything with the formula. Three cautions.

**Invented numbers with a precise look.** "Let us say the base rate is 1%" can decide the whole conclusion. If nobody has measured it, show the result with 0.1%, 1% and 10%, and say at which one the decision changes.

**The base rate as a sentence.** "Fraud is higher in this neighbourhood, so this customer is suspect" uses a true frequency to treat a person by what the neighbours did. The sum says what is probable. It does not say what is fair to demand of someone who did nothing.

**The sum in place of the way back.** Under Brazilian law, a person may ask for a review of decisions taken **solely** by automated processing of personal data that affect their interests, including consumer and credit profiles [@lgpd, art. 20]. Blocking on every alert, with nobody looking, may fall under it. Whether it does is a question for the legal team. The person's route is in [aula:revisaohumana].

# agora
## Exercises, from the division to the proof
::: exercicio 1. Repair three sentences
Each sentence below swaps or hides a denominator. Rewrite it with counts and say whom the corrected sentence serves. (a) "The test is 97% accurate." (b) "Only 0.1% of bags cause a problem." (c) "Eight in ten of those who failed missed classes; missing classes makes you fail."
:::

::: solucao
(a) It fails to say 97% of what: of the ill, of the healthy, of everyone? A complete version: "of 100 ill people, the test flags 97; of 1,000 healthy ones, it flags 30 by mistake; here, 5 in every 1,000 people have the disease". It serves whoever receives the result.

(b) The definition of a problem and the unit are missing. "In 10,000 bags examined, 10 were opened and 1 had a banned item." It serves whoever sizes the team.

(c) The sentence gives absentees **among** those who failed. To speak of the risk of missing classes you need the opposite: failures among absentees and among regular attenders. "Of the 40 who missed classes, 8 failed; of the 160 regular attenders, 2." The numbers are invented and match the original sentence: 8 in 10 who failed. Even so, the cause is not proved; see [aula:causa].
:::

::: exercicio 2. The factory camera
A camera examines 20,000 parts a day. Forty have a crack. It catches 95% of the cracked ones and wrongly rejects 1% of the good ones. Of every 100 rejected, how many have a crack? From what frequency of cracks is the camera right more often than wrong?
:::

::: solucao
There are 38 cracked parts rejected and 1% of 19,960, about 200 good ones. $38/238 \approx 16\%$: of every 100 rejected, 16 have a crack. The break-even point is $p/(1-p) = 0.01/0.95$, or $p \approx 1.04\%$. Today cracks affect 0.2%. The camera is fit for setting parts aside for a second examination, not for throwing parts away.
:::

::: exercicio 3. Two clinics
The target is to see people within 30 minutes. Clinic X met it for 45 of 50 urgent cases and 120 of 250 routine ones. Clinic Y met it for 170 of 200 urgent cases and 40 of 100 routine ones. Work out the totals, redo them by group and standardise for a town where a third of visits are urgent.
:::

::: solucao
Totals: X, 165 of 300, 55%; Y, 210 of 300, 70%. By group: urgent, 90% against 85%; routine, 48% against 40%. X wins both. Standardised: X scores $(90 + 2 \times 48)/3 = 62\%$; Y, $(85 + 2 \times 40)/3 = 55\%$. The total rewarded Y for receiving more urgent cases, which both see quickly. Before concluding that X works better, ask whether "urgent" means the same thing at both doors.
:::

::: exercicio 4. How much fraud is there here?
An alert flags 3% of invoices. Coverage is 80%. The false alarm rate is "between 2% and 2.9%", according to whoever maintains it. Estimate the share of fraudulent invoices and say what you would report.
:::

::: solucao
With $f = 2\%$: $p = 0.010/0.780 \approx 1.3\%$. With $f = 2.9\%$: $p = 0.001/0.771 \approx 0.13\%$. A tenfold difference. The honest report: "the volume of alerts is compatible with fraud in one invoice in 77 and in one in 770. To know, we need to investigate a random sample". Giving the midpoint would be making it up.
:::

::: exercicio 5. Two pieces of evidence or one?
In a set with 1% of cases, signal A has 90% coverage and a 5% false alarm rate. Signal B has the same numbers. Both went off. Work out the precision (a) if the errors are independent; (b) if B always repeats A. What data would you ask for to find out which world you are in?
:::

::: solucao
Each signal multiplies the odds by 18. The initial odds are 1/99. (a) $\frac{1}{99} \times 18 \times 18 \approx 3.27$, or 77%. (b) B adds nothing: $\frac{18}{99}$, or 15%. The data: among **known legitimate** cases flagged by A, what share does B flag too? Close to 5%, world (a). Close to 100%, world (b). Ask the same question among the true cases.
:::

::: exercicio 6. Prove it: rarity beats any coverage
Fix $f > 0$. Show that, when $p$ tends to zero, the alert's precision tends to zero, however good $s$ is. Then show that, to keep precision at a half or more, $f$ cannot exceed $\frac{p}{1-p}$.
:::

::: solucao
The precision is $\frac{ps}{ps + (1-p)f}$. As $s \le 1$, the top is no more than $p$. The bottom is at least $(1-p)f$. So the precision is no more than $\frac{p}{(1-p)f}$, which tends to zero with $p$, because $f$ is fixed.

For a precision of at least a half, $ps \ge (1-p)f$, or $f \le \frac{p}{1-p}\,s \le \frac{p}{1-p}$. With 1 fraud in 1,000, the false alarm rate has to stay at about 0.1% or less, even if coverage is perfect. That limit applies before you buy any alert.
:::

::: exercicio 7. Prove it: which mixes make B look better
At the bookshop, A scores 90% near and 60% far; B, 85% and 50%. Let $u$ be A's share of near deliveries and $v$ be B's. For which pairs $(u, v)$ does B's total exceed A's? Is there a $u$ beyond which B never does?
:::

::: solucao
A's total is $60 + 30u$. B's is $50 + 35v$. B is ahead when $35v > 10 + 30u$, or $v > \frac{10 + 30u}{35}$. In the case, $u = 0.2$ gives $v > 0.457$, and B had $0.8$. As $v \le 1$, we need $10 + 30u < 35$, that is, $u < \frac{5}{6}$. If A receives five sixths or more of near deliveries, B does not overtake it with any mix. The reversal depends on **both** mixes, not only on the mix of whoever looks worse.
:::

## A qualifying case: the university's text detector
The case is invented. Horizonte University bought a program that flags coursework "probably written by artificial intelligence". In the first term, 4,000 pieces of work went through it and 620 were flagged. The vice-chancellor's office drafted the rule: "flagged work receives a mark of zero". You receive the folder the day before.

**From the supplier.** "Detects 88% of machine-generated texts, with only 2% false positives", measured on 500 essays of each kind, chosen by the supplier.

**From the library.** A librarian ran 200 pieces of work from 2015, before these tools existed, through the program. Eighteen were flagged.

**From an anonymous survey.** Ten per cent of students said they had handed in at least one piece of work written mostly by a machine.

**From the course office.** "It is far more. Some 40%."

**From the vice-chancellor's office.** "The North campus has 17.5% flagged, and the South, 13.5%. The North has an honesty problem."

| | Technical reports | Essays |
|---|---|---|
| North | 308 flagged of 1,400 | 42 flagged of 600 |
| South | 150 flagged of 600 | 120 flagged of 1,400 |

Write a two-page opinion: what the numbers allow you to say, what the rule would do, what you recommend and what still has to be measured.

::: solucao A defensible answer, with comments
**The false alarm rate here is not the leaflet's.** Eighteen in 200 is 9%, not 2%. The sample is small: the 95% interval runs from about 6% to 14%. It does not touch 2%. The likely reason is the spectrum: the supplier chose its own texts.

**How many of those flagged used a machine?** The volume flagged is 15.5%. With $f = 9\%$ and $s = 88\%$, the estimated frequency is $(0.155 - 0.09)/(0.88 - 0.09) \approx 8\%$. It is consistent with the 10% of the anonymous survey, although that counts students, and the program, pieces of work. Precision would be $0.082 \times 0.88 / 0.155 \approx 47\%$. Of the 620, some 330 would belong to people who wrote their own text. With the supplier's 2%, precision would be 89%, and even then about 70 people would get zero without fault.

**The doubt is large, and the opinion has to show it.** With $f = 13.8\%$, the frequency would fall to 2%, and only 13 in every 100 flagged would have used a machine.

**The course office's 40% does not fit the data.** With 88% coverage, 40% use would give at least 35% flagged. There were 15.5%. Either use is much lower, or coverage is far worse than the leaflet says. It is worth saying this with respect: the impression may come from a few classes.

**The North does not have "an honesty problem".** Reports: North 22%, South 25%. Essays: North 7%, South 8.6%. The South is flagged more in both types. The North writes more reports, which have standard phrases, and the program flags more reports. With an equal mix, half and half, it would be 14.5% and 16.8%. Nor should the South be accused: flagged does not mean guilty, and the difference is small.

**The rule.** A mark of zero for all flagged work would punish hundreds of innocent people, with no defence. Recommendation: the flag does not count as evidence and does not appear on anyone's record. At most, it may open a conversation in which the person shows drafts and explains the text, with someone who does not decide alone. For everyone, and not only for those flagged, ask for intermediate stages of the work.

**What still has to be measured.** False alarms by type of text and by group: those who write in a second language, those who use reading support, those who follow a strict template. Coverage with machine-made work on **this** course. And the question that no measurement answers: what did we want the student to learn?

**Where a good answer may differ.** Switching the program off altogether is defensible: a conversation opened by a 47% signal is already an embarrassment. Keeping it only for essays, where the alarm seems lower, is defensible too, provided it is measured first.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| False alarm | Uses the 2% | Uses the 9% | Gives the interval and explains why the supplier's differs |
| Precision | "The program is 9% wrong" | Works out 47% | Shows how the result changes with $f$ and says what does not change |
| Base rate | Picks one source | Estimates it from the volume | Confronts the three and shows that 40% does not fit |
| Campuses | Repeats the vice-chancellor's office | Redoes it by type | Standardises and refuses to accuse the South |
| People | Speaks of "cases" | Counts the innocent | Proposes a route for defence and names who may be hit hardest |

## A research project that fits in a term
**Question.** Does a sheet with counts, delivered with the alert, change what a person **does**, and not only what they calculate?

**Why it is missing.** McDowell and Jacobs's meta-analysis ends by asking that "reasoning well" include the choices, and not only the right number [@mcdowell2017].

**Method.** Thirty analysts from a customer service team, with 40 fictional cases each. Draw lots, for each person, for the order of two formats: "alert with 90% detection" and "of every 100 alerts like this one, 2 are fraud". The decision is to block, ask or let through.

**Data.** The share of each action, by format, and how many legitimate purchases are blocked and how many frauds let through.

**Threats to validity.** A fictional case has no angry customer. Seeing both formats teaches the second. Thirty people from one company are not "analysts". Register the plan beforehand, with the difference that would matter.

**What would change the conclusion.** If the sum improves and the actions do not, the problem lies in the rules of the job, which punish a fraud let through and do not punish a wrong block. In that case the sheet is the wrong remedy.

# lembrar
## What is firm, what is reasonable and what is a bet
**Firm, because it is algebra.** An alert's precision depends on the base rate. Rarity limits any detector through the false alarm. Equal weights keep whoever wins in every group in front. Three equalities of justice do not fit together when the rates differ.

**Well measured.** Many educated people get the sum wrong on paper, in the same direction, decades apart [@manrai2014]. Counts help, and most still get it wrong [@mcdowell2017]. Sensitivity and specificity change with the place [@leeflang2013; @murad2023].

**Reasonable, with partial support.** Drawing the nesting of the groups and having people **calculate** with counts, instead of only reading them.

**This lesson's bet.** That a four-line sheet next to the alert improves decisions at work. Almost all the research we read was done with written problems, not with real queues.

## Three open questions and how to investigate each one
::: aberto Are there really two kinds of people?
Stengård and colleagues found one group that ignores the frequency and another that uses almost all of it [@stengard2022]. It is not known whether that is a trait of the person, of their schooling or of the type of problem. **Method:** measure the same people three times, months apart, with problems from their own profession. **Threat:** learning through repetition. **What would change it:** if a person switches group depending on the subject, train the subject, not the person.
:::

::: aberto How much of the effect of frequency is the effect of the public?
Murad and colleagues show the association between prevalence and test performance and point to the spectrum as a likely explanation, without being able to isolate it [@murad2023]. Outside health, we did not find in this search an equivalent study for fraud alerts. **Method:** in one company, measure $s$ and $f$ of the same alert in five channels, with a random sample in each. **Threat:** few frauds per channel give wide intervals. **What would change it:** if the pair stays stable, the table in the first pass holds without the caveat.
:::

::: aberto Does machine support correct neglect or add to it?
The study by von Felten and colleagues suggests that biases add up when the model learnt from unbalanced data, with 46 participants [@vonfelten2026]. **Method:** repeat it with professionals and show, in one of the arms, the model's **local** precision. **Threat:** participants who are too attentive because they are being observed. **What would change it:** if showing the local precision removes the sum of biases, the model card becomes part of the screen, not an annex.
:::

## What would make this lesson change its advice
If alerts with low precision led, in field measurement, to decisions as good as those with high precision, the worry about the tired queue would lose force. If the same sheet with percentages and the drawing of the groups matched the sheet with counts, the rule "count in whole numbers" would become "draw the groups".

## For Monday morning
1. Take an alert that your area receives. Write the four lines of the sheet. Put a question mark next to every number that nobody has measured.
2. Look for the break-even point, $f/s$. Write on the card: "do not use alone where there is less than one case for every so many".
3. Swap "the model is 95% accurate" for "of every 100 alerts, so many are true, **here**, in March".
4. Set aside five cases a week drawn at random, including among those the alert let through.
5. When two pieces of evidence agree, ask whether the second could have disagreed.
6. Before comparing two teams by a total, ask for the weights. If they differ, redo it with a single mix and write its name down.
7. Put the phone number for people flagged by mistake into the process before you switch the alert on.

**When not to use this.** If the harm of the event is enormous and checking is cheap, investigate every alert, however false they are: nobody wants a fire alarm that waits to be 50% certain. If you have no idea at all of the frequency, the formula only gives an air of rigour. Say "we do not know" and go and draw cases at random. And, in front of a person, the frequency of the group opens the conversation. It does not close it.
