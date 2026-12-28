# ideia
## An acronym is useful only if someone acts differently because of it
In the first pass, a single number, 99.35%, crossed four desks. Yara measured, Bento held back a launch, Sílvia opened no case, Noel was left without an answer. What separates the acronyms is not in the number. It is in **who gets up from their chair** when it changes.

::: definicao The five acronyms by their decision, in this lesson
**SLI**, service level indicator: the measure, with numerator, denominator and window in writing. Alone, it tells nobody to do anything.
**SLO**, service level objective: a condition on the SLI, with an **inward** consequence. If it fails, the team changes priority.
**SLA**, service level agreement: a condition on an SLI, with an **outward** consequence, agreed with another party.
**KPI**, key performance indicator: a measure of the business with a limit, an owner and an action.
**OKR**, objective and key results: a change with a start, a target and a deadline. When it ends, it comes off the wall.
:::

The definitions are this lesson's own and rest on texts you can open. Google's book on running services defines the SLI as a carefully defined measure of some aspect of the service, the SLO as a target value for that measure, and the SLA as a contract, explicit or implicit, with consequences [@sre2016]. It offers a short test to separate the last two: **what happens if the target is not met?** If there is no explicit consequence, you are almost certainly looking at an SLO [@sre2016].

The neighbours look after the rest. The distinction between metric, KPI and OKR is in [aula:kpi]. How to build an SLO and alert on it, from the inside, is in [aula:slo]. The clauses of a contract, with its internal agreements, are in [aula:sla]. What fits inside each number of nines is in [aula:noventanove]. What stays here is the question left over between them: given a number and a meeting, **which decision does it authorise, and whose?**

## The same name holds different promises
Anyone who studies this subject trips first over the vocabulary. The authors of Google's book themselves warn, in a note, that most people say "SLA" when they mean SLO, and that a real SLA violation may end in a court case for breach of contract [@sre2016]. See how four serious documents use the same words:

| Document | Word used | What it carries there |
|---|---|---|
| Google's operations book | SLA | SLO plus consequence; usually a business and legal matter [@sre2016] |
| Article by Mogul and Wilkes, also from Google | Internal SLA | It exists, with an internal consequence, such as a bonus or a flood of alerts [@mogul2019, p. 137] |
| Amazon's page for its S3 service | Service commitment | "Commercially reasonable efforts", with a credit on the bill if it fails [@s3sla] |
| Central Bank of Brazil's timing manual for Pix, the instant payment system | ANS, the Portuguese for SLA | Targets that the regulator sets for participants, and also those it takes on itself [@pixtempos, p. 7, 26] |

None of the documents is wrong. Each is written for one relationship: between teams, between supplier and customer, between regulator and regulated. The mistake appears when the word travels from one relationship to another and takes the wrong consequence with it. Bento hears "we violated the SLA" and thinks of a difficult week. Sílvia hears the same sentence and thinks of money.

There is also a small and revealing quarrel over "KPI". Google's workbook says that, without a commitment to decide by it, an SLO becomes "another KPI", a number for reports [@workbook2018]. There, KPI means a number nobody uses. In [aula:kpi] it is the opposite: a KPI is the number that makes someone act. The two texts agree underneath. **A number with no decision is decoration, and each community insults decoration with the other one's acronym.**

## Every service promise is born of a reasonable mistrust
Why write down a number instead of trusting? Jeffrey Mogul and John Wilkes explain the existence of the SLA through economics. Those who sell cloud services want to charge little and, to do so, share the same machines among many customers. Those who buy want predictability. The interests pull in opposite directions, and the buyer cannot see what the seller does inside. This is the **principal-agent problem**: someone decides on behalf of another person, who bears the result and does not see the effort. The agreement exists to realign the two [@mogul2019, p. 136].

From this comes a consequence that the authors draw and that almost no contract respects: buyers should not depend on the seller's report to know whether the promise was kept. They should prefer measures they can check on their own [@mogul2019, p. 138].

The second idea comes from Oliver Hart and John Moore, in 2008. For them, a contract does more than divide money. It becomes a **reference point** for what each side feels entitled to. A party who receives less than they believe is theirs tends to deliver with less care [@hart2008, p. 1-2]. The translation to services is this lesson's: the number you sign changes what people consider fair. A service at 99.2% looks excellent to someone who signed 99.0%, and looks like betrayal to someone who heard "always on" in the sales presentation. The feeling is born of the promise, not of the service.

## Promising effort or promising a result: the law has argued over this for a century
"Commercially reasonable efforts" and "the discount is applied on its own" are two species of promise, and lawyers in the civil law tradition have names for them. Under an **obligation of means**, what is owed is diligence: acting with care, even if the result does not come. Under an **obligation of result**, what is owed is the promised advantage, and without it the debt is not settled. Taarik Castilho tells, in a dissertation at the University of São Paulo, how the distinction became famous with René Demogue's treatise, in France, and spread from there, always strongly contested [@castilho2011].

The contest goes on. In a doctoral thesis at the Pontifical Catholic University of São Paulo, Felipe Caon recognises that most Brazilian jurists and courts use the division, for example to decide who has to prove fault. And he argues that it was imported uncritically, has no objective criterion and does not fit Brazilian law [@caon2023]. We read the abstracts of both works, not the full texts.

For Ticket Now's sheet, the legal dispute stays with Sílvia. What serves everyone is the question beneath it: **if it fails, who has to prove what?** An SLA with a number and an automatic discount behaves like a promise of result. A text that promises "best efforts" forces the customer to argue about the effort of someone they cannot see, and brings back the principal-agent problem the agreement was supposed to solve. The bridge between the law and the service is this lesson's.

## Seven questions before you christen a number
A proposal from this lesson, for when someone says "that is an SLA of ours":

1. What fraction is it? What is on top, and what is underneath?
2. Over what window: four rolling weeks, a calendar month, a quarter?
3. Who measures, and who can check?
4. What happens if it fails?
5. With whom: the team itself, another department, a customer, a regulator?
6. Is the consequence automatic, or does someone have to ask?
7. Who can change the number, and after telling whom?

The first four define the SLI and the condition. The fifth chooses the acronym. The sixth and seventh separate a promise from an ornament. The lesson returns to the seven with real documents.

```svg alt="Four steps going up. SLI: nobody acts. SLO: the team acts. SLA: the company owes something. KPI: the board changes course. Each step shows who gets up" legenda="Read from the bottom up. The measure is the common floor. What changes on each step is who has to act, not how precise the number is."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="382" y="24" font-size="15" fill="#a9b7c6" text-anchor="end">who gets up</text><rect x="12" y="196" width="376" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="225" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">SLI</text><text x="74" y="225" font-size="15" fill="#e6edf3" text-anchor="start">measures</text><text x="376" y="225" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">nobody</text><rect x="32" y="142" width="356" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="46" y="171" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">SLO</text><text x="94" y="171" font-size="15" fill="#e6edf3" text-anchor="start">changes the priority</text><text x="376" y="171" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">the team</text><rect x="52" y="88" width="336" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="66" y="117" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">SLA</text><text x="114" y="117" font-size="15" fill="#e6edf3" text-anchor="start">creates a debt</text><text x="376" y="117" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">the company</text><rect x="72" y="34" width="316" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="86" y="63" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">KPI</text><text x="134" y="63" font-size="15" fill="#e6edf3" text-anchor="start">changes the course</text><text x="376" y="63" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">the board</text></svg>
```

# imagine
## Where the bus is right and where it misleads
**Where it is right.** The watch at the stop, the depot's agreement, the city's contract and the council's interest are four conversations about the same buses. The depot agrees on 95 in every 100, and the contract asks for less. That distance is time to change the rota before the penalty.

**Where it misleads.** In the analogy, everyone uses the same watch and counts the same buses. In real life, the depot counts departures, the city counts arrivals, and those who wait count minutes on their feet. If the three count different things, the distance between 95 and the number in the contract protects nobody. The part that shows the meeting works this out, and finds a depot in the green with a broken contract.

**What it hides.** A hundred buses all look alike. The one at 5.40 am, which carries the people who open the hospital, counts as one in a hundred. If it fails every day, the depot still has 99 out of 100. And there is someone who is not in the sum: the person who gave up on the route a month ago and now gets a lift. By the watch at the stop, she was never late.

# preveja
## The gap looks like a percentage, and it is a length of time
Between the 99.5% target and the 99.0% contract there is half a point. Almost everyone reads that as "a little slack". Ask something else: if everything stops now, **how long** does the team take to go from one limit to the other?

At Ticket Now, half a point is 1,000 failures. Suppose that Friday evening has five times the average traffic, and the small hours one tenth. With the whole service down, the 1,000 failures arrive in about **40 minutes** on Friday and in more than **33 hours** at night. The same gap, in the same contract, is worth half a football match or a whole weekend.

That changes the useful question for Yara. Instead of "is our target tighter than the contract?", she asks: "if the warning goes off on Friday at 8 pm, can anyone act within 40 minutes?". If the answer is no, the gap exists on paper. The traffic figures are invented; the full sum appears in the next part.

## Three nines are rarer than the brochure suggests
Try to predict this. Of 32 famous internet services, from email, video and chat to shops and cloud, how many went above 99.9% of time up, averaged over the years?

Haryadi Gunawi and colleagues read 1,247 news stories and public accounts of 597 outages between 2009 and 2015. On the yearly average, **25 of the 32 did not reach 99.9%**. In the worst year of each, 10 did not even reach 99% [@gunawi2016, p. 4].

The method has two limits that the authors point out themselves. They see only what became news, and so they treat the figures as a minimum. And a popular service becomes news more readily [@gunawi2016, p. 3-4]. The period has also passed. The lesson that remains is not about today's services. It is about a habit: whoever writes 99.9% in a contract ought to ask in which year, and by which measure, that has ever happened.

## The satisfied customer is not the one who never had a problem
Another common prediction: satisfaction falls when the service fails, and that is that. Maxwell Carvalho, in a dissertation at the University of Brasília, examined the satisfaction survey that Aneel, Brazil's electricity regulator, carries out with consumers across the country. In the 2020 edition, average satisfaction was 68.9 among those who reported no problem and 45.6 among those who did [@carvalho2022, p. 79].

So far, as expected. The surprise is in the next step. Among those who had a problem and gave **the solution** a 9 or 10, satisfaction was no different from that of people who never had a problem. But that group was small: 7.42% of people. The solution was terrible for 32.5% [@carvalho2022, p. 80].

```svg alt="Two satisfaction bars: 68.9 for those who reported no problem and 45.6 for those who did. Below, 7.4% gave the solution 9 or 10 and 32.5% found it terrible" legenda="At the top, satisfaction from 0 to 100. At the bottom, what happened to those who had a problem. People given an excellent solution went back to the level of the first bar, and they are few."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">Average satisfaction</text><text x="16" y="60" font-size="15" fill="#e6edf3" text-anchor="start">no problem</text><rect x="124" y="40" width="207" height="28" rx="4" fill="#34d399"/><text x="338.70000000000005" y="60" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">68.9</text><text x="16" y="96" font-size="15" fill="#e6edf3" text-anchor="start">a problem</text><rect x="124" y="76" width="137" height="28" rx="4" fill="#fb8b8b"/><text x="268.8" y="96" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">45.6</text><path d="M16 122H384" stroke="#334155" stroke-width="2"/><text x="16" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">Mark given to the solution</text><text x="16" y="180" font-size="15" fill="#e6edf3" text-anchor="start">9 or 10</text><rect x="124" y="160" width="37" height="28" rx="4" fill="#34d399"/><text x="169.0" y="180" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">7.4%</text><text x="16" y="216" font-size="15" fill="#e6edf3" text-anchor="start">terrible</text><rect x="124" y="196" width="162" height="28" rx="4" fill="#fb8b8b"/><text x="294.5" y="216" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">32.5%</text></svg>
```

::: limite What this survey supports
It is a snapshot, with answers from the people themselves. The author warns that the wording of the question does not allow a conclusion about cause [@carvalho2022, p. 82]. It may be that more satisfied people give better marks to everything. The figures support a strong hypothesis, not a law.
:::

Take the hypothesis to Yara's meeting. The SLI counts failures. It does not count **how the failure ended**. Two months with 1,300 failures may be opposite months: in one, the ticket was reissued in two minutes; in the other, the person missed the bus and waited eleven days for the money. None of the five acronyms on the sheet sees the difference, unless someone creates a measure for the repair.

## Those who deliver too much also go wrong
The last prediction seems beyond doubt: a service better than its target is always good news. Google had an internal coordination service, Chubby, that almost never stopped. Teams began to build on it as if it were eternal. When it did fail, it took down products that should never have depended on it. The solution was strange and, by their account, effective: if no real failure has used up the margin in a quarter, the team itself **takes the service down on purpose**, in a controlled way [@sre2016].

People lean on what they receive, not on what is written [@sre2016]. If Ticket Now delivers 99.99% for a year with a contract at 99.0%, the bus companies will build their operation on the 99.99%. On the day the service does exactly what it promised, they will feel betrayed. It is Hart and Moore's reference point, formed with no signature at all. The link between the two texts is this lesson's.

::: experimento Predict your own gap
Choose a service of yours with a target and a contract. Write down, without calculating, how long you think a total outage at the busiest hour takes to go from one limit to the other. Then do the sum: failures between the two limits, divided by requests per minute at that hour. Keep both numbers. The distance between them measures how far your team is counting on time it does not have.
:::

# rodar
## Failures don't arrive one at a time
The meeting treated 1,300 failures as a single number. Yara kept the list of times, and it tells another story: some 700 failures dripped in over the four weeks, and some 600 came together, in a half-hour incident. The figures are invented, and the shape is the common one: a constant noise and, now and then, a fall.

That changes the question. If each request failed by its own draw, with a chance of 0.65%, the total for a period would almost always lie between 1,230 and 1,370. The target would be missed every time, and the contract never. With falls, the total jumps in steps of 600. The program supposes that incidents arrive at random, 0.6 per period on average, and works out the chance of going past each limit.

```python rodar
from math import exp, factorial


def exceed(limit, base, rate, size=600):
    """Chance that the period's failures exceed the limit."""
    within, n = 0.0, 0
    while base + size * n <= limit:
        within += exp(-rate) * rate**n / factorial(n)
        n += 1
    return 1 - within


print("plan                    miss target  miss contract")
for name, base, rate in (
    ("as things are", 700, 0.6),
    ("launch for everyone", 1100, 0.6),
    ("launch for 1 in 10", 740, 0.6),
    ("half the incidents", 700, 0.3),
    ("half the noise", 350, 0.6),
):
    target = exceed(1000, base, rate)
    contract = exceed(2000, base, rate)
    print(f"{name:<24}{target:>11.0%}{contract:>15.1%}")
```

Read the first line. As things are, the team misses the target in 45% of periods and the contract in 2.3%. The distance between the two numbers exists for this: **the target is noisy on purpose, so that the contract can be silent**.

Now the second. Launching for everyone adds 400 failures. In the first pass, the total went to 1,700 and "still fitted the contract". It fitted with **one** incident. With two, it is 2,300, and it no longer fits. The chance of owing a discount rises from 2.3% to 12.2%, five times as much. The average number did not show it. The contract does not charge by the average.

The fourth and fifth lines divide Yara's work in two. Avoiding half the incidents almost wipes out the contract's risk and relieves the target only a little. Clearing half the noise relieves the target a great deal and does nothing for the contract. **Working for the SLO and working for the SLA may be different tasks.** Whoever says only "let's improve stability" has chosen one of the two without knowing which.

```svg alt="Four bars of failures by number of incidents: 700 with none, 1,300 with one, 1,900 with two and 2,500 with three. The target line is at 1,000 and the contract line at 2,000" legenda="Each bar is a possible period, with its chance underneath. One incident already misses the target. It takes three to miss the contract. The launch raises every bar by 400, and then two are enough."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="50" y="160" width="44" height="46" rx="4" fill="#34d399" fill-opacity="0.35" stroke="#34d399" stroke-width="2"/><text x="72" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">700</text><text x="72" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><text x="72" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">55%</text><rect x="114" y="120" width="44" height="86" rx="4" fill="#facc15" fill-opacity="0.35" stroke="#facc15" stroke-width="2"/><text x="136" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1,300</text><text x="136" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><text x="136" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">33%</text><rect x="178" y="81" width="44" height="125" rx="4" fill="#facc15" fill-opacity="0.35" stroke="#facc15" stroke-width="2"/><text x="200" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1,900</text><text x="200" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><text x="200" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><rect x="242" y="41" width="44" height="165" rx="4" fill="#fb8b8b" fill-opacity="0.35" stroke="#fb8b8b" stroke-width="2"/><text x="264" y="198" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2,500</text><text x="264" y="226" font-size="15" fill="#e6edf3" text-anchor="middle">3+</text><text x="264" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">2%</text><path d="M34 206H314" stroke="#64748b" stroke-width="2"/><path d="M34 140H314" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="320" y="145" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">target</text><path d="M34 74H314" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="320" y="79" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">contract</text><text x="320" y="226" font-size="15" fill="#e6edf3" text-anchor="start">incidents</text><text x="320" y="248" font-size="15" fill="#a9b7c6" text-anchor="start">chance</text></svg>
```

::: limite What the model leaves out
Real incidents vary in size and call up others. The rate of 0.6 comes from a few periods and is uncertain. And a launch does not add only noise: it can also create incidents. Google's workbook says that changes cause about 70% of its outages [@ebp2018]. The model is for comparing plans, not for promising 12.2% to anyone.
:::

## What it costs to go from 2.3% to 12.2%
Bento wants an answer in money. Suppose, with invented figures, that the discount in the contract is 90 thousand and that each ticket earns 2. The 5,000 extra tickets bring in 10 thousand. The extra risk costs, on average, $(0.122 - 0.023) \times 90{,}000 \approx 8{,}900$.

It is almost a draw, and the draw teaches something. If the decision rested on the discount, a small error in the sales forecast would change everything. What is missing from the sum is what no contract pays for: the people left at the stop without a ticket, the support staff who will hear the complaint, the night of whoever is on call. **The SLA puts a price on part of the harm, and it is the very part that has already been negotiated.** The SLO exists so that you can decide before the conversation turns into a price.

## The same outage, two honest sums
The repair in the first pass added up requests before dividing. Some contracts do something else. Read the definition Amazon uses in the S3 agreement, in this lesson's words: the month is cut into 5-minute intervals; in each one, the share of requests with an error is worked out; availability is 100% minus the **average of those shares**; and an interval with no requests counts as zero error [@s3sla]. It is the average of averages, written into a contract, and by people who know what they are doing.

The program applies both sums to Ticket Now's four weeks. Everything stops for a few hours, on a busy Friday or in the empty small hours.

```python rodar
def two_sums(hours, traffic):
    """Everything fails for some hours. Two ways to count."""
    intervals = 28 * 24 * 12
    per_interval = 200_000 / intervals
    down = hours * 12
    failures = down * per_interval * traffic
    by_request = 1 - failures / 200_000
    by_time = 1 - down / intervals
    return failures, by_request, by_time


print("outage            failures  by request    by interval")
for name, hours, traffic in (
    ("Friday, 3 h", 3, 5),
    ("night, 3 h", 3, 0.1),
    ("night, 8 h", 8, 0.1),
):
    f, request, time = two_sums(hours, traffic)
    print(f"{name:<16}{f:>10,.0f}{request:>12.2%}{time:>15.2%}")
```

Look at the right-hand column in the first and second lines. It is the same number, 99.55%, for 4,464 failures and for 89. **One sum measures the clock, and the other measures people.** On Friday, the contract by interval says "met" while 2.2% of the month's requests were lost. In the long night, the opposite happens: the team sees 99.88% and celebrates, and the contract is broken, at 98.81%.

```svg alt="Three pairs of bars. Friday, 3 hours: 2.23% of failures by request and 0.45% by interval. Night, 3 hours: 0.04% and 0.45%. Night, 8 hours: 0.12% and 1.19%. The contract line is at 1%" legenda="The bar shows the share that failed under each sum. Whatever crosses the dashed line misses the contract. In cases 1 and 3, the two sums give opposite answers."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="16" y="12" width="14" height="14" rx="3" fill="#6aaeff"/><text x="36" y="25" font-size="15" fill="#6aaeff" text-anchor="start">by request</text><rect x="150" y="12" width="14" height="14" rx="3" fill="#c084fc"/><text x="170" y="25" font-size="15" fill="#c084fc" text-anchor="start">by interval</text><text x="16" y="67" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Friday</text><text x="16" y="88" font-size="15" fill="#a9b7c6" text-anchor="start">3 hours</text><rect x="112" y="52" width="214" height="18" rx="3" fill="#6aaeff"/><text x="333" y="66" font-size="15" fill="#6aaeff" text-anchor="start">2.23%</text><rect x="112" y="74" width="43" height="18" rx="3" fill="#c084fc"/><text x="216" y="88" font-size="15" fill="#c084fc" text-anchor="start">0.45%</text><text x="16" y="127" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Night</text><text x="16" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">3 hours</text><rect x="112" y="112" width="4" height="18" rx="3" fill="#6aaeff"/><text x="123" y="126" font-size="15" fill="#6aaeff" text-anchor="start">0.04%</text><rect x="112" y="134" width="43" height="18" rx="3" fill="#c084fc"/><text x="216" y="148" font-size="15" fill="#c084fc" text-anchor="start">0.45%</text><text x="16" y="187" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Night</text><text x="16" y="208" font-size="15" fill="#a9b7c6" text-anchor="start">8 hours</text><rect x="112" y="172" width="12" height="18" rx="3" fill="#6aaeff"/><text x="131" y="186" font-size="15" fill="#6aaeff" text-anchor="start">0.12%</text><rect x="112" y="194" width="114" height="18" rx="3" fill="#c084fc"/><text x="233" y="208" font-size="15" fill="#c084fc" text-anchor="start">1.19%</text><path d="M208 42V232" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="208" y="252" font-size="15" fill="#fb8b8b" text-anchor="middle">contract: 1% of failures</text></svg>
```

::: teorema The distance between the two sums
Divide the window into $K$ intervals. In interval $i$, $n_i$ requests arrive and a share $e_i$ fails. Let $\bar n$ be the average of the $n_i$ and $\bar e$ the plain average of the $e_i$. The failure rate by request is
$$ E = \frac{\sum n_i e_i}{\sum n_i} = \bar e + \frac{1}{K\,\bar n}\sum_{i=1}^{K} (n_i - \bar n)(e_i - \bar e) $$
:::

::: demonstracao
Expand the product: $\sum (n_i - \bar n)(e_i - \bar e) = \sum n_i e_i - \bar e \sum n_i - \bar n \sum e_i + K \bar n \bar e$. Since $\sum n_i = K\bar n$ and $\sum e_i = K\bar e$, what remains is $\sum n_i e_i - K\bar n\bar e$. Divide by $K\bar n = \sum n_i$ and add $\bar e$. The result is $\sum n_i e_i / \sum n_i$.
:::

The second term measures whether failures live in the busy hours or in the empty ones. If they live in the busy ones, the sum by interval **favours the supplier**. If they live in the empty ones, it favours the buyer. The Sunday of the first pass is the second case, with a huge sign: 12.6% failure by the average of the days and 0.27% by request. The headline and the contract err in opposite directions with the same formula.

Neither is the right one. A hospital that uses the system at three in the morning wants the clock's sum. A shop wants the one by request. The mistake is to sign one and watch the other.

## The gap protects only those who use the same ruler
Putting the pieces together, we can say exactly when a tougher internal target protects the contract.

::: teorema When the warning comes first
If target and contract use the same SLI over the same window, and the target is more demanding ($s > c$), every period that breaks the contract also misses the target. If the SLI or the window differs, this may fail.
:::

::: demonstracao
If the SLI is $x$ and $x < c$, then $x < c < s$, and the target was missed. For the second part, the 8-hour night is a counterexample: by request, 99.88% meets the 99.5% target; by interval, 98.81% breaks the 99.0% contract.
:::

The first pass turned down the option "same number in both" because the team would discover the problem together with the penalty. There is a worse and more common option: **different numbers on different rulers**, where the team discovers the problem through the penalty. Mogul and Wilkes warn, from their own experience, that getting an internal target always to fire before the external one takes care [@mogul2019, p. 137].

The repair costs an afternoon. Take the last twelve months of data, apply the contract's formula and the team's, and look for a month in which they disagree. If there is one, the team starts to watch both.

## Where the 99.5 comes from
The first pass turned down the promise of 100% because "the cost grows a great deal". The phrase can be turned into a sum. Google's workbook sums up the economics: each extra nine costs more, and the benefit to people approaches zero [@workbook2018]. A small model, this lesson's own, puts the two things in one equation.

Call $f$ the share of failures. Each failure does harm $h$, and $N$ requests arrive. On the other side, keeping $f$ small costs $k/f$: halving the failures doubles the cost. The total is $C(f) = hNf + k/f$.

::: teorema The best share of failures is not zero
The total cost is lowest at $f^{*} = \sqrt{\dfrac{k}{hN}}$, and at that point harm and prevention cost the same.
:::

::: demonstracao
For $a, b > 0$, $a + b \ge 2\sqrt{ab}$, with equality only when $a = b$. With $a = hNf$ and $b = k/f$, the product is $hNk$, which does not depend on $f$. So $C(f) \ge 2\sqrt{hNk}$, and the minimum occurs when $hNf = k/f$, that is, $f^2 = k/(hN)$.
:::

With invented figures: 200,000 requests, harm of 4 per failure and $k = 20$. This gives $f^{*} = \sqrt{20/800{,}000} = 0.5\%$, a target of 99.5%. If each failure did 100 times the harm, because it concerned a medicine and not a ticket, the target would go to 99.95%. The harm grew a hundredfold, and the failures tolerated fell tenfold.

Three warnings belong beside the formula. The curve $k/f$ is a guess: in real life, cost rises in steps. The $h$ is an average, and the harm to someone who misses the last journey of the day is not that of someone buying for next month. And the model supposes that whoever pays for prevention is whoever suffers the harm. When they are different people, the target chosen by one is not the best for the other, and we are back at the reason for having a contract.

## A small service cannot bear a large target
There is one last way for the number to mislead: too few people. The route to Mirante, a fictional town, sells 200 tickets per period. With a 99.5% target, there is room for **one** failure. The program compares two services: a good one, which fails 0.3% of the time, and a bad one, which fails 0.7%.

```python rodar
from math import comb


def more_than(limit, n, chance):
    """Chance of more failures than the limit."""
    up_to = range(limit + 1)
    return 1 - sum(comb(n, i) * chance**i * (1 - chance) ** (n - i) for i in up_to)


print("requests  room  false alarm  hidden problem")
for n in (100, 200, 1000, 5000):
    room = n * 5 // 1000
    good = more_than(room, n, 0.003)
    bad = 1 - more_than(room, n, 0.007)
    print(f"{n:>8}{room:>6}{good:>13.0%}{bad:>16.0%}")
```

With 200 requests, the good service sets off the alarm in 12% of periods, and the bad one goes unnoticed in 59%. It is close to tossing a coin. With 5,000, the SLO can see. The failures here are independent; with falls, it gets worse.

The decision is not to loosen the target. It is to admit that, below a few thousand requests, a percentage is the wrong instrument. Four ways out:

- **Lengthen the window** to a quarter and accept knowing later.
- **Group** small routes together, taking care that the group does not hide the worst of them.
- **Count cases**: "every failure in Mirante is read by a person". With one or two a month, that is possible.
- **Test on your own account**, with simulated purchases every hour. Hauer and colleagues warn that, in complex applications, simulated requests do not represent what people do [@hauer2020, p. 547].

# linhas
## Lines 1 and 2: "a request that worked" hides four choices
"200,000 valid requests, 1,300 failed" looks like a fact. It is four decisions, and each one changes the SLI.

| Choice | Options at Ticket Now | Who is left out in each |
|---|---|---|
| Where to measure | On the server, at the front door or on the phone | Measured on the server, those who never managed to connect disappear |
| What a failure is | An error, a delay above 5 seconds or the wrong ticket | Without the delay, those who gave up waiting disappear |
| What a request is | Each click or each purchase | Counting clicks, someone who tried five times weighs five |
| Who counts | All the people or all the attempts | Counting attempts, those who buy little disappear |

The last row has evidence. Tamás Hauer and colleagues measured Google's office applications in two ways. In one of them, 1% of people made 62% of the requests. The success rate, which counts requests, followed that minority [@hauer2020, p. 552]. In another case, an outside program kept repeating an operation that was failing for a handful of people, and the rate for the entire customer collapsed, without the others feeling it [@hauer2020, p. 553]. The measure they propose counts **each person's minutes**, with equal weight for everyone. It took about a year to deploy across all the products, and most of that time went on deciding which operations a person ever notices [@hauer2020, p. 555].

The lesson for the sheet is one of proportion. The discussion about 99.5% or 99.9% usually lasts a whole meeting. The discussion about what a request is lasts a minute, and moves the result more.

## Lines 3 and 4: a target nobody signed holds nobody back
"Below 99.5%, the team stops new features." Google's workbook lists what has to be true before you use an error budget: all parties have approved the target; those who operate the service think it can be met in normal conditions; the organisation has committed to deciding by it; and there is a process for reviewing it [@workbook2018]. Bento signed in January. That is why he changes sides without being defeated.

The same book publishes a model policy. The tone is worth noticing. It declares that it is **not a punishment**: it gives the team permission to look after stability alone when the data show that this matters more [@ebp2018]. These are the pieces, with what we add for Ticket Now:

| Piece | In Google's model [@ebp2018] | At Ticket Now, proposed by this lesson |
|---|---|---|
| Trigger | The budget of the last four weeks is used up | The same |
| Action | Changes stop, except emergencies and security fixes | The same, and Bento's feature waits |
| Exception | The cause was a company-wide network, or another team that has already stopped | The cause was the card operator |
| Compulsory lesson | One incident that uses more than 20% of the budget calls for a written review | Above 200 failures at once |
| Disagreement | It goes up to the head of technology | Noel decides within one working day, in writing |
| End | It fits the target again | The same, with a review date for the target in June |

The exceptions row teaches the most. Without it, the first outage caused by a third party discredits the rule. With it too wide, everything becomes a third party's fault. Write the exceptions **beforehand** and count how often they are used. Three in a quarter is a sign that the target is measuring something else. The number three is this lesson's suggestion.

## When the target was missed and nobody complained, the target may be the one at fault
The automatic reaction to a missed target is to work harder. The same book offers a table that crosses three things: was the target met? How much manual work does the service demand? Are people satisfied [@workbook2018]? Two rows are surprising.

- **Target missed, people satisfied:** loosen the target. You are paying for something nobody feels.
- **Target met, people dissatisfied:** tighten the target. Or, this lesson adds, change the measure.

```svg alt="A two by two grid. Target met and people satisfied: you can take more risk. Target met and people dissatisfied: tighten the target or change the measure. Target missed and people satisfied: loosen it. Target missed and people dissatisfied: repair" legenda="The column comes from the SLI, and the row comes from people. The two boxes in yellow are the ones teams tend to skip, because there it is the number that is wrong."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="166" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">target met</text><text x="312" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">target missed</text><text x="12" y="84" font-size="15" fill="#a9b7c6" text-anchor="start">people</text><text x="12" y="104" font-size="15" fill="#a9b7c6" text-anchor="start">satisfied</text><text x="12" y="180" font-size="15" fill="#a9b7c6" text-anchor="start">people</text><text x="12" y="200" font-size="15" fill="#a9b7c6" text-anchor="start">dissatisfied</text><rect x="98" y="40" width="138" height="86" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="167" y="78" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">take more</text><text x="167" y="100" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">risk</text><rect x="244" y="40" width="138" height="86" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="313" y="78" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">loosen</text><text x="313" y="100" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">the target</text><rect x="98" y="136" width="138" height="86" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="167" y="174" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">tighten, or</text><text x="167" y="196" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">change measure</text><rect x="244" y="136" width="138" height="86" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="313" y="174" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">repair</text><text x="313" y="196" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">the service</text></svg>
```

This is advice from practitioners, not the result of an experiment. Its value lies in putting a second source on the table. The book suggests starting with something cheap: count support tickets per day, compare them with the budget spent per day, and look at the days on which the two disagree. In their example, there was one day with 5 tickets and 10% of the budget lost, and another with 40 tickets and no loss [@workbook2018]. Those are the two most interesting days on the chart. On one, the measure saw something that people did not. On the other, people saw something that the measure does not see.

## Line 5: a real contract, read with the seven questions
The public agreement for S3, Amazon's storage service, fits on two pages. I read the version of 28 November 2023, still online on 28 December 2026. The answers below are this lesson's summary for the standard class [@s3sla].

| Question | The document's answer |
|---|---|
| What fraction? | Internal errors over requests, in 5-minute intervals, and the average of those |
| What window? | The billing month |
| Who measures? | The supplier calculates. The customer gathers their own logs in order to claim |
| What happens? | A credit of 10% below 99.9%, 25% below 99.0% and 100% below 95.0%, on the spending on that service |
| With whom? | The account holder |
| Is it automatic? | No. You have to open a case by the end of the second billing month after the incident, with dates, times and logs |
| Who changes it? | The document is a policy of the supplier's, with an update date |

Three details deserve a slow reading. The credit counts against **future bills**. It is, as a rule, the **only remedy** provided for unavailability. And causes outside the supplier's reasonable control are left out [@s3sla]. None of this is a secret or a trick. It is what the price buys.

Now the sum. Suppose that Ticket Now spends 12,000 a month on this service and that Friday's 3-hour outage comes from it. By the average of the intervals, the month closes at 99.55%, and the credit is 10%: 1,200. The 4,464 lost purchases, at a margin of 4 each and supposing nobody came back, add up to 17,856. The credit covers 6.7% of the loss. The values are invented, and the order of magnitude is the lesson: **a large supplier's SLA is not insurance**. It is a signal that the supplier believes in its own service enough to bet some money on it, as Mogul and Wilkes put it [@mogul2019, p. 137]. Those who need insurance take out insurance, or build a way out.

The same authors bring the other half. Contract promises aim at disaster. They sit far from the expected outcome, and few customers would be happy with a service that did no more than meet its contract [@mogul2019, p. 137]. To compare suppliers by SLA is to compare the worst that each agrees to pay for, not what each delivers.

## In Brazil, there is an SLA that pays by itself
Compare that with the electricity bill. Aneel, the regulator, sets limits for the duration and number of interruptions **for each consumer**. If the distributor goes past them, it owes compensation, which appears as a discount on the bill **without the person asking** [@aneel2025].

In 2024 there were 27.3 million compensations, totalling 1.122 billion reais [@aneel2025]. That is about 41 reais each, on average. In 2022, the agency changed the rule on purpose: fewer payments, each about four times larger, to concentrate the money on those with the worst service [@aneel2025].

Notice two design decisions hidden there, both missing from the cloud contract:

- **Who proves it.** With S3, the customer. With electricity, nobody has to prove anything. Salman Baset compared public cloud agreements in 2012 and found the same pattern in all those he examined: detecting the failure was left to the customer [@baset2012].
- **Who gets it.** The 2022 rule exchanged a great deal of small change for fewer payments that people notice. A 10% credit for everyone and a large credit for those who suffered most may cost about the same, and they say different things.

An automatic consequence turns the SLA into a certain cost of failing. A consequence that depends on a claim turns it into a test of patience, and those with least time lose. This reading is the lesson's own.

## What to say at each desk, with the same 99.35%
When the number arrives, each person needs to hear the part that changes their day. Four messages ready to use, as templates from this lesson:

- **For the person on call, on Monday at 9 am.** "We closed with 1,300 failures, 300 more than we had room for. Six hundred came from Friday's incident. Today's priority is its cause. New features wait."
- **For the product side.** "The return-trip purchase comes off this week's plan. It returns when it fits the target: at the present rate, we review on the 14th. If there is a reason to open an exception, Noel decides in writing."
- **For legal.** "By the contract's sum, the month is met, and there is room for 700 more failures until the end. If we go past 1,700, you will be the first to know, on the same day."
- **For the board.** "The service was below our own target and above the contract. There is no discount to pay. We don't yet know whether the failures affected purchases, and we will bring the comparison in three weeks."

The last message contains the hardest sentence: "we don't yet know". It keeps the board from drawing from the SLI a conclusion that it does not give.

## Pix separates the target from the point where it hurts
The timing manual for Pix, Brazil's instant payment system, shows another solution. Each participant has dozens of indicators, and everyone's target is to meet 100% of them. But the consequence is not born when the target is missed. It is judged against a **reference value**, per quarter: 90 for the largest participants, and 86, 83 and 80 for the bands that follow. The manual itself explains the reason: to give participants the conditions to adjust their systems while they converge on the target [@pixtempos, p. 24-26]. Below the reference, the penalties manual provides for a fine with a base value of 50 to 100 thousand reais, multiplied by a weighting factor [@bcb507, art. 18].

It is Ticket Now's architecture, built by a regulator: one number that pulls and another that charges, with a space between the two in which to work. The manual also decides, with rare clarity, whose fault it is. A failure by a technology supplier **counts** against the participant. One by the central bank itself, or by the person's phone, does not [@pixtempos, p. 18-19]. The sums for this index, with the availability of each category, are in [aula:metricapix].

## Line 6: the KPI is not the floor above the SLI
"Tickets per active customer" appears at the end of the sheet, and it is tempting to imagine a staircase: a good SLI leads to a good KPI. Between the two there are price, route, competition, holidays and habit. The service is one cause among many, and sometimes a small one. How to connect a result to its causes is the subject of [aula:arvore].

The honest question between Yara and Noel is a narrow one: **do people who met a failure buy less afterwards?** It can be answered with data the company already has.

1. Separate those who had at least one failure in the month from those who had none.
2. Compare what the two groups bought in the **following** three months.
3. Be suspicious at once. Those who buy more meet more failures, because they try more. The group with failures will look like better customers.
4. So compare people with the same number of purchases in the previous quarter.
5. Better still: use a failure that hit people at random, such as the fall of a server that handled half of them.

Step 3 is the trap people fall into without noticing. Left alone, it would produce a report concluding that failures increase loyalty. That last example is this lesson's caricature, and the mechanism is real: it is called confounding, and it is in [aula:lermetrica].

## Where the OKR comes in
The lesson's title brings in a fifth acronym. It does not measure the service, nor promise anything to anyone. It appears when the week's decision does not solve the matter.

The error budget answers "what do we do **now**?". If the target was missed in three of the last four periods, stopping new features has become routine, and the cause is still there. Then the problem changes acronym:

- **Objective:** those who buy on a Friday evening trust that it will work.
- **Key result:** incidents with more than 200 failures, from 8 to 3 per quarter.
- **Bet:** take the seat reservation out of the payment path.
- **Guard:** the SLO still holds. It is not suspended because an OKR exists.

The reverse happens too. The key result is reached, and the number goes back to being watched, with 3 as its limit. This coming and going between roles is in [aula:kpi].

## Monday's sheet, rewritten
With all this, the six-line sheet gains columns. It is a template from this lesson, filled in.

| | SLI | SLO | SLA | KPI |
|---|---|---|---|---|
| Question | How much worked? | Do we change priority? | Do we owe anything? | Is the business well? |
| Sum | Purchases completed within 5 s ÷ purchases started | The same, at least 99.5% | The contract's own, at least 99.0% | Tickets ÷ active customers |
| Window | Each day | Four rolling weeks | Calendar month | Month |
| Owner | Yara | Bento and Yara, together | Sílvia | Noel |
| If it fails | Nothing | New features stop | Automatic discount | A meeting on price and route |
| Always alongside | Failures by town | Exceptions used | The same outage on the team's ruler | How much of the fall is service |

The last row is the one the first version lacked. Each number carries a companion that contradicts it when it is wrong.

## The same sheet for a sales table
A data team has no requests that fail. It has a table that arrives late or arrives wrong. The acronyms serve in the same way, and the fraction changes. The example is fictional.

| Acronym | For the daily sales table | Who gets up |
|---|---|---|
| SLI | Mornings on which the table was complete at 7 am ÷ working mornings | Nobody |
| SLO | At least 19 of every 20 mornings | The data team stops creating new tables |
| SLA | If it is missing at 9 am, the team tells the shop and sends yesterday's file | The shop stops waiting and works with yesterday's |
| KPI | Products missing from the shelf | The head of shops |
| OKR | From 9 to 2 lost mornings per quarter | Data and shops, together |

Two things change compared with Ticket Now. The SLA here is **internal**, between departments, and the consequence is not money: it is an agreed plan B. It fits Mogul and Wilkes's definition [@mogul2019, p. 137] and is worth more than a fine between two budgets of the same company. And the sample is tiny. There are some 20 mornings a month, and one failure already uses the whole budget. That is why the team reads each lost morning, instead of debating the percentage. How to handle this with those who consume the data is the subject of [aula:podados].

## One hour to give each number a decision
The script is for a team that already has a dashboard and wants to find out what it is for. The timings are this lesson's suggestion.

1. **List the numbers that appear with "SL" or "KPI" in their name (10 min).** No debate.
2. **For each one, complete out loud (15 min):** "if it falls below so much, *so-and-so* does *this*". If nobody can complete it, cross out the acronym and write "metric".
3. **Look for two numbers with the same decision (5 min).** One of them is spare.
4. **Look for a decision with no number (10 min).** "When do we tell the customer?" often has none.
5. **Put the team's ruler and the contract's side by side (10 min).** Same fraction? Same window? Same source?
6. **Simulate the worst (10 min).** Read about a real outage from last year and ask each person what they would have done, and at what time they would have known.

The sixth step is the most valuable, because it exchanges opinion for memory. If three people give three different times for "when we knew", the problem comes before any acronym.

# quebre
## The signed agreement that had no level in it
For sixteen months, between 2006 and 2007, Thayssa Carvalho followed a software factory in Pernambuco, Brazil, that worked with "service level agreements". There were five agreements, one per project, covering eighteen work orders. Her dissertation, at the Federal University of Pernambuco, examined them with the indicators of an IT management method [@carvalho2007, p. 66-72].

What she found fits in four lines:

- All five were **approved by the client**, some more than once.
- They defined scope, responsibilities and communication well.
- **No service level was explicitly established.** The percentage of services that met the agreement could not be worked out, because there was no agreement on it.
- None of this affected payment, up or down [@carvalho2007, p. 69-70].

Half of the work orders had fewer than 75% of deliveries on time. The only satisfaction survey carried out in the whole period scored 2.38 out of 5 [@carvalho2007, p. 72, 85]. The author concludes that the missing level is probably the most important flaw, because without it there is no way to look after anyone's expectations [@carvalho2007, p. 83].

The study is of a single company, almost twenty years ago, and the "clients" were internal projects. Its value is that it is a clean case of something still common: **the document has the acronym in its name, the signatures and the cover, and no decision lives there**. The test takes a minute. Open your SLA and look for a sentence that begins with "if". If there is none, you have a letter of intent.

## The service fell, and the business indicator rose
On Friday 8 July 2022, a network update went wrong at Rogers, one of Canada's largest telecoms companies. The whole network fell. Mobile phones and internet stopped, along with payment systems, government services and even access to the emergency number, for much of the day. Many people still had problems over the weekend [@cbc2022b].

Now read it through the acronyms. The figures come from the press and from the company.

| Acronym | What happened |
|---|---|
| SLI | It collapsed. No decimal place is needed |
| Consequence for the customer | Five days of credit, about 150 million Canadian dollars [@cbc2022b] |
| KPI for the following quarter | **221 thousand** new mobile lines, net of those that left [@cbc2022b] |
| Engineering decision | 261 million to separate the mobile network from the home network [@cbc2022a] |

Anyone looking at the KPI would conclude that the outage did not matter. An expert interviewed in the report offers another reading: customers had few options to go to [@cbc2022b]. **A business KPI may stay green because the service is good or because the way out is narrow**, and it does not tell the two apart.

There is a third number in the case, and it is a gap. The company told the regulator that it did not have the data to work out the economic loss caused to others [@cbc2022a]. The person who could not reach the emergency number is not in the SLI, nor in the credit, nor in the new lines. The price of the greatest harm was nowhere on the sheet.

Two limits. We read the press, not the technical report, which would not open for us. And the credits were a decision by the company after the event; we don't know what each contract provided.

## Meeting the target and disappointing people: electricity in Brazil
A resident thinks the distributor is poor. The distributor shows that it is within the limits. Both may be right. A 2026 study of Brazilian regulation starts from exactly this mismatch: companies present results in line with their targets, and complaints increase. After examining the legal documents, it concludes that the path between the interruption and the penalty is complex and has little effect, and that the incentives to improve quality are weak next to the incentives to cut cost [@dasilva2026].

Put the official figures for 2024 alongside: interruptions became shorter and rarer on the national average, and even so compensation passed one billion reais [@aneel2025]. The averages improve, and 27 million times in the year someone had a service worse than their individual limit.

We read only the abstract of the study, and so we don't know how it measured perception. This lesson takes a question from it, not a proof: **does your consequence reach whoever decides about money, or does it get lost in a form?**

## The promise that rewards abandoning those who have already waited too long
Many call centres promise something like this: "80% of calls answered within 20 seconds". It looks like care for the caller. Follow the queue from the inside. One person has been waiting for 25 seconds. For the promise, **she is already lost**: answering her now or in ten minutes makes no difference. The person who has only now arrived can still be "saved". Whoever is chasing the number answers the second. The reasoning and the example are this lesson's.

Joseph Milner and Tava Olsen studied a related case. A call centre had customers with a contract and customers without one, and gave preference to the first **only in the quiet hours**, precisely when preference mattered least. By their analysis, with contracts on a percentile of the wait, this behaviour is rational. They argue for including in the contract a term that reflects the variation of the wait, besides the percentile [@milner2008].

The call centre did not cheat. It did what the contract paid for. For your sheet, there are three repairs, from the cheapest to the most expensive:

- Publish the day's **longest wait** next to the percentile.
- Have a second promise for those who went past the first: "nobody waits more than five minutes".
- Charge by the sum of the minutes beyond the limit, and not by the count of people.

What happens when a number becomes a target is a whole subject, covered in [aula:goodhart]. One part matters here: in an SLA, the cleverness is **contracted**, and the one who wrote it was you.

## The more reliable the service, the less the contract can see
Paying the supplier for time up seems natural. Sang-Hyun Kim and colleagues show a problem for critical equipment, which seldom fails. If there are hardly any outages, the customer has very few observations with which to tell whether the supplier invested in recovery or was lucky. Their model indicates that the performance contract may turn out **expensive** precisely when the equipment is very reliable, because it is hard to give the right incentive with so little information. And the choice between measuring the average length of outages or their sum creates different incentives [@kim2010].

Translate this to the cloud with care, because the study is a model from another sector. A service that stops once every three years spends thirty-five months at 100%. The monthly report says the same thing about those with a tested recovery plan and those without one. The SLA will separate the two only on the day when it is already too late.

The consequence for the buyer is to measure something else while nothing happens: the date of the last recovery test, how long it took, who took part. This can be asked for in a contract, and it appears in no percentage.

## The rigid contract and the conversation it smothers
If contracts fail like this, is the way out to trust more and write less? Jahyun Goo and colleagues surveyed IT executives in South Korea about outsourcing. The main result goes against the opposition: well-structured agreements **go together** with better relations, with more trust and commitment. Formal and informal complement each other. There is one exception in the study itself. Clauses that deal with **changes** appeared linked to less trust, as if they took the place of conversation [@goo2009].

It is a survey of executives, in one country, and it does not prove what causes what. Hart and Moore describe the same tension in theory. A very precise contract leaves little room for disagreement and grievance, and the price is not being able to adjust when the world changes [@hart2008, p. 2]. The reading this lesson takes: write firmly what is measured and what happens if it fails, and leave room to talk about what will change. A contract that tries to foresee every change teaches the parties to quote paragraphs.

::: debate Should you publish the internal target to the customer?
**For.** Those who depend on the service plan better. Google's book says that, without a published target, people invent their own, and get it wrong in both directions [@sre2016]. Hiding that the team aims at 99.5% and promises 99.0% looks like a game.

**Against.** Once published, the target becomes a reference point. On the day it fails, the customer complains as if it were the contract. The team starts choosing a target that is never missed, and the early warning dies.

**Where each side is right.** Between teams in the same company, publish: those who build on top need the real number. Outwards, publish the **history** instead of the target: "over the last twelve months, it stayed between 99.2% and 99.9%". History informs without promising. This is the lesson's suggestion, and it has a cost: the bad month shows too.
:::

## The comparison that chose the wrong supplier
An invented example, assembled from real parts. Ticket Now compares two payment suppliers.

| | Supplier A | Supplier B |
|---|---|---|
| SLA | 99.99% | 99.5% |
| Sum | Average of 5-minute intervals, on its server | Payments completed, in our records |
| Credit | 10% of the bill, on request | 30% of the bill, automatic |
| Left out | Maintenance announced 24 hours ahead | Nothing |
| Last 12 months, measured by us | 99.1% | 99.4% |

The committee's spreadsheet had a single row for this, "SLA", and A won by half a point. The other four rows did not fit in the cell. **Two percentages can be compared only when the fraction, the window, the source and the exceptions are the same.** Before that, they are two sentences in different languages.

The remedy is to ask both for the same thing: the raw records for three months, for your own sum. Those who refuse have answered too.

## The rule that holds only when it does not hurt
The error budget has a weakness that no manual resolves. It is tested on the worst day: the launch promised to the largest customer, the campaign already paid for, the board watching. If the rule gives way there, everyone learns that it is decorative. The decision in the first pass shows this in the option "launch for everyone".

The opposite defect exists too. A team afraid of spending the budget starts to put off good changes, including those that would make the service safer. Google's workbook suggests the reverse: with the target met and people satisfied, speed up launches or go and look after another service [@workbook2018]. **A budget that is never spent is also wrong.** Either the target is loose, or the team has stopped trying.

We looked for a study comparing teams with and without an error budget policy, measuring failures and deliveries. We did not find one in this search. What exists are accounts by users, written by those who invented it. Treat the practice as a good working hypothesis, and keep your own numbers from before and after.

## Those who are in none of the acronyms
Go back to the sheet and look for people.

The **SLI** weighs each request equally. Someone who buys one ticket a year, to visit her mother, weighs one. The agency that buys a thousand weighs a thousand. If the app fails on old phones, the rate hardly moves.

The **SLO** protects the team's priority. It also wakes someone at three in the morning. A tougher target is, in practice, more broken nights for the same four people. The workbook tells you to look at manual work beside the target [@workbook2018], and Ticket Now's sheet had no such column.

The **SLA** is between Ticket Now and the bus companies. The person who missed the journey is not a party to it. The discount goes to the company, and the passenger is left with a night at the bus station. In Brazil, her relationship with whoever sold the ticket is another conversation, with consumer protection rules of its own, and it calls for a qualified person.

The **KPI** counts active customers. Someone who gave up after the third failure has left the denominator, and the average of tickets **per active customer** may even go up when she leaves.

Three questions to close the meeting, proposed by this lesson: who failed more than once this month, and where do they live? Who has stopped trying? Who woke up to keep this number green?

# agora
## Exercises, from the right acronym to the proof

::: exercicio 1. Which decision lives here?
A network of libraries has these sentences on its dashboard. Say which acronym suits each and what is missing: (a) "Average response time of the catalogue: 1.8 seconds." (b) "If fewer than 98% of searches respond within 3 seconds in the week, the team stops work on the visual design." (c) "The supplier owes us 5% if the catalogue is down for more than 4 hours in the month." (d) "Service SLA: be courteous." (e) "Visitors who borrow a book: 31%." (f) "From 31% to 40% by December."
:::

::: solucao
(a) An incomplete SLI. The average of what, measured where, in which week? And the average hides those who waited twenty seconds. (b) A complete SLO: measure, window, limit and inward consequence. What is missing is who declares that work has stopped. (c) SLA. It does not say who measures, or whether the discount is automatic. (d) None of the acronyms. It is a fine value, with neither measure nor consequence. (e) A business metric. It becomes a KPI on the day someone says what they do if it falls. (f) A key result. The objective in words is missing.

Letter (d) is tempting in real contracts. Compare it with the case from Pernambuco.
:::

::: exercicio 2. The budget in failures
A service receives 2,400,000 requests in four weeks. The target is 99.9%, and the contract promises 99.5%. There were 3,000 failures. Work out the success rate, the target's budget, how much of it was used and how many failures still fit the contract. Who acts?
:::

::: solucao
Success: $1 - 3{,}000/2{,}400{,}000 = 99.875\%$. The target's budget is 0.1%, or 2,400 failures. 125% of it was used. The contract bears 0.5%, or 12,000, and 9,000 are left. The team acts. Legal stays seated.

Notice the gap: from the inner limit to the outer one there are 9,600 failures, four times the whole budget. At Ticket Now it was one time. Both teams have "a target tougher than the contract", and only one of them has time.
:::

::: exercicio 3. The formula for the distance, by hand
Three intervals had 100, 300 and 800 requests, with 0%, 2% and 5% failures. Work out the failure rate by the average of the intervals and by request. Check the difference with the theorem. Who is favoured if the contract uses the average of the intervals?
:::

::: solucao
Average of the intervals: $(0 + 2 + 5)/3 = 2.33\%$. By request: $(0 + 6 + 40)/1{,}200 = 3.83\%$. A difference of 1.5 points.

By the theorem, with $\bar n = 400$ and $\bar e = 2.33\%$: $(-300)(-2.33) + (-100)(-0.33) + (400)(2.67) = 700 + 33 + 1{,}067 = 1{,}800$ in requests times points. Divided by 1,200, that is 1.5 points.

The failures live in the busy hours, and the contract by interval shows less than people felt. The supplier is favoured, without having lied.
:::

::: exercicio 4. Do four rolling weeks protect the calendar month? (proof)
Every day the team checks whether the failures of the last 28 days exceed 0.5% of the requests of those 28 days. The contract looks at the calendar month, of up to 31 days, with a limit of 1%. Both sums are by request. Show that, if the month breaks the contract, the target will have been missed on some day **by the end of the month**. Then explain why the proof does not hold for an internal limit of 0.6%.
:::

::: solucao
Call $F$ the failures and $R$ the requests of the month, with $F > 0.01R$. Consider two windows of 28 days: the one that starts on the first day of the month and the one that ends on the last. Since $28 + 28 \ge 31$, together they cover the whole month. The failures of the two add up to at least $F$, so one of them has at least $F/2 > 0.005R$ failures. The requests in that window are at most $R$. Its share exceeds 0.5%, and the target was missed on the day that window ended, which lies inside the month.

With 0.6%, the argument guarantees only that some window exceeds 0.5%, which does not force it past 0.6%. It may still happen; it is no longer certain. The practical rule that comes out: with different windows, a target with **half** the failures of the contract survives the mismatch. It is one reason for the 99.5% with 99.0% that the first pass did not mention.

The proof does not say that the warning comes **early**. It may go off on the last day.
:::

::: exercicio 5. Same percentage, different queues
A call centre promises to answer 80% of calls within 20 seconds. In one day, queue A answers 80 people in 15 seconds and 20 people in 10 minutes. Queue B answers 100 people in 25 seconds. Which one keeps the promise? Which would you prefer? Write a clause that puts the second one ahead.
:::

::: solucao
A keeps it, with exactly 80%. B fails with 0%. The average wait in A is $(80 \times 15 + 20 \times 600)/100 = 132$ seconds; in B it is 25. Almost everyone prefers B.

One possible clause: "the discount is proportional to the sum of the seconds beyond 20, over all calls". In A that is $20 \times 580 = 11{,}600$ seconds. In B, $100 \times 5 = 500$. Now B pays little, and A pays 23 times more. The price is having to explain the sum to those who sign. Another way out keeps the 80% and adds "nobody waits more than 2 minutes". It is less precise, and everyone understands it.
:::

::: exercicio 6. The price of promising more
With the lesson's incident model (a base of 700 failures, incidents of 600, 0.6 per period on average), Ticket Now thinks of promising 99.5% in the contract as well, to win a customer. The discount is 90 thousand for each period that misses. How much more does the new contract have to earn, per period, to break even?
:::

::: solucao
With a limit of 1,000 failures, one incident already breaks it: the chance is $1 - e^{-0.6} \approx 45.1\%$. With 2,000, it was 2.3%. The average cost rises from about 2,080 to 40,600 per period, and the new customer has to bring in some 38,500 more.

The sum is kind to those who promise too much, because it leaves out the rest: with no gap, every warning is also a penalty, and the team stops testing anything. Before selling the half point, bring down the base and the incidents. Promising first and improving later is the most expensive road.
:::

## A qualification case: the enrolment that opened at eight
::: exercicio 7. Contract met, queue on the pavement
A fictional town council contracts a school enrolment portal for 40 thousand a month. The figures are invented.

- **Contract.** Availability of 99.5% in the month, by the average of 5-minute intervals, measured on the supplier's server. A credit of 5% of the bill, if claimed within 30 days, with logs.
- **The day.** In January, places opened at 8 am on a Monday. The portal was down from 8 am to 11 am. There was no other outage in the month, which had 31 days.
- **Requests.** There were 500,000 in the month. In those three hours, 60,000 arrived, and all of them failed.
- **People.** 1,900 families started and did not finish that day. A week later, 1,300 had managed it. Places in the most sought-after schools ran out at 2 pm on the Monday itself.
- **The department's KPI.** "Places filled by 31 January": 96%, the best year in the series.
- **By device.** Of those who used a phone, 71% completed the enrolment. Of those who used a computer, 96%.
- **A voice.** Ondina, a school secretary, spent the evening typing in the forms of 340 families who had gone there in person. She was not paid overtime.
- **Two proposals.** The supplier offers 99.9%, with the same sum, for 30% more. The head of the department wants to apply "the maximum fine" and announce it on Monday. The contract ends in March.

Write one page: what each acronym says, what can be demanded today, what to do about the families, what to change in the next contract and how to answer the two proposals.
:::

::: solucao A defensible answer, with comments
**What each acronym says.** By the contract, there were 36 intervals down out of 8,928, and the month closes at 99.60%. **Met.** By request, 88.0%. The KPI says it has never been so good. All three numbers are right, and none describes that Monday.

**What can be demanded today.** No credit: the contract was met on the ruler the council signed. The "maximum fine" would be 2 thousand, and not even that is owed. Announcing a punishment that does not exist exposes the council. A report on the cause can be asked for, and a lawyer should check whether another obligation was breached, outside that clause.

**The families, first.** The most sought-after places ran out at 2 pm, with the portal down for half the morning. Those who persisted from a computer got in ahead. Reopening the allocation of those places among all the families who tried on the Monday, with a public criterion, matters more than any number in this text. Ring the 600 who did not come back: they did not complain, and that does not mean they sorted it out.

**Ondina.** Pay the hours. And record that the service's emergency plan was a person nobody had rostered.

**The next contract.** The sum by completed enrolments, with the council's own records. A clause for **critical days**, listed in advance: on those days, each hour down has a consequence of its own, and an automatic one. A load test, observed, two weeks before. Results broken down by device. A defined paper route, with people rostered and paid.

**The 99.9% proposal.** Turn it down as it stands. It costs 144 thousand a year and allows 44 minutes down per month, measured by the same average. If the outage were repeated, the credit would be 5% of the new bill, some 2,600. That is a high price for a better number on the wrong ruler. It is worth asking what reinforcement on the critical days alone would cost.

**The 71% on phones.** This is another problem, which existed before the outage and will continue after it. It calls for an OKR of its own, not a clause.

**Another answer also stands.** Change supplier in March, if the report shows that the load test was never done. It costs a migration, and risk close to the next January. It has to come with the new sum in the contract, or the next supplier will meet 99.6% with the same queue on the pavement.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| The ruler | States that the contract was broken | Works out 99.60% and accepts it | Shows 99.60% and 88.0% and explains where the distance comes from |
| The KPI | Celebrates or ignores the 96% | Says that it does not measure access | Shows that a full school does not say **who** got in |
| Families | Only the next contract | Reopens the deadline | Reopens the contested places and looks for those who vanished |
| Proposals | Accepts 99.9% or the fine | Turns both down | Turns them down with a sum and says what it would buy |
| Invisible work | Does not mention Ondina | Thanks her | Pays her, and puts the emergency plan in the contract |

## A small study that fits in one term
**Question.** In public contracts for digital services, who has to prove that the service failed?

**Why it matters.** On the Brazilian electricity bill, compensation is automatic. In the cloud contract we read, it depends on a claim. Nobody needs to guess what is common in Brazilian public contracts: they are published.

**Method.** A documentary study. Draw 60 contracts at random from the national public procurement portal. For each one, answer this lesson's seven questions. Two people code separately, with rules written beforehand, and their agreement is reported.

**Analysis.** How many have a numerical level? How many state the fraction and the window? In how many is the discount automatic? All of it can be reported with proportions and intervals.

**Threats to validity.** The text of the contract is not the practice: supervision may be better or worse than the paper. Annexes go missing. Large contracts may follow templates, and 60 documents turn out to be ten drafts.

**Ethics.** Public documents. Cite bodies and clauses, not the names of inspectors.

# lembrar
## What is firm and what is a bet
**Proved, within the assumptions.** The tougher internal target warns before the contract when both use the same fraction and the same window. With different fractions, the team may be in the green with a broken contract. The distance between the average of the intervals and the sum by request depends on whether failures fall in busy or empty hours. With 28 rolling days on one side and the month on the other, half the contract's failures is a margin that survives.

**Measured, elsewhere.** In a group of 32 famous services, 25 did not reach 99.9% averaged over the years. In one application, 1% of people made 62% of the requests. Consumers whose problem was well solved rated the service like those who had no problem. Five signed agreements had no level in them at all.

**A reasonable bet.** That stopping new features when the budget runs out improves the service. That the seven questions prevent quarrels. That publishing the history is better than publishing the target. These are proposals, some from practitioners and others from this lesson.

## What is still under discussion
**Promise a result or a behaviour?** Mogul and Wilkes doubt that promises of results, such as speed, are workable on shared machines. They propose expectations on both sides: what the customer can expect, and what the supplier can expect of the customer [@mogul2019, p. 139-140]. A buyer may hear an elegant excuse in that. Aneel took the opposite road, with results per consumer and automatic payment [@aneel2025]. The two answers come from different worlds: in one there is competition and a thousand possible uses; in the other, a monopoly and a single product.

**Count requests or people?** Hauer and colleagues argue for each person's minutes [@hauer2020, p. 548]. It takes more work and requires keeping a record of what each person did, with the care that this demands. The sum by request remains attractive because it fits in an afternoon.

**Is the SLO a KPI?** In this lesson's vocabulary, an SLO has a limit, an owner and an action, and looks like the KPI of [aula:kpi]. The difference is in the subject: one speaks of the service, and the other of the business. If your company uses a single word for both, that is fine. Don't let it use a single **decision**.

## Three open questions and how to investigate each one
::: aberto Does stopping new features improve the service?
**Why it is open:** the practice is recommended in guides by those who created it [@workbook2018], and we did not find a controlled comparison in this search.
**Method:** in a company with many teams, adopt the rule on dates drawn at random.
**Data:** failures per person, changes delivered and hours on call, six months before and twelve after.
**Threat:** teams waiting their turn may change of their own accord.
**What would change the conclusion:** if failures fall equally in teams that have not yet adopted it, what helped was measuring, not stopping.
:::

::: aberto How do you assess an SLO?
**Why it is open:** Mogul and Wilkes close their article by asking how to analyse one's own targets to know whether they support the decisions we want to make [@mogul2019, p. 141].
**Method:** gather a year of a team's decisions and ask, one by one, whether the target would have changed them.
**Data:** decisions taken, the value of the SLI on the date, support tickets in the week.
**Threat:** after the event, everyone swears that the target was taken into account. Use records from the time.
**What would change the conclusion:** if no decision would change, the target is a report.
:::

::: aberto Does paying automatically change how the supplier behaves?
**Why it is open:** compensation for electricity is automatic, and the 2026 study still sees weak incentives [@dasilva2026]. The two facts sit badly together.
**Method:** use the change of rule in 2022, which raised the value of each compensation, and compare districts that came to generate larger payments with similar districts where nothing changed.
**Data:** interruptions by group of consumers, which are public.
**Threat:** storms and works change over the same period.
**What would change the conclusion:** if there is no difference, the problem is the size of the amount, or who feels it inside the company.
:::

## Take this into Monday
Take your team's most important service and answer in writing:

1. What is the fraction in our SLI? What was left out of the denominator?
2. What did we really do the last time the target was missed?
3. Does the contract use the same sum as we do? Has anyone ever applied both to the same month?
4. At the busiest hour, how many minutes separate the target from the contract?
5. Is the discount automatic? Who in the company would know how to claim ours from the supplier, and by when?
6. Who failed more than once this month?
7. If every acronym were green, who would still be complaining?

**Four sentences to copy.**

| Acronym | Sentence |
|---|---|
| SLI | "We measure purchases completed within 5 seconds, over purchases started, on the person's phone." |
| SLO | "If there are more than 1,000 failures in 28 days, Bento suspends new features the same day, until they fit again." |
| SLA | "If the calendar month falls below 99.0%, by the same sum, the 10% discount appears by itself on the next bill." |
| KPI | "If tickets per active customer fall for two months in a row, Noel brings price, route and service together within a week." |

**When not to use it.** If the service has twenty uses a month, read each failure and forget the percentage. If the team has three people and one customer, a weekly conversation is worth more than a service level contract. And if nobody is going to stop anything when the target is missed, don't call it an SLO. Call it hope, and choose something else to measure.
