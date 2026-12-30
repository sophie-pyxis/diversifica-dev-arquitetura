# ideia
## A boundary in the code, a single release
In an ordinary program, any file may use any other. A modular monolith takes that permission away and hands it back in small doses. To say so precisely takes three lists: who owns each file, what each module shows and who owns each table.

::: definicao Modular monolith
A program released in one go, with a map that gives every file and every table **one** owning module, and four rules checked automatically:

1. **Way in.** A file uses from another module only what that module has declared public.
2. **Declaration.** A module uses only the modules it has declared.
3. **Direction.** The arrows between modules do not form a circle.
4. **Data.** Only the owner reads and writes its own table.
:::

The first three appear, in other words, in what Spring Modulith checks: no cycle between modules, access only through the API packages and, if you wish, a list of permitted dependencies [@springverifica]. The fourth is not on that list. It is the point on which authors disagree most, and the next section shows how.

What a module should hide belongs to [aula:ocultar], and finding the line through the business to [aula:contexto2]. When a single piece is the best choice, and what it costs to split into services, belong to [aula:monolito] and [aula:micro]. The question here is another one: what makes an internal boundary truly exist.

## The authors agree on the name and part ways on the data
Al-Qora’n and Al-Said Ahmad reviewed 15 studies and concluded that there is no consensus even on the definition [@alqoran2025]. The disagreement has a precise location.

| Source | What it says about the data |
|---|---|
| Su and Li, 2024 | among the characteristics they list a single database schema and the absence of rigid data ownership; in the same list, modules that may use different databases [@su2024, p. 2] |
| Faustino and others, 2022 | each module has its own model, and none depends on a shared repository; the database may be the same [@faustino2022, p. 2] |
| Carvalho and others, 2026 | a single database is the normal case; the problem is querying another module's table, or two hands writing the same table [@carvalho2026, p. 42-43] |
| Richards and Ford, 2020 | a single database; dividing the tables by module as well is left for when there is time and money, because it makes a future migration smoother [@richardsford, p. 271] |

The contradiction in Su and Li is not carelessness. They summarise 64 pieces of industry writing, and the industry uses the same name for different things. **When someone says "this is a modular monolith", ask who owns the table.** The answer separates a program that can be divided from one that merely has tidy folders. This lesson follows Carvalho and others: one database may serve everyone, and each table has one owner. Richards and Ford put the definition elsewhere: what marks the style is dividing by subject, not by technical layer [@richardsford, p. 102].

## Four boundaries that tend to arrive mixed together
Ghemawat and others, at Google, point to the original confusion: microservices join the **logical** boundary, how the code is written, to the **physical** one, how it is deployed [@ghemawat2023, p. 1]. Pulling the two apart lets you choose each for its own reason.

| Boundary | Question | Modular monolith | One service per module |
|---|---|---|---|
| code | who may call what? | yes, if a test enforces it | yes, the network forces it |
| data | who may read this table? | yes, if the database or a test enforces it | only if the database is split too |
| release | can this part be released alone? | no | yes |
| failure | if this goes down, does the rest carry on? | no | in part, if callers tolerate it |

Read the first two rows with care. The network does not settle the data: two services sharing a database breach ownership in silence, and Carvalho and others make a point of saying that the lack of warning there is the same [@carvalho2026, p. 44]. And the last two say what a modular monolith does **not** deliver. Anyone who needs those today needs something else. Ford and co-authors reach something similar by another route: services tied to one database form a single *quantum*, the unit in [aula:estilos], however many services there are [@ford2022, p. 145].

## From Parnas to the present name
The idea of the module as the unit of change dates from the 1970s. Parnas insisted, in 1978, that the unit of change is not the single function but the set of things designed and altered together [@parnas1978, p. 275]. The compound name is recent. In Su and Li's search, industry writing begins in 2019 and leaps in 2023 [@su2024, p. 2]. In Al-Qora’n and Al-Said Ahmad's, the first academic article is from 2021 [@alqoran2025].

The leap coincides with some companies returning from microservices to a single program. Su, Li and Taibi examined 29 texts about that return: cost is the reason named most often, followed by complexity, scalability, performance and organisation. Among the precautions they collected is keeping the modular design on the way back [@su2023, p. 5].

# imagine
## What the market shows and what it hides
The image is right to separate the roof, which belongs to everyone, from the counter, which belongs to each stall. And it is right about leaving: moving to the street is possible because the counter was already there.

**It hides the missing wall.** In a market, whoever goes round the back is seen. In a program, the intrusion works, makes no noise and the customer gets the cheese. That is the central difference in this lesson.

**It hides the shared electricity.** If one stall overloads the supply, they all go dark. A module that uses up all the memory brings the others down, and no import test changes that.

**And it suggests that the stalls were right from birth.** In a market, cheese and fish arrive already apart. In a program, someone has to decide where the line goes, and the Shopify case, further on, shows an experienced team getting that decision wrong by trusting names.

# preveja
## The test reported one file; intuition tends to slip in three other places
Many people answer "both", because both use `tables`. The mistake is to look at what was used and forget **who** used it. There are three other frequent guesses, and each has its answer in this lesson.

**"If every file is clean, the modules are clean."** No. Four files with no cycle at all may form two modules in a cycle. The program that shows it is in the section on the lines.

**"With the import test green, the boundary is respected."** It sees one of the routes. Shopify took a package to zero violations in the tool and found out, on trying to run it alone, that it did not work [@shopify2024].

**"The right module is the one named after the subject."** In the same company, a class holding the shops' billing settings ended up in the billing package. But it also said whether a shop was fraudulent, and that is needed to serve any request. Its proper place was the base of the system [@shopify2024]. The name describes where the data comes from; the dependency describes who needs it.

# rodar
## How far one more arrow spreads
The test returns a list of intrusions. It does not say what each one costs. For that there is a measure that fits in a few lines, proposed by MacCormack, Rusnak and Baldwin: **propagation cost**, the proportion of files that may be affected, on average, when one of them changes, counting direct and indirect paths [@maccormack2006, p. 12].

::: definicao Propagation cost
Let $n$ be the number of files and $R(u)$ the set of those reached from $u$ by following the arrows, with $u$ itself included. Then

$$ P = \frac{1}{n^2} \sum_{u} \lvert R(u) \rvert $$
:::

The program works out $P$ for nine files in three modules. Billing and notices use the way into classes. Then classes starts calling notices. Finally, a table starts calling billing.

```python rodar
cites = {
    "classes.api": {"classes.rules"},
    "classes.rules": {"classes.tables"},
    "classes.tables": set(),
    "billing.api": {"billing.rules"},
    "billing.rules": {"billing.tables", "classes.api"},
    "billing.tables": set(),
    "notices.api": {"notices.rules"},
    "notices.rules": {"notices.tables", "classes.api"},
    "notices.tables": set(),
}


def reach(cites, start):
    seen, stack = {start}, [start]
    while stack:
        new = cites[stack.pop()] - seen
        seen |= new
        stack += sorted(new)
    return seen


def propagation(cites):
    return sum(len(reach(cites, a)) for a in cites) / len(cites) ** 2


print(f"no cycle: {propagation(cites):.0%}")
cites["classes.rules"].add("notices.api")
print(f"classes calls notices: {propagation(cites):.0%}")
cites["classes.tables"].add("billing.api")
print(f"and tables calls billing: {propagation(cites):.0%}")
```

```svg alt="Three nine-by-nine squares. In the first, 37% of the cells are lit; with one more arrow, 54%; with two, 80%" legenda="Each row is a file, and the lit cells are the files it reaches. The pale lines separate classes, billing and notices. Two extra arrows, in a project that had eight, double the reach."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><text x="72" y="26" font-size="15" fill="#e6edf3" text-anchor="middle">no cycle</text><rect x="14" y="40" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="40" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="40" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="53" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="53" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="40" y="66" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="66" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="79" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="92" y="79" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="79" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="79" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="79" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="92" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="40" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="53" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="105" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="92" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="105" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="118" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="14" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="118" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="14" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="40" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="53" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="144" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><path d="M52.5 40v117M14 78.5h117" stroke="#e6edf3" stroke-width="1"/><path d="M91.5 40v117M14 117.5h117" stroke="#e6edf3" stroke-width="1"/><text x="72" y="186" font-size="22" fill="#34d399" text-anchor="middle" font-weight="700">37%</text><text x="202" y="26" font-size="15" fill="#e6edf3" text-anchor="middle">1 more arrow</text><rect x="144" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="157" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="170" y="66" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="235" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="248" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="144" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="196" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="209" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="222" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="209" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="222" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="157" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="170" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="183" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="105" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="222" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="235" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="248" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="144" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="157" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="170" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="183" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="235" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="248" y="144" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><path d="M182.5 40v117M144 78.5h117" stroke="#e6edf3" stroke-width="1"/><path d="M221.5 40v117M144 117.5h117" stroke="#e6edf3" stroke-width="1"/><text x="202" y="186" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">54%</text><text x="332" y="26" font-size="15" fill="#e6edf3" text-anchor="middle">2 more</text><rect x="274" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="287" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="300" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="313" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="326" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="339" y="105" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="365" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="378" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="274" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="287" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="300" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="313" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="326" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="339" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="352" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="365" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="378" y="144" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><path d="M312.5 40v117M274 78.5h117" stroke="#e6edf3" stroke-width="1"/><path d="M351.5 40v117M274 117.5h117" stroke="#e6edf3" stroke-width="1"/><text x="332" y="186" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">80%</text></svg>
```

The project had eight arrows. The ninth cost 17 points, because it closed a circle between two modules: everything one reaches, the other now reaches. The tenth took it to 80%. **The price of an arrow is not in the arrow, but in what it closes.** A list of violations without that information treats the harmless intrusion and the one that welds three modules together as equals.

The difference has limits that can be worked out. In a queue of $n$ files, each using only the next, the reaches are $n, n-1, \dots, 1$, and $P = \frac{n+1}{2n}$, a little over half. Link the last to the first, and everyone reaches everyone: $P = 1$. A single arrow doubles the cost, or nearly.

## What the measure has shown, and with what caution
MacCormack and others compared versions of Linux and Mozilla of similar size. In Mozilla, the proportion was 17.35%; in Linux, under 6% [@maccormack2006, p. 18, 30]. After a redesign meant to make the code more modular, Mozilla fell to 2.78%, with about 1,500 files [@maccormack2006, p. 20]. The same product, with the same function, could take a very different structure. They conclude that architecture is not dictated by function alone and is also the result of choices [@maccormack2006, p. 22].

::: limite Two products and a measure of possibility
The authors call the study exploratory, because it covers two products. The measure counts calls between files, assumes every dependency costs the same and says what **may** be affected, not what was. A base module that is used a lot and never changes raises $P$ without causing any work. Use the measure to compare the project with itself over time. Comparing projects of different size and subject says little.
:::

# linhas
## The same arrow, close up and from afar
The lesson's test works out the module from the folder. That line, `file.split("/")[0]`, does more than it seems: it swaps the graph of files for the graph of modules. The two may give different answers.

```python rodar
from graphlib import CycleError, TopologicalSorter

cites = {
    "classes.api": {"classes.tables"},
    "classes.report": {"billing.api"},
    "billing.api": {"billing.tables"},
    "billing.invoice": {"classes.api"},
}


def has_cycle(depends):
    try:
        TopologicalSorter(depends).prepare()
    except CycleError:
        return True
    return False


def by_module(cites):
    grouped = {}
    for file, targets in cites.items():
        owner = file.split(".")[0]
        outside = {a.split(".")[0] for a in targets} - {owner}
        grouped.setdefault(owner, set()).update(outside)
    return grouped


print("cycle between files:", has_cycle(cites))
print("cycle between modules:", has_cycle(by_module(cites)))
```

```svg alt="On the left, report in classes points to api in billing, and invoice in billing points to api in classes, with no cycle among the four files; on the right, classes and billing point at each other" legenda="The same two arrows, seen from close up and from afar. No file is in a cycle, and the two modules are."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="110" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">by file</text><text x="320" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">by module</text><rect x="8" y="38" width="204" height="84" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="110" y="60" font-size="15" fill="#6aaeff" text-anchor="middle">classes</text><rect x="18" y="74" width="88" height="34" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="62" y="96" font-size="15" fill="#e6edf3" text-anchor="middle">report</text><rect x="116" y="74" width="88" height="34" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="160" y="96" font-size="15" fill="#e6edf3" text-anchor="middle">api</text><rect x="8" y="148" width="204" height="84" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="110" y="170" font-size="15" fill="#facc15" text-anchor="middle">billing</text><rect x="18" y="184" width="88" height="34" rx="6" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="62" y="206" font-size="15" fill="#e6edf3" text-anchor="middle">api</text><rect x="116" y="184" width="88" height="34" rx="6" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="160" y="206" font-size="15" fill="#e6edf3" text-anchor="middle">invoice</text><path d="M62 108L62.0 174.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(62.0 174.0) rotate(90)"/><path d="M160 183L160.0 118.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(160.0 118.0) rotate(-90)"/><rect x="262" y="58" width="116" height="44" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="320" y="85" font-size="15" fill="#6aaeff" text-anchor="middle">classes</text><rect x="262" y="168" width="116" height="44" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="320" y="195" font-size="15" fill="#facc15" text-anchor="middle">billing</text><path d="M296 103L296.0 158.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(296.0 158.0) rotate(90)"/><path d="M344 167L344.0 112.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(344.0 112.0) rotate(-90)"/><text x="110" y="258" font-size="15" fill="#34d399" text-anchor="middle">no cycle</text><text x="320" y="258" font-size="15" fill="#fb8b8b" text-anchor="middle">cycle</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" repeatCount="indefinite" path="M296 103V167H344V103H296"/></circle></svg>
```

::: teorema File cycles and module cycles
If the module graph has no cycle, every cycle of files stays inside a single module. The converse is false: the file graph may have no cycle at all while the module graph has one.
:::
::: demonstracao
*First part.* Suppose a cycle of files that goes through two or more modules. Walk along it and note the module of each file, merging consecutive repeats. The sequence leaves one module, goes through another and returns to the first, and every step is an arrow between distinct modules. That is a closed walk in the module graph, which contains a cycle, contradicting the hypothesis.

*Second part.* The program above is the counterexample: `classes.report` uses `billing.api`, `billing.invoice` uses `classes.api`, and none of the four files comes back to itself.
:::

The consequence is practical. A tool that looks for cycles between files does not replace one that looks for cycles between modules. And there are two ways out for the case in the drawing: invert an arrow, or notice that `report` is in the wrong module. A report that crosses classes and billing may well be a third module, which uses both.

## Using and notifying: two ways of crossing
Faustino and others separate the interactions between modules into two kinds. In **use**, the caller needs the other to be present and correct. In **notification**, whoever publishes an event works even if nobody is listening, and so the dependency does not point at the listener [@faustino2022, p. 2]. It is Parnas's uses relation applied to modules: he was already warning that a call made only to inform may not be a use [@parnas1978, p. 268].

Combining the two is what allows a two-way system without a cycle. Billing **uses** classes to count students. Classes **notifies** that someone has left, and billing reacts. The conversation goes both ways; the dependency goes one way only. Faustino and others applied this when deleting a text record had to delete the references to it in another module [@faustino2022, p. 4]. The Spring Modulith documentation recommends notification as the primary means of interaction [@springeventos].

Notification has a cost. The flow can no longer be read in one place, and the question arises of when it is delivered, which the experiment in the next section answers. The event as a business fact belongs to [aula:eventodominio].

## The table has an owner, and the database can enforce it
The lesson showed an intrusion written inside a piece of SQL text, which the import test does not see. The repair was a function in the owning module. What remains is to make that mandatory.

::: experimento A gatekeeper inside the database
SQLite lets you register a function that is consulted about every table a command intends to touch. We give each module its own connection and a map of owners. The owning module reads. The other is refused, however the SQL was put together.

```python rodar
import sqlite3

OWNER = {"students": "classes", "invoices": "billing"}


def connect(module):
    connection = sqlite3.connect("school.db", isolation_level=None)

    def gatekeeper(action, table, column, base, source):
        touches = action in (
            sqlite3.SQLITE_READ,
            sqlite3.SQLITE_INSERT,
            sqlite3.SQLITE_UPDATE,
            sqlite3.SQLITE_DELETE,
        )
        if touches and OWNER.get(table, module) != module:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK

    connection.set_authorizer(gatekeeper)
    return connection


classes, billing = connect("classes"), connect("billing")
classes.execute("CREATE TABLE students (name TEXT, class_group TEXT)")
classes.execute("INSERT INTO students VALUES ('Iara', 'A'), ('Davi', 'A')")
print(
    "owner:",
    classes.execute("SELECT name FROM students").fetchall(),
)
try:
    billing.execute("SELECT name FROM students WHERE class_group = 'A'")
except sqlite3.DatabaseError as error:
    print("billing:", error)
```
:::

The refusal comes when the command is prepared, before any row is read. On a PostgreSQL server the same effect comes from permissions: by default, a user cannot reach objects in a schema they do not own, and the owner has to grant access [@pgesquemas]. The passage below is for reading only and was not executed here.

```sql
CREATE SCHEMA classes AUTHORIZATION classes_app;
CREATE SCHEMA billing AUTHORIZATION billing_app;
GRANT USAGE ON SCHEMA classes TO billing_app;
GRANT SELECT ON classes.count_by_group TO billing_app;
```

The last two lines show an intermediate choice. Classes grants reading rights over **one** view, `count_by_group`, and stays free to change the table behind it. The view becomes part of the public contract, with the same duty not to break that a function would have. The documentation points out that schemas are not rigidly separated: whoever has permission sees all those in the same database [@pgesquemas]. **The boundary is in the permission, not in the schema's name.** If all three modules connect as the same user, the schemas are only folders.

Splitting by schema is not reserved for those who stay with a single program. Laigner and others describe three arrangements in use among microservices: private tables in the same schema, one schema per service on the same server and one server per service. The third appeared in 43% of the answers to their questionnaire [@laigner2021, p. 4]. The road from the first to the third can be travelled a little at a time.

## Four intrusions, three defences
Put together what we have seen. An internal boundary can be crossed by different routes, and each defence watches some of them.

```svg alt="Table of four intrusions by three defences. The import test sees only the direct import; database access control sees only the SQL; the isolated test sees the first three; the shared object escapes them all" legenda="Row is the intrusion; column is the defence. Access means database permissions. Isolated means loading the module without the others, and it holds for the path the test takes."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="218" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">import</text><text x="286" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">access</text><text x="354" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">isolated</text><text x="174" y="63" font-size="15" fill="#e6edf3" text-anchor="end">direct import</text><rect x="188" y="38" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M210 58l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><rect x="256" y="38" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M279 51l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="324" y="38" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M346 58l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><text x="174" y="109" font-size="15" fill="#e6edf3" text-anchor="end">SQL in text</text><rect x="188" y="84" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M211 97l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="256" y="84" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M278 104l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><rect x="324" y="84" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M346 104l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><text x="174" y="155" font-size="15" fill="#e6edf3" text-anchor="end">injected</text><rect x="188" y="130" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M211 143l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="256" y="130" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M279 143l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="324" y="130" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M346 150l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><text x="174" y="201" font-size="15" fill="#e6edf3" text-anchor="end">shared object</text><rect x="188" y="176" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M211 189l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="256" y="176" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M279 189l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="324" y="176" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M347 189l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/></svg>
```

Carvalho and others name the root of the problem: the **enforcement gap**, the lack of a mechanism that turns the violation into an immediate failure. Between services, calling an address that does not exist breaks at once. Inside the process, the violation compiles and runs, and shows up only when someone tries to extract the module [@carvalho2026, p. 44]. The gap is per route and per language. Rust and .NET close it for calls, with visibility checked by the compiler, and leave it open for data.

They also say where ready-made tools are missing. For imports and cycles, there are some. For queries on someone else's table, transactions that cross modules, foreign keys that cross modules and tables with two owners, you have to write the check [@carvalho2026, p. 45]. The gatekeeper above is one, and the fifth exercise brings another.

## Three families of tools, and what each one asks of you
The lesson's test has fifteen lines. Ready-made tools start from three ideas, compared by Passos and others on the same sample program [@passos2010, p. 82-88].

| Family | You write | Strong point | Weak point |
|---|---|---|---|
| dependency matrix | which groups may use which | shows the whole system at once | rules with little expressive power |
| code query | one question for each rule | expresses almost any rule | gives no view of the whole |
| reflexion model | the intended drawing and the map from the code to it | compares intention and reality | keeping the map up to date by hand |

The reflexion model brings a distinction that is useful to any team. It separates **divergence**, a relation that exists in the code and not in the drawing, from **absence**, a relation the drawing asks for and the code lacks [@passos2010, p. 84]. The lesson's test looks only for divergences. A rule such as "every module publishes a notice when it deletes a record" calls for a search for absences, which hardly anyone sets up.

Present-day tools mix the ideas. Import Linter, in Python, offers ready-made contracts: forbid, protect, independence between modules, layers and no cycles between siblings [@importlinter]. Whatever the choice, the three families share a limit: they do not see the violation nobody declared, nor the one that exists only while the program runs [@passos2010, p. 88-89].

The bottom row of the fences drawing escapes all three defences, and the next step is to break it on purpose.

# quebre
## The borrowed object: the intrusion no fence can see
Billing imports nothing internal, reads nobody else's table and calls only the way into `classes`. Even so, in the "direct" case, it deletes a student from the enrolment.

```python rodar
import json


class Classes:
    def __init__(self):
        self._students = {"A": ["Iara", "Davi", "Noemi"]}

    def students(self, group):
        return self._students[group]


def charge_without_grants(classes, group, on_grant):
    names = classes.students(group)
    for name in on_grant:
        names.remove(name)
    return len(names) * 30


class ThroughTheDoor:
    def __init__(self, module):
        self._module = module

    def students(self, group):
        return json.loads(json.dumps(self._module.students(group)))


CASES = {
    "direct": lambda module: module,
    "with a copy": ThroughTheDoor,
}
for name, wrap in CASES.items():
    classes = Classes()
    total = charge_without_grants(wrap(classes), "A", ["Noemi"])
    print(
        f"{name}: charge {total}, enrolment sees",
        classes.students("A"),
    )
```

Billing is right both times: 60. In the direct case, Noemi has vanished from the class, and the fault will show up in another module, on another day. The way in returned the **internal list itself**, and whoever received it did what people do with lists. Between services this does not happen, because the data becomes text to cross the network. The `ThroughTheDoor` wrapper imitates that crossing on purpose.

There are three levels of protection. The cheapest is to return something that cannot be altered, such as a tuple or a frozen record. The second is to copy at the way in. The third is the wrapper in the example switched on **only in tests**: it also reports types that do not survive the journey, such as a date or an ORM object. In the migration studied by Faustino and others, a structure that could not be converted into text was one of the few points where extracting a module gave real trouble [@faustino2022, p. 5-6].

## The notification that fails: together, after or recorded
When a payment is registered, the notices module sends a message. The mail is down. What happens to the payment depends on one line.

```python rodar
import sqlite3


def prepare():
    database = sqlite3.connect(":memory:", isolation_level=None)
    database.execute("CREATE TABLE payments (student TEXT)")
    database.execute("CREATE TABLE pending (student TEXT)")
    return database


def notify(student):
    raise ConnectionError("mail is down")


def pay(database, student, mode):
    try:
        database.execute("BEGIN")
        database.execute("INSERT INTO payments VALUES (?)", (student,))
        if mode == "record":
            database.execute("INSERT INTO pending VALUES (?)", (student,))
        if mode == "together":
            notify(student)
        database.execute("COMMIT")
        if mode != "together":
            notify(student)
    except ConnectionError:
        if database.in_transaction:
            database.execute("ROLLBACK")


def count_rows(database, table):
    return database.execute(f"SELECT count(*) FROM {table}").fetchone()[0]


for mode in ("together", "after", "record"):
    database = prepare()
    pay(database, "Iara", mode)
    print(
        f"{mode}: payments {count_rows(database, 'payments')},",
        f"notices to retry {count_rows(database, 'pending')}",
    )
```

**Together.** The notification runs inside the same transaction. The mail failed, and the payment was undone. Consistency is total, and billing now depends on the mail. **After.** The payment is confirmed and the notification is lost without trace. **Record.** The intention to notify is saved along with the payment, in the same transaction, and someone retries it later.

The Spring Modulith documentation describes exactly this progression. The ordinary listener shares the transaction and may bring it down for a secondary reason; the asynchronous one loses the event if it fails; and a publication registry, written in the original transaction, allows it to be sent again [@springeventos]. It is the pattern from [aula:outbox], with no network in between.

Here the modular monolith has an advantage that should be neither wasted nor hidden. With a single database, "all or nothing" across modules is cheap. Carvalho and others list that shared transaction as a problem **if** extraction is intended, because it masks the partial failures to come, and accept recording it as a choice if it is not [@carvalho2026, p. 43]. Write down somewhere which operations depend on it.

## The Shopify case, told by those who did it
Shopify created Packwerk, a tool that checks dependencies between packages in Ruby, and published a retrospective of uncommon candour [@shopify2024]. Four lessons serve any language.

- **Having a public way in does not guarantee a good design.** The "private" check was the most attractive part. With it, people created a lot of poorly documented public interface and stopped looking at who depended on whom. Using the way into a module you should not depend on is still a mistake. The check left the tool in version 3.0.
- **Zero violations is not isolation.** A package brought down to zero did not run alone, because of initialisation files and code loaded by routes the tool could not see. The final proof was to run the package and its tests with nothing but the declared dependencies. For a single package, the base one, it took many months.
- **Finding is faster than fixing.** The team found a fault that appeared only when the to-do list reached zero. Nobody had seen it in years, a sign that probably nobody had got there.
- **Subject and function are different cuts.** The components followed the subjects of commerce, and the code ran along flows that crossed them. The way out was to use the subject to say who owns it, and smaller packages, defined by what runs together, as the unit of dependency.

The last lesson goes against the current definition, which asks for modules by business domain [@su2024, p. 2; @alqoran2025]. Both may be right at different scales. With three modules and five people, subject and function nearly always coincide. With millions of lines, they stop coinciding. **If a module's violations keep growing despite the effort, suspect the map before blaming the people.**

This is one company's account of its own tool, with no comparison group. Its value lies in going against the interest of those telling it.

## `common`: the module left over when they split the managers
Shopify's last lesson is about a mistaken map. There is a neighbouring case, where the map is right and one piece was left off it. The scene is composite and fictional, with made-up numbers.

A chain of 14 hotels split its program into modules in the same month it split the department among three managers. Benício got `bookings`, Leocádia got `housekeeping`, Ugo got `billing`. All three boundaries pass the `import` test. Whatever belonged to nobody went into a folder called `common`: 11 tables, among them rooms, public holidays and cities.

Samara looks after the program's architecture and manages nobody. She measures six months of history.

| Who edits `common` | Changes | Faults a month that start there |
|---|---|---|
| `bookings` | 27 | 4 |
| `housekeeping` | 18 | 3 |
| `billing` | 15 | 2 |

That is 60 changes, and 9 faults a month, in a place nobody answers for. When the Corpus Christi holiday was missing from the table, the nightly rate came out wrong in 6 hotels, and three people explained, correctly, that it was nothing to do with them.

### The meeting where everyone talked technology
"Common is infrastructure," said Benício. "It should go to whoever uses it most," said Ugo, who uses it less. "If it comes to me, I'll rewrite it," said Leocádia, and nobody could tell whether that was an offer or a threat.

Samara asks each of them separately: "what gets worse for you on the day `common` becomes yours?". The answers change the subject. Each manager's target is to have at most 10 open faults at the end of the month. Benício has 8. If he takes the 9, he goes to 17 without having written one bad line. Leocádia lost someone in May, and the post has not been filled. Ugo once took on a module like this, with a promise that it was "for now". That was two years ago.

Nobody there is dodging work. Each of them knows what happens, in that company, to the first person who puts a hand up.

### Who tends to adopt what lost its owner
Guilherme Avelino and colleagues looked at 1,932 popular open source projects. In 315 of them, or 16%, everyone who held the project up had left. Of those, 128 survived, almost always because **one** new person took over [@avelino2019, p. 4 and 5]. The reason named most by those who took over was using the project: 17 people, 53% of those who answered. The most common obstacle was lack of time, and after it came the difficulty of getting access to the repository [@avelino2019, p. 7 and 8].

They are volunteers, and few of them answered. In a company, a manager can order somebody to take it. Even so, the study yields three questions that serve Samara: **who already uses it, with what time, and with what power to change it?** "Whoever uses it most" answers only the first.

### Split the leftover instead of handing it over
The quick way out would be to give everything to Benício. It can be defended technically, since he makes 45% of the changes, and it would teach the whole chain to hide what it uses. Another way out would be a new team of two, taken from the three managers. Leocádia has nobody to spare.

Samara opens the folder and finds that `common` was never one thing. Four tables are touched almost only by `bookings`, three by `housekeeping`, two by `billing`. The most disputed one, rooms, has a `status` column in which one area writes "occupied" and the other writes "dirty", each wiping out the other. It becomes two columns, in two modules, each with its own owner. Two tables are left, holidays and cities, which change a few times a year.

The proposal she takes along has one line that is not about code: **faults received in the split sit in a separate account for two quarters**, and stay out of the target of 10. The person who can sign that is the director, and she goes to him before the meeting. Without that line, all three would vote against, with arguments about infrastructure.

Benício accepts the four. Leocádia accepts the three, with the vacancy filled by August. Ugo accepts his two, and holidays and cities as well, with a review date in writing, because he has met "for now" before.

The price is concrete. It is six weeks of work with nothing new for the hotels. The separate account can turn into a hiding place for new faults, and somebody has to look at the date on each one. And the report that used to join "occupied" and "dirty" in one query now asks two modules.

::: exercicio Accept with conditions
You manage a team of four. You are asked to take on an old module, with 6 open faults, because "you're the ones who use it most". It is true that you do. Answer in six sentences at most, accepting or not.
:::
::: solucao
One version: "It makes sense for this to sit with us, because we are the ones who notice when it fails. I can take it on the 3rd, with three things agreed. The 6 open faults are listed today and stay out of our target until March. The person who knows it best sets aside two hours a week for us, for a month. And we may change the module's entry point, giving the other two users a fortnight's notice. On our side the occupancy report slips by two weeks; I need you to confirm that trade."

**Marking, from 0 to 5.** Says whether it accepts, without hiding behind "infrastructure" (1). Separates what is inherited from what will be created (1). Asks for time from the person who knows it (1). Asks for the power to change, and not only the duty to repair (1). Says what will stop being done and asks for confirmation (1). A refusal earns the same mark if it brings who should take it, and why.
:::

**One step up.** In every module map, a principal looks for the folder called common, base or utilities, and asks what the organisation chart preferred not to decide there. The director had a hand in this. He drew three managers in one afternoon and left the remainder "for the teams to agree". Then he measured each one by the number of open faults, and in doing so put a price on raising a hand.

## How the boundary gets lost, according to those who measured
Maffort examined the history of large systems, two of them in use in the public sector and at a Brazilian university. The idea was to learn the rules from the history itself: a dependency that is rare, and that tends to be removed later, is probably a violation. In the two information systems, the method found 539 violations, with 62.7% and 53.8% of the warnings correct [@maffort2014, p. 79]. In one of them, about half of the repairs of each type fell in the first year; the author supposes that the team did not yet know the planned architecture well [@maffort2014, p. 61].

Monteiro, in four open projects, showed that **few** entities account for most of the violations [@monteiro2014]. Terra came from the other side, the repair: a recommendation system suggested the right correction for 31 of 41 violations in one system and for 632 of 787 in another [@terra2013]. Together, the two results suggest starting with the few files that concentrate the problem, with repairs that often follow a pattern.

::: debate Does code review hold the boundary?
**Carvalho and others** say that it rarely does. Each violation looks reasonable on its own, a shorter import, a function reused, and reviewers see one change at a time [@carvalho2026, p. 44]. They present this as a claim to be tested.

**Li and others** have numbers that seem to say the opposite. In two OpenStack projects, they read review comments and found 472 conversations about signs of erosion. Almost 90% ended with the sign dealt with, and only 49 were ignored [@li2022, p. 7].

**Why both may be right.** Li and others count what somebody **noticed**. The signs were 2.4% of the comments examined, and the authors themselves observe that reviewers look at the submitted passage and seldom discuss architecture [@li2022, p. 7-8]. Review repairs well what it notices. The automatic test exists for what it does not.
:::

## A size alarm that never rings
Counting arrows does not show the module that has grown fat. Ford and co-authors suggest watching size too: the pipeline warns when a component passes a certain fraction of the code, or when it strays too far from the mean, and their example uses three standard deviations [@ford2022, p. 87-89]. The second warning has a hole in a small project.

::: teorema How far a module can stray from the mean
Let there be $N \ge 2$ sizes, not all equal, with mean $m$ and sample standard deviation $s$ (divisor $N-1$). For every module of size $x$,
$$ \frac{\lvert x - m \rvert}{s} \le \frac{N-1}{\sqrt{N}} $$
:::
::: demonstracao
Let $d = x - m$. The deviations add up to zero, so those of the other $N-1$ modules add up to $-d$. By the Cauchy-Schwarz inequality, their squares add up to at least $d^2/(N-1)$. Hence $(N-1)\,s^2 \ge d^2 + d^2/(N-1) = d^2 N/(N-1)$. Isolate $\lvert d \rvert / s$.
:::

With ten modules, the ceiling is $9/\sqrt{10} \approx 2.85$. One of them can hold 99% of the code, and the three-deviation warning stays silent. With eleven, the ceiling passes 3 by very little. Applying the inequality here is the lesson's step. In a small project, use the fraction, which the book adjusts to the number of components: near 30% with ten, near 10% with fifty [@ford2022, p. 88]. And treat the warning as a question: with no distinct subjects inside, their recommendation is to leave the module as it is [@ford2022, p. 87].

## Are cycles harmful? The evidence is smaller than the reputation
The advice to avoid cycles between modules is old. Parnas described the result: a system in which nothing works until everything works [@parnas1978, p. 266]. Melton went to measure and found enormous cycles in respected Java programs. In the largest, 2,145 classes formed a single knot [@melton2017, p. 142].

What he writes next is rare. There was, as far as he knew, no empirical evidence linking cycles to quality, and one possible explanation for so many cycles is that the advice is wrong [@melton2017, p. 156]. On the other side, two systems from one of the companies, thrown away because the code had become unmanageable, had a higher proportion of classes in cycles. The author himself calls that evidence weak [@melton2017, p. 153].

The most useful comparison is between two programming environments with a similar function: the largest cycle in Eclipse had 791 classes, and in NetBeans, 135 [@melton2017, p. 155]. The size of the knot does not come from the subject. It is a choice, or the lack of one.

**And how is a cycle undone?** Feng and others examined 587 successful cases between pairs of classes. The commonest way was to remove unused code, at 40%. Then came moving a passage to a third class, at 23%, and moving it between the two, at 15% [@feng2023, p. 3]. Before creating an interface to invert the arrow, check whether the arrow is still needed.

## Performance: three measurements that seem to quarrel
"A modular monolith is as fast as a monolith" and "microservices scale better" are common sentences. Faustino and others were already warning that published results contradict each other [@faustino2022, p. 1]. Three studies show why.

**Faustino and others** took a digital archive of literature from monolith to modular and then to services, and measured four screens with 100 and with 720 texts [@faustino2022, p. 7].

| Screen, average latency in ms (100 / 720 texts) | Monolith | Modular | Services |
|---|---|---|---|
| list sources | 17 / 61 | 22 / 629 | 438 / 4,317 |
| list fragments | 103 / 350 | 61 / 1,095 | 725 / 5,715 |
| view an interpretation | 29 / 25 | 24 / 37 | 155 / 140 |
| order fragments | 137 / 3,801 | 165 / 12,295 | 886 / 11,444 |

```svg alt="Latency bars with 720 fragments. List sources: 61, 629 and 4,317 milliseconds. Order fragments: 3,801, 12,295 and 11,444 milliseconds" legenda="Average latency with 720 fragments. On the first screen, every boundary is expensive. On the second, services narrowly beat the modular version, thanks to two extra caches."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="20" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">List sources</text><text x="118" y="47" font-size="15" fill="#a9b7c6" text-anchor="end">monolith</text><rect x="126" y="30" width="3" height="22" rx="3" fill="#a9b7c6" stroke="none" stroke-width="0"/><text x="135" y="47" font-size="15" fill="#e6edf3" text-anchor="start">61 ms</text><text x="118" y="77" font-size="15" fill="#34d399" text-anchor="end">modular</text><rect x="126" y="60" width="8.5544" height="22" rx="3" fill="#34d399" stroke="none" stroke-width="0"/><text x="140.5544" y="77" font-size="15" fill="#e6edf3" text-anchor="start">629 ms</text><text x="118" y="107" font-size="15" fill="#6aaeff" text-anchor="end">services</text><rect x="126" y="90" width="58.7112" height="22" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="190.7112" y="107" font-size="15" fill="#e6edf3" text-anchor="start">4,317 ms</text><text x="12" y="142" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Order fragments</text><text x="118" y="169" font-size="15" fill="#a9b7c6" text-anchor="end">monolith</text><rect x="126" y="152" width="51.693599999999996" height="22" rx="3" fill="#a9b7c6" stroke="none" stroke-width="0"/><text x="183.6936" y="169" font-size="15" fill="#e6edf3" text-anchor="start">3,801 ms</text><text x="118" y="199" font-size="15" fill="#34d399" text-anchor="end">modular</text><rect x="126" y="182" width="167.212" height="22" rx="3" fill="#34d399" stroke="none" stroke-width="0"/><text x="299.212" y="199" font-size="15" fill="#e6edf3" text-anchor="start">12,295 ms</text><text x="118" y="229" font-size="15" fill="#6aaeff" text-anchor="end">services</text><rect x="126" y="212" width="155.6384" height="22" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="287.6384" y="229" font-size="15" fill="#e6edf3" text-anchor="start">11,444 ms</text></svg>
```

Modularising **was not free**. With more data, listing sources became ten times slower with no network in between, because each crossing creates copies of the objects. On two screens with little data, the modular version beat the original, thanks to indexes created for looking things up by identifier. The authors conclude that, inside the process, what weighed was the amount of data crossing, and not the number of calls; between services, both weighed [@faustino2022, p. 10].

**Ghemawat and others** wrote a demonstration application of eleven services as a single program divided into components. With the components still apart, usage fell from 78 to 28 cores, and median latency from 5.47 to 2.66 milliseconds, thanks to a leaner data format and transport. With all eleven in the same process, it was 9 cores and 0.38 milliseconds. Joining them explains only the second gain [@ghemawat2023, p. 5-6].

**Katole** compared a monolith and three services for a shop, and the result was the opposite: with 100 simultaneous users, the services had 25% lower average latency and no errors in the median, while the monolith failed 0.69% of the checks [@katole2026, p. 3].

::: debate Who is right about speed?
Look at what each one changed. In Faustino, a screen crosses boundaries hundreds of times, and the network charges for each. In Katole, the text describes no calls between the services: the load generator talks straight to each one, and everything runs on one machine, with the same database and, as he records, no network delay. What the services gained was **three connection pools** in place of one. The author himself points to contention for connections as a plausible explanation, and a monolith with a higher limit might narrow the distance. That was not tested. There are three runs per configuration, without clearing the database between them [@katole2026, p. 2-4].

Ghemawat measures its own prototype against a demonstration application, in the same language on both sides. The direction is convincing; "up to 15 times" is the best case.

**The rule that remains:** count how many times the screen crosses the boundary and how much data it carries. Many crossings favour staying together. No crossings and contention for a resource favour splitting, or enlarging the resource.
:::

# agora
## Exercises, from reading the boundary to the proof
Try before you open them. The numbers are invented, except where a source is given.

::: exercicio Which of the four rules?
Say which rule in the definition each case breaks: way in, declaration, direction, data, or none. (a) `notices` imports `classes.api`, and `notices` has not declared that it uses `classes`. (b) `billing` runs `UPDATE students SET up_to_date = 1`. (c) `classes` calls `billing.api` to find out who owes money, and `billing` already uses `classes.api`. (d) `billing` and `notices` use a `shared` folder with the function `format_date`. (e) The same folder gains `work_out_discount`.
:::
::: solucao
(a) Declaration. The door is the right one and the relationship was not agreed; it is the mistake Shopify saw grow when it checked only the way in. (b) Data, and of the worst kind, because now two hands write the table. (c) Direction. One way out is for classes to show the list of students and for the screen to join the two pieces of information. (d) None: it is a neutral tool. (e) None of the four, and it is a problem all the same. A billing rule changed owner without anyone deciding it, and the modules start connecting underneath. Carvalho and others list it as creep in what is shared [@carvalho2026, p. 41]. A useful fifth rule is to limit what may go into `shared`.
:::

::: exercicio Many small calls or one big one?
A screen shows 720 items. Each crossing costs $c$ and each item costs $s$ to copy. Compare 720 calls of one item with one call of 720 items, in two settings: inside the process, with $c = 0.001$ ms and $s = 0.02$ ms; over the network, with $c = 0.5$ ms and the same $s$. What changes if only 10 items appear on the screen?
:::
::: solucao
The time is $n\,c + 720\,s$, with $n$ calls. Copying costs $720 \cdot 0.02 = 14.4$ ms in every case.

| | 720 calls | 1 call |
|---|---|---|
| in the process | 15.1 ms | 14.4 ms |
| over the network | 374.4 ms | 14.9 ms |

Inside the process, grouping calls hardly helps, and reducing data does. Over the network, grouping is decisive. The model reproduces the conclusion of Faustino and others. With 10 items, copying falls to 0.2 ms on both sides: splitting the list into pages beats every other improvement. The lesson for a modular monolith is to design now the way in that takes a list of identifiers. It costs little today and avoids redoing the screen if the module leaves.
:::

::: exercicio The map or the people?
A team follows each module's violations for six months: `classes` 12, 11, 9, 8, 6, 5; `billing` 7, 7, 8, 7, 7, 7; `promotions` 5, 9, 14, 18, 25, 31. What do you do about each?
:::
::: solucao
`classes` is improving: carry on. `billing` has stalled. The ratchet holds back the new ones, and nobody pays off the old; see whether they bother anyone and, if not, record them as accepted, with a reason. `promotions` keeps growing, rule or no rule. Before demanding more discipline, read the violations: if nearly all go to the same place, the line is wrong. A promotion that consults enrolment, price and payment at every step may be a part of billing, or a module that sits above the others and uses them.

The number does not decide on its own. It says where to read.
:::

::: exercicio Find the weld in the database
Write a check that reads the database schema and reports every foreign key linking tables from different modules. Then defend both sides: removing it or keeping it.
:::
::: solucao
```python rodar
import sqlite3

OWNER = {
    "students": "classes",
    "invoices": "billing",
    "messages": "notices",
}
database = sqlite3.connect(":memory:")
database.executescript("""
CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE invoices (id INTEGER PRIMARY KEY,
                      student INTEGER REFERENCES students(id));
CREATE TABLE messages (id INTEGER PRIMARY KEY, student INTEGER);
""")

for table, module in OWNER.items():
    for row in database.execute(f"PRAGMA foreign_key_list({table})"):
        target, column = row[2], row[3]
        if OWNER[target] != module:
            print(
                f"{module}.{table}.{column} ->",
                f"{OWNER[target]}.{target}",
            )
```

`messages.student` stores the identifier and does not declare the key. The check does not report it, and is right: the relationship exists in people's heads, and the database does not impose it.

**Remove.** The key prevents `classes` from leaving with its own table, and appears in no code analysis [@carvalho2026, p. 43]. **Keep.** Without it, deleting a student leaves invoices with no owner. Laigner and others found exactly that in microservice applications: associations nobody guarantees and orphaned records [@laigner2021, p. 7]. The honest choice depends on the intention. If there is no plan to extract, the key is cheap protection and may stay, noted as an exception. If there is, replace it with a removal notice that billing listens to, and accept checking for orphans from time to time.
:::

::: exercicio Who leaves first
At the level of a qualifying examination. A set $S$ of modules is going to become a service. We want no module in $S$ to need to call the monolith back. (a) Show that this holds if, and only if, $S$ contains everything its modules use, directly or indirectly. (b) Show that, if the modules have no cycle, they can be extracted one by one without ever having a call back. (c) What changes with a cycle? (d) Write a program that gives the order. (e) Is that the order you would follow?
:::
::: solucao
**(a)** A call back is an arrow $u \to v$ with $u$ in $S$ and $v$ outside. If $S$ contains everything its modules use, that arrow does not exist. In the other direction, suppose no arrow leaves $S$ and take a path $u = v_0 \to v_1 \to \dots \to v_m$ with $u$ in $S$. Since $v_0$ is in $S$ and no arrow leaves, $v_1$ is in $S$; repeat until $v_m$. Everything that can be reached is in $S$.

**(b)** Without a cycle, there is an order in which each module appears after all those it uses. Extract in that order. After each step, the extracted set contains the dependencies of all its members, and part (a) applies.

**(c)** In a cycle, each module reaches all the others. By (a), if one is in $S$, they all are. The cycle leaves whole or does not leave.

**(d)** The program joins each cycle into a block and orders the blocks.

```python rodar
import networkx as nx

uses = nx.DiGraph(
    [
        ("billing", "classes"),
        ("notices", "classes"),
        ("billing", "fees"),
        ("classes", "rooms"),
        ("rooms", "classes"),
        ("reports", "billing"),
    ]
)


def leaving_order(uses):
    blocks = nx.condensation(uses)
    order = nx.lexicographical_topological_sort(
        blocks.reverse(),
        key=lambda b: min(blocks.nodes[b]["members"]),
    )
    return [sorted(blocks.nodes[b]["members"]) for b in order]


out = set()
for block in leaving_order(uses):
    out |= set(block)
    back = [(a, b) for a, b in uses.edges if a in out and b not in out]
    print(" + ".join(block), "| calls back:", len(back))
```

```svg alt="Module graph with the leaving order: classes and rooms first, together; then the other modules, ending with reports" legenda="The number is the order of extraction. Whatever has left never needs to call what stayed. The cycle forces classes and rooms to leave as one block."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="134" y="150" width="252" height="48" rx="14" fill="none" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><rect x="148" y="18" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="39" font-size="15" fill="#e6edf3" text-anchor="middle">reports</text><rect x="68" y="88" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="120" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">billing</text><rect x="248" y="88" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">notices</text><rect x="8" y="158" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="60" y="179" font-size="15" fill="#e6edf3" text-anchor="middle">fees</text><rect x="148" y="158" width="104" height="32" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="179" font-size="15" fill="#e6edf3" text-anchor="middle">classes</text><rect x="268" y="158" width="104" height="32" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="320" y="179" font-size="15" fill="#e6edf3" text-anchor="middle">rooms</text><path d="M180 50L146.6 80.9" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(146.6 80.9) rotate(137)"/><path d="M100 120L77.4 149.8" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(77.4 149.8) rotate(127)"/><path d="M140 120L173.4 150.9" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(173.4 150.9) rotate(43)"/><path d="M285 120L232.7 152.3" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(232.7 152.3) rotate(148)"/><path d="M252 168L259.0 168.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(259.0 168.0) rotate(0)"/><path d="M268 182L261.0 182.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(261.0 182.0) rotate(180)"/><circle cx="378" cy="148" r="12" fill="#facc15"/><text x="378" y="153.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1</text><circle cx="362" cy="100" r="12" fill="#facc15"/><text x="362" y="105.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">4</text><circle cx="22" cy="150" r="12" fill="#facc15"/><text x="22" y="155.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">2</text><circle cx="56" cy="100" r="12" fill="#facc15"/><text x="56" y="105.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">3</text><circle cx="264" cy="30" r="12" fill="#facc15"/><text x="264" y="35.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">5</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">classes and rooms leave together</text></svg>
```

**(e)** Not always. The order guarantees that the new service does not depend on the monolith, and puts first precisely `classes`, which everyone calls: every call that was local becomes remote. The reverse order, starting with `reports`, has the opposite flaw. The service calls the monolith, and in exchange hardly anyone calls the service. That is why it is common to take out something at the edge first, with little incoming traffic, and to accept the call back for a while, as in [aula:strangler]. The theorem says what is possible with no call back. What each crossing costs, only measurement can say.
:::

## A research plan: does the fence change the code's route?
**Question.** Does switching on an automatic boundary check reduce the arrival of new dependencies between modules, or does it merely push them to routes the tool cannot see?

**Data.** Open projects that adopted a boundary tool on an identifiable date: the commit that creates the configuration. Look for those that use Import Linter, in Python, Packwerk or Spring Modulith. Record how many you found and how many you discarded.

**Method.** For each project, one year before and one year after, count three things per month: new arrows between modules seen by the tool; new entries in the list of exceptions; and new invisible routes, such as SQL in text that names another module's table. Compare with similar projects that did not adopt one. A fall in the first count with a rise in the third is the most interesting result.

**Pilot.** Three projects. Measure how far two people agree when classifying "another module's table", because ownership is rarely written down.

**Threats.** Whoever adopts the tool was probably already putting the house in order, so part of the improvement would have come anyway. Size changes over the year: use rates per commit. And open projects have little deadline pressure, which limits the conclusion for companies.

**What would change the conclusion.** If all three counts fall together, the fence teaches. If only the first falls, it displaces, and the lesson ought to insist more on the isolated test than on the import test.

# lembrar
## The debate: destination or a stop on the way?
**A stop.** Many of the studies treat the modular monolith as a stage before microservices [@alqoran2025]. Faustino and others defend the stage with an economic argument: the hard work, dividing the model, is done without the problems of the network. In their case, in four of the five modules half or more of the entities had to change in the first passage, while the second was made of many small, repetitive alterations [@faustino2022, p. 4-5].

**A destination.** Ghemawat and others propose always writing a single program, divided into components, and putting off the decision of how to distribute them [@ghemawat2023, p. 6]. Montesi and others come close by another road, with a single codebase from which a tool generates each service [@montesi2021, p. 1]. In both, the logical boundary is permanent and the physical one is a deployment detail.

**A ceiling and a step.** Khononov sets a limit on the destination: the bounded context marks the largest valid monolith [@khononov2021, p. 226], and each context should be a service or project of its own [@khononov2021, p. 41]. Classes and billing in a single program, each with its own model, would already be past it. The same book gives the best argument against haste: redrawing a logical line costs far less than redrawing a physical one, so it pays to start wide [@khononov2021, p. 161]. Ford and co-authors offer a step in between: a few large services, by subject, with the database still whole [@ford2022, p. 72].

**A caveat for both sides.** Fowler recommends starting with the monolith because it is difficult to get the lines right at the beginning. And he admits he would feel more comfortable about the smooth passage from careful monolith to services if he had heard a good number of cases in which it worked [@fowler2015]. He also records the counter-argument: building a monolith disciplined enough to be divided asks a great deal, and starting with services gets people used to separate teams from early on [@fowler2015]. The link between teams and modules belongs to [aula:conway]. Faustino's study is one case. Google's proposal has a prototype, and Carvalho and others record that the tool that grew out of it is in maintenance mode [@carvalho2026, p. 38].

**What decides it.** This lesson's position: treat it as a destination for as long as no measurement asks for anything else, and keep the boundaries as if it were a stop. The four rules are worth having even if nothing is ever extracted, because they reduce what each person has to understand in order to change one part.

## Open problems
::: aberto What counts as a modular monolith?
Al-Qora’n and Al-Said Ahmad point to a lack of consensus on the definition and to little comparable measurement [@alqoran2025]. Without a definition, two studies with the same name measure different things. **Method:** apply this lesson's four rules to projects that call themselves modular and report how many honour each one. **Threat:** the map of table ownership is rarely written down, and the researcher ends up deciding alone. **What would change the conclusion:** if almost none honours the data rule, the term today describes a way of arranging folders.
:::

::: aberto How often does the boundary give way in silence?
Carvalho and others propose 17 typical problems and ask for someone to measure how common each is in real projects, with the false alarm rate of the checks [@carvalho2026, p. 46]. The list also needs confirmation from outside: the two assessors, both authors, agreed on 11 of 17 classifications before discussing them [@carvalho2026, p. 47]. **Method:** run the checks on open projects that use Spring Modulith or Packwerk. **Threat:** those who use such tools are the ones who care most about boundaries. **What would change the conclusion:** if intrusions through the data are rare even without enforcement, the database gatekeeper is excessive zeal for small teams.
:::

::: aberto Releasing everything together with state that survives
Ghemawat and others prevent different versions from talking to each other by replacing the whole program at once. The database escapes: the new version reads what the old one wrote, and testing that cohabitation remains open for them [@ghemawat2023, p. 5]. A modular monolith has the same question, made worse by one thing: a schema change in one module is part of everyone's release. **Method:** repeat the passage between versions in a test environment, with data written by the previous one, and record the failures by module. **Threat:** test data is tidier than real data. **What would change the conclusion:** if most failures come from a few tables, the change in stages from [aula:paralela] can be required for those alone.
:::

## What to take to the next conversation about modules
1. Ask who owns each table. If nobody knows, start there.
2. Check for cycles between modules, and not only between files.
3. Put enforcement in all three places: imports, database permissions and the module running in isolation.
4. Return copies or values that do not change.
5. Write down which operations depend on a transaction that crosses modules.
6. Design ways in that take and return lists.
7. When violations keep growing, reread the map.
