# ideia
## First, what is not a trade-off
People use the word *trade-off* for almost anything. Here it will have a single meaning, and it starts from the case in which there is no trade-off at all.

::: definicao Dominance and trade-off
Let $a$ and $b$ be two options with scores $a_1, \dots, a_n$ and $b_1, \dots, b_n$ on $n$ criteria, where more is always better. Option $a$ **dominates** $b$ when $a_i \ge b_i$ on every criterion and $a_i > b_i$ on at least one. There is a **trade-off** between $a$ and $b$ when neither dominates the other: moving from one to the other improves something and worsens something.
:::

Apply this to Aurora Theatre. The in-house reservation has 5, 3 and 5. The queue has 4, 2 and 4. The queue loses on all three criteria. Between the two there is no trade-off: there is a worse option.

That should bother you. The queue is not a foolish idea, and plenty of competent people would choose it. If the table says it wins at nothing, there are two explanations. Either the queue really does not suit this theatre, or **the table lacks the criterion on which the queue is good**. In this case it does: the queue copes with many people at once, and none of the three criteria measures that. The part "Watch it unfold" adds that criterion and shows what happens.

So here is the first rule for reading a table: a dominated option is a question about the table before it is an answer about the option.

```svg alt="Plane with deadline across and cost up, from 1 to 5. In-house sits at deadline 3 and cost 5, the service at deadline 5 and cost 1, and the queue at deadline 2 and cost 4, inside the shaded area below and to the left of in-house" legenda="Further right and further up is better. The queue falls in the shaded area, where everything is worse than in-house. The service lies outside it: there you find a trade-off."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="50" y="50" width="180" height="210" fill="#6aaeff" opacity=".18"/><path d="M50 28V260H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="110" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="38" y="223" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="170" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="38" y="181" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="230" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="38" y="139" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="290" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="38" y="97" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="350" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="38" y="55" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="380" y="296" font-size="15" text-anchor="end" fill="#a9b7c6">deadline →</text><text x="12" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">cost ↑ (5 = cheapest)</text><circle cx="230" cy="50" r="9" fill="#6aaeff"/><rect x="342" y="210" width="16" height="16" fill="#c084fc"/><path d="M170 82l10 18h-20z" fill="#fb8b8b"/><text x="246" y="55" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">in-house</text><text x="336" y="223" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">service</text><text x="170" y="122" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">queue</text><text x="140.0" y="192.8" font-size="15" text-anchor="middle" fill="#d3dde8">area worse than</text><text x="140.0" y="212.8" font-size="15" text-anchor="middle" fill="#d3dde8">in-house</text></svg>
```

## A calculation from 1772
In September 1772 the chemist Joseph Priestley was hesitating over a job offer and asked Benjamin Franklin for advice. Franklin replied that he could not say *what* to decide, but he could say *how*. Divide a sheet into two columns, for and against. Over three or four days, note down the motives as they occur to you. Then estimate the weight of each. If one motive on one side equals two on the other, strike out all three. What is left shows which way the balance leans. He called this moral or prudential algebra [@franklin1772].

The letter holds two ideas that many spreadsheets have lost. The first is the reason for the method: the difficulty comes from the motives not all being present in the mind at once, and that is why he spends days gathering them. The second is honesty about the result. Franklin warns that such weights lack the precision of algebraic quantities, and that the gain is better judgement, with less risk of a rash step. And striking out equivalent motives is, in miniature, the exchange rate that comes later.

## The point where one decision pulls two ways
Software engineering named this in an evaluation method created at the Software Engineering Institute, the ATAM, short for Architecture Tradeoff Analysis Method. It separates two things [@kazman2002, p. 3]:

- **Sensitivity point**: an architecture decision that affects the measure of one quality attribute.
- **Tradeoff point**: a decision that affects more than one measure, some for the better and others for the worse.

The difference steers the conversation. A sensitivity point is settled by testing: how much memory gives a response in 2 seconds? A tradeoff point is not settled by testing alone, because after measuring both sides you still have to say how much one is worth against the other. The short lock on the seat is a tradeoff point. It improves the guarantee of a unique seat and worsens the wait for everyone else at the checkout.

The same authors acknowledged a limit of the ATAM. The biggest trade-offs in a large system tend to be economic, and the method gave no guidance on those [@kazman2002, p. 1]. For that reason they created a second method, the CBAM, which brings cost and benefit into the calculation. We will come back to it with real numbers.

## Trade-offs that recur in architecture
Some trade-offs turn up so often that it pays to know them beforehand. Guilherme Vale and colleagues interviewed nine practitioners about fourteen patterns used with microservices, and counted how many people mentioned each gain and each pain [@vale2022, p. 5-6]. Here are five of them:

| pattern, and how many people used it | most cited gain | most cited pain |
|---|---|---|
| single point of entry, *gateway routing* (9) | decoupling (7) | single point of failure (4) |
| configuration kept outside the service (8) | decoupling and maintenance (6 each) | complexity (3) |
| reads separated from writes, CQRS (6) | scale (3) | complexity (5) |
| helper process, *sidecar* (5) | being able to monitor (5) | operational complexity (1) |
| consolidating workloads on one machine (5) | scale (5) | none |

Two readings. The first: the most common pain is "complexity", a word that does not say who suffers. Operational complexity is a person awake at three in the morning. When you write down a trade-off, replace "more complex" with who has to do what in addition.

The second is the last row. Nobody reported any pain from consolidating workloads. That almost certainly says something about the sample, five people, and not about the pattern: workloads on the same machine compete for resources. **An option with no price in your table is an option nobody has investigated.** This interpretation is the lesson's own.

Richards and Ford reach the same place from experience. They treat it as the first law of the craft that everything in architecture is a trade-off, and add that whoever thinks they have found an exception has probably not found the price yet [@richardsford2020, p. 19]. "Law" there is a manner of speaking. Between two given options, one may dominate the other, as the queue has shown. The advice holds all the same, because it is about the recommended option against everything left out. In your next design review, ask for its price before you ask for its benefits.

## A constraint does not go into the sum
Some requirements are not for trading. If the law requires concession tickets, an option that cannot sell them is out, even if it is cheap and ready tomorrow. Eric Smith, in a University of Arizona thesis devoted to tradeoff studies in engineering, separates mandatory requirements from those that can be negotiated: the former must be met, or the alternative is not viable [@smith2006, p. 27].

Mixing the two is a silent mistake. Give a score of 1 on "complies with the law" and a weight of 5, and the illegal option loses only a few points. An excellent deadline can make up for them, and the table recommends breaking the law. **Whatever cannot be compensated leaves the table and becomes a filter**, applied beforehand.

## A drawback is not a risk
The other frequent confusion is between what will happen and what may happen. A 2025 study, which we will use in the next part, puts it this way: a drawback always affects the solution, like an expensive licence; a risk has a probability, and may never occur [@borowa2025, p. 5]. "The team will have to build it" is a drawback of the in-house reservation. "The person who knows the database may leave halfway through" is a risk. You accept or refuse the first. You accept, reduce or watch the second.

If you write down only the risks, you hide the certain price behind the possible one.

## A well-written price answers three questions
"Worse: more complex" is not a price. In the author's practice, the column of what gets worse is ready only when it answers three questions, for **every** option, including the preferred one.

**Who feels it, and in what unit?** "It gets slower" becomes "the ticket seller waits 4 seconds per sale, about 200 times a day". Without a person and a unit, nobody can say whether they accept it.

**Does the price come with the choice, or does it belong to today?** The theatre's own reservation will always ask for someone to look after it: that comes with the choice. "The team has never built a lock like this" is true this season, and stops being true after the first one. The second kind carries the date on which it was read. Mixing the two turns a passing defect into an eternal argument. The opposite mistake is worse: calling a price temporary when it will never go away.

**What fact would bring the rejected option back?** Each rejected option gets a door. *Ajar*, when the refusal came from circumstances, with the fact that opens it. *Closed*, when it breaks the law or a principle, with the reason. "If the scenario changes" is not a fact. "If the hall goes from 300 to 900 seats" is. The full trigger, with an owner and a date, is in [aula:adrvivo].

```svg alt="Four doors at the theatre. Own reservation, open: the one chosen. Queue, ajar: back with a larger hall. Service, ajar: back if the deadline shrinks. Selling without half-price tickets, closed: it breaks the law" legenda="One door per option. Open is the one chosen. Ajar comes back with a fact, written beside it. Closed does not come back, and the sheet says why."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="20" y="14" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><path d="M20 14l-0 58l16 -8v-42z" fill="#34d399" opacity=".85"/><path d="M44 43H60" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M62 43l-8.0 -5v10z" fill="#34d399"/><g transform="translate(348 26) scale(1.35)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="82" y="39" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Own reservation</text><text x="82" y="61" font-size="15" text-anchor="start" fill="#34d399">open: the one chosen</text><rect x="20" y="86" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><path class="move" d="M20 86v58l34 -5v-48z" fill="#facc15" opacity=".8"><animate attributeName="d" dur="5s" repeatCount="indefinite" values="M20 86v58l34 -5v-48z;M20 86v58l26 -7v-44z;M20 86v58l34 -5v-48z"/></path><g transform="translate(348 98) scale(1.35)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="82" y="111" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Queue, confirmed later</text><text x="82" y="133" font-size="15" text-anchor="start" fill="#facc15">back if the hall reaches 900</text><rect x="20" y="158" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><path class="move" d="M20 158v58l34 -5v-48z" fill="#facc15" opacity=".8"><animate attributeName="d" dur="5s" repeatCount="indefinite" values="M20 158v58l34 -5v-48z;M20 158v58l26 -7v-44z;M20 158v58l34 -5v-48z"/></path><g transform="translate(348 170) scale(1.35)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.785 6l8.215 8.215l-2.054 2.054a5.81 5.81 0 1 1 -8.215 -8.215l2.054 -2.054" /><path d="M4 20l3.5 -3.5" /><path d="M15 4l-3.5 3.5" /><path d="M20 9l-3.5 3.5" /></g><text x="82" y="183" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Hired service</text><text x="82" y="205" font-size="15" text-anchor="start" fill="#facc15">back if the deadline shrinks</text><rect x="20" y="230" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><rect x="20" y="230" width="44" height="58" fill="#fb8b8b" opacity=".75"/><g transform="translate(30 245) scale(1.05)" fill="none" stroke="#0f1419" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><g transform="translate(348 242) scale(1.35)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="82" y="255" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">No half-price tickets</text><text x="82" y="277" font-size="15" text-anchor="start" fill="#fb8b8b">no way back: breaks the law</text></svg>
```

There is a fourth kind of care, about living together. The review guide of [adr_hub](https://github.com/sophie-pyxis/adr_hub), a public project by the author, asks for the options to be written with the same care and for **whoever prefers the other one to check its text** [@adrhub, review guide]. Three lines for the rejected option and three paragraphs for the chosen one are already a vote.

The price of this care is time: some twenty minutes per option in the author's experience, with no formal measurement. It is not worth it for something you can undo in a day. And if there is only one real option, write that down. A straw opponent misleads more than an empty line. How to record the refusal inside the document is covered in [aula:adr] and [aula:adrmodelo].

## A weight is an exchange rate
Asked what a weight is, almost everyone answers "importance". That answer produces wrong tables, and it is worth the effort of replacing it.

In the weighted sum, an option's total is
$$ V(a) = \sum_{i=1}^{n} w_i\, a_i $$
Suppose an option loses $\Delta_1$ points on criterion 1 and gains $\Delta_2$ on criterion 2. The total does not change when
$$ w_1 \Delta_1 = w_2 \Delta_2 \quad\Longleftrightarrow\quad \frac{\Delta_2}{\Delta_1} = \frac{w_1}{w_2} $$

The ratio between two weights says how many points of one criterion pay for one point of the other. It is an exchange rate. At the theatre, unique seat weighs 5 and deadline weighs 3. So one point of unique seat is worth 5/3 of a point of deadline.

Now give the points a meaning. Say that falling from 5 to 4 on unique seat means one double sale per season, and that each point of deadline means three weeks. These numbers are invented for the lesson. The weights 5 and 3 then claim that the management would accept one seat sold twice per season in exchange for opening the box office five weeks sooner. **The people who run the theatre can judge that sentence. They cannot judge "weight 5".**

Denis Bouyssou, a decision theory researcher at the French CNRS, sums up the caution in a course for doctoral students: when you build this kind of model by direct methods, importance has no explicit role, and the word "weight" should not even be uttered [@bouyssou, slide 64].

## The weight depends on the size of the difference
If the weight converts one scale into another, it depends on where each scale begins and ends. A meta-analysis of real cases, by Mika Marttunen, Valerie Belton and Judit Lienert, recalls the definition from value theory: the weight is a scaling factor, which reflects how much it is worth to cover the whole range of that criterion, from the worst to the best possible result [@marttunen2018, p. 4-5].

The consequence is surprising. "Cost matters a great deal to us" does not justify a high weight on cost. If the three options cost between 100 and 103 thousand pounds, the difference is small and the weight of cost should be low, however much the company worries about money. If they cost between 100 and 600 thousand, the same criterion deserves a high weight. The right question is never "how much does cost matter?". It is "**how much does it matter to go from 600 to 100, compared with going from nine months to six?**". This way of asking is called *swing* weighting, because it compares the swing on one criterion with the swing on the other.

Ralph Keeney, one of the founders of the field, devoted a paper to twelve frequent mistakes in defining value trade-offs, with suggestions for avoiding them [@keeney2002]. We had access only to the abstract; the paper is the next thing to read for anyone who is going to lead this kind of conversation.

## What the sum assumes without telling you
Adding up scores looks neutral. It is not. A sum represents somebody's preferences only if those preferences have a certain form, and the theory says which.

::: definicao Independence between criteria
Preferences over a group of criteria are **independent** of the others when the order between two options that differ only within that group does not change if we alter the common value of the remaining criteria.
:::

::: exemplo Fish, meat and wine
With white wine, a person prefers fish to meat. With red wine, the same person prefers meat to fish. The preference for the dish depends on the wine [@bouyssou, slide 40]. No sum of a "dish score" and a "wine score" reproduces that order. Here is why: the first preference would require a higher score for fish, and the second a higher score for meat.
:::

The central theorem of the field states that, with three or more criteria that make a difference, and under technical conditions of continuity, preferences can be represented by a sum **if and only if** the order is complete, coherent, and the criteria are independent in this sense [@bouyssou, slide 61]. With two criteria, one further condition is needed [@bouyssou, slide 59].

In architecture, independence fails more often than people think. A copy of the database in another region is worth a lot if someone is on call to switch it on, and almost nothing if nobody is. "Redundancy" and "on call" are the fish and the wine. There are two honest ways out. The first is to merge the two into one criterion, such as "time to recover after an outage". The second is to compare complete packages, not loose pieces.

## Three answers to the same difficulty
The existing methods differ in how far they are willing to reduce a choice to a number.

| family | what it does | what it asks of the decision-maker | who loses when it goes wrong |
|---|---|---|---|
| weighted sum, SMART, CBAM | converts everything into one currency and ranks | to state the exchange rate | whoever sits on a criterion that was compensated |
| qualitative comparison: Pugh, pros and cons | marks better, same or worse and looks for a hybrid option | to agree on the criteria | whoever suffers a huge difference marked only as "worse" |
| outranking methods, such as ELECTRE | compares in pairs and admits "these cannot be compared" | to state veto limits | whoever needed a complete order |

Davide Falessi, Giovanni Cantone, Rick Kazman and Philippe Kruchten compared the techniques proposed for software architecture. They concluded that none is the best. Each is more susceptible to certain difficulties, and their recommendation is to choose the technique by the difficulty you want to avoid [@falessi2011]. It is a trade-off about how to make trade-offs.

# imagine
## Where the scales help and where they mislead
The scales are right about the main point: both flats have something in their favour, and neither pan stays empty. They mislead about another. On a pair of scales, the weight is in the thing. In a decision, the weight is in whoever chooses, and two honest people look at the same flats and see the scales tip opposite ways.

They also hide a deeper assumption: that a point of balance always exists. Philosophy has debated this for decades with a short argument. Imagine a career in music and another in law, and suppose that neither seems better to you. Are they equal? If they were, a small pay rise in law should settle the matter. For many people it does not. So the two were not better, worse or equal [@hsieh2025]. Some conclude that certain values have no common measure. Others reply that all that is missing is clarity about what we want. The debate is still open.

For people who design systems, the small improvement test is useful in practice. If two options seem tied, improve one of them slightly in your mind, with 5% less cost. If that settles it, it really was a tie, and any tie-break will do. **If it does not, the equal total is hiding differences that nobody knows how to convert**, and one more decimal place will not help. It is time to talk about what each side loses.

# preveja
## The same person, two exchange rates
The prediction asked for in this part has a right answer: the sum gives 37 against 44. The greater difficulty comes before it, when the weights are chosen. What people say they value changes with the way you ask.

A classic experiment by Amos Tversky, Shmuel Sattath and Paul Slovic, described in Smith's thesis, used two road safety programmes. Programme X would leave 500 deaths a year and cost 55 million dollars. Programme Y would leave 570 and cost 12 million. When the question was "which do you choose?", 67% went for X. When the cost of X was left blank and people had to say what amount would make the two equal, fewer than 4% wrote 55 million or more [@smith2006, p. 143].

The two answers do not fit together. Whoever chooses X is saying that 70 lives are worth the 43 million difference. Whoever fills in a lower amount is saying that they are not. Choosing draws attention to the nobler criterion; filling in a number draws attention to the proportion. A table of weights asks for numbers. A meeting asks for choices. **Do not be startled when the same board approves the weights in the morning and rejects their result in the afternoon.**

## Detailing a criterion raises its weight
Martin Weber, Franz Eisenführ and Detlof von Winterfeldt asked participants to distribute weights over trees with three objectives, detailed into three, four, five or six attributes. The more detailed parts received significantly higher weights than the less detailed ones, with several weighting techniques [@weber1988].

Think about how a technical team's table comes into being. "Security" becomes four rows, because there is a specialist in the room. "The buyer's experience" becomes one, because nobody from the box office was invited. No one acted in bad faith, and the table was born tilted.

## Changing the range and not the weight
The second predictable mistake is the reverse of the rule in the previous part. Rüdiger von Nitzsch and Martin Weber varied the range of outcomes of a criterion. Theory requires the weight to follow the range. People adjusted less than they should have, with both methods tested [@nitzsch1993].

Put the two findings together and you have a script for a mistake that keeps coming back: the team reuses the weights from the last project, with other ranges of cost and time, and does not notice that it has changed its mind without meaning to.

## The list of options is born short, and nobody misses the rest
The table compares only what is in it. How many options does a competent person leave out? Antonio Dacorso measured this in the PhD thesis he defended at the University of São Paulo. He gave the case of a strategic decision to 174 MBA students from four schools in Greater São Paulo. Then he gathered everyone's answers into a tree of possible alternatives.

In the control group, each person produced five alternatives on average. They covered 39% of the main branches of the tree and 17% of the smaller ones [@dacorso2004, p. 116]. Declared experience with similar problems made no statistical difference [@dacorso2004, p. 115].

The author tested two well-known remedies. One was to separate the moment of creating options from the moment of judging them, advice repeated in every workshop. The average went from 3.53 to 3.89 alternatives, after an adjustment. The difference is small and may be chance: the p-value was 0.16 [@dacorso2004, p. 127-128]. The hypotheses were not accepted. The result does not prove the advice useless. It shows that the advice deserves less confidence than it receives.

The most useful thing the tree revealed lies in the method. **No single person saw the whole picture, and the people taken together saw far more.** Ask for options in writing, separately, before the meeting, and pool them. It is cheap, and it does not depend on anyone being more creative.

## How people who decide architecture really decide
Sandun Dasanayake and colleagues interviewed ten people responsible for architecture in three small and medium-sized European companies. Only one claimed to use a method that was at least semi-formal. Five teams chose the option that met criteria agreed beforehand, three compared pros and cons, and two settled for the first satisfactory option [@dasanayake2015, p. 5-6]. Among the supports each person named for their own decisions, experience appeared in nine cases and intuition in seven [@dasanayake2015, p. 6]. Four of them pointed out the danger that came with it: missing a better solution [@dasanayake2015, p. 7].

These are ten interviews in three companies, enough to describe and not enough to generalise. A 2026 questionnaire, with 54 people from different companies, adds a fact about who is in the room. Twenty-one said that an architect often takes part in the decisions, and only sixteen had someone with that title on their team [@borowa2026, p. 8]. The authors conclude that informal architects exist. If the job title decides who votes on the table, some of the people who decide are left out.

## Experience does not protect you
The natural guess is that experienced people make fewer mistakes in this kind of judgement. Klara Borowa, Rodrigo Rebouças de Almeida and Marion Wiese tested a training session on three techniques: list more than one solution, state at least one drawback of each and state at least one risk. Sixteen students and 20 practitioners took part, in pairs from the same project. One person in each pair had the training and the other did not. Then each of them discussed aloud improvements to the architecture they knew [@borowa2025, p. 4-5].

| measure, average per person | without training | with training | p-value |
|---|---|---|---|
| biased statements | 49.9% | 23.1% | 0.0008 |
| drawbacks mentioned | 2.75 | 5.00 | 0.0123 |
| times several options were listed | 1.75 | 3.81 | 0.0018 |
| arguments against an option | 3.25 | 7.28 | 0.0022 |
| risks mentioned | 2.13 | 3.25 | 0.0692 |

The numbers come from Table V of the study [@borowa2025, p. 7] and leave out two pilot pairs. Three results deserve attention. The rise in risks mentioned was not statistically significant. Confirmation bias, which is looking only for whatever supports the choice already made, did not fall significantly either. And practitioners showed **more** bias than students, with and without training. The research team suggests that attachment to a system one has worked on for years may explain it [@borowa2025, p. 8-9].

The limits: people were volunteers, the classification of what they said depends on the reader, and counting biased sentences is a simplification of thought [@borowa2025, p. 10]. Nor did anyone measure whether the decisions got better. The study shows that the *reasoning* changes. That is less than we would like, and it already justifies writing the weak point next to the choice, as the lesson asks.

# rodar
## How far the decision is from flipping
The lesson's sum gives a winner. A management team needs one more piece of information: how much its opinion would have to change for the winner to be someone else. There is a formula for that.

::: teorema Tipping point of a weight
Let $a$ and $b$ be two options, $F = V(a) - V(b)$ the lead between the totals and $d_k = a_k - b_k$ the difference on criterion $k$. With the other weights held fixed, the two tie when the weight of criterion $k$ is
$$ w_k^{*} = w_k - \frac{F}{d_k} \qquad (d_k \ne 0) $$
On one side of $w_k^{*}$, $a$ wins; on the other, $b$ wins. So when a single weight varies, each pair of options changes order at most once.
:::

::: demonstracao
Replacing $w_k$ with $w_k + t$ changes the lead to $F + t\,d_k$, because the other terms stay the same. As a function of $t$ this is a straight line with slope $d_k \ne 0$, and such a line crosses zero exactly once, at $t = -F/d_k$. The lead has one sign before that point and the opposite sign after it.
:::

In the lesson, $a$ is the in-house option, $b$ is the service, and the lead is $F = 44 - 37 = 7$.

| Criterion | Weight today | Difference between scores | Weight at which they tie |
|---|---|---|---|
| unique seat | 5 | 5 - 4 = 1 | 5 - 7 ÷ 1 = -2 (impossible) |
| deadline | 3 | 3 - 5 = -2 | 3 + 7 ÷ 2 = 6.5 |
| cost | 2 | 5 - 1 = 4 | 2 - 7 ÷ 4 = 0.25 |

Three readings follow. On the deadline, the tipping point is 6.5: the management would have to give the deadline more weight than the unique seat. On cost, it is 0.25: the service would win only if cost hardly mattered. And on the unique seat, the point of balance is negative. A negative weight makes no sense, so **no weight on the unique seat changes this choice**. A meeting that spends an hour on whether that weight should be 4 or 5 is discussing something that decides nothing.

The table is there, then, to decide *what is worth discussing*. That is a better use for it than giving the answer.

## Every weight at once
Moving one weight at a time does not show what happens when two change together. With three criteria, we can test everything. We tried every whole-number weight from 1 to 10 and counted who wins. Then we added the missing criterion, "coping with the peak", with scores invented for the lesson.

You can redo it in a spreadsheet with a thousand rows, one per combination. The in-house option beats the service when the weight of the seat, plus 4 times the weight of cost, is more than 2 times the weight of the deadline. On the peak, the scores are 2 for in-house, 5 for the queue and 4 for the service, and the combinations become 10,000.

| Criteria | In-house | Queue | Service | Tie |
|---|---|---|---|---|
| the lesson's three | 874 | 0 | 110 | 16 |
| the three and the peak | 3,810 | 3,441 | 2,301 | 448 |

In the first row of the table, the queue has zero wins in a thousand combinations. That was to be expected: it is dominated, and the part "Line by line" proves that no weight can save it. In the second row, the queue wins more than a third of the time. **One extra criterion did what no adjustment of weights could do.**

Read these counts with care. "Wins in 87% of the combinations" is not "has an 87% chance of being right". The count treats every weight from 1 to 10 as equally plausible, and that is an assumption of the count. The number is good for comparing how firm two decisions are, not for announcing certainty.

## What if the scores are wrong?
Weights are opinions, and so are scores. "Deadline 3" came from somebody's estimate. Let each score go up or down by one point, within the scale, and redo the sum with the lesson's weights.

The in-house scores 5, 3 and 5 turn into $2 \times 3 \times 2 = 12$ combinations, because a 5 can only go down. The service scores 4, 5 and 1 turn into $3 \times 2 \times 2 = 12$. Together, that makes $12 \times 12 = 144$.

| Result | Combinations | Share of the total |
|---|---|---|
| in-house wins | 101 | 70% |
| tie | 12 | 8% |
| the service wins | 31 | 22% |

The in-house option wins in 70% of the combinations. That is an advantage, and it is far from unanimous. Whoever tells the management that the decision is "44 to 37" is showing a precision that the scores do not have. Whoever says "it wins, unless we got two or three scores wrong in the same direction" is saying what is known.

The next question is where to spend a week of investigation. The answer comes from the same logic: on the score that moves the lead most when it changes by one point, and that the team knows least about. Here the weights say that one point on unique seat moves 5, and the team can test that guarantee with a prototype in a few days.

## The average score hides bad luck
There is an uncertainty that does not come from poor estimates. An option may give a different result each time. Take two designs with a score of 8 on availability. The first delivers 8 every time. The second delivers 10 in eight months out of ten and 0 in the other two. The average is the same: 0.8 × 10 + 0.2 × 0 = 8. For a blog, it makes no difference. For ticket sales in the week of an opening night, one month with a score of 0 may close the theatre.

The weighted sum, on its own, cannot tell the two apart. If you need to, there are two ways: create a criterion for the worst case ("longest time down in a season") or set a limit as a filter ("never more than two hours"). Both oblige you to say how much bad luck is acceptable, and that answer belongs to whoever answers for the theatre.

## A real case in which uncertainty changed the leader
The system that processes data from NASA's Earth observation satellites received hundreds of gigabytes a day. Its manager had a limited annual budget and many improvements on the wish list. The team applied the CBAM: it shared 100 votes among ten scenarios, gave each response level a utility from 0 to 100 and worked out, for ten strategies, the benefit divided by the cost [@kazman2002, p. 9-15].

In the first round, the winner was "store the order as soon as it arrives", with a return of 0.79. In the second, the team listed risks. The chosen database might be discontinued, the new interface might need far more code, and so on. With the risks, the maximum cost of that strategy went from 1,200 to about 7,150 [@kazman2002, p. 17-19]. The table repeats the comparison with five of the ten strategies.

Without risk, the return is the benefit divided by the cost: in the first row, $950 / 1200 = 0.79$. With risk, the final column is the midpoint between the worst and the best return: $(0.119 + 0.790) / 2 = 0.45$.

| Strategy | Benefit | Cost | Without risk | Worst | Best | With risk |
|---|---|---|---|---|---|---|
| 1 store order at once | 950 | 1,200 | 0.79 | 0.119 | 0.790 | 0.45 |
| 2 split large orders | 200 | 400 | 0.50 | 0.409 | 0.611 | 0.51 |
| 3 bundle small orders | 275 | 400 | 0.69 | 0.563 | 0.840 | 0.70 |
| 8 notify real failures | 150 | 300 | 0.50 | 0.409 | 0.611 | 0.51 |
| 9 track every item | 225 | 1,000 | 0.23 | 0.123 | 0.275 | 0.20 |

The leader fell to fourth place. The third strategy, more modest and with no listed risk, took the lead. The report goes further and works out the chance that each ordering is wrong: the probability that the old leader is better than the new one came to 23%. The practical rule it offers is a good one: if that probability between two options falls between 40% and 60%, spend more effort on estimating rather than choosing [@kazman2002, p. 20].

```svg alt="Two vertical axes, without risk and with risk. Storing the order at once falls from 0.79 to 0.45. Bundling small orders stays near 0.70 and becomes first. Splitting large orders stays near 0.50, and tracking every item near 0.20" legenda="Each line is a strategy from the NASA case. On the left, the return without risks; on the right, with them. The line that plunges is the one that looked best."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M120 48V262M282 48V262" stroke="#475569" stroke-width="2"/><text x="120" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">without risk</text><text x="282" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">with risk</text><path d="M120 53L282 155" stroke="#fb8b8b" stroke-width="3"/><circle cx="120" cy="53" r="6" fill="#fb8b8b"/><circle cx="282" cy="155" r="6" fill="#fb8b8b"/><text x="108" y="58.0" font-size="15" text-anchor="end" fill="#fb8b8b">0.79</text><text x="294" y="172" font-size="15" text-anchor="start" fill="#fb8b8b">0.45 store</text><path d="M120 83L282 80" stroke="#34d399" stroke-width="3"/><circle cx="120" cy="83" r="6" fill="#34d399"/><circle cx="282" cy="80" r="6" fill="#34d399"/><text x="108" y="88.00000000000003" font-size="15" text-anchor="end" fill="#34d399">0.69</text><text x="294" y="85" font-size="15" text-anchor="start" fill="#34d399">0.70 bundle</text><path d="M120 140L282 137" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 4"/><circle cx="120" cy="140" r="6" fill="#6aaeff"/><circle cx="282" cy="137" r="6" fill="#6aaeff"/><text x="108" y="145.0" font-size="15" text-anchor="end" fill="#6aaeff">0.50</text><text x="294" y="136" font-size="15" text-anchor="start" fill="#6aaeff">0.51 split</text><path d="M120 221L282 230" stroke="#c084fc" stroke-width="3" stroke-dasharray="2 4"/><circle cx="120" cy="221" r="6" fill="#c084fc"/><circle cx="282" cy="230" r="6" fill="#c084fc"/><text x="108" y="226.0" font-size="15" text-anchor="end" fill="#c084fc">0.23</text><text x="294" y="235" font-size="15" text-anchor="start" fill="#c084fc">0.20 track</text></svg>
```

Notice two details of method. The team used votes in multiples of five, because it felt that more precision was not justified [@kazman2002, p. 11]. And it settled the weights by consensus, talking, instead of voting separately as the method asked [@kazman2002, p. 11]. The second choice has a price, which the part "Break it on purpose" discusses.

## A whole case: the price of fish in real time
Everything here is composite and fictional, with invented numbers. Follow it from the request to the result, and notice when the best option appears.

**The request.** The Maré Cheia network has 26 fish markets. The price moves at the quayside auction, and the board in each market is updated once, at 4 a.m. At the members' meeting the director, Hermínio, promised "prices in real time". Cícera, the principal, receives the task in one sentence: "have it live by June".

**The options at the first meeting.** Policarpo, who develops the board, brings three.

| option | better | worse, and who feels it |
|---|---|---|
| A. update every 15 minutes | the board follows the quay | the service bill, paid by the network |
| B. a program that is always on | a delay of seconds | someone on call on Sundays too |
| C. twice a day, at 4 a.m. and 2 p.m. | almost nothing to maintain | whoever buys at 8 a.m. sees the 4 a.m. price |

Policarpo defends A with a sensible principle: "we only pay for what we use". Each update works for 2 minutes, and the service costs 50 centavos a minute. That is 96 a day, 96 reais, 2,880 a month.

### The calculation had another variable
Cícera opens the service's price page. There is a **minimum of 10 minutes per run**. Each update costs 5 reais, and not 1.

| option | runs per day | per day | per 30-day month |
|---|---|---|---|
| A, as Policarpo worked it out | 96 | R\$ 96 | R\$ 2,880 |
| A, with the minimum charged | 96 | R\$ 480 | R\$ 14,400 |
| B, always on | not applicable | R\$ 432 | R\$ 12,960 |
| C, twice | 2 | R\$ 10 | R\$ 300 |

The question the author asks before comparing costs is: **which variable rules the bill?** Here it is not the volume of data or the minutes of work. It is the number of times. With $n$ runs a day, the scheduled option costs $5n$ reais, and the one that is always on costs 432. They cross at $n = 432/5 = 86.4$. From 87 runs a day, staying on all day is cheaper than switching on from time to time.

```svg alt="Chart of daily cost by number of runs. The scheduled line rises 5 reais with each run. The always-on line stays at 432 reais. They cross near 86 runs. With 96, scheduled costs 480; with 22, it costs 110" legenda="Runs per day are on the horizontal axis. The blue line charges per run; the purple one is fixed. To the right of the yellow point, switching on from time to time costs more than staying on."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="280.6" y="26" width="87.4" height="210" fill="#fb8b8b" opacity=".13"/><path d="M56 22V236H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56.0 236.0L368.0 32.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M56 89.1H368.0" fill="none" stroke="#c084fc" stroke-width="3.5" stroke-dasharray="9 5"/><text x="50" y="173.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="50" y="105.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><text x="50" y="37.0" font-size="15" text-anchor="end" fill="#a9b7c6">600</text><text x="56.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="113.2" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">22</text><text x="212.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="305.6" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">96</text><text x="368.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">120</text><circle cx="280.6" cy="89.1" r="7" fill="#facc15"/><text x="270.6" y="75.1" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">they cross at 86</text><text x="66" y="111.1" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">always on: 432</text><circle cx="113.2" cy="198.6" r="6" fill="#34d399"/><text x="127.2" y="210.6" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">D: 22 runs, 110</text><circle cx="305.6" cy="72.8" r="6" fill="#fb8b8b"/><text x="362.8" y="113.1" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">A: 480</text><text x="384" y="278" font-size="15" text-anchor="end" fill="#a9b7c6">runs per day</text><text x="8" y="16" font-size="15" text-anchor="start" fill="#a9b7c6">reais per day</text><g transform="translate(200 155.3) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="230" y="173.3" font-size="15" text-anchor="start" fill="#6aaeff">5 per run</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M56.0 236.0L368.0 32.0"/></circle></svg>
```

The calculation was redone on the whiteboard, with Policarpo holding the pen. His principle was right, and his variable was wrong. Put that way, he found the crossing point himself.

### Before the expensive choice, a cheap probe
It remained to be seen whether a real-time price changed any purchase. Hermínio was certain. Lourival, who has sold fish in one of the markets for thirty years, was certain too, of the opposite: "after nine the quay goes to sleep".

Building option B would take two people six weeks, 480 hours. Cícera proposes a **probe**: a short test, done before the work, that answers one question only. For six days, in five markets, someone notes the quay price and the board price every half hour. That is 40 minutes a day in each market, 20 hours in all, or 4% of the work.

The probe sheet was written the day before:

- **Question.** After 4 a.m., does the quay price move more than 5% away from the board, on at least half of the days?
- **Yes** leads to a discussion of A or B. **No** leads to C.
- **Could not decide**, if notes are missing on more than two of the six days.
- **What it does not prove.** That customers would buy more. That it would hold at another time of year.

The third answer is the one most often missing. Without it, a failure of the probe itself is read as a failure of what was being tested.

```svg alt="Traffic light with three lamps and five markets: three answered yes, one no, and one stayed on the grey lamp, could not decide, because the quay was shut for four days. Below, what the probe does not prove: higher sales and other seasons" legenda="Each fish is a market. The grey lamp is counted apart: there the probe failed, and the market said neither yes nor no."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><rect x="16" y="14" width="76" height="204" rx="20" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><circle cx="54" cy="48" r="26" fill="#34d399"/><text x="108" y="40" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">yes</text><text x="108" y="62" font-size="15" text-anchor="start" fill="#e6edf3">the price moves after 4</text><g class="move"><g transform="translate(250 35)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#34d399"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.0s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><g class="move"><g transform="translate(298 35)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#34d399"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.4s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><g class="move"><g transform="translate(346 35)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#34d399"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.8s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><circle cx="54" cy="116" r="26" fill="#fb8b8b"/><text x="108" y="108" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">no</text><text x="108" y="130" font-size="15" text-anchor="start" fill="#e6edf3">the 4 o'clock board will do</text><g class="move"><g transform="translate(250 103)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#fb8b8b"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.0s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><circle cx="54" cy="184" r="26" fill="#94a3b8"/><text x="108" y="176" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">could not decide</text><text x="108" y="198" font-size="15" text-anchor="start" fill="#e6edf3">rain: quay shut for 4 days</text><g class="move"><g transform="translate(346 170)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#94a3b8"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.0s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><rect x="16" y="232" width="368" height="66" rx="9" fill="#1d1a0c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(28 249) scale(1.3)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="72" y="258" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">what the probe does not prove:</text><text x="72" y="281" font-size="15" text-anchor="start" fill="#e6edf3">higher sales; another season</text></svg>
```

**The result.** Three markets gave a yes. One gave a no. The fifth, Lourival's, stayed at "could not decide": rain shut the quay on four of the six days. With only two answers on the sheet, it would have gone in as a "no", and Lourival's story would have looked confirmed.

And something turned up that nobody had asked about. In the three markets that said yes, **all** the large changes happened between 4 and 9 a.m. That gave birth to the option that was not on the table:

**D. Every 15 minutes between 4 and 9 a.m., and twice more in the day.** That is 20 runs in the window, plus 2: 22 a day, 110 reais, 3,300 a month. A quarter of the price of B, with nobody on call on Sundays.

### What was said in the room
Hermínio was not pleased: "I promised real time." Cícera did not argue about the word. "You promised that customers would not pay an old price. With D, that holds from four to nine, which is when the price moves. In the afternoon, the board shows the time of the last update. What I cannot deliver in June is B: it would cost 9,660 reais more a month, and somebody working on Sundays."

He asked who else knew about this. It was the right question. Inara, the manager, already had the answer: she had gone to see him the day before, alone, so that he would not hear in front of the others that the promise was going to change shape.

Lourival asked about his market. "We don't know," said Cícera. "It goes into D like the others, and we measure again in July." That was the hardest answer to give.

### What was left in writing
"We update the board every 15 minutes between 4 and 9 a.m., and at 2 p.m. and 6 p.m. **Comes with the choice:** after 9 a.m., the price may be up to five hours old. **At this moment:** the service charges at least 10 minutes per run, read on 6 May. **What comes back:** B, if more than one decision per afternoon depends on the price in at least ten markets; A, if the minimum time falls below 2 minutes. **Not verified:** the fifth market."

**Who gained.** Those who buy early, and the team, which did not gain an on-call rota. **Who lost.** Policarpo, who had option B half designed and wanted to build it. The restaurant that buys at 4 p.m. still sees the 2 p.m. price. And Hermínio, who went back to the members' meeting to explain the sentence.

**What nobody foresaw.** In the first week, the board changed while a person was in the queue. She chose at one price and paid another. The new rule came out in a day: the price that counts is the one shown when you take your number. The trade-off between a fresh price and an agreed price was in no column. Notice that it was the same kind of gap as the theatre's queue: the line that is not in the table.

**In one sentence:** the probe cost 20 hours, knocked out two options and invented the one that won.

# linhas
## Inside the sum
The lesson's sum multiplies each score by its weight and adds up. Everything good and everything dangerous about the method is there. This part proves four facts about that sum.

## Fact 1: a dominated option never wins
::: lema A dominated option loses with any weights
If $a$ dominates $b$ and all the weights are positive, then $V(a) > V(b)$.
:::

::: demonstracao
The difference is $V(a) - V(b) = \sum_i w_i (a_i - b_i)$. By dominance, no term is negative. At least one criterion has $a_i > b_i$ and, since $w_i > 0$, that term is positive. The sum is positive.
:::

The practical value lies in the order of the work. Look for dominated options **before** discussing weights. Each one that goes shortens the meeting without offending anyone's view of what matters most. And each one that a serious person was defending reveals a forgotten criterion.

## Fact 2: some good options are never chosen by any weight
The converse of the lemma would be comforting: if an option is not dominated, some set of weights would choose it. That is false. Imagine three designs with scores from 0 to 10 on speed and thrift:

| design | speed | thrift |
|---|---|---|
| fast | 9 | 1 |
| thrifty | 1 | 9 |
| balanced | 4 | 4 |

The balanced design is dominated by nobody: it beats the fast one on thrift and the thrifty one on speed.

::: teorema The middle option that the sum cannot see
With any weights $w_1, w_2 \ge 0$, not both zero, the balanced design never has the highest total.
:::

::: demonstracao
The totals are $9w_1 + w_2$, $w_1 + 9w_2$ and $4w_1 + 4w_2$. The mean of the first two is
$$ \frac{(9w_1 + w_2) + (w_1 + 9w_2)}{2} = 5w_1 + 5w_2 > 4w_1 + 4w_2 $$
The larger of two numbers is at least their mean. So one of the extremes always beats the balanced design.
:::

The fact is general and well known in optimisation. The weighted sum finds options only on the convex part of the frontier; those sitting in a dent stay invisible, and trying more weights does not help [@weck2010, slide 7]. In meeting language: **the sum has a taste for extremes**.

```svg alt="Plane with speed across and thrift up. The points fast, at 9 and 1, and thrifty, at 1 and 9, are joined by a dashed line. The point balanced, at 4 and 4, lies below the line" legenda="A weighted sum chooses by pushing a line up and to the right. The last point it touches wins. The balanced design sits behind the dashed line and is never the last."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><path d="M50 28V262H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 42L360 262" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><circle cx="81" cy="64" r="9" fill="#34d399"/><rect x="321" y="232" width="16" height="16" fill="#6aaeff"/><path d="M174 163l11 19h-22z" fill="#fb8b8b"/><path d="M186 164L199 158" stroke="#fb8b8b" stroke-width="2"/><text x="97" y="68" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">thrifty</text><text x="327" y="222" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">fast</text><text x="174" y="202" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">balanced</text><text x="235" y="134" font-size="15" text-anchor="start" fill="#facc15">balanced does not</text><text x="235" y="154" font-size="15" text-anchor="start" fill="#facc15">reach the line</text><text x="380" y="286" font-size="15" text-anchor="end" fill="#a9b7c6">speed →</text><text x="12" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">thrift ↑</text></svg>
```

This matters because the balanced design is often what people want. Someone who finds a score of 1 on any criterion unacceptable is not being incoherent. They are saying that the exchange rate is not constant: going from 1 to 2 is worth far more than going from 8 to 9. There are three remedies. Turn "at least 3 on everything" into a filter. Convert the scores into utility before adding, with a curve that gives more value to the first points. Or use a method that compares each option's worst criterion. The CBAM does the second: it asks people for a utility curve for each response, which may be straight, curved or stepped [@kazman2002, p. 24-25].

## Fact 3: a poor competitor can change the winner
The scores from 1 to 5 in this lesson were given by people. Many spreadsheets calculate them: the worst option gets 0, the best gets 1, and the rest fall in between, in proportion. It looks more objective. See what happens when a third proposal arrives, an expensive one that nobody intends to hire.

A costs 100 thousand pounds a year and takes 9 months. B costs 200 thousand and takes 6. Cost weighs 0.6, and time 0.4. In comes C, which costs 600 thousand and takes 8 months.

| Proposal | Cost, A and B only | Time, A and B only | Total | Cost, with C | Time, with C | Total with C |
|---|---|---|---|---|---|---|
| A | 1 | 0 | 0.6 | 1 | 0 | 0.6 |
| B | 0 | 1 | 0.4 | 0.8 | 1 | 0.88 |
| C |  |  |  | 0 | 0.33 | 0.13 |

The score that changes is B's cost. With two proposals, B is the worst and gets 0. With C, the range runs from 100 to 600, and B gets $(600 - 200) / 500 = 0.8$. The total becomes $0.6 \times 0.8 + 0.4 \times 1 = 0.88$.

With two proposals, A wins by 0.6 to 0.4. In comes C, which costs six times as much as A, and B moves ahead, by 0.88 to 0.6. Nothing about A or B has changed. C beats nobody.

The explanation lies in the exchange rate. Without C, the 0.6 weight on cost covered a range of 100 thousand. With C, the same 0.6 came to cover 500 thousand. Each thousand pounds lost four fifths of its value, and nobody decided that. It is the range mistake we saw in "Predict", made by a formula instead of a person.

The literature calls the phenomenon rank reversal, and it gave rise to one of the longest disputes in the field. James Dyer argued in 1990 that the rankings produced by the analytic hierarchy process, or AHP, were arbitrary, and traced the flaw to the idea that the weights at the top of the hierarchy can be set without looking at the levels below [@dyer1990]. The AHP, created by Thomas Saaty, derives weights from pairwise comparisons and is one of the most widely used methods in the world.

::: debate Is a change of order always a flaw?
David Zalkind separates two cases [@zalkind2008, p. 2-5]. In the first, the new option **brings information**. He recalls a story from Luce and Raiffa: in an unfamiliar restaurant, a customer orders salmon, to be on the safe side. The waiter comes back and says there are also snails and frogs' legs. The customer detests both and, even so, switches from salmon to steak. It makes sense: a restaurant that serves snails probably knows how to cook a steak. In the second case, the change is an **artefact of the calculation**, and then it is a flaw.

The sum above shows the second case. A real expensive proposal could produce the first, if it revealed, for example, that A had left maintenance out of its quote.
:::

The defence is to fix the scale before opening the proposals: "100 thousand is worth 5, 600 thousand is worth 1". Then one more competitor does not move the ruler.

## Fact 4: equal weights are better than they look, until the final
In 1979 Robyn Dawes brought together studies in which a sum with **equal** weights predicted outcomes better than experts judging case by case. In one of them, on how postgraduate students were later rated by their teachers, the plain sum of three indicators had a correlation of 0.48 with the outcome. The admissions committee's assessment had 0.19 [@dawes1979, p. 572]. The comparison with the committee used only 23 of the 111 students, which calls for caution.

His thesis is not that experts are useless. People are good at choosing *what* to look at and at coding it. They are poor at combining many pieces of information in their heads [@dawes1979, p. 573]. A good division of labour leaves the criteria and the scores to people, and the adding up to the calculation.

It is tempting to conclude that discussing weights in architecture is a waste of time. Two reasons stand in the way. The first is that Dawes had an outcome to check against, the later rating. In architecture we almost never know what would have happened with the rejected option. The second lies in a caveat in the paper itself: insensitivity to weights seems to hold as long as the measures are not negatively correlated with one another [@dawes1979, p. 577].

And that is exactly the situation of the finalists in a decision. Write down every option with two scores from 1 to 5 and a sum of up to 7, to imitate a limited budget. Then cross out the dominated ones.

| Group | How many | Which | Correlation between the scores |
|---|---|---|---|
| all | 19 | from (1, 1) to (5, 2) | -0.38 |
| finalists | 4 | (2, 5), (3, 4), (4, 3) and (5, 2) | -1.00 |

Check the finalists by hand: in every one, the sum is 7. Going up a point on one score means going down a point on the other.

Among all the options, the correlation is already negative, because of the limit. Among those that remain after the discarding, it is the worst possible: each point gained on one criterion costs a point on the other. **The better you are at removing poor options, the more the weights decide on their own.** This conclusion is the lesson's, not Dawes's. It joins his caveat to the definition of dominance.

A rule for use follows. With many options, at the start, equal weights already separate the serious candidates, and arguing over decimals is waste. With two or three finalists, the weight is the decision, and it should be taken by whoever answers for it.

# quebre
The short part showed an inverted scale. That mistake is in the spreadsheet, and a careful review finds it. The ones in this part do not show in the spreadsheet.

## Weights announced and not used: the tanker aircraft
In 2008 the United States Air Force chose Northrop Grumman's proposal for its new refuelling aircraft. Boeing protested. The oversight body of the US Congress, the GAO, examined the record of the decision and upheld Boeing on some points, although it rejected many others [@gao2008].

The first point upheld is of interest to this lesson. The call for proposals said that certain requirements mattered more than others, in descending order. The evaluation report repeated that order at the start. Then, when comparing the proposals, it listed each company's advantages without saying which level of importance they belonged to. Boeing's advantages were mostly in the more important requirements; its competitor's, in the less important ones. The GAO wrote that it found nothing in the documents of the time showing meaningful consideration of those weights. It recommended reopening the competition [@gao2008].

Notice what the decision does **not** say. It does not claim that the chosen aircraft was worse. It claims that the path between criteria and choice was not on paper. A decision that may have been right fell because nobody could reconstruct it.

::: exemplo The same flaw in an architecture committee
The presentation opens with "our principles: security, then cost, then deadline". Eight pages follow with the advantages of the preferred option, nearly all of them about the deadline. Nobody lied. Listeners leave with the impression that the principles were applied. The test is to ask for the name of the criterion and its weight beside each advantage.
:::

## The option nobody asked about: the TSB migration
In April 2018 the British bank TSB moved its customers, about five million of them, to a new platform, almost all in a single weekend. Many were left unable to use their accounts properly. The bank's board commissioned an investigation from the law firm Slaughter and May. The report, dated October 2019, has a whole chapter on the choice between migrating all at once and migrating in phases [@slaughter2019, p. 60-68].

The chapter starts from a table of trade-offs. Migrating all at once avoids keeping two platforms, costs less and finishes sooner. In exchange, the full volume arrives on day one, and a defect that escaped the tests hits everybody. Migrating in phases reverses each item [@slaughter2019, p. 62]. There were also four ways of dividing the work: by product, by functionality, by customer group and between new and existing customers [@slaughter2019, p. 61]. **There were not two options. There were combinations of four.**

What was done with those trade-offs is the instructive part.

- Migrating all at once was already the parent group's assumption before it bought the bank [@slaughter2019, p. 61].
- In October 2015 an independent member of the board asked whether it had been decided. The minutes record that risk trade-offs would have to be built into the discussion. The report did not find that discussion [@slaughter2019, p. 62-63].
- A paper from December 2015 examined dividing by product. It does not appear to have reached the board [@slaughter2019, p. 63].
- Interviewees said that the platform's former owner, Lloyds, would not accept a phased migration. TSB eventually acknowledged that there had never been a formal conversation with Lloyds about it. Lloyds stated that it would have supported one [@slaughter2019, p. 66].

The last item is worth a whole course. The phased option was removed by a filter nobody tested. "The supplier won't allow it", "security won't approve it" and "the regulator won't accept it" are real filters when there is an answer in writing. Without one, they are guesses with the power of veto.

Three cautions about the case. The report does not say that migrating all at once was the wrong path: it could have worked with the right precautions [@slaughter2019, p. 5]. Nor can we know what terms Lloyds would have set [@slaughter2019, p. 66]. And the bank disputed the importance given to the subject [@slaughter2019, p. 67]. What has no defence is the missing comparison. The lesson [aula:adr] returns to the same case from the side of the record, and [aula:bigbang] deals with the migration itself.

## The weight hidden in the structure
Weber's finding on detailed criteria came from the laboratory. Marttunen, Belton and Lienert looked for the effect in 61 real cases on the environment and energy. In 71% of the 103 sets of weights examined, the criteria in the **less** detailed branch had a higher average weight than those in the more detailed branch [@marttunen2018, p. 22].

It seems to contradict the laboratory, and the difference is instructive. In these cases the weight is usually given to the branch first and then shared out. A branch with eight items divides its share by eight. When the weight is given item by item, the detailed branch adds up to more. **In both procedures the shape of the list is deciding, and in opposite directions.** There is no neutral structure.

```svg alt="Two bars. In the first, two criteria with equal weights, cost at 50 per cent and risk at 50 per cent. In the second, risk was split into three rows of 25 per cent each, and cost fell to 25 per cent" legenda="The same team, with equal weights for each row. Splitting risk into three rows took it from 50% to 75% of the total, and nobody changed their mind."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Before: two rows</text><rect x="16" y="42" width="184" height="48" fill="#6aaeff"/><rect x="200" y="42" width="184" height="48" fill="#fb8b8b"/><text x="108" y="72" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">cost 50%</text><text x="292" y="72" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">risk 50%</text><text x="16" y="136" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">After: risk in three rows</text><rect x="16" y="148" width="90" height="48" fill="#6aaeff"/><rect x="108" y="148" width="90" height="48" fill="#fb8b8b"/><text x="153" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><rect x="200" y="148" width="90" height="48" fill="#fb8b8b"/><text x="245" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><rect x="292" y="148" width="90" height="48" fill="#fb8b8b"/><text x="337" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><text x="61" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><text x="61" y="216" font-size="15" text-anchor="middle" fill="#6aaeff">cost</text><text x="153" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b">break-in</text><text x="245" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b">outage</text><text x="337" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b">data loss</text><text x="246" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">risk now adds up to 75%</text></svg>
```

The test takes a minute. Add up the weights by subject and read them aloud: "security has 40%, buyers have 5%. Is that what we mean to say?". The authors recall a limit that applies to this whole field: when two weighting methods disagree, there is no way of knowing which one reflects people's true opinion [@marttunen2018, p. 10].

## What real evaluations find most is absence
Len Bass and colleagues at the Software Engineering Institute studied the final reports of 18 evaluations carried out with the ATAM between 2000 and 2005. They yielded 99 risk themes. Risks of **omission**, decisions nobody took and investigations nobody carried out, were twice as many as those arising from a choice that was made [@bass2006, p. 1-2]. The group also looked for a link between declaring performance as a goal and having performance risks. The correlation was 0.19 [@bass2006, p. 17]. The report reads that as no relationship; with 18 cases, it is more prudent to say that we cannot tell.

These systems are not a sample of the industry. Twelve belonged to the United States Department of Defense, and only something large or complex enough to pay for it goes through this kind of evaluation [@bass2006, p. 1 and 13]. With that caveat, the finding matches the case of the queue: **the greatest danger of a table is the row that is not in it**. After filling everything in, set aside ten minutes for a single question: which bad situation appears in no criterion at all?

## The order of the agenda chooses the winner
Without a table, many committees compare in pairs: "A or B? Now the winner against C." It sounds fair. Take three people and three options:

| person | first | second | third |
|---|---|---|---|
| Yara, from operations | A | B | C |
| Davi, from product | B | C | A |
| Lin, from security | C | A | B |

By majority, A beats B, with Yara's and Lin's votes. B beats C, with Yara's and Davi's. And C beats A, with Davi's and Lin's. The group prefers A to B, B to C and C to A. Each person is coherent, and the majority goes round in a circle. This has been known since the Marquis de Condorcet, in the eighteenth century, and bears his name [@pacuit2019].

Now look at the power of whoever sets the agenda. If the meeting starts with A against B, A goes through and loses to C: C wins. If it starts with B against C, A wins. If it starts with C against A, B wins. **The same three people, the same votes, three results.** The person in the chair may not even notice that they decided.

A table with criteria does not remove every problem of aggregation, but it removes this one: it compares all the options at once and asks for intensity as well as order. If your committee votes in pairs, record the order of the votes next to the result and ask what would have happened in the reverse order.

## The table made after the choice
Ivanildo Calado Júnior's dissertation, at the Federal University of Pernambuco, followed the choice of a data analysis tool at a health insurer. The company had already bought a tool without a careful process and was struggling to roll it out. Once the method was applied, with six criteria and weights from the SMARTS technique, another tool won. By the end of the work, the insurer was using the new one and still trying to finish rolling out the old [@calado2010, p. 52].

The case is told as a success for the method, and in part it is. It also shows what the table cannot do: it cannot undo a signed contract. It is a single case, with one decision-maker, and the variation tested in the weights was five points on each rating [@calado2010, p. 53]. A choice that survives such a light shake has not been tested yet.

Italo Belo, at the same university, ran a larger simulation, with suppliers and software. One of his results deserves framing: two suppliers tied at the top and, when the weights of three criteria moved by three points, now one, now the other went ahead [@belo2008, p. 60-61]. The right conclusion from such a tie is that **the table has finished its work**. Breaking the tie calls for new information.

And there is circular validation. In the NASA case, the report welcomes the fact that the first ranking confirmed the group's intuition about the best strategies [@kazman2002, p. 15]. The scores, the votes and the intuition came from the same people. Agreement between them shows coherence, not correctness. The next round, with risks, brought down the very one they preferred.

Three signs of a decorative table:

- the winning option already had a name, a budget or a supplier before the criteria existed;
- the rejected ones are so weak that nobody in the room would defend them;
- the weights were adjusted after the first total, and the adjustment was not recorded.

## The criterion that was born with a winner
The three signs above show up after the sum. There is a flaw that enters earlier, through the list of criteria, and survives any check of the arithmetic. The story is a composite and fictional, with invented numbers.

A chain of six guest houses is choosing a booking system. Scores run from 1 to 5, and the highest total wins.

| Criterion | Weight | Baliza | Correnteza | Dunas |
|---|---|---|---|---|
| Time until sales open | 3 | 3 | 4 | 2 |
| Cost over five years | 4 | 2 | 4 | 5 |
| Talks to reception and housekeeping | 3 | 3 | 4 | 2 |
| The team's experience with the supplier | 4 | 5 | 1 | 2 |
| **Total** | | **46** | **44** | **40** |

Remove one row at a time and add up again. Without time, without cost or without housekeeping, Baliza stays ahead. Without the last row, it falls from first to **last**: 26, against 40 and 32. The whole result lives in a single criterion.

That does not prove the criterion is bad. It proves the meeting should be about it.

### Who is "the team"?
Evandro runs the reception of one of the guest houses and was invited to give scores. He asks: "the team is nine people. How many have used Baliza?". One. Lídia, who coordinates the systems and wrote the list, worked with it for five years in her previous job.

The room goes quiet, and each person is looking after something worth looking after. **Lídia** will be the one called at eleven at night when bookings fail, and wants a system she knows how to mend. **Evandro** spent last summer apologising to guests for rooms sold twice. **Guiomar**, who runs the meeting, promised a choice by Friday. Nobody hid anything. Lídia wrote "the team's" because, to her, knowing the system is what protects the team.

The mistake is old and has been studied. Eric Uhlmann and Geoffrey Cohen showed that people shift the criterion of merit to suit the applicant they prefer, and that those who called themselves most objective favoured the most [@uhlmann2005, p. 476]. Declaring the criteria before meeting the applicants made the difference disappear, in an experiment with 117 visitors to a beach and a town fair [@uhlmann2005, p. 478]. Those were job applications, with invented cases, and [aula:competencias] tells the rest. The link with systems is this lesson's.

Notice the limit of the remedy. Lídia did **write** the criteria before the scores, as the advice says. It did not help, because she already knew one of the options. "Before" means before anyone knows who gains from the row.

### The criterion has a reason: put the reason in the table
Guiomar sees three ways forward.

**Delete the row.** Correnteza wins today. But Lídia is right about something: an unfamiliar system costs weeks of stumbling, and that loss would vanish from the sheet.

**Leave it as it is and record the reservation.** Friday is saved. Evandro leaves thinking he was invited as decoration.

**Replace the row with the effect it stood for.** Instead of "experience", the question becomes: "in how many weeks can reception work without help?". It can be tested, with three people from two guest houses. The test takes two weeks, and the promise of Friday falls.

She chooses the third. Baliza: 2 weeks. Correnteza and Dunas: 6 each. They become scores of 5, 3 and 3, with the same weight of 4. The totals are now 46, **52** and 44. Experience still counts and no longer decides alone.

There is a second agreement, made with Lídia present and accepted by her: whoever has worked with one of the options writes that on the sheet and gives no score in the row where that history weighs. In the others, her opinion is the best in the room. The cost lands on her. She will have to learn a new system in front of people who saw her as the expert, and for some months she will know less than she did. Guiomar schedules Lídia's training **before** reception's, and says why.

::: limite A single winner is not proof of bad faith
In public procurement, Mihály Fazekas and Gábor Kocsis used similar signs, such as a tender with one bid only in a competitive market, to estimate the risk of corruption across 2.8 million contracts in 28 European countries [@fazekas2017]. We read the abstract. These are indicators of **risk**, which gain meaning in large numbers. A single case calls for a question, not an accusation. If there is a gift, a relative or a commission involved, the matter belongs to another lesson: [aula:conflitointeresse].
:::

::: exercicio Take the row apart without taking the person apart
A school is comparing three teaching platforms. The colleague who wrote the list included, with weight 5, the criterion "compatible with the material we already have". Only the platform he has used for years opens those files. Write what you would say in the meeting, in up to five sentences, and the new row of the table.
:::
::: solucao
One version: "This criterion decides the choice alone: without it, first place changes. I think it protects something real, the work of redoing lessons. How many files have we used this year, and how many hours does it take to convert one? With that, we can put the hours in the table, for all three. You know those files better than I do: will you help me draw twenty at random?". New row: "hours to have this year's material ready, measured on 20 files drawn at random".

**Marking, from 0 to 5.** Shows that the criterion decides alone, by the sum or by the test of removing the row (1). Names the legitimate reason (1). Replaces the criterion with an effect that can be measured in all three options (2). Hints at no motive (1). An answer that only asks to delete the row gets 2.
:::

**One step up.** A principal removes each criterion, one at a time, before taking the table to anyone. The director of the chain has to look a little further back. In the first meeting she said: "Lídia already knows Baliza, so this will be quick". It was praise. It was also the first score in the table, and it came from the person who signs the purchase.

## A method gives understanding, not agreement
Dan Tofan and colleagues ran an experiment with 113 students from three universities, in the Netherlands, Austria and South Africa. Groups of three were given roles with opposing priorities and had to choose between four ways forward for a system. Half used a process with individual criteria, priorities and scores, followed by a conversation about the differences. The other half talked as they wished [@tofan2016, p. 38-39].

Every group, on both sides, reached agreement [@tofan2016, p. 41]. The process did not change that. It changed how well each person **knew what mattered to the others**: the sum of the errors in guessing other people's priorities fell from 130 to 95, at the median [@tofan2016, p. 43]. The process also took more effort, and those who talked freely left more satisfied [@tofan2016, p. 43].

The lesson is uncomfortable for anyone who measures a meeting by its mood. A group with no method agrees, leaves happy and does not notice that it agreed for incompatible reasons. The disagreement surfaces at the first incident. Tofan's procedure uses the difference between scores as the agenda: if two people differ by more than two points, they talk about that score [@tofan2016, p. 35]. That is why voting separately, before the conversation, is worth more than the immediate consensus the NASA team preferred.

## Trade-offs that do not belong in a spreadsheet
Wendy Espeland and Mitchell Stevens studied what happens when different things start to be compared by a common measure. They treat that conversion as a way of exercising power, and the act of declaring something incomparable as a position with stakes of its own [@espeland1998]. Whoever chooses the currency chooses what becomes painless to sacrifice.

Philip Tetlock and colleagues showed, in experiments, that people respond with moral outrage when a value they hold sacred is given a price [@tetlock2000]. It is tempting to read that as irrational. In a project, though, outrage may be the only warning that a trade-off was made **in someone else's name**.

Look at the theatre again. Suppose the hired service does not work with a screen reader. Someone proposes the criterion "accessibility", weight 1, score 2. The sum works out. Except that the person who loses is not the one who gains: the theatre saves months, and people who cannot see can no longer buy on their own. Adding the two as if they were one person's gain and loss erases the distribution. Two questions put that right:

1. Who pays for the winner's weak point? If it is not whoever decides, has that person been heard?
2. Is the criterion a preference or a right? A right goes to the filter.

## When the cheap probe misleads
The idea has support, and the support has limits. Jakob Bardram, Henrik Christensen and Klaus Hansen used the name architectural prototype for an executable program made to learn how a design balances each party's concerns, and illustrated it with three cases of building systems [@bardram2004]. We read the abstract: they are the authors' own cases, with no comparison with people who made no prototype.

Does probing more than one option at a time help? Steven Dow and colleagues tested it. Thirty-three people created advertisements. All made the same number of drafts, with the same amount of critique. Some received the critique one draft at a time; others, on three together. The second group's advertisements earned more clicks and better ratings, and the drafts were more different from one another [@dow2009, p. 3 to 6]. In the first group, 8 of 17 people spoke of the critique as something negative; in the second, nobody did [@dow2009, p. 6]. Whoever shows a single option hears critique as an attack.

But the same report brings a second experiment, with 35 people and a package to protect an egg from a fall. There was no difference there: 5.4 against 5.5 feet of height [@dow2009, p. 7]. These are tasks of an hour or two, far from a system. Take the hypothesis, and not the certainty.

Four mistakes appear in practice:

- **The probe that tests five things** and returns "error". Nobody knows which of the five failed. One question per probe.
- **"The road is open" read as "the key fits".** Reaching the neighbour's system does not prove that it accepts the request. That is why the sheet says what it does not prove.
- **The probe that becomes the product.** The draft works, someone puts it live, and the choice has been made without anyone choosing. Set the date on which it will be deleted.
- **The probe used to avoid deciding.** If none of the three answers would change the choice, it is a postponement with a spreadsheet. The order of the tests inside a plan is in [aula:partesplano].

And do not probe another team's system without agreeing it first. The cost that looks like zero to you may be somebody's night.

## The trade-off that ages
A right choice can stop being right. Ruoyu Su, Xiaozhou Li and Davide Taibi gathered public cases of companies that split a system into microservices and later put everything back together. They found four. The reasons reported were cost, complexity, performance, scale and organisation [@su2023, p. 2-3].

The small number calls for prudence. The search depended on accounts in blogs, and those who turn back may not say so. Nor should we conclude that the first decision was wrong, because volume and team changed along the way. What the review shows is that scores have a date. The lesson [aula:adrvivo] deals with the trigger that calls for a review, and [aula:reversivel] with how much care each decision deserves.

## What medicine has measured and we have not
Another field has asked the same question with far more data: does showing options, gains and losses side by side improve the choice? In health this is called a decision aid. It is usually a leaflet or a page that makes the decision explicit, shows the benefits and harms of each path and helps people think about what they value.

In 2024 Dawn Stacey and colleagues updated the Cochrane review on the subject, with 209 randomised trials and 107,698 participants [@stacey2024]. Three results matter here:

| outcome | effect compared with usual care | certainty |
|---|---|---|
| knowledge of the options | 11.9 points more out of 100 (from 10.6 to 13.2) | high |
| choice consistent with one's own values | 1.75 times more frequent (from 1.44 to 2.13) | moderate |
| indecision about one's own values | 7.9 points less out of 100 (from 6.0 to 9.7) | high |

This is the best evidence we found in favour of putting the trade-off on paper. Notice what was measured. The question was not whether people chose "the right thing", but whether they chose **in line with what they value, knowing what was at stake**. It is a definition of a good decision that does not depend on the outcome, and it suits architecture.

Carrying it over has serious limits. In health, the person who chooses is the one who lives with the consequence. In a system, almost never. There, the options had been studied in trials. Here, the scores are estimates. The cautious reading is this: making the trade-off explicit helps informed people to be consistent. Nothing guarantees that the gain carries over to a group decision made on behalf of others.

::: limite What the evidence does not show
In this search we did not find a study that follows software teams with and without a decision matrix and measures, years later, which group decided better. What exists is a change of reasoning in short sessions [@borowa2025], mutual understanding in groups of students [@tofan2016] and simulations. In one of them, Daniel Frey and colleagues modelled the choice of concepts in engineering and saw that adding weighted scores and comparing only with "better, same, worse" give very similar results when the uncertainty is the same [@frey2008, p. 24]. The model runs on a computer, and the authors themselves ask for more validation [@frey2008, p. 25].

The honest recommendation is to use the table to think and to explain. Promising that it improves the outcome goes beyond what is known.
:::

# agora
## A script for your next decision
Each step comes with its reason, so that you know what you lose by skipping it.

1. **Write the question and who lives with the answer.** List the people who pay for each option's weak point. Those who are not in the room need to be heard before the weights are set.
2. **Separate the filters.** Law, contract, people's safety, accessibility. What cannot be compensated does not enter the sum [@smith2006, p. 27].
3. **Gather real options.** Include "do nothing for now" and try a hybrid. In a gyroscope design case examined by Frey and colleagues, the chosen design was not among the initial fifteen: it came from mending the weak point of one of them between two rounds of comparison [@frey2008, p. 5].
4. **Set three to seven criteria, each with its range.** "Cost over five years, from 100 to 600 thousand", and not "cost".
5. **Ask for the weights separately and by swing.** "How much is it worth to go from 600 to 100, if going from nine months to six is worth 100?" Add up by subject before accepting them.
6. **Score separately, with the evidence alongside.** In a study with nine microservices practitioners, when people were asked for the measure of an attribute they often answered with a technique for improving it, and had to be asked again [@vale2022, p. 6]. "We use a cache" is not a score. "95% of screens within 2 seconds, measured in May" is.
7. **Talk only about the large differences.** Two points or more between two people is already an agenda item [@tofan2016, p. 35].
8. **Remove the dominated options and work out the tipping points.** A dominated option defended by a serious person sends you back to step 4.
9. **Write the price sentence.** "We choose X. We lose Y. The one who feels it is Z. We would change if W."
10. **Record it.** The next lesson, [aula:adr], is about that document.

When **not** to use it: if the decision can be undone in a day, decide and watch. If one filter left a single option standing, there is nothing to weigh. If the choice has already been made, write that down, because a table drawn up afterwards deceives whoever comes later.

## The theatre's completed sheet
| field | content |
|---|---|
| question | how to guarantee that a seat is sold only once, with opening night in four months |
| filters | concession tickets, buying with a screen reader, tax receipt |
| criteria and ranges | double sales per season, from 0 to 4; weeks until opening, from 2 to 14; cost over three years |
| weights, given separately | management 5, 3, 2; box office 5, 2, 3; both points of view stay on record |
| dominated | the queue, on all three criteria; the peak has not been measured; the house has 300 seats |
| choice | reserve in our own database |
| price | about ten weeks more than the hired service; the one who feels it is the box office, which goes on selling only at the counter |
| tipping point | deadline with a weight above 6.5, or a service with a much lower cost |

The numbers are invented. The format is yours to copy.

## The sheet of the choice, filled in and blank
The theatre's sheet, above, shows criteria and weights. This one completes the other: it fits on one page, serves the conversation with whoever pays, and gives each option the same space.

| field | option chosen: D, morning window | option rejected: B, always on |
|---|---|---|
| better | price up to 15 minutes old, from 4 to 9 a.m. | price seconds old, all day |
| worse | in the afternoon, up to five hours of delay | R\$ 12,960 a month and on call on Sundays |
| who feels it | a restaurant that buys in the afternoon | the network's cash; two people in the team |
| comes with the choice | the afternoon delay | being on call |
| today only, read on 6 May | minimum of 10 minutes per run | nobody in the team knows the tool |
| door | open | ajar: ten markets with an afternoon decision |
| who checked the text | Inara | Policarpo, who preferred it |

To copy:

| field | option chosen | rejected option 1 | rejected option 2 |
|---|---|---|---|
| better (with unit) | | | |
| worse (with unit) | | | |
| who feels it | | | |
| comes with the choice | | | |
| today only, read on __/__ | | | |
| door: open, ajar (which fact?) or closed (why?) | | | |
| who checked the text | | | |

And the probe sheet, which goes with it when there is an expensive doubt:

1. The question, only one: ____
2. If it gives **yes**, we do ____. If it gives **no**, we do ____.
3. It is **"could not decide"** when ____. Then ____.
4. What it does not prove: ____
5. It costs ____ hours; the choice costs ____ hours. It ends on __/__. The draft is deleted on __/__.

## One choice, three jobs
The same fish sheet, seen from three chairs. What spoils the decision most is one person doing, with good intentions, the part that belongs to another.

| job | does | does not do for the other |
|---|---|---|
| **principal**, Cícera | finds the variable that rules the bill; designs the probe; writes what each option makes worse; recommends one | does not promise a date or assign people: that belongs to management |
| **manager**, Inara | finds the 20 hours for the probe; protects the team from being on call; warns the director before the meeting | does not redo the technical calculation to fit the date, or hide that it changed |
| **director**, Hermínio | says what a fresh afternoon price is worth; accepts the price in writing; corrects the promise he made | does not choose the tool, or ask for a table that confirms the promise |

Each of the three has a temptation of their own. The principal likes to answer "what it is worth" on the director's behalf, because she has a number in her hand. The manager likes to take the price that will hurt off the sheet. The director likes to ask "which is the best?", and his question is another: **"what am I agreeing to lose?"**.

## Working with AI: it widens the list, and the person sets the price
An assistant is good at the start of the sheet and dangerous at the end. A small study shows both sides. Rafael Capilla and colleagues gave an assistant the work of seven groups of students who had applied ATAM. It pointed out more trade-offs between attributes than the seven groups did [@capilla2025, p. 5 and 6]. But some of the extra trade-offs involved cost and usability, which the students had been told to ignore for lack of data, and the severity of the extra risks was not assessed [@capilla2025, p. 7]. More items is not better analysis. These are students, one case and one assistant.

In the author's practice, the split looks like this:

- **The machine prepares.** It drafts the column of what gets worse for each option. It searches the documentation for the minimum charge, the limit, the exception. It redoes the sum with half the weight and with double. It criticises the preferred option.
- **The machine designs blind.** A second assistant receives the problem, the constraints and the facts, **without seeing the proposal**. Where the two coincide, carry on. Where they really diverge, there is a question nobody asked. Naming the preferred option in the brief ruins everything: the second opinion becomes an echo.
- **The person decides.** How much of this pays for how much of that. Who feels it. Which door stays ajar. And signs with their own name.

```svg alt="The same problem follows two paths separated by a wall: the team's proposal and the proposal made blind by an assistant. Both reach a table, where a person compares and signs" legenda="The wall in the middle is the method. Without it, the second design copies the first. The dots move in parallel and meet only at the table."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><rect x="110" y="12" width="180" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(120 20) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="160" y="40" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">the problem</text><path d="M110 34H96V80" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M290 34H304V80" fill="none" stroke="#c084fc" stroke-width="2"/><path d="M96 86l-6 -9.600000000000001h12z" fill="#6aaeff"/><path d="M304 86l-6 -9.600000000000001h12z" fill="#c084fc"/><rect x="16" y="88" width="160" height="70" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 96) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="62" y="115" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">the team</text><text x="26" y="145" font-size="15" text-anchor="start" fill="#e6edf3">makes its proposal</text><rect x="224" y="88" width="160" height="70" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(234 96) scale(1.2)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="270" y="115" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">blind</text><text x="234" y="145" font-size="15" text-anchor="start" fill="#e6edf3">never sees it</text><rect x="194" y="70" width="12" height="14" fill="#475569"/><rect x="194" y="88" width="12" height="14" fill="#475569"/><rect x="194" y="106" width="12" height="14" fill="#475569"/><rect x="194" y="124" width="12" height="14" fill="#475569"/><rect x="194" y="142" width="12" height="14" fill="#475569"/><rect x="194" y="160" width="12" height="14" fill="#475569"/><path d="M96 158V204H128" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M304 158V204H272" fill="none" stroke="#c084fc" stroke-width="2"/><path d="M134 204l-9.600000000000001 -6v12z" fill="#6aaeff"/><path d="M266 204l9.600000000000001 -6v12z" fill="#c084fc"/><rect x="136" y="184" width="128" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(146 192) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="182" y="211" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">compare</text><path d="M200 228V250" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M200 256l-6 -9.600000000000001h12z" fill="#a9b7c6"/><rect x="86" y="258" width="228" height="44" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(96 266) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="132" y="285" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">a person signs</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M96 158V204H132"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M304 158V204H268"/></circle></svg>
```

**How to check it.** Each number carries the page it came from and the day it was read, opened by a person. The 10-minute minimum in the case is exactly the kind of line a model forgets to mention or invents with confidence. The sum is redone in a spreadsheet. And agreement between two assistants is not proof: similar models can be wrong together.

**When not to use it.** When the trade-off is between people, such as who loses their Sunday. There the machine helps with the list, and the conversation is yours.

## The following week, in minutes
Choose a decision that is already on your desk. The total is about four hours, and the times are the lesson's estimate.

| day | what to do | minutes |
|---|---|---|
| Monday | write the question and three options, with what each makes worse and who feels it | 40 |
| Monday | find the variable that rules the bill and open the price page | 30 |
| Tuesday | ask whoever prefers the other option to check its text | 20 |
| Tuesday | a blind second opinion, from a colleague or an assistant | 40 |
| Wednesday | write the probe sheet, with the three answers | 25 |
| Thursday | speak alone with whoever is going to lose something | 30 |
| Friday | decide, or set the day of the probe; put the doors on the rejected options | 45 |

If you have only half an hour, do the first line. It is the one that most changes the conversation.

**A practice session for the month.** One hour, two groups, one invented case. Forty minutes to decide, twenty to compare. Nobody gives marks, and whoever has been there longest speaks last. Deciding is a skill that people practise almost only at real risk. Here the new person disagrees free of charge. Do not use a real problem in disguise: everyone notices, and the practice turns into a meeting.

::: exercicio Find the variable and write the probe
A publisher pays per notice sent: 2 reais per **batch**, with up to a thousand messages in each. Today it gathers everything and sends one batch a day. The director wants to notify each reader at once, and there are 300 notices a day, one batch for each. A fixed plan costs 240 reais a day. (1) Which variable rules the bill? (2) From how many batches a day does the fixed plan pay off? (3) Write a probe with the three answers.
:::
::: solucao
(1) The number of batches, and not of messages. Three hundred notices in one batch cost 2 reais; one by one, 600.

(2) $240/2 = 120$. From 121 batches a day, the fixed plan is cheaper. With 300, it saves 360 reais a day. But every fifteen minutes would mean 96 batches and 192 reais, below the plan. The comparison of two options was hiding a third.

(3) An example: "For five days, 200 readers drawn at random receive the notice at once and another 200 at the end of the day. **Yes** if the first group opens at least 10 percentage points more. **No** if the difference stays below 3. **Could not decide** between 3 and 10, or if sending fails on more than one day. It does not prove that they would read the book."

**Marking, from 0 to 5.** Names the variable (1). Finds the crossing point (1). Proposes the option in the middle (1). The probe has one question and limits written beforehand (1). It includes the third answer and what it does not prove (1).
:::

**One step up.** A director reads the fish sheet and asks where the words "real time" came from. They came from her, or from someone in her position, on a stage. The promise made before the comparison is the first option eliminated, and nobody sees it in the table.

## Exercises
::: exercicio Basic: find the dominated option and the tipping point
A library compares three catalogue systems. Weights: search 4, deadline 2, cost 3. Scores, in that order: A = (4, 3, 4), B = (5, 2, 2), C = (3, 3, 4). Which one is dominated? Which one wins? At what weight on search does the result flip?
:::
::: solucao
C is dominated by A: it loses on search and ties on the rest. The totals are A = 16 + 6 + 12 = 34, B = 20 + 4 + 6 = 30 and C = 12 + 6 + 12 = 30. A wins.

Between A and B, the lead is 4 and the difference on search is −1. The tie is at 4 − 4/(−1) = 8. Checking with weight 8: A = 32 + 6 + 12 = 50 and B = 40 + 4 + 6 = 50. Only above 8, twice the current weight, would B move ahead.

A common mistake is to say that B and C tie and are therefore worth the same. C will never beat A, with any weight. B can.
:::

::: exercicio Intermediate: redo the weight when the range changes
Two proposals cost 100 and 110 thousand and will be ready in 12 and 2 months. Asked by swing, the management says: going from 12 to 2 months is worth 100; going from 110 to 100 thousand is worth 20. A third proposal arrives, at 300 thousand and 6 months. Assuming that each thousand pounds is always worth the same, what are the new weights?
:::
::: solucao
Before, the weights are 100/120 = 0.83 for time and 20/120 = 0.17 for cost. The management said that 10 thousand pounds are worth 20, that is, 2 per thousand. The new range goes from 100 to 300 thousand, 200 thousand, and covering it is worth 400. Time still goes from 2 to 12 months and is worth 100. The new weights are 400/500 = 0.80 for cost and 100/500 = 0.20 for time.

Cost went from 17% to 80% without the management changing its mind. Anyone who kept 0.17 would be changing its mind for it, without saying so.

The assumption of a constant value per thousand pounds is a strong one. A budget with a ceiling of 250 thousand breaks it: above the ceiling, the proposal does not lose points, it leaves.
:::

::: exercicio Intermediate: the average that represents nobody
Two directors assess three designs on speed and thrift: A = (9, 1), B = (1, 9), C = (6, 6). The first cares only about speed, with weights (1, 0). The second cares only about thrift, with weights (0, 1). Whom does each choose? Who wins with the average of the weights? Is that good?
:::
::: solucao
The first chooses A, with 9 against 6. The second chooses B. With weights (0.5, 0.5), A and B have 5 and C has 6: C wins, and it is nobody's first place.

It may be excellent. C is second place for both, and an agreement around a shared second place is what a great deal of negotiation looks for. It may be bad. If the first director answers for an emergency service where speed below 8 puts people in danger, the average erased a filter.

A complete answer says that the sum cannot tell the two cases apart, and that **the average of the weights must be shown together with each person's weights**. That is the information Tofan's groups gained from the method.
:::

::: exercicio Advanced: the weight in a public tender
Brazil's Law 14.133, of 2021, allows proposals to be judged on technique and price, with weighting according to objective factors set in the call and at most 70% for the technical part [@lei14133, art. 36, § 2º]. A fictional call gives technique a score from 0 to 100 and price the score 100 × lowest price ÷ the proposal's price. The company Ipê has technique 90 and a price of 1.3 million. The company Aroeira has technique 70 and a price of 1 million. Who wins with 70/30? And with 50/50? Where is the tipping point? Who decides, in practice, by choosing the proportion?
:::
::: solucao
Price scores: Ipê = 100/1.3 = 76.92; Aroeira = 100.

With 70/30: Ipê = 63 + 23.08 = 86.08; Aroeira = 49 + 30 = 79. Ipê wins. With 50/50: Ipê = 45 + 38.46 = 83.46; Aroeira = 35 + 50 = 85. Aroeira wins.

The tipping point, for the technical share $t$, is at $90t + 76.92(1-t) = 70t + 100(1-t)$, or $20t = 23.08(1-t)$, which gives $t \approx 0.536$.

Whoever fixes the proportion decides between the two companies before they show up. That is why the law requires a justification of the criteria for scoring and judging as early as the preparatory phase [@lei14133, art. 18, IX], and why the preliminary technical study must contain an analysis of the possible alternatives [@lei14133, art. 18, § 1º, V]. A monograph from the Federal University of Minas Gerais on decisions of the Federal Court of Accounts shows the other half: for that court, a call that lacks the parameter turning quality into a score leaves the judgement subjective and opens the door to favouritism [@franzero2025, p. 43]. A declared weight solves nothing if the score is free.

The price formula is a choice too. With it, the score of the dearer proposal depends on the lowest price submitted, and a third, very cheap proposal can change the order. It is fact 3 from the part "Line by line". This is an exercise, not legal advice: a real call needs the authority's own legal team.
:::

::: exercicio Qualifying exam: vaccination records when the internet goes down
**The case, fictional.** A municipal network has 40 health posts and wants to replace its vaccination records. Each post opens 8 hours a day, 22 days a month, and gives 12 doses an hour on average.

| | A: central system, online only | B: local copy, synchronises later | C: product under contract |
|---|---|---|---|
| without internet | stops | works | works for up to 4 hours |
| two records of the same dose | does not happen | happens; needs a rule | supplier says it is solved, with no documentation |
| ready in | 3 months | 9 months | 4 months |
| cost over 5 years | 1.2 million | 2.0 million | 2.6 million, exit cost not stated |

**Data that do not match.** The telecoms operator reports 2% of the time without internet. The nurses' notebook indicates 9%. The vaccination campaign starts in 5 months. The finance department proposed a weight of 5 for cost. No nurse was invited to the meeting on weights.

Recommend a decision in up to two pages. Say what you would measure first, what the price of your recommendation is and what would change it.
:::
::: solucao
There is no single right answer. There are good ones and bad ones.

**The sum that gives direction.** The network has 40 × 8 × 22 = 7,040 hours of service a month. With 2% offline, that is 141 hours and about 1,690 doses without an immediate record. With 9%, it is 634 hours and about 7,600 doses. The disagreement between the sources is worth more than any weight. A week of measurement in ten posts costs little and may decide the matter. The operator probably measures its line, and the nurses measure the screen that will not open. Both may be right.

**Filters before weights.** Recording every dose reliably is a public health duty, not a preference. The question becomes: which option guarantees a record when the internet goes down? A, on its own, fails. A with a paper form and same-day entry may pass.

**One defensible answer: A with a contingency now, B afterwards.** It is ready before the campaign. Price: paper during the campaign, and the nurses are the ones who pay. It requires agreeing the routine and the checking with them.

**Another defensible answer: C for the campaign, with conditions.** It is ready in 4 months, with one month to spare. Conditions: a demonstration of the rule for two identical doses, the exit cost in writing, a tested data export. Price: 1.4 million more than A and dependence on a supplier. It falls if outages exceed 4 hours, and the measurement shows that too.

**A weak answer:** choosing B by the sum of the scores. It is ready in 9 months and the campaign starts in 5.

**How to mark it, from 0 to 10.** Two points for using a filter. Two for handling the disagreement between 2% and 9% with a measurement plan, without picking the convenient source. Two for saying who pays the price and for including the nurses. Two for a trigger for change with a number. One for pointing out that B misses the deadline. One for admitting what is not known about the supplier. Anyone who presents only a sum, even a correct one, gets no more than three.
:::

## A small study you can do
**Question.** In software teams, does detailing "security" into three rows raise its total weight?

**Method.** Invite at least 40 people who take part in technical decisions. Randomly assign two versions of the same case. In the first, four criteria. In the second, the same ones, with security opened into three. Ask them to distribute 100 points. Compare the sum for security in the two versions with a permutation test, and publish the plan before collecting.

**Data.** A spreadsheet with version, weights, role and years of practice, with no names.

**Threats.** Someone who reads three rows may learn that the subject is bigger than they thought, and then the extra weight would be information, not bias. To separate the two explanations, show the list of three rows to the first group too, as a footnote. Volunteers from technical communities do not represent those who decide without the title.

**What we learn in any case.** If the effect appears, the rule of adding up by subject gains support in our field. If it does not, laboratory results on other subjects cannot be carried over without care.

# lembrar
## Number or conversation?
::: debate How far to reduce a decision to a total
**For the number.** In George Hazelrigg's view, summarised by Frey and colleagues, there is only one valid measure for comparing engineering designs: expected utility, as defined by von Neumann and Morgenstern. Methods that do not calculate it would be invalid [@frey2008, p. 8]. Dawes comes close by another route: the sum, even with equal weights, combines information better than the head does.

**Against the number.** Stuart Pugh, who created the matrix that bears his name, used three marks, better, same and worse, and did without weights. Experience told him that such precision does not suit the start of a project [@frey2008, p. 4]. In Frey's reading, the gain comes from elsewhere: the matrix suggests new options and points to what should be investigated [@frey2008, p. 25].

**Outside the dispute.** Espeland and Stevens ask who gained power when the conversation came to be held in points [@espeland1998].

**When each is right.** If there is an outcome to check and many similar cases, the number wins, and the studies Dawes gathered are of that kind. If the decision is one of a kind, early in the project and with options still to be invented, the matrix without weights yields more. If whoever loses is not whoever decides, neither settles it: the matter is one of rights and representation. This division is the lesson's own.
:::

## Compare or recognise?
::: debate Do people who know the subject need a table?
**The naturalistic tradition.** Gary Klein and his colleagues studied people deciding at work, among them firefighters, military personnel and design engineers. Dacorso sums up the finding: experienced people rarely compare options side by side [@dacorso2004, p. 24-25]. They recognise the situation, recall a typical action and check in their minds whether it would work. For this school, experience serves to classify the situation quickly and act well [@klein2008]. A table of weights would be a poor imitation of what a competent person does.

**The analytic tradition.** For Dawes, combining many pieces of information is precisely what the mind does badly, even an experienced one [@dawes1979, p. 573]. Borowa's experiment points the same way: more experienced people showed more bias when defending their own system.

**When each is right.** The difference lies in the feedback. Someone who fights fires sees the result within minutes, hundreds of times, and learns to recognise. Someone who chooses a bank's platform sees the result after years, a few times in a career, mixed with a thousand other causes. In that case the feeling of recognition may be mere familiarity. The criterion is the lesson's own, and it comes with a short test: **how many times have you seen how a decision like this one ended?** If many, trust your instinct more and use the table to explain. If few, use the table to doubt it.
:::

The two traditions meet at one point. The expert's imagination, which asks "what would go wrong if I did this?", is the best source of forgotten criteria. Ask for that simulation aloud before closing the list.

## What is still open
::: aberto How to reduce confirmation bias in architecture
**Question.** Which intervention makes a person look for data against their own choice? In the experiment by Borowa and colleagues it was the only one of the three biases that did not fall significantly, and the paper asks for new methods against it [@borowa2025, p. 9].

**How to investigate.** In real reviews, draw lots for who gets the task of defending the runner-up with data. Measure how many decisions change and how many are reopened within six months. **Threat.** The assigned role may turn into theatre, and the team may reopen fewer out of fatigue. **It would change the conclusion** to see the same number of reopened decisions in both groups.
:::

::: aberto Does the table improve the decision, or only the explanation?
**Question.** Do teams that compare options with criteria have less expensive rework? Falessi and colleagues present their work as a first attempt to reason about how to choose a decision method [@falessi2011], and Frey and colleagues say that their model needs more validation [@frey2008, p. 25].

**How to investigate.** Follow recorded decisions in several projects, with and without an explicit comparison, and count reversals over two years. **Threat.** Careful teams use more tables *and* have less rework for other reasons. **It would change the conclusion** to randomise decisions within the same team and find a clear difference in reversals.
:::

::: aberto Who should set the weights
**Question.** If many of those who decide on architecture do not hold the title, whose weights count? The 2026 study warns that earlier research may have left these people out, by looking only for those with the title [@borowa2026, p. 1].

**How to investigate.** Collect weights separately from those who develop, operate, serve customers and use the system, for the same decision, and measure how often the winner changes. **Threat.** People less used to this format may give more even weights out of insecurity. **It would change the conclusion** to find the same winners in the great majority of decisions: in that case the make-up of the group would matter for legitimacy, not for the result.
:::

## What to take away
A decision table does four things well. It expels dominated options. It shows forgotten criteria. It says which discussions would change the result. And it leaves the price in writing, with the name of whoever pays it.

It does not do two things: it does not turn opinion into measurement, and it gives no licence to trade away what belongs to someone else.

If you keep only one sentence, keep the swing question: **how much of this am I willing to lose to gain how much of that?** Whoever can answer it in units of the world, weeks, pounds, seats sold twice, has already done the hard part. The rest is line 9.
