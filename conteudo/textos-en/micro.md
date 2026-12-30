# ideia
## What you buy is the right to release alone
The description that made the name popular speaks of an application made of small services, each in its own process, organised around business capabilities and released independently, with a bare minimum of central management [@lewis2014]. "Small" is the adjective repeated most and the one that helps least. Fowler says he has seen a team of 60 people with 20 services and a team of 4 with 200 [@fowler2015premium]. Both said they were doing microservices.

::: definicao Microservice, as this lesson uses the term
A program that meets four conditions:

1. **Its own release.** A new version goes live without republishing the others.
2. **Its own data.** Only this service reads and writes what it stores. The others ask.
3. **A business subject.** It answers for something that a person outside technology recognises.
4. **An owner.** One team builds it and responds when it fails.
:::

The conditions hold each other up. Without the second, the first is an illusion: changing a column that five services read means telling all five. Without the fourth, the first becomes a risk: everybody releases and nobody answers for it.

Each condition has a cost that does not depend on how much the service is used. Fowler called that cost a **premium**, like that of an insurance policy: a sum you always pay, in case you need it. His advice is stern. Do not even consider microservices unless the system is too complex to be looked after as a single piece [@fowler2015premium]. The premium has no number in his text. This lesson tries to put one there.

## Those who gave the name warned that it was not a definition
The word was discussed at a meeting of architects near Venice, in May 2011, to name something that several of them were already doing. A year later, the group adopted it. At Netflix, the same practice was described as fine-grained SOA [@lewis2014]. The text that spread the term says clearly that **there is no formal definition**: it lists common characteristics, and not every system will have them all [@lewis2014].

That has three consequences for anyone reading studies and proposals.

- **Each piece of research chooses its own cut-off.** One study you will meet further on accepted only projects with three services or more, counted from configuration files [@saarimaki2025, p. 12]. Another accepted two or more [@amoroso2023, p. 5]. The numbers from one do not automatically hold for the other.
- **The rule "one service per person" is advice, and not practice.** Amoroso d'Aragona and others looked for it in 38 open projects, with 379 services. In **two** it was respected from start to finish. In the rest, there were people working on several services [@amoroso2023, p. 5, 8]. These are open projects, with a lot of voluntary work, and a company may be different.
- **The word "autonomous" needs a verb.** Autonomous to release? To choose the language? To change the contract? The four conditions of this lesson try to say which.

So, in a meeting, "let us go for microservices" is not yet a proposal. It becomes one when it says which services, whose they are and with which data.

## The price has five parts, and only one shows up on the invoice
When someone asks how much it costs to split, the answer usually comes in machines. That is the smallest part of the story.

| Part | What is paid | Who notices first |
|---|---|---|
| **network** | calls that were instant now travel, and the data is packed and opened at every hop | whoever uses the screen |
| **partial failure** | one part answers, and another does not | whoever serves at the front desk |
| **data** | what was one transaction becomes a sequence with a halfway point | whoever closes the till |
| **spare capacity** | each service needs its own margin | whoever pays the cloud bill |
| **people** | pipeline, alerts, updates and on-call, for each service | whoever sleeps with the phone on |

The first three come from distribution itself. Fowler lists performance, reliability and eventual consistency as the costs of having played that card [@fowler2015trade]. The fourth comes from queueing theory and hardly ever gets into the proposal. The fifth is the one Helena's sheet measures, at 14 hours per service.

The other side of the scales exists too. Splitting can shorten the waiting between teams, let one part grow on its own and contain a defect. The section "Break it on purpose" shows what has been measured on each side. What this lesson rejects is a proposal that gives the benefits in sentences and the costs as "we will see later".

## Three good reasons, and what to try before each one
| Reason | Sign that it is real | Cheaper attempt |
|---|---|---|
| teams wait for each other in order to release | days of waiting written down, over several releases | a faster pipeline, more frequent releases, modules with owners |
| one part needs far more capacity | that part consumes a kind of resource the others do not use | more copies of the whole program; a bigger machine |
| one part needs a different level of protection | card or health data, with its own audit | a separate process for **that** part, and the rest together |

Notice that the third row is already a split, of a single piece. **The choice is rarely between one and twelve.** It is almost always about which piece leaves first, and why. The clinics' decision, with alerts apart and the rest together, has that shape.

Fowler observes that many problems blamed on the single piece do not belong to it. Continuous delivery, for example, works with one program, and large companies have done it that way [@fowler2015premium]. When a single piece is the best choice, and the story of those who went back, are subjects of [aula:monolito]. What makes an internal boundary truly exist is in [aula:modular]. The large service, with a bus and central governance, is in [aula:soa].

## The question is an old one: do it in-house or agree it with someone else
Since the 1930s, economists have discussed why a company does some things inside and contracts others out. The classic answer compares two costs: that of coordinating inside and that of making a deal outside, with a contract, checks and the risk of disagreement. [aula:custotransacao] tells that story and what the data say.

The analogy with services is this lesson's and goes only so far. Inside one program, coordination is cheap and dispute is dear: everybody touches the same thing. Between services, the dispute vanishes and the contract appears: format of the request, version, deadline, what to do when the other does not answer. **Splitting swaps dispute for contract.** When the parts change together every week, the contract is rewritten every week, and the swap is a poor one. When the relationship is stable, the contract sleeps in a drawer, and the swap is a good one.

The analogy stops at an important point. Two companies can change partners. The clinics' billing service has no competitor across the corridor.

## The scale of those who invented it is not yours
Two companies opened up their numbers. At Meta, on 21 December 2022, there were 18,500 active services and more than 12 million running copies [@huye2023, p. 423]. Winchester and others, comparing a data set from Alibaba with Meta's, found similarities and differences, and warn that many research assumptions do not hold for systems of that size [@winchester2025, p. 1].

At the other end, in a survey of 51 experienced practitioners, the most common case was from 20 to 100 services [@xiang2021, p. 5]. And the chain of clinics has six people.

Size changes the sum for a mechanical reason. The cost of setting up a platform, with pipelines, dashboards and ready-made templates, is paid once. Divided by 18,500 services, it vanishes. Divided by twelve, it is almost everything. Whoever copies the design without copying the platform takes home the expensive part.

# imagine
## The family is right about the fixed bills and hides the corridor
The picture is right about the centre of the lesson: each flat has its own minimum bill, used or not. It is also right about the reason for the move, which is the fighting, and not a taste for flats.

**It hides the corridor.** In the house, asking for the salt takes two seconds. Between flats, someone puts their shoes on, goes down and may find nobody in. Every conversation that used to be free now has a journey and a chance of failing.

**It hides the water tank.** A house with six people needs one tank with some margin. Six flats need six tanks, each with its own margin, and the total is larger. The section "Line by line" proves it.

**And it suggests that moving back is a small matter.** Six people return to one house in a weekend. Six services with their own data, created in different years, do not.

# preveja
## The low guess comes from counting programs and forgetting routines
People who choose 2% or 12% usually imagine that a finished service stays still. It stays still and goes on asking: the certificate expires, the library gets a security fix, the alert goes off. The figure of 14 hours is made up, and its shape is not: an amount per service, every month, whether or not there is a new feature.

There are other common guesses, and for these there is a measurement.

**"If each one does well, the whole does well."** The second half of the answer has already shown that it does not. With twelve required services, 99.9% becomes 98.8%. The section "Line by line" shows that this sum depends less than it seems on failures being independent.

**"With microservices, the system grows by itself at peak time."** In the survey by Xiang and others, 4 of the 51 systems increased the number of copies automatically, and 25 did it by hand [@xiang2021, p. 7]. The ability to grow in parts exists. The automation is another project.

**"Each service has its own database."** In the same research, 7 systems had a central database, 30 had a database shared between services and 14 shared none [@xiang2021, p. 6]. Almost three in four did not meet this lesson's second condition. These are people who were willing to answer on the subject, and the sample does not represent the market. Even so, be wary when the word appears in a presentation without saying whose the data is.

**"What became simpler was finding the defect."** Participants were satisfied with fault isolation and named debugging as one of the most difficult aspects [@xiang2021, p. 4]. The two answers live together: the fault is contained, and finding where it began takes more work.

# rodar
## The network charges per journey, and the design decides how many there are
Inside one program, booking asks for Anselmo's record and receives it at once. Between two services, the request is turned into text or bytes, crosses the network, is opened on the other side, and the way back repeats it all. A model with two parts already explains almost every case:

$$ T = v \cdot r + d / b. $$

Here $v$ is the number of journeys, $r$ is the time of each round trip, $d$ is the total data and $b$ is the speed. Suppose 1.5 milliseconds per journey, a made-up number that is plausible for neighbouring machines. The front desk opens the day's list, with 80 appointments.

| Design | Journeys | Time spent on journeys alone |
|---|---|---|
| everything in one program | 0 | 0 |
| booking asks for all 80 records at once | 1 | 1.5 ms |
| booking asks for one record at a time | 80 | 120 ms |
| one at a time, and each record asks for the insurer | 160 | 240 ms |

The second row is hardly noticeable. The fourth is felt. **The problem is not that there is a network. It is that there is a network inside a loop.** Whoever splits a program without redesigning the conversations turns each turn of the loop into a journey.

Published measurements show how large this can be. In a demonstration social network made of microservices, network processing reached 36.3% of total execution time, against a small part in single-tier services [@gan2019, p. 3]. In another test, with an airline ticket system, the version in services delivered up to 79.2% less than the single version on the same machine [@ueda2016]. These are laboratory values, from 2016 and 2019, and the second is the worst case reported. They serve to show the direction, and not to fill in your spreadsheet.

## Availability falls with what is required, and not with what exists
Jussara followed Anselmo through the twelve boxes. The program repeats the walk for other lengths of row.

```python rodar
HOURS_A_MONTH = 720


def up_share(required, per_service=0.999):
    return per_service**required


def worst_case(required, per_service=0.999):
    return 1 - required * (1 - per_service)


for required in (1, 2, 4, 12):
    a = up_share(required)
    print(
        f"{required:>2} in a row: {a:.2%} up,",
        f"{(1 - a) * HOURS_A_MONTH:.1f} h down a month,",
        f"worst case {worst_case(required):.2%}",
    )
```

Twelve services in a row are down for 8.6 hours a month, against 0.7 for one. Look at the last column, "worst case". It almost matches the sum done as if failures were independent. The explanation is in the next part.

Fabrício's question, "which of these does the appointment not need to wait for?", attacks the only number that matters: that of **required** services. Taking alerts out of the row does not improve alerts. It improves the appointment. There are four ways to take someone out of the row, from the cleanest to the most laborious.

1. **Announce instead of calling.** The request is stored, and nobody waits. That is the case of the reminders.
2. **Keep a copy of what is read.** Booking keeps the patient's name and phone number, and accepts that they may be a few minutes old.
3. **Go on without the answer.** Without the insurance service, the front desk books and checks later.
4. **Join them again.** If two parts cannot live without each other, they are one piece.

What to do when a call gets no answer is the subject of [aula:falhaparcial]. Stopping a failure from spreading is in [aula:cascata] and [aula:breaker]. Why waiting for many makes the time worse for almost everyone is in [aula:cauda].

## Twelve small parts need more machines than one large one
This part of the price is usually left out of the proposal. A service cannot run at its limit: it needs a margin for the peak and at least two copies, so that losing one does not bring it down. A rule used in queueing says that the margin grows with the **square root** of the load. The program applies that rule to a total load of six full machines, divided in four ways.

```python rodar
from math import ceil, sqrt


def machines(load, spare=2, minimum=2):
    return max(minimum, ceil(load + spare * sqrt(load)))


total_load = 6
for services in (1, 2, 4, 12):
    per_service = machines(total_load / services)
    print(
        f"{services:>2} service(s): {per_service} in each,",
        f"{services * per_service} machines in total",
    )
```

```svg alt="Four rows of machines for the same load: one service, 11; two, 14; four, 16; twelve, 24" legenda="Each square is a machine, and the strokes separate the services. The total load is six full machines. What grows from one row to the next is only the spare capacity each service keeps for itself."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">1 service</text><text x="384" y="30" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">11 machines</text><rect x="16.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="30.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="45.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="59.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="74.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="88.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="103.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="117.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="132.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="146.5" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><rect x="161.0" y="40" width="12.5" height="22" rx="3" fill="#34d399" opacity=".85"/><text x="16" y="96" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2 services</text><text x="384" y="96" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">14 machines</text><rect x="16.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="30.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="45.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="59.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="74.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="88.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="103.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><path d="M120.5 102V132" stroke="#94a3b8" stroke-width="1.5"/><rect x="125.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="140.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="154.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="169.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="183.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="198.0" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><rect x="212.5" y="106" width="12.5" height="22" rx="3" fill="#6aaeff" opacity=".85"/><text x="16" y="162" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4 services</text><text x="384" y="162" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">16 machines</text><rect x="16.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="30.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="45.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="59.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><path d="M77.0 168V198" stroke="#94a3b8" stroke-width="1.5"/><rect x="82.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="96.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="111.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="125.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><path d="M143.0 168V198" stroke="#94a3b8" stroke-width="1.5"/><rect x="148.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="162.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="177.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="191.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><path d="M209.0 168V198" stroke="#94a3b8" stroke-width="1.5"/><rect x="214.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="228.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="243.0" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><rect x="257.5" y="172" width="12.5" height="22" rx="3" fill="#facc15" opacity=".85"/><text x="16" y="228" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">12 services</text><text x="384" y="228" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">24 machines</text><rect x="16.0" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="28.6" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M43.2 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="47.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="59.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M74.3 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="78.3" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="90.9" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M105.5 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="109.5" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="122.1" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M136.7 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="140.7" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="153.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M167.8 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="171.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="184.4" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M199.0 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="203.0" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="215.6" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M230.2 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="234.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="246.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M261.3 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="265.3" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="277.9" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M292.5 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="296.5" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="309.1" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M323.7 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="327.7" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="340.2" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><path d="M354.8 234V264" stroke="#94a3b8" stroke-width="1.5"/><rect x="358.8" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><rect x="371.4" y="238" width="10.6" height="22" rx="3" fill="#fb8b8b" opacity=".85"/><text x="200" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">same work in all four rows</text></svg>
```

The work is the same in all four rows. With twelve services, it takes 24 machines, more than twice as many. Almost all the increase comes from the root: without rounding, the rule would already ask for 23. The rest comes from there being no such thing as half a machine. The minimum of two copies does not come into play in this example, and it weighs a lot when the load is small, like that of the clinics.

This explains a paradox. "Each part grows to its own measure" is an argument in favour of splitting, and it is true when the parts ask for **different** resources: one uses a lot of processor, another a lot of memory. When they are alike and small, splitting wastes. The company Segment describes the gain in the opposite direction: with everything in one service, the mixture of destinations heavy on processor and on memory worked well, and the whole absorbs the peaks [@segment2018].

A cloud that charges by use, the subject of [aula:serverless], reduces this part, because an idle copy is not charged. It does not touch the other four.

## The data no longer has a single now
Anselmo's booking, record and bill were written together. If the third failed, the first two undid themselves. With three services, there are three writes at different moments, and between them there are **states that did not exist before**: an appointment booked with no record; an appointment and record with no bill.

With $k$ writes in sequence, there are $k-1$ halfway points that someone may see or where something may stop. Each one needs a written answer. Who repairs it? How soon? What does the receptionist see in the meantime? [aula:saga] deals with compensations, and [aula:duplaescrita] with the case where you write in one place and announce it to another.

Laigner and others heard more than 120 practitioners and examined open projects and the literature. The conclusion is uncomfortable: teams use improvised mechanisms to keep data coherent [@laigner2021, p. 2], and 78% of the 32 people who described an operation that crosses services said that they coordinate it in the application code, with validations done right there [@laigner2021, p. 5]. A guarantee that the database gave for free becomes somebody's code, with somebody's test.

That gives a criterion for the cut. **List the rules that cannot be broken even for a minute.** In the clinics' case, "do not book two people into the same chair". The parts which that rule joins stay together. The others are candidates to leave.

# linhas
## The sum for the row hardly depends on failures being independent
Multiplying 99.9% by itself twelve times assumes that the failure of one service has nothing to do with that of another. In practice, they share a network, a supplier and the same Friday. Someone in the meeting will say that the sum is therefore worthless. It holds almost unchanged, and that can be proved.

::: teorema Limits without independence
Each of $n$ required services is down for a fraction $u$ of the time. Assuming nothing about how the failures are related, the fraction $A$ of the time with all of them up satisfies

$$ 1 - nu \le A \le 1 - u. $$

If the failures are independent, $A = (1-u)^n$, and the distance to the lower limit is at most $\frac{n(n-1)}{2}u^2$.
:::

::: demonstracao
*Upper limit.* Having all of them up requires having the first one up, which happens for the fraction $1-u$.

*Lower limit.* The time with someone down is, at most, the sum of the times each one is down, because the sum counts twice the moments when two fall together. That sum is $nu$. The remaining time is at least $1 - nu$.

*Distance.* Let $f(n) = (1-u)^n - (1 - nu)$. We have $f(1) = 0$. The difference between consecutive steps is $f(n+1) - f(n) = u - u(1-u)^n = u\,[1 - (1-u)^n]$. By the lower limit, $1 - (1-u)^n \le nu$, so each step adds at most $nu^2$. Adding from 1 to $n-1$, the total is at most $u^2 \cdot \frac{n(n-1)}{2}$. $\blacksquare$
:::

With $n = 12$ and $u = 0.001$, the distance is less than 0.007 of a percentage point. That is why the two columns of the program almost match: **the independent sum is already almost the worst possible case.**

Correlation helps instead of hindering. If all twelve always fall together, for example because they are on the same machine, the whole is up 99.9% of the time, like a single one. What splitting ought to bring, failures at different moments, is exactly what sinks a row of required services. It becomes an advantage only when someone can be missing without stopping the rest.

Two copies of each service change $u$, and not the formula. If the copies failed independently, $u$ would go from one in a thousand to one in a million. They do not fail like that: a faulty version brings down both. Use the $u$ you measured for the whole service, with the copies it already has.

## Some required services are required only sometimes
The list of required services is rarely the same for every request. The insurance service comes in only when the patient has insurance. Stock comes in only when there is material to set aside. Counting them all as always required exaggerates, and ignoring them misleads. There is a sum in between.

::: teorema Limit with partial participation
Each request needs service $i$ with probability $\varphi_i$, and service $i$ is down with probability $u_i$ at the moment the request needs it. The probability that a request fails because some service is down is at most

$$ \sum_i \varphi_i u_i. $$
:::

::: demonstracao
The request fails because of service $i$ when it needs it **and** it is down. The probability of that is $\varphi_i u_i$, by the definition of $u_i$. The request fails if at least one of those events occurs. The chance of at least one event occurring never exceeds the sum of the chances, with or without independence. $\blacksquare$
:::

With $\varphi_i = 1$ for all of them, it is the lower limit of the previous theorem. The care needed is in the phrase "at the moment the request needs it". A service that falls at peak time has a larger $u_i$ for the requests than for the clock. Measure per request, and not per minute.

At the clinics, suppose that booking and records are always needed and that insurance comes into 30% of appointments, all three with 0.1% of failure. The limit is $0.1 + 0.1 + 0.03 = 0.23\%$. If insurance is checked later instead, it falls to 0.2%. The gain exists and is small. **The sum tells you where to work first:** on the largest product $\varphi_i u_i$, and not on the service people complain about most.

## Why dividing the margin costs machines
::: teorema The price of separating capacity
A load $R$ is served with $R + \beta\sqrt{R}$ machines, with $\beta > 0$. If it is divided into $n$ parts $r_1 + \dots + r_n = R$, each with its own margin, the total grows by

$$ \beta\left(\sum_i \sqrt{r_i} - \sqrt{R}\right) \ge 0, $$

and, with equal parts, the increase is $\beta\sqrt{R}\,(\sqrt{n} - 1)$.
:::

::: demonstracao
The separate total is $\sum (r_i + \beta\sqrt{r_i}) = R + \beta \sum \sqrt{r_i}$. Subtract the joint total. What remains is to see that $\sum \sqrt{r_i} \ge \sqrt{\sum r_i}$. Square the left-hand side: you get $\sum r_i$ plus the products $2\sqrt{r_i r_j}$, which are not negative. So the square of the left-hand side is greater than or equal to $R$.

With $r_i = R/n$, the sum of the roots is $n\sqrt{R/n} = \sqrt{nR}$. $\blacksquare$
:::

The square-root rule is an approximation, good for large loads with irregular arrivals. The underlying subject, why some margin is unavoidable, is in [aula:little]. The proof says one thing and is silent on another. It says that the divided margin is never smaller. It assumes that the parts are alike enough to share the same machine. If one of them brings the others down at peak time, the price of the margin buys protection, and may be cheap.

## On-call has a minimum size, and it is larger than many teams
The fifth part of the price is the most tempting to hide, because whoever pays it rarely complains in the meeting. Google's reliability book does the sum in public. If nobody should spend more than 25% of their time on call, with two people at a time and week-long shifts, a team in a single location needs **eight people**. With two teams in different time zones, six in each [@sreplantao].

Compare that with the clinics. They have six people in all, for everything. Even a single service already fails the rule. That does not oblige the company to hire. It obliges it to tell the truth: either out-of-hours support has a written limit, or six people are paying with their sleep a bill that the proposal did not show.

Twelve services do not multiply the number of people on call, because the same person covers them all. They multiply the number of reasons to wake that person and what they need to know at three in the morning. Segment describes how far this goes: three people full time keeping the system alive, and the one on call often woken by load peaks in small services [@segment2018].

In Brazil, standby and overtime are covered by labour law, and a qualified person should look at your case. The effect of on-call work on those who do it is in [aula:burnout] and [aula:sustentavel].

## Where the two curves cross, with letters in place of numbers
The challenge in the short part found the crossing between six and eight teams. With letters, you can see what it depends on.

Let there be $n$ teams. Each pair loses $c$ hours a month in a single release. Split up, each team looks after $s$ services, at $h$ hours each. And let $x$ be the share of the coordination that **goes on existing** after the split, because some changes cross services. The split pays when what it saves exceeds what it charges:

$$ (1-x)\,c\,\frac{n(n-1)}{2} > s\,h\,n \quad\Longleftrightarrow\quad n > 1 + \frac{2sh}{c\,(1-x)}. $$

```python rodar
def teams_to_break_even(hours, waiting, crossing):
    separate = 1 - crossing
    return 1 + 2 * 2 * hours / (waiting * separate)


cases = [
    ("case in the lesson", 14, 10, 0.0),
    ("mature platform", 3, 10, 0.0),
    ("half cross", 14, 10, 0.5),
    ("4 in 5 cross", 14, 10, 0.8),
    ("little waiting", 14, 5, 0.0),
]
for name, hours, waiting, crossing in cases:
    n = teams_to_break_even(hours, waiting, crossing)
    print(f"{name}: {n:.1f} teams")
```

```svg alt="Bars of the break-even point: mature platform, 2.2 teams; case in the lesson, 6.6; half the changes cross, 12.2; four in five cross, 29" legenda="To the right of the bar, splitting costs less than waiting. The same company changes sides according to the platform it has and the quality of the cut it makes. Made-up numbers."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#e6edf3">mature platform</text><rect x="16" y="36" width="23.5" height="20" rx="4" fill="#34d399" opacity=".85"/><text x="47.46666666666667" y="52" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">2.2</text><text x="16" y="86" font-size="15" text-anchor="start" fill="#e6edf3">case in the lesson</text><rect x="16" y="94" width="70.4" height="20" rx="4" fill="#6aaeff" opacity=".85"/><text x="94.4" y="110" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">6.6</text><text x="16" y="144" font-size="15" text-anchor="start" fill="#e6edf3">half the changes cross</text><rect x="16" y="152" width="130.1" height="20" rx="4" fill="#facc15" opacity=".85"/><text x="154.13333333333333" y="168" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">12.2</text><text x="16" y="202" font-size="15" text-anchor="start" fill="#e6edf3">4 in 5 changes cross</text><rect x="16" y="210" width="309.3" height="20" rx="4" fill="#fb8b8b" opacity=".85"/><text x="333.3333333333333" y="226" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">29</text><path d="M16 246H384" stroke="#94a3b8" stroke-width="1.5"/><text x="200" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">teams from which splitting pays</text></svg>
```

Read the lines as three pieces of advice.

**The platform moves the boundary.** If keeping a service costs 3 hours instead of 14, the split pays from three teams upwards. That is why two companies of the same size may be right in opposite choices.

**A bad cut is worse than no cut.** In the team with the slide "4 services, 5 releases", four of five changes crossed services. With $x = 0.8$, break-even moves to 29 teams. The services exist, and so does the waiting.

**The model exaggerates in favour of splitting.** It assumes that every pair of teams gets in each other's way. In a company with distinct areas, many never meet, and the cost grows more slowly than the pairs. If waiting grows in proportion to teams, and not to pairs, the curves may never cross.

Replacing $c$, $h$ and $x$ with measured numbers is an afternoon's work. $h$ comes from the hours recorded on maintenance. $c$ comes from the days when something finished had to wait. $x$ comes from the list of changes. How to measure the coupling between parts from their history is in [aula:coesao].

## Honest break-even is a range, and it tells you what to measure
The previous program returns 6.6 teams, with one decimal place. That precision is false. Each input is a guess until someone measures it. Replace each number with an interval and see what happens to the answer.

```python rodar
from itertools import product

ranges = {
    "hours per service": (3, 8, 20),
    "waiting per pair": (5, 10, 15),
    "share that crosses": (0.2, 0.4, 0.6),
}


def break_even(hours, waiting, crossing, services=2):
    gain = waiting * (1 - crossing)
    return 1 + 2 * services * hours / gain


middle = [values[1] for values in ranges.values()]
print(f"middle values: {break_even(*middle):.1f} teams")
for i, (name, values) in enumerate(ranges.items()):
    ends = []
    for value in (values[0], values[2]):
        case = middle.copy()
        case[i] = value
        ends.append(break_even(*case))
    low, high = sorted(ends)
    print(f"{name}: from {low:.1f} to {high:.1f}")
every = [break_even(*case) for case in product(*ranges.values())]
print(f"all together: from {min(every):.1f} to {max(every):.1f}")
```

```svg alt="Three bars of the break-even point: hours per service, from 3 to 14.3 teams; waiting per pair, from 4.6 to 11.7; share that crosses, from 5 to 9; a stroke on each bar marks the middle value, 6.3" legenda="Each bar varies one input and keeps the others at the middle value. The longest bar is the one most worth measuring. Made-up ranges."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">hours per service</text><rect x="63.8" y="44" width="247.2" height="20" rx="4" fill="#fb8b8b" opacity=".85"/><text x="56.75" y="60" font-size="15" text-anchor="end" fill="#fb8b8b">3.0</text><text x="317.9375" y="60" font-size="15" text-anchor="start" fill="#fb8b8b">14.3</text><path d="M135.9 40V68" stroke="#e6edf3" stroke-width="3"/><text x="20" y="96" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">waiting per pair</text><rect x="98.7" y="106" width="155.3" height="20" rx="4" fill="#facc15" opacity=".85"/><text x="91.74999999999999" y="122" font-size="15" text-anchor="end" fill="#facc15">4.6</text><text x="261.0625" y="122" font-size="15" text-anchor="start" fill="#facc15">11.7</text><path d="M135.9 102V130" stroke="#e6edf3" stroke-width="3"/><text x="20" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">share that crosses</text><rect x="107.5" y="168" width="87.5" height="20" rx="4" fill="#6aaeff" opacity=".85"/><text x="100.5" y="184" font-size="15" text-anchor="end" fill="#6aaeff">5.0</text><text x="202.0" y="184" font-size="15" text-anchor="start" fill="#6aaeff">9.0</text><path d="M135.9 164V192" stroke="#e6edf3" stroke-width="3"/><text x="135.9375" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">stroke: 6.3 teams</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">break-even point, in teams</text></svg>
```

With everything uncertain at once, the answer runs from two to 41 teams. Whoever presents "the break-even point is seven" with inputs like these is presenting a guess dressed as a calculation.

The range has another use: choosing **what to measure**. In this example, hours per service move the answer from 3 to 14.3, more than any other input. They are also the quickest to record. A fortnight of records shrinks the doubt more than a month of discussion about the share that crosses.

The formula explains why. The distance above one, $n - 1$, is proportional to $h$ and inverse to $c$ and to $1 - x$. Doubling the hours per service doubles that distance. Moving $x$ from 0.2 to 0.6 doubles it too, because $1 - x$ falls by half. When $x$ approaches 1, it shoots up: a cut that separates almost nothing does not pay at any size.

If the decision is the same across the whole range, stop measuring and decide. With two teams, for example, no combination in the table makes the split win. With 45, none makes it lose.

## Split now or wait: a sum with a few numbers
Fabrício may accept all this and reply: "a year from now we shall need it, so let us do it now". The argument is good, and there is a sum for it.

Let $F$ be the monthly cost of keeping the extra piece, $T$ the months until it is needed, $M$ the work of splitting later, with more code by then, and $W$ the work of fixing a wrong boundary, which happens with chance $p$ if the decision is taken today. Splitting now costs less when

$$ FT + pW < M - M_0, $$

where $M_0$ is the work of splitting today. On the left is the price of acting early. On the right, what you save by not waiting.

With made-up numbers: $F = 14$ h, $T = 12$ months, $p = 0.3$, $W = 300$ h, $M = 260$ h and $M_0 = 120$ h. On the left, $168 + 90 = 258$ hours. On the right, 140. Wait.

What would turn the sum around? If the need were three months away, the left would fall to $42 + 90 = 132$, and splitting now would win narrowly. Already knowing the boundary, on its own, does not settle it: with $p = 0$, the left would still be 168, above 140. The need would also have to arrive in less than ten months. The two numbers that decide are **when** and **how certain**, and neither is technical.

Waiting is cheap only if the piece remains divisible. Modules with owners and tables with owners keep $M$ low, and that is the insurance [aula:modular] teaches you to buy. The value of leaving a decision open has its own theory, in [aula:opcoes].

## The full sheet, filled in for the clinics
Put the parts together. The middle column is the decision the chain took.

| Part | One piece | Appointments + alerts | Twelve services |
|---|---|---|---|
| running hours per month | 14 | 28 | 168 |
| share of the team | 2% | 4% | 23% |
| required for one appointment | 1 | 1 | 12 |
| appointments down per month | 0.7 h | 0.7 h | 8.6 h |
| machines, by the root rule | 11 | 11 + 2 | 24 |
| halfway points when booking | 0 | 1, the late alert | up to 11 |
| releases that wait for nobody | none | alerts | almost all, if the cut is good |

The machines assume the example's load of six full machines, far too large for six people and a chain of clinics. With the real load, the most likely number is two copies per service: 2, 4 and 24.

The last row is the benefit. Always write it with the condition beside it. And note what the middle column does: it pays the fixed cost twice and the cost of the row **not once**, because the piece that left is not required. It is the best deal that splitting offers, and so it makes a good first exit.

## The agreement for the first piece fits on one page
A split that does not write down how it will be judged is never judged. The sheet below is a model, filled in for the alerts service. The numbers are made up.

| Item | What was agreed |
|---|---|
| pain it solves | changing the text of an alert means releasing booking; it happened 9 times in six months |
| what has been tried | releasing more often each week; it helped little, because the front desk stops at every change |
| owner | Jussara, with Fabrício as deputy; when one is on holiday, the other answers |
| data that is only its own | messages, sending time, the patient's reply |
| data it copies | first name and phone number, deleted seven days after the appointment |
| how it is told | it receives "appointment booked" and "appointment cancelled"; nobody waits for the answer |
| if it goes down | booking carries on; the next day's list can be printed at the front desk |
| support | from 7 am to 8 pm; outside that, it waits for the morning |
| cost ceiling | 14 hours a month; above 20 for two months, the decision is reviewed |
| sign that it worked | within three months, at least six releases without touching booking |
| sign that it failed | half of the changes to alerts require changing booking too |
| way back | the old module stays ready for three months |

Three rows do most of the work. **Support with set hours** turns on-call into a declared choice, and not an inheritance. **The cost ceiling** gives management a number to follow without understanding servers. **The sign that it failed** has to be written beforehand, while nobody has a decision to defend.

Notice what the sheet leaves out: language, database and tool. Those choices matter to whoever builds. For whoever decides on the split, they come later.

# quebre
## Seven measurements, and what each one changed besides the architecture
"Microservices are slower" and "microservices scale better" both appear with charts beside them. The charts exist. What is missing from the caption is who measured, what, and what else changed at the same time.

| Study | What was compared | Result | What limits the reading |
|---|---|---|---|
| Ueda and others, 2016 | demonstration ticket system, same machine | services with up to 79.2% less throughput [@ueda2016] | 2016 technology; it is the worst case |
| Gan and others, 2019 | demonstration social network | network reaches 36.3% of the time; slower recovery after overload [@gan2019, p. 3, 11] | the authors built the test suite |
| Blinowski and others, 2022 | the same application in four versions, local and in the cloud | at a similar cost, the single piece delivers more [@blinowski2022, p. 20368] | two services, which do not talk to each other; throughput only |
| Faustino and others, 2022 | a real digital archive, in three stages | listing sources, with 720 fragments in the database: 61 ms, then 629, then 4,317 [@faustino2022, p. 7] | one application, very talkative |
| Ghemawat and others, 2023 | eleven components apart or together | on joining, from 28 to 9 cores and from 2.66 to 0.38 ms [@ghemawat2023, p. 114-115] | the authors' own prototype |
| Katole, 2026 | a shop with three services | with 100 users, services 25% faster on average [@katole2026, p. 3] | same database, no network delay, no described conversation between services |
| Rowley and Elhabbash, 2026 | four environmental models, in energy | two small ones spend more as services; one large one spends less, with coordination by events [@rowley2026, p. 3-5] | estimated energy, scientific work |

```svg alt="Four ratios between services and the joined version: shop time 0.75; cores 3.1; time to sort fragments 3.0; prototype time 7" legenda="What the services spent divided by what the joined version spent. To the left of the line, the services did better. These are measures of different things in different systems: compare the side, and not the size."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="230" y="24" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">joined wins</text><text x="170" y="24" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">services win</text><path d="M200 34V252" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="16" y="56" font-size="15" text-anchor="start" fill="#e6edf3">shop time, Katole</text><path d="M200 70H184.2" stroke="#facc15" stroke-width="6"/><circle cx="184.2" cy="70" r="8" fill="#facc15"/><text x="170.22857502740393" y="75" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">0.75×</text><text x="16" y="106" font-size="15" text-anchor="start" fill="#e6edf3">cores, Ghemawat</text><path d="M200 120H262.2" stroke="#34d399" stroke-width="6"/><circle cx="262.2" cy="120" r="8" fill="#34d399"/><text x="278.22233698338107" y="125" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">3.1×</text><text x="16" y="156" font-size="15" text-anchor="start" fill="#e6edf3">fragments, Faustino</text><path d="M200 170H260.4" stroke="#34d399" stroke-width="6"/><circle cx="260.4" cy="170" r="8" fill="#34d399"/><text x="276.42533795352625" y="175" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">3.0×</text><text x="16" y="206" font-size="15" text-anchor="start" fill="#e6edf3">time, Ghemawat</text><path d="M200 220H306.7" stroke="#34d399" stroke-width="6"/><circle cx="306.7" cy="220" r="8" fill="#34d399"/><text x="322.67948703818894" y="225" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">7.0×</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">services ÷ joined; 1 is a tie</text></svg>
```

[aula:modular] discusses Faustino, Ghemawat and Katole in detail. Here the interest is in the set. Five performance measurements point to a cost, and one to a gain. The exceptions have an explanation, and the explanation works as a rule.

- **How much is said.** Where services exchange many small messages, they lose. Where they hardly talk, the difference shrinks.
- **What competes for resources.** In Katole, three services had three sets of database connections instead of one. The gain may have come from there.
- **How much work there is per message.** In Gan's suite, the shop and the bank suffer less from the network, because their services compute more [@gan2019, p. 9].
- **What no longer has to be redone.** In Rowley's large model, storing intermediate results and redoing only the end saved 41% of the energy after twenty repetitions, while taking about six times longer [@rowley2026, p. 4-5].

::: debate Whom does the most cited study favour?
**Blinowski and colleagues** are cited as proof that the single piece wins. Read the threats they wrote themselves: the application has **two** independent services, which do not talk to each other, and is far from a real case, in which dozens talk all the time [@blinowski2022, p. 20372].

Does that weaken the conclusion? It weakens the precision, and the direction comes out stronger. The largest cost of splitting, the conversation between services, was left out, and the single piece won all the same.

**What the study does not show.** That it always wins. The highest absolute throughput came from the services, with large machines and several copies [@blinowski2022, p. 20369-20370]. If your load exceeds what the largest machine can bear, the conclusion changes sides.
:::

An eighth study shows how the question changes the answer. Al-Debagy and Martinek compared the two forms of the same application in two ways. In the load test, they saw no important difference. In the one with many requests at the same time, the single piece delivered 6% more [@aldebagy2018, p. 1]. A defender of either side can cite the same paper without lying.

None of the eight measured what is promised most, which is faster teams. They all measure machines. For the main promise, another kind of study is needed.

## Velocity has been compared once, and the paper disagrees with itself
Saarimäki and others compared open projects that adopted microservices in their first year of life with similar projects in a single piece. They followed each one from 12 to 24 months of age and used as velocity the average time, in days, to close a recorded issue [@saarimaki2025, p. 9, 12]. The method is that of a cohort study, common in medicine: choose the groups by an exposure, follow both and allow for the known differences.

The result: they **found no statistically significant difference** between the 58 projects with microservices and the 207 without [@saarimaki2025, p. 1, 21].

Before you take that sentence to a meeting, read what it does not say. The authors calculated the **power** of the test, which is the chance of noticing an effect when it exists, and obtained 0.055 [@saarimaki2025, p. 22]. A test that ignored the data and announced an effect by lottery, 5% of the time, would have almost that power. The plan, published beforehand, asked for 394 projects on each side, or 246 with microservices and 983 without, to see a small effect [@saarimakiplano2023, p. 5]. The quality filters brought the sample down.

You can redo a simple version of the sum, with the approximation of the normal curve.

```python rodar
from math import sqrt
from statistics import NormalDist

normal = NormalDist()
Z = normal.inv_cdf(0.975)


def power(effect, cases, controls):
    error = sqrt(1 / cases + 1 / controls)
    z = effect / error
    return normal.cdf(z - Z) + normal.cdf(-z - Z)


def smallest_visible(cases, controls, target=0.80):
    error = sqrt(1 / cases + 1 / controls)
    return (Z + normal.inv_cdf(target)) * error


print(f"58 against 207: {power(0.20, 58, 207):.0%} chance")
print(f"394 against 394: {power(0.20, 394, 394):.0%} chance")
print(f"smallest visible effect: {smallest_visible(58, 207):.2f}")
```

Our sum is more generous than the authors', who simulated with the real data, which are very skewed. Even so, the chance of noticing a small effect was about one in four. With this sample, only an effect of 0.42 of a standard deviation, more than twice what was planned for, would show up four times in five.

::: debate What does this study allow you to say?
**"Microservices do not speed things up."** It does not allow that. Absence of proof with low power is not proof of absence.

**"Microservices speed things up."** Not that either. And here there is a surprise: the paper's own discussion states that the results **confirm** higher velocity in projects with microservices [@saarimaki2025, p. 30], and the conclusion repeats that they support the common belief [@saarimaki2025, p. 32]. That contradicts the abstract and the tables. Whoever reads only the section on implications will leave with the opposite of what the data show.

**"If the gain exists, it is not enormous in this kind of project."** That is what remains, with caution. A large effect would have had a good chance of appearing.

**Whom it applies to.** Open, young and active projects. The argument about waiting between teams, which is this lesson's motive, supposes many paid teams in one company. That case still has no published comparison that we found in this search.
:::

## Measuring twice may give two numbers
There is one more reason to distrust comparisons. Eismann and others tried to establish a performance baseline for a test shop made of services, the kind used to find out whether a new version got worse. They showed that getting reliable results in this type of application is not straightforward [@eismann2020]. Blinowski and colleagues saw the same thing from the other side: in the cloud, some runs gave worse throughput on a stronger machine, for an unknown reason [@blinowski2022, p. 20372].

Three precautions make an internal measurement defensible. Repeat it at different times and show all the runs, and not the best one. Compare arrangements of the **same cost**, as Blinowski did, and not of the same machine. And measure what the person feels, which is the time of the whole screen, in the worst tenth of cases as well as on average.

## After the fall, many pieces take longer to get up
Isolating failure is the promise that sounds best, and the experiment by Gan and others shows a side of it that surprises. The same social network, as a single piece and as services, was driven to breach its time target. The two breaches were noticed at the same instant. The single piece recovered with new copies and a rebalanced load. The version in services took longer, even with automatic scaling [@gan2019, p. 11].

The reason is instructive. The **busiest** place was not the culprit. A slow service at the back holds up whoever calls it, and the caller looks overloaded. The automatic mechanism enlarges whatever looks overloaded, which solves nothing, while the queues grow.

It is Jussara's seventh box seen from the inside. If you split, the trace of a request across services, the subject of [aula:otel], is no longer a luxury. Zhou and others recreated 22 real company faults in a test system and concluded that ordinary debugging improves with suitable tracing and visualisation [@zhou2021]. Without that, the first hour of every incident is spent deciding whose fault it is.

## Segment: 140 services, and the return told by those who returned
Segment received events and passed them on to more than a hundred destinations. With a single queue, one destination that was down delayed them all. The company created one service and one queue per destination, and the problem was solved: the failure of one no longer reached the others [@segment2018].

Then came the costs. Each destination got its own repository. Shared libraries were created to avoid repetition, and updating them meant testing and releasing dozens of services. When in a hurry, people updated only one. The versions drifted apart, until each service used its own. When the company began to bring the code together, another problem appeared: tests that failed for unrelated reasons. A change of an hour or two could take from days to a week. There were, on average, three new destinations a month, and operations grew along with them.

The company joined more than 140 services into one. The text measures the gain in improvements to the shared libraries: 32 while there were separate services, 46 one year later [@segment2018].

::: debate How much of the improvement came from joining?
**What supports the plain reading.** The pain was one of coordination, and it vanished with a single release.

**What changed at the same time.** The company replaced the queues with a new system, built for the purpose. It fixed one version of each dependency. And it recorded the traffic of the tests, which used to depend on outside servers: the whole suite went from up to an hour to milliseconds. A team that made only this third change, with the 140 services still in place, would improve a great deal too.

**What was lost, in its own words.** A defect in one destination can now bring them all down, and the in-memory cache became less effective.

**The number 46 against 32.** It counts improvements, and not value. There is no description of the size of each one or of the team in each period.
:::

The case works better as a lesson on the **cut** than on the style. A hundred and forty services did the same thing for different customers. They were not 140 business subjects. They were one subject, repeated 140 times. By this lesson's third condition, the original split already failed, although it had solved a real queueing problem.

## Four cuts that are born wrong
The Segment case is one of four cutting mistakes that recur. The examples are from the chain of clinics, and the classification is this lesson's.

**One service per noun.** Patient, appointment, dentist, room. It looks tidy, and almost no action fits in only one. Booking an appointment goes through all four. The sign is the word "fetch" in every contract.

**One service per layer.** One for the screen, one for the rules, one for the data. Every change crosses all three, in a row. It is the single piece with a journey in the middle.

**One service per copy.** One per clinic, one per insurer, one per destination. The code is the same, and the settings change. That calls for a list of settings, and not a list of programs.

**One service per enthusiasm.** Someone wanted to learn a new language. Two years later, that person has changed jobs, and the service has stayed. It seldom fails, and nobody knows how to update it.

The test for all four is the same as for the team with the slide: take last month's changes and see how many fit in one piece. Finding the boundary through the business is the subject of [aula:contexto2].

## Whose voice is in each story
Su, Li and Taibi searched for accounts of a return to a single piece and found 29 texts about **four** cases: Istio, a tool at Prime Video, Segment and InVision. Only one of the texts was academic. The Prime Video case alone yielded nine [@su2023, p. 2].

The Istio case teaches something the others do not. The parts of the control system were separate, with their own languages and teams, and they went out **always in the same version, on the same day** [@su2023, p. 3]. This lesson's first condition did not hold. The full premium was paid, and the only thing it buys went unused. The test for your system fits in one question: **when was the last time one of your services went live alone?**

The review also shows why you should go to the source. It says that, at Segment, it was the microservice architecture that caused one destination to delay all the others [@su2023, p. 4]. The company tells the opposite: that delay existed with the single queue, and splitting solved it [@segment2018]. The reasons for going back were different. A slip like that, once copied, becomes a "known fact".

Four cases do not make a trend. They make a conversation repeated many times. And the most repeated one calls for extra care: the reduction of more than 90% in infrastructure cost applies to **one** monitoring tool, and part of the old cost came from passing images through storage between components, with an orchestrator that reached its limit at around 5% of the expected load [@su2023, p. 3]. The company's original text was no longer at the address cited when we prepared this lesson, on 29 December 2026. The address opens a corporate page. So we tell the case through the review, and not through that text.

Before using a story in a decision, ask who gains from it.

| Who tells it | What tends to appear | What tends to vanish |
|---|---|---|
| company that adopted | speed, autonomy, hiring | the cost of the platform and the years of transition |
| company that went back | relief, simplicity, savings | what the split had solved before |
| supplier of cloud or tools | scale, automation | the monthly bill and the way out |
| consultancy | method, maturity | the projects that stopped halfway |
| laboratory research | time and machine | people, on-call and years of use |

There are also those who tell nothing. The company that tried, suffered and carried on with 80 services because it had no energy left to go back rarely publishes a text. Both ends speak, and the middle is silent.

## Debt went down, in the measure people knew how to take
An Italian company with 50 developers took five processes out of an accounting system with 280 thousand lines. Lenarduzzi and others followed more than four years of the code. Each new service made technical debt rise for a while. Afterwards, it grew 90% more slowly than before [@lenarduzzi2020, p. 39-40].

It is one of the few long studies, and the result favours splitting. Three reservations keep it in place. It is a single case. The teams **reorganised** parts of the code as they extracted it and reused most of it, without rewriting everything [@lenarduzzi2020, p. 30]. Tidying of that kind reduces debt, together or apart, and the study does not separate the two effects. And the tool used counts problems inside each program. The debt that lives **between** services, such as contracts without an owner, repeated data and order of release, does not appear to it.

People who work on these systems notice the blind spot. Bogner and others interviewed 17 practitioners from ten companies in Germany on how they keep services open to change. Fourteen named the same code analysis tool as central [@bogner2019, p. 7]. And eight said that it became much harder to assess the whole. One of them summed it up: they do well with each service and are behind on everything that crosses the boundary between them [@bogner2019, p. 9]. The measure follows what the tool can reach, and the risk has moved elsewhere.

## What people say they have gained
The style's defenders have an argument that machine tests do not answer. In the survey by Xiang and others, 88.24% of people were satisfied with parallel development, the highest rate among six benefits. The lowest was flexible and automatic scaling, at about 49% [@xiang2021, p. 5-6].

Take the first number seriously. People who work on these systems feel that teams get in each other's way less, and that is the motive for splitting. Take seriously, too, what it is not: it is the opinion of 51 people who chose to answer, about the system they helped to build. The only study with a comparison that we found, Saarimäki's, saw no difference and had little chance of seeing one.

The second number is a warning for proposals. **Scale is the most advertised benefit and the least satisfied.** Whoever splits in order to scale has to put the automation in the budget.

Nineteen architects interviewed by Baškarada and colleagues disagreed even on **when** to adopt the style [@baskarada2018]. If experienced specialists disagree, quick certainty in your meeting is a bad sign.

## In Brazil, an empty column and a list of reasons not to go
A dissertation at the University of Brasília proposed a migration method and tried it on the staff selection system of a military organisation. The new services went through a load test: 149 requests per second, average latency of 99 ms, no errors. In the table, beside those numbers, the column for the old system is **empty**. The organisation did not authorise the test on it [@lopes2021, p. 77].

The author says so in plain words, which is to his credit. But the text around it concludes that performance was satisfactory and that services are a possible strategy to improve it. Perhaps. The table does not say. **Whenever someone shows the number for the new, ask for the number for the old, measured in the same way.**

The same dissertation has the most useful list we found for Monday. Do not adopt because of popularity; nor because it worked at Netflix; nor if the current system does the job; nor if it does not solve your problem; nor without a capable team; nor without the support of senior management [@lopes2021, p. 82].

On the favourable side, Justino reported the migration of systems at the tax department of the state of Rio Grande do Norte. In September 2017, requests to the new system leapt from 652 thousand to 3.9 million a month, and the average response time stayed around 200 ms [@justino2018, p. 73-74]. It is a good result, measured in real use. The table gives requests, time and users of the new system, month by month. It gives neither the old system's time nor the cost.

There are positive signs from people who lived through the change. Luz and others report a two-year process in three government institutions and heard 13 practitioners from them. They describe less development time and less risk at release, and also a greater need to automate release and monitoring [@luz2018]. Becker, at the Federal University of São Carlos, compared the two scenarios in a management system from a company in the south of Brazil, sold in versions per customer. The gain appeared mostly in adaptive changes [@becker2019]. Of these two works, we read only the abstracts.

Together, these reports show what to ask of a national account: before and after, in the same measure, with the bill. In 2025, Medeiros started from another gap, the lack of clear guidance on which activities and records are essential for migrating, and proposed a process that each organisation adapts [@medeiros2025]. A process like that is a good place to demand the measurement of the old before starting.

## Every copy of a piece of data is one more place to correct, protect and delete
This lesson recommended keeping a copy of what is read, to take a service out of the row. The advice has a cost that does not show up in performance. Anselmo's phone number, which lived in one table, now lives in booking, billing and alerts.

Brazilian law gives people the right to ask for wrong data to be corrected and, under defined conditions, deleted [@lgpd, art. 18]. Health data is sensitive, with stricter rules [@lgpd, art. 5 and 11]. Whoever processes the data must protect it against improper access [@lgpd, art. 46]. To the law, it does not matter how many boxes the system was divided into. To whoever complies with the law, it matters a great deal.

The sum has the shape of the row. Suppose that deleting an item in each place fails silently 1% of the time, with no link between the places. With one copy, something is left behind in 1% of requests. With five, in $1 - 0.99^5 = 4.9\%$. And this defect brings nothing down, so nobody is woken by it.

Three habits hold the problem. Copy **only the fields** you need: alerts does not need the reason for the appointment. Give each copy a written **expiry date**, so that it disappears by itself. And keep a **list of where each item of data lives**, checked when a service is born. If nobody can write that list today, with a single piece, splitting will make it worse. What the law requires in your case is a question for whoever looks after data protection in the organisation.

## Why so many people went in the same direction
If the evidence is so uneven, why did the style spread? Part of the answer is that it solves a real problem for large companies. Another part comes from sociology.

In 1983, DiMaggio and Powell described three forces that make organisations in the same field alike: pressure from those with power over them, imitation when there is uncertainty, and the shared training of professionals [@dimaggio1983]. All three fit here, in a reading that is this lesson's.

- **Pressure.** A contract or a tender asks for "microservice architecture", without saying what for.
- **Imitation.** Nobody knows how to measure in advance what will work. Copying an admired company seems safer than defending a choice of your own. If it goes wrong, many others will have gone wrong together.
- **Training.** Applicants for a job have read the same books, and the CV rewards the word. The person who proposes keeping one well-ordered piece may look out of date.

Blinowski and colleagues open their own paper with that suspicion: expecting, in a smaller company, the benefits reported by Netflix, Amazon and Uber may be an illusion [@blinowski2022, p. 20357]. And the same force acts in the opposite direction. After 2023, "going back to the monolith" also became a fashion, resting on four cases. Imitating the return is as poor an argument as imitating the departure.

The antidote is cheap: ask for the proposal to be written **without naming any other company**. If a reason remains, it is yours.

## When splitting is the right decision
A lesson on when not to use something owes the reader the other side. The sum changes when some of these conditions come together.

- **Many teams that already wait for each other.** The model's break-even is close to seven, with the lesson's numbers. With forty teams, staying together is the expensive choice.
- **A platform in place.** Creating a service takes hours, with pipeline, alerts and template. Fowler makes this a prerequisite: a new machine within hours, basic monitoring and rapid release. Without that, do not start [@fowler2014prereq].
- **Parts of a different nature.** One transforms video; another stores customer details. Together, the first takes the air from the second.
- **A risk that needs a wall.** Card or health data in a small service reduces what the auditors have to look at.
- **A failure that must not spread**, in a part nobody needs to wait for.

In all of them, the boundary has to be **stable**. Getting a boundary wrong inside a program costs an afternoon. Getting it wrong between services costs contract, data and release. If the boundary moved twice in the last six months, it is not time yet.

## Who pays and does not vote
Splitting is usually proposed by those who design and approved by those who sign. Whoever carries the fifth part of the price, that of on-call, is rarely in the room. Nor is the family that has dinner with one person missing because service 9 woke up.

There is a quieter part: energy. In the study of environmental models, the most common way of coordinating, in which each part keeps asking whether there is work, was what spent most in several cases [@rowley2026, p. 5]. Twelve idle services with two copies each consume all month long in order to wait.

And there are those who lose power. In a single piece with one owner, the person who knows everything has a lot of say and cannot take a holiday. Splitting may be a gesture of internal justice. It may also be used for the opposite: giving each team a service and no decision, and calling it autonomy. Ask what each team will be able to **refuse** after the change.

## The on-call duty went with the service, and nobody signed
A company that runs parcel lockers, the kind found in blocks of flats and stations, separated the opening of the doors into a service of its own. Saulo's team, of eight people, did the work in four months, did it well, and was praised at the all-staff meeting. The following Monday it moved to another project. The service stayed with Quitéria's team, which looks after the equipment and has three people. The company, the people and the numbers in this scene are fictional.

Compare the rotas.

| | Before, in the team of eight | After, in the team of three |
|---|---|---|
| Weeks on call per person, per year | 6.5 | 17.3 |
| Night calls, per month | 9 | 14 |
| Calls per person, per month | 1.1 | 4.7 |

The drawing of the split showed the arrow between two systems. It did not show that a person would go from one week on call in every eight to one in every three. When Quitéria asked who had decided, the answer was "the service is about equipment, so it is yours". It was logical, and nobody had asked her.

### What each person is defending
Saulo heard "split it by June" and delivered. The new project has a date, and going back to answer for the old one feels like a punishment for having finished. Quitéria is not refusing the service. She is refusing to find out how it works at three in the morning. Damião, on her team, has a small child and has already asked to leave the rota. Fausto, who manages both, counted the project as closed on release day, because that is how the company's board counts.

Norbert Semmer and colleagues give a useful name to what Quitéria feels. **Illegitimate tasks** are those a person thinks should not fall to them, because they are unnecessary or because they fall outside the role. In three Swiss studies, they went with more resentment towards the organisation, even after allowing for other problems at work [@semmer2015]. Larger studies, published in 2025 with 1,734 and 1,037 people, found a stronger link for tasks outside the role than for unnecessary ones. The part that follows each person over the months confirmed only some of what was expected [@stein2025]. Of this last one we read the abstract.

All of them rest on what people report, and none deals with software on call. We use the idea to ask a question, and not to make a diagnosis: what would make **this** duty legitimate for the person who receives it? Quitéria answered without hesitating: having been consulted, having the authority to change the service and having people.

### The negotiation
Quitéria arrived with a request: "take it back". Saulo replied: "we can't". Fausto nearly closed the meeting there. What opened the conversation was the list of the 14 calls, read one by one. In ten, nobody was waiting: it was a battery alarm that could ring in the morning. In four, somebody was standing in front of a closed door.

The agreement had four parts:

1. The ten alarms move to 8 a.m., with Fausto's written acceptance. If a battery runs out overnight because of that, the decision was his.
2. For 90 days, the rota belongs to both teams together. With eleven people, each does less than two weeks in that period.
3. At the end, Quitéria takes the service if calls with someone waiting are at four a month or fewer and if she has fixed at least two on her own.
4. If not, the period is not extended: the company hires, or the opening goes back into the old piece.

The price was Saulo's. The new project slipped by three weeks, and he had to explain a delay that was not his fault. The alternative, leaving it with Quitéria, delayed no project at all. It only wore out three people in silence, until one of them resigned, and then the cost would appear on another sheet.

Rest, standby and on-call pay have rules of their own, and the people department answers for them, with the legal team. An agreement between teams does not replace that.

::: exercicio The line missing from the proposal
Your team is going to separate a billing service that another team will look after. Write the "who answers afterwards" section of the proposal, in up to seven lines.
:::
::: solucao
One version: "The service goes to the billing team, which has four people. Today each of them is on call every eight weeks, because we share the rota with you; afterwards, it would be every four. We asked the team on Tuesday, and the answer was: they accept, if they can change the service without asking us and if alarms with no customer waiting are left for the morning. For 60 days the rota is joint. The handover happens once they have solved three calls without us. This costs our team about two weeks of work, already included in the date. If the condition is not met in 60 days, the service stays with us."

**Marking, from 0 to 5.** Shows the effect per person, and not the total number of calls (1). Brings the other team's answer, and not a guess about it (1). Puts the cost of the handover on whoever separates (1). A handover condition that can be checked (1). Says what happens if it fails (1).
:::

**One step up.** A principal does not approve a design that splits a service without the rota on both sides, before and after. A director looks at the praise in the all-staff meeting: she applauded the release, and the release was half the work. As long as "done" means "live", every fast team will leave an on-call duty to a quiet one. A small change does more than a speech: the project only counts as delivered when the people who kept it say that they have it.

# agora
## Exercises, from the network journey to a decision with conflicting data
::: exercicio 1. The hidden loop
The clinics' billing screen shows 50 bills. For each one, the billing service asks records for the patient's name and another service for the insurer's. Each round trip takes 2 ms, and the calls are made one after another. How much of the time is journey alone? Propose two changes and redo the sum.
:::

::: solucao
There are $50 \times 2 = 100$ journeys, or 200 ms.

*Ask in a batch.* One call with all 50 patients and one with the insurers: 2 journeys, 4 ms. It changes the contract of both services, which now accept lists.

*Keep a copy.* Billing stores name and insurer when the bill is created: 0 journeys. The name may become out of date, which is usually acceptable, and even desirable, in a document that records a moment.

Making the calls at the same time helps with the time and not with the number: there are still 100 journeys occupying the other services.
:::

::: exercicio 2. Who is required?
A fictional shop has catalogue, price, stock, recommendation and review services. Each is up 99.8% of the time. Today the product page opens only with all five. Work out the availability. Then choose who may be missing and redo it. Give the worst case without assuming independence.
:::

::: solucao
With five: $0.998^5 = 99.0\%$. The worst case is $1 - 5 \times 0.002 = 99.0\%$. In a month of 720 hours, that is about 7 hours down.

Recommendation and review may be missing without preventing a purchase. Stock can be shown with a warning and checked at payment. That leaves catalogue and price: $0.998^2 = 99.6\%$, about 3 hours.

Price deserves discussion. Showing a price stored an hour ago keeps the page up and creates a promise. Whether the shop honours the old price is for the business to decide, and not for the technology team.
:::

::: exercicio 3. The margin, proved
A load $R$ is divided into $n$ equal parts, with the rule $r + \beta\sqrt{r}$. Show that the **proportional** cost of splitting is higher for small systems. Work it out for $\beta = 2$ and $n = 4$, with $R = 4$ and with $R = 400$.
:::

::: solucao
The increase is $\beta\sqrt{R}(\sqrt{n}-1)$, and the joint total is $R + \beta\sqrt{R}$. The ratio is

$$ \frac{\beta\sqrt{R}(\sqrt{n}-1)}{R + \beta\sqrt{R}} = \frac{\beta(\sqrt{n}-1)}{\sqrt{R} + \beta}. $$

The numerator does not depend on $R$, and the denominator grows with it. So the ratio falls as $R$ increases. $\blacksquare$

With $R = 4$: $2 \times 1 / (2 + 2) = 50\%$ more. With $R = 400$: $2 / (20 + 2) = 9\%$ more.

It is the formula version of "the scale of those who invented it is not yours". The same decision, in a system a hundred times larger, costs five times less in proportion.
:::

::: exercicio 4. Break-even with your numbers
A company has 9 teams. Measured: 6 hours a month lost per pair of teams; 2 services per team; 10 hours per service; 40% of changes would go on crossing. Does the split pay? What would you measure better before answering?
:::

::: solucao
Break-even is $1 + \frac{2 \times 2 \times 10}{6 \times 0.6} = 1 + 11.1 = 12.1$ teams. With 9, stay together.

Check it with the totals. There are 36 pairs, 216 hours of waiting, of which the split removes 60%, or 129.6. Running 18 services costs 180. It is about 50 hours short of breaking even.

The most fragile number is the 6 hours per pair. It assumes that all pairs get in each other's way equally. If almost all the waiting is between three teams, separate **what those three share** and leave the rest. The second number to check is the 40%, which depends on the proposed cut and should come from the history of changes.
:::

::: exercicio 5. The study that found nothing
In a meeting, someone projects: "Research on 60 projects proves that microservices do not change velocity". The study compared 20 projects with microservices and 40 without, and found no significant difference. With the lesson's approximation, what is the smallest effect it would notice 80% of the time? Write the sentence that should be on the slide.
:::

::: solucao
The standard error is $\sqrt{1/20 + 1/40} = 0.274$. The multiplier is $1.96 + 0.84 = 2.80$. The smallest visible effect is $2.80 \times 0.274 = 0.77$ of a standard deviation, close to what is usually called large.

An honest sentence: "A small study found no difference. It would have had a good chance of noticing only an almost large effect, so a small or medium gain remains possible".

It remains to ask what was called velocity, where the projects came from and whether the study's plan was published before the data. The last question matters because a registered plan prevents choosing, afterwards, the measure that worked.
:::

::: exercicio 6. Qualifying examination: the credit union
A fictional credit union has 4 teams and a single system. The proposal is to split it into 9 services within a year. The file contains:

- In six months, 11 releases were ready and waited 8 days on average. In 9 of the 11, what held them up was the test suite, which takes 5 hours and fails for unrelated reasons one time in three.
- The loan simulation module uses 70% of the processor between 11 am and 2 pm.
- The cloud supplier presented a case with "90% savings".
- The auditors ask that card data, today in the same database, have separate access by December.
- Three people are on call. One has asked to leave the rota.
- The technology director took office two months ago and came from a company with 300 services.

Write the recommendation on one page: what to do, in what order, what to turn down, what is still unknown and what would change your mind.
:::

::: solucao
**A defensible answer.**

*First, the tests.* Nine of eleven waits come from them, 82%. Splitting into nine services does not repair tests that fail for unrelated reasons, as Segment itself found out. Repairing the tests costs weeks and gives back most of the 8 days.

*Then, one split with a reason of its own: cards.* There is a deadline, an outside demand and a wall that makes sense. It is a single piece, with its own data.

*Next, measure the simulation.* It uses processor, and the rest probably does not. It is a candidate to leave. First, try more copies of the whole system between 11 am and 2 pm and compare the bill.

*What I turn down.* Nine services in a year, with three people on call and one on the way out. I also turn down the "90%", until I see what was measured, in which system and by whom.

*What is missing.* Which changes would cross the nine services. The monthly cost per service in this team. Who would answer in the small hours.

*What would change my mind.* Tests repaired and, three months later, waits still above 3 days, now caused by dispute between teams. Then the split attacks the right cause.

*About the director.* Her experience is valuable evidence and comes from another size. A good question for her, with no irony: what platform did that company have when it went past its first twenty services?

**Marking criteria (10 points).**

| Criterion | Points |
|---|---|
| identifies the tests as the main cause, with 9 of 11 | 3 |
| separates cards because of the deadline and protection, and not for style | 2 |
| proposes a cheap alternative for the simulation and a measurement | 1 |
| treats on-call as a real limit | 2 |
| turns down the supplier's number with the right question | 1 |
| says what would change the decision, with a value | 1 |

An answer that keeps everything together can also do well, as long as it settles the auditors' demand. One that accepts the nine services has to explain who is on call and why the tests would stop failing.
:::

## A small piece of research: how many hours does it take to keep a service up?
**Question.** How many hours a month does a service consume without gaining a new feature, and what makes that number vary?

**Why it is worth doing.** The figure of 14 hours in this lesson is made up, and the whole decision turns on it. In this search we did not find a study that measured it across several companies.

**Data.** Two months of records in three to five teams that agree to take part, with permission from the company and the people. Record by service, never by person.

**Method.** Classify each task into five types: update, alert, certificate and access, pipeline, on-call. Add them up by service. Compare new and old services, with and without a standard template, heavily and lightly used.

**Pilot.** One team, two weeks, two people classifying the same tasks to measure agreement.

**Threats.** Writing down time changes behaviour and is tiring. A month with a serious incident distorts the mean: show the median too. Teams that agree to take part may be the best organised.

**What would change the conclusion.** If the cost hardly depends on the number of services, because the platform absorbs everything, this lesson's fifth part of the price, that of people, loses force, and the decision turns on data and failure instead.

# lembrar
## What is firm and what is an educated guess
| Claim | Type of support |
|---|---|
| required services in a row reduce availability, with or without independence | proof |
| dividing the margin never reduces the total of machines, for similar loads | proof, about an approximate rule |
| small talk between services costs time | several measurements, in the same direction |
| with a small load and equal cost, the single piece delivers more | one controlled study, with two services |
| separate teams work better in parallel | declared satisfaction, with no comparison |
| microservices shorten the time to close an issue | one comparison, in open projects: no difference, with very low power |
| going back to one piece saves money | four cases, told by those who went back |
| a service costs 14 hours a month | a number made up for the lesson |

## Today's debate: a third way out
For years, the choice was presented as a pair. Ghemawat and others propose separating two decisions that used to be glued together: you write a single program, divided into components, and **at release time** you decide what runs together [@ghemawat2023, p. 110-111]. In the prototype, there are two gains that are often counted as one. Changing the data format and the transport, with everything still apart, took the median from 5.47 to 2.66 milliseconds. Joining the eleven components in the same process took it from 2.66 to 0.38 [@ghemawat2023, p. 114-115].

Research at the University of São Paulo tried a modest version of the idea with ordinary tools: putting several services in the same container. Buzato compared a demonstration shop with one service per container and with all eight in one, in the cloud, with automatic scaling of copies. With few users, **separate** came out cheaper: an estimated 171 dollars a month, against 201. With a medium or high load, **together** cost 7% to 8% less. Under high load, together served 99.5% of requests, against 91.8% [@buzato2025, p. 49, 52]. Without automatic scaling, too much joining brought contention for resources [@buzato2025, p. 66]. It is a test application, with eight services. The message is that the best grouping **changes with the load**, so it is worth keeping it open to review.

If the idea catches on, much of this lesson moves elsewhere: network and margin become a deployment setting. People and data do not. The team still needs to know what is its own, and two parts with common rules still need a transaction. The group itself points to what remains open, how to live with data written by different versions [@ghemawat2023, p. 114]. What is new in this line, and its limits, is in [aula:modular].

## Open problems
::: aberto The velocity of teams, measured with a comparison
It is the central promise, and the only comparison we found had a power of 0.055 [@saarimaki2025, p. 22]. **Method:** follow, in one company, pairs of similar areas in which one splits and the other only puts modules and pipeline in order, with the time between request and use as the measure. **Threat:** the company splits first where it hurts most, and what hurts most tends to improve in any case. **What would change the conclusion:** a clear gain from splitting even when the other area received the same investment.
:::

::: aberto The debt that lives between services
Lenarduzzi and others measured the debt inside the code [@lenarduzzi2020]. What is missing is a count of contracts without an owner, repeated data and old versions that nobody switches off. **Method:** define three counts, apply them for a year to open systems and compare them with the effort of changing a rule that crosses services. **Threat:** open projects rarely have the full operation. **What would change the conclusion:** counts that predict no effort at all.
:::

::: aberto Doing research with systems of the right size
Winchester and others show that common research assumptions diverge from what is seen in production at Alibaba [@winchester2025, p. 1]. The problem has a mirror image: the giants' numbers do not describe the company with twenty services either. **Method:** publish anonymous traces of medium-sized systems, measured in the same way. **Threat:** few medium-sized companies agree. **What would change the conclusion:** a similar picture at both scales.
:::

## A sheet for the next meeting
1. Which pain does splitting solve? How many times did it happen in the last six months?
2. What cheaper thing has already been tried?
3. How many hours a month does it take to keep a service up **here**? Who recorded them?
4. Which parts have to be up for the main operation? How many will there be afterwards?
5. Which rule cannot be broken even for a minute? Does it stay whole on one side?
6. Of the last twenty changes, how many would fit in a single piece of the proposed design?
7. Who answers at three in the morning? Is that person in the room?
8. Which **one** piece leaves first, and which number would say that it went wrong?

If answers 1, 3 and 6 do not exist, the meeting is not yet about architecture. It is about measuring.

## What would make this lesson change its mind
Three things. A study with a comparison showing small teams delivering better with many services, without a platform in place. A large, measured fall in the fixed cost per service, for ordinary companies. And tools that give back the transaction between services at a cost similar to that of a single database.

For now, the position is this: **start with one well-divided piece, take out the first part for a measured reason, and prefer the one nobody needs to wait for.** If the next step is to announce instead of calling, go on to [aula:eventos]. If it is to compare styles with criteria and weights, to [aula:matrizestilo].
