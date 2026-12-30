# ideia
## The word "reason" was hiding four different ideas
The first pass said: ask who would request the change. That sentence is one reading of the principle, and it was not always the most common one. Robert Martin says he formulated the principle in the late 1990s, to gather into one sentence ideas already in circulation: Parnas's decomposition, Dijkstra's separation of concerns and Constantine's notions of cohesion and coupling, developed by DeMarco and Page-Jones [@martin2014]. The famous wording said that a module should have one, and only one, reason to change. The author himself admits that it left a question open: what counts as a reason?

The 2014 answer is the one this lesson uses. A reason is a group of people, tied together by one business function, from whom the request may come. The program answers to somebody. Defects and tidying are left out, because they are the responsibility of the programmer [@martin2014].

::: definicao Responsibility, as this lesson uses it
Let $D$ be the set of owners: groups of people who may request a change of behaviour and answer for it. For each unit of code $u$ (a line, a function, a module), $\delta(u) \subseteq D$ is the set of owners whose legitimate requests alter $u$. The unit $u$ has **one responsibility** when $\delta(u)$ has one element.
:::

The definition has two consequences that the short sentence hides. The first: responsibility is a relation between code and organisation. You will not find it by reading the code alone. The second: it depends on the size of the unit. A function may have two owners while each of its lines has only one. That is why splitting works: the cut runs between lines that already had different owners.

## What each author tells you to separate
Four founding texts seem to say the same thing. When you try them on the same code, they ask for different cuts.

| Author | Question that guides the cut | What stays together | Blind spot |
|---|---|---|---|
| Dijkstra, 1974 | Which aspect can I study on its own? | What is understood in one go | It is about thought; it does not say where the code goes |
| Parnas, 1972 | Which decision is difficult or likely to change? | Everything that knows the same decision | You have to foresee the change |
| Martin, 2014 | Who may request the change? | What serves the same group | You have to know the organisation |
| Tarr and others, 1999 | How many concerns cross here? | It depends on the chosen dimension | It asks for tools hardly anyone uses |

**Dijkstra** writes about attention. To him, separating concerns means looking at one aspect at a time, knowing that the others exist and are irrelevant at that moment. He warns that the separation may not be perfectly possible, and still regards it as the only technique he knows for putting thoughts in order [@dijkstra1974]. The text does not promise that each aspect will get a file.

**Parnas** writes about decisions. Rather than cutting the program along the steps of the processing, he proposes listing the decisions that are difficult or likely to change and giving each one a module that hides it [@parnas1972]. The lesson [aula:ocultar] covers this. The point to keep here: a decision may change without anyone outside asking. Replacing the internal format of a list is a legitimate change for Parnas, and it has no owner in Martin's sense.

**Tarr, Ossher, Harrison and Sutton** attack what the others assume. Languages offer a single way of decomposing at a time, and the concerns of a real system overlap along several dimensions [@tarr1999]. If you cut by owner, the audit log is scattered over every owner. If you cut by type of data, each owner is scattered over several kinds of data. The modularity literature calls this the dominant decomposition: the first dimension you choose rules, and the rest scatter [@silva2015, abstract].

```svg alt="Table with five functions and three columns. In each column the functions receive A or B, and the division differs from column to column" legenda="Read one column at a time. The same five functions divide in three ways, depending on the question. No column is wrong: each one protects against a different kind of change."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="182" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">owner</text><text x="262" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">data</text><text x="342" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">history</text><text x="12" y="62" font-size="15" fill="#e6edf3" text-anchor="start">monthly_fee</text><rect x="150" y="40" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="182" y="62" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="230" y="40" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="262" y="62" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="310" y="40" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="62" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="12" y="100" font-size="15" fill="#e6edf3" text-anchor="start">late_fee</text><rect x="150" y="78" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="182" y="100" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="230" y="78" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="262" y="100" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="310" y="78" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="100" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="12" y="138" font-size="15" fill="#e6edf3" text-anchor="start">report</text><rect x="150" y="116" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="182" y="138" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="230" y="116" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="262" y="138" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="310" y="116" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="138" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="12" y="176" font-size="15" fill="#e6edf3" text-anchor="start">receipt</text><rect x="150" y="154" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="182" y="176" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="230" y="154" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="262" y="176" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="310" y="154" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="342" y="176" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><text x="12" y="214" font-size="15" fill="#e6edf3" text-anchor="start">invitation</text><rect x="150" y="192" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="182" y="214" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><rect x="230" y="192" width="64" height="32" rx="6" fill="#14233a" stroke="#6aaeff" stroke-width="2" /><text x="262" y="214" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">A</text><rect x="310" y="192" width="64" height="32" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="342" y="214" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">B</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">A and B are the two groups in each column</text></svg>
```

## The owner is neither the programmer nor the user
Three roles get mixed up when a team applies the idea in a hurry.

- **Whoever requests** answers for the rule. The treasurer answers for the discount. That is the owner in this lesson.
- **Whoever programs** writes and maintains the code. There is research on how concentrated authorship relates to failures, with measures such as the share of changes made by the top contributor [@bird2011, p. 3]. It is a neighbouring subject that goes by the same word, *ownership*. A file can have a single author and serve three owners.
- **Whoever uses it** receives the result. Thousands of singers receive the receipt and none of them decides its wording. Different users become different owners only when somebody makes requests on their behalf.

The original example makes this clear. Martin imagines an employee class with three operations: calculate the pay, report the hours and save to the database. Each one answers to a different executive. The thought experiment is to ask who would be sacked if that rule were badly wrong, and he says in a note that the sacking is a deliberate exaggeration [@martin2014].

## The organisation already shows in the design, principle or no principle
If the reason for a change is people, the design of the code is tied to the design of the organisation. In 1968 Melvin Conway argued that organisations which design systems end up producing copies of their own communication structure [@conway1968]. He describes the relation as a mapping that preserves structure: each part of the system corresponds to a group, and each link between parts corresponds to a conversation that had to happen.

Conway and Martin look at different groups. The first is about those who design; the second, about those who request. The two maps may clash. If one team serves both the treasurer and publicity, the force Conway describes joins what Martin's principle tells you to separate. If two teams serve the same treasurer, the force separates what should stay together. This comparison is the lesson's reading, and not a claim of either text.

One piece of data gives weight to the organisational dimension. In a case study of Windows Vista, measures of the structure of the organisation behind each binary predicted failure-proneness with higher precision and recall than traditional measures such as complexity and the amount of changed code [@nagappan2008]. The measures include how many people touched the binary and how many of them have since left the company [@nagappan2008, p. 3-4]. It is one product, from one company, and the result is prediction, not cause.

# imagine
## The choir's sheet gets the conflict right and hides the cost
The analogy gets the mechanism right: two pencils on one sheet spoil each other's work with no ill will. It misleads in three places.

- **On paper, the damage shows.** The scribble is in plain sight. In code, a spoilt sum can go on looking like a correct one for months.
- **Two sheets of paper have nothing to agree on.** Two modules do: one calls the other, and the format of what passes between them becomes a commitment. The analogy shows the gain of the split and leaves out the price.
- **The choir's owners are known and stable.** In a company, departments merge, change names and swap duties. A cut that was right one year may be wrong the next without a line of code changing.

# preveja
## The silent error costs more than the `TypeError`
In the first pass, the error was loud: adding a number to a piece of text stops the program. That is the lucky case. The expensive one is when both subjects use the same type of value, and a change requested by one alters the other's number without any message.

Predict before you run. The treasurer decided to charge every lesson started as a full hour. Somebody altered `hours`, which already existed. Davi took five lessons of 50 minutes. The certificate requires four and a half hours of practice. What changes for him?

```python rodar
def hours(lessons):
    return sum(minutes for minutes in lessons) / 60


def monthly_fee(lessons):
    return round(hours(lessons) * 30)


def certificate(lessons):
    return "yes" if hours(lessons) >= 4.5 else "no"


davi = [50, 50, 50, 50, 50]
print("before:", monthly_fee(davi), certificate(davi))


def hours(lessons):
    return sum(60 for minutes in lessons) / 60


print("after: ", monthly_fee(davi), certificate(davi))
```

The fee changed, as requested. The certificate changed too, and nobody asked for that. Davi became entitled to a document without completing the hours. The program ran to the end, with the right types and no warning.

What failed was a coincidence treated as a rule. "Charged hour" and "practice hour" were the same sum on the day `hours` was written. The likeness of the code did not prove that there was a single rule. The lesson [aula:abstracao] discusses when repeating costs less; what matters here is the sign: **a helper function with two owners is more dangerous than a large function with two owners**, because the short, innocent name gives no hint that two people are in there.

## Three predictions that tend to fail
The predictions below are typical of someone who knows only the short sentence. The right-hand column says which part of the definition was forgotten. The selection is the lesson's own, with no measured frequency.

| Prediction | What happens | What was missing |
|---|---|---|
| "A function with one subject has few lines" | A 60-line payroll function may have one owner | Size does not appear in the definition |
| "I split it, so the change is now cheap" | It is cheap only for requests that fit on one side | A request that crosses both sides costs more |
| "The module's name tells you its responsibility" | `util` and `common` say nothing; `student` names the data, not the owner | The owner lives in the organisation |

# rodar
## The blocks can be computed from the requests
If you have the history, you do not need to guess the cut. Call a request the set of functions that changed together for one reason. We want to divide the functions into blocks so that no request in the history crosses two blocks. One answer is better than all the others, and it is unique.

::: definicao A division that contains the requests
Let $F$ be a finite set of functions and $R$ a family of requests, each one a non-empty subset of $F$. A partition of $F$ **contains** $R$ when every request $r \in R$ lies entirely inside one block. The **co-change graph** has the functions as points and a line between $f$ and $g$ whenever some request includes both.
:::

::: teorema The finest division that contains the requests
The connected components of the co-change graph form a partition that contains $R$. Every other partition that contains $R$ is obtained by joining blocks of it.
:::

::: demonstracao
*It contains.* Let $r$ be a request. Any two functions in $r$ have a line between them, so they are in the same component. Hence $r$ fits in one component.

*It is the finest.* Let $P$ be a partition that contains $R$, and let $f$ and $g$ be two functions in the same component. There is a path $f = h_0, h_1, \dots, h_k = g$ in which each neighbouring pair changed together in some request. Since $P$ contains that request, $h_i$ and $h_{i+1}$ are in the same block of $P$. Applying this to every step of the path, $f$ and $g$ are in the same block of $P$. So each component lies entirely inside a block of $P$, and each block of $P$ is a union of components.
:::

The theorem gives a method and also a warning. The method: link what changed together and read off the components. The warning is in the word "every". **A single request that touches all the functions leaves only one possible partition: everything together.** The program shows both sides.

```python rodar
def blocks(requests, minimum=1):
    functions = sorted({f for r in requests for f in r})
    together = {}
    for r in requests:
        for a in r:
            for b in r:
                together[a, b] = together.get((a, b), 0) + 1
    seen, output = set(), []
    for start in functions:
        if start in seen:
            continue
        block, queue = set(), [start]
        while queue:
            f = queue.pop()
            if f not in block:
                block.add(f)
                queue += [g for g in functions if together.get((f, g), 0) >= minimum]
        seen |= block
        output.append(sorted(block))
    return output


requests = [
    {"monthly_fee", "discount"},
    {"discount", "late_fee"},
    {"monthly_fee", "late_fee"},
    {"receipt", "invitation"},
    {"receipt", "invitation"},
    {"monthly_fee", "discount"},
]
print(blocks(requests))
tidy_up = {
    "monthly_fee",
    "discount",
    "late_fee",
    "receipt",
    "invitation",
}
print(blocks(requests + [tidy_up]))
print(blocks(requests + [tidy_up], minimum=2))
```

The first line separates sum and text. The second, with a tidy-up that touched all five functions, joins everything. The third demands that two functions have changed together at least twice, and the division returns. That minimum is called **support**, and almost every method that reads history depends on one.

```svg alt="Network of five functions: monthly_fee, discount and late_fee linked together; receipt and invitation linked together; three dashed yellow lines join the two blocks" legenda="Each grey line is a request that changed both functions. The blocks appear on their own. A single large change, in yellow, stitches them together and erases the division."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><rect x="4" y="34" width="186" height="146" rx="14" fill="#14233a" stroke="#6aaeff" stroke-width="2" stroke-dasharray="4 4"/><rect x="236" y="34" width="158" height="146" rx="14" fill="#2b1a2b" stroke="#f472b6" stroke-width="2" stroke-dasharray="4 4"/><path d="M80 70L34 150" stroke="#a9b7c6" stroke-width="4"/><path d="M34 150L143 150" stroke="#a9b7c6" stroke-width="4"/><path d="M80 70L143 150" stroke="#a9b7c6" stroke-width="4"/><path d="M300 70L320 150" stroke="#a9b7c6" stroke-width="4"/><path d="M143 150L300 70M80 70L300 70M143 150L320 150" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><rect x="26.799999999999997" y="55" width="106.4" height="30" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2" /><text x="80" y="75.5" font-size="15" fill="#e6edf3" text-anchor="middle">monthly_fee</text><rect x="8.0" y="135" width="81.2" height="30" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2" /><text x="48.6" y="155.5" font-size="15" fill="#e6edf3" text-anchor="middle">discount</text><rect x="102.4" y="135" width="81.2" height="30" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2" /><text x="143" y="155.5" font-size="15" fill="#e6edf3" text-anchor="middle">late_fee</text><rect x="263.6" y="55" width="72.80000000000001" height="30" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2" /><text x="300" y="75.5" font-size="15" fill="#e6edf3" text-anchor="middle">receipt</text><rect x="271.0" y="135" width="98.0" height="30" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2" /><text x="320" y="155.5" font-size="15" fill="#e6edf3" text-anchor="middle">invitation</text><text x="94" y="24" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">block of the sum</text><text x="315" y="24" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">block of the text</text><path d="M24 208H64" stroke="#a9b7c6" stroke-width="4"/><text x="74" y="213" font-size="15" fill="#e6edf3" text-anchor="start">the year's requests</text><path d="M24 236H64" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="74" y="241" font-size="15" fill="#e6edf3" text-anchor="start">one tidy-up that touched all</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M196 125L282 81"/></circle></svg>
```

## Repeat it with a real repository
The `git` history tells you what changed. It does not tell you who asked, unless the team records it. One footer line in the message solves that: `Requested-by: treasurer`. The script below creates a small repository, records five changes and counts owners per file.

```shell rodar
mkdir choir && cd choir && git init -q
note() { echo "$2" >> "$1"; git add "$1"; git commit -q -m "$3" -m "Requested-by: $4"; }
note fee.py     "a = 1" "new discount"       treasurer
note receipt.py "b = 1" "larger lettering"   publicity
note list.py    "c = 1" "late column"        treasurer
note list.py    "c = 2" "order by voice"     conductor
note list.py    "c = 3" "chosen name"        secretary
for file in $(git ls-files); do
  owners=$(git log --format=%b -- "$file" | grep '^Requested-by' | sort -u | wc -l)
  echo "$file" $owners
done
```

`list.py` has three owners in three changes. In a project of yours, replace the creation step with the real repository. If the team does not use a footer, the ticket number in the message usually leads to the person who asked. What you get is a list of questions, and not a verdict: a file with many owners may be a legitimate assembly point, as we shall see further on.

## A cost model says when splitting loses
Splitting has a price, and it can be written down. Suppose there are two subjects. Of every hundred requests, a fraction $q$ changes both at once. Each request pays for three things: $e$ to open and understand a place, $v$ to check again a subject that was in the place you touched, and $c$ to agree the change between two places.

- **One place:** every request opens one place and checks both subjects. Cost per request: $e + 2v$.
- **Two places:** a single-subject request pays $e + v$. A joint request pays $2e + 2v + c$.

Splitting pays off when the second average cost is lower:

$$ (1-q)(e+v) + q(2e+2v+c) < e + 2v $$

Moving the terms in $q$ to one side:

$$ q\,(e+v+c) < v \quad\Longrightarrow\quad q < \frac{v}{v+e+c} $$

The threshold can be read directly. If checking is expensive (large $v$), splitting nearly always wins, because the split saves checking. If checking is cheap, for example with good automated tests, the split needs quite independent subjects to pay for itself. If agreeing is expensive (large $c$), for example with two teams and two releases, join.

```python rodar
def costs(q, opening=1, checking=2, agreeing=1, requests=100):
    joint = q * requests
    single = requests - joint
    one = requests * (opening + 2 * checking)
    two = single * (opening + checking) + joint * (2 * opening + 2 * checking + agreeing)
    return one, two


for q in [0, 0.25, 0.5, 0.75, 1]:
    one, two = costs(q)
    print(f"{q:.0%} joint: one place {one:.0f}, two {two:.0f}")
```

With $e = 1$, $v = 2$ and $c = 1$, the threshold is $2/4 = 50\%$, and the sum confirms it: the costs tie at 500. The values are invented. What you can keep from the model is its shape: a threshold exists, it depends on three prices, and none of them is the number of lines.

```svg alt="Chart: a horizontal blue line at 500 and a dashed yellow line rising from 300 to 700; they cross at 50 per cent" legenda="Height is the cost of one hundred requests, in invented units. To the left of the green point, two places cost less. To the right, the split charges more than it returns."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M56 34V230H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 122.0H376" stroke="#6aaeff" stroke-width="4"/><path d="M56 194.0L376 50.0" stroke="#facc15" stroke-width="4" stroke-dasharray="10 5"/><path d="M216.0 122.0V230" stroke="#34d399" stroke-width="2" stroke-dasharray="4 4"/><circle cx="216.0" cy="122.0" r="7" fill="#34d399"/><text x="50" y="199.0" font-size="15" fill="#a9b7c6" text-anchor="end">300</text><text x="50" y="127.0" font-size="15" fill="#a9b7c6" text-anchor="end">500</text><text x="50" y="55.0" font-size="15" fill="#a9b7c6" text-anchor="end">700</text><text x="56" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="216.0" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="372" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="66" y="112.0" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">one place</text><text x="376" y="146.0" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">two places</text><text x="136" y="218" font-size="15" fill="#34d399" text-anchor="middle">splitting wins</text><text x="296" y="218" font-size="15" fill="#34d399" text-anchor="middle">joining wins</text><text x="220" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">share of requests that change both subjects</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M56 194.0L376 50.0"/></circle></svg>
```

::: limite What the model leaves out
It assumes that prices do not change over time, that all requests are alike and that checking is proportional to the number of subjects. It also ignores the damage of the silent error, which is the strongest argument for splitting. Use it to organise the discussion, and not to decide by it.
:::

# linhas
## The cut follows an order: decide, then present
Go back to the function `receipt_mixed`. It does two things in sequence: it decides a value and then builds a text with it. The cut fell between the two because there was a small, stable value to hand over at that point: a number. That is a general clue. A good place to cut has three properties.

1. **The lines on each side have different owners.** Without this, the split answers no request.
2. **What crosses is small and has a meaning of its own.** `130` means "what Davi owes". A parcel of eight intermediate variables means "I cut through the middle".
3. **The dependency points one way.** The text knows about the sum. The sum does not know about the text. If the two sides call each other, you have one function spread over two places.

The third property protects the side that more people use. The month-end total, the report and the receipt can depend on the sum without the sum knowing about them. Who chooses which way the arrow points is the subject of the lesson [aula:inverter].

To find each owner's lines, there is a test borrowed from research. Eaddy and colleagues needed to decide which pieces belonged to a concern and used the **prune rule**: imagine that the concern has been removed from the program; every piece that would have to go or change belongs to it [@eaddy2008, p. 502]. If publicity did not exist tomorrow, what would leave `receipt_mixed`? The line with the text. The discount would stay. The cut lies between the two.

When no point in the function has all three properties, there are two honest ways out. One is to reorganise first, without changing behaviour, until the point appears. The other is to accept that there is only one subject.

## Measuring cohesion by structure answers another question
There is a tradition of measuring cohesion by checking whether the methods of a class use the same attributes. A teaching version: link two methods when they touch the same attribute and count the pieces left apart. One piece would be a cohesive class; two or more would suggest a split. The program below does the sum for two classes and compares it with the number of owners.

```python rodar
import ast

code = """
class Student:
    def pay(self): return self.lessons * 30
    def report(self): return f"{self.name}: {self.lessons} done"

class Tariffs:
    def enrolment(self): return self.fee
    def penalty(self): return self.delay * 2
"""


def pieces(cls):
    uses = {m.name: {n.attr for n in ast.walk(m) if isinstance(n, ast.Attribute)} for m in cls.body}
    groups = []
    for name, use in uses.items():
        touching = [g for g in groups if g[1] & use]
        new = (
            {name}.union(*[g[0] for g in touching]),
            use.union(*[g[1] for g in touching]),
        )
        groups = [g for g in groups if g not in touching] + [new]
    return len(groups)


owners = {
    "Student": {"treasurer", "coordinator"},
    "Tariffs": {"treasurer"},
}
for cls in ast.parse(code).body:
    print(
        cls.name,
        "pieces:",
        pieces(cls),
        "owners:",
        len(owners[cls.name]),
    )
```

The answers come out reversed. `Student` is a single piece, because both operations use `lessons`, and it has two owners: the treasurer and the coordinator. `Tariffs` has two loose pieces and one owner. The structural measure would split the class that is fine and leave alone the one that mixes.

This does not make the measure useless. It points at code that does not talk to itself, and that is information. The example proves something more limited, and sufficient: **no measure computed from the code alone decides how many responsibilities there are**, because the definition uses a piece of data that is not in the code, the set of owners.

## Those who tried to define cohesion once and for all gave up
The distrust is not this lesson's alone. In the 1970s Yourdon and Constantine proposed a seven-point scale, from functional cohesion, where a module does one well-defined thing, to coincidental cohesion, where it gathers unrelated ones. Decades later, Counsell, Mendes and Swift examined 60 classes from three C++ systems and reached a discouraging result [@counsell2002, p. 1-6].

- The cohesion measure they tested moves together with coupling in two of the three systems. Whoever measures one is, to a large extent, measuring the other.
- Larger classes were not less cohesive. The numbers pointed the other way, and the explanation was an effect of the formula itself.
- The deeper they went, the harder it became to say what cohesion means.

The same instability shows when the measure is used to predict defects. A review of earlier work records that lack of cohesion between methods was unrelated to defects in eight student projects and related to them in an industrial study [@nagappan2008, p. 2-3]. The concept remains useful for conversation. As an automatic criterion for cutting, it does not stand on its own.

## History gets closer than a snapshot
The catalogue of code smells has a name for breaking this principle: divergent change, when a class is altered in different ways for different reasons. The opposite is shotgun surgery, in which one change forces you to touch many classes [@palomba2015, table 1]. The two faults are symmetrical. Whoever fights only the first produces the second.

Palomba and others built a detector that reads the history instead of the code. It treats each recorded change as a set of methods that changed together and looks for association rules between them. If a class has groups of methods that change a great deal among themselves and little with the other groups, it is a candidate for divergent change. It is the same idea as the components you computed from the graph, with minimum limits to discard coincidence.

Two measures control those limits. For a rule "when $A$ changes, $B$ changes too":

$$ \text{support} = \frac{n(A \cap B)}{n} \qquad \text{confidence} = \frac{n(A \cap B)}{n(A)} $$

Here $n$ is the total number of changes, $n(A)$ counts those that touched $A$, and $n(A \cap B)$, those that touched both. Support says whether the case is frequent. Confidence says whether the link is strong in one direction, and it is not symmetrical: the sum may nearly always change alone, while the receipt rarely changes without the sum.

The result on 20 open Java projects differs sharply between the two methods. For divergent change, the detector that reads the history reached 80% precision and 83% recall. The one that looks only at structure reached 11% and 13% [@palomba2015, p. 10]. The authors point out that this was expected, since the fault is historical by definition. They also state the limit: without enough history, the method sees nothing. The sample supports the caution, with only 24 cases of divergent change in the twenty systems [@palomba2015, p. 10].

## The surgery has shapes that recur
Luciana Silva, in a thesis at UFMG in Brazil, went beyond the pair "mixed or scattered". She grouped files that change together and compared the groups with the division into packages the project already had. She used two measures: how much of a package the group occupies and over how many packages it spreads. Named patterns came out of that [@silva2015, abstract and ch. 4].

| Pattern | Shape of the group | What the project's people said |
|---|---|---|
| Encapsulated | fills whole packages | usually a healthy design |
| Crosscutting | touches four or more packages and fills little of each | about half linked to anomalies |
| Octopus | a body in one package and arms in several | usually expected, and hard to encapsulate |

In the study of GitHub projects in six languages, octopus groups made up 48.33% of the total, encapsulated ones 38.35% and crosscutting ones 8.71% [@silva2015, p. 102]. Look at the third pattern. Almost half of the groups have arms outside the package, and the people consulted consider that normal. **Changing several places is not, by itself, proof of a wrong division.** The proof requires the places to have different owners, or the change to be hard to follow.

## Can a machine learn what a responsibility is?
Two recent studies try, and their limits throw light on the definition.

**Learning from finished classes.** Lefever and others trained a model on almost two million Java files. The training signal is the programmer's decision: methods of the same class count as close, and methods of different classes as distant. To test it, they mixed the methods of two or more classes and asked the model to separate them. On a scale where 1 is a perfect separation and 0 is chance, it scored 0.728 with two classes and 0.565 with a hundred. The runner-up, which compares vocabulary, scored 0.558 and 0.365 [@lefever2026, p. 9-12].

The gain shows that there is a signal of responsibility beyond the words used. The method also contains a circle, and the authors say so: it assumes that the classes it starts from already have a single subject [@lefever2026, p. 16-17]. The model learns **how people usually group things**, and not who requests the change. If the custom is to group by type of data, it learns to group by type of data.

**Asking a language model to point out the violation.** Pehlivan and others built 240 examples in four languages and tested four models on the five principles. For this principle, the best one reached 99.7 out of 100 on the F1 measure. For inverting dependencies, three of the four models gave no usable answer [@pehlivan2025, p. 3].

The 99.7 calls for care. The examples were synthetic, written to break a known principle, and the authors note that the models tend to over-detect precisely this principle, because they lean on surface signals [@pehlivan2025, p. 4]. An example file with email, database and arithmetic together looks like a violation. A one-line `hours` with two owners does not.

**Defining by the output.** Others solve the problem by changing the definition. Ardalani and others treat each output instruction of a method, a `return` or a write, as one responsibility, and gather the lines that contribute to it [@ardalani2023, p. 1-3]. That turns the cut into a computation. The price is that two outputs requested by the same person count as two, and one output disputed by two people counts as one.

# quebre
## The evidence in favour is real and smaller than the fame
The principle is taught as a rule. Research on it is limited, and it pays to look at what each study measured.

**Perception.** Cabral and others restructured industrial machine-learning code along the five SOLID principles and compared how people read it with how they read the original. One hundred data scientists took part, in three rounds: at the University of Bari, at PUC-Rio and at Serpro, a Brazilian public IT company. Taken together, the restructured code was judged more understandable [@cabral2024].

Read the method before quoting the result. The answers were marks from 1 to 5 for perceived difficulty and for statements such as whether responsibilities were clearly distributed. The significance level was 0.1, less demanding than the usual 0.05. On the general question about understanding the code for this lesson's principle, the difference was not significant in Bari or at PUC-Rio; it was at Serpro and in the three rounds combined [@cabral2024, p. 7-10]. The study shows that people **found** the code clearer. It does not measure whether they modified it faster or with fewer defects.

**Defects.** Eaddy and others looked at the opposite problem: concerns scattered over many modules. In three Java programs, the more scattered a concern, the more defects were associated with it, with a moderate to strong correlation.

Size gets in the way of the reading, and the authors faced the problem. In two of the three programs, the size of the concern explains most of the variation in defects, and scattering adds little. In the third, the largest, the scattering measures explained 92.8% of the variation, and size did not even enter the final model [@eaddy2008, p. 507-509]. From this they draw a warning seldom found in books: a refactoring that reduces scattering and increases the code may **increase** defects [@eaddy2008, p. 508].

**Prevalence.** Walker, Rawal and Sillito went to check whether the problem shows up in practice. They examined more than 200,000 Mozilla patches, linked to more than 90,000 issues, over a decade. In 90% of them there was little or no evidence of scattering [@walker2012].

**Effort.** Sjøberg and others hired six professionals to maintain four equivalent Java systems, for three to four weeks each, and measured the time per file. None of the 12 code smells studied was associated with more effort once file size and the number of changes were accounted for. The authors conclude that reducing the size of the code and limiting the number of changes may pay more than refactoring smells [@sjoberg2013].

::: debate Does scattering cause defects, or is it no problem?
Eaddy and Walker seem to contradict each other. The numbers answer different questions. The first compares concerns with one another: the more scattered ones have more defects. The second asks how many changes are scattered: few. Both can be true at once. A rare problem may be serious when it appears.

The practical consequence favours the middle ground. Look for the few places where the history shows mixing or scattering, instead of splitting everything as a precaution. A doubt about measurement also remains. In Eaddy's study, people decided which concern each piece belonged to, and the authors recall that different analysts arrive at different assignments [@eaddy2008, p. 510].
:::

## The history lies when changes arrive tangled
Every method that reads the repository assumes that a recorded change has one reason. Many have several. Someone fixes a defect, renames a variable and tidies the formatting in the same commit.

In five Java projects, Herzig and Zeller found up to 15% of bug fixes with tangled changes, and estimated that at least 16.6% of the files, on average, end up wrongly associated with bug reports [@herzig2013, p. 1]. The count is a floor: a case went in only when those classifying it had no doubt [@herzig2013, p. 3]. Herbold and others went line by line, with four people labelling each one. Only between 17% and 32% of the changes in bug-fixing commits altered the code to fix the problem. Counting production files only, the range rises to 66% to 87% [@herbold2022].

You saw the effect in the theorem of the finest division: one tidy-up joined all the blocks. Three defences help.

- Record one reason per change. It is the cheapest and works only from then on.
- Demand minimum support and discard commits that touch too many files. The price is losing rare concerns.
- Ask whoever made the request. The history raises the suspicion, and the person confirms it.

## Four ways to apply the principle and make the code worse
**Splitting by verb.** One class becomes `Validator`, `Calculator`, `Formatter` and `Saver`, and every request from the treasurer passes through all four. The cut followed the steps of the processing, the criterion that Parnas already considered almost always incorrect as a starting point [@parnas1972]. The symptom is shotgun surgery.

**Mistaking the owner for the layer.** "Screen, rule and database" separates by technology. Sometimes that coincides with different owners. When a new field requested by one person crosses all three parts, it did not coincide. The lesson [aula:camadas] covers what they protect.

**Splitting the assembly point.** Every program has a place that connects the parts: the function that calls the sum, the receipt and the sending. It changes whenever a part comes or goes, and so it seems to have every owner. Look at its content. If it only calls the parts in order, deciding no rule, each request alters an independent line. Breaking it up only moves the assembly somewhere else.

**Splitting before there are two owners.** The imagined second owner is seldom the one who turns up. With $q$ unknown, the fraction in the cost model cannot be estimated, and the split becomes a bet. A study of 222 refactoring commits in 124 Java projects on GitHub asked people why they had changed the shape of the code. The main reason was a change of requirement in progress, and much less often a code smell [@silva2016]. Whoever splits at the time of the second request already knows where to cut.

## When something goes wrong, nobody wants to be the owner
The principle asks for each piece of code to have an owner. It leaves out that owning has a cost: whoever answers for the rule also answers for the damage. That is why the question "whose function is this?" tends to meet with silence. The hotel chain, the people and the numbers in this story are fictional.

The system has a small function, `nights(booking)`. It serves **billing**, which multiplies the result by the daily rate, and **housekeeping**, the team that cleans the rooms and draws up the day's rota.

In May, Ataíde, from billing, asked for a reasonable change: anyone who leaves after 2 pm pays for one more night. Caetana altered `nights`, tested it against the invoice and released it on Friday. On Sunday, the cleaning list left out 19 rooms. As far as the system knew, they were still occupied. At 3 pm there were guests in the lobby, and Noêmia, who heads housekeeping, called in six people on their day off.

On Monday, the manager asks whose function it is. Ataíde says: "I asked for a billing rule, I didn't touch cleaning". Noêmia says: "I didn't even know that function existed". They both look at Caetana, who did exactly what the request said.

### Three honest versions of the same Sunday
Ataíde protects the revenue. Late departures were costing a lot, and the board was on his back about it. Noêmia protects the rota, and the people who work it. Six people's Sunday off was the price paid for an invoicing rule. Caetana protects the trust in her own work. She saw that `nights` was used somewhere else and assumed that "a night is a night".

Her assumption has a name in research. Deborah Dougherty studied why large firms stumble when creating products, and found what she called thought worlds: each department interprets the same product in its own way, and the house routines make the separation worse instead of curing it. Those who managed to innovate had found ways across these barriers [@dougherty1992]. We read the abstract, and its subject is new products, not a function in a program. The bridge is this lesson's: `nights` looked like one word shared by the two departments, and it was one word for each.

### One booking on the table
The argument about blame stops when Caetana writes a single booking on the board. Arrival on Friday at 3 pm, departure on Sunday at 4 pm.

| Question | Who needs the answer | Answer |
|---|---|---|
| How many nights to charge? | billing | 3 |
| How many nights did the person sleep there? | nobody had asked | 2 |
| From when can the room be cleaned? | housekeeping | Sunday, 4 pm |

Housekeeping never wanted a number of nights. It wanted a **time**, and worked it out from the number because that was what there was. The function splits into `nights_charged` and `room_free_at`, and each gets a name that tells you something.

Now comes the part that code doesn't solve. Noêmia says: "I have no time to approve programs". That is true, and an owner without time is an owner for show. There are two reasonable ways out. In the first, Ataíde approves both functions, because he already approves changes every week. It is quick, and it hands billing back the power to decide about cleaning without noticing. In the second, Noêmia answers for the rule and checks **examples**, and not code: three bookings with the expected time, one sheet per change.

They go with the second. The price is real. In the past year, one change in nine applied to both departments, such as moving the official departure time. That one will need two people to say yes, and will take longer. Noêmia now has one more thing that can go wrong with her name on it. And Ataíde has to notify a department that used not to figure in his path at all.

::: exercicio Ask whose it is
You have found a function used by two departments, and neither says it owns it. Nothing has gone wrong yet. Write the message to both heads, in up to six sentences.
:::
::: solucao
One version: "Ataíde and Noêmia, the function that counts nights is used by the invoice and by the cleaning list. Today it gives both the same answer, and a request from one changes the other's result without warning. Look at this booking: Friday at 3 pm to Sunday at 4 pm. What answer does each of you need from it? If they differ, I'll split it in two, and each department checks its own examples, some ten minutes per change. If one of you can't take on that check, I'd rather know now and look for someone else in the department."

**Marking, from 0 to 5.** Shows the risk before the damage, without looking for a culprit (1). Uses a concrete case that both people understand without reading code (2). Says how much work owning will be (1). Accepts "I can't" and asks for another name, instead of recording an owner for show (1). A message that asks "who is the owner?" and stops there scores 1 at most.
:::

**One step up.** A principal looks for functions with innocent names and two departments behind them, and takes an example to each before the next request. Whoever runs the hotels can take a look at that Monday. The manager's first question was "whose is it?", with six lost days off on the table. Asked like that, it teaches departments to own no function at all. If ownership is only remembered for handing out blame, the sensible answer is always "not mine".

## When the owners do not want the same thing
The principle assumes that two owners have separable requests. There are cases in which they compete for **the same line**. The treasurer wants the discount from four lessons; publicity promises it from three. No cut resolves that, because the conflict is about the rule, and not about the file.

In those cases the code does a different service: it shows that a decision is missing. Keeping both rules in two modules hides the quarrel and lets the program answer according to the path. The way out is to take the conflict to whoever can decide, record the decision and keep a single place.

# agora
## Exercises, from basic to qualifying level
::: exercicio One owner or two?
For each function, say how many owners there are and what you still need to know: (a) `valid_postcode(text)`; (b) `welcome_email(student)`, with the wording and the rule for who receives it; (c) `save(student)`.
::: solucao
(a) One. The rule is external and changes only if the official format changes. Checking the length and the characters are steps, and not owners. (b) Probably two: publicity decides the wording, and the secretary decides who receives it. Cut between "who receives" and "what is written". (c) It depends on the organisation. If somebody answers for storage, that is one owner. If it is an internal detail, there is no owner in Martin's sense, and Parnas's criterion serves better: hide the format.
:::
:::

::: exercicio Support and confidence
Of ten requests, six changed only the fee, two changed the fee and the receipt, and two changed only the receipt. Work out the support and the confidence of the rule in both directions. What would you do with the two modules?
::: solucao
```python rodar
def rule(history, a, b):
    with_a = [r for r in history if a in r]
    both = [r for r in with_a if b in r]
    return len(both) / len(history), len(both) / len(with_a)


history = [{"fee"}] * 6 + [{"fee", "receipt"}] * 2 + [{"receipt"}] * 2
for a, b in [("fee", "receipt"), ("receipt", "fee")]:
    support, confidence = rule(history, a, b)
    print(
        a,
        "->",
        b,
        f"support {support:.2f} confidence {confidence:.2f}",
    )
```

The support is the same, 2 in 10. The confidence differs: the fee drags the receipt along 25% of the time, and the receipt drags the fee 50% of the time. The fraction of joint requests is $q = 0.2$. With the prices of the cost model, the threshold was 50%, so keeping them apart pays off. Half of the receipt's changes still come with a change to the fee; those two requests deserve a look, to see whether the receipt is repeating one of its rules.
:::
:::

::: exercicio When tests become cheap
In the cost model, the team automates its tests and $v$ falls from 2 to 0.5, with $e = 1$ and $c = 1$. What is the new threshold? What does it say about splitting in a well-tested project?
::: solucao
$q < 0.5/(0.5+1+1) = 0.2$. Splitting pays off only if fewer than 20% of requests are joint. Cheap tests reduce one of the gains of splitting, the saving on checking. What remains are the gains the model does not count, such as two people working at the same time without getting in each other's way. The result goes against the intuition that a good project is a finely divided one.
:::
:::

::: exercicio The effect of a new request
Prove that adding a request to the history never increases the number of blocks in the finest division, and say by how much it may decrease.
::: solucao
Adding a request only adds lines to the graph. Two functions connected by a path stay connected, so no component breaks up and the number does not increase. If the new request touches functions from $k$ different components, it joins them into one, and the others stay as they were. The number falls by exactly $k-1$. If it touches functions of a single component, it falls by zero.

The consequence is uncomfortable: with no minimum support and no forgetting of the past, **the method only knows how to join**. A long history tends towards a single block. That is why those who use the technique choose a time window or give less weight to what is old.
:::
:::

::: exercicio Qualifying level: owner and history in conflict
Let $\delta(f)$ be the set of owners of $f$. Call a partition **pure** when all functions in a block have the same $\delta$. (a) Describe the coarsest pure partition. (b) Give the condition for a pure partition containing $R$ to exist. (c) Interpret the case in which it does not exist.
::: solucao
(a) The blocks are the classes of the relation "having the same $\delta$". Every pure partition is a refinement of it, because each pure block fits in one class.

(b) It exists if, and only if, in each request $r \in R$ all functions have the same $\delta$. *Forwards:* if $P$ is pure and contains $R$, each $r$ is in one block, and the block has a single $\delta$. *Backwards:* if each request has a single $\delta$, each line of the graph connects functions with the same $\delta$; by induction along the path, each component has a single $\delta$. The partition into components is pure and, by the theorem, contains $R$.

(c) Some requests change functions with different owners. Three explanations compete: the change was tangled; a function has owners nobody recorded; or there is a business rule that truly belongs to both departments. The first two are errors in the data. The third is a discovery about the organisation, and no partition removes it.
:::
:::

## A research plan that fits in a month
**Question:** in your project, do files with more owners break more often for people who did not ask for the change?

1. Choose the 30 most frequently changed files of the past year.
2. For each change, note the group that asked, from the ticket linked to it. Have someone else repeat the notes on a sample of 50 and measure the agreement.
3. For each reported defect, note who suffered and which change caused it. Count as **cross damage** the case in which the sufferer was not the requester.
4. Compare the rate of cross damage per change between files with one owner and files with several.
5. Compare again within bands of size. Sjøberg's study showed that size and number of changes explain almost all the variation in effort [@sjoberg2013]; without this control, you may be measuring size.

With 30 files, the result describes your project. It does not test the principle in general.

# lembrar
## What is still under discussion
**Is the principle a definition or a piece of advice?** The 2014 version can be challenged with a fact: show a request, from another owner, that alters the module. The version "a module should do one thing" cannot, because there is always a level at which what the module does has a single name. When you review code, prefer the claim that admits an answer: "publicity asked for this in March and the treasurer asked for that in May".

**Who is the owner when there is no organisation chart?** In open-source software, the request comes from a stranger. In a product with a machine-learning model, some of the changes come from the data, and nobody asked. Martin's example assumes a company with executives [@martin2014]. Outside it, the definition needs an adaptation that the texts read for this lesson do not provide.

::: aberto Does grouping by history really improve the structure?
Marcos de Oliveira, in a dissertation at the University of Brasília, tested the idea of reorganising systems along the groups that change together. The conclusion was that those groups have no advantage as a unit of modularity, although they reveal hidden dependencies and have conceptual cohesion [@oliveira2015]. Silva, Valente and Maia use similar groups to assess the existing modularity, and not to impose another [@silva2015].

*Question:* does dividing by the group that asks reduce cross damage more than dividing by what changes together? *Method:* in projects that record who asked, compare the two divisions on future changes that were left out of the computation. *Data:* tickets linked to changes, with the requesting group. *Threat:* a record of who asked tends to exist in better organised companies, and the organisation may be the cause of the good result.
:::

::: aberto Does the perceived gain become a measured one?
The experiment with 100 participants measured perception, with code read in a questionnaire [@cabral2024]. *Question:* does separation by owner reduce time and error in a real change? *Method:* random assignment to two versions of the same system and a sequence of requests from alternating owners, measuring time and cross defects. *Threat:* in short tasks the joined version has the advantage, because it fits in the head; the expected effect appears only over several requests.
:::

## What would change this lesson's mind
Three results would bring down parts of what was said here.

- An experiment with real changes in which separation by owner does not reduce cross damage, controlling for size. The central justification would fall.
- A purely structural measure that got the number of owners right across varied projects. The claim that the answer is not in the code would fall.
- A history in which joint requests are the majority and splitting still turns out cheaper. The cost model would be wrong about some price.

In the meantime, the working rule fits on one line. When two different groups ask for a change in the same place, cut between the lines of one and the lines of the other, with tests first. Until then, a single place serves well.
