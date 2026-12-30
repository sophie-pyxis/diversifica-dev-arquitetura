# ideia
## Monolith says how a system is delivered, and nothing about what is inside
The first pass gave the short definition: a system delivered as a single unit. That already settles half the arguments, because the word tends to be used for three other things at once.

::: definicao Monolith, in this lesson
A system is a **monolith** when all its parts are built, tested and put live as **one unit**: there is no way to release one part without releasing the others.
:::

Several similar questions stay outside the definition. Each has its own answer.

| Question | What it separates | Can it vary inside a monolith? |
|---|---|---|
| How many units go live? | Monolith or services | No: that is the definition |
| How many copies of the unit run? | One machine or fifty | Yes |
| How is the code divided inside? | Clear modules or everything mixed | Yes, and it is the subject of [aula:modular] |
| How many databases are there? | Shared data or several stores | Yes, although one is usual |
| How many repositories does the code live in? | One folder or many | Yes |

The second row causes the most confusion. "Monoliths do not scale" nearly always means "a single machine cannot cope". Those are different sentences. The first pass showed two copies of the same bakery serving side by side, and further on there is a real case with nine.

The last row misleads too. One company may keep hundreds of services in a single repository, and another may spread one monolith over ten repositories that only work together. What decides is the release.

## The insult came from another word
In 1997, Brian Foote and Joseph Yoder presented at a conference a text whose title stuck: the big ball of mud. It was the name for systems with no visible structure, grown by patches, in which any part knows about any other and almost every important piece of information has become global or duplicated [@foote1997]. The authors said something uncomfortable: this was the most widely used architecture of all, and nobody wrote about it.

Two things were lost as the nickname travelled.

The first: **mud is not a synonym for a single unit**. Their definition speaks of information circulating without control. That happens inside a program, and it happens among twenty services that read the same table. Twenty muddy units are worse, because the mud now crosses the network.

The second: **the authors were not mocking**. They ask what the people who build this way are doing **right**. And they answer that, at the start of a system, when nobody knows the subject, a loose structure can be an advantage: you can change the relations between the parts without bringing down a grand plan. A system may begin like that, they write, at least until the team understands better what it is doing [@foote1997]. Mud becomes a problem when the understanding arrives and the structure does not keep up.

Put the two together and the sentence "this is a monolith" stops being a diagnosis. It reports the number of releases. To find out whether there is mud, someone has to open the code.

## Three gifts that a single unit gives for free
The first pass showed one of them, the transaction. There are two more, and whoever splits a system hands back all three at once.

**A shared truth.** Order and stock are saved together or not saved. Nobody has to arrange anything, because the database does. The next part shows that, for some rules, this is not comfort: it is the only way of keeping them without making someone wait.

**A whole change.** If the orders module needs the stock module to report how fresh the bread is as well, the programmer changes both sides on the same day, and both changes go live in the same second. Inside the program, there is no moment when half of it speaks the new language. Between two units, that moment always exists. You have to release one side that understands both languages, then the other, then clean up. The technique has a lesson of its own, [aula:expandir], and it takes three releases where there was one.

**A single story.** When something goes wrong, there is one program, one log and one order of events. Noor opens a file and reads what happened to the order from Aiyra, line after line. With two units there are two clocks and two logs, and someone has to stitch them together.

None of the three shows up on an invoice. That is why they are forgotten when people compare. When a brochure lists what you **gain** by splitting, write the list of what you **stop receiving**.

## What people mistake for size
In team conversations, "the monolith has got too big" is the sentence that opens the discussion. It is worth asking: big in what? There are five quantities, and each has a different remedy.

- **Lines of code.** Many lines call for good search, tests and modules. Splitting into services does not reduce the lines; it usually adds those of the conversation between them.
- **People changing it.** Many people call for a fast pipeline and clear owners. The next part does that sum.
- **Traffic.** Many visits call for copies. A unit copied ten times is still one release.
- **Data.** A lot of data calls for indexes, archives and, sometimes, another database. The program can stay whole.
- **Subjects.** Many subjects call for boundaries. It is the only one of the five in which division attacks the cause, and the boundary can be internal.

Only the second and the fifth speak to the decision to split. The other three appear in the same sentence and lead the team to buy a remedy for the wrong illness.

There is a sixth quantity that almost nobody names: **the time it takes to understand**. A system of a hundred thousand lines with clear names may be smaller, for a newcomer, than one of twenty thousand without them. It is the one that weighs most on people and shows least on dashboards.

## What decides whether a single unit is the best choice
This lesson argues for a criterion with three questions. It is our own, put together from the proofs and cases that follow.

1. **Is there a rule that has to hold for two parts at the same time?** If there is, they want to live together.
2. **Can people release without waiting for one another?** If they can, the single unit is charging them nothing.
3. **Would whatever brings the system down fall together anyway?** If so, splitting does not protect.

Three "yes" answers describe a system in which a single unit is the best choice, and not the choice of those who fell behind. A "no" shows where to look first. How much splitting costs, in network, people and on-call duty, is the subject of [aula:micro]. How to keep the house tidy inside is that of [aula:modular]. The question here comes before both: is there a reason to leave?

# imagine
## The bakery hides the wall nobody sees
The single room is right about the main thing: whoever notices the shortage talks to whoever can fix it, and the count is settled on the spot. The comparison lets three things slip.

**The second oven.** When the queue grows, the bakery does not need to open another building. It can put one more oven and one more person in the same room. That is what a second copy of the system does. The image of "one room" suggests a limit that is still far away.

**Flour in the air.** In a kitchen with no partition, a burst bag of flour stops everybody. A single program is the same: a module that eats all the memory takes the others with it. The image of the room is friendly and does not show that risk. It appears in "Break it on purpose".

**The corridor.** Opening three buildings looks like a decision about walls. It is a decision about corridors: who carries the bread from one to another, what happens when it rains, who checks that what left has arrived. When people draw a split, they draw the buildings and forget the corridor.

## A house with three rooms
Another image helps to tell two ideas apart. A house has one street door and several rooms. The door is the release: everything goes in and out through it. The inner walls are the modules. You can have a house with a single room, a well-divided house, and three houses on the same plot. Someone who complains that they "cannot find anything in this house" needs walls, and not another house.

# preveja
## Four guesses that the data partly contradicts
Write down your answers before going on. All four guesses are common, and none is absurd.

**1. From how many people on does a single unit stop working?** Many people answer ten, or twenty. In 2013, the Facebook website was built by about a thousand people in a single program, with more than 10 million lines, released every working day [@feitelson2013, p. 3, 6 and 9]. The number does not prove that your case can take a thousand. It proves that the limit is not a number of people. It is what they have around them: tests, tools, a way back. The case is told in "Break it on purpose", with the price it charged.

**2. Is a system spread over more machines faster?** Frank McSherry, Michael Isard and Derek Murray asked a question nobody wanted to hear. How many machines does a distributed system need in order to beat **one** well-made program, with a single thread, on a laptop? For an analysis of a social network with 1.5 billion links, the published systems used 128 cores and took from 249 to 857 seconds. The plain program took 300 [@mcsherry2015, p. 2]. The only one that won lost again when the authors reordered the data: 110 seconds, still on one thread [@mcsherry2015, p. 3]. They gave the measure a name: how many cores it takes to **draw level** with the plain program. For several published systems, the answer was that no configuration did. The authors themselves warn that the comparisons are neither perfect nor always fair.

**3. Does a single unit go down more often?** It depends on what brings it down. The sum is in the next part, and the result usually surprises both sides of the table.

**4. Does the release queue grow little by little?** No. It hardly shows, and then it takes over the day. The next part shows the curve.

## Why the guess leans towards splitting
There is a reason why we always err on the same side. The cost of staying together has a face and a name: Tuesday's release, held up by the other team. The cost of splitting is a sum of things that have not happened yet. We compare today's irritation with tomorrow's abstraction.

The remedy is to treat both alike. If you write down "the pipeline cost us four hours this week", write down as well "the transaction spared us from writing the way back for the order". The second entry looks silly. It is the one that is missing on the day of the meeting.

## And why it sometimes leans towards staying
The opposite mistake exists, and this lesson risks feeding it. Whoever built the system knows every corner of it and no longer feels the weight. The person who arrived three months ago does. If only the longest-serving people think it is "fine as it is", their guess measures habit. Ask the newest person how long it took until their first change went live, and what held it up.

# rodar
Four small sums, one for each doubt on the bakery's table. The programs are short, and the input numbers are invented. Replace them with your own.

## Step 1: five loaves, two places to sell
There is one house rule: stock never goes below zero. The program tries three ways of keeping it. In the first, the website and the counter use the same stock. In the second, each has its own copy and they talk only at the end of the day. In the third, the loaves are shared out in the morning: 3 for the website and 2 for the counter.

```python rodar
from itertools import permutations


def one_house(stock, orders):
    accepted = 0
    for n in orders:
        if stock >= n:
            stock, accepted = stock - n, accepted + 1
    return stock, accepted


def two_copies(stock, web, counter):
    balance = stock
    accepted = 0
    for side in (web, counter):
        left, ok = one_house(stock, side)
        balance -= stock - left
        accepted += ok
    return balance, accepted


def quotas(web_quota, counter_quota, web, counter):
    s, a = one_house(web_quota, web)
    b, c = one_house(counter_quota, counter)
    return s + b, a + c


print("one house, in both orders:")
for order in permutations((3, 4)):
    print(" ", order, "left, accepted =", one_house(5, order))
print("two copies, no talking:", two_copies(5, [3], [4]))
print("quotas 3 and 2, orders 3 and 4:", quotas(3, 2, [3], [4]))
print("quotas 3 and 2, orders 1 and 4:", quotas(3, 2, [1], [4]))
print("one house, orders 1 and 4:", one_house(5, [1, 4]))
```

With one house, the order of the requests changes **who** gets the bread and does not change the rule: in neither order does stock go negative. With two copies that do not talk, both orders are accepted and the balance ends at minus two. Notice that neither copy made a mistake. Each checked the rule, and the rule held.

```svg alt="A stock of 5 loaves is copied to the website and to the counter. The website sells 3, the counter sells 4, and merging leaves minus 2" legenda="From top to bottom. Each copy keeps the rule on its own: 2 and 1 are above zero. The rule breaks only when the two histories meet."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="125" y="12" width="150" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="40" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">opens with 5</text><rect x="10" y="96" width="180" height="76" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="100" y="122" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">website copy</text><text x="100" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">sells 3, 2 left</text><rect x="210" y="96" width="180" height="76" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="300" y="122" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">counter copy</text><text x="300" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">sells 4, 1 left</text><rect x="105" y="212" width="190" height="68" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">when they merge</text><text x="200" y="264" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">5 − 3 − 4 = −2</text><path d="M165 56L108 88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M235 56L292 88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M100 172L148 204" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M300 172L252 204" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="103" cy="94" r="5" fill="#a9b7c6"/><circle cx="297" cy="94" r="5" fill="#a9b7c6"/><circle cx="153" cy="210" r="5" fill="#a9b7c6"/><circle cx="247" cy="210" r="5" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M165 56L103 94L100 172L153 210"/></circle></svg>
```

Quotas save the rule, and the last pair of lines shows the price. Orders for 1 and 4 arrive, and they fit within the 5 loaves. The single house serves both. With quotas, the counter refuses the 4, because it has only 2, while the website is left with bread to spare. **The rule was kept, and a possible sale was lost.** There is no way of escaping both losses at once, and the part "Line by line" proves it.

## Step 2: the queue that gives no warning
The first pass multiplied teams by releases and compared the result with the 480 minutes of the day. That sum says when it **does not fit**. It does not say what happens before that. To find out, we have to suppose that changes become ready at arbitrary times, and not in single file. The average wait comes from a classic queueing formula, explained in the next part.

```python rodar
def wait(teams, pipeline, day=480, per_team=2):
    busy = teams * per_team * pipeline / day
    if busy >= 1:
        return busy, None
    return busy, busy * pipeline / (2 * (1 - busy))


def show(pipeline):
    print(f"{pipeline}-minute pipeline")
    for teams in (2, 4, 5, 6, 8):
        full, w = wait(teams, pipeline)
        text = "no end" if w is None else f"{w:.0f} min"
        print(f"  {teams} teams {full:5.0%}  {text}")


show(40)
show(20)
```

With 4 teams, the first pass said "it fits". It does fit, and each change waits 40 minutes on average before starting. With 5, the pipeline still has 17% to spare, and the wait goes to an hour and forty minutes.

```svg alt="Curve of waiting against how busy the pipeline is. With 2 teams the wait is 10 minutes, with 4 it is 40 and with 5 it is 100. Near 100% it climbs without limit" legenda="The curve hardly moves at first and shoots up at the end. The fifth team adds more waiting than the first four together. The red band is the day that does not fit."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="370" y="30" width="28" height="180" fill="#3f2529"/><path d="M60 26V210H398" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M60.0 210.0L63.9 209.7L67.8 209.3L71.6 208.9L75.5 208.6L79.4 208.2L83.2 207.8L87.1 207.4L91.0 207.0L94.9 206.6L98.8 206.1L102.6 205.7L106.5 205.2L110.4 204.8L114.2 204.3L118.1 203.8L122.0 203.2L125.9 202.7L129.8 202.2L133.6 201.6L137.5 201.0L141.4 200.4L145.3 199.8L149.1 199.1L153.0 198.4L156.9 197.7L160.8 197.0L164.6 196.2L168.5 195.5L172.4 194.6L176.3 193.8L180.1 192.9L184.0 192.0L187.9 191.0L191.8 190.0L195.6 189.0L199.5 187.9L203.4 186.8L207.3 185.6L211.1 184.3L215.0 183.0L218.9 181.6L222.8 180.2L226.6 178.6L230.5 177.0L234.4 175.3L238.2 173.5L242.1 171.5L246.0 169.5L249.9 167.3L253.7 165.0L257.6 162.5L261.5 159.9L265.4 157.0L269.2 153.9L273.1 150.6L277.0 147.0L280.9 143.1L284.7 138.8L288.6 134.1L292.5 129.0L296.4 123.3L300.2 117.0L304.1 109.9L308.0 102.0L311.9 93.0L315.7 82.7L319.6 70.8L323.5 57.0L327.4 40.6L331.2 21.0" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="163.3" cy="196.5" r="7" fill="#6aaeff"/><text x="177" y="204" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2 teams: 10 min</text><circle cx="266.7" cy="156.0" r="7" fill="#6aaeff"/><text x="255" y="144" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">4 teams: 40 min</text><circle cx="318.3" cy="75.0" r="7" fill="#6aaeff"/><text x="306" y="63" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">5 teams: 100 min</text><text x="54" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="54" y="148" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><text x="54" y="80" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><text x="60" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="215" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="370" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">minutes waiting</text><text x="215" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">share of the day the pipeline is busy</text></svg>
```

The second half of the output is the most useful. With a 20-minute pipeline, **eight** teams wait half as long as four did before. Halving the pipeline did more than any division of the system could do this month. That is why the question "should we split?" usually arrives too early: the previous one, "why does the pipeline take 40 minutes?", has not been asked yet.

## Step 3: the train of changes
There is another way out that does not touch the system. Instead of one change per trip, the pipeline carries several. If the batch passes, all of them go in with a single run. If it fails, the program assumes the worst way of looking for the culprit: testing each one again, alone.

```python rodar
def runs(batch, failure):
    """Expected pipeline runs per change."""
    if batch == 1:
        return 1
    return 1 / batch + 1 - (1 - failure) ** batch


def best(failure):
    return min(range(1, 41), key=lambda b: runs(b, failure))


per_day = 480 / 40
print("failure  batch  runs  changes per day")
for failure in (0.01, 0.05, 0.10, 0.20, 0.35):
    b = best(failure)
    c = runs(b, failure)
    print(f"{failure:5.0%} {b:5} {c:9.2f} {per_day / c:9.0f}")
print("5% failure, batch of 20:", round(runs(20, 0.05), 2))
```

The last column counts how many changes fit into the day. One at a time, there were 12. The eight teams need 16. With 5% failures and batches of 5, there is room for 28.

```svg alt="Bars: batch of 1, 12 changes a day; of 2, 20; of 5, 28; of 8, 26; of 20, 17. The dashed line marks the 16 changes that eight teams need" legenda="With 5% failures, joining 5 changes more than doubles what the pipeline delivers. Joining 20 gives back almost all of the gain."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="8" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">changes per day</text><path d="M20 206H390" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="141.2" width="48" height="64.8" rx="4" fill="#fb8b8b" opacity=".85"/><text x="58" y="165" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">12</text><text x="58" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><rect x="106" y="97.5" width="48" height="108.5" rx="4" fill="#34d399" opacity=".85"/><text x="130" y="90" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">20</text><text x="130" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><rect x="178" y="54.0" width="48" height="152.0" rx="4" fill="#34d399" opacity=".85"/><text x="202" y="46" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">28</text><text x="202" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><rect x="250" y="65.6" width="48" height="140.4" rx="4" fill="#34d399" opacity=".85"/><text x="274" y="58" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">26</text><text x="274" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">8</text><rect x="322" y="112.3" width="48" height="93.7" rx="4" fill="#34d399" opacity=".85"/><text x="346" y="104" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">17</text><text x="346" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><path d="M20 119.6H390" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="392" y="20" font-size="15" text-anchor="end" fill="#facc15">dashed: 8 teams need 16</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">changes in each batch</text></svg>
```

The ideal batch shrinks as failures grow, and at 35% failures it disappears: the best choice is to go back to one at a time. A train moves only if almost everyone who boards is in order. The quality of each change, checked **before** the pipeline, is what allows many people to share the same unit.

The last line of the output warns against overdoing it. With batches of 20 and the same 5% rate, two trains in every three stop. The gain almost vanishes.

## Step 4: what went down the last ten times
The bakery had ten outages in the year. Three were the machine's, at 40 minutes each. Seven came from a faulty release, at 50 minutes each until someone mended it. The program compares four remedies.

```python rodar
MACHINE, RELEASE = 3, 7
plans = {
    "today": (40, 50, 0),
    "second copy": (2, 50, 0),
    "back in 5 minutes": (40, 5, 0),
    "both": (2, 5, 0),
    "separate stock": (40, 50, 3),
}
print("minutes a year with no orders from the website")
for name, (machine, release, extra) in plans.items():
    m = MACHINE * machine * (1 + extra / MACHINE)
    total = m + RELEASE * release
    print(f"{name:20} {total:5.0f}")
```

The proposal most often heard in meetings, splitting off stock, **increases** the time customers are stuck, because there are now two machines that can fail and both are needed. The second copy, which looked like the obvious answer on Saturday, cuts a quarter. The strongest remedy is the least showy: being able to return to the previous version within 5 minutes.

```svg alt="Bars with minutes down per year: today 470; second copy 356; back in 5 minutes 155; both 41; separate stock 590" legenda="The blue part is machine failure; the pink part is a faulty release. Each remedy shrinks one colour only. Splitting makes the blue one grow."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="8" y="29" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">today</text><rect x="8" y="36" width="67.2" height="18" fill="#6aaeff"/><rect x="75.2" y="36" width="196.0" height="18" fill="#f472b6"/><text x="279" y="50" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">470</text><text x="8" y="79" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">second copy</text><rect x="8" y="86" width="3.4" height="18" fill="#6aaeff"/><rect x="11.4" y="86" width="196.0" height="18" fill="#f472b6"/><text x="215" y="100" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">356</text><text x="8" y="129" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">back in 5 min</text><rect x="8" y="136" width="67.2" height="18" fill="#6aaeff"/><rect x="75.2" y="136" width="19.6" height="18" fill="#f472b6"/><text x="103" y="150" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">155</text><text x="8" y="179" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">both</text><rect x="8" y="186" width="3.4" height="18" fill="#6aaeff"/><rect x="11.4" y="186" width="19.6" height="18" fill="#f472b6"/><text x="39" y="200" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">41</text><text x="8" y="229" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">separate stock</text><rect x="8" y="236" width="134.4" height="18" fill="#6aaeff"/><rect x="142.4" y="236" width="196.0" height="18" fill="#f472b6"/><text x="346" y="250" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">590</text><rect x="8" y="270" width="16" height="14" fill="#6aaeff"/><text x="30" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">machine failure</text><rect x="196" y="270" width="16" height="14" fill="#f472b6"/><text x="218" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">faulty release</text></svg>
```

Change the numbers and the answer changes. With nine machine failures and one faulty release, the second copy would win comfortably. The program does not say "never split". It says that **the choice of remedy is in the record of outages**, and not in the name of the architecture.

::: limite What the four programs leave out
Step 1 deals with one day and one product. Step 2 assumes random arrivals and runs of equal length. In real life, changes pile up at the end of the afternoon, and the wait is longer. Step 3 assumes that failures are independent. Step 4 counts only those who order through the website, and not the counter, which may gain from the split. They are models for a discussion with numbers in hand, and not forecasts.
:::

# linhas
## Why two copies cannot keep the same promise
Step 1 showed one case. We still have to find out whether the example was unlucky. It was not.

::: definicao Deciding without talking
Two places **decide without talking** when each accepts or refuses an order by looking only at what it already knows, answers at once and then exchanges information with the other. After the exchange, both reach the same balance.
:::

::: teorema Stock without talking
Consider a stock of $S \ge 1$ units and two places that decide without talking. Suppose that each, on its own, accepts any order that fits within the stock it sees. Then there is a sequence of orders that leaves the balance negative.
:::

::: demonstracao
Both places start by seeing $S$. An order for $S$ units reaches the first. It fits, and is accepted. Before any exchange, an order for $S$ units reaches the second. The second does not know about the first: what it sees is exactly what it would see if the first order did not exist. In that other world it would have to accept, because the order fits. Since the decision depends only on what it sees, it accepts in this one too. After the exchange, the balance is $S - 2S = -S < 0$.
:::

The heart of the proof is the sentence in the middle: **those who do not talk cannot tell the two worlds apart**. No cleverer program changes that. The limit lies in the information, and not in the code.

Peter Bailis and colleagues proved the general case in 2014. A set of operations can run without talking, with a guaranteed answer and without breaking the rule, if and only if joining two valid states always gives a valid state [@bailis2014, p. 5 and 6]. Our stock fails that test: 2 is valid, 1 is valid, and joining the two histories gives −2.

The most useful contribution for designers is the table they put together, rule by rule [@bailis2014, p. 7]. Translated to the bakery:

| House rule | Operation | Can it be decided without talking? |
|---|---|---|
| Stock does not go below zero | Baking more bread | Yes: adding never breaks it |
| Stock does not go below zero | Selling bread | No |
| Each order has a unique number | The system picks the number | Yes |
| Each order has a unique number | A person chooses the number | No |
| Order numbers run on with no gaps | Creating an order | No |
| Every order points to a customer who exists | Creating an order | Yes |
| Every order points to a customer who exists | Deleting a customer | No |

The table becomes a method. Take the boundary someone wants to draw in your system. List the rules that **cross** that boundary. For each one, look for the row. If they are all "yes", the single unit is giving nothing that will be missed there: the boundary is a good candidate. If there is a "no" that the business takes seriously, the split will charge a conversation on every operation, or a weaker promise.

The same research brings an honest counterweight. In a well-known database benchmark, ten of the twelve rules could be kept without talking [@bailis2014, p. 2]. Most rules do not force anyone to live together. **A few do, and they are nearly always the ones about something that runs out:** bread, seats, balances, places.

## The exact price of quotas
Some people reply: "then share out the stock in the morning". It is an old idea and a good one. In 1986, Patrick O'Neil described a method that sets quantities aside so that long transactions do not block one another [@oneil1986]. What it costs can also be proved.

::: teorema A safe quota refuses a possible sale
Share the stock $S$ into quotas $a$ and $b$, with $a + b \le S$ and both smaller than $S$. Each place accepts an order if, and only if, it fits within what is left of its own quota. Then (i) the balance never goes negative, and (ii) there is an order that fits within the whole stock and is refused.
:::

::: demonstracao
(i) A place never hands over more than its quota. The total handed over is at most $a + b \le S$.

(ii) Since $a < S$ and $b < S$, an order for $S$ units, placed at the start of the day, fits within the stock and does not fit within either quota. It is refused wherever it arrives.
:::

At the bakery, that means refusing a large order with the shelf full. For a chain with a hundred shops and thousands of units, the loss is small, and quotas are an excellent solution. For five loaves and two places, it is half the day. **The scarcer the item, the more the single unit is worth.**

## Talking has a speed limit
If the rule demands talking, how much does it cost? Inside one machine, very little. Between machines, there is a floor that no program lowers, because it is the time a message takes to go and come back.

The reasoning fits on one line. If each sale of the same loaf has to hold the stock for $d$ seconds, there can be at most $1/d$ sales a second. Bailis and colleagues worked out that ceiling from measured network times. Between two servers in the same data centre, 1,125 operations a second on the same item, with the better of the two protocols. Among eight servers, 321. Between two data centres, one in Virginia and the other in Oregon, 12 [@bailis2014, p. 3]. On a single server, the same authors speak of tens to hundreds of thousands [@bailis2014, p. 2].

Read this with care. The ceiling applies to operations competing for **the same item**. Two different loaves do not fight each other. A bakery with 30 orders an hour comes nowhere near any of these numbers. The figures serve to knock down one specific sentence: "let us split off stock so that it can take more sales". If the sales compete for the same item, splitting **lowers** the ceiling.

## What the second copy buys, and where it stops
On Saturday, Noor's proposal was a second copy of the same unit. We can say precisely what it solves.

Call $u$ the chance that a machine is down, $b$ the chance that the database is down and $m$ the chance that the live version has a defect that brings the system down. Suppose the three are independent and that one copy can handle all the traffic.

::: teorema The ceiling of copies
With $k$ copies of the same version and one database, the chance that the system serves is
$$ A(k) = (1 - u^k)(1-b)(1-m), $$
and it never exceeds $(1-b)(1-m)$, however large $k$ may be.
:::

::: demonstracao
The system serves if at least one machine is up, if the database is up and if the version does not have the defect. The first condition fails only when all $k$ machines are down, with chance $u^k$. The defect is in every copy, because the version is the same, and so it counts only once. The three are independent, and the chances multiply. The first factor is less than 1.
:::

With $u = 1\%$, the second copy takes the first factor from 99% to 99.99%. The third takes it to 99.9999%, and nobody notices, because the database and the defects already rule the sum. **The second copy is an excellent deal. The fifth is superstition**, unless the traffic demands it.

Each of the two ceilings needs its own remedy. The database one needs a replica ready to take over. The defect one needs the copies **not** to have the same version for some time: release to one first, look, and only then to the others. That is release in waves, and it is the only way to make copies protect you from your own team.

## How many versions of the world exist during a release
Releasing in waves creates a situation that the phrase "everything changes together" hides. For a few minutes, old copies and new copies are live, using the same database.

Count them. With a single unit, in waves, there are at most two live versions: the old and the new. Each change to the database has to work with both. With $n$ units released independently, each with up to two live versions, the possible combinations reach $2^n$. With four units, 16. With ten, 1,024.

Nobody tests 1,024 combinations, and nobody needs to: the discipline of making only changes that the previous version understands reduces the problem to neighbouring pairs. The point is that the discipline becomes **compulsory and permanent**. In a single unit, it is needed only at the border between the program and the database, and only during the wave. It is another way of seeing the second gift, the whole change: copies do not take it away, and they do shrink it.

## Where the wait comes from
The formula in step 2 has a history and conditions. Suppose that changes arrive at random, at a constant rate, and that one pipeline serves them in order. Call $\rho$ the share of time the pipeline is busy and $R$ the time left until the current run ends. The lecture notes by Ivo Adan and Jacques Resing deduce the average wait in a few lines [@adan2015, p. 70]:

$$ E(W) = \frac{\rho\,E(R)}{1 - \rho}. $$

Whoever arrives finds, with chance $\rho$, a run half done. If they all take the same time $T$, on average $T/2$ is left, and the wait becomes

$$ E(W) = \frac{\rho\,T}{2(1-\rho)}. $$

The denominator is the frightening part. With $\rho = 0.5$, it is 1. With $0.9$, it is $0.2$. Each step towards 1 divides by a smaller number.

Two practical consequences. The first: **unequal runs make the queue worse**. If some take 10 minutes and others 90, the time left grows, because you are more likely to arrive in the middle of a long one. The same page shows that it depends on the variation in length, and not only on the average. Giving the run a predictable time already improves everybody's wait.

The second: shortening $T$ helps twice. It appears in the numerator and also inside $\rho$, because a shorter run takes up less of the day. That is why halving the pipeline brought the wait for four teams from 40 to 5 minutes, and not to 20.

## When a batch pays off
Let $p$ be the chance that a change fails and $b$ the size of the batch. The batch costs one run. If it fails, it costs $b$ more, one for each change. Per change, the expected number is

$$ f(b) = \frac{1}{b} + 1 - (1-p)^b \qquad (b \ge 2). $$

::: teorema The limit of the batch
If $p > 1 - 3^{-1/3} \approx 0.307$, no batch size is better than testing one at a time.
:::

::: demonstracao
A batch of size $b$ is better when $f(b) < 1$, that is, when $(1-p)^b > 1/b$, or $1 - p > b^{-1/b}$. So some batch pays off if, and only if, $1 - p$ is greater than the smallest value of $b^{-1/b}$ for integer $b \ge 2$.

Since $\ln b^{-1/b} = -\frac{\ln b}{b}$, minimising $b^{-1/b}$ means maximising $\frac{\ln b}{b}$, whose derivative $\frac{1 - \ln b}{b^2}$ is positive before $e$ and negative after it. The integer maximum is at 2 or at 3. Since $\frac{\ln 3}{3} \approx 0.3662$ is greater than $\frac{\ln 2}{2} \approx 0.3466$, the best is $b = 3$. The condition becomes $1 - p > 3^{-1/3} \approx 0.693$.
:::

For small $p$, $(1-p)^b$ is close to $1 - pb$, and $f(b)$ is close to $1/b + pb$. The minimum of that expression is at $b = 1/\sqrt{p}$ and equals $2\sqrt{p}$. With 1% failures, batches of about 10 and roughly a fifth of the work. With 4%, batches of 5 and two fifths. **Cutting failures to a quarter doubles the capacity of the same pipeline.**

The problem is older than computing. Robert Dorfman treated it in 1943, for finding a few cases in large populations [@dorfman1943]; we have seen only the record of the paper. In software, there are better procedures than testing one by one, such as halving the batch until the culprit is found. Emad Fallahzadeh, Amir Bavand and Peter Rigby assessed variants with data from Ericsson and with 276 million test results from the Chrome browser. Fixed batches of 4 cut up to 75% of the runs. They cite an earlier study in which the technique pays off as long as fewer than 40% of the builds fail [@fallahzadeh2023, p. 1]. Our limit of 31% is stricter because our way of searching is the worst. Both tell the same story.

## The sum for going back
A company split its system and suspects it was wrong. The decision to join again can be written as a sum with a few terms.

Call $q$ the share of changes that touch both units at once, $n$ the number of changes a month and $c$ the extra cost of coordinating two releases. Call $o$ the monthly cost of running the extra unit, $g$ what the split saves each month in waiting or in scale, and $J$ the cost of joining. Going back pays off within $h$ months when

$$ h\,\bigl(q\,n\,c + o - g\bigr) > J. $$

None of the terms is hard to estimate. The most revealing is $q$, because it comes out of the history in an afternoon: take the last fifty changes and count how many needed both units. If $q$ is high, the two units are one, with a corridor in the middle.

The term missing from almost every meeting is $g$. Those who want to go back list the costs of the split and forget what it gives. If a team releases on its own ten times a week thanks to the cut, that has value, and the honest sum includes it.

The cost $J$ is not a law of nature. In the doctoral thesis he defended at the University of Fortaleza, Brazil, Augusto Freire proposed a way of taking parts out of a monolith in production that also allows **going back**, with little change to code and data. He tried it on two applications used as proof of concept, and the assessment on a public cloud showed no significant loss of performance and no significant increase in cost [@freire2021]. These are two applications, and we read only the abstract. The idea matters more than the technique: **whoever splits with the way back ready pays a small $J$, and can afford to be wrong.**

::: exemplo A sum with invented numbers
Orders and stock were split a year ago. There are $n = 30$ changes a month, of which $q = 40\%$ touch both. Coordinating the releases costs $c = 3$ hours. The extra unit takes $o = 20$ hours a month, between on-call duty and updates. The split saves $g = 10$ hours of waiting. The monthly gain from going back is $0.4 \times 30 \times 3 + 20 - 10 = 46$ hours. If joining costs $J = 300$ hours, the return pays for itself in 6.5 months. If $q$ were 5%, the gain would fall to 14.5 hours, and the return would take about 21 months. The decision changes without anyone changing their mind about architecture.
:::

# quebre
## Case 1: a thousand people, one program, and the day the train no longer fitted
The most detailed account we found of a single unit at large scale comes from inside Facebook. Dror Feitelson, of the Hebrew University of Jerusalem, wrote with two of the company's engineers about how the website was built and released in 2013 [@feitelson2013].

The numbers at the time: more than 10 million lines of code in the website, up to 500 code submissions a day, an executable file of 1.5 gigabytes [@feitelson2013, p. 1 to 3]. About a thousand people were programming, and three looked after the releases [@feitelson2013, p. 9]. One large release a week, on Tuesdays, with thousands of changes, and two smaller ones a day on the other working days [@feitelson2013, p. 6 and 7].

How did it not collapse? The text describes four supports, and none of them is the design of the system.

- **Releasing in waves.** First internal machines, then a few thousand that serve a small share of people, then all of them [@feitelson2013, p. 8].
- **Taking back a single change.** Since the submissions were small and independent, one could nearly always be undone without undoing the whole train [@feitelson2013, p. 8].
- **Separating release from switching on.** Code went live switched off, and a tool decided who would see it. If it caused trouble, it was switched off, with no new release [@feitelson2013, p. 9].
- **The author is present.** If the person did not answer at the time of the daily release, their change left the train [@feitelson2013, p. 8].

A second study, from 2016, with authors from the company and from universities, measured six and a half years. The number of people grew more than twentyfold, and the lines delivered per person per week stayed practically level [@savor2016, p. 5]. Critical problems hardly grew with the number of releases either [@savor2016, p. 6].

The end of the story is usually left out by those who tell it in defence of monoliths. In 2017, the company explained why it gave the scheme up. The weekly train reached 10,000 changes, and the manual effort of coordinating it was no longer sustainable. The solution was **not** to break the website into services. It was to release the same program all day long, in packages of tens to hundreds of changes every few hours [@rossi2017].

::: limite What this case does not prove
All three texts have authors from the company itself. Lines per person is a weak measure of productivity: people can write many bad lines. The authors of the second study warn that there are only two companies and that the causes are hypotheses [@savor2016, p. 9]. And "the website" was not everything: behind it there were many other systems, which the texts do not describe. The case knocks down the sentence "with more than twenty people it cannot be done". It does not support the sentence "it can always be done".
:::

## Case 2: nine servers and plenty to spare
In February 2016, Nick Craver, an engineer at Stack Overflow, published the numbers for an ordinary day on the question-and-answer site. There were 209 million requests, of which 66 million were pages. The main application was a single one, and served every site in the network. It ran on nine servers. He says that, by accident, they had already tested running it on one, and warns that he does not recommend it [@craver2016]. Some 15 people released, with 5 to 10 releases a day, each in under nine minutes [@craver2016b].

The case is a good antidote to "a single unit does not scale". Two cautions, though. The first: not everything was one thing. Search, shared memory and an engine that matches questions with tags ran separately [@craver2016]. The engine came out because its use of memory was very different from the rest. That is a split with a measured reason, and not on principle. The second: the site reads far more than it writes, and keeps ready-made answers. A system in which every visit writes something does not inherit these numbers.

Put this case next to McSherry's. Before dividing in order to gain speed, ask the question he proposed: **how fast does this run when well made, on one good machine?** If nobody knows, the division is solving a problem nobody has measured.

## Case 3: four hundred changes a day through one door
Shopify, a company for online shops, described in 2019 what happens when the door gets tight. More than a thousand people were programming in the same system, with about 400 changes and 40 releases a day. Three things went wrong. Changes that passed their tests alone failed when they met. The accepted code drifted away from the released code. And, on days with an incident, more than 50 changes piled up in the queue, taking hours to clear [@li2019].

The remedy was a train with rules: the queue tests each change **already combined** with those ahead of it, takes out the one that fails and releases in batches. They chose batches of 8, as a balance between throughput and risk: a larger batch yields more and makes people go back more often [@li2019]. It is the curve from step 3, found in practice.

The conflict that appears only in combination deserves a name, because it is the most specific weakness of the single unit. Marlene changes the rule for giving change. Davi, on the same day, uses the old rule in a new screen. Both tests pass, each in its own world. Together, they break. With two units, the same conflict exists and appears in production, because nobody tests the combination. In a single unit, it appears in the pipeline. It annoys more and hurts less.

What the same company did **inside** to keep its boundaries is in [aula:modular].

## Case 4: a Brazilian system, from half an hour to five minutes
At the Catholic University of Brasília, Igor Garcez dos Santos wrote a master's dissertation in 2023 about an institution's real system: a monolith in .NET, with an old database. Releasing was a manual process. He set up an automatic pipeline and measured 18 runs, with an average of five minutes. The manual process, according to those who carried it out, took thirty. With ten releases a month, the author's sum is 50 hours saved a year [@santos2023, p. 49 and 50].

We redid the average from the published list: the total is 91 minutes, and 91 divided by 18 gives 5.06. It checks out. The weakness is on the other side: the thirty minutes came from the memory of two people, the only ones who answered the questionnaire [@santos2023, p. 48 and 49]. And nobody measured how many releases broke before and after, which is what would interest the system's users most.

The case matters for a reason that is short to state. The abstract recalls that many texts in the field praise microservices over monoliths. The results show that the gain was available **without** changing the architecture. Many pains blamed on the monolith are pains of releasing by hand, and they travel along when somebody splits.

## What brings large systems down
Haryadi Gunawi and colleagues read 1,247 news items and public reports about 32 internet services and found 597 outages between 2009 and 2015 [@gunawi2016, p. 1]. In 355 of them, the cause was not disclosed. Among those with a known cause, upgrades led, with 16%. Program defects, 15%. Network, 15%. Configuration, 10%. Servers came to 3%, and hardware in general to 1% [@gunawi2016, p. 6].

There is a trap in reading this. These companies have many copies of everything, so the failure of one machine hardly ever makes the news. The list shows what is **left** after the copies. And what is left is, in large part, change: upgrading, configuring, programming. The authors sum up that removing the single point of failure is not only about having copies; it depends on the whole chain of recovery working [@gunawi2016, p. 2].

For the bakery, the reading is direct. The second copy solves the part that these companies have already solved. After it, the enemy is change itself, with any architecture. That is why step 4 gave the result it did.

## Four returns, and what they do not prove
Ruoyu Su, Xiaozhou Li and Davide Taibi looked for companies that had split and then gone back to a single unit. They found four: Istio, a monitoring service at Prime Video, Segment and InVision. The five reasons cited were cost, complexity, difficulty in scaling, performance and organisation [@su2023, p. 2 to 4]. The first case is told from the inside in [aula:c4cont], and Segment's in [aula:micro].

The interview question in the first pass was whether a company that goes back has failed. The material allows a finer answer.

**They are few and well told.** Four cases in a search that gathered 29 texts, with a single academic paper among them [@su2023, p. 2 and 5]. Nine of the texts were about the same case. The authors say it is too early to call it a trend [@su2023, p. 5]. Anyone reading "everybody is going back" is reading the same story nine times.

**The return is rarely the whole company's.** At Prime Video, what went back was **one** service. The saving of more than 90% is on the infrastructure of that service, according to the company [@su2023, p. 3]. It is not Amazon's bill.

**Nobody publishes what they lost.** An account of going back is written by whoever decided to go back. An account of splitting is written by whoever decided to split. Both have happy endings. The texts of those who moved and silently regretted it are missing.

**What they teach is the pattern, and not the direction.** At Istio, the separate components were always released together, in the same version [@su2023, p. 3]. That is our $q$ near 100%. At InVision, a small team inherited more repositories, languages and databases than it could look after [@su2023, p. 4]. Those who go back have not usually found out that services are bad. They found out that **that** cut had no people or no independence.

## The opposing argument, at its best
So far, almost everything favours the single unit. In 2015, Stefan Tilkov, a German consultant, wrote the text most worth reading for anyone who likes this lesson. He disagrees with the idea of starting with a monolith and dividing it later [@tilkov2015].

His argument is not about scale. It is about what people do when there is no wall. Inside one unit, the parts come to use the same libraries, the same objects, the same database. They count on the transaction for everything. Each shortcut is reasonable, and the sum is a system that can no longer be cut. The very comfort of moving code from one side to the other is what makes it hard to separate afterwards.

Martin Fowler, in the most cited text on the opposite side, concedes a good deal of this. He says he would be more comfortable with his own recommendation if he knew of a decent number of cases in which it had worked, and that any advice on the subject should be read as tentative [@fowler2015]. Tilkov, for his part, concedes that two people building something in a few weeks may need none of this, and that you have to know the subject very well to cut early [@tilkov2015].

::: debate The two agree more than it seems
Take away the titles, and this is left. Both require knowing the subject before cutting. Both accept starting with a few large units. They disagree on a prediction about people: **does a team keep boundaries that nobody forces it to keep?** Fowler thinks it possible, with effort. Tilkov says he has rarely seen it.

It is a question about **your** team, and it has an observable answer. If there is an automatic check that rejects whoever crosses the boundary, like those in [aula:cincofitness], Fowler's bet becomes safer. If the boundary lives in a document nobody opens, Tilkov is right. The transaction this lesson praised has two sides: it is the best reason to stay together and the glue that makes it expensive to leave.
:::

## The same debate, one floor down
The best evidence we found **against** the single unit does not come from shops or social networks. It comes from operating systems, where the discussion is much older. Linux has a monolithic kernel: almost all the system's services run in the same space, with full power over the machine. The alternative is a minimal kernel, with the services outside, each one fenced in.

Simon Biggs, Damon Lee and Gernot Heiser examined the critical security flaws of Linux, one by one, and asked what each would cause in the fenced design. Almost all would lose their critical severity, and about 40% would cease to exist as a threat [@biggs2018, p. 1]. The study is by a group that builds small kernels, and the comparison is with a hypothetical system. The detail of the numbers, with our recount, and the history of the quarrel are in [aula:microkernel].

What does this teach the bakery? Three things, and the passage from one world to the other is ours.

**The strong argument against the single unit is the reach of a defect, and not speed or modernity.** When every part has every power, the most careless one decides the security of them all.

**The fence charges on every crossing.** In the operating system, the charge is context switches. Between services, it is network trips, far more expensive. The same fence that pays off on one floor may not pay off on the other.

**What is worth fencing is what has power.** The module that stores cards deserves a wall before the module that picks the phrase of the day, even if the second changes more often. Whoever chooses the boundary by the pace of change and forgets power leaves the most important door for later.

The best-known monolith in the world is still monolithic, with this defect known and measured. That is a fact too. A real cost can be paid on purpose, for decades, when what is received in exchange is worth more to those who decide.

## Five ways a single unit does harm
A lesson that defends the monolith has to say where it hurts. The five below come from common experience in the trade, gathered by us, and not from a study.

| What happens | Sign that appears first | First remedy, without splitting everything |
|---|---|---|
| One module eats the memory and takes the others with it | A heavy report coincides with a slow website | Run the **same unit** in two roles: copies for the website only, copies for reports only |
| One part needs a different machine from the others | An expensive machine is paid for the whole system because of one module | Take out **that** module, like the tag engine in case 2 |
| Everyone who releases can change everything | Whoever edits the menu has access to payment data | An owner per folder, compulsory review, a database with permissions per module |
| A forbidden day for one part forbids them all | Month-end closing freezes even the text of the home page | Release switched off and switch on later |
| The unit locks the technical choice | An old library prevents updating the rest | Update first; if that is impossible, isolate what depends on it |

The first row holds the least known and cheapest technique in this lesson. One release does not oblige every copy to do the same work. The same program can serve the website in three copies and produce reports in a fourth. If the fourth goes down, nobody stops buying bread. It is still a monolith, with one pipeline and one transaction, and it already isolates the most common failure.

The third row is the one that can best justify a split for a reason that is not technical. Health data and card data call for few people to get near them. A smaller unit, with few people and an access log, may be the most honest way of doing that. The decision stops being about speed.

## Who pays in each design
At the bakery, the single unit charges those who wait their turn to release, and Marlene, who is left with nothing when everything goes down. The split charges whoever answers the telephone in the small hours, because there is more to break and the same four people.

Notice who speaks at the meeting. Davi, who proposed splitting, gains experience in a valued technique. That is legitimate and ought to be said. Noor, who proposed staying, knows the current system better than anyone, and changing it reduces that advantage. That is legitimate too, and ought to be said too. Marlene gains nothing from either and is the one who writes orders in a notebook when things go wrong. **Ask her first.** Her line in the case, about not wanting to promise a loaf that does not exist, was the most precise specification the team had.

## Whoever knows the whole piece defends the whole piece
At the bakery, the interests on each side fitted in a paragraph. In a larger team, they can hide behind a diagram. The scene is fictional, set in a crane hire company with nine people in technology.

The system is a single piece and handles contracts, maintenance and the diary. One rule cuts across everything: a crane cannot be on two sites on the same day. Odila helped to write it and has looked after it for fourteen years. Suemi arrived four months ago.

Suemi's first change took 23 days to go live. She programmed for 4 and waited 19 for the review. At the next meeting, she proposed moving the diary into a service of its own. Odila replied: "this system has never left a site without a crane. You want to swap what works for a fad".

Each of them brought a fact. Neither brought the other's.

### The bottleneck had a name, and it was not the system's
Wagner, who leads the group, opened the history instead of the debate. In the last 12 weeks, 60 changes went live. Odila reviewed 46.

```python rodar
weeks, changes, by_odila = 12, 60, 46
print(f"go through Odila: {by_odila / changes:.0%}")

leave = 3
stopped = by_odila / weeks * leave
print(f"stop during {leave} weeks of leave: about {stopped:.1f}")

programming, waiting = 4, 19
queue = waiting / (programming + waiting)
print(f"queue in Suemi's 23 days: {queue:.0%}")
```

The pipeline does not appear in those lines. It runs in twelve minutes and is nearly always free. Separating the diary would create two pieces with the same reviewer, and it would also put the crane rule between two databases. Suemi was right about the pain and wrong about the wall.

Odila was wrong about something too. "It works" was true for those who need nobody's permission to touch it.

### What each of them did not say
Odila did not say that she had interrupted her last three holidays to release changes. Nor that, if the diary leaves, she does not know what her job will be. Fourteen years of knowledge were being called backwardness by someone who did not yet know the crane rule.

Suemi did not say that her probation ended in a month, with one delivery to show. An architecture proposal is more visible than a review queue.

Wagner had known about the queue for a year. He said nothing because Odila might hear an accusation, and because the dependence was comfortable: any question had an answer in ten minutes.

### Research supports both of them
Audris Mockus studied a large software project and linked changes in the organisation to defects reported by customers. Recent departures came with **more** defects [@mockus2010]. Those who say "she is irreplaceable" have an argument there in Odila's favour. And those who read to the end find the opposite argument: knowledge that lives only in her leaves with her.

Sharing is not free either. In Windows Vista and Windows 7, Christian Bird and colleagues found a relationship between failures and the number of low-expertise people changing a component [@bird2011]. We read both abstracts. These are associations, in enormous companies, and neither tested what happens when someone is taught on purpose. But the direction is a warning: spreading reviews without teaching swaps a queue for defects.

### Eight slower weeks, on purpose
Wagner proposed keeping the piece and sharing the key. Odila first chose the three parts that only she would review, the crane rule among them. The others gained two reviewers each. For eight weeks she would review **beside** someone, and no large change would be accepted.

The sales director lost a screen promised for March, and complained with good reason. Suemi did not get the service she wanted to present: she got the care of the diary module, with her name in the owners file. Odila lost the last word on two thirds of the system. In exchange, she asked in writing for two things: holidays without a telephone, and teaching as part of her job description. Wagner obtained the first at once. The second took four months, and he had said from the start that it did not depend on him alone.

The agreed signal was the queue. If within eight weeks the median wait did not fall from six days to two, separating the diary would return to the table, and Odila would help to design it.

::: exercicio Answer both of them
At a printing company, Neide has maintained the system for eleven years and reviews nearly everything. Pedro, who is new, proposes rewriting it as five services. You lead them both. Write what you would say to Neide and what you would say to Pedro, in separate conversations, in up to three sentences each.
:::
::: solucao
To Neide: "Forty of the last fifty changes waited for you, and that is a fault in how I organised the work. I want you to choose the parts that stay yours alone and to teach the others. What needs to leave your desk so that you have time to teach?" To Pedro: "The delay you felt is real, and I measured it: it is in the review, and not in the system. Five services would keep the same queue. I want you as second reviewer of the quotes module, and the proposal comes back if the queue does not fall within two months."

**Marking, from 0 to 5.** Uses the same number with both (1). Does not blame Neide for the queue (1). Does not call Pedro's proposal a fad (1). Gives each of them something concrete, with the price stated (1). Sets what would reopen the decision (1). Take off a mark for telling one of them something you would deny to the other.
:::

**One step up.** Faced with "let us split it", a principal asks for two histories: the pipeline's and that of who approves. A director faces a sum that is hers. For fourteen years, the company's continuity plan was Odila answering the telephone. It never appeared as a risk in any report, and it did appear as a compliment at the end-of-year party.

# agora
## A certificate that fits on one page
This document records why the system is a single unit, and when it stops being one. It has been filled in for the bakery. It works the other way round as well: if you cannot fill in the first three rows, the single unit is there out of habit.

| Field | Grão da Serra, 29 December 2026 |
|---|---|
| Rules that cross the parts | Stock never below zero, between order and stock |
| How many changes touch both sides | 11 of the last 30 |
| Average wait before the pipeline starts | 4 minutes; 4 people |
| What went down in the last year | The machine 3 times; a release 7 times |
| Time to return to the previous version | 50 minutes today; target of 5 by March |
| Roles in which the same unit runs | Website; nightly report, on a separate copy |
| What would be taken out first | The public menu page: read only, with no shared rule |
| Sign that reopens the decision | A wait above 30 minutes for two weeks, or a second team |
| Who watches the sign | Noor, on the first Monday of the month |

The most important row is the one before last. "Review when we grow" is not a sign, because nobody knows on which morning the growth happened. A number and a deadline can be seen by anybody.

## An hour on Monday, in five steps
1. **Ten minutes: the rules.** Write down the "never" and "always" sentences that involve two parts of the system. Mark those about something that runs out.
2. **Fifteen minutes: the history.** Take the last thirty changes and count how many touched more than one part. The number usually surprises.
3. **Ten minutes: the queue.** For five changes from last week, note the time they became ready and the time the pipeline started. The difference is the wait.
4. **Fifteen minutes: the outages.** List the last ten. Beside each one, write machine, release, database or another system.
5. **Ten minutes: the choice.** With the four sheets on the table, write down the cheapest next step. Usually it is not splitting anything.

If there is time for only one step, do the fourth. It changes the most opinions, because almost everyone misremembers what went down.

## The order of spending when the unit gets tight
When the pain is real, the team tends to jump from discomfort to redesign. The list below is in order of price and of how readily each step can be undone. The order belongs to this lesson. Skip a rung only with a written reason.

| Rung | What to do | Which pain it attacks | How to tell it was not enough |
|---|---|---|---|
| 1 | Fast return to the previous version and release in waves | Outage after a release | Outages are still long |
| 2 | Shorter pipeline: tests in parallel, slow tests at another time | Waiting | Busy above 70% for a month |
| 3 | Batches, with a check of the combination | Waiting with many people | The batch fails more than once in three |
| 4 | Second copy; copies with different roles | Machine failure; heavy module | The database has become the bottleneck |
| 5 | Internal walls with an automatic check | Changes that spread | Teams still wait for one another |
| 6 | Take out **one** part, the one that shares no rule with any other | Load, risk or data with another profile | Another part asks for the same, with the same signs |

The numbers in the last column are starting points, and not research findings. The 70% comes from the queue curve, which begins to climb fast around there. The "once in three" comes from the batch sum: with batches of 8 and 5% failures per change, the chance of the batch failing is already 34%.

Whoever reaches the sixth rung has not failed on the earlier ones. They arrive with a fast pipeline, a way back in minutes and checked walls, the three things without which a separate unit falls ill. The first five rungs are the best preparation for the sixth, and many teams find that they do not need it.

## Three sentences you will hear, and an answer for each
**"Nobody does it this way any more."** Ask for the name of a case and then for three things: how many people look after the platform alone, what pain they had before and what they measured afterwards. If the person can answer, you have gained a good conversation. If not, the sentence was about fashion.

**"Later it will be impossible to split."** This is the best argument on the list, and it should not be dismissed. Show the internal wall and the check that holds it. If there is neither, the person is right, and that is the next piece of work.

**"If it goes down, everything goes down."** Agree, and open the record of outages. Then ask what the system's users would do with half of it up. For someone buying bread, half the path of a purchase is no use. For someone reading the menu, it is a great deal of use.

## When this lesson does not apply
If each part already has its own team, pace and data, and they hardly ever change together, the split exists in practice, and the single unit only gets in the way. If the law or a contract requires data to be isolated, the decision has already been taken outside the room. And if the system is bought, the question about units belongs to the seller; yours is about how to talk to it.

## Exercises
::: exercicio 1. The right name
Say, in each case, whether it is a monolith by the definition of this lesson. (a) A shop with one program, 12 copies and two databases. (b) Six services in different repositories, which can be released only on the same night and in the same version. (c) A mobile application and its server, released on different days.
:::

::: solucao
(a) Yes. What counts is the unit of delivery. Copies and databases do not change that.

(b) Yes, in practice. There is no way to release one part without the others. It is the worst of both sides: a single release, with a network in the middle. Many people call this a distributed monolith.

(c) No. They are two units, and the server has to serve old versions of the application. Anyone who had never thought of this as "two services" now sees why the mobile application is so much work.
:::

::: exercicio 2. The row in the table
A theatre sells numbered tickets on its website and at the box office. Management wants to separate the two channels into two systems with their own databases. The rules: (i) nobody sells the same seat twice; (ii) every ticket has a code that is never repeated; (iii) the total sold in the report is the sum of the channels. (a) Which of them can be kept without talking? (b) Propose quotas for the one that cannot. (c) On which night do quotas hurt most?
:::

::: solucao
(a) Rule (i) cannot: choosing a specific seat is choosing a unique value. Rule (ii) can, if the system picks the code or if each channel uses its own prefix. Rule (iii) can, if the report accepts being late until the sales are joined.

(b) Reserve rows A to F for the box office and the rest for the website. Each channel decides alone within its rows.

(c) On a night when the house is almost full. The box office turns people away while there are seats on the website, or the reverse. A common repair is to return the quotas to the pool two hours before the show, which requires one conversation, once. On an empty Tuesday, nobody notices anything.
:::

::: exercicio 3. The real pipeline
A team has a 30-minute pipeline and 12 changes per 480-minute day, arriving at random. (a) How busy is it, and what is the average wait? (b) The team can shorten the pipeline to 24 minutes or buy a second, identical one, which shares the changes half and half. Compare the wait. (c) Someone proposes splitting the system in two, each with its own 30-minute pipeline and half of the changes. How does that differ from the second pipeline?
:::

::: solucao
(a) $\rho = 12 \times 30/480 = 0.75$. $E(W) = 0.75 \times 30/(2 \times 0.25) = 45$ minutes.

(b) With 24 minutes: $\rho = 0.6$ and $E(W) = 0.6 \times 24/(2 \times 0.4) = 18$ minutes. With two pipelines, each receives 6: $\rho = 0.375$ and $E(W) = 0.375 \times 30/(2 \times 0.625) = 9$ minutes. The second pipeline wins on waiting. From start to finish, though, it is 18 + 24 = 42 minutes against 9 + 30 = 39: almost a draw, and the price decides. Two parallel pipelines also call for care with changes that break only when they meet.

(c) In the queue, none: the sum is the same. The difference is in the rest. Splitting cuts the transaction and adds operations in order to obtain what a second test machine would give. If the pipeline is the only pain, splitting is an expensive way of buying a machine.
:::

::: exercicio 4. The batch and the anger
A company uses batches of 10 and has 8% failures per change. (a) How many runs per change, by the formula of this lesson? (b) What is the best batch? (c) The director proposes punishing whoever makes the batch fail. What do you reply?
:::

::: solucao
(a) $1/10 + 1 - 0.92^{10} = 0.1 + 1 - 0.434 = 0.666$.

(b) Close to $1/\sqrt{0.08} \approx 3.5$. Trying: $b = 3$ gives 0.555; $b = 4$ gives 0.534; $b = 5$ gives 0.541. The best is 4.

(c) With batches of 10 and 8% failures, 57% of batches fail even if everybody works well. Punishing the result of a sum teaches people to hide changes or to bundle them into larger packages, which fail more. What reduces failure is testing before boarding and making small changes. If the director wants a number to follow, the time between failure and repair says more about the team than the failure does.
:::

::: exercicio 5. To go back or not
A company split billing and subscriptions two years ago. In the last three months: 90 changes, 27 of them in both services; each coordination costs 4 hours; running the extra service costs 25 hours a month; the subscriptions team releases on its own and estimates that it saves 40 hours of waiting a month. Joining would cost 400 hours. (a) In how many months does going back pay for itself? (b) Which number would you check before deciding? (c) Give a cheaper remedy than joining.
:::

::: solucao
(a) There are 30 changes a month, with $q = 0.3$. The gain is $0.3 \times 30 \times 4 + 25 - 40 = 21$ hours a month. $400/21 \approx 19$ months.

(b) The 40 hours of waiting, because they are an estimate by those who benefit, and the decision depends on them. With 20 hours, the gain rises to 41 and going back pays for itself in under ten months. With 65 hours, the gain is negative, and going back never pays.

(c) Look at the 27 joint changes. If 20 of them touch the same rule, for example how the discount is worked out, moving **that rule** to one side only brings $q$ down without joining anything. The boundary may be in the wrong place, and not wrong to exist.
:::

::: exercicio 6. Prove it with one more place
Generalise the quota theorem to $k$ places. (a) Show that quotas $a_1, \dots, a_k$, adding up to at most $S$, keep the balance from going negative. (b) What is the largest order that is certain to be accepted **somewhere** at the start of the day? (c) If the quotas are equal, what happens to that order as $k$ grows, and what does it say about dividing a scarce item?
:::

::: solucao
(a) Place $i$ hands over at most $a_i$. The total is at most $\sum a_i \le S$.

(b) The largest $a_i$. An order larger than every quota is refused wherever it goes.

(c) With equal quotas, it is $S/k$. Five loaves in five places: nobody can take two. The more places, the smaller the largest possible order, with the same quantity on the shelf. Scarce items lose more by being divided. When $S/k$ is much larger than the typical order, the loss vanishes, and quotas become a good idea.
:::

::: exercicio 7. Qualifying question: the health cooperative
The fictional Vale do Capim Cooperative has a single-unit system for the diary, patient records and billing of eight clinics. There are nine people in technology, in two teams. The board asked for an opinion on splitting the system into three services. The data for the year:

- The average wait before the pipeline is 55 minutes. The run takes 45 minutes, and 30 of them are a single set of screen tests.
- There were eight outages: five after releases, two of the database and one for lack of memory, caused by a billing report.
- Of 60 changes, 9 touched more than one of the three subjects. Seven of those 9 involve diary and billing.
- The rule "do not bill for an appointment with no entry in the patient record" is required by the health insurers.
- An audit pointed out that all nine people in technology can read patient records.
- The billing team wrote to the board, without copying the other one, saying that the system "is an outdated monolith".

Write an opinion of up to one page, with what to do in 30 days, in six months, and what is left for later. There is more than one defensible answer.
:::

::: solucao
**What the data says.** These are five different problems with the same nickname. The wait comes from one set of tests. The outages come from releases. The memory comes from a report. Access to patient records is a matter of permission and of law. The letter is a matter of the relationship between teams.

**In 30 days, in any answer.** Restrict the reading of patient records, because people are exposed now and no new architecture is needed for that: permissions in the database, access with a log and a reason. Run the billing report on a separate copy. Measure and shorten the return to the previous version. Take the 30-minute set of tests out of each change's pipeline and run it in parallel or at fixed times.

**Answer A: keep a single unit.** After the 30 days, the run falls to about 15 minutes. The wait, now 55, would fall to about 2, by the formula of this lesson. In real life it falls less, because changes pile up, and even so it changes the day for both teams. The insurers' rule is still protected by a transaction. Review in six months, with the waiting and the outages in hand.

**Answer B: split off patient records.** Not for speed, but for the data. Only 2 of the 60 changes involve patient records together with another subject (there are 9 joint ones, less the 7 of diary and billing). The boundary is good. The price is the insurers' rule: billing comes to require a query to the records service, and someone has to decide what happens when it does not answer. "Hold the billing and try again" is acceptable, because nobody goes without care.

**What cannot be defended.** Splitting diary and billing, which change together 7 times out of 9. Or splitting all three at once to solve a wait that comes from one set of tests.

**The letter.** Do not reply with architecture. Bring the two teams together to read the same data and ask the billing team what it tried to release and could not. The opinion records the pain, "releasing takes almost two hours", and not the accusation.

**Marking criteria (10 points).** Treats the exposure of patient records as urgent and separate from the decision (2). Links the wait to the set of tests (2). Reads the 9 changes by pair, and not only the total (1). Notices what happens to the insurers' rule in each answer (2). Isolates the report without splitting the system (1). Sets a sign and a review date (1). Treats the letter as a sign about a relationship, without exposing anyone (1). Whoever writes "microservices are better for teams" or "a monolith is simpler" without using the data loses half.
:::

## A research project that fits into four months
**Question.** In open systems with a single unit, what share of the delay between a change being ready and going live comes from waiting for the pipeline, and what share comes from other causes?

**Method.** Choose ten open projects with a single release and a public pipeline history. For 200 changes from each, record four times: last alteration of the code, approval, start of the run, release. Separate the delay into review, waiting, run and the decision to release.

**Measures.** The median of each part and the distance between the extremes. How busy the pipeline is by hour of the day. The difference between the observed wait and the one the formula of this lesson predicts.

**Threats.** Open projects have volunteers and different time zones, and review may dominate for that reason. The time of approval is not always the time of the decision. Projects with a complete history are better organised than average. The formula assumes random arrivals; check that before blaming it.

**What would change practice.** If waiting for the pipeline is a small fraction, the most common argument for splitting would be aiming at the wrong part. If it is the largest, the first expense to propose is a better pipeline.

# lembrar
## Today's debate, without taking sides
Three positions divide those who think about this subject, and each rests on something real.

**Start together and split if you need to.** It rests on how hard it is to get boundaries right early. The weakness is the evidence: Fowler himself called what he had to show tentative [@fowler2015].

**Start with a few separate units.** It rests on an observation about people: without a wall, the parts stick together [@tilkov2015]. The weakness is that it demands a knowledge of the subject that hardly anyone has on the first day.

**Write it together and decide later how to release it.** Some recent tools promise that the same code can run as one unit or as several. The promise is described in [aula:micro] and in [aula:modular]. The doubt this lesson adds comes from the first theorem. If two parts share a rule about something that runs out, no tool makes it indifferent where they run. The distance comes back as waiting or as a weaker promise.

All three agree on a point that is seldom mentioned: **what makes it cheap to change your mind is the internal boundary**. Whoever has it can stay, leave or return. What it is worth to postpone a reversible decision is in [aula:reversivel].

## What is still open
::: aberto How far does a single unit limit the number of people?
The Facebook data shows output per person holding level with twenty times more people [@savor2016, p. 5]. It comes from one company, with tools few others have, and the measure is lines of code. In this search, we did not find a study comparing several organisations with the same measure. **How to investigate:** follow ten to twenty growing teams, measuring the wait before the pipeline and the time to a newcomer's first change. **Threat:** those who suffer a great deal split, and drop out of the sample. The ones that remain look like proof that staying together works.
:::

::: aberto How many of a real system's rules force it to talk?
In the benchmark studied by Bailis and colleagues, ten of twelve rules needed no talking [@bailis2014, p. 2]. It is a laboratory benchmark, designed to measure databases. We do not know the proportion in systems for clinics, schools and shops, where many rules live in people's heads or in screens. **How to investigate:** interview the people who run five systems, write the rules as sentences and classify each with the table in [@bailis2014, p. 7]. **What would change this lesson's conclusion:** if hardly any required talking, the gift of the transaction would be worth less than we said.
:::

::: aberto What happens to those who went back, two years later?
The review by Su and colleagues found four cases, all told by those who decided [@su2023, p. 2]. Nobody shows the waiting, the outages and how satisfied people were before and after the return. **How to investigate:** in each case, interview someone who disagreed with the decision and someone who serves the people who use the system. **Threat:** those who disagreed may have left the company, and that is already a finding.
:::

## What to take from this lesson
**Monolith is a number of releases.** Mess, slowness and old code are other subjects.

**A single unit gives three gifts:** shared truth, whole change, single story. List all three before trading them away.

**Rules about what runs out want to live together.** Bread, seats, balances, places. Without talking, the promise breaks. With quotas, sales are lost.

**The queue gives no warning.** With the pipeline 83% busy, the wait is already over an hour and a half.

**Shorten the pipeline before dividing the system.** Then try batches. Then talk about splitting.

**The second copy protects you from the machine. The fast return protects you from the team.** Look at what went down before choosing.

**The same unit can have two roles.** The heavy report does not have to live beside the website.

**Write down the sign that reopens the decision,** with a number, a deadline and the name of whoever is watching.
