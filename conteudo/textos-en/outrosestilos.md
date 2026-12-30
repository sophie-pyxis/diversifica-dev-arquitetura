# ideia
## Each style answers a different dispute
The first pass gave each style a pain. To tell mixed cases apart, it helps to go down one step and ask **what is being fought over**. In every system that hurts, two things want the same place at the same time.

| Style | What is being fought over | The sentence you hear in the corridor | Where the change hits |
|---|---|---|---|
| Microkernel | The same program, by the rules of different clients | "Every new client touches everyone's code" | At the centre, with each variation |
| Pipeline | The same work, by steps that evolve at different speeds | "Replacing the translator means redoing the rest" | At the seam between two steps |
| Space-based | The same data, by many people in the same minute | "On sale day, everything waits for the database" | At the place where you write |
| Micro-frontends | The same release, by several teams | "My part is ready and cannot go out" | On the release date |

The middle column is misleading. All four sentences can come out of the same mouth, in the same meeting, about the same system. The last column misleads less, because it points to a place you can visit: a file, a seam, a table, a calendar.

::: definicao Whole pain, in this lesson
Three facts together. A **force**: something that grows or varies and is not going to stop. A **limit**: the point in the current design where that force hits. A **measurement**: the number that shows the hit, with a date. Aurora's rule asked for two signs, and they are the force and the limit. The third fact separates pain that was lived from pain that was imagined.
:::

The definition belongs to this lesson. It also helps you to decline politely: when one of the three is missing, you can say which one, and what would have to be measured before the subject comes back.

How each style works inside, what it costs and where it breaks have their own lessons: [aula:microkernel], [aula:pipefilter], [aula:spacebased] and [aula:microfront]. The full catalogue is in [aula:estilos]. What stays here is the step before: looking at a case with no label and recognising what it asks for.

## A style is a list of things you may not do, not a shape
Roy Fielding made this idea the backbone of the doctoral thesis in which he described the architecture of the web. A style is a coordinated set of **constraints** to which somebody gave a name [@fielding2000, p. 2]. Whoever accepts the constraint gains a property in return. The shape of the drawing is a consequence.

Read this way, the four styles of this lesson become four contracts. The table is our own reading, made with his idea.

| Style | What you forbid yourself to do | What you gain for it | What you now owe |
|---|---|---|---|
| Microkernel | Put a client's rule in the centre | A new client does not touch the others | Keeping a stable contract with the pieces |
| Pipeline | Let one step know about the next | Replacing a step without opening its neighbours | Translating everything into the shared format |
| Space-based | Wait for the database during the request | The peak does not queue at the write | Explaining what happens if the memory is lost |
| Micro-frontends | Release the whole screen at once | Each team chooses its own date | Making sure the pieces match |

The second column is the best sincerity test there is for a request for a style. Nádia, from the recipe site, said she wanted micro-frontends. Ask her whether she accepts **never again** releasing the whole screen at once. With a single team, the natural answer is "why would I do that?". She liked the gain and had not read the prohibition.

Fielding also describes what happens when nobody reads it. Projects adopt the architectural fashion of the moment and find out later whether the requirements asked for it. He calls this design by buzzword, and puts part of the habit down to not understanding **why** that set of constraints is useful [@fielding2000, p. 2]. The text is from 2000. The word of the moment has changed many times since.

## "Which style?" was always "for which problem?"
The studies that founded the subject already started there. Mary Shaw and Paul Clements opened a classification of styles, in 1997, by saying that each one suits certain classes of problem and none suits them all. Choosing would need two kinds of information: how to tell the candidates apart, and guidance on when to use each [@shaw1997]. Their classification took care of the first part and made a start on the second, with rules of thumb that already begin with the pain: *if your problem* splits into successive stages, consider a pipeline [@shaw1997, p. 10].

Two years earlier, Shaw had compared eleven designs of the same system, the cruise control of a car. Different styles led to designs with very different properties. The finding most useful to us is another one: the designs varied even **within** the same style, because the choice of style changes how the designer sees the environment around the system [@shaw1995].

Keep the consequence. The style does not arrive after the problem has been understood. It helps to decide what you will see as a problem. Whoever thinks in steps sees steps. Whoever thinks in plug-in pieces sees variations. That is why the order matters so much: describe the case **before** you say any name.

## What experienced people see first
In 1981, Michelene Chi, Paul Feltovich and Robert Glaser asked novices and experienced people in physics to sort problems into groups. The novices started from what the statement showed. The experienced started from the principle that solved the problem [@chi1981]. Read this way, two questions with the same figure may call for different solutions, and two with nothing in common in the figure, for the same one.

The comparison with architecture is ours, not the study's. It helps to name the most common mistake in this lesson. "There is a screen with several pieces" is appearance. "Three teams wait for the same date" is structure. "The system processes video" is appearance. "One step has to change without the others" is structure.

| Appearance that pulls towards the name | The style it suggests | The structure still to be checked |
|---|---|---|
| "We have many clients" | Microkernel | Does the rule change from one to another, or only the logo? |
| "Our process has steps" | Pipeline | Do the steps change place, owner or version? |
| "We get peaks" | Space-based | Does the peak hit the write, the read or the screen? |
| "The page is huge" | Micro-frontends | Who waits for whom to release? |

## Whoever tells you about the pain chooses its words
The same pain arrives in different forms depending on the chair of the person speaking. The table belongs to this lesson, and is there to remind you that one interview shows only one of the rows.

| Who tells it | How they tend to tell it | What they see well | What they do not see |
|---|---|---|---|
| Whoever writes the code | "The code is impossible" | Where the change hits | How many changes were worth making |
| Whoever runs operations | "It goes down every Friday" | The time, the frequency, what stopped first | Why the peak exists |
| Whoever sells | "We lost the client over the deadline" | The cost of waiting | Whether the wait was technical or for an approval |
| Whoever answers the public | "They ring to ask the same thing" | The effect on users | The cause |
| Whoever leads | "We need to modernise" | The pressure from outside | Almost everything else |

Nádia leads, and spoke like someone who leads. That does not diminish her request; it says that four chairs are missing. Two ten-minute conversations, one with whoever answers the public and one with whoever operates, cost less than any shell. And when two chairs mention the **same date**, the pain has stopped being an opinion.

## Forty delays read twice
A sign-making company delivered 40 jobs late in one quarter. A single system takes each order from drawing to installation. Lurdes, who runs the company, asked for two readings of the same list, without either person seeing the other's. Cida coordinates cutting and painting. Silas looks after the clients. The company, the people and the numbers in this scene are fictional.

Each marked, for every delay, the pain they saw: a **stage** that cannot move on its own, a **variation** for one client that disturbs the work of others, or neither.

| | Silas: stage | Silas: variation | Silas: neither |
|---|---|---|---|
| **Cida: stage** | 9 | 14 | 0 |
| **Cida: variation** | 2 | 11 | 0 |
| **Cida: neither** | 0 | 0 | 4 |

They agree on 24 of the 40, or 60%. That seems reasonable. But two people marking at random, with the same proportions, would agree on 37%. With chance removed, a little over a third of the possible agreement is left, a measure known as kappa, which here comes to 0.36.

Cida saw stages in 23 jobs and proposed a pipeline. Silas saw variation in 25 and proposed a microkernel, with one plug-in per client.

### The style also hands out desks
The first reading is that each pulled towards their own side. It is worth telling what each design would do for them. In the pipeline, painting becomes the stage that sets the pace, and Cida would have an argument for the post she has been requesting for a year. In the microkernel, Silas could promise a special rule without joining anyone's queue.

And each has a motive that is not self-interest. Cida receives drawings with the wrong measurements at six in the evening. Silas reads the email from the client who threatens to leave. Both describe faithfully the part they can reach.

The research on this changes its answer with the way the question is put. A 1958 study became famous for suggesting that executives see the problems of their own department. James Walsh revisited the idea thirty years later, with richer measures, and did not find managers so confined [@walsh1988]. Janice Beyer and colleagues repeated both and put much of the difference down to the **way of asking**: when encouraged to name more problems, managers see further. Experience could also hide subjects, and not only bring them forward [@beyer1997]. Of these two, we read the abstracts.

Lurdes had asked for one mark per delay. It was the question that narrowed the answer.

### The fourteen in the middle
She brought the two together in front of the 14 cases in which Cida saw a stage and Silas a variation. She changed the question: "what would have had to be different for this one to go out on time? Say everything you remember".

In eight, the answer was under neither mark. The work was ready and waited for the client to approve the colour sample. Sometimes for eleven days. Neither a pipeline nor a plug-in shortens that wait. The other six divided: four stages, two variations.

There were three reasonable decisions. Approve the pipeline, which serves 13 confirmed cases and Cida's post. Approve the microkernel, with another 13. Or approve no style at all and change the contract: the colour is approved before cutting, within three days.

Lurdes took the third, for 60 days, and stated its price aloud. Cida goes on without the post and with the six o'clock drawings. Silas will have to take to difficult clients a clause they did not ask for, and may lose one. The two proposals are kept with a return date, and not filed away with a compliment.

Sarah Kaplan followed from the inside how one company set its strategy, and saw disputes like this one decide more than the design: when readings do not match, people work to make their own prevail, and whoever succeeds also gains power [@kaplan2008]. It is the case of one company, and we read the abstract. It helps explain why postponing both styles displeased them both. Whoever names the pain often receives the keys to the building work.

::: exercicio Hand back the reading without giving offence
Write to Cida and Silas, in a single message, what Lurdes decided. Up to seven sentences. Both need to recognise their own work in it.
:::
::: solucao
One version: "Thank you for the two readings; it was the difference between them that showed what was missing. You marked the same 40 delays, and in 14 each of you saw a different pain. When the three of us looked at those 14, eight were waiting for the client to approve the colour. For 60 days, we will approve the colour before cutting. That postpones the pipeline and the plug-ins per client, and I know that Cida keeps the wrong drawings at the end of the day and that Silas has a hard conversation ahead with two clients. On 2 March we will redo the count together. If stages or variations pass ten cases, the matching proposal comes back with priority."

**Marking, from 0 to 5.** Uses the disagreement as a finding, and not as somebody's mistake (1). Gives the number that changed the decision (1). Says what each person loses (2, one per person). Sets a date and a criterion for coming back (1).
:::

**One step up.** A principal asks for two readings before accepting the name of a style, and looks first at the cell where they fight. A director notices that she learned the size of the problem from a request for a post and a threat from a client. If the only way to get people or autonomy in the company is to propose building work, she will go on receiving building work.

## The other side: what if the problem is not ready to be recognised?
There is a respectable theory that casts doubt on the title of this lesson. Paul Ralph brings together two ways of explaining how software is designed. In the first, the rational one, there are goals, constraints and a search for the best option. In the second, the empirical one, there is a fallible person, with ambiguous goals, who explores solutions by improvising. His theory describes the work as a coming and going: organising what is perceived of the context, refining **at the same time** the understanding of the context and that of the possible solutions, and building [@ralph2013sci, p. 1-3].

If that is right, "first the problem, then the style" is a queue that does not exist. We only find out what hurt when we sketch a remedy.

::: debate First the problem, or both together?
**For the order.** Whoever starts with the name of the style looks in the case for whatever confirms the name. The part about predictions brings experiments that show this in other professions.

**For the coming and going.** A sketch is a question. While drawing micro-frontends for Nádia, within ten minutes somebody asks "and who owns this piece?", and the lack of teams shows up before any building work.

**Where each is right.** The coming and going describes well how people **think**. The order is a rule about what people **sign**. Sketch as much as you like, including with your favourite style. Before the proposal goes on paper, go back and write the force, the limit and the measurement without using the name of any style. If the sentence does not stand on its own, the sketch taught you something and has not proved anything yet. This reconciliation belongs to the lesson.
:::

The most radical relative of this argument, that many requirements do not even exist, is in [aula:atributos].

# imagine
## The toolbox is right about the question and misleading about the rest
**Where it is right.** Nobody chooses between a saw and a jack by comparing their qualities. The situation decides. That is why a table of stars, on its own, is of little help at this moment: it compares tools, and the doubt is about the car that will not move.

**Where it misleads.** A tool goes back in the box after use. A style stays. A jack raised by mistake comes down in a minute; the shell that joins pieces of a screen will be maintained for years, by people who were not in the conversation. The question about the way back belongs to [aula:reversivel].

**What it hides.** In the garage, the stuck object is in plain view. In software, the pain arrives as a story, and whoever tells it has already chosen the words. The toolbox does not teach you to be wary of the account, and a good part of the work of recognising is exactly that.

# preveja
## The first idea stays in charge after you think you have dropped it
Dário predicts micro-frontends because he heard "screen". If somebody asks him to consider other options, he will say that he has, and he will be sincere. An experiment with chess shows how this works.

Merim Bilalić, Peter McLeod and Fernand Gobet gave strong players a problem with two solutions: a famous one, in five moves, and a less familiar one, in three. The task was to find the shorter. Those who saw the problem with both solutions found the famous one in 37 seconds, on average, and stated that there was none shorter. All of them said they had kept looking. The camera that followed their eyes told another story: they went on looking at the squares of the solution they already had [@bilalic2008, p. 12-13].

When the famous solution was taken off the board, the same group found the short one. The knowledge was there. It was the first idea that covered it. In an earlier work, which the article summarises, the size of this effect was compared to a drop of about three standard deviations in skill, which is a chasm [@bilalic2008, p. 6-7].

The same earlier work brings good news. Grandmasters did not fall for that problem: they all found the short solution. They fell for others, in which the better solution was better hidden [@bilalic2008, p. 7]. Experience pushes the error further away. It does not remove it.

These are small groups, in a game with a right answer, and architecture rarely has one. What carries over is the form of the error: **the person does not notice that they have stopped looking**. Asking for "think of alternatives" does not solve it, because they believe they already have. It works better to take the solution off the board: "suppose micro-frontends are forbidden in this company; what would you propose?".

## What comes first in the account shortens the listening
Medicine has studied for decades what happens when a striking detail appears at the start of the story. A 2026 trial, with 58 fourth-year medical students and 12 written cases, compared three versions of the same case: without the misleading detail, with it at the start and with it at the end.

| Version of the case | Mean accuracy (0 to 1) | Time per word |
|---|---|---|
| No misleading detail | 0.27 | 0.49 s |
| Detail at the start | 0.11 | 0.44 s |
| Detail at the end | 0.17 | 0.46 s |

The numbers are from the article [@alessa2026]. With the detail at the start, accuracy fell by 61% and people read the rest **faster**. The research team interprets the haste as premature closure: the hypothesis had already been accepted, and what came later received less attention. They themselves warn that the haste also fits another explanation, that of someone who reads only to confirm.

With the detail at the end, accuracy also fell, by 36%, and the time could not be told apart from the clean case. The haste appeared only when the detail came first.

Three limits before you take this to the office. They were students. The instructions asked for speed and said that the first impression is often right, which may have increased the effect. And the difference between start and end, in accuracy, was not statistically significant.

The translation to our case happens every day. Nádia opened the conversation with the name of the style. "I want micro-frontends" is the striking detail in the first line. If the consultancy starts there, it reads the rest faster. A cheap countermeasure, proposed by this lesson, changes the order of the interview: *tell me about the last time it hurt; what number shows it; and, last of all, what you thought of doing*.

The same article ends with a remark that justifies this whole lesson. In earlier studies by the group, the effect did not appear when the person knew well the findings that **distinguish** diseases that look alike [@alessa2026]. Knowing a great deal about each disease was not enough. You had to know what separates one from another.

## Mixed practice feels worse and teaches you to choose
Almost all material on styles teaches in blocks: one chapter for each, with examples that suit only that one. Whoever finishes the microkernel chapter gets every microkernel exercise right, and that means nothing. The chapter had already given the answer.

The largest classroom test we found was done in mathematics, with 54 seventh-grade classes. One month after the last review, in an unannounced test, those who had received sheets with mixed types scored 61%, and those who had received sheets in blocks, 38% [@rohrer2020, p. 2]. [aula:revisao14] discusses that study from the inside, with its limits. What matters here is the authors' explanation, which works as a definition of recognising: in mixed practice, the person has to **choose** the strategy, and not only carry it out [@rohrer2020, p. 6].

Rose Hatala, Lee Brooks and Geoffrey Norman had seen something similar in medicine, with the reading of electrocardiograms. Students who practised with examples of several categories mixed together got 46% of the new cases right. Those who practised one category at a time got 30% [@hatala2003].

The meta-analysis of the subject cools the enthusiasm a little and says where it holds. Matthias Brunmair and Tobias Richter brought together 59 studies. The average effect was moderate, 0.42 of a standard deviation, and in studies with mathematical tasks, 0.34. With explanatory texts, no effect could be claimed. With word lists, the block won. And mixing helped **more** when the categories were like each other [@brunmair2019].

Both ends of that result concern us. Microkernel and pipeline look alike when drawn, which favours mixing. But an architecture case arrives in writing, and with text the gain is uncertain. None of these studies dealt with software. The part "Your turn" brings twelve shuffled cases because of this bet, and not because of a proof. If they seem harder than the examples in each separate lesson, that is to be expected: in a study with undergraduates, most people judged the calendars with little mixing to be the better ones [@hartwig2022].

## Whoever proposes has an interest too, and it tends to stay quiet
There is a less cognitive reason for the name to arrive before the pain. [aula:estilos] shows that many people see a career advantage in using fashionable technology. The same questionnaire brings a more uncomfortable number. Among the 558 people who answered from the technical side, about 20% said they had at some point chosen a fashionable technology **knowing** that it was not ideal for the case [@fritzsch2021, p. 5].

When the question was what weighs in the choice, the requirements of the system came first, with a mean of 3.54 on a scale from 1 to 4, and fashionable technology got 1.72 [@fritzsch2021, p. 5]. The two answers live side by side. The sample was of those willing to answer, about 90% of them in Germany, with 102 students among the people on the technical side, and what is measured is what they say [@fritzsch2021, p. 4 and 8].

Do not read this as an accusation. Dário wants to learn, and learning is a legitimate reason. The problem is when it does not appear in the minutes. "Part of the gain of this choice is that the team learns" can be discussed, given a price and given a limit. Hidden behind "it is best practice", it cannot.

# rodar
## A sign that shows up in everybody separates nobody
Aurora demands both signs. Why not one, if it is strong? The answer depends on a property that signs have and that is almost never written beside them: **how often they show up in those who do not have the pain**.

Call $E$ the hypothesis "this client has the pain that the style solves" and $s$ an observed sign. Bayes' rule, written in odds, says:

$$ \frac{\Pr[E \mid s]}{\Pr[\bar{E} \mid s]} = \frac{\Pr[E]}{\Pr[\bar{E}]} \times \frac{\Pr[s \mid E]}{\Pr[s \mid \bar{E}]} $$

The last fraction is the **likelihood ratio**. It is everything the sign has to say. If the sign appears equally often in those who have the pain and those who do not, the fraction is 1, and hearing it changes nothing, however emphatic the tone.

The program compares two versions of the same subject, one that is heard and one that is measured. The frequencies are invented for the lesson: they assume that six out of ten clients need no special style at all.

```python rodar
prior = {
    "none": 0.60,
    "microkernel": 0.10,
    "pipeline": 0.10,
    "space-based": 0.10,
    "micro-frontends": 0.10,
}

# how often the sentence appears in each type of client
signs = {
    "'we get peaks'": (0.50, 0.50, 0.50, 0.95, 0.50),
    "peak measured above what the database writes": (0.02, 0.02, 0.03, 0.80, 0.02),
    "'many people touch the screen'": (0.40, 0.40, 0.40, 0.40, 0.95),
    "finished change waited for another team, in days": (0.05, 0.08, 0.05, 0.05, 0.75),
}

for phrase, freq in signs.items():
    weight = {e: prior[e] * f for e, f in zip(prior, freq)}
    total = sum(weight.values())
    who = max(list(prior)[1:], key=weight.get)
    print(phrase)
    print(f"   {who}: {100 * weight[who] / total:.0f}%   none: {100 * weight['none'] / total:.0f}%")
```

```svg alt="Bars. After hearing the phrase we get peaks, space-based has 17 per cent and none has 55. After measuring the peak above the database, 81 and 12" legenda="Compare the two bars in each panel. The phrase you hear leaves “none” in front. The measurement reverses the order. The frequencies are invented."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">heard: “we get peaks”</text><text x="12" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">space-based</text><rect x="150" y="36" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="36" width="34" height="24" rx="4" fill="#facc15"/><text x="392" y="54" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">17%</text><text x="12" y="86" font-size="15" fill="#a9b7c6" text-anchor="start">none</text><rect x="150" y="68" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="68" width="110" height="24" rx="4" fill="#94a3b8"/><text x="392" y="86" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">55%</text><text x="12" y="126" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">measured: more than it can write</text><text x="12" y="156" font-size="15" fill="#a9b7c6" text-anchor="start">space-based</text><rect x="150" y="138" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="138" width="162" height="24" rx="4" fill="#facc15"/><text x="392" y="156" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">81%</text><text x="12" y="188" font-size="15" fill="#a9b7c6" text-anchor="start">none</text><rect x="150" y="170" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="170" width="24" height="24" rx="4" fill="#94a3b8"/><text x="392" y="188" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">12%</text><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">before hearing it: 10% against 60%</text></svg>
```

"We get peaks" takes space-based from 10% to 17%, and the answer "no special style" stays in front. The peak **measured against the limit of the database** takes it to 81%. It is the same subject, and the difference lies in how many clients without the pain would say the same sentence.

A rule for interviews comes out of this. Before you note down a sign, ask: *would a client without this problem say this too?* If so, the sign is good for carrying on the conversation and no good for deciding.

The question is less natural than it looks. Richard Anderson and Michael Doherty study what people look for when they already have one clue. Their example: you know that 70% of the genuine paintings by an artist are landscapes and want to know whether a painting is genuine. The missing information is how many of the **fakes** are landscapes. The tendency is to ask for something else: how many of the genuine ones are watercolours [@anderson2023]. People gather more clues about the hypothesis they already hold and do not ask about its rival.

In architecture, the habit has a recognisable form. Whoever suspects space-based asks about more peaks. They should be asking how many systems **without** this problem also get peaks.

## Two signs that tell the same story are worth one
The sum suggests a dangerous short cut: gather many signs and multiply the ratios. That only holds when one sign brings news that the other did not. For two signs $s_1$ and $s_2$, the joint ratio is

$$ \frac{\Pr[s_1, s_2 \mid E]}{\Pr[s_1, s_2 \mid \bar{E}]} = \frac{\Pr[s_1 \mid E]}{\Pr[s_1 \mid \bar{E}]} \times \frac{\Pr[s_2 \mid s_1, E]}{\Pr[s_2 \mid s_1, \bar{E}]} $$

This is the definition of conditional probability, applied above and below. Read the second fraction: it asks about the second sign **in those who have already shown the first**. If the site was slow on Friday, clients complained on Friday. The complaint almost always follows the slowness, whatever the cause. The second fraction is 1, and the second sign adds nothing.

```python rodar
def certainty(prior, *ratios):
    odds = prior / (1 - prior)
    for r in ratios:
        odds *= r
    return round(100 * odds / (1 + odds))


# in a hundred clients with and without the pain, how many show it
slow = 0.90 / 0.30

# complaint: 95% of those who were slow, 5% of the others
with_pain = 0.90 * 0.95 + 0.10 * 0.05
without = 0.30 * 0.95 + 0.70 * 0.05
alone = with_pain / without  # the ratio seen in isolation
after_slow = 0.95 / 0.95

# the database refused writes, among those that were slow
refusal_after_slow = 0.80 / 0.10

print("slowness only:", certainty(0.10, slow), "%")
print("plus the complaint, wrong sum:", certainty(0.10, slow, alone), "%")
print("plus the complaint, right sum:", certainty(0.10, slow, after_slow), "%")
print("slowness and refusal by the database:", certainty(0.10, slow, refusal_after_slow), "%")
```

The numbers are invented. The wrong sum almost doubles the certainty, from 25% to 47%, with a complaint that only repeats the slowness. The refusal by the database takes it to 73%, because it explains **where** it hit, and much slowness has another cause.

This is where Aurora's rule shows its best design. The two signs of each style come from different places: one speaks of what grows or varies, and the other of what the current design cannot take. "Many teams" and "same screen" are separate facts. But "we get peaks", "the site goes down in the sale" and "the board complained about the sale" are three sentences and one fact. When you fill in the sheet, run the test: *if the first sign is true, would I still have any doubt about the second?* No doubt, no new sign.

## Why Aurora's bar is high
It remains to say how sure you need to be. Proposing a special style to someone who does not need it costs $c$: the building work, the monthly operation and the way back. Not proposing to someone who needs it costs $b$: the pain goes on for a while longer, until the sign is reviewed. It is worth proposing when the expected gain exceeds the expected loss:

$$ p\, b > (1-p)\, c \quad\Longleftrightarrow\quad p > \frac{c}{b+c} $$

If the error of complicating costs three times the error of waiting, the cut-off is $3/4$. At 17% you propose nothing. At 81%, you propose. If the two errors cost the same, the cut-off falls to a half.

The rule of the two signs is a pocket version of this sum. It works well when waiting is cheap, which is Nádia's case. It works badly when the date is unforgiving. A stadium that will open sales for a final three weeks from now will have no second chance to measure the peak, and there one strong sign, with the second only probable, may be enough. If you change the cut-off, write down why: the change is a claim about the cost of waiting, and somebody may contest it.

## The pairs most often confused
To recognise is above all not to confuse. These five pairs account for a good part of the arguments. Each has a question that separates the two.

**Plug-in piece or step?** An invoice reader with "client A's rule, client B's rule" and a converter with "clean, split, translate" look the same when drawn: a set of modules you can switch on and off. The question is: *in a single request, how many of them run, and does the order change the result?* If a request uses **one** or a few, and the order does not matter, they are plug-in pieces. If it goes through **all** of them, in sequence, they are steps. The next part proves that there is an exact test for this.

**Step or notice?** An order that "goes through" payment, stock and delivery may be a sequence, or a piece of news that three departments listen to. The question is: *does the second need what the first produced?* If it does, it is a step. If all three need the same original news, nobody is ahead of anybody, and the conversation belongs to [aula:eventos].

**Wide peak or deep peak?** A million people buying a million different books is a wide peak. A million people wanting the same 40 thousand seats is a deep peak. In-memory data shared out among machines solves the first. In the second, everyone knocks on the same door. If a fraction $h$ of the requests competes for a single item, and one machine serves $\mu$ requests a second, no number of machines gets past $\mu/h$ requests a second without changing the rule of the item, because the machine that holds that item receives $h$ of everything. With $h = 20\%$, the ceiling is a gain of five machines. The question that separates them: *which is the most disputed item, and what share of the requests does it receive?* What to do about it is in [aula:spacebased].

**Writing or reading?** Much of the pain of "the database cannot cope" is about reading: the same list of films, requested a thousand times. A copy kept close to the reader solves this with far less work. The question: *in the worst minute, how many requests write?* Martin Fowler makes a similar distinction when he discusses the architecture of the LMAX exchange: many sites show existing information to a lot of people, and the challenge there tends to be getting the copies right, while LMAX dealt with events that **change** the world [@fowler2011].

**Large screen or trapped release?** A slow page, code that is hard to find and mismatched visuals are screen pains. None of them is the pain of micro-frontends. The question: *in the last change, how many days did the finished part wait for another team?* Zero days closes the subject, with fifty teams or with one.

## Five questions, in this order
The order goes from the fact that is cheapest to check to the dearest. Stop at the first one that brings the style down.

```svg alt="Five questions in a column. Each has an exit to the right that ends the talk about style. Only a case that passes all five reaches a proposal" legenda="Go down while there is an answer. In red, what to do when it is missing. Every exit costs less than a style."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><rect x="10" y="14" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="37" font-size="15" fill="#e6edf3" text-anchor="start">1. What happened?</text><path d="M194 32h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 32l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="37" font-size="15" fill="#fb8b8b" text-anchor="start">no episode: a worry</text><path d="M100 52v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 65l-6 -8h12z" fill="#34d399"/><rect x="10" y="66" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="89" font-size="15" fill="#e6edf3" text-anchor="start">2. Where did it hit?</text><path d="M194 84h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 84l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="89" font-size="15" fill="#fb8b8b" text-anchor="start">short of people: no style</text><path d="M100 104v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 117l-6 -8h12z" fill="#34d399"/><rect x="10" y="118" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="141" font-size="15" fill="#e6edf3" text-anchor="start">3. What is growing?</text><path d="M194 136h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 136l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="141" font-size="15" fill="#fb8b8b" text-anchor="start">nothing: a local fix</text><path d="M100 156v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 169l-6 -8h12z" fill="#34d399"/><rect x="10" y="170" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="193" font-size="15" fill="#e6edf3" text-anchor="start">4. What have you tried?</text><path d="M194 188h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 188l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="193" font-size="15" fill="#fb8b8b" text-anchor="start">nothing: go up one step</text><path d="M100 208v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 221l-6 -8h12z" fill="#34d399"/><rect x="10" y="222" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="245" font-size="15" fill="#e6edf3" text-anchor="start">5. Will ops accept it?</text><path d="M194 240h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 240l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="245" font-size="15" fill="#fb8b8b" text-anchor="start">no: stop</text><path d="M100 260v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 273l-6 -8h12z" fill="#34d399"/><rect x="10" y="274" width="182" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="101" y="297" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">propose the style</text></svg>
```

1. **What happened last time?** Ask for an episode, with a date. With no episode there is no pain, there is a worry. A worry can be legitimate and calls for another conversation, the one about risk.
2. **Where did it hit?** File, seam, table or calendar. If it hit people who were missing or a decision that never came, no style helps.
3. **What is growing?** Clients, steps, requests a minute, teams. If nothing grows or varies, a local fix solves it for good.
4. **What have you already tried that is cheaper than this?** The style competes with the step below it, and not with nothing. The ladder for each pain comes right after this list.
5. **Who will operate it, and what did that person say?** Take the second column of the table of prohibitions and read it aloud.

| Pain | First step | Second step | The style comes in when |
|---|---|---|---|
| The rule varies per client | A value in a table: price, colour, deadline | An options screen, with few combinations | The variation is in the **rule**, and the combinations no longer fit in a test |
| One step needs to change alone | One function per step, in the same program | A written format between the steps | The steps have different speeds, owners or machines |
| The peak hits the write | An index, writing in batches | A queue that takes it now and confirms later | The person needs the answer at once, and the database cannot cope |
| Teams wait for the same date | A folder and an owner per area | Parts switched off by a flag, released together | The waiting goes on, measured, after that |

The steps belong to this lesson. Skipping one is not forbidden; it is an explanation you owe.

Nádia stopped at the first: the page was slow because of the photos. It took Dário one phone call to find out. The visit Aurora would pay to the invoice reader gets through all five, and that is why the microkernel stays.

## The visit to the invoice reader, with the five questions
Aurora went to see Wagner. The conversation lasted twenty minutes, and the sheet came out of it. The case and the numbers are fictional.

**Aurora:** What was the last change that gave you a headache?
**Wagner:** A cooperative wanted invoices due on a Saturday to count as Monday. We changed the due-date calculation.
**Aurora:** And what hurt?
**Wagner:** Two other clients started accepting late payment with no penalty. We heard about it by phone, on the 9th.
**Aurora:** How many changes like that a month?
**Wagner:** About six. Four are from a single client.
**Aurora:** What have you already tried?
**Wagner:** A settings screen. It started with five options. Today there are sixty-one, and nobody knows which can be on together.
**Aurora:** If each client's rule becomes a separate piece, you are forbidden to put a client's rule in the reader. Even in a hurry, on a Friday.
**Wagner:** Friday is when it is good to be forbidden.

| Field | Invoice reader |
|---|---|
| Force | The rule changes per client: six changes a month, four of them from a single client |
| Limit | The due-date calculation is one for everybody |
| Measurement | The 9th: two clients affected by a change for a third |
| Cheapest thing already tried | Settings screen; 61 options, unknown combinations |
| Prohibition accepted | No client rule in the core, by those who operate it |
| Where it begins and ends | Only the calculation; reading and sending stay the same |
| Undo if | In six months, more than half of the changes require touching the core |

The answer about the settings screen is the most informative. Sixty-one on-off options would give more than two quintillion combinations, and nobody tests that. It shows that the variation has already beaten the cheap remedy. Without that row, the microkernel proposal would be a good-looking guess. And the last row reverses the burden: if the changes keep hitting the centre, the cut was made in the wrong place, and the sheet says how to find out.

::: experimento Measure your false alarm rate
Gather ten style proposals made in your company in recent years. For each one, write down only the facts that existed **before** the proposal. Ask two people who did not take part to say, for each case, whether the force, the limit and the measurement were there. Count how many proposals had all three. Then look, among the projects that stayed with the ordinary design, for how many had all three and nobody proposed anything. The first number shows the excess of zeal for names. The second shows the pain that nobody saw.
:::

# linhas
## Lines 1 and 2: there is an exact test to tell pieces from steps
"Stable core with variation" and "ordered steps" sit side by side on Aurora's sheet, and when drawn both become a set of replaceable boxes. What separates them is **order**. This can be said precisely.

Think of each module as a function that receives a state and returns another. Two functions $f$ and $g$ **commute** when $f(g(x)) = g(f(x))$ for every state $x$. Applying a 10% discount and then adding a fixed fee is not the same as doing the reverse. Marking the language and marking the cover colour commute.

::: teorema When order is not part of the problem
Let $\mathcal{F}$ be a finite set of modules. The result of applying any selection of modules from $\mathcal{F}$ does not depend on the order if, and only if, the modules commute in pairs.
:::

::: demonstracao
*If they commute in pairs, the order does not matter.* Take a selection of modules and two orders for it. Any order turns into any other by swapping neighbours: take the module that should be first to the front, one position at a time, then the second, and so on. Each swap of neighbours replaces $f \circ g$ with $g \circ f$ in the middle of the composition, and this does not alter the result, because the two commute.

*If the order does not matter for any selection, they commute in pairs.* Apply the hypothesis to the selections of two modules. It says exactly that $f(g(x)) = g(f(x))$ for every $x$.
:::

The expression "any selection" cannot be left out. Testing only the full list misleads. If one of the modules sets everything to zero and the others leave zero as it is, every order of the full list ends in zero, and even so two of the others may not commute with each other. On the day a client switches off the module that sets to zero, the order matters again, and nobody will be expecting it.

```python rodar
from itertools import combinations


def discount(b):
    return {**b, "amount": b["amount"] - b["amount"] // 10}


def fee(b):
    return {**b, "amount": b["amount"] + 500}


def language(b):
    return {**b, "language": "en"}


def file(b):
    return {**b, "file": f"{b['amount']}.txt"}


modules = [discount, fee, language, file]
sample = [{"amount": v} for v in (0, 990, 12_345, 80_000)]

for f, g in combinations(modules, 2):
    equal = all(f(g(x)) == g(f(x)) for x in sample)
    print(f"{f.__name__:9} {g.__name__:9}", "either way" if equal else "the order matters")
```

Discount, fee and file depend on the order among themselves: they are steps, even if somebody has called them *plug-ins*. Language commutes with all of them: it is a plug-in piece. The same product can have both types, and then the honest drawing shows one stretch in sequence and one loose set.

The sample has four values. Passing it does not prove that the modules always commute; failing it proves that they do not. For a real case, use last week's requests as the sample.

## How many orders you need to document
With four modules there are 24 possible orders. Nobody is going to test 24, and nobody needs to. Only the pairs that do **not** commute matter.

::: teorema The order that matters is that of the pairs that clash
Take a list of different modules, each used once. If two orders put every pair that does not commute in the same relative position, they produce the same result for every input.
:::

::: demonstracao
Let $u$ and $v$ be the two orders. Let $a$ be the first module of $v$. In $u$, there are some modules before $a$. All of them come after $a$ in $v$. So each one is in a different relative position in the two orders and, by hypothesis, commutes with $a$. We can take $a$ to the front of $u$ by swapping neighbours that commute, without changing the result. The relative position of the other pairs stays as it was. Remove $a$ from both lists and repeat with what is left. In the end, $u$ has turned into $v$.
:::

The idea has a family. Lists in which certain pairs may swap places are studied in mathematics and computing under the name of *traces*, and serve as a basic model for systems in which things happen at the same time [@abbes2015, p. 1-2]. The proof above is a small case, written for this lesson.

The gain is practical. Draw one dot per module and a line between the pairs that do not commute. **Each line is a decision to record; each missing line is freedom.** A group of dots with no link to the rest is a separate pipeline. A loose dot is a plug-in piece.

```svg alt="Three modules, discount, fee and file, linked in pairs. The language module stands alone with no line" legenda="A line joins two modules that do not commute. The triangle is a small pipeline. The loose one fits anywhere."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M90 60L250 60" stroke="#fb8b8b" stroke-width="3"/><path d="M90 60L170 170" stroke="#fb8b8b" stroke-width="3"/><path d="M250 60L170 170" stroke="#fb8b8b" stroke-width="3"/><rect x="44" y="41" width="92" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="90" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">discount</text><rect x="204" y="41" width="92" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="250" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">fee</text><rect x="124" y="151" width="92" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="170" y="175" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">file</text><rect x="302" y="96" width="90" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="347" y="120" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">language</text><text x="170" y="216" font-size="15" fill="#fb8b8b" text-anchor="middle">stages: three pairs to decide</text><text x="347" y="160" font-size="15" fill="#34d399" text-anchor="middle">add-on</text></svg>
```

```python rodar
from itertools import combinations, permutations

steps = {
    "discount": lambda b: {**b, "amount": b["amount"] - b["amount"] // 10},
    "fee": lambda b: {**b, "amount": b["amount"] + 500},
    "language": lambda b: {**b, "language": "en"},
    "file": lambda b: {**b, "file": f"{b['amount']}.txt"},
}


def apply(order, b):
    for name in order:
        b = steps[name](b)
    return tuple(sorted(b.items()))


def count(entry):
    clash = [p for p in combinations(steps, 2) if apply(p, entry) != apply(p[::-1], entry)]
    orders = list(permutations(steps))
    classes = {tuple(o.index(x) < o.index(y) for x, y in clash) for o in orders}
    outputs = {apply(o, entry) for o in orders}
    return len(orders), len(clash), len(classes), len(outputs)


orders, clash, classes, outputs = count({"amount": 12_345})
print("possible orders:", orders)
print("pairs that do not commute:", clash)
print("real choices:", classes)
print("different results:", outputs)
```

Out of 24 orders, six choices remain, and the six give different results. Three sentences in a decision record settle the matter: the fee goes in after the discount, the file is generated last, the language can come anywhere. The first two already fix the three pairs.

In practice, the test pays for itself. A system of *plug-ins* in which order matters, and in which nobody wrote that down, produces the worst complaint there is: "it works at the company next door". Both installed the same pieces in a different order.

## Line 3: "fits in memory" has two lines of small print
Two signs need checking before they become space-based. The peak has to hit the write, and the most disputed item cannot receive a large share of the requests, by the sum of the deep peak in the previous part. And "fits" has to hold with copies and with headroom, on the day of the peak, and not on the monthly average. The sums for memory, copies and loss are in [aula:spacebased].

## Line 4: the pain is about the calendar
"Many teams on the same screen" is the only one of the four signs that does not appear in the code. It appears in the diary. That is why the evidence is a list of dates: when the part was ready, when it went out, and what it waited for. A list with eight changes is already enough to see whether the pattern exists. [aula:microfront] shows the price per team.

## Lines 5 to 7: why not add up the signs
Dário wanted to choose the style with most signs. The part "Break it on purpose" shows that this hides the answer "none". There is a second reason. The signs of the same style are not worth the same: "we get peaks" and "measured peak" would count one point each, and the program in the previous part showed that one tells us almost nothing and the other decides. Adding signs of unequal strength is the subject of [aula:matrizestilo].

## The festival, with money: when two styles are worth more than one
The first pass's challenge gave one style to each part of the festival. The sum is still missing. Call $u_p(s)$ the yearly value of using style $s$ in part $p$. If the whole system uses a single style, the best you can get is the largest total. If each part chooses, the best is the sum of the largest values.

::: teorema Choosing by part is never worth less, before you pay for joining
For any table of values, $\displaystyle\max_s \sum_p u_p(s) \;\le\; \sum_p \max_s u_p(s)$. Equality holds if, and only if, there is a style that is the best in every part.
:::

::: demonstracao
For each style $s$ and each part $p$, $u_p(s) \le \max_t u_p(t)$. Adding over $p$, the total of $s$ does not exceed the sum of the largest values. This holds for every $s$, including the one with the largest total. If there is equality, the style with the largest total reaches the maximum in each term, because a sum of numbers that do not exceed their limits only reaches the sum of the limits when each one reaches its own. The converse is immediate.
:::

David Garlan and Mary Shaw were already noting, in 1994, that most systems combine several styles [@garlan1994, p. 15]. The theorem gives one reason. It does not say that mixing pays. The difference between the two sides is the **gross** gain of the mixture, and joining has a price: one more way of releasing, of watching, of hiring, of explaining to whoever arrives.

The festival now has a third part, the preparation of the trailers. The values, in thousands of pounds a year, are invented.

| Part | Modules | Space-based | Micro-frontends | Pipeline |
|---|---|---|---|---|
| Sales | 100 | 260 | 90 | 60 |
| Catalogue | 120 | 40 | 170 | 50 |
| Trailers | 90 | 30 | 60 | 130 |
| One style for everything | 310 | 330 | 320 | 240 |

With a single style, the largest gross value is space-based everywhere, with 330, and the catalogue is dreadful. Choosing by part, the gross value is $260 + 170 + 130 = 560$. Suppose each special style costs 60 a year to live alongside the rest. Then space-based everywhere is left with 270 and loses to the modules.

```svg alt="Four columns. Modules everywhere leave 310. Sales only, 410. Sales and catalogue, 400. All three, 380. The joining cost grows from 0 to 180" legenda="The full height is the gross value and always grows. The solid part is what is left after joining, and the largest is the second."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">thousand pounds a year, by design</text><rect x="20" y="127" width="76" height="99" fill="#6aaeff"/><text x="58" y="150.8" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">310</text><text x="58" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">modules</text><text x="58" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">all over</text><rect x="114" y="95" width="76" height="131" fill="#34d399"/><text x="152" y="118.80000000000001" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">410</text><rect x="114" y="76" width="76" height="19" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="152" y="90.20000000000002" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">60</text><text x="152" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">sales</text><text x="152" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">only</text><rect x="208" y="98" width="76" height="128" fill="#6aaeff"/><text x="246" y="122.0" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="208" y="60" width="76" height="38" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="246" y="83.8" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">120</text><text x="246" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">sales and</text><text x="246" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">catalogue</text><rect x="302" y="104" width="76" height="122" fill="#6aaeff"/><text x="340" y="128.39999999999998" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">380</text><rect x="302" y="47" width="76" height="58" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="340" y="80.6" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">180</text><text x="340" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">all three</text><text x="340" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">special</text><path d="M12 226H388" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="280" width="14" height="14" rx="2" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="60" y="293" font-size="15" fill="#e6edf3" text-anchor="start">left over</text><rect x="190" y="280" width="14" height="14" rx="2" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="210" y="293" font-size="15" fill="#e6edf3" text-anchor="start">joining cost</text></svg>
```

| Design | Gross | Joining | Left over |
|---|---|---|---|
| Modules everywhere | 310 | 0 | 310 |
| Only sales special | 470 | 60 | **410** |
| Sales and catalogue special | 520 | 120 | 400 |
| All three special | 560 | 180 | 380 |

The best design gives a special style to **one** part. The catalogue would gain 50 with micro-frontends and pay 60. The rule that follows is short: *a part only trades the ordinary style for a special one if **its own** gain pays for **its own** joining*. Comparing the all-special system with the all-ordinary one, 380 against 310, would lead you to approve three styles where one yields more.

And the price of joining decides more than it seems. If it falls to 30, because the company already has a shell and a common way of releasing, the design with all three special rises to 470 and moves to the front. It is an honest reason for two companies with the same festival to arrive at different designs.

The first pass put micro-frontends in the catalogue because both signs were there. The two answers are compatible: the signs say that the pain exists, and the sum says whether it is worth paying for it now.

## Joining styles in a chain: the price of one is the force of the next
When somebody proposes two styles together, one question separates combination from accumulation: **does the second pay a bill of the first, or did it only come in the same suitcase?**

The best public example is the web, put together by Fielding one constraint at a time; [aula:estilos] goes through the whole sequence. Two steps are enough for our question. Forbidding the server to keep the conversation between one request and the next made recovery from failure less costly and created a new pain, the repetition of data on the network. The next constraint, saying whether each response may be kept, was added to gain efficiency on the network [@fielding2000, p. 78-80]. The price of one rule became the force of the other.

Test the pair in the festival. In-memory sales create a price: the number of seats seen by the rest of the system may be out of date. Does the catalogue divided into pieces pay that bill? No. It solves another pain, in another place. These are two styles side by side, not a chain, and each has to justify itself alone. A queue at the entrance to sales does pay: it holds the people arriving while the memory confirms. That pair is a chain.

And there is the good surprise. A combination can produce the gain of a style that nobody chose. A common interface plus layers gives the web properties similar to those of pipes and filters: an intermediary can read and transform what goes by [@fielding2000, p. 83-84]. Before you add the third style, check whether its effect is not already in the house.

## Real systems are mixtures with a boundary
Four open products document their own mixture. The readings in terms of style belong to the lesson; the facts come from the documentation, read on 29 December 2026.

| Product | What the documentation says | The mixture |
|---|---|---|
| GStreamer, for audio and video | The core offers a *plug-in* architecture and a pipeline architecture; there are over 250 *plug-ins* and more than 1,000 elements [@gstreamer2026] | A microkernel that supplies the steps of a pipeline |
| Envoy, for network traffic | A filter is a module in a sequence that handles the request, with an explicit analogy to Unix pipes [@envoy2026] | A pipeline whose steps are plug-in pieces |
| VS Code, an editor | Extensions run in a host of their own, which stops them from slowing down startup or the interface [@vscode2026] | A microkernel with failure isolation |
| Backstage, an internal portal | On the screen, the pieces talk through composition; on the server, only over the network, each one as a service [@backstage2026] | A microkernel on the screen, services behind |

GStreamer and Envoy combine the two styles that are most often confused, and in distinct roles. Plugging in settles **where** the steps come from. The sequence settles **in what order** they work. In Envoy, the documentation says that the response passes through the filters in the opposite order to the request [@envoy2026]: order is part of the contract, and only plugging in is free.

Backstage shows the third thing that a single name hides. The word *plug-in* appears on the screen and on the server with **opposite contracts**: on one side, the pieces are composed; on the other, they are forbidden to speak to each other through code. If somebody says "it is a *plug-in* system", you still have to ask which of the two.

## At the join, five questions
[aula:estilos] describes the ways of mixing and tells the case of the four good parts that took two years to talk to each other. The cause, there, was assumptions that nobody had written down, grouped into four families: about the parts, about the connections, about the overall design and about the order of assembly [@garlan1995, p. 3-4]. The list below takes the idea to the join between two styles in the same product. The adaptation belongs to the lesson.

```svg alt="Sales, in space-based, with an owner. Catalogue, in micro-frontends, with an owner. The catalogue asks sales whether there are seats and waits 300 milliseconds. The join has no owner" legenda="Each box has a name under it. The arrow between them has none. The five questions in the table live on the arrow."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><rect x="10" y="30" width="120" height="120" rx="8" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="70" y="56" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">sales</text><text x="70" y="84" font-size="15" fill="#facc15" text-anchor="middle">space-based</text><text x="70" y="112" font-size="15" fill="#a9b7c6" text-anchor="middle">owner: Lia</text><rect x="270" y="30" width="120" height="120" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="330" y="56" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">catalogue</text><text x="330" y="84" font-size="15" fill="#f472b6" text-anchor="middle">micro-</text><text x="330" y="102" font-size="15" fill="#f472b6" text-anchor="middle">frontends</text><text x="330" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">owner: Ravi</text><path d="M268 74H142" stroke="#a9bdd3" stroke-width="2.5"/><path d="M132 74l11 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M268 74H142"/></circle><text x="200" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">any seats?</text><text x="200" y="98" font-size="15" fill="#a9b7c6" text-anchor="middle">300 ms</text><path d="M200 108V172" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><rect x="70" y="174" width="260" height="40" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="199" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">owner of the join: ?</text></svg>
```

| Question at the join | Sales (space-based) with catalogue (micro-frontends) |
|---|---|
| Who calls whom, and who waits? | The catalogue asks whether there are seats and gives up after 300 ms |
| Which copy of the data counts? | The one in sales. The number in the catalogue may be out of date, and the screen says so |
| What does each side do when the other goes down? | The catalogue shows the film with a notice; sales does not even notice |
| Who changes the agreed format? | Sales, with notice and with the old format for three months |
| Who gets the call at 3 in the morning? | One person per part, and one decided for the join |

The last row is the one that is almost always missing. Each part has an owner, and the seam does not. If nobody answers for the join, the mixture is not ready to exist yet.

# quebre
## The always-chooser has a relative: the catalogue that seems to know more than it does
Dário wanted a rule that would always answer. There is a larger temptation, which is to look for the answer in a table of styles with ready-made scores. It is worth asking how much the people who know the subject agree about those scores.

Mikael Svahnberg and Claes Wohlin asked eight university experts, themselves among the eight and most of them with industry experience, to compare five styles on six qualities. The microkernel was on the list, and so were pipes and filters. Of the five styles, the microkernel was the one that divided opinion **most**: the measure of spread came to 0.693, against 0.150 for layers [@svahnberg2005, p. 14 of the file]. The group disagreed mainly about how much it helps with maintenance and with moving to another platform. Eight people is few, and the study compared styles in the abstract, with no concrete system on the table.

The literature shows the same symptom by another route. In the review by Siamak Farshidi and colleagues, presented in [aula:estilos], there are studies that treat efficiency as a strong point of pipes and filters and another that treats it as a weak point [@farshidi2020, p. 15].

Both claims can be true. Pipes and filters are efficient when the steps work at the same time on a lot of material, and inefficient when a small request crosses ten translations. **The style does not have the quality. The style in that case does.** That is why the order in this lesson is case first. What to do with those scores when the matrix cannot be avoided is in [aula:matrizestilo].

## Programs that read the request and return a name
If the catalogue is not enough, could a program read the request and suggest the style? Two attempts help to show what is gained and what is lost.

Rafael Azevedo, at the Federal University of Viçosa, in Brazil, defined in 2014 a method that recommends architecture patterns by the presence of **key terms** and their synonyms in the description of the problem and in the description of the pattern. The reason is sensible: there are too many patterns for one person to know them all. The abstract reports satisfactory performance, compared with recommendations in the literature [@azevedo2014].

Shipra Sharma and Balwinder Sodhi, of the Indian Institute of Technology Ropar, went beyond identical words. Their system compares the meaning of the sentences and adds what is said about each pattern on a programming forum. In 30 applications that they described, the expected pattern came first in 25, second in three and third in two [@sharma2017, p. 5]. "Expected" means the pattern used by known systems of the same kind [@sharma2017, p. 4-5].

Read that last sentence with the eyes of this lesson. The yardstick of success is **what similar systems do**. If the request is a content manager, getting it right means answering what the famous content managers use. That measures well the likeness between descriptions. It does not ask whether the pain exists there. And the description of the method is about choosing and ranking patterns; we did not find in it the answer "none". It is Dário's always-chooser, with a better search. The comparison is ours.

A text assistant today may be cleverer and inherit the same defect, because it receives Nádia's sentence and not the visit to Nádia. Use it the other way round: instead of "which style matches this?", ask "which facts are missing from this description for me to turn micro-frontends down?". The second question makes use of what it has read and sends the work back to where the facts are.

## The exchange that had the right problem and the wrong first style
Recognition fails with excellent people too, and the cure is to measure. LMAX built a trading exchange open to the general public. The story was told by Martin Fowler in 2011, from the team's account [@fowler2011].

The force was clear: many orders, with bursts of hundreds in a microsecond, and each trade changing the conditions of the next. So was the limit: the parent company already ran a betting site with a traditional database and knew how hard it was to keep it up to speed. The team then did what the moment recommended. It built a prototype with many independent components, each with its own thread of execution, talking to each other through queues.

The performance test showed that the processors were spending more time **looking after the queues** than trading. The problem was not a lack of parallel work. It was coordination. The final design does the opposite of what was expected: all the business rules in a single sequence, in memory, with the input and output tasks organised around it in an arrangement of steps. The article reports 6 million orders a second on an ordinary server of the time.

Read it with the eyes of this lesson. The final system is a mixture: in-memory data at the centre, ordered steps at the edges. The road to it went through recognising badly, testing early and **accepting the result**. The missing distinction was that of the deep peak: since each trade alters the next, almost everything competes for the same item, and spreading the work only added conversation.

::: limite What this case does not prove
It is a success story, told by an author friendly to the result, about a company that did not disclose its real volumes. The number comes from a test, not from daily use. Fowler himself warns that the technique was little known and that its limits were still to be explored. Use the case for its method, a measured prototype before the building work, and not for its architecture.
:::

## The pain went away, and the style stayed
The second review condition of the first pass says: "the style stayed and the pain has gone". Zalando, a German retailer, published a case that is almost that. It divided the screen into pieces with their own release, gained speed and, three years later, began to bring releasing back together, because the main pain had become another: an uneven experience and a high cost of contributing. [aula:microfront] tells the whole story and discusses what it proves.

What matters here is the new style. The platform that replaced the pieces has a central engine and parts that declare what they need. In the vocabulary of this lesson, the screen left micro-frontends and moved close to a microkernel. The dispute over the **release** had given way to a dispute over **variation**: many combinations of parts for many audiences. The reading is ours.

That is why the proposal needs to keep the sentence of the pain, with the measurement. Three years from now, somebody will ask why the screen is divided. If the written answer is "best practice", nobody will know when to stop.

## When styles live together and one makes a hole in the other
Neil Harrison and Paris Avgeriou proposed a quick review that starts by finding the patterns present in the system and asking which qualities they get in the way of. They applied it to nine projects, almost all small and about half of them by students with real clients. They found, on average, almost four issues per project, with less than two days of work adding up everyone involved [@harrison2011, p. 68-70].

One of the issues is a classic of mixtures. The architecture was in layers, and somebody had opened a direct path outside them to gain speed [@harrison2011, p. 68]. Each decision, alone, had a reason. Together, the promise of the layers no longer held.

The authors also mention pairs that call for attention from the start, such as fault tolerance with pipes and filters [@harrison2011, p. 71]. And they note that patterns are almost always there, even when nobody chose them by name [@harrison2011, p. 71]. In an earlier study by the two, with the documentation of 47 systems, most had two or more [@harrison2008].

The hole has a version for each style in this lesson:

| Style | The typical hole | How it shows |
|---|---|---|
| Microkernel | One piece reads another's table | Switching off piece A breaks B |
| Pipeline | Step 4 asks step 1 something directly | Reprocessing from step 3 onwards gives a different result |
| Space-based | A report reads the database as if it were the truth | The total on the dashboard does not match the one in sales |
| Micro-frontends | One piece keeps state for its neighbour | The screen only works if both are released together |

Each row gives an automatic test, the subject of [aula:fitness]. Write the test on the day the style comes in. Once the hole exists, the argument stops being about the rule and becomes about the deadline of whoever made it.

## Copying the neighbour is sometimes sensible, and almost always a distraction
The board in case 12, which you will meet further on, wants what the competitor has. Is that always a mistake? Research in information systems takes the question seriously. Burton Swanson and Neil Ramiller call **mindful** the organisation that examines an innovation from its own facts, and **mindless** the one whose actions show no such attention. They note that much innovation in technology may be of the "me too" kind [@swanson2004]. The article is a theoretical essay, not a count.

There is an argument in favour of following the neighbour. If they have the same problem and have already paid to learn, their choice is cheap information. The argument falls when either half is missing. Three questions check the halves:

1. **What hurt over there?** A public text about an architecture tends to tell the solution in ten paragraphs and the pain in one. Look for the paragraph.
2. **What is different there from here?** How many teams, what volume, what money to maintain the shell.
3. **What happened afterwards?** Accounts come out at launch. Giving up, when it comes, comes out years later or not at all.

The third question points to a defect in the sources of this very lesson. LMAX and Zalando wrote because they had something to tell. The companies that did the same and regretted it in silence are on no list, and no count of success stories corrects that.

## The rule of the two signs also gets it wrong
A lesson about recognising has to say where its own rule fails.

- **The pain that has no number yet.** A new product has no history. Demanding a measurement is forbidding any bet. The cure is to replace "measurement" with "what we will measure, and by when", and to choose the design that is cheapest to redo.
- **The pain that the system hides.** If the teams have given up asking for changes, the list of waits is empty. Ask what they have **stopped** asking for.
- **The sign copied from the solution.** "We need *plug-ins*" written in the force column. The sentence of the pain has to survive without the name of the style.
- **The limit that is about people.** Five teams wait because one person approves everything. Dividing the screen changes the drawing and keeps the queue at the same desk.
- **The answer "none" used as vanity.** Turning styles down can become a pose too. If the three facts are there and the refusal comes anyway, whoever refuses owes the same explanation they would demand from Dário.

Rahul Mohanani, Paul Ralph and Ben Shreeve leave one more warning. In an experiment with 42 participants, one group received a list of wishes under the title "requirements" and the other received them under the title "ideas". The first group produced less original designs [@mohanani2014]. It is little evidence: a map of 65 studies on biases in software found only one that investigated this fixation, and it is this one [@mohanani2020, p. 8]. The sheet of signs may have the same effect. It helps you to turn down a badly requested style and, if it is the only tool in the room, it also helps you not to imagine the way out that is in no catalogue. In the recipe case, the best answer was smaller photos. That is not on the list of styles.

# agora
## Twelve shuffled cases
Cover the answers. For each case, write the force, the limit, what still has to be measured and your answer: one of the four styles, a mixture or none. The cases are fictional.

::: exercicio 1. Twelve requests, with no label
1. A payroll system serves 40 town councils. Each local rule changes two or three formulas. With every change, all the councils receive a new version and test everything.
2. A community radio station receives audio, removes noise, cuts silences and publishes. It wants to replace the noise remover, and today that is mixed up with the cutting.
3. A shop has peaks on Fridays. The offers page takes eight seconds. The purchases are written with no queue.
4. Registration for a public examination opens at 9:00. There are 300 thousand people in twenty minutes, each one writes their own form, and the database starts refusing at 9:04.
5. A team of six maintains a page with nine areas. The code is confusing, and nobody can find anything.
6. Four teams maintain a bank's page. In the last ten releases, the cards part waited, on average, eleven days for the investments part.
7. A map editor for farmers needs to accept tools made by universities that the company does not even know.
8. A medical report goes through capture, automatic reading, medical review and delivery. The review may take two days. The team wants "a pipeline".
9. A vaccination campaign has a single rare batch per city, with 500 doses, and 60 thousand people trying to book in the same minute.
10. A menu app serves 200 restaurants. The only difference between them is the name, the colour and the price.
11. A tax invoice system validates, calculates tax, signs and transmits. The tax rules change by state, and the other steps are the same.
12. The board read that a competitor adopted micro-frontends and asks for "the same", with the budget approved. It cannot say what hurts.
:::

::: solucao Commented reading
**1. Microkernel.** Force: local rules. Limit: the centre changes for everybody. Still to be measured: how many of last year's releases came from a single council. Careful: if one council's formulas have to run in sequence, there are steps inside the piece.

**2. Pipeline.** Both signs appear, and the seam between noise and cutting is the exact place. The shared format is missing: audio at what rate, and with what time markers?

**3. None.** It is a peak, and the peak is in reading. A copy of the offers page and smaller photos come before any style. Whoever answered space-based read the word "peaks".

**4. Space-based is a candidate.** A wide peak, on the write, with a set time and a measurement: 9:04. Before proposing, compare it with a queue that takes the form and confirms later. If the person can wait a minute for the confirmation, the queue costs less.

**5. None.** One team. The pain is about code organisation, and modules with boundaries solve it. The same screen with nine areas looks like micro-frontends and is not.

**6. Micro-frontends.** Force: four teams. Limit: the date. Measurement: eleven days over ten releases. You still have to ask why eleven days: if the wait is for a single approval, dividing the screen does not remove it.

**7. Microkernel.** The decisive sign is that **strangers** will write the pieces. That demands a published contract, limits and isolation, like the editor in the table of products.

**8. Careful with the name.** There are ordered steps and a shared format, the signs of the pipeline. The two-day human review changes the nature of the case: it is a long process, with state, deadlines and resumption. A pipeline for capture and reading; for the rest, a workflow that knows how to wait for people.

**9. None of the four, as it stands.** A deep peak. The whole dispute hits the same item, and extra machines do not help. The way out is in the rule: draw lots, open by time slot, split the batch beforehand. It is a public health decision before it is a software one.

**10. None.** Name, colour and price are data. A table solves it. Whoever answered microkernel saw "200 clients" and did not ask whether the **rule** changes.

**11. A mixture.** A sequence of four steps, in which the second accepts pieces per state. It is GStreamer's arrangement: the sequence gives the order, and plugging in gives the variation. Whoever answered one of the two got half of it right.

**12. None, yet.** Everything is missing. Ask the first question: what happened last time? And treat the approved budget as information, not as a sign: it shows that there is a will to invest, and not where.
:::

Count your successes by **confused pair**, not by total. If you swapped 3 with 4 and 4 with 9, what is missing is the distinction between reading, writing and competing for the same item. If you swapped 5 with 6, you need to look for the calendar. Do all twelve again in two weeks, in another order.

::: exercicio 2. Do they commute?
An ordering system has four modules: (a) rounds the total up to whole pounds; (b) applies a 5% discount; (c) writes the name of the shop on the receipt; (d) refuses orders above £1,000, by the total. Say which pairs commute and what design this suggests. Show a numerical counterexample for each pair that does not commute.
:::

::: solucao
Module (c) commutes with all of them: it touches a field that the others do not read. It is a plug-in piece.

(a) and (b): with £10.00, rounding and then discounting gives 9.50; discounting and then rounding gives 10.00. They do not commute.

(b) and (d): with £1,020, refusing first returns a refusal; discounting first gives 969, and the order goes through. They do not commute, and the difference is a company policy, not a technical detail.

(a) and (d): with £1,000, nothing changes. With any total above 1,000, both paths refuse. With a total up to 1,000, rounding reaches 1,000 at most, and both accept. They commute **for this limit**. With a limit of £999.50 and an order of 999.20, they stop commuting: rounding first gives 1,000 and refuses. Commuting depends on the configured value, and it is worth writing that beside the setting.

The design: a sequence with (b), (a) and (d) in an order decided by the business, and (c) loose.
:::

::: exercicio 3. The proposer's cut-off
A company estimates that an unnecessary special style costs £300 thousand and that failing to adopt one when the pain is real costs £200 thousand. (a) From what certainty is it worth proposing? (b) A sign appeared and took the certainty to 55%. What should be done? (c) A three-week test, for £15 thousand, would separate the two cases perfectly. Is it worth it?
:::

::: solucao
(a) $300/(200 + 300) = 60\%$. (b) At 55%, stay with the ordinary design. The expected loss of staying is $0.55 \times 200 = 110$ thousand; that of proposing is $0.45 \times 300 = 135$ thousand. (c) With the perfect test, neither loss occurs. It saves the 110 thousand of expected loss and costs 15. It is worth it, comfortably. A real test is imperfect, and the sum becomes less generous: so write down beforehand what each result will mean.
:::

::: exercicio 4. The join decides
In this lesson's festival, from what joining cost per special style does the design with three specials stop being better than the design with only sales special? And in what range is it best to stay with modules?
:::

::: solucao
Three specials: $560 - 3j$. Only sales: $470 - j$. They tie at $2j = 90$, that is, $j = 45$. Between the two there is also sales and catalogue, $520 - 2j$, which ties with the three at $j = 40$ and with the one at $j = 50$. So: up to 40, three; from 40 to 50, two; from 50 to 160, only sales; above 160, modules everywhere, because $470 - j$ falls below 310. With $j = 60$, the best is only sales, as in the table.

Notice that the gain of each part appears as a limit: 40 in trailers, 50 in the catalogue and 160 in sales.
:::

## A qualifying case: the Aroeira Book Fair
::: exercicio 5. Recognise, refuse and combine
The Aroeira Book Fair, fictional, lasts ten days. The system is three years old and has a modular design. The management called you 14 weeks in advance. The numbers are invented.

- **Workshop sales.** They open once, at 10:00. There are 180 workshops with 30 places. Last year there were 40 thousand attempts in five minutes. The database refused writes from 10:01 to 10:09. Eight workshops by famous authors received 45% of the attempts.
- **The fair's page.** Three teams: programme, bookshops and workshops. In the last twelve releases there was waiting in five, with a median of three days. One person in communications approves all text before publication.
- **Book records.** Thirty bookshops send lists in different formats. A single program reads them all. Last year, fixing the reading of one bookshop broke that of two others, on the eve of the fair.
- **Book trailers.** Videos go through cutting, captioning and publication. It works. The person who looks after it wants to "modernise to a pipeline".
- **Team.** Seven people, one of them in operations. The technology director intends to hire two and has heard that "micro-frontends attract good people".
- **Money.** A budget for about 60 person-weeks until the opening.

Write the recommendation in up to two pages. For each part: force, limit, measurement, answer and what would change the answer. Say what is left for later and who answers for each join.
:::

::: solucao A defensible answer, commented
**Workshop sales.** Force and limit are measured. The peak, however, has two parts. The 172 ordinary workshops are a wide peak: 22 thousand attempts, spread out. The eight famous ones are a deep peak: 18 thousand attempts for 240 places. Keeping the places in memory solves the first. For the second, the answer is in the rule: a draw with registration the day before, for those eight only. I recommend the draw, which is cheap, and an entry queue for the rest. In-memory data stays as a second option, with a load test in week 8. **What would change it:** if the test with 22 thousand attempts still refuses writes, the in-memory part comes in. An answer that starts straight from space-based can also be defended, as long as it treats the eight workshops separately.

**Page.** There are three teams and measured waiting, in five of twelve releases. The sign is real and weak. And there is one person approving all text, which would explain the wait without the design being at all to blame. I recommend taking routine text out of the approval and measuring again for two months. **What would change it:** waits above five days with the approval resolved.

**Book records.** Microkernel. It is the most complete pain of the four: thirty variations, a centre that everybody shares and an episode with a date. A core that knows "the record", and one piece per bookshop format, with examples kept as tests. Each piece runs in isolation: if one fails, the others go on. Estimate: 15 person-weeks. **What would change it:** if the bookshops accept a single format, the piece becomes an upload screen.

**Trailers.** Nothing. They are already steps, and nobody reported a pain. "Modernise" is a legitimate wish of whoever looks after them, and deserves a conversation about what hurts.

**Hiring.** The argument is honest and has to be visible: "choice X would help us to hire" goes into the minutes as an interest, with the cost of operating it with one person in operations. It does not hold up an architecture on its own.

**Joins.** Records with page: whoever looks after the records answers. Draw with sales: whoever looks after sales.

**Left over.** Of the 60 person-weeks, about 35 are committed, including the load test. The rest is slack for the opening, whose date does not move.

**Weak answer.** One style for the whole fair. Or all four, one in each part, "because each part has its own pain". Trailers do not, and the page has not proved its own yet.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Peak | "Space-based" | Separates writing from reading | Separates wide peak from deep and changes the rule for the eight |
| Page | Proposes or refuses by the number of teams | Uses the measured wait | Finds the rival explanation and proposes measuring after removing it |
| Records | "A reading pipeline" | Microkernel | Deals with isolation, tests per piece and the way out of a single format |
| Refusals | There are none | Refuses the trailers | Refuses with what would change the answer |
| People | Ignores them | Mentions the team | Puts hiring in the minutes as an interest, with a price |

## A piece of research that fits in one semester
**Question.** Does practising with mixed cases improve the recognition of styles more than practising one style at a time?

**Method.** Two or more classes of an architecture course, with random allocation by person. Both halves read the same texts and solve the same 24 cases. One receives the cases in blocks by style, and the other, shuffled. One month later, with no warning, 16 new cases, of which four have the answer "none" and four call for a mixture. Register the hypothesis beforehand.

**Measurement.** Accuracy and, above all, the table of confusions: which was taken for which. Two people who do not know the group of each answer mark the justifications.

**Extra data.** Ask each person to predict their own mark. The studies in mathematics suggest that the mixed group will think it did worse.

**Threats to validity.** There is no absolute answer key in architecture: use cases on which three professionals agreed separately and discard the others, saying how many were discarded. Written cases arrive clean, and life does not. And students may recognise the lesson's author in the style of the question.

**Ethics.** The mark in the experiment does not count towards the course mark, and the block group receives the mixed material afterwards.

# lembrar
## What is firm, and how firm
| Claim | What kind of support it has |
|---|---|
| Systems of any size mix styles | Observed: in the documentation of 47 systems, most had two or more [@harrison2008] |
| Pieces that commute in pairs need no order; the others are steps | Proved in this lesson, for modules seen as functions |
| Choosing by part is worth at least as much as a single style, before joining | Proved; the price of joining is each company's estimate |
| The first idea diverts the search without the person noticing | Measured in chess and in medicine, with small groups |
| Mixed cases teach you to choose | Measured in mathematics and in medicine, with a smaller gain in the meta-analysis than in the largest study; with texts, uncertain; in architecture, a bet |
| Scores of styles by quality are a consensus | Contradicted: eight experts disagreed, and so does the literature |
| The rule of the two signs gets it right more often than intuition | Nobody has measured it, as far as we know |

The last row is a reminder against enthusiasm. Aurora's rule is a good habit, with reasons behind it. It is not a discovery.

## Recognise by eye or by checklist?
Daniel Kahneman and Gary Klein come from two lines of research seen as rivals: one catalogues the errors of intuition, and the other studies how professionals decide in the field. In the article they wrote together, they agree on two conditions for trusting somebody who "takes one look": the environment has to have regularities, and the person has to have had the chance to learn them. The feeling of certainty is not a reliable indicator [@kahneman2009].

::: debate Does an experienced architect need the five questions?
**She does not.** She has seen dozens of systems, and recognition is fast because it is trained. The checklist slows her down and turns her into somebody who fills in forms.

**She does.** Feedback in architecture takes years and comes mixed up. Whoever proposed micro-frontends in 2021 may already have been in another company when the bill arrived. Many cases seen are not many cases **learned**.

**Where each side is right.** For pains with quick feedback, such as a peak that brings the database down on Friday, experience teaches well. For organisational pains, which show themselves over years, distrust the eye, including your own. Use recognition to generate the hypothesis and the checklist to try to bring it down. The division belongs to the lesson.
:::

## What is still open
::: aberto Which styles can be combined, and at what cost?
**Why it is open:** Farshidi and colleagues state that it is not yet possible to say which patterns are compatible and frequently used together, although practically every system uses more than one [@farshidi2020, p. 22]. **How to investigate it:** start from open source systems with documented architecture, identify the mixtures and measure, at the join, defects and simultaneous changes on both sides. **Threat:** those who document their architecture well may also be those who join well.
:::

::: aberto Do the sentences of pain predict anything?
**Why it is open:** we did not find, in this search, a study linking the signs recorded before the choice to the result afterwards. **How to investigate it:** collect dated decision records, code force, limit and measurement without looking at the outcome and compare, two years later, who kept the style, who went back and why. **Threat:** records are written by whoever won the argument.
:::

::: aberto Does a tool that suggests styles help or fixate?
**Why it is open:** the question is ours, and comes from adding two findings: those who read "requirement" imagine less [@mohanani2014], and the first solution covers the others [@bilalic2008]. The suggestion systems we read were assessed on getting the name right, and not on the effect on whoever receives the name [@sharma2017]. An assistant that answers "use micro-frontends" in two seconds puts the striking detail in the first line of every conversation. **How to investigate it:** allocate people at random to receive the suggestion before or after describing the pain, and compare the proposals. **Threat:** the tool changes every month.
:::

## Six questions for Monday morning
1. When was the last time it hurt, and what day was it?
2. Does the sentence of the pain stand without the name of the style?
3. Would a client without this problem say the same thing?
4. What does this choice **forbid** us to do, and has whoever must keep the prohibition read it?
5. Does this part's gain pay for this part's join?
6. What fact, with a number and a date, would make us undo this?

## When not to use any of this
If the system is small, has one team and the way back is cheap, choose what the team knows and carry on. If the style has already been decided by contract or by a product you bought, spend your energy on the joins. And if the person who asked for the style is the one who will operate it, with their own budget and without tying anybody down, a good conversation may end in "then try it, and tell us how it goes". Not every request without the whole pain is a mistake. Some are learning, and their only defect is not introducing themselves by that name.

**What would change this lesson.** A study showing that teams without a checklist recognise as well as those with one. A reliable measurement of the price of joins, which today each company guesses. Or the repetition, in architecture, of the experiments on mixed practice, with a result opposite to that of mathematics.
