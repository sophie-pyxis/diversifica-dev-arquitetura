# ideia
## An abstraction is a promise about a family
Joining two pieces of code in one function does more than save lines. The new function says: "these cases belong to one family, and what sets them apart is in my parameters". That sentence can be wrong even when the code is right.

::: definicao Abstraction, uses and slack
Let $P_1, \dots, P_n$ be the pieces that exist today. An **abstraction** of them is a function $A$ with a set $\Theta$ of possible arguments, such that for each $i$ there is a $\theta_i \in \Theta$ for which $A(\theta_i)$ does the same as $P_i$. The set **in use** is $U = \{\theta_1, \dots, \theta_n\}$. The **slack** is $\Theta \setminus U$: everything the function accepts and nobody asked for.
:::

The definition separates three questions that people tend to ask as if they were one:

1. **Is it correct?** For each use, $A(\theta_i)$ does what $P_i$ used to do. Tests answer this.
2. **Does the extra it accepts make sense?** This is a question about the slack. `round(value, places)` has enormous slack, and every value of `places` means something. `message(kind, short, with_date)` has little slack, and nobody can say what a notice without a date is.
3. **Do the cases change together?** This is a question about the future. No test written today answers it.

The **wrong abstraction** of this lesson passes the first question and fails the second or the third. That is why it slips past the tools: the program is right.

```svg alt="Grid with the function's eight combinations. Two green areas are in use: long notice with a date and short congratulations. The rest carry a question mark, and under congratulations the two date columns form a single cell" legenda="Each area is a different text the function can produce. Green is what somebody asked for. Dashed is the slack: it exists, it works and nobody can say whether it is right. Under congratulations, the date option changes nothing."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="152" y="24" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">notice</text><text x="312" y="24" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">congrats</text><text x="112" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">no date</text><text x="192" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">with date</text><text x="272" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">no date</text><text x="352" y="46" font-size="15" fill="#a9b7c6" text-anchor="middle">with date</text><text x="64" y="88" font-size="15" fill="#a9b7c6" text-anchor="end">long</text><rect x="74" y="56" width="76" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="112" y="89" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><rect x="154" y="56" width="76" height="54" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="192" y="89" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">in use</text><rect x="234" y="56" width="156" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="312" y="79" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><text x="312" y="99" font-size="15" fill="#a9b7c6" text-anchor="middle">same text</text><text x="64" y="150" font-size="15" fill="#a9b7c6" text-anchor="end">short</text><rect x="74" y="118" width="76" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="112" y="151" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><rect x="154" y="118" width="76" height="54" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="5 4"/><text x="192" y="151" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">?</text><rect x="234" y="118" width="156" height="54" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="312" y="141" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">in use</text><text x="312" y="161" font-size="15" fill="#a9b7c6" text-anchor="middle">same text</text><rect x="74" y="190" width="18" height="16" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="100" y="204" font-size="15" fill="#e6edf3" text-anchor="start">2 requested</text><rect x="234" y="190" width="18" height="16" rx="5" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="4 3"/><text x="260" y="204" font-size="15" fill="#e6edf3" text-anchor="start">4 texts, no owner</text></svg>
```

## Alike in three senses
Two pieces can be alike in text, in behaviour or in motive. These are different relations, and only the first can be seen on the screen.

Research on **clones** (copied or very similar pieces of code) has given names to likeness of text. In type 1, only spaces and comments change. In type 2, names and types change as well. In type 3, statements have been added, removed or altered [@wagner2016, p. 2]. There is also a type 4: the same logic written with another syntax [@huang2026, p. 1].

| Text alike | Same reason to change | What to do |
|---|---|---|
| yes | yes | join: it is one rule with two copies |
| yes | no | leave apart: it is a coincidence |
| no | yes | join, or tie together with a test: the most dangerous case, because nobody sees it |
| no | no | nothing |

The third row deserves attention. A rate written as `* 0.12` in one file and as `/ 100 * 12` in another is the same decision in two places. A text detector does not find it. The table shows why "remove repetition" and "remove what looks alike" are different pieces of advice.

## Four authors, four targets
The best-known advice on the subject is the principle of not repeating yourself, from Hunt and Thomas. Wagner and colleagues sum it up by its consequence: modifying one element should not force changes in others [@wagner2016, p. 1]. In that form the principle is about *change*, and likeness of text does not even appear.

Sandi Metz wrote the counterpart. She describes a sequence: someone sees repetition and extracts it; an almost identical request arrives; another person, out of respect for what exists, adds a parameter and a branch; the cycle starts again until nobody understands the code [@metz2016]. The heart of the argument is **historical**: the abstraction may have been right on day one.

Martin Fowler looked at the signature. A parameter that tells the function which of two operations to run hides the caller's intention, and he prefers two methods with names of their own. He allows an exception: if the two variants are badly tangled, the function with the option can go on existing, hidden behind the two named ones [@fowlerflag].

Kapser and Godfrey looked at the copy. After studying large systems, they described eleven patterns of cloning, with the advantages and risks of each, and argued that copying can be a design decision [@kapser2008, p. 2]. One example is code for different platforms: it starts out the same and is pushed in different directions by systems that evolve apart [@kapser2008, p. 4].

| Author | What they observe | When they prefer to separate | What they leave open |
|---|---|---|---|
| Hunt and Thomas | the rule that lives in two places | when it is not the same rule | how to know it is the same |
| Metz | the sequence of requests | when parameters and branches appear | no data: it is an essay from experience |
| Fowler | the call | when the caller chooses the operation | how much repetition to accept |
| Kapser and Godfrey | the clone and its context | when the copies will diverge | who judges whether the clone is good |

They disagree less than it seems. All of them answer the third question of the definition, each with the clue they have to hand.

## Neighbours that get mixed up with this subject
**Hiding a decision** ([aula:ocultar]) is a reason to create a module even with a single use. The subject here is joining uses that already exist.

**One reason to change** ([aula:srp]) looks inside one piece of code and asks whether it holds two motives. The wrong abstraction is how you arrive at two motives: by merging.

**Patterns** ([aula:padroes]) give shape to variation when it is real. This lesson's question comes earlier: is there a variation, or are these two subjects?

**Building for the future** is a close cousin. Fowler uses *presumptive feature* for code made now for a need that is imagined for later [@fowleryagni]. The wrong abstraction can be born with no presumption at all, from two real cases.

# imagine
The club's form is right about the cost of reading: someone who wants chess pays, in attention, for the existence of swimming. It is also right about the origin, because nobody designed it that way. It grew.

It misleads on one point. On paper, a useless item is a nuisance and no more. In code, the instruction "for chess, skip" is executed, and a change made for the holiday camp can alter what happens to chess without anyone in chess noticing.

And it hides the other side. Three short sheets repeat the phone number field. On the day phone numbers gain a digit, somebody has to remember all three. The single sheet had a real advantage, and separating throws it away. The rest of the lesson is about when that trade is worth making.

# preveja
## Eight combinations, six texts and a hole
The short answer counted 8 combinations. It is worth checking what they do.

```python rodar
from itertools import product


def message(name, kind, short=False, with_date=False):
    text = ("Hi" if short else "Hello") + f", {name}"
    if kind == "notice" and with_date:
        text += ": on the 5th"
    if kind == "congrats":
        text += ": well done"
    return text


groups = {}
options = [False, True]
for choice in product(["notice", "congrats"], options, options):
    groups.setdefault(message("Rita", *choice), []).append(choice)
for text, calls in groups.items():
    print(len(calls), text)
print(len(groups), "texts for 8 combinations")
print(message("Rita", "notise", with_date=True))
```

Three things come out of this. **First:** two combinations cannot be told apart from two others. With `kind="congrats"`, the option `with_date` has no effect, and whoever reads the call `message("Rita", "congrats", with_date=True)` believes it has. **Second:** four texts that the program knows how to write were never requested. **Third:** the last line shows that 8 was optimistic. `kind` is free text, and `"notise"` goes through without complaint and produces a greeting with no notice at all.

A closed set of values would remove the hole left by `"notise"`. It would not remove the slack, which comes from multiplying options that are not independent.

## Whoever writes the option does not know who will use it
Predicting that an option will be useful is a guess, and that guess has been measured on a large scale. Xu and colleagues compared the configuration parameters of server systems with the ones users really set. Only 6.1% to 16.7% of the parameters were set by the majority, and up to 54.1% hardly ever were [@xu2015, p. 308]. The history showed another imbalance: on average, parameters were removed almost seven times more slowly than they were added [@xu2015, p. 308].

These are configuration options of four systems, not function parameters. The comparison belongs to this lesson. What it suggests is the mechanism: adding an option is one person's decision, while removing it requires proof that nobody uses it.

The default value, which seems to solve the problem for those who do not want to choose, has a price too. Among the configuration errors examined by the same authors, 17.5% to 53.3% happened because someone left the default where it did not fit [@xu2015, p. 312]. A parameter with a default turns a question into silence. In `message("Rita", "notice")`, nothing warns that a decision about the date is missing.

## The guess that an option does no harm
"One more parameter with a default value breaks nobody." That is true on the day of the change. The price shows up in the next one.

An experiment with 29 professionals, run in 1997, gives a close view. One of its programs switched logging, compression and encryption on and off in a communication channel. One version used options and sequences of `if` in a single class. The other put each function in an object that wraps the channel. When adding a new function, people with the options version took 46.2 minutes on average, against 28.8. Mistakes were made by 13 of the 15 people with the options version, and by none with the other [@prechelt2001, p. 1140 and 1141].

A repetition published in 2004, with 44 professionals, used a programming environment instead of paper. The time before the course on patterns was practically the same in both groups, and the solutions in the version with objects were still more correct. After the course, that version was also faster [@vokac2004, p. 82]. What survived the repetition was the difference in correctness, more than the one in time.

Before drawing a conclusion, look at the other task. For *creating* a channel with compression and encryption, the options won: 3 minutes against 6.4, with no mistakes, while 6 of 14 people got the order of the objects wrong [@prechelt2001, p. 1141]. Options are good for those who **use** and bad for those who **change the inside**. A function with options tends to be praised by its callers, and rightly so.

# rodar
## Testing pairs does not settle the slack
With $k$ yes-or-no options, the function accepts $2^k$ combinations. It looks as though nobody could test it. The known way out is to test *interactions*: make sure every pair of options, or every trio, appears in some test.

The justification has been measured. In a set of systems studied by NIST, all the failures could be triggered by interactions of at most 4 to 6 factors. In one NASA application, 67% depended on a single value, 93% on up to two and 98% on up to three [@kuhn2010, p. 5]. The guide itself warns that the result is not conclusive. For 10 binary options, 13 tests cover every trio, against 1,024 to cover everything [@kuhn2010, p. 8].

At each step, the program picks the test that covers most interactions still missing.

```python rodar
from itertools import combinations, product


def suite(k, t):
    def covers(row):
        return {(c, tuple(row[i] for i in c)) for c in combinations(range(k), t)}

    rows = list(product([0, 1], repeat=k))
    targets = {row: covers(row) for row in rows}
    missing = set().union(*targets.values())
    chosen = 0
    while missing:
        best = max(rows, key=lambda row: len(targets[row] & missing))
        missing -= targets[best]
        chosen += 1
    return chosen


print("options   all  pairs  trios")
for k in [3, 4, 6, 8]:
    print(f"{k:>6}{2**k:>7}{suite(k, 2):>7}{suite(k, 3):>7}")
```

The right-hand column grows slowly, and that is excellent news for anyone who has to keep the function. Notice what it does **not** say. Every test needs an expected answer. For the combination "notice, short, no date", who knows the answer? The guide calls this the oracle problem [@kuhn2010, p. 9]. In the wrong abstraction, the slack is precisely the place with no oracle: nobody asked, so nobody knows. Covering interactions reduces the number of tests and leaves the question of meaning untouched.

## A cost model you can work out again yourself
Metz says that repetition is cheaper than the wrong abstraction. Cheaper in what? The model below belongs to this lesson. It fits in six letters.

There are $n$ uses. A change arrives. With probability $f$ it is **common** (it applies to every use); with probability $1-f$ it is **particular** to one of them. The costs, in any unit:

- $e$: editing one place;
- $v$: checking that one use is still right;
- $r$: the expected loss from forgetting a copy in a common change (the chance of forgetting times the damage);
- $g$: adding an option and a branch to the single function.

With separate copies, a common change touches $n$ places and runs $n-1$ risks of forgetting. A particular one touches one:

$$ S(f) = f\,\bigl[n(e+v) + (n-1)r\bigr] + (1-f)(e+v) $$

With the single function, you edit one place, check every use, because all of them pass through it, and a particular change also costs the option:

$$ J(f) = e + nv + (1-f)\,g $$

::: teorema Threshold of common changes
If $e + r > 0$ and $n \ge 2$, there is a single $f^*$ at which the costs are equal:
$$ f^* = \frac{(n-1)v + g}{(n-1)(e+v+r) + g} $$
Joining is cheaper when $f > f^*$, and separating is cheaper when $f < f^*$. If $g > 0$, the threshold **falls** as $n$ grows and approaches $\frac{v}{e+v+r}$.
:::

::: demonstracao
The difference $S - J$ is a straight line in $f$. At $f=0$ it equals $(e+v) - (e+nv) - g = -(n-1)v - g$. At $f=1$ it equals $n(e+v) + (n-1)r - e - nv = (n-1)(e+r)$, which is positive. The slope is the sum of the two sizes, $(n-1)(e+r+v) + g$, also positive. So the line crosses zero once, at $f^*$ equal to the size at $f=0$ divided by the slope, which is the formula.

For the effect of $n$, write $N = n-1$ and $K = e+v+r$. The derivative of $\frac{Nv+g}{NK+g}$ in $N$ has the sign of $v(NK+g) - K(Nv+g) = g(v-K)$. Since $K > v$, it is negative when $g>0$. Dividing numerator and denominator by $N$, the limit is $v/K$.
:::

With numbers invented for the lesson ($e=2$, $v=1$, $g=4$, $r=3$):

```python rodar
from fractions import Fraction as F


def separate(n, f, e, v, r):
    return f * (n * (e + v) + (n - 1) * r) + (1 - f) * (e + v)


def single(n, f, e, v, g):
    return e + n * v + (1 - f) * g


def threshold(n, e, v, g, r):
    return F((n - 1) * v + g, (n - 1) * (e + v + r) + g)


e, v, g, r = 2, 1, 4, 3
for n in [2, 3, 5, 10, 100]:
    f = threshold(n, e, v, g, r)
    assert separate(n, f, e, v, r) == single(n, f, e, v, g)
    print(f"{n:>3} uses: joining pays off above {float(f):.0%} common changes")
print(f"limit: {float(F(v, e + v + r)):.0%}")
```

```svg alt="Chart of the threshold of common changes by number of uses: it starts at 50% with two uses and curves down to about 22% with ten, with a dashed line at 17%" legenda="Find the number of uses along the bottom and the share of common changes up the side. Above the curve the single function is cheaper; below it, the copies. Invented numbers: another team will have another curve, with the same shape."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2L380 30L60 30Z" fill="#173a30"/><path d="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2L380 230L60 230Z" fill="#16283d"/><path d="M60 196.7H380" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><path d="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2" fill="none" stroke="#facc15" stroke-width="4"/><path d="M60 30V230H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="235" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="52" y="135" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="52" y="35" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="60" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="140" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="220" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="300" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="380" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="230" y="78" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">join</text><text x="230" y="99" font-size="15" fill="#a9b7c6" text-anchor="middle">costs less</text><text x="230" y="218" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">separate</text><text x="220" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">number of uses</text><text x="66" y="189.667" font-size="15" fill="#a9b7c6" text-anchor="start">limit: 17%</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M60.0 130.0L64.0 133.8L68.0 137.1L72.0 140.2L76.0 142.9L80.0 145.4L84.0 147.6L88.0 149.7L92.0 151.6L96.0 153.4L100.0 155.0L104.0 156.5L108.0 157.9L112.0 159.2L116.0 160.4L120.0 161.6L124.0 162.7L128.0 163.7L132.0 164.6L136.0 165.5L140.0 166.4L144.0 167.2L148.0 167.9L152.0 168.7L156.0 169.3L160.0 170.0L164.0 170.6L168.0 171.2L172.0 171.8L176.0 172.3L180.0 172.9L184.0 173.4L188.0 173.8L192.0 174.3L196.0 174.7L200.0 175.2L204.0 175.6L208.0 176.0L212.0 176.3L216.0 176.7L220.0 177.1L224.0 177.4L228.0 177.7L232.0 178.0L236.0 178.4L240.0 178.6L244.0 178.9L248.0 179.2L252.0 179.5L256.0 179.7L260.0 180.0L264.0 180.2L268.0 180.5L272.0 180.7L276.0 180.9L280.0 181.2L284.0 181.4L288.0 181.6L292.0 181.8L296.0 182.0L300.0 182.2L304.0 182.4L308.0 182.5L312.0 182.7L316.0 182.9L320.0 183.1L324.0 183.2L328.0 183.4L332.0 183.5L336.0 183.7L340.0 183.8L344.0 184.0L348.0 184.1L352.0 184.3L356.0 184.4L360.0 184.5L364.0 184.7L368.0 184.8L372.0 184.9L376.0 185.1L380.0 185.2"/></circle></svg>
```

Three readings.

**The number of uses matters, and does not decide.** With two uses, joining pays off only if half the changes are common. With ten, 22% is enough. It is a reason to wait for the third occurrence that does not depend on taste: the cost $g$ of the options is spread over more uses.

**Forgetting pulls towards joining.** When $r$ is large, as with tax, security or a dose of medicine, $f^*$ falls. This is the case where a diverging copy hurts someone.

**Checking pulls towards separating.** If checking a use is expensive ($v$ is large), each change to the single function charges for $n$ checks. Kapser and Godfrey report this argument in financial institutions: altering an abstraction forces a test of everything that depends on it, and copying confines the risk to one system [@kapser2008, p. 4]. Cheap automated tests lower $v$ and make the abstraction more attractive. The decision depends on the safety net the team has.

The model assumes independent changes, constant costs and a known $f$. The last assumption is the most fragile.

One measured case shows both sides of the sum. Rajapakse and Jarzabek cut the code of a web application by 75% by removing clones. Six modules became one, and from then on changing a feature of one of the six forced a new test of them all. The final application was also three times slower. The account comes from Kapser and Godfrey's review [@kapser2008, p. 43]; the original study was not read for this lesson. In the vocabulary of the model, $e$ fell and $nv$ appeared.

## Before there is any history, ask who owns the requirement
On day one there is no commit to count. To judge each clone, Kapser and Godfrey used a question that works as a substitute: **which requirements does this piece depend on, and how many of them do the copies share?** [@kapser2008, p. 25].

If the pieces depend on concepts **internal** to the system, such as the queue of orders or the format of a customer record, they tend to change together. If they are the interface with independent **external** systems, such as three databases from different suppliers, they tend to change apart, because no supplier agrees its alterations with the others [@kapser2008, p. 25]. Their other two questions are how complicated the shared form would become and what joining would do to the reading [@kapser2008, p. 26].

Applied to the lesson: the office decides the text of the notice; the events team decides that of the congratulations. There are two owners. By the question of requirements, $f$ is low before any commit exists. The shop fee and the site fee have a single owner, and $f$ is high. It is the same idea of finding who owns the decision that appears in [aula:lugarcerto], used as an estimate.

## How much you know about f after three changes
Nobody knows $f$. What exists is the history: of $m$ changes that touched any of the pieces, $a$ touched them all. If, before looking, you consider every value of $f$ equally plausible, the chance that $f$ is above a cut $x$ after looking is the tail of a beta distribution, which with whole numbers becomes a sum:

$$ \Pr[f > x \mid a, m] = \sum_{j=0}^{a} \binom{m+1}{j} x^j (1-x)^{m+1-j} $$

```python rodar
from math import comb


def chance(together, total, cut):
    n = total + 1
    return sum(comb(n, j) * cut**j * (1 - cut) ** (n - j) for j in range(together + 1))


for together, total in [(0, 0), (1, 1), (2, 2), (3, 3), (2, 3), (1, 3), (6, 8)]:
    print(f"{together} of {total} together: {chance(together, total, 0.5):.0%} above one half")
```

Read the first four lines as the story of the "rule of three". With no history, the chance is one in two. One joint change takes it to 75%; three, to 94%. There is a warning built in: what was counted is **changes**, not copies. Three copies that have sat still for two years say nothing about $f$. Two copies that changed together three times say a great deal.

This corrects the popular version of the rule. Waiting for the third *occurrence* helps for the reason in the theorem, the spreading of $g$. Waiting for the third *joint change* helps for another: that is where the evidence about motive lies.

::: experimento Measure it in your own repository
Git history holds the data. The command `git log --name-only --format=commit` lists the files in each commit. For pieces inside one file, `git log -L :function_name:file.py` shows the commits that touched a function. With the list of what changed in each commit, the sum is this one. The commits in the example are invented.

```python rodar
commits = [
    {"notice", "congrats"},
    {"notice"},
    {"notice"},
    {"congrats"},
    {"notice"},
    {"tax_shop", "tax_site"},
    {"tax_shop", "tax_site"},
    {"tax_shop", "tax_site"},
    {"tax_site"},
]


def pair(a, b):
    together = sum({a, b} <= c for c in commits)
    either = sum(bool({a, b} & c) for c in commits)
    return together, either


for a, b in [("notice", "congrats"), ("tax_shop", "tax_site")]:
    together, either = pair(a, b)
    print(f"{a} and {b}: {together} of {either} changes were joint")
```

Both pairs have similar text. One changed together 1 time in 5, and the other, 3 in 4. The lone commit on `tax_site` calls for a question: was it a particular case, or did somebody forget the shop?
:::

The threat to validity is in that last sentence. A joint commit may be a tidy-up of style, and a lone commit may be the very forgetting you want to avoid. Counting points to where to ask. It does not answer by itself.

# linhas
## A shared template always exists, so it proves nothing
Lines 3 and 5 of the single function were born from a gesture: someone put two pieces side by side, kept what was the same and turned what differed into a parameter. That gesture has a name and a theory. It is called **anti-unification**, it was introduced in 1970 by Plotkin and by Reynolds, in separate works, and it is the dual of the unification used in theorem provers [@cerna2023, p. 1].

A piece of code is a tree. `x * 2 + 5` has the sum at the top, with the product and the 5 below. Given two trees, you look for the **most specific template**: a tree with holes that becomes the first with one filling and the second with another, and that keeps as much as possible of what the two share.

::: definicao Most specific template
Fix a hole name $\varphi(s,t)$ for each pair of trees, with different pairs given different names. Define
$$ m(s,t) = \begin{cases} h(m(s_1,t_1), \dots, m(s_k,t_k)) & \text{if } s = h(s_1,\dots,s_k) \text{ and } t = h(t_1,\dots,t_k) \\ \varphi(s,t) & \text{in all other cases} \end{cases} $$
A tree with holes $r$ **fits** $s$ and $t$ if there is a filling that turns it into $s$ and another that turns it into $t$.
:::

::: teorema Existence and optimality
For any trees $s$ and $t$ without holes, $m(s,t)$ fits both. And every tree $r$ that fits both can be turned into $m(s,t)$ by filling its holes. In other words, $m(s,t)$ is the most specific.
:::

::: demonstracao
**It fits.** Let $\sigma$ be the filling that replaces each hole $\varphi(a,b)$ with $a$. It is well defined, because different names come from different pairs. By induction on the size of $s$: if the tops differ, $m(s,t)=\varphi(s,t)$ and $\sigma$ returns $s$. If they are the same, $\sigma$ acts on each child, and by hypothesis returns $s_1, \dots, s_k$, which reassembles $s$. For $t$, replace $\varphi(a,b)$ with $b$.

**It is the most specific.** Suppose $r$ becomes $s$ with $\rho_1$ and $t$ with $\rho_2$. Fill each hole $x$ of $r$ with $\tau(x) = m(\rho_1(x), \rho_2(x))$. By induction on $r$: if $r$ is a hole $x$, then $\rho_1(x)=s$, $\rho_2(x)=t$ and $\tau$ gives $m(s,t)$. If $r = h(r_1,\dots,r_k)$, then $s$ and $t$ have the same top $h$, and $m(s,t)$ is $h$ applied to the templates of the children. By hypothesis, $\tau$ takes each $r_i$ to the template of the matching children. So $\tau$ takes $r$ to $m(s,t)$.
:::

The result is due to Plotkin and Reynolds, and uniqueness holds up to the names of the holes [@cerna2023, p. 3]. The proof above was written for this lesson.

The consequence is what matters. The existence of a shared shape **is not a discovery**: it exists for any two pieces, and in the worst case it is a single hole. The program works out the template of two Python functions.

```python rodar
import ast


def template(a, b, holes):
    if type(a) is type(b) and isinstance(a, ast.AST):
        before = dict(holes)
        parts = {c: template(getattr(a, c), getattr(b, c), holes) for c in a._fields}
        if not any(p is None and getattr(a, c) is not None for c, p in parts.items()):
            return type(a)(**parts)
        holes.clear()
        holes.update(before)
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [template(x, y, holes) for x, y in zip(a, b)]
    if not isinstance(a, ast.AST) and a == b:
        return a
    if isinstance(a, ast.AST) and not isinstance(a, ast.expr):
        return None
    show = lambda x: ast.unparse(x) if isinstance(x, ast.AST) else str(x)
    name = holes.setdefault((show(a), show(b)), f"H{len(holes) + 1}")
    return ast.Name(name) if isinstance(a, ast.expr) else name


def compare(one, other):
    holes = {}
    shared = template(ast.parse(one).body[0], ast.parse(other).body[0], holes)
    print(ast.unparse(ast.fix_missing_locations(shared)))
    for (x, y), name in holes.items():
        print(f"  {name}: {x} | {y}")


compare(
    "def freight(box):\n    return box.weight * 2 + 5",
    "def fine(book):\n    return book.days * 2 + 5",
)
compare(
    "def mean(xs):\n    return sum(xs) / len(xs)", "def spread(ps):\n    return max(ps) - min(ps)"
)
```

The first result is the dangerous one. Freight and fine have a template with almost no holes: `H2.H3 * 2 + 5`. Anyone looking at the screen sees a function waiting to be extracted. The weight of a box and the lateness of a book have nothing to do with each other, and the 2 and the 5 match by chance. The second result shows the other extreme: the shared shape of a mean and a spread is "return something".

The algorithm sees only trees. The reason for change is not in the tree.

## The automatic criterion measures the past
If a template always exists, which one is worth having? Researchers in program synthesis have automated the question under the name of **library learning**: given a set of programs, find functions that, once extracted, make the set smaller. Stitch looks for the abstractions that most compress the set and, in its authors' tests, was 3 to 4 orders of magnitude faster than the previous method, with quality measured precisely by compression [@bowers2023, p. 1]. babble uses anti-unification openly and starts from an observation that fits this lesson: a useful abstraction has to appear at least twice in the set [@cao2022, p. 2].

The compression sum can be done by hand. Count symbols. The template has $c$ fixed symbols and $p$ holes, each used once, and there are $n$ uses. The fillings appear before and after, so they cancel out. Without the function, the fixed symbols appear $n$ times. With it, they appear once, together with the $p$ parameters, and each call adds one name:

$$ nc - \bigl[(c + p) + n\bigr] = (n-1)c - n - p. $$

For freight and fine, there are four fixed symbols ($+$, $\times$, 2 and 5), with $n = 2$ and $p = 1$. The saving is $4 - 2 - 1 = 1$. It is small, and it is positive: the criterion says join. It is right about what it measures, which is today's text, and knows nothing about tomorrow's requests.

Compare this with the theorem in the part "Watch it run": the compression criterion depends on $n$, $c$ and $p$, and the maintenance criterion depends on $f$. No variable about change appears in the first formula. It is the best explanation this lesson has for the disagreement between those who want to extract and those who want to leave things as they are: each is optimising a different sum.

## A parameter the function cannot peek at
Every hole in the template becomes a parameter. There are two very different ways of using it. The function can **inspect** the parameter and decide on that basis, as in `if kind == "notice"`. Or it can only **use** it, without knowing which one it is: store it, pass it on, call it.

```python rodar
def send(name, write):
    return f"[{write(name.strip().title())}]"


def notice(name):
    return f"Hello, {name}: on the 5th"


def congrats(name):
    return f"Hi, {name}: well done"


print(send(" rita ", notice))
print(send("rita", congrats))
print(send("rita", lambda name: f"{name}, the class has moved rooms"))
```

`send` does what is common (tidying the name, adding the brackets) and calls `write` without knowing who it is. There is no `if`, and the third use did not force anyone to open the function. What varied has moved out of it.

Type theory gives this difference an exact form. Philip Wadler showed that, in a language with truly generic types, the type of a function already determines a theorem it has to satisfy. His example: a function that takes a list of *any* type and returns a list of the same type can only rearrange, repeat or discard elements, because it has no way of looking at them. Applying an operation to each element before it or after it comes to the same thing [@wadler1989, p. 1]. The less the function is able to know, the more you know about it.

A Boolean parameter is the opposite extreme. The function knows both values and can do entirely unrelated things for each. The type promises nothing. In Python, nothing *prevents* `send` from comparing `write is notice`; the guarantee becomes an agreement, and an `if` on the identity of the parameter is the sign that the agreement has been broken.

Passing behaviour widens what can be joined, and the widening has a limit. In 22 C# projects, Kawamoto and Higo looked for pairs of clones that could be united by passing blocks of code as parameters. Of the 2,217 pairs, 35.0% were considered suitable, and of these, 28.9% were successfully refactored by the tool [@kawamoto2025, p. 1]. That is about 10% of the total. The tool measures whether it is *possible* to join. This lesson's question, whether it is *wise*, still has no automatic answer.

## The way back is a transformation that preserves the output
Metz describes the return in three steps: copy the body into each call, use that call's arguments to find out which pieces run and delete the rest [@metz2016]. These steps have a theory too: fix part of a program's inputs and simplify what has been decided.

The program does this to the lesson's function. It replaces `kind`, `short` and `with_date` with the values of each use, works out the comparisons that no longer contain a variable and removes the branches already decided.

```python rodar
import ast

SOURCE = """
def message(name, kind, short=False, with_date=False):
    text = ("Hi" if short else "Hello") + f", {name}"
    if kind == "notice" and with_date:
        text += ": on the 5th"
    if kind == "congrats":
        text += ": well done"
    return text
"""


class Fix(ast.NodeTransformer):
    def __init__(self, values):
        self.values = values

    def visit_Name(self, node):
        return ast.Constant(self.values[node.id]) if node.id in self.values else node

    def fold(self, node):
        self.generic_visit(node)
        children = node.values if isinstance(node, ast.BoolOp) else [node.left, *node.comparators]
        if all(isinstance(f, ast.Constant) for f in children):
            return ast.Constant(eval(ast.unparse(node)))
        return node

    visit_BoolOp = visit_Compare = fold

    def choose(self, node):
        self.generic_visit(node)
        if isinstance(node.test, ast.Constant):
            return node.body if node.test.value else node.orelse
        return node

    visit_If = visit_IfExp = choose


def specialise(new_name, **values):
    function = ast.parse(SOURCE).body[0]
    function.name = new_name
    function.args = ast.arguments([], [ast.arg("name")], None, [], [], None, [])
    body = []
    for node in function.body:
        new_node = Fix(values).visit(node)
        body += new_node if isinstance(new_node, list) else [new_node]
    function.body = body
    return ast.unparse(ast.fix_missing_locations(function))


notice = specialise("notice", kind="notice", short=False, with_date=True)
congrats = specialise("congrats", kind="congrats", short=True, with_date=False)
print(notice, congrats, sep="\n\n")
home = {}
exec("\n".join([SOURCE, notice, congrats]), home)
for name in ["Rita", "", "Joe, the uncle"]:
    assert home["message"](name, "notice", with_date=True) == home["notice"](name)
    assert home["message"](name, "congrats", short=True) == home["congrats"](name)
print("\nsame texts for the names tested")
```

Notice what is left: no `if` at all. The two functions came out of the original without anyone rewriting a sentence, and they are still ugly. `"Hello" + f", {name}"` calls for a tidy-up, which comes later, in a separate step ([aula:passos]).

::: teorema When specialising is safe
Let $A(x, c)$ be a function in which $c$ is only read (never given a new value) and let $c_0$ be an immutable constant. If $A'(x)$ results from replacing reads of $c$ with $c_0$, working out pure expressions made only of constants and replacing each `if` with a constant condition by the chosen branch, then $A'(x)$ and $A(x, c_0)$ have the same result and the same effects for every $x$.
:::

::: demonstracao
Compare the two runs step by step. Reading $c$ in $A(x,c_0)$ gives $c_0$, which is what is written in $A'$. A pure expression made of constants always gives the same value and has no effect, so working it out earlier changes nothing. In an `if` whose condition is always true, the original run always enters the first branch, which is what stayed in $A'$; the false case is the same. Every remaining step is the same statement on the same state. By induction on the number of steps, the states match.
:::

The hypothesis "only read" does real work. If the body contains `with_date = with_date or urgent`, replacing the name with a constant produces invalid or wrong code. So does the hypothesis "immutable": a list passed as an option can change halfway through.

And there is a trap the theorem does not cover, because it lies in the other half of the operation. Copying the body into the call also replaces the **arguments**.

```python rodar
def double(x):
    return x + x


queue = iter([10, 20, 30])
print("calling:", double(next(queue)))

queue = iter([10, 20, 30])
print("copied text:", next(queue) + next(queue))

queue = iter([10, 20, 30])
x = next(queue)
print("with a local name:", x + x)
```

The call evaluates `next(queue)` once and uses the value twice. The copied text evaluates it twice and consumes two items. That is why the mechanical step is: give each argument a local name, copy the body, simplify. Editor tools usually do this. By hand, it is the most common slip.

## Who already makes this move
Silva, Tsantalis and Valente asked developers on GitHub, soon after the commit, why they had refactored. For extracting a function, the most frequent reason was to reuse a piece of code (43 answers), and removing repetition appeared 14 times [@silva2016, p. 6]. For the opposite move, bringing the body back to the caller, there were 13 answers about a function that was unnecessary or had become trivial, 2 about a caller that had become trivial and 1 about readability [@silva2016, p. 7].

Nobody in their list said "the abstraction was wrong". The case may be rare. People may describe it in other words, or the way back may not be taken. The study does not let us choose between these readings, and the size of the group (16 answers about bringing the body back) calls for caution.

# quebre
## The mirror-image defect: the rule that lives in two places
The case in the lesson showed two subjects in one function. The opposite breaks too, and is the reason repetition has a bad name.

```python rodar
def shop_fee(price):
    return round(price * 0.12, 2)


def site_fee(price):
    return round(price * 0.10, 2)


different = [v for v in range(0, 60, 10) if shop_fee(v) != site_fee(v)]
print("prices where the same rule gives different answers:", different)
```

Someone lowered the fee on the site and did not know about the shop. Each function, on its own, is right. The defect is in the relation between them, which is written nowhere. Anyone who splits a single rule after reading only half of this lesson will produce exactly that.

## What studies say about copies and defects
::: debate Do copies cause defects?
**Yes, when they diverge by accident.** Juergens and colleagues examined five systems with their own developers, in one of them only by sample. Of the 1,427 clone groups, 724 had differences between the copies. Among these, 203 had unintended differences, and 107 were defects [@juergens2009, p. 8]. One in every two unintended divergences was a defect.

**Rarely, for most clones.** Göde and Koschke followed the evolution of clones in mature projects. Most hardly ever change, and unintended inconsistent changes are few [@gode2011].

**Clones appear less in fixes than in the rest of the code.** Rahman, Bird and Devanbu matched four C projects with their defect records. Close to 80% of the defects, or more, involved no cloned line at all. The share of clones in the repaired code was smaller than in the whole project [@rahman2010, p. 5 and 6].

**It depends on who looks after them.** Wagner and colleagues studied three systems of one German company. Of the type 3 copies that changed, 85% changed along with their siblings [@wagner2016, p. 7]. In the system where the team neither looked for copies when fixing nor discussed the reach of changes beforehand, 7 of the 21 groups had defects. In the other two, 3 of 86 did [@wagner2016, p. 7 and 8].
:::

The four results fit together, because they answer questions with different denominators. Juergens starts from clones that have *already diverged* and asks how many are wrong. Göde starts from *all* the clones and asks how many change. Rahman starts from the *defects* and asks how many touch clones. A serious, rare illness produces all three numbers. Wagner and colleagues reach a similar conclusion: the contradiction would lie more in the interpretation than in the studies [@wagner2016, p. 10].

There is a further factor, awareness. In Juergens's Cobol system, the share of unintended divergences was the smallest (10%, against 29% to 37% in the others). The people who maintained it looked for copies as a matter of routine before changing anything [@juergens2009, p. 8 and 9]. When somebody did diverge by accident, the chance of a defect was similar to that of the others.

Rahman also brings a strange result: groups with more than three copies had **fewer** defective lines per cloned line than smaller groups [@rahman2010, p. 6]. Before concluding that copying a lot protects you, read the authors' caveat: someone who repairs the same fault in several copies, in separate commits, may not record them all as fixes, and that would lower the number artificially. The projects are open source, and the relation measured does not prove a cause [@rahman2010, p. 6, 8 and 9].

Two cautions about the sums. In Juergens's study, the density of 48.1 defects per thousand lines is the simple average of the five systems [@juergens2009, p. 8]. Adding up defects and lines from the same table gives $107/3.371 \approx 31.7$. That sum belongs to this lesson. The authors compare with a range of 0.1 to 50 from the literature and acknowledge that they could not measure the density of the systems themselves [@juergens2009, p. 9].

In Wagner's, the text states that 17% of the type 3 groups had a recorded defect. The table shows 10 groups with defects out of 107, or 9.3%; the simple average of the three systems would give 13.7%. The value 17% matches $10/58$, which is another question: the share of type 3 among the defective groups [@wagner2016, p. 7]. This reading of the table is the lesson's, and the authors have not confirmed it. Whatever the explanation, these are ten cases, and a percentage of ten cases does not support a policy.

## When options become the project's language
The function in the lesson has three options. What happens with thousands? C programs use `#ifdef` to include or remove pieces before compilation, and each macro is a yes-or-no option that runs right through the code. In the Linux kernel, more than 12 thousand macros decide what is compiled [@medeiros2015, p. 1002].

Medeiros and colleagues, from universities in Campina Grande, Alagoas, Pittsburgh and Darmstadt, interviewed 40 people who program this way and then consulted another 202. In the second group, 67% consider defects linked to these options easier to introduce than others, and 74% consider them harder to find [@medeiros2015, p. 1000]. Many said they test few combinations, and some only the one on their own machine, and that they count on users to discover the rest [@medeiros2015, p. 1013 and 1014].

And they still go on using it, for a reason this lesson has to respect: the variation is real. The program has to run on different systems, and people see no other feature of the language that replaces the mechanism completely [@medeiros2015, p. 1011]. The slack is still there, with no owner and no test. What changes is that some of the combinations do have someone asking for them. A way out preferred in 60% of the answers is to move the variable functionality into files or functions of its own [@medeiros2015, p. 1011], which is Fowler's advice on a larger scale.

The answers come from those who chose to answer: 202 out of 3,091 invitations, or 6.5% [@medeiros2015, p. 1005]. They are perceptions, not counts of defects.

## Extracting early is wasteful too
Kim and colleagues rebuilt the history of the clones in two Java programs of about 20 thousand lines each. In one of them, 37% of the clone lineages vanished within five versions; in the other, 31% [@kim2005, p. 6]. Among those that vanished, 26% to 34% ended because the copies went different ways [@kim2005, p. 6 and 7]. Anyone who had joined those copies on day one would have had to split them.

The same study brings the opposite difficulty. Many clones could not be removed with the usual refactorings: 64% of the lineages in one program and 49% in the other were of that kind, and the share grew among those that lasted and changed together [@kim2005, p. 7]. Part of this was a limit of the Java of the day. The authors warn that the programs are small and maintained by few people [@kim2005, p. 9].

## A copy is not always carelessness, and the judge is a person
Kapser and Godfrey classified samples of clones from two C programs of a little over 300 thousand lines each. They considered 71% and 42% good in Apache, and 33% and 57% in Gnumeric, depending on the minimum clone size [@kapser2008, p. 35]. The figure of 71% travels alone, and it is the largest of the four.

More useful than the total is the breakdown by kind. Adding up the four samples, all 23 forking clones (platform and experiment) were considered good. Among the 79 that changed only names and values, 57 were considered harmful, or 72% [@kapser2008, p. 29 and 30]. The sums belong to this lesson. The rule that shows beneath the numbers is the one about requirements: copies that serve different external worlds were acquitted, and copies that only swapped a parameter were condemned. The result does not confirm the rule independently, because it was part of the judge's criteria.

The limitation that weighs most is stated by them: a single expert judged, and he is an author of the article [@kapser2008, p. 39 and 40]. The result shows that defensible copies exist in respected programs. It does not measure how many exist in yours.

## Three Brazilian works and what each one adds
For 13 months, Barbosa followed the customisation classes of a product line used in several countries, with more than 140 recorded tasks [@barbosa2018, abstract]. Among development tasks, those that touched cloned code took 720 minutes on average, against 238.8 for those that did not [@barbosa2018, p. 81]. It is the figure in this lesson closest to the cost $n(e+v)$ of the model. It does not prove the cause: large tasks are more likely to run into a clone, and it is a single project, as the author records [@barbosa2018, p. 86]. In the same project, the rate of copying between versions fell from 87% to 72% in a year, because each version became more specific [@barbosa2018, p. 82]. The copies were turning into different things.

Within a single organisation, Torres compared seven systems in Java with seven in PL/SQL. The average share of cloned lines was 19.54% in Java and 11.20% in PL/SQL [@torres2016, p. 46 and 47]. A language with more resources for abstraction did not guarantee less copying. The teams were different, and the PL/SQL one had lower turnover [@torres2016, p. 48], so the comparison mixes language and experience.

Paulo Sobrinho studied how copies, large classes and complex classes appear together. When a class is both large and complex, its clones are predominantly internal [@paulosobrinho2019]. In that case, the copy may be a symptom of size, and extracting a shared function would treat the symptom.

## The shared piece has an author, and leaving it sounds like criticism
The threshold of common changes says when to separate. It doesn't say how to talk to someone who spent years building the piece you want to leave. The insurance company and the people below are fictional, and the numbers were made up to fit the lesson's model.

`Application` is the form shared by five insurance products: car, home, life, pets and travel. Ofélia created it for the first three. They never had a registration error again, and her promotion cited that work. Today the piece has 14 options.

Teodoro looks after pet insurance. Each of his changes takes 11 days, because all five products have to be tested again. He opens the meeting by saying: "this component has turned into a monster". Ofélia answers: "without it, you'd have the errors the others have already solved". The conversation ends there.

### The same sum, done twice
There were 30 changes in the past year. Six applied to everyone. Eighteen concerned only pets or travel, and six, one of the first three. Use the costs from this lesson's model ($e=2$, $v=1$, $g=4$, $r=3$):

| Group | Common changes | Threshold $f^*$ | What the sum says |
|---|---|---|---|
| All five together | 6 in 30, $f = 0.20$ | $8/28 \approx 0.29$ | separate |
| Car, home and life | 6 in 12, $f = 0.50$ | $6/16 \approx 0.38$ | keep together |

Ofélia is right about the products she built the piece for. Teodoro is right about the ones that came in later. They were arguing about one piece, and there were two situations.

### Why she sees it as better, and he sees it as worse
Michael Norton, Daniel Mochon and Dan Ariely asked some people to assemble a storage box and others to inspect one already assembled. Those who built it offered 63% more for it [@norton2011, p. 8 of the manuscript]. With folded paper, those who did the folding valued their own piece at nearly five times what others would pay for it [@norton2011, p. 10 of the manuscript]. And they expected others to agree. When people took apart what they had made, the difference was no longer significant [@norton2011, p. 13 of the manuscript].

These are cheap objects, assembled in minutes by students, and the authors themselves leave open what happens with expensive things. Taking this to three years of code is our inference. It is good for one thing: remembering that Ofélia needs no bad faith to find evident a value that others don't see.

The mirror image has a name too. "Not invented here" is the negative attitude towards whatever came from outside. David Antons and Frank Piller observe that the idea is much cited and poorly understood [@antons2015]. We read the abstract. Ask Teodoro which of the 14 options he knows. He uses three, and has never opened the others. "Monster" was, in part, distance.

### Leaving without taking what belonged to everyone
Of the six common changes, four were to the text giving consent for the use of personal data, which the legal department decides. That is a single rule, and copying it would be the mirror-image defect. The proposal is this: pets and travel get short forms of their own. Car, home and life stay in the piece, which loses the nine options only those two used. The consent text becomes a small function, called by all three forms.

The price isn't the same for everyone. Teodoro now answers for his own registration errors, without the protection he was criticising, and writes the tests he didn't have. The year's other two common changes, to address validation, will have to be made in three places, with the risk of forgetting one. Ofélia sees the piece fall from five products to three. That is no small matter, because someone counted "five" when they promoted her.

Whoever leads can do one thing for her without embellishment: record what the piece solved and with what number. She herself writes down the reasons for each option that goes, because she is the only one who knows them. If the split is told as "we fixed Ofélia's mistake", nobody will ever build anything shared in that company again.

::: exercicio Open the conversation again
Teodoro is going to see Ofélia after the bad meeting. Write what he says, in up to six sentences.
:::
::: solucao
One version: "Ofélia, I called the piece a monster and I didn't know even half of it. I did the year's sum: for car, home and life, half the changes are common, and it pays for itself. For pets and travel almost nothing is common, and each change of mine costs all five of us 11 days. I'd like to take my two out and leave the consent text in one place. I want to go through with you what I'd lose without noticing: what error did this piece prevent that I would go back to making? If the sum is wrong, show me where."

**Marking, from 0 to 5.** Takes back the word, and not the problem (1). Shows with numbers where the piece works and where it doesn't (1). Says which rule stays shared (1). Asks something only she knows and whose answer could change the plan (2). Praise without a fact, said to soften her up, loses a mark: she will notice.
:::

**One step up.** A principal reviews the shared piece once a year with a question agreed from the start: who should leave? That way, leaving stops being rebellion. Iolanda, the director, had on her dashboard the number of "products using the component", with a target to raise it. It was that target that put pets and travel in there. Ofélia was defending the piece, and also the number she had been asked for.

## Where Metz's argument stops
Metz's essay describes a pattern that many people recognise. It offers no count, no comparison group and no criterion for telling, from outside, that an abstraction "is wrong". She attributes the difficulty of going back to the cost already spent, which weighs on the decision although it should not [@metz2016]. It is a plausible hypothesis about people. In the sources read, this lesson did not find a test of it with code.

The experiment that comes closest compared abstracting with editing linked copies. Thirteen Berkeley students took on average 13 minutes and 6 seconds to turn two pieces into a function, and 22 seconds to link the copies in an editor that passed changes along [@toomim2005, p. 5]. The task was short, nobody tested the code, and the standard deviation of the first group was over 9 minutes. The number shows that abstracting has a real initial cost. It does not say who would be better off a year later.

::: limite What cannot be claimed
The sources of this lesson measure copies, defects, task times and configuration options. None directly measures "the cost of wrong abstractions in production". The link between them is an argument, and the model in the part "Watch it run" is a way of leaving it in plain view, with every assumption exposed.
:::

# agora
The exercises get harder as you go. Try each one before opening the solution.

::: exercicio Four pairs
For each pair, say whether the text is alike, whether the reason to change is the same and what you would do.
1. Two screens validate a national insurance number with the same twelve-line piece of code.
2. The library's return date and the use-by date of a yoghurt: "date plus 14 days".
3. The fare in the app is `base * 0.5`. In the council's report, it is `base - base / 2`.
4. Two tests build the same sample user, in three lines.
:::

::: solucao
1. Text alike, same motive: the rule for the number has a single owner. Join.
2. Text alike, different motives: the library can move to 21 days without consulting the yoghurt. Leave apart.
3. Text different, same motive: it is the half fare. This is the dangerous case. Join, or write a test that compares the two.
4. It depends on $f$. If the tests always need the same user, a function helps. If each test will want a different detail, the function will gain options. Three repeated lines in a test have one advantage: the reader sees the data without going anywhere else.
:::

::: exercicio The slack sum
A function has 5 yes-or-no options and one parameter with 3 values. There are 4 calls in the program, all different. (a) How many combinations does it accept, and what is the slack? (b) Two options only have an effect when the parameter has the first value. How many distinct behaviours are there, at most?
:::

::: solucao
(a) $2^5 \times 3 = 96$ combinations; the slack has 92.
(b) With the first value, all 5 options count: 32 behaviours. With each of the other two values, only 3 options count: 8 each. At most $32 + 8 + 8 = 48$. The other 48 combinations are different ways of asking for something you could already ask for. They confuse and add nothing.
:::

::: exercicio Deciding with the model
Three screens repeat the calculation of a fine. Editing costs 2, checking a use costs 3, forgetting a copy has an expected loss of 1 and adding an option costs 4. In the history, 2 out of 6 changes were common. (a) Work out $f^*$. (b) What does the model recommend? (c) The team writes automated tests and the cost of checking falls to 0.5. Does the recommendation change?
:::

::: solucao
(a) $f^* = \frac{2 \cdot 3 + 4}{2(2+3+1) + 4} = \frac{10}{16} = 0.625$.
(b) The observed share is $2/6 \approx 0.33$, below the threshold. The model recommends keeping them separate.
(c)
$$ f^* = \frac{2 \cdot 0.5 + 4}{2(2+0.5+1)+4} = \frac{5}{11} \approx 0.45. $$
The threshold fell and is still above 0.33. The recommendation stands, with less room to spare. With six observations, the uncertainty about $f$ is large: by the beta formula, the chance that $f$ is above $5/11$ is about 31%.
:::

::: exercicio A template with a repeated hole
Work out by hand the most specific template of `max(a, b) - a` and `max(c, d) - c`, and then that of `max(a, b) - a` and `max(c, d) - d`. What changes between the two, and why does it matter to someone extracting a function?
:::

::: solucao
In the first pair, the children are $(a,c)$, $(b,d)$ and $(a,c)$ again. The repeated pair receives the same name: `max(H1, H2) - H1`. That is 2 parameters. In the second, the pairs are $(a,c)$, $(b,d)$ and $(a,d)$, all different: `max(H1, H2) - H3`, with 3 parameters. Anyone who extracts the second case with 2 parameters introduces a defect. The repeated name of a hole holds a constraint, "these two are the same value", and an extra parameter is the sign that the constraint does not exist.
:::

::: exercicio When to go back (qualifying-exam level)
A single function starts with no options. Each particular change adds an option, and the $j$-th change costs $a + bj$, because the earlier options have to be understood ($a, b > 0$). Separating costs $s$ once, and from then on each change costs $c$, with $c > a$. (a) Prove that, for any $s$, there is a number of changes beyond which separating at the start would have been cheaper. (b) Suppose you have already made $k$ changes to the single function and that the cost $s$ does not depend on $k$. When is it worth separating **now**, if $h$ more changes are coming? (c) Where does what has already been spent come in, or not come in?
:::

::: solucao
(a) The accumulated cost of the single function is $\sum_{j=1}^{k}(a+bj) = ak + \frac{b\,k(k+1)}{2}$. That of separating at the start is $s + ck$. The difference, $\frac{b}{2}k^2 + \left(a + \frac{b}{2} - c\right)k - s$, has a positive coefficient in $k^2$ and tends to infinity. So it is positive for every large enough $k$.

(b) Carrying on costs
$$ \sum_{j=k+1}^{k+h}(a+bj) = ah + b\left(kh + \frac{h(h+1)}{2}\right). $$
Separating costs $s + ch$. It is worth separating when
$$ b\left(k + \frac{h+1}{2}\right) + a - c > \frac{s}{h}. $$
On the left is how much more each future change costs, on average, in the single function. On the right, the cost of separating divided by the future changes.

(c) The sum of the $k$ changes already made does not appear in the inequality. The $k$ appears only because it determines how hard the function is today. This is the algebraic form of Metz's advice: what was spent is not an argument, and the state the code has reached is. The exercise also shows a case where going back is wrong: with a small $h$, $s/h$ is large. An ugly function that hardly ever changes can stay where it is.

The program uses $a=2$, $b=1$, $c=4$ and $s=12$, which are invented numbers.

```python rodar
def accumulated(k, a, b):
    return sum(a + b * j for j in range(1, k + 1))


a, b, c, s = 2, 1, 4, 12
for k in range(1, 9):
    single, back = accumulated(k, a, b), s + c * k
    print(k, single, back, "going back would have cost less" if back < single else "")
```
:::

```svg alt="Chart of cumulative cost: the single function starts at zero and climbs faster and faster; separating at the start begins at 12 and climbs in a straight line; the two cross between the sixth and seventh change" legenda="Solid line, the single function. Dashed, the separation made on day one. The single function wins for a long time, which is why nobody notices when it is time to go back."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M50 24V220H386" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 176.8L378 61.599999999999994" stroke="#34d399" stroke-width="4" stroke-dasharray="9 5" fill="none"/><path d="M50.0 220.0L54.1 219.1L58.2 218.1L62.3 217.1L66.4 216.1L70.5 215.1L74.6 214.0L78.7 212.8L82.8 211.6L86.9 210.4L91.0 209.2L95.1 207.9L99.2 206.6L103.3 205.3L107.4 203.9L111.5 202.4L115.6 201.0L119.7 199.5L123.8 198.0L127.9 196.4L132.0 194.8L136.1 193.2L140.2 191.5L144.3 189.8L148.4 188.0L152.5 186.2L156.6 184.4L160.7 182.6L164.8 180.7L168.9 178.8L173.0 176.8L177.1 174.8L181.2 172.8L185.3 170.7L189.4 168.6L193.5 166.4L197.6 164.3L201.7 162.1L205.8 159.8L209.9 157.5L214.0 155.2L218.1 152.8L222.2 150.4L226.3 148.0L230.4 145.6L234.5 143.1L238.6 140.5L242.7 137.9L246.8 135.3L250.9 132.7L255.0 130.0L259.1 127.3L263.2 124.5L267.3 121.7L271.4 118.9L275.5 116.0L279.6 113.2L283.7 110.2L287.8 107.2L291.9 104.2L296.0 101.2L300.1 98.1L304.2 95.0L308.3 91.9L312.4 88.7L316.5 85.4L320.6 82.2L324.7 78.9L328.8 75.6L332.9 72.2L337.0 68.8L341.1 65.4L345.2 61.9L349.3 58.4L353.4 54.8L357.5 51.2L361.6 47.6L365.7 44.0L369.8 40.3L373.9 36.6L378.0 32.8" fill="none" stroke="#fb8b8b" stroke-width="4"/><text x="50" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="132" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="214" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="296" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="378" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="42" y="225" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="42" y="153" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="42" y="81" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><circle cx="321.6" cy="81.4" r="8" fill="none" stroke="#facc15" stroke-width="3"/><text x="62" y="106" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">separate at the start</text><text x="220" y="191.2" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">single function</text><text x="307.562" y="73.422" font-size="15" fill="#facc15" text-anchor="end">break even</text><text x="216" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">changes to one case</text><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 220.0L54.1 219.1L58.2 218.1L62.3 217.1L66.4 216.1L70.5 215.1L74.6 214.0L78.7 212.8L82.8 211.6L86.9 210.4L91.0 209.2L95.1 207.9L99.2 206.6L103.3 205.3L107.4 203.9L111.5 202.4L115.6 201.0L119.7 199.5L123.8 198.0L127.9 196.4L132.0 194.8L136.1 193.2L140.2 191.5L144.3 189.8L148.4 188.0L152.5 186.2L156.6 184.4L160.7 182.6L164.8 180.7L168.9 178.8L173.0 176.8L177.1 174.8L181.2 172.8L185.3 170.7L189.4 168.6L193.5 166.4L197.6 164.3L201.7 162.1L205.8 159.8L209.9 157.5L214.0 155.2L218.1 152.8L222.2 150.4L226.3 148.0L230.4 145.6L234.5 143.1L238.6 140.5L242.7 137.9L246.8 135.3L250.9 132.7L255.0 130.0L259.1 127.3L263.2 124.5L267.3 121.7L271.4 118.9L275.5 116.0L279.6 113.2L283.7 110.2L287.8 107.2L291.9 104.2L296.0 101.2L300.1 98.1L304.2 95.0L308.3 91.9L312.4 88.7L316.5 85.4L320.6 82.2L324.7 78.9L328.8 75.6L332.9 72.2L337.0 68.8L341.1 65.4L345.2 61.9L349.3 58.4L353.4 54.8L357.5 51.2L361.6 47.6L365.7 44.0L369.8 40.3L373.9 36.6L378.0 32.8"/></circle></svg>
```

::: experimento A research plan for one afternoon
**Question.** In your repository, do functions with yes-or-no options receive more particular changes than common ones?

**Method.** List the functions with at least two Boolean parameters and at least three calls. For each one, read the commits that touched it (`git log -L`). Classify each change as common or particular, *without* looking at the number of options. Ask another person to classify a quarter of the sample, and compare.

**Measure.** The share of common changes per function, with the interval of the beta distribution, and the agreement between the two people.

**Threats.** Functions that have already been split do not appear, and they are precisely the worst ones. Commits mix subjects. The person classifying knows the code and may remember the story.

**What would change the conclusion.** If the functions full of options have a high share of common changes, counting options is a poor sign of the wrong abstraction in your context, and this lesson's advice needs revising there.
:::

# lembrar
## The question has a new author: there is now code nobody copied by hand
Coding agents produce new code in quantity, and repetition is back at the centre. Three studies from 2026 use the same set of data, AIDev, and seem to say opposite things.

::: debate Do agents repeat more?
**Huang and colleagues: yes, in the logic.** They compared changes made by agents and by people in one Python repository. The measure of semantic redundancy was 0.2867 for agents and 0.1532 for people. The people who reviewed the code reacted to the agents' work with more neutral or positive emotions [@huang2026, p. 3].

**Sousa and colleagues: most copies come from people.** In six projects with balanced participation, 85.71% of the 350 clone lineages were born in human contributions, and 14.29% in contributions by agents. In the lineages created by agents, 89% of the content changes were made by people [@sousa2026, p. 3 and 4].

**Uchoa and colleagues: when they appear, they stay.** Among 7,851 contributions by agents, 497 contained clones [@uchoa2026, p. 1]. Those that recurred across commits tended to reach the main code [@uchoa2026, p. 4].
:::

The instruments explain part of the difference. Sousa and Uchoa used a detector that compares the structure of the text. Huang looked for functions with the same role written in another way, which that detector does not find. If agents rewrite instead of copying, the two results are compatible. That is a hypothesis of this lesson, and it can be tested: apply both measures to the same repository.

The limits are serious. The redundancy measure was calculated in a single repository [@huang2026, p. 4]. In Sousa's study, one project holds 74% of the lineages created by agents [@sousa2026, p. 3].

For this lesson, the point is another. The dangerous row of the table in the part "The idea", *text different and same motive*, may become more common. Against it, looking for similar pieces of code does not help.

## Open problems
::: aberto Finding the same decision written in two ways
**Question.** How can we locate pieces with the same reason to change when the text is different? Huang and colleagues state that existing tools are not effective for semantic clones in this setting [@huang2026, p. 4].
**Method.** Combine likeness of meaning with history: pairs that are alike in function *and* change together.
**Data.** Long-lived repositories, with pairs labelled by those who maintain them.
**Threat.** Pairs that should have changed together and did not look independent in the history. The defect hides the evidence.
:::

::: aberto A library that looks ahead
**Question.** Library learning chooses abstractions by how much they compress existing programs. Would choosing by how much they would save in the following changes give different libraries?
**Method.** Extract abstractions from last year's version by both criteria and measure how many lines each one would have forced people to change since.
**Data.** The history of projects with many small commits.
**Threat.** The real history was shaped by the structure that existed. With another structure, the requests would have become other changes.
The published evaluation of Stitch measures quality by compression [@bowers2023, p. 1]. If a work using the change criterion already exists, this search did not find it.
:::

::: aberto When defects in copies justify the watch
Wagner and colleagues end with an unanswered question: does the rate of defects in type 3 clones justify using them as a clue for finding defects? [@wagner2016, p. 1]. Answering calls for the cost of examining a clone, and not only the chance that it is wrong. A study would have to record reviewers' time and compare it with the review of randomly drawn pieces.
:::

## What would make this lesson change its mind
The lesson defends three claims, of different strengths.

**A shared shape is not evidence of a shared motive.** This is proved, in the precise sense of the template theorem. No data changes it.

**The decision depends on the share of common changes, the cost of checking and the number of uses.** This follows from a model. It would change if the assumptions failed badly: for example, if altering a single function did *not* force you to check every use, as happens when types or tests guarantee it.

**When in doubt between two cases, waiting tends to be better.** This is the weakest. It rests on the model, on the share of clones that vanish early in two small programs and on the experience of professionals. A study that followed teams for years and showed that copies left for later are rarely joined in time would bring it down.
