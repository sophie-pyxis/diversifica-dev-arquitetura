# ideia
## A technical article proves that it was possible, once, there
Rosana already has five questions on the wall. Before applying them, it is worth deciding what kind of thing she is reading, because Andorinha's text does four jobs at once:

- **Proof of possibility.** "Someone did it, and it worked." One occurrence is enough for that.
- **Case report.** "Under these conditions, at this price, this is what happened." Here you already need context.
- **Recommendation.** "Do it too." Now an argument is missing: that the case resembles yours.
- **Shop window.** "Look how well we work." The audience is anyone who might join, buy or invest.

An article is often excellent at the first job, fair at the second and silent on the third. Bento's mistake was to read a proof of possibility as a recommendation. The text recommended nothing. He finished the sentence by himself.

::: definicao A transferable report, in this lesson
A technical report helps another team to decide when it lets them rebuild five things: the **context** (size, team, constraint), the **mechanism** (why it worked), the **measurement** (what was measured, and against what), the **bill** (what it cost to build and to keep) and the **limit** (where it stopped working).

Without context you cannot compare. Without the mechanism you cannot adapt. Without the other three you cannot decide.
:::

The five questions on the wall cover almost all of that. What the definition adds is the **mechanism**. Andorinha gained because many requests read the same answer. If each school at Rio Fundo sees a different menu, the ready copy is used few times, and the gain vanishes even with the same number of requests. Someone who understands the reason knows what to ask about their own house.

## Who writes the texts you read
Anyone who types "cache" or "microservices" into a search engine gets a mixture. Mohamed Soliman, Kirsten Gericke and Paris Avgeriou classified 718 blog posts about architecture that Google returned. Open platforms accounted for 43%. Blogs of **technology vendors**, for 25%. Personal blogs, for 15%, and those of service companies, for 11% [@soliman2023, p. 5].

A Brazilian team looked at what academic research takes from this kind of material, known as grey literature. Fernando Kamei and colleagues, from public institutions in the country, examined nine reviews and the 384 such sources they used. Practitioners had written 32%. Consultancies and companies, 21%. Tool vendors, another 21% [@kamei2021b, p. 7]. Without these sources, several of the reviews' findings would have vanished or weakened [@kamei2021b, p. 1].

The two results fit together, and it is good to hold on to both. A large slice of what you read was written by someone who sells something. And this material carries knowledge that exists nowhere else.

## Why a company tells what it has learnt
It seems odd to give away a solution that took months. Oliver Alexy, Gerard George and Ammon Salter treated this as a choice: the company **reveals a part** of what it knows, on purpose, to change the behaviour of those around it, among partners, suppliers and competitors [@alexy2013]. If others adopt your tool, you gain people who already know how to use it and corrections you did not pay for.

The words that matter are **a part**. Whoever chooses what to show chooses what to leave unsaid, and that takes no bad faith. Paula, who wrote Andorinha's article, had 1,500 words, a boss who reviewed them and a week of stale prices on the screen that nobody asked her to mention. Treating every gap as a lie is as wrong as not seeing it.

## What stays with the neighbouring lessons
Taking a solution from one size to another, with a transfer sheet, belongs to [aula:transferir]. Deciding whether to split or join services is in [aula:micro] and [aula:monolito]. Assessing any source, by asking who and when, is in [aula:avaliarfonte]. How a cache works is in [aula:cache]. The product announcement, written to sell, is in [aula:anuncioia]. Here the text was written by people in the trade, for people in the trade, and nearly always with the wish to help.

# imagine
## The city guide gets the conditions right and hides the other travellers
**Where it works.** Nothing in the guide is a lie, and still it does not serve someone with a pushchair. The missing conditions are the ones the author never noticed: she had a car, and people with cars do not write "you need a car".

**Where it misleads.** On an outing, you can change course at midday. A cache in production, a new database or twelve separate services are not undone over lunch. The price of copying wrongly is higher, and it arrives later.

**What it hides.** The guide exists because the day went well. The person who tried the city in one day and finished at three in the afternoon, with a blister, wrote nothing. The story of the guide makes you think of one traveller. The other twenty are missing from the shelf.

# preveja
## We predict that articles show what usually happens
On Rosana's shelf there are eleven texts about caches. All eleven end well. The natural conclusion is that a cache usually works out.

Jerker Denrell studied that conclusion in management. People who learn by watching others see a skewed sample: the organisations that are left, and the success stories that books and magazines like. The ones that failed disappeared or changed course [@denrell2003]. Talking to students, he uses a deliberately absurd example: all successful people brush their teeth, and nobody thinks it was the toothbrush [@krakovsky2004].

His article goes further than "we need to see the failures". A **risky** practice that does not improve the average result can look better than a steady one when only survivors are seen [@denrell2003]. The next part does that sum with numbers. The effect has an awkward consequence for our field: what yields the most articles may be what varies the most, and not what helps the most.

David Strang and Michael Macy showed the next step with simulations. When companies that feel they are doing badly imitate the most successful, waves of adoption appear that look like real fads, **even if the practice is worth nothing** [@strang2001].

::: limite What these two works are
We read the abstracts, and an interview with Denrell on the website of the university where he worked. They are models and simulations about companies, not measurements of engineering blogs. Carrying them over to technical articles is the lesson's inference.
:::

## We predict that our experience corrects what we read
Bento would say: "I know our system". Premkumar Devanbu, Thomas Zimmermann and Christian Bird asked people at Microsoft what they believed about programming and compared the answers with data from the projects they worked on. The beliefs were strong, came mainly from personal experience and **did not necessarily match** what the project's own data showed [@devanbu2016].

At Rio Fundo, the belief was "the query is the problem". Nobody had measured. The article did not create that belief: it confirmed it, and that is why it looked so good.

## We predict that experts agree on what a good text is
It would be convenient to have a ready-made ruler. Austen Rainer and Ashley Williams analysed the answers of 44 researchers about the credibility of technical blogs. They found no consensus, neither on the value of the texts nor on the criteria. And they noticed something rather funny: some of the answers did what blogs are criticised for, with a strong claim, little justification and no source [@rainer2021, p. 1].

If the people who study the subject disagree, be wary of lists that promise a final mark. Your ruler has to come from the **decision** in your hands.

## We predict that the text will be there tomorrow
Another study by Kamei and colleagues measured something people rarely measure. In 126 reviews there were 1,246 sources of grey literature. The abstract says that 49% of the addresses no longer worked [@kamei2021a, p. 1]. The body gives the sum in full: 24.8% of the sources **had no address at all**, 23.7% had an address with a problem, and 51.5% were still available [@kamei2021a, p. 12].

Those are two different losses, added up in one sentence. Among the sources that had an address, 31% failed, by this lesson's sum. It is still a lot. And the example teaches two things at once: keep a copy of whatever holds up a decision, and read the body even when the abstract is good and the authors are serious.

# rodar
## A happy report says little when many people tried
How far should Andorinha's article change Rosana's mind? It depends on something the article cannot tell: **how many teams tried the same thing and did not write**.

Suppose two possibilities with the same chance at the start. In the first, the practice is good, and each team that tries has a 60% chance of ending up pleased. In the second it is bad, and only 10% end up pleased, by luck. You find **one** pleased article. The program works out how much that tells you, according to the number of teams that tried.

```python rodar
from statistics import NormalDist


def someone_succeeds(chance, tried):
    return 1 - (1 - chance) ** tried


print("chance the practice is good, given one happy report")
for tried in (1, 5, 10, 50):
    good = someone_succeeds(0.60, tried)
    bad = someone_succeeds(0.10, tried)
    print(f"{tried:3} tried: {good / (good + bad):.0%}")

print("gain above 20%, which becomes an article")
for name, spread in (("mild", 10), ("risky", 30)):
    gain = NormalDist(0, spread)
    above = 1 - gain.cdf(20)
    below = gain.cdf(-20)
    print(f"{name}: {above:.1%} | big loss {below:.1%}")
```

If one team tried and wrote, the report is worth a great deal: 86%. If ten tried, 61%. If fifty tried, you are still at 50%, as if you had read nothing. With so many people trying, some pleased article would turn up in any case.

::: teorema Why the existence of one success tells you less and less
If each of $n$ teams succeeds with chance $q > 0$, independently of the others, the chance that at least one success exists is $1-(1-q)^n$, which tends to 1 as $n$ grows, whatever $q$ is.
:::

::: demonstracao
The chance that one team fails is $1-q$, less than 1. Since they are independent, the chance that **all** fail is $(1-q)^n$. A number between 0 and 1 multiplied by itself many times tends to zero. So $1-(1-q)^n$ tends to 1. This holds for $q = 60\%$ and for $q = 10\%$: both worlds come to produce the article with almost the same certainty, and seeing it does not help you know which one you are in.
:::

```svg alt="A falling line: one happy report is worth 86% if one team tried, 71% with five, 61% with ten and 50% with fifty" legenda="The dashed line is the opinion before reading. With fifty teams trying, one happy report moves nothing. Invented numbers."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">chance that the practice is good</text><path d="M30 174H376" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><path d="M60 80L150 119L240 145L330 174" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="60" cy="80" r="7" fill="#34d399"/><text x="74" y="66.39999999999999" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">86%</text><text x="60" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1</text><circle cx="150" cy="119" r="7" fill="#34d399"/><text x="150" y="105.39999999999999" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">71%</text><text x="150" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">5</text><circle cx="240" cy="145" r="7" fill="#34d399"/><text x="240" y="131.4" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">61%</text><text x="240" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">10</text><circle cx="330" cy="174" r="7" fill="#34d399"/><text x="330" y="160.0" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">50%</text><text x="330" y="222" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">50</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 80L150 119L240 145L330 174"/></circle><text x="376" y="194.0" font-size="15" fill="#a9b7c6" text-anchor="end">reading nothing: 50%</text><text x="200" y="246" font-size="15" fill="#facc15" text-anchor="middle">teams that tried</text></svg>
```

The second half of the output redoes Denrell's argument. Two practices have an average gain of **zero**. One varies little; the other varies a lot. Only gains above 20% become articles. The risky one produces eleven times as many articles. It also produces eleven times as many disasters, and nobody hears about those.

::: limite What the model simplifies
Teams are not independent: they read the same texts and hire the same consultancies. Some people do publish failure, and those are the most useful texts. The percentages are invented. What remains is the shape: look for the **denominator** before you get excited about the numerator.
:::

You can act on this. Ask the author who else tried and stopped. Search for the same technique with the words "we removed", "we rolled back", "we stopped using". And give more weight to a report that describes the mechanism, because a mechanism can be checked in your own house without depending on how many people were lucky.

## A report of giving up weighs more than it seems
Rosana finds a second text, from a hardware shop: "we took the cache out after three months". How far should that move her?

Use the same two worlds. If the practice is good, 40% of teams end badly. If it is bad, 90% do. A team giving up is 2.25 times as likely in the second world. Starting from 50%, the chance that the practice is good falls to **31%**.

Now add what we know about publishing. Few people write about what they abandoned. Suppose only 1 in 20 of those who gave up becomes a text, against half of the successes. Does that change the sum? For **one** report, no: the rarity counts the same in both worlds and cancels out in the division. It changes something else. Since giving up is hardly ever written about, each case you find stands for many you did not find.

That is why the proportion on the shelf misleads. Eleven happy texts and one sad one do not mean eleven to one. If the happy ones are written ten times as often, the ratio behind them may be eleven to ten. The numbers are invented, and the direction is not: **correct the count for the willingness to tell**.

## How much would the query need to weigh for the promise to hold?
The short part showed that dividing 2,000 by ten was wrong. Turn the sum inside out, and it becomes a tool for conversation. The article tells you how much the **part** sped up. The promise is about the **whole**. How much does the part need to weigh?

::: teorema The weight the promise demands
A stage takes up the fraction $w$ of the total time and becomes $s$ times as fast, with $s>1$. The whole becomes $S$ times as fast, with $S = \dfrac{1}{1-w+w/s}$. To reach a promised $S$, you need

$$ w = \frac{1 - 1/S}{1 - 1/s} $$
:::

::: demonstracao
Start with a total time of 1. What does not change stays at $1-w$; the stage goes from $w$ to $w/s$. The new total is $1 - w + w/s = 1 - w(1-1/s)$, and $S$ is its inverse. So $1/S = 1 - w(1-1/s)$. Isolating $w$ gives the formula. Since $w$ does not exceed 1, the largest possible $S$ is $s$: the whole never gains more than the part.
:::

With $s=10$, as in the article:

| Promise for the page | The query must take up |
|---|---|
| 1.2 times as fast | 19% of the time |
| 1.5 times | 37% |
| 2 times | 56% |
| 4 times | 83% |
| 10 times | 100% |

At Rio Fundo, the guess is 15%. Bento's promise, "ten times", required the page to be **nothing but** the query. The table allows a question without an accusation: "to get twice as fast, the query would have to be over half the page. Do we know how big it is?".

The reasoning is the one Gene Amdahl used in 1967 to say that the part that cannot be parallelised limits the whole [@amdahl1967]. His text is a few pages long, argues in words and does not contain the formula that carries his name. The full version, for machines in parallel, is in [aula:escalar].

## What two days of measuring showed
The team measured. The result belongs to our story, invented, and the kind of surprise is common.

| Part of the page | Time |
|---|---|
| Menu photos | 1,100 ms |
| Drawing the screen | 400 ms |
| Database query | 300 ms |
| Network | 200 ms |

```svg alt="Three bars of page time. Today, 2,000 ms, with 1,100 in photos. Cache on the query: 1,730. Cache on the photos: 1,000" legenda="Compare the total length. The same idea, applied to the blue stage, hardly changes the bar; on the pink one, it halves it."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">today: 2,000 ms</text><rect x="20" y="38" width="196" height="34" rx="4" fill="#f472b6"/><text x="119" y="61" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1,100</text><rect x="218" y="38" width="70" height="34" rx="4" fill="#c084fc"/><text x="254" y="61" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="290" y="38" width="52" height="34" rx="4" fill="#6aaeff"/><text x="317" y="61" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">300</text><rect x="344" y="38" width="34" height="34" rx="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 80H380"/></circle><text x="20" y="108" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">cache on the query: 1,730 ms</text><rect x="20" y="118" width="196" height="34" rx="4" fill="#f472b6"/><text x="119" y="141" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1,100</text><rect x="218" y="118" width="70" height="34" rx="4" fill="#c084fc"/><text x="254" y="141" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="290" y="118" width="3" height="34" rx="4" fill="#6aaeff"/><rect x="295" y="118" width="34" height="34" rx="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 160H331"/></circle><text x="20" y="188" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">cache on the photos: 1,000 ms</text><rect x="20" y="198" width="16" height="34" rx="4" fill="#f472b6"/><rect x="38" y="198" width="70" height="34" rx="4" fill="#c084fc"/><text x="74" y="221" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="110" y="198" width="52" height="34" rx="4" fill="#6aaeff"/><text x="137" y="221" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">300</text><rect x="164" y="198" width="34" height="34" rx="4" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 240H200"/></circle><rect x="20" y="258" width="14" height="14" rx="3" fill="#f472b6"/><text x="40" y="271" font-size="15" fill="#f472b6" text-anchor="start">photos</text><rect x="106" y="258" width="14" height="14" rx="3" fill="#c084fc"/><text x="126" y="271" font-size="15" fill="#c084fc" text-anchor="start">screen</text><rect x="192" y="258" width="14" height="14" rx="3" fill="#6aaeff"/><text x="212" y="271" font-size="15" fill="#6aaeff" text-anchor="start">query</text><rect x="308" y="258" width="14" height="14" rx="3" fill="#a9b7c6"/><text x="328" y="271" font-size="15" fill="#a9b7c6" text-anchor="start">network</text></svg>
```

Bento's guess about the query was right: 300 ms. The mistake was thinking that it was **the problem**. Over half the time went on photos, downloaded again at every visit. And a menu photo changes once a week, is the same for everyone and can be kept on the device of the person opening the page.

In other words: Rio Fundo needed a cache. In another place, of another kind, with no new piece to maintain. The photos fell to 100 ms, and the page to 1,000. Andorinha's article got the mechanism right, which is not to redo what has not changed. It got the address wrong, and it had no way of knowing it. The index, which the team would have chosen without measuring, is still cheap and can still be undone. It has moved to second place in the queue.

That is the best argument for reading these texts. A team that had not read it might never have looked for a stored copy. A team that had copied it would have spent ten days on the wrong 300 ms.

## The mechanism becomes a prediction you can check at home
"It worked because many requests read the same answer." A sentence like that sounds vague, and it can become a number before any programming.

::: teorema How much a cache can get right
During one validity period, $N$ requests arrive, with $d$ different answers. The ready copy serves at most the fraction $1 - d/N$ of them.
:::

::: demonstracao
The first time each different answer appears, there is no copy, and the request goes to the database. That is at least $d$ trips. At most $N-d$ requests are left to be served by the copy, which is the fraction $(N-d)/N = 1-d/N$.
:::

At Andorinha, with a validity of 1 minute, 300 thousand requests arrive at the peak, for about 2 thousand prices. The copy serves 99%. The average time falls to close to 30 ms, as the article says.

At Rio Fundo, 90 thousand requests a month come to some 4,090 per school day, almost all within two hours. That is 34 a minute, spread over 120 schools, each with its own menu. In one minute, close to 30 different menus appear. The copy serves about **12%**, and the average time goes from 300 to 268 ms.

Bento proposes a validity of one day. The copy now serves 97%. And a menu changed at eight in the morning stays wrong until tomorrow.

| House | Validity | Requests in the period | Different answers | Served by the copy |
|---|---|---|---|---|
| Andorinha | 1 minute | 300,000 | 2,000 | 99% |
| Rio Fundo | 1 minute | 34 | about 30 | 12% |
| Rio Fundo | 1 day | 4,090 | 120 | 97% |

The week of stale prices, which Paula told by message, was hidden in that last column all along. Those with little volume buy accuracy with **delay in correcting**. Andorinha can afford a short validity because it is large. The size was not a detail of the case: it was the piece that made the solution work without pain. The numbers are invented, and assume that schools ask equally often.

## The bill Paula sent was incomplete
Paula replied: 8,000 a month, and 0.002 saved per request. The break-even point came to 4 million requests. That is the bill for the **piece**. The bill for whoever looks after it is missing.

Suppose that maintaining the cache takes 12 hours of a person's time a month, at 150 an hour: 1,800. The break-even rises to 4.9 million. Suppose one week of stale prices a year, like the one Paula described, with a loss of 24,000: another 2,000 a month, and 5.9 million. The figures are invented.

$$ n^* = \frac{8{,}000 + 1{,}800 + 2{,}000}{0.002} = 5{,}900{,}000 $$

For Andorinha, with 900 million requests, none of this changes the decision. For a company with 5 million, it changes everything. **The size of whoever writes decides which costs seem too small to mention.** When an article from a huge company says that the cost of maintenance was negligible, read "negligible for them".

::: experimento Measure before you open the next article
Choose the page or the report people complain about most. Before looking for a solution, note the time each stage takes, at three moments of the day. Write your guess beside it, before measuring. Keep both columns. Next time an article promises "ten times", you will have $w$ ready.
:::

# linhas
## Line 1: "we replaced the query with a cache" is the conclusion without the path
The first sentence says what was done, and it is the one that travels most. The verb that came before is missing: the team **chose**. Between what? With what deadline? What had they already tried?

A reading trick helps. Swap the statement for three questions: which problem appeared first, which way out was refused and what would make the team turn back. If the text answers all three, you are reading a decision. If it answers none, you are reading a piece of news.

Ashley Williams tried to automate part of this. He searched practitioners' texts for words that tend to mark reasoning, such as "because" and "therefore", to find the most rigorous among many. When the method pointed to reasoning, it was right about nine times in ten. And it let most of it slip by: it found fewer than four in ten [@williams2018]. For you, the manual version will do: count the "because" before you count the numbers.

## Line 2: 5,000 a second is the size of the problem, and an invitation too
The number gives scale, and readers compare themselves with it. Cíntia did the right sum: in 18 seconds of peak, Andorinha receives the canteen's month.

Ask about the **shape** of the volume as well. Five thousand a second all day is one problem. Five thousand for ten minutes, on Fridays, is another. And how many different questions were in there? Five thousand requests for the same promotion fit in one stored answer. Five thousand requests from five thousand customers call for five thousand answers. Volume says whether it is worth it. Repetition says whether it works.

## Line 3: "from 300 to 30" deserves the questions of a laboratory
Torsten Hoefler and Roberto Belli examined 120 papers from three supercomputing conferences, by people who measure performance for a living. The questions applied to 95 of them. Of the 39 that spoke of speed-up, 15 did not give the performance of the starting point. Only 2 of the 95 carried a confidence interval around the mean [@hoefler2015, p. 2-4].

There is relief in that: if specialists forget, Andorinha's blog is in good company. And there is a list, which we adapted from their rules for a company article:

| Rule, in one sentence | What Andorinha's sentence offers |
|---|---|
| Every "x times" comes with the absolute values | Yes: 300 and 30 |
| Say what was measured and for how long | No |
| If it varies, show the variation, not a single number | No |
| Tell what changed in the environment besides the solution | No |
| If you showed only part of the results, explain why | No |

The third row tends to hide what hurts most. "30 ms" may be the average, with 1 request in every 20 taking 300 because the copy had expired. For the person behind that request, nothing improved. Why the average misleads in this kind of measurement is in [aula:cauda].

## Line 4: "the team is very happy" can become information
Rosana was going to cross the sentence out. You can do better. A team's happiness tends to have a concrete reason: fewer calls at night, releases without fear, code a newcomer understands. Ask: "happy with what, and since when?". If the answer is "for three weeks", it is still the novelty talking.

## What the article leaves out also tells a story
In 2016 Uber explained why it had swapped the PostgreSQL database for MySQL. The address of that text refused our reading; what follows comes from Jake Edge's report in LWN, which summarises the article and the reaction [@edge2016].

The discussion that followed is a lesson in reading. The central argument was that, in PostgreSQL, updating a row forces you to touch every index on it. Markus Winand noticed that PostgreSQL itself has a feature that avoids this in certain cases, and that the article **did not mention it**. Instead of accusing, he inferred: assuming the team knew the feature, the omission suggested that its updates touched indexed columns. And, since the text passed lightly over a known drawback of MySQL, he also inferred that almost all the queries used the primary key [@edge2016].

Notice the method. He used the gaps to rebuild the missing **context**, and reached a balanced conclusion: for that use, MySQL might well be the best choice. People in the PostgreSQL community acknowledged that the problem was real and had no good solution at the time. They also pointed to errors and omissions. The report mentions, as a possibility, that other factors may have weighed, such as the arrival of a technical director who preferred MySQL [@edge2016].

You can do the same with Andorinha:

| The article does not say | A careful inference | Question that confirms it |
|---|---|---|
| When the copy expires | They may have had trouble with it | "What happens when the price changes?" |
| What they tried before | It may have been the first idea | "Did you get to test an index?" |
| The cost | Either it is small for them, or nobody added it up | "How much a month, with people's time?" |

An inference from silence is a hypothesis, and should be spoken as one. The question is there to knock it down.

## Writing to the author works, and someone measured it
Sending a question to whoever wrote the text looks like a waste of time. In medicine, someone counted. Tammy Hoffmann, Chrissy Erueti and Paul Glasziou took 137 treatments without drugs, such as exercise and advice, tested in studies in six leading journals. They asked: can this be **repeated** from what is written? Only 39% could. What was missing most often was the material used.

Then they wrote to the authors. Of 88 contacted, 63 replied. The share that could be repeated rose to **59%** [@hoffmann2013]. Those who did not help explained why: confidentiality, lost material, or not having realised that it mattered.

Hold on to the last reason. Some of the gaps in a technical text are neither secret nor shame. They come from someone who stood too close to the subject to notice what you do not know. These were peer-reviewed studies, in demanding journals, with more space and more rules than a blog. Carrying this over to company articles is the lesson's step, and trying costs six lines.

## A ready-made ruler has twenty criteria. The wall has five. Which one to use?
Vahid Garousi, Michael Felderer and Mika Mäntylä proposed a list for assessing grey literature in software engineering: authority of the producer, method, objectivity, date, position towards other sources, novelty, impact and type of outlet. They are twenty criteria added up into a score [@garousi2019, p. 19 of the manuscript]. For the type of outlet, reports and books get 1, and blogs get **0**.

Apply it to Andorinha's text, and it loses points for being a blog, for citing nobody and for not stating a method. A nicely bound report paid for by a vendor gains points for its outlet. The list was made for someone else: a person carrying out a research review who has to decide, in the same way for hundreds of texts, what goes in. Adding up criteria has known defects, discussed in [aula:avaliarfonte].

Rosana has **one** decision. For her, one honest answer about what went wrong is worth more than nine points of authority. From the long list, it pays to steal three questions that were missing from the wall: does the claim cite other sources? Is there an interest at stake? Is the date close enough for the technology to be the same?

## Andorinha's sheet, after Paula's reply
::: exemplo Reading sheet, one page
**Text.** "How we sped up the price query", Andorinha, March. Read on 12 July. Copy kept.

**What it proves.** An in-memory cache cut a query from 300 to 30 ms, with 5,000 requests a second at the peak.

**Why it worked.** Many requests read the same prices. Confirmed by Paula.

**What it costs.** 8,000 a month, not counting people. One week of stale prices on screen, told by Paula and absent from the text.

**How we differ.** 90 thousand requests a month. The query is 15% of our page. Photos are 55%.

**What we take.** Do not redo what has not changed: it holds for the photos. Measure before and after.

**What would make us reopen it.** Passing 4 million requests a month, or the query passing half of the page.

**Who read it.** Bento and Rosana. Disagreement: Bento thinks the volume will grow within two years. Read again in January.
:::

The last field but one protects Bento. His idea was not thrown away: it has a condition and a date to come back. The last one protects the decision, because it records that someone competent thought otherwise. Where to keep this kind of record is in [aula:adr].

## Taking the article to whoever decides, in five lines
Cíntia will not read Andorinha's text, and should not need to. The common mistake is to send the link with "worth a read". Those in charge read the title, and the title is the least reliable part. Send this:

::: exemplo To Cíntia
**What we want:** the order page to open in 1 second by 1 August.

**What we read:** a much larger company sped up one stage with a stored copy. It worked there because many people ask for the same thing.

**What we measured here:** over half of our time is photos.

**What we propose:** apply the idea to the photos. Eight days, no monthly cost.

**What we do not know yet:** whether schools with poor internet gain as much.
:::

The article takes up one line in five. That is the right size: it gave the idea, and the measurement at home gives the decision. When the outside text fills the whole page, the third line tends to be missing.

## The message to the author
::: exemplo Six lines
Paula, thank you for the article: it is the reason we measured our page for the first time.

We are deciding whether a cache suits a canteen with 90 thousand requests a month. Three questions, and one line for each would already help. What happens when the price changes before the copy expires? Did you test anything cheaper first? If you were ten times smaller, would you do it again?

If there is anything you would rather not write down, that is fine. And, if you like, I will tell you in the end what we decided.
:::

The last question tends to yield more than the others. It asks the author to think at **your** size, not hers. And the offer to share the result is fair: people who publish hardly ever find out what their text caused.

# quebre
## An article that answers almost everything can still get the cause wrong
In 2018 Alexandra Noonan told why Segment had joined over 140 services into one. The decision itself is discussed in [aula:micro]. Here, read the **text** as Rosana would [@segment2018].

| Question | What the article offers |
|---|---|
| Size | Hundreds of thousands of events a second, over 140 services, a small team |
| Starting point | Three full-time people spending most of their time keeping the system alive |
| What went wrong | Splitting the repositories brought a false advantage, in those very words |
| What got worse | Three losses, named: a failure that brings everything down, less efficient memory, a version that breaks several destinations |
| Alternative | Automating the updates; mentioned and dismissed in one sentence |
| Price of the change | It does not say how much time or how many people it took |

It is one of the most honest accounts of its kind. And it has a point that slips by on a first reading. The company made **two** changes in the same period: it joined the services, and it rewrote the tests, recording the partners' answers instead of calling them over the internet. The tests, which could take up to an hour, came down to milliseconds.

The slowness of the tests came from those calls, and the text itself says so. Recording them would have worked with separate repositories too. How much of the improvement came from joining, and how much from recording? The article does not separate them, and the proof it offers, 46 improvements to shared libraries against 32 in the earlier period, mixes the two. This reading is the lesson's. It does not say the decision was wrong: it says that a team with slow tests could start with the cheap half.

**The rule that remains:** when an article tells of two changes and one improvement, ask which of the two you could make alone, next week.

## The title travelled, and the article stayed at home
In March 2023 a Prime Video team told how it had swapped a distributed architecture for a single application, in a service that monitors audio and video quality, and that infrastructure cost had fallen by over 90%. Seven weeks later the text turned into a worldwide row about the end of microservices [@ramel2023].

The scope was lost on the way. It was **one** service, not the platform. The technology chief at Amazon, which owns both ends of the conversation, replied that no style suits everything and that teams are not obliged to follow one. An architect who had worked at AWS and Netflix said that the result **was not even a monolith**, and that the team had done what is recommended: start fast with ready-made pieces and later optimise the part that grew [@ramel2023].

A sentence with "90%" and one fashionable word were enough. Those who read only the title learnt "microservices are expensive". Those who read the text learnt something less showy: storing every video frame in a remote depot, between one stage and the next, costs a lot.

On 30 December 2026, the original address that the news stories cite opened for us on a general entertainment page of the company, without the article. What is here comes from coverage at the time. It is Kamei's problem, live.

## Ten times faster than something badly done
In 2015 Frank McSherry, Michael Isard and Derek Murray took published results from several parallel processing systems and asked an impolite question: how much of this can an ordinary program manage, on **one** core of a laptop [@mcsherry2015, p. 1]?

| System | Cores | Twenty rounds of PageRank, Twitter graph |
|---|---|---|
| Spark | 128 | 857 s |
| GraphX | 128 | 419 s |
| GraphLab | 128 | 249 s |
| Single-core program, reading from disk | 1 | 300 s |
| The same, with the data in a better order, in memory | 1 | 110 s |

```svg alt="Five time bars: Spark 857 seconds, GraphX 419 and GraphLab 249, with 128 cores; one core 300 and, in the careful version, 110" legenda="Shorter is better. In grey, published results with 128 cores. In colour, one core of a 2014 laptop."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">seconds for the same task</text><text x="20" y="55" font-size="15" fill="#a9b7c6" text-anchor="start">Spark, 128 cores</text><rect x="20" y="61" width="300" height="16" rx="5" fill="#a9b7c6"/><text x="328" y="75" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">857</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="5.0s" repeatCount="indefinite" path="M20 69H320"/></circle><text x="20" y="101" font-size="15" fill="#a9b7c6" text-anchor="start">GraphX, 128 cores</text><rect x="20" y="107" width="147" height="16" rx="5" fill="#a9b7c6"/><text x="175" y="121" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">419</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.5s" repeatCount="indefinite" path="M20 115H167"/></circle><text x="20" y="147" font-size="15" fill="#a9b7c6" text-anchor="start">GraphLab, 128 cores</text><rect x="20" y="153" width="87" height="16" rx="5" fill="#a9b7c6"/><text x="115" y="167" font-size="16" fill="#a9b7c6" text-anchor="start" font-weight="700">249</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="1.5s" repeatCount="indefinite" path="M20 161H107"/></circle><text x="20" y="193" font-size="15" fill="#facc15" text-anchor="start">1 core, ordinary version</text><rect x="20" y="199" width="105" height="16" rx="5" fill="#facc15"/><text x="133" y="213" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">300</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="1.8s" repeatCount="indefinite" path="M20 207H125"/></circle><text x="20" y="239" font-size="15" fill="#34d399" text-anchor="start">1 core, careful version</text><rect x="20" y="245" width="38" height="16" rx="5" fill="#34d399"/><text x="66" y="259" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">110</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="1.2s" repeatCount="indefinite" path="M20 253H58"/></circle></svg>
```

The systems' numbers came from publications, and the single-core ones from the authors [@mcsherry2015, p. 2-3]. They warn that the comparison is neither perfect nor always fair, and the systems have changed since. A graph that does not fit on one machine changes everything too.

The lesson is about the **base**. All those articles showed, with correct charts, that more machines sped the system up. No chart had to be wrong for the starting point to be poor. Faced with "it became ten times faster", ask what a well-made version of the **old** solution would look like. Three hundred milliseconds per query may be an index someone forgot.

## Three years inside one case, and what an article would not have told
Compare it with a dissertation. Caio Henrique Bos Loureiro followed for three years, from the inside, the replacement of an old system by microservices at a large Brazilian company [@loureiro2018, p. 33 and 41].

A blog post would say "we migrated in stages". The dissertation tells that part of the old code **was not removed** after the new code came in, because nobody closed the last stage [@loureiro2018, p. 111]. It tells that most of the teams changed on the way, and that few people saw both the beginning and the end. And it lists what gets in the way of its own conclusion: new functions created in the middle, defects fixed, dead code deleted, different technology. None of this can be separated from the effect of the migration [@loureiro2018, p. 112].

That is the paragraph missing from almost every company text. And even the dissertation takes a long step: because its results did not diverge from the literature, it considers that they may hold in other contexts [@loureiro2018, p. 112]. Agreeing with what has been published is a good sign. If what gets published already selects the happy cases, as we saw in Predict, the sign weighs less. A careful reader reads the careful text this way as well.

## Those who hold up the result rarely sign the text
Read a technical account again, looking for people. There tends to be a "we" that decides, builds and celebrates. Look for who was on call in the week of the switch, who answered the customers with the wrong price, who maintains the piece today, two years on. At Andorinha, the week of stale prices fell on customer service, and Paula only found out when she asked.

The absence is a question of fairness, and also of **information**. The price of upkeep is in those people's heads. An article that does not mention them probably did not listen to them, and then the sentence about low cost was written by someone who does not pay it. Segment's text is an exception that shows the value of this: it speaks of who was woken at night, and thanks by name those who made the change [@segment2018].

One question solves half of it: "who looks after this today, and what would that person say?". It is worth sending to the author. It is worth even more to ask it in your own house, before you publish.

## "We are not Andorinha" is also a way of not thinking
Some teams learnt the first half of this lesson and stopped. Every outside text gets the same reply: "their context is different". It is always true, and for that reason it tells you nothing.

Lionel Briand and colleagues argue that engineering solutions depend on context and that chasing universal results is an expensive illusion. And they complete it with the side the sceptic forgets: organisations resemble each other within the same domain, so what is learnt in one context tends to serve **in some others** [@briand2017, p. 1, 3]. The work lies in comparing, case by case, what is shared and what changes.

A short test separates criticism from laziness. Complete the sentence: "it does not suit us **because** ____, and it would if ____". If the second half is missing, you refused without reading.

## Bento had a reason that was not on the table
Thursday, late afternoon. Cíntia has already written to the schools: "in August, the page will be ten times faster". She trusted Bento, who trusted the article. The measurement came out today. Rosana has the paper in her hand when Bento finds her in the corridor.

::: exemplo What Bento says
"I know it is the photos. I saw it before you did. The thing is, I have never put a cache live, Rosana. Every job ad asks for it. For four years I have been fixing the same page. If not now, when?"
:::

There is no villain in this conversation. Bento is good, he is falling behind on what the market asks about, and he was sincere, which is no small thing. Cíntia promised the schools on the word of someone who knows. Rosana needs the page to work when term starts, and she likes Bento.

Jonas Fritzsch, Marvin Wyrich, Justus Bogner and Stefan Wagner gave a name to what Bento feels: **résumé-driven development**. They heard from 591 people. Among those who write software, 82% think that using trendy technology in their daily work makes them more attractive to future employers. Among those who hire, 60% admit that trends influence their job ads. And only 42% of those who write software think these technologies make them better at the craft [@fritzsch2021, p. 1, 5]. The name sounds like an accusation against people. The data show a **dance**: the ad asks, the CV answers, the next ad asks for more.

```svg alt="A cycle of three boxes: the job ad asks, the person learns, the project takes the trendy technique, and the next ad asks for more" legenda="Follow the arrows. The percentages come from the German study; the third box is a possibility the authors raise, not a measurement."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="118" y="16" width="164" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="42" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">the job ad asks</text><text x="200" y="64" font-size="15" fill="#6aaeff" text-anchor="middle">60% follow trends</text><rect x="208" y="150" width="164" height="62" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="290" y="176" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">the person learns</text><text x="290" y="198" font-size="15" fill="#facc15" text-anchor="middle">82%: attracts jobs</text><rect x="28" y="150" width="164" height="62" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="110" y="176" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">the project takes</text><text x="110" y="198" font-size="15" fill="#f472b6" text-anchor="middle">the trendy technique</text><path d="M250 80L284 140" stroke="#a9b7c6" stroke-width="3"/><path d="M289 148l-11 -7l10 -5z" fill="#a9b7c6"/><path d="M290 214Q200 262 116 222" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M108 216l12 1l-5 10z" fill="#a9b7c6"/><path d="M112 148L146 88" stroke="#a9b7c6" stroke-width="3"/><path d="M151 80l-10 7l10 5z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M250 80L284 140"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M290 214Q200 262 116 222"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M112 148L146 88"/></circle></svg>
```

::: limite Who these 591 are
About 90% lived in Germany [@fritzsch2021, p. 4]. It is an opinion survey, and perceived attraction is not measured hiring. In this search we did not find a Brazilian equivalent. The study does not say that projects get worse because of this: the authors treat it as a possibility.
:::

Rosana has three ways forward, and none is free.

**Say no, with the measurement.** She is right, and the page improves. The price: Bento learns that telling the true reason is a mistake. Next time he will argue with performance, and she will not know.

**Let it pass.** He puts the cache on the query. He learns, the page gains 270 ms, and the canteen gains a piece to maintain for years, paid for by one person's CV. The price falls on whoever comes later, and on Cíntia, who will explain to the schools where the ten times went.

**Put the reason on the table.** The photos first, with Bento in front, because that is a cache too, and of the kind almost every company uses. Then two days a month, with dates, for him to build the query cache in a study environment and measure it under real load. If one day it is 4 million requests, the canteen already has someone who knows how. The price: it is 24 days a year that someone has to authorise, and the risk that Bento learns and leaves.

The third costs more than it seems, and is still the best, for a reason that is not kindness. **The wish to learn will get into the project anyway.** The choice is whether it comes in through the door, with a name and a budget, or disguised as a requirement.

That leaves the promise. Cíntia is the one to correct it with the schools, because the message was hers, with Rosana's and Bento's numbers beside her: "I promised ten times. We measured, and what is right is half the time, from 1 August". From two seconds to one is good. It will sound small for two days, and then stop hurting.

::: exercicio Rosana's answer, in the corridor
Write up to six sentences that Rosana would say to Bento there and then. She may not pretend she did not hear, may not promise what she cannot decide alone, and must leave it agreed what happens tomorrow.
:::

::: solucao
One possible answer: "Thank you for telling me the real reason. On the query, now, I cannot defend it: it is 270 milliseconds and one more piece for the two of us to look after. The photos are a cache, they give us half the page, and I would like it to be you. The other one, I want you to learn without depending on a project that does not call for it. I do not decide that alone: tomorrow at ten I will talk to Cíntia about two days a month. Will you come with me?"

**How to mark it, from 0 to 5.** One point each: it recognises the sincerity; it says no with the measurement and not with rank; it offers real work that teaches part of what he wants; it separates what she decides from what she has to ask for; it sets a time. If the answer uses his confidence as an argument in front of someone else, zero.
:::

**One step up.** A principal stops discussing caches and looks at the team's learning queue: which techniques the sector's job ads ask for, who has never touched them and where they can be practised without going live. Those in charge look at the account they created. Four years on the same page, without one hour set aside for study, was somebody's decision, even if nobody took it out loud. If the only way to learn there is to smuggle technology into a project, the directors are paying for the learning in any case, in its most expensive form: systems nobody asked for. And there is a question to take to the company's own job ads: of the ten technologies the ad demands, how many does anyone actually use?

## When the link comes from above
Sometimes the article arrives from the top, at eleven at night, with one sentence: "saw this, why don't we do it this way?". The team tends to read an order. Half rush to obey, and the other half prepare a defence. Nearly always it was a question.

The answer that works is short, arrives the next day and has three parts. **What is good in it**, said seriously: "the idea of measuring first is useful to us". **What is different**, with a number from home: "they have 5,000 a second; we have 90 thousand a month". **What may come of it**, with a date: "by Friday I will say whether it holds for the photos". Without all three, the reply sounds like resistance or like submission.

Whoever sends the link also has work to do. A "saw this" from someone in charge weighs more than it seems to the person writing it. A few words at the start avoid a week of rushing: "out of curiosity, no hurry". And whoever receives it can ask, without fear of looking slow: "is this an idea, a question or a request?".

## When the week of stale prices is yours
A year later, it is Rio Fundo's turn to publish. Bento writes, with relish, "How we cut the page in half". In the draft there is a paragraph about the three days when changed photos did not appear, and one school served lasagne while the menu announced fish. The communications team asks him to take it out: "it does not help our image".

There are two legitimate requests there. A school may not be identified, and that leaves the text without discussion. The failure is another matter. Taking it out makes the article prettier, and turns the canteen into Andorinha: the next team will copy it and find out alone.

Bento can offer a trade. The paragraph stays, without the school, with the repair beside it: "in the first weeks, changed photos took time to appear; today, every new photo gets a new address". Two lines. And there is an argument the communications team understands: people who read in order to decide where to work trust those who tell what went wrong. That is this lesson's bet. On health news and caveats there is research, told in [aula:falarempresa]; on engineering blogs, we did not find any.

## When not to use this lesson
**You are learning what a cache is.** Read out of curiosity, without a sheet. The five questions are for people about to decide.

**The change can be undone in an afternoon.** An index, a setting. Test it and measure. Reading eleven articles costs more.

**The text is a security or defect notice.** Act first. The company's context matters little when the flaw is in the library you use too.

**You have already decided, and are looking for an article to attach.** It will turn up: with fifty teams trying, there is always one. Save yourself the search and write the true reason.

# agora
## On Monday: thirty minutes with an article the team has already cited
Choose a text that came up in a meeting to defend a decision.

1. **Five minutes.** Keep a copy, with the date. Copy out the sentence the team tends to repeat.
2. **Ten minutes.** Fill in: size, starting point, price, what went wrong, alternatives, and **why it worked**.
3. **Five minutes.** Write the sentence "it does not suit us because ____, and it would if ____". Both halves.
4. **Five minutes.** Search for the same technique with "we removed" or "we rolled back" beside its name.
5. **Five minutes.** Send one question to the author. One.

If step 2 stays almost empty and the decision has already been made, do not look for culprits. Set the date to read it again.

## Exercises
::: exercicio 1. Which of the four jobs?
Say whether each sentence, all fictional, proves possibility, reports a case, recommends or is a shop window. There may be more than one answer.

a) "We ran the month-end close in 4 minutes, on a single machine."

b) "With three people and 2 million records a day, it took us five months and we rolled back one of the queues."

c) "Every team should abandon the relational database."

d) "Our elite team solved it in a weekend. By the way, we are hiring."
:::

::: solucao
a) Possibility: once is enough for that. b) Case report, with size, time and something that went wrong. c) A recommendation with no condition at all. d) Shop window. "In a weekend" is also a fact about how that company works, and anyone reading the ad should note it.
:::

::: exercicio 2. The weight the promise demands
A report takes 1,200 seconds. An article shows that a certain technique makes reading the files 8 times as fast. Reading takes up 25% of the report. (a) How long will the report take? (b) How much would reading need to take up for the report to be 3 times as fast? (c) Is there any reading technique that would make it 2 times as fast?
:::

::: solucao
(a) 1,200 × (0.75 + 0.25/8) = 937.5 seconds. About 22% less.

(b) $w = (1-1/3)/(1-1/8) = 0.667/0.875 \approx 76\%$.

(c) No. Even with instant reading, 900 seconds are left, 1.33 times as fast. The limit is $1/(1-w)$, and no purchase gets past it.
:::

::: exercicio 3. How many tried?
A good practice works for 50% of teams. A bad one, for 10%. Before reading, you think the two hypotheses equally likely. You find a success story. What is the chance that the practice is good if one team tried? And if 30 tried? What would take you from the first situation to the second?
:::

::: solucao
With one: 0.5/(0.5 + 0.1) = 83%. With thirty: $1-0.5^{30}$ is practically 1, and $1-0.9^{30} = 0.958$; the chance is 1/(1 + 0.958) = 51%.

The popularity of the technique makes the passage. The more fashionable it is, the more people have tried, and the less a happy report tells you. The article about an obscure technique, told by someone who almost gave up, may be worth more than the tenth about the technique of the year.
:::

::: exercicio 4. Two changes, one improvement
An article says: "in April we swapped the database and also rewrote the ten slowest queries. The system became 4 times as fast". Your team is thinking of swapping the database. What do you ask, what do you test first and why?
:::

::: solucao
Ask: "was any of the ten queries measured, rewritten, on the old database?". Test first: rewriting the queries on the current database, because it is cheap, can be undone and answers the doubt. If almost all the gain comes from there, the swap loses its speed argument, and may still stand for another reason. If it does not, the article's hypothesis has grown stronger **in your house**, which is where it matters.
:::

::: exercicio 5. Read the silence
An article describes how a company came to release changes 40 times a day. It speaks of tools, screens and automatic approval. It says not a word about tests, about who is on call or about how many releases went wrong. Write three careful inferences and the question that knocks each one down.
:::

::: solucao
**Tests.** Perhaps they were already so good that nobody thought of mentioning them. Question: "how many tests ran before the project?". **On call.** Perhaps each team looks after what it releases, and the text is by the tools team. Question: "who wakes up when a release fails at three in the morning?". **Failures.** Either they are rare, or nobody counts. Question: "of the 40, how many are rolled back?".

**Marking, from 0 to 3.** One point per inference that offers an innocent explanation **and** a question with a short answer. Anyone who concludes "they are hiding the problems" has turned silence into proof.
:::

::: exercicio 6. Write the missing paragraph
Take a good result from your work over the past year. Write the paragraph that an article about it would leave out: the price in people, what went wrong, what changed at the same time, at what size it would not be worth it. Up to 120 words, identifying nobody.
:::

::: solucao
There is no answer key, and there is a criterion. One point for each item present: hours or people; a failure with a consequence; a simultaneous change that shares the credit; a condition in which it would not pay. Four points: publish it. If writing it took over half an hour, you have found out why others do not write.
:::

## A qualifying question: the publisher and the data platform
::: exercicio 7. The case
The publisher Pé de Manga, fictional, brings out 300 books a year. Its sales report takes 6 hours and comes out in the small hours. The sales director, Iracema, read an article and wants the same "real-time data platform". There are four texts on your desk.

**A.** Article from a streaming network: 5-hour reports came down to 3 seconds. 40 billion events a day, 60 people in the data team. It does not mention cost.

**B.** Text from a vendor, with the case of a bookshop: "from hours to minutes". The vendor sells the platform. The text says that the old report ran "on spreadsheets".

**C.** Personal account by an engineer who worked at a distributor of a size close to the publisher's: they built the platform, used it for eight months and switched it off. "Nobody opened the dashboards before nine."

**D.** A note from your colleague Tomé: 80% of the 6 hours is waiting for a file that the printer sends at three in the morning.

Write up to one page for Iracema: what each text allows you to conclude, what you would do in two weeks, what you recommend and what would change your mind.
:::

::: solucao A defensible answer, with comments
**What each one allows.** A proves that it is possible, at a size unrelated to the publisher's. It says little about price, and the 60 people are the price. B is closer in trade and compares with spreadsheets: part of the gain may come from leaving the spreadsheet, and not from the platform. The interest is declared by the signature. C is the only one of a similar size and the only one that tells an ending. It is one person, and the reason for switching off was lack of use, not technical failure. D is not an article and is worth more than the other three: 4.8 of the 6 hours are waiting.

**The sum.** If everything else became instant, 4.8 hours would be left. The fastest platform in the world delivers, at most, a 20% improvement.

**The two weeks.** Ask the printer for the file earlier, or in parts. Ask Iracema and three other people what time they open the report and what they decide with it. Write to the engineer in C with two questions.

**The recommendation.** Negotiate the time of the file and have the report ready at five. No new platform now. Say so starting from what Iracema wants: to decide on reprints the same day. If that is it, she may need **one** fast query about stock, and not a whole report in real time.

**What would change our mind.** A decision made several times a day and worth money; direct sales through the website growing; the printer refusing.

**Criteria, from 0 to 10.** Three points for using D to cap the gain, with the sum. Two for reading B's interest and its base of comparison. Two for treating C as the most similar and, even so, a single case. One for not ridiculing Iracema's request. One for proposing something for this week. One for writing the condition for reopening. Anyone who spends the page explaining what real time means loses two.
:::

## A research project that fits in one term
**Question.** Do engineering articles by Brazilian companies tell what went wrong? And do those that do carry more context than the others?

**Method.** Choose ten engineering blogs of companies operating in the country. Draw eight texts at random from each, from the past three years, that report a technical change. Two people mark separately the presence of six items: size, starting point, price, failure, alternative, mechanism. Work out the agreement and settle differences in writing.

**Extra data worth its weight in gold.** Write to the authors of the chosen texts with one question: "what was left out?". Count the replies and classify the reasons: space, confidentiality, image, nobody asked.

**Threats to validity.** Companies with a blog differ from those without. Deleted texts vanish from the sample. Those who answer the email may be those with least to hide. And the presence of an item does not prove that it is true.

**What would change the conclusion.** If "nobody asked" is the most common reason, this lesson's advice moves: instead of teaching people to read gaps, teach them to ask.

# lembrar
## What is firm, what is reasonable and what is the lesson's own
**Firm, by proof.** The whole never speeds up more than the part. The existence of one success tells you less and less as more people try.

**Firm, by measurement, within what was measured.** Supercomputing papers tended to leave out base and variation. A large part of what a search on architecture returns comes from vendors. Addresses disappear.

**Reasonable.** That the skewed sample Denrell describes for companies holds for engineering blogs. The mechanism is the same, and we did not read anyone who has measured it.

**The lesson's own.** The four jobs of an article, the reading of Segment's two changes, Rosana's proposal, the trade offered to the communications team.

How far we read. Of the 24 works in this lesson, seven were read in abstract only. Uber's original article refused our reading, and Prime Video's was no longer at its address: both cases come from news reports. The dissertation and the long papers were read in part, and the list of sources says which.

## The debate: look for what holds for everyone, or solve one case well?
**On one side**, the tradition that wants a general result: compare many cases, control what varies, say what works. Without it, every team starts from zero, and the shop window wins.

**On the other**, Briand and colleagues: in software engineering, generalising is an overrated idea, and the way is to solve problems in context and gather similarities little by little [@briand2017, p. 3]. Tore Dybå, Dag Sjøberg and Daniela Cruzes stand close to that, with another emphasis: context probably accounts for much of the difference between studies of the same technique, and the right question is what works, for whom, where, when and why [@dyba2012].

The two positions meet at a practical point. To generalise little by little, someone has to **describe the context**. Kai Petersen and Claes Wohlin proposed a checklist for this in 2009, thinking of studies done in industry [@petersen2009]. A company article that gives the size, the team and the constraint is a brick. One that says only "10x" is a poster.

## Open problems
::: aberto How many failures are there for each happy article?
Nobody has shown us that number, and it decides how much a report is worth. **How to investigate:** follow from the start a group of teams that announce they are adopting a technique, and see, two years later, who kept it, who left and who wrote. **Threat:** those who agree to be followed already take more care.
:::

::: aberto Can we measure whether a blog deserves trust?
Research with experts found no agreement on criteria [@rainer2021, p. 1]. Reasoning markers find little of what they look for [@williams2018]. **How to investigate:** ask teams to decide on the basis of texts with and without the five items, and compare the decision with that of people who have the full context. **Threat:** a laboratory decision wakes nobody at night.
:::

::: aberto Does text written by a machine change the sum?
Some technical articles are already written with help from language models, which imitate the **form** of a report well: context, number, lesson. Li, Bezemer and Hassan used such models to read and classify over a thousand company blog posts [@li2025, p. 1]. If both sides use the machine, what is still a sign that someone did it? Our bet is the detail that costs: the failure with a date, the person who answers the email. **How to investigate:** mix real and invented reports and see which clues experienced people use to tell them apart.
:::

## What would make this lesson change its advice
**A habit of publishing the price and the failure.** If it becomes the rule, reading turns into comparing, and Rosana's wall can shrink.

**A public register of attempts**, like the one for clinical trials, where the team announces before it knows the result. The denominator would appear.

**Proof that imitating fast and correcting beats reading with care.** For changes that can be undone, that is already what we recommend.

## Sentences to take with you
"Ten times in which piece?"

"Who else tried and did not write?"

"It does not suit us because of this, and it would if that."

"The article got the idea right and the address wrong."

"What was left out of your text?"
