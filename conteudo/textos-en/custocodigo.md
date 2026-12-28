# ideia
## A rule decided before knowing the case
The first pass showed a check that reads a plan and answers. There is an old name for the choice it represents, and it comes from law.

The economist and jurist Louis Kaplow separated two ways of giving content to a command. In a **rule**, the content is decided before people act: "no driving above 90 kilometres an hour". In a **standard**, it is decided afterwards, by whoever judges: "no driving at an excessive speed" [@kaplow1992, p. 559-560]. The difference between them, for him, lies in *when* the work of defining is done, and not in being strict or lenient.

"A resource over 1,000 a month calls for a conversation" is a rule. "Use resources responsibly" is a standard. The cost moves. With the rule, someone spends time once, to write it well. With the standard, time is spent on each case, to interpret it. The first practical consequence follows: **frequency decides**. For situations that repeat in the same way, a rule pays. For the rare case, with circumstances of its own, a standard is usually better [@kaplow1992, p. 563].

::: definicao A cost rule in code, in this lesson
A function that is written, stored and versioned like software, takes the **description** of an infrastructure change and returns one of three answers: it passes, it does not pass or it needs a person. It answers **before** the resource exists, in the same way for everyone, and says why.
:::

Three parts of that definition will be defended along the lesson. The word *description* warns that the rule reads a text, and not the future. The *three* answers, instead of two, avoid the mistake of the zero price. And the *why* separates a rule that teaches from one that annoys.

## How often a rule has to be used to pay for itself
Kaplow's idea fits in a sum. Writing, testing and maintaining the rule costs $F$. Each case handled by it costs $r$. Each case handled by conversation costs $s$. With $n$ cases, the rule wins when

$$ F + n\,r \le n\,s \quad\Longleftrightarrow\quad n \ge \frac{F}{s - r} $$

With made-up numbers: the rule costs 2,000 to be born, a case costs 2 by rule and 60 by conversation. The turning point is $2{,}000/58$, or 35 cases. A company with ten changes a month gets there in three and a half months. One with a single change a month takes almost three years, and by then the rule has aged.

The sum answers a question that is hardly ever asked: *should we automate this?* For "every resource needs an owner", which applies to every plan, yes. For "moving the main database to another region", which happens once, call the people.

## Every short rule is wrong in both directions
A rule that fits on one line treats alike things that are not alike. Kaplow gives an example with chemicals: a law that charges everyone the same discourages the harmless ones and does too little to discourage the dangerous ones [@kaplow1992, p. 591]. "Over 1,000" does that. It blocks the training job that pays for itself in three weeks and lets through the resource at 900 that nobody uses.

The natural reaction is to add conditions: except for data, except at month end, except if the team is new. The author reminds us of the price. Detail improves behaviour only if people know it when they act. If nobody understands the complicated rule, you pay for it and gain nothing, and the simple one was better [@kaplow1992, p. 592].

A test for your team: ask three people who publish every week to say, without looking it up, what the rule blocks. If they get it wrong, the next condition you add will make the result worse.

## Preventing before, correcting after
The lesson [aula:operarcusto] deals with what to do about spending that is already running. Here the action comes first. When does each pay?

| | Before creating | After creating |
|---|---|---|
| what is known | the kind, the quantity, the declared owner | the real usage and spending |
| what a mistake costs | the time to rewrite a text | the days until someone sees it, plus the repair |
| who is affected by the rule | everyone, including those who are right | whoever strayed |
| what escapes | whatever depends on usage | whatever cannot be undone |

The third row is the one least remembered. A later check bothers those who made a mistake. An earlier rule stands in front of **everybody**, and most had no problem at all. Its price is paid by the innocent, in waiting and irritation. That is why it has to be fast and has to be wrong rarely.

Steven Shavell asked the same question about safety: when should a standard be set beforehand, and when should people be left to answer for the harm afterwards? He pointed to four things that decide: who knows the risk better, whether whoever causes the harm is able to pay for it, whether there is a chance that nobody will be held to account, and how much each path costs to run [@shavell1984]. We have read the abstract of the paper.

Put the cloud through that filter, in this lesson's reading. On the reason for a machine, Túlio knows more than Wanda: a point for afterwards. On the chance that nobody will be held to account, the resource with no owner is the perfect case: a point for before. A small team that produces a bill of 50 thousand has no way to make up for the mistake: a point for before. The owner rule and the value rule are born of different reasons, and so they deserve different strengths.

Put the rows together and a criterion appears. Block beforehand what is expensive by the day, hard to undo and visible in the text. Leave for later what only usage reveals. The blank owner is the clearest case of the first group: it takes ten seconds to correct in the plan and, on the bill, it means finding out who has left the company.

## Which language the rule is written in, and what that guarantees
The practice is called **policy as code**: the rule leaves the middle of the programs and lives in files of its own, in a language made for the purpose [@cutler2024, p. 2]. The gains are those of any software: history, review, tests and the same answer for the same input.

Not every language guarantees the same. Cedar, created at AWS to decide access, was designed with two properties that make a good shopping list. The first: nothing is allowed by default. The second: the order in which the rules are read does not change the decision. The properties were proved with a proof assistant [@cutler2024, p. 2-3]. The paper comes from those who made the language, and the proof is public.

For cost, translate it like this. **What does the rule do with what it does not recognise?** If the answer is "lets it through", you have a hole, and "Line by line" shows how it appears without anyone writing anything wrong. **Do two rules in a different order give the same result?** If not, nobody can predict the answer by reading one of them.

## Three strengths, and the one left to choose
The same rule can act with different strengths. The documentation of Sentinel, from HashiCorp, distinguishes three levels: **advisory**, in which the failure is recorded and the change goes ahead; **soft mandatory**, in which someone authorised can override it, and that is recorded; and **hard mandatory**, in which only removing the rule lets the change through [@sentinel2026]. On Azure, the equivalent distinction is between the effects *audit*, which records, and *deny*, which refuses [@azurepol2026]. The pages were read on 28 December 2026.

Notice one design choice in Sentinel: the strength stays **outside** the text of the rule [@sentinel2026]. The same "over 1,000" can warn in test and block in production. That lets you launch a rule as a warning and harden it later, without rewriting anything.

Cashew Tree uses the second strength for value and the third for the owner. It makes sense: there is a legitimate reason for an expensive machine, and there is no legitimate reason for a resource that belongs to nobody.

## Neighbours it gets confused with
**Budget limit.** It acts on money already spent, with a delay of a day or more. It is in [aula:operarcusto].

**Supplier quota.** A ceiling on quantity applied on the spot by the service. It knows no owner and no reason. It is the net under the rule.

**Change approval.** A person reads each case. "Break it on purpose" brings what has been measured about that.

**Exceptions and decision limits.** Who may accept a risk, for how long and with what record is the subject of [aula:apetite] and [aula:alcada]. Here the exception appears as part of the rule.

**Repairing the template.** If the template that everyone copies is born with the right kind and an owner field, there is less to block. It is the cheapest relative of the rule, and it returns in "Line by line".

# imagine
## What the tunnel bar gets right
It is passive, cheap and the same for everyone. It stands before the point of no return. And the answer is immediate: the knock comes while the driver is still driving, with the route in mind and a turning on the left.

## What it hides
**The bar measures only one thing.** Height. A lorry that is low and too heavy passes under it and cracks the bridge further on. The cost rule measures the list price, and lets through the cheap resource that will move data all month long.

**The load can be split.** Whoever wants to carry five metres of height makes two trips at two and a half. The bar never sees the sum. It happens with infrastructure requests and, as we shall see, with government purchases.

**The old road is still there.** If there is a detour with no bar, tall lorries take it. The bar seems to work perfectly, because nothing hits it.

**The ambulance is tall too.** A bar does not recognise urgency. If the only way through is to knock it down, someone knocks it down at the worst moment, and it is not put back.

**Nobody asks who chose the height.** It was measured when the tunnel opened. Since then the road has been resurfaced twice, and the gap has shrunk by ten centimetres.

Each of these five points becomes a section further on.

# preveja
## The rule catches what can be seen in the text
The sheet asked how many resources pass. Ask a harder question: what kind of waste can a rule find when all it does is read text?

A master's thesis at the University of Groningen tested that. The author analysed 567 changes to infrastructure files in 414 open projects, found three good cost habits and seven bad ones, and wrote automatic rules for four of them [@bolhuis2024, p. 14, 21, 45]. Then he measured how often they were right.

| What the rule looks for | Of every 100 alerts, right | Of every 100 cases, found |
|---|---|---|
| database table with too much fixed capacity | 82 to 100 | 93 to 100 |
| machine type from an old generation | 67 to 80 | 52 to 60 |
| storage with no disposal rule | 11 to 14 | 100 |

The ranges combine the two tools tested. The fourth rule, which looked for projects with no budget alert, existed in only one tool and was right in 32 of every 100 [@bolhuis2024, p. 39]. The author himself warns that the second column is pessimistic: a real defect that nobody had corrected counted as a mistake, and several were legitimate finds [@bolhuis2024, p. 40, 46].

The table goes against the intuition that a rule is good or bad as a block. The first row can block. The third, right once in every seven to nine alerts, can only suggest. **The strength of a rule follows how often it is right**, and that is decided rule by rule.

## The largest waste is almost invisible in the text
Another study, from Polytechnique Montréal, defined seven signs of waste in infrastructure files and asked 19 practitioners whether each was bad practice. Reserving too much won almost unanimously, at 94.7%. Then it searched for the signs in more than 26 thousand open files. The champion of opinions appeared in 0.01% of them [@kosbar2025, p. 1, 10-11].

Are the people wrong? It is more likely that the text does not say. A file shows that the machine has 16 cores. It does not show that it uses two. "Too much" is a relation between what was asked for and what is used, and only half of it is written down.

That is the boundary of this lesson. The rule at the plan catches the resource with no owner, the forbidden kind, the old generation, the high sum. Oversizing needs measured usage, which is the subject of [aula:otimizar].

## Five predictions that tend to fail
**"It will block the irresponsible."** Whoever hits the rule most is whoever publishes most. Usually, that is whoever works most with infrastructure.

**"The price in the plan is what we will pay."** The plan estimates what has a price per hour. What depends on usage is left out. HashiCorp's cost estimate shows a list of **unestimated** resources next to the total, and warns that the price of some is unpredictable [@hcpcusto2026]. Read that list before you read the total.

**"If nothing was blocked, all is well."** Perhaps all is well. Perhaps nobody is using the road with the bar.

**"A limit per resource controls spending."** Twelve changes of 190 a month all stay below 200. Added up, they are 2,280 more a month. None asked for a conversation.

**"The exception is a rare case."** It is a measure of the quality of the rule. When more than half of the blocks end in an exception, the rule is asking the wrong question.

# rodar
## Why two minutes change everything
The scene began with an answer in two minutes. It sounds like a detail of speed. There is an account that suggests it is the heart of the matter.

A team at Facebook had a tool that found defects in software. At first it ran at night, over the whole code, and produced a list. The team chose 20 to 30 defects, handed them to the best placed people and waited. Almost nobody corrected anything. Then they changed one thing: the tool began to comment at review time, on the change that person was making. The share of defects corrected went from close to zero to over 70% [@distefano2019, p. 1, 3].

The analysis was the same. So was the rate of mistakes. What changed was the **moment** and the **recipient**. The people themselves gave two explanations: nobody had to drop what they were doing to recall an old problem, and the alert reached whoever had caused it a moment before [@distefano2019, p. 3].

It is an account by those who built the tool, with no comparison group, and it is about defects, and not cost. The leap is too large to ignore even so. For Cashew Tree, it changes the priority: a perfect monthly list of expensive resources is probably worth less than a modest rule at the plan.

Google reached the same place by another road. First it tried a dashboard with the defects found every night, and hardly anyone opened it. Then it organised a week of collective effort, with hundreds of people. They went through 3,954 warnings and corrected 16% of them [@sadowski2018, p. 61]. Only when the analysis moved into the compiler and into review did it become a habit.

Anyone who has held a "cost clean-up week" will recognise the scene. It yields a good photograph and a handful of machines switched off, and three months later the list is the same length.

### Five places for the same rule
If the moment matters so much, it is worth listing the possible moments.

| Where the rule runs | Is the person still thinking about it? | What the rule knows | Strength that suits it |
|---|---|---|---|
| in the editor, while writing | yes, this very second | only the open file | suggestion |
| on their machine, before sending | yes | the whole project | suggestion, with no audience |
| at the review of the plan | yes, and so is the reviewer | the plan, with the difference | warning or block |
| at the supplier's door | perhaps | one resource at a time | refusal of what has no defence |
| later, at night | no | everything that exists | alert to the owner |

Speed decides whether the first two places are possible. In the Groningen thesis, one tool took less than half a second on average to examine a project, and the other about thirty [@bolhuis2024, p. 42]. With half a second, you can answer while the person types. With thirty, they have already moved to another window.

The same rule can run in more than one place. The public refusal at review becomes rare when the discreet suggestion came first.

### A reason that does not hold up so well
The early rule is often justified with another sentence: "the later you find a problem, the more it costs to fix". It has been repeated since the 1970s. One study looked for the effect in 171 software projects, from 2006 to 2014, and did not find it: resolving later did not consistently take more effort [@menzies2016, p. 1]. The projects all followed the same disciplined method, and the authors discuss that limit [@menzies2016, p. 3].

This lesson's argument does not need that sentence. Switching off a machine in March takes the same work as in January. What makes it dearer is the **rent paid in between**. A defect sitting in a program may cost nothing while nobody trips over it. A forgotten resource costs every day.

## Three answers, worked out
Túlio, Noel and Íris send a plan with something new in it: the `huge` machine, with no price in the table. The program below does Cashew Tree's sum with two strategies. The naive one uses zero when the price is missing. The careful one works with the lowest and the highest possible cost. Run it and change the numbers.

```python rodar
INF = float("inf")
LIMIT = 1000
prices = {"small": (50, 50), "medium": (100, 100), "giant": (2400, 2400), "database": (300, 1400)}
plan = [
    ("shop", "small", 4, "Íris"),
    ("training", "giant", 1, "Túlio"),
    ("test", "medium", 2, ""),
    ("search", "huge", 3, "Íris"),
    ("orders", "database", 1, "Noel"),
]


def naive(kind, n):
    price = prices.get(kind, (0, 0))[0]
    return "block" if price * n > LIMIT else "pass"


def careful(kind, n, owner):
    low, high = prices.get(kind, (0, INF))
    low, high = low * n, high * n
    if not owner:
        return "block: no owner"
    if low > LIMIT:
        return f"block: {low} > {LIMIT}"
    if high <= LIMIT:
        return "pass"
    return f"review: {low} to {high}"


print("request  naive  careful")
for name, kind, n, owner in plan:
    print(f"{name:8} {naive(kind, n):6}", careful(kind, n, owner).replace("inf", "?"))
```

The naive column approved the `huge` machine. The careful one knows that the cost lies between zero and "I do not know", and sends it for review. Compare it with the database, whose price depends on usage: between 300 and 1,400 a month. The limit of 1,000 falls inside the band, and the honest answer is a question about usage.

```svg alt="Four rows against a limit of 1,000. Shop is a point at 200, training a point at 2,400, search a dotted band with no end and orders a band from 300 to 1,400 that crosses the limit" legenda="Look at where each mark sits against the dashed line. A point or a whole band on the left passes, whole on the right is blocked, and one that crosses needs a person. Made-up values."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><path d="M184 40V276" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="184.0" y="28" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">limit 1,000</text><text x="14" y="71" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">shop</text><circle cx="114" cy="66" r="9" fill="#34d399"/><text x="131.6" y="71" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">pass</text><text x="14" y="127" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">training</text><circle cx="307" cy="122" r="9" fill="#fb8b8b"/><text x="289.2" y="127" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">block</text><text x="14" y="183" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">search</text><path d="M96 178H325" stroke="#facc15" stroke-width="9" stroke-linecap="round" stroke-dasharray="1 15"/><text x="228.0" y="166" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">review</text><text x="14" y="257" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">orders</text><path d="M122 252H219" stroke="#facc15" stroke-width="9" stroke-linecap="round"/><text x="228.0" y="240" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">review</text><rect x="92" y="190" width="262" height="22" fill="#0f1419"/><text x="96.0" y="206" font-size="15" text-anchor="start" fill="#a9b7c6">no price: from zero to unknown</text></svg>
```

Three answers look like a luxury. They are what separates "the rule approved it" from "the rule had no opinion". In a world of two answers, those two sentences have the same colour.

## The conversation the limit should open
The limit of 1,000 opened a five-minute conversation, and the machine gained an end date. Where does the 1,000 come from? Most teams pick a round number. You can do better with three estimates.

Let $w$ be the cost of stopping a person and asking for a conversation, waiting included. Let $s$ be the fraction of the cost that the conversation usually removes, on average, counting the times it removes nothing. Let $m$ be how many months the resource would live. A conversation about a request of $x$ a month yields $s\,x\,m$. It pays when

$$ x \ge \frac{w}{s\,m} $$

With made-up numbers: a simple request for approval costs 60, the conversation removes 5% on average, and the resource lives for six months. The limit is $60/(0.05 \times 6) = 200$. A block, which stops the work and involves more people, costs 300: the limit is 1,000. Those are Cashew Tree's two numbers.

The formula teaches more than the result. **If the waiting halves, the right limit halves.** A team that answers in an hour can ask more often without harming anyone. And the reverse: if the answer begins to take three days, the limit of 200 has become too low, even if no price has changed.

The most uncertain number is $s$. Measure it: of the last twenty conversations, in how many did the request change, and by how much?

## What a country learned by requiring authorisation
Medicine asks this question at scale. In the United States, health plans require **prior authorisation** for certain drugs: the doctor fills in a form and justifies the choice. It is a cost rule that acts beforehand.

One study took advantage of the fact that some poor and elderly people are assigned at random to plans with different rules. The requirement cut the use of the drug by 27%. Half of the people affected went to another, similar drug. The other half had none. Spending fell by about 100 dollars per person per year, and the paperwork cost about 10 [@brot2026, p. 1-3].

By the sum in money, ten to one, the rule works. Keep reading. The authors simulated the same requirement for **all** drugs. Then the paperwork would exceed the saving. The gain exists because the rule was placed where the price is high and the users are few [@brot2026, p. 3]. It is the formula of the limit, observed far from computing.

And there is what the sum does not show. Half went without a drug, and the authors cannot say what that did to their health: the margin of error includes both a serious worsening and an improvement [@brot2026, p. 33]. **A cost rule shows what it saved and does not show what it prevented.** At Cashew Tree, the equivalent is the experiment that Túlio gives up asking for. It appears in no report.

## The first week, seen by those who are blocked
Noel changed his attitude because the refusal came with a reason and a way out. Research on bureaucracy has words for that. Paul Adler and Bryan Borys distinguished **coercive** procedures, made to force compliance and to be foolproof, from **enabling** procedures, which help people master the task. The summary we use comes from a review of 2019, which lists four principles that separate one from the other [@bisbe2019, p. 12]. The two columns on the right are this lesson's reading.

| Principle | Coercive rule | Enabling rule |
|---|---|---|
| repair | "denied" | "denied: no owner; fill in `owner` on line 14" |
| internal transparency | the rule is a secret of the platform team | the text of the rule is one click away |
| global transparency | the person sees only the refusal | the person sees the team's spending and why the limit exists |
| flexibility | going around it is an offence | there is an exception with a reason, a date and an answer the same day |

The same check, the same limit, the same refusal. What changes is what the person can do next. The review adds a point that protects against self-deception: what decides whether a rule helps or oppresses is the experience of **those who work with it**, and not of whoever designed it [@bisbe2019, p. 12]. Ask Noel, and not Wanda.

# linhas
## Lines 1 and 2: three answers are the honest minimum
Rule 1 compares a cost with a limit. The cost of a plan is almost never a single number. It is a band: from the lowest possible value to the highest, given what is not yet known. With an unknown price, the band goes from zero to infinity. It is worth proving which is the best rule that can be written about bands.

::: teorema The three-answer rule is the best possible
Let the true cost be any number in the band $[a, b]$, and $L$ the limit. The rule "pass if $b \le L$; block if $a > L$; review otherwise" never approves what goes over the limit and never blocks what fits within it. And every rule with that guarantee reviews at least the same cases.
:::

::: demonstracao
**It is never wrong.** If $b \le L$, every cost in the band fits the limit, and approving is right. If $a > L$, every cost in the band goes over, and blocking is right.

**You cannot review less.** Suppose $a \le L < b$. The true cost may be $a$, which fits, or $b$, which does not. A rule that approves this plan is wrong when the cost is $b$. A rule that blocks it is wrong when the cost is $a$. One that is never wrong can only review.
:::

The proof has a consequence that changes the team's work. **The way to shorten the review queue is to narrow the band**, and not to loosen the rule. Knowing that the database will have at most 200 thousand reads a month cuts the top of the band and settles the case with no meeting.

Part of this can be automated. Researchers showed that the design of the infrastructure itself limits usage: if each incoming request produces at most three writes, a million requests produce at most three million. They turned those links into constraints and gave them to a program that solves them, on more than a thousand real files [@qiao2024, p. 1-3]. The limitation they record matters: there were no real usage estimates to compare with, because that data is a company secret [@qiao2024, p. 9].

The same band serves for estimation error. If your plans are usually wrong by up to 20% either way, a plan of 900 costs between 720 and 1,080. With a limit of 1,000, only what was estimated at 833 or less passes directly, and only what went over 1,250 is blocked directly. Between the two, the precision of the estimate does not support the certainty of the rule.

## How the zero-price hole appears on its own
The team in the lesson wrote "no price, use zero". Nobody needs to write that to fall into the same hole. Look at a rule in Rego, the language of the Open Policy Agent. The excerpt is for reading and is not run here.

```rego
package cost

import rego.v1

deny contains msg if {
    some r in input.resources
    data.prices[r.kind] * r.quantity > 1000
    msg := sprintf("%s goes over 1,000 a month", [r.name])
}

review contains msg if {
    some r in input.resources
    not data.prices[r.kind]
    msg := sprintf("%s: kind with no price in the table", [r.name])
}
```

Read only the first rule: "deny if price times quantity goes over 1,000". What happens with the `huge` machine, which is not in the table? The price does not exist. The documentation of the language explains that a value that does not exist is *undefined*, and that a comparison with something undefined is undefined too [@rego2026]. The condition is not false. It does not happen. The rule produces no refusal, and a system that approves when there are no refusals approves.

Nobody wrote "use zero". The silence of the language played the same part. That is why the second rule has to exist: it asks explicitly about what is missing.

The gap is not rare. The documentation on Terraform plans lists three things that may not be available at the moment of the check: values computed only on applying, blocks that depend on execution and the results of certain functions [@opaterraform2026]. For each field your rule reads, ask: *what if it comes empty?* Write a test with the empty field before you write the test with the right one.

## Line 3: the table is a dependency with an expiry date
"Prices per month: small 50, medium 100, giant 2,400." Every value rule carries a table, and the table ages in three ways. The supplier changes the price. The company negotiates a discount. New kinds appear.

The third is the worst, because the new kind is often the most wanted. The short part tells you to review a table more than 90 days old. Add a signal that does not depend on the calendar: **how many plans a week fell into "unknown price"**. If the number rises, the table is old today, whatever its age.

And the discount? A rule that uses the list price, in a company with a 30% discount, blocks too early. That may be good. The limit does not need to match the accounts. It needs to be **stable and explainable**. Choose the list price for the rule and the negotiated price for the report, and write down which is which.

## Line 4: the sum that a rule per resource does not see
"Twenty-one small ones would already go over 1,000." The remark in the short part hides a general problem. If the rule looks at one thing at a time, whoever wants to pass divides.

::: teorema Dividing beats any limit per request
Take a rule that approves every request costing up to $L$, with $L > 0$, looking at one request at a time. Any total $X$ passes, divided into $\lceil X/L \rceil$ requests. If the rule compares with $L$ the **sum** of the requests from the same group in the same window of time, dividing does not change the final decision.
:::

::: demonstracao
Divide $X$ into $\lceil X/L \rceil$ equal parts. Each costs at most $L$ and is approved.
With the sum, the accumulated total after the last request is $X$, whatever the division. If $X > L$, at some request the sum goes over $L$, and there the rule stops.
:::

```svg alt="Three scenes. One request of 2,400 crosses the limit line and is blocked. Three requests of 800 stay before the line and pass. The sum of the three crosses the line and opens a talk" legenda="The dashed line is the same limit of 1,000 in all three scenes. The money is equal in each; what changes is what the rule chooses to compare."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">one request of 2,400</text><text x="14" y="122" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">three requests of 800</text><text x="14" y="216" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">sum for the quarter: 2,400</text><rect x="14" y="40" width="283" height="36" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="344" y="64" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">block</text><rect x="14" y="134" width="94" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="14" y="152" width="94" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="14" y="170" width="94" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="344" y="164" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">pass</text><rect x="14" y="228" width="91" height="36" rx="6" fill="#3b3413" stroke="#facc15" stroke-width="3"/><rect x="108" y="228" width="91" height="36" rx="6" fill="#3b3413" stroke="#facc15" stroke-width="3"/><rect x="203" y="228" width="91" height="36" rx="6" fill="#3b3413" stroke="#facc15" stroke-width="3"/><text x="344" y="252" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">talk</text><path d="M132 36V82" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M132 130V188" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M132 224V270" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="5 4"/><text x="140.0" y="102" font-size="15" text-anchor="start" fill="#a9b7c6">limit 1,000</text></svg>
```

This is no suspicion of bad faith. Small requests are good engineering practice. It is the rule that confused "small change" with "small impact".

The Brazilian government has lived with the same problem for decades. Low-value purchases are exempt from competitive bidding. A study with data from 2013 to 2020 found about 17 times more purchases right below the limit than right above it, and some five times more than would be expected without the effect of the limit. The way to do it was to break up similar purchases [@fazio2023, p. 4, 14-15].

Law 14,133, of 2021, answers with the second half of the theorem. Paragraph 1 of article 75 orders the adding up of what the unit spent in the year and of what was spent on objects of the same nature [@lei14133]. The text was read on the website of the Chamber of Deputies on 28 December 2026. Translated: the window is the year, and the group is the unit and the line of business.

For Cashew Tree, the translation is one more line in the check: *how much has this team added up this quarter, with this change included?* The sum appears in the comment on every plan. Only above a certain value does it ask for a conversation. The twelve changes of 190 now have a twelfth that says: "with this one, that is 2,280 a month more since October".

## The difference has two signs, and one kind that deceives
A plan does more than create. The description that Terraform produces marks the action for each resource: create, update, delete, or delete and create again, in both possible orders [@tfjson2026]. A cost rule that adds up only what is born ignores three situations.

**Replacement.** Swapping one machine for another may keep the price and still leave both running for a few hours. For an ordinary machine, that is nothing. For a large database, with data to copy, it may last for days.

**The fall.** A plan that cuts 2,000 a month passes any limit and earns praise. It may be deleting the backup. A large reduction deserves the same question as a large increase: *what stops existing?* The cost rule is one of the few that see this, and it is almost never written to look down.

**The change of category.** A machine of 400 goes out, and a service charged by usage comes in. The plan shows −400. The true band runs from −400 to a value that depends on how much is used. The right answer is to review, and the green scoreboard says the opposite.

Cashew Tree added a line: a difference above 200 **up or down** asks for a look.

## Which currency is the limit in?
For companies outside the United States there is one more question. Some cloud services are priced in dollars, and the budget is in local currency. If the limit is 1,000 in your currency and the table is converted every day, a 10% rise in the exchange rate means that a request of 910 begins to be blocked. Nobody changed anything.

There are two honest choices. A limit in the currency of the table: the rule stays stable, and finance follows the exchange rate elsewhere. A limit in local currency with a **rate fixed for the quarter**: the rule talks to the budget and does not tremble every day. The third, the rate of the day, is what appears when nobody chooses. It produces refusals that the person cannot explain, and an unexplainable rule loses respect fast.

## Lines 5 and 6: the owner who is a name and the owner who answers
Rule 2 requires an owner. Noel wrote his own name in ten seconds. The rule checked that the field has text in it. It did not check that the person exists, agreed and still works there.

Harden it in steps, from the cheapest to the most expensive:

| Step | What is checked | What still escapes |
|---|---|---|
| field filled in | there is some text | "test", "to be defined", "me" |
| value from a list | the team exists on record | the team does not know |
| team, and not person | it survives holidays and resignations | a team that was dissolved |
| periodic confirmation | someone answers "it is ours" | almost nothing |

The third step is usually the best bargain. A person's name expires when that person changes area. The eleven tests of 200 in the story belonged to people who had already changed teams. They all had an owner on paper.

## How often a rule has to be right in order to block
"Wrong rarely" needs a number. Google has published its own, and it depends on the strength. At code review, where the warning is a suggestion, an analysis may have up to 10% of **effective false positives**. In the compiler, where a failure stops everyone's work, none: the analysis must never stop a correct program [@sadowski2018, p. 62].

The word *effective* holds the most useful idea in the paper. An effective false positive is a warning on which the person **did nothing**. If the rule was technically right and nobody understood it, it counts as a mistake. If it was wrong and the person improved something anyway, it does not [@sadowski2018, p. 59]. The judge is whoever receives it.

Each warning there has a "not useful" button. When the ratio of those clicks goes above 10%, the analysis is switched off until someone repairs it [@sadowski2018, p. 63]. The rule has an owner, and the owner can lose it.

Take the three numbers to cost:

- a rule that **blocks** goes in only if, over weeks of observation, it blocked nobody by mistake;
- a rule that **warns** may be wrong once in ten;
- a rule that goes beyond that is **switched off**, and not "kept to be on the safe side".

By that ruler, Cashew Tree's rule 2 is ready to block. Rule 1, which blocks legitimate requests by design, fits only because the exception is quick. And the rule about disposing of files, right once in seven to nine, should not even comment.

## The rule is software too, and has properties to test
Test examples check cases. There is one property that is always worth checking.

::: definicao Monotone rule
A cost rule is **monotone** if adding spending to a plan never improves the answer. In the order "pass, review, block", the larger plan gets an answer that is equal or more severe.
:::

You would expect every rule to be like that, and many are not. A limit on the *average* per machine stops blocking when cheap machines are added. An automatic discount such as "above ten resources, only warn" rewards whoever fattens the plan.

::: teorema Combining monotone rules keeps the property
If each rule in a set is monotone and the final answer is the most severe among them all, then the set is monotone, and the order in which the rules are read does not matter.
:::

::: demonstracao
Let $P$ be a plan and $P'$ the same plan with added spending. For each rule $i$, the answer $R_i(P')$ is at least as severe as $R_i(P)$. The maximum of a list does not fall when none of its items falls. So $\max_i R_i(P') \ge \max_i R_i(P)$. Nor does the maximum depend on the order of the items.
:::

The consequence is a test you write once: take real plans, add a resource at random and check that the answer did not become milder. It finds mistakes that nobody thought of looking for. And the theorem says what to avoid: exceptions written as "if X, then ignore the other rules" break the second assumption. A good exception is a record that changes **one** rule, for **one** resource, until **one** date.

## What a good refusal contains
Bring together what the lesson has shown in a single text. The message below is Cashew Tree's version.

| Piece | Text |
|---|---|
| what | `training` does not pass: 2,400 a month, limit of 1,000 |
| why | above that value, we talk first; one of these stayed on for the whole of last year |
| how to solve it alone | ten medium machines cost 1,000 and pass, if the work can be split |
| how to ask for an exception | reply with a reason and an end date; Wanda decides today |
| what the rule did not see | the cost of data transfer is not in the sum |

The last row is rare and worth a great deal. A rule that declares its own blind spot teaches the person to look at it, and keeps "it passed" from being read as "it is cheap".

## Changing the rule without opening a hole
Six months later, someone rewrites the rule to make it more readable. How do you know whether it still blocks the same things?

Tests with examples help and leave gaps. The full question is: *is there any plan that the old version blocked and the new one approves?* For the Cedar language, that has an automatic answer. The rules are translated into formulas of logic, and a program looks for a request on which the two versions disagree. If it finds one, it shows the counterexample. If not, they are equivalent, and the authors prove that the method is wrong in neither direction [@cutler2024, p. 6-7, 17].

You probably do not have that tool for cost. You can get close without it. Keep the plans of the last three months, with the answer each one received. Run the new version over all of them. Read **every** difference, one by one, and classify it: was it what we wanted to change, or is it a surprise? One surprise is enough to hold back publication.

The same exam works for changing the limit. Before going from 1,000 to 1,500, list the requests of the quarter that would now go straight through. If there are twelve, read all twelve. The discussion leaves the round number and turns to cases with names.

## What became dearer when the limit rose
Brazil ran this experiment at scale. In June 2018, the limit for small federal purchases went from 8,000 to 17,600 reais. The study already cited compared agencies that used to buy right above the new limit with the others. The most exposed began to buy more below the line and to pay more for the same product: 4% more for every ten points of exposure. When brand quality is taken into account, the effect falls to 2.6% and can no longer be told apart from chance [@fazio2023, p. 16-17].

Read both halves. Raising the limit changed the behaviour of those who were near it, and only of those. And part of what looked like waste was a preference for something better. For your own rule, this gives a plan for evaluation: compare the teams that lived near the limit with those that lived far from it, before and after. It tells you more than looking at the whole bill.

## The template blocks more than the bar
There is a way of needing the rule less. If the platform offers a template that is born with a small kind, a mandatory owner field, stopping at night in test and a disposal rule, most plans pass without anyone thinking about it. Whoever needs something else changes the template, and the change is the information.

Google's case told in [aula:operarcusto] used that strength: automatic adjustment became the default for small services, with the right to leave, with almost no complaints [@rzadca2020, p. 12].

Psychology has measured the strength of what comes already selected. A meta-analysis of 58 studies, with more than 73 thousand participants, found an average effect of 0.68 standard deviations, quite large for this kind of research. It also found a lot of variation, with some studies showing no effect. The default weighs more when it looks like a recommendation from whoever chose it [@jachimowicz2019]. The translation is direct: the template has to say *why* that size.

Compare the two paths in a month with 100 plans. Without a template, 30 fail, and each costs a round trip. With a template used in 80 plans, 20 are left made by hand, of which 6 fail. The rule is the same. The number of people interrupted fell five times. The numbers are made up, and the proportion is what matters: **every repeated refusal is a request to improve the template.**

# quebre
## The block that worked too well
Is a rule that blocks better than one that warns? One experiment answered yes, and was cut short because of it.

Two hospitals in Philadelphia wanted to prevent the joint prescription of two drugs that interact dangerously. Ordinary alerts were ignored. In 2006, 1,981 clinicians were drawn into two groups: one received an almost complete block, the other followed usual practice. In the block group, the desired response came 57.2% of the time. In the other, 13.5% [@strom2010].

The study ended early. Four patients in the block group had their treatment delayed, and they needed it urgently [@strom2010].

```svg alt="Two bars: the desired response in 13.5% of cases under usual practice and in 57.2% with the near hard stop. Below, four figures of people mark the patients delayed in the hard-stop group" legenda="Compare the gain at the top with the price below. Both came from the same rule. Data from the abstract of the 2006 to 2007 trial."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">desired response</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#e6edf3">usual practice</text><rect x="14" y="66" width="300" height="20" rx="5" fill="#17202c"/><rect x="14" y="66" width="40" height="20" rx="5" fill="#6aaeff"/><text x="324" y="82" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">13.5%</text><text x="14" y="116" font-size="15" text-anchor="start" fill="#e6edf3">near hard stop</text><rect x="14" y="124" width="300" height="20" rx="5" fill="#17202c"/><rect x="14" y="124" width="172" height="20" rx="5" fill="#facc15"/><text x="324" y="140" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">57.2%</text><text x="14" y="190" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">patients delayed</text><circle cx="30" cy="212" r="7" fill="#fb8b8b"/><path d="M21 240q0-16 9-16t9 16z" fill="#fb8b8b"/><circle cx="60" cy="212" r="7" fill="#fb8b8b"/><path d="M51 240q0-16 9-16t9 16z" fill="#fb8b8b"/><circle cx="90" cy="212" r="7" fill="#fb8b8b"/><path d="M81 240q0-16 9-16t9 16z" fill="#fb8b8b"/><circle cx="120" cy="212" r="7" fill="#fb8b8b"/><path d="M111 240q0-16 9-16t9 16z" fill="#fb8b8b"/><text x="150" y="234" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">4, and the study stopped</text></svg>
```

The rule was right in general and wrong in four cases. Whoever wrote it knew the dangerous interaction. They did not know the patient. We have read the abstract of the study, and not the full text.

A later review, with 32 studies of hard stops in health systems, gives the larger picture. In the four that compared a hard stop with a warning, the hard stop did better in three. Eleven reported unwanted effects: people who began to avoid the blocked path, more alerts and delays in care. The studies with a good user experience cited strong involvement of users and successive adjustments [@powers2018].

Bring three decisions to cost:

- **A block needs a way out that works at three in the morning.** If the service is down and the repair needs a large machine, the rule cannot depend on Wanda waking up. An emergency exit, with a record and a review the next day, is part of the rule.
- **Measure the delay, and not only the accuracy.** "How many plans did we block" is the good half. "How long did they stand still, and what was waiting for them" is the other.
- **Look for whoever stopped hitting the bar.** Avoiding the path is the most silent side effect.

## The old road is still open
Cashew Tree blocks at the plan. What happens with someone who creates a resource by clicking in the supplier's console?

Let $c$ be the fraction of resources born on the checked path, and $d$ the fraction of problems the rule finds on that path. What it prevents, overall, is $c \times d$. With 60% on the path and a rule that finds 95%, it prevents 57%. Improving the rule to 100% gives 60%. Bringing 90% of resources onto the path, with a worse rule that finds 70%, gives 63%.

**An average rule on everyone's path beats an excellent rule on the path of a few.** Before refining, measure $c$: compare the list of resources that exist with the list of what was created by plan. The difference is the old road.

Closing it is the supplier's job, and not the check's. A deny policy on Azure refuses the request by any path [@azurepol2026]. On AWS, an organisation policy limits what accounts may do. The documentation warns that it does not apply to the management account, and recommends testing on a few accounts before applying it to all [@awsscp2026]. Checked on 28 December 2026.

The division of labour ends up like this: the supplier refuses little and for everyone, such as forbidden kinds and regions outside the country. The check at the plan explains a lot, to whoever publishes. With only the first, you get bad messages. With only the second, you have an open door next to it.

## Forty good rules make a bad gate
The first rule worked, and others came: region, tag, version, encryption, size, hours. Each is wrong on 1% of plans. None looks guilty.

If the mistakes are independent, the chance that a correct plan is stopped by one of them is $1 - 0.99^{k}$. With five rules, 5%. With forty, **33%**. One good plan in three stops at the gate. To keep 5% with forty rules, each would have to be wrong about once in a thousand.

Real mistakes are not independent, and the exact number changes. The direction stays: the accuracy required of each rule grows with the number of its neighbours. Hence a policy that sounds harsh and protects them all: **for a rule that blocks to come in, another goes out or becomes a warning.** A gate has a budget of patience, and it belongs to everyone.

## The exception queue decides whether the rule is fair
Cashew Tree's rule is defensible only because the exception comes out the same day. That depends on slack. Suppose Wanda can handle ten requests a day, and that they arrive at random. The average time until an answer, in the simplest queueing model, is $1/(10 - \lambda)$ days, with $\lambda$ requests arriving per day. The proof is in [aula:fila].

| Requests per day | How busy Wanda is | Average wait |
|---|---|---|
| 6 | 60% | a quarter of a day |
| 9 | 90% | one day |
| 9.5 | 95% | two days |

From six to nine requests, the load rises by 50% and the wait quadruples. The queue gives no notice. One day it is excellent, and the next month the teams have discovered the old road. Track how busy the person deciding exceptions is, and not only last month's average time. Once it goes above about 70%, change the limit, share the rota or automate the exception that keeps repeating.

## The committee that does not reduce failures
If the automatic rule makes mistakes, why not have a person read every change? The most cited research on the subject comes from the DORA programme. In the 2019 report, those who said that major changes needed the approval of an outside committee or a senior manager were 2.6 times more likely to be in the group with the worst delivery performance. The authors looked for the expected benefit in return, fewer failures, and did not find it [@dora2019, p. 50].

The same report gives, in passing, the example in this lesson. It suggests peer review combined with automatic limits, such as preventing a change that raises the cost of computing or storage above a certain value [@dora2019, p. 49].

Two cautions. It is a questionnaire survey, of those who chose to answer, and it shows an association. Companies with problems create committees, so the arrow may point the other way. And the result is about approving **every** change. The report keeps another role for the committee, that of deciding trade-offs that need the leadership [@dora2019, p. 51]. A limit that separates the cases is what lets the committee do only that.

## The saving that nobody can show
Every rule that blocks is asked for results, and the most common sum is wrong. It adds up the value of the requests refused. Do the honest sum with a made-up case.

Túlio asked for a machine at 2,400 a month, with no date. After the conversation came the same machine, for three weeks. What did the rule save?

| Way of counting | Sum | Result |
|---|---|---|
| value blocked | 2,400 × 12 months | 28,800 |
| requested less created, in the year | 2,400 × (12 − 0.7) | 27,120 |
| what would have happened without the rule | someone would notice on the bill, in two months | 2,400 × (2 − 0.7) = 3,120 |

The third row is the only one that answers the question. It requires a guess about what would have happened, the **counterfactual**, and that is why it almost never appears. Write down the guess and the reason for it. "Two months, because that is what it took the last three times" is a number people can discuss. The 28,800 looks firm and has no foundation.

There are two effects that not even the third row sees, and they pull in opposite directions.

**The request that was not made.** Whoever knows the rule already asks for less. It is a real saving, and it leaves no trace. It is also where the abandoned experiment lives.

**The inflated request.** Whoever knows they will be cut asks for more. The rule cuts, announces the saving, and everyone ends up where they would have been. If requests rise and cuts rise together, be suspicious. How to prove the saving from a cut, in general, is the subject of [aula:antifinops].

## Less freedom is not always less waste
The story of Brazilian purchases has a second half, which complicates the first. Buying with more freedom, right below the limit, cost 16.6% more for the same product. About two fifths of that difference came from better-quality products. Hospitals that used the freedom to buy better essential medicines had lower mortality among inpatients [@fazio2023, p. 1, 3]. The author also found favour shown to politically connected companies [@fazio2023, p. 3-4]. Both things are true at once.

A doctoral thesis at PUC-Rio looked at another moment: the pandemic, when the law allowed more purchases without bidding, above the usual limits. Municipalities used the freedom, mostly for emergency items. The author found no sign that this led to suppliers linked to favouritism, or to higher prices for a set of crisis products [@sales2024, p. 6].

Neither study is about cloud. Both warn against a hasty reading of your own rule: **what it prevents is not automatically waste.** The expensive machine Túlio asked for may be the cheapest way to finish the work. One hour of a giant machine can cost less than three weeks of a small one. A rule that looks at the price per month, and not at the cost of the task, is always wrong in the same direction in that case.

## When the rule becomes the subject
A rule created to open conversations can end them. The sign is the sentence "the plan passed". Passed means that none of the written conditions was broken. It does not mean that anyone thought about cost.

The study of open repositories gives a measure of the starting point. Among the changes motivated by cost, the most common labels were awareness and saving. The policy label, that is, general rules to prevent excessive charges, was rare among the changes and appeared in none of the 208 discussions [@feitosa2024, p. 8]. The Groningen thesis, which continues that work, concludes that people act after the problem, and that the same bad habit returns in the same project [@bolhuis2024, p. 45].

The rule deals with the returning part. It does not create the awareness that the first study found. That is why the result of a mature rule is not "zero blocks". It is the cost question asked by someone at review, about a plan that passed.

## When a machine writes the plan
Until now, one person wrote the plan and another checked it. A growing share of plans comes from assistants that write code. What changes for the rule?

A study of 2025, revised in 2026, asked six language models to write infrastructure for 153 real situations. On the first attempt, between 20.8% and 30.2% of the texts worked. With cycles of automatic correction, the share rose a great deal. The figure that matters here is another: only 25.2% of the texts had all the resources and attributes the request required, and compliance with security rules was 8.4% [@zhang2025, p. 1, 15]. The study did not measure cost.

Three inferences, from this lesson and not from the study. The first: a text that **works** can be far from what was asked for, and "works" is what the automatic cycle pursues. If the cost rule is not in the cycle, the assistant learns to get everything right except that. The second: the refusal message now has two readers. "No `owner` on line 14" serves a person and a program. "Talk to the platform team" does not serve the program.

The third is the most serious. An assistant that receives "over the limit" may solve it by splitting the resource in two, because that makes the refusal go away. There is no bad intention, and the division theorem applies. The sum per team and per quarter is no longer a refinement and becomes the main control. And the owner field needs a person who agrees. "Created by the assistant" is a new form of the blank field.

## Who loses
**Those who are starting out.** The new person hits every rule in the first week, and each refusal is public. A check that runs on their own machine, before sending, turns shame into learning.

**Those who do research.** Exploratory work asks for strange resources for a short time. A rule per month treats three days as thirty. Accept "2,400 a month, for three days, 240 in total".

**Those who become the police.** Wanda wanted a good platform and became the person who says no. If the exception queue has only one name, the rule depends on one person never falling ill. Share the exception rota among the teams.

**Those with no voice in the limit.** The value of 1,000 was chosen by someone who rarely asks for a large machine. The quarterly review of the limit needs someone who hits it.

**Those who appear in the record.** The history of refusals by author exists and will tempt someone. It measures who works with infrastructure, and not who wastes. Add up by rule, and not by person.

## What the evidence supports
| Claim | What exists | Confidence |
|---|---|---|
| an answer at review time is acted on more than a later list | strong account from one company, about defects | medium |
| blocking changes more than warning | randomised trial and review, in health | high there, by analogy here |
| blocking causes delay and avoidance | the same studies | high there, by analogy here |
| a text rule finds old generations and fixed configuration | one thesis, in open projects | medium |
| a text rule finds oversizing | almost nothing found | low |
| a limit per request leads to split requests | purchasing data in Brazil | high there; in cloud, not measured |
| a cost rule at the plan reduces the bill | we found no study with a comparison in this search | none |

# agora
## One rule's sheet, filled in
A rule that does not fit this sheet is not ready to block anyone. The example is Cashew Tree's rule 1.

| Field | Filled in |
|---|---|
| decision it serves | talking before switching on something expensive |
| what it reads | kind and quantity, in the plan |
| what it does not see | usage, data transfer, discount |
| limit, and where it comes from | 1,000, with a conversation at 300, an average cut of 5%, six months |
| answer when data is missing | review, with an answer the same day |
| window of the sum | per team, per quarter |
| strength | warning in test; mandatory with exception in production |
| exception | reason, owner and date; whoever decides is not whoever asks |
| emergency | passes with a record, review the next day |
| test cases | no price, no owner, exactly at the limit, one penny above |
| measure | blocks that changed the request; hours standing still |
| end | three months with fewer than one useful block a month |

## Four weeks until it blocks
**Week 1: write and test.** One rule only, the owner one. Write the test cases first. Run it over last month's plans.

**Week 2: run it silently.** The check records what it *would have* blocked. Read each case with whoever sent the plan.

**Week 3: warn.** The comment appears on the plan, with a reason and a repair. Nothing is blocked. Count how many people correct without having to.

**Week 4: block what has no defence.** Only the missing owner. Value stays as a warning for another month.

How many plans should you look at before blocking? If 150 plans went through the silent rule and none would have been blocked by mistake, the true rate of mistakes is below 2%, with 95% confidence. The sum is $1 - 0.05^{1/150}$, and the shortcut is three divided by the number of cases. With 30 clean plans, all you know is that mistakes are below 10%. That is not enough for a block.

**When not to use it.** If less than half of the resources are born by plan, take care of the path first. If there are fewer than about 35 changes of that kind a year, talk. If the cost depends almost entirely on usage, the rule will give false peace of mind: invest in the later alert.

## Six months at Cashew Tree
The case continues, with made-up numbers.

**Month 1.** The owner rule runs silently. It would have blocked 34 of 120 plans. Wanda reads all 34. Twenty-nine came from the same old template. She repairs the template, and the following week two are left.
**Month 2.** The owner rule begins to block. The value rule begins to warn. Túlio complains that the message does not say what to do. He writes the new version.
**Month 3.** The value rule blocks in production. Nine blocks: four change the request, five become an exception with a date. Average wait, three hours.
**Month 4.** The bill rises by 11%, and no rule reported anything. The cause is data transfer between regions, which the plan does not show. The team adds a line to the message: "this plan moves data between regions; the cost depends on volume". It does not block. It asks.
**Month 5.** The comment begins to show the sum for the quarter. The shop team discovers that fifteen small changes add up to 1,900 a month. Four of them were tests that nobody switched off.
**Month 6.** Review of the limit, with Túlio at the table. The average wait is three hours, and the formula gives a limit below 1,000. They decide not to lower it. The reason is written down: almost every request between 600 and 1,000 passed unchanged, and the conversation would yield less than the 5% assumed.

Notice what gave the best results. In month 1, it was the template. In month 5, the sum. The block, which was the original idea, changed four requests.

## Four refusals, from the worst to the best
| Message | What the person does |
|---|---|
| "Failed: policy error 1047." | looks for someone |
| "Cost above what is allowed." | asks how much is allowed |
| "2,400 a month, limit of 1,000." | understands, and still does not know the way out |
| "2,400 a month, limit of 1,000. Ten medium ones cost 1,000. If you need this one, reply with a reason and a date; we decide today." | solves it or asks, without looking for anyone |

## Five questions for a plan that passed
The rule answered "passes". The reviewer still has work to do, and it fits in five minutes.

1. **What stops existing?** Look for what is deleted or replaced, and not only for what is born.
2. **What grows on its own?** Automatic scaling, storage, logs. What is the ceiling, and who chose it?
3. **Which data begins to travel?** Between regions, outwards, to another account.
4. **When does this end?** If it is a test, is the date written down?
5. **How much has this team added up in the quarter?** Read the number aloud at the review.

None of them needs a tool. Questions 2 and 3 are the ones the rule cannot ask, because the answer is not in the text. If one of them appears at every review with the same answer, it is a candidate to become a rule. That is how a good rule is born: from a question people already asked well and grew tired of repeating.

## Exercises, from the basics to the qualifying exam
::: exercicio 1. Rule or conversation?
Decide and justify with the frequency and likeness of the cases. (a) Every storage area needs a disposal date. (b) Choosing the database for the new payments system. (c) No resource outside two regions. (d) Using capacity that the supplier can take back at any moment.
:::
::: solucao
(a) A rule, and a warning one: the cases are frequent and alike, but the Groningen thesis found it was seldom right. Better still in the template.
(b) A conversation: it happens once and depends on everything.
(c) A mandatory rule, and at the supplier: it applies to everyone and needs no interpretation. Check whether there is a legal requirement about where data stays.
(d) A conversation that may become a rule: for tests, a default in the template; for production, it depends on whether the work tolerates interruption.
:::

::: exercicio 2. What is the right limit?
Asking for a conversation costs 90. Conversations remove 6% of the request, on average. Resources live for ten months. (a) Work out the limit. (b) The answer went from two hours to three days, and the cost of the conversation rose to 270. What now? (c) The leadership wants a limit of 100 "to educate". What do you answer?
:::
::: solucao
(a) $90/(0.06 \times 10) = 150$ a month.
(b) $270/0.6 = 450$. With the slow queue, many of the earlier conversations now lose money. The best repair is the queue.
(c) At 100, each conversation yields $100 \times 0.6 = 60$ and costs 90. That is a loss of 30 per request, paid in working people's time. If the aim is to educate, show the cost on every plan, without asking for anything. Information costs almost nothing.
:::

::: exercicio 3. The band and the answer
Limit of 500. Give the careful rule's answer: (a) three machines at 120; (b) a service between 200 and 700; (c) a kind with no price; (d) a kind with no price, with a contract that guarantees a ceiling of 400; (e) an estimate of 450, with an error of up to 20%.
:::
::: solucao
(a) 360: passes. (b) Review. (c) A band from zero to infinity: review. (d) A band from zero to 400: passes, and record where the ceiling came from. (e) From 360 to 540: review.
Item (d) shows that information from outside can settle it with no price at all. Item (e) shows that a number within the limit may not be enough.
:::

::: exercicio 4. Prove the counterexample
A colleague proposes: "block if the average cost per resource goes over 300, and then nobody escapes by dividing". Show how to escape, and say what is wrong with the idea.
:::
::: solucao
A resource of 2,400 alone has an average of 2,400 and is blocked. Add eight useless resources at 10: the average is $(2{,}400 + 80)/9 = 275.6$, and it passes. The cost went up, and the rule was pleased.
A cost rule should be **monotone**: adding spending can never turn "block" into "pass". The sum is monotone. The average is not. Use this as a test for any new rule.
:::

::: exercicio 5. Where should next month go?
Today, 50% of resources are born on the checked path, and the rule finds 80% of the problems that go through it. You have a month of work and can take the path to 75% or the rule to 98%. Which yields more? Which fact would reverse the choice?
:::
::: solucao
Today the rule prevents $0.5 \times 0.8 = 40\%$. Improving the rule gives $0.5 \times 0.98 = 49\%$. Widening the path gives $0.75 \times 0.8 = 60\%$.
The sum assumes that the resources outside have the same problems as those inside. If what is born outside are one-day experiments that cost little, widening yields less than it seems. Look at the value, and not only at the number. If it is the opposite, and the large resources are born outside, it yields more.
:::

::: exercicio 6. Qualifying exam: the Juçara publishing house
A fictional case, with data that conflict. For six months, Juçara has blocked at the plan whatever goes over 500 a month. There were 1,240 plans and 310 blocks. Of those, 262 ended in an approved exception, and 48 changed the request. The average wait for an exception is 2.1 days. The platform team announces savings of 1.2 million a year, adding up the value of everything that was blocked. A survey shows that 22% of resources were created outside the path, and it was 9% before the rule. The largest rise on the bill in the half-year came from data transfer. Security wants the rule with no exceptions. Two teams want it gone. Write the recommendation on one page.
:::
::: solucao
**What the numbers say.** One plan in four stops, and 85% of the stops end in "you may". The rule changes the request in 48 cases, 15% of the blocks. The rest paid about 550 days of waiting added together. The announced 1.2 million counts as savings the 262 approved exceptions, which were spent. Only the 48 count, and only for the difference between what was asked for and what was created.

**The most serious sign** is the move from 9% to 22% outside the path. It does not prove that the rule caused it, because other things changed. It is what you would expect from a low bar with an old road next to it. And the largest rise on the bill is where the rule cannot see.

**Defensible answer A: raise the limit and show the sum.** Use the formula with the real wait. If each block costs 600 in time standing still, removes 5% and the resource lives for six months, the limit is 2,000. Below it, only the cost in the comment. Add up per team over the quarter. Answer exceptions the same day, with a shared rota.

**Defensible answer B: go back to warning for a month.** If nobody can say why the 262 passed, the data to choose another limit is missing. The silent month, with the cases read, costs little. It wins if the record of exceptions has no written reason.

**To security:** with no exceptions, the 262 would take the old road. Offer the maximum strength for what has no defence, such as a missing owner, and at the supplier, so that it holds on every path. **To the two teams:** the rule stays, with another limit, and they join the quarterly review. **To the board:** data transfer needs another instrument.

| Criterion | Marks |
|---|---|
| reads 85% of exceptions as a defect of the rule, and not of the people | 2 |
| takes apart the announced saving and says how to measure the true one | 2 |
| treats the alternative path as the main risk, without claiming cause | 2 |
| proposes a limit with a sum, and not another round number | 1 |
| separates what deserves maximum strength from what deserves a warning | 1 |
| recognises that the largest rise is out of the rule's reach | 1 |
| says which data would lead from A to B | 1 |

Marks are lost by whoever decides only between keeping and ending it. A third answer can earn full marks, if it faces the 22%.
:::

## A research project that fits in a semester
**Question.** Does a refusal with a suggested repair shorten the time until the plan is accepted, and lower the chance that the resource is born by another path?

**Method.** Draw by team: half receive the short message, half the complete one. The rule and the limit are the same. Measure hours until the plan passes, requests for exceptions and resources created outside the path in the following 30 days.

**The difficulty.** Identical messages within a team make the cases resemble one another. Thirty plans from one team are worth less than thirty plans from thirty teams. With 12 teams per group, expect to see only large differences. Bring companies together, or change everyone's message on dates drawn at random.

**Qualitative data.** Ten short interviews with people who were blocked. The central question comes from theory: did the rule help you do the work, or get in the way?

**Threats.** Whoever writes the better message may also answer exceptions faster. Separate the two things. Teams that know about the study may take extra care.

**Ethics.** Results come out by team and by rule. Nobody receives a list of who was blocked most.

# lembrar
## The debate: block or show?
::: debate In favour of blocking
Warnings get ignored. In the hospital experiment, the desired response went from 13.5% to 57.2% when the warning became a block. What has no defence, such as a resource with no owner, should not depend on goodwill.
:::

::: debate In favour of showing
The same experiment stopped because four people waited for what could not wait. Blocking creates avoidance, queues and requests for permission. Showing the cost at the moment of decision respects whoever knows the reason.
:::

This lesson's position: the question has a hidden variable, how often the rule is right. Block where it is almost never wrong and the repair fits in a minute. Show everywhere else, always with the sum. And promote a rule from showing to blocking with data, in the same way you promote a person: after seeing it work.

## What is not yet known
::: aberto Does a cost rule at the plan reduce the bill?
**Why it is open.** The studies we found measure whether the rule finds the problem in files, and not what happens to spending afterwards. The thesis that created the rules records that it could not verify how many of the warnings in active projects were mistakes [@bolhuis2024, p. 46].
**How to investigate.** Staggered entry: teams receive the rule on dates drawn at random. The outcome is the cost per unit of service over six months, and not the number of blocks.
**Threat.** The alternative path takes spending out of the measure. Include the whole bill.
**What would change the conclusion.** An equal effect with and without blocking would say that information does the work.
:::

::: aberto How much usage can be predicted from the design?
**Why it is open.** The constraint method was evaluated without real usage estimates, which are a company secret [@qiao2024, p. 9].
**How to investigate.** A company compares, over a hundred changes, the band computed at the plan with the usage measured 60 days later.
**Threat.** A very wide band is always right and never helps. Measure the width too.
:::

::: aberto Which good things do refusals prevent?
**Why it is open.** Not even the study of prior authorisation, with far more data, managed to measure the effect on the health of those who went without the drug [@brot2026, p. 33].
**How to investigate.** Ask, three months later, what happened to each request that did not come back. Some will have become something better. Some will have been an abandoned idea.
**Threat.** Memory favours those who complain. Look for everyone, and not only for those who wrote.
:::

## Questions for Monday
1. What fraction of our resources is born on the checked path?
2. What does our rule answer when data is missing? Has anyone tested it?
3. Of every ten blocks, how many changed the request?
4. How much has my team added up this quarter, in changes that passed?
5. At three in the morning, with the service down, how do you get past the rule?

If you can ask only one, ask the second. It takes ten minutes, and the answer often surprises.

## Four ideas to take away
**The moment is worth more than the precision.** A modest rule at the time of the change tends to beat a perfect list at the end of the month.

**"I do not know" is an answer.** A rule that only passes or blocks turns ignorance into approval.

**Add up.** What passes in parts arrives whole on the bill.

**The exception measures the rule.** Many similar exceptions are a message about the limit, and not about the people.
