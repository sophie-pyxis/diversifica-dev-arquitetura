# ideia
## Putting the parts together is a skill of its own
You already knew how to read, separate, calculate, decide and repeat. Even so, the whole till may have felt hard. That is not a sign that you studied too little. Combining known parts is a different kind of work.

Research on teaching programming has studied that work for decades with a famous exercise, the **rainfall problem**. You write a program that reads rainfall figures up to a stop value, ignores the invalid ones and shows the average [@crichton2021, p. 2]. Swap rain for bananas and you almost have Sandra's till: read until `done`, refuse what does not fit, add up.

::: definicao Plan and plan composition
A **plan** is a piece of program that meets a small goal and turns up in many places. "Start at 0 and add on every turn" is a plan. "Repeat until a stop word" is another. To **compose** is to fit plans into the same program without one spoiling the other.
:::

For a long time people repeated that the rainfall problem defeated almost everybody. Otto Seppälä and colleagues gathered the earlier studies and ran a new one, at three institutions. At all of them, about half the class or more solved it completely, and the large majority came close. The place where the mistakes sat matters to this lesson: most came from invalid or missing input [@seppala2015]. That is the empty line in "Break it on purpose".

There is also more than one correct way to fit the parts. In students' answers to the rainfall problem, three forms covered a large majority: doing everything in a single loop; cleaning the data first and adding afterwards; or cleaning separately in each calculation [@crichton2021, p. 3]. Your till uses the first. The second needs somewhere to keep several items, and that arrives in [aula:lista]. Kathi Fisler observed that the language and the style being taught change the form that students choose [@fisler2014]. If a classmate's solution looks different, compare the results before deciding that somebody is wrong.

## A program is also an agreement between people
The till seems to have a single request behind it. It has four, and they do not all fit in the same program.

```svg alt="Four people connected to the same program: Sandra asked for it and wants the queue moving; Nilo uses it and wants to undo an item; Bia reviews and wants to see the test; you write it and want no big blunder" legenda="Each box shows the role and what the person protects. There is a single program in the middle, so somebody has to bring the requests together."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="16" y="14" width="156" height="92" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="94" y="42" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">Sandra</text><text x="94" y="65" fill="#facc15" font-size="16" text-anchor="middle" font-weight="400">asked</text><text x="94" y="90" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">queue moving</text><rect x="228" y="14" width="156" height="92" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="306" y="42" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">Nilo</text><text x="306" y="65" fill="#34d399" font-size="16" text-anchor="middle" font-weight="400">uses it</text><text x="306" y="90" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">undo one item</text><rect x="16" y="178" width="156" height="92" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="94" y="206" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">Bia</text><text x="94" y="229" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="400">reviews</text><text x="94" y="254" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">see the test</text><rect x="228" y="178" width="156" height="92" rx="12" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="306" y="206" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">You</text><text x="306" y="229" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="400">write it</text><text x="306" y="254" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">no big blunder</text><path d="M120 106L166 126M280 106L234 126M120 178L166 158M280 178L234 158" stroke="#a9b7c6" stroke-width="2.5"/><rect x="130" y="122" width="140" height="40" rx="8" fill="#e6edf3"/><text x="200" y="148" fill="#14181d" font-size="17" text-anchor="middle" font-weight="700">one program</text></svg>
```

| Who | What they ask for | What they are protecting |
|---|---|---|
| Sandra, owner of the stall, **who asked for it** | "Give a discount above 10 pounds. And the queue cannot stop." | the sale and her regulars |
| Nilo, who helps on Saturdays, **who uses it** | "When I type something wrong, I want to go back one." | his own work, done in front of the queue |
| Bia, a neighbour who programs, **who reviews it** | "One part at a time, and show me the test." | her time and your learning |
| You, **who write it** | "I want it to work and I do not want to look foolish." | a confidence that is only starting |

Nobody there is wrong. Sandra did not ask for a way to go back, because she is not the one typing. Nilo said nothing about the discount, because he is not the one losing the margin. They do not even know that they disagree. **The person writing the program is often the first to see both requests side by side.** That is why asking is part of programming.

This is the second axis of the lesson. The project calls for five parts of code and also for four acts: asking for help in a way that helps the helper, saying "I did not understand", being wrong in front of other people and respecting the time of the person who teaches.

## Asking for help has two very different meanings
Asking for help looks like one thing. Research separates two.

::: definicao Help to learn and help to be rid of it
In **instrumental help**, the person wants to understand so as to manage alone later: "why does this line fail?". In **executive help**, they want the task finished: "send me the code".
:::

Carlton Fong and colleagues brought together 108 studies of students in higher education, 37,941 people in all. Asking for help when it was needed had a positive relation with grades, but a very small one. The kind of request mattered more. Instrumental help, and formal help such as a teacher's, went along with better grades. Executive help went along with worse ones [@fong2023]. These are correlations: they do not prove that the way of asking caused the grade.

Something similar happened with people who had recently started a job. Peter Bamberger and D. Geller followed 110 newly hired people in call centres in Israel, from the first month to the seventh. Asking for a lot of help improved performance only for those who asked in order to become independent, or who leaned little on others for the full solution [@bamberger2011, p. 2]. The study has a serious limit: half of the 221 people at the start had left by the second measurement [@bamberger2011, p. 11].

Not all executive help is bad. If the queue has stopped and you do not know how to repair the program, "do it for me now and explain it tonight" is an honest request. The trouble is when the second half never arrives.

# imagine
## The stall gets the rhythm right and hides what Sandra does without thinking
The analogy shows the order of the work well: one product at a time, a bill that grows, the discount at the end. It hides three things.

- Sandra corrects as she goes. If somebody says "three bananas, no, four", she crosses it out and carries on. The program can only correct if you write down how.
- Sandra decides exceptions. For the regular who spends 9.90 every week, she may well give the discount. The program treats 9.99 and 5 pounds the same way.
- Sandra knows when she is confused. The program does not. It carries on with the wrong sum, looking the same as ever.

That last difference applies to people too. A person has a huge advantage over the machine: they can say "I did not understand" **before** going on. A program only manages that if somebody foresaw the doubt.

# preveja
## The worst prediction in this lesson is not about code
You predicted the bill at the till. Now predict something else. You have a question that would take ten minutes, and you think of asking Bia. What is the chance that she agrees? And how much will it bother her?

Francis Flynn and Vanessa Lake put that question to the test. Students needed five strangers to fill in a questionnaire. Before going out, each one worked out how many people they would have to approach. The average prediction was 20.5. The real number was 10.5 [@flynn2008, p. 6]. In the second study, the requests were to borrow a phone or to be walked to the gym. They predicted 8.6 approaches and needed 5.1 [@flynn2008, p. 8].

Why are we so wrong? Flynn and Lake's explanation was that we forget how unpleasant it is to say no. Xuan Zhao and Nicholas Epley tested another. In a public garden, fifty visitors had to ask a stranger to take a photo of them. Almost always the first person agreed: there was a refusal in 4 cases [@zhao2022, p. 32].

Both sides then answered the same questions, giving marks on a scale. Those who asked imagined an inconvenience of 3.21. Those who helped reported 0.51. And those who asked thought that refusing would be **more** uncomfortable than the other side reported, the reverse of the earlier explanation [@zhao2022, p. 33]. What was being underestimated there was the wish to help.

::: debate Do people say yes out of pleasure or pressure?
The two studies agree on the fact: we hear more "yes" than we expect. They disagree about the reason. That matters to you. If the "yes" comes from pressure, asking too often exploits how hard it is to refuse. If it comes from pleasure, not asking takes something good away from the other person.

The requests studied were small, almost all made to strangers, and made once. Bia will receive the tenth request, not the first. In this search we did not find a study that follows the same pair of people for months. The lesson's cautious reading: ask without fear of the "no", and keep the "no" cheap.
:::

## Keep the no cheap
"Can you help me?" forces the person to choose between helping and looking bad. Compare:

- "Bia, I have a question about the discount that would take about ten minutes. Does today work, is Thursday better, or should I look for somebody else?"

The sentence gives the size, the subject and three dignified ways out. The other person can choose without inventing an excuse. That is respect, and it is good for you too: a true "on Thursday" is worth more than an "of course" that never arrives.

## What beginners tend to predict wrongly about the till itself
| Common prediction | What happens | Rule forgotten |
|---|---|---|
| "With exactly 10 pounds there is no discount" | there is a discount | `>=` includes the limit itself |
| "Whoever buys more pays more" | not always, as the next part shows | the discount comes in all at once |
| "`10%` of 1019 pence is 101.9" | the program takes off 101 | `//` throws the fraction away |
| "If I type it wrong, I go back and repair it" | what went into the bill stays there | nothing was written to undo it |

The first row is not a question about Python. It is a question for Sandra. Does "above 10" include the 10? Only she can answer, and that is why you asked at the start of the lesson. Whoever chooses in silence sets her price without telling her.

# rodar
## Sandra's discount has a step in it
The program does what Sandra asked for. Even so, the request holds a surprise. Run the rule for several totals in a row, in pence.

```python rodar
for total in range(800, 1201, 50):
    discount = 0
    if total >= 1000:
        discount = total // 10
    print(f"{total}: pays {total - discount}")
```

Look at the lines for 950 and 1000. Somebody who takes 9.50 pays 9.50. Somebody who takes 10 pays 9. Taking more cost less.

```svg alt="Chart of the amount paid against the purchase total. The line rises to 1000, drops suddenly to 900 and rises again. A dashed line carries on with no drop" legenda="The solid line is the rule as requested: it drops at the limit. People in the marked zone pay more than people who take more. The dashed line discounts only what goes over the limit."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M60 30V222H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="140" y="34" width="80" height="188" fill="#fb8b8b" opacity=".2"/><path d="M220 155H140" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><path d="M220 116L380 46" stroke="#34d399" stroke-width="3" stroke-dasharray="9 6"/><path d="M60 194L220 116M220 155L380 85" stroke="#facc15" stroke-width="4"/><path d="M220 116V155" stroke="#facc15" stroke-width="2" stroke-dasharray="3 4"/><text x="180.0" y="52" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">bad</text><text x="180.0" y="70" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">zone</text><text x="238.0" y="179.33333333333334" fill="#facc15" font-size="16" text-anchor="start" font-weight="400">as requested</text><text x="380.0" y="42" fill="#34d399" font-size="16" text-anchor="end" font-weight="400">no step</text><text x="140.0" y="243" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="400">900</text><text x="220.0" y="243" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="400">1000</text><text x="222" y="266" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">total of the purchase, in pence</text><text x="16" y="22" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="400">pays</text></svg>
```

::: teorema The zone where buying more costs less
Let $L$ be the limit, in pence, with $L$ a multiple of 10. The rule is: a total below $L$ pays $t$; a total from $L$ upwards pays $t - \lfloor t/10 \rfloor$, where $\lfloor\ \rfloor$ means "round down". Every total between $0.9L$ and $L$, not counting the ends, pays more than a total of $L$.
:::

::: demonstracao
Whoever buys exactly $L$ pays $L - L/10 = 0.9L$. Whoever buys $t$, with $0.9L < t < L$, does not reach the limit and pays $t$. Since $t > 0.9L$, they pay more. $\blacksquare$
:::

With $L = 1000$, the zone runs from 901 to 999 pence. Anyone in it would do better to pick up another bunch of coriander. Some people will notice. Others will pay more without knowing.

There is a rule with no step: give the 10% only on what goes **over** 10 pounds.

```python rodar
for total in range(800, 1201, 100):
    discount = 0
    if total >= 1000:
        discount = (total - 1000) // 10
    print(f"{total}: pays {total - discount}")
```

Now whoever buys more never pays less. That correction has its own price: on the example purchase of 15.00, the discount falls from 1.50 to 0.50. The sign "10% off above 10 pounds" becomes less attractive.

## The person who asked is the one who decides
You found the step. Now what? There are three reasonable answers.

| Choice | What it gains | What it costs |
|---|---|---|
| Leave it as Sandra asked and say nothing | quick, no conversation | she may find out from a customer, and learn that you knew |
| Change to the rule with no step | the sums become consistent | you changed the price at a stall that is not yours |
| Show her the two lines and ask | the decision stays with the person who answers for it | it takes Sandra's time, and she may keep the step |

The third is the best in most cases. It has a cost too: you may hear "leave it, people like it" and have to write a rule that you find crooked. Sandra has reasons that the sum does not show. The step may be exactly the nudge that she wants to give people to take one more item.

The question that works fits in four sentences and uses no programming words:

::: exemplo The question for the person who asked
"Sandra, I found a curious case. Somebody who takes 9.50 pays 9.50, and somebody who takes 10 pays 9. Do you want it that way, so that people take one more item? If not, I can discount only the part above 10 pounds, and then the purchase of 15.00 would get 50 pence off instead of 1.50."
:::

Notice what the message avoids. It does not say "your rule is wrong". It shows a fact, assumes a good reason and offers a way out with its price.

## How long to keep trying before asking for help
You will often hear "try for fifteen minutes on your own before asking". In this search we did not find a study that supports a fixed number. A small calculation helps you think better. **The numbers below are made up for the lesson.**

Suppose that you try in blocks of 10 minutes. In the first, the chance of solving it is one half. With each block that brings nothing, the chance halves, because the good ideas run out. Asking for help costs a total amount of time: yours, the helper's and the time that person needs to get back to what they were doing. Each column shows the average cost, in minutes, for somebody who tries 0, 1, 2, 3 or 4 blocks and then asks.

```python rodar
for cost in range(30, 91, 30):
    chance = 0.5
    stuck = 1
    spent = 0
    line = f"help costs {cost}:"
    for block in range(5):
        total = spent + stuck * cost
        line = line + f" {total:.1f}"
        spent = spent + stuck * 10
        stuck = stuck * (1 - chance)
        chance = chance / 2
    print(line)
```

`stuck` is the chance of not having solved it yet. The smallest value on each line sits in a different place. If help costs 30 minutes, it is worth trying one block. If it costs 60, two. If it costs 90, three.

::: teorema When to stop trying
In the model, each block costs $b$ minutes, help costs $C$, and the chance of solving it in the next block, $p$, only falls. The average cost is lowest when you ask for help at the first moment when $p \cdot C \le b$.
:::

::: demonstracao
Compare "ask now" with "try one more block and then ask". The first costs $C$. The second costs $b + (1-p)C$. One more try pays off only if $b + (1-p)C < C$, that is, if $pC > b$. Once that stops being true, it does not become true again, because $p$ only falls. Trying several blocks in a row does not save the sum either: each of them, from the first to the last, brings back at most what it costs. So stop at the first moment when $pC \le b$. $\blacksquare$
:::

The model teaches two things, and neither is a number of minutes. **Stop when the new ideas run out**, not when the clock says so. And **try for longer when the other person's time is expensive**: Bia in the middle of a delivery does not cost the same as Bia having a coffee. What the model does not see is what you learn by trying. That is a reason to go a little beyond the sum at home, and less so with the queue at a standstill.

# linhas
## The bill is right on every turn, and you can prove it
You tested the till with three products. How do you know that it is right with three hundred? Testing never ends. There is another way: find a sentence that stays true on every turn. It is called an **invariant**.

::: teorema The invariant of the till
Whenever the program reaches line 4, `total` holds the sum, in pence, of all the products recorded so far.
:::

::: demonstracao
**The first time**, no product has come in. The sum of nothing is 0, and line 3 put 0 in `total`.

**From one turn to the next.** Suppose that the sentence was true at the start of the turn. If the line typed is a product, line 10 works out its amount and line 11 adds that amount to `total`. No other line touches `total`. So the sentence is true again, now with one more product.

**On the way out.** If the line is `done`, the `break` leaves without touching `total`. The discount receives the sum of all the products. $\blacksquare$
:::

This proof shows why `total = 0` inside the loop ruins everything: the sentence stops being true on the second turn. It also shows what it does **not** guarantee. If Nilo types the wrong price, the total will be the exact sum of wrong numbers. And if a `done` never arrives, the program waits for ever.

## Discounting at the end or item by item gives different amounts
Line 15 takes 10% off the total. What if each item came out already discounted? The sum looks the same. Run it with three products at 3.39.

```python rodar
total = 0
sum_of_discounts = 0
for item in range(3):
    total = total + 339
    sum_of_discounts = sum_of_discounts + 339 // 10
print("discount at the end:", total // 10)
print("item by item:", sum_of_discounts)
```

Two pence are missing. Each `//` throws a fraction away, and throwing away three times loses more.

::: teorema How much is lost by rounding early
With $n$ items, the difference between discounting at the end and discounting item by item runs from 0 to $n - 1$ pence.
:::

::: demonstracao
Write the amount of each item as $v_i = 10q_i + r_i$, with $r_i$ from 0 to 9. The discount on the item is $q_i$. The sum of the amounts is $10\sum q_i + \sum r_i$, and the discount at the end is $\sum q_i + \lfloor \sum r_i / 10 \rfloor$. The difference is $\lfloor \sum r_i / 10 \rfloor$. Since each $r_i$ is at most 9, it is at most $\lfloor 9n/10 \rfloor$, which is smaller than $n$. $\blacksquare$
:::

Two pence do not matter to the customer. They matter to Sandra if the receipts do not match the money in the box at the end of the day. Somebody will look for the mistake, and the first suspect will be Nilo. **A detail of rounding can turn into distrust between people.** Agree the rule once, write it in the program as a comment and tell whoever closes the till. The lesson [aula:dinheiro] explains why whole pence already avoid the worst of it.

## The screen speaks to two people at once
At the stall, Nilo reads the screen. So does the customer. Compare two messages for the same failure.

```svg alt="Two screens. The first says operator error, invalid input. The second says the price is missing, shows the format and adds that the rest of the purchase is safe" legenda="Both screens deal with the same failure. The top one accuses and stops. The bottom one describes, teaches and reassures."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="14" width="372" height="82" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="30" y="46" fill="#fb8b8b" font-size="18" text-anchor="start" font-weight="700">OPERATOR ERROR</text><text x="30" y="74" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">invalid input</text><text x="370" y="120" fill="#a9b7c6" font-size="16" text-anchor="end" font-weight="400">whose fault? what now?</text><rect x="14" y="140" width="372" height="124" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="30" y="170" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">The price is missing.</text><text x="30" y="196" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">Type: product;quantity;</text><text x="30" y="220" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">pence. The rest of the</text><text x="30" y="244" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">purchase is safe.</text><text x="370" y="288" fill="#a9b7c6" font-size="16" text-anchor="end" font-weight="400">what happened, what to do</text></svg>
```

Both are technically right. The first blames whoever typed, in front of the queue, and does not say what to do. The second says what was missing and shows the format. **To choose the text of an error is to choose where the shame lands.** A good message answers three questions: what happened, what is already safe and what the next step is.

## Line by line through a good request for help
A program has parts. So does a request. Nicolas Bettenburg and colleagues asked people who repair programs what helps most in a bug report. Among those who use the **steps to repeat the problem**, 83% put them among the three most helpful pieces of information. Next came the record of the error, with 57%, and a test case, with 51% [@bettenburg2008, p. 4]. And what causes most delay? Wrong steps and missing information.

The study also heard the people who write the reports. Most of them **knew** what was important. They did not send it because it was hard to gather [@bettenburg2008, p. 4]. So a poor request is rarely laziness. The person does not know how to put it together. The table shows how.

| Part | Example from the stall | What it spares the helper |
|---|---|---|
| what I want | "add up the items until I type `done`" | guessing the goal |
| how to repeat it | the smallest input that fails: `bananas;3;150`, an empty line, `done` | building the case |
| what I expected | "that it would skip the empty line" | assuming the rule |
| what came | the **last line** of the error, copied: `ValueError: not enough values to unpack (expected 3, got 1)` | asking again |
| what I tried | "I put an `if` after the `split`; the error stayed" | suggesting what already failed |
| what help I want | "a hint, not the code" | choosing between teaching and solving |

Writing the second row solves a good deal on its own. To find the smallest input that fails, you take pieces away until only the culprit is left. Often it shows itself there, and the request is never sent.

The pattern repeats in public questions. Fabio Calefato and colleagues analysed more than 87 thousand questions on Stack Overflow, a site of programming questions. A question with a piece of code had about twice the relative chance of getting an accepted answer (odds ratio of 2.04). Text with 200 words or more, not counting the code, had a lower chance (0.65) than short text [@calefato2018, p. 191, 192]. Tone counted too: negative outbursts appeared with fewer accepted answers.

::: limite What these numbers do not guarantee
The first study heard people from three large open source projects, and only some of those invited replied. The second measures association: people who include code may already know more. A site full of strangers is not your neighbour either. With Bia, "I am frustrated" is not noise. It is information that she may want.
:::

## "I did not understand" has parts too
"I did not understand" is honest and too short. The person explaining does not know where to start again and repeats everything, more slowly. Say **where** the understanding stopped.

| What stopped | What to say | What the other person can do |
|---|---|---|
| a word | "What is `split`?" | define it |
| a step | "I followed up to line 9. On line 10, where does `int` come from?" | show that step |
| the reason | "I saw what it does. I did not see why it comes first" | give a case where it is missed |
| everything | "I lost the thread at the start. Can we redo it with a single product?" | change the example |

After the explanation, say in your own words what you understood. "So the test for `done` comes first because the word does not have three parts." If it is wrong, the other person notices at once. If it is right, they find that out as well. An "uh-huh" tells nobody anything, and sends the bill later.

# quebre
## Saturday, 11 o'clock: the program stopped in front of the queue
You delivered the till on Friday and told Sandra that it was ready. On Saturday, Nilo presses Enter by accident. A block of error text appears, and a purchase of seven products is gone. There are eight people in the queue. Somebody laughs. Nilo goes red and says: "I didn't do anything". Sandra looks at you. Bia, who reviewed the program, is at the next stall, serving a customer of her own.

Look at what each person wants in that minute.

- **Sandra** wants the queue moving. The cause can wait.
- **Nilo** wants it to be clear that the fault is not his.
- **Bia** wants to finish what she is doing. She also does not want you to think that she approved it without looking.
- **The queue** wants to pay and leave.
- **You** want to disappear.

```svg alt="Three steps in order: say whose error it is, get the queue moving on paper and give a time for the repair" legenda="Read from top to bottom. The technical explanation is missing because nobody in the queue needs it."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="30" y="14" width="340" height="66" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="46" y="41" fill="#facc15" font-size="18" text-anchor="start" font-weight="700">1. Say whose it is</text><text x="46" y="66" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">“It is the program, not Nilo.”</text><path d="M200 80v12" stroke="#a9b7c6" stroke-width="2.5"/><path d="M194 90l6 9 6-9z" fill="#a9b7c6"/><rect x="30" y="100" width="340" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="46" y="127" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">2. Get the queue moving</text><text x="46" y="152" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">“We use paper now.”</text><path d="M200 166v12" stroke="#a9b7c6" stroke-width="2.5"/><path d="M194 176l6 9 6-9z" fill="#a9b7c6"/><rect x="30" y="186" width="340" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="46" y="213" fill="#6aaeff" font-size="18" text-anchor="start" font-weight="700">3. Say when you return</text><text x="46" y="238" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">“I will fix it this afternoon.”</text></svg>
```

Three answers are reasonable.

| Choice | Gain | Cost |
|---|---|---|
| Repair it on the spot | it may be solved in two minutes | if it fails, the queue waits twice as long; repairs with an audience come out worse |
| Call Bia | she knows more | it takes Bia away from her customer, and Nilo stays exposed |
| Say "it is a mistake in the program, not Nilo's", go back to paper and repair it in the afternoon | the queue moves, Nilo can breathe | you admit the mistake in public, and Sandra may trust you less for a while |

The third is the best most of the time. **Its cost is real**, and it is better to pay it with open eyes. You may lose some standing today. If you leave Nilo with the blame, you lose Nilo, and he is the one who will tell you about the next fault. Or will not.

The message fits in fifteen seconds: "This is a mistake in the program, not Nilo's. We use paper now. I will repair it this afternoon and bring the test." It says whose it is, what to do now and when the rest comes back. It carries no technical explanation and no string of ten apologies. Too much apology asks for work as well: it makes the others comfort you while the queue stands still.

## What shame does to somebody who is learning
Shame and guilt look alike, and the difference helps. The most accepted view says: in guilt, a person judges what they **did**; in shame, what they **are**. "I forgot the empty line" against "I am no good at this". Maria Miceli and Cristiano Castelfranchi discuss that separation and find it too neat. For them, shame is feeling that you lack the **ability** to reach the standard that you yourself want to reach. Guilt is feeling that you caused harm and could have avoided it [@miceli2018].

The same review corrects a common piece of advice. People say that guilt repairs and shame runs away. The studies they gathered show both things in both emotions. People who feel shame also redo the work and learn something new, **as long as repair seems possible**. If it seems too hard, they hide [@miceli2018]. This lesson's inference is practical: instead of saying "do not be ashamed", shorten the distance to the repair. A small next step does more than a compliment.

The fear of other people's eyes has a measured effect. Katelyn Cooper and colleagues heard 494 biology students in large classes in the United States. For 64%, worrying about what others think hindered, to some degree, saying what they were thinking. For 53%, it hindered the thinking itself. The fear was greater towards the person teaching than towards classmates [@cooper2025]. And there is the other side, which should not be hidden: 60% said that the same fear made them prepare more, at least a little.

::: limite What this study lets us say
It is a question asked once, in one course, at one university. People reported their own discomfort. Nobody measured whether they really thought worse. The result describes a common feeling, not a destiny.
:::

If you freeze when speaking in a group, that happens to many people. You can also change the route: send the question in writing, agree it with a classmate beforehand, or ask to speak for a question that you have already written down.

## Mistakes teach, on one condition
Nina Keith and Michael Frese brought together 24 studies, with 2,183 people, of a kind of training that invites learners to explore and make mistakes. On average, it worked better than training that avoids error (0.44 of a standard deviation; the standard deviation measures how spread out the results are). In tasks **different** from those practised, the advantage was larger: 0.80 [@keith2008, p. 2, 19]. Twenty-one of the 24 studies taught people to use computer programs [@keith2008, p. 21]. That is close to what you are doing.

Read the small print too. **During** the training, those who made mistakes did not do better, and could do worse. The gain came later [@keith2008, p. 20]. A dependable advantage appeared only in tasks where people could see clearly whether the result was right, although the comparison does not settle the question [@keith2008, p. 19, 21]. And none of the studies measured performance at work [@keith2008, p. 22].

Qian Zhang and Logan Fiorella explain the likely reason in two stages. First the person **generates** an answer, even a wrong one. Then they **compare** it with the right one and correct it. Without the second stage, a mistake is only a mistake. The authors also warn that research knows little about the part played by emotion in all this [@zhang2022]. A rule for use follows: after repairing, write one line with what you thought, what it was and how you will notice next time.

Being wrong at the stall, with a queue, is not training. The cheap place to be wrong is at home, on Friday night, typing on purpose what Nilo would type by accident.

## The other abuse: asking too much
So far the lesson has defended the person who asks. Now for the person who teaches. Bia has work of her own. She helps because she likes to, and nobody pays for that hour.

Signs that the bill has moved to her side:

- the same question comes back, because you did not write the answer down;
- the question arrives without the error, and she has to go looking;
- you ask at 11 at night something that could wait;
- she repairs, you copy, and nobody explains anything;
- when it works, she does not hear about it.

The last one is the most often forgotten and the cheapest to solve. "It worked. It was the `if` before the `split`. I wrote a test." That message closes the matter and shows that her time became something. Tell Sandra, too, that Bia helped. Credit given in public does not reduce yours.

There is a limit on the helper's side. If the person humiliates you, laughs at the mistake or demands favours in return, the solution is not to ask better. It is to look for somebody else. If it happens at work or at school, and repeats, speak to whoever is responsible for that place.

## The message that keeps the purchase safe
The repair in the first pass skips the empty line. Two cases remain: the incomplete line and the number written as a word. You can check **before** separating, with two questions that text can answer: `count` counts how many times a piece appears, and `isdecimal` says whether there are only digits [@pystdtypes].

```python rodar
for line in ("bananas;3;150", "bananas;3", "bananas;three;150"):
    if line.count(";") != 2:
        print("a part is missing. Type: product;quantity;pence")
        continue
    product, quantity, pence = line.split(";")
    if not (quantity.isdecimal() and pence.isdecimal()):
        print("use digits only. The rest of the purchase is safe")
        continue
    print("ok:", product)
```

There is a trap for those who want to go deeper. There is also `isdigit`, and it accepts signs such as `²`. `int` does not. With `isdigit`, the check would say "go ahead" and the next line would break.

```python rodar falha
print("²".isdigit(), "²".isdecimal())
print(int("²"))
```

And what does the check refuse without your noticing? `0.5`. If Sandra sells half a kilo of tomatoes, your program has banned one of her sales. Ask first. A validation is a business rule as well.

# agora
## The till with Nilo's request
This version joins Sandra's request and Nilo's: it refuses with an explanation, keeps what has already come in and accepts the word `undo`. The variable `last` remembers the amount of the most recent item. When there is no item to undo, it holds `None`.

```python rodar
import io, sys

sys.stdin = io.StringIO(
    "bananas;3;150\nbananas;3\nTomatoes;20;325\nundo\nundo\ntomatoes;2;325\ndone\n"
)
total = 0
items = 0
corrections = 0
last = None
while True:
    line = input().strip().lower()
    if line == "done":
        break
    if line == "undo":
        if last is None:
            print("nothing to undo")
        else:
            total = total - last
            items = items - 1
            corrections = corrections + 1
            last = None
            print("item removed")
        continue
    if line.count(";") != 2:
        print("a part is missing: product;quantity;pence")
        continue
    product, quantity, pence = line.split(";")
    if not (quantity.isdecimal() and pence.isdecimal()):
        print("use digits only for quantity and price")
        continue
    last = int(quantity) * int(pence)
    total = total + last
    items = items + 1
    print(f"{quantity} x {product} = £{last / 100:.2f}")
discount = 0
if total >= 1000:
    discount = total // 10
print(f"{items} items, {corrections} correction")
print(f"To pay: £{(total - discount) / 100:.2f}")
```

The second `undo` says that there is nothing to remove. The program remembers one item only. Undoing two means keeping several amounts, and the tool for that is the list, in [aula:lista].

The last line before the bill holds a hidden choice: **the count of corrections**. Sandra would like to see it, because a removed item can also be a sale that left without being paid for. Nilo may read the same line as "I am being watched" and stop using `undo`. Then the mistakes continue, and nobody sees them any more.

Both readings make sense. One possible agreement: the count appears to both of them, without a name, and serves to find problems in the screen, not to tell anybody off. The cost is that, if money really does go missing one day, the program will help little. The decision is Sandra's, with Nilo in the conversation.

## A discussion from 1879
The dilemma of the count is older than the computer. On 4 November 1879 the United States issued a patent for a cash register, by James and John Ritty. The text says what it is for: the owner of the shop sees, at a glance, how much the employees took in during the day. The machine also has a bell, which rings when a key is pressed. If it does not ring, the **customer** knows that the amount was not properly recorded [@patente1879].

Notice the design. A single sound does the accounts, informs the customer and watches the person behind the counter. The person who bought the machine and the person who pressed the keys probably heard it in different ways; that reading is the lesson's, not the patent's. Your program inherits the same question. **Every screen that shows a number also shows somebody's work.** Before showing it, ask who will see it and what they will do with it.

## The tests that Bia will ask for
Bia has twenty minutes. If you arrive with the tests ready, she spends the time on what is hard. The best ones sit at the edges, where the rule changes.

| Input | What should happen | What the test protects |
|---|---|---|
| total of 999 | no discount | the limit is in pence: 1000, not 10 |
| total of 1000 | discount of 100 | Sandra's answer: `>=`, not `>` |
| total of 1009 | discount of 100 | the fraction thrown away |
| `done` on the very first line | 0 items, 0 to pay | the empty case |
| ` DONE ` with spaces | ends | each person's way of typing |
| `bananas;3` | warning, and the bill continues | the purchase that is already in |
| `undo` twice | removes one, warns on the second | the item that cannot leave twice |

Take the table with one more column: what really happened. Mark the row where you were in doubt. That is where her help is worth most.

## Exercises
Try before opening the solution. The written ones do not have a single answer. They are marked from 0 to 5.

::: exercicio 1. The invariant with undo
With the command `undo`, is the sentence "`total` is the sum of the products recorded so far" still true on every turn? Rewrite it if necessary, and say what `last` has to guarantee.

::: solucao
The sentence becomes: "`total` is the sum of the products recorded and **not removed**; and `last` is the amount of the most recent product, if it is still in the bill, or `None`".

When recording, we add the amount and store the same amount in `last`. When undoing, we subtract `last`, which is inside the sum, and store `None`. Without that `None`, two `undo` commands in a row would remove the same item twice.
:::
:::

::: exercicio 2. The free gift
Somebody replaces `if last is None` with `if not last`. In which purchase does the program start to go wrong?

::: solucao
When the last item is a free gift of 0 pence. Python treats zero as false, so `not last` is true, and the program says "nothing to undo" with an item there. `None` means "there is no item". Zero means "there is an item, and it costs nothing". Those are different pieces of information ([aula:vazio]).

```python rodar
last = 0
print(not last, last is None)
```
:::
:::

::: exercicio 3. The totals that pay more for less
With Sandra's rule, count how many totals, from 1 to 999 pence, pay more than a purchase of 1000.

::: solucao
The purchase of 1000 pays 900. Below the limit, each total pays itself. Those above 900 run from 901 to 999: there are 99.

```python rodar
print(len(range(901, 1000)))
```

`range` stops before 1000, so `len` counts from 901 to 999. Taking one from the other, $999 - 901 = 98$, forgets one of the ends. It is the most common slip in this kind of sum.
:::
:::

::: exercicio 4. In writing: repair the request
You received this message, at 10.40 at night: "hi, my program doesn't work, I've tried everything, help me?? it's urgent". Rewrite it as if it were yours. The program is the till, and the fault is the empty line. Use up to 90 words.

::: solucao
One possible answer: "Hi, Bia. My till stops when an empty line comes in. Input: `bananas;3;150`, Enter, `done`. I expected it to skip. The last line is `ValueError: not enough values to unpack (expected 3, got 1)`. I put an `if` after the `split`, and nothing changed. I would like a hint, not the code. The market is on Saturday; today I am using paper. Does tomorrow work? If not, tell me and I will look for somebody else."

**Marking, from 0 to 5.** Gives the smallest input that fails and what was expected (1). Copies the last line of the error (1). Reports one concrete attempt (1). Says what kind of help is wanted, hint or solution (1). Gives a true deadline and a way out for the reader (1). "I've tried everything", without saying what, does not count as an attempt.
:::
:::

::: exercicio 5. Out loud: "I did not understand"
Bia explains quickly and asks: "does that make sense?". You followed up to the `split` and got lost at the `int`. Three other people are listening and seem to have understood. Record or say your answer out loud, in up to 20 seconds.

::: solucao
"I followed up to the `split`: it cuts into three. I got lost at `int`. Why is it needed, if the 3 already looks like a number?"

**Marking, from 0 to 5.** Says how far you understood (1) and where you stopped (1). Asks a question that can be answered (2). Neither insults yourself ("I'm so stupid") nor accuses ("you go too fast") (1). If you want another pace, ask for it: "could you repeat that line slowly?".

What the best answer loses: for a few seconds, the others know that you did not know. It is possible that somebody there did not know either.
:::
:::

::: exercicio 6. A choice with a cost: the queue or the repair
Go back to Saturday, at 11 o'clock. Now change one fact: Sandra had said that she preferred to stay on paper, and you were the one who insisted on the program. Write what you say to her, to Nilo and to Bia, in that order, one or two sentences each. Then say what you lose.

::: solucao
One defensible answer. To Sandra: "It is a mistake in the program. We use paper until noon, and at three I will show you the repair working." To Nilo: "It was not you. Tell me later what you pressed, because that helps me to repair it." To Bia, when she finishes serving: "It failed on an empty line. I will repair it; can you look at the test at half past two, for five minutes?"

**Marking, from 0 to 5.** The queue comes before the explanation (1). Nilo's blame is removed out loud, in the same place where it appeared (1). The request to Bia has a time and a size (1). The loss is written without decoration (2).

The honest loss: Sandra gave way to your idea and came off worse, and she may say no to the next one. Whoever answers "I lose nothing" has not read the situation.
:::
:::

::: exercicio 7. Long-distance test: a request that looks technical
Sandra asks: "make the program show how many mistakes Nilo made today". What do you answer? Use up to 200 words. Include a question, an alternative and a limit.

::: solucao
A strong answer starts with the question: "what do you want to solve with that number?". If it is the slow queue, count the refused lines **by reason**: empty line, missing part, letters in place of a number. That shows what to change on the screen. If it is money that does not match, the number of typing mistakes gives no answer. You have to compare sales with the money in the box.

A limit: a count with a name on it changes what it measures. Nilo may stop using `undo` or note things on paper, and the number falls without anything getting better. He also needs to know that the count exists and what it is for.

**Marking, from 0 to 5.** Asks about the purpose before accepting or refusing (1). Offers a measure that serves it (1). Foresees what Nilo will do with the count and argues that he should know (2). Recognises that Sandra may have a serious reason and that the decision is hers (1). Refusing with "that is surveillance" and stopping there is worth at most 2: it does not solve what troubles her.
:::
:::

## A research plan that fits in one term
**Question.** Does a help request form, with the six parts in this lesson, make the answer arrive sooner and the learning last longer?

1. **Who.** Classes in a first programming course, with consent and the freedom to leave at no cost.
2. **How.** Random assignment by class. One group asks for help with the form; the other, in free text with the same number of empty boxes, so that the effort is similar.
3. **Measures.** Time to the first useful answer; how many questions had to be asked back; and a similar problem, solved alone, seven days later.
4. **Threats.** The form may scare off people who were already afraid to ask. Count **those who did not ask** as well, or the result will look better than it is. Helpers can tell the group from the shape of the text, and that cannot be hidden.

# lembrar
## Asking a machine costs less shame. What about the rest?
Many people now ask an AI assistant first. Irene Hou and colleagues heard computing students in North America in 2023: 47 in the questionnaire and 8 in interviews. For 68.1%, the tool was more convenient than the alternatives. But 51.1% disagreed that it gave better answers, and 7 of the 8 people interviewed still preferred to ask their peers [@hou2024, p. 6].

One of them said that it felt rude to ask somebody for more and more details, and that with the machine that worry went away [@hou2024, p. 4]. It is the shame of this lesson, solved by a short cut. The short cut has value. It also has three costs.

- **It needs somebody to check.** One of the people interviewed said that the tool had generated a statement that did not exist in the language [@hou2024, p. 6]. Beginners are the least likely to notice.
- **It can become executive help.** Asking for the finished code has become too quick. Ask for the hint, not the solution.
- **It does not know Sandra.** The machine can say that there is a step in the discount. Only the owner of the stall knows whether she wants the step.

The study is small and dates from 2023. The tools have changed since then, and preferences may have changed as well.

## What is firm and what is open
**Firm.** The invariant of the loop and the sums about the step and the rounding are proofs: they hold for any purchase that follows the rules. Hearing more "yes" than expected appeared in work by different groups, with small requests [@flynn2008; @zhao2022].

**Likely.** Being wrong in training and comparing with the right answer helps transfer to new tasks [@keith2008, p. 19]. Asking in order to understand goes better with learning than asking for it ready-made [@fong2023].

**Open.** Zhang and Fiorella say that we still need to know how the emotion of the person who is wrong changes what they learn [@zhang2022]. To investigate, you would have to measure the emotion **at the moment** of the mistake, not months later, and compare classes in which mistakes are treated in different ways. The largest threat: the class that welcomes mistakes usually also has a different person teaching.

We found little in Brazil. Cassia Guerreiro studied 86 Engineering students at a military institution, in the first and second years. Those in the second year tended more to **avoid** asking for help than those who had recently arrived [@guerreiro2024]. It is a small sample from a single place. Even so, it leaves a good question for you: a year from now, with more people assuming that you already know, will you keep asking?

## One step up
A **principal** looks at that Saturday and does not ask "who got it wrong?". They ask why a new program went to the market on the busiest day, with no plan for going back to paper. A **director** notices something else: if Nilo had been afraid to speak, the fault would only have appeared in the month's accounts. To them, how readily the newest person says "it went wrong" is information about the company's risk.

Both readings return with theory and criticism in [aula:segpsico], and the art of saying "I do not know" in a difficult conversation is in [aula:naosei].

## To take with you on Monday
1. Before programming, write down who asked, who uses it and who reviews it. One line each.
2. When you find a strange case, show it to the person who asked. Do not set other people's prices.
3. Stop trying when the new ideas run out.
4. Ask with the input that fails, what you expected, what came, what you tried and the kind of help.
5. Say how far you understood.
6. Own the mistake in the same place where the blame landed.
7. Report how it ended and who helped.
