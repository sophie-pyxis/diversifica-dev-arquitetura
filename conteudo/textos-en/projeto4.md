# ideia
## A queue with priority is an order, and the order has to be total
"Ticket 1 goes first" sounds like a complete rule. It does not say what to do with two people holding ticket 1. As long as that is not written down, the program decides on its own, and the first pass showed how: in alphabetical order.

::: definicao Total order
A comparison rule is a **total order** when, for any two different people, it says which one comes first, never both, and does not contradict itself when it goes through a third. If the rule leaves pairs without an answer, it is an order with **ties**.
:::

The ticket alone has ties. The arrival number has none, because nobody receives the same number. The pair (ticket, arrival), compared from left to right, inherits the priority from its first part and the absence of ties from its second.

::: teorema The ticket queue is equivalent to a stable arrangement
If everybody has already arrived, always calling the smallest pair (ticket, arrival) gives the same sequence as arranging the list by ticket without moving those who tie.
:::

::: demonstracao
Take any two people. If the tickets differ, the smaller pair is the one with the smaller ticket, in both constructions. If they are equal, the smaller pair belongs to whoever arrived earlier. In the arrangement that preserves ties, whoever was ahead also stays ahead. The two sequences agree on every pair. Two sequences of the same people that agree on every pair are equal.
:::

The Python documentation recommends this counter for settling ties, and warns about the second problem it avoids: without it, the comparison may reach objects that do not know how to compare themselves [@pyheapq].

## The heap promises little, and that is why it is fast
The list inside `Queue` is not in order. The heap promises only this: **each item is less than or equal to the two below it**. In the list, the children of position $k$ are at $2k+1$ and $2k+2$ [@pyheapq].

What matters follows from that weak promise. From any position, climb from parent to parent: the values never increase, and the climb ends at position 0. So the smallest of all is there.

The price follows from the shape too. With $n$ people, the tree has at most $\lfloor \log_2 n \rfloor$ steps. Whoever joins goes to the end and climbs, in the worst case, the whole height. With a thousand people, that is 9 comparisons. Arranging the whole list at each arrival would take far more work, although nobody would notice in a room with twenty people.

```python rodar
from heapq import heappop, heappush


def tidy(items: list) -> bool:
    return all([items[(i - 1) // 2] <= items[i] for i in range(1, len(items))])


def order(arrivals: list[tuple[str, int]]) -> list[str]:
    items: list[tuple[int, int, str]] = []
    for number, (name, ticket) in enumerate(arrivals):
        heappush(items, (ticket, number, name))
        assert tidy(items)
    return [heappop(items)[2] for _ in arrivals]


arrivals = [("Theo", 2), ("Iris", 1), ("Caio", 2), ("Bia", 1)]
by_queue = order(arrivals)
stable = sorted(arrivals, key=lambda pair: pair[1])
print(by_queue)
print(by_queue == [name for name, _ in stable])
```

The program checks the promise after each entry, and then checks the theorem against Python's `sorted`, which preserves ties.

## The same desk, three worlds
Jatobá Health Centre is fictional, and so are the five people. The pair writing the program is **Lívia** and **Breno**, both in their first year in the job. They went to listen to the people who use the queue.

| Who | What they said | What "priority" means there | Whom this person answers to |
|---|---|---|---|
| **Cleide**, reception | "priority goes ahead, it's the law" | a right: age, pregnancy, a small child in arms and others | the person complaining at the desk |
| **Otávio**, nursing | "I'm the one who gives priority, and it changes" | assessed risk, which can get worse during the wait | whoever fell ill in the chair |
| **Samira**, management | "priority is for people with an appointment" | a commitment to a time | the health department, which measures punctuality |

At the meeting, all three said "priority goes first" and nodded in agreement. They stayed in agreement for twenty minutes. Nobody lied and nobody was careless. They were using the same word for three things.

Brazilian law is one of those three worlds, and it really exists. Law 10,048 lists who has priority service. Since 2023, it also says what to do where there is no separate desk: serve these people as soon as the service in progress ends, before anybody else [@lei10048, art. 1, § 4]. Notice that this is a queue specification: it does not interrupt the person being served, and it goes ahead of everyone else. The ticket invented for the first pass does not take care of this. A real health centre in Brazil would have to.

## Breno and Lívia had two models as well
Before the meeting, each of them had already written a class.

| | Lívia | Breno |
|---|---|---|
| The model | `Person` with a field `priority: int` | three separate pieces of information, each with its own name |
| Their sentence | "it's a queue, a queue has a number" | "that number mixes different things" |
| What it gets right | a single screen, ready on Friday | it does not lie about what each person meant |
| What it costs | somebody will have to decide whether an older person is 1 or 2, and nobody will see that decision | more code, more questions, perhaps not ready on Friday |

Both models are reasonable. Lívia's serves well for a queue with only **one** criterion. Arguing about which is "the right one" before knowing how many criteria exist is a wasted afternoon.

::: definicao Homonym and synonym in code
**Homonym:** the same name for different ideas. **Synonym:** different names for the same idea. A synonym is a nuisance and shows up soon. A homonym compiles, runs and stays hidden until the day two people compare results.
:::

Finding the boundary between two meanings in a whole company is the subject of [aula:linguagem]. The size here is different: one class, one pair, one waiting room.

# imagine
## The paper ticket hides who invented the numbers
The ticket gets the essentials right: one criterion, one tie-break, one order that anybody in the room can check. It hides three things.

- **The number seems to belong to the person, and it belongs to the visit.** Bia has ticket 1 today because she made an appointment. Tomorrow, without one, she will have ticket 2. She has not changed.
- **Paper does not age.** Whoever gets worse in the chair still holds the same ticket.
- **Somebody decided who gets which ticket.** The room sees the order. It does not see the meeting where the order was chosen, or who was missing from it.

The third causes the most arguments at the desk, and the person who hears them is Cleide, who was not at the meeting.

# preveja
## We think that others use the word as we do
You predicted the order Iris, Bia, Theo and Caio because the rule was written down. Now predict something else: if you ask ten people at the health centre what "priority" is, how many would give your answer?

Louis Marti and colleagues measured something similar with common words, such as the names of animals. Nearly 1,800 people in the United States answered questions of the kind "which is more similar to a finch, a whale or a penguin?". Each person was consistent with themselves: they repeated their own answer 88% of the time. Between two people drawn at random, average agreement was 50% [@marti2023, experiment 1]. For each word, the authors estimated at least ten to thirty variants of meaning in the population [@marti2023, abstract].

What matters at the desk is another finding. They asked each person to guess how many, out of a hundred, would agree with them. Over most of the scale, the guess stayed close to two thirds, **whatever the real agreement was**. Even people who gave an answer that almost nobody else gave thought they were with the majority [@marti2023, experiment 1].

The limit: these are animals and politicians, in English, over the internet, not terms used at work. A group that spends time together may agree more. The bridge to the health centre is this lesson's own. Even so, the size of the mistake recommends a cheap rule: **when everybody agrees quickly about an important word, ask for an example.**

## What nobody said weighs more than the ambiguous word
After learning about homonyms, the temptation is to look for them everywhere. A piece of Brazilian data holds back the enthusiasm.

In Andréa Mendonça's doctoral thesis, at the Federal University of Campina Grande, 70 programming students, in 15 groups, talked to a "client" before programming. The defects in their documents were counted, one by one. Adding up the three problems in the table, 89 of 150 defects were **omissions**, about 59%. **Ambiguous** requirements numbered 4, under 3% [@mendonca2010, table 4.1, p. 49]. The addition is this lesson's own. What was most often left out were the restrictions: do capital letters count? And accents? [@mendonca2010, p. 50]

These are classes at one university, with small problems and a client who knew the answer. In an organisation with three departments, ambiguity may weigh more. The data helps to balance your list of questions. Ask "what do you mean by priority?" and also "**what happens to somebody who fits none of these cases?**".

The same thesis describes the remedy that this lesson uses. The conversation starts loose and turns step by step into examples of input and output, until the client says "correct" [@mendonca2010, p. 30]. The author observes that recording these examples helped the groups to document requirements [@mendonca2010, p. 50].

# rodar
## Four people in the room and no two lists alike
Lívia proposed that they stop discussing the word and fill in a case. Four people arrive in this order: Theo, Iris, Caio and Bia. Each member of staff says which order they expect.

```python rodar
from enum import Enum
from typing import NamedTuple


class Law(Enum):
    PRIORITY = 0
    ORDINARY = 1


class Booking(Enum):
    APPOINTMENT = 0
    WALK_IN = 1


class Arrival(NamedTuple):
    name: str
    number: int
    law: Law
    booking: Booking


def cleide_rule(a: Arrival) -> tuple:
    return (a.law.value, a.number)


def samira_rule(a: Arrival) -> tuple:
    return (a.booking.value, a.number)


def combined_rule(a: Arrival) -> tuple:
    return (a.law.value, a.booking.value, a.number)


L, B = Law, Booking
room = [
    Arrival("Theo", 1, L.ORDINARY, B.WALK_IN),
    Arrival("Iris", 2, L.ORDINARY, B.APPOINTMENT),
    Arrival("Caio", 3, L.PRIORITY, B.WALK_IN),
    Arrival("Bia", 4, L.PRIORITY, B.APPOINTMENT),
]
for rule in [cleide_rule, samira_rule, combined_rule]:
    order = [a.name for a in sorted(room, key=rule)]
    print(f"{rule.__name__:14}", order)
```

The room went quiet. Cleide calls Caio first. Samira calls Iris. Both had said the same sentence minutes earlier. Look at Theo: under Cleide's rule he is third, and under Samira's too, but for different reasons. If Theo's had been the only case tested, nobody would have found anything out. **The good example is the one in which the two meanings give different answers.**

The third rule combines the two: first the right, then the appointment, then arrival. It is a proposal, not a discovery. The machine shows the consequences of each order. It does not say which one is fair.

Otávio looked at the three lists and said that none of them suited him: "if Theo gets worse, he goes in now, and I'm not going to look for a number on a screen to do that". He was not asking for a fourth column. He was saying that risk **does not queue up with the other criteria**. In Brazil's Federal District, for instance, the manual of the public network describes classification as a dynamic process, carried out by a nurse, and allows people who wait longer than planned to be reclassified [@manualdf2021, p. 13, 14 and 18].

```svg alt="The word priority splits into three boxes: right, with Cleide, which does not change during the visit; booking, with Samira, which changes if rebooked; risk, with Otávio, which can change during the wait" legenda="One word, three ideas. Compare the last lines of each box: whatever changes during the wait does not fit into a fixed number."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="110" y="16" width="180" height="46" rx="10" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="200" y="45" font-size="19" text-anchor="middle" fill="#facc15" font-weight="700">“priority”</text><path d="M200 62V84H70V108" fill="none" stroke="#6aaeff" stroke-width="3"/><rect x="12" y="108" width="116" height="106" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="70" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">Cleide</text><text x="70" y="156" font-size="18" text-anchor="middle" fill="#6aaeff" font-weight="700">right</text><text x="70" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">does not</text><text x="70" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">change</text><path d="M200 62V84H200V108" fill="none" stroke="#34d399" stroke-width="3"/><rect x="142" y="108" width="116" height="106" rx="10" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="200" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">Samira</text><text x="200" y="156" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">booking</text><text x="200" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">changes if</text><text x="200" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">rebooked</text><path d="M200 62V84H330V108" fill="none" stroke="#f472b6" stroke-width="3"/><rect x="272" y="108" width="116" height="106" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="3"/><text x="330" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6">Otávio</text><text x="330" y="156" font-size="18" text-anchor="middle" fill="#f472b6" font-weight="700">risk</text><text x="330" y="182" font-size="15" text-anchor="middle" fill="#e6edf3">can change</text><text x="330" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">in the wait</text><text x="135" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">go into the automatic queue</text><path d="M14 222H258" stroke="#a9b7c6" stroke-width="2"/><path d="M272 222H388" stroke="#f472b6" stroke-width="2" stroke-dasharray="6 5"/><text x="330" y="240" font-size="15" text-anchor="middle" fill="#f472b6">stays outside</text></svg>
```

## Priority does not create time: it moves the waiting around
Samira asked what her rule would do to the wait of people without an appointment. There is a calculation for that, with strong assumptions: one service at a time, random arrivals, varying lengths with a known average, and nobody is interrupted. Let $\rho_1$ be the share of time taken up by the class that goes first, $\rho_2$ that of the other, and $\rho = \rho_1 + \rho_2 < 1$. Measured in average service lengths, the average waits are
$$ W_1 = \frac{\rho}{1 - \rho_1}, \qquad W_2 = \frac{\rho}{(1 - \rho_1)(1 - \rho)}, $$
against $W = \rho/(1-\rho)$ without priority. The formula comes from Cobham, in 1954, and appears in the form used here in a recent study of health care queues [@oz2020, eq. 3].

```python rodar
def waits(high: float, low: float, minutes: int) -> None:
    total = high + low
    joint = total / (1 - total) * minutes
    one = total / (1 - high) * minutes
    two = total / ((1 - high) * (1 - total)) * minutes
    print(f"order of arrival: {joint:.0f} min for everybody")
    print(f"with priority:    {one:.0f} and {two:.0f} min")
    print(f"weighted sum:     {total * joint:.0f}", f"and {high * one + low * two:.0f}")


waits(0.5, 0.3, 10)
print()
waits(0.7, 0.2, 10)
```

In the first case, with 80% of the time taken and services of 10 minutes, priority cuts the wait of some from 40 to 16 minutes and raises that of the others to 80. In the second, with 90%, the second class waits 300 minutes on average. The third line of each case is no coincidence.

::: teorema The weighted wait is conserved
With the formulas above, $\rho_1 W_1 + \rho_2 W_2 = \rho\, W$.
:::

::: demonstracao
Take $\rho/(1-\rho_1)$ out as a common factor on the left. What remains is $\rho_1 + \rho_2/(1-\rho)$, which is $\frac{\rho_1 - \rho_1\rho + \rho_2}{1-\rho}$. Since $\rho_1 + \rho_2 = \rho$, the numerator is $\rho - \rho_1\rho = \rho(1-\rho_1)$. Multiplying back, the factor $1-\rho_1$ cancels and $\rho^2/(1-\rho)$ remains, which is $\rho W$.
:::

Kleinrock proved in 1965 that this holds for a wide family of queue rules, with random arrivals: the sum of the waits, each weighted by the load of its class, does not change with the rule chosen [@kleinrock1965]. In the language of the desk: **nobody gains minutes from priority without somebody else paying for them.** Only more people serving, shorter services or fewer arrivals change the total.

Take this to the meeting. The question "who goes first?" sounds like generosity. The complete question is "who waits longer because of this, and do they know?".

## What the pair did with the three answers
There were two reasonable ways out for Friday.

| Way out | Gains | Loses |
|---|---|---|
| deliver the queue with a single number, and the combined rule hidden in whoever types the number | the date; a screen that Cleide already knows | the decision vanishes; when the health department asks, nobody will know why an older woman waited |
| deliver with law and booking separate, without risk, which stays in Otávio's hands | each criterion has a name and an owner; the rule fits in one line that Samira can read | two more days; Otávio keeps a sheet of paper next to the screen for another month |

They chose the second, with a new date agreed on Tuesday and not on Friday evening. The cost was real: Samira had already promised Friday to the health department and had to make the call. She said so in plain words, and Lívia thanked her instead of explaining herself.

# linhas
## The ticket lives in the arrival, not in the person
The solution of the first pass stores the ticket inside `Person`. For a morning's exercise, that will do. For the health centre, it states something false: that priority is part of who the person is.

Modelling research has a name for this. In Giancarlo Guizzardi's thesis, a type is **rigid** if whoever belongs to it always belongs, and **anti-rigid** if whoever belongs could stop belonging without ceasing to exist. Person is rigid. Student is anti-rigid [@guizzardi2005, p. 101 and 102]. "Has priority" is anti-rigid, and it also depends on a relation: with this visit, in this service, at this moment.

The consequence in code fits into one question: **if I delete this visit, does the information still make sense?** The name does. The ticket does not. That is why the program in the previous part created `Arrival`, which joins the person, the number, the law and the booking. There is a further gain: Bia can have two arrivals in the same month without one erasing the other.

## Three words, three types, and a machine that complains
Agreeing on names at the meeting helps until the next new person arrives. Code can keep the agreement.

- `Law` and `Booking` are two `Enum` classes. A type checker refuses to let one pass for the other, because they are different types, even though both hold 0 and 1.
- The members of an ordinary `Enum` do not compare with `<`. This obliges whoever writes the rule to say `.value`, and therefore to **see** that they are turning a right into a number.
- The rule is a function with a name, `combined_rule`, in one line. It is the only line of the program that Samira needs to read to know who goes ahead.

The last one matters most to the people. A rule scattered over five `if` statements can only be discussed by those who program. A rule in one line can be challenged by Cleide.

## Listening to somebody who uses the word differently
Herbert Clark and Susan Brennan describe conversation as work for two. The speaker **presents** something. The listener gives a sign of having understood. The contribution is complete only after both phases, and the target is to understand well enough for what you are about to do now [@clark1991, p. 129 and 130]. Receiving no sign of error is not much: they insist that people look for **positive** evidence of understanding. The most common form is "uh huh". Another, better for checking, is that the next remark makes sense as an answer [@clark1991, p. 131 and 132]. This lesson adds a caution: in a long meeting, "uh huh" also means tiredness.

The meeting at the health centre stopped at the first phase. Four questions lead to the second:

| Question | What it brings | Who asked it there |
|---|---|---|
| "Tell me about the last time this went wrong" | a case, with people and a time | Breno, to Cleide |
| "With these four people, whom do you call?" | an answer you can compare | Lívia, to everybody |
| "Who loses if I do it your way?" | the cost, told by somebody who knows | Lívia, to Samira |
| "Let me say it in my own words: …. What is missing?" | the second phase, with an invitation to correct | Breno, to Otávio |

Compare them with "so it goes by priority, right?". That one asks for a yes, and nearly always gets it.

An agreed name is not a label stuck on top. In three classic experiments, people who talk about the same objects come to use the same terms, and each term works as a proposal about **how to see** the object, which the other person may accept or not [@brennan1996]. A 2026 study, with 151 pairs naming abstract figures, went further: after agreeing on names, the pairs also gave more similar descriptions of figures **that they had never talked about**, the more so the more alike the figures were [@ji2026]. The average effect was small, and these were figures in a game, not concepts at work.

The lesson for the pair is practical. If you agree well on "right" and "booking" now, the next idea to appear, a squeezed-in patient, a follow-up, will start out closer between the two of you. A bad name spreads in the same way.

## What to give up and where to insist
Giving up everything in order to be pleasant looks like cooperation. A meta-analysis of 28 negotiation studies suggests that it is not. Those who cared about the other side's result fought less, solved more problems and reached better agreements for both, **but only when they also resisted yielding** [@dedreu2000]. We read the abstract. The idea fits what was seen at the health centre: caring about the other person **and** holding on to what is essential.

How do you know what is essential? The pair sorted it out like this:

| Subject | Who gave way | Why |
|---|---|---|
| the name of the class, `Queue` or `Wait` | Breno | taste; Cleide says "queue" all day long |
| having three screens | Breno | one screen will do, and the desk is narrow |
| ticket inside `Person` | Lívia | it stated something false, and Bia's case showed it |
| the Friday date | both | it would have cost a hidden decision |

| They insisted on | Why | How they said it |
|---|---|---|
| law and booking never in the same number | mixing them erases who decided | "we can show a single number on the screen; inside, we keep both" |
| risk stays out of the automatic queue | nursing does the assessing, and a wrong program here hurts people | "on this part I can't give way, and I'd like to explain why" |
| the rule in one line, signed by Samira | choosing who waits belongs to management, not to whoever programs | "we write it; the decision has to be yours" |

The criterion fits into one question: **if I give way, is somebody worse off without knowing?** If not, give way quickly and gladly. If so, insist, show the case and offer something else in exchange. The full mechanics, with alternatives and a zone of agreement, are in [aula:negociar] and [aula:batna].

## One step up
A **principal** would notice that the three definitions are going to reappear on the health department's dashboard, in the booking app and in the annual report. She would not try to impose a single word. She would write one page with the three names, who owns each one and where one is translated into another, and would put it where the three departments can find it.

A **director** would realise that Samira is being measured on punctuality while Cleide hears the complaints of those who hold a right. Both are right within their own targets, and no meeting about words mends that. The decision that only she can take is to change the target, or to pay for one more person at the desk, and to say out loud who will wait longer until that happens.

# quebre
## The heap does not notice that Theo got worse
Lívia tried to meet Otávio's need directly: find Theo inside the list and change his number. The program did not complain.

```python rodar
from heapq import heappop, heappush

items: list[list] = []
for number, (name, ticket) in enumerate([("Iris", 1), ("Bia", 1), ("Theo", 2)]):
    heappush(items, [ticket, number, name])

for item in items:
    if item[2] == "Theo":
        item[0] = 0

print("truly smallest: ", min(items)[2])
print("the queue calls:", heappop(items)[2])
```

Theo now has the lowest priority number, and the queue calls Iris. The heap checks its promise only when somebody joins or leaves. Changing an item from the inside breaks the promise in silence, and position 0 is no longer the smallest. The documentation treats a change of priority as a known problem and suggests another route: mark the old item as removed and add a new one [@pyheapq].

The technical defect teaches the same thing Otávio said. His risk **changes during the wait**. Samira's ticket does not. Putting both in the same number works only if somebody remembers, for ever, that one of them can change. It was one more argument for keeping them apart.

## Whoever holds ticket 2 may never be called
The first pass warned about this risk. It has a name, **starvation**, and the formula in the previous part shows when it comes: as $\rho$ approaches 1, $W_2$ grows without limit, while $W_1$ stays put close to $1/(1-\rho_1)$.

A classic way out is to let priority **grow with the wait**. There are two versions, and the difference between them decides the program.

::: teorema Growing at the same pace does not change the order
If each person's score is $b + g\,(t - a)$, with a class bonus $b$, arrival $a$, time $t$ and the same pace $g > 0$ for everybody, the order between two people who are waiting never changes. It is the same order as that of the fixed key $a - b/g$, from smallest to largest.
:::

::: demonstracao
The difference between two people's scores is $b_1 - b_2 - g(a_1 - a_2)$. The time $t$ has gone, so the sign does not change over time. Person 1 comes first when that difference is positive, that is, when $a_1 - b_1/g < a_2 - b_2/g$.
:::

This is excellent for whoever programs: the ordinary heap will do, with the fixed key. And it can be explained at the desk: "an appointment counts as having arrived 30 minutes earlier". People without one wait, but nobody who arrives more than 30 minutes later goes ahead of them. Starvation is over, although on an overloaded day everybody waits longer.

In the other version, each class grows at **its own pace**. Then the order changes while people wait, and the heap will not do. There is no need to recalculate everybody: within a class, whoever arrived earlier is always ahead. Only the first person in each class competes.

```python rodar
from collections import deque

WEIGHT = {"high": 3, "low": 1}


class GrowingQueue:
    def __init__(self) -> None:
        self._queues = {group: deque() for group in WEIGHT}

    def join(self, name: str, group: str, time: int) -> None:
        self._queues[group].append((time, name))

    def call_next(self, now: int) -> str:
        busy = [g for g in WEIGHT if self._queues[g]]

        def points(group: str) -> int:
            time, _ = self._queues[group][0]
            return WEIGHT[group] * (now - time)

        return self._queues[max(busy, key=points)].popleft()[1]


def first(now: int) -> str:
    queue = GrowingQueue()
    queue.join("Theo", "low", 0)
    queue.join("Iris", "high", 20)
    return queue.call_next(now)


for now in [22, 29, 31, 40]:
    print(now, first(now))
```

Theo arrived at minute 0 and gains 1 point per minute. Iris arrived at 20 and gains 3. The two tie at minute 30, and from then on Iris goes ahead. With $k$ classes, each call costs $k$ comparisons, however many people there are in the room.

```svg alt="Two lines of points over time. Theo's starts at minute 0 and rises slowly; Iris's starts at minute 20 and rises quickly; they cross at minute 30" legenda="Whoever is higher is called. Before minute 30, Theo; after it, Iris. Nobody came in or left the room: only time passed."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 24V204H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 204L354 88" stroke="#6aaeff" stroke-width="4"/><path d="M202 204L354 30" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><path d="M278 117V204" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="278" cy="117" r="7" fill="#e6edf3"/><text x="120" y="134" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Theo, 1 per min</text><text x="262" y="60" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Iris, 3 per min</text><text x="50" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="202" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="278" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="354" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="210" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">minutes</text><text x="60" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">points</text></svg>
```

## The fairest rule on a calm day fails on a full one
Growing priority looks better every time. Binyamin Oz, Seva Shneer and Ilze Ziedins showed why it is not. With room to spare, it lets every class be seen in reasonable time. When demand comes close to capacity or goes past it, **every** class ends up waiting a long time, including the most serious. The fixed rule, in the same scenario, protects the upper classes and lets the wait grow only for the last one [@oz2020, sections 3 and 4]. They suggest mixing the two.

Another study simulated an emergency department with 30 beds under nine rules. The winner depended on the measure: order of arrival was the best for mild cases and the worst for intermediate ones [@dehollander2025]. The authors themselves warn that the numbers are an illustration and not a recommendation for a hospital.

The sentence that comes out of this serves any meeting where somebody asks for "the best rule": **best for whom, and on what kind of day?** That is a question of values, with consequences that can be calculated. Whoever programs delivers the consequences. Whoever answers for the service chooses.

And the average does not tell the whole story. Richard Larson argued, in a text that he himself calls speculative, that people may be more infuriated by the injustice of seeing somebody go ahead than by the time itself [@larson1987]. A sign that explains the rule does not take a minute off the wait. It may take Cleide out of the middle of the argument.

## Five ways for an agreement about words to go wrong
- **The boss's word wins.** Samira is the manager. If the screen says "priority" for an appointment, her definition erases the others without anybody having decided it. The remedy is to ask those with the least rank first, and to write the three answers at the same size.
- **The glossary that nobody opens.** Agreeing on names in a document and writing others in the code leaves two worlds again. The agreed name has to appear on the screen, in the class and in speech.
- **One single word for the whole organisation.** Sometimes the good way out is to **keep** both meanings, each in its place, and translate at the crossing. Forcing nursing to speak like the booking system swaps a nuisance for a risk.
- **Translating is seen as weakness.** Beth Bechky followed engineers, technicians and assemblers in a factory. The difficulties came from language, from the place of work and from how each group pictured the product. They were resolved when somebody created common ground out of those differences, and everybody's understanding changed [@bechky2003]. We read the abstract, and it is a single factory.
- **Insisting out of pride.** Breno was very fond of the word `Wait`. He defended it for ten minutes with technical arguments, until Lívia asked "if it's `Queue`, who gets hurt?". Nobody. He laughed and gave way.

## When the word is not yours to negotiate
Some meanings are not decided by a pair, however much goodwill there is. Who has priority service is in the law, and how to read it in a health service is up to whoever answers for the service, with legal support. Classifying risk is the act of a qualified professional. This lesson teaches neither, and the program should not either.

There is also the data. To apply the rule from the law, the health centre may be tempted to record **why** the person holds the right. That is personal data, and sometimes sensitive. Breno proposed storing only "priority: yes", checked at the desk, without the reason. If somebody asks for the reason for a report, the right answer is to take the request to whoever looks after privacy, and not to create the column because it seemed useful.

# agora
## Exercises
::: exercicio 1. The heap's promise
Which lists keep the heap's promise? (a) `[1, 3, 2, 7, 4]`; (b) `[1, 2, 5, 3, 4]`; (c) `[2, 1, 3]`; (d) `[1, 1, 1]`. For the one that does not, say between which positions the problem lies.
:::

::: solucao
(a), (b) and (d) do. In (a), the children of position 0 are 3 and 2, and those of position 1 are 7 and 4. In (b), 2 and 5 sit below 1, and 3 and 4 below 2; the list is not in order, and does not need to be. (d) has ties, and "less than or equal to" allows them. (c) fails between positions 0 and 1.
:::

::: exercicio 2. Who pays for the minutes
A service takes 10 minutes, on average. The class that goes first takes up 60% of the time, and the other 20%. Work out the three average waits and check the conservation. Then write, in one sentence without symbols, what you would say to Samira.
:::

::: solucao
Here $\rho = 0.8$. Without priority: $0.8/0.2 = 4$ services, 40 minutes. Class 1: $0.8/0.4 = 2$, 20 minutes. Class 2: $0.8/(0.4 \times 0.2) = 10$, 100 minutes. Checking: $0.6 \times 20 + 0.2 \times 100 = 32$ and $0.8 \times 40 = 32$. One possible sentence: "For three people with an appointment to wait 20 minutes less, one without waits an hour more". Take care: the ratio of three to one comes from the loads, with services of the same length.
:::

::: exercicio 3. The thirty-minute bonus
Use the fixed key $a - b$, with $b = 30$ minutes for those with an appointment and 0 for those without. Arrivals: Theo, walk-in, 8.00; Iris, appointment, 8.20; Caio, walk-in, 8.05; Bia, appointment, 8.40. Give the order. Prove that a walk-in can only be overtaken by somebody who arrives less than 30 minutes later.
:::

::: solucao
The keys are 8.00, 7.50, 8.05 and 8.10. Order: Iris, Theo, Caio, Bia. Proof: if the walk-in arrived at $a$, and the other person at $a'$, the other goes ahead when $a' - 30 < a$, that is, when $a' - a < 30$. If both are walk-ins, the second goes ahead when $a' < a$, which does not happen to somebody who arrived later. In an exact 30-minute tie, the arrival number decides.
:::

::: exercicio 4. Spoken answer: uncover the second meaning
You are going to talk to the person who looks after orders at a bakery. She says: "tell me when an order is late". Say out loud, in up to one minute, how you find out what "late" is for her. You may not ask "what does late mean?".
:::

::: solucao
One version: "Let me understand it with a case. A cake was due at 3 p.m. It is 2.50 and it is still in the oven. Would you already want to have been told? What if it left here at 2.55 and arrived at 3.20? What if the client asked to move it from 3 to 5? So, in my own words: late is when we already know that we won't meet the agreed time, even before it has passed. What have I left out?"

**Marking, from 0 to 5.** Uses at least two cases in which the possible meanings give different answers (2). Says it back in your own words (1). Ends with an open question that invites correction (1). Does not correct her word or teach the "right" one (1). If you only ask for a definition, you get a definition, and you still do not know what to do at 2.50.
:::

::: exercicio 5. Written answer: insisting with Samira
Samira writes: "Put appointments ahead of everybody and that's it. The health department only looks at punctuality. We'll adjust it later." Answer in up to 110 words. You are not her boss, and the deadline is hers.
:::

::: solucao
One version: "Samira, I understand the pressure on punctuality, and I want that number to improve. Done as you ask, a person with a legal right and no appointment may wait longer than everyone else, and Cleide is the one who hears about it at the desk. I can't write that rule unless you confirm it with the legal team. By the same date I can deliver something else: the right first, then appointments with a 30-minute advantage, and a separate punctuality report for the department. I tested it with yesterday morning, and the list is attached. Shall we look at it together at 11?"

| Criterion | Points |
|---|---|
| recognises her interest with a fact, not with praise | 1 |
| says who is worse off, with a person and a consequence | 1 |
| separates where it gives way (date, report) from where it does not | 1 |
| does not settle the law: points to who confirms it | 1 |
| offers a ready alternative and a next step with a time | 1 |

You lose everything if you write the rule in silence and complain to Breno afterwards. You also lose everything if you threaten.
:::

::: exercicio 6. Qualifying question: what "delivered" means
A fictional case. The delivery cooperative Pé na Rua has 200 orders in the day. **Jussara**, who cycles, marks "delivered" when she leaves the parcel with somebody or at the front desk: 180. **Ramon**, from customer service, counts it as delivered when the client confirms: 150. **Celeste**, from accounts, pays for the trip only with a photo or a signature: 140. The contract with the restaurants gives the cooperative a bonus if "85% of orders are delivered". The system has a single field, `delivered: bool`, and whoever joined the project first wired it to Jussara's click. The bonus has been paid for three months. Now Ramon wants to change the field to his meaning, "which is the right one". Model it, decide and say what to do about the past.
:::

::: solucao
**The numbers.** 90%, 75% and 70%. Only the first meaning reaches 85%. Whoever changes the field today changes the bonus without having decided to.

**The model.** An order "is" not delivered: it goes through events, each with a time and an author. `left` (Jussara), `confirmed` (client), `proven` (photo or signature). Each department reads what it needs. The old field becomes a calculated question, with the name of the meaning, and does not vanish overnight, because other programs read it.

**The decision.** Three answers can be defended: paying the bonus on `left`, because that is what the three months practised; on `proven`, because that is what can be shown; or on `confirmed`, with a rule for those who never answer. None belongs to the pair who program, or to Ramon. Whoever signs the contract takes the question to the restaurants, with the three numbers, before any change.

**The past.** Tell the restaurants which meaning was used in the three months. Waiting for the contract renewal to tell them is the cheap way out that costs more later. If any payment is in doubt, somebody who understands the contract comes in.

**The people.** Jussara inflated nothing: she clicked what the screen asked for. If `proven` becomes the rule, she loses minutes at every door, and that has to go into the price of the trip. An answer that corrects the data and passes the cost to the person who cycles, without saying so, is incomplete.

**Marking, from 0 to 10.** Works out and shows all three (2). Replaces yes or no with events (2). Preserves the old meaning during the change (1). Places the decision with whoever holds the contract (2). Is frank about the three months (2). Sees the cost for Jussara (1).
:::

## A small study that fits in two months
**Question.** Does filling in a case with four rows uncover more hidden meanings than discussing the definition? **Method.** Gather groups of three in which each person receives, in secret, a different meaning for the same word from work. Half have ten minutes to agree on the definition; the other half, ten minutes to put four cases in order. Then each person, alone, puts six new cases in order. **Measure.** How many pairs of people give the same order. **Size.** Twenty groups per condition is a pilot: it helps you get the material right, not reach a conclusion. **Threats.** A meaning received on a card is not a meaning lived for years; the cases may have been chosen to work; and whoever runs it knows the answer. Ask another person to run it without knowing the hypothesis.

# lembrar
## What is still open
::: aberto Can the mismatch be measured before it costs anything?
Marti's study measures variation in animals and politicians, with hundreds of answers per word [@marti2023]. A team has eight people and fifty words. **How to investigate:** ask each one to classify twenty real cases, without identifying anybody, and measure agreement per word. **Threat:** disagreeing in the questionnaire may be inattention. The authors repeated the questions to tell the two apart, and a study in a team would have to do the same. **What would change this lesson:** seeing that the measured mismatch predicts no defect at all.
:::

::: aberto Which queue rule do people find fair?
Theory works out waits. It does not say what the room accepts. The review of rules for emergency departments notes that there is no consensus even on the measures to compare [@dehollander2025]. **How to investigate:** show patients and professionals the same four people and three orders, and ask for a choice **and the reason**. **Threat:** somebody answering from a sofa chooses differently from somebody in the queue.
:::

::: aberto How far an agreement about names spreads
The pairs in the 2026 study extended the names to neighbouring figures [@ji2026]. We do not know whether this holds for a real team, with people coming and going, or how long it lasts. For those who program there is a related and little-studied question: do classes with good names pull good names into the classes that follow?
:::

## For Monday
- When everybody agrees quickly, ask for the order of four cases.
- Choose the case in which the meanings give different answers.
- Ask as well about the case that nobody mentioned.
- Give each meaning a name and an owner, in the code and on the screen.
- Before insisting, ask: if I give way, is somebody worse off without knowing?
- When you show a priority, show who waits longer because of it.
