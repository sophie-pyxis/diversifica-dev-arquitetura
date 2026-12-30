# ideia
## Four different things answer to the name of database
"Several kinds of database" sounds like a count, and a count needs a unit. In the meeting where one person argues for a graph database and another replies that "the relational one does that too", the two are usually counting different things.

::: definicao The four layers of a data technology
- **Model:** the shape in which data appears to those who write programs. A table, a document, a key-value pair, a graph, indexed text.
- **Engine:** how data is stored and found on the inside. By row or by column, B-tree or sorted files that merge.
- **Product:** the program with a name, a version, a licence and a supplier.
- **Installation:** what is switched on now, with an address, a backup, an alarm and someone on call.
:::

The separation is this lesson's own. It puts the cost in the right place. The 35 hours a month from the first pass do not come from the model: nobody wakes at three in the morning because of "graph". They come from the product, which someone has to know, and from the installation, which someone has to maintain. The gain comes from the model and the engine. **Those who propose talk about the two upper layers. Those who operate answer for the two lower ones.** That is why the conversation never meets.

```svg alt="Four stacked boxes: model, engine, product and installation. One bracket marks the top two as where the gain lives, and another marks the bottom two as where the cost lives" legenda="Read from top to bottom. Proposals describe the first two boxes. The operations team lives in the last two."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="14" y="14" width="236" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="132" y="36" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Model</text><text x="132" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">table, document, graph</text><rect x="14" y="80" width="236" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="132" y="102" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Engine</text><text x="132" y="122" font-size="15" text-anchor="middle" fill="#a9b7c6">row, column, B-tree</text><rect x="14" y="146" width="236" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="132" y="168" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Product</text><text x="132" y="188" font-size="15" text-anchor="middle" fill="#a9b7c6">name, version, licence</text><rect x="14" y="212" width="236" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="132" y="234" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Installation</text><text x="132" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">address, backup, rota</text><path d="M262 14h12v120h-12" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="286" y="70" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">the gain</text><text x="286" y="91" font-size="15" text-anchor="start" fill="#a9b7c6">lives here</text><path d="M262 146h12v120h-12" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="286" y="202" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">the cost</text><text x="286" y="223" font-size="15" text-anchor="start" fill="#a9b7c6">lives here</text></svg>
```

The layers move separately. One product may offer three models: a relational database with a document column and text search. One model may change engine without the program noticing. And two services may run the same product in two installations, which is the subject of [aula:bancoserv]. **Polyglot persistence**, in this lesson, means having more than one **product** storing data for the same organisation. That is the layer at which a new body of knowledge becomes necessary.

## The term was born with a warning that hardly anyone repeats
In 2006, Neal Ford spoke of polyglot programming: applications written in several languages, each for the kind of problem it handles best. Martin Fowler carried the idea over to data in a short text from November 2011, and credits the first use of the term to Scott Leberknight [@fowler2011]. The central forecast was that every company of a decent size would have a variety of technologies, and that the first question would become how we want to manipulate the data, with the choice of tool coming after.

The same text carries three brakes. Each new mechanism is an interface to learn. Storage is usually the bottleneck, so it cannot be used well without understanding its insides. And the closing opinion is that many projects, **probably a majority**, are better off with relational orthodoxy [@fowler2011]. Three months later, in a slide deck with Pramod Sadalage, the warning hardened: utility projects, those that do not decide the company's advantage, should not take on the risk or the staffing demands of polyglot persistence [@fowlersadalage2012, p. 10]. The slide that opens the difficulties sets "opportunities" next to "problems", and one of its four problems is organisational change [@fowlersadalage2012, p. 9].

What travelled was the drawing with seven databases in an invented shop. Beneath it the authors had written that the example was very hypothetical and that they would not recommend technology without more context [@fowlersadalage2012, p. 8]. The drawing left without its caption.

## Research gave the gain a number: ten times
The first pass cites the 2005 paper in which Michael Stonebraker and Uğur Çetintemel announced the end of the single database. Two years later came the part with measurements, and it holds something more useful than the announcement: a **threshold**.

The authors say that one architecture "dramatically outperforms" another when it wins by a factor of at least 10 on comparable hardware. They also explain why 2 or 3 will not do: in that case, one waits a year or two for the next generation of machines, or raises the hardware budget [@stonebraker2007, p. 2]. It is an economic criterion dressed as a technical one. A gain that time delivers free of charge does not pay for a change of technology.

They find the factor in four markets: text, data warehouses, message streams and scientific computing. For streams, as an example, the same sum over share prices ran at 333,000 messages a second on the specialised engine and at 12,640 in a stored procedure on the relational one [@stonebraker2007, p. 5-6].

::: limite Those who measured were also selling
The ten authors include people from Vertica and StreamBase, and the engines that win the commercial tests are Vertica's and StreamBase's [@stonebraker2007, p. 1-6]. The paper does not hide the affiliation. That does not void the measurement. It asks for someone with no stake to repeat it with **your** workload before it becomes an argument in your meeting.
:::

The defence of the single database, as they tell it, is a list of a seller's costs: keeping several code bases multiplies engineering, sales training and marketing [@stonebraker2007, p. 1]. Read it again with your own company in place of the supplier. Whoever adopts five products inherits the same list, on the other side of the counter.

## Nineteen years later, the same author defends the relational model
In 2024, Stonebraker and Andrew Pavlo published a review of twenty years of data models. The thesis: the relational model is still dominant, and SQL has absorbed its rivals' good ideas [@stonebraker2024, p. 1]. Document databases would be on a collision course with relational ones, with differences that tend to vanish, and key-value stores could generally be equalled or beaten by modern relational systems [@stonebraker2024, p. 7].

Did he change his mind? The four layers dissolve the apparent contradiction. In 2007 he was talking about the **engine**: the same table, stored by column, becomes ten times faster for analysis. In 2024 he is talking about the **model**: replacing the table with another shape hardly ever lasts. Both statements can be true together. The data warehouse in the first paper was relational.

A third work completes the arc. In 2005, with Joseph Hellerstein, Stonebraker summed up 35 years of proposed data models as lessons. One of them: without a big advantage in performance or function, new constructs go nowhere [@stonebrakerhellerstein, p. 18]. Another: technical debates are usually settled by the giants of the market, for reasons that have little to do with the technology [@stonebrakerhellerstein, p. 14]. Keep the second in mind when reading any of the three, his own included.

On the opposite side stands Werner Vogels, Amazon's chief technology officer. The title of his 2018 text says that a one-size-fits-all database fits nobody. The founding argument is something they observed at home: about 70% of operations were lookups by key returning a single row, with no need for joins or transactions [@vogels2018]. It is a good argument for Amazon. The text also presents six categories of database that the company sells.

## One newspaper serves as proof for both sides
Fowler's 2011 text gives a public example of success: the Guardian, the British newspaper, which felt a definite productivity gain with MongoDB in place of its earlier relational option [@fowler2011]. The 2012 deck repeats the case [@fowlersadalage2012, p. 5].

In November 2018, the same newspaper's team told how it switched MongoDB off and moved to PostgreSQL. The account is specific. Two significant outages caused by database problems, each preventing publication on the site for at least an hour. Upgrades that demanded specialist knowledge. **At least two months of engineering a year** spent on managing the database. And a closing thought that could be this lesson's epigraph: managing databases is important and hard, and they would rather not be doing it [@guardian2018].

```svg alt="Timeline from 2011 to 2018 with three marks: a productivity gain for those who code, two months a year of administration for those who operate and ten months of migration on the way out" legenda="The same database, in the same company, at three moments. The date on which someone asked decides the answer they heard."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M28 128H372" stroke="#a9b7c6" stroke-width="4"/><circle cx="52" cy="128" r="9" fill="#34d399"/><text x="52" y="158" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">2011</text><circle cx="200" cy="128" r="9" fill="#fb8b8b"/><text x="200" y="158" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2015</text><circle cx="344" cy="128" r="9" fill="#6aaeff"/><text x="344" y="158" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2018</text><rect x="10" y="18" width="176" height="66" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="98" y="46" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">those who code:</text><text x="98" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">productivity gain</text><path d="M52 84V117" stroke="#34d399" stroke-width="2.5"/><rect x="214" y="18" width="176" height="66" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="302" y="46" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">the way out:</text><text x="302" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">ten months of migration</text><path d="M344 84V117" stroke="#6aaeff" stroke-width="2.5"/><rect x="82" y="184" width="236" height="66" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="212" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">those who operate:</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">two months a year on it</text><path d="M200 164V184" stroke="#fb8b8b" stroke-width="2.5"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M28 128H372"/></circle></svg>
```

The two accounts are compatible, and that is the lesson. The gain of 2011 was real and showed up **in the hands of those who code, in the first year**. The cost of 2015 to 2018 was real and showed up **in the hands of those who operate, in the years after**. Collect testimonies at the start and you find success. Collect them at the end and you find a migration.

Two details guard against a lazy reading. The paper did not go back on the model: it kept its documents in a `JSONB` column in PostgreSQL. It changed product and installation, and kept the model. And the return was expensive too: ten months, 2.4 million items migrated, one outage of a couple of minutes and two more of about two minutes each during the transition [@guardian2018].

## What teams actually do
Three studies let us leave opinion behind. They measure similar things by different methods.

| Study | What it looked at | What it found |
|---|---|---|
| Laigner and others, 2021 | A survey of practitioners, a review and open projects | 47.97% use at least one relational database together with MongoDB; 15% use the stack of relational, Redis, MongoDB and Elasticsearch [@laigner2021, p. 4] |
| André and others, 2025 | 1,005 microservice repositories on GitHub | Half the repositories stay with one technology; 33.53% have only relational databases [@andre2025, p. 8] |
| Paiva and others, 2026 | 362 popular open Java projects | 130 projects use relational and non-relational, 55.6% of those that use any of the databases studied [@paiva2026, p. 30] |

The agreement around one half is striking, and it cuts both ways: **half mix, half do not**. Neither is exotic. The Brazilian study, from the Universidade Federal Fluminense with partners, adds the direction of time: the number of systems used in combination went from 10 early in the projects' history to 23 in the middle and 31 at the end [@paiva2026, p. 40 and 46]. Databases accumulate. Once in, Redis and MongoDB were replaced in only 7.8% of the projects that used them [@paiva2026, p. 4].

The most surprising figure is another one. Laigner and colleagues asked why practitioners adopt microservices, from the point of view of data. Scaling by function led, with 35.71% of the answers. Polyglot persistence had **9 answers, 5.84%** [@laigner2021, p. 3]. The reason that decorates the books barely appears among the reasons of those who do it.

::: limite Three cautions about these numbers
**Declared is not used.** André and colleagues count databases that appear in Docker Compose files, and warn that some may sit there unused [@andre2025, p. 12].

**The abstract and the body differ.** The abstract of the same paper says that 52% combine several **categories**. The body says that 52% declare two **technologies** and that 47% have two categories [@andre2025, p. 1 and 8]. We use the body.

**Open source is not your company.** A public Java project may support five databases to please five customers, with no installation running more than one. That inflates Paiva's count as a measure of operation. The caveat is this lesson's.
:::

## Neighbours that share the subject
**[aula:bancoserv]** decides whether each service has its own database. Ten services with ten databases of the same product are not polyglot. **[aula:comporapi]** joins the data that ended up scattered. **[aula:leituramodelo]** keeps the read copy up to date, and this lesson's search index is one of those. **[aula:oltp]** and **[aula:colunar]** explain why row and column are different engines. **[aula:lockin]** looks after the cost of leaving, and **[aula:tco]** after the total cost.

What stays here is the question that comes first: is it worth it for this organisation, with this team, to keep one more product that stores data?

# imagine
## What the garage teaches and what it hides
**Where it is right.** The cost of a parked vehicle carries on. Insurance, paperwork and battery do not depend on how often it went out. A data technology is the same: the version runs out, the certificate expires and the backup needs testing, with one query a day or a million.

**Where it misleads.** A tractor and a lorry do not share a load. If the motorbike breaks, the lorry never hears of it. Databases in one organisation share **the same fact**. The letter from 1901 is in the archive and in the index, and someone has to keep the two copies in agreement. The third vehicle adds no work to the first two. The third database may.

**What it hides.** The family can also hire the lorry on market day, driver and mechanic included. That is the managed service. It takes the workshop off the bill and leaves three things: learning to drive, paying the hire and accepting the rules of whoever hires it out. I come back to this further on.

## Airlines have done this sum with aircraft
Comparing with fleets is more than a figure of speech. Airlines have argued for decades about whether to fly a single model of aircraft. One model simplifies parts, training and crew rotas. Several models fit the size of the aircraft to each route. It is our discussion, with wings.

Alexander Brüggen and Levin Klose analysed 28 low-cost airlines and found a positive association between a standardised fleet and operating performance. Fleet size strengthens the association; variation in route length does not [@bruggen2010]. We read only the abstract, and it speaks of association, not of cause. It is also a chosen group: low-cost airlines live by repeating the same operation.

The question the comparison leaves behind is a good one. Are your "routes" alike, varying only in size? Then a single model can serve them all. Or is one of them a cargo flight in the middle of passenger flights? Then the ordinary aircraft will not do the job, however standard the workshop becomes.

# preveja
## Deciding request by request assumes that requests never cross
The first pass compared each request with the cost, one at a time. That is how most companies decide: a request arrives, someone does the sum, it is approved or not. The rule guarantees the best answer under one condition only, and it usually goes unsaid.

::: teorema When the isolated decision is the best decision
Let $T$ be the set of candidate technologies, $c_t$ the monthly cost of $t$ and $g_{t,u}$ its gain in use $u$. Choosing a set $S \subseteq T$ is worth
$$ V(S) = \sum_{u} \max_{t \in S} g_{t,u} - \sum_{t \in S} c_t , $$
with the maximum equal to zero when $S$ is empty. If each use has a gain with **one candidate only**, then approving exactly those $t$ with $\sum_u g_{t,u} > c_t$ maximises $V$.
:::

::: demonstracao
If each use $u$ has a gain with one candidate only, call it $t(u)$. The maximum in the formula is $g_{t(u),u}$ when $t(u) \in S$ and zero otherwise. So $V(S) = \sum_{t \in S} \big( \sum_{u : t(u) = t} g_{t,u} - c_t \big)$. The sum splits into terms, one per technology, and the term of $t$ does not depend on who else is in $S$. A sum of independent terms is largest when the positive ones go in and the negative ones stay out. $\blacksquare$
:::

The condition fails in two ways, and both are common. In **overlap**, two approved requests solve the same use. In **complementarity**, one technology serves a little of several uses and no single request justifies it. The Archive of Vila Nova has both. The first pass left out two options: switching on the text search that already comes with the relational database, for 400 a month of extra care, and a document database, which would serve sessions and family links moderately well. The numbers are still invented.

```python rodar
from itertools import combinations

USES = ("search", "session", "family")


def build(search_in_relational):
    return {
        "search index": ({"search": 9000}, 4200),
        "key-value": ({"session": 1500}, 4200),
        "graph": ({"family": 3800}, 4200),
        "document": ({"session": 1300, "family": 3100}, 4200),
        "extension": ({"search": search_in_relational}, 400),
    }


def balance(group, t):
    gain = 0
    for use in USES:
        options = [t[n][0].get(use, 0) for n in group]
        gain += max(options, default=0)
    return gain - sum(t[n][1] for n in group)


def study(search_in_relational):
    t = build(search_in_relational)
    groups = [g for n in range(6) for g in combinations(t, n)]
    one_by_one = tuple(n for n in t if balance((n,), t) > 0)
    best = max(groups, key=lambda g: balance(g, t))
    print(f"extension recovers {search_in_relational}")
    for name, g in ("one by one", one_by_one), ("best set", best):
        print(f"  {name}: {', '.join(g)} = {balance(g, t)}")


study(4000)
study(6500)
```

Read the first block. One by one, three requests pass, and the balance is 4,600. The best set has two, and the balance is 5,000. The extension went in because it pays for itself alone, only the search index was already doing its work. **Approving everything that pays for itself can yield less than approving less.**

In the second block one number changed: how much the relational database's own search recovers. At 6,500 instead of 4,000, the search index drops out of the best set. The turning point comes out of the sum: the index is worth $9{,}000 - 4{,}200 = 4{,}800$, the extension is worth what it recovers minus 400, and the two tie at **5,200**, or 58% of the gain. The first pass's decision therefore depends on a number that nobody at the Archive has measured. An afternoon with a hundred real searches on both options would answer it.

The document database entered both best sets with a margin of 200 a month. With gains estimated roughly, 200 is zero. And there is the constraint that the balance does not see: two people. It appears further on.

## "Graph-shaped data asks for a graph database"
It is the most intuitive forecast in the subject. A family tree **is** a graph. Anil Pacaci and colleagues, from the University of Waterloo, tested the intuition in 2017 with a social network workload that mixes reading and writing. They compared graph databases, triple stores and relational systems. They did not find clearly better performance in the specialised ones, and relational systems had the best overall result [@pacaci2017, p. 1 and 6].

Case closed? A 2026 test, from Wuhan University, has a finer answer. Zepeng Liu and colleagues used real data on scientific publications, with queries that mix table and graph, and checked that every system gave the same answer. The winner changed with the **shape of the question** [@liu2026, p. 12]:

```svg alt="Two bars. When the query starts from one exact item, graph systems lead in 51 of 54 cases. When it starts from a prefix, relational systems lead in all 18" legenda="Each bar adds up every query of that kind. Same data and same machines; the starting point of the question changed."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="14" y="32" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Starts from one exact item</text><text x="386" y="32" font-size="15" text-anchor="end" fill="#a9b7c6">54 queries</text><rect x="14" y="46" width="351" height="40" rx="4" fill="#34d399"/><text x="26" y="72" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">graph: 51</text><rect x="367" y="46" width="19" height="40" fill="#a9b7c6"/><text x="386" y="106" font-size="15" text-anchor="end" fill="#a9b7c6">others: 3</text><text x="14" y="140" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Starts from a prefix</text><text x="386" y="140" font-size="15" text-anchor="end" fill="#a9b7c6">18 queries</text><rect x="14" y="154" width="372" height="40" rx="4" fill="#6aaeff"/><text x="26" y="180" font-size="16" text-anchor="start" fill="#0f1419" font-weight="700">relational: 18</text></svg>
```

When the query starts from one exact item, two graph systems had the lowest time in 51 of 54 cases. When it starts from a prefix, which forces many items to be filtered first, two relational systems won all 18 of 18. And the distance grows with volume: in one group of queries with a fixed starting point, one graph system's advantage over PostgreSQL was 15 times on one dataset and 285 on another a thousand times larger [@liu2026, p. 11-12].

Notice what the pair of studies teaches about forecasting. "Is the data graph-shaped?" is a weak question. "Does the query start at one point and walk a few steps, in a very large dataset?" is a strong one. The Archive's family links start from one person and walk. The dataset has thousands of records, not billions. The study had not been through published review when we read it, leaves out workloads with heavy concurrent writing and covers a single domain [@liu2026, p. 3].

## "It has been measured, so it has been decided"
Two tests compare PostgreSQL and MongoDB. The one by the company OnGres, with PostgreSQL 11 and MongoDB 4.0, concluded that PostgreSQL was faster in almost everything, by 2 to 3 times with the data in memory and by 25 to 40 with data larger than memory [@ongres, p. 5-6]. The dissertation of Daniel Santos, at the Universidade Federal da Paraíba, compared the two with Brazilian electronic invoices and concluded the opposite: MongoDB was faster on **every** operator [@santos2021, p. 61-62].

Both may have measured correctly. See what changes.

| | OnGres | Santos, 2021 |
|---|---|---|
| Who did it | A company that specialises in PostgreSQL, paid by EnterpriseDB, which sells PostgreSQL | A master's student, with no declared tie to a supplier |
| Data | 4 GB and 2 TB of synthetic load; 200 million documents in the analysis | 50,000 and 100,000 invoices |
| Machine | 16 virtual cores and 64 GB of memory [@ongres, p. 10] | A virtual machine with two cores and **1 GB** of memory [@santos2021, p. 41] |
| Model in PostgreSQL | Document in `jsonb` for the analytical part | Invoice split across several tables |

An invoice stored whole and read whole, on a machine with 1 GB: the document avoids the joins and wins. It is a conclusion about that data, that shape and that machine. OnGres declares its sponsor and its own speciality, and publishes the code [@ongres, p. 3-4]. That is the right conduct, and the reader still has to discount.

A detail on page 10 shows why. PostgreSQL received a list of settings and a connection manager. For MongoDB, only the data folder was changed, with the explanation that it does not generally need much tuning [@ongres, p. 10-11]. It may be true. It is also the sentence the other side would dispute first.

Mark Raasveldt and colleagues, from the Dutch institute CWI, explain the mechanism. Whoever compares their own system with someone else's has little reason to configure the other one well, and the worse the rival, the better their own looks [@raasveldt2018, p. 3]. They built mock tests that show large differences where there should be none [@raasveldt2018, p. 1]. Pedro Onofre Santos came close to this at the Universidade Federal de Minas Gerais, comparing relational, document and graph for geographic data on phones: a fair comparison asks for a specific workload for each feature of the app, which the standard tools did not provide [@onofre2015].

The forecast that survives is a modest one: **someone else's test tells you what is possible, and yours tells you what is likely.**

# rodar
## The cap on the gain is the size of the share, not the speed of the new database
Where did "gains 9,000 a month" come from? Almost always from a sentence such as "the query becomes a hundred times faster". The speed can be real and the gain small. What is missing is how much of the wait **was** the query.

::: teorema The gain does not exceed the share
A piece of work takes $H$ hours a month, of which a fraction $f$ is the query that will speed up, and the rest does not change. If the query becomes $s$ times faster, the hours saved are
$$ P = H f \left( 1 - \frac{1}{s} \right) \;<\; H f . $$
:::

::: demonstracao
Before, the work takes $H(1 - f) + Hf$. Afterwards, $H(1 - f) + Hf/s$. The difference is $Hf - Hf/s = Hf(1 - 1/s)$. Since $1/s > 0$, the factor in brackets is less than 1, for any $s$. $\blacksquare$
:::

It is the reasoning known as Amdahl's law, used here with people's hours in place of processor time. Put numbers in. The Archive's team spends 400 hours a month answering research requests.

```python rodar
def hours_saved(hours, share, times):
    return hours * share * (1 - 1 / times)


hours = 400
for share in (0.05, 0.20, 0.80):
    cap = hours * share
    print(f"query = {share:.0%} of the wait, cap {cap:.0f} h")
    for times in (2, 10, 100):
        h = hours_saved(hours, share, times)
        print(f"   {times:3} times faster: saves {h:.0f} h")
```

With the query at 5% of the wait, a database a hundred times faster saves 20 hours, rounded, against 10 from one that doubles the speed. The other 95% is reading the old handwriting, opening the box, writing the reply. With the query at 80%, doubling the speed already gives back 160 hours.

Hence the first question for whoever proposes: **what share of the wait is the database?** Someone who does not know has no gain to compare with a cost yet. The program also shows why the second jump yields little. From 2 to 10 times, the 80% case gains 128 hours. From 10 to 100, it gains 29. If the current database, with a well-chosen index, reaches 10 times, the specialised one is competing for the rest.

## Part of the cost has been paid already, and part arrives all at once
The first pass used 35 hours per technology, equal and additive. It is a good first approximation. Look inside and three kinds of cost appear.

1. **What grows with each product.** Tested backups, upgrades, permissions, dashboards, training. Those are the 35 hours.
2. **What grows with each pair of products that share a fact.** The index has to follow the archive. Three products tied to the same source make two links. Three products that feed one another can make three, and four can make six. The rule "one source, and the rest derives from it" exists in part to keep that number low.
3. **What arrives whole on the first day.** The on-call rota is the typical case. If everything you had could wait until the morning, the first database that cannot wait inaugurates the rota.

**Where do the 35 hours come from?** Public figures are rare. The Guardian gives one: at least two months of engineering a year to look after MongoDB on its own machines [@guardian2018]. At 160 hours a month, that is 320 hours a year, close to **27 a month**. The conversion is this lesson's, and the paper says "at least". The 35 invented for the Archive are not far off. The best number is still your own. For one quarter, mark in the work log every hour spent on the database you already have: backup, upgrade, permission, incident, a colleague's question. A product the team has mastered costs less than the next one will, so the result serves as a floor.

The third kind usually stays off the spreadsheet, and in Brazil it has a sum of its own. The CLT, the Brazilian labour code, defines **sobreaviso**, a standby created for railway workers: the person stays at home waiting to be called, in shifts of up to 24 hours, and receives one third of normal pay for those hours [@clt1943, art. 244, § 2º]. Precedent 428 of the Superior Labour Court covers the case in which the company controls the person at a distance, by phone or computer, on a rota [@tst428].

Suppose one person is on standby for every hour outside working time. A month of 30 days has 720 hours. With 22 days of 8 hours worked, 544 remain. At one third of 120, that is 40 an hour:

$$ 544 \times 40 = 21{,}760 \ \text{a month} $$

Five times the 4,200 for the whole technology, and with two people alternating week on, week off, for ever. The sum is illustrative. Public servants follow their own statute, and the right figure depends on contract and collective agreement: that is a conversation for HR and the legal team. The shape of the sum, though, changes the question. **"May this database stay down until eight in the morning?"** is worth more, in money, than the choice of product.

The Archive's search index may. If it falls at night, the screen says that search returns in the morning, and lookup by document number carries on. That is what kept the price at 4,200. Had the decision been to put the visitor session in a separate database, its fall would bring down entry to the whole site, and the price would be another.

## One engine, three models: what the current database already does
Dan McKinley, who worked at the online shop Etsy, suggests an exercise before any adoption: **how would we solve this problem without adding anything?** The answer, he says, is almost never "it cannot be done"; it usually lies somewhere between "it can" and "it would be too much work" [@mckinley2015]. Do the exercise with the Archive's three requests, on an engine that fits in one file and comes with Python.

```python rodar
import sqlite3

b = sqlite3.connect(":memory:")
b.executescript("""
create virtual table letter using fts5(text);
insert into letter values
 ('receipt for the sale of the mill'),
 ('letter of manumission filed at the registry'),
 ('map of the river and the new mill');
create table session(key text primary key, value text);
insert into session values ('v-81', '{"language": "en"}');
create table child(mother text, name text);
insert into child values
 ('Rosa', 'Ines'), ('Ines', 'Bento'), ('Bento', 'Luzia');
""")
print(
    "search:",
    b.execute("select rowid from letter where letter match 'mill' order by rowid").fetchall(),
)
print("session:", b.execute("select value from session where key = 'v-81'").fetchone())
print(
    "family:",
    b.execute("""
with recursive d(name, degree) as (
  select name, 1 from child where mother = 'Rosa'
  union all
  select c.name, degree + 1
  from child c join d on c.mother = d.name
) select name, degree from d order by degree""").fetchall(),
)
```

Text, key and value, and a tree of descendants, in a single product. The search found documents 1 and 3. The session came back by its key. The recursive query went down three generations from Rosa.

The program proves that it **works**. It does not prove that it is good enough. The search here does not match "mills" in the plural or old spellings, does not correct typing mistakes and was tested on three sentences. That is exactly where a specialised index may begin to be worth it, and now there is a yardstick. Run a hundred searches by real people on both options and count how many found the document.

McKinley also tells the other side, and it is honest of him to do so. At Etsy they built the activity feed with what they already had, at more effort than it might have taken with Redis. Usage grew 20 times while nobody was watching, and nothing broke. Search with combined filters, on the other hand, was not practical in the language they used, and the company adopted Solr [@mckinley2015]. The criterion does not forbid new technology. It asks that the new thing solve what the current set does not.

The same turn has happened elsewhere, with numbers. 37signals replaced Redis with a relational database for the temporary storage of pages in Basecamp. Reads became about 40% **slower**. But the space became six times larger, on storage 80% cheaper, and the 95th percentile of request time fell from 375 to 225 milliseconds, because the stored page was now there when someone asked for it [@solidcache2023]. The measure of the part got worse and the measure of the person got better. It is this section's theorem seen from behind: the read was a small share of the wait, and the missing page was a large one.

# linhas
## How many people need to know each database
The phrase in the third interview question, "who can restore each one at three in the morning", can become a sum. It has an exact answer, almost always larger than people imagine.

::: teorema On-call coverage
A team of $p$ people keeps $r$ of them on call at a time, and any group of $r$ may turn up on the rota. For there always to be someone on call who can operate database $b$, it is necessary and sufficient that at least
$$ m = p - r + 1 $$
people can operate it.
:::

::: demonstracao
**Necessary.** Suppose only $k \le p - r$ people know it. Then $p - k \ge r$ people do not, and a whole shift can be made up of them. That night, nobody knows.

**Sufficient.** Suppose $m = p - r + 1$ know it. Then those who do not are $p - m = r - 1$. A shift has $r$ people, one more than that. At least one of them knows. $\blacksquare$
:::

The program checks the formula by brute force, building every possible shift.

```python rodar
from itertools import combinations, product


def covers(knowers, people, on_call):
    rotas = combinations(range(people), on_call)
    return all(set(r) & set(knowers) for r in rotas)


def minimum(people, on_call):
    for n in range(1, people + 1):
        for knowers in combinations(range(people), n):
            if covers(knowers, people, on_call):
                return n


print("people, on call: how many must know each database")
for p, r in product((2, 4, 8), (1, 2)):
    n = minimum(p, r)
    print(f"{p}, {r}: {n} each; for 3 databases, {3 * n} in all")
```

With one person on call at a time, the formula gives $m = p$: **everybody needs to know every database**. At the Archive, two people and three new databases make six trainings, three for each person, on top of the relational one that already exists. With two on call, a team of four still needs three people per database.

```svg alt="Grid with four people and three stores. Store A is known by three people and is covered. B is known by two and fails when Dora and Edu are on call together. C is known by all four, with one to spare" legenda="Each tick is a person who can operate that store. The number that covers is 4 minus 2 plus 1, that is, 3."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">4 people, 2 on call at a time</text><text x="128" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Bia</text><text x="180" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Caio</text><text x="232" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Dora</text><text x="284" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">Edu</text><text x="14" y="95" font-size="15" text-anchor="start" fill="#e6edf3">store A</text><rect x="108" y="72" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M119 90l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="160" y="72" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M171 90l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="212" y="72" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M223 90l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="264" y="72" width="40" height="34" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray='5 4'/><text x="320" y="95" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">covered</text><text x="14" y="141" font-size="15" text-anchor="start" fill="#e6edf3">store B</text><rect x="108" y="118" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M119 136l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="160" y="118" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M171 136l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="212" y="118" width="40" height="34" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray='5 4'/><rect x="264" y="118" width="40" height="34" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray='5 4'/><text x="320" y="141" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">gap</text><text x="14" y="187" font-size="15" text-anchor="start" fill="#e6edf3">store C</text><rect x="108" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M119 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="160" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M171 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="212" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M223 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="264" y="164" width="40" height="34" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M275 182l7 8 12 -16" fill="none" stroke="#34d399" stroke-width="3.5"/><text x="320" y="187" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">1 spare</text><rect x="206" y="112" width="100" height="46" rx="8" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="14" y="234" font-size="15" text-anchor="start" fill="#fb8b8b">Dora and Edu on call: nobody knows B.</text></svg>
```

Notice what does not help. Hiring more people **raises** the total number of trainings, because each new person joins the rota too. What helps is having more people per shift, having fewer products or creating a second line, one person per database who may be woken. The second line is the usual way out, and it turns a specialist into someone permanently on call. That arrangement has a name and studies of its own in [aula:heroi] and [aula:pessoachave].

Google publishes its minimum size: eight people for a team on a single site, with two on call at a time, so that nobody spends more than a quarter of their time on the rota [@spadaccini2016]. Two people look after the Archive. The distance between eight and two does not forbid being on call. It says that the Archive should promise nothing that depends on it.

## Whoever does not practise forgets, and too many databases dilute the practice
Training is not bought once. Tatel and Ackerman brought together 457 reports and 1,344 measures on procedural skills that fall out of use. Half of what training had gained was lost in about **6.5 months** when the measure was accuracy, and in about 13 when it was speed [@tatel2025]. The review deals with skills that have a motor component. Restoring a database from a terminal is not the same as operating a machine, and the number comes in here as an order of magnitude, on this lesson's own account. We read the abstract.

Join that to the frequency of incidents. If a database has $\lambda$ incidents a year, shared at random among $p$ people, the chance of someone going $m$ months without seeing any is, in the Poisson model, $e^{-\lambda m / (12 p)}$.

```python rodar
from math import exp


def unseen(incidents_a_year, people, months):
    return exp(-incidents_a_year / people * months / 12)


print("chance of going 6.5 months without handling one")
print("12 incidents a year, shared between the databases")
for databases in (1, 2, 4):
    row = []
    for people in (2, 4, 8):
        row.append(f"{unseen(12 / databases, people, 6.5):.0%}")
    print(f"{databases} database(s), teams of 2, 4 and 8:", *row)
```

The same dozen incidents a year, with one database and four people, leaves a 20% chance of someone going 6.5 months without practice. Shared among four databases, 67%. **Nobody became less competent. The practice was sliced.**

The reading has an uncomfortable side. A database that hardly ever gives trouble is a blessing and also a trap: when it fails, nobody remembers the procedure. Google calls this operational underload, and recommends sizing the team so that each person is on call at least once or twice a quarter, with simulations to fill the gap [@spadaccini2016]. For the Archive, the translation is cheap: one restore drill a quarter, per product, done by whoever did **not** do the last one. Three products are twelve drills a year. That number belongs in the 35-hour sum.

The contrary evidence exists too and has to come in. Sriram Narayanan and colleagues followed 88 people through 5,711 software maintenance tasks. Specialising raised productivity. Variety also mattered, in a non-linear way: **too much variety** gets in the way of learning, and the best result came from balance. And when someone left the group, losing that person's varied experience weighed more than losing the specialised kind [@narayanan2009]. Two or three products may train better professionals than one. The study does not say where the point lies for databases, and neither does this lesson.

## "If she always picks up, then it's covered"
The formula asks everyone on the rota to know each database. In practice, the sum is often balanced another way: someone picks up outside the rota, and the dashboard stays green. The breakdown recovery company in this scene, with its people and numbers, is fictional.

The sentence in the title belongs to Adalberto, who coordinates five people. The company rescues cars stranded on the road, 24 hours a day. For twenty months, a graph database has been choosing the recovery truck that gets there first. Only Ligiane knows how to mend it. The conversation went like this:

**Ligiane:** I want three weeks' leave in May. And I want to stop being the only one.

**Adalberto:** The leave, yes. The rest is covered, you always pick up within ten minutes. I can get you an extra 1,500 a month.

**Ligiane:** The extra is good, and I almost took it. It pays me to go on being the only one.

**Adalberto:** There aren't many calls. One a month.

**Ligiane:** It was 23 nights in twenty months. On 19 of them, I wasn't on the rota.

Adalberto looks at the records. On paper, each person covers one week in five. For this database, Ligiane covers all 52 in the year. She doesn't travel where there is no signal. She sleeps with the volume up.

### What she took a while to say
Ligiane doesn't hide the other half. She likes being the one who solves it. The director knows her by name because of those nights, and she can't tell how much of that will be left once she has taught the others.

Her colleagues have a point too. Whoever learns goes onto the list of people who get woken. Two have already said, half seriously: "I'd rather not know". And Abelardo, who proposed the database, was promoted and is in another area. His project ended on the day it went live.

### Is one call a month too few to matter?
Eva Bamberg and colleagues followed 31 people from an IT services company, on four days on call and four days off call. On call, there was more irritation, lower mood, and less social life and housework. Those who were called in and those who were **not** did not differ significantly. Cortisol, a measure in the body linked to stress, did not change [@bamberg2012]. It is a small group, and we read the abstract.

Carla Ziebertz and colleagues came close to this with 157 Dutch workers. Tiredness went with the stress of not knowing whether the phone would ring, and not with the hours on call or the number of calls. It is a snapshot of a single moment, and the authors warn that it doesn't prove a cause [@ziebertz2015]. The two studies answer Adalberto: fewer calls may not give Ligiane her nights back. What ties her down is the possibility.

### The small hours can get a little worse
They put the paths on the same sheet.

- **Pay the extra.** That is 18,000 a year, and in May nobody knows how to mend anything.
- **Teach the other four.** That is 120 hours, not counting the drills. It solves the matter on paper and spreads the bad night across five homes.
- **Take the database out of the night.** If it goes down between 10 pm and 6 am, the system picks the truck by straight-line distance, with the relational database that everyone knows. Nobody is woken. In a test with past nights, the mean wait went from 31 to 38 minutes.
- **Go back to the relational one for good.** That is 900 hours, and the seven minutes are lost for ever.

They choose the third, with two people trained to do the repair by day. The cost falls on someone who isn't in the room. On a night when it fails, there are about 22 call-outs. Added up, that is 154 more minutes of waiting on the hard shoulder. That is why Adalberto doesn't decide alone. He takes the number to the director, with an exception already written: a child, an injured person or a road with no hard shoulder leaves the automatic queue and goes to an operator. The nights Ligiane has already done are another conversation, with HR and the lawyers, and she has the record of the 19.

::: exercicio Ask to stop being the only one
Only you know how to operate a piece that fails at night. Write the request to your manager, in up to six sentences.
:::
::: solucao
One version: "In twenty months I was called on 23 nights for the routing database, and on 19 of them I wasn't on the rota. From 1 May I won't be picking up outside my week any more, and I want the handover to be ready before then. I propose that, at night, the system uses the distance rule, and that two people learn the repair with me, 30 hours each, in April. That puts the fleet report back by about two weeks; would you rather delay that or something else? What changes for the customer is seven more minutes on the nights it fails, and that decision is neither mine nor yours. Can we take it to the director by the 10th?"

**Marking, from 0 to 5.** Brings the number of nights outside the rota (1). Sets a limit with a date, without a threat (1). Offers a way to do the handover, with its hours (1). Says what is delayed or gets worse (1). Takes the decision to whoever can make it (1). Apologising for having leave costs a point.
:::

**One step up.** A principal asks, for each product, how many times someone was called who wasn't on the rota. The director, Marcolino, approved the database in forty minutes, in a demonstration at three in the afternoon, and nobody mentioned three in the morning. He promoted the person who delivered and didn't ask who would stay behind. In Ligiane's review he wrote "indispensable", as praise. Read again, the word describes a risk that he took in her name.

## Choosing the best set is a hard problem, and your company is small enough to solve it
Choosing technologies whose gains overlap has a known structure: opening facilities at a fixed cost to serve customers at a gain. It is the classic facility location problem. There is a reason why nobody finds a short rule that is always right.

::: teorema The best portfolio is hard in the general case
Deciding whether there is a set $S$ with $V(S) \ge v$ is NP-complete.
:::

::: demonstracao
**It is in NP:** given $S$, working out $V(S)$ takes time proportional to the size of the table.

**It is as hard as set cover.** In that problem there are $n$ elements, a family of sets $A_1, \dots, A_q$, and the question is whether $k$ of them, with $k \le q$, cover every element. Build a candidate $t_i$ for each set, with $c_{t_i} = 1$. Build a use for each element, with $g_{t_i, u} = q + 1$ if $u \in A_i$ and zero if not. Ask for $v = n(q+1) - k$.

If $k$ sets cover everything, choosing their candidates gives $V \ge n(q+1) - k$. In the other direction, suppose $V(S) \ge n(q+1) - k$. If some use were left uncovered, the gain would be at most $(n-1)(q+1)$, and $V(S) \le n(q+1) - (q+1) < n(q+1) - k$, since $k \le q$. A contradiction. So everything is covered, the gain is $n(q+1)$ and $|S| \le k$. The construction takes polynomial time, and set cover is NP-complete. $\blacksquare$
:::

Uriel Feige showed that even approximation helps little: covering within a factor better than the logarithm of the number of elements is not feasible, under a standard assumption of complexity theory [@feige1998].

Now the practical part. The difficulty belongs to the general case, which grows. With 8 candidates there are 256 sets, and a spreadsheet examines all of them. **The result is no reason to give up. It is a reason to distrust the rule of thumb**, such as "approve what pays for itself" or "start with the largest gain". They are shortcuts for a problem in which a shortcut can be wrong, and at your size no shortcut is needed.

## How much it is worth to measure before choosing
The portfolio sum showed that the decision turns when the relational database's own search recovers more than 5,200. Nobody knows that number. We can say how much finding it is worth, with an idea that Ronald Howard formalised in 1966: the value of a piece of information joins the probabilities with the effect of the decision it may change [@howard1966].

Suppose the team, before testing, believes in three scenarios: 3,000 with a 30% chance, 5,000 with 40% and 7,000 with 30%.

```python rodar
scenarios = [(0.3, 3000), (0.4, 5000), (0.3, 7000)]
index = 9000 - 4200


def extension(recovers):
    return recovers - 400


mean = sum(p * extension(r) for p, r in scenarios)
without_test = max(index, mean)
with_test = 0
for p, r in scenarios:
    with_test += p * max(index, extension(r))
print(f"index {index}, extension on average {mean:.0f}")
print(f"decide now: {without_test:.0f} a month")
print(f"decide after the test: {with_test:.0f} a month")
extra = with_test - without_test
print(f"the test is worth up to {12 * extra:.0f} a year")
```

Deciding now, the index wins narrowly: 4,800 against 4,600 on average. If the test comes first, the team changes option in the good scenario and ends with 5,340 on average. The difference, 540 a month, is the most the answer is worth paying for. Over a year that is 6,480. An afternoon with a hundred searches costs far less.

The limit shows as well. If all three scenarios fell below 5,200, the test would be worth **zero**: any result would lead to the index. **Measure what can change the decision, and stop measuring the rest.** Many of the performance tests done before a choice fail this yardstick. They compare two options already known to be fast enough, and leave out the hour of the restore.

## Backups of two databases do not make a backup of both
In 2018 Guy Pardon, Cesare Pautasso and Olaf Zimmermann asked an awkward question. Backing up one database is a command. How do you back up an application that lives in several? If each is copied at its own time, without stopping the others, the restored set may correspond to no moment that ever existed. They frame the choice with three qualities: backup, availability and consistency, of which only two live together [@pardon2018, p. 1]. And they catalogue the damage: broken links, orphan state and missing state [@pardon2018, p. 4-5].

They speak of microservices, and the part about services belongs to [aula:bancoserv]. The problem already exists with one application and two products. Look at the Archive, where each backup remembers the world up to a certain fact.

```python rodar
facts = [
    ("save", 1, "letter"),
    ("save", 2, "record"),
    ("delete", 2, None),
    ("save", 3, "map"),
]


def archive(up_to):
    docs = {}
    for action, n, kind in facts[:up_to]:
        if action == "save":
            docs[n] = kind
        else:
            docs.pop(n)
    return docs


def build_index(docs):
    return {kind: n for n, kind in docs.items()}


def check(name, docs, index):
    ghosts = [n for n in index.values() if n not in docs]
    silent = [n for n in docs if n not in index.values()]
    print(f"{name}: ghosts {ghosts}, not searchable {silent}")


check("different hours", archive(4), build_index(archive(2)))
check("newer index", archive(2), build_index(archive(4)))
check("rebuilt index", archive(2), build_index(archive(2)))
```

Restoring today's archive with yesterday's index produces both failures at once. There is a ghost: the deleted record comes back to the search. And there is a silent one: the map exists and nobody finds it. Restoring an index **newer** than the archive is no better. The third line has no defect, and the reason is a property chosen in the design.

::: teorema One source, one backup
Suppose the whole content of the derived database is $I = \varphi(A)$, where $A$ is the state of the source and $\varphi$ is a fixed function. Then, restoring the source to a state $A'$ that existed and recomputing $I' = \varphi(A')$, the pair $(A', I')$ equals what the system would have with the source at $A'$ and the derived one up to date.
:::

::: demonstracao
With the source at $A'$ and the derived one up to date, the content of the derived one is $\varphi(A')$, by hypothesis. That is what was recomputed. $\blacksquare$
:::

The proof has one line because the hypothesis does all the work. What breaks it is anything that lives **only** in the derived one: the relevance score that the team adjusted by hand in the index, the session that never went through the relational database, the nickname someone saved in the document store. At the first piece of data with no other home, the derived one has become a source. It now needs a backup of its own, matched with the other, and the price moves up a category.

```svg alt="The archive feeds a dashed index, which only derives, and another store that knows something on its own. One backup of the archive serves the pair with the index; the other store needs a second backup, agreed in time" legenda="The dashed box can be deleted. The red one cannot, so it brings a backup of its own and the duty to agree the times."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="14" y="54" width="140" height="74" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="84" y="86" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Archive</text><text x="84" y="106" font-size="15" text-anchor="middle" fill="#a9b7c6">the source</text><rect x="246" y="14" width="140" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="316" y="40" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Index</text><text x="316" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">only derives</text><rect x="246" y="118" width="140" height="62" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="316" y="144" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Other store</text><text x="316" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6">knows something</text><path d="M154 80L236 52" stroke="#6aaeff" stroke-width="2.5"/><path d="M246 48l-14 -2 5 13z" fill="#6aaeff"/><path d="M154 104L236 138" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M246 143l-14 1 5 -13z" fill="#a9b7c6"/><path d="M84 128V175" stroke="#34d399" stroke-width="2.5"/><path d="M84 184l-7 -12h14z" fill="#34d399"/><rect x="14" y="184" width="140" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="84" y="207" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">One backup</text><text x="84" y="227" font-size="15" text-anchor="middle" fill="#a9b7c6">serves both</text><path d="M316 180V213" stroke="#fb8b8b" stroke-width="2.5"/><path d="M316 222l-7 -12h14z" fill="#fb8b8b"/><rect x="226" y="222" width="164" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="308" y="245" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">A second backup,</text><text x="308" y="265" font-size="15" text-anchor="middle" fill="#a9b7c6">agreed in time</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M154 80L240 51"/></circle></svg>
```

That gives a buying criterion that does not depend on brand. **One more database that only derives costs far less than one more database that knows something on its own.** When you can choose, make the second product disposable, as the first pass did with the index. Lesson [aula:leituramodelo] deals with continuous updating and with the time to rebuild.

## Each supplier's calendar starts to rule yours
A product brings a diary with it. The policies below were read on 29 December 2026.

| Product | Support window of a major version | What it forces |
|---|---|---|
| PostgreSQL | 5 years; a new version a year; fixes at least every two months [@pgversao2026] | One large upgrade every 5 years at the latest |
| MongoDB, on the dedicated service | 5.0 lasted from July 2021 to October 2024; 8.0 runs from October 2024 to October 2029 [@mongociclo2026] | The window changed length between versions |
| Elasticsearch | The later of 30 months from release and 18 months from the next version [@elasticciclo2026] | The end depends on the date of a version not yet out |

Over ten years, a window of five forces at least two large upgrades per product. Three products are six projects. Each has tests, a maintenance window and a chance of surprise. And one diary bumps into another, because the library that connects the two also has supported versions.

The licence is another part of the diary. Redis was distributed under a permissive licence up to version 7.2. From 7.4 to 7.8 it moved to two licences that the company itself says are not open source. From 8 onwards, the user chooses among three, and one of them is open [@redislicenca2026]. Whoever had Redis at home had to stop, read and decide, without having asked for anything. **Each product is also a place where someone else's decision may arrive.** What to do about that dependence is the subject of [aula:lockin].

# quebre
## Four companies, four directions
Engineering accounts are written by those who stayed, about what went well. Read together, they still teach, because they point in different directions.

| Who | From where to where | The stated reason | What the account does not measure |
|---|---|---|---|
| Facebook Messenger | HBase to MySQL with a new engine | Storage had become flash memory, and HBase ran out of processor before using the space [@matsunobu2020, p. 3227] | How much it cost to build the engine |
| Auth0 | Search from Elasticsearch to PostgreSQL | Hundreds of thousands of distinct fields across customers; up to 10 million writes a minute in bulk, against 300,000, at similar cost and with less operation [@auth02018] | Whether another index design would have solved it |
| Discord | Cassandra to ScyllaDB | On-call staff paged frequently and costly maintenance; from 177 to 72 machines [@discord2023] | How much came from the new layer that groups requests |
| 37signals | Queue in Redis to a relational database | Seven libraries to run jobs; easier debugging with everything in one place [@solidqueue2023] | Long-term effect; the text has weeks of use behind it |

Three observations that none of the accounts makes.

**Three went from a specialised store to a relational one, and one went from one specialist to another.** Discord did not conclude that specialised is bad. Trillions of messages written by channel are the kind of load that engine exists for. 37signals has millions of jobs a day, and a relational database copes.

**The hardware changed the winner.** In 2010, HBase was a good choice for Messenger because the load was mostly writing and disks spun. Years later, with flash memory, it no longer was. The decision was not wrong: it **expired**. The authors remark that returning from NoSQL to SQL for performance may surprise people, and that architecture, modelling and the ability to tune mattered more than the cost of parsing SQL [@matsunobu2020, p. 3227].

**There is a third door between staying and switching.** In Facebook's main database, the team kept MySQL and changed the **engine** beneath it. The reason was explicit: rewriting the programs for a new database could take years [@matsunobu2020, p. 3217]. Space fell from 2,187.4 to 824.4 GB on one instance, 62% less [@matsunobu2020, p. 3227]. The engine layer changed, and the model and product layers stayed. It is the cheapest version of specialising, when the product offers it.

## The name of the guarantee is not the guarantee
Changing product changes the meaning of words that look the same. Kyle Kingsbury, who tests databases with the Jepsen project, examined MongoDB 4.2.6 in 2020, when the product's page advertised full transactions. Even at the strongest levels of reading and writing, he observed violations of the promised guarantee. The factory defaults allowed writes to be lost, and a transaction could silently lower the level of safety that the person had asked for on the collection [@kingsbury2020]. The company attributed the anomalies to a defect in the retry mechanism and scheduled a fix for 4.2.8 [@kingsbury2020]. The test is of an old version and does not describe today's product.

The lesson that stays is about teams. Someone who spent ten years on a relational database reads "transaction" and assumes what they learned there. The detail that contradicts it is in the documentation, on a page nobody opened because the word was familiar. **A new product asks you to distrust the familiar terms first.**

The difference in meaning reaches even SQL, which everybody thinks they know. Put the same four questions to two real relational databases.

```python rodar
import sqlite3

import duckdb

questions = {
    "7 / 2": "select 7 / 2",
    "'ANA' like 'ana'": "select 'ANA' like 'ana'",
    "null in the order": "select x from t order by x",
    "sum of nothing": "select sum(x) from t where x > 9",
}
setup = """create table t(x integer);
insert into t values (1), (null);"""

a = sqlite3.connect(":memory:")
a.executescript(setup)
b = duckdb.connect()
b.execute(setup)
for name, sql in questions.items():
    one = [r[0] for r in a.execute(sql).fetchall()]
    two = [r[0] for r in b.execute(sql).fetchall()]
    print(f"{name}: SQLite {one}, DuckDB {two}")
```

Seven divided by two gives 3 in one and 3.5 in the other. One finds "ANA" when you look for "ana"; the other does not. The unknown value comes first in one and last in the other. Only the sum of nothing agrees. **Neither of them is faulty.** Each has its own rule, and the rules are documented. The defect is born when the same fact lives in both and someone compares the screens. An average worked out in the reporting database does not match the one at the front desk, and the team spends days hunting for a loss of data that never happened. Gashi and colleagues met the problem when they wanted to run the same script on four products: even where the standard is shared the syntax changes, and each offers features outside it [@gashi2007, p. 4].

The wrong assumption may also be at the front door. Ferrari and colleagues examined 67,725,641 internet addresses between October 2019 and March 2020 and found **12,276** misconfigured non-relational databases, reachable without a password. On 742 websites, someone who had not signed in could write [@ferrari2020]. The abstract attributes part of the problem to the factory configuration, which did not demand authentication. The team need not be careless to fall into this. It need only have brought, from the database it knows, the assumption that the password comes switched on.

## The request to erase has to find every copy
The copy that became the truth, in the first pass, has a legal side. Brazil's data protection law, the LGPD, gives people the right to ask for the erasure of data processed with their consent, with exceptions [@lgpd2018, art. 18, VI]. It also obliges whoever processes data to adopt security measures from the design of the service [@lgpd2018, art. 46]. The law speaks of data. It draws no line between the table, the index, the session and the backup from the day before yesterday.

Each product erases in its own way. One marks the row and cleans up later. Another writes a note that the thing is dead and frees the space only when files next merge. An index may keep the word after losing the document. With one database, the question "has this been erased?" has one owner and one procedure. With four, it has four, and the honest answer is the slowest one's.

For a public archive there is the opposite obligation too. Law 8,159 of 1991 says that records of permanent value cannot be sold off and do not lose protection with time, and provides for criminal, civil and administrative liability for whoever destroys them [@arquivos1991, art. 10 and 25]. The Archive of Vila Nova has to **guarantee that it erased** some data and **guarantee that it did not erase** other data. Separating source from derived helps with both: permanent keeping lives in the archive, and the rest can be destroyed and rebuilt. Which record falls under which rule is a question for the archivist and the legal team.

## When having a single database is the mistake
So far the lesson has pushed towards few products. It must say when that direction fails, with the same rigour.

**When the difference exceeds ten times and the share is large.** The criterion of Stonebraker and colleagues is still useful. An analysis that reads 7 columns from a table with 212 moves nearly two orders of magnitude less data in a column engine [@stonebraker2007, p. 3]. No index turns a row engine into that. Forcing the transactional database to do the analytical one's work is a saving paid for every day.

**When one use harms another.** A heavy search and the front desk on the same server compete for memory and disk. There the gain from separating is **isolation**, not speed. A second installation of the same product may solve it, with no new body of knowledge. Test that way out first.

**When the defect belongs to the product itself.** There is a serious argument in favour of variety, from reliability engineering. Ilir Gashi, Peter Popov and Lorenzo Strigini gathered 181 bug reports from four SQL databases and ran each script, where possible, on all four. Few defects hit two products, and **none** hit more than two [@gashi2007, p. 2 and 8]. Many failures were wrong answers, with no message at all. A second product, comparing answers, would notice. A replica of the same product would repeat the error with confidence.

::: debate Does variety protect or expose?
**It protects**, say Gashi and colleagues: defects rarely coincide between products. **It exposes**, says operational practice: each product is one more door, one more diary and one more body of knowledge to lose.

The two are talking about different arrangements. The variety that protects is **redundant**: two products do the same work, and one checks the other. Ordinary polyglot persistence is **divided**: each product does one job, and none checks anybody. There, the system has everyone's defects and nobody's protection. Whoever cites diversity to defend five databases, one for each use, is borrowing the other arrangement's argument. The authors themselves caution that the sample is of reported defects, not of failure rates, and that the result is not definitive proof [@gashi2007, p. 11]. The distinction between the two arrangements is this lesson's.
:::

## Leaving costs, and most of the cost is not copying data
A proposal to come in rarely carries the price of going out. The Guardian's account lets us write the list, because the team told of its stumbles [@guardian2018].

- **A second version of the program.** The old code had MongoDB details as far up as the controller layer. Duplicating the whole interface was safer than adapting it.
- **A temporary go-between** that sent each request to both versions and compared the answers. It found subtle differences. It also fell over, more than once, because it had been built in a hurry to last a short time.
- **A script that restarts from where it stopped** and checks item by item. Copying more than 2 million items took longer than a working day.
- **The leftovers nobody remembered.** At the end, while deleting the old code, they found that the integration tests still used the old version.

Copying the data was one line of the list. Facebook describes something similar on leaving HBase: double writing and reading during the transition, together with a refactoring of the application [@matsunobu2020, p. 3227]. The techniques belong to [aula:migrarbanco] and [aula:dualrun]. For the decision to come in, a short rule helps: **divide the estimated cost of leaving by the years you expect to stay and add it to the monthly sum.** An exit of 1,200 hours, over five years of use, adds 20 hours a month to the 35. The Archive's graph, which lost narrowly, now loses by a wide margin. The search index, which only derives from the archive, has a cheap exit: switch it off, and the screen goes back to searching the old way.

It is one more reason for the second product to be disposable. What keeps nothing of its own does not need migrating.

## Hiring with the mechanic included
"We use the managed service, so the cost is gone." How much of it goes? Amazon reported that when it moved its retail business off Oracle, nearly 7,500 databases and 75 petabytes, administrative overhead fell by 70% [@awsoracle2019]. The account is the supplier's, about its own product, and compares old commercial databases with in-house services. Take 70% as the ceiling of a favourable case.

Apply it to the Archive. Of the 35 hours, 10.5 would remain, or 1,260 a month, plus the hire. The graph, which gains 3,800, would start to pay for itself if the hire stayed below 2,540. It is the first review trigger that the first pass wrote down, now with a number.

What stays in the 10.5 hours? What the supplier has no way of doing: modelling, choosing indexes, giving and removing permission, reading the bill, testing whether the restore brings back **what you need**, keeping the derived one up to date. The coverage theorem still holds for that part. And the Guardian shows that the label guarantees nothing: the management tool they bought to have administration without the work demanded, itself, slow upgrades and specialist knowledge [@guardian2018].

## Who pays and was not in the meeting
The gain from a new technology tends to go to whoever proposes it: a line on a CV, curiosity, a beautiful problem. McKinley is direct about this. If the question "how would we do it with nothing new?" reveals that the problem is the wish to use the technology, stop there [@mckinley2015]. The wish is legitimate and deserves a place, such as a prototype with an end date. The place is not production.

The cost goes to whoever answers the calls. Within that group, it weighs most on those with least slack: whoever joined after the person who chose, whoever looks after someone at night, whoever cannot change jobs because of a rota. A decent proposal carries, on its first page, **the name of the person who will operate it and that person's signature**. If the only signature belongs to whoever will write the code, the sum is incomplete.

# agora
## A sheet for the request for a new database
Before the exercises, the tool. It is one page, filled in by whoever proposes and read by whoever operates. Each line comes from a part of the lesson. The example is the Archive's.

| Question | The Archive's answer for the search index |
|---|---|
| Which use, and what share of the wait is it? | Finding documents by their text; 60% of the 400 monthly hours |
| What does the current product do for this use? | Finds 41 of 100 real searches |
| And with the extension that already exists? | Finds 58 of 100 |
| And with the new product? | Finds 87 of 100 |
| Does the new data exist anywhere else? | Yes. The index only derives from the archive |
| How long does a rebuild from zero take? | 3 hours, measured with the whole archive |
| May it stay down until eight in the morning? | Yes |
| Who will operate it, by name, and have they accepted? | The two people on the team |
| Who restores it, and when did they rehearse? | Both; drill booked for March |
| What do we switch off or stop doing? | The parallel spreadsheet of subjects |
| What number would make us give up within a year? | Fewer than 75 in 100 searches, or more than 50 hours a month |

The values are invented. Two lines usually come in blank: the last but one and the last. The last but one asks for an exchange, because products add themselves and do not remove themselves. The last writes the exit condition today, while nobody has to defend what they chose. McKinley asks for something similar when the novelty replaces a part: a commitment and a timeline to migrate what was old [@mckinley2015].

For the next step, designing data in more than one model, Cristofer Zdepski's dissertation at the Universidade Tecnológica Federal do Paraná proposes a method with sub-steps that goes from conceptual to logical design, combining relational and aggregate-oriented models. Its starting point was the lack of a consolidated method for this [@zdepski2019].

## Exercises
::: exercicio 1. In which layer is the change?
Classify each change as one of model, engine, product or installation, and say whether it creates a new body of knowledge for those who operate: (a) storing the address as a document in a column of the relational database; (b) a second copy of the same product for reports; (c) replacing the B-tree with files that merge, inside the same product; (d) moving sessions to a key-value store.
:::
::: solucao
(a) **Model.** The shape of the data and the way of querying change. Operation stays the same. (b) **Installation.** No new product; there is one more machine and a delay to watch. (c) **Engine.** The programs do not change. Those who operate learn new signals, such as the queue of files waiting to merge. It is an intermediate body of knowledge. (d) **Product**, and with it installation and nearly always model. It is the only one that inaugurates the full 35 hours.
:::

::: exercicio 2. The share
Opening the site takes 1,200 ms, of which 90 are reading the session. A key-value store would read it in 3 ms. How much does the person gain, in milliseconds and as a percentage? Which other part would you look at first?
:::
::: solucao
They gain $90 - 3 = 87$ ms. The new wait is 1,113 ms, a fall of $87/1{,}200 = 7.25\%$. The cap, with an instant read, would be 7.5%. The other 1,110 ms deserve the investigation. Before changing product, also find out why a read by key takes 90 ms on the current database. A missing index is a common cause, and mending it adds nothing to the garage.
:::

::: exercicio 3. The rota
A team has six people, with two on call at a time, and three products. (a) How many people need to know each one? (b) How many trainings in all? (c) The company accepts at most two trainings per person. How many products fit? (d) What changes with three people per shift?
:::
::: solucao
(a) $6 - 2 + 1 = 5$. (b) $3 \times 5 = 15$. (c) There are $6 \times 2 = 12$ training places, and each product uses 5. Two fit, with 2 places left over. (d) Coverage falls to 4 per product, and $12 / 4 = 3$ products fit. The price is that each person is on call half the time instead of a third. The extra place was paid for in sleep.
:::

::: exercicio 4. The portfolio
Three uses: report, search and map. Four candidates, with monthly gains in that order and a cost: P (6,000, 0, 0; cost 4,000), Q (0, 5,000, 0; cost 4,500), R (5,000, 4,000, 0; cost 5,000), S (0, 0, 3,900; cost 4,000). (a) Which pass the isolated decision? (b) Which is the best set? (c) How much is lost by following the isolated decision?
:::
::: solucao
(a) P gains 2,000 net, Q gains 500, R gains $9{,}000 - 5{,}000 = 4{,}000$ and S loses 100. P, Q and R pass.

(b) Test the sets. {R} is worth 4,000. {P, Q} is worth $11{,}000 - 8{,}500 = 2{,}500$. {P, R} is worth $6{,}000 + 4{,}000 - 9{,}000 = 1{,}000$. {Q, R} is worth $5{,}000 + 5{,}000 - 9{,}500 = 500$. Adding S takes 100 off any of them. The best is **{R}**, with 4,000.

(c) {P, Q, R} is worth $11{,}000 - 13{,}500 = -2{,}500$. Approving everything that pays for itself makes a loss, and the distance to the best set is 6,500 a month. R is not the best in any use. It is second in two, and wins because of it.
:::

::: exercicio 5. Source or derived?
For each piece of data, say whether the second database is still disposable: (a) a search index fed by the archive; (b) the same index, with a list of synonyms that the librarian edits on its screen; (c) a count of visits per document, saved only in the key-value store; (d) a column copy of the archive, rebuilt every night.
:::
::: solucao
(a) Yes. (b) Not any more. The list of synonyms lives only there. The mend is to keep it in the archive and load it into the index, and everything is a function of the source again. (c) No. It has become the source of the count. Ask whether losing the count matters: if not, it is disposable by choice, and that has to be written down. (d) Yes, with up to a day's delay.
:::

::: exercicio 6. A short proof
Show that, if each candidate may serve several uses with overlapping gains, the isolated decision can err **only** by approving too much, and never by rejecting someone the best set uses. Or give a counterexample.
:::
::: solucao
**It is true.** Let $S^*$ be a best set and $t \in S^*$. Removing $t$ cannot raise the value, so $V(S^*) - V(S^* \setminus \{t\}) \ge 0$. That difference is $\sum_u \big( \max_{S^*} g_{\cdot,u} - \max_{S^* \setminus \{t\}} g_{\cdot,u} \big) - c_t$. In each use, what $t$ adds to a group's maximum does not exceed $g_{t,u}$. So $\sum_u g_{t,u} - c_t \ge 0$: on its own, $t$ makes no loss. The only ones left out by the isolated decision are those that break even, with a balance of zero.

The practical consequence is good. **Screening one by one is a valid filter**, as long as the sum adds **all** of the candidate's uses. Whoever it rejects can be forgotten. Whoever it approves still has to compete for a place in the set. The Archive's document database passed only because the sum added two requests that had arrived separately.
:::

## A qualifying case
::: exercicio 7. The credit cooperative
Cooperativa Serra Clara, which is fictional, has 40,000 members, six engineers and one relational database. An architect proposes three products: a graph database to find fraud in networks of accounts, a key-value store for the app's session and a column store for reports.

The available facts contradict one another:
- Network fraud cost 380,000 last year. The risk team says half would be avoided with the neighbourhood query. The equivalent query on the relational database takes 40 seconds, and the block has to decide in 2.
- A consultant from the graph supplier showed the query in 15 ms, in a test of his own, with his own data.
- The session uses 4% of the database's capacity. The app team says it "is going to be a problem".
- End-of-month reports leave the app slow for three hours.
- Four of the six people are already on call, one at a time. Two have said they will not accept any more.
- The board wants a decision today.

Write the recommendation on one page.
:::
::: solucao
There is no single answer. A good one goes through these points.

**Reports.** The damage is real and monthly. It is a conflict between uses, and the first way out is to separate the **installation**: a replica of the same product for reports. No new body of knowledge, and it can be tested in days. The column store comes back to the table only if the replica is not enough.

**Session.** 4% of capacity is not a measured problem. The answer is a trigger: review it if it passes 20%, or if reading the session passes a certain time. Refusing with a number is different from refusing.

**Fraud.** Here the gain may be large: half of 380,000 is 190,000 a year, almost 16,000 a month. The "half" is an estimate from an interested team, and a third would still give more than 10,000. The consultant's 15 ms are worth something as a possibility. The path is a trial with a deadline: one month, the cooperative's data anonymised, three competitors (the current query with its index rebuilt, the same query with limited depth, the graph) and the right question, "does it decide in 2 seconds, and with how many correct calls?". The neighbourhood starts from **one** account, and that is the shape of question where the graph tends to win.

**On call.** With one person at a time, everyone on the rota needs to know each product. The fraud block works through the night. If the graph comes into the path of the block, its fall needs a rule: release, hold or cap the amount. The business decides that, in writing.

**Today.** The replica, the session trigger and the trial can be decided today. Deciding today to buy the graph would exchange one month of trial for years of operation.

**Marking criteria.** Worth more: separating the four layers (2 points); treating each request on its own evidence, without approving or refusing in bulk (2); using the share or the net gain with the sum worked out again (2); including those who operate, with the rota (2); writing a trigger and an exit (1); saying what is not known (1). Points are lost by recommending the graph on the supplier's test, and by refusing it on principle.
:::

## A small piece of research you can do
**Question.** How many hours a month does each data product cost in your organisation, and who spends them?

**Method.** List the products in production that store data. For eight weeks, ask those who operate to mark, in half-hour blocks, the product and the activity: backup, upgrade, permission, incident, synchronisation, question. At the end, interview each person for twenty minutes with one question: "what did you avoid doing because you did not know how?".

**Data.** Hours per product and per person, and the list of what was avoided.

**What the result allows.** Replacing the invented 35 hours with your own numbers, and seeing whether the practice is concentrated in one person.

**Threats to validity.** Eight weeks may miss every large upgrade. Marking hours changes behaviour. And nobody should be judged by this record: if it turns into a demand, the numbers stop being true. Agree that beforehand, in writing.

# lembrar
## What is firm and what is a bet
| Statement | What it rests on |
|---|---|
| The gain does not exceed the share that the query takes | Proved in this lesson |
| With one person on call at a time, everyone on the rota needs to know each product | Proved in this lesson |
| Approving one by one may make a loss, and what the screening rejects can be forgotten | Proved in this lesson |
| About half of the open projects studied mix kinds of database | Two independent counts, with heuristics [@andre2025; @paiva2026] |
| Performance between graph and relational depends on the shape of the query | Experiments, one of them still without published review [@pacaci2017; @liu2026] |
| Operation costs those who operate more than the proposal admits | Company accounts, with no controlled comparison |
| One more product that only derives costs far less than one that keeps something of its own | This lesson's argument |

## Today's debate: gather everything in one product or learn to live together
**One house, several models.** In 2019 Jiaheng Lu and Irena Holubová reviewed **multi-model** databases, which offer document, graph and table on a single platform [@lu2019]. It is the promise of having the models without the products. Stonebraker and Pavlo think that relational databases are already doing this [@stonebraker2024, p. 7].

**Several houses, one door.** Vijay Gadepally and colleagues proposed the opposite: accept distinct engines and build a layer on top that queries them together, the **polystore**. Their project was built on intensive care data, with tables, text and body signals over time [@gadepally2016]. Among the authors is the same Stonebraker who in 2007 had called translation between systems a guarantee of employment for computer scientists, because it is a problem of meaning that had resisted for some thirty years [@stonebraker2007, p. 11].

**Who is right?** It depends on where your cost lives. If it is in operation, the single house wins, as long as the secondary model is good enough for the use. If it is in workloads with opposite demands and enormous volume, living together wins. Most of the organisations this lesson speaks to have the first problem. That last sentence is opinion.

Searching for similarity with vectors, used in artificial intelligence applications, shows the debate live. Zhang, Liu and Wang compared an extended relational database with a vector specialist. The extended one was slower, as expected. Their question was why: a deep limit, or a matter of implementation? By analysing the code, they point to causes and to ways of bringing the two closer [@zhang2024]. Stonebraker and Pavlo observe that several relational databases gained vector indexes in less than a year, because an index is a feature and not a new architecture [@stonebraker2024, p. 6]. Choosing a vector database belongs to [aula:vetorbanco].

## Open problems
::: aberto How much each extra product costs, measured
The studies count **which** databases appear, not how much work they give. André and colleagues ask for studies that confirm real use of the declared databases [@andre2025, p. 12]. **Question:** how do hours of operation grow with the number of products, in a straight line or faster? **Method:** a record of hours in many teams, with the number of products changing over time within the same team. **Threat:** teams with more products also have more systems and more people.
:::
::: aberto Choosing the right plan when table and graph mix
Liu and colleagues list as open the joint optimisation of queries that combine the two models, and keeping records, graph structure and indexes consistent without losing speed [@liu2026, p. 12]. **Why it matters here:** if it is solved inside the relational database, one of the best arguments for a separate product shrinks.
:::
::: aberto How long the gain lasts
The Messenger case suggests that an engine's advantage expires when the hardware changes. **Question:** what is the half-life of the reason that justified a database? **Method:** reread old decision records and ask whether the reason still holds. **Threat:** there are records only where someone wrote them, and those who write decide better.
:::

In this search we did not find a study that follows the same organisation before and after adopting a second product, with measured hours. Its absence from the search does not prove that it does not exist.

## What to take into Monday
1. List the **products** that store data today. Next to each one, write who can restore it. A single name is a warning. No name is a task for this week.
2. For each one, answer: does it derive from another, or does it know something on its own?
3. At the next request, ask three questions before talking about products. What share of the wait is the database? What does the current one do, with an index and an extension? May it stay down until the morning?
4. Ask for the proposal to come signed by whoever will operate it.
5. Write the exit condition on the same day as the entry.
6. Book the restore drill with the person who has never restored.

## What would make this lesson change its mind
A study with hours measured in several companies, showing that the fourth product costs next to nothing for those who already have three, would bring down the weight that operation has here. Automation that restores, upgrades and explains any database through the same interface would have the same effect, if it were tested at three in the morning by someone who had not built it. In the opposite direction, if relational databases absorb graph, text and vector at similar quality, this lesson's question becomes rare, and the case for a second product becomes isolation, not the model.

While none of that arrives, the garage rule holds, slightly improved. Before buying the third vehicle, see whether the road really asks for another. Ask whoever does the repairs. And prefer the one that can break without taking the harvest with it.
