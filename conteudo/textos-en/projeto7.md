# ideia
## A route is a promise, and somebody is counting on it
The first pass built the route that records an absence. Seen from inside, it is a function. Seen from outside, it is an agreement between people who hardly ever meet.

::: definicao The contract of a route
The **contract** of a route brings three things together: what it **requires** from the caller, what it **guarantees** in return, and what it says when it does not deliver. The guarantee only holds for those who met the requirement.
:::

For `POST /students/{name}/absences`, the contract looks like this:

| Who counts on it | What was promised | Where the code keeps it |
|---|---|---|
| Lia, who records the absence | the same slip never counts twice | receipt with a unique key |
| Joana, who builds the dashboard | the response has `name` and `absences`, with this meaning | shape of the response |
| Davi's family | a notice only goes out for an absence that exists | notice and absence in the same transaction |
| Otávio, who runs the school | the notice goes out quickly | the queue worker |

The first three rows have code holding them up. The fourth has an adverb. "Quickly" is not a promise, because nobody can say when it was broken. Almost all of this lesson grows out of the distance between the rows above and the one below.

Cleidson de Souza and David Redmiles followed two software teams and saw interfaces play three roles: a **contract**, which lets each side work without waiting for the other; a **means of conversation**, which gives both sides something concrete to talk about; and a **boundary**, which says what is discussed and what is not [@desouza2009]. We read the abstract of the study. The third role is the least remembered, and it is the one that hurts in this project.

## Five people around the same route
Jatobá School is fictional, and so are the people. You are working alongside Marina.

| Who | What they do | What they want this month | What they fear |
|---|---|---|---|
| **Marina** | looks after the API, alone, 20 hours a week | to deliver something that does not wake her up | becoming "the one who says no" |
| **Joana** | maintains the dashboard, in another team | to show the new dashboard on Friday | the API changing without notice, as it did in August |
| **Otávio** | runs the school | to keep what he told the parents' council | going back there to take it back |
| **Selma** | coordinates the school office, open from 6:30 to 22:00, and works the evening shift | fewer phone calls | ringing a family with false news |
| **Lia** | teaches science | to record an absence in seconds, between two classes | losing the register because of the network |

On Thursday 5 March, Otávio told the council: "from the 16th, families will be notified within ten minutes". They applauded. Marina found out from the minutes.

Before judging him, look at his position. A mother had described finding out at 14:00 that her son had not arrived at 7:00. Otávio wanted to answer a legitimate fear, and the sentence came out with a number because a sentence without one calms nobody. What was missing was a one-minute question to the person who would have to deliver.

## To estimate, to want and to promise are three verbs
Conversations about dates go wrong because three different sentences use the same date.

::: definicao Estimate, target and commitment
An **estimate** is what you think will happen, and it comes with a chance. A **target** is what somebody would like to happen. A **commitment** is a word given: it says who, to whom, what, by when, under which condition, and what happens if it cannot be kept.
:::

"The 16th" was a **target** of Otávio's. The council heard a **commitment**. And nobody had made the **estimate**. The lesson [aula:estimativa] separates the three with care. Here they are going to change the code.

What is lost when a word is not kept has been measured. Ayelet Gneezy and Nicholas Epley set 60 pairs to work: one person promised to solve 10 tables for the other. By random draw, they delivered 5, 10 or 15. On a scale from 1 to 11, those who received 5 rated the experience 8.32. Those who received the promised 10, 9.88. And those who received 15, 9.77 [@gneezy2014, p. 801]. Breaking it cost something. Going beyond the promise earned nothing anyone could notice.

These are students, a laboratory and a task of a few minutes. Even so, the finding goes against a popular piece of advice, to promise little and then surprise people. The surprise may never be paid for. The advice that remains is more sober: **promise what you can keep, at the size you can keep**.

## The same slip, twice: the promise that can be proved
The HTTP standard calls a method **idempotent** when the intended effect of several identical requests is the same as that of a single one. `PUT` and `DELETE` are so by definition [@rfc9110, section 9.2.2]. `POST` is not. The `Idempotency-Key` header, still a draft, exists to make a `POST` safe to repeat [@idempotencia2026, p. 3].

With it, the promise to Lia becomes a statement you can prove. Call $f$ the total number of absences and $R$ the table of receipts, which links each key to a total. Recording with key $k$ does this: if $k$ is already in $R$, return $R[k]$; if not, add 1 to $f$ and store $R[k] = f$.

::: teorema One effect per key
Start with $f_0$ absences and no receipts. After any sequence of recordings, one at a time, with repeats in any order, $f = f_0 + d$, where $d$ is the number of **different** keys. And every repeat of $k$ returns the same as the first one.
:::

::: demonstracao
Show that $f = f_0 + \lvert R \rvert$ always holds. At the start it does: there are no receipts. If the recording brings a repeated key, neither $f$ nor $R$ changes, and the equality stays. If it brings a new key, $f$ and $\lvert R \rvert$ each grow by 1, and it stays. Since each key has at most one receipt, $\lvert R \rvert = d$. For the second part, notice that no step alters a receipt that already exists. So $R[k]$ keeps the value from the first time for ever.
:::

The proof quietly used two assumptions: **one at a time** and **at most one receipt per key**. The first pass left both open, in its closing questions. They come back in "Line by line", with two people pressing the button together.

# imagine
## The counter gets the receipt right and hides the queue of people
The school office in the first pass explains three things well: the badge comes before the request, the slip has a number, and the person who phones is somebody else. It misleads in three others.

- At the counter, the secretary sees the face of whoever is asking. The API only sees what is written. If a substitute teacher uses Lia's badge, the paper says "Lia".
- At the counter, a full tray is visible. A queue with 160 notices takes up no space at all, and nobody notices it.
- The office closes at 22:00, and everybody knows it. The program seems never to sleep. So many people assume that somebody is watching.

The third is the most expensive. **A service that runs all night gives the impression that a person is awake all night.** Nobody promised that, and Otávio, without realising it, was already counting on it.

# preveja
## "If I say no, he will be angry"
Marina read the minutes early on Friday. The first sentence she wrote, and deleted, was "of course, we'll find a way". She was predicting a furious boss. Predictions like that have been compared with what happens.

Julian Givi and Colleen Kirk studied invitations: lunch, a match, an evening out. Those who were going to decline exaggerated the damage. They imagined more anger and more distance than the person turned down actually reported. Part of the mistake comes from assuming that the other person sees only the "no", when they also think about what led to the decision [@givi2024].

On the side of whoever is asking, there is a mirror. Vanessa Bohns brought together studies in which participants made requests to more than 14,000 strangers. On average, they underestimated by 48% how many people would say yes. Her explanation: those who ask do not see **how uncomfortable it is to say no** [@bohns2016]. We read the abstract of both.

Put the two ends together. Otávio does not imagine that his request squeezes. Marina imagines a disaster if she refuses. The hurried yes is born in between, and neither of them wanted it.

There is a limit this lesson has to state. An invitation to lunch is not an order from the person who signs your contract. In a relationship of power, the fear may be right. The study allows you to doubt your first prediction, and not to ignore the risk.

## "Asking for more time will make me look incapable"
Ashley Whillans, Jaewon Yoon and Grant Donnelly measured this fear in five studies, with 4,151 people. When the request for an extension was visible to a supervisor, fewer people asked, and the work came out worse. Those who received the request, however, did not judge the person badly. And a **formal rule** allowing extensions led more people to ask [@whillans2022].

The last finding matters to anyone who designs a process. Saying "you can talk to me" does little. Write it into the agreement: "if the date is going to slip, say so by Wednesday; that is part of the job".

## "The response was 201, so it is right"
Now a technical prediction. Two phones send the **same** slip at the same instant, because the network flickered. Both receive "Davi has 5 absences". How many absences are in the database?

Almost everyone says 5. Without a constraint in the database, the answer is 6, and **both messages still say 5**. The program is in "Line by line". Keep the idea: the response tells you what that call saw, and not what the database became.

## "If there is a problem at night, somebody will see it"
Ask "who?". At Jatobá School, the honest answer was "Marina, if her phone is nearby". Nobody had asked her. Nobody had agreed time off or pay. The alarms were set to ring her number because she was the only person who knew how to set them. That is how a lot of on-call work begins: for lack of a decision.

# rodar
## Ten minutes: the sum that was missing from the meeting
The school has 14 classes. The registers finish one after another, every minute and a half. The service that sends messages takes 20 seconds per notice. On a normal day 6 people per class are absent. On a day of heavy rain, 12. The numbers are made up.

```python rodar
def waits(classes, per_class, senders, seconds=20):
    arrivals = [t * 90 for t in range(classes) for _ in range(per_class)]
    free_at = [0] * senders
    results = []
    for arrives in arrivals:
        who = free_at.index(min(free_at))
        ends = max(free_at[who], arrives) + seconds
        free_at[who] = ends
        results.append((ends - arrives) / 60)
    return results


def share_by(results, limit):
    return sum([t <= limit for t in results]) / len(results)


plans = {
    "normal day, one sender": (14, 6, 1),
    "rainy day, one sender": (14, 12, 1),
    "rainy day, two": (14, 12, 2),
}
for name, plan in plans.items():
    results = waits(*plan)
    print(
        f"{name:25} {len(results):3} notices,",
        f"worst {max(results):4.1f} min,",
        f"{share_by(results, 10):.0%} in 10 min",
    )
```

On a normal day, Otávio's sentence is true. On a rainy day, three in four families wait longer than promised, and the last one waits more than half an hour. It is exactly the day on which the family most wants to know.

The worst case can be predicted without a simulation.

::: teorema The floor of the last wait
If $n$ notices arrive within an interval of length $a$, and $k$ senders spend $s$ on each, then some notice waits at least $\frac{n\,s}{k} - a$.
:::

::: demonstracao
There is $n\,s$ of work for $k$ senders. None of them starts before the first notice, so the last sending does not end before $n\,s/k$. The notice that ends last arrived, at the latest, at $a$. Its wait is the difference, or more.
:::

On the rainy day, $168 \times 20$ seconds are 56 minutes. The registers fit into 19.5. The sum gives 36.5 minutes, and the program showed the same number. With two senders, 28 minus 19.5 gives 8.5.

The formula changes the conversation. Marina stops saying "it can't be done" and starts showing a choice with a price: a second sender costs one more monthly fee to the supplier, all year round, for some fifteen rainy days. Or the promise changes: "within ten minutes; on days with many absences, within forty". Otávio chooses between the two, because the money and the word belong to the school. **The technical work was to make the choice visible.**

## Eight days: the total that almost never happens
The other half of the sentence was still missing, "from the 16th". Between Friday the 6th and Monday the 16th there are 6 working days. Marina listed four tasks, which add up to 8 days. Then she looked at her last five deliveries: how long each one took, divided by what she had estimated.

```python rodar
from itertools import product

tasks = {"session per class": 3, "outbox": 2, "changes route": 2, "rehearsal at school": 1}
history = [1.0, 1.0, 1.5, 2.0, 2.5]


def combine():
    chance = {0.0: 1.0}
    for days in tasks.values():
        fresh = {}
        pairs = product(chance.items(), history)
        for (total, p), factor in pairs:
            end = total + days * factor
            fresh[end] = fresh.get(end, 0) + p / len(history)
        chance = fresh
    return chance


chance = combine()


def by(day):
    return sum([p for d, p in chance.items() if d <= day])


print("sum of the estimates:", sum(tasks.values()), "days")
for day in [8, 10, 12, 15, 20]:
    print(f"by {day:2} days: {by(day):4.0%}")
```

The program combines every possibility in the history, with no random draw. The sum of the estimates, 8 days, only happens if **all** the tasks go as in the best cases: 3% of the time. To reach 82% it takes 15 days, and the date moves to 26 March.

```svg alt="Bars of cumulative chance per working day: 0% on day 6, 3% on day 8, 43% on day 12, 82% on day 15 and 100% on day 20" legenda="Each bar is the chance of finishing by that working day, given Marina's history. Red is the date promised without her; green starts at the one she agreed to sign."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><path d="M30 200H376" stroke="#33465a" stroke-width="2"/><rect x="21" y="198" width="18" height="2" rx="2" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><rect x="45" y="198" width="18" height="2" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="69" y="196" width="18" height="4" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="93" y="188" width="18" height="12" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="117" y="175" width="18" height="25" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="141" y="156" width="18" height="44" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="165" y="135" width="18" height="65" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="189" y="113" width="18" height="87" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="213" y="92" width="18" height="108" rx="2" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><rect x="237" y="77" width="18" height="123" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="261" y="64" width="18" height="136" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="285" y="56" width="18" height="144" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="309" y="52" width="18" height="148" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="333" y="50" width="18" height="150" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><rect x="357" y="50" width="18" height="150" rx="2" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="24" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">chance of being ready by day</text><text x="30" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="78" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">8</text><text x="174" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><text x="246" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="366" y="220" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">20</text><text x="30" y="182" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">0%</text><text x="80" y="186" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">3%</text><text x="166" y="127.44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">43%</text><text x="238" y="68.64" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">82%</text><text x="24" y="246" font-size="15" text-anchor="start" fill="#fb8b8b">6: the date given to the council</text><text x="24" y="268" font-size="15" text-anchor="start" fill="#facc15">8: the sum of the estimates</text><text x="24" y="290" font-size="15" text-anchor="start" fill="#34d399">15: the date Marina offered</text></svg>
```

The model has a weakness that the lesson declares: it treats the tasks as independent. In life, a bad week tends to be bad for all of them. That widens the distribution, and makes the 82% optimistic. Even so, five numbers from your own past are worth more than a feeling. To go further, see [aula:previsao] and [aula:probabilidade].

Haste has a known source. A review of 102 papers on time pressure in software lists, among the causes of the unrealistic deadline, the difficulty managers have in **defending a conservative estimate** and the lack of data from similar projects [@kuutila2020, p. 24]. Marina now had the data. The defence was still to come.

## Three answers to a promise that had already been made
Saying "I never promised that" would be true, and would help nobody. The promise was already in the minutes. Marina wrote down three paths.

| Path | What it protects | What it costs |
|---|---|---|
| **Say yes** and work both weekends | Otávio's word, for now | she sleeps little and skips the rehearsal; if it fails, it fails on the 16th, in front of everyone |
| **Say 26 March** and nothing before | quality and sleep | ten days in which the 14:00 mother still does not know |
| **Deliver a part on the 16th** and the rest on the 27th | those who need it most, on the date | the part is manual: the office rings the families, with a list on the screen, for nine working days |

She proposed the third. The list on the screen is a 2-day task. In the worst case of her history, 5. It fits into the 6.

Before proposing it, Marina went to talk to Selma. The solution spent Selma's time, and it would have been tempting to announce it in front of the boss and call that teamwork. Selma disagreed on one point: "in the morning there are two people at the counter, and they can't manage 80 calls. We'll ring for anyone absent for the third time this month, and for the children in Year 6. The rest waits for the 27th". The cut came from the people who do the work, and it was better than Marina's.

The conversation with Otávio took six minutes:

"I read the minutes. As things stand, we fail on the 16th, and I want to show you why before that. The automation will be ready on the 26th, with a chance of about 80%; it goes live on the 27th. On the 16th you can have something else: the office rings, within ten minutes, the families in Year 6 and of anyone who already has two absences this month. I've spoken to Selma, and she is happy to do it until the 26th. For rainy days, I need a decision from you on the second sender. Would you rather tell the council yourself, or shall I send you a text to adjust?"

Look at the order. The problem comes in the first sentence, without accusing. Then the date, with its chance. Then **what he can have on the 16th**. The decision that is his appears as his. And the last question leaves Otávio to choose how to correct himself in public, which had been his fear from the start.

There was a price. Otávio had to go back to the council, and one mother said "I knew it". The office made 60 calls. And Marina began to be held to the 26th, now with her own signature on it.

# linhas
## Two people, the same slip, the same instant
The proof at the start required "one recording at a time". The program takes that guarantee away. Each `record` reads the receipts, stops, lets the other one in and only then writes. The `yield` plays the part of bad luck, always in the same place.

```python rodar
import sqlite3
from pathlib import Path


def create(unique_key):
    Path("school.db").unlink(missing_ok=True)
    db = sqlite3.connect("school.db")
    unique = "PRIMARY KEY" if unique_key else ""
    db.execute("CREATE TABLE student (name, absences)")
    db.execute(f"CREATE TABLE receipt (key {unique}, absences)")
    db.execute("INSERT INTO student VALUES ('Davi', 4)")
    db.commit()
    return db


FIND = "SELECT absences FROM receipt WHERE key = ?"
ADD = "UPDATE student SET absences = absences + 1"
COPY = "INSERT INTO receipt SELECT ?, absences FROM student"


def record(key):
    db = sqlite3.connect("school.db")
    found = db.execute(FIND, (key,)).fetchone()
    yield  # the other person comes in here
    try:
        if found is None:
            with db:
                db.execute(ADD)
                db.execute(COPY, (key,))
    except sqlite3.IntegrityError:
        pass  # somebody wrote first
    yield db.execute(FIND, (key,)).fetchone()[0]
    db.close()


for unique in [False, True]:
    db = create(unique)
    a, b = record("s-1"), record("s-1")
    next(a), next(b)  # both read: no receipt yet
    replies = next(a), next(b)
    total = db.execute("SELECT absences FROM student").fetchone()
    print("unique key:", unique, "| replies:", replies, "| Davi's absences:", total[0])
    db.close()
```

The first line holds the most treacherous defect in the project. Both people read "no receipt", both added, and both received 5. The database ended up with 6. No test that looks at the response catches this, because **the response is right and the world is wrong**.

In the second line, the only change is `PRIMARY KEY`. The second person adds too, but the repeated receipt is refused, the whole transaction is undone, and the addition goes with it. The `except` looks up the receipt of whoever arrived first and returns it. It was the part that the first pass left as a question.

::: teorema The constraint gives order back
If the receipt key is unique in the database, and the addition and the receipt are in the same transaction, the theorem "One effect per key" also holds for simultaneous recordings.
:::

::: demonstracao
A transaction that fails leaves no trace, so only the finished ones count. Each one that finished stored a receipt with a new key, and added 1. The database does not accept two with the same key. So the final total is $f_0$ plus the number of different keys, whatever the order. Whoever failed reads the receipt already stored, which never changes, and returns the value from the first time.
:::

The rule lives in the database, and not in the programmer's care, as [aula:restricao0] argues. The various families of race are in [aula:corrida].

One choice is still missing, and it belongs to people. Receipts cannot stay for ever, and the draft standard asks for the expiry to be decided and **published** [@idempotencia2026, p. 4]. How long? Marina thought of 24 hours. Lia explained that, on the trip to the park, her phone had no network from Friday to Monday. With 24 hours, the absence recorded on Friday and sent again on Monday would count once more. The expiry was set at seven days. No paper knows that. The teacher did.

## A "no" that changed the sessions table
On Monday, at 7:10, Otávio wrote: "Marina, Ivo is covering for Lia and can't record absences. Can you open it without a login for the substitutes, only until the end of the week?"

The request is reasonable from where he stands. There are 34 children in the room and a register on hold. From where the API stands, "without a login" means that anyone on the school network can record an absence for any student, and the family receives a notice that nobody signed.

The answer arrived in four minutes: "Not without a login: a false notice would go out and we wouldn't know from whom. What I can do by 7:25 is a session for Ivo, for 7B only, ending at midday. The counter creates it. Would that work?"

It did. And it exposed a gap that was already there. The first pass admitted that anyone with a login could record an absence for any student. The substitute's request gave the session two columns, the **class** and the **end**.

```python rodar
from datetime import datetime as time

sessions = {
    "s-lia": ("Lia", {"7A", "7B"}, time(2026, 12, 18, 23)),
    "s-ivo": ("Ivo", {"7B"}, time(2026, 3, 9, 12)),
}


def may_record(code, group, now):
    if code not in sessions:
        return 401, "sign in again"
    person, classes, expires = sessions[code]
    if now >= expires:
        return 401, "the session has ended"
    if group not in classes:
        return 403, f"{person} does not teach {group}"
    return 201, f"recorded by {person}"


morning, afternoon = time(2026, 3, 9, 8), time(2026, 3, 9, 14)
cases = [
    ("", "7B", morning),
    ("s-ivo", "7B", morning),
    ("s-ivo", "7A", morning),
    ("s-ivo", "7B", afternoon),
    ("s-lia", "7A", afternoon),
]
for code, group, now in cases:
    print(f"{code:6}", group, f"{now:%H}h", *may_record(code, group, now))
```

`401` means "I don't know who you are". `403` means "I do, and you may not". The difference is in [aula:autorizar]. What is worth noticing here is where the design came from: the best protection in the project was born from a request to remove protection, because somebody answered the **need** and not the sentence.

The path has a cost. The counter spends two minutes per substitution, at the worst time of day. Selma complained, rightly. The following month, the substitutes' rota started creating the sessions the day before, and the counter kept the last-minute cases.

## The refusal, part by part

| Part | In Marina's message | If it is missing |
|---|---|---|
| the no, whole and early | "not without a login" | the person goes on planning with a yes |
| the reason, as a consequence | "a false notice would go out and we wouldn't know from whom" | it sounds like a whim or a rule |
| what they can have, with a time | "by 7:25, a session for Ivo" | the problem stays with whoever asked |
| the limits of the alternative | "7B only, until midday" | the temporary becomes permanent |
| the question | "would that work?" | you assume you understood |

Compare it with "I don't have time right now". Grant Donnelly and colleagues studied excuses given for invitations. Citing lack of time sounded less trustworthy and put more distance between people than citing lack of money, because time looks like something the person controls. Those giving the excuse did not foresee the damage [@donnelly2021]. These were invitations, including to weddings, and we read the abstract. The bridge to work is this lesson's: **say what the request would cause, and not what your diary looks like**.

If the reason really is lack of time, show what would leave the queue: "I can do it today, if the outbox moves to Thursday. Which of the two?". The choice goes back to the person with the power to make it. The lesson [aula:dizernao] carries on from there.

## Joana's request, and what was underneath it
Joana wants to show the dashboard on Friday. She asks for direct access to the `student` table: "your route is slow, and I only read".

Marina has a technical reason to refuse. Whoever reads the table starts to depend on the name of each column, and from that day on no migration is hers alone. The book by Neal Ford and colleagues treats this as a choice of how strict a contract is: the more details the other side knows, the further a change spreads [@ford2022, p. 367]. The lesson [aula:bancocomum] shows where that road leads.

But the sentence "I only read" was hiding another one. When Marina asked what had gone wrong before, Joana told her: in August, a field changed its name on a Tuesday, and the dashboard went blank in front of her supervisor. She did not want the table. She wanted **not to be surprised again**.

They are different problems, with different solutions. For the slowness, a route that returns only what changed since the last read. For the surprise, a checker that compares the old contract with the new one and an example written by Joana.

```python rodar
def breaks(before, after):
    found = []
    for field, kind in before["returns"].items():
        new = after["returns"].get(field)
        if new is None:
            found.append(f"gone from the response: {field}")
        elif new != kind:
            found.append(f"changed type: {field}")
    for field in sorted(after["requires"] - before["requires"]):
        found.append(f"now required: {field}")
    return found


today = {"requires": {"key"}, "returns": {"name": "text", "absences": "integer"}}
plus = {"requires": {"key"}, "returns": today["returns"] | {"excused": "integer"}}
swap = {"requires": {"key", "group"}, "returns": {"name": "text", "total": "integer"}}
print("adding a field:", breaks(today, plus))
print("renaming:", breaks(today, swap))

records = ["absence", "absence", "excused", "absence", "absence"]


def version_1(r):
    return {"name": "Davi", "absences": len(r)}


def version_2(r):
    return {"name": "Davi", "absences": r.count("absence")}


def joanas_example(version):
    return version(records)["absences"] == 5


print("same shape:", breaks(today, today) == [])
for version in [version_1, version_2]:
    print("Joana's example:", version.__name__, joanas_example(version))
```

Adding a field passes. Renaming and requiring something new appear in the list. The full rules are in [aula:versaoapi].

The last three lines matter most. In version 2, Marina began counting only the absences **without an excuse**. The field has the same name and the same type. The shape checker approves. And Joana's dashboard starts to show another number that looks right. Only her example notices, because it stores the **meaning**: "with five records, one of them excused, I expect 5".

Joana's example lives in Marina's test suite. That has a price, which the two discussed. From now on, a test written by another person can stop one of Marina's releases on a Monday. They agreed on the way out: if the example goes red, Marina says so and waits one day; with no answer, she publishes the new meaning in a new field and keeps the old one for a month. The person who pays for the change is no longer the last to find out.

Friday had a cost too. The new route was only ready on Monday, and Joana showed the dashboard with the previous day's data, and the date written in the footer.

**One step up.** A **principal** notices that Marina received three requests in one week, and that all three came by message, to one person. She would not ask Marina to be firmer. She would create a single entrance for requests to the API, with somebody who decides the order. A **director** would look at the minutes. A public promise about a system was made without asking the person who maintains it, and that will happen again for as long as promising is free for whoever promises. Her rule would be short: "a date in a meeting with families only with the name of the person who will deliver next to it".

# quebre
## 96 rings between ten at night and six in the morning
Wednesday 8 April. The automatic notices have been working for two weeks. The school has two evening classes. At 19:00, the message supplier goes down. At 19:10 nine notices enter the queue. The worker tries again every five minutes, and every failure rings Marina's phone, because that is how she set it up one Sunday in March.

```python rodar
def clock(minute):
    return f"{minute // 60 % 24:02}:{minute % 60:02}"


down, up = 19 * 60, 30 * 60 + 5  # 19:00 to 6:05
attempts = range(19 * 60 + 10, up, 5)  # one every 5 min


def at_night(minute):
    return 22 * 60 <= minute < 30 * 60


def every_failure():
    return list(attempts)


def old_notice(limit=10):
    return [attempts[0] + limit]


def who_can_act(limit=10):
    first = attempts[0] + limit
    return [first if not at_night(first) else 30 * 60]


def in_bed(rings):
    return sum([at_night(t) for t in rings])


rules = {
    "every failure rings": (every_failure(), "Marina"),
    "one old notice": (old_notice(), "Marina"),
    "who can act": (who_can_act(), "Selma, on shift"),
}
for name, (rings, who) in rules.items():
    print(
        f"{name:16} rings: {len(rings):3}",
        f"22:00 to 6:00: {in_bed(rings):2}",
        f"first: {clock(rings[0])} for {who}",
    )
```

The first rule rang 131 times, 96 of them between 22:00 and 6:00. There was nothing Marina could do: the fault was the supplier's. At the third ring she silenced the phone. If the database had stopped at 3:00, she would not have known. **The useless alarm does more than tire people: it switches off the useful one.**

```svg alt="Three timelines from 19:00 to 6:00: the first has 131 rings in a row; the other two have one ring each, at 19:20" legenda="Each mark is one ring. The blue band is the night, 22:00 to 6:00. The two lower rules ring at the same time; the person changes, and only one of them can phone the family."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="116" y="40" width="244" height="196" fill="#6aaeff" fill-opacity=".10"/><text x="237.5" y="30" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">22:00 to 6:00</text><text x="24" y="66" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">every failure rings: 131</text><path d="M24 100H376" stroke="#33465a" stroke-width="2"/><path d="M29.1 78V100M31.6 78V100M34.2 78V100M36.7 78V100M39.2 78V100M41.8 78V100M44.3 78V100M46.9 78V100M49.4 78V100M52.0 78V100M54.5 78V100M57.0 78V100M59.6 78V100M62.1 78V100M64.7 78V100M67.2 78V100M69.8 78V100M72.3 78V100M74.8 78V100M77.4 78V100M79.9 78V100M82.5 78V100M85.0 78V100M87.5 78V100M90.1 78V100M92.6 78V100M95.2 78V100M97.7 78V100M100.2 78V100M102.8 78V100M105.3 78V100M107.9 78V100M110.4 78V100M113.0 78V100M115.5 78V100M118.0 78V100M120.6 78V100M123.1 78V100M125.7 78V100M128.2 78V100M130.8 78V100M133.3 78V100M135.8 78V100M138.4 78V100M140.9 78V100M143.5 78V100M146.0 78V100M148.5 78V100M151.1 78V100M153.6 78V100M156.2 78V100M158.7 78V100M161.2 78V100M163.8 78V100M166.3 78V100M168.9 78V100M171.4 78V100M174.0 78V100M176.5 78V100M179.0 78V100M181.6 78V100M184.1 78V100M186.7 78V100M189.2 78V100M191.8 78V100M194.3 78V100M196.8 78V100M199.4 78V100M201.9 78V100M204.5 78V100M207.0 78V100M209.5 78V100M212.1 78V100M214.6 78V100M217.2 78V100M219.7 78V100M222.2 78V100M224.8 78V100M227.3 78V100M229.9 78V100M232.4 78V100M235.0 78V100M237.5 78V100M240.0 78V100M242.6 78V100M245.1 78V100M247.7 78V100M250.2 78V100M252.8 78V100M255.3 78V100M257.8 78V100M260.4 78V100M262.9 78V100M265.5 78V100M268.0 78V100M270.5 78V100M273.1 78V100M275.6 78V100M278.2 78V100M280.7 78V100M283.2 78V100M285.8 78V100M288.3 78V100M290.9 78V100M293.4 78V100M296.0 78V100M298.5 78V100M301.0 78V100M303.6 78V100M306.1 78V100M308.7 78V100M311.2 78V100M313.8 78V100M316.3 78V100M318.8 78V100M321.4 78V100M323.9 78V100M326.5 78V100M329.0 78V100M331.5 78V100M334.1 78V100M336.6 78V100M339.2 78V100M341.7 78V100M344.2 78V100M346.8 78V100M349.3 78V100M351.9 78V100M354.4 78V100M357.0 78V100M359.5 78V100" stroke="#fb8b8b" stroke-width="1.5"/><text x="24" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">one old notice: 1, for Marina</text><path d="M24 162H376" stroke="#33465a" stroke-width="2"/><path d="M34.2 140V162" stroke="#facc15" stroke-width="5"/><text x="24" y="190" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">who can act: 1, for Selma</text><path d="M24 224H376" stroke="#33465a" stroke-width="2"/><path d="M34.2 202V224" stroke="#34d399" stroke-width="5"/><text x="34" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">19:00</text><text x="115.5" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">22:00</text><text x="237.5" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">2:00</text><text x="359.5" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">6:00</text></svg>
```

The second rule rings once, when the oldest notice reaches ten minutes. It is a good technical alarm, because it measures what the family feels and not what the program attempted. But it rings for Marina, at 19:20, and Marina still has nothing she can do.

The third changes the question. Instead of "what failed?", it asks **"who can help this family now?"**.

## Who disagreed, and what changed because of it
Marina's first idea was a different one: keep the evening notices and send them at 6:30. Nobody wakes up, and nothing is lost. Technically, it was ready.

Selma was against it. "There are 16-year-old boys in the evening class. Caíque's mother finishes work at 22:00. If he hasn't arrived at 19:00, she needs to know at 19:30, while the street is still busy. At 6:30 it isn't a notice, it's news."

The sentence brought down a design that passed every test. What Marina called "tolerable delay" was tolerable **for the system**. The final agreement has three lines:

1. A notice stuck for ten minutes, with the office open: the names appear on the counter's screen, with the phone number. Whoever is on shift rings and marks "told", and the program does not send it again.
2. After 22:00: there is no new register, so there is no new notice. Whatever is left waits until 6:30, and nobody is woken up.
3. Marina's phone does not ring at night. In the morning, she reads the summary of what failed.

The choice has a cost that the three of them signed. Between 22:00 and 6:30, a serious fault in the database has nobody on it. If the disk fills up at midnight, the school opens without a register, and Lia goes back to paper for a morning. Otávio read that aloud and said: "I accept it". It was the first time that someone with the power to accept the risk had accepted it on purpose. Before, the person carrying it was Marina, without knowing.

## A good alarm: what was measured and what is recommended
Tianyi Yang and colleagues analysed more than 4 million alerts from a large cloud, over two years, and heard 18 people on call. In a single morning of crisis, from 7:00 to midday, there were 2,751 alerts, from 200 rules. Almost everyone heard, 94.4%, agreed that the repeated ones get in the way [@yang2022, p. 5-6]. And 77.8% said that the written procedure for responding to an alert is of limited help [@yang2022, p. 6]. It is a single company, and it is 18 people.

Google's book on operations recommends that every alert that calls somebody should ask for an action, and that alerts from the same cause be grouped until they are close to one per incident [@sreplantao]. That is the experience of those who wrote it, and not an experiment. Marina's rule got both wrong: 131 rings, one incident, no possible action.

## What is known about being on call
Here the research is weaker than people's certainty, and that is worth saying.

- **Sleep probably gets worse.** A 2017 review found eight studies on being on call from home. Sleep was shorter and, in most of them, worse. Almost all the studies were rated weak in quality, and none separated nights with a call from nights without one [@hall2017, p. 15 and 18 of the manuscript].
- **The older evidence comes from few professions.** The 2004 review brought together 16 studies, largely of family doctors, and asked for better designs [@nicol2004].
- **What weighs may be the waiting.** Among 157 people in various professions in the Netherlands, the **amount** of hours and calls was not linked with fatigue. The stress of not knowing whether they would be called was [@ziebertz2015]. The data come from a single moment, and somebody who is already tired may feel the waiting more.
- **Being available is not time off.** One study followed 132 people for four days with a duty to be available and four without. On the days with it, morning mood was worse, and the sense of controlling one's own free time explained part of that [@dettmers2016].
- **In Brazil,** Rafael Antunes interviewed 30 police officers from a battalion in Paraná. A rota that changes at the last minute and the chance of being called in turn time off into "conditioned time" [@antunes2026, abstract]. Their work is very different from Marina's. The mechanism, a week organised around a maybe, is similar.

The studies do not yet settle how much it matters to be called. Two of them point to the same place: what weighs is **not knowing**. A clear rule and a predictable rota deal with that. For a small service, this suggests writing down who is on call, until what time and, above all, when **nobody** is.

## Three people do not cover every night
When Otávio asked "and what if we want 24 hours?", Marina brought a sum. The same Google book limits on-call work to 25% of the time and, with two people at once, arrives at a minimum of eight per team [@sreplantao]. The school has one. Even with three, each would spend one week in every three with the phone in hand.

**The honest answer for a small team is usually to promise fewer hours, and not to share out more nights.** The alternative is to hire a service that answers at night, with the price in view.

In Brazil there is also the law. The CLT, the country's labour code, created standby duty for railway workers, paid at one third of the normal wage, in rotas of up to 24 hours [@clt, art. 244, § 2]. The TST, the highest labour court, extended the idea: somebody on a rota to wait for a call by phone, during rest time, is on standby; having a company phone, on its own, is not enough [@tst428]. The contract and the professional category change the answer. This is not legal advice: take the agreement to whoever looks after contracts **before** the first night. The one-page template is in [aula:heroi].

## The notice that may go out twice
The first pass warned you: if the worker falls over after sending and before marking, the notice goes out again. Martin Kleppmann uses exactly the case of an email to show that it cannot be fixed from this side alone: the sending service does not take part in your transaction [@kleppmann2017, p. 361]. The proof and the remedies are in [aula:outbox] and [aula:duplaescrita].

What this lesson adds is Selma's screen. When she rings and presses "told", a second channel for the notice is born, and the supplier may come back in the middle of the call. Caíque's mother receives the call and, two minutes later, the message. The options were to lock the sending while somebody rings, at the risk of the lock getting stuck and nobody telling the family, or to accept the repeat. Selma chose the repeat, and changed the text of the message: "If the school has already rung you, this is the same notice". One sentence solved what a lock would have complicated.

## When this advice fails
- **When the "no" is punished.** Marina's messages assume a head who listens. If telling the truth about a date brings threats, put it in writing, with the date, and look for support and for the channel the organisation has. Conversation technique does not correct abuse of power.
- **When the date belongs to the law.** A legal deadline is not negotiated with whoever is asking. What you negotiate is what goes into it, and early.
- **When the alternative becomes a habit.** The temporary session, the manual call and the old field kept "for a month" pile up. Each was born with an end date. Somebody has to be held to it.
- **When the research comes from a laboratory.** Promises of ten tables and invitations to lunch are distant relatives of an employment contract. Use the studies to doubt your first prediction, and your team's history to decide.

# agora
## Exercises
::: exercicio 1. Can it be repeated?
Say whether repeating the same request changes the effect, and what to do: (a) `PUT /students/Davi/phone` with the new number; (b) `POST /notices/7/resend`; (c) `DELETE /sessions/s-ivo`; (d) `POST /students/Davi/absences` without the key.
:::

::: solucao
(a) It does not: storing the same phone number twice leaves the same phone number. Watch out for another case: if somebody stored a different number **in between**, the late repeat wipes the new one. Idempotent does not mean immune to order. (b) It does: the family receives another message. Require a key. (c) The effect is the same, the session does not exist. The code may be 204 the first time and 404 the second; the definition speaks of the effect, and not of the response. (d) It does. Refuse without the key, as the lesson does.
:::

::: exercicio 2. The key born at the wrong time
A colleague generates the key **inside** the function that sends, and that function is called again when the network fails. What does the theorem say about $f$? Where should the key be born?
:::

::: solucao
Each attempt brings a different key. So $d$ is the number of attempts, and $f = f_0 + d$ counts them all. The theorem is still true, and the promise to Lia was broken: it guarantees one effect per **key**, and not per intention. The key is born with the person's gesture, on pressing the button, and is kept on the device until the response arrives.
:::

::: exercicio 3. How many senders
On a rainy day there are 168 notices, 20 seconds each, with registers over 19.5 minutes. The school wants the last wait to be at most 5 minutes. Use the theorem to find the minimum number of senders. Does it guarantee that this number is enough?
:::

::: solucao
You need $\frac{168 \times 20}{60\,k} - 19{.}5 \le 5$, that is, $56/k \le 24{.}5$, and $k \ge 2{.}29$. It takes 3. The theorem gives a floor: with 2 it is **impossible**, however the queue is organised. With 3 it does not forbid it, and does not guarantee it either. Simulating with three, the worst wait is 80 seconds, and the promise fits with room to spare.
:::

::: exercicio 4. The meaning that moved
The `absences` field is still an integer. Give two changes that the shape checker approves and that mislead the dashboard, besides the one the lesson showed. For one of them, write the example Joana should hand over.
:::

::: solucao
Counting per **lesson** instead of per day: somebody who misses a morning of five lessons goes from 1 to 5. Starting again from zero each **half-term** instead of each year. An example for the first: "with a whole morning missed, five lessons on the same day, I expect 1". A good example has the input data, the expected number and a sentence saying why.
:::

::: exercicio 5. Written answer: saying no
Rosana, a coordinator, writes on the eve of a visit from the education department: "I need the API to send to my email, every day, the list of who was absent, with the family's phone number and the reason. It's for today." The reason may contain health information. Answer in up to 90 words.
:::

::: solucao
One possible answer: "Rosana, I won't send the list with reasons and phone numbers by email: copies end up in inboxes we don't control, and the reason may be about a child's health. For tomorrow's visit, I can have a screen by 17:00 today with the total absences per class and per day. If you need to ring the families, the office already has the contacts. What will you use the list for? If it's something else, I'll think it through with you."

**Marking, from 0 to 5.** The no appears in the first sentence, without "unfortunately perhaps" (1). The reason is a consequence for somebody, and not a rule without an owner (1). There is an alternative with a time (1). It asks what the list is for (1). It respects the person asking: no law lecture, no irony (1). Give 2, at most, to anyone who said yes and means to sort out the email later.
:::

::: exercicio 6. Spoken answer: the date slipped
It is the 20th. The outbox took 4 days instead of 2, and the chance of making the 26th has fallen below half. Record up to 60 seconds for Otávio.
:::

::: solucao
"Otávio, the 26th has become unlikely, and I'm telling you today so that there's time to choose. One part took twice as long. I have two paths: automate only Years 6 and 7 on the 27th, and the rest on 6 April; or everything on the 6th. I prefer the first, because the office gets some rest sooner. I've already spoken to Selma, and she can manage one more week, no more than that. Can you answer me by midday on Monday?"

**Marking, from 0 to 5.** The news comes in the first sentence (1). It gives useful notice and says that is why (1). It brings at least two paths with dates, and a preference (1). It says who else is affected and what that person's limit is (1). It asks for a decision by a time (1). Take off one mark if more than a third of the time goes on apologies or the story of the cause.
:::

::: exercicio 7. The agreement for the night
Write, in up to ten lines, the on-call agreement for a team of three people looking after the appointment system of a clinic. The clinic opens from 7:00 to 19:00.
:::

::: solucao
An example: "1. Monday to Friday, 6:30 to 19:30, one person per week answers within 15 minutes: rota on the wall, published a month ahead. 2. At night and at weekends nobody is on call, and the system's screen says so. 3. The phone rings only if the clinic cannot book **and** the person can act. 4. If the supplier is down, reception uses the paper sheet, which is in the drawer. 5. Swapping weeks is free, with a note to the group. 6. Anyone called out of hours takes the next day off, and the case is reviewed the same week. 7. Management accepted the night risk on 3 April, and reviews it in October."

**Marking, from 0 to 5.** It says when nobody is there, and the system's users know (1). Every call has a possible action (1). There is a path without the system (1). Compensation and predictability in writing (1). Somebody with power accepted the risk, with a date (1).
:::

::: exercicio 8. Qualifying case: the inherited promise
A fictional case. You take over the API of a group of 12 schools. The contract, signed by somebody who has left, says: "available 24 hours, notices within 5 minutes". The team has 4 people. Last month's data:

| Measure | Value |
|---|---|
| notices within 5 minutes | 91% |
| late notices that came on a rainy day | 7 in every 10 |
| phone calls between 22:00 and 6:00 | 34 |
| calls in which somebody could do something | 3 |
| cancellation requests because of delay | 0 |

**Bento**, from sales, says that touching the contract "opens the door for the client to leave". **Noemi**, from the team, has already said she will not be on call in April. The director wants a one-page proposal. What do you propose, with which numbers, and whom do you hear first?
:::

::: solucao
**What the numbers say.** Of 34 calls at night, 31 allowed no action: 91% noise. Cutting them makes nothing worse for the schools and gives nights back to four people. The delay gathers at the peaks, which points to more senders, and not to more on-call work. And the zero in the last row is ambiguous. Perhaps nobody minds, or perhaps nobody noticed that they were entitled to something.

**One defensible proposal.** This week, an alarm only when there is an action. Within a month, extra senders on rainy days, with the cost in writing. In the contract, replace "24 hours" with the schools' opening times and "within 5 minutes" with a target in percentages, such as 98% per month, with what happens if it is missed. Offer the schools something in return: the contacts screen for when sending fails. Before that, hear Noemi, two schools and Bento, in that order. Noemi first because the night is hers.

**Another, also defensible.** Keep the contract and buy a night support service. It costs more, protects the sale and only makes sense if some school uses the system at night. Ask before buying.

**What divides the panel.** Telling the schools that the promise was being broken in 9% of the notices. Keeping quiet is risky: the data exist, and so does the contract. Telling without having the fix is alarming. The best answer tells them, with a date for the fix, and consults whoever looks after contracts before writing.

**Marking, from 0 to 5.** It separates noise from delay, with the sum (1). The proposal changes the technology **and** the contract (1). It treats the zero as a doubt, and not as proof (1). It takes Bento's fear and Noemi's limit seriously, without calling anyone an obstacle (1). It says who decides and who accepts the risk (1).
:::

## A small study that fits into two months
**Question.** Does showing people the distribution of their own history change the date they promise? **Method.** Ask 30 people from software teams for three estimates for real tasks of the week. For a randomly drawn half, first show the ratio between actual and estimated for their last five tasks. **Measure.** The share of tasks delivered by the date given, and how many days of slack the person asked for. **Threats.** People who know they are being measured run faster; tasks change size along the way; and thirty people only show large differences. **Ethics.** Each person's history stays with them, and nothing goes to management.

# lembrar
## What is still open
::: aberto What does a "no" cost at work?
The studies cited measured invitations and requests between strangers, or deadlines in controlled scenes [@givi2024; @whillans2022]. In this search, we did not find one that followed refusals of technical requests in software teams and what came afterwards for the person who refused. **How to investigate:** read, with consent, the requests recorded over six months, mark those accepted, refused and refused with an alternative, and compare the collaboration that followed. **Threat:** those who refuse may already be the ones with more power. **What would change this lesson:** seeing that the alternative does not protect people at the start of their career.
:::

::: aberto Waiting or calls: what is tiring about being on call?
The 2017 review asked for studies that separate nights with and without a call, with sleep measured by a device [@hall2017, p. 18 of the manuscript]. The answer changes the design. If the problem is the call, reduce alarms. If it is the waiting, reduce **nights on call**, even silent ones.
:::

::: aberto Can the meaning of a field be checked without anybody?
Checkers compare name, type and whether a field is required. The change of meaning got past all of them in this lesson, and only a human example caught it. How much of that work a tool can propose, from the way the field is really used, is a question worth a project.
:::

## For Monday morning
- Look for an adverb in your promises, "fast", "always", "soon", and replace it with a number and a condition.
- Divide actual by estimated for your last five tasks. Take that to the next conversation about dates.
- Faced with a request you are going to refuse, answer the need: the no, the consequence, what they can have and at what time.
- Count the alarms this month in which somebody could do something. Switch off the others.
- Write in one line when **nobody** is on call, and ask somebody with the power to accept it to do so.
