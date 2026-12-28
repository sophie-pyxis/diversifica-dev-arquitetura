# ideia
## A swamp is a lake where data goes in and can no longer come out
The first pass gave the cause: storing became cheap, and explaining was left for later. What is missing is a definition that lets you say whether a particular lake has already turned. The word has been around for more than ten years, almost always as an insult.

The **data lake** was proposed in 2010 by James Dixon, then chief technology officer at an analytics software company. His image was a large body of water in its natural state, in contrast with the bottled water of a store that has already been organised [@gahi2026, p. 1]. Four years later, the consultancy Gartner warned that without metadata and governance the lake would become a swamp: nobody would know the meaning, the quality or the origin of what was in it [@hai2023, p. 3]. **Metadata** is data that describes other data: owner, meaning, origin, date, time limit.

Pegdwendé Sawadogo and Jérôme Darmont, who reviewed the technical literature, give the driest version: in a swamp, data goes in and can never be extracted. They also note that, as far as they knew, there was no objective way to measure how well a lake's metadata system works [@sawadogo2020, p. 18].

::: definicao Swamp, as this lesson uses the word
A stock in which, for a good part of the datasets held, **finding out whether a dataset will do costs more than fetching it again from the source**. The test is a comparison between two costs, and not size, technology or ugly names. The wording is this lesson's own.
:::

The definition has three consequences. A huge lake can be clear, and one with twelve tables can be a swamp. The same lake can be clear to the person who filled it and murky to the person who arrived yesterday. And a swamp can get worse without anybody putting anything in: when the person who knew leaves, the cost of finding out goes up that day.

## The first yardstick with numbers has not been tested yet
In 2026 Youssef Gahi, a researcher in Morocco, proposed a definition that can be measured. A lake would be a swamp if it showed three or more of these six signs [@gahi2026, p. 7]:

| Sign | Proposed limit |
|---|---|
| Datasets with nobody responsible | more than 50% |
| Required fields filled in | less than 40% |
| Datasets unused in the last 90 days | more than 40% |
| Origin of critical flows | not recorded |
| Duplicate datasets | more than 20% |
| Automatic checks on entry | missing |

The proposal helps because it swaps adjectives for counts. Read it with two cautions. The author himself says that the limits are hypotheses not yet validated, and that the trend over several quarters tells you more than the cut-off [@gahi2026, p. 5, 7]. And one of the signs repeats Gil's mistake: it counts idle datasets without asking why.

The study brings together 64 sources, 16 of them peer-reviewed academic work, and a notebook of almost five hundred field notes by the author, taken in banks and telecoms in Morocco and West Africa [@gahi2026, p. 4]. It is a rare view from outside the United States and Europe. It is also the memory of somebody who took part in the projects, and the text says so. The failure rates it quotes, such as "60% to 85% of projects", come from consultancies that do not show their method. The author lists them with that caveat [@gahi2026, p. 2]. Keep them off your slides.

## Dark data shows that the problem did not start with the lake
Science has another name for the same thing. Björn Schembera and Juan Durán use **dark data** for what is stored and available, but whose existence is unknown to those who could use it [@schembera2019, p. 3]. They counted what was in the tape archive of the supercomputing centre in Stuttgart, Germany, in December 2017.

Of 262 accounts, 57 belonged to people who had already left and 72 had been inactive for five years. Together that made 49.2% of the accounts. The volume they left behind, 669 terabytes, was 3.41% of the total [@schembera2019, p. 8-11].

```svg alt="Two horizontal bars. In accounts, 49.2 per cent is yellow, belonging to people who left or went inactive. In space on tape, only 3.4 per cent is yellow" legenda="The same archive, measured in two units. By accounts, half has nobody to answer for it. By space, almost nothing. Stuttgart, December 2017, data from Schembera and Durán."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="50" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">accounts</text><rect x="16" y="62" width="368" height="34" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="16" y="62" width="181" height="34" rx="6" fill="#facc15"/><text x="209.05599999999998" y="85" font-size="18" text-anchor="start" fill="#e6edf3" font-weight="700">49.2%</text><text x="16" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">space on tape</text><rect x="16" y="154" width="368" height="34" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="16" y="154" width="13" height="34" rx="6" fill="#facc15"/><text x="40.5488" y="177" font-size="18" text-anchor="start" fill="#e6edf3" font-weight="700">3.4%</text><text x="200" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">yellow: nobody left to answer</text></svg>
```

Hold on to the contrast, because it changes the conversation with whoever pays. Measured in **accounts**, half the stock had nobody to answer for it. Measured in **bytes**, it was next to nothing. Anyone who tries to justify the clean-up by the disk it saves may hear, rightly, that it is not worth it. The cost of the swamp lies in the time of whoever is searching, in the risk of what nobody knows is being kept and in the decision taken with the wrong table. This is one centre, with a very particular kind of user, and the proportion in your lake will be different. The question works for anyone: in which unit are you measuring?

## Brazil already knew this swamp on paper
Long before the first lake, Brazilian archivists were dealing with the *massa documental acumulada*, the accumulated mass of records: boxes moved to a storeroom with no classification, no appraisal and no time limit. Cleuter Nascimento studied it in the Military Police of the Federal District, in a master's dissertation at the University of Brasília. The survey recorded about 8,335 linear metres of documents. After a disposal effort run by a committee, 659 metres had gone, or 8% [@nascimento2025, p. 91-93].

The mechanism he describes is that of the lake. With no classification, a document leaves the department when it stops being useful there and goes to the storeroom; the mass is made of things rarely consulted and past their time [@nascimento2025, p. 60-61]. His conclusion ties the two ends together: the build-up persists wherever a records management programme does not exist or does not work [@nascimento2025, p. 27]. The study is a single case, centred on paper.

Raquel Valentim, of the Fluminense Federal University, took the idea into digital settings. According to the abstract of her article, the problem has moved to a new environment, where the harm runs from difficulty in finding information to its permanent loss [@valentim2023].

The kinship brings a gift. Archivists settled, in writing and in law, the question on which data teams get stuck: who can order something destroyed, with what notice and with what record. We will come back to that.

## Describing is work that benefits somebody else
Why does nobody describe the data, if everyone complains? Economics has an explanation that does not depend on laziness. Whoever writes the description pays the cost today. Whoever gains is another person, in another department, months from now. This is called an **externality**: an effect that falls on somebody who took no part in the decision. When the benefit goes to others, people do less of it than would suit the whole.

Seen this way, the swamp is the result of many reasonable decisions. The author of tmp_final_v3 was in a hurry and saved ten minutes. From where she stood, the sums added up.

The explanation points to three possible repairs, and it is worth recognising which one your organisation is trying:

1. **Make the producer pay**, with an entry rule. This is what the education department chose.
2. **Send the benefit back to the producer**, for example with fewer repeated questions on the phone.
3. **Make describing cheaper**, by collecting automatically whatever the machine can see.

## Organisations forget faster than they admit
Economists measured forgetting where it was least expected, in manufacturing. Those who make a lot learn to make it better, and that knowledge was assumed to pile up. Linda Argote, Sara Beckman and Dennis Epple followed production in several organisations and concluded that the knowledge acquired **depreciates rapidly**. The total quantity ever produced, used as a measure of what is known, greatly overstates what has stayed [@argote1990].

Pablo de Holan and Nelson Phillips studied international alliances and proposed a typology of forgetting in organisations [@holan2004]. We read only the abstract of both papers. The idea we draw from them for the lake is our own: there are two kinds of forgetting, and the swamp swaps one for the other. Forgetting **by accident** means losing what "rep" stands for. Forgetting **on purpose** means discarding what has served its time. The swamp forgets the meaning, which it should keep, and keeps the bytes, which it should let go.

That is why the size of the stock misleads in the same way as cumulative production. "We have twelve years of data" describes the disk. What the organisation knows about those twelve years may fit inside three people.

## A rival theory: a perfect description does not solve it either
Paul Edwards and colleagues followed large environmental science projects and saw something that unsettles all three repairs. According to the abstract, very useful descriptions were improvised, incomplete and changeable. They propose seeing metadata as a **process of communication** between people, and not only as a finished product; the products nearly always need that process beside them [@edwards2011].

The difference is practical. If the record is a product, the swamp is solved by filling in fields. If it is part of a conversation, the most important field is the one that says **whom to talk to**, and a three-line record with a living person behind it is worth more than one of thirty lines with nobody. The bus_copy table had a description, and the description was not enough.

This lesson stands in the middle. The record holds what cannot depend on memory. The owner answers what the record did not foresee.

## Who should decide what goes? A century of argument
The question that stalls Gil's meeting has divided archivists since 1922. Rubens Guimarães's dissertation, at the University of Brasília, retraces the path.

**Hilary Jenkinson, in England,** held that destroying was not the archivist's job. The choice belonged to whoever produced the document, and it was only fully safe for identical copies [@guimaraes2018, p. 34, 38].

**Theodore Schellenberg, in the United States,** in the 1950s, separated two values. The **primary** one is administrative, legal or fiscal use for the producer. The **secondary** one is use as evidence or information for other people [@guimaraes2018, p. 35]. The producer knows the first and tends to be unaware of the second.

**Hans Booms, in Germany,** in 1972, took the decision away from both: documents should be appraised by the criteria of the time when they were created, reflecting the demands of every part of society [@guimaraes2018, p. 35-36].

**Angelika Menne-Haritz**, already facing electronic records, changed the reason. What makes appraisal urgent, for her, is not quantity, space or cost. It is the need to **reduce redundancy**, so that people can find and interpret [@guimaraes2018, p. 39].

| School | Who decides | In the department's lake |
|---|---|---|
| Jenkinson | The producer | Caio decides about school meals |
| Schellenberg | The producer, and then somebody who looks out for others | Caio says whether he still uses it; an outsider asks who else would |
| Booms | A social criterion, not the body's own | The transport list may matter to families |
| Menne-Haritz | The clarity of the whole | bus_copy goes because it confuses, not because it takes up room |

Each school sees a different mistake. With Jenkinson alone, Gil would have deleted bus_copy when the colleague changed departments, because nobody else answered for it. The rule in this lesson follows Schellenberg, with two questions instead of one, and borrows its motive from Menne-Haritz: you clear in order to find, not in order to save disk.

## What belongs to the neighbouring lessons
| Question | Where it is |
|---|---|
| Which layers should a lake have? | [aula:medallion] |
| How does a catalogue work inside? | [aula:catalogo] |
| What does it cost to keep what nobody reads? | [aula:classearmaz] |
| What do the owner, the custodian and the product role do? | [aula:papeldado] |
| Does the data arrive on time and in good shape? | [aula:metricadado] |
| What should happen to the dashboard nobody opens? | [aula:vaidade] |

Here there is one question: how a stock loses its memory, and how to give it back without deleting what had to stay.

# imagine
## The freezer is right about the label and wrong about the price
The shared house shows the central point well: doubt paralyses. Nobody eats the sauce and nobody throws it away, and the tub goes on taking up room. A stock without descriptions blocks both exits at once, use and disposal.

The comparison misleads in three ways.

**The freezer fills up.** When nothing else fits, somebody is forced to decide. The lake does not fill up. The lack of a limit that hurts is what lets people put it off for years, and that is why the time limit must be in writing: it stands in for the door that will not shut.

**Spoiled food smells.** Wrong data looks exactly like right data. An enrolments table from 2019 opens, adds up and draws a chart in 2026 with no warning at all.

**There is only one tub.** Data gets copied. When Gil archives bus_copy, there may be three more, with other names, in other places. Throwing away a tub deals with the tub. Deleting a table deals with one table.

The story also hides who the residents are. In the freezer, the sauce belongs to whoever cooked it. In tmp_final_v3, the addresses belong to the pupils, who do not live in the house, do not know the tub exists and have the most to lose from it.

# preveja
## Ninety idle days mislead on three days out of four
The question in the first pass looked like a trick: the most idle table was one of those that stayed. It is worth measuring the size of that trap. A table read once a year spends the first 90 days after the read looking alive. For the other 275, it turns up on any list of "unused for more than 90 days".

$$ \frac{365-90}{365}\approx 75\% $$

Pick a day at random for the clear-out. The chance that the year-end table is on Gil's list is three in four, with the table perfectly alive.

```svg alt="A bar for one year: 90 green days after the read and 275 red days on the clear-out list. Below, a 30-day wait that ends well before the next read" legenda="Read left to right. The table is alive the whole year, and in three quarters of it the 90-day rule calls it abandoned. A 30-day wait almost never reaches the next read."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">a table read once a year</text><rect x="20" y="62" width="89" height="44" fill="#34d399"/><rect x="109" y="62" width="271" height="44" fill="#fb8b8b"/><text x="64.38356164383562" y="90" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">90 days</text><text x="244.3835616438356" y="90" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">275 days on Gil's list</text><text x="20" y="128" font-size="15" text-anchor="start" fill="#a9b7c6">read</text><text x="380" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">next one</text><rect x="168" y="150" width="30" height="30" rx="4" fill="none" stroke="#facc15" stroke-width="3"/><path d="M198 165H372" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="5 6"/><path d="M380 165l-11 -6v12z" fill="#a9b7c6"/><text x="159.94520547945206" y="170" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">notice</text><text x="182.73972602739727" y="202" font-size="15" text-anchor="middle" fill="#facc15">30 days of waiting</text><text x="376" y="202" font-size="15" text-anchor="end" fill="#a9b7c6">too late</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 84H380"/></circle></svg>
```

Notice that a longer limit does not remove the mistake. At 180 days, the chance is still 51%. Only a limit of more than a year leaves the yearly table in peace, and by then the clear-out forgets to tidy almost everything.

## People forget a great deal, and those who forgot want to decide
There is a common prediction among those who look after infrastructure: "if they never touch it, they no longer want it". And one among those who stored it: "I know what I have". A study of personal cloud storage goes against both.

Mohammad Khan and colleagues showed 100 people ten files from their own accounts. They had **forgotten that half of them were there**. And 83% wanted to delete at least one of the files they saw, according to the abstract [@khan2018]. The setting is the home, not a company. Even so, it suggests two useful things: the memory of whoever stored the data is worse than they think, and showing the item, instead of asking in general, is enough to get a decision moving.

## The date of the last change is a poor guide to what is still useful
The same group went further and tried to predict, with a program, which files a person would consider useless. Among the simple predictions, it tested Gil's rule: the longer since the last change, the less useful. For images, it was the best of the simple rules and still scored 0.35 on a measure that runs from 0 to 1. A model that also looked at the content reached 0.71. For documents, the best shortcut scored 0.65 and the model 0.82 [@khan2021, p. 13-14].

This lesson's reading: age helps a little, and what the file is about helps a good deal more. The data comes from people at home, with their own files, judged one at a time. In company tables, the record plays the part of the content.

## People who file neatly also keep too much
Another intuition says that tidy people pile up less. Steve Whittaker and Julia Hirschberg followed staff at a research laboratory during an office move, the perfect moment to throw paper away. They expected that people who file things in folders would have smaller archives, consulted more often. They found the opposite: **those who filed amassed more and consulted it less** than those who piled. The authors suggest that the effort of classifying makes people reluctant to discard [@whittaker2001]. We read only the abstract.

The prediction that follows is uncomfortable for this lesson. An entry gate with a record may produce a lake that is better described **and larger**, because a table with a record seems to deserve its place. That is why the department's record also carries a time limit. A description without a leaving date swaps a swamp for a museum.

Before going on, make a prediction about the place where you work. Out of every ten tables, how many have somebody who answers for them today? Write it down. Shortly you will have a cheap way to check.

# rodar
## Write it now or when somebody asks: the half-hour sum
The department's rule demands a record for everything in general use and lets raw data in without one. The split looks like a political compromise. It comes out of a sum.

Call $e$ the cost of writing the record today, with the person who knows close by. Call $R$ the cost of reconstructing the meaning later, without them. The table has a chance $q$ of being sought one day by an outsider. And there is a chance $F$ that, on that day, the person who knew has left or forgotten.

- **Writing now** costs $e$, always.
- **Waiting** costs nothing if nobody comes looking. If somebody does, it costs $e$ in any case, plus $R$ when the memory has gone.

::: teorema When a record on entry pays off
With $e>0$, $R>0$ and $0\le q\le 1$, writing now has a lower expected cost than waiting exactly when
$$ q>\frac{e}{e+FR} $$
In particular, if memory is never lost ($F=0$), waiting is never worse.
:::

::: demonstracao
The expected cost of waiting is $q(e+FR)$. The cost of writing now is $e$. Writing now is lower when $e<q(e+FR)$. As $e+FR>0$, dividing both sides keeps the inequality and gives the condition. With $F=0$ it becomes $q>1$, which is impossible.
:::

Put in invented, plausible numbers: half an hour to write, eight hours to reconstruct.

| Chance that the memory has gone | Sum | Write now if the chance of being sought is above |
|---|---|---|
| 10% | 0.5 ÷ (0.5 + 0.8) | 38% |
| 30% | 0.5 ÷ (0.5 + 2.4) | 17% |
| 60% | 0.5 ÷ (0.5 + 4.8) | 9% |

A table for general use is almost certain to be sought: the record pays for itself on any row. A raw file, the kind that feeds a load and is hardly ever opened, may have a 2% chance, and a full record is waste on any row. Gil and Nair were both right, about different data.

The model leaves three things out. It assumes that the first person to reconstruct the meaning writes the record; if each one does it alone and tells nobody, the loss is multiplied by the number of readers. It does not include the harm of using the wrong table without noticing. And it ignores personal data, where the question is not what it costs but whether it should have been there.

## Memory fades at a pace that has been measured
The value of $F$ need not come out of thin air. Timothy Vines and colleagues asked for the original data of 516 biology articles, published between 1991 and 2011. They received 19%. Among the authors who said what had become of the data, the odds that it still existed fell by 17% with each year of the article's age. Of the 2011 articles, all still had the data; of those from 1991, a third [@vines2014].

The **odds** are the chance of existing divided by the chance of not existing. Falling by 17% a year, they halve in less than four years:

$$ \frac{\ln 0.5}{\ln 0.83}\approx 3.7 $$

These are scientists in one field, with data in drawers and on floppy disks, and what was lost there was the file. In the lake, the file stays and the meaning goes. The order of magnitude is a warning about a common habit: promising that the documentation will be done "next year".

The study has another finding that bears on Gil's notice. The odds of finding an email address that worked fell by 7% a year [@vines2014]. Part of the silence after a notice is not consent. It is the inbox of somebody who left long ago.

## Clearing once without touching the entrance brings the swamp back
The department turned down the yearly clear-out as the only measure because "the mess comes back". It is possible to show how fast.

Suppose $a$ tables come in each month, a fraction $g$ of them with a record, and that the stock without a record shrinks on its own at a rate $c$ per month, because somebody completes or discards one here and there. The stock without a record changes like this:

$$ S_{t+1}=(1-c)S_t+a(1-g) $$

::: teorema The destination does not depend on the clear-out
If $0<c<1$, the stock moves towards $S^*=a(1-g)/c$, whatever the starting point. The advantage of a clear-out that removes $k$ tables shrinks to $k(1-c)^t$ after $t$ months.
:::

::: demonstracao
The value $S^*$ is the one that does not change: $(1-c)S^*+a(1-g)=S^*$ gives $cS^*=a(1-g)$. Subtracting that equality from the stock equation leaves $S_{t+1}-S^*=(1-c)(S_t-S^*)$. The distance to $S^*$ is multiplied by $1-c$ each month and goes to zero, because $0<1-c<1$. Now compare two identical stocks, one of them with $k$ fewer tables at the start. Both follow the same equation, and the difference between them is also multiplied by $1-c$ each month. After $t$ months, it is $k(1-c)^t$.
:::

An invented example: 40 new tables a month, 20% with a record, 2% of the undescribed stock dealt with each month. The stock is steady at $40\times 0.8\div 0.02=1{,}600$ tables. Three routes:

| Months later | Clear-out only, which deals with 1,000 | Gate only, with 90% carrying a record | Both |
|---|---|---|---|
| 0 | 600 | 1,600 | 600 |
| 12 | 815 | 1,299 | 514 |
| 24 | 984 | 1,062 | 446 |
| 36 | 1,117 | 876 | 393 |
| 60 | 1,302 | 617 | 319 |

```svg alt="Three curves of tables without a record over 60 months. The clear-out alone starts at 600 and climbs back to 1,302. The gate alone starts at 1,600 and falls to 617. Both together fall from 600 to 319. The first two cross at month 27" legenda="The height is the number of tables without a record. The clear-out buys two years. The gate decides where the lake is heading. Invented numbers, in the lesson's own model."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M56 216H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="221.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M56 132H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="137.0" font-size="15" text-anchor="end" fill="#a9b7c6">800</text><path d="M56 48H376" stroke="#22303d" stroke-width="1.5"/><text x="50" y="53.0" font-size="15" text-anchor="end" fill="#a9b7c6">1,600</text><text x="56.0" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="119.6" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="183.2" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="246.79999999999998" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">36</text><text x="310.4" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">48</text><text x="374.0" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="216" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">months later</text><path d="M56.0 153.0L61.3 150.9L66.6 148.8L71.9 146.8L77.2 144.8L82.5 142.9L87.8 141.0L93.1 139.2L98.4 137.3L103.7 135.5L109.0 133.8L114.3 132.1L119.6 130.4L124.9 128.7L130.2 127.1L135.5 125.5L140.8 124.0L146.1 122.5L151.4 121.0L156.7 119.5L162.0 118.1L167.3 116.7L172.6 115.3L177.9 114.0L183.2 112.7L188.5 111.4L193.8 110.1L199.1 108.9L204.4 107.6L209.7 106.4L215.0 105.3L220.3 104.1L225.6 103.0L230.9 101.9L236.2 100.8L241.5 99.8L246.8 98.7L252.1 97.7L257.4 96.7L262.7 95.8L268.0 94.8L273.3 93.9L278.6 92.9L283.9 92.0L289.2 91.2L294.5 90.3L299.8 89.5L305.1 88.6L310.4 87.8L315.7 87.0L321.0 86.2L326.3 85.5L331.6 84.7L336.9 84.0L342.2 83.3L347.5 82.6L352.8 81.9L358.1 81.2L363.4 80.5L368.7 79.9L374.0 79.2" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M56.0 48.0L61.3 50.9L66.6 53.8L71.9 56.6L77.2 59.4L82.5 62.1L87.8 64.8L93.1 67.4L98.4 69.9L103.7 72.4L109.0 74.9L114.3 77.3L119.6 79.6L124.9 82.0L130.2 84.2L135.5 86.4L140.8 88.6L146.1 90.7L151.4 92.8L156.7 94.9L162.0 96.9L167.3 98.8L172.6 100.7L177.9 102.6L183.2 104.5L188.5 106.3L193.8 108.1L199.1 109.8L204.4 111.5L209.7 113.2L215.0 114.8L220.3 116.4L225.6 118.0L230.9 119.5L236.2 121.0L241.5 122.5L246.8 124.0L252.1 125.4L257.4 126.8L262.7 128.1L268.0 129.5L273.3 130.8L278.6 132.1L283.9 133.3L289.2 134.6L294.5 135.8L299.8 137.0L305.1 138.1L310.4 139.3L315.7 140.4L321.0 141.5L326.3 142.5L331.6 143.6L336.9 144.6L342.2 145.6L347.5 146.6L352.8 147.6L358.1 148.5L363.4 149.5L368.7 150.4L374.0 151.3" fill="none" stroke="#6aaeff" stroke-width="4" stroke-dasharray="9 5"/><path d="M56.0 153.0L61.3 153.8L66.6 154.7L71.9 155.5L77.2 156.3L82.5 157.0L87.8 157.8L93.1 158.5L98.4 159.3L103.7 160.0L109.0 160.7L114.3 161.4L119.6 162.0L124.9 162.7L130.2 163.3L135.5 164.0L140.8 164.6L146.1 165.2L151.4 165.8L156.7 166.4L162.0 167.0L167.3 167.5L172.6 168.1L177.9 168.6L183.2 169.1L188.5 169.7L193.8 170.2L199.1 170.7L204.4 171.1L209.7 171.6L215.0 172.1L220.3 172.5L225.6 173.0L230.9 173.4L236.2 173.9L241.5 174.3L246.8 174.7L252.1 175.1L257.4 175.5L262.7 175.9L268.0 176.3L273.3 176.7L278.6 177.0L283.9 177.4L289.2 177.7L294.5 178.1L299.8 178.4L305.1 178.7L310.4 179.1L315.7 179.4L321.0 179.7L326.3 180.0L331.6 180.3L336.9 180.6L342.2 180.9L347.5 181.2L352.8 181.5L358.1 181.7L363.4 182.0L368.7 182.2L374.0 182.5" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="2 5"/><text x="372" y="70" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">clear-out only</text><text x="76" y="44" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">gate only</text><text x="372" y="206" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">both</text><circle cx="198" cy="109" r="7" fill="#facc15"/><text x="197.51" y="137.2245384841092" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">month 27</text></svg>
```

Read the table as somebody who is about to present it. **The clear-out wins for more than two years.** The curves only cross at around month 27. Anyone who proposes the gate alone will spend two years with a lake that is still dirty, and may lose support before being proved right. Anyone who proposes the clear-out alone will have a lovely party and, in five years, four fifths of the swamp back. The department's decision combines the two, and now you can see why.

The numbers are invented, and the rate of entry is never constant. What does not depend on them is the shape: the clear-out changes where you are, and the gate changes where you are going.

## Thirty days of silence catch one yearly table in nine
The tmp_final_v3 table gets a notice with a date. How long must the wait be for somebody with a rare use to appear?

::: teorema A short quarantine is almost blind to periodic use
A table is read exactly once every $P$ days, and the date on which we look at it has nothing to do with its calendar. Given that it has been idle for more than $d$ days, with $d<P$, the chance that the next read falls within a wait of $Q$ days is
$$ \min\left(1,\ \frac{Q}{P-d}\right) $$
:::

::: demonstracao
If the date of the look is arbitrary, the days since the last read are uniformly distributed between 0 and $P$. Knowing that there are more than $d$ leaves the uniform between $d$ and $P$. The time to the next read is $P$ minus those days, and that remainder is uniform between 0 and $P-d$. The chance that it is at most $Q$ is $Q/(P-d)$, capped at 1.
:::

With yearly use and a 90-day cut-off, 275 days are left.

| Wait after the notice | Yearly tables that show themselves |
|---|---|
| 30 days | 11% |
| 90 days | 33% |
| 180 days | 65% |
| 275 days | 100% |

The one-month quarantine that so many teams adopt lets eight out of nine slip through. Two ways out cost little. The first is to archive for **longer than one business cycle**, thirteen months, before erasing. The second is to ask about the calendar in the notice itself: "does this table serve something that happens once a year?". Nair would answer in one line.

## How many living tables are on Gil's list?
Put it all together in an invented stock. Out of every 100 tables, 60 have been abandoned, 30 are used monthly and 10 are used yearly. The rule catches all the abandoned ones, 75% of the yearly ones and some of the monthly ones. For those, suppose reads at random, twelve a year on average: the chance of going 90 days without one is $e^{-12\times 90/365}\approx 5\%$.

| Kind | Per 100 tables | On the "more than 90 days" list | Share of the list |
|---|---|---|---|
| Abandoned | 60 | 60.0 | 87% |
| Yearly use | 10 | 7.5 | 11% |
| Monthly use | 30 | 1.6 | 2% |

Gil's list is right 87% of the time. That sounds good. In 500 tables, 66 are alive, and deleting by this rule means 66 phone calls like Nair's in December. Archiving costs a little space and turns each one into a request to restore.

Notice what improves the list. A longer limit moves these numbers slowly. One column, "periodic use?", takes out nearly all the yearly ones at a stroke.

## Five look-alike tables cost two hours for every person who arrives
One price is still missing, the one nobody puts in a spreadsheet: the price of choosing. A new analyst searches for "enrolments" and finds five tables with similar names. Only one is right. She opens them one at a time, in any order, and takes 40 minutes on each to convince herself.

The right one may be first or fifth, with the same chance. On average she opens $(k+1)/2$ tables out of $k$. With five, that is three, or two hours. If ten people make that search in a year, there go 20 hours. The record that says "use this one; the other four are old copies" costs half an hour.

The sum is optimistic. It assumes that the analyst recognises the right one when she sees it. In practice, the second table looks fine, the totals are plausible, and the search stops there. The cost is no longer time but a wrong report that looks right. That is why look-alike copies deserve attention before orphan tables: the orphan is not used, and the double is.

This gives a priority that the list by reads does not show. Look for groups of tables with almost the same names or columns and, in each group, **elect one**. On the others, write "do not use; see such-and-such". It takes minutes, deletes nothing and answers the question newcomers ask most.

## A sample tells you how much personal data lies at the bottom
The solution to the first-pass challenge ended with a warning: the table nobody reads may be the most dangerous. Opening 6,000 tables is out of the question. Drawing 200 at random fits in two weeks.

If none of the 200 holds personal data, what can you say? The chance of drawing 200 and finding nothing, when a fraction $p$ of the stock has it, is about $(1-p)^{200}$. It only drops below 5% when $p$ goes above 1.5%:

$$ 1-0.05^{1/200}\approx 1.5\% $$

In 6,000 tables, "we found none" is still compatible with about 89. The honest sentence for the report is that one, and not "there is no personal data". To be able to say "less than half a per cent", you would need to look at about 600 and find nothing.

::: experimento Try it on your own stock in an afternoon
Draw 30 tables, and draw them properly: number the list and use dice or a random picker. Do not choose the ones you know. For each, take ten minutes and answer three questions: does somebody answer for it today? Can you say what one row is? Is there data about people? Compare the first answer with the prediction you wrote down.

With 30 tables, the margin is wide. If 15 have nobody responsible, the true proportion may be anywhere between 31% and 69%. It is good enough to decide whether to begin. It is not good enough to compare two departments.
:::

# linhas
## "Nair answers for it" has to point to somebody who still picks up the phone
The first line of the sheet looks settled, and it is the one that ages fastest. A person's name holds while they are in the post. At the Stuttgart centre, one in five archive accounts belonged to somebody who had already left [@schembera2019, p. 8]. The record said whose it was. There was nobody there any more.

Three habits keep the field alive:

- **a role beside the name**: "Nair, enrolments coordination". When Nair moves on, there is still somebody to ask;
- **an event that forces a review**: nobody's departure from the team is complete until their data has a new owner;
- **one question a year**: "do you still answer for these seven tables?". Whoever does not reply in two weeks loses the post, and the table does not lose its place.

What the owner decides, and what she does not, is in [aula:papeldado] and [aula:donosdados3].

## A good description says what one row is and what it cannot tell you
"Pupils by school" passes the lesson's rule and already helps. An outsider would still go wrong: does a pupil who transferred in May count once or twice?

Timnit Gebru and colleagues proposed, for machine learning data, a record with questions about motivation, composition, collection, uses and maintenance. One of them matters to anyone fighting a swamp: is there a limit on how long data about people is kept, and how will it be enforced? [@gebru2021, p. 10]. The authors do not want a machine to fill in the record, because the aim is to make the creator **reflect** [@gebru2021, p. 3]. And they admit the price: making the record will always take time, and the organisation's incentives have to change [@gebru2021, p. 11].

Their full record has dozens of questions. Nair asked for one that would fit on a screen. This version is the lesson's own and answers seven.

| Field | enrolments, filled in |
|---|---|
| What one row is | One pupil at one school in one school year |
| What it is for | Planning classes; feeding the transport list |
| What it is **not** for | Counting pupils in the town: anyone who changed school appears twice |
| Where it comes from, and when | The enrolment system, every night |
| Who answers for it | Nair, enrolments coordination |
| Does it hold data about people? | Yes: name, age, address. Access for the coordination only |
| When it leaves, and under which rule | Five school years; then appraisal by the records committee |

The most useful field is the third. Producers know the traps and seldom write them down, because to them they go without saying. Ask it this way: "what mistake will an outsider make with this in the first week?".

The case is fictional, and the five-year limit is an example. Yours comes from the law and from your organisation's retention schedule.

## Half an hour with Caio, question by question
If you ask for "documentation of your table", you get the list of columns. What you want is in Caio's head, and he does not know that others do not know it. A short conversation, with somebody else writing, yields more than a form. This script is the lesson's own.

| Minutes | Question | What it brings |
|---|---|---|
| 0 to 5 | "Show me one row and tell me its story." | What one row is; who enters it, and when |
| 5 to 12 | "Which column did you have to ask somebody about when you arrived?" | "rep", and the others nobody explains |
| 12 to 18 | "When this number is wrong, how do you notice?" | The checks he does in his head |
| 18 to 24 | "Which sum would an outsider do, and get wrong?" | The field "what it is not for" |
| 24 to 28 | "If this vanished today, who would ring, and in which month?" | Periodic use and hidden readers |
| 28 to 30 | "Who else understands this?" | The second person |

Read the text back before you leave, and ask Caio to correct it. If the last answer is "nobody", the record has revealed a bigger risk than its own absence. That risk has its own lesson, [aula:pessoachave].

The order matters. Starting with one concrete row pulls out memory; starting with "what is the purpose of this dataset?" pulls out a sentence from a report.

## The machine reads the column; the meaning of "rep" still lives in Caio
Caio was the only person who knew what the "rep" column was. Would a language model not have found out alone? The question already has a measurement.

Niklas Wretblad and colleagues, at Linköping University, took 797 columns from public databases and asked experts how much could be understood from what was in the database alone. Almost half were clear from the name. Others became clear once you saw the values. The rest could not be settled with confidence [@wretblad2024, p. 4-5].

```svg alt="Four bars: 47 per cent of columns are clear from the name, 23 per cent once you see the values, 27 per cent allow more than one reading and 2 per cent need outside knowledge" legenda="From top to bottom, the machine needs people more. The two lower groups add up to almost 30 per cent. There are 797 columns from public databases; the shares do not add up to 100 because of rounding."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">the name says it all</text><rect x="16" y="38" width="301" height="22" rx="5" fill="#34d399"/><text x="326.8" y="55" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">47%</text><text x="16" y="82" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">the values help</text><rect x="16" y="90" width="147" height="22" rx="5" fill="#6aaeff"/><text x="173.20000000000002" y="107" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">23%</text><text x="16" y="134" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">more than one reading</text><rect x="16" y="142" width="173" height="22" rx="5" fill="#facc15"/><text x="198.8" y="159" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">27%</text><text x="16" y="186" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">only somebody who knows</text><rect x="16" y="194" width="13" height="22" rx="5" fill="#fb8b8b"/><text x="38.8" y="211" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">2%</text></svg>
```

They then compared six models. In the average mark given by human raters, the best scored 3.83 on the self-evident columns and 1.93 on those that depended on outside knowledge. Another model, in that last group, scored 1.12 [@wretblad2024, p. 6]. The authors warn that the best result may be inflated, because the answer key was built with help from the same model [@wretblad2024, p. 7].

At a financial company, a system that drew on descriptions of similar tables had 87% to 88% of its column and table descriptions accepted as they were or with a light touch by the people who look after the data. The authors work at the company, and it already had more than a hundred thousand described columns for the model to imitate [@singh2025, p. 6, 9]. Whoever is in a swamp does not have that starting point.

The two readings fit together. The machine does the dull part well: type, format, values, similar tables. It has no way of knowing that "rep" means second helpings, and the danger is that it answers anyway, in a well-turned sentence. A working rule from this lesson: a generated description goes in marked **suggested**, with an open field, "what still needs confirming?", and only becomes a record when a person signs it.

## "Idle for 140 days" depends on whom you left out of the count
The fifth column of Gil's sheet looks like a raw fact. It is a choice. The backup reads every table every night. The catalogue's robot opens each one to count rows. A dashboard nobody looks at reloads at six. If all of that counts as a read, nothing is idle.

Meta, the owner of Facebook, describes how it settled this. Its system for finding unused data adds up reads from relevant sources and **ignores traffic from backups**. And it looks at a second thing: whether any program still mentions that data, even if it is not running [@meta2023]. They are two independent proofs, what happened and what is written that could happen. A mention in a program would have saved the year-end table: the December routine exists in July, it is only not running.

For your own stock, write three rules before you pull the report: which readers do not count, which window you looked at, and whether the window includes the closing month. What the clouds record as access, and what they leave out, is in [aula:classearmaz].

## The bus_copy table shows why a copy needs a field of its own
"Old routes" describes the subject and hides the decisive fact: a copy of what? A copy can go once the original is safe. A table that **looks like** a copy and has three more rows than the original is a new document.

Will Brackenbury and colleagues tested, on real repositories, whether programs that group similar files could tidy a swamp on their own. The abstract reports that they could not: the methods did not extract what users needed in order to decide. They propose combining measures of similarity with people in the loop, and separate three questions: is the content similar, is the origin the same, is the current state the same? [@brackenbury2018].

The second question is the one missing from the sheet. Two tables with the same content and different origins confirm each other. Two with the same origin are one table, stored twice.

## The rule has four steps, and each one protects somebody
"Give notice and archive" is a short phrase. In practice there are four steps, and the second tends to be forgotten.

1. **Give notice**, with a name, a date and a question that can be answered in one line. It protects those who use it seldom.
2. **Close before deleting.** The data is still there, and reading it now fails. It protects those who did not read the notice.
3. **Archive**, with fewer people able to see it than before, and a leaving date. It protects those who are in the data.
4. **Erase, on record**: what went, when, under which rule and who authorised it. It protects whoever comes asking.

The second step is the most ingenious. In Meta's system, after the notice, every read and write is refused for a period, as a rehearsal of what would happen if the data really vanished. If something breaks, access is opened again. Only then does deletion follow [@meta2023]. The service nobody remembered complains within hours, while there is still a way back.

Read with care what they did with silence. The system **does not wait** for the notified team to reply; deletion goes ahead if nobody objects. The justification is scale, and backups remain as the last net [@meta2023]. The same choice would be reckless at the education department, which has no analysis of programs, does have yearly uses and holds children's data. The text comes from the company itself, about its own product.

The record in the fourth step also has a subtlety. It must say that the table existed without keeping what it contained. "tmp_final_v3, 412 rows with pupils' names and addresses, erased on 3 March under rule 4, authorised by" is a good record. Attaching a sample of the rows undoes the erasure.

## In a public body, deleting has its own law, older than data protection
Here the lesson needs to correct itself. The department in the case is a public body, and the rule "give notice, archive, erase" is not for it alone to decide.

Brazil's Law 8.159, of 1991, treats as an archive the set of documents produced and received by public bodies in the course of their activities, **whatever the medium** [@lei8159, art. 2º]. And it requires that the destruction of documents of public institutions be authorised by the competent public archive [@lei8159, art. 9º].

The National Council on Archives, Conarq, set out the procedure, and in 2020 expressly included digital documents. A standing committee appraises; the retention schedule must have been approved by the public archive; a list is made of what is going; and a public notice is published so that anyone can know [@conarq44, arts. 1º a 3º]. Afterwards, a certificate records what was destroyed [@conarq40, art. 4º].

| Step in the lesson | Equivalent in the Brazilian public service |
|---|---|
| A written rule with a time limit | An approved retention and disposal schedule |
| Notice with a date | Public notice of disposal |
| List of what is going | Disposal list |
| Record of what went | Certificate of disposal |
| Who authorises | Committee, head of the body and public archive |

The detail of who authorises is disputed. Federal prosecutors asked the courts to annul the 2020 resolution, on the view that it weakened outside control; the council replied in a statement that authorisation still exists, now given when the schedule is approved [@conarqnota2022]. We did not find the outcome in this search. Confirm the rule in force with the public archive of your town or state.

Not every table in the lake is an archival document. A working copy may not be. That classification belongs to the committee, and not to the infrastructure team. Outside the public sector, the archives law does not demand that authorisation, and other retention rules, such as those on employment and tax, still apply.

## And data protection pulls the other way
Brazil's data protection law, the LGPD, orders personal data to be erased once processing ends and lists four reasons to keep it: a legal or regulatory obligation, a study by a research body, transfer to a third party within the rules, and exclusive use by the controller with the data anonymised [@lgpd, art. 16]. Processing ends, among other cases, when the purpose has been achieved or the data is no longer needed [@lgpd, art. 15].

One law fears that too much will be deleted. The other, that too much will be kept. They do not contradict each other: a legal duty to keep is the first reason on the list in Article 16. But the meeting of the two can only be settled for a table that somebody is able to **describe**. Without knowing what tmp_final_v3 is, nobody can say whether it is a document to preserve or data to erase. The record comes before both laws.

The LGPD also requires a record of processing operations to be kept [@lgpd, art. 37]. A swamp, by definition, cannot comply with that.

## The same record answers three demands
Whoever defends the record before the management of a Brazilian public body need not mention swamps. Three rules already ask for parts of it, nearly always from teams that do not talk to one another.

| Who asks | What they ask for | Which field of the record answers |
|---|---|---|
| Data protection | A record of processing operations [@lgpd, art. 37] | Data about people, what it is for, who has access |
| Records management | Classification and time limit for each set [@conarq44, art. 2º] | What it is, when it leaves, under which rule |
| Open data, in the federal executive | Creating and maintaining data inventories and catalogues [@decreto8777, art. 5º, § 2º, I] | What one row is, where it comes from, who answers for it |

A town is not bound by the federal open data decree, and for it that row serves as an idea. The sum that persuades is another: today, three people fill in three spreadsheets about the same tables, with different answers. One record with three views costs less than all three.

::: limite What this is not
A course summary does not replace legal or archival advice. Before erasing personal data or a public document, talk to your data protection officer and to your institution's archive.
:::

# quebre
## Everyone followed the procedure, and the Moon tapes were gone
Gil's hasty clear-out has a famous relative. In July 1969, three stations on Earth recorded the Apollo 11 television signal as it arrived from the Moon, at a better quality than the picture the world saw. The tapes went to a storage centre. Decades later, a group of retired staff set out to find them.

NASA's report tells what they found. The boxes of tapes were registered under a single expression, **"magnetic tapes"**, without saying which mission they came from or what they held [@nasa2009, p. 8]. The manager who knew the operation had died in 1997 [@nasa2009, p. 11]. One ledger had gaps in its numbering. In the early 1980s tape was scarce, and the agency withdrew more than 40 thousand boxes from storage for reuse [@nasa2009, p. 10, 12]. The conclusion was that around 45 tapes of the moonwalk had been erased and used again, or disposed of [@nasa2009, p. 13, 16].

The most instructive passage is the one that absolves. According to the report, **every procedure was followed**. The content had been reviewed, and the programme said it no longer needed it. At no point did anybody notice that those tapes held something unique [@nasa2009, p. 16].

Three lessons, which are this lesson's reading:

- **The record existed and said nothing.** A field filled with the name of the type of thing is the same as an empty field.
- **"Do we still need this?" was answered by those who used it, and not by those who might.** One more question, "does this exist anywhere else at this quality?", would have changed the conversation.
- **The value only appeared when the technology changed.** No record foresees that. It is the honest limit of everything this lesson proposes.

The account comes from the agency itself, about its own failure, and it treats the conclusion as the most likely one, not as a certainty.

## The archive that did not know how to delete
The opposite mistake also has a public case. In 2017 and 2019, Berlin's data protection authority inspected a large property company. Its archive system **offered no way of removing** data that was no longer needed. In it were tenants' payslips, bank statements and health insurance data, some of it years old. The company itself could not say whether it was allowed to keep them [@berlim2019].

The authority had recommended a change on the first visit. A year and a half later, the company still could not demonstrate a clean-up or give a legal reason for keeping the data. The fine was about 14.5 million euros [@berlim2019].

The story did not end there, and those who quote it in presentations tend to stop early. The company challenged the fine, and the case reached the Court of Justice of the European Union. In December 2023, the Court held that such a fine requires intentional or negligent conduct, and that the organisation also answers for what anyone does on its behalf, with no need to identify a culprit. It interpreted the rule and left the decision on the case to the German courts [@tjue2023]. We did not find the outcome in this search.

The commissioner used the expression "data graveyards" and said she came across them often [@berlim2019]. For anyone designing a lake, the point is one of architecture: **deleting is a function that has to be built**. If the system only knows how to store, the disposal policy is a piece of writing.

## Deleting by halves: when erasure goes wrong on its own
Suppose the department builds the erasure. It fails too. The Facebook team published an accident of its own at a security conference. In July 2018, developers found a fault that was deleting videos that should have stayed: a video used in two places vanished when one of them expired. It affected hundreds of millions of videos. The problem was only noticed, through user complaints, **100 days after** it was introduced. Recovery took 70 days and more than ten teams [@cohngordon2020, p. 6].

Compare those 100 days with how long your backups are kept. If a backup lasts 30 days, a fault found on day one hundred is already past repair. The wait before erasing must be longer than the time the organisation takes to **notice** something missing. Hardly anyone has measured that time.

There is the opposite illusion, of thinking you have deleted. Silvio da Silva tested, at the Labour Court in Paraíba, Brazil, the deletion of records in a database and in a file system. Ordinary deletion did not securely remove the information from the disk [@silva2015, p. 76]. In the cloud the mechanism is different, and the question is the same: when the screen says "deleted", where is the data still, and until when?

## A real education department, one form and 3,030 applicants
The case in the first pass is fictional. A real one is related to it, and is worth telling for the part nobody mentions.

In 2021, answers to a sign-up form for an early education programme in Brazil's Federal District were left open to anyone. They held registration and health data on 3,030 child applicants and those responsible for them. The national data protection authority, ANPD, opened proceedings. The technical flaw was fixed quickly. What came on top of it was missing paperwork: according to the technical note, the department did not present the **record of the processing operation** for that data, and the authority took this as evidence of a breach of Article 37 of the LGPD [@anpd2022, p. 1-4]. In January 2024, four warnings were issued [@convergencia2024].

The form had been created to solve a fair problem, that of sorting out a confused waiting list. It was built outside the official system, because the official system did not have that function. None of those people wanted to create a swamp. The data was born without a record and, when the question came, there was nowhere to look for the answer.

A warning is the mildest sanction in the law, and the documents we read are from the investigation stage. The press report on the decision describes the flaw differently, in another system; for what happened, follow the technical note.

## An entry gate produces a façade
The department chose a gate with a compulsory record. The first thing it should expect is that people will fill it in to get through.

Open data portals are a laboratory for this, because they publish their records. Sebastian Neumaier and colleagues measured more than 260 portals, with 1.1 million datasets. The file's address was valid in nearly all of them, and that makes sense: without it, publishing does not work. The contact for whoever answers for it had no valid email in about **60% of the portals** [@neumaier2016, p. 19]. The field the machine needs comes out right. The field another person needs comes out empty.

Demanding more fields does not mend it. Three things help more, in this lesson's view:

- **ask for few fields, and read some of them**: five records a month drawn at random, read by an outsider, with one question: "could I use this?";
- **refuse a record that repeats the table name**, with an automatic check;
- **show the use to whoever wrote it**: "your description was opened 43 times this month". That is the benefit going back to the person who paid.

The most serious sign that the gate has become too heavy is another: teams start storing things elsewhere. The parallel spreadsheet is the subject of [aula:planilha].

## Not everything that lasts a short time is a swamp
Those who fight swamps tend to want a record for everything. Real routine disagrees. Shrainik Jain and colleagues analysed years of use of a database service open to scientists at the University of Washington. Among the twelve most active people, the great majority of datasets were used over a span of less than ten days and never again, and some were used for years [@jain2016, p. 10-11].

At Google, a 2016 survey counted 26 billion datasets in the internal catalogue, with more than 5% of them deleted every day and almost as many created, a good part of them intermediate results with a short life [@halevy2016, p. 3]. Data that is born, serves and vanishes within a week is healthy. Demanding a record of it is like asking a rough draft for its birth certificate.

The same authors say that they began with a cautious clean-up of the catalogue itself, and that it bloated until they had to stop almost everything for days, on two occasions [@halevy2016, p. 8]. Even those who build the cure can create a swamp of records.

The department's rule for raw data, expire in 60 days unless somebody asks for it to stay, settles the common case. It reverses the default: **to vanish, nobody needs to do anything; to last, somebody has to speak**. The danger lies in the intermediate table promoted in silence, the draft that a report began to read. When something temporary gains a regular reader, it is time for a record.

## Those who pile things up sometimes work better
There is research on people who keep everything on their work computer, and it does not confirm the sermon. Changchun Gao and Chin-Cheh Yu ran three surveys of employees. Piling up more was linked to **better** performance, with an opposite effect through burnout [@gaoyu2025]. These are questionnaires in which people rate themselves, and correlation does not say what comes first. We read only the abstract.

Use the finding as a brake. Somebody who keeps five versions may be protecting themselves from a system that loses things, from a manager who changes their mind or from an audit that asks for proof. Before you demand tidiness, ask what the person is defending themselves against. If the private copy exists because the official table changes without warning, the fault is in the official one.

## Who loses with the clean-up, and who loses without it
**The person in the data** loses with the swamp, and was not invited to the meeting. The child on the transport list does not know that tmp_final_v3 exists. The order by reads, in the first-pass solution, leaves her for last. That is why the queue needs both questions: who reads it, and who could be harmed.

**Those who object** lose with the clear-out. What an institution considers worthless may be the only proof for somebody it treated badly. The public notice of disposal exists for this: it gives outsiders the chance to say "do not destroy it".

**Whoever documents** tends to be the person with the least power in the team, and the work shows up nowhere. If the half hour per table is not in somebody's plan, it will come out of the newest person's lunch break.

**Whoever inherits a giant collection** receives its defects magnified. Abeba Birhane and colleagues compared two versions of a collection of images and text gathered from the internet, with 400 million and 2 billion items, used to train models. Hateful content rose by almost 12% in the larger one, and models trained on it associated the faces of Black men and women with the word "criminal" more often [@birhane2023]. The authors use this lesson's word in their title: data swamps. Size does not dilute dirt.

::: debate Does the metaphor help or get in the way?
**For.** "Swamp" fits in a sentence, and the board gets it in ten seconds. It gave a name to a problem that technical reviewers admit has been treated more as a risk than as a task [@sawadogo2020, p. 22].

**Against.** The word blames the water. Those who sell cleaning like it, because it promises a "before and after". It hides that the build-up is a predictable result of who pays and who benefits. And a real swamp is a rich ecosystem, which many a city has regretted draining.

**This lesson's reading.** Use the word to open the conversation and drop it at the second meeting. From then on, talk in counts: how many tables with nobody responsible, how many reads covered, how many with data about people.
:::

## What the evidence supports today
| Claim | Status |
|---|---|
| Without a description, data is lost over time | Measured in scientific data: 516 articles, 20 years [@vines2014] |
| A large part of many stocks has nobody to answer for it | Measured in few places; varies a great deal with the unit |
| Idle time alone is a poor way to choose what to delete | Measured in personal files [@khan2021, p. 14]; this lesson's own sum for yearly tables |
| More than 60% of lakes fail | A consultancy estimate with no open method. Do not use it |
| A record on entry reduces the swamp | An argument and a model. We found no study comparing organisations with and without a gate |
| Buying a catalogue solves it | A study of 12 multinationals describes very different initiatives under one name and points to the lack of research on implementation [@labadie2020] |

The fifth row is the central choice of this lesson, and it is written down as what it is: a well-argued bet.

# agora
## A twelve-week plan for the old stock
The department's decision set aside one person for one day a week over three months. The plan fits in that. It is this lesson's proposal.

| Weeks | What to do | What to show at the end |
|---|---|---|
| 1 | Shut the gate: nothing new for general use without a record; raw data gets 60 days | The rule on one page |
| 2 | Draw 30 tables at random and answer the three questions | The proportion with nobody responsible, with its margin |
| 3 and 4 | Look for data about people by column name and by sample; restrict access the same day | How many were closed |
| 5 to 8 | Records for the most-read tables, with those who know, in half-hour conversations | Share of reads covered |
| 9 and 10 | Notice for the rest, with the question about yearly use | How many replied and what they said |
| 11 | Refuse reads on those nobody claimed | How many complaints came in |
| 12 | Archive with a date; take the list to the records committee or the area in charge | The list and who signed it |

Week 1 comes first because of the stock sum: clearing with the gate open is mopping with the tap running. Week 3 comes before week 5 because protecting people does not wait in the queue of reads.

The **notice** decides half the result. An example:

::: exemplo A notice that can be answered in one line
"Nair, the year_end table has not been read for 200 days. Does it serve something that happens once a year, or only if something goes wrong? Reply **yes, in such a month**; **no**; or **I do not know, ask so-and-so**. With no reply by 15 March, reading it will be blocked, and nothing will be deleted. Did we block something you use? Ring extension 210, and it is back within an hour."
:::

It asks about the calendar, accepts "I do not know", gives the date, separates blocking from deleting and shows the way back.

## How to say this at each table
The same swamp needs four sentences. The numbers come from the fictional case or from the sums in this lesson.

| With whom | What they fear | The sentence |
|---|---|---|
| Finance | Paying for something with no return | "Disk is cheap. The expensive part is two hours of every analyst who searches among five look-alike tables." |
| Data protection | A leak of something nobody knew was there | "Today I cannot say where pupils' addresses are. In 30 days I can, with a margin." |
| Teams | One more form | "It is seven lines, once, in a conversation. In return, people stop ringing you." |
| Management | A promise that is not kept | "In twelve weeks, the most-read tables will have somebody who answers for them. The rest shrinks slowly, and I will show you the curve." |

Do not promise "a clean lake". Promise the share of reads covered by a record, the share of the sample with nobody responsible and how many tables with data about people were closed. All three numbers may get worse in the first month, because you have started to look.

## When not to do this
**With fewer than about thirty tables,** an afternoon's conversation and a spreadsheet will do. **If the lake will be switched off in months,** protect the data about people, meet your retention duties and leave the rest undocumented. **If there is a lawsuit, audit or investigation under way,** suspend all erasure and talk to legal before touching anything. **If nobody has the power to keep the gate shut,** get that first.

## Exercises, from recognition to sums
The cases are fictional, and the numbers are invented.

::: exercicio 1. Four tables from the hospital pharmacy
Say what happens to each and which question is missing: (a) stock_batches, Dalva answers for it, "batches by expiry date", read yesterday; (b) recall_2023, nobody answers for it, "patients who received the recalled batch", idle for 700 days; (c) test_joao, nobody answers for it, no description, created 12 days ago; (d) expiry_backup, Dalva answers for it, "same as stock_batches", idle for 40 days.
:::

::: solucao
(a) It stays. (b) This is the trap. Two years without a read, no owner, and it is the only list of who must be called if the batch causes trouble again. Restrict access, because it is health data, and ask the clinical pharmacy and whoever is in charge of keeping medical records; do not archive it like the others. (c) Nothing to do: it is a recent draft and the raw data limit will take care of it. Ask João whether it holds patient data. (d) "Same as" is a claim to be checked: same origin, or similar content? If it really is a copy, it goes. If it is the only snapshot of the stock on a certain date, it is another document.

The 90-day rule would send (b) to the archive and ignore (d). Both decisions would be bad.
:::

::: exercicio 2. Is the record worth it?
Writing a record costs half an hour. Reconstructing costs six. The team loses people quickly: the chance that whoever knows is no longer there when the question comes is 40%. (a) Above what chance of being sought does the record pay off? (b) A raw dataset has a 5% chance of being sought. What should you do? (c) What changes if ten different people will reconstruct it, each on their own?
:::

::: solucao
(a) $0.5/(0.5+0.4\times 6)=0.5/2.9\approx 17\%$. (b) Do not write the full record. Origin and date, which the load records on its own, and a time limit. (c) The cost of waiting grows with the number of reconstructions. With ten, the lost part becomes $10\times 0.4\times 6=24$ hours, and the threshold falls to $0.5/24.5\approx 2\%$. So even the 5% in item (b) would justify the record. The lesson: **the number of readers who do not talk to one another** weighs more than the chance of being sought.
:::

::: exercicio 3. The clear-out and the gate
A town hall receives 25 tables a month, 40% with a record, and deals on its own with 5% of the undescribed stock each month. (a) Where is the stock heading? (b) A clear-out removes 200. How much of the advantage is left after a year? (c) A gate raises the share with a record to 80%. Where does the stock go? (d) The director can approve only one of the two. What do you ask her before answering?
:::

::: solucao
(a) $25\times 0.6\div 0.05=300$. (b) $200\times 0.95^{12}\approx 108$. (c) $25\times 0.2\div 0.05=100$. (d) The deadline and the reason. If there is an audit in four months, the clear-out wins. If the question is where we will be in three years, the gate wins, and the town hall will have peace without new clear-outs. A good answer warns that the 5% a month is the most fragile number: nobody has measured it, and it settles everything.
:::

::: exercicio 4. The half-yearly quarantine
A report is used every 182 days. The team looks at tables idle for more than 60 days and waits 45 after the notice. (a) What fraction of the half-yearly reports show themselves during the wait? (b) What wait would catch them all? (c) Which assumption behind the sum is the most fragile?
:::

::: solucao
(a) $45/(182-60)=45/122\approx 37\%$. (b) 122 days. (c) The one that the date of the clear-out has nothing to do with the report's calendar. Clear-outs happen in January and July, when things are quiet, and that is precisely when many half-yearly reports have recently been read or are about to be. The error can go either way. Asking about the calendar does away with the assumption.
:::

::: exercicio 5. What the sample allows you to say
In 1,200 tables without a record, you drew 100 and found no data about people. The manager wants to write "the stock contains no personal data". Correct the sentence and say what you would do next.
:::

::: solucao
$1-0.05^{1/100}\approx 3.0\%$; in 1,200, up to about 35. The sentence: "in 100 tables drawn at random we found no data about people; with 95% confidence, less than 3% of the stock has it". Next, a search by column name (id_number, name, address, birth) across all 1,200, which is cheap and finds what the draw does not. The two together fail in one case: a column called "notes", with free text. Look at the "notes" by hand.
:::

::: exercicio 6. Prove that the oldest is not the most dead
A stock holds abandoned tables, created on dates spread over the years, and living tables used once a year. Somebody proposes deleting "the most idle 10%". Show that, after a long period of build-up, this rule hardly touches the yearly ones, and explain why it may still be bad.
:::

::: solucao
A living yearly table never goes beyond 365 idle days, because it is read every 365. An abandoned one gathers days without limit. If more than 10% of the stock has been abandoned for more than a year, the most idle 10% all have more than 365 days, and no living yearly table is among them. The rule, then, is safe for **yearly** use.

It is still bad for two reasons. Some uses have no period: the list for the recalled batch, the evidence in a lawsuit, which only serve if something happens. Idle time does not tell them apart from neglect, however long you wait. And the rule does not look at who is in the data: the most dangerous table may be at 300 days. The result limits one kind of error and says nothing about the others.
:::

::: exercicio 7. Four schools, one table
The table complaints_2015 holds residents' complaints about a housing estate. The department that created it has been abolished. Nobody has read it for years. Say what Jenkinson, Schellenberg, Booms and Menne-Haritz would do, as this lesson sums them up, and what you would do.
:::

::: solucao
**Jenkinson:** the decision belonged to the producer, and the producer no longer exists; as it is not an identical copy, it is not destroyed. **Schellenberg:** the primary value ended with the department; the secondary one is high, because it proves what the residents said and when. It is kept. **Booms:** it matters to a group in society, and the criterion should be that of the time of the complaints. It is kept. **Menne-Haritz:** it depends on whether the same information exists elsewhere, for example in the case files.

All four agree on not deleting without looking, by different routes. A good answer notices that there is data about people, and that the reason for keeping it must be written down and access restricted. It also notices that "nobody has read it for years" carried no weight in any of the four.
:::

## A qualifying question: the railway that wants to delete everything by December
::: exercicio The case of the Linha Verde Company
Linha Verde runs urban trains and has a lake with 4,000 tables. The technology director wants to erase, by December, everything idle for more than 180 days. You received these facts:

1. 2,480 tables (62%) have nobody responsible. They take up 4% of the space and cost R\$ 900 a month.
2. Tables with a record receive 81% of the reads made by people.
3. A random sample of 150 tables with nobody responsible found 3 with passengers' CPF, the Brazilian taxpayer number.
4. The catalogue vendor shows a dashboard with "95% of tables described" after switching on automatic generation.
5. Operational safety says that accident investigations use telemetry from up to five years back and that "sometimes we go two years without opening any of it".
6. The team has three people, and one leaves in March.

Write an opinion of up to two pages with the recommendation, the price and what would make you change your mind.
:::

::: solucao A defensible answer, with comments
**The cost argument does not hold.** Nine hundred reais a month does not even pay for the hours spent discussing the plan. If saving money is the stated reason, the opinion should say so politely and ask what the real one is. It may be risk, and then the conversation changes.

**The risk is real and its size is uncertain.** Three in 150 is 2%, with a 95% interval from 0.4% to 5.7%. In the 2,480, somewhere between 10 and 142 tables with CPF, with 50 as the best guess. The first action is to find and close those, in weeks, without waiting for December. It does not depend on knowing what is idle.

**The 180-day rule catches the telemetry.** Fact 5 is the year-end table in a graver version: use without a period, conditional on an accident. Those tables leave the rule by subject, with operational safety answering for them, before any list. If the company is a public body or holds a concession, also check the duty to keep them and the archival authorisation.

**The 95% dashboard measures text, not description.** Draw 50 of the generated ones and give them to somebody in operations. If that person cannot say what one row is, the number is worth nothing. The 81% of reads covered tells you more.

**The March departure is the true deadline.** What that person knows vanishes on their date, and not in December. The first six weeks are conversations with them about the tables only they understand.

**Recommendation A:** gate shut now; CPF located and restricted within 30 days; conversations until March; notice with the calendar question and blocked reads in the second half of the year; thirteen months of archive before erasing. **Price:** the director will not have "everything deleted" in December. **Recommendation B:** the same, with a small, safe group erased in December, for example copies of known origin and intermediate results that can be rebuilt. It gives the director something visible. **What would change the recommendation:** proof of a leak in progress, which brings everything forward; or a court order to preserve, which suspends it.

**Marking criteria:** separates cost, risk and memory (2 points); uses the sample's interval (2); takes telemetry out by subject, not by date (2); doubts the 95% with a concrete test (1); deals with the March departure (2); gives the director something he can accept (1). Anyone who only writes "buy a catalogue" does not pass: there already is one.
:::

## A research project that fits in a semester
**Question.** Does asking about the calendar in the notice reduce regrets?

**Method.** In a stock with at least 400 idle tables, assign half at random to the ordinary notice ("it will be archived in 30 days") and half to the notice with the question about yearly use. Block, instead of deleting, in both groups.

**Main measure.** Requests to reopen within twelve months per hundred blocked tables. **Secondary:** response rate and time spent by those who reply.

**Unit of randomisation.** The person notified, and not the table: somebody who receives ten notices learns from the first.

**Threats.** One semester does not see the whole yearly cycle. Start counting requests in the semester and publish the full year later. People who lost a table may rebuild it in silence, without asking for it back; interview a sample. And a single organisation does not support a general conclusion.

**Ethics.** Nothing is deleted during the study. Tables with data about people stay out of the draw and are dealt with straight away.

# lembrar
## The current debate: a record on entry or a clever search later?
Two families of solution compete for the budget.

**Describe on entry.** Whoever knows writes it, once, with few fields. It is this lesson's choice. The price is friction, and the risk is a façade.

**Collect afterwards, asking nobody for anything.** The Google system described in 2016 was built that way on purpose: it observes datasets after they are created, without changing how teams work, and infers owner, schema and links [@halevy2016, p. 1, 3]. The price is uncertainty: the authors treat several of those pieces of information as guesses. And they keep a place for the description written by the owner, which serves as a sign of importance in search [@halevy2016, p. 5, 9].

**With language models,** the second family gained strength, because the machine now writes the sentence. The study of the columns shows how far: it does well with what is in the database and badly with what is in Caio's head [@wretblad2024, p. 6]. Mads Thomsen reached a similar conclusion in a master's dissertation at Aalborg University, with sensor data from a Danish water company: the best usability came from the middle path, part collected by the machine and part given by those who know the network [@thomsen2022, p. 6]. It was a prototype, assessed by its own author.

This lesson's reading is that the two families answer different questions. Automatic collection says **what is there**. The record says **what it means and who decides**. A lake with excellent search and no owners is a swamp with good lighting.

::: debate What if keeping everything is the right decision?
**For.** Disk costs little: in Stuttgart, the half of the accounts that nobody used took up 3.4% of the space [@schembera2019, p. 10-11]. The Moon tapes show that value may appear decades later, with a technology nobody foresaw. And deleting cannot be undone.

**Against.** Those who defend keeping everything look at the data and forget who is in it. Brazilian law orders personal data to be erased once processing ends, with exceptions [@lgpd, art. 16]. And mass buries: in 1922 Jenkinson already feared for the historian entombed under the manuscripts of his own sources [@guimaraes2018, p. 38].

**When each side is right.** For data with no people in it that cannot be made again, such as a river measurement or the recording of an event, keeping it with three lines of description is cheap and sensible. For data about people, the question is the purpose. For copies and results that can be recalculated, out they go. The "keep or delete" argument tends to be barren because it mixes all three.
:::

## Open questions
::: aberto Can we measure how much of a swamp a stock is?
Sawadogo and Darmont's review found no objective measure of the effectiveness of metadata systems [@sawadogo2020, p. 18], and Gahi's yardstick is declared unvalidated [@gahi2026, p. 5]. **Question:** do the six signs predict how long an outsider takes to find the right data? **Method:** in some twenty stocks, measure the signs and time people on real search tasks. **Data:** time, accuracy and giving up. **Threat:** those who agree to take part tend to have the tidiest stock.
:::

::: aberto Does an entry gate push data outside?
It is the second condition for reviewing the architecture in this lesson, and we found no measurement. **Question:** when the record becomes compulsory, how many new tables stop appearing because they went somewhere else? **Method:** compare teams that get the gate in different months. **Data:** entries to the lake, storage in personal folders, interviews. **Threat:** what went outside is, by its nature, hard to count.
:::

::: aberto How long does an organisation take to notice something missing?
The video case took 100 days in a company with many people watching [@cohngordon2020, p. 6]. **Question:** what is the distribution of that time in ordinary stocks? **Method:** record the date of the block and the date of the first complaint, for every blocked table. **Data:** the records themselves. **Threat:** the absence nobody notices does not enter the sum, and it is the one that matters most.
:::

::: aberto Does public disposal by notice work in digital form?
The notice assumes that somebody reads and understands the list. A listing of table names says nothing to a citizen. **Question:** do notices about digital documents receive any response? **Method:** gather notices published since 2020 and the replies. **Data:** official gazettes and freedom of information requests. **Threat:** the absence of a response may be agreement or ignorance.
:::

## What would make this lesson change its mind
Three results would change the central recommendation.

1. A study in which organisations with a gate and a record do **not** have data that is quicker to find than those without, after two years.
2. Models that get the meaning of columns such as "rep" right with no help, with a reliable warning when they do not know. The half hour per table would then stop paying for itself.
3. Evidence that a compulsory record doubles the data kept outside. The remedy would be feeding the disease.

What would not change are the sums: a yearly table fools the 90-day rule on three days out of four, and a clear-out without a gate undoes itself. They depend on their assumptions, which are written beside them.

## For Monday morning
1. **Turning off the tap comes before mopping.** Which tables came in this month without a record?
2. **Ask about the calendar** of whoever answers for each idle table.
3. **Block before you delete**, for longer than your organisation takes to notice something missing.
4. **Look for people in the data** before you look for savings.
5. **Talk to whoever is leaving.** Memory goes on that person's date, and not on the project's.

And one question to ask in front of any table with no name: if I send this away today, who will ring me, in which month, and what will I say?
