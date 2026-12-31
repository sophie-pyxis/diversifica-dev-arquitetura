# ideia
## The document works before any building exists
A text that describes a finished system is a manual. A text that records a choice already made is a set of minutes, a report or an ADR. The design document has a narrower and stranger place: it describes something that **does not exist yet**, for people who can still stop it from existing.

::: definicao Design document (working definition for this lesson)
A dated text with named authors that (1) describes a problem and a solution **not yet built**, in enough detail for someone to disagree with it; (2) shows the options left aside and what is still unknown; and (3) goes round among people with the power or the knowledge to change it, until a point where someone decides to build, rework or give up.
:::

The third part is the one most often forgotten. A perfect file that nobody read before the work began meets the first two and does not do the job. **A design document is half text and half reading.** Much of this lesson deals with the second half, because that is where research has more to say.

The text does three jobs, and they pull in different directions:

| job | for whom | what the text needs | what gets in the way |
|---|---|---|---|
| thinking | the writer | questions, sums, attempts | shame at showing what is not known |
| disagreeing | whoever reads before the work | options, limits, weak points | sales prose |
| remembering | whoever comes later | what was approved and why | drafts mixed up with the decision |

People who only want to *remember* write well and late. People who only want to *think* leave notes nobody else can follow. The document that repays the effort is written for the middle job, and the other two come along with it. Recording each choice, with its date and reason, belongs to [aula:adr].

## A genre, not a template
In 1992, JoAnne Yates and Wanda Orlikowski proposed looking at workplace texts as **genres**: the memo, the proposal and the meeting are recognisable forms, similar in substance and shape, that a community uses in situations that keep coming back. Genres change through the interplay between custom and what each person does [@yates1992].

The idea sounds academic and settles a very practical puzzle: why does copying another company's document template so often go wrong? Because the template is the shell of the genre. What makes the text work is the agreement around it: everyone knows it is a proposal, that comments are expected, that "I don't know" is an accepted answer and that someone will decide on a given date. A team can import the section headings in five minutes. The agreement takes months, and no file contains it.

Four communities developed versions of this genre without consulting one another.

| tradition | who reads | what the text forces | typical failure |
|---|---|---|---|
| design document, in software companies [@ubl2020] | colleagues and experienced people | trade-offs between options | turning into an implementation manual |
| Amazon's narrative memo [@bezos2017] | whoever is in the room, in silence, at the start | reasoning in full sentences | rewarding good writers |
| public proposal for a protocol or a language | anyone affected | an answer to the objections | endless discussion |
| preliminary technical study, in Brazilian public procurement [@lei14133, art. 18] | auditors, lawyers, suppliers | problem, estimates and conclusion | filling it in to comply |

The third row was covered in [aula:adr]. The fourth deserves a pause. The Brazilian procurement act asks the study to set out the problem to be solved and its best solution, so that people can judge whether the contract is viable [@lei14133, art. 18, § 1º]. It is this lesson's definition in legal language, with one difference: there the document is compulsory, and so Brazil became a good place to watch what happens to a genre when it stops being a choice. The part on what goes wrong returns to this.

Malte Ubl, who described Google's practice, sums up rule number one like this: write in whatever form makes most sense for that project [@ubl2020]. Tom Manshreck, in the same company's engineering book, adds the criterion: a design document may need to **persuade the people who decide**, while a tutorial has to instruct someone who has never seen the system [@manshreck2020]. The audience defines the form. A single template for every case defines only the filling-in.

## It works because it is incomplete
Boris Ewenstein and Jennifer Whyte followed an architecture practice, the kind that designs buildings, through the concept stage of one project. They wanted to understand what drawings **do** in meetings. They started from two ideas in the sociology of science [@ewenstein2009, p. 7-11 of the manuscript].

The first is the **boundary object**: something stable enough for different groups to work together without having to think alike. A floor plan that the engineer, the fire officer and the client each read in their own way is an example.

The second is the **epistemic object**, a thing still being discovered. It is defined as much by what it lacks as by what it is. Its incompleteness raises questions, the answer changes the object, and the change opens new questions. The authors saw the drawings in that project behave this way: a scribbled sketch showed its own gap and handed the question back to the person drawing [@ewenstein2009, p. 24 and 30 of the manuscript].

A design document needs to be both, **at different moments**. At the start it is a question in the form of a text, and the best sign of health is that it changes every week. At the end it is an agreement, and has to stop moving so that five teams can lean on it. Many quarrels about documents come from not saying which moment you are in. One person treats the draft as a contract and demands consistency. Another treats the contract as a draft and changes what had been agreed.

A one-word field settles it: **draft**, **under discussion**, **approved** or **abandoned**, with a date. What to do when an approved text has to change is the lesson [aula:versaodesign].

The "open questions" section, which the first pass presented as a list of doubts, gains another weight here. It is the engine. **A document with no question in it is not complete: it has stopped, or it is hiding where it still moves.**

## Neighbours that share the same file
- **A requirement** says what the world needs. The design says how to meet it. When the two mix, the preferred solution slips in disguised as a need: "the system must use a queue".
- **A specification** is the text the implementation has to obey. A design document may produce one, and it is usually longer and drier.
- **A plan** says in what order to do things and how to prove each piece. That is the next lesson, [aula:partesplano].
- **A decision memo** asks for a yes or a no from whoever holds the money. Writing for that audience is in [aula:escrever].
- **An implementation manual** tells the steps. Ubl gives the test: if the text says "this is how we will do it", with no trade-offs, no alternatives and no explanation of the choice, it would probably have been better to write the program straight away [@ubl2020].

The last neighbour is the commonest impostor, because it takes work, runs long and looks serious. To recognise it, look for a sentence that a competent person could disagree with. If there is none, there is no design in there.

# imagine
## What the sketch shows and what it hides
**Where it is right.** On paper, the forgotten fire door costs an eraser. The sketch is cheap to correct because nothing leans on it yet. That is the same reason a design document is worth more in the second week than in the tenth.

**Where it misleads.** At the school meeting, anyone can see the door. It has a shape, a size and a place. Most flaws in a system have no shape: "what happens when the network drops in the middle of a sale" does not appear on the drawing as a rectangle covered in paint. Whoever reads a design document has to **search**, and searching is a different job from looking. That is why reading needs questions, and not an invitation to "have a look".

It misleads in another way too. The sketch of a mural already looks like a mural. A well laid out document, with handsome drawings, looks like a system. The finish gives the feeling that the time for changes is over.

**What it hides.** The story does not say who went to the parents' meeting. The person who knew about the door was there by luck. If the caretaker, who checks the fire exit every week, was not invited, the mural covers the door with the approval of everyone present. **A sketch is corrected only by the people who see it.**

# preveja
## Everyone thinks they can explain their own system
Ask someone on the team to rate from 1 to 7 how well they understand the system they are about to build. Then ask them to write, step by step, what happens when two people buy the same slot. Ask for the rating again. The safe prediction is that it will fall.

Leonid Rozenblit and Frank Keil did this with everyday objects: a zip, a flush toilet, a lock, a quartz watch. Sixteen graduate students at Yale gave a rating, tried to write a detailed causal explanation and gave another rating. Nearly all of them marked themselves down, and several said they were surprised at how little they knew. The effect came back with undergraduates, at another, less selective university and with other objects [@rozenblit2002]. The authors called it the **illusion of explanatory depth**.

The most interesting detail is in the comparisons. The fall was large for how things work, much smaller for facts and stories, and did not appear for procedures, such as the steps of a recipe [@rozenblit2002]. The explanation they offer combines four reasons. We see the parts and mistake seeing for knowing. We understand the upper floor, "the brake stops the car", and assume we understand the one below. An explanation has no clear end, so it is hard to check whether it is complete. And we are hardly ever made to give one.

Swap "lock" for "keeping the website and the door in step" and the four reasons still stand. Out of this comes the first prediction of the lesson: **the person who gains most from a design document is usually the one who writes it, and the gain shows up in the sentence that will not come.** That is what happened to Leah on the first day, in the part "Watch it unfold".

::: limite How far this goes
These are physical objects, ratings people gave themselves and small groups in each study. Nobody there designed software. The leap to design documents is this lesson's inference. It has one consolation: you can test it with your own team in twenty minutes, with exercise 2.
:::

There is an awkward corollary. The illusion did not appear for procedures. Someone who writes an implementation manual, "first create the table, then the route", may finish as confident as they started, because they list steps and never have to explain why the thing works. **If the text has not shaken any of the writer's certainties, it may have described what to do and skipped how it works.**

## Writing makes you think, with a modest effect
"Writing is thinking" belongs on a poster. Is there a measurement? There is a neighbouring one. Steve Graham, Sharlene Kiuhara and Meade MacKay gathered 56 experiments in which schoolchildren wrote about the content of science, social studies and mathematics. Those who wrote learned more, with an effect size of 0.30, similar in all three subjects and at every age [@graham2020].

An effect of 0.30 is real and small. In plain terms, assuming normal curves: the median person in the writing group ended up above about 62% of the other group. That is no revelation. It is a nudge that pays when the cost is low and mistakes are dear. These are also children and teenagers learning settled material, not professionals deciding what nobody knows. Use the number as a sign of direction.

## More readers do not mean more problems found
The second prediction that fails is about quantity. It looks obvious that four people find more than two. Adam Porter, Harvey Siy, Carol Toman and Lawrence Votta put the idea to the test inside a real project, at Lucent, for 18 months. Each piece of code was assigned at random to teams of one, two or four people, in one or two sessions, with the reviewers also drawn at random from 11 experienced professionals [@porter1997, p. 329].

The result went against the handbooks of the time. One person found less than two. **Two found as much as four.** Splitting a group of four into two pairs did not help either [@porter1997, p. 338 and 342]. Why? The team looked inside. Individual findings hardly ever overlapped, as expected. But the gain from the meeting did not grow with the group, and larger groups **discarded** more observations in the discussion, some of them possibly true [@porter1997, p. 339].

Another number from the same study deserves a place on the wall. Of everything people noted while reading alone, about half was a false alarm, between 35% and 40% was style and maintenance, and only 13% were defects that would compromise how the system worked [@porter1997, p. 342].

The study is about code, in a single project, at a single company, and the authors ask others to repeat it [@porter1997, p. 343]. A design document has one more reason to bring people in: it crosses teams. Lucent itself, at another site, said so in its rules. For documents affecting several teams it invited representatives of all of them, even knowing they were not needed to find defects, because there the aim was also to align [@laitenberger2001, p. 2].

The two things fit together, as long as you separate the reason for the invitation:

| why the person is on the list | how many | what is expected of them |
|---|---|---|
| to find problems | two or three, with different knowledge | written answers, with a deadline |
| to be affected by the change | one per affected team | say what breaks on their side |
| to be kept informed | as many as you like | nothing |

The third row prevents a common mistake: counting eighteen names on the mailing list and concluding that eighteen people reviewed.

## The first solution on paper takes up the room of the others
A draft brings a proposal. From then on, readers comment on **that** proposal. What is lost?

Ut Na Sio, Kenneth Kotovsky and Jonathan Cagan gathered 43 studies of what happens when people are given an example before they design. The abstract of the meta-analysis carries a double-edged result. With the example in front of them, people produced more ideas resembling it and explored fewer categories. The ideas, however, were more novel, and the benefit grew when the examples were few and uncommon [@sio2015].

Take this to the order of reading. If the person who understands operations best receives the finished proposal first, they will improve it, not offer another. When the missing option matters more than the polish of the existing one, send only the problem and the "today" section first, ask for a solution in five lines, and show the proposal afterwards. It costs a day. It is cheap at the start and useless at the end.

The inference is ours: the studies deal with short design tasks, with examples supplied by the researchers, and not with documents inside a company.

## What is missing follows a pattern
The third prediction is about the kind of flaw. Ask a team where its document is weak, and you will hear "it lacks technical detail". Antony Tang and Man Lau examined the design of three real systems: one in manufacturing, being tested; one for managing engineering knowledge, under construction; and one for travel, already running for years. Two of the three had been through an architecture review. They linked every requirement to every problem and every solution, and asked whether the link made sense. The architects confirmed 31 new problems [@tang2014, p. 96-98].

Each problem could come from more than one failure of reasoning. There were 90 occurrences, of eight kinds [@tang2014, p. 98].

```svg alt="Bars for eight kinds of reasoning failure: context 18, consequence 13, need and solution 12, problem 12, solutions 10, need 9, alternative 9, needs in conflict 7" legenda="Occurrences in three real systems, from Tang and Lau. In yellow, the most common. In red, the three that more technical detail does not fix."
<svg viewBox="0 0 400 380" font-family="system-ui"><rect width="400" height="380" fill="#0f1419"/><text x="14" y="27" font-size="15" text-anchor="start" fill="#e6edf3">context missing or ambiguous</text><rect x="14" y="33" width="324" height="14" rx="3" fill="#facc15"/><text x="346" y="46" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">18</text><text x="14" y="70" font-size="15" text-anchor="start" fill="#e6edf3">consequence ignored</text><rect x="14" y="76" width="234" height="14" rx="3" fill="#fb8b8b"/><text x="256" y="89" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">13</text><text x="14" y="113" font-size="15" text-anchor="start" fill="#e6edf3">need in conflict with the solution</text><rect x="14" y="119" width="216" height="14" rx="3" fill="#6aaeff"/><text x="238" y="132" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">12</text><text x="14" y="156" font-size="15" text-anchor="start" fill="#e6edf3">problem missing or ambiguous</text><rect x="14" y="162" width="216" height="14" rx="3" fill="#fb8b8b"/><text x="238" y="175" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">12</text><text x="14" y="199" font-size="15" text-anchor="start" fill="#e6edf3">solutions in conflict</text><rect x="14" y="205" width="180" height="14" rx="3" fill="#6aaeff"/><text x="202" y="218" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">10</text><text x="14" y="242" font-size="15" text-anchor="start" fill="#e6edf3">need missing or ambiguous</text><rect x="14" y="248" width="162" height="14" rx="3" fill="#6aaeff"/><text x="184" y="261" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">9</text><text x="14" y="285" font-size="15" text-anchor="start" fill="#e6edf3">no alternative</text><rect x="14" y="291" width="162" height="14" rx="3" fill="#fb8b8b"/><text x="184" y="304" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">9</text><text x="14" y="328" font-size="15" text-anchor="start" fill="#e6edf3">needs in conflict</text><rect x="14" y="334" width="126" height="14" rx="3" fill="#6aaeff"/><text x="148" y="347" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">7</text><text x="386" y="370" font-size="15" text-anchor="end" fill="#fb8b8b">red: 34 of the 90</text></svg>
```

First place goes to **context that was missing or ambiguous**, with a fifth of the total. One example from the study: a screen had a selection list with more than 300 items, and nobody had noted that the component in the package they were using showed only 20 at a time. Someone knew it. It was not next to the decision that depended on it [@tang2014, p. 96-97].

Notice the three red bars too. A solution with no clear problem, the lack of an alternative and an ignored consequence add up to 34 of the 90, more than a third. **None of them is fixed with more technical detail.** They are fixed with three questions: what problem does this solve, what else could be done, and what gets worse.

::: limite How to read these numbers
There are three systems, and the people who looked for the flaws were the team that created the method. In the engineering case, some of the suspicions could not even be confirmed, because the architects had left the company. The study does not compare the method with another way of reviewing [@tang2014, p. 96 and 99]. Read the proportions as a map of where to look first.
:::

A secondary result is a comfort to beginners. The people who found the problems knew the domain less well than the systems' architects [@tang2014, p. 98]. Asking "why is this here?" methodically paid better than knowing the answer beforehand.

# rodar
## When a question should hold up the work
The museum's case separates questions that block from those that do not, and it looks like common sense. We can do better: write down the sum that common sense is doing, and find out where it goes wrong.

A question will take $T$ days to answer. There are two courses of action. **Waiting** costs $v$ per day of delay. **Starting now** takes a risk. With probability $p$, the answer goes against what the team assumed. In that case a fraction $f$ of the work done in those days is lost, at a cost of $c$ per day, and a fixed amount $K$ is paid to undo what has already left the table: data stored, contracts, printed screens.

::: teorema The waiting limit of a question
If only expected cost matters, starting now is better when
$$ p\,(f\,c\,T + K) \;<\; v\,T. $$
When $v > p f c$, this is equivalent to $T > T^*$, with
$$ T^* = \frac{p\,K}{v - p\,f\,c}. $$
When $v \le p f c$ and $K > 0$, waiting is always better.
:::

::: demonstracao
Waiting costs $vT$ for certain. Starting costs $p(fcT + K)$ on average, because the loss happens only with probability $p$. The first inequality compares the two. Moving the terms in $T$ to one side gives $pK < (v - pfc)\,T$. If $v - pfc > 0$, dividing by it keeps the direction and gives $T > T^*$. If $v - pfc \le 0$, the right-hand side is never positive and $pK > 0$, so the inequality never holds.
:::

Read the result slowly, because it goes against a habit. Holding up the work makes sense for the questions that are **quick** to answer. When the answer takes long, the delay ends up costing more than the risk. Many teams do the opposite: they press on through questions that a phone call would settle, "so as not to stop", and spend weeks waiting for a committee over something that could be undone in an afternoon.

The formula also says that **$K$ is the term in charge**. With no fixed cost of undoing, $T^* = 0$, and hardly any question holds anything up. What turns a question into a blocker is having a consequence that leaves the team's control.

Go back to the museum's questions, with invented values in working days. A day of delay costs 1, and so does a day of work: $v = c = 1$. For each question, the chance that the answer goes against the team is 50%.

Children's names: the answer takes 5 days, 60% of the work would be lost, and undoing costs a fixed 12 days. Waiting costs 5. Starting costs, on average, 0.5 × (0.6 × 5 + 12) = 7.5. The limit is 0.5 × 12 ÷ (1 − 0.5 × 0.6) = 6 ÷ 0.7 = 8.6 days. The three questions, with the same sum:

| question | answer in | share lost | fixed cost | waiting costs | starting costs | limit | what to do |
|---|---|---|---|---|---|---|---|
| children's names | 5 days | 60% | 12 | 5 | 7.50 | 8.6 days | hold |
| network access | 3 days | 90% | 5 | 3 | 3.85 | 4.5 days | hold |
| cancelling groups | 10 days | 10% | 1 | 10 | 1.00 | 0.5 days | carry on |

The table gives back the classification of the first pass. Redo the second row on paper to check it. The limit column brings the news. If David said the answer about names would come only in three weeks, the question would cross the limit of 8.6 days, and the sum would say to start.

```svg alt="Two straight lines: the cost of waiting grows by one a day; that of starting begins at 6 and grows slowly; they cross at 8.6 days" legenda="The case of the children's names. Go up from the date of the answer and see which line is lower. To the left of the green dot, waiting costs less."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M52 24V212H388" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M52 212L377.5 41.5" stroke="#facc15" stroke-width="4"/><path d="M52 146L388 93" stroke="#6aaeff" stroke-width="4"/><path d="M232 118V212" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 5"/><circle cx="232" cy="118" r="7" fill="#34d399"/><text x="350.2" y="45.5" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">wait</text><text x="388" y="117.19999999999999" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">start now</text><text x="134" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">hold</text><text x="312" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">carry on</text><text x="52" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="157" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="262" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="367" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="231.99099999999999" y="250" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">8.6</text><text x="220" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">days until the answer</text></svg>
```

Here we have to stop and disagree with our own formula. Storing a child's name without knowing whether you may is not a loss in days. It is possible harm to someone else, and the sum has no column for that. **When the loss falls on someone who is not at the table, the question holds up the work, whatever the limit says.** In this case there is also a third course, which the formula cannot see and which is almost always the best: change the design so that the question stops mattering. That is what the museum did. If you store only the number of children, you can start without waiting for any answer about names.

## The three ways out of a question
The previous paragraph works as a rule. Faced with each open question that holds up the start, try these in order.

1. **Go round it.** Is there a design in which the answer makes no difference?
2. **Make the way back cheaper.** Can you start with the part that stays valid either way, or leave the doubtful piece behind something that can be swapped? That means shrinking $K$ and $f$. The lesson [aula:reversivel] deals with this.
3. **Hurry the answer.** Does the person who answers know that the work depends on them? Sometimes $T$ is large only because nobody told them.

Standing still is the fourth way. It is legitimate, and should be a written choice, with a date.

## Each round in a queue costs calendar time
A document goes through readings. Their order looks like a detail of organisation, and it is what weighs most on the deadline.

In the Lucent experiment, the median time between the request and the meeting was about ten days. In one of the arrangements tested, the second team read only after the first team's defects had been repaired. The median interval doubled, to twenty days, with no clear gain in defects found. There were only four cases, and the arrangement was dropped early because it took so long [@porter1997, p. 338 and 342]. The authors draw a larger lesson: small changes in a process can have a large effect on elapsed time, and there is no reliable way of predicting which.

The practical reading for a design document is to prefer rounds **in parallel**. Security, data, operations and customer service read in the same week, each with their own questions. A round in a queue is justified only when one person's answer changes the text another will read. In that case, the first question should be precisely the one that changes the text most.

## The model that promised more than reality delivered
Why did four people find as much as two? A simple model predicts the opposite, and it is worth seeing where it breaks.

Suppose each reader finds each problem with probability $q$, without influence from the others. A problem escapes only if it escapes everyone, which has a chance of $(1-q)^n$. The share found by $n$ people is $1 - (1-q)^n$. With $q = 0.3$, an invented number:

| readers | share found | gain from the last |
|---|---|---|
| 1 | 30% | 30 points |
| 2 | 51% | 21 points |
| 3 | 66% | 15 points |
| 4 | 76% | 10 points |
| 8 | 94% | 2 points |

The model already teaches that each extra person yields less. Even so, it promises a jump from 51% to 76% between two and four. Porter and colleagues saw no jump at all. The individual notes hardly overlapped, so the start of the sum was right. The loss came later, in the meeting, where larger groups discarded more [@porter1997, p. 339].

The consequence changes what you repair. **If the loss happens when the notes are put together, more people will not help: what helps is not losing what has already been found.** Merge the notes in writing before talking, and demand a written reason for discarding any of them. The wrong model was more useful than a right one would have been, because it showed at which stage to look.

## Can you estimate what nobody has found?
Two people read the museum's document without talking to each other. Iara noted 8 problems. Beth noted 6. Four appear on both lists. The numbers are invented. How many are left?

The capture and recapture technique, created for counting animals, gives a guess. If Beth found 4 of Iara's 8 problems, she finds about half. If her 6 are half, the total is close to $8 \times 6 / 4 = 12$. Together, the lists hold 10 different problems. About 2 would be missing. The sum and its precautions are in [aula:mamensageiro].

Software engineering tried this idea for years in inspections. The frankness of people who tried it in practice is worth having: Porter and colleagues report that statistical methods for estimating how many defects the original contained **did not work** in their project [@porter1997, p. 341]. The assumptions are hard. The readings have to be independent, and every problem equally visible. In a document, two colleagues on the same team miss the same things for the same reason.

So use the overlap, and not the total. **Nearly identical lists suggest that both people looked at the same place.** Lists with nothing in common suggest that there is a lot left to find, or that each person read with a different question, which is what you want. Either way, the next reader should be someone who does not resemble the previous ones.

# linhas
## The summary is a request
Line 1 has what is wanted and by when. It lacks a word that many documents forget: **what is expected of the reader**. "I ask for approval of the single schedule", "I ask someone to find the mistake in the network section" and "this is for information only" produce three different readings of the same text.

A good opening fits in four sentences: the problem, with a number; the proposal; what it costs or makes worse; the request, with a date. Write it last, when you already know the answer. People who read only the beginning, and there will be many, will have read an honest version.

## Today's system needs a measurement and a witness
Line 2 brings "a 40-minute queue on Saturdays". The number does two jobs. It justifies the work and, later, lets you say whether it succeeded. A document that starts with "the current process is inefficient" does neither.

A number about today asks for three companions: how it was measured, over what period and by whom. "Forty minutes, measured by the door staff on four Saturdays in March" can be challenged. "Forty minutes" can only be repeated.

There is a second risk in this part, a more treacherous one: describing the system as it ought to be. On paper, the notebook at the door has one line per group. In practice it has arrows, scribbles and a colour code that only two people understand. Whoever describes the official version designs for a world that does not exist. Ask the people who use the system to read this section before all the others, with one question: "what is written here that does not happen?".

## Write the proposal at a level where someone can refuse it
"A single schedule for the website and the door" is a sentence you can disagree with. That is the right size to start. Below that, each detail goes in only if it helps someone say no.

Ubl gives examples of what is usually surplus: complete interface and database definitions copied into the text are long, carry unnecessary detail and go out of date fast. What matters is the part tied to the project's trade-offs. Code hardly ever belongs, except when the algorithm is new. A prototype goes in as a link, because "I tried it and it works" is among the best arguments for a design [@ubl2020].

Three questions help to get the level right:

1. **What changes for whom?** One line for each audience: the people buying, the people at the door, the people who maintain it.
2. **What happens when it goes wrong?** Network down, two people in the same second, a group that does not turn up. The part "Predict" explained why this is the section where the writing gets stuck.
3. **What does the proposal make impossible or more expensive?** Every choice closes a door. Saying which one keeps someone from discovering it alone.

A figure with the people, the system and its neighbours saves a page of text. How to draw it is the lesson [aula:c4ctx].

## The rejections are still alive
Lines 4 and 5 reject two options with a reason. The anatomy of a good rejection is in [aula:adr]. There is a difference of timing that changes the tone. In an ADR, the rejected option is history. In a design document, it **can still win**. Readers have to be able to defend it, and for that they need to find its best version, with what is good about it.

Ubl treats this section as one of the most important, because it shows why the chosen option serves the goals better and answers the options the reader was about to suggest [@ubl2020].

Two options are almost always missing, and deserve a line each:

- **Do nothing.** What does another year of notebook cost? If nobody can answer, the work may not be urgent.
- **Do less.** Would a numbered ticket with a time on it, handed out at 9 a.m., solve half the queue? A small option that solves much of the problem is the strongest competitor of any project.

The goal and what stays out live here too, with a method of their own in [aula:naoescopo].

## What runs through every section
Some subjects have no natural section, and so they vanish. At Google, according to Manshreck, the document templates make authors consider points such as security, internationalisation, storage and privacy, and parts like these are usually read by specialists in each subject [@manshreck2020]. Ubl reports that projects need a privacy document of their own, with dedicated reviews [@ubl2020].

A short list, one line per item, already prevents the silence:

| subject | the question | at the museum |
|---|---|---|
| personal data | what do we store, what for and for how long? | the name of whoever books; only the number of children |
| security | who could abuse this, and how? | someone books 200 places and resells them |
| accessibility | who cannot use it? | people without a mobile; people using a screen reader |
| operations | who is woken when it stops, and what do they do? | the door uses the printed list; Chris restarts it |
| cost | how much a month, and what makes it grow? | to be settled, with an owner and a date |
| retirement | how do we switch this off five years from now? | export the schedule as a spreadsheet |

The children's case is a good example of a subject that belongs to no technical section. The Brazilian data protection act has an article only for the data of children and adolescents, which orders them to be handled in the young person's best interest [@lgpd, art. 14]. Someone who asks "which fields does the table have?" never gets there. Someone who asks "what do we store, and what for?" does. How to take this into a design is in [aula:lgpd], and a concrete doubt is one for whoever looks after data protection in the organisation.

## An open question has six parts
The first pass asked for four: the question, the person, the deadline and whether it blocks the start. Expensive questions need two more.

| part | example |
|---|---|
| a question that admits an answer | may we store children's names on school visits? |
| why it matters | it changes the shape of the booking and what is printed at the door |
| who answers | David, one person, and not "legal" |
| by when | the 15th |
| what it blocks | the start, the launch or nothing |
| **what we shall do if nobody answers** | store only the number of children |

The last row changes the conversation. A question with no default answer turns silence into a blockage. With a default answer, silence becomes a decision known in advance, and anyone who dislikes it has a reason to reply in time. As the default, choose the option that best protects the people who are not in the room, and not the one most convenient for the team.

The fifth row has gained a degree as well. "Blocks the launch, not the start" is the commonest situation, and people who know only yes and no end up classing everything as yes.

## Number the choices and say where each one came from
The museum's draft came back with one sentence from Ivo, at the door: "I do not like it, this will not work". Leah cannot answer, because she does not know what he is talking about.

In the author's practice, each choice in the document gets a **short number** and a **mark of origin**. There are three marks: *confirmed*, with the source; *deduced*, with the reasoning; and *decided here*. The third is the one most often missing. Without it, a choice made by the writer travels as though it were a fact about the world, and nobody notices that they could have disagreed.

| no. | what the text states | origin |
|---|---|---|
| 1 | half the visitors buy at the door | confirmed: February sales |
| 2 | people who buy at the door will accept choosing a time | deduced: many already come back later |
| 3 | a booking holds the place for 10 minutes | decided here |
| 4 | the notebook is retired at the launch | decided here |

Leah sends the table and asks: "which number?". Ivo answers: "number 4". The other three rows move on, and the conversation now fits on one line.

### Ivo's objection has two halves
"If the power goes, the screen is no use," he says. The printed list already answers that. Leah could stop there and win. Instead she asks: "what does the notebook do that the list does not?". Ivo shows her a green arrow: a group that needs the ramp. It is on every page, and the document has not one line about a ramp. It was a fact, and only he had it.

The other half comes out at the end: "today everyone asks me. After this I shall be pressing a button". Notice what each of them is protecting. Ivo wants to go on deciding what happens at the door. Leah wants to end the two separate controls, which cause the queue. Neither wants to get in the way. It would be a mistake to hear only the fear and throw out the ramp. It would also be a mistake to pretend that the ramp is the whole subject.

Three answers were reasonable:

- **Keep number 4 and record the objection.** Work starts now. The ramp becomes a surprise in May.
- **Leave the notebook beside the screen for a month.** Ivo is reassured. The two controls return, and with them the chance of selling the same place twice.
- **Move the notebook's marks into the schedule.** Number 4 stands. The schedule gains a field for notes, and Ivo decides which notes exist.

Leah proposed the third. It costs a week, and the document says: "door notes: list defined by Ivo". She also said the bad part aloud: "the notebook goes, and that changes your day". Hiding the loss in order to win the yes would have been manipulation.

The community that writes the internet's standards has a text on this kind of conversation. An objection has to be **answered**, and not always accommodated. And someone who says "do what you want", out of tiredness, has not agreed: the objection is still open [@rfc7282, sections 2 and 3]. This is the experience of one technical community, and not an experiment. The text does not measure whether it decides better this way.

### The dated snapshot and the days that are not ordinary
Two small parts complete the document, also in the author's practice. The first comes right after the request and shows the situation in three lists. "**Snapshot of 9 March.** *Ready:* measurement of the queue. *Waiting for someone else:* Marlene, on the places kept for a network failure; blocks only the launch. *Next step:* Saturday's rehearsal at the door." The snapshot is redone when a fact changes. The date tells you whether it has aged.

The second is a table of what happens outside the ordinary day, with a person on every row.

| what happens | response | who acts |
|---|---|---|
| the network fails on a Saturday | the printed list holds | Ivo |
| two schools arrive for the same time | the second goes in at the next one | Marlene |
| the printer fails at 8 a.m. | ? | ? |

The last row is the reason for the table. Chris does not work on Saturdays, and nobody had noticed. The proposal template of the Kubernetes project asks for something similar: for each known failure, how to detect it, how to contain the damage, which logs help and whether there is a test [@kep, section Troubleshooting].

::: exercicio Answer a vague comment in writing
Someone respected writes on your document: "this design is naive". Answer in up to three sentences. Then say what you would do if they did not reply.
:::
::: solucao
One possible answer: "Thank you for reading it. Which of the choices would you change, by number? If it is something missing, tell me the case in which it shows up". If silence follows, go to the person once, in private, and record it: "comment of 9 March with no choice pointed out; I asked on the 11th".

**Marking, from 0 to 5.** Does not get defensive or return the irony (1). Asks for one particular choice (2). Leaves room for something missing, and not only for what is written (1). Says what silence will mean (1).
:::

**One step up.** A principal looks at the whole: three objections from the same area, on different numbers, often speak of a single loss. A director would ask who told the door staff that their work is going to change, and whether it was someone with the power to negotiate that change.

## Twelve labs and one document: what changes when a principal writes it
The museum had one front desk and one author. Now the document crosses sites that do not take orders from its author. The case is fictional, with invented numbers, and in this lesson it runs from the request to the result. It continues in [aula:visoesconjunto], with the drawings, and in [aula:versaodesign], with the versions.

The Barro Bom Network has twelve laboratories that analyse soil. A farmer hands over a packet of earth at the front desk. The bench measures it. The lab issues a **report**, the signed sheet that says what that soil lacks. Each laboratory has its own spreadsheet and starts its numbering again from 1. A report takes 19 days. In one year, seven went out describing someone else's soil.

Cremilda, director of operations, asks Otacília, a principal: "I want all twelve labs in a single system, and I want to announce it at the fair". Otacília has no authority over any lab. Odilon, the programme manager, has four people to build it. Aparício looks after the bench at lab 7, in the hills, and nobody has listened to him yet.

```svg alt="Flow from top to bottom: front desk, sample record, report and farmer; the bench, at the side, creates the code and sends the reading to the record" legenda="The whole on one page. Read from top to bottom. The green box is the only new piece; the others already exist."
<svg viewBox="0 0 400 374" font-family="system-ui"><rect width="400" height="374" fill="#0f1419"/><rect x="14" y="14" width="270" height="62" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 31.0) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="64" y="41.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Front desk</text><text x="64" y="61.0" font-size="15" text-anchor="start" fill="#d3dde8">takes the soil, writes the name</text><rect x="14" y="108" width="270" height="62" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 125.0) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="64" y="135.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Sample record</text><text x="64" y="155.0" font-size="15" text-anchor="start" fill="#d3dde8">a single one for all twelve labs</text><rect x="14" y="202" width="270" height="62" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(26 219.0) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="64" y="229.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Report</text><text x="64" y="249.0" font-size="15" text-anchor="start" fill="#d3dde8">comes from the record, signed</text><rect x="14" y="296" width="270" height="62" rx="10" fill="#3d2036" stroke="#f472b6" stroke-width="2"/><g transform="translate(26 313.0) scale(1.17)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="64" y="323.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Farmer</text><text x="64" y="343.0" font-size="15" text-anchor="start" fill="#d3dde8">decides what to plant</text><path d="M150 76V98" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 108l-6 -11h12z" fill="#94a3b8"/><text x="164" y="97" font-size="15" text-anchor="start" fill="#a9b7c6">hands over</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M150 76V108"/></circle><path d="M150 170V192" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 202l-6 -11h12z" fill="#94a3b8"/><text x="164" y="191" font-size="15" text-anchor="start" fill="#a9b7c6">feeds</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.5s" repeatCount="indefinite" path="M150 170V202"/></circle><path d="M150 264V286" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 296l-6 -11h12z" fill="#94a3b8"/><text x="164" y="285" font-size="15" text-anchor="start" fill="#a9b7c6">reaches</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.0s" repeatCount="indefinite" path="M150 264V296"/></circle><rect x="306" y="108" width="82" height="62" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><g transform="translate(335 113) scale(1.05)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="347" y="160" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Bench</text><path d="M306 139H295" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M284 139l11 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M306 139H284"/></circle><text x="347" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">creates code,</text><text x="347" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">sends value</text></svg>
```

Notice the size of the request and the size of what is new. "A single system" sounds like replacing everything. The drawing shows **one** new piece. Saying so early changes the conversation with anyone who is afraid of losing their bench.

**In one sentence:** at principal level, the document has to convince people who can say no, and the first thing it should show is what stays the same.

## The first screen frees the people who need not read
Twelve people receive the document. If they all think they must review everything, eleven will read it lightly, and the hard part will have no reader at all.

In the author's practice, the page opens with a six-line **reading card**: what it is for, who wrote it, who reviews **what**, what state it is in, where to disagree and what the marks mean. The line most often forgotten comes right below: **from whom nothing is asked**.

| role | what is asked | by |
|---|---|---|
| director of operations | choose on the four decisions on page 4 | 16 March |
| hill lab bench | say what page 2 gets wrong | 13 March |
| personal data | check who sees the farmer's name | 13 March |
| purchasing, communications, the ten other labs | **nothing now**; comment only if page 3 touches your work | no deadline |

**Why it works.** "Nothing now" is a gift to a busy person. It also proves that someone thought about them. The international standard for architecture description asks for something similar: identify the interested people and the concerns of each. It appears as a checklist in Ademir Costa Júnior's dissertation [@costajunior2020, p. 50-51]. The "nothing" line is the author's addition.

**The price.** These are lines that come before the news. If they fill more than one screen, they have become a form.

**When not to use it.** In a text for three colleagues at the same table. Say it aloud.

One caution: "nothing is asked" does not mean "you may not speak". A lab forgotten on the last line of the table may be the very one that knows about the problem. That is why the sentence ends with an invitation, and not with a full stop.

The card speaks of **roles**. A single line, at the end of the page, says who holds each role today. When Odilon moves to another area, one line changes, and nobody spends two years chasing a person who has left. The lesson [aula:papeis] takes this up at leisure.

## Four piles, and the room debates one
Otacília's draft has 18 numbered choices. If all 18 enter the meeting with the same weight, the first half hour goes on the colour of the app.

The practice is to sort the choices into four piles before booking the room.

```svg alt="Four piles: 5 choices already decided, 6 by rule, 4 made by this design and 3 set aside" legenda="Each small bar is a numbered choice in the document. Only the yellow band uses up meeting time."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><rect x="12" y="12" width="376" height="66" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><g transform="translate(24 31) scale(1.17)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="64" y="40" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">already decided</text><text x="64" y="61" font-size="15" text-anchor="start" fill="#d3dde8">by whom, on what day</text><rect x="252" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="269" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="286" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="303" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="320" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><text x="378" y="52" font-size="20" text-anchor="end" fill="#94a3b8" font-weight="700">5</text><rect x="12" y="88" width="376" height="66" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 107) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21h-9a3 3 0 0 1 -3 -3v-1h10v2a2 2 0 0 0 4 0v-14a2 2 0 1 1 2 2h-2m2 -4h-11a3 3 0 0 0 -3 3v11" /><path d="M9 7l4 0" /><path d="M9 11l4 0" /></g><text x="64" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">a rule decides</text><text x="64" y="137" font-size="15" text-anchor="start" fill="#d3dde8">which rule</text><rect x="252" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="269" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="286" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="303" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="320" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="337" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><text x="378" y="128" font-size="20" text-anchor="end" fill="#6aaeff" font-weight="700">6</text><rect x="12" y="164" width="376" height="66" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(24 183) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="64" y="192" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">this design decides</text><text x="64" y="213" font-size="15" text-anchor="start" fill="#d3dde8">the room debates this</text><rect x="252" y="181" width="12" height="32" rx="3" fill="#facc15"/><rect x="269" y="181" width="12" height="32" rx="3" fill="#facc15"/><rect x="286" y="181" width="12" height="32" rx="3" fill="#facc15"/><rect x="303" y="181" width="12" height="32" rx="3" fill="#facc15"/><text x="378" y="204" font-size="20" text-anchor="end" fill="#facc15" font-weight="700">4</text><rect x="12" y="240" width="376" height="66" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(24 259) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="64" y="268" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">set aside</text><text x="64" y="289" font-size="15" text-anchor="start" fill="#d3dde8">what would bring it back</text><rect x="252" y="257" width="12" height="32" rx="3" fill="#c084fc"/><rect x="269" y="257" width="12" height="32" rx="3" fill="#c084fc"/><rect x="286" y="257" width="12" height="32" rx="3" fill="#c084fc"/><text x="378" y="280" font-size="20" text-anchor="end" fill="#c084fc" font-weight="700">3</text><rect class="move" x="8" y="160" width="384" height="74" rx="12" fill="none" stroke="#facc15" stroke-width="3"><animate attributeName="stroke-opacity" values="0.15;1;0.15" dur="4s" repeatCount="indefinite"/></rect><text x="200" y="334" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">18 choices, 4 up for debate</text></svg>
```

| pile | example in the network | what must be written |
|---|---|---|
| already decided | each lab keeps the devices it has | by whom and on what day |
| a rule decides | only the qualified person signs the report | which rule |
| this design decides | the sample code is born at the bench | the options and what each makes worse |
| set aside | automatic fertiliser advice | what would bring it back |

**Why it works.** The yellow pile says where the room has power. The mark of origin you saw at the museum, *confirmed*, *deduced* or *decided here*, speaks of one **fact** at a time. The pile speaks of the **meeting**: which choices can still change today.

**The price.** It takes work to find the date and the author of the five already decided. This is also the weak point of the practice. To put something on the grey pile is to say "this is not up for debate", and whoever builds the piles gains that power. The scene in the room, in the part about what goes wrong, shows what happens when the pile is wrong.

**When not to use it.** In a design with three choices. The numbered list is enough.

**In one sentence:** if every choice looks open, the room reopens the wrong ones.

## Twenty-three questions went in, and twenty-three have a destination
Between the first draft and the version that goes to the room, doubts vanish. Some were answered. Others were deleted along with a paragraph, and come back on the eve of the launch.

The author closes each question in one of four places.

1. **The record answers.** It was already written somewhere. Paste the source next to it.
2. **A rule settles it.** The organisation has already decided for everyone. Say which rule.
3. **It became an input.** Something is missing that another person delivers. Write who, by when and what holds until it arrives.
4. **It belongs to another design.** Give the address, and tell whoever looks after it.

At the end, add the four and compare with the total. Otacília noted 23 questions in two weeks of conversations.

```svg alt="Bands linking the origin of the 23 questions to where they ended: 9 answered by the record, 6 by a rule, 5 became inputs and 3 belong to another design" legenda="Width is quantity. Look at the bench: it is the source of three of the five inputs and of all the questions that belong to another design."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><path d="M96 44C160 44 160 44 214 44V80C160 80 160 80 96 80Z" fill="#34d399" fill-opacity="0.34"/><path d="M96 80C160 80 160 143 214 143V161C160 161 160 98 96 98Z" fill="#6aaeff" fill-opacity="0.34"/><path d="M96 98C160 98 160 215 214 215V224C160 224 160 107 96 107Z" fill="#fb8b8b" fill-opacity="0.34"/><path d="M96 125C160 125 160 80 214 80V107C160 107 160 152 96 152Z" fill="#34d399" fill-opacity="0.34"/><path d="M96 152C160 152 160 161 214 161V170C160 170 160 161 96 161Z" fill="#6aaeff" fill-opacity="0.34"/><path d="M96 161C160 161 160 224 214 224V251C160 251 160 188 96 188Z" fill="#fb8b8b" fill-opacity="0.34"/><path d="M96 188C160 188 160 278 214 278V305C160 305 160 215 96 215Z" fill="#94a3b8" fill-opacity="0.34"/><path d="M96 233C160 233 160 107 214 107V125C160 125 160 251 96 251Z" fill="#34d399" fill-opacity="0.34"/><path d="M96 251C160 251 160 170 214 170V197C160 197 160 278 96 278Z" fill="#6aaeff" fill-opacity="0.34"/><path d="M96 278C160 278 160 251 214 251V260C160 260 160 287 96 287Z" fill="#fb8b8b" fill-opacity="0.34"/><rect x="88" y="44" width="10" height="63" fill="#6aaeff"/><g transform="translate(14 49.5) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="4" y="91.5" font-size="15" text-anchor="start" fill="#e6edf3">desk 7</text><rect x="88" y="125" width="10" height="90" fill="#c084fc"/><g transform="translate(14 144.0) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="4" y="186.0" font-size="15" text-anchor="start" fill="#e6edf3">bench 10</text><rect x="88" y="233" width="10" height="54" fill="#facc15"/><g transform="translate(14 234.0) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="4" y="276.0" font-size="15" text-anchor="start" fill="#e6edf3">report 6</text><rect x="212" y="44" width="10" height="81" fill="#34d399"/><text x="230" y="83.5" font-size="18" text-anchor="start" fill="#34d399" font-weight="700">9</text><text x="230" y="101.5" font-size="15" text-anchor="start" fill="#e6edf3">the record answers</text><rect x="212" y="143" width="10" height="54" fill="#6aaeff"/><text x="230" y="169.0" font-size="18" text-anchor="start" fill="#6aaeff" font-weight="700">6</text><text x="230" y="187.0" font-size="15" text-anchor="start" fill="#e6edf3">a rule settles it</text><rect x="212" y="215" width="10" height="45" fill="#fb8b8b"/><text x="230" y="236.5" font-size="18" text-anchor="start" fill="#fb8b8b" font-weight="700">5</text><text x="230" y="254.5" font-size="15" text-anchor="start" fill="#e6edf3">became an input</text><rect x="212" y="278" width="10" height="27" fill="#94a3b8"/><text x="230" y="290.5" font-size="18" text-anchor="start" fill="#94a3b8" font-weight="700">3</text><text x="230" y="308.5" font-size="15" text-anchor="start" fill="#e6edf3">another design's</text><text x="10" y="26" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">23 questions</text><text x="390" y="26" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">23 destinations</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M96 62C160 62 160 62 214 62"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" begin="-1s" repeatCount="indefinite" path="M96 165C160 165 160 240 214 240"/></circle></svg>
```

The sum closes: 9 plus 6 plus 5 plus 3. The drawing shows something else, which the list did not. The bench accounts for 10 of the 23 questions and for 3 of the 5 inputs. The desk accounts for one. **What is still unknown lives at the bench**, and nobody from the bench had been called. Otacília went up to the hills that same week.

**The limit.** Closing on paper is not knowing. The input is still missing; it has only gained a name and a date. Until it arrives, choose a stopgap that **protects**, and not one that hurries: "without the list of devices, lab 7 does not join the first wave". The guess that lets you carry on is more comfortable and, when it is wrong, it lands on somebody.

**When not to use it.** With fewer than ten questions, a table serves better than the figure.

The part about the six lines of an open question, above, says how to write each one. Here the subject is the sum of the whole set. A doubt with no owner is the subject of [aula:resolvidorisco].

## A good design can be put on hold
Aparício sent Otacília a design of his own: the system would read the measurement and write the fertiliser advice by itself. It was two clear pages. The trouble is that nobody had asked for it. The agronomist at each lab does that sum by hand, in minutes.

There are two bad answers. Approving out of enthusiasm creates a piece with no owner. Filing it in silence teaches Aparício not to send the next one. The third is to write **on hold** on the first line, with the date, the reason, **the fact that wakes the design** and what will be counted until then.

```svg alt="Bars from March to June with 11, 9, 12 and 9 recommendations by hand, all far from the line at 30 that wakes the design" legenda="Four months counted: 41 requests, no month near the limit. Waiting has been right so far, and now there is proof."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="14" width="376" height="60" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 30.0) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="62" y="40.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">On hold since 9 March</text><text x="62" y="60.0" font-size="15" text-anchor="start" fill="#d3dde8">the design is good; the need is missing</text><text x="12" y="104" font-size="15" text-anchor="start" fill="#a9b7c6">Recommendations made by hand, per month</text><path d="M12 136.0H388" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="388" y="128.0" font-size="15" text-anchor="end" fill="#fb8b8b">30 in one month wakes the design</text><rect x="34" y="215.8" width="52" height="46.2" rx="4" fill="#c084fc"/><text x="60" y="207.8" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">11</text><text x="60" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">Mar</text><rect x="126" y="224.2" width="52" height="37.800000000000004" rx="4" fill="#c084fc"/><text x="152" y="216.2" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">9</text><text x="152" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">Apr</text><rect x="218" y="211.6" width="52" height="50.400000000000006" rx="4" fill="#c084fc"/><text x="244" y="203.6" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">12</text><text x="244" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">May</text><rect x="310" y="224.2" width="52" height="37.800000000000004" rx="4" fill="#c084fc"/><text x="336" y="216.2" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">9</text><text x="336" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">Jun</text><path d="M12 262H388" stroke="#94a3b8" stroke-width="2"/><g transform="translate(12 294) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="44" y="312" font-size="15" text-anchor="start" fill="#facc15">or one wrong report from a hand calculation</text><circle class="move" cx="24" cy="306" r="17" fill="none" stroke="#facc15" stroke-width="2"><animate attributeName="stroke-opacity" values="0;0.9;0" dur="4s" repeatCount="indefinite"/></circle></svg>
```

**Why it works.** While it waits, the design gathers evidence. If the need appears, the numbers are already there. If it does not, waiting was right and nobody had to win the argument.

**The price.** Somebody has to count. If nobody does, "on hold" is only a "no" without courage.

**When not to use it.** When the honest answer is no. Saying "on hold" to an idea that breaks a rule gives false hope.

Otacília telephoned before writing the sentence. "Your design is good, and today there is no need that would pay for it. I want you to look after the count, because you are the one who will notice first." Aparício did not like it. He agreed to count.

## How long the text should be
The right length is what the reader can finish with attention. Three references help, and none is a law.

- Ubl suggests 10 to 20 pages for a large project and 1 to 3 for an improvement. Far beyond that, it is better to split the problem [@ubl2020].
- At the Lucent site studied in 2001, the design documents reviewed had a median of 22.5 pages. The whole review took 4 to 14 hours added up over everyone, 2 to 8 of them in preparation, and found on average 0.58 defects per page [@laitenberger2001, p. 8-9].
- At Amazon, the memo has up to six pages. The company's 2017 letter to shareholders says that a great memo probably takes a week or more, and that people who expect to do it in a day or two end up frustrated [@bezos2017].

Put the three together and a budget appears. A 20-page document reviewed in earnest costs between half a day and almost two days of combined work. That is cheap beside months of building. It is expensive beside a three-day task, and in that case the one-page document, or none, is the right answer.

## Running prose or a template with sections?
The question divides teams, and there is an experiment. Neil Ernst and Martin Robillard gave 65 participants one of two versions of the architecture documentation of the same program: an essay in prose or a document structured in views. Then they asked them to answer questions of understanding [@ernst2023, p. 1].

The authors conclude that the format had no relevant association with the quality of the answers. What weighed most was **already knowing the program from the inside** [@ernst2023, p. 16]. For questions that asked people to apply or create something, they went to look for the answer in the source files, and not in the document [@ernst2023, p. 17].

It pays to open the tables, because they tell a less tidy story. In two of the three questions analysed, the interval for the effect of the structured document lies entirely below zero: from −1.78 to −0.30 in one and from −1.84 to −0.31 in the other [@ernst2023, p. 15]. Read literally, people who received the structure did slightly **worse** on them. At the same time, more people were comfortable finding their way around the structured document, 80% against 55% [@ernst2023, p. 18]. The authors treat the whole as the absence of a consistent pattern. Our reading is more modest than any slogan: liking a format and understanding better with it are separate things.

In Brazil, Leonardo Barreto compared two ways of documenting architecture in an agile setting, 4+1 and C4, in a master's dissertation at the Federal University of Amazonas. The abstract reports no significant difference in the correctness of the documentation, and that some views, such as the context view, were more useful at the start of development [@barreto2024].

Two studies, two comparisons of format, no winner. **Stop arguing about the template and spend the energy on who reads, with which question.** The sentence is this lesson's. What the studies say is that changing the format, on its own, showed no gain.

## Ask for an answer, not an opinion
"Any comments?" is the worst question you can put to a reader. It lets silence look like agreement. David Parnas describes the problem bluntly in a lecture on inspecting documents: it is less trouble to say "OK" than to look for a subtle error and report it, and in a group people relax, knowing that others are looking too [@parnas2005, p. 7].

His way out is called **active review**, developed in the 1980s with David Weiss. The author lists the properties the document should have and prepares, for each person, questions that force them to **use** the text in order to answer. Specialists receive questions in their speciality [@parnas2005, p. 6 and 10]. The difficulty changes sides: it now belongs to the person asking for the review, who has to think about what they want to know.

Does it work better? The Lucent experiment gives an indirect hint. Splitting reviewers into small teams, on its own, improved nothing. The authors conclude that, if methods such as active review are more effective, the improvement will not come from reorganising people, but from the **detection technique** they use [@porter1997, p. 342]. In other words: the gain, if there is one, is in the question.

| instead of asking | ask |
|---|---|
| "see if the network part is all right" | "the network goes down at 10.05, with 30 people queuing. Write what the door staff do, using only the text" |
| "check the security" | "try to book every slot in July without paying. What in the document stops you?" |
| "any questions about the data?" | "list the fields we shall store for a school visit" |
| "what do you think of the alternative?" | "defend our own app in three sentences" |

If the person cannot answer with the text in hand, the flaw is in the text. Nobody had to give an opinion, and the author received a fact.

## What really happens in a review meeting
Two pieces of research recorded, transcribed and counted what people said.

Patrick D'Astous and colleagues filmed seven review meetings on detailed design documents in a 19-week project with four engineers. The team's method told them to point out defects and **forbade** discussing solutions. The researchers counted the exchanges about the artefact [@dastous2004, p. 21-22 and 33-34 of the manuscript].

```svg alt="Bar in three parts: 41% getting to the same understanding, 38% assessing, 21% creating alternatives" legenda="Exchanges about the artefact in seven meetings, from D'Astous and others. Assessment, the reason for meeting, came second."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><rect x="16.0" y="16" width="147.9" height="52" rx="6" fill="#facc15"/><text x="91" y="49" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">41%</text><rect x="166.9" y="16" width="136.8" height="52" rx="6" fill="#6aaeff"/><text x="237" y="49" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">38%</text><rect x="306.7" y="16" width="74.3" height="52" rx="6" fill="#c084fc"/><text x="345" y="49" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">21%</text><rect x="16" y="87" width="16" height="16" rx="3" fill="#facc15"/><text x="42" y="100" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">getting to the same understanding</text><text x="42" y="118" font-size="15" text-anchor="start" fill="#b9c5d2">informing, supposing, confirming</text><rect x="16" y="123" width="16" height="16" rx="3" fill="#6aaeff"/><text x="42" y="136" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">assessing what is written</text><text x="42" y="154" font-size="15" text-anchor="start" fill="#b9c5d2">the official purpose of the meeting</text><rect x="16" y="159" width="16" height="16" rx="3" fill="#c084fc"/><text x="42" y="172" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">creating alternatives</text><text x="42" y="190" font-size="15" text-anchor="start" fill="#b9c5d2">forbidden by the team's method</text></svg>
```

The largest share went on finding out whether everyone understood the same thing. The authors call this **cognitive synchronisation**, and show that it usually comes before assessment: without a common picture of what is written, there is nothing to judge. And the ban did not work. A fifth of the exchanges went on developing alternatives, because saying "this would be better like that" is a way of justifying why something is bad. They consider it untenable to tell reviewers not to design [@dastous2004, p. 34 and 39-40 of the manuscript].

Judith Olson and colleagues analysed ten design meetings, in four projects at two organisations. Only 40% of the time was direct talk about the design. Clarifying ideas, an activity that mixes with the others, took a third [@olson1992].

The samples are small and old: one project in one study, four in the other. As they say the same thing by separate routes, three practical rules can be drawn:

1. **Synchronise beforehand.** Silent reading at the start, or comments handed in the day before. What you spend clarifying aloud with eight people costs eight times over.
2. **Open with understanding.** The first person to speak is a reader, telling in one minute what they understood. If they get it wrong, the first flaw has been found.
3. **Let the alternative appear and cut it short.** Note it, give it an owner and move on.

## Is the meeting necessary?
Votta studied inspections in the same industrial setting and concluded, in 1993, that meetings to collect defects yielded less than managers and developers believed and cost far more in calendar time. He proposed replacing them with conversations between two or three people or with written comments [@votta1993]. In a later study by the same group, almost a third of the defects appeared in the meeting. The authors record the conflict with the 5% of the earlier work and raise one explanation: Votta looked at design reviews, for which people may prepare better [@porter1997, p. 342].

At Lucent in Germany, observers saw few new defects emerge in meetings, although the people interviewed put looking for them near the top of their list of importance [@laitenberger2001, p. 3 and 7]. The company created a written-only review and restricted it to small, non-critical changes in documents already known. The reason is instructive: for the rest, it also needed **alignment** between people [@laitenberger2001, p. 11].

Meetings are poor at finding and good at agreeing. Find in writing, agree aloud, and call the meeting only for the points where the written answers disagreed.

# quebre
## Two stories about the same kind of document
The question hidden in the prose is a flaw in the text. There is a deeper flaw, in which the text is right, the right person reads it, the right objection is raised, and still nothing changes. Two cryptographic standards show the two possible endings.

**First ending.** The random number generator called Dual EC went into a recommendation by NIST, the standards body of the United States. A generator of this kind is the source of secret keys: whoever predicts its output breaks the rest. In 2005, researchers pointed out that, if someone chose two of the algorithm's parameters on purpose, they could predict everything it generated. In 2006, others showed that the output was biased and failed tests of randomness [@felten2014, p. 32-33 of the PDF].

Both objections arrived in time. The standard was published in 2006. The parameters had been supplied by the intelligence agency of the same government. In 2013, after leaked documents raised the suspicion of a back door, NIST recommended that the algorithm no longer be used [@felten2014, p. 32 of the PDF].

The body asked for an outside review of its own process. Edward Felten, a professor at Princeton, reports what he heard from someone on the inside: they had asked the **wrong question**. They had asked "do we think there is a back door?". They should have asked "should we include in a standard something that **could** have one?" [@felten2014, p. 33 of the PDF]. The report lists other causes: too few people, nobody on the staff with expertise in that kind of curve, too much trust in those who had it, and a second committee whose text was taken as finished [@felten2014, p. 34-35 of the PDF].

**Second ending.** The TLS protocol protects the connection between a browser and a website. The old versions were designed, published, broken and patched, many times over. For version 1.3, the group in charge adopted another order: analyse **before** putting it to use [@cremers2016, p. 1 of the preprint]. The drafts were public and numbered. Cas Cremers, Marko Horvat, Sam Scott and Thyla van der Merwe took draft 10 and put it through a verification tool. The core held. But a feature planned for the following draft would have let an attacker impersonate a client. They told the group, which confirmed it had not known that a certain field was indispensable for preventing the attack [@cremers2016, p. 2 and 14 of the preprint]. The final standard came out in August 2018, with this work among its references [@rfc8446].

```svg alt="Two columns of four steps. Dual EC: text goes round, objection arrives, no evidence, withdrawn in 2013. TLS 1.3: text goes round, objection arrives, group confirms and changes, published in 2018" legenda="Read each column from top to bottom. The first two steps are the same. The difference starts at the third, in the answer to the objection."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="102" y="26" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Dual EC</text><rect x="12" y="42" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">text goes round</text><text x="102" y="83" font-size="15" text-anchor="middle" fill="#b9c5d2">2005</text><path d="M102 93V102" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 101h14l-7 10z" fill="#94a3b8"/><rect x="12" y="112" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="133" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">objection arrives</text><text x="102" y="153" font-size="15" text-anchor="middle" fill="#b9c5d2">in time</text><path d="M102 163V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 171h14l-7 10z" fill="#94a3b8"/><rect x="12" y="182" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="203" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">“no evidence”</text><text x="102" y="223" font-size="15" text-anchor="middle" fill="#b9c5d2">nothing changes</text><path d="M102 233V242" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 241h14l-7 10z" fill="#94a3b8"/><rect x="12" y="252" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="273" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">withdrawn from use</text><text x="102" y="293" font-size="15" text-anchor="middle" fill="#b9c5d2">2013</text><text x="298" y="26" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">TLS 1.3</text><rect x="208" y="42" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">text goes round</text><text x="298" y="83" font-size="15" text-anchor="middle" fill="#b9c5d2">draft 10</text><path d="M298 93V102" stroke="#94a3b8" stroke-width="2.5"/><path d="M291 101h14l-7 10z" fill="#94a3b8"/><rect x="208" y="112" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="133" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">objection arrives</text><text x="298" y="153" font-size="15" text-anchor="middle" fill="#b9c5d2">possible attack</text><path d="M298 163V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M291 171h14l-7 10z" fill="#94a3b8"/><rect x="208" y="182" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="203" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">group confirms</text><text x="298" y="223" font-size="15" text-anchor="middle" fill="#b9c5d2">changes the text</text><path d="M298 233V242" stroke="#94a3b8" stroke-width="2.5"/><path d="M291 241h14l-7 10z" fill="#94a3b8"/><rect x="208" y="252" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="273" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">published</text><text x="298" y="293" font-size="15" text-anchor="middle" fill="#b9c5d2">2018</text></svg>
```

| | Dual EC | TLS 1.3 |
|---|---|---|
| did the objection come before publication? | yes | yes |
| did anyone inside the group understand it? | no | yes |
| could the proposer veto the objection? | in practice, yes | no |
| what was asked | "do we have proof that it is bad?" | "do we have proof that it is good?" |
| what it cost to correct | recommendation withdrawn, trust lost | one more draft |

The third and fourth rows are the ones to take back to any team. **A design document open to comments, with nobody obliged to answer them, is a suggestion box.** And the question by which an objection is judged decides the outcome. "Prove that it will go wrong" protects the proposal. "Show why this cannot happen" protects the people who will use it.

::: limite What these cases do not prove
They are cases chosen because they are well known. Cryptography has a huge community that breaks things for free, and your document will not. The reading of the causes in the first case is one expert's, in an individual report, with access to the body's people and papers. And a formal analysis proves properties of a model of the protocol, not of each program that implements it.
:::

## When the document becomes compulsory: Brazil's preliminary study
The preliminary technical study has nearly everything this lesson asks for. What happens to it in practice?

Renata Negrêdo compared three rounds of cleaning contracts by the government of Brazil's Federal District, in a master's dissertation at IDP, a teaching and research institute in Brasília: 2011, without the study; 2017, with the study, as good practice; and 2024, already under the new act [@negredo2025, p. 56]. From the start of planning to the end of the tender, it took almost 36 months in the first, about 27 in the second and about 15 in the third. Contract adjustments caused by sizing errors, frequent in the first, went down [@negredo2025, p. 106-108]. The author started from the hypothesis that the document would be a mere formality. She concluded that, for the most part, the hypothesis fell [@negredo2025, p. 110].

The detail is hidden in the middle. In 2017, the document already existed and was sturdier. The assessment of alternatives **was not there**. Hiring a company was taken as the only possible way, without anyone considering using their own staff, splitting the service or mixing the models [@negredo2025, p. 89]. The genre brought data gathering, measured floor areas, a shorter timetable. The section that takes the most courage was the one that lagged behind.

The act itself helps to explain it. It lists thirteen elements for the study. The fifth is the analysis of possible alternatives. Straight after, it says which are indispensable: the need, the quantities, the value, the justification for splitting the contract or not, and the conclusion. The analysis of alternatives was left **out of the minimum**, and may be missing if there is a justification [@lei14133, art. 18, §§ 1º and 2º]. For technology in the federal executive, the rule is stricter. Comparing solutions is a minimum task of the study, which must look at what other bodies have done, at delivery models and at costs over the useful life [@in94, art. 11].

Three rounds in one government do not prove that the document caused the improvement. The act, the team and the systems also changed over the period, and the 2024 contracts had barely begun when the research ended [@negredo2025, p. 111-112]. What the case lets us say is useful all the same: **a compulsory template improves first whatever can be checked at a glance.** The sentence is ours. If you create a template at your company, put the alternatives among the fields that cannot be missing.

## The room in which one of the piles was wrong
16 March, forty minutes booked. On the table, the network's seven pages. Cremilda opens: "I read the sheet, I liked it, can we approve?".

Otacília asks: "who opened page 4?". Three hands out of nine. She projects the piles and proposes debating only the yellow one. Odilon agrees, relieved.

Aparício, on video, interrupts. "Number 3 says it is decided: each lab keeps the devices it has. Decided by whom? The one in the hills talks to nothing. If I keep it, I will be typing everything by hand."

Silence. Choice 3 had come out of a directors' meeting. The hill lab was hearing of it now.

### What was at stake
**Cremilda** had promised the labs that nobody would lose a device. Reopening looked like breaking her word. **Odilon** saw the deadline slipping: connecting an old device was not in the plan for his four people. **Aparício** wanted something small and said something large, "decided by whom?", because it was the first time anyone had listened to him. **Otacília** had placed on the grey pile a choice that held for eleven labs and not for twelve.

### Three ways out, each with a price
- **Approve all four and sort out the hill lab later.** The fair gets its announcement. Lab 7 joins by typing, which is how swaps happen.
- **Stop everything until the devices of all twelve labs have been seen.** It is fair to the hill lab. Eleven labs wait for one.
- **Approve all four for eleven labs and open a question about the seventh.** Nobody stops. The hill lab comes last, and that has to be said aloud.

They chose the third. The record of the meeting fitted in four lines:

*Choices 7, 11, 12 and 15 approved for eleven labs. Choice 3 leaves "already decided": it did not hold for the hill lab. Input 6: how to connect the device at lab 7. Delivered by: Aparício and Odilon, by 30 March. Until then, lab 7 carries on as today.*

**Who gained.** The farmers of eleven labs, with an earlier report. **Who lost.** The hill lab, which waits, and its farmers, who were not in the room. So did the labs that had their own numbering and knew it by heart. **What nobody foresaw.** On visiting the hills, Odilon saw that five of the year's seven swaps had happened **before** the bench, while the packet still had no code. Choice 7, approved in that room, was wrong. What was done about it is in [aula:versaodesign].

Notice what the practice did and what it did not do. The piles did not prevent the mistake. They left it with a number, in plain sight, and so Aparício was able to point at it in one sentence. In the prose draft, he would have said "I didn't like it".

**In one sentence:** the pile does not guarantee that you got it right; it guarantees that someone can say where you got it wrong.

## A comment is not a vote, and silence is not agreement
When a document stands open, who turns up? The Brazilian health regulator, Anvisa, has opened its draft rules to public consultation for more than twenty years, and that lets us answer with data.

Sandra Alves compared, across 11 Anvisa consultations on health services between 2000 and 2006, the proposed text, each suggestion received and the final rule. Individuals sent the largest number of suggestions, 437, and had 29% accepted. Companies subject to the regulation sent 135 and had 19% [@alves2008, p. 215 and 221]. Seen this way, the process looks open to people without power.

Telma Caldeira, in a doctoral thesis also at the University of Brasília, gathered the later research, and the picture changes with the subject. On the rule about advertising medicines, she reports the finding of Nascimento and Paula: industry, advertisers and retailers had more influence, while scientific and teaching bodies and health professionals saw none of their proposals taken up [@caldeira2024, p. 129-130].

Both portraits may be true. A technical consultation about tissue banks attracts people who work with them. A consultation that touches an industry's revenue attracts the industry. **The useful question is "who had most to lose, and did that person reply?"**, and not "how many commented?".

One case shows the risk of counting heads. In 2015, the agency proposed banning a pesticide. Up to the last day but one there were 1,663 participants, 82% of them against the ban. In the final hours, a television presenter asked her followers to vote. The total went to 13,114, and 82% were now **in favour** [@caldeira2024, p. 104]. The product's risk to health was the same the day before and the day after. Had the decision been made by counting, it would have turned twice for reasons that were not in the document.

Three rules follow for any open document, in a company or in public life:

1. **Say beforehand that a comment is not a vote.** A named person decides, on the basis of the reasons.
2. **Answer each objection in writing**, with "accepted", "rejected because" or "becomes an open question". Anvisa standardised reports analysing the contributions from 2008 on, and the demand for answers runs through all the literature Caldeira reviews [@caldeira2024, p. 96 and 106].
3. **Look for whoever did not turn up.** The silence of people who will be affected is missing data, and not approval.

The rules of Pix, Brazil's instant payment scheme, are an example in which you can see the answers. The draft went to public consultation in April 2020. The memorandum that approved the final text, in August, tells what changed and why. The proposal obliged banks to offer Pix by mobile phone to companies too. Contributors said that a phone is awkward for that audience. The rule came to ask for each institution's main digital channel [@bcb217, p. 1 and 3]. The same document records additions on the risk of fraud and on settling disputes, prompted by contributions [@bcb217, p. 8]. Anyone can read the proposal, the objection and the decision. It is a high standard, and one you can copy.

## An approved review is not a proof
At Lucent in Nuremberg, a root cause analysis found review deficiencies linked to 66% of the defects examined and to 73% of the repair effort [@laitenberger2001, p. 1]. There was a process, with moderators, records and experienced people. What was missing were matters of execution: an incomplete review, too little preparation.

The figure needs care. It looks at the defects that **escaped**. Every defect that escapes has, by definition, passed through a review that did not catch it. The percentage does not say how many were caught in time.

Science has a version of this problem, with an elegant solution. A paper is usually assessed after the study is finished, when the method can no longer be changed. Some journals created the **registered report**: review takes place on the plan, before the data, and the decision to publish holds whatever the result. Anne Scheel, Mitchell Schijen and Daniël Lakens compared 71 of these reports with 152 ordinary psychology papers. The first hypothesis came out right in 96% of the ordinary ones and in 44% of the registered ones [@scheel2021]. The authors are cautious about the cause and point to reduced bias as a plausible explanation.

The likeness to a design document is direct. **Reviewing beforehand is worth it only if the outcome of the review can be "no".** A team that has never abandoned a document, out of dozens, has a 96% kind of process. Either it writes only what it has already decided, or nobody has the courage to say so. The healthy number is not known. It is not zero.

## A machine reads and writes the document
Three recent studies help to separate promise from use.

**Assessing.** At the Fraunhofer institute, language models scored 25 statements about the architecture documentation of two projects, and the scores were compared with those of two architects. In the well documented project, the average deviation was 27%. In the poorly documented one, 43%, with no visible relation to the human scores, and with answers that changed from one run to the next [@elberzhager2026, p. 10 and 13-14]. The study is tiny. The warning is logical: **the tool did worst exactly where help was most needed.**

**Checking.** Takasaburo Fukuda and colleagues organised eleven perspectives for reviewing design documents and separated those a general-purpose model can take on from those that need specialist knowledge. In tests with documents from a real process, the model helped to find inconsistencies between items and descriptions in different documents [@fukuda2025]. It is tiring work, at which people slip, and it leaves human attention free for the rest.

**Building from it.** Cezar Sas and colleagues turned the question round. With models, they recovered the intent, the requirements and the architecture of existing libraries. Then they asked an agent to rebuild 29 of them, sometimes with the intent alone, sometimes with everything. Having the requirements and the architecture did not significantly change the tests passed: 33.7% against 35.8%. It changed the **shape**: the module structure came closer to the original, from 0.54 to 0.63 on a measure that goes up to 1 [@sas2026, p. 1 and 7]. The document carried design that tests do not see. Another finding of the same study serves people who write by hand: according to the automatic judge they used, the most concise generator made the best documents [@sas2026, p. 7].

What none of the three measures is the job of thinking. If the illusion of depth falls only when a person tries to explain, a document written by a machine and approved by someone leaves the illusion standing, now with faultless formatting. That is this lesson's inference, and one of the open problems in the last part.

One use avoids the problem: write the draft yourself and ask the machine to **ask**. "Which error situation does this text not cover?" "Which statement here has no number?" The person answering is still the one who will maintain the system.

## Who loses when text rules
A culture of documents distributes power, and it is as well to look at who goes without.

**People for whom writing is hard.** Those who work in a language that is not their own, those with dyslexia, or those trained outside the settings where the genre is common, pay more per page. Amazon's letter offers a curious mitigation: the skill of writing can lie **in the team**, and not in each person [@bezos2017]. Accept drafts in bullet points, transcribed audio, annotated drawings and writing in pairs. Assess the idea, not the sentence.

**People who speak little.** Here a culture of text usually helps. A written comment gives the same room to someone who thinks slowly and to someone who interrupts. The help disappears if the decision still comes out of the meeting, for those who were in it.

**People further down.** Among the reasons ordinary reviews fail, Parnas lists that the presence of managers silences criticism and that anyone can avoid embarrassment by staying quiet [@parnas2005, p. 6]. A written comment, signed, in a file the director reads, can intimidate as much as the meeting. Allow objections to be handed in through someone else.

**People who use and do not read.** For the consultations, Caldeira points to weakness in reducing the asymmetry between participants, starting with the language [@caldeira2024, p. i-ii]. The door staff will not comment on a 15-page document with three diagrams. The page they need to read is another: "this is what your Saturday will be like". If nobody wrote it, the door staff were not consulted.

## When not to write one
- **There is no choice.** The law, the contract or physics has already decided. Record it in one line.
- **Going back is cheap.** If undoing costs a day, do it and look. The yardstick is in [aula:decisao].
- **What you need to know can be learned only by building.** Barry Boehm, Terence Gray and Thomas Seewaldt gave the same small product to seven teams. Four specified first, three made a prototype. The prototyping teams reached similar performance, with about 40% less code and 45% less effort, and products that were more pleasant to use. The specifying teams made software that was more coherent and simpler to integrate [@boehm1984]. If the doubt is about use, a prototype answers better. If it is about how the parts fit, the text does.
- **The decision was already made elsewhere.** A document written to legitimise uses up the reviewers' goodwill, and the next review will be worse.
- **To assess people.** Counting documents per person produces documents.

# agora
## The museum's document, complete
**A single schedule for visits. Design document.** Author: Leah. Status: under discussion, version of 8 March. Decision by: Rosa, visits coordinator, on 15 March.

**Request.** I ask for approval to build a single schedule, used by the website and the door, by 10 May. It costs two people for six weeks. It makes worse: the door staff give up the notebook and come to depend on the network.

**Today.** On Saturdays the wait reaches 40 minutes, measured by the door staff on four Saturdays in February. The website shows the times and does not sell. The door controls groups in a notebook, and only Marlene and Ivo can read the colours. Half the visitors buy at the door.

**Goal.** A wait below 15 minutes on Saturdays, measured in the same way in June. **Out:** souvenir sales; visitor accounts.

**Proposal.** One list of times with places. The website and the door look things up and book in the same list. A booking holds the place for 10 minutes, until payment. Every morning, at 8 a.m., the door receives the day's list on paper.

**When it goes wrong.** *Network down:* the door uses the printed list and admits only the people on it, plus 10 per slot, set aside for this. *Two requests for the last place:* the second one gets "sold out" and an offer of the next time. *A group that does not turn up:* the place is released after 15 minutes.

**Rejected.** *A schedule on the website only.* Ready in three weeks. Rejected because half the visitors buy at the door. *Our own app.* It would allow reminders. Rejected because people visit once a year; it comes back if there is ever a monthly membership. *A timed ticket handed out at 9 a.m.* It costs almost nothing. Rejected as the solution, and adopted as plan B if the launch slips. *Do nothing.* It keeps the queue and the dependence on two people.

**Subjects that run through everything.** *Data:* name and contact of whoever books, deleted 30 days after the visit; for children, only the number. *Accessibility:* buying by keyboard and with a screen reader; people without a mobile buy at the door. *Operations:* Chris covers Monday to Friday; on Saturdays, the printed list holds. *Retirement:* the schedule can be exported as a spreadsheet at any time.

**Open.** (1) Who can cancel a group? Rosa, by the 20th. Blocks nothing. With no answer: only the coordinator. (2) Are the 10 places set aside for a network failure enough? Marlene, by the 30th. Blocks the launch. With no answer: 15.

That is about 400 words, with invented numbers. Notice what they allow: disagreeing with each paragraph without having to guess what the team was thinking.

## The network's document, page by page
The museum's document fitted on one page. The network's has seven, and each answers one question. Read only the titles in bold: they tell the document. The numbers are invented.

**Page 1. I ask for four decisions by 16 March, and the fair can announce the new report.** A single sample record for the network. It costs four people for eleven weeks. It makes worse: each lab loses its own numbering. Reading card: written by the principal; decided by the director of operations; reviewed by the hill lab bench (page 2) and the personal data lead (page 5); state: under discussion. Nothing is asked of the ten other labs now.

**Page 2. A report takes 19 days, and 11 of them are waiting between desks.** Measured in February, on 240 reports from the twelve labs, by the programme team. Seven swapped samples in twelve months, counted from complaints. Swaps that nobody noticed are not in the count.

**Page 3. One new piece among four that already exist.** The figure of the whole. What stays the same: the front desk, the devices, the signature on the report and the paper the farmer takes home.

**Page 4. There are 18 choices, and only four belong to this design.** (7) The sample code is born at the bench, with the lab number in front. (11) The report comes out of the record, and not out of the spreadsheet. (12) Old reports stay on paper, with no typing in. (15) The labs join in two waves. Each brings the option refused and what was good about it.

**Page 5. Of the 23 questions, five still depend on someone.** The table gives who delivers, by when and what holds until it arrives. Example: list of devices; the labs, by 20 March; without it, the lab does not join the first wave.

**Page 6. Three things break, and each has someone to act.** The network goes down; a packet arrives with no name; two reports go out for the same soil. Next to each, the person at each lab who responds.

**Page 7. Automatic advice stays on hold.** Since 9 March. It wakes with 30 requests by hand in one month, or with one wrong report from a hand calculation.

*Who holds each role today: principal, Otacília; director, Cremilda; manager, Odilon; hill lab bench, Aparício; personal data, Custódia.*

There is no task deadline on any page. The dates are those of decisions, snapshots and inputs. The building calendar lives in the plan, with a way to reach it. That way, the delay in week three does not age the design. The price is that whoever asks "when?" opens another page.

The titles state the finding on purpose. In geoscience classes where Michael Alley and colleagues replaced short headings with full sentences, correct answers stood at 79%, against 69% [@alley2006]. Those are lecture slides, and not architecture documents; the classes compared were from different years, and on two of the fifteen questions the full sentence did worse. The gain the author sees is another one, and she has not measured it: read in sequence, the titles reveal when two pages contradict each other.

## The executive sheet comes out of the document, and never the other way round
Cremilda takes a phone to the fair. She needs a sheet. The temptation is to write something else, more polished. In two weeks there will be two documents.

```svg alt="Seven pages of the document on the left; four of them send one line to the executive sheet on the right" legenda="Four pages feed the sheet, and three do not. All the arrows leave the document. None goes back."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="12" y="14" width="170" height="268" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 24) scale(1.1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="60" y="43" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Document</text><text x="200" y="312" font-size="15" text-anchor="middle" fill="#6aaeff">always correct here, on the left</text><rect x="262" y="58" width="126" height="204" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(272 66) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h5.697" /><path d="M18 14v4h4" /><path d="M18 11v-4a2 2 0 0 0 -2 -2h-2" /><path d="M8 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2" /><path d="M14 18a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M8 11h4" /><path d="M8 15h3" /></g><text x="302" y="84" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Sheet</text><rect x="24" y="62" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="80" font-size="15" text-anchor="start" fill="#e6edf3">1 the ask</text><path d="M170 74H232V112H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 112l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M170 74H232V112H252"/></circle><text x="270" y="117" font-size="15" text-anchor="start" fill="#e6edf3">what I ask</text><rect x="24" y="93" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="111" font-size="15" text-anchor="start" fill="#e6edf3">2 today</text><path d="M170 105H220V150H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 150l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M170 105H220V150H252"/></circle><text x="270" y="155" font-size="15" text-anchor="start" fill="#e6edf3">19 days</text><rect x="24" y="124" width="146" height="25" rx="5" fill="#22303f"/><text x="34" y="142" font-size="15" text-anchor="start" fill="#a9b7c6">3 the whole</text><rect x="24" y="155" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="173" font-size="15" text-anchor="start" fill="#e6edf3">4 choices</text><path d="M170 167H208V188H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 188l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M170 167H208V188H252"/></circle><text x="270" y="193" font-size="15" text-anchor="start" fill="#e6edf3">4 decisions</text><rect x="24" y="186" width="146" height="25" rx="5" fill="#22303f"/><text x="34" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">5 questions</text><rect x="24" y="217" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="235" font-size="15" text-anchor="start" fill="#e6edf3">6 failures</text><path d="M170 229H196V226H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 226l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.7999999999999998s" repeatCount="indefinite" path="M170 229H196V226H252"/></circle><text x="270" y="231" font-size="15" text-anchor="start" fill="#e6edf3">what gets worse</text><rect x="24" y="248" width="146" height="25" rx="5" fill="#22303f"/><text x="34" y="266" font-size="15" text-anchor="start" fill="#a9b7c6">7 on hold</text></svg>
```

The sheet is an **extract**. Each line has an address in the document.

| line on the sheet | page |
|---|---|
| I ask for four decisions by 16 March. | 1 |
| Today a report takes 19 days; in one year, seven described someone else's soil. | 2 |
| To decide: code at the bench; report from the record; old ones stay on paper; two waves. | 4 |
| It makes worse: labs lose their own numbering; if the network goes down, the bench stops. | 1 and 6 |
| *Extract from version 1, of 9 March. If they differ, the document holds.* | footer |

That is fewer than a hundred words. The method has three steps. **Mark** in the document the sentences that would change the director's decision. **Copy** the marked ones, without rewriting the number. **Read** the sheet to someone from outside and see whether they can say what is being asked.

The third step usually sends the author back to the document. If the sentence does not work on the sheet, it did not work on page 2 either. **Repair it there and copy it again.** What happens when somebody corrects only the sheet is told in [aula:doisdesenhos], with a chair who announced a wrong date.

**When not to use it.** If the person deciding really will read the seven pages, the sheet is double work. Ask.

## The same seven pages, blank
Copy, fill in and delete what does not serve. An empty page, with the reason, is better than a decorated one.

```text
PAGE 1. I ask for ______ by ______ , and this allows ______ .
  It costs ______ . It makes ______ worse for ______ .
  Written by (role): ______   Decides: ______   State: ______
  Reviews: ______ (page __ ), ______ (page __ )
  Nothing is asked now of: ______

PAGE 2. Today, ______ (number).
  Measured on ______ , by ______ . Not in the count: ______

PAGE 3. __ new pieces among __ that already exist.
  [figure of the whole]   What stays the same: ______

PAGE 4. There are __ choices, and __ belong to this design.
  Already decided (who, when): ______
  A rule decides (which): ______
  Decided here: no. __ . Option refused: ______ . Its merit: ______
  Set aside: ______ . It would come back if: ______

PAGE 5. Of the __ questions, __ still depend on someone.
  Record __ + rule __ + input __ + other design __ = __
  Input: ______ | from: ______ | by: ______ | until then: ______

PAGE 6. __ things break, and each has someone to act.
  It happens: ______ | response: ______ | who acts: ______

PAGE 7. On hold: ______ , since ______ .
  Wakes if: ______ (number and period). Who counts: ______

Roles today: ______
```

## Three chairs in front of the same page
Page 5 says that five answers depend on other people. The three chairs read the same line and do different things.

| chair | what it does | what it does not do for the others |
|---|---|---|
| **principal** (Otacília) | makes sure the question exists, has an owner and does not vanish; goes to see the hill lab | does not promise the building date, nor hand out the hours of Odilon's people |
| **manager** (Odilon) | puts the inputs in the plan, protects the four people, warns early if one is not coming | does not swap a design choice to fit the deadline without bringing it back |
| **director** (Cremilda) | chooses between the options, stands by the loss in front of the labs, chases those who owe an input | does not redraw the solution in the room, nor announce before the yes |

The most common confusion goes down one step. The director designs, the principal manages tasks, and the manager decides architecture because nobody else will. Each does it out of goodwill. In the end, no one does the work of their own chair.

**One step up.** If the hill lab only learned of choice 3 inside the room, the defect is not in the page. A director asks what path her decisions travel to reach the twelfth lab.

## What AI does in this document, and what it does not sign
Write the first version yourself. The part about the machine that reads and writes, above, explains why. After that, there are four good services.

| service | the request | how to check it |
|---|---|---|
| find | "list every sentence with *to be defined*, *soon* or a number with no source" | open three from the list and look for one it missed |
| compare | "does each line of the sheet exist in the document? show the sentence on both sides" | read the pairs; what has no pair leaves the sheet |
| draft | "turn the 23 notes into question, owner, deadline and effect; leave blank whatever is not written" | count: 23 went in, did 23 come out? |
| contradict | "here are the problem, the limits and the facts; design from scratch" | **do not show your solution**; compare the two afterwards |

The last one is what the author uses most in an expensive decision. Everyone who has read the draft is already attached to it, including the person who wrote it. Steven Dow and colleagues saw something close with people: those who created several adverts in parallel, before hearing criticism, reached better and more varied results than those who refined one at a time [@dow2010]. They were beginners, making adverts. The step to architecture is ours. And two similar models can be wrong together: agreement between them is not proof.

Reasons written by a machine ask for a caution of their own. On a hundred architecture problems, five models generated justifications. Most of the arguments that specialists had not mentioned were helpful, and between 1.6% and 3.2% could mislead [@zhou2025]. That is little, and it comes with the same fluency as the rest.

**What the person decides and signs:** which pile each choice goes on, what gets worse and for whom, who has not been heard, and the sentence that makes the request. No machine knew that the hill lab had been left out. Aparício knew.

## A four-hour script for next week
1. **Monday, 45 minutes.** Pick a document of yours in progress. Number the choices and put each on a pile. Mark the "already decided" ones whose date you cannot find.
2. **Tuesday, 60 minutes.** Gather the questions from messages and margins. Give each one of the four destinations. Add them up.
3. **Tuesday, 15 minutes.** Write the line "nothing is asked now of". Send it to those people.
4. **Wednesday, 40 minutes.** Talk to whoever appears most in the questions and has not yet been called. Ask what page 2 gets wrong.
5. **Thursday, 45 minutes.** Rewrite the titles as findings. Read only the titles aloud.
6. **Friday, 35 minutes.** Cut the sheet out. Read it to someone from outside and repair **the document**.

That is four hours. If you have only one, do Monday and the line in item 3.

## Two weeks, from draft to decision
1. **Day 1.** Write only the questions and the "today" paragraph. If "today" will not come, visit the people who use the system before proposing anything.
2. **Days 2 and 3.** Write the proposal and try to explain three error situations. Each sentence that gets stuck becomes an open question.
3. **Day 3.** Show it to someone you trust, with its flaws in view. Repair the structure, not the prose.
4. **Day 4.** Choose two or three readers with different knowledge and one person per affected team. Write a question for each, one that can be answered only with the text.
5. **Days 5 to 8.** Reading in parallel, in writing. Answer each comment with "accepted", "rejected because" or "becomes an open question".
6. **Day 9.** Look for whoever has not replied. Ask what would break in that person's place.
7. **Day 10.** A 40-minute meeting, only on the points of disagreement. The first five belong to a reader telling what they understood.
8. **On the set date.** The named person decides: build, rework or abandon. All three are good outcomes.
9. **Afterwards.** Each expensive choice becomes an ADR. The plan comes from the parts that are left. Set the day for checking the number promised under "goal".

## The reader's sheet
The kinds of failure counted by Tang and Lau turn into a reading guide. Take this sheet to the next review. It fits on a card.

| failure | question to put to the text |
|---|---|
| context missing | which limit of what we already use changes this choice? |
| consequence ignored | what gets worse, for whom, and who finds out first? |
| need and solution in conflict | which promised situation does the design not serve? |
| problem missing | if I delete this piece, which problem comes back? |
| solutions in conflict | can two parts of this text be true at the same time? |
| need missing | which condition does everyone know and nobody wrote? |
| no alternative | what else would solve it, less well and for less money? |
| needs in conflict | which two requests get in each other's way? |

## Exercises
::: exercicio 1. The rating before and after
Choose a system you helped to build. Rate from 1 to 7 how well you understand what happens when it loses an important dependency. In 15 minutes, write the step-by-step explanation, without looking anything up. Rate yourself again. What do you do with the difference?
:::

::: solucao
If the rating fell, you have repeated the effect of Rozenblit and Keil at home. The value lies in the sentences that got stuck: each is an open question that already existed. Write them down with a person and a deadline.

If the rating did not fall, there are two readings. You do understand, and someone else can predict the behaviour by reading your text; ask someone to try. Or you wrote a procedure, "first restart, then check", and skipped the cause. Look for the word "because". If there is none, do it again.

One person and one attempt prove nothing about the effect. The exercise is for finding gaps, and not for measuring you.
:::

::: exercicio 2. Rewrite the request for review
A colleague sends: "Hi all, here is the document for the new customer register. Comments by Friday!". The document has 18 pages and went to 14 people. Rewrite the invitation.
:::

::: solucao
A good version separates people by reason and gives each one a task that requires the text:

"**Ana and Bruno**, please answer in writing by Friday. Ana: a user changes surname in the middle of a payment; using pages 6 to 9, say which name appears on the receipt. Bruno: list the tables the sales report will no longer find. **Carla (customer service) and David (collections)**: what breaks on your side if the register is down for an hour? **The other ten**: this is for information; you need not reply. Elisa decides on Monday. Silence from Ana or Bruno postpones the decision; silence from the others does not."

The invitation became longer and the total work, smaller. Notice the last sentence: it says what silence means **before** it happens.
:::

::: exercicio 3. Hold or carry on?
Use $v = 1$ and $c = 1$, in days. Question A: answer in 2 days, a 30% chance of going against you, half the work lost, a fixed cost of 4 days. Question B: answer in 15 days, a 60% chance, everything done is lost, a fixed cost of 2. Question C: answer in 15 days, a 60% chance, a tenth is lost, a fixed cost of 20. Which one holds up the start? What would you try in C that is better than "holding"?
:::

::: solucao
**A.** Starting costs $0.3 \times (0.5 \times 2 + 4) = 1.5$. Waiting costs 2. Carry on, narrowly. The limit is $1.2 / 0.85 \approx 1.4$ days.

**B.** Starting costs $0.6 \times (15 + 2) = 10.2$. Waiting costs 15. Carry on, although everything is lost when it goes wrong. The limit is $1.2 / 0.4 = 3$ days. Intuition usually protests here, because it pictures the loss and forgets that it comes only 6 times in 10, against 15 days for certain.

**C.** Starting costs $0.6 \times (1.5 + 20) = 12.9$. Waiting costs 15. Carry on too, by a small margin. The limit is $12 / 0.94 \approx 12.8$ days.

In all three the sum says carry on, and in C that is uncomfortable: 12 of the 12.9 come from the fixed cost. It is a sign that the best course is neither of the two. Find what creates the fixed amount of 20 and postpone only that. If it is data stored in a final format, store it in a provisional format until the answer arrives. If the loss would fall on people outside, ignore the sum and hold.
:::

::: exercicio 4. Who replied?
A document about changing the cut-off time for payments stood open for ten days. It received 22 comments: 15 from engineering, 6 from product and 1 from night operations, saying "this changes our shift". The author writes: "wide participation, majority in favour". Criticise this in up to five sentences and give the next step.
:::

::: solucao
The count measures who has the time and the habit of commenting, not who will be affected. There is only one comment from operations, and it describes the only consequence that falls on someone's life. "Majority in favour" treats a comment as a vote, and nobody had agreed to that beforehand. The next step is to talk to the night shift, with a concrete question: "tell me what changes at 11 p.m.". The answer goes into the text as a consequence, with the name of the area, and may change the proposal, the timetable or the compensation.

A common mistake: concluding that the change must stop because operations complained. We do not know yet. The flaw lies in deciding without knowing.
:::

::: exercicio 5. Qualifying paper: the document everyone approved
**The case, fictional.** The Umbuzeiro Network has 40 health centres and wants a single patient record. The design document has 34 pages. You have been called in to tell the health secretary, in one page, whether it is ready to become a project. This is what you received:

1. The summary asks for "alignment with the digital health vision".
2. The current situation mentions "high levels of rework". An annex, on page 31, has the only measurement: nurses type the same data into two systems, 50 minutes a day, in **three** centres visited.
3. There is one rejected alternative: "keep paper, not viable".
4. "Open: no pending questions."
5. Twenty-six people approved it in the tool, within 40 minutes, at 5 p.m. on a Friday.
6. A comment marked as resolved, with no answer: "what about the 9 centres without a stable internet connection?".
7. A supplier has already given a presentation of the product the document describes, and the drawing on page 12 uses the names of its screens.
8. The technical team is good, and pages 14 to 28, on integration, are solid.

Write the reply to the secretary. More than one conclusion can be defended.
:::

::: solucao
**What the data let us say.** Item 6 is the central finding. Nine of 40 centres, more than a fifth, may be unable to use the system. Someone saw it, and the objection was closed without a reason. It is the story of Dual EC on a small scale. Item 4 is contradicted by item 6: there is at least one open question, with no owner.

**What they do not let us say.** Twenty-six approvals in 40 minutes do not show bad faith. They show that nobody read 34 pages in that interval. They may have read it before; you have to ask. Item 7 is a sign, and not a proof: perhaps the supplier only lent the images. The honest question is "which other solutions were looked at, and where is the comparison?". In a public body, comparison has rules of its own, and procurement and legal come in here. The 50 minutes come from three centres; they may hold for all 40, or not.

**What is good.** Pages 14 to 28 should be praised and kept. The people who wrote them know what they are doing. The flaw comes before them: the team solved well a problem that the text has not yet shown to be the right one.

**One possible reply.** "Secretary, I recommend not approving today and presenting it again in three weeks. The technical part is solid. Three things that change the decision are missing. First: 9 of the 40 centres have no stable internet connection, and the text does not say how they will see patients. Second: the measurement of the problem comes from three centres; I ask for a week to measure ten, including those with the worst connection. Third: only staying on paper was compared; we need at least two real options, among them linking the two systems that already exist, which would go straight at the 50 minutes of double typing. Meanwhile, the team can move ahead with integration, which serves any of the options."

**Another defensible reply** is to approve in stages: authorise building now for the 31 centres with a connection, on condition that the design for the other 9 is approved before the launch anywhere. It gains time and runs a serious risk: the hard case becomes a permanent exception, and those nine are often the centres that serve the people who live furthest away.

**Marking, from 0 to 10.** Finding the comment closed without an answer and putting it at the centre (2). Not accusing the 26 people or the supplier without proof (2). Noticing that the measurement comes from three centres (1). Demanding real alternatives and naming at least one (2). Recognising what is good and using the work (1). Giving the secretary a decision, with a deadline and a condition (2). Whoever writes "the document is weak, do it again" gets the diagnosis right and helps nobody to decide.
:::

::: exercicio 6. Add up the destinations
A document began with 17 questions. The new version says: "7 answered by the record, 4 settled by a rule, 3 became inputs". The list of choices has "already decided: all branches use the same form", with no date. The director wants to approve today. (a) What is missing from the sum? (b) What do you do with the choice that has no date? (c) Write the sentence you would say to the director.
:::

::: solucao
(a) 7 + 4 + 3 = 14. Three questions are missing. They may belong to another design, and then they need an address. They may have been deleted. Only a comparison with the old list can say.

(b) With no author and no date, it is not on the right pile. Find out who decided. If you cannot, it moves to the pile under debate, or becomes a question to the branches. Writing "decided" because it seemed agreed is the mistake of choice 3.

(c) One version: "We can approve today what depends only on this table, which is choices 2, 5 and 9. Three questions vanished between versions, and a decision we call made has no owner. I will bring all four answers on Thursday. If any of them changes 2, 5 or 9, I will tell you the same day."

**Marking, from 0 to 5.** Does the sum and does not invent the destination of the three (2). Does not treat the undated choice as a rule (1). Offers something that can be approved now (1). Says what would reopen it (1).
:::

## A small study you can actually do
**Question.** Does giving each person a specific question bring out more important problems than asking for free comments?

**Method.** Take four real, old documents whose problems are already known because the system was built. Thirty-two people read two documents each, one in each way, in random order. A panel of judges, without knowing which way was used, classifies each comment: a problem that did occur, a plausible problem, style, a mistake.

**Measures.** Problems that occurred and were pointed out, per hour of reading. The proportion of comments on style. Publish the plan before collecting.

**Threats.** Whoever writes the questions knows the problems and may give the answer away; have them written by someone who does not know the outcome. An old document reveals only the problems of the path that was taken. Thirty-two people show only a large difference.

**What would change practice.** If the questions find more problems within what they ask and **fewer** outside it, they work like blinkers. The right course would be to combine: one person with a question, another free.

# lembrar
## Write first or learn by doing
::: debate How much to design on paper
**In favour of writing.** Changing a sentence costs less than changing a system. Text forces people to explain what seemed understood [@rozenblit2002], lets outsiders find what is missing [@tang2014] and, in the experiment by Boehm and colleagues, gave systems that were more coherent and simpler to integrate [@boehm1984].

**In favour of building.** There are things no reading reveals. The same experiment showed products that were pleasanter to use and almost half the effort on the prototyping side [@boehm1984]. A long document breeds attachment: someone who defended it for three weeks will defend its flaws too.

**When each side is right.** It depends on where the doubt lives. If it lives in the **fit** between parts, teams or rules, write, because one person's prototype does not meet the other teams. If it lives in **use** or in how a technology behaves, build a piece, because the text will only record guesses in fine handwriting. Most projects have both, and a good document says which is which, in its list of open questions. This reconciliation is the lesson's own. The experiment has seven teams, a small product and forty years behind it.
:::

## Should the document stay alive?
Ubl recommends updating the text while the system has not launched, and admits that people are bad at maintaining documents [@ubl2020]. Manshreck sees in the approved document a historical record and a measure: it lets you check, on the eve of the launch, whether the goals are still those that were written [@manshreck2020].

The two functions quarrel. A text that is always up to date is no use for checking the promise, because the promise was rewritten along with it. The way out we propose is to freeze the approved version, record changes in dated versions and let the description of the finished system live elsewhere, close to the system itself. The road between versions is the lesson [aula:versaodesign].

## What is open
::: aberto Do design documents improve systems?
**Question.** Do teams that write and review first deliver better systems, or do good teams like writing? In this search, we did not find a study comparing the two situations for long enough. Research on inspection measures defects per hour of reading, almost always in code.

**How to investigate.** In a company with dozens of teams, draw lots for the date on which each adopts review with questions, and follow the rework on expensive decisions for a year. **Threat.** Recorded rework depends on someone calling it that. **What would change the conclusion** is an equal gain in teams that received only two hours a week for conversation: the credit would go to the time, and not to the text.
:::

::: aberto Does the person who approves what the machine wrote understand what they approved?
**Question.** Recent studies measure whether the model assesses as people do [@elberzhager2026], whether it finds inconsistencies [@fukuda2025] or whether the document guides a reconstruction [@sas2026]. None of those we read measures the understanding of the person who signs.

**How to investigate.** Two groups produce the document for the same system, one writing and the other reviewing a generated text. Both rate their own understanding before and after, and answer questions about error situations. **Threat.** The reviewing group has time to spare and may use it well; make the total time equal. **What would change the conclusion** is equal performance in half the time. In that case, a good part of the argument for writing by hand would fall, and this lesson would have to change.
:::

::: aberto Which objections die without an answer?
**Question.** In open documents inside companies, which comments are closed without a reason, and from whom do they come? The Dual EC case shows that a decisive objection can be heard and set aside. Alves and the authors gathered by Caldeira disagree about whose views are met in public consultations, partly because they looked at different subjects [@alves2008; @caldeira2024].

**How to investigate.** Gather, with permission, closed documents from several teams and classify each comment by origin, kind and fate. A year later, check which predictions came true. **Threat.** People who gave up commenting do not appear in the data; interview the silence too. **What would change practice** is finding that the most accurate objections come from those furthest from the decision.
:::

## What to take from this lesson
**The document is half text and half reading.** Without a reader who can say no, it is a manual written early.

**Write until you get stuck.** The sentence that will not come is the most valuable part of the draft. Turn it into a question with a person, a deadline, an effect and a default answer.

**Hold up the work for questions that are quick and irreversible.** The slow ones that are cheap to undo can run alongside. If the loss falls on someone who is not at the table, the sum does not apply: hold.

**Ask for answers, not opinions.** In the Lucent experiment, four readers found no more than two. What has not yet been exhausted is the quality of the question.

**Answer each objection in writing.** A comment closed without a reason is the small version of a well-known disaster.

**Look for whoever did not turn up.** The door staff's Saturday, the night shift and the nine centres without internet seldom comment on documents.

Once the design is approved, the question it does not answer remains: where do we start? That is the subject of [aula:partesplano].
