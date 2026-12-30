# ideia
## Three things the word blends together
Whoever says "this smells" is usually making three different claims at once. Pulling them apart is half the work of anyone who reviews code.

::: definicao Smell, evidence and cost
Let $c$ be a piece of code. A **smell** is a predicate $S(c)$ about the shape of that piece: you can decide whether it holds by looking, without running the program. A **design problem** is a property $P(c)$ about future changes: certain likely alterations will cost more than they need to. To say that $S$ is **evidence** of $P$ is to claim that $\Pr[P \mid S] > \Pr[P]$, and not that $S$ implies $P$.
:::

The definition belongs to this lesson, but the idea behind it is already in the short piece where Martin Fowler explains the term. He insists on two points: a smell is, by definition, quick to spot, and it does not always indicate a problem, so you have to look deeper [@fowler2006].

Each of the three parts calls for a different kind of proof. To support $S(c)$, you point at the line. To support the claim that $S$ is evidence of $P$, you need data on many pieces of code. To support the claim that *this* piece has the problem $P$, you need to know which changes lie ahead. Most endless arguments in code review happen because someone has proved the first and believes they have proved the third.

## A list with no ruler
The best-known list comes from Fowler's book on refactoring, with names such as long function, large class, long parameter list and duplicated code. Two decades later, Lacerda, Petrillo, Pimenta and Guéhéneuc gathered the secondary studies on the subject in a review of reviews carried out between UFRGS, a federal university in the south of Brazil, and universities in Canada. They found a concept that is widely used and poorly bounded: there is no rigorous definition and no agreement on how to classify smells [@lacerda2020, p. 3], the same problem appears under different names in different studies [@lacerda2020, p. 18], and there is no consensus on the numerical thresholds that separate what smells from what does not [@lacerda2020, p. 21].

The consequence is practical. When two tools disagree about your "large class", perhaps neither is faulty. They have adopted different thresholds for a word that never had one.

## Four neighbours that call for another response

| Name | What it claims | Proof it needs |
|---|---|---|
| Defect | the result is wrong | an input and the expected output |
| Rule violation | the team agreed on something else | the written rule |
| Antipattern | a recurring solution that tends to go badly | the context in which it fails |
| Technical debt | there is a cost that grows over time | what is paid at each change |

A smell is the weakest of the five, and that is a virtue. It lets you open the conversation without accusing anyone of a mistake. Moving from smell to debt means measuring what is being paid, which is the business of [aula:divida]. How many files a change touches belongs to [aula:coesao], and whether to repeat or extract belongs to [aula:abstracao].

## Where smells come from
The story told most often is one of erosion: code is born clean and decays one patch at a time. Tufano and colleagues tested it on the history of 200 open-source projects from the Android, Apache and Eclipse ecosystems, with more than half a million commits mined and 9,164 commits examined by hand. The result contradicts a good part of the story [@tufano2015, p. 1]. Most instances are already there when the file is created. Only some kinds, such as the complex class, appear after several changes [@tufano2015, p. 7]. The median number of commits until a smell appears is zero [@tufano2015, p. 5].

The same study went looking for culprits. Whoever introduces a smell has hardly ever joined the project recently, and in more than half of the cases was in a month of heavy workload. The authors conclude that workload and deadline pressure favour smells [@tufano2015, p. 8, 10]. A caveat belongs here. Heavy workload, in the study, means being in the top quarter for number of commits that month [@tufano2015, p. 5]. Whoever makes more commits introduces more of everything, smells included, and the authors acknowledge it [@tufano2015, p. 8]. To blame the hurry, you would have to compare smells *per commit*. The figure on newcomers has the same limit: only each person's first three commits count, and those are a small fraction of the total.

One number tends to surprise: between 4% and 11% of the commits that introduced smells were refactorings [@tufano2015, p. 7]. Tidying makes a mess too.

A master's dissertation at UFMG, in Brazil, reached a similar figure by another route. Thanis Paiva followed the evolution of two systems and saw that smells had been present since the class or method was created in 74.4% of cases in one and 87.5% in the other [@paiva2017]. These are two systems chosen for study, not a sample of the world. Still, the agreement between the two works changes the advice: reviewing the *new* file pays better than hunting through the old one.

## Each sign makes a different change expensive
A smell helps you decide only if you can say *which* change it gets in the way of. The table is this lesson's reading of the most common names on the list.

| Sign | Change that becomes expensive | When it can stay as it is |
|---|---|---|
| Long parameter list | giving callers one more piece of data | the caller is a tool, not a person |
| Nested conditions | adding an exception to the rule | the rule comes from a standard that does not change |
| The same edit in several files | any change to that rule | the rule is about to be retired |
| One file edited for different reasons | working in parallel without conflicts | a single person looks after it |
| Public attributes used from afar | changing how the data is represented | the data is a public, stable format |

The third column is the one that lists of smells tend to leave out. It turns the list into questions. A smell can also be a sign of something larger than the piece of code itself: Isela Macía Bertran's doctoral thesis at PUC-Rio deals precisely with separating the code anomalies tied to architectural problems from those that are not, and reports that detectors look at the code without considering how it relates to the architecture [@macia2015].

# imagine
The tuner gets the essentials right. She separates listening from touching, she writes down what she heard, and the note lets someone else check it.

The analogy misleads on one point. A piano has a standard. There is a correct frequency for each key, and two tuners with the same device arrive at the same note. Code has no tuning fork. Two experienced people look at the same function and disagree, and the "Line by line" part measures how large that disagreement is.

It also hides the future. A flat string will bother people at the next concert, whatever the music. A confusing piece of code bothers someone only if they need to change it. To complete the picture, hand the tuner the season's programme: if middle F does not appear in any piece, it goes to the end of the list.

# preveja
## The right number for the wrong question
The lesson's prediction asks for two numbers, and almost everyone gets them right. The interesting mistake comes afterwards: believing that the numbers measure difficulty. Here are three functions that always return the same result, with three measures.

The first is **cyclomatic complexity**, proposed by Thomas McCabe in 1976, which counts the independent paths through a function [@mccabe1976, p. 308]. The second is **cognitive complexity**, created by the company SonarSource, which adds 1 for each break in the flow and 1 more per level of nesting [@campbell2023, p. 5]. The third is the depth you already know. The program implements a reduced version of the first two, enough for `if`, conditional expressions and the operators `and` and `or`.

```python rodar
import ast

code = """
def nested(a, b, c):
    if a:
        if b:
            if c: return 1
    return 0

def in_a_row(a, b, c):
    if not a: return 0
    if not b: return 0
    if not c: return 0
    return 1

def in_one(a, b, c):
    return 1 if a and b and c else 0
"""


def visit(node, level, tally):
    for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.If, ast.IfExp)):
            tally["paths"] += 1
            tally["cognitive"] += 1 + level
            tally["depth"] = max(tally["depth"], level + 1)
            visit(child, level + 1, tally)
        else:
            if isinstance(child, ast.BoolOp):
                tally["paths"] += len(child.values) - 1
                tally["cognitive"] += 1
            visit(child, level, tally)


for f in ast.parse(code).body:
    tally = {"paths": 1, "cognitive": 0, "depth": 0}
    visit(f, 0, tally)
    print(f"{f.name:10}", tally)
```

By the count of paths, the three functions are equal: 4. By the cognitive count, the nested one costs 6, the row of returns costs 3 and the one-line version costs 2. None of the measures is wrong. The first answers "how many tests do I need to walk every independent path?". The second tries to answer "how much does a person have to hold in their head?".

```svg alt="Two drawings side by side. On the left, three if boxes, each further in, worth plus 1, plus 2 and plus 3. On the right, three aligned boxes, worth plus 1 each" legenda="Both shapes have the same four paths. The cognitive measure charges more for each level of nesting, which is why it tells 6 from 3."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Nested</text><text x="218" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">In a row</text><rect x="20" y="42" width="150" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="30" y="64" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="160" y="64" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">+1</text><rect x="218" y="42" width="150" height="34" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="228" y="64" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="358" y="64" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">+1</text><rect x="46" y="86" width="124" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="56" y="108" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="160" y="108" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">+2</text><rect x="218" y="86" width="150" height="34" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="228" y="108" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="358" y="108" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">+1</text><rect x="72" y="130" width="98" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="82" y="152" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="160" y="152" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">+3</text><rect x="218" y="130" width="150" height="34" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="228" y="152" font-size="15" fill="#e6edf3" text-anchor="start">if</text><text x="358" y="152" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">+1</text><text x="20" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">paths: 4</text><text x="218" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">paths: 4</text><text x="20" y="226" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">cognitive: 6</text><text x="218" y="226" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">cognitive: 3</text></svg>
```

## What is known about the second question
Muñoz Barón, Wyrich and Wagner set out to check whether cognitive complexity really measures understanding. They gathered data from ten earlier studies, with about 24,000 evaluations of 427 snippets, and combined the correlations [@munoz2020, p. 1]. With the **time** people take to understand, the mean correlation was 0.54. With the **rating** they give to how clear the code is, it was −0.29: more complexity, a worse rating. With **correct answers** to questions about the code, the mean was −0.13, with an interval that includes zero and one study in which the sign flips. The only source of physiological measures had 12 snippets and gave zero [@munoz2020, p. 7-8].

Read the whole set with care. Code can take longer to read and still be understood correctly. The metric follows the delay and the feeling. The authors suggest an explanation: faced with a difficult snippet, people spend more time and compensate [@munoz2020, p. 9].

One limit goes unnoticed. In nine of the ten data sets, the most complex snippet scored 16 or less, and the medians lay between 1 and 4. Seven sets used students, alone or mixed with professionals [@munoz2020, p. 6]. The sentence "above 15 it becomes incomprehensible", common in tool settings, speaks of a region where these studies have almost no data.

There is another warning against intuition. In an experiment with 222 professionals, Ajami, Woodbridge and Feitelson compared snippets with similar function and different structure. `for` loops were significantly harder than `if` statements, and only some negations made reading harder [@ajami2018]. A ruler that adds 1 for every branch treats as equal things that people do not read in the same way.

# rodar
## The large file fools any ruler
Suppose someone measures a thousand files and shows that "the ones that smell are twice as likely to have a defect". It looks like proof. Before you accept it, ask about size. A large file has more places for a defect to live and more places for a tool to find a smell. Size on its own can manufacture the relationship.

The program creates two worlds with 40,000 invented files. In both, the smell is more likely in a large file, and defects arrive at a rate proportional to the lines. In the first world, the smell does no harm at all. In the second, it doubles the defect rate. Two numbers come out of each world. The **odds ratio** divides the odds of a defect among files that smell by the odds among those that do not, and 1 means "no difference". The second version compares only files in the same size band and then pools the bands, using the method of Mantel and Haenszel.

```python rodar
import math
import random


def odds(table):
    a, b, c, d = table
    return (a * d) / (b * c)


def by_band(files, bands=10):
    ordered = sorted(files)
    step = len(ordered) // bands
    top = bottom = 0
    for i in range(bands):
        a, b, c, d = count(ordered[i * step : (i + 1) * step])
        total = a + b + c + d
        top += a * d / total
        bottom += b * c / total
    return top / bottom


def count(files):
    a = sum(s and d for _, s, d in files)
    b = sum(s and not d for _, s, d in files)
    c = sum(d and not s for _, s, d in files)
    return a, b, c, len(files) - a - b - c


def simulate(effect):
    draw = random.Random(13)
    files = []
    for _ in range(40_000):
        lines = math.exp(draw.gauss(5, 1))
        smell = draw.random() < lines / (lines + 600)
        rate = lines / 1000 * (effect if smell else 1)
        defect = draw.random() < 1 - math.exp(-rate)
        files.append((lines, smell, defect))
    return odds(count(files)), by_band(files)


for effect in [1, 2]:
    raw, adjusted = simulate(effect)
    print(f"smell multiplies the rate by {effect}: raw {raw:.2f}, by size band {adjusted:.2f}")
```

In the world where the smell is innocent, the naive sum convicts it with 2.27. Comparing like with like leaves 1.02, which is noise. In the second world, the sum by band reports a real effect. It does not return exactly 2 because an odds ratio and a ratio of rates are different things, and the first overstates the second when defects are common.

```svg alt="Four bars. In the innocent smell world, the naive figure is 2.27 and the figure by size is 1.02. In the guilty smell world, 4.80 and 2.50" legenda="Compare each pair of bars with the dashed line. On the left, only the naive figure accuses. On the right, the accusation survives a comparison of files of the same size."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M54 168H388" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="70" y="127.4" width="50" height="72.6" fill="#fb8b8b" fill-opacity=".8"/><text x="95" y="119" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">2.27</text><rect x="132" y="167.4" width="50" height="32.6" fill="#34d399" fill-opacity=".8"/><text x="157" y="159" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1.02</text><text x="126" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">innocent smell</text><rect x="240" y="46.4" width="50" height="153.6" fill="#fb8b8b" fill-opacity=".8"/><text x="265" y="38" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">4.80</text><rect x="302" y="120.0" width="50" height="80.0" fill="#34d399" fill-opacity=".8"/><text x="327" y="112" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">2.50</text><text x="296" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">guilty smell</text><path d="M54 30V200H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="66" y="26" width="12" height="12" fill="#fb8b8b"/><text x="84" y="37" font-size="15" fill="#e6edf3" text-anchor="start">naive figure</text><rect x="66" y="48" width="12" height="12" fill="#34d399"/><text x="84" y="59" font-size="15" fill="#e6edf3" text-anchor="start">same sizes only</text><path d="M62 75H80" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="84" y="80" font-size="15" fill="#a9b7c6" text-anchor="start">1 = no difference</text><text x="222" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">odds ratio of having a defect</text></svg>
```

## The real dispute has the same shape
The experiment above is no caricature. In 1999, El Emam, Benlarbi and Goel showed it in a C++ telecommunications system: before controlling for class size, the object-oriented metrics seemed to predict defects, as in earlier studies. After the control, none of the metrics analysed was still associated with them [@elemam1999, p. 1].

Khomh and colleagues reached another conclusion with 13 antipatterns in 54 releases of four Java systems. The classes involved changed more and had more defect fixes, and size alone did not explain the difference [@khomh2011, p. 1]. In the tables, though, the types vary a great deal: some are associated with defects in every release of Eclipse and in none of ArgoUML.

Lenarduzzi, Saarimäki and Taibi looked at 33 Java projects from Apache with the rules of the SonarQube tool. Clean classes changed a little less than dirty ones, by a small margin, and for defects there was no difference between the two groups [@lenarduzzi2020, p. 1].

| Study | What it compared | Size controlled? | Result |
|---|---|---|---|
| El Emam and others, 1999 | class metrics and field failures | yes | the association disappears |
| Khomh and others, 2011 | 13 antipatterns, 4 systems | yes, in a separate analysis | the association remains, and varies by type |
| Lenarduzzi and others, 2020 | 173 rules, 33 projects | changes per line | small difference in changes, none in defects |

Who is right? Each of them, within what they measured. The first studied continuous metrics in one system. The second, combinations of symptoms detected by rules. The third, an enormous list of tool rules, many of them about style. "Smell" means three things in these three works. The reading that reconciles them, which is this lesson's own, is a modest one: some signs carry information beyond size, most carry little, and a long list of warnings dilutes the ones that matter.

## Measuring people's time, not the files'
A defect is an indirect sign. Sjøberg, Yamashita, Anda, Mockus and Dybå went straight to the cost. They hired six professionals for three to four weeks. Each person did the same three tasks on two of four Java systems with the same function and different designs, and a program in the editor recorded the time spent in each of the 298 modified files [@sjoberg2013, p. 4]. None of the 12 smells was associated with more effort once file size and the number of changes were accounted for [@sjoberg2013, p. 1]. 

The table of results shows the size illusion happening in slow motion. Follow feature envy, when a method uses another class's data more than its own. The numbers are its coefficients as the model gains controls [@sjoberg2013, p. 7]:

| What the model already accounts for | Effect of feature envy | Variation explained by the model |
|---|---|---|
| person, system and round | 0.72, highly significant | 36% |
| file size as well | 0.37, significant | 42% |
| number of changes as well | 0.02, none | 58% |

Without the 12 smells, the last model stays at 58%. Size, on its own, explains 38%: more than the 12 smells together [@sjoberg2013, p. 8].

Before you conclude "then split the large files", look at the counterexample in the same paper. System C had almost the same total of lines as system D, in half as many files, and it was the one that took the fewest hours [@sjoberg2013, p. 10]. A large file costs more than a small one, and splitting does not remove the cost: it spreads it.

The result is strong and has limits that the authors themselves list: six people, of similar skill, and few rounds of maintenance, when the effect of a poor design may show only after many [@sjoberg2013, p. 11].

Three years later, a team that included Yamashita went back *to the same data* and changed the question. Instead of total time, it separated reading, editing, searching and navigating. There the smells appeared: feature envy affected searching, and groups of parameters that always travel together affected editing [@soh2016, p. 1]. In searching, the effect survived even after accounting for size and changes. In editing, the smells explained 26% of the variation and size alone 11%, but almost all of it vanished once the number of changes entered the sum [@soh2016, p. 7-8].

That last variable is the point in dispute. Sjøberg includes it as a sign of the quality of the work done [@sjoberg2013, p. 5]. Soh recalls that it is known only *after* maintenance, while the smell can be seen beforehand [@soh2016, p. 7]. There is a stronger reason, which is this lesson's reading. If confusing code forces a person to touch it several times, the number of changes is part of the *route* by which the smell becomes expensive. Accounting for it erases the effect you wanted to measure. If, on the contrary, the changes depend only on the task, accounting for it is right. The data do not decide between the two stories, and that is why two serious studies, with the same numbers, give different advice.

## When the repair pays for itself
The lesson's challenge sorts files by the product of lines and changes. To decide whether *one* of them is worth touching, a sum is missing. Let $C$ be the cost of the repair in hours, $r$ the chance that it introduces a defect, $D$ the cost of that defect and $e$ the saving at each future change. The repair pays for itself after $n$ changes when

$$ n \cdot e > C + r \cdot D $$

```python rodar
import math


def changes_to_pay_back(fix, risk, damage, saving):
    return math.ceil((fix + risk * damage) / saving)


for name, data in {
    "report (1 a year)": (16, 0.05, 40, 1.5),
    "order (22 a year)": (8, 0.05, 40, 1.5),
}.items():
    print(name, "pays back after", changes_to_pay_back(*data), "changes")
```

The numbers are invented. `report` changes once a year and needs 12 changes: twelve years. `order` changes 22 times a year and needs 7: about four months. The same sign, equally severe, calls for opposite decisions. Notice the term $r \cdot D$, which almost never enters the conversation. It is the reason [aula:seguranca] comes right after this lesson: a net of tests does not change the saving, it brings $r$ down.

# linhas
## Why counting branches counts paths
Line 13 of the lesson adds 1 for each `if`. McCabe's complexity also ends up as a sum of that kind, but it is born from a graph: each statement is a point, and each possible passage from one to another is an arrow. For a function with $n$ points and $e$ arrows, the measure is $V = e - n + 2$ [@mccabe1976, p. 308]. It is worth seeing how a count of arrows turns into a count of branches.

::: lema Counting decisions is enough
In a function with a single start and a single end, where every decision has two exits, $V = d + 1$, where $d$ is the number of decisions.
:::

::: demonstracao
Count the arrows by the point they leave from. The end has no exit. Each of the $d$ decisions has two. Each of the $n - d - 1$ remaining points has one. So $e = 2d + (n - d - 1) = n + d - 1$. Substituting, $V = (n + d - 1) - n + 2 = d + 1$.
:::

Two consequences follow. The measure cannot see nesting, because the position of the decisions has dropped out of the sum: that is what you saw in the three functions of the previous part. And it cannot see size, since one more statement adds one point and one arrow. McCabe himself stresses this independence [@mccabe1976, p. 308].

The limit of 10, repeated in tools to this day, comes from the same place. The author presents it as a value that seemed reasonable in his own work, with nothing magical about it [@mccabe1976, p. 314]. Anyone who turns it into a rule that blocks a release is using an honest guess from 1976 as if it were a measurement.

Nesting, on the other hand, has its own formula. With $k$ branches one inside another, cognitive complexity adds up to $1 + 2 + \dots + k = k(k+1)/2$. With $k$ branches in a row, it adds up to $k$. For three, 6 against 3. For six, 21 against 6. The quadratic growth is *a decision by whoever designed the metric*, and not a measured fact about people's memory.

## Two people look at the same code
The sentence "what smells to me smells to everyone" can be tested. Mäntylä and Lassenius asked people at a Finnish company to assess the smells in modules they knew. The assessments conflicted, part of the variation was explained by the profile of the assessor, and the human scores did not fully match the automatic metrics [@mantyla2006].

Palomba and colleagues showed snippets with and without smells to 34 people: 15 master's students, 9 outside professionals and 10 who had written the systems [@palomba2014, p. 1]. Complex class, a class that knows too much, long method and spaghetti code were recognised and rated as serious [@palomba2014, p. 6]. Public attributes, classes that only pass calls along and long parameter lists were, in general, not seen as a problem. In the case of the parameters, whoever wrote the system knew why there were so many and was not bothered [@palomba2014, p. 6].

This deserves a pause, because the long parameter list is the first sign in this lesson. The study does not say it is harmless. It says that those on the inside no longer feel it. The sign remains expensive for whoever arrives, which is why the lesson's sentence, "callers must memorise the order", helps more than "there are too many parameters".

Feature envy was felt by almost all the students, who could not say what it was, and correctly identified by 70% of those who knew the system [@palomba2014, p. 7]. The unused abstract class, on the other hand, bothered the students and none of the authors, who knew what it was being kept for [@palomba2014, p. 7]. Context changes the diagnosis in both directions. One example of each smell was shown per system, a small base.

Whoever measures agreement has to discount luck. If almost nothing smells, two people who answer "no" to everything agree nearly every time. Cohen's **kappa** makes that discount:

$$ \kappa = \frac{p_o - p_a}{1 - p_a} $$

where $p_o$ is the observed agreement and $p_a$ is the agreement chance would produce with the same proportions of "yes" and "no".

```python rodar
def kappa(both_yes, only_a, only_b, both_no):
    total = both_yes + only_a + only_b + both_no
    agree = (both_yes + both_no) / total
    a, b = (both_yes + only_a) / total, (both_yes + only_b) / total
    chance = a * b + (1 - a) * (1 - b)
    return agree, chance, (agree - chance) / (1 - chance)


for name, case in {
    "rare smell": (2, 5, 5, 988),
    "common smell": (400, 5, 5, 590),
}.items():
    agree, chance, k = kappa(*case)
    print(f"{name}: agree on {agree:.1%}, chance {chance:.1%}, kappa {k:.2f}")
```

Raw agreement is the same in both cases: 99%. In the first, kappa drops to 0.28, because almost all of the overlap lies in files that nobody flagged. Be wary of any tool report that shows only the percentage of agreement. That is why Paiva's dissertation, when comparing four detectors on seven projects, worked out the percentage, the version corrected for chance, and separately the agreement on presence and on absence. The average was above 90% for the percentage, the corrected value and absence. For agreement on the *presence* of the smell, the values were lower [@paiva2017]. The tools agree about what is clean. The reason they diverge shows in the thresholds: for the same smell, one of them requires access to more than two outside pieces of data, another to more than five [@paiva2017].

## A sign that no function shows on its own
The lesson's program looks at one function at a time. Some smells appear only when several are compared. One of them is the group of parameters that travels together. The detector below counts how many functions receive each trio of names.

```python rodar
import ast
from collections import Counter
from itertools import combinations

code = """
def book(room, day, start, end, name): ...
def cancel(room, day, start, end): ...
def clash(diary, day, start, end): ...
def notify(name, text): ...
def fine(day, start, end, reason): ...
"""

tally = Counter()
for function in ast.parse(code).body:
    names = sorted(a.arg for a in function.args.args)
    tally.update(combinations(names, 3))
for group, times in tally.most_common(2):
    print(times, "functions with", ", ".join(group))
```

None of the four functions has an absurd signature. Together, they say that `day`, `start` and `end` are one thing, a time slot, which has not been given a name yet. The cost is concrete: accepting bookings that run past midnight would mean touching all four. This is the kind of sign that the study by Soh and colleagues associated with the effort of *editing* [@soh2016, p. 1].

The detector has a visible blind spot. It compares names, not meanings. If one function calls `begin` what the others call `start`, it drops out of the count. Every detector is a hypothesis about the shape of the problem, and it errs where the hypothesis fails.

## Why a good detector raises so many false alarms
Take a tool that finds 95% of the real smells and errs on only 5% of the clean files. It sounds excellent.

::: teorema Precision depends on rarity
Let $\pi$ be the proportion of files with the smell, $s$ the fraction of them that the detector finds and $f$ the fraction of clean files it accuses by mistake, with $f > 0$. The proportion of correct warnings is
$$ \text{precision} = \frac{\pi s}{\pi s + (1 - \pi) f} $$
and it tends to zero as $\pi$ tends to zero, however good $s$ and $f$ may be.
:::

::: demonstracao
Among $N$ files, $\pi N$ have the smell and the detector flags $\pi s N$ of them. The clean ones number $(1 - \pi) N$ and produce $(1 - \pi) f N$ accusations. Precision is the first term over the sum of the two, and $N$ cancels. As $\pi \to 0$, the numerator goes to zero and the denominator goes to $f > 0$.
:::

```python rodar
def precision(prevalence, finds, false_alarm):
    right = prevalence * finds
    wrong = (1 - prevalence) * false_alarm
    return right / (right + wrong)


for prevalence in [1 / 3, 1 / 6, 0.05, 0.01]:
    p = precision(prevalence, finds=0.95, false_alarm=0.05)
    print(f"one real smell in every {1 / prevalence:4.0f} files: {p:.0%} of the warnings are right")
```

```svg alt="A hundred small squares. One green with a tick, five red with a cross and the rest grey" legenda="Each square is a file. The detector flags 5% of the clean ones, and there are 99 of them. False alarms win by sheer number."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">100 files, 1 with the smell</text><rect x="20" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="44" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M130 47l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="146" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="44" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="66" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M76 69l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="92" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="66" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="88" width="13" height="16" rx="2" fill="#34d399"/><path d="M148 96l4 4l6 -8" fill="none" stroke="#0f1419" stroke-width="2.5"/><rect x="164" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="88" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M346 91l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="362" y="88" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="236" y="110" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M238 113l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="254" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="110" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="38" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="56" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="74" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="92" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="110" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="128" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="146" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="164" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="182" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="200" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="218" y="132" width="13" height="16" rx="2" fill="#fb8b8b"/><path d="M220 135l9 10m0 -10l-9 10" stroke="#0f1419" stroke-width="2"/><rect x="236" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="254" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="272" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="290" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="308" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="326" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="344" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="362" y="132" width="13" height="16" rx="2" fill="#334155"/><rect x="20" y="172" width="14" height="16" fill="#34d399"/><text x="44" y="186" font-size="15" fill="#34d399" text-anchor="start">1 correct warning</text><rect x="20" y="198" width="14" height="16" fill="#fb8b8b"/><text x="44" y="212" font-size="15" fill="#fb8b8b" text-anchor="start">5 wrong warnings</text><text x="20" y="242" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">5 in every 6 warnings mislead</text></svg>
```

The theorem explains a stumble in the research. An earlier work had trained machine learning models on a set in which a third of the examples smelled, and performance looked almost perfect. Di Nucci and colleagues repeated the study with a mixture closer to reality, with several kinds of smell and one sixth of positive examples. The measure that combines precision and recall fell by up to 90% [@dinucci2018, p. 2, 4, 7]. They recall that, in real systems, one of the most studied smells appears in fewer than 1% of classes [@dinucci2018, p. 4].

Use the sum when you assess any checker, including a language model that comments on reviews. Ask for its precision *in your repository*, with your repository's rarity. The number in the advertisement was measured on another mixture.

# quebre
## Negation has several traps, and one of them hides
The lesson's new version swapped the connective when negating three conditions. The correct rule bears De Morgan's name: the negation of "A and B" is "not A or not B". The proof fits in one sentence. "A and B" fails only when at least one of the two fails, and that is what "not A or not B" says. With three conditions, apply it twice.

There are other ways to get the same negation wrong. The program compares four attempts with the correct rule over the eight combinations.

```python rodar
from itertools import product


def right(member, heavy, far):
    return not (member and not heavy and not far)


attempts = {
    "swapped the connective": lambda m, h, f: not m and h and f,
    "forgot the distance": lambda m, h, f: not m or h,
    "forgot one not": lambda m, h, f: m or h or f,
    "negated it all correctly": lambda m, h, f: not m or h or f,
}
cases = list(product([True, False], repeat=3))
for name, attempt in attempts.items():
    differs = sum(right(*c) != attempt(*c) for c in cases)
    print(f"{name:25} differs in {differs} of {len(cases)}")
```

The lesson's mistake differs in six of the eight, and any one test would have a good chance of finding it. Forgetting the distance differs in *one*. Whoever tries three or four cases by hand is quite likely to miss it. The scandalous mistake is the least dangerous, because it shows. This is the argument for comparing every combination when there are few of them.

## How many cases were enough, and why
The lesson's fix compared eight combinations and closed the case. The weight, however, can be any number. Why was testing only 2 and 5 enough? The answer is an argument you can reuse.

::: teorema Comparing by cells
Let $f$ and $g$ be two functions that use the input only through the same $k$ yes-or-no questions. If they agree on one example of each possible combination of answers, they agree on every input.
:::

::: demonstracao
Take any input $x$ and let $x'$ be the chosen example with the same answers. As $f$ depends only on the answers, $f(x) = f(x')$. For the same reason, $g(x') = g(x)$. As $f(x') = g(x')$, it follows that $f(x) = g(x)$.
:::

In the two versions of the postage there are three questions: is this a member, is the weight above 2, is it far. That makes $2^3 = 8$ cells, and each pair of tests had a weight on either side. The strength of the theorem lies in the hypothesis "the same questions", and that is where the mistake tends to come in. Replace `<=` with `<` in one of the versions. Now one asks "is the weight above 2?" and the other asks "does the weight reach 2?". These are different questions, and the example has to tell them apart.

```python rodar
from itertools import product


def postage(member, weight, far):
    if member:
        if weight <= 2:
            if not far:
                return 0
    return 15


def new_postage(member, weight, far):
    return 0 if member and weight < 2 and not far else 15


def compare(weights):
    cases = product([True, False], weights, [True, False])
    return [c for c in cases if postage(*c) != new_postage(*c)]


print("weights 1 and 5:", compare([1, 5]))
print("weights 1, 2 and 3:", compare([1, 2, 3]))
```

With weights 1 and 5, the versions look the same. Weight 2, exactly on the limit, gives the swap away. The lesson was right to choose 2, and not by luck: it is the limit written in the code. Choosing inputs at the limits is the subject of [aula:seguranca].

## Fifteen times more defects, with a caveat
The number quoted most often in favour of clean code today comes from a study by Adam Tornhill and Markus Borg of 39 proprietary codebases and 30,737 files. The files with the worst score had 15 times more defects than the healthy ones, and resolving an item in them took on average 124% more development time [@tornhill2022, p. 1].

The size of the sample is impressive, and these are commercial systems, a rare thing in this literature. Now read the table with the previous part in mind. The averages are 0.25 and 3.70 defects **per file** [@tornhill2022, p. 6]. There is no division by lines. The authors show that their score relates to resolution time far more closely than a count of lines does ($-0.58$ against $0.13$) [@tornhill2022, p. 2-3], which weakens the size explanation for *time*. For *defects*, the table alone does not rule it out. In 2024, part of the same team went back to the data and spelled the caveat out: file size was not controlled for, and controlling for it would explain more of the variation [@borg2024, p. 8].

There are three more cautions, all recorded by the authors. The files with the worst score numbered 350, or 1.14% of the total [@tornhill2022, p. 5]. The direction of the cause remains open: repeated defects also spoil code [@tornhill2022, p. 8]. And when a delivery touches several files, all of them receive the same time [@tornhill2022, p. 8]. One of the authors also works for the company that sells the tool that gives the score. That invalidates nothing, and it should be said to whoever is going to decide on the strength of the number.

The 2024 study adds a shape. The relationship between score and defects is not a straight line: it falls at the start of the scale, goes flat in the middle and falls again at the top [@borg2024, p. 6]. If other data confirm it, improving a file from dreadful to middling and from middling to good bring different returns, and a system's overall average says little.

The honest way to use the study in a meeting is this: "in 39 systems, the files with the worst score concentrated more defects and more delay; part of that may be size; let us see whether it holds for ours".

## The file on the list has someone sitting next to it
Nearly every smell has an author, and often the person is still on the team. The measurement can be right and the conversation, lost. The animation studio in this scene does not exist, and the numbers were invented.

Jacira has recently become the studio's technical lead. In her second week she puts up, on the wall of the virtual room, a board with the ten worst files. In first place, `editing.py`: 640 lines and 26 changes in the year. Beside it, a column the tool fills in by itself, "most changes by": Crispim.

Crispim wrote nearly all of it over five years. He doesn't comment on the board. In the following three weeks he rejects two changes to `editing.py`, always for technical reasons. Jacira opens a third, which deletes 210 "unused" lines. He replies: "that is used".

### What each of them read on the board
To Jacira, the list was a map, and she followed what this lesson teaches: lines times changes. She wanted to show results with a number, and not with an opinion.

To Crispim, it was the first time in five years that his name had appeared on a wall. Of the 26 changes, 19 were customer requests due the same day. The file is ugly because he said yes. And he knows something about the 210 lines: 60 of them deal with frames that one customer delivers out of order, twice a year.

### Adding gets in, taking away hurts
Markus Baer and Graham Brown ran two experiments on what happens when someone feels that an idea is theirs. The person doesn't close the door on every suggestion. They **accept those that expand** what is theirs and **reject those that shrink it**. In the second study, the path ran through a sense of loss, followed by bad feeling [@baer2012]. We read the abstract. These were ideas in a laboratory, and the step to code is this lesson's inference.

The study is uncomfortable for anyone who repairs smells, because most good repairs **take away**: lines, branches, parameters. It also brings a temptation, which is to wrap the cut up as an addition. Don't. Crispim would find out at the first `git diff`, and the next conversation would cost twice as much. The honest use is another: knowing that the cut will be felt as a loss, saying that it is a cut and giving him time to show what would be lost.

And the refusal may be right. The research this lesson has already cited saw authors who knew why a parameter list was long, and saw insiders who had stopped feeling the weight. Both things live in the same person.

### Three paths
| Path | Gains | Loses |
|---|---|---|
| Jacira rewrites it alone | a week, and a clean file | the 60 lines nobody explained, and Crispim |
| Leave it as it is | peace | the next change still takes three days |
| The two of them, starting from the next real change | the reason for each branch, in writing | four weeks, and a file that still isn't pretty |

They do the third. The starting point is a request that has already come in, a new sound file format. Crispim says aloud what each block does. Of the 210 lines, 150 go, and the 60 get a name and a test. It was slower than Jacira had promised the director, and she had to tell him so. Crispim gave up being the only one who understands the file. In exchange, he stopped being called the same day by any customer, and that was agreed, not assumed.

The board changes too. The column of names goes. Another comes in: "what gets cheaper if this improves".

::: exercicio Repair the board in public
The board with names stayed up for three weeks. Write Jacira's message to the team, in up to six sentences.
:::
::: solucao
One version: "I've taken the 'most changes by' column off the board. It showed who had worked on the file, and I let it look as if it showed who had spoiled it. The choice was mine, and I've already spoken to the people who appeared there. The list stays, because we need to decide where to start: it multiplies lines by changes, and that doesn't measure quality. In `editing.py`, 19 of the 26 changes were same-day requests, and that part is for us to take up with customer service, not with the file. If you know a reason the sum can't see, write it next to the row."

**Marking, from 0 to 5.** Says what was wrong without "if anyone was offended" (1). Owns the choice, instead of blaming the tool (1). Keeps what was useful and explains what the number measures (1). Brings in the cause that lies outside the code (1). Spoke first to those who were exposed, and doesn't expose them again (1). A message that praises Crispim by name to make up for it loses a mark: he didn't ask to go back on the wall.
:::

**One step up.** A principal keeps two lists apart: the one of files that cost a lot, which is public, and the one of reasons, which is gathered in conversation. The studio's director had asked for "a picture of quality" to show the partners within a fortnight. A quick picture could only come from a tool, with names. And it was he who sold same-day delivery, 19 times. The file at the top of the list is, in good part, the record of his promises.

## Four ways to ruin a good sign
**Turning the sign into a target.** If the rule says "three parameters at most", an object called `options` appears with eleven fields. The number improves and callers still have to memorise everything.

**Splitting what was whole.** A forty-line function that reads from top to bottom can become eight functions of five lines, each called only once, with names that force you to jump around the screen. The depth falls, and the reading path grows longer.

**Adding up smells to compare systems.** Yamashita and Counsell tried using the total number of smells to assess four entire systems. The total followed size, and the comparison between systems of different sizes came out wrong. Expert judgement was more accurate, and the smells helped with something else: pointing at critical pieces that the experts had missed [@yamashita2013b, p. 1].

**Repairing without understanding.** This is the lesson's mistake, and the most expensive of the four, because it swaps a difficulty for a defect.

::: limite Almost all of this is Java
Most of the studies cited use Java, open-source projects and lists designed for classes. Python, SQL, configuration and infrastructure appear rarely. A smell such as "long method" has thresholds calibrated in another language. Treat the numbers as a direction, and measure your own.
:::

# agora
## Exercises, from the first to a qualifying one
::: exercicio Describing without judging
Rewrite this as a smell, with evidence and cost: "this function is awful, nobody understands a thing, redo it". The function has six parameters, three of them true or false, and was changed nine times in the past six months.
:::

::: solucao
"`issue` takes six parameters, three of them yes or no. In the call on line 40, I read `issue(p, True, False, True, 2, None)` and had to open the definition to find out what each value means. It changed nine times in six months, so this step keeps being repeated. Is there a reason for the three to stay together?" There is a fact that can be checked, a cost and a question. The suggested change comes after the answer.
:::

::: exercicio Same paths, different difficulty
What are McCabe's complexity and the cognitive one for five nested `if` statements and for five `if` statements in a row?
:::

::: solucao
Five decisions give $V = 6$ in both cases. The cognitive one gives $5 \cdot 6 / 2 = 15$ for the nested ones and 5 for the row.
:::

::: exercicio Warnings nobody reads
A checker finds 90% of the real cases and flags 8% of the clean files. In your repository of 2,000 files, 40 have the problem. How many warnings come out, and how many are right? Is it worth demanding zero warnings for every release?
:::

::: solucao
Right: $0.9 \times 40 = 36$. False: $0.08 \times 1960 = 156.8$, about 157. That is some 193 warnings, 19% of them right. Demanding zero warnings makes the team touch four good files for every bad one, with the risk of defects that any change brings. Better to show the warning only on the lines being changed, and to measure how many are accepted.
:::

::: exercicio When the repair does not pay
Use the condition $n e > C + rD$. The repair costs 10 hours, a defect costs 60 and each future change becomes 2 hours cheaper. Without tests, the chance of a defect is 25%. With a net of tests that takes 4 hours to build, it falls to 5%. Which route pays for itself first?
:::

::: solucao
Without the net: $10 + 0.25 \times 60 = 25$ hours, which needs more than 12.5 changes, that is, 13. With the net: $10 + 4 + 0.05 \times 60 = 17$ hours, more than 8.5, that is, 9. The net costs 4 hours and saves 12 of risk. If the chance of a defect without tests were already 8%, it would not pay for itself in this change: it would save 1.8 hours.
:::

::: exercicio Qualifying
A paper claims: "files with smell X have an odds ratio of 3 for defects, so removing X reduces defects". Point out three rival explanations and design a study that tells them apart.
:::

::: solucao
**Size:** a larger file has more smells and more defects. **Activity:** a file that changes a lot accumulates both, and the defect comes from the change. **Reverse direction:** hurried defect fixes create the smell, which then appears afterwards, not before. There is also the difficulty of the subject itself: the most confusing tax rule produces confusing code and mistakes, even when written well.

One possible design is an interrupted series with a control. Choose files from which X was removed for a reason unrelated to defects, such as adopting a formatter or replacing a library. For each one, find a match that kept X, with similar size, age and number of changes in the previous six months. Compare the defect rate *per change*, before and after, in the two groups. The difference of the differences estimates the effect of the removal. Reverse direction is ruled out because the smell existed before the window. Threats remain: the removal seldom comes alone, a recorded defect depends on whoever reports it, and the match may differ in what was not measured. Before collecting, work out how many pairs you need to see a 20% reduction, and register the analysis.
:::

## A one-month research plan
**Question.** In your project, do the checker's warnings point at the files where changes take longer?
**Method.** From the Git history, extract the size and the number of changes of each file in the first six months. Run the checker on the version at the end of that period. In the next six months, measure the days between opening and merging each change that touched the file.
**Analysis.** Split the files into size bands and, within each band, compare those with a warning to those without. Show the result by band before pooling.
**Threats.** Waiting days also measure review queues and holidays. One change touches several files and will be counted more than once.
**What would change the conclusion.** If the difference disappears within the bands, switch off the warnings that do not help. If it remains for two or three kinds, keep only those.

# lembrar
## Today's debate
**Is it worth teaching lists of smells?** In 2013, Yamashita and Moonen asked professionals recruited through a freelance marketplace what they knew about the subject. Of the 73 who answered that question, 32% had never heard of smells or antipatterns, and only 18% said they understood the concepts well and used them [@yamashita2013, p. 4]. One side concludes that training is lacking. The other replies that these people deliver software all the same.

Code review offers a fact in between. Han and colleagues examined 25,415 review comments by hand in four large projects and found 1,539 about smells: they are seldom pointed out. When they are, the most common cause is a broken project convention, and the author usually accepts the suggestion and fixes it in under a week [@han2022, p. 1, 41]. Marcelo Fechine repeated the study in his master's dissertation at UFCG, in the north-east of Brazil, with 26 people in the analysis, 18,850 comments and three projects in other languages. How rarely smells are raised was confirmed, and in about 70% of the reviews, in both studies, nobody stated the cause. Two things changed. A broken convention, the most cited cause in the original, with 26%, fell to 7%, level with lack of familiarity and with poor design. And in 82% of the cases the reviewer only pointed at the smell, without suggesting a repair, against 23% in the original [@fechine2024, p. 43-45]. What looked like a law was, in part, the custom of one community. That is what replications are for.

**Alone or in pairs?** Roberto Oliveira's doctoral thesis at PUC-Rio compared individual with collaborative identification, in companies and laboratories, with 67 people in all. Those who worked together were significantly more effective, among novices and experienced people alike [@oliveira2018]. This fits the lack of agreement you saw: if each person sees a part, the conversation adds the parts up.

**And code written by models?** Paul, Zhu and Bayley compared Java programs generated by four models with reference solutions written by people. The incidence of smells was, on average, 63% higher, and got worse in more complex tasks [@paul2025, p. 1]. These are models that have since been replaced, on tasks from textbooks and forums. The study does not say whether those smells cost anyone anything. Pointing the other way, Raimundo Moreira's master's dissertation at UFC showed pairs of snippets to seven people without saying where they came from, and in 34 of 35 choices they preferred the version refactored by a model, with warnings about too much structure [@moreira2025, p. 104-105]. Preferring it when reading is not the same as spending less when changing.

A 2026 study measured the change. Patel, Hou and colleagues took 1,377 real tasks, had an agent and a person write the same part, and asked an agent for the next alteration. Building on agent code succeeded less often in most combinations, with losses of up to 13.1 points [@patel2026, p. 1, 4-6]. The finding that matters to this lesson is another one: the difference in cyclomatic complexity, cognitive complexity and size in the starting code did **not** predict who would fail. What did were changes in how inputs and errors were handled, the size of the next edit and the difficulty of the task [@patel2026, p. 8]. It was an agent, not a person, that carried the work on. Even so, there is a warning for anyone who measures only shape: what got in the way most was a difference in *behaviour* that no structural ruler can see.

## Open problems
::: aberto Which threshold, for which project
The review by Lacerda and colleagues records the lack of consensus on numerical thresholds and treats it as a challenge [@lacerda2020, p. 21]. **Question:** do thresholds taken from the project's own distribution produce warnings that are accepted more often than fixed ones? **Method:** draw lots, team by team, for which of the two the checker uses for three months. **Data:** the proportion of warnings that lead to a change. **Threat:** accepting a warning may be obedience. **What would change the conclusion:** accepted warnings that do not make the next change cheaper.
:::

::: aberto What people understand when they understand
Muñoz Barón and colleagues show that understanding is measured by time, correct answers, ratings and signals from the body, and that nobody knows how those measures relate to each other [@munoz2020, p. 1, 5]. **Question:** which of them predicts the time taken by the next correct change? **Method:** the same people read snippets, go through the four measures and, days later, alter the code. **Threat:** whoever read it before has learnt. You need a group that only alters.
:::

::: aberto Smells that cost over years
Sjøberg's study warns that few rounds may hide the effect [@sjoberg2013, p. 11]. **Question:** does the cost appear at the fifth change, or at the twentieth? **Data:** long histories with recorded time, which almost no company publishes. **Threat:** files that go twenty changes without a repair may be the ones that did not need it.
:::

## What to take to your next review
Count the changes first: Nagappan and Ball showed, in an operating system with 44.97 million lines, that *relative* measures of change told fault-prone components apart with 89% accuracy, and that absolute measures served poorly for that [@nagappan2005, p. 1-2, 8]. Then look at the sign, compare with files of the same size and state the cost in someone's hours. If you can keep only one sentence from this lesson, keep the question: *what gets cheaper, and for whom, once this is gone?*
