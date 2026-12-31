# ideia
## "They do the same thing" hides four questions
The first pass crossed applications with capabilities and found three names on one line. The temptation is to conclude that two are spare. The word that gets in the way is "same".

Two applications can do the same thing in four senses, and the four do not travel together.

| Question | The same when | At Alameda |
|---|---|---|
| Same **function**? | They deliver the same result to the business | Portal and branch take requests |
| Same **data**? | They create or keep records of the same fact | Customer register and core both hold the person's phone number |
| Same **audience**? | Whoever uses one could use the other | People who go to the branch often do not use the portal |
| Same **fate**? | What brings one down brings down the other | Both doors stop when checks stops |

The first question is the only one the matrix in the first pass answers. The other three decide whether the repetition is waste, protection or a misunderstanding.

::: definicao Waste and protection, in this lesson
A repetition is **waste** when removing one of the copies leaves no capability, no audience and no data uncovered, either on an ordinary day or on the day the other one fails. It is **protection** when there is a plausible failure in which only the copy keeps serving. Outside those two lies **apparent** repetition: different things with the same name.
:::

The definition obliges you to say against which failure. "It is our redundancy" is not an answer. "If the portal goes down on a Saturday, the branch does not open, so it does not protect us" is one.

## What the standard shows in public about applications
TOGAF belongs to The Open Group, with all rights reserved, and the text of Phase C asks for registration. We did not read it, and nothing here reproduces it. What is in plain view is the list of guides in the series. One of them deals with how to choose building blocks for a change [@g248]. The idea of a block, in the form the first pass presented it, separates what is needed from the product that delivers it.

That separation changes the matrix. "Verify identity" is what is needed. "Portal version 7" is a product. If the matrix column carries product names, every change of supplier ages it. If it carries what is needed, the matrix outlives the contract and stays useful for comparing proposals.

The other half of the phase is in [aula:fasec]: which data supports the promise, how good it has to be and who owns it. Here data plays one part only, that of showing that two applications with different functions are tied together by the same record.

## Five places where repeated things have been studied
Enterprise architecture inherited the word redundancy with an accent of cost. Other fields use it with another accent.

**Engineering.** There, redundant means having one more route. John Downer, who studied aviation, points out that the technical word is similar to the everyday one and at odds with it [@downer2009, p. 4]. An aircraft with two engines has one to spare in the spreadsheet's sense and none to spare in the passenger's.

**Public administration.** The argument that overlap between public bodies can protect dates from 1969 and appears in [aula:racional]. Dan Felsenthal continued the conversation in 1980. He separated three types of redundancy in organisations and proposed criteria for judging, case by case, whether each is desirable [@felsenthal1980]. We read the abstract, which does not name the types.

**Biology.** Living things have almost no identical copies. They have something else, which James Whitacre describes by the technical name of **degeneracy**: different parts able to fulfil the same function in some conditions and distinct functions in others [@whitacre2010]. The term sounds bad and means something good. In an opinion paper, he argues that this partial overlap is a fundamental source of robustness, and he recognises that nobody knows how much of the robustness of living things comes from it.

**Management.** Nitin Nohria and Ranjay Gulati studied spare resources and innovation. They found a curve shaped like an inverted U: too little slack gets in the way, and so does too much [@nohria1996]. It is about resources in general, and not about systems. The shape of the curve is what matters here.

**Information systems.** Daniel Simon, Kai Fischbach and Detlef Schoder wrote in 2010 that a growing number of organisations had lost track of their own set of applications [@simon2010]. Portfolio management is born of that loss, and it starts by trying to reduce.

Biology gives this lesson its most useful idea. The portal and the branch are not copies. One is a program the person uses alone, and the other is a counter with people behind it. They overlap in "take the request" and part ways in everything else. That is degeneracy, and the spreadsheet records it as duplication.

## Application, capability and data: what is linked to what
Three lists and three links hold up the applications half.

- **Application and capability.** Who supports what. It shows gaps and repetitions.
- **Application and data.** Who creates and who reads. It shows conflicts of origin and hidden ties.
- **Application and application.** Who calls whom. It shows what falls together.

A fourth link hardly ever appears, and the first pass has already asked for it: **application and audience**. Without it, repetition that serves different people looks like surplus.

What each way of recording these links loses, and why the empty cell deceives, is in [aula:catalogos]. The order of the switch-offs, the sums on shared costs and the care needed to leave without stranding anyone are in [aula:racional]. What a capability is belongs to [aula:capacidade]. This lesson keeps the step in the middle: reading the links to find out **what is a repetition of what**, before deciding the fate of any system.

# imagine
## Where the kitchen helps and what it hides
**Where it is right.** Three openers and no ladle: the total of utensils does not say whether a meal can be served. And the opener that also opens bottles shows that "opener" was a name, and not a function.

**Where it misleads.** Utensils do not depend on one another. If one opener breaks, the other two never hear of it. In a company, all three may be plugged into the same socket. The kitchen would be a closer match if the openers were electric and there were a single extension lead.

**What it hides.** Somebody bought the third opener. Perhaps the first was locked in a cupboard whose key was with someone else. Whoever finds three equal tools and asks "who got this wrong?" loses the information. Whoever asks "why was the other one no use?" tends to discover a problem of access, timing or trust that will still be there after the cut.

# preveja
## We predict that someone knows how many applications there are
Ask a large organisation for the number of its systems and watch how confident the answer is. Giliate Coelho Neto and Arthur Chioro ran the test with a concrete question: how many nationwide health information systems were running in Brazil between 2010 and 2018?

They read official documents and filed requests under the Access to Information Law. The answers did not look alike.

| Source | How many systems |
|---|---|
| Tender notice of 2010 | 49 |
| Technology plan for 2014-2015 | 129 |
| Management report for 2011-2014 | 390, with 64 listed by name |
| Contract of 2013 | 31 |
| First reply to the information request | 465 |
| Second reply to the same request | 67 |
| Website of the IT department | 37 |

The figures come from table 1 of the study, without the two sources of narrower scope [@coelho2021, p. 5]. Nobody was necessarily lying. Each source counted something: programs installed on the machines, tools included; unique programs; systems chosen as a priority for a contract. The same referral system appeared nine times, once per regional installation [@coelho2021, p. 5].

After joining everything and removing repeats, 429 records were left. Applying written criteria, they arrived at 54 systems [@coelho2021, p. 5]. From 31 to 465, the question was the same and the verb was different.

Take this to your own meeting: before arguing about whether there are too many applications, write down what counts as **one**.

## We predict that repeated functions are what makes everything complex
That is the premise of nearly every programme of cuts. Martin Mocker tested it with the 273 applications of a European investment bank. He separated four sources of complexity that the literature had mixed: the links between applications, the variety of technologies, the departures from the standard and the **overlap** of functions. Only the first behaved as assumed. The others showed, in part, opposite effects [@mocker2009].

We read the abstract, which does not say which effects were reversed or by how much. It is a single bank. Even so, the result changes the order of the questions: before counting repeats, count **links**. Another study pointing the same way, with thousands of applications at a car maker, is in [aula:racional].

## We predict that two are safer than one
"We have two, so we are protected." The sum behind that sentence multiplies the chances of failure, and it holds only if the failures are independent. John Knight and Nancy Leveson set out to check that independence in 1986.

Twenty-seven versions of the same program were written separately, from the same specification, at two universities. They then went through a million tests. Each version, on its own, was very reliable. The number of tests in which more than one failed was well above what independence predicted [@knight1986].

People who had not spoken to each other went wrong in the same places, because the difficult places were the same. We read the abstract. The lesson for the matrix: two teams that implement the same ambiguous rule are not two independent opinions about it.

## We predict that whatever has few links is harmless
Robert Lagerström, Carliss Baldwin, Alan MacCormack and Stephan Aier examined 103 applications in one unit of a large United States telecommunications supplier, with 243 dependencies [@lagerstrom2014]. One of the applications had a single other depending on it directly. Once indirect dependencies were counted, there were more than fifty [@lagerstrom2014, p. 11-12 of the preliminary version].

More than half the business unit stood behind a door that the diagram showed with a single arrow. It is the same effect as that of the core system in the first pass's activity, where two applications spoke to it and four stopped.

## A prediction to make before going on
Alameda has two ways in, the portal and the branch. Each of them, and each system behind them, works 99.9% of the time. How many hours a year does the second door save? Write a guess: nearly all, half or a small part.

# rodar
## Four completed matrices, in the order the conversation takes
The Alameda team extended the sheet from the first pass. Four names came in that nobody had mentioned: the customer register, the contracts system, the customer service queue and Rosa's spreadsheet. The case and the numbers are fictional.

**First matrix: who supports each capability.**

| Capability | Portal | Branch | Checks | Core | Register | Contracts | Queue | Spreadsheet |
|---|---|---|---|---|---|---|---|---|
| Take the request | yes | yes | | | | | | |
| Verify identity | yes | yes | yes | | | | | |
| Assess risk | | | yes | | | | | |
| Create the account | | | | yes | | | | |
| Maintain the person's details | | | | yes | yes | | | |
| Keep the contract | | | | | | yes | | |
| Answer questions | | | | | | | yes | |
| Tell the customer | | | | | | | | yes |

The empty cells were asked about, and the answer was no. The last line stopped being a gap and became something worse: a capability held up by one spreadsheet and one person.

**Second matrix: who creates and who reads.** C is create or change, R is read.

| Data | Portal | Branch | Checks | Core | Register | Contracts | Queue | Spreadsheet |
|---|---|---|---|---|---|---|---|---|
| Request | C | C | R | | | | | |
| Evidence of identity | | | C | | | | | |
| Phone and address | R | R | R | C | C | R | | C |
| Account | | R | | C | | | R | |
| Signed contract | | | | | | C | | |

Now two things appear that the first did not show. The portal and the branch **verify identity and record nothing**: only checks leaves proof. And the person's phone number has three origins. Rosa's spreadsheet is one of them, because she corrects the number there when someone rings to complain, and the correction dies in the spreadsheet.

**Third matrix: who uses it, and when.**

| Application | Requests a month | Who would have no other route | When it works |
|---|---|---|---|
| Portal | 850 | People who apply at night or far from a branch | Always |
| Branch | 150 | People who do not use the portal or need help with documents | Working days, 10am to 4pm |

The portal takes 85% of the requests. The branch takes 15% and, for many people in that group, it takes 100%.

**Fourth matrix: who calls whom.** The row depends on the column to work.

| Who depends | Checks | Core | Register |
|---|---|---|---|
| Portal | directly | through checks | directly |
| Branch | directly | directly | through checks |
| Checks | | directly | directly |
| Queue | | directly | |
| Contracts | | | directly |

Core, register and spreadsheet depend on nobody. The four matrices fitted into two afternoons. The third took fifteen minutes and changed the decision.

## Filling it in without inventing: three sources and two people
A matrix filled in by one person in one afternoon is a portrait of that person's memory. The Alameda team used three sources for each cell: an interview with someone who **uses** it, an interview with someone who **maintains** it and a trace nobody typed, such as a log of calls or a contract. A cell with one source got a question mark.

| Cell | Who uses it | Who maintains it | Trace | Result |
|---|---|---|---|---|
| Branch verifies identity | "Yes, I check the document" | "No, that belongs to checks" | Rule found in the branch program | yes |
| Register maintains the phone number | "It is always old" | "Yes" | Last changed 14 months ago, in the example sampled | yes, with a note |
| Spreadsheet tells the customer | "Yes, every day" | Nobody knew it existed | 800 rows in the month | yes |

Then Caio and Lúcia filled in the first matrix separately. There are 8 capabilities by 8 applications, 64 cells. They disagreed on 7 and agreed on 57, or 89%. That looks excellent. As it happens, 48 of those agreements were cells both had left empty. Of the 16 cells that **somebody** marked, both marked 9: 56%.

The second number is the one that matters, because nobody argues about the obvious gap between the customer service queue and risk assessment. The seven cells in dispute became the agenda for the next meeting. Four were a problem with a word: for Lúcia, checking the document already meant verifying identity. The technique for measuring whether two people apply the same criterion is in [aula:capacidade]; here it serves to find **where** to talk.

## Measuring the whole dependency, and not only the arrows
The team wanted a number to follow. The study of the telecommunications company offers one. For each application, count how many it depends on, directly or indirectly, itself included. Add everything up and divide by the square of the number of applications. The result is called **propagation cost**: the fraction of the whole that may be affected, on average, when an application chosen at random changes [@lagerstrom2014, p. 8 of the preliminary version].

| Application | What it depends on, itself included | How many |
|---|---|---|
| Portal | Portal, checks, core, register | 4 |
| Branch | Branch, checks, core, register | 4 |
| Checks | Checks, core, register | 3 |
| Queue | Queue, core | 2 |
| Contracts | Contracts, register | 2 |
| Core | Core | 1 |
| Register | Register | 1 |
| Spreadsheet | Spreadsheet | 1 |
| Sum | | 18 |

That is $18/64 \approx 28\%$. A number on its own says little. Its value lies in comparing it before and after a proposal.

One was made that same week: "the core could consult checks before activating the account". It looks like one more arrow. With it, core and checks come to depend on each other. The core goes from 1 to 3, and the queue from 2 to 4. The sum rises to 22, and the propagation cost to 34%. **An arrow that closes a circle weighs more than an arrow that only adds.**

```svg alt="Two drawings of the same four applications. In the second, the core also calls checks, and the two form a circle" legenda="Shows four of the eight applications; the sum counts all eight. On the right, whoever depends on one of the two now depends on the other."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">One arrow that closes a circle</text><text x="100" y="54" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">today</text><rect x="8" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="51.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><rect x="106" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="149.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Branch</text><rect x="50" y="136" width="100" height="38" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="160.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Checks</text><rect x="50" y="212" width="100" height="38" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="236.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Core</text><path d="M54 106L77.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M84 135L74.1 132.3L81.0 125.1Z" fill="#a9b7c6"/><path d="M146 106L122.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M116 135L119.0 125.1L125.9 132.3Z" fill="#a9b7c6"/><path d="M88 174L88.0 202.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M88 211L83.0 202.0L93.0 202.0Z" fill="#a9b7c6"/><text x="100" y="276" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">sum 18, or 28%</text><text x="300" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">with the new arrow</text><rect x="208" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="251.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Portal</text><rect x="306" y="68" width="86" height="38" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="349.0" y="92.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Branch</text><rect x="250" y="136" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="300.0" y="160.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Checks</text><rect x="250" y="212" width="100" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="300.0" y="236.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Core</text><path d="M254 106L277.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M284 135L274.1 132.3L281.0 125.1Z" fill="#a9b7c6"/><path d="M346 106L322.5 128.7" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M316 135L319.0 125.1L325.9 132.3Z" fill="#a9b7c6"/><path d="M288 174L288.0 202.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M288 211L283.0 202.0L293.0 202.0Z" fill="#a9b7c6"/><path d="M314 212L314.0 184.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M314 175L319.0 184.0L309.0 184.0Z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M288 176V210H314V176H288"/></circle><text x="300" y="276" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">sum 22, or 34%</text></svg>
```

::: limite What the number does not know
It treats every dependency as equal. The queue consulting the core once a day counts the same as the portal calling checks on every request. Nor does it tell a change from an outage: a well-agreed change affects nobody. Use it to compare two versions of the same design, and never to compare companies of different sizes.
:::

## How many hours the second door saves
Now for the guess at the end of the previous part. Each application works 99.9% of the time, and the failures are treated as independent. Taking a request and carrying it to the end needs a door, checks, the core and the register.

| Design | Sum | Stopped per year |
|---|---|---|
| Portal only | $1 - 0.999^4$ | 35.0 hours |
| Portal or branch | $1 - 0.999^3 \times (1 - 0.001^2)$ | 26.3 hours |

The second door saves 8.7 hours, about a quarter. The rest remains, because both doors open on to the same corridor. No extra door would bring it below 26.3.

The sum is still kind to the branch. It opens from 10am to 4pm and takes 7 or 8 requests on a normal working day. If the portal stops for a whole Tuesday, some 40 people may turn up at the counter. A backup has **opening hours** and **capacity**, and the word "yes" in a matrix shows neither.

If the team wants to protect account opening, the money goes further in the corridor. Keeping the request and carrying on later, when checks or the core returns, takes all three out of the immediate path. The person leaves with a request number, and not with "try again later".

## Six pairs, six answers
With the four matrices on the wall, the team went pair by pair. The last column is the verdict, and none came out of the first matrix alone.

| Pair | Function | Data | Audience | What brings both down | Verdict |
|---|---|---|---|---|---|
| Portal and branch, when taking requests | Same | Same kind | Different | Checks, core, register | Keep: it serves different people; it protects little |
| Verification in the portal and in checks | Same | Only checks records | Same | The same rule misunderstood | Waste: the rule changes twice a year in three places |
| Phone number in register and core | Same | Same, and they disagree | Same | Nothing shared | Data conflict: settle the owner |
| Phone number in the spreadsheet | Same | More current than the others | Rosa only | Rosa going on holiday | Symptom: a route for corrections is missing |
| Register and its nightly copy | Same | Same, from yesterday | Same | The same building | Half a protection: move the copy out of the building |
| Contracts and the branch folder with the same papers | Same | Same | Different | Nothing shared | Unintended protection: decide whether it stays, because of the personal data |

Six repetitions. One is plain waste. Two are data problems, and deleting a system does not solve them. One protects by accident. One protects less than people think. One is different people.

The fourth row teaches the opposite of what the spreadsheet suggests. The most accurate record of the phone number was in the most fragile place. Whoever deleted the spreadsheet first, for being an "irregular system", would lose the best version of the data.

::: experimento Do it with three pairs of your own
Choose three pairs of systems that somebody calls repeated. Fill in the five columns with the people who use each one, and not with those who maintain them. Beforehand, write the verdict you expect. Count how many changed and which column changed each one. If none changed anything, be suspicious of the answers in the audience column: it is the one most often invented.
:::

# linhas
## Taking one out at a time can lead to different places
The first pass tested the absence of each application, one by one. It is the right check, and it has a limit: it answers for the absence of **one**. Two applications may each be dispensable separately and indispensable together.

::: definicao Covered duty
A **duty** is a trio: capability, audience and data. "Take a request, from someone who does not use the portal, recording the request" is one. An application **covers** a duty if it can fulfil it alone. A set of applications is **complete** if it covers every duty, and it is **lean** if it stops being complete when any one is taken away.
:::

::: teorema The order decides the size
Starting from a complete set, take away one dispensable application at a time, until none is left. The process always ends in a set that is complete and lean. But the number of applications left may depend on the order.
:::

::: demonstracao
Each removal keeps the set complete, by the definition of dispensable. The set is finite, so the process stops. When it stops, nothing is dispensable, and that is what lean means.

For the second part, one example settles it. There are four duties: 1, 2, 3 and 4. Application X covers all four. Y covers 1 and 2. Z covers 3 and 4. The set of all three is complete. Whoever removes X first stops with two, Y and Z. Whoever removes Y and then Z stops with only one, X. Both stopping points are lean.
:::

There is a remark to make before anyone declares X the winner. The set with one application is the smallest, and it is the one that falls whole when that application falls. The set with two loses half. The theorem speaks of coverage, and the choice between the two stopping points depends on what a later section works out.

The practical consequence is modest and prevents a common mistake. Two teams that apply the same rule and arrive at different lists may both be right. **The order of the conversation is a decision, and it needs an owner.** The absence test must be done again after each removal, with the matrix updated, and not once at the start.

The shape of the duty matters as well. If the team writes only the capability, the branch looks dispensable. With the audience inside the trio, it does not. The matrix has not changed. What was asked of it has.

## The point nobody drew
The other question is the opposite: not what is spare, but what cannot be missing.

::: teorema Where two alternatives become one
Suppose a capability can be fulfilled by several routes, and each route needs a set of applications, indirect ones included. The failure of a single application brings the capability down if, and only if, that application is on **every** route. And the capability's stopped time is at least that of the worst application found on every route.
:::

::: demonstracao
If application $a$ is on every route, its failure breaks each one, and the capability stops. If there is a route without $a$, the failure of $a$ alone leaves that route whole, and the capability carries on. For the second part: whenever $a$ is stopped, the capability is stopped. So the capability's stopped time includes all the stopped time of $a$, whatever the relation between the failures.
:::

The second sentence of the theorem does not use independence. It holds on the worst day, which is when failures travel together. In Alameda's matrices, the routes through the portal and the branch share three applications: checks, core and register. Buying a third door does not move that number.

It resembles what [aula:fasec] proves about irreplaceable data, and the coincidence is useful. The same question, "what is in every alternative?", finds the data that must not be lost and the system that must not fall. Ask it once for both.

## What it is worth to pay for two
Suppose the single identity service exists and is stopped 0.3% of the time, about 26 hours a year. Each stopped hour costs 4,000 reais in work done again and people who give up. Keeping a second route costs 60,000 a year. Is it worth it?

It depends on a number nobody has to hand: what fraction of the failures hits both. Call it $\beta$. If the second route is equally likely to fail, the stopped time that remains is roughly

$$ 8760 \times \left[ \beta p + \left( (1-\beta)\, p \right)^2 \right] \qquad p = 0.003 $$

The first term is the shared failure. The second is the coincidence of two separate failures, and it is tiny.

| Shared failures | Hours left | Hours avoided | Value avoided | Against 60,000 |
|---|---|---|---|---|
| None | 0.1 | 26.2 | 105,000 | Worth it |
| 20% | 5.3 | 21.0 | 84,000 | Worth it |
| 40% | 10.5 | 15.7 | 63,000 | Barely worth it |
| 50% | 13.2 | 13.1 | 52,000 | Not worth it |
| 80% | 21.0 | 5.3 | 21,000 | Not worth it |

The turning point is near 43%. Above that, the bank pays for the feeling of having two. This shifts the negotiation with the supplier: instead of "how much does the backup cost?", ask "what brings both down?". The same building, the same network, the same version, the same rule and the same people on call are five frequent answers.

The limit that shared failures place on copies is proved in [aula:papeldado]. The sum above adds the price.

```svg alt="Line falling from 105,000 to zero as shared failures grow, crossing the cost of 60,000 at 43%" legenda="To the left of the red dot, the backup avoids more than it costs. To the right, it costs more than it avoids."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The second copy stops paying for itself</text><path d="M54 56V214H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M54.0 83.0 L62.1 86.3 L70.3 89.5 L78.5 92.8 L86.6 96.1 L94.8 99.3 L102.9 102.6 L111.0 105.9 L119.2 109.1 L127.4 112.4 L135.5 115.7 L143.7 118.9 L151.8 122.2 L159.9 125.5 L168.1 128.8 L176.2 132.0 L184.4 135.3 L192.5 138.6 L200.7 141.8 L208.8 145.1 L217.0 148.4 L225.2 151.7 L233.3 154.9 L241.4 158.2 L249.6 161.5 L257.8 164.8 L265.9 168.1 L274.1 171.3 L282.2 174.6 L290.4 177.9 L298.5 181.2 L306.6 184.5 L314.8 187.7 L322.9 191.0 L331.1 194.3 L339.2 197.6 L347.4 200.9 L355.6 204.1 L363.7 207.4 L371.8 210.7 L380.0 214.0" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M54 139.0H380" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M193.6 139.0V214" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><circle cx="193.6" cy="139.0" r="7" fill="#fb8b8b"/><text x="376" y="130.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">cost: 60,000</text><text x="110" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">value avoided</text><text x="46" y="219.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="46" y="144.0" font-size="15" text-anchor="end" fill="#a9b7c6">60</text><text x="46" y="69.0" font-size="15" text-anchor="end" fill="#a9b7c6">120</text><text x="54" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">0%</text><text x="193.5932" y="234" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">43%</text><text x="376" y="234" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">failures that hit both routes</text><text x="8" y="48" font-size="15" text-anchor="start" fill="#a9b7c6">thousand reais</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M54.0 83.0 L62.1 86.3 L70.3 89.5 L78.5 92.8 L86.6 96.1 L94.8 99.3 L102.9 102.6 L111.0 105.9 L119.2 109.1 L127.4 112.4 L135.5 115.7 L143.7 118.9 L151.8 122.2 L159.9 125.5 L168.1 128.8 L176.2 132.0 L184.4 135.3 L192.5 138.6 L200.7 141.8 L208.8 145.1 L217.0 148.4 L225.2 151.7 L233.3 154.9 L241.4 158.2 L249.6 161.5 L257.8 164.8 L265.9 168.1 L274.1 171.3 L282.2 174.6 L290.4 177.9 L298.5 181.2 L306.6 184.5 L314.8 187.7 L322.9 191.0 L331.1 194.3 L339.2 197.6 L347.4 200.9 L355.6 204.1 L363.7 207.4 L371.8 210.7 L380.0 214.0"/></circle></svg>
```

::: limite Where $\beta$ would come from
Do not invent one. Look at the bank's latest incidents and ask of each whether the second route would have survived. With ten incidents, the answer will have an enormous margin, and it will still be better than "they are independent". The model also ignores that somebody has to switch the second route on, and that this somebody may be asleep.
:::

## What the measured portfolios show
Measuring links between the applications of real companies is rare, because the data takes a great deal of work and companies seldom let it be published. These are the studies we read, with what each allows us to say.

| Set measured | What they found | What we read |
|---|---|---|
| 103 applications and 243 dependencies, a telecommunications unit [@lagerstrom2014] | 35 applications tied to one another in a circle; propagation of 25%; 64% on the main path | Preliminary version, in part |
| 407 components of a drug maker, 191 of them applications [@maccormack2015] | 132 applications in a single circle; being in it predicts costlier change | Working paper, in part |
| 273 applications of an investment bank [@mocker2009] | Only the complexity of links behaves as assumed | Abstract |
| 249 managers, one questionnaire [@beese2022] | More complexity, less efficiency and flexibility | Parts of the text |
| 54 national health systems in Brazil [@coelho2021] | Four operating logics; notifications split among several similar systems | Parts of the text |

The first brings the picture worth keeping. The applications fell into four groups: 35 in the **core**, where each depends on all the others, directly or indirectly; 13 **shared**, which the core uses; 18 in **control**, which use the core; and 37 in the **periphery**, with few links [@lagerstrom2014, p. 13 of the preliminary version]. That makes 66 on the main path, or 64%.

```svg alt="Control, with 18 applications, uses the core, with 35, which uses the shared ones, with 13. Below, 37 in the periphery" legenda="Drawn by this lesson from the figures in the study. The arrow means uses. In the red circle, all depend on all."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">103 applications, one main path</text><rect x="8" y="76" width="88" height="84" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="52.0" y="123.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="52" y="108" font-size="26" text-anchor="middle" fill="#c084fc" font-weight="700">18</text><text x="52" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">control</text><circle cx="184" cy="118" r="56" fill="#3f2529" stroke="#fb8b8b" stroke-width="3"/><text x="184" y="114" font-size="30" text-anchor="middle" fill="#fb8b8b" font-weight="700">35</text><text x="184" y="140" font-size="16" text-anchor="middle" fill="#e6edf3">core</text><rect x="272" y="76" width="122" height="84" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="333.0" y="123.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="333" y="108" font-size="26" text-anchor="middle" fill="#34d399" font-weight="700">13</text><text x="333" y="136" font-size="15" text-anchor="middle" fill="#e6edf3">shared</text><path d="M96 118L118.0 118.0" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M127 118L118.0 123.0L118.0 113.0Z" fill="#a9b7c6"/><path d="M240 118L262.0 118.0" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M271 118L262.0 123.0L262.0 113.0Z" fill="#a9b7c6"/><rect x="60" y="200" width="280" height="42" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="227" font-size="15" text-anchor="middle" fill="#e6edf3">37 in the periphery, few links</text><text x="200" y="192" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">66 on the main path: 64%</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M60 168H340"/></circle></svg>
```

The second went beyond counting. The team asked those in charge how long they would take to deploy, upgrade, replace, retire and integrate each application. Seventy-seven had a usable answer. The features of each application explained 18% of the variation in cost. Adding the number of **direct** links, 21%. Replacing it with whether or not the application was in the core, 26%. When both went in together, only the core mattered [@maccormack2015, p. 18-19 of the PDF].

In one sentence: **position predicts better than the number of arrows.** In this sample, knowing that an application is in the circle says more about the cost of changing it than counting its arrows does.

::: limite The size of this evidence
These are people's estimates, and not measured costs. It is one company, at one moment, and 58 of the 77 applications in the sample were in the core. An explanation of 26% leaves three quarters unexplained. Correlation does not say that taking an application out of the core would lower its cost. The authors of the telecommunications study themselves write that one set of data from one unit is not enough and that further studies are needed [@lagerstrom2014, p. 15 of the preliminary version].
:::

## Repetition and links together: where to act first
The two axes of this lesson cross. On one side, does the application repeat what another does? On the other, is it in the circle, with a great deal hanging from it?

| | Outside the core | Inside the core |
|---|---|---|
| **Repeats another** | A good candidate to end: few depend on it | Danger: everyone mentions the repetition, and removing it moves everything |
| **The only one** | Leave it in peace, with a plan for the day it fails | A priority for protection, and not for cutting |

The table is this lesson's, built from the definition of repetition and the result about the core. It corrects a habit: starting the programme of cuts with the most talked-about repetition, which may be in the top right-hand cell. Alameda has no circle at all. The nearest relative is checks, on which both doors depend, and that is where the repeated identity rule lives. The next section shows why the order of the change matters there.

## The new part goes into the sum too
The first pass chose a single identity service. The choice is still good, and the matrices show the price it hides. There are two, and both fit into this lesson's sums.

**Stopped time.** The service enters the corridor, because both doors now need it. With the same 99.9% for each part, the sum changes.

| Design | Parts every door uses | Stopped per year |
|---|---|---|
| Portal only, as before | 3 | 35.0 hours |
| Two doors, as today | 3 | 26.3 hours |
| Two doors and the identity service | 4 | 35.0 hours |

The new service spends, in stopped time, all that the second door had saved. That does not overturn the decision. It was made so that the rule changes in one place, and not to gain availability. The team needs to know that it traded one thing for the other, and to decide what the portal does in the minutes when the service does not answer: keeping the request and verifying later is one way out; accepting without verifying is not.

**The order of the arrows.** The decision says that portal, branch and checks start to use the service, and that at first it only passes the request to checks. Read at the same time, the two sentences close a circle: checks calls the service, which calls checks. The matrix test catches this before the first program is written.

| Stage | Who calls whom | Sum of the reaches | Propagation |
|---|---|---|---|
| Today, with eight applications | The doors call checks | 18 | 28.1% |
| 1. With the service there are nine: the doors call it, and it passes to checks | No circle | 24 | 29.6% |
| Both things at once | Service and checks in a circle | 25 | 30.9% |
| 2. The rule lives in the service, and checks consults it | No circle | 22 | 27.2% |

```svg alt="Three drawings. In stage 1, identity calls checks. With both arrows, a circle forms. In stage 2, checks calls identity" legenda="The doors also call checks in all three; that arrow is left out. The figure is the propagation cost of the nine applications."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The order of the arrows decides</text><text x="68" y="54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">stage 1</text><rect x="22" y="66" width="92" height="34" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="68.0" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">doors</text><rect x="12" y="126" width="112" height="36" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="68.0" y="149.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">identity</text><rect x="12" y="206" width="112" height="36" rx="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="68.0" y="229.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">checks</text><path d="M68 100L68.0 116.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M68 125L63.0 116.0L73.0 116.0Z" fill="#a9b7c6"/><path d="M68 162L68.0 196.0" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M68 205L63.0 196.0L73.0 196.0Z" fill="#6aaeff"/><text x="68" y="268" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">29.6%</text><text x="200" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">both at once</text><rect x="154" y="66" width="92" height="34" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200.0" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">doors</text><rect x="144" y="126" width="112" height="36" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200.0" y="149.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">identity</text><rect x="144" y="206" width="112" height="36" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200.0" y="229.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">checks</text><path d="M200 100L200.0 116.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 125L195.0 116.0L205.0 116.0Z" fill="#a9b7c6"/><path d="M184 162L184.0 196.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M184 205L179.0 196.0L189.0 196.0Z" fill="#fb8b8b"/><path d="M216 206L216.0 172.0" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M216 163L221.0 172.0L211.0 172.0Z" fill="#fb8b8b"/><text x="200" y="268" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">30.9%</text><text x="332" y="54" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">stage 2</text><rect x="286" y="66" width="92" height="34" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="332.0" y="88.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">doors</text><rect x="276" y="126" width="112" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="332.0" y="149.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">identity</text><rect x="276" y="206" width="112" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="332.0" y="229.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">checks</text><path d="M332 100L332.0 116.0" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M332 125L327.0 116.0L337.0 116.0Z" fill="#a9b7c6"/><path d="M332 206L332.0 172.0" fill="none" stroke="#34d399" stroke-width="3"/><path d="M332 163L337.0 172.0L327.0 172.0Z" fill="#34d399"/><text x="332" y="268" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">27.2%</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M176 164V204H208V164H176"/></circle></svg>
```

The practical rule comes out of the table: **checks starts to call the service only on the day the service stops calling checks.** Both links can exist in the plan, on different dates. The number rises in stage 1 and falls below today's in stage 2. Whoever stops halfway keeps the cost without the gain, and that halfway state can last for years. Write the date of stage 2 on the same page as stage 1.

If the two calls belong to different operations, the circle between the applications may not be a circle between the operations. The application matrix is too coarse to say. It points to where a closer look is needed.

## Finding the circle with a pencil
With eight applications, the eye finds a circle. With eighty, it does not. There is a procedure that depends on no program.

1. Choose an application. Note all those it reaches by following the arrows.
2. Note all those that reach it, following the arrows backwards.
3. Whatever appears on both lists is in its circle.
4. Take that group off the sheet and repeat with one of those left.

::: teorema The two lists find the whole group
Call the group of $a$ the set of applications that $a$ reaches and that reach $a$, itself included. Any two applications have either the same group or groups with nothing in common. Within a group, all depend on all, directly or indirectly.
:::

::: demonstracao
If $b$ and $c$ are in the group of $a$, then $b$ reaches $a$ and $a$ reaches $c$. Joining the two paths, $b$ reaches $c$. Swapping the roles, $c$ reaches $b$. So all in the group depend on all.

Now suppose the groups of $a$ and of $d$ share an application $b$. Then $a$ reaches $b$, which reaches $d$, and the way back exists too. So $d$ is in the group of $a$. Everything in the group of $d$ reaches $d$ and is reached by it, and the same reasoning places it in the group of $a$. The argument holds both ways, and the groups are equal.
:::

The second sentence of the theorem lets you erase the group and carry on with no fear of having to return to it. The proof is a known exercise about networks; the wording is this lesson's. It is the same idea that the studies above use to separate the core from the rest.

## The circle shrinks when someone decides to shrink it
Portfolio studies photograph one moment. To see a circle over time, the best material we found lies one floor below, in the files of programs. Carliss Baldwin, Alan MacCormack and John Rusnak examined 1,286 releases of 17 programs. In 67% of them there was a clear core. On average it took up 16% of the files, and its size ran from 1% to 75% [@baldwin2014, p. 19 of the manuscript].

In most of the programs, the core's share stayed level or changed slowly. In four there were sudden drops. The best documented is that of the Mozilla browser, in December 1998: the core fell from 680 files, 29% of the total, to 223, or 15%. It was a deliberate redesign, with the stated aim of making the program less hard to work on. Afterwards the program more than doubled, and the core hardly grew [@baldwin2014, p. 27 of the manuscript].

::: limite Files are not applications
A team can rearrange the files of its own program. A portfolio has different owners, contracts and budgets, and loosening one arrow takes two areas in agreement. The authors say that the sample does not represent the industry [@baldwin2014, p. 19 of the manuscript]. The case shows that shrinking is possible and that it came from a decision, and not from time. It does not show that it is cheap, nor that it improved the business.
:::

The telecommunications unit, with 34% of its applications in the core, is above the average for those programs. The comparison is tempting and weak, because the parts are different. The useful question is an internal one: is our circle larger or smaller than last year, and who decided?

## Repetition that is allowed has to be written down
Alexander Schneider developed, in a master's dissertation at the Technical University of Munich, a method for reducing repetition in an industrial company with more than four thousand applications [@schneider2011, p. 3]. Two of his points are often missing from programmes of cuts.

The first: it must be possible to **leave repetition on purpose** in certain areas. When that is decided, the decision has to appear in the design of the future and carry a justification [@schneider2011, p. 3]. Without that record, the same pair returns to the list of cuts every year, and every year someone spends an afternoon explaining it again.

The second: cost and benefit fall in different places. One area may lose the solution that served it, and another may gain without paying anything. Both create resistance [@schneider2011, p. 13]. In that company, the areas had IT teams of their own, and the decision could not come from above [@schneider2011, p. 3].

A half-page record settles the first part. This one was filled in for Alameda's two doors.

| Field | Filled in |
|---|---|
| What is repeated | Taking the request, in the portal and at the branch |
| Why it stays | Different audiences; 15% of requests come from people who use the counter |
| Which failure it protects against | Hardly any: both depend on checks, the core and the register |
| What has to be the same | The identity rule and the record of the request |
| What may differ | The screen, the conversation, the hours |
| Who answers for it | The head of channels |
| When to review it | If the branch takes fewer than 50 requests a month for six months, with a visit to the counter before deciding |

The third line is the most honest on the record. It stops anyone from using the two doors as an argument about continuity in a meeting on risk.

## One more row, and the system drops off the list
The record above covers repetition that someone decided to keep. There is another way for a repeated system to survive: altering the matrix before it is read.

A fictional sports arena sells seats through three applications. The chief executive announced that "whatever is repeated will be cut", and in the matrix of Vicente, the principal architect, the row **sell a ticket** has three names.

| Capability | Members | Box office | Hospitality |
|---|---|---|---|
| Sell a ticket | yes | yes | yes |

Two days later, Jandira, the director of hospitality, sends a polite suggestion: the row is too coarse. A private box is not a ticket, it is a relationship. There ought to be a row called "sell an experience". With it, Jandira's system sits alone in its own row, and off the list. Péricles, from members, writes the same day asking for the opposite: a wider row, "serve the supporter", in which his system covers more than all the others.

Whoever draws the rows decides who is repeated. The effect of the division on **money** is in [aula:mapacap]. Here it shows up in survival.

### She may be right and have an interest at the same time
Jandira pays for the system from her own budget, built the team and has clients who ring in the small hours. She did not invent the argument to deceive. The argument appeared because one was needed.

Michael Norton, Joseph Vandello and John Darley showed this in six experiments on choosing candidates for jobs and for college places. People preferred someone for a reason they would not admit, and raised the value of the criterion on which that person was better. They looked impartial to others **and to themselves** [@norton2004]. We read the abstract. There, the hidden reason was gender or race, a graver matter than a system for private boxes. What we borrow is the mechanism: a criterion chosen after the name tends to serve the name. Finding out Jandira's interest, however, does not refute what she said. It still has to be tested.

### One test only, for all three
Vicente answers with the definition this lesson has already given. A row is split when the **obligation** changes: another audience with no alternative, other data, another result. And it holds for everyone, including the integration system, which architecture itself built and defends.

He sits down with Jandira's team and follows one private box from end to end. Selling the seat is the same as elsewhere: choose, pay, receive the ticket. But the company buys the whole season and, for each match, changes the names of the 14 guests, with a contract behind them. Those data exist in neither of the other two.

| Capability | Members | Box office | Hospitality |
|---|---|---|---|
| Sell the seat | yes | yes | yes |
| Manage the guests under a contract | | | yes |

Jandira was half right. Her row exists, under another name, and the selling is still repeated. Péricles's "serve the supporter" does not pass: it joins different obligations until nobody knows what is being cut. And the test sent a bill to architecture as well. In one of its functions, the integration system repeated something the box office already did. Vicente put that row on the list with his own name beside it.

**The price.** Jandira was the only director who paid for part of architecture: two of the five people on the team come out of her budget. The following quarter, one of them left. Vicente knew the risk. It would have been comfortable to discover that "sell an experience" made sense, and he might not even have noticed why he was coming to think so.

::: exercicio To split or not to split?
In a school's matrix, "notify the family" has three systems: the office's, the sick room's and the transport team's. The sick room asks for a row of its own, "look after health". Transport asks for everything to be joined under "communication". Apply the obligation test and write what you answer to each.
:::
::: solucao
Reporting that a child was taken ill requires a record that the others do not have and that not everyone may read. There is a different obligation: a row of its own, named with a verb, such as "record care given". Sending the notice is still repeated in all three. "Communication" is not a capability that can be tested, and stays out. Answer to the sick room: "you are right about the record, and the sending stays on the list". Answer to transport: "joining them would hide the health data; which of your notices does not fit in the current row?".

**Marking, from 0 to 5.** Uses the same test on both requests (2). Separates the part that differs from the part that is repeated (1). Answers the argument, and not the interest (1). Writes the rule before deciding the next case (1).
:::

**One step up.** A principal writes the rule for rows **before** filling in the first cell, and shows it to those who will be assessed. When a request for change arrives after the names, it is still heard, and goes through the same ruler. The chief executive caused half of this scene: he announced that he would count repeated names, and the areas went off to change the names. He caused the other half too, by letting an area under assessment pay for those who assess. Vicente's neutrality should not depend on his courage.

## From the matrix to the work package
The phase does not end on the wall. Each finding becomes a gap with someone in charge and a proof, in the same format as the data sheet in [aula:fasec].

| Today | Afterwards | Proof | Destination |
|---|---|---|---|
| Identity rule in three places | One service, three users | One rule change made once and seen in all three | Opportunities phase |
| Message sent from a spreadsheet | Message triggered by activation | A week without Rosa, with everyone told | Opportunities phase |
| Phone number corrected in the spreadsheet | A route for corrections up to the register | Twenty sampled corrections, found in the register | Register team |
| Copy of the register in the same building | Copy somewhere else, tested | A full restore from it | Technology phase |
| Portal loses the request when checks stops | Request kept and resumed | Checks switched off for an hour in a test | Technology phase |
| Idea of the core consulting checks | Turned down, with the reason in writing | Record of the decision | Repository |

The last line is a gap that will not be filled. Writing it down stops the idea from coming back in six months under another name. The decision record is in [aula:adr].

One thing the matrix does not settle: who gains and who pays. The identity service saves work for the portal, the branch and checks, and gives work to a single team. If nobody agrees who will keep it going, within a year all three will have their own copy again. The sum of who pays for the exit is in [aula:racional].

# quebre
## The backup received the same flight plan and fell in the same way
On 28 August 2023, a bank holiday, the system that processes flight plans in the United Kingdom stopped. The civil aviation authority set up an independent review, and the final report tells what happened with rare clarity.

There was a primary system and a secondary one. The plan for a flight from Los Angeles to Paris arrived. In the file, two navigation points very far apart had the same three-letter code: one in North Dakota and the other in France. The program looked for the exit point from British airspace, found the wrong one and concluded that the aircraft would leave before it entered. Faced with nonsense, it did what it had been programmed to do: it disconnected itself, so as not to send corrupt data to the controllers [@caa2024, p. 9].

The secondary noticed and took over at once. It received the same plan, ran the same search, reached the same nonsense and disconnected itself too. Between the plan's arrival and the stopping of both, about 20 seconds went by [@caa2024, p. 10].

Typing by hand was what remained. The system processed 700 to 800 plans an hour on a busy day. People managed close to 60 [@caa2024, p. 11]. More than 700,000 passengers were affected, and the total cost was probably between £75 million and £100 million [@caa2024, p. 4].

Run the case through the columns of our table of pairs.

| Column | Primary and secondary | Automatic and manual |
|---|---|---|
| Function | Same | Same |
| What brings both down | The same data, the same program | Hardly anything shared |
| Capacity | Same | Less than 10% |

The secondary protected against a broken machine, and for that it served. It did not protect against data the program did not know how to handle. The manual route was real protection against this failure, and too small for the day. And the report recognises what worked: no safety occurrence was recorded as a result of the event [@caa2024, p. 11]. Disconnecting was the safe choice. What was missing was to ask what would happen **after** it.

```svg alt="A flight plan enters the primary and the secondary system, with the same program, and both stop. Below, manual entry carries on at 60 plans an hour" legenda="The two above share the input and the program. The one below shares almost nothing and is small."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">The same plan, twice</text><rect x="8" y="92" width="92" height="56" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="54.0" y="125.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="54" y="116" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">flight</text><text x="54" y="136" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">plan</text><rect x="150" y="50" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="216.0" y="77.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">primary</text><rect x="150" y="146" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="216.0" y="173.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">secondary</text><path d="M100 110L141.6 81.1" fill="none" stroke="#facc15" stroke-width="3"/><path d="M149 76L144.5 85.2L138.8 77.0Z" fill="#facc15"/><path d="M100 130L141.6 158.9" fill="none" stroke="#facc15" stroke-width="3"/><path d="M149 164L138.8 163.0L144.5 154.8Z" fill="#facc15"/><path d="M296 63l18 18M314 63l-18 18" stroke="#fb8b8b" stroke-width="4"/><text x="324" y="77" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">stopped</text><path d="M296 159l18 18M314 159l-18 18" stroke="#fb8b8b" stroke-width="4"/><text x="324" y="173" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">stopped</text><text x="216" y="125" font-size="15" text-anchor="middle" fill="#a9b7c6">same program</text><rect x="8" y="214" width="384" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="241.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700"></text><text x="200" y="241" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">by hand: another route, 60 not 700 an hour</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 110L149 76"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 130L149 164"/></circle></svg>
```

The question left for your own bank: does your second route receive the same input, with the same program? Then it is a second machine, and not a second chance. How communication failed that day is another story, told in [aula:primeirahora].

## Mending the copy brought down the original
More than seven months earlier, in January, the system that warns pilots of hazards at airports in the United States had stopped. The agency's official statement says that, according to the preliminary review, contractors deleted files by accident while correcting the synchronisation between the main database and the backup [@faa2023].

The statement is short and preliminary, and does not explain the mechanism. What it does say is warning enough. Keeping two copies equal calls for work that a single copy does not need, and that work touches both at the same time. Downer describes the same effect in aviation: the mechanisms that manage redundancy are themselves critical parts, have already caused disasters and cannot be duplicated without end, because something would have to manage the duplication [@downer2009, p. 7].

In your matrix, add a line for whatever sits **between** the copies: the synchroniser, the load balancer, the person with access to both. It is an application. It often has no owner.

## Three hydraulic systems and a piece of metal
Downer tells the case that best shows the difference between number and independence. In 1989, the tail engine of a DC-10 exploded. The aircraft could fly on the other two. It also had three hydraulic systems, each able to move the controls. The shrapnel cut all three [@downer2009, p. 2-3].

The reliability sum dealt with three systems. Physical space dealt with one place, through which all three passed. In application architecture, the place everything passes through tends to be an authentication service, a certificate, a team or a cloud contract.

## The identity service everyone used stopped for 47 minutes
The first pass's decision has a large and well-told precedent. On 14 December 2020, the Google services that ask you to sign in with an account were unavailable for 47 minutes. Mail, documents, the calendar and the cloud console are different products, with different teams. All of them asked the same service who the person was [@google2020].

The service was in the middle of a change, from an old quota system to a new one. A piece of the old one was left in place and reported that usage was **zero**. After a grace period, the automation looked at the zero and cut the space. The accounts database stopped writing, the reads went out of date, and the service refused the requests, because it was built to refuse outdated data [@google2020].

Three things in the account are useful to the matrix.

**The hidden dependency lay underneath.** A sheet with products and accounts would show the arrow to identity. It would not show the arrow from identity to quota control. Ask the part everyone uses what **it** depends on.

**The temporary repetition was the trigger.** Two quota systems lived side by side during the migration, and one of them misreported without meaning to. Repetition with an end date needs a record too, with the question: what does the old one keep saying, and who believes it?

**The guard protected against what someone had already imagined.** There were checks for excessive quota changes. None covered the case of a single service with its usage reported as zero [@google2020].

| | Before joining | After joining |
|---|---|---|
| Changing the rule | In each product | In one place |
| Reach of a failure | One product | Everyone who asks who the person is |
| Investment in protecting the part | Split and small | Concentrated, and only if someone makes it |

The table is this lesson's reading. The case does not prove that each product should have its own identity; several neglected password services fail as well, and nobody publishes the report. It shows what Alameda is buying. Whoever joins things has to spend on the single part some of what was saved on the other three.

::: limite Who is telling the story
The account is the company's own, and a correction four days later widened the list of what was affected: the first version said that service accounts had not been touched, and some of them had errors [@google2020].
:::

## The copy existed for almost everyone
In September 2025, a fire in a data centre in Daejeon, South Korea, damaged 96 government systems. One of them held the working files of civil servants, who were meant to use it instead of their own computers. The loss is told in [aula:cortar]; here what matters is what was left. According to the ministry, most of the systems had a copy at another site. That one did not, because its structure, with large capacity and low performance, did not allow an external copy [@korea2025].

The same report brings the relief. Formal documents also went through another system, the one for approvals, and could be recovered from there once it was back [@korea2025]. The report does not describe it as a backup. It was partial overlap, biology's degeneracy, and it protected a part. The body that had ordered everything to be kept only in the lost system was the hardest hit.

::: limite One source, days later
The account is from one newspaper, dated 1 October, days after the fire, based on information from the government. We did not open an official technical report.
:::

The lesson is uncomfortable for anyone who rationalises. "Every document in one place" is a good principle until the day the place is gone. Before forbidding the second copy, make sure the first one has a copy.

## In Brazil: fifty-four systems and the reason for each
The survey of Brazilian health shows repetition with a cause. Go back to the 54 systems. The authors divide them by the logic on which they run: 2 are registers, 14 monitor events, 26 control programmes or federal transfers and 12 support services [@coelho2021, p. 10]. What draws their attention is how fragmented notifications are: different systems, with similar data flows, under the same area of the ministry [@coelho2021, p. 9].

Where did they come from? From technology teams inside the departments. One looked after 13 systems, with 20 professionals. Another, 25, with 29 [@coelho2021, p. 9]. The text says that they were created because the central department could not keep up with requests [@coelho2021, p. 2]. When the researchers asked the central department for the list, the reply was that it neither followed nor controlled those systems [@coelho2021, p. 8].

Read it as architecture and the story changes its tone. Each repeated system was the quickest solution to a real need. The cost fell elsewhere: in the health centre, where the same professional feeds dozens of screens with redundant data, with work done twice and a risk of inconsistency [@coelho2021, p. 2]. **Whoever decides to create the system is not the one who types it twice.**

The study does not conclude that decentralising is wrong. It records advantages, such as speed and closeness to the problem, beside the risks of duplicating and of losing standards [@coelho2021, p. 11]. And it points to a way out that did happen: the primary care system fully integrated 11 national systems in use there [@coelho2021, p. 12]. Notice the scope. It was not "unify health". It was to unify what one team, in one health centre, had to fill in.

::: limite Who tells it, and up to when
One of the authors held a senior post in the ministry's technology area, and the article says so [@coelho2021, p. 4]. That is an advantage of access and a point of view. The picture ends in 2018.
:::

## Twenty-five years of duplication in writing
The complaint is old. In 2000, in a doctoral thesis at the Federal University of Santa Catarina, Tania Tait studied the state-owned computing companies. Eight companies gave a priority from 0 to 3 to their problems in developing systems. Duplicated information, caused by several sources of updating, came fourth, with an average of 1.6. Ahead of it came excessive maintenance of old systems, with 2.1, lack of documentation, with 2.0, and outdated systems, with 1.8 [@tait2000, p. 173-174]. In one of the cases studied up close, the data from a single document was typed into separate applications [@tait2000, p. 157].

Nine years later, Romero Guimarães, in a dissertation at the Federal University of Pernambuco, described the government of that state. Suppliers, staff, materials and government programmes already had a central register. Citizens and public bodies did not. Each system had its own code for them, and it was impossible to bring information together across systems [@guimaraes2009, p. 103-104].

Look at what had been solved and what had not. Suppliers, payroll and materials involve money, accountability and a department with power over all the others. Citizens do not. The reading is this lesson's: **repetition goes first where someone with authority needs the total.** If nobody needs the total of "person", each area carries on with its own. Only in 2023 did a federal law make one number, the CPF taxpayer number, the single key for citizens in public services; [aula:federar] tells what it requires.

## Joining has its own way of failing
After these cases, it is worth defending repetition from anyone in a hurry to remove it, with three questions.

**Was the overlap absorbing differences?** Two systems with the "same" function may serve rules that change for different reasons. Once joined, every change on one side needs approval from the other.

**Can the single system carry both queues?** Carrying the load is the part that can be measured. The other is the queue of change requests.

**Who loses the shortcut?** Rosa's spreadsheet was the only place where a customer could get a phone number corrected on the same day.

The questionnaire by Jannis Beese and colleagues, with 249 managers, gives a reason not to give up on tidying. In organisations with little architecture management, more complexity in the organisation came with more complexity in the technology. In those where management was adequate, that relation did not appear [@beese2022]. These are managers' answers about their own house, and half of them came from organisations with more than 5,000 people [@beese2022, p. 8-9]. It does not prove that management causes the difference. It suggests that the complexity of the business need not turn, by itself, into complexity of systems.

::: debate Should an organisation have a single system for each capability?
**For.** One rule, one place to change, one answer. Each copy costs licences, people and the risk of disagreement.

**Against.** A single place is also a place that falls. And the organisation pays for uniformity with slowness: whoever has a different need waits or goes around it.

**When each side is right.** For a **rule** that has to be the same for everyone, such as identity and fraud prevention, one place. For **access**, more than one, because people are different. For **data**, one owner and declared copies. For **continuity**, two routes that do not share what fails most. The question "one or two?" has no answer for the whole application. It has one for each of these four parts.
:::

## What we did not find
We looked for a study that followed a set of applications before and after a cut of repeated ones and measured stopped time, and not only cost. We did not find one in this search. Nor did we find a measurement of propagation between the applications of a Brazilian bank or public body. Searches for Brazilian theses on application portfolios did not bring any measurement of repetition or links either.

# agora
## A half-afternoon script for the four matrices
1. Choose a journey, and not the company. Write five to eight capabilities it asks for. (20 min)
2. Fill in capability by application. Put a question mark in any cell with a single source. (40 min)
3. Write five pieces of data from the journey and who creates each one. Circle those with two creators. (30 min)
4. Ask who uses each repeated application and who would have no other route. (30 min)
5. Draw who calls whom and follow the arrows to the end, starting from each door. (30 min)
6. Write the verdict on each repeated pair and the failure it protects against. (30 min)

Bring into the room someone who serves the public and someone who maintains the oldest system. Those two people know the applications that the official list forgot.

## Exercises, from recognition to proof
::: exercicio 1. Waste, protection or misunderstanding?
Give the verdict and say what still needs asking. (a) A library has two catalogues: one on the internet and one on paper cards, updated every week. (b) A clinic records the person's insurance at reception and again in billing, typed by someone else. (c) A farming cooperative has two programs called "stock control": one counts sacks in the warehouse and the other counts sacks promised in contracts.
:::
::: solucao
(a) It may be protection: the cards work with no power and no network. What needs asking is whether anyone uses them when the network goes down and who does not use the internet. (b) Waste and a source of error: same function, same data, same audience. Ask why billing does not trust reception; the answer may be a defect to mend before joining them. (c) Apparent repetition. A sack in store and a sack promised are different facts. Joining them would hide the most important question, which is the difference between the two. The fix is the name.
:::

::: exercicio 2. Read the two matrices
Three applications in a school: Enrolment, Marks and the Family Portal. Enrolment and Portal both appear under "update the family's contact details". In the data matrix, Enrolment creates the contact, Portal also creates it, and Marks reads from Portal. A family changes phone number and tells the school office. What happens when the teacher looks up the number in Marks? Which line of the matrices shows it?
:::
::: solucao
The office changes it in Enrolment. Marks reads from Portal, which still has the old number. The teacher rings the wrong phone, and no system broke. The capability matrix shows only two names on the same line. The data matrix is the one that explains: two creators and a reader tied to one of them. Taking Portal off the line does not help if Marks goes on reading from there. First decide who owns the contact; then, where each one reads from.
:::

::: exercicio 3. Where is the circle?
Six applications. A calls B. B calls C. C calls A and D. E calls A. F calls nobody and nobody calls it. Find the circle with the two-list procedure, work out the propagation cost and say what changes if C stops calling A.
:::
::: solucao
From A you reach A, B, C and D. Those that reach A are A, B, C and E. On both lists are A, B and C: that is the circle. The counts are A 4, B 4, C 4, D 1, E 5 and F 1, adding up to 19, and $19/36 \approx 53\%$. Without the arrow from C to A, they are A 4, B 3, C 2, D 1, E 5 and F 1, adding up to 16, and $16/36 \approx 44\%$. The circle is gone. Notice that A and E still reach the same as before: breaking the circle helped those at the end of the chain, and not those at the beginning.
:::

::: exercicio 4. The thirty-thousand backup
A payment service is stopped 0.5% of the year. A stopped hour costs 2,000 reais. A second route, as good as the first, costs 30,000 a year. Of the last ten incidents, six would have brought down both routes. Is it worth it? What changes if the most frequent cause, an expired certificate that both use, is resolved and the shared part falls to 25%?
:::
::: solucao
That is $8760 \times 0.005 = 43.8$ hours a year, or 87,600 reais. With $\beta = 0.6$, 26.3 hours are left, and the second route avoids close to 35,000. Against 30,000, it scrapes through. But 6 out of 10 is a tiny sample: with $\beta = 0.7$, it would avoid 26,000, and would not be worth it. With $\beta = 0.25$, it avoids 65,000, and is worth it with room to spare.

A good answer notices the order. Mending the certificate costs little, improves the first route on its own and also makes the second worth more. The shared cause first, the copy afterwards. And the sum has to be done again, because without the certificate the service stops for less than 0.5%.
:::

::: exercicio 5. Prove it
A company has $n$ applications and no circle. Show that at least one of them depends on no other. Then show that, in this case, the propagation cost is at most $\frac{n+1}{2n}$.
:::
::: solucao
Start at any application and follow an outgoing arrow, then another, and so on. If every application had an outgoing arrow, the walk would never end. As there are $n$ applications, one would repeat, and the stretch between the two visits would be a circle. Contradiction. So at least one depends on nobody.

For the limit, consider a pair of different applications. With no circle, at most one reaches the other. There are $n(n-1)/2$ pairs, and each adds at most 1. Each application also counts itself, which gives another $n$. The total is at most $n(n-1)/2 + n = n(n+1)/2$. Dividing by $n^2$ gives $\frac{n+1}{2n}$.

With $n = 8$, the limit is 56%. A propagation cost above that value therefore **proves** that a circle exists. The converse does not hold: below it there may be a circle, as in the 34% of the proposal Alameda turned down.
:::

## A qualifying case: the network that had two of everything
::: exercicio 6. Five papers about the same network
Rede Jatobá is fictional, and the numbers were invented. It has twelve health centres and one hospital, which now share a single management. The approved vision says: "people tell their story once". Management wants to cut a third of the 24 applications in a year. Five papers arrive.

1. **Capability matrix:** three applications under "book an appointment": the hospital's, the health centres' and a messaging group run by four rural centres.
2. **Data matrix:** allergies are recorded in the hospital's patient record and in the health centres'. Nobody reads both.
3. **Dependencies:** the propagation cost is 58%. The technology team states that "there is no circle at all".
4. **Incidents:** in twelve months, seven outages of the hospital's booking system. In five, the health centres' system stopped too. Both sign in through the same password service.
5. **Use:** the messaging group books 6% of the network's appointments and 71% of the appointments at those four centres.

The proposal on the table: "merge the three booking systems into the hospital's within six months; two applications saved and an end to redundancy". Write the opinion in up to two pages. Deal with: (1) what the papers allow you to say; (2) which repetition is waste, protection, conflict or different people; (3) the first change; (4) what to do with the target of a third; (5) the proof that it worked.
:::

::: solucao Reading the papers
**Paper 3 contradicts itself.** With 24 applications and no circle, the propagation cost cannot exceed $25/48 \approx 52\%$, by exercise 6. If it is 58%, there is a circle, or the sum is wrong, or the list of arrows is. Whichever of the three it is, the answer has to come before anyone touches the booking systems.

**The two booking systems do not protect each other.** In five of the seven outages they fell together, and the password service explains why. As a backup, the repetition is worth little. With seven cases, the true proportion may be very different from 71%, and the shared cause identified weighs more than the percentage.

**The messaging group is the only independent door** of the three, and it is fragile: it depends on whoever runs it and carries health data in a place nobody controls. The network's 6% hides those centres' 71%.

**The vision does not mention booking.** "Tell their story once" is about allergies. Paper 2 is the only one that goes against the promise, and it could hurt someone. The proposal on the table does not mention it.
:::

::: solucao Two defensible answers
**Answer A: the data first.** Start with allergies: each patient record shows what the other has recorded, with source and date, before any merger. The booking systems stay as they are for six months. The password service gets a second way in. It gains safety for the person and keeps the vision. It loses this year's target and requires explaining why nothing was switched off.

**Answer B: a single booking system, in stages.** Join the hospital and the health centres, which already fall together, and so give up little protection. Deal with the password service beforehand. Keep the messaging group until the four centres have a door that works with the network they have there, and take the health data out of it from now on. Show the allergies in parallel, with a modest solution. It gains a visible reduction and a single booking rule. It risks filling the team's time with the merger and leaving the data for later.

Both ask management to replace "a third of the applications" with something the person being cared for would notice. Both go to the four centres before deciding. Both redo the sum in paper 3.
:::

::: solucao Marking criteria
**Pass:** notices that the repeated booking systems share a cause; separates the 6% from the 71%; puts allergies above booking; does not switch off the messaging group without a replacement; gives a proof that someone can check.

**Distinction:** uses the limit from exercise 6 to dispute paper 3; says that seven outages are too few for a percentage; deals with the password service before the two booking systems; protects the health data in the group without taking away people's access; proposes the new wording of the target.

**Fail:** accepts "an end to redundancy" as a benefit; counts the messaging group as an irregularity to eliminate; adds up applications switched off as the result; proposes a single health system for everything.
:::

## A research project that fits in a semester
**Question.** Among the systems an organisation calls backups, how many would have stayed up in the incidents it has already lived through?

**Method.** Choose an organisation that keeps two years of incident records. List the pairs declared as primary and backup. For each incident of the primary, two people read the record separately and answer whether the cause would also have hit the backup: yes, no or cannot tell. Measure agreement before joining the answers. Compare the result with the word "redundant" in the documents.

**Data.** Incident records, dependency matrix and continuity documents. Remove people's names before analysing. Whoever was on call is not the object of the study.

**Threats to validity.** Incidents in which the backup worked may never have been recorded, which would make the backups look worse. The records describe the cause that someone agreed to write down. And an organisation that lets its records be opened is not any organisation.

**What would change this lesson's conclusion.** If nearly all the backups survived the recorded causes, the insistence on shared failures is overdone for company systems.

# lembrar
## What is firm, what was measured and what is a choice
**Proven.** Whoever cuts one dispensable application at a time ends with a lean set, and its size may depend on the order. An application that is on every route sets a floor under stopped time, however many doors there are. A propagation cost above $\frac{n+1}{2n}$ proves that there is a circle.

**Measured, with limits.** In one telecommunications unit, a third of the applications formed a single circle. In a drug maker, being in the circle said more about the estimated cost of change than the number of direct links. In a bank, of four types of complexity, only that of links behaved as assumed. Each study covers one organisation. In 27 versions of one program, failures coincided more than independence predicted.

**Told by those who investigated.** A backup with the same program stopped on the same input. A correction to the synchronisation between original and copy ended up deleting files. An identity service used by every product stopped, and they all stopped with it. Several national systems were born because the central department could not serve them.

**This lesson's choice.** The four senses of "same"; including the audience in the duty; writing a record of the repetition that is allowed; requiring the word redundancy to come with the name of a failure.

## The underlying discussion: order or slack
Behind the matrix are two ideas of what a well-designed organisation is.

For the first, repetition is a symptom. It shows that nobody had a view of the whole, and the work of architecture is to give that view back. Portfolio management is born there, and the complaint of organisations that lost track of their own systems supports it [@simon2010].

For the second, slack is what allows learning and resistance. A system in which every part is unique is fitted to yesterday's world. Whitacre's biology is on that side, with parts that are alike and not equal [@whitacre2010]. Nohria and Gulati's curve warns that too much slack also gets in the way [@nohria1996].

The two quarrel less when you ask **which level** is meant. A repeated rule is nearly always a symptom: it will diverge. A repeated route, with different causes of failure, is useful slack. Repeated data with no owner is a conflict waiting for its date. Whoever argues about "redundancy" without saying whether they mean rule, route or data may be right and be answering someone else.

## Who pays for the repetition, and who pays for the cut
The bill for repetition tends to fall on whoever types. In the health centre, at the counter, in the school office, someone repeats the same phone number on three screens. That work appears in no technology budget.

The bill for the cut falls on whoever used the least-used door. Fifteen per cent of requests, six per cent of appointments: numbers like these look like rounding, and they are people who do not have the other route. The audience matrix exists so that they are in the room, at least in writing.

There is a third bill, less visible. The person who made the spreadsheet solved a problem nobody wanted to see. When architecture arrives and calls it irregular, that person learns to hide the next one. Say thank you before replacing it. Ask what the spreadsheet does that the system did not. It is the cheapest interview in the whole phase.

## Three open questions
::: aberto What happens to stopped time after a cut of repeated applications?
**Why it is open:** we found no study that measured it; those we read look at structure or cost.
**Method:** follow organisations that merged applications, with two years of records before and two after, and compare them with pairs that were not merged in the same period.
**Threat:** the most troublesome applications are merged first, and they would have improved anyway.
**What would change the conclusion:** if stopped time does not rise, this lesson's caution about repeated routes loses strength.
:::

::: aberto Does taking an application out of the circle make it cheaper to change?
**Why it is open:** the drug maker study shows an association at one moment, with costs estimated by those who maintain the systems [@maccormack2015]. The authors of the telecommunications study point to another gap: the method says who is in the core and does not say which parts hold it together [@lagerstrom2014, p. 16 of the preliminary version].
**Method:** measure real hours of change in applications before and after they leave the circle, and in others that stayed.
**Threat:** whoever loosens an application often rewrites it in the same project. The improvement may come from the rewriting.
:::

::: aberto How much of the repetition is a difference in audience?
**Why it is open:** the measures we read count functions and links. None records who would be left with no route.
**Method:** in a set of applications declared repeated, interview users of each one and classify their reasons for not using the other.
**Ethics:** the person may fear that the answer will be used to take their system away. Say what the research is for and who will see what. Do not hand management a list of who uses the least-used application.
:::

## What would make this lesson change its advice
If studies in several organisations showed that repeated applications nearly always fall at different times, the demand to name the failure would be excessive zeal. If they showed that the circle predicts nothing once the size and age of the applications are controlled for, counting arrows would be enough. And if the automatic reading of programs and calls comes to fill in the matrices with small error, the afternoon of interviews will change its purpose: instead of discovering the links, it will serve to ask what no trace shows, which is who needs it and why.

## Take this into Monday
1. Choose an application that someone calls a backup. Write the name of the failure it protects against. If nobody knows, you have found a question.
2. Take a "repeated" pair and fill in the five columns. Start with the audience column.
3. Follow the arrows from the most used door to the end. Note what appears behind every door.
4. Look for the spreadsheet that corrects a system. Thank whoever keeps it and ask what the system lacks.
5. Read the next proposal that adds a link and ask whether it closes a circle.

**When not to use it.** With three applications and one team, sketch it on a napkin and move on. During an incident, the matrix does not help if it was not ready beforehand. And if the system's fate has already been settled by contract, spend the hour planning the exit with care, which is the subject of [aula:racional].

The applications are linked to the capabilities and the data. What remains is to choose where and with what they will run. The requirement that came out of here, to keep the request and carry on when the corridor returns, is the start of the conversation in [aula:fased].
