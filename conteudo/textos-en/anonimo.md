# ideia
## There are three possible returns, and a test usually follows only one
In the first pass, Raul tested whether someone could say **who** u71 was. That is the best-known return. There are two others, and a dataset may resist the first and fall to the rest.

::: definicao The three returns, in this lesson
Someone has a released dataset and knows something about the world. A return happens when that person finds out, with better accuracy than they would have without the data:
- **Identity:** which record is Ana's.
- **Attribute:** something about Ana that she did not tell, even without finding her record.
- **Presence:** that Ana is in the data, when that already reveals something.
:::

```svg alt="Three arrows leave the released data: who is it, the return to identity; what did they do, the return to an attribute; were they there, the return to presence" legenda="A test that follows only the top arrow can pass a dataset that fails on the other two. Write down which of the three you tested."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="14" y="100" width="112" height="74" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="70" y="132" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">the data</text><text x="70" y="155" font-size="16" fill="#6aaeff" text-anchor="middle">released</text><rect x="212" y="30" width="174" height="60" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="299" y="56" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">who is it?</text><text x="299" y="78" font-size="15" fill="#a9b7c6" text-anchor="middle">identity</text><path d="M126 137C168 137 168 60 198 60" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 60l-11 -7v14z" fill="#fb8b8b"/><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2.8s" repeatCount="indefinite" path="M126 137C168 137 168 60 198 60"/></circle><rect x="212" y="114" width="174" height="60" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="299" y="140" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">what did they do?</text><text x="299" y="162" font-size="15" fill="#a9b7c6" text-anchor="middle">attribute</text><path d="M126 137C168 137 168 144 198 144" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 144l-11 -7v14z" fill="#facc15"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M126 137C168 137 168 144 198 144"/></circle><rect x="212" y="198" width="174" height="60" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="299" y="224" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">were they there?</text><text x="299" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">presence</text><path d="M126 137C168 137 168 228 198 228" fill="none" stroke="#c084fc" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M208 228l-11 -7v14z" fill="#c084fc"/><circle class="pulso" r="6" fill="#c084fc"><animateMotion dur="3.6s" repeatCount="indefinite" path="M126 137C168 137 168 228 198 228"/></circle></svg>
```

Notice the condition "better than they would have without the data". It looks like a detail and is the centre of the lesson. If nearly everyone in a district goes to the Market on Saturday, saying that Ana goes to the Market on Saturday is not a discovery about Ana. It is a guess that would come out right with or without the release. The section "Break it on purpose" shows researchers quarrelling, over data from the United States census, about exactly this comparison.

The three returns match, under other names, the risks that the Brazilian data protection authority describes in its preliminary study, where the "attacker" is the figure of whoever tries [@anpdestudo2024, p. 14]. The three European criteria of 2026 are close relatives, and applying them to each technique is in [aula:protecao]. The question here is another: **how do you organise the test, and what does the result allow you to say?**

## "Anonymous" is a hypothesis about who tries
The Brazilian law treats data as anonymised when the person cannot be identified with reasonable technical means available at the time. If the return is possible with reasonable effort, the data is still personal, and what is reasonable is measured by objective factors such as cost and time [@lgpd, art. 5, III, and 12, § 1]. The sentence has four blanks: **who** tries, what they **already know**, how much **time** they spend, and what counts as **having succeeded**.

Without filling in all four, "it is anonymous" cannot be true or false. Filled in, it becomes a hypothesis you can test:

*Someone from the city, with no special training, who knows three journeys of a colleague, with the internet and half a day's work, cannot link a record to that colleague more accurately than a guess would.*

The sentence is long and can be proved wrong by Friday. It is the opposite of a rubber stamp.

One sum helps to organise the conversation. The chance of a return is the chance of someone **trying** times the chance of **succeeding**, if they try [@dentremont2026, p. 6]. Technique reduces the second. Contracts, passwords and access logs reduce the first. In an open release the first part is out of your hands: anyone, in any year, may try. The second is what is left. That is why a dataset on the internet calls for a harder test than the same dataset in a closed room.

## Finding someone without a name is still finding them
An honest doubt: if Beto never learns that u71 is called Ana, has anyone been identified? It depends on what he can **do**.

A code that repeats already lets someone be singled out for treatment. An advert can follow u71. A guard can wait for u71 in the Square at 7 am on Monday, without knowing who will come. The person he meets is Ana, and the name would serve only for the report. The European data protection board works along this line: recognising someone from one interaction to the next may be identification, even without a name, and, the other way round, a unique row may identify nobody [@dentremont2026, p. 6]. The Brazilian law calls personal the information about a person who is identified **or identifiable** [@lgpd, art. 5, I].

For the test the consequence is practical. The line "what counts as a hit" has to say whether a record that is **isolated and followed over time** already counts, or whether you must reach the name. Both choices are defensible. Leaving it blank is not, because the argument will come after the result, and each side will choose the definition that suits it.

## The idea was born among people who count people
The test of return did not come from computer security. It came from statistics offices, which have to publish tables about the population without exposing anyone.

In 1988 a researcher simulated intruders against data from the German microcensus, with characters such as the tax investigator and the journalist, each knowing different things. The account is in an article by Caroline Tudor, George Cornish and Keith Spicer, of the British statistics office, who looked for tests with real people and found almost none [@tudor2014, p. 112]. In 1990 Jelke Bethlehem and colleagues were already using **uniqueness**, that is, how many people are unique in a combination of characteristics, to estimate the risk. They concluded that useful data can be released only if part of the risk is handled by legal arrangements, and not only by cutting detail [@bethlehem1990]. I read the abstract.

The push to test with people came from a court. In the United Kingdom a health department refused to disclose small numbers, for fear of exposure. In 2011 the court found the protection overly cautious, and gave weight to the fact that the department offered no practical evidence of the risk [@tudor2014, p. 113]. The following year the British regulator began to recommend the **motivated intruder** test: someone reasonably competent, with the internet and determination, who is neither a specialist nor a criminal [@tudor2014, p. 114, 118].

The story carries a lesson that gets lost. The test was asked for in order to correct **too much** caution, and not too little. It serves both sides: it stops you releasing what exposes people and stops you hiding, out of fear, what the city needs to know.

## Counting unique people or setting someone loose to search
There are two ways to measure the return, and they come from different families.

| | Counting | Trying |
|---|---|---|
| Question | How many people stand alone with such clues? | Can someone find a real person? |
| Who does it | A program, over the whole dataset | People, with a clock and the internet |
| Strength | Covers everyone; repeats for free | Shows clues nobody had foreseen |
| Blind spot | Depends on the columns chosen | Covers few targets; depends on who tried |
| Typical error | Calling found a person who is only unique | Calling safe a dataset nobody searched well |

::: debate Which of the two decides?
Those who count say that trying is anecdote: six people in an afternoon do not represent the world. Those who try say that counting is theory: being unique in the spreadsheet gives nobody a name. The European board accepts the second argument. A record may be unique and still lead to nobody, if nothing in it can be linked to another source [@edpb2026, p. 31].

The British statistics office does not choose. Its guidance treats the test with people as a **secondary** tool, a snapshot of the risk with those intruders and those data, always alongside the analysis of unique records [@onsteste, section 4]. The practical order that follows: count first, repair what the count shows, and only then spend people's time.
:::

## What stays with the neighbouring lessons
Masking, tokenising, k-anonymity, differential privacy and hashing are in [aula:protecao], with the proofs. Counting different people without knowing who they are has a case in [aula:metricaspessoas]. The impact report this assessment goes into belongs to [aula:lgpdregistro]. Deleting what was released by mistake, when that is possible, is the subject of [aula:titular]. What stays here is the design of the test, the reading of the result and the conversation with whoever wants to publish on Friday.

# imagine
## The party is right about the clues and misleads about who is watching
The fancy-dress party shows the essential point: the mask covers the face and leaves the laugh, the bicycle and the time of leaving. Three ordinary clues settle it. And nobody did anything wrong to put them together.

It misleads on four points.

**At the party, whoever guesses knows the person.** That looks like a weakness of the comparison, and it is its most realistic part. In a recent test by the British statistics office, most of the claims were about family and friends, and not about strangers [@dentremont2026, p. 23]. The most dangerous observer is rarely a genius on the other side of the world. It is someone who knows what time you leave.

**The party ends; the dataset stays.** Whoever guessed wrong at the party goes home. Whoever has a copy of the data can be wrong for three years and right in the fourth, when another release brings the missing clue.

**At the party, the person answers.** "Are you Ana?" She laughs, and the doubt is over. In the data, nobody confirms. That protects, because it leaves uncertainty, and it also hurts: someone may be certain, be wrong, and act. The person pointed at by mistake suffers what the right one would have suffered.

**The party has thirty guests.** If three people left by bicycle at ten, the doubt grows with the number of guests you did **not** see. In a dataset that is only a sample of the city, the question stops being "how many in here?" and becomes "how many out there?". A later section does that sum, and it tends to surprise.

# preveja
## "Nobody managed it, so it is safe"
A team set ten people loose against the data, and none of them found anyone. How much does that guarantee?

| Attempts, all without success | The chance of success may still be up to |
|---|---|
| 5 | 45% |
| 10 | 26% |
| 30 | 9.5% |
| 100 | 3% |
| 300 | 1% |

The right-hand column is the 95% confidence limit, $1 - 0.05^{1/n}$, and the proof is in [aula:verificarprov]. With ten attempts, a risk of one in four would still go unnoticed.

And the table is optimistic, because it assumes **independent** attempts. Ten people from the same team, with the same training and the same idea of how to search, are worth almost one. If all of them went for the street name, nobody tested the bus timetable. For the result to grow with the number of people, they need **different knowledge**: someone from the district, someone who cycles, someone who builds spreadsheets, someone who has never seen the data.

## "I am certain it is her"
Ask whoever found someone to say how certain they are. The test of the 2011 British census did so with 18 volunteers, and the table deserves a place on the wall [@tudor2014, p. 124].

| Stated confidence | Claims that were correct |
|---|---|
| 0 to 19% | 0% |
| 20 to 39% | 11% |
| 40 to 59% | 38% |
| 60 to 79% | 67% |
| **80 to 100%** | **47%** |

Confidence keeps pace with accuracy up to a point, and then falls away. Those who were **absolutely sure** were wrong more than half the time. Part of the reason is that the data had been swapped on purpose, and another part is human: people who forgot what their own household had answered, or who misread the table [@tudor2014, p. 122].

The study has clear limits: 18 people, almost all from the office itself, a few dozen claims, and the authors left out counts so as not to expose anyone. Even so, it separates two questions that always get mixed. "Will someone think they found somebody?" and "will someone find somebody?" have different answers, and both do harm.

## "You would need a travel diary"
That is more or less what an Australian transport body wrote before releasing 1.8 billion card records: only someone with detailed knowledge of when and where the person had travelled could do it, and it would be very hard to tell apart from other, similar cards [@ovic2019, p. 33].

Three researchers began with their own cards. With **one** boarding time, at rush hour, one of them found 48 possible cards. With **two**, only his own was left [@culnane2019, p. 3]. The "diary" had two lines. The whole case is in the section "Break it on purpose".

The mistake has a general form. Whoever publishes imagines that the observer needs to know **a lot**. What counts is knowing **something rare**, and the combination of two common things is already rare.

## "There is no way back from a count"
The short part ended with a table of counts, and it protects far better than the trips. Place your bet: if the table shows 14 people in Centro in the morning and 11 at the Market in the morning, hides the small group and states "28 people in total", what can be found out?

Almost everything. The answer is further on, with a program of about twenty lines that uses nothing but addition.

## "The danger is a specialist"
A 2026 test with internet search data measured the effort. A team of six, with automated search programs, spent on average three hours per confirmed hit [@dentremont2026, p. 24, 35]. The British statistics office works with a similar yardstick for "reasonable effort": a few hours of someone early in their career, with an ordinary office computer [@onsteste, section 3].

Three hours is one evening of curiosity. When someone says "who would go to that trouble?", as Raul did, translate the trouble into hours and ask again.

# rodar
## Each clue multiplies, and so two are nearly enough
Go back to Beto and what he remembers. Suppose a dataset with $N$ people. For any one clue about Ana, each other person has a chance $q$ of matching it too.

::: teorema How many are left after m clues
If the clues are independent and each other person matches each one with chance $q$, the expected number of **other** people who match all $m$ clues is $(N-1)\,q^m$, and the chance that Ana stands alone is $(1 - q^m)^{N-1}$.
:::

::: demonstracao
A given person matches all $m$ clues with chance $q^m$, since the clues are independent. Adding over the $N-1$ others, the expectation is $(N-1)q^m$. Ana stands alone when nobody matches. Each person fails to match with chance $1 - q^m$, and, since people are independent, the chance that all fail is $(1-q^m)^{N-1}$.
:::

Put in the numbers of an invented dataset: 300 people, 8 trips each, 6 places, 7 days and 14 possible hours. That makes 588 combinations of day, hour and place. The chance that another person has a given combination is about 1.35%. With one clue, on average four other people are left. With two, 0.05. The jump is brutal because the chance was **multiplied** by itself.

But the assumption of independence is false in an important way. People have routines. Whoever is in the Square at 7 am on Monday tends to be there at 7 am on Tuesday. The short part warned that the data draws at random and that real people repeat themselves. The program compares the two cities.

```python rodar
import random

PLACES, DAYS, HOURS = 6, 7, 14


def loose(luck):
    return {(luck.randrange(DAYS), luck.randrange(HOURS), luck.randrange(PLACES)) for _ in range(8)}


def routine(luck):
    hour = luck.choice([1, 1, 2, 2, 3, 11, 12, 12])
    place = luck.choice([0, 0, 0, 1, 1, 2])
    fixed = {(day, hour, place) for day in range(5)}
    free = {(luck.randrange(DAYS), luck.randrange(HOURS), luck.randrange(PLACES)) for _ in range(3)}
    return fixed | free


def alone(mode, clues, people=300):
    luck = random.Random(5)
    data = [mode(luck) for _ in range(people)]
    total = 0
    for trips in data:
        seen = set(luck.sample(sorted(trips), clues))
        total += sum(seen <= other for other in data) == 1
    return total / people


for name, mode in (("at random", loose), ("routine", routine)):
    parts = [f"{alone(mode, k):.0%}" for k in (1, 2, 3, 4)]
    print(f"{name:11}", *parts)
```

```svg alt="Lines with the share of people left alone for 1, 2, 3 and 4 known trips: at random 2, 96, 100 and 100; with routine 9, 60, 73 and 86" legenda="Both lines use 300 invented people. The blue one climbs more slowly because people with the same timetable hide one another, and starts higher because anyone with a rare timetable shows up with one clue."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><path d="M50 230H384" fill="none" stroke="#475569" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M50 230V40" fill="none" stroke="#475569" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><text x="44" y="236" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="44" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><path d="M80 226L170 57L260 50L350 50" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80" cy="226" r="6" fill="#fb8b8b"/><circle cx="170" cy="57" r="6" fill="#fb8b8b"/><circle cx="260" cy="50" r="6" fill="#fb8b8b"/><circle cx="350" cy="50" r="6" fill="#fb8b8b"/><path d="M80 214L170 122L260 99L350 75" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80" cy="214" r="6" fill="#6aaeff"/><circle cx="170" cy="122" r="6" fill="#6aaeff"/><circle cx="260" cy="99" r="6" fill="#6aaeff"/><circle cx="350" cy="75" r="6" fill="#6aaeff"/><text x="196" y="144.0" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">60%</text><text x="260" y="126.6" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">73%</text><text x="350" y="103.19999999999999" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">86%</text><text x="162" y="47.19999999999999" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">96%</text><text x="110" y="222.8" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">9%</text><text x="80" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">1</text><text x="170" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">2</text><text x="260" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">3</text><text x="350" y="254" font-size="16" fill="#e6edf3" text-anchor="middle">4</text><text x="215" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">known trips</text><text x="50" y="22" font-size="15" fill="#fb8b8b" text-anchor="start">red: at random</text><text x="388" y="22" font-size="15" fill="#6aaeff" text-anchor="end">blue: with routine</text></svg>
```

The result goes against an intuition on each side.

**Routine hides people, and hides them a little.** In the city with habits, two trips isolate 60% of people, and not 96%. Colleagues who take a bicycle at the same time and place cover for one another. The second clue says little when the first had already announced it.

**Routine exposes sooner whoever is different.** With one clue, the city with habits isolates 9%, against 2%. These are the people with rare timetables, or the trips outside the usual pattern. Someone who works at night has no colleagues of the same timetable to hide behind.

This changes the design of the test. Drawing targets at random measures the **ordinary** person, who is the best protected. Include on purpose the rare hours, the small stations and the special cards, and report the two numbers separately. A good average result can hide a whole group that is exposed.

Real datasets confirm the order of magnitude, on different scales. Yves-Alexandre de Montjoye and colleagues, with 15 months of phone data on 1.5 million people, found 95% unique with four points of place and time [@demontjoye2013]. Apostolos Pyrgelis and colleagues saw the same thing from above, with data from a whole country: people who moved among more places were easier to find. The traces identified passed through 16.7 locations on average, against 5.5 for the hard ones [@pyrgelis2018, p. 10].

## Finding a match is not finding the person
Beto found a record that matches. What is that worth, if the data holds only **part** of the city?

```svg alt="In the data there is one person with those clues; in the city there are five; the chance of the match being right is one in five" legenda="Being unique in the sample is not being unique in the city. The missing question is how many people outside the data share the same clues."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="40" width="120" height="150" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="74" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">in the data</text><circle cx="74" cy="90" r="10" fill="#facc15" opacity="1"/><path d="M58 124q16 -34 32 0z" fill="#facc15" opacity="1"/><text x="74" y="160" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">only one</text><rect x="200" y="40" width="186" height="150" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="293" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">in the city</text><circle cx="236" cy="72" r="10" fill="#facc15" opacity="1"/><path d="M220 106q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="293" cy="72" r="10" fill="#facc15" opacity="1"/><path d="M277 106q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="350" cy="72" r="10" fill="#facc15" opacity="1"/><path d="M334 106q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="264" cy="132" r="10" fill="#facc15" opacity="1"/><path d="M248 166q16 -34 32 0z" fill="#facc15" opacity="1"/><circle cx="322" cy="132" r="10" fill="#facc15" opacity="1"/><path d="M306 166q16 -34 32 0z" fill="#facc15" opacity="1"/><path d="M136 112H188" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M198 112l-11 -7v14z" fill="#facc15"/><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="2s" repeatCount="indefinite" path="M136 112H190"/></circle><text x="200" y="222" font-size="16" fill="#e6edf3" text-anchor="middle">five with the same clues</text><text x="200" y="246" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">1 chance in 5 of being right</text></svg>
```

If the data holds 10% of people, Ana's clues may match someone else who is in the sample, while Ana was left out. Chris Skinner and Mark Elliot proposed measuring the risk like this: given that the record is unique in the sample and matches someone in the population, what is the **chance that the match is right**? And they showed that it can be estimated from the sample alone, without knowing the city [@skinner2002]. I read the abstract; the proof below is this lesson's, for the simplest case.

::: teorema The chance that a unique match is right
Each person enters the data with chance $\pi$, independently. Let $n_1$ be the number of combinations that appear once in the data, and $n_2$ those that appear twice. Then
$$ \theta = \frac{\pi\,n_1}{\pi\,n_1 + 2(1-\pi)\,n_2} $$
estimates the ratio between the correct unique matches and all the possible matches with a combination that is unique in the data.
:::

::: demonstracao
Call $F$ the number of people in the city with a certain combination, and $f$ the number of them in the data. If $f = 1$, one of the $F$ people is the one in the record and the other $F-1$ are lookalikes. The possible matches add up to $F$, and only one is right. The number of right matches is $n_1$. The number of wrong ones is the sum of $F-1$ over the combinations with $f = 1$.

That sum has to be estimated, because nobody sees $F$. With $F$ fixed, $\Pr[f=1] = F\pi(1-\pi)^{F-1}$ and $\Pr[f=2] = \frac{F(F-1)}{2}\pi^2(1-\pi)^{F-2}$. Multiplying the first by $F-1$ and comparing it with the second,
$$ (F-1)\Pr[f=1] = \frac{2(1-\pi)}{\pi}\Pr[f=2] $$
Adding over all combinations, the expectation of the sum we want is $\frac{2(1-\pi)}{\pi}$ times the expectation of $n_2$. Replacing expectations by the values observed, the fraction that is right is $n_1 / \left(n_1 + \frac{2(1-\pi)}{\pi}n_2\right)$. Multiplying by $\pi$ above and below gives the formula.
:::

The program creates a city of 6,000 people, hides the answer and checks the sum.

```python rodar
import random
from collections import Counter


def city(luck, people, combinations):
    weights = [1 / (i + 1) for i in range(combinations)]
    return luck.choices(range(combinations), weights, k=people)


def measure(share, people=6000, combinations=3000):
    luck = random.Random(3)
    everyone = city(luck, people, combinations)
    sample = [c for c in everyone if luck.random() < share]
    in_city, in_data = Counter(everyone), Counter(sample)
    one = [c for c, n in in_data.items() if n == 1]
    two = sum(n == 2 for n in in_data.values())
    real = len(one) / sum(in_city[c] for c in one)
    formula = share * len(one) / (share * len(one) + 2 * (1 - share) * two)
    return len(one), two, real, formula


for share in (0.1, 0.5, 0.9):
    one, two, real, formula = measure(share)
    print(
        f"{share:.0%} of the city: {one} unique, {two} pairs; "
        f"right {real:.0%}, by formula {formula:.0%}"
    )
```

With 10% of the city in the data, only **one in four** unique matches is right, although each of them looks like a discovery. With 90%, nine in ten. The formula came close without seeing the city.

Three readings follow. The sample **protects**, and you can say how much. The protection is for the average: someone with a trait known to be unique in the whole city gains nothing from the sample. And the protection vanishes if someone knows that Ana **is** in the data, because then the lookalikes outside no longer count. That is why the return to presence, the third on the list, is worth so much to an attacker.

::: limite What the sum does not see
It assumes an independent draw and clues without error. A claim such as "we only used 10% of customers" tends to fail on the first assumption: the sample is of those who use the app, and that is a clue already. In censuses and surveys, errors in the answers get in the attacker's way. Walter Müller and colleagues measured this effect with German data and concluded that the real risk was smaller than had been assumed, because of the natural imprecision of answers [@muller1995]. I read the abstract. The research dates from 1995, before the internet as we know it.
:::

## How many targets, and how many people trying
Two short sums help you decide the size of the test.

**The targets.** Suppose 5% of people are exposed, and that the attacker always succeeds when the target is one of them. Drawing 20 targets, the chance of hitting at least one exposed person is $1 - 0.95^{20}$, or 64%. If those exposed are 1%, it falls to 18%. A test with 20 random targets passes, four times in five, straight over a problem that affects one person in a hundred. In a dataset of 40,000, that is 400 people. So choosing rare targets is not cheating against the data. It is the only cheap way of looking where the problem usually is.

**Who tries, later.** Your test has three attackers for an afternoon. The internet has many, for years. If each serious attempt has a chance $s$ of working, the chance that one of $n$ independent attempts works is $1 - (1-s)^n$. With $s$ at 2%, 50 attempts already pass 63%, and 200 pass 98%. The 2026 study did a similar sum with its own result: in the main scenario it would take more than 25 independent teams for the risk to pass the yardstick; in the scenarios the authors consider more realistic, 6 to 8 [@dentremont2026, p. 37-38].

The second sum is the best reason to separate open release from controlled access. In a room with twenty registered researchers, you know who $n$ is. On the internet, it only grows.

## The hidden cell comes back by subtraction
The table in the short part hides Centro at night. Now Íris adds, in the presentation, an innocent line: "28 people cycled that day". The program lists every table compatible with what was published.

```python rodar
from itertools import product

PUBLISHED = {"Centro morning": 14, "Market morning": 11}


def possible(total):
    found = []
    for night_c, night_m in product(range(10), repeat=2):
        tally = sum(PUBLISHED.values()) + night_c + night_m
        if total is None or tally == total:
            found.append((night_c, night_m))
    return found


for name, total in (("no total", None), ("total 28", 28)):
    values = possible(total)
    centro = sorted({c for c, _ in values})
    print(name, "|", len(values), "tables | Centro at night:", centro[0], "to", centro[-1])
market_shut = [v for v in possible(28) if v[1] == 0]
print("Market shut at night | Centro at night:", market_shut[0][0])
```

```svg alt="Table with Centro morning 14, Centro night hidden, Market morning 11, Market night zero and total 28; subtraction gives back 3" legenda="The hidden cell comes back by subtraction. Either the total goes, or a second cell has to be hidden too."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="76" y="34" font-size="16" fill="#a9b7c6" text-anchor="middle"></text><text x="186" y="34" font-size="16" fill="#a9b7c6" text-anchor="middle">morning</text><text x="296" y="34" font-size="16" fill="#a9b7c6" text-anchor="middle">night</text><text x="76" y="81" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Centro</text><rect x="134" y="48" width="104" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="186" y="80" font-size="19" fill="#6aaeff" text-anchor="middle" font-weight="700">14</text><rect x="244" y="48" width="104" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="296" y="80" font-size="19" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="76" y="143" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Market</text><rect x="134" y="110" width="104" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="186" y="142" font-size="19" fill="#6aaeff" text-anchor="middle" font-weight="700">11</text><rect x="244" y="110" width="104" height="50" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="296" y="142" font-size="19" fill="#a9b7c6" text-anchor="middle" font-weight="700">0</text><rect x="134" y="180" width="214" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="241" y="209" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">published total: 28</text><text x="200" y="254" font-size="19" fill="#fb8b8b" text-anchor="middle" font-weight="700">28 − 14 − 11 − 0 = 3</text><path d="M348 203C392 203 392 73 362 73" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M352 73l11 -7v14z" fill="#fb8b8b"/><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M348 203C392 203 392 73 362 73"/></circle></svg>
```

Without the total there are a hundred possibilities, and Centro at night can be anything from zero to nine. With the total, four are left. And anyone who lives in the city knows that the Market shuts at 6 pm. That person needs no program: the answer is **three**.

::: teorema A single gap hides nothing
If a table publishes the total of a row and all its cells but one, the hidden cell is determined. For any doubt to remain, each row and each column with a published total must have zero or at least two hidden cells.
:::

::: demonstracao
The missing cell is the total minus the sum of the published ones, and only one number has that property. If a row with a published total has exactly one hidden cell, this sum reveals it, which proves that the condition is necessary.
:::

The condition is necessary, and not sufficient. Three cells hidden in unlucky positions may still be solved by combining rows and columns, like a number puzzle. And what is published **somewhere else** also counts as a total. Oliver Duke-Williams and Philip Rees studied the case of two divisions of the same territory: publishing for two similar sets of boundaries lets a reader subtract one from the other and get numbers for tiny areas. With large areas, the practice proved safe in their experiments [@dukewilliams1998]. I read the abstract.

For the test of return, this becomes a task with a name: **the attacker receives everything that has been published before**, and not only the new file. Friday's presentation, the news item on the website and last year's table all go into the pack.

# linhas
## The protocol fits on one page, written before the attack
A test of return is worth what was agreed **before** anyone opened the data. These nine lines are this lesson's, put together from the British guidance [@onsteste], the Brazilian authority's study [@anpdestudo2024] and the 2026 test [@dentremont2026].

| Line | What to write | Vila Aurora's example |
|---|---|---|
| 1. The file | The exact version, with seal and date | The final table, after the last clean-up |
| 2. For whom | Who will receive it | Anyone, over the internet |
| 3. Who tries | Profiles, and what each already knows | Colleague; neighbour; analyst with no ties to anyone |
| 4. The return | Identity, attribute or presence | All three, reported separately |
| 5. The targets | Drawn at random **and** chosen among the rare | 20 at random, 10 with night-time hours |
| 6. The time | Hours per person, and what may be used | 4 hours, internet, earlier releases |
| 7. The hit | What counts, and who checks | Raul checks; the attackers are not told |
| 8. The yardstick | The number that fails it, with the reason | One confirmed hit among the rare fails it |
| 9. The validity | What forces a repeat | New data, new breakdown, or 12 months |

```svg alt="Cycle of four boxes: yardstick written before looking, attack against the clock, checking by someone else and a signed decision; the return to the yardstick happens when new data comes out" legenda="The order matters more than the technique. A yardstick written after the attack bends to the result. The dashed arrow is the part hardly anyone puts in the diary."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="20" y="30" width="160" height="70" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="100" y="60" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">1. yardstick</text><text x="100" y="84" font-size="15" fill="#a9b7c6" text-anchor="middle">before looking</text><rect x="220" y="30" width="160" height="70" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="300" y="60" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">2. attack</text><text x="300" y="84" font-size="15" fill="#a9b7c6" text-anchor="middle">against the clock</text><rect x="220" y="160" width="160" height="70" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="300" y="190" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">3. checking</text><text x="300" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">someone else</text><rect x="20" y="160" width="160" height="70" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="190" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">4. decision</text><text x="100" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">signed</text><path d="M180 65H208" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M218 65l-11 -7v14z" fill="#a9b7c6"/><path d="M300 100V148" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M300 158l-7 -11h14z" fill="#a9b7c6"/><path d="M220 195H192" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><path d="M182 195l11 -7v14z" fill="#a9b7c6"/><path d="M100 160V112" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="6 7"/><path d="M100 102l-7 11h14z" fill="#a9b7c6"/><text x="200" y="256" font-size="16" fill="#e6edf3" text-anchor="middle">new data out there? back to 1</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M182 65H214"/></circle><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2s" repeatCount="indefinite" path="M300 102V152"/></circle><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="2s" repeatCount="indefinite" path="M218 195H186"/></circle></svg>
```

Line 1 looks like bureaucracy and has already brought down a dataset made by competent people: the file tested on Tuesday was not the one that went out on Thursday. The story is in [aula:protecao]. Line 8 is the one most often left for later, and choosing the yardstick with the result in hand is choosing the result.

## The yardstick does not come ready-made
In Brazil the authority has not set a number. The preliminary study leaves it to whoever processes the data to define the acceptable risk, points out that sensitive or financial data calls for a lower limit, and proposes measuring and comparing [@anpdestudo2024, p. 19]. It includes an example with an acceptable risk of 0.35 and a measured risk of 0.31 [@anpdestudo2024, p. 48]. That illustrates a method. Using 0.35 as "the authority's" limit would be a mistake. The action on the topic was still in progress on the agenda of 28 December 2026 [@agenda2026].

The 2026 European test arrived at a yardstick of 0.47%, starting from precedents and from assumptions about the controls on whoever receives the data [@dentremont2026, p. 31]. With one assumption changed it came down to 0.32%, and in another scenario to around 0.1%, practically level with the result [@dentremont2026, p. 31, 38]. The number has decimal places and depends on choices. That does not make it useless. It obliges you to publish the choices alongside.

For a city or a medium-sized company, this lesson suggests a yardstick in words, with three questions:

1. **How many people** do we accept exposing? If they are real people, "0.1%" of 40,000 is 40 neighbours.
2. **What is the worst case** for one of them? For someone running away from somebody, one is already too many.
3. **Who signs** beneath the answer to the first two?

## Who tries, and what they receive
The British guidance describes two formats. In the **internal** one, a few volunteers who know this kind of data spend about half a day trying. In the **external** one, an experienced organisation receives a list of people who are in the data and tries to find their records. In both, each claim carries a degree of confidence [@onsteste, section 3].

The second format simulates what specialists call **response knowledge**: the attacker already knows that the person is there. It is harder on the data and more realistic for colleagues and relatives. The sum in the previous section shows why: the protection given by the sample disappears.

Four precautions separate a test from a leak [@onsteste, section 6].

- **The attacker is not told what was right.** Otherwise the test would teach identities.
- **Whoever checks is not whoever attacks.** And nobody searches for the person who will check.
- **The data does not leave the room.** The computer with the data has no internet; the searching is done on another machine.
- **There is a signed undertaking, and notes are destroyed** when they are no longer needed.

An ethics committee went further in the 2026 test: it forbade trying to find friends and relatives, and the team received only aggregate numbers about its own hits [@dentremont2026, p. 23-24]. The ban protects people and **weakens the test**, because it removes the most likely observer. The authors say so. Do the same: write down what your precaution left unmeasured.

## Three numbers, and not one
The result of a test is usually told in one word: "found" or "not found". Ask for three numbers.

| Measure | Question | Who cares |
|---|---|---|
| **Reach** | Of every 100 targets, how many were truly found? | Whoever decides to publish |
| **Precision** | Of every 100 claims, how many were right? | Whoever might be pointed at by mistake |
| **Effort** | How many hours per hit? | Whoever judges what is "reasonable" in law |

The 2026 test shows why all three are needed. The team aimed at 98,501 people in six countries. It sent 1,972 suspected matches to be checked, and 93 were right. The reach was 0.094%. The precision, 4.7%. The effort, three hours per hit [@dentremont2026, p. 34-35].

The first number is reassuring. The second has two readings, and both hold. For the attacker, 95 errors in 100 make the data of little use. For those in the data, it means some twenty people pointed at wrongly for each person found, and whoever points cannot tell which is which. The third puts an end to the talk that "nobody would go to that trouble".

Always compare with a **guess made without the data**. The difference between the two scores is what the release gave away.

::: exemplo The gain over the guess
Noemi, a volunteer, states the district where 40 people live, using the data. She gets 30 right, or 75%. Raul asks how many she would get right **without** the data, by always naming the most populous district. He does the sum: 28, or 70%. The gain is 5 points, and not 75. If, among the 10 people who live in the small districts, she got 7 right with the data and none without it, the gain there is 70 points. The average was hiding the group that matters most. Invented numbers.
:::

## Turn "reasonable" into hours and money
The law asks for objective factors, such as cost and time [@lgpd, art. 12, § 1]. The test produces them free of charge, if someone starts the clock.

Take the effort per hit and put a price on it. In the 2026 study, three hours at an average European labour cost come to about 106 euros per hit, not counting the spending on artificial intelligence tools [@dentremont2026, p. 35]. Then ask **to whom that would seem expensive**.

| Who | What finding one person is worth | Are three hours a lot? |
|---|---|---|
| Someone chasing debts in bulk | Little per person | Yes, unless they automate |
| A newspaper with a name in mind | A good deal | No |
| Someone trying to locate an ex-partner | Everything | Not at all |

The third row appears in no cost spreadsheet, and it is the one that hurts most. The Australian information commissioner listed that case among the risks of the transport cards: spouses, custody disputes, stalking [@ovic2019, p. 24]. Reasonable effort is not that of an average person. It is that of someone with that motive.

Honesty calls for a caution in the other direction. The clock in the test starts when the person sits down. A real attacker's includes finding out that the data exists, downloading it and understanding it. Note what you handed over ready.

## Before testing, cut the question
The most effective decision in the short part was not a technical one. It was Íris going back to the question: "how many people, in which district and at what time of day". A little discipline before the attack is worthwhile, and saves you from testing what should not even exist.

1. Write the question that the release answers, in one line.
2. For each column, say which part of the question it answers. A column with no answer goes.
3. For each level of detail, ask whether the decision would change with one level less. Part of the day instead of the hour; district instead of street; month instead of day.
4. Only what is left goes to the test.

Step 3 has a curious measurement behind it, which the Australian researchers drew from the transport cards. With the exact time and place, a single boarding left almost 80% of cards standing alone, in the week they analysed. Cut to the minute, two boardings with place still isolated many people [@culnane2019, p. 7]. Taking out the seconds looked like a large cut and hardly moved the result. **Measure the cut; do not trust its size.**

Ekler Paulino de Mattos's doctoral thesis, at the Federal University of Minas Gerais, deals with the reverse problem, whether the data is still useful after the cut. He studied open mobility data in cities and observed that many protection mechanisms are fixed or badly calibrated, and do not follow how the city moves. He proposes choosing the protection according to the intended use, and assessing the quality of the result [@mattos2024, p. 8]. I read the abstract and extracts. It is the technical version of Íris's sentence: first the question, then the protection.

## Vila Aurora's page, filled in
::: exemplo Result of the test of return, 9 December 2026
**File:** table of counts by district and part of the day, version 3, with the day's total. **For whom:** the internet. **Who tried:** three people, four hours each: one who cycles, one from the library, one analyst. **They also received:** the week's presentation and the 2025 table.
**Prior count:** 1 hidden cell in a row with a total. Already failed on the count; we went on in order to learn.
**Claims:** 4. **Right:** 1, by subtraction, with 90% stated confidence. **Wrong:** 3, with 60%, 80% and 85%. **Time to the hit:** 40 minutes.
**Yardstick written on 2 December:** one confirmed hit among the small groups fails it. **Result:** failed.
**Change:** the day's total goes; a note comes in, "Centro at night had fewer than 10 people". **New test:** with two people who did not take part in this one.
**What we did not measure:** cross-matching with the fitness app where many people publish their routes. **Validity:** until a new table comes out, or December 2027. **Signed:** Raul and Íris. All invented.
:::

The most valuable line is the last but one. A test that lists what it did not measure can be improved by someone else. One that says "passed" can only be repeated or proved wrong.

# quebre
## Raul's nickname has fifteen million relatives
The short part showed a hash that came undone by trying ten thousand registration numbers. The mistake underneath was to treat the **code** as the place where the risk lived. In the next case nobody had to break any code at all.

In July 2018 the public transport body of an Australian state handed over, for a programming contest, three years of boardings and exits: 1.8 billion records from 15.1 million cards [@ovic2019, p. 7]. The card number had been swapped for another. The notice to participants said there was no confidentiality agreement and that they could do what they liked with the data [@ovic2019, p. 13].

Three researchers from the University of Melbourne ran the test that the body had not run. They did it in three steps, and each serves as a script [@culnane2019, p. 3-5].

1. **They found themselves.** They had registered cards, with their history online. Two times isolated each of them.
2. **They found a colleague.** They started from their own record, looked at who had boarded at the same place and moment, and used what they knew of his work and home. A single trip together was enough.
3. **They found someone through what he published.** A member of parliament commented on his journeys on social media. The card type, reserved for members of parliament, left two candidates at one station. The messages confirmed which. He agreed to the use of his case in the report.

The second step teaches the most. **Whoever finds themselves in the data gains a lever for finding others.** The question "can anyone find themselves here?" is the cheapest test there is, takes an afternoon and is almost never done.

A research institute hired by the information commissioner reached the same place by another road. Knowing two events on the same day, with the station and the time rounded to ten minutes, 61% of the combinations were unique. At the five busiest city-centre stations, 9.8% [@ovic2019, p. 22]. Notice the difference between the two numbers: it is the city with routine from our program. The crowd protects those who are in the crowd.

### Why the body did not see it
Paper was not lacking. There was an impact assessment, approved by the person answerable for the data and by the person who ran the technology [@ovic2019, p. 12]. It started from the conclusion that nothing there was personal, and the part on re-identification was dismissed in a few lines [@ovic2019, p. 33-34]. There was no outside help, nor any written procedure for that kind of treatment [@ovic2019, p. 36].

The body disagreed, and its position deserves telling: without the link between card and holder, which was kept back, there would be no way of identifying anyone, and so no personal information had left [@ovic2019, p. 21]. It is a coherent argument for a definition of "identify" that accepts only the route through the customer register. The test showed three other routes. The Brazilian law speaks of **direct or indirect** association [@lgpd, art. 5, XI], and points the same way.

::: limite What the case does not prove
The researchers found few people, and they had advantages: their own history, a colleague on the same trip, a rare card. The study does not say how many passengers a stranger would find. The uniqueness they measured covers one week. It says that the path exists, is short and needs no break-in.
:::

## Seven hits in forty-three
The same Melbourne group had tested, two years earlier, a public dataset of health billing with 10% of the population. The identification of people was encrypted, and the dates had been shifted by up to two weeks. The team put together 43 queries from what the press published about the lives of well-known people, such as children's birth dates or dates of surgery. Seven returned a unique record [@culnane2017, p. 10].

Read what the authors did with that number. Seven in 43 is some 17%. If the data holds 10% of people, you would expect to find about four **who were really there**. The excess may be luck, or it may be lookalikes. They write down both possibilities and only then discuss which hits to trust [@culnane2017, p. 10]. It is the theorem of the unique match, done in the head, by people who had every interest in saying "we found seven".

The case also measures a protection that seemed strong. Doubling the size of the date shuffle still left 30,000 women unique by the dates of their childbirths. With three months of shuffling, which would already spoil a good deal of research, more than 9,000 were left [@culnane2017, p. 9]. Shifting the dates was expensive for those who study and cheap for those who attack.

In Brazil, the most complete measurement I found took the road of counting, and not of trying: a team from the Federal University of Minas Gerais worked out, at the invitation of the institute itself, how many students stood alone in the education census. The numbers are in [aula:protecao], and what happened to the datasets afterwards, in [aula:podados].

## Aggregate data has a way back too
The short part's way out was to publish counts. It is the right decision for Vila Aurora, and it is worth knowing how far it goes.

In 2017 Fengli Xu and colleagues announced that, from counts of people per phone mast and per hour alone, with no individual record, they could recover paths with an accuracy of 73% to 91% [@xu2017, p. 1]. The reasoning is elegant. At night hardly anyone moves, so consecutive counts fit together. By day people repeat yesterday's route. Joining the pieces, individual lines come out.

The result caused alarm and was widely cited. Seven years later Nicholas D'Silva and colleagues set out to repeat it. The original article did not give enough detail, and the datasets were commercial and closed. They rebuilt the attack from scratch, on two open datasets, and reached at most 54% on one and 32% on the other, **with improvements** of their own included [@dsilva2024, p. 8]. They concluded that the leak exists, and that the original numbers were exaggerated and depended on strong assumptions about the data.

Keep both halves. A count is not a perfect shield, and the 91% headline did not hold where it could be checked. Notice too what the attack was missing: it returns paths **without names**. The next step is still needed, and that is Beto's.

There is a more modest and firmer return, that of presence. Apostolos Pyrgelis and colleagues showed that it is possible to decide whether a person **is** in a set of counts, with an accuracy that depends on what the attacker knows, on the size of the group and on the period. People's regularity helps the attack [@pyrgelis2017, p. 1-2]. Vincent Guan and colleagues did without much of the prior knowledge and, with groups of a thousand people and unprotected counts, came to separate almost perfectly those who were in from those who were not [@guan2024, p. 2].

Does this matter in Vila Aurora? If the table is "all the city's bicycles", knowing that Ana is in it says nothing. If it is "bicycles from the scheme for people who have lost their jobs", it says everything. **The name of the dataset is data too.**

## The test with no comparison group
The United States census bureau ran against itself the most debated test of return that I found. From the tables of the 2010 census it rebuilt individual records, matched them with commercial databases and checked them against the true answers. It concluded that the old protection had failed and adopted differential privacy in 2020 [@abowd2025, p. 2].

Then the quarrel began.

**Paul Francis** repeated that kind of inference against the **new**, protected version, with an almost laughable method: assuming that each person has the same race and ethnicity as the majority of their block. He was right with 75% precision for 98% of people, better than the original attack, knowing less [@francis2022, p. 1]. For him the point is not that the new protection is bad. It is that the bureau's criterion was calling a violation something that statistics exist to allow.

**Krishnamurty Muralidhar** attacked from another side: there are infinitely many reconstructions compatible with the tables, and each would give different identities. Without showing that the one chosen is the only one, the claim falls [@muralidhar2022, p. 1].

**The bureau answered** with the comparison that was missing. What matters are the people **different from the majority** of the block, for whom the guess is always wrong. Among them, in blocks reconstructed exactly, the attack inferred the right answer for 3.4 million people with 95% accuracy [@abowd2025, p. 1]. And it treated the risk as the distance between the precision of the attack and that of a well-specified guess [@abowd2025, p. 17].

::: debate Who won?
The critics won the method: after them, a test that does not say how well a guess would do is not convincing. The bureau won the question: looking at the average was looking at those who ran no risk. Neither side had to be wrong for the other to be right. The reading is this lesson's, and the discussion of what the new protection costs research and policy lies outside these lines.
:::

For your page, the quarrel becomes two compulsory lines: the score of the **guess** and the score **among those who are different**.

## "It passed", with the payer in the room
The 2026 test with search data is the best described I found. Read also the paragraph hardly anyone reads. The company that owns the data **paid for the study**, supplied the environment and checked the hits; according to the authors, it took no part in the design or the attacks [@dentremont2026, p. 24]. Other tests cited there, run by the company itself, with 10 to 15 specialists over two months, identified people in under two hours [@dentremont2026, p. 10]. The European Commission disputed how representative those were.

Did the company have an interest in both results? It is obliged to **hand over** that data to competitors. A test showing high risk would suit it. The study it paid for showed low risk. That counts in favour of the team's independence, and does not close the matter. The point for your page is the habit: who paid, who checked and whom each result would help.

The same study carries the limitation that matters most. Trying with friends and relatives was forbidden. The risk measured is that of **strangers**.

## "One person doesn't count"
The scene is fictional, like the whole of Vila Aurora.

Wednesday 9 December, 4.20 pm. Noemi, who works at the library and agreed to be one of the attackers, comes back after forty minutes with a folded piece of paper. She did not write the name. She wrote: "Centro, at night: 3. I know who one of them is, and now I know that she was out on Tuesday".

The presentation is on Friday. The auditorium is booked, and the press has been told.

*Raul:* "You know the person. That isn't a test, it's a coincidence. A stranger would never have found her."

*Amauri, head of department:* "It's three in twenty-eight. One person doesn't count. I need someone to sign that it's anonymous, so that I can show it. Raul, you made it. Will you sign?"

What is at stake for each of them?

**Raul** built the table after getting it wrong once already, with the coded dataset. He learned, changed course, worked through the weekend. Noemi's paper tells him that he has got it wrong again, in front of his boss. His objection has a part that is technically true, since knowing the person helps, and a part that is tiredness.

**Amauri** promised cycle lanes in two districts and needs the map to defend the budget next week. If the presentation falls through, those who lose are people cycling in the dark. He is not being cynical. He is comparing a risk he cannot see with a piece of work he can.

**Íris** knows that the scheme depends on precisely that night-time number. **Noemi** is the newest in the place, is not from the field, and is wondering whether she should have kept quiet. The **woman from Centro**, who was out on Tuesday night, is not in the room and nobody will mention her, unless someone decides to.

Raul looks at the paper for a long while. What he says decides what the next volunteer will do.

*"Noemi, thank you. That was what we asked you for."* To Amauri: *"I can't sign 'anonymous'. Last week I wrote that one hit in a small group would fail it. If I change the yardstick today, it was never a yardstick. What I can do is bring you, tomorrow at 10, a version you can show. And I'll sign what it is."*

There were other ways out. **Signing** would have saved Friday and put Raul's name beneath a sentence he knew to be false. **Cancelling** would have protected the woman from Centro and delayed the budget, at a cost that would fall on other people out at night. The way out he chose removes the day's total, joins the two parts of the day in the small districts and replaces the night-time number with a sentence: "there was night-time use in Centro, by fewer than 10 people". Amauri loses the number he liked best. Íris loses precision. The case for the cycle lanes now depends on a new count, in January, over more nights, so that the group grows.

It did not turn out well for everyone. The woman from Centro will never know that there was a meeting about her.

### What research says about that room
**Someone who truly disagrees helps more than someone playing the part.** Charlan Nemeth and colleagues compared groups with a person who disagreed authentically and groups with someone in the role of devil's advocate. Authentic disagreement produced more and better solutions than the three versions of the role [@nemeth2001]. I read the abstract. It is a laboratory experiment. For choosing attackers, it suggests looking for someone who **distrusts the release**, instead of picking a team member to pretend.

**Management changes the size of the test.** In the British census, some of those invited resisted for lack of time, and the problem was solved when senior managers openly backed the task [@tudor2014, p. 118]. Attackers need permission to bring bad news.

**And against caution?** The same British test concluded that the protection was **sufficient**, although some claims were right. The yardstick there was not zero hits. It was that there should be enough uncertainty, with most claims wrong [@tudor2014, p. 115, 127]. Amauri, without knowing it, was defending a respectable position. What could not be defended was changing the yardstick after the result.

::: exercicio The sentence Raul can sign
Write, in up to four lines, a statement about the new version of the table that Raul can sign and Amauri can read aloud. It may not use "anonymous", "safe" or "impossible". Mark it from 0 to 5.
:::

::: solucao
Example: "Three people tried, for four hours each, to find someone in this table. In the first version one succeeded, and the table changed. In today's version two new people tried and did not succeed. We have not tested cross-matching with fitness apps. We will repeat this with each new release." One point for each item: who tried and for how long; what was found, including the hit; what changed; what was not tested; when it is repeated. A statement that leaves out the hit in the first version scores zero: it would be true in every word and misleading as a whole. Take off one point for giving a clue about the person found, such as the district or the night.
:::

**One step up.** A principal sees that the test was booked for two days before the event, and that any finding was bound to become a quarrel. She changes the order: yardstick and test go in on the date when the auditorium is **requested**, and the statement becomes a template with five lines, in which "anonymous" does not appear. A director hears her own question in Amauri's voice. She tends to ask for "someone who will sign", and what she gets is the signature of whoever cannot say no. Next time she asks for "what they tried and what they found". And she asks who, in the city, would pay for the mistake, so that this person has a line on the agenda even without knowing it.

## When testing does harm
- **The test leaks.** Noemi's paper said where and when. The proof of the defect is personal data too: keep the method and the count, and destroy the rest.
- **The test becomes a licence.** "It passed the test of return" can replace "it is anonymous" with the same abuse. Without a date, a yardstick and a list of what was missing, it is the same rubber stamp under another name.
- **The test teaches attackers.** Publishing the full path of a flaw before taking the data down puts people at risk. The Australian information commissioner discussed this before publishing the report, because copies might still exist [@ovic2019, p. 44].
- **The test is drawn by those nearby.** If the attackers are all from the city centre, nobody will recognise the only family in a distant village. Its risk will show up as zero.

# agora
## On Monday: ninety minutes with a file about to go out
The steps are this lesson's. You need one person who did not work on the file, and a room.

1. **Ten minutes, alone.** Write the sentence of the hypothesis: who tries, what they know, how much time, what counts as a hit. Write the yardstick.
2. **Ten minutes.** Look for **yourself**, or for someone in the team who agrees. If the person finds herself, note with how many clues.
3. **Fifteen minutes.** Count: how many rows are unique in the columns an acquaintance would know? In tables, look for a row with a total and a single gap.
4. **Forty minutes, the other person.** She tries, with the internet on another machine and with everything already published. She notes each claim, with confidence from 0 to 100. She does not search for whoever will check.
5. **Ten minutes.** You check and **do not say** which were right.
6. **Five minutes.** Fill in: reach, precision, effort, what was not tested, validity.

Take the page to the meeting, and not the story of whoever was found.

## Exercises
::: exercicio 1. Basic: which return is this?
Classify as identity, attribute or presence. (a) "Record 512 is Beto's." (b) "All five people aged 80 in the table have the same answer, and my grandfather is 80." (c) "My cousin is in the debt scheme's dataset." (d) "She lives in Centro, because 70% of cyclists live there."
:::

::: solucao
(a) Identity. (b) Attribute: nobody knows which row is the grandfather's, and nobody needs to. (c) Presence, and it already reveals the debt. (d) None, until shown otherwise. It is a guess based on the majority, which would give the same result without the data if the proportion were known. It becomes a return to attribute if the data allows better accuracy than that guess.
:::

::: exercicio 2. Basic: how many are left?
In a dataset of 5,000 people, a clue matches each other person with a chance of 2%. The clues are independent. How many other people match, on average, with 1, 2 and 3 clues? With how many clues does the chance of standing alone pass 90%?
:::

::: solucao
$4999 \times 0.02 \approx 100$; $4999 \times 0.0004 \approx 2.0$; $4999 \times 0.000008 \approx 0.04$. The chance of standing alone is $(1-q^m)^{4999}$: with two clues, about $e^{-2} \approx 14\%$; with three, $e^{-0.04} \approx 96\%$. With **three** clues. Before publishing the number, remember the city with routine: if the third clue could already be predicted from the second, it is worth less.
:::

::: exercicio 3. Intermediate: is the match right?
A dataset holds 20% of customers, drawn at random. There are 400 combinations that appear once and 90 that appear twice. Someone found a unique record that matches an acquaintance, and does not know whether he is in the data. What is the chance of being right? And if the acquaintance mentioned that he is in it?
:::

::: solucao
$\theta = \dfrac{0.2 \times 400}{0.2 \times 400 + 2 \times 0.8 \times 90} = \dfrac{80}{80 + 144} \approx 36\%$. Almost two in three such claims would be wrong. If the person is known to be in the data, and the clue has no error, the unique record that matches **is** his: 100%. The remark was worth more than any technique. That is why the test with response knowledge has to exist.
:::

::: exercicio 4. Intermediate: which cells to hide?
A table has three districts and two parts of the day, with totals by row, by column and overall. Only one cell is below 10. (a) Show that hiding only that one does not protect. (b) What is the smallest number of cells to hide, keeping all the totals? (c) Propose a way out that hides nothing.
:::

::: solucao
(a) The row total minus the other cell gives back the value. (b) Four. Its row needs a second gap, and there are only two parts of the day: the other cell in the row goes. Now each of the two columns has a single gap, and needs another. Putting both in the same second district, its row also ends up with two. With fewer than four, some row or column would have exactly one. Four meet the necessary condition, and you still have to see whether the range of possible values is wide enough. (c) Join the parts of the day in the small districts, add up a whole month, or remove the totals. Each way out loses something different, and whoever uses the table should choose.
:::

::: exercicio 5. Advanced: the guess as an opponent
A group of people has an attribute with frequencies $p_1 \ge p_2 \ge \dots$. (a) Prove that, with no information about the person, no guess is right with a chance greater than $p_1$. (b) A release reveals each person's group, and within group $g$ the largest frequency is $m_g$. Write the gain over the guess and show that it is never negative. (c) Give an example in which the average gain is almost zero and that of one group is enormous.
:::

::: solucao
(a) A guess, even one drawn at random, picks the value $i$ with chance $s_i$, independently of the person. The score is $\sum_i s_i p_i \le p_1 \sum_i s_i = p_1$, with equality when always naming the most common.

(b) Let $w_g$ be the fraction of people in group $g$. With the release, the best score is $\sum_g w_g m_g$, and the gain is $\sum_g w_g m_g - p_1$. Call $a_g$ the frequency, in group $g$, of the value that is most common overall. Then $p_1 = \sum_g w_g a_g$ and $a_g \le m_g$. So $p_1 \le \sum_g w_g m_g$.

(c) A thousand people, 990 in a group where 95% have value A and 10 in a group where all have B. Value A has a frequency of $0.99 \times 0.95 \approx 0.94$ overall. The average gain is $0.9405 + 0.01 - 0.9405 = 0.01$, one point. In the group of 10, the score goes from zero to 100%. The average says "almost nothing". For ten people, it was everything.
:::

## A qualifying question: the library of tools
The case brings together situations that appear in very different organisations. The rule about small groups and the one about separating use from cost come from the **author's practice**, and not from a study.

::: exercicio 6. How many people use the drill?
Oficina Comum, fictional, lends tools from four sheds. It wants to show its funders **how many different people** use each type of tool. All the numbers are invented.

1. Counting loans misleads: one person took the same sander 60 times.
2. The data team proposes keeping a fixed code per person instead of the name, and showing only groups of 5 or more.
3. The dashboard would be open on the internet, with filters by shed, tool and month.
4. The hill shed has 11 users. Two of them use the welder.
5. An old house rule says: "no personal data in monitoring reports". The treasurer wants to keep it, and to use the same code to divide the cost of maintenance.
6. Last year's dashboard showed loans by shed and month, hiding nothing, and is still online.
7. The director has already written in the invitation: "fully anonymous data".

Decide what to do with the code, what the dashboard shows, how to test before opening and what to write in place of the sentence in the invitation. Point out what your decision loses.
:::

::: solucao A defensible answer, with comments
**The code.** To count different people you have to tell one from another, and the code does that. It is still personal data: Oficina holds the list and can go back, and the sequence of loans is already a routine. It stays inside, with restricted access and a time limit. **It does not go to the dashboard**, not even disguised in a hidden field in the browser.

**Two questions, two rules.** Use calls for counting people. Maintenance cost calls for tool hours per shed, and not for who used them. The old rule holds in full for cost. The treasurer is right on that point, and the exception for use is written down, with its reason.

**The dashboard.** The free filter is the greatest risk. Five or more per cell does not protect against **two queries**: hill shed in May, 11 people; hill shed in May without the welder, 9. Subtraction gives 2. Swap the filter for a few fixed tables, reviewed as a set, with quarters instead of months and the hill shed added to another for rare tools.

**The old dashboard.** It goes into the attackers' pack. With 1 loan in a month at the hill shed, it shows someone's day. Take it down or aggregate it, and assume that copies exist.

**The test.** First the count: list the possible queries and look for differences below 5. Then three attackers: someone who uses the hill shed, someone from outside, someone who builds spreadsheets. Yardstick written beforehand: any confirmed hit at the hill shed fails it.

**The sentence.** "We show how many people used each type of tool per quarter, in groups of 5 or more. Three people tried to identify someone in these numbers before we opened. We repeat the test with each change." The director has to change the invitation before the dashboard opens. Ask for it in writing and with the text ready.

**What is lost.** The hill shed's welding disappears, and it may be the activity that most needed the money. Tell the funder in conversation, with the permission of the two people, or add up two years.

**Marking, from 0 to 10.** Saying that the code is still personal, with the reason: 2. Separating use from cost: 1. Seeing the subtraction through filters, with a numerical example: 2. Including the old dashboard in the test: 1. Yardstick written beforehand and an attacker from nearby: 2. A sentence that can be checked, without "anonymous": 1. Naming the hill shed's loss: 1. Another acceptable answer is not to open the dashboard and to send a closed report to the funder. Whoever chooses that has to answer the same question about who else will read the report.
:::

## Research that fits in a semester
**Question.** Would open municipal mobility datasets pass a test of return run by residents?

**Method.** Choose three cities with open data on bicycles or buses. Count uniqueness, with and without routine, for 1 to 4 clues. Then, with the approval of an ethics committee, invite participants to look for **themselves**, and nobody else. Record how many clues they used, the time and the confidence. Before publishing any result, tell the city council and agree a time limit.

**Data.** The public datasets and a short form. No individual record leaves the research machine.

**Threats to validity.** Those who agree to take part use the service more and are easier to find. Finding yourself overstates what a stranger would do and comes close to what a relative would. Datasets change format in the middle of the year.

**What would change the conclusion.** If most people could not find themselves even with four clues, the claim that a few trips are enough would not hold for the level of detail that cities publish today.

# lembrar
## What is firm and what is a bet
**Firm, by proof.** Independent clues multiply. A single gap, in a row with a total, hides nothing. Zero hits in ten attempts are still compatible with a risk of one in four.

**Firm, by repeated measurement.** A few points of place and time isolate most people in mobility datasets. Whoever moves differently is found first.

**Evidence, of known size.** The confidence of whoever finds someone does not keep pace with accuracy, in a test with 18 people. A team of six found 93 people among 98,501, at three hours per hit, without trying acquaintances.

**Fallen, in part.** Recovering paths from counts, with up to 91% accuracy, reached at most 54% when another team redid it on open data.

**A bet of this lesson.** The nine-line protocol, the three numbers together and the yardstick in words have never been compared with another way of deciding.

**How far I read.** Of the 25 works cited, 5 were read only as abstracts, and the text says where. Of the rules and reports I read the parts listed. I could not open the British regulator's current page on the motivated intruder, which refused automated reading; the description of it comes from the articles that cite it.

## What is in dispute
::: debate Should the test with people be compulsory?
**For.** It is the only evidence that someone tried. A court has already asked for that evidence from a body that claimed a risk [@tudor2014, p. 113]. And it finds what nobody put on the list of columns.

**Against.** It is expensive, hard to repeat and open to staging. A specialist writing from inside a statistics office, quoted by the British authors themselves, considers it impossible to apply as a routine [@tudor2014, p. 120]. A small organisation would end up with the rubber stamp and without the test.

**What would decide it.** A comparison between releases that went through the count of unique records only and releases that went through both, counting the flaws found later. I did not find such a study.
:::

::: debate Should clues from someone close count?
Raul said no. In 2026 researchers left them out for ethical reasons, and also because they would not serve a mass attack [@dentremont2026, p. 24]. On the other side, whoever stalks a person almost always knows them, and the law speaks of reasonable effort without saying whose. This lesson's position: count both, on separate lines, and let whoever decides see the difference.
:::

## Open problems, and how to investigate each
::: aberto What is a test worth over time?
The risk changes when other data comes out. **Question:** how many months does a result last? **Method:** repeat the same protocol on the same release every six months, with new attackers and the sources of the day. **Threat:** the attackers improve too, and separating that from the new data calls for a group with frozen sources.
:::

::: aberto Can a machine play the attacker?
In the 2026 test the more automated flow reached more people and made more mistakes: 0.122% reach with 4.3% precision, against 0.045% and 9.2% with human review [@dentremont2026, p. 35]. **Question:** when does automation start to represent the curious neighbour, and not the specialist? **Caution:** tools that look for people at scale are themselves processing personal data.
:::

::: aberto How do you test without knowing the rare ones?
Those most at risk are those the team knows least. **Question:** does inviting people from those groups to attack improve the test, or does it shift onto them the burden of proving their own risk? **Method:** design it with an association, pay for the work and let it decide what is published.
:::

## What would make this lesson change its advice
- **The authority publishing standards on anonymisation.** The yardstick in words would give way to its text. Check the agenda.
- **A study showing that the count of unique records predicts well** what people find. The test with people could be kept for serious cases.
- **The final version of the European guidelines**, which were out for consultation in 2026, changing the criteria.
- **The end of releases with one row per person.** If every city came to answer questions with measured noise, the test would change its object: the target would be the budget, a subject of [aula:protecao].

How a real case is classified is a matter for the data protection officer and the legal team. What this lesson hands you is the page that conversation usually lacks.

## Take this with you
- Write down who tries, what they know, how much time and what counts. Then attack.
- Begin by looking for yourself.
- Three numbers: how many found, how many times wrong, how many hours taken.
- Compare with the guess, and look at those who are different separately.
- Sign what was tried, and not an adjective.
