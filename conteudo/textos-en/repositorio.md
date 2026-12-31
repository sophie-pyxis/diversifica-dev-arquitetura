# ideia
## A folder keeps; a repository answers
Rosa asked in the group chat and received three confident answers. The three records existed, were well written and lived on the same page. What was missing was not paper. It was a way of getting from the question to **one** answer.

::: definicao Repository of decisions
A repository of decisions is a set of records with a reading rule. Given a question with a **subject**, a **case** and a **date**, the rule returns one record, or it returns "there is no decision". If it returns two, or if each person arrives at a different one, the set is still a folder.
:::

The definition is the lesson's own, and the second possible answer is worth as much as the first. "There is no decision" is precious information. It says that each team is choosing alone, and that somebody ought to know.

TOGAF uses the word repository for something larger. The standard's public part describes a set of areas: the model that defines what is kept, the organisation that looks after it, the portrait of what exists, the compulsory standards, the reference material, the record of governance, the authorised requirements and the solutions [@togaf10, section 3.11]. It is the floor plan of a library. It separates the shelves and does not say how to find, between two books on the same shelf, the one that holds today.

This lesson takes the hardest shelf, that of decisions. Writing a decision is the subject of [aula:adr], and looking after the life of each one, of [aula:adrvivo]. The artefacts that describe what exists are in [aula:catalogos]. Here the object is the **set**.

## The set has defects that no single record has
Read ten records, one by one, and all of them may be correct. Put them side by side and failures of another kind appear.

| failure of the set | how it is noticed | example |
|---|---|---|
| hole | a frequent question finds no record | nobody wrote down who decides when it is windy |
| overlap | two records answer the same question | the two rules in May, in the first pass's challenge |
| leftover | a record governs something that no longer exists | priority for a lorry that no longer comes |
| open promise | the text says "to be consulted", and the consultation never came back | the opinion of the three people heard |
| scatter | the answer means putting four papers together | the boarding order, in notes from four different years |

None of these is mended by better writing. All of them need somebody to read **everything at once**, by subject, and give each piece a destination. It is rare work, because it belongs to no project. The part "Watch it unfold" does the whole of it, on one case.

## Brazilian law has already written the reading rule
A country has the same problem on another scale: thousands of rules, written in different decades, by people who never met. Brazil's Complementary Law 95, of 1998, deals with how laws are drafted and brought together. Four of its rules serve any set of decisions.

- **One subject, one law.** The same matter may not be governed by more than one law, except when the new one complements a basic one and points to it expressly [@lc95, art. 7, IV].
- **Whoever repeals says what.** The repeal clause must list the laws or passages repealed [@lc95, art. 9]. "All provisions to the contrary are repealed" leaves the job to the reader.
- **Changing one part is allowed, and has a form.** The amendment can be made by partial repeal, and the articles that stay are not renumbered [@lc95, art. 12].
- **Gathering is not changing.** To consolidate is to bring the laws on a subject into a single text, without altering the scope of what they say [@lc95, art. 13, § 1].

Another law, on how rules apply, settles what happens over time. A rule holds until another modifies or repeals it. And a surprise: if the new rule falls, the old one **does not come back on its own** [@lindb, art. 2, § 3].

Test that last one at Alameda. D-19 replaced D-12. If somebody cancels D-19 tomorrow and puts nothing in its place, does the screen go back to showing "open"? Many people would say yes. By the logic of the law, no: there is a hole, and somebody has to decide. With exception E-03 it is different. When it ends, the partner returns to the general rule, because **the general rule never stopped holding**. An exception suspends. A replacement closes. Write down which of the two you are doing.

## Four shelves, four promises
Whoever opens a repository does not want "documents". They want one of four things, and each asks for a different text. In the author's practice, every text says in its first line which kind it is.

| kind | answers | promises | goes out of date when |
|---|---|---|---|
| **guide** | why is it like this? | to explain | the reason changes |
| **reference** | what is valid today? | to be right now | the rule changes, on the same day |
| **runbook** | what do I do, step by step? | to work at two in the morning | the tool changes |
| **record** | what was decided, and when? | never to be rewritten | it does not: it is history |

```svg alt="Four shelves with icons: guide, why is it like this; reference, what is valid today; runbook, what do I do; record, what was decided. A strip recalls that, if two disagree, the reference wins" legenda="Choose the shelf by the question. The yellow dot shows where a tie is settled: if two texts disagree about today, the reference is the one that counts."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><rect x="20" y="64" width="330" height="6" rx="3" fill="#c084fc"/><g transform="translate(28 22) scale(1.45)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="78" y="34" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">guide</text><text x="78" y="55" font-size="15" text-anchor="start" fill="#e6edf3">why is it like this?</text><rect x="20" y="128" width="330" height="6" rx="3" fill="#34d399"/><g transform="translate(28 86) scale(1.45)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="78" y="98" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">reference</text><text x="78" y="119" font-size="15" text-anchor="start" fill="#e6edf3">what is valid today?</text><rect x="20" y="192" width="330" height="6" rx="3" fill="#6aaeff"/><g transform="translate(28 150) scale(1.45)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="78" y="162" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">runbook</text><text x="78" y="183" font-size="15" text-anchor="start" fill="#e6edf3">what do I do now?</text><rect x="20" y="256" width="330" height="6" rx="3" fill="#f472b6"/><g transform="translate(28 214) scale(1.45)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="78" y="226" font-size="17" text-anchor="start" fill="#f472b6" font-weight="700">record</text><text x="78" y="247" font-size="15" text-anchor="start" fill="#e6edf3">what was decided, and when?</text><path d="M352 53H374V104H362" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M354 104l9.600000000000001 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="0s" repeatCount="indefinite" path="M352 53H374V104H358"/></circle><text x="20" y="294" font-size="15" text-anchor="start" fill="#facc15">if two disagree about today,</text><text x="20" y="314" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">the reference wins</text></svg>
```

The kind settles quarrels before they begin. **If two texts disagree about today, the reference wins**, and that is written on the front door. A good guide can age with dignity, without becoming a wrong rule. The common mistake is the text that wants to be all four and serves nobody well.

One neighbour needs to be kept apart: what the market recommends. "Everyone makes a daily copy" is common knowledge. It is not a decision of this organisation, because nobody here agreed to it. adr_hub, a public project by the author, keeps the two in separate places: knowledge has a source, the day it was checked and the day to look again, and **no authority** [@adrhub, decision 0015]. If the practice should be binding, write the decision.

The price is deciding where each thing lives, and sometimes splitting a text in half. With three pages in all, two kinds are already enough.

## The rule nobody wrote also governs
Ask people who have worked somewhere for a long time why a thing is done in a certain way. Sometimes the answer is a document. Often it is "it has always been like that", or "we agreed on it". These are real decisions. They have effects every day, and they are costly to anyone who does not know them.

::: definicao Unwritten rule
An unwritten rule is a pattern of choice that the people of a place follow and expect of one another, with no record of who decided it, when or why.
:::

For decades Elinor Ostrom studied groups that looked after water, fisheries and forests. She called **rules in use** the common understanding of those involved about who must, must not or may do each thing, with consequences for whoever breaks it [@ostrom2009, p. 414]. The expression separates two lists that seldom match: what is on paper and what in fact governs.

Brazilian law recognises the weight of the second list. When reviewing an old act, the authority must take into account the general guidance of the time. That includes guidance adopted through **repeated administrative practice that was widely and publicly known** [@lindb, art. 24]. Whoever followed the custom in good faith cannot be treated as if they had broken a rule.

There is also a recent experiment, done in another world. Youngwoo Kim and colleagues examined 60 communities on a large internet forum, where volunteers remove comments. The official rules were published. The researchers trained models on past **decisions** and compared them with a language model that was given the official rules. In a community about fantasy football, the one that learned from the decisions reached 0.82 on a scale from 0 to 1. The one that read the rules stayed at 0.48 [@kim2025, p. 6]. The authors conclude that the real criterion, in several cases, cannot be inferred from what is written.

It is this lesson's central idea, measured: **the decisions contain rules that the list of rules does not.** Whoever wants the complete repository has to look for them in the decisions.

## Whoever writes the rule changes somebody's power
An unwritten rule usually has a keeper. It is the person everybody asks. She knows the exceptions, remembers the cases and decides on the spot. When the rule goes on paper, anyone becomes able to answer.

That is good for newcomers, and it takes something from those who were there. It is not mere vanity. The keeper may know things the paper will not catch: that the rule has a delicate reason, that it fails in a rare case, that it protects somebody. Recording without listening to her loses both things, the goodwill and the knowledge.

Research brings a surprise about the fear of losing power. Atreyi Kankanhalli and colleagues asked people in public organisations what led them to contribute to knowledge repositories. What counted was confidence in having something useful to say and the pleasure of helping. **Losing the power of knowing** and losing face did not show as a brake [@kankanhalli2005]. Only the abstract was read, and someone answering a questionnaire may not admit that motive. Even so, it serves as advice: start by supposing that the person did not write because nobody asked, or because she thinks everybody already knows.

# imagine
## What the bus stop teaches and what it hides
The three timetables stuck one on top of another get the essential right. Each one holds for a period, the newest does not answer every question, and tearing off the old ones destroys the proof.

The image hides four things.

**Who sticks them up.** Somebody goes out with a bucket and a brush. If that person goes on holiday, the stop begins to lie without anything on it having changed.

**What is not stuck up.** Everybody in the neighbourhood knows that the 6 pm bus comes at 6.10. No timetable says so. Whoever moves there misses the bus through too much punctuality: they arrive at 6, see an empty stop and leave.

**The piece that changed.** If only the Saturday times changed, sticking a whole timetable on top hides the five days that stay the same. Somebody will ask whether they changed too.

**The next stop.** Every stop has its own pile. A change to the line calls for a visit to forty of them. That is the price of each extra timetable, and it does not show on the day it is created.

# preveja
## "People only have to search and they will find it"
The first prediction of anyone who sets up a repository is that people will use the search. A Brazilian public university has data on that.

UFSCar, a federal university, gathered on one page the internal rules that had been scattered. Juliana Santos, who took part in the work, studied its use in a dissertation of 2026. From June 2023 to December 2025 there were 19,136 page views. **Only 9.3%** were on the search and query screens. The screens arranged by theme had 26% [@santosj2026, p. 135]. And use is highly concentrated: 38 screens, out of 812, received 80% of the visits [@santosj2026, p. 93]. The author reads the figures as a sign that people avoid direct search and prefer paths already laid out.

And when people do type, the result misleads. David Blair and M. E. Maron assessed a search system holding some 350,000 pages from a lawsuit. It returned **less than 20%** of the documents that mattered [@blair1985]. The system dates from 1985. The mechanism has not aged: whoever searches for "notice" does not find "notification".

Before search there is a plainer problem, that of too many drawers. In a Brazilian energy company, a project surveyed the types of folder the system offered for keeping documents. There were 126. After conversations with those who used it, 37 were left in real use [@rocha2018, p. 90]. Anyone looking in one of the other 89 would find an empty drawer, without knowing whether the document did not exist or was in another.

Keep the consequence for a small set. With thirteen records, nobody needs a search. They need one page, with the records **by subject**, in the order in which people ask.

## "If it is in the repository, people consult it"
The second prediction is dearer. Since 1994 NASA had kept a system with lessons from earlier projects. The agency's rules told managers to consult it and contribute. The internal control body went to check. Of 28 project managers asked, 16 said they had used the system at some point, and 12 had contributed [@nasa2012, p. iii]. Only 10 knew of the obligation [@nasa2012, p. 10].

The reasons sound familiar: out of date, hard to use, nothing of any help. One manager said he had found nothing useful, but was able to say he had ticked the box [@nasa2012, p. 11]. The part "Break it on purpose" returns to this case.

## "If the text is well organised, newcomers will learn"
This prediction pleases whoever writes. Neil Ernst and Martin Robillard tested it with 65 students at the end of their degree or in graduate school. Each received the description of a program's architecture in one of two formats: a flowing narrative or a document structured in standard sections. Then they answered questions about the system [@ernst2023, p. 5 to 9].

The format made no clear difference; on one of the questions, the structured document even did worse [@ernst2023, p. 15]. What weighed most was something else: **having seen the code** of the program before. In the analysis of one of the questions, the chance of getting the lowest mark was almost 40% for those who had never seen it and 12% for those who had [@ernst2023, p. 15]. And the usable answers to the questions that asked people to apply or create something relied on the code far more than those to the question that only asked them to understand [@ernst2023, p. 17].

This is about a thousand words of documentation, a small system and one session of 75 minutes. The authors warn that a text of hundreds of pages may give a different result [@ernst2023, p. 22]. Even so, the finding changes the order of work for anyone who receives new people: before renovating the pages, **put the person's hands on the system**. The repository explains what they have already touched.

## "The risk did not happen, so the decision was good"
The third prediction spoils our reading of the past. Robin Dillon, Catherine Tinsley and Edward Rogers wrote three versions of the story of a space mission manager. In all of them he takes **the same** decisions, including not investigating an unlikely and serious problem. Only the ending changes: success, failure, or a defect that by luck was not fatal. The texts were given to 24 NASA managers and 178 students [@dillon2006, p. 12-13]. On a scale from 1 to 7, his ability to decide scored 4.7 for the success, 4.4 for the near disaster and 3.8 for the failure. The first two scores cannot be told apart with confidence; the third can [@dillon2006, p. 16]. Luck was counted as competence.

A later work by Tinsley and Dillon, with a colleague, brings the other side. The reading depends on how the case is told. Remembered as "a disaster that did not happen", it relaxes people. Remembered as "a disaster that **almost** happened", it increases care [@tinsley2012]. Of this one, only the abstract was read.

A repository chooses which of the two stories stays. "We predicted a queue, and there was no queue" teaches little. "We predicted a queue; in 48 weeks there was none; we have not tested a festival day" teaches what is known and what is not.

# rodar
## The case: eleven records and a windy season
This is the work the lesson proposes, done from start to finish. The script is **the author's practice**, and not a method tested by research. The sources come in where they support or contradict a step. Company, people and figures are invented.

**Rio Manso Crossings** runs ferries from six landing stages. It has 7 ferries and 90 people. The decisions are in a folder: eleven records, T-01 to T-11, written between 2019 and 2026, in date order. Célia has recently taken over operations. In her first week, three people give her three answers about who boards first.

She talks to four colleagues. **Abílio** is the most senior ferry master, with 26 years on the river. **Odete** organises the queues at the main landing stage. **Tainá** has commanded ferries at night for three years. **Ivo** looks after the money. The director, Saulo, wants "a clean folder by the end of the month".

Célia asks one question before opening the folder: *clean for what?* A folder that is clean for show is one thing. A folder in which Tainá, at ten at night, finds the answer in a minute is another. Saulo agrees to the second. That is the measure of the work.

## First step: arrange by subject
In date order, the folder tells the company's history. People at work do not ask "what did we decide in 2023?". They ask "who goes on first?". Célia spreads the eleven papers on a table and groups them by question.

| subject | records |
|---|---|
| **who boards, and in what order** | T-01 (2019), in order of arrival, vehicles and foot passengers in the same queue · T-04 (2021), animals last · T-08 (2024), a space kept until 6.30 am for the milk lorry |
| **when it leaves** | T-02 (2019), leaves on time, even empty · T-05 (2022), last crossing at 10 pm · T-09 (2025), an extra trip on market nights |
| **what it costs** | T-03 (2020), a single fare per vehicle, "on the five ferries" · T-06 (2023), end of the paper ticket · T-10 (2025), half fare for students |
| **how it is looked after** | T-07 (2023), engine service every 500 hours · T-11 (2026), children's life jackets on board |

It took an afternoon, and the table had already shown something. The first subject has three records that cross, and none mentions the others. The second does not say who decides when the weather closes in.

## Second step: find the rule nobody wrote
Here the folder is no help. Célia takes the **logbook**, where each master notes whatever was out of the ordinary. She reads the last 60 days of operation and sets aside the cases in which what was done **is not explained by any of the eleven records**. There are 40.

Then she groups the cases by what they have in common, and not by what people say the rule is.

| what happened | cases | rule that would explain it |
|---|---|---|
| ferry stopped or delayed by wind, with no criterion noted | 18 | "in wind, the word of the most senior master on the shift holds" |
| the cars of a funeral went to the front | 11 | "a funeral does not wait" |
| one passenger did not pay | 7 | "the teacher at the island school does not pay" |
| loose cases, with no pattern | 4 | none |

Three rules explain 36 of the 40 cases. None has a record. Everybody who has been there long knows them.

```svg alt="Rows of dots: 18 wind cases, 11 funeral, 7 teacher and 4 with no pattern, in outline" legenda="Invented figures. Each dot is a case from the logbook over 60 days. The cases came first; the names of the rules, afterwards."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">40 cases no record explains</text><text x="20" y="62" font-size="15" text-anchor="start" fill="#e6edf3">wind</text><circle cx="124" cy="57" r="5" fill="#6aaeff"/><circle cx="138" cy="57" r="5" fill="#6aaeff"/><circle cx="152" cy="57" r="5" fill="#6aaeff"/><circle cx="166" cy="57" r="5" fill="#6aaeff"/><circle cx="180" cy="57" r="5" fill="#6aaeff"/><circle cx="194" cy="57" r="5" fill="#6aaeff"/><circle cx="208" cy="57" r="5" fill="#6aaeff"/><circle cx="222" cy="57" r="5" fill="#6aaeff"/><circle cx="236" cy="57" r="5" fill="#6aaeff"/><circle cx="250" cy="57" r="5" fill="#6aaeff"/><circle cx="264" cy="57" r="5" fill="#6aaeff"/><circle cx="278" cy="57" r="5" fill="#6aaeff"/><circle cx="292" cy="57" r="5" fill="#6aaeff"/><circle cx="306" cy="57" r="5" fill="#6aaeff"/><circle cx="320" cy="57" r="5" fill="#6aaeff"/><circle cx="334" cy="57" r="5" fill="#6aaeff"/><circle cx="348" cy="57" r="5" fill="#6aaeff"/><circle cx="362" cy="57" r="5" fill="#6aaeff"/><text x="380" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">18</text><text x="20" y="102" font-size="15" text-anchor="start" fill="#e6edf3">funeral</text><circle cx="124" cy="97" r="5" fill="#c084fc"/><circle cx="138" cy="97" r="5" fill="#c084fc"/><circle cx="152" cy="97" r="5" fill="#c084fc"/><circle cx="166" cy="97" r="5" fill="#c084fc"/><circle cx="180" cy="97" r="5" fill="#c084fc"/><circle cx="194" cy="97" r="5" fill="#c084fc"/><circle cx="208" cy="97" r="5" fill="#c084fc"/><circle cx="222" cy="97" r="5" fill="#c084fc"/><circle cx="236" cy="97" r="5" fill="#c084fc"/><circle cx="250" cy="97" r="5" fill="#c084fc"/><circle cx="264" cy="97" r="5" fill="#c084fc"/><text x="282" y="102" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">11</text><text x="20" y="142" font-size="15" text-anchor="start" fill="#e6edf3">teacher</text><circle cx="124" cy="137" r="5" fill="#34d399"/><circle cx="138" cy="137" r="5" fill="#34d399"/><circle cx="152" cy="137" r="5" fill="#34d399"/><circle cx="166" cy="137" r="5" fill="#34d399"/><circle cx="180" cy="137" r="5" fill="#34d399"/><circle cx="194" cy="137" r="5" fill="#34d399"/><circle cx="208" cy="137" r="5" fill="#34d399"/><text x="226" y="142" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">7</text><text x="20" y="182" font-size="15" text-anchor="start" fill="#e6edf3">no pattern</text><circle cx="124" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="138" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="152" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="166" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="184" y="182" font-size="15" text-anchor="start" fill="#94a3b8" font-weight="700">4</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">three unwritten rules cover 36</text></svg>
```

The order matters. If Célia had started by asking "which rules are not written?", people would have said "none". Not to hide them: a rule followed for ten years stops looking like a rule. **The cases come first, and the question afterwards, with the case in hand:** "on the 14th, three cars went to the front. What was that?" Odete answers without thinking: "it was old Nonato's funeral".

The origin of each one is still missing. The funeral rule is old, and nobody knows whose it was. The wind rule was born in 2016, after a fright, in a conversation on the quay. The teacher's was spoken by the previous director, in 2021, over lunch. They are three different things: a custom, a working agreement and a verbal order from somebody who has left.

## Third step: a verdict for each record
Now the eleven. Célia writes one word for each, with the reason in one line. There is no "look at it later".

| record | verdict | reason |
|---|---|---|
| T-01, order of arrival | **replace in part** | two new ferries have a side gangway for foot passengers |
| T-02, leaves on time | keep | it is the rule passengers praise most |
| T-03, single fare | **update** | it says "five ferries"; today there are seven |
| T-04, animals last | keep | |
| T-05, last at 10 pm | keep | |
| T-06, end of the ticket | keep, **with a note** | the predicted risk did not appear |
| T-07, engine service | keep | |
| T-08, milk lorry | **close** | the dairy cooperative has used the bridge since 2025 |
| T-09, extra trip | **ask for the answer** | it cites three masters consulted and does not say what they answered |
| T-10, half fare | keep | |
| T-11, children's life jackets | keep | |

Seven to keep, one to update, one to replace in part, one to close and one open. Most stay as they are, and that is a good result. A review that changes everything tends to say more about the reviewer than about the folder.

Two rows deserve a pause.

**T-03 and the number that ages.** "On the five ferries" was true in 2020. The fare did not depend on the number; it came into the sentence out of habit. Célia does not change 5 to 7, because in 2028 the problem would be back. The dated note says: "holds for the whole fleet; the list of ferries is kept by maintenance, on the workshop board". **The record points to the place where the number is looked after.**

**T-09 and the answer that never came.** The text says "the masters of the three shifts were consulted". What did they say? Célia phones one of them. He remembers the conversation and had been against it, because of tiredness on the second trip. The objection is not on paper. The record seemed to have support, and what it had was a consultation. She marks it **open**, with a deadline before the next market.

## Fourth step: replace only the piece that changed
T-01 says: "vehicles and foot passengers board in order of arrival, in the same queue". With the side gangway, foot passengers can go on earlier, without crossing the cars. For vehicles, nothing changed.

There are three ways to write this. Rewrite T-01, and lose what held for seven years. Make a new record with everything, and force every reader to find out whether the part about vehicles changed. Or replace in part.

The **new record**, with a provisional name until it is accepted, "foot passengers by the gangway", says: "On ferries with a side gangway, foot passengers board first, along it. Replaces T-01 **only** as to foot passengers on those ferries. Holds from 1 September."

In **T-01**, nothing in the text is altered. A note goes at the top: "On 1 September 2026, replaced in part by *foot passengers by the gangway*. **Still holds:** vehicles on all ferries; foot passengers on ferries without a gangway."

The second sentence of the note is the one almost everybody forgets. "Replaced in part", without saying which part, leaves the reader worse off than before: now she knows that something there is false, and does not know what.

```svg alt="A whole rectangle, T-01, on the left; to the right of the 1 September line, a green strip for the new record and a blue one for T-01, which continues" legenda="Read time from left to right and cases from top to bottom. The green strip leaves T-01, and the blue that remains has to be written down."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="110" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">to 31 August</text><text x="290" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">from 1 September</text><path d="M196 38V216" stroke="#facc15" stroke-width="3" stroke-dasharray="7 4"/><rect x="24" y="44" width="168" height="164" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="108" y="122" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">T-01</text><text x="108" y="146" font-size="15" text-anchor="middle" fill="#b9c5d2">every case</text><rect x="200" y="44" width="184" height="52" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="292" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">new record</text><text x="292" y="86" font-size="15" text-anchor="middle" fill="#b9c5d2">walkers, gangway</text><rect x="200" y="104" width="184" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="292" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">T-01 continues</text><text x="292" y="164" font-size="15" text-anchor="middle" fill="#b9c5d2">vehicles; walkers</text><text x="292" y="183" font-size="15" text-anchor="middle" fill="#b9c5d2">where no gangway</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">no case without a rule, none with two</text></svg>
```

The provisional name avoids a small and tiresome problem. If three people propose records at the same time and each takes "T-12", somebody will have to renumber. The final number goes in on the day of acceptance.

## Fifth step: note the risk that did not happen
T-06 ended the paper ticket and predicted: "risk of a queue longer than 15 minutes on Friday nights". Célia asks Odete, who times the queues. There have been 48 Fridays measured. None with a queue longer than 15 minutes.

The temptation is to write "risk gone". How much do 48 weeks prove?

::: teorema Zero in $n$ is not zero
Suppose the event has the same chance $p$ on each of $n$ independent occasions, and that it did not happen on any. The values of $p$ that would give this result a chance of at least 5% are those that satisfy $p \le 1 - 0.05^{1/n}$. For large $n$, that limit is close to $3/n$.
:::

::: demonstracao
The chance of it never happening in $n$ occasions is $(1-p)^n$. Requiring $(1-p)^n \ge 0.05$ gives $1 - p \ge 0.05^{1/n}$, that is, $p \le 1 - 0.05^{1/n}$. Writing $0.05^{1/n} = e^{\ln(0.05)/n}$ and using $e^{-x} \approx 1 - x$ for small $x$, with $-\ln 0.05 \approx 3.0$, the limit approaches $3/n$.
:::

For 48 Fridays, the limit is 6.1%. In a year of 52 Fridays, the data are still compatible with **up to three nights of long queues**. The risk may be zero. It may also be three a year, with a little luck.

And there is something no sum reaches. The rule assumes the Fridays are alike. None of the 48 fell on the patron saint's festival, when traffic triples, because that weekend the company set up an extra ticket office. Célia's note says:

*"Risk predicted in 2023: a queue longer than 15 minutes on Fridays. In 48 Fridays measured, none. **The proof holds for ordinary weeks.** It does not hold for the festival, which had reinforcement. Review if the reinforcement is cut."*

The last sentence protects the company from itself. Two years from now somebody will look at the cost of the extra ticket office and say "there has never been a queue".

## Sixth step: keep the idea that was set aside
Odete suggests booking a space through an app. Everybody likes it. Working it out, half the passengers live on a stretch with no mobile signal and would reach the quay behind those who booked from town. The idea leaves the table.

It leaves the table and enters the repository, in four lines:

*"Booking through an app. Proposed by Odete, July 2026. **Set aside** because it favours those with a signal and pushes to the back of the queue those who live on the north bank. **Would come back** if there is a signal at all six landing stages, or booking by telephone."*

That does two services. Next year, somebody else will have the same idea and find the conversation ready. And Odete sees that the proposal was taken seriously. An idea refused with no record teaches whoever brought it not to bring the next.

## Seventh step: add up the cost of the proposal itself
Célia now has a list of creations: foot passengers, wind, funeral and teacher. Before taking it to Saulo, she writes against herself.

The folder had 11 records. One leaves, the milk lorry's. If four come in, there are 14. **A review that promised to clean is going to enlarge the folder.** It is honest to say so in the first line.

How much does each extra record weigh? Reading is the cheap part. The greater weight lies in the next change: whoever alters a rule will have to check whether it clashes with the others. With 13 records there are $13 \times 12 / 2 = 78$ possible pairs. Nobody checks 78. But if each record can only clash with those on the same subject, in groups of 4, 4, 3 and 2, there are $6 + 6 + 3 + 1 = 16$. The map by subject, made in the first step, pays its way here.

With that in hand, she cuts. The teacher's rule does not become a record of hers: it involves money, and the decision belongs to Ivo and Saulo. It goes in as an **open question**, with a date. The creations fall to three, and the folder goes to 13. Boarding, which depended on two live records about order, T-01 and T-04, comes to depend on four. Whoever wants to touch the queue in 2027 will have more work because of what Célia did. It is written down, over her signature.

## The page Tainá reads at ten at night
| question | holds today | exception | in doubt, talk to |
|---|---|---|---|
| who boards first? | vehicles in order of arrival (T-01, in part); foot passengers by the gangway, where there is one | a funeral goes through; animals last (T-04) | Odete |
| when does it leave? | on time, even empty (T-02); last at 10 pm (T-05) | wind: see the new record; market night: **open** until 20 October (T-09) | whoever commands the shift |
| what does it cost? | single fare per vehicle (T-03); no paper ticket (T-06) | half for students (T-10); teachers on the island: **open** until 30 September | Ivo |
| how is it looked after? | engine every 500 hours (T-07); children's life jackets (T-11) | none | workshop |

It is the only sheet most people will ever open. It shows the unanswered questions as prominently as the answered ones. The records stay behind, for whoever needs the reason or the date. The whole history is still there, milk lorry included, with the date on which it stopped holding.

## A second case: three new people and a cable that did not exist
The ferry company showed how to put the folder in order. This case shows what the folder is for: teaching the place to whoever arrives. What else an arrival needs, beyond the repository, is in [aula:integrar]. The case is composite and fictional, with invented numbers.

**The request.** The Bondes da Serra do Sino trams take tourists up a hill. A team of 11 people looks after tickets, rota and workshop. Three people arrive in the same week: Marisol, in her first job; Edite, who came from another team; and Clóvis, with fifteen years in the trade. The director, Gaspar, asks: "I want all three producing in thirty days". The manager, Custódio, forwards the folder: 96 pages, 38 decisions and 17 drawings, in date order.

Amparo, the principal, lays out three paths.

| path | better | worse |
|---|---|---|
| read everything in the first week | nobody needs to stop to teach | people read and do not ask |
| a real task on the second day | they learn by doing | they learn in fear, in front of the passenger |
| front door, first loop and five decisions | they touch the system before reading about it | 10 hours from Amparo, 6 from each colleague who goes along, and someone to maintain the door |

They chose the third. Custódio asked where the hours would come from. They came from the visual renovation of the home page, which he had promised Gaspar.

**Day 1: the front door.** One page, with a promise of twenty minutes. What it is, who looks after what, what is never done, and a table of **questions** with the text that answers each.

**Days 2 and 3: the first loop.** Each person takes a useless change from their own computer to the rehearsal environment: they change a word in a pretend timetable, see it appear and undo it. The rehearsal environment is booked, because one person's test wipes out another's.

```svg alt="A loop with five stops: take a copy, change a word, check, see it in rehearsal and undo it. A sign at the rehearsal stop says taken by Marisol, until 11:00. A dot travels round the loop" legenda="The dot goes all the way round and ends where it began, leaving no mark. The sign at the rehearsal stop keeps one person from wiping out another's test."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><path d="M66 68H334V190H120H66V68" fill="none" stroke="#475569" stroke-width="3"/><path d="M140 68l-9.600000000000001 -6v12z" fill="#a9b7c6"/><path d="M274 68l-9.600000000000001 -6v12z" fill="#a9b7c6"/><path d="M334 140l-6 -9.600000000000001h12z" fill="#a9b7c6"/><path d="M218 190l9.600000000000001 -6v12z" fill="#a9b7c6"/><path d="M66 122l-7 11h14z" fill="#a9b7c6"/><circle class="pulso" r="6" fill="#ffffff"><animateMotion dur="9s" begin="0s" repeatCount="indefinite" path="M66 68H334V190H120H66V68"/></circle><circle cx="66" cy="68" r="24" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(52 54) scale(1.15)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="66" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1 copy</text><circle cx="200" cy="68" r="24" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(186 54) scale(1.15)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="200" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2 change</text><circle cx="334" cy="68" r="24" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(320 54) scale(1.15)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="334" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 check</text><circle cx="334" cy="190" r="24" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><g transform="translate(320 176) scale(1.15)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13a8 8 0 0 1 7 7a6 6 0 0 0 3 -5a9 9 0 0 0 6 -8a3 3 0 0 0 -3 -3a9 9 0 0 0 -8 6a6 6 0 0 0 -5 3" /><path d="M7 14a6 6 0 0 0 -3 6a6 6 0 0 0 6 -3" /><path d="M14 9a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /></g><text x="334" y="235" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">4 see it</text><circle cx="120" cy="190" r="24" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><g transform="translate(106 176) scale(1.15)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="120" y="235" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">5 undo</text><g class="move"><rect x="206" y="260" width="178" height="52" rx="9" fill="#1d1a0c" stroke="#facc15" stroke-width="2"/><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="3s" repeatCount="indefinite"/></g><g transform="translate(214 270) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="250" y="282" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">taken: Marisol</text><text x="250" y="302" font-size="15" text-anchor="start" fill="#e6edf3">until 11:00</text><path d="M334 242V258" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="3 3"/><text x="16" y="286" font-size="15" text-anchor="start" fill="#a9b7c6">ends where</text><text x="16" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">it began</text></svg>
```

Clóvis found it childish and did it in forty minutes. He discovered that the fourth step asked for a permission nobody had written down. The old hands had held it for so long that they no longer saw it.

**Days 4 and 5: five decisions, in the order in which they changed.** Amparo did not hand over all 38. She chose five that tell a story, including one that was replaced:

```svg alt="A line with five decisions: 2019, paper ticket; 2021, rechargeable card, partly struck out; 2022, single ticket for tourists, which replaces it in part; 2023, the rota closes at 18:00; 2025, the workshop holds a tram without asking permission" legenda="Read from top to bottom. The dashed box lost a part, and the arrow shows to which one. The white dot is the newcomer, walking through the history of the place."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><path d="M46 22V318" fill="none" stroke="#475569" stroke-width="3"/><circle cx="46" cy="38" r="7" fill="#6aaeff"/><rect x="70" y="14" width="246" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(80 23) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="120" y="34" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2019</text><text x="120" y="54" font-size="15" text-anchor="start" fill="#e6edf3">paper ticket</text><circle cx="46" cy="100" r="7" fill="#facc15"/><rect x="70" y="76" width="246" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(80 85) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="120" y="96" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2021</text><text x="120" y="116" font-size="15" text-anchor="start" fill="#e6edf3">rechargeable card</text><circle cx="46" cy="162" r="7" fill="#34d399"/><rect x="70" y="138" width="246" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(80 147) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="120" y="158" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">2022</text><text x="120" y="178" font-size="15" text-anchor="start" fill="#e6edf3">single, for tourists</text><circle cx="46" cy="224" r="7" fill="#6aaeff"/><rect x="70" y="200" width="246" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(80 209) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="120" y="220" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2023</text><text x="120" y="240" font-size="15" text-anchor="start" fill="#e6edf3">rota closes at 18:00</text><circle cx="46" cy="286" r="7" fill="#6aaeff"/><rect x="70" y="262" width="246" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(80 271) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="120" y="282" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2025</text><text x="120" y="302" font-size="15" text-anchor="start" fill="#e6edf3">workshop holds a tram</text><path d="M316 100H350V162H328" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M320 162l9.600000000000001 -6v12z" fill="#facc15"/><text x="326" y="188" font-size="15" text-anchor="start" fill="#facc15">in part</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7s" begin="0s" repeatCount="indefinite" path="M46 24V312"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M316 100H350V162H324"/></circle></svg>
```

The task was one page: what was tried, what was learned, what I still do not understand. The abandoned decision teaches most. It explains why the obvious idea is not there, and saves the new person from proposing it with enthusiasm in the second week.

### The question Marisol almost did not ask
On the fifth day, she compared the drawings with what she had seen on the loop. Drawing 4 showed a cable between the workshop and the ticket office. None of the 38 decisions mentioned it. In the footer: "updated in 2024".

She wrote on her page: "I did not understand the cable". She almost deleted it, thinking that everyone knew. Nobody did. Amparo went to the workshop with Valter, who had made the drawing. There was no cable. It had been planned in 2022, the work was never done, and the 2024 date belonged to a change of colour.

The drawing had not been lying idle in the folder. Someone had used it to contract the **maintenance** of the link: 1,900 reais a month, for 26 months. That is 49,400 reais to look after a cable that did not exist.

```svg alt="Two panels. On the drawing, the workshop is linked to the ticket office by a cable, and there is a contract for 1,900 a month. On the hill, both buildings exist and there is nothing between them" legenda="On the left, what the paper said. On the right, what was seen on site. The dashed line is the planned cable, and the money really went out."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><rect x="10" y="10" width="184" height="250" rx="9" fill="#121a24" stroke="#6aaeff" stroke-width="2"/><text x="102" y="36" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">on the drawing</text><rect x="32" y="52" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(40 61) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="74" y="81" font-size="15" text-anchor="start" fill="#e6edf3">workshop</text><rect x="32" y="160" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(40 169) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="74" y="189" font-size="15" text-anchor="start" fill="#e6edf3">ticket office</text><rect x="206" y="10" width="184" height="250" rx="9" fill="#121a24" stroke="#34d399" stroke-width="2"/><text x="298" y="36" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">on the hill</text><rect x="228" y="52" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(236 61) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="270" y="81" font-size="15" text-anchor="start" fill="#e6edf3">workshop</text><rect x="228" y="160" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(236 169) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="270" y="189" font-size="15" text-anchor="start" fill="#e6edf3">ticket office</text><path d="M102 98V160" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="0s" repeatCount="indefinite" path="M102 98V160"/></circle><text x="114" y="134" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">cable</text><g transform="translate(284 106) scale(1.15)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="298" y="152" font-size="15" text-anchor="middle" fill="#34d399">nothing here</text><text x="102" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1,900 a month</text><text x="102" y="252" font-size="15" text-anchor="middle" fill="#fb8b8b">for upkeep</text><text x="298" y="234" font-size="15" text-anchor="middle" fill="#e6edf3">checked on foot</text><rect x="10" y="272" width="380" height="40" rx="9" fill="#2a1518" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(22 279) scale(1.05)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h5.697" /><path d="M18 14v4h4" /><path d="M18 11v-4a2 2 0 0 0 -2 -2h-2" /><path d="M8 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2" /><path d="M14 18a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M8 11h4" /><path d="M8 15h3" /></g><text x="60" y="297" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">26 months paid: 49,400 reais</text></svg>
```

### What was said in the room
Valter had gone pale. Amparo spoke first: "The drawing was right on the day you made it. It was the plan. It lacked a line saying what it had been checked against, and I never asked for that line." It was true, and it was hers.

Custódio took the figure to Gaspar the same day, before it could reach him through finance. The director asked who had made the mistake. Custódio replied: "I'll tell you who found it." And he said Marisol's name, with her in the room.

### What was left in writing
"Every drawing carries a stamp: what it shows, what it was checked against, on which day and by whom. Changing the look does not change the date. A drawing without a stamp cannot be the basis for a purchase." In three afternoons, the team looked at all 17: 9 were right, 5 were corrected and 3 went to the archive, with the word **plan** at the top.

**Who gained.** The three new people. Their first real change went out in 4, 5 and 9 days. The two previous recruits had taken 19 and 23. Five people do not prove a method; the number says only that it did no harm. **Who lost.** Valter spent weeks hearing cable jokes, until Amparo asked people to stop. The supplier lost a contract. Custódio went without the handsome home page. And two colleagues spent six hours each, in the month of the hill festival.

**What nobody foresaw.** The front door was so well liked that each area asked for a section. In the fourth month it had nine pages and took an hour. The door was turning into the building. The new rule: one question comes in, another goes out.

**In one sentence:** the best reviewer of a repository is the person who does not yet know what should be in it.

# linhas
## When an index gives exactly one answer a day
Go back to the five lines of Alameda's index. They make a promise: for each day and each channel, a single record. It can be said precisely when the promise is kept.

Each record holds from a start day, included, to an end day, excluded. That is the fourth line of the sheet, "on its end date a record no longer holds". Write the period as $[a, b)$.

::: teorema No hole and no overlap
Let there be $n$ general records on the same subject and the same case, in order of start, with non-empty periods $[a_1, b_1), \dots, [a_n, b_n)$. Every day from $a_1$ to the eve of $b_n$ has exactly one record if, and only if, $b_i = a_{i+1}$ for each $i$ from 1 to $n-1$.
:::

::: demonstracao
If $b_i = a_{i+1}$ always, the periods touch. Each day in the interval falls in one of them, and in only one, because the day of the join belongs to the one that starts. Conversely, suppose some $b_i \ne a_{i+1}$. If $b_i < a_{i+1}$, day $b_i$ has already left record $i$ and not yet entered the next. If no earlier record covers it, there is a hole; if some earlier one does, that earlier one runs over the whole of record $i$, and there is overlap on its days. If $b_i > a_{i+1}$, day $a_{i+1}$ is in $i$ and in $i+1$. In every case, some day does not have exactly one record.
:::

The consequence is about work, and not mathematics. **The end of a record is not an extra piece of data: it is the start of the next one.** Whoever fills in the two on different days, or lets two people fill them in, creates the defect. The right thing is a single gesture: on accepting the new one, close the old one with the same date.

The screen that shows Rosa this solves part of the problem. Somebody still has to know **when the decision reached the world**. D-19 holds from 15 March in the index. If the app only changed on the 18th, there are three days on which the rule said one thing and the screen showed another. The two dates of every decision are explained in [aula:adrvivo].

## The exception wins, until there are two
"The exception beats the general rule" settles the partner's case because there is only one exception. Add another: "for business customers, the screen shows *under review*". A business request, made through the partner on 2 April, falls under both. Which wins?

The reading rule needs an order, and there are three candidates.

| order | how it decides | where it fails |
|---|---|---|
| the most specific wins | the one covering fewer cases prevails | "partner" and "business" are not one inside the other |
| the newest wins | looks at the date | a small, recent exception brings down an old and important one |
| the one approved highest wins | looks at the signature | an old decision by leadership beats a new one by those who know the case |

None settles everything. The law lives with all three and, when they clash, calls a judge. In a repository, the cleanest way out is different: **two exceptions that may cross require the second to say what happens at the crossing.** Whoever proposes the exception for businesses answers, in the text, "and if it comes through the partner?". The question fits on the form. It costs the writer a minute and spares the reader an argument, on the day of the complaint.

## Replacing in part, seen as a rectangle that divides
Think of a record as a rectangle. Across, time. Down, the cases it covers. T-01 covered every case, from 2019 onwards. On 1 September, a horizontal strip passes to the new record.

::: lema A partial replacement closes the account
A record covers a set $S$ of cases. On date $d$, a new one comes to cover $N$, and the old one continues with $M$. After $d$, each case in $S$ has exactly one record if, and only if, $M$ and $N$ have no cases in common and together form $S$.
:::

::: demonstracao
If a case is in $M$ and in $N$, it has two records. If it is in $S$ and outside both, it has none. If neither thing happens, each case in $S$ is in exactly one of the sets.
:::

The lemma says that **three** lists have to be written, and not one: what passes to the new record, what stays with the old, and the check that nothing was left over. Do it again with T-01. Passing: foot passengers on ferries with a gangway. Staying: vehicles on all of them; foot passengers on ferries without one. Was anybody left over? Yes. **Cyclists.** They push the bicycle and walk off like foot passengers; they take up space like a vehicle. Before, nobody needed to know, because there was a single queue. The partial replacement created the question.

That is what usually happens. Dividing a rule invents a border, and somebody is always standing on it. Look for that person before signing. In this case, Odete decides: a bicycle being pushed is a foot passenger. It goes into the text.

The internet has practice in this. The technical documents that define it carry two different fields in the heading, one for "makes obsolete" and another for "updates" [@rfc7322, section 4.1.4]. The second is replacement in part. The style guide asks only for the number of the document affected. The reader has to open both to know what changed, and that is the step the "still holds" note saves.

## How to write a rule that was always spoken
The record of an unwritten rule has a trap of its own. The writer is tempted to put on paper the rule she **wishes** existed. The form separates the two things.

**Practice found: funeral procession** (fictional)

- **What is done today.** The cars of a funeral board ahead of the others. 11 cases seen in 60 days.
- **Who must, may or must not.** Whoever organises the queue **must** give way. The driver of the procession **may** ask. Nobody charges differently.
- **Limit observed.** Never more than four cars. Two cases with five: Odete split them into two trips.
- **What happens to those who do not follow it.** Nothing formal. A new employee refused, in 2024, and the whole town talked about it.
- **Where it came from.** Not known. Older than the company.
- **Who told us.** Odete, Abílio and two passengers.
- **Proposal.** Keep as it is, with the limit of four cars per trip.

The proposal is kept apart from the rest on purpose. The lines above it describe. That one decides, and somebody with the authority has to accept it. The second item follows Ostrom's formula for a rule in use: who must, must not or may, and with what consequence [@ostrom2009, p. 414].

The line about the consequence is the most revealing. "The whole town talked about it" is a heavy punishment, with no fine and no paper. It shows that the rule does not belong to the company alone. A record that revoked it for the sake of efficiency would find that out in the worst way.

## What the map shows that the list hides
The list by date and the map by subject keep the same papers. They differ in what they make the reader ask.

```svg alt="On the left, eleven papers in a column by date. On the right, the same papers under four questions; under when does it leave there is a dashed space with the word wind" legenda="The papers are the same. Arranged by question, they show the dashed space, which the column by date does not."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="75" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">by date</text><text x="265" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">by question</text><rect x="40" y="38" width="70" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="1.8"/><rect x="40" y="58" width="70" height="16" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="1.8"/><rect x="40" y="78" width="70" height="16" rx="3" fill="#17202c" stroke="#34d399" stroke-width="1.8"/><rect x="40" y="98" width="70" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="1.8"/><rect x="40" y="118" width="70" height="16" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="1.8"/><rect x="40" y="138" width="70" height="16" rx="3" fill="#17202c" stroke="#34d399" stroke-width="1.8"/><rect x="40" y="158" width="70" height="16" rx="3" fill="#17202c" stroke="#facc15" stroke-width="1.8"/><rect x="40" y="178" width="70" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="1.8"/><rect x="40" y="198" width="70" height="16" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="1.8"/><rect x="40" y="218" width="70" height="16" rx="3" fill="#17202c" stroke="#34d399" stroke-width="1.8"/><rect x="40" y="238" width="70" height="16" rx="3" fill="#17202c" stroke="#facc15" stroke-width="1.8"/><text x="160" y="52" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">who boards?</text><rect x="160" y="61" width="44" height="18" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="212" y="61" width="44" height="18" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="264" y="61" width="44" height="18" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="160" y="108" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">when does it leave?</text><rect x="160" y="117" width="44" height="18" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="212" y="117" width="44" height="18" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="264" y="117" width="44" height="18" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="316" y="117" width="68" height="18" rx="3" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="350" y="131" font-size="15" text-anchor="middle" fill="#fb8b8b">wind?</text><text x="160" y="164" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">what does it cost?</text><rect x="160" y="173" width="44" height="18" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="212" y="173" width="44" height="18" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="264" y="173" width="44" height="18" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="160" y="220" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">how is it kept?</text><rect x="160" y="229" width="44" height="18" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="212" y="229" width="44" height="18" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><path d="M116 140L141.0 140.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M150 140L141.0 145.0L141.0 135.0z" fill="#a9bdd3"/></svg>
```

In the list, the eye looks for the last one. In the map, it looks for the empty space. "When does it leave?" has three records and none mentions wind. It is only noticed with the three side by side.

The map calls for a decision that looks small: what the subjects are. Use the questions of the people at work, and not the organisation chart. "Who boards first?" is a question. "Matters of the Operations Department" is an address, and it changes at the next reorganisation. If a record answers two questions, it probably has two decisions inside.

## The stamp on a drawing: what, against what, when
An old decision is history. An old drawing misleads, because it is read as a picture of today. That is why the stamp has three fields, and the middle one does almost all the work.

- **What.** "As it is", "as it will be" or "as it was decided". The cable on the hill was the second, read as the first.
- **Against what.** The running system, the configuration file, a person who looks after it, the memory of whoever drew it. From the strongest to the weakest.
- **When, and by whom.** The day of the **check**, and not of the last edit.

The four answers to "against what" do not authorise the same sentence. adr_hub carries this into automatic checks: the answer may be broken, holds, **holds as declared** or not known, and it is never more certain than what was seen [@adrhub, decision 0014]. A drawing checked against a configuration file "holds as declared". The file says what somebody asked for. Only those who walked to the workshop could say that the cable was not there.

The stamp costs little to write and a lot to maintain: three afternoons at Serra do Sino, and the work comes back. Not every drawing deserves it. The one that served a meeting goes into that meeting's record, with a date, and nobody checks it again. Keep the stamp for those that somebody uses to **buy, switch off or teach**.

## The index points outwards, and the outside moves
Alameda's choice was to keep an index that points to where each document already lives. It is sensible, and it brings a debt: the index depends on addresses that other people control.

Martin Klein and colleagues measured this in more than 3.5 million scientific articles, with over a million references to web pages. One article in five suffered from the problem: it was no longer possible to see what the author had seen. Among articles that **cited** some page, it was seven in ten [@klein2014]. The study combines two defects. The address that does not open gives itself away. The one that opens, with different content, misleads. The authors leave in the air the question of which of the two is worse [@klein2014, p. 26].

In architecture repositories the picture is also one of upkeep by hand. A survey from 2011 heard 29 practitioners, half of them from Germany and the United Kingdom. Forty-five per cent said the repository was kept up continuously by the architecture team, and 20.7% had some automatic updating [@farwick2011, p. 329]. The sample is small, old and made of volunteers, and serves only as a reminder that somebody types.

Three precautions suit any index. Keep in the index itself the **sentence of the decision**, besides the address: if the document disappears, the rule survives. Record the date on which somebody last opened the address. And agree with the owner on the other side that they will tell you before moving it.

# quebre
## NASA ordered people to consult it, and consulting became a tick in a box
NASA's lessons system had almost everything that is usually recommended: a public page, a search, a rule that made its use compulsory, a committee at each centre and dedicated people. In 2012, the agency's inspector general concluded that it was **underused and marginalised**, and questioned whether the 750,000 dollars or so a year were a prudent expense [@nasa2012, p. v].

Look at the table of contributions. From 2005 to 2010, 265 lessons came in. A single centre, the Jet Propulsion Laboratory, sent 10 to 15 a year, every year. The rest sent few or none, apart from some peaks. In the largest, in 2010, one centre sent 80, of which 78 came from a single programme [@nasa2012, p. 9].

Three causes in the report apply to any repository.

**The obligation lost its moment.** Until 2005, the rule told people to record at each milestone of the project. That of 2007 came to ask for it only at closure [@nasa2012, p. 11-12]. At closure, the team has already been broken up, and so has its memory.

**The record was not part of the work.** At 6 of 10 centres, the lessons were not linked to the engineering standards [@nasa2012, p. iv]. Whoever followed the standard did not meet the lesson on the way.

**Nobody paid for the time.** One manager explained that documenting lessons was unfunded work, in projects already living at the limit of time and cost [@nasa2012, p. 10].

And there is a detail that disarms the commonest advice. The money given to the centres did **not** go with the number of contributions [@nasa2012, p. iv]. Paying more did not bring more in. The person responsible for the system disagreed in part: he said it was one tool among several and worth the investment [@nasa2012, p. vi].

The audit heard 28 managers from one agency and measured use, not benefit. A lesson read by one person at the right moment may pay for years of the system, and that would not show in the table.

## A university cleaned up 432 rules and found that the work does not end
UFSCar's case is the closest to Célia's that we found, on a much larger scale. A federal decree told every public body to review its own rules. The university's commission surveyed 432 acts in force. After examining them, it took out 12 that were not rules, revoked 64, merged 3 groups and included **24 that nobody had found in the first count**. That left 380, a reduction of 12% [@santosj2026, p. 65-66].

Check: $432 - 12 - 64 + 24 = 380$. The most instructive portion is the one that adds. An institution with offices, protocol and an official gazette looked methodically for its own rules, and about one in twenty was left out the first time. At Rio Manso, where the folder was small, three rules out of fourteen were not in it.

The resulting page was well received by those who made it. Eighteen people from the commission and the working group answered a questionnaire. Clarity of purpose received an average of 4.78 out of 5, and **frequency of use**, 3.50 [@santosj2026, p. 136]. Understanding what it is for and using it are different things, even among those who built it. In the open answers there were complaints about the search and a request for new acts to go in sooner [@santosj2026, p. 101, 103].

Among the improvements suggested at the end is this lesson's own: a **history** showing whether each act was in force or revoked over time [@santosj2026, p. 139]. The page shows what holds today. Rosa, with the March case in her hand, would be left without an answer.

The dissertation states its limit frankly: it heard those who produce and look after the acts, and the author herself was part of the group. People who only need to find a rule in a hurry were not heard.

## The government that counted only what it chose to count
The cost of the proposal itself is the step most often skipped. The United Kingdom shows how.

In 2016, the government had a target of cutting 10 billion pounds from the cost of rules to business. The National Audit Office went to check. The decisions that entered the target added up to a reduction of 0.9 billion. Those that ministers had left **out** of the sum added up to an increase of 8.3 billion [@nao2016, p. 4, 7]. And the government did not know what the existing rules cost, so it could not say whether the target was ambitious [@nao2016, p. 6].

Going back to look was missing too. Of 83 decisions taken in 2011 and included in the sum, two had been reviewed and independently assessed five years later [@nao2016, p. 8].

The report grants one merit: the target made departments think about the cost of each new rule. Both sides fit in a small folder. Give each review an honest balance, with **everything** that came in and went out, including what somebody thinks "does not count". And set the day for checking whether the rule did what it promised.

## The document that hinders those who already know
Do more records consulted mean better work? Martine Haas and Morten Hansen tested the idea in a consulting company. They gathered 182 sales proposals and measured how much each team used internal documents and colleagues' advice. **Experienced** teams that used a lot of this material were more likely to lose. The new ones, in some cases, gained from it [@haas2004].

It is a study of one firm, with the teams' own accounts, and the difference may have other causes. It agrees with the scene on the river. Abílio does not need to open the folder to know whether the crossing is safe. If he is forced to, he loses the time in which he would be looking at the water. Tainá, in her third year, needs it. **A good repository is consulted unevenly**, and measuring its success by the number of visits punishes those who already know.

## Abílio's word
That leaves the wind rule, the hardest of the three, because it touches people who respect one another.

The logbook shows 18 nights with wind. On two of them, Tainá was in command of the ferry and wanted to stop. Abílio, on the quay, said it was all right. She crossed. Nothing happened. After the second, she remarked to Célia, with no tone of complaint: "I did not know I could say no".

**What each one is protecting.** Abílio protects the passengers and a knowledge that does not fit in a number: the colour of the water, the side the gust comes from. He also protects his own place, and that is human. It was his word that kept the river free of accidents for years. Tainá protects the right to answer for the boat she commands. Saulo wants a rule that does not leave him exposed if something goes wrong. Célia needs the three to go on working together on Monday.

**Writing it as it is** would mean recording "the word of the most senior master holds". It is faithful to the custom and has two defects. It takes the decision away from whoever is on the boat. And it depends on somebody who is going to retire.

**Writing a number** solves something else: "above so many kilometres an hour on the quay's gauge, nobody leaves". It holds for everyone and offends nobody. The price is that the number does not see the gust. There will be nights below it when nobody should cross, and nights above it when Abílio would cross safely. And with a number on the wall, people start looking at the wall.

**Giving the final word to whoever is in command** is the third: "any master may decide not to leave, with no need to justify it at the time; nobody may order another to cross; when in doubt, the most experienced is called, and gives advice". Abílio's knowledge stays in the process, as advice. The price is real: he loses the last word, he will notice, and he may read it as distrust.

The lesson takes the third, together with the number as a ceiling. No master leaves above it; below it, whoever is in command decides. The limit itself is not a choice for the company alone. Safety of navigation has an authority of its own, and Célia asks it before writing any value.

**How to tell Abílio.** Before everybody else, and in person. "I found 18 cases of wind in the logbook. In all of them your word decided, and there was no accident. I do not want that to depend on your being on the quay. Will you help me write down what you look at before you say it is all right?" The question is sincere. The record ends up with a list of signs written by him, under his name. If he refuses, Célia writes it all the same and notes the disagreement, in his words.

What she does not do is use Tainá's two cases as an example in the meeting. They were told in confidence. The logbook already holds the facts, and does not hold the conversation.

Research supports including him by another route. Ostrom reports experiments in which groups that talked to one another looked after a common resource better than groups subject to a rule from outside, with weak inspection [@ostrom2009, p. 425-426]. And one trait of the long-lasting organisations she studied is that most of those affected take part in making and changing the rules [@ostrom2009, p. 422]. A ferry is not a forest, and a company has a hierarchy. The point that carries across is modest: **whoever helped to write the rule has more reason to follow it when nobody is looking.**

*One step up.* For a director, the scene is about succession. A safety decision that lives in one person's head is a risk for the company, even when the person is excellent, and **above all** when they are. Her question to Célia would be: "which other decisions of ours stop if somebody falls ill tomorrow?".

## The kindness of the director who left
Ivo's question about the teacher looks like the smallest of the three: seven trips in 60 days. It is the one that divides people most.

The previous director said, over lunch, that she did not need to pay. She crosses to teach at the island school, and the fare would eat into her salary. Odete heard it and passed it on. Since then, whoever works on the quay waves, and she goes through. This year four other people joined the school. Nobody told them anything, and they pay.

Ivo does not want to end the exemption. He wants to know **whose it is**. If it belongs to the teacher, it is a personal favour, and her colleagues are right to find it unfair. If it belongs to the job, it holds for all five. If it was the director's, it ended when he left.

Saulo has two reasonable answers. *An exemption for those who work at the island school*, in writing, with a review date and its cost in the budget. It is fair among equals and opens the queue: the nurse at the health post and the postman also cross for work. *An end to the exemption in January*, with notice. It is clear, and the company makes the news for charging a teacher after all those years.

The lesson takes the first, with the criterion said out loud: a public service provided on the island, by somebody who does not live there. The criterion answers the nurse and the postman before they ask.

What will not do is to discover the exemption and suspend it on Monday, "until we decide". The teacher acted in good faith, under a practice everybody knew. The law quoted at the start of the lesson protects that kind of trust when the past is judged [@lindb, art. 24]. For the future, the company may change. It owes her notice, given in private and before the poster goes up.

*One step up.* A director would notice that a rule spoken over lunch is a way of governing. It earns gratitude for whoever grants it and leaves the bill to whoever comes next. The question she would ask on taking up a post: "what did my predecessor promise by word of mouth, and to whom?".

## The page that ends in "we don't know"
A repository of decisions comes to look as if it knew everything. People learn to hide what they did not understand, and the doubt returns every year with another face.

The author also keeps the page of the problem without a cause. One night, the ticket system on the hill stopped, and restarting it worked. The page says: the exact **symptom**, with the time; what it **is not**, with the evidence; the three explanations that still fit; **which observation would tell them apart**; what to do if it returns. And it ends with "cause unknown".

This helps twice. At the next stoppage, whoever is on call rules out what has already been ruled out. And newcomers see, on the second day, that here one may write "I don't know". Marisol said later that it was this page that made her leave the question about the cable.

There is a firm limit: a security failure does not go into it. It goes through its own channel, with restricted access. And if the list of unknown causes only grows, the defect is no longer in the page.

## The cost that falls on whoever was not in the room
- **Whoever gained from the spoken rule.** The teacher did not pay. As soon as somebody writes the question, the kindness becomes an expense and needs an owner. She may lose something she held on trust. Talk to her before deciding.
- **Whoever followed the old rule.** Foot passengers used to a single queue. The paper changed on 1 September; the habit takes longer.
- **Whoever looks after the page.** Somebody is going to close dates, chase answers and hear complaints. If it is "everybody", it will be nobody.
- **Whoever was cited without knowing.** "Masters consulted" put three names on a decision that one of them did not agree with. Asking for the sentence before citing is cheap.

## When not to write
Some rules work **because** they are not written. A member of staff waits two minutes for somebody running up with a child in their arms. Write "tolerance of two minutes" and tomorrow somebody will demand the two minutes, watch in hand, on a rainy night.

Three questions separate what to record from what to leave in peace. Does a newcomer get hurt, lose money or face embarrassment by not knowing? Do two people apply the rule in different ways? Does it depend on a single person? Three "no" answers recommend leaving it as it is.

And do not set up a repository for six decisions of a team that has lunch together. One page will do, and it is already the repository.

::: limite What this part supports
NASA, the university and the British government are cases, with measures of use and of counting, and not of benefit. The study of consultants shows an association. The result on internet communities comes from moderating comments, and the bridge to companies is ours. Rio Manso Crossings is invented. Célia's script is the author's practice: it has a logic, it was useful to whoever used it, and no study we found compares it with another.
:::

# agora
## Two weeks to review a folder of up to thirty records
One person leads, with half an hour a day from people who know the house. It is the author's practice, in the order in which each step helps the next.

**First week: look.**
1. *Monday.* Write down whom the review is for and which question that person has to answer in a minute.
2. *Tuesday.* Spread out the records and group them by the questions of people at work. Note the empty spaces.
3. *Wednesday and Thursday.* Take a place where the work leaves a trace: a logbook, tickets, the messages of a channel. Set aside the cases no record explains. Stop at forty.
4. *Friday.* Group the cases. Take each group to somebody who has been there long, with the case in hand, and ask what it was.

**Second week: decide.**
5. *Monday.* Give each record a verdict: keep, update, replace in part, close, ask for the answer. One line of reason.
6. *Tuesday.* Write the rules found in two parts: what is done today and what is proposed.
7. *Wednesday.* Note the predicted risks that did not come and the ideas set aside.
8. *Thursday.* Do the sum against yourself: how many come in, how many go out, who will look after them.
9. *Friday.* Set up the page of questions and test it with somebody from another shift.

If there is only one day, do steps 2 and 3 with ten cases. They are the ones that surprise most.

## What is asked, and of whom
The review ends in requests. The first screen brings one per role, in the order in which the answers unblock the rest. Célia's:

| order | to whom | request | by | what it unblocks |
|---|---|---|---|---|
| 1 | Abílio | write with me the signs you look at before crossing | 5 Sept | the wind record |
| 2 | navigation authority, through Saulo | what wind limit applies to our ferries | 12 Sept | the ceiling in the same record |
| 3 | the three masters consulted | each says, in one sentence, whether they agree with the extra trip | 19 Sept | T-09 |
| 4 | Ivo and Saulo | teachers on the island: exemption for all, for none, or with a set end | 30 Sept | the open question about fares |

There are four rows, and none asks for "awareness" or "contributions". How to build that screen for whoever decides is in [aula:umapagina].

## Sentences for the difficult conversation
**For whoever keeps the rule in their head.** "I noticed that everybody asks you this. I want you to be able to take a holiday. Shall we write it together? The text goes out under your name."

**For whoever says there is no rule at all.** "It may be so. On the 14th three cars went to the front. What would you have told the fourth driver?"

**For whoever wants to delete the old ones.** "They leave today's page and stay in the history. In the last complaint, it was the old one that saved us."

**For whoever wants to write everything.** "Every extra rule delays the next change to it. Who gets hurt if this one is left out?"

**For whoever had an idea refused.** "It is recorded with your name, the reason and what would bring it back. If the reason changes, tell me before I notice."

## The form for a record inside the set
A record good on its own already has context, decision and consequences. To live in a set, it gains six fields at the top.

| field | example, "foot passengers by the gangway" |
|---|---|
| question it answers | who boards first? |
| holds from, to | 1 September 2026, with no end date |
| for whom, for what | foot passengers and pushed bicycles, on ferries with a gangway |
| takes what from which | from T-01, only foot passengers on those ferries; the rest of T-01 continues |
| if it crosses another | funerals and animals follow their own rules |
| who answers | Odete |

The fourth and fifth fields are the ones that prevent overlap. If the writer cannot fill them in, she has not read the neighbours yet.

## The test of ten questions
Before announcing the page, find out whether it answers. Choose ten questions somebody really asked in the last month. Mix them: five about today, three about a past date, one about a crossing and one that has **no** answer in the set.

Hand them to two people who took no part in the review, one new and one long-standing. Time them and note three things: whether they found it, whether the answer was right and whether they had to ask somebody.

| result | what it means |
|---|---|
| finds it quickly and right | the subject is well named |
| finds it quickly and wrong | there is an overlap, or a "replaced in part" that does not say which part |
| takes long and finds it | the name of the subject is yours, and not the searcher's |
| asks somebody | you have found one more rule that is not written |
| makes up an answer for the one that does not exist | the page does not show the empty spaces |

The last row matters most. A page that does not say "there is no decision" invites each person to fill the silence with their own guess. And, on the test form, do not put the name of whoever got it wrong: the test is of the page.

## The front door, filled in and blank
It fits on one sheet and promises twenty minutes. This is the one at Serra do Sino, shortened.

| part | filled in |
|---|---|
| what it is | three systems: tickets, rota and workshop; eleven people look after them |
| who looks after it | tickets, Edite; rota, Custódio; workshop, Valter |
| never done | changing by hand what is in use. Exception: the workshop may always stop a tram |
| how a change travels | copy, change, check, rehearsal, a second person, live |
| first loop | change a word in the pretend timetable; book the rehearsal on the whiteboard |
| five decisions, in this order | 2019, 2021, 2022, 2023, 2025 |
| what nobody understands yet | the stoppage of 3 November |
| checked against the system | 14 August, by Marisol |

And the table that gets the most use, by question:

| I want to know | open |
|---|---|
| which rule is valid for tourists today | the ticket reference |
| why there is no card for tourists | the 2022 decision |
| what to do if the ticket office stops | the ticket office runbook |
| how the three parts connect | drawing 1, checked in August |
| whom to ask | the second line of this sheet |

To copy, with the fields that are missed when empty:

| part | where you work |
|---|---|
| what it is, in one sentence | |
| who looks after each part (role, and today's name) | |
| what is never done, with the only exception | |
| how a change travels, in up to six words | |
| first loop: the useless change and where to book | |
| five decisions, in order of time, one of them replaced | |
| what nobody understands yet | |
| ten questions, and the text that answers each | |
| checked against what, on __/__, by **the last person to arrive** | |

The last line is the best trick on the page. The person who has only now arrived is the only one who still trips over it.

## Three jobs in the week new people arrive
**The principal** chooses the five decisions, writes the front door and reads the pages of "what I did not understand". It is her task to have the set make sense. She does **not** become the living guide to the place, answering from memory what should be in writing. And she gives nobody a mark: what is being tested is the repository.

**The manager** finds the hours for those who go along, and takes them from somewhere, said out loud. He agrees the first real task at the end of the week, and not before. He does **not** forward the folder and call it an arrival. Nor does he use "days to the first change" to compare Marisol with Clóvis.

**The director** asks one thing a quarter: "what did the last person to arrive find that was wrong?". If the answer is "nothing", either the place is perfect or nobody felt free to say. He does **not** ask for a count of documents. A target for records brings records, and not decisions.

One measure serves all three, and it comes from the adr_hub review guide: ask a person who has recently arrived to find out **which rule was valid on a certain day**, and see whether they find it or need to ask someone [@adrhub, review guide]. On the hill, the three found it in 3, 4 and 11 minutes. Valter answered from memory in ten seconds, and got it wrong: he remembered the newer rule.

## Working with AI: what it reads, tidies and cannot see
The part "To remember" discusses the machine that answers instead of the folder. Here, the work of maintaining the folder. There are three uses, from the safest to the least safe.

**Rearranging for newcomers.** Zixuan Feng and colleagues made a tool that cuts onboarding documents into tasks, with a visual map. They tested it with 14 people new to an open project, seven in each group. With the rearranged version, they completed 20 of 21 tasks. With the original documents and a chat assistant alongside, 13 of 21 [@feng2026, p. 26]. It is a small group, and those who measured are those who built it. The lead is a good one: **tidying the text beforehand helped more than putting a conversation on top of untidy text**.

**Finding what contradicts itself.** Ask for pairs of texts that disagree, drawings that show something no decision mentions, records that quote a number that has aged. The cable on the hill is a question of this kind. The list comes back with false alarms, and a person opens each item.

**Checking whether the place obeys its decisions.** Here more care is needed. Ruoyu Su and colleagues gave four models 980 records from 109 projects, with the code alongside. The best one was right on 91% of a sample checked by people [@su2026, p. 6 and 7]. But when the code was not enough to judge, it recognised this only 69% of the time [@su2026, p. 8]. In the rest, it gave a verdict anyway. And the largest group of errors, 39 of 92, was in infrastructure and deployment [@su2026, p. 8]. A cable is infrastructure. No model, reading the whole folder, would see that it does not exist.

| the machine | the person | how to check it |
|---|---|---|
| drafts the front door from the records | chooses the five decisions and cuts | someone new tries to use it, with a clock |
| lists contradictions | decides which text is right | opens both, at the passage quoted |
| proposes what each drawing shows | goes to the place and signs the stamp | date and name of whoever went |
| answers with the number of the record | doubts it when no number comes | opens the record |

What it never does: sign a check, or turn a common practice into a rule of the place.

## The following week, in minutes
About five hours, by the lesson's estimate. If someone arrives this month, start now.

| day | what to do | minutes |
|---|---|---|
| Monday | write on the first line of ten texts: guide, reference, runbook or record | 40 |
| Tuesday | list the ten questions people ask you most, and the text that answers each | 45 |
| Wednesday | choose five decisions that tell the story, with one that was replaced | 40 |
| Wednesday | put the stamp on three drawings, going to see what they show | 75 |
| Thursday | do the first loop with your own hands, noting each stumble | 60 |
| Friday | ask the last person to arrive to use the sheet, and only watch | 30 |
| Friday | cut from the sheet what they did not use | 15 |

With one hour only, do Thursday's. Those with years in the place discover there the permissions they forgot they have.

::: exercicio The missing stamp
A veterinary hospital has four drawings on its home page. (a) "Network of the rooms, updated in March", made from memory by someone who has left. (b) "Examination flow, checked against the system on 2 May, by Nara". (c) "New wing, final version", with no date; the wing is still being built. (d) "Backup of examinations", copied from the manufacturer's manual. The director wants to use all four to buy equipment tomorrow. What do you say about each one, and what do you do today?
:::
::: solucao
(a) Checked against memory, by someone who can no longer answer: it is not known whether it holds. (b) It is the only one that supports a purchase, and only for what has changed little since May. (c) It is a plan. It needs the word "plan" at the top; whoever buys from it buys for a room that does not exist. (d) It is common knowledge, and not a decision of this hospital: it says how the product may work, and not how it was connected here.

Today: go to two rooms with drawing (a) in hand, for an hour, starting with those the purchase affects. To the director: "with (b) we can buy tomorrow. The other three need a day. If the date cannot change, buy only what depends on (b)."

**Marking, from 0 to 5.** Tells the plan from the picture in (c) (1). Sees that (d) is not the hospital's decision (1). Points out the weak source of (a) (1). Proposes a check that fits today (1). Gives the director a partial way out, and not a "no" (1).
:::

**One step up.** A director reads the cable case and asks how much was lost. The better question is why 26 payments crossed desks that trusted the drawing. Each signature was right. Nobody had the task of going to look.

## Exercises
::: exercicio Basic: a verdict and a reason
A music school reviews four records. (a) "Choir rehearsals on Tuesdays", and the choir ended in 2024. (b) "Instruments on loan to the 34 pupils", and today there are 51. (c) "Replacement lessons only with 24 hours' notice; holds for group and individual lessons", and individual ones now have a rule of their own. (d) "Decision to be confirmed with the families", from March, with nothing more. Give the verdict and say what you would write.
:::
::: solucao
(a) Close, with the date on which the choir ended. Do not delete: the record explains why the room was taken on Tuesdays. (b) Update, with a note that points to the list of pupils instead of changing 34 to 51. (c) Replace in part: "still holds for group lessons". (d) Ask for the answer. The record is open and may have been treated as decided for months. Ask too what was done in the meantime.
:::

::: exercicio Basic: what comes back into force?
At Alameda, answer and justify. (1) Exception E-03 is cancelled on 1 April, before its end. What holds for the partner on the 2nd? (2) D-19 is cancelled on 1 June, with no substitute. What holds on the 2nd? (3) What would you write when cancelling D-19 so as to leave no doubt?
:::
::: solucao
(1) D-19. The exception suspended the general rule for one case; without it, the general one appears again, because it never stopped holding. (2) Nothing, until somebody decides. D-12 was closed, and the logic of Brazilian law is that the old rule is not restored because the new one fell [@lindb, art. 2, § 3]. Each team will suppose something. (3) One of these two sentences: "from 1 June the rule of D-12, repeated here, holds again", or "from 1 June there is no rule; Bento proposes one by the 10th; until then, the screen stays as it is".
:::

::: exercicio Intermediate: how much silence proves
A record predicted delays in the delivery of bread when the bakery changed supplier. In 20 weeks there were none. (1) Up to what weekly chance of delay is this result compatible with, by the 5% criterion? (2) How many weeks without delay would be needed to support "less than 2% a week"? (3) Find a reason to distrust the sum even with 200 weeks.
:::
::: solucao
(1) $1 - 0.05^{1/20} = 13.9\%$. The $3/n$ rule gives 15%, a little above, because 20 is still few. One delay every seven weeks is not ruled out.

(2) We need $0.98^n \le 0.05$, that is, $n \ge \ln 0.05 / \ln 0.98 = 148.3$. That is 149 weeks, almost three years.

(3) The sum assumes weeks that are alike and independent. If the 200 did not include a lorry drivers' strike, they say nothing about one. It is also worth checking whether a delay would have been **noted**. Zero records and zero delays are not the same thing.
:::

::: exercicio Advanced: the partial replacement that left somebody out
A library has rule B-4: "14-day loans for all books and all readers". On 1 May it accepts B-9: "30-day loans for teachers". On 1 June it accepts B-11: "books on the entrance exam list: 7 days". None mentions the others. (1) Which cases have more than one answer on 15 June? (2) Write the notes B-4 ought to have received. (3) Propose the sentence that settles the crossing and say whose decision it is.
:::
::: solucao
(1) B-4 is still whole, because nobody said it had lost any cases. A teacher with an ordinary book has B-4 and B-9. A pupil with a book on the list has B-4 and B-11. **A teacher with a book on the list has all three**: 14, 30 or 7 days.

(2) On 1 May: "replaced in part by B-9 for teachers; still holds for other readers". On 1 June: "replaced in part by B-11 for books on the entrance exam list; still holds for other books, except for teachers (B-9)".

(3) A sentence in B-11: "holds for teachers as well", or "does not apply to teachers". No automatic order settles it well. The newest would give 7 days; "teacher" and "book on the list" cross without one being inside the other. The choice belongs to whoever answers for the collection, and depends on a concrete question: how many copies are there? With two copies and sixty candidates, 30 days in one teacher's hands is a problem. With forty, it is not.
:::

::: exercicio Qualifying: the market in the square
**The case, fictional.** The association that runs a Saturday market has 64 stalls and nine written rules. The new chair, Jurema, asks you for a review in three weeks. You receive:

1. Rule F-2, from 2017: "places drawn by lot every January among the 48 stalls".
2. Photographs of the last six Saturdays. The four corner stalls always belong to the same families.
3. The words of a stallholder: "the corners belong to those who founded the market. Everybody knows that".
4. Rule F-6, from 2022, allowing loudspeakers, with a risk noted: "neighbours may complain". No complaint has been recorded in 80 Saturdays. The association has no channel through which neighbours can complain.
5. Rule F-8, from 2025: "disposable plastic is banned, after hearing the food stallholders". There are no minutes of the conversation. Two of them say they were not heard.
6. A letter from three new stallholders, all women: they sell less, have never obtained a corner and are thinking of leaving. They ask that their names not be read at the assembly.
7. A proposal from the treasurer: put everything into a single set of regulations, twelve pages long.

Write to Jurema: the verdict on the three rules mentioned, what to do with the unwritten rule, the answer to the treasurer and the order of the conversations.
:::
::: solucao
**F-2: the most delicate.** The text orders a draw for every place. The practice leaves four out. These are two questions. The "48" is an old number and is settled by a note pointing to the register. The corner is a rule in use that **contradicts** the written one. You cannot choose the verdict alone. What goes to the assembly is the fact, with the photographs as a count and without the names: "the rule says a draw; over six Saturdays, four places did not change".

**The corner rule.** First record it as a practice found: what is done, since when, who told us. Only then the proposal. At least three can be defended: draw lots for everything, as written; recognise the corners of the founding families, with an end date or a larger contribution; or rotate the corners each quarter. The law gives useful guidance about the past: whoever followed a practice known to all should not be treated as an offender [@lindb, art. 24]. That protects the families from being charged retroactively. It does not give them the place for ever.

**F-6: silence does not prove.** No complaints in 80 Saturdays looks like a lot: by the sum, the risk would be below 3.7% per Saturday. The sum does not apply, because **there was no way to complain**. The verdict is to keep it, with an honest note, and open a channel. If there is silence after three months with a channel, it begins to be worth something.

**F-8: open.** The text asserts a consultation that two people deny. Accuse nobody. Ask all the food stallholders, in writing, within a week, and record the answers, including those against. Meanwhile, the rule stays in force, with a notice that it is under review.

**The treasurer.** The single set of regulations has one merit: a single place to look. The price is that every small change reopens twelve pages, and that the history is lost. Offer what he wants without the cost: a page of questions in front, with the separate rules behind.

**The order of the conversations.** First the three stallholders, in private, to learn what can be said and how. Then the four families, **before** the assembly, so that they do not see themselves in the photographs in public. Then Jurema. Only then the assembly. The letter is neither read nor mentioned. The argument about inequality stands on the count of sales per place, if the association can gather it without exposing anybody.

**What does not stand up.** Deleting F-2 because "it is not followed"; holding the draw next Saturday by surprise; writing the corner practice as if it were an old decision.

**Marking, from 0 to 10.** Two points for separating the practice found from the proposal. Two for noticing that the silence in F-6 is worth nothing without a channel. One for the note about the number. One for F-8 left open, without accusation. Two for protecting the three stallholders and telling the families beforehand. One for the answer to the treasurer with gain and cost. One for prudent use of the law. Points are lost by anyone who proposes a solution for the corners as if there were only one.
:::

## A piece of research that fits in a semester
**Question.** What share of an organisation's choices is explained by the written rules?

**Method.** Choose an operation that leaves a daily trace. Draw 200 out-of-the-ordinary events at random. Two people, separately, try to explain each one with the existing records. Those left over are grouped, and each group is taken to three long-standing people and three new ones, with the same question: "what was this?".

**Data.** The proportion explained, the agreement between the two readers and the difference between long-standing and new. With 200 cases, a proportion of 60% carries an uncertainty of some 7 points on each side.

**Threats.** The trace keeps only what somebody thought worth noting. Highly respected rules generate no event: nobody notes that the funeral went through if going through is normal. People may give a fine reason for a habit. And some of the rules found may expose somebody: agree beforehand what will be done with them.

**What would change practice.** If almost everything missing fits in three or four rules, as in the invented case of Rio Manso, it is better to look for those few than to buy a tool.

# lembrar
## What is firm and what is a bet
| statement | what it rests on |
|---|---|
| Periods that touch give one answer a day | the lesson's proof |
| Zero events in $n$ occasions does not rule out a risk of up to about $3/n$ | the lesson's proof, for occasions that are alike and independent |
| Past decisions contain criteria that the written rules do not | an experiment with internet communities |
| Making consultation compulsory does not make people consult | an audit of one agency, with 28 managers |
| A survey of rules leaves some behind | one university: 24 acts found after the first count |
| Célia's review script works | the author's practice, with no comparison with alternatives |

## Write everything, or leave custom in peace?
::: debate Two ways of respecting the people who do the work
**Write.** A spoken rule favours whoever is already inside. The newcomer errs in public, and whoever knows the old hands knows whom to ask. Putting it on paper levels things. It also allows disagreement: nobody contests "everybody knows that".

**Leave.** Groups that look after something common well tend to have rules in use fitted to the place and made by those who live them [@ostrom2009, p. 422]. Freezing them in a text may take away the adaptation, and the text comes to belong to whoever holds the pen.

**In what conditions each is right.** It depends on what it costs not to know and on how much the case varies. Wind, money and a place in the queue call for paper: the mistake hurts or is unfair. Small kindnesses, with many variations, live better without it. In between lies a way out that this lesson used: record **the practice**, saying that it is a practice, without turning it into an order.
:::

## Do rules breed rules?
::: debate Does a folder grow on its own until it suffocates?
**Yes, say intuition and experience.** Every problem becomes a rule, and none leaves.

**The data are less dramatic.** Martin Schulz followed the production of rules at an American university. The larger the set, the **slower** the rate of new rules. His explanation: with more situations covered, fewer surprises appear, and the organisation also learns less from them [@schulz1998]. Xueguang Zhou, in the hundred-year history of a university, saw that rules are **born** of crises and pressures from outside, and **change** through an internal process of learning [@zhou1993]. Nikolaus Beck and Alfred Kieser studied twenty years of personnel rules in a German bank. The size of the set did not block changes. Longer rules, though, did change more [@beck2003].

**What to take from this.** These are three organisations, read in the abstracts, with formal rules from times before the internet or close to it. They deny the explosion and do not promise tidiness. Beck and Kieser's finding speaks to the market's treasurer: a larger text tends to be touched more often. And Zhou's explains why the repository ages in calm times: without a crisis, nobody opens the folder. That is why the review needs a date.
:::

## When the machine answers instead of the folder
An assistant reads the whole folder and answers Tainá in one sentence. It is tempting, and it can help. Three cautions follow from what we have seen.

The first: it reads only what was written. Without the wind rule on paper, it will answer confidently from what there is, and the empty space will sound like permission. The second: it needs to know the date of the question and what "replaced in part" left standing. A note saying what still holds helps the person and helps the machine. The third comes from the experiment with the communities: giving the model the official rules did not always make it decide like the people who moderate [@kim2025, p. 6]. Always ask for the record's number along with the answer. Without a number, it is a guess.

The opposite path is more promising. The same kind of technique that extracted criteria from removed comments might suggest unwritten rules from a logbook. It would be a start to a conversation with Odete, and not a substitute for her.

## Open problems
::: aberto Can unwritten rules be extracted from work records?
**Question.** Kim and colleagues showed that a model recovers criteria from moderation decisions, with many examples per community [@kim2025]. In a company there are dozens of cases, and not thousands. Does it still work?
**How to investigate.** Give the same logbook to a person and to a model, and take both lists to whoever has worked there longest. **Threat.** The model may find true patterns that nobody recognises as a rule, or that reveal favouritism. What to do with them has to be agreed beforehand. **What would change the conclusion:** the model finding rules that people confirm and that the human reading did not see.
:::

::: aberto What is it worth to record a refused idea?
**Question.** Does recording the refusal avoid repeating the discussion, or does it discourage somebody who would have a better version of the idea? In this search we found no study that measures both effects.
**How to investigate.** In an organisation with the habit, follow for two years the ideas that come back: how many returned because the condition changed, and how many out of ignorance. **Threat.** The ideas that did not come back are invisible. **What would change the conclusion:** finding fewer proposals from newcomers after the archive of refusals became public.
:::

::: aberto Who uses the history?
**Question.** Almost every page of rules shows what holds today. The UFSCar dissertation asks for the history as an improvement [@santosj2026, p. 139]. How many real questions need it?
**How to investigate.** Classify 300 queries received by a customer service: how many carry a date in the past? **Threat.** Whoever has given up finding does not ask. **What would change the conclusion:** a very low proportion, concentrated in one area: the history could stay with that area alone, and everybody's page would be lighter.
:::

## What to take away
A folder of correct decisions can give three answers to the same question. The remedy is to treat the set as a single thing, with subject, dates and a reading rule.

Four habits hold up almost everything. **On accepting the new, close the old in the same gesture and say what still holds.** **Look for the rules in the cases, before asking people.** **Note the risk that did not come and how far the proof reaches.** **Add up, against yourself, what your review puts in.**

And think of Tainá, at ten at night, with wind. If the folder is well looked after, she will not open it. She will know that she can say no, because somebody wrote that down with Abílio, and told her.
