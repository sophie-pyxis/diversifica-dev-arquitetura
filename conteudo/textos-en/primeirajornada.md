# ideia
## "First" is a job, not a place in the queue
The first pass chose between three journeys using scores and weights. The method works, and it leaves one question open: why does the **first** one deserve a method of its own? No team holds the same meeting to choose the seventh.

The answer is that the first one does work the others do not. It is the only one chosen without knowing how the migration behaves. Everything after it is decided with what it showed. So it has three jobs at once:

1. **Deliver.** Someone outside the team must end up better off.
2. **Rehearse.** The team must divert, measure, go back and switch off once, for real.
3. **Inform.** The result must change a decision that has not been made yet: carry on, stop, change the method, hire, renegotiate the date.

The third job is the one most often missing. Many first journeys deliver and rehearse, while the plan for the other eleven was already signed. In that case the first was only the one furthest ahead.

::: definicao First journey, in this lesson
Given a set of journeys to migrate, the **first** is the one chosen to produce, at the same time, a gain for someone, a mistake you can afford and information able to change the plan for the rest. A journey that goes in front and whose result can change nothing is **journey number 1**, and not the first in this sense.
:::

The definition belongs to this lesson. It gives you a quick check. Ask the sponsor: "if this one goes wrong, what will we do differently in the second?" If the answer is "nothing, the timetable is closed", choose with the ordinary queue, using the sum in [aula:wsjf], and do not spend an afternoon on this lesson.

## Four well-known pieces of advice, and they disagree
Anyone looking for guidance finds four firm pieces of advice. Each has serious defenders, and they send you to different places.

**Start with what could kill the project.** In 1988 Barry Boehm described a development process driven by risk, in which risk analysis guides what to do next [@boehm1988]. Applied to migration, the idea says: attack the most dangerous doubt early. If the old system will not let you read enrolment data, it is better to know in March than in October.

**Start with what earns most per week.** This is the logic of the economic queue: each week of waiting costs the gain that did not arrive. The lesson [aula:wsjf] shows when that rule is optimal. One of its conditions is that jobs teach each other nothing. The first journey breaks exactly that condition.

**Start small and safe.** This is the advice most heard in corridors. The team finds its rhythm and nobody gets hurt. The part "Break it on purpose" shows what it cost in a benefits programme.

**Start with the second riskiest.** Ian Cartwright, Rob Horn and James Lewis, who replace old systems at a consultancy, say they like to take the *second* riskiest product line first. The reason has two halves. It is big enough to hold the company's attention and money. And it is not so risky that a problem brings the business down. In the case they tell, an insurer had four lines: vehicle, home, life and pets. Vehicle brought in the most revenue. Home went first [@cartwright2021, sections on who goes first and on the insurer].

The fourth is the subtlest of the four, because it admits that risk also buys something: attention. It has a limit the authors do not hide. It is their experience, with no comparison against projects that did otherwise.

| Advice | What it protects | What it assumes | When it fails |
|---|---|---|---|
| What could kill the project | The money for the next stages | The doubt can be tested early without hurting anyone | The test is itself the disaster |
| What earns most | The gain of those who wait | One journey teaches nothing to another | The team still gets the basics wrong |
| Small and safe | The team | What is learnt on the small one holds for the big one | The small one lacks the big one's difficulties |
| The second riskiest | The attention of those who pay | The list is in a known order of risk | Risk was estimated by someone who wants to win |

The third column settles the quarrel. All four are right within what they assume. The useful question stops being "which rule should we follow" and becomes "which of these assumptions is true here". The parts "Watch it unfold" and "Line by line" turn that question into arithmetic.

## A pilot can have four purposes, and they fight
Stefanie Ettelt, Nicholas Mays and Pauline Allen studied three English government pilot programmes in health and social care. They found four purposes living under the same word [@ettelt2014, p. 8 and 9 of the manuscript]:

- **Experiment:** find out whether the idea works, with honest doubt about the answer.
- **Implement early:** begin in a few places what has already been decided for all.
- **Demonstrate:** show others how it is done, using the most capable places.
- **Learn to operate:** find out how to do it in practice, without questioning whether it should be done.

The purposes piled up. In one of the programmes, the minister decided to take the policy nationwide before the result of the evaluation meant to guide that decision [@ettelt2014, p. 6 of the manuscript]. The study's abstract goes further: the pilots seemed to serve mainly to promote the policy, with evaluation lending legitimacy to what had already been settled [@ettelt2014].

Take the list to the university. Heitor wants to **demonstrate**: he needs something to show before enrolment. Amara wants to **learn to operate** without an audience. Lia wants to **experiment**: to know whether the diversion holds. All three say "pilot". Each purpose picks a different journey:

| Purpose | The ideal journey is | How it is spoilt |
|---|---|---|
| Experiment | Like the ones that come later | Chosen because it is the most likely to go well |
| Implement early | Large and already decided | Sold as a test |
| Demonstrate | Visible, with capable people | Taken as proof that it suits everyone |
| Learn to operate | Repeated many times a week | Kept away from the real difficulties |

One journey can serve two purposes. All four together do not fit. Before scores and weights, the group needs to say aloud which comes first.

## Neighbours that get confused
A **proof of concept** answers "is this possible?" in a place without users. A **prototype** answers "is this what you want?". Morten Hertzum and colleagues separate both from a third thing, the **pilot implementation**: a field test of a properly engineered system, not yet finished, in the setting it is meant for, with real data [@hertzum2012, p. 2 of the manuscript]. Its aim is to learn. If it helps someone's work during the test, that is secondary [@hertzum2012, p. 5 of the manuscript].

The first journey goes one step beyond. It has real data and real people, like the pilot, and it **stays**: nobody switches it off when the test ends. That raises the bar. A pilot can fail and become a report. A first journey that fails leaves people without a service.

A **cohort** is the group of people who go first *inside* a journey. Choosing the journey and choosing who passes through it are different decisions; the second belongs to [aula:coorte]. The diversion itself, piece by piece, belongs to [aula:strangler], and the plan with every journey in sequence belongs to [aula:ondas].

## What real teams moved first
Jonas Fritzsch, Justus Bogner, Stefan Wagner and Alfred Zimmermann interviewed 16 professionals from 10 companies in Germany about 14 systems migrating to smaller services. The study does not set out to ask about the first piece, but four of the accounts say what it was, and no two are alike:

| System | What left first | What that bought |
|---|---|---|
| Derivatives management | What did not need to stay in the core | Practice with few dependencies [@fritzsch2019, p. 3] |
| Car problem reports | A screen people use | A diversion point, which later split the traffic [@fritzsch2019, p. 3] |
| Car configuration | Everything that only reads | Less load on the old system and the trust of those who work with it [@fritzsch2019, p. 5] |
| Service monitoring | The piece that used most memory | Immediate relief from a physical limit [@fritzsch2019, p. 5] |

The third case is the closest relative of our decision. The system was too big and too critical to be broken up. The team moved the reads first, to earn the trust of those who worked with the system and to lighten the load before the critical step, which was writing [@fritzsch2019, p. 5]. Seeing marks is a read.

Read the table with care. These are accounts by people who took part, in Germany only, and nearly all the migrations were still under way. Nobody knows whether another first piece would have gone better. What the study supports is more modest and more useful: **the first piece bought different things in each place**, and in none of the four accounts was the stated criterion "the most important".

## Research has studied where to cut, and has hardly studied where to begin
The main source of the first pass is a questionnaire of 15 specialists on criteria for extracting services. The study is part of Luiz Carvalho's dissertation at PUC-Rio, in Brazil, which has the details. Seventy people were invited and 15 replied. Cohesion, coupling, reuse and effect on requirements had a median of 4, on a scale from 1 to 5; database schema, visual models and communication cost had a median of 3 [@carvalho2020, p. 28 and 32].

Notice what the list measures. All seven criteria tell you **which piece makes sense as a piece**. None tells you **which piece goes first**. Anyone who uses them to choose the first journey is giving a good answer to another question. A piece can be cohesive, loosely coupled and a terrible debut, because it is only used in July.

There is a second lesson in the table. On reuse, eight people gave 4 or 5, six gave 1 or 2, and one stayed in the middle [@carvalho2020, p. 34]. The median of 4 hides a split. If that happens among specialists, it will happen in your meeting. Show each person's scores before you show the average.

# imagine
## What the viewpoint teaches and what it cannot teach
**Where it is right.** The group chose a short climb with the same demands as the long one: walking together, reading the map, carrying water. A walk round the block would not have shown who forgot the flask.

**Where it misleads.** On a mountain, the short trail and the peak are made of the same stuff, rock and slope. Systems are not like that. Seeing marks writes nothing. The group can come back from the viewpoint sure that it can climb and find, at three thousand metres, that the air is different. Always ask: **what does the peak have that the viewpoint does not?** That list is worth more than the view.

**What it hides.** The group went by choice. In the first journey, the climbers are students who did not choose to be first. And someone stayed below: while the group rehearses, the enrolment queue is still at the door.

# preveja
## "If the first one works, the others will too"
This is the most expensive prediction. Hunt Allcott showed why with a rare case: the same energy-saving programme, tested by random draw in 111 places in the United States, with 8.6 million households. He used the first ten places to predict the effect in the next 101. The prediction came out too high, by 0.41 to 0.66 of a percentage point [@allcott2015, p. 3]. For comparison: the press and the market spoke of savings of about 2% [@allcott2015, p. 3].

The error did not come from a small sample. The first ten added up to 508,000 households [@allcott2015, p. 3]. It came from **who goes first**. The companies that joined early served people more interested in the subject. And each began with the homes that used most, where there was more to save. When the programme spread, the effect fell.

The first journey has the same bias, by construction. It gets the best team, the sponsor in the room, the attentive supplier and the best behaved screen. All of these are reasonable, and each pushes the result upwards. The honest prediction for the second journey is: **slower than the first one suggests**, until shown otherwise.

You can correct part of it. On the day of the choice, write down what is special about the first: how many experienced people, how many hours from the supplier, how many dependencies. When you come to plan the second, the list shows what will not be repeated.

## "We learn from our mistakes"
The research on this disagrees with itself, and the disagreement is instructive.

Peter Madsen and Vinit Desai studied rocket launches. They concluded that **organisations** learn more from failures than from successes, and that knowledge from failure is lost more slowly [@madsen2010]. Diwas KC, Bradley Staats and Francesca Gino looked at **people**: 71 surgeons and 6,516 operations with a new heart surgery technique. There, each person learnt more from their own successes than from their own failures. After a failure, that person's performance got worse. And they learnt more from **other people's** failures than from other people's successes [@kc2013, p. 1, 10 and 15 of the manuscript].

The two results can live together, and the authors of the second study point the way: in a hospital, one person's failure teaches colleagues while it hinders the one who failed [@kc2013, p. 16 of the manuscript]. The explanation they suggest is that we put our own mistakes down to luck. The study cannot prove that part, and they say so.

What to take to the first journey, as this lesson's own inference:

- A stumble at the debut **does not teach by itself**. It has to be told by someone who did not commit it, in a place where that does not cost the person dearly. That conversation is in [aula:aposincidente].
- If the same pair does the first and the second journey, the benefit of having erred may not show. Bring into the first one, as an observer, someone who will lead the second.
- A debut that fails badly can worsen what the same team does next. One more reason for the mistake to be small.

These settings are far from software: rockets and surgery. Use them as a hypothesis, and not as a law.

## "Let us begin with what is quick, to find our rhythm"
Diwas KC and colleagues followed six years of an emergency department. With more work in the queue, doctors began to pick the lighter cases. The number of patients seen appeared to rise; adjusted for difficulty, it was lower. And handling light cases, compared with hard ones, went with **less learning** in speed [@kc2020].

The study is about people choosing their next task, and not about companies choosing journeys. The temptation is recognisable all the same. "We delivered four journeys in six months" sounds good. If all four were screens that write nothing, the fifth starts almost from zero.

## "Doubters will be convinced by any good result"
Heitor promises support if he sees something before enrolment. The natural prediction is that any success will do. The next part shows otherwise: when a person leans towards refusing, weak proof changes nothing, however handsome the presentation. There is a minimum, and you can calculate it.

James March, Lee Sproull and Michal Tamuz studied how organisations learn when history is stingy with examples. One of the problems they point to is the tension between two needs: agreeing on what happened and interpreting correctly what happened [@march1991]. The first journey is a sample of size one. The group will *agree* about it long before it *knows* what it means. Write down each person's predictions before the result. It is the only moment when you can still find out who was mistaken.

# rodar
## How much is what the first journey tells you worth?
The learning score on the sheet was a guess: 4 for see marks, 5 for enrolment. You can do better. Decision economics measures a piece of information by what it **changes**. Ronald Howard formalised the idea in 1966: to put a price on a doubt, knowing how big it is will not do; you need to know what it costs the person deciding [@howard1966].

Set up the university's problem. The team has one way of diverting requests and means to use it in every journey. There is a chance $p$ that the method has a hidden flaw. If it is sound, using it in the rest of the programme earns $G$. If it has the flaw and nobody knows, repeating it in the rest costs $L$. The first journey shows the flaw, when it exists, with chance $d$. If it does, the team stops, repairs and avoids the loss $L$.

We still need to say where $d$ comes from. Two things. The journey has to **exercise** the flawed part, and it needs **enough requests** for the flaw to appear. If the flaw hits a fraction $r$ of requests, the chance of it appearing in $n$ requests is $1-(1-r)^n$. If the journey exercises a share $c$ of what can go wrong,

$$ d = c\,\bigl(1-(1-r)^n\bigr). $$

::: teorema The value of starting with journey $j$
Suppose that, without new information, the programme would go ahead, that is, $(1-p)G > pL$. Suppose also that the first journey never reports a flaw that does not exist. If journey $j$ earns $v_j$ by itself, causes harm $h_j$ when the flaw exists and shows it with chance $d_j$, then the value of starting with it is
$$ V_j = v_j - p\,h_j + p\,d_j\,L + \text{(a part equal for all)}. $$
:::

::: demonstracao
With chance $1-p$ there is no flaw. The team sees nothing, carries on and earns $G$ in the rest.

With chance $p\,d_j$ there is a flaw and it shows. The team stops and the rest earns zero.

With chance $p(1-d_j)$ there is a flaw and it does not show. We must check that the team carries on. With no signal, carrying on is worth $(1-p)G - p(1-d_j)L$, which is at least $(1-p)G - pL > 0$. It carries on, and loses $L$.

Adding up, the rest of the programme is worth $(1-p)G - p(1-d_j)L = \bigl[(1-p)G - pL\bigr] + p\,d_j\,L$. The bracket does not depend on $j$. Add the journey's own gain $v_j$ and take away the expected harm $p\,h_j$.
:::

The formula names the three columns of the sheet. **Own gain** is the value. **Expected harm** is the risk, already multiplied by its chance. **Information** is the learning, and now it has a unit: the same as the other two. Nobody has to argue any more about how much "a 4 in learning" is worth.

Put in numbers, all invented, in thousands of pounds.

```python rodar
BAD = 0.4  # chance that the diversion method has a flaw
LOSS = 80  # cost of repeating the flaw in the rest
RATE = 0.002  # the flaw shows in 1 of every 500 requests

# journey: (own gain, harm, requests, share exercised)
journeys = {
    "duplicate diploma": (2, 1, 60, 0.5),
    "see marks": (10, 4, 40_000, 0.7),
    "enrolment": (25, 90, 12_000, 1.0),
}

print("journey           gain  harm  information  total")
for name, (gain, harm, requests, share) in journeys.items():
    notices = share * (1 - (1 - RATE) ** requests)
    information = BAD * notices * LOSS
    total = gain - BAD * harm + information
    print(f"{name:18}{gain:4}{-BAD * harm:6.1f}{information:13.1f}{total:7.1f}")
```

```svg alt="Three journeys with bars for expected harm, own gain and information. Duplicate diploma adds up to 3.4; see marks, 30.8; enrolment, 21" legenda="To the left of the white line, what you expect to lose; to the right, what you expect to gain. The number is the total. Enrolment informs most and charges dearly for it. See marks wins through the yellow part."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="14" y="32" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Duplicate diploma</text><text x="386" y="32" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">3.4</text><rect x="170.6" y="40" width="1.4" height="24" fill="#fb8b8b" opacity=".85"/><rect x="172" y="40" width="7.2" height="24" fill="#6aaeff" opacity=".9"/><rect x="179.2" y="40" width="6.5" height="24" fill="#facc15" opacity=".9"/><text x="14" y="98" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">See marks</text><text x="386" y="98" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">30.8</text><rect x="166.2" y="106" width="5.8" height="24" fill="#fb8b8b" opacity=".85"/><rect x="172" y="106" width="36.0" height="24" fill="#6aaeff" opacity=".9"/><rect x="208.0" y="106" width="80.6" height="24" fill="#facc15" opacity=".9"/><text x="14" y="164" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Enrolment</text><text x="386" y="164" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">21.0</text><rect x="42.4" y="172" width="129.6" height="24" fill="#fb8b8b" opacity=".85"/><rect x="172" y="172" width="90.0" height="24" fill="#6aaeff" opacity=".9"/><rect x="262.0" y="172" width="115.2" height="24" fill="#facc15" opacity=".9"/><path d="M172 28V210" stroke="#e6edf3" stroke-width="2"/><rect x="14" y="220" width="13" height="13" fill="#fb8b8b"/><text x="32" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">expected harm</text><rect x="152" y="220" width="13" height="13" fill="#6aaeff"/><text x="170" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">own gain</text><rect x="280" y="220" width="13" height="13" fill="#facc15"/><text x="298" y="232" font-size="15" text-anchor="start" fill="#a9b7c6">information</text></svg>
```

Three readings.

**The duplicate diploma tells you almost nothing.** Sixty requests in five months show a 1 in 500 flaw 11% of the time, and the journey only exercises half the path. The information is worth 1.8, less than its own gain of 2, which was already small. Amara was right about the risk. The problem is the silence: the team would finish without knowing whether the method is good or they were lucky.

**Enrolment tells you everything, and charges 36 for it.** It is the best teacher on the sheet and the most expensive. The expected harm is greater than the value of the information.

**See marks wins with the middle column.** It tells you 70% of what enrolment tells you and costs 1.6.

The sum also says what would change Lia's mind. Enrolment moves ahead when its harm falls from 90 to below 65.5. That turns a quarrel into a task: is there a way for a failure in enrolment to cost less? A paper waiting list at student services, perhaps, or a written guarantee that nobody loses a place through a system error. **Whoever wants to start with the most valuable should work on the harm, and not on the speech.**

::: limite What this sum hides
There is one flaw only, and in life there are many. The team knows $p$, and nobody does. Requests are treated as independent, and a hundred visits by the same person count for less than a hundred people. Harm appears in money, and losing a university place cannot be paid for in money. Use the sum to find **which number changes the answer**. The right number it does not give you.
:::

## Doubters need stronger proof
The previous sum assumed the programme would go ahead anyway. Heitor does not think like that. He promises support *if* he sees something before enrolment. For him, with nothing new, the answer is no.

Change the chance of a flaw from 40% to 60%. Now $(1-p)G - pL = 40 - 48 = -8$: without information, the best choice is not to run the programme. What is a first journey worth to someone in that position?

::: teorema The minimum that can change a no
If $(1-p)G < pL$, the value of the information from a journey that shows the flaw with chance $d$ is $\max\{0,\ (1-p)G - p(1-d)L\}$. It is zero for as long as
$$ d \le 1 - \frac{(1-p)\,G}{p\,L}. $$
:::

::: demonstracao
Without the journey, the decision is not to go ahead, and the rest is worth zero. With the journey, there are two cases. If the flaw shows, the decision is still not to go ahead, and the rest is worth zero. If it does not show, going ahead is worth $(1-p)G - p(1-d)L$, already weighted by the chances. The decision maker goes ahead only if that is positive. The value is therefore the greater of zero and that amount. It is negative or zero exactly when $p(1-d)L \ge (1-p)G$, which is the condition stated.
:::

With Heitor's numbers, the minimum is $1 - 40/48 \approx 0.17$. The duplicate diploma shows the flaw with chance 0.06. **To Heitor, a perfect duplicate diploma is worth zero.** He may applaud, and he will still decide no.

```svg alt="Two lines for the value of information: the believers' rises from zero to 32; the doubters' stays at zero up to 17% and rises to 40" legenda="On the vertical axis, how much the information is worth. For those who have already approved the programme, any proof helps a little. For those who were about to refuse, weak proof is worth nothing: the red dot marks where it starts to change the decision."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M56 24V204H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M56 204.0L376 69.6" stroke="#34d399" stroke-width="4" fill="none"/><path d="M56 204.0H109.3L376 36.0" stroke="#facc15" stroke-width="4" stroke-dasharray="9 6" fill="none"/><circle cx="109.3" cy="204.0" r="7" fill="#fb8b8b"/><text x="250" y="64" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">the doubters</text><text x="378" y="156" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">the believers</text><text x="114" y="224" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">17%</text><text x="56" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="216.0" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="376" y="224" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="48" y="125.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="48" y="41.0" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><text x="220" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">chance that the first one shows the flaw</text></svg>
```

Look at the right-hand side of the chart. When the proof is strong, it is worth **more** to the doubter (40) than to the believer (32). That makes sense: for someone who was going ahead anyway, the information avoids a loss; for someone about to refuse, it opens a gain that would not exist. The consequence for the choice is practical. Ask first where the decision maker stands. If it is "yes, unless", almost any first journey helps. If it is "no, unless", save your effort: a weak first journey spends the five months and the support, and returns the same no.

How much a piece of information can be worth at most, and why information that does not change the decision is worth zero, belong to [aula:opcoes], where the pilot is seen as the right to give up.

## The order does not change how many lessons there are; it changes who pays for them
Now look at the whole queue, and not only at its head. Migrating calls for skills the team does not have yet: diverting, going back, handling volume, comparing results, writing to both sides, getting through a peak. Each of these lessons will be used for the first time in *some* journey. The first time, there is a chance $q$ of getting it wrong. After that, suppose there is none.

If the lesson "write" is first used in enrolment, the mistake lands on enrolment. If it was used earlier in suspension of studies, it lands there. **The number of lessons is the same in any order. What the order chooses is where each first time happens.**

::: teorema To hurt less, follow increasing harm
Each journey $j$ uses a set of lessons $K_j$ and causes harm $h_j$ for each lesson that fails in it. If only the first use of each lesson can fail, with chance $q$, total expected harm is as small as possible when journeys follow increasing order of $h_j$.
:::

::: demonstracao
The expected harm of an order is $q \sum_s h_{f(s)}$, where $f(s)$ is the first journey in the order that uses lesson $s$. That journey is one of those that use $s$, so $h_{f(s)} \ge \min_{j:\, s \in K_j} h_j$. Summing over lessons, no order goes below $q \sum_s \min_{j:\, s \in K_j} h_j$.

In increasing order of $h$, the first journey to use $s$ is, by definition, the one with least harm among those that use $s$. It reaches the minimum for **every** lesson at once. So it reaches the floor.
:::

The theorem sides with Amara: looking at harm alone, the duplicate diploma goes first. The other side is missing, and that is the time of those who wait. The program adds the two. Each week of waiting costs the value the journey would deliver, and each first use of a lesson costs the harm of the journey where it happens. It tries the 120 orders of five journeys and shows the first three positions of the best one, for several chances of getting it wrong.

```python rodar
from itertools import permutations

ALL = set("divert return volume compare write peak".split())

# journey: (weeks, value per week, harm, lessons it uses)
journeys = {
    "duplicate diploma": (3, 1, 1, {"divert"}),
    "see marks": (5, 4, 3, {"divert", "return", "volume"}),
    "transcript": (6, 3, 6, {"divert", "compare"}),
    "suspension": (8, 8, 40, {"divert", "return", "write"}),
    "enrolment": (12, 15, 90, ALL),
}


def cost(order, failure):
    end, waiting, harm, known = 0, 0, 0.0, set()
    for name in order:
        weeks, value, damage, lessons = journeys[name]
        end += weeks
        waiting += value * end
        harm += failure * damage * len(lessons - known)
        known |= lessons
    return waiting + harm


def best(failure):
    return min(permutations(journeys), key=lambda o: cost(o, failure))


for failure in (0.0, 0.1, 0.2, 0.5, 1.0):
    print(f"{failure:4.0%}", " > ".join(best(failure)[:3]))
```

The answer depends on a single number, and it is about the **team**, not about the journeys.

- A team that never gets the first time wrong should begin with enrolment. It earns most per week.
- The turn comes near 13%. Above that, see marks goes in front.
- At 50%, suspension comes before enrolment, so that writing is learnt in a cheaper place.
- At 100%, enrolment goes to fourth place.

And the duplicate diploma? It never appears among the first three. Following increasing harm, with it at the front, lowers expected harm from 56 to 29 when $q$ is 20%, and raises the cost of waiting from 602 to 763. The theorem is still true. It answers a question that nobody should ask on its own.

This sum explains a disagreement that looks like opinion. The experienced person and the cautious one can have the same scores and the same weights, and recommend opposite orders, because they imagine different teams. Before you discuss the journey, discuss $q$: **of the last five things we did for the first time, how many gave trouble?** If the team brings in someone who has migrated before, $q$ falls, and enrolment moves up the queue. That is the third condition for reviewing the decision, which the first pass had already announced.

::: limite Where the model is prettier than life
Lessons are not switched on and off; the second time also fails, less often. A lesson learnt in one place may not serve in another, and the lesson returns to that in the benefits case. Journeys have dependencies that forbid certain orders. And the harm of several lessons in the same journey may not add up: an enrolment week at a standstill is already the worst case, whether one thing fails or three.
:::

# linhas
## Weights first: what they can and cannot decide
Line 1 of the sheet agrees the weights before seeing scores. Lia's reason was political: once the scores are in, anyone can adjust a weight until they win. There is also a mathematical reason not to worry about them too much.

One journey **dominates** another when its score is greater or equal on every criterion, and greater on at least one. See marks (3, 5, 5, 4) dominates the duplicate diploma (1, 5, 4, 1).

::: lema A dominated journey wins under no weights
If all weights are positive or zero and journey $a$ dominates $b$, the total of $b$ never exceeds that of $a$.
:::

::: demonstracao
The difference between the totals is $\sum_i w_i (a_i - b_i)$. Each term is a non-negative weight times a non-negative difference. The sum is greater than or equal to zero.
:::

The consequence saves meeting time. **Remove dominated journeys before you talk about weights.** The duplicate diploma leaves the sheet without anyone arguing whether safety is worth 3 or 4. See marks and enrolment remain, and between those two there is a real trade.

How much of the decision depends on the weights? The program shares out 100 points among the four criteria, ten at a time, in every possible way, and counts who wins.

```python rodar
from itertools import product

# scores for value, low risk, seam and learning
scores = {
    "see marks": (3, 5, 5, 4),
    "enrolment": (5, 1, 2, 5),
    "duplicate diploma": (1, 5, 4, 1),
}


def tally(steps=10):
    wins = {name: 0 for name in scores} | {"tie": 0}
    for weights in product(range(steps + 1), repeat=4):
        if sum(weights) != steps:
            continue
        sums = {name: sum(w * s for w, s in zip(weights, row)) for name, row in scores.items()}
        top = max(sums.values())
        owners = [n for n, s in sums.items() if s == top]
        key = owners[0] if len(owners) == 1 else "tie"
        wins[key] += 1
    return wins


result = tally()
total = sum(result.values())
print("weight combinations:", total)
for name, times in result.items():
    print(f"{name:18}{times:4}{times / total:7.1%}")
```

See marks wins in 73% of the distributions. Do not read that as "a 73% chance of being right": the distributions are not equally reasonable. Read it like this: for enrolment to win, the group has to defend one of the 71 combinations in which it does. In all of them, value and learning add up to at least 70 of the 100 points, and risk gets at most 30. Will anyone defend that aloud? If so, the conversation is about that weight, and not about the journeys. The limits of the weighted sum, and the other ways of joining scores, are in [aula:tradeoff].

## Value: for whom, and who can see it
The value score joins two things that come apart in the first journey.

**Delivered value** is how much someone's life improves. **Visible value** is how much of that improvement reaches those who decide the programme's future. Replacing the engine that works out fees with an identical one, cheaper to maintain, may have a lot of delivered value and no visible value. The marks screen has both, in a medium dose.

In the seventh journey, visibility is vanity. In the first, it is a livelihood: the programme has no credit yet. That is why Cartwright and colleagues want a piece with enough revenue for the choice to matter [@cartwright2021, insurer example]. The danger lives next door. Those who choose *only* by what is visible choose a handsome front on the same old system, and the part "Break it on purpose" tells what happened to 25 services chosen to set an example.

One question separates the two: **if nobody published the news, who would notice the difference, and on what day?** For see marks, the answer is "students, on Monday". For the duplicate diploma, "a dozen people a month". If the answer is "whoever reads the report", the value belongs to the shop window.

## Low risk: three questions inside one score
The 5 for see marks hides three different answers. They are worth writing down.

1. **If it fails, what breaks?** The screen does not open. Nobody loses a mark, a place or money.
2. **How long to go back?** Minutes, if the diversion is a setting and nobody has written anything. What goes into that sum is in [aula:reversivel].
3. **Who is hit, and who cannot defend themselves?** A student who needs the transcript to renew a grant *today* is hit in a way the average does not show.

The third question almost never enters the score. It changes the journey chosen, or at least the day of the debut. The marks screen is harmless in April and delicate in the week when grants are announced.

And there is the risk the sheet does not have: **the risk of not starting with it.** The old system goes on serving enrolment. If it falls over by itself in the next peak week, the cautious decision will have been the dangerous one. The first condition for reviewing the decision exists for that. Scores on a scale have other defects, which [aula:matrizrisco] demonstrates: do not multiply value by risk without reading that lesson.

## Seam: the criterion you do not add
The other three scores allow trading. A little less value for a little less risk is a reasonable choice. The seam does not: with no diversion point, there is no migration in parts for that journey. The first pass showed the total hiding that zero.

The general rule has two stages: first what **eliminates**, then what **scores**. The care lies in not letting the elimination list grow. Each "this is mandatory" that enters it takes journeys off the table without discussion. Two questions help keep the list short:

- *If this condition fails, does the journey get worse or become impossible?* Only the impossible eliminates.
- *Can the condition be created with work?* If so, it becomes a task with a cost, like the one for the payment slip, and the journey returns to the list later.

The second question has a curious effect. **Opening a seam is sometimes the best first journey.** In the migration of the car problem system, the first piece rebuilt was an entry screen, and it was that screen that came to split traffic between old and new [@fritzsch2019, p. 3]. A piece of modest value bought the possibility of all the others. On the sheet this appears as high learning and low value, and the group tends to underrate it. Migrating a system in use part by part, with operations running during the change, was already being proposed and measured on a real system in the early 2000s [@bianchi2003]. The options for seams belong to [aula:strangler].

## Learning: count the rounds, and not the requests
The learning score is usually given for volume. Enrolment has 12,000 requests in a few days, so it teaches a lot. There are two different things there.

**Volume shows flaws.** Suppose the new screen received $n$ independent requests and none failed. What is the highest failure rate compatible with that?

::: lema The rule of three
If none of $n$ independent requests failed, any failure rate above $3/n$ would have given that clean result with a chance below 5%.
:::

::: demonstracao
At rate $r$, the chance of no failure is $(1-r)^n \le e^{-rn}$, because $1-r \le e^{-r}$. If $r > 3/n$, then $e^{-rn} < e^{-3} \approx 0.0498$.
:::

With 40,000 clean visits, the failure rate is, at that confidence, below 1 in 13,000. With the duplicate diploma's 60, below 1 in 20. That is the difference between knowing and hoping.

**Repetitions teach repair.** Learning means changing something and looking again. Count how many times, in five months, the team can do that.

```svg alt="Five months in three rows: see marks has 21 dots, one a week; duplicate diploma has 5; enrolment has a single dot at the end" legenda="Read from left to right. Enrolment has huge volume and fits in one single dot. Learning by trial needs many dots, and not one big dot."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="153.8" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">month 1</text><path d="M128.0 34V186" stroke="#334155" stroke-width="1.5"/><text x="205.4" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><path d="M179.6 34V186" stroke="#334155" stroke-width="1.5"/><text x="257.0" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><path d="M231.2 34V186" stroke="#334155" stroke-width="1.5"/><text x="308.6" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><path d="M282.8 34V186" stroke="#334155" stroke-width="1.5"/><text x="360.2" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><path d="M334.4 34V186" stroke="#334155" stroke-width="1.5"/><path d="M386 34V186" stroke="#334155" stroke-width="1.5"/><text x="14" y="67" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">See marks</text><path d="M128 62H386" stroke="#34d399" stroke-width="1.5" opacity=".5"/><circle cx="134.1" cy="62" r="4" fill="#34d399"/><circle cx="146.4" cy="62" r="4" fill="#34d399"/><circle cx="158.7" cy="62" r="4" fill="#34d399"/><circle cx="171.0" cy="62" r="4" fill="#34d399"/><circle cx="183.3" cy="62" r="4" fill="#34d399"/><circle cx="195.6" cy="62" r="4" fill="#34d399"/><circle cx="207.9" cy="62" r="4" fill="#34d399"/><circle cx="220.1" cy="62" r="4" fill="#34d399"/><circle cx="232.4" cy="62" r="4" fill="#34d399"/><circle cx="244.7" cy="62" r="4" fill="#34d399"/><circle cx="257.0" cy="62" r="4" fill="#34d399"/><circle cx="269.3" cy="62" r="4" fill="#34d399"/><circle cx="281.6" cy="62" r="4" fill="#34d399"/><circle cx="293.9" cy="62" r="4" fill="#34d399"/><circle cx="306.1" cy="62" r="4" fill="#34d399"/><circle cx="318.4" cy="62" r="4" fill="#34d399"/><circle cx="330.7" cy="62" r="4" fill="#34d399"/><circle cx="343.0" cy="62" r="4" fill="#34d399"/><circle cx="355.3" cy="62" r="4" fill="#34d399"/><circle cx="367.6" cy="62" r="4" fill="#34d399"/><circle cx="379.9" cy="62" r="4" fill="#34d399"/><text x="14" y="115" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Diploma</text><path d="M128 110H386" stroke="#6aaeff" stroke-width="1.5" opacity=".5"/><circle cx="153.8" cy="110" r="4" fill="#6aaeff"/><circle cx="205.4" cy="110" r="4" fill="#6aaeff"/><circle cx="257.0" cy="110" r="4" fill="#6aaeff"/><circle cx="308.6" cy="110" r="4" fill="#6aaeff"/><circle cx="360.2" cy="110" r="4" fill="#6aaeff"/><text x="14" y="163" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Enrolment</text><path d="M128 158H386" stroke="#fb8b8b" stroke-width="1.5" opacity=".5"/><circle cx="377.0" cy="158" r="9" fill="#fb8b8b"/><text x="200" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">each dot: one chance to change and look</text></svg>
```

See marks gives about 21 rounds, one a week. Enrolment gives one. If something comes out crooked on the Tuesday of the peak, the next chance to test the repair is six months away. A journey can have **a lot of volume and little repetition**, and the single score hides the difference. To show a flaw, volume. To learn how to work, repetition.

The sum has a trap. Forty thousand visits in one April week are one April week. They do not include the change of term, the day final marks come out or the small hours when the backup runs. Requests are not independent, and the rule of three becomes optimistic. List the **different days** in the calendar and see how many the first journey crosses.

## The question sheet is worth more than the score
Replacing the learning score with a list solves almost all the problems above. Write what the programme needs to know. Then mark which journey answers it.

| What we need to know | See marks | Enrolment | Duplicate diploma |
|---|---|---|---|
| Does the diversion carry an ordinary day's volume? | yes | yes | no |
| Can we go back in minutes? | yes | yes, with fear | yes |
| Do the new numbers match the old ones? | yes | yes | in part |
| Can we write to both sides and lose nothing? | no | yes | no |
| Does the new system survive the peak week? | no | yes | no |
| Does student services trust what it sees? | yes | yes | almost nobody sees it |
| Do we know how to switch off the old part? | yes | no, for years | yes |

Three uses for the table.

**It shows what the second journey must have.** See marks leaves two questions open: writing, and getting through the peak. The second journey should answer the first of those in a cheap place. Suspending a module writes little, and outside the peak. The sequence stops being "from the least to the most difficult" and becomes "at each step, one new doubt".

**It stops the inflated conclusion.** When see marks goes well, someone will say "we have proved that the migration works". The table replies: we have proved four lines, and enrolment depends on the others.

**It exposes the question nobody wants to ask.** If every journey on the list leaves the same line blank, a journey is missing from the list.

The last line often surprises people. **Knowing how to switch off** is a lesson you only learn by switching off, and almost every programme leaves it to the end. If you can, choose a first journey whose old part can be deleted within weeks. The discipline of deleting belongs to [aula:extrato].

## If no journey fits, cut a thinner one
Sometimes the table shows a gap: the safe journey does not teach, and the one that teaches hurts. The way out is often to **make** the first journey, instead of choosing one from the list. There are four places to cut.

| Cut | For enrolment, it becomes | What is lost |
|---|---|---|
| Read before writing | Checking which places are free | The lesson of writing |
| One moment of the calendar | Late enrolment, with 40 cases a month | The peak |
| One part of the path | Checking prerequisites, with the rest in the old system | Crossing the whole system |
| One group of people | Enrolment for one course | Almost none of the harm per person |

The second line is the least remembered and the richest. Late enrolment uses the same screens, the same rules and the same writing as peak enrolment. It happens every week. Each case is followed by a person at student services, who notices the mistake and puts it right on the spot. It has the difficulty of the most valuable journey with the harm of the small one.

The last line misleads. Cutting by group reduces **how many** people are hit, and not what happens to each, as the decision in the first pass warns. It helps to limit the damage, and does little to make the lesson cheaper.

Look in your dangerous journey for the version of it that already happens slowly. Almost every critical operation has one: the one-off payment, the order by telephone, the second call.

## Two doubts together are not worth the sum of the two
If see marks answers four questions and the duplicate diploma answers two, is it worth doing both at once? Howard warned, in the same 1966 article, that removing two independent doubts together can be worth something different from the sum of removing each [@howard1966]. It can be less and it can be more.

An invented example shows the "more". The programme earns 100 if the diversion *and* the writing both work, and loses 80 if either fails. Each works with a chance of 60%, unrelated to the other. The chance that both work is 36%. Going ahead blind is worth $0.36 \times 100 - 0.64 \times 80 = -15.2$: the best choice is not to go ahead.

- Knowing only about the diversion: if it works, the overall chance rises to 60%, and going ahead is worth $60 - 32 = 28$. That happens 60% of the time. The value is 16.8.
- Knowing only about the writing: by symmetry, 16.8.
- Knowing both: you go ahead only when both work. The value is $0.36 \times 100 = 36$.

The parts add up to 33.6 and the whole is worth 36. Now the "less": if the programme were already good enough to go ahead blind, one of the two pieces of information usually covers part of what the other would cover.

The lesson for the choice: **a journey that answers two linked questions can be worth more than two journeys that answer one each.** And the order of enquiry need not follow the order of importance of the questions. When doubts are independent and each can end the project by itself, there is a rule for the order of testing them, demonstrated in [aula:opcoes].

# quebre
## The least difficult: the pilot left with nothing to test
The United Kingdom decided to join six welfare benefits into one, Universal Credit. The plan had a pilot in April 2013, six months before the national launch. Parliament's audit office followed the programme and left the story in two reports.

In 2011, the pilot was to have four towns and almost every type of claim: unemployment, illness, income support, housing, credit for people in low-paid work, credit for children, couples. In the 2012 plan one type was left. In April 2013, the pilot opened in **one** town, only for new claims from people who were single, childless, fit for work, housed, with a bank account and their papers in order [@nao2013, p. 22 and 23].

```svg alt="Table of seven claim types at three moments. In 2011 all were in the pilot; in 2012 and April 2013, only the jobseekers' claim" legenda="Compare the first column with the other two. The pilot kept its name while almost everything it was meant to test left it. Redrawn from figure 8 of the audit."
<svg viewBox="0 0 400 273" font-family="system-ui"><rect width="400" height="273" fill="#0f1419"/><text x="222" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">2011</text><text x="222" y="37" font-size="15" text-anchor="middle" fill="#a9b7c6">plan</text><text x="290" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">2012</text><text x="290" y="37" font-size="15" text-anchor="middle" fill="#a9b7c6">plan</text><text x="358" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">April</text><text x="358" y="37" font-size="15" text-anchor="middle" fill="#a9b7c6">2013</text><text x="12" y="67" font-size="15" text-anchor="start" fill="#e6edf3">Jobseekers</text><circle cx="222" cy="62" r="9" fill="#34d399"/><circle cx="290" cy="62" r="9" fill="#34d399"/><circle cx="358" cy="62" r="9" fill="#34d399"/><text x="12" y="94" font-size="15" text-anchor="start" fill="#e6edf3">Unable to work</text><circle cx="222" cy="89" r="9" fill="#34d399"/><circle cx="290" cy="89" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="89" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="121" font-size="15" text-anchor="start" fill="#e6edf3">Income support</text><circle cx="222" cy="116" r="9" fill="#34d399"/><circle cx="290" cy="116" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="116" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="148" font-size="15" text-anchor="start" fill="#e6edf3">Housing</text><circle cx="222" cy="143" r="9" fill="#34d399"/><circle cx="290" cy="143" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="143" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="175" font-size="15" text-anchor="start" fill="#e6edf3">In work, low pay</text><circle cx="222" cy="170" r="9" fill="#34d399"/><circle cx="290" cy="170" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="170" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="202" font-size="15" text-anchor="start" fill="#e6edf3">Child credits</text><circle cx="222" cy="197" r="9" fill="#34d399"/><circle cx="290" cy="197" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="197" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="12" y="229" font-size="15" text-anchor="start" fill="#e6edf3">Couples, hard cases</text><circle cx="222" cy="224" r="9" fill="#34d399"/><circle cx="290" cy="224" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="358" cy="224" r="8" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="261" font-size="15" text-anchor="middle" fill="#a9b7c6">filled: included; empty: left out</text></svg>
```

Each cut had a sensible reason. The department delayed three towns so as not to disrupt operations and to keep control [@nao2013, p. 22]. The result was a pilot that did not do what the programme needed to know. Changes in a person's life were reported by telephone. Income was worked out by hand. A review from within government pointed out that it would not cope with large volumes, because complex cases were handled manually [@nao2013, p. 20 and 23]. And the central aim of the policy, getting more people into work, was not built into it [@nao2013, p. 20].

There was good news, and it was true: more than 90% of claims were started online, against a target of 50% [@nao2013, p. 22]. Now ask *whose*. Single people, with a bank account and no complications. The number says a lot about them and little about the others.

The second report, from November 2014, shows the price of learning in the wrong place.

- The plan was to take the simple service across the country. The audit noted that this would teach little about complex cases, unless someone's life changed along the way [@nao2014, p. 9 and 35].
- When couples began to be accepted, about 400 claims came in four months. Three thousand had been expected [@nao2014, p. 38]. A journey can be open and still not teach, for lack of people.
- Of the systems built until then, which cost £196 million, the department expected to reuse £34 million, or 17%, in the final service [@nao2014, p. 55].

It would be unfair to stop here. The same report says that live operation brought improvements: the commitment signed with people looking for work, tried there, was adopted in every jobcentre [@nao2014, p. 9]. The pilot taught **how to serve people**. It did not teach **whether the system would hold**. And there were many other problems, of management, contracts and culture, which the choice of pilot does not explain. The reading that the narrow scope became an obstacle is this lesson's, resting on what the auditors wrote.

The warning sign you can copy is the figure. **Keep the first version of the list of what the first journey was meant to prove.** Each time the scope shrinks, cross off the question that left with it. When only what nobody doubted is left, the journey may still be worth doing for another reason, but it is no longer a test.

## Chosen for its neighbour: the hospital in Spokane
In 2018 the United States Department of Veterans Affairs signed for a new health record system to replace its own, more than 40 years old. There are 170 medical centres. Which would be first?

The region was chosen for a logical reason: Defense already used the same system nearby, and its lessons would be put to use [@oig2020, p. 3]. The first centre was Spokane, with 36 hospital beds and four clinics [@oig2020, p. 1]. Small, close to people who had already done it, with committed leaders. On paper, a textbook first journey.

The neighbour's lessons arrived, and they were bad. At Defense, productivity was still 30% lower 18 months after the change [@oig2020, p. i]. Spokane's leaders planned with that number. But parts of the system would not be ready in time, among them online prescription renewal, the most used route there. On the planned date, the hospital would run with up to 84 workarounds to cover 62 systems at risk of being missing. The inspectors warned, before the debut, that this put patients at risk [@oig2020, p. ii]. The date was postponed. The system went live in October 2020.

Four days later, someone raised a ticket about lost clinical orders. The new system sent orders with a badly filled destination to a queue with no owner, and **did not tell the person who had ordered**. By June 2021 there were more than 11,000. The clinical review found 149 cases of harm to patients, two of them major [@oig2022, p. i and ii]. The department disputed the count of 11,000, saying that some did not belong there [@oig2022, appendix C].

After five centres, in April 2023, the department stopped everything to repair the system and standardise the way of working. The pause lasted about three years [@gao2026, p. 2]. In 2026 deployment resumed: 13 centres in six months, far faster than the first ones. According to the department, four of them generally meet their targets; the auditors note that they did not check the quality of those data and that the satisfaction survey is not finished [@gao2026, highlights and p. 3].

What the case teaches about the **choice**, kept apart from what it teaches about the execution:

- **Small is not the same as harmless.** Thirty-six beds limit how many people are hit. For each one, the harm is whole.
- **The first journey opens with the least finished system.** Whoever goes in front receives the greenest product of all. If the journey cannot tolerate workarounds, it cannot be first, however good the leaders of the place.
- **The serious flaw was silent.** No risk score foresaw it. It appeared when someone complained. The first journey needs a way to notice what did *not* arrive, as well as what gave an error.
- **The lesson takes time.** The department itself came to use a readiness risk profile to set the sequence of hospitals [@va2021, p. 4]. That is learning. It came afterwards.

We do not know whether another hospital would have gone better. A larger one might have gone worse.

## Too small: a hundred mothers-to-be and a hundred professionals
In Denmark, a national health portal tested an electronic pregnancy record. The pilot was designed with care: ten family doctors, one midwives' clinic with a group of five people, one hospital and about a hundred women, for twelve months. Few people, using it all the time, so that everyone became fluent [@hertzum2012, p. 8 and 9 of the manuscript].

It worked in the surgeries. In the hospital it collapsed. Nobody chooses the hour of birth, and shifts rotate. To serve a hundred women who could arrive at any moment, **more than a hundred** doctors and nurses had to use the system. Each met it once in a while, never learnt it, and saw it as a nuisance. For everyone to practise, the pilot would have needed more than a thousand women, and it would no longer have been a pilot [@hertzum2012, p. 9 of the manuscript]. It was ended before seven months, with no conclusion. The researchers who followed the case point to three difficulties: setting the scope, coping with the unexpected and keeping the commitment of the testers and their managers [@bansler2010].

The same article offers the contrast. In a stroke unit, another record was used for **five days**, after five months of preparation, with a support team that imitated by hand, 24 hours a day, the link with the rest of the hospital. It taught a great deal, including what nobody had foreseen [@hertzum2012, p. 7 and 9 of the manuscript].

The rule that follows is arithmetic. **Count how many times a week each person who works with the journey will meet the new way.** If for some group the answer is "less than once", that group will not learn, and its verdict on the system will be a verdict on lack of practice. At the university, that is the duplicate diploma: twelve requests a month, shared among four assistants, give each of them three encounters a month.

## The showpiece: 25 services to set an example
In 2012 the British government chose 25 high-volume services to rebuild from end to end. They would be **exemplars**, and would show ministries a new way of working [@nao2017, p. 29]. The Ministry of Justice chose four, among them booking prison visits, with 4.6 million transactions a year by the ministry's own account, and said clearly that the value also lay in the way of building, to be repeated later in all its services [@moj2013].

By March 2015, 15 were live and another five were open on trial [@gds2015]. By the criterion "deliver something visible", it was a success. The 2017 audit looked at other criteria. Only six of the live ones and two of those on trial had a service integrated from end to end. Of the 22 with data, 12 had benefits greater than cost over ten years, and ten had greater costs. When the programme ended, there was no new initiative of the same kind to carry on [@nao2017, p. 30].

High volume served the job of **delivering**. The job of **informing** stopped halfway: rebuilding the screen without touching the system behind it teaches you to rebuild screens. Take one question to your list: *does this journey cross the old system from one side to the other, or does it stop at the door?* A thin first journey that crosses teaches more than a wide one that stops at the door.

## The shop window has a point too, as long as it goes by another name
The 25 services were chosen to be seen. Inside a team, that choice has a face, and the person who prefers the visible is hardly ever a fool. The scene is composite and fictional, with invented numbers.

A company runs ferries between four towns on a wide river. The crossings system is 19 years old and will leave in parts. There are two candidates to open the queue. The **live map** shows on a phone where each ferry is. It is ready in 6 weeks, does not touch the old system and answers one of the six questions the programme has to answer. **Changing a car booking**, at the smaller port, takes 11 weeks. It happens about 45 times a week, crosses the system from end to end and answers five of the six. Nobody outside the port will notice.

Raimunda, the director, wants the map. In 20 weeks comes the hearing that decides whether the concession continues. "Without a concession, there is no second journey," she says. Vicente, who leads the technical side, thinks the map teaches nothing. In the meeting, what he says is: "it's a great start". Socorro, who serves customers at the smaller port, was not invited. She changes car bookings in a notebook when the system goes down.

### Vicente's silence has a logic
The company's poster says "fail fast". Vicente's bonus depends on delivering without an incident. Fiona Lee and colleagues studied precisely signals that contradict each other: values that support experimenting and rewards that do not. Under **strong** pressure of evaluation, people experimented less when the signals clashed. Under weak pressure the opposite happened: inconsistency came with more experiments [@lee2004]. We read the abstract, of a field study followed by a laboratory one. It helps to explain why Vicente agreed to the map: the journey that teaches is also the one that can fail with his name on it.

Raimunda has research on her side too. Catrien Termeer and Art Dewulf argue, for public policy, that progress should be judged by small wins: they energise the people involved instead of paralysing them. The map is good for that. The authors add a second step, which applause tends to skip: checking whether the wins are **adding up** to a larger change [@termeer2018]. It is a proposal, read in the abstract, and not a measurement of how well it works. The map passes the first step. On its own, it does not pass the second.

### What Vicente said the second time
He went back to Raimunda's office with a sum of three lines.

- Both in a queue will fit: $6 + 11 = 17$ weeks, before the 20 of the hearing.
- Starting with the bookings protects the learning and leaves the directors 11 weeks with nothing to show.
- Starting with the map protects the hearing and leaves 3 weeks of slack, all on the bookings' side.

"I said the map was a great start. That isn't what I think. It's a great **shop window**, and we need one. The first journey is the bookings. I propose the map in front, with a sentence in the minutes."

The sentence: *"The map shows that we can deliver. It does not prove that we can migrate. The bookings journey will answer that, and it starts in week 7 whatever the map's result."*

Raimunda cut "does not prove that we can migrate", afraid the minutes would reach the hearing. Vicente asked for the idea to stay, in other words. What stayed was: "the ability to migrate will be demonstrated by the bookings journey". It is weaker. Both of them signed.

The map came out in week 6 and had 38,000 views in its first week. The regional newspaper printed a photo. On the following Tuesday, Raimunda asked: "what if we did two more like that?". Vicente opened the minutes. The bookings journey started in week 7, with Socorro on the team two days a week. On the third day she showed them the notebook. Half of the changes also swapped the **driver**, and the system had no field for that.

The arrangement had a cost. The 3 weeks of slack went on that field, and the bookings journey went live on the eve of the hearing. Vicente slept badly for a month. Any later, and the company would have arrived there with a pretty map and no migration.

::: exercicio Give the start its right name
Whoever leads wants to open the programme with a showy delivery that teaches little. You have already agreed in public. Write: (a) the sentence with which you go back on it, in up to four lines; (b) the line in the minutes that stops the shop window's success from postponing the journey that teaches.
:::
::: solucao
(a) "In the meeting I said it was a great start, and I should have said more. The delivery is there to have work to show before the hearing, and I agree with it. It does not touch the old system, so we will not learn whether we can migrate. I propose keeping it in front and fixing the date of the one that answers that." (b) "Journey X starts on the 14th, whatever the result of delivery Y. To change this date, the two people named below sign the reason."

**Marking, from 0 to 5.** It corrects your own words without blaming anyone (1). It recognises what the shop window buys, with the reason of whoever wants it (1). It says what it does not answer, in one concrete sentence (1). The line in the minutes has a date and also holds in case of **success** (2). Anyone who hides the disagreement and plans the teaching journey in secret loses a point.
:::

**One step up.** A principal calls the shop window a shop window on day one, and can then support it wholeheartedly. A director hears the word "great" said too quickly and asks what is missing. Raimunda had set up both of the things that silenced Vicente: the bonus for making no mistakes and the sentence "without a concession, there is no second", which made any doubt sound like disloyalty. And she only learnt about the driver because someone, at last, invited the person who used the notebook.

## Those who volunteered: three Brazilian debuts
Brazil has public examples of a well-designed first stage, and each solves a different problem.

**Electronic invoice, 2006: without legal force.** The pilot of the *Nota Fiscal Eletrônica* began in April with 19 volunteer companies, in six states. They issued the electronic invoice *alongside* the paper one, and the electronic one **had no tax validity**. In September it gained it. In December, São Paulo accredited 50 more volunteers. General opening came later [@sefazsp]. The sequence separates two questions: "does the system work?" and "can society use it?". The first was answered in five months without a mistake costing a fine. The weak point is Allcott's: a large company that volunteers does not represent the bakery. The official page lists the phases and does not say what each one taught.

**Pix, 2020: a sample that resembles the whole.** For its instant payment system, the Central Bank of Brazil set restricted operation for 3 November and full operation for the 16th [@pix2020, art. 9]. In the restricted phase, each institution chose who could *pay*. The rule did not leave the choice loose: the sample had to **reflect the institution's customer profile**. It recommended including staff, and also people with accounts at **more than one institution** [@pix2020, art. 108 of the regulation]. The second recommendation is a choice made for information: someone with two accounts tests the passage from one bank to another, which was the novelty. The regulation also said what would happen to anyone who had a problem and did not solve it [@pix2020, art. 110 of the regulation]. Those articles did their work and were repealed in 2025. The idea stayed: whoever joins Pix today also goes through a restricted stage.

**Open Finance, 2020 and 2021: from what does not hurt to what moves money.** The rule set four dates. First, public data on channels and products. Then customers' registration and transaction data, with consent. Then services such as payment. Last, the remaining products [@openfinance2020, art. 55]. It is almost the increasing order of harm from this lesson's theorem. And it charges the price the theorem does not see: public data on branches and fees interests few people. We use the order in the May 2020 wording, read on 29 December 2026; check with the Central Bank which dates applied in practice.

The three cases have something a company alone does not have: a regulator that can **compel** the second stage. Where joining is free, a dull first phase may be the last.

And a reminder that context matters. Three Brazilian government institutions that moved to smaller services over two years reported less development time and less risk in releases, and also the need to automate release and monitoring [@luz2018]. The first journey pays that entry bill. If the preparation is not in the plan, the debut will look like a productivity failure.

## The first one that never ends
Willem van Winden and Daniel van den Buuse studied pilot projects in cities, with cases in Amsterdam. Many vanish after the pilot phase. The authors separate three ways to grow: rolling out to everyone, expanding the project itself and repeating it elsewhere, each with its own demands [@vanwinden2017].

In migrations, the first journey that does not end takes three forms.

**The eternal Monday.** The new screen has served 10% of people for a year. Nobody decides to increase it or to go back. The old system and the new are both maintained, and the programme pays for both.

**The island.** The journey was done in its own way, by a special team, and nothing it built serves the second. That is why it was quick.

**The trophy.** The presentation of the first success is used for two years. The second journey has no date.

All three have the same remedy, and it is written beforehand: **the date on which the second begins, and what must be true for that.** If the criterion is not met, the programme stops and talks. The criterion for each step belongs to [aula:gateonda].

## When the most valuable really is the first
The lesson has insisted on the dangers of starting with enrolment. It would be dishonest to stop there, because in some situations that is the right advice. The sums in "Watch it unfold" say which.

**When waiting is the greatest risk.** If the old system has a real chance of falling over in the next peak week, enrolment's harm $h$ exists *on both paths*. It stops counting against it. The comparison becomes one between failing with a system nobody understands any more and failing with what the team has recently written.

**When the harm can be undone by hand.** The 90 in the sum assumes a lost place. If student services can guarantee the place on paper the same day, for everyone affected, the harm falls to that of a queue and an apology. That has to be tested with people and a clock. "Student services will sort it out" is an assumption about someone else's work.

**When the decision maker is convinced by nothing else.** To someone in the position of no, small journeys are worth zero. There is an honest way to use that: agree *beforehand* what result, in one course's enrolment, would change the decision. Without that agreement, the team takes a large risk to hear "let us see next term".

**When the team has already made its mistakes elsewhere.** With a low $q$, ordering by value is best. Hiring someone who has migrated before, for six months, may cost less than three training journeys.

None of these conditions is "because it is the most important". If that is the only argument on the table, the conversation has not begun.

## Who pays for your lesson?
The first journey is a place where error is accepted so that others receive something better. Someone occupies that place. It is worth looking at who.

The most comfortable choice is those who complain least: the small campus, the evening students, the course with less influence. The risk score of that choice is excellent, because the complaint does not reach the rector's office. The risk has not shrunk. **It has changed owner.** In Spokane, the one who lost the referral was a patient who did not know they were first.

Four commitments fit on half a page:

1. **Tell** those who are among the first, in ordinary language, and say where to complain.
2. **Give a way out:** a route to the old path, with no reason asked, for as long as it exists.
3. **Look after** those affected first, before repairing the system.
4. **Take turns:** whoever went first in this journey does not go first in the next.

There are also those who work. Student services runs two systems during the first journey. If the extra load is not in the plan, it shows in people's mood and gets called "resistance to change". Those who run the journey should score it, and give a reason, as Zuleica did.

## What we did not find
We looked, in open databases in Portuguese and English, for a study that compared similar migrations with different first journeys and measured the outcome of the whole programme. **We did not find one in this search.** Nor did we find a measure of how much of what is learnt in the first journey reaches the second.

What holds this lesson up, then, comes from three places: audited cases, in which many things happen together; studies of learning in rockets, surgery and energy, which are neighbours; and sums with written assumptions. Be wary of anyone who presents a rule with more certainty than that.

# agora
## On Monday: the choice in ninety minutes
Book a room, those who run the journeys, those who decide the money and those who build. Bring the list of journeys and no ready-made scores.

1. **The purpose (10 min).** Each person writes, without speaking: "the first journey must mainly serve to...". Read the answers. If they differ, settle it now.
2. **The questions (20 min).** What does the programme not know and need to know? Write up to eight questions. Cross off those that would change no decision.
3. **What eliminates (10 min).** Which journeys have nowhere to divert? They become a task.
4. **The table (20 min).** Journeys in the columns, questions in the rows. Whoever runs a journey fills in its column.
5. **Harm and return (15 min).** For each one left: what happens to the person affected, how long to go back, how many repetitions in three months.
6. **The choice and the second (15 min).** Choose the first. Write down the **second** and what has to happen for it to begin.

The result fits on one form. This is the university's, filled in:

| Field | Answer |
|---|---|
| First journey | See marks, all courses, introduced gradually |
| Main purpose | Learn to operate; showing a result comes second |
| Questions it answers | An ordinary day's volume; going back in minutes; matching numbers; switching off the old part |
| Questions it does **not** answer | Writing to both sides; the peak week |
| What is special and will not be repeated | Two people on loan from the supplier; no writing |
| Result that would make us stop | More than 1 different mark in 1,000 comparisons, or a return longer than 15 minutes |
| Who goes first, and how they leave | A random 5% per course; a link to the old screen at the top |
| Second journey | Suspension of studies, outside the peak, within 40 days |
| Predictions before the result | Heitor: "nobody will notice". Zuleica: "they will ring to ask whether their mark changed". Lia: "the return will fail the first time" |

The line of predictions takes two minutes and is the most fun to reread.

**When not to use this.** If there is one journey only, or if they all change on the same day by force of law, there is no choice. If the old system is falling over, the first is the one on fire, and the method is another. If the team has already migrated three similar journeys, use the ordinary queue.

## What to say to the person who wanted another
Choosing the first creates a disappointed person, and the programme will need them. Heitor wanted enrolment. Lia has to talk to him before the minutes go out. A conversation that works has four parts:

- **What he is right to want.** "Enrolment is the one that brings most relief. It is written down with a 5, and nobody disputed it."
- **What stands in the way now, in a sentence he can repeat.** "If it fails on the Tuesday of the peak, someone loses their place, and we have not rehearsed the return yet."
- **When its turn will come, and what has to happen.** "After two journeys are live and outside the peak. If we are not there in 60 days, I will bring the conversation back myself."
- **What he gains before then.** "In six weeks you can show the marks screen to the council. The enrolment queue will not have shrunk yet, and it is better that you hear it from me."

The last sentence is hard to say. Those who leave it out spend five months owing an explanation.

## Exercises
::: exercicio 1. First or number 1?
Say, in each case, whether the journey is "the first" in this lesson's sense or only the one in front: (a) a library network starts with loan renewals and has already signed a contract for the other nine screens, with dates; (b) a co-operative starts with the members' register, and the board will only release the money for the second stage after seeing the result; (c) a town council starts with vaccine appointments because the law requires them to change by March.
:::

::: solucao
(a) It is number 1. The result changes nothing, because the rest is contracted. It can still teach *how* to do it, and it is worth asking whether the contract allows the order to change. (b) It is the first: a decision is waiting. What is missing is which result would make the board say no. (c) It is number 1, by obligation. The law chose. The team can use it to learn, and should look for another journey, smaller and earlier, to play the part of first, if there is time.
:::

::: exercicio 2. The sum with other numbers
A network of community pharmacies will migrate stock enquiries or prescription sales. The chance of a flaw is 50%, and repeating it in the rest would cost 60. The flaw, when it exists, hits 1 in 200 requests. Stock enquiry: gain 6, harm 2, 5,000 requests, exercises 40%. Prescription sale: gain 20, harm 50, 800 requests, exercises 90%. Without information, the programme would go ahead. (a) Which is worth more? (b) What harm in the sale would make them equal?
:::

::: solucao
(a) Enquiry: $1-(0.995)^{5000} \approx 1$, so $d = 0.40$. The information is worth $0.5 \times 0.4 \times 60 = 12$. The total is $6 - 1 + 12 = 17$. Sale: $1-(0.995)^{800} \approx 0.98$, so $d \approx 0.88$. The information is worth $0.5 \times 0.88 \times 60 \approx 26.5$. The total is $20 - 25 + 26.5 = 21.5$. Here the **sale** wins.

(b) They are equal when $46.5 - 0.5h = 17$, or $h \approx 59$. The sale wins by a small margin, and the harm score of 50 is a guess about sick people who may leave without their medicine. The responsible answer is: "the sum favours the sale, and we will not decide by it before knowing who guarantees the medicine if the system fails".
:::

::: exercicio 3. Dominance
Four journeys have scores for value, low risk, seam and learning: A (4, 3, 4, 3), B (3, 3, 4, 2), C (2, 5, 3, 3), D (4, 2, 4, 3). Which can be discarded before talking about weights? What changes if the "low risk" criterion is removed?
:::

::: solucao
A dominates B (4≥3, 3≥3, 4≥4, 3≥2) and dominates D (equal in everything, better on risk). A and C remain, trading value and seam for safety. Without the risk criterion, A (4, 4, 3) ties with D in everything, and now dominates C (2, 3, 3). Removing a criterion can *create* dominance. It is a good test for finding who is holding an option up: C is on the table only because of risk.
:::

::: exercicio 4. How many clean days?
The marks screen received 9,000 visits without error in three days. Amara says: "the failure rate is below 1 in 3,000, with 95% confidence". (a) Is the sum right? (b) Give two reasons not to believe it. (c) What would you measure next?
:::

::: solucao
(a) It is: $3/9000 = 1/3000$. (b) Visits are not independent: the same person refreshes the page ten times, and the same class has the same type of mark. And three ordinary days do not include the end of term. A third: "without error" means that nobody *saw* an error; in Spokane, the system gave no warning either. (c) Count people and different types of mark, instead of visits. And compare the mark shown by the new system with the old one, instead of waiting for complaints.
:::

::: exercicio 5. When the order matters less
In the model of lessons, show that if every journey uses exactly the same lessons, expected harm depends only on the first in the queue. What does that say about migrating ten almost identical screens?
:::

::: solucao
If all use the set $K$, the first journey uses every lesson for the first time, and no other has a first time. Expected harm is $q\,\lvert K\rvert\,h_1$, where $h_1$ is the harm of the first. The order of the other nine does not change the harm, and should follow the queue rule, by value and duration. For ten identical screens: choose with care the least harmful for the debut, then forget learning risk and order by what earns most. Care over the *whole* order is only justified when each journey brings something new.
:::

::: exercicio 6. Demonstration: joining doubts
A programme earns $G$ if two independent conditions hold, each with chance $a$, and loses $L$ otherwise. Suppose that, both blind and after learning of only one favourable condition, the best choice is **not** to go ahead. Show that each piece of information alone is worth zero and that the two together are worth $a^2G > 0$.
:::

::: solucao
Blind, the value is zero, because you do not go ahead. Knowing only the first: if it fails, going ahead would give $-L$, and you do not; if it holds, going ahead would give $aG - (1-a)L$, which by assumption is not positive, and you do not. The value with the information is zero, the same as without it. By symmetry, the same holds for the second. With both, you go ahead exactly when both hold, which happens with chance $a^2$ and earns $G$. The value is $a^2G$.

Consequence: a group that assesses doubts one at a time can conclude, without a single wrong sum, that no enquiry is worth it, when the joint enquiry is. It is a strong argument for a thin first journey that crosses the whole system, and against three separate laboratory tests.
:::

## A qualifying case: the health records of Serra do Mel
The fictional town of Serra do Mel has 14 health centres and a records system from 1998. The council will replace it in parts. All the numbers are invented.

Four candidates for first journey:

- **Vaccination card.** Reading and recording. 900 uses a week, in every centre. A recording mistake may lead someone to take a dose again or miss one. There is a daily file that the old system already exports.
- **Repeat prescriptions.** 2,200 a week. It is the longest queue. Failure means going without medicine. The request passes through a single point, a service that another team maintains and that changes in two months.
- **Appointments at the Alto centre.** 150 uses a week, one centre only. The coordinator volunteered, is respected and understands technology. The district has the best internet in town.
- **Monthly report to the state.** Once a month. Nobody in town sees it. If it is late, the town loses funding. It uses data from every other part of the system.

The mayor wants to announce something in six months. The union fears redundancies at reception. The team has five people, and one has taken part in a migration. A 2023 report says that the daily vaccine export "has occasional failures", with no number. The Alto coordinator says that if it is not her centre, she will not take part later.

**Task.** In up to three pages: recommend the first and the second journey; say what each teaches and what it leaves unanswered; write what would change the recommendation; deal with the data that conflict or are missing; and write the paragraph you would read to the union.

::: solucao One defensible answer, and another that is too
**First answer: vaccination, reading only, in three centres drawn at random; then recording.** Separating reading from recording creates a journey that reads, like see marks, and leaves recording for when the numbers match. It has repetition (900 uses a week), people of every kind and a data export already there. Before anything else, a week measuring the export: how many records are missing per day? If more are missing than can be corrected by hand, the seam does not exist, and the journey goes back to the list. The second is recording vaccines, which teaches writing.

**Second answer: appointments at Alto, with a date to leave it.** The learning about operation is good, and the coordinator's support is worth a lot to a team of five. The problem is the whole of Allcott: the best internet, the most willing person, a single centre. The answer is defensible **if** the second centre is chosen now, for being difficult, and if nobody uses Alto's result to predict the time for the other 13.

**What almost no good answer chooses.** Prescriptions, as the first: high harm, a team with no rehearsal and a diversion point that changes in two months. The report: one repetition a month and dependence on everything. But it has a virtue that deserves a line: because it brings together data from every part, it is the best **matching test** for the other journeys.

**The missing number.** "Occasional failures" may be one a year or one a day. The recommendation changes with the case. Anyone who did not notice chose on the strength of an adjective.

**The union.** An honest paragraph says what is known (no reception will be cut at this stage, if that has been decided), what is not known (what changes in the work afterwards) and when people will be heard. Promising "nobody will lose their job" without having that power is a serious fault.

**Marking criteria (10 points).** Distinguishes delivering, rehearsing and informing: 2. Treats the seam as eliminating and checks the export: 2. Compares repetition, and not volume alone: 1. Recognises the bias of volunteers: 1. Writes the second journey and the criterion for starting it: 2. Says what would change the recommendation, with a number: 1. Speaks to the union without promising what it cannot: 1. Two points are lost by anyone who presents a total of scores without saying where they came from.
:::

## A small and feasible piece of research
**Question.** Does the first journey of a migration predict the time taken by the next ones?

**Method.** A multiple case study with 8 to 12 organisations that have finished at least four journeys. For each journey, collect the prediction made the day before and the actual time. Work out the prediction error for the second, third and fourth journeys, with and without the list of what was special about the first. Interview two people per organisation, one who built and one who operates.

**Data.** Task records and minutes. Documents from the time are worth more than memories.

**Threats to validity.** Those who abandoned the migration are not in the sample, and they would teach most; look for at least two stalled cases. The definition of a journey varies between organisations. Actual time depends on holidays, contracts and crises. With 12 cases, the study describes and suggests. It does not estimate an effect.

**What would change this lesson's advice.** If predictions made from a first journey chosen for its likeness to the rest are no better than those made from one chosen for safety, the lesson's emphasis on informing is overdone.

# lembrar
## What is firm and what is still a bet
**Firm, because it is demonstrated.** A dominated journey wins under no weights. Information that does not change the decision is worth zero, and for a doubter there is a minimum below which proof is useless. With lessons that are learnt once, increasing harm is the order that hurts least, and it can be expensive in time. All of this holds within the written assumptions.

**Well supported, elsewhere.** Those who go first are usually different from those who go later, and the difference inflates the prediction. It was measured in an energy programme, with an enormous sample.

**Shown in cases.** Trimming the pilot until only the simple is left removes what it would have taught. A small place can suffer serious harm. A group that uses something rarely does not learn it. These are audited cases, and not experiments.

**A reasonable bet.** That the best first journey is usually the one in the middle: some value, reversible harm, plenty of repetition. Consultancy experience and teams' accounts point that way, and nobody has compared it with the opposite.

## Three open discussions
**Should risk be attacked or avoided at the start?** Boehm says look at it early; caution says run. The two positions meet if you separate *testing* from *suffering*. Seek the dangerous doubt early, in a place where the bad answer hurts nobody. When that place does not exist, the discussion has no general solution. **How to investigate:** compare programmes that ran an isolated test of the biggest doubt before the first journey with programmes that did not. **Threat:** those who run the test may be better organised in everything.

**How much of what is learnt is passed on?** The lesson's models assume that a lesson learnt stays. Madsen and Desai found that knowledge is lost, and that the kind that comes from failures is lost more slowly [@madsen2010]. If eight months pass between the first and second journeys and half the team changes, how much is left? **How to investigate:** measure how many of the first journey's defects recur in the second, by time elapsed and by turnover of people. **Threat:** teams that record defects better will seem to repeat more.

**Can a pilot be honest and political at the same time?** The English study shows purposes piled up and tensions left unresolved [@ettelt2014, p. 8 of the manuscript]. Some see a defect to correct, and others the normal way organisations decide. This lesson stands in the middle: politics is inevitable, and writing down the purpose beforehand makes it open to discussion. That is an opinion.

## What would make this lesson change its advice
- A study that compared programmes and showed that starting with the most valuable gives a better result, even counting those that failed.
- Evidence that learning hardly passes from one journey to another. In that case the first would have nothing special about it, and the ordinary queue would do.
- Tools that made going back so cheap that the harm of a first time was close to zero. The five-journey sum shows what happens: the most valuable goes to the front.

## If you keep four sentences
- **The first has three jobs:** deliver, rehearse and inform. Ask which one is missing.
- **The safest may not teach; the most valuable may teach on the wrong person.**
- **Count the repetitions**, and not only the requests.
- **Write down the second** on the day you choose the first.
