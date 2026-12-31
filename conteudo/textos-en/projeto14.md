# ideia
## "Surviving" is two promises, and one of them swallows money on its own
Ramalingam and Vaswani open their study with the same example as this lesson: a transfer that debits in one place and credits in another. They separate two demands that tend to travel together in conversation [@ramalingam2013, p. 4].

::: definicao Observational idempotence and freedom from visible failure
Call a **history** the sequence of requests and answers that someone outside can see. A program is **idempotent to an observer** if every history it produces, crashes and repeated requests included, could also have come from an ideal program that never crashes and never receives the same request twice. It is **failure-free** if, in addition, everything the ideal program would manage to finish, it ends up finishing too.
:::

The difference sounds like philosophy until someone writes the first without the second. Suppose the service notes "I have seen request k1" and only then debits and credits. A crash between debit and credit leaves the request marked. Every repeat will be politely turned away, and no history will ever show two effects. The program is idempotent, and Rosa's 40 have vanished.

The first demand is about *safety*: if it is broken, there is an instant at which you can point to the error. The second is about *progress*: at any instant you can still say "wait a little longer". A payment project needs both, and they call for different kinds of evidence. The lesson's `assert` checks the first at chosen points. The second appears in the lesson without being named: it is the pass of the loop that runs *without* a crash. Remove that pass and, in the scenario that crashes after the commit, Rosa is left with 60 and the receiver with nothing.

## Four questions the project has to keep apart
Whoever presents this project hears four questions that sound alike. Each has a method that answers it best, and no method answers them all.

| Question | Method | What the answer covers |
|---|---|---|
| What happens if it crashes *here*? | fault injection | the real code, at the points exercised |
| Is there *any* sequence that breaks it? | property-based testing and simulation | the real code, over a sample of sequences |
| Does what people *saw* make sense? | history checking | one execution, from the outside |
| Is the design right for *any* number of crashes? | formal model and proof | the design, not the code |

These lines of work have separate origins. Property-based testing was born among Haskell programmers: instead of writing cases you write a law, and the tool draws inputs that try to violate it [@claessen2000]. The targeted fault injection of Alvaro, Rosen and Hellerstein starts from the correct outcome and asks which messages and machines supported it; only those are worth knocking out [@alvaro2015, p. 2]. History checking treats the system as a closed box and looks for an order that explains the answers. And formal specification entered cloud practice when AWS engineers reported subtle defects found in designs that had already been through review and testing [@newcombe2015, p. 3].

Over the past ten years they have mingled. The clearest case is Bornholt and colleagues, validating a storage node for S3: a reference model, property-based testing with crashes and exploration of orderings, each tool on the property where it is strongest [@bornholt2021, p. 2]. That division of labour is what this lesson argues for. The common mistake is to choose *one* method and present its result as though it answered all four questions.

```svg alt="Grid with four methods as rows and four kinds of reach as columns. Fault injection and property reach the real code. History reaches the code and operation. Model reaches every order and any size, but not the code" legenda="Filled circle: the method reaches it. Empty circle with a dash: it does not. No row is complete, and the top two do not replace the bottom one."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="158" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">real</text><text x="158" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">code</text><text x="222" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">every</text><text x="222" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">order</text><text x="292" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">any</text><text x="292" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">size</text><text x="360" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">in</text><text x="360" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">operation</text><rect x="8" y="58" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="82" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">crash injected</text><circle cx="158" cy="77" r="10" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="222" cy="77" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M216 77h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="292" cy="77" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M286 77h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="360" cy="77" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M354 77h12" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="104" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="128" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">property</text><circle cx="158" cy="123" r="10" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="222" cy="123" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M216 123h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="292" cy="123" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M286 123h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="360" cy="123" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M354 123h12" stroke="#a9b7c6" stroke-width="2"/><rect x="8" y="150" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="174" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">history</text><circle cx="158" cy="169" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><circle cx="222" cy="169" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M216 169h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="292" cy="169" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M286 169h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="360" cy="169" r="10" fill="#facc15" stroke="#facc15" stroke-width="2"/><rect x="8" y="196" width="384" height="38" rx="4" fill="#17202c" stroke="none" stroke-width="2" /><text x="18" y="220" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">model</text><circle cx="158" cy="215" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M152 215h12" stroke="#a9b7c6" stroke-width="2"/><circle cx="222" cy="215" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><circle cx="292" cy="215" r="10" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><circle cx="360" cy="215" r="10" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M354 215h12" stroke="#a9b7c6" stroke-width="2"/></svg>
```

## Six people read the word "guaranteed"
The four questions are technical. The people asking them are not. Banco Alameda is fictional, and so are the people. You work beside Iná, who writes the tests.

| Who | What they do | What they take "survives failure" to mean | What they fear |
|---|---|---|---|
| **Iná** | tests the payment | every crash on the list has a measured way back | signing something she has not measured |
| **Valdir** | wrote the publisher | his program does not lose notices | becoming the name of the incident |
| **Valdirene** | looks after the product and promised the date | Monday, 8 am, for everybody | explaining a delay she does not understand |
| **Otacílio** | is the director of payments | nobody is going to ring me | hearing about the problem from the board |
| **Zuleica** | does the daily reconciliation | I am the last one to look | letting a row through |
| **Gisele** | looks after the system at the other institution | if it came twice, the sender is to blame | changing something that has worked for years |

Rosa is not in the table because nobody invited her. She understands one thing only: she paid once, and it must go out once.

Notice that nobody lies when they say "it is guaranteed". Each one guarantees a piece and hears the whole. The word crosses the room without anybody noticing that it changed its meaning on the way. In this project, writing down what was proved is half the work. The other half is getting the sentence to arrive whole at the person who decides.

# imagine
The bridge gets the essential part right: the engineer chooses the load, measures, and signs only for what she measured. It also gets a quieter detail right: the one who measures is not the one who built. In the lesson's program, the `assert` reads the balance from the database, and not from a variable belonging to the payment itself.

The analogy misleads in two places. Concrete is nearly continuous: if the bridge takes 40 tonnes, it probably takes 39. A program offers no such courtesy. It may survive one crash, survive three and fail with two. The second is the lorry. On a bridge the maximum load is known; here what brings things down is a *sequence*, and the number of sequences grows faster than any test calendar.

It hides the ground as well. The signature holds while the soil is what the survey says it is. Our soil is the database, the disk and the operating system, and the part "Break it on purpose" shows that it has given way before.

# preveja
## The guess "if it passes at every crash point, it is right"
The lesson's program tests every crash point and passes. It is tempting to conclude that little is missing before the design can be called proven. Consider a receiver with a modest defect: to save memory, it stores only the *last* key it credited. The publisher delivers whatever is pending and marks the batch at the end. The program below tests every possible crash, in worlds of different sizes.

```python rodar
from itertools import product


def world(payments, crashes):
    outbox, sent, credit, last = (
        list(range(payments)),
        set(),
        0,
        None,
    )
    for crash in [*crashes, None]:
        pending = [k for k in outbox if k not in sent]
        for step, key in enumerate(pending):
            if step == crash:
                break
            if key != last:
                credit += 1
                last = key
        else:
            if crash != len(pending):
                sent.update(pending)
    return credit


print("payments  crashes  worlds  wrong")
for payments in [1, 2, 3]:
    for crashes in [0, 1, 2]:
        cases = list(product(range(payments + 1), repeat=crashes))
        wrong = sum(world(payments, c) != payments for c in cases)
        print(f"{payments:8}  {crashes:7}  {len(cases):6}  {wrong:5}")
```

The first band of the table is the lesson's test: one payment, every crash, no error. The defect exists and is invisible there, because with one key the last one is always the right one. With two payments and one crash it appears. Coverage of the crash points was complete; it was the **world** that was small.

That changes the question to ask in a review. "How many crash points did you test?" is worth less than "what is the smallest world in which each defect you fear can show itself?".

## The size of that world has been measured in real systems
There is good empirical news. Yuan and colleagues drew a sample of 198 severe failures reported by users in five open distributed systems. In 98% of them, three machines or fewer were enough to reproduce the problem [@yuan2014, p. 253]. In 77%, however, it took more than one event, and in 88% of those cases the order mattered [@yuan2014, p. 252]. Alquraan and colleagues looked at 136 failures caused by a split network in 25 systems and landed close by: all reproducible with five machines, 83% with three [@alquraan2018, p. 60].

Read together, the two studies say where to spend the time: few machines, few events, **many orders**. The limit deserves a note. Both samples come from data storage and processing, and contain only failures that somebody reported. Defects that need thirty machines and that nobody understood are not in the tables.

## Three predictions that experienced people get wrong
**"The danger is on the main path."** Among the 48 catastrophic failures in Yuan's sample, 92% came from the wrong handling of an error that the program *had* signalled. In 35%, the handler was an empty block, a full stop triggered by an exception that was too general, or a comment along the lines of "fix later" [@yuan2014, p. 250]. The code that looks after failure is the least executed of all.

**"We already have unit tests for retries."** Stoica and colleagues examined eight open Java applications. Only between 0.1% and 0.5% of the unit tests had any mechanism for injecting a passing error, and most of those only checked whether the exception was caught [@stoica2024, p. 2].

**"The test has been passing for months, so it is good."** Goldstein and colleagues interviewed 31 people at a financial firm that uses property-based testing in earnest. One observation: developers may not question a property that never finds a defect, even while admitting they should [@goldstein2024, p. 9]. It is a single firm, with mostly satisfied volunteers, as the authors warn. The observation is uncomfortable all the same, because a test that has never flagged anything has two explanations, and only one is good.

# rodar
## Test the test: break the program on purpose and see who notices
How do you know whether a set of crashes is any good? Damage the program in a known way and count how many crashes give it away. The technique is called *mutation testing*, and here it measures the experiment, not the payment.

The program below has six versions. The correct one is the lesson's design. Four have one classic mistake each: the key is stored before the debit; the debit is stored without the notice; the publisher marks before delivering; the receiver has no memory. The sixth is cleverer: the receiver remembers the key until it sees the first repeat and then deletes it, assuming no other will come. The clock counts steps, and the crash happens at a numbered step rather than at a named place.

```python rodar
from itertools import combinations as choices


class Crash(Exception):
    pass


def run(version, crashes, keys):
    disk = {
        "balance": 100,
        "paid": set(),
        "outbox": [],
        "sent": set(),
    }
    credit, seen, clock = {}, set(), [0]

    def step():
        clock[0] += 1
        if clock[0] in crashes:
            raise Crash

    def pay(key):
        step()
        if key in disk["paid"]:
            return
        if version == "loose debit":
            disk["paid"].add(key)
            step()
        disk["balance"] -= 10
        disk["paid"].add(key)
        if version == "loose notice":
            step()
        disk["outbox"].append(key)

    def publish():
        for key in disk["outbox"]:
            if key in disk["sent"]:
                continue
            step()
            if version == "marks first":
                disk["sent"].add(key)
                step()
            if version == "no memory" or key not in seen:
                credit[key] = credit.get(key, 0) + 10
                seen.add(key)
            elif version == "forgets early":
                seen.discard(key)
            step()
            disk["sent"].add(key)

    while True:
        try:
            for key in keys:
                pay(key)
            publish()
            return disk["balance"], credit
        except Crash:
            continue


VERSIONS = [
    "correct",
    "loose debit",
    "loose notice",
    "marks first",
    "no memory",
    "forgets early",
]


def right(version, crashes, keys):
    balance, credit = run(version, crashes, keys)
    return balance == 100 - 10 * len(keys) and credit == {c: 10 for c in keys}


def compare():
    print(f"{'version':14}{'no crash':>10}{'1 crash':>10}{'2 crashes':>10}")
    for version in VERSIONS:
        row = [version]
        for how_many in [0, 1, 2]:
            cases = [set(q) for q in choices(range(1, 13), how_many)]
            bad = sum(not right(version, q, ["k1", "k2"]) for q in cases)
            row.append(f"{bad}/{len(cases)}")
        print(f"{row[0]:14}{row[1]:>10}{row[2]:>10}{row[3]:>10}")


compare()
```

Read it by column. **With no crash, the six versions are identical**: the good-day test cannot tell right from wrong. With one crash, four defects appear, each at 2 of the 12 instants. The sixth version passes every single crash and only falls with two. Anyone who stops at the middle column approves a receiver that credits twice on the third delivery.

Notice the change of method too. The lesson chose three points and named them. Here the crash may happen at *any* step, and nobody had to imagine where. When the number of steps is small, enumerating beats good taste.

## Thursday, 4 pm: a defect nobody has proved exists
The launch is on Monday. The sixth version in the table has now passed every test with a single crash. Iná shows Valdirene the screen: "this receiver credits twice on the third delivery, and our tests on Wednesday would have approved it".

Valdirene asks the right question: "is the real receiver like that?". Iná does not know. The code belongs to Gisele's institution, and the contract says only that it "handles duplicates".

"Then we have not found a defect", says Valdirene. "We have found a doubt."

Both are right. The doubt has a size, and it can be worked out. Suppose 900,000 payments a month, with one repeated delivery in every 2,000. How many reach a third?

```python rodar
payments, repeats, value = 900_000, 1 / 2000, 180
for name, again in [("independent crashes", 1 / 2000), ("crashes that come together", 1 / 20)]:
    cases = payments * repeats * again
    print(f"{name:<27} {cases:5.1f} a month, {cases * value:6.0f} pounds")
```

The difference between one case every four months and twenty-two a month lies in one assumption: whether a repetition makes the next more likely. Crashes tend to come together, because the cause is still there, as in [aula:catalogopadroes]. Valdirene was hoping to hear "it is rare". She heard "it depends on this, and this we have not measured".

### The message from three weeks ago
Valdir, who had been quiet, opens the team channel and reads out what he wrote at the start of the month: "I think the partner forgets the key after a while. Does anyone know?". Sixty people in the channel. No reply. He assumed that if it mattered, somebody would say so.

There is a temptation here: to ask why he did not insist. The more useful question is why a doubt about money had nowhere to go except a channel with sixty people in it. Iná writes in the record: "risk raised by Valdir on the 4th". It is credit, and it is true. If she wrote "discovered by the tests", he would think twice next time.

One experiment helps to understand the silence, and to be wary of sudden courage. Park, Im and Keil studied when people report bad news about a technology project. Their willingness changed with whose fault it was, and could **rise** when the fault lay with an outside supplier [@park2008]. We read the abstract. Notice how the conversation was already heading that way: "it is Gisele's problem". It may be. The vague contract was signed by both sides.

### Four ways out for Monday
| Way out | What it gains | What it costs, and whom |
|---|---|---|
| Launch as it is | the date | if the doubt is real, up to about £4,000 a month goes out twice, and part of it does not come back |
| Postpone for two weeks | time for the answer and the repair | Valdirene cancels with the board; the team loses credit over something that may not exist |
| Launch for everybody, with a catch that holds the third delivery | the date, and no double credit by that route | the catch was written last night, and nobody has yet broken it on purpose |
| Launch for 5% of accounts, up to £200 a payment, with the catch | the date, on a smaller scale; and whatever goes wrong can be handled | a launch with no party, and somebody to look at every payment held |

The catch deserves a second reading, because it is this lesson's first definition with people inside it. Holding the third delivery protects **safety**: nobody receives twice. And it harms **progress**: that payment stands still until a person checks. With 5% of accounts, the pessimistic sum gives about one case a month. Someone like Rosa will wait, and needs to read on the screen that the payment is being checked, instead of "error".

Iná does not choose. She recommends, and writes to Valdirene and Otacílio together, so that neither hears the other's version:

"I recommend launching on Monday for 5% of accounts, up to £200. We have proved every case with one crash on our side. We do not know whether the partner remembers the key after the first repetition. If it does not, the worst sum gives 22 double payments a month with all the accounts, and one with 5%. The catch prevents that and holds the payment until somebody checks. I asked Gisele today. I will widen the launch when the answer comes with a test. I need a yes from both of you by noon tomorrow."

Otacílio replies with one line: "why am I only hearing about this today?". It is a fair question, and the answer was fair too: "because we only ran the test that shows it today. The doubt had existed since the 4th and did not reach anyone who could ask the partner". He signs. So does Valdirene, without hiding that she would have preferred the party.

### Luck cannot become a method
On Tuesday, Gisele replies. Her system remembers the key for good after a repetition. What it forgets is any key more than 24 hours old. **The imagined defect did not exist, and another one, next to it, did.** Valdir had been right almost word for word. The publisher gained a limit: a notice more than 20 hours old is not sent again; it is queried.

Now imagine the other story. They launch for everybody on Monday, and chance helps: in three months, no notice goes past a day. What does the company learn about Iná? That she exaggerates.

Dillon, Tinsley and Rogers tested that judgement. They wrote the case of a space mission manager who skips a review and decides not to investigate an unlikely and serious problem. The decisions were identical, and the ending changed: success, failure, or a fault that only luck kept from being fatal. Among 24 NASA managers and 178 students, his ability to decide got 4.7 for the success, 4.4 for the near miss and 3.8 for the failure, on a scale up to 7. The first two marks could not be told apart with confidence [@dillon2006, p. 12, 13 and 16]. It is a conference paper, with one case on paper. The defence it suggests is cheap: **judge the decision by what was known on Thursday**, and so write down on Thursday what was known.

## Enumeration stops fitting; drawing at random does not
With $n$ steps and $k$ crashes there are $\binom{n}{k}$ scenarios. Twelve steps and two crashes give 66. Two hundred steps and four crashes exceed 64 million, and that is without counting the order of messages. At that size, drawing at random looks like giving up. Majumdar and Niksic showed why it is not, with a short argument [@majumdar2018, p. 46:4].

::: teorema A few random draws cover many targets
Let $m$ be the number of situations you want to exercise, and suppose that a randomly drawn test exercises each one with probability at least $p$. If
$$ N \ge \frac{\ln m + \ln (1/\varepsilon)}{p}, $$
then $N$ independent tests exercise *all* $m$ situations with probability at least $1 - \varepsilon$.
:::
::: demonstracao
Fix one situation. The chance that a test does not exercise it is at most $1-p$, and the chance that none of the $N$ does is at most $(1-p)^N \le e^{-pN}$. The chance that *some* of the $m$ is left out is at most the sum: $m\,e^{-pN}$. With the $N$ in the statement, $e^{-pN} \le \varepsilon/m$, and the sum does not exceed $\varepsilon$.
:::

The number of situations enters through the logarithm. What is expensive is a small $p$. Everything therefore depends on showing that each interesting situation is not rare, and that is what the authors did for network partitions: the known defects they examined called for separating two or three roles, and not for choreographing the whole fleet [@majumdar2018, p. 46:3].

One case can be checked by hand. We want to separate *every pair* of machines in some test. In each cut, a coin decides which side each machine falls on, so $p = 1/2$ for any pair. After $N$ cuts, each machine has a code of $N$ bits, the side it was on in each cut. A pair was never separated if, and only if, the two codes are equal.

```python rodar
import math
import random


def draws_for(pairs, risk):
    return math.ceil(math.log2(pairs / risk))


def separated_all(machines, draws, dice):
    codes = {dice.getrandbits(draws) for _ in range(machines)}
    return len(codes) == machines


def table():
    dice = random.Random(14)
    print("machines  pairs  possible cuts  draws  separated all")
    for n in [3, 5, 10, 30]:
        pairs = n * (n - 1) // 2
        s = draws_for(pairs, 0.01)
        good = sum(separated_all(n, s, dice) for _ in range(20_000))
        print(f"{n:8}  {pairs:5}  {2 ** (n - 1) - 1:13,}  {s:5}  {good / 20_000:13.1%}")


table()
```

With 30 machines there are 536 million possible two-sided cuts. Sixteen, drawn at random, separate all 435 pairs more than 99% of the time. The output sits a little above the promised 99% because the theorem's sum counts some coincidences more than once.

```svg alt="Four machines, A to D, and three random cuts. In each cut a machine falls on the blue or the yellow side. The codes are A 011, B 001, C 110 and D 001. B and D have the same code" legenda="Each column is a random cut. Read each machine's code along its row. B and D have equal codes: none of the three cuts separated them. A fourth cut has a one in two chance of fixing that."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="130" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">cut 1</text><text x="205" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">cut 2</text><text x="280" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">cut 3</text><text x="362" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">code</text><text x="40" y="65" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="104" y="40" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="130" y="64" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="179" y="40" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="205" y="64" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="254" y="40" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="280" y="64" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><text x="362" y="64" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">011</text><text x="40" y="111" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><rect x="104" y="86" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="130" y="110" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="179" y="86" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="205" y="110" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="254" y="86" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="280" y="110" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><text x="362" y="110" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">001</text><text x="40" y="157" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="104" y="132" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="130" y="156" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="179" y="132" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="205" y="156" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><rect x="254" y="132" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="280" y="156" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><text x="362" y="156" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">110</text><text x="40" y="203" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">D</text><rect x="104" y="178" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="130" y="202" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="179" y="178" width="52" height="36" rx="4" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="205" y="202" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">0</text><rect x="254" y="178" width="52" height="36" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="280" y="202" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1</text><text x="362" y="202" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">001</text><path d="M388 104h6v92h-6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="248" font-size="15" fill="#fb8b8b" text-anchor="middle">B and D were never separated</text></svg>
```

::: limite What the theorem does not say
It speaks of *exercising the situation*, and not of finding the defect. If the test separates the right two machines and nobody checks the balance, it went past for nothing. The authors leave the checking to whoever is testing [@majumdar2018, p. 46:3]. And the sum assumes that the defect fits the situations listed. For sequences of messages, Ozkan and colleagues have a similar guarantee in terms of the *depth* of the defect, meaning how many events have to fall in a certain order: the chance per run is at least $1/(w^2 n^{d-1})$, with $n$ events, at most $w$ of them concurrent, and depth $d$ [@ozkan2018, p. 160:1]. The exponent $d-1$ charges heavily for deep defects.
:::

## What a month without defects is worth
Chance can also measure confidence. Suppose each payment fails with probability $p$, independently, and that you observe $n$ with no failure. To claim with 95% confidence that $p$ is below some value, you need $(1-p)^n \le 0.05$.

```python rodar
import math

print("defect appears in     clean tests for 95%")
for one_in in [100, 10_000, 1_000_000]:
    n = math.ceil(math.log(0.05) / math.log(1 - 1 / one_in))
    print(f"1 in {one_in:>12,}   {n:>17,}")
```

The number grows as $3/p$. To support "fewer than one defect in a million" by observation alone takes almost 3 million payments with no error at all, *under the same conditions* as production. Littlewood and Strigini took the reasoning to its end: with no other evidence, after a time $t$ without failures, the chance of going another time $t$ without failures is 50% [@littlewood1993, p. 7]. Observation cannot reach very high demands. You need evidence of another origin: a simple design, a proof, an independent reconciliation.

## The pretend crash and the real one
The lesson's `Crash` is an exception. An exception is a *polite* way to stop: Python still runs `finally`, `with` and `except` on the way out. A killed process runs nothing. The next program uses both ways in the same function and then reads the file from another process.

```python rodar
import os
import sqlite3


def pay(path, die):
    bank = sqlite3.connect(path)
    bank.execute("UPDATE account SET status = 'busy'")
    bank.commit()
    try:
        bank.execute("UPDATE account SET balance = balance - 40")
        die()
        bank.commit()
    finally:
        bank.rollback()
        bank.execute("UPDATE account SET status = 'free'")
        bank.commit()


def exception():
    raise RuntimeError("pretend crash")


def killed_process():
    os._exit(9)


for name, die in [
    ("exception", exception),
    ("killed process", killed_process),
]:
    path = f"{name.split()[0]}.db"
    with sqlite3.connect(path) as bank:
        bank.execute("CREATE TABLE account (balance INTEGER, status TEXT)")
        bank.execute("INSERT INTO account VALUES (100, 'free')")
    child = os.fork()
    if child == 0:
        try:
            pay(path, die)
        except RuntimeError:
            os._exit(1)
    os.waitpid(child, 0)
    print(
        f"{name:15}",
        sqlite3.connect(path).execute("SELECT * FROM account").fetchone(),
    )
```

The balance is right in both cases, because the database undoes the transaction by itself when somebody reopens the file. The status is not. With the exception, the clean-up in `finally` frees the account. With the killed process, it stays busy for ever. A test made only of exceptions approves any code that depends on clean-up, which is exactly the code that a real crash punishes.

Even this test has one more step above it. Killing the process does not erase what the operating system has already received and not yet put on disk. A power cut does. And the lesson's program uses `:memory:`, a database with no file: it can say nothing about durability, and the project you hand in has to state that.

# linhas
## The property is written before the test
Each line of the lesson's program makes sense once you say what it protects. For each key $k$ of amount $v_k$, call $P_k$ the committed debit, $C_k$ the number of credits made at the receiver and $S$ Rosa's balance, which started at $S_0$. The project promises four things:

1. **One effect:** $C_k \le 1$, always.
2. **No invention:** $C_k \le P_k$, always. Nobody receives what did not leave.
3. **Conservation:** $S + \sum_k v_k C_k + \sum_k v_k (P_k - C_k) = S_0$, always. The second sum is the money in transit.
4. **Completion:** if $P_k = 1$ and the crashes stop, then $C_k = 1$ at some point.

The first three are about safety, and the fourth is about progress. Writing the third forces you to name whatever is on its way. Many end-of-day reconciliations report a difference only because nobody gave it that name.

## A weak judge approves a strong defect
What decides whether a test has passed is the **oracle**. Barr and colleagues devoted a whole survey to it, because generating inputs has become cheap and saying which output is the right one remains costly [@barr2015, p. 1]. The program compares three oracles faced with five possible endings, with one request repeated and another not.

```python rodar
def sum_matches(balances, requests):
    return sum(balances.values()) == 300


def nobody_negative(balances, requests):
    return min(balances.values()) >= 0


def same_as_model(balances, requests):
    model = {"Ana": 100, "Rosa": 100, "Davi": 100}
    for payer, payee, amount in {p[0]: p[1:] for p in requests}.values():
        model[payer] -= amount
        model[payee] += amount
    return balances == model


requests = [
    ("k1", "Rosa", "Davi", 40),
    ("k1", "Rosa", "Davi", 40),
    ("k2", "Ana", "Davi", 10),
]
outcomes = {
    "right": {"Ana": 90, "Rosa": 60, "Davi": 150},
    "money vanished": {"Ana": 90, "Rosa": 60, "Davi": 110},
    "paid twice": {"Ana": 90, "Rosa": 20, "Davi": 190},
    "wrong account": {"Ana": 130, "Rosa": 60, "Davi": 110},
    "nothing happened": {"Ana": 100, "Rosa": 100, "Davi": 100},
}
print(f"{'':18}sum   negative  model")
for name, balances in outcomes.items():
    marks = [
        "pass" if f(balances, requests) else "flags"
        for f in (sum_matches, nobody_negative, same_as_model)
    ]
    print(f"{name:18}{marks[0]:6}{marks[1]:10}{marks[2]}")
```

The sum, which is the most popular check, only catches money that evaporates. Paying twice preserves the sum: more left Rosa and more reached Davi. Swapping the account preserves it as well. And "nothing happened" passes the first two columns, because a system that is standing still never violates safety. The **reference model**, a program so plain that it fits in five lines and ignores crashes, flags all four.

The S3 node uses this idea at scale. The model of an entire storage tree is a key-value table in memory, and all the models add up to about 1% of the size of the code [@bornholt2021, p. 2]. At the firm studied by Goldstein, comparing against a model was also the most widely used kind of property [@goldstein2024, p. 6].

There is a precaution that the program reveals in the model's own lines: it groups the requests by key. The model has to know what a repeat is. If you copy the program's own logic into it, the two go wrong together.

## Finding the sequence is half; shrinking it is the other half
A property-based testing tool draws sequences until one breaks the law and then **shrinks** it. The sequence it drew is hard to read; the shrunk one tells a story. The program tests a payment with a refund and a decision that looks harmless: on refunding, it removes the key from the list of paid ones.

```python rodar
import random


def program(steps):
    balance, paid = 100, set()
    for action, key in steps:
        if action == "pay" and key not in paid:
            balance -= 10
            paid.add(key)
        elif action == "refund" and key in paid:
            balance += 10
            paid.discard(key)
    return balance


def model(steps):
    paid, refunded = set(), set()
    for action, key in steps:
        if action == "pay":
            paid.add(key)
        elif key in paid:
            refunded.add(key)
    return 100 - 10 * len(paid - refunded)


def fails(steps):
    return program(steps) != model(steps)


def shrink(steps):
    n = 0
    while n < len(steps):
        smaller = steps[:n] + steps[n + 1 :]
        steps, n = (smaller, 0) if fails(smaller) else (steps, n + 1)
    return steps


def search(size):
    dice = random.Random(7)
    for attempt in range(1, 1000):
        steps = [
            (
                dice.choice(["pay", "refund"]),
                dice.choice(["k1", "k2", "k3"]),
            )
            for _ in range(size)
        ]
        if fails(steps):
            return attempt, steps


attempt, steps = search(12)
print("failed on attempt", attempt, "with", len(steps), "steps")
for action, key in shrink(steps):
    print(" ", action, key)
```

Twelve steps become three, and the story is a good one: pay, refund, and receive the *first* request again, delayed in some queue. The program forgot the key and debited once more. That is why the lesson's table keeps `refunded` as a status instead of deleting the row.

The shrinking done here is the plainest kind: remove a step, see whether it still fails, repeat. The result is minimal in a precise sense: no step can be removed *on its own*. There is no guarantee that it is the smallest failure in existence. Hughes, one of the authors of QuickCheck, tells why this matters. At Klarna, a Swedish invoicing company for online shops, database files were corrupted from time to time. A specialist spent six weeks investigating, and the best theory involved files of around 1 GB. With calls drawn in parallel and then shrunk, two defects appeared in about ten minutes of testing each, with at most *one* record in the database and five or six calls [@hughes2016, p. 15]. The size of the file was a coincidence. The short sequence showed what mattered.

In the S3 node, the first sequence that revealed one of the defects had 61 operations, with nine crashes. Shrunk, it was left with six operations and one crash [@bornholt2021, p. 7].

## Checking what people saw
The tests above open the system up and read the balance from inside. A customer cannot do that. They have a **history**: when they asked, when they heard the answer and what it said. A history is acceptable if there is *some* order of the operations that respects real time and explains every answer. This is linearisability, covered in [aula:cap] and in [aula:quorum].

What makes payments hard here is the operation with no answer. You cannot assume that it failed, nor that it happened. The way out is to tell the truth: it began at one instant and was *never observed to end*. The checker is free to fit it in at any moment after its start, or at none.

```python rodar
FOREVER = 10**9


def explain(history, balance=100):
    def attempt(left, balance):
        if all(end == FOREVER for _, _, end, _ in left):
            return []
        limit = min(end for _, _, end, _ in left)
        for op in left:
            name, start, end, amount = op
            if start > limit:
                continue
            rest = [o for o in left if o is not op]
            if name == "pay":
                back = attempt(rest, balance - amount)
            elif amount == balance:
                back = attempt(rest, balance)
            else:
                continue
            if back is not None:
                return [f"{name} {amount}", *back]
        return None

    return attempt(history, balance)


histories = {
    "all answered": [("pay", 0, 2, 40), ("read", 3, 4, 60)],
    "stale read": [("pay", 0, 2, 40), ("read", 3, 4, 100)],
    "no answer, read 60": [
        ("pay", 0, FOREVER, 40),
        ("read", 3, 4, 60),
    ],
    "no answer, read 100": [
        ("pay", 0, FOREVER, 40),
        ("read", 3, 4, 100),
    ],
    "went back in time": [
        ("pay", 0, FOREVER, 40),
        ("read", 3, 4, 60),
        ("read", 5, 6, 100),
    ],
}
for name, history in histories.items():
    order = explain(history)
    print(f"{name:22} {'no order explains it' if order is None else order}")
```

Read the last three lines. A payment with no answer fits a reading of 60 and also one of 100: neither accuses the system. But reading 60 and *then* reading 100 has no explanation. The first reading settled that the payment happened, and it cannot unhappen. Anyone who treats silence as failure would accuse the first of those histories, which is innocent.

```svg alt="Timeline with three bands. A payment of 40 begins and has no end, drawn with an open right edge. One reading returns 60 and another, later, returns 100. The second reading is marked with an X" legenda="The open bar may take effect at any point to the right of its start. The reading of 60 forces the effect to come before it. So the later reading of 100 does not fit into any order."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M20 206H384" stroke="#a9b7c6" stroke-width="2"/><path d="M388 206l-9-5v10z" fill="#a9b7c6"/><text x="372" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">time</text><text x="20" y="24" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">pay 40</text><path d="M380 34H30v28H380" fill="#3a3213" stroke="#facc15" stroke-width="2.5"/><path d="M380 34V62" stroke="#facc15" stroke-width="2" stroke-dasharray="3 5"/><text x="205" y="54" font-size="15" fill="#facc15" text-anchor="middle">no answer: may take effect at any time</text><rect x="140" y="92" width="80" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="180" y="112" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">read 60</text><rect x="280" y="144" width="80" height="30" rx="4" fill="#3b1f24" stroke="#fb8b8b" stroke-width="2" /><text x="320" y="164" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">read 100</text><path d="M140 88V206" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><path d="M368 146l14 24M382 146l-14 24" stroke="#fb8b8b" stroke-width="4"/><text x="134" y="190" font-size="15" fill="#34d399" text-anchor="end">already took effect</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M30 206H140"/></circle></svg>
```

The program tries every order, and that has a price. Deciding whether an arbitrary history is linearisable is an NP-complete problem, a result by Gibbons and Korach that Lowe takes up when comparing algorithms; with a plain register and a fixed number of processes there is a fast algorithm [@lowe2016, p. 3]. For transactions, Biswas and Enea showed that some weak levels can be checked in polynomial time, and that checking snapshot isolation is NP-complete in general [@biswas2019, p. 1].

The practical answer from Kingsbury and Alvaro was to change the question. In the Elle checker, the operations are chosen so as to leave a trail, for instance appending a unique number to a list. Whoever reads the list learns who came before whom, and looking for an anomaly becomes looking for a cycle in a graph, in linear time [@kingsbury2020, p. 278]. There is a design lesson in that: **a system whose effects leave an identity is easier to verify**. The key that travels with each credit serves the receiver, and also whoever audits.

## The small model that visits everything
Tests of code stop at the sample. A **model** describes only the decisions: which states exist and which steps are allowed in each. Because it is small, a machine visits *every* reachable state. The program does that for one payment, breadth first, so the first error found is also the shortest.

```python rodar
from collections import deque


def neighbours(state, remembers, together):
    fact, notice, seen, sent, credit = state
    if fact == "new":
        yield (
            "commit",
            ("paid", True, seen, sent, credit) if together else ("half", False, seen, sent, credit),
        )
    if fact == "half":
        yield "notify", ("paid", True, seen, sent, credit)
        yield "crash", ("paid", False, seen, sent, credit)
    if notice and not sent:
        yield (
            "deliver",
            (
                fact,
                notice,
                True,
                sent,
                credit if seen and remembers else credit + 1,
            ),
        )
    if seen and not sent:
        yield "mark", (fact, notice, seen, True, credit)


def explore(remembers=True, together=True):
    start = ("new", False, False, False, 0)
    before, queue = {start: None}, deque([start])
    while queue:
        state = queue.popleft()
        exits = list(neighbours(state, remembers, together))
        stuck = not exits and state[4] != 1
        if state[4] > 1 or stuck:
            path = []
            while before[state]:
                action, state = before[state]
                path.insert(0, action)
            return f"{'stuck with no credit' if stuck else 'double credit'}: {', '.join(path)}"
        for action, new in exits:
            if new not in before:
                before[new] = (action, state)
                queue.append(new)
    return f"{len(before)} states, none bad"


print("complete: ", explore())
print("no memory:", explore(remembers=False))
print("no outbox:", explore(together=False))
```

The crash hardly appears in the text of the model. Stopping between `deliver` and `mark` is, from the design's point of view, not having done `mark` yet. Since `deliver` is still allowed, repetition is already there, *with no limit on how many times*. Only in the design without an outbox does the crash need a step of its own, because there it destroys information that lived only in memory.

The model also found an error of another family. "Stuck with no credit" breaks no safety rule. It is a state with no exit, and it only shows up because the program asks whether every final state is a good final state.

People who do this in earnest use a dedicated language. The passage below is in TLA+, for reading; it is not run here.

```tla
---- MODULE Payment ----
EXTENDS Naturals
CONSTANT Keys
VARIABLES paid, notice, seen, sent, credit

Init == /\ paid = {} /\ notice = {} /\ seen = {} /\ sent = {}
        /\ credit = [k \in Keys |-> 0]

Commit(k) == /\ k \notin paid
             /\ paid' = paid \cup {k}
             /\ notice' = notice \cup {k}
             /\ UNCHANGED <<seen, sent, credit>>

Deliver(k) == /\ k \in notice \ sent
              /\ credit' = IF k \in seen THEN credit
                           ELSE [credit EXCEPT ![k] = @ + 1]
              /\ seen' = seen \cup {k}
              /\ UNCHANGED <<paid, notice, sent>>

Mark(k) == /\ k \in seen \ sent
           /\ sent' = sent \cup {k}
           /\ UNCHANGED <<paid, notice, seen, credit>>

Next == \E k \in Keys : Commit(k) \/ Deliver(k) \/ Mark(k)
OneEffect == \A k \in Keys : credit[k] <= 1
====
```

Notice that `Commit` changes `paid` and `notice` in the same step: that is the outbox. And `Deliver` changes `credit` and `seen` in the same step: that is the receiver's transaction. The two places where the design demands atomicity are in plain view. In the code they sit dozens of lines apart.

## The proof that holds for any number of crashes
Visiting states covers one key, or three, or five. A proof by induction covers them all. It follows the usual method: find a statement that holds at the start and that no step can spoil.

::: teorema Safety of the design
In the model above, with any set of keys and any number of repeats and crashes, $C_k \le 1$, $C_k \le P_k$ and conservation always hold.
:::
::: demonstracao
Write $A_k$, $V_k$ and $E_k$ for "there is a notice", "the receiver has seen it" and "it is marked", each worth 0 or 1. The statement that is preserved is
$$ I:\quad A_k = P_k, \qquad C_k = V_k, \qquad V_k \le A_k, \qquad E_k \le V_k \qquad \text{for every key } k. $$
**Start.** Everything is zero, and $I$ holds.

**Commit(k).** It only occurs with $P_k = 0$. By $I$, $A_k = 0$, and therefore $V_k = C_k = E_k = 0$. After the step, $P_k = A_k = 1$ and the rest has not changed. $I$ holds.

**Deliver(k).** It only occurs with $A_k = 1$. If $V_k = 1$, nothing changes. If $V_k = 0$, then $C_k = 0$, and the step turns both into 1 together. $V_k = 1 \le A_k$ still holds. $I$ holds.

**Mark(k).** It only occurs with $V_k = 1$, and sets $E_k = 1$. $I$ holds.

**Crash.** It changes no stored value, since each step is a transaction: either it happened in full or it did not happen. $I$ holds.

From $I$ comes $C_k = V_k \le A_k = P_k \le 1$, which is the first two promises. For the third, note that only `Commit` alters $S$, subtracting $v_k$ in the same step that turns $P_k$ into 1. So $S = S_0 - \sum_k v_k P_k$, and conservation is a rewriting of that equality.
:::

::: teorema Completion
If from some instant on there are no more crashes, the publisher keeps running and every delivery attempted is eventually answered, then every key with $P_k = 1$ reaches $C_k = E_k = 1$.
:::
::: demonstracao
By $I$, $P_k = 1$ gives $A_k = 1$. While $E_k = 0$, `Deliver(k)` is allowed, and the publisher, which goes through the unmarked ones, ends up performing that step. Then $V_k = 1$, which never goes back to 0. Now `Mark(k)` is allowed and stays so until it happens. When it happens, $E_k = 1$, and by $I$ we have $C_k = V_k = 1$.
:::

The gain over testing is the word *any*. The price is in the assumptions, and they deserve to be listed out loud, because each one is a way for the project to fail with the proof intact:

| The proof assumes | It becomes false when |
|---|---|
| each step is atomic and durable | the database or the disk breaks its promise |
| the receiver credits and remembers in a single step | its memory lives somewhere else, or expires |
| the key identifies one intention | the app creates a new key at every tap |
| the crashes stop and the publisher comes back | nobody notices that it is standing still |

## The bridge between model and code
The theorem is about the model. Who guarantees that the program behaves like it? One affordable bridge is **trace validation**: the program records each step it took, and a checker sees whether the model would allow that sequence.

```python rodar
def allowed(state, action):
    paid, seen, sent = state
    if action == "commit" and not paid:
        return (True, seen, sent)
    if action == "deliver" and paid and not sent:
        return (paid, True, sent)
    if action == "mark" and seen and not sent:
        return (paid, seen, True)
    return None


def check(trace):
    states = {}
    for n, (action, key) in enumerate(trace, 1):
        new = allowed(states.get(key, (False, False, False)), action)
        if new is None:
            return f"line {n}: the model does not allow {action} {key}"
        states[key] = new
    return f"{len(trace)} lines accepted"


with_crash = [
    ("commit", "k1"),
    ("deliver", "k1"),
    ("deliver", "k1"),
    ("mark", "k1"),
]
marks_first = [
    ("commit", "k1"),
    ("mark", "k1"),
    ("deliver", "k1"),
]
left_behind = [
    ("commit", "k1"),
    ("deliver", "k1"),
    ("mark", "k1"),
    ("commit", "k2"),
]
for name, trace in [
    ("with crash", with_crash),
    ("marks first", marks_first),
    ("k2 stuck", left_behind),
]:
    print(f"{name:12}", check(trace))
```

The first line has a crash in the middle and is accepted, because the model allows delivering twice. The second is refused at the exact line where the code left the design. The third shows the limit: `k2` was committed and abandoned, and the trace is accepted, because every step taken was legal. The trace proves that the program did nothing forbidden *in this execution*. It does not prove that it did what it should.

Cirstea and colleagues applied the technique to several distributed programs and found differences between code and specification in all of them. They also warn that a trace with little information may be accepted by mistake [@cirstea2024, p. 11]. Howard and colleagues took the idea into the continuous integration of a production system, with 63 thousand lines of C++, and found six subtle defects before they reached customers [@howard2024, p. 1]. The model explored orders of magnitude more states than the tests of the code [@howard2024, p. 9].

## What the Brazilian rules ask for, line by line
The texts below were read in the version in force on 26 December 2026, on the rules portal of the Banco Central do Brasil, the country's central bank. They bind the institutions that each rule reaches; confirm with your legal team whether yours is one of them.

**Recognising a repeat is a written duty.** The regulation of SPI, the system that settles Pix (Brazil's instant payments), defines idempotence as the principle by which an operation may be repeated many times with the same result (article 2, XVII). And it places on direct and indirect participants the duty to prepare their systems for that, handling duplicate requests *by repeating the earlier answer* (article 17, IV) [@bcb195]. Compare it with the code: `INSERT OR IGNORE` avoids the second effect, but the lesson does not store the answer. The rule asks for both.

**Received is not settled.** The successful-send code confirms that the message was recorded and *will be* processed (article 35). An order that exceeds the maximum time is rejected by the system (article 42). Once settled, it is irrevocable and unconditional (article 40) [@bcb195]. These are three different answers, and only the second and the third end the doubt. That is why `pending` has to be a stored status.

**Undoing is another payment, with conditions.** A refund presupposes a balance in the account of whoever received, and must begin within 90 days (article 41-A). The special mechanism covers operational failure in a participant's systems (article 41-B, II), and excludes from that case a Pix correctly initiated and credited for the amount indicated (article 41-B, § 3) [@bcb1]. For the project, the consequence is harsh: a double credit caused by your publisher may have no way back, if the money has already left the account. The defence that counts is the one that comes before.

**There is a test with a number.** To access the directory of Pix keys directly, an institution goes through functional tests and then a capacity test: at least one thousand, 2 thousand or 4 thousand queries a minute, depending on the number of accounts, for ten minutes (articles 6 and 23) [@bcbin508]. It is evidence of throughput, not of crashes.

**The crash test comes in through the report.** Resolution CMN 4.893, as amended in December 2025, requires the annual report to include the results of the continuity tests, with scenarios of unavailability caused by incidents (article 8, § 1, IV) [@cmn4893]. Resolution BCB 85 carries an equivalent rule for payment institutions and others that it lists [@bcb85]. The text asks for the result and does not say which method to use. Whoever arrives with the crash points, the matrix of planted defects and the assumptions of the proof has something to attach.

### The sentence in the contract that both sides signed
The duty to repeat the previous answer is written in the regulation. In the contract between the two institutions, it became "handles duplicates". Each side read what suited it, without noticing that it was a reading.

Iná could open the conversation with the article in her hand. She would be right, and Gisele would answer through the legal department, in thirty days. Gisele also has a good reason to close up: her system serves forty institutions, it has worked for years, and the last time somebody "was only asking" it ended in an audit.

The message that went out was a different one: "Gisele, while testing **our** side, we found that the result depends on how long you remember a key. Today we cannot answer that for our director. May we send the same test payment three times, one hour and 25 hours apart? I will send you the results first".

The request is small, begins with their own gap and promises that she will not be caught by surprise. It also has a cost. If the test shows a defect on the other side, Iná will have given the partner a few days to explain itself before warning other institutions. She agreed the time limit beforehand, two days, and told Gisele that the risk would be reported with or without a reply. Courtesy with a deadline is different from an agreed silence.

# quebre
## Four tools looked at the same place and did not see it
TigerBeetle is a database made for accounting: it stores accounts and transfers, and almost nothing else. It is tested with uncommon dedication. A simulator reproduces a whole group of machines, with faulty clock, disk and network, and replays any execution from a number. In 2025, the team paid for an external analysis by Jepsen, Kyle Kingsbury's project.

The main result was favourable: from version 0.16.26 on, what was observed was consistent with the strong consistency promised, under crashes, partitions, wrong clocks and corrupted disks [@jepsentiger, §4]. The instructive part is the exception. Queries with two filters returned *incomplete* lists, with the group healthy and no fault at all. The team had four tests with random input that ran queries [@jepsentiger, §3.6].

The team explained the reason in public. To make checking simpler, the generator created objects that were always *neighbours* in each index. The defect only appeared when the indexes held interleaved records [@tigerblog]. The drawing was intense, but it happened inside a corridor.

```svg alt="Two indexes side by side, in two situations. On the left, what the generator created: the records sought are together in both indexes. On the right, what the defect required: records sought interleaved with others" legenda="Yellow squares are the records the query is looking for. On the left the search never has to jump, and the faulty passage does not run. On the right it jumps, and the defect appears."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="98" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">what was generated</text><text x="14" y="52" font-size="15" fill="#a9b7c6" text-anchor="start">index 1</text><rect x="14" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="35" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="56" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="77" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="98" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="119" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="140" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="161" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><text x="14" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">index 2</text><rect x="14" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="35" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="56" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="77" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="98" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="119" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="140" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="161" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><text x="298" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">what was missing</text><text x="214" y="52" font-size="15" fill="#a9b7c6" text-anchor="start">index 1</text><rect x="214" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="235" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="256" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="277" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="298" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="319" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="340" y="60" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="361" y="60" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><text x="214" y="126" font-size="15" fill="#a9b7c6" text-anchor="start">index 2</text><rect x="214" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="235" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="256" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="277" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="298" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><rect x="319" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="340" y="134" width="18" height="26" rx="2" fill="#334155" stroke="none" stroke-width="2" /><rect x="361" y="134" width="18" height="26" rx="2" fill="#facc15" stroke="none" stroke-width="2" /><path d="M200 14V170" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><text x="98" y="196" font-size="15" fill="#34d399" text-anchor="middle">neighbours: passes</text><text x="298" y="196" font-size="15" fill="#fb8b8b" text-anchor="middle">jumps: fails</text><path d="M223 90Q254 116 286 90" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M286 90Q318 116 349 90" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M223 90Q254 116 286 90Q318 116 349 90"/></circle></svg>
```

The same report holds a second example. The simulator corrupted the disk in whole blocks. Whole blocks break the checksum, which triggers the repair. The analyst flipped *one bit* in a padding area that the checksum did not cover, and the server stopped on start-up [@jepsentiger, §3.7]. The more violent failure was the better handled one.

The case is not isolated. The S3 team tells of a defect that its own tests should have caught and that only appeared when someone read the code. All the tests used a very large cache, and the passage that runs when the cache does *not* hold the data was hardly ever reached. With the size reduced, the tool found the defect by itself [@bornholt2021, p. 11].

Take three lessons for your project. The generator needs a judge: measure how often each difficult situation *happened*, and not how many tests ran. The FoundationDB team does this with marks in the code that count in how many simulations a rare condition occurred [@zhou2021, p. 9]. The second: the shortcut that helps the checking tends to narrow the input. The third: call in someone from outside. The Jepsen test found what it found because it was written from the documentation, by someone who did not know the shortcuts.

A note on the source: the analysis was paid for by the company analysed, under a published ethics policy, and both sides made the defects public. That does not invalidate the finding. It asks you to read "no other defect" as "no other found", which is also what the report says.

## The proven system had defects too
In 2017, Fonseca and colleagues examined three distributed systems with machine-checked proofs. They read code, tested, and found 16 defects, some able to bring down servers or return wrong answers. None was in the proven protocols [@fonseca2017, p. 1].

```svg alt="Bars showing the origin of the 16 defects: 11 in the layer that links the proof to the operating system, 3 in the verification tools, 2 in the specification and 0 in the proven protocol" legenda="Count where the proof ended. The core stayed clean, and everything that broke was at the edge: what the proof assumed and nobody checked."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><text x="168" y="36" font-size="15" fill="#e6edf3" text-anchor="end">link to the system</text><rect x="180" y="16" width="176" height="30" rx="4" fill="#fb8b8b" stroke="none" stroke-width="2" /><text x="366" y="37" font-size="18" fill="#fb8b8b" text-anchor="start" font-weight="700">11</text><text x="168" y="82" font-size="15" fill="#e6edf3" text-anchor="end">tools</text><rect x="180" y="62" width="48" height="30" rx="4" fill="#facc15" stroke="none" stroke-width="2" /><text x="238" y="83" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">3</text><text x="168" y="128" font-size="15" fill="#e6edf3" text-anchor="end">specification</text><rect x="180" y="108" width="32" height="30" rx="4" fill="#c084fc" stroke="none" stroke-width="2" /><text x="222" y="129" font-size="18" fill="#c084fc" text-anchor="start" font-weight="700">2</text><text x="168" y="174" font-size="15" fill="#e6edf3" text-anchor="end">proven protocol</text><path d="M180 154v30" stroke="#34d399" stroke-width="4"/><text x="192" y="175" font-size="18" fill="#34d399" text-anchor="start" font-weight="700">0</text></svg>
```

The study tends to be quoted by both camps, and both cuts are wrong. It does not show that proving is useless: eight months of searching found not one protocol defect, while a sample of 555 reports from four systems without a proof contained 12 [@fonseca2017, p. 12]. Nor does it show that what is proven is right. It shows that a proof *changes the address* of the risk. It moves to the specification, to the adapter and to the assumptions. In our design, that has names: the receiver's transaction, the life of the key and whoever watches the publisher.

One of the 16 deserves special attention from anyone who works with payments. One of the systems had, in its code, the protection against repeated requests, but the specification did not demand it. The researchers changed seven lines, switched the protection off, and the verification *went on passing*. The program that would execute the same request twice was proven, because nobody had written that this was forbidden [@fonseca2017, p. 9]. The developers replied that this guarantee was never part of what they promised. The lesson serves for any method here: damage the protection on purpose and check whether anything complains. It is the mutation testing from the part "Watch it run", applied to the proof.

The same change of address explains why Newcombe and colleagues, enthusiasts of specification at AWS, listed what it does not reach: degradations that sustain themselves, such as retries that feed their own slowness [@newcombe2015, p. 5]. That is the subject of [aula:cascata], and no theorem in this lesson touches it.

## The ground gives way as well
The whole proof rests on "the transaction is atomic and durable". Zheng and colleagues tested that sentence. They simulated *clean* power cuts, the best-behaved case, on eight widely used databases, open and commercial. All eight showed some erroneous behaviour [@zheng2014, p. 449]. One of the defects appeared in 0.05% of the runs [@zheng2014, p. 461].

Rebello and colleagues looked one step further down: what happens when the request to store for real, `fsync`, *fails*. They studied three file systems and five programs, among them PostgreSQL, SQLite and Redis. None of the strategies found was sufficient, and the outcome could be lost or corrupted data [@rebello2020].

These are studies from 2014 and 2020, on the versions of the time. They do not serve to say that today's database is bad. They serve to calibrate the sentence "the database guarantees it". The guarantee is a software product on top of a disk, and it has a defect rate. The project's daily reconciliation is the piece that does not depend on it, because it compares two records made by different institutions.

## Reconciliation is a component, and Zuleica is the one who runs it
Every layer in this lesson lets something through, and what gets through arrives on a list. Every day, at 9 am, Zuleica receives the differences between the two banks. There are about 240 rows. On an ordinary day, 238 are payments in transit, which sort themselves out. Two call for action.

In the second month, on the 12th, she marked as "in transit" a repeated credit of 40 to Davi, whom Rosa had paid. The slip came to light nine days later. In the meeting, somebody said: "reconciliation should have caught it".

It should, and the sentence hides the rest of the path. The notice went out twice, with different keys, because a manual correction in the queue had generated a new key. No test covered manual corrections. No alarm looked for the same value and account within the same minute. Zuleica was the fifth layer to fail and the only one with a name.

Jeremy Wolfe and colleagues studied people looking for rare targets in images, as in baggage and medical scans. When the target appears 1% or 2% of the time, people miss it far more than when it appears half the time. Several attempts to lead them to a better criterion failed. What worked was short periods of retraining with many targets and full feedback [@wolfe2007]. We read the abstract, and a list of payments is not an image. But Zuleica's list has 0.8% of real cases. Asking her for more attention is betting on what tends to fail.

The challenge in the first pass already brings half of the way out. A payment pending for less than 10 minutes is not an error. With that rule applied **before** the list, nine rows are left, and two are real. The work changes its nature. The cost is that a true loss takes 10 more minutes to appear, and that somebody has to look after the rule, because a wrong filter hides things without warning. The other half was her idea: every week, Iná plants two false differences, and Zuleica knows they exist, though not which they are. The test is of the list, and not of her. That was agreed in writing.

### The phone call to Davi
There is a part that no proof in this lesson covers. Davi has already spent the 40. The bank made the mistake, and the money was not his.

Somebody proposes debiting the account and being done with it. Somebody else proposes forgetting it, because the call costs more than 40. The first treats Davi as a person who did something wrong. The second looks generous, and leaves the next case, of 4,000, without an answer. Before either, the legal department says what the bank may do without the person's authorisation. Only then does somebody ring:

"Davi, on the 12th we credited the same payment of 40 twice. The mistake was ours, and Rosa did not pay extra. We need to settle this with you. If paying it back now would be tight, we can agree a date. Nothing leaves your account without your knowing. Did any charge fall on you because of this?"

The last question is the one that teaches the project most. A wrong credit does not end at the balance: people decide on the strength of it, as in [aula:lerescrita]. And whoever makes the call carries an agreed limit, how much they may write off without asking anyone. Without it, the company sends a person to apologise and takes away their power to put things right.

## The failure scenario that the test environment hides
Meiklejohn proposed injecting faults into the calls between services during development, inside the functional test, and took the technique to a delivery company with more than 500 services. The first result was odd: *fewer* failures than expected. On a closer look, many tests called dependencies that were not even simulated. They were already answering with an error all the time, and the tests passed anyway [@meiklejohn2024, p. 101]. Injecting a fault into something that is already failing teaches nothing.

Batista reached a similar caution in a distant setting. His dissertation at INPE, Brazil's space research institute, built an injector that sits in the channel between the subsystems of a nanosatellite and delays, blocks or alters messages. It works, and even so, measuring coverage and defining the purpose of the test remain with whoever is testing [@batista2019, p. 43].

The practical rule fits in one sentence: before you crash anything, confirm that the scenario *without* a crash does what it says. The first item in the lesson's list, `none`, exists for that.

## Where the project stops and another subject begins
Knocking out parts of production in order to learn is another activity, with a hypothesis, a limit on damage and a time to stop, and it lives in [aula:caos]. Here we talk about what is proven *before* release. The two complete each other: this project does not see configuration, capacity or people. That one rarely meets an order of events that occurs once in a million.

# agora
## Exercises
::: exercicio Which sentence does the test support?
The lesson's program passed. Say whether each sentence is supported: (a) "in these four scenarios, with one payment, the effect was single"; (b) "the payment survives any crash"; (c) "the money survives a power cut".
:::
::: solucao
(a) Yes, that is what was run. (b) No: it was three points, one crash at a time and a single payment. The table of the small world shows a defect that is invisible at that size. The theorem in the part "Line by line" supports "any number of crashes", but for the *model*. (c) No: the database was in memory, and the crash was an exception.
:::

::: exercicio Count the scenarios
Your flow has 40 steps. How many scenarios have exactly one crash? And exactly two? If each takes 0.2 seconds, can you run them all on every push?
:::
::: solucao
With one, 40. With two, $\binom{40}{2} = 780$. Together that is 820 scenarios and 164 seconds. It fits a nightly routine and weighs on every push. A reasonable split: every single crash on each push, and the double ones at night. Three crashes would add another 9,880, and by then drawing at random is the better choice.
:::

::: exercicio How many random draws are enough?
You want to exercise 200 combinations of operation and crash point. Each randomly drawn test exercises a given combination with probability of at least 2%. How many tests give a 99.9% chance of exercising them all?
:::
::: solucao
With $m = 200$, $p = 0.02$ and $\varepsilon = 0.001$:
$$ N \ge \frac{\ln 200 + \ln 1000}{0.02} = \frac{5.298 + 6.908}{0.02} \approx 610.3. $$
That is 611 tests. With 2,000 combinations at the same probability, it would be 726: ten times the targets for 19% more tests. If $p$ fell to 0.2%, it would be 6,104. Work on the generator before you buy machines.
:::

::: exercicio Silence is not refusal
The lesson's saga returns the money when there is a refusal. Someone proposes refunding when the wait exceeds the limit as well. Show in code for which delays this creates money.
:::
::: solucao
The program compares the two policies. "Effects" adds up credit and refund; the right number is always 1.

```python rodar
from itertools import product


def world(credit_delay, wait, policy):
    credit_arrives = credit_delay is not None
    refunded = policy == "refunds on silence" and (not credit_arrives or credit_delay > wait)
    if policy == "refunds on refusal":
        refunded = not credit_arrives
    return int(credit_arrives) + int(refunded)


for policy in ["refunds on silence", "refunds on refusal"]:
    print(policy)
    for wait, delay in product([10, 40], [3, 25, None]):
        effects = world(delay, wait, policy)
        outcome = "refused" if delay is None else f"credits at {delay} s"
        print(f"  waits {wait} s, {outcome:15} effects: {effects}")
```

The error happens when the credit arrives after the wait. A longer wait reduces the cases and removes none of the kinds. With the refusal policy, the number of effects does not depend on the wait, and that is what you want from a rule about money. The price is a payment that may stay pending, which is why there is an alarm on age.
:::

::: exercicio Extend the proof to the refund (qualifying-exam level)
Add to the model the state $R_k$, worth 1 when the money has gone back to Rosa, and the decision $D_k \in \{\text{open}, \text{credit}, \text{refuse}\}$, taken by the receiver only once, in the same transaction in which it processes the key. The refund only occurs with $D_k = \text{refuse}$. Prove that $C_k + R_k \le 1$ always. Then say which assumption the policy "refunds on silence" violates.
:::
::: solucao
Take as the preserved statement:
$$ J:\quad C_k = 1 \Rightarrow D_k = \text{credit}, \qquad R_k = 1 \Rightarrow D_k = \text{refuse}, \qquad C_k, R_k \in \{0,1\}. $$
**Start.** $C_k = R_k = 0$ and $D_k$ is open. $J$ holds.

**Process(k).** If $D_k$ is open, the receiver chooses. On choosing credit, it sets $C_k = 1$ in the same step. Since $D_k$ was open, $J$ guarantees $R_k = 0$, and $J$ still holds. On choosing refuse, only $D_k$ changes, and by $J$ we had $C_k = 0$. If $D_k$ was already decided, the receiver repeats the earlier answer and nothing changes.

**Refund(k).** It occurs with $D_k = \text{refuse}$ and $R_k = 0$, and sets $R_k = 1$. The condition and the change are in the same transaction, so $R_k$ does not go beyond 1. $J$ holds.

$D_k$ never goes back to open and never changes value. Since it cannot be credit and refuse at once, $C_k$ and $R_k$ are not both 1.

Refunding on silence performs `Refund(k)` with $D_k$ still open. The second implication of $J$ breaks at that step. Afterwards, `Process(k)` may choose credit, and the sum reaches 2. Note that the receiver's repeated answer is what lets Rosa's bank discover $D_k$ later. It is the same behaviour that the SPI regulation asks for.
:::

::: exercicio Judge a history
Opening balance 100. A payment of 40 starts at instant 0 and gets no answer. Another, of 30, starts at 5 and ends at 7 successfully. Readings: 100 between 8 and 9; 70 between 10 and 11; 30 between 12 and 13. Is there an order that explains it? And if the reading of 100 is removed?
:::
::: solucao
There is none. The payment of 30 ended at 7, before the reading that started at 8. That reading has to see it, so 100 is impossible. Without that reading there is an explanation: 30 leaves, 70 is read, the payment of 40 takes effect between 10 and 13, 30 is read. The payment with no answer was only settled well after it began, and that is allowed.
:::

::: exercicio "Is it guaranteed?"
Tomorrow, the directors decide whether the payment opens to all accounts. You have proved every case with one crash, with two payments. You have not tested a killed process. The partner answered by message, without a test, that it remembers the key for 24 hours. The director asks: "is it guaranteed?". Write the reply in up to eight sentences, to be read without you in the room.
:::
::: solucao
One version: "I recommend opening to 30% of accounts tomorrow and to all of them in ten days. It is proved that one crash, at any step of our program, neither charges nor credits twice. It is not proved what happens when the machine switches off half-way; that test will be ready on Thursday. We also depend on the partner remembering the key for 24 hours: it says it does, and we have not yet seen the test. For that reason, a notice more than 20 hours old is queried, and not sent again. If anything gets through, reconciliation shows it the next day, and the value per payment is limited to £200. I will stop the opening if there is one double credit or more than five payments held in a day. The person who decides to stop is Iná, at any hour, with no need for a meeting."

**Marking, from 0 to 5.** Recommends, instead of only listing risks (1). Separates what is proved, what is untested and what rests on somebody else's word (2). Gives the size of the possible damage and who sees it first (1). Gives the signal to stop and the name of whoever can stop it (1). A reply that says "yes, it is guaranteed" or "nothing is 100% guaranteed" is worth 2 at most: the first is false, and the second helps nobody to decide.
:::

## A research plan for six weeks
**Question.** In small payment flows, which set of crashes finds more planted defects for the same running time: points chosen by whoever wrote the code, all single crashes, or crashes drawn at random in pairs?

**Material.** Three open implementations of outbox with an idempotent consumer, in different languages. For each, 20 damaged versions following a list closed *before* you start: swapped order, split transaction, forgotten key, swallowed exception.

**Measure.** Defects found per minute of machine time, and defects that no method found. Also record how many times each step was interrupted, to separate "it never went there" from "it went there and nobody noticed".

**Threats.** A planted defect may be easier than a real one; use Stoica and colleagues' classification for retry defects [@stoica2024, p. 2] and say what proportion was left out. Whoever chooses the points must not know the list of defects. And the result holds for short flows.

**What would change the conclusion.** If double crashes find little more than single ones, the lesson's advice becomes "all the single ones, then stop". In our six toy examples, one version in six required two crashes, and that is not an estimate of anything.

# lembrar
## What each layer of evidence is worth
A real project does not do everything. The order below is an opinion of this lesson, supported by the studies cited, and each step only makes sense after the one before.

| Step | What it delivers | What is still unanswered |
|---|---|---|
| Write the four promises | what is an error and what is in transit | whether the code keeps them |
| Every single crash, with two payments | failure handling runs at least once | orders with two or more crashes |
| Versions damaged on purpose | whether the tests can see | defects outside the list |
| Random sequences against a model | cases nobody imagined | what the generator does not generate |
| Killed process and real file | clean-up that does not run | power cut, bad disk |
| Model explored or proven | the design, at any size | the distance to the code |
| Daily reconciliation of the two sides | whatever escaped all of the above | the same error on both sides |

The middle of the table costs less than its reputation. In the S3 node, properties and models make up 13% of the code, and the first version took two specialists nine months and a third one three; after that, the team itself began to maintain and extend the checks [@bornholt2021, p. 11]. It is a single case, from a very large company, on a critical component. For a flow with four steps, the equivalent is an afternoon and the tables in this lesson.

## What each layer of proof asks of somebody
The table of steps says what each proof delivers. Each one also depends on a way of behaving, and that is where it tends to fail first.

| Layer | The behaviour that holds it up | How it gets lost |
|---|---|---|
| The four promises in writing | product and engineering sign the same sentence | each department keeps its own version |
| Versions broken on purpose | whoever wrote the code agrees to see it broken | the result becomes somebody's score |
| The model's assumptions | each one has somebody watching it | the doubt goes to a channel of sixty people |
| A limit at opening | whoever promised the date accepts a smaller launch | the date becomes the only promise that matters |
| Daily reconciliation | whoever checks can stop the process | she answers for the error without being able to prevent it |

**One step up, as a principal.** You are not going to review the next payment. You are going to leave behind three things that work without you: a template for an opinion that separates proved, untested and promised by others; a rule that every assumption has a name beside it; and a place with a response time for doubts like Valdir's. Look, too, for what gets in the way in your own habits. If people only bring you a risk with the proof ready, it may be because you ask "are you sure?" before "what did you see?".

**As a director.** Read Otacílio's question again: "why am I only hearing about this today?". Part of the answer is his. The date went to the board before the contract with the partner said what handling duplicates meant. Nobody was given money to test the other side. And the sentence "I don't want surprises", spoken in January, taught the team to wait for certainty before speaking. What he can change is not in the code. It is to promise the board an opening in stages, with the criterion for each. It is to ask, at every launch, "what do we not know yet, and who noticed first?". And it is to thank in public whoever made the date shrink, on a day when nothing went wrong, because that is the day on which everybody forgets the reason.

## Where research is still arguing
::: aberto Machines that write the specification
If writing the model is the expensive part, a language model could write it. In 2026, Bisharat and colleagues built a benchmark with 342 reference specifications and 11 models. In the best setting, 69% of the generated specifications passed the checker, but only 41% had the same behaviour as the reference [@bisharat2026, p. 1]. The distance between the two numbers is the problem: "the checker accepted it" is a weak oracle. **How to investigate:** give the same description to people and to models, and compare by refinement, not by approval. **Threat:** the English descriptions in the study were also written by models, as the authors warn.
:::

::: aberto How much to record for the trace to be worth it
Trace validation accepts by mistake when the record is poor, and recording everything costs performance and close knowledge of the code. We did not find in this search a criterion that says, for a given model, the smallest set of variables that detects a class of defects. **How to investigate:** plant defects, remove fields from the record one by one and measure when each defect disappears. **What would change the conclusion:** if a few fields are enough across varied models, the technique stops requiring a specialist.
:::

::: aberto Checking histories of queues
Lowe conjectures that deciding whether the history of a queue or a stack is linearisable remains hard in general even with a fixed number of processes, and says he knows of no result that settles the question [@lowe2016, p. 21]. The text is from 2016, and we did not find an answer in this search, which does not prove that none exists. It matters to anyone who audits messaging, because a queue is the central object of our project.
:::

::: debate Simulate from inside or attack from outside
The FoundationDB team built the database inside the simulator and credits it for the speed at which the product evolves. The same team admits that it does not see performance or third-party code, and that several defects came from assuming more of the operating system than it delivers [@zhou2021, p. 9]. Jepsen does the opposite: a finished system, real faults, outside observation, with far fewer executions. The TigerBeetle case suggests that they are complementary, because the outside attack found a failure in a component simulated to exhaustion, and the team could only *fix it and keep it fixed* after reproducing it inside. It is one case, not a comparative measurement.
:::

## What to take to the project panel
Say what was proven, by which method and at what size. Show the damaged version that the test caught, because it is worth more than the list of green tests. Read the assumptions out loud and point to who watches each one. And when they ask whether it is guaranteed, answer with what a Jepsen report says about itself: you can prove the presence of defects, and not their absence [@jepsentiger, §4].
