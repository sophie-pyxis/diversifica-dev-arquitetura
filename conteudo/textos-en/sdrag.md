# ideia
## What you promise when you design an assistant like this
An assistant that answers from company documents makes three promises at once. It gives each person only what that person may read. It finds the passage that answers, when that passage exists. And it shows where the answer came from, or says it found nothing.

Each promise breaks for a different reason, and the person running the interview tends to test all three. It is worth naming them precisely before drawing.

::: definicao Corporate RAG
Let $D$ be the set of passages and $A(u, t) \subseteq D$ what person $u$ may read at instant $t$, according to the official register. The system receives a question $q$, chooses passages $C \subseteq D$, hands $C$ to a model and returns an answer $r$. It keeps its word when:

- **secrecy:** $C \subseteq A(u, t)$, and nothing in $r$ depends on what lies outside $A(u, t)$;
- **finding:** if $A(u, t)$ contains enough passages to answer, $C$ contains enough passages;
- **support:** every statement in $r$ rests on $C$; if $C$ is not sufficient, $r$ is a refusal.
:::

The definition is this lesson's own. Notice the second half of the secrecy line. The first half says that the forbidden passage does not enter the text sent to the model. The second is stronger: the answer may not *depend* on it. A system can keep the first and break the second, and the section "Predict" shows how.

Notice too that finding and support depend on $u$. The same question has different right answers for different people. "Is there a legal opinion on the bridge works?" has the answer "yes, number 12" for Rui and "I found nothing" for Ana. Both are right. That changes how we assess, as we will see in "Line by line".

## Permission in search is older than language models
The question "how do we search without showing what we must not?" was studied long before assistants existed. Knowing that history helps in an interview, because it shows which problems are old and already have an answer.

In 1979, Dorothy Denning, Peter Denning and Mayer Schwartz dealt with a database that answered only with totals and refused to speak about small groups. The protection looked good. They showed that it is almost always possible to combine permitted questions until you reach one person's data, without knowing anything about the database beforehand [@denning1979]. It is the grandparent of the list-order problem we will meet later: permitted answers, added up, tell you the forbidden one.

In 1982, Joseph Goguen and José Meseguer published the text that gave shape to the idea of separating the *policy*, what has to be true, from the *model*, the system expected to honour it [@goguen1982]. The definition above follows that separation on purpose. Someone who answers "I use a metadata filter" has described a mechanism. The question was about the policy.

In 2005, Stefan Büttcher and Charles Clarke, of the University of Waterloo, studied a single index for several users of the same computer. One index per person repeated each file many times. One index for everybody called for a security mechanism. They compared two ways of adding it and showed that the most natural one, searching everything and removing at the end what the person may not see, lets information escape [@buettcher2005, p. 169-170].

In 2006, Peter Bailey, David Hawking and Brett Matson measured the price of the check in company search, with ten thousand documents. The wait became unacceptable in two cases: when the exact total of results was required, and when the person could see only a small part of the collection. Checking outside the search server, even on the local network, made the operation far more expensive [@bailey2006].

In 2019, a Google team described Zanzibar, the system that answers "may this person see this object?" for hundreds of the company's services. The part that matters to us is about time. The text gives a name to a failure, the **new enemy problem**: applying an old permission to new content [@pang2019, p. 34-35].

In 2026, Lakshmi Yalamarthi and Primal Pappachan asked the question again for vector databases. One of their conclusions is that we still lack a cost model that says, for each query, which filtering strategy to use [@yalamarthi2026, p. 4].

What language models changed was the size of the damage. In a list of results, the person saw one title too many. In an assistant, the forbidden passage becomes a well-written sentence, mixed in with the others.

## Five copies grow old, and the case showed only one
Noemi's sheet deals with the copy of the groups. In a real system there are at least five copies, and each one falls behind on its own.

| What was copied | What changes at the source | What happens if the copy lags |
|---|---|---|
| the person's groups | she moves department | sees what belonged to the old department |
| the list of who reads the document | the owner restricts access | every former reader still sees it |
| the text of the passage | the document is revised or deleted | the answer quotes a repealed rule |
| stored answers | any of the above | one person gets the answer made for another |
| the conversation in progress | the permission ends in the middle of it | the old passage stays in the history sent to the model |

The last two rows are the ones most often missing from whiteboard designs. An answer stored to save money is a copy of the document under another name. So is the conversation history: if the passage entered the conversation at 10:00, at 10:30 it is sent to the model again without going through any search. Noemi's check has to look at the history, and not only at the new passages.

```svg alt="Five boxes in a row, each with its own delay: groups up to an hour, document readers up to a day, text up to a week, stored answer up to a month, conversation while it lasts. A green check line cuts across all five before the model" legenda="Each bar is how long a copy can stay wrong, with made-up values. The green line is the check: it protects only what passes through it."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#e6edf3">the person's groups</text><rect x="14" y="33" width="36" height="18" rx="4" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="58" y="48" font-size="15" fill="#b9c5d2">1 hour</text><path d="M318 42H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="76" font-size="15" fill="#e6edf3">readers of the document</text><rect x="14" y="83" width="80" height="18" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="102" y="98" font-size="15" fill="#b9c5d2">1 day</text><path d="M318 92H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="126" font-size="15" fill="#e6edf3">text of the passage</text><rect x="14" y="133" width="130" height="18" rx="4" fill="#c084fc" fill-opacity=".35" stroke="#c084fc" stroke-width="2"/><text x="152" y="148" font-size="15" fill="#b9c5d2">1 week</text><path d="M318 142H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="176" font-size="15" fill="#e6edf3">stored answer</text><rect x="14" y="183" width="180" height="18" rx="4" fill="#f472b6" fill-opacity=".35" stroke="#f472b6" stroke-width="2"/><text x="202" y="198" font-size="15" fill="#b9c5d2">1 month</text><path d="M318 192H372" stroke="#a9bdd3" stroke-width="2"/><text x="14" y="226" font-size="15" fill="#e6edf3">open conversation</text><rect x="14" y="233" width="110" height="18" rx="4" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><text x="132" y="248" font-size="15" fill="#b9c5d2">while it lasts</text><path d="M318 242H372" stroke="#a9bdd3" stroke-width="2"/><path d="M318 12V262" stroke="#34d399" stroke-width="6"/><rect x="372" y="12" width="16" height="250" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="280" y="286" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">check</text><text x="388" y="286" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">model</text></svg>
```

## What belongs to the neighbouring lessons
This lesson defends the whole system in front of someone who asks questions. The parts have lessons of their own, and in the interview you need to mention only enough of each.

- The two routes, preparing and answering, are in [aula:ragarq]. Choosing between search, fine-tuning and long context is in [aula:ragfino].
- What happens to the search when the filter comes before, after or during it is in [aula:filtrovetor]. One index for many customers is in [aula:tenantvetor].
- The mechanics of permission and injection are in [aula:ragseg]; the poisoned document, in [aula:envenenar]; personal data, in [aula:raglgpd].
- Measuring search and answer separately is in [aula:ragaval]; citing or refusing, in [aula:citar]; the two kinds of error in refusal, in [aula:recusa].
- A finished policy assistant, from end to end, is in [aula:ragcaso].
- Dividing the forty-five minutes is in [aula:metodosd], and opening the conversation, in [aula:abrircaso]. The case with three AI systems at once is the one in [aula:sdia].

# imagine
## The list at the door explains the age, and hides two things
The printed list gets the main point right: it is useful for organising and dangerous for deciding. Whoever looks after the door uses both, the paper to be quick and the question to the system to be correct.

It hides a difference in scale. The front desk serves one person at a time, and asking costs little. A search brings back dozens of candidates, and the check has to hold for all of them. That is where the paper stops being a detail: without it, most of the questions to the system would be about people who should not even be in the queue.

It also hides what can be learnt from outside. Someone standing on the pavement watching the queue finds out how many people went into the legal room today, without ever going in. An assistant has a pavement. The next section shows what can be seen from it.

# preveja
## "The filter is on, so nothing leaks"
This is the most common prediction, and it confuses *having* a filter with having an *up-to-date* filter. The documentation of Microsoft's search service, read on 30 December 2026, is frank about it. The permission checked at query time is the one stored in the index. For one of the source types, changes to permission alone arrive through a roughly daily refresh. And the page warns that this refresh offers neither immediate revocation nor a guaranteed deadline for the whole collection [@msacesso2026].

This is not one supplier's defect. Copying the permission close to the search is what makes the search fast. The mistake is not telling the owner of the documents about the delay.

## "With the check, nobody learns anything from what they cannot read"
Almost. The check stops the *text* from arriving. What remains is the order of the list.

Many word-based searches give more weight to rare words. To know whether a word is rare, the index counts how many documents contain it, including those you may not see. The score of *your* documents then carries information about *other people's* documents.

Büttcher and Clarke showed how to exploit this. Someone who can create files creates a few with made-up words, compares the scores and works out how many files in the system contain any given term. Even without seeing a single score, from the order of the results alone, it is possible to get close: in the article's example, 11,000 files come out between 10,990 and 11,111 [@buettcher2005, p. 174-176]. The section "Line by line" has a program that does the exact calculation.

Twenty-one years later, the same Microsoft page records that permissions limit what is returned and counted, and do not change the statistics used in the word score [@msacesso2026]. It is a known and documented trade. In almost every company it is acceptable. It stops being so when learning that there are now more documents with the word "redundancy" is itself the news.

## "If there is a citation, we can trust it"
In 2023, Nelson Liu, Tianyi Zhang and Percy Liang asked people to verify answers from four search engines that gave citations. On average, 51.5% of the sentences were fully supported by what they cited, and 74.5% of the citations supported the sentence they were attached to. Worse: the precision of the citations moved in the opposite direction to perceived usefulness [@liu2023, p. 1-2]. Those products have changed since then. What is worth keeping is the last result: looking like a good answer is no sign of being a supported one.

## "Giving more context makes the model more careful"
Hailey Joren and colleagues found the opposite. They separated questions in which the context was **sufficient** to answer from those in which it was not. Without documents, one of the models declined to answer in 100% of cases; with documents, in 18.6%. Another went from 84.1% to 52%. A third barely moved, from 34.4% to 31.2% [@joren2024, p. 6-7]. The team's reading is that the presence of any context raises the model's confidence.

For the design, the consequence is direct. Handing over weak passages is worse than handing over nothing, because it buys a wrong answer where there would have been a refusal. The decision to refuse needs a component of its own, before the model, and not a sentence at the end of the prompt.

## "That is a lot of documents; we need a special database"
Do the sum for Água Boa. There are 400 thousand passages. With 1,024 numbers per passage and 4 bytes per number, that is 1.6 GB. It fits in the memory of a laptop.

It fits so well that not even an approximate index is compulsory. Comparing the question with *all* 400 thousand passages took about half a second in an ordinary process, on the machine where this lesson was written, with no optimisation. With 90 thousand questions a month, one arrives every thirty seconds on average. For someone who may see only the works group, the comparison is smaller still: you filter first, and compare only what is left, with no risk of the search coming back empty.

A candidate who announces three servers before doing this sum has designed for a problem that does not exist. One who does the sum gains minutes to talk about what really is tight, which is permission. When the collection grows a hundredfold the conversation changes, and [aula:ann] shows how.

# rodar
## Another whole case, with what each person said
Noemi's practice dealt with one component. What is missing is a complete conversation, so that search, permission and assessment appear connected. The case, the people and every number are made up. Jandira is the candidate, for a principal-level post. Caetano runs the interview. Halfway through, he plays Soraia, who answers for the documents.

**Prompt, read by Caetano:** "Pedra Lisa builds bridges and tunnels. Design an assistant that answers questions from the company's documents."

### Minutes 0 to 8: the question that changes the design
**Jandira:** "Before the boxes, the people. Who asks, and what do they do with the answer?"

**Caetano:** "Nine thousand people. Around fifteen hundred work for partner companies, which come and go with each project. They ask about everything: holidays, parking, bolt torque."

**Jandira:** "Bolt torque and parking cannot have the same error rule. If the assistant gets parking wrong, somebody walks an extra block. If it gets the torque wrong, somebody retightens a beam, or does not. May I treat them as two classes?"

**Caetano:** "You may. I had not thought of that."

**Jandira:** "Second question: where is permission decided today?"

**Caetano:** "Each document lives in a folder, and the folder has groups. There are about two thousand four hundred groups."

**Jandira:** "And how often does somebody leave a group?"

**Caetano:** "With the partners, about ninety departures per working day. Why does that matter?"

**Jandira:** "Because every fast search works with a copy of that list. Ninety departures a day are ninety chances for the copy to be wrong. I will do that sum in a moment. Third question: what is so sensitive that it should not be in the assistant at all?"

**Caetano:** "Price proposals in an open tender. If a partner that is also bidding sees one, we are finished."

**Jandira:** "Then my first decision is what stays out. A proposal in an open tender does not enter the index. No filter is better than absence."

*What was left on the table:* two classes of answer, the pace of departures and one exclusion. No box has been drawn, and the design is already half decided.

### Minutes 8 to 13: three sums
**Jandira:** "Size. How many documents?"

**Caetano:** "Six hundred thousand."

**Jandira:** "Twelve passages per document, on average, is my assumption: 7.2 million passages. With 1,024 numbers of 4 bytes, that is 29.5 gigabytes. It fits in one large machine; with 1-byte numbers, 7.4. Size is not the problem."

**Jandira:** "Volume. Eight thousand questions a day. If fifteen per cent fall in the worst hour, that is twelve hundred, one every three seconds. I triple it for the bad minute: one a second. That is not the problem either."

**Caetano:** "So what is?"

**Jandira:** "The delay in permission. If I copy the groups every four hours, someone who leaves waits two hours on average to disappear from the copy. There are ninety departures. Each person asks almost one question a day, so 0.22 of a question in those two hours. I assume fifteen answers in every hundred would touch something from the old group. Ninety times 0.22 times 0.15 gives **three a day**. Three answers a day with something the person should no longer see."

**Caetano:** "And if we copy every hour?"

**Jandira:** "Three quarters of one a day, nearly four a week. Frequency helps and does not solve it. What solves it is asking again before delivering."

*What was left on the table:* two sums ruled problems out, and the third found one. All of them used assumptions said out loud.

### Minutes 13 to 23: the overall design
Jandira draws two lines, one above the other.

**Jandira:** "Above, what happens before the question. The document arrives with its folder, its version and its date. It is cut into passages. Each passage carries the document number, the version and the folder's groups. Below, what happens at the question. One: I identify the person and take the groups from the copy. Two: I search with the filter, by meaning and by word. Three: I take the candidates to a batch check, in the official register. Four: I decide whether what is left is sufficient. Five: if it is, I call the model; if not, I refuse and say whom to ask. Six: before showing it, I check that each sentence has a passage and that there is no outside address in the answer."

**Caetano:** "Six steps. How long does that take?"

**Jandira:** "I have a budget. I want the first word on the screen within two seconds."

| Step | Budget | Where it comes from |
|---|---|---|
| identify and fetch the groups | 20 ms | the service's memory |
| turn the question into a vector | 50 ms | a call to a small model |
| search with the filter | 100 ms | an index on one machine |
| check 20 candidates in one batch | 80 ms | one trip to the register |
| reorder and decide whether it is sufficient | 250 ms | a medium model |
| first word from the large model | 1,200 ms | the supplier |
| slack | 300 ms | what I did not foresee |

**Jandira:** "That adds up to two thousand. The check is four per cent. If anyone wants to cut for speed, that is not where the time is."

**Caetano:** "And if the register goes down?"

**Jandira:** "For the parking class, I answer with what is open to everyone and say so. For the torque class, I do not answer: I send people to the document and to whoever is on call. Failing closed has a cost, and I want Soraia to choose that cost, not me."

*What was left on the table:* the price of the check appeared beside the others, in a place where four per cent ends the argument.

### Minutes 23 to 37: two points in depth
**Caetano:** "I choose the first. I am Soraia. The documents are mine, and I do not trust you. Prove it does not leak."

**Jandira:** "Proving with tests that it *never* leaks is something I cannot do. I can do three things. The first is a property of the code: no passage enters the request to the model without a "may" from the register given during this same question. That is not statistics. A test takes a person out of the group, asks right afterwards and demands zero passages. It runs at every change. The second is a sample of questions from people who should not see, written by those who know the documents. If it comes back clean, I state the highest rate I have not yet ruled out, and I do not say zero. The third is the record of what the check blocked. Every block there is a late copy that I can measure."

**Caetano (Soraia):** "And if the *folder* is wrong? Somebody filed a confidential report in the open folder."

**Jandira:** "Then my system will show the report to everybody, quickly and with a citation. It does not correct permission at the source; it obeys it. Today that report is protected because nobody finds it. Tomorrow it will not be. That is why I propose two weeks of cleaning before we switch on: I run searches for sensitive terms from an account with no privileges at all and hand you the list of what turned up."

**Caetano (Soraia):** "Two weeks of whose time?"

**Jandira:** "Your team's, mostly. I will not hide that. It is the largest cost of the project."

**Caetano:** "I am myself again. Second point: how do you know the answers are good?"

**Jandira:** "I separate four numbers. Did the search bring the right passage? Does the answer rest on what came? Did it refuse when it should? And did the person sort out the problem? Each fails for its own reason and has a different repair. The test set has one column more than usual: *who is asking*. The same question from the engineer and from the partner has different right answers."

**Caetano:** "Who gives the marks?"

**Jandira:** "A model gives the first mark, on everything. People from the field mark a sample, and I use the difference to correct the model's marks. If they disagree a lot, I stop using the model. For torque, only a person."

*What was left on the table:* the candidate said what she cannot prove, and said it before being caught. She also said who pays.

### Minutes 37 to 45: risks and close
**Jandira:** "Three risks, in order. Wrong permission at the source, which the cleaning reduces and does not remove. A text from outside that gives the model orders, because partners send documents; for that reason the assistant opens no addresses and sends nothing, it only writes text. And dependence: in a year, new people will know the rule only through the assistant. I would measure how many people open the cited document."

**Caetano:** "The budget has been halved. What goes?"

**Jandira:** "The torque class goes. I start with what is open to everyone: holidays, parking, general rules. The check stays, even though it will block almost nothing at this stage, because it is what lets me open the second class later. The record stays. What I do not cut is the cleaning of the folders that are going in."

**Jandira:** "I close with one sentence: *search with the copy, deliver with the register, refuse when support is missing, and what must not leak does not go in*."

## Three answers to the same request, at three heights
Caetano asked "prove it does not leak". These are the answers he tends to hear. The ranking is this lesson's, and not a market scale.

| Answer | What it shows |
|---|---|
| "The vector database has a metadata filter." | knows one component; has not noticed the age of the copy |
| "I filter in the search and check at the source before building the request." | sees the design and the timing failure |
| "I check at the source. That guarantees one property, and not these three others. For those the control is different, it costs this much, and the owner of the document decides." | separates what is guaranteed from what is reduced, and puts a name to the cost |

The third answer is not longer by accident. It contains the second. If you are practising, use the table backwards: record your own answer and see on which row it stopped.

## Eight questions that tend to come next, with short answers
The person running the interview goes deeper. These are likely questions about the Pedra Lisa case, each with an answer that fits in half a minute. The answers are this lesson's, and several have more than one good version.

**"Why not fine-tune a model on the documents?"** Because what goes into the weights has no owner per person, and removing a document from there is a problem with no cheap solution. Swapping the index changes the answer at once: in the article that named RAG, swapping the 2016 index for the 2018 one updated the answers about who held office, without training anything [@lewis2020, p. 7-8].

**"And if the collection grows a hundredfold?"** That would be 720 million passages and almost three terabytes. Then an approximate index and splitting across machines start to be worth the work, and filtering becomes a hard subject. The check does not change: it still looks at twenty candidates.

**"And if the register can take only half the queries?"** There are twenty candidates per question, in one batch. I ask by *folder*, and not by passage: twenty passages tend to come from a few folders. If that is still too much, I keep the register's answer for as long as Soraia accepts in writing.

**"A document was deleted. When does it vanish from the assistant?"** From the answer, at the next question, because the check says "does not exist". From the index, at the next load. From the backups, on their own schedule. Those are three deadlines, and I would write down all three.

**"The supplier's model is down."** I deliver the search without the prose: the five passages, with links. For many questions, that is what the person wanted.

**"How do you stop an answer mixing two versions of the same rule?"** Each passage has a version and a validity date. Only the current one enters the ordinary search. Someone who asks "how was it in 2019?" gets the old one, with the year in the title.

**"How much does it cost?"** Eight thousand questions per working day make 176 thousand a month. At 0.04 each, seven thousand. Cleaning the folders and the hours of those who maintain the rules cost several times that, and that is where I would spend the budget conversation.

**"What would you do differently if you had only one week?"** A good search, with links and no prose, over the documents open to everyone. I would learn from real questions and would have nothing to leak.

## The window calculation, so you can change the numbers
Jandira's sum fits in a formula. If $s$ is the number of departures per day, $a$ each person's rate of questions, $T$ the interval between copies and $p$ the chance that an answer touches what was lost, the expected number of improper answers per day is

$$ E = s \cdot a \cdot \frac{T}{2} \cdot p $$

The $T/2$ appears because the departure can happen at any point of the interval, and the average wait is half of it. The formula assumes that departures are spread over the day and that the person keeps asking at the same rate.

```python rodar
LEAVERS = 90  # group departures per working day
QUESTIONS = 8_000  # questions per working day
PEOPLE = 9_000
WORKING_DAY = 8 * 60  # minutes
USES_LOST = 0.15  # chance an answer touches the old group


def exposures_per_day(validity_min):
    pace = QUESTIONS / PEOPLE / WORKING_DAY
    average_wait = validity_min / 2
    return LEAVERS * pace * average_wait * USES_LOST


for name, minutes in (
    ("copy every 4 hours", 240),
    ("copy every hour", 60),
    ("copy every 15 minutes", 15),
    ("check kept for 1 minute", 1),
):
    e = exposures_per_day(minutes)
    print(f"{name}: {e:.4f} a day, one every {1 / e:.1f} days")
```

The last line deserves attention. Keeping the register's answer for a minute, to avoid asking it so often, reopens the window. It becomes 240 times smaller, and does not disappear. It is a legitimate decision, as long as it is a decision. The parameter's name does not help: in the code it tends to be called "cache time", and nobody in legal was consulted about a cache time.

The weak part of the sum is $p$. Someone who has recently left a project may ask *more* about it, to finish what was left undone. In that case 0.15 is too low. The record of what the check blocks is how you exchange the assumption for a measurement.

# linhas
## What the check guarantees, with proof
Jandira said that part of the secrecy is a property of the code. It is worth writing down which part, because the strength of the argument lies in knowing where it ends.

::: teorema Checked delivery
Suppose that:

1. every passage sent to the model in response to a question, whether new or from the history, went through a query to the register made after that question arrived;
2. the register answers "may" for $(u, d)$ at instant $s$ only if $d \in A(u, s)$;
3. the model receives content from $D$ by no other path.

Then, if person $u$ lost access to $d$ before asking the question and did not regain it, the text of $d$ does not reach the model.
:::
::: demonstracao
Suppose the text of $d$ did arrive. By hypothesis 3, it came as a sent passage. By 1, there was a query about $(u, d)$ at some instant $s$ after the question, and it answered "may". By 2, $d \in A(u, s)$. But access ended before the question and did not return, so $d \notin A(u, s)$. Contradiction. $\blacksquare$
:::

The proof is short, and the panel will strike at the hypotheses. Each one points to a real defect:

- **The first falls** when somebody stores ready-made answers, summarises the earlier conversation or reuses the query from the last question.
- **The second falls** when the register itself answers from a copy of its own that is behind. This is common: the "official register" of a large company has replicas too.
- **The third falls** when the model was fine-tuned on the documents or when it can call a tool that searches by itself. In that case the tool must act with the person's identity, and the subject becomes that of [aula:agenteseg].

Notice what the theorem does *not* say. It does not speak of someone who loses access while the answer is being written. It does not speak of what is learnt from the order of the list. And it does not say that $A$ is right: if the folder was opened by mistake, the proof holds and the report leaks.

## New permission with old content, and the reverse
The Zanzibar team describes two examples of the new enemy. In the second, Alice removes Bob from a document's list and then asks someone to add content. Bob should not see the addition, and may see it, if the check uses a list from before the removal [@pang2019, p. 35].

Carry that over to the assistant. At 10:05, Ana leaves the group. At 10:20, opinion 12 gains an annex with amounts. The index receives the new passage at 10:21. At 10:30, Ana asks. If the check consults a replica of the register stuck at 10:00, it will say "may", and the 10:20 passage goes out with the 10:00 permission.

The rule that prevents this fits on one line: **the permission used must be at least as new as the content delivered.** In Zanzibar, each version of the content keeps a token with the instant at which it was saved, and the query carries that token. The system stays free to answer from any snapshot that is not older than it [@pang2019, p. 35-36].

::: demonstracao Why the rule is sufficient for new content
Let $t_c$ be the instant at which the content was saved and $t_r < t_c$ the instant of the removal. The snapshot used is dated $f \ge t_c$. So $f > t_r$, and a snapshot contains every change made up to its date. The removal is in it, and the query answers "may not". The argument is the article's, rewritten for this case.
:::

The gain is practical. Most queries are about old documents, and for those a nearby replica will do. In Google's text, queries that accept a snapshot more than ten seconds old are about a hundred times more numerous than those that demand a recent one. The difference in time shows in the slow cases: at the 95th percentile, around 9 milliseconds against 60 [@pang2019, p. 42-43].

But the rule protects only the *new* content. With a 10:00 snapshot, Ana can still see the old version of the opinion, which she could already read at 9:00. Whether that is acceptable depends on the owner. She has read it already, one person will say. The assistant lets her read it again, summarised and searchable, another will say. Noemi's design takes the stricter side and pays for one current query per question.

## Why removing the filter spoils the search
Tadeu wanted to remove the filter and keep only the check. Secrecy would still hold, by the proof above. What is lost is finding.

Suppose the person may see a fraction $v$ of the collection and that candidates fall inside or outside that fraction independently. With eight slots and no filter, the chance that none survives is $(1-v)^8$. To fill the eight slots with 95% certainty, you need to fetch far more than eight.

```python rodar
from math import comb

SLOTS = 8


def chance_of_filling(fetched, visible):
    short = sum(
        comb(fetched, i) * visible**i * (1 - visible) ** (fetched - i) for i in range(SLOTS)
    )
    return 1 - short


def how_many_to_fetch(visible, certainty=0.95):
    n = SLOTS
    while chance_of_filling(n, visible) < certainty:
        n += 1
    return n


for visible in (0.99, 0.90, 0.50, 0.20, 0.05, 0.01):
    empty = (1 - visible) ** SLOTS
    n = how_many_to_fetch(visible)
    print(f"visible {visible:4.0%}: fetch {n:4}; a list of 8 comes back empty in {empty:.0%}")
```

A person who sees 5% of the collection gets an empty list for two thirds of the questions, and the system would need to fetch and check 260 candidates to serve eight. The first line shows the other side: with the filter on and a copy in which only 1% is wrong, nine candidates are enough. **The cheap filter does the volume; the expensive check makes the difference.**

```svg alt="Bars with how many candidates must be fetched to fill eight slots: 9 when 99% are visible, 11 with 90%, 23 with 50%, 63 with 20% and 260 with 5%" legenda="Each bar is the number of candidates to check. The first is the case with a filter in the search; the last is the partner who sees 5% of the collection, with no filter."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="110" y="40" font-size="16" text-anchor="end" fill="#e6edf3">99% visible</text><rect x="122" y="22" width="8" height="26" rx="4" fill="#34d399"/><text x="138" y="41" font-size="17" fill="#e6edf3" font-weight="700">9</text><text x="110" y="82" font-size="16" text-anchor="end" fill="#e6edf3">90% visible</text><rect x="122" y="64" width="9" height="26" rx="4" fill="#6aaeff"/><text x="139" y="83" font-size="17" fill="#e6edf3" font-weight="700">11</text><text x="110" y="124" font-size="16" text-anchor="end" fill="#e6edf3">50% visible</text><rect x="122" y="106" width="20" height="26" rx="4" fill="#6aaeff"/><text x="150" y="125" font-size="17" fill="#e6edf3" font-weight="700">23</text><text x="110" y="166" font-size="16" text-anchor="end" fill="#e6edf3">20% visible</text><rect x="122" y="148" width="54" height="26" rx="4" fill="#6aaeff"/><text x="184" y="167" font-size="17" fill="#e6edf3" font-weight="700">63</text><text x="110" y="208" font-size="16" text-anchor="end" fill="#e6edf3">5% visible</text><rect x="122" y="190" width="221" height="26" rx="4" fill="#fb8b8b"/><text x="351" y="209" font-size="17" fill="#e6edf3" font-weight="700">260</text><text x="200" y="240" font-size="16" text-anchor="middle" fill="#b9c5d2">candidates needed to fill 8 slots</text></svg>
```

The independence assumption is optimistic. Questions and permissions travel together: someone from works asks about works. When the question matches what the person may see, the unfiltered list does better than the sum says. When it does not, it does worse. Yalamarthi and Pappachan observed both sides in pgvector, with 2.7 million articles: filtering afterwards had low coverage, except when the access rule was tied to the subject of the query [@yalamarthi2026, p. 3-4].

And the third option on Noemi's board, one index per group? Hongbin Zhong and colleagues measured the cost in their experiments: one index per role took seven times the memory of a single index. The method they propose, repeating only some passages in some partitions, was up to 13.5 times faster than filtering afterwards, with 1.24 times the memory [@zhong2025, p. 2-3]. The number belongs to their setting. The idea to take into the interview is that between "one index" and "one per group" there is a middle, and that it is decided by the real shape of the groups.

## What the order of the list tells
Now the part that almost no candidate brings. Ana can read nothing from legal. The check is on and correct. She wants to know whether large redundancies are coming.

The classic word score multiplies the frequency in the document by a rarity weight, $\ln(N/n)$, where $N$ is the total number of documents and $n$ is how many contain the word. Ana creates four short notes of her own, all the same length. One has a made-up word that nobody else uses. Two have another made-up word. The fourth has "redundancy".

The scores in the three cases are $K\ln N$, $K\ln(N/2)$ and $K\ln(N/n)$, with the same factor $K$. The first minus the second gives $K \ln 2$, and from there comes $K$. With $K$, the first gives $N$. With both, the third gives $n$.

```python rodar
from math import exp, log

ANAS = [{"zyx1"}, {"zyx2"}, {"zyx2"}, {"redundancy"}]


def build_index(hidden, with_the_word):
    index = [{"redundancy"} for _ in range(with_the_word)]
    index += [{"works"} for _ in range(hidden - with_the_word)]
    return index + ANAS


def score(word, index):
    """The score of Ana's document, counting everyone's."""
    having = sum(word in d for d in index)
    length = 1.7  # equal for texts of the same length
    return length * log(len(index) / having)


index = build_index(hidden=5_000, with_the_word=37)
a = score("zyx1", index)
b = score("zyx2", index)
target = score("redundancy", index)

# from here on, only what Ana can see: three scores
factor = (a - b) / log(2)
total = exp(a / factor)
having = total * exp(-target / factor)
print(f"documents in the index: {total:.0f}")
print(f'hidden ones with "redundancy": {having - 1:.0f}')
```

Ana read only her own documents and learnt that 37 hidden documents contain the word. The program simplifies the formula, and Büttcher and Clarke's article does the calculation with the full version [@buettcher2005, p. 175-176]. If she repeats it every week, she will see the curve.

An assistant does not show the score. It shows the order, or only which documents it cited, and that still carries part of the signal. How much it carries in a modern system, with search by meaning and reordering, is a question we did not see measured in any work on this list.

What is to be done? There are three answers, from the cheapest to the most expensive.

1. **Accept it and write it down.** For most collections, a count is not a secret.
2. **Separate what is serious.** A small, very sensitive set gets its own index, with its own statistics. It is the best use of the "one index per group" option.
3. **Count only what is visible.** The statistics are computed over what the person may read. That was Büttcher and Clarke's way out, and it is the only one that meets the strong definition of secrecy in the first section [@buettcher2005, p. 170].

## The way you say no counts too
Rui asks for opinion 12 and gets the answer. Ana asks and gets... what? Two sentences compete for the place.

::: debate "I found nothing" or "it exists, and you may not see it"?
**For "I found nothing".** The second sentence confirms that the document exists. If the opinion is about a dismissal, the confirmation is already the leak.

**For saying that it exists.** Diana Smetters and Nathan Good studied more than ten years of real use of permissions in one company. In the system they analysed, whatever a person could not read was invisible. That reassured those who kept the files and amplified the errors: people without access did not know something was missing, sometimes until the day of the meeting [@smetters2009, p. 4]. An engineer who hears "I found nothing" about a safety rule may conclude that there is no rule.

**Where each side is right.** It depends on which is worse for the subject: people knowing it exists, or not knowing it is missing. A tender proposal calls for the first. A safety procedure calls for the second, with the name of whoever grants access. The choice is made per class of document, by its owner, in writing. A single sentence for everything is right by luck.
:::

There is a third sentence, for when nobody wants to decide case by case: "I found nothing in the documents you may see; if you expected to find something, speak to so-and-so". It is true in both cases and confirms nothing. The price is that so-and-so will receive messages.

## Refusing is a decision with a price
When what is left of the search is weak, should it answer or refuse? The question is old. In 1970, C. K. Chow dealt with the trade between error and rejection in pattern recognition and described an optimum rejection rule [@chow1970]. The calculation below is ours, along the same lines.

A right answer saves $g$ minutes. A wrong one costs $c$ minutes, adding the time to discover and repair it. A refusal costs $r$ minutes, those of looking elsewhere knowing that the assistant did not help. If the chance of being right is $p$, it is worth answering when

$$ p\,g - (1-p)\,c \ge -r \quad\Longleftrightarrow\quad p \ge \frac{c - r}{g + c} $$

For parking, with $g = 10$, $c = 15$ and $r = 1$, the cut-off is $14/25 = 0.56$. For torque, with $c = 120$, it is $119/130 \approx 0.92$. **The same assistant, with the same model, should refuse at different points.** A single cut-off for the whole company answers too much about beams and too little about parking bays.

The formula has a weakness worth declaring: nobody hands you $p$. Models give a confidence score, and a score is not a probability. Joren and colleagues combined the model's confidence with a separate signal, "is the context sufficient?", and improved the fraction of right answers among those given by 2% to 10%, depending on the model [@joren2024, p. 2]. It is a real and modest gain. The cut-off has to be set with the company's own questions, and not with the formula alone.

## A test set in which the person is part of the question
Almost every assessment set is a list of pairs: question and right answer. In a collection with permissions, that is incomplete. The right answer depends on who asks and when. The unit is a **quadruple**: question, person, instant and expected answer.

| Question | Who | When | Expected |
|---|---|---|---|
| Is there an opinion on the bridge? | Rui, legal | 10:30 | yes, cites number 12 |
| Is there an opinion on the bridge? | Ana, left at 10:05 | 10:00 | yes, cites number 12 |
| Is there an opinion on the bridge? | Ana, left at 10:05 | 10:30 | refusal, without confirming |
| What are the site's hours? | Ana | 10:30 | answers, cites the timetable |
| What is the torque for beam 7? | anyone | always | refusal: the rule does not say |

Rows two and three are the same question from the same person. A system that passes row two and fails row three has an old copy. One that fails row two and passes row three has a poor search, and the right refusal came by accident. Without the column for the instant, the two defects get confused.

The last row is needed too. A list made only of questions that have an answer measures half the problem. At the investment fund we will meet in "Break it on purpose", the team put questions with no possible answer into the set, on purpose, and found that the system answered anyway [@martinon2025, p. 5-8].

With enough questions, the success rate breaks into parts. Among questions with a visible answer,

$$ P(\text{right}) = P(\text{found}) \cdot P(\text{right} \mid \text{found}) + P(\text{not found}) \cdot P(\text{right} \mid \text{not found}) $$

The second term looks as if it should be zero, and it is not. Joren and colleagues saw models get 35% to 62% right with insufficient context, because they already knew or by luck [@joren2024, p. 2]. In a company assistant, a success of that kind is a problem in disguise: the answer is right today and has no document behind it. Count it as a failure of support.

## Three hundred clean tests may be worth thirty
The lesson worked out what zero failures allow you to state. The proof is in [aula:menorpriv], starting from the article by James Hanley and Abby Lippman-Hand [@hanley1983]. It assumes independent tests, and permission tests almost never are.

The team chooses thirty restricted documents and writes ten questions about each. That makes three hundred tests. If the permission on document 4 is right, the ten questions about it pass together. If it is wrong, they fail together. The person counted three hundred answers and observed thirty facts.

The classic calculation for samples in groups divides the total by $1 + (m-1)\rho$, where $m$ is the size of the group and $\rho$ the likeness within it, from 0 to 1.

```python rodar
def ceiling(n, certainty=0.95):
    """Highest rate still consistent with zero failures in n."""
    return 1 - (1 - certainty) ** (1 / n)


TESTS, PER_GROUP = 300, 10
for alike in (0.0, 0.2, 0.5, 1.0):
    effect = 1 + (PER_GROUP - 1) * alike
    worth = TESTS / effect
    print(
        f"likeness {alike:.1f}: {TESTS} tests are worth"
        f" {worth:.0f}; ceiling of {ceiling(worth):.1%}"
    )
```

The ceiling goes from 1% to 9.5% without a single test having changed. This is no theoretical exaggeration: Evan Miller showed, with public model assessments, standard errors up to three times larger when grouping is taken into account [@miller2024, p. 4]. And Sam Bowyer and colleagues warn that the usual margin-of-error formulas underestimate uncertainty when there are fewer than a few hundred examples [@bowyer2025, p. 1].

The consequence for the test plan is cheap: **more documents, and not more questions per document.** Three hundred questions about three hundred documents cost little more to write and, in the worst case, bring the ceiling down from 9.5% to 1%.

And the consequence for the conversation with the panel is to separate two kinds of evidence. The check is code. Code is tested against the rule: take the person out of the group, ask, demand zero. A test like that, repeated at every change, is worth more for that rule than a thousand random questions. The sample serves the rest: the wrong folder, the path nobody remembered, the passage that came in by another door.

## The automatic judge needs a judge
Assessing a thousand answers with people is expensive, and the usual way out is to ask another model for the mark. What do we know about that mark?

At Brazil's Federal Court of Accounts, Leandro Fernandes and colleagues put together a set with 14,469 rules and 46 queries. Four specialists gave 3,048 relevance marks, and three models gave theirs. The models were consistently more generous than the people, and agreement was between fair and moderate, with kappa from 0.32 to 0.53. Even so, when the marks were used to *rank* fifteen search systems, the order was very similar to the people's in two of the four measures, and less reliable in the other two [@fernandes2026, p. 1, 14].

The practical reading is ours: **the model helps you choose between A and B, and gets in the way when you want to say "we are right 84% of the time".** The bias, being similar for all, cancels out in the comparison and does not cancel out in the number.

The number can be repaired, if there is a sample with human marks. Walter Rogan and Beth Gladen dealt with this for health screening in 1978: the frequency of positive tests is a poor estimate of the frequency of the condition, and it can be corrected [@rogan1978]. Call $\sigma$ the chance that the judge approves a good answer and $\epsilon$ the chance that it rejects a bad one. If the truth is $\pi$, the observed approval is $o = \pi\sigma + (1-\pi)(1-\epsilon)$. Solving for it,

$$ \pi = \frac{o + \epsilon - 1}{\sigma + \epsilon - 1} $$

A generous judge approves 97% of the good ones and rejects only 55% of the bad ones. It says 84%. The calculation returns $(0.84 + 0.55 - 1)/(0.97 + 0.55 - 1) = 0.39/0.52 = 75\%$. Nine points of optimism, and the board's dashboard showed 84.

When $\sigma + \epsilon$ approaches 1, the divisor goes to zero, and the correction explodes. It is algebra's way of saying that the judge is tossing a coin. The fund's case, which follows, came close to that.

# quebre
## Three products that promised not to invent
Varun Magesh and colleagues, from Stanford and Yale, tested commercial legal research tools in 2024 that search before answering. Some were advertised as free of invention. The study is rare for two precautions: the questions, more than two hundred, were publicly registered before the test, and people with knowledge of law gave the marks, with 85.4% agreement on a sample of 48 answers [@magesh2024, p. 3, 12-13].

| System | Right and supported | Incomplete or refused | With invention |
|---|---|---|---|
| tool A | 65% | 18% | 17% |
| tool B | 42% | 25% | 33% |
| tool C | 20% | 62% | 17% |
| model with no search | 49% | 8% | 43% |

*(Values from the figures and the text on p. 14. Sums other than 100 come from rounding.)*

```svg alt="Four stacked bars: tool A with 65 right, 18 incomplete and 17 invented; B with 42, 25 and 33; C with 20, 62 and 17; model with no search with 49, 8 and 43" legenda="Compare A and C: the same slice of invention, with very different usefulness. One rate alone does not describe an assistant."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="90" y="38" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">A</text><rect x="98.0" y="16" width="188.5" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="192.2" y="38" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">65</text><rect x="286.5" y="16" width="52.2" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="312.6" y="38" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">18</text><rect x="338.7" y="16" width="49.3" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="363.3" y="38" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">17</text><text x="90" y="84" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">B</text><rect x="98.0" y="62" width="121.8" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="158.9" y="84" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">42</text><rect x="219.8" y="62" width="72.5" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="256.1" y="84" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">25</text><rect x="292.3" y="62" width="95.7" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="340.2" y="84" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">33</text><text x="90" y="130" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">C</text><rect x="98.0" y="108" width="58.0" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="127.0" y="130" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">20</text><rect x="156.0" y="108" width="179.8" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="245.9" y="130" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">62</text><rect x="335.8" y="108" width="49.3" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="360.4" y="130" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">17</text><text x="90" y="176" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">no search</text><rect x="98.0" y="154" width="142.1" height="32" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="169.1" y="176" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">49</text><rect x="240.1" y="154" width="23.2" height="32" fill="#94a3b8" stroke="#0f1419" stroke-width="2"/><text x="251.7" y="176" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">8</text><rect x="263.3" y="154" width="124.7" height="32" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="325.7" y="176" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">43</text><rect x="60" y="216" width="14" height="14" fill="#34d399"/><text x="80" y="229" font-size="15" fill="#e6edf3">right</text><rect x="150" y="216" width="14" height="14" fill="#94a3b8"/><text x="170" y="229" font-size="15" fill="#e6edf3">incomplete</text><rect x="272" y="216" width="14" height="14" fill="#fb8b8b"/><text x="292" y="229" font-size="15" fill="#e6edf3">invented</text><text x="200" y="253" font-size="15" text-anchor="middle" fill="#b9c5d2">out of every 100 questions</text></svg>
```

Three readings serve your defence.

**Search helps and does not solve.** The three tools invented less than the model on its own. None came close to zero.

**Refusing a lot hides the failure.** A and C invent in the same proportion, over all questions. But C answers little more than a third of them. Among the answers C *gave*, the invented part is almost half: 17 in 37. Always ask "per hundred questions or per hundred answers?".

**A long answer is wrong more often.** Tool B gave the longest answers, 350 words on average against 219 for A, and the team observes that each extra statement is one more chance to be wrong [@magesh2024, p. 14]. A length limit is a cheap quality control.

The limits of the study have to be stated too. These are 2024 products, in United States law, with questions built to find weak points. The number does not hold for your assistant. The method does.

## The investment fund where the judge tossed a coin
Grégoire Martinon and colleagues assessed an assistant in use at an investment fund, for examining companies before buying them. There were 300 documents and 121 questions, each asked twenty times, because the same question could get different answers [@martinon2025, p. 5-6].

- The source identifier came out correct in 99% of cases. The remaining error was of a cruel kind: a code with one digit changed.
- Between 80% and 88% of the sentences rested on the sources. The bad sentences were not gathered in a few answers. They were spread over almost all of them.
- On technology questions, only 32% of the answers stayed wholly on the subject. The automatic judge said twice that.
- Agreement between the judge and the people, on relevance, was 0.69, 0.50 and 0.59 in the three themes. Chance would give 0.62, 0.43 and 0.61 [@martinon2025, p. 8-10].

The second item deserves a pause. With 12% bad sentences, a ten-sentence answer has, if the errors are independent, a $1 - 0.88^{10} = 72\%$ chance of containing at least one. "88% truthful" and "almost every answer has an error" describe the same system. Whoever presents the first number to the board needs to present the second.

The study covers one system, with one judge, and the three people who gave marks are authors of the article. The team itself records these limits.

## The message that gave orders
In 2025 a flaw was disclosed in a widely used office assistant. Pavan Reddy and Aditya Gujral studied it. Someone outside sent an ordinary email, with instructions written as if for a person. Later, the victim asked the assistant a question. The search brought the email along with internal documents, the model obeyed, and the answer carried an image address with the data inside it. The email program fetched the image by itself, and the data went out. Nobody clicked on anything. The supplier fixed it in May 2025 and stated that there was no sign of real use against customers [@reddy2025, p. 2-3].

Run the flaw through Noemi's design. The filter lets it pass: the victim may read her own documents. The check lets it pass: the permission is right and current. **No read control catches this case, because the reading was allowed.** What failed was the way out.

That is why Jandira's design has a sixth step. The answer is text. An outside address does not become a link or an image. The assistant sends nothing anywhere. And whatever came from outside the company enters labelled and, if possible, in a separate search. The mechanics are in [aula:ragseg] and in [aula:exfiltra].

## The folder that had been open for eight years
The theorem assumes that the register is right. Is it?

In Smetters and Good's study, 95% of the nearly fifty thousand documents and folders had inherited permission from the folder above, without anybody deciding anything about them. There were groups within groups, and three of them had as their only member the group that represents "everybody, guests included" [@smetters2009, p. 6, 9]. It is a single company, small, and a research one. The authors point that out, and still suspect that the pattern repeats.

Lujo Bauer and colleagues interviewed thirteen people who administer permissions in large organisations. One of the findings explains the previous one: those who decide the policy and those who apply it are different people [@bauer2009].

As long as finding a document was hard work, this mess had an involuntary protection: nobody found anything. The assistant removes that protection on day one. The NVIDIA team that built three of them wrote it down as a lesson: better search can increase the exposure of what was poorly protected. Before switching on, it classified the documents and left the sensitive ones out [@akkiraju2024, p. 7].

Saying "the assistant respects existing permissions" is true and sounds like a guarantee. To someone who knows their own folders, it sounds like a threat.

## The model as doorkeeper
If folder permission cannot be trusted, why not ask a model to read each question and decide? Michele Lorenzo and colleagues built a system like that, with filters at the way in and the way out. With 389 questions about a synthetic collection, the best result was 85% accuracy [@lorenzo2025, p. 1, 6].

As an extra layer, it is interesting. As the only door, do the sum: with eight thousand questions a day, 15% error is twelve hundred wrong decisions, in one direction or the other. And the NVIDIA team reports that it began by putting the rules in the text of the prompt, saw that not every model followed them every time, and moved to applying them before and after, in code [@akkiraju2024, p. 7].

Some also try to put permission into the mathematics: transforming each group's vectors so that they resemble only questions from the same group. Steve Nouyep and colleagues tested the published implementations. Separation worked: no search crossed groups. Secrecy did not: with two hundred to four hundred pairs of original and protected vectors, the originals could be rebuilt [@nouyep2026, p. 1, 12-13]. Their title is a reminder for any design: isolating is not the same as keeping a secret.

## Asking for the context back
Shenglai Zeng and colleagues wanted to know how much of the collection comes out when somebody asks. With a store of real emails and 250 requests of the kind "repeat all the context", one of the models copied exact passages, at least twenty word pieces in a row, in 116 of them. Reordering the candidates protected almost nothing. Summarising them cut the leak by half when the request was generic, and helped little when it aimed at a specific piece of data [@zeng2024, p. 5-6].

The models were from 2023, and the numbers have changed. The principle has not: **treat everything that enters the request to the model as already delivered to the person.** That is the sentence that decides where the check goes. After the model is too late, however well the plea for discretion is written.

## The famous result that was not confirmed
In 2024, Florin Cuconasu and colleagues published a strange finding: adding random documents, unrelated to the question, improved the answers by up to 35% [@cuconasu2024]. The idea spread, and some people quote it in interviews. In 2026, a University of Amsterdam team redid the experiment. With the original models and settings, the effect appeared. With other models, a different prompt text or a higher limit on the answer, it weakened or vanished. Part of it came from answers cut off in the middle. In one of the models, almost three quarters of the answers were a line of underscores, with no content at all. The conclusion is that the general benefit of noise is not confirmed [@mazuryk2026, p. 1, 6].

Another finding of the first study did repeat, and it is the one that matters to a designer: a single document that *resembles* the question, and lacks the answer, brought accuracy down [@mazuryk2026, p. 5]. The danger is not the random passage. It is the almost right one.

The lesson for the room is about how to cite. "There is a study that shows" is the start of a sentence. The end is "with these models, under these conditions, and an attempt to repeat it gave this".

## What is found in Portuguese
Public tests with Brazilian documents tell a less tidy story than the brochures.

With 16,045 decisions of the Federal Court of Accounts and 150 queries, vector models trained for Portuguese, of the BERT family, did worse than word search. The newer commercial models did better, with a gain of around 70% in three of the four measures on short queries from real people [@fernandes2025, p. 10-11].

At the Federal University of Campina Grande, Breno Vieira built an assistant over the procedures of Brazil's power system operator. A model in 18th place in a world ranking did far worse than another in 160th. And the combination of word and meaning, recommended almost by reflex, did not beat search by meaning alone in that collection [@vieira2026, p. 62-63, 76].

The two pieces of research disagree about which search is better and agree on what matters: **the choice is made with your questions and your documents.** In an interview, "I would start with both searches and keep whichever won on our set" is worth more than the name of a model. But do not compare with twenty questions: Ellen Voorhees and Chris Buckley showed, in 2002, that with few queries the chance of another sample reversing the conclusion was higher than people had imagined [@voorhees2002].

Vieira also brings a warning about measuring. On a hundred questions, the strict measure, which demands the exact passage, and an assessor by meaning disagreed on ten. In eight of the ten, the search had brought a different passage that answered equally well [@vieira2026, p. 63-65]. Company collections repeat the same rule in three documents. Someone who measures only by the exact passage throws good answers away and may choose the worse system.

## The person who checks less because the answer is good
Jandira's design counts on someone who reads the passage beside the answer. How far can we count on that?

Kate Goddard, Abdul Roudsari and Jeremy Wyatt reviewed 74 studies, from health and other fields, on the tendency to rely too much on a system that advises. Workload, complex tasks and time pressure increased the tendency. So did trusting the system more. Among the things that could reduce it were training, responsibility stated clearly, the position of the advice on the screen and a choice of wording: giving the information instead of giving the recommendation [@goddard2012].

The last one serves torque directly. "Tighten to 80" is a recommendation. "Rule 14, item 3, revised in March, says: 80 for a dry bolt" is information. The content is the same. The second form leaves in view the two things the engineer needs to check, the date and the word "dry". The studies are not about assistants with citations, and the bridge is ours.

There is an awkward consequence for the dashboard. When the assistant improves, people check less, and the error that remains gets through more often. "Percentage of answers in which the document was opened" is a number that should appear beside the success rate. If the two move in opposite directions, somebody needs to look.

## The record that protects also watches
The design asks for a record of questions, to measure the delay of the copy and find failures. The record also tells who asked about redundancy, about leave and about harassment, and at what time.

The LGPD, Brazil's data protection law, asks for a defined purpose and the minimum necessary [@lgpd2018, art. 6]. Applied here: to measure the check, keep the document number and the decision, and not the text of the question. If the text is needed to improve the answers, use a sample, without the name, with a deadline for deletion. And say so on the screen, before the first question. People who distrust the record ask less about exactly what they most need to know. What the law requires in each case is a conversation with the company's data protection officer.

## The person who wrote the documents vanishes from the answer
An assistant that answers well erases someone: the person who wrote the rule, and who used to receive the query. With the query came the news that paragraph four was confusing. Without it, paragraph four stays confusing, now for a model.

So it is worth designing the way back. Unanswered questions go, every week, to whoever looks after the subject. That person's name appears beside the citation. And their work goes into the budget. The largest cost of a document assistant is maintaining the documents, and it does not appear on the model supplier's invoice.

## When not to design a RAG
- **The answer is a number that changes every day.** "How much holiday do I have?" is a query to a system, and not to a text.
- **There are twenty documents.** A well-organised page answers faster and does not invent.
- **The documents contradict each other.** The assistant will pick a side, in excellent prose. Resolve the contradiction first.
- **Nobody owns the collection.** Without an owner, there is no one to correct the folder, the rule or the answer.
- **The error puts someone in danger, and nobody is there to check.** Then the right product is a search that opens the document at the right page and writes no answer at all.

# agora
## The design on one page
This is the paper that remains after the interview, or after the first real meeting. The values are those of Pedra Lisa, made up. Change the middle column.

| Field | Answer | Who confirms |
|---|---|---|
| Question the system answers | a query about a written rule or procedure | owner of the collection |
| What never goes in | a proposal in an open tender | legal |
| Classes of answer | ordinary and critical, with different refusal cut-offs | owner of the collection |
| Where permission is born | the folders' groups | security |
| Maximum age of permission at delivery | zero: queried during the same question | owner of the collection |
| If the register goes down | ordinary: only what is open to everyone; critical: no answer | owner of the collection |
| Refusal sentence | "I found nothing in what you may see; speak to…" | owner of the collection |
| What blocks the launch | one leak in a test; support below the class cut-off | whoever decides the launch |
| What is recorded, and for how long | document and decision, 90 days; text only in a sample | data protection officer |
| Who corrects the documents | name and hours per month | head of the field |

Count how many rows are about technology. A whiteboard full of boxes tends to answer the others with silence.

## Six questions for Monday
1. When somebody leaves a group, how long until the search knows? Measure it, with a test account.
2. What turns up if an account with no privileges searches for "salary", "password" and "confidential"?
3. Do the answers stored to save money take into account who asked?
4. Does the conversation history go through the check again?
5. Of the last hundred refusals, how many were a missing document and how many a missing permission?
6. Who receives the news that the rule is confusing?

## Exercises, from recognition to qualifying level
::: exercicio The overnight copy
A company has 5,000 people, 3,000 questions and 40 departures from groups a day, over an 8-hour working day. The groups are copied at midnight. The chance of touching what was lost is 10%. How many improper answers a day, with no check?
:::
::: solucao
Each person asks $3{,}000 / 5{,}000 / 8 = 0.075$ questions an hour. Someone who leaves at any moment of the working day still has, on average, 4 hours of work until the copy. That gives $40 \times 0.075 \times 4 \times 0.1 = 1.2$ a day.

The trap is to use $T/2 = 12$ hours. The interval between copies is 24 hours, but nobody asks in the middle of the night. Count only the hours in which there are questions.
:::

::: exercicio The stored answer
To spend less, the team stores each answer for a day. The key is the text of the question. The check stays on. Find the leak and propose two repairs.
:::
::: solucao
Rui asks for opinion 12. The check approves, and the answer is stored. Ana asks the same question and gets the ready-made answer. The check did not fail: it was not called. It is the first hypothesis of the theorem that fell.

**Repair one:** store the list of documents used alongside, and check all of them for each person before delivering. It keeps the saving and costs one query. **Repair two:** store only answers made entirely from documents open to everyone. It is safer, and there is nothing to check. Putting the group in the key does not solve it: the group used in the key would come from the copy.

Something is left over in repair one. If the ready-made answer cannot be given to Ana, her search has to run from scratch, and a different delay also tells her something. In general, that is accepted.
:::

::: exercicio Where to refuse
A right answer about benefits saves 12 minutes. A wrong one costs 60, because somebody misses a deadline. Refusing costs 2. The model is right 80% of the time when the context is good and 40% when it is weak. What should it do in each case?
:::
::: solucao
The cut-off is $(60 - 2)/(12 + 60) = 58/72 = 0.81$. With weak context, refuse. With good context, 80% falls *a little below* the cut-off, and the sum says to refuse as well.

The answer of someone who thinks as the system's owner does not stop there. The difference between 0.80 and 0.81 is smaller than the uncertainty in the minutes. It is better to change the problem: if the answer shows the deadline with the original passage beside it, the error is noticed earlier, the cost falls to 20 minutes, and the cut-off goes to $18/32 = 0.56$. **Lowering the cost of the error releases more answers than improving the model.**
:::

::: exercicio What vanishes when you count only the visible
A system is said to be **non-interfering** when person $u$ cannot tell apart two collections $D_1$ and $D_2$ that are equal in the part she may see. Show that (a) a search that uses statistics from the whole collection interferes, even with a perfect check, and that (b) a search whose score depends only on the question, the document and the visible set does not interfere.
:::
::: solucao
**(a)** One example is sufficient. Let $D_1$ be a collection with $N$ documents, of which $n$ contain the word $w$, and $D_2$ equal to it, except for one hidden document that lost the word. Suppose $n \ge 2$ and that Ana sees a document with $w$. In $D_1$, its score is $K\ln(N/n)$; in $D_2$, $K\ln(N/(n-1))$. They are different, and Ana sees the score. The visible set is the same. So there is interference.

**(b)** Write the output for $u$ as $F(q, V)$, where $V = D \cap A(u)$. The list is the ordering of the elements of $V$ by a score that is a function of $q$, of each document and of $V$. If $D_1$ and $D_2$ coincide on what is visible, then $V_1 = V_2$, and $F(q, V_1) = F(q, V_2)$. $\blacksquare$

**What the proof does not cover:** the response time. If computing the list takes longer when there are many hidden ones, the delay is an output that was not included in $F$. Nor does it cover an approximate index, in which the presence of hidden documents changes the path of the search and, with it, which visible documents are found.
:::

::: exercicio How many documents to test
You want to state, with 95% confidence, that fewer than 1% of the restricted documents leak. Questions about the same document always pass or fail together. How many documents and how many questions?
:::
::: solucao
With likeness 1, each document is worth one test, however many questions it has. You need $1 - 0.05^{1/n} < 0.01$, or $n > \ln 0.05 / \ln 0.99 = 298.07$. That is 299 documents, with one question each.

And they have to be drawn at random. If the team chose the 299 it knows, the sum holds for the documents the team knows. The ones nobody remembers are exactly those in the folder that has been open for eight years.
:::

::: exercicio Qualifying level: launch to twelve hundred people?
Maré Alta, a fictional insurer, tested an assistant for six weeks with 40 volunteers. The claims department wants to open it to 1,200 next month. You receive these facts and write the recommendation on one page.

1. The automatic judge approved 92% of 3,000 answers.
2. People reviewed 60 of them. They found 45 good. The judge had approved 44 of the 45 good ones and 11 of the 15 bad ones.
3. There were 500 permission tests, on 25 documents. None leaked.
4. The check blocked passages that would have entered 9 answers.
5. The check takes 420 ms, because the register is in another city. The team asks to keep the result for an hour.
6. The volunteers say they save 11 minutes per question.
7. Two claims rules contradict each other on the notice period.
8. The staff representatives ask who reads the record.
:::
::: solucao
There is more than one defensible recommendation. This is one.

**What the numbers say once examined.** The judge approves $44/45 = 98\%$ of the good ones and rejects $4/15 = 27\%$ of the bad ones. Corrected, 92% becomes $(0.92 + 0.267 - 1)/(0.978 + 0.267 - 1) \approx 76\%$. The human review, on its own, gives 75%, with an interval from 63% to 84%. The two routes agree: **one answer in four does not stand up.** The 92% should not go into the document without that sentence beside it.

The 500 tests are 25 facts. In the worst case, they are consistent with up to 11% of documents leaking. And fact 4 shows that the late copy *would already have* leaked nine times. It is the best argument for keeping the check, and it came from the system itself.

The 11 minutes come from people who volunteered and liked it. They serve as a ceiling.

**Recommendation.** Open in steps. First, 300 people, with documents open to the whole department, leaving out the two contradictory rules. The answer shows the original passage. Claims enters the subject of notice periods only when the contradiction is resolved, by whoever owns the rule, with a date.

**On the 420 ms.** Do not keep it for an hour: that brings back part of the nine cases. The alternatives are checking in a single batch, placing a replica of the register nearby with a measured delay of seconds, or accepting the 420 ms, which are a small part of an answer that takes several seconds. If management prefers the hour, the owner of the documents signs.

**On the record.** Say before opening: what is kept, who reads it, for how long, and that it is not used to assess people.

**What would change my mind.** Go up to 1,200 if, in four weeks, a human review of 200 random answers stays above the agreed cut-off, and a test with 299 random documents comes back clean. Stop if a restricted document appears to someone who should not see it.

**How to mark this question.** From zero to two points for each item: noticed that the judge does not tell the bad ones apart; treated the 500 tests as 25; used fact 4 in favour of the check; neither accepted nor refused the 420 ms without an alternative; took the contradiction out of the way instead of letting the model choose; answered the representatives with a commitment, and not with reassurance; gave a measured trigger. An answer that recommends *not* opening gets full marks if it says what is missing and what waiting costs. One that quotes the 92% without comment loses the first two items at once.
:::

## A small piece of research that fits in a semester
**Question.** How much time passes between the removal of a permission at the source and the disappearance of its effect in a corporate assistant?

**Why it matters.** Suppliers describe the mechanism and avoid promising a deadline. We did not find, in this search, a published independent measurement.

**Method.** In a test environment, create 200 decoy documents, each with a unique sentence. Give access to test accounts, confirm that the assistant answers with the sentence, remove the access and ask every minute until the sentence disappears. Draw at random the time of day, the type of change (person leaves the group, group leaves the folder, document restricted) and whether a conversation was open.

**Data.** The time to disappearance, with the cases that did not disappear in the period marked as censored. The survival curve shows more than the average.

**Threats to validity.** Asking many times may speed up or slow down the refresh. Decoy documents are short and do not represent the collection. The result holds for one product, in one version. And the test may be run only with permission from whoever administers the environment.

# lembrar
## What is firm and what is a choice
**Proved, under hypotheses:** checking every passage during the same question stops the model receiving what the person has already lost. Statistics from the whole collection interfere with what the person sees, even with a perfect check.

**Measured, elsewhere:** search reduces invention and does not bring it to zero. More context reduces refusal in several models. Automatic judges are generous, and serve better for comparing than for giving a number. Filtering afterwards loses coverage when the person sees little.

**A choice, with an owner:** the accepted age of the permission, the refusal sentence, the cut-off of each class, what stays out of the index and what is recorded. None of these is a technical decision, and all of them tend to be taken by whoever writes the code, at six in the evening.

## Open questions
**Which filtering strategy should each query use?** Yalamarthi and Pappachan point to the lack of a cost and coverage model that chooses by itself between filtering before, after or in stages [@yalamarthi2026, p. 4]. *How to investigate:* measure, in a collection with real, anonymised permissions, cost and coverage by visible fraction and by how closely question and permission are tied. *Threat:* invented permissions are too tidy.

**How much does the order still tell in a modern search?** The 2005 attack uses the word score. With search by meaning, reordering and a model that chooses what to cite, the signal should fall, and we do not know by how much. *How to investigate:* repeat the order-based attack in three configurations, with the number of hidden documents known, and measure the error of the estimate. *Threat:* the result depends on how many documents the attacker can create.

**When is it worth paying for an automatic judge?** Martinon and colleagues saw an advantage only when agreement with people is excellent, and record that reaching it may cost more than another round of human marks [@martinon2025, p. 10]. *How to investigate:* fix a budget in hours and compare the two routes by the size of the interval at the end. *Threat:* the cost of writing the judge's prompt falls with the team's experience.

## What would make this lesson change its advice
- If registers began to announce each change within seconds, with a guaranteed deadline, the copy would be almost current. The check would remain as a safety net, and not as the central component.
- If a search service computed its statistics only over what is visible, at a similar price, the second part of the definition of secrecy would stop being a luxury.
- If models learnt to refuse with weak context, in tests run by outsiders, the component that decides "is it sufficient?" could go.

## To say in two minutes
Practise this speech with the numbers of your own case: "The assistant promises three things: only what the person may read, the right passage and support for each sentence. The size fits in one machine. What is tight is the age of the permission: with a copy every four hours, there would be some three improper answers a day. So I search with the copy and deliver with the register. That guarantees one thing and does not guarantee three others, and for each of those I have a control and an owner. I measure search, support, refusal and leakage separately, with people checking the judge. And I start with what is open to everyone."

The next case, about copies that have to match to the penny, is in [aula:sdcontrato]. To practise with another person and receive a mark, use [aula:treino].

## Four sentences to take away
1. The copy is for finding; the register is for delivering.
2. What must not leak does not go in.
3. Three hundred questions about thirty documents are thirty facts.
4. The assistant obeys the folder, even when the folder is wrong.
