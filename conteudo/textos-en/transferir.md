# ideia
## "Would it work here?" is a question about the destination, not the origin
In the first pass, Lúcia learnt to separate three lists. What is missing now is knowing **why** a thing deserves to go on the first list, the second or the third. "Because I think so" does not survive Omar's second question.

People who study public policy have a pair of short sentences for the problem. A well-made study shows that something *worked here*. The decision asks for something else: whether it *will work there*. Tessa Bold and colleagues open their study in Kenya with that difference, and they credit the two sentences to the philosopher Nancy Cartwright and to Jeremy Hardie [@bold2013, p. 2]. The first can be true, measured and honest, and say almost nothing about the second.

Notice what this does to an interview. Lúcia arrives ready to prove that the co-operative's system ran well. She brings numbers, dates, the name of what she did. Omar doubts none of it. His doubt starts where her proof ends.

::: definicao Transferring a claim, in this lesson
A transfer has four parts. The **claim** ("checking the totals every night finds errors before the customer does"). The **origin**, where it was observed (one machine, two thousand customers). The **destination**, where you want to use it (a hundred machines, two hundred thousand customers). And the **licence**: the reason to believe that the difference between origin and destination does not spoil the claim. Without a licence there is hope, not transfer.
:::

The word "licence" comes from Judea Pearl and Elias Bareinboim, who treated the question with mathematics. They noticed a habit in the literature on generalisation: it lists *threats*, meaning everything that can go wrong when a result changes place, and seldom writes down the *conditions* under which the move is allowed. Their explanation for the habit is human. Citing threats makes a person look prudent. Declaring an assumption opens a flank to criticism [@pearl2014, p. 2].

That describes many interviews. The answer "it depends on many factors" cites threats and sounds mature. The answer "checking totals will do, as long as there is a time of day when the numbers stop moving; is there one here?" declares a licence. The second can be knocked down in ten seconds, and that is why it is worth more.

## Three traditions studied the same passage without talking much to each other
**The psychology of learning** calls it *transfer*: using in a new situation what was learnt in another. The discussion is long and has gone in circles. Susan Barnett and Stephen Ceci, reviewing a century of it, blamed the lack of definition: one study changed the subject of the problem, another the place, another the time, and all of them claimed to measure the same thing. They proposed nine dimensions along which a transfer can be near or far, and concluded that a single number for "far transfer" makes no sense [@barnett2002].

**Statistics and the social sciences** call it *external validity*: the possibility of extending a result to other people, places and versions of the treatment. Here it is the result that travels, not the person.

**Physical engineering** calls it *similarity*: the condition for a reduced model, a one-metre boat in a tank, to say something true about the ship. In 1914 Edgar Buckingham gave the general form of the argument, which you will prove in the section "Line by line": the model serves when certain ratios with no units are equal at both sizes [@buckingham1914, p. 345-347].

| | Psychology | Social sciences | Engineering |
|---|---|---|---|
| What travels | What the person knows | The measured effect | The measurement on the model |
| What usually gets in the way | The person does not notice that the case is similar | The people, the place or whoever delivers it are different | An important ratio changed with size |
| The question it teaches | "Do I recognise this problem?" | "Who is different there?" | "What stayed equal, divided by what?" |

An interview mixes all three. What Lúcia knows has to be recognised, by her, in the new problem. The effect of what she did has to hold for other people and another team. And the measurements of her system have to keep meaning something when the size changes. Many answers fail by dealing well with one of the three and keeping quiet about the others.

## "Scale" is not one number
"Your system was small" is an unfinished sentence. Small in what? Martin Kleppmann insists that it makes no sense to say a system "scales" without saying which load grows and what you do when it does, and he gives the name *load parameters* to the few numbers that describe that load: requests per second, the proportion of reads to writes, people active at the same time [@kleppmann2017, p. 10-11].

A study from 2026 shows that the division matters to people who hunt for faults. Hao-Nan Zhu and colleagues read reports from ten open-source distributed systems and set apart 444 faults that appear only when something grows. In 176 of them, what grew was the stored **data**. In 154, the **load** of work. In 98, the number of **machines**. In 16, the number of **failures at the same time** [@zhu2026, p. 2].

The consequence for Lúcia is good. She has no experience with many machines. She may have it, without noticing, with a lot of data: anyone who kept fifteen years of receipts in a system for twenty people knows one of the four directions well. Before saying "I have only worked with small things", it is worth filling in the sentence four times, once for each direction.

And there is a fifth direction that software studies hardly count: the **number of people** who need to understand each other. An agreement among three people and the same agreement among thirty teams share the same text and are different objects. The case of Kenya, further on, is about this.

## The three lists are three kinds of licence
With the definition in hand, the division from the first pass gains a criterion.

**Stays** is what has a licence by *reason*. The claim does not mention size, and you can explain why size plays no part. "An error found before the person gets the statement costs less than one found afterwards" does not depend on there being one machine or a hundred. The aim stays. The way of meeting it may fall on another list.

**Changes** is what has a licence by *sum*. Size plays a part, and you know how. "Compare everyone with everyone" grows with the square; with a hundred times more customers, there are ten thousand times more pairs. You do not need a test to know that the method has to change.

**Needs a test** is what has no licence yet. Size may play a part and you do not know how, or you know that it does so along more than one path at once.

```svg alt="Three boxes from top to bottom: stays by reason, changes by sum, test with no licence yet" legenda="Read from top to bottom, in the order worth trying: first the reason, then the sum, and the test last."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="14" y="16" width="136" height="72" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="82" y="48" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">Stays</text><text x="82" y="71" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">by reason</text><path d="M154 52H176" stroke="#34d399" stroke-width="2.5"/><text x="186" y="46" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">Size plays no part,</text><text x="186" y="69" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">and I can say why</text><path d="M82 88V104" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><rect x="14" y="108" width="136" height="72" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="82" y="140" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">Changes</text><text x="82" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">by sum</text><path d="M154 144H176" stroke="#facc15" stroke-width="2.5"/><text x="186" y="138" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">Size plays a part,</text><text x="186" y="161" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">and I can work it out</text><path d="M82 180V196" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><rect x="14" y="200" width="136" height="72" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="82" y="232" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">Test</text><text x="82" y="255" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">no licence yet</text><path d="M154 236H176" stroke="#fb8b8b" stroke-width="2.5"/><text x="186" y="230" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">Size may play a part,</text><text x="186" y="253" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">and I do not know how</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M82 88V200"/></circle></svg>
```

People who answer well tend to work in this very order: first look for the reason, then the sum, and only then ask for the test. Someone who jumps to a test for everything looks careful and spends other people's time finding out what a multiplication would say. Someone who never gets to the test mistakes argument for measurement.

::: limite A licence by reason can be wrong too
"It does not depend on size" is an assumption about the world, and it has fooled many careful people. Checking the totals at night assumes that there is a night, that is, a window when nothing comes in. In a place that serves a whole country, the window disappears. The practice stays in its aim and changes in its form, and only those who asked found that out in time.
:::

## Is generalising the goal or the illusion?
Two serious texts give opposite answers, and the opposition helps Lúcia.

Lionel Briand and colleagues, at the University of Luxembourg, put the answer in the title: generalisability is overrated. For them, whether a software engineering solution serves depends on local factors, human, organisational and of the domain; solutions created under simplified assumptions can rarely be adapted later to a real context. They propose solving problems in context, comparing contexts and generalising only little by little [@briand2017, p. 1-3]. It is an opinion piece, written from the experience of people who work with industry, and not a study with measurements.

Pearl and Bareinboim start from the other side: science **is** generalisation, and if nothing could be carried from one place to another it would stop [@pearl2014, p. 1]. The task is to write precisely what changes between the places and to work out whether, in spite of that, the conclusion gets through.

The two meet at a point that serves as a rule. Briand also expects results to be useful elsewhere, because organisations in the same line of work resemble each other [@briand2017, p. 3]. And Pearl's method begins only after someone who knows the places says how they may differ; the authors themselves warn that this knowledge may be partial [@pearl2014, p. 15]. Neither accepts the sentence "it worked there, it works here". Neither accepts "every case is different" as a final answer. This joint reading is the lesson's own.

Applied to the interview room: you do not know how the new place differs, and the person in front of you does. Honest transfer is done in two voices. That is why Lúcia's best answers end in a question.

## What belongs to the neighbouring lessons
This lesson deals with the passage from one size to another. What a project of a few hours proves **in itself**, without growing, is in [aula:escalapequena]. The 63% sum has a whole lesson, with the ways of attacking the wait, in [aula:cauda]. The models that predict what more machines will gain are in [aula:escalar], and the calculations in your head are in [aula:ordemgrandeza]. How to mark what is fact, your own sum or a hypothesis is the subject of [aula:evidencia]. And what to say when the destination demands something you have never done is in [aula:lacunas].

# imagine
## The pan for four hundred has a geometry that the pan for four does not mention
The bean analogy is better than it looks, because you can do the sum. Suppose a pan a hundred times larger in volume and of the same shape. Each length grows only 4.6 times, which is the cube root of a hundred. The base, where the heat comes in, grows 21.5 times. So a hundred times more beans receive heat through an area 21.5 times larger: for each litre, less than a quarter of the earlier base remains (1 divided by 4.6).

Nothing in the small kitchen shows this. The pan for four boils quickly, and whoever cooks with it learns that "a high flame sorts it out". The rule is true there. What changed was not the quality of the person or of the recipe, it was a ratio between area and volume that nobody had reason to notice.

That is the part that teaches. When something grows, its parts do not grow together, and the problem is born in the mismatch between two of them. In Lúcia's system, the machines grew a hundred times and the patience of whoever is waiting did not grow at all.

## Where the kitchen misleads
**The cook can taste.** She lifts the lid and knows. In a large system, a fault can stay hidden for months, until the day two rare events coincide.

**Beans do not react.** They do not change their behaviour because the pan is bigger. People do. In the Kenyan case, told below, growing brought a trade union into the story, and the union had not appeared in any pilot.

**The trial pan is cheap and complete.** It uses the real pan. Lúcia's test with ten machines has no such privilege: it is like rehearsing for four hundred in a pan for forty. The section "Watch it unfold" shows exactly how much such a rehearsal fails to see.

# preveja
## Recognising the similar case is the part that fails
Imagine that someone solved, last week, a problem with the same structure as yours. You would expect the person to use the old solution. A classic set of experiments shows how optimistic that expectation is.

Richard Catrambone and Keith Holyoak gave students two stories in which a target was reached by several small forces coming from different sides. Then they asked for the solution to a medical problem with the same structure: destroying a tumour with rays without harming what surrounds it. When the stories had been **compared** shortly before, in writing, 47% found the solution by themselves. Without the comparison, 16% [@catrambone1989, p. 1149].

So far, a lesson about how to study. The next experiment is the one that matters to someone changing jobs. A questionnaire on another subject, in a thirty-minute gap, was enough for spontaneous use to fall to around 10%, which is what people achieve with no story at all. When someone said "use the stories", many people managed it: 65% in the thirty-minute group [@catrambone1989, p. 1150]. The knowledge was there. What was missing was the notice that its time had come.

At the end of the series, the authors found a repair. Three examples instead of two, questions that force you to say what the examples share, and a wording that brings out that point led 74% of people to the solution with no hint, one week later. They were 23 psychology students, a small sample [@catrambone1989, p. 1153].

::: exemplo What Lúcia does with this the evening before
She picks three problems of hers, from different places, and writes one sentence about what they share. "In all three, I needed to know whether two records told the same story: till and bank, stock and invoice, enrolment and attendance." At the interview, when she hears "the balances in our two systems disagree", she recognises it. Without the sentence ready, she might only remember the co-operative's till on the bus home.
:::

## Beginners transfer too much, and for the wrong reason
The opposite mistake exists as well: using the old solution where it does not serve. Laura Novick found both halves. When two problems share a structure and look different, experienced people are more likely to make use of the earlier one. When they look the same and differ in structure, novices are more likely to apply the earlier one by mistake [@novick1988].

Small-scale experience is perfect ground for this, because the large system **looks like** the small one. It has customer records, balances, reports, the same words on the screen. The likeness of the surface invites you to copy the design. The structure, that is, how many parts an answer depends on, does not show on the screen.

The pattern repeats itself in companies. Jerayr Haleblian and Sydney Finkelstein examined 449 company acquisitions and found a U-shaped relationship between earlier experience and results: with little experience, it got in the way; with more, it helped. The authors' interpretation is that whoever has made a first purchase generalises to cases that are not alike, and whoever has made many learns to tell them apart [@haleblian1999]. It is an association, and the mechanism is their inference. Even so, it gives a name to a danger for anyone who has lived through a single success.

## "Ten years of experience" predicts far less than it seems
Omar may ask how many years, and in systems of what size. It is the question on every form. Chad Van Iddekinge and colleagues gathered 81 samples to see what experience before hiring predicts. With job performance, the corrected correlation was 0.06, in 44 samples with 11,785 people. Measuring experience in tasks or roles similar to those of the post hardly helped: 0.07 [@vaniddekinge2019].

To feel the size of 0.06, do a sum. Take two people, one above and one below the middle in experience. If experience and performance followed a joint normal distribution with that correlation, the chance of the more experienced one being in the top half for performance would be 52%. Heads or tails would give 50%. The sum is the lesson's; the correlation is the study's.

This does not prove that experience is worth nothing. The authors measure what companies usually write down, such as years and job titles, and they note that the relationship is a little stronger at the very start of the new job [@vaniddekinge2019]. What comes out weaker is the shortcut "has worked with large ones, therefore knows". Lúcia does not win the post with this figure. She wins the right to move the conversation from the CV to the reasoning.

## Part of what you do well lives in the place, not in you
The other common expectation is that skill travels whole. Three studies measured the journey.

Robert Huckman and Gary Pisano followed cardiac surgeons who operated at more than one hospital within short periods. Operating more at one hospital improved results at **that** hospital, measured by mortality, and did not significantly improve results at the others. The person was the same, and the result depended on where they were [@huckman2006].

Boris Groysberg, Linda-Eling Lee and Ashish Nanda tracked highly regarded investment analysts who changed firm. Performance fell straight after the move, and the fall lasted at least five years. The exceptions say a lot: there was no significant fall among those who went to a firm with greater capabilities and among those who took their team along [@groysberg2008].

Gina Dokko, Steffanie Wilk and Nancy Rothbard found something more uncomfortable. Earlier experience increased knowledge of the task, and that helped. Once this path was discounted, a direct **negative** effect on performance remained, which the authors attribute to factors of thought and of social life that hinder the passage [@dokko2009]. In the lesson's words: the person also brings the habits of the old place.

::: debate So whose result is it?
The three studies allow two readings. One says that hiring on someone's record is a mistake. The other says that the record is worth something, provided you ask what was holding it up. This lesson sides with the second, because of the exceptions: those who took the team kept their level. The useful question for Lúcia, then, is "what was there at the co-operative that made it work?". The answer may be a colleague at the counter who spoke up when a number looked odd. If so, the practice transfers, and the colleague has to be replaced by something else.
:::

Surgery and finance are not software, and we read the abstracts of the three studies. They are the best evidence we found in this search on carrying performance from one place to another, and none deals with the size of systems.

# rodar
## A small test lets two different stories through
In the decision of the first pass, one of the options was to test on 10 machines this week. Bia, from customer service, argues for it: "it is better than nothing". It is worth measuring how much better.

Suppose two explanations for the time the system takes. In the first, the work grows in a straight line: double the size, double the time. In the second, there is a tiny portion that grows with the **square**, because each machine also talks to the others. The program compares the two.

```python rodar
def line(n):
    return n


def curve(n):
    return n + 0.002 * n * n


print("   size   line   curve   difference")
for n in (1, 5, 10, 100, 1000, 2000):
    a, b = line(n), curve(n)
    print(f"{n:7d} {a:6.0f} {b:7.0f} {b / a - 1:11.0%}")
```

With 10 machines, the two differ by 2%. No afternoon's test tells 2% apart from the normal noise of a system. With 1,000, the second gives three times the first. The small test was not wrong: it was made in a place where both stories say the same thing.

The example is not bad luck in the choice of numbers. There is a general rule behind it.

::: teorema The slack that a small test leaves
You measure a system up to size $m$, with relative precision $\varepsilon$ (for example, 2%). For any larger size $N$, there are two laws of growth that agree at all your measurements, within that precision, and that differ at $N$ by a factor of $1 + \varepsilon N/m$. If the hidden term is cubic, the factor is $1 + \varepsilon (N/m)^2$.
:::

::: demonstracao
Take $f(n) = an$ and $g(n) = an\left(1 + \varepsilon\, n/m\right)$. For every $n \le m$, the ratio $g(n)/f(n) = 1 + \varepsilon n/m$ lies between $1$ and $1 + \varepsilon$, and so within the precision. At $N$, the same ratio is $1 + \varepsilon N/m$. Replacing $n/m$ with $(n/m)^2$, the argument is identical and the ratio at $N$ is $1 + \varepsilon (N/m)^2$. $\blacksquare$
:::

The sum for Omar: measuring up to 10 machines, with 2% precision, and promising something about 1,000 leaves a factor of 3 open if what is hidden is quadratic, and of 201 if it is cubic. Measuring up to 100 brings the slack down to 1.2 and 3. What buys confidence is reducing the **distance** $N/m$ between what you measured and what you promise. Repeating the small test many times improves $\varepsilon$, and seldom by a factor of a hundred.

```svg alt="A line and a curve leave the corner together; the circle of the test covers only the corner, and at a thousand machines the curve is three times the line" legenda="The solid line and the dashed line sit together inside the circle, where the measuring was done. The gap on the right is what the test did not warn about."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M50 20V210H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><polyline points="50,210 82,204 114,199 146,194 178,188 210,182 242,177 274,172 306,166 338,160 370,155" fill="none" stroke="#6aaeff" stroke-width="3"/><polyline points="50,210 66,207 82,203 98,199 114,195 130,189 146,184 162,177 178,170 194,163 210,155 226,146 242,137 258,128 274,118 290,107 306,96 322,84 338,71 354,58 370,45" fill="none" stroke="#f472b6" stroke-width="3" stroke-dasharray="8 4"/><circle cx="52" cy="209" r="11" fill="none" stroke="#facc15" stroke-width="3"/><path d="M62 200L96 122" stroke="#facc15" stroke-width="2"/><text x="72" y="92" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">the test saw</text><text x="72" y="112" font-size="15" text-anchor="start" fill="#facc15" font-weight="400">only up to here</text><text x="372" y="150" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="400">line: 1,000</text><text x="338" y="36" font-size="15" text-anchor="end" fill="#f472b6" font-weight="400">curve: 3,000</text><text x="50" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">10</text><text x="370" y="234" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">1,000 machines</text></svg>
```

::: limite The theorem speaks of what is possible, not of what is likely
It does not say that there is a quadratic term in your system. It says that the small test, by itself, does not rule it out. Another source may: reading the code and seeing that no part goes through the machines twice, for example. Measuring and reading together are worth more than either one alone.
:::

## The small test also errs on the gloomy side
So far, the small one has been optimistic. It would be comfortable to draw a rule of thumb from that: "at scale, everything gets worse". It is wrong.

Think of a single queue served by several machines, all of them busy 80% of the time. The classic queueing model, with random arrivals and random service, lets you work out the average wait, measured in "times of one service". The derivation is in [aula:escalar]; here the point is to compare sizes.

```python rodar
def wait(servers, use):
    load, b = servers * use, 1.0
    for k in range(1, servers + 1):
        b = load * b / (k + load * b)
    queue = b / (1 - use * (1 - b))
    return queue / (servers * (1 - use))


for c in (1, 4, 10, 40, 100):
    print(f"{c:3d} machines at 80%: wait of {wait(c, 0.8):.3f} service times")
```

With one machine at 80%, a person waits four service times on average. With ten, also at 80%, a fifth of a service time. With a hundred, almost nothing. Whoever measures a miniature copy, at the same level of use, concludes that the large system will have terrible queues, and asks for money for a problem that will not exist.

```svg alt="With 1 and with 100 machines: waiting in a queue falls from 4 service times to 0.001; requests that wait for the slowest rise from 1 to 63 per cent" legenda="Compare the two bars in each pair. The same growth improves one wait and worsens the other. The two measures have different units: service times above, share of requests below."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">From 1 to 100 machines</text><text x="16" y="56" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Waiting in a queue, at 80%</text><text x="384" y="56" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">falls</text><text x="52" y="86" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">1</text><rect x="62" y="68" width="150" height="24" rx="4" fill="#34d399" fill-opacity="0.45"/><text x="220" y="86" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">4.0</text><text x="52" y="118" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">100</text><rect x="62" y="100" width="4" height="24" rx="4" fill="#34d399" fill-opacity="1"/><text x="74" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">0.001</text><text x="16" y="160" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Waiting for the slowest</text><text x="384" y="160" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">rises</text><text x="52" y="190" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">1</text><rect x="62" y="172" width="4" height="24" rx="4" fill="#fb8b8b" fill-opacity="0.45"/><text x="74" y="190" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">1%</text><text x="52" y="222" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">100</text><rect x="62" y="204" width="150" height="24" rx="4" fill="#fb8b8b" fill-opacity="1"/><text x="220" y="222" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">63%</text></svg>
```

Put the two sums together. The wait **in a queue** improves with size; the wait **for the slowest of all**, the one behind the 63%, gets worse. Both happen in the same system, in the same request. That is why no single rule ("worse at scale", "better at scale") replaces the question: which mechanism are we talking about?

::: exemplo How this sounds in an interview
"In my case, high use created a queue, and I kept half the capacity spare. In a set of a hundred machines with a shared queue, I would expect to work with less to spare on account of the queue, and to need more care with requests that depend on many machines at once. Do you have a shared queue or does each machine have its own?" The person showed two opposite directions and ended with the question that decides between them.
:::

## Swap the mixture before you swap the number
Lúcia has a number she is proud of: at the co-operative, 98 in every 100 requests went through with no wait. Can she tell Omar? She can, and he will ask what kind of request it was.

Pearl and Bareinboim's idea helps here in its plainest form. If the effect within each group is the same in both places, and only the proportion of the groups changes, the result at the destination is found by weighting the groups again with the proportions **from there** [@pearl2014, p. 7]. In symbols, with $z$ marking the type of request and the asterisk marking the destination:

$$ P^{*}(\text{no wait}) = \sum_{z} P(\text{no wait} \mid z)\, P^{*}(z) $$

At the co-operative, 90% of requests used one machine and 10% gathered ten answers. At the new place, with invented numbers, it is 50% and 30%. The other 20% gather a hundred, and Lúcia has never seen one of those.

```python rodar
fast = {"1": 0.99, "10": 0.90}
home = {"1": 0.90, "10": 0.10}
target = {"1": 0.50, "10": 0.30, "100": 0.20}


def total(weights):
    return sum(p * fast[t] for t, p in weights.items() if t in fast)


never_seen = sum(p for t, p in target.items() if t not in fast)
print(f"at the co-operative: {total(home):.1%} no wait")
print(f"at the target, known part: {total(target):.1%}")
print(f"part nobody has seen: {never_seen:.0%}")
print(f"between {total(target):.1%} and {total(target) + never_seen:.1%}")
```

The handsome number from home, 98.1%, becomes "between 76.5% and 96.5%". The width of the interval is exactly the part nobody has seen: 20 points. No amount of confidence in the co-operative reduces it. Only three things do: measuring that type of request, bringing a sum for it (with the 63% model, about 37% would have no wait, and the total would be close to 84%) or changing the system so that it does not exist.

The new weighting has a hidden condition, and Pearl illustrates it with two examples that are almost equal. Weighting by age works when age changes the response to the treatment. Weighting by a *sign* of age, such as skill in a language, can spoil the sum, because the relationship between the sign and age may also be different in the new city [@pearl2014, p. 7-8]. In the system, "type of request" serves if it is what truly changes the wait. "Time of the request" may be only a sign: at the co-operative, morning meant a plain request; at the new place, morning may be the hour of the reports.

## An average travels badly when a few weigh a lot
There is a second way for the mixture to mislead. Lúcia says: "each of our notices went to about seventy people". An average like that looks like a good number to carry.

Kleppmann tells the story of Twitter, with data the company published in 2012. A message reached 75 followers on average, and 4.6 thousand messages per second became 345 thousand writes per second. The average hid the fact that some accounts had more than 30 million followers: a single message from one of them asked for more than 30 million writes. The company ended up handling those accounts along another path [@kleppmann2017, p. 12-13].

The point for transfer is what happens to the **largest case** when the group grows. In a group of 2,000 people, there may be nobody with a million followers, and the average describes everyone well. Among 200 million there is, and the system has to survive that person on the first day. The small one does not contain its own extreme case.

At the co-operative, the largest customer may have had ten times the activity of the average one. At the new place, a town council or a chain of shops may have ten thousand times. So, next to each average on the card, put the largest value you saw as well, and the question: "what is your largest?".

## What the two-week test is worth
It remains to decide whether the test is worth paying for. "Testing is always good" is another sentence with no licence. A test is worth what it changes in the decision.

Let us use invented numbers, in thousands of pounds. There is a 40% chance that the design will not hold. If it goes live and does not hold, the loss is 200. Redoing it now, as a precaution, costs 60. The test on 10 machines costs 3 and finds 30% of the bad designs. The test at peak, with all 100, costs 15 and finds 90%.

```python rodar
FAILS, LOSS, REDO = 0.40, 200, 60


def cost(finds, price):
    passes = 1 - FAILS * finds
    still_bad = FAILS * (1 - finds) / passes
    then = min(still_bad * LOSS, REDO)
    return price + (1 - passes) * REDO + passes * then


print("no test:", min(FAILS * LOSS, REDO))
for name, finds, price in (("10 machines", 0.30, 3), ("100 at peak", 0.90, 15)):
    print(f"{name}: {cost(finds, price):.1f}")
```

With no test at all, the best course is to redo it now, for 60, because taking the risk would cost 80 on average. The test at peak brings the expected cost down to 44.6: it pays for itself with room to spare. And the test on 10 machines gives 63, **worse** than no test.

The reason deserves a slow reading. When the small test approves the design, the chance of failure falls from 40% to about 32%. It is still too high to risk. So the decision would be to redo it either way, with approval or without. The test cost 3 and changed nothing.

With these numbers, a test only starts to be worth something if it finds more than 36% of the bad designs, and that is before counting its price. The exact sum depends on the invented values. The rule does not: **before proposing a test, say which result would change the decision**. If none would, the proposal is theatre, however cheap. How to estimate the 40% without guessing is the subject of [aula:calibrar].

# linhas
## Line 1: "one machine answers fast 99% of the time" is a measurement with an address
The first line of the case looks like a fact of nature. It is a result obtained somewhere: under a certain load, at a certain hour, with a certain kind of request, by someone who decided what to call fast. When the number changes place, those details stay behind, and they are what decides whether the number survives.

The habit of leaving them behind has been measured. In a master's dissertation at the Federal University of Pernambuco, Helaine Barreiros gathered 59 published experiments on elasticity in the cloud, that is, on systems that grow and shrink, and checked what each report told. The authors commonly left out information on planning, data collection, execution, threats to validity and generalisation. On a completeness scale from 0 to 10, the most complete report reached 6.67 [@barreiros2015, p. 8]. These are researchers, writing in order to be checked. A nervous person in an interview will leave out more.

The repair fits in one sentence. Replace "it was fast" with "with two hundred requests an hour, at the end of the month, 99 in every 100 answered in under half a second". Now Omar has something to compare with.

## Line 2: with one machine, Lúcia's experience is complete and narrow
"With 1 machine, 1% of requests wait." Lúcia saw this for years. The temptation for the listener is to discount: years of only one machine. The temptation for the teller is to inflate: years!

A fairer way is to ask **how many different situations** fitted into those years. Ten month-ends that were all alike are one situation. A migration, a power cut, an audit, a change of supplier and a corrupted customer record are five. The study of company acquisitions points the same way: the useful thing that builds up is the ability to tell cases apart [@haleblian1999], and nobody learns to tell apart by always seeing the same.

## Line 3: the sum with ten uses a word it does not say
"All of them are fast in 0.99 multiplied by itself 10 times." Multiplying like this assumes that one machine being slow has nothing to do with another being slow. The case says so at the start: "with no link between them". That is the licence of the sum, and it is the first thing to check at the destination.

If the machines slow down **together**, for example because they share the same network, fewer requests are hit than the 63%, and those that are hit are hit by many at once. The lesson [aula:cauda] shows the size of that difference. What matters here is the method: when you carry a sum, carry the assumption with it, out loud. "This holds if they are late for separate reasons. Do they share anything?"

## Line 4: the blank result asks someone to say what stayed equal
The fourth line applies the same rule to a size Lúcia has never seen. Who guarantees that it is the same rule? Physical engineering spent a century answering that question with models of boats, wings and dams. Its answer is a theorem, and it teaches something practical: **what to keep equal** in a smaller test.

The starting idea is that nature does not know our units. If a relationship between quantities is complete, it stays true when we swap seconds for minutes. Buckingham showed that, for this reason, the relationship can always be written using only *products with no units* [@buckingham1914, p. 345-347].

::: teorema Theorem of the products with no units
A relationship among $n$ positive quantities $Q_1, \dots, Q_n$ does not change when the base units are swapped. Let $D$ be the matrix whose column $j$ holds the exponents of the base units in $Q_j$, and let $r$ be the rank of $D$. Then the relationship can be written using only $n - r$ products with no units.
:::

::: demonstracao
Write $q_j = \ln Q_j$. Swapping the base units multiplies each unit by a positive factor; with the logarithms of those factors gathered in a vector $t$, the vector $q$ becomes $q + D^{\top} t$. As $t$ runs through all values, $D^{\top} t$ runs through the space generated by the rows of $D$, which has dimension $r$. Call it $L$.

Since the relationship does not change with the units, it gives the same answer for $q$ and for $q + \ell$, whatever $\ell \in L$. So it depends only on the class of $q$ once shifts within $L$ are ignored.

That class is determined by the values of $v \cdot q$ for the vectors $v$ perpendicular to $L$. Indeed, if $v \cdot q = v \cdot q'$ for all of them, then $q - q'$ is perpendicular to the complement of $L$ and belongs to $L$. The vectors perpendicular to $L$ are those that satisfy $Dv = 0$, and they form a space of dimension $n - r$. Choose a basis $v^{(1)}, \dots, v^{(n-r)}$ and define
$$ \Pi_k = \prod_{j=1}^{n} Q_j^{\,v^{(k)}_j} . $$
Each $\Pi_k$ has no units, because $Dv^{(k)} = 0$, and $\ln \Pi_k = v^{(k)} \cdot q$. Hence the relationship is a function of $\Pi_1, \dots, \Pi_{n-r}$. $\blacksquare$
:::

Now Omar's system. The quantities are: requests per second ($\lambda$), time of one service ($S$), wait ($W$), the time limit after which a request is repeated ($T$), number of machines ($c$) and how many answers each request gathers ($k$). Only one unit appears, time. So $r = 1$, and six quantities become five ratios with no units. A good choice is:

| Ratio | What it says | Can it be kept equal on 10 machines? |
|---|---|---|
| $\lambda S / c$ | How busy the machines are | Yes, with ten times fewer requests |
| $T / S$ | How many services fit in the time limit | Yes, with the same limit |
| $k / c$ | What share of the machines each request occupies | Yes, gathering 10 answers from 10 |
| $c$ | The number of machines | **No**: it is what changed |
| $W / S$ | The wait, in service times | It is what is measured |

The smaller test manages to match three ratios and loses one. That is why it cannot be a perfect miniature. And the table says where the loss is: in everything that depends on $c$ by itself, such as the delay of the slowest among $c$.

Notice too the conflict inside the third row. If the test gathers 10 answers from 10 machines, it keeps the proportion and loses the absolute number, which was a hundred. To keep $k = 100$ with ten machines, each one would answer ten times per request, and the delays would stop being independent. Neither miniature is wrong. Each answers one question, and whoever sets up the test has to choose which.

One more condition often goes unnoticed: the ratios have to be equal **at the same time**. With requests ten times rarer, the level of use matches, and the memory kept between one request and the next goes cold, because it spends longer unused. If that memory matters, a quantity is missing from the list, the time a piece of data survives in it, and with it comes a sixth ratio that the test will also have to look after.

::: limite What the analogy with physics does not carry
Physical quantities obey laws that do not change their mind. The number of teams, the contract with the supplier and the patience of whoever is waiting also change with size, and they are not in the matrix $D$. The theorem organises what you listed. What you forgot to list stays forgotten, and Buckingham already set the condition: no quantity involved may have been left out [@buckingham1914, p. 345].
:::

## When what changes with size is written in a rule
There is a kind of change that asks for neither sum nor test: it asks for reading. Certain rules apply or stop applying according to size, and people who come from small places tend to carry the wrong rule without noticing.

**Personal data.** In Brazil, an association or a micro-enterprise may keep a simplified record of what it does with personal data, does not have to appoint a data protection officer, provided it offers a contact channel, and gets double the time for some answers [@anpd2022, art. 9, 11 and 14]. None of this holds for those who exceed the revenue limit or carry out high-risk processing. And one of the criteria that weigh towards high risk is large-scale processing, measured by number of people, volume, duration, frequency and geographical reach [@anpd2022, art. 3 and 4]. Lúcia may have met the law in full at the co-operative with a spreadsheet. The same spreadsheet, at the new place, would be a breach.

**Banks.** Brazil's National Monetary Council divides institutions into five segments so that the demands follow the size. The curious part is how size is measured: the institution's total exposure divided by the country's GDP [@cmn4553, art. 1 to 3]. It is a ratio with no units, exactly what the theorem recommends. A value in reais would age with inflation and with the growth of the economy; the ratio keeps saying the same thing.

The rule brings one more idea that serves any "changes" list. To move up to the second segment, an institution has to meet the criterion for three half-years in a row. To come down from the first to the second, for five [@cmn4553, art. 6]. The move does not happen on the day the number crosses the line, and coming back takes longer than going. Whoever sets thresholds for a system ("above a thousand requests, we change the method") avoids, with a rule like this, switching method every week.

We read both rules on 30 December 2026, on each body's page. This is study material. To decide a real case, call on whoever answers for it in your organisation.

## The transfer card, filled in line by line
The four examinations of the lines become a card. It fits on half a page and is filled in the evening before, one for each practice you intend to tell.

| Field | Lúcia's example |
|---|---|
| Claim | Checking totals every night finds a mismatch before the customer does |
| Origin | 1 machine, 2,000 customers, about 200 requests an hour |
| What was holding it up | A window with no activity from 22:00 to 06:00; Dona Zilda, at the till, who answered the same day |
| What changed at the destination | Data, load, machines, failures together, people: mark which |
| Licence | Reason: a mismatch found early costs less |
| Condition I need to check | Is there an hour when the numbers stop? |
| What I would change | Check by closed blocks of time, and not once a night |
| What would make me give up | If nobody owns the mismatch, finding it sooner solves nothing |

The last row is the one hardly anyone fills in, and the one Omar would most like to hear. It shows that the person has imagined their own idea failing.

The row before it brings the passage from the first list to the second. The aim stayed; the form changed because of a condition that can be checked with one question. Note that nothing on the card requires having seen a hundred machines. It requires having understood why your own work went well.

## The same conversation, with Omar pressing
A card shows the reasoning standing still. In the room, it gets interrupted. See Lúcia's second conversation, with what each line does.

| Line | What it does |
|---|---|
| **Omar:** "Check totals every night? There is no night here." | Attacks the condition, and not the idea. |
| **Lúcia:** "Then the form I used will not do. What I need is a set that has already closed. Do you have batches, or an earlier hour that no longer changes?" | Lets go of the form, holds the aim and asks about the condition. |
| **Omar:** "The previous hour closes, a few minutes late." | Hands over a fact she did not have. |
| **Lúcia:** "I would check by closed hour. That is 24 checks instead of one, each of them smaller. What I do not know is how long each takes at your volume." | Moves from the first list to the second and names what is missing. |
| **Omar:** "And if there is a difference at three in the afternoon?" | Tests whether she thought about people. |
| **Lúcia:** "At the co-operative, I phoned Dona Zilda. Here, who is Dona Zilda?" | Shows that she knew what held the practice up. |
| **Omar:** "Nobody. That is the problem." | The interview has become work done together. |

At no point did Lúcia say she had already done it at scale. Nor did she apologise for not having done so. Notice that the strongest question in the conversation came from the small place: in a system with two people, the lack of someone to answer shows on the first day. In a large one, it can stay hidden behind a dashboard for years.

# quebre
## Almost everything that breaks at scale can be reproduced with three machines
The straight multiplication done by Lúcia's colleague failed because the small case gave no warning. It would be natural to conclude that nothing learnt in small serves. A much-cited study says almost the opposite.

Ding Yuan and colleagues, at the University of Toronto, drew at random 198 severe failures reported by users in five well-known distributed systems. They were production failures, usually on large sets of machines. The authors concluded that 98% of them could be provoked with **three machines or fewer**, and 84% with two or one [@yuan2014, p. 253]. More than three quarters fitted in a unit test [@yuan2014, p. 250].

The lesson is excellent for anyone who comes from a small place. Most of what brings enormous systems down is a common sequence of events, badly handled, that can be studied on a desk. The figures are from 2014 and from data systems; the authors themselves warn that they may not hold for other types [@yuan2014, p. 251].

## And what cannot be reproduced appears where nobody had a way to look
Now the other side. Tanakorn Leesatapornwongsa and colleagues, at the University of Chicago, studied 38 bugs that appeared **only** at large sizes. One of their examples, in the Cassandra database: going from 50 to 100 machines went well; going from 200 to 400 left the set unstable, with living machines declared dead. On the path of the calculation there was work that grew with the **cube** of the number of machines [@leesatapornwongsa2017, p. 24]. From 50 to 400, eight times more machines, the cube gives 512 times more work.

The authors rehearsed bugs of this kind at several sizes and saw that two of the three gave no sign even with 128 machines [@leesatapornwongsa2017, p. 28]. It is the theorem from the section "Watch it unfold", unfolding. And they recorded an inequality that is little spoken of: when a customer reported a bug with more than 500 machines, the people assigned to fix it had no access to a set of that size [@leesatapornwongsa2017, p. 25]. Large scale is a resource, and few people have it.

::: debate Are three machines enough, or are a hundred not enough?
The two titles seem to contradict each other, and they do not, for three reasons.

**They count different things.** Yuan drew from severe failures in general. Leesatapornwongsa looked for those that depend on size. Zhu's survey gives an idea of the proportion: 444 reports of this kind among more than 199 thousand examined [@zhu2026, p. 3], or 0.2%. Since not every report is a bug, the sum serves as an order of magnitude.

**Reproducing is not discovering.** Yuan's three machines work when you already know the sequence of events. The authors say in so many words that a large set raises the chance of the sequence happening [@yuan2014, p. 253]. Rare times many is frequent: the same sum as in the first pass.

**There is an exception inside Yuan's own study**: one failure that needed more than 1,024 machines [@yuan2014, p. 253].

For the interview, the combination becomes a sentence you can defend: "most severe failures I can study in small, if I know the sequence; the few that depend on size I will not see, and I need another way to reach them".
:::

```svg alt="Three bands: discovering needs volume and time; reproducing needs up to three machines in 98 per cent of cases; what depends on size needs reading the code or emulating" legenda="Three tasks that the word testing mixes up. The arrow links the first two; the dashed band lies outside what the small system can show."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="14" width="372" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="41" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Discover</text><text x="28" y="64" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">the sequence that breaks</text><text x="374" y="64" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">needs volume and time</text><rect x="14" y="96" width="372" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="123" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Reproduce</text><text x="28" y="146" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">a known sequence</text><text x="374" y="146" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">up to 3 machines in 98%</text><rect x="14" y="178" width="372" height="66" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="28" y="205" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">Depends on size</text><text x="28" y="228" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">exists only at scale</text><text x="374" y="228" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">read the code, emulate</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 80V96"/></circle><path d="M200 80V96" stroke="#a9b7c6" stroke-width="2"/></svg>
```

What other way? Zhu and colleagues propose searching the code for the passages that repeat a step for each machine, file or request, and looking with suspicion at those that sit on critical paths, hold a lock or pile up memory with no limit [@zhu2026, p. 5]. Their tool fully detected 36 of 55 known faults, on a single machine [@zhu2026, p. 2]. It is recent research, a preprint, with systems written in Java. The question, though, already serves today, with no tool: "in this design, what is repeated once for each thing that is going to grow?".

## The repair had a size too
The story of Cassandra goes on, and the sequel is the best part. The team redid the calculation, which came to grow less. Soon afterwards, the system gained a novelty: each machine came to count as 256 virtual machines. The repair, good for $N$, met $N \times 256$ and stopped serving. It was redesigned. A year later, the same symptom came back because of a lock. Later still, it came back when a large set was started from scratch, which followed another passage of the code [@leesatapornwongsa2017, p. 25].

Four times the same symptom, and on none of them was anyone careless. Each time, the "stays" list had been written for a world that changed afterwards. A transfer is not a stamp you apply once. That is why Lúcia's decision, in the first pass, carries a validity: "redo it too if the request stops consulting all the machines".

## Some failures exist only near the limit
Nathan Bronson and colleagues described a family of failures in which the system spends months healthy, receives a passing push and does not come back, even after the push is over. In their example, a database can take 300 queries per second and receives 280. A ten-second network fault makes requests pile up and be repeated. The repeats double the load to 560, the database slows down, the slowness causes more repeats, and the cycle sustains itself [@bronson2021, p. 222].

The authors observe that the strength of this cycle often grows with size, and that this is why it slips past careful testing and roll-outs [@bronson2021, p. 222]. The example with 280 and 300 shows something else, which matters to Lúcia: what decides is the **distance to the limit**, and a small, tight system has that too. If at the co-operative a heavy report once froze the till and only a restart solved it, she has seen this family up close. The lesson [aula:cascata] deals with the defences.

## Sometimes the mistake is accepting that it has to be large
Lúcia starts from an assumption that nobody examined: that the large place's way is the right one for the problem. Frank McSherry, Michael Isard and Derek Murray compared famous distributed systems with an ordinary program, with a single thread, on one computer. In a calculation over a graph with 1.4 billion links, systems with 128 cores took from 249 to 857 seconds, and the plain program 300, reading from disk [@mcsherry2015, p. 2].

The authors themselves say that the comparison is neither perfect nor always fair [@mcsherry2015, p. 1]. It supports a question that someone with small-scale experience has the authority to ask, politely: "what led you to need a hundred machines for this request?". There may be an excellent reason. It may be that nobody remembers. The lesson [aula:ordemgrandeza] teaches the sum that comes before the question.

## The programme that worked in an organisation's hands and vanished in the government's
Software is the side that is simpler to measure. The hardest transfer is the one that involves people, and the best case we found happened in schools.

Experiments in India and in western Kenya had shown that hiring extra teachers on temporary contracts improved test scores. In 2009, the Kenyan government announced a national programme that would reach 18 thousand contracts. Bold and colleagues managed to build an experiment into it: 192 schools from all the provinces, drawn at random into three groups of 64. One received nothing. Another received the contract managed by a non-governmental organisation. The third, the **same** contract managed by the government [@bold2013, p. 4].

In the organisation's schools, scores rose by about 0.18 of a standard deviation, similar to the earlier experiments. In the government's, the effect could not be told apart from zero [@bold2013, p. 4].

What changes when the one who delivers changes? The authors examined several explanations. It was not geography: the organisation obtained an effect in varied regions [@bold2013, p. 5]. In the government's schools there were fewer monitoring visits and longer salary delays. And there was something no pilot could have shown. A handful of temporary contracts bothers nobody. Eighteen thousand contracts mobilised the national union, which began to fight to make them permanent, and the promise of "contract renewed according to results" lost its credibility precisely where the government was the employer [@bold2013, p. 4-5]. The authors treat this part as suggestive evidence, based on associations [@bold2013, p. 27].

::: exemplo The equivalent at Lúcia's new place
At the co-operative, she agreed with three colleagues that nobody would change a customer record without telling the others. It worked for years. In a place with forty teams, the same rule becomes a **policy**: it needs an owner, exceptions, a system to enforce it, and it affects the targets of people who were not in the conversation. The text of the rule is the same. The reaction to it exists only at scale.
:::

It is worth noticing who tells this story as a failure. From the point of view of test scores, it was one. From the point of view of those who worked on precarious contracts, the mobilisation was a victory: the 18 thousand hired outside the experiment were given permanent posts [@bold2013, p. 27]. "It did not scale" almost always hides a "for whom".

## Visits that worked in small, in thirty municipalities
Brazil has one of the most serious tests ever made of this passage. Smaller studies in Latin America, with intensive supervision, showed that visiting families at home and guiding their care helps children's development. In 2016 the *Programa Criança Feliz* (Happy Child Programme) was born, with national reach, and by 2022 it covered about 1.4 million children [@santos2022, p. 4342].

A team coordinated by the Federal University of Pelotas followed for three years 3,242 children from 30 municipalities, drawn at random to receive the programme or not. At the end, the average development score was 203.3 in one group and 201.3 in the other, a difference that the study could not tell apart from zero [@santos2022, p. 4341].

The first reading would be "visiting does not work". The evaluation of the delivery tells another story. At one of the measurements, fewer than a third of the children in the visited group (31.3%) had received a visit in the previous month [@santos2022, p. 4348]. In three years, the average was 28 visits per child, when the design expected weekly contact. Some children in the comparison group entered the programme. The pandemic suspended visits for about a year. And there was high turnover, low pay, insufficient training and a lack of supervision in the field [@santos2022, p. 4359-4360].

```svg alt="A hundred circles: 31 filled, visited in the previous month, and 69 empty, not visited" legenda="Each circle is one in a hundred children who should have been visited, as reported by mothers in one of the measurements. The programme planned and the programme delivered were different things."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">100 children in the visited group</text><circle cx="30" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="48" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="66" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="84" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="102" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="120" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="138" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="156" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="174" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="192" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="210" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="246" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="264" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="282" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="300" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="318" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="336" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="354" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="372" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="30" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="48" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="66" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="84" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="102" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="120" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="138" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="156" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="174" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="192" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="210" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="48" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="84" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="120" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="138" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="156" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="192" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="228" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="48" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="84" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="120" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="138" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="156" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="192" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="228" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="48" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="84" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="120" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="138" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="156" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="192" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="228" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="24" cy="172" r="6.5" fill="#34d399"/><text x="40" y="177" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">31 visited in the previous month</text><circle cx="24" cy="198" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="40" y="203" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">69 not visited in the previous month</text></svg>
```

What was tested, then, was the programme **as it reached the homes**, and not the idea of the visit. The authors say so clearly, and recall that the positive results in the region came from interventions at a much smaller scale, with quality control [@santos2022, p. 4360].

It is possible to look inside. In Lia Soares's doctoral thesis, at the University of São Paulo, 19 people linked to the programme in three cities in the state spoke about the work: visitors, supervisors, coordinators, carers. The difficulties gathered around bureaucracy, funding, staffing and access to rights; the qualities, around the bond with the families [@soares2023, p. 7]. No cost table from a pilot would bring those rows. They are 19 people from one state, and the study does not claim to measure frequency.

An older programme, *Primeira Infância Melhor* (Better Early Childhood), in the state of Rio Grande do Sul, completes the picture. Eduardo Viegas da Silva and colleagues compared 601 children who took part with 601 similar ones who did not. Overall, they found no effect on development at age four. Among the 121 families that started **during pregnancy**, the proportion of children with a delay was 60% lower [@viegas2022]. The article had an error of analysis that the journal corrected, and these two conclusions held in the corrected version. The group is small and was not drawn at random, so the finding is a lead. It points to a question that serves any transfer: *did the part that had the effect travel too?*

## The journey back breaks as well
So far, everything went from small to large. The opposite path is as common and gets less talk, because whoever comes from the large place arrives with prestige.

Jorge Aranda, Steve Easterbrook and Greg Wilson studied how seven small software companies looked after requirements, that is, what the system needs to do. They found practices very different from each other, which worked well enough for each company, a strong shared culture, and the company's principal holding on to this task long after delegating others. Requirement errors happened and were rarely catastrophic [@aranda2007]. It is an exploratory study, of seven cases.

Imagine someone who arrives at one of these companies with the process of a place with a thousand people: committee, document template, three approvals. Each piece solved a problem of people who do not know each other. Here, everyone has lunch together. The process costs the same and solves a problem that does not exist.

The three lists hold in both directions. "Someone has to decide what goes in" stays. "A committee decides" changes. And "does the owner really want to let go of this decision?" needs a conversation. Someone who comes from the large place and says "we used to do it like this" is skipping the licence in the same way as someone who says "you only need more machines".

## Part of the shrinking was a mirage from the start
Before you blame scale, suspect the pilot. Stefano DellaVigna and Elizabeth Linos had access to **all** the experiments run by two large government teams in the United States that test small nudges to behaviour, such as clearer letters and reminders. They compared 126 of them, with 23 million people, with those published in scientific journals. In the journals, the average effect was 8.7 percentage points. In the government teams, 1.4 [@dellavigna2022].

Six times smaller. The natural explanation, "effect is lost by growing", accounts for little. Their model attributes about 70% of the difference to selection: journals publish the tests that came out well, and tests with few people only "come out well" when they exaggerate. Most of the rest comes from the interventions being of different types [@dellavigna2022].

Omar Al-Ubaydli, John List and Dana Suskind organise the causes of the shrinking into three families: the calculation that took luck for effect; the people in the test, who did not represent the population; and the situation of the test, which does not repeat itself, because the one in charge was the researcher herself, with the best staff she could get [@alubaydli2017, p. 1-5].

Lúcia can put her own case through these three sieves before Omar does:

1. **Luck.** "We never lost any data in four years" may be care or may be lack of occasion. How many times did something try to go wrong?
2. **People.** Those who used the system knew each other and spoke up. At the new place, those who use it do not know anyone's name.
3. **Situation.** The one who maintained it was her, and she had written every part. Could someone else do it?

The third question is the hardest for anyone who worked alone. The lesson [aula:escalapequena] shows how to turn it into proof.

## "You have never seen scale" can also be a bad filter
It remains to examine the use people make of this lesson. The sentence "she has never seen scale" sounds technical, and sometimes it is. At other times it closes the door with a criterion nobody has measured.

First, because it predicts little: years and earlier job titles are hardly linked to performance [@vaniddekinge2019]. Second, because the opportunity was not fairly shared out. Someone who worked in a small town, in a social organisation, in a family business, who changed career, who had no introduction to the famous company, arrives with small systems for a reason that says nothing about their ability. Third, because many people at a large place look after a small part and have never seen the whole.

On the side of the interviewer, the alternative is not to lower the demand. It is to ask about what you want to know: "this is a request that consults a hundred machines; what would worry you?". The answer separates those who reason from those who have seen, and separates both from those who memorised.

On the side of the candidate, the risk is the reverse, and the lesson would be dishonest if it did not say so: some work is learnt only by doing it. Coordinating a recovery at three in the morning with five teams on the phone cannot be deduced from a sum. If the post demands that from the first week, "I would test it" is not an answer. The lesson [aula:lacunas] looks after that conversation.

## When not to use the three lists
- **When the question is about the past.** "Tell me about a problem you solved" asks for a story, in the form of [aula:star]. Opening three lists there looks like an escape.
- **When the decision is small and can be undone.** If you can try it and reverse it in an afternoon, try it. The card costs more than the mistake.
- **When you already know the destination.** If you have worked at a place of that size, tell what you saw.
- **As a shield.** "It needs a test" said about everything is another way of not answering. The third list is worth something only if it is short and if each item brings the test that takes it off the list.

# agora
## Exercises
::: exercicio 1. Which list does each sentence belong to?
Lúcia wrote five sentences. Say which list each belongs to and its licence: reason, sum or none yet.

1. "Keep a record of who changed each customer's details, and when."
2. "Send the report by message to the three people who look after the till."
3. "Read the whole file into memory before adding it up."
4. "Customers put up with ten minutes of downtime on a Sunday night."
5. "Test the way back before making the change."
:::

::: solucao
1. **Stays, by reason.** Knowing who changed it serves to explain a mismatch, at any size. The volume of the record changes, and that is a second sentence, for the second list.
2. **Changes, by sum.** Three people become a hundred, a hundred identical messages become noise, and nobody knows who answers. The aim ("the right person gets to know") stays.
3. **Changes, by sum.** The file grows with the data and memory has a ceiling. It is one of the patterns in Zhu's survey: piling up with no limit.
4. **Needs a test**, or rather, a question. It is a fact about people at the co-operative. Nothing authorises carrying it.
5. **Stays, by reason.** The way of testing changes a great deal, because rolling back an enormous database takes hours. The reason for testing grows with size.

The most common mistake is to put sentence 2 under "stays" because telling people is good. Telling people is the aim. Sending it to three people is the form.
:::

::: exercicio 2. The slack
A team measured with 5% precision up to 20 machines and wants to promise something for 400. What factor stays open if there is a hidden quadratic term? And a cubic one? How far must they measure for the quadratic one to leave at most 25% open?
:::

::: solucao
$N/m = 400/20 = 20$. Quadratic: $1 + 0.05 \times 20 = 2$. Cubic: $1 + 0.05 \times 400 = 21$.

For the last question, we need $0.05 \times 400/m \le 0.25$, or $m \ge 80$. Measuring on 80 machines costs far less than on 400 and cuts the slack from 100% to 25%. For the cubic one, with $m = 80$, $1 + 0.05 \times 25 = 2.25$ would still remain. The number of machines to rent depends, then, on what reading the code has already ruled out.
:::

::: exercicio 3. The miniature of the service desk
An office will have 8 service desks with a single queue. Before opening, management rehearses with 2 desks, sending in a quarter of the people. The quantities are: arrivals per minute, service time, number of desks, wait and patience (minutes until giving up). How many ratios with no units are there? Which stay equal? Will the rehearsal show a longer or a shorter wait than the real one?
:::

::: solucao
There are five quantities and one unit, time. Hence four ratios: level of use, patience over service time, number of desks and wait over service time. The fourth is what is measured. The first two stay equal. The number of desks does not.

At the same level of use, fewer desks give **more** waiting in the queue, as the table in the section "Watch it unfold" showed. The rehearsal will be gloomy. There is a smaller, opposite effect: with the longer wait, more people give up in the rehearsal, and that shortens the queue. Management should note down the people who gave up along with the wait, or it will read the relief as success.
:::

::: exercicio 4. When the small test starts to be worth it
Redo the sum for the test with a loss of 120 instead of 200, keeping the rest. What changes, and why?
:::

::: solucao
With no test: taking the risk costs $0.4 \times 120 = 48$, less than redoing it, for 60. Now the best course with no test is to take the risk.

Test on 10 machines: if it fails the design, redo it (a 12% chance, a cost of 60, or 7.2). If it passes, take the risk with a 31.8% chance of failure (a cost of $0.88 \times 0.318 \times 120 = 33.6$). With the price of 3, the total is 43.8. Test at peak: $15 + 21.6 + 0.64 \times 0.0625 \times 120 = 41.4$.

The small test became worth it, because now a bad result **changes** the decision: from taking the risk to redoing. The instrument is the same. What changed was the decision around it.
:::

::: exercicio 5. The seductive sentence
At the meeting, someone says: "there is a study showing that 98% of failures appear with three machines, so we can cut the load test". Answer in up to five sentences.
:::

::: solucao
"The study is good and says something else. It shows that, once the sequence of events is known, 98% of 198 severe failures could be **reproduced** with three machines. Discovering the sequence is another task, and the authors say that large sets make it more likely. Besides, response time under load is not what it counted. I would use the result to create more small tests of error handling, and I would keep the load test for the question that only it answers."

A good answer acknowledges the study, corrects the reading and proposes a use. A weak answer attacks the study or the person.
:::

## Qualifying exercise: the notice that brought absences down
A fictional case, with invented numbers. Edna works at a small organisation and created a notice by message for nursery families: "there is nursery tomorrow; reply if your child is not coming". A city's education department wants to adopt the idea in 300 nurseries and has called Edna in to talk. The question is: "does this work here?".

What Edna knows:

- The pilot covered 3 nurseries and 120 families. Absences fell from 12% in March to 7% in April.
- The year before, with no notice, the same nurseries had 12% in March and 8% in April.
- In the pilot, 95% of families had their own phone. In the city, according to the department, 70% have one, 20% share a phone with someone and 10% have none.
- The program sends one message at a time, and each takes 2 seconds.
- When a family does not reply, Edna herself phones. That is about 40 minutes a day for the three nurseries.
- Two head teachers said that families had praised "the lady who phones".

::: exercicio The request
Write what Edna would say to the department in three minutes. Include: what the pilot's numbers support, a range for the effect in the city, the three lists, a test that changes the decision and what would make her give up.
:::

::: solucao A commented solution
**What the pilot supports.** The 5-point fall is not all due to the notice. The year before, without it, absences had already fallen 4 points between March and April. The gain you can attribute is close to 1 point, and with three nurseries not even that point is safe. Whoever presents "from 12% to 7%" and keeps quiet about the year before loses the room when someone asks.

**The range in the city.** If the true effect in families with their own phone is 1 point, and none in the others, the city gains $0.7 \times 1 = 0.7$ of a point. If it is 5 points, and those who share a phone respond equally, it gains $0.9 \times 5 = 4.5$. The honest answer is "between less than 1 and about 4 points, and I would bet close to the start of the range".

**Stays.** Giving notice beforehand, in clear language, with a reply that is possible. Knowing who did not answer.

**Changes, by sum.** One message at a time: 120 families took 4 minutes; 24,000 would take more than 13 hours, and tomorrow's notice would arrive tomorrow. The phone calls: 40 minutes for 3 nurseries become about 67 hours a day for 300, that is, more than eight people full time.

**Needs a test.** Whether the effect comes from the message or from the phone call. "The lady who phones" is the most important clue in the case, and it came as praise. If what works is the call, the cheap part of the programme is the one with no effect. Also: how to reach the 30% with no phone of their own, who may be the very ones who miss most days.

**The test that changes the decision.** Thirty nurseries drawn at random into three groups: nothing, message only, message with a call made by someone from the department, and not by Edna. Compare the same months. Agree beforehand: if "message only" ties with "nothing", the city does not buy the messaging, and discusses whether it wants to pay for the calls.

**What would make her give up.** Finding out that absences come from transport or illness. No notice brings a bus.

**What this solution does not solve.** Thirty nurseries may be too few to see 1 point. Edna should say so and ask for help from someone who calculates sample sizes, instead of promising a certainty that the test will not give.
:::

| Criterion | Weak | Good | Excellent |
|---|---|---|---|
| Use of the year before | Does not see it | Sees it and reduces the effect | Sees it, reduces and says what is still unknown |
| The sum for what changes | "It needs more people" | Works out one of the two | Works out both and says which one sinks the plan |
| The phone call | Counts it as praise | Suspects it | Designs the test to separate it from the message |
| Who is left out | Not mentioned | Mentions the 10% | Realises they may be the ones who miss most |
| Tone | Sells or apologises | Informs | Informs and leaves the department better able to decide |

There is more than one defensible answer. A candidate may propose starting with the nurseries that have most absences, with no random draw, because the city is in a hurry. That gains speed and loses the comparison; if she says so, the choice is legitimate.

## A research project that fits in one semester
**Question.** Do interviewers rate a candidate from a small system higher when she presents the three lists, compared with when she only tells what she did?

**Method.** Two written versions of the same answer, with the same facts and a similar length. People who interview in technology receive one of them, at random, and score "reasoning", "honesty" and "would call back for the next stage". A third group receives the version that promises ("sure, it works").

**Data.** Between 150 and 300 people, with the analysis plan registered beforehand. Record the size of the rater's company.

**Threats to validity.** Text is not conversation. People who agree to take part may prefer reflective answers. The score is not a hiring decision, much less performance. The result may depend on the country.

**What would be surprising.** If the version that promises wins on "would call back" and loses on "honesty", this lesson's advice has a cost, and people deserve to know it.

# lembrar
## What is firm, what is reasonable and what is the lesson's own
**Firm.** The 63% sum and the slack of the small test are mathematics, with the assumptions written down. Almost all the severe failures in a sample from distributed systems could be reproduced with up to three machines [@yuan2014, p. 253]. There is a class of faults that appears only with size, documented in hundreds of reports [@zhu2026, p. 2].

**Reasonable, with limits.** An effect measured in small often appears smaller at scale, and part of the difference was already exaggeration in the small study [@dellavigna2022]. Who delivers matters as much as what is delivered, in the Kenyan case [@bold2013, p. 4]. A portion of a person's performance stays in the place where they worked [@huckman2006; @groysberg2008].

**The lesson's own.** The three lists, the division of licences into reason, sum and test, and the card. We joined ideas from several fields into a format for conversation. We did not find, in this search, a study that measured whether answering like this helps anyone to be hired.

## The debate that runs through the lesson
The underlying discussion is whether there is general knowledge about building systems or only a collection of places. Briand and colleagues bet on the places, with slow generalisation [@briand2017, p. 3]. Pearl and Bareinboim bet on a theory of when you may pass from one to another [@pearl2014, p. 14-15].

The lesson's position is that the dispute is settled case by case, through the list of differences. If you can write down how the two places differ and why that does not matter, use the general. If you cannot, you are facing a place, and the right attitude is to ask.

## Open questions
**Can one machine show what appears only on a thousand?** Zhu and colleagues still consider detection hard, and warn that the method may not hold for systems outside the Java environment [@zhu2026, p. 10]. *How to investigate:* repeat the survey on systems written in another language and count what share of the faults fits the same categories. *Threat:* public reports show what someone noticed and chose to tell.

**What part of experience travels?** Van Iddekinge's meta-analysis measures amount and type, and the authors ask for caution in using those measures for selection [@vaniddekinge2019]. What is missing is whether the **variety** of situations lived through predicts better than the years. *How to investigate:* classify work histories by number of distinct situations and compare with performance after one year. *Threat:* only those who were hired are observed.

**When does people's reaction appear?** In 3 schools there is no union; in 18 thousand contracts, there is. Nobody can say beforehand at what point the reaction starts. *How to investigate:* roll out in waves of growing size and record, at each wave, who began to object and why. *Threat:* news of the next wave already changes the current one.

## What would make this lesson change its advice
- A study showing that those who promise are hired and then deliver as much as those who add caveats.
- Evidence that years in large systems, carefully measured, predict performance in large systems well.
- Tools that find, on one machine and with few false alarms, almost all the faults of size. The third list would shrink a great deal.

## Sentences to take with you
| Situation | Instead of | Say |
|---|---|---|
| "Would it work here?" | "Sure, you only need to add more." | "The aim, yes. The form, at one point no: I checked at night. Do you have an hour when the numbers stop?" |
| "You have never seen this volume." | "But I learn fast." | "That is true. What I would look for first is whatever repeats once for each machine." |
| "So what do you bring?" | "A lot of dedication." | "Three kinds of care that do not depend on size, and the reason for each." |
| "How long would it take?" | "About 200 milliseconds." | "I do not know. I would measure with the peak load, and the result that would make me give up is this one." |
| "And if it goes wrong?" | "It will not." | "The point that worries me most is the request that gathers a hundred answers. I would start with a small share of users, with the way back ready." |

If you want the numbers behind each sentence, you have the card filled in. It stays with you, and does not go onto Omar's paper.

## For Monday
1. Choose a practice of yours that you are proud of. Write why it worked and what there was around it that helped.
2. Complete "it was small in..." for data, load, machines, failures at the same time and people. Mark where it was not so small after all.
3. Find one thing in your work that repeats once for each item that grows. Work it out with a hundred times more.
4. Take the last test you ran. Which result would have changed the decision? If none, why was it run?
5. Ask someone from a larger place: "what surprised you when it grew?". Listen without defending yours.
