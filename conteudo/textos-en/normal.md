# ideia
## Repetition is not the problem; being able to deduce is
The short part says that each fact should have a single place. It leaves out when two equal values are *the same fact*. Rita appears in three rows of the rota, and so does her phone. The number 1111 could appear in another row by coincidence, if two people shared a handset.

The test is to cover the value with your finger. If the rest of the table, together with a rule, forces the hidden value to be that one, it is **redundant**.

::: definicao Redundant value
In a table that obeys a set of rules, an occurrence of a value is redundant if replacing it with *any* other value breaks some rule.
:::

Köhler and Link use this idea in an example of orders where the same item from the same catalogue always has the same price: each repetition of the price is held in place by the others [@kohler2016, p. 2 of the report]. Notice that the definition speaks of rules, and not of appearance. Without a rule there is no redundancy, however much the values repeat.

## The rule has a name: functional dependency
::: definicao Functional dependency
Let $X$ and $Y$ be groups of columns of a table. The rule $X \to Y$, read "X determines Y", holds when any two rows with the same values in $X$ always have the same values in $Y$.
:::

The festival rota has two: $\text{shift} \to \text{lead}$ and $\text{lead} \to \text{phone}$. A key is the extreme case, in which $X$ determines all the other columns. Choosing the key is the subject of [aula:rel]. Here it already exists, and we look for the rules that are **not** keys.

With this, the normal forms stop being a list to memorise. Call a group of columns that determines the whole row a **superkey**, and a column that belongs to some key a **prime** column.

| form | what it asks of every non-trivial rule $X \to A$ | what it still lets through |
|---|---|---|
| second | if $X$ is only a piece of a key, $A$ is prime | a phone that depends on the lead |
| third | $X$ is a superkey, or $A$ is prime | repetition inside the keys |
| Boyce and Codd | $X$ is a superkey | repetition that does not come from a rule of this kind |

"Non-trivial" means that $A$ is not in $X$. The definitions of the third form and of Boyce and Codd's are those of Abiteboul, Hull and Vianu [@abiteboul1995, p. 251 and 257]. Boyce and Codd's is the shortest, and its one-line summary is that of this lesson: do not represent the same fact twice.

## Three kinds of damage, and nobody sees the third
Books call the damage that a redundancy allows an **anomaly**. The short part showed the update one. There are two more:
- **Insertion.** The festival creates the overnight shift and already knows that Saulo leads it. In the single table there is nowhere to write this until someone signs up.
- **Deletion.** Caio drops out. He was the only one in the afternoon. When his row is deleted, the festival forgets who leads the afternoon and what Saulo's phone is.

The update anomaly creates two truths, and someone ends up complaining. The deletion one creates silence. Farias's dissertation, defended in Campina Grande, Brazil, in 1992, has an example that hurts: a campaign deletes old donations, which were in the same table as the donors, and forgets who used to give [@farias1992, p. 1-2]. Kent, in a 1983 guide that is still current, puts the two side by side with examples about a warehouse and a department [@kent1983, sections 3.1 and 3.2].

Fagin gave this an exact form. He defined insertion and deletion anomalies in terms of two things every database can check, domain and key, and proved that a schema is free of both if, and only if, every rule in it is a consequence of domains and keys [@fagin1981]. That is the goal behind all the forms: **turn each rule into a key**, because the database enforces keys for free.

## First form is an agreement, not a law
The word *normalisation* was born in 1970 with a narrower meaning. Codd started from tables in which a cell could contain another table, such as the salary history inside a person's record, and showed how to exchange this for separate tables in which every value is atomic [@codd1970, p. 380-381].

"Atomic" depends on the user. Is a date one value, or three? An address? Today's databases store lists in a cell and know how to query them. One rule that works: a value is atomic **if no query needs a piece of it**. On the day someone asks "who has the phone 5555?", the list `1111;5555` stopped being one value.

Kent makes the same observation from another angle. First form deals with the shape of the record, and is less a piece of design advice than a definition of what may be called a relation [@kent1983, section 2].

## Neighbours it is confused with
- **Splitting a table by size.** Separating rarely used columns is a storage decision, as in [aula:oltp]. It does not remove a repeated fact.
- **Swapping text for a code.** Replacing "morning" with 1 shortens the cell. If the lead is still beside it, the redundancy is still there.
- **Cleaning data.** Normalising prevents new contradictions. Those that already exist need to be settled by someone first.

# imagine
## The board in the hall settles the copies and creates a journey
The analogy gets the essential right. With a single number, there is no way to correct by halves. And it shows the price: whoever lives on the eighth floor has to come down to read it.

It misleads in two places, and hides a third.

**In the building, reading the board is tiring. In the database, hardly ever.** Following a reference by key costs reading a few pages, as [aula:indice] shows. The part about measurements brings a case in which the separate version was four times faster.

**The slip on the door has an advantage that a copy in the database lacks.** If the lights go out in the entrance hall, the doors go on informing people. A copy is also availability. When a copy is kept for that reason, it needs a date and an owner, and it stops being an oversight.

**Who holds the key to the glass case?** When there were forty slips, any resident could correct their own. Now only the caretaker writes. Normalising changed who is in charge of the number, and the part about the hidden list deals with that.

# preveja
## "If it never contradicts itself, it's a rule"
You look at the table and see that each lead always has the same city. Is it a dependency? Data can contradict a rule. Confirm it, they cannot.

::: experimento How many rules a random table seems to have
There are six columns. Only one rule is true: column 0, the shift, determines column 1, the lead. The other four are random draws. The program lists every minimal rule that no row contradicts.
```python rodar
import random
from itertools import combinations


def holds(rows, left, right):
    seen = {}
    for r in rows:
        key = tuple(r[c] for c in left)
        before = seen.setdefault(key, r[right])
        if before != r[right]:
            return False
    return True


def minimal_rules(rows, width):
    found = []
    for right in range(width):
        lefts = []
        for size in range(1, width):
            for left in combinations(range(width), size):
                extra = any(set(a) <= set(left) for a in lefts)
                if right in left or extra:
                    continue
                if holds(rows, left, right):
                    lefts.append(left)
        found += [(left, right) for left in lefts]
    return found


def draw(count):
    rng = random.Random(4)
    out = []
    for _ in range(count):
        shift = rng.randrange(6)
        others = [rng.randrange(f) for f in (9, 7, 5, 4)]
        out.append((shift, shift % 3, *others))
    return out


print("  rows  rules the data show")
for count in (6, 25, 100, 400, 1600):
    found = minimal_rules(draw(count), 6)
    print(f"{count:>6}{len(found):>8}  shift -> lead: {((0,), 1) in found}")
```
:::

With six rows, 26 rules appear, and 25 are chance. With 400, the true one is left. So the test to run before splitting a table has two parts: look for the row that contradicts, and ask someone whether the contradicting row **could** exist.

In a real, wide table the number explodes. Papenbrock and Naumann counted the minimal dependencies of six data sets. One of them, with 27 columns and 368 rows, had 128,727. The tables of the TPC-H benchmark, joined into a single one with 52 columns, had more than 13 million [@papenbrock2017, p. 10 of the PDF]. Nobody reads that, and almost none of it is a business rule.

## "I put an `id` on everything, so it's normalised"
This is the most common mistake in systems built with tools that create an `id` on their own. Add an `id` to the rota. Now the key has a single column, and second form is met for free: there is no such thing as a piece of the key.

And Rita's phone is still in three rows. The rule $\text{lead} \to \text{phone}$ has not changed, and lead is still not a superkey. The `id` moved the violation to another page of the book, and not out of the table. Worse: the combination of volunteer and shift, which was the key, lost its protection, and Ana can sign up twice for the same shift.

## "More tables, slower"
It looks evident: splitting forces you to join. Taipalus measured it with the public data of a large film catalogue, in PostgreSQL, with seven read queries. Before you look at the table, bet on which version served more queries per second.

| version | tables | size with indexes | queries per second |
|---|---|---|---|
| first form | 8 | 27.1 GB | 96.6 |
| second form | 10 | 24.3 GB | 396.6 |
| fourth form | 13 | 26.0 GB | 393.8 |

Splitting out what depended on part of the key multiplied throughput by four [@taipalus2025, p. 10 and 13-14]. The author attributes the result to tables with fewer rows, cheaper to join than the large ones were to go through. Going further, up to fourth form, changed almost nothing and cost 7% in space.

Before you use that number in a meeting, read the conditions. There were only reads, seven queries imagined by the author and drawn with equal frequency, on one machine. The article itself says it does not seek a general result and is sceptical of generalisation [@taipalus2025, p. 15-16]. What it knocks down is the "always", in both directions.

# rodar
## Everything a rule forces fits in one loop
From the two rules of the rota follows a third that nobody wrote: shift determines phone. Which others? The question has a mechanical answer. Start with the columns you know and keep adding what the rules let you deduce, until it stops. The result is called the **closure** of the initial set and is written $X^+$.

::: experimento The closure finds the key of the rota
```python rodar
from itertools import combinations

rules = [
    ({"shift"}, {"lead"}),
    ({"lead"}, {"phone"}),
]
columns = ["volunteer", "shift", "lead", "phone"]


def closure(start, rules):
    known = set(start)
    changed = True
    while changed:
        changed = False
        for left, right in rules:
            if left <= known and not right <= known:
                known |= right
                changed = True
    return known


def keys(columns, rules):
    found = []
    for size in range(1, len(columns) + 1):
        for g in combinations(columns, size):
            extra = any(set(k) <= set(g) for k in found)
            if not extra and closure(g, rules) == set(columns):
                found.append(g)
    return found


for g in (["shift"], ["volunteer"], ["volunteer", "shift"]):
    known = closure(g, rules)
    print(" + ".join(g), "->", [c for c in columns if c in known])
print("keys:", keys(columns, rules))
```
:::

Knowing the shift, you reach the lead and the phone, and the volunteer stays outside. With both, you reach everything. The program confirms that this is the only key.

```svg alt="A chain of boxes: shift leads to lead, which leads to phone; volunteer stays outside the chain" legenda="The closure of shift lights up two boxes. Volunteer never lights up: that is why it has to be in the key. The yellow dot follows the deduction."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="200" y="26" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">what the shift lets you deduce</text><rect x="10" y="50" width="104" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62.0" y="77.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">shift</text><rect x="148" y="50" width="116" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="206.0" y="77.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">lead</text><rect x="296" y="50" width="94" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="343.0" y="77.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">phone</text><path d="M114 72H138" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M138 66l11 6-11 6z" fill="#a9b7c6"/><path d="M264 72H286" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M286 66l11 6-11 6z" fill="#a9b7c6"/><rect x="148" y="136" width="116" height="44" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="206.0" y="163.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">volunteer</text><text x="206" y="206" fill="#fb8b8b" font-size="15" text-anchor="middle">no arrow gets here</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M20 72H340"/></circle></svg>
```

## The loop never errs, in either direction
Can you trust it? Two things could go wrong: deducing too much or deducing too little.

::: teorema The closure decides implication
Let $F$ be a set of functional dependencies. The rule $X \to A$ is a consequence of $F$ if, and only if, column $A$ is in the closure $X^+$ computed by the loop.
:::
::: demonstracao
**It does not deduce too much.** Take two rows that are equal on $X$, in any table that obeys $F$. We show that they are equal on every column the loop adds. At the start there is only $X$. If they are already equal on the current set, and the rule $W \to Z$ has $W$ inside it, then they are equal on $W$ and, by the rule, on $Z$. Equality is kept at every step.

**It does not deduce too little.** Suppose $A$ is not in $X^+$. Build a table with two rows: equal on all the columns of $X^+$ and different on all the others. It obeys $F$. Indeed, if the two rows are equal on $W$, then $W$ lies inside $X^+$; since the loop stopped, $Z$ does too, and they are equal on $Z$. But this table has two rows equal on $X$ and different on $A$. So $X \to A$ is not a consequence of $F$.
:::

The two-row argument is that of Abiteboul, Hull and Vianu, who also show that the decision can be made in time proportional to the size of the rules [@abiteboul1995, p. 165-166]. Keep the two-row table. It is the cheapest counterexample there is, and it serves in any discussion about whether one rule follows from the others.

## How much a value still tells you
Between "free" and "fully deducible" there is a middle ground. If Rita's phone is in two rows, covering one of them lets the other tell. If someone has also erased the second, the first has become information again.

Arenas and Libkin turned this into a measure. Choose a value. Erase each of the others, with a chance of one half, independently. The **information content** of the value runs from zero to one: it is one when nothing that remains gives it away. They used the measure to justify Boyce and Codd's form and others [@arenas2005]. Kolahi and Libkin show that, with functional dependencies, it is the proportion of the draws in which the value is not determined [@kolahi2008, p. 12 of the manuscript].

You can work out the case of the rota. To keep the sum clean, use only the rule $\text{lead} \to \text{phone}$. The same pair of lead and phone appears in $m$ rows. The phone in the first row can be deduced when its lead survived, with chance $1/2$, and in at least one of the other $m-1$ rows both values survived, with chance $1 - (3/4)^{m-1}$. So
$$ I(m) = 1 - \frac{1}{2}\left(1 - \left(\frac{3}{4}\right)^{m-1}\right) = \frac{1}{2} + \frac{1}{2}\left(\frac{3}{4}\right)^{m-1} $$

::: experimento The formula against counting every draw
```python rodar
from itertools import product


def by_counting(times):
    cells = 2 * times - 1
    free = total = 0
    for luck in product((0, 1), repeat=cells):
        leads = luck[:times]
        copies = (0,) + luck[times:]
        deducible = leads[0] and any(leads[i] and copies[i] for i in range(1, times))
        free += not deducible
        total += 1
    return free / total


def by_formula(times):
    return 0.5 + 0.5 * 0.75 ** (times - 1)


print("  rows  counting  formula")
for times in (1, 2, 3, 4, 7):
    print(f"{times:>6}{by_counting(times):>10.3f}{by_formula(times):>9.3f}")
print(f"    40{'':>10}{by_formula(40):>9.3f}")
```
:::

The values 0.875, 0.781 and 0.711 are the same ones Kolahi and Libkin publish for this case, with two, three and four rows [@kolahi2008, p. 8 of the manuscript]. The closed formula is this lesson's own sum.

```svg alt="Bars of information content: 1 with one row, 0.88 with two, 0.78 with three, 0.71 with four and 0.50 with forty" legenda="Each repetition takes away a little of what the value tells you. In this case the fall stops at one half, on the dashed line. The dot travels down the slope."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">what one value still tells you</text><path d="M30 206H386" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="44" y="56" width="44" height="150" rx="4" fill="#34d399" opacity=".85"/><text x="66" y="78" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1.00</text><text x="66" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="112" y="75" width="44" height="131" rx="4" fill="#6aaeff" opacity=".85"/><text x="134" y="96.75" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0.88</text><text x="134" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><rect x="180" y="89" width="44" height="117" rx="4" fill="#c084fc" opacity=".85"/><text x="202" y="110.85" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0.78</text><text x="202" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">3</text><rect x="248" y="99" width="44" height="107" rx="4" fill="#f472b6" opacity=".85"/><text x="270" y="121.35000000000001" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0.71</text><text x="270" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">4</text><rect x="316" y="131" width="44" height="75" rx="4" fill="#fb8b8b" opacity=".85"/><text x="338" y="153.0" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0.50</text><text x="338" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">40</text><path d="M30 131H386" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="248" fill="#a9b7c6" font-size="15" text-anchor="middle">rows with the same fact</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M66 56L134 75L202 89L270 99L338 131"/></circle></svg>
```

The fall stops at one half because, in half of the draws, the row's own lead was erased, and then nothing gives the phone away. With several rules pointing to the same column, it keeps falling.

# linhas
## When you can split without losing
Lines 1 to 6 cut the rota into three tables, and lines 8 to 11 put it back together. What guarantees that the reassembly returns the original rota, with nothing missing and nothing extra?

::: teorema Decomposition into two parts
Let $R$ be a table with columns $X$, $Y$ and $Z$, with no repeated rows. If $X \to Y$ holds, joining the projections $R[X,Y]$ and $R[X,Z]$ on $X$ returns exactly $R$. If, by the known rules, $X$ determines neither $Y$ nor $Z$, there is a table that obeys the rules and in which the join invents rows.
:::
::: demonstracao
**Nothing is missing.** Each row $(x,y,z)$ of $R$ left $(x,y)$ in one projection and $(x,z)$ in the other, and the join brings them together.

**Nothing is extra, with the rule.** Take a row $(x,y,z)$ of the join. It came from some row $(x,y,z')$ and some row $(x,y',z)$ of $R$. Both have the same $x$, and $X \to Y$ forces $y = y'$. So $(x,y,z)$ is the second row, which is in $R$.

**Something is extra, without the rule.** If $X$ determines neither $Y$ nor $Z$, the closure $X^+$ leaves out some column of $Y$ and some column of $Z$. Use the two-row table from the previous part: equal on $X^+$, different elsewhere. It obeys the rules. Joining the projections produces the mixture that has the $Y$ of the first row and the $Z$ of the second, and that row did not exist.
:::

The first half is the basis of the whole method, and it is in Abiteboul, Hull and Vianu with the same proof [@abiteboul1995, p. 164]. The second says that it is not a lucky trick: in two parts, the shared column **has to** determine one of the sides.

::: experimento The cut that loses without deleting anything
Here the cut is by lead, which determines neither the volunteer nor the shift. No row was deleted. Look at the `existed` column.
```sql rodar
CREATE TABLE roster (
    volunteer VARCHAR, shift VARCHAR, lead VARCHAR
);
INSERT INTO roster VALUES
  ('Ana', 'morning', 'Rita'), ('Beto', 'morning', 'Rita'),
  ('Ana', 'evening', 'Rita'), ('Caio', 'afternoon', 'Saulo');
CREATE TABLE who AS
SELECT DISTINCT volunteer, lead FROM roster;
CREATE TABLE at_time AS
SELECT DISTINCT shift, lead FROM roster;
SELECT w.volunteer, t.shift, w.lead,
       EXISTS (
           SELECT 1 FROM roster AS r
           WHERE r.volunteer = w.volunteer AND r.shift = t.shift
       ) AS existed
FROM who AS w
JOIN at_time AS t ON t.lead = w.lead
ORDER BY w.volunteer, t.shift;
```
:::

Beto was put down for an evening he never signed up for. The technical name is a **lossy** decomposition, and it is confusing: the table ended up with *more* rows. What was lost was the information about which ones were true.

```svg alt="Four correct rows go into two tables cut by lead and five rows come out of the join, one of them in red" legenda="Four go in, five come out. The dashed row, Beto in the evening, was born from the join. The dot shows the path of the two halves to it."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="62" y="22" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">4 rows</text><text x="200" y="22" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">two halves</text><text x="330" y="22" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">5 rows</text><rect x="6" y="34" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="53" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="122" y="53" fill="#a9b7c6" font-size="15" text-anchor="end">morning</text><rect x="6" y="70" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="89" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="122" y="89" fill="#a9b7c6" font-size="15" text-anchor="end">evening</text><rect x="6" y="106" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="125" fill="#e6edf3" font-size="15" text-anchor="start">Beto</text><text x="122" y="125" fill="#a9b7c6" font-size="15" text-anchor="end">morning</text><rect x="6" y="142" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="161" fill="#e6edf3" font-size="15" text-anchor="start">Caio</text><text x="122" y="161" fill="#a9b7c6" font-size="15" text-anchor="end">afternoon</text><rect x="152" y="62" width="88" height="28" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="196.0" y="81.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Beto, Rita</text><rect x="152" y="122" width="88" height="28" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="196.0" y="141.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">evening, R.</text><path d="M128 120L143 84" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M142 72l11 6-11 6z" fill="#a9b7c6"/><path d="M128 84L143 128" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M142 128l11 6-11 6z" fill="#a9b7c6"/><rect x="270" y="34" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="53" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="388" y="53" fill="#a9b7c6" font-size="15" text-anchor="end">morning</text><rect x="270" y="70" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="89" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="388" y="89" fill="#a9b7c6" font-size="15" text-anchor="end">evening</text><rect x="270" y="106" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="125" fill="#e6edf3" font-size="15" text-anchor="start">Beto</text><text x="388" y="125" fill="#a9b7c6" font-size="15" text-anchor="end">morning</text><rect x="270" y="142" width="124" height="28" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="278" y="161" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">Beto</text><text x="388" y="161" fill="#fb8b8b" font-size="15" text-anchor="end" font-weight="700">evening</text><rect x="270" y="178" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="197" fill="#e6edf3" font-size="15" text-anchor="start">Caio</text><text x="388" y="197" fill="#a9b7c6" font-size="15" text-anchor="end">afternoon</text><path d="M240 76L262 150" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M240 136L262 154" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M260 150l11 6-11 6z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M152 76H240L264 154H330"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M152 136H240L264 156H330"/></circle><text x="200" y="238" fill="#fb8b8b" font-size="15" text-anchor="middle">nobody was deleted, one was invented</text></svg>
```

## From rules to tables, without guessing
In 1976, Bernstein turned the process round. Instead of splitting a large table, he builds the tables from the rules, and proves that the result is in third form and has the smallest possible number of tables [@bernstein1976]. The version that fits on a page has three steps [@abiteboul1995, p. 257-258]:
1. **Trim the rules.** Remove from the left-hand side every column that is not needed, and discard every rule that the others already force.
2. **One table per left-hand side**, with everything it determines.
3. **If no table contains a key of the whole**, add one that does.

::: experimento The lesson's three tables come out of a program
The last two rules of the rota are leftovers put there on purpose. The second case is a school where each course has a single teacher, and each teacher gives a single course per hour.
```python rodar
from itertools import combinations


def closure(start, rules):
    known = set(start)
    while True:
        new = {a for left, a in rules if left <= known}
        if new <= known:
            return known
        known |= new


def trim(rules):
    trimmed = []
    for left, a in rules:
        for c in sorted(left):
            smaller = left - {c}
            if a in closure(smaller, rules):
                left = smaller
        trimmed.append((left, a))
    for r in list(trimmed):
        rest = [x for x in trimmed if x is not r]
        if r[1] in closure(r[0], rest):
            trimmed = rest
    return trimmed


def one_key(columns, rules):
    key = set(columns)
    for c in sorted(columns):
        if closure(key - {c}, rules) == set(columns):
            key -= {c}
    return key


def tables(columns, rules):
    trimmed = trim(rules)
    groups = {}
    for left, a in trimmed:
        groups.setdefault(tuple(sorted(left)), set(left)).add(a)
    out = list(groups.values())
    everything = set(columns)
    if not any(closure(t, trimmed) == everything for t in out):
        out.append(one_key(columns, trimmed))
    return [sorted(t) for t in out if not any(t < other for other in out)]


F = frozenset
rota = [
    (F({"shift"}), "lead"),
    (F({"lead"}), "phone"),
    (F({"shift"}), "phone"),
    (F({"shift", "volunteer"}), "lead"),
]
for t in tables({"volunteer", "shift", "lead", "phone"}, rota):
    print("rota:", t)
lessons = [(F({"teacher", "hour"}), "course"), (F({"course"}), "teacher")]
for t in tables({"teacher", "hour", "course"}, lessons):
    print("lessons: ", t)
```
:::

The rota became the three tables the lesson made by hand. Step 3 created the one for signups: no rule mentions the volunteer, and without it the signups would be lost. We tested the program with 4 thousand random sets of rules, from three to five columns. In all of them, the tables preserved the rules, rebuilt the original and were in third form.

::: teorema Each table from step 2 is in third form
Let $X \to A$ be a rule that has been trimmed, and $T$ the table with the columns of $X$ and $A$. Then $T$ is in third form.
:::
::: demonstracao
Take any non-trivial rule $Y \to B$ that holds in $T$. We need to show that $Y$ is a superkey of $T$ or that $B$ is prime.

If $B = A$, then $Y$ lies inside $X$, because $A$ is not in $Y$. Since $X \to A$ is trimmed, no smaller piece of $X$ determines $A$. So $Y = X$, which determines the whole of $T$.

If $B$ is in $X$, we show that $X$ is a key of $T$, and therefore $B$ is prime. $X$ determines $T$. If a smaller piece $X'$ also determined $T$, it would determine $A$, which the first observation forbids.
:::

## There is a case in which no cut will do
The program's second example returned the whole table. It is in third form, because teacher is part of the key (teacher, hour). And it still repeats: if the guitar course has three time slots, Iara appears three times beside it. The rule $\text{course} \to \text{teacher}$ does not start from a superkey, so Boyce and Codd's form is missing.

::: teorema Sometimes you have to choose
With the rules $\{\text{teacher}, \text{hour}\} \to \text{course}$ and $\text{course} \to \text{teacher}$, no division into tables in Boyce and Codd's form keeps both rules inside the tables.
:::
::: demonstracao
The three-column table will not do: $\text{course} \to \text{teacher}$ holds in it, and course does not determine the hour. Any other division has only tables of up to two columns. See what each pair can check on its own. In (course, teacher), $\text{course} \to \text{teacher}$ holds. In (teacher, hour), the closure of each column is the column itself, and no rule holds. In (course, hour), the closure of course is course and teacher, which does not include hour, and there is no rule either. Of the local rules, only $\text{course} \to \text{teacher}$ is left. With it, the closure of (teacher, hour) does not contain course, so the other rule was lost.
:::

It is a classic example, in the version by Abiteboul, Hull and Vianu [@abiteboul1995, p. 256-257]. Losing the rule means this: the database would accept Iara being booked for two courses at the same hour, and only a query joining the tables would find out.

What does it cost to stay in third form, then? Kolahi and Libkin answered with the measure from the previous part. Every table can be divided, without losing rules, so that each value keeps at least half of its information. And no form that preserves rules can promise more than that [@kolahi2008, p. 17 of the manuscript]. Third form pays the lowest possible price.

Read the small print of that result. It holds for the **good** third form, the one that comes out of the synthesis algorithm. An arbitrary table that happens to be in third form can repeat much more [@kolahi2008, p. 4 and 21 of the manuscript].

## Two independent facts in the same row
Ana can look after sound, lights and the door. Ana speaks Libras, Brazilian sign language, and Spanish. A table stores (person, task, language). No column determines another, the key is the whole row, and Boyce and Codd's form is met. Even so, something is wrong:

```sql rodar
CREATE TABLE knows (person VARCHAR, task VARCHAR, lang VARCHAR);
INSERT INTO knows
SELECT 'Ana', t.task, l.lang
FROM (VALUES ('sound'), ('lights'), ('door')) AS t(task),
     (VALUES ('Libras'), ('Spanish')) AS l(lang);
SELECT count(*) AS row_count,
       count(DISTINCT task) + count(DISTINCT lang) AS facts
FROM knows;
DELETE FROM knows WHERE task = 'lights' AND lang = 'Libras';
SELECT task, list(lang ORDER BY lang) AS langs
FROM knows
GROUP BY task
ORDER BY task;
```

Six rows for five facts. And, after one deletion, the table states something meaningless: Ana speaks Libras, except when she looks after the lights.

```svg alt="On the left, a grid of three tasks by two languages with one empty cell; on the right, two separate lists of three and two items" legenda="The grid needs every combination to tell the truth. An empty cell becomes a false statement. The two lists say the same with five items."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="112" y="22" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">one table: 6 rows</text><text x="318" y="22" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">two: 3 + 2</text><text x="108" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">Libras</text><text x="182" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">Spanish</text><text x="66" y="84" fill="#e6edf3" font-size="15" text-anchor="end">sound</text><rect x="76" y="60" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="108.0" y="83.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="150" y="60" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182.0" y="83.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="66" y="130" fill="#e6edf3" font-size="15" text-anchor="end">lights</text><rect x="76" y="106" width="64" height="36" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="108.0" y="129.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="150" y="106" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182.0" y="129.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="66" y="176" fill="#e6edf3" font-size="15" text-anchor="end">door</text><rect x="76" y="152" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="108.0" y="175.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="150" y="152" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182.0" y="175.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="232" y="40" width="78" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="271.0" y="60.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">sound</text><rect x="232" y="78" width="78" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="271.0" y="98.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">lights</text><rect x="232" y="116" width="78" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="271.0" y="136.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">door</text><rect x="314" y="40" width="80" height="30" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="354.0" y="60.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Libras</text><rect x="314" y="78" width="80" height="30" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="354.0" y="98.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Spanish</text><path d="M226 30V190" fill="none" stroke="#33445a" stroke-width="2"/><text x="112" y="222" fill="#fb8b8b" font-size="15" text-anchor="middle">not Libras when on lights?</text><text x="312" y="182" fill="#34d399" font-size="15" text-anchor="middle">5 facts, 5 rows</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M108 78H182V124H182V170H108V78"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M275 55V131"/></circle></svg>
```

Fagin called this rule a **multivalued dependency** and defined fourth normal form: the person determines the *set* of languages, whatever the task. He also proved that every table can be divided that far without loss [@fagin1977]. The sign to recognise it by is the word "and" in the description of the table: it stores each person's tasks **and** languages.

The test is the reverse of the one for the three-way relationship in [aula:rel]. There, the three values formed a single fact, and splitting invented lessons. Here they are two facts, and joining invents links. The question is the same: **knowing the pairs, do I know the trio?**

There are forms beyond the fourth. Darwen, Date and Fagin showed in 2012 that a form slightly weaker than the fifth is already enough to prevent redundant rows [@darwen2012]. They deal with rare rules, in which a table can be rebuilt only from three or more pieces.

## Real SQL has repeated rows and nulls
The theory above assumes tables with no equal rows and no absences. SQL allows both, and the result changes:

```sql rodar
CREATE TABLE prices (item VARCHAR, shop VARCHAR, price INTEGER);
INSERT INTO prices VALUES
  ('rope', 'centre', 30), ('rope', 'centre', 30);
SELECT count(*) AS row_count,
       count(DISTINCT (item, shop)) AS items_per_shop,
       count(DISTINCT price) AS prices
FROM prices;
```

The rule $\{\text{item}, \text{shop}\} \to \text{price}$ holds: there is a single price. In theory, this would make (item, shop) a key. Here there are two rows, and the price is repeated. Köhler and Link start from this point. With repeated rows, key and dependency have to be studied separately. With nulls, the notion of "same value" splits in two, and there are schemas that cannot be converted to Boyce and Codd's form [@kohler2016, p. 4-6 of the report]. The practical lesson is modest: **declare the key**. In tables with a declared key and mandatory columns, the classical theory holds as it stands.

# quebre
## A normal form does not see what is not a rule inside the table
A table can be in the highest form and still allow contradiction. Four cases turn up often.

**The total stored beside its parts.** The orders table has `total`, and the items table has the prices. The total can be deduced, but the deduction crosses two tables and does a sum. No normal form forbids it. It is a copy, and needs checking like any copy.

**The fact that changes over time.** Rita's phone in March and her phone in April are two facts. If the festival needs to know which number it rang in March, a leads table with no date erases history. The price charged, in the part to remember, is the same case. Keeping history is the subject of [aula:scd].

**The column normalised by halves.** Two systems have the person's address, each normalised inside. Between them, the copy lives on. Normalising is a guarantee within one schema.

**The rule nobody mentioned.** The method delivers good tables for the rules it was given. Kent gives an example in which the same person appears with the address written in three ways. Formally there is no dependency at all, because the values differ, and the table passes the test with the defect intact [@kent1983, section 3.3].

## Discovering the rules in the data: how far the machine goes
Papenbrock and Naumann built a program that goes all the way: it finds the dependencies, chooses one, splits the table and repeats. To test it, they joined well-known databases into one giant table and asked it to rebuild them. On TPC-H, it recovered almost the whole original schema, with correct keys and references [@papenbrock2017, p. 11 of the PDF].

The two flaws that were left teach more than the success. It split the items table too far. And it put the shipping priority in the **regions** table, because in the data the region determined it. The authors note that, by the arithmetic of redundancy, it was a good decision [@papenbrock2017, p. 11 of the PDF]. A person who knows deliveries would see at once that the priority belongs to the order.

The cost matters too. Finding the dependencies of that table with 52 columns and 6 million rows took 61 hours on a machine with 32 logical processors [@papenbrock2017, p. 10 of the PDF]. An earlier comparison of seven algorithms had already concluded that none coped with hundreds of columns or millions of rows, and that ranking the results by interest was a problem in itself [@papenbrock2015, p. 1093].

The tool serves to raise suspicions in an inherited database. Farias's dissertation already divided the work this way: the person draws the dependencies, and the program finds the redundancies and generates the tables [@farias1992, p. 7-8].

## Repeating on purpose, with the sum done
Let us return to when a copy is worth it. A small model helps. A read that needs the phone costs 1 lookup in the repeated table and 2 in the separate ones. A correction costs 1 write in the separate ones and $k$ in the repeated one, where $k$ is the number of copies. With $L$ reads and $T$ corrections a day, splitting does less work when
$$ 2L + T < L + kT \quad\Longleftrightarrow\quad L < (k-1)\,T $$

| reads per day | corrections per day | copies | separate | repeated |
|---|---|---|---|---|
| 10,000 | 5 | 40 | 20,005 | **10,200** |
| 10,000 | 5 | 5,000 | **20,005** | 35,000 |
| 300 | 20 | 40 | **620** | 1,100 |

The model and the numbers are this lesson's own. It counts lookups, treats them all as equal and ignores that the repeated table is wider, which is what weighed in Taipalus's study. And it leaves out the part that does not fit in lookups: **what a contradiction costs**. A wrong phone number at ten o'clock on a Saturday night does not appear in any of the columns.

If the sum tells you to repeat, two conditions make the copy honest. It is generated by a program, and never edited. And there is a query that compares it with the source:

```sql rodar
CREATE TABLE source (lead VARCHAR PRIMARY KEY, phone VARCHAR);
INSERT INTO source VALUES ('Rita', '5555'), ('Saulo', '2222');
CREATE TABLE copied (shift VARCHAR, lead VARCHAR, phone VARCHAR);
INSERT INTO copied VALUES
  ('morning', 'Rita', '5555'), ('evening', 'Rita', '1111'),
  ('afternoon', 'Saulo', '2222');
SELECT c.shift, c.phone AS in_copy, s.phone AS in_source
FROM copied AS c
JOIN source AS s ON s.lead = c.lead
WHERE c.phone IS DISTINCT FROM s.phone;
```

For analysis, planned repetition has a theory of its own, that of [aula:estrelafloco], and the comparison between the paths is in [aula:tresmod].

## The list that turned up inside a notebook
Sunday, eleven at night, the end of the festival. Jussara, who looks after the database, was helping to clear the entrance desk and found a sheet inside a notebook: "CORRECT PHONES. Do not show Hélio". The people, the festival and the numbers in this scene are fictional.

She had normalised the rota in March, exactly as in the lesson. The phones of the 18 shift leads lived in a single table, and the one who wrote in it was the office. It worked for seven weeks. What she found in the notebook was the old table, by hand.

She asked Rita. Rita's phone had been stolen on Thursday afternoon. The office closed at five and only came back on Monday. Rita sent the correction request, told the volunteers by message and, on Friday, someone made the list. "It wasn't to hide anything," she said. "Last time I corrected it on the side, he was cross, and he was right. I had no other way until Monday."

Hélio, from the office, had a story too. The year before, with the spreadsheet open to everyone, someone sorted one column without the others and gave forty phones to the wrong owners. A volunteer received by mistake the call about an accident involving someone else's son. It was Hélio who rang to apologise. And a phone number is personal data: if it leaks, the name on the paperwork is his.

```svg alt="A central table with a padlock, open Monday to Friday, and four hidden sheets around it with different phone numbers" legenda="The data still had one official place. Saturday's work did not fit its hours, and the copies came back, now without anyone knowing."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="136" y="84" width="128" height="84" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="184" y="100" width="32" height="26" rx="4" fill="#facc15"/><path d="M190 100v-7a10 10 0 0 1 20 0v7" fill="none" stroke="#facc15" stroke-width="4"/><text x="200" y="146" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">official</text><text x="200" y="162" fill="#facc15" font-size="15" text-anchor="middle">Mon to Fri</text><rect x="14" y="24" width="92" height="58" rx="3" fill="#f3ead2" stroke="#f472b6" stroke-width="3" stroke-dasharray="6 5"/><path d="M24 40h50" stroke="#b9ad8c" stroke-width="3"/><text x="60" y="66" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">5555</text><rect x="294" y="24" width="92" height="58" rx="3" fill="#f3ead2" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><path d="M304 40h50" stroke="#b9ad8c" stroke-width="3"/><text x="340" y="66" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">1111</text><rect x="14" y="172" width="92" height="58" rx="3" fill="#f3ead2" stroke="#c084fc" stroke-width="3" stroke-dasharray="6 5"/><path d="M24 188h50" stroke="#b9ad8c" stroke-width="3"/><text x="60" y="214" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">7777</text><rect x="294" y="172" width="92" height="58" rx="3" fill="#f3ead2" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><path d="M304 188h50" stroke="#b9ad8c" stroke-width="3"/><text x="340" y="214" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">5551</text><path d="M106 72L134 92" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M294 72L266 92" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M106 186L134 164" fill="none" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M294 186L266 164" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><text x="200" y="40" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">Saturday?</text><text x="200" y="214" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">hidden copies</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M134 92L106 72"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M266 164L294 186"/></circle></svg>
```

### What the design had changed without saying so
The single table was right. Jussara had settled the contradiction and, in the same command, transferred a power. Before, each lead corrected their own number. Afterwards, they had to ask. Nobody announced this, because she saw the change as technical.

Van Alstyne, Brynjolfsson and Madnick studied this effect with an economic model and a few cases. In one of them, the branches of a national post office sent their data to a central office, which stored them and returned reports. The centre had little reason to return them quickly. The branches, with no useful report, had little reason to send good data. In the end, neither had what it needed [@vanalstyne1995, p. 16 of the manuscript]. The way out they propose is a rule: whoever is indispensable to a part of the data should control that part [@vanalstyne1995, p. 18-19 of the manuscript].

These are cases from 1991 interviews and a model with strong assumptions, not an experiment. The argument still describes the sheet in the notebook. Only Rita knows Rita's new number. Hélio is indispensable to something else: making sure that nobody changes forty numbers at once.

### Collect the lists before deciding
Jussara wanted to start with the design. She started by asking for the sheets, with a sentence agreed beforehand with Hélio: "send us any lists you have; they show where the system failed, and nobody will be blamed for making one". Seven arrived. Compared with the official table, they had 23 differences. In nine of them, the one in the wrong was the **official** table.

That number changed the conversation with Hélio more than any principle. The hidden copies were a risk. They were also the only place where nine correct phone numbers existed.

Three paths were on the table:
- **Each lead edits their own row.** It solves Saturday. Hélio loses the check beforehand, and a wrong digit only shows up when someone rings.
- **Someone on call in the office at weekends.** It keeps the check. It costs Hélio's weekends, which nobody had asked him about.
- **Accept Saturday's list as official, with a date.** Cheap and honest. It brings back the two truths, with an appointment for the quarrel.

They took the first, with a safeguard Hélio asked for: each person changes only their own row, the old value is kept, and the change sends an email to the person and to the office. Notifying the old number seemed a good idea for a minute, until Rita remembered who had it. Hélio now received a summary on Monday, instead of a request on Thursday.

It was not free. On the first Saturday, one lead typed a number without its last digit, and a volunteer spent forty minutes outside a gate. Hélio's check would have caught it. Jussara said so in the meeting before anyone asked, and added a length check. If there were more than three such cases in two months, they would discuss weekend cover again, with pay.

::: exercicio Answer the person who has the list
In a network of collection points, you centralised the addresses. One manager, Abel, writes: "You can leave the central address there, but the driver uses my spreadsheet, which is up to date. No need to touch what works". You know that the central office updates addresses within three working days. Answer in up to six lines.
:::
::: solucao
One version: "Abel, thank you for telling me. If your spreadsheet is more accurate than the central list, the problem is mine, and I want to see the difference before asking for any change. Could you send me today's version? I'll compare them and send back the list of what differs, without touching your route. Three days is too long for a driver, so I propose that you correct the addresses of your own points directly, and the central office gets a notice. What I need in return: that the spreadsheet stops existing once this works, because the other points read only the central list. Would you try it for two weeks?"

**Marking, from 0 to 5.** Treats the spreadsheet as information, and not as disobedience (1). Recognises the failure of their own design, with the number of days (1). Changes who can correct, and does not only ask for obedience (1). Says why the copy cannot stay for ever (1). Sets a trial with a deadline (1).
:::

**One step up.** A principal adds one line to every proposal that brings data together: "who corrected this before, who corrects it now, and how quickly?". A director notices something else. Hélio had warned in April, in writing, that one person alone could not cover a Saturday and Sunday event. She had answered "we'll see". The sheet in the notebook was the bill for that "we'll see", paid by whoever was at the entrance desk.

# agora
## Exercises, from the rota to the qualifying exam
::: exercicio Find the key and the form
The table `(reader, book, title, publisher, publisher_city, borrowed)` obeys: book determines title and publisher; publisher determines the city; reader and book together determine the borrowing date. Find the key, say which form the table is in and split it.
:::
::: solucao
The closure of `{reader, book}` adds the borrowing date, the title, the publisher and the city: that is everything. Neither of the two gets there alone, and no left-hand side gives back reader. The key is `(reader, book)`.

Title depends only on the book, which is a piece of the key. The table is not even in second form. The split: `(book, title, publisher)`, `(publisher, city)` and `(reader, book, borrowed)`. All three are in Boyce and Codd's form, and no rule is lost.

Notice what the key says: each reader borrows each book only once in a lifetime. If that is false, the rule given was wrong, and the date has to enter the key.
:::

::: exercicio Two columns never cause trouble
Prove that every table with two columns is in Boyce and Codd's form.
:::
::: solucao
Let $A$ and $B$ be the columns. The only non-trivial rules have one column on each side, or an empty left-hand side. If $A \to B$ holds, the closure of $A$ is the whole table, and $A$ is a superkey. The same goes for $B \to A$. A rule with an empty left-hand side, $\emptyset \to B$, says that column $B$ is constant; that case breaks the statement, because the empty set does not determine $A$. With constant columns excluded, the statement holds.

The exception is usually left out of the books. It has practical meaning: a column that always holds the same thing is a fact about the table, and not about the row.
:::

::: exercicio When the copy pays off
A dashboard reads the region's name together with the order 200 thousand times a day. There are 12 regions and 6 million orders. The names change, on average, once every two years. Apply the condition $L < (k-1)T$ and say what it does not show.
:::
::: solucao
The copies of each name are $k = 6{,}000{,}000/12 = 500{,}000$, and $T = 1/730$ per day. The limit is $(k-1)T \approx 685$ reads a day. With 200 thousand, the copy does less work.

What the sum does not show: the change, when it comes, alters 500 thousand rows at once, perhaps at a bad time. And, if the dashboard should show the name that applied on the day of the order, the question stops being about performance, because there are now two facts.
:::

::: exercicio Two rules squeeze harder than one
Now $A \to C$ and $B \to C$ hold, and $m$ rows have the same values of $A$, $B$ and $C$. Show that the information content of a $C$ is $\frac14 + \frac12\left(\frac34\right)^{m-1} + \frac14\left(\frac58\right)^{m-1}$. Where does it go as $m$ grows?
:::
::: solucao
Split by which values survived in $A$ and $B$ in the row itself.
- **Neither**, with chance $1/4$: nothing gives $C$ away. It contributes $1/4$.
- **Only one**, with chance $1/2$: each other row gives it away if it kept that value and the $C$, with chance $1/4$. None does so with chance $(3/4)^{m-1}$.
- **Both**, with chance $1/4$: each other row gives it away if it kept $C$ and at least one of $A$ and $B$, with chance $\frac12 \cdot \frac34 = \frac38$. None does so with chance $(5/8)^{m-1}$.

Adding these up gives the formula. With a large $m$, it goes to $1/4$, half of the case with a single rule.
```python rodar
from itertools import product


def counted(m):
    free = total = 0
    for v in product((0, 1), repeat=3 * m - 1):
        a, b, c = v[:m], v[m : 2 * m], (0,) + v[2 * m :]
        deducible = any(c[i] and ((a[0] and a[i]) or (b[0] and b[i])) for i in range(1, m))
        free += not deducible
        total += 1
    return free / total


def formula(m):
    return 1 / 4 + 0.75 ** (m - 1) / 2 + 0.625 ** (m - 1) / 4


for m in (2, 3, 4):
    print(f"{m} rows: {counted(m):.3f} and {formula(m):.3f}")
```
The three values are those Kolahi and Libkin publish for this case [@kolahi2008, p. 8 of the manuscript].
:::

::: exercicio Qualifying level: the rule that almost holds
A clinic records `appointment(patient, clinician, date, time, room, insurer)`. Reception states: "each clinician has their own room". In 4,200 appointments, 37 contradict the sentence. The cleaning team says: "on Thursdays, Dr Ivone uses room 3". An analyst shows that `(clinician, weekday)` determines the room in 4,198 of the 4,200. The numbers are invented.
1. Which rule do you accept?
2. Design the tables.
3. The infection control team needs to know which room each patient **was** in. Does anything change?
:::
::: solucao
**1.** None by counting. The first sentence is false as a rule and true as a habit. The analyst's has only two exceptions, and the question is what they are. If they were last-minute swaps, the rule holds for what was **planned** and not for what **happened**. If they were typing errors, it holds for both, and the rows should be corrected.

**2.** One defensible answer separates the two facts. `allocation(clinician, weekday, room)`, with key `(clinician, weekday)`, stores the plan. `appointment(patient, clinician, date, time, room)` stores what happened, with the actual room. The room appears in both and is **not** redundant: if you cover the room of an appointment, the plan does not force the value, it only suggests it. One rule is still to be declared: `(room, date, time)` is unique, if two appointments do not fit in the same room. The insurer calls for another question: does it belong to the patient, or to that appointment?

Another defensible answer stores only the plan and a table of exceptions, `(clinician, date, room)`. It takes less space and shows the swaps well. It depends on someone recording the exception on the day.

**3.** It changes the choice. To trace contagion, the data that serve are what happened. The version with exceptions answers wrongly whenever someone forgets to note one, and the error only shows on the day it matters most.

**Marking.** Half the marks for telling the plan from what happened. Marks are lost by accepting the rule because it is right 99.95% of the time. Marks are gained by saying who you would talk to about the two rows, and what each answer would change in the design.
:::

## A research plan that fits in a month
**Question.** In a database you look after, how many tables have a rule that does not start from a superkey, and how many of those rules are already broken in the data?

**Method.** Choose ten tables in use. For each one, write the rules with whoever feeds it, before looking at the data. Then run, for each $X \to Y$, a query that groups by $X$ and counts distinct values of $Y$ above one. Compare with an automatic search for dependencies and note how many of the suggested ones the person recognises as a rule.

**Measure.** Rules declared, rules broken, and the time it took to settle each contradiction.

**Threats to validity.** Whoever feeds the table may describe the habit, and not the rule. Ten tables chosen by you are not a sample.

**What would change the conclusion.** If almost no loose rule is broken, people's discipline is doing the schema's work. It is worth asking what happens when they go on holiday.

# lembrar
## What is proof, what is measurement and what is choice
- **Proved.** The closure decides whether one rule follows from the others. In two parts, splitting is only safe when the shared columns determine one of the sides. There are schemas in which you cannot have, at the same time, no repetition and every rule checkable in a single table.
- **Measured, in one case.** In a film catalogue, with reads only, going from first to second form quadrupled throughput, and going to fourth changed almost nothing.
- **Choice.** Which rules belong to the business, how far to go, which copies to keep, and who can correct each fact.

**How far we read.** Of the works in this lesson, six were read only in the abstract: the one by Bernstein, the two by Fagin, the one by Arenas and Libkin, the one by Darwen, Date and Fagin, and the experiment by Bowen and colleagues. What we say about them is what the abstract says.

::: debate Is normalising still worth it?
**Yes, by default**, say Papenbrock and Naumann. Cheap memory does not make wrong data cheap, and splitting can even speed things up. Repeating should be a conscious decision, taken last [@papenbrock2017, p. 2 of the PDF].

**It depends on who reads**, suggests the experiment by Bowen, O'Farrell and Rohde. People writing queries did worse with a larger, more expressive logical model than with a corresponding leaner one [@bowen2009]. More tables are more places to get lost.

**It depends on the question**, shows Kohita with eight language models that write SQL. On real data about scientific papers, summary queries came out on average 0.30 points worse on the repeated version, because the models counted the same thing more than once. For lookups, the average difference was 0.13 [@kohita2025, p. 5].

The three positions fit together if the schema that stores and the one that is shown can be different. Storing separately, and offering a ready-made view to whoever asks, serves the first and the second.
:::

## Open problems and how to attack them
::: aberto The cost of rules that do not become keys
A database checks keys with an index. A dependency that is not a key needs a trigger or code in the program. Zhang and Link propose checking by keys everything that can be, and leaving the minimum for the rest. On data made for the test, an example with address, city and postcode became 99% faster on insertion [@zhang2024, p. 1578-1579]. **Question:** how much of that gain is left in a real workload, with concurrent writes? **Threat:** the article's samples were built to show the effect. **Would change the conclusion:** if violations were rare, checking in a batch, at night, would cost less than either.
:::
::: aberto Asking a machine to normalise
Koh and colleagues built a test with 3,275 cases for language models. With the dependencies given, the average score of four open models was 0.34 out of 1. When the business rules came in running text, it fell to 0.21. In more than half of the tables that were already right, the models split without need [@koh2026, p. 5-6 of the PDF]. The bottleneck was not splitting, but **discovering the rule**. **Question:** does the result improve if the model can ask a person instead of guessing? **Threat:** test tables come from public schemas, which the model may already have seen.
:::
::: aberto Who corrects, and how quickly
In this search we did not find a study that measures how many parallel copies appear after data are centralised, as a function of correction time. **Method:** record, for three months, correction requests and response times, and ask, anonymously, who keeps a list of their own. **Threat:** whoever hides the list also hides it from the research. The sentence Jussara agreed with Hélio is part of the method.
:::

## For Monday
Choose a table of yours and write its rules in plain English, one per line: "this determines that". For each one, answer three questions. Is the left-hand side a key? Does any row already contradict it? **Who corrects the value when it changes, and how quickly?** The third is in no normal form, and it is the one that explains the sheet inside the notebook.

To go on, read Kent's guide, short and free of symbols, and then chapters 8 and 11 of Abiteboul, Hull and Vianu, which the authors themselves leave open. The next step in the course is [aula:oltp], which discusses when reading calls for another design, and [aula:grao], which starts from the question "what is a row?" on the side of those who analyse.
