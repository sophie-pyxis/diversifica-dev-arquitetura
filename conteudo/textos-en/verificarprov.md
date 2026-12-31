# ideia
## Verifying a capacity means building an argument that survives a doubt
*Readings made on 30 December 2026, for study. Nothing here is legal advice. The list and its interpretation are to be confirmed with the legal, security and compliance teams of your institution.*

The first pass tied each item to a piece of evidence. What remains is to look at what lies **between** the two. Ipê's folder had a genuine certificate in item `d`, and the item was still open. The paper existed. The claim existed. What did not exist was the bridge: a reason for that paper to support that sentence.

People who design aircraft and power plants treat that bridge as a piece of engineering. Its name is an **assurance case**: a claim about the system, an argument and the evidence it rests on. Robin Bloomfield and John Rushby propose being more demanding at each step. It is not enough for the evidence to support the claim. It must **discriminate** between the claim and its opposite [@bloomfield2021, p. 1]. A leaflet that every company would publish, good or bad, supports everything and discriminates nothing.

::: definicao Assessment line, in this lesson
Four fields that travel together: the **claim**, with its service, region and period; the **evidence**; the **bridge**, a sentence saying why this evidence supports this claim; and the **doubt**, the fact that would bring the line down if it turned up.
:::

The fourth field is the one almost no folder has. The two authors call these doubts *defeaters* and separate two types. One cuts the bridge: the evidence is true, but does not reach the claim. The other hits head-on: there is a fact that contradicts what is claimed [@bloomfield2021, p. 3]. The certificate for the wrong service is of the first type. A recovery that failed in March is of the second. The first is solved with another paper. The second, only with a repair.

| Item | Evidence in Ipê's folder | Bridge | Doubt that brings it down |
|---|---|---|---|
| `c`, recovery | restore done by Tomás | the data restored was ours, in the service we are going to contract | the copy was of another size, or from another region |
| `d`, certification | certificate for the email service | there is none | the scope is another service |
| `h`, access | review of the permissions | we looked at who reads the applications | the provider's own people are missing |

The third row had been approved. Writing the doubt reopened the question. That is what it is for, and that is why it is uncomfortable.

They give a stopping rule that helps anyone with a deadline. A case is good when the known doubts have been examined and there was a conscious decision about each. A doubt that remains and was accepted does not bring it down. What brings it down is the doubt nobody looked for, or the one somebody knew about and did not mention [@bloomfield2021, p. 2].

## Eight letters hold fourteen claims
Article 12 lists the capacities from `a` to `h`, and the count is deceptive. Several letters join things that call for different evidence. The partition below is the lesson's own, made on the official text [@cmn4893, art. 12, II].

| Letter | Claims inside it | How many |
|---|---|---|
| `a` | complies with legislation; complies with regulation | 2 |
| `b` | the institution has access to the data | 1 |
| `c` | confidentiality; integrity; availability; recovery | 4 |
| `d` | adheres to the certifications **required by the institution** | 1 |
| `e` | the institution has access to independent audit reports | 1 |
| `f` | provides information; provides management resources | 2 |
| `g` | identifies customers' data; segregates that data | 2 |
| `h` | access controls are of good quality | 1 |

That makes fourteen. Letter `c` alone has four, and a successful restore answers one of them, perhaps two. Whoever marks `c` as proved after one test got the letter right and three claims wrong.

Go back to the first pass's question: six of the eight items were proved. Counting claims, it is eight of fourteen. Nobody was wrong before; the yardstick got finer. **The size of the line decides what the "yes" can hide.**

```svg alt="Eight rows, from a to h, with one to four boxes each; in the first pass's folder, eight of the fourteen boxes have evidence" legenda="Each box is a claim. Green with a tick: there is evidence in the first pass's folder. Hollow with a question mark: not yet. Letter c looked ready and has three open boxes."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Six ready letters become eight boxes</text><text x="24" y="62" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">a</text><rect x="46" y="44" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="67" y="62" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><rect x="96" y="44" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="117" y="62" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><text x="386" y="62" font-size="15" fill="#a9b7c6" text-anchor="end">laws and rules</text><text x="24" y="94" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">b</text><rect x="46" y="76" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="67" y="94" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><text x="386" y="94" font-size="15" fill="#a9b7c6" text-anchor="end">access to data</text><text x="24" y="126" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">c</text><rect x="46" y="108" width="42" height="24" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="67" y="126" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><rect x="96" y="108" width="42" height="24" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="117" y="126" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><rect x="146" y="108" width="42" height="24" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="167" y="126" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><rect x="196" y="108" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="217" y="126" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><text x="386" y="126" font-size="15" fill="#a9b7c6" text-anchor="end">protection</text><text x="24" y="158" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">d</text><rect x="46" y="140" width="42" height="24" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="67" y="158" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="386" y="158" font-size="15" fill="#a9b7c6" text-anchor="end">certification</text><text x="24" y="190" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">e</text><rect x="46" y="172" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="67" y="190" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><text x="386" y="190" font-size="15" fill="#a9b7c6" text-anchor="end">audit</text><text x="24" y="222" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">f</text><rect x="46" y="204" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="67" y="222" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><rect x="96" y="204" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="117" y="222" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><text x="386" y="222" font-size="15" fill="#a9b7c6" text-anchor="end">monitoring</text><text x="24" y="254" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">g</text><rect x="46" y="236" width="42" height="24" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="67" y="254" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><rect x="96" y="236" width="42" height="24" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="117" y="254" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="386" y="254" font-size="15" fill="#a9b7c6" text-anchor="end">customers</text><text x="24" y="286" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">h</text><rect x="46" y="268" width="42" height="24" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="67" y="286" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">✓</text><text x="386" y="286" font-size="15" fill="#a9b7c6" text-anchor="end">access</text><text x="200" y="322" font-size="15" fill="#e6edf3" text-anchor="middle">eight of fourteen, with a finer yardstick</text></svg>
```

## Two letters say something else when read slowly
**Letter `d` begins at home.** It speaks of adherence to certifications *required by the institution*. If Ipê required none, the item has nothing to verify, and a gold seal in the folder answers a question nobody asked. Before chasing the certificate, someone must have written down which one, what for and with what scope. The Central Bank may come to require certifications by rule [@cmn4893, art. 24, II].

**Letter `g` has more than one reading.** The text asks for "the identification and segregation of the data of the institution's customers". Segregation from what? Three answers fit:

1. from the data of **other companies** using the same provider;
2. from the **provider's own** data and from what it uses to operate;
3. from **the rest of the institution's data**, such as payroll and tests.

The first pass worked with the first, which is the most common concern in cloud. The word *identification* also points another way: knowing, at any moment, which records belong to customers and where they are. If the Central Bank, or a person running the institution in a crisis, asks for the customers' data, can it be handed over without dragging the rest along? The lesson recommends answering all three, and confirming with the lawyers which of them the rule reaches.

## The list looks at the provider, and two paragraphs look at you
After letter `h` come four paragraphs that have no letter and so drop out of spreadsheets.

- **§ 1:** relevance is judged by criticality and sensitivity. That is the subject of [aula:cmn4893].
- **§ 2:** the procedures and the information from the assessment must be **documented**.
- **§ 3:** if the service is an application run over the internet, the provider needs controls that reduce the effect of failures when it releases **new versions**.
- **§ 4:** the institution must have the resources and skills to manage the service, including to **understand** what letter `f` delivers to it [@cmn4893, art. 12].

§ 3 ages your assessment in silence. A program that changes every week is a different program by the end of the year, and you tested January's. § 4 turns into a mirror: the most complete folder in the world proves nothing if the alert reaches an inbox with no owner.

## The list has been the same since 2018, and that says something
We compared article 12 of the first version of the rule, from April 2018, with today's. The text is **identical**, word for word [@cmn4658, art. 12]. Over that time, the same resolution gained detailed controls for networks, certificates and penetration tests. The assessment list did not gain a word.

There are two ways of reading the stability, and both are ours. In its favour: the list describes capacities, and not technologies, and so it does not age. "Recovering the data" made sense in 2018 and will in 2035. Against it: it does not ask things that became important along the way, such as how many of your other services depend on the same provider. "Line by line" shows what a newer foreign list added.

Either way, the consequence is the same. The rule gives the subjects. The **requirement** for each one, how many hours, what volume, which scope, is written by you, and must be reviewed even when the rule does not change.

## Capacity is a sentence about the future
"Verifying the capacity to ensure" sounds like looking at something that is there. It is not there. All the evidence available before the contract speaks of the past: a report on the previous half-year, a test from yesterday. The claim speaks of the next three years.

This does not make the assessment useless. It makes three distinctions compulsory:

| Type of sentence | Example | What it is worth |
|---|---|---|
| Past fact | "we restored 40,000 applications on 9 December" | evidence, with a date |
| Present state | "the nightly copy is switched on" | evidence until someone changes it |
| Promise | "we will be ready by the 19th" | an intention; it needs another date to become a fact |

A British bank found out the price of mixing the first with the third. The letter it received is in "Break it on purpose".

## What fits here, and what belongs to the neighbours
[aula:duedil] teaches how to check any supplier: how far to trust a seal, in what order to ask, how to read an audit report and the company's accounts. We will not repeat it. Here the subject is the **rule's list**, opened item by item, and what keeps a line of it standing. The contract that follows is in [aula:contratonuvem]; the general link between requirement and evidence, in [aula:controleevidencia]; and who cannot assess their own work, in [aula:tresLinhas].

# imagine
## The hall's permit gets the address right and hides the party
**Where it is right.** The stamp is genuine, and the question is still unanswered. The story separates the false paper, which is rare, from the right paper in the wrong place, which is common. And it reminds you that a good kitchen does not open an emergency exit.

**Where it misleads.** A hall stands still between the inspection and the party. A cloud service changes version the night before. The permit is also given by someone who gains nothing from the party, while many of the papers in a folder were commissioned by the owner of the hall.

**What it hides.** First, **your part**: the hall may have two exits, and the one stacking chairs in front of them is you. Then, **the other halls in the building**: the wall of Hall B may be solid and the alarm a single one for everybody. Last, **the guests**. They read no permit at all. Someone said everything was in order, and they believed you.

# preveja
## Twenty-five tests without a single failure. How much does that guarantee?
The report says someone sampled 25 staff departures and that, in all 25, access was removed on time. No exceptions. Place a bet: what is the highest failure rate that still fits this result?

Intuition answers "almost zero". The sum answers **11.3%**. A provider that forgets the access of one person in every nine would still have a 5% chance of showing 25 clean cases.

::: teorema What fits behind a clean sample
In $n$ cases sampled independently, none failed. The highest failure rate $q$ not ruled out at 95% confidence is $q = 1 - 0.05^{1/n}$. For large $n$, it is close to $3/n$.
:::

::: demonstracao
If the true rate is $q$, the chance of $n$ cases with no failure is $(1-q)^n$. We rule out the rates for which that chance falls below 5%. The boundary satisfies $(1-q)^n = 0.05$, which gives the formula. Taking logarithms, $n \ln(1-q) = \ln 0.05 \approx -3.0$. For small $q$, $\ln(1-q) \approx -q$, and so $q \approx 3/n$.
:::

The approximation is well known in medicine, where someone may announce "no complications" after a few cases. Ernst Eypasch and colleagues reminded surgeons of it, with a warning: it serves when there are more than 30 cases [@eypasch1995]. We read the abstract.

```python rodar
from fractions import Fraction as F


def ceiling(n, confidence=0.95):
    """highest failure rate compatible with n clean tests"""
    return 1 - (1 - confidence) ** (1 / n)


def find(n, rate):
    """chance that n tests show at least one failure"""
    return 1 - (1 - F(rate)) ** n


print("clean tests   rate that still fits")
for n in (5, 25, 60, 300):
    print(f"{n:10} {ceiling(n):19.1%}")
print("if 2% of cases fail, does the sample show it?")
for n in (5, 25, 60, 300):
    print(f"{n:10} tests: {float(find(n, F(2, 100))):6.1%}")
```

The second half is the one that changes a meeting. If 2% of departures go wrong, a sample of 25 misses it 60% of the time. Whoever reads "no exceptions" has gained information and has not gained certainty. Two questions to the provider cost a line each: **how many cases were looked at, and how many were there?** Twenty-five out of thirty is almost everything. Twenty-five out of nine thousand is another story.

::: limite When the sum does not hold
The formula assumes random sampling. If the provider chose the 25 cases, the number says nothing about the others. It also assumes independent cases: 25 people who left on the same day through the same script are worth close to one. And, in a small group that was almost all examined, the rate that fits is lower than the formula says.
:::

## Is the provider that answers everything the safest?
Two companies receive the same list. The first, with twelve people, answers the hundred questions in four days, with three "we do not have that yet". The second, one of the largest in the world, sends the address of a portal. Predict which one your company will approve with less discussion.

In many houses, the second. Size plays the part of an answer. There is reason in this, and there is a trap. Large providers can offer an environment at least as robust as the one an institution would build alone [@fsi53, p. 6]. The same study notes that the customer may not have a complete view of their controls [@fsi53, p. 6], and that smaller institutions may lack the capacity for this assessment [@fsi53, p. 9]. "Large" speaks of what exists. It does not speak of what **you** checked.

Daniela Cruzes and Martin Jaatun interviewed eight security specialists in Norway about what a cloud customer wants to know. Among the themes: where the data is, who else takes part in the chain, what happens when several customers share an environment and how to leave [@cruzes2015, p. 34]. One of the people summed up the risk on the other side: a hundred pages could be written on the subject, and that would not help anyone who is not technical [@cruzes2015, p. 34]. That is eight people, more than ten years ago. The remark about the hundred pages has aged well.

The corrected prediction: silence with a portal and frankness with gaps are two incomplete answers. The second tells you **where** the hole is.

## Do those who assess once assess again?
In 2026, 76% of the Brazilian financial institutions the Central Bank asked said they assess the supplier before contracting. Bet how many said they assess **periodically** the risks of each one, cyber risk above all. The answer is 42% [@ref2026, p. 86].

These are the institutions' own answers, unchecked. The 34-point gap describes a folder that is born with an expiry date and with nobody to read it afterwards. The other stages of that curve are in [aula:cmn4893].

# rodar
## Covering each side does not cover the middle
Ipê is going to use three of the provider's services in two regions: storage, search and dashboard, in São Paulo and in Rio. Four good papers arrive. Together, they speak of every service and every region. Tomás checks both sides of the list and is satisfied.

What Ipê needs to prove is not three services and two regions. It is **six combinations**. The query looks for those left without a paper.

```sql rodar
create table service(name text);
insert into service values
  ('storage'), ('search'), ('dashboard');
create table region(name text);
insert into region values ('São Paulo'), ('Rio');
create table paper(title text, service text, region text);
insert into paper values
  ('certificate',      'storage',   'São Paulo'),
  ('annual report',    'search',    'São Paulo'),
  ('penetration test', 'dashboard', 'São Paulo'),
  ('restore test',     'storage',   'Rio');
select s.name as service, r.name as region,
  coalesce(p.title, 'NO PAPER') as paper
from service s cross join region r
left join paper p
  on p.service = s.name and p.region = r.name
order by s.name, r.name;
```

Two combinations are empty. Neither shows up for someone who checks one column at a time.

::: teorema The margins do not guarantee the grid
Let $S$ be the set of services and $R$ that of regions, with at least two elements each. A paper covers a rectangle $A \times B$, with $A \subseteq S$ and $B \subseteq R$. There are papers that, together, mention every service and every region and still leave some combination uncovered. And two are enough.
:::

::: demonstracao
Set aside one service $s$ and one region $r$. The first paper covers $\{s\} \times \{r\}$. The second covers $(S \setminus \{s\}) \times (R \setminus \{r\})$. Since $S$ and $R$ have at least two elements, neither set is empty. Together, the papers mention all of $S$ and all of $R$. The combination of $s$ with any region other than $r$ is not in the first, which has only $r$, nor in the second, which does not have $s$.
:::

The third dimension is **time**, and with it the grid grows again. Three services, two regions and four quarters make 24 small squares. Nobody is going to ask for 24 papers. The gain lies in knowing which were left empty and choosing in writing those that matter. For Ipê, search in Rio is the first to pursue: that is where whole applications appear on the screen.

```svg alt="Grid of three services by two regions: in São Paulo there is a paper for all three; in Rio, only for storage; search and dashboard in Rio are empty" legenda="Read the cells, and not the headings. Every service and every region appears in some paper, and two combinations are still empty."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Four good papers, two holes</text><text x="208" y="54" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">São Paulo</text><text x="334" y="54" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">Rio</text><text x="14" y="95" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">storage</text><rect x="148" y="66" width="118" height="46" rx="6" fill="#16382d" stroke="#34d399" stroke-width="2" /><text x="207" y="95" font-size="15" fill="#34d399" text-anchor="middle">certificate</text><rect x="274" y="66" width="118" height="46" rx="6" fill="#16382d" stroke="#34d399" stroke-width="2" /><text x="333" y="95" font-size="15" fill="#34d399" text-anchor="middle">restore</text><text x="14" y="151" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">search</text><rect x="148" y="122" width="118" height="46" rx="6" fill="#16382d" stroke="#34d399" stroke-width="2" /><text x="207" y="151" font-size="15" fill="#34d399" text-anchor="middle">report</text><rect x="274" y="122" width="118" height="46" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray='6 5'/><text x="333" y="151" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">empty</text><text x="14" y="207" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">dashboard</text><rect x="148" y="178" width="118" height="46" rx="6" fill="#16382d" stroke="#34d399" stroke-width="2" /><text x="207" y="207" font-size="15" fill="#34d399" text-anchor="middle">pen test</text><rect x="274" y="178" width="118" height="46" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray='6 5'/><text x="333" y="207" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">empty</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">each row has a paper, so has each column,</text><text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">and the grid is not complete</text></svg>
```

## No weight turns the average into a veto for all eight
The first pass showed an average of 8.25 approving a provider with zero in segregation. The common reaction is to raise the weight of the item that failed. We can know exactly when that works.

::: teorema When a weighted average has the effect of a veto
Marks run from 0 to $M$, the weights $w_1, \dots, w_n$ are positive and add up to 1, and the provider passes with an average of at least $c$, where $0 < c < M$. A zero in item $i$ **always** fails the provider, whatever the other marks, if and only if $w_i > 1 - \frac{c}{M}$.
:::

::: demonstracao
With zero in item $i$, the highest possible average comes from top marks in all the others: $M(1 - w_i)$. The zero always fails the provider exactly when even that case falls below the cut-off, that is, $M(1 - w_i) < c$. Rearranging, $w_i > 1 - \frac{c}{M}$.
:::

With marks up to 10 and a cut-off of 7, each item with veto power needs a weight above 30%. Since the weights add up to 100%, **at most three items** can have that power. The rule lists eight. For all eight to veto with equal weights, the cut-off would have to exceed 8.75, and then an 8 across the board would fail a provider that is good at everything.

This is not a calibration fault. An average and a veto are different rules, and the spreadsheet can only do the first. Use both, one after the other: each claim passes its own minimum or does not pass; among those that passed, the mark helps to choose. [aula:ponderar] discusses the second half.

## "I could not read it" does not mean "it does not affect me"
For item `g`, Tomás is going to create two made-up customers, write to one and try to read through the other. It is an honest test. Which claim does it prove?

Security science has a more demanding definition of isolation, called **noninterference**. In John Rushby's version, after Joseph Goguen and José Meseguer: a system isolates A from B when what B observes is the same as what it would observe if all of A's actions were **erased from the story** [@rushby1992, p. 7 and 8]. Notice what changed. The question is no longer "did B read A's data?" and has become "did B notice that A exists?".

The program applies the definition to the letter. It runs each story twice, with and without A's actions, and compares what B saw. The service is a toy with two planted defects.

```python rodar
class Service:
    """keeps data per customer; total space is 3 items"""

    def __init__(self):
        self.data = {}

    def write(self, customer, name):
        if len(self.data) >= 3:
            return "no space"
        self.data[customer, name] = f"secret of {customer}"
        return "ok"

    def read(self, customer, name):
        return self.data.get((customer, name), "nothing")

    def search(self, customer, part):
        return [n for _, n in self.data if part in n]


def seen(who, story):
    """what one customer observes during the story"""
    s, outputs = Service(), []
    for customer, action, value in story:
        output = getattr(s, action)(customer, value)
        if customer == who:
            outputs.append(output)
    return outputs


STORIES = {
    "read the other's": [
        ("A", "write", "plan"),
        ("B", "read", "plan"),
    ],
    "fill the space": [
        ("A", "write", "x"),
        ("A", "write", "y"),
        ("A", "write", "z"),
        ("B", "write", "mine"),
    ],
    "search by name": [
        ("A", "write", "Rita's dismissal"),
        ("B", "search", "dismissal"),
    ],
}
for name, h in STORIES.items():
    having = seen("B", h)
    lacking = seen("B", [p for p in h if p[0] != "A"])
    print(f"{name}: {'isolated' if having == lacking else 'INTERFERES'}")
    print("   with A:", having, "| without A:", lacking)
```

Tomás's test is the first, and it says **isolated**. The second shows a neighbour that fills the shared space: B read nothing and cannot work. The third is the worst. Direct reading is protected, and the search returns the **title** of someone else's document. Whoever tested only the front door signed below it.

Do not ask a cloud for total noninterference. Neighbours share network and disk, and some slowing effect always exists. The definition serves as a generator of questions. For each thing the service does, *write, search, list, export, count, fail*, ask: **what would change on my screen if the other customer did not exist?** In an afternoon, Tomás's list of tests goes from one to six.

::: limite A test shows the defect, and not its absence
Six stories are not all the stories. The definition speaks of any sequence of actions, and the test looks at a few. Full proof requires access to the code and a formal method, and no provider will hand that to a small lender. What you get is more modest: the paths we imagined are closed, in this version, on this date.
:::

## "All of this customer's data, and nothing else"
Letter `g` asks for identification before segregation. The test fits in one question: can you hand over the data of **one** customer, whole and without anyone else's? The example has four invented records. Someone marked the owner on each, except where there was no field for it.

```sql rodar
create table record(
  id int, source text, owner int, content text);
insert into record values
  (1, 'application', 118,  'request for 9 thousand'),
  (2, 'application', 205,  'request for 4 thousand'),
  (3, 'chat',        null, 'customer 118 asked for time'),
  (4, 'spreadsheet', null, 'cases: 118 and 205, income');
select id, source,
  coalesce(owner = 118, false) as by_field,
  content like '%118%' as by_text,
  content like '%205%' as names_other
from record order by id;
```

The field finds one record. The text finds two more, and misses the first, which does not repeat the number. Whoever hands over only what has a marked owner will forget the chat. Whoever hands over everything that mentions 118 will send the spreadsheet along, with 205's income inside. **Record 4 cannot be segregated, because it was born mixed.**

No provider repairs this. The physical or logical separation that the rule accepts as a control [@cmn4893, art. 12, II, "g"] assumes that someone was able to say whose each thing is. Before testing the wall between two tenants, count how many of your records have no owner. It is a number most houses have never seen, and a good first line for the sheet.

## The week the folder got smaller and better
Go back to Ipê, after Jussara changed her request.

**Monday.** Edite proposes an odd rule: each piece of evidence goes in only if someone writes the bridge in one sentence. Seven papers become five. The security leaflet goes, because nobody can complete "this shows that...".

**Wednesday.** The exceptions section of the audit report is read in full. Two exceptions. One of them is in the Rio region. It answers one of the empty combinations free of charge, with the worst answer.

**Thursday.** Tomás runs the six stories. Five go well. In the export, one test customer's file carries in its name the other's internal number. Nobody saw anyone's data. He writes "interferes, small effect" and sends it to the provider, which corrects it in nine days and says thank you.

**Friday.** It was the day for signing. The sheet has fourteen lines: ten proved, two open with a date, one accepted with a name and one that nobody knows how to prove. Jussara looks at the last and says: "Last week that line was green". It was. Nobody had asked.

# linhas
## `a`: which laws, read by whom, on what day
**What the text asks.** Capacity to ensure compliance with the legislation and regulation in force.

**What usually arrives.** A statement by the provider: "we comply with all applicable laws". It discriminates nothing, because nobody would write the opposite.

**The evidence that supports it.** A short list, made by **your** lawyers, of the rules the service touches, with what each requires of the provider. For storing credit applications, four lines may be enough: bank secrecy, data protection, Resolution 4.893 itself and the rules on keeping documents. Beside each, what the provider does and where it is written.

**The doubt that brings it down.** A law in the provider's home country that obliges it to hand over data without telling you. Art. 16 asks for a similar assurance for services provided abroad [@cmn4893, art. 16, § 2]. Ask even when the server is in Brazil.

## `b`: reaching the data on a bad day
**What the text asks.** Access by the institution to the data that the provider will process or store.

The first pass's test, an export, was done on a good day: new contract, attentive salesperson, ten thousand records. The access that matters is that of the day of the quarrel. Four questions change the test:

1. **Unaided?** The person from Ipê does everything alone, with what is documented.
2. **Whole?** Does the data come out with the links between its parts, or only the loose tables?
3. **In how long?** Time a slice and project. If a hundred thousand applications took forty minutes, four million take about 27 hours, if nothing gets worse with volume.
4. **With an invoice in dispute?** Does access continue if payment is being contested? That is asked in writing, beforehand.

**The doubt that brings it down.** The data comes out, and the key that opens it stays behind.

## `c`: four words, four pieces of evidence
| Word | The question | Evidence that discriminates |
|---|---|---|
| Confidentiality | who can see it? | encryption switched on and the list of who holds the key |
| Integrity | did anything change without anyone ordering it? | checksums compared before and after moving |
| Availability | is it up when I need it? | history of outages over the past twelve months, with duration |
| Recovery | does it return after falling, and with how much data lost? | a timed restore, at the real volume |

Tomás's restore answered the fourth. Did it answer the second? Only if he compared what came back with what went out. A cheap way: count the records, add up a column of amounts and compare the fingerprints of a sample of files. If they match, write the three numbers in the folder. "We restored successfully" is an opinion. "1,204,311 applications, identical total, 3 h 10 min" is evidence.

## `d` and `e`: what you required, and what the auditor did not look at
For letter `d`, begin with the claim and only then choose the seal. "We need to know that security management exists for storage, in the São Paulo region" leads to one type of certificate, with a scope that can be checked in a line. "We want ISO" leads to a picture frame. If your list does not say why it requires each certification, one day someone will require four of a twelve-person company.

Letter `e` speaks of the institution's **access** to the reports, and not of their existence. A provider may have an excellent report and send only the covering letter. What to read inside the report, from the exceptions to the controls that depend on the customer, is in [aula:duedil]. One addition from this lesson: note down the **sample** of each test. "No exceptions" with 25 cases and "no exceptions" with 300 have the same text and very different weights.

## `f`: who measures the service you pay for
**What the text asks.** Information and management resources adequate for monitoring.

The trap is discreet. The dashboard that shows whether the service is well is made by the provider. A 2025 master's dissertation at the Federal University of Paraná starts from that discomfort: monitoring of the service level is done by the cloud itself, and the customer has no guarantee about the integrity of what was measured. João Pedro Curvelo proposes an architecture with hardware protection so that the numbers cannot be altered, and concludes that it is viable, at some cost in performance [@curvelo2025]. We read the abstract.

You do not need that to store applications. You need **a measurement of your own**: a small program, outside that provider, that writes and reads a record every five minutes and notes the time. When the two numbers disagree, the conversation will have a starting point that is not anyone's word.

**The doubt that brings it down.** The dashboard stayed green during the last outage. Look for a past outage and ask what the dashboard showed at that hour.

## `g`: three borders, three tests
The three readings in "The idea" become three tests.

| Border | Test | Who can do it |
|---|---|---|
| with other companies | six stories with two made-up customers | Ipê, in a test account |
| with the provider | who in its team opens a record of ours, and how that is noted | the provider shows it, with a real log from one day |
| with the rest of the house | ask for "all of customer 118's data, and nothing else", and count | Ipê, with its own systems |

The third is a surprise. Many institutions discover that they cannot answer because customers' data is scattered through notes, attachments and exported spreadsheets. The provider is not to blame. Letter `g` begins with the word **identification**, and the one who knows which data belongs to customers is the house.

## `h`: the quality of an access control changes every week
"Who can read the applications?" has an answer today. "How will that answer still be right in October?" is the question of quality. Ask for three things: the rule that gives access, what makes access end when a person changes role, and the **record** of someone who came in through an emergency route.

The last item is the most revealing. Every system has an emergency door. A provider that shows who used it, when and why has a living control. One that says "it has never been used" has a door nobody remembers. Periodic review of permissions, above all those of third parties, is a duty of the institution itself in today's wording [@cmn4893, art. 3, § 9, II], and only 75% said they do it [@ref2026, p. 87].

## What the European list asks and ours does not
Reading another list is the cheapest way to find the blind spot in your own. The European regulation on digital resilience also orders an examination of the supplier before contracting. The comparison is ours, using articles 28 and 29 over there and article 12 here.

| Question | Europe | Article 12 |
|---|---|---|
| Does the contract increase dependence on a provider we already have? | yes [@dora2022, art. 28, item 4, "c", and art. 29] | does not appear |
| Is this provider hard to replace? | yes [@dora2022, art. 29] | does not appear; replacement turns up in the continuity scenarios [@cmn4893, art. 19] |
| Does anyone have a conflict of interest? | yes [@dora2022, art. 28, item 4, "e"] | does not appear |
| What happens to the data if the provider goes bankrupt? | yes, for critical functions [@dora2022, art. 29] | does not appear |
| Is our customers' data identified and segregated? | not in those words, in the passages we read | yes, letter `g` |

"Does not appear" does not mean that nobody requires it. Article 11 says the institution's risk management policies must cover cloud contracting, and other rules in the sector look after conflicts and outsourcing. It means that a folder with fourteen greens may not have looked at any of the first four rows.

The lesson's suggestion is to add **a cover sheet** with four questions: how much do we already depend on this provider; in how many weeks can we leave; who here has a tie to it; what does the contract say if it goes under. They do not come from article 12, and the sheet should say so. A house that mixes its own requirement with the rule's ends up not knowing which it may waive. That is the mistake [aula:revisao16] teaches you to undo.

## The paragraph that verifies you
§ 4 asks for resources and skills to manage the service. Turn it into evidence like the rest, with a one-hour rehearsal:

1. Ask the provider to fire a **test alert** at a time agreed with only one person.
2. Wait. Who receives it? How long before someone opens it?
3. Hand the audit report to whoever will read it day to day. Ask for the two worst exceptions and what they change in the house's operation.
4. Ask who stands in for that person during holidays.

If the alert spent three hours with no owner, the assessment found a failure, and it is not the provider's. Note it on the same sheet, with the same rigour. A folder that only makes demands of the other side is telling half the story.

## § 3 asks for attention to what has not been released yet
When the service is an application run over the internet, the institution must make sure the provider has controls to reduce the effect of failures in the release of **new versions** [@cmn4893, art. 12, § 3]. It is the only part of the list that looks at next Tuesday.

The evidence is not the change policy. It is the history. Ask for the last three versions and, for each, four facts: when it came out, who received it first, what went wrong, how long it took to go back. A provider that releases to everyone at once, on a Friday afternoon, will say so without noticing that it is an answer. One that has never gone back in three years has a lot of luck or few records.

Ask also what **you** receive beforehand: a notice, a test environment, a choice of date. If the answer is "nothing", the doubt that brings down line `h` has a date in the diary, and you will not know which.

## Fourteen questions ready to send
A good question separates those who do from those who declare. The middle column is what to copy. The right-hand one helps whoever reads the answer and is not from the field.

| Letter | Question | The weak answer sounds like this |
|---|---|---|
| `a`, law | Which law of another country could oblige you to hand over our data, and would you tell us? | "We comply with all applicable laws" |
| `a`, regulation | Which other regulated institution uses this service, and what did the supervisor ask of it? | "We serve several banks" |
| `b` | Who on our side downloads everything, without talking to you, and in how long? | "Open a ticket" |
| `c`, confidentiality | Who holds the key that opens our data? | "It is all encrypted" |
| `c`, integrity | How do we know that what came back equals what went out? | "We have never lost any data" |
| `c`, availability | What were the three worst outages of the year, and how long did each last? | "We have 99.9%" |
| `c`, recovery | When did you last restore a volume like ours? | "We make copies every day" |
| `d` | Does the scope name this service and this region? Send the page | "We are certified" |
| `e` | May we read the whole report, with the exceptions and the samples? | "The auditor's letter is attached" |
| `f`, information | What did the dashboard show during the last outage, hour by hour? | "The dashboard is in real time" |
| `f`, resources | Which setting can we change on our own at three in the morning? | "Support is available 24 hours" |
| `g`, identify | Can one of our customers' data be separated by a field, in every table? | "It depends how you use it" |
| `g`, segregate | What can a neighbour of ours change on our screen? | "The environments are isolated" |
| `h` | Who used the emergency door in the last quarter, and why? | "Access is restricted" |

None of the weak answers is a lie. Almost all are true. The defect is that a bad company would give them too, and so they change nothing. Notice "it depends how you use it": sometimes that is the right answer, and the task comes back home.

Beware of words that seem to close the subject. "Isolated" is one of them. After the fire at a French data centre, two courts read the expression "physically isolated" in different ways, in the same contract; [aula:clausulas] tells the case. For letter `c`, ask for the **address** of the copy. An address has no synonym.

## The sheet that withstands a hard question
Four lines from Ipê's sheet, filled in. Everything is fictional.

::: exemplo Assessment sheet, storage provider
**`c`, recovery.** *Claim:* we return with every application within four hours, in São Paulo. *Evidence:* restore on 9 December, 1,204,311 records, 3 h 10 min. *Bridge:* same service, same region, today's volume. *Brought down by:* the volume doubling. **Proved until June.**

**`c`, availability.** *Claim:* less than four hours down in the year. *Evidence:* public incident page, three outages, 2 h 40 min. *Bridge:* the page is the provider's, and our own probe has no history yet. *Brought down by:* an outage customers saw and the page did not. **Accepted by Célio, the director, until March, when the probe will have ninety days.**

**`g`, with the provider.** *Claim:* every access by its team to a record of ours is noted. *Evidence:* none. *Bridge:* there is none. *Brought down by:* does not apply. **Open. Requested on 14 December; responsible, Tomás.**

**§ 4, our team.** *Claim:* an alert is opened within 30 minutes, at any hour. *Evidence:* rehearsal on 11 December: 2 h 50 min. *Brought down by:* it already was. **Failed. The failure is ours; on-call duty begins on 4 January.**
:::

The last line is the one that gives credit to the others. Whoever reads the sheet sees that the yardstick cuts both ways.

The sheet must be kept, because the documents of the assessment stay at the Central Bank's disposal for five years [@cmn4893, art. 23, V]. [aula:cmn4893] discusses from which day to count. Write for a person who was not in the room and who will read this in 2031, with the service already switched off.

# quebre
## The letter said "we will be ready"
The British bank TSB changed systems over a weekend in April 2018, and customers were left without service. Other lessons tell the migration; [aula:cobit] deals with personal responsibility, and [aula:q7], with the subcontractors. Here only one paper matters: the letter in which the supplier stated it was ready. It lets us apply this lesson's frame to a real document, because the authority published the dates and extracts.

| Day | What happened |
|---|---|
| 4 April | the supplier asks four subcontractors it considers critical for confirmations |
| 5 April | it writes to the bank: three have confirmed, one is missing, and some tests are still to be done |
| 10 April | the fourth confirmation arrives |
| 17 April | the chief information officer attests to the board, in one paragraph, that the supplier is prepared |
| 18 April | the decision to migrate is taken |

Source: final notice by the British prudential authority [@pracio2023, p. 19 and 20].

Read it with the four fields. **Claim:** the supplier is ready to operate. **Evidence:** the letter. **Bridge:** there is none; the attestation said it could be relied on, without explaining why [@pracio2023, p. 5]. **Doubt that brings it down:** it was written in the letter itself. There were tests to finish, and all the confirmations but one came with caveats [@pracio2023, p. 20].

The authority used the distinction from "The idea" in almost the same words. The confirmations were, in part, statements of good intention or expectation about the future, and not statements of fact about what had already been completed [@pracio2023, p. 20]. Nobody lied in the letter. It said what it was. **What turned "we expect to be ready" into "they are ready" was the chain of summaries.** And the letter was not given to the board; it stayed in the evidence store [@pracio2023, p. 20]. A file nobody opens does not correct a paragraph.

Three habits follow:

- Mark the **tense of the verb** in each piece of evidence. The future stays open until it has a confirmation date.
- When a test is pending, the line belongs to the test, and not to the letter that promises it.
- The summary that goes up carries the original sentence of the worst caveat.

::: limite What cannot be concluded
The text is the authority's version, in a case that ended in a settlement. It does not state that a better letter would have prevented the outage. It states that reasonable care required asking more. Nor do we know what would have happened if the bank had waited.
:::

## All the customers were separated, until someone switched on a feature
In August 2021, a security company announced a flaw in a database service of Microsoft's cloud. A chain of defects in a visualisation feature made it possible to obtain the primary keys to accounts of **other customers**, with read and write access. The feature came enabled by default, according to the European institutions' incident response centre [@certeu2021]. The service was corrected, and customers were advised to change their keys.

Think of the folder of anyone who had contracted that service in July. The certificate was for the right service. The test with two made-up customers would have said "isolated", because nobody would have thought of coming in through the notebook of charts. Item `g` was green, and it was reasonable for it to be.

The lesson is not "do not trust". It is about the size of the claim. "Customers are separated" is a sentence about every path, including those to be created next month. "None of the six paths we tested on 11 December got across" is a sentence that stays true after the announcement. The second also says what to do: when a new feature appears, there is a seventh test.

And there is a question almost no list carries: **which features come switched on without our asking?** Turning off what you do not use reduces the number of paths. It is the only way of improving item `g` without depending on the provider.

::: limite What we read of this case
We read the European centre's alert, which rests on the announcement by those who found the flaw. The alert says attackers **may** have had access to the data. It does not report a customer who was harmed. Microsoft's page on the case did not open in full in our reading, so we do not cite it.
:::

## The paper lasts three years, and the service changes every week
The first pass cited Sebastian Lins, Stephan Schneider and Ali Sunyaev. It is worth looking closely at what they argue. Cloud certifications are valid for several years, and the environment changes all the time; so part of the criteria should be audited continuously. Looking for methods to do so, they met a difficulty: most of what exists serves the provider itself, and **does not apply to an audit by third parties** [@lins2018]. We read the abstract.

Their difficulty is yours. You are not going to audit a cloud continuously. You can separate the lines of the sheet by **speed of ageing**, and treat each group in its own way.

| Ages | Examples | When to look again |
|---|---|---|
| over years | applicable law, owner of the company | at renewal, or when it changes |
| over months | certificate, report, list of subcontractors | on the end date, with a reminder sixty days before |
| over weeks | permissions, versions, features switched on | an automatic measurement, with someone to read it |

An assessment with a single date treats the third row like the first. It was made in December, and by March the permissions are already different. § 3 of article 12 asks for attention to the release of new versions; a bank that looks only at the certificate has no way to comply with it.

## The list that eliminates the small, and not the insecure
Jillian Kwong and Keri Pearlson interviewed cybersecurity and supply chain professionals about assessments of small and medium-sized companies. They examined four methods, questionnaires, audits and certifications, external ratings and direct tests, and describe the problems that arise when tools made for large corporations are applied to smaller companies [@kwong2024]. We read the abstract; the interviews belong to a qualitative study, and do not measure how many companies give up.

The mechanism needs no ill will. A question such as "describe your security committee" measures the existence of an organisation chart. The twelve-person company answers "we do not have one", gets a red mark and leaves. The twelve-thousand-person company answers with an attachment. Neither answer says whether anyone notices a strange access at three in the morning.

There is a quick test for your list. Take each question and ask: *could a small and careful company answer well?* If not, replace the question about **structure** with one about **outcome**. "Who finds out if someone copies every application in the middle of the night, and how soon?" can be answered by twelve people. And it is harder to decorate.

## The giant does not open its door. What now?
The largest cloud on the market is not going to let Ipê inspect a data centre. The regulator knows that. The study from the Bank for International Settlements lists the routes some authorities accept: certifications, independent audits commissioned by the provider, and **pooled audits**, carried out by several institutions that are customers of the same supplier [@fsi53, p. 9].

One of those groups was born in Europe in 2017. The 2018 presentation by one of its founders shows the sum that justifies it: two separate institutions would cause the supplier 200 of effort; together, 120 [@ccag2018, p. 4]. The numbers belong to the proposal itself, and are not a measurement. Two principles deserve copying. Plans, evidence and reports are shared within the group, so that each institution forms its **own** opinion. And the responsibility for evaluating the result stays with each [@ccag2018, p. 7].

Notice too what the group does not look at. The focus is security **of** the cloud: building, machines, the provider's staff. Defining users, protecting the data and keeping logs belong to the customer [@ccag2018, p. 5]. No pooled audit will prove that Ipê configured properly what it contracted.

Without a group, a small lender still has three ways out: read the report the provider already supplies to everyone, test its **own** configuration and reduce what it puts in there. The third is the cheapest and the least remembered.

## When to do less
**The data is public or made up.** Check the account that pays and the end date.

**The service is not relevant, with a written reason.** Article 12 speaks of relevant services. For the others, three lines of the sheet are usually enough.

**You have already decided.** If no answer would change the choice, stop collecting papers. Write down the risk and who accepted it.

**The supplier changed version, and not service.** Reopen the lines that were touched, and not all fourteen.

# agora
## Three lists, one supplier and the question of who is in charge
After storage, Ipê needs a digital signature service. The candidate is Juá, a company of twelve people. The story is invented, with invented numbers.

In the same week, Juá receives three spreadsheets. The one from Tomás, in security, has 214 questions. Nair's, from legal, 102. Jussara's, from procurement, 96. That is **412**. Davi, who looks after customers at Juá and also after support, reckons six minutes per question: 41 hours. He replies with one polite line: "Which of the three are you going to read?".

Edite, from architecture, lays the three side by side. One hundred and eighteen questions repeat another in different words. That leaves 294. She asks each department to mark those that changed any decision in the past ten assessments. Back come **23**.

### Nobody wants to let go of their list
The meeting begins badly. "If you take mine out, I am not signing", says Tomás. There is a reason behind the sentence. Two years earlier, a supplier lost data, and the question that would have revealed the problem was not on the list. He spent an afternoon explaining that to the directors. Each line added since then is an afternoon he does not want to repeat.

Nair shows her spreadsheet to the auditors every year. It is the evidence that legal was consulted. Jussara has another reason, which she says quietly: before the list, procurement was only called in to negotiate the price, with everything decided. Her form is what puts her in the room.

None of the three lists is about Juá. They are about **place**. Graham Brown, Thomas Lawrence and Sandra Robinson gave this a name: people become territorial over ideas, roles and relationships, and not only over rooms. The behaviour constructs, communicates, maintains and restores the territory, and has consequences for commitment, conflict and isolation [@brown2005]. We read the abstract of a theoretical article; it describes, and does not measure Ipê. It serves to change the question. Instead of "why are they so bureaucratic?", *what does each of them lose if the line disappears?*

### The trap laid for Edite
Célio, the director, is tired: "Edite, you make a single list. Architecture looks after this from now on".

It is a gift. It solves the matter in a day, and she thinks she would make a better list. It is also the fastest way to put an end to the information. If the list comes to belong to architecture, Tomás will have no reason to say what worries him, and the next failure will have a single owner: her. Edite answers: "I will organise the sheet. The content of each letter has an owner, and it is not me".

She leaves with less power than she was offered. Célio thinks she made things complicated.

### The trading fair
The second meeting has rules written on the board. The sheet will have the fourteen claims, and not the names of departments. Each department owns some of them and can **stop** the contract on those, alone. Outside them, it gives an opinion. Whoever wants to keep a question says which decision it changed, or which it would change.

- Tomás trades 190 questions for three tests that he runs himself. He keeps `c`, `g` and `h`, and the right to stop.
- Nair keeps `a` and `e`. She asks for one thing in return: the sheet records her opinion with name and date, to show the auditors.
- Jussara keeps `f` and the **date**: she receives the sheet first and marks when each piece of evidence expires. Procurement now comes in at the start.
- Edite keeps `b`, `d` and the unglamorous task of maintaining the sheet.

The 23 stay. On putting the questions beside the fourteen claims, they find the day's embarrassment. In 412 questions, **none** was about identifying customers' data, and none asked whether Ipê itself had anyone to open an alert. Eight new ones go in. Total: **31**.

Davi replies in a day and a half. To two of them, he writes "we do not have that", and suggests a date.

### What was lost
Tomás gave up a question he liked, about the disposal of disks. Eight months later, the auditors ask exactly that. The answer takes a week, and he says, rightly, that he had warned them. Edite adds the line and records that the trade had that cost.

There was another defensible way out: keep the three lists and send them in sequence, moving on only if the first was passed. It preserves each department's knowledge and avoids the negotiation. It costs weeks, and the supplier goes on answering the same doubt three times.

::: exercicio Write the invitation to the second meeting
You are Edite. The first meeting ended with Tomás saying he will not sign. Write the message inviting the three to the second, in up to seven sentences. It must be true for each of them.
:::
::: solucao
One version: "Tomás, Nair, Jussara: Juá received 412 questions from us and wants to know which ones we will read. I am not going to propose architecture's list. I propose that each letter of article 12 has an owner among you, with the right to stop the contract there. Tomás, bring the question that was missing in the case two years ago; it goes in first. Nair, say what the auditors need to see with your name on it. Jussara, I would like the sheet to begin in procurement, and not to end there. Each question that stays must say which decision it changes; those that go are kept on file, with the reason."

**Marking, from 0 to 5.** Says what she will **not** do with the power she was offered (1). Names what each person protects, without exposing anyone's confidence (1). Offers a concrete right, and not "participation" (1). Gives a rule for what stays (1). Keeps what goes (1). One point off for repeating in public what Jussara said quietly: the version above changes procurement's place without telling the reason.
:::

**One step up.** A principal sees that the lists grew for a rational reason: each department has been taken to task for what it failed to ask, and none for what it asked too much of. A director reads his own dashboard. It shows "suppliers assessed in the year" and has never shown how many were refused, corrected or abandoned along the way. Célio offered Edite the others' territory because that was cheaper than deciding who answers for what. **Giving the list to a single person does not end the dispute; it changes its address.**

## Exercises, from the claim to a panel case
People, companies and numbers are invented. Where there is a rule, the article is given.

::: exercicio 1. Basic: which doubt brings it down?
For each piece of evidence, give the letter, the type of sentence (fact, state, promise) and the doubt that would bring the line down. (a) "On 3 November, we restored 12,000 contracts in 25 minutes." (b) "All accesses are reviewed." (c) "The certificate will be issued in March." (d) "The dashboard shows 99.95% availability."
:::
::: solucao
(a) `c`, recovery; fact. Brought down by: the real volume being four million, or nobody having compared what came back. (b) `h`; state. Brought down by: the list from the last review not existing, or not including the provider's team. (c) `d`; promise. It neither brings down nor supports: the line stays open until March. (d) `f` and `c`; state, measured by the one being assessed. Brought down by: an outage that customers saw and the dashboard did not.
:::

::: exercicio 2. Intermediate: the sample
A report tested 40 departures, sampled at random from 2,000, and found no failure. (a) Which rate still fits, at 95% confidence? (b) How many people in the year does that correspond to? (c) How many clean cases would be needed to rule out a rate of 2%?
:::
::: solucao
(a) $1 - 0.05^{1/40} \approx 7.2\%$. The approximation $3/40 = 7.5\%$ comes close. (b) Up to about 144 late removals in 2,000. That is what was **not** ruled out, and not what is expected. (c) $n \ge \ln 0.05 / \ln 0.98 \approx 148.3$, so 149 cases. A better alternative is to ask for the complete list, which the provider's system can generate in minutes.
:::

::: exercicio 3. Advanced: weights with power
Marks from 0 to 10, cut-off 8, eight items. (a) Which weight gives an item veto power? (b) How many items can have that power? (c) Show that, if $k$ items must have a veto, the cut-off has to be greater than $M(1 - 1/k)$. (d) What do you propose for the eight?
:::
::: solucao
(a) $w > 1 - 8/10 = 20\%$. (b) Four, because five weights above 20% would add up to more than 100%. (c) Each of the $k$ weights exceeds $1 - c/M$, and their sum is at most 1. So $k(1 - c/M) < 1$, that is, $c > M(1 - 1/k)$. (d) Take the eight out of the average: each with its own minimum, pass or not pass. The average is left for price, timing and service.
:::

::: exercicio 4. Intermediate: what is missing from the grid?
Two services, three regions. Paper 1 covers both services in São Paulo. Paper 2 covers service X in every region. (a) Which combinations are left uncovered? (b) A third paper can speak of only one region. Which do you ask for? (c) And if Ipê can give up one region?
:::
::: solucao
(a) Service Y in the other two regions. (b) It depends on where Y will be used first, or where it holds more sensitive data. The grid does not decide for you. It shows that the choice exists. (c) Giving up one of the two uncovered ones and asking for the paper for the other closes the grid. Reducing what you contract is also a way of proving.
:::

::: exercicio 5. Advanced: six stories of isolation
Juá's service lets you: create a document, sign, list your own, export everything, see how many documents are in the queue and receive a notice by email. For four of those actions, write a short story in which customer B would notice that A exists, without reading any of A's documents.
:::
::: solucao
Examples: *Create:* the number of B's document jumps from 1,041 to 1,090; B knows how many the others created. *Queue:* the counter shows 300, and B has only two; it sees the neighbour's traffic. *Notice:* the email carries in its footer the name of the company that sent last. *Export:* B's file takes ten times longer when A is exporting. *List:* an error message says "document belongs to another customer", and so confirms that it exists.

Not every interference deserves a repair. A number that jumps reveals little in a school and may reveal too much between two competitors. Say which case it is.
:::

## A qualifying question: the folder on the eve
::: exercicio 6. Do you sign the opinion?
Umbuzeiro Credit Co-operative is fictional. Tomorrow, 18 March 2027, the directors decide whether to contract Lajedo to host the loans system, a service classified as relevant. They ask for your opinion today. The folder:

1. Lajedo's security certificate, right service, right region, valid until 30 April 2027.
2. Audit report from July to December 2026. "25 accesses tested, no exceptions. Population: 61."
3. Test with two made-up customers, run by Lajedo, with the team present: there was no cross-reading.
4. Restore done in February: 100% of the records, 2 hours. The test environment had a tenth of the volume.
5. Letter from Lajedo: "alert-based monitoring will be available by the end of May".
6. The person who would receive the alerts left the co-operative in January. The post is vacant.
7. A procurement spreadsheet gives Lajedo a mark of 8.7; the cut-off is 7.
8. The current contract ends on 31 May and can be extended by two months, at 6% more.
9. The credit manager worked at Lajedo until 2024. She said so at the first meeting, and it is not on the sheet.

(a) Which claims are proved, open and failed? (b) Which item in the folder weighs less than it seems, and which weighs more? (c) Write the opinion, in up to twelve lines. (d) What do you do with fact 9? (e) What would change your position?
:::
::: solucao Commented solution
**(a)** *Proved, with limits:* `d`, until 30 April; `e`; `h`, as regards the accesses tested. *Open:* `g`, because the test was run by the one being assessed and covered one path; `c` recovery, because two hours with a tenth of the volume may be twenty with the whole, or not; `c` in the other three words, with no evidence in the folder; `a`, `b` and the identification of the data. *Failed:* `f`, which is a promise for May, after going live; and § 4, with nobody to receive an alert.

**(b)** Weighs less: the mark of 8.7, which mixes everything, and the test in item 3. Weighs more: fact 6. It is the only defect that no paper from Lajedo repairs. Item 2 is worth more than the formula's rate suggests, because 25 out of 61 is a large part of the population.

**(c)** *A defensible opinion.* "I do not recommend contracting tomorrow, and I recommend continuing with Lajedo. Five pieces of evidence, one alert and one person are missing. I ask for the current contract to be extended by two months, at a cost of 6%. By 30 April: a restore at full volume; an export done by us, unaided; six isolation paths, run by our team; a legal opinion with the list of rules; the certificate renewed. The alert must exist before signing, and not as a promise. The monitoring post is a condition of our own: without it, no cloud passes. With the five pieces of evidence, the post filled and the alert seen working, my opinion will be favourable. Lajedo promises the alert for the end of May; the extension takes us to 31 July."

*Another answer that can be defended.* Sign tomorrow with a two-phase entry, with no customer data until the evidence is in, if the lawyers confirm that the assessment required **before** contracting is complete for the first phase. That is the weak point: art. 12 asks for the assessment before contracting, and not before the data goes in.

**(d)** Record it on the sheet, with the date on which she said so, and agree that she does not vote on this choice. She acted well. The failing is that the sheet has no place for it. Speak to her beforehand, so that she does not find out from the opinion.

**(e)** *For the better:* the full restore already existing and only not having been attached. *For the worse:* Lajedo refusing to let the co-operative's team run the tests, or the current contract not being extendable, which would turn the choice into another one.

**Criteria, 10 points.** Sees that the co-operative fails § 4: 2. Treats the letter as a promise: 1. Notices the scale of the restore: 1. Reads the sample against the population: 1. Puts the mark of 8.7 in its place: 1. Uses the extension to buy the evidence, with dates: 1.5. Realises that the assessment comes before contracting: 1. Treats the manager with respect and records the tie: 1. Says what would change the position: 0.5. Whoever fails Lajedo for having gaps, without seeing the co-operative's own, gets 6 at most.
:::

## On Monday: one line at a time
1. **Take the folder of a service that is already live.** It teaches more than a new one.
2. **Write the fourteen claims** in a column.
3. **Choose three** and fill in the four fields. Begin with the one that looks greenest.
4. **Mark the tense of the verb** in each piece of evidence.
5. **Ask how many cases** there were behind "no exceptions".
6. **Fire a test alert** and time your own house.
7. **Take one fallen line** to someone who can act. Only one, with the repair beside it.

## A research project that fits in a semester
**Question.** Does requiring the bridge sentence and the doubt, instead of only attaching the evidence, change how many flaws a team finds in a folder?

**Method.** Build a fictional folder with ten planted defects: wrong scope, a promise in place of a fact, a small sample, reduced volume. Forty professionals assess it. Half, by random draw, use a sheet with item and evidence. The other half use the four fields.

**Measure.** Defects found; false alarms; minutes spent.

**Analysis.** Compare the groups as drawn. Define beforehand what counts as a defect found, and ask two people to mark without knowing which group each sheet came from.

**Threats.** A planted defect is more visible than a natural one. Those who get more fields spend more time, and time, on its own, may explain the difference; give the first group the same minutes. Forty people can only show large effects.

**What would change the conclusion.** If the longer sheet brings more false alarms than defects, it is a new ceremony.

# lembrar
## What is firm and what is a bet
| Statement | Status |
|---|---|
| Papers that mention every service and every region may leave combinations without evidence | proved here |
| With a cut-off of 7 out of 10, at most three items of an average have the effect of a veto | proved here |
| Twenty-five clean cases still fit an 11.3% failure rate | proved here, for a random sample |
| Article 12, II, holds eight letters and fourteen claims | our partition; someone else may cut it another way |
| Letter `g` admits three readings | our reading; confirm with the lawyers |
| The letter in the TSB case carried expectations, and not completed facts | the authority's conclusion, in a settlement |
| Assessing beforehand is more common than assessing periodically | declared by 1,365 institutions, unchecked |
| Lists made for large companies cause problems for small ones | interviews, in a qualitative study |
| Writing the doubt that brings a line down improves the assessment | a bet by this lesson, supported by people who design critical systems |

**How far we read.** Of the 16 works in this lesson, 5 were read only in the abstract: Eypasch and colleagues, Curvelo, Lins and colleagues, Kwong and Pearlson, and Brown and colleagues. That is almost a third. From them we used only what the abstract states, and none supports a recommendation on its own. Resolution 4.893 was read in full.

## What is in dispute
::: debate One list for everyone or one list for each service?
**A single one.** It allows comparison, training and something to show the supervisor. A made-to-measure list becomes the list of whoever was in the room.

**One per service.** The rule says management should be proportionate to relevance and to risk [@cmn4893, art. 12, I]. Asking the loans cloud and the room calendar the same things uses up everyone's attention.

**This lesson's position.** The fourteen claims are fixed. What changes is the strength of the evidence asked for in each. That way nobody chooses, in the difficult case, which question to forget.
:::

::: debate May the one being assessed run the test?
**No.** Whoever knows the defect chooses the path that does not pass through it.

**At times, yes.** They know the system, and the customer does not. An accompanied test, with the customer's questions, is worth more than a test by the customer done badly.

**What decides it.** Who chooses the time, the data and the path. The provider may press the buttons. The choice of the three is yours.
:::

::: debate Does assessing in a group weaken responsibility?
**It weakens it.** When ten rely on the same examination, its mistake belongs to ten, and each feels less of an owner.

**It strengthens it.** Alone, the small ones examine nothing. In a group, someone gets into the room.

**This lesson's position.** Share the evidence and never the conclusion. The European group wrote that separation into its rules [@ccag2018, p. 7].
:::

## Open questions, and how to investigate each
::: aberto Can a cloud be audited from outside, all the time?
Lins and colleagues found methods that serve the provider and, for the most part, do not serve third parties [@lins2018]. **Question:** which claims in article 12 can the customer measure unaided? **Method:** for each of the fourteen, try to build a probe on three clouds. **Data:** which ones work, and how often they are wrong against a planted defect. **Threat:** the probe measures what is within reach. **Would change the conclusion:** good probes for confidentiality, which today seems the hardest.
:::

::: aberto Does the short list let more through?
**Question:** does cutting from 400 to 30 questions increase incidents with suppliers? **Method:** draw at random, over two years, which list each new supplier receives. **Data:** problems found after the contract, by severity. **Threat:** incidents are rare, and the short list may come with better tests. **Would change the conclusion:** more serious problems in the short-list group.
:::

::: aberto Which reading of letter `g` do supervisors use?
**Question:** separation between companies, from the provider or inside the house? **Method:** ask institutions, without names, for the answer they gave when asked. **Data:** the evidence accepted in each case. **Threat:** only those that did well reply. **Would change the conclusion:** an official document explaining the item.
:::

## What would make this lesson change
- A Central Bank rule saying which certifications to require. Art. 24, II, allows it.
- A study comparing folders with and without the written doubt that finds no difference.
- Readers showing that the fourteen claims are twelve, or seventeen.
- Every reading is dated 30 December 2026.

## Questions to take with you
1. **Which sentence, exactly, does this evidence support?**
2. **Which fact would bring it down, and did anyone look for it?**
3. **Is it in the past, the present or the future?**
4. **Which combination of service, region and period was left without a paper?**
5. **What would change on our screen if the other customer did not exist?**
6. **And on our side: who opens the alert?**
7. **What does the person whose question I want to cut stand to lose?**

If there is time for only one, take the sixth. The others depend on the supplier answering. That one depends on you.
