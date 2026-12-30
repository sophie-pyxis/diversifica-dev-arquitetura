# ideia
## The difference between calling and notifying is a number: how much delay you tolerate
The first pass split the steps with a yes or a no: "can the person go on without this answer?". It is a good question to start with, and it hides a quantity. The ticket email can arrive a minute later. Can it arrive an hour later? And on the night of the show, with the person at the door?

Hardly any step is free for ever. What changes from one to the next is the time limit.

::: definicao Dependence in time and tolerance, in this lesson
Operation $A$, started at instant $t$, **depends on $B$ in time with tolerance $D$** when it ends well only if $B$ does its part at some moment between $t$ and $t + D$.

- $D$ close to zero: $A$ is a **call**. Both must be up together.
- $D$ finite: $A$ is a **notice with a time limit**. The two can miss each other, up to a point.
- $D$ without limit: $A$ does not depend on $B$. If $B$ never acts, nobody has anything to complain about.
:::

The definition belongs to this lesson. It is useful for two things. First, it takes the discussion away from taste: "I would use an event here" becomes "how much delay can this step bear, and who said so?". Second, it shows that the third case is rare. A notice that nobody would miss is a notice that may not need to exist.

```svg alt="Tolerance ruler: booking the seat tolerates one second and is a call; the ticket by email tolerates minutes and the points tolerate days, and both are notices with a time limit" legenda="From left to right, the delay each step can bear grows. The scale is illustrative. None of the three reaches the right-hand side, where delay would have no limit."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">how much delay the step tolerates</text><path d="M22 130H378" stroke="#a9b7c6" stroke-width="4"/><path d="M388 130L376 123V137z" fill="#a9b7c6"/><circle cx="48" cy="130" r="10" fill="#6aaeff"/><path d="M48 118V94" stroke="#6aaeff" stroke-width="2"/><text x="48" y="84" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">book seat</text><text x="48" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">1 s</text><circle cx="170" cy="130" r="10" fill="#facc15"/><path d="M170 118V94" stroke="#facc15" stroke-width="2"/><text x="170" y="84" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ticket</text><text x="170" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">1 hour</text><circle cx="280" cy="130" r="10" fill="#34d399"/><path d="M280 118V94" stroke="#34d399" stroke-width="2"/><text x="280" y="84" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">points</text><text x="280" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">3 days</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M22 130H376"/></circle><rect x="14" y="186" width="82" height="34" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="55" y="208" font-size="15" text-anchor="middle" fill="#6aaeff">call</text><rect x="106" y="186" width="214" height="34" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="213" y="208" font-size="15" text-anchor="middle" fill="#facc15">notice with a limit</text><text x="358" y="202" font-size="15" text-anchor="middle" fill="#a9b7c6">no</text><text x="358" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">limit</text></svg>
```

## "Decoupled" answers three questions, and only one is about time
Patrick Eugster, Pascal Felber, Rachid Guerraoui and Anne-Marie Kermarrec put this conversation in order in 2003. For them, what unites the many variants of publish and subscribe is separating the parties along three dimensions: **time**, **space** and **synchronisation** [@eugster2003]. In theatre terms:

1. **Time.** Do the website and the points service need to be up at the same moment?
2. **Space.** Does the website need to know who will receive the notice, and where that party lives?
3. **Synchronisation.** Does the website's program stand still while it waits?

Lachlan Aldred and colleagues returned to the subject in 2009 with a complaint that still holds: terms such as "synchronous", "asynchronous" and "blocking" are used with varied meanings, and there was no formal framework to avoid the confusion when talking about architectural requirements [@aldred2009]. They too arrive at three dimensions, and define them formally.

The three combine. A program can fire off a call, do something else and collect the answer later: it is free in synchronisation and **tied in time**, because the other side had to be up. The lesson [aula:assincc4] shows how this double meaning of "asynchronous" spoils a drawing. What matters here is the decision: anyone choosing "asynchronous" in order to survive a neighbour's outage needs to check that they bought the right dimension. `async` in a programming language frees the processor. It does not free the purchase.

Gregor Hohpe, co-author of the book on integration patterns, sets another limit on the enthusiasm. He compares remote calls, point-to-point messages and publishing with subscription, and concludes that the level of coupling of message-based solutions is the same along most dimensions. **Time** is one of those that change: in a call, the slowness and the outage of whoever answers pass to whoever asked; in a one-way message, they do not [@hohpe2024a]. The data format still ties both sides together. A queue does not solve a field that changed its name.

In the book, he and Bobby Woolf already measured coupling by the **assumptions** one side makes about the other. The more assumptions, the more efficient the conversation, and the less it withstands interruption or change [@hohpewoolf2003, p. 10]. Notice that this ruler grants a gain to those who couple. The same book says it considers messaging, in general, the best way to integrate applications, and reminds you that it is a book about messaging [@hohpewoolf2003, p. 55]. Read the advice with that caveat, which is the authors' own.

## Loose does not mean loose from everything
The phrase "loosely coupled system" circulated in studies of organisations before it became software advice. James Orton and Karl Weick reviewed that literature in 1990 and pointed to a bad habit: authors slide from a two-sided reading to a one-sided one, and the concept loses its power to explain [@orton1990].

The habit repeats itself on our whiteboards. "Low coupling" becomes a synonym for "one does not know about the other", and the other half vanishes: the parts still **respond** to each other. A points service that ignores sales for three weeks is very decoupled from the theatre. It is also broken. This reading belongs to the lesson, inspired by the two authors' criticism: a good boundary has both halves written down, what each side may do alone and how soon it must react.

## The discussion is more than forty years old, and was once declared closed
In 1979, Hugh Lauer and Roger Needham split operating systems into two groups: message-oriented ones, with few processes that exchange notes, and procedure-oriented ones, with many small processes and shared data. They showed that the two are **duals**: each construction in one has a direct counterpart in the other. The conclusion was that neither is preferable in itself, and that the choice depends on the machine being built upon, and not on the application to be served [@lauer1979].

The closure did not last. Rob von Behren, Jeremy Condit and Eric Brewer reopened the matter in 2003, arguing that the call style reaches the same performance as the event style in highly concurrent servers, and that the advantages credited to events came from poor implementations of the other side [@vonbehren2003, p. 19 and 20]. A year earlier, Atul Adya and colleagues had shown that the debate merged two independent choices. One is how tasks share the processor. The other is who keeps the place where a task stopped [@adya2002, p. 2 and 3].

The second choice is the one that hurts. When a function starts waiting for something by hand, it has to be split in two, before and after the wait. So does the function that called it, and the one that called that. The authors gave the effect a name that recalls cloth being torn [@adya2002, p. 5 and 6]. A purchase that turns into three notices suffers the same tear at company scale: the story that was on one page is now in three services, and nobody keeps the "where was I".

If the two styles are duals, why does this lesson exist? Because the duality was shown **inside one machine**, where the two parts switch on and off together. Between services, one part can die while the other lives on. There the styles stop mirroring each other: one turns the neighbour's outage into an error now, the other turns it into a delay later. That separation is this lesson's inference, and the next two parts put it into numbers.

## The third form was born to join the two
In 1988 Barbara Liskov and Liuba Shrira proposed a data type called a **promise**. The caller goes on working and at once receives an object that will later be exchanged for the result. The detail that tends to be forgotten is what is inside: the object delivers the result **or the exception** the request raised [@liskov1988, p. 260 and 262]. The authors note that the languages they knew did not carry the exception back to those who needed to know [@liskov1988, p. 264].

Keep that idea. The receipt with an address in this lesson's challenge, code 202, is Liskov and Shrira's promise between companies. And the commonest flaw in that receipt is the very one they set out to avoid: it tells you when the work is ready and falls silent when it fails.

## The Civil Code had already separated the present from the absent
The distinction is older than the computer, and the law had to settle it. What is an offer worth when the person receiving it is not in front of you?

Brazil's Civil Code answers with three time limits. Made **without a deadline to a person who is present**, an offer stops binding if it is not accepted immediately. Someone contracting by telephone counts as present. Made **without a deadline to a person who is absent**, it binds until enough time has passed for the answer to arrive. Made **with a deadline**, it binds until that deadline [@codigocivil2002, art. 428].

Notice the criterion. The telephone puts two distant people in the category of those present, and a letter does not. What defines presence is not distance: it is the possibility of answering **now**. These are the three cases of our definition, with $D$ close to zero, $D$ "reasonable" and $D$ agreed.

The law also had to say when the deal is closed, if one party has accepted and the other does not yet know. Between absent parties, the general rule is that the contract is complete when the acceptance is **sent**, with exceptions. One of them is when the offering party undertook to wait for the answer [@codigocivil2002, art. 434]. Anyone designing events takes the same decision, almost always without noticing: does the sale exist when the notice leaves, when it arrives or when somebody handles it? Choose one and write it down. Online purchases have rules of their own, and fitting your case to them is work for a lawyer. What we borrow here is the question.

## Neighbours that share the subject
**[aula:fila]** teaches how to take slow work out of the response. **[aula:eventos]** separates the kinds of event. **[aula:polling]** compares ways of learning that something changed. **[aula:outbox]** deals with saving the fact and the notice together, and **[aula:duplaescrita]** proves why that is needed.

On the failure side, **[aula:falhaparcial]** deals with the answer that never came, **[aula:timeout]** with the deadline, **[aula:retry]** with the new attempt and **[aula:idem]** with the repeated request. **[aula:sagatempo]** decides who leads a whole sequence.

This lesson keeps the choice that comes before all of them: for this step, with this tolerance and these people waiting, call or notify?

# imagine
## The bell does not keep the sound
The bakery gets the essential right. At the counter, two people spend the same minute. With the bell, each spends their own.

**Where it misleads.** Anyone who arrives after the bell does not hear it. The sound passes and does not stay. A notice through a queue is different: it waits for whoever was out. The more faithful picture is the bell **plus** a chalkboard saying "bread out at 4.10pm". The bell calls those nearby; the board serves the person who was in the shower. Systems with a bell and no board lose notices when the reader goes down, and teams tend to find out on the day of the outage.

**What it hides.** The board gets old. At 7pm, "bread out at 4.10pm" is still true and no longer helps. Somebody has to wipe it off. The tolerance in the definition lives there: a notice kept past its limit is rubbish that looks like information.

**Who is missing.** The scene has a baker and customers, and lacks whoever answers for the queue. If the bread burns, does the baker ring the bell again? Cross out the board? Go to those who have already paid? At the counter, bad news has an obvious destination, because the person is in front of you. With the bell, bad news needs a path designed on purpose.

# preveja
## "With a queue, everything is more available": one experiment measured it, and its sums do not add up
The most popular prediction on this subject is that swapping calls for messages raises availability. Benyamin Shafabakhsh, Robert Lagerström and Simon Hacks tested it in 2020 with five services of a fictional shop, comparing two forms of call (REST and gRPC) with a queue (RabbitMQ). They concluded that the asynchronous form offers higher availability [@shafabakhsh2020, p. 59 and 61].

Their sum is worth redoing. The paper defines availability as the mean time to failure divided by that time plus the mean time to recovery. In the first test, with 200 simultaneous users, the queue held for about 7 minutes and took about 30 seconds to come back. gRPC held for about 5 minutes and came back in about 20 seconds [@shafabakhsh2020, p. 59].

$$ \frac{420}{420 + 30} \approx 93.3\% \qquad\qquad \frac{300}{300 + 20} \approx 93.8\% $$

By the paper's own formula, and with the rounded numbers in its text, the call draws or wins. The queue **took longer to fall** and also **took longer to return**, because it had one more piece to restart. The sum is this lesson's, and the original gives the times as "about", so it does not reverse the result. It shows that the result has not been demonstrated.

There is a bigger problem, which the authors acknowledge. The page in the test waits for the answers of all the services, with or without a queue. They themselves say that in this scenario the synchronous form may be more suitable [@shafabakhsh2020, p. 60]. A queue between two parties that go on waiting for each other adds one piece and removes no dependency.

## "Asynchronous is faster"
The same experiment helps to correct the second prediction. With 50 users, gRPC served 147 requests **more** than the queue in three minutes. With four times as many users, the queue moved ahead: 4,480 requests against 4,348 for gRPC, a 3% difference [@shafabakhsh2020, p. 58].

These are three small machines, one configuration of each technology and one reported run per case. The pattern, though, fits what theory expects: the queue charges a toll when there is slack and pays back stability when there is none. Anyone proposing events "to make it fast" in a system with slack will deliver something slightly slower and much harder to follow.

Two confusions feed the guess. The first mistakes **parallel** for asynchronous. Hohpe and Woolf compare asking one supplier at a time with asking all of them together, call the first way synchronous and the second asynchronous, and estimate a gain of almost $n$ times with $n$ similar suppliers [@hohpewoolf2003, p. 364-365]. The gain comes from the parallelism. If the theatre's site asks three partner box offices, at 200 ms each, one after another takes 600 ms; the three together, close to 200. Ordinary calls can do that too: Kleppmann mentions promises as a means of asking several services in parallel and combining the results [@kleppmann2017, p. 135].

The second mistakes **answering soon** for finishing soon. Richards and Ford keep the two apart: accepting the request in milliseconds improves the wait of whoever is at the screen and doesn't shorten the work [@richardsford2020, p. 196-197]. The price comes later, when the accepted request is refused and you have to find the person to tell them.

## What is really known is less than what is repeated
Işıl Karabey Aksakalli and colleagues searched the literature on communication in microservices and kept 38 studies. Of these, 24 were case studies and **three** were experiments [@aksakalli2021, p. 8]. The most cited patterns were synchronous communication and publish and subscribe, and the authors warn that neither can be declared the most popular: the choice changes with the need [@aksakalli2021, p. 15].

Muhammad Waseem and colleagues built a decision model and took it to practitioners. In it, asynchronous messaging favours scale and coupling, and gets in the way of testing and debugging; synchronous messaging answers sooner [@waseem2022, communication model]. It is the organised opinion of experienced people. It is useful, and it is opinion.

That is why this lesson will not say that "studies show" events are better. In this search we did not find a study of production systems that isolates the effect of the choice. We found sums you can redo, incident reports with numbers, and research on those who wait. That is what we decide with.

## The costliest guess: "if it fails, we will see it"
In a call, the failure appears on somebody's screen. Many people carry that expectation over to notices. Xiang Zhou and colleagues interviewed 16 practitioners and gathered 22 fault cases in microservice systems. The first on the list is a message displayed in the wrong order, because the asynchronous sending did not control the sequence. Finding the cause took **seven days** [@zhou2021, p. 4 and 5].

Look at the symptom. The messages were arriving, only swapped. There was no error to read, there was an odd-looking screen. That is the guess to correct: a notice can fail without producing anything that looks like a failure.

# rodar
## Multiplying is almost the worst case, and that is good news
The first pass multiplied 99.9%, 99% and 98% and reached 96.9%. It also warned that the sum holds when failures are independent. And when they are not? The honest answer is not a number. It is a band, and it can be proved.

::: teorema Band for a series of calls
A purchase succeeds only if steps $1, \dots, n$ succeed, and step $i$ works for a share $a_i$ of the time. Whatever the dependence between the failures,
$$ 1 - \sum_{i=1}^{n} (1 - a_i) \;\le\; \Pr[\text{all work}] \;\le\; \min_i a_i . $$
If, moreover, the only link between the failures is a common cause that makes every step better or worse in the same direction, then $\Pr[\text{all work}] \ge \prod_i a_i$.
:::

::: demonstracao
**Upper limit.** If all work, step $i$ works. So the chance of all working is no more than $a_i$, for each $i$, and no more than the smallest of them.

**Lower limit.** The purchase fails when at least one step fails. The chance of a union is no more than the sum of the chances: $\Pr[\text{some fail}] \le \sum_i (1 - a_i)$. Subtract from 1.

**Common cause.** Let $Z$ be the state of whatever is shared, such as the network, and $p_i(z)$ the chance that step $i$ works when $Z = z$, with every $p_i$ increasing in $z$. Given $Z$, the steps are independent, so $\Pr[\text{all}] = E[\prod_i p_i(Z)]$. Take two increasing, non-negative functions $f$ and $g$, and an independent copy $Z'$ of $Z$. The product $(f(Z) - f(Z'))(g(Z) - g(Z'))$ is never negative, because both factors have the same sign. Its mean is $2E[fg] - 2E[f]E[g]$, so $E[fg] \ge E[f]E[g]$. The product of increasing, non-negative functions is also increasing, so the step repeats $n - 1$ times and gives $E[\prod_i p_i] \ge \prod_i E[p_i] = \prod_i a_i$.
:::

The second part is a special case of the notion of **associated** variables, studied by James Esary, Frank Proschan and David Walkup in 1967 with applications to reliability [@esary1967]. The proof above is this lesson's.

```python rodar
from math import prod


def band(shares):
    worst = max(0, 1 - sum(1 - a for a in shares))
    return worst, prod(shares), min(shares)


cases = {
    "theatre": [0.999, 0.99, 0.98],
    "ten at 99.9%": [0.999] * 10,
    "three at 70%": [0.70] * 3,
}
print("case          | worst | product | best")
for name, shares in cases.items():
    a, b, c = band(shares)
    print(f"{name:<13} | {a:.1%} | {b:.1%}   | {c:.1%}")
```

Read the first row. At the theatre, the product and the worst case are **equal** to one decimal place. That happens whenever the shares are high: multiplying amounts to adding up the unavailabilities. You can do it in your head. One step fails 0.1% of the time, another 1%, another 2%; the purchase fails about 3.1%.

The last row shows when the shortcut breaks. With low shares, the product sits far from both ends and dependence decides almost everything.

The common-cause case turns an intuition round. Putting the three services on the same network seems to make the purchase worse. For a chain of calls, with each $a_i$ held fixed, failing **together** is better than failing at different times: there are fewer bad minutes in all. What a common cause does spoil is **redundancy**, where you want one copy to be up when the other goes down.

## Whoever counts dependencies must count each one only once
Ben Treynor, Mike Dahlin, Vivek Rau and Betsy Beyer, of Google, describe the same sum from the point of view of someone with a target. A service that promises 99.99% may be out for 53 minutes a year. If it has five critical dependencies at 99.999%, they use up 26 of those minutes, and 27 remain for its own defects [@treynor2017, p. 54]. Hence the company's rule of thumb: a critical dependency should have one more nine than the service that uses it [@treynor2017, p. 52].

Two cautions in the article are seldom repeated. The first: a dependency that appears three times in the tree counts **once**, because its outage is a single outage [@treynor2017, p. 56 and 57]. The second is the advice behind this lesson: design dependencies to be asynchronous where possible, so that they do not become critical **by accident** [@treynor2017, p. 62].

"By accident" is the right expression. At the theatre, nobody decided that points were essential for selling. Somebody wrote the call on the next line.

## A queue swaps an outage for a delay, and the exchange rate has a formula
The other side's sum is still missing. When the notices go to a queue and the reader stops, nobody loses their purchase. The notices pile up. When the reader returns, it has to serve those arriving and those that were waiting. How long does the hangover last?

Take constant arrivals of $\lambda$ notices a minute, a reader that serves up to $\mu$ a minute, in order of arrival, and an outage of $d$ minutes. Call $\rho = \lambda/\mu$ the share of capacity used on an ordinary day.

::: teorema What an outage becomes once it has gone through the queue
If $\rho < 1$ and the queue was empty, then:

1. the queue is empty again at instant $T = d/(1 - \rho)$, counted from the start of the outage;
2. $\lambda d/(1 - \rho)$ notices are late, with a mean delay of $d/2$ and a maximum of $d$;
3. exactly $\lambda (d - D)/(1 - \rho)$ notices pass the tolerance $D < d$.

So the queue leaves **fewer** people past the limit than a call, which would fail $\lambda d$ times, if and only if
$$ D > \rho\, d . $$
:::

::: demonstracao
By instant $T$, $\lambda T$ notices have arrived, and the reader has served $\mu (T - d)$, working without a pause since its return. The queue empties when the two are equal: $\lambda T = \mu(T - d)$, which gives $T = \mu d/(\mu - \lambda) = d/(1 - \rho)$.

A notice arriving at instant $s \le T$ has $\lambda s$ ahead of it. It is served at $d + \lambda s/\mu$, and waits
$$ w(s) = d + \rho s - s = d - (1 - \rho)s . $$
The wait starts at $d$, falls in a straight line and reaches zero at $T$. The mean of a straight line between $d$ and $0$ is $d/2$, and the number of late ones is $\lambda T$.

The wait exceeds $D$ while $s < (d - D)/(1 - \rho)$, which gives $\lambda (d - D)/(1 - \rho)$ notices. That number is below $\lambda d$ when $d - D < d - \rho d$, that is, $D > \rho d$.
:::

The model treats notices as a fluid, with no randomness. Check it with a queue counted notice by notice. The theatre sells 6 tickets a minute, the email service sends up to 10, and it stopped for 30 minutes. Invented numbers.

```python rodar
ARRIVE, SERVE, OUTAGE = 6, 10, 30  # per minute; minutes


def waits(expiry=None):
    """Minutes each notice waits; None = discarded."""
    end, out = OUTAGE, []
    for i in range(ARRIVE * 120):
        arrived = i / ARRIVE
        starts = max(end, arrived)
        if expiry and starts - arrived > expiry:
            out.append(None)
            continue
        end = starts + 1 / SERVE
        out.append(starts - arrived)
    return out


def summary():
    queue = waits()
    late = [w for w in queue if w > 0.2]
    print("sales during the outage:", ARRIVE * OUTAGE)
    print("late notices:", round(len(late), -1))
    print("mean delay:", round(sum(late) / len(late)), "min")
    print("allows | past the limit | past it, with expiry")
    for d in (5, 10, 18, 20, 25):
        past = sum(w > d for w in queue)
        gone = sum(w is None for w in waits(d))
        print(f"{d:>2} min | {past:>14} | {gone:>8}")


summary()
```

The outage caught 180 sales. The queue delivered **450** late notices. The extra 270 belong to people who bought after the repair and stood behind those already waiting. With $\rho = 0.6$ and $d = 30$, the turning point is at 18 minutes, and the table shows it: with a tolerance of 18 there are 181 past the limit, practically the 180 a call would have refused.

```svg alt="Triangle of waiting: whoever buys at the start of the outage waits 30 minutes, the wait falls in a straight line and reaches zero at 75 minutes; the 10-minute tolerance line cuts the triangle at 50 minutes" legenda="Across, the time of the purchase. Up, how long the email took. The outage ends at 30 minutes and the delay ends only at 75. Everything above the yellow line passed the limit."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">minutes the email waits</text><rect x="52" y="56" width="120" height="150" fill="#fb8b8b" opacity=".16"/><path d="M52 56L352 206H52z" fill="#6aaeff" opacity=".35"/><path d="M52 56L252 156H52z" fill="#fb8b8b" opacity=".55"/><path d="M52 40V206H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 56L352 206" stroke="#6aaeff" stroke-width="3.5"/><path d="M52 156H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="384" y="148" font-size="15" text-anchor="end" fill="#facc15">tolerates 10</text><text x="44" y="62" font-size="15" text-anchor="end" fill="#a9b7c6">30</text><text x="44" y="161" font-size="15" text-anchor="end" fill="#facc15">10</text><text x="44" y="211" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M172 206v7" stroke="#a9b7c6" stroke-width="2"/><text x="172" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><path d="M252 206v7" stroke="#a9b7c6" stroke-width="2"/><text x="252" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><path d="M352 206v7" stroke="#a9b7c6" stroke-width="2"/><text x="352" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">75</text><text x="56" y="230" font-size="15" text-anchor="start" fill="#a9b7c6">0</text><text x="180" y="71" font-size="15" text-anchor="start" fill="#fb8b8b">outage ends</text><text x="60" y="133.5" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">too late</text><text x="60" y="189" font-size="15" text-anchor="start" fill="#e6edf3">late, still useful</text><text x="216" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">minute of purchase</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M52 56L352 206"/></circle></svg>
```

Three consequences change the meeting.

**Slack buys more than the queue does.** The hangover lasts $d/(1-\rho)$. A reader used at 60% takes 75 minutes to erase a half-hour outage. Used at 90%, it would take 300 minutes, five hours. Anyone who adopts events and sizes the reader "for the average" has bought a queue that never recovers in time.

**A short tolerance makes the queue worse than the call.** If the ticket has to arrive in 5 minutes, the queue leaves 376 people past the limit and the call would refuse 180. The two failures are not equal: the person refused knows at once and can try another way; the one kept waiting has paid and does not know. Sometimes that makes the comparison even worse for the queue.

**A notice needs an expiry time.** Look at the last column of the table.

::: teorema With an expiry time, the queue never loses to the call
If the reader discards every notice that has already waited longer than $D$, with $0 \le D < d$, then exactly $\lambda(d - D)$ notices are discarded and none of those served passes the limit.
:::

::: demonstracao
On return, at $d$, the notices that arrived before $d - D$ have already expired: there are $\lambda(d - D)$ of them, and they leave without occupying the reader. The first valid one arrived at $d - D$ and is served at $d$, with a wait of $D$. A notice arriving at $s \ge d - D$ has $\lambda(s - d + D)$ valid ones ahead and waits
$$ d + \rho\,(s - d + D) - s = D - (1 - \rho)(s - d + D) \le D . $$
None expires after the return.
:::

As $\lambda(d - D) \le \lambda d$, a queue with an expiry time never leaves more people past the limit than the call. The fix costs one line of configuration and **one obligation**: somebody has to tell the people whose notice was discarded (120 at the theatre, with a tolerance of 10 minutes) that their email will not be sent, and offer another way. Discarding in silence turns the theorem into an excuse. Hohpe lists expiry among the three ways to control a queue, next to refusing what arrives and asking the sender to slow down [@hohpe2024b]. The lesson [aula:pressao] deals with the other two.

## One outage is an example; a year of outages is a decision
The turning point at $\rho d$ asks you to know how long the outage will last. Nobody knows. The history, though, tends to show many short outages and a few long ones. A simple model for that is the exponential duration, in which the chance of the outage ending in the next minute is always the same.

::: teorema Turning point with outages of uncertain length
If the length of outages is exponential with mean $m$, and they are rare enough for one not to meet the hangover of another, then, per outage, the call refuses $\lambda m$ requests on average and the queue leaves past the limit
$$ \frac{\lambda\, m\, e^{-D/m}}{1 - \rho} . $$
The queue wins if and only if $D > m \ln \dfrac{1}{1 - \rho}$.
:::

::: demonstracao
By the previous theorem, an outage of length $d$ leaves $\lambda (d - D)^+/(1 - \rho)$ notices past the limit, where $(x)^+$ is $x$ when positive and zero otherwise. The mean of $(d - D)^+$ is the chance that $d$ exceeds $D$, which is $e^{-D/m}$, times the mean excess, which for the exponential is $m$ again. The call refuses $\lambda d$, on average $\lambda m$. Compare: $e^{-D/m} < 1 - \rho$, and take logarithms.
:::

```python rodar
from math import exp, log

MEAN = 30  # mean length of an outage, in minutes


def past(tolerates, load):
    """Past the limit in the queue, per refusal a call makes."""
    return exp(-tolerates / MEAN) / (1 - load)


print("load | allows 10 | allows 30 | allows 60 | turn")
for load in (0.3, 0.6, 0.8, 0.9):
    row = [f"{past(d, load):>9.2f}" for d in (10, 30, 60)]
    turn = MEAN * log(1 / (1 - load))
    print(f"{load:>4.0%} | {' | '.join(row)} | {turn:.0f} min")
```

Each cell is a ratio: below 1, the queue lets down fewer people than the call. Read along a row. With the reader at 30%, a 10-minute tolerance almost draws. At 90%, not even an hour of tolerance is enough: the turning point rises to 69 minutes, more than twice the mean outage.

Compare the two turning points for the theatre, at 60% use. With outages of exactly 30 minutes, it was 18. With outages of 30 minutes **on average**, it is 27. Uncertainty about the length makes the promise dearer, because long outages weigh more than short ones relieve. If your history has outages even more uneven than the exponential assumes, the turning point may be higher than the table's. Use the durations you have: add up $(d - D)^+$ for each recorded outage, divide by $1 - \rho$ and compare with the sum of the durations.

## The theatre's year, with both sums on the same page
Put the pieces together. Email works 99% of the time. Suppose the remaining 1% comes in outages of 30 minutes on average, and that the reader works at 60%.

**Calling everything**, one purchase in every hundred is refused because of email and two because of points. With the booking, that makes 3.1%.

**Notifying both**, no purchase is refused because of them. Of the emails, 1% times 0.34 pass the one-hour tolerance, which gives 0.34%. Of the points, with three days of tolerance, practically none. Refused purchases fall to 0.1%.

The honest sentence for the board has two halves: "we stop losing three sales in every hundred, and three or four tickets in every thousand will arrive too late". The second half is the one that tends to vanish from the presentation. Without it, the first customer at the theatre door with no ticket becomes a surprise, when it was a sum.

And it brings the task with it. That 0.34% needs a second path. A ticket visible in the person's account from the moment of purchase knocks the problem down without touching the queue.

::: limite What the sum leaves out
Constant arrivals, outages that do not meet, a single reader, order of arrival. In real life the peak comes together with the outage, and the return tends to be accompanied by repeats, which raise $\lambda$ at the very time capacity is short. The model also assumes that **the queue** stayed up. "Break it on purpose" shows what happens when it does not.
:::

# linhas
## Line 9 decides on its own, and deserves four questions
The program settles everything with `if plan == "call everything" or decides`. The word `decides` arrived ready-made. Where does it come from?

| Question | If the answer is yes | Example at the theatre |
|---|---|---|
| Does this step's answer change what the person reads **now**? | Call | Is seat 14 free? |
| Does this step use up something that exists only once? | Call, or reserve with a time limit | The seat |
| Would undoing it later hurt somebody? | Call, even if it is slow | Charging the card twice |
| Would anyone miss it if the step never happened? | Notify, with a time limit and an owner | The email and the points |

The second row has a history. In 2009 Pat Helland and Dave Campbell described the **seat reservation**. Buying a seat online hands control to a person the system does not know and who may vanish halfway through. The answer the industry found uses three states: available, purchase pending with an owner, purchased. The pending state lasts minutes and then expires [@helland2009, p. 10].

Look closely at what that design does. It splits one step into two: a short call, which secures the seat, and a long, loose wait, which ends by itself. The question "call or notify?" received the answer "call the piece that must not go wrong". Many stuck discussions are settled this way, by finding the piece.

## When nobody can state the tolerance
Ask "how much delay can this notice bear?" and the answer tends to be "as little as possible". That is not a number, it is a worry. Three questions pull the number out.

**What is the next commitment that uses this notice?** The ticket is used at the theatre entrance. The instructions for a medical test, at dinner time. The tolerance is the time until that commitment, minus what the person needs in order to react if something goes wrong. A show at 8pm, with half an hour of travel and half an hour to solve a problem at the box office, gives a limit of 7pm, and not 8pm.

**When did people start asking, last time?** The support history keeps the time of the purchase and the time of the phone call. The minute at which the calls rise is a better measure than the opinion of the room.

**What would we do differently if it arrived an hour later?** If the answer is "nothing", the tolerance is more than an hour, and the team can stop discussing seconds.

The three may disagree. Support says 10 minutes, the next commitment says 6 hours. Both answers are right and speak of different things: after 10 minutes the person is **anxious**, after 6 hours the person is **harmed**. The first is treated with a better receipt. The second, with slack and an expiry time. Write both numbers down. Designing the whole system around the anxiety is expensive, and answering the anxiety with "it is within the time limit" is a way to lose people.

A caution about chained notices. If the email depends on a file that another reader produces from another notice, the two share the **same** tolerance. One hour in total is not one hour each. The lesson [aula:sagatempo] shows how to divide a deadline among stages without wasting it.

## Confirm now or wait: the choice has a turning point
Suppose that confirming the purchase at once, before the booking service answers, keeps some people from leaving. In exchange, the seat had sometimes already gone, and somebody has to apologise. Is it worth it?

Helland and Campbell treat this as a business rule, and not as technology. Every answer given before knowing is a guess. Whoever guesses needs a plan for apologising. It is possible never to apologise, at the price of declining business you would have liked [@helland2009, p. 9]. The wording asks for a sum.

::: teorema The price of haste
Let $V$ be the margin on a sale, $A$ the cost of undoing it with an apology, $r$ the chance that the step refuses later, and $q$ the share of people who leave if they have to wait. Confirming at once yields more than waiting when
$$ q\,(1 - r)\,V > r\,A, \qquad\text{that is,}\qquad r < r^* = \frac{qV}{qV + A} . $$
:::

::: demonstracao
Confirming at once, a good sale yields $V$ and a refused one costs $A$: the mean is $(1 - r)V - rA$. Waiting, only $1 - q$ of the people stay, and a refusal costs no apology: $(1 - q)(1 - r)V$. The difference between the two is $q(1 - r)V - rA$. It is positive when $qV > r(qV + A)$.
:::

```python rodar
margin, apology, leaves = 30, 90, 0.04


def gain(refusal):
    now = (1 - refusal) * margin - refusal * apology
    wait = (1 - leaves) * (1 - refusal) * margin
    return now, wait


print("refused later | confirm now | wait")
for refusal in (0.002, 0.010, 0.013, 0.020, 0.100):
    now, wait = gain(refusal)
    m = "now" if now > wait else "wait"
    print(f"{refusal:>12.1%} | {now:>11.2f} | {wait:.2f} {m}")
turn = leaves * margin / (leaves * margin + apology)
print(f"turning point: {turn:.2%}")
```

With these invented numbers, one refusal in every hundred sales still justifies confirming at once. Two in every hundred do not. The turning point, 1.32%, comes more from the size of the apology than from the length of the wait.

Three warnings about using it. The chance $r$ is not fixed: with an empty house it is almost zero, and for the last ten seats it shoots up. A system can confirm at once at the start of the sale and switch to waiting at the end. The cost $A$ is what teams underestimate most, because it includes the person who travelled to see the show. And the sum speaks of the **house's** gain. When the harm falls on someone who had no part in the choice, it authorises nothing.

## Three verbs the screen confuses
The theatre's mistake, in the first pass, was to say "confirmed" when the truth was "received". There are three different facts, and each has an owner.

1. **Received.** The request is saved and will not be lost. The one who says so is the front door.
2. **Decided.** The seat is yours, or it is not. The one who says so is the booking service.
3. **Finished.** The ticket is in your inbox. The one who says so is the sending service.

HTTP already comes with the first verb. The standard describes code 202 as intentionally noncommittal: the request was accepted and may end up not being fulfilled. The text adds that the protocol has no way to send a status code again later [@rfc9110, section 15.3.3]. The second and third verbs need another path, and that path is part of your design.

Brazilian law separates the same facts. The decree on electronic commerce requires sellers to **confirm receipt immediately** when an offer is accepted and, right after contracting, to make the contract available [@decreto7962, art. 4, III and IV]. These are two duties, and the first is about receipt. The decree on customer service, from October 2026, goes further. It guarantees the right to follow every request through a record that generates a reference number, forbids requiring the person to start the contact again, and allows up to seven calendar days to answer whatever is not urgent [@decreto13135, art. 7, 18 and 21]. A reference number that can be looked up in several channels, with a time limit, is a 202 done well. The decree applies to the sectors it defines; confirm with your legal team whether yours is one of them.

```svg alt="Timeline with three facts: received in one second, decided in minutes, finished within an hour; under each, the sentence the screen may say" legenda="Each dot is a new fact, stated by a different service. The screen may only use the sentence for the last fact that has already happened. The dashed bar is the stretch in which the person waits with no guarantee."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M66 92H200" stroke="#facc15" stroke-width="5" stroke-dasharray="6 5"/><path d="M200 92H334" stroke="#a9b7c6" stroke-width="5"/><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M66 92H334"/></circle><circle cx="66" cy="92" r="13" fill="#6aaeff"/><text x="66" y="36" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Received</text><text x="66" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">1 second</text><rect x="7" y="126" width="118" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">“it is</text><text x="66" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">saved”</text><circle cx="200" cy="92" r="13" fill="#34d399"/><text x="200" y="36" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">Decided</text><text x="200" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">minutes</text><rect x="141" y="126" width="118" height="62" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">“seat 14</text><text x="200" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">is yours”</text><circle cx="334" cy="92" r="13" fill="#c084fc"/><text x="334" y="36" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">Finished</text><text x="334" y="58" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 1 hour</text><rect x="275" y="126" width="118" height="62" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="334" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">“it is in</text><text x="334" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">your inbox”</text><text x="200" y="216" font-size="15" text-anchor="middle" fill="#facc15">dashed: waiting with no guarantee</text></svg>
```

What should the receipt say? Microsoft's architecture guide, read on 29 December 2026, suggests an address to check, an interval before asking again, a status with agreed names, the time of acceptance and the time of the last change [@azure2026]. The last is the most useful and the most forgotten. It is what separates "still working" from "stopped since 2.02pm". The guide also says to check the request **before** accepting it. A 202 for a malformed request promises work that will never exist.

## Calling up to a point, and then turning into a receipt
Between the call and the notice there is a form that changes its mind halfway. The caller says how long it is willing to wait. If the work finishes sooner, the answer arrives ready. If not, a receipt arrives.

HTTP has had this standardised since 2014. An optional header lets you say "I prefer an asynchronous answer" and "I will wait up to 10 seconds" in the same request; past the limit, the server may return the 202 [@rfc7240, sections 2.1, 4.1 and 4.3]. It is a preference, and not an order: the server may ignore it, and the caller has to be ready for both endings.

The form suits tasks of uneven length. A report that nearly always comes out in 3 seconds, and sometimes in 3 minutes, serves the majority well without leaving the minority in front of a frozen screen. The cost is writing and testing **two** paths. The rare one will be the least tested and the one that shows up on the worst day. If the team cannot maintain both, choose the receipt always and let the screen fetch the result quickly.

Some people also reverse the direction. Instead of the website notifying, the points service asks every minute: "which sales have there been since the last one I saw?". There is no new queue to watch, because the list of sales itself keeps what is missing. Whoever was out comes back and carries on from where they stopped. The tolerance becomes the interval between questions. The price is asking for nothing when there is nothing, and requiring the website to keep an ordered list. For a few readers with a tolerance of minutes, it tends to be the answer with the fewest pieces. The details are in [aula:polling].

## What waiting does to those who wait
The tolerance $D$ does not live in the server. It lives in people. Four lines of research help to estimate it, with different reach.

**How long people wait for a page.** Fiona Nah studied how long people put up with looking for information on the web, and arrived at about 2 seconds. Visible feedback stretches that limit [@nah2004]. The study is from 2004 and is about loading pages. Take the direction from it, not the number.

**Showing the work can be worth more than being fast.** Ryan Buell and Michael Norton simulated a travel website with 266 people. The result was always the same. What changed was the wait, from zero to 60 seconds, and whether the screen listed the airlines being searched. Those who saw the work rated the service higher at every waiting time [@buell2011, p. 1566 and 1567]. In another experiment, with 118 people, 62% preferred waiting 30 seconds while seeing the work to getting the same answer at once. Without seeing the work, only 42% did [@buell2011, p. 1568].

The limit comes in the same paper. When the result was **poor**, seeing the effort lowered the rating: on a simulated dating website, 15 seconds of visible work followed by an unattractive option scored 2.47, against 3.24 for the immediate answer [@buell2011, p. 1575]. Showing effort raises the promise. If the ticket may be refused, the elaborate animation plays against you.

**Knowing where you are.** Nira Munichor and Anat Rafaeli compared music, apologies and place in the queue in telephone queues. With the place, fewer people hung up and the rating was better. In the second study, what explained the reaction was the sense of **progress**, and not the perceived time [@munichor2007]. For a screen: "your ticket is 41st to go out" informs more than "please wait, your purchase is important to us".

**Whose fault it is.** Shirley Taylor asked passengers on delayed flights. The delay affected the rating of the service through uncertainty and anger, and what also counted was how much control the company seemed to have over the delay and how occupied the person's time was [@taylor1994].

David Maister had already put these ideas in a list in 1985, as propositions to be tested [@maister1985]. Many talks on user experience quote his list as if it were a result. The studies above tested pieces of it.

::: limite From the laboratory to your screen
The three experiments by Buell and Norton cited here used simulated websites and paid the participants. Munichor and Rafaeli dealt with telephones. Of Nah, Taylor, and Munichor and Rafaeli we read only the abstracts. None of these studies measures a notice that arrives by email an hour later. Use them to form hypotheses and measure your own: in which minute do people open a ticket asking for their seat? That curve is the tolerance.
:::

There is also an ethical question in the most famous result. If showing work is worth so much, why not pretend? Because the list on the screen stops being information and becomes theatre, and whoever waits pays with real time. Show the work that exists.

## Hospitals tripped over the same choice, with people in place of servers
Enrico Coiera and Vanessa Tombs followed eight doctors and two nurses in a British hospital. By telephone and pager, the medical staff generated **twice** as many interruptions as they received. Among the suggested causes was a preference for means that interrupt, even when others were available [@coiera1998]. It is a small, observational study, and the authors call it exploratory.

The parallel with systems is this lesson's. Whoever calls solves their own problem now and leaves the cost with whoever answers. Whoever receives does not see one call: they see the sum of all of them. That is why the choice between calling and notifying should not be left only to those on this side of the telephone. Ask the points team how many calls a minute they answer at the peak, and how many of those needed an answer at that hour.

## Whoever gets called signed nothing
So far, the comparison has looked at whoever asks and whoever waits. For whoever receives, a new call changes the life of a team that may not even know about it.

In 1983, Moses Kiggundu separated two dependencies that often go by the same name. In the **initiated** kind, other people's work depends on mine. In the **received** kind, mine depends on theirs. He expected the first to motivate, because the person feels responsible for someone, and the second to weigh. The data supported the first half and **not** the second [@kiggundu1983]. Almost forty years later, Marthe Berntzen and Sut Wong surveyed 101 professionals in distributed teams. The team's autonomy went with good coordination when initiated dependence was high and received dependence was low [@berntzen2021]. Of both, we read the abstracts, and neither deals with services that call each other.

The next scene has both ends. The firm that hires out tools and scaffolding, the people and the numbers are fictional.

### Saturday, 9:12
There are 14 shops. Since April, the counter only releases a tool after the photo service answers "recorded". The photos show the state of the item as it leaves. The service is looked after by Alcides and one other person.

At 9:12, Alcides started the maintenance he does every six months, always on a Saturday. He told the list of interested people, as on the other occasions. The counter was not on it. For 48 minutes, no shop hired out anything: 56 hires, about £7,840.

On Monday, Eunice, who runs the counters, said the photo team had brought the company down. Alcides answered: "nobody told me I was the shop door". Mirtes, the director, proposed Saturday on-call duty for the photo team.

Alcides's sentence is exact. His service had been designed to store images by the end of the day. Somebody wrote a call in another system, and a service that could stop for 48 minutes became one that cannot stop for one. He received the **responsibility** of initiated dependence, without the request, without the people and without the news.

### The call had a good reason
Before blaming the counter, look at April. Until then, the photo went by notice and sometimes did not arrive. Without it, the shop charged for the scratch on the drill, and the customer swore it was already there. There were 31 disputes a month. With the call, they fell to 6. At £260 each, that is £6,500 a month that customers and shop stopped arguing over. Eunice had solved a real problem, one she heard every day at the counter.

That is why neither of the two quick answers will do. Going back to the notice brings back the disputes. Keeping the call with on-call duty costs two people their Saturdays, for good, because of a decision that was not theirs.

This lesson's question splits the step in two. What cannot wait? That a photo **exists**. What can? Its arrival at Alcides's service.

The counter now saves the photo in the shop itself and releases the tool. The sending became a notice, with a tolerance of 24 hours. The failure line was missing, and it settled the argument: if the photo does not arrive in time, **the shop does not charge for the damage**. Eunice was reluctant. The rule puts on her account the loss that used to fall on the customer or on Alcides's Saturday. She accepted for three months, with a count of how much damage went uncharged.

And the maintenance? Alcides gave way too. It moved to Tuesday night, because now he knows who depends on him, and he was glad to know. The service's sheet has a new line: "who calls me and waits", with the date on which each one said so.

::: exercicio Ask before you depend
Your system is going to **call**, on every sale, another team's service that today only receives notices. Write the request, in up to six sentences.
:::
::: solucao
One version: "We would like to call the delivery cost service on every sale, with the customer at the screen, from May. Today, if you stop for an hour, nobody notices; with the change, the sale stops. At peak it would be about 40 calls a minute. Before writing any code, I want to know whether that fits your team, including Saturdays and maintenance. If it does not, our alternative is to show the last known table of delivery costs and absorb the difference. You can say no, and I will take the reason to the project."

**Marking, from 0 to 5.** Says what changes for **them** when they fail (2). Gives the volume at peak (1). Offers an alternative whose cost stays with whoever is asking (1). "No" is a truly possible answer (1).
:::

**One step up.** A principal reviews every new call as a request for work from another team, with written acceptance. A director notices that she demanded on-call duty from whoever received the dependence, because that was where the light went out. She had celebrated the fall in disputes in April and had not asked where it came from. A gain that appears without a cost often has its cost in a team that was not at the meeting.

## What changes when it goes wrong
This is the part comparisons tend to leave in one line. The call and the notice fail in such different ways that they change the work of real people.

| Question | In a call | In a notice |
|---|---|---|
| Who finds out about the failure? | Whoever asked, at once | Whoever watches the queue, if anyone does |
| Who is still present? | The person, at the screen | Nobody: they closed the page |
| What is known about the request? | Everything that was in memory | Whatever fitted in the message |
| Who can choose another way? | The person: another seat, another card | A rule written beforehand |
| What happens to the next ones? | Each fails on its own | They may get stuck behind the first |
| Is repeating safe? | Only with a key [aula:idem] | Only with a key, and it will happen without your asking |

```svg alt="In a call, the error returns to the person who is still at the screen. In a notice, the person has already left, the error stays in the queue and needs a path to someone who decides" legenda="Above, the error comes back along the same line as the request. Below, the return line does not exist: the dashed one is what somebody needs to build."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">call</text><g opacity="1"><circle cx="44" cy="54" r="11" fill="#d9a066"/><path d="M29 94c0-36 30-36 30 0z" fill="#6aaeff"/></g><rect x="270" y="46" width="116" height="48" rx="9" fill="#3b2226" stroke="#fb8b8b" stroke-width="2"/><text x="328" y="75" font-size="15" text-anchor="middle" fill="#e6edf3">bookings</text><path d="M70 58L257.0 58.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M266 58L257.0 52.5L257.0 63.5z" fill="#6aaeff"/><path d="M266 86L83.0 86.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M74 86L83.0 91.5L83.0 80.5z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M266 86L74 86"/></circle><text x="168" y="50" font-size="15" text-anchor="middle" fill="#6aaeff">request</text><text x="168" y="108" font-size="15" text-anchor="middle" fill="#fb8b8b">error, now</text><path d="M14 126H386" stroke="#475569" stroke-width="1.5"/><text x="14" y="152" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">notice</text><g opacity="0.35"><circle cx="44" cy="182" r="11" fill="#d9a066"/><path d="M29 222c0-36 30-36 30 0z" fill="#a9b7c6"/></g><rect x="138" y="170" width="92" height="48" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="184" y="199" font-size="15" text-anchor="middle" fill="#e6edf3">queue</text><rect x="270" y="170" width="116" height="48" rx="9" fill="#3b2226" stroke="#fb8b8b" stroke-width="2"/><text x="328" y="199" font-size="15" text-anchor="middle" fill="#e6edf3">email</text><path d="M70 194L125.0 194.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M134 194L125.0 188.5L125.0 199.5z" fill="#facc15"/><path d="M232 194L257.0 194.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M266 194L257.0 188.5L257.0 199.5z" fill="#facc15"/><text x="44" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">gone</text><path d="M328 220V268H196" stroke="#fb8b8b" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M184 268L194 262V274z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M328 220V268H186"/></circle><text x="178" y="273" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">who decides?</text><text x="258" y="290" font-size="15" text-anchor="middle" fill="#a9b7c6">to be built</text></svg>
```

The third row is the dearest to fix later. In a call, the program that receives the error knows the basket, the session and the previous screen. In a notice, the reader knows the message. If it says "ticket 14" and the email address is wrong, the reader has nobody to ask. **Write the message with whoever will handle the failure in mind**: the order number, the contact channel and until when the matter still counts.

In 2004 Hohpe watched how a coffee shop handles the errors in its own queue of cups, and listed three ways out: accept the loss, try again or compensate. A fourth, confirming everything in two phases, would stop the queue at the till [@hohpe2004]. The value of the list lies in forcing a choice **for each step**, with an owner's name. At the theatre:

| Step that failed | Way out | Who decides | Time limit |
|---|---|---|---|
| Ticket email | Try again; then show the ticket in the account | Sales team | 1 hour, or 3 h before the show |
| Points | Try again for days | Loyalty team | End of the month |
| Notice to the car park partner | Accept the loss and count it | Partnerships team | The day of the show |

How to repeat without making things worse is in [aula:retry]. Where the message that never works goes, in [aula:dlq]. How to undo what has already been done, in [aula:saga]. This lesson's contribution is the right-hand column, which none of those techniques invents for you.

## What it costs to follow the thread
Zhou and colleagues measured the effort of debugging. The reported time grew with the number of services involved: 9.5 hours when the fault was in one, 20 in two, 40 in three and 48 in more than three [@zhou2021, p. 7]. These are participants' estimates, checked with colleagues and records. Correlation, and not cause: hard faults may involve more services precisely because they are hard.

Rodrigo Laigner and colleagues looked at the same problem from the side of the questions. They analysed more than 8,000 questions from a programming forum about events in microservices and read 628 closely. They found oversized messages, formats that are hard to define, flows nobody can audit and order that has to be guaranteed. They also noted something that speaks to this lesson: people who adopted events to free their services end up needing to synchronise them again in order to process correctly [@laigner2024, p. 1 and 3]. A forum gathers those who had difficulty, so the study shows **which** problems exist, and not how often.

# quebre
## When the queue is at the front door, it is the most synchronous dependency of all
In the early hours of 28 August 2025, PagerDuty, a service that wakes teams up when a system goes down, had its own queue brought down. The company's public report describes Kafka as the backbone of a decoupled, asynchronous architecture [@pagerduty2025]. It is worth following what that decoupling held and what it did not.

**The origin.** A new feature recorded the use of API keys, for auditing. It was a secondary notice, of the kind nobody imagines bringing anything down. A logic error created a new message producer for every request, instead of reusing a single one. At the peak there were close to 4.2 million extra producers an hour, 84 times the normal figure. The queue's memory ran out, first on one machine and then across the cluster.

**What the queue did not hold.** Customers' events come in through an API that has to **put them in the queue** before it can answer "received". Without a queue there is no receipt. At the height of it, about 95% of events were rejected, for 38 minutes.

**What was held.** People went on acting on their incidents, and the messages from those actions were not lost, because they were saved along with the data before going to the queue. That is the pattern in [aula:outbox]. The price was the expected one: delay. About 23% of notifications went out five minutes late or more, over a window of 209 minutes. There were also duplicate notices.

The same system, on the same day, failed in both ways. Where there was a database between the person and the queue, the outage became a delay. Where the queue was **at the front door**, the outage became an error. The difference was not in the style chosen. It was in who had to be up in order to say "received".

Translate that into the availability sum. The first pass's plan of "notifying the rest" is worth 99.9% only if publishing the notice is not one more mandatory step of the purchase. If it is, multiply the queue in as well. A queue at 99.95% takes the booking's 99.9% down to 99.85%, and the purchase is now **worse** than with the booking alone. Recording the notice in the same transaction removes that factor, and that is why the lesson's decision requires it.

Part of the confusion comes from a premise that changed. In the messaging system that Hohpe and Woolf describe, the message is stored first **on the sender's computer**, and only then travels over the network [@hohpewoolf2003, p. xxxiii, 123]. Publishing there doesn't depend on the neighbour. Kleppmann describes the arrangement of many current products: the queue is a server, and whoever publishes connects to it as a client [@kleppmann2017, p. 443]. Publishing has become a remote call. The advice to "send and forget" was inherited without the local store that held it up. Writing the notice in your own database gives it back. The comparison between the two books is the lesson's.

The lesson [aula:assincc4] tells a sister case, from 2020, in which a notice that should not have stopped anyone stopped a cloud's sign-in service, because the memory set aside for it filled up. Both cases ask for the same question in every review: **what does the publisher do when it cannot publish?**

## Four million emails that arrived forty minutes later
The second case shows the queue working as promised, and what that costs. On 16 June 2026, Brevo, which sends transactional email, spent about 40 minutes without delivering. Requests went on being accepted and saved. According to the company, no email was lost, and about 4 million were delayed [@brevo2026].

By the API's availability, it was a good day. Now think of the contents. A purchase receipt can bear 40 minutes. An access code that lasts ten minutes arrived dead. A confirmation of a password change arrived after the fright. The report does not separate the kinds of message; the examples are this lesson's. The point is that **tolerance belongs to the message, and not to the channel**. Whoever puts everything in the same queue gives everyone the same wait.

Hence a design rule. Separate queues by tolerance, and not by subject. One for whatever loses its value in minutes, with a short expiry time and plenty of slack. Another for whatever can wait overnight.

## The case that goes the other way: Brazil's electronic invoice
The story tends to be told in one direction only: systems mature and move from calls to events. The largest Brazilian example we found is making the return journey.

To authorise an electronic invoice, a company could send a batch, receive a receipt number and look up the result later. It is this lesson's receipt with an address. At the end of October 2026, version 1.02 of Technical Note 2023.002 came out. According to a summary by a company in the sector, it removes that mode: from **5 April 2027**, in production, every request for an asynchronous answer will be rejected with code 129, and the result will come in the reply to the submission itself [@inventti2026].

We did not open the original technical note, because the national portal did not respond to our reading. Check it there before planning. The summary does not give the reasons for the change either, and we will not guess them.

The instructive detail is in the same text. The company tells its customers that in **their integration with it**, both modes continue. The call now exists only between the company and the tax authority [@inventti2026]. The asynchrony did not vanish. It moved, to inside whoever has some use for it. The boundary between calling and notifying is a line that shifts, and whoever offers an interface can present one style outside and use another within.

The tax authority and the issuers have a tolerance the theatre does not: the goods are on the lorry and leave only with the invoice authorised. For that step, $D$ is the time the driver is willing to wait in the yard. This reading is the lesson's.

## A bank that replaced everything, and told what improved
Nicola Dragoni and colleagues report the replacement of the currency system of a Danish bank, Danske Bank. The team chose to have the new services integrate through messages, with no coordinator, because it is an asynchronous style that separates the services entirely [@dragoni2017, p. 11].

Two passages in the assessment deserve more quoting than they get. Dividing the functions into services **did not help throughput much**, because the components were still highly coupled; what helped was having copies and spreading the load. And the combination of queue and database made the system consistent only after some time [@dragoni2017, p. 7]. A message that cannot be handled goes to an error queue, and **the developers are told** [@dragoni2017, p. 11]. The failure column had been filled in.

The text was written by people linked to the project, describes the design and does not publish measurements from before and after. It is valuable as a record of a decision, and not as proof of a gain.

## The request disguised as a notice
A team adopts events, publishes `work out shipping` and keeps reading another queue until `shipping worked out` appears. The person is at the screen. The time limit is a matter of seconds.

Count the dependencies. Before, the purchase needed the shipping service. Now it needs the service, the outbound queue, the return queue and something that links the answer to the right request. The shares multiply as before, with more factors. The experiment by Shafabakhsh and colleagues had this shape, and the authors were honest in saying that the scenario does not take advantage of what a queue offers [@shafabakhsh2020, p. 60].

The disguise sometimes pays. A queue in front of a service that cannot bear peaks protects that service, even with somebody waiting. The name of the gain, though, is **protection against peaks**, and not independence. Whoever writes the right name in the decision record can find out later whether it worked.

There is a second possible gain, on the side of whoever asks. Hohpe and Woolf treat request and reply over messages as a legitimate pattern, with one channel for each direction. If the requester stands waiting and crashes, it will struggle to pick up again. If a separate part reads the replies, it restarts and carries on [@hohpewoolf2003, p. 155-156]. That works only if it is recorded which purchase each reply belongs to.

A quick test, from this lesson: switch off the service that receives the notices and try to buy. If the purchase fails, you have a call, whatever the library is named.

## Order comes back in through the window
Letting go in time tends to come with an implicit promise: notices can be handled by many readers at once. Then a step appears that needs order.

Felipe Morais da Silva studied this in a Brazilian tax software company, for a master's degree at UFRN. Some of the calculations were independent and could run in parallel. Others depended on the previous result and had to be processed one at a time, per customer. The dissertation compares two ways of guaranteeing the sequence and records the general rule: order is paid for in throughput [@silva2024, p. 34].

The consequence for our formula is direct. If a large customer requires order, the $\mu$ that applies to it is that of **one** reader, however many readers exist. Its hangover after an outage is far longer than the average on the dashboard. Two of the 22 faults in Zhou and colleagues, besides the first, are also about order [@zhou2021, p. 5 and 8].

## Deciding on the product before deciding on the tolerance
Another common confusion is to treat "which queue to buy" as the architecture decision. Differences between products exist. Fernando Araújo compared two of them in an architecture inspired by Brazil's Open Finance, for a master's degree at UnB. At the median, one processed 1,923 transactions a second and the other 913 [@araujo2026, p. 30]. A factor of two matters to anyone close to the limit.

It does not matter if nobody asked about the tolerance. Neither product knows that the ticket has to arrive three hours before the show. The same work included a focus group with practitioners to discuss whether the numbers applied to their daily work, a step vendor comparisons rarely take.

## All green, and nobody served
A call that fails paints the dashboard red. A queue that grows keeps everything green: the website responds, the queue accepts, the reader reads. Hohpe describes the scene as a system that is technically up and no longer meets what people expected [@hohpe2024b].

The fix is to measure what the person feels. Replace "queue length" with **age of the oldest notice**, and compare it with the written tolerance. Five hundred notices may be two seconds of work or two hours. Age does not have that ambiguity. The alarm should ring well before $D$, with time for somebody to act.

## Who pays when the wait moves elsewhere
Notifying instead of calling nearly always improves the house's number. The screen became fast. What happened to the wait? Part of it really vanished. Part was pushed on to the buyer, who now checks their email, refreshes the page and rings to ask.

In Brazil, waiting has already ended up in court. City councils set legal limits on time spent in bank queues, usually between 15 and 40 minutes. In 2024 the Superior Court of Justice ruled that going past that limit **does not by itself** create a right to compensation for moral damages: the harm has to be shown in the particular case [@stj2024]. The ruling is about bank branches, and not about systems. It shows how hard it is to charge for other people's time, and why it disappears from architecture spreadsheets.

Some lose more. Someone buying on a borrowed phone does not come back to check the receipt. Someone who does not use email does not get the notice. Someone on shift work does not pick up the 2pm call that would solve the problem. A step that in a call was settled **with the person present** now requires them to have a device, time and credit later. When designing the notice, choose at least two ways for the news to arrive, one of them without a screen.

## When not to use notices
- **One team, one program, one database.** A function and a transaction solve it, with fewer pieces. See [aula:chamardireto].
- **The answer is the product.** Checking a balance, looking up an address, working out a price on the screen.
- **Nobody will look after the queue.** Without a named owner, the stuck notice will be found by a customer.
- **The tolerance is below $\rho d$.** The theorem says the queue will worsen what you want to improve, unless it has an expiry time and a second path.

::: limite What this lesson did not find
We did not find a study that follows the same organisation before and after the switch, with a comparison group. The PagerDuty and Brevo cases are told by the companies themselves, with an interest in showing control. They help in understanding the mechanism. They do not help in estimating how often it happens.
:::

# agora
## Thirty minutes to decide one step, with those who wait in the room
Take a real flow, a sheet of paper and three people: whoever looks after the code, whoever receives the notice and whoever serves the customer.

1. **List the steps** the action sets off. All of them, including the audit record.
2. **Write the tolerance** of each in minutes. Whoever serves the customer speaks first.
3. **Mark who has to be up** for the screen to say "received". Include the queue.
4. **Choose the worst plausible case**: an outage of how many minutes has already happened here?
5. **Do the sum** $\rho\, d$ for each notice and compare it with the tolerance.
6. **Fill in the failure row**: way out, owner, time limit and how the person finds out.
7. **Write the sentence on the screen** for each of the three verbs.

The result fits in a table, and it goes into the decision record.

| Step | Tolerates | Choice | 30 min outage, $\rho = 0.6$ | If it fails |
|---|---|---|---|---|
| Book seat | 1 s | Call | The sale stops, and the screen says why | Another seat |
| Email | 60 min | Notify | Up to 30 min late: fits | Ticket in the account |
| Points | 3 days | Notify | Up to 30 min late: fits | Loyalty team |
| Car park space | 10 min | Notify with expiry | 18 min > 10: does not fit without expiry | Message with another car park |

The numbers belong to the fictional theatre. The last row is the one that makes the meeting worthwhile.

## Exercises
::: exercicio 1. What is the tolerance?
A fictional clinic books medical tests online. On confirming a slot, the system: (a) blocks the slot in the diary; (b) sends the instructions for the test, which requires 12 hours of fasting; (c) updates the occupancy dashboard for management. Give the tolerance of each step and say whether it is a call or a notice. The test is tomorrow at 8am, and it is now 7pm.
:::

::: solucao
(a) A call. The slot is unique, and the person needs to know whether they got it.

(b) A notice with a time limit, and the limit is **1 hour**: the fast starts at 8pm. If the test were next week, the tolerance would be days. The same message has different tolerances depending on the date, so the time limit should travel **inside** it. A better answer is to show the instructions on the confirmation screen itself and leave the message as a reminder: the information that cannot be late leaves the path that is late.

(c) A notice. It tolerates until the next management meeting. If nobody can say when that is, ask whether the dashboard is used.
:::

::: exercicio 2. A band instead of a number
A purchase calls four services, at 99.5%, 99.5%, 99% and 98%. Give the possible band for the purchase without assuming anything about dependence. Then say how much the purchase gains if the last one becomes a notice saved in the same transaction.
:::

::: solucao
From below: $1 - (0.005 + 0.005 + 0.01 + 0.02) = 96\%$. From above: 98%, the smallest of them. The product is 96.05%, right next to the lower limit.

Without the last one, the band goes from $1 - 0.02 = 98\%$ to 99%. The guaranteed gain is zero, because 98% appears in both bands; the gain with independent failures is from 96.05% to 98.01%, about 2 points. The honest answer says both things.
:::

::: exercicio 3. The missing slack
The reader of a queue works at 80% of capacity. The longest outage in the past two years lasted 45 minutes, and the agreed tolerance is 30. (a) Does the queue leave fewer people past the limit than a call? (b) What use of capacity would change the answer? (c) How long does the hangover last in both cases?
:::

::: solucao
(a) $\rho d = 0.8 \times 45 = 36 > 30$. No: the queue leaves $\lambda \times 15/0.2 = 75\lambda$ notices past the limit, against $45\lambda$ refused calls.

(b) You need $\rho < D/d = 30/45 \approx 0.667$. With the same arrivals, capacity has to grow $0.8/0.667 = 1.2$ times, that is, by 20%.

(c) At 80%, $45/0.2 = 225$ minutes. At 66.7%, 135 minutes. Twenty per cent more capacity cuts the hangover by 40%.
:::

::: exercicio 4. Fix the screen
After the click on buy, the screen says: "Purchase completed successfully! You will receive your ticket in a few moments." The seat is booked by a call, and the ticket goes out through a queue with a 1-hour tolerance. Rewrite it, and also write the message for when the sending fails.
:::

::: solucao
"Seat 14 is yours. The ticket will reach ana@example.com by 4.10pm. If it does not, it will be in **My tickets** from that time. Order 3381."

The first sentence uses the verb "decided" and is true. The second promises a time, and not "a few moments". The third gives the person something to do without ringing. The order number lets them ask.

On failure: "We could not send the ticket for seat 14 to ana@example.com. The seat is still yours. Open the ticket in **My tickets** or collect it at the box office with some identification." Say first what has **not** changed. Someone who reads "we could not" thinks they have lost the seat.
:::

::: exercicio 5. How many notices are missing
A queue has $\lambda = 20$ and $\mu = 25$ notices a minute. It is stopped for 10 minutes, and the tolerance is 4. (a) Without expiry, how many pass the limit? (b) With a 4-minute expiry? (c) Show that, for any $\rho$, the ratio between the two numbers is $1/(1-\rho)$, and explain it in words.
:::

::: solucao
(a) $\rho = 0.8$, and $20 \times 6/0.2 = 600$. (b) $20 \times 6 = 120$. (c) $\frac{\lambda(d-D)/(1-\rho)}{\lambda(d-D)} = \frac{1}{1-\rho}$, here 5.

Without expiry, the reader spends its return serving notices that no longer help, and so delays those that still would. Every expired one served makes new victims. The smaller the slack, the longer the chain lasts.
:::

## A qualifying case: the community pharmacy and its stock
::: exercicio Decide with data that disagree
The fictional chain Raiz de Minas has 40 pharmacies. The website sells for collection in the shop within 1 hour. Today, on purchase, the website **calls** the shop's stock system. Management wants to switch to events, to "stop losing sales". You received five facts.

1. The stock system answers 99.2% of the time. The website, on its own, 99.9%.
2. Stock outages are local: a shop loses its internet for 25 minutes on average.
3. The data team measured that 1.5% of confirmed purchases end in "product out of stock", **even with the call**.
4. Customer support says it is 6%. They count complaint calls.
5. A third of the website's sales are medicines taken continuously. The responsible pharmacist asks that this group never be confirmed without a check.

Propose a decision, say what data are missing and defend what you would do with fact 5.
:::

::: solucao
**First, the data.** Facts 3 and 4 seem to contradict each other and may both be true. One divides shortages by purchases; the other may divide calls about shortages by calls. Ask for numerator and denominator. Until they come, work with 1.5% and test the decision with 6%.

Fact 3 brings the surprise: the call **already lies** 1.5% of the time. The system says there is stock and the shelf has none. The call secures the answer of the shop's computer, and not that of the counter. So the fair comparison is not "certainty against a guess". It is a 1.5% guess against a guess with a slightly larger $r$.

**What is gained with the event.** Up to 0.8% of sales, those that fail today when the shop is offline.

**What is risked.** During a 25-minute outage, the website would sell on the last known stock. Collection is within 1 hour, so the notice still arrives in time if the shop has slack: with $\rho = 0.5$, $\rho d = 12.5$ minutes, well below 60. The queue fits within the tolerance.

**One defensible decision.** Keep the call as the normal path. When it fails, do not refuse: accept with the sentence "We have received your order. The shop will confirm by 3.20pm", and tell the person in both cases. That is not confirming in the dark, it is using the first verb. For continuous medicines, the check stays mandatory: with no answer from the shop, the website offers the nearest branch that did answer.

**Why fact 5 does not enter the margin sum.** The formula $r^* = qV/(qV + A)$ measures the chain's gain. Someone left without their medicine pays an $A$ that is not in the spreadsheet and that they did not accept. When the harm falls on someone who did not choose, the restriction comes before the optimisation.

**Another defensible decision** is to move everything to events with safety stock: the website sells only what has three or more units. It is Helland and Campbell's generous reserve [@helland2009, p. 9]. It loses sales of rare items and does without the call.

**Marking criteria.** (a) Asks for the denominators of facts 3 and 4. (b) Notices that the call is also wrong at times. (c) Works out the maximum gain of 0.8% instead of repeating "stop losing sales". (d) Compares $\rho d$ with the tolerance. (e) Treats fact 5 as a restriction, with an alternative for the person. (f) Writes the sentence on the screen. (g) Says what would change their mind: for example, two-hour outages, or $r$ measured above 5% during outages. An answer that chooses "events" or "API" without (b) and (d) does not pass, however well written.
:::

## A research project that fits in a term
**Question.** In which minute do people stop waiting for a notice and contact the company, and does that change with the kind of receipt?

**Method.** Choose a low-risk message, such as the proof of enrolment in an evening class. Assign two screens at random: one with "in a few moments" and another with a promised time and a place to check. Do not delay anyone on purpose: use the delays that already happen. Record the time of the request, of the delivery and of the first contact.

**Analysis.** A survival curve of the time to contact, with deliveries treated as censoring, and a comparison between the two screens. Work out beforehand the sample size for the difference that would matter.

**Threats.** Anyone who receives early never reveals their own tolerance. Natural delays happen at peak times, when the public is different. Those who give up in silence do not appear: combine it with a short question a week later. Ask for ethical approval and tell people that the screen is being tested.

**What it would change.** If the two curves are equal, the careful receipt is decoration, and the effort should go into the reader's slack.

# lembrar
## What is firm, what is custom and what is a bet
**Proved.** The band for a series of calls. The sum of an outage that becomes a delay, with the turning point at $D = \rho d$. The advantage of expiry. They are theorems about simple models, and hold within their hypotheses.

**Measured, with limits.** People tolerate waiting better with visible progress, and judge effort that ends badly more harshly. Debugging takes longer with more services involved, in reports from a small group. A queue loses to a call when there is spare capacity and wins when there is none, in one experiment.

**Custom.** "Events are more modern." "Synchronous is bad." The sentence that circulates in academic texts, that calls are harmful because of the multiplicative effect of downtime [@zhou2021, p. 2], is true about the multiplication and silent about the hangover.

## The debate: call by default or notify by default?
::: debate Two pieces of advice from serious people
**Notify by default.** Treynor and colleagues advise asynchronous dependencies where possible, and admit that this complicates code and infrastructure [@treynor2017, p. 62]. The writers work for a company with four-nines targets and on-call teams.

**Call by default.** Shafabakhsh and colleagues conclude that the choice follows what the function requires, and that a screen waiting for an answer suits a call [@shafabakhsh2020, p. 60 and 61]. Laigner and colleagues show people drowning in the order, format and auditing of events [@laigner2024].

**In which condition each side is right.** The first piece of advice assumes slack to absorb the hangover, someone to watch the age of the queue and people able to follow a scattered flow. With those, making a dependency non-critical is worth a great deal. Without them, the team swaps a visible error for an invisible delay. This lesson's position: start with the call when the person is waiting, and **promote to a notice** one step at a time, with tolerance, owner and slack written down.
:::

## Open problems
::: aberto Give the notice the visibility the call has
Laigner and colleagues found persistent difficulty in auditing event flows and conclude that current tools do not serve developers well enough [@laigner2024, p. 1]. **How to investigate:** assign teams at random to two ways of seeing the same flow and measure the time to answer "where is order 3381?". **Data:** execution records from an open test system. **Threat:** a laboratory system is smaller and tidier than a real one.
:::

::: aberto Measure the availability of a process, and not of an interface
The queue accepts and the API responds, while the ticket does not arrive. A useful measure would be the share of requests **finished within the tolerance**. In this search we did not find an accepted definition for processes with a different tolerance for each step. **How to investigate:** define the measure, apply it to public incidents that give numbers and see whether the order of severity changes. **Threat:** few reports publish the delay per message.
:::

## Take this to Monday
1. Ask for the tolerance in minutes, and ask those who wait.
2. Add up the unavailabilities of everything that is called. If they pass the target, promote one step to a notice.
3. For each notice, compare the tolerance with $\rho$ times the worst outage. If it does not fit, buy slack or set an expiry time.
4. Check whether the queue has become a doorkeeper. Without it, can the screen still say "received"?
5. Use three different verbs on the screen: received, decided, finished.
6. Fill in the failure column before publishing the first notice.

**What would change this lesson.** A study with real organisations that followed incidents, delays and complaints before and after the switch. Or evidence that people do not tell the three verbs apart. Until then, the criterion is the tolerance, and you ask it of those who wait.
