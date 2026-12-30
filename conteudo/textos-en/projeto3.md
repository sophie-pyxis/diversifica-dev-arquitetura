# ideia
## A rate is a function that sometimes has no answer
In school mathematics, a function returns a result for every input. Division is different: for a denominator of zero, it has nothing to return. A function that answers only for some of the inputs is called a **partial function**.

::: definicao The rate of a campaign
Let $i$ be the number of sign-ups and $v$ the number of visits, whole numbers with $0 \le i \le v$. The rate is
$$ t(i, v) = \frac{i}{v} \quad \text{when } v > 0. $$
When $v = 0$, the rate does not exist. Outside $0 \le i \le v$, it is the question that is wrong, not the answer.
:::

The definition separates three situations, and the project sends each one somewhere different:

| Situation | Example | What the function does | What that tells the caller |
|---|---|---|---|
| there is an answer | 30 in 200 | returns a number | use it |
| there is no answer yet | 0 in 0 | returns `None` | wait, or show "no visits" |
| the question is impossible | 10 in 4 | raises `ValueError` | somebody wrote it down wrongly: go and look |

The second row is a normal state of the world: the noticeboard went up today. The third is a defect in the data. If both became `None`, a typing mistake would pass for a new campaign. If both became a `ValueError`, a newly hung noticeboard would bring down the whole report. The lessons [aula:opcional] and [aula:raise] deal with each tool. What matters here is choosing between them with one question: **can this happen on a good day?**

## The overall rate is an average, as long as the weights are the visits
The first pass showed that averaging the rates gives 10% where the overall rate is 6.8%. You can now say how large the mistake is, and in which direction, before doing the sum.

The overall rate is an average of the rates too. The difference lies in how much each campaign weighs. Since $i_k = v_k\, t_k$, adding up the sign-ups means adding each rate multiplied by its visits:
$$ T = \frac{\sum_k i_k}{\sum_k v_k} = \frac{\sum_k v_k\, t_k}{\sum_k v_k}. $$

This is a **weighted average**: each rate counts for as much as its number of visits. The ordinary average pretends that all the weights are equal.

```svg alt="Two strips. In the average of the rates, poster and radio weigh half each. In the overall rate, the poster weighs 2 out of 11 and the radio 9 out of 11" legenda="Length is weight. In the lower strip, each campaign weighs as many visits as it had: 200 and 900 out of 1,100."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">how much each one weighs</text><text x="20" y="64" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">average of the rates</text><rect x="20" y="74" width="180" height="36" fill="#facc15" fill-opacity=".3" stroke="#facc15" stroke-width="3"/><rect x="200" y="74" width="180" height="36" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="3"/><text x="20" y="148" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">overall rate</text><rect x="20" y="158" width="65" height="36" fill="#facc15" fill-opacity=".3" stroke="#facc15" stroke-width="3"/><rect x="85" y="158" width="295" height="36" fill="#6aaeff" fill-opacity=".3" stroke="#6aaeff" stroke-width="3"/><text x="110" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">poster 1/2</text><text x="290" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">radio 1/2</text><text x="52" y="181" font-size="15" text-anchor="middle" fill="#e6edf3">2/11</text><text x="232" y="181" font-size="15" text-anchor="middle" fill="#e6edf3">radio 9/11</text></svg>
```

::: teorema The exact size of the mistake
For $n$ campaigns with visits, let $\bar{t}$ be the average of the rates, $\bar{v}$ the average of the visits and
$$ c = \frac{1}{n} \sum_k (t_k - \bar{t})(v_k - \bar{v}). $$
Then the overall rate is $T = \bar{t} + c / \bar{v}$.
:::

::: demonstracao
Expand the product inside the sum: $c = \frac{1}{n}\sum_k v_k t_k - \bar{t}\,\bar{v}$, because the other terms cancel. So $\frac{1}{n}\sum_k v_k t_k = c + \bar{t}\,\bar{v}$. Divide both sides by $\bar{v}$, which is positive. The left side becomes $\sum_k v_k t_k / \sum_k v_k$, which is $T$. The right side becomes $c/\bar{v} + \bar{t}$.
:::

The number $c$ is called the **covariance**. It measures whether a high rate goes together with many visits. Three consequences follow from the formula:

- The two averages agree when $c = 0$. The same number of visits in every campaign is one case. The same rate in every campaign is another.
- If the large campaigns have a **low** rate, $c$ is negative, and the average of the rates **overstates**.
- If the large ones have a **high** rate, the average of the rates **hides** part of the result.

The program checks the equality with exact fractions, without rounding. The `assert` in the middle is the theorem.

```python rodar
from fractions import Fraction as F


def compare(campaigns: list[tuple[int, int]]) -> None:
    n = len(campaigns)
    rates = [F(s, v) for s, v in campaigns]
    visits = [F(v) for _, v in campaigns]
    mean = sum(rates) / n
    mean_v = sum(visits) / n
    overall = F(sum([s for s, _ in campaigns])) / sum(visits)
    cov = sum([(t - mean) * (v - mean_v) for t, v in zip(rates, visits)]) / n
    assert overall - mean == cov / mean_v
    print(
        f"average {float(mean):.1%}",
        f"overall {float(overall):.1%}",
        f"gap {float(cov / mean_v):+.1%}",
    )


compare([(30, 200), (45, 900)])
compare([(30, 200), (10, 200)])
compare([(10, 200), (135, 900)])
```

The three lists have the same average of the rates, 10%. The overall rates are 6.8%, 10% and 13.2%. Somebody who receives only the 10% has no way of knowing which of the three worlds they are in.

## Store the pair, not the finished rate
Notice what the last paragraph quietly proved: **there is no function that takes the rates and returns the overall rate**. Cleverness is not what is missing. Information is.

```python rodar
def rate(s: int, v: int) -> float:
    return s / v


january = [(30, 200), (45, 900)]
february = [(30, 200), (10, 200)]
for month in [january, february]:
    rates = [rate(s, v) for s, v in month]
    total_s = sum([s for s, _ in month])
    total_v = sum([v for _, v in month])
    print(rates, "->", f"{rate(total_s, total_v):.1%}")
```

The input is the same list, `[0.15, 0.05]`, and there are two right answers. A function always returns the same result for the same input, so none can get both months right.

The way out is a design decision. Store the pair (sign-ups, visits) and work out the rate when you show it. Pairs can be joined by adding position to position, in any order and in as many steps as you like. Poster with radio and then the noticeboard gives the same as radio with the noticeboard and then the poster. Finished rates cannot be joined. That is the technical reason why `report` takes pairs. It comes back on a much larger scale when each computer adds up one piece of the data.

## This project has people in it
Clear Tide Trust is fictional, and so are the four people. You will be working next to one of them.

| Who | What they do | What they want from this week | What they fear |
|---|---|---|---|
| **Nara** | started programming recently; wrote `overall_rate` | a report that works | looking unfit for the job |
| **Ivone** | volunteer, has looked after the accounts for years | a number she can put her name to | being ignored again |
| **Wallace** | coordinates publicity | one number for the trustees, on Thursday | taking back what he has already announced |
| **Rui** | obtained the slot on the radio | the radio to continue | seeing his work cut by a table |

On Monday, Nara's program showed 10%. Wallace liked it and put "10% of our visitors sign up" in the newsletter. On Tuesday, Ivone wrote in the group chat, in front of everybody:

"That 10% is wrong. 75 out of 1,100 is not 10 anywhere on this planet. Did whoever did this check it?"

Read it again calmly. There are **two** messages in it. The first is a gift: the right sum, with both numbers, ready to become a test. The second, "did whoever did this check it?", is about the person. The two arrive together, and someone who is starting out tends to hear the second one louder.

Everybody there has a reason. Ivone has seen a wrong number end up in the accounts before, and she is the one who signs them. Wallace did not lie: he trusted the program. Rui, who has said nothing yet, has noticed that the radio appears with 5% and that nobody mentioned that it brought in 45 of the 75 people. None of them is the villain of the week.

::: definicao Criticism of the work and criticism of the person
**Criticism of the work** is a statement that you can check without knowing who did it: "this function returns 0.10 for this data, and the right answer is 75/1100". **Criticism of the person** is a statement about whoever did it: "you don't check". The first is answered with a sum. The second, when it needs an answer, calls for another conversation, in another place.
:::

How to write good criticism is the subject of [aula:sbi], and the hard conversation is in [aula:feedbackdificil]. This lesson sits in the other chair: that of the person who **receives** the criticism, and that of the person who finds out, without anybody asking, that they made a mistake.

# imagine
## The penalties get the scale right and hide who chose the sum
The comparison between Dandara and Lia gets two things right: a total and a rate answer different questions, and a few kicks say little. It misleads in three.

- In training, somebody saw every kick. On the charity's page, nobody saw the visits: a program counted them, and it also counts the team that opened the page to test it.
- Both players shot from the same spot. Those who read the poster at the school gate and those who heard the radio on the bus are different audiences.
- No player loses her job if hers is the lowest rate in the table. Rui may lose his slot on the radio.

The third difference is the one that programming lessons miss most. A table of rates looks neutral, and it hands out money, praise and blame. Whoever writes the function chooses who appears at the top. That is no reason to change the result. It is a reason to show the whole pair, 45 in 900, next to the 5%.

# preveja
## People who make a mistake predict a worse fall than the one that comes
Before answering Ivone, Nara sat for twenty minutes with the message open. In her head, everybody had already decided that she was no good. That is a prediction, and predictions of this kind have been measured.

Adam Fetterman and Kai Sassenberg asked 281 scientists to imagine a scene: a published result does not repeat when another group redoes the study. For some, the result was their own. For others, it was a colleague's. On a scale from 1 to 5, where higher is worse, those who imagined themselves in the wrong expected harm of 2.87. Those judging a colleague gave 2.24 [@fetterman2015, table 2]. The gap is the part of shame that exists only on the inside.

The same study compared admitting with insisting. Among those judging a colleague, average harm was 2.09 for the one who admitted and 2.38 for the one who said they still believed in their result [@fetterman2015, table 3].

Two cautions. These are imagined scenes, not careers followed over time. And these are scientists, people trained to say that they value correction. A team may react worse. What the number allows is modest: **your first estimate of the fall is usually inflated**, so decide nothing in the first twenty minutes.

## The confidence that opens the door also closes it
It seems obvious that confident people take criticism better. One study listened to 134 people in 17 focus groups, in eight health training programmes: students, residents and practising professionals. What it found was a paradox. Confidence, experience and fear of looking ignorant turned up **on both sides**: at times they helped the person to listen, at times they shielded the person from listening [@eva2011].

Two remarks sum up the extremes. A person in training said that those who already feel bad tell nobody about a mistake, and so get no help. An experienced doctor said that, with the years, admitting that you do not know weighs less [@eva2011].

The study also noted what let criticism in: believing that the speaker **saw the work** and that they speak **in order to help**. Those who had not seen it were discounted. And many people said they wanted feedback when what they wanted was reassurance [@eva2011]. These are accounts given in groups, with no measure of what each person did afterwards. They help you recognise what happens in you, not predict what will happen.

Try the test on Ivone. Did she see the work? She did: she brought the numbers. Is she speaking to help? The tone leaves a doubt, the sum does not. An honest way to decide is to weigh the part that can be checked.

## Reviewers expect to find defects, and find something else
Another common prediction is that reading other people's code is for hunting mistakes. Alberto Bacchelli and Christian Bird compared the expectation with what happens, in teams at Microsoft. Finding defects was the most cited reason: it came first for 44% of managers [@bacchelli2013, p. 5 of the file]. They then classified 570 real comments. Only 14% dealt with defects. The most frequent category, at 29%, was code improvement: readability, practice, leftovers to remove [@bacchelli2013, p. 7 of the file].

For the person on the receiving end, this changes the reading. A comment on your code is seldom a verdict. Most of the time, somebody is trying to understand, or proposing another way. Ivone's message belongs to the 14%, and that is exactly why it is worth so much.

## A test does not know the right answer: somebody put it there
The last prediction is technical. "If I had written tests, this would not have happened." Perhaps, perhaps not. A test compares what the function returns with an expected value, and a person writes the expected value. If Nara had worked out the expected value with the same wrong idea, the test would pass, green and wrong.

Researchers call this the **oracle problem**: given an input, how do you tell correct behaviour from incorrect behaviour? A survey of the field concludes that, when no automatic method is adequate, the final source is people again, with what they know about expectations and about the subject [@barr2015]. At Clear Tide, the oracle is called Ivone. She knew that 75 out of 1,100 is nowhere near 10% before any program existed.

From this comes a conclusion that joins the two strands of this lesson: **pushing away the person who criticises means deleting an oracle**. Life becomes more pleasant, and no test warns you that you have lost something.

# rodar
## The whole week fits in four lines on the screen
Before the people, the numbers. The program redoes the three versions of the overall rate that Clear Tide saw in three days.

```python rodar
def overall(c: dict[str, tuple[int, int]]) -> float:
    sign_ups = sum([s for s, _ in c.values()])
    visits = sum([v for _, v in c.values()])
    return sign_ups / visits


def without_tests(c: dict[str, tuple[int, int]], tests: dict[str, int]) -> dict:
    return {name: (s, v - tests.get(name, 0)) for name, (s, v) in c.items()}


raw = {"poster": (30, 200), "radio": (45, 900)}
rates = [s / v for s, v in raw.values()]
print(f"Monday:    {sum(rates) / len(rates):.1%}")
print(f"Tuesday:   {overall(raw):.1%}")
clean = without_tests(raw, {"radio": 300})
print(f"Wednesday: {overall(clean):.1%}")
print(f"radio:     {45 / 900:.1%} -> {45 / 600:.1%}")
```

**Monday, 10.0%.** This is the average of the rates. It is wrong, and Wallace published it in the newsletter.

**Tuesday, 6.8%.** Ivone complains at nine. Nara takes twenty minutes to breathe and half an hour to fix it. It is the true overall rate, for the data she had.

**Wednesday, 9.4%.** Nobody has complained about anything. Nara opens the visit log for another matter and sees the same address 300 times, on one Saturday: it was the radio team itself, testing the page before the programme went on air. Those 300 visits never came from the public. Without them, the radio has 45 in 600, 7.5%, and the overall figure becomes 75 in 800.

This second mistake is hers. She knew about the tests and did not take them out. Nobody has noticed. The trustees meet tomorrow.

```svg alt="Three bars: Monday 10.0%, made with the average of the rates; Tuesday 6.8%, after Ivone's warning; Wednesday 9.4%, after Nara's own warning" legenda="The dashed bar is the calculation with the wrong method. It is close to the last one by chance. Between the first two, somebody else gave the warning; between the last two, the person who made the mistake did."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M20 190H380" stroke="#33465a" stroke-width="2"/><rect x="36" y="60" width="68" height="130" rx="6" fill="#fb8b8b" fill-opacity=".25" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="70" y="52.0" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">10.0%</text><text x="70" y="212" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Monday</text><text x="70" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">program</text><text x="70" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">average of rates</text><rect x="166" y="102" width="68" height="88" rx="6" fill="#facc15" fill-opacity=".25" stroke="#facc15" stroke-width="3"/><text x="200" y="93.60000000000001" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">6.8%</text><text x="200" y="212" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Tuesday</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">Ivone speaks</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">adds the totals</text><rect x="296" y="68" width="68" height="122" rx="6" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="3"/><text x="330" y="59.8" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">9.4%</text><text x="330" y="212" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Wednesday</text><text x="330" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">Nara speaks</text><text x="330" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">drops 300 tests</text></svg>
```

Notice the irony: Monday's wrong number, 10%, is closer to 9.4% than Tuesday's "fixed" number. Two mistakes partly cancelled each other out. **Coming close does not prove that the sum is right.** Somebody in a hurry would say "see, I was right". Monday's sum is still wrong, and in the next campaign the mistakes may add up.

## What Nara weighed on Wednesday afternoon
There are at least three ways out, and none is absurd.

| Way out | What it protects | What it costs |
|---|---|---|
| **Tell everybody today**, with the new number | those who will decide tomorrow with the figure; Nara's word next time | she becomes "the one who got it wrong twice in a week"; Wallace changes the number for the second time |
| **Tell Wallace and Ivone in private**, and take the right number to the trustees with a note | Nara's peace of mind; the time of the meeting | Rui does not find out that the radio was put at a disadvantage, and he has a right to know |
| **Fix it in silence** and explain if asked | today | anybody comparing Tuesday with Thursday will think that the number was adjusted to please |

The third is the most tempting because the new number is **better** for everybody. For that very reason it is the most dangerous: a correction that favours the person who makes it, and that nobody announced, looks like manipulation even when it is honest.

Nara chose the first, with one step before it: she rang Wallace and Rui ten minutes before writing to the group. They would be the most affected, and nobody likes to learn from a group message what is changing in their own work. The best way out had a cost too. Wallace was annoyed, and he was entitled to be. Thursday's meeting spent a quarter of an hour on the rate, and the matter of the new room was left for the following month.

There is no guarantee that this path always ends well. What research says about it, and what it does not say, comes in the next part.

## Did the poster really win? How much the rate sways
With 15% against 5%, Rui is right to ask whether it is luck. A rate measured on few visits sways a great deal. A range of plausible values helps you see how much.

::: definicao Wilson interval
For $i$ sign-ups in $v$ visits, $p = i/v$ and $z = 1.96$, the range runs from $C - R$ to $C + R$, with
$$ C = \frac{p + \frac{z^2}{2v}}{1 + \frac{z^2}{v}}, \qquad R = \frac{z}{1 + \frac{z^2}{v}} \sqrt{\frac{p(1-p)}{v} + \frac{z^2}{4v^2}}. $$
It gathers the true rates that the observed result does not contradict, in a test with a 5% error rate. The statistics handbook from NIST, the measurement institute of the United States, records who recommends it and notes an advantage over the better-known calculation: the lower limit is never negative [@nist2026].
:::

```python rodar
from math import comb, sqrt


def band(s: int, v: int, z: float = 1.96) -> tuple:
    p = s / v
    below = 1 + z * z / v
    centre = p + z * z / (2 * v)
    reach = z * sqrt(p * (1 - p) / v + z * z / (4 * v * v))
    return (centre - reach) / below, (centre + reach) / below


cases = {"poster": (30, 200), "radio": (45, 900), "leaflet": (1, 2)}
for name, (s, v) in cases.items():
    a, b = band(s, v)
    print(f"{name:8} {s / v:6.1%}  from {a:.1%} to {b:.1%}")


def chance_of(k: int, n: int, p: float) -> float:
    return comb(n, k) * p**k * (1 - p) ** (n - k)


luck = 1 - chance_of(0, 20, 0.05) - chance_of(1, 20, 0.05)
print(f"20 visits, true rate 5%: {luck:.0%} chance")
print("of showing 10% or more")
```

The ranges for the poster and the radio do not touch: small-sample luck is a poor explanation for a gap of this size. With the radio corrected, 45 in 600, its range runs from 5.7% to 9.9%, and it stays below the poster's. The order holds. What changes is the size of the gap, and that matters to Rui.

The leaflet, with 1 in 2, has a range from 9.5% to 90.5%. That is hardly information at all. And the last line shows the risk of rewarding the small ones: a place with 20 visits and a true rate of 5% shows 10% or more about one time in four, by luck. In a table with many small places, the top tends to be taken by them, and so does the bottom.

The range answers one question only: chance. It assumes that each visit is a new person, deciding without consulting the others. The team's 300 visits broke precisely that, and no formula gave a warning. Nor does it say **why** the poster has a higher rate. For that you would need a planned experiment, as the first pass points out. The traps of comparing mixed groups are in [aula:lermetrica].

# linhas
## Ivone's message, separated into four pieces
When you receive harsh criticism, you do better to read it as you would read an error message: from the end backwards, looking for the data.

| Piece | What it is | Can it be checked? | What to do with it |
|---|---|---|---|
| "75 out of 1,100" | the data she used | yes | compare with yours |
| "is not 10" | the claim | yes | redo the sum by hand |
| "that 10% is wrong" | the conclusion | yes, after the two above | accept it or dispute it with a number |
| "did whoever did this check it?" | a question about the person | only you know | answer in one sentence, without defending yourself |

This is the answer Nara sent, forty minutes later:

"Ivone, you are right. The function averaged the rates, and the right thing is to divide the totals: 75 in 1,100, 6.8%. I checked that the program ran and did not check the sum. I have fixed it and added your example as a test, with your name in the comment. Wallace, the newsletter went out with 10%: the corrected text is below, if you want to use it."

She says who is right before she explains. She answers the awkward question with a fact, "did not check the sum", without an adjective about herself. She shows the fix. And she looks after the person left holding the problem, who is Wallace. Notice too what is missing: "sorry, I'm terrible at this", which obliges the others to console her, and "but nobody told me to add them up", which starts another fight.

## From criticism to test, in four steps
Ivone's criticism has exactly the shape of a test: known input, expected result. Turning it into a test is the best way to say thank you, because from then on the program remembers her for good.

1. **Write it down before you answer.** Copy the data and the claim out of the conversation. The sentence that hurts stays where it is.
2. **Make it fail.** Write the test with the sum done by hand, `75 / 1100`, and run it against the **current** code. It has to fail. If it passes, the criticism is about something else, and you have found that out without arguing with anybody.
3. **Fix it and see it pass.** Change only what is needed.
4. **Show both.** "This test failed yesterday and passes today" closes the matter better than "it's right now, trust me".

Step 2 protects both sides. If Ivone is right, the red test shows it without Nara having to plead guilty. If Ivone is mistaken, the green test shows it without Nara having to say that she did not understand. The machine takes no offence, and the subject is the sum again. It is the cycle of [aula:tdd] used as a conversation.

The expected value has to come from outside the code. Write `75 / 1100` or, better still, the sum that Ivone did on paper. Never copy what the program showed.

## The notice of your own mistake, piece by piece
On Wednesday, nobody had complained. This was Nara's text to the group, after the two calls:

"**The overall rate I gave yesterday, 6.8%, is wrong. The right one is 9.4%.** I counted 300 test visits from the 14th, made by us, as if they came from the public. The radio goes up from 5% to 7.5%. The order does not change: poster, then radio. Yesterday's number went into the draft for the trustees and nowhere else, as far as I know. I have already corrected the calculation, and the report now takes out whatever is on the list of tests. One thing is missing: I do not know whether there were tests on the poster's page too. I will confirm by 6 p.m. If you used the 6.8% anywhere else, please tell me."

| Piece | In the text | If it is missing |
|---|---|---|
| right and wrong, in the first sentence | 6.8% and 9.4% | everybody finishes reading with a different number |
| the cause, in one sentence | I counted the test visits | it looks as though the number changed by itself |
| who is affected | the radio | Rui finds out from the table |
| what does **not** change | the order | people redo decisions for nothing |
| where the wrong number has been | draft for the trustees | it comes back in a month |
| what changed in the process | the list of tests | it will happen again |
| what is still unknown, with a time | the poster's page, 6 p.m. | the third correction becomes a scandal |

The last row is the hardest to write and the one that buys the most trust. People who correct in a hurry tend to promise that "everything is right now". Nara did not know, and said that she did not know. For correcting a number that has already travelled far, with a record and a date, see [aula:corrigirfonte] and [aula:posmortemdado].

## What is known about telling first
Research has three pieces that point the same way. None is about people starting to program, and the bridge is this lesson's own.

**In mock trials**, revealing your own weak point before the other side does even has a name, "stealing thunder". In experiments with mock jurors, early disclosure reduced the damage. It worked even when the person did **not** try to play the fact down, and it seemed to act because jurors changed the meaning they gave to the information [@dolnik2003].

**In science**, one team followed the earlier papers of authors who had a paper withdrawn. When the error was reported by others, the older papers lost on average 6.9% of their citations per year. When the authors themselves gave the warning, no loss appeared that the statistics could see [@lu2013]. The wrong paper fell in both cases. Telling does not save what was wrong. It saves the rest.

**In five experiments with 2,420 people**, scientists who admitted to being wrong were seen as more trustworthy than those who refused or did not comment [@evans2025].

And somebody listened to people who had been through it. Mohammad Hosseini and colleagues interviewed 14 scientists who had asked to correct or withdraw a paper because of an honest mistake. Almost all described bad nights and fear for their careers. All of them reported afterwards that the fear had not come true, and some received praise [@hosseini2017, p. 12 and 13 of the file]. One of them gave a reason for telling that suits Nara's report: it is better to say it yourself than to be found out [@hosseini2017, table 1].

```svg alt="Comparison: when somebody else reported the error, earlier papers lost 6.9% of their citations per year; when the authors reported it, no loss was detected" legenda="The bar goes left when something is lost. Figures from Lu and colleagues, 2013. The drawing shows an association: those who report may differ in other ways from those who do not."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M200 80V122M200 164V204" stroke="#33465a" stroke-width="2"/><text x="200" y="30" font-size="16" text-anchor="middle" fill="#a9b7c6">earlier papers: citations per year</text><text x="20" y="72" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">somebody else reported the error</text><rect x="62" y="84" width="138" height="34" rx="5" fill="#fb8b8b" fill-opacity=".3" stroke="#fb8b8b" stroke-width="3"/><text x="212" y="107" font-size="20" text-anchor="start" fill="#fb8b8b" font-weight="700">−6.9%</text><text x="20" y="154" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">the authors reported it</text><circle cx="200" cy="184" r="9" fill="#34d399"/><text x="218" y="189" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">no loss detected</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">the wrong paper itself fell in both cases</text></svg>
```

## One step up
A **principal** would read the same week and ask about the system: why does a number go from one person's computer to the newsletter without anybody else checking it? Her answer would be a short rule, such as "a public number carries two names: who worked it out and who checked it", and an invitation to Ivone to be the second name, instead of the person who complains afterwards.

A **director** would look at the first reaction in the room. If Nara is punished for Wednesday's message, the organisation learns in one day that the right way is to fix things in silence. She would thank Nara for the notice in public, before discussing the number, and would take on, before the trustees, the part that is hers: having published a figure that nobody had checked.

# quebre
## Two green tests, and the sum is still wrong
The first pass caught the average of the rates with a test that had the answer ready. What about when nobody knows the answer? You can still test **relations**: what must happen to the result when the input changes in a known way. The technical name is metamorphic testing, one of the ways out described in the survey on oracles [@barr2015].

Three relations that the overall rate has to respect:

- it **stays between** the lowest and the highest rate;
- **doubling everything**, sign-ups and visits, does not change the result;
- **splitting** a campaign into two equal halves does not change the result.

```python rodar
List = list[tuple[int, int]]


def average_of_rates(c: List) -> float:
    return sum([s / v for s, v in c]) / len(c)


def overall_rate(c: List) -> float:
    return sum([s for s, _ in c]) / sum([v for _, v in c])


def equal(a: float, b: float) -> bool:
    return abs(a - b) < 1e-12


def stays_between(f) -> bool:
    c = [(30, 200), (45, 900)]
    return 45 / 900 <= f(c) <= 30 / 200


def double_all(f) -> bool:
    return equal(f([(30, 200), (45, 900)]), f([(60, 400), (90, 1800)]))


def split(f) -> bool:
    whole = [(30, 200), (45, 900)]
    parted = [(15, 100), (15, 100), (45, 900)]
    return equal(f(whole), f(parted))


for rule in [stays_between, double_all, split]:
    print(
        f"{rule.__name__:13}", "average:", rule(average_of_rates), "| overall:", rule(overall_rate)
    )
```

The first two are true and useless against this defect: the average of the rates respects them too. The third brings it down. If the poster with 200 visits becomes two posters with 100, the world has not changed, and the average of the rates jumps from 10% to 11.7%, because the poster now votes twice.

::: teorema Only the totals matter
If a campaign $(i, v)$ is replaced by $(i', v')$ and $(i'', v'')$ with $i' + i'' = i$ and $v' + v'' = v$, the overall rate does not change. The average of the rates may change.
:::

::: demonstracao
The overall rate uses only $\sum i$ and $\sum v$, and the replacement preserves both sums. For the average, one counterexample settles it, and the program above supplies one: $(0.15 + 0.15 + 0.05)/3 \approx 0.117$, and not $0.10$.
:::

The lesson goes beyond this function. **A test that passes tells you something only if it had a chance to fail.** Before trusting a test, run it against the wrong version on purpose. If it stays green, you have written an ornament. Tools that draw hundreds of inputs at random and check properties have existed for decades, and the paper that introduced the most influential one already warned of pitfalls in their use [@claessen2000]. Drawing more cases does not repair a weak property.

## The `assert` that protects you can be switched off
The project uses `assert` in the tests and `raise` at the entrance, and the choice is not a matter of taste. The language reference says that an `assert` is equivalent to asking first whether the internal variable `__debug__` is true, and that it is false when optimisation is requested with the option `-O` [@pyassert]. In that mode, no `assert` runs.

In a test, that is fine: nobody runs tests that way. At the entrance to `rate`, it would be a hole: with `assert sign_ups <= visits`, the program that refused 10 in 4 would start answering 250%. A rule that protects real data uses `if` and `raise`.

## The same sum, with a country in place of the poster
Changing the weights of an average has already stirred a worldwide debate. In 2010, two economists published that countries with public debt above 90% of output shrank, on average, by 0.1% a year. In 2013, three researchers from another university received the working spreadsheet from them and redid the sum: 2.2% growth [@herndon2013].

One cause was a formula that left out five countries. Another was the weighting: the calculation took the average of each country and then the average of the averages. A country with 19 years in the band counted for as much as another with a single year, and that year was a fall of 7.6% [@herndon2013, p. 6 to 8 of the working paper]. It is the poster and the radio on another scale. The lesson [aula:planilha] measures how much each cause weighed.

What matters here is the human side as well. The critics recorded in the paper the kindness of having been sent the spreadsheet. Without that gesture from people who were about to be criticised, finding the mistake would have been much harder. And one part remains open to legitimate debate: giving each country the same weight can be defended, so that a single one with many years does not dominate the average. What cannot be defended is doing it **without saying so**. In one sentence: a mistake in a formula gets fixed; a choice of weights gets declared.

## What these studies do not guarantee
The previous part was encouraging. Now for the other half.

- **We only heard from those who told.** The 14 interviewees are people who had already decided to speak up and agreed to talk about it. The authors themselves say that the group selected itself and that the findings cannot be generalised. Of 35 people invited, 19 did not even answer [@hosseini2017, p. 5 and 14 of the file]. Those who told and came off badly may be among them.
- **Telling was the plan; losing the paper was not.** Only 3 of the 14 wanted or accepted withdrawal from the start. The others asked for a correction, and the journal decided on more [@hosseini2017, p. 5 of the file]. Whoever tells loses part of the control over what comes next.
- **Your position changes the price.** The three interviewees with the longest careers and best-known names described cordial exchanges with the journals. The others described short, slow answers [@hosseini2017, p. 12 of the file]. A newcomer on a short contract runs a risk that the director does not, and advice that hides this is unfair.
- **Telling first, as a trick, fails.** In the mock trials, the advantage vanished when the other side told the jurors that it was a tactic [@dolnik2003]. The effect depends on not being a calculated effect. Tell because somebody's decision depends on the number.
- **The messenger pays a little.** In eleven experiments, people liked the bearer of bad news less, even when the bearer was blameless. The dislike eased when it was clear that the person wished the listener well [@john2019]. An annoyed Wallace does not mean that Nara was wrong to tell.
- **Asking for criticism is not a recipe for performance.** A meta-analysis on people who seek feedback found a small link with performance [@anseel2013]. It is worth asking in order to find mistakes early, not because it gets anybody promoted.

## When the criticism is wrong, or is meant to hurt
Receiving criticism well is not the same as agreeing. If Ivone's sum were wrong, the answer would have the same shape: "I redid it with your numbers and got 6.8%; where does your sum differ?". The closing question is sincere, because sometimes the two started from different data, and that is a discovery.

And there is a limit. A curt question on a bad day is settled with "call me first next time, and I will sort it out faster". Repeated humiliation, name-calling, threats or remarks about who you are do not count as criticism of the work, and it is not your job to put up with them to prove that you can listen. Keep the messages with their dates and look for the channel that the organisation has for this. The lesson [aula:assedio] explains the routes.

Public notice has an exception too. If your mistake exposed personal data, a password or a security flaw, do **not** write the details in the group: tell whoever looks after security or privacy at once, in private, and follow their guidance. Speed still counts. What changes is the address.

# agora
## Exercises
::: exercicio 1. A number, a wait or a refusal
Say where each pair (sign-ups, visits) ends up in the function `rate`, and what the team should do: (0, 40); (0, 0); (12, 11); (7, 7).
:::

::: solucao
(0, 40) returns 0.0: there was an audience and nobody signed up, and that deserves a conversation. (0, 0) returns `None`: wait. (12, 11) raises `ValueError`. One possible cause is a person who signed up by telephone without opening the page; then the mistake is in the definition of the rate, not in the typing. (7, 7) returns 1.0: it is allowed, and with seven visits it says very little. If you answered "error" for (7, 7), you confused rare with impossible.
:::

::: exercicio 2. Which way the average misleads
Without working out the overall rate, say whether the average of the rates overstates, hides or gets it right: (a) rates 20% and 4%, with 50 and 5,000 visits; (b) rates 20% and 4%, with 5,000 and 50; (c) rates 8% and 8%, with 3 and 900. Then check (a).
:::

::: solucao
(a) The large campaign has the low rate, the covariance is negative, the average overstates: it says 12%, and the overall rate is $(10 + 200)/5050 \approx 4.2\%$. (b) The opposite: it hides. (c) Equal rates, zero covariance: it gets it right, and size does not matter.
:::

::: exercicio 3. The overall rate never leaves the band
Prove that the overall rate lies between the lowest and the highest rate. Then explain why a test with this property did not catch Nara's defect.
:::

::: solucao
Let $m$ be the lowest rate and $M$ the highest. For every campaign, $m\, v_k \le i_k \le M\, v_k$, because $i_k = t_k v_k$ and $v_k > 0$. Add up the inequalities: $m \sum v_k \le \sum i_k \le M \sum v_k$. Divide by $\sum v_k > 0$. The test does not catch the defect because the ordinary average is a weighted average too, with equal weights, and the same argument holds for it. The property is true for both calculations, so it does not tell one from the other.
:::

::: exercicio 4. Written answer: the curt criticism
You showed the report with `no visits` at the end. A colleague writes in the group, with eight people reading: "Why show a campaign with no visits? It only confuses. Looks like nobody thought about who is going to read this." Write your answer in up to 80 words. You think that he is partly right.
:::

::: solucao
One possible answer: "That makes sense, the table has to serve whoever reads it. I left the ones with no visits at the end because the noticeboard has only now gone up, and making it vanish would look as though we had forgotten it. I could put them on a single line, 'no visits yet: noticeboard', instead of mixing them with the rates. Does that clear up the confusion you saw, or is it something else?"

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| separates content from tone | answers the tone | ignores the tone, without using the content | uses what is right and leaves the tone aside |
| agrees with precision | "fine, I'll remove it" or "nothing wrong with it" | agrees or disagrees in general | says which part it agrees with, and why |
| gives the reason for the choice | does not | gives it as a defence | gives it as information, in one sentence |
| proposes something checkable | no | vague promise | concrete change |
| hands the word back | closes the matter | "ok?" | a question the other person can answer with an example |

From 8 to 10, the conversation improves. A zero in either of the first two rows calls for a rewrite, even with a high total.
:::

::: exercicio 5. Spoken answer: telling first
At 4 p.m. you realise that the function you delivered yesterday treats "visits" and "visitors" as the same thing. One campaign's rate is inflated, and you do not yet know by how much. The person who uses the number presents at 5.30 p.m. Record a voice message of up to 60 seconds for them.
:::

::: solucao
A version that works: "Hi, Wallace. Don't use the leaflet's rate today. I mixed up visits with visitors, and it is higher than it should be; I don't know by how much yet. I have now checked the other three and they are right. At 5 I will send you the number, or tell you that there wasn't time. If you need to speak before that, say that the leaflet is being checked. The mistake was mine, in the function."

Criteria: the first sentence says **what to do**, not how you feel; it separates what is right from what is not; it states the uncertainty without inventing a size; it gives a time and says what happens if it is missed; it offers a sentence ready to use in front of others; it takes responsibility in few words. You lose points for starting with "so, something unfortunate happened", for spending more than a third of the time on apologies and for waiting until you have the final number before calling.
:::

::: exercicio 6. Qualifying question: the Jequitibá cinema
A fictional case. A neighbourhood cinema receives a council grant if it has "average occupancy of the screenings" of 40% or more. Amara wrote the report and stated 50%. The grant was renewed. Three weeks later, she redoes the sum for the board by the door and does not reach the same number.

| Screenings | How many | Seats in each | People |
|---|---|---|---|
| weekdays, paid | 14 | 100 | 400 |
| weekdays, free for schools | 6 | 100 | 480, no ticket sold |
| weekend | 4 | 100 | 320 |

The system knows only about tickets sold. Amara had worked out 20% on weekdays and 80% at the weekend, and taken the average. **Zuleica**, who runs the programme, says that the schools are the reason why the cinema exists, and that two people lose their work without the grant. **Davi**, from finance, points out that there is an audit in three months and suggests "leaving it alone, because the number may even be right". The director, who signed, knows nothing. What does Amara do, with which numbers and in what order?
:::

::: solucao
**The numbers.** There are at least four sums, and three can be defended.

| Sum | Result |
|---|---|
| average of 20% and 80%, the one that was reported | 50% |
| tickets sold over all the seats: 720 in 2,400 | 30% |
| paid screenings only: 720 in 1,800 | 40% |
| everybody seated: 1,200 in 2,400 | 50% |

The first is indefensible as a method, because it gives 4 screenings the weight of 20. The other three answer different questions: how much is sold, how much a paid screening brings in, how many people fill the room. The last one reaches the same 50% by another route, and there lies the trap: the reported number **may** be right by chance, with a wrong method and a criterion that nobody declared.

**The decision.** Any good answer has these points: (1) the director knows today, before any final sum, because she is the one who signed; (2) the definition of "occupancy" is not chosen by those who gain from it: the council is asked, in writing, and shown the three sums; (3) the list of school screenings is gathered as evidence, because the system does not hold it today; (4) the corrected report goes out through the official channel, and somebody who understands the contract is consulted first. This is not legal advice: public money has its own rules, and a qualified person has to come in.

**Defensible answers that differ.** Telling the council on the same day, without final numbers, or in three days, with the three sums and the evidence. The first gains in frankness and risks a suspended grant over a mistake that may change nothing. The second gains in clarity and risks looking like delay. Both will do, if the date is written down and the director agrees.

**What loses points.** Taking only the sum that gives 50%, with the sentence "the number was right". Treating Davi as dishonest: he fears the audit, and speaking up before it is the best defence he has. Treating Zuleica as sentimental: she brought the data that changes the sum. Amara calling herself guilty in every paragraph, because the subject becomes her.
:::

## A small study that fits in two months
**Question.** In programming classes, do people who make a mistake predict a worse reaction than the one their classmates would have? **Method.** Write six short scenes of mistakes in code, three reported by the person who made them and three found by somebody else. Draw lots to decide who reads "it was you" and who reads "it was a classmate". Ask for a score from 1 to 5 for competence, trust and willingness to work together. **Size.** With 60 people per group, only medium-sized differences show up reliably; say so before collecting. **Threats.** An imagined scene is not a lived one; those who agree to take part may be those who already talk about mistakes comfortably; and classmates may answer to please whoever asks. **Ethics.** No names and no real mistakes from the class, and taking part earns no marks.

# lembrar
## What is still open
::: aberto Does admitting help when the decision is real?
Almost everything that has been measured uses imagined scenes, mock jurors or scientists. Nobody here followed people early in their careers, in ordinary teams, with a salary at stake. **How to investigate:** follow, with consent, the corrections recorded in projects for a year, comparing those reported by the author with those found by somebody else. **Data:** who reviewed, who received the next task, who left. **Threat:** those who tell may be those who already feel secure, and then security explains both things. **What would change this lesson:** seeing that newcomers pay more for telling, even with managers who say the opposite.
:::

::: aberto How many mistakes does nobody mention?
In an anonymous survey with 316 scientists, 44% said that they had lost confidence in at least one finding of their own. In 17% of the reported cases this was public. The most cited reason for not telling was not being sure enough, 68% [@rohrer2021]. The sample selected itself, and the true rate is unknown. For software teams, we did not find an equivalent measure in this search. The reason given by the 68% suggests a cheap remedy: accept a notice that contains doubt, "I think I got it wrong, I will confirm by 6 p.m.", and not only a notice with proof.
:::

::: aberto Where the expected answer comes from
The oracle problem has no general solution: relations, specifications and old versions help, and in the end somebody's judgement remains [@barr2015]. A practical question is waiting for someone to study it with beginners: does writing down the expected value **with the person who uses the number**, on paper, find more defects than writing it alone? Mendonça showed, with students in Campina Grande, Brazil, that talking to a "client" until inputs and outputs are settled helps people to document what the program has to do [@mendonca2010, abstract]. The lesson [aula:projeto4] tells that study.
:::

## For Monday
- Before showing a rate, show the pair: 45 in 900.
- Before trusting a test, see it fail once.
- Faced with harsh criticism, copy the data, redo the sum and only then answer.
- When you find a mistake of your own, tell people four things: what is right, who is affected, what does not change and when you will be back with the rest.
- Faced with somebody else's notice, say thank you **before** asking how it happened. That is the second in which it is decided whether there will be another notice.
