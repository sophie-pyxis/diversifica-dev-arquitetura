# ideia
## The name came from a program that had to choose
The expression was born in **evolutionary computing**, a way of solving problems by trial. The program creates many solutions, scores each one, discards the worst, shuffles the best together and repeats. The score comes from the fitness function. Without it, the program does not know what getting better means.

Neal Ford, Rebecca Parsons and Patrick Kua took the term into software architecture in a book published in 2017. The book's page of exercises explains the borrowing: in evolutionary computing, the function sums up how close a solution is to the goal; in architecture, it makes an **objective assessment of the integrity of some characteristic** of the system [@katas]. The technology radar of the company where all three worked repeated the definition that year, and added that existing tests, metrics and monitors all fit inside it [@radar2017]. The book is paid for and we did not read it for this lesson. What we attribute to it comes from these open pages.

Looking at a measure in this way was already familiar in software engineering. Mark Harman and John Clark argued in 2004 that any metric can be seen as a fitness function: besides assessing a program, it can **guide the search** for a better one [@harman2004]. It is the same metaphor put to another use. Compare the two.

| | in evolutionary computing | in architecture |
|---|---|---|
| who creates the variations | the program, at random | people, on purpose |
| what the function returns | a score | nearly always pass or fail |
| what is done with the result | the best solutions carry on | the change carries on or goes back for repair |
| what happens without it | the search wanders | the system keeps changing, with no warning |

The last row holds the most important difference. In the algorithm, the function **pulls** upwards. In everyday architecture, it **holds** things so that they do not fall. A rule that can only say "do not import the database" will never suggest a better design. Anyone who expects evolution from a list of bans has asked the metaphor for more than it gives. This reading is the lesson's own.

## Six parts, and the missing one is nearly always the last
"An objective assessment of integrity" sounds good and leaves a great deal open. To use it, take it apart.

::: definicao Architectural fitness function
A set of six parts: a **characteristic** that some decision set out to protect; a **measure** calculated from the system; a **scope**, which says where to measure; a **limit**, which separates pass from fail; a **moment** at which the measuring is done; and an agreed **response** for when it fails.
:::

The definition is the lesson's, built on top of the authors' one. The first four parts fit into code. The last two are agreements between people. The club's program has the first four. It prints "fail" and ends. If nobody has agreed what happens next, it is a more modern notice board.

Notice the role of the first part. The `banned` list is not the characteristic. The characteristic is "being able to change the database without touching the ticket rules". The list is a **stand-in measure**: we suppose that, without the import, the change remains possible. The supposition can fail. The ticket may store its date in a format that only that database understands, without importing anything. A green rule says that the measure is fine. The characteristic is another conversation, and [aula:goodhart] shows what happens when someone confuses the two, on purpose or in a hurry.

## The practice is twenty years older than the name
In 1992, Dewayne Perry and Alexander Wolf wrote the paper that helped to found the study of software architecture. In it they separated two problems that are now often mixed up [@perry1992, p. 43]:

- **Erosion** is what comes from **violating** the architecture. Their example is taking out a wall that holds the house up.
- **Drift** is what comes from **not caring** about it. The system does not collapse. It loses coherence and becomes hard to adapt.

The same text asks for a clear statement of what bears the load and what is decoration [@perry1992, p. 44]. That advice, three decades old, is the best test we know for choosing rules. Automate the walls. Leave the colour of the paint to conversation.

A fitness function catches erosion, because erosion breaks a written rule. It hardly ever catches drift, because in drift no rule has been broken. Each change is right by itself, and the whole slowly loses its shape. Keep this distinction: it explains a good share of the disappointments.

Three years later, Gail Murphy, David Notkin and Kevin Sullivan published the **reflexion model**, which became the basis of many checking tools [@murphy1995]. A person draws the boxes and arrows they believe in, writes a map that links files to boxes, and the program compares this with the calls that exist in the code. The comparison has three results:

$$ \text{convergences} = H \cap S \qquad \text{divergences} = S \setminus H \qquad \text{absences} = H \setminus S $$

$H$ is the set of arrows in the drawing, and $S$ the arrows the code shows after passing through the map. The club's program looks for one type only, the divergence. Absences appear when the rule is "every access *must* go through the audit", and an `if` that looks for banned imports will never find them.

```svg alt="Two overlapping sets: the drawing and the code. Only in the drawing lies absence; in the middle, convergence; only in the code, divergence" legenda="Three regions. This lesson's program watches the one on the right. The one on the left needs another rule, one that looks for what ought to exist."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><circle cx="156" cy="124" r="92" fill="#1f3a5f" fill-opacity=".7" stroke="#6aaeff" stroke-width="2.5"/><circle cx="244" cy="124" r="92" fill="#43262a" fill-opacity=".6" stroke="#fb8b8b" stroke-width="2.5"/><text x="110" y="22" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">the drawing</text><text x="290" y="22" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the code</text><text x="104" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">absence</text><text x="200" y="112" font-size="15" text-anchor="middle" fill="#34d399">conver-</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#34d399">gence</text><text x="292" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">divergence</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#facc15">this lesson's rule watches the right side only</text></svg>
```

The authors describe two uses that show its reach. In a one-hour session, a specialist compared the idea he had of a Unix system with 250,000 lines of code [@murphy1995, p. 19-20]. And an engineer at Microsoft computed the model several times a day, for four weeks, over Excel, which had more than a million lines [@murphy1995, p. 24]. The second case already had the repetition that we now hand to the delivery pipeline.

So what did the 2017 name add? Two things, in our reading. It put under one word both the structure of the code and the qualities seen in production, such as time and security. And it placed the check in the routine of whoever changes the system, in place of a visit from an auditor.

## Neighbours that get confused with it
- **Unit test.** It checks whether one part does what it should. A fitness function checks a property that cuts across parts. The two can use the same tool.
- **Style rule.** Variable names and line length matter for reading. If nobody can say which decision the rule protects, it is style, and deserves another place and another severity.
- **Decision record.** The [aula:adr] keeps the reason. The rule keeps the "you may not". Each ages badly without the other: a rule with no reason turns into superstition, and a reason with no rule turns into a memory.
- **Quality requirement.** The measurable scenario comes first, in [aula:atributos]. Without it, the limit is a guess.
- **Accepted deviation.** What to do with a violation that will stay for a while is the subject of [aula:dividaregistro].
- **The types.** When to run it, how far it reaches and whether the limit is fixed or moving are left for the next lesson, [aula:tiposfitness]. A ready-made set is in [aula:cincofitness].

## Two good rules can fight
The authors' page gives the example that justifies having more than one function: keeping ready-made answers in memory improves speed and may, with nobody meaning it to, harm security [@katas]. It is worth doing the sums on that example.

For a while, the club stores the answer to "may this person come in?". The speed rule asks for an average response of up to 200 milliseconds, and tests show that this happens only if the answer is stored for **10 minutes or more**. The security rule says that a cancelled ticket stops working within **5 minutes at most**. The numbers are invented.

Each rule is reasonable by itself. Together, they ask for a time that is both above 10 and below 5. There is none. The set of designs that satisfy both is empty **within this design**.

This is where fitness functions do their best service, and it is not holding anything up. They show, with a number, that two recorded decisions do not fit together. There are three ways out, and none belongs to the machine. Change the design, for instance by telling the memory when a ticket is cancelled. Loosen one of the rules, with the name of the person who accepted it. Or admit that one of them was never a wall. Whoever settles the fight by editing the limit until it turns green has chosen the second way out without telling anyone. How to weigh one thing against another is the subject of [aula:tradeoff].

## Not every rule deserves to be a rule
The law has long discussed when to write a precise order ("up to 80 km/h") and when to leave a principle ("drive with care"). Louis Kaplow summed up the exchange in 1992. A precise rule usually costs more to **create**. A principle costs more to **apply**, because each person and each judge has to interpret it again. And if the rule is cheap to consult, behaviour tends to follow it more closely. The price is that it errs at the edges: it catches what it should not and lets through what it should catch [@kaplow1992].

Translate that for the club. "Keep the domain clean" is a principle. "Nothing in `domain/` imports `sqlite3`" is a rule. Writing the second took an afternoon. Applying it takes a second per change. The first cost nothing and charges ten minutes of conversation at every review, with different answers depending on who reviews.

From this comes a test that we shall use to the end: **automate what repeats often, has a clear edge and costs dearly when it gets through**. If the situation arises once a year, or if the right answer depends on the case, conversation is cheaper and errs less.

# imagine
## The soles show what the boot has, and not how the person plays
**Where it works.** A metal stud is visible, the answer is yes or no, and the check happens **before** the match. A good architecture rule has all three qualities. Whoever checks on the way off the pitch only counts the injured.

**Where it misleads.** The person looking at soles by the door sees every sole. A code checker sees only what it has learnt to recognise. If someone walks in with studs of a metal it does not know, it says "you may pass" in the same voice as always. A human doorkeeper would at least find it odd.

**What it hides.** Somebody decided that metal is not allowed. Perhaps the pitch has changed and metal studs are now the safest. The doorkeeper does not know that, and a player who is late for the match will not open that discussion at the door. The analogy hides two questions: who wrote the rule, and to whom one complains about it.

# preveja
## We think that seeing the problem leads to fixing it
It is the most common prediction of anyone who installs a checker: "now that it shows on the screen, people will sort it out". Research contradicts it in very different places.

Jacek Rosik and colleagues followed the development of a commercial system, using the reflexion model to find the deviations. The system moved away from its design during the very first build. And finding the inconsistencies **was not enough** to get them removed, in the small, informal team they studied [@rosik2011]. It is a single case, and we read the abstract. The direction, though, repeats itself.

At Google, one of the attempts to use a Java analyser included a company-wide drive. People examined 3,954 warnings, opened a bug record for 44% of them and fixed **16%** [@sadowski2018, p. 61]. Many warnings were true. They were not important enough.

At Facebook, the team behind the Infer analyser gave lists of 20 to 30 problems to the people best placed to solve them. The fix rate stayed close to **zero**. Then they switched on **the same analyser, with the same error rate**, at the moment a change was sent for review. The rate went above **70%** [@distefano2019, p. 3 of the manuscript].

```svg alt="Two bars: a list handed over outside the work, fix rate near 0%; a comment inside the change, fix rate above 70%" legenda="The analyser is the same and is wrong equally often. Only the moment at which the person gets the warning changed."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">a list, outside the work</text><rect x="16" y="42" width="6" height="34" rx="3" fill="#fb8b8b"/><text x="34" y="65" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">near 0%</text><text x="16" y="112" font-size="15" text-anchor="start" fill="#a9b7c6">a comment inside the change</text><rect x="16" y="124" width="259" height="34" rx="5" fill="#34d399"/><text x="286" y="147" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">over 70%</text><text x="200" y="194" font-size="15" text-anchor="middle" fill="#e6edf3">share of reports that were fixed</text></svg>
```

The people there gave two reasons. One is the effort of switching subject: a warning about something else forces you to put away what was in your head and load up the old problem. The other is relevance: the warning is about the code the person has written a moment ago [@distefano2019, p. 3 of the manuscript]. These are the company's own numbers, on program bugs and not on architecture. Even so, they change the first question. Before "what shall we check?", ask "who will have this code open when the warning arrives?".

## We think every violation is a programmer's mistake
In his doctorate at the Federal University of Campina Grande, in Brazil, João Brunet Monteiro studied the rules of three systems and what became of their violations [@monteiro2014, p. 64].

| system | violations found | exceptions or not dealt with |
|---|---|---|
| Eclipse, versions 3.4.2 to 3.5 | 372 | 64% |
| Eclipse, versions 4.2.2 to 4.3 | 229 | 99% |
| BeeFS | 142 | 71% |
| e-Pol | 246 | 68% |

Most were not a problem for the people who maintained the system. The author reads this as a sign that the written rule was too general. The column joins two things, and it is best not to forget it: for Eclipse, "not dealt with" means that nobody touched it, and the study could not ask case by case whether it was acceptable.

An honest prediction for the first run of your rule, then, is this: a great deal will show up, and a large part of it will teach you that **the rule** was wrong.

## We think that whoever violates it does not know the rule
If that were so, a training course would solve it. The same study gathered 137 answers about why the violating code was written. One answer could fall into more than one category [@monteiro2014, p. 67]:

| cause given | times |
|---|---|
| it was the path of least effort | 68 |
| did not know the rule | 25 |
| deadline | 23 |
| the part was in the wrong place | 18 |
| copied from another piece of code | 14 |

Not knowing does appear, a long way behind. The winner is the shortcut. That gives a design clue: a message that says only "forbidden" fights cause number two. One that says "use `Sales.record()` instead" fights number one, because it makes the right path the shorter one.

::: limite Where these causes come from
They come from three Java systems: Eclipse, a huge open project, and two smaller closed systems, one of them built for Brazil's Federal Police. The answers came from 24 people [@monteiro2014, p. 52-53]. The causes are what people **said**, and not what was observed. Nobody enjoys saying that they did not know. The number 25 may be low for that reason.
:::

# rodar
## The import that arrives by a side road
The lesson's program looks at one file at a time and asks: do you import the database? The club's decision, however, says that the domain *knows nothing* about the database. Knowing can go through intermediaries. Here is a project in which each module appears with the ones it uses.

```python rodar
uses = {
    "domain.ticket": ["domain.price", "common.dates"],
    "domain.price": [],
    "common.dates": ["common.config"],
    "common.config": ["sqlite3"],
    "storage.sales": ["domain.ticket", "sqlite3"],
}


def path(start, target):
    queue, seen = [[start]], {start}
    while queue:
        trail = queue.pop(0)
        for nxt in uses.get(trail[-1], []):
            if nxt == target:
                return trail + [nxt]
            if nxt not in seen:
                seen.add(nxt)
                queue.append(trail + [nxt])


for module in uses:
    if module.startswith("domain."):
        direct = "sqlite3" in uses[module]
        found = path(module, "sqlite3")
        print(module)
        print("  direct:", "fail" if direct else "pass")
        print("  path:", " > ".join(found or ["none"]))
```

The direct rule approves `domain.ticket`. The path shows that it depends on the database in three steps: it uses the dates, which use the configuration, which opens the database. Changing the database will break ticket sales, and the checker said that all was well.

There are two ways out. One is to look for paths, as the program above does. The other is cheaper and needs an idea: give each module a **floor**.

::: teorema If every step goes down, no path goes up
Give each module $m$ a number $r(m)$, its floor. Suppose that every direct dependency $m \to n$ satisfies $r(n) \le r(m)$. Then every module that can be reached from $m$, by any path, is on a floor lower than or equal to $r(m)$.
:::

::: demonstracao
By induction on the number of steps in the path. With zero steps, the module is $m$ itself, and $r(m) \le r(m)$. Suppose it holds for paths of $k$ steps and take one of $k+1$: it goes from $m$ to some $p$ in $k$ steps and takes one more, $p \to n$. By hypothesis, $r(p) \le r(m)$. By the rule, $r(n) \le r(p)$. So $r(n) \le r(m)$.
:::

The practical consequence is large. If the database is on a floor **above** the domain, and every direct arrow goes down or stays level, no path from the domain reaches the database. Checking step by step becomes enough, with no search.

The condition everyone forgets is the word "every". In the example, `common` had no floor. Give it any number you like and look: if `common` is above the domain, the arrow `domain.ticket` → `common.dates` goes up, and the rule catches it. If it is level with the domain or below, the arrow `common.config` → `sqlite3` goes up, and the rule catches it there. **There is no floor for `common` that hides the deviation.** What hid it was having no floor at all. That is why the first check in a set of rules should be: does every module belong to some group?

```svg alt="Floors: database at the top, domain in the middle; one arrow goes down from the domain to common, and another goes up from common to the database, marked in red" legenda="Follow the arrows from the domain. The first goes down and is allowed. The one leaving common goes up to the database, and that is the one the floors rule catches."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="70" y="20" width="200" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="170" y="51" font-size="15" text-anchor="middle" fill="#e6edf3">database (floor 2)</text><rect x="70" y="112" width="200" height="50" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="170" y="143" font-size="15" text-anchor="middle" fill="#e6edf3">domain (floor 1)</text><rect x="70" y="204" width="200" height="50" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="170" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">common (floor ?)</text><path d="M170 164V194" stroke="#34d399" stroke-width="3"/><path d="M170 203l-7 -12h14z" fill="#34d399"/><text x="184" y="188" font-size="15" text-anchor="start" fill="#34d399">goes down: allowed</text><path d="M272 229H330V45H284" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="8 5"/><path d="M273 45l12 -7v14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M272 229H330V45H284"/></circle><text x="342" y="132" font-size="15" text-anchor="start" fill="#fb8b8b">goes</text><text x="342" y="152" font-size="15" text-anchor="start" fill="#fb8b8b">up: fail</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">any floor for common exposes one arrow</text></svg>
```

Folders called `common`, `util` and `shared` are the natural candidates for having no floor. Everyone uses them, nobody owns them, and the banned dependency passes through them without asking. The history of layers, and what to do when one needs to skip another, is in [aula:camadas].

## What you may believe when it comes out green
Green means "I did not find any". How much that is worth depends on how well the tool looks, and that number has been measured.

Leo Pruijt and colleagues tested ten architecture-checking tools for Java. They built a program with 34 types of dependency and counted how many each one could see. On average they saw **77%**. In a module of a real program, FreeMind, the tools reported on average **72%** of the dependencies that broke the rule [@pruijt2017, p. 273]. The best of them missed 18 out of 109. The worst missed 46 [@pruijt2017, p. 306].

What does that do to confidence? Suppose you think a violation is as likely as not, and that the tool sees each one with a chance of 72%, independently of the others. Bayes' rule says how much doubt is left after the green.

```python rodar
def green(left, finds):
    return (1 - finds) ** left


def belief(before, left, finds):
    silent = before * green(left, finds)
    return silent / (silent + 1 - before)


print("violations  comes green   after green")
for many in [1, 2, 5]:
    v = green(many, finds=0.72)
    c = belief(0.5, many, finds=0.72)
    print(f"{many:9} {v:11.1%} {c:17.1%}")
print("a type the tool cannot see:")
print(f"{5:9} {green(5, 0):11.1%} {belief(0.5, 5, 0):17.1%}")
```

Read the first row. If there is a single violation, the tool comes out green 28% of the time, and the doubt falls from 50% to 22%. That is better, and it is far from zero. With five violations, green almost never happens: the tool misses some, and hardly ever misses all.

The last row is the one that matters. When all the violations are of a **type** the tool does not recognise, five are as invisible as one, and green teaches nothing. The doubt goes in at 50% and comes out at 50%. Real mistakes are like that: they do not come drawn by lot, they come in blocks. The study found ten hard types, linked to inheritance and inner classes, and in the five open programs examined they made up at least 47% of the dependencies [@pruijt2017, p. 306].

::: limite What the calculation does not say
The starting 50% and the independence are the lesson's choices. The tests were done in Java, with versions of tools that are more than ten years old. The 72% serves to show the shape of the reasoning. For your tool the number is different, and the section "Line by line" shows how to start measuring it.
:::

## "We are 97% compliant" can mean three things
Compliance dashboards show a percentage, and it hides a choice: a percentage **of what**? An invented system has 40 modules, a thousand dependencies and 10 rules. There are 30 violations, all in 3 modules, and all of the same rule.

| what is divided | sum | index |
|---|---|---|
| dependencies with no violation | 970 of 1,000 | 97% |
| modules with no violation | 37 of 40 | 92.5% |
| rules with no violation | 9 of 10 | 90% |

All three are true. The first is the most common, and the one that improves most readily with nothing done. Write a thousand new, innocent dependencies without touching the 30 old ones: the index goes to 98.5%. The system grew, and the illness is the same size. Knodel uses an index of this kind in his cases, and takes care to give the quantity too: the product at 72.7% compliance had more than 2,000 violations [@knodel2011, p. 14].

If you are going to show a single number, show a **count**: wall violations with no record. It has a natural target, zero. It does not improve when the system puts on weight. And each unit of it is a file with a name, which someone can open.

## What it costs to wait to find out
The option turned down in the lesson was a review every three months. A small model shows the size of the difference. A violation is born every five days. Fixing it on the spot takes half a day. Each day it stays in the code, other parts lean on it, and the repair grows by a tenth of a day. The numbers are invented.

```python rodar
def simulate(gap, days=360):
    open_ones, spent = [], 0.0
    for day in range(1, days + 1):
        if day % 5 == 0:
            open_ones.append(day)
        if day % gap == 0:
            for born in open_ones:
                spent += 0.5 + 0.1 * (day - born)
            open_ones = []
    return spent


base = simulate(5)
print("checked every    days of repair   times the base")
for gap in [5, 30, 90, 180]:
    spent = simulate(gap)
    print(f"{gap:9} days {spent:15.0f} {spent / base:16.1f}")
```

At every three months, repair costs 9.5 times what it costs someone who checks all the time. The closed formula explains why. If repair costs $a + b\,t$ for a violation that is $t$ days old, and the review happens every $T$ days, the average age is close to $T/2$, and the average cost is close to $a + b\,T/2$. The price of being born, $a$, you pay in any case. The rest is rent on the wait, and it **grows in proportion to the interval**.

The parameter that decides is $b$, how deeply a violation takes root. One of the people interviewed by Nour Ali and colleagues described this $b$ with no formula: it is like pulling a thread in an old jumper and watching the whole garment come with it, because everything depends on everything [@ali2018, p. 239]. If $b$ is zero, reviewing once a year costs the same as reviewing all the time. Rules about things that do **not** take root, such as a file's name, are in no hurry.

Has anyone measured how much a violated structure weighs? Jens Knodel set people the same task on two versions of the same program, one faithful to the architecture and one full of violations. Across three rounds, those given the violated version took 112 minutes on average, and those given the other took 55. The first group's answers were 70% correct, against 99% [@knodel2011, p. 19]. The rounds had 4, 8 and 16 people, most of them students, with one program only [@knodel2011, p. 18]. In the round done with professionals, the difference in time was much smaller: 103 minutes against 88.

::: experimento Measure your own "b"
Take the last three violations that somebody fixed. For each, find in the history the day it was born and the size of the repair in files touched. Three points prove nothing. They show whether it is worth looking at the next twenty.
:::

# linhas
## The card the program does not show
The lesson's code has seventeen lines, and the complete rule has more. Fill in what is missing before you turn the check on for other people.

::: exemplo The club's rule 1, the whole card
**The decision it protects.** Record 7: being able to change the database without touching the ticket rules.

**What is measured.** Imports, direct and by path, of `sqlite3` or `requests` starting from `domain/`.

**What it does not measure.** A module name built while the program runs; a date format that only that database understands; a table read by two programs.

**Limit.** Zero violations without a recorded deviation.

**When it runs.** On every change, before it goes in. It takes two seconds.

**What the message says.** "`domain/ticket.py` imports `sqlite3`. The domain knows nothing about the database (record 7). Use `Sales.record()`. If the rule does not suit this case, talk to Dalva."

**Who looks after it.** Dalva maintains the rule. Anyone in the team may propose a change.

**How we know it works.** Seven control cases, run along with it.

**When it dies.** If record 7 is replaced, the rule goes the same day.
:::

The message line carries more than it seems to. It joins the fact, the reason, the right path and a person. The tables in "Predict" showed that the most cited cause of a violation is the path of least effort. A message that teaches the right path works against the main cause. Teams at Google arrived at a similar test for the warnings they show in code review: anyone can understand it, it says how to fix the problem, and at most 10% of them are useless to the reader [@sadowski2018, p. 62].

Their definition of "useless" is worth keeping. A warning counts as an error if the person **did nothing good with it**, even if it was technically right [@sadowski2018, p. 59]. The judge is the reader, and not the person who wrote the rule.

A new rule in an old system meets a stock of violations. There are two tools for that, already explained in other lessons: freezing the old ones and blocking only the new, in [aula:camadas], and the ratchet that only lets the total go down, in [aula:dividaregistro]. Choose one before the first day. Turning on a rule that is born red teaches, at its very first showing, that red is normal.

## No checker is always right, and this can be proved
It would be good to have a program that read any code and answered, without error: "when this runs, will it import the database?". It does not exist. Not for want of effort.

::: teorema There is no perfect checker of what happens at run time
There is no program $V$ that takes any Python program, always stops and always answers correctly whether running it ends up importing `sqlite3`.
:::

::: demonstracao
Suppose $V$ exists. Take any program $Q$ with no input. Write another, $P_Q$, with two parts: the first **simulates** $Q$ step by step, inside an interpreter that never imports anything for real; the second, which starts only if the simulation ends, is the line `import sqlite3`.

If $Q$ stops, $P_Q$ reaches the second part and imports the database. If $Q$ never stops, $P_Q$ is stuck in the simulation and does not import it. So asking $V$ whether $P_Q$ imports the database is asking whether $Q$ stops. $V$ would always answer, correctly, whether any program stops. It has been known since Turing that no program does that. So $V$ does not exist.
:::

The argument serves for almost anything you might want to know about how programs behave. The general result carries the name of Henry Rice, who published it in 1953 [@rice1953].

::: lema The errors do not run out
Every checker that always stops and always answers is wrong about infinitely many programs.
:::

::: demonstracao
Suppose it were wrong about only a finite number. We would put those programs in a table, with the right answer beside each. The new checker would look in the table and, if the program was not there, use the old one. It would always be right, and the theorem says that this does not exist.
:::

Patching case by case, then, never comes to an end. What you can do is **choose which side to err on**.

| choice | what comes out | when it suits |
|---|---|---|
| when in doubt, accuse | false alarm: good code is blocked | the harm is serious and cannot be undone, such as exposed personal data |
| when in doubt, let it pass | false silence: a deviation is approved | the harm can be repaired later, and the team's patience is short |
| when in doubt, **ask** | a separate notice: "I could not decide" | almost always, and hardly anyone offers it |

There is also a side exit, and it is the one the club's program uses. Change the question. "What will happen at run time?" has no guaranteed answer. "Is there an `Import` node with this name in the text?" does, because the text is finite and so is the tree. The rule becomes a rule **about the writing**, and not about the behaviour. It is honest if the card says so. To close the gap, many teams also ban the construction that confuses it: "in `domain/`, no `__import__` and no `importlib`". What cannot be analysed may not be written there.

```svg alt="A scale with two opposite errors: false alarm on the left, false silence on the right; in the middle, declared doubt" legenda="Every automatic checker errs to one side. The choice is which error costs less, and whether the doubt will be said aloud."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M200 186L172 214H228z" fill="#334155"/><path d="M40 92L360 92" stroke="#94a3b8" stroke-width="4"/><path d="M200 92V188" stroke="#94a3b8" stroke-width="4"/><rect x="12" y="104" width="148" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="86" y="128" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">false alarm</text><text x="86" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">blocks good code</text><rect x="240" y="104" width="148" height="58" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="314" y="128" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">false silence</text><text x="314" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">passes the drift</text><rect x="112" y="20" width="176" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="42" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">doubt, said aloud</text><text x="200" y="63" font-size="15" text-anchor="middle" fill="#e6edf3">“undecided”</text><text x="200" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">no setting brings both sides to zero</text></svg>
```

## Who checks the checker
The lesson gave the rule: test it with a case that should fail. One case is not much. Three families cover the most common mistakes.

- **Must fail.** Every way of writing what is banned.
- **Must pass.** Things that look alike and are allowed. Without these, a checker that accuses everything looks excellent.
- **Must complain that it did not look.** The rule applied to nothing.

```python rodar
import ast


def rule(files, folder, banned):
    looked, found = 0, []
    for path, text in files.items():
        if not path.startswith(folder):
            continue
        looked += 1
        for node in ast.walk(ast.parse(text)):
            names = []
            if isinstance(node, ast.Import):
                names = [i.name for i in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [node.module or ""]
            for name in names:
                if name.split(".")[0] == banned:
                    found.append(path)
    if looked == 0:
        return "error: no file looked at"
    return "fail" if found else "pass"


cases = {
    "plain import": "import sqlite3",
    "from import": "from sqlite3 import connect",
    "submodule": "import sqlite3.dbapi2",
    "alias": "import sqlite3 as s",
    "comment only": "# import sqlite3",
    "similar name": "import sqlite3_fake",
    "built name": "__import__('sql' + 'ite3')",
}
for name, text in cases.items():
    project = {"domain/a.py": text}
    print(f"{name:17}", rule(project, "domain/", "sqlite3"))
moved = {"core/a.py": "import sqlite3"}
print("renamed folder   ", rule(moved, "domain/", "sqlite3"))
```

The first four rows are the cases that must fail, and they do. The next two must pass, and they do. The seventh is the gap the theorem promised: the name is built on the spot, the rule says "pass", and the card has to own up.

The last row is the most treacherous in real life. Somebody renamed the folder from `domain` to `core`. No file starts with `domain/` any more, the list of violations is empty, and an empty list looks like success. In logic, "every element of an empty set obeys" is true. In the pipeline, that truth is a disconnected alarm showing a green light. The program protects itself by counting what it looked at.

The authors of ArchUnit, a rule tool for Java, took the same decision: by default, the library **forbids** a rule to be evaluated over an empty set of classes [@archunit, section 10.4]. If your tool does not do this, write it yourself: count the files, and fail when the count is zero.

## Is a rule that never fails being obeyed, or is it blind?
Twelve months of green light have two opposite explanations, and the history does not separate them. Either the team respects the decision, or the rule cannot see. You have to provoke it.

**Plant some.** On a test branch, write ten violations on purpose, in different forms, and count how many the rule reports. Ask somebody else to write them: whoever made the rule knows the cases it catches. If eight are reported, the estimate is 80%, and the small sample leaves a wide margin, from about 49% to 94%. It is already far more than you knew before.

**Count twice.** People who estimate the fish in a lake use a trick that works here. They catch some, mark them, put them back and fish again. The marked share of the second catch tells how much of the lake the first one reached.

Do the same with the rule and a person. The rule finds $a = 30$ violations. A person, without seeing the list, reads the code and finds $b = 20$. Twelve are on both lists, $c = 12$. Of the 20 the person found, the rule knew 12, or 60%. If that is the rule's reach over the whole set, then the 30 it found are 60% of the total $N$:

$$ \frac{a}{N} \approx \frac{c}{b} \quad\Rightarrow\quad N \approx \frac{a\,b}{c} = \frac{30 \times 20}{12} = 50 $$

So far, $30 + 20 - 12 = 38$ are known. About 12 would be missing, seen by nobody.

::: limite When the trick misleads
The sum supposes that the rule and the person err independently. As a rule they do not: what is hard for one tends to be hard for the other. In that case the two lists look too much alike, $c$ comes out large and $N$ comes out **small**. Read the 50 as a likely floor, and not as a count.
:::

## Drift breaks no rule at all
Perry and Wolf separated erosion from drift, and a zero-or-one rule catches only the first. What do you do about the second?

A limit does not help, because no value is wrong by itself. Looking at the **direction** does. Once a month, count how many modules each module uses, on average, and how many the domain uses. Set no limit. Set a question: "it has gone up three months in a row; what changed?".

The answer may be good. The system gained a new function, and the links came with it. It may be that nobody can explain it, and there is your drift, seen early. The number accuses nobody. It calls a conversation that no one would have arranged. One caution: if it becomes a target, people will merge modules to lower the count, and the design gets worse while the chart improves.

## "May not" or "may only": the form of the sentence decides who is left out
The club's rule is a list of bans: `sqlite3` and `requests`. Tomorrow somebody installs `psycopg`, another database. The name is not on the list, and the domain now knows a database with a green light.

The opposite form is a list of permissions: in `domain/`, only `datetime`, `decimal` and the domain itself may be imported. Whatever is new comes in as a **suspect**. With a list of bans, whatever is new comes in as **innocent**.

| | list of bans | list of permissions |
|---|---|---|
| a module nobody foresaw | passes | fails |
| typical error | false silence | false alarm |
| work | remembering each danger | clearing each good novelty |
| goes well with | parts that change a lot | the core, which should change little |

Brunet Monteiro saw both in the systems he studied. Overall, "must not depend on" was the preferred form. In the two smaller systems, the teams also chose "can only depend on", because it was shorter to describe the few links allowed [@monteiro2014, p. 59]. The same research leaves a sentence that serves as a tone of voice: the rules existed to **guide** those who program, and not to blame them [@monteiro2014, p. 61].

The size of the target counts too. Eclipse had 838 rules, many about a single class, and 133 violations in the count by type of rule. e-Pol had 24 rules, nearly all about whole packages, and 246 violations [@monteiro2014, p. 59, 62]. The comparison is not clean: Eclipse had been checking its own rules for five years, and e-Pol had never checked. Both explanations, a finer rule and an older habit, fit the numbers.

## A rule that does not read code
The most expensive blind spot of import checking is the database. Two programs that never import each other can depend on the same table. All 19 practitioners heard by Ali and colleagues complained that looking at source code alone is not enough [@ali2018, p. 242].

The way out is another source of facts. The database itself usually keeps the queries it received. With that list, the rule "each table belongs to one program" becomes a count.

```python rodar
import re

queries = {
    "tickets": ["insert into sale values (1)", "select price from event"],
    "gate": ["select * from sale where read = 0", "insert into turnstile values (7)"],
    "diary": ["update event set hour = '19:00'", "select * from event"],
}
pattern = r"\b(?:from|join|into|update)\s+(\w+)"
users = {}
for program, texts in queries.items():
    for text in texts:
        for table in re.findall(pattern, text.lower()):
            users.setdefault(table, set()).add(program)
for table, programs in sorted(users.items()):
    names = ", ".join(sorted(programs))
    status = "fail" if len(programs) > 1 else "pass"
    print(f"{table:10} {status}  {names}")
```

`event` and `sale` have two owners. No import would have given that away. The program has its own gaps: a query built in pieces escapes, a view hides the table underneath, and the list contains only what **ran** in the period. Its card is a different one. Two weak rules in different places see more than one strong rule in a single place.

## Where rules come from
A rule can come from three places, and each has a flaw of its own.

**From whoever decided.** This is the best start, because it brings the reason. The flaw is that people describe the system they remember. Among the causes of violation in the Campina Grande study is the part that lived in the wrong folder: the access was legitimate, and it was the class's home that was not [@monteiro2014, p. 69].

**From the code itself.** Cristiano Maffort, in a thesis at the Federal University of Minas Gerais, in Brazil, proposed heuristics that look at the code and its history and point to whatever departs from the pattern. In two large information systems they pointed to 539 violations, and were right 62.7% and 53.8% of the time [@maffort2014]. Nearly half of what they pointed to was no violation. As a source of **questions** for people who know the system, that is an enormous help. As an automatic rule, it would be a noise machine.

**From whoever suffered.** Last month's incident points to a wall. The flaw is protecting for ever against the last accident, and never against the next.

A one-hour session joins all three. Bring the decision records, a list of oddities taken from the code and the last two incidents. For each candidate, ask: which decision does this protect? Has it been broken before? What did it cost? Keep the one that has all three answers.

Sérgio Miranda shows what is gained when the conversation happens with the code on the table. His tool, for Ruby, found **48 violations the architects did not know about** in three real systems [@miranda2017]. Ruby settles types at run time, and the tool has to guess them. The guessing recovered on average 44% of what watching the execution showed. It is the theorem's lesson again, now with a number.

# quebre
## The comparison that hid the deviation
The lesson's false green comes from a way of writing that the program did not know. There is a finer false green, in which the program sees everything and **summarises** too much.

In the commercial case followed by Rosik and colleagues, the reflexion model found deviations and also **concealed** some. The authors say that this contradicts the technique's good name [@rosik2011]. The abstract does not give the mechanism. One candidate, which is the lesson's reading, lies in the design of the method itself.

The comparison works with arrows between boxes. If the drawing allows `sales` to use `domain`, one right call and one wrong call between the two become the **same** arrow, with the number 2 beside it. The arrow was foreseen, so its colour is that of convergence. The wrong call disappears inside the permission.

```svg alt="Two boxes, sales and domain, joined by a green arrow with the number 2; below, the same arrow opened into two calls, one allowed and one that goes round the agreed door" legenda="Above, what the report shows. Below, what is inside the arrow. A permission between boxes does not say which door to use."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">in the report</text><rect x="14" y="36" width="100" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="64" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">sales</text><rect x="286" y="36" width="100" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="336" y="66" font-size="15" text-anchor="middle" fill="#e6edf3">domain</text><path d="M116 60H272" stroke="#34d399" stroke-width="4"/><path d="M284 60l-13 -7v14z" fill="#34d399"/><text x="196" y="50" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">2</text><path d="M14 108H386" stroke="#334155" stroke-width="2"/><text x="14" y="134" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">inside the arrow</text><rect x="14" y="150" width="92" height="104" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="60" y="207" font-size="15" text-anchor="middle" fill="#e6edf3">sales</text><rect x="286" y="146" width="100" height="46" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">public</text><rect x="286" y="212" width="100" height="46" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="336" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">internal</text><path d="M108 169H272" stroke="#34d399" stroke-width="3"/><path d="M284 169l-12 -6v12z" fill="#34d399"/><text x="192" y="160" font-size="15" text-anchor="middle" fill="#34d399">agreed</text><path d="M108 235H272" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M284 235l-12 -6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M108 235H272"/></circle><text x="192" y="226" font-size="15" text-anchor="middle" fill="#fb8b8b">round the back</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">a wide permission paints both green</text></svg>
```

The remedy is to write the narrowest permission the team can maintain: `sales` may use `domain.public`, and not the whole of `domain`. A wide rule is cheap and blind. A narrow rule can see, and makes work at every honest change. No setting gives you both.

## The 60% figure deserves a second reading
People who defend immediate checking quote an experiment by Jens Knodel. Six teams built a system over 35 days. Three were warned the moment they violated the architecture. Those three caused about **60% fewer violations** [@knodel2011, p. 134]. It is the best experiment we found on the subject, and the author himself describes its limits frankly. Open the box.

- There were **19 students** on a practical course, and a system of 4,377 lines [@knodel2011, p. 125].
- Each team built a **different** part. Three of the parts were libraries, with hardly any outgoing arrows, and had zero violations from beginning to end, apart from one in the final days. All the violations in the group without warnings came from **a single** team, the one building the screen [@knodel2011, p. 127].
- Using the tool was not compulsory [@knodel2011, p. 132].
- Those who used it said, in the questionnaire, that it **did not help** to improve the program [@knodel2011, p. 131].

The second item is the most serious. In practice, the screen team is being compared with the controller and synchronisation teams. Screens tend to depend on everything. Had the screen fallen into the other group, the result might have been reversed.

This discomfort can be given a number. There are 20 ways of dividing six teams into three and three. Even if the three warned teams had come out with the three lowest results, the chance of that happening by lot, with no effect at all, would be 1 in 20. **No** possible result of this design would give stronger evidence than that. The sum is ours.

The effect may be real. The jump from 0% to 70% at Facebook points the same way, with far more people and another type of defect. What you cannot do is write "reduces violations by 60%" in a proposal. What you can write is: "there are signs that warning early helps; let us measure it here".

## Three attempts with an analyser that worked
The paper on Google's tools tells why a good Java analyser did not catch on there, in three attempts [@sadowski2018, p. 61]. It is worth reading as a catalogue of ways to get an introduction wrong.

**The dashboard.** In 2006, the analyser ran every night over all the code and published what it found on a page. It found hundreds of bugs. Hardly anyone opened the page: it lay off the path of people who program, and it mixed the new problem with the old.

**The bug record.** A team began to read the warnings and open a record for each one that mattered. Then came the drive with the 16%. Reading everything by hand does not keep up with the size of the code.

**Code review.** The warning began to appear as a comment on the change. That is the right place. Even so, the integration was switched off, for two reasons: too many useless warnings made people lose confidence, and, since each person could choose what to see, two people looked at the same change and saw different results.

The third attempt is the most instructive, because it got right what the first two got wrong and fell all the same. **The right place does not save a bad rule.** And personal settings, which look like a kindness, take away the quality that makes a rule a rule: being the same for everyone.

For your team, the order of the questions comes from there. Does the warning arrive where the person already is? Does it speak only of what they changed? Is it useful nine times out of ten? Is it the same for everyone? A "no" to any of these predicts that it will be abandoned.

## When the check comes at the end
Knodel gathered industrial cases in which he measured the distance between drawing and code. Two show the price of measuring late.

A maker of measuring instruments had a family of devices on a common core. The first three products, already on the market, followed the architecture in 95.7%, 89.8% and **72.7%** of their links. The third had more than 2,000 violations. Parts meant to serve all of them depended on a single product, and could no longer be reused. A rebuild followed that nobody had planned [@knodel2011, p. 14].

In the other, a suspicious client asked for an independent assessment of a system of millions of lines, built by a contractor. Almost a third of the dependencies between layers broke the design, close to 50,000. The client lost confidence that it could be repaired and **cancelled the project** [@knodel2011, p. 16].

Was the structure the cause of the cancellation? The text also mentions delay, overspending and unreliable functions. The measurement was the last blow to a relationship already going badly. And the person telling the cases is the author of the tool that did the measuring. What can be used is the order of events: in both, the number existed from the start and was asked for only when nothing cheap was left to do.

## Five attempts, one adoption
Andrea Caracciolo and colleagues interviewed 14 practitioners in four Swiss companies and then tried to put a checker to use in five projects. The paper also tells of the failures, which is rare [@caracciolo2016, p. 3-9].

| project | what happened |
|---|---|
| teaching platform, open source | adopted and joined to the pipeline |
| transport, team of more than 30 | installed on isolated machines |
| transport, common framework team | turned down, even with new violations in view |
| public-sector consultancy | the company was bought before the contract |
| insurance | did not reply after the first meeting |

The third case teaches more than the first. The checker found 18 dependency cycles where the tool they paid for found 3. The team looked, understood and preferred to leave things as they were. Their way was to react to reported problems, and a program that looks for problems all day long went against that way [@caracciolo2016, p. 5]. Finding more does not convince people who did not ask for finding.

The case that worked made three choices that any team can copy. Analysis time fell from hours to minutes. The report began to show only the violations **from the latest build**, so as not to drown anyone [@caracciolo2016, p. 8]. And the rules were written in a language everyone could read, which led outsiders to propose their own.

There was a fourth choice, riskier: a leader board of who removed the most violations. One person said that the board had moved them to clean up their modules [@caracciolo2016, p. 9]. It worked there, in an open project, for a time. Before copying it, read [aula:goodhart]. On a leader board, splitting one violation into three and fixing all three pays better than creating none.

## The repair breaks again
In the same Campina Grande thesis, Brunet Monteiro followed more than 3,000 violations in four open projects, every two weeks, for nine months. The teams did fix them. And the total, in the long run, **grew** [@monteiro2014, p. 49]. Part of what was fixed came back: 11% in ArgoUML, 20% in Lucene, 23% in SweetHome3D [@monteiro2014, p. 43]. In Ant the number is above 90%, and the author explains that it was a change undone and redone, and not stubbornness.

This is the strongest argument for an automatic rule, and it is a modest one. The rule does not repair the past or improve the design. It stops today's repair being silently undone two months from now. A repair without a rule is a loan.

Violations also gather. Between 5% and 11% of the classes held all of them [@monteiro2014, p. 39]. Anyone who has to choose where to begin now knows: with the handful of files that always turns up.

## The price falls on whoever is furthest from the decision
A rule that blocks is a small and constant power. It is worth asking on whom it weighs.

**Whoever arrived yesterday.** Someone who has been there for years knows the permitted shortcut and whom to ask for an exception. The newcomer knows only the red. Fifteen of the 19 practitioners heard by Ali and colleagues saw these tools as a way of **teaching** the architecture, above all to new people [@ali2018, p. 240]. The same rule teaches or humiliates, depending on the message.

**Whoever is from outside.** Eleven of the 19 thought of using the check to audit contracted teams [@ali2018, p. 241]. Checking a delivery is legitimate. It becomes unfair when the rule was not in the contract, or when only the supplier is measured and the in-house team, which also violates, is not.

**Whoever has a deadline and no voice.** The deadline appears 23 times among the causes of violation. Whoever set the date does not see the red. If the rule stops the release and the date does not move, the person between the two pays. Agree beforehand: if a wall rule fails on the eve, who decides, and who tells the client?

A team may also use the green as a shield: "it passed the pipeline, so it is not my problem". The rule that should open a conversation closes it. Against this there is a cheap practice: in review, the first question is "what could the machine not have seen here?".

## Each new rule charges the old ones
A good rule seems to have no cost. Add it up. It needs control cases, somebody to answer questions, adjustment when the language changes, and a few seconds on every change. More important, it competes for **attention**.

Put the candidate rules in order, from the one that protects most to the one that protects least. The gain from each falls as you go down. The cost of each is similar. There comes a row where the next rule takes away more than it gives. With invented numbers: if the first saves 20 days a year, the second 10, the third 5, the fourth 2.5 and the fifth 1.2, and each costs 3 days a year, the sums stop paying after the **third**. The fourth already loses half a day, and its red light also teaches people to skim over the other three.

The numbers are made up, and the shape repeats. The question "what other rule can we create?" has no end. The question "which of ours is the weakest, and does it still pay for itself?" has an answer, and hardly anyone asks it. Once a year, set a day for **deleting** a rule.

## When a new need breaks a good rule
Thursday. The club wants the gate staff to check tickets on a phone, at Saturday's match. For that, the gate program has to read the table `sale`. The rule "each table belongs to one program" turns red, and the release stops.

"Delete that rule, it is old," says Caio, from the gate. It belongs to Iara, who wrote it after an evening when two programs wrote to the same table and sold seat 14 twice. Caio has a match in two days and queues in the street. Iara has a painful memory and her name on the file. The red looks like a quarrel between the two. It is something else: the rule was holding an **assumption nobody had written down**, that whoever reads also writes.

| route | gains | loses |
|---|---|---|
| delete the rule | Saturday is sorted | the guard on all the other tables |
| open a dated exception for the gate | Saturday is sorted, and the date will call it in | the exception also allows writing, which is what hurt |
| teach the rule the new case | protection stays for the rest | an hour of work, and the rule gains one more idea to explain |

In the author's practice, the third is the default: **widen the tested rule, without switching it off**. The rule now separates writing from reading. Only the owner writes. Whoever reads has to be on a short list, agreed with the owner.

```python rodar
owner = {"sale": "tickets", "event": "schedule"}
reading = {("gate", "sale")}


def check(uses):
    failures = []
    for program, action, table in uses:
        if program == owner[table]:
            continue
        agreed = (program, table) in reading
        if action == "reads" and agreed:
            continue
        failures.append(f"{program} {action} {table}")
    return failures


cases = {
    "the new case": ("gate", "reads", "sale"),
    "the case that hurt": ("gate", "writes", "sale"),
    "reading not agreed": ("schedule", "reads", "sale"),
}
for name, use in cases.items():
    print(f"{name}: {check([use]) or 'pass'}")
```

The first case passes, and the other two still fail. The second is the one that matters in the conversation with Iara: seat 14 is still protected, and anyone can see it. Without it, nobody would know whether the rule had been widened or emptied.

The change has a price. A reading list can grow until nobody says no any more. When the sixth entry arrives, the question will be another: why do so many people need to look inside this table?

### Touching someone else's rule
Caio could change the file on his own and apologise later. That works once. He prefers to write to Iara: "the rule caught something we had never said, that reading is different from writing. I have proposed separating the two. The seat 14 test is still there. Will you check it?". The message is not a trick. It is what happened, and it gives the rule credit for showing the gap.

Iara gives something up too. She would like more time, and Caio's deadline is real. They agree that she reviews it today, and that the reading list has an owner: her.

Deleting tests is, in itself, common. Leandro Pinto, Saurabh Sinha and Alessandro Orso studied many versions of six programs and of their tests. Repairing tests was one reason for change among others. Most of the change came from reorganising, removing and adding [@pinto2012]. We read the abstract, which does not say how many removals took away a real protection. So the question is not "may we delete it?". It is "**which case will no longer be caught, and who accepted that?**".

::: exercicio Widen without emptying
A rule says: "every report runs once a night". Finance needs an hourly report in the week when the accounts close. Write the new rule in one sentence, two control cases that must fail and the message to whoever created the rule.
:::
::: solucao
Rule: "every report runs once a night, except those on the closing list, which run hourly, only in the last week of the month". These must fail: a report that is not on the list running hourly; a report on the list running hourly on the 10th.

The message says what the rule revealed, what is still protected and what you are asking for.

**Marking, from 0 to 5.** The new rule still forbids something (1). The two cases fail for different reasons (2). The message shows the protection that stayed (1). Asks why the rule was like that, before assuming (1).
:::

**One step up.** A principal reads a rule that fails three times a month as news that the design has changed. A director asks two questions: who set Saturday's match without talking to the person who keeps the rule, and whether anyone there is afraid to say that it has grown old.

## When not to write the rule
- **Nobody can say which decision it protects.** What is missing is the decision, and not the program.
- **The case arises twice a year.** A short list at review costs less.
- **The architecture is still being discovered.** Locking in the wrong design early gets in the way of learning. [aula:emergente] deals with that phase.
- **Nobody can act.** If the team has neither time nor power to repair, the rule only produces recorded guilt.
- **The environment itself prevents it.** If the domain is a separate package that does not even have the database among its dependencies, the import fails by itself. Preventing is better than detecting.

The last item deserves attention. Workplace safety has long thought this way. The Brazilian rule orders action in sequence: first **eliminate** the risk; then collective protection; then measures of organisation; and only at the end personal equipment [@nr1, item 1.4.1, g]. Translating freely: separating the packages eliminates; the rule in the pipeline is collective protection; the list at review is organisation; "program carefully" is the hard hat. Most teams start with the hard hat.

# agora
## On Monday: one rule in ninety minutes
**Twenty minutes, with the team.** Read the decision records. Mark those that have been broken once already. Choose **one**, by the size of the damage.

**Twenty minutes, two people.** Fill in the card from the section "Line by line". If the field "what it does not measure" is empty, go back: there is always something.

**Thirty minutes, in the code.** Write the rule and six control cases: three that must fail, two that must pass and one about nothing.

**Ten minutes.** Run it over the whole project **without blocking anyone**. Read the first ten violations, one by one, and sort them: our mistake, fair exception, badly written rule.

**Ten minutes.** Decide the date on which it starts to block. Only after the third pile reaches zero.

A month later, ask two questions. How many times did it fail? How many of those failures led to a repair? If the second answer is less than half of the first, the rule is teaching people to ignore it.

## If another company writes the code
A rule can only be charged to somebody who knew it. If part of the system is built outside, three sentences in the agreement avoid the scene of the client who discovers 50,000 violations at the end. Adapt them with whoever looks after contracts.

- "The rules in annex A are run on every delivery. The supplier receives the program that runs them and may run it at any time."
- "The first run takes place within 15 days of the start, and not at final delivery."
- "A new violation without a record goes back for repair. A violation that already existed in the code received is listed on day one and does not count."

The second sentence is the most valuable. The third is the fairest. And the first forces your own team to have rules that run outside the machine of whoever wrote them.

## Exercises
::: exercicio 1. Convergence, divergence or absence?
A library's drawing says: `desk` uses `stock`; `stock` uses `audit`. The code shows: `desk` uses `stock`; `desk` uses `audit`. Classify each arrow. Which one would a list of banned imports find?
:::

::: solucao
`desk` → `stock` is in both: convergence. `desk` → `audit` is only in the code: divergence. `stock` → `audit` is only in the drawing: absence.

The list of bans finds the second, if someone wrote it down. The third is the most serious: the stock changes without leaving a trace, and no banned import appeared. To find it, the rule has to say "every module that writes **must** use `audit`" and fail when the arrow does not exist.
:::

::: exercicio 2. Assign the floors
Modules and dependencies: `screen` → `service`; `service` → `domain`; `service` → `database`; `database` → `domain`; `domain` → `util`; `util` → `database`. The rule is that the domain never reaches the database. Try to assign floors that respect every arrow and put the database above the domain. What happens?
:::

::: solucao
The arrows ask for $r(\text{util}) \le r(\text{domain})$ and $r(\text{database}) \le r(\text{util})$. Together, $r(\text{database}) \le r(\text{domain})$. The goal asks for $r(\text{database}) > r(\text{domain})$. The two do not fit together, and the contradiction **is** the proof that a banned path exists: `domain` → `util` → `database`.

Taking out one arrow solves it. The candidate is `util` → `database`: a utilities module that opens the database is usually a database module with the wrong name.
:::

::: exercicio 3. What is the green worth?
A tool sees each violation with a chance of 60%, independently of the others. Before running it, you think there is a 40% chance of exactly two violations, and 60% of none. It comes out green. What is the new chance that there are violations?
:::

::: solucao
With two violations, green happens with a chance of $0.4^2 = 0.16$. With none, with a chance of 1. So

$$ \frac{0.4 \times 0.16}{0.4 \times 0.16 + 0.6 \times 1} = \frac{0.064}{0.664} \approx 9.6\% $$

The doubt fell from 40% to about 10%. Now the part that earns the marks: the sum supposes independence. If the two violations are of the same type, and the tool does not recognise that type, both vanish together. In the worst case, the chance stays at 40%.
:::

::: exercicio 4. Prove it
A rule has $k$ control cases that must fail, and the rule reports all of them. Show that this does not guarantee that it will report case $k+1$. Then say which hypothesis would make the $k$ cases enough.
:::

::: solucao
Build the rule $R$ that keeps a list of the $k$ texts and reports a file only if it equals one of them. $R$ passes all $k$ controls. Write a violation whose text differs from the $k$: there are infinitely many, because you can add a blank line. $R$ approves it. So passing the controls does not guarantee the next one.

The missing hypothesis is about the **form** of the rule. If we know that it decides by looking only at the type of the tree node and the first part of the module's name, then what matters is the combination of those two values. One case for each combination covers every text that falls into it. This is why reading the rule's code, which is short, is worth more than piling up examples.
:::

::: exercicio 5. Block or warn?
For each rule, choose between blocking, warning at review and opening a task. Justify it by the cost of the two errors. (a) The domain does not import the database. (b) No file has more than 400 lines. (c) No log stores a person's tax number. (d) Every service has an owner.
:::

::: solucao
**(a) Block**, if the control cases are good and the first run has been read. A false alarm costs minutes; the silence takes root.

**(b) Warn**, or not even that. The limit is arbitrary, and blocking produces 399-line files cut in the wrong place.

**(c) Block and, when in doubt, accuse.** Harm to a person cannot be undone. Here the false alarm is the cheap error. The card has to say that the rule recognises only the format it knows.

**(d) Open a task.** Whoever is changing the code at six in the evening has no way of naming the owner. Blocking would teach people to write "to be decided".

There are other good answers. They have to state the cost of each error. "Block everything, to be safe" does not.
:::

::: exercicio 6. Which index really improved?
In January a system had 2,000 dependencies and 80 violations. In June, 3,200 dependencies and 96 violations. The board was told: "compliance rose from 96% to 97%". Check the sum and write the sentence you would send instead.
:::

::: solucao
$1 - 80/2000 = 96\%$ and $1 - 96/3200 = 97\%$. The sum is right. The violations rose from 80 to 96.

A better sentence: "The system grew by 60%, and the violations by 20%. There are 16 more than in January. New code violates less than old: 16 in 1,200, or 1.3%, against 4%, supposing that no old one was fixed". The sentence gives the good news, which exists, and does not hide the bad. The reservation at the end is needed: if 30 old ones were fixed, then 46 new ones were born, and new code violates almost 4%.
:::

## A question at qualifying level
::: exercicio 7. The cooperative and the green report
A fictional credit cooperative has 40 systems and bought a compliance tool. Six months later, the director of technology receives these facts:

1. The compliance index rose from 71% to 94%.
2. The number of rules fell from 120 to 85. Those removed "created noise".
3. The tool only analyses the 22 systems written in Java.
4. In the six months there were three incidents caused by coupling. Two went through a table read by two systems. The third went through one of the 18 systems not analysed.
5. An architect read 50 violations chosen at random from the old ones: 31 were accepted exceptions.
6. The teams say that delivery time has not changed.

The director asks: "has the architecture improved? Do we renew the contract?". Answer in two pages. Say what the facts allow you to state, what they do not, what you would measure in 30 days and what you recommend.
:::

::: solucao
**What the 94% means.** Almost nothing, by itself. The index rose while the denominator was changing. An example with invented numbers: if each rule is worth one point, 85 met out of 120 give 71%, and 80 out of 85 give 94%. Both indices in the case come out **with no improvement at all**, with 35 rules removed, 30 of which were failing. There may have been an improvement. The index does not prove it.

**Was removing the rules bad?** We do not know. Fact 5 suggests that many old violations were exceptions: 31 of 50, or 62%, with a 95% interval of about 48% to 74%. That is compatible with what Brunet Monteiro found. Removing a rule that reports accepted exceptions is maintenance. Removing a rule that annoys people is another matter. What is missing is the list of the 35, with the reason each one went.

**What the incidents show.** None of the three was within the tool's reach. Two went through a table, which analysis of Java code does not see. The third was outside the set analysed. This does not prove that the tool is useless: it may have prevented others. It proves that the **map of risks** and the **map of rules** do not coincide.

**What cannot be said.** That the tool caused the improvement; that it was good for nothing; that an unchanged delivery time is good or bad. There is no comparison group.

**Thirty days.** (a) Recalculate today's index and that of six months ago with the **same** 85 rules. (b) Classify the 35 removed. (c) List the tables read by more than one system, with a query to the database catalogue. (d) Plant ten violations on purpose on test branches and count how many the tool reports.

**A defensible recommendation.** Renew for a short term, on three conditions: an index always with a fixed, declared denominator; a new rule on shared tables; the end of the single index on the board's dashboard, replaced by "wall violations with no record". It is also defensible **not to renew** and to write five rules of your own, if (d) shows that the tool misses a great deal. The weak answer is to pick a side by quoting the 94%.

**Marking criteria.** Notices the change of denominator (3 points). Separates "out of reach" from "useless" (2). Treats the sample of 50 with its uncertainty (1). Proposes a measurement that could **contradict** its own recommendation (2). Says who decides and what changes for the teams (2).
:::

## A research project that fits in four months
**Question.** Does a message that shows the right path lead to more repairs than one that only accuses?

**Method.** One rule, two messages. Draw by lot, by **person** and not by change, which version each one gets. The same person always sees the same one.

**Data.** For each failure: was there a repair before it went in? How long did it take? Was an exception requested?

**Analysis.** Compare the proportions with a confidence interval, counting each person once. With 20 people per group, only an enormous effect will show. Work that out before you start, and look for more than one team.

**Threats.** People talk and show each other the message. The rule may seldom fail. Whoever wrote the messages wants the second to win: ask somebody else to classify the repairs without knowing the group.

**Care.** The data is about messages. Do not store names, do not make a ranking, ask for consent and delete the link to the person at the end.

# lembrar
## Block or warn: the debate goes on
::: debate Where should the rule bite?
**On one side, those who block.** Google's teams show results as a compiler error or inside the review, and they came to this after watching a separate dashboard go unused [@sadowski2018, p. 61-62]. A warning that does not interrupt becomes scenery.

**On the other, those who talk.** In the Swiss study, one of the people heard said that some things cannot be decided automatically, and another that in such cases it is best to leave them to people [@caracciolo2016, p. 2]. And most violations in the Campina Grande study were exceptions.

**When each is right.** Those who block are talking about rules with few errors and a clear repair. For a compiler error, they demand almost no errors at all. Those who talk are speaking of rules whose limit depends on the case. The disagreement disappears once you separate the wall rule from the taste rule. It comes back whole when someone calls their own taste a wall.
:::

## A code reader that follows no written rule
Language models read code and say whether it respects an architecture described in text. This reopens Kaplow's choice. A principle such as "the domain should not know how data is stored" becomes cheap to apply. The model may perhaps notice the date in the database's format, which no `import` reveals.

Three losses come with it. The answer may change from one day to the next with no change in the code. The error does not stay on the side you chose. And the convincing explanation arrives the same whether it is right or wrong. [aula:limpa] discusses a study on open projects.

A prudent use puts the model in the role that Maffort's heuristics already had: suggesting **questions** and **candidate rules**. The person decides. The approved rule becomes code that always answers the same way.

## What is still open
::: aberto Does compliance lower the cost, or do both come from better teams?
Sebastian Herold and colleagues mapped the research on architecture degradation and checking. They found many proposed solutions and, among the empirical studies, mostly case studies. They ask for more experiments and more surveys on the effect in practice [@herold2016].

**How to investigate.** An organisation with many systems turns on the same rule in waves drawn by lot. Those that have not yet received it serve as the comparison. **Data:** time to make a change and defects in the files covered. **Threat:** those still waiting hear about it and act early.
:::

::: aberto What does a violation cost?
The difficulty of putting a number on the effect of inconsistencies is the first barrier listed by the 19 practitioners of Ali and colleagues [@ali2018, p. 238]. There are isolated clues: in one of Brunet Monteiro's systems, the team spent 183 hours redoing the part with serious violations [@monteiro2014, p. 66].

**How to investigate.** Compare similar changes in files with and without violations, in the same system. **Threat:** files with violations tend to be the most frequently changed and the hardest, with or without a rule.
:::

::: aberto Have fitness functions, under that name, been evaluated?
We found recent work that proposes them for research software and shows a prototype, with a case study [@zech2026]. We did not find, in this search, a study comparing teams with and without them. The mapping by Ruiyin Li and colleagues, of 73 studies on erosion, records that 25 of them propose comparing the system with the intended architecture, and 14 of those use conformance checking [@li2022, p. 21]. The evidence that exists belongs to the older family.
:::

What would change this lesson's conclusion? A large experiment in which warning early made no difference would bring down the advice about the moment. A tool that saw tables, queues and configuration together with the code would shrink the list of what the card owns up to.

## To take away
- The rule protects a decision. With no decision, it is style.
- Give **every** module a floor. What has no group is where the deviation gets through.
- Green means "I did not find any". Ask what it does not look for.
- Test the rule with what must fail, with what must pass and with nothing.
- Warn whoever has the code open, and show the right path in the message.
- If you can make the mistake impossible, forget the rule.
