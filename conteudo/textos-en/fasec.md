# ideia
## The promise is a sentence, and Phase C looks for the rows that make it true
"Account open in one working day" sounds like a promise about people and queues. For whoever designs data, it is a sentence that may be false. One day, someone will ask whether it was kept in Teresa's case. The answer will come out of recorded fields, or it will not come out at all.

The first pass gave each piece of data an owner. This part goes one step up: which data, exactly, supports the promise, how good it has to be, and what the bank does on the day two records contradict each other.

::: definicao Supporting a promise, in this lesson
A promise is **supported** by a set of data when someone who has that data, and nothing else, can say whether it was kept in each case. A piece of supporting data is a member of some set like that. If the data needed to decide is missing, the promise still exists in the advertisement and no longer exists in the proof.
:::

The definition separates two things that meetings tend to mix. The bank may keep its promise and be unable to show it. And it may show a handsome number without having kept it. Phase C looks after both: what has to happen, and what has to be recorded for someone to believe it.

## What the standard shows in public, and what this lesson did not read
TOGAF is a standard from The Open Group, with all rights reserved. Reading the text of the phases requires registration, and the public page does not reproduce it. So nothing here is a quotation from Phase C. What can be seen without signing in is already informative: among the series guides, the standard's page lists three on information architecture, covering customer master data, metadata and analytics [@c220]. The record page of the first says it deals with how to implement customer master data management in an organisation [@g21b].

The division into four domains, business, data, applications and technology, is described in the literature that studied the standard from outside [@kotusev2016, p. 5]. Phase C takes the two in the middle. This lesson deals with data. The applications half belongs to [aula:fasecapp], and the way the documents are organised to [aula:togafpartes].

## Three places to start, and each forgets something
People were arguing about which end of the thread to pull long before TOGAF.

IBM's Business Systems Planning was born in the 1960s, according to Kotusev's historical review. Later editions used the word architecture for the relation between business processes and classes of data [@kotusev2016, p. 1-2]. So the work started from **processes**, and data followed behind. Enterprise Architecture Planning, from the 1990s, adopted the four domains that TOGAF also recommends [@kotusev2016, p. 3 and 5]. There, describing **data** becomes a stage of its own. What happened to those who tried to describe all the data at once is told in [aula:catalogos], and it was not pretty.

This lesson starts from a third end, the **promise**. Each end has a blind spot.

| Start from | Good at finding | Lets through |
|---|---|---|
| Processes | Who uses what at each step | Data nobody uses today and someone will demand tomorrow |
| Data | Shared definitions, repeated registers | The reason for keeping each thing, and when to stop |
| Promise | What is missing to prove the agreement | Duties that are not in the promise, such as tax retention |

Michael Earl studied how 27 companies planned their systems, listening to managers outside IT as well. He found five approaches. The one that seemed to work best was not the most methodical. It was the one he called organisational [@earl1993]. We read the abstract, and it allows us to say no more than that. It works as a brake: the sheet in this lesson is an aid to the conversation, and not a substitute for it.

## Those who already knew how to support a sentence with records
Enterprise architecture came late to this problem. Three professions have worked on it for longer, and each lends a tool.

**Auditing** asks how much proof is enough. The Brazilian standard uses two adjectives: evidence must be sufficient, which is quantity, and appropriate, which is quality [@nbcta500]. It also says what to do when one source contradicts another. The auditor must decide which procedures to change or add to settle the matter, and think about its effect on the rest of the work [@nbcta500, item 11]. A contradiction is not a nuisance to hide. It is a task with a consequence.

**Safety engineering** asks how the proof connects to the sentence. Anyone who has to convince an authority that an aircraft or a plant is safe writes an **assurance case**: the claim, the evidence and the argument that leads from one to the other. In a 2015 report, John Rushby argues that each step of the argument should be deductive, so that all the doubt stays in the evidence, where it can be examined [@rushby2015, p. 6-8]. He also proposes looking on purpose for the **defeater**, the reason why that evidence might not guarantee that sentence. It is a remedy for confirmation bias, the habit of finding only what confirms what we already want [@rushby2015, p. 7, 8, 11].

**Database research** asks which rows an answer came from. Buneman, Khanna and Tan call a **witness** the set of values in a database that is enough to produce a given result of a query [@buneman2001, p. 324]. The word suits our case perfectly. The status "active" on the screen is a result. Which rows bear witness for it?

| Profession | The question | What the Phase C sheet gains |
|---|---|---|
| Auditing | Is the proof sufficient and appropriate? | A quality column and a procedure for contradictions |
| Safety | Does the argument join proof and sentence? | The search for the defeater before the launch |
| Databases | Which rows produce the answer? | The shortest list of fields, with nothing spare |

Combining the three is this lesson's proposal. In this search we did not find a published method that joins them for Phase C.

## An intact record may never have deserved trust
There is a fourth profession, older than the three, and it makes a distinction missing from almost every meeting on data quality. It is archival science. Luciana Duranti set it out in a short article in 1995.

A record is **reliable** when it can be treated as the very fact of which it is evidence. That depends on two things, and only on them: the form being complete and the procedure of creation being controlled. A record is **authentic** when it is the document it claims to be, with no substitution or tampering after completion [@duranti1995, p. 6-7]. Proving that it is authentic does not make it more reliable than it was at birth [@duranti1995, p. 7].

Bring this to Alameda. The time of the complete request is recorded in a database with backups, access control and a log of changes. Nobody touched it. It is authentic. And it restarted with every document resent, because the procedure that creates it was wrong. All the care in keeping it protected, to perfection, a time that never deserved trust.

| | Controlled creation | Loose creation |
|---|---|---|
| **Controlled keeping** | Supports the promise | An error, well kept |
| **Loose keeping** | It was good, and nobody guarantees that it still is | Rumour |

The top right-hand cell is the most common in companies that invested in technology before talking to those who type. Investment in keeping shows up in the budget. The conversation about creation costs an afternoon and shows up nowhere. The table is this lesson's; the two concepts are Duranti's.

The article also brings two demands of form that belong on the sheet: the date, which ties whoever writes to what was written, and the signature, which gives someone responsibility for the content [@duranti1995, p. 6]. Thirty years later, a field with no time and no author is still a draft.

## Data before applications, or the other way round?
The phase has two halves, and the order between them is a project decision. Four situations help you to choose.

| Situation | Start with | Why |
|---|---|---|
| Nobody knows which record counts | Data | Replacing the program keeps the quarrel, with a new screen |
| The replacement of a system is already under contract | Applications | The package brings its own definitions, and you need to know which to accept |
| The promise depends on an outside source | Data | The source's timing and coverage limit everything else |
| Two systems do the same thing for different audiences | Applications | The doubt is about function and audience; data comes next |

At Alameda, the doubt was who could say that an account exists. Data came first. The criterion is this lesson's own: **start with the half that holds the question nobody can answer.** And be ready to come back. The application matrix will show a system nobody remembered, it will create some data, and the sheet gains a row. That coming and going is the subject of [aula:iteracao].

## Balancing the books: another phrase with a definition
The word account has two meanings here, and the second comes from bookkeeping.

::: definicao Balancing and not balancing
Two records **balance** when they speak of the same fact, were made by different routes and agree case by case. To **reconcile** is to compare the two by a key, explain each difference and correct what is wrong. An explained difference stays on the list. A difference erased so that the total matches is something else, and has a worse name.
:::

The part about "different routes" is what gives it value. If the dashboard copies the number from the core system and is then compared with it, the two always agree. The comparison teaches something only when the second record could have disagreed.

## What belongs to the neighbours
In this lesson, the owner is the system that creates the data and the person who answers for it. The several ideas inside the word are in [aula:donosdados3], and the change of owner during a migration is in [aula:fonteverdade]. The role of those who keep and those who decide belongs to [aula:papeldado]. When data arrives early enough to be useful is in [aula:metricadado]. The shared format between systems is in [aula:canonico], and the ways out of a database split among many are in [aula:bancocomum] and [aula:bancoserv]. Here there is one thread: from the sentence in the vision to the recorded field, and back.

# imagine
## Where the team's list helps and what it hides
**Where it is right.** The two attendance lists are records of the same fact, made by different routes. Comparing name by name shows in minutes who is on one and missing from the other. And the allergy list, which nobody has, is the data that appears only when someone starts from the promise: "the snack will not harm anyone".

**Where it misleads.** On Saturday, the captain counts the people on the pitch and the doubt ends. The fact is there, in plain sight. A bank almost never has that pitch. If the time when Teresa sent her last document was not recorded, there is nowhere to go and look.

**What it hides.** The lists speak of people who did not read them. Someone with an allergy may not want their name on a clipboard in everybody's hands. All data that supports a promise is also data about someone, and keeping more proof than needed creates another problem. The part on what goes wrong returns to this.

# preveja
## We predict that the number exists because it is on the screen
Most people who look at a dashboard assume that the field behind the number means what the title says. The best documented case of that assumption we found comes from veterans' healthcare in the United States, and it starts before the scandal.

The network had a target: an appointment within 14 days. The clock started from the **desired date**, the date on which the patient or the professional wanted the appointment. In December 2012, the audit office of Congress published that the reported times were unreliable. The reason lay in the field. The policy and the training did not make clear how to record the desired date, and the number depended on every scheduler recording it in the same way. Three of them changed the date according to the slot available, which would make the reported wait look shorter than the one people lived through [@gao2012, highlights].

Notice what failed. The subtraction was right. The field had no owner. The rule for creating it was ambiguous. And whoever filled it in was the same person who had to fit the appointment in.

Two years later, the department's inspectors went to Phoenix. Local management said that 86% of primary care appointments took place within 7 days of the desired date. The inspectors sampled appointments from the same months, looked for the first sign that the person wanted care and estimated 59% [@vaoig2014b, p. 59]. Among new patients, management spoke of 50% within 14 days. The sample for the same month gave about 16% [@vaoig2014b, p. 59]. The story of the people waiting off the list is in [aula:medirea]. Here the design lesson matters: **the start of the clock is the most disputed data in any promise about time.**

::: exemplo The same dispute at Alameda
The advertisement says "one working day". Does the clock start at the first submission, at the complete request, or when checks accepts the request as complete? Each answer can be defended and each one changes the number. The third has an extra problem: whoever starts the clock is the one who will be measured by it.
:::

## We predict that someone will notice the mistake
"If it were wrong, people would have complained." The sentence assumes that people detect errors in data when they meet them. Barbara Klein, Dale Goodhue and Gordon Davis tested the idea in two laboratory experiments, published in 1997. Earlier literature said that people are poor at it. They showed that performance changes when the task openly includes the goal of finding errors, and when there is an incentive to do so [@klein1997].

We read the abstract, which does not give the size of the effect. The practical reading is this lesson's and has two sides. Do not count on spontaneous discovery. And do not conclude that people are no good at checking: ask for the check, say what kind of error to look for and allow time for it.

## We predict that equal totals mean equal records
This is the most common prediction and the most expensive. At the end of the day, the channel shows 118 open accounts. The core system shows 118 active accounts. The team ticks the green box and goes home.

The 118 on one side may not be the 118 on the other. Six people may see "open" without having an account, and six others may have an account without knowing. The difference between the totals is zero. The part on what unfolds shows how often this happens, and the part on the method proves why the total is blind to this error.

## We predict that quality is a property of the data
Diane Strong, Yang Lee and Richard Wang looked at data quality projects in organisations and argued that quality has to be defined with those who use the data. The text opens with a strong figure: in studies they cite, 50% to 80% of computerised criminal records in the United States were inaccurate, incomplete or ambiguous [@strong1997]. The figure is from 1997 and second-hand. The idea stands.

An audit guide from the United States Congress turns it into a working rule. Reliable data, there, is data that is **applicable** to what you want to know, **complete** enough and **accurate** enough [@gao2019, p. 4]. And the text warns that the assessment does not stamp the whole database. It holds for that data, in that use [@gao2019, p. 6].

The consequence takes apart a frequent question. "Is our customer base good quality?" has no answer. "Is the time of the complete request good enough to prove a deadline of one working day?" has one.

## A prediction to make before going on
Write it on paper, with a number. Out of every thousand complete requests in a month, for how many could Alameda prove that it met the deadline, if it had to show both times? Keep the paper. The next part does the sum.

# rodar
## Taking the sentence apart, word by word
The Alameda team takes the sentence from the vision and asks, of each word, which field stands for it. The case is still fictional, and so are the numbers.

| Word in the promise | What it means here | Field that stands for it | Where it is created |
|---|---|---|---|
| "account" | An account that receives and pays, not a register entry | Account number and active status | Core system |
| "open" | Usable by the person | Time of activation | Core system |
| "in one working day" | By the same time on the next working day | Working-day calendar, with local holidays | Nobody had thought of it |
| implied start | The last required document has arrived | Time of the complete request | Channel |
| "for you" | The person who asked, and not someone else | Request, evidence of identity | Channel and checks |
| within the law, unsaid | The decision followed the rule in force | Rule version | Nobody recorded it |

Two rows appeared without anyone asking for them. The holiday calendar is data, has an owner and changes. A branch in a town with a local holiday works with a different "working day". And the rule version, which the first pass had already found, comes back for another reason: the public promise does not mention it, and Brazilian law does.

What the sentence leaves out also counts. The bank did not promise to open an account for everyone. Does a refusal within the deadline keep the promise or not? The team decided that it does if the person receives the reason. Without that decision, two honest dashboards would show different percentages.

## How much the silence of eighty requests changes the conclusion
In the pilot month there were 1,000 complete requests. The vision promised that nine in every ten would have an account on time. The report arrived with this split.

| State of the record | Requests |
|---|---|
| Has both times, and the deadline was met | 862 |
| Has both times, and the deadline was missed | 58 |
| One of the times is missing | 80 |
| Total | 1,000 |

The first version of the slide said 93.7%. That is $862/920$: the sum uses only those with both times and does not say that it took eighty people out of the denominator. The eighty may all be on time or all be late.

$$ \frac{862}{1000} = 86.2\% \quad \text{to} \quad \frac{862 + 80}{1000} = 94.2\% $$

The 90% target is **in the middle** of the range. With these records, the bank does not know whether it kept the promise. To pass 90%, at least 38 of the 80 must be on time, because $900 - 862 = 38$. That is already a task: look for those eighty, starting with the ones missing for a single reason.

There is an order to the search. If the eighty came from the branch that lost its network on Thursday, they probably took longer, and assuming they resemble the others is optimism. The use of limits like these, instead of a guess, is in [aula:metricadado].

```svg alt="Scale from 80% to 100%. A blue band runs from 86.2% to 94.2%, with the 90% target inside it and the slide figure, 93.7%, near the right-hand end" legenda="The blue band is everything the records allow. To the left of the target the promise failed; to the right it was kept. The red dot picked a side without saying so."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The target falls inside the doubt</text><path d="M20 130H380" stroke="#64748b" stroke-width="3"/><path d="M20 124v12" stroke="#94a3b8" stroke-width="2"/><text x="20" y="156" font-size="15" text-anchor="start" fill="#a9b7c6">80%</text><path d="M110 124v12" stroke="#94a3b8" stroke-width="2"/><text x="110" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">85%</text><path d="M200 124v12" stroke="#94a3b8" stroke-width="2"/><text x="200" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">90%</text><path d="M290 124v12" stroke="#94a3b8" stroke-width="2"/><text x="290" y="156" font-size="15" text-anchor="middle" fill="#a9b7c6">95%</text><path d="M380 124v12" stroke="#94a3b8" stroke-width="2"/><text x="380" y="156" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><rect x="132" y="100" width="144" height="26" rx="5" fill="#6aaeff" fill-opacity=".4" stroke="#6aaeff" stroke-width="2"/><text x="127.60000000000005" y="92" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">86.2%</text><text x="281.6" y="92" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">94.2%</text><path d="M200 62V136" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="200" y="56" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">target: 90%</text><circle cx="267" cy="113" r="7" fill="#fb8b8b"/><path d="M267 122V180" stroke="#fb8b8b" stroke-width="2"/><text x="266.6" y="198" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the slide said 93.7%</text><text x="20" y="226" font-size="15" text-anchor="start" fill="#a9b7c6">862 proven on time + 80 with no record</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" repeatCount="indefinite" path="M132 113H276"/></circle></svg>
```

## Each day without recording has a different price
Three things are missing at Alameda: a single owner for the status, the rule version and the time of the first submission. The team can do only one per fortnight. The question in the first pass was what cannot be recovered later. We can put numbers on it.

There are close to 50 decisions per working day, because there were 1,000 requests in about 20 working days. A fortnight has 10 working days.

| Missing | What is lost per fortnight of waiting | Can it come back? |
|---|---|---|
| Owner of the status | 10 days with close to one person a day seeing the wrong screen | The record can. The fright cannot |
| Rule version | 500 decisions with no rule noted | In part, if the history of the rules can be trusted |
| Time of the first submission | 500 starts of a wait | Yes, for 6 months, from the technical log |

A naive reading of "what cannot be recovered" says to record the rule first. The table complicates it. The rule and the first submission have a way back, even if a poor one. The people with the wrong screen do not. And mending the status depends on changing the channel, which takes the whole fortnight. Keeping the history of the rules with start and end dates, on the other hand, is an afternoon's work.

The team did the history on the first afternoon, started on the status the next day and asked infrastructure not to delete the technical log. **Before choosing among three expensive fixes, look for the cheap version of each that holds back the loss.** This is the lesson's own advice, and it appears only when someone writes the third column.

## A number with recording errors misleads too
Now suppose the times exist and some are wrong. Rita sampled records and retraced the story of each one. Of those marked "on time", 4% had missed the deadline: when a person resent an unreadable document, the channel restarted the time of the complete request. Of those marked "late", 10% had been on time.

| Marked as | Requests | Really on time | Sum |
|---|---|---|---|
| On time | 862 | 96% | 827.5 |
| Late | 58 | 10% | 5.8 |
| Total | 920 | | 833.3 |

$833.3 / 920 = 90.6\%$. The number on the slide was 93.7%. Four per cent of errors in a field nobody was watching ate three points of the indicator and nearly all the margin above the target.

Epidemiology has known the problem since it began to use screening tests. Rogan and Gladen showed in 1978 that the proportion of positive tests is a poor estimate of how many people have the disease, and gave the correction [@rogan1978]. Our record is a test that is sometimes wrong. The care needed with the size of each group is in [aula:taxabase].

::: limite What this sum assumes
The 4% and the 10% came from a sample and have their own margin. The correction assumes that the error was the same all month. If the channel's rule changed on the 15th, do two sums. And the correction mends the average: it does not say **which** people were counted wrongly.
:::

## The day the right number is the worse one
Repairing a clock sounds like a data matter. See what happens to it at a fictional electricity distributor, which promises to restore power within 4 hours.

Safira, the principal architect, finds out that the clock starts when the field crew is **sent out**. Between the first call from someone left in the dark and the dispatch, 35 minutes go by on average. The promise sheet says "from the outage to the return". She corrects the rule and works out last month again.

| Ruler | Outages | Restored within 4 hours | Rate |
|---|---|---|---|
| Starts at dispatch | 12,000 | 10,920 | 91% |
| Starts at the first call | 12,000 | 9,360 | 78% |

Nobody worked any worse. There are 1,560 homes that were already waiting more than four hours and can now be seen. The target is 90%.

### Six bad weeks for a good piece of technical news
Valter, the operations director, asks for the change to wait. The shareholders' meeting is in six weeks. And something bothers him more: the field crews' bonus depends on the 90%. "There are people who climb poles in a storm. Am I to tell them they lost the bonus because you changed the clock?"

The customer relations area wants to publish now. Every day it hears the sentence "you say four hours and I waited five". The press will have its headline ready: *service falls by 13 points*. And the neighbouring company, which uses the dispatch ruler, will look better.

Each of them is right about something, and those left in the dark are not in the room.

### Those who look more, find more
Medicine has a measured case of this punishment. In hospitals in the United States, the rate of blood clots after surgery was a public indicator of quality. Karl Bilimoria and colleagues combined data from 2,786 hospitals. Those that ordered more imaging tests found more clots: 13.5 per thousand in the quarter that looked most, against 5.0 in the quarter that looked least. The hospitals with more signs of good structure followed prevention more closely and had a **worse** rate, 6.4 against 4.8 per thousand [@bilimoria2013]. The name for it is surveillance bias. Anyone reading the table would choose the hospital that looks less.

We read the abstract. These are associations, and part of the difference may come from sicker patients. Bringing this to a restoration clock is our own reading. The mechanism is what matters: **a measure that improves punishes whoever improved it, unless someone says that the ruler changed.**

### What Safira can decide, and what she cannot
She can say which ruler matches the promise. She cannot publish over the head of a director, nor promise the crews a bonus that belongs to the payroll. And one part is not up for negotiation with anybody: what has already been reported to the regulator with the old ruler. That goes to the legal team the same day, with both numbers, before any talk of dates.

For the rest, she takes Valter a proposal in four lines.

1. Both rulers come out together for three months, on the same page. The care this double count needs is in [aula:fasea].
2. The crews' bonus follows the old ruler until December. After that, the target changes together with the clock.
3. The 35 minutes become a piece of work with someone in charge. They belong to the call centre, and not to those who climb the pole.
4. Valter makes the announcement, before the shareholders' meeting, and not after it.

The fourth is the hardest. "We found out that we were counting wrongly", said by him in May, is a correction. Discovered by a shareholder in July, it is something else.

**The price.** The headline came out all the same. The neighbouring company stayed at 92% in the industry association's table. And Valter made the announcement without mentioning Safira's name, which upset her, until she noticed that he had not mentioned the head of the call centre either.

::: exercicio The five-sentence announcement
A library promises to answer requests to buy books within 3 days. It counted only the days on which the committee met. Counting every day, the rate falls from 88% to 61%. Write the announcement to readers, in up to five sentences, and say who should sign it.
:::
::: solucao
One version: "Until June, we counted only the days on which the committee met. Counting the days on which you wait, we answer 61% of requests on time, and not 88%. The work has not got worse; the old count was not yours. We will publish both numbers until September. The committee will now meet twice a week, and in October we will say whether that helped." It is signed by the head of the library, who promised the three days, and not by the person who found the mistake.

**Marking, from 0 to 5.** Gives both numbers and says which one matches the wait (2). Separates a change of ruler from a change in service (1). Says what will be done about the difference (1). Signed by whoever made the promise (1).
:::

**One step up.** A principal prepares the fall before mending the ruler: who loses money by it, who will ask, who speaks first. The distributor's chief executive decides, with her first reaction, whether there will be a second repair. If her question is "why did it fall?", the other areas will keep their clocks to themselves. If it is "what else are we measuring from our own side?", someone will raise a hand. And it was she who signed the bonus tied to the 90%, without asking where the clock started.

## The day when 118 and 118 were not the same thing
Now the reconciliation of one Tuesday, after the pilot, with more branches and about twice the traffic. The channel says it showed "open" for 118 requests. The core says it activated 118 accounts. The team compares them by request number.

| Comparison by key | Cases |
|---|---|
| In both | 112 |
| Channel only | 6 |
| Core only | 6 |
| Different requests involved | 124 |

Twelve differences, and none appeared in the total. The next step is to give each one a cause.

| Cause | Channel only | Core only | What to do |
|---|---|---|---|
| Turn of the day: one side recorded 23:58 and the other 00:04 | 3 | 3 | Wait a day and check that it disappears |
| Same request with the number typed differently | 1 | 1 | Correct the key and record who corrected it |
| Refused account that the channel showed as open | 2 | 0 | Tell both people today |
| Account opened at a branch, with no message to the channel | 0 | 2 | Send the message; find the path that was missing |

Six of the twelve were only the clock. Two were one key error seen from both sides. Four touched someone's life, and two of those were urgent: people about to use a card believing they had an account. **A list of differences with no cause treats all twelve as equal.**

```svg alt="Two columns of 118 cases. In each, 112 appear in both systems and 6 appear only in that one" legenda="The upper blocks are the same requests. The lower ones are different people. The total adds both blocks and hides the second."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">118 = 118, with twelve differences</text><text x="95" y="58" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Channel</text><rect x="20" y="68" width="150" height="112" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="95" y="120" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">112</text><text x="95" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">in both</text><rect x="20" y="186" width="150" height="46" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="95" y="206" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="95" y="225" font-size="15" text-anchor="middle" fill="#fb8b8b">channel only</text><text x="95" y="260" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">total: 118</text><text x="305" y="58" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Core</text><rect x="230" y="68" width="150" height="112" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="305" y="120" font-size="30" text-anchor="middle" fill="#e6edf3" font-weight="700">112</text><text x="305" y="146" font-size="15" text-anchor="middle" fill="#a9b7c6">in both</text><rect x="230" y="186" width="150" height="46" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="305" y="206" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">6</text><text x="305" y="225" font-size="15" text-anchor="middle" fill="#fb8b8b">core only</text><text x="305" y="260" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">total: 118</text><path d="M172 124H228" stroke="#a9b7c6" stroke-width="3"/><text x="200" y="114" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">=</text><text x="200" y="216" font-size="24" text-anchor="middle" fill="#fb8b8b" font-weight="700">≠</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M172 124H228"/></circle></svg>
```

## How often the total deceives
Suppose that missing and extra cases happen independently, at an average of three a day on each side, in the form that textbooks call Poisson: counts of rare, unconnected events. On almost every day there will be some difference. The total stays equal only when the number missing is exactly the number extra.

Adding up the cases in which the two numbers match and are not zero, the chance comes to 16.4%. Among the days with some difference, that is close to one in six. A team that checks only the total would sail past one bad day a week, more or less.

The model is generous. Errors often travel in pairs, because one swapped number creates a missing case and an extra one at once. In that case the total **always** matches.

## Checking every day or at the end of the month
If 0.5% of accounts are born with the wrong status, Alameda produces $118 \times 0.005 = 0.59$ errors a day. In 22 working days, that is 13. Whoever reconciles at the end of the month finds all 13 at once, with an average age of 10.5 working days. Whoever reconciles daily nearly always finds none, one or two, less than a day old.

The number of errors is the same. Three things change: how many people are wrong at the same time, for how long, and how well anyone still remembers the case. The last weighs most in an investigation, and no spreadsheet shows it.

::: experimento Do it with one of your own working days
Choose two places that record the same fact: orders and deliveries, attendance and payment, bookings and arrivals. Take a single day. Before comparing, write down how many differences you expect. Compare the total. Then compare by key, row by row, and give each difference one of these causes: clock, key, missing, extra or value. Keep the ones that do not fit. They are often the finding.
:::

# linhas
## Which data can be missing without bringing down the proof
The sheet in the first pass treats the five pieces of data as equals. They are not. Some can be rebuilt by another route, and others have no substitute. We can say this precisely, using the word that came from databases.

::: definicao Minimal witness and irreplaceable data
Fix one question that the promise provokes. A **witness** is a set of fields that answers the question on its own. It is **minimal** if it stops answering when any field is taken away. A field is **irreplaceable** for that question if, without it, no set of the remaining fields answers.
:::

The Alameda team listed the witnesses for leadership's three questions.

| Question | First witness | Second witness |
|---|---|---|
| Did we meet the deadline? | Time of the complete request and time of activation | Time of the complete request and time of the message to the person, when the message left within the deadline |
| Why was this request accepted? | Evidence and rule version | Evidence, time of the decision and history of the rules with the start and end of each |
| How long did the person wait? | Time of the first submission and time of activation | Technical access log of the channel, kept for 6 months, and time of activation |

::: teorema Irreplaceable means present in all of them
Suppose that adding fields never spoils the answer. A field is irreplaceable for a question that has an answer if, and only if, it belongs to every minimal witness for it.
:::

::: demonstracao
If field $x$ is absent from some minimal witness $T$, then $T$ answers without it, and $x$ can be replaced. That proves that every irreplaceable field is in all of them.

Now the converse. Suppose $x$ is in every minimal witness and that, even so, some set $C$ without $x$ answers. Remove from $C$, one by one, the fields whose absence does not prevent the answer. As $C$ is finite, the process stops, and what is left is a minimal witness. It does not contain $x$, because $C$ did not. Contradiction.
:::

The theorem is short and changes the order of the work. Read the table through it. The **evidence** is in both witnesses of the second question: lose it, and that is the end. The **time of the complete request** is in both of the first. The **rule version**, which looked like the most serious hole, has an alternative route: if the bank keeps the history of the rules, with start and end dates, and the time of each decision, the version can be deduced.

This does not absolve those who fail to record it. The alternative route requires the history to be right, the change of rule to have happened at the time written down, and no decision to have used the old version by mistake. Recording the version with the decision costs one field. Rebuilding it costs three assumptions. What the theorem offers is a way out for the past: the decisions made in March may still be explainable.

The first wait also has a way out with an expiry date. The technical access log disappears after 6 months. **A substitute with a deadline calls for action before the deadline**, and that row went to the top of the team's list.

```svg alt="Grid with four fields and two routes. The evidence appears in both; the rule version only in the first; the time of decision and the history only in the second" legenda="Each column is a set that answers the question on its own. The row ticked in both columns is the one with no substitute."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Why was this request accepted?</text><text x="232" y="62" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">route 1</text><text x="334" y="62" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">route 2</text><rect x="8" y="72" width="384" height="40" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="18" y="98" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">evidence</text><circle cx="232" cy="92" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="232" y="98" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><circle cx="334" cy="92" r="12" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="334" y="98" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><text x="18" y="142" font-size="15" text-anchor="start" fill="#e6edf3">rule version</text><circle cx="232" cy="136" r="12" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="232" y="142" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><circle cx="334" cy="136" r="12" fill="#0f1419" stroke="#475569" stroke-width="2"/><text x="18" y="186" font-size="15" text-anchor="start" fill="#e6edf3">time of decision</text><circle cx="232" cy="180" r="12" fill="#0f1419" stroke="#475569" stroke-width="2"/><circle cx="334" cy="180" r="12" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="334" y="186" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><text x="18" y="230" font-size="15" text-anchor="start" fill="#e6edf3">history of the rules</text><circle cx="232" cy="224" r="12" fill="#0f1419" stroke="#475569" stroke-width="2"/><circle cx="334" cy="224" r="12" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="334" y="230" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">✓</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">▲ evidence: irreplaceable for this question</text></svg>
```

## The full sheet: eight pieces of data and what each owes the promise
The matrix in the first pass says who creates and who reads. Supporting the promise needs other columns. This is the sheet filled in by the team.

| Data | Who creates it | Who answers for it | Quality the promise asks for | What it is compared with |
|---|---|---|---|---|
| Request | Channel or branch | Head of the channel | One number per request, never reused | The branch's list |
| Time of the first submission | Channel | Head of the channel | Exists for every request, even an incomplete one | Access log |
| Time of the complete request | Channel | Head of operations | Does not restart when a document is resent | Time of each document |
| Evidence of identity | Checks | Risk | Names the source consulted and the time | Stored reply from the source |
| Rule version | Checks | Risk | Points to a text that still exists | History of the rules |
| Time of activation | Core | Core operations | The time of the fact, not of the batch | First movement on the account |
| Account status | Core | Core operations | A single value, with a reason if refused | What the channel showed |
| Working-day calendar | Operations | A named person | Local holidays entered by the 1st of the previous month | The branch's calendar |

Three columns deserve an explanation.

**Who answers for it** is a person or a head of area, and not a system. The system creates, and someone has to pick up the phone when creation goes wrong. The difference between the two belongs to [aula:donosdados3].

**Quality** is written as a demand of the promise. "Time of activation to the millisecond" does not appear, because the promise speaks of a working day. "Does not restart when a document is resent" appears, because that took three points off the indicator.

**What it is compared with** is the column that almost no sheet has. If the answer is "nothing", the data is a statement with no witness. It may be right. Nobody has a way of knowing.

## How precise the clock needs to be
The core activates accounts and records the time in batches. The channel uses its own clock. When a request takes 23 hours and 50 minutes, was the deadline met?

::: teorema The band in which the clock cannot decide
Suppose each recorded time can differ from the true one by up to $e$. Let $D$ be the deadline and $r$ the duration worked out from the recorded times. If $r \le D - 2e$, the deadline was met. If $r > D + 2e$, it was not. In between, the records are compatible with both answers.
:::

::: demonstracao
The true duration $v$ is the difference between two times, each with an error of at most $e$. So $r - 2e \le v \le r + 2e$. If $r \le D - 2e$, then $v \le D$. If $r > D + 2e$, then $v > D$. For $r$ in the middle interval, take the start and the end with errors of size $e$ in opposite directions: one choice gives $v = r - 2e \le D$, and the other gives $v = r + 2e$. The latter passes $D$ whenever $r > D - 2e$. Both situations produce the same record.
:::

In the pilot, the core's batches run every 15 minutes, and the team used $e = 15$ minutes for both clocks. The blind band is one hour wide, from 23:30 to 24:30. Thirty-seven of the 920 requests with times fell inside it. Cutting the batch to 5 minutes shrinks the band to 20 minutes. That costs less than arguing about thirty-seven cases a month.

```svg alt="Bar from 22 to 26 hours. Up to 23:30 the deadline was kept, after 24:30 it was missed, and between them is a band with a question mark" legenda="The width of the yellow band is four times the error of one clock. A better clock shrinks the band. A looser deadline takes people out of it."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Where the clock cannot decide</text><rect x="30" y="70" width="128" height="50" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="158" y="70" width="85" height="50" fill="#3a3216" stroke="#facc15" stroke-width="2"/><rect x="242" y="70" width="128" height="50" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="94" y="100" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">kept</text><text x="200" y="100" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">?</text><text x="306" y="100" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">missed</text><text x="157.5" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">23:30</text><text x="242.5" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">24:30</text><path d="M200 54V68M200 122V130" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 4"/><text x="200" y="50" font-size="15" text-anchor="middle" fill="#e6edf3">deadline: 24h</text><text x="200" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">37 of the 920 requests fall in the yellow band</text><text x="200" y="202" font-size="15" text-anchor="middle" fill="#a9b7c6">error in each clock: up to 15 minutes</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M158 110H242"/></circle></svg>
```

The result also says when **not** to spend. If the promise were five working days and almost nobody came near the limit, the 15-minute batch would change no conclusion.

## Why the total is blind
The Tuesday of the two lists of 118 was not bad luck. It is a limit of the method.

::: teorema An equal total does not prove an equal record
Let $A$ and $B$ be the sets of requests recorded in two systems, each request with a unique key. Then $|A| - |B|$ equals the number extra, those only in $A$, minus the number missing, those only in $B$. The totals match if, and only if, extra and missing are equal in number. The records match if, and only if, both quantities are zero.
:::

::: demonstracao
Every element of $A$ is also in $B$ or is only in $A$. So $|A| = |A \cap B| + s$, where $s$ is the number extra. In the same way, $|B| = |A \cap B| + f$, where $f$ is the number missing. Subtracting, $|A| - |B| = s - f$, which is zero exactly when $s = f$. By contrast, $A = B$ means that no element is in one and not in the other, that is, $s = 0$ and $f = 0$.
:::

The same goes for money, with something worse: besides missing and extra cases, different values for the same key also cancel out. A payment of 50 entered as 80 and another of 80 entered as 50 vanish in the total.

This gives a ladder of checks. Each rung catches what the one before let through and costs a little more.

| Rung | Compares | Does not see |
|---|---|---|
| 1. Count | How many on each side | Swaps between cases |
| 2. Sum of values | Money on each side | Values that cancel out |
| 3. Key by key | Who is on each side | Different content under the same key |
| 4. Key and content | Status, value and time of each | The same error on both sides |
| 5. Case retraced with the person | The record with the world | Almost nothing; it is expensive, so it is a sample |

The fourth rung has a limit that deserves a name. If both systems copy from the same place, they are wrong together. Only the fifth, a dozen cases a month retraced with those who lived them, touches the world. That was the one that found the 4%.

## When the books do not balance: what to do, in what order
The sheet ends in an agreement written **before** the first error. Improvising that decision at six in the evening, with a customer on the line, always favours the system of whoever speaks loudest.

| Step | Who | By when | What the person sees |
|---|---|---|---|
| 1. Stop asserting what is in doubt | Channel | At once | "We are checking", with a time limit |
| 2. Protect whoever may be harmed | Customer service | The same day | A phone call, and not a screen |
| 3. Give it a cause: clock, key, missing, extra, value | Whoever reconciles | 1 working day | |
| 4. Decide which record counts | The owner of the data | 1 working day | |
| 5. Correct at the source, keeping the old value | The system that creates it | 2 working days | The final answer and the reason |
| 6. Correct the copies and tell whoever used the wrong one | Each reader | 3 working days | |
| 7. Ask whether the cause will repeat | Owner and architecture | Within the week | |

The first two steps come before the investigation on purpose. Finding out who was wrong takes a day. The person at the till with a card that is declined does not have that day.

Step 4 calls for care with a reflex: "the core counts". Counting comes from having authority **and** from the record being right. The owner of the data may look and say "ours is wrong". The ownership rule decides who speaks. It does not decide what is true.

Step 5 carries a duty that gets forgotten in a hurry. Correcting over the top erases the proof that the bank showed something else. Keep the old value, the time of the change and who made it.

## Two dates for every fact
Six of Tuesday's twelve differences were the turn of the day. They disappear when you separate the time something **happened** from the time the bank **came to know**.

| Request | Activated | Recorded | Tuesday's report, run on Tuesday | The same report, run on Wednesday |
|---|---|---|---|---|
| 5512 | Tuesday, 23:58 | Wednesday, 00:04 | not counted | counted |
| 5513 | Tuesday, 15:10 | Tuesday, 15:10 | counted | counted |

Tuesday's report changed on its own on Wednesday, and nobody was wrong. With both dates, the team can answer two different questions: "what happened on Tuesday?" and "what did we know on Tuesday night?". The second protects whoever made an honest decision with incomplete information.

The rule version follows the same logic. The rule applies from one date. It entered the system on another. A decision made between the two used what was in the system, and the record needs to show that.

## What leaves this half of the phase
The sheet is not the final product. It feeds the following phases, and those who run them need sentences that can be checked. The team turned each thing missing into a gap with four parts.

| Today | Afterwards | How to know it is done | Who receives it |
|---|---|---|---|
| Channel and core both record the status | Only the core records it; the channel shows it | A month of comparison by key with no difference in status | Opportunities phase |
| Nobody records the rule version | Checks records it with the evidence | Ten sampled decisions, retraced by someone from outside | Opportunities phase |
| The time of the complete request restarts | It does not change once recorded | A document resent in a test, and the time stays the same | Channel team, now |
| The bank does not know what the identity source leaves out | A written list, reviewed every six months | The list exists, with a date and a name | Legal and risk |
| Nobody compares the two systems | Daily reconciliation with causes | Thirty days of lists with every cause filled in | Operations |

The third column is the one that changes conversations. "Improve data quality" has no end. "Ten sampled decisions, retraced by someone from outside" has one.

Notice that the third row did not wait. It was a defect, with a two-day fix, and it was taking three points off the indicator. Not everything architecture finds is a matter for architecture. What goes on the investment list and what is settled today is the subject of [aula:lacuna], and following it through to acceptance belongs to [aula:requisitos].

The technology that will hold all this has not been chosen yet, and that is as it should be. The sheet tells [aula:fased] what it has to achieve: not losing the time of the fact, keeping the old value, delivering the partner's record even if the partner disappears.

## What Brazilian rules add to the sheet
The promise belongs to the bank. Some rows on the sheet are not its choice.

**Opening an account calls for cross-checking.** The National Monetary Council's rule on deposit accounts requires procedures that make it possible to verify and validate the identity and profile of whoever opens the account, and also the authenticity of the information given, including by comparing it with public or private databases [@cmn4753, art. 2]. It is a reconciliation required by regulation, done before the account exists. The information must then be kept up to date [@cmn4753, art. 2, § 4].

**An automatic decision calls for an explanation.** Brazil's General Data Protection Law gives people the right to ask for a review of decisions made solely by automated processing that affect their interests. Whoever decided must, on request, provide clear information about criteria and procedures, with trade secrets respected [@lgpd, art. 20]. Without the rule version, Alameda has nothing to provide.

**Correcting calls for notice.** Brazil's Consumer Protection Code gives people access to the registers and records about them, and to their sources. If they find an error, they can demand immediate correction, and whoever keeps the file has five working days to tell those who received the wrong information [@cdc, art. 43 and § 3]. It is step 6 of our order, written into law in 1990. To comply, the bank needs to know **who read** the old value, and the readers' column stops being decoration.

**Keeping calls for a reason.** The same law limits processing to the minimum needed for the purpose [@lgpd, art. 6, III] and includes, among its principles, the accuracy and currency of data as far as needed [@lgpd, art. 6, V]. The two sentences hold the sheet from both sides. A field that helps to answer nothing goes. A field that stays has to be right.

I read the rules in the official text or in that of the Chamber of Deputies, on 29 December 2026. Applying them to a real case is a matter for the legal team.

## When the owner lives outside the house
The reply to the identity query comes from outside. The bank reads it and does not create it. No internal meeting changes that, and the sheet needs four more rows for every piece of data like this.

1. **When it arrives.** The agreed time, and what the bank does if it is missed.
2. **What is missing by design.** Which people the source does not cover. Someone who is not in it is not a suspect. They are only someone it does not know.
3. **How it is corrected.** If the person says the source is wrong, who receives the complaint, and how long the correction takes to come back.
4. **What is kept.** The exact reply that arrived, with the time. The source may change tomorrow, and the decision was made with today's.

The second row protects people most. The next part begins with a Brazilian case in which it is worth billions.

# quebre
## A promise that depends on a record that does not arrive
When a person dies, payment of their benefit has to stop. The promise is clear, and the social security institute cannot keep it alone. The data is born elsewhere: at the registry office, which records the death and must send it to a national system, Sirc, within one working day.

Brazil's Federal Court of Accounts examined that system in 2025. It found payments to 275,800 people who had already died, adding up to R\$ 4.4 billion between 2016 and February 2025, counting benefits and also civil servants' salaries [@tcu2025]. The causes fit this lesson's sheet one by one.

| What the court found | Row missing from the sheet |
|---|---|
| 13.1 million deaths outside the system | What is missing at the source |
| Families who do not go to the registry office | The fact never becomes a record |
| Registry offices that take more than nine days | When it arrives |
| 35% of records with identification faults | The quality the promise asks for |
| Differences from the federal tax register | What it is compared with |
| Gaps in the rules and lack of coordination between bodies | Who answers for it |

All the findings in the left-hand column are the court's [@tcu2025]. The right-hand column is this lesson's reading.

The row that teaches most is the second. A family that does not register a death is not defrauding anyone. They may live far away, have no money for the journey or not know that they need to; the court's news item does not give the reason, and these are this lesson's guesses. No improvement in the receiving system reaches that case, because the data was never born. **Before demanding quality from a record, ask what it costs someone to create it.**

The case also shows the dangerous side of correction. Among the orders is one to summon, for proof of life, those listed as dead who still receive payments [@tcu2025]. It is reasonable, and among those people there may be some who are alive and were recorded by mistake. For them, the letter that arrives says they are dead until they prove otherwise. Step 2 of our order, protect before investigating, was written with them in mind.

::: limite What we did not read
The figures come from the court's official news item, and not from the full ruling. The amount is an estimate made by matching databases, and matched databases are wrong at times too. The law and the deadline for sending were read there, and not in the legal source.
:::

## The decision went out, and the paper that explained it was not attached
The second story is that of the rule version, on a national scale. The institute decides part of the retirement claims automatically, from the register that holds each person's jobs, wages and contributions.

The court audited those controls in the 2021 accounts. In 70% of the cases checked, unresolved items in the person's register were ignored in the decision. The court warns that many people may be receiving **less** than they should. The statement from the register, which it calls fundamental to understanding the decision, was not attached to the electronic file. And there was no set interval for evaluating the quality of the decisions, nor a record of the problems found and what was done about them [@tcu2024].

Read it with the witnesses in hand. The statement is the evidence. Without it on file, a person who disagrees has to rebuild their own working life to challenge a sum nobody showed them. The loss from missing data seldom falls on whoever failed to record it.

Another audit, in the same year, went to the register. It found incomplete information on jobs and contributions, jobs at companies that do not exist and dates earlier than the opening of the company. And it ordered a study of a change to prevent the contribution period in the register from differing from the period shown on the benefit statement [@tcu2024b]. These are two records of the same fact, in the same house, that did not balance.

Three years earlier, the court had already compared the payroll with the databases of the tax authority and the electoral courts. In December 2020, 5.2 million records, or 11.1%, had some degree of mismatch. Among the causes were typing, the migration of data between systems and the lack of rules and internal control [@tcu2021].

A number like that calls for Tuesday's question: how many are clock, how many are key and how many are people harmed? The news item does not separate them. A spelling difference in a name and a benefit paid to someone who does not exist go into the same sum.

## The register whose purpose nobody had defined
The Office of the Comptroller General looked at the same register from another angle, in 2018 and 2019, and the cause it named sits above technology. The register had not been set up by a specific rule. That left its purpose and composition imprecise and made it impossible to assess whether each access was suitable and necessary [@cgu2019]. The decree on its governance did not create forums in which the bodies involved could act together [@cgu2019].

It is the row "which promise does this data look after?" answered with silence. With no written purpose, any use seems legitimate, and nobody can say whether the quality is sufficient. Sufficient for what?

The federal rule changed later. Decree 13,201, of 9 December 2026, treats accuracy, completeness, consistency and reliability as a principle of the data governance policy [@decreto13201, art. 5, VI]. And it provides for a minimum structure in each body: a strategic forum, a data executive, corporate curators and data curators [@decreto13201, art. 10]. The text is twenty days old as this lesson is written. Naming roles is the beginning, and research on what happens next is in [aula:donosdados3].

## When the ledger belonged to another company
The case closest to Alameda happened in the United States, in 2024. Synapse was a technology company that connected financial apps to banks. People opened an account in the app. The money sat in banks, in pooled accounts. What showed how much belonged to each person were the records kept outside the bank [@fdic2024, p. 80138].

The company filed for bankruptcy protection in April. In May, one of the banks froze the deposits. Its explanation was that the company had denied it access to the system in which it saw the users, the balances and the transactions [@fdic2024, p. 80138]. The person appointed by the court to manage the case had difficulty reaching the data, in part because the employees with the passwords had been dismissed. Once reached, the records did not balance with those of the banks. And the money on deposit seemed to be less than what was owed to people [@fdic2024, p. 80138].

The authority that insures deposits received more than a thousand complaints and enquiries. Some of the customers used that account for day-to-day expenses [@fdic2024, p. 80135].

| Question on the sheet | The answer in 2024 |
|---|---|
| Which promise? | "Your money is in a bank, and it is yours" |
| Which data supports it? | The list of how much each person has |
| Who creates it? | A company that is not the bank |
| What is it compared with? | The total balance at the bank, which does not say whose it is |
| What happens if the company goes? | Nobody had the answer ready |

```svg alt="Three linked boxes: the app shows the balance, the firm in the middle keeps the list of how much is whose, and the bank keeps one total. The middle one is dashed" legenda="A simplified sketch by this lesson. The dashed box holds the only data that ties the money to the people. The other two cannot rebuild it alone."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The bank had the total. Someone else had the list.</text><rect x="12" y="60" width="108" height="86" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="66" y="90" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">App</text><text x="66" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">the person</text><text x="66" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">sees it</text><rect x="146" y="60" width="108" height="86" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="90" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">In between</text><text x="200" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">how much</text><text x="200" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">is whose</text><rect x="280" y="60" width="108" height="86" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="334" y="90" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Bank</text><text x="334" y="114" font-size="15" text-anchor="middle" fill="#a9b7c6">one total</text><text x="334" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">for all</text><path d="M120 103H146M254 103H280" stroke="#a9b7c6" stroke-width="3"/><text x="200" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">If the middle goes, money is left with no name</text><text x="200" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">and people with a name but no money.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M66 154H334"/></circle><path d="M66 154H334" stroke="#475569" stroke-width="1.5" stroke-dasharray="3 4"/></svg>
```

The authority proposed a rule in October of that year. The bank would have direct, continuous and unrestricted access to the records of who owns the money, even if the partner went bankrupt. And it would reconcile at least at the close of each day [@fdic2024]. The text recognises that timing differences happen and must be handled as part of the work.

::: limite What can be said about this case
The proposal states that many facts of the bankruptcy are disputed between the parties and that the events that prompted it are not [@fdic2024, p. 80138]. We told only those. It also says that the apps themselves kept ledgers with each customer's balance. The drawing and the table put everything held outside the bank in one box. In this search we found neither a final version of the rule nor its withdrawal. The pages cited are those of the American official gazette.
:::

The lesson for Phase C fits in one line: **whoever cannot read the data that supports their own promise has outsourced the promise.** The contract must say how the bank gets the records on the worst day, and someone must have tested it. Designing that clause is the subject of [aula:contratonuvem].

## A well-regarded database, and a quarter of the records outside the week
Not every case is a disaster. Otávio Lima assessed, in a master's dissertation at the Federal University of Espírito Santo, the Brazilian tuberculosis records from 2015 to 2019. There are 360,344 [@lima2022, p. 29]. He used attributes published by a health agency of the United States for assessing surveillance systems.

The required fields that matter in every case were filled in to a very high degree: 0.01% were missing for type of entry and 0.40% for the HIV test [@lima2022, p. 30]. Timing told another story. In 89,223 records, 24.8%, the notification was made seven days or more after the diagnosis [@lima2022, p. 31]. The criterion adopted accepted up to 30% late, and the database was considered timely [@lima2022, p. 28 and 32].

Two lessons. **Complete does not mean on time**, and the sheet needs both columns. And the same measure, 75% within a week, is good or bad depending on the promise: it serves for studying the disease over the years and serves less well for finding, this week, whoever slept in the same room as the patient.

There is a detail that an attentive reader of this lesson would find. The dissertation reports 181,305 records a day or more late and calls them 48.72% of the total [@lima2022, p. 31]. The division gives 50.3%. One of the two figures is wrong, and the text does not let us know which. That is why we do not use it. By the author's yardstick, that one-day delay made the database count as inconsistent, though timely and useful for studies [@lima2022, p. 31-32]. Books that do not balance also appear in careful work, and the right attitude is the same: do not pick the one you like.

## Keeping everything also breaks the promise
After so many cases of missing data, the temptation is to record as much as possible. There are three reasons to resist.

**The law.** The minimum needed is a limit, and not advice. Keeping the photo of a document for ten years "because it may be useful one day" needs a duty to support it. When to delete is discussed in [aula:descarte].

**Attention.** Every field with an owner, a quality rule and a check costs hours every week. A sheet with eighty rows does not get checked. One with eight does.

**The person.** Proving more to the bank usually means asking more of the customer. Three documents resent to "complete the evidence" are three days of someone's life. The promise was one.

The test is to go back to the questions. Which question does this field help to answer? Who will ask it, and when? If the only answer is "you never know", the field goes.

::: debate A single owner for each piece of data, always?
**For.** When two disagree, someone has to have the last word. Haug and colleagues asked 787 Danish manufacturers about barriers to master data quality, organised in twelve types, with different weights by company size [@haug2013]. We read the abstract, which does not say which weighed most. A single owner gives whoever is correcting an error one door to knock on.

**Against.** A person's address is one thing for the card, another for court proceedings, another for the delivery driver. Forcing a single owner may erase true differences. And the owner chosen may be the one who suffers least from the error.

**When each side is right.** If the two records speak of the **same fact**, one owner. The account status is like that. If they speak of similar facts with the same name, give them different names and one owner each. The question that separates the cases: if the two values differ, is one of them necessarily wrong?
:::

## What we did not find
We looked for a study comparing organisations that derived their data from a promise with others that started from processes or from data. We did not find one in this search. Nor did we find a measure of what it costs to maintain a sheet like this in a Brazilian bank. This lesson's method rests on auditing standards, on proofs about sets and on cases of failure. Cases of failure have a known defect: they show what was missing in those who fell, and not how many lived well without it.

# agora
## A two-hour script for the first sheet
1. Write the promise as it appears to the person, without translating it. (10 min)
2. Underline every word that can be disputed and write the field that stands for it. (20 min)
3. Write three questions an outsider would ask if they had doubts. (10 min)
4. For each question, list the witnesses. Circle what is in all of them. (30 min)
5. Give each field a creator, a person who answers for it and a record to compare it with. (30 min)
6. Agree the first two steps for the day the books do not balance. (20 min)

Step 3 works better with someone from customer service in the room. Whoever hears complaints knows which question is coming.

## Exercises, from recognition to proof
::: exercicio 1. Which field is missing?
A courier promises "delivery in two days or your postage back". It records the time of purchase, the time the parcel left the depot and the time the driver pressed "delivered". Write the question an annoyed customer would ask and say which record is missing to answer it.
:::
::: solucao
"I did not receive it. How do you know it was delivered?" The button is a statement by the person who is measured by it. A record made by another route is missing: a code only the customer has, a signature, a photo of the door. The photo creates more personal data and calls for care. The calendar is missing too: two calendar days or two working days? A good answer notices that "time of purchase" does not say when the payment was approved, and that the company will want to start from there.
:::

::: exercicio 2. The range
Of 400 requests, 300 have a complete record and met the deadline, 20 have a complete record and did not, and 80 lack one of the times. The target is 80%. Does the company know whether it met it? What if the target were 70%?
:::
::: solucao
The range runs from $300/400 = 75\%$ to $380/400 = 95\%$. For 80%, it does not know: 320 would be needed, and 20 of the 80 with no record are missing. For 70%, it knows that it did, without looking for anything, because the worst case already passes. The percentage $300/320 = 93.75\%$ answers neither question.
:::

::: exercicio 3. The cause of each difference
Between a course's attendance list and its list of certificates there are five differences: (a) Ana and "Anna" with the same date of birth; (b) Bento has a certificate and no attendance; (c) Célia has full attendance and no certificate; (d) Davi's attendance was entered a day after closing; (e) Elza has 75% on the attendance list and 57% on the certificate. Give the cause and the first move.
:::
::: solucao
(a) Key: join the two and record who decided they are the same person; the same date of birth is a sign, and not proof. (b) Extra: do not accuse; the attendance record may have failed. (c) Missing: this is the urgent one, because someone went without what they had earned. (d) Clock: with both dates, the difference disappears. (e) Value: the swapped digits suggest typing; the source counts, which is the attendance list, after a look at the paper.
:::

::: exercicio 4. What is irreplaceable
A question has three minimal witnesses: $\{a, b\}$, $\{a, c, d\}$ and $\{a, b', d\}$. Which fields are irreplaceable? The budget allows two fields to be protected with a copy and a check. Which, if each of the others is equally likely to be lost?
:::
::: solucao
Only $a$ is in all three. It comes first. For the second, with $a$ guaranteed, what remains is $\{b\}$, $\{c, d\}$ and $\{b', d\}$. Protecting $b$ guarantees the answer on its own, because it completes the first witness. Protecting $d$ still depends on $c$ or $b'$ surviving. The choice is $b$. The lesson: after the irreplaceable, look to complete a whole witness, instead of spreading protection about.
:::

::: exercicio 5. Prove it
A piece of data is reconciled daily by count, sum of values and key by key. Show that all three checks can pass and the two records still be different. Which check is missing?
:::
::: solucao
Take two requests, 1 and 2. In one system, the values are 50 and 80. In the other, 80 and 50. The count is 2 on both sides. The sum is 130. The keys are the same. The records differ in both cases. What is missing is a comparison of the content of each key, the fourth rung. And even that does not catch the same error on both sides, such as a value read from the same wrong source: only comparing with the world settles it.
:::

## A qualifying case: the promise for the school holidays
::: exercicio 6. Five papers that do not balance
The town council of Vila Aurora is fictional, and the numbers were invented. The approved vision says: "no child in our schools goes without lunch in the holidays". The programme delivers food parcels to registered families. After the first month, five papers arrive.

1. **Education:** 4,200 children registered, taken from the March enrolment.
2. **Social services:** 4,200 parcels delivered, taken from the community centres' spreadsheet.
3. **Health:** 310 rural families with no up-to-date phone number. "We cannot reach them."
4. **Complaints office:** 95 complaints from people who received nothing. Forty mention a change of school after March.
5. **Internal audit:** in a sample of 60 parcels from the spreadsheet, 9 have an unreadable or missing signature.

The mayor's office wants to publish: "100% of children served". Write the opinion in up to two pages. Deal with: (1) what the numbers allow you to say; (2) which data would support the promise; (3) the owner, quality and check for each; (4) what to do tomorrow about the 95 families; (5) what to publish.
:::

::: solucao Reading the data
**The two 4,200s prove nothing together.** Equal totals live alongside any number of swaps. The 95 complaints show that some are missing. If the total matches, some are extra: families with two parcels, children who left the schools or parcels with no destination. A comparison by child is needed.

**The promise speaks of children, and the parcels are for families.** Did a family with three children receive one or three? Nobody defined the unit.

**The denominator has a date.** The March enrolment does not know who arrived in May. It is what is missing at the source, and the promise says "no child in our schools".

**The sample.** Nine out of 60 is 15%. At that size, the 95% interval runs from about 8% to 26%. A missing signature does not mean a parcel was not delivered. It means there is no proof.

**Delivering is not having lunch.** The parcel is a means. If the promise is lunch, someone has to ask a few families. The team may decide that it promised a parcel and correct the sentence. That is more honest than measuring one thing and announcing another.
:::

::: solucao Two defensible answers
**Answer A: hold the announcement and balance the books in ten days.** Compare the two lists by child, using today's enrolment. Publish "4,200 parcels delivered; we are checking who was left out", with a phone number. It gains credibility and finds those missed. It loses the political date and may dishearten those who did the work.

**Answer B: announce what is proven and open the door.** Publish on the same day "parcels delivered at every centre; if your family did not receive one, come by Friday", with a loudspeaker van in the countryside. Reconciliation runs in parallel. It reaches families sooner. It risks a queue, and serving twice someone who already received. For this programme, serving twice is a cheap error.

Both refuse the "100%". Both deal with the 95 families **tomorrow**, before the investigation, without asking them to prove that they received nothing. And both take care with the list of those who complained: it holds children, addresses and need, and must not circulate in a messaging group.
:::

::: solucao Marking criteria
**Pass:** notices that the totals do not confirm each other; compares by child; finds the switched unit and the old enrolment; serves the 95 before investigating; refuses the 100%.

**Distinction:** works out the sample's interval and does not confuse a missing signature with a missing parcel; gives an owner, a quality and a check to at least four pieces of data; shows who pays for each kind of error; protects the families' data; proposes the exact wording of the announcement.

**Fail:** adds 95 to the 4,200; asks the families who complained for proof; proposes a new system as the first measure; publishes 97.7%.
:::

## A research project that fits in a semester
**Question.** For how many public promises with a deadline, made by Brazilian public bodies, does the published data allow an outsider to say whether the deadline was met?

**Method.** Gather the service charters of 40 bodies chosen at random. From each, extract the promises with a deadline. For each promise, two people apply the same script separately: is there a defined start, a defined end, a number of cases with no record, a second source? Measure the agreement between the two before joining the results.

**Data.** Public documents and, where missing, a request under the Access to Information Law. The request is data too: note the time taken and the quality of the reply.

**Threats to validity.** A body that publishes more may look worse, because it shows its own failings. A service charter may be old. And the script measures whether the proof exists, and not whether the service is good.

**What would change this lesson's conclusion.** If nearly all the promises already state a start, an end and the cases with no record, the sheet solves a problem that the public sector does not have.

# lembrar
## What is firm, what was measured and what is a choice
**Proven.** Equal totals do not prove equal records. Irreplaceable data is what appears in every witness. An imprecise clock leaves a band in which the records do not decide. These are results about sets and sums, and depend on no company.

**Documented by audit.** A deadline target can be reported for years with an ambiguous starting field. A record born outside the house can be missing by the million. A company can be left not knowing whose money it holds. These are cases, with the cause named by those who audited.

**Measured, with limits.** People detect more errors when someone asks them to look for them, in a laboratory. A quarter of tuberculosis notifications took more than a week, in a national database.

**This lesson's choice.** Starting from the promise; giving each difference a cause; protecting before investigating; having eight rows and not eighty.

## The underlying discussion: the record as portrait or as commitment
There are two ways of understanding what supporting data is.

In the first, it is a **portrait** of what happened. It is good if it is faithful. Auditing and science speak this way, and so do this lesson's theorems.

In the second, it is a **commitment**. When the core records "active", it is not describing an account that already existed. It is creating the account. The record makes the thing happen, as a signature makes a contract. The border between a record that constitutes and one that reports is in [aula:fonteverdade].

For design, the difference is practical. A wrong portrait gets corrected. A wrong commitment has to be **undone**, with effects on whoever trusted it. The person who saw "open" on the screen may have given that account number to a new employer. Changing the value in the database does not tell the employer. That is why step 6 of our order exists.

## Who carries the burden of proof
Go back to the cases and ask who had to prove what. The living person listed as dead. The worker who disagrees with the contribution period. The app's customer who cannot show their own balance. In all of them, the record failed on one side, and the work of mending it fell on the other.

Brazilian consumer law knows this imbalance. Among the basic rights is help with one's defence, with the possibility of reversing the burden of proof in the consumer's favour in civil proceedings. The judge decides this when the claim is plausible or when the person is at a disadvantage [@cdc, art. 6, VIII]. Translated into design: in a dispute, the bank may be the one that has to show the record. Whoever did not record it finds out there what it was worth. How far that rule reaches in each case is a question for the legal team.

An architecture can choose whom to ask for proof before any judge does. When the books do not balance, against whom does the doubt run? Alameda decided that, for ten days, it runs against the bank: the person keeps what they were shown, up to a limit in value, while the matter is investigated. It costs money. It is also what makes the bank mend the source quickly. That rule is a business choice and needs approval from whoever answers for risk. The role of Phase C is to put the question on the table before the first case.

## Three open questions
::: aberto Does starting from the promise produce a better list?
**Why it is open:** we found no comparison. Earl saw that the most methodical approach was not the most effective in 27 companies [@earl1993].
**Method:** two teams, chosen by lot, prepare the data list for the same service. One starts from the promise and the other from the systems. Six months later, count the real questions from customers and auditors that each list would answer.
**Threat:** the teams talk to each other, and the promise chosen may be too gentle a test.
**What would change the conclusion:** if the list taken from the systems answers as many questions as the other, the order defended here is a matter of taste.
:::

::: aberto Does the deductive argument help or stiffen?
**Why it is open:** Rushby calls his own proposal radical and says that it remains to be seen whether it is feasible in practice [@rushby2015, p. 8].
**Method:** take ten promises from one public body and write the argument for each in both styles. Ask independent reviewers to look for defeaters, with equal time. Compare how many they find.
**Threat:** whoever writes in the new style takes more care.
:::

::: aberto What does an unresolved difference cost the person?
**Why it is open:** the audits we read add up public money. None measures the time of those who had to prove that they were alive or had worked.
**Method:** interview people who challenged a wrong record, with a timeline of each step, distance travelled and income lost.
**Ethics:** whoever tells a story like that relives it. Consent, pauses and sharing of the results. The list of participants is itself data that needs an owner.
:::

## What would make this lesson change its advice
Two findings. A run of promises in which the total matched and comparison by key found nothing, for years, in varied systems, would say that the cheap check is enough. And data showing that organisations with short sheets forget duties more often than those with a broad inventory would reverse the recommendation to start with eight rows.

A technical change would weigh too. If every fact were recorded once, in one place that everyone reads, internal reconciliation would lose its object. It would still be needed at the border: with the registry office, with the partner, with the world.

## Take this into Monday
1. Take the promise your organisation repeats most and find the field that marks the **start** of the clock. Ask three people what it means.
2. Ask for the number of cases **with no record** beside the next percentage anyone presents.
3. Choose two systems whose total always matches and compare one day by key.
4. Find out which of your data is born outside the house. Ask what happens if the partner closes tomorrow.
5. Write the first two steps for the day the books do not balance, and who phones the person.

**When not to use it.** With a single system and a small team, a conversation settles it. When the promise is still being negotiated, go back to the vision: no data supports a sentence nobody approved. And when leadership has already decided the number it wants to publish, the sheet will get in the way. Take it along anyway.

The other half of the phase asks which systems make this data exist, and what happens when two do the same thing. It is the subject of [aula:fasecapp].
