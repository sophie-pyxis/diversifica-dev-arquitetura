# ideia
## A check is an instrument, and instruments have error
The first pass treated each rule as a comparison that gives true or false. The comparison is the smaller part. Before it, someone chose what to measure, where, when and with what limit. After it, someone has to act. When a rule misleads a team, the fault is hardly ever in the less-than-or-equal sign.

::: definicao Check, in this lesson
A **check** is a set of four parts:
1. a **collection** $m$, which looks at the system and returns a value or admits that it could not look;
2. a **criterion** $c$, which turns the value into *pass* or *fail*;
3. a **scope** $A$, the part of the system and the period that the result can speak for;
4. a **response** $r$, what happens for each result, with the name of the person who answers for it.

The result has three possible values: **pass**, **fail** and **not measured**.
:::

The definition belongs to this lesson. The third value is the one most often missing from the checks that teams write. Without it, "I did not look" and "I looked and all is well" reach the dashboard in the same colour.

What a *fitness function* is, where the name came from and why an architecture rule deserves to become a test are covered in [aula:fitness]. The kinds, by scope and by moment, are in [aula:tiposfitness]. The work here is different: open up five concrete checks, run them on your machine and find the point at which each one lies.

## Five communities reached the same idea without reading one another
The blood centre's five rules look like a list made in an afternoon. Each has decades of research behind it, hardly ever by the same people.

**Layer.** In the 1990s, Gail Murphy, David Notkin and Kevin Sullivan proposed comparing the map a team carries in its head with the links that exist in the code. They called the result a reflexion model [@murphy2001]. The comparison yields two kinds of surprise. **Divergence** is a link that exists and was not in the plan. **Absence** is a link that the plan requires and the code lacks [@miranda2016, p. 4]. The rule "the domain does not import the database" looks only for the first kind. In 2010, Leonardo Passos, Ricardo Terra, Marco Tulio Valente and Brazilian colleagues compared three techniques for writing such rules: dependency matrices, code query languages and reflexion models [@passos2010].

**Time.** People who measure performance learnt early that the same program gives different numbers on every run. In 2007, Andy Georges, Dries Buytaert and Lieven Eeckhout reviewed the ways of evaluating Java programs and showed that the methods in use could lead to wrong conclusions, because the data analysis lacked statistical rigour [@georges2007].

**Cost.** This is the newest. Daniel Feitosa and colleagues looked for signs of concern about cost in public repositories of infrastructure written as code. Of 152,735 repositories, 2,010 held some, and the team analysed 538 changes and 208 issues [@feitosa2023, p. 1]. Close to 70% of the changes analysed recorded a concrete action to save money [@feitosa2023, p. 7]. The paper itself warns that the small share of repositories may mean that few people care about the subject, and that this is speculation.

**Security.** The control catalogue of NIST, the United States standards institute, asks for traffic to be denied by default and allowed by exception [@nist80053, control SC-7(5)]. That is a rule about the shape of the rule, and it returns shortly.

**Data.** In 2018, Sebastian Schelter and colleagues at Amazon described a system in which people write "unit tests" for data: a person declares what the data should look like, and the system computes the measurements [@schelter2018, p. 1782]. Around the same time, Eric Breck and colleagues at Google described a similar system for the data that feeds models [@breck2019, p. 1].

The five communities arrived at the same discomfort: **the false alarm**. None of them set out worried about it. All of them ended there.

## What people write when they can write any rule
João Brunet asked the question directly. In the doctoral thesis he defended at the Federal University of Campina Grande, Brazil, he gathered 880 architecture rules from three systems: the Eclipse platform, with 838, a distributed file system, with 18, and a case management system of the Brazilian Federal Police, with 24 [@brunet2014, p. 58].

Three findings change the way to think about the layer rule.

The first: **"do not import" is only one of the shapes**. In Eclipse, 68% of the rules were about inheritance: this class may not be extended, this interface may not be implemented. Using was fine; extending was not [@brunet2014, p. 59]. A check that knows only the verb "import" cannot even express what those teams wanted to protect.

The second: **most of the violations found did not matter**. Between 64% and 99% of the violations, depending on the system and version, were accepted exceptions or were never dealt with [@brunet2014, p. 64]. In the file system, 53 of the 101 exceptions came from a single class, the one that logs events, which needed special access [@brunet2014, p. 65]. The rule had been written too broadly.

The third: asked why people write code that breaks the rule, developers mentioned ease 68 times, in 137 replies; not knowing the rule, 25; the deadline, 23 [@brunet2014, p. 67]. If ease is the main cause, warning people has a limited effect. The right path has to become shorter than the wrong one.

::: limite What this study allows us to say
These are three Java systems, one of them far larger than the others. The answers came from people who agreed to talk. The percentages describe those projects, and not your team. What travels is the question: of the violations your rule finds, how many did someone fix?
:::

## Forbid a list or allow a list
There are two ways to write the same intention.

- **A list of what is forbidden:** "the domain does not import `sqlite3`".
- **A list of what is allowed:** "the domain imports `datetime`, `math` and nothing else".

Both give the same result today. The difference shows on the day something turns up that nobody foresaw. Someone installs another database library. The first rule passes, because the new name is not on it. The second fails, and asks for a conversation.

In formal terms, let $U$ be everything that can be imported and $P \subset U$ what someone has already classified. The list of forbidden things accepts all the rest, $U \setminus P$. The list of allowed things refuses all the rest. **What changes is the answer to the unknown.** In security, the recommended answer is to refuse: deny by default, allow by exception [@nist80053, control SC-7(5)].

In the Campina Grande study, forbidding was the more common form. The two smaller teams also used "may only depend on", because it was less work to describe the few permitted links than all the forbidden ones [@brunet2014, p. 59]. It is a good rule of thumb, and it is theirs: **write the shorter list**. This lesson adds one condition. If getting the unknown wrong is costly, write the list of allowed things even when it is the longer one.

## The five side by side
| Rule | What the collection looks at | What it does not see | When it runs |
|---|---|---|---|
| Layer | The text of the code | Names built while running; two parts joined by the same table | On every change |
| Time | A sample of requests | The requests outside the sample; the real machine | On every change, by counting; in a stable environment, by the clock |
| Cost | The month's bill or the infrastructure plan | The volume that has not arrived yet | On the plan and at month end |
| Security | What was declared in the configuration | What someone opened by hand, outside the configuration | On every change and by a daily scan |
| Data | The catalogue and the contents of the tables | Whether the data is true in the world | On every load |

The third column is the most important in the table. The rest of the lesson is about it.

# imagine
## The kitchen can see; the program is handed a report
The comparison with the school kitchen is right about one thing: a few checks, agreed beforehand, with one that stops everything. It misleads about another. Whoever checks the fridge is standing in front of the fridge. If the thermometer has gone, they notice. The program knows only what the collection handed over. If the collection handed over nothing, the program compares nothing with the limit and, quite often, approves.

The kitchen also suggests that checking improves the result. Medicine has tested that idea on a large scale, and the answer was uncomfortable. In 2009, eight hospitals in eight cities adopted a 19-item list before, during and after operations. Deaths fell from 1.5% to 0.8%, and complications from 11.0% to 7.0% [@haynes2009]. When the Canadian province of Ontario encouraged adoption in every hospital, 101 of them performed more than 215,000 procedures in two three-month periods. The risk of death went from 0.71% to 0.65%, and the difference was not statistically significant. Nor was the one for complications [@urbach2014].

Both studies compare before and after, and neither proves a cause on its own. We read the abstracts, and not the full papers. The lesson drawn here is a modest one: **the same list, adopted by the people who chose it and adopted by general order, may not be the same list**. The ticked paper is the visible part. What was wanted was the conversation it prompts.

For your five rules, the question is similar. When one fails, does somebody talk, or does somebody look for the shortest way to make it pass again?

# preveja
## Three predictions almost everyone gets wrong
The first pass asked how many rules fail. These three questions are more treacherous. Answer before reading on.

**1. The system has not changed. Can the cost rule start passing again?** It can. Part of the month's 410 does not depend on activity. Suppose 250 fixed and 0.005 per donation: $250 + 0.005 \times 32\,000 = 410$. With 36,000 donations, the cost per donation falls to 0.0119, below the limit. Nobody mended anything. The rule measured how busy the month was.

**2. The time rule looked at 20 measurements and passed. How bad can the service still be?** Quite bad. If 10% of requests are slow, twice what is tolerated, the 20-measurement rule still passes 39% of the time. The sum is in the next part.

**3. The `domain` folder was renamed. What does the layer rule answer?** Pass. It looks for `sqlite3` in a list that is now empty, does not find it, and is satisfied. The check has died, and the dashboard is still green.

## Why intuition fails here
The three questions exploit the same habit: reading *pass* as a statement about the system. *Pass* is a statement about the **collection**. Between the two lies an inference, and it has premises: the sample is large enough, the collection looked in the right place, what changed was what you meant to measure.

A second habit gets in the way: thinking that a rule that **fails** errs on the safe side. At the blood centre, the cost rule failed with a healthy system. If that happens every school holiday, when donations drop, the team learns that the failure means nothing. On the day it does mean something, nobody looks.

## The law of small numbers
The second question has its own chapter in psychology. In 1971, Amos Tversky and Daniel Kahneman asked professional psychologists, people trained in statistics, about research decisions. The answers showed an exaggerated belief that a result obtained once would be obtained again. The authors gave the habit an ironic name: belief in the law of small numbers, the idea that any sample resembles the whole in everything that matters [@tversky1971].

The 20-measurement rule is that belief turned into code. The 95th percentile computed from 20 values **looks like** a property of the service, because it has the name of one. It is the second-worst value in a handful. Run it again and it will be another. People who study statistics fall for it too, which is why the defence is not to pay closer attention: it is to write the sum next to the limit.

The same belief explains a team habit. The rule passed in the week's five releases, and someone concludes that it can go. Five good releases say little about a defect that appears in one of every hundred.

## One useful alert in every hundred

The performance team at MongoDB lived through this and published the numbers. The old system raised an alert whenever a result moved by more than 10%. In five months it produced 2,393 alerts. One person boiled them down to 160. Of those, 24 were useful [@daly2020, p. 7]. That is one useful alert in every hundred. The same authors say that the system was noisy, painful and, even so, better than staring at graphs [@daly2020, p. 2]. Both things are true at once.

# rodar
The five checks below run on your machine, with no network and no cloud. Each has three parts: the program, what it proves and what it does not see. The systems are invented miniatures. The method is the same for large ones.

**Before running anything, create an empty folder for this lesson alone** and run everything from inside it. The first two programs write files into the folder they are in: `domain/`, `util/`, `web/` and `new_rule.py`. Inside the team's repository, they would mix with the real code and might even trigger the project's own checks. When you finish, delete the folder.

## Layer: follow the path, not the direct link
The first-pass rule asks whether the domain imports `sqlite3`. The program builds five files, reads the text of each with the `ast` module and asks two questions: is there a direct link? Is there any **path**?

```python rodar
import ast
from pathlib import Path

files = {
    "domain/donation.py": "from util.dates import today\n",
    "domain/screening.py": "import math\n",
    "util/dates.py": "import datetime\nfrom util import cache\n",
    "util/cache.py": "import sqlite3\n",
    "web/screen.py": "import sqlite3\nimport domain.donation\n",
}
for name, text in files.items():
    Path(name).parent.mkdir(exist_ok=True)
    Path(name).write_text(text)


def imported(text):
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Import):
            yield from (a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom) and not node.level:
            yield node.module
            yield from (f"{node.module}.{a.name}" for a in node.names)


def graph(roots):
    g = {}
    for root in roots:
        for p in sorted(Path(root).rglob("*.py")):
            module = ".".join(p.with_suffix("").parts)
            g[module] = sorted(set(imported(p.read_text())))
    return g


def path(g, start, target):
    queue, seen = [[start]], {start}
    while queue:
        c = queue.pop(0)
        for nxt in g.get(c[-1], []):
            if nxt == target:
                return c + [nxt]
            if nxt not in seen:
                seen.add(nxt)
                queue.append(c + [nxt])


def rule():
    g = graph(["domain", "util", "web"])
    for m in g:
        if m.startswith("domain"):
            print(m)
            print(
                "  direct:",
                "fail" if "sqlite3" in g[m] else "pass",
            )
            c = path(g, m, "sqlite3")
            print("  path:", " > ".join(c) if c else "none")


rule()
```

The domain files pass the direct rule. `domain.donation` reaches the database in three steps. Nobody meant any harm. Someone put a temporary store inside the dates module, and the store uses a database. Whoever wrote `donation.py` only asked for today's date.

```svg alt="Four boxes. There is no direct arrow between domain and sqlite3. A path runs through util.dates and util.cache and reaches sqlite3" legenda="Follow the yellow arrows. A rule that looks only at the direct link finds the empty space at the top and passes. The dependency exists along the bottom path."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="14" y="20" width="150" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="89" y="51" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">domain</text><rect x="236" y="20" width="150" height="52" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="311" y="51" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">sqlite3</text><rect x="14" y="150" width="150" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="89" y="181" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">util.dates</text><rect x="236" y="150" width="150" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="311" y="181" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">util.cache</text><path d="M164 46H226" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#a9b7c6">none</text><path d="M89 72V140M164 176H226M311 150V82" stroke="#facc15" stroke-width="3" fill="none"/><path d="M89 149l-7 -12h14zM235 176l-12 -7v14zM311 73l-7 12h14z" fill="#facc15"/><text x="200" y="114" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the dependency goes round</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M89 72V176H311V76"/></circle></svg>
```

**What it proves.** That, in the text it read, there is no chain of `import` from the domain to the target. That is more than the direct rule offers, and it is the default behaviour of ready-made tools. The `forbidden` contract in Import Linter, for Python, counts indirect links too, unless someone asks for the opposite [@importlinter]. The same contract, in the project's configuration file, looks like this (an excerpt for reading, not run here):

```toml
[tool.importlinter]
root_packages = ["domain", "util", "web"]
include_external_packages = true

[[tool.importlinter.contracts]]
name = "The domain does not reach the database"
type = "forbidden"
source_modules = ["domain"]
forbidden_modules = ["sqlite3"]
```

**What it does not see.** The text does not tell everything that happens. The next program builds the module's name while running.

```python rodar
import ast
import subprocess
import sys
from pathlib import Path

Path("new_rule.py").write_text(
    "from importlib import import_module\ndb = import_module('sqlite' + '3')\n"
)

text = Path("new_rule.py").read_text()
names = [
    no.module if isinstance(no, ast.ImportFrom) else no.names[0].name
    for no in ast.walk(ast.parse(text))
    if isinstance(no, (ast.Import, ast.ImportFrom))
]
print("reading the text:", names)

probe = "import sys, new_rule; print('sqlite3' in sys.modules)"
output = subprocess.run([sys.executable, "-c", probe], capture_output=True, text=True)
print("running it: did it load sqlite3?", output.stdout.strip())
```

Reading the text finds `importlib` and nothing suspicious. Running it loads the database. The two checks disagree, and both are right about what they looked at.

This is not a flaw of our small example. In 2015, a group of ten program analysis researchers wrote that they knew of no realistic whole-program analysis tool that did not make choices of this kind on purpose. They asked the community to state clearly what each tool ignores [@livshits2015, p. 1 and 2 of the manuscript]. Leo Pruijt and colleagues measured the consequence in tools that check architecture. Ten of them were set in front of test code containing 34 kinds of dependency. On average, they reported 77% of the dependencies [@pruijt2016].

In dynamic languages, the loss takes another shape. Sergio Miranda and colleagues at the Federal University of Minas Gerais, Brazil, built a tool for Ruby that works out types from the text. Applied to three real systems, it found 48 violations the architects did not know about [@miranda2016, p. 2]. One of them discovered that functions tied to a social network that no longer exists, which he believed had been removed, were still in the code [@miranda2016, p. 18].

## Time: twenty measurements say little
The first-pass rule sorts 20 times and requires the 19th to be within 1,000 ms. Put another way: **at most 1 of the 20 measurements may be slow**. In that form, it becomes an old industrial problem.

A factory receives a batch of screws and cannot measure them all. It measures $n$ and refuses the batch if it finds more than $c$ defective ones. The pair $(n, c)$ is called a sampling plan. The curve showing the chance of accepting the batch, against the true share of defects, is the main tool for knowing what the plan is worth [@nistsematech, section 6.2.2]. Our rule is the plan $(20, 1)$. The program draws the curve in numbers.

```python rodar
from math import comb


def passes(n, allow, slow):
    """Chance of at most `allow` slow requests in n."""
    return sum(comb(n, k) * slow**k * (1 - slow) ** (n - k) for k in range(allow + 1))


def strict(n):
    """Allow the most without waving 5% slow through."""
    c = 0
    while passes(n, c + 1, 0.05) <= 0.05:
        c += 1
    return c


print(" sample   allow |    2%     5%    10%  slow")
for n, c in [
    (20, 1),
    (59, strict(59)),
    (200, strict(200)),
    (2000, strict(2000)),
]:
    odds = [passes(n, c, q) for q in (0.02, 0.05, 0.10)]
    print(f"{n:7} {c:7} |", *(f"{x:6.1%}" for x in odds))
print("58 measurements, none slow:", f"{passes(58, 0, 0.05):.2%}")
print("59 measurements:", f"{passes(59, 0, 0.05):.2%}")
```

Read the first row. A service with 2% slow requests is good, and passes 94% of the time. A service with 10% is bad, and passes 39.2% of the time. If the rule runs once a day, a service twice as bad as agreed passes on two days in every five.

The second row mends one side and spoils the other. With 59 measurements and no slow ones allowed, the bad service hardly ever passes. The good service passes 30.4% of the time: in seven runs out of ten, it will be accused for no reason. With 200 measurements, the good one is still turned away more than a third of the time. Only with 2,000 does the rule separate the two well.

```svg alt="Two curves of the chance that the rule passes against the true share of slow requests. With 20 samples the fall is slow: 39% for a service with 10% slow. With 2,000 the fall is almost vertical before 5%" legenda="Across, what the service is really like. Up, the chance that the rule approves it. The red area is the service that ought to fail: there, a good curve hugs the floor."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="166" y="36" width="220" height="170" fill="#3f2529" opacity=".55"/><path d="M56 30V206H388" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M56.0 36.0L60.4 36.1L64.8 36.5L69.2 37.1L73.6 37.9L78.0 38.9L82.4 40.0L86.8 41.4L91.2 42.8L95.6 44.4L100.0 46.2L104.4 48.0L108.8 50.0L113.2 52.0L117.6 54.2L122.0 56.4L126.4 58.6L130.8 61.0L135.2 63.4L139.6 65.8L144.0 68.2L148.4 70.7L152.8 73.3L157.2 75.8L161.6 78.3L166.0 80.9L170.4 83.5L174.8 86.0L179.2 88.6L183.6 91.2L188.0 93.7L192.4 96.3L196.8 98.8L201.2 101.3L205.6 103.8L210.0 106.2L214.4 108.7L218.8 111.1L223.2 113.5L227.6 115.8L232.0 118.1L236.4 120.4L240.8 122.7L245.2 124.9L249.6 127.1L254.0 129.2L258.4 131.3L262.8 133.4L267.2 135.4L271.6 137.4L276.0 139.4L280.4 141.3L284.8 143.2L289.2 145.0L293.6 146.8L298.0 148.6L302.4 150.3L306.8 152.0L311.2 153.7L315.6 155.3L320.0 156.9L324.4 158.4L328.8 159.9L333.2 161.3L337.6 162.8L342.0 164.2L346.4 165.5L350.8 166.8L355.2 168.1L359.6 169.4L364.0 170.6L368.4 171.7L372.8 172.9L377.2 174.0L381.6 175.1L386.0 176.2" stroke="#facc15" stroke-width="4" fill="none"/><path d="M56.0 36.0L58.2 36.0L60.4 36.0L62.6 36.0L64.8 36.0L67.0 36.0L69.2 36.0L71.4 36.0L73.6 36.0L75.8 36.0L78.0 36.0L80.2 36.0L82.4 36.0L84.6 36.0L86.8 36.0L89.0 36.0L91.2 36.0L93.4 36.0L95.6 36.0L97.8 36.0L100.0 36.0L102.2 36.0L104.4 36.0L106.6 36.0L108.8 36.0L111.0 36.0L113.2 36.0L115.4 36.0L117.6 36.0L119.8 36.1L122.0 36.3L124.2 36.7L126.4 37.4L128.6 38.9L130.8 41.3L133.0 45.1L135.2 50.6L137.4 58.3L139.6 68.1L141.8 80.1L144.0 93.7L146.2 108.5L148.4 123.6L150.6 138.4L152.8 152.2L155.0 164.5L157.2 174.9L159.4 183.4L161.6 190.1L163.8 195.2L166.0 198.8L168.2 201.4L170.4 203.1L172.6 204.2L174.8 205.0L177.0 205.4L179.2 205.7L181.4 205.8L183.6 205.9L185.8 205.9L188.0 206.0L190.2 206.0L192.4 206.0L194.6 206.0L196.8 206.0L199.0 206.0L201.2 206.0L203.4 206.0L205.6 206.0L207.8 206.0L210.0 206.0L212.2 206.0L214.4 206.0L216.6 206.0L218.8 206.0L221.0 206.0L223.2 206.0L225.4 206.0L227.6 206.0L229.8 206.0L232.0 206.0L234.2 206.0L236.4 206.0L238.6 206.0L240.8 206.0L243.0 206.0L245.2 206.0L247.4 206.0L249.6 206.0L251.8 206.0L254.0 206.0L256.2 206.0L258.4 206.0L260.6 206.0L262.8 206.0L265.0 206.0L267.2 206.0L269.4 206.0L271.6 206.0L273.8 206.0L276.0 206.0L278.2 206.0L280.4 206.0L282.6 206.0L284.8 206.0L287.0 206.0L289.2 206.0L291.4 206.0L293.6 206.0L295.8 206.0L298.0 206.0L300.2 206.0L302.4 206.0L304.6 206.0L306.8 206.0L309.0 206.0L311.2 206.0L313.4 206.0L315.6 206.0L317.8 206.0L320.0 206.0L322.2 206.0L324.4 206.0L326.6 206.0L328.8 206.0L331.0 206.0L333.2 206.0L335.4 206.0L337.6 206.0L339.8 206.0L342.0 206.0L344.2 206.0L346.4 206.0L348.6 206.0L350.8 206.0L353.0 206.0L355.2 206.0L357.4 206.0L359.6 206.0L361.8 206.0L364.0 206.0L366.2 206.0L368.4 206.0L370.6 206.0L372.8 206.0L375.0 206.0L377.2 206.0L379.4 206.0L381.6 206.0L383.8 206.0L386.0 206.0" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="322.2" y="117.6" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">20 samples</text><text x="135.2" y="155" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">2,000</text><circle cx="276" cy="139.4" r="6" fill="#facc15"/><text x="276" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">bad service</text><text x="56" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="166" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5%</text><text x="276" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">10%</text><text x="378" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">15%</text><text x="50" y="211" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><text x="50" y="126" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><text x="50" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="220" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">slow requests, in truth</text><text x="8" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">chance that the rule passes</text></svg>
```

**What it proves.** With $n$ independent measurements, taken in the same conditions, it limits the chance of approving a bad service. The limit is a number you choose.

**What it does not see.** Three things. The first is dependence between measurements: 2,000 requests made in the same minute, with the same warm memory, are worth far less than 2,000 spread out. The second is the machine. Aleksander Maricq and colleagues collected almost 900,000 measurements on 835 servers over ten months, and the starting point of the study is that supposedly identical machines give different results [@maricq2018, p. 409]. The third is what happens after release, the subject of [aula:slo].

### Count the work instead of timing it
There is a time check that does not shake. Instead of timing, it counts how often the screen queries the database. The count is the same on any machine.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
create table donor (id integer primary key, name text);
create table donation (id integer primary key, donor integer);
""")
people = [(i, f"person {i}") for i in range(1, 51)]
db.executemany("insert into donor values (?, ?)", people)
db.executemany(
    "insert into donation values (?, ?)",
    [(i, i) for i in range(1, 51)],
)


def one_by_one(limit):
    ids = db.execute("select donor from donation limit ?", (limit,)).fetchall()
    sql = "select name from donor where id = ?"
    return [db.execute(sql, i).fetchone()[0] for i in ids]


def joined(limit):
    sql = """select name from donation
             join donor d on d.id = donation.donor limit ?"""
    return [n for (n,) in db.execute(sql, (limit,))]


def count(screen, limit):
    seen = []
    db.set_trace_callback(seen.append)
    screen(limit)
    db.set_trace_callback(None)
    return len(seen)


for screen in (one_by_one, joined):
    cost = [count(screen, n) for n in (1, 10, 50)]
    print(
        screen.__name__,
        cost,
        "pass" if max(cost) <= 3 else "fail",
    )
```

The first screen fetches the list and then asks for each person's name. With 1 item that is 2 queries; with 50, it is 51. The second makes one query whatever the size. The rule does not measure milliseconds. It measures the **shape of the growth**, and that can be checked on every change, in seconds, with no special environment.

The limit is plain: a single query can be dreadful. The count catches one kind of slowness, perhaps the most common on list screens, and leaves the others to the clock.

## Cost: separate what is fixed before dividing
Cost per unit ties spending to something the business understands, and choosing the unit has a lesson of its own: [aula:unitario]. The blood centre's rule turns that measure into a cut-off: up to 0.012. The program shows what the cut-off really measures.

```python rodar
FIXED, PER_DONATION, LIMIT = 250, 0.005, 0.012


def unit_cost(donations, fixed=FIXED, variable=PER_DONATION):
    return fixed / donations + variable


def show(label, value):
    print(
        f"{label:34} {value:.4f}",
        value <= LIMIT and "pass" or "fail",
    )


show("today, 32,000 donations", unit_cost(32_000))
show("same system, 36,000", unit_cost(36_000))
show("same system, holidays: 24,000", unit_cost(24_000))
show(
    "20% dearer per donation, 50,000",
    unit_cost(50_000, variable=0.006),
)
print(
    "breaks even at",
    round(FIXED / (LIMIT - PER_DONATION)),
    "donations",
)
```

These are four possible months. In the second, the system is identical to today's and passes. In the third, it is identical and fails badly. In the fourth, the spending that each donation adds has risen by 20%, and the rule approves with room to spare. **The rule is right by accident.** It answers the question "was it a busy month?".

```svg alt="Cost per donation falls with volume. The blue curve crosses the limit near 36,000 donations. The yellow one, for a system 20% dearer per donation, is already below the limit at 50,000" legenda="Both curves fall only because volume grows. The blue dot fails and the yellow dot passes, and the worse system is the yellow one."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M60 30V210H388" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M60 142H388" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="386" y="134" font-size="15" text-anchor="end" fill="#fb8b8b">limit 0.012</text><path d="M68.0 58.6L76.0 67.8L84.0 76.2L92.0 83.9L100.0 91.0L108.0 97.5L116.0 103.6L124.0 109.2L132.0 114.4L140.0 119.3L148.0 123.9L156.0 128.2L164.0 132.2L172.0 136.0L180.0 139.6L188.0 142.9L196.0 146.1L204.0 149.2L212.0 152.0L220.0 154.8L228.0 157.3L236.0 159.8L244.0 162.2L252.0 164.4L260.0 166.6L268.0 168.6L276.0 170.6L284.0 172.5L292.0 174.3L300.0 176.0L308.0 177.7L316.0 179.3L324.0 180.8L332.0 182.3L340.0 183.7L348.0 185.1L356.0 186.4L364.0 187.7L372.0 189.0L380.0 190.2" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M68.0 41.6L76.0 50.8L84.0 59.2L92.0 66.9L100.0 74.0L108.0 80.5L116.0 86.6L124.0 92.2L132.0 97.4L140.0 102.3L148.0 106.9L156.0 111.2L164.0 115.2L172.0 119.0L180.0 122.6L188.0 125.9L196.0 129.1L204.0 132.2L212.0 135.0L220.0 137.8L228.0 140.3L236.0 142.8L244.0 145.2L252.0 147.4L260.0 149.6L268.0 151.6L276.0 153.6L284.0 155.5L292.0 157.3L300.0 159.0L308.0 160.7L316.0 162.3L324.0 163.8L332.0 165.3L340.0 166.7L348.0 168.1L356.0 169.4L364.0 170.7L372.0 172.0L380.0 173.2" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="156" cy="128.2" r="7" fill="#6aaeff"/><circle cx="300" cy="159.0" r="7" fill="#facc15"/><text x="150" y="158.4" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">today</text><text x="276" y="62" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">20% dearer</text><text x="276" y="82" font-size="15" text-anchor="middle" fill="#facc15">per donation</text><text x="60" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="140" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="220" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="300" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="380" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="54" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">0.008</text><text x="54" y="147" font-size="15" text-anchor="end" fill="#a9b7c6">0.012</text><text x="54" y="79" font-size="15" text-anchor="end" fill="#a9b7c6">0.016</text><text x="224" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">thousands of donations a month</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">cost per donation</text></svg>
```

The repair is to measure the two parts. Let $F$ be the spending that exists with zero donations and $v$ the extra spending per donation. Then

$$ \text{unit}(n) = \frac{F}{n} + v. $$

$F$ and $v$ are architecture decisions. $n$ is the world. A rule that wants to watch the architecture puts limits on $F$ and on $v$, separately, and leaves the unit cost for the conversation with management.

**What it does not see.** Spending that climbs in steps, like the second machine that comes in when the first fills up. The cost of people. And the future: before release, there is no bill to read. For that moment there are calculators that read the infrastructure plan, and they run into one obstacle. Feitong Qiao and colleagues point out that estimating cost requires estimating how much each part will be used, and that this guess is the fragile step. Their proposal is to use the links between the parts to compute **bounds** on usage, instead of a single number [@qiao2024, p. 1 and 2]. An honest cost rule, before release, compares the limit with a range: "between 300 and 700 a month, if there are up to 60,000 donations".

## Security: the same door goes by several names
The rule "only port 443 open" looks like the most direct of the five. The program compares the version almost everyone writes first with a more careful one.

```python rodar
from ipaddress import ip_network

HOME = [ip_network("10.0.0.0/8"), ip_network("fc00::/7")]

rules = [
    {
        "name": "site",
        "from": 443,
        "to": 443,
        "source": "0.0.0.0/0",
    },
    {
        "name": "range",
        "from": 443,
        "to": 450,
        "source": "0.0.0.0/0",
    },
    {
        "name": "db",
        "from": 5432,
        "to": 5432,
        "source": "10.0.0.0/8",
    },
    {"name": "ssh", "from": 22, "to": 22, "source": "::/0"},
    {
        "name": "half",
        "from": 22,
        "to": 22,
        "source": "0.0.0.0/1",
    },
]


def naive(r):
    is_open = r["source"] == "0.0.0.0/0"
    return not is_open or r["from"] == 443


def wide(r):
    net = ip_network(r["source"])
    return not any(net.version == home.version and net.subnet_of(home) for home in HOME)


def careful(r):
    return not wide(r) or (r["from"], r["to"]) == (443, 443)


for r in rules:
    v = ["pass" if f(r) else "fail" for f in (naive, careful)]
    print(f"{r['name']:7} {r['source']:11}", *v)
```

The first version lets three of the five network rules through. The `range` one starts at 443 and runs to 450: eight ports. The `ssh` one is open to `::/0`, which is the whole internet written in IPv6. The `half` one is open to `0.0.0.0/1`, which is half of the world's IPv4 addresses and is not equal, letter for letter, to the text being searched for.

The careful version turns the question round. It does not look for the text of the whole internet. It asks whether the source is inside the house, and refuses everything that is not. It is the list of allowed things from the previous section, applied to addresses.

**What it proves.** That the declared configuration opens no other port to the outside.

**What it does not see.** The port opened by hand in the cloud console, which the configuration knows nothing about. The vulnerable program behind the right port. And intention: a port may be open on purpose, with a reason. Akond Rahman, Chris Parnin and Laurie Williams looked for signs of weakness in 15,232 infrastructure files and recorded 21,201 occurrences. When they reported a thousand of them to the owners, they received 212 replies, and in 148 the team agreed to fix it [@rahman2019]. Of the replies, three in every ten did not come with a yes. Of those who did not reply, nothing is known.

## Data: having an owner written down is not having an owner
The first-pass rule asks whether the owner field is filled in. The version below keeps the owner in the table's comment, inside the database itself, and checks the name against the list of active people. Then it asks two questions about the contents.

```sql rodar
create table person (name text primary key, active boolean);
insert into person values ('Rute', true), ('Caio', true), ('Lia', false);

create table donation (bag int, type text);
create table issue (bag int);
create table stock (type text, bags int);
comment on table donation is 'owner: Rute';
comment on table issue is 'owner: to be defined';
comment on table person is 'owner: Lia';

insert into donation values (1, 'O-'), (2, 'O-'), (3, 'A+'), (4, 'A+');
insert into issue values (2), (9);
insert into stock values ('O-', 1), ('A+', 1);

select t.table_name as table_name, t.comment as written,
       case when t.comment is null then 'fail: empty'
            when p.name is null then 'fail: nobody by that name'
            when not p.active then 'fail: person left'
            else 'pass' end as owner
from duckdb_tables() t
left join person p on 'owner: ' || p.name = t.comment
order by t.table_name;

select d.type, count(*) - count(s.bag) as expected,
       any_value(e.bags) as recorded,
       count(*) - count(s.bag) = any_value(e.bags) as matches
from donation d
left join issue s using (bag)
left join stock e on e.type = d.type
group by d.type order by d.type;

select s.bag as issued_but_never_received
from issue s anti join donation d using (bag);
```

Of the four tables, three have some text in the owner's place. One passes. "To be defined" is a text. Lia is a real person, who has left.

The second query rebuilds the stock from what came in and went out and compares it with the recorded number. One A+ bag is missing from the record. The third finds an issue with no receipt: bag 9 was handed over and never arrived. No rule about owners would find that.

Schelter and colleagues separate the dimensions into completeness, consistency and accuracy. Accuracy splits in two: syntactic, where the value belongs to the permitted set, and semantic, where the value matches the world [@schelter2018, p. 1782]. The program checks the first two and half of the third. **Whether bag 3 really is A+, only the laboratory knows.**

In a real blood centre in Brazil, two data rules would come from the law before any preference of the team. The Brazilian health regulation for the blood cycle requires records to be kept for at least 20 years [@rdc34, art. 15]. A routine that deletes old records needs a check that keeps it well away from that deadline. And health data linked to a person is sensitive personal data, with a mandatory record of the processing carried out [@lgpd, arts. 5 and 37]. A table with such contents and no known owner is a problem before it is an empty field. The wording of the rules was read on 29 December 2026; in a real case, confirm with the legal team and the health authority.

## How long the five may take
A check charges a price that does not show in the result: the wait. If the five take 25 minutes and the team releases eight times a day, that is 200 minutes of pipeline occupied, and someone will suggest skipping one. The time budget decides where each one lives.

| Check | Typical time, to be measured on your machine | Where it fits |
|---|---|---|
| Import path | Seconds | Before each change goes in |
| Query count | Seconds | Before each change goes in |
| Ports and sources in the plan | Seconds | Before each change goes in |
| Owner and consistency of data | Depends on volume | On every load, over what arrived |
| Clock with a large sample | Minutes to hours | Every night, on a reserved machine |
| Fixed and variable cost | A day behind the invoice | Every week, and on the plan before the change |

The table is a proposal of this lesson, and not a measurement. The criterion behind it is ours too: **what is fast and does not shake blocks; what is slow or shakes warns**. Notice that the kind of rule does not decide. Time appears in two rows, because the count is fast and exact, and the clock is neither.

There is a hidden gain in putting the fast ones first. Whoever made the mistake gets the answer while they still remember what they did. The code analysis team at Google chose the moment of code review for a similar reason: people already expect to change something, and are waiting for a colleague anyway [@sadowski2020].

## The check that lies most is the one that found nothing
One case is missing, and it cuts across all five rules.

```python rodar
imports, tables = {}, {}
print("layer:", "sqlite3" not in imports.get("domain", []))
print("data:", all(tables.values()))


def owner(tables, people):
    if not tables:
        return "not measured"
    ok = all(d in people for d in tables.values())
    return "pass" if ok else "fail"


active = {"Rute", "Caio"}
print(owner({}, active))
print(owner({"donations": "Rute", "stock": "to be defined"}, active))
print(owner({"donations": "Rute", "stock": "Caio"}, active))
```

The first two lines give true with **nothing** to examine. This is not a flaw in the language. The Python documentation says that `all` returns true when the collection is empty [@pyfuncoes], and logic agrees: "every table has an owner" is true when there are no tables, because there is no counterexample.

In practice, the collection ends up empty for humdrum reasons. The folder was renamed. The collector's credential expired. The file started being saved somewhere else. In all of them, the rule goes green at the exact moment it stopped looking.

The remedy is the third value. The `owner` function first checks that there is something to check. "Not measured" is neither pass nor fail. For a critical rule, treat it as a failure. For the others, open a task with a short deadline.

# linhas
## The direct rule and the path: what the search guarantees
Call $G$ the graph in which each file is a point and each `import` is an arrow. The direct rule checks whether the arrow $d \to b$, from the domain to the database, exists. The path rule checks whether $b$ can be reached from $d$.

::: teorema The search does not miss a path that is in the graph
If $G$ has a path from $d$ to $b$, the program's `path` function returns one. If it does not, the function stops and returns nothing.
:::

::: demonstracao
**It stops.** Each point enters the queue at most once, because it is marked in `seen` before entering. There is a finite number of points.

**It finds.** Suppose a path $d = x_0 \to x_1 \to \dots \to x_k = b$, and that the search ends without returning anything. $x_0$ entered the queue. When a point $x_i$ leaves the queue, all its neighbours are looked at: either the neighbour is $b$, and the search returns, or it enters the queue if it had not entered already. By induction, every $x_i$ with $i < k$ enters and leaves the queue. When $x_{k-1}$ leaves, $b$ is its neighbour, and the search returns. Contradiction.

**It does not invent.** Each stored path is extended only by arrows of $G$.
:::

The theorem speaks of $G$. The real program has another graph, $G^*$, with the links that happen while running. The two possible errors come from the difference between them.

- $G$ lacks an arrow that $G^*$ has: the rule may **pass wrongly**. This is the name built as text.
- $G$ has an arrow that never happens in $G^*$: the rule may **fail wrongly**. One example in Python is the `import` that serves only to annotate types. The tool cited has an option to ignore that case [@importlinter].

No search algorithm mends this. The theorem is right, and its reach ends at the collection. That is the general shape of the five rules: **the part that can be proved begins after the fragile part**.

## Where the number 59 comes from
The program showed that, with 58 measurements and none slow, a service with 5% slow requests still passes 5.10% of the time. With 59, 4.85%. The sum works for any percentile and any confidence.

::: teorema Smallest sample that supports a percentile
Suppose we want to use the rule "no measurement above the limit" to claim, with a risk of error of at most $\alpha$, that the share of requests above the limit is less than $q$. With independent measurements, it is necessary and sufficient that
$$ n \ge \frac{\ln \alpha}{\ln(1-q)}. $$
:::

::: demonstracao
If the true share of slow requests is $p \ge q$, the chance that none appears in $n$ independent measurements is $(1-p)^n \le (1-q)^n$. The worst case is $p = q$. The risk is at most $\alpha$ if, and only if, $(1-q)^n \le \alpha$. Take logarithms on both sides: $n \ln(1-q) \le \ln \alpha$. Since $\ln(1-q) < 0$, dividing reverses the sign and gives the result.
:::

For $q = 5\%$ and $\alpha = 5\%$, $n \ge 58.4$, that is, 59. For the 99th percentile, $q = 1\%$, the same confidence asks for 299. For the 99.9th, it asks for 2,995. **A team that promises the 99.9th percentile and tests with 100 requests has not tested the promise.** Notice what the theorem does not use: the shape of the distribution of times. It holds for any. What it does require is independence, and that is the first premise a test environment breaks.

The "none" rule is the cheapest in measurements and the most unfair to a good service. Allowing a few slow ones and raising $n$ brings the curve closer to vertical. The industrial vocabulary helps in talking to whoever asked for the limit: there is a level of defects you **want to accept** and one you **cannot accept**, and the plan is chosen by two points, one for each level [@nistsematech, section 6.2.2]. Ask for both. Whoever gives only one is asking for a line where there is a band.

## When an average can veto, and why it is not worth it
The first pass showed that "release at 80% or more" lets the security failure through. A colleague may reply: "then give security more weight". They are partly right, and it is worth knowing how far.

Give each rule $i$ a weight $w_i > 0$, adding up to 1. Release when the weights of the passing rules add up to at least $\tau$. Call $C$ the set of critical rules and $W$ the total weight of the others.

::: teorema An average with a veto
The weighted average blocks whenever a critical rule fails, and never blocks only because of failures in the others, if, and only if,
$$ w_i > 1 - \tau \ \text{ for every } i \in C \qquad \text{and} \qquad W \le 1 - \tau. $$
:::

::: demonstracao
If only the critical rule $i$ fails, the total is $1 - w_i$. To block, it must be less than $\tau$, which is the same as $w_i > 1 - \tau$. Other failures alongside only lower the total, so it still blocks. If all the non-critical rules fail and the critical ones pass, the total is $1 - W$. To release, it must be at least $\tau$, which is the same as $W \le 1 - \tau$. With fewer failures the total is higher, and it releases too.
:::

With $\tau = 0.8$, two critical rules of weight 0.45 and three others sharing 0.10 meet the conditions. So the average can imitate the veto. But it has become an obscure way of writing "both critical rules pass". Whoever reads the dashboard sees 55% and does not know why.

The case of equal weights is worse than it looks. With $n$ rules of weight $1/n$ and $\tau = 0.8$, a single failure blocks if $1/n > 0.2$, that is, if $n < 5$. **With four rules, any failure blocks, because 75% is less than 80%. When the fifth is added, any failure is let through.** The team added a safeguard and weakened the other four, without touching any of them.

The technical name of the problem is **compensation**: a weak point disappears behind strong ones. The manual on composite indicators by the OECD and the European Commission deals with it in so many words. In a weighted sum, compensation is complete, and poor performance on one item can be covered by high values on the others. The manual's example has two countries with four indicators, one scoring 21, 1, 1 and 1 and the other 6 on all. The averages are equal. The countries are not [@ocde2008, p. 103 and 104]. The manual does not forbid the average. It asks people to decide, beforehand, whether compensation is acceptable for that subject. For an open port, it is not.

## How many times a week the dashboard lies
Suppose each rule accuses for no reason with probability $\varepsilon$ on each release.

::: teorema The alarm of a set of rules
With $k$ rules, the chance that at least one accuses for no reason is at most $k\varepsilon$. If they err independently, it is exactly $1 - (1 - \varepsilon)^k$.
:::

::: demonstracao
The chance of a union is at most the sum of the chances, which gives $k\varepsilon$ with no assumption about dependence. With independence, none accuses with chance $(1-\varepsilon)^k$, and the complement is the result.
:::

```python rodar
def any_of(rules, false_rate):
    return 1 - (1 - false_rate) ** rules


for rules in (5, 30):
    row = [f"{any_of(rules, f):6.1%}" for f in (0.01, 0.02, 0.05)]
    print(rules, "rules:", *row)


def genuine(rarity, finds, false_rate):
    right = rarity * finds
    return right / (right + (1 - rarity) * false_rate)


for false_rate in (0.05, 0.01, 0.001):
    share = genuine(0.01, 0.9, false_rate)
    print(f"false alarm {false_rate:.1%}: {share:.0%} genuine")
```

With 2% false alarms per rule, which sounds small, five rules bother someone for no reason in 9.6% of releases. Thirty do so in 45.5%. The option turned down in the first pass, the ready-made catalogue of thirty rules, now has a number beside it: almost half the releases would stop to hear a mistake, at a rate per rule that nobody would complain about in isolation.

The second half of the program looks at the alarm once it has rung. Suppose 1 release in 100 has the defect, and the rule finds it 90% of the time. If it errs 5% of the time on good releases, only 15% of the alarms are genuine. If it errs 0.1% of the time, 90% are. The rarity of the defect rules the sum. Stefan Axelsson showed this effect for intrusion detectors: when the attack is rare, the false alarm rate is what limits the detector, and the value required may be out of reach [@axelsson2000].

The consequence for whoever chooses rules is practical. **A rule that accuses a rare defect has to be far more precise than one that accuses a common defect.** If it cannot be, do not let it block.

The sum is still optimistic, because it assumes that someone answers every alarm. The psychology of safety has measured what people do. In the doctoral thesis he defended at the University of Central Florida, James Bliss gave 138 students a main task and alarms that told the truth 25%, 50% or 75% of the time. Most did not answer them all: they matched how often they responded to how often the alarm was right [@bliss1993]. In [aula:execpainel], that result helps to choose what to show a board. Here, it changes what the rule is worth.

Suppose the team does the same, and answers a share of the alarms equal to the share that is genuine. This is an extrapolation of ours: these were students in a laboratory, and not a team running systems. The rule that is right 15% of the time finds 90 of every 100 defects, and someone answers 14. The one that is right 90% of the time finds the same 90, and someone answers 81. **On paper, both have the same detection.** The whole difference lies in the false alarm, which hardly anyone writes beside the rule. The detection that counts is the product of two parts: finding and being heard.

## Five rules, one collector: safeguards that fall together
The alarm theorem deals with errors that accuse. Errors that **keep quiet** follow another sum, and a more dangerous one. Suppose each rule fails to look on 1 day in 100, because of some problem in the collection. If the problems are independent, the chance of two rules going blind on the same day is $0.01 \times 0.01$, one in ten thousand. The chance of all five is one in ten billion. It looks like a wall.

Now suppose the five use the same credential to read the system. When it expires, all five go blind together. The chance of total blindness stops being one in ten billion and goes back to being one in a hundred.

::: teorema Common cause
Let $q$ be the chance that the shared part fails and $s$ the chance that each collection fails for its own reasons, all independent. The chance that the $k$ rules go blind at the same time is $q + (1-q)\,s^k$, and it is never less than $q$, however large $k$ may be.
:::

::: demonstracao
Either the shared part fails, with chance $q$, and all go blind; or it works, with chance $1-q$, and the $k$ must each fail on their own, with chance $s^k$. The two cases do not overlap, and the chances add up. The second term is not negative.
:::

Adding rules shrinks the second term and does not touch the first. With $q = 0.01$, the sixth, the seventh and the thirtieth rule buy nothing against this defect. What does buy something is separation: one of the critical rules reads the system with another credential, at another time, from another machine. So does an alert that does not depend on the collector, triggered by **silence**: "no result arrived today by 9 a.m.".

## The rules need testing too
A program has tests. The tests of the rules are defects planted on purpose. The idea comes from mutation testing: small artificial faults are introduced into the program, and one measures how many the test suite notices [@petrovic2021, p. 1]. Replace "program" with "system" and "test suite" with "set of rules".

The program below holds a healthy system, plants ten defects, one at a time, and applies two sets: the rules from the first pass and those this lesson has been building.

```python rodar
from copy import deepcopy

HEALTHY = {
    "imports": {"domain": ["util"], "util": ["datetime"]},
    "times": [180] * 59,
    "fixed": 200,
    "variable": 0.005,
    "donations": 32_000,
    "ports": [(443, "0.0.0.0/0")],
    "owners": {"donations": "Rute", "stock": "Caio"},
}
PEOPLE = {"Rute", "Caio"}


def reaches(g, start, target, seen=()):
    return any(
        x == target or (x not in seen and reaches(g, x, target, (*seen, x)))
        for x in g.get(start, [])
    )


def first(e):
    t = sorted(e["times"])
    unit = e["fixed"] / e["donations"] + e["variable"]
    return {
        "layer": "sqlite3" not in e["imports"].get("domain", []),
        "time": t[int(len(t) * 0.95)] <= 1000,
        "cost": unit <= 0.012,
        "security": {p for p, o in e["ports"] if o == "0.0.0.0/0"} == {443},
        "data": all(e["owners"].values()),
    }


def second(e):
    g, d = e["imports"], e["owners"]
    return {
        "layer": "domain" in g and not reaches(g, "domain", "sqlite3"),
        "time": len(e["times"]) >= 59 and max(e["times"]) <= 1000,
        "cost": e["fixed"] <= 260 and e["variable"] <= 0.0055,
        "security": {p for p, _ in e["ports"]} == {443},
        "data": bool(d) and set(d.values()) <= PEOPLE,
    }


def damage(**changes):
    e = deepcopy(HEALTHY)
    e.update(changes)
    return e


cases = {
    "no defect": damage(),
    "domain imports the database": damage(imports={"domain": ["sqlite3"]}),
    "imports it through util": damage(imports={"domain": ["util"], "util": ["sqlite3"]}),
    "folder was renamed": damage(imports={"rules": ["sqlite3"]}),
    "2 slow in 59 measurements": damage(times=[180] * 57 + [1200] * 2),
    "20% dearer each, volume 50,000": damage(variable=0.006, donations=50_000),
    "port 22 open": damage(ports=[(443, "0.0.0.0/0"), (22, "0.0.0.0/0")]),
    "port 22 open on IPv6": damage(ports=[(443, "0.0.0.0/0"), (22, "::/0")]),
    "table with no owner": damage(owners={"donations": "Rute", "stock": ""}),
    "owner: to be defined": damage(owners={"donations": "Rute", "stock": "to be defined"}),
    "name built as text": damage(imports={"domain": ["importlib"]}),
}


def report():
    caught = [0, 0]
    for name, state in cases.items():
        found = []
        for i, rules in enumerate((first, second)):
            fails = [k for k, ok in rules(state).items() if not ok]
            caught[i] += bool(fails)
            found.append(fails[0] if fails else "-")
        print(f"{name:36} {found[0]:10} {found[1]}")
    print("defects caught:", *caught, "of", len(cases) - 1)


report()
```

```svg alt="Table of ten planted defects. The first set of rules catches three; the second catches nine; neither catches the name built as text" legenda="Each row is a defect planted on purpose. A tick: the set noticed. A dash: it went by in silence. The last row is the most honest one."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="246" y="22" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">first</text><text x="344" y="22" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">second</text><text x="12" y="50" font-size="15" text-anchor="start" fill="#e6edf3">imports the database</text><path d="M237 45l7 8 13 -15" stroke="#facc15" stroke-width="4" fill="none"/><path d="M335 45l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="75" font-size="15" text-anchor="start" fill="#e6edf3">imports it by a detour</text><path d="M237 71h18" stroke="#7b8794" stroke-width="3"/><path d="M335 70l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="100" font-size="15" text-anchor="start" fill="#e6edf3">folder renamed</text><path d="M237 96h18" stroke="#7b8794" stroke-width="3"/><path d="M335 95l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="125" font-size="15" text-anchor="start" fill="#e6edf3">2 slow in 59</text><path d="M237 121h18" stroke="#7b8794" stroke-width="3"/><path d="M335 120l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="150" font-size="15" text-anchor="start" fill="#e6edf3">20% dearer</text><path d="M237 146h18" stroke="#7b8794" stroke-width="3"/><path d="M335 145l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="175" font-size="15" text-anchor="start" fill="#e6edf3">port 22</text><path d="M237 170l7 8 13 -15" stroke="#facc15" stroke-width="4" fill="none"/><path d="M335 170l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="200" font-size="15" text-anchor="start" fill="#e6edf3">port 22 on IPv6</text><path d="M237 196h18" stroke="#7b8794" stroke-width="3"/><path d="M335 195l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="225" font-size="15" text-anchor="start" fill="#e6edf3">no owner</text><path d="M237 220l7 8 13 -15" stroke="#facc15" stroke-width="4" fill="none"/><path d="M335 220l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="250" font-size="15" text-anchor="start" fill="#e6edf3">owner “to be defined”</text><path d="M237 246h18" stroke="#7b8794" stroke-width="3"/><path d="M335 245l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="275" font-size="15" text-anchor="start" fill="#e6edf3">name built as text</text><path d="M237 271h18" stroke="#7b8794" stroke-width="3"/><path d="M335 271h18" stroke="#7b8794" stroke-width="3"/></svg>
```

The first version catches 3 of 10. The second catches 9. Both sets approve the system with no defect, and that row matters as much as the others: a set that accused everything would catch 10 of 10.

Three caveats, because the scoreboard deceives those who want to be deceived. The defects were chosen by someone who already knew the rules; real ones do not ask permission. The number 9 is not a hit rate in the world, it is a list of covered cases. And the last row was left there on purpose: the name built as text escapes both. A scoreboard with no missed row ought to make you suspicious.

Keep the defects together with the rules and run both. On the day someone renames the `domain` folder, the row "domain imports the database" will stop being caught, and the test of the rules will fail. That is how a blind check gives itself away.

# quebre
## Case 1: the machine changed, and the code took the blame
In March 2025, the team that maintains a measuring tool called MooBench noticed that the program Kieker had become slower. The measurements ran on GitHub's integration service, on machines rented by the minute. The slowdown appeared between two changes to the code. Neither touched what was being measured: they only installed a package that the new system image no longer brought along [@yang2025, p. 2].

The first suspicion fell on the version of the operating system. The team set up eight runners, four at GitHub and four of their own, with both versions, and repeated the measurements every three hours. The conclusion was different: the slowdown came from a change of Linux kernel version [@yang2025, p. 1 and 2].

The case is small and very useful. The time rule was right: there was a real and reproducible slowdown. It got the culprit wrong, because the scope of the measurement included the machine, and nobody had written that down. **A time rule that runs on someone else's machine also measures that someone else.**

There are two known remedies. The first is to measure both versions of the program on the same machine, in random order. Christoph Laaber, Joel Scheuner and Philipp Leitner gathered more than 4.5 million measurements on three clouds. The variation between runs went from 0.03% to more than 100%, depending on the test and the machine. With both versions side by side, on the same instances, it was possible to detect slowdowns of 10% or less with high confidence [@laaber2019]. The second is to keep a canary test, which does not touch your program and ought always to give the same result. If it moves, suspect the machine, and that day's other measurements do not count [@daly2020, p. 5].

## Case 2: one limit for every test
Go back to MongoDB. The old system used the same 10% cut-off for every test. The authors show why no number would do: one test has a small, genuine step, smaller than the normal tremor of another. A cut-off that catches the first accuses the second every day [@daly2020, p. 2].

They changed the question. Instead of "did it move by more than 10%?", the new system asks "is there a point where the series started to behave differently?". The technique is called change point detection. Work that filled one person's whole day, and still fell behind, came to fit into part of it [@daly2020, p. 6].

The price has been published too. The technique needs a few results after the change in order to recognise it. In the main project, the alert usually arrived 5 or 6 days after the change, and the method says nothing about the latest run [@daly2020, p. 8]. It is no use for stopping a release. It is for finding the culprit afterwards.

Another team, at DataStax, adopted the same family of techniques and found an architecture problem inside it: the statistical test used random draws, and the same series gave different results on different runs. They replaced it with one that always gives the same answer [@fleming2023, p. 1]. A rule that changes its mind when nothing has changed is the case in [aula:instavel].

At the Federal University of Pernambuco, Brazil, Críssia Marcelino reached a third way out, on a commercial image editing program. The reference is the average of ten stable versions, and the margin is set above it. Versions with a confirmed defect stay out of the reference. In one of the scenarios the margin was 15%, and memory use in the bad version went past double the starting value. The method also found a second problem, at an earlier point than the one that had been reported [@marcelino2026, p. 60 to 65]. It is a study of one product and a few scenarios, and both failures were large. How it copes with a 3% slowdown remains to be seen.

## Case 3: the same tool, two answers
Nuno Saavedra and João Ferreira took a piece of configuration with no security problem and wrote it in three infrastructure languages. A well-known tool reported an exposed password in one of them. In another language, the same tool reported nothing, because the code that checks each language is separate [@saavedra2022, p. 1 and 2]. The answer depended on the language in which the question was asked.

The precision of these tools also varies by kind of problem. In the study by Rahman and colleagues with Ansible files, detecting passwords written into the code had a precision of 0.7 in one of the evaluations: three alerts in every ten were mistakes. Detecting an address open to everyone had 1.0 in the same sample [@rahman2021, p. 19]. The samples checked by hand were small. The lesson travels all the same: **there is no such thing as "the precision of the tool"**. There is the precision of each rule, and you decide rule by rule which ones may stop a release.

Anyone thinking of replacing the rule with a language model finds a similar pattern. Ehsan Firouzi and colleagues tested two models, GPT-4o and Gemini 2.0 Flash, on complete files from real projects. With a generic request, more than half the problems went unnoticed. With step-by-step instructions, the models found at least 67%. When the models generated the configuration from 89 vulnerable scenarios, only 7% of the versions came out secure [@firouzi2026, p. 1]. We read the abstract and the introduction, and the text is still a preprint. As a second reading, it may help. As the only rule, no.

## Case 4: when the data rule works
A case in production use, so that it does not look as though everything goes wrong. At Google, a sample of more than 700 data pipelines with validation showed what fires and what gets fixed in 30 days [@breck2019, p. 8 and 9].

| Problem | Pipelines where it fired | Fixed, among those that fired |
|---|---|---|
| New column, not in the contract | 10% | 65% |
| Column that vanished | 6% | 53% |
| Column almost empty | 3% | 82% |
| Wrong type | less than 1% | 100% |

The wrong type hardly ever happens and is always fixed. The authors argue for keeping the check all the same. It is cheap, and the agreement between contract and data goes on being checked [@breck2019, p. 9]. That is a good counterpoint to anyone who deletes every rule that has never failed. **The question is not how many times it failed. It is whether it would fail.** The planted defect answers.

They also try to explain what nobody fixes. Sometimes waiting solves it, because the bad batch slides out of the window. Sometimes the person on call did not see it or could not cope [@breck2019, p. 9]. The second hypothesis is theirs, with no measurement. It fits what Brittany Johnson and colleagues heard from 20 developers: all of them thought tools that analyse code were a good thing, and false alarms and the way warnings are shown were barriers to using them [@johnson2013].

## The false positive that counts is the reader's
A chapter in Google's book on software engineering gives the problem a useful name. The **effective false positive** is the alert after which the person did nothing good. A correct alert that nobody understood counts. A wrong alert that led someone to improve the code does not [@sadowski2020].

The definition moves the responsibility. Whoever writes the rule cannot defend themselves by saying that it is technically right. The company reports that it accepts a new rule only with fewer than 10% effective false positives, and that the overall rate was a little under 5% [@sadowski2020]. These are the company's own numbers, about its own tools. The criterion, though, can be copied tomorrow by a team of three: for a month, count the alerts and what each one led to.

There is a tension here, and care does not dissolve it. Cutting false alarms usually increases what slips through. The choice depends on which error costs more. A pointless alert costs minutes of attention. An open port in a health system can cost the privacy of thousands of people, who were not at the meeting where the limit was chosen.

## Exceptions: the part of the rule nobody designs
Every rule that blocks will meet the day when it should not. If there is no agreed path, the team invents one, and it is usually to delete the rule. Research has seen the orderly version of this: in Eclipse, 53 of the 151 violations of the general kind that existed before one release were resolved with exceptions added to three rules [@brunet2014, p. 65].

The import tool separates two kinds of exception that conversation mixes up. The **allowed** one is part of the design: that class really may pass. The **ignored** one is debt: it should not, and will be mended later. The effect on the result is identical, and the meaning is opposite. The difference shows when the exception no longer matches anything in the code. By default, the ignored one raises an error: the debt has been paid, delete the line [@importlinter].

An exception record for the blood centre, with the fields this lesson recommends:

| Field | Completed example |
|---|---|
| Rule and item | Layer: `domain.donation` reaches `sqlite3` through `util.cache` |
| Kind | Debt |
| Why now | The re-examination notice must go out today; separating the store takes two days |
| Risk accepted | Changing the database will mean touching the domain |
| Who approved | Rute, responsible for the system |
| Expires on | 15 January 2027 |
| What happens on expiry | The rule goes back to failing by itself |

The last row does the work. An exception with no expiry is a change of rule that nobody owned up to. And there is one number worth following every month: **how many exceptions exist and how many come from the same place**. Many, scattered, suggest a team without the support to follow the rule. Many, at the same point, suggest a rule written too broadly.

## Friday, 16:40: the rule stopped someone who had not opened the port
The cable car in this scene is fictional, and so are the numbers. Over the weekend, 4,200 people are expected to go up the mountain. On Friday, at 16:40, Iara sends a change of text: the ticket office screen will say when wind has stopped the cabins. Last Saturday, three hundred people bought tickets while the cable car was standing still.

The pipeline answers: **blocked. Port 8443 open to any origin.**

Iara has not touched any port. It takes her twenty minutes to find out that the radio supplier did it, on Tuesday, during a repair. The rule examines the whole state of the network at each delivery, and hers was the first since then.

Now stop and answer: **if Iara's delivery waits until Monday, what happens to the port?** Nothing. It stays open. The block hit the person passing by and did not touch the risk.

### Three reasonable people at five in the afternoon
Iara wants nobody to buy a useless ticket tomorrow. She also promised this to the ticket office, and the name on the red screen is hers.

Breno wrote the rule. Last year he granted two exceptions "until Monday", and both lived for eight months. For him, Friday afternoon is the hour when security turns into a favour. If he gives way today, he thinks he loses the rule.

Janaína, who can approve exceptions, is on a flight until 21:00. Nobody was named in her place, because it had never been needed.

### Whom the screen accuses
Taher Ghaleb and colleagues examined 350,246 builds from 153 open projects. Among those that failed, 33% had a cause in the environment, such as an error on the server, and 29% repeated an unfixed defect from an earlier build. The categories overlap in part, so they do not add up. The next finding matters to anyone who judges people: without cleaning out these cases, the analysis linked failures to features of the development work, such as the role of the person who sent the change. After the cleaning, those links disappeared [@ghaleb2019].

We read the abstract. These are build failures in open source, and not security rules in a company. The parallel is ours: **an inherited defect appears under the name of whoever arrived next**. Anyone who counts blocks per person, without separating the cause, is measuring who delivers most.

Breno made that separation the following week. In twelve weeks there were 31 blocks. In 19 of them, the person stopped had not touched the item accused: 61%.

### What could be done that Friday
- **Switch the rule off for an hour.** It solves the warning, opens the way for everything, and the next person will learn the path.
- **Close the port now.** It attacks the risk. But the supplier listens to the radio of both stations through it, and testing that with full cabins swaps one danger for another.
- **Wait until Monday.** It follows the rule to the letter. The price falls on those buying a ticket on Saturday, who do not know that a rule exists.
- **An exception for Iara's change alone**, with the port treated as a separate matter.

Breno and Iara called the operations coordinator, the most senior person who picked up. He authorised the fourth way out. The change went in at 17:50. The port was narrowed to the supplier's address, once the supplier had confirmed by telephone which one it was, and the radio was tested with empty cabins at 19:00. The record said who authorised it, why, and that the exception expired on Monday at 12:00.

There was a cost. Breno worked until 20:00. The decision was taken by someone with no written authority for it, and Janaína could have disagreed on landing. And the way out existed only because the supplier answered. Had it not, the honest reply would have been a poster at the ticket office.

The rule changed in two places. A **new** defect stops the delivery that brings it. An **inherited** defect calls the owner of the item, with one day to act, and lets the others through. Breno resisted the second: "nobody reads warnings". He is right, and so he accepted it with a catch: an inherited defect older than one day goes back to stopping everyone.

::: exercicio Rewrite the red screen
Today's message says: "FAILED. Table without an owner: `coupons`. Delivery refused." The person stopped did not create the table. Rewrite the message in up to five lines and say, in two more, who can grant an exception when the person responsible is away.
:::
::: solucao
Message: "The table `coupons` has had no owner since 3 March. Your change did not cause this. The Sales team has been told and has until 10:00 tomorrow. Your delivery can go ahead. If you need someone urgently: the on-call channel." Exception: "When Marta does not reply within 30 minutes, whoever is on call for operations decides. The exception covers one change, expires within three days, and Marta reviews it when she returns."

**Marking, from 0 to 5.** Says whether the person caused the problem or inherited it (2). Points to who acts and by when (1). Names a substitute for the exception (1). The exception has a scope and an end (1). Take off 1 mark for solving the case by removing the rule.
:::

**One step up.** A principal treats the second name on the approval list as part of the rule, because a rule with a single approver has opening hours. A director finds out something about herself: the target she gave Breno's team was "zero exceptions". Under that target, Iara's Friday was Iara's problem. A target about **how long the risk stays open** would have put the two of them on the same side.

## The limit that becomes a target
The first pass warned: if the team writes "to be defined" in order to pass, the rule measures form-filling. David Manheim and Scott Garrabrant organised the ways in which a measure stops standing for the goal when pressure is put on it [@manheim2018]. The whole subject is in [aula:goodhart]. In the five rules, it looks like this:

| Rule | The shortcut of someone who must pass today | The countermove |
|---|---|---|
| Layer | Create a `bridge` module that imports the database | Follow the path, and not the link |
| Time | Warm up the memory before measuring | Measure the first run as well |
| Cost | Move the spending to another account | Limit the total of the system's accounts |
| Security | Open by hand and close before the scan | Scan at random times, with a log of changes |
| Data | Put the same person on every table | A limit of tables per person and one question a month to each owner |

The last row deserves attention. Someone who owns 38 tables owns none of them, and will be held to account for them all. The rule has passed the problem of the table on to a person, usually the one with least power to refuse. **When a check points at a name, ask whether that person agreed, and whether they have the time and the authority to act.**

## Who pays for the rule
Checks hand out work, and hardly ever evenly. Whoever writes the limit is rarely the one woken up by it. The team that releases more often hears more false alarms, because it goes through the door more often. Newcomers are refused more, because they know fewer exceptions.

This is not an argument against rules. In the Campina Grande study, an Eclipse developer gave the best sentence on the subject: the rules exist to help those who do not know where they are treading. The author of the thesis summed up the conversation as an observation: rules are created to guide, and not to blame [@brunet2014, p. 61]. You can tell whether your rule is like that by reading the message it prints. A message that guides says what happened, why it matters and what the right path is. The import tool cited even has a field for that text [@importlinter].

# agora
## Before the exercises: a script for Monday
1. Choose **one** rule the team already has. Only one.
2. Write down, in four lines, the collection, the criterion, the scope and the response.
3. Empty the collection on purpose: point it at a folder that does not exist. Did the rule pass? Mend that before anything else.
4. Plant a defect it ought to catch. Did it?
5. Count its last ten alerts. In how many did someone do something useful?
6. Decide out loud whether it blocks, warns or goes.

The script fits into an hour. If the rule does not survive step 3, you have already earned your month.

## The five, written out in full
This is the card the blood centre's team would have after this lesson. Copy the columns and change the contents.

| Rule | Collection | Criterion | Not measured when | Response |
|---|---|---|---|---|
| Layer | `import` paths starting from `domain` | None reaches a database library | Fewer files than yesterday, down by a third | Blocks; Rute decides exceptions |
| Time | Queries per screen, with 1, 10 and 50 items | At most 3 in each case | The screen did not open in the test | Blocks; whoever changed it fixes it |
| Time, at night | 2,000 varied requests, on a reserved machine | Up to 83 above 1,000 ms | Canary outside its normal range | Warns; Caio looks in the morning |
| Cost | The month's invoice, with the fixed part separated | Fixed up to 260; variable up to 0.0055 | Invoice more than 3 days late | Warns; conversation on Friday |
| Security | Network plan and scan of both accounts | Only 443 accepts an outside source | One of the accounts did not reply | Blocks; Rute decides exceptions |
| Data | Table comments, active people, rebuilt balance | Active owner and a balance that matches | No table found | Sets the load aside; the table's owner answers |

The card has six rows because time became two rules. The limits are invented for the case. The middle column, "not measured when", is the one that hardly ever appears on real cards. If you copy only one column, copy that one.

The list also shows what was left out on purpose: no rule about documentation, test coverage or style. The team has three people. Each extra row is a row somebody must know how to answer at 5 p.m. on a Friday.

## Exercises
::: exercicio 1. The rule that was happy
A team has the rule "no file in `screens/` queries the database directly". It has passed for seven months. Last month, the `screens/` folder became `interface/`. (a) What has the rule answered since then? (b) Write the criterion that would prevent it. (c) Is the criterion "the folder exists" enough?
:::

::: solucao
(a) Pass, with zero files examined. "No file queries" is true of an empty set.

(b) If the number of files examined is zero, answer "not measured". As the rule is critical, treat it as a failure.

(c) No. The folder may exist with one forgotten file, while the other 80 have moved. A better criterion compares the number of files examined with that of the last run and asks for an explanation if it falls by more than, say, a third. The number is a first guess. Best of all is to keep a planted defect: a copy of the project with one screen that queries the database. If the rule passes on it, the rule has died.
:::

::: exercicio 2. How many measurements for a promise
The team wants to claim that fewer than 1% of requests take more than 2 seconds. (a) With no slow ones allowed, how many independent measurements give a risk of at most 5%? (b) And to claim that fewer than 5% do, with a risk of 1%? (c) The test environment makes 1,000 requests in a minute, always with the same person and the same product. Are they any use?
:::

::: solucao
(a) $\ln 0.05 / \ln 0.99 = 298.07$, so 299.

(b) $\ln 0.01 / \ln 0.95 = 89.8$, so 90.

(c) There is quantity to spare and no independence. The second request finds in memory what the first one fetched. The 1,000 measurements describe a single case, the most favourable one. Vary the person, the product and the moment, and measure the first run separately. If that is not possible, write down the scope: "holds for repeated requests with warm memory".
:::

::: exercicio 3. Two months of bills
In October, a digital library spent 1,400 with 25,000 loans. In November, 1,460 with 28,000. The limit is 0.05 per loan. (a) Split the spending into fixed and variable, assuming nothing changed between the months. (b) From how many loans does the rule pass? (c) A change raises the variable part by 50%, and in December there are 60,000 loans. What does the rule say? (d) What rule would you write? (e) What is the weakness of item (a)?
:::

::: solucao
(a) $v = (1460 - 1400)/(28\,000 - 25\,000) = 0.02$. $F = 1400 - 0.02 \times 25\,000 = 900$.

(b) $900/n + 0.02 \le 0.05$ gives $n \ge 30\,000$. October and November fail: 0.056 and 0.0521.

(c) $900/60\,000 + 0.03 = 0.045$. It passes, in the month in which the variable cost of each loan rose by 50%.

(d) Fixed up to 950 and variable up to 0.022, checked separately, with a margin the team can explain. The unit cost stays in the management report.

(e) Two points always fit on a line. The numbers do not test the hypothesis that spending is a line, nor the one that nothing changed. With six months, you can see whether the points line up. With two, it is an assumption.
:::

::: exercicio 4. The fifth rule
Four rules have the same weight, and the release goes ahead at 80% or more. (a) What happens when one fails? (b) The team adds a fifth, with the same weight. Show what changes. (c) Propose weights so that security and layer veto and the other three never block on their own, with the same cut-off. (d) Would you deliver this solution?
:::

::: solucao
(a) $3/4 = 75\% < 80\%$. It blocks, whichever rule it is.

(b) $4/5 = 80\%$. It releases. The first four lost the power to block when the fifth came in.

(c) Each critical rule needs more than 0.20, and the others, together, at most 0.20. For example, 0.41 and 0.41 for the critical ones and 0.06 for each of the others: total 1.00. If a critical rule fails, 59%. If the three others fail, 82%, and it releases.

(d) No. It works and nobody can read it. "Block if security or layer fails" says the same in one line, and is still right when the sixth rule arrives.
:::

::: exercicio 5. The alarm rang
A security rule finds 95% of the genuine problems and accuses 8% of the good releases. Two per cent of releases have a problem. (a) The rule accused today's release. What is the chance that the problem exists? (b) The team can bring the false alarm down to 1% or raise detection to 100%. Which should it choose? (c) A colleague says: "with a 20% chance, I can ignore it". Reply.
:::

::: solucao
(a) In 1,000 releases, 20 have a problem and 19 are accused. Of the 980 good ones, 78.4 are accused. $19 / 97.4 = 19.5\%$.

(b) With a 1% false alarm, it is $19 / (19 + 9.8) = 66.0\%$. With 100% detection and the same 8%, $20/98.4 = 20.3\%$. For confidence in the alarm, the first option is far better. The second finds one more problem in every thousand releases. If that problem is a leak of health data, it may be worth more than the confidence. The sum does not decide alone: it shows what is being traded.

(c) The chance before the alarm was 2%. Now it is ten times greater. A twenty per cent chance of an open port justifies twenty minutes of checking. What it does not justify is waking three people. The remedy is a second check, dearer and more precise, only for the accused cases.
:::

::: exercicio 6. Qualifying question: four blood centres and a Friday
The fictional Ipê Network brings together four blood centres. It is 5 p.m. on Friday. Today's release fixes a defect that failed to tell 62 people that their test needs repeating. The dashboard shows:

- **Layer:** failing for three weeks. There are 140 recorded exceptions, 118 of them from a class that writes events.
- **Time:** passes, with 20 measurements taken now.
- **Cost:** fails. It also failed in February and July, months with school holidays in Brazil.
- **Security:** passes. The collection examined one of the two cloud accounts; the credential for the second expired on Tuesday.
- **Data:** passes. All 41 tables have an owner. Thirty-eight belong to Noemi, who joined two months ago.

Security and layer are critical: if they fail, the release stops. The director wants an answer in ten minutes. Say what you do today, what you do next week and what changes in the rules. There is more than one defensible answer.
:::

::: solucao
**What the dashboard really says.** Security is **not measured**, and not approved. Layer fails because of a rule that is too broad: 118 of 140 exceptions come from one place. Cost is probably measuring the calendar. Time passes with a plan that approves 39% of services twice as bad as agreed. Data passes because someone wrote a name.

**Today.** Both sides carry weight. Stopping protects against an open port that may exist. Going ahead ends a harm that does exist: 62 people without a health notice.

*Answer A.* Tell the 62 people now, by telephone, without depending on the release. That takes the urgency out of the technical decision. Renew the credential, run security on the second account and release if it passes. Layer goes ahead as a written exception, because the defect is known and three weeks old.

*Answer B.* Release today with a recorded exception for both critical rules, if the change touches neither the network nor permissions, and if someone has checked the second account's ports by hand. The director approves, with the risk written down and a deadline of Monday.

Both are defensible. Answer A is better because it sees that **telling people does not have to wait for the program**. The weak answer discusses the dashboard and forgets the 62.

**Next week.** Talk to Noemi before touching the data rule: did she agree to the 38 tables? Rewrite the layer rule with explicit permission for the events class; 22 exceptions are left, which fit into one reading. Separate fixed and variable cost using the year's numbers.

**In the rules.** Three values in the result, with "not measured" counting as a failure for the critical ones. An alarm when the credential is seven days from expiry. A sampling plan with both levels written down. A limit of tables per person. One planted defect for each rule.

**Marking criteria (10 points).** Treats security as not measured (2). Separates telling people from the release (2). Reads the concentration of exceptions as a flaw in the rule (1). Links the cost failures to the calendar and proposes the split (1). Notices that 20 measurements say little, without making that the centre of the decision (1). Treats Noemi as a person to be heard, and not as a field to be corrected (1). The exception has an approver, a risk and a deadline (1). Says what would change their mind (1).
:::

## A research project that fits into four months
**Question.** How many of the architecture rules written in open projects would silently stop working after a humdrum change?

**Method.** Choose 20 to 30 public Python repositories that have import contracts in their configuration file. For each contract, apply four changes to a copy: rename the folder it cites; create the forbidden `import`; create it through an intermediate module; build it as text. Run the tool and note whether it fails, passes or reports a configuration error.

**Measures.** The share of contracts that notice each change. The share that pass without examining anything. In the history, how many times the cited folder has already been renamed.

**Threats.** Projects with written contracts are more careful than average, so the result understates the problem. The four changes are your choice. The version of the tool changes its behaviour: fix it and publish which one you used. A project may have another safeguard that your copy does not run.

**What would change practice.** If most report an error when they cannot find the folder, this lesson's advice is already built into the tool, and applies to home-made rules. If not, there is a useful bug report to write.

# lembrar
## Block or warn: two good arguments
One side says that a rule without consequences is decoration. If the release goes ahead, the violation becomes debt, and nobody comes back. The finding of Brunet and colleagues in four open systems partly supports that reading. The teams knew about the violations and worked to remove them. Even so, the total grew in the long run, and some came back after being fixed [@brunet2012].

The other side says that blocking by mistake teaches people to go round. The same data serves it: most of what the rules accused did not matter to those who maintained the system [@brunet2014, p. 64]. Blocking for that would mean stopping work for nothing.

Both are right under different conditions, and the condition can be measured. Block when three things are true: the harm is large and does not come back, the rate of effective false positives is low, and there is an exception path with an owner and a date. Is one missing? Warn. The line between blocking, alerting and setting aside, for data, has a lesson of its own: [aula:gate]. This rule of three conditions belongs to this lesson, and not to a study.

## Write the rule or infer it from what already exists
This whole lesson has assumed that someone knows the rule. In many systems nobody does, or the person who did has left. One line of research tries the reverse route: look at the code and its history, find what almost all the files do and accuse the few that stray. In the doctoral thesis he defended at the Federal University of Minas Gerais, Cristiano Maffort did this without asking for a full specification, and reported precision between 51% and 63% [@maffort2014].

The number allows two honest readings. For blocking a release, it is low: almost half the alerts would be wrong. For an afternoon's conversation about "which rules do we follow without having written them down?", it is excellent: of every two alerts, one reveals something true about a system that nobody fully understood any more.

The risk of the reverse route is another, and precision does not measure it. **What almost everyone does may be the mistake.** If 90% of screens query the database directly, the tool will accuse the 10% that respect the layer. Frequency says what is common. What is right is still a decision.

## What is still open
::: aberto Can we decide on the spot whether this change made things slower?
Change point detection works by looking back, and the MongoDB authors list among the open problems knowing whether a specific change altered performance [@daly2020, p. 7 and 8]. Testing everything on every change is expensive. A 2026 study using the history of Firefox proposes a model that estimates the risk of each change in order to decide what to test first. In simulation, it cut test runs by 32.4%, with the time to find the culprit close to today's. The model told risky changes apart with modest quality, 0.694 on a scale where 0.5 is a coin toss [@sayedsalehi2026, p. 1]. **How to investigate:** repeat the simulation on a small project, with a hundred times less history. **Threat:** what was never tested does not show up as a slowdown, and the model learns from that silence.
:::

::: aberto Can a cost rule be checked against reality?
Qiao and colleagues evaluated their tool on more than a thousand real configurations and point to what was missing: there is no public data on how much each one was used, because companies keep it to themselves [@qiao2024, p. 9]. We know whether the computed bound is coherent. We do not know whether it is right. **How to investigate:** ask three organisations for the plan and the bill of the same month, with the values multiplied by a secret factor. **Threat:** those who agree to show their bill usually have their bill in order.
:::

::: aberto What makes a check guide instead of punish?
The most cited cause for breaking a rule was ease [@brunet2014, p. 67]. If so, changing the rule's message, with the right path ready to copy, ought to reduce violations more than blocking does. In this search, we did not find a study comparing the two for architecture rules. **How to investigate:** assign at random, by repository, the short message or the message with an example, and measure how many violations of the same kind come back in three months. **What would change this lesson's conclusion:** if both messages give the same result, the time spent on wording ought to go into making the right path shorter in the code itself.
:::

## What to take from this lesson
**Pass is a statement about the collection.** Always ask what it looked at, and how many items.

**Use three answers.** Pass, fail and not measured. The third avoids the worst mistake of the five.

**Follow the path.** A dependency in three steps is a dependency.

**Twenty measurements approve a great deal.** Write down both levels, what you want to accept and what you cannot, and let the sum say how many measurements to take. Where you can, count the work instead of the time.

**Separate fixed from variable.** Cost per unit mixes your architecture with how busy the month was.

**Ask what is allowed.** The list of forbidden things approves everything that has not been invented yet.

**Do not add safeguards into an average.** The fifth rule can weaken the other four.

**Plant defects in the rules.** A check that has never failed may be excellent or may be blind, and only a deliberate defect tells the two apart.
