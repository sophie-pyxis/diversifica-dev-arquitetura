# ideia
## A map answers together two questions that are usually asked in different rooms
In the first pass, each piece of Feira da Serra was given a place on the board. That place says two things. Its height answers "what does this depend on?". Its distance from the left answers "how far has the market already solved this?". The first question usually stays with those who design systems. The second, with those who buy. The map forces both onto the same sheet.

It is worth writing the idea down precisely, because the language of the method is loose. The definition below is this lesson's, not Simon Wardley's.

::: definicao A Wardley map, in compact form
A map is made of four things. An **anchor**: the user, with a need. A set of **pieces**. A **needs** relation among them, with no cycles, starting from the anchor. And a function that gives each piece a **stage** from the ordered list genesis, custom built, product, commodity. Height in the drawing has to respect the relation: if A needs B, A sits above B.
:::

Notice what the definition guarantees and what it leaves free. It guarantees that nobody can put the digital map above the arrival time. It does not say how high each one sits, or how far one stage is from another. Anyone who reads distance in centimetres on such a map is reading more than was written.

Pavel Hruby and Jesper Kiehn reached a similar observation when they compared the maps with a business ontology. The meaning of the pieces is not formally specified: for Wardley they are activities, practices, data and knowledge, and others in the community speak of capabilities. The relation between them is described informally, with the word "needs" [@hruby2021, p. 3]. They also note that the top of the map almost always shows a product or a service, and not the need itself [@hruby2021, p. 5]. The market's "timely notice" is an example: the real need is not to lose the morning waiting at home.

## The method was born in a photo company and from a doubt about innovation
Wardley tells the origin in his own book, which is open. The first map was drawn in 2005, for an online photo service that he ran. He refined it in discussions with a colleague, James Duncan, and writes that if there is a co-inventor, it is him [@wardley2018, ch. 2].

The horizontal axis came later, from joining three readings. From a study on diffusion, he took the idea that a technology matures through many improved versions. From Paul Strassmann, that spending on technology does not go along with the value created, because technology is a heap of different things. From Nicholas Carr, that whatever becomes common loses value as a difference [@wardley2018, ch. 7].

Carr's article, from 2003, deserves a paragraph, because it is the economic thesis underneath the axis. He speaks of infrastructural technologies: they open an advantage for those who arrive early and, once available and cheap, they turn into an input. They remain essential to society and stop telling one company from another [@carr2003]. The text caused an enormous debate. One possible reply, which the map tries to keep, is that the piece may be the same for everyone and the combination may not. Common pieces stay on the right, and what is your own appears in the path between them.

## Evolution is not adoption, or age, or how good your team is
Four neighbouring ideas use similar curves and stages. Swapping one for another is the most common stumble among beginners.

| Idea | What changes along the curve | The question | Example at the market |
|---|---|---|---|
| Diffusion | How many people adopted **one** novelty | Who uses it already? | Half the stalls accept the app |
| Evolution (Wardley) | How common and how well defined the **activity** is | Does the market know how to do this in the same way? | Contactless payment |
| Process maturity | How well **your organisation** carries it out | Do we do this properly? | The team checks the stock every day |
| Age | How long it has existed here | Since when? | The 14-year-old spreadsheet |

Wardley separates the first from the second with a useful image: the evolution of an activity is made of **many waves** of diffusion, one for each improved version, in markets of different sizes [@wardley2018, ch. 7]. The rotary telephone diffused. The cordless one diffused. The mobile diffused. The activity "talking to someone far away" evolved underneath them all.

```svg alt="Three S-shaped curves, one after another and each taller: rotary, cordless and mobile phones. Beneath them, a continuous yellow arrow stands for the activity of talking at a distance" legenda="Each coloured curve is the diffusion of one version. The yellow arrow is the evolution of the activity, running beneath them all. Heights are illustrative, with no data."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M30 30V236H390" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><polyline points="40 234 45 234 50 234 55 233 60 233 65 233 70 232 75 231 80 230 85 229 90 226 95 223 100 220 105 215 110 210 115 204 120 198 125 193 130 188 135 185 140 182 145 179 150 178 155 177 160 176 165 175 170 175 175 175 180 174 185 174 190 174" stroke="#6aaeff" stroke-width="3.5" fill="none"/><polyline points="120 234 125 234 130 233 135 233 140 232 145 232 150 231 155 229 160 227 165 224 170 221 175 215 180 209 185 201 190 191 195 182 200 172 205 162 210 154 215 148 220 142 225 139 230 136 235 134 240 132 245 131 250 131 255 130 260 130 265 129 270 129" stroke="#34d399" stroke-width="3.5" fill="none"/><polyline points="200 233 205 233 210 233 215 232 220 232 225 231 230 229 235 227 240 224 245 219 250 213 255 205 260 194 265 182 270 167 275 152 280 136 285 121 290 109 295 98 300 90 305 84 310 79 315 76 320 74 325 72 330 71 335 71 340 70 345 70 350 70" stroke="#f472b6" stroke-width="3.5" fill="none"/><text x="114" y="164" font-size="15" text-anchor="middle" fill="#6aaeff">rotary</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#34d399">cordless</text><text x="300" y="60" font-size="15" text-anchor="middle" fill="#f472b6">mobile</text><path d="M40 262H372" stroke="#facc15" stroke-width="4"/><path d="M388 262l-16-7v14z" fill="#facc15"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M40 262H380"/></circle><text x="38" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">people who adopted</text><text x="210" y="288" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">the activity: talking at a distance</text></svg>
```

The third row of the table misleads experienced people. A team may be excellent at running its own server. That does not pull the server to the left or to the right: it says that the team treats well a piece that the market has already standardised.

Innovation research has an older relative of this axis, the **dominant design**: the way of doing things around which a sector converges. Johann Peter Murmann and Koen Frenken reviewed that literature and found varied interpretations even on basic points, such as the mechanism that causes convergence and the level at which it happens. Their proposal is to treat a product as a hierarchy of parts, with cycles at each level [@murmann2006]. The recommendation fits the map's own: when the argument about a piece never ends, it is worth checking whether there is more than one piece inside [@wardley2018, ch. 2].

## Anthropology had already said that being a commodity is a phase, with a way back
A distant discipline got to a similar idea first. In 1986, the anthropologist Igor Kopytoff proposed looking at things as if writing a biography. To economics, a commodity is an item that has a use and a price, and its existence needs no explanation. To Kopytoff, becoming a commodity is also a **cultural** process: somebody has to mark the thing as the kind of thing that is sold. The same object may be a commodity at one time and not at another, and may be one for you and not for your neighbour [@kopytoff1986].

The difference from Wardley is large and useful. On the map, the piece has **one** stage, the market's, and moves in one direction. In the biography, the condition depends on who is looking and may go back. A common piece of factory furniture, bought off a production line, becomes the table where a grandmother taught someone to read, and is no longer for sale.

In technology this shows up less poetically and very much for real. A common program, bought ready-made, receives ten years of adjustments, reports and shortcuts from the team. The market still calls it a product. To those who work there, it has become one of a kind. The map will say "commodity, replace it". The bill for replacing it will say something else. Both readings are true, and the evidence card needs both: the stage **in the market** and how singular the piece has become **here**. This transfer from anthropology to systems is the lesson's own.

## Make or buy already had a theory, and it looks elsewhere
The map is often used to choose between building and buying. Ronald Coase opened that question in 1937, and the dominant theory does not speak of stages. It speaks of **transaction costs**: the cost of finding a partner, negotiating, monitoring and adapting the contract when something changes [@crook2013, p. 63].

Oliver Williamson proposed that three features push an activity inside the organisation: the **specificity** of what is invested, uncertainty and frequency [@crook2013, p. 63]. An asset is specific when it is worth a lot in this relationship and little outside it. A pickup truck can be sold to anyone. A program that knows only the hills of the Serra cannot.

Compare the two axes. Evolution asks about the **market**. Specificity asks about the **relationship**. They often go together. They come apart in the cases that hurt, and further on you will see one of them, measured by a competition authority.

A second tradition asks what you lose when you buy. Charles Fine and Daniel Whitney, at MIT, distinguish depending on a supplier for **capacity** from depending on one for **knowledge**. In the first case, you would know how to do it and chose not to. In the second, you would not know [@fine1996, p. 15]. The word "buying" covers both situations, and they carry different risks. For the authors, the main skill to keep in-house is that of choosing which skills to keep [@fine1996, p. 2].

| Tradition | The deciding question | What pushes towards building | What it does not see |
|---|---|---|---|
| Wardley map | Has the market standardised it? | A new piece, or your own | Contract, exit, the supplier's power |
| Transaction costs | How much does it cost to depend on this partner? | Specific investment, uncertainty about behaviour | That the piece will change stage |
| Competences (Fine and Whitney) | What do I stop knowing how to do? | Knowledge that ties the parts together | Price and time |

The last column is the reason this lesson does not stay with a single tradition. It is the lesson's own reading.

The neighbours do other parts of the work. The drawing language with formal rules is in [aula:archimate]. What the organisation does, without saying how, is in [aula:mapacap]. The decision about systems that already exist is in [aula:racional]. Graham McLeod, who proposed joining the maps to enterprise architecture, records that none of the major frameworks in the field formally includes them [@mcleod2025, p. 1].

# imagine
## The stall gets the effort right and hides the contract
The stall gets the main thing right: Sunday's effort should go to what only the family makes. The canvas and the light stay with those who have done it for decades.

The analogy hides three things. The first is the **exit**. Changing canvas supplier costs an afternoon. Changing the supplier of a system that holds years of data may cost a year. The canvas is common **and** replaceable. Not everything that is common is replaceable.

The second is **learning**. Whoever always buys the canvas can still tell whether it is any good: she looks, pulls, wets it. Whoever always buys the arrival forecast may stop knowing how to judge a forecast. It is the difference between depending for capacity and depending for knowledge.

The third is **time**. The family's spice mix seems to be theirs for ever. One day, a factory sells a jar that is almost the same, and the notebook loses half its value. The map exists for that conversation, and the story of the stall, told over a single Sunday, does not show it.

# preveja
## We position what we do, and not what the market does
The first error of prediction is described in Wardley's book: placing the piece according to how **you treat it**, and not how it ought to be treated. His example is the company that builds its own customer relationship system although almost the whole sector already uses one. The tea shop's lemon cake suffers from the same thing: the label "home-made" tells you how it is sold, and not how common it is [@wardley2018, ch. 2].

The second error is reading the axis as a mark out of ten. Right looks "good" and left looks "behind". That is not so: genesis and commodity are situations with different risks. An article from 2024 for medical students, one of the few journal papers on the method, shows how people slip here. The authors compare two ways of getting a placement and put email as **less** evolved than a professional social network, because its results are uncertain and it is less standardised [@kay2024, p. 51]. As a piece in the market, email is among the most standardised things there are. What was uncertain was the chance of somebody replying. Those are two pieces, and the map showed one. This criticism is the lesson's; the same article recognises that placing is subjective.

The third error is the average. With scores of 1, 1 and 3, the temptation is to write 1.67 and draw the piece "almost at product". The numbers are names of stages in order. If we called them 0, 1, 2 and 10, nothing in the market would change, and the average would change a lot. The next part proves why the middle reading does not suffer from this.

## Predicting the direction is a little safer than predicting the date
There is a fourth prediction, the most tempting one: "in two years this will be a commodity". Wardley is clear that his curve has no time axis. It lets you anticipate **what** happens if the piece survives, and not **when** [@wardley2018, ch. 7]. Two chapters later he tries to estimate the when as well, with other signals, and calls that cheating a little [@wardley2018, ch. 9]. The part *Break it on purpose* returns to that calendar.

Those who studied dates with data show why caution is wise. Doyne Farmer and François Lafond gathered historical cost series for 53 technologies and described the distribution of forecast errors. The rate of decline varies a great deal from one technology to another, and the honest forecast is a band that widens with the horizon, not a number [@farmer2015, p. 1-2]. The lesson works in a meeting: whoever says "in two years" should be invited to say with what chance.

# rodar
## The middle reading survives any change of numbers, and the average does not
Rule 2 of the case forbids the average. Here is the reason, with a proof. In 1946, S. S. Stevens proposed classifying scales by what stays true when the numbers are changed. On an **ordinal** scale, only the order matters, and any transformation that keeps it describes the same thing. He lists the median among the statistics that suit that scale and the mean among those that call for equal intervals [@stevens1946, p. 678].

::: teorema The median respects the ordinal scale
Let $n$ be odd, $x_1,\dots,x_n$ readings on an ordered scale and $f$ a strictly increasing function. Then $\text{med}(f(x_1),\dots,f(x_n)) = f(\text{med}(x_1,\dots,x_n))$. For the mean, the equality fails in general, and even the order between two pieces may be reversed.
:::

::: demonstracao By sorting, and by counterexample
Sort the readings: $x_{(1)} \le \dots \le x_{(n)}$. Since $f$ is increasing, $f(x_{(1)}) \le \dots \le f(x_{(n)})$. The transformed list is already sorted, and the middle term, at position $(n+1)/2$, is $f$ of the original middle term. That proves the first part.

For the mean, take piece A with readings 1, 1, 3 and piece B with 2, 2, 2. The means are $5/3$ and $2$: B looks more evolved. Change the numbers by $f(0)=0$, $f(1)=1$, $f(2)=2$, $f(3)=10$, which keeps the order. The means become $4$ and $2$: now A looks more evolved. No fact about the market has changed. The medians say the same on both scales: A at 1, B at 2.
:::

The practical consequence is modest and firm. A map made with averages may change its conclusion because somebody changed the numbering. With the middle reading, it cannot. Stevens also recognises that using the mean on an ordinal scale gives good results in many situations, and asks for caution instead of banning it [@stevens1946, p. 679]. Here caution comes free.

## Before the position, measure how far people agree
The median summarises. It does not say whether there was agreement: 0, 1 and 3 have the same middle reading as 1, 1 and 1. The book itself warns that this step is often the main cause of arguments in the group [@wardley2018, ch. 2]. There is a measure made for this, Krippendorff's alpha, which accepts several people assessing and ordinal data [@hayes2007, p. 5].

The logic fits on one line. Compare the disagreement **within** each piece with the disagreement there would be if the scores were shuffled among the pieces:

$$ \alpha = 1 - \frac{D_{\text{within}}}{D_{\text{by chance}}} $$

A value of 1 is perfect agreement. Zero is what chance would give. The table has five pieces, three from the case and two new ones, with invented scores.

| Piece | Readings | Spread between highest and lowest |
|---|---|---|
| Send messages | 3, 3, 3 | 0 |
| Digital map | 3, 2, 2 | 1 |
| Arrival time | 1, 2, 1 | 1 |
| Customer records | 3, 1, 2 | 2 |
| Payment | 3, 3, 2 | 1 |

The sum fits on one sheet of paper. There are 15 scores: three 1s, five 2s and seven 3s. In this measure, the distance between two scores depends on how many scores lie along the way. Add up the scores from one end to the other, take away half of the two ends and square the result:

- **From 1 to 2:** $3 + 5 - (3 + 5)/2 = 4$, and $4^2 = 16$.
- **From 2 to 3:** $5 + 7 - (5 + 7)/2 = 6$, and $6^2 = 36$.
- **From 1 to 3:** $3 + 5 + 7 - (3 + 7)/2 = 10$, and $10^2 = 100$.

**Within the pieces** there are 15 pairs, three per piece. The totals are 0 for messages, 72 for the map, 32 for the arrival time, 152 for customer records and 72 for payment. Together they make 328, and the mean is $328/15 \approx 21.9$.

**By chance**, the 15 scores form 105 pairs. There are $3 \cdot 5 = 15$ pairs of 1 with 2, $5 \cdot 7 = 35$ pairs of 2 with 3 and $3 \cdot 7 = 21$ pairs of 1 with 3. The total is $15 \cdot 16 + 35 \cdot 36 + 21 \cdot 100 = 3{,}600$, and the mean is $3{,}600/105 \approx 34.3$.

$$ \alpha = 1 - \frac{21.9}{34.3} \approx 0.36 $$

The agreement is 0.36, which is low. In research that codes texts, the authors of the measure use 0.80 as an example of a high requirement and 0.70 as a relaxed one [@hayes2007, p. 7]. A meeting's map does not need research standards. It needs to show **where** the argument is. The spread for each piece does that: customer records ran from 1 to 3. Without them, alpha rises to 0.55, a sum you can redo by crossing out the row and counting the 12 scores that are left. "Customer records" are probably two pieces: keeping names and addresses, which many sell, and knowing who prefers the back gate, which nobody sells.

The measure makes sense only if each person assesses **alone** before speaking. Once the manager has said "this is a commodity", three equal scores measure hierarchy, not the market.

## The right height is that of the longest path
The challenge in the first pass counts steps from the person. In the case, each piece had a single path to the top. On a larger map there are two, and then the way of counting matters.

Suppose the person also opens the digital map directly, to look at the street. Now it is **one** step away by the short path and **three** by the path through the notice and the arrival time. If you use the short one, the digital map climbs to the same height as the notice and sits **above** the arrival time, which depends on it. The drawing starts to lie about who needs whom.

::: teorema The longest path never reverses a dependency
In a chain with no cycles, let $L(x)$ be the number of steps in the longest path from the anchor to $x$. If A needs B, then $L(B) \ge L(A) + 1$. For the shortest path, the claim is false.
:::

::: demonstracao One more step, and a counterexample
Take the longest path to A, with $L(A)$ steps. Since A needs B, you can add the step from A to B. B was not on that path, because that would form a cycle. The result is a path to B with $L(A)+1$ steps, and the longest one to B is at least that long.

For the short path, the market's example is the counterexample: the arrival time is 2 steps away, the digital map 1, and the first needs the second.
:::

The rule is useful to anyone who automates the drawing from an inventory of systems. It is also a reminder that height is not importance. The digital map sits at the bottom because it holds other pieces up, not because it is worth less.

## How much is it worth searching before you build?
Rule 1 tells you to look for evidence when there are fewer than three readings. Two weeks of searching cost money. When do they pay for themselves? Once again, the numbers are invented.

Building the leftovers forecast costs 60 thousand. There is a chance $p$ that somebody already sells something that would do. In that case, building would throw the 60 thousand away. The search costs 6 thousand and, if the product exists, finds it 80% of the time. Searching pays when the waste avoided exceeds the cost:

$$ p \cdot 0.8 \cdot 60 > 6 \quad\Longleftrightarrow\quad p > 12.5\% $$

Anyone who thinks there is more than one chance in eight that the idea exists already ought to look. It is a low bar, and people who have fallen in love with an idea tend to think they are under it.

And if the search finds nothing? The team cannot conclude "it does not exist". If it believed 50% before, updating gives

$$ P(\text{exists} \mid \text{not found}) = \frac{0.5 \cdot 0.2}{0.5 \cdot 0.2 + 0.5} \approx 17\% $$

It fell from one in two to one in six. That is a good reason to go ahead with a small test, and a bad reason for a five-year contract.

## How long will the piece go on being yours?
Now the decision. The map says "the piece is at custom built and is moving right". What does that change in the sum about building? The model below is the lesson's, with invented numbers.

Building costs $B$ once. While the market offers nothing standard, having your own piece saves $s$ a year compared with using a generic product that gets the hills wrong. Each year there is a chance $q$ that a standard offer as good as yours appears. When it does, the saving ends: you and those who bought pay the same. Next year's money is worth $\delta$ of today's, with $\delta < 1$.

::: teorema How much it is worth spending to build
With a constant chance $q$ and the first saving received in the first year, building pays when

$$ B < \frac{s}{1 - \delta + \delta q} $$
:::

::: demonstracao An equation that calls itself back
Let $V$ be the expected value, today, of all the savings. In the first year you receive $s$. In the following year, with chance $1-q$, nothing has changed, and you are in the same situation, worth $V$. With chance $q$, the standard offer has arrived, and the remaining saving is zero. Hence

$$ V = s + \delta\left[(1-q)\,V + q \cdot 0\right] $$

Solving, $V\,(1 - \delta + \delta q) = s$. The factor in brackets is positive, because $\delta < 1$. Building pays when the cost is less than $V$.
:::

The table uses a saving of 120 thousand a year and $\delta = 0.9$.

| Chance per year, $q$ | Working | Years that count | Ceiling for building, in thousands |
|---|---|---|---|
| 0% | $1/0.10$ | 10.00 | 1,200 |
| 10% | $1/0.19$ | 5.26 | 632 |
| 30% | $1/0.37$ | 2.70 | 324 |
| 50% | $1/0.55$ | 1.82 | 218 |

The divisor is $0.1 + 0.9\,q$, and the ceiling is 120 times the years that count. Redo the 10% row on paper: $0.1 + 0.09 = 0.19$; $1/0.19 \approx 5.26$; $120/0.19 \approx 632$.

```svg alt="A curve falling from 1,200 thousand at zero chance to 632 at 10%, 324 at 30% and 218 at 50%. A dashed line at 400 thousand crosses the curve at 22%" legenda="Read the purple line: building costs 400 thousand. Left of the crossing, the ceiling is above the cost, and building pays. Right of it, building does not."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><path d="M62 34V250H388" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M62 182H376" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="6 5"/><polyline points="62 46 74 77 87 100 99 118 112 131 124 143 136 152 149 160 161 166 174 172 186 177 198 182 211 185 223 189 236 192 248 195 260 197 273 200 285 202 298 204 310 206 322 207 335 209 347 210 360 212 372 213" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="62" cy="46" r="6" fill="#facc15"/><circle cx="124" cy="143" r="6" fill="#facc15"/><circle cx="248" cy="195" r="6" fill="#facc15"/><circle cx="372" cy="213" r="6" fill="#facc15"/><text x="78.4" y="49.99999999999997" font-size="15" text-anchor="start" fill="#e6edf3">1,200</text><text x="136.0" y="140.56" font-size="15" text-anchor="start" fill="#e6edf3">632</text><text x="248.0" y="218.92" font-size="15" text-anchor="middle" fill="#e6edf3">324</text><text x="370.0" y="232.94" font-size="15" text-anchor="middle" fill="#e6edf3">218</text><circle cx="200" cy="182" r="7" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="205.764" y="168.0" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">break-even at 22%</text><text x="62" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="124" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">10%</text><text x="248" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">30%</text><text x="372" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="8" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">ceiling for building, in £ thousand</text><text x="388" y="294" font-size="15" text-anchor="end" fill="#a9b7c6">chance per year that the market catches up</text></svg>
```

If the piece were yours for ever, it would be worth spending up to 1,200 thousand. With a 10% chance a year of the market catching up, the ceiling falls to 632. With 30%, to 324. **The evolution axis enters the sum as a deadline**: it shortens the time you have to recover the investment.

Nobody knows the value of $q$. So turn the question round. If building costs 400 thousand, which $q$ makes the sum break even? Solving, $q^{*} = \left(\tfrac{s}{B} - (1-\delta)\right)/\delta = (0.30 - 0.10)/0.9 \approx 22\%$ a year. The discussion becomes: "do we believe that the chance of something good and ready-made appearing, in each year, is below 22%?". That is the same as expecting it, on average, in four and a half years. It is a question that a team can discuss with facts.

## Leaving costs money too, and the map does not draw the exit
The model assumed that when the standard offer arrives, switching is free. Suppose that leaving your own piece costs $S_p$, that leaving the generic product costs $S_g$, and that in both cases switching is still worth it. The same sum gives

$$ B < \frac{s - \delta q\,(S_p - S_g)}{1 - \delta + \delta q} $$

With $q = 30\%$ and an exit 100 thousand more expensive on the side of your own piece, the ceiling falls from 324 to 251 thousand. The opposite holds too: if the generic product ties you down more, because it keeps the data in a format of its own, building becomes more attractive. The map shows evolution. The cost of leaving has to be written beside it, because neither axis carries it.

## Waiting pays only if you learn something while you wait
Between building and buying there is a third option, which meetings treat as weakness: waiting. **Real options** theory says that when an investment cannot be undone and the uncertainty will shrink, putting it off has value. It contradicts transaction costs on precisely this point [@crook2013, p. 67].

In this lesson's model, with $q$ known, waiting a year never helps. If building is worth $V - B$ today, next year it will be worth the same, with chance $1-q$ and with the discount $\delta$: always less. Whoever waits without learning loses.

Now suppose the team does not know which world it is in. There is an even chance of a slow market, with $q = 5\%$, and of a fast one, with $q = 50\%$. Building costs 400 thousand. By the formula, the piece is worth 828 thousand in the slow market and 218 in the fast one.

| Decision | Sum, in thousands of pounds | Expected value |
|---|---|---|
| Build now | $(828 + 218)/2 - 400$ | 123 |
| Use the generic one for a year, find out the type of market and only then decide | $0.9 \cdot 0.5 \cdot 0.95 \cdot (828 - 400)$ | 183 |

Waiting wins, because it avoids building in the wrong world. The whole gain comes from the phrase "find out the type of market". Without a plan for learning (which supplier to follow, which test to repeat, on which date to look), the second row of the table does not exist. That is why the decision in the first pass has a review date every six months.

::: limite What the model simplifies
The chance $q$ is constant, the arrival is all at once, and the saving does not change over time. In real life, products arrive little by little and your piece improves too. Building may teach something that is useful elsewhere, which raises $s$ in a way that is hard to measure. Use the sum to find the right question, not to decide for you.
:::

# linhas
## The method, read at its source, has three steps and a request for argument
Wardley's book describes building the first map in three steps [@wardley2018, ch. 2]. They are worth following closely, because shortened versions tend to skip the hard part.

1. **Need.** Set the scope (a tea shop, a company, a country) and write what the user needs. The book warns of a trap: writing the company's need, such as making a profit, in place of the user's.
2. **Chain.** Ask, for each need, which components support it, and repeat the question for each component, until you reach what lies outside the scope. Someone who buys electricity from the grid does not have to open the box called "power".
3. **Map.** Add the horizontal axis and move each component to its stage, with questions: how common and how well defined is it? Do all the competitors use one? Does it exist as a product or a service?

There is a fourth move, which the text treats as no less important than the others: show the map and ask to be challenged. He suggests doing this in a group, in a few hours, and giving the exercise up if in three or four hours it raises no new questions [@wardley2018, ch. 2]. A stopping rule written by the author himself is rare in a strategy method. Use it.

A piece may be an activity, a practice, data or knowledge, and each type has its own names for the stages [@wardley2018, ch. 2]. That matters at the market. "Predict leftovers" may be new as an activity, while the statistical practice underneath may be old and well known. If the team marks only "genesis", it will overestimate the risk. If it marks only the practice, it will underestimate it.

## Where the stages came from, step by step
The most quoted and least read part of the method is the origin of the axis. It is in chapter 7, and the author tells it frankly, guesses and sleepless nights included. In short [@wardley2018, ch. 7]:

1. He tried to explain change by adoption over time and could not.
2. He noticed that publications about a novelty change their vocabulary. First they speak of the wonder. Then, of how to build it. Then, of operating, maintaining and choosing between models. Finally, only of its use.
3. He sorted 9,221 articles into those four types, by the words they used.
4. With the types in the middle, he built a scale of **certainty**. He called 100% the moment when use comes to dominate the publications.
5. At that same moment, he looked at the size of the market and called it 100% **ubiquity**, whether it was 2% of the population or three devices each.
6. He went back in time with both rulers and plotted one against the other. The activities seemed to follow the same path.

Steps 4 and 5 deserve a pencil mark. The two rulers are set to read 100% at the **same** point. Keep that in mind: further on, a simulation shows what that choice does by itself.

## The book says what the method cannot do
Critics of the maps sometimes attack promises the author never made. Three caveats are in the text itself [@wardley2018, ch. 7].

- **The exact position is known only afterwards.** You cannot know precisely where a piece is on the curve until it becomes a commodity. Before that, you use a table of characteristics and weak signals.
- **The current map is a consensus.** It can be influenced by the bias of those taking part, so it needs to be transparent and open to challenge.
- **The axis is not time.** The curve does not say when. For dates, the author turns to signals from outside the map, such as the change of vocabulary in publications, and speaks of probability [@wardley2018, ch. 9].

There is a fourth, in chapter 3, which is remarkable. The author recognises that someone may find the reasoning **circular**: the stages have different characteristics, and the table that tells you which stage a piece is in was built from those characteristics. He calls the objection reasonable and points to the origin of the axis as his answer [@wardley2018, ch. 3]. The answer is worth only as much as the study of the articles.

## An evidence card makes a position open to challenge
The request for transparency becomes a practice with one card for each important piece. This is the card for the arrival time, filled in with invented data. The form of the card is this lesson's suggestion.

| Field | Arrival time |
|---|---|
| Need it serves | Not losing the morning waiting at home |
| Type | Activity, supported by street data |
| How many sell it today | Four companies; none tested on hills |
| Contract and price | They differ; only one has a public price |
| Description | Three of the four use the same name |
| Independent readings | 1, 2 and 1; middle 1; spread 1 |
| What would change our minds | One of them missing by under 10 minutes in 20 of our deliveries |
| Cost of leaving, if we buy | Exporting routes; no deadline in the contract |
| Who searched, where and when | Two people, internet search and three phone calls, December 2026 |
| Review | June 2027 |

The two rows that change decisions most are "what would change our minds" and "cost of leaving". The first stops the map from becoming a belief. The second keeps what the axes do not keep. The row about who searched protects against another mistake: "nobody sells it" almost always means "we did not find it in two hours".

In the Brazilian public sector, half of this card is already required. The procurement act asks for a preliminary technical study that describes the **need** and includes a **market survey**, defined as the analysis of the possible alternatives, with the technical and economic justification for the choice. Whoever leaves the survey out has to justify its absence [@lei14133, art. 18, §§ 1 and 2]. The need is the top of the map. The survey is the horizontal axis, in the language of public administration. What the law does not ask is what would change the decision, and that row can be added on your own account.

## Join the stage to the dependence before deciding
Fine and Whitney drew a matrix with two questions: do you depend on the supplier for capacity or for knowledge? Can the piece be cleanly separated from the rest? The best case for buying is to understand the piece and be able to plug it in, with several suppliers. The worst is not to understand what you are buying **or** how to integrate it. Between the two there is a trap: buying a separable piece that you do not understand from a partner who could take your place [@fine1996, p. 22].

The map answers a third question, that of the stage. Crossing the two avoids both exaggerations: "it is a commodity, so buy without looking" and "it is strategic, so build".

```svg alt="A four-cell grid. Common piece that can be swapped: buy. Common piece that locks you in: buy with an exit. Own piece that can be swapped: buy to learn. Own piece that locks you in: build or wait" legenda="Choose the row by stage and the column by the cost of leaving. The map answers only the row. The yellow cell is the most surprising one: the piece is common and still locks you in."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="152" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">can be swapped</text><text x="308" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">locks you in</text><rect x="78" y="38" width="148" height="126" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="152" y="72" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">buy</text><text x="152" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">watch the price</text><text x="152" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">like the canvas</text><rect x="234" y="38" width="148" height="126" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="308" y="72" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">buy</text><text x="308" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">with an exit</text><text x="308" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">already tested</text><rect x="78" y="174" width="148" height="126" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="152" y="208" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">buy</text><text x="152" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">only if it</text><text x="152" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">teaches the team</text><rect x="234" y="174" width="148" height="126" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="308" y="208" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">build</text><text x="308" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">or wait,</text><text x="308" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">with a date</text><text x="38" y="92" font-size="15" text-anchor="middle" fill="#a9b7c6">common</text><text x="38" y="112" font-size="15" text-anchor="middle" fill="#a9b7c6">piece</text><text x="38" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">own</text><text x="38" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">piece</text></svg>
```

| | The supplier can be replaced | The supplier locks you in |
|---|---|---|
| **Common piece** | Buy and watch the price. This is the canvas | Buy with a tested exit plan. This is where the cloud and the payment system live |
| **Your own or new piece** | Buy only if it teaches something; keep whoever understands it | Build or wait. Depending here means handing over the spice mix |

The table is this lesson's synthesis. The top right corner is what the map alone does not show, and the next part brings a measurement of one of them.

## How to read the map somebody else has brought
You will see more finished maps than maps being born. Five questions, in this order, separate an instrument from an illustration.

1. **Who is at the top, and with what need?** If the top is the company itself, the map tells you what it wants to sell.
2. **Which piece would change the decision if it moved one square?** It is almost always one or two. The rest is scenery.
3. **What is the fact behind that piece's position?** Ask for the card. "Everybody knows" is a single reading, repeated.
4. **How much does it cost to leave it?** If nobody knows, the decision is not ready yet.
5. **What would make you redraw it?** A map with no answer here is an opinion in a frame.

The second question is the one that saves most time. Arguing about the position of twenty pieces takes an afternoon. Arguing about two takes fifteen minutes and changes the same decision.

## A manufacturer facing the piece that became common
What is it like to decide this from the inside, with no map at all? Kristie Burnham spent six and a half months in Dell's procurement area and told the story in a master's dissertation at MIT, in 2002. The company designed some of its servers in-house and had them made outside. With the technology becoming the same across brands and margins shrinking, the question was whether it still made sense to **design** [@burnham2002, p. 8-9].

The answer was split by segment. Management approved starting to buy the design ready-made in the cheapest line, defining what to standardise without losing the difference, and choosing a **second source** so as not to be tied to the first. The existing supplier won the first product, and the mere existence of the second already strengthened the negotiation [@burnham2002, p. 77-78].

Three things in that account are useful to the market. The unit of decision was the piece **in a segment**, not "servers". The exit was planned before the entry. And the author foresaw the human cost: engineers proud of designing would move to managing programmes, a difficult change for any engineering culture [@burnham2002, p. 79]. The account is by someone who did the internship with the company's sponsorship, and it ends at the approval. The result is not there.

## The cost of leaving already has a legal text, and it works as a model
The "locks you in" column of the grid is not destiny. In 2023, the European Union passed the Data Act, which treats switching cloud provider as a right of the customer. We read articles 25 and 29 in a reproduction of the official text. They require a written contract with minimum clauses [@dataact2023, arts. 25 and 29]:

- **Notice** of at most two months to request the switch.
- **Transition** of at most 30 calendar days after the notice, with reasonable help from the provider and continuity of service. If that is technically unfeasible, the provider has to justify it and propose a period of no more than seven months.
- **Data retrieval** for at least 30 days after the transition.
- **An end to switching charges** from 12 January 2027. Until then, only the cost directly linked to the process.

This rule applies to the European market. In Brazil, an organisation cannot invoke it against a supplier, and it can **copy the structure** into its own contract: notice period, transition period, data format, retrieval window, charge. Those are five lines that turn "a commodity that locks you in" into "a commodity with a door". Banks have a rule of their own on contracting cloud services, covered in [aula:contratonuvem]. The person who drafts the clause is the lawyer.

The law solves the contract side. The British authority also describes technical barriers [@cma2025, p. 5], and no clause rewrites a system that works only with one provider's exclusive services.

## A public case: the railway that mapped its own technology
In April 2014, James Findlay, then head of technology at High Speed Two, the British public company behind a high-speed railway, told a government blog how he used the maps. The context was fast growth, fixed deadlines and requests that seemed to fight each other: cut cost, be agile, take no risks [@findlay2014].

The map put on the same sheet the engineering visualisation, new and valuable, and computing power, which was already bought as a service. According to him, the conversation with people from outside technology improved, and from it came choices about method, open standards and ways of buying. The text itself warns that it was too early to know the benefits [@findlay2014].

Read the case with an eye on who is speaking. It is the person who adopted the method, not long after adopting it, on a government channel. James Duncan, the co-inventor according to Wardley, worked at the time in the body that ran the blog, and the text says so. None of this makes it false. It shows that the map **opened a conversation**, which is what such accounts usually show. Whether the choices were better than they would have been without the map, the text does not say, and does not try to.

# quebre
## Two rulers set at the same point agree by construction
Go back to the origin of the axis. Certainty and ubiquity only grow, and both were defined to read 100% at the same moment. The author saw a strong correlation between them and read it as a sign of a common path [@wardley2018, ch. 7]. How much of that correlation would come free?

It can be tested. For this lesson we drew 2,000 pairs of series with no relation to each other. Each series only climbs, in 40 random steps, and is divided by its own final value, so that it ends at 100%. Then we measured the correlation of each pair.

| What was measured in 2,000 unrelated pairs | Correlation |
|---|---|
| The middle one, with half the pairs above and half below | 0.984 |
| The lowest of all | 0.896 |

You can see the effect with an ordinary die and a spreadsheet. Throw it six times for each series and keep a running total. One example:

| Throw | Series A, die | A, running total | Series B, die | B, running total |
|---|---|---|---|---|
| 1 | 2 | 2 | 6 | 6 |
| 2 | 5 | 7 | 1 | 7 |
| 3 | 1 | 8 | 4 | 11 |
| 4 | 6 | 14 | 2 | 13 |
| 5 | 3 | 17 | 5 | 18 |
| 6 | 3 | 20 | 2 | 20 |

Both end at 20, which becomes 100%. The die for series A knew nothing about the die for series B, and one was nearly always high when the other was low. Even so, the correlation between the two running totals is 0.967. Dividing each column by its own end does not change that number, because correlation does not depend on the unit. What the division does is put both lines on the same drawing, ending at the same point.

The median correlation between **unrelated** series is 0.984, and the lowest of the 2,000 pairs is 0.896. Any two things that only grow, set to finish together, seem to follow the same path.

```svg alt="Three uneven lines, drawn separately, start at zero and finish at the same point, marked with a circle at 100%" legenda="The three lines have no link to one another. They seem to follow the same path because they can only climb and because each was divided by its own end."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M50 34V248H388" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><polyline points="50 248 63 247 77 241 90 238 103 232 117 225 130 225 143 225 157 210 170 208 183 207 197 153 210 149 223 134 237 130 250 123 263 122 277 115 290 98 303 94 317 83 330 75 343 75 357 64 370 58" stroke="#6aaeff" stroke-width="3" fill="none"/><polyline points="50 248 63 245 77 245 90 223 103 218 117 207 130 188 143 179 157 157 170 154 183 143 197 139 210 119 223 104 237 104 250 103 263 102 277 79 290 76 303 71 317 69 330 66 343 64 357 62 370 58" stroke="#34d399" stroke-width="3" fill="none"/><polyline points="50 248 63 246 77 239 90 236 103 226 117 218 130 196 143 191 157 191 170 181 183 163 197 150 210 146 223 140 237 139 250 129 263 124 277 123 290 122 303 110 317 73 330 73 343 62 357 59 370 58" stroke="#f472b6" stroke-width="3" fill="none"/><circle cx="370" cy="58" r="9" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="50" cy="248" r="9" fill="none" stroke="#facc15" stroke-width="3"/><text x="352" y="40" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">all at 100%</text><text x="376" y="226" font-size="15" text-anchor="end" fill="#e6edf3">three unrelated series</text><text x="376" y="272" font-size="15" text-anchor="end" fill="#a9b7c6">time</text><text x="50" y="290" font-size="15" text-anchor="start" fill="#facc15">the ends were set by whoever measures</text></svg>
```

The phenomenon has a history. In 1926, Udny Yule showed that unlinked series in time produce high correlations, and only in 2016 did a mathematical proof appear of the size of the effect for independent random walks: the standard deviation of the correlation is almost 0.5, so that large values, positive or negative, are common [@ernst2016]. The case here is stronger still, because the series cannot go down.

::: limite What the simulation proves and what it does not
It does not repeat Wardley's study, because we did not find the data on the 9,221 articles published in this search. It does not prove that evolution is false. It proves that a high correlation, **in that design**, does not work as evidence for it. The evidence would have to come from somewhere else: from the order of the stages in new cases, or from predictions written down beforehand.
:::

## "Everything evolves, if it survives" is a sentence that is hard to knock down
The central rule says that every piece moves to the right while there is competition, and the book adds: everything evolves, and not everything survives [@wardley2018, ch. 3]. Think about what would count as a counterexample. A piece that stood still? There was no competition. One that vanished? It did not survive. One that went back to being handmade? It is a different piece. With those three ways out, the sentence runs almost no risk, and a claim that runs no risk tells you little.

Compare it with people who did take the risk. Farmer and Lafond show three sources of energy on opposite paths. The price of coal, adjusted for inflation, wavered for a century and a half with no clear trend. The cost of nuclear electricity rose two or three times over the period they looked at. The solar module fell by about 10% a year from 1980 [@farmer2015, p. 2]. Cost is not the same as evolution in Wardley's sense. The contrast teaches something even so: "it will mature" does not entitle you to say "it will get cheaper", and many people make that leap when they read a map.

::: definicao A version that can turn out wrong
Choose 30 pieces today. Write down each one's stage with three independent readings and the date. Say which will have changed stage in three years and which will not. Three years from now, ask **other** people, without showing them the prediction, to place the same 30. Compare the result with a naive guess: "nothing changes". If the map does not beat that guess, it was good for conversation, not for prediction.
:::

Wardley did leave something close to this on paper. In 2014 he published a calendar with nineteen technologies, from cloud infrastructure to new materials, and the period in which each would become industrialised [@wardley2018, ch. 9]. That is more than most strategy methods risk. What is missing is the checking. The book gives no criterion for saying whether a row came true, and the case of intelligent agents shows the problem: the text speaks of some time between 2025 and 2030, and the figure puts the label of the change in the period after that. With no written criterion, both dates will do. Part of the calendar is already due. Writing the criterion today and handing the rows that are due to people who have never seen the figure is a small piece of research, and it fits the plan above.

## Perhaps it is not a road but a cycle
There is a rival theory of the movement. Fine and Whitney looked at the computer industry and saw it swing back and forth. In the 1970s, a few companies did everything, from the processor to the program. In the 1980s, with the personal computer assembled from parts, the sector opened into layers, each with many competitors and interchangeable pieces. Then whoever dominated one layer began to advance on its neighbours and to join everything up again in a package of their own [@fine1996, p. 24-27].

The engine is interesting, because it runs on the commodity itself. When a piece becomes common, the profit in it disappears, and the company that makes it gains a reason to **go back** to integrating and to sell something nobody can copy. Standardisation creates the pressure that undoes it [@fine1996, p. 26-27].

::: debate Straight line or cycle?
Wardley would say that there is room for both: the activity evolves to the right, and new pieces are born on the left on top of it. Fine and Whitney would say that the same layer may stop being interchangeable. The difference changes the bet. On the straight line, waiting favours the buyer. In the cycle, someone who waited too long may find the common piece **inside** a closed package.

Both sides rest on chosen cases. Fine and Whitney themselves call their ideas observation, speculation and extrapolation, and say it remains to be seen how much of it is true [@fine1996, p. 29].
:::

## Some companies built on purpose what everybody else bought
If the map were a decision rule, nobody would build a piece that can be bought ready-made. In the 1990s, Fine and Whitney found successful companies doing exactly that. Many Japanese manufacturers bought a good share of the components in their products and **made** their own machines and their own design programs. American ones of the same size tended to do the reverse [@fine1996, p. 3-4].

Their explanation does not appeal to national culture. Manufacturing infrastructure separates badly from the rest, and building it keeps the **opportunity to learn** in-house. Honda, for example, tested new technology for a year in its plants in Japan and a year in those in the United States, and only then offered the equipment for sale [@fine1996, p. 22-23]. The value was not in the machine, which resembled others. It was in knowing how to connect it to the process.

The picture is thirty years old, mixes sectors and was drawn from observation, as the authors warn. Even so, it corrects a reflex. Before applying "commodity, so buy", ask: "what do we learn by doing it, and where else is that useful?". If the answer is "nothing" or "nowhere", the reflex was right.

## Sometimes what pushes the piece is a rule, not competition
In the book, the force that moves everything to the right is competition among those who buy and among those who sell [@wardley2018, ch. 7]. Brazil has a case in which the force was another one. In August 2020, the Central Bank created Pix, an instant payment scheme, and approved a single set of rules. Taking part was **mandatory** for authorised institutions with more than 500 thousand active customer accounts [@pix2020, art. 3]. Instant transfer, which used to depend on what each bank offered, was given a definition, rules and reach by regulation.

For anyone drawing a map, this adds a question to the card: "could somebody with rule-making power standardise this piece?". A bank that in 2018 had invested heavily in an instant transfer system of its own, counting on years of advantage, would have had the deadline in the earlier sum cut short by an administrative act.

What happened to the older pieces is surprising too. The map's intuition is that the more evolved version replaces the previous one. Matheus Sampaio and José Renato Ornelas, in a Central Bank paper, used floods as an almost random push to the use of Pix. The effect was one of **complement**: 1% more active users came with 4.5% more bank wires and 5.7% more payment slips [@sampaio2024, p. 3]. The authors read this as new people entering the banking system. The study deals with the first years and with the effect around floods. It does not say what happens to the bank wire in ten years.

## Six years building what the market learned to sell
The deadline theorem has a real case of its own size. In 2007, the BBC began a programme to produce and archive television in digital form. It decided to build a custom system, because the products on sale at that moment did not do what it wanted [@nao2014, p. 6]. Looking only at that day, the piece was well placed.

The first supplier left in 2009, by agreement, after 18 months of development had been used up. The BBC took the building in-house and, according to the British audit office, **did not assess** the value and risks of that path against the alternatives [@nao2014, p. 6-7]. Delays grew, and teams lost confidence. When work on the production tools was suspended, in December 2012, the teams were already using **off-the-shelf software** [@nao2014, p. 30].

The programme was cancelled in May 2013. The BBC estimated the spending at £125.9 million and the net cost to licence fee payers at £98.4 million [@nao2014, p. 4]. Part of the switch had been made without anyone deciding it, by people who needed to work.

Two readings fit here, and both are worth keeping.

- **By the map.** The 2007 position was right and it expired. What was missing was placing the piece again in 2009, when the supplier left. That was the day to ask once more how long the piece would be theirs alone.
- **By management.** The report also points to control that was inadequate for the programme's size and to more attention to technology than to changing the way of working [@nao2014, p. 8]. A perfect map would not have fixed that.

The document is a four-week review, resting mainly on reviews that the BBC itself had commissioned [@nao2014, p. 5]. It did not test what would have happened had they bought. For your team, it leaves a cheap rule: **every supplier exit reopens the map**.

## Common does not mean replaceable: the case of the cloud
Cloud computing is the favourite example of the commodity stage. The book uses it that way, with the arrival of Amazon EC2 in 2006 as the utility version of what used to be bought as machines [@wardley2018, ch. 7]. If it were like the socket on the wall, changing supplier would be routine.

The United Kingdom's competition authority, the CMA, investigated that market and published its final decision in July 2025. **Fewer than 1% of customers switch provider each year** [@cma2025, p. 5]. In infrastructure, each of the two largest suppliers had between 30% and 40% of the market in 2024 [@cma2025, p. 2]. The barriers it describes are contractual and technical: a charge for taking the data out, different interfaces, a lack of people with transferable skills [@cma2025, p. 5]. The conclusion was that competition is not working well.

The follow-up of October 2026 shows that the matter is alive. The two companies now let data leave free of charge for those who switch, with a longer window. Uptake was still limited, and the authority says it goes on hearing that customers face material barriers [@cma2026, p. 4 and 7-8].

Notice what failed and what did not. The stage was right: the service is common, standardised enough, with ample supply. What does not follow is "buy and stop worrying". In that market, the piece moves to the right **and** the customer is locked in. It is the top right corner of the earlier table, with a number beside it.

The suppliers' defence is part of the picture too. Little switching may reflect satisfaction, and the same decision records that customers recognise quality, innovation and advantages over having their own machines [@cma2025, p. 3]. The authority weighed that and concluded that the barriers matter. Another authority, in another market, might conclude otherwise.

## Commodity does not mean stable either
The second common leap is "if it is a commodity, it is predictable". Computer memory of the DRAM kind is a textbook case: a specification standardised by a committee, little difference between brands. Kyung Ho Lee studied the sector in a master's dissertation at MIT. The price fell on average by 27% a year over the product's history. The average hides the shocks: there was a year with a fall of 55.6%, a year with a fall of 8.1% and a year with a **rise** of 8.9% [@lee2013, p. 10].

The number of manufacturers, which had once been in the dozens, was around ten, and four of them accounted for 95% of output [@lee2013, p. 12]. Standardisation removed the difference between products, squeezed the margin and, in the downturns, removed manufacturers. Someone buying a piece well to the right of the map may be buying from a few.

For the decision, this adds a question to the card: "how many **independent** suppliers would be left if one went?". Four brands that resell the same factory count as one.

## Research on the method is small, and almost all of it is by people who use it
We looked for studies measuring whether organisations decide better with Wardley maps. We found none with a comparison group in this search. What there is, is this.

| Work | What it is | What it allows you to say |
|---|---|---|
| Bagchi and Sharma, 2024 | One case: a small manufacturer that implemented a management system and abandoned it | The map helped to see what was missing, **after** the fact [@bagchi2024] |
| McLeod, 2025 | A proposal to join maps and enterprise architecture, with a prototype | It is possible; it still needs testing, says the author himself [@mcleod2025, p. 11] |
| Hruby and Kiehn, 2021 | A comparison with a business ontology | The map describes conversion, not the exchange of value [@hruby2021, p. 3] |
| Kay and Sun, 2024 | A teaching article for medicine, with one example | It illustrates the use and lists risks, such as subjectivity [@kay2024, p. 51] |
| Findlay, 2014 | An account of use in a public company | It opened a conversation; too early to speak of benefits [@findlay2014] |
| Wardley, 2012, told in his own book | More than 160 Silicon Valley companies, scored for awareness of the market and for initiative | Those scoring high on both gained more value, in the author's reading [@wardley2018, ch. 11] |

Hruby and Kiehn's article repeats a strong claim: companies with a map are said to have adapted better to the start of the pandemic. The source is a consulting body linked to the subject, cited with no study [@hruby2021, p. 1]. When that sentence turns up on a slide, ask for the method.

The first row deserves a remark. A single case analysed after the failure runs the risk of hindsight: knowing that the project failed, any tool finds gaps. The missing study is the one that draws the map **before**, keeps it in a sealed envelope and opens it at the end.

The last row deserves another, because the book leans on it to say that situational awareness and performance go together [@wardley2018, ch. 11]. The same person did the interviews, gave the scores and read the chart. The market value compared was that of the seven years **before**, and a company that was already growing may look more aware in an interview. The figure shows regions of rise and fall, with no effect size and no test. The author speaks of weak evidence [@wardley2018, ch. 11].

The book itself holds the fact that changes the reading. In an informal survey of around 600 companies, only four had anything like a map, and those were mental models [@wardley2018, ch. 18]. If hardly anybody was mapping, the 2012 study measured how well companies understood their own market. It did not measure the effect of drawing maps. The deduction is the lesson's.

## A drawing persuades more than it explains
If there is no proof that the map improves the decision, there are clues about what a drawing does to a room. Sebastian Kernbach, Martin Eppler and Sabrina Bresciani presented the same strategy to 76 managers, with the same text in three formats: a bulleted list, a visual metaphor and a diagram over time. Those who saw a drawing paid more attention, remembered better and **agreed more** with the strategy. In understanding, there was no significant difference [@kernbach2014].

Read the last two sentences together. The drawing raised agreement without raising understanding. For someone who wants to persuade, that is excellent. For someone who wants to decide well, it is a warning: a room nodding at a handsome map may be accepting, not understanding. The experiment did not use Wardley maps, and it showed a finished strategy instead of building one in a group. The transfer is this lesson's hypothesis.

Paula Jarzabkowski and Sarah Kaplan give the broader explanation. A strategy tool is not neutral: it highlights some things and erases others, and whoever chooses it may use it to advance an interest of their own, gain legitimacy or close an argument [@jarzabkowski2014, p. 5-6 and 22]. The authors propose that we stop asking whether the tool was used "correctly" and look at the various results of using it. A map may fail as a prediction and work as an agreement between two directors. It may also work very well for whoever holds the pen.

::: exemplo Three signs that the map has become an argument
The proposing department's piece is always at genesis, and its rival's at commodity. Evidence cards turn up only for the disputed positions. The map changed after the decision, not before.
:::

## Two maps of the same market, and who holds the pen
On Thursday, there are two maps on the wall at Feira da Serra. They were made in the same week, by serious people, about the same pieces.

| Piece | On the map by Talita, from deliveries | On the map by Jonas, from the stalls |
|---|---|---|
| Arrival time | Custom built: build | Product: buy |
| Predict leftovers | Product: buy | Genesis: build |

There is money to build **one**. Each map says to build the piece that belongs to whoever drew it. Look again at the three signs in the example above: the first is on the wall.

It would be comfortable to conclude that both cheated. That is not what happened. Talita tested two route products on the hills and saw both go wrong. Of the programs that predict leftovers, she has read only the advertisements. Jonas did the opposite. He throws food away every week and has listened to three salespeople who know nothing about street markets. About routes, he has read the advertisements. Each knows the faults of what is on offer in their own area and the promises of what is on offer in the other. An honest map made from one side only comes out crooked all the same.

### "And you, Marli, who do you work for?"
Marli is going to merge the two maps into one. Before she starts, Jonas asks. Her hours come out of the deliveries budget, and everybody knew it without saying so.

Marli has three reasonable ways out.

**Declare it and carry on.** "My hours are paid by Talita. I'll do my best to be fair." That is the custom, and it seems enough.

**Step out.** Bring in somebody from outside to draw everything. It costs three weeks, and that person knows neither the hills nor the tomatoes.

**Declare it and put the pen down where it decides.** Marli leads the conversation and draws the pieces nobody disputes. For the two in dispute, Talita looks for facts about predicting leftovers, and Jonas, about arrival time. Then a neighbouring cooperative, which gains from neither, places the pieces by reading only the cards, without knowing who wrote them.

### Does declaring an interest help or get in the way?
The first way out has a measured problem. Daylian Cain, George Loewenstein and Don Moore showed, in an experiment, that people who receive advice make too little allowance for the adviser's interest, even when told about it. And that the declaration can make the advice worse: those who have declared feel they have done their duty and exaggerate more [@cain2005].

The story does not end there. In 2019, Sunita Sah published a series of studies in which declaring sometimes raised and sometimes lowered the bias. It depended on what people took to be the custom of the place: "those who consult me come first" or "everyone for themselves". Among finance and medical professionals, declaring **generally lowered** the bias [@sah2019].

I read the abstracts of both, and neither deals with maps. Together, they suggest that Marli's declaration is necessary and does not close the matter. It works better where people already expect whoever leads to serve the whole room. And it is no replacement for a reading by someone with nothing to gain.

### What was decided
Marli chose the third. The swapped cards brought one surprise on each side. Jonas found a route service that lets you mark hills. Talita discovered that no leftovers program reads sales made in cash. The neighbouring cooperative placed both pieces in "custom built". So the map did not break the tie. The decision moved to where it belonged: how many families are waiting at home, how much food is thrown away and who answers for the choice.

**The price.** One more week. Talita told Marli, a little hurt: "I pay for your hours and I came out with less than I had". Somebody from outside saw numbers the market doesn't usually show. And the room lost the comfort of letting a drawing decide on its behalf.

::: exercicio Declare it and put it down
You are leading a choice between two tools. One of them belongs to the area that pays your salary. Write your opening words in up to five sentences: the interest, what you will do, what you will **not** do, who will do it in your place and how somebody can challenge you.
:::

::: solucao
One example: "Before we start: I am paid by Operations, which prefers tool A. I will lead the conversation and look after the timing. I will not score anything or write the final comparison. The scores come from Vera and Caio, who use neither of them, and they receive the cards without the names of those who wrote them. If you think I pulled the conversation to one side, say so on the spot or to Joana, who answers for the decision."

**Marking, from 0 to 5.** It states the interest as a fact, and not as "I may have some bias" (1). It separates what you lead from what you do not decide (1). Somebody with no interest does the sensitive part (1). There is a way to challenge that does not go through you alone (1). It says who answers for the decision (1).
:::

**One step up.** A principal treats neutrality as an arrangement, and not as a virtue: she asks who pays, who chooses the pieces and who draws last, before promising to be impartial. Whoever runs the market has another question to answer. They opened a budget for "the most strategic piece" and asked each area to defend its own. Then they charged the hours of the person who builds the bridge to one of the areas, because that was where there was money left. The two crooked maps are the right answer to that request. Paying for the bridge with shared money costs little, and it is the kind of decision nobody notices until the day someone asks who Marli works for.

## The rival theory has more evidence, and its effect is small too
Transaction cost theory has been tested hundreds of times. Russell Crook and colleagues gathered 143 studies in a meta-analysis. The central predictions hold: specific assets, uncertainty about behaviour and frequency come with more integration. And organising in the predicted way comes with better performance, in a corrected correlation of **0.13** [@crook2013, p. 71]. The authors describe the ability of the theory as real and modest, and ask for it to be joined to others [@crook2013, p. 73].

One side result matters to the map. **Technological** uncertainty, the kind the map tries to draw, had almost no weight by itself in the choice between making and buying in the studies gathered [@crook2013, p. 71]. One reading is that people ignore it, and so the map fills a gap. Another is that it matters less than people say. The data do not separate the two.

A lesson in humility remains for any method. If the most tested theory on the subject explains a small slice of performance, no four-column chart will decide by itself.

## In Brazil, buying a lot came with delivering worse, in one of the years
The Brazilian public sector offers a rare measurement. In a master's dissertation at Fundação Getulio Vargas, Leonardo Alamy Martins crossed the level of outsourcing in the technology departments of 120 federal bodies with their capacity to provide digital services. In 2018, more outsourcing came with **less** capacity. In 2021, the relation did not appear, and only the ability to manage projects stayed linked to better results [@martins2022].

The author declares the limits: outsourcing was measured by an indirect indicator, and performance comes from the audit court's self-assessment questionnaire. A result that vanishes from one year to the next calls for care. What both years have in common is the inside piece: knowing how to run the project. It is Fine and Whitney's distinction, with Brazilian data. Buying capacity works when the knowledge stays.

Bruno Rebello interviewed managers in 20 federal institutions about how they produce software. He found a move away from the software factory model, which buys systems to order, towards joint teams. The model that fits depends on each body's internal capacity [@rebello2023, p. 157-159]. And Jaciane Costa, in a doctoral thesis at the Federal University of Rio Grande do Sul, studied seven companies and saw innovation appear in the relationship between client and supplier [@costa2012]. For the map, the three works say the same thing: the question does not end at "buy". It still has to say **with whom in-house** the piece is going to talk.

## Who is left out of the picture
The map starts from the user. Other people are left out of the drawing, and the decision falls on them.

- **Those who do the work.** Moving a piece to "buy" may mean the end of somebody's post. Dona Cida has kept the spreadsheet for 14 years. If the conversation calls her work a "commodity" without her in the room, the map has got both the stage and its manners wrong.
- **Those who work for the supplier.** The low price of a standard piece sometimes comes from badly paid work or from invisible content moderation. The axis has no place for that. The card may.
- **Those who use and do not pay.** Hruby and Kiehn note that the map distinguishes user from customer, and that it does not describe the exchanges between them [@hruby2021, p. 3-4]. In a public or free service, the person served may have no way of choosing another.

There is also the use of stages to classify **people**. The book proposes three attitudes, that of the explorer, that of the consolidator and that of the industrialiser, and recommends building teams with them in mind [@wardley2018, ch. 4]. As a reminder that different work calls for different methods, it helps. As a fixed label on a person, we found no evidence in this search to support it, and the risk is that of any label: it decides who is given the interesting task. Classify the piece. Ask the person.

::: limite When mapping is not worth it
When the decision has already been taken and the map will only decorate it. When there is a single alternative by law or by contract. When nobody in the room knows the market, because three guesses do not turn into evidence. And when the question is about time or money: a sum settles it, and the map delays it.
:::

# agora
## Exercises, from recognition to an exam question
::: exercicio Four sentences about the same piece
The local health centre uses an electronic diary. Say which of the four ideas from the first part (diffusion, evolution, maturity, age) each sentence describes: (a) "we have used it since 2015"; (b) "seven out of ten centres in the city have it already"; (c) "twenty companies sell it, with similar contracts"; (d) "reception gets one appointment wrong a month".
:::

::: solucao Only one speaks of the stage
(a) age, (b) diffusion, (c) evolution, (d) process maturity. Only (c) helps to place the piece on the horizontal axis. (b) misleads most, because it seems to speak of the market: it measures how many centres adopted it, not whether the activity is standardised. A custom built piece may be in seven out of ten centres, built seven times in different ways.
:::

::: exercicio Map or invention?
A team drew: person, at the top; "app", right below; "database", above the app; "cloud", on the right; "strong brand", on the left, with no line. Point out three problems using this lesson's definition.
:::

::: solucao Height, anchor and a loose piece
**Height.** The app needs the database, and the database is above it. The rule "if A needs B, A sits above" was broken. **Anchor.** There is a person, and the need is missing: "app" is what the team offers. **Loose piece.** "Strong brand" is related to nothing. Either someone writes which piece it depends on and which depends on it, or it goes. A fourth problem is the name "cloud", which lumps together processing, storage and services at different stages.
:::

::: exercicio How much to spend
A school wants to build its own enrolment system. It saves 50 thousand a year compared with the generic product, and $\delta = 0.9$. The team believes there is a 20% chance a year of a product appearing that meets the network's rules. (a) What is the ceiling for building? (b) The proposal costs 220 thousand. What chance a year would make the sum break even?
:::

::: solucao The sum and a question
(a) $50 / (0.1 + 0.18) = 50/0.28 \approx 178.6$ thousand. The proposal of 220 thousand passes the ceiling. (b) $q^{*} = (50/220 - 0.1)/0.9 \approx 14\%$. The school should build only if it believes the chance is below 14% a year, which is the same as expecting it in about seven years. A good answer ends with a search: who already sells to networks with a similar rule?
:::

::: exercicio Two scores and a boss
Five people placed the same piece: 2, 2, 2, 2 and 0. The director says: "four against one, it is a product". What do you ask before agreeing?
:::

::: solucao The lone score may be the informed one
The middle reading is 2, and the map may record 2. Two questions are still missing. Were the five readings independent, or did four people repeat the first? And what fact is behind the 0? If the person who gave 0 is the only one who has worked with the piece and saw that the products on sale do not cover the case, the piece has two parts, and the majority voted on one of them. A spread of 2 on the card is an invitation to split the piece.
:::

::: exercicio Find the circularity
A consultancy claims: "we studied 40 companies and, in all of them, the pieces at commodity had many suppliers and a standard price. This validates the stage model". What is the problem?
:::

::: solucao The criterion appeared twice
The pieces were placed at commodity **because** they had many suppliers and a standard price. Finding those characteristics afterwards is finding the entry criterion. It is the objection that the book itself calls reasonable [@wardley2018, ch. 3]. To test it, use one criterion to place and **another** to check. For example: place by the number of suppliers and check, two years later, whether the price fell or the contract became standard.
:::

## A qualifying question: the bus cooperative
::: exercicio Predicting how full the bus will be
Rota Mansa, a fictional bus cooperative, wants to tell people how full the next bus will be. The numbers are invented.

- **Readings.** Three people gave 1, 1 and 3 to "predict crowding". The one who gave 3 had seen two products at a trade fair.
- **Test.** One of the products was tested for two weeks on a flat route. It made few mistakes. On routes with a school, it was not tested.
- **Cost.** Building: 500 thousand. Buying: 90 thousand a year, with an exit penalty of two years of contract. Their own piece would save 110 thousand a year.
- **People.** The cooperative has two people who understand the turnstile data. One retires in ten months.
- **Rule.** The city council is discussing whether to require a single format for crowding data from every company. There is no date.

The management asks: build, buy or wait? Write an opinion of up to one page, with the decision, what is still unknown and the condition that would make you change.
:::

::: solucao A defensible answer and its rivals
**Split the piece.** Readings of 1, 1 and 3 point to two pieces: predicting crowding on an ordinary route, where there is already a product, and on a route with a school, where nobody has shown that it works. The middle reading hides that.

**The sum.** With $\delta = 0.9$, building for 500 thousand to save 110 thousand a year requires $q^{*} = (110/500 - 0.1)/0.9 \approx 13\%$ chance a year, or less, of the advantage ending. There are two products at the fair and a rule under discussion. It is hard to argue that the chance is that low. Building everything cannot be defended with these figures.

**The dependence.** If the person who retires takes the knowledge away, buying becomes dependence for knowledge, the worst corner of Fine and Whitney's matrix. The most urgent deadline in the case is the ten-month one, and it is on neither axis.

**One possible decision.** Buy for the ordinary routes, **only** with a one-year contract or a smaller penalty and with data exported in the format the council is discussing. Test the product on two routes with a school for a month. Put the two people to documenting the turnstiles now. Do not build for six months.

**Another defensible answer.** Build only the school part, on a small scale, arguing that it teaches the cooperative to judge suppliers and keeps the person who knows. It costs more and protects the knowledge. It is worth as much as the first, if it comes with a spending ceiling and a stopping date.

**What would change the conclusion.** The rule coming out with a date: waiting becomes cheaper. The school test going well: the reason to build disappears. The supplier refusing the export: buying loses its defence.

**Marking criteria (10 points).** Splitting the piece (2). Using the sum with an explicit $q$, without pretending to know it (2). Seeing the retirement as a knowledge risk (2). Dealing with the exit and the rule (2). Giving an observable condition for changing (2). Anyone who chooses "it is a commodity, buy" or "it is strategic, build" without these steps gets 4 at most.
:::

## On Monday: ninety minutes and six people
A script for the first map. The times are this lesson's suggestion.

1. **Beforehand.** Choose a decision that is still open. Invite someone who uses it, someone who operates it, someone who buys and someone who knows the market.
2. **Ten minutes.** Write the person and the need. If the sentence contains the name of a system, do it again.
3. **Twenty minutes.** Link the pieces downwards, only as far as what you control or buy.
4. **Fifteen minutes, in silence.** Each person places the pieces alone and writes one fact per position.
5. **Twenty minutes.** Compare. Talk only about pieces with a spread of 2 or more. Try to split each one.
6. **Fifteen minutes.** For the three pieces that change the decision, fill in the card, with the cost of leaving and what would change your minds.
7. **Ten minutes.** Write the decision, the review date and who was not in the room and ought to be.

If at the end nobody has changed their mind about anything, ask the question the method's own author asks: was the afternoon worth it? The book suggests dropping the practice in that case, and that honesty is one of the best things about it.

::: experimento A research project that fits in one term
**Question.** Do independent people place the same piece at the same stage, and does the evidence card raise agreement? **Method.** Twenty pieces described in half a page, without saying the stage. Forty people with experience in technology, drawn at random into two groups: one receives only the definition of the stages, the other also receives the card to fill in. **Measure.** Ordinal Krippendorff's alpha in each group, with a confidence interval by resampling. **Prediction recorded beforehand.** Agreement with the card is higher. **Threats.** Whoever prepares the descriptions may give the answer away unintentionally; pieces chosen for being famous inflate agreement; forty people from the same course do not represent the market. **Why it matters.** If agreement is low in both groups, any study that uses the position as data has to say who placed it.
:::

# lembrar
## What is settled, what is argued about and what nobody has measured
**Proved, within the assumptions.** The middle reading does not depend on how the stages are numbered. The longest path respects dependencies. With a constant chance of the market catching up with your piece, the ceiling for building falls in the form you derived.

**Measured.** Changing cloud supplier is rare in the United Kingdom [@cma2025]. Matching the arrangement to the features of the transaction comes with slightly better performance [@crook2013]. Presenting strategy with a drawing raises attention, recall and agreement, and not understanding [@kernbach2014].

**Expert opinion.** The list of stages, the rule that everything evolves, the recommendations of method by stage and the idea that the map improves strategy. They are useful, and they do not yet have an independent test that we have found.

::: debate Does a method without proof deserve to be used?
A rigorous person may say no: adopting what nobody has tested is fashion. Another may reply that almost no strategy tool has been tested, and that the real alternative is not a proven method but a conversation with no method at all. Jarzabkowski and Kaplan offer a third way out: ask what the tool **does** to the group, and not only whether it is right [@jarzabkowski2014, p. 3].

This lesson's position is practical. The map costs an afternoon. A map with cards leaves a record of what was believed, and that record lets you discover that you were wrong. It is worth the afternoon if the team goes back to it. If nobody is going to check, what is left is the effect of a handsome drawing on the room.
:::

## Open problems, with a path for each one
| Question | Who treats it as open | How to investigate | What threatens the answer |
|---|---|---|---|
| Does the map improve the decision? | McLeod asks for empirical validation of its use [@mcleod2025, p. 11] | Teams drawn at random to decide with and without a map, with the decision assessed blind | Laboratory decisions are short; real ones take time to give results |
| Is the position the same for different people? | Kay and Sun point to the subjectivity of placing [@kay2024, p. 51] | The project in the previous section | Famous pieces inflate agreement |
| Do sectors converge on a single design, and at what level? | Murmann and Frenken show that the literature does not even agree on the terms [@murmann2006] | Follow the parts of a product for decades, with the same definition at every level | Old data record the survivors |
| Why do so few people switch cloud, even with a lower charge? | The British authority is still following it, with a new assessment planned for 2027 [@cma2026, p. 4-5] | Compare switches before and after the contract change, by size of customer | The improvement may come from new tools, not from the contract |

The last row is the closest to those who work in architecture, because the data are being produced now. If switching stays rare without the charge, what locks people in is technical: interface, identity, trained people. In that case, the cost of leaving is decided in the design of the system, not in the negotiation with the supplier.

## What would make this lesson change its conclusion
The lesson recommends the map as an instrument for conversation and record, not for prediction. Two results would make it go further. A study with predictions written beforehand, in which positions on the map got the change of stage right more often than the guess "nothing changes". And an experiment in which teams with a map chose better, and did not only agree more.

One result would make it step back: finding that the position given by experienced, independent people is almost random. That would be the end of the horizontal axis as data. The chain of dependencies, the side of the map nobody argues about, would still hold.

To take away: start from the person, draw what each thing depends on, have everyone assess alone, write what would change your mind. And put, beside each common piece, the question the axis does not ask: **if I want to leave, how do I leave?**
