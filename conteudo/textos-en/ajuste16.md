# ideia
## "How much architecture?" is three questions
The three organisations have already chosen **which** practices to use. The question left over is one of quantity, and it tends to be answered with a word that does not help: "enough". Split it into three, and each part has an answer.

::: definicao Dose of enterprise architecture
**Set:** which practices go in, and which work only together.

**Size:** how many hours, how many people, how often.

**Place:** who maintains it. The organisation itself, a partnership, a central body, or nobody, because the rules have already decided.
:::

The neighbouring lessons look after parts of this. [aula:tailoring] teaches you to **remove** a line from a method without losing what it protected. [aula:ajuste15] measures the excess of a requirement in an organisation of five people. [aula:govminima] builds the smallest governance that works. This lesson closes the enterprise architecture part with what they leave open: how to choose the set when practices depend on each other, when the work should live outside the house and what Brazilian law decides before you begin.

## Two questions say more than the number of employees
When Augusto asks "what does a company our size use?", he is looking for the answer in the wrong variable. Jeanne Ross, Peter Weill and David Robertson proposed another, in a 2006 book that still organises the conversation. To know how much architecture is needed, ask two things: how far the parts need to **work in the same way**, and how far they need to **share the same data** [@ross2006, p. 27-28]. Crossing the two gives four operating models [@ross2006, p. 29].

Applied to the three organisations, the questions separate what size mixes up. The reading in the table is this lesson's.

| | Work alike? | Share data? | What this calls for |
|---|---|---|---|
| Santa Flora | Little: each clinic has its own speciality | A lot: the same patient goes through three | Agreement on the register, freedom in the rest |
| Olho Claro | Little: a school and a health centre are different trades | A lot: the same family appears in both queues | A place to decide whose each piece of data is |
| Jequitibá | A lot: every branch follows the same rule | A lot: there is one account | Standards and evidence |

The clinics and the council have very different sizes and the same shape. The co-operative, which Augusto would put with the clinics for being "medium-sized", is the one that most needs standards. The authors themselves warn that standardising has a price: it limits innovation in each unit and forces out systems that worked well [@ross2006, p. 27].

## Ladder or recipes: two ideas of maturity
There is a deep disagreement about the word "maturity", and it changes the advice.

**The ladder.** In the same book, architecture matures in stages, and companies cannot skip any. The authors tell of some that tried to go from the first to the third or the fourth: the changes exceeded the organisation's capacity to absorb them, and projects were halted or scaled back [@ross2006, p. 81-82]. The advice that follows is: find your rung and climb one.

**The recipes.** Rogier van de Wetering and colleagues analysed 299 answers from technology directors and managers with a method that looks for **combinations** of conditions, instead of the average effect of each. They found seven different combinations associated with high innovation, and none was the taller version of the others [@vandewetering2021, p. 17]. The advice that follows is: there is more than one way to arrive, and yours depends on what you already have.

Both sides have similar weaknesses. The ladder was born in large companies, and "you cannot skip" came from cases of failure chosen by people who already had the ladder in mind. The recipes came from a questionnaire answered once, by one person in each organisation, about perceptions.

What is good in each fits in one sentence, which is this lesson's: **respect what the house can absorb, and do not assume there is a compulsory next rung.** Santa Flora without a forum is not "at level 1". It is without a problem that a forum would solve. What is known about measuring maturity, and why an average misleads, is in [aula:ajuste14].

## What research knows about houses like yours
Be honest about where the recommendations in this field come from. Nearly all of them come from large organisations.

The most cited study on architecture practices and benefits, by Ralph Foorthuis and colleagues, gathered 293 people in the Netherlands. The **smallest** size band in its table is "fewer than 2,000 employees", with 28% of the answers [@foorthuis2016, p. 11]. Santa Flora's four people are not there. What it found about each practice is in [aula:ea].

Those who looked the other way found almost nothing to measure. Maxime Bernaert and colleagues, in Belgium, report a field study of 27 small and medium-sized firms. Nearly all of them missed having an overview of the business, and **none** used enterprise architecture [@bernaert2015, p. 2]. Their response was to design a model that would fit, with four questions: why, who, how and what [@bernaert2015, p. 3].

In Brazil, Carlos Otávio Senff studied 14 micro and small clothes shops in Santa Catarina, in a thesis at the Catholic University of Paraná. The owners could describe their daily work, but no process was mapped, and the system served, in most cases, only the legal requirement [@senff2017, p. 175]. Keep that last part. **In a small house, the first architecture tends to be the one the tax office asked for.**

```svg alt="Three bars with the size of respondents' organisations: 28% under 2,000 people, 27% from 2,000 to 5,000 and 44% with 5,000 or more. Santa Flora, with 4, appears apart" legenda="Data from the Dutch survey of 293 people; 2% did not say. The pink dot is a house like yours."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">who answered, by size of organisation</text><text x="20" y="56" font-size="15" fill="#6aaeff" text-anchor="start">under 2,000 people</text><rect x="20" y="62" width="168" height="22" rx="5" fill="#6aaeff"/><text x="196" y="79" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">28%</text><text x="20" y="108" font-size="15" fill="#34d399" text-anchor="start">2,000 to 5,000</text><rect x="20" y="114" width="162" height="22" rx="5" fill="#34d399"/><text x="190" y="131" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">27%</text><text x="20" y="160" font-size="15" fill="#facc15" text-anchor="start">5,000 or more</text><rect x="20" y="166" width="264" height="22" rx="5" fill="#facc15"/><text x="292" y="183" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">44%</text><path d="M20 206H380" stroke="#334155" stroke-width="2"/><circle cx="30" cy="230" r="6" fill="#f472b6"/><text x="46" y="235" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">Santa Flora: 4 people, outside the survey</text></svg>
```

# imagine
## The bag teaches size and hides who carries it
**Where it is right.** The trip chooses the luggage, and the park chooses the kit. These are two different authorities, and the second does not negotiate. Whoever packs first and asks about the rules later repacks at the gate.

**Where it misleads.** In a bag, each item has value on its own: the coat keeps you warm with or without the umbrella. Working practices are not like that. A forum with no records is an umbrella with no handle. The part that watches the case unfold shows an item that looks useless alone and makes the set better.

**What it hides.** The story does not say who carries. Those who choose the bag and those who take it up the mountain tend to be different people. And it does not mention a third way out, which guides know well: leaving the heavy equipment in the association's hut, and not in each person's backpack.

# preveja
## We predict that small organisations already meet the basics
When someone says "that is for banks; here we do the essentials", it is worth asking which essentials exist. Brazil measures it, and with a good sample. Cetic.br, which studies the use of technology in the country, publishes the tables.

```svg alt="Bars by size of town. Technology team: 33%, 58%, 90% and 96%. Data officer appointed: 24%, 28%, 48% and 64%" legenda="Data from the 2025 government survey. Both bars grow with the town, and the top one grows first. The table shows this and does not say why."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">town councils, by population</text><rect x="20" y="40" width="14" height="14" fill="#6aaeff"/><text x="40" y="53" font-size="15" fill="#6aaeff" text-anchor="start">technology team</text><rect x="200" y="40" width="14" height="14" fill="#facc15"/><text x="220" y="53" font-size="15" fill="#facc15" text-anchor="start">data officer</text><text x="20" y="93" font-size="15" fill="#e6edf3" text-anchor="start">up to 10k</text><rect x="145" y="70" width="68" height="16" rx="4" fill="#6aaeff"/><text x="218.64999999999998" y="84" font-size="15" fill="#6aaeff" text-anchor="start">33%</text><rect x="145" y="89" width="49" height="16" rx="4" fill="#facc15"/><text x="200.2" y="103" font-size="15" fill="#facc15" text-anchor="start">24%</text><text x="20" y="139" font-size="15" fill="#e6edf3" text-anchor="start">10k to 100k</text><rect x="145" y="116" width="119" height="16" rx="4" fill="#6aaeff"/><text x="269.9" y="130" font-size="15" fill="#6aaeff" text-anchor="start">58%</text><rect x="145" y="135" width="57" height="16" rx="4" fill="#facc15"/><text x="208.39999999999998" y="149" font-size="15" fill="#facc15" text-anchor="start">28%</text><text x="20" y="185" font-size="15" fill="#e6edf3" text-anchor="start">100k to 500k</text><rect x="145" y="162" width="184" height="16" rx="4" fill="#6aaeff"/><text x="335.5" y="176" font-size="15" fill="#6aaeff" text-anchor="start">90%</text><rect x="145" y="181" width="98" height="16" rx="4" fill="#facc15"/><text x="249.39999999999998" y="195" font-size="15" fill="#facc15" text-anchor="start">48%</text><text x="20" y="231" font-size="15" fill="#e6edf3" text-anchor="start">over 500k</text><rect x="145" y="208" width="197" height="16" rx="4" fill="#6aaeff"/><text x="347.79999999999995" y="222" font-size="15" fill="#6aaeff" text-anchor="start">96%</text><rect x="145" y="227" width="131" height="16" rx="4" fill="#facc15"/><text x="282.2" y="241" font-size="15" fill="#facc15" text-anchor="start">64%</text></svg>
```

In towns of up to 10,000 people, one council in three has a technology team [@ticgovb1]. One in four has appointed the person in charge of personal data [@ticgovg3]. In those of more than 500,000, the figures are 96% and 64%.

In health establishments, the picture is the same. Among those with no inpatients, where Santa Flora would sit, 19% have a technology team, and 38% have a document that defines an information security policy. In those with more than fifty beds, 83% and 72% [@ticsaudea6; @ticsaudea8].

Two wrong readings are tempting. The first is "nobody complies, so there is no need". The law has no such article. The second is "they lack awareness". Look again: with no technology team in two thirds of small towns, the question "who will maintain it?" comes before "who will become aware?". A repository of 25 hours a month has nowhere to land.

::: limite What these tables do not say
They are answers from someone at the council or the establishment, and not inspections. "Has a security policy" may be a living document or a file from 2019. And the tables show two things that move together, size and protection, without proving that one causes the other: larger towns also collect more revenue and are inspected more. Use the numbers to know that you are not alone, and not to know whether you are up to date. Only your list of obligations can answer that.
:::

## We predict that the law is one and the same for everybody
It is one, and it varies within itself. Here are three examples in which intuition fails.

**The Digital Government Act does not bind Olho Claro.** Not yet. It applies to states and municipalities **provided that** they adopt its commands by an act of their own [@lei14129, art. 2, III]. Whoever copies another council's digital plan may be copying a duty that their own never took on. The opposite happens too: a decree signed three years ago, at a ceremony, created obligations that nobody on the team knows about. Look for the decree.

**The Public Procurement Act gives small towns time, and it is running out.** Municipalities of up to 20,000 people were given six years, counted from publication, to meet some requirements, such as electronic tendering and publication on an official website [@lei14133, art. 176]. The act dates from 1 April 2021. Today, 30 December 2026, three months are left.

**The light version of data protection does not serve a town council.** The data authority's resolution for small-scale processors covers natural persons, small firms, start-ups and legal entities **governed by private law** [@anpd2, art. 2, I]. A municipality is governed by public law. A town of six thousand people processes less data than a chain of clinics, and only the chain may ask for the simplified treatment. And the general law asks public bodies to appoint a data protection officer [@lgpd, art. 23, III].

The pattern in the three cases is the same: **"small" means something different in each rule.** Number of inhabitants in one, revenue in another, size relative to the country's economy in the third.

## We predict that making it compulsory settles the matter
Finland tried it. It introduced enterprise architecture in government in 2006 and, since 2011, has obliged public organisations by law to use it [@nurmi2019, p. 3]. It is the nearest one gets to testing "what if everyone did it?".

Jarkko Nurmi, Katja Penttinen and Ville Seppänen listened to 26 professionals. The account that matters most here speaks of motivation. With the method in the law, part of the work came to be done to comply with the rule. Everything was modelled in the same way, and much of what was modelled did not matter to the whole [@nurmi2019, p. 9]. The sentence people repeated was Yolanda's: do not start without answering a few "whys".

The duty had at least one merit, according to the interviewees: public administration came to be thought of as a whole [@nurmi2019, p. 8]. The story of how slowly adoption went is in [aula:togaf] and [aula:prelim]. In 2019 came another law, and what it asks for is the best lesson on dose that we found. It is in the part that reads the rules from the inside.

## We predict that the famous name brings the result
Barry Staw and Lisa Epstein compared companies associated with fashionable management techniques with the rest. Economic performance was **no** better. But they were more admired, seen as more innovative and better managed, and paid their chief executives more [@staw2000].

Read that with Augusto in mind, and with generosity. He is not vain for bringing the bank's list. The market rewards those who bring one. The finding explains why "we had a forum" improves a CV even when it does not improve the clinic. These were American companies, large ones, from the 1990s, and the technique was a different one. The incentive has probably survived.

# rodar
## The practice that solves nothing on its own
The rule of the three organisations says: a practice goes in only if it solves a written problem. By that rule, Olho Claro kept the map and the forum, 18 of its 20 hours. Decision records stayed out, because nobody at the council wrote "we forget decisions".

Three months later, the forum decides the same thing for the second time. Nobody had written the problem down because it **did not exist before the forum**.

Give points to what each set solves. The points are invented, agreed between the two departments: teams that collide are worth 8, the dispute over the budget is worth 6.

| Set | Hours | Points | Why |
|---|---|---|---|
| Records | 3 | 0 | Nobody has the problem they solve |
| Map | 8 | 6 | Settles the budget |
| Forum | 10 | 5 | It decides, and some decisions come back |
| Map and forum | 18 | 11 | The choice in the short part |
| Forum and records | 13 | 8 | It decides, and the decision stays |
| Map, forum and records | 21 | 14 | The best, and one hour over |

```svg alt="Chart of hours and points. Records: 3 hours and 0 points. Map: 8 and 6. Forum: 10 and 5. Forum and records: 13 and 8. Map and forum: 18 and 11. All three, with smaller records: 20 hours and 14 points, at the limit" legenda="Records start on the floor and appear at the highest point. The dashed line is the 20 hours; all three fit once records take 2 hours."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">points</text><path d="M52 34V206H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M332 34V206" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="336" y="192" font-size="15" fill="#fb8b8b" text-anchor="start">limit</text><text x="42" y="211.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="42" y="153.5" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><text x="42" y="96.0" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="42" y="50.0" font-size="15" fill="#a9b7c6" text-anchor="end">14</text><text x="52" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="122" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="192" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="262" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">15</text><text x="332" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="210" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">hours a month</text><circle cx="94" cy="206" r="8" fill="#a9b7c6"/><text x="94" y="194.0" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">records</text><circle cx="164" cy="137" r="8" fill="#6aaeff"/><text x="164" y="123.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">map</text><circle cx="192" cy="148" r="8" fill="#f472b6"/><text x="204" y="153.5" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">forum</text><circle cx="234" cy="114" r="8" fill="#c084fc"/><text x="224" y="101.0" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">forum, records</text><circle cx="304" cy="80" r="8" fill="#facc15"/><text x="292" y="84.5" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">map, forum</text><circle cx="332" cy="45" r="8" fill="#34d399"/><text x="320" y="43.0" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">all three</text></svg>
```

Records are worth zero alone and **three** beside the forum. In economics this is called **complementarity**: one practice raises the value of the other. Paul Milgrom and John Roberts gave the phenomenon a general theory and used it to explain why modern manufacturing changed several things at the same time, instead of one by one [@milgrom1995].

::: teorema Judging one by one can exclude a practice from the best set
There are practices and values for which a practice worth zero alone belongs to the only set of highest value.
:::

::: demonstracao
Take the forum $F$ and the records $R$, with $v(\varnothing)=0$, $v(R)=0$, $v(F)=5$ and $v(F,R)=8$. The highest value is 8, and only the set $\{F,R\}$ reaches it. It contains $R$, and $v(R)=0$. Whoever discards everything worth zero alone never gets to it.
:::

This corrects the rule of the first pass, without bringing it down. The full version is: a practice goes in if it solves a written problem, **or if it holds up another that does**. The second way in needs proof: say which practice it holds up and what happens without it. Without that brake, everything gets in. "The repository supports the forum" was the argument for the list of eleven items.

## What the next hour is worth
One hour was missing for the best set. Janaína, who coordinates technology at Olho Claro with two other people, does not ask for more time. She asks what, in the records, costs three hours.

It was three hours to record **every** decision. The forum's own are four a month. Four half-hour notes are two hours. The set now costs $8 + 10 + 2 = 20$, and fits.

That hour was worth three points, and the two hours left over in the old plan were worth zero. It is a lesson about time budgets: **the value of the next hour depends on what it completes**, and not on the average of what the others yielded. Before you ask for hours or give them back, ask what is missing to close a set.

::: limite The points are not a measurement
Nobody measures "8 points of collision". The numbers serve to oblige the two departments to say which pain is greater and what they expect of each practice. If the order changes when you swap 6 for 7, the table has decided nothing: go back to the conversation. Here, the set of three remains the best as long as the map is worth something and the records add something to the forum. The difference that decides is that of the forum with and without records, 8 against 5. That is the one worth discussing, and not the map's 6.
:::

## From how many disagreements does a forum pay for itself?
The bank's forum cost 18 hours per decision at Santa Flora. The opposite question is missing: at what volume would it be worth it?

With no forum, each disagreement costs something too. Somebody rings, somebody goes to the director, three people meet on the spur of the moment. Suppose 4.5 person-hours per case. If the forum spends $F$ hours a month and settles the cases there, it pays for itself when the number of disagreements $n$ passes

$$ n^{*} = \frac{F}{4.5} $$

| Format | Person-hours a month | Disagreements a month for it to pay |
|---|---|---|
| The bank's: 12 people, 3 hours | 36 | 8 |
| Olho Claro's, 10 hours | 10 | 3 |
| Santa Flora's small one: 4 people, half an hour twice | 4 | 1 |

Santa Flora has 2 decisions a month. The bank's format loses badly, and the small one wins. **What was wrong was the size, and not the idea of meeting.** It is the kind of conclusion that vanishes when the discussion is "a forum, yes or no?".

The sum leaves out decisions that call for a room for reasons other than hours, such as listening to those who will lose. And it leaves out the wait, which comes next.

## Small does not mean rare
There is a common idea: small house, quarterly forum. It swaps size for frequency, and the two behave differently.

Meeting costs, and so does waiting. Let $c$ be the person-hours per meeting, $n$ the decisions a month and $d$ the hours lost per month on each stalled decision. With evenly spaced meetings, a decision waits half an interval on average. The number of meetings a month that minimises the total is $f^{*}=\sqrt{nd/(2c)}$, by the same sum proved in [aula:rituais]. With $d = 6$ hours, an invented number:

| | Decisions a month | Hours per meeting | Meetings a month | Total cost a month |
|---|---|---|---|---|
| Bank | 30 | 36 | 1.6 | 114 hours |
| Santa Flora, with the bank's format | 2 | 36 | 0.4 | 29 hours |
| Santa Flora, with the small format | 2 | 2 | 1.7 | 7 hours |

The clinics with the right format meet **as often as the bank**, with a room eighteen times cheaper. Those who keep the big format and only space out the meetings pay four times more and go two and a half months between one meeting and the next. Shrink the meeting before you spread out the dates.

## Design also reduces the dose
Santa Flora is going to open its fifth clinic. Augusto works it out: five is 25% more than four, so coordination grows by 25%. It does not.

If each clinic exchanges the register directly with every other, what counts is the pairs: $n(n-1)/2$. With four clinics, there are 6. With five, 10. Coordination grew by 67%.

There are two answers. One is to increase the dose: more meetings, more records, to cope with the ten pairs. The other is to change the design: a shared register that all of them read. Then there are five links, one per clinic, and each new clinic adds **one**.

| Clinics | Direct exchanges | Shared register |
|---|---|---|
| 4 | 6 | 4 |
| 5 | 10 | 5 |
| 8 | 28 | 8 |

The shared register is not free. Someone becomes responsible for it, and a failure there stops everyone. But the comparison shows a trade-off that lists of practices hide: **part of governance exists to make up for a design.** Before you create a second forum, ask whether one link fewer would make it unnecessary.

## The order of arrival has a cost too
Olho Claro's set has three practices, and the team can start only one every two months. Which should come first? Add up the points for each month until the set is complete.

| Order | Months 1 and 2 | Months 3 and 4 | Total before the set is complete |
|---|---|---|---|
| Map, forum, records | 6 | 11 | 34 |
| Forum, map, records | 5 | 11 | 32 |
| Forum, records, map | 5 | 8 | 26 |
| Map, records, forum | 6 | 6 | 24 |

By points, the map comes first and the records last. That is what the council did, with no sum. And that is how the head of a school spent two months using the wrong address.

The table does not see that damage, because it does not show up as lost points. It shows up as trust. **A decision that nobody heard about teaches people that the forum does not count.** So when two practices form a pair, this lesson recommends accepting the lower total and starting both together, at the smallest size: a half-hour forum, a four-line note. The map waits.

## Eighteen weeks in Olho Claro
**Week 1.** Janaína takes to the departments the sheet of problems, and not the list of practices. Two lines: the same family registered twice, with different addresses, and the end-of-year argument over the budget.

**Week 2.** The town's legal counsel checks the obligations. She finds a 2023 decree that adopted part of the Digital Government Act. Nobody in the room remembered it.

**Week 3.** The map comes out on one page, with nine boxes. A whole afternoon is spent on whether "school transport" belongs to Education or to Public Works. It is the most useful conversation of the quarter.

**Week 6.** First forum. One decision: the valid address is the health centre's, because the health visitor goes to the house.

**Week 14.** The head of a school, who was not at the forum, goes on using hers. The records did not exist yet, and she had no way of knowing. The matter returns to the forum and is decided again.

**Week 18.** The two-hour records come in. The first note has four lines: what was decided, who loses by it, whom to tell and when to review.

::: experimento Look for the practice that holds up another
List the architecture practices in your organisation that "did not catch on". Beside each, write what it assumes to exist: someone to record, a budget date, an owner for the data. Mark those that failed for lack of a partner. Then do the reverse with those that work: which would fall if you took another away? Set aside an afternoon: it shows whether your problem lies in a practice or in a set.
:::

# linhas
## Each organisation's floor: what the rules have already decided
Before choosing, each organisation checks what it does not choose. The short part tells you to write questions for the legal team. Here are the rules from the inside, so that the question comes out well. This is a lesson's reading, made on 30 December 2026, and not legal advice.

| | What is decided | What is left to you |
|---|---|---|
| **Santa Flora** | Patient records kept for at least 20 years after the last entry [@lei13787, art. 6]. Security and legal basis for health data [@lgpd, art. 11] | Where to keep them, how to prove it, who has access |
| **Olho Claro** | A data protection officer appointed [@lgpd, art. 23, III]. The procurement deadlines [@lei14133, art. 176]. What the local decree adopted [@lei14129, art. 2] | Whether there is a forum, who chairs it, which map to use |
| **Jequitibá** | Risk management, in the form set for its segment [@cmn4557, art. 3]. Cyber security policy [@cmn4893, art. 2] | Doing it in-house or in the co-operative system |

Two practical consequences come out of the first row.

**Twenty years is an architecture decision.** No system at Santa Flora will last that long. The term does not ask for a product. It asks that patient records be able to **leave** the current system, whole and legible, several times. One line in the decision records should say how.

**ANPD's light version depends on a two-part test.** The clinics lose the simplified treatment if they do high-risk processing. And high risk requires one **general** criterion and one **specific** one, the two together [@anpd2, art. 4]. The specific one is already met: health data is sensitive data. That leaves the general one: large scale, or the possibility of significantly affecting people's rights. The question for the legal team has shrunk from "are we small?" to "is what our clinics process large scale, and could a leak here cause discrimination?". Whoever asks the second question probably suspects the answer already.

## Line 4 of the list: evidence has a reader, a question and a deadline
The repository with evidence is the most expensive of the four practices, 25 hours a month. It is nearly always expensive because nobody said whom it is for.

Compare two instructions. "Keep the evidence of access control" produces folders. "In April, the audit will choose ten people who left and ask on what day they lost access" produces a list with ten possible rows. The second has a **reader** (the audit), a **question** (on what day) and a **deadline** (April).

| With no reader defined | With a reader defined |
|---|---|
| Screenshots of all access rights, every month | Date of leaving and date of blocking, per person |
| 14 folders a year | One spreadsheet, checked in the week of each departure |
| Nobody knows whether something is missing | The blank row shows up |

If the question has not come yet, go and get it: "what did you look at last year?". Auditors usually answer. Evidence that answers nobody is not evidence. It is an archive, with the cost of upkeep and the risk of a leak.

This holds for Olho Claro too, with another reader. A resident who asks for public information is a reader, with a question and a legal deadline. A map that says which department holds which data saves a week for whoever has to answer.

## Three places where a practice can live
The table of hours assumes that everything is done at home. There are three addresses.

```svg alt="Three bands. At home: map, records and budget, with those who know the organisation. In the partnership: reading rules and keeping evidence, the same for all. In the rule: 20-year storage, not up for a vote" legenda="Read each band as an address. The dot moving down is work passing from home to the partnership."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="16" y="14" width="368" height="62" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M36 48l18 -16l18 16v16h-36z" fill="#34d399"/><text x="90" y="40" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">at home</text><text x="372" y="40" font-size="15" fill="#e6edf3" text-anchor="end">map, records, budget</text><text x="90" y="63" font-size="15" fill="#a9b7c6" text-anchor="start">those who know the house</text><rect x="16" y="88" width="368" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="44" cy="110" r="8" fill="#6aaeff"/><circle cx="64" cy="110" r="8" fill="#6aaeff"/><circle cx="54" cy="128" r="8" fill="#6aaeff"/><text x="90" y="114" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">in partnership</text><text x="372" y="114" font-size="15" fill="#e6edf3" text-anchor="end">rules, evidence</text><text x="90" y="137" font-size="15" fill="#a9b7c6" text-anchor="start">what is the same for all</text><rect x="16" y="162" width="368" height="62" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><rect x="38" y="175" width="32" height="38" rx="3" fill="#fb8b8b"/><path d="M45 186h18M45 195h18M45 204h11" stroke="#0f1419" stroke-width="3"/><text x="90" y="188" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">in the rule</text><text x="372" y="188" font-size="15" fill="#e6edf3" text-anchor="end">20-year storage</text><text x="90" y="211" font-size="15" fill="#a9b7c6" text-anchor="start">not up for a vote</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.6s" repeatCount="indefinite" path="M24 74V92"/></circle><text x="200" y="252" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">the hour can leave home; the duty cannot</text></svg>
```

**At home.** For what depends on knowing the organisation: the map, the records, the conversation about the budget. Nobody from outside knows whether school transport is Education or Public Works.

**In the partnership.** For what is the same everywhere: reading the rule, writing the model policy, running the system, keeping evidence in one format. Banking rules allow this in so many words. A co-operative system may have a single cyber security policy [@cmn4893, art. 2, § 2] and a centralised risk structure [@cmn4557, art. 4]. The act on credit co-operatives describes the central bodies precisely as the place to organise, on a larger scale, services of interest to their members [@lc130, art. 14]. How to formalise that choice, and how to divide fixed work from your own, is in [aula:ajuste15].

**In the rule.** What the rule has already decided needs no meeting. It needs one line in the records, with the article and the date it was read.

Jequitibá spends 28 of its 40 hours, and 25 of them are on evidence. If the central body keeps the evidence, time is freed. But the text is clear about what is **not** transferred: centralising does not release each co-operative's management from responsibility for risk management [@cmn4557, art. 4, § 5]. The hour leaves home. The responsibility stays.

## A real partnership, and the sum that defends it
Town councils have no central body, but they have consortia. The best-known Brazilian case in this field is CIGA, in Santa Catarina. It began with 13 municipalities and, in the article that describes it, already gathered 294 [@albino2017, p. 121]. Among other services, it offers a shared electronic official gazette.

The article gives the estimated savings:

| Year | Acts published | Estimated conventional cost | Cost through the consortium |
|---|---|---|---|
| 2014 | 200,515 | R\$ 40.1 million | R\$ 0.7 million |
| 2015 | 233,508 | R\$ 46.7 million | R\$ 1.0 million |

The figures come from the consortium's own activity reports [@albino2017, p. 130]. Now do what one should do with any announced saving: divide. R\$ 40.1 million over 200,515 acts gives R\$ 200. R\$ 46.7 million over 233,508 gives R\$ 200 again.

**The whole saving rests on a single assumed price, R\$ 200 per act.** If the real price in a newspaper were R\$ 50, the 2014 saving would fall from R\$ 39.4 million to about R\$ 9.3 million. It would still be large. And there is a second question: without the cheap gazette, would the council publish the same acts, or fewer? If fewer, part of the "saving" is in fact transparency that did not exist. It is a better gain, under another name.

One more precaution with the source: the article's first author was the consortium's executive director [@albino2017]. That does not invalidate the account. It explains why the difficulties take up few lines: tenders that attract little interest and an assembly that is hard to gather [@albino2017, p. 130].

Another study, presented in 2024, asked the member entities what they thought. Satisfaction was "excellent" or "good" for all who answered. And **participation** was low for 55.6% of them [@oliveira2024, p. 9-10]. The text speaks of 30 entities. But "1 respondent" stands for what is missing after 55.6% and 33.3%, and that is the arithmetic of nine answers, and not of thirty. The deduction is ours. Read the result as the opinion of a few, probably among the most engaged.

Even so, it points to the risk of the outside address. **Those who share the work tend to share the decision too, and to stop turning up.** An international review of cooperation between municipalities reaches similar advice by another route: the saving is not guaranteed, and depends on the cost structure of the service, on local government and on how the cooperation is governed [@bel2014].

## The law that swapped the method for a list
Back to Finland. The 2019 act on information management in the public sector obliges each entity to maintain an **information management model**. And instead of naming a method, it says what the model has to contain [@finlandia2019, section 5]:

1. the **processes**: name, person responsible, purpose and link to the others;
2. the **sets of data**: name, person responsible, use, categories, to whom they are disclosed and for how long they are kept;
3. the **destination**: archiving or destruction;
4. the **systems**: name, person responsible, purpose, links to other systems;
5. the **security measures**.

These are nouns, and not phases. A town council can comply in a spreadsheet. And there is a second requirement, which is the cleverest: before an important change or a new system, the entity has to **assess what changes** in the model [@finlandia2019, section 5]. The model is opened because someone is about to decide, and not because the year has turned.

We do not know whether the second law works better than the first. We did not find, in this search, a study that compares them. What can be compared is the text. The first imposed a discipline. The second imposes five questions to answer.

::: exemplo Olho Claro's page, inspired by the five questions
**Process:** enrolment in municipal schools. Responsible: Education. Depends on the family register.

**Data:** the family's address. Responsible: Health. Who sees it: Education, Social Services. Kept: for as long as there is a link; term to be confirmed with the legal counsel.

**Destination:** paper form sent to the municipal archive at the end of the year.

**System:** health centre records. Link: sends the address to enrolment, every night.

**Security:** access by person, and not by department. Missing: removing the access of those who left.

**Before changing any line:** who else uses this?
:::

One process, one page. Nine pages for the whole map. Compare that with the repository of 25 hours a month.

## Four requests for a dose that come in by the wrong door
Not every practice comes in because someone chose it. These four ways in are the commonest, and each calls for its own answer.

**The tool that comes with the method.** Santa Flora buys a management system, and the supplier throws in a catalogue module with forty fields. The gift costs the hours of filling it in. Answer: "we want the module switched off; if in six months there is a problem it solves, we will talk again".

**The client's questionnaire.** A health insurer asks the clinics whether there is an "architecture committee". The temptation is to create one in order to tick "yes". Read the question again: it wants to know who decides and whether evidence is kept. Answer that, in full, and attach the latest note from the records. If the insurer requires the committee by name, it is a contractual obligation, and comes in through the column of rules.

**The consultants' report.** It brings a well-made diagnosis and fifteen recommendations, in the same type and with the same weight. Ask for the order: "if we can do only two, which, and what happens to the other thirteen without them?". The authors usually know the answer, and are seldom asked.

**The fright.** A neighbouring town suffered an attack, and on Monday everyone wants the repository with evidence. Fear is a good reason to look, and a bad reason to choose. Write the problem as if it were yours: "if our files were held to ransom today, what would stop first?". The answer will probably be a tested backup, and not a repository.

## How much the house can absorb
There is a limit that appears in no rule and in no table of hours: how much novelty the team can turn into habit. Ross and colleagues use the image of a plant manager after a large rollout: the feeling of having turned out the lights and gone on working [@ross2006, p. 82].

We know of no ready-made measure for this. The lesson proposes a rule of thumb, to test in your own house: **start the second practice only when the first has survived an absence.** If decision records stopped during the holidays of the person who wrote them, the house has not absorbed them yet. They belong to one person.

A Brazilian case shows the other side. Claudiomiro Rodrigues studied an agricultural co-operative in Paraná and placed it, on Ross's scale, moving into the third stage: nearly all investment in shared systems and only 2% in local applications [@rodrigues2018, p. 118]. The people interviewed pointed to a problem of data integration. The cause was not in the system, they said, but in using all of it [@rodrigues2018, p. 119]. The technology had climbed the rung. Habit was coming along behind.

## Lines 5, 6 and 7, read again
The three organisations of the short part now have a second version.

| | Choice in the short part | After this part |
|---|---|---|
| Clinics, 12 hours | Records and map, 11 | The same, with a line on how patient records leave the system |
| Council, 20 hours | Map and forum, 18 | Map, forum and 2-hour records, 20 |
| Co-operative, 40 hours | Records and evidence, 28 | Records at home; evidence with the central body, if the contract says who answers |

None of them went up a level. One added a line, another closed a set, the third changed an address.

# quebre
## The quarrel over the chair at the head
Olho Claro's forum worked for four months. Now it needs someone to chair it, and the council has stopped talking about architecture.

**Zuleide**, from Health, wants the chair. Her argument: "the good register is ours; the health visitor knocks on the door". That is true. **Raimundo**, from Education, wants it too: "we have three times as many families, and federal money counts pupils". That is also true. Each tells Janaína, separately, that they strongly support the forum, **provided that**.

What is at stake is smaller than it looks and larger than is said. The chair chooses the order of the agenda. In a one-hour meeting with four subjects, the fourth does not happen. Whoever chooses the fourth decides without voting.

Janaína has a coordinator's post and a team of two. Both departments pay part of her budget. The mayor's chief of staff, Neusa, asks for a solution "without noise" by Friday.

Read the three ways out as someone who will live with them.

**Janaína chairs.** She is neutral, understands the subject and already does the work. It holds while the subjects are technical. At the first decision that takes money from someone, the department that loses will say, rightly, that a coordinator cannot decide that. The forum dies there, and she is left with the blame.

**Rotation.** It changes every three months. It looks fair, and it settles Friday. The price comes slowly: nobody looks after what takes longer than a quarter, and each pushes the difficult subject into the other's turn.

**Separate the chair from the agenda.** Neusa chairs, because she has authority over both. The **order** of the agenda follows a written rule: first what has a legal deadline, then what affects the most people, then the order of arrival. Janaína looks after the records and may say "this is not ready to be decided", with the reason. Both heads of department lose something and know what it is.

Janaína takes the third. Beforehand, she talks to each one alone. To Zuleide she offers what she most wanted and had not said: that Health's address officially be the valid one. To Raimundo, that the pupil count be the first use made of it. Neither receives false praise. Both receive the same sentence: "I spoke to the other department, and this is what I offered".

The cost is there. Neusa has little time, and the forum now fits her diary, and not the need. Two meetings are cancelled by June. And Janaína gave up a place that would have made her visible. She knows it. She writes in the records who proposed the agenda rule, and signs.

::: exercicio The sentence for Raimundo
Raimundo writes: "I gather that Zuleide won". Reply in up to five sentences, without denying that he lost something. **Marking, from 0 to 5:** says what he lost (1); says what he gained, with a fact (1); speaks ill neither of Zuleide nor of him (1); states the rule that applies to both (1); invites him to something with a date (1).
:::

::: solucao One possible reply
"Health's address is now the valid one, and I know Education preferred the opposite. In exchange, the pupil count will come from that same register from March, which avoids February's manual correction. The agenda follows a written order, the same for both departments, and the rule is attached. If it harms Education in some case, that goes in as the first item of the forum on the 12th. Could you send me an example by the 8th?" The reply fails if it says "nobody won". Somebody won a part, and he noticed.
:::

**One step up.** Neusa may think the problem was vanity. Look at the structure she directs: two departments compete for money with different numbers about the same families, and the only meeting place was created by a coordinator. As long as the budget rewards whoever counts more people, each department will have a reason to keep its own register. The forum treats the symptom. The question that belongs to the chief of staff, and to her alone, is: "which budget decision do we take with the number each department counts about itself?".

## The practice has to survive the election
Olho Claro has a risk that Santa Flora does not have: in 2029, everyone may change.

Mitra Akhtari, Diana Moreira and Laura Trucco studied Brazilian municipalities where the election was narrowly decided. Where a new party came in, staff were replaced in several areas, in management posts and outside them. In municipal schools, test scores were 0.05 to 0.08 standard deviations lower. In schools that do not depend on the council, nothing changed [@akhtari2022]. The study looked at education. Taking the conclusion to architecture is this lesson's inference, and one of the most plausible: knowledge that lives in people leaves with them.

What gets through a change of administration?

| Gets through badly | Gets through better |
|---|---|
| A forum that exists because Neusa wants it | A forum set up in a short decree, with a purpose and a term |
| A map on Janaína's computer | One page in the public archive, with a date |
| "Everyone knows the address is Health's" | A numbered decision, with the reason |
| A contract in one person's name | A service in the consortium, with the town as a party |

There is an ethical limit to this conversation. Tying everything down in rules so that the next government cannot change it is as bad as leaving everything loose. Whoever wins the election has the right to choose something else. The duty of those leaving is to make what exists **legible**, and not irreversible.

## What to do with whoever brought the list of eleven items
Augusto crossed out nine items. The short part tells it as a happy ending. From his side, it went like this: first week, first proposal, corrected by the director in front of two colleagues.

Yolanda was right about the forum. And her question, "which disagreement would it settle this month?", in public, to someone newly arrived, has two effects. It settles the matter and it teaches everyone what happens to people who propose.

An alternative costs five minutes. Before the meeting: "your list has things I have never seen work here, and I want you to find out which. Bring two, with the problem each one solves". The proposal becomes his, and so does the cut.

On Augusto's side, there is a piece of work nobody did for him: swapping "at the bank it was like this" for "at the bank this solved **such a** problem; do you have that problem?". The first sentence compares houses. The second offers experience. And the list of nine crossed-out items deserves to be kept, with the signal that would bring each one back. The forum came back within six months.

## When the central body sends the whole package
Jequitibá receives a notice from its central body: from July, all members adopt eleven architecture practices. The annex has ninety pages. Dalva, who looks after technology at the co-operative, has forty hours a month and a team that already works overtime.

On the central body's side, there are reasons. It answers for dozens of members, and the last inspection found each with its own format. A common standard is how it gets some sleep. On Jequitibá's side too: the package was designed for the largest member, and four of the eleven practices deal with a system it does not have.

Dalva can **comply on paper**, and in July there will be eleven documents and no habit. She can **refuse**, with excellent arguments, and become "the difficult member", which is costly at the next request. Or she can ask the question that separates authorities: "of these eleven, which does the regulator require, which are a condition of the system for representing us, and which are your recommendation?".

She sends the question in writing, with her own classification already filled in, so that the central body has only to correct it. The answer takes two weeks and brings a surprise. Three are required. Two are a condition of the system. Six were recommendations, and the notice did not say so.

Dalva adopts the five. Of the six she chooses one, which solves a problem of hers, and explains the others in a line each. The price: she will have to repeat this conversation every year, and the central body has come to expect her to review the next annex, without giving her hours for it. She asks for the hours. She gets half.

Whoever runs the central body may think it has gained a demanding member. It has gained a reader. If six recommendations went out sounding like orders and only one co-operative asked, what are the others complying with? The next notice should carry three columns, and not one number.

## Sharing also takes something away
After reading about consortia, the temptation is to send everything out. Three losses tend to show up late.

**The question disappears.** When the central body keeps the evidence, nobody at Jequitibá has to understand any more what it proves. On the day the supervisor asks, the answer "the central body looks after that" describes a permitted arrangement and a management that cannot explain its own risk.

**The different becomes the exception.** The shared model serves the average member. The co-operative that serves fishing families, with income that varies by season, will fill in fields that make no sense, or ask for an exemption every month.

**Leaving gets expensive.** Ask before you join: in what format do our data come back, in how many days, and who pays? A partnership that cannot answer this is not a partnership yet.

The brake fits in one line of the records, per shared service: **who, in this house, can explain this without ringing the central body?** If the answer is "nobody", the practice has not changed address. It has been abandoned with a good appearance.

## Removing a practice has four verbs
The map nobody has opened for six months should go. The short part says "without guilt". Public health has long studied how hard it is to **stop** doing something, and it helps here. Wynne Norton and David Chambers distinguish four actions: **remove**, **replace**, **reduce** the frequency or intensity, and **restrict** to whom or where it applies [@norton2020].

| Verb | In Santa Flora's map |
|---|---|
| Remove | The map ends, and the last page says since when |
| Replace | In its place, a list of three systems waiting for money |
| Reduce | Review every six months, in budget week |
| Restrict | A map of the register alone, where there is a dispute |

The discussion "does it go or not?" gets stuck because it offers a single verb. The same authors point to barriers anyone would recognise in an office: the fear of being blamed if something goes wrong later, and the discomfort of admitting that one was doing something of no value [@norton2020]. They write about clinics and treatments, and the passage to meetings is ours.

So write the removal as a **decision**, and not as neglect: who decided, what was expected to be lost, the date for looking again. Whoever signs the removal should be the person who created the practice or someone above. Otherwise, the newest person on the team will carry the blame for whatever goes missing.

## Those who maintain it were not at the meeting
Count the people in this lesson's scenes who **decide** on the practice: Yolanda, Augusto, Neusa, the heads of department. Now count who **maintains** it. At Santa Flora, they are "four people, who also support the clinics". They have no names in the story. That is deliberate, and it is a flaw you have seen before.

The sum of hours treats an hour in a quiet week as equal to an hour in vaccination week. Those who maintain things know the difference. Two questions before approving any dose: "what do you stop doing when you do this?" and "in which week of the month does this not fit?". If the answer to the first is "nothing, I do it after hours", the practice is being paid for by someone who did not sign.

## When not to use this lesson
- **The obligation is overdue.** Comply first and optimise later. The dose is not up for discussion past the deadline.
- **There is an incident under way.** The conversation about sets of practices can wait.
- **You only want a reason to cut.** If the decision is already taken, the points in the table will be adjusted until they agree. Say that it is a cut.
- **The organisation will merge or close within months.** What counts is a record of what exists, and nothing more.

# agora
## On Monday: an hour with your dose
You need a sheet of paper, the team's diary and someone who maintains the practices, not only someone who decides on them.

1. **List what already exists** (ten minutes). Forums, maps, records, spreadsheets of systems. Beside each, the person-hours a month. Ask those who maintain it, and not those who created it.
2. **Write down its last use** (ten minutes). One decision, with a date, that each practice changed.
3. **Mark the pairs** (ten minutes). Which of these would fall if another went? Which failed for want of a third?
4. **Check the floor** (ten minutes). Which rule, contract or decree has decided something here? If nobody knows, that is this week's question for the legal team.
5. **Give each one an address** (ten minutes). At home, in the partnership, in the rule, or out.
6. **Choose one change only** (ten minutes). With one of the four verbs, one person responsible and a date for looking again.

Do not do the seventh thing, which is to present a plan with every change.

## What should make you look at the dose again
A dose that is right today grows old. Instead of one general review a year, choose the events that set it off:

| What happened | What to review |
|---|---|
| A new unit started to use the same data | The design before the forum: how many links appeared? |
| The person who maintained a practice left | The address: did it belong to the house or to the person? |
| The administration, the board or the party changed | What is legible to those arriving |
| A rule was amended, or a deadline is near | The column of rules, with the article and the date it was read |
| The same decision was taken twice | The set: a partner is missing |
| Three months with no use at all | The verb: remove, replace, reduce or restrict |

Hang the table where the team records decisions. The signal has to find somebody. "We will review it when it makes sense" finds nobody. And agree that adding is quicker than removing: something missing shows up within the month, and something spare takes time to be recognised. The full rule for that asymmetry, with the example of the banks, is in [aula:tailoring].

## How to say "this practice, not now" without saying no to the person
Turning down a practice tends to be heard as turning down whoever brought it. A reply in four parts separates the two:

1. **What it solves well.** "The forum works when teams collide. I have seen it."
2. **The local fact.** "This half-year we had two disagreements, and both ended in a phone call."
3. **The signal for its return.** "If it goes above one a month, I want the forum, in the small format."
4. **The invitation.** "Will you follow that number and let me know?"

The fourth part turns whoever proposed into whoever watches the signal. Use it only if it is true. Asking someone to count a number nobody will look at is a second refusal, more polite and more cruel.

Practise aloud, in under a minute. The hard part is number 2. If you do not have the fact, you do not have a reason to refuse yet.

## Four numbers a board should ask for
Those in charge seldom ask about the dose. They ask whether "governance has been rolled out", and get a yes. Swap that for these:

| Number | What it is for | How it misleads |
|---|---|---|
| Person-hours per decision changed | Shows a ritual with no effect | Punishes the month in which nothing needed to change |
| Decisions taken again in the quarter | Shows whether the records do their job | Someone may stop counting |
| Obligations with an owner and the date last read | Shows rules that nobody rereads | A new date on an old reading |
| Practices that survived an absence | Shows what belongs to the house, and not to one person | Seen only after the holidays |

Ask for the trend, and not for a single mark. And ask what **left** the list this year. An organisation that only adds practices is not maturing. It is accumulating.

## Exercises
::: exercicio 1. Set, size or place?
Say which of the three parts of the dose is wrong. (a) The forum decides well, and three weeks later nobody knows what was decided. (b) Twelve people meet to approve one change a month. (c) Each of nine neighbouring councils maintains its own table of school codes. (d) The clinics discuss in a meeting how long to keep patient records.
:::

::: solucao
(a) Set: the forum's partner is missing. (b) Size. (c) Place: the same work in nine houses calls for a partnership. (d) Place too: the rule has already set the minimum of twenty years. What can be discussed is how to comply.
:::

::: exercicio 2. Rework the set
A co-operative has 24 hours. Practices: records (3 hours), map (8), forum (10), evidence (15, in partnership with the central body, and required by the audit). Values: map 4; forum alone 3; forum with records 6; records alone 1; evidence 9, but only if there are records, otherwise 5. Which is the best set? What would you do with the hours left over?
:::

::: solucao
By points, map, forum and records: 21 hours, $4 + 6 + 1 = 11$. Evidence and records come close behind: 18 hours, $9 + 1 = 10$. Evidence and map add up to 9, in 23 hours. The table prefers the first by one point, and even so the answer is the second. Evidence meets an obligation, and **an obligation does not compete for points**: it goes in first. With evidence and records, 6 hours are left, and no practice fits into them. Leave them free and say so. A free hour is the only kind that absorbs the unexpected.
:::

::: exercicio 3. The small forum
A chain has 3 disagreements a month. With no forum, each takes 5 person-hours. A forum of 5 people, one hour, twice a month, settles them all. Is it worth it? And if a third of the cases go on being settled outside it?
:::

::: solucao
The forum costs $5 \times 1 \times 2 = 10$ hours. Without it, $3 \times 5 = 15$. It is worth it by 5 hours. If one of the three cases is still settled outside, the total becomes $10 + 5 = 15$, and the gain disappears. Effectiveness matters more than cost: before you shrink the meeting, find out why one case escapes it.
:::

::: exercicio 4. An announced saving
A consortium announces that it saved R\$ 12 million by publishing 80,000 acts at R\$ 5, against a conventional cost. What conventional price was assumed? What would the saving be at half that price? What question do you ask next?
:::

::: solucao
The cost through the consortium is 80,000 times R\$ 5, or R\$ 400,000. The conventional cost is R\$ 12.4 million, and over 80,000 acts that gives R\$ 155 each. At R\$ 77.50, the conventional cost falls to R\$ 6.2 million, and the saving to R\$ 5.8 million. The questions: where did the R\$ 155 come from? Would the 80,000 acts have been published at that price?
:::

::: exercicio 5. The question for the legal team
Turn "do we have to comply with the LGPD?" into a question that somebody can answer in a day, for (a) a physiotherapy clinic of two people and (b) a council in a town of eight thousand.
:::

::: solucao
(a) "We process health data on about 400 people a year. Is that large scale, or could a leak significantly affect their rights, in the sense of article 4 of the resolution for small-scale processors? If so, which obligations apply to us again?" (b) "Who is the data protection officer appointed by the municipality, by which act, and was that act published? The resolution for small-scale processors does not cover us, does it?" Both say what has already been read and stop where the judgement belongs to someone qualified.
:::

::: exercicio 6. Write a removal
Santa Flora is going to stop making the map. Write the note for the records, in up to six lines, with one of the four verbs.
:::

::: solucao
"**Decision 14, 10 March.** The capability map now covers only the patient register (restrict). Reason: in six months it was opened once, for that. What we may lose: the comparison between areas in November's budget. If in October two areas compete for the same money, we redo the whole page in an afternoon. Who decided: Yolanda. Whom to tell: the three coordinators. Review on 10 September." Check that there is a verb, a reason with a fact, an expected loss, a signal for its return, a name and a date.
:::

## A qualifying question: nine towns and one repository
Nine neighbouring municipalities, all with fewer than 20,000 people, are discussing whether to create an architecture service together. You have received:

1. A spreadsheet: each town would spend 25 hours a month to maintain on its own a repository of systems and evidence. Two towns already maintain theirs.
2. A proposal: a shared service would cost 60 hours a month, plus 4 hours from each town to follow it.
3. The minutes of the first meeting: six towns came. The largest, with 19,000 people, wants to host and to chair.
4. An email from one town's legal counsel: "our municipality never adopted the Digital Government Act; why are we discussing its requirements?".
5. A leaflet: another consortium "saved 40 million".
6. The date: three months are left before the end of the term in article 176 of the Public Procurement Act, and four of the nine towns still publish only on paper.

**Write, in up to two pages:** what you recommend, by when, on what conditions; what each item supports; and what you reply to the largest town.

::: solucao Commentary and marking
**The sum.** Nine separate repositories would cost $9 \times 25 = 225$ hours. The shared service, $60 + 9 \times 4 = 96$. It looks like a saving of 129. But only two towns maintain the repository today: **current** spending is 50 hours. The shared service costs 46 hours **more** than is being spent. It does not save. It buys something that seven towns do not have. The honest question is whether they need it now.

**The urgency.** What falls due in three months is item 6. It does not ask for an architecture repository. It asks for publication on an official website and electronic tendering. The first thing to share is that, with a small scope and a deadline.

**The rule.** Item 4 is right, and is the most valuable contribution in the file. Find out, town by town, who adopted what. The shared service cannot create an obligation for those who do not have it.

**The leaflet.** Divide by the number of acts and look for the assumed price. Do not use it in the justification.

**The largest town.** Hosting and chairing are different things. Offer it the hosting, which is work, and a chair with an agenda rule and a fixed term, chosen by the nine. Say why in front of it. And go and fetch the three absent towns, one by one: they may have stayed away for lack of people, and not of interest.

**Marking, from 0 to 10.** Compares with current spending, and not with the hypothetical (2). Separates the legal urgency from the architecture project (2). Treats item 4 as a fact to be checked town by town (2). Separates hosting, chair and agenda (2). Says what would change the recommendation (1) and who maintains the service during the holidays (1).

**Defensible answers that disagree.** One can recommend the shared repository right away, if the text shows an audit or an agreement that asks for the evidence. One can also recommend that the two towns that already have a repository serve the others, without creating an entity. It is quicker and leaves seven towns dependent on two. Accept it, with the price written down.
:::

## A research project that fits in a semester
**Question.** In small organisations, do architecture practices that come in as a pair last longer than those that come in alone?

**Method.** A retrospective study of 40 organisations of up to 100 people. In each, two interviews, with someone who decided and someone who maintains. For each practice started in the last three years: start date, what else started in the two neighbouring months, the last time it changed a decision, and whether it still exists. Survival analysis, comparing pairs and singles.

**Data.** Expect two to four practices per organisation, about 120. That is little for many factors at once. Choose beforehand the two you will control for.

**Threats.** Those who start with a pair may be better organised, and organisation would explain the duration. Memory for dates fails: ask for the first minutes. And practices that died early are forgotten. Ask about them directly: "what did you try that did not take?".

**What would make it convincing.** A second study, in which half of the volunteer organisations start the pair and half start a single practice, drawn at random, with the second coming in six months later.

# lembrar
## What is firm, what is reasonable and what is this lesson's own
| Claim | Standing |
|---|---|
| Small municipalities and clinics have fewer technology teams and less formal protection | Firm: national surveys from 2025 [@ticgovb1; @ticgovg3; @ticsaudea6; @ticsaudea8] |
| What counts as "small" changes from rule to rule | Firm: it is in their text [@lei14133; @anpd2; @cmn4557] |
| Practices can be worth more together than added up | Solid theory [@milgrom1995]. In architecture for small houses, plausible and unmeasured |
| More than one combination works | One study, by questionnaire [@vandewetering2021] |
| Maturity stages cannot be skipped | Observation of cases in large companies [@ross2006]. Treated here as a hypothesis |
| A legal duty creates work done to satisfy the law | Account of 26 professionals in Finland [@nurmi2019] |
| A change of party in the town hall harms a municipal service | Firm for schools [@akhtari2022]. For architecture, inference |
| Dose, the three addresses, the test of absence | Built for this lesson |

Of the 27 works in this lesson, 4 were read only in the abstract: [@staw2000], [@milgrom1995], [@bel2014] and [@akhtari2022]. The others were read in part or in full.

## The debate: does a small house need enterprise architecture?
**Those who say no** have a good argument. With four people in one room, coordination happens in conversation. Giving that a name and a method turns common sense into a meeting. The 27 Belgian cases with no practice at all would be proof that one lives well without it.

**Those who say yes** read the same 27 cases differently: nearly all the firms **missed** having a view of the whole [@bernaert2015, p. 2]. And the conversation in the room does not settle what comes after somebody leaves, nor does it show the audit what was decided.

The lesson answers with a distinction. A small house needs the **questions** of enterprise architecture: who owns this data, what changes if this system goes, what have we already decided. It seldom needs the **forms** that large ones gave them. The Finnish act of 2019 is, for us, the best text in that direction, and we do not know whether it works.

## Open problems
**Where is the limit of the partnership?** How far can an organisation have things done outside and still understand its own risk? *Method:* compare co-operatives in the same system with different degrees of centralisation, by the quality of their answers to one supervision script. *Data:* hard to obtain; co-operative audit reports, with permission. *Threat:* those that centralise more may be those that already had fewer people.

**Did the Finnish act of 2019 change the work?** *Question:* is the required model opened before changes, or only on its anniversary? *Method:* a sample of municipalities, with the dates on which the model was edited beside the dates on which systems were bought. *Threat:* municipalities that publish the model may be the best ones.

**How can the dose be measured without becoming one more practice?** Counting hours takes hours too. A two-week sample every half-year may be enough. Nobody we found has tested this in architecture.

## What would make this lesson change its advice
- A study of small organisations in which adopting a full method beat sets chosen by problem.
- Proof that practices in pairs do **not** last longer than single ones. The theorem would still be true, and would stop mattering here.
- A change in the rules cited. All were read on 30 December 2026. The term in article 176 ends in April 2027, and the corresponding section ages with it.

## Sentences to take away
- A practice goes in if it solves a written problem, or if it holds up another that does.
- Shrink the meeting before you spread out the dates.
- "Small" means something different in each rule.
- The hour can leave home. The responsibility stays.
- If it stopped during someone's holidays, it does not belong to the house yet.

And the interview answer, at the height of someone who will be in charge: "I would not roll out a method. I would start with the two pains that already cost money and with the rule that has already decided for us. I would choose practices that hold each other up, at the smallest size, and say what lives outside the house and who still answers for it. In six months, I would show which decisions changed and what we took off the list."
