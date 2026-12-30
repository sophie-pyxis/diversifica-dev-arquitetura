# ideia
## The list began by asking how to go, not whether there was a reason to go
The first pass brought the seven paths as if they were a neutral catalogue. They have a date of birth, authors and a point of view. It is worth knowing all three before labelling anything.

On 16 May 2011 Gartner put out a press release with five options for those who want to **take** applications to the cloud: rehost, refactor, revise, rebuild and replace [@gartner2011]. Read the starting question. The release imagines a director who orders "put some applications in the cloud" and a team that has to choose the way. That is why none of the five is switching off, and none is staying. The same text carries a warning that later copies lost: no alternative is a silver bullet, and the decision cannot be made in isolation from managing the portfolio [@gartner2011].

On 1 November 2016 AWS published its own version, with six. The text says it builds on Gartner's list. In come **retire** and **retain**. At the end of 2017 came the seventh, **relocate**, and AWS itself tells us why: it was the launch of a cloud service made with VMware [@orban2016; @allen2021]. One of the seven paths, then, joined the list because a product came into existence.

```svg alt="Timeline: 1995 asks whether refurbishing is worth it; 1998 includes the organisation; 2011 brings five Rs; 2016, six; 2017, seven" legenda="From top to bottom. The first two rows asked whether there was a reason to touch anything. From the third on, the question became how to go to the cloud."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><path d="M78 24V330" stroke="#94a3b8" stroke-width="3"/><circle cx="78" cy="36" r="9" fill="#a9b7c6"/><text x="60" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">1995</text><text x="100" y="38" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">is it worth refurbishing?</text><text x="100" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">refurbish, rebuild or stay</text><circle cx="78" cy="102" r="9" fill="#a9b7c6"/><text x="60" y="107" font-size="15" text-anchor="end" fill="#a9b7c6">1998</text><text x="100" y="104" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">and the organisation?</text><text x="100" y="124" font-size="15" text-anchor="start" fill="#a9b7c6">technical, business, people</text><circle cx="78" cy="168" r="9" fill="#6aaeff"/><text x="60" y="173" font-size="15" text-anchor="end" fill="#a9b7c6">2011</text><text x="100" y="170" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">five Rs, from Gartner</text><text x="100" y="190" font-size="15" text-anchor="start" fill="#a9b7c6">only ways of going</text><circle cx="78" cy="234" r="9" fill="#34d399"/><text x="60" y="239" font-size="15" text-anchor="end" fill="#a9b7c6">2016</text><text x="100" y="236" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">six Rs, from AWS</text><text x="100" y="256" font-size="15" text-anchor="start" fill="#a9b7c6">switching off and staying join</text><circle cx="78" cy="300" r="9" fill="#facc15"/><text x="60" y="305" font-size="15" text-anchor="end" fill="#a9b7c6">2017</text><text x="100" y="302" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">seven Rs</text><text x="100" y="322" font-size="15" text-anchor="start" fill="#a9b7c6">a new product joins</text></svg>
```

::: limite Check the genealogy at the source
An IBM page from 2025 tells another story: AWS is said to have added retire in 2016 and retain in 2017 [@ibm7r2025]. AWS's 2016 article contradicts the second part, because it already lists both. The date of Gartner's list also varies. The release we read is from 2011, and IBM says 2010, perhaps after the date of a paid report that we did not open.
:::

## Before the Rs, the question was another
Fifteen years before the cloud, software engineering already had methods for the old system. They began from a different place.

- Harry Sneed, in 1995, asked how to know whether refurbishing pays, compared with developing anew **or leaving things as they are**, and proposed quantifying costs and benefits [@sneed1995].
- Jane Ransom, Ian Sommerville and Ian Warren, in 1998, assessed the system from three sides: technical, business and **organisational**. The method could be applied at a high level and deepened where doubt was expensive [@ransom1998].
- Andrea De Lucia and colleagues, in 2001, joined value, risk and cost estimation in a decision script, tried out in a large software company [@delucia2001].

Compare that with the list of seven. The organisational axis has gone. The "do nothing" path became, in the 2016 text, a "revisit" or "do nothing (for now)", with the forecast that reasons to stay would shrink as the cloud grew [@orban2016]. The list became quicker to remember and less curious.

Recent research has begun to complain about this again. Wesley Assunção and colleagues, in a paper presented in Porto de Galinhas, Brazil, in 2024, note that the abundance of strategies can mislead those who have to choose. Among the ten challenges they list is precisely deciding between replacing, maintaining, evolving, re-engineering and migrating [@assuncao2024, p. 2, 3].

::: definicao Classifying applications, in this lesson
A **classification** gives each application a path, and keeps four things with it: the **fact** that decided, the **person** who answers for it, the **date** on which the decision expires and what would make it **change**. Without all four, there is a label and there is no decision.
:::

## Four letters ask another question: TIME
While the list of Rs was gaining fame, another acronym from the same Gartner circulated in portfolio management. The **TIME** model gives four destinations: tolerate, invest, migrate and eliminate. A monograph from the University of São Paulo, by Márcio Quelhas Alves, gathers this model and several relatives, and shows that authors agree neither on the names nor on the number of destinations [@quelhas2016, p. 52-54].

The two acronyms look like rivals and answer questions at different heights.

| | TIME | The Rs |
|---|---|---|
| Question | How much of our future fits in this application? | What building work will it go through? |
| Who answers | The business, with technology | Technology, with the business |
| Changes when | The strategy changes | The deadline, the contract or the technique changes |
| Typical mistake | A colour in the quadrant with no fact behind it | Building work chosen without knowing whether it is worth it |

The healthy order is the top one before the bottom one. "Invest" may lead to rebuilding. "Tolerate" goes with retaining or moving as is, and **not** with rebuilding. When the team arrives with the R ready and nobody has asked the first question, the building work decides the strategy.

The same monograph records the criticism: some find these matrices too simplistic [@quelhas2016, p. 51]. So they are. They serve to start the conversation, not to close it.

## What belongs to the neighbouring lessons
The end of a system, with archive, legal term and gates, belongs to [aula:racional]. The theory of weights, with its proofs, is in [aula:tradeoff], and the map of all weights for a single choice, in [aula:matrizestilo]. The case of the central computer that has been calculating money for decades is in [aula:mainframe]. The order in which applications leave is the subject of [aula:primeirajornada] and [aula:ondas]. The price of being able to go back is in [aula:reversivel].

This lesson keeps the label: where it comes from, what each supplier means by it, how much it depends on the order of the questions and when the best one is "stay" or "switch off".

# imagine
## The label makes you open the box, and does not say who wrote it
**Where it works.** The value of the label lies in the act of looking inside once. A whole house labelled "take" in ten minutes is a house nobody looked at.

**Where it misleads.** Boxes are separate. Applications share a database, a password and a file in the small hours. Giving away the neighbour's box by mistake is rare in a house move; switching off another application's database along with yours is common.

**What it hides.** Who brought the labels. If the lorry belongs to a removal company, the pack it hands out has several ways of writing "goes" and few of writing "stays". That does not make it dishonest. It makes it necessary for the house to have a pen of its own.

# preveja
## The same word, at four suppliers, lands in three places
Ask four people who studied from different material to predict how long a "refactor" takes. The answers run from weeks to years, and all of them may be right.

- In **Gartner's** list of 2011, refactor is running the application on the provider's platform, reusing languages and components the team already uses [@gartner2011].
- At **AWS**, it is refactor or re-architect, as a single item, described as the most complex of the paths [@awsestrategias2026].
- At **Microsoft**, the code changes and the architecture stays. Changing the architecture has another name, rearchitect [@microsoftcaf2026].
- At **Google**, it is modifying to take advantage of the cloud, and re-architect appears as a deeper relative [@googlemigrar2026].

```svg alt="Table with five degrees of change and four lists. The word refactor appears at adjust the base in Gartner, at change the design in AWS and at change the code in Microsoft and Google" legenda="Follow the yellow squares: the same word at three heights. Blue dot: the list has another name for that degree. Dash: no name of its own. The fit is this lesson's reading."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="172" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">Gartner</text><text x="172" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2011</text><text x="232" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">AWS</text><text x="232" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2026</text><text x="300" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">Microsoft</text><text x="300" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2026</text><text x="368" y="20" font-size="15" text-anchor="middle" fill="#a9b7c6">Google</text><text x="368" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">2026</text><text x="12" y="73" font-size="15" text-anchor="start" fill="#e6edf3">Take as is</text><circle cx="172" cy="68" r="7" fill="#6aaeff"/><circle cx="232" cy="68" r="7" fill="#6aaeff"/><circle cx="300" cy="68" r="7" fill="#6aaeff"/><circle cx="368" cy="68" r="7" fill="#6aaeff"/><text x="12" y="113" font-size="15" text-anchor="start" fill="#e6edf3">Adjust the base</text><rect x="159" y="95" width="26" height="26" rx="5" fill="#facc15"/><text x="172" y="114" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><circle cx="232" cy="108" r="7" fill="#6aaeff"/><circle cx="300" cy="108" r="7" fill="#6aaeff"/><circle cx="368" cy="108" r="7" fill="#6aaeff"/><text x="12" y="153" font-size="15" text-anchor="start" fill="#e6edf3">Change the code</text><circle cx="172" cy="148" r="7" fill="#6aaeff"/><path d="M225 148H239" stroke="#64748b" stroke-width="3"/><rect x="287" y="135" width="26" height="26" rx="5" fill="#facc15"/><text x="300" y="154" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><rect x="355" y="135" width="26" height="26" rx="5" fill="#facc15"/><text x="368" y="154" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><text x="12" y="193" font-size="15" text-anchor="start" fill="#e6edf3">Change the design</text><path d="M165 188H179" stroke="#64748b" stroke-width="3"/><rect x="219" y="175" width="26" height="26" rx="5" fill="#facc15"/><text x="232" y="194" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">R</text><circle cx="300" cy="188" r="7" fill="#6aaeff"/><circle cx="368" cy="188" r="7" fill="#6aaeff"/><text x="12" y="233" font-size="15" text-anchor="start" fill="#e6edf3">Write again</text><circle cx="172" cy="228" r="7" fill="#6aaeff"/><path d="M225 228H239" stroke="#64748b" stroke-width="3"/><circle cx="300" cy="228" r="7" fill="#6aaeff"/><circle cx="368" cy="228" r="7" fill="#6aaeff"/><text x="200" y="272" font-size="15" text-anchor="middle" fill="#facc15">R: where each list uses the word refactor</text></svg>
```

The **British government's** guide, read on the same date, has five names: retain, retire, re-host, repurchase and re-platform. There is no word for changing the code [@govuklegado2026].

The prediction that goes wrong is the schedule. Two companies sign a contract to "refactor twenty applications"; one is thinking of adjusting code and the other of redesigning. The disagreement appears with the first invoice. The remedy costs an afternoon: a one-page glossary, with what **changes** and what **does not change** on each path, attached to the contract.

## "Each application fits one path" fails at the first one with a database
An application has screens, a program, a database, integrations and people. Each part may go by its own path. A services team at Google wrote this in 2021, with a frankness rare in supplier material. Almost no application falls wholly into one of the strategies. The database changes platform, the program goes as is, the load balancer is replaced. And the Rs, says the text, are not really strategies: they hold the place of everything that is **not yet known** about the application [@mcwilliam2021].

The sentence is useful because it gives the label another job. On the first day, "move with adjustments" means "we think the database is a common one and nobody has checked". A good label brings the doubt along, and the next task is to settle the doubt, not to carry out the label.

The same post states that an organisation's policies and capabilities weigh more in the final path than planning done from the top [@mcwilliam2021]. A manual approval per application, for instance, takes away the advantage of moving everything in series. It is the opinion of those who do the work, with no published data. It fits with what a Brazilian dissertation heard.

## Those who decide think of risk and memory, not only of technique
Renato Teixeira, in a master's at the Federal University of Technology of Paraná, in 2026, reviewed the literature and interviewed technology professionals from organisations in Latin America. The decision to modernise rarely came from technology alone. The organisation, the perception of risk and the accumulated experience of those deciding all weighed in [@teixeira2026]. We read the abstract, which does not say how many people were heard.

Accumulated experience cuts both ways. One of the banks studied in [aula:mainframe] chose to stay because it remembered a failure. The memory was true. Whether it still held, ten years later, with another team and another tool, nobody measured.

## People agree about the future and disagree about the present
The classification meeting assumes that everyone knows what each application does. Action research in a multinational energy company measured this. The team gathered requirements for the new system and asked several people to assess the list. Agreement on how clear the items were reached 0.94, and on how correct they were, 0.90, on an index whose maximum is 1. When the question was whether the **old** system already did each thing, agreement fell to 0.45. No item was unanimous [@karper2026].

It is one company and one project. The pattern, however, changes the prediction about the meeting. The fight you expect is about the destination. The one that will happen is about what the application does today, and it turns up disguised as a fight about the destination. When two people defend different labels, ask first: "what do you think it does on Mondays?".

## Published success is not a sample
A tempting number is going round: in 275 cases, moving as is cut costs by 40%. It comes from a 2025 paper by researchers in Kharkiv, Ukraine, and the origin of the data is in the method. The cases are **success** stories published on the pages of AWS, Google and Microsoft. When a story did not give the cost, the value was filled in by a statistical model [@shutko2025, p. 25, 26].

Look at the three results side by side: 40.06% saved by moving as is, 38.12% by adjusting and 42% by re-engineering [@shutko2025, p. 23]. If the path mattered, savings ought to separate them. They hardly do. One possible reading is that the number measures **what a company agrees to publish**, and that does not depend on the path. It is hard to imagine a case in which the bill went up earning a publicity page.

A study with the opposite design shows what is missing there. At Ericsson, in Sweden, researchers worked out what it would cost to put a product on a public cloud **keeping the architecture**. The cost would rise by up to 50%, in good part because of the database and its licences [@sundelin2025, p. 2]. It is a single product, chosen for convenience, and it is a calculation made before the move. Its worth is in explaining the mechanism: what weighs on the invoice may be the piece nobody thought of changing.

# rodar
## The same answers, in another order, give another plan
Rede Caminho Novo asked four questions in sequence, and the first "yes" decided. The sequence looked like tidiness. It is a choice with an effect that can be measured in weeks.

Four questions can be asked in 24 orders. The program below applies all of them to the case's four applications, without changing any answer.

```python rodar
from itertools import permutations

# what each application answers "yes" to, and the case's weeks
cases = {
    "reports": {"unused", "common db"},
    "turnstiles": {"tied"},
    "payroll": {"product", "common db"},
    "enrolment": {"common db"},
}
weeks = {"unused": 1, "tied": 2, "product": 8, "common db": 10}


def plan(order):
    choice = {}
    for app, yes in cases.items():
        choice[app] = next(q for q in order if q in yes)
    return choice["reports"], choice["payroll"]


def count():
    times = {}
    for order in permutations(weeks):
        key = plan(order)
        times[key] = times.get(key, 0) + 1
    return times


for (reports, payroll), n in sorted(count().items()):
    total = weeks[reports] + weeks[payroll] + 2 + 10
    print(f"{n} orders, {total} weeks")
    print(f"   reports: {reports}; payroll: {payroll}")
```

There are four different plans, from 21 to 32 weeks. The gap between the best and the worst is 11 weeks, more than moving the whole of enrolment, and nobody changed a fact.

```svg alt="Four bars: 21, 23, 30 and 32 weeks, depending on where two questions sit. The two ends appear in 8 of the 24 orders each" legenda="The same four applications and the same answers. Only the order of the questions changed. On the right, in how many of the 24 possible orders each plan appears."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">use and product early</text><rect x="14" y="38" width="168" height="22" fill="#34d399"/><text x="190" y="55" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">21 weeks</text><text x="388" y="30" font-size="15" text-anchor="end" fill="#a9b7c6">8 of 24</text><text x="14" y="88" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">use early, product late</text><rect x="14" y="96" width="184" height="22" fill="#6aaeff"/><text x="206" y="113" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">23 weeks</text><text x="388" y="88" font-size="15" text-anchor="end" fill="#a9b7c6">4 of 24</text><text x="14" y="146" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">use late, product early</text><rect x="14" y="154" width="240" height="22" fill="#facc15"/><text x="262" y="171" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">30 weeks</text><text x="388" y="146" font-size="15" text-anchor="end" fill="#a9b7c6">4 of 24</text><text x="14" y="204" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">both late</text><rect x="14" y="212" width="256" height="22" fill="#fb8b8b"/><text x="278" y="229" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">32 weeks</text><text x="388" y="204" font-size="15" text-anchor="end" fill="#a9b7c6">8 of 24</text></svg>
```

Notice what **did not** change. The turnstiles and enrolment get the same path in all 24 orders. It is the school reports and payroll that swing. There is a reason, and it tells you where to spend the meeting.

::: teorema Order matters only for those who answer "yes" more than once
In a list of questions where the first "yes" decides, an application gets the same path in **all** orders if, and only if, it answers "yes" to exactly one question, or to none.
:::

::: demonstracao
If there is a single "yes", it is the first in any order, and the path is always its own. If there is none, the application goes back to a person in any order.

Now suppose two answers are "yes", to questions $A$ and $B$, with different paths. Put $A$ ahead of all: the path is $A$'s. Put $B$ ahead: the path is $B$'s. The two orders give different results, so the order matters. ∎
:::

The use is direct. Before the meeting, count how many times each application says "yes". Those with one do not need a debate about method. Those with two or more depend on whoever wrote the list, and it is on them that people should spend the hour.

## Asking in order is weighing, with enormous weights
Some people prefer the list of questions because "it needs no weights". It has weights. They are the most extreme that exist.

::: teorema Every order of questions is a sum with weights that halve each time
Take $k$ questions in order. Give the path of the $i$-th question the score $2^{k-i}$ if the answer is "yes" and $0$ if it is "no". The path with the highest score is that of the first "yes". What is more, the score of the first "yes" exceeds the **sum** of the scores of all those that come after.
:::

::: demonstracao
The scores $2^{k-1}, 2^{k-2}, \dots, 1$ go down, so the largest among the non-zero ones is that of the first "yes". If it is in position $i$, the sum of all the following ones is at most $2^{k-i-1} + \dots + 1 = 2^{k-i} - 1$, which is less than $2^{k-i}$. ∎
:::

The second part is the surprising one. In an ordered list, **nothing that comes later makes up for what came before**, even if everything points the same way. If "is there a product on sale?" comes before "can the team adopt it in 40 weeks?", a product on sale beats any difficulty of adoption. Peter Fishburn gathered, in 1974, the theory of this kind of rule, which he called lexicographic, like the order of words in a dictionary: the second letter counts only when the first is a tie [@fishburn1974].

Is that good or bad? It depends on the criterion. For "the law says keep it", rigidity is a virtue, because no saving should beat the law. For "there is a product on sale", it is an exaggeration. The practical rule that comes out: **in order, only what is an obligation; on the scales, what is a preference.**

## When weights decide, and when they decide nothing
Suppose the school network swaps the list for scores, on three criteria: fits the deadline, improves the system, is safe. The scores are invented. The program tries 171 combinations of weights for three applications and counts who wins.

```python rodar
# scores from 0 to 10, invented, in order: deadline, gain, safety
apps = {
    "enrolment": {
        "move": (9, 3, 8),
        "adjust": (7, 6, 7),
        "rebuild": (2, 10, 3),
    },
    "library": {"retain": (10, 2, 9), "product": (7, 7, 6)},
    "meals": {
        "move": (9, 4, 8),
        "adjust": (7, 4, 7),
        "rebuild": (2, 5, 3),
    },
}


def wins(options):
    n = dict.fromkeys(options, 0)
    for a in range(1, 20):
        for b in range(1, 20 - a):
            weight = (a, b, 20 - a - b)
            score = {
                name: sum(w * x for w, x in zip(weight, marks)) for name, marks in options.items()
            }
            n[max(score, key=score.get)] += 1
    total = sum(n.values())
    return {name: f"{100 * v / total:.0f}%" for name, v in n.items()}


for app, options in apps.items():
    print(app, wins(options))
```

Read from the bottom up. For **meals**, moving wins in 99% of the combinations. Arguing about weights there is theatre. For the **library**, retaining or buying a product depends on a threshold: retaining wins while gain weighs less than three eighths of the total. For **enrolment**, three paths have a region of their own.

```svg alt="Triangle of dots with three regions: at the top, where gain dominates, rebuild wins; in a band in the middle, adjust; at the bottom, move" legenda="Each dot is a combination of weights. Near a corner, only that criterion counts. Enrolment changes path depending on the place: the choice depends on what you value. Invented scores."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><circle cx="319.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="312.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="305.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="298.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="291.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="284.0" cy="187.0" r="5.2" fill="#34d399"/><circle cx="277.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="270.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="263.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="256.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="249.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="242.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="235.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="228.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="221.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="214.0" cy="82.0" r="5.2" fill="#fb8b8b"/><circle cx="207.0" cy="71.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="61.0" r="5.2" fill="#fb8b8b"/><circle cx="305.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="298.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="291.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="284.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="277.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="270.0" cy="187.0" r="5.2" fill="#34d399"/><circle cx="263.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="256.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="249.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="242.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="235.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="228.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="221.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="214.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="207.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="82.0" r="5.2" fill="#fb8b8b"/><circle cx="193.0" cy="71.5" r="5.2" fill="#fb8b8b"/><circle cx="291.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="284.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="277.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="270.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="263.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="256.0" cy="187.0" r="5.2" fill="#34d399"/><circle cx="249.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="242.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="235.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="228.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="221.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="214.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="207.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="193.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="186.0" cy="82.0" r="5.2" fill="#fb8b8b"/><circle cx="277.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="270.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="263.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="256.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="249.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="242.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="235.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="228.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="221.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="214.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="207.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="200.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="193.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="186.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="179.0" cy="92.5" r="5.2" fill="#fb8b8b"/><circle cx="263.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="256.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="249.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="242.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="235.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="228.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="221.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="214.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="207.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="200.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="193.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="186.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="179.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="172.0" cy="103.0" r="5.2" fill="#fb8b8b"/><circle cx="249.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="242.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="235.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="228.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="221.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="214.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="207.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="200.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="193.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="186.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="179.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="172.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="165.0" cy="113.5" r="5.2" fill="#fb8b8b"/><circle cx="235.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="228.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="221.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="214.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="207.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="200.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="193.0" cy="176.5" r="5.2" fill="#34d399"/><circle cx="186.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="179.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="172.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="165.0" cy="134.5" r="5.2" fill="#fb8b8b"/><circle cx="158.0" cy="124.0" r="5.2" fill="#fb8b8b"/><circle cx="221.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="214.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="207.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="200.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="193.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="186.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="179.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="165.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="158.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="151.0" cy="134.5" r="5.2" fill="#34d399"/><circle cx="207.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="200.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="193.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="186.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="179.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="165.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="151.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="144.0" cy="145.0" r="5.2" fill="#34d399"/><circle cx="193.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="186.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="179.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="165.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="137.0" cy="155.5" r="5.2" fill="#34d399"/><circle cx="179.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="172.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="165.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="166.0" r="5.2" fill="#34d399"/><circle cx="165.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="158.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="176.5" r="5.2" fill="#6aaeff"/><circle cx="151.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="144.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="116.0" cy="187.0" r="5.2" fill="#6aaeff"/><circle cx="137.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="130.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="116.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="109.0" cy="197.5" r="5.2" fill="#6aaeff"/><circle cx="123.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="116.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="109.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="102.0" cy="208.0" r="5.2" fill="#6aaeff"/><circle cx="109.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="102.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="95.0" cy="218.5" r="5.2" fill="#6aaeff"/><circle cx="95.0" cy="239.5" r="5.2" fill="#6aaeff"/><circle cx="88.0" cy="229.0" r="5.2" fill="#6aaeff"/><circle cx="81.0" cy="239.5" r="5.2" fill="#6aaeff"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#e6edf3">only gain counts</text><text x="12" y="276" font-size="15" text-anchor="start" fill="#e6edf3">only the deadline</text><text x="388" y="276" font-size="15" text-anchor="end" fill="#e6edf3">only safety</text><circle cx="36" cy="302" r="7" fill="#6aaeff"/><text x="49" y="307" font-size="15" text-anchor="start" fill="#a9b7c6">move 56%</text><circle cx="150" cy="302" r="7" fill="#34d399"/><text x="163" y="307" font-size="15" text-anchor="start" fill="#a9b7c6">adjust 24%</text><circle cx="270" cy="302" r="7" fill="#fb8b8b"/><text x="283" y="307" font-size="15" text-anchor="start" fill="#a9b7c6">rebuild 20%</text></svg>
```

With equal weights, moving and adjusting **tie** for enrolment, both with 20 points. The first pass chose to adjust, by the order of the questions. The scores do not contradict the choice and do not support it on their own either. Whoever signs should write: "here the method does not decide; we decided to adjust because the database is a common one and the team knows it".

The technique of sweeping the weights and counting wins has a name and a literature. Risto Lahdelma and Pekka Salminen developed it for groups that cannot or will not state weights: instead of asking "how much is it worth", it shows **which values would make each option win** [@lahdelma2001]. The lesson [aula:matrizestilo] draws the full map for one choice.

In a portfolio, the gain is another. The sweep separates the applications into two piles: those that do not depend on opinion and those that do. The second pile is the one that deserves a meeting, an investigation and, sometimes, an experiment. The first can get moving.

One warning about the scores is missing. Robyn Dawes showed, in 1979, that adding up criteria with equal weights predicts better than the intuition of someone judging case by case, in problems with a numerical outcome to check [@dawes1979]. The finding encourages using a sum without fighting over the weights. It does not license trusting scores invented on the spot: his studies used measurements.

## Three real systems of the Brazilian government, with the weights changed
It is rare for an organisation to publish the scores it used. Breno Costa did, in a master's at the University of Brasília. He created an indicator of perceived risk to decide the order of migration and applied it to three systems of a federal agency. The teams gave scores from 1 to 5 on six tasks, and a higher score means less risk [@costa2018, p. 33, 34].

| Task | Weight | System A | System B | System C |
|---|---|---|---|---|
| Cost of the migration | 3 | 5 | 3 | 4 |
| Dependencies | 3 | 4 | 3 | 4 |
| Migration scenario | 1 | 4 | 4 | 5 |
| Contracting the provider | 3 | 4 | 5 | 5 |
| Training | 1 | 2 | 3 | 3 |
| Incompatibilities | 1 | 5 | 5 | 5 |

The published result puts C in front, with 4.37, then A, with 4.11, and B, with 3.87. The dissertation says plainly where the weights came from: from the tacit knowledge and the experience of the researchers [@costa2018, p. 28, 34]. This lesson's question is a natural one. **And if they had been others?**

We worked it out again with 1,296 combinations of weights. System C comes first in 94% of them. The reason is in the table: C ties with or beats B on **every** row, and no weight in the world reverses that. The real contest is between A and B for second place, and between A and C when cost weighs a great deal.

The recommendation "start with C" did not depend on the weights. Anyone who fought over them would waste the afternoon. The recommendation "B last" is weaker: in about a fifth of the combinations, the last one is A. The recalculation is this lesson's, with the dissertation's numbers.

::: limite Robust means robust to the weights
The scores are the teams' own perceptions. If they got the "dependencies" score wrong, no sweep of weights gives a warning. The test measures whether the conclusion depends on **taste**. Whether it depends on **facts**, only investigation can tell.
:::

## The labels tie themselves together: staying on one side and going to the other
So far each application has received its label alone. Two applications that talk a lot do not have that freedom. The example is a sum about distance, with invented numbers.

The enrolment screen makes 400 queries in a row to the database to open a pupil's record. In the same building, each round trip takes half a thousandth of a second: 400 × 0.5 ms = 0.2 seconds. Nobody notices. The classification says to move the screen and **retain** the database in the building until next year. Between the two places, each round trip now takes 12 thousandths: 400 × 12 ms = 4.8 seconds. Not one line of the program changed, and the screen became 24 times slower.

The two labels were right separately and wrong together. There are three ways out: move both, retain both, or bring the 400 queries down to a few, which is already another label for the screen.

The remedy is to draw the links **before** labelling, and to mark the talkative ones. Each group joined by thick lines gets one decision. The work shrinks too: thirty applications may become twelve groups. The Brasília dissertation includes this same concern among the risks, and speaks of assessing network delay when the dependency stays behind [@costa2018, p. 28, 29]. Choosing the best **set**, with obligations between the pieces, is a problem for the lesson [aula:racional].

## When the sum does not fit, count per extra week
Classifying application by application ignores that there is only one team. Rede Caminho Novo was left with 19 weeks of slack and a wish list. Each improvement swaps the cheap path for a dearer one. The gains are scores invented by the room.

| Improvement | Extra weeks | Gain | Gain per week |
|---|---|---|---|
| Library: from retain to product | 5 | 4 | 0.80 |
| Payroll: from move to product | 4 | 3 | 0.75 |
| Enrolment: from adjust to rebuild | 14 | 9 | 0.64 |
| Timetable: from move to product | 10 | 5 | 0.50 |

Those who sort by gain choose enrolment first. Those who sort by gain **per week** begin with the library and payroll: they spend 9 weeks, score 7, and enrolment no longer fits, only the timetable, which closes at 19 weeks with a gain of 12. The best combination that fits in 19 weeks is library plus enrolment, with a gain of 13. Neither rule of thumb finds it for certain.

The lesson is not to memorise the knapsack method. It is two questions. **How much extra** does this path cost against the cheapest one that solves the problem? And **what no longer fits** if it goes in? A list of Rs without the "extra weeks" column invites each department to ask for the best path for its own application, and the bill appears only at the end.

The example spends the whole slack, and the first pass showed the danger of that. Set a reserve aside first, and only then share out the rest.

## How much is one more look worth?
Investigating costs money. So does classifying at a glance, when you get it wrong. One line of arithmetic can decide.

Let $p$ be the chance that the label is wrong, $D$ the damage of finding out late and $c$ the cost of investigating now. If investigating reveals the error whenever there is one, it is worth it when

$$ c < p\,D $$

For the 2009 school reports, say that the chance of someone still needing them is 10%, and that switching them back on in a hurry costs 6 weeks. The product is 0.6 of a week. Three days asking the school offices breaks even. A two-week audit does not. For payroll, with a 30% chance that the product will not do and 20 weeks of damage, the product is 6 weeks. A two-week investigation pays for itself three times over.

The chances are guesses, so the sum serves to **compare**, not to forecast. It teaches where the hour pays. The same care spent equally on thirty applications is waste on twenty and shortage on five. An investigation that would not change the label, whatever the result, is worth zero and can be cut without guilt.

## The British government swapped the score for a veto
There is a rare case in which you can watch an institution change method, with both texts published.

**The first method was a score.** Each system received points on seven criteria for the likelihood of trouble, from 1 to 6, and six for impact, from 1 to 5. In each group, you took the average of the **mean** score and the **maximum** score. The two results were multiplied. From 16 upwards, the system was "red" [@govukmarco2026].

The official example, a fictional personnel system, gives 5.71 for likelihood and 4.67 for impact, and the product is 26.67. We worked it out again and it checks.

Now try a case the example does not show. A system does well on six criteria, with a score of 1, and on one of them it is already at the bottom: **there is nobody left who understands it**, score 6. The impact is the maximum on one criterion and the minimum on the others.

| | Mean | Maximum | Between the two |
|---|---|---|---|
| Likelihood: six scores of 1 and one of 6 | 1.71 | 6 | 3.86 |
| Impact: one score of 5 and five of 1 | 1.67 | 5 | 3.33 |
| Product | | | **12.9** |

It stays below 16. The system nobody understands is not red. The maximum was put into the formula to prevent this, and the multiplication undid half of the protection.

**The second method is a veto.** In August 2026 the government published a new definition. It says that legacy is a **classification, not scored**: fail any one of the seven criteria, and the system is legacy and needs fixing. There are three outcomes, and the middle one warns that the system will become legacy within 12 months if nothing is done [@govukdefinicao2026]. In the table's case, the system is in. The old guide states that it is under review to align with the new one [@govukmarco2026].

The veto has a cost, which time will show. Marking everything that fails at something may end in a list too long to prioritise. The score sorts and hides; the veto reveals and does not sort. A good process uses both, in the right sequence: a veto to get onto the list, a score for the queue.

# linhas
## Line 1: the case's four questions, and the three that are missing
The school network's list goes from the cheapest to the most laborious. It is a good criterion for ordering, because one "unused" saves all the rest. The comparison with the previous section shows that it mixes an obligation, a physical constraint and two preferences. A more careful list would separate them.

| Question | Type | Where it goes |
|---|---|---|
| Is there a law, contract or court case that obliges us to keep it? | Obligation | First, in order |
| Is any part tied to a place or a device? | Constraint | Second, in order |
| Does anyone use it, and who loses if it ends? | Fact to establish | Third, with a deadline for the answer |
| Is there a product that serves **without** changing the product? | Preference | On the scales |
| Can the team support it afterwards? | Preference | On the scales |
| What gets better for those who use it? | Preference | On the scales |
| What do we not know yet? | Doubt | Beside every answer |

The first question would have spared the fright of the school census, which the first pass uses as a challenge.

## Line 2: "the first yes decides" needs an exit door
The rule stops each person from defending the path they like. It needs two pieces so as not to become a machine for mistakes.

- **The written exception.** Whoever wants another path writes in five lines which fact the rule did not see. Microsoft recommends a similar design: a default path for the portfolio and exceptions justified by each application's owners [@microsoftcaf2026].
- **The exception counter.** If half the applications ask for an exception, it is the rule that is wrong. If none of thirty asks, probably nobody read it.

## Line 3: "unused" is a measurement with a window, a limit and an owner
The 2009 school reports have been idle for 900 days. It is a clear case. The numbers in circulation for the other cases depend on how you measure.

| Source | What counts as idle | Window |
|---|---|---|
| AWS, "zombie" [@awsestrategias2026] | Average processor and memory use **below 5%** | Not given in that sentence |
| AWS, "idle" [@awsestrategias2026] | Average use between 5% and 20% | 90 days |
| Koomey and Taylor, "comatose" [@koomey2017, p. 2] | **No** sign of network, user, connection, memory or processor | Six months |

They are different rulers for words that sound the same. With the strictest, Jonathan Koomey and Jon Taylor found about a quarter of physical servers idle, in companies that had not yet acted, and close to 30% of the virtual machines in part of the sample [@koomey2017]. The data came from a supplier of measuring tools: five sites in the first round and close to double that in the second. The sample was not drawn at random.

The report's best result is another one. In a group followed for two years, the idle ones fell from 34% to 8% of the servers after the companies **saw the list** [@koomey2017, p. 5]. Measuring and showing solved most of it, with no modernisation project at all. Notice what was lost along the way: one of the five sites from the first year did not release its data for the second.

An idle server may also be the census one, which wakes up once a year. The lesson [aula:racional] works out the chance of a window missing an annual use. Here the short rule is enough: **the window has to be longer than the longest cycle of the business.** Strobl gives the same advice in his thesis, and adds another: start keeping usage logs now, and stop only on the day the system is switched off [@strobl2019, p. 84].

## Two lists, and what only one of them saw
The report-card system had a clear record. The reporting server of Rede Caminho Novo did not: it held hundreds of tables, and the move had to know which ones somebody read. Keila opened the **code** of the reports and followed each one to its tables. She found 52. Separately, Téo counted the **real reads** over eight weeks. He found 38.

The room's first wish was to choose the better list. Sônia asked to cross them.

| | In the reads | Not in the reads |
|---|---|---|
| **In the code** | 31 | 21 |
| **Not in the code** | 7 | ? |

Each cell tells a story. The 31 are confirmed by two paths. The 21 belong to reports nobody opened in eight weeks: abandoned, or yearly. The 7 are read and appear in no report at all: somebody queries them by hand. **The finding is in the two cells where the lists disagree**, and whoever chooses the better list throws one of them away.

The fourth cell can be estimated too. If the two searches were independent, the proportion in one column would hold for the other, and the number of tables neither saw would be $21 \times 7 / 31 \approx 4.7$. The manual of the Dutch statistics office teaches this calculation, called capture-recapture, and a version corrected for small samples, which here gives $21 \times 7 / 32 \approx 4.6$ [@cbs2026, p. 4]. About five tables, then, outside the 59 known ones.

::: limite Read the five as "probably more than five"
The calculation assumes independent searches. Ours are not: a heavily used report appears in the code **and** in the reads. When the sources move together, the overlap goes up and the estimate of what is missing goes down [@cbs2026, p. 5-6]. It also assumes that every table had some chance of appearing in both searches, and a read made once a year had no chance at all in eight weeks. The number is good for not writing "the list is complete". It is no good as a budget.
:::

The 7 led to a name. They were queries by Nair, from a school office. In the interview, weeks earlier, she had answered: "I use everything". Valdir concluded that she was exaggerating to protect her corner. There was a closer explanation. In the previous move, Nair answered precisely, listed three reports, and the fourth, which she forgot, was switched off in the middle of enrolment. "Everything" was what she had learnt to say.

Forgetting, here, is normal. In a 1984 review, Russell Bernard, Peter Killworth, David Kronenfeld and Lee Sailer gathered studies comparing what people report of their own behaviour with what was observed. Their conclusion is that, on average, about half of what is reported is wrong in some way. And they say whose responsibility it is: that of the person asking [@bernard1984, p. 503, 513]. The review is about food, health and conversations, and not about tables. But the lesson fits: the interview is for finding out **why** somebody uses something. To find out **what** they use, measure.

Sônia recommends, and manages neither Nair nor Keila, who took the crossing personally: "So my tracing was wrong". It was not. It cannot see a query made by hand, and the count cannot see what is yearly. She wrote both blind spots under the table, with the same emphasis, so that neither method looked guilty.

There remained a choice with a price. Waiting for the whole year's cycle would give the safest list and overrun the 40 weeks. Going ahead with the 31 confirmed ones would fit comfortably and would do to Nair again what had already been done. The network took all 59, with a written promise: **whoever finds a table missing gets it within two days**, for a year, with no need to justify its absence from the list. The price was keeping a copy of what was left behind for that year, and carrying 21 tables that perhaps nobody will open.

::: exercicio The question Nair can answer
Replace "Which reports do you use?" with three questions that help Nair to remember and do not punish her for forgetting.
:::

::: solucao
"In which week of the year is your work tightest, and what do you open that week?" "What has somebody asked you for urgently, so that you had to go looking?" "I saw seven queries of yours in the log. Will you tell me what each one is for?" And, before the three: "If we forget something, it comes back in two days. You do not have to list everything today".

**Criteria.** Do the questions use dates and situations, and not system categories? Does one of them start from what was measured, and does the person know there was measurement? Was the consequence of forgetting removed before the question? Anyone who began with "what can we switch off?" will hear "nothing".
:::

One step up, a principal asks for both methods to run every time, in every move, and keeps the disagreements as the result. A director learns from "I use everything": today's exaggerated answer is often the price of yesterday's badly made cut.

## Line 4: "retain" is the name of five situations
The turnstiles stay because they talk to a box bolted to the gate. It is one of five reasons that turn up under the same label. Each expires in its own way.

| Why it stays | What makes it expire | What to write beside it |
|---|---|---|
| Tied to a device or a place | The replacement of the device | The date of the replacement |
| Legal obligation | The end of the term | The article and the last day |
| Recently refurbished | The end of the investment's life | The year |
| Nobody has understood it yet | The answer | The question, and who will answer it |
| It is fine as it is | Nothing; it is a destination | What would change our mind |

The fourth is the dangerous one, because it dresses up as the others. AWS's guide calls it high risk and includes it among the legitimate reasons to retain [@awsestrategias2026]. It is legitimate with a deadline. Without one, "retain" comes to mean "we did not want to look". Microsoft's asks for a review date for everything that stays [@microsoftcaf2026].

The fifth is the forgotten one. A stable, inexpensive application, with someone to look after it, is not behind anything. Assunção and colleagues keep a quadrant for it: good technical quality and low business value call for ordinary maintenance, not refurbishment [@assuncao2024, p. 2].

## Triage is deciding which error you prefer
Classification has an older cousin. At the scene of an accident, someone decides in the street whether a person goes to a trauma centre or to the nearest hospital. Both errors have a name. **Undertriage** is sending a serious case to the wrong place. **Overtriage** is filling the centre with a mild case.

The professionals do not try to bring both to zero, because reducing one increases the other. They stated their preference. A document from the American College of Surgeons, cited in an Italian systematic review of 2021, accepts 25% to 35% of overtriage in order to keep undertriage at 5% [@gianola2021]. The same review, with 15 studies, saw the accuracy of the tools vary a great deal.

Bring the question to the applications. Retiring what is still needed and retaining what no longer serves are errors of different sizes. The first shows up in a day and has a victim. The second costs a little each month, in silence. If the room accepts keeping three useless ones so as not to kill one that is needed, write that down **before** looking at the list. Those who do not state their preference find out what it was at the first incident.

The analogy has a limit. In the street, the decision takes minutes and cannot be undone. An application allows an intermediate stage: switch it off for a month, with the data kept, and switch it back on if someone shouts.

## "It is going to end" is a label that fulfils itself
Labels do not describe from a distance. They change what people do the next day.

Burton Swanson and Enrique Dans studied 758 systems in 54 organisations. Their hypothesis is that managers **balance** maintenance effort against the lifetime they expect of the system. The data gave support to a model with that relationship. Something less expected appeared too: larger systems tended to have a **longer** life expectancy, against what part of the literature recommended [@swanson2000].

Read that with the label in your hand. If the list says the application ends in two years, maintenance is cut, the good person moves to another team and nobody fixes what annoys people. A year later it is worse, and the label seems to have been right. If the replacement is late, what remains is an essential, abandoned system. It was something like what Brazil went through with social security collection, a case told in [aula:mainframe].

The study is about correlation and perception. It does not prove that the label causes the neglect; that reading is this lesson's. The precaution costs little: every label of ending carries a **maintenance floor** until the date, and the floor comes down only when the system is switched off.

## Line 5: a product on sale works when the organisation accepts its way
"Is there a product on sale?" is the most optimistic question on the list. Products for payroll exist by the dozen. The question that decides is the next one: **does the network accept working the way the product works?**

The Danish police answered the expensive way. It bought a system based on a standard product to replace the old one, for cases and documents. During the project, the idea took hold that the new one should do what the old one did. The product was adapted to the police, and not the other way round. It ended up, in the audit's words, as a bespoke solution built on a standard system [@rigsrevisionen2013, p. 3]. The rest of the story is in the next part.

An inexpensive test: list the ten things that today's payroll does and that would annoy people if they changed. For each one, ask whether it is law, agreement or habit. Habit can be swapped. If more than three remain that are not habit and that the product does not do, the path is probably not to buy a product.

## Line 6: "move with adjustments" hides the database bill
Enrolment has a common database, and so it gets the middle path. In the Ericsson study, the database and its licences explained a good part of the rise in cost [@sundelin2025, p. 2]. "Common" means that there are people who can run it. It does not mean that it costs the same somewhere else.

The study found one more thing: those who used the product through a program made needless calls, at least 10% more than necessary in many cases [@sundelin2025, p. 2]. On your own server, with room to spare, that waste does not show on the bill. When you are charged by use, it shows every month. Before moving, look at who calls too much.

## What the case got right, and research supports
The most important sentence in the meeting was Sônia's: "first, does anyone use it?". Strobl, who studied four large migrations, treats the right moment for it as a golden rule. Finding out that a part is not used **before** the analysis saves everything. Finding out after it has been migrated costs twice. He also recommends that every function have at least one person to defend it; the one that has nobody may not need to exist [@strobl2019, p. 83, 84].

His method joins four sources: talking to the departments, reading the program, usage logs and the contents of the database. A table that has been empty for years is a testimony.

# quebre
## The single answer has several outfits
Téo's slide said "refactor all four". It is the most visible version of the mistake. There are others, more respectable.

- **"Cloud first."** Every application goes, and the only discussion is how.
- **"If it works, leave it alone."** Every application stays, and nobody signs.
- **"Let's go SaaS."** Every system becomes a product, including what only the organisation does.
- **"80% rehost."** The single answer with a decimal point.

The common sign is the conclusion arriving before the list. A quick test: ask the author of the proposal for three applications that **do not** fit it. Those who looked answer at once.

The last one deserves care, because it looks like analysis. A target per path teaches people to label for the target. The application that ought to end becomes "moved", because moving counts and ending it takes work with its owner. The lesson [aula:goodhart] deals with this mechanism.

## When the best decision was to switch off the new one and keep the old
The Danish police had a case and document system called POLSAS. It judged that the system would not cope with the future and contracted the replacement, POLSAG, in 2007. The project was replanned in 2009. In December 2010 it went into use in one district, the island of Bornholm, in the Baltic [@rigsrevisionen2013, p. 1].

The officers worked for a year with a system that, from their point of view, did not work well. There was little training. The contract did not oblige the supplier to correct critical errors at once [@rigsrevisionen2013, p. 2, 4].

In February 2012 parliament approved the end of the project. It was the tenth year, with a total cost estimated at 567 million kroner. In March, Bornholm **went back to the old system** [@rigsrevisionen2013, p. 1, 4].

The audit report is harsh on how the project was run. And it approves of how the decision to stop was reached: a committee with an outside chair, financial and technical data and data on supplier risk, and the uncertainty written down. The committee recognised that response times were not well documented, and said so [@rigsrevisionen2013, p. 2, 3].

Three things to keep.

- **The pilot on one island saved the rest.** Twelve bad months in one district, and none in the others.
- **The old one was still there.** Going back was possible only because nobody had switched it off. The lesson [aula:dualrun] shows the price of keeping that door, and here is what it buys.
- **Staying did not solve the original reason.** According to the audit, the police had set out to replace the old system because it would not meet future needs, and that need remained standing. "We went back" is an answer for today.

::: limite What is not known
We read the English extract of the report. It does not say what it cost to keep the old system afterwards, nor what replaced it. "It was the best decision" is this lesson's reading, supported by the audit's approval of the way it was decided, and not by a comparison with what would have happened had the project gone on.
:::

## When the best decision was to switch off something that worked
In 2015 the British government created a platform of its own to host public services. Seven years later it served more than 60 organisations, with 172 services, had been up 99.95% of the time and had suffered a single major incident. In July 2022 its leaders announced that they would **switch it off** within 18 months [@gds2022].

The reason was not a defect. The market had improved, departments had learned to use the cloud on their own and growth had stopped. The platform reached a point where it either got a large refurbishment or came to an end. In the comments on the page itself, people who used it expressed regret and asked for the figures on the decline [@gds2022].

The case breaks two intuitions. An application can have excellent technical health and no future. And "retire" can be the answer for a **young** system, seven years old, well made and well liked. The question on the first line, "does anyone use it?", would have said yes. The one that decided was another: "if it did not exist, would we build it today?".

The cost changed hands, and the announcement neither hides it nor works it out. Each of the 60 organisations had to find another home for its services.

## When staying was the best decision, and how to recognise it
Cases of successful staying are hardly ever published. Nobody writes "we did nothing, and it worked". Three documents help to see when staying was a choice.

The three Turkish banks studied by H. Emre Hayretci used **several** paths at the same time. Bank A had retaining, with small adjustments, as its main strategy, and redesigned only what left the central computer. Bank C was rewriting almost everything, and even it kept the path of retaining for applications of low criticality and few transactions [@hayretci2021, p. 28, 38]. The one that most wanted to change also chose what not to change.

Microsoft, which gains when you move, describes the case for retaining like this: the application is stable, meets the business need, nothing in the near term calls for a move and the return is low [@microsoftcaf2026]. It is a good list. Turned into questions, with two added by this lesson:

1. Does it serve today's users well?
2. Does anyone expect its rules to change in the next two years?
3. Do parts, support and contract last until the next review?
4. Can at least two people work on it?
5. Do we know what it costs a year, and has that number stopped rising?

Five good answers make "retain" the best decision in the meeting, and it deserves the same record as a building project: owner, date and reason. One bad answer on the third or fourth turns staying into a countdown.

## When the single answer changed its outfit twice
Strobl followed a European ministry with more than 5 million lines of program on a central computer. The story goes through two single answers before reaching a mixture.

**First: rebuild everything.** The renewal programme began with the basic pieces that everyone would use. It consumed resources, and little that was visible reached the users. The forecast for the rest was more than a decade [@strobl2019, p. 46].

**Second: translate everything.** In a hurry to cut cost, management turned round and opened a tender for a company to convert the entire code, in under three years. During the bidding serious doubts arose about feasibility and risk, and few bidders came forward [@strobl2019, p. 46].

**Third: separate.** The proposal the author describes gives three paths to the same application. Most of the code is recompiled on common servers. What is in assembly language, the batch control and the printing go to a central computer **shared** with other agencies. And the parts are rebuilt little by little, with users close by [@strobl2019, p. 49, 50].

There is a rare and useful idea in it. Old calculations that have to be kept for up to ten years, and that almost never change, are **not** migrated. The new system calls the old one when it needs them, and they disappear when the term ends [@strobl2019, p. 50]. It is "retain" with a built-in expiry date, and it spares the proof of equality exactly where that would yield nothing.

The pages we read describe the plan and the alternative scenarios, and not a measured result.

## When the sum said go and the people said think
Ali Khajeh-Hosseini, David Greenwood and Ian Sommerville studied, in 2010, the move of a system from the oil and gas industry to the cloud. The infrastructure would cost 37% less over five years. About 21% of support calls would disappear. In a table with two criteria, the decision would be made.

They then did what the lists of Rs do not ask for: they asked managers, support staff and sales staff how each one's work would change. They listed 12 benefits and 18 risks. Among the largest risks were worse customer care, dependence on third parties and the loss of the interesting part of the work [@khajeh2010, p. 1, 5].

The text does not conclude that the company should stay. It warns against optimising one part at the expense of the whole. The study is small, with six interviews in a company of 30 people, and the technology has aged. The method is still good and fits in an afternoon. For each path, ask: *what changes in the day of those who operate, those who deal with the public and those who use it?*

## The list also serves whoever wrote it
No supplier we read is lying. Each arranges the shelf from its own side.

| What the list does | Effect on the reader |
|---|---|
| Gives four or five names for going and one for staying | Going seems to have shades, and staying seems a failure to decide |
| Describes the complex path as not recommended in large moves [@awsestrategias2026] | You reach the destination sooner, and the refurbishment comes later, once there |
| Adds a path when a product is born [@allen2021] | The catalogue grows although the problem has not changed |
| Calls staying "for now" [@orban2016] | The decision to stay is born provisional |

The advice against rebuilding during a large move is good engineering, for the reasons the first pass gave. It is also convenient for whoever sells the hosting. Both things are true, and it is right to say both.

Four paths this lesson found in documents are missing from the lists. **Coexisting**, by putting a layer in front. **Consolidating** two applications that do the same; a University of São Paulo monograph notes that this destination appears in one author and vanishes in others, and that each organisation therefore has to define its own terms [@quelhas2016, p. 54]. **Splitting**, by giving different paths to the parts. And **stopping the project under way**, which Denmark used.

## Those who refused the extremes also made a single rule
Serpro, with about 400 solutions on its central computer, states that it does not work with a plain change of location or with total replacement [@serpro2026]. The reasons are sensible: one changes little, the other risks too much.

Notice what that is. It is a rule for the entire portfolio. It works well as a **default path**. It becomes a single answer if there is no door for the exception: an isolated application, with a product on sale and common rules, may deserve exactly the replacement. The same news item shows the antidote. The plan provides for **decommissioning** the systems of least impact, and the company says it could only draw it up after its inventory had matured, with each system's technology, size, dependencies and cost [@serpro2026]. The label came after opening the box.

## What is left for those who were not in the room
A classification hands out inconvenience. The path "buy a product" transfers the effort of adapting to those who use it. "Retain" leaves those who operate it with the old tool. "Retire" takes something from those who used it a little, and those who use a thing a little tend to have a small voice.

Those who classify are rarely those who pay that price. A small measure corrects much of it: beside each label, write **who will have more work because of it**, with the name of a person or a group, and tell them before publishing the list. If the answer is "nobody", someone has not been asked yet.

# agora
## The classification sheet, filled in
One row per application fits in a spreadsheet. The sheet below is the long version, for those with more than one "yes". The data come from the fictional case.

| Field | Enrolment |
|---|---|
| Today's label | Move with adjustments |
| What changes, what stays | The database service changes. Screens, rules and integrations stay |
| Fact that decided | A common database, known by two people on the team |
| What we do not know yet | How many school office routines read the database directly |
| Who finds out, by when | Keila, in two weeks, from the connection logs |
| Does the method decide alone? | No. With equal weights, it ties with moving as is |
| Who will have more work | The school offices, in the week of the switch |
| Owner | Nair |
| Expires on | Six months, or the end of the lease |
| What would change it | More than ten routines reading the database directly |

Two rows do almost all the work: "what we do not know yet" and "what would change it". Without them, the sheet is a rubber stamp.

## The one-page glossary, ready to adapt
Copy it, swap the names for those of your organisation and attach it to the contract. The middle column is the one that prevents quarrels.

| Path | What does **not** change | What has to be proved |
|---|---|---|
| Retire | The data the law says to keep | That nobody loses a function |
| Retain | Everything | That parts, contract and people last until the date |
| Coexist, with a layer in front | The old system | That the layer shows the same as it does |
| Move as is | Code, database, screens | That response time is still good |
| Relocate as a block | The set of servers | That the links with what stayed still work |
| Move with adjustments | Code and screens | That the new database service answers the same |
| Buy a product | The purpose of the work | That the house's exceptions fit the product |
| Refurbish the code | Architecture, database, integrations | That the rules gave the same result |
| Redesign | The business rules | Rules, time and operation |
| Rebuild | The need | Everything |
| Consolidate into another | The function, for both audiences | That both audiences fit |
| Stop the project under way | The current system | That it can cope, and until when |

There are twelve rows, and you probably use five. Delete the others. A short list that everyone understands in the same way is worth more than a complete one.

## A morning to classify thirty applications
It works with four to six people: those who operate, those who deal with the public, those who pay and those who know the data.

1. **Before, without a meeting.** For each application, answer yes, no or do not know to the four questions. One person writes the draft.
2. **First half hour: those with zero or one "yes".** Read them aloud. Anyone who disagrees raises a hand. Order does not matter for them, so there is no discussion of method.
3. **An hour and a half: those with two or more.** Five minutes each. Say which paths compete and what fact would settle it.
4. **Half an hour: the "do not know" ones.** Each gets an owner and a date. If they exceed a third, stop: what is missing is an inventory, not a classification.
5. **Half an hour: obligations.** Someone from legal or from the archive looks at the list of those that are going to end.
6. **Last half hour: sum and exceptions.** Add up weeks and people. Count how many applications fell into each path. If one column has more than eight in every ten, go back to the list and look for three that do not fit.

The timing is this lesson's suggestion, not the result of a study.

## A conversation with someone who already knows the answer
**Valdir:** "The consultant said that the market standard is to take everything as is and optimise later."

**Sônia:** "For most of it, I agree. May I show you the three where that goes wrong?"

**Valdir:** "You may, quickly."

**Sônia:** "The turnstile does not work far from the gate. Nobody has opened the school reports since 2024, and taking them costs ten weeks. And payroll has a product on sale. That is three out of four."

**Valdir:** "So the standard is wrong?"

**Sônia:** "It is a good start for those who have not looked. We looked."

The last sentence serves for almost any conversation about a market standard.

## Exercises
::: exercicio 1. Translate the contract
A contract provides for the "refactor of 12 applications in 9 months". One team learned from Microsoft's material; the other, from AWS's. What does each understand? Write the clause that prevents the quarrel.
:::

::: solucao
By Microsoft's material, refactor changes the code and keeps the architecture. By AWS's, it includes redesigning. In nine months, the first reading may fit; the second hardly will.

A possible clause: "In this contract, *to refactor* means to alter the code without changing the division into components, the database or the integrations. Any change to those three items is a separate service, with its own price."
:::

::: exercicio 2. Who depends on the order?
Five applications answer "yes" like this: A, to unused; B, to unused and product; C, to none; D, to tied and common database; E, to product. Which change path depending on the order? What happens to C?
:::

::: solucao
B and D, which have two "yes" answers. A and E have only one and get the same path in any order. C gets none: it goes back to a person, in every order. That is desirable, because it shows that the questions did not cover the case.
:::

::: exercicio 3. The library's threshold
For the library, retaining scores 10, 2 and 9 on deadline, gain and safety. The product scores 7, 7 and 6. The weights add up to 1. Show that retaining wins if, and only if, the weight of gain is below 3/8.
:::

::: solucao
Let $a$, $b$ and $c$ be the weights of deadline, gain and safety. The difference between retaining and the product is
$$ (10-7)a + (2-7)b + (9-6)c = 3a - 5b + 3c $$
Since $a + c = 1 - b$, this equals $3(1-b) - 5b = 3 - 8b$. It is positive exactly when $b < 3/8$.

The result says something useful: the discussion between deadline and safety is **irrelevant** for this application. All that matters is whether gain is worth more or less than 37.5% of the total. One question settles the meeting.
:::

::: exercicio 4. The score that hides
In the old British method, a system has a score of 6 on one likelihood criterion and 1 on the other six. What is the lowest combined impact, from 1 to 5, that would make it red? What does that say about the method?
:::

::: solucao
The combined likelihood is the average between $12/7 \approx 1.714$ and $6$, that is, $3.857$. For the product to reach 16, the impact has to be at least $16/3.857 \approx 4.15$.

The combined impact is the average between the mean and the maximum. With a maximum of 5, the mean of the six criteria has to be at least $3.30$. In other words: a system that already has nobody who understands it turns red only if it does damage on **almost all** the types of impact at the same time. The method assumes that problems offset one another. A lack of people is not offset by good hardware.
:::

::: exercicio 5. Prove it
Suppose a list of $k$ questions in which each application answers "yes" to at most $m$ of them. Show that, across all orders, an application can receive at most $m$ different paths, and that this number is reached.
:::

::: solucao
The path received is always that of a question answered "yes". If the application has $j \le m$ "yes" answers, there are at most $j$ possible paths, hence at most $m$.

The number $j$ is reached: for each question with a "yes", take an order that puts it first. It decides, and the path is its own. Doing this for the $j$ questions, $j$ paths appear, if they are distinct. With $j = m$, the limit is attained. ∎

In a portfolio of $n$ applications, the number of **plans** is bounded by the product of each one's $j$, and also by the number of orders, $k!$. In the school network's case, the product is $2 \cdot 1 \cdot 2 \cdot 1 = 4$, and all four plans appear.
:::

::: exercicio 6. Read the study
"Research with 275 companies shows that moving as is saves 40%." List three questions that bring down or hold up the sentence, and the answer this lesson gave to each.
:::

::: solucao
**Where did the cases come from?** From success stories published by the providers. Those who lost money are not there.

**Was the cost measured in all of them?** No. Missing values were estimated by a model.

**Did the other paths save less?** Hardly: 38% and 42%. If three such different paths give the same number, it is likely that the number describes the selection of the cases.

The correct sentence would be: "in success stories chosen by the providers, the published saving is around 40%, whichever path was taken".
:::

## A qualifying case: the nine applications of Hospital Boa Vista
::: exercicio 7. Classify, add up and defend
Hospital Boa Vista, which is fictional, has to empty a server room within 60 weeks, because of building work. One team does the work in sequence. The weeks per path are: retire 2, retain in a new room 6, move as is 4, move with adjustments 9, buy a product 14, rebuild 30.

| Application | What is known |
|---|---|
| Patient records | In constant use. The contract forbids changing version for 2 years |
| Imaging reports | Connected to three devices. The manufacturer guarantees it only on site |
| Appointments | Made in-house, 12 years ago. There is a product. The medical team likes the current one |
| Pharmacy | Common database. One person knows it, and is on leave |
| Payroll | There is a product. The collective agreement has 14 rules of its own |
| Blood donation | Use of 2%. Last accessed 5 months ago |
| Patient portal | Rebuilt last year |
| 2011 statistics | Unused for 3 years. Holds data from research with patients |
| Integrator | Nobody knows for sure what goes through it |

Management wants to "take everything as is, which is quicker". Classify, add up the weeks, say what cannot be decided today and write the opening sentence for management.
:::

::: solucao A defensible answer, with comments
**First, what cannot be decided today.** The integrator. Without knowing what goes through it, any label on the other eight is provisional. Two weeks of logging before anything else. And blood donation: 2% of use and five months of silence do not say that it can end. Campaigns are seasonal, and the subject is somebody's life. Ask those who look after the blood bank.

**Today's classification.**

| Application | Path | Weeks | Why |
|---|---|---|---|
| Patient records | Move as is | 4 | The contract forbids changing version; check whether it allows changing location |
| Imaging | Retain, new room | 6 | Tied to a device |
| Appointments | Move as is | 4 | The product exists, and switching during building work joins two inconveniences |
| Pharmacy | Move as is | 4 | Adjusting needs someone who knows it, and that person is on leave |
| Payroll | Move as is | 4 | 14 rules of its own: "there is a product" has not been answered yet |
| Donation | Move as is | 4 | Inexpensive, while you ask |
| Portal | Move as is | 4 | Recently refurbished |
| Statistics | Retire, with an archive | 2 | Hear the ethics committee and those in charge of data protection first |
| Integrator | Move as is, last | 4 + 2 | The two weeks are for logging |

**Total:** 4 + 6 + 4 + 4 + 4 + 4 + 4 + 2 + 6 = 38 weeks. That leaves 22.

**Notice the irony.** The result is almost what management asked for. The difference is in the two exceptions, in the study of the integrator and in the written reason on each row. Refusing the single answer does not mean that the labels have to be varied. It means that each one was earned.

**The opening sentence.** "We are going to take almost everything as is, as management suggested. Two are not going, one we do not understand yet, and these five lines say what happens if we get that one wrong."

**Another defensible answer** uses the slack to switch appointments to a product, adding 10 weeks. The total goes to 48, and 12 are left. It has to show that the medical team accepts the product's way of working, and that the switch does not fall in the same week as the change of room.

**How to mark it** (10 points): treats the integrator as a doubt and not as a label (2); does not retire donation because of its usage (2); adds up correctly and states the slack (2); recognises that "there is a product" does not settle payroll (1); looks after the research data before retiring (1); rebuilds nothing during the building work, or justifies it (1); says who will have more work (1).
:::

## A small and workable piece of research
**Question.** Do different people give the same label to the same application?

**Method.** Describe ten applications in half a page each, with the facts a real team would have. Give them to twelve people who work in architecture or operations, separately. Half receive a supplier's list; the other half, a list written by the organisation itself, with what changes and what stays on each path.

**Measure.** The agreement within each group, with an index for several raters, such as Krippendorff's alpha. Note also how many times someone wrote "information missing".

**What to expect.** If the definition matters, the second group agrees more. If the doubt is about the facts, both disagree equally, and the remedy is an inventory.

**Threats.** Written descriptions are cleaner than real systems. Twelve people let you see a large effect, not a small one. Publish the descriptions, so that another team can repeat it.

## For Monday
1. Take the list of paths your organisation uses and write what does **not change** on each.
2. Count each application's "yes" answers. Mark those with two or more.
3. Look for "retain" labels without a date and give each of them one.
4. Ask about a healthy application: if it did not exist, would we build it today?
5. Publish the list of the idle ones. Showing it already solves a part.

# lembrar
## What is firm, what is a sign and what is opinion
| Statement | Strength | Where it comes from |
|---|---|---|
| The 2011 list had neither switching off nor staying; the 2016 one brought both | Firm | The original texts |
| "Refactor" means different things | Firm | The four sets of documentation, read on 29 December 2026 |
| The order of the questions can change the plan | Proved | This lesson's demonstration |
| Savings do not depend on the path | Not known | Success stories chosen by those who sell |
| Measuring and showing reduces idle servers | Sign | One group, with data from a supplier |
| Writing down who will have more work improves the decision | This lesson's opinion | Reasoning from the cases |

## A live debate: classify first, or find out on the way?
::: debate Is it worth labelling the entire portfolio?
**In favour of labelling first.** What gets retired at the start uses up neither assessment nor moving. Microsoft uses this argument to put triage in first place [@microsoftcaf2026]. The inventory stays for good, and it was the inventory that allowed Serpro to draw up a plan [@serpro2026].

**Against.** Google's team tells of customers who spend countless hours classifying from the top down, while the real path ends up decided by the house's policies and capabilities [@mcwilliam2021]. Labels go out of date before they are used.

**What separates the two sides** is the cost of getting the label wrong. If changing it later is cheap, label roughly and correct on the way. If it turns into a contract, a dismissal or building work, spend first. Ransom and colleagues already proposed this in 1998: begin with a quick assessment and go deeper only where the error weighs [@ransom1998].
:::

## Open problems, and how to investigate them
::: aberto Does the chosen path explain the result?
**Why it is open.** The largest set of cases we found has only successes [@shutko2025, p. 25]. The review by Jamshidi and colleagues, from 2013, already saw a field short of maturity [@jamshidi2013].
**Method.** Follow an entire portfolio, failures included, for three years: first label, last label, cost before and after.
**Threat.** Applications are not assigned to paths at random. The hardest are rebuilt, and a raw comparison would blame the path.
:::

::: aberto How many labels change between triage and the end?
**Why it is open.** All the guides say the choice is provisional. We did not find, in this search, anyone who measured by how much.
**Method.** Keep the first day's list and compare it with the last day's, in three organisations.
**Threat.** Old lists tend to be overwritten. Ask for a copy before starting.
:::

::: aberto Does the veto work better than the score?
**Why it is open.** The United Kingdom changed method in August 2026, and there is no assessment yet [@govukdefinicao2026].
**Method.** Apply both to the same portfolio and see, two years later, which systems failed.
**Threat.** Those that get onto the list receive money and fail less because of it.
:::

## What would make this lesson change its advice
A study with failures included, showing that one path saves more than another in similar applications, would justify a stronger default. A provider that published the migrations that were not worth it would earn more credit on this page than any new list. And a tool that answered by itself "who uses it, and when" would shorten the classification morning to an hour.

## If you keep four sentences
- The list came from someone who wanted you to go; write your own, with "stay" and "switch off" in the same size.
- Count the "yes" answers: only those with two depend on the method.
- Obligation goes in order, preference goes on the scales.
- A label with no doubt written on it is a rubber stamp.
