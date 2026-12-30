# ideia
## The name speaks of corruption, and the danger is a sum of small concessions
Eric Evans named the pattern in his book on domain-driven design, in the early 2000s, and the summary he published later describes the danger precisely. A large interface with an outside system can end up crushing the intention of the consumer's model. That model is changed, one patch at a time, until it looks like the other [@evans2015, p. 34]. Nobody decides to copy the old system. Someone compares with a `03` on a screen because it is Friday. Someone adds a field with the foreign name to make a check quicker. Each step is reasonable.

::: definicao Anti-corruption layer
A layer that isolates a consuming system and gives it what another system offers **in the terms of the consumer's own model**. It talks to the other through the interface that already exists, with little or no change to it, and translates in one or both directions [@evans2015, p. 34].
:::

Three details of that definition tend to get lost. The layer belongs to the **consumer**: whoever is downstream builds it, pays for it and maintains it. It brings **functionality**, and not only data: booking and cancelling go through it too. And it is an answer to a situation between teams. Evans recommends it when there is not enough control or communication for a better agreement. Which agreements those are, and how to choose among them, is in [aula:mapa]. Here we take the choice as made, and the question becomes how to build the layer, how to know whether it works and how to take it out.

"Corruption", in this name, is a technical term for the mixing of models. It is no judgement on the old system or on the people who made it. That is worth saying aloud at the first meeting, because the people who know what `03` means are in the room.

## The idea of an interpreter in the middle is older
In 1992, Gio Wiederhold proposed modules between databases and applications, the **mediators**, with the task of reconciling differences of representation and structure [@wiederhold1992]. The difference from Evans's layer lies in who is served. The mediator was born for many consumers. The anti-corruption layer protects one model, that of whoever wrote it.

That difference explains a piece of advice that looks contradictory. When many need the same translation, Evans himself recommends another pattern: that the supplier open a common protocol, instead of each consumer writing its own translator [@evans2015, p. 35]. If the translation comes to serve the whole company, it changes its name and its owner. The risks of that change are the subject of [aula:canonico].

## Meaning is lost in three ways, and format is only one of them
The row that arrives from Vila Serena has a date without hyphens, a shortened name and a code. The three look like the same problem. Aykut Firat, in a doctoral thesis at MIT, studied financial databases and separated differences of meaning into three types [@firat2003, p. 37-41]. They call for quite distinct work:

| Type of difference | What changes | In finance, in the study | In the appointments system |
|---|---|---|---|
| **Of context** | The same idea, written another way | Sales in local currency or in dollars | `20270105` or `2027-01-05` |
| **Of definition** | The idea is another, under the same name | Profit with or without depreciation | Does "appointment" include follow-ups? |
| **Of time** | The definition changed over time | Exxon's revenue before and after 1996 | The `03` of 2009 and that of 2027 |

The fourth column is this lesson's own. The size of the problem is a surprise. Firat compared two commercial databases that described the same companies. The number of employees differed in 40% of cases, and five-year growth in earnings per share, in 92%. The suppliers put the differences down to definitions and ways of presenting, and not to typing errors [@firat2003, p. 36].

The first row of the table is solved with a function. The second needs a conversation between people. The third needs the conversation and a date. Teams that budget for the layer by looking only at the format discover the other two in production.

```svg alt="Three rooms stacked inside a frame called the layer: façade, translator and adapter. The new system talks only to the façade, and only the adapter talks to the old system" legenda="Follow the request from top to bottom. The new system does not know the translator, and the translator does not know where the old system lives."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="8" y="40" width="84" height="150" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="108" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">new</text><text x="50" y="128" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">system</text><rect x="112" y="28" width="176" height="222" rx="12" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="20" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">the layer</text><rect x="124" y="44" width="152" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="67" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">façade</text><text x="200" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">speaks our language</text><rect x="124" y="112" width="152" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="135" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">translator</text><text x="200" y="155" font-size="15" text-anchor="middle" fill="#e6edf3">links both models</text><rect x="124" y="180" width="152" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="203" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">adapter</text><text x="200" y="223" font-size="15" text-anchor="middle" fill="#e6edf3">knows the way there</text><rect x="308" y="40" width="84" height="150" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="108" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">old</text><text x="350" y="128" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">system</text><path d="M94 71L113.0 71.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M122 71L113.0 65.5L113.0 76.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M94 71L122 71"/></circle><path d="M200 98L200.0 102.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M200 111L205.5 102.0L194.5 102.0z" fill="#facc15"/><path d="M200 166L200.0 170.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M200 179L205.5 170.0L194.5 170.0z" fill="#facc15"/><path d="M278 207H298V170H300" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M308 170l-9 -6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M278 207H298V170H306"/></circle><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">the new system sees only the first room</text></svg>
```

## A layer has three pieces, and mixing them recreates the problem
Façades, translators and adapters are the pieces that Ian Cartwright, Rob Horn and James Lewis mention when they describe layers of this kind [@cartwright2022b]. Evans adds a precaution: the translator should stay as loosely tied as possible to the rest of the layer [@evans2013, p. 5]. This lesson uses these roles:

- The **façade** speaks the home language. It offers `upcoming_appointments(patient)`, and never `read_table("TB_CONS")`.
- The **translator** converts one model into the other. It is a pure function: an old row goes in, an appointment comes out, or an error.
- The **adapter** knows how to reach the other system: address, protocol, password, overnight file.

The code in the first pass has only the translator. It fits in thirteen lines and remains the centre. The other two appear when the source stops being a dictionary in memory and becomes a call that can fail.

The separation is useful at once. The translator is tested with a list of rows, without a network. The adapter is tested against the old system, a few times. The façade is tested with the questions asked at reception. When an appointment appears wrong, the first question ("did it arrive wrong, was it translated wrong or was it requested wrong?") has three places to look.

## Neighbours that get mixed up
| Idea | What it solves | What it does not solve | Lesson |
|---|---|---|---|
| Adapter, in ports and adapters | Fitting a technology into a port | Two different business models | [aula:hexagonal] |
| Message translator | Converting one format into another | Who owns the meaning | [aula:tradutor] |
| Ambassador | Time limits, retries, encryption | Names and codes | [aula:ambassador] |
| Migration façade | Deciding which system gets the request | What the request means | [aula:fachada] |
| Canonical model | A common language for many | Protecting the model of one | [aula:canonico] |

One question separates the anti-corruption layer from the others: **if I delete this piece, which outside idea enters my code?** If the answer is "none, I only lose the transport", it is an adapter or an ambassador. If the answer is a list of the other's codes, names and rules, this is it.

# imagine
## The card on the cover is right about the place and hides the work of making it
**Where it is right.** The conversion is in a single place. The kitchen never reads "saucer". And when "a handful" appears, the baker stops and asks.

**Where it misleads.** A cup of flour and a cup of honey have different weights. The card in the analogy says "cup, 120 grams", and that holds for one ingredient only. Translating a code without looking at the rest of the row is the same mistake, and it passes the tests for as long as there is only flour.

**What it hides.** The grandmother is alive and answers the phone. In many old systems, the only person who knew what "a handful" was has retired. The expensive part of the card was never writing it. It was finding out what to put on it. And the story does not say who tells the granddaughter when the grandmother buys larger cups.

# preveja
## "We have the list of codes": it is usually shorter than the database
The table in the lesson has three codes. The old system's documentation may list eight. Whoever opens the database finds eleven. Three predictions often fail at this point, and the team's experience does not protect against them:

- **"The documentation is complete."** It describes what was agreed at the start. Codes created in an emergency, for a one-off campaign or an agreement that lasted six months, stay in the data and off the paper.
- **"A code that has not appeared for years does not matter."** It comes back on the day someone reprocesses the history, and then it arrives by the thousand.
- **"If the translation ran for every row, it is right."** Running without errors proves that every code had an entry in the table. It does not prove that the entry was the true one. The defect of the default value, in the section "Break it on purpose", runs without any error.

The first prediction can be measured before you start, and the section "Watch it run" shows how.

## "Translating back means inverting the dictionary"
The challenge in the first pass inverts the table and works, because it has three codes and three words. Outside the example, that is the exception. One large case has been measured: the change of disease classification used in the United States, from ICD-9 to ICD-10. The two official conversion tables, one for each direction, are not the inverse of each other. The 14,000 or so old codes point to about 18,000 of the 68,000 new ones. On the way back, almost all of the 68,000 point to some old one [@boyd2013, Methods]. Whoever inverts the outward table leaves out close to 50,000 codes.

There and back are **two** translations, with two reviews. The conditions under which one undoes the other are in [aula:tradutor].

## "The layer will protect the model"
It protects against what goes through it. The prediction that fails is that **everything** will. An urgent report reads the old table directly. A new service asks for "only that field", raw. A colleague copies the translator into another repository. Six months later, the layer is spotless and the `03` is in seven places. Protection has to be checked by a machine, and there is a program for that too, further down.

# rodar
## How many codes have not appeared yet? You can estimate it from those that appeared once
You have a sample of rows from the old system and you wrote down every code you saw. The question that matters for Monday is another: **what is the probability that the next row brings a code I have never seen?** It seems impossible to answer about what has not been seen. Alan Turing and I. J. Good found a way during the Second World War, and Good published it in 1953 [@good1953]. Count the codes seen **exactly once** and divide by the size of the sample.

The intuition: a code seen a single time was almost not seen. If there are many of those, there are many others that narrowly escaped.

::: teorema The estimator exaggerates, and only a little
In a sample of $n$ rows drawn independently, let $N_1$ be the number of codes seen once and $M_0$ the total probability of the codes not seen. Then
$$ 0 \;\le\; E\!\left[\frac{N_1}{n}\right] - E[M_0] \;\le\; \frac{1}{n} . $$
:::

::: demonstracao
Let $p_s$ be the probability of code $s$. It appears exactly once with probability $n\,p_s (1-p_s)^{n-1}$. Adding up and dividing by $n$, $E[N_1/n] = \sum_s p_s (1-p_s)^{n-1}$. It does not appear with probability $(1-p_s)^n$, and so $E[M_0] = \sum_s p_s (1-p_s)^n$. The difference is
$$ \sum_s p_s (1-p_s)^{n-1}\,[1 - (1-p_s)] = \sum_s p_s \cdot p_s (1-p_s)^{n-1} . $$
Every term is greater than or equal to zero. And $n\,p_s(1-p_s)^{n-1}$ is a probability, so it is at most 1, which gives $p_s(1-p_s)^{n-1} \le 1/n$. The sum is at most $\frac{1}{n}\sum_s p_s = 1/n$.
:::

The program invents a system with 60 codes, some common and many rare, and compares the estimate with the truth, which nobody knows in the real world.

```python rodar
from collections import Counter
from random import Random

codes = [f"{i:02}" for i in range(1, 61)]
weights = [1 / i**2 for i in range(1, 61)]
total = sum(weights)
chance = {c: w / total for c, w in zip(codes, weights)}


def sample(n, seed):
    rows = Random(seed).choices(codes, weights, k=n)
    times = Counter(rows)
    singles = sum(1 for v in times.values() if v == 1)
    missing = sum(chance[c] for c in codes if c not in times)
    return len(times), singles, singles / n, missing


print("  rows      codes seen     seen once  estimate        true")
for n in (100, 500, 2000, 10000):
    seen, singles, estimate, missing = sample(n, 7)
    print(f"{n:6} {seen:15} {singles:13} {estimate:9.2%} {missing:11.2%}")

n = 500
estimate = sum(p * (1 - p) ** (n - 1) for p in chance.values())
missing = sum(p * (1 - p) ** n for p in chance.values())
print(f"expected value at {n}: {estimate:.3%} and {missing:.3%}")
```

Read the third row. After 2,000 appointments examined, 38 of the 60 codes have been seen. Twenty-two are missing, more than a third, and they account for less than 1% of the rows. Both sentences are true and they lead to different decisions. "We know 99% of the traffic" is calming. "A health centre with 400 appointments a day will see about three unknown ones a day" sets up a review team.

The last line checks the theorem: the difference between the two expected values is smaller than $1/500$, or 0.2%.

::: limite The sample has to be truly drawn at random
The theorem assumes independent rows. The first 2,000 rows of the file come from one health centre and one month, and they will not do. Prafulla Chandra and colleagues show that, in sequences with dependence, the quality of the estimator depends on how the sequence mixes, and that it worked well on real texts [@chandra2023, p. 1]. Draw rows from every year and every health centre. Repeat the sum for each centre: a local agreement may have codes that the total hides. And even with a well-made sample, the value has an error. Maciej Skorski determines the worst possible error for each size of sample and of alphabet [@skorski2021, p. 1].
:::

## Stop, or carry on with a guess: the sum has a turning point
The layer in the lesson stops at the unknown. Stopping has a cost too: someone has to look. When does it pay to carry on with a guess?

Call $q$ the probability that the guess is wrong, $E$ the cost of an error that reaches the person and $R$ the cost of a review. Carrying on costs $q E$ on average. Stopping costs $R$. So **stop when $q > R/E$**.

With invented numbers: a person who loses the day and the fare for an appointment that does not exist costs, adding what the centre and she lose, 180 pounds. A five-minute review costs 6. The limit is $6/180 \approx 3.3\%$. A guess that is right 95% of the time, and that would look excellent in a presentation, is above the limit. The layer must stop.

The same sum gives another answer for another field. If what is missing is the preferred colour of the label, $E$ is close to zero, and stopping the row would be absurd. The decision is made **per field**, and the layer's document should have a column saying what each one does when it does not know.

| Field | If the code is unknown | Why |
|---|---|---|
| Appointment status | Stops and goes to review | Someone may cross town for nothing |
| Health unit | Stops | Wrong address |
| Channel used to book | Carries on with "not given" | It only goes into a report |
| Free-text note | Carries on with the original text, marked | The reader is a person |

Notice that "not given" is different from "telephone". The first tells the truth. The second is a guess dressed as data, and it is what the `get` with a default does.

::: limite Whoever pays for the error is not always in the sum
The total of 180 pounds includes the person's loss. In many organisations, her cost appears in no spreadsheet, and $E$ becomes only the internal cost. The sum then recommends carrying on with the guess. The arithmetic is right and the decision is wrong, because one side was left out. Write down who was included in $E$.
:::

## Replacing the old system without the new one noticing has an exact condition
The first pass states that the last line of the code would stay the same if the old system were replaced. That can be written as a condition and tested.

::: teorema Invisible replacement
Let $A$ be the current system with its translator $t_A$, and $B$ the substitute with translator $t_B$. If the new system knows the outside world only through the layer, and if for every request $x$ it holds that $t_A(A(x)) = t_B(B(x))$, then the new system behaves in the same way with $A$ and with $B$.
:::

::: demonstracao
By induction on the number of requests the new system makes to the layer. Before the first one, the two cases are identical. Suppose that up to request $k$ everything the new system received was equal in both. As it depends only on what it received, request $k+1$ is the same $x$ in both cases. The answers, $t_A(A(x))$ and $t_B(B(x))$, are equal by hypothesis. So the new system is in the same state after it.
:::

The proof is short, and its use lies in the hypotheses, because each one becomes a test. "Knows only through the layer" is the leak check in the next section. "For every request" is a comparison: run the two side by side with real requests and compare **the translated outputs**, and not the raw ones, which will always differ. That is the shadow traffic of [aula:sombra].

And "answer" includes more than the data. If $B$ takes three times longer, or returns an error where $A$ returned an empty list, the equality does not hold, and the new system notices.

# linhas
## Line 2: the table of codes needs a date
The table links `03` to `rebook`. Suppose a long-serving member of staff says: "until the middle of 2014, `03` meant missed; then they reused it". That is the difference of time in Firat's thesis, and it is common in systems that could not create new codes. The table in the lesson would translate a missed appointment of 2009 as a request to rebook, and someone would phone eighteen years later.

The fix is to give each row of the table a period of validity and to demand **exactly one** translation for each code on each day.

```python rodar
STATUSES = [
    ("03", "1996-01-01", "2014-06-30", "missed"),
    ("03", "2014-07-01", "9999-12-31", "rebook"),
    ("09", "1996-01-01", "9999-12-31", "cancelled"),
]


def translate(code, day):
    matches = [name for c, start, end, name in STATUSES if c == code and start <= day <= end]
    if len(matches) != 1:
        raise ValueError(f"{code} on {day}: {len(matches)} translations")
    return matches[0]


appointments = [
    ("03", "2009-03-10"),
    ("03", "2027-01-05"),
    ("09", "1990-05-02"),
]
for code, day in appointments:
    try:
        print(code, day, "->", translate(code, day))
    except ValueError as error:
        print("review:", error)
```

The demand for "exactly one" catches two defects with the same line of code. Zero translations show a hole in the periods. Two show periods that overlap, because someone closed one and opened the other on the same day.

There is a subtlety: which date to use? That of the appointment, that of the record or today's? The code was written by someone who knew the rules of the day on which they **wrote** it. An appointment for August 2014 booked in May carries the meaning of May, if nobody touched it afterwards. When the old system keeps the date of the last change, use that. When it does not, write in the table that the choice was an approximation, and how many rows lie near the change.

How does the team find out that `03` changed in 2014? Seldom from a document. Sources of meaning have different weights, and the order below, this lesson's own, runs from the strongest to the weakest:

1. **The program that writes the code.** It shows in which situation the `03` is born. It is the most direct proof, when someone can read it.
2. **The screen that shows it.** The text beside the field is what people believed for years.
3. **The counts per month.** A plain chart of how many `03` per month gives the change away: the number jumps in July 2014 and never comes back.
4. **Those who use it.** Ask for cases, and not for definitions: "tell me about the last time you chose that one".
5. **The manual.** It says what was intended.

When two sources agree, write "confirmed". When there is only one, write which. The third deserves attention because it is cheap, depends on nobody and finds changes that people have forgotten.

## Line 6: stopping the row is not stopping the system
The lesson's `raise` interrupts everything. With one appointment, that will do. With four thousand a day, the first unknown would bring down the other 3,999. The fix in the first pass already separates the bad row from the good ones. What turns that separation into an operation is four fields in the review queue: the original row untouched, the reason, the time it arrived and who should look.

```svg alt="A row arrives and meets the question known code. If yes, it is translated. If no, it goes to review. Two paths leave the review: the table learns and the row is translated, or, with no answer in time, the screen shows being checked" legenda="No arrow goes straight from unknown to translated. The path runs through a person or through an honest notice."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="110" y="10" width="180" height="40" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="36" font-size="15" text-anchor="middle" fill="#e6edf3">row from the old one</text><path d="M200 52L200.0 67.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M200 76L205.5 67.0L194.5 67.0z" fill="#a9b7c6"/><rect x="110" y="78" width="180" height="40" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="104" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">known code?</text><path d="M140 120L83.6 155.2" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M76 160L86.5 159.9L80.7 150.6z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 120L76 160"/></circle><text x="62" y="142" font-size="15" text-anchor="middle" fill="#34d399">yes</text><path d="M200 120L200.0 151.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M200 160L205.5 151.0L194.5 151.0z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 120L200 160"/></circle><text x="224" y="146" font-size="15" text-anchor="start" fill="#fb8b8b">no</text><rect x="8" y="162" width="124" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="70" y="186" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">translated</text><text x="70" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">goes on</text><rect x="138" y="162" width="124" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">under review</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">a person looks</text><rect x="268" y="162" width="124" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="330" y="186" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">being checked</text><text x="330" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">the screen tells</text><path d="M200 220V246H68" stroke="#34d399" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M68 220l-6 11h12z" fill="#34d399"/><path d="M68 246V230" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3.2s" repeatCount="indefinite" path="M200 220V246H68V228"/></circle><path d="M212 220V246H330V230" stroke="#6aaeff" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M330 220l-6 11h12z" fill="#6aaeff"/><text x="118" y="268" font-size="15" text-anchor="middle" fill="#34d399">the table learns</text><text x="296" y="268" font-size="15" text-anchor="middle" fill="#6aaeff">no answer in time</text></svg>
```

The queue has a capacity, and it is worth working it out beforehand. If 1% of four thousand rows a day falls into review, that is 40. At five minutes each, it is 3 hours and 20 minutes of work a day. Does that person exist? If not, the queue only grows, and within a month someone empties it by "approving everything", which is the default value coming back under another name.

Two habits keep the queue small. The first: **to review is to teach the table**. Each decision becomes a new row in the translation, with a date and an author, and that code does not come back. The second: group by code, and not by appointment. Forty rows with the same `12` are one question, and not forty.

And when the answer does not come before the appointment? The layer still has an honest way out, which is to give the new system a status of its own, `being checked`, foreseen in the new model. It tells reception: "the old system reported something we do not understand; confirm by phone". It is a state of the domain, with a name a person understands, and not a foreign code in disguise.

## Line 9: what comes back is the model of whoever asks, and not a renamed copy
The function returns three fields. The old record may have forty. The temptation is to translate them all, "to have it ready". Each translated field is a field to maintain, to test and to explain, and fields nobody uses are the slowest to reveal a mistake.

The practical rule: the façade is born from the questions of the new system, and not from the columns of the table. Sam Peng and Ying Hu reached it by another road, at a currency exchange company that linked a new system to an old one, written in FoxPro. In the first version, the new system's code built data sets in the format the exporter asked for. The conversion spread through the business objects, and a bank deposit came to hold a file of the other system inside it [@peng2007, p. 3]. In the rebuilt version, the layer accepted the order itself, as the new system knew it: instead of "export this data set", the call became "an order was booked" [@peng2007, p. 6].

Their work has a second finding, more surprising. The old system had no written model. There was a flat table, in which one order was spread over several records with nothing to link them. Translating field by field led to more than 3,000 lines in a single exporter [@peng2007, p. 4]. The turn came when the team wrote, **inside the layer**, a small model of the old system, with names for what it did without saying. The translation then linked two models, and writing the records became a mechanical step [@peng2007, p. 6-7].

::: exemplo The same move in the appointments system
In Vila Serena, a rebooked appointment appears in the old database as two rows: one with `03` and another, new, with `01`, for the same person and the same specialty. Translating row by row shows reception an appointment to rebook that has already been rebooked. The layer needs an idea the old system never named, "rebooking", formed by the pair. First join the rows into an object of the old world. Then translate.
:::

Joining rows changes the nature of the piece. Khononov separates **stateless** translation, done as each request passes, from **stateful** translation, which keeps what arrived in parts until it can be put together and, for that reason, does not fit in an API gateway [@khononov2021, p. 138-142]. The translator in your first pass is of the first kind. Recognising a rebooking is of the second, and it brings three questions, which are the lesson's: how long to wait for the second row, what to show while it has not come, and what to do if the first arrives again. The pure function still exists and now receives the **pair**. What keeps the lone row is another piece, beside it.

## When many codes cross, translation asks for context
In the lesson's table, each code has a word, and each word, a code. Andrew Boyd and colleagues measured how far real life strays from that. They treated the two official conversion tables between ICD-9 and ICD-10 as a network, and sorted the shapes that appeared into five families: one to one; a code that splits; several that merge; those without a match; and the **convoluted**, in which codes on both sides link crosswise with no sure way back [@boyd2013, abstract].

The convoluted ones were 36% of the diagnoses. The mean hides what matters: 5% in haematology and 60% in obstetrics and in injuries. In 24,000 emergency visits in the state of Illinois, 27% of the costs were in convoluted diagnoses [@boyd2013, abstract]. The paper's title speaks of a **discriminatory** cost: the same change weighs much more on some specialties than on others.

Three consequences for a layer:

1. **Measure the tangle before you promise a date.** Draw the codes in two columns and link them. Count the families. The one-to-one family is solved in an afternoon. The crossed one takes up the project.
2. **Measure by area.** "The translation is 90% ready" may mean ready for one clinic and useless for another.
3. **In the crossed ones, the code by itself does not decide.** The rule needs another field of the row, such as the specialty or the date, or a person. A two-column table cannot represent that. Give the translator the **whole row**, as the lesson's function does, and not only the code.

## The patient number is also a word to translate
Line 9 copies `000417` as text and moves on. It is the right choice for the format and leaves a question open: who is 000417? The old system may hold the same person twice, with and without a married name. The new one may identify people by another number. The layer then needs a table of correspondence, and that table errs in two ways: it joins two people or splits one.

Brazil has one of the largest published exercises of this kind. Daniela Almeida and colleagues, of Fiocruz Bahia, linked 27.7 million births to a register of 114 million people, using the mother's name, her age or date of birth, and the municipality. They found a match for 59.4% of the children. The share went from 39.3% in 2001 to 82.1% in 2014, and improved greatly once the mother's date of birth began to be recorded, in 2011 [@almeida2020, Results]. One more field at the source was worth more than cleverness in the linking.

The result that matters most to whoever designs the layer is another. The unmatched records had more missing data and came more from people in worse living conditions [@almeida2020, Discussion]. **Error at the border does not fall at random.** In a health centre, those left out are the ones who changed address, who have no document, whose name was written in three ways.

::: limite What this study does not say about your layer
It links mothers and children in administrative databases, for research, and not every birth should have a match, because the register gathers families that applied for social assistance. The percentages do not transfer. What does transfer is the question: "who are the ones that did not match?".
:::

## Ask on demand or keep a copy: two kinds of layer
So far the new system asks and the layer fetches. Evans describes this form as a cord: the new context has no database of its own and gets everything from the old one, at the moment of use [@evans2013, p. 6-9]. The other form is the **synchronising layer**. The new system has its own data, and the layer updates them from outside, with an agreed limit for how fresh the information must be. His example is humble: the overnight job that so many companies already have [@evans2013, p. 10-11].

```svg alt="Two arrangements. In the first, the request goes from bookings to the old system through the layer and comes back. In the second, the layer copies from the old system into the bookings database overnight" legenda="Compare the direction of the arrows. At the top, bookings depend on the old system at every question. At the bottom, once a night."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">asks on demand</text><rect x="12" y="38" width="96" height="46" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="67" font-size="15" text-anchor="middle" fill="#e6edf3">bookings</text><rect x="152" y="38" width="96" height="46" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="67" font-size="15" text-anchor="middle" fill="#facc15">layer</text><rect x="292" y="38" width="96" height="46" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="340" y="67" font-size="15" text-anchor="middle" fill="#e6edf3">old</text><path d="M110 54L141.0 54.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M150 54L141.0 48.5L141.0 59.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M110 54L150 54"/></circle><path d="M250 54L281.0 54.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M290 54L281.0 48.5L281.0 59.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M250 54L290 54"/></circle><path d="M290 72L259.0 72.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M250 72L259.0 77.5L259.0 66.5z" fill="#34d399"/><path d="M150 72L119.0 72.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M110 72L119.0 77.5L119.0 66.5z" fill="#34d399"/><text x="200" y="106" font-size="15" text-anchor="middle" fill="#a9b7c6">old one down: bookings stop</text><text x="14" y="142" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">keeps a copy</text><rect x="12" y="156" width="96" height="46" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">bookings</text><rect x="152" y="156" width="96" height="46" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="185" font-size="15" text-anchor="middle" fill="#facc15">layer</text><rect x="292" y="156" width="96" height="46" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="340" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">old</text><path d="M290 180L259.0 180.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M250 180L259.0 185.5L259.0 174.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M290 180L250 180"/></circle><path d="M150 180L119.0 180.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M110 180L119.0 185.5L119.0 174.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M150 180L110 180"/></circle><ellipse cx="60" cy="222" rx="30" ry="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><path d="M30 222v22c0 11 60 11 60 0v-22" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="104" y="240" font-size="15" text-anchor="start" fill="#a9b7c6">overnight; carries on with old data</text></svg>
```

| | Asks on demand | Keeps a copy |
|---|---|---|
| Old system down | The new one stops | The new one carries on, with old data |
| Freshness | As of now | As of the last load |
| A translation error shows up | In front of the person being served | Overnight, in a report |
| Both sides write | There is no conflict | It needs a rule |
| Cost of starting | Lower | Higher |

The third row usually decides. Translating overnight gives time to review what nobody understood before reception opens. The price is the fourth row: as soon as both sides can change the same appointment, there is a new problem, which belongs to [aula:bidirecional] and [aula:fonteverdade].

A frequent combination, for appointments and registers, is to copy overnight and confirm on demand only what changes the decision: before sending someone away, ask the old system.

## Inside the new system or in a separate service
The lesson placed the layer as a module, because only one system uses the data. The alternative is a service of its own. The choice changes little in the translator's code and a great deal around it.

A module adds no network call, is released together with whoever uses it and has no on-call rota of its own. A service serves several consumers and can grow by itself. AWS's documentation lists what comes along: one more point that can bring down the destination, delay, the risk of becoming a bottleneck and operating work [@awsacl2026].

There is a cost the lists do not mention. A module translates into **one** model, yours. A service that serves three systems has to choose a language to answer in, and it will be that of none of the three. All three need translation again. If that happens, give a name to what you have built: a common model, with the rules of [aula:canonico].

Khononov looks on the service more kindly. He calls a layer that serves several consumers an *interchange context* [@khononov2021, p. 139], and argues that, standing apart, it takes the complexity of integrating away from the consumer and reduces that of the whole system [@khononov2021, p. 230]. The argument holds when the translation is large and the consumers want similar answers. In those pages he does not count the on-call rota or the extra call that AWS lists, and neither of the two brings a measurement.

The order this lesson recommends: start as a module, with the façade well separated. When the second consumer appears, offer it the translator's **library**. Only when a reason of operation appears, such as a different language or a load that must grow apart, turn it into a service. Each step can be reversed, and the last is the hardest to reverse.

## The layer also faces the other way
When the new system cancels an appointment, the old one needs to know, and wants to hear it in its own language. Cartwright, Horn and Lewis call **legacy mimic** the piece that honours an old contract so that old components notice no change. They point out that it often realises an anti-corruption layer, with a difference of destiny: the mimic is temporary and leaves when the old system leaves, while the layer facing an outside partner tends to stay [@cartwright2022b].

AWS's documentation puts the layer on the opposite side from our lesson, inside the **old** system: a function has moved to a new service, and the old code that called it goes through a class that translates the call [@awsacl2026]. Both positions are correct. One question decides: **which code do you not want to change?** The layer leans against that one, on the side of whoever maintains it.

## The other side changes without warning, and the count notices before the error
A new code makes the layer stop, and that is good: the warning is immediate. There are changes that stop nothing. The old system starts writing `01` for provisional appointments too. The date field starts to receive the date of the request. Every code is still known, every row is translated, and the meaning has moved.

Khononov puts a contract that changes often among the reasons for having the layer, because the change stops at the translation [@khononov2021, p. 54]. That holds for a change of **form**. A change of meaning, like the one in this example, goes through the translation without touching anything.

The sign is in the proportion. Keep, per day and per health centre, how many rows of each code went through. If `01` was 70% of the rows for a year and becomes 85% within a week, something changed: demand, the rule or the meaning. The layer does not know which. It knows that it is worth asking.

So as not to wake someone up at every public holiday, compare with the same week in other centres. If all changed together, suspect a new version of the old system. If only one changed, suspect a new way of working there. This count costs one small table, and it is the same one that revealed the change of 2014.

Agree on a human channel as well. Ask the old system's team for a message before each release, with one sentence: "did we create, change or reuse any code?". It works better when the question is short and when the answer "no" is sent too.

## One row at a time is expensive when there are many
The translation itself costs almost nothing. What weighs is the road to the row. A screen that lists 40 appointments and asks the old system for the status of each makes 41 trips: one for the list and one per row. At 50 milliseconds each, that is 2 seconds of waiting, and nobody blames the translator, because it is fast.

The façade solves this when it offers the whole question. `upcoming_appointments(patient)` fetches the 40 rows in one trip and translates them all on the way back. A façade that only offers `appointment(number)` forces its users to write the loop. It is one more reason to design it from the questions of home.

Keeping the table of codes in memory is safe, because it is yours. Keeping answers from the old system is another decision: it speeds things up, and it shows an appointment that someone has only now cancelled. Write the period of validity beside each stored answer, and do not store the one that decides to send someone away.

## The test that matters is written with real rows
Testing the translator with the three rows you invented proves that it translates what you imagined. A useful set has four origins:

1. **One real row for each code**, without people's data: replace name, number and date with fictitious values of the same format.
2. **The strange rows**: date `00000000`, a field with spaces, a letter where there were only digits. The CNPJ, Brazil's company number, gained letters in 2026 and showed what happens to those who treat an identifier as a number; the story is in [aula:decisao].
3. **The turns of an era**: the last day of the old meaning and the first of the new.
4. **Those that have already gone wrong.** Each incident leaves a row in the set.

And one test that looks at no row at all: add up. The old system says there are 212 appointments tomorrow. The new one shows 209. Where are the other three? They should be in the review queue. If they are not, the layer lost people without saying so. **Received equals translated plus under review**, every day, per centre. It is the cheapest check in this lesson, and [aula:reconciliar] takes it further.

# quebre
## A layer nobody checks leaks without a sound
The old model does not come in by the front door. It comes in through a report written in a hurry. As the layer keeps working, nothing fails, and the discovery comes only on the day the old system is switched off.

You can look for it. The foreign names and codes are a finite list, and it is written in the layer itself. The program below reads four make-believe files and points to where those words appear out of place.

```python rodar
import ast

files = {
    "layer/translator.py": 'name = {"03": "rebook"}[row["SIT"]]',
    "bookings/rules.py": 'phone = appointment["status"] == "rebook"',
    "screens/panel.py": 'tint = "red" if row["SIT"] == "03" else "gray"',
    "reports/month.py": 'march = [d for d in days if d[5:7] == "03"]',
}
FOREIGN = {"SIT", "CD_PAC", "DT_CONS", "01", "03", "09"}


def found(code):
    nodes = ast.walk(ast.parse(code))
    texts = {n.value for n in nodes if isinstance(n, ast.Constant)}
    return sorted(texts & FOREIGN)


for name, code in files.items():
    seen = found(code)
    inside = name.startswith("layer/")
    state = "allowed" if inside else "look" if seen else "clean"
    print(f"{name:19} {state:9} {seen}")
```

The panel has a real leak: the screen decides the colour by the `03`. The report is a false alarm: there `03` is the month of March. That is why the state is called `look`, and not `wrong`. Short codes produce many false alarms, names such as `CD_PAC` almost none. Start with the names.

Put this check in the pipeline, with a short list of signed exceptions, and it becomes a layer fitness function, like those of [aula:cincofitness]. It catches what is written in the code. It does not catch the hardest leak, that of an **idea**: the new system that allows only one specialty per appointment because the old one was like that. No foreign word appears, and the foreign model is there. For that one, the only detector is a person at the health centre asking "why can't I book both on the same day?".

## A currency exchange company measured before and after
Accounts with numbers about this pattern are rare. That of Peng and Hu is the fullest we found. Two years after the first version, tasks tied to the integration took up almost 30% of the development effort, and the test team regarded that area as one of the most fragile in the system [@peng2007, p. 2]. They stopped, rebuilt the integration as an anti-corruption layer and recorded it: four to six people, for six weeks. The projects that followed reported less than 10% of the effort in that area [@peng2007, p. 10].

::: exemplo How long the repair took to pay for itself
The work cost between 24 and 36 person-weeks. If the team has $N$ people, the saving is about $0.2N$ person-weeks per week. With ten people, that is 2 a week, and the repair pays for itself in 12 to 18 weeks. The paper does not give $N$, and the sum is this lesson's own. It serves to estimate your own case: first measure **how much of the effort goes to integration today**. Without that number, the discussion is about taste.
:::

Read it with three precautions. Those who measured are those who did it. Evans himself helped the team [@peng2007, p. 5], and the text was written to show that the pattern works. And the layer was not the only change: the team also inverted the dependency, separated stages and wrote tests. The case proves that a bad integration can be repaired. It does not separate the effect of each piece.

## A bank where translation and rules lived in the same piece
Denmark's largest bank described the inside of its currency exchange system before rebuilding it. One of the pieces received requests and translated to and from the mainframe. The same piece authenticated clients, validated operations, registered trades and knew all the external protocols. Part of the registration was also done by another piece, with the logic repeated in both [@dragoni2017, p. 5]. There was translation, and there was no layer: nothing said where the bank ended and the mainframe began.

The people on the team estimated that close to 90% of the business logic was still in the mainframe, in code that almost nobody could read, and that the experts in its technologies were leaving [@dragoni2017, p. 8]. That number changes how you think about the layer. Whoever expects to translate **data** discovers a need to translate **decisions**: the approved limit, the refused operation, the reason for the refusal.

In the new design, the mainframe stayed connected for a while, carrying less weight thanks to local copies, and the plan was to extract its functions little by little [@dragoni2017, p. 13]. The paper was written with someone from the bank itself and does not assess the result years later. The lesson that can be drawn comes before the result: before designing the layer, ask how much of the rule lives on the other side. If it is the larger part, the façade will return ready-made answers, and the new model will have little to decide for a good while. Say so to whoever expects an independent domain in the first quarter.

## What research knows, and what it only repeats
Ozan Özkan, Önder Babur and Mark van den Brand reviewed 36 studies on domain-driven design. The anti-corruption layer appears among the concepts explained, and the overall balance is favourable. But the review records that some of the studies bring no empirical evaluation, and asks for more [@ozkan2025, p. 1 of the arXiv version]. We did not find, in this search, an experiment that compares teams with and without this layer.

There is older data on the **cost** of this kind of code. Victor Basili and Barry Boehm gathered, in 2001, hypotheses about systems assembled from bought products. One of them: each line of the code that glues a product to the system costs, on average, close to three times the effort of an ordinary line. The comparison uses 20 projects on one side and 161 on the other [@basili2001, p. 92]. They present it as a hypothesis, and the heading says so. The direction matches the experience of those who have done it: the translation is short and slow, because the time goes into finding out what things mean. **Do not estimate a layer by its number of lines.**

In machine learning, D. Sculley and colleagues at Google described the same material from the side of risk. Glue code tends to freeze the system in the quirks of a package, and the way out they suggest is to wrap the package behind an interface of your own [@sculley2015, p. 5]. It is the anti-corruption layer arriving through another door, without using the name.

## Sometimes it was not needed
Taylor Lopes, in a dissertation at the University of Brasília, moved part of a personnel selection system of the Brazilian Army to microservices. The text foresees that integrating the new service with the old system may require an anti-corruption layer. In his case, though, the old method was already compatible with the new call for the most part, and only the type of the data had to be converted [@lopes2021, appendix B].

It is a valuable result because it is seldom published. The new service came out of the same domain the old one served, and the two models were almost equal. A complete layer there would translate equals into equals. Microsoft's documentation says the same in one line: the pattern may not serve when there is no important difference of meaning between the systems [@azureacl2026].

The test before building: choose ten real rows and write, by hand, how each one should look in the new model. If in all of them you only swapped name and format, a small function will do. If in any of them you had to ask someone what it meant, there is a layer to build, and the question you asked is the first line of its documentation.

## Translation can become the reason never to change
Until November 2025, banks all over the world lived with two message formats for international payments: the old one, called MT, and the new one, based on the ISO 20022 standard, richer in data. The Swift network offered a service that translated from one to the other along the way. BNY warned its clients that, from 22 November 2025, that translation for the receiver would be charged for on payment instructions, and that the conversion done on sending should be seen as a last resort [@bny2024, p. 2].

Consultants at Thoughtworks called the arrangement a **translation trap**: the institution meets the deadline, marks the task as done and leaves the old core untouched [@zalaki2025]. The source sells modernisation projects, and the argument deserves a discount. The underlying observation, though, holds for any layer. It removes the pain that would make the organisation act. The better it works, the more tempting it is to postpone.

::: debate Does the old system have to go?
Evans, who invented the layer's name, disagrees with those who answer "yes" by reflex. For him, the idea that the final aim is to replace old systems is an endless treadmill. If one of them is stable, is no part of what the company wants to innovate and gives access to what it holds, why not leave it in peace? [@evans2013, p. 17]. Cartwright and colleagues start from the opposite assumption, because they write for people who have already decided to replace. The two positions agree on one point: the layer needs a **written** destination. "Temporary until March" and "permanent, with an owner and a budget" are good answers. "We'll see later" is the trap.
:::

## Scaffolding stays up when nobody is paid to take it down
Cartwright, Horn and Lewis use the image of scaffolding. It costs money to put up, lets the work happen safely and, at the end, another team comes to take it down. They are frank about the uncomfortable part: you will invest in work that will be thrown away [@cartwright2022a]. AWS recommends recording the temporary layer as technical debt and removing it once the last one to depend on it has moved [@awsacl2026].

Does recording work? Everton Maldonado and colleagues studied, in five open-source projects, comments in which the author admits to a temporary solution. On average, 74.4% were removed, with a wide difference between projects: from 40.5% to 90.6% [@maldonado2017, p. 4]. And almost never in an effort dedicated to cleaning: removal came along with a fix or a new function [@maldonado2017, p. 2]. An anti-corruption layer is much larger than a comment, and the transfer is this lesson's own. It suggests two things. Writing it down helps, without guaranteeing. And the removal has to ride on work that is going to happen anyway.

The opposite happens too: the layer dies before its time. Evans describes the most common end of a protected model. Discipline slackens, holes appear in the layer, someone goes round it, and the isolation ends without anyone having decided so [@evans2013, p. 8].

Three plain mechanisms hold both sides:

- **A counter of calls per façade function.** A function with no use for 90 days is a candidate to leave.
- **A test with a date.** After the agreed day, the pipeline fails with the message "the layer should have left; renew the decision or remove it". Renewing is allowed. Forgetting is not.
- **The removal inside the switch-off plan**, with hours and a name, on the same page where the old system is switched off.

## The business rule that moves to the border
The layer sees everything that passes, and that attracts rules. "While we are here, do not let in an appointment for someone who missed three." It looks practical. The rule then lives in a place the domain team does not read, holds only for what comes from the old system and vanishes on the day the layer is removed.

Evans shows a subtle case. Two translations give the same number on the screen. One brings the card's limit and balance into the new model, which does the subtraction. The other subtracts inside the translator and hands over the result. The second is coherent and hides a rule at the border. He admits there are grey areas and leaves the principle: the translator should only translate [@evans2013, p. 5].

One question helps in the grey areas: **if the old system vanished tomorrow, would this line still make sense?** "Three missed appointments block" still would, so it belongs to the domain. "`03` before July 2014 means missed" would not, so it belongs to the layer.

## The border is also a place of defence
The two systems may have different levels of trust. Microsoft recommends validating and cleaning the input at this point, and keeping an identifier that lets you follow a row from one side to the other [@azureacl2026]. The notes field of a thirty-year-old system may contain anything, including a passage that the new screen would interpret as a command.

There is a precaution in the opposite direction. The review queue and the error log keep the original row, with name and patient number. That is the copy nobody remembered to protect. Give the queue the same access control as the system of origin, and a date for deletion.

## Who knows what the code means
The translation table is a document about people. Each row has an origin: someone told, someone deduced, someone found it in a manual. Write down which. "Deduced from 40 examples" and "confirmed by the coordinator" do not deserve the same trust.

Karine Venâncio, in a dissertation at FGV about the finance department of the state of Rio de Janeiro, studied the migration of old systems from the side of the organisation, through interviews. She concluded that the microservices model adopted there was an adaptation to the needs of the house, different from the original concept [@venancio2025]. We read the abstract. It reinforces a caution: the border drawn in the code follows agreements between departments, and copying it from a book ignores those agreements.

Renato Teixeira, at UTFPR, interviewed professionals from Latin American organisations about the decision to modernise. According to the abstract, it seldom has a purely technological motive: the organisation, the perception of risk and the experience of those who decide all weigh in [@teixeira2026]. The same goes for the destination of the layer. Whoever maintains the old system may read "remove in September" as the end of their own job. If so, the conversation about what that person will do next comes before the conversation about codes, out of respect and because without it the translation table will be incomplete.

There is also a bad use of the pattern. Calling other people's system "corruption", raising a layer and never talking to the team over there again. The layer was meant for when communication is insufficient. Used as an excuse, it makes sure it stays that way. The person who knows the meaning of `12` answers a kind message in ten minutes. Without her, the deduction takes a week and may come out wrong.

## The slide said "corruption", and the other side read it
Start with the exercise. The story comes after, and it reads differently once you have answered. The chess federation, the people and the numbers are fictional.

::: exercicio Who else reads this slide?
Leandra is going to show the new project at the annual meeting, to clubs, arbiters and staff. The slide has three boxes, from left to right: "LEGACY (1999)", in red; "ANTI-CORRUPTION LAYER", with a shield; "NEW PLATFORM", in green. Underneath: "legacy goes in December". Say who reads each box in a way Leandra didn't intend, and rewrite the four texts.
:::
::: solucao
**Readings.** Those who maintain the 1999 system read that their work is the source of the corruption, that somebody needs protecting from it and that it has an end date. A club may read that there was real corruption in the federation. An arbiter may conclude that the old records don't count.

**One version.** "Current register (48,000 players)", "Translation of the codes", "New entry screen". Underneath: "the current register stays in use; the date of the change will be decided with those who maintain it".

**Marking, from 0 to 5.** Finds the people who maintain the system (1) and someone from outside technology (1). Swaps the layer's name for one that says what it does (1). Takes out of the bottom line what hasn't been discussed yet (2). Writing "beloved legacy", or putting a heart in the red box, earns no point.
:::

The slide was shown as it stood. In the audience, Petrônio and Isaura, who have looked after the register for more than twenty years, learned there of the December date.

Before the meeting, Leandra had asked them eleven questions, and the answer usually came within a day. Afterwards she asked eight, and the wait went to nine days. There were 17 codes to go. "They're sabotaging us", she concluded.

### The shortest explanation, and the missing one
Petrônio had three tournaments to close that month. That explains nearly all of the delay. The rest Isaura told an arbiter, and not Leandra: "we've run 26 championships without losing a record, and now we're a disease with a shield".

The distance between the two sides has been observed before. Ravi Khadka and colleagues interviewed 26 professionals and surveyed another 198. Research tended to treat a legacy system as something obsolete, though vital. The people who worked with them valued them **highly**, and pointed to business and organisational difficulties as well as technical ones [@khadka2014].

Blake Ashforth and Glen Kreiner studied, in theory, occupations that society treats as "dirty work". Instead of feeling smaller, the group tends to strengthen its own culture and give less weight to what outsiders think [@ashforth1999]. Maintaining a register is not one of those occupations, and the comparison is this lesson's. It suggests what to expect from a bad label: less protest and more silence. We read the abstracts of both.

### One sentence was worth more than the deduction
Leandra had already deduced one of the codes on her own. `14`, in the title field, appears for 212 players, almost all with no recent games. She noted "title suspended". With that, 212 people would be shut out of entry to the state championship, which opens in five weeks. Isaura explains it in one sentence, once she is asked: "it's a title won at an outside tournament, valid, waiting for a stamp". The deduction was well made and wrong.

What is missing now has a size. There are 17 codes, at about 40 minutes each, with examples: 11 hours and 20 minutes from two people who already work at their limit. Leandra can go on deducing, depending on nobody, and run the risk of another `14`. She can wait for the end of the season and miss the championship. Or she can ask for those hours from whoever controls their diary, and then something of theirs runs late.

She goes to their desk before she goes to management. She says the slide was a mistake of hers, without explaining that "it's the technical name". She proposes four mornings, with the clubs' report put back two weeks, in writing, so that the delay doesn't show up as Isaura's failure. Petrônio sets a condition: to be in the meeting that decides the register's future. Leandra can't promise that the date will change. She promises the invitation, and says that it is only that.

At the end of the four mornings, twelve codes are marked "confirmed", with the name of whoever confirmed them. Five are still "deduced": not even Isaura knows. She answers everything and is still sparing with words. The apology opened the diary, and didn't give back that day in the audience.

**One step up.** A principal reads every name in the drawing aloud, imagining in the room whoever is at the other end of the arrow. Eulália, who runs the federation, saw the slide the day before and asked only for bigger letters. The line "goes in December" was hers. She had the date and no plan for the two people, and let a projector break the news. The silence that held up the project began in that decision, and not in Petrônio's delay.

## When not to use it
- **The models are already alike.** A conversion function settles the format, and the layer only adds a place to go wrong.
- **The other system will leave within weeks.** The scaffolding costs more than the work.
- **You can change the source.** One more field over there may be worth more than a deduction here, as the births showed.
- **Your model has nothing special about it.** If the area is common and the supplier has a good model, adopting theirs is cheaper. The sum is in [aula:mapa].
- **Repeating costs less than translating.** If the models are so different that the layer would cost more than rebuilding the function at home, rebuild it. Khononov gives this advice with one exception: what is core is not duplicated [@khononov2021, p. 56-57].
- **Many need the same translation.** Ask the supplier for a better interface, or treat the translation as a service with an owner.
- **What bothers you is slowness or outages.** That belongs to the path, and not to the meaning: see [aula:ambassador].

# agora
## Four questions before the first line of code
Set aside a morning, with someone who uses the old system and someone who maintains it.

1. **Which questions does the new system ask?** Write them as sentences: "which of this person's appointments are still to come?". They are the façade.
2. **How should ten real rows look in the new model?** Do it by hand. Note each time you had to ask.
3. **What does each field do when it does not know?** Stops, carries on with "not given" or passes on the original, marked.
4. **When and by whom will the layer be removed, or who maintains it for ever?**

If the second question raises no doubt at all, perhaps you do not need the layer. That is also a good result for a morning.

## In which order to build so as to fail early
The natural order is to start with the adapter, because connecting looks like the difficult part. It postpones the most expensive discovery, that of meaning. This other order, proposed by this lesson, puts the doubts first:

1. **Week 1: a pretend façade.** Write the functions the new system wants and return fixed answers. The screen already works, and reception already complains about what is missing.
2. **Week 2: the translator with real rows.** A hundred rows drawn at random, in a file, with no connection at all. This is where the ownerless codes and the two-row appointments appear.
3. **Week 3: the sum of the unknown** and the first review meeting, with the real cases on the table.
4. **Week 4: the adapter**, read-only, in one health centre. Compare the day's total with that of the old system.
5. **Then: writing back**, one operation at a time. Cancelling comes before booking, because undoing a wrong cancellation is a phone call, and undoing a wrong booking is a wasted journey.

The time spans are illustrative. What matters is the position of the second stage. If the hundred rows reveal that half the meanings are unknown, the whole plan changes, and only two weeks have been spent.

## The page that goes with the layer
One page per layer, in the same repository as the code. This is Vila Serena's, a fictional one:

| Item | Content |
|---|---|
| Protects | The model of the new appointments system |
| From whom | Appointments system of 1996 |
| Façade | `upcoming_appointments`, `cancel`, `status_of` |
| Kind | Overnight copy, with confirmation on demand when cancelling |
| Known codes | 11 for status; estimate of the unknown: 0.4% of rows, measured on 3 November |
| When it does not know | Status and unit: review. Channel: "not given" |
| Who reviews | Reception coordinator, every day at 9; deputy named |
| Daily check | Received = translated + under review, per centre |
| Who knows the old one | Two people, with name and extension |
| Destination | Leaves with the old system, on 30 September; dated test in the pipeline |

The row most often forgotten is the last but one. The one most often postponed is the last.

## Exercises
::: exercicio 1. Does it live in the layer or in the domain?
Decide for each rule: (a) dates `00000000` become "no date"; (b) older people have priority when rebooking; (c) before 2014, `03` means missed; (d) an appointment less than 24 hours away cannot be cancelled online; (e) the name comes in capitals and must appear with initial capitals.
:::

::: solucao
Use the question "if the old system vanished, would this still make sense?". (a) Layer: it is a quirk of the old format. (b) Domain. (c) Layer. (d) Domain, even if the rule was born in the old system; confirm that it still holds before copying it. (e) It depends. If the new system keeps the name as the person writes it, the conversion belongs to the layer, and there is a risk: "DE SOUZA" and "MCGREGOR" cannot be settled with a plain rule. The best course is to ask the person for the right name at the next visit.
:::

::: exercicio 2. How many have I not seen yet?
In a random sample of 5,000 rows, 12 codes appeared a single time. The centre receives 4,000 rows a day. How many rows a day should bring a code never seen? By how much may the estimator exaggerate, on average? And if the sample were the last 5,000 rows written?
:::

::: solucao
The estimate is $12/5000 = 0.24\%$, which gives 9.6 rows a day. By the theorem, the mean exaggeration lies between zero and $1/5000 = 0.02\%$, less than one row a day. With the last 5,000 rows, the hypothesis of a random draw falls: the sample covers little more than a day, perhaps from a period with no special campaign. The estimate may lie far below what will appear when the history is reprocessed. No formula corrects that, only another draw.
:::

::: exercicio 3. Stop or carry on
A guess is right 92% of the time. A review costs 8 pounds. From what cost of error does it pay to stop? The manager says the error costs 60 pounds, counting only internal rework. What do you answer?
:::

::: solucao
Stop when $q E > R$, that is, $E > 8/0.08 = 100$ pounds. With 60, the sum says carry on. The useful answer questions the 60: it leaves out the fare, the day of work and the delay in treatment of whoever misses the appointment. If those parts add up to more than 40 pounds, the decision is reversed. Ask for the document to say who is included in $E$, and decide with the person responsible for the service, and not only with the one responsible for costs.
:::

::: exercicio 4. The sum of the leaks
A team has 14 places with foreign code and fixes 2 a month. With no check in the pipeline, 1.5 new ones appear per month on average. How long until zero? And if the pipeline blocks 80% of the new ones? What does the result say about the order of the tasks?
:::

::: solucao
The balance is $2 - 1.5 = 0.5$ a month, and it takes 28 months. With the barrier, $0.3$ a month get in, the balance is $1.7$, and it takes a little over 8 months. The check fixes nothing and shortens the work more than three times. First close the entrance, then clean. The model assumes a constant pace; in practice, the last leaks are the hardest, because they are leaks of an idea and not of a word.
:::

::: exercicio 5. Prove the limit
Show that, in the estimator's theorem, the difference $E[N_1/n] - E[M_0]$ equals $E[N_1^{*}]/n$, where $N_1^{*}$ adds up, for each code seen once, its probability $p_s$. Use that to explain why the exaggeration is small when the codes seen once are rare.
:::

::: solucao
From the proof, the difference is $\sum_s p_s \cdot p_s (1-p_s)^{n-1}$. As $s$ appears exactly once with probability $n p_s (1-p_s)^{n-1}$, we have $p_s(1-p_s)^{n-1} = \Pr[f_s = 1]/n$. So the difference is $\frac{1}{n} \sum_s p_s \Pr[f_s = 1] = \frac{1}{n} E\!\left[\sum_s p_s \mathbf{1}(f_s = 1)\right]$, which is $E[N_1^{*}]/n$. That sum is the total probability of the codes seen once. If they are rare, it is well below 1, and the exaggeration lies far below $1/n$.
:::

## A qualifying case: the water that may be cut off
::: exercicio 6. Decide and defend
Companhia Águas do Vale, a fictional water company, is replacing its billing system. The old one, from 1994, cannot be changed and leaves in 14 months. The new one decides, among other things, **whose water will be cut off**. The numbers are invented.

- The field `ST` has nine documented values. In 6,000 rows drawn at random, thirteen appeared, and four of them a single time each.
- The value `07` means "connection suspended". A technician states that, since 2015, it covers two cases: at the resident's request and for debt. The field `MOT` tells them apart, but it is empty in 18% of the rows with `07`.
- The director wants the project in production within eight weeks and proposes treating an empty `MOT` as debt, "which is the most common: 85% of those filled in".
- The social department reports that there are families on a protected tariff, whose supply cannot be cut without prior notice. In the old system, that is in a separate spreadsheet.
- Three teams want to use the same data: billing, customer service and a city hall dashboard.

In two pages: design the layer, decide what to do with `07`, with the unknown and with the spreadsheet, say what goes into production in eight weeks and how the layer leaves.
:::

::: solucao
**A defensible answer.** The question that organises everything is: what happens to a family if the translation is wrong?

- **A `07` with an empty `MOT` does not become debt.** Even if the 85% held for the empty ones, one in seven would be treated as a debtor without being one. And there is no reason for it to hold: the field may be empty precisely in different cases, such as those before 2015. The new model gains the status `suspended, reason not confirmed`, which **never** authorises cutting off or automatic charging.
- **Validity in time.** Before 2015, `07` has another meaning, to be confirmed. The chart of `07` per month and the rows around the turn come before the code.
- **The unknown.** The estimate is $4/6000 \approx 0.07\%$. It is little as a proportion. If the company has 200,000 connections, it is some 130 families. The row goes to review, and the connection stays as it is until someone decides.
- **The spreadsheet is a second source, with its own translator**, and the façade answers a single question: `may_cut_off(connection)`. The possible answers include "I do not know", and "I do not know" counts as no. The **rule** of prior notice lives in the domain; the layer reports that the tariff is protected.
- **In eight weeks:** reading for customer service and bills for the clear cases. Automatic cutting off stays disabled, with a human decision, until the review of the empty `07` rows is finished.
- **Three teams.** A module with a façade for billing; the translator's library for customer service. The city hall dashboard receives totals, without families' data.
- **Leaving.** The same date as the switch-off, in the same plan, with a test in the pipeline. The meaning of each code is kept after the removal, because old cases may be challenged.

**Another defensible answer.** Postpone the whole billing module and start with customer service only. It is slower and safer, and it has to explain who pays for the two systems living together for longer.

**Marking criteria.** (1) Refused to treat empty as debt, with an argument and not only intuition: 3 points. (2) Noticed that the proportion among those filled in does not hold for the empty ones: 2. (3) Turned 0.07% into families: 1. (4) Separated the rule of prior notice from the translation: 1. (5) Delivered something useful in eight weeks without the risk of cutting off: 2. (6) Gave the layer and the meanings a destination and a date: 1. Whoever designed a spotless layer and left automatic cutting off switched on does not pass.
:::

## A research project that fits in one term
**Question.** Does an automatic check in the pipeline reduce the number of leaks of the external model over time?

**Method.** Choose open-source projects that integrate an external service and have a recognisable integration folder. Extract the names peculiar to the external service and count, month by month, where they appear outside the folder. Compare projects with and without an automatic dependency rule, and the same projects before and after adopting it.

**Data.** Occurrences per thousand lines, the age of each one and who removed it. A sample read by two people separates leaks from false alarms, with a measure of agreement.

**Threats to validity.** Projects that adopt the rule may already be more careful; counting words does not see the leak of an idea; open projects integrate modern services, and not thirty-year-old systems. Write the conclusion with those three limits on the first page.

# lembrar
## What is firm, what is experience and what is still unknown
**Firm, by argument.** If the consumer sees the world only through the layer, and the translated answers are equal, replacing the system behind it is invisible. The number of codes seen a single time estimates how much is still to be seen, provided the sample is drawn at random.

**Firm, by measurement, in another context.** Official and carefully kept conversions between classifications have convoluted parts, and those are concentrated in some areas. Errors in linking people's records do not fall at random.

**Reported experience.** An integration rebuilt as a layer cut the effort from 30% to less than 10% in one company, according to the team itself. The translator should stay apart from the rest. The layer needs an owner and a destination.

**Still unknown.** Whether teams with this layer deliver better than similar teams without it. How long a temporary layer really lasts.

## The debate: protect the model or learn from the outside one?
The layer starts from the idea that the home model is better for the home. That is not always true. A thirty-year-old system keeps exceptions that someone discovered the hard way. When the new team meets a strange code and translates it as "other", it may be throwing a lesson away.

This lesson's reading: the layer protects against the **shape** of the old system and ought to pass on its **knowledge**. Each difficult code is a question to the domain: does this still happen? If it does, the new model needs a name for it. The review queue, read once a month by the product team, is the best list of forgotten requirements anyone will ever receive.

What would change our mind about the layer: a study that compared, in similar systems, the total cost of adopting the external model and that of translating it, over five years.

## Open problems
::: aberto The effect of the layer, separated from the rest
The review by Özkan and colleagues asks for more empirical evaluation of domain-driven design [@ozkan2025, p. 1 of the arXiv version]. **How to investigate:** follow new integrations in a large company, some with a layer and others without, chosen by date and not by preference. **Data:** effort per outside change, incidents, time until the supplier is switched off. **Threat:** difficult integrations receiving more layers, which would make the layer look guilty.
:::

::: aberto How many meanings we have not seen yet, when the rows are not independent
Chandra and colleagues show that the case with dependence requires conditions on the sequence [@chandra2023, p. 1]. Data from old systems come in blocks: by health centre, by campaign, by agreement. **How to investigate:** compare the estimator with the truth in databases already migrated, in which every code ended up known. **Data:** error of the estimate by kind of draw. **Threat:** migrated databases having been cleaned beforehand.
:::

::: aberto How long the temporary lasts
There are measurements of the removal of temporary solutions noted in comments [@maldonado2017]. We did not find measurements of whole layers. **How to investigate:** date the creation and the removal of integration folders in repositories with a long history. **What would change practice:** knowing whether the date written at the start alters the duration.
:::

## What to take to the next review
1. Find out whether the difference is of context, of definition or of time. Only the first is formatting work.
2. Design the façade from the questions of home, and not from the columns outside.
3. Give every code a validity in time.
4. Estimate what has not appeared yet before promising that the table is ready.
5. Decide, field by field, what to do when you do not know, and say who pays for the error.
6. Check every day that received equals translated plus under review.
7. Look for foreign names with a machine. Look for foreign ideas with a person.
8. Write the layer's destination on the day it is born.
