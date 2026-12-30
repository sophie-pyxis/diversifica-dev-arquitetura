# ideia
## The text that gave the name says three things the summary lost
In 2001, Martin Fowler saw strangler figs on a trip through the rain forests of Queensland, in Australia [@fowler2024]. In June 2004 he published a short note about them. The plants are born high in a tree, work their way down to the ground and, over the years, take the place of the host. The comparison was with another way of rebuilding an important system: creating the new one around the edges of the old and letting it grow slowly, over several years [@fowler2004].

Those who know the pattern only from the summary tend to miss three statements in the note.

**Stopping halfway also counted as a gain.** Fowler mentions a colleague's project that had not yet replaced the old system. Even if it stopped there, he wrote, the return was already huge, and greater than that of many single switches [@fowler2004]. The "Break it on purpose" part examines when that is true.

**The higher cost was a suspicion, not a fact.** Many people turned the path down because it would cost more. Fowler said he was not convinced: with short releases, you avoid building what nobody uses [@fowler2004]. He offered no measurement. This lesson shows what has been measured since.

**The new system should be born ready to be replaced.** What is written today is tomorrow's legacy, and good design makes room for the next fig [@fowler2004]. Hyrum Wright, of Google, compares it with another kind of engineering: a nuclear power station is born with its dismantling in the design and with money set aside for it. Software is almost never born that way [@wright2020].

The note is about whole systems and does not mention microservices. The documentation of one large cloud provider defines the pattern as a way of taking a monolith **to a microservices architecture** [@aws2026]. Another speaks of replacing functions of an old system with new applications and services, without fixing the destination [@azure2026]. The difference matters. You can use the pattern to go from an old system to a new, well-divided monolith. The road is one choice; the destination is another.

## The name changed because of one word
The original title was "Strangler Application". People came to say "the strangler", and the plant disappeared. Fowler was bothered by the violent tone and, in 2019, added the fig to the title, hoping that a small change would stick [@fowler2004]. Five years later, he joked that the new title had strangled the old one [@fowler2024].

The story is about vocabulary and serves as a warning. In a meeting with those who built the old system, "we are going to strangle your system" closes doors. The people you most need to hear are the ones who looked after it. "We are going to move one journey at a time" says the same thing and leaves the door open.

## What the plant really does
The metaphor suggests a certain ending: the fig grows, the host dies, the new one stands. Botany tells a less guaranteed story, and a more useful one.

A group from the Xishuangbanna Tropical Botanical Garden, of the Chinese Academy of Sciences, examined more than 50,000 trees in a city and in a protected forest nearby. The city had 1,205 figs, against 191 in the forest. Starting was common. Finishing was not: in the city, 48% still lived perched on the host, 40% were in early transition and **0.2%** had come to stand on their own after its death. In the forest, 6% [@cas2026].

```svg alt="Two columns. In the city, 1,205 figs: 48 per cent high on the host, 40 in early transition, 12 further on and 0.2 standing on their own. In the forest, 191: 63 per cent in late transition and 6 standing on their own" legenda="Each column adds up to 100% of the figs found. Green is the ending the metaphor promises: almost invisible in the city, small in the forest. The 12% and the 31% are what is missing to reach 100, worked out in this lesson."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="112" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">city</text><text x="112" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">1,205</text><rect x="78" y="138.2" width="68" height="77.8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="112" y="182.12" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">48%</text><rect x="78" y="73.4" width="68" height="64.8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="112" y="110.84" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">40%</text><rect x="78" y="54.3" width="68" height="19.1" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="112" y="68.882" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">12%</text><rect x="78" y="51.8" width="68" height="2.5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="234" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">forest</text><text x="234" y="42" font-size="15" fill="#a9b7c6" text-anchor="middle">191</text><rect x="200" y="165.8" width="68" height="50.2" fill="#232b36" stroke="#a9b7c6" stroke-width="2"/><text x="234" y="195.89000000000001" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">31%</text><rect x="200" y="63.7" width="68" height="102.1" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="234" y="119.75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">63%</text><rect x="200" y="54.0" width="68" height="9.7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="70" y="60" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">0.2%</text><text x="276" y="62" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">6%</text><text x="276" y="112" font-size="15" fill="#c084fc" text-anchor="start">late</text><text x="276" y="130" font-size="15" fill="#c084fc" text-anchor="start">transition</text><text x="276" y="186" font-size="15" fill="#a9b7c6" text-anchor="start">earlier</text><text x="70" y="182" font-size="15" fill="#6aaeff" text-anchor="end">up high</text><text x="70" y="110" font-size="15" fill="#facc15" text-anchor="end">early</text><text x="200" y="240" font-size="15" fill="#34d399" text-anchor="middle">green: standing on their own</text></svg>
```

What stopped the city's figs? The team's explanations include routine pruning, the young age of the trees and a climate that is harsh on roots [@cas2026]. The comparison with systems is this lesson's and has a limit, because a plant has no project. Even so, it is a useful reminder: many start, somebody is always pruning, and the middle of the road can last a lifetime.

Another study from the same garden brings the detail the metaphor lacks. When the fig's roots reach the ground, the nitrogen and phosphorus in the host's leaves decrease [@mo2024]. The new one does not grow alongside free of charge. It feeds on what kept the old one going. In a bank, that means the same people, the same budget and the same change window.

And there are those who protect the fig. In an Iban community in the Indonesian part of Borneo, 30 of the 32 people interviewed associate large figs with beings it is dangerous to disturb. That is why the trees are spared when land is cleared, and 1% to 2% of the farmland is preserved [@parikesit2025]. The same plant that a technology text calls a strangler is, there, what nobody cuts.

## The idea was already eleven years old, and it came from a bank
Before the plant, the method had the name of a fable. In the early 1990s, Michael Brodie and Michael Stonebraker used *Chicken Little* for migration in small steps, with pieces in between old and new and a way back at every step [@brodie1993, p. 3 and 8-9].

One of the cases was a large bank's cash management system. It had about 8 million lines in 40 modules, with 1 to 2 million cheques a night and 16 million dollars a year in machines and support. Some 300,000 lines no longer served any purpose [@brodie1993, p. 24 and 26].

The bank imposed three rules on the plan, and they are the best cut-over criterion we found from that decade [@brodie1993, p. 26-27]:

1. no step spends more than ten person-years;
2. no step lasts more than a year;
3. each step pays back its cost within a year.

The result was seven steps. The sixth, moving the code that prepares the data, did not pay for itself, and the authors admit to breaking the rule. The seventh, moving the balances, was "trivial" to justify, because it allowed the mainframe to be retired [@brodie1993, p. 30]. Hold on to that shape. The greatest value lives at the end, behind a step nobody wants to pay for.

The report's epilogue is its most honest part. After about a year, both migrations described were still in the detailed planning of the **first** step [@brodie1993, p. 52]. The method born to avoid endless projects already knew slowness.

## Some think the old one does not need to die
The fig comes with a built-in goal: the host leaves the stage. Eric Evans, the author of domain-driven design, disagrees with the goal. In a 2013 text about starting new work surrounded by old systems, he describes strategies in which you open a **bubble**, a small clean area protected by a translator. In its most common form, the bubble is temporary: discipline slackens, the translator gets holes and the good code is reabsorbed by the old system [@evans2013, p. 2 and 8].

And he goes further. Treating complete replacement as the final goal would be a treadmill that leads nowhere. If the old system is stable, is not part of what sets the business apart and gives access to what it holds, why not leave it alone [@evans2013, p. 17]?

::: debate Replace or live together?
**Replace.** Cartwright and colleagues saw organisations stuck in half-done programmes, which never switched anything off and therefore never harvested the savings or the lower risk [@cartwright2024]. For them, removal is the proof.

**Live together.** For Evans, the energy spent rewriting what works is missing where the business needs to innovate [@evans2013, p. 17].

**Where each is right.** Look at three things about the old system: what it costs standing still, whether anyone can still repair it and how often the business needs to change it. Cheap, supported and quiet, Evans wins. Expensive, without people or changed every week, Cartwright wins. One bank may have both cases on different floors.
:::

The definition below is for those who chose to replace. Those who chose to live together need something else: a stable contract with the old system, and the honesty not to call it a migration.

::: definicao Replacement by journeys, in this lesson
A process in which (1) there is a point where requests can be **diverted**; (2) each journey moves from old to new by a **criterion agreed beforehand**, with a way back; and (3) the code, the data and the cost that served that journey are **removed** from the old system. Without the third item, what you have is one more layer.
:::

AWS sums up the phases as transform, coexist and eliminate [@awsfases2026]. The definition above puts the weight on the third, for a reason that the "Watch it run" part proves.

## What stays with the neighbouring lessons
The comparison with the single switch is in [aula:bigbang]. Where to begin is the subject of [aula:primeirajornada]. The piece that diverts, with its risks, is in [aula:fachada]. Comparing answers without affecting anyone is [aula:sombra]. Dividing by domain, group or percentage is [aula:coorte]. One whole journey, from diversion to shutdown, is told in [aula:extrato]. The general cost of keeping two worlds is in [aula:dualrun]. Four questions remain here: where the idea came from, how to decide that **one journey** may move forward, what happens when everything stops halfway and what both sides cost in the meantime.

# imagine
## What the flyover shows and what it hides
**Where it is right.** The city keeps moving. Each diverted lane is a test with real cars, and the old flyover waits, whole, while the doubt exists.

**Where it misleads.** Cars have no memory. Whoever used the old flyover yesterday can use the new one today, and nothing needs to be carried from one to the other. A customer leaves a trail: the transfer made in the morning in one system has to appear in the afternoon in the other. On the flyover there is no synchronisation.

**What it hides.** Nobody keeps an old flyover standing because "a lorry still goes by once a month". It takes up land, spoils the view and frightens people. The old system is invisible to those who do not pay its invoice. Demolition, which in the city is the moment for the photograph, is in software the task left for next quarter.

# preveja
## 0.5% of how many requests?
The program compares one number with another: measured error against limit. There is a question it does not ask. **Measured over how many requests?**

Alameda's statement enquiry receives a million a day, and 5% is 50,000. Another of the bank's journeys, the one for contract copies, receives 200. Suppose both use the same rule: move forward if the measured error does not exceed 0.5%. The program calculates the chance of moving forward when the **true** error is good (0.2%), bad (0.8%) or terrible (1.4%).

```python rodar
LIMIT = 0.005


def chance_of_advancing(requests, rate):
    allowed = int(requests * LIMIT)
    term, total = (1 - rate) ** requests, 0
    for k in range(allowed + 1):
        total += term
        term *= (requests - k) / (k + 1) * rate / (1 - rate)
    return total


print("requests   true 0.2%   true 0.8%   true 1.4%")
for requests in [200, 1000, 5000, 50000]:
    p = [chance_of_advancing(requests, r) for r in (0.002, 0.008, 0.014)]
    print(f"{requests:8}" + "".join(f"{x:12.0%}" for x in p))
```

With 50,000 requests, the rule is always right. With 200, it lets through half of the bad systems and almost one in four of the terrible ones. The sum is this lesson's and assumes that one error does not pull another.

The 0.5% limit looked like the criterion. It is half of the criterion. The other half is the amount of proof. The lesson [aula:primeirajornada] shows the rule of three: to claim, with 95% confidence, that the error is below 0.5%, you need 600 requests **with no error at all**.

The consequence is good news for small journeys. They do not need more days at 5% of the traffic. They need another kind of proof: replaying old requests, comparing answers, checking by hand. The percentage wave is a tool for those who have volume.

## The average hides who suffers
An error of 0.2% looks excellent. It is 100 failures in 50,000. If all hundred belong to people using a screen reader, or to joint accounts, the system is broken for those people and the dashboard is green. Ask for the error **by type of customer and by type of request** before looking at the total. When the groups are small, go back to the previous section: a group's average needs proof too.

## The last step carries almost everything
There is one forecast almost every team gets wrong: that the first waves have already shown how the system behaves under load.

The tax department of Rio Grande do Norte, a state in Brazil's Northeast, replaced its services portal in 2017. Yan Justino, in a master's dissertation at the Federal University of Rio Grande do Norte, recorded each month. The pilot opened in June with 939 people. In July there were 4,079, in August 5,162. In September the old portal was switched off, and the new one served 11,156 people [@justino2018, p. 73-74].

Look at the requests, not at the people. In August there were 652,000. In September, **3.9 million** [@justino2018, p. 74]. Three months of waves had exercised, at most, 17% of the following month's load.

```svg alt="Seven bars of requests per month, in millions: 0.2 in June, 0.5 in July, 0.7 in August; after the shutdown, 3.9 in September, 4.0, 4.3 and 4.4 in December" legenda="To the left of the dashed line, three months of waves. To the right, the month everyone came in. The step is the load no wave had shown. Data from Justino, 2018."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M22 206H386" stroke="#a9b7c6" stroke-width="2"/><rect x="28" y="199.3" width="38" height="6.7" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="47" y="192.302" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0.2</text><text x="47" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">June</text><rect x="79" y="189.5" width="38" height="16.5" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="98" y="182.51" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0.5</text><text x="98" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">July</text><rect x="130" y="183.8" width="38" height="22.2" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="149" y="176.832" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0.7</text><text x="149" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">Aug</text><rect x="181" y="73.7" width="38" height="132.3" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="66.74000000000001" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3.9</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">Sept</text><rect x="232" y="68.6" width="38" height="137.4" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="251" y="61.639999999999986" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4.0</text><text x="251" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">Oct</text><rect x="283" y="60.3" width="38" height="145.7" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="302" y="53.27600000000001" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4.3</text><text x="302" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">Nov</text><rect x="334" y="54.8" width="38" height="151.2" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="353" y="47.76799999999997" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4.4</text><text x="353" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">Dec</text><path d="M176 40V206" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="168" y="56" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">old one off</text><text x="168" y="84" font-size="15" fill="#a9b7c6" text-anchor="end">million requests</text><text x="168" y="102" font-size="15" fill="#a9b7c6" text-anchor="end">a month</text></svg>
```

The author describes that moment as one of apprehension for the team. The average response time stayed close to 200 milliseconds, and the portal coped [@justino2018, p. 74]. Between June and December, operations watched everything closely and added resources before they were needed [@justino2018, p. 74]. It is a Brazilian case that ended well, with a shutdown date and a short timescale. And it teaches us to distrust the curve: the people who come in first are few **and use it less**. The load arrives at the end, all at once, even in a gradual plan.

# rodar
## The total size falls only when somebody deletes
The first pass's drawing shows two numbers that add up to 100. They are requests. What the team maintains is something else: code, data, screens, rules, on-call shifts. Those do **not** add up to 100.

::: teorema While nothing is removed, everything grows
Let $A$ be the size of the old system, $N(t)$ that of the new one by time $t$, $R(t)$ what has already been removed from the old one and $P(t)$ the temporary pieces. What the team maintains is
$$ M(t) = A - R(t) + N(t) + P(t) $$
If $R(t) = 0$, then $M(t) > A$ for every $t$ at which something new has come in. Maintenance falls below the starting level only when $R(t) > N(t) + P(t)$.
:::

::: demonstracao
The definition of $M$ is a sum of stocks. With $R=0$, $M(t) - A = N(t)+P(t) > 0$. In the general case, $M(t) < A$ is equivalent to $R(t) > N(t)+P(t)$.
:::

It is arithmetic, and it still surprises those who follow the project by the percentage diverted. With 90% of the requests on the new system and nothing deleted, the dashboard says 90 and the team looks after almost double.

A Brazilian case measured this. Caio Loureiro, in a master's dissertation at the University of São Paulo, followed for three years the replacement of a large internet company's billing system, using this same strategy [@loureiro2018, p. 33]. At each milestone, he counted the code of all the systems involved.

```svg alt="Line of total code: 200 thousand at the start, 259 and 262 thousand at the first two milestones, 258 thousand at the third, 153 thousand at the fourth and 154 thousand at the end" legenda="Above the dotted line, the team was looking after more code than on the first day. The fall happens at the milestone devoted to deleting, with nothing migrated. Data from Loureiro, 2018."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M36 214H388" stroke="#a9b7c6" stroke-width="2"/><path d="M36 94H388" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="3 6"/><path d="M50 94.1L115 58.9L180 57.0L245 59.0L310 122.3L375 121.8" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linejoin="round"/><circle cx="50" cy="94.1" r="5.5" fill="#6aaeff"/><text x="50" y="81.12" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">200</text><text x="50" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">start</text><circle cx="115" cy="58.9" r="5.5" fill="#facc15"/><text x="115" y="45.900000000000006" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">259</text><text x="115" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1st</text><circle cx="180" cy="57.0" r="5.5" fill="#facc15"/><text x="180" y="44.03999999999999" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">262</text><text x="180" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2nd</text><circle cx="245" cy="59.0" r="5.5" fill="#facc15"/><text x="245" y="45.96000000000001" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">258</text><text x="245" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3rd</text><circle cx="310" cy="122.3" r="5.5" fill="#34d399"/><text x="310" y="146.26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">153</text><text x="310" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4th</text><circle cx="375" cy="121.8" r="5.5" fill="#34d399"/><text x="375" y="145.78000000000003" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">154</text><text x="375" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">end</text><text x="368" y="65.20000000000002" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">delete only</text><text x="200" y="22" font-size="15" fill="#a9b7c6" text-anchor="middle">thousand lines, old and new together</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">project milestones, over three years</text></svg>
```

The old system and the new services together had 199,761 lines at the start. Six months of deliveries later, 258,546. At the second milestone, 261,589: **31% more** [@loureiro2018, p. 69 and 82]. The complexity measured by the tool had risen by 37% [@loureiro2018, p. 69 and 82]. Two years after the start, the author writes that lines, classes and accumulated debt had only increased, and that the team was confused about which system did what, because the migrated code was still in the old one [@loureiro2018, p. 94].

The fall came at a milestone in which **nothing was migrated**. The team stopped in order to delete. The total fell to 152,881 lines, and the estimated debt from 1,656 to 660 days [@loureiro2018, p. 98]. The recurring billing routine, migrated at the first milestone, was removed only then, two years later [@loureiro2018, p. 95].

The author is careful, and we should imitate him. Part of the fall is dead code and abandoned tests that had nothing to do with the migration, and that blurs the result [@loureiro2018, p. 97]. It is a single company, and the person measuring worked there [@loureiro2018, p. 2]. The shape of the curve, however, is the theorem's: it rose while things were being created and fell when they were removed.

## The race against those still building on the old one
The old system does not stand still. Laws change, products are born, defects appear, and all of that goes into the place that already works.

::: teorema The timescale depends on the difference, not on the speed
There are $L$ units of work left in the old system. The team migrates $m$ a month, and the business adds $g$ a month to the old one. If $m > g$, the end comes in $L/(m-g)$ months. If $m \le g$, it never comes.
:::

::: demonstracao
What is left changes by $g - m$ a month. Starting from $L$, it reaches zero after $L/(m-g)$ months if $m-g>0$. Otherwise, it never decreases.
:::

| Migrated a month | Added to the old one a month | Months to the end, with $L=100$ |
|---|---|---|
| 5 | 0 | 20 |
| 5 | 2 | 33 |
| 5 | 4 | 100 |
| 5 | 5 | never |

Read the second column. Lowering $g$ from 4 to 2 cuts 67 months, without hiring anyone. Will Larson, who has led large migrations, puts this step before all the others in the final phase: making sure that everything new is born in the new place, so that time starts working in your favour [@larson2018].

The rule has a cost that needs to be said out loud. "Nothing new in the old one" means that somebody will hear "no" or "wait". In the company of the Brazilian study, the old system was frozen and still received changes at **every** milestone, always because of a business emergency [@loureiro2018, p. 105]. A freeze without exceptions does not exist. What exists is a short list of exceptions, with the name of whoever authorises them.

## One journey at a time finishes sooner, and does not only look tidier
With several teams, the temptation is to open all the journeys together. The dashboard fills up with advancing bars.

::: teorema Opening everything together helps nobody and delays almost everyone
A team has $n$ equal journeys, each with $c$ months of work. In a queue, journey $i$ ends in month $ic$, and the average completion is $c(n+1)/2$. With all of them open and the effort split equally, they all end in month $nc$. The sum of the months in which some journey lives on both sides is $nc$ in the queue and $n^2c$ in parallel.
:::

::: demonstracao
In the queue, journey $i$ takes up the months from $(i-1)c$ to $ic$. The average of $ic$ for $i$ from 1 to $n$ is $c(n+1)/2$, and coexistence adds up $n$ periods of $c$. In parallel, each journey receives $1/n$ of the effort and needs $nc$ months; all $n$ coexist for that whole time, which adds up to $n \times nc$.
:::

With six journeys of four months, the queue delivers the first in month 4 and accumulates 24 months of coexistence. The parallel plan delivers everything in month 24 and accumulates **144**. The last journey ends on the same day in both cases. What changes is what you learn on the way, how many temporary pieces stay up and what is left if the money runs out in month 12: three journeys finished, or six half done.

The model assumes a single team and journeys with no links between them. With two independent teams, two queues. When two journeys write the same data, they may need to go together, and then they form one larger journey. The practical rule: count the open ones and explain each one beyond the first.

## Why the middle looks like a good place to stop
Now the central point of the lesson. A board approves the first journey, sees a result, approves the second. At some point it looks at the next and asks: "does this one pay for itself?". The program below simulates Alameda with six journeys, four months each, over a horizon of four years. The figures are invented, in thousands.

The middle column adds up what each journey saves and what it cost. The one on the right includes what no journey "has": the bridge between the two systems, 40 a month, and the old system's fixed cost, 120 a month, which disappears only at the end.

```python rodar
MONTHS, TAKES = 48, 4  # horizon and months per journey
FIXED, BRIDGE = 120, 40  # old system and temporary pieces
journeys = [
    ("statement", 500, 30),
    ("balance", 450, 25),
    ("details", 400, 20),
    ("payments", 600, 8),
    ("fees", 700, 5),
    ("archive", 650, 2),
]


def result(count):
    total = 0
    for i, (_, cost, saving) in enumerate(journeys[:count]):
        total += saving * (MONTHS - TAKES * (i + 1)) - cost
    end = TAKES * count
    complete = count == len(journeys)
    bridge = BRIDGE * (end if complete else MONTHS)
    old = FIXED * (MONTHS - end) if complete else 0
    return total, total - (bridge if count else 0) + old


print("stop after   journeys only   with bridge and old")
for c in range(len(journeys) + 1):
    only, everything = result(c)
    print(f"{c:10} {only:15} {everything:21}")
```

The middle column advises stopping after the third: from then on, each journey costs more than it earns. The one on the right says that **any stop in the middle is worse than not having started**, and that going to the end is the only good option.

::: teorema The last journey pays for all of them
Let $b_i$ be the monthly saving of journey $i$, $k$ the monthly cost of the bridge and $F$ the old system's fixed cost, which ends only when nothing depends on it any more. With all the others complete, finishing journey $n$ is worth, per month,
$$ b_n + k + F $$
and any earlier journey is worth only $b_i$.
:::

::: demonstracao
Before the last one, the company pays $k$ and $F$ and receives the savings of the completed journeys. On completing a journey that is not the last, $k$ and $F$ continue, and the difference is $b_i$. On completing the last, nothing depends on the old system or on the bridge: $k$ and $F$ disappear, and $b_n$ comes in as well.
:::

At Alameda, the "archive" journey saves 2 a month. It is the weakest on the list. Finished last, it is worth 162. The board's mistake is to assess **one journey at a time** in a project whose prize belongs to none of them.

Two pieces of advice follow from the theorem. At approval, ask for a decision on the whole, with the prize at the end in writing, and the right to review. In the middle, when discussing the next one, compare what is **left to spend** with everything the end releases. What has already been spent does not count; [aula:dualrun] shows why.

### The closer to the end, the more finishing is worth, and the fewer people want it
Use the same table to look from month 12, with three journeys ready. Stopping there leaves the result at −230. Finishing takes it to 2,104. The decision to continue is therefore worth **2,334**, more than starting the whole project was worth.

This is general. With each completed journey, its cost leaves the list of what remains, and the prize at the end is still there. The value of continuing rises precisely as enthusiasm falls: the visible functions have been delivered, the sponsor has changed jobs and what is left is the archive and the fees.

An organisation that decides stage by stage, with different people at each stage, tends to err always in the same direction. Three protections help, and all of them need to exist **before** the start. Set aside the removal money in the initial budget, on a separate line that cannot be transferred to new functions. Write into the approval that interrupting requires a proposal with a price, and not a silence. And give the decision to close to whoever pays for the old system, because they are the ones who go on feeling it after everyone else has left.

::: limite When the advice changes
If $k + F$ is small, the prize at the end disappears, and stopping may be the best decision. In the example, that happens when the old system is cheap and sits behind a stable facade. The model also assumes that the old system's cost is almost all fixed and that the promised savings appear. The lesson [aula:dualrun] shows cases in which they did not. Finally, it does not see risk: a cheap old system with no support may be the company's most expensive item on the day it fails.
:::

# linhas
## Lines 1 and 6: the wave and the journey are different axes
The program has a list of waves and no list of journeys. It is a simplification that confuses real projects. The **wave** says how many people. The **journey** says which whole task.

"Checking the statement" is a journey: it starts with a user's question and ends with the answer. "The dates module" is not. Cartwright, Horn and Lewis tell what happens when the division follows the way the system was built: the team delivers 80% of the steps and still cannot complete one process from end to end in the new system. The report says eighty, and there is nothing to use. They prefer to measure by process completed **entirely** in the new place [@cartwright2021b].

A quick test separates the two cases. Complete the sentence "from Tuesday, anyone who wants to ___ no longer touches the old system". If the gap accepts only the name of a table or a component, there is no journey yet.

### Coupling decides the size of the piece
One journey at a time assumes that they come loose. They do not always. At the airport Strobl followed, the initial plan spread the functions over releases. Only when building a prototype did the team see the extent of the links, and it had to rethink the strategy. The pieces that could be moved in one go were large, small single switches inside the gradual plan [@strobl2019, p. 57].

Their way out was to cut along another axis. First, the new system came to distribute data to its neighbours, with the old one still calculating. Then it came to receive and validate the inputs. Last, it took over the calculation and became the source, writing back to the old one [@strobl2019, p. 57-59]. Output, input, core: three steps in which the end user hardly appears.

Cutting by journey is the best starting point, because it gives visible value and a clear end. When the journeys share a core that cannot be split, cutting by the **system's role** is the alternative. Decide after a prototype, not before.

## Lines 2 and 3: a criterion has six questions
Error is the most visible measure. On its own, it approves systems that should wait. A journey that reads and one that moves money need the same questions and different answers. The values are examples from this lesson.

| Question | Statement (reads only) | Transfer (moves money) |
|---|---|---|
| Is the result **right**? | 99.99% of answers equal to the old one's, differences explained | 100% of balances checked at the end of the day, zero difference |
| Does the service **respond**? | Error up to 0.5% and no slower than the old one | Error up to 0.1%; no operation without a defined answer |
| Is there enough **proof**? | One day at 5% | One month-end and one payday |
| Can it take the **load at the end**? | A test at 150% of the month's peak | The same, with the queue full |
| Can you go **back**, and until when? | At any time | Until the first operation only the new one knows |
| What will be **removed**, and on what day? | Screens, queries and nightly routine, 30 days later | Rules, tables and access, after the month-end |

The first four authorise you to **enter**. The fifth authorises you to **take the risk**. The sixth authorises you to **count it as done**, and is the one usually missing. A journey without a removal date has moved to another phase, and has not ended.

The answer "right" deserves care. The old system also makes mistakes, and "equal to the old one" may copy a defect. The lessons [aula:sombra] and [aula:dualrun] deal with how to classify the differences.

### Compared with what?
The 0.5% limit is absolute. If the old system fails 0.1% of the time, the new one can be four times worse and still pass. If the old one fails 0.7%, a new one better than that is turned down. The fairer criterion compares the two **over the same period**, with similar people, because a payday Monday is hard on any system.

The Meta team took this further in the app it rewrote. Besides the waves, it kept a group that never received the new version, to know whether a change came from it or from the time of year. And it used as a signal the share of people who **chose to go back** to the old version: if it fell with each release, the new one was improving in the eyes of its users [@nijhara2026, p. 5].

The comparison group has an ethical cost and an expiry date. Those left out of a security correction, or stuck with a worse screen, pay for your certainty. In banking and in health, use the smallest group that answers the question, for a short time, and never to measure something you already know.

### Who signs the criterion
A criterion written by those who will be judged by it tends to end up comfortable. Split it into three signatures: users define **right**; operations defines **responds** and **load**; whoever pays for the old system defines **removed**. The team that builds proposes and measures. If one of the three signatures does not turn up, the project has discovered early that an owner is missing, and that alone was worth the sheet.

## Line 8: the way back the program assumes
`last_good` is the number that saves the night. It has a hole. Change the first error to 0.9 and run it.

```python rodar falha
waves = [5, 25, 50, 100]
errors = [0.9, 0.2, 0.3, 0.1]
limit = 0.5
for wave, error in zip(waves, errors):
    if error > limit:
        print(f"Back to {last_good}%.")
        break
    last_good = wave
```

The variable is born only when a wave succeeds. If the **first** one fails, the program does not know where to go back to and breaks in the middle of the emergency. The repair fits on one line: start with `last_good = 0`.

It is a beginner's mistake and also a planning mistake. "We go back to the last good wave" sounds complete, and nobody notices that the first wave does not have one. Zero per cent on the new system looks the same as the day before, and is not: the facade is installed, the data has started to be copied and some people have seen the new screen. **Rehearse going back to zero before you leave it.**

There is a second assumption on the same line. Going back by configuration works only if the old system received what the new one recorded. On a read-only journey, that comes free. On one that writes, it is the hardest work in the project, and belongs to [aula:fonteverdade] and [aula:corte].

## Line 10: stopping is a decision with a deadline
`break` ends the loop, and the program finishes with 25% on the new system. At the bank, the next morning exists. Both systems are on, the facade splits requests, and the cause of the 1.4% has not yet been found.

Line 9 records the reason. Three fields are missing: who investigates, by what day, and what happens if the date arrives with no answer. There are three acceptable endings: correct and try again, retreat to zero and dismantle, or change the criterion with the signature of those who suffer the error. Staying at 25% for want of a decision is the fourth ending, and it is the one that happens by itself.

## What is not in the program: synchronisation
The two numbers on line 6 add up to 100, and the first pass says that no request is left without a destination. That is true of requests. For data, a whole piece is missing.

While the two parts coexist, a migrated function may need data that lives in the old system, and an old function may need what the new one recorded. AWS's guidance suggests a queue and an agent that updates the old database, with a warning: the two sides become equal only after some time, and this should be treated as a tactical solution [@aws2026]. Microsoft's reminds us that the two systems may need to call each other, and recommends a translator so that the new one does not inherit the old one's quirks [@azure2026]; that is the theme of [aula:acl].

Each of these pieces is code born to die. Count them in the plan. If the list of temporary pieces does not exist, it does not have an exit date either.

# quebre
## When the migration stops halfway, what remains?
Skipping the waves is the noisy mistake. The silent one is stopping between them. Four things stay behind, and none shows up as an incident.

**Both costs.** The old system goes on charging almost everything, and the new one charges its share.

**The bridge.** Facade, synchronisation and translators were made for months and become permanent infrastructure, with no owner.

**The doubt.** Anyone joining the team has to learn both, plus the rule that says which one counts. The answer usually lives in one person.

**The mistrust.** Larson observes that a migration left half done makes teams far more reluctant to join the next one, because every team that signs up is betting that you will finish [@larson2018].

Cartwright, Horn and Lewis describe the whole cycle. One organisation went through several modernisation programmes, of three to five years each. In all of them, at some point, the business changed faster than the plan, and they started again. In those that used gradual delivery, each attempt left **one more layer** of slightly newer technology on top of the old ones. None switched anything off [@cartwright2024].

Gradual, therefore, does not protect against failure. It changes the shape of failure: instead of a fall, a deposit.

## Six hospitals out of 170, for three years
The United States veterans' department has been trying to replace its health record since 2001. Three attempts were abandoned. The fourth began in 2017, with a plan in stages by region [@gao2026, p. 5-6]. The old one is more than 40 years old and has about 130 variations spread over the medical centres [@gao2026, p. 5].

The new one went into the first centre in October 2020 and into four more in 2022. In April 2023, with complaints from those giving care and those receiving it, the department suspended new sites. A sixth centre went in during 2024 [@gao2026, p. 2 and 7]. The pause lasted about three years.

Was it right to stop? The reasons were serious: 14 patient safety corrections had to come before any expansion [@gao2026, p. 9]. In September 2024, 69% of those answering the survey still disagreed that they were satisfied [@gao2025, p. 25]. Going on would have spread the harm. The pause is the cut-over criterion at work, on a national scale.

And it had a price. In March 2025, the audit projected that, eight years after the contract, 94% of the centres would still be on the old system [@gao2025, p. 22]. The estimates of total cost changed like this [@gao2026, p. 11]:

| Date of the estimate | Life cycle cost, in billions of dollars | What it covers |
|---|---|---|
| January 2019 | 16.1 | 10 years, contract, infrastructure and management |
| October 2022 | 49.8 | 13 years of implementation and 15 of operation, in 2022 values |
| February 2026 | 56.5 | Implementation to 2031, plus operation |

The three rows do not measure the same thing, and the right-hand column exists to stop you dividing one by another. Nor is the increase "the cost of the pause". The lesson that survives is more modest: the first estimate left out long-term operation, and a three-year stop in the middle forces everyone to redo all of them.

The migration restarted in 2026, with thirteen centres in six months, and it is expected to finish in 2031 [@gao2026, p. 9]. **A stop with a reason, a list of what to correct and a criterion for returning is different from abandonment.** Both look the same on the progress chart.

## How long does "halfway" last?
Nobody publishes a statistic of stalled migrations in companies. In our search a round and frightening number turned up, the percentage of projects of this kind that stall within the first ninety days. It came without a sample, a method or a source. We do not repeat it here; if it reaches your desk, ask where it came from.

There is one place where you can count: open source. Bruno Góis Mateus and Matias Martinez looked at 244 Android apps that had code in Kotlin, the newer language, almost always beside Java, the older one. They classified the history of each [@mateus2019, p. 24 of the PDF].

| What happened to the old code | Apps | Share |
|---|---|---|
| Reached zero | 63 | 26% |
| Decreasing, and still there | 52 | 21% |
| No downward trend, or growing again | 103 | 42% |
| Never existed: born in the new language | 19 | 8% |
| Other cases | 7 | 3% |

The grouping of the rows is this lesson's, from the authors' table. One in four had finished. Four in ten lived with both, with no clear trend towards leaving.

Be careful with the verb. The study does not ask whether anyone **wanted** to finish. The two languages work together in the same app, and coexistence may be a sensible choice. It is also a picture of 2017 and 2018, soon after adoption, and a small app is not a bank. What the table shows is what happens when coexistence is cheap: it stays.

Interviews with professionals say something similar. Hamdy Michael Ayas, Philipp Leitner and Regina Hebig heard 19 people from migrations to microservices. Many organisations consider the migration complete **even with parts in the old form** [@ayas2023, p. 14 of the PDF]. And teams treated the migration as a side activity, next to new functions [@ayas2023, p. 44 of the PDF].

Finishing, then, has two definitions in use. For those who pay, it is the last invoice. For those who build, it is when what used to bother them stops doing so. A project that does not choose one of the two at the start discovers the difference at the end, when the budget runs out.

## Why removal does not happen by itself
Loureiro asked exactly that in the company he studied, and found four reasons [@loureiro2018, p. 96]:

1. **The switch stayed.** The mechanism that allowed a return to the old path was kept after validation. While it exists, the old code has to exist.
2. **The pieces were glued together.** Classes from the old flow were also used, by mistake, in the new one.
3. **There was fear.** Without tests and without certainty about who used what, caution said not to touch.
4. **Nobody was the owner.** Several teams worked on the same subject, and knowledge did not circulate.

The first deserves attention, because it is a virtue past its expiry date. The switch that gives a safe way back **is** the same one that holds the old system in place. At the third milestone, the team removed the switch and the code soon after validation, and the total code fell for the first time [@loureiro2018, p. 91 and 93]. The difference between the milestones was one more task on the list.

Political economy has a name for the wider phenomenon. Kevin Murphy, Andrei Shleifer and Robert Vishny modelled reforms in which part of the economy follows a new rule and part an old one; resources run to where the rule is more advantageous, and the whole may produce less [@murphy1992]. The analogy with systems is this lesson's. When two paths are open, each area uses the one that suits it, and coexistence gains defenders who did not exist at the start.

## Hope is not a removal plan
The frankest text we found on switching systems off comes from people who do it at enormous scale. Hyrum Wright, in a chapter of a book on engineering at Google, begins by admitting that the company is still learning, and that a badly retired system may cost **more** than one left in peace [@wright2020].

He separates two kinds of retirement. The **advisory** kind announces that something better exists and hopes people will move. It is useful for advertising the new system and slightly reduces new uses of the old. It hardly ever makes anyone leave. The **compulsory** kind has a date, and after it whoever stayed behind stops working. To succeed, it needs three things [@wright2020]:

1. **A team of its own**, which helps each area to leave. An order without help becomes an unfunded task, and breeds anger.
2. **Authority to keep the date**, after enough warnings. If the last area can veto it, it was not compulsory.
3. **An explicit owner.** Without one, no warning moves the work.

Two practices in the chapter suit companies of any size. Switching the old system off for short, announced periods, each longer than the last, reveals dependencies nobody knew about. And celebrating each deleted piece the way you celebrate a delivered function gives the team progress it can see [@wright2020].

The account has the bias of its place. Google keeps almost all its code in one repository and can see who uses what. In a bank with suppliers, packages and spreadsheets, finding the last dependency is much harder. The direction of the advice survives: **those who cannot oblige must at least help; those who do neither are waiting**.

### A country that put an expiry date on its systems
Estonia tried to solve the problem by rule. The government decreed that technology solutions of material importance must never be more than 13 years old, reports Robert Charette in an engineering magazine [@charette2020]. The idea is elegant: the question stops being "why replace it?" and becomes "why not yet?".

The context calls for care. The country rebuilt its infrastructure almost from nothing in the 1990s, after independence, and so began with little that was old [@charette2020]. We found no assessment of how many systems meet the deadline or of what the rule costs, and we did not read the decree, only the account of it. A fixed expiry date can also order the replacement of something that works well. As a provocation for your company, the exercise is worthwhile: how old is the oldest system, and who decided that it stays?

## Two that reached the end
Without complete cases, this lesson would become a collection of warnings.

**The Rio Grande do Norte portal** went from pilot to shutdown in three months, from June to September 2017 [@justino2018, p. 73-74]. The new code ended up with about 247,000 lines, against 282,000 for the old, divided into nine sets with separate maintenance [@justino2018, p. 73]. The system hardly shrank; it became divisible. The short coexistence helped: there was no time for the old one to gain defenders.

**The insurer described by Cartwright, Horn and Lewis** started with home insurance, chosen because it balanced risk and revenue. It built the whole set of questions before switching, opened a trial phase for those who wanted it, decided in a go or no-go meeting, and redirected customers over several weeks: 1%, 5%, 10%, up to 100%. Only then did it move on to vehicle insurance, and it repeated the process until the old system was switched off [@cartwright2021]. It is a consultancy's account, with no dates or costs.

What the two have in common is what the stalled ones lack: one **whole** piece at a time, a scheduled decision and a shutdown that was part of the plan. They differ in almost everything else. Two well-told stories do not measure the chance of finishing. They help you design your own.

The contrast is in two British public cases told in [aula:dualrun]: a police system that kept one of its two old ones and saw the expected saving fall from 46% to 12%, and a border programme in which keeping the old systems cost more than building the new.

## When stopping halfway was the right decision
Fowler's original note opened that door, and there are cases that go through it.

Diogo Faustino and colleagues, in Lisbon and Coimbra, divided an academic system in two stages: first into well-separated modules inside the **same** program, then into microservices. The first step required changes to more than half of the domain's entities. The second was largely repetitive mapping of calls, and it worsened the performance of functions that exchanged a lot of information. They recommend the single, well-divided program as an intermediate stage, and treat going beyond it as a choice to be weighed [@faustino2022, p. 4-6, 9 and 10]. It is one case, with one kind of code.

Some have gone to the end and come back. Ruoyu Su, Xiaozhou Li and Davide Taibi looked for accounts of returns from microservices to a single program and found four, with five main reasons: cost, complexity, scalability, performance and organisation [@su2024]. Four accounts do not measure frequency. They show that the destination can be reviewed too.

What separates stopping well from stopping badly? The cases suggest three signs. The middle is a **place**, with a name and a design, and not an interruption. The temporary pieces were removed or promoted, with an owner and a budget. And somebody wrote down that it is over. Faustino's modular program meets at least the first. Cartwright's deposit of layers meets none.

::: exemplo An orderly stop, in five lines
"On 30 June we close the migration of customer details with three of the six journeys on the new system. The others stay on the old one for an indefinite time, because it is supported until 2031 and costs 9 a month. The facade becomes a service of the channels team. The address synchronisation has been removed: the new system is the owner. We will reopen the decision if support changes or if the cost goes above 20."
:::

## What keeping both sides costs
The lesson [aula:dualrun] works out the month and the contract. What matters here are the costs that arise **because this is a piecemeal replacement pattern**. Few have been measured. We gathered the ones we found, with their context alongside.

| What costs | Measure | Where |
|---|---|---|
| Extra code in the middle of the road | +31% of lines and +37% of complexity at the second milestone | Billing at a Brazilian company, one case [@loureiro2018, p. 69 and 82] |
| Weight of the program with both versions | about 1.2 times the original, back to 1 after removal | Meta mobile app, the company's own account [@nijhara2026, p. 9] |
| The team's time checking and supporting | 308 people in the central office and 156 volunteers for the first group of 2026 alone | Veterans' health record [@gao2026, p. 15-16] |
| Time with two payroll systems | shortened by about 3 years, partly because of the cost and complexity of running both | Government of Canada [@oag2026, p. iii] |
| A change repeated by hand across a huge code base | about 2 years to change one type of identifier | Google, the company's own account [@ziftci2025, p. 3 of the PDF] |

No row can be added to another. They tell you where to look.

The second row is the most interesting, because the cost stayed **low**. The team compiled the two versions of the app as isolated parts that cannot see each other, and shared what was common. Removing the old one became deleting a piece from the assembly, with no audit [@nijhara2026, p. 8]. They migrated in waves of 1%, 10%, 50% and 100%, with a permanent group kept off the new version for comparison [@nijhara2026, p. 5]. The price of coexistence depends on the **design of the cut**: the less the two parts mix, the less it costs to keep them and the less it costs to separate them.

The account calls for a discount. It is the authors assessing their own system, on one platform, with expressions such as "near-zero" in place of counts [@nijhara2026, p. 9-10].

### The sheet for the middle, filled in
Alameda pays 40 a month for the bridge. Where does the number come from? The table opens up the sum, in thousands, with invented figures. The column that matters is the second.

| Line | Does it depend on how many journeys are open? | With 1 open | With 3 | With 6 |
|---|---|---|---|---|
| Running the facade | No | 10 | 10 | 10 |
| On-call staff who know both sides | No | 7 | 7 | 7 |
| Synchronising data | Yes, 9 each | 9 | 27 | 54 |
| Checking and explaining differences | Yes, 5 each | 5 | 15 | 30 |
| Testing twice | Yes, 5 each | 5 | 15 | 30 |
| Making the same change in both | Yes, 4 each | 4 | 12 | 24 |
| **Total per month** | | **40** | **86** | **155** |

Almost the whole bill varies with what is **open**, and not with the size of the system. The plan of four months per journey, in a queue, costs $24 \times 40 = 960$. The same work with all six open costs $24 \times 155 = 3{,}720$, almost four times as much, to finish in the same month.

The table also gives the right question when someone asks to open one more: "who pays the 23 a month, and for how many months?". Without an answer, the new journey waits for the previous one to leave. Replace the figures with your own. The line that surprises most is usually the one about differences, because it consumes those who know the business best, and they already had a job.

### The change made twice
There is a cost that almost never gets into the spreadsheet. While the journey coexists, a new rule has to hold on both sides. If the bank receives 12 mandatory changes a year and 4 touch coexisting journeys, that is 4 changes made, tested and released twice. Worse: they need to go in **at the same moment**, or the customer gets different answers depending on the route.

The sum suggests a tactic. Keep few journeys in coexistence at a time, for a short time. Six journeys open at once expose each change to the chance of landing in six places. A queue, with one or two open, costs less than a dashboard with all of them at 40%.

## Does artificial intelligence shorten the tail?
The last part of a migration is long and dull: hundreds of small places, each with its exception. Celal Ziftci and colleagues, of Google, describe a change of identifiers that, done by hand, had taken about two years. With a process that locates the places and uses a language model to propose the change, three people did 39 migrations in twelve months. The model generated 74% of the changes submitted, and the team **estimated** half the time [@ziftci2025, p. 1 of the PDF].

It is promising, with three cautions. The time saved is an estimate by those who did it. The changes were of the same type, the best case for automation. And what stalled the migrations in the cases above was not typing code: it was knowing who uses it, deciding to delete and signing underneath.

## Who looks after the old one
A project of this kind tends to divide people into two groups without saying so. One builds the new system, learns the technology the market asks for and presents results. The other keeps the old one standing, answers at night and replies to the first group's questions. The long timescale, which looks like prudence in the spreadsheet, is for that second group a season in a place everyone says is going to end.

Deal with this in the plan. Rotation between the two sides, a part in designing the new system, recognition for each journey **removed** and a frank conversation about what each person will do next. Larson recommends keeping most of the celebration and recognition for completion, because starting without finishing often creates more debt [@larson2018]. You can go further: celebrate with whoever switched the machine off, and invite whoever switched it on for the first time.

### The night calls the dashboard does not show
The scene is composite and fictional, with invented numbers. A publisher of school textbooks is moving the schools' orders to a new system, one journey at a time. Murilo leads nine people on the new side. Ismênia, with three colleagues, has kept the old one going for twelve years. The programme's dashboard shows journeys completed. On Friday she asks for her usual conversation with Cássia, the director, and brings two sheets.

The first is the on-call notebook. In six months there were 31 calls in the small hours, all answered by her team. In 22 of them the old system was fine: the failure was in the data copy between the two sides, a piece born with the new project. The second sheet is a job offer.

"I'm not asking for a rise," says Ismênia. "I'm letting you know. In the last two years, three people were promoted on the new side and none on mine. I get woken by the bridge that they built."

Murilo, called in afterwards, is surprised, and the surprise is sincere. He warned in March that the copy was fragile. The answer he got was a deadline. As the failures are fixed before eight in the morning, he concluded they had stopped.

### Three sums, and none of them is free
Cássia uses the timescale sum from "Watch it run". There are 60 units of work left in the old system. The team migrates 6 a month, and 2 new ones come in.

| Path | What happens | Months to the end |
|---|---|---|
| Leave it as it is, if Ismênia stays | $60/(6-2)$ | 15 |
| Leave it as it is, if she goes and the pace drops to 3 | $60/(3-2)$ | 60 |
| Rotation: three months at 4 a month, and then the pace returns | $3 + 54/(6-2)$ | 16.5 |

The rotation puts two people from the new side on call, with Ismênia beside them, and two from the old side into designing the next journeys. It costs a month and a half and the date Cássia had announced. The pace of 3 without Ismênia is a guess, and so is the return to 6. The sum does not prove the rotation right. It shows that the scenario nobody had written down is the most expensive one.

There is another reasonable way out: a bonus for Ismênia to stay until the end. It is quicker, delays nothing and recognises her work. But it keeps one person waking up for somebody else's piece, and it buys time instead of spreading what she knows.

### What is known about moving people around
A team at the Federal University of Pernambuco, in Brazil, listened to 48 people in a large software organisation that used job rotation. Variety and learning improved. Mental load and the risk to performance went up as well, and those who moved a lot received less feedback on their own work. The conclusion asks for balance [@santos2016]. Later, a questionnaire with 126 professionals from 40 companies brought a harsher result: the more intense the rotation, the **lower** the satisfaction and the **higher** the burnout [@santos2019, p. 142 and 143]. This is an association, and not proof of a cause. The authors point out that many other studies found the opposite, and that the sample was not drawn at random [@santos2019, p. 143 and 144].

We read the abstract of the first and the results and limits of the second. Both deal with moves between projects, and not between the old and the new sides of one system. The lesson for Cássia is about the dose: a three-month rotation, with a beginning and an end, chosen by those who go, and with someone to tell each person how they are doing.

**One step up.** A principal adds a fifth number to the programme's board: out-of-hours calls, by piece and by who answered. With it, Murilo would have known in April. Cássia looks at her own signature on the three promotions. She rewarded journeys completed, and those who held the completed journeys up at night did not appear in the criterion. The publisher did not forget Ismênia's team. It told them, twice a year, what they were worth.

::: exercicio Monday's answer
Write what Cássia says to Ismênia on Monday, in up to eight sentences. She cannot promise a promotion, because the committee only meets in May.
:::
::: solucao
One version: "I read the notebook. Of the 31 calls, 22 came from the data copy, and your team answered every one. I rewarded the journeys and did not look at this; the mistake is mine. From the 1st, two people from Murilo's team join the rota, and the copy becomes his. I want you in the design of the next three journeys, if that interests you. In May I will take your name to the committee, with the notebook, and I cannot guarantee the result. If the offer you have is better for you, I understand, and I ask that we agree the handover. What have I left out?"

**Marking, from 0 to 5.** It uses her numbers, and not a compliment (1). It owns the decision that caused the problem (1). It changes the rota with a date and an owner, without depending on her staying (2). It separates what is decided from what is not (1). Anyone who offers money and leaves the calls where they were loses a point.
:::

# agora
## A journey's contract, on one page
Fill in one of these sheets **before** diverting the first request. It is filled in for Alameda's statement enquiry, with invented values.

| Field | Answer |
|---|---|
| The journey, in one sentence | From the end date, anyone checking the statement does not touch the old system |
| Where the request is diverted | The channels facade, by account |
| Data that crosses the border | The day's entries, from old to new; nothing comes back |
| Criterion to enter | Six questions answered, with a name beside each one |
| Waves | 5%, 25%, 50%, 100%; at least 3 days and 50,000 requests in each |
| If it fails | Back to the previous wave; on the first, back to zero; cause within 10 days |
| Temporary pieces created | Facade, copy of entries, switch by account |
| What will be removed from the old one | 14 screens, 9 queries, 1 nightly routine |
| Removal date | 30 days after 100% |
| What releases the way-back switch | One month-end with no difference above 1 cent |
| Who signs "it is over" | Whoever pays the old system's bill |

Two fields do the hard work. "What will be removed" prevents the journey from reaching 100% and stopping there. "What releases the way-back switch" deals with the virtue past its expiry date: the switch has a day to die.

### The programme's dashboard fits in four numbers
The percentage of requests diverted is the number everyone asks for, and the one that says least. Follow these four each month:

1. **Journeys completed**, with removal done, out of the total.
2. **What left the old system**: lines, tables, routines, contracts. Choose one and do not change it.
3. **What went into the old system** in the same month, with who authorised it.
4. **Temporary pieces alive**, with the age of the oldest.

If the second stays at zero for three months, the meeting changes subject. The lesson [aula:medirmig] deals with the full dashboard.

### Before deleting, four precautions
Removal is the frightening part, and the fear has a point. A short script:

1. **Measure the silence.** Record who still calls the old part for a complete business cycle, which includes the month-end and, if there is one, the year-end.
2. **Switch off before deleting.** Block access for an hour, then for a day, then for two weeks, with notice and a quick way to switch it back on. Whoever needed it turns up [@wright2020].
3. **Separate code from records.** The program may go; the data may have a legal retention period. The legal team answers for that, and the question goes in writing.
4. **Really delete.** Code switched off and kept "to be on the safe side" goes on confusing newcomers. The version history already keeps the copy.

### When not to use the pattern
- **The system is small.** AWS and Microsoft say the same: rewriting it in one go may be more efficient [@aws2026; @azure2026].
- **There is nowhere to divert.** Without a common point of passage, the first project is to create that point, inside the old system.
- **Time is short and the old one has to go entirely.** Microsoft's guidance also lists this case [@azure2026].
- **The two cannot hold different truths.** A central bank's ledger of balances is the example in [aula:bigbang].
- **Nobody accepts freezing the old one.** By the sum about timescales, the end does not come.

## On Monday, in forty minutes
1. Choose a migration in progress. Write down what percentage of the requests has already been diverted.
2. Ask what has been **deleted** from the old system since the start. Ask for a number.
3. List the way-back switches still on, and for how long.
4. Schedule the removal of **one** of them within the next two weeks, with a name.
5. Count the changes that went into the old system last month.

## A conversation about stopping
Fictional characters. Three of Alameda's six journeys are ready, and Otávio, from the budget team, wants to close the project.

**Otávio:** "The next three cost 1,950 and save 15 a month. It does not add up."

**Lúcia:** "On their own, they do not. May I show you what they release together?"

**Otávio:** "Go on."

**Lúcia:** "When the last one leaves, 120 for the old system and 40 for the pieces in between stop. That is 160 a month that shows up in no journey."

**Otávio:** "And if we stop now and leave it as it is?"

**Lúcia:** "We go on paying the 160, plus what the new one costs. If the decision is to stop, I will respect it, and I want to stop properly: remove the synchronisation, give the facade an owner and write down for how long the old system is supported. That costs 180, and I have brought the list."

She did two things. She moved the comparison from "the next journey" to "what is left against what it releases". And she offered the alternative **with a price**, so that stopping was no longer the free option.

## Exercises
::: exercicio 1. Repair the start
In the first pass's program, the first wave has an error of 0.9. What happens? Change one line so that the result is correct, and say what it should show.
:::
::: solucao
The program stops with a `NameError`, because `last_good` does not exist yet. Write `last_good = 0` before the loop. The result becomes: wave of 5% with an error of 0.9%, back to 0%. In the real plan, the same line is called "rehearsal of the return to zero".
:::

::: exercicio 2. Proof for the small
The contract copy journey receives 200 requests a day. The limit is 0.5%. How many days at 100% of the traffic are needed to have 600 requests without an error? And at 5%? Propose another proof.
:::
::: solucao
At 100%, three days, if no error appears. At 5% it is 10 requests a day, and 600 take 60 days. The wave is no use here. Reprocess the last six months' requests, about 36,000, in both systems, and compare. Then switch it on for everyone, with a manual check in the first days and the way back ready.
:::

::: exercicio 3. The race
There are 240 functions left in the old system. The team migrates 12 a month and 7 come in. When does it end? The board offers to hire people to migrate 15 a month, or to back a freeze that lowers arrivals to 2. Which shortens it more?
:::
::: solucao
Today: $240/(12-7) = 48$ months. With more people: $240/(15-7) = 30$. With the freeze: $240/(12-2) = 24$. The freeze wins and usually costs less, but the sum does not show the price of saying "wait" to five requests a month. Take both numbers and the list of postponed requests.
:::

::: exercicio 4. Prove the break-even
In the model of the six journeys, ignore the execution time and call the horizon in months $H$. After some journeys are complete, what remains has total cost $C_r$ and total monthly saving $B_r$. Show the condition for finishing everything to be worthwhile, and calculate the smallest $k + F$ that justifies Alameda's last three with $H = 36$.
:::
::: solucao
Finishing costs $C_r$ and yields $H(B_r + k + F)$. It is worthwhile when
$$ k + F > \frac{C_r}{H} - B_r $$
The last three cost $600+700+650 = 1{,}950$ and save $8+5+2 = 15$. So $k+F > 1{,}950/36 - 15 = 39.2$. Alameda has 160, four times what is needed. With the old system at 20 a month and the bridge at 10, the sum would be 30, and stopping would be the right decision. The answer depends on the price of the old system, and not on the beauty of the new.
:::

::: exercicio 5. Read the curve
Use Loureiro's data: 199,761 lines at the start, 261,589 at the second milestone, 152,881 at the fourth. The old system had 104,381 lines at the end, out of a total of 153,686. (a) How much did the total rise and fall in relation to the start? (b) What share of the final code is still in the old system? (c) Is the sentence "the migration reduced the code by 23%" right?
:::
::: solucao
(a) $+31\%$ at the second milestone and $-23\%$ at the fourth. (b) $104{,}381/153{,}686 = 68\%$: three years on, the old system was still the larger part. (c) The number is right and the cause is not. Part of the fall came from dead code and abandoned tests that could have gone without any migration, as the author himself warns. A better sentence: "the total fell by 23%, through migration and cleaning combined, and the old system still holds two thirds of the code".
:::

::: exercicio 6. When the bridge is the best deal
A temporary piece costs 90 to build and 5 a month. It allows migration in waves and avoids, on average, a failure that would cost 400, with a chance of 30%. For how many months does the piece pay for itself? What does the result say about the removal date?
:::
::: solucao
The expected gain is $0.3 \times 400 = 120$. After construction, 30 is left, which pays for 6 months of operation. After that, it costs more than it avoids, unless there is another journey to use it. The removal date comes out of the sum, and not out of habit: six months, or a new justification.
:::

## A case with more than one defensible answer
::: exercicio 7. Qualifying question: the middle of the road at Cooperativa Vale do Ipê
Vale do Ipê is a fictional credit cooperative, with 310,000 members. It began 30 months ago to replace its core system by journeys.

**The facts.** Of the eleven journeys, five are at 100% on the new system: statement, customer details, cards, alerts and customer service. None has had its code removed from the old one. Another two, transfers and bills, have been at 40% for seven months. Four have not started: accounting, lending, fees and regulatory reports. The old system costs 380 thousand a month, 85% of it fixed, and the supplier ends support in 26 months. The bridge costs 95 thousand a month. The balance synchronisation failed four times in the last quarter, and in one of them 1,900 people saw the wrong balance for three hours. Six changes a month go into the old system; the team migrates the equivalent of nine. Of the eight people who know the old system, two retire within a year.

**The people.** The president wants to announce "85% of visits on the new system". The lending area does not accept a change before the harvest, five months from now. Internal audit asks for an end to two-way balance synchronisation.

Write the recommendation in up to one page: continue, stop or reorder, with criterion, order, cost and what would change your position.
:::
::: solucao
**What the data says.** The president's number is true and measures the wrong thing: visits are enquiries, and what is missing is where the money lives. Nothing has been removed in 30 months, so the cooperative maintains eleven old journeys and seven new ones. The most dangerous state is that of the two journeys at 40%: they write on both sides and depend on the piece that has already failed four times. The race yields $9-6 = 3$ a month. The true deadline is less the supplier's than the retirement of those who know the old system.

**One defensible answer.** Open no new journey for four months. First, decide transfers and bills: take them to 100% with a single owner for the balance, or retreat to zero within 60 days if the criterion fails. At the same time, remove the five completed ones, one every three weeks. Freeze the old system with an exception for law and security, which would double or triple the net pace. Then fees, accounting and reports; lending after the harvest. Hire one of those retiring for two years.

**Another defensible answer.** Stop in good order at the present state for the enquiry journeys and treat the core as **one** switch, rehearsed, in 18 months, because accounting, lending, fees and balances talk to each other too much. It requires pulling back transfers and bills now and accepting the hardness of [aula:bigbang]. Its advantage is to end the balance synchronisation within weeks.

**Answers that do not pass.** Carrying on as it is and opening lending "to keep up the pace". Stopping everything and staying on the old system without saying what happens in 26 months. Promising 100% in a year at a net pace of three a month. Announcing the 85% without saying that nothing has been switched off.

**Marking criteria.** Did you separate visits from completed journeys? Did you treat the stalled 40% as the greatest risk? Did you do the race sum? Did you put removal before a new journey? Did you give the synchronisation a destination? Did you consider the people who are leaving? Did you write what would change your mind? The first two answers can both earn full marks if they answer all seven.
:::

## A research project that fits in one term
**Question.** In piecemeal replacements, how long passes between a part serving 100% on the new system and the equivalent code leaving the old one, and what is associated with the delay?

**Method.** Repository mining. Choose 20 to 40 open projects that document the gradual replacement of a component. For each part, date three events: first use of the new, last call to the old and removal of the old. Use survival analysis, because many parts will not have left yet. Interview the maintainers of six projects.

**Data.** Version histories, change messages and public discussions.

**Threats to validity.** An open project has no invoice for the old code, and the incentive to delete is different. "Last call" depends on the tool that detects it. And those who document the replacement may be those most likely to finish: the result would underestimate the delay.

# lembrar
## What is firm and what is a bet
**Proven.** Without removal, the total only grows. The timescale depends on the difference between what leaves and what comes in. The last journey releases what no other releases.

**Measured in few places.** At one Brazilian company, the code rose by 31% in the middle of the road and fell when the team stopped to delete. In 244 apps, a quarter had reached the end of the old language. At one state portal, the last wave brought six times the load of the one before.

**Told by those who sell it or those who did it.** That gradual costs less in total. That few stop. That many stop. We found no comparable measurement for any of the three sentences.

**This lesson's bet.** Requiring removal as part of the journey changes the result more than any diversion tool.

## What is still debated
::: debate Do new functions help or hinder the migration?
**They help.** Fowler describes the beginning with small additions, often new functions, built on top of the old system and separate from it [@fowler2024]. They pay for the project and keep support alive.

**They hinder.** Stefan Strobl, who followed three large replacements, saw the calmest one ban new functions, except the unavoidable [@strobl2019, p. 101]. A new function consumes the team and postpones removal.

**What decides.** The state of the money and of the trust. Without support, a new function buys time. With support, it steals the ending. One possible rule: a new function goes in if it comes **tied** to a removal in the same journey.
:::

::: debate Does the pattern still need to exist when the machine rewrites the code?
**Less.** If translating becomes cheap, the cost of making the whole new system falls, and the single switch becomes attractive again.

**More.** The cost that falls is that of writing. Proving it right, diverting people and going back still cost the same, and there will be more new code to prove.

**What to watch.** The share of time spent writing against the share spent deciding and checking. Google's account measures the first. The second remains to be measured.
:::

## Open problems
::: aberto What does the middle cost, compared with the two extremes?
We found no study that followed the total cost of gradual and single switches of similar size. **How to investigate:** pairs of projects within one organisation, with hours recorded by system. **Threat:** those hard to divide go to one side, and the comparison is born crooked.
:::

::: aberto How do you know that a migration has stopped?
Stopping rarely has a date. **How to investigate:** define an observable signal, such as three months without a removal, and measure how far ahead it predicts abandonment. **Threat:** legitimate pauses, such as that of the veterans' hospitals, give the same signal.
:::

## What would make this lesson change its advice
A set of migrations in which keeping the old system indefinitely, behind a facade, had cost less and failed less than finishing. Or proof that code removed early is often missed, which would justify those who keep the switch for longer.

## If you keep four sentences
1. The journey ends when it leaves the old system, and not when it reaches 100% on the new.
2. A criterion is a limit, an amount of proof and a removal date.
3. The timescale depends on what still goes into the old system.
4. Stopping halfway can be right. It needs a name, an owner and a price.
