# ideia
## A cut is three choices under one name
The first pass compared domain, cohort and percentage. Here "group" means any set of people chosen by a characteristic; "cohort" is another word for it. In a meeting, the three words tend to compete for the same seat: "do we go by region or by percentage?" They are not rivals. Each one answers a different question, and every migration answers all three, even when nobody notices.

Think of each request as a pair: **who** is asking and **what** they are asking for. Card 17 checks its balance. Card 17 buys credit. Card 903 checks its balance. A cut is a rule that looks at the pair and says "new" or "old".

::: definicao Cut
Let $C$ be the set of people who use the system and $F$ the set of things they can do with it. A **cut** is a part $N \subseteq C \times F$: the pairs served by the new system. A **plan** is a sequence of cuts $N_1, N_2, \dots, N_k$ that ends at $C \times F$. The plan is **growing** when $N_i \subseteq N_{i+1}$: nobody who has moved goes back unless someone decides so.
:::

Now the three names become precise.

- **Domain** chooses within $F$. Everybody moves, for some of the functions: $N = C \times F'$.
- **Group** chooses within $C$ by a characteristic: region, branch, type of contract, link with the company. $N = C' \times F$.
- **Percentage** also chooses within $C$, and the characteristic is a number with no meaning, drawn from the person's code.

A percentage, then, is a group. The difference lies in *how* the group was formed, and it changes everything that follows. A region gathers people who resemble each other and differ from the rest. A random draw gathers people who resemble the rest. The first contains the damage. The second teaches you what will happen to everyone. **No cut does both well at the same time**, and much of this lesson is about that conflict.

```svg alt="Three equal grids, with people in the rows and functions in the columns. In the domain grid one whole column is filled; in the group grid, two neighbouring rows; in the percentage grid, two scattered rows" legenda="Each row is a person, each column is a function, and green has moved to the new system. The filled area is similar in all three. The shape changes, and the shape decides what you can prove."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">rows: people; columns: functions</text><rect x="24" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="40" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="78" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="135" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="24" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="49" y="173" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="74" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="99" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><text x="73" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Domain</text><text x="73" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">one function</text><rect x="150" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="59" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="175" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="200" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="225" y="97" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="150" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="175" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="200" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="225" y="116" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="150" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="154" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="150" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="175" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="200" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="225" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><text x="199" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Group</text><text x="199" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">similar people</text><rect x="276" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="40" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="301" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="326" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="351" y="59" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="276" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="78" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="97" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="116" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="135" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="276" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="301" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="326" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="351" y="154" width="22" height="16" rx="3" fill="#34d399" stroke="#34d399"/><rect x="276" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="301" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="326" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><rect x="351" y="173" width="22" height="16" rx="3" fill="#2a3139" stroke="#4b5563"/><text x="325" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Percentage</text><text x="325" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">varied people</text></svg>
```

## What each shape lets you prove
To prove, here, means to answer with data a question somebody asked beforehand. There are four questions.

| Question | Domain | Group | Random percentage |
|---|---|---|---|
| Is this function right? | Yes, with every type of customer | Yes, for the customers in the group | Yes, in proportion to how often cases appear |
| Can the person do everything from start to finish? | No; they cross both systems | Yes | Yes |
| Will the rest of the public get the same result? | For this function, yes | Unknown | Yes, within the margin of the sample |
| Can it take the full load? | Only for this function | No | No, until you are close to 100% |

The last row is a surprise. A small, well-drawn percentage proves a lot about people and almost nothing about volume. Five per cent of the cards make five per cent of the load. The defect that is born when everyone arrives together waits, untouched, for the last wave. The part "Break it on purpose" has a bank that found this out with 5.2 million customers.

The second row counts against the domain. If you moved only the balance check, you proved the balance check, and you left each person with one foot in each system. Among the reasons the British bank TSB gave for not migrating in stages was this one: if it split by product or by sort code, customers would lose the single view of their products [@pra2022, p. 23]. The reason is real. What was done with it is another story.

## What each shape lets you undo
Going back also comes in three shapes.

**By domain**, one function goes back for everybody. The decision is quick, because the function has a name, and the reach is the whole public. If the function writes data, the data has to go back too; the cost of that is worked out in [aula:reversivel].

**By group**, a place goes back. You can ring the branch, warn people, send someone. In exchange, the people in the group feel both the going and the coming back, and they are always the same people.

**By percentage**, a number goes back. It is the fastest return to carry out and the hardest to explain: without looking up the rule, nobody can say whether Celeste was in or out. When she rings to complain, the person who answers needs to see that on the screen. A percentage cut without this information at the help desk drops the confusion into the lap of whoever rang.

One warning holds for all three. **Lowering the percentage stops the hurting and does not heal.** Whoever received a wrong balance still has it until somebody corrects it. The plan needs the list of who was on the new system, with the date and time they entered and left. Without that list, the team knows the size of the damage and not its address.

## Where the idea of moving little by little came from
Three fields reached it by separate roads, and each one kept a piece.

**Medicine and public health** needed to evaluate programmes that cannot be allocated person by person. The way out was to randomise the *order* in which places receive the programme, until all of them have it. The design is called the **stepped wedge**, because the table of places by month takes that shape. Michael Hussey and James Hughes published in 2007 the reference used to design and analyse these studies [@hussey2007]. Health kept the question "how do I know it was the programme, and not time passing?"

**Software operations** inherited the image of the canaries taken down coal mines: the bird felt the gas before people did. Google's manual defines the practice as exposing a small part for a limited time, comparing it with the rest and only then going on [@srecanario]. It kept the question "how much damage fits before anyone notices?" The image is good, and uncomfortable: the canary did not choose to be there. We will return to that.

**Government** has done it for decades with duties and services, often without calling it an experiment. Brazil replaced paper ballots with electronic voting machines by size of municipality. It changed how companies report on their workers by size of revenue. It switched on Pix, its instant payment system, for a sample of customers before switching it on for the country. These three cases appear below, and in each one the shape of the cut decided what could be learned.

The three traditions seldom read each other. Programmers rediscover problems that epidemiology has studied for decades. People who evaluate public policy seldom think about a way back.

## Neighbours that share the subject
**Deployment strategies**, such as canary and blue-green, tell you how to put a version live. They are in [aula:canario]. This lesson serves a change of *system*, which lasts for months and carries data.

**Shadow running** compares without anyone receiving the new answer; see [aula:sombra]. It comes before the cut and settles another doubt: are the answers the same?

**The order of the journeys** is a cut by domain seen from close up, and it has its own lesson: [aula:primeirajornada].

**The point of no return** is the moment when lowering the percentage stops working. It lives in [aula:corte]. **Who owns the data** in each phase lives in [aula:fonteverdade].

Here there is a single question: *who goes first, how many go, and what does that let us know?*

# imagine
The choir is right on three points. Changing one voice section at a time contains the mistake. It also hides what the other sections will feel. And the split has to be stable, because nobody sings half of each arrangement.

The image hides three things, and all of them weigh on a real migration.

**In a choir, everybody hears everybody.** The conductor notices the mistake in the first bar. In a system, the error of one person in twenty can take days to become a number that someone looks at. The distance between the error and the warning is what costs most, and the part "Watch it run" does that sum.

**In a choir, each person sings their own part.** Customers are not independent in that way. A family card has four owners. A transfer has two ends. If one end is on the new system and the other on the old one, the cut went *through the middle* of an operation. The part "Line by line" shows how to find out where you can cut.

**In a choir, the singers know it is a rehearsal.** The customer in the first wave usually does not. They find out when the bus refuses the card, at six in the morning. Choosing who rehearses in front of a paying audience is a choice about people, and it deserves a rule you could say out loud.

# preveja
## Four hunches that spoil the choice of a cut
**"Five per cent is only a few people."** Five per cent is a fraction, and damage is counted in people. Out of 120,000 members, it is 6,000. For each one of them, the exposure was not 5%: it was 100%. The fraction describes the risk of the person who decides. The whole number describes the risk of the people who use the service.

**"If 5% went through, 100% will."** The sentence assumes that the rest resemble the 5% and that quantity is the only thing that changes. The first half holds only with a random draw. The second hardly ever holds in full: queues, locks and limits appear with volume.

**"Let us start with the simple cases."** It looks like prudence. It is also a decision to measure the wrong part. The British government did this with Universal Credit, the benefit that replaced six others. From 2013, the first people in were mainly single adults with no children, no work and no housing costs: the claims that were simplest to manage [@nao2018, item 1.9]. An early evaluation showed that people on the new benefit were four percentage points more likely to find work in the first six months. The national audit office read the result and answered that nobody knows whether it holds for the whole programme: those offices served people with relatively simple needs and had more resources per person [@nao2018, p. 9].

The size of the difference appeared later. In December 2017, 91% of claims with only the basic element were paid in full and on time. With help for housing, 76%. With help for childcare, 68% [@nao2018, figure 11]. These figures come from the service that followed, and not from the first one, so the comparison illustrates the pilot's blind spot and does not measure it. It shows that "simple" and "complete" were two systems from the point of view of whoever was waiting for the money.

**"Staff are the ideal group to start with."** They are excellent for one thing: reporting. They know the product, have someone to write to and forgive. They are poor at representing. A bank employee has had an account for years, a recent phone, a password that works and a colleague at the next desk. The person who recovered access yesterday, shares the phone with a daughter or uses the app in the street with a weak signal is not in the room.

## Zero defects in the wrong group prove nothing, however large the group
The last hunch deserves a sum. Suppose the new system fails 30% of the time for people who pay through an authorised representative, and never for the others. Only 2% of customers use a representative. Overall, the failure is $0.02 \times 0.30 = 0.6\%$.

With 500 customers **drawn at random**, the chance of seeing no case is $(1-0.006)^{500} \approx 5\%$. A random cut finds the defect in 95 out of 100 attempts.

With 500 **members of staff**, none of whom is represented by someone else, the chance of not seeing it is 100%. With 5,000 staff, the same. Size does not repair composition.

Medicine has a name for this hole. Luke Oakden-Rayner and colleagues use **hidden stratification** for the case where a set contains subgroups nobody labelled, and the average result, dominated by the large ones, hides poor performance in a small one. In systems that read medical images, they found differences of up to 20% in subgroups that matter for care [@oakden2019, p. 1]. Their warning about medicine is useful here: the rare case tends to be the serious one.

::: exemplo Before you choose, write down who is missing
For each candidate group, complete the sentence "in this group there is **nobody** who...". At Rota Sul, the staff depot has nobody who: travels free as an older person; tops up in cash; shares the card; changes to another company's bus; travels after midnight. Those are five lines of the plan for the second wave, written in two minutes.
:::

## The hunch about the experiment itself
There is one more error of prediction, and it is about people. Planners imagine that the public accepts a careful test more readily than a change imposed on everyone. Research found the opposite.

Michelle Meyer and colleagues ran 16 studies with 5,873 participants. They described a decision, such as giving doctors a list of precautions on a badge or on a poster. Each option, alone, was well accepted. Drawing lots for who gets which, in order to find the better one, was judged less appropriate than imposing either on everybody [@meyer2019]. A second set of studies, with 1,955 people, looked for a simpler explanation, that people were only reacting to the option they liked less. It found people who approved of both options and still rejected the draw [@heck2020].

These are scenarios read on a screen, mostly by participants in the United States, and not customers of a bank on the day of the change. The finding is still a warning in two directions. Those who run the change should not conclude that silence is consent. And those who criticise the draw should notice that the alternative is usually to impose the novelty on everyone, without knowing whether it works.

# rodar
## How many people the group needs
The question "5% or 10%?" is badly put. What decides is how many people it takes for a problem to appear, and that depends on the size of the problem. There are three questions, with three sums.

**The defect that should never happen.** A negative balance where that is impossible, a payment made twice. One case is already an alarm. If the defect hits a fraction $d$ of people, the chance that a group of $n$ sees none is $(1-d)^n$. To bring it below 5%, you need

$$ n \ge \frac{\ln 0.05}{\ln(1-d)} \approx \frac{3}{d}. $$

This is the doctors' **rule of three**, recalled in a short and much-cited note [@eypasch1995]. A defect in every 200 people asks for 598. The lesson [aula:sombra] uses the same sum for comparisons.

**What was already happening and got worse.** Network failure, wrong password, declined payment: there is always some. One case is no alarm. You have to compare two rates, the one in the new group and the one in the rest, and separate the worsening from chance. If the rate was $p_0$, if the worsening that matters takes it to $p_1$, and if a part $f$ of the people is on the new system, the total number of people needed is

$$ n = \frac{(z_a + z_b)^2}{(p_1 - p_0)^2} \left( \frac{p_1(1-p_1)}{f} + \frac{p_0(1-p_0)}{1-f} \right). $$

The two $z$ values come from your own choices. The program uses $z_a = 1.645$, which accepts 5% of false alarms, and $z_b = 0.842$, which finds the worsening 80% of the times it exists. The brackets add the noise of the two groups. The smaller one rules: when $f$ is small, the first term dominates.

```python rodar
from math import ceil

ALARM, POWER = 1.645, 0.842


def people(before, after, share):
    noise = after * (1 - after) / share
    noise += before * (1 - before) / (1 - share)
    total = (ALARM + POWER) ** 2 * noise / (after - before) ** 2
    return ceil(total * share), ceil(total)


print("from -> to    wave  in the group    in total")
for before, after in ((0.01, 0.02), (0.01, 0.012), (0.001, 0.002)):
    for share in (0.01, 0.05, 0.50):
        group, total = people(before, after, share)
        print(f"{before:.1%} -> {after:.1%} {share:>5.0%} {group:>11,} {total:>13,}")
```

Read the "in the group" column, then compare the blocks. A doubling from 1% to 2% shows up with about 1,200 people in the wave, whether the wave is 1% or 5%. A rise from 1% to 1.2% asks for more than 18,000. **What makes proof expensive is the subtlety of the defect, and not the percentage.** When the change falls by half, the number of people goes up fourfold.

The last column is the one that sinks plans. A company with 100,000 customers cannot, with a 1% wave, see a rate double from 1% to 2%: it would need 121,848 people in all. It has two honest ways out. It can enlarge the wave, or admit that the first one is there to catch gross defects and not to confirm quality.

**What hits only some people.** Go back to payment through a representative. The sum holds inside the subgroup. If 2% of people use it and the random wave has 6,000, about 120 of them are there. For a problem that is rare among them, that is few. When a subgroup matters, reserve places for it instead of hoping that the draw will bring enough.

::: limite What these sums assume
That each person counts once and does not influence another. That the period of observation reaches the defect. That the comparison rate is measured over the same period. And that somebody defined "a worsening that matters" **before** looking. The next two parts deal with what happens when the first two fail.
:::

## Ten depots are worth at most five hundred people
Rota Sul is thinking of cutting by depot. Ten depots, 500 cards in each: 5,000 cards, a group that seems huge. How much does it prove?

People at the same depot resemble each other. They use the same routes, the same top-up machines, the same inspector. If a machine is faulty, they all feel it. The data repeats the same news many times. Statisticians measure this resemblance with a number $\rho$, the **intracluster correlation**: 0 when people in the group are as different from each other as any others, 1 when they are identical. From it you work out the **effective sample size**, the number of independent people who would give the same information [@killip2004]. With $k$ groups of $m$ people:

$$ n_{ef} = \frac{k\,m}{1 + (m-1)\rho}. $$

::: teorema The ceiling of the group
If $\rho > 0$, the effective sample size of $k$ groups is below $k/\rho$, however many people there are in each.
:::

::: demonstracao
Since $0 < \rho \le 1$, we have $1 + (m-1)\rho = (1 - \rho) + m\rho \ge m\rho$. So $n_{ef} \le km/(m\rho) = k/\rho$. Equality would require $\rho = 1$; for $\rho < 1$ the inequality is strict. As $m$ grows, $n_{ef}$ approaches $k/\rho$ and never arrives.
:::

```python rodar
def worth(groups, people, likeness):
    inflation = 1 + (people - 1) * likeness
    return groups * people / inflation


print("depots  people in each  total  worth")
for groups, people in ((1, 5000), (10, 500), (10, 5000), (100, 50)):
    w = worth(groups, people, 0.02)
    print(f"{groups:>6} {people:>15} {groups * people:>6} {w:>6.0f}")
```

With $\rho = 0.02$, a small resemblance, a depot of 5,000 people is worth 50. Ten depots of 500 are worth 455. Filling the ten up to 5,000 each multiplies the exposed public by ten and takes the evidence from 455 to 495. **To learn more, add groups, and not people.** A hundred groups of 50 are worth 2,525 with the same 5,000 people.

The value of $\rho$ is a guess until it is measured. Work it out from the data of the old system: how much does the failure rate already vary between depots, today, with no change at all?

The same sum turns up in disguise when you measure requests. A passenger makes six checks a day. Six thousand checks may be a thousand people, and the six from each are not independent. Zhenyu Zhao, Mandie Liu and Anirban Deb, of Uber, warn that treating observations of the same person as independent raises false alarms, and they correct for it in the company's gradual release system [@zhao2019, p. 4]. The practical rule fits on one line: **count in the unit you cut by**. If you cut by card, count cards.

## Looking every day changes the sum
The team opens the dashboard every morning. On the eighth day the difference went over the limit, and somebody shouts. How often does that happen with no defect at all?

```python rodar
import random


def false_alarms(looks, limit, rounds=3000):
    luck = random.Random(15)
    false = 0
    for _ in range(rounds):
        total = 0.0
        for day in range(1, looks + 1):
            total += luck.gauss(0, 1)
            if total / day**0.5 > limit:
                false += 1
                break
    return false / rounds


print("looks  limit 1.645  limit 3.09")
for looks in (1, 5, 20, 50):
    usual = false_alarms(looks, 1.645)
    high = false_alarms(looks, 3.09)
    print(f"{looks:>5} {usual:>12.1%} {high:>11.1%}")
```

The first row checks out: with one look, false alarms stay near the promised 5%. With 20 looks at the same limit, they pass one in five. Nobody cheated. Each look is a new ticket in the lottery of chance. Ramesh Johari, Leo Pekelis and David Walsh showed that, with 10,000 observations, this continuous peeking can multiply false alarms by five, and proposed measures that stay valid whenever you look [@johari2019, p. 3].

In a migration, to stop looking is not an option: the aim is to see the damage early. There are two ways out. The plain one is to ask more of each look, as in the right-hand column, where a limit of 3.09 keeps false alarms near 1% even with 50 looks. The price is that a small worsening takes longer to show. The other is a **sequential** test, made to be consulted at every data point. Michael Lindon, Chris Sanden and Vaché Shirikian report a case at Netflix where such a test pointed to a fall in playback starts in about 11 seconds [@lindon2022, p. 8]. It was a gross defect, with a lot of traffic, told by the people who built the tool. Do not expect 11 seconds at the credit union.

The cost of being wrong is lopsided here, and that changes the choice. A false alarm costs a rollback and an afternoon of investigation. A defect not seen costs people. For the first waves, accept false alarms. To declare "ready", ask for more.

## A smaller wave protects against one thing only: delay
Everybody says that a small wave reduces the damage. The sum shows on what condition.

Suppose $\lambda$ people arrive each day, the wave takes a part $f$ of them to the new system, and the defect hits a part $d$. People are hurt at a rate of $r = f\lambda d$ a day. The dashboard needs $c$ cases to go off. After that, $D$ days pass until the rollback ends: someone wakes up, checks, decides, carries it out.

::: teorema Part of the damage does not depend on the wave
The expected number of people affected is $c + f\lambda d\,D$, and the time until the alarm is $c/(f\lambda d)$. If each day of waiting costs $w$ and each person affected costs $h$, the wave that minimises the total cost is
$$ f^* = \frac{1}{\lambda d}\sqrt{\frac{w\,c}{h\,D}}, $$
capped at 100%.
:::

::: demonstracao
The alarm comes at the $c$-th case; until then $c$ people are hurt, whatever the rate, and $c/r$ days pass on average. During $D$, the rate continues and adds $rD$. The sum is $c + rD$.

The cost is $K(r) = w\,c/r + h\,(c + rD)$. The derivative $-wc/r^2 + hD$ is zero at $r^* = \sqrt{wc/(hD)}$. Before that it is negative, after it positive, so the minimum is there. Dividing by $\lambda d$ gives $f^*$. If the result is above 1, the cost falls over the whole permitted range, and the best choice is $f = 1$.
:::

```python rodar
def wave(share, daily=20000, defect=0.01, signals=30, delay=0.25):
    rate = share * daily * defect
    days = signals / rate
    hurt = signals + rate * delay
    return days, hurt


print("wave   days until the alarm   people affected")
for share in (0.01, 0.05, 0.25, 1.0):
    days, hurt = wave(share)
    print(f"{share:>4.0%} {days:>22.2f} {hurt:>17.1f}")
```

From 1% to 100%, the exposed public grows a hundredfold. The people affected go from 30 to 80. The first 30 are the **price of the alarm**, and no wave reduces it: the dashboard sees only after they have suffered. What the wave controls is what happens during the delay.

```svg alt="Four bars for waves of 1%, 5%, 25% and 100%. All share the same base of 30 people; the upper part grows from almost nothing to 50 people" legenda="People affected by the time the rollback ends, using the numbers from the program. The blue base is the same in every bar: it is what the alarm needs to go off. The pink part is the delay in going back."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">people affected</text><rect x="52" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="52" y="142.0" width="50" height="1.5" fill="#f472b6"/><text x="77" y="134.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">30.5</text><text x="77" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">1%</text><rect x="138" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="138" y="138.4" width="50" height="5.1" fill="#f472b6"/><text x="163" y="130.375" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">32.5</text><text x="163" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">5%</text><rect x="224" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="224" y="117.9" width="50" height="25.6" fill="#f472b6"/><text x="249" y="109.875" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">42.5</text><text x="249" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">25%</text><rect x="310" y="143.5" width="50" height="61.49999999999999" fill="#6aaeff"/><rect x="310" y="41.0" width="50" height="102.5" fill="#f472b6"/><text x="335" y="33.000000000000014" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">80</text><text x="335" y="225" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><path d="M36 205H384" stroke="#94a3b8" stroke-width="2"/><path d="M36 143.5H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><rect x="40" y="238" width="14" height="14" fill="#6aaeff"/><text x="60" y="250" font-size="15" text-anchor="start" fill="#e6edf3">before the alarm</text><rect x="222" y="238" width="14" height="14" fill="#f472b6"/><text x="242" y="250" font-size="15" text-anchor="start" fill="#e6edf3">while rolling back</text></svg>
```

This reorders the work. Reducing $c$ (a better signal, a check that goes off at the first impossible balance) helps in any wave. Reducing $D$ (automatic rollback) allows larger waves with the same damage. Shrinking $f$ without touching the other two buys little and costs calendar: at 1%, the alarm in this sum takes 15 days.

The formula says one more thing. The cost of waiting enters through a square root. If you are twice as pressed, you do not double the wave: you multiply it by 1.4. The model is this lesson's own, and its numbers are invented. It assumes a constant and independent defect, and the last part of this section shows one that is not.

## Three ways to choose the next step
The plan has to say when the wave grows. Zhao, Liu and Deb compared three rules on Uber data, simulating harmless changes and faulty ones [@zhao2019, p. 7-9].

**By calendar.** One step a day: 1%, 5%, 20%, 50%. It is transparent and blind: it climbs even if there are not yet enough people to conclude anything.

**By proof.** The next step has the size needed to see the agreed worsening. It is the sum from the first part of this section, done again at every step.

**By risk.** The next step is the largest one that keeps small the chance of passing an agreed amount of damage, for example a thousand people harmed. With each data point the estimate of the damage changes, and the step changes with it.

On the real data, all three found the defect 97% of the time or more. The rule by risk finished sooner: on average, 44 hours to find the defect, against 58 for the slow calendar. The average damage was similar, from 124 to 141 in the unit they use. The authors warn that the order may change with other settings and recommend **starting with the calendar**, because it is the clearest for those who operate it [@zhao2019, p. 9-10]. That is advice from people presenting the sophisticated version, and so it is worth hearing.

The published ladders show that not all steps measure the same thing.

| Who | Order described | What differs between the steps |
|---|---|---|
| Azure [@li2020, p. 2 of the PDF] | staging, canary, pilot, light region, heavier region, half of the region pairs, the other half | Place and load; pairs never change together |
| Meta, web page server [@grubic2023, p. 9 of the PDF] | staff traffic, 2% of the public, the rest | First those who report, then those who represent |
| Uber template [@zhao2019, p. 4] | 1%, 5%, 20%, 50%, 100% | Only size; a control of equal size up to the half |
| Pix [@bcb217, p. 39] | chosen customers pay for 13 days, then everyone | Public and opening hours |

Notice the detail in Azure. Regions work in pairs, each one the reserve of the other. The last split puts half of the pairs on each side, so that one defect does not bring down a region and its reserve on the same day. **The cut respects the emergency plan.** Ask the same of your wave: if it fails completely, are the people who come to the rescue outside it?

And notice the Uber template: there is a comparison group **of the same size** as the wave, and not "all the rest". It is cleaner to compare those marked to change with those marked, in the same way and on the same day, not to change.

## The slowest defect sets the length of each wave
The formula assumes that people feel the problem at once. Many defects wait. In Microsoft's cloud, a paper on the system that decides whether a deployment continues shows a problem detected more than 32 hours after the deployment, with no peak at the start. The system watches the first hour with a fast part and the following 30 days with a slower one [@li2020, p. 5-6 of the PDF].

A migration has worse calendars than that. Month-end close, the bill, the price adjustment, the annual tax. A wave that spent three weeks live and did not cross a month end **did not prove the month end**. Write, for each wave, the list of what it crosses. That list sets the duration, and not the patience of the board.

There is also a defect that improves on its own and misleads in the opposite direction. In the first week, people make mistakes because the screen changed, and not because the system fails. If you compare veterans of the old system with newcomers to the new one, you measure learning. The way out is to compare by time since joining: the second week of wave 2 with the second week of wave 3. If the error curve is the same in each wave and falls with the days, it is learning, and it asks for help on the screen. If it starts higher at each wave, it is a volume defect, and it asks for a stop.

# linhas
## The bucket makes three promises, and each one can be broken
Lines 4 and 5 of the program fit in one sentence: apply a fixed sum to the card code and compare it with the percentage. The sentence hides three promises.

::: teorema Waves by bucket only grow
Let $b(x)$ be a number from 0 to 99 that depends only on the card $x$, and let $N_p = \{x : b(x) < p\}$ be the wave of percentage $p$. If $p \le q$, then $N_p \subseteq N_q$.
:::

::: demonstracao
If $x \in N_p$, then $b(x) < p \le q$, so $x \in N_q$. The proof uses a single hypothesis: $b(x)$ is the same number in both sums. Changing the function, the salt or the number of buckets between waves breaks that hypothesis, and then $N_p$ and $N_q$ may have nothing to do with each other.
:::

**First promise: stability.** It is the one in the theorem. It falls when someone changes `% 100` to `% 1000` in order to open at 0.5%. The change looks like a refinement and redraws everybody. If the company may want fine steps, start with 10,000 buckets on day one.

**Second promise: proportion.** Buckets below 5 should catch about 5% of the people. That depends on the card code spreading well, and on nobody having touched the list along the way.

**Third promise: independence.** Those who fell into this change's wave should be no more likely to fall into the next one. Hardly anyone checks this, and it fails by default.

```python rodar
from hashlib import sha256
from zlib import crc32


def times(bucket, cards=4000, changes=20):
    counts = {}
    for n in range(cards):
        v = sum(bucket(m, n) < 5 for m in range(changes))
        counts[v] = counts.get(v, 0) + 1
    return dict(sorted(counts.items()))


def always(m, n):
    return crc32(f"card-{n}".encode()) % 100


def salted(m, n):
    text = f"change-{m}:card-{n}".encode()
    return int(sha256(text).hexdigest(), 16) % 100


print("the same sum:", times(always))
print("salt per change:", times(salted))


def differences():
    return {crc32(b"A:%04d" % n) ^ crc32(b"B:%04d" % n) for n in range(1000)}


print("CRC with salts A and B, distinct differences:", len(differences()))
```

With the same sum for every change, 204 cards out of 4,000 are in the first group **all twenty times**. The other 3,796 never are. A defect in change 3 falls on the same people as a defect in change 11. Without deciding to, the company created a class of permanent test customers. They will complain more, use the service less, perhaps leave, and nobody will connect one thing with the other.

The correction is to join to the card code a text that belongs to each change, the **salt**. With it, the burden spreads: most people go early in none, one or two changes, and nobody goes above five. There is a statistical reason too. The team that looks after experiments at Microsoft recommends different seeds so that the allocation of one test does not carry the effect of the previous one [@fabijan2019, p. 4].

The last line of the output holds a trap for those who correct halfway. CRC-32, which the first pass uses because it is stable and short, was made to find transmission errors. Changing the salt in front of codes of equal length changes the result **always by the same difference**. The sums look new and remain tied. For a single wave, CRC will do. For many changes over the year, use a digest function such as SHA-256, with salt, which is what the program does.

## Check that the 5% really is 5%
The second promise has a test, and it is cheap. If the wave is 5% of 120,000, you expect 6,000. Chance makes it vary a little. How much?

```python rodar
from math import erfc, sqrt


def suspicion(on_new, total, share):
    expected = total * share
    spread = sqrt(total * share * (1 - share))
    z = (on_new - expected) / spread
    return z, erfc(abs(z) / sqrt(2))


for on_new in (6060, 6200, 5600):
    z, chance = suspicion(on_new, 120_000, 0.05)
    print(f"{on_new} on new: {z:+.1f} deviations, chance explains {chance:.2%}")
```

Reaching 6,060 is normal. Reaching 6,200 is rare: less than 1 chance in 100. With 5,600, stop everything. Four hundred people who should be on the new system did not appear, and the likely reason is the very thing you wanted to find out: they tried to get in, failed and dropped out of the count.

This mismatch has a name, **sample ratio mismatch**. Aleksander Fabijan and colleagues found it in about 6% of a year's experiments at Microsoft. One of their examples shows how the eye is fooled: 821,588 people on one side and 815,482 on the other, 50.2% against 49.8%. It looks equal. The probability that chance produces this is below one in 500,000 [@fabijan2019, p. 2-3]. **Count who should be in the group, and not only who turned up.** An error rate worked out on those who managed to get in gives good marks to a system that shut out the others.

## Where you can cut: the arithmetic of ties
The first pass gave a warning: if two cards share a family balance, cut by family. Let us generalise, because this is the question that decides whether a cut by people is possible at all.

Draw a dot for each person. Join two dots when there is a piece of data that both **change**, or an operation that needs both at the same time. A cut between people is **clean** when no tie has one end on the new system and the other on the old.

::: definicao Block
A **block** is a set of people in which you can get from anyone to anyone else by walking along the ties, and which has no tie leading out.
:::

::: teorema A clean cut is only possible between blocks
A cut is clean if, and only if, each block stays whole on one side.
:::

::: demonstracao
Suppose each block stays whole on one side. Every tie joins two people in the same block, so both ends are on the same side, and the cut is clean.

Now suppose a block was divided. Take $u$ on the new side and $v$ on the old, both in the same block. There is a path from $u$ to $v$. Walk it from $u$: the first dot is on the new side and the last on the old. At some step you leave the new for the old, and the tie of that step has one end on each side. The cut is not clean.
:::

A family, a company with several users, a joint account: small blocks, and a cut by block settles it. The danger lies in ties *between* customers. Transfers, referrals, classes, buying groups. How many does it take before there is no clean cut left?

```python rodar
import random


def largest_block(people, ties, seed=3):
    luck = random.Random(seed)
    head = list(range(people))

    def root(p):
        while head[p] != p:
            head[p] = head[head[p]]
            p = head[p]
        return p

    for _ in range(ties):
        a, b = luck.randrange(people), luck.randrange(people)
        head[root(a)] = root(b)
    sizes = {}
    for p in range(people):
        sizes[root(p)] = sizes.get(root(p), 0) + 1
    return max(sizes.values()) / people


print("ties per person  largest inseparable group")
for mean in (0.2, 0.5, 0.8, 1, 2, 4):
    share = largest_block(20000, int(20000 * mean / 2))
    print(f"{mean:>15} {share:>26.1%}")
```

The turn is sudden. With fewer than one tie per person, on average, the largest block is tiny. Past one, a giant block is born. With two ties per person, almost 80% of the public forms a single block. With four, practically everybody. **If your customers send money to each other, there is no clean group to separate.** Looking for one is a month lost.

The random ties in the program are a simplification; real ties concentrate in towns and families. The case of social networks has been studied in depth. Johan Ugander and colleagues showed how to group people so that most of someone's neighbours fall on the same side, and how to work out the chance of that happening [@ugander2013]. The solution reduces the ties that are cut. It does not bring them to zero.

When there is no clean cut, three roads are left.

1. **Cut by domain.** Take the whole function that creates the ties, such as transfers, to everyone at once, and leave the rest divided.
2. **Accept the crossing and build a bridge.** An operation between the two sides goes through a translator, with a single owner of the data. It is more work than it seems; [aula:fonteverdade] and [aula:bidirecional] deal with it.
3. **Change the type of tie.** If one side only *reads* the other's data, a delayed copy may do. The tie that binds is the one that writes.

## Two Brazilian rules, read as cutting plans
Brazil's central bank wrote a plan of waves in the form of a regulation. The memorandum that proposed the Pix rules designed a restricted operation phase from 3 to 15 November 2020, in the live environment, with shorter hours and a smaller public [@bcb217, p. 9 and 39]. The article on who takes part deserves slow reading. Each institution selects the customers who will be able to **pay**. The sample must reflect the profile of the institution's customers. And it is recommended to include the institution's own representatives and people who also have accounts elsewhere [@bcb217, art. 108 of the draft].

Notice the conflict inside a single article. "Reflect the profile" asks for a random draw. "Representatives" and "people with accounts at other institutions" ask for a choice. Both aims are legitimate: the first helps to predict the 16th, and the second tests the path between institutions with people who know how to report. The text does not say how to weigh one against the other. Anyone building the sample would do well to separate them: one group drawn at random to measure and one group invited to hunt for defects, **with results counted apart**.

The regulation also deals with the way out. A participant with problems it could not solve would have a different fate depending on its type: a mandatory one corrects them and joins as soon as it can; an optional one goes back to the approval stage [@bcb217, art. 110 of the draft]. It is a stopping rule written before the start.

The second plan is larger. eSocial, the system in which Brazilian employers report contracts and payroll, has a timetable that is literally a table of groups by domains.

```svg alt="Table with four groups in the rows and four phases in the columns. Large companies start in January 2018 and the public sector finishes in January 2023" legenda="Month and year in which each duty began. Read each row from left to right: a group receives one phase at a time. The asterisk marks the third group, which includes small firms under the simplified tax scheme and others; its payroll date is the one for legal entities. Text of the order as amended in April 2022."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="140" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">tables</text><text x="214" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">contracts</text><text x="288" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">payroll</text><text x="362" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">safety</text><text x="10" y="66" font-size="15" text-anchor="start" fill="#e6edf3">large</text><rect x="106" y="42" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="140" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">01/18</text><rect x="180" y="42" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="214" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">03/18</text><rect x="254" y="42" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="288" y="66" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">05/18</text><rect x="328" y="42" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="362" y="66" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">10/21</text><text x="10" y="110" font-size="15" text-anchor="start" fill="#e6edf3">other</text><rect x="106" y="86" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="140" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">07/18</text><rect x="180" y="86" width="68" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="214" y="110" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">10/18</text><rect x="254" y="86" width="68" height="36" rx="6" fill="#1d3350" stroke="#6aaeff" stroke-width="2"/><text x="288" y="110" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">01/19</text><rect x="328" y="86" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="362" y="110" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">01/22</text><text x="10" y="154" font-size="15" text-anchor="start" fill="#e6edf3">small*</text><rect x="106" y="130" width="68" height="36" rx="6" fill="#1d3350" stroke="#6aaeff" stroke-width="2"/><text x="140" y="154" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">01/19</text><rect x="180" y="130" width="68" height="36" rx="6" fill="#1d3350" stroke="#6aaeff" stroke-width="2"/><text x="214" y="154" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">04/19</text><rect x="254" y="130" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="288" y="154" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">05/21</text><rect x="328" y="130" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="362" y="154" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">01/22</text><text x="10" y="198" font-size="15" text-anchor="start" fill="#e6edf3">public</text><rect x="106" y="174" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="140" y="198" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">07/21</text><rect x="180" y="174" width="68" height="36" rx="6" fill="#3b2f14" stroke="#facc15" stroke-width="2"/><text x="214" y="198" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">11/21</text><rect x="254" y="174" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="288" y="198" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">08/22</text><rect x="328" y="174" width="68" height="36" rx="6" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="362" y="198" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">01/23</text><rect x="36" y="230" width="14" height="14" fill="#34d399"/><text x="56" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">2018</text><rect x="120" y="230" width="14" height="14" fill="#6aaeff"/><text x="140" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">2019</text><rect x="204" y="230" width="14" height="14" fill="#facc15"/><text x="224" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">2021</text><rect x="288" y="230" width="14" height="14" fill="#f472b6"/><text x="308" y="243" font-size="15" text-anchor="start" fill="#a9b7c6">22 or 23</text></svg>
```

The groups are: companies with revenue above 78 million reais in 2016; the other companies outside the simplified tax scheme; the remaining entities, among them those in the simplified scheme, and individuals; and the public sector with international bodies. The phases are: registers and tables; hirings and dismissals; payroll; health and safety at work [@portaria71, art. 2 and 3]. Between the first duty of the first group, on 8 January 2018, and the last of the fourth, on 1 January 2023, almost five years go by [@portaria71, art. 4].

The table teaches three things. This reading is the lesson's own, because the order does not explain the choices.

**The order of the domains is technical.** There is no payroll without a registered employee. The first phase feeds the others.

**The order of the groups trades representativeness for stamina.** Starting with the large ones puts in front those who have a team to make mistakes and correct them. What you learn there about the small accountancy office is little.

**The plan changed halfway.** Between the second and third phases of the third group, 25 months pass. A cut in two directions allows that: you freeze one row without undoing those that have already moved.

And there is an exception the picture does not show. The domestic employer, one person at home, had been obliged since 1 October 2015 [@portaria71, art. 5]. The smallest of all went in before the largest. Those who began were not the best prepared; they were the ones the law reached first.

## When the old system falls ill along with the new one
Comparing the two sides assumes that the old side is healthy. In a migration it is seldom isolated. The two systems tend to share the database, the network, the message queue or the support team. If the new one weighs more, both slow down, and the *difference* between them stays small.

The following model is a toy with that shape. The new system uses one and a half times the load of the old one per person. Both share a database that starts to form a queue when the load passes 1.1.

```python rodar
def measure(share, slack=1.1):
    new_weight = 1.5
    load = (1 - share) + share * new_weight
    queue = 100 * max(0, load - slack)
    old = 200 + queue
    new = 200 + queue + 5
    return old, new


print("wave  old (ms)  new (ms)  difference")
for share in (0.05, 0.25, 0.50, 1.0):
    old, new = measure(share)
    print(f"{share:>4.0%} {old:>9.1f} {new:>9.1f} {new - old:>11.1f}")
```

The last column says all is well: five milliseconds in any wave. The others tell the story. At 25% a queue began; at 100%, everyone waits 40 milliseconds more, including those who never moved. Google's manual warns that the new part and the old one share components, that bad behaviour in one can reach the other, and tells you to use **absolute measures too**, tied to the service target [@srecanario, section on dependencies and isolation].

There is a second form of contagion, through people. There is one support team. If wave 3 produces 200 calls a day, those on the old system also wait on the line. That damage appears on no dashboard of the new system, and those who suffer it were not even in the wave.

For each wave, then, three comparisons: new against old, to find defects; both against the target, to find contagion; and today against the forecast load at 100%, to find what has not arrived yet.

## What a well-chosen order lets you find out
The same calendar can serve as evidence or as nothing. Compare three ways to order ten depots.

**All in the same month.** The only comparison left is before and after. Google's manual points to the flaw: time is one of the largest sources of change in measurements, and the fall may have happened in the old system too [@srecanario, section on before and after].

**One a month, from the least to the most difficult.** There is a comparison between those who moved and those who did not. It is contaminated, because the two groups differ in everything that made a depot "less difficult".

**One a month, in random order.** This is the stepped wedge. Each month there are depots on both sides, chosen by chance. Karla Hemming and colleagues describe the design as a way to reconcile serious evaluation with political and logistical limits, and they warn of the price: as there are more places on the new side at the end than at the start, the effect gets mixed up with any trend over the period, and the analysis has to separate the two [@hemming2015].

Randomising the order costs little and is hardly ever done. It delays nobody: all ten will move anyway, and the month is the only thing drawn. James Hargreaves and colleagues give the condition under which the design is most convincing: when a phased introduction has already been decided and there is still something to learn [@hargreaves2015]. That describes almost every migration.

# quebre
## Two thousand staff and 5.2 million customers: TSB, 2018
TSB, a British bank, spent years preparing to leave the system it rented from its former owner. In 2022 the British prudential regulator published the fullest account of what happened, when it fined the bank.

The plan had stages. Some functions moved earlier: the app, cash machines, fast payments. That was a cut by domain [@pra2022, p. 23]. There was also a pilot with people. It began with friends and family following a script of tasks and grew to up to 2,000 staff who were customers, with no script, across more products and channels [@pra2022, p. 39]. Then, over one weekend in April 2018, everybody else came. The bank had about 5.2 million customers. The pilot was 0.04% of them.

The failures began almost at once. The app, the internet, the telephone and the 550 branches were hit, and some of the problems lasted for months [@pra2022, p. 9-10]. One of the causes helps us think about cuts. The two data centres were meant to work together, with each customer held on one of them for the whole session. The configuration was wrong, and a customer's next request could land on the other centre, which did not recognise it [@pra2022, p. 55]. The volume test had been run on one centre only, and that decision was not treated as a risk [@pra2022, p. 57].

Three lessons, and the first is the most uncomfortable, because the bank *had* a pilot.

**The pilot proved what a small pilot proves.** The report itself keeps the description: it was "broad but thin". Many functions, few accounts and few incidents on which to practise the response [@pra2022, p. 72]. No size of staff pilot would have revealed a volume defect.

**The jump between the second-to-last wave and the last one is the plan.** From 2,000 to 5.2 million is a factor of 2,600. Between the two there was no step to stop on.

**There was nowhere to go back to.** The migration was irreversible, and the report treats that as a known risk [@pra2022, p. 24]. With no way back, the next wave is not a test. It is a bet that goes by the name of a test.

The bank had reasons. Migrating in stages from another company's system is hard and expensive, it believed the former owner would resist, and customers would lose the single view [@pra2022, p. 23]. The account comes from the one who punishes, and it was written afterwards. Even so, it separates two questions that tend to arrive stuck together: "can we do it in stages?" and "if we cannot, what do we prove *beforehand*?"

## The rate improved, and the number of people without money doubled
Go back to the British benefit. During 2017, the share of claims paid in full and on time rose month by month. In September it came close to 74%. The department judged that level acceptable for speeding up the expansion, in October. At that moment, it meant about 7,000 claims a month without full payment on time. In March 2018, with a better rate, there were about 15,000 [@nao2018, item 2.16].

The sum holds no mystery. If the failure rate falls from 26% to 21% while the volume triples, the number of people affected goes up. **Every wave needs two limits: one on the rate and one on the count.** "We move on if the failure stays below 1% *and* if there are no more than 40 people with an open case." The second limit is the one that fits the capacity of the support team. People in the queue are not paid in percentages.

The same case shows a quieter harm. The department meant to evaluate the effect of the benefit on families and couples and could not, because the way it expanded left the areas with no comparison group [@nao2018, p. 10]. The order of the expansion destroyed the evidence. Nobody decided that in a meeting; it came free with the calendar.

## Going slowly also sends a bill
So far the lesson has defended steps. It remains to say who pays for them. While the migration lasts, the company keeps two systems, two on-call teams, two month-end routines and a bridge between them. In the accounts of the British benefit, keeping the new system and the old ones together during the rollout costs an extra 860 million pounds, in present value [@nao2018, figure 21].

There is also the cost to those who wait. A defect corrected only in the new system goes on hurting those who are still on the old one. If the old one is close to its limit, each month of caution is a month of risk **for the last ones**. Caution does not remove the risk; it transfers it.

The sign that a gradual plan has become something else is well known: the wave stopped at 60% eight months ago, the team went to another project and nobody knows what is missing for the 40%. Almost always these are the difficult cases, postponed wave after wave with good reasons. **Set the date of the last wave on the same day you set the date of the first**, and write down who the last ones are and why. If the list of the postponed gathers those who use the counter, those with old contracts and those who live far away, the plan made a choice that nobody signed.

## A cut by size that taught what nobody had asked
In 1998, Brazil's electoral authority did not have electronic voting machines for everybody. It chose a rule: municipalities with more than 40,500 voters would vote on the machine, and the others on paper. Of the 5,281 municipalities in the study, 307 were above the line [@fujiwara2015, p. 430-431]. The rule came from the stock: the devices were handed out from the largest municipality to the smallest until they ran out [@fujiwara2015, p. 430].

Four states escaped the rule and voted entirely on the machine. Two were remote, in the Amazon, chosen to test delivery in isolated areas. In the other two, the army guaranteed security in certain places, and the authority wanted to test the joint operation [@fujiwara2015, p. 431]. This is a cut by group with a declared question: the difficult place was chosen **because it was difficult**.

Years later, Thomas Fujiwara compared municipalities slightly above and slightly below the number. They were similar in income, schooling and population. Where people voted on paper, a little over 75% of votes for state legislators were valid. Where they voted on the machine, close to 90% [@fujiwara2015, p. 433]. The rest had been lost through mistakes in filling in the ballot or left blank, and the effect was larger where more people could not read. Murilo Moraes, in a dissertation at the University of São Paulo, used the same change of technology and also found more valid votes and more political competition [@moraes2012].

The case turns the question of fairness round. We usually ask who is exposed by being **first**. Here, those who paid were those who came **last**. In the municipalities slightly below the number, in 1998, about one vote in every seven or eight was lost to a technology that already had a replacement. The reason was real scarcity, and nobody knew the size of the effect. The designer of the machine called the fall in lost votes a surprise [@fujiwara2015, p. 430].

::: limite A cut by threshold proves things near the threshold
The comparison holds for municipalities with about 40,500 voters. The author himself warns that extending the result to much larger or smaller towns calls for caution [@fujiwara2015, p. 432]. If you cut by revenue or by number of accounts, you inherit the same restriction: you learn a lot about the border and little about the extremes.
:::

## When there was no cut at all: CrowdStrike, 2024
On 19 July 2024, a security company sent a content file to its customers' computers, and the Windows machines that received it crashed. The company's technical report tells the cause. The component that reads the file received 20 values, and the new file asked for the twenty-first. Several earlier files of the same type had gone through, because none of them used that field [@crowdstrike2024, p. 2].

Among the corrections is the one that interests us: each file of this type should go through a staged deployment, with ever larger rings, time for observation in each one and customer control over when to receive it [@crowdstrike2024, p. 6]. The company's main program had safeguards that the content file did not have.

The lesson fits any migration. **The cut protects the path on which it exists.** Changes to the program go through waves. Changes to configuration, to a price list, to a business rule and to permissions tend to go to everyone at the same time, because "it is only data". List the paths by which something new reaches the customer and check whether each one has waves.

Notice field 21 as well. The earlier files proved that *similar* files worked. Repeated success was taken as proof of a case that had never occurred. It is hidden stratification again, this time spread over time.

## Few customers, and one of them is enormous
The sums in this lesson assume many people. A company that sells to companies may have 30 customers, and one of them makes half of the volume. Drawing 5% of 30 gives one and a half companies.

David Issa Mattos studied this world in a thesis at Chalmers University, in Sweden, with Ericsson, which supplies systems to telephone operators. The process he describes does not start with a percentage. It starts with **one customer**, usually the one that took part from the initial study and has an interest in the result. First in the customer's laboratory, then in a restricted, low-risk setting, then little by little in its network. Only then come other customers, chosen to **increase the coverage** of what the first one lacks [@mattos2021, p. 204-206]. When it is the operator that decides which part of the network changes first, there is no random draw, and the author recalls that this weakens conclusions about cause and effect [@mattos2021, p. 192].

With few customers, then, change the question. Instead of "how many do I need?", ask "what different situations exist, and which is the smallest set of customers that passes through all of them?" And agree it in writing. The first customer accepts a risk and should know what it receives in return.

## Who goes first, and by what right
We reach the part that statistics does not settle. Someone will be the canary. There are five rules in common use, and each one shares out the risk in its own way.

| Rule | What supports it | What brings it down |
|---|---|---|
| Those who complain least | Less noise for the team | Silence is often the lack of a channel |
| The simplest cases | Fewer defects at the start | Postpones the proof that matters |
| Those who need it most | They receive the benefit early | They receive the defect early |
| Volunteers | They consented | They differ from the rest; the invitation reaches those who are online |
| Random draw | Nobody was singled out | Nobody consented |

The first rule is the only one with no defence. The Belmont Report, written in the United States in 1979 after abuses in research, asks us to examine whether some groups are being selected because they are at hand, in a compromised position or open to manipulation, instead of for reasons tied to the problem under study [@belmont, section B.3]. The document deals with research on people, and a change of system is not usually research. The criterion crosses the border without effort: **"they will not complain" is a confession, and not a criterion**.

The other four depend on whether the novelty is, for those who receive it, a gain or a risk. And that changes along the plan. In the first wave, the new system is mostly risk. In the fifth, once corrected, it is mostly gain. Fairness then asks for **two orders**: at the start, those who can bear a mistake and know how to report it; later, as soon as safety has been shown, those who gain most. This rule is the lesson's own proposal.

Public health has a real debate about this. Karuna Joag and colleagues examined two studies in which the "neediest" places went ahead of the draw under pressure from authorities and leaders. The choice seems fair and has a cost that they name: the first place is no longer comparable, and the evidence that would justify the expansion gets weaker [@joag2019]. Audrey Prost and colleagues reach the point from the other side. Saying that "everyone will receive it in the end" does not absolve the delay: if it is wrong to deny, you have to explain why it would be right to postpone [@prost2015].

::: debate Ask for consent, or inform?
**For asking.** The person will run a risk they did not choose, for the benefit of others. There is a way to ask: an invitation on the screen, with the option to refuse.

**Against.** Those who accept represent nobody, and the wave loses its power to predict. Besides, everyone will move to the new system sooner or later; what is being chosen is the day.

**A way out.** Use both groups in different roles. Volunteers in the first wave, to hunt for defects. A random draw in the next ones, **with notice beforehand, a direct channel, guaranteed repair and an exit** for those who cannot wait. The notice does not spoil the measurement of technical failures. What it changes is behaviour, and that matters only when behaviour is what you measure.
:::

## Palmira's hotel is up for it, and Zenaide pays
The previous table has a row for volunteers: "they consented". It is worth asking **who** consented. A fictional chain of twelve hotels is about to replace the program that shares out rooms among the housekeepers. Valdemar, who runs operations, has already picked the first wave: "start with Palmira. She's up for anything".

It is true. Palmira manages the best-organised hotel in the chain and said yes in ten minutes. The 38 housekeepers found out from a poster.

They are paid a bonus of £4 a room from the fifteenth of the day onwards. The average is 17 rooms, and the bonus comes to £12 a day, or £264 in a month of 22 days. In the trial, with the new app, the average fell to 15 in the first two weeks. Nobody put that in the presentation, because the presentation measured rooms ready by 2 pm, and that number hardly moved.

| Who | What they gain in the first wave | What they pay |
|---|---|---|
| Valdemar | Starts on time | Nothing, if it goes well |
| Palmira | The directors' trust, and a say in the design | Grumbling in the corridor |
| Project team | A place that cooperates | Too rosy a picture |
| Zenaide and the other 37 | A better app, one day | £80 each over ten days, 30% of the month's bonus |

It was Zenaide who did the sum, on the back of the poster. She took it to Palmira and heard: "it's only at the beginning, girls". Palmira was not lying. To her, on a fixed salary, beginning is a word without a price.

### The right request costs less than the argument
Jussara, who leads the project, heard about the poster from reception. She added it up: £3,040 for the 38. The project loses more than that in one week of delay. The amount was never the problem. The problem was that nobody had said it existed.

She considered another hotel. But the next one would have other housekeepers and the same sum. Drawing the hotel by lot would remove the suspicion of favour and would not remove £80 from anyone's loss. So she proposed two things to Valdemar.

**First, a guarantee.** While the pace measured at the hotel stays below what it was, the bonus is paid at the average of the previous four weeks. Over three weeks, or fifteen working days, the worst case is £6,840.

**Second, two hotels with different roles.** Palmira's hunts for defects, because people speak up there. The second is **drawn by lot** from the other eleven and serves to predict. This costs one more week.

Valdemar resisted, and his reason was a serious one: "if I guarantee it in one, all twelve will ask". They will. Jussara did not argue and changed the rule into one he could repeat aloud: the guarantee holds for everybody, and ends by itself in each hotel when the pace returns. In the last ones, with the app corrected, she expects five days at one room fewer, or £20 a person.

One loss was left that nobody compensated. Palmira wanted to be the showcase and became one of two. Jussara told her before the meeting, and not after it.

### An experiment about footballs, and another about energy
In Sialkot, Pakistan, researchers gave football makers a cutting technique that wasted less material. Fifteen months later, hardly anyone was using it. The cutters were paid by the piece, the technique slowed them down at first, and some misinformed the owners about its value. A single payment, close to a month's earnings, for those who showed they could use it raised adoption [@atkin2017]. The lesson [aula:resistencia] tells the whole case. Zenaide did something better than misinform: she showed the sum. If nobody answers the person who shows the sum, the next one will say that the app freezes.

The second study weighs against starting **only** with those who are up for it. Hunt Allcott examined 111 experiments of an energy-saving programme, with 8.6 million homes. The first ten places led to a forecast well above what the following 101 delivered [@allcott2015]. Those who join early tend to be different. Palmira's hotel will show a better app than the other eleven will see. For this section we read the abstract of both papers, and neither is about hotels.

::: exercicio Rewrite the poster
Write the text that Jussara reads to the 38 housekeepers before the first wave, in up to eight sentences. They will use the app in any case; do not pretend it is an invitation. Then write the question you would ask Zenaide in private.
:::
::: solucao
One version: "On Monday the room list moves to the app, and this hotel is one of the first two. That is already decided. In the trial, you did two rooms fewer a day, and that would take about £80 off the bonus in two weeks. So, until the pace returns, the bonus will be the average of the last four weeks. It is in writing, and there is a copy in the staff kitchen. Anyone who finds a defect tells Zenaide or me, during working hours, and sees the answer on the board by the next day. If the app sends someone into an occupied room, the paper list comes back for that day. What have I not asked yet?" To Zenaide: "would you agree to collect the others' defects, with an hour a day for it, or would you rather it were someone else?".

**Marking, from 0 to 5.** Says what is decided and what is not (1). Shows the loss in money before anyone asks (1). Brings the guarantee with its rule for ending (1). Gives a route for defects with an answer, and a condition for going back (1). Pays for Zenaide's time and accepts her no (1). "We are counting on everyone's cooperation" is worth zero.
:::

**One step up.** A principal adds a column to the plan of waves: "who loses in this wave, how much, and who told them". Valdemar has a more uncomfortable mirror. "She's up for anything" describes an incentive he created: whoever says yes earns trust, and whoever asks about the bonus earns a name for being difficult. After a few years of that, his operation hears only yeses, and the sums turn up on the backs of posters.

## Brazilian law does not know the word "canary"
When wave 2 charges twice, who answers for it? In consumer relations, Brazil's Consumer Protection Code makes no exception for tests. The service provider answers for damage caused by a defect **regardless of fault** [@cdc1990, art. 14]. Having run a small and careful wave does not change the duty to repair; it changes the number of people to be repaired.

Two passages of the same article pull in different directions. A service is defective when it does not give the safety one may expect, considering, among other things, the way it is supplied. And a service is not taken as defective only because new techniques were adopted [@cdc1990, art. 14, §§ 1 and 2]. Read together, they say something useful for the plan: innovating is not the offence. Failing the people who trusted you is.

The law also deals with information. It is a basic right to receive it, adequate and clear, about the service and the risks it presents [@cdc1990, art. 6, III]. Whether this obliges you to tell each person that they are in the first wave of a change of system is a question for a lawyer, and the answer depends on the service and on the risk. This lesson is not legal advice. What it supports is more modest: a notice costs little, and a plan that is ashamed of its own notice deserves another look.

One practical consequence goes unnoticed. The list of who was on the new system, with times of entry and exit, serves to repair **and** to prove what happened to each person. Keep it for as long as your legal team says, with the restricted access that personal data calls for.

## What if an algorithm chose the wave?
There is a method that adjusts the split on its own: whichever does better receives more people. In statistics it is called the **multi-armed bandit**, after gambling machines. Mattos describes it as a design in which fewer people go through the worse options, and says that Ericsson uses it to tune parameters [@mattos2021, p. 191].

The idea is seductive for a migration and, in general, unsuitable, for three reasons. This criticism is the lesson's own. **The aim is different:** the algorithm looks for the best option, and in a migration the option has already been chosen; what is missing is to know whether it is ready. **The signal comes late:** it learns from quick answers, and the error that matters may appear at month end. **The person changes sides:** if the split adjusts every hour, someone who was on the new system goes back to the old one without anybody having decided, and the promise of stability falls.

For a choice that repeats millions of times, with no memory, such as the order of a list, the method shines. For a bank account, prefer steps that a person authorises.

## What we did not find
We looked for a study comparing, in migrations of company systems, plans that start by domain, by group and by percentage, with the result of each. We did not find one in this search. What exists are accounts by very large companies about their own tools, audit reports and research in health. Nor did we find a measure of how many companies use the same bucket sum for every change, with the effect of the twenty waves. The mechanism is certain. The frequency, we do not know.

# agora
## The plan of waves on one page
This is a model filled in for Rota Sul. The numbers are invented.

| Wave | Cut | How many | Question it answers | What it crosses | Move on if | Stop if |
|---|---|---|---|---|---|---|
| 0 | Domain: balance check only, in shadow | 0 exposed | Are the answers the same? | One month end | 3,000 equal comparisons | Any unexplained difference |
| 1 | Group: staff and volunteers | 180 | Is it usable? | One full week | No open case for 3 days | 1 wrong balance |
| 2 | Percentage: 2% drawn at random | 2,000 | Is there a gross defect? | One weekend | Rate and count within the limit | 5 open cases |
| 3 | Percentage: 10%, with places for free travel and cash top-up | 10,000 | Did the rate get worse? | Turn of the month | Interval of the difference below 0.5 points | 40 open cases |
| 4 | Percentage: 50% | 50,000 | Can it take volume? | Back to school | Response time on target at the peak | Queue above 2 minutes |
| 5 | Everyone | 100,000 | Can we switch off the old one? | Two month ends | Decision on record | See [aula:corte] |

Read the middle column. Each row has **a different question**. If two waves answer the same one, one of them is only waiting. If an important question has no row, the plan has a hole.

## Exercises
::: exercicio 1. Which cut is this?
Classify each one and say what it fails to prove: (a) all customers start paying bills on the new system; (b) the Lajes branch moves as a whole; (c) accounts ending in 7; (d) those who opened an account after 1 March.
:::

::: solucao
(a) Domain. It fails to prove the complete journey, because the rest stays on the old system.

(b) Group. It fails to prove that the other branches behave in the same way. It is worth far fewer people than it has.

(c) A percentage of 10%, if the last digit is well spread. Check it: if it is a check digit, or if one type of account always uses the same ending, it became a group without anyone noticing. And the next change that uses "ending in 7" falls on the same people.

(d) A group by date of entry, a **cohort** in the strict sense. It is excellent for limiting data migration, because there is no history to carry. It fails to prove the conversion of the history, which tends to be the hard part.
:::

::: exercicio 2. How many members?
A credit union has 120,000 people. Today 0.5% of monthly payments are late. The board wants to notice if the rate doubles. The proposed wave is 5%. Is it enough? And a wave of 1,500 people?
:::

::: solucao
By the formula, with $p_0 = 0.005$, $p_1 = 0.01$, $f = 0.05$ and the same $z$ values, you need about 2,514 people in the group and 50,282 in total. The 5% wave has 6,000, and the credit union has 120,000: it is enough, assuming one payment per person.

With 1,500 in the wave, no. The chance of finding the worsening would be below the agreed 80%. Three options are left: wait two months, and then the same person counts twice and you have to discount the resemblance; accept more false alarms; or declare that the wave is looking for gross defects.
:::

::: exercicio 3. Eight branches
The same credit union is thinking of cutting by branch. There are eight, and the historical variation gives $\rho = 0.02$. How many independent people are the eight worth, at most? What does that say about the previous exercise?
:::

::: solucao
At most $8 / 0.02 = 400$, however many members each one has. Exercise 3 asked for 2,514 in the new group alone. **No plan by branch, not even with all eight, confirms that the rate did not double.** The cut by branch is still useful for training people and containing damage. The evidence has to come from a random percentage inside the branches.
:::

::: exercicio 4. Where should the money go?
Today the alarm needs 30 cases and the rollback takes 6 hours. The system receives 20,000 people a day, and a typical defect hits 1%. With a 25% wave, compare two improvements: bringing the alarm down to 10 cases, or bringing the rollback down to 1 hour.
:::

::: solucao
The rate is $0.25 \times 20{,}000 \times 0.01 = 50$ people a day. Today: $30 + 50 \times 0.25 = 42.5$. With an alarm at 10 cases: $10 + 12.5 = 22.5$. With a rollback in 1 hour: $30 + 50/24 \approx 32.1$. The better alarm spares 20 people; the faster rollback, 10.

The answer flips in large waves or with common defects. At 100% and with a 10% defect, the rate is 2,000 a day, and the 6 hours cost 500 people. There the rollback rules.
:::

::: exercicio 5. Proof: why multiply the waves
A plan multiplies the wave by $g > 1$ every $T$ days. In each wave, a defect produces cases at a rate proportional to its size. The wave "does not see" the defect when it produces fewer than $c$ cases in $T$ days. The rollback takes $D \le T$. Treat the cases by their expected value. Show that, if the defect is seen after the first wave, the total number of people affected is below
$$ c\left(1 + \frac{g}{g-1} + \frac{gD}{T}\right), $$
and find the $g$ that makes this ceiling as low as possible.
:::

::: solucao
Let $r$ be the rate in the last wave that did not see it. By definition, $rT < c$. The earlier ones had rates $r/g, r/g^2, \dots$ Adding all those that did not see it:
$$ rT\left(1 + \frac1g + \frac1{g^2} + \dots\right) < c\,\frac{1}{1 - 1/g} = c\,\frac{g}{g-1}. $$
In the wave that sees it, there are $c$ cases until the alarm. During the rollback, the rate is $gr$, which adds $grD < gcD/T$. The total is below the sum of the three terms.

Call the bracket $B(g)$. $B'(g) = -\frac{1}{(g-1)^2} + \frac{D}{T}$, which is negative before and positive after
$$ g^* = 1 + \sqrt{T/D}. $$
With one-week waves and a rollback in 6 hours, $T/D = 28$ and $g^* \approx 6.3$. With a rollback in 1 day, $g^* \approx 3.6$. **Those who go back quickly can take larger steps.** The ladder of 1%, 10% and 100% that Meta describes as common [@grubic2023, p. 11 of the PDF] has $g = 10$ and assumes a fast rollback and a lot of traffic.
:::

## A qualifying case: the Serra Clara credit union
Serra Clara is fictional. It has 120,000 members in eight branches and is going to change its bill payment system. Four proposals reached the committee.

1. **Commercial board:** start with the Vale Novo branch, rural, 3,000 people. "They hardly ever complain there."
2. **Technology:** start with 1% of the *payments*, drawn at random at each request.
3. **Member relations:** invite volunteers through the app.
4. **Audit:** nothing before a whole month end has gone by in shadow.

Data: 0.5% of payments are late today. There are 4,800 people (4%) who pay only at the branch terminal, with the help of an attendant. There are 9,000 accounts with two or more holders. There are 300 staff who are members. The support team resolves 25 cases a day. The contract for the old system expires in seven months, with a penalty. A board member recalls that, in Vale Novo, the branch telephone was dead for three weeks last year and nobody at head office knew.

Write the plan: the order of the cuts, the size of each wave, the rule for moving on, the rule for stopping and what to tell people. Defend what you refused as well.

::: solucao
There is more than one defensible answer. A good one goes through these points.

**Proposal 1 falls for the very reason that supports it.** The fact about the telephone explains the silence: it is not satisfaction, it is the lack of a channel. Vale Novo can go early for another reason, such as testing a poor connection, with a dedicated attendant and a direct line. The justification changes the plan: now you invest in listening.

**Proposal 2 cuts in the wrong unit.** By request, the same person goes through both systems. The cut should be by account. And, with 9,000 accounts with more than one holder, "the account" means the whole block of holders.

**Proposal 3 serves the first wave.** App volunteers exclude, by construction, the 4,800 people at the terminal. Whoever uses only volunteers should write that in the plan.

**Proposal 4 is a precondition**, and not an alternative. A payment changes the world; in shadow, the final command has to be locked.

**One possible sequence.** Shadow through a month end. Then 300 staff and 200 volunteers for two weeks: a defect that hits 1 in 200 would go unnoticed by 500 people 8% of the time, because $0.995^{500} \approx 0.08$. Then 5% by account, with its own salt, 6,000 people, crossing a month end: enough to see the rate double. In that wave, the draw would bring only 240 people from the terminal; a defect that hits 1 in 200 of them would escape 30% of the time. Reserving 600 places, 12.5% of that group, brings the chance down to 5%. Then 25%, 60% and everyone.

**Two limits.** With 25 cases a day, the stop by count should sit near 25 open cases, even if the rate is good. In the 60% wave, half a percentage point already means 360 people in a month.

**The deadline.** Shadow, six waves and two month ends at the finish fit into seven months with little slack. A strong answer asks now for an extension of the contract and compares its price with the penalty. A weak answer cuts waves to fit the deadline without saying what it stopped proving.

**Marking criteria (10 points).** Unit of the cut justified, with joint accounts: 2. Size of the waves with a sum: 2. Terminal subgroup dealt with: 2. Stopping rule with rate and count: 1. Proposal 1 refused for the right reason: 1. Notice, channel and repair for those who go first: 1. Deadline faced with honesty: 1. Take a point from whoever writes "monitor closely" without saying who looks, at what and with what power to stop.
:::

## To use on Monday: six questions
1. What is the question of this wave, in a sentence that can have "no" for an answer?
2. What is the unit of the cut, and which ties does it break in half?
3. How many people are needed to see the problem that matters? Does the wave have them?
4. Who is *not* in this wave? When do they come in?
5. Who stops the wave, at what number, and without asking whose permission?
6. Would you explain the choice of the first ones to one of them, face to face?

::: experimento Measure how alike your groups are
Take six months of data from the current system. Work out the failure rate by branch, shift or region. Draw imaginary branches with the same number of customers, mixing everyone, and work it out again. If the real rates vary much more than the drawn ones, there is resemblance within the group, and a wave by branch is worth less than it seems. An afternoon of work changes the whole plan.
:::

## A small and feasible piece of research
**Question.** In a company with many changes a year, are the same people always in the first group?

**Method.** Gather the split rules of the last 20 changes. Work out again who was in each first wave. Compare the distribution with the one an independent draw would give. Then compare complaints and cancellations between those who were in many and in few.

**Data.** The release log, people's codes without names, aggregated support history. Ask for authorisation and keep the minimum.

**Threats.** Different companies have different rules, and one does not represent the others. If the split used a characteristic, those who were in many waves were already different before. Report the first part, which is a count, with more confidence than the second.

# lembrar
## What is firm and what is still under discussion
**Proved, within the hypotheses:** waves by a fixed bucket only grow; a clean cut exists only between blocks; ten groups of similar people have a ceiling of information; a smaller wave reduces only the part of the damage that comes from delay.

**Measured in independent studies or reports:** the expansion of the British benefit began with simple cases and lost its comparison group; the voting machine changed the share of valid votes in municipalities near the threshold; the TSB pilot had about 2,000 participants.

**Reported by those who built the tool:** the figures from Microsoft, Meta, Uber and Netflix. They are useful and come from companies with traffic that hardly anyone else has. The 92.4% of correct alerts of the Microsoft system for one type of deployment [@li2020, p. 2 of the PDF], for example, concern that cloud.

**The lesson's opinion:** the two orders of fairness, the limit by count and the separation between those who hunt and those who measure.

## Three open discussions
**Join experiment and release, or keep them apart?** Tong Xia and colleagues, at Microsoft, propose running a controlled experiment inside each ring, and report that combining the two practices is harder than it looks [@xia2019]. On the other side, the table by Zhao and colleagues keeps the questions apart: a release asks whether something got worse; an experiment asks whether the idea worked [@zhao2019, p. 3]. In a migration, the first question almost always dominates, because the new system is coming anyway.

**How much should be automated?** Stopping on its own is a growing consensus. Moving on by itself divides opinion. A system that moves on for lack of an alarm treats the absence of a signal as proof, and this whole lesson warns against that.

**Is a random order fair, or only convenient?** For Hargreaves and colleagues, without real doubt about the benefit there is no ethical justification for delaying anyone's entry [@hargreaves2015]. In a company, hardly anyone asks. Writing it in the plan would be a good start: *what do we still not know that justifies making the last ones wait?*

## What would make this lesson change its advice
A study with dozens of migrations showing that those who start with a percentage suffer the same or less than those who start with a group would bring down our preferred order. A measure showing that the resemblance within branches is close to zero would give value back to the cut by region. And, if it becomes cheap to return in seconds all the data written on the new system, $D$ goes close to zero, and small waves lose almost all their reason to exist.

## If you keep four sentences
Domain, group and percentage answer different questions; a good plan uses all three.

A group contains the error because it differs from the rest, and for that same reason it does not predict the rest.

The size of the wave is set by the defect you need to see, and not by a round number.

The first group pays the price of the alarm. Choose it for a reason you could tell them.
