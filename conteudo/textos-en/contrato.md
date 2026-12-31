# ideia
## The contract sits in the middle, not on one side
The first pass showed a text that a machine checks. What is missing is **who** is bound by it. The most common answer is "the producer". That is half of it.

Think of three sets of rows. What the source really sends, today and on the odd days. What the contract allows. And what each person who uses the data can handle without going wrong. The contract does its job when it sits between the other two.

::: definicao A data contract as a boundary
Let $P$ be the set of rows the producer may send, and $C_i$ the set of rows that reader $i$ handles correctly. A contract is a set $K$ of allowed rows. It is **kept** when $P \subseteq K$, and it **serves** reader $i$ when $K \subseteq C_i$.
:::

These are two promises, with two owners. $P \subseteq K$ is the producer's duty. $K \subseteq C_i$ is the user's duty: to cope with everything the contract allows, even what has never turned up. A report that breaks on the first `shift` equal to 3, allowed since day one, was not betrayed. It did not read the contract.

The other parts, such as timing, the response to a failure and the rule for changes, are in [aula:sdcontrato], with a complete case. Here we look at what a machine can check, how far it can go, and what happens to people when it starts to point.

## Where the word came from, and what changed on the way
Bertrand Meyer brought the contract inside the program in 1992. The document protects both sides: it tells the client **how much** they will receive, and the contractor **how little** is already enough [@meyer1992, p. 41]. From him also comes a rule that the data world forgot, the one about hidden clauses. If the contract is complete, nobody can demand what is not in it [@meyer1992, p. 41 and 42].

In 2006, Ian Robinson turned the arrow round. In his example, a product search service returns a field saying whether an item is in stock. The field is expensive to work out. The team asks, and nobody uses it. Even so, removing it would break everyone, because each reader validated the **whole** document [@robinson2006]. His proposal: each reader writes only what it needs, and the producer's contract is derived from the sum of those requests. He called this a consumer-driven contract.

| | Who writes first | What the contract says | What the author warns about |
|---|---|---|---|
| Meyer, 1992 | whoever offers the routine | conditions on the way in and on the way out | checking the same thing on both sides only adds complexity |
| Robinson, 2006 | whoever uses it | the sum of what readers need | the service loses its unity by meeting requests outside its purpose |
| the ODCS open standard, 3.2.0 | the producer, in a YAML file | schema, quality, team, service level | we did not find a list of risks in the text |

The last column summarises Meyer [@meyer1992, p. 41], Robinson [@robinson2006, Liabilities section] and our own reading of the standard [@odcs2026].

In this lesson's definition, the first two are the ends of the same range. Meyer looks at $P \subseteq K$. Robinson looks at $K \subseteq C_i$. What remains is to choose where, between the two, to put the contract.

## What belongs here
- [aula:sdcontrato] defends the whole case: timing, the version of the day, who decides what is not written.
- [aula:evolucao] deals with the change that has **already arrived**, seen by the receiver. [aula:confirmarorigem] is the conversation before that.
- [aula:substituir] proves the general rule for swapping one part for another. We use its version for tables.
- [aula:dbtcontrato] and [aula:schemareg] show tools. [aula:gate] chooses the response when the check fails.
- [aula:dataproduct] looks after the data sheet, the owner and the end of a data product.

# imagine
## The cake order has a line that nobody reads
The bakery's sheet gets three things right: it comes first, it binds both sides and it has a phone number. It hides two.

**The person ordering also makes a promise.** The sheet says "no nuts". If someone at the party is allergic to milk and that was not written down, the bakery kept to the order and a guest fell ill. The mistake belonged to whoever ordered. With data, this happens every time a report assumes something and does not say so: that rows arrive in order, that there will never be a zero, that shop 9 does not exist.

**There is only one cake.** A table has millions of rows, and there are promises that no single row can break. "Each order appears once" is true of any row on its own. Only the whole table can prove it false. The "Line by line" section shows that this difference decides what can be repaired and what forces you to stop.

# preveja
## "It passed the contract, so it is right"
Go back to the canteen's contract: a whole-number `id` and a whole-number `amount_pence`. Before you run it, guess how many of the five rows below it refuses.

::: experimento Five odd rows in front of the same contract
```python rodar
TYPES = {"int": int, "str": str}
contract = {"id": "int", "amount_pence": "int"}


def violations(row):
    return [c for c, t in contract.items() if not isinstance(row.get(c), TYPES[t])]


cases = {
    "negative amount": {"id": 1, "amount_pence": -1250},
    "round pounds": {"id": 2, "amount_pence": 12},
    "true value": {"id": 3, "amount_pence": True},
    "extra field": {"id": 4, "amount_pence": 900, "tax_id": "x"},
    "repeated id": {"id": 1, "amount_pence": 900},
}
for name, row in cases.items():
    print(f"{name:15} violations: {violations(row)}")
```
:::

None. The negative amount is a whole number. So are the twelve pounds of a meal, written as 12. `True` passes because, in Python, true is a kind of whole number. The tax number nobody asked for came in without comment. And the repeated `id` cannot be seen, because the function looks at one row at a time.

The empty list in the first pass means "no **written** promise was broken". The canteen's contract wrote two. Each of the five cases asks for one more line: a range, a unit in the name with a range to match, a stricter type, a rule for unknown fields and a rule about the set.

## "The tighter, the better"
Tightening a contract looks like care. Look at it through the definition. Each row taken out of $K$ helps the user, because there are fewer cases to handle. It also raises the chance that a legitimate row tomorrow will be refused.

The other extreme is as bad and quieter. A contract that allows everything is **never** broken.

::: teorema Widening removes alarms and guarantees in the same measure
If $K \subseteq K'$, every row that breaks $K'$ also breaks $K$, and every reader served by $K'$ is also served by $K$. If $K$ is the set of all possible rows, no row breaks it, and the only reader served is one that can handle anything.
:::
::: demonstracao
A row breaks $K'$ when it is outside $K'$. Since $K \subseteq K'$, it is outside $K$. If reader $i$ is served by $K'$, then $K \subseteq K' \subseteq C_i$. For the last sentence: nothing is outside the set of everything, and $K \subseteq C_i$ now requires $C_i$ to be the set of everything. $\blacksquare$
:::

Keep the consequence, because it comes back in a scene with people: **"zero violations this year" may be a contract that was kept or a contract that is empty**. The number is the same in both cases.

## "The version tells you what changed"
Three-part numbering promises a lot: major breaks, minor adds, patch repairs. Andrew Habib and colleagues checked that promise in an open project that collects events, Snowplow, which versions its schemas this way. In five changes, the number did not match what the change did [@habib2021, p. 627 and 628].

The most serious one renamed two required fields and went from 1.0.0 to 1.0.1, as if it were a touch-up. Others erred on the side of alarm: they raised the major version without breaking anything. The project team confirmed all five. A version number is the **opinion** of whoever published it, until somebody works it out. That is what we will do.

# rodar
## Between what goes out and what can be handled there is slack
A recycling sorting centre has two scales, which send weighings with the type of material. Two areas read them: payments and transport. The program deals only with the `material` field, so that it fits on the screen. It tests four contracts.

::: experimento Four contracts for the same scales
```python rodar
sends = {
    "scale A": {"PET", "glass"},
    "scale B": {"PET", "tins"},
}
handles = {
    "payments": {"PET", "glass", "tins", "paper"},
    "transport": {"PET", "glass", "tins", "paper", "oil"},
}


def status(contract):
    broken = [p for p, s in sends.items() if not s <= contract]
    without = [c for c, a in handles.items() if not contract <= a]
    return broken or "-", without or "-"


smallest = set.union(*sends.values())
largest = set.intersection(*handles.values())
for name, contract in {
    "tight": smallest,
    "roomy": largest,
    "too tight": {"PET", "glass"},
    "never breaks": largest | {"oil", "other"},
}.items():
    broken, without = status(contract)
    print(f"{name:13} broken by: {broken} | unserved: {without}")
print("room for a contract:", smallest <= largest)
```
:::

Two contracts work, and they are different. The **tight** one allows only what goes out today: PET, glass and tins. The **roomy** one allows everything both areas can handle, and includes paper, which nobody sends yet. The one that is too tight accuses scale B of sending tins. The last one accuses nobody, and it left both areas with no guarantee.

Which of the first two should you choose? The answer lies in whom you want to leave free. With the tight one, payments may change its own program and stop handling paper. With the roomy one, the scales may start sending paper without asking. **There is one piece of slack, and the contract says whose it is.** Write that choice next to the file, because a year from now nobody will remember it was a choice.

```svg alt="Three boxes, one inside the other. The inner one, what the source sends: PET, glass and tins. The middle one, dashed, the contract, which also allows paper. The outer one, what the readers can handle, which includes oil" legenda="The dashed line can sit anywhere between the other two. If the inner box pokes through the outer one, there is nowhere to draw it."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="372" height="262" rx="10" fill="#13202f" stroke="#6aaeff" stroke-width="2"/><text x="28" y="38" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">readers can handle</text><rect x="48" y="56" width="304" height="186" rx="10" fill="#2a2713" stroke="#facc15" stroke-width="2" stroke-dasharray="8 6"/><text x="62" y="80" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">the contract allows</text><rect x="92" y="98" width="216" height="96" rx="10" fill="#12281f" stroke="#34d399" stroke-width="2"/><text x="200" y="122" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">the source sends</text><text x="200" y="150" fill="#e6edf3" font-size="15" text-anchor="middle">PET, glass</text><text x="200" y="174" fill="#e6edf3" font-size="15" text-anchor="middle">tins</text><text x="200" y="222" fill="#facc15" font-size="15" text-anchor="middle">paper: slack for the source</text><text x="200" y="264" fill="#6aaeff" font-size="15" text-anchor="middle">oil: slack for the readers</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M300 160L336 200L300 216"/></circle></svg>
```

## What the one in the middle is for, with a proof
Without a contract, every pair has to be checked: this scale with that reader. With one, each side looks at a single text.

::: teorema The contract in the middle separates the two sides
Let $P_1, \dots, P_n$ be what each source sends and $C_1, \dots, C_m$ what each reader handles.

**(a)** There is a contract kept by every source and serving every reader if, and only if, every row that some source sends is handled by every reader.

**(b)** If $K$ is one of those contracts, any source may replace $P_j$ with another set inside $K$, and any reader may replace $C_i$ with another that contains $K$, at the same time and without consulting each other, and everything stays right.
:::
::: demonstracao
**(a)** Call $U$ the union of the $P_j$ and $I$ the intersection of the $C_i$. If $K$ exists, then $P_j \subseteq K \subseteq C_i$ for every pair, so $U \subseteq K \subseteq I$. Conversely, if $U \subseteq I$, then $K = U$ itself will do. So will $K = I$, and any set between the two.

**(b)** After the changes, $P'_j \subseteq K \subseteq C'_i$ still holds. So every row of $P'_j$ is in $C'_i$. The argument used only what each side promises to $K$, and nothing about the other side. $\blacksquare$
:::

Part (b) is the economic reason for the contract. It takes $n + m$ checks instead of $n \times m$. With four sources and nine readers, 13 instead of 36. And the phrase "without consulting each other" is what two teams gain: the meeting stops being compulsory for changes that fit.

Part (a) gives a diagnosis for the meeting that goes nowhere. If $U$ does not fit in $I$, there **is no** text that solves it. Some source sends something that some reader cannot handle. Either the source stops, or the reader learns, or somebody translates in between. Rewriting the YAML for the fifth time does not change that.

## The open standard, read as someone about to sign it
The Open Data Contract Standard is a format maintained in the open, at version 3.2.0 when we read it, on 30 December 2026. It solves a real problem: everyone writes the same fields with the same names. Four readings help you use it well.

**Hardly anything is required.** Among the general information, only the version of the standard, the kind of file, an identifier and the version of the contract are required [@odcs2026, Fundamentals section]. Owner, purpose, quality and timing are optional. A valid file may promise nothing.

**Rules in plain text are welcome.** There are four kinds of quality rule: text for people, a metric from a list, an SQL query and a piece written for a tool [@odcs2026, Data Quality section]. No machine checks the first kind, "the email address was verified by the system". Writing it that way is honest: the promise exists, and it is visible that the proof is missing.

**Severity exists, and the response does not.** There is a `severity` field, with no list of values, and another for business impact. In the sections we read, we did not find a field that says *what to do* when the rule fails: stop, set aside or warn. Agree on that separately. It is the subject of [aula:gate].

**One rule allows two readings.** The `mustBeBetween` operator appears in a table with the symbol ∈ and the example `[0, 100]`, which reads as "from 0 to 100, ends included". A little further down, the text declares it equivalent to "greater than" and "less than", without the ends [@odcs2026, Data Quality section]. The standard's own example asks for between 100 and 120 rows. Two tools may read the same file like this:

::: experimento The same rule, two tools in good faith
```python rodar
def by_equivalence(x, a, b):
    return a < x < b


def by_symbol(x, a, b):
    return a <= x <= b


limits = [100, 120]
for rows in (99, 100, 110, 120):
    a = "pass" if by_equivalence(rows, *limits) else "fail"
    b = "pass" if by_symbol(rows, *limits) else "fail"
    print(rows, "rows | A:", a, "| B:", b)
```
:::

With 100 rows, one fails and the other passes. This is a finding from this lesson's own reading, and a future version may correct it. Meanwhile, write "greater than or equal to" and "less than or equal to" separately. And have a test **at the edge**: that is where people disagree, with no machine involved.

# linhas
## Comparing contracts means looking for a row
The challenge in the first pass compared two versions by the name and type of their fields. Now we can say what we want to know. The new version is safe for those who relied on the old one when $K_{\text{new}} \subseteq K_{\text{old}}$: everything that becomes allowed was allowed already. If it is not safe, there is a row that proves it, allowed by the new one and forbidden by the old one. Lyes Attouche and colleagues call that row a **witness**, and show that several questions about schemas come down to finding one [@attouche2022, p. 1 of the open version].

The program works with ranges of numbers and with permission to be empty. It answers with the witness.

::: experimento The comparer that shows the row
```python rodar
def empty(field):
    return field["min"] > field["max"] and not field["null"]


def witness(new, old):
    """Row that `new` accepts and `old` refuses, or None."""
    if any(empty(c) for c in new.values()):
        return None
    base = {n: c["min"] if c["min"] <= c["max"] else None for n, c in new.items()}
    for name, v in old.items():
        n = new.get(name)
        if n is None:
            return base | {name: "(missing)"}
        if n["null"] and not v["null"]:
            return base | {name: None}
        if n["min"] <= n["max"]:
            if n["min"] < v["min"]:
                return base | {name: n["min"]}
            if n["max"] > v["max"]:
                return base | {name: n["max"]}
    return None


def field(a, b, null=False):
    return {"min": a, "max": b, "null": null}


v1 = {"weight_g": field(1, 800_000), "shift": field(1, 3)}
changes = {
    "new column": v1 | {"dock": field(1, 9)},
    "smaller range": v1 | {"weight_g": field(1, 500_000)},
    "night shift": v1 | {"shift": field(1, 4)},
    "optional weight": v1 | {"weight_g": field(1, 800_000, True)},
    "no shift": {"weight_g": field(1, 800_000)},
}
for name, new in changes.items():
    t = witness(new, v1)
    end = "compatible" if t is None else f"breaks with {t}"
    print(f"{name:15}", end)
```
:::

"Breaks with shift 4" is worth more in a review than "incompatible". The person who published the night shift reads the example and knows whom to ask. The "optional weight" case is the one that the comparer in the first pass let through: same name, same type, and now it may come empty.

The new column came out as compatible because of a hidden choice: we assumed that the old contract **accepts fields it does not know**. A closed contract, which forbids them, would give the opposite answer. Write down which one yours is. In the Snowplow case the schema was closed [@habib2021, p. 627], and that changes who breaks.

::: teorema With no rule between columns, compare column by column
Let $K = A_1 \times \dots \times A_c$ and $L = B_1 \times \dots \times B_c$ be contracts that state, for each column, the allowed values, with no rule linking two columns. Then $K \subseteq L$ if, and only if, some $A_k$ is empty or $A_k \subseteq B_k$ for every column $k$.
:::
::: demonstracao
If some $A_k$ is empty, no row satisfies $K$, and the empty set fits inside any other. If every $A_k$ is inside $B_k$, a row of $K$ has each value in $B_k$ and is in $L$.

Now the other direction. Suppose no $A_k$ is empty and that, in column $j$, some value $x$ is in $A_j$ and not in $B_j$. Pick any value of $A_k$ for each other column, which is possible because none is empty, and put $x$ in column $j$. The row is in $K$ and is not in $L$. $\blacksquare$
:::

The proof **is** the program: `base` picks a value from each column, and the loop looks for the $x$. The empty case sounds fussy and turns up in real life, when somebody writes minimum 10 and maximum 5. The contract becomes impossible to keep, and a hasty comparison declares it compatible with everything. It is right, too.

## One rule between two columns spoils the short calculation
On the scale, the tare (the weight of the empty box) cannot exceed the gross weight. That sentence links two columns, and the theorem no longer applies. The program below checks by listing every case, with values from 0 to 100.

::: experimento The text changed, and the set did not
```python rodar
def rows(rule):
    span = range(0, 101)
    return {(t, p) for t in span for p in span if rule(t, p)}


old = lambda tare, gross: tare <= gross
no_rule = lambda tare, gross: tare <= 50 and gross >= 50
extra_rule = lambda tare, gross: tare <= gross and tare < 101


def fits(new, earlier):
    extra = rows(new) - rows(earlier)
    return "fits" if not extra else f"no fit, see {min(extra)}"


print("rule gone, tighter ranges:", fits(no_rule, old))
print("same rule, different text:", fits(extra_rule, old))
print("and the other way:", fits(old, extra_rule))
print("rule gone, nothing else:", fits(lambda t, p: True, old))
```
:::

The first answer goes against a reading of the text. The rule "tare less than or equal to gross" was **deleted**, and the new contract still fits in the old one: with the tare up to 50 and the gross weight from 50 upwards, the rule stays true without being written. The second and third show two different texts for the same set. A tool that compares texts would get all three wrong.

Listing cases works for numbers up to 100. For real schemas you have to reason about the set, and that has a known price. Attouche and colleagues gather the results for JSON Schema: deciding whether **any** valid row exists is PSPACE-complete without recursion, and EXPTIME-complete with it, leaving out the rule about unique items [@attouche2022, p. 2 of the open version]. In plain words: in the worst cases, the time can grow much faster than the size of the schema. The same group measured that, on thousands of real schemas, the algorithm behaves well.

Habib's team took the practical road. Its tool answers "fits", "does not fit" or **"I do not know"**. On 300 pairs checked by hand, it got all of the 278 answers it gave right, and in 22 it said it did not know. An earlier tool, which took more risks, was wrong in 65 of the 288 cases it answered [@habib2021, p. 629]. By connecting the checker to a machine learning system and to an events system, the group found 43 real defects.

Keep the design of that answer. A comparer that says "I do not know" sends the case to a person. A comparer that guesses sends the case to production.

## There are promises that no row can break
The `violations` function receives **one row**. The repeated `id` got past it, and would get past any improved version. We can say exactly which rules fit in a function like that.

::: teorema What can be decided row by row
Consider a rule that approves or rejects tables, and that approves the empty table. There is a set $R$ of good rows such that "the table is approved if all its rows are in $R$" if, and only if, the rule has two properties: every part of an approved table is approved, and stacking two approved tables gives an approved table.
:::
::: demonstracao
If $R$ exists, a part of a table made of rows from $R$ is made of rows from $R$, and so is a stack of two.

Conversely, call $R$ the set of rows that, alone in a table, are approved. Take an approved table. Each of its rows, alone, is a part, and is therefore approved: it is in $R$. Now take a table with all its rows in $R$. It is a stack of one-row tables, all approved. By the second property, applied once per row, the table is approved. $\blacksquare$
:::

Put the rules of the open standard through that sieve.

| Rule | Is a part of a good table good? | Does stacking two good ones give a good one? | Decided row by row? |
|---|---|---|---|
| no empty value | yes | yes | yes |
| value in a list | yes | yes | yes |
| less than 1% empty | **no** | yes | no |
| no repeated `id` | yes | **no** | no |
| at least 100 rows | **no** | yes | no |
| sum equal to the other system's | **no** | **no** | no |

The third row is a surprise. A table with one empty value in a thousand rows passes. The part of it that holds only the empty row fails. And "at least 100 rows" falls before the theorem starts, because it rejects the empty table, which every row rule approves.

Three practical consequences come out of the last column. A row rule can be checked **before** the set exists, by the producer, event by event. It can be split between machines with no coordination. And, when it fails, it points at the guilty row. The others need the closed set and, when they fail, they point at nobody: if two records have the same `id`, which one is wrong? That is why the response to them cannot be the same, and [aula:gate] starts from there.

```svg alt="On the left, three rows checked one by one, and the one with shift 4 is refused. On the right, two rows with id 7, each fine on its own, joined by a bracket with a question mark" legenda="A row rule points at the row. A table rule accuses a group, and choosing who leaves is another decision."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="100" y="28" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">row rule</text><text x="300" y="28" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">table rule</text><path d="M200 14V276" stroke="#33415a" stroke-width="2"/><rect x="24" y="48" width="118" height="36" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="83" y="72" fill="#e6edf3" font-size="15" text-anchor="middle">shift 1</text><path d="M156 66l7 8 13-16" stroke="#34d399" stroke-width="4" fill="none"/><rect x="24" y="94" width="118" height="36" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="83" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">shift 4</text><path d="M156 104l16 16M172 104l-16 16" stroke="#fb8b8b" stroke-width="4"/><rect x="24" y="140" width="118" height="36" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="83" y="164" fill="#e6edf3" font-size="15" text-anchor="middle">shift 3</text><path d="M156 158l7 8 13-16" stroke="#34d399" stroke-width="4" fill="none"/><text x="100" y="216" fill="#e6edf3" font-size="15" text-anchor="middle">the culprit shows</text><text x="100" y="238" fill="#e6edf3" font-size="15" text-anchor="middle">and leaves alone</text><rect x="222" y="60" width="110" height="36" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="277" y="84" fill="#e6edf3" font-size="15" text-anchor="middle">id 7, PET</text><rect x="222" y="116" width="110" height="36" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="277" y="140" fill="#e6edf3" font-size="15" text-anchor="middle">id 7, tins</text><path d="M340 78h22v56h-22" stroke="#fb8b8b" stroke-width="4" fill="none"/><text x="378" y="112" fill="#fb8b8b" font-size="24" text-anchor="middle" font-weight="700">?</text><text x="300" y="184" fill="#e6edf3" font-size="15" text-anchor="middle">each one passes;</text><text x="300" y="206" fill="#e6edf3" font-size="15" text-anchor="middle">together, they fail</text><text x="300" y="238" fill="#fb8b8b" font-size="15" text-anchor="middle">which is wrong?</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M340 78h22v56h-22"/></circle></svg>
```

# quebre
## The one pointed at is not always the one at fault
The fix in the first pass prints "Notify: canteen". It looks as if the machine found out who went wrong. It found out **where the check failed**, and the two come apart more often than you would think.

Lukas Lazarek and colleagues measured that distance in programs. The group says that the idea of blame in contracts was born from the wish to know which part of the code handed over the wrong value, and that there had been twenty years of faith in it without evidence [@lazarek2019, p. 2]. They planted defects in small programs and followed the one blamed, strengthening its contract until the blame moved. In most cases, the trail reaches the defect. In one of the programs, for some defects, the blame came to rest on a part that had nothing to do with it [@lazarek2019, p. 20 and 22].

The pattern of that case fits the scales. We translated the paper's example into labels, and the numbers are ours.

```svg alt="A roll with four labels, three for the day and one for the night. Scale A takes three instead of two. Scale B gets the fourth, for the night, and the check fails there" legenda="The defect starts at A. The check fails at B, which used the label that was left."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">roll of labels, in order</text><rect x="56" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="87" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">1</text><text x="87" y="74" fill="#6aaeff" font-size="15" text-anchor="middle">day</text><rect x="132" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="163" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">2</text><text x="163" y="74" fill="#6aaeff" font-size="15" text-anchor="middle">day</text><rect x="208" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="239" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">3</text><text x="239" y="74" fill="#6aaeff" font-size="15" text-anchor="middle">day</text><rect x="284" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="315" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">4</text><text x="315" y="74" fill="#f472b6" font-size="15" text-anchor="middle">night</text><g fill="none" stroke-width="3"><path d="M87 84L96 136" stroke="#6aaeff"/><path d="M163 84L118 136" stroke="#6aaeff"/><path d="M239 84L140 138" stroke="#fb8b8b" stroke-dasharray="7 5"/><path d="M315 84L300 136" stroke="#f472b6"/></g><rect x="34" y="142" width="150" height="62" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="109" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">scale A</text><text x="109" y="190" fill="#fb8b8b" font-size="15" text-anchor="middle">took 3, not 2</text><rect x="224" y="142" width="150" height="62" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="299" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">scale B</text><text x="299" y="190" fill="#facc15" font-size="15" text-anchor="middle">got number 4</text><text x="109" y="236" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">the defect</text><text x="299" y="236" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">the check fails</text><text x="200" y="274" fill="#a9b7c6" font-size="15" text-anchor="middle">the contract only looks at B</text><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="2.4s" repeatCount="indefinite" path="M315 84L300 136"/></circle></svg>
```

The contract checked scale B, and the wrong label came out of it. The defect is in A, which took three labels when it should have taken two. No rule written for B moves the blame to A. The broken promise was about the **order in which a shared thing is used**, and nobody wrote it down.

These are laboratory programs, with defects planted by mutation, and the authors themselves warn that real defects may be different [@lazarek2019, p. 24]. The lesson we take is about words. The message should say "the check failed here", and not "the fault lies with".

## Five messages in six weeks
**Monday, change review.** The scales team proposes version 2 of the weighings contract. Description: "simplify types". `weight_g` goes from whole number to text. So do `material` and `shift`, and everything becomes optional. The automatic test ran the proposal against the whole year and answered in green: *no violations*.

Gumercindo, who closes the cooperatives' payments, read it and wrote: "This is not a contract. It is giving up."

He was right, and the story starts earlier. The Three Belts Centre, the people and the numbers are invented.

In March, the scale sent kilograms instead of grams for nine days. Gumercindo raised it three times, and the answer was that they would look. Two hundred and twelve people who work in sorting were paid the wrong amount one Friday. In April came the contract, and with it a robot that writes in the general channel, to 140 people:

*CONTRACT BROKEN: weighings. Responsible: scales team.*

It was the first thing that worked. Repairs began to come out the same day. In six weeks there were five messages. Eliete, who leads the scales team of four, kept all five.

| Week | What the robot saw | Where it came from |
|---|---|---|
| 1 | weight with decimal places | an update to the scale, made by the supplier |
| 2 | `shift` equal to 4 | the operations directorate opened a night shift |
| 4 | weight above the limit | Gumercindo lowered the ceiling to 500 kg and did not say so; the 620 kg bale was real |
| 5 | weight with decimal places | the same supplier, again |
| 6 | a field with a changed name | the scales team |

Five times the same name in the channel, and **one** failure that started there. On the fourth message, somebody from another area replied with a sticker. One of the four people on the team asked to leave the channel. The following week, version 2 appeared.

### The proposal is bad, and it makes sense
The theorem in the "Predict" section explains the green. A contract that allows everything is never broken, and stops serving those who use it. The scales team had found, on its own, the only repair that depended on it alone.

There is no need to assume bad faith. Eliete answers for a number she does not control: the supplier updates when it likes, operations changes shifts, the reader tightens rules. One person interviewed by Iisa Paananen, in a Finnish company that was starting to use data contracts, said almost the same thing: nobody can be responsible for what they cannot control [@paananen2025, p. 67].

And Gumercindo does not want to humiliate anyone. He spent March asking politely and watched 212 people get the wrong pay. The public channel gave him what politeness did not. Asking him to go back to private requests sounds like asking him to go back to March.

### Three ways of pointing, and the price of each
**Carry on as it is.** The repair comes out on the day. The price is version 2, or something like it, every time the team gets to choose.

**Make everything private.** The team can breathe. And nobody outside it knows that Friday's pay is at risk, which was the problem in March.

**Give the message a route.** This is the one they chose, in a forty-minute conversation, with the table of five on the desk. The message goes first to Eliete and Gumercindo, with the row that failed. After two hours without an answer, it goes to the channel, and states the **effect**, who has the next action and since when. The word "responsible" disappears. Version 2 is withdrawn. The types stay strict, and the check now also runs earlier, when the scale is updated. Any change to a rule, from either side, needs a yes from both, including the 500 kg ceiling.

The price showed up in the second week. A failure at 11 am on a Friday stayed private until 1 pm, and the pay of 37 people slipped to Monday. Gumercindo had to phone them. On the scales side, each supplier update now takes half a day of checking, and Eliete missed a delivery she had promised for June. If payments were daily, two hours of silence would be too long, and the channel should come first.

### What the research says, and how far
Michael Gill and Cameron Wylie had 185 students at a university in the United States receive criticism by video, from a supposed friend. Half were alone. Half had two silent people in the room, trained not to react. With an audience, the reported **humiliation** was greater: 3.85 against 3.37. Shame and anger did not change [@gill2026, Results section]. The effect of the audience was more than twice the effect of harsher criticism.

This sheds light on the channel with 140 people in which hardly anyone spoke: the audience does not need to laugh. And it calls for care. These are students, a staged personal criticism and an effect of medium size. The study did not measure work, data or what people did afterwards. The link to version 2 is this lesson's reading.

Visibility also has a serious defence. Showing a restaurant's grade on its door changed what the public chose, and the argument that followed is in [aula:dataproduct]. The difference that seems important to us: the grade on the door speaks about the **service**, to those who are about to use it. The robot spoke about a **team**, to those passing by.

::: exercicio Rewrite the robot
Write the two messages for the week 2 case, in which `shift` arrived as 4: the first, to Eliete and Gumercindo, and the one that goes to the channel two hours later, if nobody answers. Up to four lines each.
:::
::: solucao
**At 9 am, to the two of them.** *"The weighings check stopped 318 rows from last night: `shift` came as 4, and the contract allows 1 to 3. Example: row 88,214, 2.10 am, PET, 41,300 g. If we do not solve it by 6 pm on Thursday, these weighings will be left out of Friday's pay. Eliete, does shift 4 exist? Gumercindo, can payments handle it?"*

**At 11 am, in the channel.** *"Friday's pay: 318 weighings from the early hours have not gone in yet. Reason: a new shift that the contract did not foresee. Next action: confirm with operations whether shift 4 is official, with Eliete, since 9 am. If you know when it started, please write here."*

**Marking, from 0 to 5.** Shows the row, and not only the name of the rule (1). Says who goes without what, and when (1). Asks a question that each of the two can answer (1). In the channel, gives the next action without stating whose failure it is (1). Recognises that the contract may be behind the world (1). Anyone who writes "the scale sent an invalid shift" loses the last point: invalid for whom?
:::

**One step up.** A specialist reads version 2 before the code and asks what made giving up so cheap. Then she checks her own side: the rule she added in week 4 broke somebody too. Whoever runs both areas looks at the table of five and sees their own name on one line, the night shift. It was a directorate decision that broke the contract, and the robot charged it to a team of four. The indicator "contracts broken per team", which somebody will propose at the next meeting, would buy more version 2s.

## What ten people expected from a contract
Paananen's study deserves to be read whole, because there are few like it. Ten people, three business areas, one company. The author worked there, and she warns that this may have held complaints back and that the case does not generalise [@paananen2025, p. 85 and 86].

The voices pull in opposite directions. One person sees a gain in **forcing an owner**: somebody has to sign, and that person begins to exist [@paananen2025, p. 65]. Another fears that the sharing agreement will become paper that nobody consults, unless something goes wrong [@paananen2025, p. 60]. A third says that, when the formal request for access takes two weeks, they send the data by a less secure route [@paananen2025, p. 61]. And there is the prediction about time: in the short term it adds work, in the medium term it breaks even, in the long term it saves [@paananen2025, p. 61].

The third voice is the most useful to whoever designs this. A contract that delays delivery creates the bypass it was meant to prevent. How formal work does not gain people by being signed is in [aula:podatab].

## When not to write one
- **One reader, in the same team, released together.** A test is enough, as the first pass said.
- **Exploratory data that changes every week on purpose.** A loose contract gives false safety. Write "no guarantee, ask before using", with a date.
- **The source is outside and will not sign.** A public body or a small supplier will not read your YAML. Write the contract anyway, on your side, as an **assumption** checked on arrival, and do not call it an agreement.
- **Nobody is going to update it.** The aged contract that blocks good data is in [aula:sdcontrato]. Without one person and one hour a month, it will do that.

# agora
## The first contract, in one morning
Choose a table that another team uses to decide or to charge.

1. **Ask the readers before you open the editor.** For each one: which fields they use, which values they cannot handle, what they assume without having written it. The assumptions are the valuable part.
2. **Measure what goes out today**, by field: smallest, largest, empty values, list of values.
3. **Put the two side by side.** Where what goes out does not fit what can be handled, stop: it is not a matter of text but of conversation. Where there is slack, choose together whose it is, and write it down.
4. **Split the rules into two lists**: those decided row by row and those that need the closed table.
5. **Test the edges.** One row at each limit, one empty, one with an unknown field, one repeated.
6. **Agree on the failure message.** Whom it goes to, what it shows, how soon it moves up. Do this on a calm morning.

## Exercises, from recognition to qualifying level
::: exercicio 1. Whose failure is it?
Say whether it was $P \subseteq K$ or $K \subseteq C$ that failed. (a) The contract allows `shift` from 1 to 3; a 3 arrived for the first time, and the report stopped. (b) The contract requires `weight_g` above zero; a zero arrived. (c) The report assumes that rows come in time order, and one day they came shuffled. The contract says nothing about order.
:::
::: solucao
(a) $K \subseteq C$. The row was allowed, and the user did not handle it. (b) $P \subseteq K$. (c) $K \subseteq C$ again: the contract allows any order, by silence. If order matters, the way is to ask for it, and the source may refuse. It is Meyer's rule about hidden clauses [@meyer1992, p. 41 and 42], applied to the reader.
:::

::: exercicio 2. What can the source remove?
Three readers have said which fields they use. Work out who loses if each field goes, and say what the team can do with `operator`.
:::
::: solucao
```python rodar
uses = {
    "payments": {"weight_g", "material", "person"},
    "transport": {"weight_g", "dock"},
    "monthly target": {"weight_g", "material"},
}
contract = {"weight_g", "material", "person", "dock", "operator"}


def who_loses(field):
    return sorted(q for q, c in uses.items() if field in c)


for field in sorted(contract):
    print(f"{field:9}", ", ".join(who_loses(field)) or "nobody")
```
`operator` can go, **if** the list of readers is complete. The answer "nobody" means "nobody who declared it". Before removing it, look at the real reads, as in [aula:depreciar]. And notice something else: a field with the name of whoever operated the scale, which nobody uses, is also personal data kept without a purpose.
:::

::: exercicio 3. Row by row or whole table?
Classify with the two properties of the theorem: (a) `weight_g` greater than the tare, on the same row; (b) every `person` in the weighings exists in the register, with the register fixed; (c) at most 40 bales per person per day; (d) no bale repeated **compared with yesterday's**, with yesterday's table fixed.
:::
::: solucao
(a) Row by row. (b) Row by row: with the register standing still, each row answers for itself. If the register also changes during the load, the answer depends on the time. (c) Whole table: 30 bales in the morning and 30 in the afternoon pass separately and fail together. (d) Row by row, because the comparison is with something fixed. Repetition **inside** today's load still needs the whole table. Item (d) shows a useful trick: fixing one of the sides turns a set rule into a row rule.
:::

::: exercicio 4. When there is no witness
The contract has only ranges and lists per column. Show that a change calls for a major version exactly when a witness exists. Then give a case in which the comparer says "compatible" and a reader breaks anyway.
:::
::: solucao
Without a witness, every new row was already allowed, and no reader served by the old one stops being served: the change is minor or a patch. With a witness, there is a reader that keeps the old contract and fails on it, for example the one that handles exactly the rows of the old one. The change is major.

The case: a new column `weight_kg` in a contract that accepts unknown fields, with a reader that uses `SELECT *` and writes by position. The reader was not served by the old contract, because the contract allowed extra fields and the reader could not cope with them. The break was written from the start, on the reading side. [aula:evolucao] shows this failure running.
:::

::: exercicio 5. The slack that becomes a quarrel
The source wants the roomy contract. The reader wants the tight one. Write, in up to six lines, a criterion for deciding whose slack it is in **each field**, and apply it to the centre's `material` and `weight_g`.
:::
::: solucao
One possible criterion: the slack goes to whoever pays more for a surprise in that field, and the other side gets a warning. In `material`, a new value is a new material, operations decides weeks ahead, and payments needs a price for it. Tight contract, with changes in five working days. In `weight_g`, the ceiling exists to catch typing errors, real bales vary, and stopping a bale delays somebody. Roomy contract, up to 800 kg, with a warning above 500.

**Marking, from 0 to 5.** Decides by field, and not for the whole table (1). The criterion talks about cost, and not about who has more power (1). The two fields get different answers, with a reason (2). The side that loses the slack gets something in return (1).
:::

::: exercicio 6. Qualifying level: twelve gardens and a school meal
A fictional council buys from 12 community gardens for school meals. Facts: (1) each garden sends one spreadsheet a day; (2) four gardens have a single person, who fills it in on a phone; (3) the council wants one closed contract, and to refuse any spreadsheet that fails; (4) the nutritionist needs `food` and `kilos`, and has a list of 60 foods; (5) the payments office also needs `price` and `invoice`; (6) last month, 18% of the spreadsheets would have failed the proposed contract, and 11 of the 12 gardens would have failed at least once; (7) whoever does not deliver a spreadsheet is not paid that fortnight; (8) the head of the department wants to publish a monthly list of the gardens with the most failures.

Write the proposal on one page: the contract, who gets the slack, what is checked where, the failure message, the reply to the head of the department and what you still do not know.
:::
::: solucao
**Is there a contract?** With 18% failures, what goes out does not fit what can be handled. By the theorem of the middle, no text solves it. One of the sides has to change, or somebody has to translate. The single-person gardens are the ones least able to change. The proposal puts the translation at the council.

**Two contracts instead of one.** The garden's is small and open: food, as the garden calls it; kilos; date. The nutritionist's is strict: one of the 60 foods, kilos between 0.1 and 300. Between the two, a table of names maintained by the council: "kale", "curly kale" and "k. curly" become one. `price` and `invoice` come from the purchase order, and not from the garden, which today copies them by hand.

**Where to check.** Kilos and date, in the phone form itself, on the spot. An unknown food is not refused: it goes on a short list for a person to settle the same day. Repetition and totals, on the closed table.

**The message.** It goes to the garden, with the row and what to do: "Garden 7: by 'kael', did you mean kale? Reply 1 or 2." With no answer by 4 pm, somebody phones. Fact 7 weighs heavily: a typing failure cannot suspend the pay of someone who delivered the food. Pay against the receipt and correct it later.

**To the head of the department.** A list of the gardens with the most failures would show who has the fewest people, and the cheapest answer for them is to send less data. Propose publishing our part: how many spreadsheets we settled on the same day and the three most common causes. If they insist, show the four gardens of fact 2 on a trial list.

**What is still unknown.** Which rules account for the 18%; whether failures cluster in `price` and `invoice`; how many different names exist for the 60 foods; whether public purchasing requires any of those fields from the garden, a question for the legal team.

**Marking, from 0 to 10.** Sees that no contract is possible without changing one side (2). Separates the garden's contract from the users' contract (2). Takes away from the garden fields that another system already has (1). Tells a row rule from a table rule (1). Does not let a failure of form suspend pay without review (2). Answers the head of the department with another measure, and says why (1). Lists what is unknown (1). Whoever applies the single contract and "runs a training session" stays below 4: they trained people for a task that did not need to be theirs.
:::

## A small study that fits in one term
**Question.** After a contract starts to point at failures, does it become looser?

**Method.** Gather projects with contracts or schemas kept with their history. For each change, use a comparer to say whether the allowed set grew, shrank or moved. Compare the weeks after a failure with ordinary weeks.

**Data.** One row per change: date, direction of the change, days since the last failure, who proposed it and whether the failure message was public.

**Threats to validity.** A failure also reveals that the contract was wrong, and widening it may be the right repair. Read a sample of the widenings by hand and separate the two cases, with two people judging without seeing each other's decision. Open projects are not teams in a company.

**Why it is worth it.** We did not find, in this search, a study that measures this for data. The result would say whether the scene with the five messages is an exception.

# lembrar
## What is firm and what is a bet
**Proved here.** The contract in the middle lets both sides change without consulting each other, and it exists only when everything that goes out is handled by everyone. Widening a contract removes alarms and guarantees together. With no rule between columns, comparing contracts means comparing column by column. A rule is decided row by row when it holds for parts and for stacks.

**Measured by others.** Versions that did not tell the truth in an events project, and 43 defects found by comparing schemas. The blame assigned by contracts usually leads to the defect, but not always. A silent audience increases the humiliation of someone receiving criticism, among students.

**Reported.** What ten people in one company hoped for and feared.

**This lesson's choice.** Giving the message two hours in private, deciding the slack field by field and writing assumptions about those who will not sign. They have a price, and you may disagree for good reasons.

**What we did not find.** A study that compares teams with and without a data contract and measures the effect. Paananen herself notes that the subject has little academic research and a lot of text from companies [@paananen2025, p. 9 and 86]. Be wary of improvement percentages with no source, including in presentations by those who sell the tool.

## Debates that go on
::: debate Is checking on both sides prudence or waste?
**Waste.** Meyer is direct: checking again what the other side has already checked adds program, and more program is more room for mistakes. Each condition should have one party responsible for it [@meyer1992, p. 41 and 44].

**Prudence.** He was talking about parts of the same program. Between two teams there is a network, a file that may arrive cut short and an old version still running. The contract checked at the source saw none of that.

**Where the line falls.** Our suggestion: the producer checks the row rules **before** sending. The receiver checks what only the receiver can see, which is complete arrival, the version and the closed-table rules. The first pass says that the same function serves both sides. It does, and that does not oblige you to run it twice on the same rules.
:::

::: debate Is the contract born from the reader or from the source?
**From the reader.** Only what is used has value, and the source gains freedom to change the rest. This is Robinson's position [@robinson2006].

**From the source.** The producer knows what the data means. The same text by Robinson warns that meeting every reader's request may take away the unity of the service [@robinson2006, Liabilities section].

**What decides it.** Count the readers you know by name. With five, start with them. With five hundred, the sum of the requests is almost everything, and the source has to propose.
:::

## Open questions
::: aberto Can we prove that the source complies, without looking at the data?
Vittal Mirji showed, in a prototype, a compiler that refuses the program when the structure of the output does not match the contract's [@mirji2026]. It reaches form, and not range or meaning, and the author says that the gain in reliability in practice is left for other work. A workable investigation: take a hundred real contract failures and count how many the compiler would have seen.
:::
::: aberto Does a contract written by a language model do the job?
Harshraj Bhoite reports a tuned model that got, on average, 92% of the fields and types right in 500 tables [@bhoite2025, p. 5]. It is a report by the person who built it, with no review that we could find. And the number measures the part of the contract that is already in the data. The model sees what goes out. What each reader can handle and who gets the slack are not in the table. A useful investigation would measure how many reader assumptions the draft reveals, and not how many types it gets right.
:::
::: aberto Which rule catches what lies between two parts?
The case of the labels shows a promise about the order in which something shared is used. Lazarek and colleagues treat contracts of that kind, protocol contracts, as a research question that is still largely open [@lazarek2019, p. 23].
:::

## What would make this lesson change its advice
- If a study showed that public messages do not change how strict contracts are, the two-hour route would be red tape.
- If tools began to show the witness row and to answer "I do not know", the home-made comparer would no longer be needed.
- If your readers and the source release together, the slack needs no owner.

## Six questions for Monday
1. Which assumption in my report does the source not know about?
2. Zero violations last month: a contract that was kept or a contract that is empty? Which wrong row would it catch?
3. Whose slack is it, in each field?
4. Which of my rules can a single row break?
5. Was the last version change worked out, or was it an opinion?
6. What does the failure message say about people? Would I send it with my own name in place of theirs?
