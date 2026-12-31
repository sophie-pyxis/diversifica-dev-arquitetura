# ideia
## A family is a question with a reserved seat
In the first pass, Yara read four headings aloud and two of them got no answer. It is worth asking what sort of thing those headings are. "Technical", "data", "people" and "supplier" look like drawers for storing risks already found. That afternoon they did a different job: **they told the team where to look**. A full drawer stores. An empty drawer asks.

These are two different functions, and a list of families that suits one may be poor at the other.

| | For storing | For searching |
|---|---|---|
| When it is used | After the finding | Before the finding |
| What is expected of it | Each risk in one place only | No important place forgotten |
| A risk that fits in two | A flaw in the list | Good news: two paths lead to it |
| What an empty line says | There is nothing to file | A question is missing, or a person is |

This course already covers what comes after the finding. Writing cause, event and consequence belongs to [aula:risco]; owner and date, to [aula:registrorisco]. What stays here is the earlier moment: **how an architecture risk comes to be seen at all**.

::: definicao Family of risks, in this lesson
A set of questions about one kind of place where the design may fail, answered by one kind of person. **Architecture risk** is the possibility that a design choice, made or left unmade, prevents a goal of those who use or maintain the system.
:::

The second half of the first sentence does most of the work. "Data" deserves to be a separate family because the person who answers is Cida, not Bruno. If one person knew everything, a single family would do.

The second sentence has a detail that readers often pass over: the choice **left unmade**. It comes from a study that the next section describes.

## What nobody decided weighs more than the bad decision
In 2006, Len Bass and three colleagues at the Software Engineering Institute, part of Carnegie Mellon University, gathered the final reports of 18 architecture evaluations carried out between 2000 and 2005. They drew out 99 risk themes and asked of each one: did this come from something the team did, or from something it did not do?

The result was 25 themes of commission, 57 of omission and 17 that fitted neither. Two people classified them separately and agreed well, with a kappa of 0.82 [@bass2006, p. 21-22]. Boeing repeated the classification on evaluations of its own and found 16 of omission, 11 of commission and 1 of neither kind [@bass2006, p. 22].

An example helps. "We chose a database that cannot take the volume" is commission: there is a decision to discuss. "Nobody asked what the volume will be" is omission. The first shows up when the design is reviewed. The second does not, because a design has no box called "question we never asked".

That is why the bookshop survey read out the headings, not the risks. Reviewing what is written finds bad decisions. Only a list that comes **from outside** the design finds missing ones.

::: limite Where those 18 cases came from
Twelve systems belonged to the United States Department of Defense, two to another public body and four to companies [@bass2006, p. 1]. The authors warn that this is not a random sample: the only systems that go through such an evaluation are large, complex or worrying enough for someone to pay for it [@bass2006, p. 13]. The ratio of two to one is a good reason to look for omissions. It is not a constant of nature.
:::

The method used in those evaluations already carried the seed of the idea. Rick Kazman, Mark Klein and Paul Clements, who published it in 2000, define risk in two ways in one sentence: an important decision that **has not yet been made**, or a decision made whose consequences nobody fully understands [@kazman2000, p. 3]. This lesson's definition comes from there. They also ask for a third entry, the **non-risk**: a good decision that rests on assumptions. If the assumption changes, the non-risk has to be justified again [@kazman2000, p. 21-22]. It is the green you can sign, with the reason written beside it.

## The Brazilian rule orders you to search and leaves the drawers to you
In a Brazilian federal body that belongs to the government's technology administration system, known as SISP, nobody chooses whether to do this search. Normative Instruction SGD/ME 94, of 2022, which governs technology contracts, demands a Risk Management Map drawn up during planning, updated while the supplier is chosen and revised throughout the contract [@in94, art. 38]. The same rule defines risk identification and admits into it historical data, analysis, expert opinion and **the needs of interested parties** [@in94, art. 2, XII].

Notice what the text asks for and what it leaves open. It says when to search, who signs and which stages to cover. The article does not list which kinds of risk to examine. A map can satisfy the rule with twenty lines about tender deadlines and none about data. The mention of interested parties is the good opening: it authorises you to call Cida. For the wording of the rule and your own situation, the person to ask is the body's legal department.

## Each period drew its own families, and data was hardly ever there
The four families in this lesson are a teaching choice. Others chose differently, and the comparison shows what each split lets you see.

| Who | Families | What stays in the shade |
|---|---|---|
| SEI, 1993 | Product engineering; development environment; programme constraints | Data: no item has that name |
| SEI, 2006 | Architecture; process; organisation | Supplier and data appear scattered about |
| SEI, 2014 | Actions of people; systems failures; internal processes; external events | Data is the thing protected, not a place where risk is born |
| This lesson | Technical; data; people; supplier | Process, money, law, physical safety |

The first row is the most influential. Marvin Carr and colleagues organised software risk into three classes, divided into elements and attributes, with a questionnaire of neutral questions for each attribute [@carr1993, p. 8-11]. The full list has requirements, design, testing, contract, staff, morale, politics. Look for the word "data" in it, as a topic, and you will not find it [@carr1993, p. A-2]. In 1993 the program was the product. The question "do the shop and the website count the same thing?" had nowhere to live.

The second was built the other way round, from the bottom up. Bass's group wrote the 99 themes on cards and grouped them by likeness, with no drawers prepared in advance. Fifteen categories came out, in three groups, and one theme could sit in two: that happened to 21 of them, and one sat in three [@bass2006, p. 3-5]. The authors defend the overlap, because nobody has to argue over where to file something [@bass2006, p. 4]. It is the "for searching" column of our table.

The third comes from security and copies the split banks use for operational risk [@cebula2014, p. 1-3]. That other use belongs to [aula:riscooper].

A modest conclusion follows: **the split ages**. When a kind of failure becomes common, someone notices that it has no drawer. If your organisation uses a risk list written ten years ago, look in it for the word "data", the word "cloud" and the word "model".

## The name on the drawer steers the eyes of whoever is searching
Choosing families is choosing where attention goes. Kalle Lyytinen, Lars Mathiassen and Janne Ropponen took that idea seriously in 1998. They treated software risk as a mismatch between four components of an organisation: task, structure, technology and actors. With that ruler they examined four classic methods and showed that they differ considerably in the role they give to managers and in the actions they make possible. Their advice is to know the limits of each and to combine them [@lyytinen1998].

We read this article only in its abstract, and that already allows one important distinction. In the trio's reading, risk lives in the **mismatch between** components. In a list of four families, risk seems to live **inside** each one. The "Line by line" part returns to this, because the worst cases tend to sit in between.

Susan Sherer and Steven Alter asked the next awkward question, in 2004: are the risks we call "information system risks" really about information systems? After organising hundreds of published factors, they concluded that more than half held for any system of work, with or without a computer [@sherer2004]. Remember that when someone says people and contracts "are not architecture". Much of what brings down a system would bring down a kitchen too.

## The same risk has a family and an address
The family says **who can answer**. It does not say **where it hurts**. Those are two questions, and the second is the one a director asks first.

In the author's practice, every risk is given an address along the path of the work: the stretch where someone first feels the damage. In the bookshop, the path is that of a book being sold: count, sell, deliver. There is a fourth stretch, invisible to the customer: changing the system afterwards.

The two stock rules belong to the data family. They were born in a meeting that never took place, and they bite at the counter, with a person waiting for the book. Someone who sees only the family calls Cida. Someone who also sees the address warns the counter.

::: definicao Where a risk bites, in this lesson
The first point on the path at which somebody outside the team would notice the problem. The place where it is **born** is usually another, and that is where it gets repaired.
:::

The address does not replace the sum of chance and effect, which has flaws of its own in [aula:matrizrisco]. That one gives the size. This one gives the place.

**In one sentence:** the family helps you find who knows; the address, who suffers.

## Four neighbours that look like the same thing
- **A quality requirement** says what the system has to withstand, with a number. It is the subject of [aula:atributos]. The technical family asks which of those numbers nobody wrote down.
- **An assumption** is what the plan takes for granted without checking, in [aula:raid]. "The shop's stock and the website's stock count the same thing" was an assumption. It became a risk when someone noticed that nobody had looked.
- **Schedule and scope risk** is about the programme of work, not the design. It lives in [aula:riscoprograma].
- **Technical debt** is a risk someone has already agreed to carry, usually without writing it down; it has its lesson in [aula:divida].

# imagine
## The survey is right about the roof and wrong about the electricity bill
**Where it is right.** A surveyor brings the list from home. It was written before seeing that particular house, by people who have seen many others. That distance is what allows an absence to be noticed: the list says "roof" even when nobody on the visit looked up.

**Where it misleads.** In a house, roof and wiring are separate parts, each with its own defects. In a system, the families mingle. Water from the roof dripping onto the wiring is the common case, not the exception.

**What it hides.** A house survey has a seller, who knows about the leak and has a reason not to mention it. In the bookshop nobody hid anything. In other places, the person who knows weighs up what may happen to them if they speak. The list does not solve that, and the part on what goes wrong shows what helps.

# preveja
## What is not drawn disappears, even for people who know the subject
The question in the first pass looks obvious once answered. Before that, hardly anyone notices the gap. There is a well-known experiment on this, run by Baruch Fischhoff, Paul Slovic and Sarah Lichtenstein in 1978 and described by the authors themselves two years later.

They showed three groups a diagram of the reasons why a car fails to start: battery, fuel, ignition, starting system and others, plus a branch called "all other problems". One group saw the full diagram. The others saw pruned versions, with three of the branches missing. Each person said what share of failures belonged to each branch.

People who saw the pruned diagram should have put everything that was missing into "other". In one version, that branch needed to rise from 7.8% to 46.8%. It reached 14.0%, less than double. The rest was shared among the causes still on the page, which came to look more important than they were [@slovic1980, p. 8-9, 36].

```svg alt="Three bars: 7.8 per cent in the full diagram, 46.8 per cent that would be correct in the pruned diagram and 14 per cent that people answered" legenda="How much belongs in other problems. The middle bar is the answer of someone who noticed the gap. The right-hand bar is what people gave, less than twice the first. Data as told by Slovic and colleagues (1980); drawing made for this lesson."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">share of failures in “other problems”</text><path d="M20 206H380" stroke="#94a3b8" stroke-width="2"/><rect x="36" y="181.04" width="68" height="24.96" rx="4" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="70" y="173.04" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">7.8%</text><text x="70" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">full</text><text x="70" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">diagram</text><rect x="166" y="56.24000000000001" width="68" height="149.76" rx="4" fill="#34d399" stroke="none" stroke-width="2"/><text x="200" y="48.24000000000001" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">46.8%</text><text x="200" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">pruned:</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">correct</text><rect x="296" y="161.2" width="68" height="44.800000000000004" rx="4" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="330" y="153.2" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">14%</text><text x="330" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">pruned:</text><text x="330" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">answered</text><path d="M302 156V60H364V156" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/></svg>
```

Professional mechanics did not do much better than the general public on the test [@slovic1980, p. 43]. Knowing the subject helps little in noticing a hole in the diagram of the subject. That is what happened to the bookshop team: competent people, reading a partial list, thought it was a good one.

The exact numbers come from small groups, of 93, 29 and 26 people, students doing a task on paper [@slovic1980, p. 36]. What matters here is the direction of the effect: **the label "other" protects nobody**. A list with four families and a line for "any other risks" will receive almost nothing on that last line.

## Splitting one family in two raises the alarm
The same group tested the opposite. A set of problems presented as two branches was given about 30% more failures than when it came as one [@slovic1980, p. 15].

Read that with the person who builds the list in mind. If the technical side has five headings ("performance", "security", "tests", "queues", "code") and people have one, the technical side will look five times riskier before any conversation starts. Whoever chooses how many drawers each subject gets has already chosen part of the result. Giving **one heading to each family**, as Yara did, is an attempt not to decide that by accident.

## The sector does not tell you where the risks are
Another natural prediction: similar systems have similar risks, so you can copy your neighbour's list. Bass's group went to check. They compared evaluations from the same domain, such as three in avionics and four in command and control, and found no likeness beyond chance. Nor did they find a link between stating performance as a goal and having a performance risk [@bass2006, p. 17-20].

With 18 cases, an absence of association is weak evidence, and the authors say that data are lacking. Even so, caution points the same way: your neighbour's list is a source of **questions**. Their answers will not serve you.

## Whoever leads the survey also has a room inside their head
Bringing in an outsider to lead seems to cure the team's bias. It cures one and brings another. Performance was one of four kinds of risk present in more than half of the 18 evaluations, and the authors offer three explanations. The third is about themselves: the evaluating group often included performance experts, who tended to look for problems in their own field [@bass2006, p. 13].

Security gives the opposite example. Every security theme found was one of omission. The authors venture that the subject is hard and that teams had left something aside, and they say they have no proof of it [@bass2006, p. 23].

The two observations ask for the same care. Before trusting a list, ask what the experience of the person who led it is made of. If it was someone from networks, the absence of network risks is good news, and the absence of data risks still says nothing. This holds for the lesson too: whoever wrote it chose four families, and your own choice may be better for your case.

The memory of the house also chooses where people look. Mark Richards and Neal Ford tell of an organisation that once lost contact with its stores in Italy. Years later, its architects still met each new design with the same question: what if we lose Italy? The chance of it happening again was very small [@richardsford2020, p. 30]. On another page the same case looks different: there, surviving that failure is a demand from the client, and the team treats it as a requirement [@richardsford2020, p. 60]. It is the recollection of a colleague of one of the authors, not a study. The two versions teach more together than apart: a fright may become a requirement, as long as someone decides so with open eyes.

Every team has an Italy. Imagine that the bookshop's is a Christmas Eve when the site went down. Yara would make two lists: the risks someone has measured, and the risks the team only remembers. Whatever is only on the second is not deleted. It gains two questions: how many times has it happened, and what has changed since?

## "If it were serious, someone would have said"
This is the most expensive prediction. The 1993 method starts from the opposite assumption: risks are generally known to the technical staff and poorly communicated to those who decide [@carr1993, p. 7]. The authors describe the unspoken risk as an uneasy feeling, a doubt that the person keeps to themselves [@carr1993, p. 3].

Silence has causes that have been studied. James Detert and Amy Edmondson interviewed people inside a large corporation and found rules that nobody wrote and many people follow, about when it is dangerous to speak to those in charge. In later studies, with other people, those beliefs helped to explain silence at work beyond what other factors already explained [@detert2011]. We know this article through its abstract. The consequence for the survey is direct: an invitation to speak has to come with some protection, and a box on a form is not protection.

# rodar
## Silence counts only when the question could have been answered
Yara wrote "ask" where a risk would go. The gesture looks modest, and there is a reason for it that can be proved. When a family ends up with no risks, there are two explanations: there is no risk, or the question had no way of finding it. The calculation below separates the two.

Let $p$ be the chance, before the meeting, that a serious risk exists in a family. Let $s$ be the chance that the meeting finds it, **if it exists**. That $s$ depends on who is in the room and on what was asked.

::: teorema What is learned from "nobody mentioned anything"
If the meeting never reports risks that do not exist, the chance that there is a risk after a silent meeting is

$$ \Pr[\text{risk} \mid \text{silence}] = \frac{p\,(1-s)}{1-p\,s} $$

When $s = 0$, the result is $p$: the silence changes nothing.
:::

::: demonstracao
Silence happens in two ways. Either the risk exists and was not found, with chance $p(1-s)$; or it does not exist, with chance $1-p$. The sum is $p - ps + 1 - p = 1 - ps$. The part in which the risk exists, divided by the total, gives the formula. With $s = 0$, the numerator is $p$ and the denominator is 1.
:::

Put in some made-up numbers. Before the conversation, Yara would have given a 40% chance of a serious problem in the data.

| Who answered | $s$ | Chance of a risk after the silence |
|---|---|---|
| Only the people who write the programs | 0 | 40% |
| That team, with the right question read aloud | 0.2 | 35% |
| Someone who uses the stock now and then | 0.5 | 25% |
| Cida, with a sample in her hand | 0.9 | 6% |

The first row is the green on the directors' dashboard. The last is a green someone can sign. The two would be the same colour.

```svg alt="Four falling bars: 40, 35, 25 and 6 per cent, as the chance of the question finding the risk goes up" legenda="Chance that a serious risk remains after nobody mentions anything. The first bar equals the opinion held before the meeting: silence from people who could not see tells you nothing. Made-up numbers, calculated for this lesson."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M20 206H380" stroke="#94a3b8" stroke-width="2"/><path d="M20 46H380" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><text x="376" y="36" font-size="15" fill="#c084fc" text-anchor="end" font-weight="700">before: 40%</text><rect x="32" y="46" width="56" height="160" rx="4" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="60" y="68" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">40%</text><text x="60" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">only the</text><text x="60" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">team</text><rect x="125" y="66" width="56" height="140" rx="4" fill="#facc15" stroke="none" stroke-width="2"/><text x="153" y="88" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">35%</text><text x="153" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">team and</text><text x="153" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">question</text><rect x="218" y="106" width="56" height="100" rx="4" fill="#facc15" stroke="none" stroke-width="2"/><text x="246" y="128" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">25%</text><text x="246" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">uses it</text><text x="246" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">sometimes</text><rect x="312" y="182" width="56" height="24" rx="4" fill="#34d399" stroke="none" stroke-width="2"/><text x="340" y="174" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">6%</text><text x="340" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">Cida and</text><text x="340" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">a sample</text></svg>
```

The model makes a simplification that should be stated: it supposes that a meeting never invents a risk. In practice meetings do, and a false risk costs hours. For deciding whether silence is reassuring, $s$ remains what governs the answer.

## Repeating the same meeting does not find what the room cannot see
A common response to the grey dashboard is to book another meeting with the same team. There is a limit to what that can achieve.

::: teorema More rounds with the same room
Suppose each person in the room can mention only risks that their work lets them see. A risk that nobody in the room can see has zero chance of being mentioned, however many meetings there are.
:::

::: demonstracao
Let $q_i$ be the chance that person $i$ mentions the risk in one round. The chance that it escapes a round is the product of the $(1-q_i)$, supposing each speaks for themselves. If nobody sees it, every $q_i$ is zero and the product is 1. In $n$ rounds, the chance of escape is $1^n = 1$.
:::

The hypothesis is strong: it supposes that asking does not change what a person can see. Sometimes it does. Bruno heard the question about the stock and realised that he had never checked. A good question turns $q = 0$ into a small $q$, because it exposes the doubt. It does not turn the doubt into an answer. For that, someone had to ring the city centre shop.

A study by Soares Netto, at the University of Brasília, shows this effect of the question. He went back to a technology contract already concluded in a federal body, whose list had six risks, one of them repeated. He gave the same team, of two people, a script with dozens of items. They ticked 17 more, among them overwork, insufficient training and loss of command of the business knowledge [@soares2013, p. 117-121]. The same two people came to see more.

Read it carefully before celebrating. Ticking an item on a list costs a second, and the study did not check which of the 17 were real risks. It is a single case, assessed by the person who created the script. It supports "the question jogs the memory". It does not support "the list improves the contract".

## Whom to invite when there is room for only two
An hour from five diaries is expensive. Suppose Yara can call only two people from outside. She lists the questions the room cannot answer and marks who answers each. The case is made up.

| Question | Cida, stock | Nilo, contracts | Rute, coordinates the shops |
|---|---|---|---|
| Do the shop and the website count alike? | yes | | yes |
| Who corrects a wrong number? | yes | | |
| Who else can fix billing? | | yes | yes |
| Who has too much work? | yes | | yes |
| What if delivery stops? | | yes | yes |
| When does the contract end? | | yes | |

Instinct says call the person who answers most: Rute, with four. After her, Cida adds one new question, and so does Nilo. The total is five out of six. Cida and Nilo together answer all six, and neither looked like the best choice alone.

The method of always calling whoever adds most is called **greedy**. It makes mistakes, and the size of the mistake is limited.

::: teorema What the greedy method guarantees
With $k$ invitations, let $M$ be the largest number of questions that a perfect choice covers. The greedy method covers at least $\left(1 - (1 - 1/k)^k\right) M$. For $k = 2$ that is 75%; for $k = 3$, 70%; and never less than 63%.
:::

::: demonstracao
Let $c_j$ be the number of questions covered after $j$ invitations. There are $M - c_j$ still missing from the perfect choice. Its $k$ people cover, between them, at least $M - c_j$ questions not yet covered. So one of them covers at least $(M - c_j)/k$ new questions, and the greedy method picks someone who adds that or more. Then $M - c_{j+1} \le (1 - 1/k)(M - c_j)$. Applying this $k$ times from $c_0 = 0$ leaves $M - c_k \le (1-1/k)^k M$. Since $(1-1/k)^k$ rises towards $1/e \approx 0.37$, the coverage always stays above 63%.
:::

The general problem, for functions in which each addition yields less than the one before, was studied by Nemhauser, Wolsey and Fisher [@nemhauser1978]. The proof above is this lesson's, for the case of counting questions.

Yara does not need a formula on Monday. She needs the table. It replaces "who is important?" with "which question would go unanswered without this person?". Notice what happens to Rute: by job title she would be the first guest, and everything she answers is also answered by Cida or Nilo. Notice too that the table has a hole no calculation can detect. It contains only the six questions Yara thought of.

## Who leads, and who receives the list
Two questions are left out of almost every meeting script, and the 1993 report answers both.

**Does the person leading need to be an expert?** In the trials, no. Trained people led well without knowing the project in depth, provided they had practice in facilitating conversations and had watched someone experienced do it [@carr1993, p. 20]. What cannot be missing is the manner: asking without judging. An eyebrow raised at the third answer puts an end to the fourth. The same source recommends groups of up to five people and, to hear more people, more conversations rather than larger groups [@carr1993, p. 19].

**Who receives the list?** In the trials, a single copy stayed with the project manager, without saying who had said what. The reason given is uncomfortable and honest: in many organisations, a project with a list of risks is seen as a project in trouble [@carr1993, p. 16].

::: debate Should the list circulate?
**For restricting it.** People who speak with protection say more. A raw list, read by someone who was not there, becomes an accusation or a piece of office news.

**For opening it.** Those who do not receive the list cannot help. And restriction gives one person the power to forget the line that bothers them.

**One way out, proposed by this lesson.** The lines go to those who took part, without names, and the manager has a week to answer each: I will treat it, I accept it, I disagree and here is why. The name of whoever spoke stays with the person who led, and leaves only with permission. The manager's silence then becomes visible too.
:::

## An hour of meeting pays for itself with a small chance of a find
Five diaries for an hour look expensive. That price can be compared with what it buys. Let $E$ be the cost of treating the risk now, $L$ the cost of treating it after the design is closed and $h$ the cost of the survey. The expected gain is

$$ V = p\,s\,(L - E) - h $$

It reads directly. The survey pays only when the risk exists, when the survey finds it and when treating it early costs less.

With made-up numbers, in days of work added up over everyone: treating the stock rule now costs 6; later, with two systems written and data to correct, 40; the whole survey costs 1. With $p = 0.4$ and $s = 0.9$, the gain is $0.36 \times 34 - 1 \approx 11$ days. Without Cida in the conversation, $s$ is zero and the gain is $-1$: the meeting becomes pure cost.

The more useful question is another: from what chance does the hour pay for itself? Setting $V$ to zero, $p = h / (s(L-E)) = 1/(0.9 \times 34) \approx 3\%$. A chance of three in a hundred already pays for the survey, **if** the right person is in it. When $L$ and $E$ are alike, because the system can be rebuilt in a week, the sum turns round and ten minutes will do. That is the condition the decision in the first pass left in writing.

The weak link is $L$. Nobody knows what later will cost, and those who defend the survey tend to exaggerate. Do the sum with half your $L$. If the decision does not change, stop arguing about the number.

## Five of the eight risks bite before the book goes out
Yara gathers everything that the survey and the crossings brought in. There are eight risks. In a list they look like eight problems of the same size. She spreads them along the path of a sale.

```svg alt="A path with four stops, from top to bottom. Count has two risks, sell has three, deliver has two and change has one" legenda="Go down the path of the sale. Each number is a risk, on the stretch where someone feels it first. The pink line marks the book going out: five of the eight sit above it. Made-up case."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect x="0" y="0" width="400" height="440" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><path d="M34 86.0V400.5" fill="none" stroke="#475569" stroke-width="4"/><text x="16" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">the path of a book being sold</text><rect x="66" y="44" width="322" height="84" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="80" y="68" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">Count</text><circle cx="92" cy="85" r="11" fill="#34d399"/><text x="92" y="90" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="110" y="90" font-size="15" fill="#e6edf3" text-anchor="start">two stock rules</text><circle cx="92" cy="110" r="11" fill="#34d399"/><text x="92" y="115" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="110" y="115" font-size="15" fill="#e6edf3" text-anchor="start">reservations fixed by hand</text><rect x="66" y="138" width="322" height="109" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="80" y="162" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">Sell</text><circle cx="92" cy="179" r="11" fill="#6aaeff"/><text x="92" y="184" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="110" y="184" font-size="15" fill="#e6edf3" text-anchor="start">queue with no limit</text><circle cx="92" cy="204" r="11" fill="#6aaeff"/><text x="92" y="209" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><text x="110" y="209" font-size="15" fill="#e6edf3" text-anchor="start">billing with no tests</text><circle cx="92" cy="229" r="11" fill="#6aaeff"/><text x="92" y="234" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><text x="110" y="234" font-size="15" fill="#e6edf3" text-anchor="start">billing with one person only</text><rect x="66" y="277" width="322" height="84" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="80" y="301" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">Deliver</text><circle cx="92" cy="318" r="11" fill="#facc15"/><text x="92" y="323" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><text x="110" y="323" font-size="15" fill="#e6edf3" text-anchor="start">one delivery company</text><circle cx="92" cy="343" r="11" fill="#facc15"/><text x="92" y="348" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><text x="110" y="348" font-size="15" fill="#e6edf3" text-anchor="start">addresses held by them</text><rect x="66" y="371" width="322" height="59" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="80" y="395" font-size="17" fill="#c084fc" text-anchor="start" font-weight="700">Change</text><circle cx="92" cy="412" r="11" fill="#c084fc"/><text x="92" y="417" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">8</text><text x="110" y="417" font-size="15" fill="#e6edf3" text-anchor="start">stock and sales tied together</text><circle cx="34" cy="86.0" r="20" fill="#0f1419" stroke="#34d399" stroke-width="2"/><g transform="translate(22 74.0) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><circle cx="34" cy="192.5" r="20" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><g transform="translate(22 180.5) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><circle cx="34" cy="319.0" r="20" fill="#0f1419" stroke="#facc15" stroke-width="2"/><g transform="translate(22 307.0) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><circle cx="34" cy="400.5" r="20" fill="#0f1419" stroke="#c084fc" stroke-width="2"/><g transform="translate(22 388.5) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><path d="M66 262H388" fill="none" stroke="#f472b6" stroke-width="2" stroke-dasharray="7 5"/><rect x="104" y="251" width="246" height="22" rx="4" fill="#0f1419" stroke="none" stroke-width="2"/><text x="227" y="267" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">book goes out: 5 have bitten</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M56 86.0V400.5"/></circle></svg>
```

| Stretch | Risks | Who notices first |
|---|---|---|
| Count | 1. Two stock rules. 2. Cida corrects the reservations by hand | Whoever serves at the counter |
| Sell | 3. Order queue with no limit. 4. Billing with no tests. 5. Billing with only one person | Whoever is paying |
| Deliver | 6. A single delivery company. 7. Customers' addresses held by that company | Whoever is waiting at home |
| Change | 8. Stock and sales can only go live together | Bruno's team |

Two plus three makes five. The title of the figure already tells the news, and that is deliberate: in the author's practice, the title of a section or a drawing is the finding, with its number inside. "Project risks" is a subject. "Five of the eight bite before the book goes out" is something people can discuss.

**Why it works.** A crowded stretch shows where a single protection might cover several risks. An empty stretch hands back this lesson's question: is there nothing there, or did nobody look? The right-hand column names the people who should have been invited.

**What it costs.** An hour to agree on the stretches, and a number in the title that ages along with the table. If one risk leaves, both change on the same day.

**When not to use it.** With three or four risks, a list will do. And when the damage has no place, like a fine that arrives a year later, the path of a sale hides the problem instead of showing it. Give it a stretch of its own: "afterwards".

This is the author's practice. In this search we did not find a study comparing the list with the map by stretches.

## Seven questions from the director in front of a drawing
On 10 March the drawing goes upstairs. Gerusa runs the bookshop chain. She does not write programs, and her name goes under the approval. What can a person in that chair ask that helps, and does not get in the way?

The author's practice gathers seven questions. None is about technology. Each points to one place on the sheet.

```svg alt="A drawing with shop, website, stock, billing and delivery. Seven numbered marks show where each question falls; billing and the small shop have dashed outlines" legenda="Follow the numbers in the order of the table. A dashed outline: still a promise, or nobody was heard. Mark 3 sits on an arrow, and not on a box. Made-up case."
<svg viewBox="0 0 400 400" font-family="system-ui"><rect x="0" y="0" width="400" height="400" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><rect x="14" y="24" width="92" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(48.0 30) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="60.0" y="73" font-size="15" fill="#e6edf3" text-anchor="middle">shop</text><rect x="14" y="122" width="92" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(48.0 128) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M5 16h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /><path d="M15 12h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M15 4h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /></g><text x="60.0" y="171" font-size="15" fill="#e6edf3" text-anchor="middle">website</text><rect x="154" y="73" width="92" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(188.0 79) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="200.0" y="122" font-size="15" fill="#e6edf3" text-anchor="middle">stock</text><rect x="294" y="73" width="92" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(328.0 79) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="340.0" y="122" font-size="15" fill="#e6edf3" text-anchor="middle">delivery</text><rect x="154" y="171" width="92" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(188.0 177) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="200.0" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">billing</text><rect x="14" y="220" width="92" height="58" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 5"/><g transform="translate(48.0 226) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="60.0" y="269" font-size="15" fill="#e6edf3" text-anchor="middle">small?</text><path d="M108 53H130V92H142" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M153 92l-11 -6v12z" fill="#94a3b8"/><path d="M108 151H130V112H142" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M153 112l-11 -6v12z" fill="#94a3b8"/><path d="M248 102H282" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M293 102l-11 -6v12z" fill="#94a3b8"/><path d="M200 133V159" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M200 170l-6 -11h12z" fill="#94a3b8"/><rect x="294" y="171" width="92" height="58" rx="8" fill="#2a2438" stroke="#c084fc" stroke-width="2"/><g transform="translate(328 177) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="340" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">sign</text><circle cx="106" cy="24" r="11" fill="#f472b6"/><text x="106" y="29" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><circle cx="246" cy="171" r="11" fill="#f472b6"/><text x="246" y="176" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><circle cx="268" cy="88" r="11" fill="#f472b6"/><text x="268" y="93" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><circle cx="154" cy="73" r="11" fill="#f472b6"/><text x="154" y="78" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><circle cx="246" cy="73" r="11" fill="#f472b6"/><text x="246" y="78" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><circle cx="106" cy="220" r="11" fill="#f472b6"/><text x="106" y="225" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><circle cx="386" cy="171" r="11" fill="#f472b6"/><text x="386" y="176" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><g class="move"><circle cx="106" cy="24" r="16" fill="none" stroke="#facc15" stroke-width="3"><animate attributeName="cx" calcMode="discrete" values="106;246;268;154;246;106;386" dur="14s" repeatCount="indefinite"/><animate attributeName="cy" calcMode="discrete" values="24;171;88;73;73;220;171" dur="14s" repeatCount="indefinite"/></circle></g><circle cx="26" cy="306" r="11" fill="#f472b6"/><text x="26" y="311" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="43" y="311" font-size="15" fill="#e6edf3" text-anchor="start">what stays the same</text><circle cx="26" cy="332" r="11" fill="#f472b6"/><text x="26" y="337" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="43" y="337" font-size="15" fill="#e6edf3" text-anchor="start">exists or promise</text><circle cx="26" cy="358" r="11" fill="#f472b6"/><text x="26" y="363" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="43" y="363" font-size="15" fill="#e6edf3" text-anchor="start">what travels</text><circle cx="26" cy="384" r="11" fill="#f472b6"/><text x="26" y="389" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><text x="43" y="389" font-size="15" fill="#e6edf3" text-anchor="start">where it bites</text><circle cx="214" cy="306" r="11" fill="#f472b6"/><text x="214" y="311" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">5</text><text x="231" y="311" font-size="15" fill="#e6edf3" text-anchor="start">what can&#x27;t be undone</text><circle cx="214" cy="332" r="11" fill="#f472b6"/><text x="214" y="337" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><text x="231" y="337" font-size="15" fill="#e6edf3" text-anchor="start">who wasn&#x27;t heard</text><circle cx="214" cy="358" r="11" fill="#f472b6"/><text x="214" y="363" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">7</text><text x="231" y="363" font-size="15" fill="#e6edf3" text-anchor="start">what you need of me</text></svg>
```

| Question | An answer that should worry you | An answer that serves |
|---|---|---|
| 1. What stays the same for those who buy and those who serve? | "Everything will get better" | "The counter still takes reservations by telephone. The hour at which a reservation expires changes" |
| 2. What on this sheet already exists, and what is a promise? | "It's nearly ready" | "These three boxes work today. This one exists in test. This one does not exist" |
| 3. What travels along this arrow, and who authorised it? | "That's the delivery integration" | "Name, address and telephone of the customer. The contract allows them to be used only for delivery" |
| 4. Where does it bite first, and who will feel it? | "The risks have been mapped" | "At the counter of the city centre shop, on the first Saturday" |
| 5. What cannot be undone, and on what day does that door close? | "We can change it later" | "The stock rule goes into two systems when the design closes, on the 14th" |
| 6. What did you not look at? | "We covered everything" | "We heard no small shop. The city centre one may be an exception" |
| 7. What do you need from me today? | "We only wanted to present it" | "Three signatures and a conversation with the delivery company" |

The second question deserves a finger on the paper. A drawing shows what exists and what is imagined with the same line, and the room leaves thinking it has bought something finished. The third tends to find real mistakes: one arrow serves for "the data passes through here" and for "this company has leave to open this drawer". Those are different things, and they ask for different lines.

The seventh protects everybody's diary. In the author's practice, the page says from whom it needs something **and of whom nothing is asked**. If Gerusa has nothing to decide, she needs to know it on the first line, and not at the end of the meeting.

::: exemplo Three questions she leaves out
**"Why aren't we using that tool I saw at the trade fair?"** The room will spend a week answering, because the question came from her.

**"Who forgot about this?"** She gains one name and loses the next ten warnings.

**"By what percentage does that reduce the risk?"** Somebody will invent a number, and it will turn up in another presentation without the word "guess".
:::

Reviewing a design before building it also serves those who decide from above. Joseph Maranzano and five colleagues wrote about their experience with architecture reviews, and they give two uses: finding project problems before they become costly, and taking timely information to senior management so that it can decide better [@maranzano2005]. We read the abstract. It is the account of people who ran the reviews, not a comparison with those who did not hold them.

## The meeting of 10 March, from request to paper
**The request.** Aurino manages the team that looks after the shop and the website. He writes to Gerusa: "the design is ready. I need your yes by the 14th". Yara adds a line: "and three decisions that are not ours to take".

**In the room.** Forty minutes, with Yara, Aurino, Bruno, Nilo and Cida. Gerusa looks at the map before the drawing.

- Gerusa: "Is eight a lot?"
- Yara: "It depends where. Five bite before the book goes out."
- Gerusa points at the delivery arrow: "what goes in here?"
- Bruno: "The order." He stops. "The whole order. With the purchase history."
- Nilo: "The contract talks about delivery. It says nothing about history."
- Aurino: "If we touch that, we lose the 14th."
- Gerusa: "And what do I lose if we don't?"

Nobody had the answer to hand, and that is where the meeting earned its keep. The history travelled because sending everything was quicker. Nobody decided to send it. It was an omission, of the kind that the 18 reports at the start of this lesson showed to be the most common.

**The decision.** Gerusa neither approves nor refuses the package. She gives a position to each risk, which is another of the author's practices: one "approved" laid over eight things hides which of them were discussed.

```svg alt="Eight risks split into three groups: three to treat before closing, three accepted with owner and date, two that the team settles" legenda="Read from left to right. The width of each band is the number of risks. Only the yellow band, with the dot, waits for the director's signature. Made-up case."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect x="0" y="0" width="400" height="296" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><rect x="14" y="56" width="74" height="184" rx="8" fill="#17202c" stroke="#b9c5d2" stroke-width="2"/><text x="51" y="146" font-size="30" fill="#e6edf3" text-anchor="middle" font-weight="700">8</text><text x="51" y="170" font-size="15" fill="#e6edf3" text-anchor="middle">risks</text><path d="M88 56C150 56 140 24 206 24V107C140 107 150 125 88 125Z" fill="#fb8b8b" opacity="0.3"/><rect x="206" y="24" width="182" height="83" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="226" y="74.5" font-size="26" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><g transform="translate(244 53.5) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="274" y="62.5" font-size="15" fill="#e6edf3" text-anchor="start">treat before</text><text x="274" y="82.5" font-size="15" fill="#e6edf3" text-anchor="start">closing</text><path d="M88 125C150 125 140 119 206 119V202C140 202 150 194 88 194Z" fill="#facc15" opacity="0.3"/><rect x="206" y="119" width="182" height="83" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="226" y="169.5" font-size="26" fill="#facc15" text-anchor="middle" font-weight="700">3</text><g transform="translate(244 148.5) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="274" y="157.5" font-size="15" fill="#e6edf3" text-anchor="start">accepted, with</text><text x="274" y="177.5" font-size="15" fill="#e6edf3" text-anchor="start">owner and date</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M88 159.5C150 159.5 140 160.5 206 160.5"/></circle><path d="M88 194C150 194 140 214 206 214V274C140 274 150 240 88 240Z" fill="#34d399" opacity="0.3"/><rect x="206" y="214" width="182" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="226" y="253.0" font-size="26" fill="#34d399" text-anchor="middle" font-weight="700">2</text><g transform="translate(244 232.0) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="274" y="241.0" font-size="15" fill="#e6edf3" text-anchor="start">the team settles</text><text x="274" y="261.0" font-size="15" fill="#e6edf3" text-anchor="start">it and tells me</text></svg>
```

| Position | Risks | What is written down |
|---|---|---|
| Treat before closing | 1, 2 and 7 | One stock rule. The correction by hand ends with it. The delivery company receives only name, address and telephone |
| Accepted, with an owner and a date | 4, 5 and 6 | A second person and tests for billing by 30 June, with Aurino. A single delivery company until 30 September: Nilo renews for six months and looks for a second one |
| The team settles it, and tells me | 3 and 8 | Bruno limits the queue. Separating stock from sales goes into the plan for the second half of the year |

That is three, three and two. The first row weighs less than it seems: risk 2 disappears with risk 1, and risk 7 is solved by taking away, not by building. The middle row is the only one that needs her signature: accepting a risk on behalf of the chain is not Yara's to do. Who may accept what is in [aula:alcada].

**Who gains.** The customers, whose history no longer sits with a delivery company. Cida, who stops adjusting reservations every morning. Nair, who has a date for no longer being the only one.

**Who loses.** Aurino, who had promised the 14th: the design closes on the 17th. Nilo, who expected to renew the delivery contract with a signature and got a negotiation. And the counter, which used to hold reserved books with no limit and now has two days.

**What nobody foresaw.** In April, the city centre shop received eleven complaints in two weeks. A two-day reservation did not reach people who could only collect on a Saturday. Rute, who coordinates the shops, brought the case, and the rule came to count three working days. Question 6 had given the warning: nobody had asked the shops about weekends.

**The paper that remained.** Six lines, on the same day: what was decided, by whom, for what reason, what was lost, who holds each date and what would reopen it. The last line said "we reopen if complaints about reservations pass five in a week". It was that line, and not somebody's memory, that brought the rule back to the table in April.

## The two new risks run on different clocks
Yara came out of the survey with two pieces of news and time for one. The question in the first pass was which costs more once the design closes. It helps to put the clocks side by side.

| Risk | What it costs now | What changes when the design closes | When it really sends the bill |
|---|---|---|---|
| Two stock rules | Three days of conversation | The rule goes into two systems and the data; changing it becomes a rebuild | On the first day of joint sales |
| Billing with one person | Two afternoons a week | Almost nothing: teaching costs the same | In July |

```svg alt="Two timelines cut by the day the design closes. The stock rule costs 3 days before and becomes a rebuild after. Teaching billing costs the same before and after, until July" legenda="Green is cheap, red is dear. Only the price of the stock rule changes when the design closes; the price of billing changes in July. Fictional case."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M170 34V218" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="170" y="24" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">the design closes</text><text x="16" y="62" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">stock rule</text><rect x="16" y="74" width="148" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="90" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">3 days now</text><rect x="176" y="74" width="208" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="280" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">becomes a rebuild</text><text x="16" y="148" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">billing</text><rect x="16" y="160" width="148" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="90" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">2 afternoons/wk</text><rect x="176" y="160" width="132" height="38" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="242" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">same price</text><path d="M320 134V218" stroke="#fb8b8b" stroke-width="3"/><text x="330" y="184" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">July</text></svg>
```

Closing the design is a door that shuts for the first risk and stays open for the second. That is why starting with the stock rule can be defended, even if Nair's absence looks more serious. Severity says how much it hurts. The clock says when there is no longer a choice.

The reasoning has a well-known abuse, which is to use "it is not urgent" in order never to treat the second. The protection is a date: the first afternoon with Nair goes into the diary on the same day as the decision to leave it for later. Choosing between doors that shut and doors that stay open is the subject of [aula:decisao].

## A one-hour survey, with what each step prevents
The script below fits into an hour with the group, plus two short conversations. The timings are this lesson's suggestion. Anything with a study behind it is cited.

1. **Before: the sheet and the invitations.** Four headings and the table of questions. Each person receives the headings the day before and writes down alone whatever comes to mind. That way nobody starts from the list of whoever speaks first.
2. **Before: the conversation about people, held separately.** The 1993 method is firm on one point: nobody sits in the same group as their own manager. Even in places that thought themselves open, the presence of someone in charge always inhibited the others [@carr1993, p. 19]. The people family asks for that conversation with each person, and not for a question in front of everyone.
3. **Ten minutes per family, beginning with the empty one.** Equal time keeps the technical side from filling the hour.
4. **Under each heading, three questions:** what has nobody decided yet? Who would notice first if it went wrong? What does this family do to the other three?
5. **No solutions in the room.** The 1993 group also observed that people slide into solving, and that whoever leads has to bring the conversation back [@carr1993, p. 19].
6. **Four states at the end, not two colours.** Found; examined with nothing found, with a name and a date; asked with no answer; not examined.
7. **A closing line:** who was not here and was missed?

The second step corrects a detail in Yara's story. She asked "who can fix billing?" with the whole team looking on, and Nair laughed. She might not have. The right question, in front of others, puts a person in the place of the problem.

On the first step, a meta-analysis helps. Jessica Mesmer-Magnus and Leslie DeChurch brought together 72 studies of teams that have to add up what each member knows. Sharing information that **only one person had** went with performance at a correlation of 0.50. Talking a lot and openly, without attending to that, came to 0.32 [@mesmer2009, p. 539]. And there is a paradox: the less people have in common, the less they share [@mesmer2009, p. 535]. The room with most to gain is the one that most needs a script. These are correlations, and many of the studies are from laboratories.

# linhas
## The technical family: what only the builders can see
Bruno's team found three technical risks in a minute. This family is the quickest to fill and, for that reason, the most dangerous: it gives the feeling of a job done.

Odd Petter Slyngstad and colleagues interviewed 16 professionals from Norwegian companies about risks that appeared while finished systems were changing. The second most frequent was technical: poorly grouped functions, which harmed performance. The first was not: it was the lack of conversation with the people concerned, which got in the way of changes asked of the architecture [@slyngstad2008, p. 11]. None of the 16 mentioned formal architecture evaluation as a way of reducing risk [@slyngstad2008, p. 3]. It is a convenience sample, and the interviews lasted about 30 minutes [@slyngstad2008, p. 7].

The weight of architectural decisions also shows in a larger survey. Neil Ernst and colleagues heard from people in three large organisations, with 1,831 participants, and held seven follow-up interviews. Architectural decisions were named as the most important source of technical debt [@ernst2015]. We read this study in its abstract.

Questions that open the family:
- Which two parts have never been released separately? The challenge in the first pass shows the sum, and measuring coupling is in [aula:coesao].
- Which figure for volume, time or outage has nobody written down?
- Which part does everyone avoid touching?
- What exists only because that was how things were done at another time?

## The data family: the mistake lives far from where it hurts
Data risk has a shape of its own. It is born where the data is created and appears where the data is used, sometimes months later, in front of someone else. In the bookshop, Cida follows her rule and is right. The website follows its rule and is right as well. The mistake is in neither program.

Nithya Sambasivan and colleagues interviewed 53 people who build machine learning systems in India, in East and West African countries and in the United States, in areas such as health and conservation. They gave the name **data cascade** to the effect that builds up from a problem at the source. Of those interviewed, 92% had lived through at least one, and 45.3%, two or more in the same project. The cascades were hard to diagnose, slow and, for the most part, avoidable [@sambasivan2021, p. 1-2].

One of the causes had little that was technical about it: in 43.4% of cases, knowledge of the field in which the system would be used was missing [@sambasivan2021, p. 7]. It is Cida's empty chair. The group is from machine learning, in sensitive areas, and was chosen on purpose; the percentages do not hold for systems in general.

Questions that open the family:
- Does the same word count the same thing everywhere?
- Who is first to notice a wrong number, and whom do they tell?
- Which data exists in more than one copy, and who knows how many there are?
- Was this data collected for this? If it is about people, the conversation continues in [aula:lgpd].

The agreement between those who produce and those who use has a tool of its own, in [aula:contrato].

## The people family: what the design asks of those who look after it
This is the family most open to misunderstanding. Old lists help people to go wrong. One of them has a class called "actions of people", with mistakes, fraud, sabotage and lack of skill [@cebula2014, p. 3-4]. Written like that, the person is the origin of the defect.

Here the question faces the other way: **what does this design demand of people, and is that reasonable?** A system that only one person can fix demands that they never fall ill. A shift change with no record demands perfect memory. The risk is in the demand. The table shows the difference in the writing.

| Written about the person | Written about the design |
|---|---|
| "Only Nair knows billing" | "Billing has no tests and no second trained person" |
| "The shop staff get the records wrong" | "The record accepts two rules for reservations" |
| "We lack good people" | "The plan asks for two years' experience in something nobody has taught" |
| "The team resists change" | "Those who will use it have not been heard so far" |

The right-hand column has a practical advantage as well as respect: it points at what can be changed. Measuring and reducing the concentration of knowledge is the next lesson, [aula:pessoachave].

Questions that open the family:
- Which part stops if someone takes a real holiday?
- Which task depends on somebody remembering?
- Of whom does this plan ask more hours than there are?
- Who will operate this, and what did that person say?

## The supplier family: the part of the system that changes without asking
A supplier is a part of the architecture that has another owner. It changes prices, rules, versions and deadlines for reasons of its own. The family is not only about those who are paid: the cloud service belongs here, and so do the open library kept up by volunteers and the public body that publishes a table.

Questions that open the family:
- What happens the day after it stops?
- What access does it have to what is ours?
- When does the contract end, and who here knows that?
- What can be done only its way?

Measuring lock-in is in [aula:lockin], and proving that you can leave is in [aula:saida].

## Three chairs in front of billing that only one person knows
One risk, three posts. The case is Nair's. Yara does the work that the market calls **principal**: she answers for the technical direction of several teams and is the manager of none.

| | Yara, principal | Aurino, manager | Gerusa, director |
|---|---|---|---|
| What they see | Which part of the system only one person understands | Who is tired and who could learn | What the chain loses in a day without billing |
| What they do | Writes what the second person needs to be able to do, and how it is proved | Takes work away from Bruno to free two afternoons a week | Accepts the risk until 30 June, signs and pays for the hours |
| What they ask | "If Nair leaves tomorrow, what can nobody rebuild?" | "Bruno, does this fit in your week? What comes out?" | "What happens on 1 July if it isn't done?" |
| What they do **not** do for the others | Does not choose who will learn | Does not carry the risk in silence to avoid a fuss | Does not tell Bruno to learn it in front of everyone |

The last row is the one most often broken. When Yara chooses the person, Aurino finds out later that the holiday plan has changed. When Aurino accepts the risk alone, Gerusa hears about it in July. When Gerusa points at someone in the room, nobody says no to a director, and Bruno's "yes" is worth nothing.

**In one sentence:** the principal says what has to be true, the manager arranges who and when, the director answers for what stayed at risk in the meantime.

## The chemists learned to ask with words, arrow by arrow
Four headings leave a practical doubt: inside "data", where do you begin? Chemical engineering faced this long before our field did. The HAZOP method walks through the drawing of a plant and, at each point, combines what ought to happen with a **guide word**. Each combination forces the team to imagine a deviation [@rushton1994, p. 342].

The technique can be borrowed. Choose one arrow in the design and read the words aloud. In the bookshop, the arrow is "a sale on the website reduces the shop's stock". The words and the table are this lesson's adaptation.

| Word | Deviation | Family that answers |
|---|---|---|
| Not | The sale happens, and the stock does not go down | Technical |
| More | It goes down twice, because the message was repeated | Technical |
| Less | It goes down by one, and the person bought three | Data |
| Before | It goes down on reservation, and the person gives up | Data |
| After | It goes down at night, and the book has already left the shop | People |
| Other | The wrong book goes down, another edition | Data |
| Who | Only one person knows how to undo it | People |
| If it changes | Delivery starts to demand a different code | Supplier |

The last two rows were added because a bookshop's system depends on people and contracts in a way that a pipe does not.

The limits come from the chemists as well. Alan Rushton and colleagues asked ten offshore oil companies how they used HAZOP and found quite different practices under the same name. They warn that the promise of covering everything depends heavily on the skill of the leader and the team in interpreting the words. And that repetition, which gives a second chance to find the same problem, also brings tedium and falling interest [@rushton1994, p. 341-342]. So the suggestion is to use the words on **two or three arrows**, the ones that carry money, personal data or a promise to someone. On all of them, the room gives up before the end.

## Where research put the weight, and what it did not count
Júlio Menezes, in a thesis at the Federal University of Pernambuco, brought together 41 studies on risk factors in software projects and fitted them into the 1993 classes. There were 1,414 mentions, reduced to 148 different factors [@menezes2019, p. 61-63].

| 1993 class | Mentions | Share of the total |
|---|---|---|
| Programme constraints | 515 | 36% |
| Product engineering | 483 | 34% |
| Development environment | 416 | 29% |

The most cited factor of all was about people: a team without the necessary skills, with 55 mentions. The whole of the contracts element came to 23, less than 2% of the total [@menezes2019, p. 62-63]. The percentages in the last column are this lesson's sum.

Two readings of that 23 are possible. Contracts cause few problems, or the people who answered the surveys did not look after contracts. The number alone does not decide. It is the same doubt as the zero on the dashboard, now in a whole review of the literature. And remember that the 1993 ruler has no drawer for data: if data appeared, it was counted somewhere else.

Counting mentions does not measure harm either. A factor everybody cites may be the most common and the least serious. Ordering by severity is another conversation, the one in [aula:matrizrisco].

## The worst cases live between two families
Four families make six pairs. They are worth going through aloud after the list, because a risk that looks acceptable in one family changes size when it touches another.

| Pair | Crossing question | In the bookshop |
|---|---|---|
| Technical and data | Which technical failure corrupts data without a sound? | The queue with no limit loses an order, and the stock is wrong |
| Technical and people | Which repair can only one person do? | Billing with no tests, and one person who understands it |
| Technical and supplier | What stops along with it? | Delivery off the air blocks the sale |
| Data and people | Who corrects by hand, every day, without anyone knowing? | Cida adjusts the reservations before opening |
| Data and supplier | Which of our data do they hold? | Customers' addresses at the delivery company |
| People and supplier | Who here knows how to talk to them? | Nilo, and the contract ends in March |

The idea that risks set one another off appears even in the lists that keep them apart [@cebula2014, p. 2]. The table is this lesson's. If the hour runs out before you reach it, it is better to cut a question from each family than to cut the pairs.

One school goes further and abandons the list of parts. STPA analysis starts from what the system must **prevent** and looks, in each command and each response, for how control can fail. Asim Abdulkhaleq and Stefan Wagner compared it with two older analyses, using 21 students in Stuttgart, divided into three groups. Median coverage of the safety requirements was 70% with STPA, 60% with FMEA, which goes part by part, and 30% with the fault tree. STPA also took longer: 116 minutes on average, against 94 and 88 [@abdulkhaleq2015, p. 8-9].

They were students, with three small exercises, and what was measured was physical safety in embedded software. The study says nothing about four families. It gives a reason to distrust any method that looks only at parts: **how you search changes what you find**, and the one that finds more charges more time.

# quebre
## A national library fell through all four families at once
On the morning of 28 October 2023, a Saturday, a member of the technology team at the British Library could not get into the network. A criminal gang had copied some 600 gigabytes of files, with data on staff and readers, encrypted systems and destroyed servers [@bl2024, p. 2, 4]. In March 2024 the library published an 18-page report on what had happened. It is rare for an institution to tell so much, and that is why the case is useful here.

Read the four families inside it.

**Technical.** The old shape of the network let the intruders reach further than they would in a present-day design. Several systems could not be brought back, because the maker no longer supported them or because they would not run on modern servers [@bl2024, p. 14]. The report calls the dependence on old systems the main cause of the slow recovery.

**Data.** The older programs passed information to one another by manual processes. That multiplied the copies of customer and staff data on the network [@bl2024, p. 3, 14]. Nobody decided "we shall keep many copies of passports". It was the effect of a missing connection.

**Suppliers.** The first unauthorised access was seen on a server installed in 2020 for outside partners and for the library's own technology administrators. The report says the exact point of entry cannot be proved, and considers it likely that a privileged person's password was used. An internal group had already pointed out, in late 2022, the risk of so many third parties with access, and the review was planned for 2024 [@bl2024, p. 6].

**People.** The technology department was overstretched before the attack and short of staff, a gap it was starting to close [@bl2024, p. 16]. The growing use of third parties came, in part, from that shortage [@bl2024, p. 6].

```svg alt="Four boxes linked in a circuit: overstretched people lead to more outsiders; outsiders come in through a server with no second factor; the old network lets them go far; the manual copies increase what can be taken" legenda="How a risk in each family pushed the next. Start from People, top left. The sequence is this lesson's reading of the library's own report (2024)."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><rect x="12" y="14" width="152" height="88" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="88" y="42" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">People</text><text x="88" y="66" font-size="15" fill="#e6edf3" text-anchor="middle">a team with</text><text x="88" y="86" font-size="15" fill="#e6edf3" text-anchor="middle">staff shortages</text><rect x="236" y="14" width="152" height="88" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="312" y="42" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">Suppliers</text><text x="312" y="66" font-size="15" fill="#e6edf3" text-anchor="middle">more outsiders</text><text x="312" y="86" font-size="15" fill="#e6edf3" text-anchor="middle">with access</text><rect x="236" y="146" width="152" height="88" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="312" y="174" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">Technical</text><text x="312" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">no 2nd factor,</text><text x="312" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">old network</text><rect x="12" y="146" width="152" height="88" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="88" y="174" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">Data</text><text x="88" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">many copies</text><text x="88" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">made by hand</text><path d="M166 58H224" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M234 58l-11 -6v12z" fill="#94a3b8"/><path d="M312 104V134" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M312 144l-6 -11h12z" fill="#94a3b8"/><path d="M234 190H176" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M166 190l11 -6v12z" fill="#94a3b8"/><path d="M88 236V258" stroke="#94a3b8" stroke-width="3" fill="none"/><path d="M88 268l-6 -11h12z" fill="#94a3b8"/><rect x="12" y="270" width="152" height="40" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="88" y="296" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">600 GB taken</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M166 58H234M312 104V144M234 190H166M88 236V268"/></circle></svg>
```

Now put the boxes in order. Too few people leads to more third parties. More third parties need remote access. The access had no second authentication factor. The old network let the intruders go far. The manual copies increased what there was to take. **No family, on its own, tells the story.** That sequence is this lesson's reading: the report presents the factors and does not chain them together like this.

## The risk was written down, and small
The most instructive detail is the second factor. In 2020 the library adopted it for cloud services and left out access to its own servers, for reasons of practicality, cost and impact on other programmes. The gap was recorded as a risk at the time. The report admits that the possible consequences were perhaps underestimated [@bl2024, p. 6].

A survey with four families would have found that risk. It **was** found. What was missing was seeing it beside the other three. The library itself comes close to this in lesson 7: risks above the limit were escalated as they should be, but the whole made by many small risks, added together, was poorly seen [@bl2024, p. 17-18].

A rule for Yara's bookshop follows. When a risk is accepted because it is small, write down which facts in the other three families that conclusion depends on. "Acceptable **as long as** only the internal team uses this server" is an acceptance that announces when it expires. Who may sign that sentence is the subject of [aula:alcada].

::: limite What this account does not prove
The library is writing about itself, with a board and regulators among its readers. The text says "likely" where it has no proof, and that counts in its favour. Even so, it is one case, told after the end. The reader already knows which risks mattered. In 2022, the same four sat among dozens of others.
:::

## In Brasília, the auditors found three families in one platform
In April 2026, Brazil's Federal Court of Accounts, the TCU, published the result of its monitoring of Gestão Presente, a Ministry of Education system that gathers data on school pupils across the country. The court's official news item lists weaknesses of different kinds [@tcu2026].

- **Data.** Validation of the register was inadequate, and pupils who do not exist could enter the database. Changes arrived by spreadsheet, with no record that would allow anyone to trace who had changed what.
- **Supplier.** The system used services native to a single cloud, without a proper assessment of alternatives and total cost.
- **Governance of the data between the federal government, states and municipalities.** A formal model was missing, which could lead each to act on its own.

The court recommended automatic validation rules, cross-checks with other databases and a portability plan that starts with the most dependent parts [@tcu2026].

Look at the third item. It does not sit well in any of the four families. It is about **who decides** when there are thousands of school networks and none is in charge of another. The bookshop's list would have no heading for that, and anyone taking the four families to Brasília would need to create a fifth. We read the court's news item, not the full ruling; the ministry's reply does not appear in it.

## The list that saves lives in eight hospitals and not in a hundred and one
Those who defend lists tend to cite surgery. In 2009, a study in eight hospitals in eight cities, from Seattle to Ifakara, measured results before and after a 19-item checklist. Deaths fell from 1.5% to 0.8%, and complications from 11% to 7% [@haynes2009].

In 2014 came the second chapter. The Canadian province of Ontario made the checklist a policy for all its hospitals. A team compared three months before with three months after in 101 of them, with more than 200,000 procedures. Deaths went from 0.71% to 0.65%, with an odds ratio of 0.91 and a 95% interval from 0.80 to 1.03. The difference was not significant, and neither was the one for complications [@urbach2014].

The two hasty readings are both wrong. "Lists do not work" ignores that Ontario's interval allows for a reduction of up to 20%. "Lists work" ignores that the first study chose its hospitals, trained teams and followed them closely. Both compared before with after, and other things change along the way.

What can be carried over to architecture, by analogy and with care, is the difference between **having the list** and **stopping to talk with it in your hand**. A survey that has become a form, filled in by one person on the eve of approval, has all four headings and none of the phone calls. We know both studies through their abstracts.

## Two competent teams, two different lists
There is a cruel test for any method of finding hazards: give the same system to two teams and compare. The British Ministry of Defence was able to do it by circumstance, because it paid two suppliers to analyse the same equipment, under the same standard and with similar effort.

Halfway through, one team had 45 hazards and the other 33. Only 22 were on both lists, out of a total of 56. One had missed excessive vibration. The other, inadequate ventilation [@caseley2006, p. 2-4]. At the end, with mature lists, they had 40 and 41, with 35 in common [@caseley2006, p. 4]. Even for the hazards both had found, the severity given was the same in 65.7% of cases [@caseley2006, p. 5].

It is one case, with human judgement in deciding whether two texts said the same thing. Even alone, it knocks down an illusion: that a well-made list is **the** list. Two independent lists say more than one, and what is left over on each side helps to estimate what nobody saw. The sum is in [aula:registrorisco].

Different roles help to produce that difference on purpose. Victor Basili and colleagues asked professionals connected with NASA to read requirements as if they were someone else: a designer, a tester, a user. In the second run of the experiment, teams made up of the three roles covered the defects better than teams reading in their usual way [@basili1996, p. 33]. There are two warnings. The teams were simulated, by adding up on paper what each person found alone. And on the organisation's own documents the roles found almost the same things, because it was tempting to go back to old habits [@basili1996, p. 33-34].

In other words: giving Bruno the hat of "the stock person" helps a little. Calling Cida helps more. The second sentence is this lesson's inference; the experiment measured only hats.

## The machine that is never lost for an answer
It is tempting to hand the design to an AI assistant and ask for the list of the four families. Rafael Capilla and colleagues, from Spain and Argentina, have begun to measure this. Across seven groups of students, a commercial assistant flagged risks in the same scenarios the students had analysed and in others they had let through [@capilla2025, p. 5]. By our own count of the published table, that makes 58 scenarios with a risk against 47. In one of the groups, it also left out two that the students had marked.

A later study included experienced architects and found the machine's output better, in most cases, than the students', for far less effort. The authors issue the warning themselves: the assistant gives information in abundance and does not yet judge what matters as an experienced person does [@capilla2026, p. 1, 9]. These are small classes, a single product, course exercises.

For the survey, the machine's place becomes clear when you go back to the $s$ in the formula. It knows what tends to go wrong in bookshops. It does not know that in **this one** a reserved book counts as sold. Use it to generate questions before the meeting. Do not count it as present, and never let its text paint a family green.

## Before trusting the machine's list, spoil the drawing
The author works with AI assistants all day long, and her practice for a survey has four steps. The result arrives before the meeting, and never in place of it.

1. **The machine asks, and does not answer.** It receives the drawing without names of people or customers and returns twenty questions, five per family. Asking for risks brings ready-made phrases. Asking for questions brings work for the room.
2. **A blind second opinion.** Another session receives only the problem, without the team's drawing, and says what it would ask. What appears on both lists goes on the sheet. What appears on one alone is a conversation for Yara. Two similar models also go wrong together, so agreement is not proof.
3. **The spoiled copy test.** Yara makes a copy of the drawing and deletes the delivery company. She asks for the list again. If the machine does not notice that the book leaves the shop and reaches a home with nobody in between, its list about the correct drawing guarantees nothing either.
4. **The mark of origin.** Every line leaves with "suggested by the machine" until a person confirms it, with a name and a date. Only then does it become a risk. The machine never paints a family green.

```svg alt="On the left, the drawing with shop, delivery and home. On the right, the copy without delivery, which goes to the machine. If it sees the hole, its list is worth reading; if not, the list proves nothing" legenda="Only the spoiled copy goes to the machine. The answer about it says how far to trust the list made from the correct drawing. Seeing the hole still does not prove that the list is complete."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect x="0" y="0" width="400" height="328" rx="0" fill="#0f1419" stroke="none" stroke-width="2"/><rect x="10" y="40" width="184" height="96" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="102" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">correct drawing</text><g transform="translate(24 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><g transform="translate(150 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="40" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">shop</text><text x="166" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">home</text><path d="M60 78H76" fill="none" stroke="#94a3b8" stroke-width="3"/><g transform="translate(87 62) scale(1.3)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="102" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">delivery</text><path d="M126 78H144" fill="none" stroke="#94a3b8" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M58 98H146"/></circle><rect x="206" y="40" width="184" height="96" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="298" y="28" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">spoiled copy</text><g transform="translate(220 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><g transform="translate(346 62) scale(1.3)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="236" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">shop</text><text x="362" y="118" font-size="15" fill="#e6edf3" text-anchor="middle">home</text><rect x="276" y="56" width="44" height="44" rx="8" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><text x="298" y="86" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><path d="M298 138V160" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M298 171l-6 -11h12z" fill="#94a3b8"/><rect x="92" y="172" width="296" height="44" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(104 182) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="138" y="200" font-size="15" fill="#e6edf3" text-anchor="start">“what would you ask?”</text><path d="M170 218V240" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M170 251l-6 -11h12z" fill="#94a3b8"/><path d="M320 218V240" fill="none" stroke="#94a3b8" stroke-width="3"/><path d="M320 251l-6 -11h12z" fill="#94a3b8"/><rect x="76" y="252" width="152" height="64" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="152" y="279" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">saw the hole</text><text x="152" y="301" font-size="15" fill="#e6edf3" text-anchor="middle">read its list</text><rect x="238" y="252" width="152" height="64" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="314" y="279" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">did not see it</text><text x="314" y="301" font-size="15" fill="#e6edf3" text-anchor="middle">it proves nothing</text></svg>
```

The third step teaches the most, and it costs five minutes. It repeats, with the machine, the experiment of the pruned tree: whoever receives an incomplete drawing tends to think it is complete. A fluent answer about a sheet with a hole in it shows how much trust it deserves.

| The machine | The person |
|---|---|
| Drafts questions and groups the repeated ones | Chooses the eight that fit in an hour |
| Compares the drawing with the contract, sentence by sentence | Reads in the contract the two sentences that carry weight |
| Points out an arrow without an owner and a box without a name | Rings Cida |
| Writes the first version of the paper | Decides the position of each risk and signs |

**When not to use it.** If the drawing may not leave the house and there is no approved tool for it, work by hand. And never paste the conversation about Nair: matters about a person do not go into a tool. The rules a director signs for this are in [aula:semanadiretoria].

## A survey done once goes out of date without a warning
The 1993 method already recommended repeating the identification, because yesterday's risk may be today's problem and new risks appear [@carr1993, p. 21]. Repeating it every week, however, is tiring and teaches people to answer "nothing has changed". One way out is to tie each family to the event that makes it old.

| Family | Redo it when | Sign that arrives earlier |
|---|---|---|
| Technical | A new part comes in, or the volume doubles | Two parts that have begun to be released together |
| Data | Someone starts using the data for something else | A side spreadsheet that "only adjusts" |
| People | Someone joins, leaves, changes role or returns from leave | A holiday postponed for the second time |
| Supplier | The contract, the owner or the price changes | Support answering more and more slowly |

The library shows what happens without this. The remote access server was born in 2020 for one use, and the pandemic greatly widened that use [@bl2024, p. 6]. The question asked at installation stayed answered. The world around it changed. The table is this lesson's proposal, and none of the signs proves a problem: each is worth a phone call.

## Whom the drawer erases
Geoffrey Bowker and Susan Leigh Star studied how categories work in hospitals, governments and laboratories. One of their claims sums up the subject: every category values one point of view and silences another. They add that this is not bad in itself, that it is inescapable, and that for that very reason it is a moral choice [@bowker1999, introduction].

Apply it to the four families. People who buy from the bookshop are in none of them. "A customer with low vision cannot use the new app" is an architecture risk, and the team would remember it only if someone were in the room to say so. People who work for the supplier are not there either: "if it stops" speaks of our loss, not of those who drive the lorries.

There is also the power of whoever writes. A risk noted as "resistance from the shop" leads to training the shop. The same fact noted as "the design doubled the work at the counter" leads to changing the design. Both sentences fit in the people family. The second appears only if someone from the counter is holding the pen.

Three precautions, proposed by this lesson:

- Add a question outside the families: **who will live with the result and has not been heard?**
- Read each line to the person it speaks about, before sending it upwards.
- Whoever brought the bad news leaves with their name attached to the discovery, and never to the problem.

## When the survey does more harm than good
- **The design is already closed and signed.** Looking for risk with no power to change anything produces fear and paper. Change the question: what can still be altered?
- **The list will be used to assess the team.** From the second time on, nobody finds anything.
- **The system is small and quick to rebuild.** Ten minutes with four headings will do. The cost of being wrong is lower than the cost of the meeting.
- **The danger is physical or regulated.** Medicines, aircraft, dams and patient records have methods and responsible people required by standards. The four families may help the conversation and do not replace them.
- **There is a fire burning.** Put it out first.

# agora
## Exercises, from the drawer to the case

::: exercicio 1. Which family?
Classify each and say who would answer: (a) the sales report and the till report never match; (b) the open library that generates the payment slips has one volunteer maintainer; (c) the database password is in a notebook on the desk of someone on leave; (d) two services write to the same table.
:::

::: solucao
(a) Data; answered by whoever closes the till and whoever built the report, together. (b) Supplier, even with no contract or payment: someone outside decides the future of that part. (c) People and technical at once. The people family asks who else can open it; the technical family asks why the password lives in a notebook. (d) Technical, with an effect on data: if the two writes disagree, which one counts?

If you hesitated over (c) and (d), you were right to. Two families leading to the same risk is a sign that the list searches well.
:::

::: exercicio 2. Omission or commission?
Say which type each risk is and which question would find it: (a) we chose to store everything on a single server; (b) nobody knows how many people will use the app at Christmas; (c) the contract allows unlimited price rises, and we signed it like that; (d) we have not agreed who deletes the data of people who ask to leave.
:::

::: solucao
(a) Commission: "what happens if it stops?". (b) Omission: "which number has nobody written down?". (c) Commission, if someone read it and accepted; omission, if nobody read it. Ask before classifying. (d) Omission: "which decision does everyone think somebody else made?".

Count them: two certain omissions in four, and one that depends. A review of the design would find (a). The other three appear only with questions from outside.
:::

::: exercicio 3. What is the silence worth?
Before the conversation, you give a 30% chance of a serious risk with the supplier. Work out the chance after silence (i) from the people who write the programs, with $s = 0.1$; (ii) from whoever looks after the contracts, with $s = 0.8$. Which of the two answers may go on the dashboard as "examined"?
:::

::: solucao
(i) $0.3 \times 0.9 / (1 - 0.03) = 0.27/0.97 \approx 0.28$. (ii) $0.3 \times 0.2/(1 - 0.24) = 0.06/0.76 \approx 0.08$.

The first has hardly moved: it stays grey. The second may go, with the name of whoever answered and the date. Mind what the number hides: $s$ was a guess. The value lies in making someone write down why they think that person would find the problem.
:::

::: exercicio 4. Eight books in fifty
Yara checked 50 books and 8 had different quantities. (i) What range is reasonable for the whole stock? (ii) If none had differed, could she write "no risk"?
:::

::: solucao
(i) The proportion in the sample is 16%. A 95% interval by Wilson's method runs from 8% to 29%, if the books were drawn at random. If she took the 50 from the nearest shelf, no sum can rescue it.

(ii) No. With zero in 50, the practical rule of three applies: the 95% upper limit is close to $3/n$, or 6% [@eypasch1995]. Zero found in 50 is compatible with one wrong book in every 17. The honest sentence is "we checked 50, with no difference; there may be up to 6%". If that is little enough for the decision, she writes green. If not, she checks more.
:::

::: exercicio 5. The guests
There are six unanswered questions, A to F. Four people can be called: Ana answers A, B, C and D; Beto answers A, B and E; Caio answers C, D and F; Dora answers E and F. You have two invitations. (i) What does the greedy method choose? (ii) Is there a better pair? (iii) And if E is the question that decides the project?
:::

::: solucao
(i) Ana first, with four. After her, Beto adds E, Caio adds F, and Dora adds E and F. The greedy method calls Dora and covers all six. (ii) Beto and Caio also cover all six. Here the greedy method got it right. (iii) Counting questions treats them all as equal. If E decides, secure E with whoever knows it best, and perhaps with two people, since a single answer can fail too. The model helps you not to forget. The weight is yours.
:::

::: exercicio 6. Rewrite without blaming
Turn each into a risk of the design: (a) "Tadeu documents nothing"; (b) "the rural shops do not follow the process"; (c) "the supplier is bad".
:::

::: solucao
(a) "The delivery rules exist only in the code and in one person's memory; nobody has set aside hours to pass them on." (b) "The process assumes a stable internet connection; three shops lose theirs and write on paper." (c) "There is no agreed figure for availability and no planned way out, and we were off the air twice this quarter."

The facts in (b) and (c) are made up for the exercise. At work, you would have to ask. That is the gain: the new sentence forces you to find the cause, and the old one lets you off.
:::

::: exercicio 7. The pairs
A health centre is going to change its appointment system. Risks found: the new system runs on a single server (technical); 12% of phone numbers are out of date (data); reception is one person short (people); the maker's support answers in two days (supplier). Go through the six pairs and say which crossing worries you most.
:::

::: solucao
Technical and supplier: if the server goes down, the wait is up to two days. Technical and people: on those days, reception books on paper with fewer hands. Data and people: correcting phone numbers falls to reception, which is already stretched. Technical and data: whatever was written on paper has to be entered later, with a chance of error. Data and supplier: who imports the phone numbers, and by what rule? People and supplier: who talks to support, in the middle of the queue?

The trio of technical, supplier and people is the worst: two days on paper with a reduced team. Each piece looked bearable. The cheapest way out may be a daily printed copy of the appointments, before anyone discusses a second server. Another answer is good if it shows the chain.
:::

::: exercicio 8. One arrow, five words
A choir keeps its attendance in an app, which every Friday sends the theatre the number of chairs. Read the arrow "the app reports the chairs" with the words not, more, before, after and who. Write one deviation for each and choose which you would treat first.
:::

::: solucao
Not: the message fails, and the theatre sets out last week's number. More: anyone who confirmed twice counts as two people. Before: the number goes out on Friday morning, and half of them confirm in the afternoon. After: it arrives when the theatre staff have already gone home. Who: only one person receives the message, and they are on holiday.

"Before" is the best candidate, because it happens **every** week without anything breaking, and nobody would call it a failure. It is treated by changing the time of sending, for free. "Not" is more frightening and rarer. Those who chose "who" have a point too, if they confirm that there is no second person. What the answer needs is the reason for the order.
:::

## A qualifying case: the cooperative and the harvest app
::: exercicio 9. The case
A fictional cooperative of 640 farming families is about to launch an app that records the harvest and works out the payment. The design closes in 15 days. The board received two documents.

**From the technology team:** 14 technical risks, 2 supplier risks, none for data, none for people. All with owners. Overall rating: green.

**From Júlia, an agricultural adviser who visits the families:** a one-page letter. It says that a "sack" means 60 kilos to some and 50 to others; that in 9 of the 12 communities she visits there is no mobile signal in the fields; that the person who weighs the harvest is often a daughter or a grandson, who is not registered; and that the last app was abandoned within two months.

Further facts. The technology team has three people and is in a town 200 kilometres away. The company that calculates the payment belongs to a director's brother-in-law, and everybody knows. The budget allows 40 hours of work before closing. The board wants one page: can we close the design?

Write the answer. Deal with: (1) what the green means; (2) what Júlia's letter proves and what it does not; (3) the risk nobody wrote down; (4) how to spend the 40 hours; (5) what you recommend, and what would change the recommendation.
:::

::: solucao A defensible answer, with comments
**(1) The green.** It shows that the team examined thoroughly what it knows. On data and people its $s$ is close to zero, so the silence says nothing. The overall rating mixed "examined" with "not examined". I should separate the four states and say so without belittling the work: 14 technical risks with owners are a good piece of work.

**(2) The letter.** It proves that two measures of a sack exist and that there are places with no signal. It does not prove how many families use each measure, nor that the 12 communities represent the others. Júlia chose or was chosen for those visits. The abandonment of the earlier app is a fact with many possible causes. Even so, the first statement already settles something: the payment multiplies sacks by price, and 50 against 60 kilos is a difference of 17% in weight.

**(3) What nobody wrote down.** The calculation company and the family tie to the director. It belongs to the supplier family, and the team left it out, probably from fear. I accuse nobody: there is no proof of wrongdoing. I write the risk from the design: "the payment is calculated by a single company, with no independent check, and there is a family relationship with the board; it needs a declaration and someone from outside to check it". I raise it with the chair, in private, before the meeting. If there is a legal doubt, I call a qualified person.

**(4) The 40 hours.** Eight for Júlia and one person from technology to ring 60 families drawn at random from the whole list, with three questions: measure of the sack, signal in the fields, who does the recording. Twelve for a single rule of measure, in kilos, with two people from the cooperative and two farmers. Twelve to test recording without a signal in two communities. Four to check by hand ten payments made by the calculation company. Four in reserve. Technical risk number 9 waits.

**(5) Recommendation.** Close the design on three conditions: measurement in kilos, recording that works without a signal, and more than one authorised person per family. The likely price is putting the launch back by a few weeks, and I say so in the first line. I change my mind if the draw shows that almost everyone uses 60 kilos and has a signal: then the conditions become improvements, not a bar.

**Marking criteria.** Excellent: separates the four states, handles the family tie with care and in writing, works out some consequence in money or weight, uses the hours to learn as well as to build, and says what would change the conclusion. Good: brings Júlia into the design and corrects the green. Insufficient: accepts the green because "there are 14 risks with owners"; or accepts the letter as complete proof because it is moving; or accuses the director. Answers that recommend stopping everything can also be defended, if they show that the cost of the delay is affordable.
:::

## A sheet to take in on Monday
| Field | Example filled in, fictional case |
|---|---|
| Design and deadline | Shop and website together; closes on 14 March |
| Family | Data |
| State | Asked with no answer (the others: found; examined with nothing found; not examined) |
| Who answered, and on what day | Cida, stock at the city centre shop, 3 March |
| Question that opened it | "Does a reserved book count as sold?" |
| What nobody has decided | Which of the two rules stands when the shop and the website disagree |
| Which family it touches | People: Cida corrects the reservations by hand, every day |
| Who else needs to be heard | A small shop; the city centre one may be an exception |
| Next step, with owner and date | Bruno and Cida check 50 titles drawn at random by 7 March |

The field most often forgotten is "which family it touches". The most valuable is "what nobody has decided".

## The decision sheet, filled in and blank
The earlier sheet serves those who search. This one serves those who decide. One line per risk, and no line without a position.

| Field | Filled in, made-up case |
|---|---|
| Risk, in a sentence that blames nobody | Billing has no tests and no second person trained |
| Family, and who confirmed it | People and technical. Nair and Bruno, 6 March |
| Where it bites, and who feels it first | Selling. Whoever is paying |
| What changes if nothing is done, and when | In July, a fault in billing waits for Nair to come back |
| Position | Accepted, with a date |
| Owner and date | Aurino, 30 June |
| How we shall know it is over | Bruno repairs a rehearsed fault without ringing Nair |
| What is lost by this choice | Two of Bruno's afternoons each week |
| What was not looked at | Payments taken by telephone |
| Who signs | Gerusa, 10 March |

And the same one, to copy:

| Field | Write |
|---|---|
| Risk, in a sentence that blames nobody | |
| Family, and who confirmed it | |
| Where it bites, and who feels it first | |
| What changes if nothing is done, and when | |
| Position: treat now, accepted with a date, the team settles it, belongs to another table | |
| Owner and date | |
| How we shall know it is over | |
| What is lost by this choice | |
| What was not looked at | |
| Who signs | |

The fourth position, "belongs to another table", did not come up at the bookshop. It is for the risk that holds for the whole company, such as the choice of a single cloud supplier. Deciding that inside one project feels nimble, and it takes away the voice of people who are not in the room.

::: exercicio 10. One position for each line
A chain of public swimming pools is going to put enrolment for lessons into an app. The drawing brings five risks: (a) the waiting list is kept in two places; (b) the children's health form would go along to the company that sends the messages; (c) only one person knows how to undo a wrong enrolment, and that person goes on leave in four months; (d) the enrolment button is small on an old telephone; (e) the city council is discussing a change of cloud supplier for every department. The door closes in ten days. Say where each one bites and what position you would give as director.
:::

::: solucao
(b) bites far from the pool, in a family's home, and cannot be undone: treat it now. The shortest route is not to send it. (a) bites at the office, on enrolment day: treat it now, because the rule goes into two systems when the design closes. (c) bites when someone asks to leave: accepted, with an owner and a date before the fourth month. (d) bites on the telephone of whoever has least money: the team settles it and tells you, and you ask who tested it on an old device. (e) belongs to another table: note what would change in the project if the switch comes, and carry on.

**Marking, from 0 to 5.** Treats (b) before everything and proposes not sending the data (1). Uses the ten-day door to separate (a) from (c) (1). Gives (c) an owner and a date (1). Returns (d) to the team without ignoring who suffers from it (1). Does not decide (e) alone (1). Anyone who marked all five "treat now" has decided nothing: they handed the list back.
:::

## The following week, in minutes
A script for anyone who receives a design to approve. The times are this lesson's suggestion, and they add up to 150 minutes.

| Day | What | Minutes |
|---|---|---|
| Monday | Ask for the sheet and the map by stretches, two days ahead | 10 |
| Tuesday | Read with a pencil: mark what exists and what is a promise | 25 |
| Wednesday | Ring one person who will use it and was not invited | 20 |
| Thursday | The meeting: the seven questions, one position per risk | 60 |
| Thursday, within the hour | The six-line paper, sent to those who were there and those who were missing | 20 |
| Friday | Put the date of each accepted risk in the diary, with who answers for it | 15 |

Wednesday's call is the first to be cut in a full week. If you have to cut something, halve Tuesday's reading and keep the call: the drawing will be on the table on Thursday, and that person will not.

## A research project that fits into a semester
**Question.** Does reading four families aloud make a team find risks it would not have found, or does it only produce more lines?

**Method.** Twelve teams of three to five people, with the same training, and the same fictional two-page design. A group of teachers and professionals plants eight risks in it, two per family, half of them omissions. The teams are allotted at random to three conditions: open conversation; four families; four families plus a card with what "the stock person" knows. Thirty minutes for all.

**Measure.** How many of the eight appear, how many of each type and how many false lines come up. Two people who do not know the condition do the counting, separately.

**Threats.** Twelve teams give little statistical power; treat the result as an estimate for a larger study. The planted risks may favour the four families, since whoever plants them is thinking of the families: ask someone else to do the planting. Students have no fear of a manager, and the silence of real work does not appear.

**What would be a surprise.** If the third condition clearly beats the second, and the second ties with the first, the effect lies in the information of the person who is missing, and not in the list. That would be a good reason to swap forms for invitations.

# lembrar
## What is firm, what is reasonable and what has yet to be measured
- **Firm, within the model:** silence from people who could not see changes nobody's opinion. It follows from a sum.
- **Measured, with limited samples:** omissions outnumber commissions in two collections of evaluations; people reading a pruned list do not notice what is missing; similar teams make different lists.
- **Reasonable, by analogy:** different roles find different things; talking with the list in hand is worth more than filling it in.
- **This lesson's inference:** four families, with one equal heading each, are a good split to start with; the worst lives in the pairs.
- **Not measured, as far as we searched:** whether surveys like this reduce failures in real systems. We did not find, in this search, a study comparing these four families with another split.

## The underlying debate: a short list or a full method?
**For the full method.** Nobody designs trains by improvising. Methods with steps and records find more, can be audited and do not depend on there being a Yara on the team.

**For the short list.** An expensive method is used only by those who can pay, and most designs receive no evaluation at all. The 16 people interviewed in Norway solved problems as they came up. Between an hour and nothing, the fair comparison is with nothing.

**Where each side is right.** If the mistake hurts someone or cannot be undone, use the full one. If the design can be corrected in weeks, start with the list and step up when it finds something big. That was the decision in the first pass, with its condition in writing.

## One step up: what the leadership itself put on the list
The quick reading of the 10th is that Gerusa asked good questions. Whoever chairs the chain's board would ask another: why was the purchase history going to the delivery company? Because the deadline was the 14th and sending everything was quicker. Who set the 14th? She did.

Architecture risks are also born from a calendar. A director who asks about the date at every meeting and about the risk once a year has already told the team which of the two matters. Before asking "what did you not look at?", it is worth completing the sentence: "and what did my hurry stop you from looking at?".

## Three open questions
::: aberto How do you know that a list of families is complete?
Bass and colleagues compared their categories with Boeing's and with a list of causes of failure, and took some comfort from the likeness [@bass2006, p. 9-10]. Likeness between lists of the same period does not prove that nothing is missing. **Question:** which real risks, after the fact, did not fit in the list used before? **Method:** take public incident reports and try to classify them in three different splits, with two people working separately. **Data:** reports such as the British Library's. **Threat:** only what went very wrong becomes a public report.
:::

::: aberto Do AI assistants widen or narrow what people look for?
The available studies count how many risks the machine finds. The authors leave for later the question of how serious and how accurate they are [@capilla2025, p. 7-8]. **Question:** do teams that read the machine's list **before** thinking find more risks of their own, or fewer? **Method:** draw lots for the order, machine before or after. **Threat:** the pruned tree experiment suggests that the machine's list may become the new incomplete diagram, and whatever it leaves out disappears.
:::

::: aberto What makes someone tell the risk they know?
Beliefs about speaking to those in charge help to explain silence [@detert2011], and the 1993 method responds with groups that have no manager in them. **Question:** does the separate conversation reveal risks that change the design, or only grievances? **Method:** compare the two forms in the same organisation, with unnamed lines and a panel judging which would change the decision. **Ethical threat:** nobody may be harmed by what they told, and the researcher answers for that.
:::

## What would make this lesson change its advice
- A study with real systems showing that teams with a list of families let as much through as the others.
- Evidence that equal time per family steals attention from the one that matters most in that sector.
- A cheap way of measuring $s$, the chance that the question finds what exists. With it, the dashboard would stop having colours and start having numbers.

## For Monday
1. Take your team's latest risk list and write beside each line who brought it. Whose work does not appear?
2. Turn every green with no name and no date into grey.
3. Choose one person nobody invited and ask a single question: "what in this plan is going to make work for you?".
4. Read the six pairs aloud. It takes less than ten minutes.
5. Write down one decision that everyone thinks somebody else made. There usually is one.
