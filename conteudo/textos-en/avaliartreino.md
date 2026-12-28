# ideia
## "Did it work?" is three questions in a single phrase
Sérgio asks whether the class worked and expects a yes or a no. Marta hears three questions, and each has its own kind of proof.

1. **Did anything change at work?** This calls for a measure of behaviour, before and after, in the same people.
2. **Did it change because of the class?** This calls for a comparison with what would have happened without it.
3. **Was it worth what it cost?** This calls for the two previous answers and a price.

The order is compulsory. A return worked out on the first question, skipping the second, gives a precise number about the wrong thing. It is the most common failure this lesson came across.

::: definicao Baseline, comparison and effect
The **baseline** is the measure taken beforehand, with the same ruler. A **comparison group** is made of similar people who went through the same period without the class. The **effect** is the difference between what happened to those who took the class and what would have happened to *those same people* without it. The second part is never observed. Every evaluation is a way of estimating it.
:::

The four-level model, where it came from and what is criticised in it, is in [aula:kirkpatrick]. What makes people carry what they learned into work, such as practice and support from managers, is in [aula:cursoaplicado]. Whether the course should change from one department to another belongs to [aula:trilhas]. What stays here is Marta's craft: *designing the measure and knowing which sentence it authorises*.

## A data course, evaluated in four ways
There is a real case so close to Marta's that it is worth telling in full.

The English health service created training so that hospital board reports would use charts that separate variation from change. The sessions lasted an hour and a half for board members and three hours for analysts, and used the hospital's own data. The behaviour could be seen by anyone: the reports are public, and you can count how many charts are of the kind taught.

**First way: ask.** Among the 33 participants who returned the form, the average score was 4.7 out of 5. Some 94% had learned something. **97%** intended to change what they did. All of them believed the hospital would improve [@schmidtke2024].

**Second: before and after.** In the seven hospitals trained, the share of charts of the new kind rose, on average, by **30 percentage points** [@schmidtke2024].

**Third: compare with those who did not take part.** An earlier study took ten hospitals that had done the training early and ten similar ones that had not. The difference in favour of the trained ones was **17 points**. The authors wrote that the result was not likely to come from a "tide" rising across the whole country, because the comparison group had hardly moved [@kudrna2022].

**Fourth: draw lots.** A team that included some of the same people invited 75 hospitals that were not yet using the charts. Sixteen accepted, and the draw decided who would be trained first. The trained ones rose by 30 points. Those who were waiting rose by **29** [@schmidtke2024].

```svg alt="Four cards from top to bottom. 97% say they will change. Plus 30 points after compared with before. Plus 17 points over similar hospitals. Plus 9 points in the trial by lot, with a range from minus 34 to 52" legenda="Read from top to bottom: each line uses a stronger comparison than the one above. The training is the same. What shrinks is what can be claimed for it. The third line comes from an earlier study, with other hospitals."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="10" y="12" width="380" height="50" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="24" y="34" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">They say they will change</text><text x="24" y="53" font-size="15" text-anchor="start" fill="#a9b7c6">32 of 33 people</text><text x="374" y="46" font-size="24" text-anchor="end" fill="#facc15" font-weight="700">97%</text><path d="M200 62V70" stroke="#475569" stroke-width="2"/><rect x="10" y="70" width="380" height="50" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="24" y="92" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">After minus before</text><text x="24" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">points, those trained</text><text x="374" y="104" font-size="24" text-anchor="end" fill="#facc15" font-weight="700">+30</text><path d="M200 120V128" stroke="#475569" stroke-width="2"/><rect x="10" y="128" width="380" height="50" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="24" y="150" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Hospitals that came forward</text><text x="24" y="169" font-size="15" text-anchor="start" fill="#a9b7c6">points over similar ones</text><text x="374" y="162" font-size="24" text-anchor="end" fill="#facc15" font-weight="700">+17</text><path d="M200 178V186" stroke="#475569" stroke-width="2"/><rect x="10" y="186" width="380" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="24" y="208" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Hospitals drawn by lot</text><text x="24" y="227" font-size="15" text-anchor="start" fill="#a9b7c6">points: from −34 to 52</text><text x="374" y="220" font-size="24" text-anchor="end" fill="#fb8b8b" font-weight="700">+9</text></svg>
```

The training was the same. The conclusion went from "nearly everyone will change" to "we cannot say it made a difference". Anyone who had stopped at the first, second or third way would have had a handsome, sincere and mistaken report.

Two wrong readings need to be avoided. The study **did not prove that the training is useless**. The range around the difference goes from −34 to 52 points: a large effect fits in there, and so does a bad one. And the waiting hospitals were not standing still. The national campaign reached everyone, the others' reports were public, and three of them were already showing the icons that only the training taught. The tide, which the first study had ruled out, appeared in the second.

## What a before and after mixes together
Why might 30 points be nothing? Because the rise has more than one source.

::: teorema What is inside a rise
Let $S$ be the average rise of those who took the class, $E$ the effect of the class on those people and $M$ the change they would have had without the class. Then $S = E + M$. If a comparison group rises by $C$, the difference between the rises is $S - C = E + (M - C)$, and it measures the effect if, and only if, $M = C$.
:::

::: demonstracao
Let $Y_0$ be the measure beforehand, $Y_1(1)$ the one afterwards with the class and $Y_1(0)$ the one afterwards without it, as averages over those who took the class. Then $S = Y_1(1) - Y_0$. Adding and subtracting $Y_1(0)$, $S = [Y_1(1) - Y_1(0)] + [Y_1(0) - Y_0] = E + M$. Subtracting $C$ from both sides gives the second equality, and $E + (M-C) = E$ exactly when $M = C$.
:::

The condition $M = C$ has a name: *parallel trends*. It says that, without the class, both groups would have changed by the same amount. It cannot be checked, because half of it never happened. It can be made plausible, and drawing lots is the best way known.

What lives inside $M$ in Marta's case? The manager who began to ask, as Gil told us. The new form, as Íris told us. One more month of practice in the job. And something less visible, chance, which the section "Predict" takes apart.

The typical size of the error is known. A compilation of 45 meta-analyses of psychological and educational programmes, taken up by Kevin Carlson and Frank Schmidt, compared designs. Studies with only a before and after gave an average effect of 0.76 standard deviations. Those with a comparison group gave 0.47. Carlson and Schmidt showed, for training, that most of the gap comes from the comparison group improving too and from scores being more spread out after the course, above all in knowledge tests [@carlson1999]. We read the abstract.

## Two traditions that hardly read each other
Training evaluation has two families, and they ask different questions.

**Work psychology** asks *what changed in the person and what helped*. In Brazil the tradition is strong and is centred on the University of Brasília. Ronaldo Pilati and Gardênia Abbad tested, with 2,966 people from seven organisations, a scale on which people themselves report the impact of training on their work. They found a coherent measure and asked for it to be improved [@pilati2005]. This family knows how to measure with care. As a rule it measures once, after the course, and on the word of those who took it.

**Economics** asks *how much of that is due to the training*. Andries de Grip and Jan Sauermann followed a call centre in the Netherlands. A draw decided who would take a week of training first, and the system recorded the length of every call. Performance rose by 10% [@degrip2012]. This family knows how to isolate the cause. As a rule it measures what the system already records, and says little about why it worked.

Marta needs both. From the first, the conversation with Íris, without which nobody would have known about the form. From the second, the wave that waits.

## What is known and what is repeated
| Common claim | What we found | Status |
|---|---|---|
| "Those who liked it will use it" | In the English case, 97% intended to change, and the difference from those who waited cannot be told apart from zero | contradicted in this case |
| "People can tell how much they learned" | The score people give themselves goes more with motivation and satisfaction than with measured learning | contradicted |
| "It rose after the course, so it was the course" | Meta-analyses show larger effects when there is no comparison group | contradicted |
| "Training works" | On average, yes, with enormous variation; in health care, the median was 4 points | measured |
| "The return can be calculated" | It can, when there is an isolated effect and a measure tied to money | rare |
| "A high return convinces the board" | An experiment with 143 managers found the opposite | contradicted in that study |

The following sections defend each line.

# imagine
## The tap is right about three things
The picture of the sink is right about where the proof is: outside the room, days later, in an object that anyone can look at. It is also right about what it does without. Nobody needs to ask the tap whether it feels repaired.

And it is right about a third thing, which goes unnoticed. The tap was dripping **before**. Without that memory, a dry tap says nothing about the class.

It misleads on two points.

**A tap does not mend itself.** People change without any class: they learn from colleagues, switch tasks, have a better month. If the taps in the neighbourhood stopped dripping on their own every summer, the association would also have to look at the homes of those who did not attend. That is what Marta's second wave does.

**Nobody goes to a class because of the neighbour's tap.** People who sign up for a repairs course already have tools, time and a liking for it. Comparing that person's home with the home of someone who did not sign up measures the course and measures the person, together. The section "Break it on purpose" shows how much that weighs, at a university with almost five thousand participants.

# preveja
## Five guesses that almost everyone gets wrong
### A net gain of three people may be luck
On Marta's sheet, four people started citing the source and one stopped. The balance is good. How much of it could chance explain?

Imagine that the class did nothing and that people sometimes cite and sometimes do not. Among the five who changed, each would have the same chance of changing one way or the other, like a coin. Five coins give a result of 4 to 1, or more lopsided, **38%** of the time. The program does this sum and another, about how many people would be needed.

```python rodar
from math import comb, ceil


def odds_of_chance(advanced, went_back):
    n = advanced + went_back
    larger = max(advanced, went_back)
    tail = sum(comb(n, k) for k in range(larger, n + 1)) / 2**n
    return min(1, 2 * tail)


print("advanced, went back -> chance of such a gap or larger")
for a, b in [(4, 1), (8, 2), (12, 3), (5, 0), (6, 0)]:
    print(f"   {a:2} and {b}: {odds_of_chance(a, b):.0%}")


def people_per_group(before, after):
    noise = before * (1 - before) + after * (1 - after)
    return ceil((1.96 + 0.84) ** 2 * noise / (after - before) ** 2)


print("gain looked for -> people in each group")
for gain in (4, 10, 20, 30):
    n = people_per_group(0.25, 0.25 + gain / 100)
    print(f"   {gain:2} points: {n}")
```

The first part is an old test, made for yes-or-no answers from the same people at two moments. It looks only at those who changed. Bento and Elza, who already cited, tell us nothing about change.

The second part is the one that surprises most. To have an 80% chance of noticing a gain of 30 points, you need 38 people per group. To notice 4 points, almost two thousand. And 4 percentage points is the median of what educational meetings achieved in health care, in a review with 215 studies [@forsetlund2021].

The consequence is uncomfortable and useful. **With 30 people per wave, Marta can only see a large effect.** A result of "no difference" does not mean that the class failed. It means that the ruler has wide marks.

### Those who did very badly improve on their own
Companies like to train the people with the worst scores. Then they measure the same people, and they go up. The course takes the credit.

::: teorema Regression to the mean
Two measures of the same person, with the same mean $\mu$, the same deviation $\sigma$ and correlation $r$ between them, follow a linear relationship: the expected average of the second, for those who scored $y$ on the first, is $\mu + r(y - \mu)$. If $r < 1$ and $y < \mu$, the second measure is expected to be higher than the first, though nothing has been done.
:::

::: demonstracao
The best line for predicting the second measure from the first has slope $\mathrm{Cov}/\sigma^2 = r\sigma^2/\sigma^2 = r$ and passes through the point $(\mu, \mu)$. So the expected value is $\mu + r(y-\mu)$. The expected change is $\mu + r(y-\mu) - y = (1-r)(\mu - y)$, which is positive when $r < 1$ and $y < \mu$.
:::

```svg alt="Lines link the first and second test. The three lowest scores rise and the two highest fall, all towards the average line" legenda="If you train only the lowest scorers and measure them alone, you see the red lines go up and thank the course. The drawing is schematic: part of every score is luck on the day."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M70 40V196M330 40V196" stroke="#334155" stroke-width="2"/><path d="M50 104H350" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 6"/><text x="200" y="96" font-size="15" text-anchor="middle" fill="#a9b7c6">average for all</text><path d="M70 178L330 147" stroke="#fb8b8b" stroke-width="3" opacity=".85"/><circle cx="70" cy="178" r="5" fill="#fb8b8b"/><circle cx="330" cy="147" r="5" fill="#fb8b8b"/><path d="M70 168L330 140" stroke="#fb8b8b" stroke-width="3" opacity=".85"/><circle cx="70" cy="168" r="5" fill="#fb8b8b"/><circle cx="330" cy="140" r="5" fill="#fb8b8b"/><path d="M70 186L330 150" stroke="#fb8b8b" stroke-width="3" opacity=".85"/><circle cx="70" cy="186" r="5" fill="#fb8b8b"/><circle cx="330" cy="150" r="5" fill="#fb8b8b"/><path d="M70 48L330 72" stroke="#34d399" stroke-width="3" opacity=".85"/><circle cx="70" cy="48" r="5" fill="#34d399"/><circle cx="330" cy="72" r="5" fill="#34d399"/><path d="M70 40L330 68" stroke="#34d399" stroke-width="3" opacity=".85"/><circle cx="70" cy="40" r="5" fill="#34d399"/><circle cx="330" cy="68" r="5" fill="#34d399"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M70 178L330 147"/></circle><text x="70" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">1st test</text><text x="330" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">2nd test</text><text x="200" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">the lowest rise, the highest fall</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">with no class at all</text></svg>
```

An example with numbers. Suppose the scores follow a normal curve and $r = 0.6$, common between two short tests. The weakest quarter of the group is, on average, 1.27 deviations below the mean. On the second test it will be 0.76 below. It has risen by half a deviation. That is a "medium" effect in the language of training reports, made entirely of nothing.

Adrian Barnett and colleagues describe the phenomenon as present in every repeated measure and give the recommendation that holds here: deal with it in the design, with a comparison group chosen by the same criterion, or in the analysis [@barnett2004]. We read the abstract.

### The score people give themselves measures something else
Traci Sitzmann and colleagues gathered studies in which people assessed their own knowledge. Self-assessment was tied more to motivation and satisfaction than to measured learning. Even under the best conditions, with practice and feedback, that remained so. And close to a third of the evaluation studies treated the self-score as proof that the person had learned [@sitzmann2010].

The question "how much did you learn?" has a use. It measures whether the person leaves confident. In the sentence of the report, change "they learned" to "they think they learned", and see whether the decision still stands.

### Who answers changes the size of the effect
Paul Taylor, Darlene Russ-Eft and Hazel Taylor compared 107 evaluations of management training according to who gave the score. The effects were larger when people rated themselves and, a little less so, when their superiors did. Colleagues saw less change. The people they led saw less still [@taylor2009].

A Brazilian master's dissertation from 2025 points another way. Litieli Farias compared the answers of 305 staff at a federal university with those of 120 managers. The two scores were similar, 3.5 and 3.7 out of 5, with a slight edge for the managers [@farias2025, p. 107].

The two works disagree less than it seems. In the abstract of the meta-analysis, the large gap is between those above and those beside or below. The dissertation compared only the first two. And there is a plain reason for them to agree: as a rule, the manager knows about the course because the person told them, and both are rooting for it. **Ask the opinion of those who receive the work**, and preferably look at the work.

### Changing your mind is not changing what you do
A global company let researchers test a one-hour online course on gender bias. There were 3,016 people, from 63 countries, assigned by lot to the course or to another, similar in form and on a different subject. Attitudes were measured on the spot. Behaviour was observed for up to 20 weeks, in real workplace decisions that nobody connected with the course [@chang2019].

Attitudes improved. Behaviour did, in part. In the groups that started out **less** favourable to women, attitudes changed and behaviour did not. Some behaviour changed in the groups that were **already** very favourable. The course moved those who needed it least.

Two details of the design are useful to Marta. The comparison group also took a course, so the difference does not come from the break from work or from the attention received. And behaviour was measured without announcing that it was part of the evaluation, which avoids putting on a good face and opens an ethical question: people consented to take part in the research, but did not know what was being observed afterwards.

Of the four studies in this section on scores and averages, we read the abstracts of Sitzmann, Taylor and Barnett, and the results part of Farias.

# rodar
## Marta's sentence after the two waves
Go back to the waves in this lesson's challenge. Wave 1 went from 20% to 45% while it trained. Wave 2, over the same interval, went from 22% to 25% while it waited.

The before and after says 25 points. The theorem in the section "The idea" tells us to take away the 3 points of those who waited: **22**. This sum is called the *difference in differences*, and it can be read off a drawing.

```svg alt="Two solid lines. The wave that trained goes from 20% to 45%. The one that waited goes from 22% to 25%. A dashed line starts at 20% and ends at 23%. The gap between 45 and 23 is marked 22" legenda="The dashed line is the first wave in a world without the class: it rises as much as those who waited. The green bracket is the effect. The before and after alone would say 25."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M60 206H330" stroke="#22303d" stroke-width="1.5"/><text x="50" y="211.0" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><path d="M60 138H330" stroke="#22303d" stroke-width="1.5"/><text x="50" y="143.0" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><path d="M60 70H330" stroke="#22303d" stroke-width="1.5"/><text x="50" y="75.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><path d="M90 138L270 128" stroke="#6aaeff" stroke-width="3" stroke-dasharray="7 6"/><path d="M90 131L270 121" stroke="#facc15" stroke-width="4"/><path d="M90 138L270 53" stroke="#6aaeff" stroke-width="4"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M90 138L270 53"/></circle><path d="M284 53V128M278 53h12M278 128h12" stroke="#34d399" stroke-width="3"/><text x="298" y="96.4" font-size="22" text-anchor="start" fill="#34d399" font-weight="700">22</text><text x="170" y="70.0" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">trained</text><text x="200" y="158.4" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">waited</text><text x="90" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">before</text><text x="270" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">after</text></svg>
```

Honesty about size is still missing. Suppose 30 people were read in each wave, the same ones at both moments, and a correlation of 0.7 between the two readings. The 95% range around 22 goes from **5 to 39** points. With 15 in each wave, the choice that fitted into the 12 hours of reading, it would go from −3 to 47. The correlation is an assumption of this lesson. If it is lower, the range grows.

The sentence Marta can say comes out like this: *"Those who trained rose 22 points more than those who waited. With the number of people we read, the true gain may be 5 or almost 40. It does not seem to be zero."* Sérgio will find the sentence long. It has one advantage over "it worked": it will not have to be taken back.

## And when the second wave trains too?
In the third month, wave 2 was trained and rose by 23 points. It is tempting to use wave 1 as the comparison, since it had no new class that month. It rose by 5.

Take care with this second sum. Wave 1 was already trained, and the 5 points may be an effect that is still growing, not the change that would happen without a class. Subtracting one effect from another distorts the result. The first comparison is clean. The second serves as a repetition: *it happened again, in another group, in another month*. And repetition is worth a great deal, because a campaign or a new form would have had to hit both dates by coincidence.

This design, in which everyone receives the new thing in an order drawn by lot, is used in hospitals and schools and has its own reporting rules. They insist on one point: since everyone is trained at the end and nobody at the beginning, **time gets confused with the class**, and the analysis has to allow for it [@hemming2018].

## A behaviour that nobody had to report
There are courses whose effect can be seen in seconds. The Dutch ministry of economic affairs drew lots to place 10,929 employees in four groups. One received nothing. Another received information about fake messages that steal passwords. The third went through an experience: they fell, or did not fall, for a fake message sent by their own organisation, and were told at the end of the day. The fourth had both. Afterwards, everyone received a new fake message [@baillon2019].

Without training, about a third clicked, and 22% gave their password away. Information cut clicks by 7 points. Experience, by 9. Putting the two together did not substantially improve on experience alone.

Three things to keep. The measure is the behaviour itself, with no questionnaire. With almost eleven thousand people, differences of 7 points are sharp, a view that Marta's company will never have. And the study answered a better question than "did it work?": *which part worked, and does the expensive part add anything?*

There was a stumble, told frankly. One of the divisions posted a notice saying that the first message was fake, and the group without training read it too. The team redid the sums without that division. It is contamination, live.

## A call centre, week by week
The Dutch call centre study shows what is gained by measuring many times. The firm wanted to shorten calls without losing quality. Of 86 experienced agents, the draw put 37 in the group that would train at once and 49 in the group that would train later. The system gave one measure per person, per week, for 32 weeks. The details below come from the discussion paper version of the article, and the main figures from the published version [@degrip2012].

**Time counts.** Without allowing for the general trend, the gain looked like 12.4%. Everyone had been improving. With the trend, it fell to 8.8%.

**The effect has a shape.** In the first week after the course, nothing. Then, a jump. From the eighth week, the difference from those who had not trained could no longer be told apart from zero.

**The fall may be good news.** Those who had not trained began to improve alongside those who had. For every 10 percentage points more of trained colleagues, the performance of those who were waiting rose by 0.51% [@degrip2012]. The comparison group was learning in the corridor. The difference shrank because both groups were improving.

**Quality was watched.** The main measure was time, and time can be shortened by hanging up on the customer. The team checked how many people rang again within seven days. The number did not rise.

A single measure, taken the week after, would say that the course was no use. Another, in the fourth week, would say it was excellent. Another, in the third month, that it had worn off. All three would be correct and incomplete.

# linhas
## The measure, in six decisions
Each line on Marta's sheet was born of a decision she took, or failed to take. The order below is the working order.

### 1. Which behaviour?
A good sign gets past five questions.

| Question | "Makes better use of data" | "The recorded decision says where the number came from" |
|---|---|---|
| Would two people see the same thing? | no | yes |
| Did the class teach this? | who knows | yes |
| Is there an occasion to do it this month? | always and never | with every rota |
| Can it be done for show? | does not apply | it can, and needs watching |
| If it changes, does anyone gain? | unknown | whoever checks the rota gains time |

The second question eliminates more candidates than you would think. Paulo Daltro, in a doctoral thesis at the University of Brasília on management training at a large bank, analysed the programme's written objectives and found that most did not describe a performance that could be observed [@daltro2021, p. 213]. Without that, there is nothing to measure later. The evaluation of a course begins with the sentence that says what it is for, and the time to correct it is before the first class.

The fourth question deserves a second sign. For call length, the partner was the repeated call. In Marta's case it could be: *does the source cited exist, and does it contain the number?* Read three a month.

### 2. Who reads, and blind to what?
The person who gave the class should not be the only one to judge whether it worked. Two readers, who do not know whether the sheet is from before or after, keep hope apart from the record.

Then see how far they agreed, taking away what chance would give. Suppose 50 decisions. Both said "cites" for 18 and "does not cite" for 22. They disagreed on 10. Agreement is 80%. One said "cites" for 24, the other for 22, and chance alone would produce about 50% agreement. The index that makes the deduction, called kappa, is
$$ \kappa = \frac{0.80 - 0.50}{1 - 0.50} \approx 0.60 $$
Sixty per cent of the way between chance and perfect agreement. Readings of the number differ. The older classification calls 0.60 moderate agreement. Mary McHugh finds that generous and proposes trusting nothing below 0.60 [@mchugh2012]. Marta is on the border, and the ten sheets on which they disagreed say what is missing from the rule. It is almost always an in-between case, such as "as agreed with the depot".

In the hospital study, two people classified each chart without knowing which hospital or period it came from. They agreed on 89.6% when deciding whether it dealt with quality and safety [@schmidtke2024].

### 3. Which records, and how many?
**Use what already exists.** The rota decision would have been written anyway. A form created for the evaluation changes what it measures.

**Draw lots.** Someone who is asked for "a decision" brings the best one. Ask for the third of the month, or draw the day.

**More people before more sheets.** Two sheets from the same person resemble each other. For comparing groups, 40 people with one sheet tell you more than 10 people with four.

### 4. What is the before?
Read the before **before announcing**. When the invitation arrives, people already start to take more care. With stored records, you can go back in time and read two or three earlier months. Two points already show whether the number was rising on its own.

Those who forgot the before sometimes try to rebuild it: "from 1 to 5, how were you before the course?". The idea has an argument in its favour. After the class, the person understands the scale better, and both scores use the same ruler. A study with 24 cancer patients tested the assumption by listening to each person think aloud. Their memory of the "before" often did not match what they themselves had said at the time, and their way of answering changed more, not less [@taminiau2015]. The subject was quality of life, not courses, so the extension is ours. The rebuilt before swaps one bias for another. If it is the only one you have, write that next to it.

### 5. Compared with whom?
This is the decision that weighs most. The table goes from strongest to weakest, with the assumption each one asks for.

| Comparison | What you need to believe | When it fits |
|---|---|---|
| order drawn by lot | that the draw was respected and the news did not leak | there are not enough places for all at once |
| waves without a draw | that the order did not follow wish or need | the timetable is already set for another reason |
| a similar group | that the differences you did not see do not matter | another site will not have the class |
| many months before and after | that nothing else changed in that month | there is a long record |
| before and after | that nothing would change on its own | almost never |
| only after | that nobody did it before | never, for talking about effect |

A draw looks cold, and it is the fairest way of sharing scarce places. Without it, the order goes to whoever the managers prefer. Draw **teams**, not people, when the same team talks all day long: the call centre shows that news travels.

### 6. When to measure afterwards?
Ask when the first occasion to use it appears, and add one cycle. For a weekly rota, a month. For a yearly budget, a year, and the evaluation will need another sign along the way. Schedule at least two readings after the class. A single one cannot tell what stayed from what faded.

## When everyone trains on the same day
Sometimes there is no second wave. The law has changed, or the risk will not wait. Time is what is left as a comparison, and it works better than it looks when there are **many** points.

Epidemiology uses this for laws that come into force across a whole country. James Lopez Bernal, Steven Cummins and Antonio Gasparrini wrote a step-by-step guide. The earlier trend is extended into the later period, as though nothing had happened. The effect is the distance between what happened and that imaginary line [@bernal2017]. The program shows why this matters. The numbers are invented.

```python rodar
before = [20, 22, 23, 25, 26, 28]
after = [30, 31, 33, 34, 36, 37]


def line(values):
    n = len(values)
    mx, my = (n - 1) / 2, sum(values) / n
    top = sum((x - mx) * (y - my) for x, y in enumerate(values))
    bottom = sum((x - mx) ** 2 for x in range(n))
    return my - top / bottom * mx, top / bottom


mean = lambda v: sum(v) / len(v)
start, step = line(before)
expected = [start + step * x for x in range(6, 12)]
print("mean after minus mean before:", f"{mean(after) - mean(before):.1f} points")
print(f"already rising per month: {step:.1f}")
print("expected without the class:", [round(p) for p in expected])
print("after minus expected:", f"{mean(after) - mean(expected):.1f} point")
```

Comparing averages, the class yielded 9.5 points. Following the line that was already there, it yielded almost nothing. The number had been rising by a point and a half a month before any course.

The guide asks for three precautions that hold for a company:

- **A sharp start.** If the class was spread over four months, there is no "before" and "after".
- **A result that responds quickly.** Citing the source changes in weeks. Reducing employment claims takes years, and a lot happens along the way.
- **Other events in the same month.** This is the weakness of the method. Íris's new form arrived close to the class, and no timeline separates the two.

There is a cheap trick against the third weakness: also follow a sign that the class should **not** change. If the class taught people to cite sources and, in the same month, the punctuality and spelling of the sheets improved too, something else has probably passed through.

## Count who was invited, not only who went
Thirty people in wave 1 were invited. Six did not turn up. What do you do with them?

The temptation is to take them out of the sum, because "they did not do the class". But those who miss it are not the same as those who go. The absences may come precisely from the most stretched teams, those who would cite the source least. Without them, wave 1 looks better than wave 2 before any class.

The way out is to compare the groups **as they were drawn** and, if it matters to you, convert.

::: teorema From invitation to attendance
The draw defines who is invited. A fraction $p > 0$ of those invited attends, nobody in the other group takes the class, and the invitation alone changes nothing for those who stay away. If $D$ is the average difference between the groups as drawn, the average effect on those who attended is $D/p$.
:::

::: demonstracao
The draw gives both groups, on average, the same fraction $p$ of people who would attend if invited. Among those who would not attend, the two groups have the same average, because the invitation does not change them. Among those who would attend, the invited group has the class and the other does not: the difference is the effect $E$. So $D = pE + (1-p)\cdot 0$, and $E = D/p$.
:::

If the difference between the waves was 16 points and 80% attended, the effect on those who went is 20 points. Both numbers are true and answer different people. Sérgio, who decides whether to offer the class to the other teams, needs the 16. That is what he will get, absences and all. The teacher wants to know about the 20.

## The ladder of sentences
An honest evaluation ends by choosing the verb. Each design entitles you to one sentence, and climbing a rung without the proof is the mistake this lesson tries to prevent.

1. *"Forty people were at the class."* Attendance list.
2. *"Those who replied liked it and intend to use it."* Form, with the number of replies.
3. *"Those who did the test can do it."* Marked task.
4. *"Today, six in ten cite the source."* Reading of records, afterwards.
5. *"It went from three to six among the same ten people."* Before and after.
6. *"It rose more than among those who waited."* Comparison.
7. *"The class caused part of the rise."* Comparison by lot, with a range far from zero.
8. *"And that saved more than it cost."* Everything above, with a defensible price.

Most decisions do not need rung 8. To mend the class, rungs 3 and 4 and a conversation will do. To send the class to two thousand places, rung 7 is cheap.

### A good example of rung 5
In the Netherlands, 53 primary schools spent two years learning to use data about their own pupils to decide on teaching. The evaluation used results from two years before and two years during the programme. The estimate was about one extra month of learning, larger in schools with poorer pupils [@vangeel2016]. The abstract we read does not mention a group of schools without the programme. The authors had two years of before, and that protects against some of the errors. The careful reader keeps the question: *and what happened to the country's other schools in those years?*

# quebre
## Those who sign up were already different
The first pass showed a gain inflated by those who left. The sister error is the gain inflated by those who **came in**, and there is a demonstration that is hard to forget.

The University of Illinois offered its employees a wellness programme: a health check, a questionnaire and weekly activities, for two years. Almost five thousand people agreed to take part in the study, and the draw decided who would receive the offer. That allowed the team to do two sums with the same people, in the same place [@jones2019].

**The usual sum.** Among those who received the offer, compare those who took part with those who did not. Result: participants spent 104 dollars a month less on health, even with many statistical controls.

**The sum by lot.** Compare those drawn for the offer with those who were not, converting by attendance, as in the theorem of the previous section. Result: 52 dollars **more**, with a wide range that includes zero [@jones2019, p. 1784].

```svg alt="Two bars around zero. Comparing those who joined with those who did not: minus 104 dollars a month. Comparing by lot: plus 52 dollars, not distinguishable from zero" legenda="Same firm, same programme, same year. The first bar compares people who chose; the second uses the lot. In dollars of health spending per month, first year, with statistical controls. The second bar has a wide range that includes zero."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">those who joined, against</text><text x="12" y="49" font-size="15" text-anchor="start" fill="#a9b7c6">those who did not</text><rect x="44" y="60" width="156" height="26" rx="4" fill="#facc15"/><text x="212" y="80" font-size="15" text-anchor="middle" fill="#e6edf3"></text><text x="212" y="80" font-size="19" text-anchor="start" fill="#facc15" font-weight="700">−104</text><text x="12" y="122" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">offered by lot, against</text><text x="12" y="141" font-size="15" text-anchor="start" fill="#a9b7c6">not offered</text><rect x="200" y="152" width="78" height="26" rx="4" fill="#6aaeff"/><text x="270.45" y="172" font-size="15" text-anchor="middle" fill="#e6edf3"></text><text x="288.45" y="172" font-size="19" text-anchor="start" fill="#6aaeff" font-weight="700">+52</text><path d="M200 54V212" stroke="#a9b7c6" stroke-width="2"/><text x="110" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">spends less</text><text x="300" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">spends more</text></svg>
```

The explanation lay in the year before the programme. Those who would go on to take part already spent less and already had healthier habits. The programme did not create them. It attracted them. Of the 42 results examined in the first year, 40 did not change significantly [@jones2019, p. 1750].

The subject was health. The mechanism is that of any voluntary course. Those who sign up for "deciding with data" are the ones who already opened the dashboard. Compare them with those who did not sign up, and the course will look excellent on its first day, before the first class.

Another similar programme was tested at 160 shops and warehouses of an American chain, with almost 33 thousand people. The draw was by workplace. After 18 months, those who worked at the places with the programme **said** they exercised more, 69.8% against 61.9%. In health tests, in spending, in absences and in performance ratings, no significant difference [@song2019]. The questionnaire told one story, and the records told another. Had the report stopped at the questionnaire, it would have been one more success.

## Who replied, and what fits in the silence
Questionnaires sent months later have another hole. Allan Ferreira, in a master's dissertation at the University of Brasília, invited 10,960 people who had finished courses at a bank to answer about what they had retained. 1,185 replied, or **10.8%**. He asked again, twice, those who had replied before: 520 people in the second round and 281 in the third [@ferreira2024, p. viii]. Those who reached the end are 2.6% of those invited. He reports each rate, which many company reports do not do.

Silence has a size, and it can be worked out.

::: teorema The range of silence
If a fraction $r$ replied and, among those who replied, a fraction $a$ said "yes", the true proportion of "yes" in the whole group lies between $ra$ and $ra + (1 - r)$, and no narrower range holds without assuming something about those who kept silent.
:::

::: demonstracao
The total of "yes" is the sum of those who replied yes, a fraction $ra$ of the group, and those among the silent who would say yes, a fraction between 0 and $1-r$. Both extremes are possible: all the silent would say no, or all would say yes.
:::

"82% use it", with a 30% response, means: between 25% and 95% use it. The range is 70 points wide because 70% kept silent. Reading ten records drawn by lot tells you more, since a record does not choose whether it wants to be read.

## Those who measure twenty things find one
The Illinois programme examined 42 results and found two. The team had written down beforehand what it would measure and corrected the sums because there were many questions at once. Without that, the temptation is great.

If nothing has changed and you make 20 comparisons, accepting a 5% false alarm in each, the chance of at least one alarm is $1 - 0.95^{20} \approx 64\%$, assuming independent comparisons. The report then tells the story of the one number that rose, and nobody hears about the other nineteen.

The defence fits on one line: **one main sign, chosen beforehand**, and the others published together, including those that did not change.

## When the comparison learns on its own
The hospital case shows the opposite error. The group that waits changes too, and the difference disappears.

There are two causes, and they call for different answers. In **contamination**, the class leaks: a colleague tells, the material goes round. In a **tide**, everyone rises for another reason, such as a campaign. The authors of the English study found signs of both [@schmidtke2024].

For Marta, some defences. Separate the waves by depot, not by desk. Ask that the material should not circulate early, knowing that some of it will. And include in the reading a sign that *only the class* teaches, such as a particular way of noting the source. If it shows up in the wave that waits, there has been a leak. That is how the English team found out: the icons were an invention of the training.

Waiting can also change people in the opposite direction. In a small experiment with 185 people who wanted to drink less, all received the same material. Half were told that this was the treatment, and half that they were on the waiting list. In one of the four results, those who thought they were waiting improved less, above all those who were readiest to change [@cunningham2013]. It is an exploratory study, on another subject. The message for Marta is about language: do not tell the second wave "wait for the course before you start". Give the date, and say that work carries on as always.

Notice what the leak means for the decision. If the new practice spreads on its own, it may not be necessary to train everybody.

## The sign that meets the target and forgets the reason
Whoever counts charts twice arrives at the same result. The same study helps us see what the count leaves out.

The training taught a summary in icons, one symbol per chart. Adding complete charts and icons, the trained hospitals rose by 30 points. Counting only the complete charts, they rose by 6, while those who waited rose by 24. The range is wide, and the difference is not significant. Even so, the direction changes according to what is counted.

And there were text boxes beside the charts, with room for the reasoning. Among 131 boxes, a quarter gave a reason for the variation, another quarter suggested an action, and **one** explained how the limit had been chosen [@schmidtke2024].

The right chart in the report is a condition for a good conversation, and not the conversation. Marta runs the same risk: a written source does not prove that anyone consulted it. When the sign becomes a demand, it comes away from its reason. That belongs to [aula:goodhart].

## An average can hide who it worked for
Marta's 22 points are an average. They fit very different stories: every depot rose by 22, or one rose by 66 and two did not move. The next decision changes. In the first case, you take the class further. In the second, you visit the depot that rose.

The urge to slice the data is strong, and an earlier section showed the danger: with twenty slices, one of them shines. Two rules help. **Choose beforehand** one or two slices that would change the decision, such as shift or depot. And test the difference *between* the groups, not each group against zero. "It worked on the night shift and did not work on the morning shift" usually means that a gain of 25 crossed the line and one of 18, with fewer people, did not. Both may be the same effect.

Look too at who was left behind for reasons the class cannot reach. Caio, Fátima and Hugo went and did not change. If all three work at night, with no access to the system that holds the numbers, the depot's average is a portrait of access. No statistical slice makes that discovery with three people. A visit at eleven at night does.

## The return sum
Here comes the question Sérgio has been asking since the start. The formula is short.
$$ \mathrm{ROI} = \frac{\text{benefit} - \text{cost}}{\text{cost}} $$
The cost has well-known traps: the hours of those who attend, of those who cover the shift, of those who prepare, and the upkeep. The benefit has a bigger trap. It is the product of three numbers, and the first is usually guessed: **how many people the class moved** × how much each improves × what that is worth.

The case below is invented. The class cost 24 thousand: 60 people for 4 hours at 50 pounds, plus 8 thousand for teaching and 4 thousand for materials and cover. Each person who starts citing the source avoids an hour and a half of rework a month, or 900 pounds a year.

```python rodar
PEOPLE = 60
cost = PEOPLE * 4 * 50 + 8000 + 4000
per_person = 1.5 * 50 * 12


def roi(points):
    benefit = PEOPLE * points / 100 * per_person
    return (benefit - cost) / cost


sums = [
    ("who cites today", 50),
    ("after minus before", 25),
    ("less those who waited", 22),
    ("lower end of the range", 5),
    ("upper end of the range", 39),
]
print("cost:", cost, " gain per person in a year:", per_person)
for name, points in sums:
    print(f"{name:25} {points:3} points", f" return {roi(points):+.0%}")
even = cost / per_person / PEOPLE * 100
print(f"breaks even at {even:.0f} points")
```

```svg alt="Three bars. Counting who cites today, return of plus 12%. After minus before, minus 44%. Taking away those who waited, minus 50%" legenda="The class and the bill have not changed. What changed was the count of how many people the class moved. The sign of the return depends on that line. Invented numbers."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">who cites today</text><rect x="250" y="36" width="24" height="24" rx="4" fill="#facc15"/><text x="284" y="55" font-size="18" text-anchor="start" fill="#facc15" font-weight="700">+12%</text><text x="12" y="86" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">after minus before</text><rect x="162" y="94" width="88" height="24" rx="4" fill="#6aaeff"/><text x="262" y="113" font-size="18" text-anchor="start" fill="#6aaeff" font-weight="700">−44%</text><text x="12" y="144" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">less who waited</text><rect x="150" y="152" width="100" height="24" rx="4" fill="#fb8b8b"/><text x="262" y="171" font-size="18" text-anchor="start" fill="#fb8b8b" font-weight="700">−50%</text><path d="M250 30V186" stroke="#a9b7c6" stroke-width="2"/><text x="250" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">zero</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">same class, same cost</text></svg>
```

Counting those who cite today, the class made a profit. With the effect isolated, it made a loss in the first year. Nothing about the class has changed. The first line of the sum changed, and the sign of the return went with it. And not even the best end of the range reaches break-even, which asks for 44 points.

Does this decide that the class was bad? No. It decides that it does not pay for itself **through this benefit in one year**. If citing the source prevents an unlawful rota or an employment dispute, the value is in another column, and Marta needs to say which.

### The short cut of estimation
When there is no comparison, a widespread method, linked to the name of Phillips, offers ways out. Control groups and trend lines are among them. So is **estimation**: asking those who trained and those who were trained how much of the improvement is due to the course, and how confident they are in saying so. A paper that proposes using the method for simulators in health care describes this route [@bukhari2017].

The common way of making the estimate "conservative" is to multiply the improvement by the share attributed and by the confidence. If 50 errors disappeared, the person attributes 40% to the course and says they are 70% confident, then $50 \times 0.4 \times 0.7 = 14$ are counted.

::: teorema The confidence discount does not guarantee prudence
Let $E \ge 0$ be the true effect and $\hat{E} = bE$ the estimate, with $E > 0$. Multiplied by the confidence $c \in (0, 1]$, it falls below the truth if, and only if, $c < 1/b$. If $E = 0$ and $\hat{E} > 0$, the corrected value is greater than the truth for any $c > 0$.
:::

::: demonstracao
$c\hat{E} < E$ is equivalent to $cbE < E$, that is, $cb < 1$, because $E > 0$. In the second case, $c\hat{E} > 0 = E$ always.
:::

The discount only protects those who exaggerated a little. If the exaggeration is threefold, a confidence of 70% still doubles the effect. And the most dangerous case, that of the class that did nothing, is exactly the one in which no discount saves the sum. In the English study, the 33 participants were unanimously confident in the impact.

Estimation is good for something else: for finding *candidates* for an explanation. "What else changed this month?" is an excellent question for Gil. "What percentage was the course?" is a question that nobody can answer.

### Returns that were really measured
Some studies have done the sum with a draw, and they teach humility and hope.

**Garment making in India.** A course on interpersonal and organisational skills, inside the factory, raised productivity by 13.5%. Colleagues on the same line who had not trained also produced more. The net return to the firm was 256% eight months after it ended. Wages did not change [@adhvaryu2023]. We read the abstract. The last piece of information deserves to be read twice: the return belongs to the firm, and those who learned did not receive a share of it.

**The Dutch call centre.** Counting only those who trained, the accumulated benefit **did not cover** the cost during the eleven weeks observed. Adding the gain of colleagues, it did so in the eighth week. And the cost took in half of the pay for the course hours, because half of them were real calls; with full pay, the cost would roughly double [@degrip2012]. Three reasonable choices, three different signs. The details are from the discussion paper version.

**The wellness programme.** A much-cited meta-analysis said that each dollar yielded 3.27 in medical spending. The 99% range of the Illinois experiment rules that value out [@jones2019, p. 1782]. Most of the earlier evidence relied on voluntary participation.

**Charts in French hospitals.** A study with a draw in 40 hospitals measured what changed when surgical teams began to receive and discuss charts of their own results, with three days of training for a pair at each site. The spending reimbursed per patient fell by 1.3%, and the estimated saving was 2.6 million euros, with a range from 32 thousand to 5.4 million. The authors warn that they **did not deduct the cost of the programme**, including the hours of those who trained and ran the meetings [@skinner2024]. That is a gross saving, not a return. The difference is usually lost on the first slide.

Ann Bartel reviewed, in 2000, what was known about the return to the employer. She separated three kinds of study, with strengths and weaknesses: surveys of many firms, analyses with internal data from one or two, and case studies sponsored by the company itself. She concluded that the return may be higher than had been thought and that access to internal data was missing for isolating the effect [@bartel2000]. We read the abstract.

### The number may drive away those who decide
Gary Latham and Glen Whyte gave 143 experienced managers a case about a method for selecting staff. Some also received the analysis of its gain in money, which was high. That analysis **reduced** support for the method [@latham1994]. It was selection, not training, and we read the abstract. The lesson for Marta is a modest one: a return of 256% presented without the path of the sum may sound like advertising. Show how many people changed, what they do now and what that is worth to those in the room.

## An official report, line by line
The Brazilian federal administration has a rule about this. Decree 9.991, of 2019, requires development activities to be monitored and evaluated, and the costs and benefits of the previous year's spending to be analysed [@decreto9991, art. 3º]. The agencies send in one report a year, and one document gathers them all. The one for 2025 has numbers that reward a reading with this lesson's tools [@rce2025].

**The average cost.** The report states 178.5 million reais for 59,177 activities and an "average cost of R\$ 9,440.14 per activity" [@rce2025, p. 23]. Redo the division: $178{,}541{,}458 \div 59{,}177 \approx 3{,}017$. The published value appears when you divide by **18,913**, which is the number of *needs* met. Both averages may be useful. Only one is "per activity".

**The effectiveness.** The text says that the resources reached approximately 67.53% effectiveness. The sum is 1,587 needs fully met out of 2,350 assessed [@rce2025, p. 16-18]. The needs acted on were 18,913. So the assessment covers 12% of them, and the report does not explain why those. If the others were not assessed, the number describes those who did the assessing.

**Who gave the score.** Each agency judges whether its own activities produced learning, performance and results. It is the usual self-assessment, now on the scale of an institution. The limits of that kind of score are in [aula:maturdados].

**The larger rule.** Since 2021, the Constitution has required public bodies to evaluate public policies and to publish what was evaluated and the result [@cf1988, art. 37, § 16]. A course is not a whole policy. The spirit applies: saying what the object of the evaluation was is part of the duty.

The report itself acknowledges the problem: a standard tool for assessing effects is missing, and that makes it hard to compare the agencies [@rce2025, p. 22]. It is an honest sentence, and a rare one in documents like this. A cheap proposal fits inside it: choose 30 activities a year by lot and read, for each, one record from before and one from after. Thirty readings say more than two thousand statements.

## When measuring does harm
**Surveillance by another name.** "Measuring behaviour" can turn into a ranking of people. Marta's sheet is for judging the class. On the day someone uses it to judge Caio, everyone will cite any source at all. Publish by group, leave the names with those who are going to help, and say so beforehand. The minimum group size and what the law asks for are in [aula:trilhas].

**Knowing that you are observed changes a little.** A review of 19 studies concluded that taking part in research can alter the behaviour studied, and that almost nothing is known with confidence about when and how much [@mccambridge2014]. It is one more reason for using records that already exist and for looking at both groups in the same way.

**Holding back someone's place.** The wave that waits loses something. That is justified when places are short or when nobody knows whether the class helps. It is not justified in first aid, in protection against harassment, in operating machinery. There, train everyone and compare with the earlier months.

**When the answer changes nothing.** If the class is required by law, it will happen. Measure to improve it, not to justify it.

# agora
## The one-page plan, filled in
Write it before the first class. The column on the right is Marta's, with invented data.

| Field | Filled in |
|---|---|
| Decision that depends on this | take the class to the other depots in March, or change the form first |
| Behaviour | the recorded rota decision says where the number came from |
| Reading rule | system name and date count; "as agreed" does not |
| Second sign | the source cited contains the number, in three sheets drawn by lot each month |
| Before | one sheet per person drawn from each of the two previous months |
| Comparison | depots drawn into two waves, two months apart |
| After | one month and three months |
| Who reads | two people who did not give the class, without seeing the date |
| Smallest gain that matters | 20 points; below that, the form is changed |
| What we will do if it is smaller | talk to five people who do not cite, before repeating the class |
| Who sees the names | Marta; the board receives results by wave |

The lines about the decision and the smallest gain are the ones that protect Marta. Agreed beforehand, they stop any result at all from being read as a success.

## The half-page report that Marta hands in
An honest report is shorter than a dishonest one. This one uses the numbers from the challenge and the assumptions in the section "Watch it unfold".

**Question.** Take the class to the other depots?

**What we measured.** Whether the rota decision says where the number came from. Two people read sheets drawn by lot, without seeing the date.

**What we found.** Those who trained went from 20% to 45%. Those who waited went from 22% to 25%. The difference is 22 points, and may be between 5 and 39.

**What we do not know.** Whether it lasts more than two months. Whether the source cited was really consulted: of 9 sheets checked, 7 were right.

**What we heard.** The new form has no field for the source. One person who used to cite it stopped because of that.

**What we recommend.** First, add the field, which costs almost nothing. Then, the class for the remaining depots, in two waves. The cost is not repaid by the time saved in one year; the reason is the safety of the rota.

The paragraph on what is not known is the one that lends credit to the others. Sérgio may disagree with the recommendation, and he has something to disagree with.

## How much effort does this evaluation deserve?
Evaluating costs money. One sum prevents you from spending too much and too little: **it is only worth measuring what can change a decision, and up to the limit of what the wrong decision would cost.**

Suppose that extending the class costs 24 thousand. Without measuring, the company would extend it. Marta thinks there is a 40% chance that the class is not worth it. If a good evaluation always revealed that, it would avoid, on average, $0.4 \times 24 = 9.6$ thousand. That is the ceiling. No evaluation is always right, so the real value is lower. Twelve hours of reading fit comfortably. A consultancy at 15 thousand does not.

| Situation | Reasonable effort |
|---|---|
| short class, one group, no plan to repeat | a task at the end and a conversation a month later |
| will be repeated with many people | two waves and records drawn by lot |
| expensive, controversial or for the whole company | waves drawn by lot, two readers, two later measures |
| required by law | a marked task, to improve the class |

The idea comes from decision theory. The value of a piece of information that cannot change the choice is zero, as [aula:cultura] shows.

## Exercises, from the sheet to the examining board
::: exercicio 1. Which sentence fits?
Write the strongest sentence that each piece of data authorises. (a) 48 of 50 ticked "I will use it". (b) A month later, 30 of 50 reports carried the date of the data. (c) Before, it was 12 of 50, from the same people. (d) At another branch, with no course, it went from 13 to 26 in 50 over the same period.
:::
::: solucao
(a) "Almost everyone who replied intends to use it." (b) "Today, 60% of the reports carry the date." (c) "It went from 24% to 60% among the same people." (d) "It rose by 36 points here and by 26 points where there was no course. The difference is 10 points, and with 50 people in each place it cannot be told apart from chance." Item (d) changes the meaning of (c) and does not change (b): the reports are better, and the reason may be another.
:::

::: exercicio 2. The worst in the group
A company trained the 20 people with the lowest scores on a chart-reading test. The average for everyone is 70, that of this group was 50, and the correlation between two sittings of the test, with no course, is 0.7. After the course, the group scored 58. How much of that is due to the course?
:::
::: solucao
Without a course, you would expect $70 + 0.7 \times (50 - 70) = 56$. The group would rise by 6 points on its own. What is left for the course is about 2 points, with an uncertainty that 20 people do not settle. The way to know is to draw, among the 40 lowest scores, which 20 train first. The two halves regress alike, and the difference between them is the effect.
:::

::: exercicio 3. Absences
Forty people were drawn for the course and 40 to wait. Twenty-eight attended. At the end, the source is cited by 22 of the 40 drawn for the course and 14 of the 40 who waited. Among the 28 who went, 19 cite it. (a) What is the effect of the offer? (b) And on those who went? (c) Why not compare 19 in 28 with 14 in 40?
:::
::: solucao
(a) $22/40 - 14/40 = 55\% - 35\% = 20$ points. (b) Attendance was $28/40 = 70\%$, and $20/0.7 \approx 29$ points. (c) It would give $68\% - 35\% = 33$ points. It mixes the effect with the difference between those who go and those who stay away. Of the 12 who stayed away, 3 cite it, or 25%, less than the 35% of those who waited. That suggests that those who stay away already cited less.
:::

::: exercicio 4. Take the return apart
A report says: "The course cost 30 thousand. Sales rose by 200 thousand in the quarter. The managers attribute 50% to the course, with 80% confidence. Benefit: 80 thousand. Return: 167%." Point out three problems, from the most serious to the least, and propose a better sum with the data the company should have.
:::
::: solucao
**First**, nobody knows how much sales would have risen without the course. The attribution of 50% is the opinion of those who led the team, and the 80% discount does not correct it. **Second**, a sale is not a gain: 200 thousand of sales with a 20% margin is 40 thousand. That correction alone takes the benefit from 80 to 16 thousand, below the cost. **Third**, the hours of those who attended are missing. **A better sum:** compare the change in the trained team with that of teams without the course, in the same quarter and against the same quarter of the previous year, in margin, with the full cost, and show the range.
:::

::: exercicio 5. Prove it
Two waves are drawn by lot. Show that, if a fraction $v$ of the effect leaks into the wave that waits, the difference between the rises measures $(1-v)E$. Then say in which case this leads to a wrong decision.
:::
::: solucao
The trained wave rises by $E + M$. The one that waits rises by $vE + M$, with the same $M$ on average, because of the draw. The difference is $E + M - vE - M = (1-v)E$. The effect comes out underestimated, and vanishes when $v = 1$. The wrong decision is to cancel the class because "there was no difference", when it worked so well that it spread. The sign that only the class teaches helps to tell them apart: if it shows up in the wave that waits, $v$ is not zero. With a tide, which is a large $M$ and no effect, that sign does not appear.
:::

## A qualifying case: the state government's data school
::: exercicio The Ipê-Roxo School
A fictional state government trained 1,200 people in "deciding with evidence", in groups of 16 hours, by application. The secretary has to decide whether to renew the contract for 1.8 million. The school's report contains:

- 1,200 enrolments, 870 people finished;
- a satisfaction score of 4.8, with 410 replies;
- test: an average of 5.1 at the start, with 1,200 people, and 7.6 at the end, with 870;
- "82% use it at work", in a questionnaire sent three months later, with 260 replies;
- in 40 written opinions drawn by lot from those who finished, 22 cited a verifiable source. In 40 opinions drawn from those who never applied, 13;
- "a return of 340%", based on the participants' estimate of hours saved.

A member of the secretary's staff points out that a new template for opinions, with a "source" field, came into force for everyone in the middle of the year. What do you recommend, and what would you write in place of the report?
:::
::: solucao
**What each line is worth.** Completion was 72.5%. The test compares different groups: the 330 people who left may have pulled the starting average down, and the gain of 2.5 belongs to nobody. The 82% is of 260 in 870, or 30%, and those who use it are probably likelier to reply. The return has no basis.

**The only evidence of behaviour** is the opinions: 22 in 40 against 13 in 40, 55% against 32.5%. The difference is 22.5 points, with a range from about 1 to 44. The comparison group is made of those who never applied, and their interest may already have been different before the course. The new template applies to everyone and does not explain the difference, though it may have narrowed the gap.

**What is missing and close at hand.** The opinions are dated. Drawing 40 from each group from the year *before* the course costs a few days. If those who applied already cited 50%, the difference belongs to the person. If they cited 30%, the course hypothesis gains strength.

**A defensible recommendation.** Do not decide on 1.8 million today. Read the 80 old opinions within two weeks. Renew for half a year, with open applications and **places by lot**, since there is more demand than room, if that is the case. Measure the opinions of those drawn and those not drawn. It costs almost nothing and answers the question in six months.

**Another defensible one.** Renew in full now, if the reading of the old opinions shows that the two groups were similar before the course and if an interruption would break up the team. Whoever chooses this accepts a range that starts close to zero and needs to say why.

**The text in place of the report.** "870 of 1,200 finished. In opinions drawn by lot, 55% of those who finished cite a verifiable source, against 33% of those who did not apply. We do not yet know how much of that difference already existed. We will have the answer in two weeks."

**Marking criteria.** A high mark for whoever sees that the test compares 1,200 with 870, uses the opinions as the main evidence, notices the choice made by those who apply and discovers that the before is in the archive. A middling mark for whoever criticises the return and does not propose reading the past. A low mark for whoever renews because of satisfaction or cuts because "there is no proof".
:::

## A research project that fits in half a year
**Question.** Does the participants' estimate ("how much of the improvement is due to the course?") match the effect measured by lot?

**Method.** In courses that will already have two waves drawn by lot, measure behaviour through records. A month later, ask participants and managers what percentage of the improvement they attribute to the course and how confident they are. Compare, course by course, the estimate with the effect.

**Data.** Ten courses or more, with the effect, the range and the estimates for each.

**Threats.** The measured effect also has error, and ten courses give little power: write down beforehand which size of exaggeration matters. Organisations that agree to draw lots may have more sceptical participants. And asking about percentages teaches people to think in percentages, so ask only once.

In this search we did not find a study that makes this comparison for training. It would test the most used, and least examined, piece of the return sum.

# lembrar
## What is firm and what is a bet
**Proved.** A rise is the sum of the effect and of what would change anyway, and only a comparison separates the two parts. Those chosen for having done badly tend to improve on their own. The effect on those who attended is the effect of the offer divided by attendance, when the invitation does not change those who stay away. The confidence discount does not make an exaggerated estimate prudent.

**Measured, with known limits.** Studies without a comparison group show larger effects. Self-assessment goes with satisfaction. In one case with a draw, training in charts did no better than waiting, with a wide range. In two others, training raised performance by about 10% and by 13.5%.

**This lesson's bet.** That twelve hours of reading records, well designed, inform Sérgio's decision better than any questionnaire. The bet rests on the quality of the measure and on its low cost. We did not find a study that compared the two routes by how good the next decision was.

## Debates that go on
::: debate Is it acceptable to draw lots for who learns first?
**Against.** People are not batches of parts. Some need it more, and the draw ignores that. The team may feel that it has become a guinea pig.

**In favour.** When places are short, someone chooses the order anyway, and the usual winners are those close to the managers. The draw treats everyone alike and produces knowledge as well. Offering everyone a class that does not work also wastes people's time.

**Where the positions meet.** Give notice, explain the reason, set the date of the second wave and keep to it. If one group has an urgent need, it goes first, outside the draw and outside the sum.
:::

::: debate Does measuring everything by behaviour impoverish education?
**The criticism.** Not all learning shows up in a record within thirty days. Someone may understand a thing they will only use in two years' time, or learn to distrust a request and do nothing, which leaves no trace. Reducing education to an observable sign favours narrow courses.

**The reply.** That is true, and it is why the promise comes before the measure. A course that promises to change rota decisions should be held to them. One that promises to broaden people's repertoire should be judged by something else, such as a good conversation with those who took it, and should not present a return.

**What to avoid.** Promising repertoire at enrolment and decisions when giving account.
:::

::: debate Should a result of no difference end the programme?
**Yes.** The money has other uses, and programmes without effect survive on sympathy.

**Not necessarily.** In the English study, the trained hospitals improved, and so did the others. Ending the training may end the tide it helps to create. Keeping it unchanged, however, ignores the result.

**A criterion.** Ask whether the range rules out the smallest gain that mattered. If it does, stop or change. If it does not, you still do not know, and the choice is between measuring better and accepting the doubt.
:::

## Open questions
::: aberto Does the effect fade or spread?
In the Dutch call centre, the difference shrank from the eighth week, and the authors attributed part of that to colleagues learning [@degrip2012]. **How to investigate:** draw by lot the *proportion* of people trained per team, some with nobody, others with half, others with everyone, and follow them for six months. **It would change this lesson:** if spreading is the rule, training half of each team costs less and yields almost the same. **Threat:** teams talk to each other.
:::

::: aberto Does data training improve the decision, or the report?
The most tightly controlled study we read counted charts in reports and warned that it did not know how they were used [@schmidtke2024]. A French experiment showed improvement for patients when charts, meetings and training came together, as [aula:trilhas] tells. **How to investigate:** separate the pieces by lot: training only, ready-made charts only, both. **Data:** the decision taken in the meeting, read in the minutes. **Threat:** minutes record what looks good.
:::

::: aberto How much of what is known about training comes from those who sell it?
Case studies done by the company itself are one of the three kinds that Bartel separated, with weaknesses of their own [@bartel2000]. **How to investigate:** gather published evaluations of corporate courses, note who paid, the design and the result, and see whether the reported return grows when a comparison is missing. **Threat:** a bad result is seldom published, and what is missing does not appear in the sample.
:::

## Take this into Monday
Choose one class that has already happened and one that is still to come.

For the one that has **already happened**:

- Find a record that existed before it and still exists.
- Read ten cases from before and ten from after, drawn by lot, without looking at the date.
- Read ten cases from people who did not take the class, at the same two moments.
- Write the sentence the numbers allow, and the number of the rung.

For the one that is **to come**:

- Write down the decision that depends on it and the smallest gain that matters.
- Read the before this week, before the invitation goes out.
- Divide people into two waves and draw the order in front of everyone.

Then look for someone like Íris, who used to do it and stopped. None of the sums in this lesson would have found the form with no room. Someone had to ask.
