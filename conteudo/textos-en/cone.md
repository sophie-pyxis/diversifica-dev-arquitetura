# ideia
## One drawing, three different claims
The cone turns up in lessons, proposals and arguments about deadlines as a funnel on its side: wide on the left, at the start of the project, and narrow on the right, at the end. Whoever shows it may be saying three things, and they call for different evidence.

1. **A description.** "In past projects, early guesses were very wrong and late ones were slightly wrong." That can be checked with records.
2. **A belief about this project.** "Today I think it will take 18 to 36 weeks." That is Aurora's range. It belongs to someone, on a date, with a certain amount of knowledge.
3. **A promise.** "Our range will narrow as we go." That is a forecast about future beliefs, and it is the one that misleads most.

The first pass took the third apart. The range at Vila Serena didn't narrow after four weeks of waiting, and it narrowed after 200 records. This section examines where the drawing came from, what it measured and why it seems to promise so much.

::: definicao Range, factor and cone
For a central estimate $e$ and a **factor** $k \ge 1$, the range runs from $e/k$ to $e \cdot k$. With $k=2$ and a centre of 20 weeks, it runs from 10 to 40. The **cone** is the sequence of factors $k_1, k_2, \dots$ associated with the stages of a project, drawn as if $k_1 \ge k_2 \ge \dots$ always held.
The important words are "as if". The drawing assumes the decreasing order. It doesn't demonstrate it.
:::

The factor multiplies and divides instead of adding and subtracting. That is why the classic labels are 4x at the top and 0.25x at the bottom. There is a good reason for the choice: people who get a deadline wrong tend to do so in proportion. And it has a hidden consequence for the mean, which appears in "Line by line".

## Where the numbers in the drawing came from
The best-known drawing was popularised by Steve McConnell. His company's text gives a factor of 4 at the initial idea, 2 at the approved product definition, 1.5 with requirements complete and 1.25 with the interface designed [@mcconnell2008, p. 3]. The origin is a book by Barry Boehm, from 1981.

Laurent Bossavit, who used to teach the cone, decided to open the book. He found a footnote on page 311 warning that the ranges were determined **subjectively** and are meant to cover 80% of cases [@bossavit2017]. He followed the trail. A 1990 paper cited the chart as a validated empirical result. McConnell's 1996 book cited that paper as research supporting the link between definition and accuracy. One expert's opinion had become a measurement, by citation. Bossavit confesses that he fell for it himself [@bossavit2017].

The story has another side, which the critique tends to leave out. Boehm returned to the figure. In the manual for the COCOMO II model it appears with data points: the sizes and efforts of **seven** products built from the same vague specification and **five** proposals sent to the United States air force in response to a detailed specification [@cocomo1998, p. 6]. The seven products varied a great deal among themselves; the five proposals, far less.

That is twelve points, from two situations. They show something real: **a more precise specification made the results more alike.** They don't follow a project over time. They compare different groups at different stages. It is like photographing five-year-olds at one school and fifteen-year-olds at another and calling the montage "growth".

## Two manuals, two widths
There is a second classic source, cited less often. Nasa's software engineering laboratory published a managers' handbook in 1990 with a table of uncertainty by stage. The upper limit is the estimate times $1+u$; the lower one, the estimate divided by $1+u$ [@sel1990, p. 3-2 and 3-3].

| Stage completed, in Nasa's handbook | $u$ | Range for an estimate of 20 weeks |
|---|---|---|
| initial definition | 1.00 | 10 to 40 |
| requirements analysis | 0.75 | 11.4 to 35 |
| preliminary design | 0.40 | 14.3 to 28 |
| detailed design | 0.25 | 16 to 25 |
| implementation | 0.10 | 18.2 to 22 |
| system testing | 0.05 | 19 to 21 |

```svg alt="Two overlapping funnels across three stages. Nasa's, dashed, is wider than McConnell's at requirements and at design" legenda="Both start at 2x. At requirements, one says 1.5x and the other 1.75x; with the preliminary design, 1.25x and 1.4x. The lesson lined up the stages, which have different names in the two texts."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M86 128H360" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="4 5"/><polygon points="86,66 216,78 346,98 346,158 216,178 86,190" fill="#facc15" fill-opacity="0.12" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><polygon points="86,66 216,92 346,108 346,148 216,164 86,190" fill="#6aaeff" fill-opacity="0.22" stroke="#6aaeff" stroke-width="3" stroke-dasharray=""/><text x="74" y="72" font-size="15" fill="#a9b7c6" text-anchor="end">2x</text><text x="74" y="134" font-size="15" fill="#a9b7c6" text-anchor="end">1x</text><text x="74" y="196" font-size="15" fill="#a9b7c6" text-anchor="end">0.5x</text><text x="86" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">definition</text><text x="216" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">requirements</text><text x="346" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">design</text><text x="222" y="54" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Nasa, 1990</text><text x="222" y="34" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">McConnell</text></svg>
```

At the same point in the project, the two texts disagree. With requirements ready, McConnell uses 1.5 and Nasa 1.75. The difference looks small and isn't: on 20 weeks, the upper limit moves from 30 to 35. Lining up the stages is this lesson's doing, because the names don't match.

Nasa's handbook is also more honest about its own validity. It says that the values reflect that laboratory's experience, in flight dynamics software, with parameters taken from three systems, and asks each reader to collect their own [@sel1990, p. 3-1 and 3-3]. And it adds advice that changes the meaning of the drawing: good practice is to plan **between the centre and the upper limit**. Managers there counted on 40% growth in size between the preliminary design and the end [@sel1990, p. 3-3]. For those who made the table, the cone was never symmetrical.

## The older relative lives in cost engineering
People who budget factories and roads have used the same idea for longer, under another name: **estimate classes**. The international cost engineering association numbers them, and a higher number means a less defined project. Lidiane Melo's thesis, at the Federal University of Minas Gerais, sums up the typical ranges. A class 5 estimate, the earliest, may vary by −20% to −50% downwards and by +30% to +100% upwards. Class 4, by −15% to −30% and +20% to +50%. Class 2, by −5% to −15% and +5% to +20% [@melo2024, p. 52-55].

Two differences from software stand out. **The ranges are lopsided**: there is more room above. And **the class depends on how much design exists, not on the date**. A building project a year old with no detailed drawings is still in class 5.

Brazil has a public version of this. The institute that brings together works auditors from the country's audit courts published guidance in 2012 with the expected precision of a budget relative to the final cost: ±30% at preliminary studies, ±20% at outline design, ±10% at basic design and ±5% at detailed design [@ibraop2012, p. 4]. The text cites the international association's practices as references, and narrows the upper side considerably.

It carries two warnings that would suit the cover of any software proposal. The degree of precision **doesn't excuse design errors** and gives no right to a contract increase. And it can't be built into the price as if it were the contractor's risk margin [@ibraop2012, p. 3-4]. The range describes what is known. It isn't a licence to be wrong.

Brazil's public procurement law climbs the same ladder, separating preliminary study, outline design, basic design and detailed design, and requires the basic design to have a level of precision adequate for sizing the work [@lei14133, art. 6]. The wording was checked on 28 December 2026. To apply this to a real contract, consult the public body's legal team.

## The other cone opens the opposite way
In the news, "cone of uncertainty" is something else: the hurricane figure. The narrow point is the storm's position now, and the cone opens towards the future. The software one does the reverse, and the comparison helps with both.

```svg alt="On the left, a cone that closes from the start to the end of the project. On the right, a cone that opens from a hurricane's present position" legenda="Follow the yellow dot on each side. The project's cone speaks of forecasts still to be made. The hurricane's speaks of a single forecast, made now."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><polygon points="24,44 24,136 176,94 176,86" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><path d="M24 90H176" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><polygon points="224,86 224,94 376,136 376,44" fill="#3a2a1a" stroke="#fb923c" stroke-width="3"/><path d="M224 90H376" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><g><circle cx="224" cy="90" r="11" fill="#0f1419" stroke="#e6edf3" stroke-width="3"/><path d="M224 74q14 2 16 14M224 106q-14-2-16-14" fill="none" stroke="#e6edf3" stroke-width="3" stroke-linecap="round"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 90H176"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M236 90H376"/></circle><text x="100" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">project</text><text x="300" y="28" font-size="16" fill="#fb923c" text-anchor="middle" font-weight="700">hurricane</text><text x="24" y="160" font-size="15" fill="#a9b7c6" text-anchor="start">start</text><text x="176" y="160" font-size="15" fill="#a9b7c6" text-anchor="end">end</text><text x="224" y="160" font-size="15" fill="#a9b7c6" text-anchor="start">now</text><text x="376" y="160" font-size="15" fill="#a9b7c6" text-anchor="end">days</text><text x="100" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">I'll be less wrong</text><text x="100" y="210" font-size="15" fill="#e6edf3" text-anchor="middle">once I know more</text><text x="300" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">the further away,</text><text x="300" y="210" font-size="15" fill="#e6edf3" text-anchor="middle">the less I know</text></svg>
```

The hurricane's cone answers: *seen from today, where will the storm be at each future hour?* The further away, the wider. The software one answers: *seen from each future stage, how wrong will I still be about the end?* The first is a forecast made at a single instant. The second is a forecast about **the forecasts you have yet to make**.

The software cone therefore promises more than the hurricane's. It claims that you will learn. The hurricane centre doesn't promise to learn; it redraws the figure every few hours, with new data.

There is another lesson in that cone. It is calculated from the average error of forecasts over the previous ten years, and the storm's centre ends up inside it about two thirds of the time [@broad2007, p. 654]. **There is a public rule, a history and a known hit rate.** Ask where the numbers came from in the cone on the next project slide you see. It is rare for anyone to answer with any of the three.

## What can be answered and what only time reveals
The sentence "the range narrows when a question is answered" needs a complement. Not all uncertainty is a question.

**Lack of knowledge.** The quality of the nursery register already exists. It is in the files, the same today and tomorrow. Nobody has looked. A week's work reveals it.

**Future chance.** Will someone on the team fall ill in March? Will the server fail? No investigation in January can answer. You can estimate the chance, set aside some slack and wait.

**Somebody else's decision.** The priority rule will be voted on by councillors. It is neither chance nor a hidden fact. It is someone's choice, and it can be influenced, brought forward or worked around.

In structural engineering, the first is usually called epistemic and the second aleatory, and a well-known paper asks in its title whether the distinction matters [@kiureghian2009]. For deciding what to do on Monday, it does. The third hardly appears in technical books and dominates public projects. All three occupy the same row in Aurora's spreadsheet, and each one calls for a verb: **investigate, set aside, negotiate**.

The separation also explains a common frustration. A team that has investigated everything it could still has a range. What is left is chance and other people's decisions. Asking it for more narrowing is asking it to make things up.

## A range with no chance beside it says nothing
One piece of the definition is still missing. "From 18 to 36 weeks" in how many cases out of a hundred? Without that part, two people can show different widths and know the same thing.

Boehm wrote 80% in the footnote that almost nobody read. The hurricane centre uses the average error and is right about two thirds of the time. The Brazilian works guidance speaks of an "expected range of precision" and doesn't state the chance [@ibraop2012, p. 4]. Nasa's handbook doesn't either. Anyone comparing those tables is comparing rulers with different units.

The chance changes the width a great deal. If the error follows the same lognormal curve, a factor of 2 that covers 80% of cases has to rise to 2.4 to cover 90%, and to 4 to cover 99%. **A team can "narrow" the range by half without learning anything: it only has to swap 99% for 80% and not say so.** It is a politer rubber than the one on the slide, and harder to notice.

## Who disagrees with whom
::: debate Is the cone useful or does it get in the way?
**McConnell** defends it as the **best possible case**: the cone shows the error of skilled estimators on well-run projects. Those who don't take decisions that remove variability won't have a cone but a cloud that lasts until the end [@mcconnell2008, p. 4-5].
**Bossavit** replies that, with this proviso, the figure can no longer be proved wrong: if the range narrows, the cone was right; if it doesn't, the project was badly run. For him, the drawing lends authority to a banal sentence, that the future is uncertain [@bossavit2017].
**Todd Little** went to the data. In one software company's projects, the uncertainty range stayed almost the same from start to finish [@little2006].
**This lesson** keeps a part of each. From McConnell, the cause: decisions narrow, the calendar doesn't. From Bossavit, the demand that the claim be capable of failing. From Little, the obligation to measure your own cone before promising one.
:::

Notice that McConnell and this lesson's first pass agree on the essentials. His text says that the range only shrinks with decisions, and that the question "if I give you another week, can you refine the estimate?" can't be met [@mcconnell2008, p. 4]. Breno would disagree on that last point. A week of estimating refines nothing. A week of **records** does. What matters is what you do with it.

# imagine
## The tile gets almost everything right and misleads on two points
**Where it works.** The pipe is already rotten or already sound. Waiting changes neither the pipe nor the quote. The uncertainty is in your head and the builder's, and a morning's work takes it out. It is a portrait of lack of knowledge.

**Where it misleads, first.** Breaking the tile doesn't always narrow the quote. Suppose the pipe is rotten and the damage runs into the wall, further than anyone can see. Before, you imagined two to twenty days, betting on the good side. Now you know you are on the bad side, and it is very wide. You learned something, and your practical range **grew**. "Line by line" shows when that happens and why the investigation was worth it all the same.

**Where it misleads, second.** A tile tells you about the pipe behind it. The renovation may have another defect, in the wiring, that no tile will show. Whoever chooses where to break also chooses what they will go on not knowing. People tend to open the wall that is least trouble, and not the one that worries them most.

**What it hides.** The morning cost money, and the wall was left open. Investigating has a price, makes a mess and delays the attractive part. The honest question isn't "is it worth knowing?". It is "what would I do differently if I knew?". If the answer is "nothing, I'm renovating anyway", leave the tile in peace.

# preveja
## People update little, late and in the wrong direction
The question in the first pass has an uncomfortable answer: after four weeks with no answers, the range is the same. Many people predict that it shrinks. Research helps us see what happens to real estimates as time goes by.

**Little.** Jirat Pasuksmit and colleagues followed 19,349 work items in seven open projects after they had entered a cycle. Only 10% had their estimated size changed. Among those changed, 57% went up, and the typical rise was 58% to 100% [@pasuksmit2022, p. 2-4]. Estimates stand still almost always and, when they move, they leap.

**Late.** Mariela Pluutus examined, in an undergraduate thesis at Leiden University, five years of maintenance of one system, with 1,623 completed changes. In 53.4% of them the effort exceeded the first estimate. The figure that matters here is another: **46.8% of estimate revisions were recorded after the estimate in force had already been exceeded** [@pluutus2026, p. 3 and 23]. A revision made after the overrun isn't a forecast. It is the record of something already done.

**Not always for the better.** Stephen MacDonell and Martin Shepperd compared original and revised estimates for 16 projects at a single organisation. The size of the error, ignoring direction, fell from 17,482 to 13,741 hours over the three main phases, some 21%. The **signed** error, which shows the bias, got worse: the sum of the original estimates was 329 hours above the actual figure, and that of the revised ones was 2,994 hours below it [@macdonell2003, p. 9-10]. The revisions came closer one by one and more optimistic as a whole.

**Tied to the first number.** MacDonell and Shepperd's review recalls a study by Magne Jørgensen and Dag Sjøberg: estimates made very early gain a weight they don't deserve, even when progress shows they were wrong [@macdonell2003, p. 3]. A number said at the first meeting becomes the reference for all that follow. Someone who announces 18 weeks "to give a rough idea" has chosen the centre of the next few ranges.

The result about the sign deserves attention, because it undoes the naive reading of the cone. The range can narrow **around the wrong place**. The drawing shows width. It doesn't show centre.

## The eye looks for the line in the middle
In August 2004, hurricane Charley was heading for Florida. For more than a day, the central line of the forecasts passed over Tampa. The Charlotte area, to the south, was inside the cone. Hours before landfall the storm turned, and that is where it struck. Many people hadn't left. The director of the hurricane centre recalled that the area had been in the cone for four days [@broad2007, p. 656-657].

Kenneth Broad and colleagues gathered interviews, newspapers, public surveys and 962 comments sent to the weather service. They found a pattern: people looked at the line, saw that it didn't pass through their town and felt safe. Others thought there would be no damage outside the outline. The authors write that the line actually **subverts the message** of a drawing made to show uncertainty [@broad2007, p. 663]. They also warn that none of this proves the figure caused the decisions, because leaving home depends on many things [@broad2007, p. 658].

Take that to the project slide. Show "18 to 36 weeks, probably 27", and the room will leave with 27. Aurora did well to write only the limits. If a centre has to be shown, show how many times it has failed as well.

::: exemplo Three wrong predictions about your own range
**"We are past half the time, so we know almost everything."** Half of the calendar isn't half of the questions. Many teams start with what they know how to do.
**"We hired specialists, so the range will fall."** They may know that it ought to be larger.
**"No bad news has come up."** Did anyone look?
:::

## Why so many people wait instead of looking
There is one good reason and one bad one for putting off the investigation. The good one: sometimes the answer will get cheaper by itself. If the supplier is publishing the documentation next month, paying to find out today is waste.

The bad one is fear. Breno offered to count the errors, and Lurdes feared the bad news. While nobody looks, the 18-week plan is still possible. Ignorance protects a hope. Aurora answered well: the news already exists, and it only has to be read.

There is a test to tell the two reasons apart. Ask: "on what date does the answer arrive if we do nothing?". If there is a date and a reason, waiting is a plan. If the answer is "it will get clearer", it is fear or habit.

# rodar
## What two hundred records can say
Breno asked for a week to draw 200 records. Why 200, and not 20 or 2,000? The answer shows what an investigation buys.

Suppose 60 of the 200 have an error: 30%. The whole register will have a similar proportion, not an identical one. The usual margin, which covers 95% of draws, is
$$ 1{.}96\sqrt{\frac{p(1-p)}{n}} $$
With $p = 0{.}30$ and $n = 200$, that is 6.4 percentage points: between 24% and 36%.

| Records | Margin, if 30% have errors | Work, at 40 a day |
|---|---|---|
| 50 | 12.7 points | a little over 1 day |
| 200 | 6.4 points | 5 days |
| 800 | 3.2 points | 20 days |

Four times as many records cut the margin in half. **The first day of investigation yields much more than the last.** The size of the register hardly enters the sum: 200 records tell you about ten thousand or a hundred thousand with the same margin, as long as the draw is a real one. Taking the first 200 from the nearest drawer isn't drawing at random, and the formula stops holding.

Nor does the sample do everything. If no serious error turns up in 200 records, up to about 1.5% of the register may still have one. In a register of ten thousand children, that is 150. A test that didn't find the problem narrows its range without taking it to zero.

## From percentage to weeks
Aurora doesn't need to know the error rate. She needs to know how many weeks. Breno made the passage from one to the other, and it hides an assumption: how long it takes to correct a record.

Say that 30% of 12,000 records is 3,600, and that each one takes 6 minutes. That is 360 hours. With one person at 38 hours a week, it gives 9.5 weeks, the centre of the range of 9 to 10. Redo it with the ends of the margin: 24% gives 7.6 weeks, and 36% gives 11.4. **The range that comes from the sample alone is 7.6 to 11.4, wider than Breno's.** He probably used other information, for example that almost all the errors are of the same kind. Aurora should ask which.

It is a healthy exercise with any range that has narrowed. Ask for the sum that links the evidence to the new number. Often the investigation was real, and the narrowing was greater than it allowed. The figures in this section are invented for the lesson.

## Adding extremes isn't adding chances
Aurora's range puts together three strokes of good luck or three of bad. "If everything goes wrong, 36." To reach 36, the register has to be dreadful, access has to take the maximum **and** the vote has to go as badly as possible. A range of extremes is wide by construction, and nobody knows what chance it covers.

Suppose, for comparison, that each question may fall anywhere in its range with the same chance, and that they don't influence one another. Then we can work out the range that contains 90% of cases.

| Situation | Range of extremes | Width | 90% range | Width |
|---|---|---|---|---|
| nothing investigated | 18 to 36 | 18 | 21.9 to 32.1 | 10.2 |
| only the register (9 to 10) | 25 to 36 | 11 | 27.0 to 34.0 | 7.0 |
| only access (5 to 6) | 20 to 33 | 13 | 22.3 to 30.7 | 8.4 |
| only the rule (2 to 3) | 19 to 34 | 15 | 21.7 to 31.3 | 9.6 |

Three things appear. The final result of the case, 29 weeks, was comfortably inside the first two rows, in either range. The centre moved from 27 to 30.5 with the answer about the register: **the range narrowed and changed place**. And the questions don't weigh in proportion to their width. In extremes, settling the register, access and the rule removes 7, 5 and 3 weeks. In the 90% range, it removes 3.2, 1.8 and 0.6. The largest question is worth even more than it seemed, because what adds up is the squares, as [aula:pert] shows.

Both ranges are legitimate. The one of extremes is for asking "what is possible?". The 90% one is for promising. The mistake is to show one and let the room understand the other. Always write the chance beside it. How to arrive at it honestly belongs to [aula:faixa].

## Is it worth investigating? The sum that decides
The first pass ranked the questions by weeks of range removed per week spent. It is a good rule to start with. It has one defect: it measures width, and the council doesn't pay for width. It pays for bad decisions.

A case. Lurdes can announce the opening for before or after the enrolment period.

- **Delaying** costs £40,000 for certain, with the old system running for longer.
- **Announcing early** costs nothing if the register is good. If it is bad, it costs £120,000: extra staff, dealing with people by hand, families given new dates.

Today Aurora gives each state of the register a 50% chance. Announcing early costs £60,000 on average; delaying costs £40,000. Knowing nothing more, she delays.

Now imagine that someone reveals the truth before the decision. If it is good, announce early and the cost is zero. If it is bad, delay: £40,000. The average is £20,000. **Knowing the truth saves £20,000**, the difference between 40 and 20. That is the ceiling on what the investigation is worth. If Breno's week costs £6,000, it pays. If it cost £30,000, it wouldn't.

A sample doesn't reveal the whole truth. The program works out what it is worth to see 5, 20, 50 or 200 records, assuming that the good register has errors in 10% of records and the bad one in 30%. The first column is the belief that it is bad.

```python rodar
from math import comb

DELAY, WRONG = 40, 120  # thousand pounds
BAD, GOOD = 0.30, 0.10  # share of records with an error


def chance(k, n, p):
    return comb(n, k) * p**k * (1 - p) ** (n - k)


def cost(belief, n):
    """Expected cost of deciding after seeing n records."""
    total = 0.0
    for k in range(n + 1):
        bad = belief * chance(k, n, BAD)
        good = (1 - belief) * chance(k, n, GOOD)
        total += min(WRONG * bad, DELAY * (bad + good))
    return total


print("belief    unseen", *(f"{n:>5}" for n in (5, 20, 50, 200)))
for belief in (0.05, 0.33, 0.50, 0.95):
    before = cost(belief, 0)
    gains = [before - cost(belief, n) for n in (5, 20, 50, 200)]
    print(f"{belief:6.0%}{before:10.1f}", *(f"{g:5.1f}" for g in gains))
```

**Read the 50% row.** Twenty records already buy 13 of the 20 thousand possible. Fifty buy 18. The two hundred reach 20, and the last 150 added less than 2 thousand. For *this* decision, Breno could have come back in a day and a half.

**Read the other rows.** Someone already 95% certain that the register is bad gains almost nothing: they would delay anyway. Someone who believes it is good gains little. The value is highest near one third, where the two options cost the same and a small piece of information tips the decision.

```svg alt="Green triangle of the value of information as a function of belief: zero at the ends, highest near one third" legenda="What knowing the truth is worth, in thousands of pounds, for each initial belief. Above the yellow line, the test pays. At the ends the decision is already made, and knowing changes nothing."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M52 30V196H380" fill="none" stroke="#94a3b8" stroke-width="2"/><polygon points="52,196 159,63 372,196" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="3.5"/><path d="M52 166H372" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="112" y="158" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">cost of the test: 6k</text><circle cx="212" cy="96" r="6" fill="#e6edf3"/><text x="224.0" y="92" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">today: 20k</text><text x="158.66666666666666" y="52.64999999999998" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">turning point</text><text x="44" y="101" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="44" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="52" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="158.66666666666666" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">33%</text><text x="372" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="212" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">belief that the register is bad</text></svg>
```

The conclusion goes against the intuition that you should investigate what is most uncertain. **Investigate what can change the decision.** An enormous question that changes nothing is worth zero. A small one sitting on the turning point is worth a great deal.

## Medicine reached the same sum by another route
A medical test also costs money, takes time and sometimes hurts. In 1980 Stephen Pauker and Jerome Kassirer derived two thresholds for the decision to order one. Below the first, the disease is so unlikely that you neither treat nor test. Above the second, it is so likely that you treat without testing. **Only between the two is the test worth doing**, because only there does the result change what is done [@pauker1980].

It is the figure of the value of information, with other names at the ends. The program's 95% row is the patient who will be treated anyway. The 5% row is the one who will go home. The test ordered out of habit, which everyone knows will change nothing, has a relative in the world of projects: the proof of concept that nobody will allow to fail.

The comparison brings one more lesson. Doctors discuss the chance of the test being wrong. Teams almost never discuss the chance of the prototype misleading them. A test with 200 records from a single school may say that the register is excellent and be wrong about the town. Next to each investigation, write **how it could fool us**.

Martin Vilela, Gbenga Oluyemi and Andrei Petrovski showed the effect in a case from the oil industry. When the imprecision of the data entered the sum, the value of acquiring it fell, and the decision went from "buy the data" to "don't buy" [@vilela2019]. Muddled data is worth less than it seems at the moment you ask for a quote.

## The register of questions, filled in
Lurdes ended the first pass asking for a name and a date for each question. This is the table Aurora could use. The last three columns are the ones missing from almost every record.

| Question | Kind | Range today | Who answers and by when | What would change if we knew | When we stop |
|---|---|---|---|---|---|
| Quality of the register | lack of knowledge | 2 to 10 weeks | Breno, Friday | date announced; extra staff or not | 50 records; if the rate comes out at 15% to 25%, 150 more |
| Access to the old system | somebody else's decision | 3 to 9 weeks | Aurora asks today; answer in 14 days | order of tasks; plan without access | on day 15, carry on without it |
| Priority rule | somebody else's decision | 1 to 5 weeks | an adviser follows the vote | two screens or one | don't investigate; make the rule configurable |
| People missing in March | chance | 0 to 2 weeks | nobody | nothing | set aside 1 week |

The fifth column does the heavy work. If the cell stays empty, the question is curiosity. The sixth prevents the opposite vice, investigating for ever because there is still more to know.

Look at the third row. The best response to somebody else's decision may be **to stop depending on it**. If the priority rule becomes a parameter of the system, the vote can come at any date. The range narrowed without anyone answering anything. It is a third way, alongside investigating and setting aside, and it is usually an architectural decision.

## Measure your own cone in an afternoon
The antidote to a cone from a book is the record from your own house. It takes some ten finished pieces of work, with at least two estimates each, made at different stages. The steps:

1. For each piece of work and each stage, write down three numbers: the total forecast at the time, what had already been spent and the actual total.
2. Work out two ratios. **For the total**: actual divided by forecast. **For what was left**: (actual − spent) divided by (forecast − spent).
3. Put the ratios in order, by stage. Mentally discard the largest and the smallest. The ones left at the ends give a rough 80% range, with ten pieces of work.
4. Look at the middle of the list. If the middle ratio is 1.3, the house gets the centre wrong, and narrowing the range won't fix it.

Here is an invented example, with ten projects.

| Stage | Ratio for the total: low end, middle, high end | Ratio for what was left |
|---|---|---|
| proposal | 0.8 · 1.3 · 2.6 | 0.8 · 1.3 · 2.6 |
| requirements ready | 0.9 · 1.3 · 2.1 | 0.9 · 1.4 · 2.4 |
| half of the time | 0.9 · 1.2 · 1.5 | 0.8 · 1.4 · 2.3 |

The middle column tells an encouraging story. The one on the right tells another: this house reaches half of the time without being any better at forecasting what is left. And the centre is always above 1. The first remedy is to multiply proposals by 1.3. The second is to find out which questions get left to the second half.

Ten pieces of work give a coarse measurement. Even so, it has what most cones in circulation lack: an origin.

# linhas
## Learning narrows uncertainty on average, and only on average
This lesson's central sentence can be proved, and the proof brings a surprise. Let $X$ be the project's duration, unknown, and $Y$ the result of an investigation that hasn't been done yet. Before it, the uncertainty is the variance $\text{Var}(X)$. After seeing a result $y$, it becomes $\text{Var}(X \mid Y = y)$.

::: teorema The average uncertainty after learning is never greater
$\displaystyle E\big[\text{Var}(X \mid Y)\big] = \text{Var}(X) - \text{Var}\big(E[X \mid Y]\big) \le \text{Var}(X)$
Equality holds only when the investigation doesn't move the central forecast, whatever the result.
:::

::: demonstracao
Call $M = E[X \mid Y]$, the forecast after the result. Write $X - E[X] = (X - M) + (M - E[X])$. Square it and take the mean. The cross term is $2E[(X-M)(M - E[X])]$. With $Y$ fixed, the second factor is constant and the mean of the first is zero, so the cross term vanishes. What is left is
$$ \text{Var}(X) = E[(X-M)^2] + E[(M - E[X])^2] = E[\text{Var}(X \mid Y)] + \text{Var}(M) $$
Since $\text{Var}(M) \ge 0$, the result follows. It is zero only when $M$ doesn't vary.
:::

What the theorem gives and what it doesn't:

- **It doesn't speak of time.** There is no calendar in the formula. Waiting is an investigation whose result is always the same: $M$ doesn't move, and equality holds. It is the first pass's answer in the form of a sum.
- **How much you gain is how much the forecast can change.** $\text{Var}(M)$ measures that. An investigation whose result everyone already knows narrows nothing. If you only run tests that always pass, you aren't learning.
- **It holds for the average over possible results.** One particular result may leave the range wider.

## A tile that widens the range
The last point deserves an example. You think there is an 80% chance that the pipe is sound and the repair takes 2 to 3 days. In the other 20%, it is rotten and takes 4 to 20. Within each range, any value is equally likely.

| Moment | Central forecast | Standard deviation |
|---|---|---|
| before opening | 4.4 days | 4.3 days |
| opened, pipe sound | 2.5 days | 0.3 days |
| opened, pipe rotten | 12 days | 4.6 days |

The deviation grew in the bad case: from 4.3 to 4.6. Averaged over the two, the variance fell from 18.8 to 4.3, and the theorem is satisfied. **Someone who opened the wall and saw the range grow wasn't deceived by the theory.** They drew the less common result.

Emmanuel Letier, David Stefan and Earl Barr record the same fact in work on architecture decisions: new information can increase or decrease uncertainty. They add that, in practice, an increase usually betrays overconfidence in the initial range [@letier2014, p. 3].

That leads to a useful distinction. If Aurora's range is the set of **everything thought possible**, from 18 to 36, no investigation can take it outside. An answer only crosses out possibilities. If the range after the test were 25 to 41, there would have been no learning inside the model. The model was wrong: nobody had imagined 41. The right reaction changes. In the first case, update the plan. In the second, **distrust the other rows of the spreadsheet too**, because they were written by the same imagination.

## The cone that draws itself
There is a reason why the range for the total shrinks even when nobody learns anything. It fools many experienced people.

Suppose the team is always equally bad at forecasting what is **left**: it is wrong by a factor of 2, up or down, from the first day to the last. Let $d$ be the fraction already done. What is done is known. The forecast total runs from
$$ d + \frac{1-d}{2} \quad \text{to} \quad d + 2(1-d) $$

| Done | Total, relative to the centre | Factor between the ends |
|---|---|---|
| 0% | 0.50 to 2.00 | 4.0 |
| 25% | 0.63 to 1.75 | 2.8 |
| 50% | 0.75 to 1.50 | 2.0 |
| 75% | 0.88 to 1.25 | 1.4 |
| 90% | 0.95 to 1.10 | 1.2 |

```svg alt="Two parallel red lines at 2x and 0.5x, and a blue funnel that closes between them as the work advances" legenda="The red lines don't come closer: the team always forecasts what is left with the same error. The blue funnel closes anyway, because the work already done enters the total."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M56 54H350M56 186H350" stroke="#fb8b8b" stroke-width="3.5"/><polygon points="56,54 71,56 86,59 101,61 116,64 131,67 146,69 161,72 176,75 191,78 206,81 221,85 236,88 251,91 266,95 281,99 296,103 311,107 326,111 341,115 341,122 326,125 311,127 296,130 281,133 266,135 251,138 236,141 221,144 206,147 191,151 176,154 161,157 146,161 131,165 116,169 101,173 86,177 71,181 56,186" fill="#6aaeff" fill-opacity=".25" stroke="#6aaeff" stroke-width="3"/><text x="46" y="59" font-size="15" fill="#a9b7c6" text-anchor="end">2x</text><text x="46" y="125" font-size="15" fill="#a9b7c6" text-anchor="end">1x</text><text x="46" y="191" font-size="15" fill="#a9b7c6" text-anchor="end">0.5x</text><text x="350" y="42" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">error on what is left</text><text x="74" y="114" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">error on the total</text><text x="56" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="206" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">how much is already done</text><text x="341" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">95%</text></svg>
```

Out comes a perfect cone. No question was answered, and the skill at forecasting didn't improve. What changed is that a growing part of the total became the past. The United States government's cost guide describes the mechanism without disguise: estimates become more certain as **actual costs replace earlier estimates** [@gao2020, p. 23].

The practical difference is enormous. A team with 75% done shows a total with an error of 1.4 and looks safe. The board, however, isn't deciding about what has been spent. It is deciding about what is left, and there the error is still 4 to 1. **Always ask for the range of what is left.** It is the only one that helps to decide whether to carry on, stop or hire.

The mechanism also offers a way to reread the quarrel between the cone and Little's data. Anyone measuring the error on the total will see an almost compulsory narrowing. Anyone measuring it on the remainder may see a straight line. Little's abstract says that the range stayed almost the same throughout the project [@little2006]; we didn't have access to the full text to check the definition used. This is the question to put to any cone chart: *divided by what?*

## Symmetrical in the drawing, lopsided in the mean
The labels 4x and 0.25x are symmetrical in proportion. The eye concludes that the centre is the best bet for the budget. It isn't.

Suppose the error follows the lognormal curve, with the middle point on the central line, and that the ends cover 80% of cases, as in Boehm's note. The mean sits above the middle, because doubling adds more than halving takes away. With deviation $s$ in the logarithm, the mean is the middle point times $e^{s^2/2}$. And $s = \ln(k)/1{.}28$.

| Factor at the ends | Mean relative to the centre |
|---|---|
| 4 | 1.80 |
| 2 | 1.16 |
| 1.5 | 1.05 |
| 1.25 | 1.02 |

At the initial idea, someone with ten projects sharing the same centre who sets aside ten times that centre will need, on average, **80% more** than they set aside. Nobody has to be optimistic. It is the arithmetic of quantities that multiply. At the end of the cone, the effect disappears.

Nasa's handbook recommended planning between the centre and the upper limit [@sel1990, p. 3-3]. Now there is a mathematical reason for the advice.

## Why approved projects run late even with neutral estimators
Bossavit found the symmetry odd for another reason: projects run late far more often than early [@bossavit2017]. One explanation is optimism, which is left to [aula:atraso]. There is another, which blames nobody.

Five suppliers assess the same work. All are honest and wrong in both directions equally often. The council chooses the lowest price. The one chosen isn't any supplier: it is the one whose error, this time, was furthest downwards.

::: teorema Choosing the lowest creates overruns
If $n$ independent estimates each have a 50% chance of falling below the actual cost, the lowest falls below it with probability $1 - 2^{-n}$.
:::

::: demonstracao
The lowest is above the actual cost only when all of them are. By independence, that has probability $(1/2)^n$. The complement gives the result.
:::

With five bids, that is 97%. The size of the overrun depends on the width of the cone at the moment of choice. With the same lognormal curves, in a simulation made for this lesson, the median cost ended up 84% above the lowest of five bids when the factor was 2, and 25% above when the factor was about 1.3.

**The earlier you choose by the lowest number, the more the mistake costs.** Magne Jørgensen studied this selection effect in software estimates [@jorgensen2013]. The same reasoning applies at home: when the board approves, out of twenty ideas, those that look cheapest, it is harvesting the downward errors. That extension is this lesson's.

## The value of knowing, in three lines
Lurdes's sum has a general form. Let $a$ be an option, $\omega$ the state of the world and $C(a, \omega)$ the cost. The **value of perfect information** is
$$ V = \min_a E[C(a, \omega)] - E\left[\min_a C(a, \omega)\right] $$

::: teorema Knowing never harms someone who decides alone
$V \ge 0$, and $V = 0$ when there is an option that is the best in every state.
:::

::: demonstracao
For any fixed option $a'$, $\min_a C(a,\omega) \le C(a', \omega)$ in every state. Taking means, $E[\min_a C] \le E[C(a',\omega)]$. Since it holds for every $a'$, it holds for the one that minimises the right-hand side. So $V \ge 0$. If an option $a^*$ is the best in every state, both terms are $E[C(a^*,\omega)]$, and $V = 0$.
:::

Letier and colleagues took this idea, created in the decision analysis of the 1960s, to software requirements and architecture. They warn of a common confusion: **sensitivity isn't value**. A parameter can move the result a great deal and be worth nothing, if it never alters the choice [@letier2014, p. 3-4]. They also cite a consultant's experience with 20 technology investment cases: most variables had a value of zero, and the ones worth most were those the client had never measured [@letier2014, p. 3]. It is an account from practice, not a controlled study.

The theorem has a condition in its title. *Someone who decides alone.* In an organisation, information reaches other people, who react. A range of 25 to 36 may be used against whoever brought it, may leak too early or may bring down a good project. In those cases knowing can cost someone dearly, and single-person mathematics doesn't see it. That is why "Break it on purpose" talks about power.

## Which question to start with, when one of them could end it all
The first pass warned: a question that could sink the project deserves an answer even with a low payoff. We can state the exact order.

Imagine tests that reject the project if they fail. Test $i$ costs $c_i$ and has a chance $p_i$ of rejecting, with no influence between them. If one rejects, you stop, and the rest aren't even paid for.

::: teorema The order that spends least
The expected cost is smallest when the tests are done in increasing order of $c_i / p_i$.
:::

::: demonstracao
Take any order and two neighbouring tests, $i$ before $j$. Let $q$ be the chance of reaching them. The stretch costs $q\,[c_i + (1-p_i)c_j]$. With the two swapped, it costs $q\,[c_j + (1-p_j)c_i]$. What comes afterwards doesn't change, because the chance of passing both is the same. The first order is better when
$$ c_i + (1-p_i)c_j \le c_j + (1-p_j)c_i \iff p_j c_i \le p_i c_j \iff \frac{c_i}{p_i} \le \frac{c_j}{p_j} $$
If an order has neighbours out of that sequence, swapping them doesn't increase the cost. Repeating this leads to the increasing order, and none is better.
:::

The result is an old one in system inspection, and a recent review goes through the variants in which it fails, such as tests with dependence or precedence [@unluyurt2025, p. 25-29].

For the nurseries: the register costs 1 week and has a 10% chance of making the project unviable; access, 2 weeks and 40%; the rule, 5 weeks and 40%. The ratios are 10, 5 and 12.5. The best order is access, register, rule, with an expected cost of 5.3 weeks. The first pass's order, register first, gives 5.5. **The small difference is information too: when two orders almost tie, start with the one the team can begin today.**

## Answering is one of the ways to narrow, and there are two others
This lesson insists on answering questions. The range also narrows by two other legitimate routes, and they are underrated because they don't look like research.

**Disconnect.** Make the answer stop mattering. The priority rule as a system parameter is one case. Another: import the records as they are and correct them when the family turns up, instead of cleaning everything first. The quality of the register is still unknown, and it leaves the path of the date.

**Cut.** Take the uncertain part out of the promise. "Within 24 weeks, new enrolments through the system. The old ones stay in the present process until the middle of the year." The range of the promise narrowed because the promise became smaller.

| Route | What you pay | When it is the best option | The risk |
|---|---|---|---|
| Answer | days of investigation | the answer exists and is cheap | investigating what changes nothing |
| Disconnect | a more flexible build, perhaps for ever | the answer depends on others or will change again | paying for flexibility nobody will use |
| Cut | value that is left for later | there is a useful part without the question | the "later" that never comes |

All three pass the rubber test, because in each of them something really changed: the knowledge, the project or the promise. Wiping the 36 off the slide changes none of the three. In the refinery of the next section, there was the option to disconnect: study the project with a different crude oil, without depending on the partner. Lidiane Melo's thesis records that alternatives of this kind weren't studied at the stage when they should have been [@melo2024, p. 115].

## When to commit: in steps, and not all at once
Delaying commitment until the cone closes is the advice most often repeated. McConnell suggests about 30% of the way as a reasonable point [@mcconnell2008, p. 6]. The advice forgets that waiting also costs, and that many commitments can be split.

Compare three ways of contracting the nursery system, with the range of 18 to 36 weeks still open.

| Way | Who carries the question | What happens if the register is bad |
|---|---|---|
| Fixed price for everything, today | the supplier, on paper | charges a high margin, or renegotiates under pressure |
| By the hour, with no limit | the council | pays for everything, and nobody is in a hurry to find out |
| In steps | each side, in what it controls | step 1 shows it, and step 2 is contracted with the new range |

In the third, you contract the answer first: two weeks to count records and test access, at a fixed price and with the right to stop. The large contract comes later, on a range that shrank with facts. The price of the steps is a second negotiation, and the risk that the best team won't wait.

Brazilian procurement law recognises the problem when contracting happens early. In integrated contracting, where the company also produces the basic design, the tender must include a matrix that allocates the risks, and those linked to the choice of solution stay with whoever chose it [@lei14133, art. 22]. It is this section's idea in legal language: **whoever contracts at the wide end of the cone must write down who keeps the width.**

## The three rules in one sentence
This lesson's three rules, together, fit in one line of thought. If the question can **kill** the project, order by cost divided by chance. If it can **change a decision**, compare the cost with the value of knowing. If it only **widens the range**, use the weeks removed per week spent.

# quebre
## What happens when someone measures the cone
The claim "uncertainty decreases over the project" seems to be asking for a test. Few have run one, and the results don't form a choir.

**Software, one company.** Todd Little used the records of Landmark, where he worked. The accuracy of duration estimates followed a lognormal, and the uncertainty range stayed almost identical throughout the project, in conflict with the popular reading of the cone [@little2006]. It is a single company, with estimates made for progress reports.

**Software, Boehm's team.** Pongtip Aroonvatanaporn, Chatchai Sinthop and Barry Boehm start from a complaint: once the initial estimate is made, little is done to recalibrate it. They built a form of tracking that re-estimates the effort as the code appears, and present data on projects inside the cone [@aroonvatanaporn2010]. What the abstract shows is the intention: **the narrowing was produced by a procedure**, and not observed by chance.

**Dykes in the Netherlands.** Erfan Hoseini, Marian Bosch-Rekveldt and Marcel Hertogh have the data set closest to what we would like to see. It covers 29 flood defence works, with estimates at three moments before construction. The contingency fell from 20.3% of the cost at exploration to 17.7% at the plan and 14.9% at contract award. The spread between projects fell too: the deviation went from 6.7 to 4.6 points [@hoseini2020, p. 5]. That is a cone, measured.

But the centre moved a great deal while the range was closing. The total estimated cost changed, between the first and last moments, by anything from −65% to +169%, depending on the project. In 13 of the 28 cases, it fell [@hoseini2020, p. 6-9]. **The initial contingency of some 20% didn't cover changes of that size.** The teams reduced the stated margin, and reality had wandered far beyond it.

::: limite A careful reading of that study
The text says that the share of the contingency meant for "unknown unknowns" grew between the first stage and the last. The printed table shows the opposite: from 81.4% to 72.5% [@hoseini2020, p. 10]. We don't know which of the two is right, and so this lesson doesn't use that conclusion. The stages end at contract award: the study doesn't say what the final cost of the works was.
:::

**Software size at Nasa.** George Mathew, Tim Menzies and Jairus Hihn include a small and revealing table: 14 of the agency's projects, with the error in the size estimate before analysis and, again, before coding. For 13 of them both values are given. In **ten, the error is identical at the two stages**. In three it decreased; in one of those, from 206% to 10% [@mathew2016, p. 8]. Between one moment and the other there was analysis and design, and hardly any estimate moved. The table doesn't say why: perhaps nobody redid the sum. Once again, the stage passed and the number stayed.

The same work has a second lesson. The authors tested how far size errors harm the effort estimate in models such as COCOMO, and found little: being wrong about size by up to 100% didn't change the effort error in a statistically detectable way, because the model's other unknowns were already further out [@mathew2016, p. 1]. A lot of energy goes into refining the count of what will be built. In those models, that was the wrong question.

**A university satellite.** Emily Clements followed, in a master's thesis at MIT, the uncertainty about the mass of a small satellite. A measure of spread fell from 10.6 kg after the preliminary review to 3.9 kg at the critical review [@clements2013, p. 57-58]. Between the two there was a complete change of mission, because the planned antenna wouldn't work. After it, the most uncertain item became the cable harness, which nobody had begun to think about. When the prototype was assembled, the cables weighed a third of the forecast [@clements2013, p. 58 and 93].

The thesis also gathers what is known about the sector. In a set of 10 systems, mass grew by 43% on average over the programme, and the usual guidance was to set aside 30% [@clements2013, p. 51].

::: limite The projects that don't appear in the sums
Almost all of these figures come from projects that reached the end, or at least the final stage of the study. The Dutch authors chose 29 out of 79 works, those that had passed the stage before construction and kept their documents [@hoseini2020, p. 4]. MacDonell and Shepperd's 16 projects had all been completed [@macdonell2003, p. 3]. A project cancelled because its range exploded has no "actual value" to compare, and vanishes from the figure. Published cones are probably better behaved than those of real life. The inference is this lesson's: none of the studies measures the size of that effect.
:::

Put it all together. The **stated** range tends to narrow. The **true** range narrows when something is settled. And the centre moves more than the stated range foresaw. The first sentence is about paperwork; the second, about knowledge; the third, about humility.

## The refinery that went through the gates without the answers
Brazil has a public, audited and painful case. In the 2000s, Petrobras had an approval process in phases designed precisely to close the cone: at each gate more definition is required, and the board can continue, postpone, redo or cancel [@tcu2021, p. 8-9]. The Abreu e Lima refinery, in the state of Pernambuco, went through it.

| Gate | Estimated cost, in billions of dollars | What wasn't known |
|---|---|---|
| 1, September 2005 | 2.4 | the characteristics of the oil mixture; the terms of the partnership with Venezuela's state company |
| 2, December 2006 | 4.1 | the partnership was still undefined |
| 3, November 2009 | 13.4 | works already contracted without an adequate basic design |
| During construction | 20.1 | |

```svg alt="Bars of estimated cost: 2.4, 4.1, 13.4 and 20.1 billion dollars; a yellow line marks the ceiling of 6.08 at the third gate" legenda="The 2009 bar went far past the ceiling the company's own process allowed. The project went on. Figures from the audit court (2021) and Melo (2024)."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="60" y="176" width="50" height="20" rx="4" fill="#6aaeff"/><text x="85" y="168.32" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">2.4</text><text x="85" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">2005</text><rect x="142" y="162" width="50" height="34" rx="4" fill="#6aaeff"/><text x="167" y="154.38" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">4.1</text><text x="167" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">2006</text><rect x="224" y="86" width="50" height="110" rx="4" fill="#fb8b8b"/><text x="249" y="78.12" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">13.4</text><text x="249" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">2009</text><rect x="306" y="31" width="50" height="165" rx="4" fill="#fb8b8b"/><text x="331" y="23.180000000000007" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">20.1</text><text x="331" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">later</text><path d="M206 146H292" stroke="#facc15" stroke-width="4"/><text x="198" y="132.144" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">ceiling: 6.08</text><path d="M44 196H372" stroke="#94a3b8" stroke-width="2.5"/><text x="208" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">billions of dollars, at each gate</text></svg>
```

The process itself allowed for a range. The cost at the third gate could exceed that of the second by up to 50%, something like 6.08 billion. It came to 13.4 [@melo2024, p. 111]. The answer had gone straight through the wall of the cone, and the project carried on.

Read the case through this lesson's question: *what question was open, and who answered it?*

**The cheap question.** The refinery would process a mixture of Brazilian and Venezuelan crude. The laboratory analyses showing that the two couldn't be mixed were ready at the end of 2007, after the second gate. They forced the addition of a second distillation unit [@melo2024, p. 109]. Examining samples costs far less than a refinery. It was the tile.

**Somebody else's question.** Two internal bodies recommended that the money for the next phase should depend on settling the partnership [@melo2024, p. 115-116]. It is the rule "somebody else's decision: negotiate or don't depend on it". The recommendation wasn't followed, and the partner left years later without putting in anything [@melo2024, p. 114].

**The decision that jumped over the cone.** In 2009, an acceleration plan contracted works while the design was still conceptual. The federal audit court describes the sequence as an immature venture pushed ahead, with assumptions altered so that the economic indicator would turn positive [@tcu2021, p. 10-12].

The case also involves corruption, investigated in other proceedings, and it would be wrong to reduce it to an estimating problem. The court points to conduct, not to a lack of method. That is exactly what matters here: **there were gates, ranges and rules. What was missing was someone able to say no.** A cone drawn on the wall doesn't hold back a decision already made.

## The British voter and the four hundred councils
The contrast comes from a smaller project. The British government's service manual tells the story of online voter registration. The team realised it would have to integrate with the systems of more than 400 local councils. If that had been impossible, the service wouldn't have worked. That is what it worked on in the initial phase, instead of starting with the screen [@govukalpha].

The same manual tells teams to build prototypes only complex enough to test the idea, and warns that the phase's code will be thrown away. The phase lasts 6 to 8 weeks, and it is acceptable to decide at the end that it isn't worth going on [@govukalpha].

Those are three rules the cone doesn't carry: choose the riskiest assumption, spend the minimum to test it and accept stopping. The case is told by the government itself and without outcome figures. It is worth something as an example of order, not as proof of success.

## The rubber has many owners
The first pass showed someone swapping 36 for 24 on a slide. Ana Magazinius, Sofia Börjesson and Robert Feldt asked 15 professionals at six large companies how that happens. Thirteen reported some distortion of estimates [@magazinius2012, p. 18].

The reason most often given for **reducing** was management pressure, by 7 people in 4 companies; selling an idea came next, with 6 in 3. For **increasing**, it was hiding other activities inside the estimate, by 6 in 4 [@magazinius2012, p. 17]. That is 15 interviews at companies of a single type. They show that the phenomenon exists and how it works, not how common it is.

The finding that deserves to go on the wall is the symmetry. Management cuts because it assumes there is fat. The team fattens because it knows there will be a cut. **Each side reacts to the other, and nobody states the true range.** The authors separate two kinds of change clearly: learning something new is a legitimate reason to alter an estimate; everything else is distortion [@magazinius2012, p. 3-4].

That separation gives a one-question test for any range that has changed: *what did we find out between yesterday's version and today's?* If the answer is a fact, there was learning. If it is a meeting, it was the rubber.

## Some projects need to open before they close
The funnel assumes a shape: uncertainty starts at its maximum and only comes down. In creative work, the path is usually different. Tyson Browning describes product development as an exercise in uncertainty reduction and, in the same text, recalls that iterations are of two kinds. Some are planned, to refine parts that depend on one another. Others are imposed by information that arrives late. Both increase schedule uncertainty [@browning1998, p. 1-3].

An example from the nurseries. In the second week, a head teacher says that half of the families enrol through a messaging group, with a neighbour's help, and will never see the screen. The project is now a different one, and the range grows. In the funnel drawing, that looks like failure. In the families' lives, it was the best news of the month: it came out in the second week, and not at the opening.

A team judged by a range that shrinks learns not to ask the question that would enlarge it. **If the chart can only go down, someone is holding the pen.** A healthier indicator follows two things: how many questions were answered and how many new ones were found. At the start of creative work, the second should be high. At the end, it should be almost zero. If it is zero from the first day, that isn't a sign of safety. It is a sign that nobody asked.

## When investigating becomes a hiding place
The opposite error exists and receives less attention. A team can investigate for ever. There is always one more question, and studying is safer than delivering.

The simulation of the records showed the limit. After 50 records, the next 150 were worth less than £2,000 for that decision. Carrying on would be buying comfort. Signs that the investigation has gone past the point:

- nobody can say which decision depends on the next result;
- the last two tests confirmed what was already thought;
- the date for the answer has been put back twice;
- whoever is investigating is also the person who would be held to account for delivery.

There are questions that only building can answer. Reception discovers what is missing from the screen when they use it. In such cases, the best investigation is a small, real slice of the system in the hands of the people who will use it. The classic cone, organised in paper phases, has trouble seeing this. McConnell treats projects in short cycles as a sequence of small cones, and acknowledges the price: you lose the long-range forecast of cost, time and scope together [@mcconnell2008, p. 6].

## The promise left before the question
A hotel chain, fictional, is replacing its booking system. Read the story by its dates.

**February.** Ester's team tells its manager: "14 to 30 weeks, and we haven't looked at the contracts with the agencies". The manager takes "from 14" to the board.

**March.** At a trade fair, Baltazar, the commercial director, promises twelve agencies that they will be selling through the new system in 20 weeks. He didn't lie. The number that reached him was 14, and he even added room. The chief executive applauds from the stage.

**April.** Quim, an analyst, spends a week reading the 180 contracts. He finds that 45, one in four, have a rate agreed by hand that the new system won't accept. The range becomes 22 to 32 weeks. It is narrower, down from 16 weeks wide to 10. And it no longer contains the promise.

This is the tile nobody wanted to break. The team learnt something, as the lesson recommends. The bill lands on the desk of a person who wasn't there when the doubt was rubbed out.

### Who carries the news
Quim volunteers: he was the one who found it. Ester hesitates, and she is right. Leslie John, Hayley Blunden and Heidi Liu ran eleven experiments on people who deliver bad news. Listeners come to like the bearer less, even when they know he isn't to blame, and more so when the news is unexpected. They go as far as supposing that he wanted it [@john2019]. Quim, the most junior person in the room, would pay for having read.

The same study offers the way out. The dislike shrinks when listeners see that the messenger means well [@john2019]. I read the abstract. These are staged situations, and not a relationship of years between two departments.

Ester considers three forms.

- **A report copied to everyone.** Nobody can say they weren't told. Baltazar will find out alongside the people who work for him, and will defend himself before he thinks.
- **Ester and her manager settle it quietly and run.** It spares everyone the scene. It erases the only new information of the quarter, and the team pays with its evenings for a promise it didn't make.
- **Ester and Quim go to Baltazar before any meeting, with the news and a way forward.**

She does the third, and starts with the reason: "We came today because you still have time to talk to the agencies before they make plans. The 20 weeks won't fit for every contract. They fit, with a good chance, for 135 of the 180".

Baltazar is angry for a few minutes. Then he asks Quim which agencies have a special rate. Three of the twelve. The conversation has moved from "you let me down" to "who do I ring first?".

### Whoever promised talks to the agencies
There is an uncomfortable decision here. The technical side could write to the agencies and explain. Ester refuses: the promise is Baltazar's, and only he can exchange it for another. She gives him the sheet, with both dates and what was found. He gives his face. And Ester accepts her own share out loud: the phrase "from 14" left the team without the 30 beside it, and nobody complained when the far end vanished. How to offer the agencies an exchange belongs to [aula:renegociar], and the difference between forecasting and promising to [aula:estimativa].

**The price of the choice.** One of the three agencies went to a competitor. The project now has two deliveries, and keeping the old system for ten more weeks costs money. The commercial department, which lived on announcing first, will have to ask before the next fair.

::: exercicio News with a destination
You have found something that makes impossible a date another person promised to clients. Write the first three sentences of the conversation with them, in private, and the sentence in which you own your share. Say too what you would do if they answered: "don't mention this to anyone".
:::
::: solucao
"I came before the meeting because you can still warn the clients. The June date won't fit: one contract in four needs checking by hand. I can confirm June for the other three quarters." Your share: "when you asked, I told you the good date and didn't press the bad one". To the request for silence: "I understand that you want to tell it your way. I need to update the plan by Friday. Do you want to talk to the board before then, or shall we go together?".

**Marking, from 0 to 5.** The reason for coming is first, and useful to the listener (1). The news is a checked fact, with a number (1). There is something that can still be kept (1). Owns a real share, without theatre (1). Doesn't agree to hide it, and offers time and company (1).
:::

**One step up.** A principal follows the range along its route and sees where it lost its far end: between the team and the manager, when it had to fit on a slide. A director looks at her own applause. The chief executive praised on stage a date nobody had checked, and did so in front of all the other directors. They learnt what earns applause. The missing rule is hers: a date goes to a client only with the name of whoever estimated it and the list of what is still unknown.

## Who pays for the wide range, and who pays for the narrow one
A public range distributes risks. It is worth seeing where they go.

**The families.** Lurdes speaks on the radio. A mother who hears "between 25 and 36 weeks" has to decide today whether to accept a job. The honest range doesn't solve her problem; it transfers the uncertainty from the council to someone with less slack. Telling the truth is necessary and isn't enough. The council should ask what it can offer while it doesn't know: a waiting list with a guaranteed reply, provisional care.

**Whoever brought the news.** Breno found the errors, and the best scenario got seven weeks worse. In many places he would be remembered as the person who delayed the project. The register was already bad when he arrived. An organisation that confuses the finder with the cause will soon have nobody who looks.

**The small supplier.** A fixed-price contract signed at the wide end of the cone passes all the risk to whoever signs. Large companies build in a margin or renegotiate later. Small ones go under. Signing early and cheaply didn't remove the uncertainty: it chose who carries it.

**The cone as an excuse.** There is abuse on the other side too. "We are at the wide end of the cone" can be used never to commit. The antidote is the same at both ends: a question with a name, an owner and a date. A range without a list of questions is only a plea for patience.

# agora
## Exercises, from the range to the decision

::: exercicio 1. Read three ranges
A team states, in three successive months, the range for the total duration: 10 to 40 weeks; 14 to 32; 20 to 28. In the first month nothing had been done; in the second, 6 weeks of work had been spent; in the third, 14. (a) Work out the factor between the ends of the total in each month. (b) Work out the factor for what is left. (c) Did the team learn?
:::

::: solucao
(a) 40/10 = 4.0; 32/14 = 2.3; 28/20 = 1.4.
(b) What is left: 10 to 40, factor 4.0; 8 to 26, factor 3.25; 6 to 14, factor 2.3.
(c) Yes, and less than the total suggests. The factor for the total fell from 4 to 1.4. The one for the remainder fell from 4 to 2.3. A good part of the narrowing came from work already done. To decide whether it is worth going on, use the second sequence.
:::

::: exercicio 2. What each verb solves
Classify as lack of knowledge, future chance or somebody else's decision, and say whether to investigate, set aside or negotiate: (a) does the old system export in an open format?; (b) will it rain in the week of the move?; (c) will the union accept the new timetable?; (d) will users understand the screen?; (e) will the supplier go bankrupt?
:::

::: solucao
(a) Lack of knowledge: export a file today. (b) Chance: set aside days and have a tarpaulin. (c) Somebody else's decision: talk now, and draw up a plan that works either way. (d) Lack of knowledge, with a condition: it is only answered by showing the screen to real people. (e) A mixture. Today's financial position is a fact and can be investigated. What will happen in a year is chance, and calls for an exit clause.
If you hesitated over (e), you got the main point. The categories are for dividing the question into pieces that can be handled, and not for labelling it.
:::

::: exercicio 3. The investigation that isn't worth it
A school is choosing between two marking systems. System A costs £50,000. System B costs £30,000 if the integration works and £90,000 if it doesn't. The head gives it an 80% chance of working. (a) Which option has the lower expected cost? (b) What is it worth to know the truth beforehand? (c) A perfect test costs £9,000. Does it pay? (d) At what chance is the value of the test highest?
:::

::: solucao
(a) B: 0.8 × 30 + 0.2 × 90 = 42 thousand, against 50.
(b) Knowing, you choose B when it works and A when it doesn't: 0.8 × 30 + 0.2 × 50 = 34. The value is 42 − 34 = 8 thousand.
(c) No, by a thousand pounds. A test of £3,000 that was right almost always would pay.
(d) When the two options tie: 30p + 90(1−p) = 50, so p = 2/3. There the value is 50 − (2/3 × 30 + 1/3 × 50) = 13.3 thousand.
The school that is more certain needs the test less. If the head admits that the 80% is a guess and could be 65%, the £9,000 test becomes worthwhile.
:::

::: exercicio 4. Prove that waiting doesn't help
Use the theorem on average variance to show that an "investigation" $Y$ independent of $X$ leaves the uncertainty the same for every result, and not only on average. Then give an example in which waiting helps, and say why it doesn't contradict the result.
:::

::: solucao
If $Y$ is independent of $X$, the distribution of $X$ given $Y = y$ is the distribution of $X$ itself, for every $y$. So $\text{Var}(X \mid Y=y) = \text{Var}(X)$ always. The theorem confirms it: $E[X \mid Y] = E[X]$ is constant, its variance is zero, and equality holds.
Waiting helps when something related to $X$ is revealed during the wait: the supplier publishes the documentation, the councillors vote. The calendar, in that case, brings a $Y$ that is **not** independent. What informed you was the vote, and not the weeks. Anyone who waits should be able to say what the $Y$ is.
:::

::: exercicio 5. The order of the tests
A project has four eliminating and independent tests, with a cost in days and a chance of rejecting: licence (10; 0.5), performance (4; 0.1), security (6; 0.3), data access (1; 0.05). Which order spends least? What is the expected cost? What changes if the licence takes 60 days to come through, with no work for anyone?
:::

::: solucao
The ratios are 20, 40, 20 and 20. Licence, security and access tie; performance goes last. In the order access, security, licence, performance: 1 + 0.95 × 6 + 0.95 × 0.7 × 10 + 0.95 × 0.7 × 0.5 × 4 = 1 + 5.7 + 6.65 + 1.33 = 14.7 days. The other orders among the first three give the same value.
With a 60-day wait and no work, the licence should be requested **on the first day**, in parallel. The theorem assumes one test at a time and a cost in effort. When the cost is calendar time, start early whatever waits for others. That is why Aurora asked for access in the same week as the records.
:::

## A qualifying case: the mayor's deadline
::: exercicio 6. The announcement
A fictional town of 90,000 people is changing its system for booking medical appointments. You advise the head of health. This is what is on the table:

- In January the technical team stated 20 to 60 weeks. In March, eight weeks later, it stated 30 to 50. The March minutes contain a sentence: "range reduced at the request of the mayor's office".
- A consultant delivered a cone chart: "in March, typical uncertainty is ±25%". The source cited is "literature".
- Two open questions: 40% of the records may be duplicates (nobody has counted); and the state laboratory hasn't yet said whether it will accept the integration.
- The mayor wants to announce 1 October, 28 weeks from now, at an event on Friday.
- An analyst counted 60 records on their own initiative and found 21 duplicates. Their manager asked them not to share it "so as not to cause alarm".

The numbers are invented. The head of health asks: what to tell the mayor, in one page, and what to do by Friday.
:::

::: solucao A defensible answer, with comments
**March's range isn't from March.** From 20–60 to 30–50, on request. There is no new fact between the two. Go back to January's and take off what was done in eight weeks, if anyone can say what that was. The fact that the lower limit **rose** from 20 to 30 may contain information. Ask the team why.

**The consultant's chart doesn't apply.** In the known drawings, ±25% corresponds to a project whose interface has been designed or whose detailed design is done. Here there is a register nobody has counted and an integration nobody has accepted. The stage is measured by what has been settled, and not by the month.

**The analyst's figure is the best on the table.** It is 21 in 60, or 35%. The margin is some 12 points: between 23% and 47%. It depends on how the 60 were chosen; ask. The result supports the team's fear. The request for silence is the most serious finding in the folder. Thank the analyst in writing and include the number in the internal note.

**What to tell the mayor.** "October is within what is possible and far from what is likely. Today's honest range runs from a little before October to the middle of next year. Two answers change it. One, the count of the records, I will bring in two weeks. The other depends on a telephone call from you to the state government." The mayor wants to announce something; offer what is true: the start of the clean-up of records, with a number for people to check their own details. That informs the population **and** reduces the question.

**By Friday.** Draw 200 records at random (two days for two people). Ask the laboratory for a written answer, with a date. Prepare the plan in which the laboratory says no. Set the date on which the new range will be presented, whatever the news.

**The price.** The mayor loses the headline with the date. The head of health spends political capital. If the mayor insists on October, record the range and the two questions in writing, and ask for the choice to be signed. The decision is the mayor's. The forecast isn't.

**Another answer that also stands:** announce October for **one** health centre, with its records already clean, and no date for the rest. It reduces the scope instead of rubbing out the range. It is preferable if there is a small and willing centre, and if the announcement doesn't hide that it is a pilot.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Range | Uses March's | Distrusts the reduction | Separates what came from fact and what came from a request |
| Cone | Quotes the ±25% | Says the source is missing | Shows that the stage depends on what has been settled |
| New figure | Ignores it | Uses the 35% | Gives the margin, asks about the draw and protects whoever counted |
| Recommendation | "Wait" | Count and telephone | Gives an owner, a date, a price and something true to announce |
| Power | Doesn't appear | Notices the pressure | Records who decides and who carries the risk |

## A research project that fits in one term
**Question.** In public technology contracts in Brazil, does the range for what is left narrow between planning and delivery, or only the one for the total?

**Method.** Collect 20 to 30 contracts with at least three published versions of duration or cost, from transparency portals and official gazettes. For each version, record the date, the forecast value, the value already spent and the stated reason for the change. Set the reading rules before starting.

**Measures.** For each version, the ratio between the final value and the forecast, on the total and on the remainder. Compare the spread of the two ratios by stage.

**Analysis.** A chart of the two ratios on a logarithmic scale, by stage, with an interval for the deviation. If only the first forms a cone, the hypothesis of the cone that draws itself gains support.

**Threats.** Cancelled contracts have no final value, and are probably the most uncertain: count them and say how many there are. Contract increases may reflect new scope, and not a forecasting error. Published spending may lag behind actual spending.

**Ethics.** Public documents, with no names of civil servants in the text. The aim is the process, and not a hunt for culprits.

# lembrar
## What is in dispute today
**Law, target or portrait?** McConnell treats the cone as the limit of what can be achieved, and demands work to reach it [@mcconnell2008]. The United States government guide describes it as an effect that occurs as risks are resolved or materialise and actual costs enter the sum [@gao2020, p. 23]. Little challenges it with data [@little2006]. The three may be looking at different things: the best case, the total and one company's experience. Until every chart says what is divided by what, the discussion won't end.

**Measure the range or measure the decision?** Almost all of the estimation literature seeks smaller and more accurate ranges. Decision analysis replies that a smaller range isn't an end in itself [@letier2014]. A project can have an enormous range and a clear decision, and the other way round. If the second tradition is right, a good part of the effort of estimating is spent in the wrong place.

**Phases or cycles?** The cone was born in a world of stages, with requirements before design. Teams that deliver every two weeks learn in another way: through use. A figure as good as the cone is missing for that case. One candidate is the list of open questions, with the sum of the widths, updated every cycle. It goes up when something is discovered, and a rise is good news at the beginning.

## Three open questions and how to investigate each
::: aberto How often does an investigation widen the range?
**Why it is open:** Letier and colleagues say that the increase happens and generally put it down to initial overconfidence [@letier2014, p. 3]. We did not find, in this search, a count in real projects.
**Method:** follow 15 teams for six months, noting the range before and after each planned investigation.
**Data:** pairs of ranges, with the date and kind of investigation.
**Threat:** people who know they are being observed tend to show ranges that shrink.
**What would change the conclusion:** if almost no range grows, the teams may be investigating only what they already know, or hiding the increases.
:::

::: aberto Does an early warning change what people do?
**Why it is open:** in the Leiden study, almost half of the revisions came after the overrun, and a warning at 75% of consumption predicted almost as well as a statistical model [@pluutus2026, p. 3]. The work shows that the warning is accurate. It doesn't test whether teams change their behaviour on receiving it.
**Method:** switch the warning on for half of the teams, chosen at random, for three months.
**Data:** the moment of the revision, the conversation with the client, the size of the overrun.
**Threat:** too many warnings get ignored; record how many were opened.
**What would change the conclusion:** if the warning only brings the conversation forward without reducing the overrun, it may still be worthwhile, because the client decides with time in hand.
:::

::: aberto How can a range be shown without the eye choosing the line?
**Why it is open:** Broad and colleagues showed that the hurricane figure is misread and called for testing with the public before publication [@broad2007, p. 651 and 663]. For project deadlines, we did not find an equivalent test.
**Method:** an experiment with four versions of the same forecast: limits only, limits with a centre, twenty possible dates as dots, a sentence with frequencies.
**Data:** the date each person says "is going to happen" and the decision they take.
**Threat:** participants with nothing at stake read more calmly than a board does.
**What would change the conclusion:** if no version prevents people from choosing the centre, the way out is to stop communicating dates and communicate commitments with conditions.
:::

## Take this to work on Monday
When someone asks for a smaller range, bring six questions:

1. What is the widest question, and is it lack of knowledge, chance or somebody else's decision?
2. What would we do differently if we knew the answer?
3. What does the cheapest version of that answer cost? Would twenty records be enough?
4. Who answers, and on what day do we talk again, whatever the news?
5. Is the range we are showing for the total or for what is left?
6. What have we found out since the last version?

**When not to use it.** In small, reversible work, do it and see. When there is a history of similar work, your own record is worth more than any cone from a book. When the date is fixed and what varies is the content, the interesting range is of what fits by then, and the conversation is the one in [aula:renegociar]. And don't show the cone drawing to calm a room down. It promises a clearer future, and what has to keep that promise is the list of questions.
