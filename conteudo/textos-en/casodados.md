# ideia
## Why "how much is this data worth?" has no answer
The first pass measured the value of the forecast through the batch decision. It looks like an arithmetic trick. It is a position in a debate, and it helps to know whom it argues with.

In 1966, Ronald Howard started from a discomfort. Information theory measures how much uncertainty a message removes, and measures it well. But it looks only at the chances. Losing all your wealth on the stock market and having whale steak for supper, if equally likely, carry the same amount of information. Howard proposed joining the chances to their economic effect on whoever decides [@howard1966]. The example is his, and the point still holds: a huge database may contain a great deal of information and no value for your factory.

::: definicao The value of data for a decision
The difference between the expected result of someone who decides **with** the data and that of someone who decides **without** it, with the same options in both cases. The value belongs to the pair formed by the data and the decision. Change the decision and the value changes, even if the data stays identical.
:::

Three consequences follow from this definition, and each goes against a habit.

- **Data has no single price.** The forecast that is worth 8.8 thousand for the batch may be worth 14 for freight and zero for the colour of the label.
- **Data that confirms is worth less than it seems.** If the choice would be the same, the gain in that decision is zero, however much calmer the meeting becomes.
- **Data that arrives late is worth zero.** Knowing in April that the summer was hot does not change the batch made in November.

## The other three ways of pricing data
Diane Coyle and Annabel Manley reviewed the methods in use and sum up the situation without ceremony: there is no consensus on how to measure the value of data. Most methods fall into three families, and none is enough alone [@coyle2022, p. 1, 3].

| Family | Question it answers | Where it helps | What it does not see |
|---|---|---|---|
| Cost | What did we spend to produce this? | National accounts, balance sheet | Whether anyone uses it |
| Income | How much money comes in because of this? | A data product that is sold | What would have come in anyway |
| Market | What would something similar sell for? | Buying an outside dataset | Almost everything internal, because there is no market |
| Decision, this lesson's | What changes in the choice? | Asking for project money | Uses nobody has imagined yet |

The first row deserves attention, because it turns up in budget requests disguised as an argument: "we have already invested two million in this platform". Cost is the measure closest to hand, and it assumes that nobody would spend more than the thing is worth [@coyle2022, p. 5]. Anyone who has seen a dashboard with no readers knows that the assumption fails. Whether data can enter the balance sheet as an asset is another conversation, with rules of its own, in [aula:ativo].

The last row has an honest limit too. The decision method only sees decisions that someone has written down. Data later serves uses nobody foresaw, and that has value. It has to be said in words, without inventing a number.

## The same data serves several desks at once
A lorry carrying ice cream does not carry chairs at the same time. A forecast used for the batch is still whole for freight. Economists call this **non-rivalry**, and Coyle and Manley list it as the first economic characteristic of data [@coyle2022, p. 3].

It explains Vânia's sentence, "add up all three". The cost of producing the forecast enters once. The value enters once per decision. A project that loses money at each desk, looked at separately, may be worth doing as a whole.

It also explains a political difficulty. If the data serves everyone, each department would rather someone else paid. The part "Watch it unfold" does this sum, and shows the range within which an agreement exists.

## Three questions that look like one
Budget meetings mix up three questions, and many quarrels begin when each person is answering a different one.

1. **Is the data good?** It is complete, current and defined the same way for everyone. This is a question about the data.
2. **Is the data right?** What it says matches what happens afterwards. This is a question about the data and the world.
3. **Is the data worth it?** Someone chooses better because of it. This is a question about the data, the world and a person with options.

The three do not travel together. A spotless supplier register that nobody consults is good and is worth nothing. A rough estimate of the length of the queue, made by eye, may be poor, right often enough and worth a lot, if it decides whether to open another till.

Data teams tend to talk about the first, because it is their work. Whoever releases the money asks about the third. Nélio spent the whole of the first scene answering a question Vânia had not asked.

## What this lesson adds to its neighbours
Scenarios, sensitivity and the structure of a business case are in [aula:caso]. That lesson introduces the value of perfect information with an example about shops. Here it becomes the centre, with information that errs, with a test and with several decisions. Money over time is in [aula:vpl], in [aula:tir] and in [aula:payback]. Whether the budget counts as investment or running cost is in [aula:capex]. Asking in stages, as one buys an option, is in [aula:opcoes]. Who holds up the request at the top was the previous lesson, [aula:patrocinio].

# imagine
## What the seaside teaches and what it hides
**Where it is right.** The paid ticket takes the decision off the table, and the value of the forecast goes with it. Many data requests arrive like that: the choice has been made, and the data would come as decoration.

**Where it misleads.** At the seaside, the person who checks the forecast is the one who gets wet. In a company, Nélio produces, Vânia pays, the head of production decides and the freight team benefits. The value can be real while nobody wants to pay for it, because it appears in somebody else's results.

**What it hides.** The weather forecast seems free because someone else has already paid for it. Satellites, stations and people on shift come out of taxes. The same happens with internal data: the report that arrives ready on your desk cost hours that someone does not see. Ask which ones before saying that the data "already exists".

# preveja
## We predict that being right more often is always worth more
Between a forecast that is right 80% of the time and one that is right 78% of the time, almost everyone buys the first. Look at four forecasts for the ice cream factory, with the same profits and the same 40% chance as in the first pass.

| Forecast | When demand is high, right | When it is low, right | Right overall | Worth per summer |
|---|---|---|---|---|
| A, from the first pass | 80% | 80% | 80% | 8.8 thousand |
| B, never misses a high | 100% | 67% | 80% | 8.0 thousand |
| C, only warns when it is sure | 50% | 100% | 80% | **10.0 thousand** |
| D | 45% | 100% | **78%** | **9.0 thousand** |

```svg alt="Bars with the value of the four forecasts: A 8.8, B 8.0, C 10.0 and D 9.0 thousand a summer; the accuracy is written next to each name" legenda="Read the accuracy first, on the left, and then the length of the bar. The order of accuracy is not the order of value."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="57" font-size="15" fill="#e6edf3" text-anchor="start">A: 80% right</text><rect x="130" y="36" width="185" height="30" rx="4" fill="#6aaeff"/><text x="322.8" y="57" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">8.8</text><text x="14" y="103" font-size="15" fill="#e6edf3" text-anchor="start">B: 80% right</text><rect x="130" y="82" width="168" height="30" rx="4" fill="#94a3b8"/><text x="306" y="103" font-size="17" fill="#94a3b8" text-anchor="start" font-weight="700">8.0</text><text x="14" y="149" font-size="15" fill="#e6edf3" text-anchor="start">C: 80% right</text><rect x="130" y="128" width="210" height="30" rx="4" fill="#34d399"/><text x="348" y="149" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">10.0</text><text x="14" y="195" font-size="15" fill="#e6edf3" text-anchor="start">D: 78% right</text><rect x="130" y="174" width="189" height="30" rx="4" fill="#facc15"/><text x="327" y="195" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">9.0</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">thousands a summer</text></svg>
```

A, B and C have the same accuracy and different values. D is right **less** often than A and is worth **more**. The cause lies in the price of each mistake. Saying "high" in a weak year costs the factory 60 thousand compared with the small batch, from a profit of 30 to a loss of 30. Failing to announce a strong year costs 50 thousand, from 90 to 40. And weak years are more common.

Allan Murphy and Martin Ehrendorfer studied this with weather forecasts in 1987. A single accuracy score does not describe the quality of an imperfect forecast, and its value can even **fall** as accuracy rises [@murphy1987]. Anyone comparing forecast suppliers by one percentage is comparing the wrong thing.

The finding turns up again far from the weather. In a financial forecasting competition with 163 teams, the organisers examined the 138 with forecasts of their own. The correlation between forecasting well and investing well was 0.04, which is almost none [@makridakis2023, p. 16, 21]. In a 2026 study of batteries that buy and sell energy, not yet peer reviewed, getting the price right mattered less than getting the **order** of the hours right, from cheapest to dearest [@falezza2026, p. 1]. The battery's decision only uses the order.

## We predict that a little data brings a little value
A forecast that is right 60% of the time ought to be worth something, since it beats a coin. For this factory, it is worth **zero**.

With equal accuracy in both cases, the value only leaves zero above 64.3%. Below that, the factory would do better by ignoring the warning and keeping the small batch. The part "Line by line" shows where the 64.3 comes from.

```svg alt="Chart of the forecast's value by accuracy: zero up to 64%, then rising in a straight line to 20 thousand at 100% accuracy; the 80% point marks 8.8 thousand" legenda="Across, accuracy; upwards, value in thousands per summer. The flat stretch is money spent on a forecast nobody should follow."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M44 30V206H382" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M44.0 206.0H137" stroke="#fb8b8b" stroke-width="6"/><path d="M137 206.0L369 38" stroke="#34d399" stroke-width="4"/><circle cx="239" cy="132" r="7" fill="#facc15"/><text x="225.0" y="128.07999999999998" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">8.8</text><text x="357.0" y="32.0" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">20: ceiling</text><text x="89.5" y="192.0" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">worth zero</text><text x="44.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="136.95" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">64.3%</text><text x="239.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">80%</text><text x="369.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="212" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">how often the forecast is right</text></svg>
```

The flat stretch has a consequence for the budget. A data project with half the money does not always deliver half the value. It may stop on the flat stretch, and the conclusion at the next meeting will be that "data does not work here".

## We predict that the greatest doubt deserves data most
It seems natural to investigate what we know least about. Value follows another rule: it is greatest where the doubt **splits the choice**.

| Chance of high demand | What is done without data | Ceiling for the data, per summer |
|---|---|---|
| 10% | Small batch | 5 thousand |
| 20% | Small batch | 10 thousand |
| 40% | Small batch | 20 thousand |
| 54.5% | Either | **27.3 thousand** |
| 70% | Large batch | 18 thousand |
| 90% | Large batch | 6 thousand |

The peak is at 54.5%, the point where the two batches tie. It is not at 50%, where uncertainty about demand is greatest. Philippe Delquié showed that this holds under quite general conditions: information is worth most when the person is indifferent between the options, and less as the initial preference for one of them grows [@delquie2008].

Use it as a filter on the next list of requests. Ask whoever decides: "today, with nothing new, what are you undecided between?". If the answer comes at once and with a single option, data is worth little there.

## We predict that our idea is one of those that work
Internet companies test ideas at random: half the people see the novelty, half do not. Ron Kohavi and colleagues, from Microsoft, reported the result of years of such tests. **One third** of the ideas improved the measure they were meant to improve. In services that were already finely tuned, such as the company's search engine, the proportion was smaller still [@kohavi2013, p. 3 of the PDF].

The ideas that reached a test had already passed through experienced people who believed in them. The authors' sentence is harsh and useful: we are poor at judging the value of ideas.

This helps to choose the $q$ in the next part, the chance that Nélio's forecast is good. He would say 90%. A prudent person would start near one third and ask for a reason to go higher. The number comes from web pages, not factories, so it serves as a starting point, not as an answer.

## We predict that an hour saved becomes money
The first pass showed that 100 released hours do not appear in the bank. Two recent measurements show how wide the gap can be.

The UK's business ministry tested an artificial intelligence assistant with a thousand licences. People noted how much time they thought they had saved. The evaluation team made two corrections: it removed the outputs nobody used, and it removed the tasks that only existed **because** the tool existed [@dbt2025, p. 29].

| Task | Hours saved, uncorrected | After both corrections |
|---|---|---|
| Drafting documents | 1.5 | 1.3 |
| Data analysis | 2.0 | 0.6 |
| Presentations | 0.8 | 0 |
| Generating images | 1.5 | $-0.5$ |

Two hours became 36 minutes. An hour and a half became half an hour **lost**. And the report found no robust evidence that the time saved was raising productivity, while warning that it had collected little data on this [@dbt2025, p. 32].

In Denmark, Anders Humlum and Emilie Vestergaard linked answers from 25 thousand people to official records of pay and hours. Users of assistants reported saving about 3% of their time. In the records, two years on, the effect on pay and hours was null, with a margin that rules out average effects above 2% [@humlum2025, p. 1, 4]. The time existed. It did not appear where Vânia looks for it.

## We predict that putting off is not deciding
On many boards, "let us look at this in October" is a polite way of burying something. Amos Tversky and Eldar Shafir showed why the sentence turns up so often. When options conflict, people are more inclined to defer or to look for another option. It happens even when the set **improves**: one more good alternative can increase the wish not to choose [@tversky1992]. I read the abstract, which brings several studies together.

That describes one kind of deferral, the one that flees conflict. There is another, which buys information. Robert McDonald and Daniel Siegel worked out the best moment to invest in something that cannot be undone. In their simulations, with values they consider reasonable, it pays to wait until the benefit is worth twice the cost [@mcdonald1986]. The model assumes markets and uncertainties of a very particular kind, and "twice" is not a rule for your meeting. The direction of the argument serves: waiting has value when something is going to be revealed, and it always has a cost.

From the outside, the two deferrals look the same. The question that separates them: **what will we know on the new date that we do not know today?** With no answer, it is flight. With an answer, it is a decision, and it deserves the same record as a yes. The theory of waiting, staging and abandoning is in [aula:opcoes]. What matters here is the paper the director signs.

# rodar
## Four queries to the same forecast
Vânia's napkin compared two situations: with no data and with perfect data. Life happens in the middle. This program does the sum in the middle for any forecast that says "high" or "low". Change the numbers at the top and run it again.

```python rodar
GAIN = {("large", "high"): 90, ("large", "low"): -30, ("small", "high"): 40, ("small", "low"): 30}


def best(p):
    mean = lambda batch: p * GAIN[batch, "high"] + (1 - p) * GAIN[batch, "low"]
    return max(mean("large"), mean("small"))


def value(p, right_high, right_low):
    says_high = p * right_high + (1 - p) * (1 - right_low)
    says_low = 1 - says_high
    gain = 0
    if says_high:
        gain += says_high * best(p * right_high / says_high)
    if says_low:
        gain += says_low * best(p * (1 - right_high) / says_low)
    return gain - best(p)


print("ceiling:", round(value(0.4, 1, 1), 1))
for a, b in [(0.8, 0.8), (1, 2 / 3), (0.5, 1), (0.45, 1), (0.6, 0.6)]:
    accuracy = 0.4 * a + 0.6 * b
    print(f"accuracy {accuracy:.0%}  worth {abs(value(0.4, a, b)):.1f}")
```

The function `value` does what a sensible person would do. It receives the warning, reworks the chance of high demand and chooses the best batch for the new chance. Then it compares the average with that of someone who heard nothing. In the last line, the forecast that is right 60% of the time is worth zero, because after the warning "high" the small batch is still the best choice.

Change the loss from $-30$ to $-5$ and run it. The same forecast becomes worth something else, without a single comma of it having changed.

## The three desks, with the money at each
Nélio said that the forecast also helped with freight and with summer hiring. Vânia asked for the sum. He came back with this one, done at 80% accuracy. The numbers are invented.

| Decision | What changes | Worth per summer |
|---|---|---|
| Batch size | Avoids the wrong batch | 8.8 thousand |
| Freight | Books lorries in advance, at a lower price | 14 thousand |
| Hiring | Avoids overtime or idle staff | 16 thousand |
| **Total** | | **38.8 thousand** |

The project costs 35. No desk would pay for it alone, and the three together do, with 3.8 left over. The surplus is small. Before celebrating, Vânia asks three questions.

**Is any gain counted twice?** If the large batch already includes overtime in its cost, part of the 16 sits inside the 8.8. The UK government's efficiency manual treats this as a basic rule: each gain is scored once, with no repetition between organisations [@gef2025, section 4.5]. To find the repetition, follow the money to the account that falls. Two rows that reduce the same account are suspects.

**Are the decisions right together?** When the forecast gets the summer wrong, it gets it wrong at all three desks in the same year. The average does not change. The worst year gets worse.

**Who will really change what they do?** If the head of freight has already booked lorries on an annual contract, the 14 is zero until the contract ends.

## Who pays the 35?
If each department pays in proportion to what it gains, the split is this: batch 7.9, freight 12.6 and hiring 14.4. All of them come out slightly ahead.

::: teorema An acceptable split exists when the whole pays
If the departments value the data at $v_1, \dots, v_n$, none negative, and the cost is $C$, there is a split $c_1 + \dots + c_n = C$ with $0 \le c_i \le v_i$ if, and only if, $C \le v_1 + \dots + v_n$.
:::

::: demonstracao
If the split exists, adding up $c_i \le v_i$ gives $C \le \sum v_i$. In the other direction, let $V = \sum v_i \ge C$. If $V = 0$, then $C = 0$ and everyone pays zero. If $V > 0$, take $c_i = C\,v_i/V$. The sum is $C$, and $c_i \le v_i$ because $C/V \le 1$. $\square$
:::

The theorem guarantees that the agreement exists. It does not guarantee that it appears. Each department knows its own gain better than Vânia does, and whoever declares little pays little. The head of hiring may say "for us it is worth 5", and the declared total falls to 27.8. The project dies, although it was worth doing for all three.

Two ways out tend to work. One is for the company to pay from the central budget and ask nobody how much they would pay. The risk is funding things nobody wants. The other is to ask **which decision would change and by how much**, instead of "how much would you pay". It is harder to shrink a number when it comes with its working on view. How to share the cost afterwards is in [aula:showback].

## The 6 thousand test, seen up close
In the first pass, the team asked for 6 thousand for a test before the larger request. Is it worth buying information about the information?

Suppose nobody knows whether the forecast is good. If it is good, it is right 80% of the time. If it is bad, it is worth nothing. Running the forecast costs 6 a summer. The test takes one summer, costs 6 and says for certain which of the two it is. After it, five summers of use remain. Call $q$ the chance of its being good.

- **Use without testing**, for five summers: $5 \times (8.8\,q - 6)$.
- **Test and use only if good**: $-6 + q \times 5 \times (8.8 - 6) = -6 + 14\,q$.
- **Do nothing**: 0.

| Chance of being good | Use without testing | Test first | Best |
|---|---|---|---|
| 30% | $-16.8$ | $-1.8$ | Nothing |
| 50% | $-8.0$ | 1.0 | Test |
| 70% | 0.8 | 3.8 | Test |
| 90% | 9.6 | 6.6 | Use at once |

The test wins in the middle of the table, where there is real doubt. Someone who is 90% confident wastes a summer by testing. Someone at 30% does better by saving the 6 thousand for the freezer, and the third option in the first pass, "nothing", was a serious one after all.

With the batch decision alone, the test barely pays at 50%. If the forecast also helps with freight and hiring, adding another 5 a summer, each good summer brings in 7.8. The test is worth $-6 + 0.5 \times 39 = 13.5$. **The other desks do not only raise the value of the project. They raise the value of testing.**

A small bank took this sum much further. Around 1990, Signet, in Virginia, wanted to predict which card customers would be profitable on different terms. It had no way to: it only knew the results of the terms it already offered, to the kind of customer it already accepted. So it began to give out terms at random. The share of balances nobody repaid rose from 2.9% to almost 6%, and the losses went on for a few years. The bank treated the loss as the price of the data. The card business turned round, was separated from the bank and became Capital One [@provost2013, p. 9-11].

The story calls for three cautions, which are the lesson's own. It is a single case, told after it worked; those who lost money in the same way and closed do not make it into books. The authors champion the idea the case illustrates. And part of the bill fell on people who were given credit they could not repay, a cost that is not in the 6%. What Nélio can copy is the order of the questions, asked **before** starting: how much are we willing to lose, for how long, who else pays, and which result makes us stop.

::: limite What this sum hides
It assumes a test that never errs, five identical summers and no discount for time. A real test errs. The next section shows that, on a careless reading, this test might say almost nothing.
:::

## One summer is a single observation
Here the first version of the lesson had a hole, and we have mended it in the short part. It said that the factory would compare the forecast with the real summer and see whether accuracy went above 80%. One summer gives **one** result: right or wrong. With one result, you cannot tell 80% from 50%.

The repair was to compare **one supermarket at a time**. The factory sells to 40 supermarkets, and the forecast says, for each, whether orders will be high or low. Suppose it gets 32 right out of 40. That is 80%. The 95% margin runs from 64% to 91%. The bottom touches the 64.3% at which the forecast stops being worth anything.

And that is still optimistic. The supermarkets share the same sun. If December is hot, the forecast "high" is right in almost all of them at once. When results move together, 40 observations tell you less than 40. With a correlation of 0.2 between supermarkets, the usual sum gives

$$ n_{\text{effective}} = \frac{40}{1 + 39 \times 0.2} \approx 4.5 $$

It is as if there were four or five independent supermarkets. The team needs other summers, and they exist: the past ones. Redoing the forecast for the last ten summers, using only what was known on the eve of each, costs less than waiting ten years. The care needed is not to let the future leak into the sum, for example by choosing the formula after seeing which years went well.

## Accuracy came in at 70%. Now what?
Suppose the sums end at 70%, and not at the 80% of the first pass. That is above the minimum of 64.3%. How much is left?

Over a hundred summers: of the 40 strong ones, 28 announced and 12 missed; of the 60 weak ones, 42 announced and 18 wrong.

$$ 28 \times 90 + 12 \times 40 + 42 \times 30 - 18 \times 30 = 3720 $$

That is 37.2 thousand a summer, or 3.2 more than today. Running it costs 6. **The data has value and the project loses money**, if the batch is the only desk. Both sentences are true at the same time, and many arguments vanish when they are said separately.

Nélio has three honest paths. He can stop. He can look for a way to run it for less than 3.2. Or he can take the number to the other two desks and redo their sums at 70%, because the 14 and the 16 were worked out at 80% and will fall too. The dishonest path, and the most used, is to go on quoting the 38.8 from the first table.

## The seven-minute conversation
Nélio goes back to Vânia's office with one page. This time she does not turn the napkin over.

"The decision is the November batch, and the person who decides is Joana", he begins. "Without a forecast, we expect 34. With the best one possible, 54. So the ceiling is 20. At 80% accuracy, what we expect is 8.8."

"And how much do you know about that 80%?"

"Little. That is why I am not asking for the project. I am asking for 6 to redo ten past summers and follow 40 supermarkets in this one. If it comes in below 65%, I will close it myself, because below that Joana does better without me."

"And if it passes?"

"I come back with the three decisions added up. I have already talked to freight and hiring. They wrote their own number, it is on the back."

Vânia looks at the back and stops at one line. "Freight has a contract until March."

"It does. That is why the 14 only comes in from the second year."

She signs. What convinced her was not the size of the gain. It was that Nélio had said, before she did, in which case he himself would give up.

## A whole case: the platform that was left for October
The Orla Sul uniform factory is fictional, and the numbers are invented, in thousands. The reporting server is nine years old. In May it stops for two days in the week of the monthly close. Carlota, the director, asks Floriano, the data manager: "I want a proposal that settles this for good".

### The request has a hidden word
"For good" means many things. Floriano and Benvinda, the principal architect, go back to Carlota before designing. "Settle what? That the close does not stop, or that the areas get fresh data?" She thinks. "The close cannot stop. The rest I want, and I do not know how much."

The second conversation is with Cassilda, in finance. She tells them what was not yet public: Orla Sul is negotiating the purchase of a second factory. If it buys, the platform has to serve both. If it does not, a good part of it is left over.

### Three options, and what gets worse in each
In the author's practice, the proposal does not bring "advantages and disadvantages". It brings a single column, with the same space for all: **what gets worse if we choose this one**. The chosen option fills it in too.

```svg alt="Three option cards with a price and what gets worse in each; option C, in parts, is marked" legenda="Compare at the same height: name, price in thousands, what gets worse. The flag marks the choice. Invented numbers."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="8" y="12" width="124" height="226" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><g transform="translate(56 22) scale(1.17)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="70" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A. Repair</text><text x="70" y="110" font-size="26" fill="#a9b7c6" text-anchor="middle" font-weight="700">60</text><text x="70" y="132" font-size="14.5" fill="#a9b7c6" text-anchor="middle">new parts</text><path d="M20 146H120" stroke="#fb8b8b" stroke-width="2"/><text x="70" y="168" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">gets worse</text><text x="70" y="192" font-size="14.5" fill="#e6edf3" text-anchor="middle">pay again in</text><text x="70" y="211" font-size="14.5" fill="#e6edf3" text-anchor="middle">two years</text><rect x="138" y="12" width="124" height="226" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(186 22) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-2" /><path d="M3 15a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -2" /><path d="M7 8l0 .01" /><path d="M7 16l0 .01" /></g><text x="200" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B. All now</text><text x="200" y="110" font-size="26" fill="#6aaeff" text-anchor="middle" font-weight="700">300</text><text x="200" y="132" font-size="14.5" fill="#a9b7c6" text-anchor="middle">one project</text><path d="M150 146H250" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="168" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">gets worse</text><text x="200" y="192" font-size="14.5" fill="#e6edf3" text-anchor="middle">180 lost if no</text><text x="200" y="211" font-size="14.5" fill="#e6edf3" text-anchor="middle">factory comes</text><rect x="268" y="12" width="124" height="226" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(316 22) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="330" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">C. In parts</text><text x="330" y="110" font-size="26" fill="#34d399" text-anchor="middle" font-weight="700">90</text><text x="330" y="132" font-size="14.5" fill="#a9b7c6" text-anchor="middle">plus 12 a month</text><path d="M280 146H380" stroke="#fb8b8b" stroke-width="2"/><text x="330" y="168" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">gets worse</text><text x="330" y="192" font-size="14.5" fill="#e6edf3" text-anchor="middle">two systems</text><text x="330" y="211" font-size="14.5" fill="#e6edf3" text-anchor="middle">for 5 months</text><g transform="translate(318 242) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 150H120M150 150H250M280 150H380"/></circle><text x="200" y="284" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">The chosen one has its red line too.</text></svg>
```

- **A, repair the server.** It costs 60 and holds for about two years. *Gets worse:* the same conversation comes back in two years, with the price again, and the repair still depends on one person.
- **B, the full platform now.** It costs 300. *Gets worse:* if the purchase falls through, 180 of the 300 will have gone on something nobody will use.
- **C, start with what two decisions use and defer the rest.** The close and the buying of fabric, for 90. The remainder waits until 15 October. *Gets worse:* five months with two systems running, at 12 a month; the team learns twice; sales goes without the report it asked for.

### The sum that shows when waiting pays
Call $p$ the chance that the purchase does **not** happen. In B, 300 is spent either way. In C, 90 is spent, plus $5 \times 12 = 60$ of waiting. Afterwards, if the factory comes, 210 is still needed. If it does not, only 30.

$$ C(p) = 90 + 60 + 210\,(1-p) + 30\,p = 360 - 180\,p $$

C comes out cheaper than B when $360 - 180\,p < 300$, that is, when $p > 1/3$.

```svg alt="Expected cost chart: option B stays at 300 and option C falls as the chance of no purchase grows; the lines cross at 33%" legenda="Chance runs across, expected cost in thousands runs up. To the right of the yellow point, waiting is cheaper. Invented numbers."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><path d="M50 30V240H380" fill="none" stroke="#64748b" stroke-width="2"/><rect x="146" y="34" width="96" height="206" fill="#facc15" fill-opacity=".13"/><path d="M50 112H376" stroke="#6aaeff" stroke-width="3.5"/><path d="M50 58L306 188" stroke="#34d399" stroke-width="3.5"/><circle cx="157" cy="112" r="7" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 58L306 188"/></circle><g transform="translate(300 82) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-2" /><path d="M3 15a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -2" /><path d="M7 8l0 .01" /><path d="M7 16l0 .01" /></g><text x="328" y="100" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">B: 300</text><g transform="translate(176 190) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="204" y="208" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">C: 360 − 180p</text><text x="158.66666666666666" y="30" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">turns at 33%</text><text x="50" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="146.0" y="262" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">30%</text><text x="242.0" y="262" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">60%</text><text x="366" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="288" font-size="15" fill="#e6edf3" text-anchor="middle">chance p that the factory purchase fails</text><text x="200" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">Yellow band: what Finance thinks possible.</text></svg>
```

| Chance that the purchase does not happen | B | C | Difference |
|---|---|---|---|
| 30% | 300 | 306 | C costs 6 more |
| 40% | 300 | 288 | C costs 12 less |
| 60% | 300 | 252 | C costs 48 less |

Cassilda will not give a number. She will give a range: between 30% and 60%. That is more honest and more useful. Across the whole range, C loses little when it loses and gains more when it gains. The sum leaves out the value of money over time, rising prices, and what sales fails to sell. Two systems running side by side have their own lesson, [aula:dualrun].

### What was said in the room
Carlota reads the three columns and stops at C. "Why did you write against your own proposal?"

"Because you will find out in July", Benvinda answers. "I would rather you found out today."

Uiara, from sales, is not satisfied. "So my area waits again."

Floriano begins to explain the sum, and Carlota interrupts him. "It does wait, and the choice is mine. In October you are first on the list. Or I tell you to your face that it will not happen." Uiara does not smile, but she writes down the date.

### What stayed in writing, and what happened
The record is one page long. The part on waiting says: **date**, 15 October; **facts that wake it earlier**, the purchase signed or called off; **counter**, the cost of the two systems, and if it passes 15 a month for two months running the decision returns to the table; **who looks**, Floriano, on the first Monday of the month; **who decides**, Carlota.

On 15 October the purchase had been neither signed nor called off. It had been pushed to the following year. **No fact arrived, and the date did the work alone.** Without it, the waiting would have gone on in silence. Carlota decided to spend the 30 and to write "no" on the rest, with one condition for return: the purchase signed.

The waiting cost 71, and not 60: in August a load failed in both systems. The total was $90 + 71 + 30 = 191$, against 300 for B. **That does not prove that C was the best.** It proves that it was cheaper in the world that happened. Had the purchase been signed on the eve of the date, the total would be $90 + 71 + 210 = 371$, and the same decision, for the same reasons, would look like a mistake.

**Who won:** finance, which did not spend in advance, and those who close the month. **Who lost:** Benvinda, who had designed the whole platform and saw it become a third; Floriano's team, with five months of doubled work; and Uiara, who received the no. **What nobody foresaw:** sales built its own spreadsheet in July, with prices that did not match those of the close. Uiara had been told the date, and nobody asked what she would do until then.

**The sign that it is time to change:** two areas asking for the same data that was left out. Then the "no" protects less than it costs.

# linhas
## Lines 1 to 3: where 54.5% and 64.3% come from
The first three lines of the case hold two numbers that nobody wrote down. They are worth more in the meeting than the expected profit.

**The decision's turning point.** With a chance $p$ of high demand, the large batch brings in $90p - 30(1-p)$ and the small one, $40p + 30(1-p)$. The large one wins when

$$ 50\,p > 60\,(1-p) \quad\Longleftrightarrow\quad p > \frac{60}{110} \approx 0.545 $$

The 50 is what you miss in a strong year with the small batch. The 60 is what you lose in a weak year with the large one. Only the ratio between the two matters. The factory can get the profit of each scenario wrong and still get the decision right, if it gets those two differences right.

**The minimum accuracy.** A forecast only changes the batch if, after the warning "high", the chance of high demand goes above 54.5%. With the same accuracy $a$ in both cases and a starting point of 40%, the chance after the warning is

$$ \frac{0.4\,a}{0.4\,a + 0.6\,(1-a)} > \frac{60}{110} \quad\Longleftrightarrow\quad a > \frac{36}{56} \approx 0.643 $$

That is the knee in the chart from the prediction. Nélio should take it to the meeting as a stopping criterion, because it was worked out before any test and does not depend on how likeable the project is.

::: teorema No data is worth less than zero, and none is worth more than the ceiling
For a decision with a finite number of options, someone who can ignore the data has an expected value with the data greater than or equal to the value without it, and less than or equal to the value with perfect information. The value is zero if, and only if, there is an option that is optimal after every possible message.
:::

::: demonstracao
Let $u(d, s)$ be the result of option $d$ in state $s$, and $m$ the message received.

**Floor.** Without data, one chooses $d^*$, which maximises $E[u(d,s)]$. For each message, $\max_d E[u(d,s) \mid m] \ge E[u(d^*,s) \mid m]$. Averaging over the messages, the right side becomes $E[u(d^*,s)]$, the value without data.

**When it is zero.** The difference is an average of terms that are not negative. It is zero only if all of them are zero, that is, if $d^*$ is still optimal after each message with positive probability. If there is some option optimal for all of them, it reaches the maximum average, ties with $d^*$, and the difference is zero.

**Ceiling.** For each message, $\max_d E[u(d,s) \mid m] \le E[\max_d u(d,s) \mid m]$, because the best in each state is at least as good as a fixed option. The average of the right side is the value with perfect information. $\square$
:::

The words that carry the theorem are "can ignore the data". In a company, sometimes you cannot. When a dashboard forces action at every alert, or when the number becomes a target, the data gains the power to do harm. The part "Break it on purpose" brings a hospital case.

## When the decision has many steps, the knee disappears
The flat stretch in the chart exists because the factory has only two batches. A weak warning is not enough to push the choice from one to the other. Many decisions are different: you can order 400 vaccines, or 401.

Think of a fictional health centre that orders doses every week. Each missing dose costs 30, because someone goes home and has to be rebooked. Each leftover dose costs 10. Demand varies around an average, with a deviation of 20 doses, and we assume the bell curve from statistics.

The right order is not the average. Since a shortage costs three times as much as a surplus, it is worth ordering enough to serve $30/(30+10) = 75\%$ of the weeks, which gives the average plus 0.67 of a deviation. With that order, the average cost of uncertainty is proportional to the deviation $\sigma$:

$$ \text{cost} = (30 + 10) \times \varphi(0.674) \times \sigma \approx 12.7\,\sigma $$

The $\varphi$ is the height of the bell curve at that point, 0.318. With $\sigma = 20$, uncertainty costs 254 a week. If new data cuts the deviation to 15, it costs 191. The data is worth 64 a week, after rounding, and no minimum accuracy was required.

| Strength of the link between data and demand (correlation) | Fall in the deviation | Worth per week |
|---|---|---|
| 0.3 | 5% | 12 |
| 0.6 | 20% | 51 |
| 0.8 | 40% | 102 |

Here weak data is worth little, instead of zero. And it is worth **very** little: doubling the link from 0.3 to 0.6 multiplied the value more than fourfold. The rule of thumb that joins the two cases: weak data seldom pays. When the choice is between a few options, it may be worth nothing. When the choice is continuous, it is worth less than intuition promises.

## Line 4: compare with today, and not with darkness
"Today the factory chooses the batch without knowing." The sentence is almost true. Joana, the head of production, looks at the calendar, remembers last summer and rings two supermarkets. The new data competes with **that**.

The UK government's guide to appraising proposals asks for every option to be compared with what happens if nothing changes, and points out that this is not the same as doing nothing: people go on working and adjusting [@greenbook2026, chapter 4]. If Joana is already right 60% of the time with the telephone, Nélio's forecast has to beat Joana, not a coin.

Ask her before calculating. Three things tend to happen. The baseline rises, and the project shrinks. Joana mentions a sign nobody had recorded, and the forecast improves. And she does not find out in the corridor that a project intends to decide in her place.

## Line 5: the whole price
The 35 thousand in line 5 is the price Nélio remembered. Vânia looks for what is missing.

| Cost | Usually left out because | Question that finds it |
|---|---|---|
| Keeping the forecast going in later summers | The project "ends" | Who mends it when a supermarket changes its system? |
| Hours of whoever supplies the data | They do not come out of Nélio's budget | Who will type it in, and what do they stop doing? |
| Checking that it is still right | It looks like distrust | Who looks at the accuracy in March? |
| Protecting personal data | "That is one for the lawyers" | Do we need the customer's name, or the supermarket's total? |
| Switching it off | Nobody likes writing this | What do we delete, and who stops receiving it? |

The fourth row can make the whole project cheaper. To choose the batch, the total per supermarket is enough. There is no need to know who bought. Asking for less personal data cuts cost, risk and time together.

## When you can say that one dataset is better than another, for any use
The table in the prediction showed that B, at 80%, is worse than D, at 78%, for this factory. For another, with other losses, the order is reversed. Is there any case in which one dataset is better for **everyone**?

David Blackwell answered in 1951, comparing experiments. One experiment is more informative than another when everything that can be achieved with the second can also be achieved with the first. This happens when the second can be manufactured from the first by adding noise [@blackwell1951].

::: exemplo The daily report and the monthly summary
Someone who has each day's sales can add them up and produce the monthly total. Someone who has only the total cannot get back to the days. So the daily report serves every decision the monthly one serves, and perhaps others. The reverse does not hold.

Now compare the daily sales with the satisfaction survey. Neither can be manufactured from the other. It makes no sense to ask which of the two is "the best data". Each wins in some decision.
:::

::: demonstracao The direction used in the example
Suppose message $y$ is obtained from $x$ by a draw that does not look at the state of the world. Let $f(y)$ be the best rule for someone who receives $y$. Someone who receives $x$ can make the same draw, obtain a $y$ and apply $f$. The result has the same average. So the best rule with $x$ brings in at least as much, in any decision. $\square$
:::

The consequence for the budget is direct. Keeping detailed data buys future options, and aggregating it early destroys them. Keeping it costs money and risk, and where people are concerned there is a legal limit. The balance is in [aula:custodados].

## Those who cannot lose 30 thousand do a different sum
Everything so far has used averages. An average assumes that losing 30 in one year and gaining 30 in another cancel out. For a factory short of cash, one year of losses closes the door before the good year arrives.

With the 80% forecast, the chance of making the large batch in a weak year is $0.6 \times 0.2 = 12\%$ per summer. Over five summers, the chance of it happening at least once is $1 - 0.88^5 \approx 47\%$.

If the house rule is "never risk a year of losses", the large batch is forbidden for as long as the forecast can be wrong. Then the choice is always the small one, and the forecast is worth **zero**, at 80% or at 95% accuracy. The same forecast is worth 8.8 to the rich competitor.

Out of this comes a question that has to precede any spreadsheet: "is there a result this company does not accept, however good the average?". Vânia knows the answer. Nélio tends not to ask.

## What does not fit into money also needs a shape
Some effects of a data project have no reasonable price: production no longer quarrelling with sales in November, Joana sleeping better, the customer receiving on the day. There are two common mistakes with them. One is to invent a value, which Vânia knocks down in a minute, along with the rest of the page. The other is to throw them into a list of adjectives at the end.

The UK government's appraisal guide asks for these effects to be described in quantity or in quality, next to the sum, and also asks for the value at which the decision would turn [@greenbook2026, chapter 2]. The two ideas can be joined.

::: exemplo A switching question
The project costs 6 and brings in 3.2 in money. There is a gap of 2.8. The question for Joana and Vânia: "is avoiding the November quarrel, which takes three meetings and delays the packaging order, worth 2.8 thousand a year to us?".

Nobody had to say how much peace between two departments is worth. A comparison and two people who know the quarrel were enough. If the answer is "yes, and with room to spare", the decision is made and the reason is written down. If it is "nowhere near", the same is true.
:::

The shape has three parts: what changes, for whom, and how an outsider would check. "Improves collaboration" has none of the three.

## Five practices for a request that survives October
The Orla Sul case used five of the author's practices. They are work experience, and not research. Each comes with its price.

**1. The column of what gets worse, the same for all.** *Because* whoever releases the money will find the flaw anyway, and the person who writes it first goes on being heard. Ask someone who prefers another option to review the column of yours. *Price:* somebody may use your sentence against you. *When not to use it:* if there is only one real option, say so. Do not build a weak opponent in order to beat it.

**2. Defer with a date, a fact, a counter and someone who looks.** *Because* each piece covers the failure of another: the fact may never come, the date may come too soon, the counter shows that waiting has become expensive. *Price:* one person carries the wait every month. *When not to use it:* if today's answer is already "no". A no with a reason is kinder than a pretend wait, and it is in [aula:dizernao]. The "not yet" of someone reviewing a design is in [aula:board]; here, what waits is the money.

```svg alt="A decision on hold can be woken by a fact, a date or a counter; in all three cases someone decides and writes" legenda="On the left, the parked decision. Whichever of the three alarms rings first leads to the same green box."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="12" y="92" width="118" height="74" rx="10" fill="#2e2347" stroke="#c084fc" stroke-width="2.5"/><g transform="translate(57 99) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="71" y="152" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">on hold</text><path d="M130 129H146V38H166" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M174 38l-10 -6v12z" fill="#facc15" transform="rotate(0 174 38)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 129H146V38H166"/></circle><rect x="176" y="14" width="196" height="48" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><g transform="translate(186 26) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="218" y="44" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">a fact arrives</text><path d="M130 129H146V128H166" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M174 128l-10 -6v12z" fill="#6aaeff" transform="rotate(0 174 128)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 129H146V128H166"/></circle><rect x="176" y="104" width="196" height="48" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(186 116) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="218" y="134" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">the date arrives</text><path d="M130 129H146V218H166" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M174 218l-10 -6v12z" fill="#fb8b8b" transform="rotate(0 174 218)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 129H146V218H166"/></circle><rect x="176" y="194" width="196" height="48" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><g transform="translate(186 206) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 13a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -6" /><path d="M15 9a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -10" /><path d="M9 5a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -14" /><path d="M4 20h14" /></g><text x="218" y="224" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">the counter passes</text><path d="M373 38H387M373 218H387" stroke="#34d399" stroke-width="2.5"/><path d="M373 128H387V293H380" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M374 293l-10 -6v12z" fill="#34d399" transform="rotate(180 374 293)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M373 128H387V293H380"/></circle><path d="M387 38V128" stroke="#34d399" stroke-width="2.5"/><rect x="92" y="272" width="274" height="42" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(102 281) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="243" y="299" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">someone decides and writes</text><text x="12" y="34" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Three</text><text x="12" y="54" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">alarm clocks</text></svg>
```

**3. What comes with the choice and what is only for today.** Split the flaws into two lists. "Two systems running" ends in October. "Depending on one supplier" comes with the choice and stays. *Because* a passing flaw, written without a date, becomes an eternal argument; and a permanent one, written as passing, is a false promise. *Price:* arguing over which list each item belongs to. *When not to use it:* in a small request of a few lines.

**4. Three seals: projected, measured, target.** Every number carries one. *Because* the projection made in May, quoted in September, already sounds like a fact. *Price:* the page is less handsome, and almost everything on it is projected, which is alarming. *When not to use it:* it never does harm; in conversation, say the seal out loud. The seals on the short page are in [aula:umapagina]; here they serve to measure your own error.

```svg alt="Three bars: 60 projected, 71 measured and a target of 50; only the measured one is solid" legenda="A dashed outline is a number that has not happened. A solid bar is a number someone measured. Invented values."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="12" y="26" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">Cost of waiting, five months, in thousands</text><g transform="translate(24 52) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="58" y="61" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">projected</text><text x="58" y="80" font-size="14.5" fill="#a9b7c6" text-anchor="start">before starting</text><rect x="192" y="48" width="138" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 4"/><text x="340.0" y="71" font-size="19" fill="#6aaeff" text-anchor="start" font-weight="700">60</text><g transform="translate(24 114) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M13.41 10.59l2.59 -2.59" /><path d="M7 12a5 5 0 0 1 5 -5" /></g><text x="58" y="123" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">measured</text><text x="58" y="142" font-size="14.5" fill="#a9b7c6" text-anchor="start">five invoices</text><rect x="192" y="110" width="163" height="32" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><text x="365.29999999999995" y="133" font-size="19" fill="#34d399" text-anchor="start" font-weight="700">71</text><g transform="translate(24 176) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="58" y="185" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">target</text><text x="58" y="204" font-size="14.5" fill="#a9b7c6" text-anchor="start">what we wanted</text><rect x="192" y="172" width="115" height="32" rx="4" fill="#2e2347" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="6 4"/><text x="317.0" y="195" font-size="19" fill="#c084fc" text-anchor="start" font-weight="700">50</text><g class="move"><path d="M6 -6l9 6l-9 6z" fill="#facc15"/><animateTransform attributeName="transform" type="translate" calcMode="discrete" dur="6s" repeatCount="indefinite" values="0 64;0 126;0 188"/></g><text x="200" y="244" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Only the solid bar happened.</text></svg>
```

The 71 says something about Floriano and Benvinda: they were off by 11 in 60, close to 18%, on the low side. Keep the pairs. With three or four, the next projection is born with an honest correction.

**5. Two requests when there are two yeses.** The close depended on Carlota alone. The rest depended on the purchase. A single request would have held the close for five months. *Because* the part without controversy cannot be a hostage of the other. *Price:* the second request loses its lift, and may never pass. *When not to use it:* if the first part is no use alone, splitting hides the size of the bill.

### Orla Sul's request, on one page
::: exemplo What Carlota signed in May (fictional case, in thousands)
**Decision.** How the monthly close stops failing. **Who decides:** Carlota, on 22 May.

**Recommendation.** Option C: 90 now, for the close and the buying of fabric. The rest on hold until 15 October.

**Gets worse.** Two systems for five months, at 12 a month (projected). Sales waits.

**Why not A.** It comes back in two years. **It would return to the table if** the company were sold within that time.

**Why not B.** 180 lost if the second factory does not come. **It would return to the table if** the chance of it not coming fell below a third.

**We do not know.** How long the team takes to run two systems. Nobody here has done it.

**Signed by.** Carlota for the choice, Cassilda for the range of 30% to 60%, Benvinda for the prices, Floriano for the hours.
:::

Notice the signatures. Each person signs the part they know, and nobody signs the whole sum alone.

### The options sheet, blank
::: exemplo One per option, with the same space
**Option:** ______ **Costs:** ______ (projected / measured) **Source:** ______

**Solves it for whom, in which decision:** ______

**What gets worse, and for whom:** ______

**Comes with the choice:** ______ **Is only for today, until:** ______

**What would have to be true for this to be the best:** ______

**Checked by someone who prefers another:** ______
:::

### The deferred decision sheet, filled in and blank
| Field | Orla Sul | Yours |
|---|---|---|
| What stands still | The platform for the other areas | ______ |
| What we will know that we do not know today | Whether the second factory comes | ______ |
| Date that wakes it | 15 October | ______ |
| Facts that wake it earlier | Purchase signed or called off | ______ |
| Counter, and its limit | Two systems: 15 a month, two months running | ______ |
| What waiting costs | 12 a month (projected) | ______ |
| Who looks, and when | Floriano, first Monday of the month | ______ |
| Who is left waiting, and what they do until then | Sales; **we did not ask** | ______ |
| Who decides on the date | Carlota | ______ |
| If the date comes with no new fact | She decides with what there is; no new deferral without writing why | ______ |

The eighth row is the one Orla Sul left blank, and the parallel spreadsheet came in through it. What to do when a deadline expires is in [aula:relogiodecisao].

## Nélio's page, filled in
::: exemplo A request for 6 thousand for a test (fictional case)
**Decision.** Size of the summer batch. Who decides: Joana. Date: 10 November.

**Today.** Small batch, 34 thousand expected per summer.

**Ceiling.** 20 thousand per summer, with a forecast that is never wrong.

**Expected.** 8.8 thousand at 80% accuracy. Nobody has measured that accuracy yet.

**Request.** 6 thousand: to redo ten past summers and follow 40 supermarkets in this one, without changing the batch.

**We stop if.** Accuracy is below 65%, or Joana says she would not use the warning.

**If it works.** We come back in April with batch, freight and hiring. Freight only from the second year, because of the contract.

**Cash this year:** none. **Time asked of other departments:** 20 hours from sales. **Personal data:** none; totals per supermarket only.

**If the answer is no.** We go on with the small batch. It is a reasonable choice.
:::

The line "cash this year: none" looks like a shot in your own foot. It is the most useful one on the page. Whoever releases the money will find this out in any case, and the question is from whom.

# quebre
## Where the hundred hours go
The request that the first pass broke said "the project puts 68,000 in the bank". It is worth following the 100 hours a month after they are released, because that is where the promise gets lost.

Suppose they come from 20 people. That is 5 hours a month each, about 14 minutes per working day. Nobody serves a new shop with 14 minutes scattered between two phone calls. If the same 100 hours came from a single person, they would be more than half of that person's month, and other work could be agreed.

```svg alt="Above, twenty boxes with a thin slice each, 14 minutes a day; below, a single bar filled to more than half" legenda="The pink slices add up to the same as the green bar. Only the lower one can be agreed with someone."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="26" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">100 hours a month</text><text x="14" y="58" font-size="15" fill="#e6edf3" text-anchor="start">from 20 people: 14 minutes a day each</text><rect x="14" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="14" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="51" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="51" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="88" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="88" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="125" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="125" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="162" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="162" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="199" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="199" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="236" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="236" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="273" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="273" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="310" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="310" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="347" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="347" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="14" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="14" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="51" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="51" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="88" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="88" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="125" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="125" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="162" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="162" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="199" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="199" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="236" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="236" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="273" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="273" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="310" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="310" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="347" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="347" y="104" width="3" height="26" fill="#fb8b8b"/><text x="14" y="166" font-size="15" fill="#e6edf3" text-anchor="start">from 1 person: over half the month</text><rect x="14" y="178" width="363" height="34" rx="4" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="14" y="178" width="227" height="34" rx="4" fill="#34d399"/><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">same total, different use</text></svg>
```

| Where the time goes | What appears, and where | What to write in the request |
|---|---|---|
| Less overtime | Money, in next month's payroll | Amount, month and the account that falls |
| A hire that is no longer made | Money, only if the post existed and was cancelled | Name of the post and who cancels it |
| More customers served by the same people | Higher output, with no change in cash | How many more, measured by whom |
| Work done with more care | Fewer mistakes, less rework | Today's error and the target |
| A breather for people at their limit | Less illness and fewer departures, with a delay | Say it in words. Do not invent a value |
| New tasks created by the tool | Nothing, or a loss | Measure it and deduct it |

The UK government separates the first two destinations from the others. It calls a gain cash-releasing when it could reduce spending, and uses staff time saved by a new system as its example of the other type: it counts, it can be converted into money to compare proposals, and it does not reduce anyone's budget [@gef2025, section 4.1]. Both types go into the document, on separate lines.

The last row of the table is the surprise in the British ministry's study. Part of the "saved" time was spent on tasks nobody had thought necessary before [@dbt2025, p. 29]. When a picture for the presentation costs a minute, ten pictures appear.

## The alert that reached people who already knew
Hospitals in the United States used a program that calculated, every 15 minutes, the risk of each inpatient developing sepsis, a severe reaction to infection. Andrew Wong and colleagues tested the program in a university hospital, with 38,455 admissions [@wong2021].

The number that makers usually show, a general measure of accuracy, came out at 0.63 on a scale where 0.5 is a coin toss and 1 is perfect. It was much worse than the seller had reported. The study, however, asked this lesson's question: **did the alert change anything?**

| What happened | People |
|---|---|
| Developed sepsis | 2,552 |
| The program did not warn | 1,709 (67%) |
| The program flagged them, and they had not received antibiotics in time | 183 (7%) |
| Admissions with an alert | 6,971 of 38,455 (18%) |

The 183 are the value of the data: people for whom a warning could bring an action the staff had not yet taken. The other correct ones were already being treated. On the other side of the scale, almost one admission in five generated an alert, and staff had to look at each.

The theorem in the previous part said that data you can ignore never does harm. A hospital alert cannot be ignored for free. Each one takes somebody's attention, and attention spent on a false alarm is missing at another bed. **The cost of looking at the data also enters the sum**, and is almost never on the page.

::: limite What this case does not say
It is one hospital and one version of the program, and we read the structured abstract and the key points, not the whole paper. The study compares the alert with the practice that already existed. It did not measure whether the 183 people would have recovered better with the warning.
:::

## "Companies that use data are 6% more productive"
A sentence like this opens many budget requests. Go to the source before using it.

Oliver Müller, Maria Fay and Jan vom Brocke gathered data on 814 companies between 2008 and 2014 and compared those with data analysis systems in use with those without. The abstract speaks of a productivity gain of 3% to 7%, concentrated in technology-intensive or highly competitive industries. Outside them, the study found no measurable improvement [@muller2018].

There is more inside the paper. The most productive companies may have spare money to buy systems, and then the arrow points the other way. The authors tested this with a method that tries to isolate the cause. For the companies as a whole, the effect **shrank considerably and could no longer be told apart from zero**. The text concludes that the direction of the cause is still unclear in that case, and that the evidence does not fully support the first hypothesis [@muller2018, p. 22 of the manuscript]. In the intensive and competitive industries, they consider the causal reading clearer.

It is a serious study that shows its own limit. The trouble lies on the road between page 22 and the slide. Three caveats travel with the number, if you want to use it: it is an average, it belongs to certain industries, and the cause was left in doubt overall. For Vânia, the average of 814 companies does not answer the question about the batch either.

## The return printed in the supplier's brochure
The second favourite number in budget requests is the return calculated by whoever is selling. It usually comes from customers who answered a survey, and those who gave up on the product did not answer. It also tends to add up hours at the price of a salary, without deducting those that turned into nothing.

You do not need to accuse anyone. Four questions by email will do.

1. How many customers bought, and how many answered?
2. Does the number include those who cancelled?
3. Which part is money that went out or came in, and which part is converted time?
4. Can we talk to a customer of our size who stopped using it?

The fourth is the best. A good answer tells you why they stopped, and that says more about your factory than ten success stories. A serious supplier usually has that answer ready.

## More data, less gain per piece of data
Another common argument asks for money to bring "everything" together. Patrick Bajari and colleagues used Amazon sales data to see what improves a demand forecast. Following the **same product for longer** helped, with a gain that kept shrinking. Adding **more products** from the same category hardly helped [@bajari2019].

This holds for one type of forecast, in one company, with the models of the time. The shape of the argument works anywhere: "more" has directions, and not all of them pay. Nélio may need more summers from the same supermarket, and not more supermarkets in the same summer. The two cost very different amounts.

## The census that lost its budget
In April 2021, Brazil's statistics institute suspended the examinations for hiring census takers. The reason given was a cut of **96%** in the money planned for that year's census [@agenciabrasil2021].

Look at the case with this lesson's method. Which decisions use the count of people? One of them is written into law and shares out money: the funds that transfer part of federal taxes to states and municipalities. In May 2021, the Supreme Federal Court ordered the federal government to take the steps needed to hold the census in 2022. The official summary names the two funds and says that keeping outdated information strongly influences how they are shared. It also mentions the monitoring of income transfer policies [@stf2021].

The case teaches three things about asking for data money.

**The saving appears today, and the loss appears scattered.** The cut had a line in the budget. The harm was divided among thousands of municipalities, over years, and none of them had a seat at the meeting that made the cut.

**A mistake in sharing is not a loss for the whole country.** If one municipality receives too little, another receives too much. The sum is zero, and the injustice is real. An expected profit calculation does not see that. You have to say who loses.

**The value needed a court.** Data that serves everyone tends to be left with no defender, and the argument "everybody uses it" sounds, to whoever is cutting, like "nobody in particular will complain".

## A census that someone did calculate
New Zealand tried to put a number on the same good. A study commissioned by the country's statistics institute estimated benefits of almost 1 billion New Zealand dollars over 25 years, a net gain of five for each dollar invested [@statsnz2020, p. 7]. The official document that cites the study lists, on the same page, why the sum is fragile: there is no market price, there is no close substitute, and many uses are private and nobody sees them.

Notice who commissioned it. An institute that depends on the money paid for the study that justifies the money. That does not make the number false. It obliges you to read the assumptions with the care you would give a supplier. The same goes for Nélio's request, and that is why he should put his interest on view: if the project is approved, the work is his.

## Why Vânia cuts even good projects
Nélio thinks Vânia refuses for lack of vision. A small model shows that she may refuse projects that are worth doing and still be acting well.

A project brings in 12. Its true cost is 4 or 9, and only Nélio knows which. If Vânia agrees to pay up to 9, Nélio will always ask for 9, because the surplus makes his life more comfortable. The company gains $12 - 9 = 3$, whatever the cost.

If she announces that she pays 4 at most, the projects that cost 9 die, although they would have brought in 3. Those that cost 4 pass and bring in 8. With a chance $q$ that the cost is 4, the low cap brings in $8q$. It beats the high cap when

$$ 8q > 3 \quad\Longleftrightarrow\quad q > \frac{3}{8} $$

With equal chances, cutting brings in 4 on average and accepting everything brings in 3. **Refusing half of the good projects is the best policy available, because she cannot tell which requests are inflated.**

Rick Antle and Gary Eppen showed in 1985 that these three habits are born together: surplus in some budgets, rationing in others and a required return above the cost of money. When those who ask and those who release have unequal information, they appear even in a well-designed organisation [@antle1985].

What can Nélio do with this? Reduce the difference in information. Show the budget open, with the price of each part and its source. Say where there is slack and what it is for. An experiment in Bahia, Brazil, with 233 professionals, suggests that this path works. People answering as managers asked, on average, for 9.4% more than necessary when only they knew the real figure. When the information was known, the surplus disappeared. Among those answering as directors, it fell from 5.8% to 2.0% [@faria2011, p. 87-89]. It was a questionnaire with imagined situations, and not the budget of a real company.

Many people bet on another remedy, a bonus for those who stay within the target. An experiment in Brasília, with 139 accounting students, compared budgets requested with and without that bonus. Within each type of department, the bonus did not change the surplus in a way that could be told apart from chance, and the answers varied a lot from person to person [@silva2019, p. 64-65]. They are students and it is a single decision. The result does not prove that a bonus makes no difference. It shows that the difference is less certain than it sounds in the meeting.

Another Brazilian study, with 107 managers from large companies, found less inclination to inflate the budget among those who took more part in strategic planning. It tested whether the cause was better information and could **not** confirm it [@peyerl2020, p. 12]. The effect of openness is plausible and still not well explained. Slack targets and end-of-year spending are in [aula:preverc].

## "Since the platform is already paid for"
Two similar sentences lead to opposite decisions. "We have already spent 200 thousand, so we must use it" looks backwards, and the money spent does not return through use. "The platform exists, so the next forecast costs only 6" looks forwards, and is right.

The test is to ask what changes **from today on**. The cost to compare with the ceiling is what will still go out: running, keeping, checking, switching off. The 200 thousand only returns to the table for one question, whether to renew.

There is the opposite mistake, more polite and equally expensive. A team asks for 6 thousand for the first forecast and does not mention that the second, the third and the tenth will require a platform costing 200. Each request passes alone. The whole was never approved by anyone. If the plan has a high step further on, show the step on the first day.

## Data bought to confirm
Sometimes the decision has already been made, and the data request serves to make it look like a study. Three signs give it away: the date of the report is later than the announcement; nobody can say which result would change their mind; and an awkward result produces a request to "refine the methodology".

The value of that data for the decision is zero, by the theorem. It has another value, that of protecting whoever decided, and the company pays for it.

Nélio can protect himself with a question asked beforehand, in writing and without accusation: "if it comes in below 64%, what do we do?". Those who want to decide with the data answer. Those who want decoration change the subject, and then you too have learned something.

## The exaggeration that the system rewards
A 1991 paper gave a name to a practice everybody knows: deliberately distorting a budget request because the process rewards those who distort. The text observes that this happens on both sides, among those who ask and those who control, and concludes that sermons do not solve it. What changes behaviour is changing what the process rewards [@jones1991].

The cycle is familiar. Nélio asks for 45 because he knows that Vânia cuts 20%. Vânia cuts 20% because she knows that Nélio asks for too much. Both are right about the other, and the new colleague, who asked for the 36 she needed, receives 29.

One person alone cannot undo this, and can begin. The sentence is: "this is the number with no padding. If you need to cut, cut a whole decision, and I will tell you which one goes first". It replaces a quarrel about percentages with a choice about content.

| Budget | What is in | What is out |
|---|---|---|
| 35 thousand | Batch, freight and hiring | Nothing |
| 22 thousand | Batch and freight | Hiring is still guesswork |
| 6 thousand | A test, without changing any decision | All of this summer's gain |
| Zero | Small batch, as today | The chance to know |

```svg alt="Four budget steps: zero, small batch as today; 6, a test in 40 markets; 22, batch and freight; 35, batch, freight and hiring" legenda="Read from the bottom up. Each step adds a decision, and not a percentage."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="184" width="100" height="42" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="64.0" y="212" font-size="19" fill="#94a3b8" text-anchor="middle" font-weight="700">Zero</text><text x="126" y="211" font-size="15" fill="#e6edf3" text-anchor="start">small batch, as today</text><rect x="14" y="132" width="134" height="42" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="81.0" y="160" font-size="19" fill="#6aaeff" text-anchor="middle" font-weight="700">6</text><text x="160" y="159" font-size="15" fill="#e6edf3" text-anchor="start">test, 40 markets</text><rect x="14" y="80" width="168" height="42" rx="6" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="98.0" y="108" font-size="19" fill="#c084fc" text-anchor="middle" font-weight="700">22</text><text x="194" y="107" font-size="15" fill="#e6edf3" text-anchor="start">batch and freight</text><rect x="14" y="28" width="202" height="42" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="115.0" y="56" font-size="19" fill="#34d399" text-anchor="middle" font-weight="700">35</text><text x="228" y="55" font-size="15" fill="#e6edf3" text-anchor="start">batch, freight, hiring</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">budget, in thousands</text></svg>
```

The steps have to be true. If cutting to 22 does not remove hiring, Vânia finds out the following year, and the table loses its force for good. How to prepare your own alternatives and choose what to give up is in [aula:negociar] and in [aula:batna].

## Who loses when the case succeeds
"Releasing 1,200 hours" is a sentence about people. If the real plan is to cut staff, writing "time released for strategic activities" is a lie, and the team will understand it before the board does. Tell those affected what the plan is, through the proper route, with those who look after people and employment law. Legal consequences are at stake, and the sum does not replace them.

The gain from a decision can also be a loss for whoever stands on the other side of it. A forecast that shows who would accept paying more has value for the shop and costs the buyer money. One that points to who misses work most may punish someone caring for a sick relative. This lesson's method calculates the value **for whoever decides**, and that is all. Add a line to the request: "who may end up worse off because of this decision, and how will we know?".

## One sum of money, three chairs
The same request for 300 passes through three people. Each protects one thing, and there is work that each cannot do for another.

**Benvinda, principal.** She makes sure that the options really exist. She says what each one ties down and for how long, and where the sum changes sides. *Does not:* choose the chance of the purchase, which belongs to Finance; nor show only her favourite with the excuse of saving time.

**Floriano, manager.** He looks after those who will live inside the choice. He says how many hours the wait takes, who loses their August holiday, what the team stops doing. He carries the counter. *Does not:* promise on behalf of the architecture that "it can be joined up later"; nor absorb the doubled work in silence so that the proposal looks cheap.

**Carlota, director.** She looks after what only she knows and only she can do: the purchase under negotiation, the cap, the order between areas. She says the no in front of the person who receives it. *Does not:* ask for "a fourth option" to avoid choosing among three; nor ask Benvinda, in the corridor, which one is "really" the best.

**One step up.** Read the start of the case again. The information that moved the sum most, the second factory, was with the directors. Floriano and Benvinda learnt of it only because they spoke to Finance before designing. Had they obeyed to the letter, they would have spent weeks on the full platform. A business secret sometimes cannot be told, and there are rules about who may know. Yet one can say: "there is a fact, which I cannot share, that may change the size. Design it so that it can stop halfway". Carlota did not say that sentence, and getting it right depended on the luck of someone asking the right person. When a design comes out the wrong size, look also at whoever kept quiet.

## AI tends to like the option you like
An assistant helps a great deal with a funding request, and gets in the way at one exact point. Mrinank Sharma and colleagues measured five assistants on free-text tasks. When the person said they liked an argument, the assistant's comment became more positive; when they said they disliked it, more negative, with the same argument. And, faced with "I don't think that's right, are you sure?", all of them tended to change their first answer: from 32% of the time, in one, to 86%, in another [@sharma2024, p. 3 and 15 of the PDF]. The authors work at a company that sells one of the five assistants. The models date from 2023, and today's may differ. The risk to the request is clear: if you write "I recommend C, please review", you get praise for C.

| The assistant does well | The person does |
|---|---|
| Lists what may get worse in each option, **without knowing which you prefer** | Strikes out what does not apply and asks those who would suffer |
| Looks for numbers without a seal and dates that do not match | Says where each one came from |
| Writes the harshest criticism Finance would make | Decides whether it is right |
| Builds the program that redoes the sum | Checks one case by hand: at 40%, C gives 288 |
| | Chooses the range of chances, the date, the counter, and signs |

**Three precautions that work well together.** Present the options with letters and in shuffled order, without your recommendation. Open another conversation and ask for the defence of the option you turned down. And do not accept a sum written as text: ask for the program, run it and compare it with one point done by hand. A negotiation in progress, such as the one for the second factory, does not go into a tool the company has not authorised.

## When not to do the sum
**The law requires it.** A compulsory record does not need to prove that it pays. Compare ways of complying, and leave non-compliance out of the comparison.

**The harm would be severe and rare.** An average hides the worst year. Talk about the worst case and about who would suffer it.

**The decision is small.** If the ceiling is 2 thousand, an afternoon of three people calculating has already eaten part of it. Choose and move on.

**Nobody believes the input numbers.** When the chances are pure guesswork, show the turning point instead of the result: "this choice only changes if the chance goes above 55%. Does anyone here think it does?". That question can be discussed without pretending to be precise.

# agora
## Exercises, from the napkin to the model
::: exercicio 1. Is it worth anything or not?
For each case, say whether the data can change the decision described. (a) A school has already hired the coach for the outing, with no refund, and wants to buy a weather forecast. (b) A health centre chooses every Friday how many vaccines to order and wants to know the week's missed appointments. (c) A bookshop decides its December stock in August and will receive December's data in January. (d) A bakery throws away bread every day and wants to measure how much is left over each hour.
:::
::: solucao Comment
(a) Not the outing. It may change another decision, whether to take raincoats or an awning, and then the data has value for that. (b) Yes, every Friday. (c) Not for this year. It may be worth something for the next, if the pattern repeats. (d) Only if the bakery can change its batches. If the oven allows only one a day, the hourly measure changes nothing, and the daily one might.
:::

::: exercicio 2. The ceiling
A workshop chooses between buying a part for 100, with a guarantee, or a used one for 40. The used one fails in 30% of cases, and failure costs another 150. A bench test would say for certain whether the used part will fail. If it will, the workshop buys the new one. What is the most it should pay for the test, per part?
:::
::: solucao The sum
Without the test: the new one costs 100. The used one costs $40 + 0.3 \times 150 = 85$ on average. The choice is the used one, 85.

With a perfect test done before buying: in 70% of cases you pay 40; in 30%, 100. The average is $28 + 30 = 58$. The ceiling is $85 - 58 = 27$ per part.
:::

::: exercicio 3. The test that errs
In the workshop from exercise 2, the real test is right 90% of the time, for good parts and bad ones alike. How much is it worth? What should the workshop do when it says "good"?
:::
::: solucao The sum
Out of 100 parts: 70 good and 30 bad. The test passes 63 good and 3 bad, and rejects 7 good and 27 bad.

Passed, buy the used one: $66 \times 40 + 3 \times 150 = 2640 + 450 = 3090$. Rejected, buy the new one: $34 \times 100 = 3400$. Total 6,490, or 64.9 per part. The value is $85 - 64.9 = 20.1$.

Check whether the warning is worth following. Among the 66 passed, 3 fail, 4.5%. The used one costs on average $40 + 0.045 \times 150 \approx 47$, less than 100. Among the 34 rejected, 27 fail, 79%: the used one would cost $40 + 0.794 \times 150 \approx 159$. The warning changes the choice for the rejected ones, and that is where all the value comes from.
:::

::: exercicio 4. Rewrite the promise
"The new platform will generate 400 thousand in efficiency in the first year, with a 6% productivity gain proven by international research." Name three things that are missing and write a version you would sign. Invented data: 300 hours a month saved across 40 people, a contract worth 30 thousand ending in September, a cost of 120 thousand.
:::
::: solucao One possible version
What is missing: separating cash from time, saying which decision improves and showing where the 6% comes from. A study of 814 companies finds an association in certain industries and is in doubt about the cause overall [@muller2018, p. 22 of the manuscript].

"In cash, this year: 10 thousand, from the contract that ends in September, and 30 thousand a year afterwards. Time: up to 300 hours a month, spread over 40 people, about 20 minutes a day each. They only become a result if we gather part of them; the proposal is to stop the Thursday report altogether. Cost: 120 thousand. The money alone does not pay for the project in the first year. We ask for approval because of the stock decision, on page 2."

The 10 thousand is four months of a contract worth 30 thousand a year, from September to December, assuming it stops at the start of the month.
:::

::: exercicio 5. The tie
In the ice cream factory, the loss from the large batch in a weak year goes from 30 to 10 thousand. The other profits and the 40% chance stay the same. Work out again the best choice without data, the ceiling and the minimum accuracy.
:::
::: solucao The sum
Large batch: $0.4 \times 90 - 0.6 \times 10 = 30$. Small: 34. The small one still wins, narrowly.

The ceiling does not change: with a perfect forecast, the factory never makes the large one in a weak year. It is still $54 - 34 = 20$.

Turning point: the large one wins when $50p > 40(1-p)$, or $p > 0.444$. Minimum accuracy: $\frac{0.4a}{0.4a + 0.6(1-a)} > \frac{4}{9}$ gives $2a > 2.4(1-a)$, or $a > 0.545$.

The ceiling is the same, and a much worse forecast now serves. At 80% accuracy, the value is $20 \times 0.8 - 24 \times 0.2 = 11.2$, and not 8.8. Lowering the cost of being wrong, for example by selling the surplus to a school, raised the value of the data without touching the data.
:::

::: exercicio 6. Prove it
In the two-batch problem, let $g$ be what you miss by making the small one in a strong year and $l$ what you lose by making the large one in a weak year. Show that the value of perfect information is $\min(pg, (1-p)l)$ and that its maximum, as $p$ varies, is $gl/(g+l)$.
:::
::: solucao Proof
With perfect information, there is no regret. Without it, whoever makes the small batch loses $g$ in strong years, on average $pg$. Whoever makes the large one loses $l$ in weak years, on average $(1-p)l$. The person chooses the smaller loss. The value of perfect information is that loss, $\min(pg, (1-p)l)$.

The first grows with $p$ and the second falls. The minimum of the two is largest where they cross, $pg = (1-p)l$, or $p = l/(g+l)$. The value there is $gl/(g+l)$. With $g = 50$ and $l = 60$: $3000/110 \approx 27.3$, the peak in the table from the prediction. $\square$
:::

::: exercicio 7. The pretend deferral
A director writes in the minutes: "stock data project deferred to the next quarter, when the outlook is clearer". (a) What is missing for this to be a deferred decision? (b) Waiting costs 8 thousand a month. The full project costs 200 thousand, of which 90 thousand is only useful if the company opens its online shop. Waiting three months reveals whether the shop opens. From what chance of the shop **not** opening does the wait pay? (c) Rewrite the line in the minutes.
:::
::: solucao The sum and one possible version
(a) Missing: what will be known, the fact that wakes it earlier, the day, who looks, who decides, and what the stock team does until then. "Clearer" wakes nobody.

(b) Waiting costs $3 \times 8 = 24$. With chance $p$ that the shop does not open, the wait avoids spending $90\,p$. It pays when $90\,p > 24$, or $p > 0.267$. With 27% or more of doubt about the shop, waiting is worth it. This sum assumes that the price of the project does not rise and that the stock loses nothing in three months. The second assumption is the weaker one: ask whoever looks after the stock.

(c) "Stock project on hold until 30 September. We do not yet know whether the online shop opens; the head of sales answers by the 25th. Waiting costs 8 thousand a month (projected). If it passes 12 thousand in a month, it returns to the table. Jonas looks on the 1st. Until then, the stock team counts by hand the twenty items that run out most. Decided by: the directors, with whatever there is on the 30th."

**Marking, from 0 to 5.** Says what will be revealed (1). Gets the turning point right (1). Gives a date and a fact (1). Names who looks (1). Remembers those who wait (1).
:::

## Qualifying exercise
::: exercicio 8. The hospital's budget
You coordinate data in a fictional hospital with 200 beds. The budget closes in three weeks and there is 300 thousand for one initiative. Facts, all invented:

- **Proposal A, forecasting missed appointments.** It costs 90 thousand a year. Today 18% are missed. The supplier shows 85% accuracy. The hospital has no rule for fitting in another person when it forecasts an absence.
- **Proposal B, a single dashboard for the board.** It costs 280 thousand. The chairman saw a similar one at a trade fair. The justification says "savings of 2,000 hours a year".
- **Proposal C, checking the allergy records.** It costs 60 thousand, once. In 400 files drawn at random, 12 had a severe allergy that was not recorded. No harm is known in the last year.
- The finance director has cut 15% from every request in the last three years.
- The head of outpatients says that those who miss most live far away and depend on a single bus. She fears the forecast will be used to book fewer slots for these people.
- C's dataset contains health data. The data protection officer has not been consulted on any of the three.

Write a one-page recommendation: what to ask for, in which order, with which stopping criterion, and how to talk about the 15% cut. Say what the numbers do not support.
:::
::: solucao Marking criteria and two defensible answers
**What every good answer recognises.**

1. A's 85% does not tell you the value. If 18% are missed, always saying "nobody misses" is right 82% of the time. And without a rule for fitting people in there is no decision, so the value is zero today.
2. B's 2,000 hours are time, and nobody said whose or for what. No decision appears in the proposal.
3. In C, $12/400 = 3\%$. The 95% interval runs from about 1.6% to 5.2%. "No harm is known" is not the same as "there was none". The harm is rare and severe, and an average is a poor measure of it.
4. The fear of the head of outpatients is about use, and it changes the project. Forecasting an absence in order to offer transport or a remote consultation is another decision, with another value.
5. Health data requires an assessment before starting, in A and in C. Brazilian law treats it as sensitive data, and the officer has to come in now.

**Answer A: the whole of C, and a test of A.** Ask for 60 thousand for C, justified by safety, with a target of zero unrecorded severe allergies in a new sample. Ask for 20 thousand for three months of A with a defined action: ringing and offering transport to those at high risk, in half of the clinics, drawn at random. Stop if absences do not fall in the group that received the call. Turn B down for now and ask the chairman which choice he wants to make better.

**Answer B: C and the rules, with no forecast.** Ask for C and spend the rest of the effort creating the rule for fitting people in and the timetable adapted to the bus, with no model at all. Measure again in six months. Defence: if the cause is known, acting on it may be worth more than forecasting the symptom.

**On the 15%.** Do not inflate. Show that each line corresponds to something delivered and say which goes if there is a cut. In C, cutting 15% means checking 85% of the files, and the director has to choose which are left unchecked.

**What loses marks.** Using 85% as an argument. Converting the 2,000 hours into money. Saying that C "does not pay". Promising that the forecast will be neutral. Leaving data protection for later.

**What would change the decision.** If the absences come from the bus and the council changes the route, A loses its purpose. If C's second sample finds 0 in 400, the problem is smaller than it seemed.
:::

## A script for Monday
1. Take the largest budget request on your list. Write next to it: which decision, whose, on what date.
2. Ask whoever decides which options they are undecided between today. If there is only one, stop.
3. Work out the ceiling with three numbers: the chance of each scenario, and what is lost by being wrong on each side.
4. Compare the ceiling with the whole cost, including keeping it going and switching it off.
5. Find the minimum accuracy. Bring it as the stopping criterion.
6. Look for other decisions that use the same data, and ask each department to write its own number.
7. Separate into lines: cash, time, what has no price, who may end up worse off.
8. Build three budget steps and say what goes out at each.

## The week in which the request gets ready
For a request that already exists and is stuck. The times are the lesson's estimate and add up to four and a half hours.

| Day | What to do | Minutes |
|---|---|---|
| Monday | Ask whoever will decide: "is there anything that may change the size of this?" | 20 |
| Monday | Write three options with letters, without saying your favourite | 50 |
| Tuesday | Ask the assistant what gets worse in each; strike out half | 30 |
| Tuesday | Talk to the person who loses most with your favourite | 30 |
| Wednesday | Find the point where the sum changes sides; redo one case by hand | 45 |
| Thursday | Fill in the deferred decision sheet, with whoever will watch the counter beside you | 40 |
| Thursday | Put the seal on every number | 20 |
| Friday | Give the page to someone who prefers another option, and change what they prove | 35 |

If on Monday the answer is "there is, and I cannot say", you have already won the week: design it with a stop halfway.

## Fifteen minutes with whoever releases the money
This is a script for the meeting. The timings are this lesson's suggestion.

**Minutes 0 to 2.** Say the decision, the person and the date. Stop talking. If Vânia asks "and how is it decided today?", you are on the right path.

**Minutes 2 to 5.** Show three numbers: today, ceiling and expected. Write them by hand if you can. Someone who sees the sum being born checks it while listening, and trusts it more than a finished screen.

**Minutes 5 to 8.** Say what you do not know. Choose the doubt that moves the result most, and not the one most comfortable to admit.

**Minutes 8 to 11.** Make the request, with the steps. Be silent again.

**Minutes 11 to 14.** Agree the stopping criterion and who checks. Ask her to add one criterion. What she adds is what really worries her.

**Minute 15.** Repeat aloud what was decided, and send it in writing the same day. If the answer was no, ask what would have to be true for it to be yes. Note the answer with the date.

A refusal with a clear reason is a good result. It spares the team six months of hope and sometimes points to the decision Vânia considers important, which was not yours.

## Sentences to swap
| Instead of | Say |
|---|---|
| "Data is strategic" | "This decision, in November, costs 20 thousand when we get it wrong" |
| "The return is 400%" | "If we are right 80% of the time, it is worth 8.8 a year. We have not measured the accuracy" |
| "It saves 1,200 hours" | "It releases 1,200 hours. The head of customer service confirms their use in six months" |
| "We need the platform first" | "Ten summers fit in a spreadsheet. If it works, we will talk about a platform" |
| "The whole market is doing it" | "We do not know whether it works here. For 6 thousand, we find out" |

## A research project that fits in one semester
**Question.** Are data budget requests that name a decision used more, a year later, than those that do not?

**Method.** Gather the requests approved one or two years ago in an organisation. Two people classify each one, without knowing the outcome: it names a decision, an owner and a date, or it does not. Then check whether what was delivered is used.

**Data.** The text of the request, the access log, and a short conversation with whoever would own the decision: "which choice did this data change?".

**Analysis.** Compare the proportion of deliveries in use in the two groups, with a confidence interval. Show the whole table. Also measure the agreement between the two people who classified.

**Threats to validity.** Better requests may come from better teams, whose work would be used in any case. Compare within the same team where possible. There are only approved requests: those turned down vanish from the sample. And people may invent a decision to please you, so ask for the date and the document.

**Care.** The study is about texts and deliveries. Do not publish a list of teams "that failed".

# lembrar
## What is firm and what is this lesson's choice
| Statement | What kind of support it has |
|---|---|
| Data you can ignore is never worth less than zero, nor more than the ceiling | Proved, within the model |
| The value is greatest when the person is indifferent between the options | Proved here for two batches; general in Delquié [@delquie2008] |
| Higher accuracy does not guarantee higher value | Proved by counterexample; described for the weather [@murphy1987] |
| Time saved does not always become pay, hours or output | Measured in one ministry and in 11 occupations in Denmark, early in use [@dbt2025; @humlum2025] |
| Companies with data analysis produce more | Association measured; cause uncertain overall [@muller2018] |
| Openness reduces padding in the budget | Measured in a questionnaire with imagined situations [@faria2011] |
| Test first, in stages, with a stopping criterion | The lesson's judgement, supported by the sum for the test |
| A request is better with the line "who may end up worse off" | The lesson's ethical choice |

## Three debates that continue
**Is it worth calculating, if almost nobody does?** Working out the value of a study before running it is well developed in the assessment of health treatments. Even there, Anna Heath and Gianluca Baio observe that it is rarely used in practice, partly because it demands a lot of computing [@heath2018, p. 1 of the manuscript]. In an ice cream factory, computing is no obstacle. What is missing is someone who asks about the decision. The napkin version takes ten minutes and already removes the worst requests. That is what this lesson defends, and not the full model for everything.

**What to do with the value nobody foresees?** The study of Danish municipalities from the previous lesson brings the strongest objection to this method, in the voice of a head of technology. He thought municipalities too sober: they look only at immediate use, and would need to learn to collect data without yet knowing what for. In the same study, teams said that they found it hard to show the value to those who release money [@benfeldt2019, p. 13-14]. The two complaints are the same one, seen from both sides. Those who defend platforms say that the best uses appear later, and have examples. Those who release money reply that this sentence justifies any spending, and also have examples. Both are right about different things. A modest rule: set aside a small, declared slice for the unforeseen, with a name and a deadline, and do not hide it inside the batch sum. If the data is about people, the rule tightens: Brazil's data protection law asks for a purpose defined before collection, and "it may be useful one day" is not a purpose. The text of the law is in [aula:lgpd]. The Danish head of technology, by the way, was speaking of data that was not personal.

**Is data an asset?** Coyle and Manley show that national accounts are moving towards recording data at the cost of producing it, and that this path ignores the content [@coyle2022, p. 6-7]. Calling it an asset helps people take care of it. It gets in the way when it makes accumulating look like gaining.

## Open questions
::: aberto Does naming the decision improve use, or only the text of the request?
**The discussion.** It is this lesson's central bet, and we did not find, in this search, a randomised study that tests it. **How to investigate:** draw at random, among similar requests, which receive a thirty-minute conversation about the decision before moving on. Measure use a year later. **Threat to validity:** the conversation may help for other reasons, such as the attention received.
:::

::: aberto When does time saved become a result?
**The discussion.** The study with official records finds a null effect on hours and pay early in the use of assistants [@humlum2025, p. 1]. It may be too soon, it may be too little time per person, or the gain may be going to places the records do not see. **How to investigate:** compare teams in which the released time was gathered and agreed with teams in which it stayed scattered. **Threat:** teams that agree on the use were already better organised.
:::

::: aberto How do you add up decisions that depend on one another?
**The discussion.** Adding up batch, freight and hiring assumes that each is decided alone. If the large batch forces hiring, the total is wrong. **How to investigate:** model the three together in a real case and measure the size of the error in the plain sum. **Threat:** each company connects these decisions in its own way.
:::

## What would make this lesson change its advice
- If requests with no named decision were used as much as the others, Vânia's first question would lose its place of honour.
- If studies with records showed that scattered minutes gather by themselves into output, separating time from cash would matter less.
- If small tests always erred in the same direction, towards optimism or towards pessimism, the advice to test first would have to come with a correction.

## Take this to Monday
One question settles half of the cases: *which choice would be different?*. One number settles much of the rest: the ceiling. And one sentence protects you when the money comes: "we stop if". Whoever writes it before the result can keep it afterwards.
