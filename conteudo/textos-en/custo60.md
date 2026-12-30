# ideia
## "What does it cost?" asks for a decision, and rarely says which
Gil asked what it costs, and Renata answered 60 thousand. The words were clear, and still they were not talking about the same thing. Noemi wants to set money aside. Ravi wants to know whether he can grow. Gil wants to see whether she knows what makes the bill change. A single value serves, at best, the first of them.

The mismatch exists on the answering side as well. Magne Jørgensen asked 42 software companies and 423 individual developers what they meant by "estimate". The meanings varied widely: the most likely value, a value with some room to spare, the best case. And often nobody said which one they were using [@jorgensen2014]. The study is about effort in projects, not cloud bills. The lesson crosses over: before you argue about whether the number is right, agree on what it is.

The three parts of the one-minute answer serve three decisions. The **unit** serves whoever is planning growth. The **driver** and the **range** serve whoever needs to know the size of the risk. The **lever** serves whoever can change something today. You do not know which of these people is listening, and often they have not said so either. That is why the three go together.

## Where the idea of a cost driver comes from
The term gained strength in accounting from the 1980s. Factories used to divide overheads by machine hours or labour hours, as if everything grew with volume. Yet much of the spending grew with something else: the variety of products, the number of set-ups, the small orders. Valdirene Gasparetto reconstructs this history in a dissertation at the Federal University of Santa Catarina, in Brazil, on how to choose cost drivers [@gasparetto1999, p. 15].

The same work presents a second family, aimed at strategy. **Structural** drivers are born of big choices: scale, scope, experience, technology, complexity. **Executional** drivers depend on doing well what was chosen: using the capacity, laying out the space, involving the people who do the work [@gasparetto1999, p. 38].

This split helps a great deal in an architecture interview. "Streaming video instead of text" is structural: the design decides, and undoing it is expensive. "Default quality set too high" is executional: it changes in an afternoon. When someone asks what moves the cost, say **which type** of driver it is as well. The first type is discussed before building. The second, every week.

People who estimate public programmes use the word in a plainer way. The guide from the audit office of the United States Congress suggests finding the main drivers by the share each element takes of the total, and varying precisely those [@gao2020, p. 136]. Big slice first. The lesson will show that the slice, on its own, also misleads.

::: definicao Driver, lever and range, in this lesson
**Driver:** the input whose plausible variation changes the total the most. **Lever:** the input that someone in the room can change, at a cost and within a time. **Range:** the smallest and largest total you defend, with the rule used to reach the ends. The driver is a property of the sum. The lever is a property of **whoever decides**.
:::

## The driver and the lever can be different things
In the school's case the two coincide: the GB per hour move the bill the most and are under the design's control. That is a lucky feature of the example. Look at the four combinations.

| | Someone can change it | Nobody there can change it |
|---|---|---|
| **Moves it a lot** | Start here: video quality | Warn and protect yourself: number of students |
| **Moves it a little** | Leave for later: how long notices are kept | Mention only if asked: payment slip fee |

The dangerous box is the top right one. The number of students moves the bill from 45 to 90 thousand, and the school does not want fewer students. Whoever answers "the driver is the number of students" tells the truth and does not help. The sentence has to go on: "...and since we will not reduce that, the protection is a ceiling per student".

```svg alt="A one-minute bar split into five pieces: unit and total, driver, range and rule, lever, caveat and question" legenda="The lesson's minute, with around a hundred words. The biggest pieces are the driver and the range: the decision comes out of them. The timings are a suggestion."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="10" y="14" width="60.333333333333336" height="20" rx="4" fill="#34d399"/><rect x="73.33333333333334" y="14" width="92.0" height="20" rx="4" fill="#fb8b8b"/><rect x="168.33333333333334" y="14" width="92.0" height="20" rx="4" fill="#6aaeff"/><rect x="263.33333333333337" y="14" width="73.0" height="20" rx="4" fill="#c084fc"/><rect x="339.33333333333337" y="14" width="47.666666666666664" height="20" rx="4" fill="#facc15"/><circle cx="18" cy="61" r="7" fill="#34d399"/><text x="34" y="66" font-size="15" text-anchor="start" fill="#a9b7c6">0 to 10 s</text><text x="116" y="66" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">unit and total</text><text x="392" y="66" font-size="15" text-anchor="end" fill="#e6edf3">&quot;a dollar a student&quot;</text><circle cx="18" cy="99" r="7" fill="#fb8b8b"/><text x="34" y="104" font-size="15" text-anchor="start" fill="#a9b7c6">10 to 25 s</text><text x="116" y="104" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">driver</text><text x="392" y="104" font-size="15" text-anchor="end" fill="#e6edf3">&quot;the GB move it&quot;</text><circle cx="18" cy="137" r="7" fill="#6aaeff"/><text x="34" y="142" font-size="15" text-anchor="start" fill="#a9b7c6">25 to 40 s</text><text x="116" y="142" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">range and rule</text><text x="392" y="142" font-size="15" text-anchor="end" fill="#e6edf3">&quot;from 12 to 34&quot;</text><circle cx="18" cy="175" r="7" fill="#c084fc"/><text x="34" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">40 to 52 s</text><text x="116" y="180" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">lever</text><text x="392" y="180" font-size="15" text-anchor="end" fill="#e6edf3">&quot;default quality&quot;</text><circle cx="18" cy="213" r="7" fill="#facc15"/><text x="34" y="218" font-size="15" text-anchor="start" fill="#a9b7c6">52 to 60 s</text><text x="116" y="218" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">caveat, question</text><text x="392" y="218" font-size="15" text-anchor="end" fill="#e6edf3">&quot;open the sum?&quot;</text></svg>
```

## How much fits into sixty seconds
Vanessa Martins and Cláudia de Andrade measured the speech of 594 fluent Brazilians, from children to people over 90. Counting the pauses, the averages of the adult groups fell between 95 and 119 words a minute [@martins2008, p. 10]. The people were describing a picture, unrehearsed. With a memorised text, or in English, the speed would be different.

So your minute holds about **a hundred words**. The answer that closes the first pass has fewer than seventy. It fits in well under a minute, and that is a virtue: there is time left to breathe, to give an example and for the other person to interrupt.

Speaking faster does not solve it. Christophe Coupé and colleagues recorded 170 people reading the same texts in 17 languages. Some languages have richer syllables and are spoken more slowly; others do the opposite. The amount of information per second came out similar in all of them, near 39 bits [@coupe2019]. The authors see in this a balance between those who speak and those who process. If such a limit exists across languages, it is reasonable to suspect that rushing your words does not deliver more content to the listener. That suspicion is the lesson's. English was in the sample; Portuguese was not.

The practical conclusion is about budgeting. With a hundred words, each new number competes with the others for room. Four numbers is a lot. Choose.

## What stays with the neighbouring lessons
Here the subject is **speech**: choosing what to say about cost in one minute, and standing up to the questions that follow. Building the estimate and measuring the weight of each assumption is in [aula:premissas]. Choosing and calculating the unit is in [aula:unitario]. The whole cost, with people, exit and time horizon, is in [aula:tco]. How much confidence to ask of a range is in [aula:faixa]. In what order to act in order to spend less is in [aula:otimizar]. Why moving data costs money is in [aula:egresscusto]. The same one-minute technique, applied to regulation, is in [aula:regula60].

# imagine
## Where the taxi teaches and where it misleads
**Where it is right.** The meter shows the total, and the smart passenger looks at what makes it run. The range "between 18 and 30" says more than "about 24", because it tells you that traffic can stretch the ride.

**Where it misleads.** In a taxi, the person paying is the one who decides to get out early. In a company, almost never. The product team chooses the video quality, another area receives the bill, and the student is the one who feels the poor image. A lever exists only if the right person has a hand on it.

**What it hides.** The taxi's price per kilometre is a single one. In the cloud it tends to fall by volume tiers, and it changes with the route the data takes. In "Watch it unfold", the same amount of video will have four different official prices.

# preveja
## "An exact number shows that I did the sum"
Saying 59,840 instead of 60 thousand looks more competent. Sometimes it works. Charles Zhang and Norbert Schwarz showed that people take a fine unit as a sign of precision: the same estimate in days seems more trustworthy than in a round year. The effect vanishes when the listener doubts that the speaker is cooperating [@zhang2011].

With people who know the subject, it can backfire. David Loschelder and colleagues tested opening offers in five experiments with 1,320 people, both amateurs and professionals in property, jewellery, cars and hiring. For amateurs, the more exact the number, the more it pulled the reply. For professionals, that held only up to a point. Too much precision began to look like **a lack of competence**, unless it came with a rationale [@loschelder2016].

Whoever leads an architecture interview is usually a professional. A five-digit value for a system that does not exist invites the question "and how do you know about the 840?". These are negotiation studies, and the bridge to the interview is the lesson's.

## "Rounding throws information away"
In the spreadsheet, yes. In the listener's head, it may be the reverse. Huy Anh Nguyen, Jake Hofman and Daniel Goldstein gave readers news stories with exact or round numbers, in an experiment whose plan was registered beforehand. Those who read the **round** ones came closer, afterwards, to the exact values. Those who read the exact ones did worse [@nguyen2022].

The explanation they propose is the cost of processing many digits. A spoken minute is harsher than reading, because nobody can go back a line. Further on, the lesson proves how much is lost by rounding to two digits. It is less than it seems.

## "Saying it per student is only another way of saying it"
It is not, and this has been measured. John Gourville studied what happens when an expense is presented in small slices, such as "pennies a day", instead of the yearly total. People start comparing it with a coffee rather than with a holiday, and accept it more [@gourville1998]. The amount is identical. What changes is the **neighbour** that comes to mind.

This makes "3 per student" a powerful and dangerous sentence. It helps Ravi plan his classes. It also makes 60 thousand a month sound like a sandwich. This lesson's rule: say the unit **and** the total in the same breath. The listener chooses which of the two to compare.

## "Everybody feels the difference between millions and billions"
Christina Boyce-Jacino and colleagues ran four studies on public spending. With national values, participants were poor at telling expensive programmes from cheap ones. With the same values divided per inhabitant, they improved. In one of the tests, 401 people ranked eight programmes. Out of 28 possible pairs, they got 19.2 right on average in the per-person version and 17.9 in the national version [@boycejacino2022].

The revealing detail came in the repetition. The authors swapped "per person" for an odd unit, the cost of the dome of a famous building. The improvement remained: 19.9 against 18.3 [@boycejacino2022]. What helped, then, was **making the number smaller**, not making it personal. The gain is real and small, a little over one pair in 28. A good unit works no miracles.

Put this beside the previous section and an honest tension appears. Bringing the scale down helps people **compare** and also helps them **accept**. The same tool informs and softens.

## "If it yields twice as much, it uses half, and everyone sees that"
Here is a trap that people seldom warn about. A Netflix help page, read on 30 December 2026, describes consumption in two ways. For the browser, in GB **per hour**: up to 1 GB in standard definition, up to 3 in high, up to 7 in ultra high. For the phone, in hours **per GB**: about 4 in the automatic mode and about 6 in the saving mode [@netflix2026].

From 4 to 6 hours per GB looks like quite a gain. Turn the fraction over: that is 0.25 and 0.17 GB per hour. The saving is 0.08 GB per hour. Now go from high to standard in the browser: 3 to 1, a saving of 2 GB per hour, twenty-four times larger.

Bart de Langhe and Stefano Puntoni showed that people go wrong in precisely this. Faced with productivity measures, such as megabits per second, they overvalue improvements where productivity is already high, and pay more for them. The error shrinks when the information comes in a measure **proportional** to what you want to save [@delanghe2016, p. 396].

The rule for your minute: put the spending on top and the unit underneath. GB per hour, cost per student, minutes per call. "Students per pound" sounds good and makes mental arithmetic come out crooked.

## "The first number I say will stick for ever"
It is a reasonable fear, and the size of the effect outside the laboratory calls for calm. Jørgensen and Stein Grimstad paid 46 companies from several countries to estimate five software projects. By random allocation, some received misleading information, such as the client's hope of spending little. The effects existed, and were **much smaller** than those of similar laboratory experiments [@jorgensen2011].

So stating a base value does not doom the conversation. What dooms it is stating it without the range and without what is inside it. The case of the Scottish parliament, in "Break it on purpose", shows how that happens.

# rodar
## Renata's range leaves a third of the combinations out
Renata said "from 30 to 100 thousand". Her rule was to change one input at a time. Gil found the gap with one sum. Let us see the whole gap.

Each input has three values: the smallest, the base and the largest. That gives $3 \times 3 \times 3 = 27$ combinations. The program works out all of them.

```python rodar
from itertools import product

students = (15, 20, 30)  # thousand
hours = (8, 10, 14)  # per student, per month
gb = (0.6, 1.2, 2.0)  # per hour
price = 0.25  # per GB, invented

bills = [s * h * g * price for s, h, g in product(students, hours, gb)]
out = [b for b in bills if b < 30 or b > 100]
print("combinations:", len(bills))
print(f"lowest: {min(bills):.0f} thousand   highest: {max(bills):.0f} thousand")
print("outside the range of 30 to 100:", len(out))
print("above 100:", sum(b > 100 for b in bills))
```

The bill goes from 18 to 210 thousand, and nine of the 27 combinations fall outside the stated range. The ends are no accident of this case. In a multiplication, when everything rises together, the factors multiply: $1.5 \times 1.4 \times 1.67 = 3.5$ times the base.

This does not mean that a third of **futures** lie outside. The 27 combinations are not equally likely, and extreme values together are rare when the inputs are unrelated. Here, though, they are related. Exam month brings more students, and each one watches more. How to put chances on this is in [aula:premissas]. In your minute, what fits is the rule: "that range changes one thing at a time; if students and hours rise together, it goes past 100".

The United States government's estimating guide gives the same warning. A sensitivity analysis does not give a full sense of the possible range, because it examines the effect of one factor at a time [@gao2020, p. 137].

```svg alt="Two bars on the same scale: the one-input-at-a-time range goes from 30 to 100 and the all-together range from 18 to 210; the base is 60" legenda="Both come from the same sheet. The blue one is what Renata said; the red one is what Gil found. Always say which rule you used."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="10" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Total a month, in thousands</text><text x="20" y="56" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">one input at a time</text><rect x="69.1" y="66" width="114.5" height="26" rx="5" fill="#6aaeff"/><text x="75.1" y="85" font-size="15" text-anchor="start" fill="#14181d" font-weight="700">30</text><text x="177.6" y="85" font-size="15" text-anchor="end" fill="#14181d" font-weight="700">100</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">all together</text><rect x="49.5" y="136" width="314.2" height="26" rx="5" fill="#fb8b8b"/><text x="55.5" y="155" font-size="15" text-anchor="start" fill="#14181d" font-weight="700">18</text><text x="357.6" y="155" font-size="15" text-anchor="end" fill="#14181d" font-weight="700">210</text><path d="M118 68V178" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="118.18181818181819" y="198" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">base: 60</text></svg>
```

## The same lesson, at list prices
So far the price has been invented: 0.25 per GB. Let us replace it with official prices, in US dollars, and ask what it costs to deliver 240 thousand GB in a month to people in Brazil. The values were read on 30 December 2026, with no tax, no negotiated discount and no free allowance, and without counting requests, storage or processing. We treat GB and GiB as equal, which changes little and keeps the reading simple.

| Route | Price per GB, from the first to the last tier used | 240 thousand GB |
|---|---|---|
| AWS, straight out of the São Paulo region [@awsdt2026] | from 0.150 to 0.114 | US\$ 29.9 thousand |
| AWS, CloudFront delivery network, South America [@awscf2026] | from 0.110 to 0.080 | US\$ 21.6 thousand |
| Google, Cloud CDN delivery network, South America [@gcpcdn2026] | from 0.09 to 0.05 | US\$ 13.8 thousand |
| Azure, out of South America over Microsoft's network [@azurebw2026] | from 0.181 to 0.160 | US\$ 40.2 thousand |

The same lesson, the same students, and nearly a factor of three between the ends. **This is not a ranking of suppliers.** The rows compare different services: two are direct transfer out and two are delivery networks, which keep copies close to viewers and charge for other things too, such as filling those copies. Each company has other options and other discounts. The two rows from the same company already show the point that matters: the **route** changes the bill.

And this reveals a driver that was not on Renata's sheet. She varied students, hours and GB, and treated the price as fixed. The price per GB is an input, with a range of its own. By choosing where the video leaves from, the design moves it.

```svg alt="Four bars: 13.8, 21.6, 29.9 and 40.2 thousand dollars for the same amount of data" legenda="Green: delivery network. Yellow: direct out. These are different services, and the figure does not elect a supplier: it shows that the route is an input to the sum. Public tables read on 30 December 2026."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="10" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">240 thousand GB a month, in US$ thousand</text><text x="10" y="54" font-size="15" text-anchor="start" fill="#b9c5d2">Google, delivery network</text><text x="390" y="54" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">13.8</text><rect x="10" y="61" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="61" width="130.4" height="14" rx="4" fill="#34d399"/><text x="10" y="104" font-size="15" text-anchor="start" fill="#b9c5d2">AWS, delivery network</text><text x="390" y="104" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">21.6</text><rect x="10" y="111" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="111" width="204.2" height="14" rx="4" fill="#34d399"/><text x="10" y="154" font-size="15" text-anchor="start" fill="#b9c5d2">AWS, direct out</text><text x="390" y="154" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">29.9</text><rect x="10" y="161" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="161" width="282.6" height="14" rx="4" fill="#facc15"/><text x="10" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">Azure, direct out</text><text x="390" y="204" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">40.2</text><rect x="10" y="211" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="211" width="380.0" height="14" rx="4" fill="#facc15"/></svg>
```

The sentence for the room: "On the public price list of December 2026, 240 thousand GB a month to South America costs from 14 to 40 thousand dollars, depending on the route. So I would decide the route before discussing video quality".

## The price ladder gives back less than the lever promises
Renata said that going from 1.2 to 0.9 GB per hour saves 25%. With a single price, yes. With the price list of the AWS delivery network, the bill drops from 21.6 to 16.8 thousand dollars: 22%. The missing piece did not vanish by chance.

::: teorema When the price falls with volume, a cut yields less than its proportion
Let $C(q)$ be the cost of $q$ units, with $C(0) = 0$ and a price for each additional unit that never rises with volume. For $0 < f < 1$, we have $C(fq) \ge f\,C(q)$. Reducing the volume to a fraction $f$ saves, at most, the fraction $1 - f$ of the bill.
:::

::: demonstracao
Write $p(x)$ for the price of the unit in position $x$, with $p$ non-increasing. Then $C(q) = \int_0^q p(x)\,dx$. Change the variable, $x = y/f$ with $y$ from 0 to $fq$: $C(q) = \int_0^{fq} p(y/f)\,\frac{dy}{f}$. Since $y/f \ge y$ and $p$ does not increase, $p(y/f) \le p(y)$. So $C(q) \le \frac{1}{f}\int_0^{fq} p(y)\,dy = \frac{1}{f}\,C(fq)$, which is the inequality we wanted. The relative saving is $1 - C(fq)/C(q) \le 1 - f$.
:::

A cut first removes the **cheapest** units, those at the end of the queue. The reverse holds too: when the school grows, twice the students will cost a little less than twice as much. Both sentences fit in the answer and show that you read the price list.

There are exceptions. If there is a free allowance at the start, the price of the first tier is zero and then **rises**. The theorem's hypothesis fails, and a cut can yield more than its proportion. Read the first line of the price list before you promise.

## The driver changes as the system grows
Renata's sheet contains no people. Add one person looking after the streaming, at 24 thousand a month, the invented figure used in the first pass. Now the bill has a fixed part, $F = 24$ thousand, and one that grows, $v = 3$ per student.

| Students who watch | Person | Transfer | What rules |
|---|---|---|---|
| 2 thousand | 24 thousand | 6 thousand | The person, with 80% |
| 8 thousand | 24 thousand | 24 thousand | A draw |
| 20 thousand | 24 thousand | 60 thousand | The transfer, with 71% |
| 100 thousand | 24 thousand | 300 thousand | The transfer, with 93% |

The point at which the driver changes is $q^* = F/v = 24{,}000/3 = 8{,}000$ students. Below it, discussing video quality spends the meeting on the small part. The good lever is another one: a ready-made service that costs more per GB and does not need the person. Above it, the opposite holds.

This yields a sentence that few people say in an interview: "Up to about 8 thousand students, what costs is somebody's care; after that, it is the traffic. What size are you?". It shows that the same question has two right answers and asks for the only fact that separates them. The last row of the table also misleads a little: with 100 thousand students, one person may not cope, and the fixed part rises in steps, as [aula:tco] explains.

## Three answers to the same question
Another case, also invented. Rede Murici processes the sales data of 300 shops every night. Benedita asks: "What does it cost a month?". The facts: 4 machines on all day, at 1,500 each; 1 thousand for storage; the night's work takes 5 hours.

**Ivo:** "It depends on many things. Cloud is pay per use, so it can be cheap or expensive. I would have to look into it."

**Lia:** "Six thousand, nine hundred and eighty. I used the supplier's calculator."

**Caio:** "About 7 thousand a month, 23 per shop. Nearly all of it is machines left on all day for 5 hours of work. If they come on only at night, the bill drops to near 2 thousand; if the work grows to 10 hours, to about three and a half. I would start there. I have not counted people, or your discount."

Ivo said three true things and helped nobody. His last sentence could have been his first: "I need one fact: do the machines stay on all day?". Lia did the sum, and the precision raises a suspicion, because the facts add up to $4 \times 1{,}500 + 1{,}000 = 7{,}000$. Where did the difference of 20 come from? Now she spends her minute explaining herself.

Caio used the same facts and **showed the waste**. Check his sum: 5 hours out of 24 is 21% of the time. So $6{,}000 \times 5/24 = 1{,}250$, plus 1,000 for storage, gives 2,250. With 10 hours, $2{,}500 + 1{,}000 = 3{,}500$. The "near 2 thousand" came out a little optimistic, and an attentive listener would call it in. It is a rounding error towards the side he likes, the commonest of all. "A little over 2 thousand" would be fair.

The AWS cost documentation gives an example of the same kind: test environments used only during working hours, 40 hours a week instead of 168, may save some 75% [@awswell]. The hidden assumption is that switching on and off works with nobody nearby. In a night process, a failure at three in the morning has a price that is not in the 2,250.

## The sum in reverse: "I have 40 thousand, what can we do?"
Many conversations about cost arrive the other way round. The money already exists, and the question is what fits inside it. The same formula answers, with a different unknown.

The school's bill is students × hours × GB per hour × price. With 20 thousand students, 10 hours, a price of 0.25 and a budget of 40 thousand, one input is left free: $40{,}000 \div (20{,}000 \times 10 \times 0.25) = 0.8$ GB per hour. Renata can say: "With 40 thousand, the default quality is 0.8 GB per hour. I will show a lesson at that quality, and you decide whether it will do".

Notice what changed in the room. Before, the board was choosing a number. Now it is choosing an **image**, which it can judge better than she can. Turning the sum round takes the decision onto the ground of whoever decides.

Do the same with the limit that frightens people. "With 40 thousand and today's image, 13 thousand students fit. Student number 13,001 does not go without the lesson: the image drops for everyone." Check: $40{,}000 \div 3 \approx 13{,}333$. A ceiling with an agreed behaviour is worth more than an accurate forecast, because it still stands when the forecast fails.

## How much of the answer is the dollar
The price list is in US dollars, and the school's budget is in Brazilian reais. The exchange rate comes in as one more multiplier, and it acts on everything at once. If it moves 15% in the year, the whole bill moves 15%, with the same number of students.

Say the currency in the same sentence as the value: "about 22 thousand dollars a month". Converting on the spot hides two assumptions in a single number. If the person asks for the local currency, give the rate you used and the day. Do not put an exchange rate forecast in your own mouth: it is not yours, and nobody will remember that it was only an example.

# linhas
## First sentence: the unit has to survive "and if it doubles?"
"It costs three per student who watches." To choose the unit in a few seconds, run a test in your head. Double the unit and ask whether the bill would double. Twice as many viewers double the transfer. Twice as many idle enrolments do not. Twice as many teachers hardly do.

If nothing passes the test, the bill has a large fixed part. Say both parts: "it is 20 thousand fixed plus two per student". It takes the same number of words, and Ravi can plan with it. Dividing everything by student, in that case, would hide the fact that the first students cost far more. The art of choosing and keeping a unit is in [aula:unitario].

## Second sentence: finding the driver in your head
Nobody builds a tornado chart standing up, in the middle of a room. You can get close with two questions per item: **what slice of the total does it take?** and **how much can it vary?** The product of the two is the swing it gives the bill.

Suppose the school's bill has four items, with invented numbers.

| Item | Slice | Can vary | Swing |
|---|---|---|---|
| Transfer | 60% | from −50% to +67% | from −30% to +40% |
| Video processing | 20% | ±10% | ±2% |
| Storage | 15% | ±20% | ±3% |
| Text message notices | 5% | from −50% to +300% | from −2.5% to +15% |

The big slice won, as usual. Look at the last row, though. The notices take 5% and swing more than the 20% of processing, because nobody knows how many messages will be sent. The advice to look first at the biggest slices [@gao2020, p. 136] finds the driver most of the time, and lets the small, uncontrolled item slip through. The guide itself tells you to look at high-risk elements as well.

The reason the sum works is short. If the total is a sum $T = \sum_i c_i$ and only item $i$ changes, by a proportion $r_i$, the total changes by $c_i r_i$, that is, by $(c_i/T)\,r_i$ of its earlier value. Slice times variation, exactly. It holds for one item at a time.

### A map of drivers to start from
When the system is new to you, it helps to have a hunch about where to look. The table is the lesson's practice, and each row is a hypothesis to check in the case.

| System | Unit that usually serves | Likely driver | First lever |
|---|---|---|---|
| Video and large files | Per hour watched | Data going out | Default quality, copies close to users |
| Data analysis | Per report or per TB read | Processing hours, data read | Switch off what is idle, read fewer columns |
| Online shop | Per order | Machines ready for the peak | Grow and shrink with the time of day |
| Assistant with a language model | Per conversation resolved | Amount of text read and written | Send less context, a smaller model for the simple case |
| Storage required by law | Per document kept | Retention time | A cheaper tier for what is hardly ever opened |
| Small internal system | Per month, fixed | People's hours | A ready-made service instead of your own machine |

Use the table to frame the question, not the answer. "In a system like this, I would expect the peak machines to rule the bill. Is that your case?" If the answer is no, you have learned in ten seconds what the table did not know.

## Third sentence: two digits are enough
"From 30 to 100 thousand." Why not "from 31,250 to 98,400"? Because the loss from rounding has a limit, and it is small next to the range.

::: teorema Two digits are out by 5% at most; one, by up to a third
Round a positive number to the nearest value with two significant digits: the change is at most 5% of the number. With one digit only, it is at most a third, and that value does occur.
:::

::: demonstracao
Write the number as $m \times 10^k$, with $1 \le m < 10$. *Two digits:* $m$ goes to the nearest multiple of $0.1$, with an error of up to $0.05$. Divided by $m \ge 1$, that gives at most $5\%$. *One digit:* $m$ goes to the nearest whole number. If $1 \le m < 1.5$, it goes down to 1, and the relative error is $1 - 1/m < 1/3$. If $1.5 \le m < 2$, it goes up to 2, and the error is $2/m - 1 \le 1/3$, with equality at $m = 1.5$. If $m \ge 2$, the error is at most $0.5/2 = 1/4$.
:::

One digit can be out by a third, and two are out by a twentieth at most. Your range goes from half to 1.7 times the base. Next to that, 5% goes unnoticed. Two digits also sound honest: 60 thousand warns that it is an estimate, and 59,840 pretends that it is not.

The ends deserve extra care. Say where they came from: "the lower one is with video at minimum quality, the upper one at maximum". Ends with a story are remembered. Ends without one sound like fear.

Choose the ends with the next day in mind. Karl Halvor Teigen, Erik Løhre and Sigrid Møyner Hohle showed that people judge a range like a fence. An outcome that falls inside, even right against the edge, counts as a hit. One that falls outside counts as a miss, even when it is close [@teigen2018, p. 318]. The studies used floods and volcanoes. If the habit holds for budgets, 102 thousand will be "wrong" for someone who heard "up to 100", and 99 thousand will be "right".

This creates a temptation: widening until you are never wrong. Resist with the rule, said aloud. "Up to 100, if only the quality changes" is still right in the month when the students double, because the condition is part of the fence.

## Fourth sentence: the lever has an owner, a time and a way back
"I would start with the default quality." A lever stated by halves turns into a wish. Four questions complete the sentence, and you choose two for the minute.

1. **Who pulls it?** The product team, purchasing, the person watching.
2. **How much does it yield, once the work is taken off?** Here, 15 thousand a month, against 18 thousand once.
3. **How soon?** Today, next quarter, when the contract is renewed.
4. **Can it be undone?** Quality goes back up in a day. A one-year contract does not.

There is also a ceiling that has nothing to do with talent. A lever never saves more than the slice it acts on. If transfer is 60% of the bill, and you reduce it by a factor of $k$, the saving is $0.6\,(1 - 1/k)$. With $k = 2$, that is 30%. With $k = 10$, 54%. Not even bringing it to zero goes past 60%. People who work on performance will recognise the reasoning: speeding up one part does not speed up the rest.

Use the ceiling to turn proposals down aloud. "Changing the database would save at most the 4% it costs. I would leave it for later."

## Fifth sentence: the caveat that does not apologise
"The prices are my assumption; I would confirm them on the supplier's list." The caveat protects the whole conversation, if it is short and points to where to check. Compare:

- "Look, I could be completely wrong, prices change a lot, please do not hold me to it..."
- "The price is from the December public list; your discount I do not know."

The first takes the strength out of everything that came before. The second says what is missing and who has the answer. How a mark of uncertainty affects trust is in [aula:tresmarcas].

## The whole minute, written and counted
This is a version with list prices, for the same case:

::: exemplo Around a hundred words, aloud
"On December's public price list, the streaming costs about 22 thousand dollars a month: one dollar per student who watches. What moves the bill is how many GB each hour of video takes. Changing only that, it goes from 12 to 34 thousand. If students and hours rise together, it goes past. I would act first on the default quality: it drops by about 22%, the product team can do it in three weeks, and it can be undone the same day. What I do not know is your discount and how many people look after this. Shall I open up the sum, or would you rather hear the alternative?"
:::

Check the numbers against the table in the earlier section. The 22 thousand are the delivery network's 21.6, in two digits. The 12 and the 34 are 120 and 400 thousand GB at the same prices. The dollar per student comes from 21.6 thousand divided by 20 thousand.

Notice the last sentence. It hands back the choice and turns the end of the minute into the start of a conversation.

## The same answer in fifteen seconds and in three minutes
**Fifteen seconds, in the lift.** "About 22 thousand dollars a month, one per student. Video quality rules it, and it could come down some 20% within a month." The range and the caveat went. If the person is about to write the number down, give the range back: "put from 12 to 34".

**Three minutes, in the meeting.** In come the second lever, the alternative you turned down with the reason, the cost of people and what would change your mind. The spreadsheet does **not** come in. It stays ready, in case someone asks.

What never leaves, in any version, is the unit with the driver. Without them, all that remains is a number that grows old the same day. How to shorten a story without losing the thread is in [aula:starduracao].

## If they interrupt at second twenty
They will interrupt, and that is a good sign. The trouble is having left the main thing for the end. Test your answer by cutting it in three places: at ten, twenty and forty seconds. At each cut, the person has to leave with something that stands on its own.

At ten, they have the size and the unit. At twenty, they know what moves the bill. At forty, they know the range and the rule. If your version starts with "first, let me explain the architecture", the cut at twenty leaves nothing. Putting the answer in front and the reasons underneath is the principle of [aula:piramide].

When the interruption comes, answer the question and return with a single sentence: "...and what I would do first is lower the default quality". Do not start again from the top. The person has already heard it.

## What a real report would contain, and your minute promises
The minute is the cover of a larger piece of work. The guide from the audit office of the United States Congress lists what should be presented to decision makers. Among other things: the purpose of the estimate and the approval being asked for, the ground rules and assumptions, the cost of the whole life cycle, what changed since the previous estimate, and the cost of each part with its percentage of the total, to show the drivers [@gao2020, p. 176 and 177].

Compare that with your five sentences. The unit and the total summarise the cost. The driver summarises the percentages. The rule of the range summarises the assumptions. Two things are missing, and they are usually the ones most wanted by people who have heard you before: **what changed** and **what decision you are asking for**. In a second conversation, start with them. "Last month I said 22. Today it is 26, because students are watching more. I am asking for permission to lower the default quality."

Whoever states the change before being asked protects every estimate that follows.

## Training with an artificial intelligence assistant
A language model can be a good sparring partner and a bad price catalogue. The price it "remembers" came from training, with no date, and may mix regions and years. Treat that value as an assumption, and look for the official list.

Use it for what it does well. Paste in your answer and ask: "Ask three questions a finance director would ask. Do not correct me yet". Then: "Which of my numbers has no unit, currency or date?". Check the answers, because it gets things wrong too. Why an assistant sometimes answers from memory, and not from the text it was given, is in [aula:contextopublico]. Never paste in your employer's real bill without permission.

## The seven questions that come next
| They ask | Short answer | What it shows |
|---|---|---|
| "And if it doubles?" | "It nearly doubles; the next GB is a little cheaper." | That you know what is fixed and what varies |
| "Why so expensive?" | "Sixty per cent is transfer. Compared with what?" | That expensive is a comparison |
| "Can you do it for half?" | "Yes, with an image of 0.6 GB per hour. I would show the image first." | That half the price has a price |
| "Where did that value come from?" | "Public price list, such a date, no discount." | That it can be checked |
| "And the people?" | "They are not in the sum. One more person would change everything." | That you know what you left out |
| "What does it cost **not** to do it?" | "Today it is so many lost lessons a month. Do you have that number?" | That standing still costs money too |
| "Do you guarantee it?" | "I guarantee the formula. The value, I confirm with a two-week test." | The difference between method and promise |

The fifth answer deserves emphasis. In small systems, people's time often weighs more than the machines. An answer about the cloud that forgets people can be right on every line and wrong in the decision. [aula:tco] does that sum in full.

## A four-minute conversation after the minute
Watch the answers working together. Renata has finished speaking, and Gil goes on.

**Gil:** "Twenty-two thousand dollars. A competitor offered it to us for 12."

**Renata:** "It may be so. Twelve is my lower end, with an image of 0.6 GB per hour. Did they say what quality?"

**Gil:** "They did not."

**Renata:** "Then I would ask for a sample lesson before comparing. And I would ask whether the price holds for the first month or for the year."

**Gil:** "And if I can spend only 10?"

**Renata:** "Then quality alone does not solve it. The lowest bill I have is 12, with the minimum image. To reach 10, we have to change the video's route or stream fewer hours. On the public price lists, there is a cheaper delivery network. I have not tested it with your students."

**Gil:** "Are you telling me it cannot be done?"

**Renata:** "I am telling you it can, on a condition I have not checked yet. In a week, I will have checked it."

Count what she did **not** do. She did not defend the 22 thousand as if it belonged to her. She did not call the other offer a lie. She did not promise 10. Each answer used a piece that was already in the minute: the end of the range, the unit of quality, the route, the date. That is why it pays to choose the five sentences well. They are the stock from which all the later ones come.

## When you do not know any price at all
You can still answer well. Swap values for **proportions**. "I do not remember the price. I know that data going out is charged per GB, and that video is almost everything this system sends. So transfer should be the biggest line. Twice the quality is twice that line. I would look up the price per GB and the volume discount."

The answer has a driver, a direction and a lever. The range is missing, and it says how to find it. Inventing a price to fill the silence would be worse: it can be out by ten times, and the person opposite may know it by heart.

## What changes when the post is at principal level
This section is the lesson's practice, with no study behind it. In a more senior post, the question about cost is usually another one, in the same words.

**From "what does it cost" to "is it worth it".** The unit gains two sides. "It costs one dollar per student. If each student who watches to the end renews, what is one more worth?" You do not need to have the second number. You need to ask for it.

**From one lever to an order.** Someone who runs an area has ten levers and one team. The strong answer says which one **not** to pull now, and why.

**From a value to a commitment.** "Between 12 and 34 thousand" can become "authorise 25, and I will come back here before it goes past 20". The trigger turns a wide range into a decision that somebody can sign today.

# quebre
## Fifty million, not counting the rest
In 1998, the client for Scotland's new parliament building stated that the budget was **50 million pounds**. The number was short, round and ready to be repeated. Scotland's Auditor General later recorded what it left out: professional fees, landscaping and tax that could not be recovered, estimated at the time at another **40 million** [@auditscotland2004, p. 62].

The full sentence would be "90 million, of which 50 is construction". It has seven words. Nobody can promise that it would have changed the story, and the building did become larger and more complex. Yet the short sentence gave the public a wrong ruler from the first day.

| When | What was said | What was inside |
|---|---|---|
| 1998 | 50 million | Construction only |
| 1998, adding the rest | 90 million | Construction, fees, landscaping and tax |
| September 2000 | 195 million | The target for the whole project |
| February 2004 | 431 million | The forecast for the whole project, with a reserve |

```svg alt="Four bars: 50, 90, 195 and 431 million pounds" legenda="The red bar measures something else: construction only. Comparing with it makes the rise look larger than it was. The three blue ones include the rest of the project, which also changed in size."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="10" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Millions of pounds</text><text x="10" y="54" font-size="15" text-anchor="start" fill="#b9c5d2">1998, construction only</text><text x="390" y="54" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">50</text><rect x="10" y="61" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="61" width="44.1" height="14" rx="4" fill="#fb8b8b"/><text x="10" y="104" font-size="15" text-anchor="start" fill="#b9c5d2">1998, with what was missing</text><text x="390" y="104" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">90</text><rect x="10" y="111" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="111" width="79.4" height="14" rx="4" fill="#6aaeff"/><text x="10" y="154" font-size="15" text-anchor="start" fill="#b9c5d2">2000, whole project</text><text x="390" y="154" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">195</text><rect x="10" y="161" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="161" width="171.9" height="14" rx="4" fill="#6aaeff"/><text x="10" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">2004, whole project</text><text x="390" y="204" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">431</text><rect x="10" y="211" width="380" height="14" rx="4" fill="#17202c"/><rect x="10" y="211" width="380.0" height="14" rx="4" fill="#6aaeff"/></svg>
```

Read the table with care. "It went from 50 to 431" compares different things, and the headline would say eight and a half times. From 90 to 431 is nearly five times, and it is still not the same building. Almost half of the increase in construction up to 2000 came from a building with 47% more floor area [@auditscotland2004, p. 12]. The auditor asks that the quality of the building and the difficulty of the project be taken into account [@auditscotland2004, p. 5].

The flaw in communication went on after the first number. Until June 1999, reports carried only the core construction cost, with no regular reference to fees, furniture, tax and contingency, and no separate allowance for risk [@auditscotland2004, p. 12]. The total cost, including landscaping, began to be reported regularly to the finance committee only in July 2003 [@auditscotland2004, p. 7].

Draw three tests from this for your minute. **What is outside?** Name the biggest thing left out, with its size. **Is it the same word?** If "cost" means construction today and includes fees tomorrow, announce the change. **Does the number have a range?** A point estimate by itself says nothing about the uncertainty and is not enough for a good decision, says the guide from the audit office of the United States Congress [@gao2020, p. 144].

## Sixteen or fifty billion, and nearly the same per year
A second case shows what happens when two numbers use different **periods**. The United States department that cares for former members of the armed forces replaced its health record system. In January 2019 it estimated 16.1 billion dollars, for a period of 10 years. In October 2022 an independent institute estimated 49.8 billion: 32.7 for 13 years of implementation and 17.1 for 15 years of operation [@gaoehr2025, p. 19].

Said within a minute, the two totals sound like a tripling. Now divide, as the lesson teaches:

| Estimate | Total, in billions | Years | Per year |
|---|---|---|---|
| 2019, the department's own | 16.1 | 10 | 1.6 |
| 2022, independent | 49.8 | 28 | 1.8 |
| 2022, implementation only | 32.7 | 13 | 2.5 |
| 2022, operation only | 17.1 | 15 | 1.1 |

Per year, the distance between the first two rows almost disappears. Someone wanting to defend the project would say "it went from 1.6 to 1.8 a year". Someone wanting to attack it would say "it tripled". Both sentences come from the same reports, and **neither** answers the important question. The third row comes closer: implementing would cost 2.5 a year, not 1.6, for three more years. The divisions are the lesson's, with no adjustment for inflation, and the estimates do not cover exactly the same things.

The audit office made the criticism that applies to any one-minute answer. The 2019 value was badly out of date and incomplete, because it looked at only ten years and not at the whole life cycle [@gaoehr2025, p. 21]. What this replacement teaches about migration is in [aula:strangler]. For your own talk, keep the rule: **a total with no period is not a total**. "Sixteen billion over ten years, without the running costs after that" fits in the same breath.

## The range that sounds like an excuse
The opposite mistake also brings you down. "Between 10 thousand and 2 million, it depends." The sentence is true and helps nobody.

Cost engineering deals with this by classifying the estimate according to how well defined the project is. In the earliest class, for process industry plants, the practice recommended by an international association in the field gives, at 80% confidence, errors of 20% to 50% below and 30% to 100% above [@aace18r, table 1]. In other words: with almost nothing defined, a range from half to double is **normal**, and no sign of poor preparation. The numbers belong to that industry, not to software.

Renata's range, from 30 to 100 on a base of 60, fits there. The one from 10 thousand to 2 million says something else: you do not yet know **which system** you are estimating. The remedy is to ask, not to widen. "It depends on one thing: live or recorded? Live, from this to that. Recorded, from this to that." Two narrow ranges, with the question that separates them, are worth more than one wide one.

## The driver you choose changes what people do
Gasparetto lists criteria for choosing a cost driver: accuracy, how readily the data can be had, the cost of measuring and **the effects on behaviour** [@gasparetto1999, p. 49]. The last one is forgotten in interviews, and is the one that shows up most at work.

Tell the company that the driver is the GB per hour, and someone will lower the quality of everything. Including the anatomy lesson, where the image is the content. Say that the driver is "cost per student", and the team will prefer large classes. An announced driver becomes a target. When the sentence leaves your mouth, add what it must not spoil: "lower the default quality, except in lessons where the image is the subject".

## The lever weighs differently on each person
Lowering the default quality seems neutral. Look at who is on the other side. In 2025, 99% of internet users in Brazil used a mobile phone, and 35% used a computer. In classes D and E, those with the lowest incomes, only 12% used a computer. In class A, 95% [@cetic2025].

For someone watching on a phone, with a small data allowance, lighter video may be a gift: it uses less of what is theirs. For someone who needs to read the small print on the board on a six-inch screen, it is an obstacle. The two may be the **same person**. The survey reports the device, not the data allowance or anyone's eyesight, so this reading is the lesson's.

The decision improves with one more sentence: "the board also goes out as a text file, which weighs almost nothing". It costs little, and helps people who use a screen reader, people with poor internet and people who want to study later. Before you offer a saving, ask **who pays for it** without being in the room.

## "Three per student" can also be a trick
Gourville showed that the same amount, split into slices, is accepted more [@gourville1998]. People who sell know this. A supplier will say "pennies per user per day". An architect who wants her own project approved can do the same without noticing.

The rule that prevents the trick is symmetry. If you present your project per student, present the alternative per student. If you give the saving per year, give the cost per year. Mixing "15 thousand a month in savings" with "only 90 cents per student in cost" tips the scales without lying in any number.

::: exemplo The same project, two kinds of honesty
**Tilted:** "The new platform costs 40 cents per student a month and saves 180 thousand a year."

**Straight:** "For 20 thousand students, the new platform costs 96 thousand a year and saves 180 thousand. That leaves 84 thousand, or 35 cents per student a month."

Check: $0.40 \times 20{,}000 \times 12 = 96{,}000$. What is left is $84{,}000 / (20{,}000 \times 12) = 0.35$. Both sentences use the same invented facts. The second lets the listener do the subtraction.
:::

## When not to answer in sixty seconds
**When the answer becomes a contract.** If the person is going to write the number in a proposal, a tender or an annual budget, ask for a day. "I can give you the order of magnitude now and send it in writing tomorrow, with the assumptions." A minute serves to guide, not to commit.

In Brazil's public sector, the law says this in other words. The technical study that opens a procurement must carry the estimated value together with the reference unit prices, the calculation and the documents that support it [@lei14133, art. 18, § 1, VI]. Your one-minute talk can guide the meeting. What holds up the decision is the written calculation. If there is none, say that there is none.

**When the cost is people.** "How much do we save by cutting two posts?" is not a question about drivers and levers. There are people, employment law and work that somebody will go on doing.

**When the price is the smaller part.** If a failure of the system interrupts health care, starting with the cost of the cloud shows that you have not understood what is at stake. Say first what is not negotiable, and then the price of it.

## If you are the one asking
An interviewer can turn the question into a memory test by accident. "What does it cost?", without saying who wants to know, rewards those who memorise price lists. A better version: "I am the finance director and have to decide by Friday whether to set money aside. What can you tell me in one minute?".

Assess the structure, not the value. Did the person give a unit that grows with the spending? Say what moves the bill? Give a range with a rule? Suggest something that somebody can do? Say what was left out? Those are five observations that two people can mark in the same way. "Came across as confident" is not.

# agora
## Exercises
::: exercicio 1. Find the three parts
A candidate answers: "The cost is about 9 thousand a month. I would use smaller machines at night". Which of the three parts is complete, which is half there and which is missing? Complete the answer with numbers that you declare to be invented.
:::

::: solucao
The **lever** is almost complete: it states the action, and lacks the yield. The **unit** is absent, and with it the driver. The **range** is absent. A complete version: "About 9 thousand a month, 30 cents an order, with 30 thousand orders. The driver is the hours the machines are on: from 6 to 14 thousand, depending on the size they need to be. I would use smaller machines at night, which takes off about 2 thousand. The price is my assumption". Check: 9,000 ÷ 30,000 = 0.30.
:::

::: exercicio 2. The hidden driver
A system costs 100 a month: 70 for the database, 20 for machines and 10 for messages. The database can vary 10% either way. The machines, 25%. The messages can go from half to five times. What is the driver? What changes if the person deciding controls only the machines?
:::

::: solucao
Swings: database, from −7 to +7. Machines, from −5 to +5. Messages, from −5 to **+40**. The driver is the messages, which take the smallest slice. For someone who controls only the machines, the lever is worth up to 5 and the driver is out of reach. The honest answer: "I can take off 5; what threatens the bill is the messages, and the customer service team decides on those. I would ask for a sending limit".
:::

::: exercicio 3. Turn the fraction over
Plan A streams 2 hours per GB. Plan B, 3. Plan C, 12, and D, 24. Each change, from A to B and from C to D, costs the same work. With 100 thousand hours a month, which one saves more GB?
:::

::: solucao
From A to B: $100{,}000/2 - 100{,}000/3 = 50{,}000 - 33{,}333 = 16{,}667$ GB. From C to D: $100{,}000/12 - 100{,}000/24 = 8{,}333 - 4{,}167 = 4{,}167$ GB, to the nearest unit. The first saves four times as much, although the second **doubles** the yield and the first raises it by only 50%. In GB per hour: from 0.50 to 0.33 against from 0.083 to 0.042. With the spending on top of the fraction, the answer appears without a calculator.
:::

::: exercicio 4. The ladder
A service charges 0.10 per unit up to 1,000 units and 0.05 for the ones after that. The company uses 3,000. (a) How much does it pay? (b) If it cuts a third of its use, what percentage does it save? (c) Compare with the theorem's limit.
:::

::: solucao
(a) $1{,}000 \times 0.10 + 2{,}000 \times 0.05 = 200$. (b) With 2,000: $100 + 50 = 150$. A saving of 50, or 25%. (c) The theorem gives at most $1/3 \approx 33\%$, and 25% respects the limit. The cut removed only units at 0.05. Whoever promised 33% will be explaining the difference next month.
:::

::: exercicio 5. Prove it
Show that, for a total $T = F + v\,q$, with a fixed part $F > 0$, a price $v > 0$ and a quantity $q$, the cost per unit $T/q$ overstates the cost of the next unit. Say by how much. What does this change in the answer to "and if it doubles?"
:::

::: solucao
The cost per unit is $T/q = v + F/q$. The next unit costs $T(q+1) - T(q) = v$. The difference is $F/q > 0$, and it shrinks as $q$ grows. On doubling, the total goes from $F + vq$ to $F + 2vq = 2T - F$. The bill does not double: it stays $F$ below double. The short answer is "it nearly doubles; the fixed part of so much stays the same". Anyone multiplying the cost per unit by the new volume will overstate by exactly $F$.
:::

## Qualifying exercise: ninety seconds with the board
::: exercicio 6. Four numbers that do not match
Rede Juazeiro, which is fictional, has 12 clinics and 40 thousand appointments a month. It wants to store its scan images in the cloud. You receive four pieces of information, all invented, and have ninety seconds with the board.

- **From the supplier:** "It costs 4 cents per scan per day."
- **From the technology team:** "It comes to 38,750 a month, all in."
- **From finance:** "Storage is 70% of the bill. We want to cut there."
- **From a doctor:** "We use the images from the last three months a lot. The old ones hardly ever, but by law we have to keep them for many years."

There are 25 thousand scans a month, and the archive starts empty. Write your speech, in no more than 150 words. Then explain in half a page what you did with each piece of information.
:::

::: solucao A defensible answer, with the alternatives
**The sum nobody mentioned.** "4 cents per scan per day" charges for what is **stored**. The archive grows by 25 thousand scans a month. At the end of the first month, that is $25{,}000 \times 0.04 \times 30 = 30$ thousand a month. At the end of the first year, with 300 thousand scans, it would be 360 thousand **a month**. The price per unit is constant, and the quantity never stops rising. The driver is the **retention time**.

**The team's number.** 38,750 has the precision of someone who added up a spreadsheet. For which month does it hold? If it is the first, it fits the supplier's 30 thousand plus the rest, and hides the growth.

**The speech, at a little over a hundred words.** "The number you heard, close to 39 thousand a month, must be for the beginning. The bill grows because we keep each scan for years: at the current price, it would pass 300 thousand a month by the end of the first year. The driver is the retention time. The lever is the type of storage: images older than three months go to a cheaper archive, which is slow to open. This deletes nothing. I need two confirmations before you decide: how long the law requires us to keep them, and how long the medical team will accept waiting for an old image. I will bring both on Thursday."

**What to do with each piece of information.** The supplier's becomes a total, with time inside it. The team's becomes "the beginning", with a question about the month. Finance points at the right slice, and "cut" cannot mean delete. The doctor's is the most valuable: it contains the lever and its limit.

**Acceptable alternatives.** Refusing to give a total and presenting only the growth curve. Proposing to negotiate the price by volume before changing the type of storage, saying that the volume grows predictably. Asking to test with one clinic for two months.

**Marking criteria.** (1) Notices that the quantity accumulates. (2) Does not pass on 38,750 as if it held for ever. (3) Separates driver from lever. (4) Treats the legal duty as a limit to be confirmed, without inventing the period. (5) Fits the time, with no more than four numbers. Whoever adds the four pieces of information into a single value fails.
:::

## Optional practice: record, count, cut
Choose a system you know from the outside, such as the bus app or a choir's live stream. Write the one-minute answer with prices from a public list and note the date. Count the words: aim for a hundred. Record it once on your phone. Listen, marking each number. If there are more than four, cut one and record again. Play it to somebody outside the field and ask one thing only: "what would make this bill rise?". If they get it right, the answer worked.

## A research project that fits in one semester
**Question.** Does stating the cost driver along with the range improve the listener's decision, compared with stating the range alone?

**Method.** Gather 120 people from outside the field. All listen to a 40-second recording about a fictional system. Allocate three versions of equal length at random: the value only; value and range; value, range and driver. Then each person receives three new situations ("the students doubled", "the quality halved", "the period grew longer") and says which way and how far the bill will go.

**Measure.** The number of right directions and the distance, on a logarithmic scale, from the formula's value. Register the plan before collecting.

**Threats to validity.** The version with the driver contains more useful information, and that is what you want to test. So as not to confuse it with attention, fill the others with neutral sentences of the same length. Forty per group can see only medium or large effects. A recording has no follow-up question, which is half of the real conversation. Invite adults, ask for consent and follow your institution's ethics rules.

**What you learn whatever the result.** If the driver helps, the second sentence of the plan gains evidence. If it does not, perhaps the gain lies only in the conversation, and this lesson has to say so.

# lembrar
## What is firm, what is debated and what is the lesson's
| Statement | Status |
|---|---|
| A value on its own says nothing about the uncertainty | Official guidance from people who audit estimates |
| Brazilian adults speak about a hundred words a minute, pauses included | Measured in unrehearsed speech, describing pictures |
| Round numbers help people remember the order of magnitude | One experiment with a plan registered beforehand |
| Too much precision counts against you with experts | Measured in negotiation; an inference for interviews |
| Splitting an expense into slices raises acceptance | Measured in the laboratory |
| When the price falls with volume, a cut yields less than its proportion | Proved, with no free allowance at the start |
| The five-sentence plan and the table of questions | Practice suggested by the lesson, untested |

## Two debates that go on
::: debate A round number or an exact one?
**For round:** the listener remembers it better [@nguyen2022], and experts distrust excess precision [@loschelder2016]. **For exact:** a fine unit conveys confidence to someone who does not doubt you [@zhang2011]. The contradiction is settled by the audience and by the state of the bill. With the project on paper, round. With the invoice in hand, exact, because now it is true.
:::

::: debate The total or the unit?
**For the unit:** smaller numbers are compared more accurately [@boycejacino2022]. **For the total:** smaller numbers are also accepted with less scrutiny [@gourville1998]. Both effects come from the same mechanism. Saying both numbers costs five words and takes from you the power to choose the comparison on the other person's behalf.
:::

## Open questions
::: aberto Do listeners understand what an estimate means?
Jørgensen recommends using the language of probability to say what the estimate means [@jorgensen2014]. We did not find in this search a test of how much of that survives in a one-minute spoken answer. You could record real answers, with consent, and ask the two people separately what the number means.
:::

::: aberto Do laboratory effects about numbers hold in the room?
The experiment with 46 companies found effects much smaller than those of the laboratory [@jorgensen2011]. Almost everything this lesson cites on precision, roundness and units came from laboratories or questionnaires. It is prudent to expect that, in a conversation with questions and answers, the size will shrink.
:::

## What would make this lesson change its advice
A study in which stating the range aloud made the funder's decision worse. A measurement showing that listeners keep six or seven numbers from a one-minute talk, which would bring down the limit of four. And a cloud that began to charge by outcome, not by use: then the driver would stop being a technical quantity, and the first sentence would have to change.

## For Monday morning
1. Choose the system you use most. Write down its unit and run the doubling test.
2. Ask for last month's bill. Mark the three biggest slices and, beside each, how much it can vary. Multiply. The driver is the largest product.
3. Ask who, by job title, can act on it. If nobody knows, you have found the subject of the next meeting.
4. Write your answer in a hundred words and leave it on the first line of the system's document, with the date of the price.

## What to take to a panel
"I give the unit and the total together. I say what moves the bill and who can act on it. I give a range with the rule I used and say what was left out. The price has a date. And if my range is too wide for a decision, I say which question narrows it."
