# ideia
## A collection of documents is a search system disguised as a book
You already know that the standard has two parts and that you enter through the question. What remains is to see why this is an architecture problem, and not one of tidying a shelf. Whoever writes a collection decides how knowledge is divided, which words serve as doors and what can change without disturbing the rest. Whoever reads it inherits those decisions.

::: definicao Four words that are not synonyms
**Standard**: a text that a body publishes as a common reference and versions. **Guide**: a text that directs the use of the standard in a situation. **Framework**: the structure of ideas the standard proposes. **Library**: the larger set in which the standard and the guides live alongside case studies, papers and reference cards. The definitions belong to this lesson, for practical use.
:::

In The Open Group's catalogue, the document reference already gives a clue. The standard is C220, classified as a technical standard [@c220]. The capabilities guide is G211, of type guide [@g211]. The introduction to the 10th Edition is W212, of type white paper [@w212]. The letter seems to indicate the type: C for standard, G for guide, W for paper. That is our inference from the record pages we opened, and not a rule we have read.

There is a surprise in those records. The series guides have the type "guide", and the page of the standard says that TOGAF **is divided into** Fundamental Content and Series Guides [@c220]. The same document is therefore a guide by its record and part of a standard by the parent page. For anyone who has to say "we follow the standard", that matters, and "Line by line" returns to the point.

## The same work has been a book, a book with categories and a collection
The current form is the fourth answer to an old question: how do you separate the essential from the accessory?

| Edition | How it said what was essential | Size |
|---|---|---|
| 9 (2009) | A model of categories: core, mandated, recommended and supporting | One volume |
| 9.1 (2011) | The categories were removed | 692 pages |
| 9.2 (2018) | A main text and, beside it, a library with what left it | 532 pages |
| 10th (2022) | Six fundamental documents and series guides | 1,779 pages, 550 in the Fundamental Content |

The categories of version 9 and their removal are reported by Kotusev, who cites the pages of both manuals [@kotusev2016, p. 4]. The sizes come from the same author [@kotusev2018novo, p. 1; @kotusev2023, p. 3]. They are his counts, made at launch, when there were 23 guides. The public page listed 26 on 26 December 2026 [@c220], so today's total is probably larger.

The sums are worth doing. From the version 9.2 book to the 10th Edition collection, the volume grew 3.3 times. Almost all of it came from the guides: $1779 - 550 = 1229$ pages, close to 53 per guide on average. The Fundamental Content stayed the size of the previous book. According to Kotusev's comparison, it is the previous book cut into six, with small adjustments, and at least 15 of the 23 guides already existed elsewhere on the site [@kotusev2023, p. 2].

```svg alt="Bars with the number of pages: 692 in version 9.1, 532 in 9.2, and in the 10th Edition 550 of Fundamental Content plus 1,229 of guides" legenda="Blue: main text, which hardly changed in size. Dashed: the series guides, responsible for almost all the growth."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="70" y="58" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">9.1</text><rect x="80" y="34" width="114" height="36" rx="4" fill="#6aaeff"/><text x="137.09" y="58" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">692</text><text x="70" y="120" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">9.2</text><rect x="80" y="96" width="88" height="36" rx="4" fill="#6aaeff"/><text x="123.89" y="120" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">532</text><text x="70" y="182" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">10th</text><rect x="80" y="158" width="91" height="36" rx="4" fill="#6aaeff"/><text x="125.375" y="182" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">550</text><rect x="171" y="158" width="203" height="36" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="272.1425" y="182" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">1229</text><text x="80" y="22" font-size="15" text-anchor="start" fill="#6aaeff">pages of main text</text><text x="290" y="142" font-size="15" text-anchor="middle" fill="#facc15">series guides</text><text x="200" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">counted by Kotusev, at launch</text></svg>
```

Two readings fit the same facts. For the critic, there was rearranging under a new name. For those who maintain the collection, gathering what was scattered and giving everything the same edition is already a service. The two agree on one practical point: **reading everything is no longer a reasonable plan**. At 20 pages an hour, 1,779 pages ask for 89 hours.

## Independent volumes are an idea the predecessor had already tried
TAFIM, the military set on which Version 1 of TOGAF was based, had eight volumes: overview, technical model, concepts, planning guide, guide for programme managers, security, adopted standards and screen style [@tafim1996, p. v]. And it carried an explicit rule for versions. The second digit changes when a volume is revised on its own. The first changes only when all of them come out together [@tafim1996, p. iv].

The rule settles a doubt that today's collection still raises: were these two documents written to work together? With "Volume 4, version 3.1" and "Volume 7, version 3.0", you know that both started from the same base and that one has moved. In the 10th Edition, the equivalent clue is the date on the record. The capabilities guide is dated 25 April 2022 and replaces an earlier one [@g211]. The practical guide to the ADM, which also belongs to the 2022 edition, has the date 29 March 2018 on its record [@g186]. Anyone reading the two side by side should expect seams.

## The division has a declared reason and a price
The official reason is clear: separating the stable base from the material on topics makes it possible to publish new things more often and to keep the fundamental part continuous [@lancamento2022]. It is the same reason that leads a team to separate a system's interface from the parts that change: isolating what varies.

The price is the same too. Parts that evolve separately may contradict each other, and someone has to look after the coherence between them. Kotusev points to a serious case, on the order of the phases, which you will see in "Break it on purpose". There is also a cost for the reader: the answer to a simple question may be in three documents, with three vocabularies.

| What the division improves | What it makes worse |
|---|---|
| Updating a topic without republishing everything | Knowing whether two texts agree |
| Taking 29 pages to the meeting, and not 1,779 | Finding out **which** 29 |
| Inviting specialists for each guide | Keeping a single vocabulary |
| Entering by topic | Seeing the whole |

## Four communities, four shelves
The form TOGAF took is not the only one possible. It is worth comparing with three neighbours that solved the same problem with opposite choices.

**The numbered series.** The technical documents of the internet, the RFCs, have a rule for the meeting of texts: when a new document updates or replaces another, this is written in the header, with the number of the old one [@rfc7322]. The TOGAF records carry part of that, a field saying what each document replaces. The RFC rule goes further, because it separates full replacement from partial update. RFC 2119, which you will meet in "Line by line", is from 1997. In 2017 RFC 8174 appeared to clarify one point in it, and the header of the new one declares which document it updates [@rfc8174]. Whoever reads the old one discovers the new one from its record page. The price is that the answer in force lies scattered across several numbers.

**The platform.** COBIT 7, ISACA's framework for IT governance, abandoned the idea of a document. The body itself says that it was a text of hundreds of pages, with separate mappings and materials, and that it is now a digital platform with five sections connected to each other, some of them for subscribers only [@cobit7]. Navigation improves, and a new difficulty appears: how do you cite a place on a screen that changes? The subject of the framework itself is in [aula:cobit].

**The consolidated act.** In law, bringing everything on a matter into a single text and repealing the earlier ones is the ideal written into statute. You will see the rules below.

| Form | Example | The reader gains | The reader loses |
|---|---|---|---|
| Collection of documents | TOGAF, 10th Edition | A short text per topic | The certainty that the texts agree |
| Numbered series with links | RFCs | Knowing what updates what | An answer in a single place |
| Platform | COBIT 7 | Paths between topics | A fixed text to cite and keep |
| Consolidated act | Brazilian statutes, as an ideal | One text that holds | Speed in changing one part |

The column of losses is this lesson's analysis. None of the forms wins on everything, because two wishes pull against each other: changing one part without touching the rest, and having the rest always agree with it. The question for your organisation is the same. Is your architecture manual a collection, a series, a platform or a consolidated act? Often it is a folder, which is none of the four.

## The law has already legislated on the same problem
Long before IT frameworks, another profession had to organise thousands of texts that command, change and cross each other. The Brazilian solution is in statute. **Complementary Law 95**, from 1998, says how laws should be written, amended and brought together. Four of its rules seem written for whoever maintains a corporate standard [@lc95]:

- **One subject, one law.** The same subject cannot be governed by more than one law, except when the later one complements a basic law and is tied to it by express reference (art. 7, IV).
- **The same idea, the same words.** When an idea is repeated, the words are repeated, without swapping in synonyms for the sake of style (art. 11, II, b).
- **Repeal by name.** The clause that repeals must list what is being repealed (art. 9).
- **Consolidation.** Texts on the same matter should be integrated into a single act, with formal repeal of those absorbed (art. 13, § 1).

And when two texts collide? Brazil's **Introductory Law to the Rules of Brazilian Law** answers: the later law repeals the earlier one when it says so, when it is incompatible with it or when it governs the whole matter. A law that only adds general or special provisions beside the existing ones neither repeals nor changes the earlier one (art. 2, §§ 1 and 2) [@lindb].

Compare that with a collection like TOGAF. It has the equivalent of the basic law and of the complementary laws. On the public page, we did not find the equivalent of the tie-breaking rule. That gap stops being a detail when two documents contradict each other, as you will see in "Break it on purpose".

::: limite How far the comparison goes
A law binds, and a standard adopted voluntarily guides. The law has courts to decide the collision; a collection of guides does not. And the existence of the rule does not guarantee the practice: the 1998 law orders consolidation, which does not prove that everything has been consolidated. What carries over is the list of questions: which text is the basic one, what complements what, what was repealed and with which word each idea is expressed. To interpret a real law, consult your lawyers.
:::

## The library around it is larger than the standard
Around the two parts there is the TOGAF Library. On 26 December 2026 its page showed 215 items, with filters by category: Fundamental Content, architecture styles, areas, use with other standards, sectors, practical application and historical [@biblioteca]. The same page describes another division, in four sections, running from the general to the specific: foundation documents, generic techniques, guidance by sector and cases from organisations. And it classifies each resource by its relation to the standard: dependent, when it cites exact points in it; supporting, when it guides its use; general, when it does not mention it [@biblioteca].

Notice what happened: three classification systems for the same stock, on the same page. Each answers a different question ("about what?", "how specific?", "how tied to the standard?"), and none answers yours, which is usually "what do I do on Monday?". That gap is the subject of the rest of the lesson.

What each fundamental document teaches is in the neighbouring lessons: the method in [aula:togaf], the cycles in [aula:iteracao], the artefacts in [aula:catalogos], the repository in [aula:repositorio] and governance in [aula:board]. Here the subject is the shelf.

# imagine
## Where the workshop helps and where it misleads
The bicycle workshop gets the essential point right: whoever works there enters through the fault, and not through the drawer. It also shows why the thin manuals are kept apart. The disc brake changes model every year, and the screwdriver does not.

It misleads on three points. **Drawers have borders.** A spanner is in one place only. An idea such as "risk" appears in the techniques, in a security guide and in governance, with meanings that are similar and not equal. **A tool does not disagree with its neighbour.** Two documents may disagree. **The noise of the brake speaks the drawer's language.** In the workshop, "brake" is the customer's word and the label's word. In your company, a person says "nobody knows who approves this", and the label says "architecture governance".

The third is the most expensive. Most of the work of finding the right guide happens before you open the drawer: it is translating the complaint.

# preveja
## What is known about searching in other people's texts
The question on the first pass, "how many documents to open?", assumes that the team gets the word right. Decades of study on searching show that this is the step that fails.

**Two people seldom choose the same word.** Furnas, Landauer, Gomez and Dumais asked people to name objects and actions in five areas. In every case, the chance of two people preferring the same term was below 20%. When access depends on the word chosen by a single designer, the simulations pointed to failure rates of 80% to 90% in many common situations. The way out they calculated was to accept unlimited aliases, with gains of several times [@furnas1987].

**People searching do not notice what they missed.** Blair and Maron evaluated a full-text search system with about 350,000 pages. It brought back less than 20% of the documents relevant to each search [@blair1985]. The system returned results, and nothing on the screen said that four out of five had been left out.

**The question changes on the way.** Marcia Bates showed that people do not make one search and receive one answer. They gather a piece here and another there, like someone picking berries in a wood, and each find changes the next question. The routes they use include following the references of a good text, going through a whole collection and looking at what is next to it on the shelf [@bates1989].

The three studies are from 1985 to 1989, and the tools have changed a great deal. Of the first two, we read only the abstracts. What remains is the mechanism: the distance between the word of the person asking and the word of the person who wrote.

## In architecture, even the same drawing changes its name
The problem is worse in this profession. Comparing architecture documents from 27 organisations, Kotusev warns that the titles were inconsistent and particular to each house, so much so that they could not serve as a basis for the comparison. He had to group them by content and use [@kotusev2019, p. 106].

Translate that to your team. If you look in the standard for the name your company gives to the document, the chance of not finding it is high, even when the subject is there. Before concluding "it does not exist", search by **what the document does**: who uses it, to decide what.

::: exemplo The three-word test
Choose a real question. Ask three people to write down, without talking, the word they would use to look for the answer. If all three match, your team has a common vocabulary on that subject. If three words come back, all three belong in the index, pointing to the same place. The test belongs to this lesson and is inspired by the result of Furnas and colleagues.
:::

# rodar
## Aliases are worth more than a better search
The first comparison is between two indexes of the same stock. One has only titles. The other adds **aliases**: words that your team uses. The titles belong to real guides in the series [@c220], some of them shortened. The aliases and the requests are made up.

The index has eight guides. Six requests have an answer in one of them, and the seventh has no answer in any. A request is found when the word appears in the text of the index.

| Word asked for | Guide that answers | Aliases of the guide | Titles only | With aliases |
|---|---|---|---|---|
| sprint | Applying the TOGAF ADM using Agile Sprints | scrum | found | found |
| journey | Value Streams | journey, stages, customer | not found | found |
| threat | Integrating Risk and Security | safety, threat, attack | not found | found |
| job | Architecture Skills Framework | job, competence, post | not found | found |
| maturity | Architecture Maturity Models | score, diagnosis | found | found |
| requirement | Business Scenarios | requirement, problem, story | not found | found |
| salary | none | none | not found | not found |

Repeat the test with your own index: one person reads the word aloud, and another looks for it on the sheet with a finger.

With titles, the search finds 2 of 6: the two words that happen to match the title. With one line of aliases per guide, it finds 6. The way of searching did not change. What changed was who wrote the label.

The figure of 6 out of 6 is too good, and it is honest to say why: we wrote the aliases knowing the requests. In real life, each search that fails should **become** a new alias. The index improves with its mistakes, as long as someone writes them down. The last row of the table matters as much as the others: for a subject that is not there, the answer is "not found".

## Six routes that do not pass through the search box
The index covers the case in which you have a word. Bates describes six strategies that people really use to find texts, and only one of them is searching by subject [@bates1989]. Applied to a collection like TOGAF, they become shortcuts. The right-hand column is ours.

| Strategy | In the collection |
|---|---|
| Follow the references of a good text, backwards | Open the guide that helped and see which fundamental parts it cites |
| See who cites the text, forwards | Look for the guides that cite that chapter of the Method |
| Go through a whole publication | Read only the 26 titles, once, from end to end |
| Look at what is next to it on the shelf | In the library, open the item's category, and not only the item |
| Search by subject in indexes | The index by question in this lesson |
| Search by author | Whoever wrote a useful guide usually has other texts |

The third row gives the best return for a beginner. Reading 26 titles takes two minutes and changes the questions a person knows how to ask. It is the difference between not finding something for lack of a word and not finding it because you did not know the drawer existed.

## How much is still to be found
"We looked and found nothing more" usually ends the search. You can do better. Ask two people to look **separately** for every document that touches on a topic, and compare the lists.

Suppose there are $N$ relevant documents, a number you do not know. The first person finds $a$. The second finds $b$. Both found $m$ in common. If the searches are independent, the fraction the second person catches of the first one's list should be similar to the fraction they catch of the total:

$$ \frac{m}{a} \approx \frac{b}{N} \qquad \Rightarrow \qquad \hat N = \frac{a\,b}{m} $$

It is the sum used to estimate how many fish live in a lake by marking some and fishing again. The technique has already been taken to the assessment of searches in literature reviews [@spoor1996].

| Situation | First person | Second person | In common | Seen in all | Estimated total | Missing |
|---|---|---|---|---|---|---|
| Similar lists | 9 | 8 | 7 | 9 + 8 − 7 = 10 | 72 ÷ 7 = 10.3 | 0.3 |
| Different lists | 9 | 8 | 3 | 9 + 8 − 3 = 14 | 72 ÷ 3 = 24 | 10 |
| Almost no repetition | 9 | 8 | 1 | 9 + 8 − 1 = 16 | 72 ÷ 1 = 72 | 56 |

In the three situations, each person found the same number of documents. What changes is the repetition. Very similar lists suggest that almost everything has been seen. Lists with almost no repetition are an alarm: what is missing is larger than what was seen.

```svg alt="Two overlapping circles inside a box. Six documents only in the first, three in both, five only in the second and an estimated ten outside both" legenda="Ana found 9, Bia found 8, and 3 are repeated. The smaller the yellow core, the larger the red part that nobody saw."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="10" y="30" width="380" height="196" rx="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><circle cx="150" cy="130" r="74" fill="#6aaeff" fill-opacity=".25" stroke="#6aaeff" stroke-width="3"/><circle cx="238" cy="130" r="74" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="3"/><text x="118" y="126" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="194" y="126" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">3</text><text x="272" y="126" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><text x="118" y="150" font-size="15" text-anchor="middle" fill="#6aaeff">only Ana</text><text x="194" y="150" font-size="15" text-anchor="middle" fill="#facc15">both</text><text x="272" y="150" font-size="15" text-anchor="middle" fill="#34d399">only Bia</text><text x="350" y="192" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">10?</text><text x="346" y="214" font-size="15" text-anchor="middle" fill="#fb8b8b">missing</text><text x="200" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">the box is everything there is</text><text x="200" y="254" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">9 × 8 ÷ 3 = 24</text></svg>
```

::: limite When the sum misleads
It assumes independent searches and documents that are equally likely to be found. Two people from the same team, with the same vocabulary, find the same things and miss the same difficult ones. In that case repetition is high and the total is **underestimated**. That is why the second person should come from another area. With a small $m$, one document more or fewer changes everything, so use the result as a warning, and not as a measurement.
:::

## In which order to open the guides
You have five candidate guides and want to spend few pages before finding the answer. Which one comes first? The table uses the number of pages from the public records of five guides: 130, 143, 46, 37 and 88 [@g184; @g186; @g20f; @g210; @g217]. The chances of each one holding the answer are made up, for the question "how do we do architecture together with agile teams?". They add up to 90%: there is a 10% chance that it is in none of them.

| Guide | Pages | Chance of holding the answer | Chance per page |
|---|---|---|---|
| G210 | 37 | 35% | 0.95% |
| G20F | 46 | 25% | 0.54% |
| G217 | 88 | 10% | 0.11% |
| G186 | 143 | 15% | 0.10% |
| G184 | 130 | 5% | 0.04% |

The average number of pages read is worked out like this: multiply the chance of each guide by the total pages read up to its end, and add up. The 10% in which none of them answers pays for the whole reading, 444 pages. In the order of the table, the running totals are 37, 83, 171, 314 and 444. The sum is 12.95 + 20.75 + 17.1 + 47.1 + 22.2 + 44.4 = 164.5, or about 165.

| How to order | Reading order | Pages, on average |
|---|---|---|
| By the reference of the guide | G184, G186, G20F, G210, G217 | 341 |
| From most to least likely | G210, G20F, G186, G217, G184 | 166 |
| By chance per page | G210, G20F, G217, G186, G184 | 165 |

Five guides can be read in 5 × 4 × 3 × 2 × 1 = 120 orders. We checked them all for this lesson, and none falls below 165.

Reading in the order of the references costs 341 pages on average. Starting with the most likely costs 166. The best possible rule divides the chance by the number of pages and saves one more. "Line by line" proves that this ratio is always the best.

The practical lesson lies in the size of the differences. Thinking for a minute about where the answer should be cuts the reading in half. Refining the sum after that yields almost nothing. Spend the minute; skip the decimal places.

## When opening the standard is not worth it at all
There is a question that comes before all the others: does consulting pay? Consulting is also a decision with a cost. Suppose that, without reading, the team makes the wrong choice with probability $e$, and that the mistake costs $K$ hours of rework. Reading costs $c$ hours and prevents the mistake with probability $p$, the chance that the text really has the answer and that it is understood. Reading pays when

$$ p\,e\,K > c $$

The three factors multiply, so any one of them close to zero brings the consultation down. With $e = 0.3$, $K = 80$ hours and $p = 0.5$, the expected value is 12 hours: reading for 3 hours is a good deal. If the decision can be undone in an afternoon, with $K = 4$, the value falls to 0.6 hour, and the best choice is to try and correct.

The sum changes the order of habits. Many teams consult the standard on small doubts, where the answer appears quickly, and decide from memory on the large ones, where looking would take work. That is the reverse of what the formula recommends. There is also a third option, asking a person: it usually has a smaller $c$ and an unknown $p$. The index serves both routes, because it keeps the name of whoever confirms.

The values are made up, and $e$ is the hardest to estimate: experienced teams tend to declare an $e$ that is too low. One way to measure it is to look at the last ten decisions of the same kind and count how many were redone.

## How often to review the index
The price of the index by question is maintaining it. The collection changes: new guides, corrections, changed titles. Reviewing every week is waste; never reviewing turns the index into a trap. There is a middle point that you can calculate.

Call $R$ the hours of a review, $\delta$ the number of relevant changes per year, $u$ the consultations per year and $h$ the hours lost in each consultation per change not yet recorded. If the review happens every $T$ years, the average backlog is $\delta T/2$ changes: zero right after the review, $\delta T$ right before the next. The annual cost is

$$ C(T) = \frac{R}{T} + \frac{u\,h\,\delta\,T}{2}, \qquad T^* = \sqrt{\frac{2R}{u\,h\,\delta}} $$

The best value comes from setting the derivative to zero, $-R/T^2 + uh\delta/2 = 0$. It has the same form as the classic problem of how much to stock at a time.

Suppose a review of 3 hours, 4 changes a year, 30 consultations a year and a quarter of an hour lost in each consultation per change not recorded. The sum for six months, for example, has two reviews a year, which add up to 6 hours, and an average backlog of 1 change, which costs 30 × 0.25 × 1 = 7.5 hours.

| Review every | Hours of review a year | Hours lost in consultations | Total a year |
|---|---|---|---|
| 1 month | 36 | 1.25 | 37.25 |
| 3 months | 12 | 3.75 | 15.75 |
| 6 months | 6 | 7.5 | 13.5 |
| 12 months | 3 | 15 | 18 |
| 24 months | 1.5 | 30 | 31.5 |

The formula for the best interval gives $\sqrt{6/30} \approx 0.447$ of a year, or 5.4 months.

With these made-up numbers, a review every five or six months costs least. More important is the shape of the curve: between 3 and 12 months the cost changes little, and the serious mistake lies at the ends. Notice too the role of $u$. An index consulted thirty times a year deserves care. As the consultations approach zero, the best interval grows without limit. It is the sum's way of saying: delete it.

# linhas
## What the public page lets you claim, sentence by sentence
Most people who cite TOGAF in a meeting have not opened the text. The public page of C220 is what almost anyone can check for free. Let us read it as you would read a contract: what each statement supports and what it does not [@c220].

| The page says that | You can conclude | You cannot conclude |
|---|---|---|
| Technical corrigendum 1 was applied in May 2025 | The text in force differs from the 2022 one | What changed: the page does not list it |
| The standard is divided into Fundamental Content and Series Guides | A series guide is part of the standard | That every guide binds anyone |
| The fundamental part gives core concepts and practices, and the guides advise on configuration | Configuring is expected | How to configure your case |
| Version 1, from 1995, was based on TAFIM | The lineage is declared | That today's content comes from there |
| It is the most prominent and reliable enterprise architecture standard | That the publisher claims so | That anyone independent has measured it |
| Non-members can download it under licence, for evaluation or commercial use | Reading requires registering and accepting terms | That copying passages to your intranet is allowed |

The fifth row deserves care. A sentence can be true as a fact about the speaker ("the publisher claims") and not count as a fact about the world. Mixing the two is the most common way for sales material to become a project premise.

## Citing without an edition is citing almost nothing
"According to TOGAF" is not a reference. The phrase may point to a book of 692 pages, another of 532 or a collection of almost 1,800, with different answers to the same question. A useful citation has five parts:

1. **Document**: which of the six, or which guide, with its reference when there is one, such as C220 or G184.
2. **Edition and correction**: 10th Edition, with or without the May 2025 corrigendum.
3. **Place**: chapter or section. The page changes with the format.
4. **Date consulted**: living collections change without changing their name.
5. **How you read it**: the text, the public page or someone who cites it.

The fifth part hardly ever appears and is the one that protects you most. This lesson, for example, should be cited as a reading of the public page and of authors who read the text.

The problem does not belong only to the world of companies. Simkin and Roychowdhury measured how much science cites without reading, with an elegant trick. They looked for typing errors in citations of a famous physics paper. If each author consulted the original, the errors would almost all be different. They found 196 citations with an error, and only 45 distinct errors: the most popular one was repeated 78 times. Whoever repeats another person's error copied the reference. Their model estimates that only about 20% of those who cite had consulted the original [@simkin2002, p. 1-3].

The number depends on the assumptions of the model, and "reading" there means, at the least, having gone to a reliable source. Even so, the trick works at home. Look in your organisation's documents for a sentence about TOGAF that is wrong. If the same error appears in five presentations, they have a common origin, and it is not the standard.

## Obligation needs a marked word
When someone says "TOGAF requires", ask with which word. Other communities have settled this rigorously. RFC 2119, used in internet standards, reserves words in capitals with a defined meaning: one for what is an absolute requirement, another for a recommendation with justified exceptions, another for a free option. And it recommends using them sparingly, only where the requirement prevents harm or ensures that different systems work together. The same text carries a warning made to measure for anyone adopting methods: these words should not impose a way of doing things that interoperation does not require [@rfc2119].

TOGAF 9 had something similar at another level: it marked **sections** as core, mandated, recommended or supporting. The ADM phases were among the essential ones, and without the mandated parts the framework would not be recognisable as TOGAF. Version 9.1 removed the model [@kotusev2016, p. 4].

The consequence is practical. Without that mark, "we adhere to TOGAF" no longer has a test. Kotusev sees in this a manoeuvre that makes any practice defensible. Another reading is possible: a method meant to be adapted does not go well with compulsory clauses. In both cases, the obligation will not come from the standard. If your organisation needs a rule, it has to write one, with a marked word, an owner and a date.

::: exemplo From vague phrase to verifiable rule
**Vague:** "Projects must follow TOGAF."

**Verifiable:** "Every project longer than 6 months records, before Phase F, the list of gaps between today and the target, in the repository's format. Who checks: architecture coordination, within 5 working days. Basis: gap analysis technique, ADM Techniques, 10th Edition. Valid until 30/06/2027."

The second can be met, breached and revoked. The example is fictional.
:::

## Pointing to a standard: which edition holds tomorrow?
An internal policy that says "in accordance with TOGAF" does what lawyers call a reference: it brings in a text from outside. A doubt then arises that hardly anyone remembers when signing. If the outside text changes, does the policy change with it?

The United States government answered in writing. When a federal regulation incorporates a publication by reference, only the approved edition holds, and future revisions are **not** included [@cfr51]. The rule protects those who must comply: nobody wakes up bound to something that was never examined. The cost appears over time, when the regulation points to a text that nobody uses any more.

| Type of reference | How it is written | Protects against | Fails when |
|---|---|---|---|
| Dated | "TOGAF 10th Edition, with the May 2025 corrigendum" | Change without examination | Nobody reviews it, and the edition ages |
| Open | "TOGAF, in the edition in force" | An expired text | An outside body changes your rule |
| Dated with a trigger | "10th Edition; review within 90 days of a new edition" | Both | Nobody is watching the trigger |

The third row is this lesson's suggestion. It accepts that the world changes and keeps the decision in house. The choice weighs more when the policy serves as evidence to an auditor or a regulator: there, the open reference leaves unanswered the question "what was in force on the day it happened?". In a real contract or regulation, it is the lawyers who write that sentence.

## The rule for the best reading order
The comparison in "Watch it unfold" suggested dividing the chance by the number of pages. The proof uses an exchange argument, common in ordering problems.

::: teorema Best inspection order
There are $n$ documents. Document $i$ has $c_i > 0$ pages and holds the answer with probability $p_i$. At most one of them holds it. They are read one at a time, in full, until the answer is found. The expected number of pages is smallest when the documents are read in decreasing order of $p_i / c_i$.
:::
::: demonstracao
Take any order and two neighbouring documents in it, $i$ followed by $j$. Let $S$ be the total of pages read before them. Swapping the two does not change the cost when the answer is in any other document, nor when it is in none.

In the order $i, j$, the terms of the two add up to $p_i(S + c_i) + p_j(S + c_i + c_j)$. In the order $j, i$, they add up to $p_j(S + c_j) + p_i(S + c_j + c_i)$. The first minus the second gives

$$ p_j\,c_i - p_i\,c_j $$

This value is less than or equal to zero exactly when $p_i/c_i \ge p_j/c_j$. So whenever a neighbour with a smaller ratio comes before one with a larger ratio, swapping them does no harm and, if the ratios differ, improves things. A finite number of swaps takes any order to the decreasing one, without ever raising the cost.
:::

The theorem also says what to do with the large manual: it should come first only if it is much more likely. A guide of 143 pages needs almost four times the chance of one of 37 to deserve the front. The fragile assumption is reading in full. Someone who uses the contents page and opens one chapter changes the $c_i$, and the large document with a good index is back in the race.

## How many agreements a collection has to keep
Why do large collections contradict themselves, even when written by careful people? Part of the answer is counting. With $n$ documents that may deal with the same subject, the number of pairs to check is

$$ \binom{n}{2} = \frac{n(n-1)}{2} $$

With 6 fundamental documents and 26 guides, there are 32 documents and **496 pairs**. Each new guide adds 32 checks, and not one.

The Brazilian rule in art. 7 changes the sum. If there is a basic text, and each complementary one deals with its own matter and refers to the basic one, you check the complementary ones against the basic one: 31 pairs, one per document. The effort grows in a straight line, and not with the square. The condition is hard: two complementary texts cannot deal with the same point without passing through the basic one. In the case of the order of the phases, three guides spoke about the subject on their own account.

::: exemplo The sum at your place
A company has 14 architecture documents: one manual, five policies and eight standards. That is $14 \times 13/2 = 91$ pairs. If each pair asked for 20 minutes of checking, it would take 30 hours per review. With the manual as the basic text and the rule "one subject, one owner", they fall to 13 pairs and little more than 4 hours. The 20 minutes are made up. The proportion does not depend on them.
:::

The sum also explains why stocks of documents age without anyone making a mistake. Whoever writes document 33 reads two or three of the earlier ones, which is reasonable, and leaves 29 or 30 pairs unchecked.

## When a common vocabulary catches on
The index with aliases accepts that each person speaks in their own way. A standard bets on the opposite: that everyone will come to use the same word. When is it worth insisting?

Think of a group in which each person talks to others at random. Using the standard's term with someone who also uses it yields a benefit $b$: nobody has to explain. Learning and remembering the term costs $c$, smaller than $b$. If a fraction $x$ of the group already uses it, a person gains $b\,x - c$ by adopting it. Adopting pays when

$$ x > \frac{c}{b} $$

The fraction $c/b$ is a watershed. Below it, those who adopted give up, and the term dies. Above it, those who had not adopted come to want it, and the term spreads by itself. Both endings, everyone or nobody, are stable.

Three consequences for anyone who wants to introduce a vocabulary:

- **Spreading it thin fails.** Training 10% of each area, with $c/b$ at 30%, leaves all of them below the watershed. Training one whole area creates a place where the term already pays.
- **Lowering the cost is worth as much as raising the benefit.** The alias beside the term, in the index, reduces $c$ for those who are arriving.
- **A term nobody uses after a year has sent a message.** Either it costs more than it yields, or the group never passed the watershed. Repeating the training without knowing which of the two it was means repeating the bet.

There is a hint that the benefit is real. In the survey by Nakakawa and colleagues with 70 architects, half reported the same communication problem: architecture is explained in an abstract way, and the words the others use do not mean the same to everyone [@nakakawa2013, p. 11].

The model belongs to this lesson and assumes random encounters, which organisations do not have: people talk far more within their own area. That strengthens the first consequence.

## A contradiction hidden in the drawing of the content
A tidy shelf does not guarantee tidy ideas. In 2010, Aurona Gerber, Paula Kotzé and Alta van der Merwe, in South Africa, translated into formal logic the **content metamodel** of TOGAF 9, the drawing that says which kinds of thing exist in an architecture and how they connect. The result: 52 concepts, 89 properties and a contradiction that cannot be seen with the naked eye [@gerber2010, p. 61-62].

The heart of the problem fits in three lines:

- Business architecture and application architecture are separate areas, and their components do not mix.
- "Business service" is a component of the first. "Information system service" is a component of the second.
- The manual says that the information system service **is a kind** of business service.

::: teorema The empty concept
If $X$ and $Y$ are sets with no common element, $B \subseteq X$, $S \subseteq Y$ and $S \subseteq B$, then $S$ is empty.
:::
::: demonstracao
Suppose there is some $s \in S$. From $S \subseteq Y$ we get $s \in Y$. From $S \subseteq B \subseteq X$ we get $s \in X$. Then $s$ is in both sets, which contradicts the hypothesis. So $S$ has no element at all.
:::

```svg alt="Two separate boxes, Business and Applications, each with a service inside. A dashed arrow says that the system service is a kind of business service" legenda="Follow the red arrow. If the system service is a business service, it would have to be in both boxes, which have nothing in common."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="10" y="14" width="184" height="150" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="206" y="14" width="184" height="150" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="38" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Business</text><text x="298" y="38" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Applications</text><rect x="26" y="72" width="152" height="60" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="102" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">business</text><text x="102" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">service</text><rect x="222" y="72" width="152" height="60" rx="8" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="298" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">system</text><text x="298" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">service</text><path d="M298 132V196H102V142" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M102 133l-7 13h14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M298 132V196H102V142"/></circle><text x="200" y="218" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">is a kind of</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">but the two areas do not mix</text></svg>
```

Taken to the letter, the drawing forbade any information system service from existing. Nobody works like that: each team ignores one of the three sentences without noticing. The danger, the authors say, is that different teams will ignore different sentences, and their models will stop talking to each other [@gerber2010, p. 62]. They solved it by replacing "is a kind of" with "realises" [@gerber2010, p. 60].

Two cautions apply here. The separation between the areas was read in the drawing by the authors, who made it explicit; the manual does not state it in those terms. And the finding is about version 9. We did not check whether the 10th Edition corrected the point. The method, though, is always useful: before adopting a metamodel, write down the three sentences it implies about one same object and see whether they can be true together.

## Where each kind of question lives
The table gathers the 26 guides by question. The grouping is ours; the titles, in short form, are from the public page [@c220].

| If the question is | Start with | Series guides that may help |
|---|---|---|
| How do I run the work? | Method, Applying the ADM | Practitioners' Approach; Agile Sprints; Enterprise Agility; Project Management |
| What does the business do, and for whom? | Techniques | Business Models; Business Capabilities; Capability Planning; Value Streams; `Organization Mapping`; Business Scenarios |
| Which information matters? | Content | Information Mapping; Customer Master Data; Metadata; Business Intelligence |
| Who decides, and are we ready? | Capability and Governance | Leader's Guide; Maturity Models; Skills Framework; Roles and Skills |
| And risk, security and environment? | Techniques, Governance | Risk and Security; Sustainable Information Systems |
| Can I start from something ready-made? | Content | Digital Business Reference Model; Government Reference Model; Selecting Building Blocks; Microservices |
| And digital? | Introduction | Digital Enterprise; Digital Technology Adoption |

That is 4, 6, 4, 4, 2, 4 and 2 guides: 26 in all. Check the list on the page before using it, because it grows.

# quebre
## Two parts of the same standard contradict each other
The most instructive case in the 10th Edition is not a subject that is missing. It is a subject that appears several times with opposite answers. Kotusev compared the texts and recorded what each one says about the order of the ADM phases [@kotusev2023, p. 2-3]:

| Document | What it says, in short |
|---|---|
| Introduction, in the Fundamental Content | The ADM gives a tested and repeatable process |
| Method, in the Fundamental Content | It defines a recommended sequence of phases and steps |
| Practical guide to the ADM | It should not be understood as a process model |
| Guide for leaders of the capability | It is not a linear model |
| Agility guide | The phases need not follow the sequence |

Whoever opens only the second document will come away with a calendar. Whoever opens only the fifth will come away with none. Both will say, rightly, that they are following TOGAF.

Kotusev treats the contradiction as proof that the edition is window dressing. He is a declared critic, and the text is an opinion piece. The quotations, however, carry page numbers, and anyone with access can check them. There is a less dramatic explanation that is no better for the reader: the collection brings together texts from different years and authors without a rule of precedence that the public page shows.

**What to do.** When two documents disagree, your organisation decides and writes it down: "For the order of the phases, we follow this guide, in this edition, for this reason". One line. Silence leaves the decision to whoever speaks loudest in the meeting.

## Each director brought a guide
At a fictional grain port, Evandro runs the works in the yard and Selma runs digital services. The harvest is five weeks away. Selma's team wants the booking of lorry slots live in three. Evandro demands a finished and signed technology architecture before any change that touches the yard.

Both open the same collection. He quotes the method document, which carries a recommended sequence. She quotes the agility guide, in which the phases need not follow the sequence [@kotusev2023, p. 2-3]. Both quotations exist, as the table above showed. And both turn to Iracema, the principal architect, who maintains the index: "what does TOGAF say?".

It is a flattering question. Answering it makes Iracema the judge of the yard.

### What each one is protecting
Two years ago, a change in the weighbridge system stopped entry for nine hours, with 140 lorries on the road. Evandro answered the telephone that night. When he says "phase D", he means "never again".

Selma receives another kind of message. Drivers sleep in the queue, with no toilet, because nobody knows when they will be called. To her, five weeks of documents are five weeks of people on the hard shoulder.

Neither of them wants to discuss the order of the phases. The guide came into the conversation as ammunition.

### Those who choose the forum, and the forum that gets itself chosen
The anthropology of law knows this scene. In the 1970s, Keebet von Benda-Beckmann studied a dispute over a fishpond in a village in Sumatra. There were state courts, customary authorities, neighbourhood leaders. People took the case to the body where they hoped to win. She also noticed the opposite movement: the bodies use the disputes for their own political ends. Christian Lund, rereading the work forty years later, draws the consequence: whoever recognises a right is, in the same act, recognised as the one who can recognise it. Authority grows with the cases it receives [@lund2021, p. 414-416].

We read Lund's essay, not the original article. A village with several bodies of law is not a company with several guides. But the question serves Iracema: **who gains if I answer?** The architecture team does. It becomes the place where directors go to fight, and the next conflict arrives ready-made, with the quotation underlined.

### The answer that handed back the chair
"The collection supports both of you. It is not going to choose for you, and I am not going to pretend that it did. The question is a different one: if the yard stops at ten at night, who answers, and how many minutes does it take to go back to how things were?"

Selma thought it took twenty minutes, and had never tested it. Evandro asked whether they could use one gate only, out of the four. Within an hour there was an agreement: one gate, at night, with the way back rehearsed first. And a line in the index, in the form this lesson asks for:

*Order of the phases. A change that can be undone in under 30 minutes, with the way back rehearsed: follow the agility guide. A change that touches the weighbridge or the ship loader: follow the sequence in the method. Reason: what costs dearly is stopping the yard. Signed by Evandro and Selma, on 4 March.*

Notice who signs. If it were Iracema, the rule would be an opinion from architecture, and the first director to be contradicted would look for another interpreter.

**The price.** Three gates went without slot booking during the harvest. Evandro accepted a risk he would rather not have. And Iracema gave up an authority that was offered to her free of charge. The following month, a similar doubt was settled without her, by a criterion she thinks is worse.

::: exercicio Two quotations, one fight
The purchasing area quotes a guide on ready-made building blocks to demand a product from the market. The data team quotes another, from the same collection, to ask for a model of its own. They ask you who read it correctly. Write the answer in up to five sentences, and the line you would propose for the index.
:::
::: solucao
One version: "You both read it correctly, and the guides were not written to decide between you. Purchasing, what happened the last time we built it ourselves? Data, what can the market product not hold? I suggest we decide by what costs most to replace later. Write the rule together, and I will record it." Line: "Ready-made block when the data can be taken out whole within a month; our own model when it cannot. Signed by Purchasing and Data."

**Marking, from 0 to 5.** Says honestly that the texts allow both readings (1). Asks what each side fears, instead of comparing quotations (2). Proposes a criterion that is not the name of a guide (1). The parties sign, and not the person who maintains the index (1). Picking a winner by the date of the document, without asking anything, earns 1 at most.
:::

**One step up.** A principal counts the disputes that arrive with a quotation attached, and reads a rise as a warning: the index may have become a court. A chief executive recognises a gap of his own there. He gave Evandro the target of not stopping the yard and Selma the target of ending the queue, and did not say which gives way when the two meet. The guide was called in to decide what senior management had left blank.

## Two independent studies ran into the same wall
Kotusev might be picking a quarrel. It is worth looking for people who read the text for another purpose and tripped over it.

At the National University of Colombia, David Chaverra Múnera and Fernán Villa tried to describe the first two parts of the ADM, from version 9.2, in a formal language for methods. They like TOGAF, which they call well documented and widespread. Even so, they recorded three obstacles: the same deliverable defined in more than one place, with different requirements; activities that do not say which deliverable they serve; and steps that are sometimes tasks and sometimes only information, without a controlled vocabulary, which opens room for personal interpretation [@munera2019, p. 5]. It is a working paper, without peer review, and covers few phases.

In Rio de Janeiro, Gabriel Chequer linked the activities of the ADM to those of the Brazilian guide to IT planning. When he asked other people to make the same links, he got different ones. He concludes that the result depends considerably on who does it and that a common terminology would reduce the discrepancy [@chequer2013, p. 94].

Put the two findings together with Gerber's, in "Line by line". Three teams, in three countries, with three purposes, had to **decide** what the text meant before using it. That does not condemn the standard. It shows that reading TOGAF includes choosing, and that choices nobody writes down become silent divergence between teams.

## Medicine shows where too much guidance leads
Guides that pile up are a known problem in hospitals. In 2005, Allen and Harkins published in The Lancet the sum for one 24-hour shift. A recent review reports it like this: 18 people admitted, 44 diagnoses, 3,679 pages of national guidelines relevant to their immediate care, about 122 hours of reading [@ratnani2023]. Each guide may have been excellent. The whole was impossible to follow for someone with the person in front of them.

We read the review's account, and not the original letter. The order of magnitude, however, speaks to ours: the 1,779 pages of TOGAF would ask for 89 hours at a similar pace, before adding COBIT, BIAN, ITIL and the regulator's rules.

The comparison teaches where responsibility lives. Whoever publishes each guide answers for its quality. **Nobody answers for the sum**, unless the organisation adopting them names someone. The index by question is the modest version of that post. A useful rule: before adopting a new document, say which one goes, or why the sum still fits in the time of those who will use it.

## When a government copies the shelf and adapts it
Adopting the standard as it is is one option. Another is to create a version of your own from it. Governments have done so several times, and the trail helps us think.

**South Africa** built a framework for the whole of government from TOGAF 9. The article by Gerber and colleagues, written in the country, presents it as the first formal adoption, with adaptation, by a public sector [@gerber2010, p. 57]. **Bahrain** created its own in 2012, also based on TOGAF, aligned with a long-term economic plan, and the Brazilian study that reports the case counts it among the successful adoptions [@vilela2023]. **India** has a national framework based on TOGAF, used in the freight area of its railways, according to the description published by the publisher itself [@casos]. **Brazil** prepared FACIN with references from several countries and, when the authors were writing, its pages no longer opened [@vilela2023].

Notice who tells each story: researchers from the country, a study by third parties, the publisher of the standard, authors who searched and did not find. For none of the four do we have an independent measurement of results. What the comparison lets you see is the **permanent cost** of the copy. A version of your own gains the words and the laws of the place. In exchange, each new edition of the original asks again: do we take it in? Whoever answers needs a post, a budget and a mandate. In the Brazilian case, what was missing was precisely the backing of senior administration, in the authors' reading.

The choice exists on a smaller scale. "Our TOGAF", in a company, is an adapted copy. Before creating it, answer in writing who will revise it when the next edition comes out. If the answer is nobody, prefer to point to the original and note only the differences: the list of differences is short, and a whole copy ages as a whole.

## The lists are longer than the use
Architecture Content brings lists of artefacts: catalogues, matrices and diagrams that a team can produce. Popular sources recommend from 30 to 80 of them [@kotusev2019, p. 103]. What do organisations really use?

Kotusev identified 288 artefacts in 27 organisations, close to 10.7 in each. Twenty-one were unique; the other 267 fitted into 24 types, each present in at least three places [@kotusev2019, p. 106]. The overlap with the published lists was small, and no artefact in matrix form, among those recommended by the literature compared, was found in use [@kotusev2019, p. 109].

The limits are in the article itself: 24 of the 27 organisations are Australian, and almost all the interviews were with people who make architecture, and not with those who consume it [@kotusev2019, p. 114]. A matrix may be useful in another country or in a regulated sector. The data supports an attitude, and not a ban: **treat the list as a menu, and ask of each item the name of the person who will use it to decide**. The lesson [aula:catalogos] carries on from here.

## What was true in 2016 may not be in 2026
In 2016 Kotusev pointed to a serious gap: the business capability map, widely used in the practice he observed, was not even mentioned in the manual of about 700 pages [@kotusev2016, p. 3]. Today there is a series guide on that alone, in its second version, with 29 pages, published in 2022 [@g211].

The criticism rested on a text that changed. That does not make it false about the text of the time. It makes the sentence "TOGAF does not talk about capabilities" false when spoken today. The same holds in the other direction: praise for version 9 does not transfer to the 10th. The lesson goes beyond TOGAF: **a claim about a living document needs the edition, or it goes out of date without warning**.

## Even systematic reviews mix up the drawers
In 2025 a systematic review of 116 studies on enterprise architecture in small and medium-sized companies concluded that frameworks such as TOGAF and Zachman help to align IT and business, and that TOGAF's complexity can hinder adoption. When classifying the frameworks it found, however, it places ITIL as the most used enterprise architecture framework, ahead of TOGAF [@pingilili2025].

ITIL deals with IT service management. Counting it as an architecture framework changes the result of any table of "the most used". The slip shows that a label does not replace reading, even in a study with a protocol. When you read "so many per cent use framework Y", look for two things: what the study counted as a framework and what it counted as using.

## Twenty-two case studies, and what they lack
An old criticism said that The Open Group offered no documented examples [@kotusev2018, p. 336]. The library listed 22 items in its case study category on 26 December 2026 [@casos]. The criticism, put that way, has also gone out of date.

Read the descriptions on the first page of the list with the eye of the previous lesson. One item is the translation of a **fictional** case, made to teach a notation. Another presents the platform of a company that sells an architecture tool. Another derives from an entry for an award run by the publisher itself. Several describe what was designed and adopted. None of the descriptions we read announces a measurement before and another after [@casos].

We read the descriptions, and not the documents, which may contain more. Even so, there is a known bias at the origin: whoever writes a case for the publisher of the method is almost always someone who succeeded and wants to tell the story. The missing cases are the ones that would teach most, the abandoned ones.

```svg alt="Staircase of five steps, from the widest at the bottom to the narrowest at the top: declaration, design, construction, measurement before and after, comparison with those who did not use it" legenda="Climb from the bottom. Each step proves more than the one before. The case descriptions we read stop at the second or third."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="240" width="370" height="46" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="26" y="260" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="700">Someone says they use it</text><text x="26" y="278" font-size="15" text-anchor="start" fill="#a9b7c6">a list of user companies</text><rect x="14" y="186" width="324" height="46" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="206" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">A case describes the design</text><text x="26" y="224" font-size="15" text-anchor="start" fill="#a9b7c6">what was planned</text><rect x="14" y="132" width="278" height="46" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="152" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">The design was built</text><text x="26" y="170" font-size="15" text-anchor="start" fill="#a9b7c6">what was delivered</text><rect x="14" y="78" width="232" height="46" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="26" y="98" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">The measure rose later</text><text x="26" y="116" font-size="15" text-anchor="start" fill="#a9b7c6">before and after</text><rect x="14" y="24" width="186" height="46" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="26" y="44" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">It beat the group</text><text x="26" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">without the method</text></svg>
```

## The door has a lock, and it does not weigh the same on everyone
The full text can be downloaded for evaluation, with registration and a licence, and there are a commercial licence and a paid personal edition [@c220]. The pages that show the text of the standard asked for a login when we visited them on 26 December 2026.

It is a legitimate business model, and it creates effects worth seeing. Students and small teams end up reading summaries by third parties, sometimes of old editions. Researchers cite what they can open, and this lesson is an example. Language filters too: the vocabulary is born in English, and each company that improvises a translation creates more aliases. And the market for courses and certificates lives off the distance between the text and those who need it. Kotusev, in his own tone, argues that a confusing text sells more explanation [@kotusev2023, p. 5].

What you can do: record the organisation's licence in a single place, secure access for whoever maintains the index, write the index in your team's language with the original term beside it, and never copy passages to the intranet without checking the licence. Questions of copyright are for the lawyers.

## A certificate proves that someone found the drawers
An exam on a standard measures, before anything else, whether a person knows its vocabulary and structure. It is a useful signal for one thing: they can navigate. The signal does not reach others: whether they translate a complaint into a question, whether they decide with incomplete data, whether they persuade a board. At the Australian university studied by Kotusev, most of the architects were certified, and the organisation hardly used the method [@kotusev2018, p. 328 and 334].

Weisman, who teaches the discipline, compares the doors of entry. In Canada, practising engineering takes four or five years of university and four of supervised experience. In enterprise architecture, he says, a four-day course in one method already lets a person use the title [@weisman2019, p. 176]. He sees in this a problem of professional competence. Someone who studies professions would ask a second question: who benefits from the door being narrow or wide? A high barrier protects those who hire and also protects those who are already in.

Requiring the certificate for hiring has a hidden cost: it excludes people who learned by doing and could not pay for a course and an exam. If the post calls for navigating the standard, a better test fits in twenty minutes: hand over a real question and the public page, and ask for the path.

# agora
## The one-page index, filled in
This is the template that the lesson's decision proposes. The Banco Alameda data are fictional; the names of documents are from the public page.

| Question, in the team's words | Aliases | Where to read | Edition | Read as | Who confirms |
|---|---|---|---|---|---|
| What is missing between today and the target? | difference, gap, hole | ADM Techniques, gap analysis | 10th | Text | Lia |
| Who accepts a departure? | exception, waiver | Capability and Governance, compliance | 10th | Text | Caio |
| Where should the decision be kept? | minutes, record, ADR | Architecture Content, repository | 10th | Text | Lia |
| How do we map what the bank does? | capability, function | Business Capabilities guide, Version 2 (G211) | 2022 | Public page | Caio |
| How do we work out salaries? | payroll | Not found in the titles on 26/12/2026 | 10th | Public page | HR |

In the footer, four lines, taken from the rules the law uses for the same purpose: which text is the basic one; what complements it; what no longer holds, with name and date; and the tie-breaker ("when two documents disagree, what is noted here holds, with the reason"). Add the date of the last review and of the next.

The last row of the table is worth as much as the others. It saves the next person from repeating an empty search, and it has a date because it may stop being true.

**When not to make an index.** If the team has a single question, ask someone who knows. If nobody will maintain it, an expired list costs more than none. If the organisation uses another method as its reference, index that one.

## A forty-minute routine for a new question
1. **Write down the complaint** in the words of whoever brought it, without correcting. Three minutes.
2. **Collect three words** from three people in different areas. Five minutes.
3. **Translate** into a term from the standard, using the introduction and the glossary of your edition. Five minutes.
4. **Choose the order** of reading: high chance and few pages first. Two minutes.
5. **Read through the contents page** and open one chapter. Twenty minutes. If the question changes on the way, as Bates showed it does [@bates1989], go back to step 1.
6. **Note** in the index what you found or did not find, with edition, place and date. Five minutes.

The times are a suggestion from this lesson, with no study to support them. Their use is to impose an end: after forty minutes without an answer, the doubt becomes a question for a person, and not more reading.

## A guide's record page, filled in with what the page gives
Before opening a guide of 143 pages, five minutes on the public record avoid the wrong reading. The example uses the practical guide to the ADM, code G186 [@g186]. What comes from the page is in the middle column; the right-hand one is ours.

| Field | What the page says | What that changes for you |
|---|---|---|
| For whom | For the practitioner: whoever develops, maintains and uses the architecture | If you lead the creation of the area, the right guide is another, G184 [@g184] |
| Relation to the standard | Companion to the framework, to bring generic concepts to life | Read the concept in the fundamental part first |
| Date | 29 March 2018 | Earlier than the 2022 edition; check what it cites |
| Replaces | A guide called World-Class EA | If your team has that one, retire it |
| Length | 143 pages | Read through the contents page; it is not an afternoon's reading |

The most useful field is usually the first. The G184 record says it was written for whoever leads the creation or evolution of the architecture capability. They are two books on the same cycle for two different people, and the title alone does not make that clear.

## Exercises
::: exercicio 1. Translate the complaint
For each sentence, write the standard's term and the document to start with. (a) "Every directorate has a different name for the same thing." (b) "The project ended and nobody checked whether it came out as designed." (c) "We always start with the tool." (d) "How many people do we need to do architecture here?"
:::
::: solucao
(a) Common vocabulary and concepts: Introduction; for the information itself, the Information Mapping guide. (b) Compliance: Capability and Governance, and Phase G in the Method. (c) Principles and the order of the questions: Techniques, on principles, and Method, in Phases A and B. (d) Architecture capability: Capability and Governance, with the guide for leaders and the one on roles and skills.

More than one path is acceptable. What is assessed is the translation: the answer should show the term in the middle, between the complaint and the drawer.
:::

::: exercicio 2. Find the citation error
"According to TOGAF (The Open Group), the capability map is not part of the standard, which has 692 pages." What is missing and what is out of date?
:::
::: solucao
The edition, the date consulted and the place are missing. The figure 692 is from version 9.1, of 2011. The absence of the capability map was observed in a manual of that generation [@kotusev2016, p. 3]. In the 10th Edition there is a series guide on the topic, and the public page declares that the guides are part of the standard [@c220]. The sentence mixes an old truth with a false present.
:::

::: exercicio 3. Count what was not seen
Two people look, separately, for documents in the organisation that discuss supplier risk. Ana, from audit, finds 12. Rui, from IT, finds 15. Five appear on both lists. How many are there, as an estimate? What would you do with the result? And if Ana and Rui were from the same team?
:::
::: solucao
$\hat N = 12 \times 15 / 5 = 36$. They have seen $12 + 15 - 5 = 22$. About 14 would be missing.

The number says that stopping now would be early. A third search, by someone from purchasing or legal, is worth more than repeating Ana's. If the two were from the same team, repetition would be higher because they share a vocabulary, the estimate would fall and would give false security. In both cases, 36 is a warning: with only five repeats, one more would take the estimate to 30, and one fewer to 45.
:::

::: exercicio 4. The order of reading
Three documents may answer a question: X, with 200 pages and a 50% chance; Y, with 40 pages and 20%; Z, with 30 pages and 10%. In which order should you read them? And if X has a contents page that reduces the reading to 60 pages?
:::
::: solucao
The ratios are 0.0025 for X, 0.005 for Y and 0.0033 for Z. The order is Y, Z, X, although X is the most likely. With the contents page, X goes to 0.0083 and moves to the front: X, Y, Z. A good contents page is worth a cut in pages.
:::

::: exercicio 5. The contradiction at your place
Choose two documents from your organisation that deal with the same subject. Write down the strongest sentence each one states and check whether both can be true together. If they cannot, propose the rule of precedence in one line.
:::
::: solucao
There is no single answer. A good submission gives both sentences with place and date, shows the concrete case in which they collide (an object that would have to be on both sides, as in the proof of the empty concept) and says who has the authority to decide. "The most recent holds" is a defensible rule; "whatever each person understands holds" is not a rule.

An excellent submission notes that "the most recent holds" also fails when the new text only adds a special case. That is why Brazilian law separated the two situations [@lindb].
:::

## A qualifying question: the auditors ask for TOGAF
Banco Alameda, a fictional bank, received three documents in one week.

- **Internal audit** writes: "The 2017 policy requires adherence to TOGAF 9.1. We request evidence of adherence within 30 days."
- **A consultancy** proposes, for a high fee, "full alignment to the 10th Edition, with all 26 guides, in 9 months".
- **The head of architecture** says that the team uses four artefacts, has no recorded licence and that half of the people learned from version 9 handouts.

**Question.** Write the answer to audit, the decision on the proposal and what changes in the policy. Defend it against someone who would say that the safest thing is to buy everything.

::: solucao Commentary and criteria
One answer that can be defended, among others:

**To audit.** Tell the truth first: the policy points to an edition that is not the one in force, and adherence to it has no test in the text itself, because the marking of compulsory parts was removed in 9.1 [@kotusev2016, p. 4]. Then hand over what can be verified: the four artefacts, the decisions each one supported in the last twelve months and the gaps. Propose that the question become "which risks does this policy control, and with what evidence?". The answer has to recognise that audit is right on one point: a policy nobody follows is a problem, even if its target is a poor one.

**To the consultancy.** Turn down the package. No risk was tied to any guide, and the public page describes the guides as advice for configuring the fundamental part, and not as a list to comply with [@c220]. A possible counter-proposal: a short piece of work on the two questions the team cannot answer alone.

**In the policy.** Replace "adherence to TOGAF 9.1" with rules of your own, with a marked word, an owner, a date and a reference to the edition as a **source**, and not as an obligation. Put the licence in order. Plan a review.

**Against "the safest thing is to buy everything".** Nine months of alignment produce documents and postpone the question about risks. If a regulator or contract demands the framework by name, the sum changes, and the lawyers have to read the demand. The question does not say so, and a good answer asks.

| Criterion | Insufficient | Good | Excellent |
|---|---|---|---|
| Honesty | Promises adherence | Admits the gap | Admits it and shows why the test does not exist |
| Use of sources | "TOGAF requires" | Cites the edition | Distinguishes what was read from what was heard |
| Decision | Accepts or refuses without a reason | Refuses with a reason | Says what would make it accept |
| People | Blames those who studied from handouts | Provides access | Provides access, time and aliases in the index |
:::

## A research project that fits in a master's degree
**Question.** With an index by question and aliases, do people find the right document more often, and in less time, than with the official contents pages?

**Method.** An experiment with random allocation: 40 to 60 participants, two groups, ten real questions gathered from teams that do not take part. One group uses titles and contents pages. The other uses the index. Each person names a document and a chapter.

**Data.** Correctness against an answer key made by two independent people, time, and the confidence the person declares. Crossing confidence with correctness tests whether those who are wrong notice it.

**Threats.** Whoever writes the aliases must not know the questions, or the result repeats itself by construction, as in the comparison in "Watch it unfold". Students are not practising architects. Access to the text depends on a licence, which has to be obtained first.

**A first step without an experiment.** Repeat Chequer's task with more people and measure the agreement between them. He saw the divergence and left the hypothesis for future work [@chequer2013, p. 94]. A number for that agreement would already be a contribution.

# lembrar
## What is being debated
**Did dividing it help?** The publisher says that the modular structure makes navigation simpler [@lancamento2022]. Kotusev replies that the text became three times larger and harder to understand [@kotusev2023, p. 3-4]. Nobody, in our search, has measured it. Both claims may be true for different people: those who arrive with a question gain from short guides, and those who want to form a view of the whole lose.

**Are the areas the best division?** Weisman observes that the method mixes area of concern and level of detail, and that new or cross-cutting themes, such as security, therefore cause difficulty [@weisman2019, p. 220]. The existence of a separate guide for risk and security can be read as a patch or as a solution. A collection organised by **decision**, and not by area, is an alternative we did not find tested.

**Is selecting a betrayal of the standard?** There is Brazilian research that selects without asking permission. Araújo, in a master's dissertation at UFPE, set up IT planning meetings in a federal public organisation with panels and sticky notes, and took from TOGAF 9.1 a set of questions grouped into four domains, with adapted names: governance, business, systems and data, infrastructure [@araujo2020, p. 70-74]. The account speaks of speed in building the artefacts and of a more engaged team. He limits the finding himself: one public organisation, in operational and tactical plans [@araujo2020, p. 89]. The work shows the standard used as a source of questions. That is the use this lesson defends, and it is also what makes it hard to say, at the end, what was TOGAF.

**Who should consolidate?** The law puts the task in statute and hands it to defined powers. In medicine, each society publishes its guide, and the sum falls on whoever treats the patient. In architecture, the publisher looks after its own collection, and the sum with the other frameworks is left to your organisation. The question that divides opinion is whether a single standard that absorbs the others is better, or several small standards with clear rules for where they meet. The first reduces contradictions and concentrates power in whoever edits it. The second distributes power and charges for the stitching.

::: aberto Three questions and how to attack them
**1. How much do the parts of the 10th Edition contradict each other?** Method: extract the statements on one topic, such as the order of the phases, from the six documents and the guides, with two people coding separately. Data: the licensed text. Threat: sentences out of context look more opposed than they are. Gerber and colleagues showed that formal logic finds conflicts that reading does not see [@gerber2010, p. 62].

**2. Do artificial intelligence assistants solve the drawer problem?** In December 2026 the publisher itself was selling by subscription an assistant for consulting its standards [@biblioteca]. They may translate the complaint into a term better than an index. They may also answer confidently from the wrong edition. Method: the same ten questions, checking the edition and place cited. **What would change our conclusion:** high accuracy with a verifiable citation.

**3. Does the certificate predict performance?** Method: follow people with and without it on real tasks assessed blind. Threat: those who get certified differ in experience, income and support from the company. Without measuring that, the effect of the certificate is confused with that of being able to obtain it.
:::

## What no document in the collection can answer
Finding the right guide solves less than it seems. Four questions always stay outside, in any edition:

- **What matters most to us this year?** The standard can teach you to prioritise. It does not know that the bank lost customers last quarter.
- **What risk do we accept?** The risk technique organises the conversation. The appetite is a decision for whoever answers for it.
- **What does our law require?** A text written for the world does not know the Central Bank of Brazil, the country's data protection authority or the contract your company signed.
- **Who will do it, and with what time?** The standard speaks of roles. People have diaries, holidays and other priorities.

When a team looks for these answers in TOGAF, the search fails for a reason no index repairs: the question calls for a decision, and not for a lookup. Recognising the difference early saves the reading and returns the question to whoever should answer it.

## What to take into the next conversation
You do not read a collection of almost two thousand pages: you consult it. The hard work comes before the shelf, in translating the complaint into a term, and after it, in saying honestly what was read, in which edition, and what was not found.

Three habits sum up the lesson. Write the question before opening the document. Note the edition and the way you read it in every citation. And when you do not find something, record "not found here, on this date", and never "it does not exist".

The next stop is [aula:iteracao], which uses one of these documents from the inside. After that, [aula:tailoring] teaches you to cut.
