# ideia
## Four things age, each at its own pace
The short part showed one round: four decisions, three questions, one morning. Here the scale changes. The subject is the whole **set** of decisions and rules in an organisation, over a **year**, with few hours to look after it all.

An architecture decision in force leaves four things in the world:

| What exists | Example at Alameda | It ages when |
|---|---|---|
| the **text** | "every notice between systems goes out as an event" | the context that justified it changes |
| the **check** | the test that runs on every release | someone switches it off, or it stops looking in the right place |
| the **system** | the calls that exist today | someone is in a hurry and does it another way |
| the **people who know** | Iara, who remembers why it was done like this | they change area, go on holiday, leave |

The four move at different speeds. The system changes every week. The text stands still until someone opens it. A name can disappear in an afternoon. On the day of the signature they all agreed. Six months later, only by luck.

::: definicao Operating the architecture
Spending attention on a regular basis so that the text, the check, the system and the people responsible keep talking about the same thing; and taking out of the set whatever no longer constrains anyone.
:::

The definition belongs to this lesson. Look at the last half. Someone who only adds and repairs is working too, and the set grows until it no longer fits the hours available. The sums are in "Watch it unfold".

## The work comes in four kinds, and only one is seen
Maintenance engineering sorts repairs by motive. A team at the Polytechnic School of the University of São Paulo uses the division in a study of systems: **corrective**, which repairs what failed; **adaptive**, which follows an outside change; **perfective**, which adds to or alters what the system does; and **preventive**, which makes later changes simpler [@franco2016, p. 4]. Applied to rules, the division looks like this. The second column belongs to this lesson.

| Kind | In architecture | Who notices if it is missing |
|---|---|---|
| Corrective | switching the test back on, finding a name for the password rule | whoever suffers the incident |
| Adaptive | reviewing the decision because the law changed | the legal team, with luck beforehand |
| Perfective | writing a new rule | whoever asked for the rule |
| Preventive | merging two similar rules, retiring a third | nobody, for quite a while |

The last row explains nearly all the politics of this subject. The work that saves the most hours next year is the only one with no customer complaining.

The same group simulated eleven years of a system looked after by 14 people. In one scenario, all the effort went into new requests. In the other, part of it moved to prevention when productivity began to fall. The second ended with **more** features delivered and a **shorter** queue [@franco2016, p. 12-15]. It is a computer model, with a team of fixed size and values taken from the literature, and the authors themselves ask for more tests before anyone trusts it [@franco2016, p. 15]. It shows that the result is possible. It does not measure what it is worth in your company.

Blindness to this goes beyond architecture. Stephen Graham and Nigel Thrift argue that repair and maintenance are a central part of life in cities and nearly always get left out of the explanations of them. We notice the underground on the day it stops [@graham2007]. The article deals with power, computers and cars, and we read the abstract. The sentence fits a set of rules: while it works, nobody sees it, and whoever maintains it vanishes along with it.

## Wear has been studied, and the code explains only part of it
When a system drifts away from what was decided, research calls it **erosion**. Ruiyin Li and colleagues gathered 73 studies. Technical reasons appear alone in 34 of them, 46.6%. Reasons that come from organisation and management appear in 18, or 24.7%. Another 11 give reasons of both types [@li2022, p. 19 of the manuscript]. Among the organisational ones are knowledge that gets lost, poor communication and the way teams are set up.

Read the count with care. It says how many **studies** mention each reason, and not how much each reason weighs in a company. Software researchers look for causes in software. The review itself asks for the same attention to both families [@li2022, p. 1 of the manuscript].

And when someone points out the drift on the spot? A second study by the group read 606 code review comments in four open projects, chosen because they spoke of architecture violations. Among the changes that were accepted in the end, 77.7% had been reworked after the comment, and in 12.8% the passage was removed. In 9.5%, the warning was ignored [@li2023, p. 10 of the manuscript]. A clear warning, given to someone whose hands are on the work, usually gets a result. The hard part is having someone to give the warning in March, in July and in November.

## Do rules multiply or settle down? The studies disagree
An old idea says that rules breed rules. Martin Schulz checked this in a large American university and saw something else: the more rules there already were, the fewer new ones were born. The problems were already covered [@schulz1998]. We read the abstract.

Bradi Heaberlin and Simon DeDeo looked at fifteen years of norms in an open encyclopaedia on the internet, with nearly two thousand pages that say how work should be done there. They found two movements at once. The official norms were born early: more than 80% already existed when the community reached its largest size [@heaberlin2016, p. 6]. The comments and essays around them went on growing afterwards. And what was central in 2001 was still central in 2015, with a correlation of 0.87 [@heaberlin2016, p. 6].

The two stories fit together, and the reading is ours. The core of rules settles down. The layer around it, made of exceptions, explanations and cases, grows. Whoever operates the architecture needs to watch both. If the central rules are the same as in the first year, either they are very good or nobody dares to touch them. The number does not say which.

There is a more uncomfortable pattern. Over time, the chance that a rule gets an adjustment **falls**, and the chance that it is suspended altogether **rises**. Schulz's explanation is tolerance: people accept a little drift, then a little more, until the text is too old to repair [@schulz2003]. Small adjustments made early avoid that end.

## When a gap becomes a debt, and when the word gets in the way
Simon Hacks and colleagues proposed taking the idea of technical debt to the whole enterprise: a measure of the distance between today's state and an ideal, hypothetical one. Their aim is to give the conversation a common ground, including what cannot be seen in the code [@hacks2019, p. 4 and 5]. It is useful for the round. "Password rule with no name" is a debt you pay in one hour today, or in one week after the leak.

The word also misleads. A debt has a creditor, an amount and a date. The distance to the "ideal" architecture has none of the three, and the ideal changes with whoever draws it. If everything short of perfect becomes a debt, the list grows until it loses its meaning, and whoever runs the system is in debt for ever. That is why this lesson counts something else: **what is in force and has nobody looking after it**. You can count that in a morning, and settle it.

## The name is new and the neighbours are many
**ArchOps** joins architecture and operations. It is a market nickname, with no standard behind it. If you use it in a conversation, say what you mean by it. "Four hours a week to keep the rules alive" tells people more.

- **One decision and its trigger.** How to know that a premise has fallen, and when to review, is in [aula:adrvivo].
- **How to write the record.** In [aula:adr].
- **Where it is all kept and how to find it.** In [aula:repositorio].
- **Turning a rule into a test.** In [aula:fitness].
- **The meeting that decides.** In [aula:board].
- **Which numbers to use.** In [aula:medirea].
- **Protecting the hours of whoever does this.** In [aula:tempofoco].

What is left for this lesson is what ties them all together: **who looks at what, in which month, and what leaves the set**.

# imagine
## What the garden gets right, and what a temple can teach it
The garden is right about the main thing. Planting has a party and a date. Watering has a rota and a notebook, and nobody takes a photo. It is also right about the cause: the difference between the two beds lies in what people agreed.

It misleads on one point. A plant without water wilts, and everyone sees it. A neglected rule keeps the same appearance in the folder. It does not turn grey. That is why the round needs questions, and not a stroll.

And the garden hides another part of the work: **pulling things up**. Someone who only waters ends up with a crowded bed, where the mint from three years ago has taken the place of the tomatoes. The notebook by the gate needs a column for what came out.

One place solved the problem of memory in a radical way. At the Ise shrine, in Japan, the main buildings are rebuilt, as a rule, every twenty years. The first time was in 690. The renewal takes eight years of preparation and rebuilds more than sixty structures [@kokugakuin]. Plain wood rots, and that explains part of the custom. The other part is what is kept without being in any building: the craft of those who cut, join and weave. Rebuilding is the way to teach.

Take the question to your own set of rules: **is the gap between two reviews shorter than the time people stay?** If the person who decided leaves after two years and the review comes after three, nobody in the room will have seen the decision being born. The comparison is ours. The shrine has religious reasons that do not fit on a staff turnover chart.

# preveja
## "It is on the list, so somebody will sort it out"
The question in the lesson asked you to count live decisions. Before going on, try to predict something else. A team inspects a piece of equipment every year or two. For sixteen years, the reports say that one part is rusting. From the third year, they also say that it needs repair. What happens?

Most people answer "they repair it in the second or third year". In Pittsburgh, in the United States, the part was the leg of a bridge, and the repair never came. The full story is in "Break it on purpose". For now, keep the prediction it knocks down: **recording a problem does not put it in anyone's queue.** Finding and solving are two jobs, usually done by different people, with different budgets.

## We think of adding before we think of removing
Ask a group for ideas to improve the house rules. New rules will come. Gabrielle Adams and colleagues studied this leaning in eight experiments: faced with something to improve, people look first for what to add and miss solutions that take away [@adams2021]. The finding was replicated only in part, and the size of the effect varied with the task, the culture and the age of those taking part [@juvrud2024]. It is a tendency, and not a law.

A reminder helped in the experiments. In a round, it fits in one fixed line of the agenda: *what left this month?* If the answer is "nothing" for three months, the next question is why.

## "One good spring clean a year will do"
This is the option the short part turned down, and its sums are worth doing. Bia's test was off for three weeks, and in that time two calls with no deadline went in. That is two every three weeks.

A check can stop on any day. With one round a week, it stays stopped for three and a half days, on average, before anyone notices. About 0.3 bad calls go in. With one round a year, the average wait is 26 weeks, and **17** go in. Each needs an hour and a half of repair, like the ones in March: 26 hours, half a year of one-hour rounds.

The yearly clean loses on things that **break**. On things that age slowly, such as a principle, it wins, because nobody finds out anything new about a principle in seven days. The question "week or year?" has a different answer for each line of the list. "Watch it unfold" puts that in order.

## Stocks fool even people who studied calculus
"Two rules are born each month and we retire one now and then. It is under control." It sounds reasonable. Matthew Cronin, Cleotilde Gonzalez and John Sterman gave 173 graduate students at MIT a chart of people entering and leaving a shop. Nearly all of them found the minute when most people came in. Fewer than half, 44%, found the minute when there were **most people inside** [@cronin2009].

Rules are people inside the shop. What tires whoever looks after them is how many are there, and not how many came in yesterday. As long as more come in than go out, the shop fills up, even if the door looks quiet.

## "The person left, but the document stayed"
The name that vanished from the password rule tends to be treated as an empty field. How much is lost when someone leaves?

Rukmini Rao and Linda Argote set up groups of three, 240 people in all, and asked them to do the same production task five times. In some groups, people left and others came in. Some had set roles and routines; others did not. Changing people hurt the groups **without** roles and routines a good deal more [@rao2006]. We read the abstract, and a laboratory task with three people is small beside a bank.

It corrects the prediction twice. The document alone does not hold the knowledge, and neither does the person alone. What held it better was the **routine**: knowing who does what, and in what order. The round is a routine of that kind. If Iara leaves in May, what remains is less the list than the habit of opening it at nine on Friday.

## "If I do it well, they will notice"
They may notice the opposite. Nelson Repenning and John Sterman gave their article on process improvement a title that sums up the problem: nobody gets credit for fixing what never happened [@repenning2001]. Someone who puts out a fire has an audience. Someone who replaced the wiring in March has a silence.

On another scale, Andrew Healy and Neil Malhotra compared natural disasters, public spending and elections in the United States. Voters rewarded money spent on relief and did not reward money spent on preparation, although each dollar of preparation avoided, by their estimate, about fifteen in damage [@healy2009]. The study is about voters and hurricanes. The link to your manager is ours, and it helps you to plan: the report on the round has to show what **would** have happened, with one fact, without drama and without invention.

# rodar
## First, the hours: what fits in a year
Iara was given four hours a week. Over 52 weeks, that is 208. Before promising Otto anything, she divides the hours on a sheet of paper. All the numbers in this part are invented.

| Rhythm | What it does | Sum | Hours in the year |
|---|---|---|---|
| Week | round: what is overdue, what stopped, who is missing | 1 × 52 | 52 |
| Week | repairing what the round found | 1.5 × 52 | 78 |
| Month | exceptions, cost and risks | 2 × 12 | 24 |
| Quarter | map and roadmap, and what to retire | 6 × 4 | 24 |
| Half-year | technologies in use and on trial | 5 × 2 | 10 |
| Year | principles and the whole set | 12 × 1 | 12 |
| | | **total** | **200** |

That leaves 8 hours. It is all there is for holidays, illness and surprises. The sheet already teaches something: the round takes a quarter of the time, and the repairs take more. Someone who agrees "one hour a week for the round" has agreed half the work. The other half will turn up as a delay.

The rhythms in the table are those of the author's practice: cost and risks every month, roadmap and map every quarter, technologies every half-year, principles every year. She reached them through experience. We can ask whether they make sense.

## Why week, month, quarter, half-year and year
In [aula:adrvivo] there is a sum for a single decision. A review costs $r$. The premise falls with probability $\lambda$ a month. Carrying on with an expired decision costs $h$ a month. The cheapest interval is $T^{*} = \sqrt{2r/(\lambda h)}$. With twelve decisions, the sum returns twelve different intervals: seven weeks for one, ten for another, four and a half months for the third. Nobody can work like that.

The way out is to round each one to the nearest rhythm on a short list. How much does that lose?

::: teorema The price of getting the interval wrong
Let $C(T) = r/T + \lambda h T/2$ be the monthly cost of reviewing every $T$ months, with its minimum at $T^{*}$. If the review happens every $\rho\,T^{*}$, then
$$ \frac{C(\rho\,T^{*})}{C(T^{*})} = \frac{1}{2}\left(\rho + \frac{1}{\rho}\right) $$
:::

::: demonstracao
At $T^{*}$ the two terms are equal. Indeed, $T^{*2} = 2r/(\lambda h)$ gives $r/T^{*} = \lambda h T^{*}/2$. Call that value $c$. Then $C(T^{*}) = 2c$. Replacing $T^{*}$ by $\rho T^{*}$ divides the first term by $\rho$ and multiplies the second by $\rho$: $C(\rho T^{*}) = c/\rho + c\rho$. Dividing by $2c$ gives the formula.
:::

Read what it says. Reviewing at twice the ideal interval costs 25% more, and at half of it costs the same 25%. The cost near the ideal is almost flat. **Getting the date slightly wrong is cheap.** That is why things can be grouped.

::: teorema The worst case between two rhythms
Suppose the only rhythms are $a$ and $b = k\,a$, with $k > 1$, and that the ideal interval of a decision lies between them. Choosing the better of the two, the extra cost is at most
$$ \frac{1}{2}\left(\sqrt{k} + \frac{1}{\sqrt{k}}\right) - 1 $$
:::

::: demonstracao
Let $g(\rho) = (\rho + 1/\rho)/2$. It equals 1 at $\rho = 1$, grows on both sides and satisfies $g(\rho) = g(1/\rho)$. Going down to $a$ uses $\rho = a/T^{*}$, and going up to $b$ uses $\rho = b/T^{*}$. As $T^{*}$ moves from $a$ to $b$, the cost of going down only rises and the cost of going up only falls. The better of the two is worst where they tie, and that happens when $T^{*}/a = b/T^{*}$, that is, $T^{*} = a\sqrt{k}$. There both equal $g(\sqrt{k})$.
:::

Apply it to the real calendar:

| From | To | $k$ | Worst extra cost |
|---|---|---|---|
| week | month | 4.33 | 28% |
| month | quarter | 3 | 15% |
| quarter | year | 4 | **25%** |
| quarter | half-year | 2 | 6% |
| half-year | year | 2 | 6% |

Look at the last three rows. Without the half-year, a decision that wanted six months pays up to a quarter more. With it, it pays at most 6%. The July stop, which looks like a whim of the calendar, plugs the biggest hole between the quarter and the year. A fortnightly stop would do the same between the week and the month, and many companies already have one: the forum. One of the exercises asks you to prove that six months is exactly the best position between three and twelve.

```svg alt="Extra cost curve between 3 and 12 months. Without the six-month stop it climbs to 25% in the middle. With it, it never passes 6%" legenda="Pick the ideal interval of a decision at the bottom and go up. The red dashed line only has the quarter and the year. The green line adds the half-year."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Extra cost of the nearest rhythm</text><path d="M52 60V216H384" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M52 216 L56 216 L60 216 L64 215 L68 215 L72 214 L76 213 L80 212 L84 211 L88 209 L92 208 L96 206 L100 204 L104 202 L108 199 L112 197 L116 194 L120 192 L124 189 L128 185 L132 182 L136 179 L140 175 L144 171 L148 167 L152 163 L156 158 L160 154 L164 149 L168 144 L172 139 L176 133 L180 128 L184 122 L188 116 L192 110 L196 103 L200 97 L204 90 L208 83 L212 76 L216 83 L220 90 L224 97 L228 103 L232 110 L236 116 L240 122 L244 128 L248 133 L252 139 L256 144 L260 149 L264 154 L268 158 L272 163 L276 167 L280 171 L284 175 L288 179 L292 182 L296 185 L300 189 L304 192 L308 194 L312 197 L316 199 L320 202 L324 204 L328 206 L332 208 L336 209 L340 211 L344 212 L348 213 L352 214 L356 215 L360 215 L364 216 L368 216 L372 216" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M52 216 L56 216 L60 216 L64 215 L68 215 L72 214 L76 213 L80 212 L84 211 L88 209 L92 208 L96 206 L100 204 L104 202 L108 199 L112 197 L116 194 L120 192 L124 189 L128 185 L132 182 L136 185 L140 189 L144 192 L148 194 L152 197 L156 199 L160 202 L164 204 L168 206 L172 208 L176 209 L180 211 L184 212 L188 213 L192 214 L196 215 L200 215 L204 216 L208 216 L212 216 L216 216 L220 216 L224 215 L228 215 L232 214 L236 213 L240 212 L244 211 L248 209 L252 208 L256 206 L260 204 L264 202 L268 199 L272 197 L276 194 L280 192 L284 189 L288 185 L292 182 L296 185 L300 189 L304 192 L308 194 L312 197 L316 199 L320 202 L324 204 L328 206 L332 208 L336 209 L340 211 L344 212 L348 213 L352 214 L356 215 L360 215 L364 216 L368 216 L372 216" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="52" cy="216" r="6" fill="#facc15"/><text x="52" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">3</text><circle cx="212" cy="216" r="6" fill="#facc15"/><text x="212" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">6</text><circle cx="372" cy="216" r="6" fill="#facc15"/><text x="372" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">12</text><text x="212" y="68" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">25%</text><text x="96" y="176" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">6%</text><text x="328" y="176" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">6%</text><text x="60" y="100" font-size="15" text-anchor="start" fill="#fb8b8b">without 6</text><text x="212" y="182" font-size="15" text-anchor="middle" fill="#34d399">with 6</text><text x="212" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">ideal interval, in months</text></svg>
```

The idea has a history. In the 1980s, people who studied stock had to decide how often to order each product, knowing that joint orders save on delivery. Roundy, Jackson, Maxwell and Muckstadt showed that, if each interval is a power of two times a fixed base, the cost stays within 6% of the best possible. If the base can be chosen as well, within 2%. In 2023, Danny Segev still described the 2% as the best known guarantee, and it was the one his article improved on [@segev2023, p. 3]. The 6% in our table is the same sum. We swapped products for decisions and delivery for **getting people together**, and that swap belongs to this lesson.

::: exemplo Grouping also saves on the gathering
Reviewing a rule takes 2 hours: 75 minutes to gather the right people and recall the subject, and 45 minutes to think. Four rules on four different days take 8 hours. In one session, with the same people, they take $4 \times 45 + 75 = 255$ minutes, or 4 hours and 15 minutes. The saving is 47%.
:::

::: limite Where the calendar does not help
The sum assumes that the ideal interval falls **between** the rhythms. If a decision wants a review every four years, reviewing it every year costs more than twice what it should: $g(4) = 2.125$. For those, use a trigger and no date. The model also assumes constant risk and known costs. In practice you know neither $\lambda$ nor $h$. Use the **shape** of the result: the exact date matters little, and having some date matters a lot.
:::

## Twelve months with Iara
**March.** Four decisions, one alive. In three weeks, all four are alive. Otto is pleased and asks if it is finished.

**April. The rules nobody wrote down.** Iara visits the teams with one question: "what do you always do the same way, that I cannot find in writing?". Eight answers come back. Bia: "we do not release on the eve of a holiday". Tom: "nobody reads the customer table directly; you ask us". Each was born in a conversation. For each one, she asks who decided, why, and who is surprised when it is not followed. Two were only habit, and the team dropped them with relief. Six become short records. The set grows to ten.

**June. The first quarter.** Ten rules have become twelve. Iara gives each a verdict: keep, update, replace in part, create what is missing, set aside. Eight stay as they are. Three need adjusting. One she proposes to retire, and there the morning changes tone.

The rule says: "every new report goes through the Data team". It was written by Celeste, a director, in a year when two reports showed the board different balances. Today there is a single source of balances, with a test. In the last six months, 41 reports waited nine days on average, and none came back with a correction.

"Are you saying my team is not needed?" asks Celeste.

## The rule had an owner, and the owner had a reason
Stop before you take sides. Celeste has three legitimate interests, and only one is written in the rule. She does not want another wrong number in front of the board. She answers for four people whose work shows in those requests. And, while everything goes through there, she knows what the company is doing before the other areas do.

The teams have theirs: nine days of waiting. Iara has hers too, and it is worth saying aloud. She needs to show that the round is good for something, and a retired rule makes a fine item in a report.

There are at least three reasonable answers:

| Answer | What it gains | What it costs |
|---|---|---|
| Retire it now, with Otto's support | nine days given back to each request | Celeste loses face, and the next conversation with Data gets hard |
| Replace in part: only reports for the board or for a supervisor go through | covers the original fear, frees the rest | a boundary to explain, and arguments about it |
| Keep it and measure for one more quarter | gives time and a firmer number | some twenty more requests waiting nine days |

Iara takes the second, and begins with Celeste's reason: "The rule solved the problem of 2025. Help me to write down what still needs it." Celeste adds a case nobody had seen: numbers that leave the company. The new rule goes out with her signature. The old text is kept, with a note that says what still holds and where the rest is.

What is lost? The new rule is harder to explain than "everything goes through" or "nothing does". And one matter stayed out of the minutes: what the four people in Data will do with the hours that came back. If nobody deals with that, the rule will return under another name. Iara asks Otto to put the question on his own agenda with Celeste, because it is not hers to settle.

**One step up.** A principal reads the scene as an exchange of protection: what Celeste loses has to be placed somewhere else first. A director would read the size of the Data team, and would ask whether the rule was a control or a way to prove that the team exists.

## September: the sponsor left
**September.** Otto moves to another division. Renata arrives, and has to cut 10% of the hours from everything that is not delivery. In the first week she asks: "what do I lose if the round stops?".

Iara has two ways to answer. She can show "twelve rules, eleven alive". Or she can say what the round caught, with fact and date:

- 14 March: the deadline test switched back on; two calls with no deadline repaired before the April campaign.
- 2 June: internal reports released from the queue; 41 requests in six months, nine days each.
- 20 August: the password rule without a name again, because the person left; a new name the same day.

She sends all three and adds what she does not know: "I cannot say whether the calls with no deadline would have caused an outage". Renata cuts the round to three hours and asks for one thing in return: that someone from one of the teams does the round in the month when Iara takes her holiday.

The request stings, and it is a gift. Until then, the round had one person and one sponsor. The author's practice warns that the support of a single person is fragile: sponsors change jobs, and that is common. In November, Bia does the round alone. She finds a mistake that Iara could not see, because Iara had written the rule herself.

**December.** With three hours, something has to go. Iara does not spread the cut. She stops renewing the cheap decisions one by one and groups them in the quarterly session. It is the calendar theorem, used to save.

**February. The whole year in one morning.** Twelve hours, over two days, with one request for each role. Back to the beginning: which principles helped someone to say no? Which risk written down in March did **not** happen, and how far does that evidence go? What did Iara not look at?

## The stock: the sum Otto did not do
Go back to April. The rules reach ten and keep being born, about two a month. Suppose each live rule takes half an hour of attention a month, counting the round, renewals, questions and repairs. With 17 hours a month, 34 rules fit.

Now the way out. Without any effort, some rules disappear: a system is switched off, a decision is superseded. Suppose 5% leave each month. With $N$ rules, 2 come in and $0.05\,N$ go out. The number stops growing when the two are equal:
$$ 0.05\,N = 2 \;\Rightarrow\; N = 40 $$

Forty do not fit in 34. Starting from 12, the curve $N(t) = 40 - 28\,e^{-0.05\,t}$ passes 34 at $t = \ln(28/6)/0.05$, close to 31 months. For two and a half years all seems well. Then the round runs a little late, and a little later, and the blame falls on whoever is doing it that month.

There are three levers, and only three: fewer births, more departures, less spent on each rule. Doubling the departures, from 5% to 10% a month, brings the balance down to 20. Putting half the rules in an automatic test lowers the cost of each. Asking for more hours also works, and it is the lever Renata has pulled the other way.

::: experimento Measure your stock in half an hour
Count the rules in force today. Count how many have a creation date in the last twelve months and how many left in the same period. Divide the hours someone truly spends on them by the number of rules. With the three numbers, repeat the sum above. If the balance is higher than what fits, you know **today** in which year you will fall behind.
:::

## Repair faster, or have less to repair
The sum that is hardest to defend in a meeting is still missing. Ten of the bank's rules are **fragile**: each creates 0.4 hours of repair a week, because the test fails for no reason or the text confuses people. That is 4 hours, all of Iara's time. Every thirteen weeks, one more fragile rule is born.

- **Plan A.** All four hours go into the day's repairs.
- **Plan B.** Three hours for repairs and one for the cause. Removing the cause from one rule takes eight hours, so one stops being fragile every eight weeks.

The table shows the repair hours left undone.

| Week | Plan A, that week | Plan B, that week | Plan A, added up | Plan B, added up |
|---|---|---|---|---|
| 8 | 0 | 0.6 | 0 | 7.6 |
| 20 | 0.4 | 0.6 | 3.2 | 16.0 |
| 39 | 1.2 | 0.6 | 16.8 | 23.8 |
| 52 | 1.6 | 0.2 | 32.8 | 25.6 |
| 104 | 3.2 | 0 | 148.8 | 26.2 |

Plan B is **worse** in every week for more than five months. The totals only draw level near week 46. Anyone who assesses it in June cuts the plan that would win in February. Repenning and Sterman call this shape worse before better, and its opposite, the improvement that sends the bill later, the capability trap [@repenning2001, p. 72-73].

```svg alt="Two lines over 78 weeks. Plan B starts higher and levels off near 26 hours. Plan A starts at zero, crosses B at week 46 and passes 80" legenda="Plan B pays first. Anyone who judges it before the yellow line sees only the payment."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Repair hours left undone, added up</text><path d="M44 50V220H386" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M44 220 L53 220 L61 220 L70 220 L78 220 L87 220 L96 220 L104 218 L113 217 L121 215 L130 214 L139 212 L147 210 L156 208 L164 205 L173 202 L182 198 L190 195 L199 192 L207 189 L216 184 L225 179 L233 174 L242 170 L250 165 L259 160 L268 154 L276 148 L285 142 L293 135 L302 129 L311 122 L319 116 L328 108 L336 100 L345 92 L354 84 L362 76 L371 68 L379 59" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M44 220 L53 216 L61 212 L70 208 L78 205 L87 202 L96 200 L104 196 L113 193 L121 190 L130 188 L139 186 L147 184 L156 182 L164 180 L173 178 L182 176 L190 175 L199 174 L207 174 L216 172 L225 171 L233 170 L242 170 L250 169 L259 169 L268 169 L276 168 L285 168 L293 168 L302 168 L311 168 L319 168 L328 168 L336 168 L345 168 L354 168 L362 168 L371 168 L379 168" fill="none" stroke="#34d399" stroke-width="4"/><path d="M242 90V220" stroke="#facc15" stroke-width="2" stroke-dasharray="3 5"/><text x="242" y="82" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">week 46</text><text x="386" y="142" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">plan A</text><text x="384" y="190" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">plan B</text><text x="120" y="150" font-size="15" text-anchor="middle" fill="#34d399">B looks</text><text x="120" y="168" font-size="15" text-anchor="middle" fill="#34d399">worse here</text><text x="44" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="156" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">26</text><text x="268" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">52</text><text x="379" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">78</text><text x="38" y="65" font-size="15" text-anchor="end" fill="#a9b7c6">80</text><text x="38" y="145" font-size="15" text-anchor="end" fill="#a9b7c6">40</text><text x="214" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">weeks</text></svg>
```

The practical consequence is political. Agree **beforehand** in which month the plan will be judged, and write down the dip you expect. "For the first five months, more repairs will be left over each week than today. If fewer are not being left over by September, I was wrong and we go back." A dip you announced is a plan. The same dip without warning is a failure with your name on it.

# linhas
## Every week: what stopped, what is overdue, who is missing
The weekly round is short because almost nothing changes in seven days. It looks for **breakages**, and not for improvements. One hour, always on the same day.

| Look at | Question | Sign that it calls for action now |
|---|---|---|
| Checks | which did not run? which was switched off? | any that did not run counts as a failure |
| Dates | what is overdue, and what falls due in thirty days? | overdue, with work being built on the decision |
| Names | did anyone change area or leave? | a security rule with no name |
| Exceptions | which one ends this month? | it ends and nobody has booked the conversation |
| Old findings | what came up in the last round and is still here? | third time in a row |

The last row is the one ready-made lists forget. The rule of this lesson is: **a finding that appears for the third time goes up one step**, even if nothing about it has got worse. It moves from the team to the team's manager, or from the manager to the director, with all three dates. The wait has become part of the problem. The case of the bridge, further on, shows why this row exists.

On Friday, three sentences for whoever supports the work: what I observed, what the risk is, what the next step is. And one question for herself: what did I do in reaction that I could have foreseen? Both come from the author's practice.

### Asking without becoming an inspector
The same question can open or close a door. Compare two mornings with Bia.

*First.* "The deadline test has been off since the 8th. Why?" Bia hears an accusation with a date. She answers that she was going to switch it back on. Next month, when she switches off another, she will tell people less.

*Second.* "The deadline test stopped. What was it blocking?" Bia explains: it also failed on test calls, which need no deadline, and on the eve of the holiday that held up an urgent fix. The test was **wrong**. Iara leaves with a repair for the rule, and Bia leaves with proof that speaking up is worth it.

The first version was fair. The rule existed, and it was switched off without agreement. The second produced more, and it has a cost: someone who only hears the kind version may conclude that switching off a test has no consequences. So Iara ends with the agreement, said clearly: "next time, switch it off and send me one line the same day. Switching off with notice is your decision. Switching off in silence leaves the other teams in the dark".

**One step up.** A principal notices that two people asked for legitimate things: to release the fix and to protect the others. A director would ask how many tests are switched off across the whole company, and how many of those responsible would have said so if anyone had asked.

## Every month: exceptions, cost and risk
The month is for whatever has a **total**. A single exception is almost always reasonable. Twelve, seen together, tell another story.

- **Open exceptions, grouped by the rule they break.** Five requests against the same rule are news about the rule. The sum for exceptions that pile up is in [aula:faseg].
- **Cost of complying.** How long did the teams wait because of some rule this month? Almost nobody measures it, and it is the first number a director asks for.
- **Risks.** Which one changed size? The register lives in [aula:registrorisco].
- **What was born and what left.** Two numbers. With them you do the stock sum.

For each rule that tripped someone up, use **four answers** in place of "complies" and "does not comply":

| Answer | What it means | Example on a bus route |
|---|---|---|
| **Complies** | there is evidence, and someone has seen it | drivers' hours are within the limit, checked against the rota |
| **Waiting** | the design complies, something outside is missing | the accessible shelter was designed, and the council has not installed it yet |
| **Deviates** | does not comply, with an owner, a reason and an end | one stop is 80 metres beyond the maximum until the work on the square is done |
| **The rule needs to change** | complying would make the result worse | the rule says stop at every stop, and two of them have closed |

The answers come from the author's practice, and the example is invented. "Waiting" is the most honest of the four. Without it, people who depend on another team tick "complies" out of politeness, and the set looks better than it is.

## Every quarter: the map, the roadmap and the way out
The quarter is for looking at what moves too slowly for the month. There are three questions.

**Does the map still look like the place?** Robert Ehrensperger and colleagues heard from 26 experts on how companies keep their architecture information. In 73.1% of cases, nothing was collected automatically. The problem named most often, by 26.9%, was a lack of people and time: the manual effort is such that the most important things get collected and the rest is left [@ehrensperger2020, p. 5 and 8 of the file]. They are 26 people, chosen because they know the subject. It serves as a warning for planners: if the map depends on someone remembering to update it, it is already old. Write the date on it, and choose the ten boxes that need to be right.

**Did the roadmap change by decision or by fatigue?** Compare last quarter's with today's. For each item that slipped, one line: who decided? If the answer is "nobody", the roadmap is being written by delay.

**What leaves?** This one deserves a method.

### Four ways to gain hours without asking for hours
The quarter is also the time to bring down the cost of each rule, the third lever of the stock.

- **Merge.** Three rules about file names become one. People who look for it find it, and the round passes once.
- **Tie the question to the place.** A review date that sends a message to the person responsible removes a visit. Whoever does not answer within a week goes into the round.
- **Remove the check nobody reads.** If a monthly report stops for two months and nobody asks, it was already over. First, check whether any law or contract requires it, and keep the two months for whoever turns up asking.
- **Take numbers out of the text.** "Serves 1,240 branches" ages every week. "The number of branches is in the register" does not.

The last two are the simplest to get approved, because nobody loses power through them. Start there while your relationship with the teams is still new.

## Written, live and in effect are three facts
The round looks after the rules. The other side is missing: the **system** that was born from them and is now switched on. In April 2027, Iara's first decision, "events instead of the overnight load", reached the customer's screen. The statement now changed minutes after a payment. Otto told the board: "the new statement has been delivered".

Iara asked which of three facts he meant. The distinction is the author's practice.

| Fact | What it means | How it is checked |
|---|---|---|
| **Written** | The change entered the code or the record | The history shows the version |
| **Live** | The version is published in the real environment | The environment answers with that version |
| **In effect** | Somebody is already served the new way | A real account went through it, today |

```svg alt="Three lights in sequence: written and live are lit, in effect is almost dark, with a switch before it" legenda="The dot travels through the first two and stops at the switch. The third light comes on slowly, one branch at a time."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Three lights, and a switch before the last</text><path d="M66 100H334" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M66 100H254"/></circle><circle cx="66" cy="100" r="34" fill="#6aaeff" stroke="#6aaeff" stroke-width="3"/><g transform="translate(50 84) scale(1.33)" fill="none" stroke="#0f1419" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 8l-4 4l4 4" /><path d="M17 8l4 4l-4 4" /><path d="M14 4l-4 16" /></g><text x="66" y="160" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">written</text><text x="66" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">in the history</text><circle cx="200" cy="100" r="34" fill="#34d399" stroke="#34d399" stroke-width="3"/><g transform="translate(184 84) scale(1.33)" fill="none" stroke="#0f1419" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.657 18c-2.572 0 -4.657 -2.007 -4.657 -4.483c0 -2.475 2.085 -4.482 4.657 -4.482c.393 -1.762 1.794 -3.2 3.675 -3.773c1.88 -.572 3.956 -.193 5.444 1c1.488 1.19 2.162 3.007 1.77 4.769h.99c1.913 0 3.464 1.56 3.464 3.486c0 1.927 -1.551 3.487 -3.465 3.487h-11.878" /></g><text x="200" y="160" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">live</text><text x="200" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">right version</text><circle cx="334" cy="100" r="34" fill="#0f1419" stroke="#facc15" stroke-width="3"/><g transform="translate(318 84) scale(1.33)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="334" y="160" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">in effect</text><text x="334" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">3 of 40 branches</text><path d="M334 134A34 34 0 0 1 318 130L334 100z" fill="#facc15"/><rect x="254" y="88" width="26" height="24" rx="5" fill="#0f1419" stroke="#fb8b8b" stroke-width="2"/><path d="M259 106L275 94" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="267" y="60" font-size="15" fill="#fb8b8b" text-anchor="middle">the switch</text><path d="M267 66V86" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">“it is delivered”: which of the three?</text></svg>
```

On that Monday, the first two were true. The third held for 3 of the 40 branches, because the switch that turns on the new statement is moved a little at a time. The corrected sentence was longer and more useful: "live since 5 April; in effect in three branches; the others join by 30 April".

The record of the decision needs the three facts, and one more line: **while it does not cover everyone, what still holds?** In the other 37 branches, the overnight load was still in charge. A manual rewritten too soon would teach the team to look for an event that did not exist there.

**The price.** Three checks instead of one. **When not to use it:** in a system with a single environment and no switch, the three facts happen together.

## The first ninety days live are still part of the project
The statement design was approved with six assumptions. An assumption is what the team believed and nobody had proved. On the day the system goes live, they can at last be checked. In almost every project, that is also the day the team is sent to other work.

The author's practice is to go back to the list and give each line one of three answers: **confirmed**, **disproved** or **not checked**. The third teaches the most. A forgotten assumption becomes a fact through weariness.

::: exemplo The ninety-day sheet, filled in on day 30
| What the design assumed | What was seen by 5 May | Answer | Who, and by when |
|---|---|---|---|
| The notice arrives within 2 minutes | 95 in every 100 arrive within 40 seconds | confirmed | |
| A branch with no network keeps the notices and sends them later | Two lost the network; the notices arrived | confirmed | |
| The monthly cost stays below 9,000 | 7,400 in April, with partial use | not checked | Iara, on 5 June |
| Customer service reads the position on the new screen | They use the old one, because the new one does not show the previous day | **disproved** | Tomás, on 20 May |
| A repeated notice does not change the balance | There were repeats; the balance stayed right | confirmed | |
| A faulty notice leaves the queue by itself | There has never been one | **not checked** | Bia, on 14 May |
:::

::: exemplo The sheet, blank, to copy
**Decision and the date it went live:** ____ **In effect for whom today:** ____ **Role that answers for it:** ____

| What the design assumed | What was seen by (date) | Confirmed, disproved or not checked | Who, and by when |
|---|---|---|---|
| ____ | ____ | ____ | ____ |

**What nobody had foreseen:** ____ **What changes in the record:** ____ **Next reading:** day 7, 30 or 90
:::

```svg alt="Six cards. Three confirmed, in green; one disproved, in red; two not checked, with a dashed outline" legenda="Dashed yellow is what nobody knows. The last card was one of those, and it stopped the queue two weeks later."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Six assumptions on day 30</text><rect x="10" y="44" width="187" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(18 55)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="48" y="72" font-size="15" fill="#e6edf3" text-anchor="start">notice in time</text><rect x="203" y="44" width="187" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(211 55)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="241" y="72" font-size="15" fill="#e6edf3" text-anchor="start">branch offline</text><rect x="10" y="100" width="187" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(18 111)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="48" y="128" font-size="15" fill="#e6edf3" text-anchor="start">cost per month</text><rect x="203" y="100" width="187" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(211 111)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M5 16h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /><path d="M15 12h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M15 4h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /></g><text x="241" y="128" font-size="15" fill="#e6edf3" text-anchor="start">service desk screen</text><rect x="10" y="156" width="187" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(18 167)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="48" y="184" font-size="15" fill="#e6edf3" text-anchor="start">repeated notice</text><rect x="203" y="156" width="187" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(211 167)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="241" y="184" font-size="15" fill="#e6edf3" text-anchor="start">faulty notice</text><g transform="translate(10 216)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="42" y="234" font-size="15" fill="#34d399" text-anchor="start">3 confirmed</text><g transform="translate(203 216)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="235" y="234" font-size="15" fill="#fb8b8b" text-anchor="start">1 disproved</text><g transform="translate(10 246)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 10a7 7 0 1 0 14 0a7 7 0 1 0 -14 0" /><path d="M21 21l-6 -6" /></g><text x="42" y="264" font-size="15" fill="#facc15" text-anchor="start">2 not checked</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M10 210H390"/></circle></svg>
```

Notice the third line. The cost looked good, and Iara did not mark it "confirmed": an April with the system partly switched on does not prove a whole month. The last line, the faulty notice, is the one that will hurt in the next section.

**Other places do something similar.** At Google, the team that looks after live services carries out a review before accepting responsibility for one. It has a list of questions made for that service, looks at recent incidents and agrees repairs with whoever built it. The chapter reports a limit: when the review only happens with the service already in use, there is less chance to repair the design [@cruz2016]. This is the company's account of itself.

In Brazilian regulation, Decree 10,411 of 2020 treats a rule as the author treats a system. A rule made in urgency, with no impact analysis beforehand, must have its **result** assessed within three years of coming into force [@decreto10411, art. 12]. And public bodies keep a published agenda of these assessments, with a justification for each choice [@decreto10411, art. 13]. The question is the same: did what was intended happen?

**Why hardly anyone does it.** Mojtaba Shahin and Ali Babar studied two teams in one company that had changed their design in order to publish often. Everyone interviewed mentioned measures and system logs as part of the design. Even so, both teams used that data mainly to find the cause of a failure, and hardly analysed it otherwise [@shahin2020, p. 5 and 6 of the manuscript]. That is six interviews in one company. The clue is useful: **the data to check the assumption usually exists, and what is missing is somebody with an hour booked to look.**

**The price.** About four hours over ninety days, from someone who has already been called to other things. **When not to use it:** a small change that can be reversed in minutes. Three lines in the record will do.

## Wednesday replayed, minute by minute
The case is fictional, with invented times and numbers. On 19 May, a pay day, the statement stopped changing for four hours.

| Time | What happened |
|---|---|
| 8.50 | A faulty notice arrives and blocks the queue. Nobody sees it |
| 9.10 | The first customer calls: "my salary isn't showing". Customer service asks her to wait |
| 10.05 | Third call. Tomás looks at the database and answers: "everything is fine here" |
| 11.40 | Bia opens the queue for another reason and finds it stopped |
| 12.10 | The faulty notice is removed by hand |
| 12.55 | Statements are up to date |

It was the sixth assumption, the one nobody had checked. Bia had until 14 May to test it. The test slipped by five days, and the fault got there first.

On the Friday, she proposed a screen with a single number: **the age of the oldest notice in the queue**. Otto wanted something bigger, a monitoring tool for the whole bank, in six weeks. And he asked the right question: "would that screen have prevented Wednesday?".

**The options.** Describing the merits of the screen convinces those who already agree. Building it and seeing teaches for real, and takes weeks. Iara proposed the third, the author's practice: **replay the same day with the proposal switched on**, and then repeat with another bad day.

```svg alt="Timeline from 8.50 to 11.40. On the left, what happened; on the right, the age of the oldest notice, red at 9.00" legenda="Compare the alarm on the right, at 9.00, with the discovery on the left, at 11.40. The fault is the same; the waiting is what changes."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Wednesday, without the screen and with it</text><g transform="translate(14 42)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="44" y="60" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">what happened</text><g transform="translate(228 42)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M13.41 10.59l2.59 -2.59" /><path d="M7 12a5 5 0 0 1 5 -5" /></g><text x="258" y="60" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">what it would say</text><path d="M200 78V276" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M200 78V276"/></circle><rect x="172" y="79" width="56" height="26" rx="6" fill="#0f1419" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="97" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">8.50</text><text x="162" y="97" font-size="15" fill="#e6edf3" text-anchor="end">queue stops</text><rect x="172" y="113" width="56" height="26" rx="6" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="200" y="131" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">9.00</text><text x="240" y="131" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">red: 10 min</text><rect x="172" y="147" width="56" height="26" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="165" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">9.10</text><text x="162" y="165" font-size="15" fill="#e6edf3" text-anchor="end">1st call</text><text x="240" y="165" font-size="15" fill="#e6edf3" text-anchor="start">20 min</text><rect x="172" y="191" width="56" height="26" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="209" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">10.05</text><text x="162" y="209" font-size="15" fill="#e6edf3" text-anchor="end">3rd call</text><text x="240" y="209" font-size="15" fill="#e6edf3" text-anchor="start">1 h 15</text><rect x="172" y="249" width="56" height="26" rx="6" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="200" y="267" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">11.40</text><text x="162" y="267" font-size="15" fill="#e6edf3" text-anchor="end">Bia sees it</text><text x="240" y="267" font-size="15" fill="#e6edf3" text-anchor="start">2 h 50</text><path d="M370 126V262" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="300" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">a difference of 2 h 40</text></svg>
```

With a limit of 10 minutes, the screen would turn red at 9.00. The team would know ten minutes before the first call, and 2 hours and 40 minutes before Bia found the queue. The fault would have happened all the same. The damage would be far smaller.

Then came the second day, 30 April. A payment appeared twice on the statements of 60 customers. The queue was moving normally. **The screen would have stayed green all day.** It does not solve that problem, and now everyone knows so before building it.

**The decision, in writing.** The screen goes in within a week. The second day earned another check, a small one: the total of the statements against the total of the payments, at the end of the day. The large tool goes on hold, with the fact that wakes it: a third bad day that neither of the two would show. No automatic block for four weeks. The screen will teach which limit is right.

**What nobody foresaw.** The screen turned red at every planned stop, in the early hours of Tuesday. Within two weeks, Davi, from operations, had stopped looking. It gained one more state, "agreed stop", with a time to end.

**Who gained and who lost.** Customer service gained: there is now someone to call at 9.10. Otto lost the large project he had already mentioned to the board. Tomás lost a sentence. "Everything is fine here" was true of the database and did not answer the customer. Customer service agreed to take part in the replay on one condition: that the day be told by roles, with no names.

**A sign that it is time to change.** The screen turning red and nobody acting within ten minutes, twice in the same month. Then the problem is the on-call rota, and not the screen.

::: limite Replaying the day can mislead too
Once the ending is known, the beginning looks plain. Neal Roese and Kathleen Vohs bring together the studies on this bias, the feeling of having known all along, and point to one thing that helps: deliberately considering other explanations for what happened [@roese2012]. We read the abstract. Three precautions follow, and they are this lesson's. Write the screen's limit **before** looking at the times: Iara chose 10 minutes from the promised delay, and not from the 19th. Use a second day that did not inspire the proposal. And record what it would **not** have shown.
:::

**In one sentence:** if the proposal changes nothing on the bad day that already happened, it solves some other problem.

## What was seen live goes back to the decision
Wednesday taught something that the record of the decision did not say. If the lesson stays in the incident minutes, the next team will read the record, copy the design and inherit the queue that blocks. In the author's practice, the new fact goes in as a **dated note that quotes the sentence it corrects** and says whether the decision has changed.

::: exemplo Iara's note, filled in
**Decision:** events instead of the overnight load. **Note of** 24 May 2027. **Written by:** Iara. **Confirmed by:** Bia.

**The sentence it corrects:** "a faulty notice leaves the queue by itself".

**What was seen:** on 19 May, a faulty notice stopped the queue for 3 hours and 20 minutes.

**What now holds:** a notice that fails three times goes to a separate list, and someone from integrations looks at it the same day. Ready by 4 June; **until then**, the screen with its 10-minute limit stands.

**Does the decision change?** No. Events stay. What changed is what we assumed about the fault.

**Who copied the design and needs to know:** the investment statement team, told on 24 May.
:::

::: exemplo The note, blank, to copy
**Decision:** ____ **Note of (date):** ____ **Written by and confirmed by:** ____

**The sentence it corrects:** ____

**What was seen** (fact, date, size): ____

**What now holds, and what holds until then:** ____

**Does the decision change?** If so, it is another record. ____

**Who copied the design and needs to know:** ____
:::

The last line is the one most often forgotten. A good design gets copied, and the correction does not travel by itself. On receiving the note, the investments team discovered that it had the same queue and no screen.

**On day 90 the sheet ends and the round receives what is left.** Each line goes to one of three places. The confirmed one leaves the list. The one that may change becomes a trigger or a check in the weekly round. The one nobody managed to check stays written in the decision, in these words: "not checked as of 4 July". The price is admitting, in an architecture document, that something is still without proof. **When not to use it:** if twenty notes pile up on the same decision, write a new record.

## The live design is checked by sample, and the check says what was not looked at
Once a quarter, the map and the system need to meet. In the author's practice, whoever checks draws a sample, reads it and **declares the part left out**: "I read 5 of the statement's 12 integrations. Three match the design. One talks to a table the design does not show. One is no longer used. I did not open the other seven and tested none".

The last sentence is the one that protects. Without it, in June somebody will say that "architecture checked the statement". The full form of the opinion, with the part on what was not read, is in [aula:board].

Two quick questions catch what the design does not tell:

- **Does this part belong to a role or to a person?** What was created in somebody's account stops on the day the account disappears.
- **Who reads this without having told us?** The readers nobody listed turn up once the part has already been switched off.

## Retiring has five verdicts, and none is to erase
In the author's practice, each record gets a verdict when the set is reviewed:

1. **Keep.** With today's date and the name of whoever confirmed it.
2. **Update.** A fact that has aged changes, such as a name or a count. What was decided stays the same, and the change goes in as a dated note.
3. **Replace in part.** The old record stays, says what still holds and points to the new one. That was the case of Celeste's rule.
4. **Create.** Something everyone already obeys has yet to be written.
5. **Set aside.** It leaves the set in force, with the reason and what would bring it back.

People who work with public archives in Brazil have had a similar ladder for more than thirty years. Law 8,159, of 1991, on public and private archives, divides documents into **current**, which are in progress or often consulted; **intermediate**, which have left daily use and await their fate; and **permanent**, kept for ever for their value as history, evidence or information [@lei8159, art. 8]. Mariana do Nascimento examined the legislation of Brazil's state archives in a thesis at the Federal University of Minas Gerais. In the 24 that had a law on records management, the division into three ages appeared in every one [@nascimento2022, p. 55].

Carried over to architecture rules, on our own account:

| Age | Question that defines it | Where it lives | Who looks after it |
|---|---|---|---|
| current | does it **constrain** anyone today? | on the short list the round goes through | the person doing the round |
| intermediate | was a system **built** on it that still exists? | outside the round, with a link from the system | the system's team |
| permanent | does it **explain** something someone will ask? | in the archive, read-only | nobody spends hours |

```svg alt="Three shelves going down: current, which limits someone today; intermediate, which a system was built on; permanent, which explains the past" legenda="A rule moves down as it stops limiting people. The care it receives drops with it."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Three ages, three amounts of care</text><rect x="14" y="46" width="340" height="58" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="28" y="70" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Current</text><text x="28" y="91" font-size="15" text-anchor="start" fill="#e6edf3">limits someone today</text><text x="340" y="70" font-size="15" text-anchor="end" fill="#a9b7c6">weekly round</text><path d="M184 104v11" stroke="#a9b7c6" stroke-width="2.5"/><path d="M178 113h12l-6 8z" fill="#a9b7c6"/><rect x="34" y="122" width="340" height="58" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="48" y="146" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Intermediate</text><text x="48" y="167" font-size="15" text-anchor="start" fill="#e6edf3">a system was built on it</text><text x="360" y="146" font-size="15" text-anchor="end" fill="#a9b7c6">only the system team</text><path d="M204 180v11" stroke="#a9b7c6" stroke-width="2.5"/><path d="M198 189h12l-6 8z" fill="#a9b7c6"/><rect x="54" y="198" width="340" height="58" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="68" y="222" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Permanent</text><text x="68" y="243" font-size="15" text-anchor="start" fill="#e6edf3">explains the past</text><text x="380" y="222" font-size="15" text-anchor="end" fill="#a9b7c6">read-only, no hours</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">Going down takes a second signature</text></svg>
```

The law has one more precaution that haste forgets: destroying a public document depends on the **authorisation** of the archival institution [@lei8159, art. 9]. Whoever produced the paper does not destroy it alone. The translation is direct. Someone who is bothered by the rule can propose its retirement and cannot sign it alone. Whoever wrote the rule does not keep it alone either.

::: exemplo The eight-line sheet
The author's practice asks for eight lines for each proposed change. Here they are, filled in for the report rule:

- **Why touch it:** average wait of nine days, no correction in six months.
- **What changes:** only reports for the board, for a supervisor or for outside the bank go through.
- **What is gained:** about seven requests a month move without waiting.
- **What is lost:** Data no longer learns early what the areas are measuring.
- **Where it came from:** the June round, with Iara's sum and Celeste's addition.
- **What other companies do:** Iara asked two partner banks. One checks everything, the other checks what goes out.
- **In favour:** the single source of balances has had a test for eight months.
- **Against:** no mistakes in 41 requests may mean that the rule **deters** those who would make them. Remove the rule, and the mistake may return.
:::

The last line is the most important, and the one most often missing. A rule that never catches anyone is either obeyed or useless, and the numbers are the same in both cases. So the sheet ends with an agreement: for three months, Data draws two reports a week from those that no longer go through it. If a wrong balance turns up, the conversation reopens.

## Every half-year and every year: what nobody questioned
The **half-year** is for technologies. Which are in use without anyone having chosen them? Which trials have silently become production? Five hours, once in January and once in July.

The **year** is for what is too expensive to review every quarter. The original five-level model by **Sophie Pyxis**, the author of the course, published in the [adr_hub](https://github.com/sophie-pyxis/adr_hub) project, asks for a yearly review at level 5, that of principles [@adrhub]. The levels go from 1, operational, to 5, principle, according to the reach of the decision, and they are explained in [aula:adr]. Use them to share out the whole round:

| Level | Who looks | Rhythm that is usually enough |
|---|---|---|
| 1 operational | the team itself | none; somebody complains |
| 2 component | the system's technical lead | in the quarterly session |
| 3 platform | architecture, with a team that uses it | month |
| 4 strategic | architecture and business management | quarter, with the real cost beside the planned one |
| 5 principle | architecture, business and legal | year |

The rhythm column is a proposal of this lesson, except for the last row. Notice what it does to Iara's hours: level 1 leaves the sum. If it enters the round, the round becomes a queue.

On the morning of the year, four questions are worth more than a page-by-page reading:

1. **Which principle helped someone to say no?** If none did, it is an ornament, or everyone already agrees with it.
2. **Which rule does the system obey that nobody wrote down?** The decisions taken in a design or in a conversation. Every year there are new ones.
3. **Which risk we foresaw did not come?** Record it, and say how far the evidence goes. "There was no fraud" in a year of few sales proves little.
4. **Which answer is still missing?** A record that asked for someone's opinion and does not carry it is open.

Brazil's federal government wrote this duty into a rule. Decree 12,002, of 2024, makes it **mandatory** to maintain rules that have been consolidated, in two ways: by changing the consolidated rule each time another is born on the same subject, and by periodic reviews under a work plan of the public body [@decreto12002, art. 67]. It is the same pair: a trigger and a calendar.

## The page of the year, filled in
On the February morning, Iara brings one page. It has two parts, because a technical document needs its twin in the language of whoever pays.

::: exemplo Banco Alameda, architecture rules, March 2027 to February 2028
**What changed for the bank.** Internal reports stopped waiting nine days for a check that found nothing. Two integrations with no deadline were repaired before the April campaign. The password rule had nobody responsible twice and, the second time, for less than a day.

**Requests, one for each role.**
- *Renata:* keep three hours a week and Bia's turn in the rota. Without an answer by 1 March, we stop the half-yearly session.
- *Celeste:* say whether the draw of two reports a week ends or goes on.
- *Legal:* answer the request for an opinion on document retention, made in October.

**The set.** It began with 4 rules. 14 came in, 5 left. There are 13. Six were reread by someone who did not write them.

**What did not work.** The July half-yearly session did not take place. Two repairs took more than a quarter.

**What we do not know.** Whether the integrations with no deadline would have stopped anything. Whether the seven rules not reread by another person still make sense.
:::

Notice the order. The request comes with a name and a date, and what failed is written by the person who failed. The five that left are worth more than the fourteen that came in, and the page says so without adjectives.

## Handing over the round
Bia did the November round because Iara left a note. It answers four questions, and none of them is "how does the tool work".

1. **Who decides while I am away?** Renata approves exceptions. Tom answers for the customer table.
2. **What is waiting for a reply?** The legal opinion; chase it on the 10th.
3. **Where do I tend to be wrong?** "I wrote the events rule. Read that one with suspicion."
4. **What does not need doing in November?** The map. It can wait until December.

The third line is the rare one. It is what led Bia to the mistake Iara could not see.

## Who does the round, who decides, who repairs
Three roles, and it is wise not to let them all fall on the same person.

- **Whoever does the round** finds and asks. They need curiosity, protected time and no special authority.
- **Whoever is responsible for the decision** says whether it stays, changes or leaves.
- **Whoever repairs** is the system's team.

When the three merge, the round slowly goes bad. Someone who finds and also decides begins to find less, in order to decide less. Someone who finds and also repairs learns that every finding is work for them.

There is an honest exception: in a company of fifteen people, the three roles are one Friday afternoon. Then separate them in **time**. First write everything down, without repairing anything. Then decide.

# quebre
## Sixteen years of rounds, and the bridge fell
The spreadsheet in the short part lied because it sorted dates badly. The next case is worse: the right problem was on the list.

On 28 January 2022, at 6:37 in the morning, the Fern Hollow bridge, in Pittsburgh, collapsed with a bus and four cars on it. A fifth car fell soon after. It was 136 metres long and came to rest some 30 metres below, at the bottom of a park. Nobody died; two people had serious injuries [@ntsb2024, p. xvii]. The federal agency that investigates transport accidents published its report two years later.

The bridge was inspected. From 2005 to 2021 there were nine routine inspections, one every two years, and, from 2014, one in the year between as well [@ntsb2024, p. 76]. Every report recorded rust and loss of material in the legs [@ntsb2024, p. 77]. From 2007, they recommended repairing the legs. The repair was never done [@ntsb2024, p. 78]. In 2013, there was a hole there 28 centimetres across. In 2021, 30 centimetres [@ntsb2024, p. 77].

Why did nobody repair it, if it was in writing? Each recommendation received a code, from 0 to 5. Code 0 asked for action within seven days, and code 1, within six months. Code 2 gave until the next inspection, two years [@ntsb2024, p. 36]. Items 0 and 1 were dealt with: weight signs, a rusted lamp post, a part that was already falling. The bridge leg was a 2. And the state system that followed the recommendations only produced a report on codes 0 and 1. The others, in the words of a state engineer, fell off any type of report [@ntsb2024, p. 78].

```svg alt="Six priority codes. 0 and 1 appear in the report and were repaired. Below a dashed line, 2 to 5 appear in none. The bridge leg was a 2" legenda="The dashed line is the limit of what the state report showed. The leg was the first item below it."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Where the bridge leg was filed</text><rect x="14" y="44" width="216" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="30" y="65" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">0</text><text x="52" y="65" font-size="15" text-anchor="start" fill="#e6edf3">7 days</text><rect x="14" y="80" width="216" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="30" y="101" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">1</text><text x="52" y="101" font-size="15" text-anchor="start" fill="#e6edf3">6 months</text><rect x="14" y="130" width="216" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="30" y="151" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><text x="52" y="151" font-size="15" text-anchor="start" fill="#e6edf3">next inspection</text><rect x="14" y="166" width="216" height="30" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="187" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">3</text><text x="52" y="187" font-size="15" text-anchor="start" fill="#e6edf3">on the schedule</text><rect x="14" y="202" width="216" height="30" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="223" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">4</text><text x="52" y="223" font-size="15" text-anchor="start" fill="#e6edf3">when there is money</text><rect x="14" y="238" width="216" height="30" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><text x="30" y="259" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">5</text><text x="52" y="259" font-size="15" text-anchor="start" fill="#e6edf3">next work cycle</text><path d="M10 121H390" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="244" y="72" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">in the report</text><text x="244" y="94" font-size="15" text-anchor="start" fill="#34d399">repaired</text><text x="244" y="150" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">the bridge leg</text><text x="244" y="172" font-size="15" text-anchor="start" fill="#fb8b8b">since 2007</text><text x="244" y="216" font-size="15" text-anchor="start" fill="#a9b7c6">in no report</text><text x="244" y="236" font-size="15" text-anchor="start" fill="#a9b7c6">at all</text></svg>
```

The probable cause named by the agency was the city's failure to act on repeated recommendations. Poor inspections, wrong load calculations and weak supervision contributed [@ntsb2024, p. 103].

Three things pass from this case to a list of rules, in our reading:

- **The item in the middle is the most dangerous.** The urgent gets done, because it shouts. The trivial does not matter. The "important, no hurry" loses every week to something that shouts, and each postponement is reasonable.
- **Repetition has to count.** The same sentence, repeated from report to report, was worth as much in the system as it was the first time. Hence the rule of the third time. After the collapse, the state ordered each yearly review to ask whether any item 2 should be a 0 or a 1 [@ntsb2024, p. 80].
- **Someone has to own the space between finding and repairing.** The firm that inspected wrote. The city received. The state counted items 0 and 1.

::: limite A bridge is not a bank
An expired architecture rule rarely brings anything down by itself, and the harm tends to be slow and small. The case was chosen because it was investigated in depth, with sixteen years of documents. It shows **how** a good list fails. It does not show how often that happens.
:::

## A Brazilian contrast, smaller and encouraging
Neil Barbosa, in a dissertation at the University of Brasília, followed five bridges and viaducts on a federal road in Maranhão, the BR-135, with inspections in 2013, 2018 and 2020. He proposes a score that ranks which needs work first. In 2013, the worst of the five was the one at kilometre 45.67. Between 2014 and 2015 it was strengthened, and in 2018 it had gone from "poor" to "good" [@barbosa2025, p. 120]. Another, also treated as critical, was strengthened and improved [@barbosa2025, p. 122].

The difference from Pittsburgh lies in what was compared. There someone put the five **side by side**, and one of them had to be the worst. In Pittsburgh, each item was compared with a scale. Nobody is the worst on a scale.

They are five structures, the score was calculated after the work was done, and the study does not show that the score caused the strengthening. The text itself recalls that having a management system did not prevent other collapses in the country, such as the bridge between Maranhão and Tocantins, in December 2024, with 14 confirmed deaths [@barbosa2025, p. 16 and 17]. Take away the question: *of the rules we have, which is the worst today?* It forces an answer that "is any of them urgent?" lets slip.

## Eight years of knowing, two weeks of repairing
The Pittsburgh case seems to ask for more money. Sometimes it does. Repenning and Sterman tell the story of a refinery in Lima, in the state of Ohio, which says something else.

The refinery cut costs in the 1980s, and preventive maintenance went too. More breakdowns came, more hurried repairs and less time for prevention. In 1994, three people from the site began a programme in which teams simulated the plant in a game and saw things get worse before they got better. None was a senior manager: an equipment specialist, a training supervisor and an engineer. In the first six months, the cost of maintenance **rose** by 30%. As they had all seen that in the game, nobody cancelled the programme [@repenning2001, p. 85].

The most useful detail is small. One team put an end to a gas flare that wasted 1.5 million dollars a year. It took two weeks and cost 5,000 dollars. The people knew about the problem, and knew the solution, **for eight years** [@repenning2001, p. 86]. What was missing was the idea that anyone could stop to do it.

In 1996 the company announced that it would sell or close the refinery. It was sold in 1998 and stayed open [@repenning2001, p. 85 and 86]. The figures for the gains come from the people who ran the programme, in industry talks, and there is no identical refinery that went without it. Use the case as a mechanism: **ask in the round what people already know how to repair and were never able to.**

## The round that became a treadmill
The teams that keep Google's services running gave a name to one type of work: **toil**, which is manual, repetitive, automatable, without lasting value, and grows along with the system. Vivek Rau, who wrote the chapter, says that the internal goal is to stay below half of the time, because toil tends to fill everything if nobody holds it back. The reported average was 33%, with some people at 0% and some at 80% [@rau2016]. These are the company's own numbers, about itself.

The test for your round comes from there. **If, after a year, the round makes the same repairs with the same hands, it has become toil.** The quarterly question includes: which finding from this quarter could never happen again?

The Forth railway bridge, in Scotland, gives the opposite picture. For decades, "painting the Forth Bridge" was an English expression for a task without end. In 2011, the owner of the railway announced the end of the painting: after ten years and more than 130 million pounds, the new protection should last more than twenty years [@networkrail2011]. Two details spoil the ready-made moral. The size of the job was hard to foresee because too little was invested in the 1970s and 1980s. And the company said it would come back from time to time to the most exposed parts [@networkrail2011]. Changing the paint made the round smaller. It did not end it. And the source is the owner of the work, on the day of the party.

## The number that makes the round stop looking
Otto liked "eleven of twelve alive". An area begins to be praised for the number, and three things happen without anyone lying.

1. **Renewal in bulk.** Twelve new dates in ten minutes. All alive, none reread.
2. **No more recording.** A rule that is not on the list cannot fall overdue.
3. **The awkward ones are taken off.** The rule without a name is "set aside", and the risk is still there.

IBGE, Brazil's statistics office, gives an example that troubles from the other side. In one stage of the clean-up of federal rules, it examined 58 old acts and repealed all 58 [@ibgeatos]. It is an excellent result, and it also tells us that, until someone looked, all 58 were listed as rules. For how long can a whole pile be dead without any number giving it away?

One defence: beside "how many are alive", write **when each was reread by someone who did not write it**. Choosing measures that hold up is the subject of [aula:medirea].

## Having a program read everything every night
If the work is to check whether the code follows the text, why not hand it to a language model? Ruoyu Su and colleagues tested four models with 980 decision records from 109 open projects. In the part checked by experts, the two best were right in more than 90% of cases [@su2026, p. 7].

Where they went wrong is what matters. Decisions about infrastructure and deployment made up 42% of the difficult labels, and those guided by principle or intention, 26% [@su2026, p. 8]. The models also had trouble telling "I found no evidence" from "does not comply" [@su2026, p. 10]. Those are the rules of levels 3 to 5: the ones that most need a round.

The reasonable use today, in our reading, is as a helper in the weekly round. It points, a person confirms, and "I found no evidence" becomes a question for the team. Giving it the power to block releases brings back the test that fails for no reason, the one Bia switched off on the eve of the holiday.

## Who loses when architecture is well looked after
- **Whoever does the round.** It is work that everyone wants done and that does little for a career. Linda Babcock and colleagues showed, in the laboratory, that in mixed groups women volunteer about 50% more than men for tasks of this kind. In single-gender groups, the difference vanishes [@babcock2017, p. 717]. What weighs is the expectation about who will give in. A rota with names and dates works better than asking for volunteers. And what the round avoided goes into the appraisal of whoever did it.
- **Whoever receives the visit.** One question a week is care. Five, from the same person, about the same team, look like persecution. Show the reason for the choice.
- **Whoever lives off the retired rule.** Celeste and her team.
- **Whoever never appears on the list.** The counter clerk who works around a bad rule forty times a day. She does not ask for an exception, because she does not know such a thing exists. Susan Leigh Star and Anselm Strauss remind us that no work is visible or invisible by nature: it depends on who looks and with what instrument [@star1999]. The list of rules is an instrument. Once a quarter, step outside it and ask at the counter.

## When to do none of this
**Three people and one system.** Talk on Monday. One sheet is enough.

**Months of emergency.** Keep two lines: checks switched off and security rules without a name. The rest waits, with a date to return.

**When nobody can decide.** If the round finds and nobody has the power to change, it produces an archive of ignored warnings, which is worse than nothing on the day of the problem. First settle who is responsible. That is the conversation in [aula:patrocinio].

**When the whole set is wrong.** Twelve rules very well looked after for a business that has changed trade. The round does not notice, because it asks about each tree. The way out is in [aula:faseh].

# agora
## On Monday: the first round of the whole set
Set aside ninety minutes. You will leave with one sheet, and not with a governance programme.

1. **List what constrains someone today.** Up to fifteen lines. If there are more, choose the ones that hurt most when they are broken.
2. **Beside each one, three marks:** name, date, check. Empty is an answer.
3. **Ask two teams:** "what do you always do the same way, that I cannot find in writing?". Add up to three lines.
4. **Choose the worst.** Only one. With the reason.
5. **Mark the rhythm of each line:** week, month, quarter, half-year, year, or "only if something happens".
6. **Choose a candidate to leave.** Do not remove it today. Find out who wrote it and which fear it answers.
7. **Send three sentences to whoever supports the work:** what I observed, what the risk is, what the next step is.

::: exemplo The sheet of the year, to copy
| When | I look at | I decide | Who is in the room |
|---|---|---|---|
| Friday, 9 am | stopped checks, dates, names, third time | what goes up one step | me |
| first Tuesday of the month | exceptions by rule, waiting, cost, risk | whether to ask for a rule to be reviewed | me and a team that uses it |
| March, June, September, December | map, roadmap, candidates to leave | the five verdicts | whoever is responsible for each rule |
| January and July | technologies in use and on trial | what stops being a trial | the teams' technical leads |
| February | principles, risks that did not come, unwritten rules | what leaves the set | architecture, business, legal |
:::

## Sentences for the conversations that get stuck
- **To whoever wrote the rule:** "What problem did it solve? I want to write down what still needs it."
- **To the team that switched off the check:** "What was it blocking? If it is wrong, we repair it. If it is right, we repair something else."
- **To whoever wants to cut the hours:** "With two hours, I let go of the principles and the cheap dates. I keep stopped checks and rules without a name. Do you agree with that trade?"
- **To whoever says it is all bureaucracy:** "Which one delayed you last month? Let us start with that."
- **When the rule is yours:** "I wrote it. So I would rather someone else said whether it is still of use."

## The system went live: who does what in the three roles
A launch puts the three roles in the same photograph. Thirty days later, each has a task, and nobody agreed it.

| | What she does | What she asks | What she does not do for the other |
|---|---|---|---|
| **Principal** (Iara) | Keeps the sheet of assumptions, replays the bad day with the team, updates the decision with what was seen | "What did we assume and still do not know?" | Does not become the system's on-call, or repair the queue in Bia's place |
| **Manager** (Janaína, who leads integrations) | Guards four of the team's hours until day 90, follows up the deadline that slipped, protects whoever reports a mistake | "Who left the project too soon?" | Does not mark "confirmed" to close the list, or choose the design |
| **Director** (Renata, who arrives in September) | Pays for the ninety days as part of the project, and asks about the promised result | "For how many people is it in effect, and what did they gain?" | Does not announce "delivered" with only the first of the three lights on |

```svg alt="Three lines from day 0 to day 90. The principal reads the sheet on days 7, 30 and 90; the manager guards hours throughout; the director pays before and asks at the end" legenda="Days 7, 30 and 90 are those of the sheet. The red line marks where projects tend to lose their people."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Ninety days, three different jobs</text><g transform="translate(12 46)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="44" y="64" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Principal</text><text x="388" y="64" font-size="15" fill="#e6edf3" text-anchor="end">reads the sheet: 7, 30, 90</text><path d="M52.0 88H371.5" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><g transform="translate(12 112)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="44" y="130" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Manager</text><text x="388" y="130" font-size="15" fill="#e6edf3" text-anchor="end">guards four hours</text><path d="M52.0 154H371.5" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><g transform="translate(12 178)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="44" y="196" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">Director</text><text x="388" y="196" font-size="15" fill="#e6edf3" text-anchor="end">pays before, asks at the end</text><path d="M52.0 220H371.5" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><circle cx="77" cy="88" r="9" fill="#6aaeff"/><circle cx="158" cy="88" r="9" fill="#6aaeff"/><circle cx="372" cy="88" r="9" fill="#6aaeff"/><rect x="52.0" y="145" width="319.5" height="18" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="24" cy="220" r="9" fill="#c084fc"/><circle cx="372" cy="220" r="9" fill="#c084fc"/><path d="M127 72V240" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="134.55" y="252" font-size="15" fill="#fb8b8b" text-anchor="start">the team usually leaves here</text><text x="52.0" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">live</text><text x="158.5" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><text x="371.5" y="286" font-size="15" fill="#a9b7c6" text-anchor="end">day 90</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M52.0 88H371.5"/></circle></svg>
```

The 14 May test slipped because Janaína had already moved Bia to the next project. She said so at the meeting: "the deadline was Bia's, and the diary was mine". A director would read the same scene one floor up. The project's budget ended at launch. Who was going to pay for the four hours?

## The AI assistant that helps people remember
| The assistant | The person | How it is checked |
|---|---|---|
| Reads the approved design and lists the assumptions, with the sentence each came from | Cuts those that are not assumptions and adds the ones only spoken aloud | Each line has the original sentence beside it |
| Gathers the times of a bad day from the logs | Asks those who took the calls what the logs do not show | Does the 9.10 call appear? It was in no log at all |
| Compares the design with what is live and points out differences | Says which are mistakes, which are decisions and which are leftovers | Three differences at random, opened in the system |
| Drafts the note that updates the decision | Writes who decided, and signs | Another person understands the note without help |

Forbid one thing in writing: **the assistant does not mark "confirmed"**. It tends to swap "I found no problem" for "it is right". The gap between the two sentences is the sixth line of Iara's sheet. And, when putting the bad day together, take times and counts. Customers' names and accounts stay out.

## Next week, in 140 minutes
```svg alt="A staircase of five steps: Monday 20 minutes, Tuesday 40, Wednesday 15, Thursday 50 and Friday 15" legenda="Each step uses the one before: without Tuesday's list, there is no choice on Wednesday. The number is time in minutes."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">140 minutes, one step up each day</text><rect x="12" y="224" width="376" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(20 230)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="54" y="248" font-size="15" fill="#e6edf3" text-anchor="start">Mon · which of the three lights?</text><text x="378" y="248" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">20 min</text><rect x="34" y="180" width="354" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(42 186)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="76" y="204" font-size="15" fill="#e6edf3" text-anchor="start">Tue · six assumptions</text><text x="378" y="204" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">40 min</text><rect x="56" y="136" width="332" height="36" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(64 142)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="98" y="160" font-size="15" fill="#e6edf3" text-anchor="start">Wed · the costliest one</text><text x="378" y="160" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">15 min</text><rect x="78" y="92" width="310" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(86 98)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="120" y="116" font-size="15" fill="#e6edf3" text-anchor="start">Thu · replay the bad day</text><text x="378" y="116" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">50 min</text><rect x="100" y="48" width="288" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(108 54)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="142" y="72" font-size="15" fill="#e6edf3" text-anchor="start">Fri · ask for the time</text><text x="378" y="72" font-size="15" fill="#c084fc" text-anchor="end" font-weight="700">15 min</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M6 242L94 66"/></circle></svg>
```

1. **Monday, 20 minutes.** Choose a system that went live less than six months ago. Ask: is it written, live or in effect? For whom?
2. **Tuesday, 40 minutes.** Open the design and list up to six assumptions. Give each one of the three answers.
3. **Wednesday, 15 minutes.** Choose the costliest "not checked". Put a role and a day beside it.
4. **Thursday, 50 minutes.** Replay a bad day with those who were there, by roles. Write down what would have shown the problem sooner.
5. **Friday, 15 minutes.** Tell someone who decides the budget how long this took, and ask for the same time in the next project.

::: exercicio Does the proposal survive the bad day?
A shared-bicycle network, fictional, had a bad Saturday. At 7.00, the app showed bicycles at an empty station. By 8.30, eleven people had complained. At 10.00, someone saw that the station's sensor had had a flat battery since Friday night. The proposal is a screen with the charge of each battery, red below 15%. (a) Replay Saturday with the screen switched on. What do you need to know in order to answer? (b) On the following Sunday, a station showed zero bicycles and had nine; the sensor was charged and covered in mud. Would the screen help? (c) Write the decision in three sentences. (d) What do the manager and the director do?
:::
::: solucao
(a) You need to know how the charge fell on Friday. If it went below 15% at 6 pm, the screen would turn red with the team still at work, and Saturday would change. If the battery fell from 40% to zero in an hour, the screen would warn too late. You also need to know who looks at the screen on Friday night. (b) No. The battery was fine. What would help is comparing the number shown with the bicycles taken and returned. (c) "The battery screen goes in within two weeks. The comparison between the sensor and the bicycles taken goes in with it, because Sunday showed that the screen does not see that case. We look again in 30 days, with the Saturdays." (d) The manager decides who looks at the screen on Friday at 8 pm and what that person may order. The director asks how many stations have already misled someone, and pays for the checking until day 90.

**Marking, from 0 to 5.** Notices that a fact is missing before saying the screen would help (1). Says it does not help on the Sunday (1). The decision covers both days without inventing a large project (1). Puts a person and a time beside the screen (1). Separates the manager's task from the director's (1).
:::

## Exercises
::: exercicio 1. Choose the rhythm
A decision has an ideal interval of 5 months. The rhythms available are month, quarter and year. (a) Which one should you choose, and how much extra does it cost? (b) And if there is a half-year?
:::
::: solucao
(a) Quarter: $\rho = 3/5 = 0.6$ and $g = (0.6 + 1.667)/2 = 1.133$, or 13% more. Year: $\rho = 12/5 = 2.4$ and $g = (2.4 + 0.417)/2 = 1.408$, or 41%. The quarter it is. (b) Half-year: $\rho = 1.2$ and $g = (1.2 + 0.833)/2 = 1.017$. The extra cost falls below 2%.
:::
::: exercicio 2. Prove that six months is the best stop
Between the rhythms $a$ and $b$, you may add **one** rhythm $m$. Prove that the worst extra cost is smallest when $m = \sqrt{ab}$. Apply it to quarter and year, and to week and month.
:::
::: solucao
By the second theorem, the worst case between $a$ and $m$ depends only on $m/a$, and between $m$ and $b$, only on $b/m$. The function $k \mapsto (\sqrt{k} + 1/\sqrt{k})/2$ grows for $k > 1$. So the overall worst case is that of the **larger** of the two ratios. Their product is $b/a$, which is fixed. If one is larger than $\sqrt{b/a}$, the other is smaller. The larger of the two is at its minimum when they are equal: $m/a = b/m$, or $m = \sqrt{ab}$.

Quarter and year: $\sqrt{3 \times 12} = 6$ months, exactly the half-year. Week and month: $\sqrt{1 \times 4.33} = 2.08$ weeks, almost the fortnight.
:::
::: exercicio 3. The stock sum
A taxi cooperative has 20 rules. Each month 3 are born and 4% leave. Each rule takes 20 minutes a month. There are 18 hours a month. (a) Does the set fit today? (b) Where does it stop growing? (c) When does it no longer fit? (d) What monthly departure rate would make it fit for ever?
:::
::: solucao
(a) $18 \times 60/20 = 54$ rules fit; there are 20. Yes. (b) $3/0.04 = 75$. (c) $N(t) = 75 - 55\,e^{-0.04 t} = 54$ gives $t = \ln(55/21)/0.04 \approx 24$ months. (d) $3/s \le 54$ asks for $s \ge 5.6\%$ a month. With 20 rules, that is little more than **one** a month. With 54, it is three. A fixed target of "one a month" would work in the first year and fail in the third.
:::
::: exercicio 4. Four answers
A public library has the rule "every returned book goes back to the shelf within 24 hours". Classify: (a) on Mondays it takes 48, because there is no team on Sunday, and nobody agreed that; (b) books from the branch depend on a council van that has not come yet; (c) wet books spend five days drying; (d) the children's shelf is refilled in 6 hours, with a record.
:::
::: solucao
(a) It does not comply, and it is not "deviates" yet: someone still has to decide. The first step is to ask whether 48 hours on Mondays bothers anyone. (b) **Waiting**, with the name of whoever chases the van and a date to chase it. (c) **The rule needs to change**: complying would damage the collection. (d) **Complies**, and there is evidence. The trap is to mark (a) as "deviates". A deviation has an owner, a reason and an end. Here there is none of the three.
:::
::: exercicio 5. Answer Celeste
She wrote the rule, manages four people and asked in front of everyone: "are you saying my team is not needed?". Write what you say there, in up to four sentences, and what you do in the next 24 hours. Then say in one sentence how a director would read the same scene.
:::
::: solucao
One possible answer: "No. The rule solved the problem of the two balances, and I want to keep what still depends on it. What I saw was that 41 internal reports waited nine days. May I come to your desk tomorrow so that we can sort out which ones really need to go through?" In the 24 hours: go there without Otto, take the 41 cases, ask which mistake she fears and write the answer in her words.

**Criteria.** The answer (1) separates the rule from the team; (2) brings a fact, and not an opinion; (3) takes the decision away from the audience without running from it; (4) does not promise that nothing will change, because it will; (5) does not use Otto as a threat. Points are lost by praising the team in a way that rings false and by apologising for having looked. Keeping the rule for a quarter is also defensible, if the person says what they will measure.

**A director would read:** four jobs depend on one rule; I need to know what these people will do before I touch it.
:::

## A qualifying question: the crossing
::: exercicio 6. Six hours a week, three weeks to go
Travessia Camará, which is fictional, carries passengers by boat between the banks of a river. You have looked after the operating rules for a year, with six hours a week. The new director arrives in three weeks and has asked for one page. You have these facts:

1. The dashboard says 29 of 31 rules are alive.
2. Twelve of the 31 have not been reread for more than two years by anyone except those who wrote them.
3. There were three near misses at the night dock in a year. In two of them, the crew followed **rule 14** to the letter, which says to slow down when passing a buoy. The buoy was moved during harbour works.
4. Rule 9, on counting passengers by hand, received nine requests for an exception in six months. All were approved the same day.
5. **Rule 22** puts two people on the boarding ramp. Finance puts the cost at 400,000 a year and points out that there has been no accident on the ramp in four years. The union defends the rule.
6. The head of operations says: "cut the round to two hours, nobody will notice".

Write the page: what you will do next quarter, what you propose to retire or change, what you say about rule 22 and what you do not know.
:::
::: solucao
**What a good text notices.** Fact 3 is the one with danger and a clock. Rule 14 is alive on the dashboard, it is followed, and **obeying it** leads to the risk. That brings down fact 1 as proof of health and answers fact 6: someone would notice, and late.

**A defensible page.** *This week:* suspend rule 14 in writing, with a temporary instruction from the master of each boat and a check on the buoy; tell whoever supervises navigation, if the rules require it. *In the quarter:* reread the twelve with someone from outside, starting with those that name a place or object that can move. Treat rule 9 as a rule to change: nine approvals within a day say that the exception is the routine; find out how people count today and rewrite it. *Hours:* keep six for one quarter, with a date to reassess, because the twelve rereadings come to an end.

**Rule 22.** Four years without an accident fit two stories: the ramp is safe, or it is safe **because** there are two people. The fact does not tell them apart. You can ask for records of near falls, tide times and crowding, and watch some trips. A partial answer is possible: one person on empty daytime trips, two on the others, for three months, agreed with the union and with whoever is responsible for safety. Not testing is also defensible, if an accident would be serious and the gain small. Approving the cut because of the 400,000, or refusing it on principle, without saying what still needs to be known, is a weak answer.

**What the text admits.** Three near misses are few; there may be others nobody reported. Nobody knows whether the twelve old rules have a problem.

**Criteria, from 0 to 10.** Gives priority to rule 14 and explains why (3). Criticises the dashboard with a fact (2). Treats rule 9 as news about the rule (1). Says why the absence of accidents does not settle rule 22 (2). Speaks of the interests of finance, crew and operations without blaming anyone (1). Says what it does not know and when it will return (1). Anyone who opens the page with "29 of 31" loses two points.
:::

## A research project that fits in one semester
**Question.** In real sets of decisions, do departures follow arrivals, or does the stock only grow?

**Data.** Fifteen open projects with a decisions folder and a change history of at least three years. For each month: how many records were born, how many changed status and how many were reread, measured by some change made by another person.

**Method.** Estimate the departure rate as a fraction of the stock and compare it with a constant number of departures. Draw the predicted balance and see whether the stock approaches it. Two people classify fifty changes, without seeing each other's answers, to find out whether "reread" really means rereading.

**Threats.** Projects that keep the folder for three years are the most disciplined: the result holds for them. A decision that fell out of use with no change in the file does not show. And an open project has no board, no budget and no Celeste.

# lembrar
## What is firm, what is reasonable and what is a bet
**Firm.** The calendar sum is proved: getting the interval wrong by a factor of two costs 25%, and half a dozen rhythms cover nearly every case. So is the stock sum, given its assumptions. That a repeated recommendation can go for years without an owner is documented in detail [@ntsb2024].

**Reasonable.** Erosion has organisational causes as well as technical ones [@li2022]. Removing comes to mind less than adding, with variation [@adams2021; @juvrud2024]. Preventive work gets little recognition [@repenning2001; @healy2009].

**A bet.** That a weekly round of four hours improves a company's systems. In this search we did not find a study comparing similar organisations with and without this routine. The levels, the verdicts and the rhythms come from the author's practice and rest on a plausible mechanism, and not on a measurement.

## Calendar or signal?
Some argue that a set date is waste: review when something happens. And some reply that the signal only sounds for what someone imagined. The model in this lesson helps to divide the ground. Where there is a measurement and the risk changes slowly, the signal wins. Where there is no measurement, the date is the only defence. The federal decree tells people to do both [@decreto12002, art. 67].

Connie Gersick followed a new company for years and saw both clocks working in the same place: changes set off by agreed **dates** and changes set off by **events**. Each clock produced its own pattern of steadiness and turning [@gersick1994]. It is a single case, and we read the abstract. It suggests that the question "which of the two?" is badly put.

The real disagreement is about the cost of **interrupting** people. Those who defend only the signal have usually lived through a yearly review that nobody read. The objection is good, and the remedy is the way out: people who review fewer rules read each one.

## One person or everybody?
If it belongs to everyone, it belongs to no one. If it belongs to one person, they leave and take the memory with them. The research we read does not decide between the two. Our preference is **one person a month, by name, in a rota of three**. The price is real: every change loses context, and someone who does the round once a quarter never gets very good at it. In return, three people know where the cracks are, and none of them becomes known as the inspector.

## What is not known yet
- **How many rules can a team keep in its head?** This can be tested by asking, with nothing to consult, which rules apply to the change the person is making today. Threat: people study before answering.
- **Does the rule that is never broken prevent or decorate?** You would have to suspend some by lot and watch. In many areas that is not acceptable. For the ones that are cheap to undo, it is.
- **Will language models lower the cost of the round or raise the number of rules?** If checking becomes cheap, writing rules becomes tempting. The stock sum says what to watch: the cost per rule falls, and births may rise by more.

## What would make this lesson change its advice
A study in which teams chosen by lot to drop the round had no more surprises than the others after two years. Or one that showed that the hours of the round yield more when spent on simplifying the system. The second seems possible to us, and that is why repairing the cause is part of the sum.

## To take away
A list of rules is a garden with a way in and no way out, until someone opens the second. Put the hours on paper before the promise. Group the dates into a few rhythms. Make the third repetition go up one step. Ask every month what left. And, when the rule has an owner, begin with the fear that made them write it.
