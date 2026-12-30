# ideia
## Information was treated as a product before the data mesh existed
The sentence “data is a product” sounds recent. It is more than twenty-five years old. In the late 1990s, a group at MIT around Richard Wang studied why bad information cost companies so much. A text by the group, from 2002, sums up the answer in four principles: understand what data consumers need, treat information as the result of a well-defined production process, look after its life cycle and appoint somebody to manage it [@wang2002, p. 2].

The target of the criticism was a habit that is still alive. Organisations treat information as a **by-product** of the system: they look after the equipment and the program, and the data comes out however it comes out [@wang2002, p. 2]. The education department in our story replaces its server with care and changes a field in five minutes.

The second tradition is newer. In 2020, Zhamak Dehghani described the data mesh, in which each business department publishes its own data and answers for it. One of its four principles asks for the other departments to be treated as customers [@dehghani2020]. The idea spread quickly through industry. The review by Goedegebuure and colleagues gathered 114 texts by practitioners, and hardly any academic research, because there was little of it [@goedegebuure2024, p. 1].

| Question | Quality tradition (MIT) | Mesh tradition |
|---|---|---|
| What problem does it solve? | Information that is wrong, late or meaningless to its users | A central team that became a bottleneck |
| Where does the image come from? | The factory: raw material, line, inspection | Product development: customer, team, improvement |
| Who answers for it? | One person manages the information product | The department that knows the subject |
| What does it forget? | That consumers change their minds | That publishing for others is extra work |

The two agree on the point that matters here. If data is a product, somebody promised something to somebody. And promises take work.

::: definicao Data product, in this lesson
A data set is treated as a product when four things exist at the same time: **somebody outside the team decides with it**; there are **written promises** about it, with a measure and a target; **one person answers** for its value; and the **work of keeping the promises** appears on the same list as the work of making new things.
:::

The fourth condition belongs to this lesson, and the other three summarise the two traditions. It works as a test against empty christening. In interviews with 15 professionals, Bode and colleagues heard that many companies had started calling every data set a product, without changing anything in the organisation or the technology [@bode2024, p. 11]. Change the name of the table and look at the work list. If it stays the same, only the name has changed.

## The work list decides what exists
A work list looks like a neutral place, where tasks wait their turn. It does more than that. What is on it gets discussed, estimated, defended and chased. What stays off it happens in the time left over, or does not happen.

Research on agile methods knows the effect by another name. A functional requirement is what the system does: “show the session”. A quality requirement is how well it does it: “by 7 am, with no repetition”. Behutiye and colleagues mapped 156 studies of how agile teams deal with the second kind. In the 102 that reported difficulties, the most cited were the method's own limited ability to handle quality, the lack of time in short cycles, the difficulty of testing and plain neglect [@behutiye2020, p. 15].

The reason is almost mechanical. A user story starts with “as a member of the transport team, I want...”. The sentence has a face and a request. Nobody writes “as a member of the school meals team, I want it to keep arriving by 7 am”, because the meals team does not even know it is at risk. **The shape of the list favours whatever is new and has an owner.** A promise only gets in if somebody makes a door for it.

::: limite What this mapping shows
A systematic mapping counts and organises what has been published. It does not measure how often quality is forgotten in companies, and most of the studies deal with software in general, and not with data. The application to tables belongs to this lesson.
:::

## One loaf feeds one person; one table serves everyone at once
There is a deeper explanation for the neglect, and it comes from economics. Charles Jones and Christopher Tonetti start from a property of data: it is **nonrival**. One person's use does not reduce what is left for the others [@jones2020]. The bread delivered to the first café does not go to the second. The 7 am table serves meals, transport and social care without using up anything more.

That creates a large gain from sharing. It also creates an accounting problem, which can be shown in three lines.

::: teorema Those who look after it alone look after it too little
Suppose that looking after the table at level $q$ costs $\tfrac{k}{2} q^2$ and that each department $i$ gains $v_i\,q$. The department that publishes, looking only at its own gain $v_1$, chooses $q_1 = v_1/k$. The best for the whole is $q^{*} = (v_1 + v_2 + \dots + v_n)/k$. If any other department gains something, $q_1 < q^{*}$.
:::

::: demonstracao
The publishing department maximises $v_1 q - \frac{k}{2} q^2$. The derivative is $v_1 - kq$, which is zero at $q_1 = v_1/k$; the second derivative, $-k$, is negative, and the point is a maximum. The whole maximises $\left(\sum v_i\right) q - \frac{k}{2} q^2$, with a maximum at $q^{*} = \sum v_i / k$. As $v_i \ge 0$ and at least one $v_i$ with $i \ge 2$ is positive, $q^{*} > q_1$.
:::

With four departments that gain the same, whoever publishes alone stops at **a quarter** of the ideal care. Nobody has to be lazy for this to happen. The mechanism is the incentive: the effort belongs to one, and the benefit to four.

In a market, the price would carry the information back to the producer. Inside an organisation there is no price, and the work list plays part of its role. Writing “the meals team relies on this by 7 am” puts $v_2$ into the sum of whoever decides $q$. That is what the item is for.

The same article holds a warning. Data that is nonrival and cheap to copy also spreads beyond what the people described would accept. The gain from sharing and the risk to privacy come from the same property.

## Five types of work, and only one of them can ask
The short lesson separated requests, quality, contract changes, technical debt and obligations. The table adds what decides whether each one shows up: who speaks for it.

| Type | Example in school attendance | Who speaks for it | Where the warning comes from |
|---|---|---|---|
| New request | A session column | Keila, out loud | The person herself |
| Promise below target | 90% of days by 7 am | Nobody, until it hurts | A measure |
| Contract change | Removing the “group” field | Whoever wants the change | The list of users |
| Technical debt | The program only Tainá understands | Whoever maintains it, with embarrassment | A talk, and the time spent |
| Obligation | Deleting what has passed its retention period | The law, which does not phone | A calendar |

Four of the five are silent. That is why each needs a **mechanism** that makes it speak: a measure, a usage record, a booked talk, a calendar. A product owner who waits for requests manages a fifth of the work.

```svg alt="Five types of work in boxes. The new request, with a solid border, shows up through the person asking. Promise, change, debt and obligation, with dashed borders, need a measure, a list, a talk and a calendar" legenda="Solid border: the work has a voice. Dashed border: it is silent, and only reaches the list if the mechanism on the right exists. Cover the bottom four with your hand and you will see the list of someone who waits for requests."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">type of work</text><text x="384" y="28" font-size="15" fill="#a9b7c6" text-anchor="end">what makes it show up</text><rect x="14" y="42" width="178" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="26" y="67" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">New request</text><path d="M196 61H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 61l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M196 61H232"/></circle><text x="248" y="67" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">the person asking</text><rect x="14" y="88" width="178" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="113" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Promise</text><path d="M196 107H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 107l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6999999999999997s" repeatCount="indefinite" path="M196 107H232"/></circle><text x="248" y="113" font-size="15" fill="#e6edf3" text-anchor="start">a measure</text><rect x="14" y="134" width="178" height="38" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="159" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Change</text><path d="M196 153H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 153l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.0s" repeatCount="indefinite" path="M196 153H232"/></circle><text x="248" y="159" font-size="15" fill="#e6edf3" text-anchor="start">the list of users</text><rect x="14" y="180" width="178" height="38" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="205" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Debt</text><path d="M196 199H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 199l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.3s" repeatCount="indefinite" path="M196 199H232"/></circle><text x="248" y="205" font-size="15" fill="#e6edf3" text-anchor="start">a booked talk</text><rect x="14" y="226" width="178" height="38" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="251" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">Obligation</text><path d="M196 245H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 245l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.5999999999999996s" repeatCount="indefinite" path="M196 245H232"/></circle><text x="248" y="251" font-size="15" fill="#e6edf3" text-anchor="start">a calendar</text><text x="200" y="294" font-size="15" fill="#e6edf3" text-anchor="middle">Four of the five cannot ask.</text></svg>
```

## Three abbreviations, and what changes when the last letter is A
An SLI is the measure, an SLO is the target and an SLA is the agreement with a consequence. The book by Google's reliability team offers a quick test to separate the last two: ask what happens if the target is not met. If there is no explicit consequence, it is an SLO, even if everybody says SLA [@sreslo]. The lesson [aula:slo] builds the target; what matters here is what kind of item it generates.

Inside a town hall or a bank, the consequence is rarely a fine. It may be something else: the meals team gains the right to use yesterday's count without being blamed for the leftovers; the team suspends new requests until it recovers the deadline; the head of both departments is told. Write down the consequence that really exists. A promise with no consequence is an intention, and that is fine, as long as those who rely on it know.

## This lesson's neighbours
| Question | Where it is |
|---|---|
| What work goes on a data product's list? | This lesson |
| In what order, when many people ask? | [aula:podatab] |
| What shape and rules does the data promise to have? | [aula:contrato] |
| Who may use it, who decides what exists, who puts it in order? | [aula:donosdados3] |
| What are the parts of a data product? | [aula:dataproduct] |
| Should the product be kept, changed or retired? | [aula:revisaodados] |

# imagine
## The bakery can smell burnt bread, and a table has no smell
**Where it is right.** The café does not ask for “delivery by seven” every day. It counts on it, and the promise only becomes a topic when it fails. That is the meals team's situation.

**Where it misleads.** The bakery owner sees the three cafés, knows their names and is paid per delivery. If one of them gives up, the till shows it. A table may have a fourth café that nobody knows, which copies the data at dawn and has never introduced itself. And burnt bread smells. A table with half its rows looks exactly like a whole one.

**What it hides.** In the bread story, those who buy and those who eat are almost the same person. In school attendance, the table is used by the meals team, and lunch is eaten by a child who is **inside** the table. She is not a customer, asked for nothing and is the most affected. Hold on to that difference: the word “product” has no place for her.

# preveja
## “If anything were missing, somebody would notice”
This is the most dangerous prediction, because it is true almost every time. A table that does not arrive is noticed. A table that arrives **incomplete** gets through.

In September 2020, England's health authority was gathering positive covid tests in spreadsheets. One of them reached the row limit. Whatever went past the limit was cut off, with no message to the readers. In all, 15,841 cases did not go to contact tracing in time, about 20% of the period [@fetzer2021]. The daily number published went on looking like a daily number. The part on what goes wrong tells what that cost.

For Rosa's team, the lesson has the shape of an item: **completeness** has to be a measured promise. “We received attendance from 41 of the 42 schools” is a sentence no consumer can say alone, because she only sees what arrived.

## “Changing a name breaks nothing important”
Here the intuition of those who change and of those who suffer the change are opposites, and both have data in their favour.

Lina Ochoa and colleagues examined 119,879 upgrades of Java libraries and the programs that used them. Most of the incompatible changes touched parts that **no** client used, and 7.9% of clients were affected [@ochoa2022, p. 2]. Those who publish are right to think that most changes pass without harm.

But whoever is in the 7.9% does not receive 7.9% of the problem. They receive the whole problem. When the change hits the “group” field, the kitchen at Newtown is not left 7.9% without meals. The useful conclusion is in the middle: **the size of the change does not predict the harm; the use does.** Changing fifty fields nobody reads is safe. Changing one field read at 7 am is an incident. And only those who looked at the use beforehand can tell the difference.

These are open source libraries, with numbered versions and tools that flag incompatibility. Internal tables have fewer warnings. The number may be different, and the logic holds.

## “The consumers are the three departments in the meeting”
Ask for the list of who uses a table and you will receive the list of who **speaks** to you. People who are unhappy or in a hurry have already sorted out their lives another way.

A survey by the TDWI institute of organisations that had spreadsheets running in parallel to the data warehouse asked where their numbers came from. More than half, 51%, were typed or imported by hand. Only 7% came out of the official query tools. And banning them, the most tempting remedy, was very effective in 12% of cases [@tdwi2008]. It is a survey from 2008, by an institute that lives off data training, with people who already admitted having the problem. Read it as a clue.

The clue is a good one. Every parallel spreadsheet is a consumer the list forgot and, often, a promise that was missing. Before fighting the spreadsheet, ask whoever made it: “what does it have that our table does not?”. The answer usually fits in one item.

## “Looking after the data is the small part of the work”
Nithya Sambasivan and colleagues interviewed 53 people who build artificial intelligence systems for health, credit, conservation and other serious matters, in India, the United States and African countries. For 92% of them, a data problem at the start had produced a chain of effects further on; for 45.3%, two or more in the same project [@sambasivan2021, p. 2 and 5]. The authors describe these cascades as hard to see, late and, for the most part, avoidable.

The title of the article repeats what one interviewee said: everybody wants the model work, and nobody wants the data work. The same goes for the new column and the 7 am repair. The column gets a launch. The repair gets an absence of phone calls. If the organisation only praises launches, the work list will reflect that, however good the product owner may be.

# rodar
## Every published product takes a piece of the team for ever
Rosa's team has four people and one table. Suppose it goes well and people ask for a second, a third, a tenth. How many fit?

Call $C$ the team's hours per fortnight, $b$ the hours to build a product and $m$ the hours per fortnight to keep the promises of each one that already exists. If everything that is not upkeep turns into building, the number of products $n(t)$ obeys

$$ b\,\frac{dn}{dt} = C - m\,n, \qquad n(0) = 0 $$

::: teorema There is a ceiling, and it does not depend on what building costs
The solution is $n(t) = \dfrac{C}{m}\left(1 - e^{-mt/b}\right)$. The number of products approaches $C/m$ and never goes past it.
:::

::: demonstracao
Write $u = C - m\,n$, the free hours. Then $\frac{du}{dt} = -m \frac{dn}{dt} = -\frac{m}{b}\,u$, with $u(0) = C$. The solution is $u(t) = C e^{-mt/b}$. Going back, $n = (C - u)/m = \frac{C}{m}(1 - e^{-mt/b})$. As the exponential is always positive, $n(t) < C/m$ for every $t$, and it tends to zero, which gives the limit.
:::

Put in invented and plausible numbers: $C = 240$ hours per fortnight, $b = 240$ and $m = 12$. The ceiling is 20 products. The team reaches 10, half the ceiling, in about 14 fortnights, because $(b/m) \ln 2 = 13.9$. After a year, it has 14 or 15 products and spends 73% of its time maintaining the ones that exist.

```svg alt="Chart of the number of products over two years. The blue curve climbs quickly and flattens below a dashed yellow line at 20 products. At one year there are 14 to 15 products, with 73% of the time spent on upkeep" legenda="The sum in the text, with 240 hours per fortnight, 240 to build and 12 to maintain each product. The red area is upkeep time, in the same proportion. What is left up to the yellow line is what remains for building."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M44 210L56 195L69 181L81 169L93 157L106 147L118 138L130 129L142 122L155 115L167 109L179 103L192 98L204 94L216 89L229 86L241 82L253 79L266 76L278 74L290 72L302 70L315 68L327 66L339 65L352 63L364 62L364 210Z" fill="#fb8b8b" fill-opacity=".16"/><path d="M44 34V210H372" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M44 50H372" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="8 6"/><path d="M44 210L56 195L69 181L81 169L93 157L106 147L118 138L130 129L142 122L155 115L167 109L179 103L192 98L204 94L216 89L229 86L241 82L253 79L266 76L278 74L290 72L302 70L315 68L327 66L339 65L352 63L364 62" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M44 210L56 195L69 181L81 169L93 157L106 147L118 138L130 129L142 122L155 115L167 109L179 103L192 98L204 94L216 89L229 86L241 82L253 79L266 76L278 74L290 72L302 70L315 68L327 66L339 65L352 63L364 62"/></circle><path d="M204.0 94V210" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle cx="204.0" cy="94" r="6" fill="#6aaeff"/><text x="372" y="40" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">ceiling: 20 products</text><text x="214.0" y="119.6" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">14 to 15 products</text><text x="214.0" y="143.6" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">73% is upkeep</text><text x="44" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="204.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1 year</text><text x="360" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">2 years</text><text x="200" y="258" font-size="15" fill="#e6edf3" text-anchor="middle">The curve flattens, however fast you build.</text></svg>
```

Notice what is absent from the ceiling: $b$. Building faster makes the team reach the limit sooner, and does not push it away. Only two things change the ceiling. One is to **lower $m$**, with automation, fewer promises and less debt. The other is to **retire products**, the subject of [aula:revisaodados].

The sum explains a familiar scene. In the first year, management sees many deliveries. In the second, “the team has slowed down”. The team has not changed. The silent work took the space, and a list made only of requests had no way of showing it. Those who record $m$ from the first product onwards can say, at the right time: “the next one fits, and it will cost 12 hours per fortnight for as long as it exists”.

::: limite What the model simplifies
Products have different costs, upkeep grows with age and with the number of consumers, and teams learn. The equation serves for the shape of the curve, and not to predict the month. What it shows with confidence is the direction: with $m > 0$ and nothing retired, building comes to an end.
:::

## Where does the 95% come from?
The 7 am target was 95% of days. Why not 90, or 99? It is usually a guess. The number can be drawn from the cost.

The team can start processing earlier. Each minute of lead time costs something: somebody comes in earlier, or the table goes out without the last corrections of the night. Call that cost $c$ per minute, per day. A late day costs $K$ to those who rely on it. Suppose that the delay beyond the usual hour follows an exponential curve, with a mean of $\theta$ minutes. With a margin of $m$ minutes, the chance of missing 7 am is $e^{-m/\theta}$. The average cost per day is

$$ G(m) = c\,m + K e^{-m/\theta} $$

::: demonstracao
The derivative is $G'(m) = c - \frac{K}{\theta} e^{-m/\theta}$, and the second derivative, $\frac{K}{\theta^2} e^{-m/\theta}$, is positive. There is a single minimum, where $e^{-m/\theta} = c\,\theta / K$. The ideal margin is $m^{*} = \theta \ln\frac{K}{c\,\theta}$, and the chance of being late that is worth accepting is

$$ p^{*} = \frac{c\,\theta}{K} $$

This holds when $c\,\theta < K$. If it does not, the best margin is zero.
:::

With invented numbers: $\theta = 10$ minutes, £2 of cost $c$ per minute and £400 of cost $K$ per late day, between wasted food and improvisation. Then $p^{*} = 20/400 = 5\%$. The target is 95%, with a 30-minute margin. If only social care used the table, with £80 per late day, the acceptable chance would rise to 25%, and a target of 75% would be enough.

The formula teaches three things that hold without the numbers. The right target **depends on who uses it**: a new and more sensitive consumer may call for a new target. A target of 100% would only make sense if a delay cost an infinite amount. And the target increases the work with the **logarithm** of the harm, and not in proportion: doubling $K$ adds 7 minutes of margin, and not 30.

What it does not capture: a child who eats less has no price in pounds, and adding her loss to that of a bus route is an ethical decision disguised as a sum. Use $K$ to compare options within the same kind of harm, and leave the rest to conversation.

## How many consumers do you not know?
Biologists estimate how many fish there are in a lake without emptying it. They catch some, mark them, release them and fish again. The proportion of marked fish in the second catch reveals the size of the lake. The same reasoning helps find the size of what cannot be seen in engineering: Briand and colleagues assessed it for estimating defects that no reviewer had found [@briand2000, p. 3].

Here, the fish are the table's consumers, and the two nets are two lists made independently:

- **List A**, from last month's access record: 12 names.
- **List B**, from a question put to every department: 9 names.
- **On both**: 6 names.

You know $12 + 9 - 6 = 15$ consumers. If the lists are independent, the fraction of list B that fell into A estimates the fraction of **all** that fell into A:

$$ \frac{6}{9} \approx \frac{12}{N} \quad\Longrightarrow\quad N \approx \frac{12 \times 9}{6} = 18 $$

About three are missing. A correction for small samples, adding 1 to each term, gives $13 \times 10 / 7 - 1 \approx 17.6$, almost the same.

```svg alt="Two overlapping circles inside a dashed rectangle. List A alone has 6 names, list B alone has 3, both have 6; outside the circles, about 3 consumers in neither list" legenda="The rectangle is the total number of consumers, which nobody sees. The smaller the yellow overlap, the larger the likely number outside the circles. The estimate assumes that one net does not help the other."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><rect x="12" y="40" width="376" height="176" rx="14" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="7 6"/><circle cx="140" cy="128" r="72" fill="#6aaeff" fill-opacity=".2" stroke="#6aaeff" stroke-width="2.5"/><circle cx="218" cy="128" r="62" fill="#34d399" fill-opacity=".2" stroke="#34d399" stroke-width="2.5"/><text x="108" y="136" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">6</text><text x="184" y="136" font-size="24" fill="#facc15" text-anchor="middle" font-weight="700">6</text><text x="246" y="136" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><text x="336" y="128" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">~3</text><text x="336" y="152" font-size="15" fill="#fb8b8b" text-anchor="middle">in neither</text><text x="84" y="30" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">list A: 12 names</text><text x="248" y="30" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">list B: 9 names</text><text x="200" y="240" font-size="15" fill="#facc15" text-anchor="middle">6 names fell into both nets</text><text x="200" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">15 known, about 18 in total</text></svg>
```

::: limite The estimate usually errs on the low side
The method assumes that everybody has the same chance of falling into each net and that one net does not influence the other. In practice, heavy users appear in the record **and** answer the question. That dependence inflates the overlap and shrinks the estimate. Briand and colleagues also found a tendency to underestimate, and poor results with few reviewers [@briand2000, p. 3]. Read 18 as “at least about 18”. If the two lists have almost nothing in common, the message is another: you know little, and no sum will save you.
:::

The practical gain is a better question for the meeting. Instead of “have we forgotten anybody?”, which gets silence, say: “the sum suggests that three are missing; who else receives this table by email?”.

## Five minutes for one side, eighteen hours for the other
“Improvement done, it took five minutes”, said the note on the wall. The sum was right and incomplete. Economics has a name for this: an **externality**, the cost a decision throws on those who took no part in it.

Compare the two ways of replacing “group” with “group code”. The hours are invented.

| Path | The one who changes spends | Those who use it spend | Total |
|---|---|---|---|
| Change on the same day, with no notice | 5 minutes | 12 schools with 1 hour of confusion each, plus 6 hours of social care redoing visits | about 18 hours |
| Both names for 60 days, with notice | 1 hour to publish, 2 to notify and call, 1 and a half of care, half to remove | 1 hour in each of two departments | 7 hours |

The second path costs the team sixty times more and the town less than half. Those who see only their own column choose the first with a clear conscience.

This changes the role of the work list. The team's five hours existed from the start; the choice was about who would pay. By becoming three items, they leave the kitchen's pocket and enter the budget of whoever decides. It is the same reasoning as obliging a factory to treat its own water.

There is a limit, and it protects the team. If living side by side cost 40 hours to save the others 10, the right thing would be to switch at once, **with notice and help**. The rule is not “always the long path”. The rule is to add up both columns before choosing.

## Is sixty days a lot or a little?
The lesson's solution gave 60 days for the two names to live side by side. The period looks like a characteristic of the change. It depends on the **number of consumers**.

Suppose each department takes an exponential time to switch, with a mean of 20 days. The chance of one finishing in 60 days is $1 - e^{-3} = 95\%$. For **all** of them to finish, you have to multiply.

| Consumers | All ready in 60 days | Days for a 90% chance of all being ready |
|---|---|---|
| 1 | 95% | 46 |
| 2 | 90% | 59 |
| 5 | 77% | 77 |
| 10 | 60% | 91 |
| 20 | 36% | 105 |

With the lesson's two departments, 60 days work. With twenty, the date arrives and almost always somebody is still using the old name. And a fixed date hides it: with 60 days, the chance of somebody being left over is 10% with two departments, 40% with ten and 64% with twenty.

That is why the lesson's notice asks for a **reply**. A confirmation trades a bet for a piece of information. The deadline is there to set the pace, and what releases the removal is the list of confirmations, complete and dated. If there is silence, the next item is not “remove”. It is “phone”.

# linhas
## A promise becomes an item when you can say that it is finished
“Improve the table's timing” can stay on the list for a year. It does not say when it is done. This is the 7 am item, filled in.

| Field | Filled in |
|---|---|
| Title | Attendance ready by 7 am: from 90% to 95% of school days |
| Who relies on it and what for | Meals, at 7 am: quantity per group. Transport, at 7 am: morning routes |
| What happens today when it fails | The kitchen uses the previous count. Food is left over or runs out |
| Measure | The time at which the last school became available, per school day |
| Target and period | 95% over 60 consecutive school days, that is, up to 3 delays |
| What is already known about the cause | Both delays were on days when one school sent its data after 6.30 am |
| First step | Publish the schools that have arrived and mark the one that is missing |
| Done when | The measure is worked out by itself; the meals team knows where to look; the main cause has been dealt with |
| What to do if it fails tomorrow | Tainá tells Anselmo at 6.50 am, with the list of missing schools |
| Review | At the end of 60 school days, or if the meals team changes its hours |

Three fields deserve attention.

**What happens today when it fails** brings the consumer into the item without asking her to defend it. It is the sentence Rosa reads out when somebody asks why the new column will have to wait.

**First step** shows a way out that the “repair it or not” argument was hiding. The table can go out at 7 am with 41 schools and a warning, instead of going out at 7.40 with 42. For 41 kitchens, that is perfect punctuality. The promise is no longer all or nothing.

**What to do if it fails tomorrow** applies from now on, before any repair. It is the plan for bad days that the lesson mentioned, and it is usually the cheapest and most welcome part of the whole item.

The last point to watch is the end. A promise item **finishes** when the cause has been dealt with and the measure runs by itself. The promise goes on for ever and lives on the product's page, not on the list. If it drops again, a new item is born. Without that separation, the list fills up with eternal promises, and nobody can tell what is broken from what is being watched.

## Four promises at 95% leave one bad day in every five
Writing promises is enjoyable, and the product's page fills up with them. First, do the sum that the consumer lives. If the table has four independent promises, each kept on 95% of days, the chance of a day with **everything** right is

$$ 0.95^4 \approx 0.81 $$

Almost one day in five has some problem. The dashboard shows four green indicators, all on target, and Anselmo says that “this table is always broken”. Both are right. They measure different things.

This leads to three decisions. The first is to promise little: Google's book advises having the smallest number of targets that covers what matters, and dropping the one that has never helped to win an argument about priorities [@sreslo]. The second is to measure the **whole day** as well, from each consumer's point of view: “days on which the meals team received everything right”. The third is to watch how failures add up. If they happen together, on the same day of a power cut, the result improves: at the extreme, 95% of days are perfect. Independent failures upset more days. Failures that come together upset fewer days, with more force.

## Changing one field is three items, and the middle one is the one that vanishes
The lesson's repair had three stages: publish both names, notify with a date, remove the old one. On the list, they have to be three separate items, because they finish at different times.

| Item | Done when | What people usually forget |
|---|---|---|
| Publish both | A daily check shows the two fields equal in every row | The check; the two fields start to diverge |
| Notify and follow up | Every known consumer has replied, with name and date | The whole item; it looks like “only an email” |
| Remove | 30 days with no reads of the old field, and the list of replies complete | The removal; two names stay for ever |

The third omission has a price too. Two fields with the same meaning force every new person to find out which one counts. Living side by side was scaffolding. Scaffolding that stays becomes a wall.

The criterion “30 days with no reads” requires the use of each field to be recorded. If your platform only records access to the table, write that in the item, and trust the replies more than the silence. The record also cannot see the person who copied everything into a spreadsheet in March and still consults it.

## Four steps for following data to whoever decides
To know whom to notify, you need to know where the data goes. The MIT tradition created a drawing for this, the information product map. Paul Lin applied it to pressure measurements in oil wells, in a master's thesis, with a four-step routine: trace the path and draw it; mark every boundary between systems and between organisations; choose questions about quality; ask the questions **at every boundary** and write down the answers [@lin2012, p. 2].

There is a reason for choosing the boundaries. Wang's group observes that quality is usually lost when data passes from one department to another, more than inside one of them [@wang2002, p. 3]. In school attendance, the path and the boundaries would be these.

| Stretch | Boundary | Question to ask |
|---|---|---|
| The teacher marks the absence | Paper to system | Does “left early” count as present? |
| The school office sends it | School to town hall | What happens when the internet goes down? |
| The team joins the 42 schools | System to table | How do we know that one is missing? |
| The meals sheet reads it at 7 am | Table to spreadsheet | Who finds out if the reading fails? |
| The kitchen receives a number | Spreadsheet to person | Does the number say which group and what time it refers to? |

Every “we do not know” is a candidate for an item. The map fits on one sheet and can be made in a morning, by walking the path instead of reading the documentation. Lin found three problems this way, one of them in the very number that identifies the well [@lin2012, p. 2].

## What watching the use teaches, and what the usage record gives away
Bode and colleagues recommend that the organisation watch how its data products are used. There are two gains. Those who publish see the effect of their own work, and that gives them an argument for asking for people and time. And a public quality score changes behaviour: one of the interviewees said that knowing the result would be reported was already enough [@bode2024, p. 12-13].

The usage record answers questions no meeting answers: which fields nobody has read for 90 days, which new consumer has appeared, at what time the table is really read. If everybody reads it at 9 am, the 7 am promise can be relaxed, and the list loses an item. **Watching the use also helps you to promise less.**

The record has a delicate side. It says who looked at what, and when. In a table about children, that surveillance is necessary: seeing who had access protects the people in the table. About colleagues, it needs a limit. Use the record by department and by program to decide about the product. Do not use it to remark that somebody works at night. Tell the departments that the record exists and what it is for.

## The obligation that does not phone: three articles read slowly
Rosa's list has to contain something nobody will ask for. The table holds data about children and teenagers. The Brazilian data protection law, the LGPD, was read for this lesson in the updated text on the Chamber of Deputies' portal, on 28 December 2026.

**Article 14.** Data about children and teenagers must be processed in their **best interest** [@lgpd]. It is not a formality to be signed. It is a decision criterion that applies to every new request. When somebody asks for “the list of those who are often absent, with addresses”, the first question becomes: does this serve the child?

**Article 15.** Processing ends, among other cases, when the purpose has been achieved or when the data is no longer necessary for it [@lgpd]. Tuesday's meal count loses its purpose on Tuesday itself. Attendance by pupil has other uses, with other deadlines.

**Article 16.** Once it has ended, the data is deleted, with exceptions: complying with a legal obligation, study by a research body, transfer that respects the law and exclusive use by whoever controls the data, provided it is anonymised [@lgpd].

Translated into items: one that sets the retention period **for each purpose**, with whoever answers for the legal decision; one that makes the deletion happen by itself; and one that checks, every six months, whether it also happened in the copies. The third is the one missing from almost every list. The exact period for school records involves education and public archive rules that vary between school systems. It is decided by the legal department together with whoever looks after data protection, and not by the data team alone. The lesson [aula:lgpd] introduces the law with more room.

## People outside already have a right to a written promise
The Brazilian public service knows this lesson's idea by another name. Law 13,460, of 2017, tells every public body to publish a **Service Charter for Users** (*Carta de Serviços ao Usuário*). It includes, at least, what is offered, what has to be presented, the stages, the maximum time and where to complain. It must also set out the commitments and quality standards [@lei13460, art. 7]. The body assesses, at least once a year, satisfaction, whether deadlines were met and the improvement measures, and publishes the result [@lei13460, art. 23].

The law is about those who use the public service, and not about the table one department sends to another. The lesson borrows the form. A half-page charter suits an internal data product well: what it is, which decision it is for, how to ask for access, by what time it arrives, what we do when it fails, where to complain and when we give notice of changes. Two of the charter's questions are usually missing from technical pages: **where to complain** and **what happens to the complaint**. If the only answer is “talk to Tainá”, the charter has revealed a debt.

## A consumer the town hall did not choose: the Bolsa Família law
Real school attendance has a consumer of some weight. The law that recreated Bolsa Família, Brazil's cash transfer programme for poor families, makes staying in it conditional on, among other things, minimum attendance of 60% for children from 4 up to 6 years old and 75% for those from 6 up to 18 who have not finished basic education [@lei14601]. The regulation on follow-up sets five recordings a year, one every two months [@portaria1058, art. 8].

Now read the consequence as somebody who maintains the table. Failure to comply affects the benefit **unless the recorded reason is** among those the regulation accepts, such as the service not being offered or a health matter [@portaria1058, art. 13 and 18]. The effects are gradual: a warning at the first record, a one-month block at the second, a two-month suspension from the third [@portaria1058, art. 15]. And it is up to the municipality to record these conditions in the education or health system [@portaria1058, art. 18].

Put the three sentences together. A child was in hospital for three weeks and the school knew. If the **reason** field was left blank, the system receives an absence with no explanation. The field the team would call optional may be what separates a month with income from a month without it. The regulation itself includes deadlines, appeals and support for the family, and an empty field does not decide everything alone. Even so, it is hard to find a better example of a silent promise. “Reason filled in for 98% of long absences” would never be requested by meals, by transport or by the family, who do not even know that the field exists.

::: exemplo The item that comes out of this reading
**Title:** Reason recorded for absences that take attendance below the minimum. **Who relies on it:** families in the programme; social care. **Measure:** the fraction of those absences with a valid reason, ten days before the two-month period closes. **First step:** a list per school of the absences with no reason, handed to whoever can complete it. **Take care:** a health reason is sensitive data; the meals team does not need to see it. The target and the periods belong to the lesson; check the official calendar for the year.
:::

The case also shows why the word SLA does not fit everything. There is a heavy consequence, and it falls on people who did **not** sign anything.

# quebre
## What an incomplete table cost
Go back to England's spreadsheets. This is one of the rare cases in which somebody measured, with a serious method, what happened to the people at the far end.

The error cut off cases by accident, and by accident hit some regions much harder than others. Thiemo Fetzer and Thomas Graeber realised that this amounted to an experiment nobody would dare to run: drawing lots for places to go without tracing. They compared 315 areas, before and after. The most and the least affected were on the same path until the error, and parted from then on [@fetzer2021].

Cases traced in time were associated with 63% fewer new infections and 66% fewer covid-related deaths over the following six weeks, compared with those that were delayed. The estimate is about 0.24 deaths per case referred late. The share of contacts reached within 24 hours fell from close to 80% to a little over 60% [@fetzer2021]. These are estimates, with assumptions that the article defends and tests. The direction held up under the authors' many checks.

Three things in this story matter to a work list.

1. **The broken promise was completeness**, and nobody was measuring it. The deadline was met: there was a number every day.
2. **Those who suffered were not consumers.** The tracing teams used the data. The people who fell ill did not know it existed.
3. **The repair fitted in a small item.** Comparing how many rows left with how many arrived is an old check. What was missing was somebody whose job it was.

This is no occasion to mock the spreadsheet. It was the bridge between a laboratory and a system, put up during months of emergency. Bridges like that exist in every organisation. The question is whether yours has somebody counting what goes across.

## The consumer nobody knew
In the United Kingdom, the Department for Education keeps a database with the school qualifications of millions of people from the age of 14. More than 12,000 organisations could consult it to check qualifications. One of them, an employment screening firm, started using it for something else: helping gambling sites to confirm whether customers were 18. The access lasted from September 2018 to January 2020, with more than 20,000 searches. The department found out from the press. The data protection authority issued a formal reprimand and said that the fine would have been 10 million pounds, were it not for its new policy on public bodies [@hunton2022]. The account we read is by a law firm; the authority's document did not open for us.

Technically, the product worked. It was up, answered quickly, and the data was correct. None of the lesson's targets would show a problem. What was missing was a type of work with no glamour: reviewing who has access, what for, and being suspicious of a pattern of use.

Read it next to the fish sum. There are two reasons for discovering consumers, and they pull in opposite directions. One is to **protect the users** from a change without notice. The other is to **protect the people in the data** from improper use. The same list serves both, and so it deserves a repeating item: “every six months, confirm with each consumer whether they still use it and for what purpose; withdraw access from those who do not reply, with notice”. Who can authorise the use is the subject of [aula:donosdados3].

## When the promise is kept too well
Google's reliability book tells a story that sounds like a joke. An internal service hardly ever failed. So other teams came to rely on it as if it could not fail. When it did, everything fell at once. The solution was strange: if the quarter went too well, the team **switched the service off on purpose**, for a controlled period, so that careless dependencies would show up while they were new [@sreslo].

Rosa's table promises 95%. Suppose it spends a year arriving at 6 am every day. The kitchen brings its preparation forward to 6.15, without telling anybody. The written promise is still 7 am, and the **real** promise has become 6 am. On the first day it arrives at 6.50, there will be a crisis, and the team will say, rightly and uselessly, that it did what was agreed.

Nobody suggests delaying school meals to teach a lesson. The possible translation is gentler: every quarter, compare what was promised with what was delivered. If the margin is large and constant, talk. Either the promise goes up, with the work that requires, or the kitchen learns that it is using a courtesy. The lesson already provided for this review. The case shows why it is not red tape.

## When the obligation and the promise collide: Inep's microdata
A Brazilian case brings together almost everything in this lesson: outside consumers, a contract change, a legal obligation and data about pupils.

Inep, the federal institute for educational research, had for years published the microdata of the School Census and of Enem, the national secondary school exam, with one row per pupil and no name. Researchers, journalists and governments relied on it. On 22 February 2022, the institute explained in a statement that the files were being restructured to prevent people from being identified, because of the LGPD. The historical data sets were taken down, and the new format came with much less detail [@cgu2022, item 3]. A study commissioned from the university UFMG had analysed privacy in the censuses and served as a basis for the decision.

Thirty-three organisations published a statement against it, speaking of a step backwards and of harm to research [@cgu2022, item 3.4]. Notice who they are: consumers the product had, and who learnt of the change afterwards.

The Office of the Comptroller General (*Controladoria-Geral da União*) analysed the case. It did not deny that privacy matters. It criticised the **path**: in the case of Enem, the institute's note pointed to no evidence of significant risk to people, and had not weighed the public interest. It recommended that data sets already published should continue in their usual format until that assessment had been made and justified, and listed intermediate measures, such as access records, statements of responsibility and anonymisation techniques [@cgu2022, items 7.7, 8.1.3 and 9]. In October 2025, a federal court ordered Inep to release the microdata with anonymisation that preserved its usefulness, within 180 days. An appeal was possible [@mpf2025]. We have not established what came afterwards.

Who was right? Both concerns were legitimate. One row per pupil, combined with other data sets, can reveal somebody. And without the rows you cannot see, for example, how race and income cross in the results of an exam. What the case teaches is about the **list**:

- The obligation had been foreseen since 2018, when the law was published. As an item, with a deadline, it would have competed for attention over years, and not in one week.
- Between publishing everything and withdrawing everything there were steps: living with both formats, giving controlled access to research, notifying with a date.
- The consumers were known. Thirty-three of them knew how to sign a letter.

This three-point reading belongs to the lesson, made from outside and with documents from one side of the argument, that of the overseers.

## “They had to fight with all the other items on the list”
This lesson's solution is to put everything on one list. We have to listen to those who tried.

In the interviews by Bode and colleagues, one of the most cited difficulties was passing responsibility to the departments. One person described the scene: publishing data for others had to compete with every item on the department's list, and the team saw no value in it [@bode2024, p. 11]. The departments often received nothing for effort that benefited others, and left it for later.

This hits the lesson squarely. **Making work visible does not make it important.** On the list, the promise to the meals team appears next to the column the boss herself asked for. Appearing helps it to lose in plain view, which is already better than losing in the dark. Even so, it is losing.

The authors suggest three answers: people dedicated to the data product, even if the team is smaller; a unit that cuts across the departments and helps to prioritise; and use in plain view of everyone [@bode2024, p. 12-13]. These are recommendations drawn from 15 interviews, a good part of them with experience of the first phases of adoption. A study comparing organisations with and without each measure is missing.

::: debate One single list, or a reserved share?
**Single list.** All work competes for the same time, in plain view. The product owner answers for the trade-off. Nobody hides upkeep.

**Reserved share.** Whatever is urgent and requested always beats whatever is important and silent. Setting aside a fixed slice protects the promise from the mood of the meeting.

**Where each is right.** The single list works when whoever sets the order has authority over both ends and looks at the measures. The share works when whoever asks is stronger than whoever sets the order. The lesson's decision mixes the two: a single list, with room reserved for what is below target. How to organise those layers, and within what limits, is in [aula:podatab].
:::

## A kitchen with the right data can still throw food away
It is wise to lower expectations about what the 7 am table can achieve. Joyce de Moura, in a master's dissertation at the University of Brasília, weighed the waste in 13 state schools in the Federal District, over 130 days of preparation in the morning shift. 1,801 kilos went into the bin, 29% of everything produced. On 92% of days, the rating was bad or very bad [@moura2023].

It is tempting to conclude: “with attendance on time, this ends”. The study does not say that. Leftovers also depend on the menu, the size of the portion, taste, the heat, the snack brought from home. The count of pupils is one of many possible causes, and the abstract does not separate how much belongs to each.

The consequence for the list is a field hardly anyone fills in: **which decision changes, and what else has to happen for the result to change?** If Anselmo receives the number at 7 am and the rice went into the pot at 6.40, the kept promise is of no use. Ask about the pot before promising the time. The data product answers for arriving on time and right. It does not answer alone for the plate, and should not promise that in order to win funds.

## Those who type are in the chain too
The two forgotten ends of a data product are the people in the data and the people who **produce** it.

Nívia da Silva, in a master's dissertation at UFMG, describes how attendance for Bolsa Família was recorded in the city of Belo Horizonte at the time of the study. Forms went to the schools to be filled in with percentages, reasons and transfers; they went back to the co-ordinator; in state schools, the school secretaries entered them in the system, with strict deadlines. Some of the children were listed as “not located”, with no known school, and outside the follow-up [@silva2015, p. 28-29].

Every improvement a consumer asks for can land there. “We want attendance per lesson, and not per day” is one column for the reader and five more marks per group for the teacher. On the list, the request appears with the transport team's name and its value for the routes. The teacher's cost does not appear, because she was not in the meeting. Sambasivan and colleagues recall studies of frontline health workers in India whose data work was invisible and very badly paid, on top of all their other tasks [@sambasivan2021, p. 3].

Add a line to the item template: **who will have to type, measure or tick more, and for how long**. If the answer is “nobody”, check twice.

## The promise that shows who failed
At half past six, Marcílio, who owns the ice plant, rings Dália. She is the product owner of the fish landings table for a fictional association of five ports. “I sent ice for 9 tonnes to the North port. There were 23. I threw fish away.” The table said 9 because the afternoon count had not gone up.

The table promises to be complete on 95% of days. Dália opens the measure for the last 60.

| Port | Complete days | Rate |
|---|---|---|
| South, Bay, Lighthouse and Island | 58, 59, 57 and 60 | from 95% to 100% |
| North | 37 | 62% |
| All together | 271 out of 300 | 90% |

The item she wants to put on the backlog looks innocent: publish completeness **by port**, on the page that Marcílio, the co-operatives and the board open every morning. She writes to Eurico, who runs the North port, as a courtesy. He replies within a minute: “if that goes out, you finish me”.

**What Eurico did not say in the message.** The North's scales have been breaking down since March. He asked for new ones twice, and the money went to the pier at Bay. The count is done by hand by one person, after the shift. And there are rumours that a port will be closed. The number is true, and he is right to fear what will be done with it.

**What Dália also knows.** Marcílio loses money every week because of data that carries her signature. The 90% average, which has been on the page for a year, hides the North and casts a faint suspicion on the other four as well. She was the one who chose to show the average, to avoid precisely this conversation.

**Does going public help?** The question has decades of study in health care. In the American state of Wisconsin, Hibbard, Stockard and Tusler compared hospitals whose performance was made public with hospitals that received only a private report. Publishing appeared to stimulate improvement work precisely in the areas with low scores [@hibbard2003]. That is Dália's argument. A 2018 Cochrane review, however, gathered 12 studies and concluded, with low certainty, that publication may make little or no difference to the performance of those being assessed. Some patient outcomes may improve slightly, and the evidence is not enough to guide decisions [@metcalfe2018]. We read the abstracts of both, and a hospital is not a port. Take the doubt to the table: **a number in plain view moves those who have the means to act.** Eurico has no means of buying scales, and shame does not weigh fish.

So the item changed shape before it joined the list. Dália discarded two versions. Publishing the next day would be the quickest and would protect Marcílio. Eurico would start filling in the count by guesswork, and the table would be green and wrong. Showing the rate to Eurico in private, and to nobody else, would preserve the relationship. Marcílio would go on buying ice for fish he knows nothing about.

What went on the backlog was three items, in this order:

1. **Warn today whoever gets hurt.** From tomorrow, the North's line reads “partial count until 6 p.m.”. Marcílio telephones before sending the ice.
2. **Take the cause to someone who can pay.** One sheet for Socorro, the director: 23 incomplete days, two requests for scales, the ice wasted. Eurico signs it too and speaks first.
3. **Publish by port in 30 days**, all five, each with a line on the cause written by the port itself. The date stands with or without new scales.

The third item is the one that hurts. Eurico asked for the date to depend on the scales, and Dália said no: another promise with no deadline would hand the loss back to Marcílio. The two did not speak for a week. On the day of publication, the North's line said “71%; scales replaced on the 22nd”. One board member read only the 71%.

::: exercicio The line that exposes a colleague
A promise made by your data product is failing because of one department alone. Write: (a) the backlog item that protects, tomorrow, whoever uses the data; (b) the message to the person who heads the department, before anything is published; (c) the line on the cause that you would accept from them, and one you would refuse.
:::
::: solucao
(a) “Mark the department's line as partial, with the time at which it closes. Done when the person who decides with it says they have seen it.” (b) “Your department shows 62%, and the average was hiding that, by my choice. I want to publish by department on the 30th. Before that, I need to understand the cause and take up with you whatever does not depend on you. May I come over on Tuesday?” (c) I would accept “counted by hand since March; scales requested on 4 April and 9 June”. I would refuse “mistake by the afternoon staff”, which swaps the cause for people.

**Marking, from 0 to 5.** The first item protects the users without waiting for the agreement (1). The message arrives beforehand, with the number and the date (1). Recognises their own part in the delay (1). Separates what the department controls from what it does not (1). The accepted line can be checked, and the refused one blames people (1).
:::

**One step up.** A principal notices that choosing the average was already a political decision, taken in silence by the data team. Socorro, the director, has a harder reading available. The two requests for scales stopped on her desk, and she saw them only as an expense, because nobody connected them to the ice. And the rumour about closing a port came out of a question she asked and did not explain. As long as a bad number can decide who closes, every port will have a good reason to send good numbers.

## The data arrived, and nobody did anything with it
The saddest defect is not in the table. Maria das Graças Santiago analysed, in a master's dissertation at UFBA, the attendance and follow-up reports of children at a state school in Salvador who did not meet the Bolsa Família condition. The documents recorded reasons, including collective problems that made it hard to get to school. Follow-up with the families was extremely rare [@santiago2017].

It is one school, and we read the abstract. The scene serves as a warning. The data product kept its promise: the reason was there. At the other end, the social care team did not have the hands to act. Improving the table at that point would be polishing the window of an empty room.

When a consumer does not use what they asked for, there are three hypotheses, and only one belongs to the data team. The data is no good. The data is good, and there are not enough people to act. Or the data was never meant for acting, but for accountability. The question that separates them is: “tell me about the last time this table changed what you were going to do”. If there was no last time, the right item may be to talk to whoever runs the department, or to withdraw the promise.

## The word “product” has no place for the child
Calling the user of the data a customer corrected an old defect. It brought another. In a market, product, customer and supplier cover almost everything. Here somebody is left over: the person **described** by the table.

Product logic says grow: more consumers, more uses, more fields, higher satisfaction. Data protection says the opposite: fewer fields, declared uses, an end date. Both are legitimate, and the tension is not settled with a sentence. It requires the person described to have **representation** on the list. Some ways, proposed by this lesson:

- Every new request carries the line “what changes for the people in the table”.
- The success indicator includes something that goes down: fields removed, accesses closed, copies deleted.
- Somebody from the school or its council takes part in the yearly review, in language people understand.
- A request can be refused for doing harm, even if the customer is left unhappy.

The test is to imagine a pupil's mother reading the whole work list. If any item needs to be explained with excuses, it deserves another conversation.

## When not to treat it as a product
- **When nobody outside decides with the data.** An intermediate calculation of the team's own needs no promise. Give it a comment and move on.
- **When it is used only once.** An analysis for one meeting deserves care and a date, and not a monthly target.
- **When the team cannot keep it up.** Promising 7 am with one person, and no stand-in, is creating a promise that goes on holiday. Publish “no guaranteed time”, in large letters.
- **When the right promise is to stop.** If the best decision for the people described is not to have that table, the list of improvements is the wrong list.

# agora
## An afternoon to put the promises on the list
A three-hour routine for a product that already exists. The times are the lesson's suggestion.

1. **A week before: two lists.** Ask for last month's access record. Separately, ask the departments who uses the table. Do not show one list to whoever is making the other.
2. **Count the consumers (20 min).** Cross the two. Work out the estimate. Write the names still to be discovered as an item.
3. **One sentence per consumer (40 min).** “At ___, I decide ___ with this. If it does not come, I ___.” Those who cannot complete it may not need the promise.
4. **Write the promises (40 min).** Four per product at most. Include completeness. For each: measure, target, period, and what happens if it fails.
5. **Measure with what there is (20 min).** Twenty days counted by hand are worth more than a dashboard next quarter.
6. **Go through the five types (30 min).** Request, promise below target, change, debt, obligation. At least one candidate of each. If a type is empty, be suspicious.
7. **Write the line for those who are not in the room (15 min).** Those in the table, those who type, those who look after the law.
8. **Tell each department what to expect (15 min).** Including what will take a while.

The first result is almost always uncomfortable: the list grows. It has not grown. The work already existed, and now it has a name.

## Exercises
::: exercicio 1. Who speaks for this item?
Classify each situation into one of the five types and write the mechanism that would make it show up without anybody complaining. (a) The vaccination table has 3% of dates in the future. (b) The program runs on a version that will stop being maintained in June. (c) Finance wants the amount in pence. (d) CVs received in 2021 are still stored. (e) We are going to replace “neighbourhood” with an official code.
:::

::: solucao
(a) A promise below target, or a promise still to be written; a daily check with a count. (b) Technical debt; a calendar of support end dates, reviewed every quarter. (c) A new request; it already has a voice. Notice that it may hide a contract change, if the current field is replaced instead of a new one being added. (d) An obligation; a retention rule with a date and somebody who checks. (e) A contract change; the list of who uses “neighbourhood”, field by field.

An extra point for those who noticed that (a) and (e) are about people: a wrong vaccination date may deny somebody a dose, and replacing neighbourhood with a code may make it less difficult to locate somebody.
:::

::: exercicio 2. The team's ceiling
A team has 160 hours per fortnight. Building a product costs 80 hours and maintaining each one costs 10 per fortnight. Today there are 12 products. (a) What is the ceiling? (b) How long does the next one take? (c) The team can spend one fortnight's free hours automating checks, and the cost falls to 8 hours per product. What changes?
:::

::: solucao
(a) $160/10 = 16$ products. (b) $160 - 120 = 40$ hours are left. The next one takes 2 fortnights, and not half of one, which is what the sum of 80 in 160 would suggest. (c) The ceiling goes to $160/8 = 20$. The free hours become $160 - 96 = 64$, and the next one takes 1.25 fortnights.

With automation first, the next product is ready in 2.25 fortnights instead of 2. The investment of 40 hours gives back 24 in every following fortnight and pays for itself in less than two. It is an item with no owner on the list: it belongs to the debt type, and it always loses if the question is “who asked for it?”.
:::

::: exercicio 3. The target with one more consumer
The delay beyond the usual has a mean of 15 minutes, and each minute of margin costs £3 per day. A late day costs the meals team £900. (a) What chance of being late is worth accepting, and with what margin? (b) Social care comes in, with a cost of £450. What changes? (c) Does the result authorise you to say “the target must be 97%”?
:::

::: solucao
(a) $p^{*} = 15 \times 3/900 = 5\%$. Margin: $15 \ln 20 \approx 45$ minutes. (b) $K = 1{,}350$; $p^{*} = 45/1350 \approx 3.3\%$; a margin of $15 \ln 30 \approx 51$ minutes. The harm grew by 50% and the margin by 6 minutes.

(c) Not by itself. The sum suggests a target close to 97% **if** the exponential curve describes the bad delays, if the costs of the two add up and if they are right. Large delays, which matter most, are usually more frequent than the exponential predicts: a power cut does not follow the curve of ordinary days. Use the result to show that the answer hardly moves with the cost, and check the curve against the history.
:::

::: exercicio 4. The deadline grows with the logarithm
Each consumer changes the field in an exponential time with mean $\tau$, independently. Show that the deadline $T_n$ for all $n$ to finish with probability $q$ is $T_n = -\tau \ln(1 - q^{1/n})$ and that, for large $n$, it grows like $\tau \ln n$. Compare with $n = 40$, $\tau = 20$ and $q = 0.9$. What does this say about a policy of “always 60 days”?
:::

::: solucao
The chance of one finishing by $T$ is $1 - e^{-T/\tau}$. By independence, that of all of them is $(1 - e^{-T/\tau})^n$. Setting it equal to $q$: $1 - e^{-T/\tau} = q^{1/n}$, so $T_n = -\tau \ln(1 - q^{1/n})$.

For large $n$, $q^{1/n} = e^{(\ln q)/n} \approx 1 + (\ln q)/n$. Then $1 - q^{1/n} \approx \ln(1/q)/n$ and $T_n \approx \tau \ln n - \tau \ln \ln (1/q)$. The second term does not depend on $n$. $\blacksquare$

With the numbers, the exact formula and the approximation both give 119 days. In 60 days, the chance of all 40 being ready is 13%. A single-deadline policy is generous to a product with two consumers and almost certain to fail with forty. The growth is slow, and that is good news: doubling the consumers adds $\tau \ln 2$, about 14 days. The weakest assumption is independence. If all of them are waiting for the same person to come back from holiday, the right deadline is that of her holiday.
:::

::: exercicio 5. Why the nets underestimate
Let there be $N$ consumers, $a$ of them on list A and $b$ on list B, with $m$ on both. (a) Show that, if being on B does not depend on being on A, $N \approx ab/m$. (b) Suppose those on A have a **higher** chance of being on B than the rest. Show that the estimate falls below $N$. (c) Propose two nets that get in each other's way less.
:::

::: solucao
(a) The fraction of B among those on A is $m/a$. With no dependence, it estimates the fraction of B among all, $b/N$. Setting them equal, $N \approx ab/m$. (b) Now $m/a$ tends to be larger than $b/N$. So $m > ab/N$ and, inverting, $ab/m < N$. $\blacksquare$

(c) The two nets need to fail for different reasons. The access record misses those who receive it by email; the question to the departments misses forgotten programs. Another possible net: asking those who receive **reports** where the numbers come from, starting from the paper and not from the table. And a fourth, noisier: announcing that the table will have a planned interruption, with a date and a channel for complaints. Do not interrupt without notice data that somebody relies on to eat.
:::

::: exercicio 6. The request that looks innocent
Transport asks: “include the pupils' addresses in the attendance table, to adjust the bus stops”. Write the answer as an item, with the line for those in the table, and propose an alternative.
:::

::: solucao
**Need:** to choose stops near where people live. **What changes for those in the table:** every department that reads attendance would start to see where each child lives and when she is not at school. Together, the two fields say when a home has no adult in it or a child is outside the expected place. **Alternative:** the department that keeps the addresses works out, once every six months, how many children live less than 400 metres from each possible stop, and hands over only the count, with no very small groups. **Done when:** transport receives the count, and no address has entered the table. **Who needs to have a say:** whoever looks after data protection.

The answer “we cannot, because of the law” would end the conversation and leave the stop in the wrong place. A good item serves the decision with the least data possible.
:::

## A qualifying case: the buses nobody saw
::: exercicio 7. The occupancy table
A fictional city publishes **bus occupancy** by route and hour. The team has 5 people and 300 hours per fortnight. It maintains 4 products, with 45 hours of care for each. The table's targets: file delivered by 5 am on 99% of days; measured, 99.3%. The work list has these candidates:

1. Planning wants an occupancy forecast for the next day (120 hours). The head of department supports it.
2. The “route” field will change to a new code in 60 days; the announcement has already been made on the team's noticeboard.
3. The records have kept each passenger's card number for four years. In August, the legal department recommended setting a retention period. Nothing was done.
4. An intern noticed that 6% of the buses send no occupancy. Almost all are on the routes of the southern outskirts, with older vehicles.
5. The main program is understood only by Ivo, who goes on holiday in three weeks.

Additional facts. The access record shows 20 consumers; a question to the departments brought 14; 7 are on both lists. Planning uses the table to cut services on empty routes. In the next fortnight there is a meeting to decide on cuts in the south.

Write the list for the next fortnight, with order, hours and justification. Say what to answer the head of department, what to do with item 2 and what the 99.3% is hiding.
:::

::: solucao
**Hours.** Upkeep takes 180. That leaves 120, exactly the size of the forecast. Whoever put the forecast first has spent everything.

**What the target hides.** It measures the delivery of the **file**. The file arrives, and 6% of the buses are not in it. Worse: the failure is not random. If missing occupancy is read as low, the southern outskirts look empty, and the meeting will cut services for people who already travel in the oldest vehicles. It is not a matter of 6%. It is next fortnight's decision being taken over a hole. The promise of completeness **by region** is missing.

**A defensible order.** *First*, item 4, in two parts: today, tell planning in writing that the south is undercounted and ask for the cuts to wait (4 hours); then, mark the buses with no data as “no information”, and never as zero, and publish the coverage by route (about 30 hours). *Second*, item 5: two weeks of work in pairs with Ivo, before the holiday (30 hours). *Third*, start item 3: find out which purpose requires the card number, for how long, and take the proposal to the legal department (20 hours). *Fourth*, item 2 replanned (20 hours). A total of 104, with 16 to spare. Another order between the second and the third is acceptable with a good argument.

**Item 2.** The team's noticeboard is not a notice. There are 27 known consumers, and the estimate is $20 \times 14/7 = 40$: some 13 are missing, probably more. With 40, and switches taking 20 days on average, the chance of all being ready in 60 days is 13%. Publish both fields, look for the unknown ones and replace the fixed date with removal after confirmation and 30 days with no reads.

**To the head of department.** “The forecast is possible and takes a whole fortnight. Before it, there is a problem at the base: the buses in the south are vanishing from the count, and the forecast would inherit the error. I propose correcting that now and starting the forecast in the following fortnight. I also ask for the cuts in the south to wait for that number.” The answer connects her request to the silent item, instead of setting the two against each other.

**Marking criteria.** Excellent: sees that the failure is not random and that the decision is imminent; acts before the meeting; separates a delivered file from complete data; estimates the unknown consumers and states the limit of the estimate; treats the card number as an obligation with a purpose and a period; looks after Ivo's holiday without treating him as a risk to be removed. Good: gets four right. Insufficient: puts the forecast first because of who asked, or celebrates the 99.3%.
:::

## A small and feasible piece of research
**Question.** Does writing promises on the same list as requests change the share of time they receive?

**Method.** From 6 to 10 data teams, followed for six months. In the first two, only observation. Then teams drawn by lot start recording promises below target as items; the others join two months later. Each team is compared with itself and, in the same month, with those that have not changed yet.

**Data.** All finished items, classified into the five types by two people who do not know the team's phase. Hours by type, in bands. Three promises per team, measured by a program and not by report. A short interview with two consumers per team, at the start and at the end.

**Analysis.** The fraction of time on silent work and the fraction of promises kept, with a confidence interval that respects the grouping by team. The plan is published beforehand.

**Threats.** Naming a type changes the classification: the same work may move from “support” to “promise” while nothing changes, which is why hours count more than items. Volunteer teams already care about the subject. And six months may be too short for promise-keeping to react.

**Ethics.** No data by person, no comparison between teams handed to managers, and the results returned to the consumers interviewed.

# lembrar
## What holds today, and how firmly
| Statement | Strength | Where it comes from |
|---|---|---|
| Incomplete data can cause serious harm without looking wrong | High, for the case studied | A natural experiment with 315 areas |
| Quality requirements are neglected in agile teams | Medium | A mapping of 156 studies, without measuring frequency |
| Publishing for other departments loses the contest on the list | Medium | Interviews with 15 professionals |
| Upkeep sets a ceiling on the number of products | Certain, within the model | Proof |
| Putting promises on the list makes them better kept | Unknown | We found no study that measures it |
| The five types cover the work of a data product | Untested | This lesson's division |

The fifth row is the lesson's thesis. It is reasonable, comes from a clear mechanism and has not been measured. Treat it as the best bet available, and write down what happens in your team.

## Does the automatic contract solve it?
There is a technical answer to almost everything here: write the promises in a file that machines read, and block the change that breaks somebody. It is the subject of [aula:contrato], and it has come a long way.

::: debate How far automation goes
**For.** A check that runs by itself does not tire and does not forget. It would have flagged the cut-off rows on the same morning. It turns the promise into something that fails loudly.

**Against.** The contract only checks what somebody thought of writing. “Reason left blank” passes any format check. Nor does the machine know that the pot goes on the fire at 6.40, or that the south is undercounted.

**This lesson's position.** Automate the measure and the lock. Do not automate the question “who decides what with this?”. Conversation discovers the promise, and the contract watches over it. Foidl and colleagues examined 100 data problems in open projects, and a third came from an incorrect data type [@foidl2024, p. 12]: that is a great deal of work a machine can take off people's hands, and it is far from being all of it.
:::

## Three open questions
**1. What makes an department look after data that only serves the others?** Bode and colleagues show the difficulty and suggest visibility and dedication [@bode2024, p. 11-13], without comparing alternatives. *How to investigate:* within one organisation, draw lots for products to receive a monthly report on who used them and what for, and measure the time dedicated and the promises kept. *Threat:* the report may turn into a contest for audience, with undemanding promises.

**2. How much harm do changes in internal tables do?** The figure of 7.9% is from code libraries [@ochoa2022, p. 2]. In this search, we did not find an equivalent for tables inside organisations. *How to investigate:* the history of the tables and queries in a repository of transformations, counting which queries fail or **change their result in silence** after each alteration. *Threat:* public repositories are better looked after than private ones.

**3. How can the people in the data be represented?** The data mesh literature gathered by Goedegebuure and colleagues describes in detail those who produce and those who consume [@goedegebuure2024, p. 7-9]. The person described appears above all as a matter of rules and access, in this lesson's reading. *How to investigate:* workshops with families and school teams reviewing a real work list, comparing what each group would refuse. *Threat:* participation becomes decoration if no item can be stopped.

## What would make this lesson change its conclusion
- A study in which teams with a list made only of requests kept their promises as well as those that record them.
- Evidence that the single list makes the promise worse off, because it exposes it to whoever asks loudest, and that a fixed share works better in similar conditions.
- Data showing that internal consumers warn early and well when something fails. Much of the lesson assumes that they do not.
- An upkeep cost that fell close to zero with automation. The ceiling would rise so far that it would stop mattering.

## To keep
Only one of the five types of work can ask. Give the other four a voice: a measure, a usage record, a booked talk, a calendar. Promise completeness before you promise the time. Count the consumers with two nets and distrust the result. The size of the change does not predict the harm; the use does. And write, in every item, the line for those who are in the table and not in the room.

Next Monday, open your list and look for the oldest promise it does not mention. **Who would be the first to find out if it failed tomorrow, and how?**
