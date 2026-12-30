# ideia
## "Near real time" joins two promises, and each one breaks on its own
*This text deals only with defence: how a bank protects people. The limits and values are invented, and in a real bank they stay off any public page.*

The brief says "near real-time anti-fraud" and seems to be about speed. It is about two things. One is how long **the answer takes**. The other is **what moment the knowledge** used for the answer comes from. The stopped counter of the first pass separated the two: an answer in 75 ms, knowledge from fifteen minutes ago.

::: definicao Near real-time anti-fraud, in this lesson
A system that decides about a payment while it happens, with four commitments written beforehand:

1. **Deadline** $D$: how soon the decision comes out.
2. **Maximum age** $A_s$ of each signal $s$: until when what we know still holds.
3. **Action without the signal**: what is decided when $s$ has gone past $A_s$ or did not come.
4. **Owner**: who approved the three numbers and when they expire.
:::

The **age** of a signal is the distance between now and the last instant up to which it has already counted everything. If the account counter includes every Pix up to 14:02:10, and it is 14:02:13, the age is 3 seconds. The instant up to which everything has been counted has a name in stream processing, the **watermark**, and [aula:marca] explains how it is estimated.

The definition has a consequence for the whiteboard. Most candidates write a deadline next to the payment arrow. Write an age next to the state box as well. That second number is the one Yara will look for.

## Four people say "real time" and think of four things
Before drawing, it is worth finding out who wrote the brief. The same expression changes meaning from desk to desk.

| Who says it | What they usually want | What to ask |
|---|---|---|
| Product | The screen answers without the person waiting | "How long will the customer put up with?" |
| Risk | The scam is stopped **before** the money leaves | "How long does the common scam take from start to finish?" |
| Data | The dashboard shows the last few minutes | "Does anyone decide something with it, or only follow along?" |
| Critical systems engineering | The deadline is a guarantee, and missing it is a failure | "What happens if it is late once?" |

The second is the one that rules in this case. The other three stay in the room, and may pull the design in different directions. A dashboard ten seconds behind does not need the same machinery as a decision.

Two relatives also get mixed up with in-path anti-fraud. **Batch analysis** looks at the whole day, calmly, and serves to train, uncover organised groups and correct. **After-the-fact monitoring** looks at each payment minutes later, with more signals, and serves to recover money and warn the victim. Neither stops the Pix. Both would find what the fast path let through. A complete design has all three, and the candidate says which one she is drawing.

## The state is not one thing: there are three speeds of knowing
"The state of the account" sounds like an index card. It is better to think of three shelves, because each one is updated, fails and is repaired in its own way.

| Shelf | Examples | Age that is tolerated | Where it is born |
|---|---|---|---|
| **Now** | Amount, destination, device, what the person has done this moment | None: it comes in the request itself | On the payment path |
| **Minutes** | Pix in the last 10 minutes, new destinations today | Seconds | In the event stream |
| **Weeks** | Usual amount, usual hours, age of the account | Hours, sometimes a day | In a daily calculation |

The tolerance is this case's choice. The shape of the table holds in general, and it changes the conversation about outages. "The state is down" is vague. "The minutes shelf is old; the weeks shelf is good" already says that you can still decide with more than the amount.

Stephan Kovach, in his doctoral thesis at the University of São Paulo, proposed in 2011 an architecture for internet banking transactions with two sources of evidence. One compares the person with their own habits. The other looks at what the **device** did in different accounts, and strengthens or weakens the first [@kovach2011]. We read the abstract. The design lesson is still current: the state is not only per account. Account, device and destination are three different keys, and the same payment updates all three.

## Five published systems, the same separation, very different ages
The cut of the first pass, one path that prepares and another that decides, appears in every system we read. What changes is the age each one accepts.

| System | How it prepares | How it decides | Age of what it prepares |
|---|---|---|---|
| Ant Financial, 2019 | Trains and calculates each person's representation once a day | Fetches it ready-made and answers in a few tens of milliseconds [@titant2019, p. 6-7] | Up to a day |
| SCARFF, 2018, with a Belgian payments company | Queue, processing in batches and a store for reading | In batches of 240 seconds, in the tests [@scarff2018, p. 16-17] | Minutes |
| eBay, 2022 | Relationships between purchases in batch | Only the last step is done live; p99 from 251 to 73 ms [@bright2022, p. 1, 8] | That of the batch |
| Feedzai, 2020, with neural networks | Keeps a summary per card and updates it at each purchase | Reads the summary from memory and combines it with the purchase [@branco2020, p. 1, 7] | The last purchase |
| Railgun, Feedzai prototype, 2020 | Counts in an exact window, at every event | Uses the count with the current event already in it [@railgun2020, p. 2-3] | Almost zero |

The numbers in each row come from whoever built the system, under conditions they chose. They do not serve to compare one with another. They serve to show that **"near real" has no single value**: it goes from a day to almost nothing, and each choice made sense in its own case. SCARFF, for example, feeds investigators who telephone the customer, and the authors say that a few extra minutes change little there [@scarff2018, p. 20]. In Pix, a few minutes are the difference between holding and regretting.

```svg alt="A ruler of age, from zero to a day, with five published systems: Railgun near zero, network per card at the last purchase, Pitanga's counter in seconds, SCARFF in minutes and Ant Financial at a day" legenda="The further right, the older what the system knows when it decides. No point is the right one: the question is what age your most common scam forgives."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Age of what the system knows when deciding</text><path d="M26 82H26" stroke="#34d399" stroke-width="4"/><circle cx="26" cy="82" r="8" fill="#34d399"/><text x="26" y="66" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Railgun</text><text x="388" y="66" font-size="15" fill="#e6edf3" text-anchor="end">the event itself</text><path d="M26 130H96" stroke="#6aaeff" stroke-width="4"/><circle cx="96" cy="130" r="8" fill="#6aaeff"/><text x="26" y="114" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Network per card</text><text x="388" y="114" font-size="15" fill="#e6edf3" text-anchor="end">the last purchase</text><path d="M26 178H150" stroke="#facc15" stroke-width="4"/><circle cx="150" cy="178" r="8" fill="#facc15"/><text x="26" y="162" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Pitanga's counter</text><text x="388" y="162" font-size="15" fill="#e6edf3" text-anchor="end">about 2 s</text><path d="M26 226H250" stroke="#c084fc" stroke-width="4"/><circle cx="250" cy="226" r="8" fill="#c084fc"/><text x="26" y="210" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">SCARFF</text><text x="388" y="210" font-size="15" fill="#e6edf3" text-anchor="end">batches of 240 s</text><path d="M26 274H374" stroke="#fb8b8b" stroke-width="4"/><circle cx="374" cy="274" r="8" fill="#fb8b8b"/><text x="26" y="258" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Ant Financial</text><text x="388" y="258" font-size="15" fill="#e6edf3" text-anchor="end">a day</text><path d="M26 296H388" stroke="#a9b7c6" stroke-width="2"/><path d="M388 296l-10 -6v12z" fill="#a9b7c6"/><text x="26" y="318" font-size="15" fill="#a9b7c6" text-anchor="start">newer</text><text x="388" y="318" font-size="15" fill="#a9b7c6" text-anchor="end">older</text></svg>
```

## The design question: who may lag and who may not?
With the shelves and the ages on the table, the architecture problem becomes short. Each signal has to go to one of the two paths. On the **payment path** it is exact and spends deadline. On the **preparation path** it is cheap and grows old.

The rule this lesson defends: a signal only goes on the payment path if a delay of seconds **changes the decision** and if it can be updated in one place, with a short operation. Almost nothing passes both conditions. What passes is usually a small counter per account, and the section "Line by line" shows why it is indispensable.

## What stays with the neighbours
Where to put the cut-off, how much each error costs and how many people the desk can serve is in [aula:numantifraude]. The clocks of Pix, how the milliseconds are shared, the plan for when the score is late and what it is fair to tell someone who was held, in [aula:fraudelinha]. Window, delay and state in streams, calmly, in [aula:tempo], [aula:marca] and [aula:estadofluxo]. Writing the event together with the operation, in [aula:outbox]. The whole path of a Pix, in [aula:pixreal]. Isolating this environment because the regulation asks for it, in [aula:regula60]. The plan of the conversation, in [aula:metodosd].

What stays here is the design: where what the bank knows lives, when it is from, and what the bank does when it does not know.

# imagine
## What the flag teaches and what the beach hides
**Where it is right.** The lifeguard does not start counting when someone asks. The count is already done. And the fog does not erase what she knows: it erases the **validity** of what she knows. Changing the flag is an agreed action, and not an improvisation.

**Where it misleads.** Whoever goes into the sea sees the fog too. At the bank, nobody outside notices that the counter has stopped. Not even the system itself, if it does not look at the clock of the state. The beach gives its own warning, and the bank has to build one.

**What it hides.** Three things:

- **The fog does not close everything at once.** You can see the sand and not the deep water. Turning the whole beach red because of one stretch disturbs people for nothing.
- **The view does not come back in one go.** When the fog lifts, the lifeguard takes a while to know again who is where. A green flag at the first ray of sun is too early.
- **People who have never been to the beach need to go in too.** She does not know that person. Not knowing is different from suspecting.

All three become sections: degrading by signal, coming back slowly and handling the empty case.

# preveja
## "Every dashboard is green, so it is working"
Predict: the counter stopped fifteen minutes ago. Which alarms ring? Memory, processor, errors and response time are normal.

None. Peng Huang and colleagues, from Microsoft, gave this situation a name after years of running a cloud: **gray failure**. The common trait is a difference in view. Whoever uses the service suffers from the failure, and whoever should detect it sees nothing [@huang2017, p. 1]. They say it is behind most of the incidents they lived through. It is one company's account, with no numbers in the passage we read.

The way out they propose is to bring the two views closer. For anti-fraud, that means measuring what the **decision** feels. The age of the state, read by whoever decides, at the moment of deciding. A process that publishes "I am alive" every second proves that it publishes. It does not prove that it counted the last Pix.

## "The queue guarantees exactly once"
This sentence appears in almost every interview about data streams. It is true in one sense and false in the one that matters most here.

Apache Flink, one of the most used engines, takes coherent snapshots of the whole state while it works. If it goes down, it returns to the last snapshot and rereads the queue from there. Inside it, each event weighs **once** in the final state. What has already gone outside is another story. Paris Carbone and colleagues use a splendid image: if the output is a printer, going back to the snapshot may print the same text again. Outside, the destination has to accept repetition with no effect or take part in the transaction [@carbone2017, p. 1725].

At Banco Pitanga, the "printer" is the state store, the notice to the customer and the request to hold. Ask of each arrow that **leaves** the engine: if this happens twice, what does the person feel? A counter rewritten with the same value, nothing. A second hold on the same Pix, a great deal.

## "Ten minutes are ten minutes"
The rule says: hold an account that goes past 4 Pix in 10 minutes. Five Pix go out at seconds 50, 200, 350, 500 and 630. From the first to the last there are 580 seconds, less than ten minutes. The rule should fire. Does it?

Many engines approximate the sliding window with several fixed windows, which start every so often. The interval between one start and the next is called the **step**. The program compares the two.

```python rodar
from bisect import bisect_left


def exact(times, size):
    """largest count seen right after each event"""
    return max(i + 1 - bisect_left(times, t - size) for i, t in enumerate(times))


def in_steps(times, size, step):
    start, largest = -size, 0
    while start <= times[-1]:
        inside = sum(start <= t < start + size for t in times)
        largest = max(largest, inside)
        start += step
    return largest


times = [50, 200, 350, 500, 630]
print("exact:", exact(times, 600))
for step in (300, 60, 10):
    print(f"step of {step} s:", in_steps(times, 600, step), "| copies of the window:", 600 // step)
```

With a step of one minute, **none** of the ten copies saw all five. The rule written on paper and the rule that runs are different, and the dashboard shows no error. With a step of ten seconds, the count is right in this case, and the engine now keeps 60 copies of each counter.

The example follows that of João Oliveirinha and colleagues, from Feedzai, who add: the problem can happen with any step, and shrinking it brings performance down [@railgun2020, p. 1-2]. In their test, with 500 events per second, a common engine only stayed within 250 ms at the 99.9th percentile with a step of one minute or more [@railgun2020, p. 5]. The people measuring are the people selling the alternative, so read the number with care. The argument about the count you have checked for yourself.

In the interview: "the rule is ten minutes with a step of one. That can miss an event at the edge. If the rule comes from a regulation or a contract, I use an exact window for that counter and an approximate one for the others".

## "If the state is empty, the account is clean"
Last prediction. The service reads the state of the account and receives nothing. What should it conclude?

There are at least four stories behind the emptiness: the account is new; it is old and hardly moves; the state was deleted during maintenance; the read failed. The first two are facts about the person. The others are facts about the bank. A program that returns zero in all four turns an outage into praise, as [aula:fraudelinha] shows with four characters of code.

The repair is one of design: the state always returns three things, the **value**, the **age** and the **origin** ("calculated", "never seen", "unavailable"). It looks like bureaucracy until the case told in "Break it on purpose", in which a blank field silenced the monitoring of hundreds of thousands of accounts.

# rodar
## What Bento and Yara did with the 45 minutes
The first pass showed the turning point. Here is the whole conversation, with what each stretch bought. The bank and the lines are fictional.

**Minutes 0 to 6. Bento asks.** "What happens to a suspicious Pix: hold, refuse or warn?" Yara: hold for analysis. "Which scam hurts most today?" A taken-over account that is emptied in a minute. That answer is worth more than the volume, because it says that the **minutes** shelf is the one that matters. "Who decides what to do when we do not know?" The risk department. Bento writes that name in the corner of the whiteboard.

**Minutes 6 to 12. The sums.** 8 million a day, 93 a second on average, 741 at the peak. He does not stop at the volume. "Each Pix updates three keys: the account, the device and the destination. That is 2,223 state updates a second at the peak." Yara looks up. Almost every candidate forgets to multiply.

**Minutes 12 to 22. The design in three stages,** as you saw.

**Minutes 22 to 34. Yara picks a point and presses.** The counter has stopped. Bento puts the age next to the state. She goes on: "Great. The counter is **back**. How long until you use the model again?" He answers "straight away" and realises that he guessed. The section about the counter coming back is the sum he did on the whiteboard.

**Minutes 34 to 41. Risks.** Bento names three, in order: the old state with no alarm, the hot account and the difference between training data and production data. For each one, a number to watch.

**Minutes 41 to 45. Close.** "I would start with the local rule and the counter per account. The model comes in later, in shadow. If I had one more hour, I would study the money's destination, which today I only count."

::: exemplo What changed Yara's assessment
**In favour:** he multiplied the keys; put an age on the state; redid an answer out loud when he saw he had guessed.

**Against:** he took a while to separate account, device and destination; he did not talk about what the customer sees.

**A question she kept:** what happens to the new customer, with no state?
:::

## The sum that fits in the corner of the whiteboard
Volume per second is the sum everybody does. The one about state is the one that changes the design. Bento did it in four lines, with invented numbers that he asked Yara to confirm.

1. **How many keys.** 30 million active accounts, 40 million devices and 50 million destinations: 120 million.
2. **How much per key.** Two counters per window, three windows, dates and version: some 200 bytes. That is 24 GB. It fits in the memory of a few machines, and with two copies, 48 GB.
3. **How many writes.** 2,223 a second at the peak. That is little for a key-value store.
4. **How many reads.** The same three keys per Pix, at the same peak. Reads are no more than writes, so **a read-only copy helps little**.

The fourth line surprises. In a shop or a social network, people read far more than they write, and the textbook answer is to add read replicas. Here each payment reads and writes. Whoever recites the recipe loses the point.

What do these numbers decide? That the bottleneck will be neither space nor average throughput. It will be three things the average does not show: the hot key, the return after a stop and the delay of the worst case. The conversation can go straight to them.

If someone asks for a year of history per account, the second line changes size. Send the weeks shelf to a daily calculation that writes only the **summary**. The detail stays in cheap storage, off the path.

## Age has a floor, and no limit below it works
Where does the age of a signal come from? From three delays in a row. The event takes time to reach the counter ($L$). The counter publishes every so often ($W$). And the read takes a little ($d$).

::: teorema Floor and ceiling of the age
If each event reaches the counter within $L$, exactly $L$ in the most unfavourable case considered, if the counter publishes every $W$ and if the read takes $d$, then the age $a$ of the value read lies between
$$ L + d \;\le\; a \;\le\; L + W + d . $$
If the age limit $A$ is smaller than $L + d$, the signal is **never** accepted.
:::

::: demonstracao
Right after a publication, the value already counts everything up to $L$ ago; the read adds $d$. That is the smallest case. Immediately before the next publication another interval $W$ has passed, and the age has grown by exactly that. That is the largest case. Between the two it grows along with the clock. If $A < L + d$, even the smallest possible value exceeds the limit.
:::

The result, in this form, is Amit Rajula's, in a 2026 paper on signals that feed models [@rajula2026, p. 4]. He built the stream with real tools and found the turn where the formula predicted: below the threshold, the rate of wrong decisions went to 35%; above it, to almost zero [@rajula2026, p. 6-7]. It is a single author, without peer review, with an artificial load. The sum can be checked by hand.

Put in Pitanga's numbers, invented: $L = 1.5$ s, $W = 0.5$ s, $d = 0.01$ s. The age on a good day lies between 1.5 and 2 seconds, and the "2 seconds" of the first pass now has an origin. A limit of 1 second, requested by someone zealous in the meeting, would switch the model off **for ever**, with everything working.

The same paper reports two defects that only appeared in the assembled system. In one of them, the counter published **when an event arrived**, and not every so often. A quiet account had its age growing without end [@rajula2026, p. 6]. Think of someone who uses Pix once a month: her state is perfect and looks old. The way out is to measure the age by the **stream**, and not by the account: up to what instant the counter has read the whole queue, whether or not that person made a Pix.

## Where the 60 comes from, if not from a guess
Yara asked "why 60 seconds, and not another number?". The first pass compared three limits by the volume of Pix not seen. You can get closer to the answer by looking at the **pace of the scam**.

Suppose the risk department reconstructed 200 cases of a taken-over account and measured, in each one, how much of the money had left by each instant after the first payment. The numbers are invented.

| Time since the scam's first Pix | Share of the money already gone |
|---|---|
| 5 s | 12% |
| 20 s | 30% |
| 60 s | 55% |
| 5 min | 90% |

The minutes signal only helps **after** it sees the first payments. With an age of 2 seconds, it reaches the scam when little has left, and can still protect about nine tenths. With 60 seconds, it arrives when more than half has gone. The limit of 60 accepts running, on a bad day, with a signal that protects **less than half** of what it used to.

This changes the sentence of the defence. "Sixty seconds, because above that the signal loses more than half its value, and below twenty I would switch modes on ordinary delays, which disturb honest people. If the pace of the scam changes, the number changes." There is data, there is a trade-off and there is a trigger for review.

Two cautions. The table comes from the cases that were **discovered**, and the fastest scam may be exactly the least discovered. And it changes because of the defence itself: whoever is stopped at twenty seconds leaves a record that looks like a small scam. Redo it every six months.

## The counter is back, and the bank stays blind for forty minutes
Now Yara's question. The counter was stopped for 900 seconds. The events were not lost: they waited in the queue. It comes back and has to read what piled up **while new ones arrive**.

::: teorema Time to catch up
A reader stopped for $S$ seconds, with a constant arrival of $\lambda$ events per second and capacity $\mu > \lambda$, empties the queue in
$$ T = \frac{S\,\lambda}{\mu - \lambda} $$
seconds after it comes back. If $\mu \le \lambda$, never.
:::

::: demonstracao
On return there are $S\lambda$ events in the queue. Each second $\mu$ leave and $\lambda$ enter: the queue shrinks by $\mu - \lambda$ per second. It reaches zero when $S\lambda = (\mu-\lambda)T$. If $\mu \le \lambda$, it does not shrink.
:::

Whoever designed the system chose $\mu$ with room for the peak, say 1,000 a second for 741. The margin looks good: 35%. The program compares three ways of coming back.

```python rodar
def catch_up(stopped, arriving, serves):
    """seconds until the accumulated queue is gone"""
    if serves <= arriving:
        return None
    return stopped * arriving / (serves - arriving)


stopped, window = 900, 600
print("arrive serves | read all | window only | start afresh")
for arriving in (93, 400, 741):
    for serves in (800, 1000, 3000):
        everything = catch_up(stopped, arriving, serves)
        short = catch_up(window, arriving, serves)
        print(
            f"{arriving:>6} {serves:>6} |"
            f" {everything / 60:>4.0f} min |"
            f" {short / 60:>7.0f} min |"
            f" {window / 60:>6.0f} min"
        )
```

Read the row with 741 and 1,000. The outage lasted 15 minutes, and **the return takes 43**. The bank spends almost an hour on the local rule because of a quarter of an hour's stop. At dawn, with 93 a second, the same outage is resolved in under two minutes. It is the same machine and the same code. The margin for withstanding the peak is not the margin for **recovering** at the peak.

The other columns show two good ideas:

- **Only the window.** The counter is for the last 10 minutes. What happened 14 minutes ago does not enter the count. Skipping those events shortens the return to 29 minutes.
- **Start afresh.** Switch on an empty counter that reads only what arrives now. In 10 minutes it has seen the whole window and is right, whatever the queue.

The third looks like magic and has a price: during those 10 minutes it **undercounts**. The age is excellent, and the value is incomplete. A system that only looks at the age would accept it. That is why the state also has to declare since when it has been counting. The sturdiest design uses two readers, one that starts afresh and one that rereads, and keeps whichever finishes first.

```svg alt="Timeline: 15 minutes of stopped counter, followed by three ways of coming back: reading everything takes 43 minutes, reading only the window takes 29 and starting from zero takes 10" legenda="The red part is the outage, the same in all three. The yellow one is the time still spent on the local rule after the counter came back, at the peak."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">After 15 minutes stopped, at the peak</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">read the whole queue</text><rect x="14" y="68" width="88" height="24" rx="4" fill="#fb8b8b"/><rect x="102" y="68" width="254" height="24" rx="4" fill="#facc15"/><text x="58.25" y="85" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="229.35000000000002" y="85" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">43</text><text x="14" y="118" font-size="15" fill="#e6edf3" text-anchor="start">read only the last 10 minutes</text><rect x="14" y="126" width="88" height="24" rx="4" fill="#fb8b8b"/><rect x="102" y="126" width="171" height="24" rx="4" fill="#facc15"/><text x="58.25" y="143" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="188.05" y="143" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">29</text><text x="14" y="176" font-size="15" fill="#e6edf3" text-anchor="start">start again from zero</text><rect x="14" y="184" width="88" height="24" rx="4" fill="#fb8b8b"/><rect x="102" y="184" width="59" height="24" rx="4" fill="#facc15"/><text x="58.25" y="201" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="132.0" y="201" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">10</text><rect x="14" y="226" width="16" height="14" rx="3" fill="#fb8b8b"/><text x="38" y="238" font-size="15" fill="#fb8b8b" text-anchor="start">stopped</text><rect x="176" y="226" width="16" height="14" rx="3" fill="#facc15"/><text x="200" y="238" font-size="15" fill="#facc15" text-anchor="start">still on the rule (min)</text></svg>
```

The sentence for the interview: "**I size the counter for the return, and not for the peak**. If I want to be back within five minutes of a fifteen-minute stop, I need four times the arrivals". The sum: $900 \cdot 741/(\mu - 741) = 300$ gives $\mu = 2{,}964$, exactly $4\lambda$.

::: limite What the sum hides
Constant arrival does not exist, and the peak may rise during the outage, because people try again. Rereading also weighs on other parts, such as the state store, which receives writes four times faster. And reading capacity tends to fall right after an outage. Adriano Vogel and colleagues brought down parts of three stream engines and measured the return. One of them did not recover completely within the five-minute window in 4 out of 10 of the larger failures [@vogel2024, p. 10]. Versions change; measure yours.
:::

## Coming back needs a rule too
The counter is almost up to date. The age goes from 63 seconds to 57, back to 64, down to 59. With a single limit, the system switches mode at each read. Two identical people, in the same minute, receive different answers.

```python rodar
def switches(ages, leave, back):
    """leave: age that turns the rule on; back: turns it off"""
    rule, n, in_rule = False, 0, 0
    for age in ages:
        new = age > (back if rule else leave)
        n += new != rule
        rule = new
        in_rule += rule
    return n, in_rule


ages = [2, 30, 58, 63, 57, 64, 59, 66, 58, 61, 40, 8, 3]
print("a single limit:", switches(ages, 60, 60))
print("leave at 60, back at 20:", switches(ages, 60, 20))
```

With one limit, there were 8 switches in 13 reads. With two, the rule comes in at 60 seconds and only leaves when the age falls to 20: 2 switches. The price is in the second number: 8 reads on the rule instead of 4. You stay longer in the cautious mode in exchange for behaviour that somebody can explain.

In the room, the phrase is "I go in fast and come out slowly". The name is **hysteresis**, and a refrigerator's thermostat does the same thing.

# linhas
## The normal two seconds have a blind spot too
Line 4 of the case says that the model can see with up to 60 seconds of delay. It is worth looking at what fits inside the **normal** delay, the 2-second one.

An account taken over by someone else can make several payments in quick succession. Each one reads the state, and the state has not yet counted the previous ones. To the decision, all of them look like the first of the day.

::: teorema What the delay hides
If the state has age $a$ and an account's payments arrive at no more than $r$ per second, the count read may be below the true one by up to $\lceil r\,a \rceil$ payments. A limit of $k$ payments per window, checked only against the delayed state, may let through up to $k + \lceil r\,a \rceil$.
:::

::: demonstracao
The state counts everything up to instant $t - a$. What is missing are the payments made after that, in an interval of length $a$. At most $\lceil r\,a \rceil$ payments fit in it. The system only stops when the value read reaches $k$, and at that moment the true count may be larger by exactly that difference.
:::

The defence has two pieces. The first lowers $r$: the bank **processes one payment at a time per account**, which the balance already demands. The second takes one counter off the slow path. A small number per account, how many Pix and how much money in the last few minutes, is updated **in the same place and in the same operation** that reserves the balance. There is no delay, because there is no copy.

Does this contradict the decision of the first pass? There, what was refused was counting in the payments database with a heavy query over the history. Here you add one to a row that was going to be written anyway. One reads hundreds of records; the other touches one.

The Feedzai team arrived at a similar solution for the summary per card. The new value goes first to memory, where the next purchase reads it, and only afterwards, without waiting, to disk. They say that avoiding the synchronous write was indispensable for meeting the deadline in the worst cases [@branco2020, p. 7, 9]. The price is hidden: if the machine goes down before the write, that piece of memory is lost, and somebody has to rebuild it from the queue.

```svg alt="Two counters for the same account: a small exact one, next to the balance, on the payment path; and a rich delayed one, fed by the event queue" legenda="The decision reads both. The small one catches the quick succession, and the rich one catches what departs from habit. If the rich one grows old, the small one still holds."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="12" y="18" width="96" height="54" rx="9" fill="#3d2738" stroke="#f472b6" stroke-width="2" /><text x="60" y="50" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Pix</text><rect x="148" y="18" width="112" height="54" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2" /><text x="204" y="50" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Decision</text><rect x="300" y="18" width="88" height="54" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="344" y="50" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">answer</text><rect x="148" y="112" width="112" height="58" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="204" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Counter</text><text x="204" y="157" font-size="15" fill="#34d399" text-anchor="middle">exact</text><rect x="276" y="112" width="112" height="58" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="332" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">State</text><text x="332" y="157" font-size="15" fill="#c084fc" text-anchor="middle">up to 60 s</text><rect x="12" y="214" width="96" height="54" rx="9" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="60" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Queue</text><rect x="276" y="214" width="112" height="54" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2" /><text x="332" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Counting</text><path d="M108 45H138" fill="none" stroke="#a9bdd3" stroke-width="2.5" /><path d="M148 45l-10 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M108 45H138"/></circle><path d="M260 45H290" fill="none" stroke="#a9bdd3" stroke-width="2.5" /><path d="M300 45l-10 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M260 45H290"/></circle><path d="M204 112V82" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M204 72l-6 10h12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M204 112V82"/></circle><path d="M332 112C332 88 270 96 246 80" fill="none" stroke="#c084fc" stroke-width="2.5" /><path d="M238 73l5 11 7 -9z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" repeatCount="indefinite" path="M332 112C332 88 270 96 246 80"/></circle><path d="M60 72V204" fill="none" stroke="#a9bdd3" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M60 214l-6 -10h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M60 72V204"/></circle><path d="M108 241H266" fill="none" stroke="#a9bdd3" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M276 241l-10 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M108 241H266"/></circle><path d="M332 214V180" fill="none" stroke="#a9bdd3" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M332 170l-6 10h12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M332 214V180"/></circle><text x="188" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">copy of the event</text></svg>
```

## How to measure the age without trusting the one that aged
If the counter itself reports its age, who gives warning when it stops? A stuck process does not update the notice that it is stuck. The measurement has to come from outside.

The most honest technique is a **probe event**. Every second, an independent program puts on the queue a fake payment, from a test account, with the time inside it. It crosses the same path as the others. The service that decides reads the state of the test account and subtracts: now minus the time of the last probe counted. That difference includes queue, counting, writing and reading. If any piece stops, the number grows on its own.

Four precautions keep the probe from lying. One probe **per partition**, because a stopped part hides in the average. The clock that stamps the time and the one that compares it have to agree; measure the difference between them. The test account stays out of reports and rules. And the absence of the probe is the worst case, and not "no data".

Notice the role of the reader. The age is checked by **whoever decides**, at the moment of the decision, and not by a dashboard that someone looks at later. The alarm wakes the team. The check protects the customer while the team has not woken up.

## Reading the state is where the deadline tends to break
The case sets aside 10 ms to read the state and 40 for the model. Intuition says the model is the danger. The same Feedzai paper says that, in their common installations, a payment takes 2 to 3 ms on average, and that the largest source of delay at the high percentiles was **fetching profiles from external systems** [@branco2020, p. 9]. The model is arithmetic in memory. The state is a trip over the network.

Three decisions follow. Fetch the three keys, account, device and destination, at the same time, and not one after another. Give each fetch its own deadline, shorter than the total. And treat the one that did not come back as a missing signal, with a name, instead of bringing the whole decision down. The sum of why three fetches together are slower than one is in [aula:cauda].

## Where the decision lives: inside the payment or in a service alongside?
The whiteboard shows a box called "Decision". Yara may ask whether it is a separate program. Both answers have defenders, and the difference shows on a bad day.

| | Inside the payment program | Separate service |
|---|---|---|
| Network trip | None to decide; only to read the state | One more, with its own worst case |
| Changing a rule | Means updating the payment, unless the rule comes from outside | Changes on its own |
| If the decision breaks | It may take the payment with it | The payment continues, in minimum mode |
| Who answers at three in the morning | The payments team | The risk and data team |
| Using it for cards and bills too | Copy | Call |

There is an arrangement in the middle, which Pitanga adopts. The separate service decides on an ordinary day. The payment program carries inside it a **small** version: the exact counter, the ceilings and the rules of the minimum mode, updated every hour. If the service does not answer within 100 ms, the version inside decides there and then, without asking anyone for anything.

The detail matters because the local rule is what is left when the network fails. If it lives on the other side of the network, it vanishes too. The test is direct: unplug the cable between the two and make a Pix. The price of the arrangement is keeping two versions of a rule, and one day they will drift apart. Record which version decided and compare the two every night.

## Splitting the hot account brings back the problem of the repeat
The challenge of the first pass split the popular recipient's counter into three parts. The repair in "Break it on purpose" kept the identifiers already seen. Put the two together and a defect appears that neither has alone.

The repeated event arrives again. Which of the three parts does it go to? If the parts take turns, probably to **another**, which never saw it.

```python rodar
from random import Random
from zlib import crc32


def count(events, parts, choose):
    seen = [set() for _ in range(parts)]
    load = [0] * parts
    for n, pix in enumerate(events):
        p = choose(n, pix) % parts
        load[p] += 1
        seen[p].add(pix)
    return sum(len(v) for v in seen), load


def make(n):
    paid = [f"pix-{i}" for i in range(n)]
    events = paid + paid[::10]
    Random(5).shuffle(events)
    return paid, events


paid, events = make(9000)
ways = {
    "round robin": lambda n, pix: n,
    "by the Pix code": lambda n, pix: crc32(pix.encode()),
}
print("real payments:", len(paid))
for name, way in ways.items():
    total, load = count(events, 3, way)
    print(f"{name}: total {total}, load {load}")
```

With round robin, the load is perfect, and the total counts 621 payments that did not exist. Choosing the part by the **code of the Pix itself**, the repeat always falls where the original fell, and the count comes to 9,000. The load comes out slightly uneven, and that bothers nobody.

::: teorema Splitting without losing the repeat
If the part of each event is a function of its identifier alone, and each part ignores identifiers it has already seen, then the sum of the parts is the number of distinct identifiers, with any repetition and in any order.
:::

::: demonstracao
All the copies of an identifier go to the same part, because the function always gives the same answer. In that part, the first copy adds one, and the others, zero. Each identifier contributes exactly one, in exactly one part. The sum over the parts is the quantity of identifiers.
:::

There is a cleverer technique for balancing load, in which each message chooses the emptier of two parts. Muhammad Nasir and colleagues measured gains of up to 60% in throughput on a real system [@nasir2015, p. 1]. It serves for counts in which repetition does no harm. Here, two copies of the same Pix may choose different parts. Use it only with repetition removed **beforehand**. It is the kind of conflict between two good ideas that an experienced interviewer looks for.

## How long to remember what has already been seen
Keeping every identifier for ever does not fit. Keeping too few lets the repeat in. How many to keep?

::: teorema Remembering one window is enough
A counter adds up the events whose **instant of occurrence** is in the last $W$ seconds of the stream's clock, and discards older ones on arrival. If it keeps the identifiers of the events that occurred in the last $W$ seconds, no repeat is counted twice, however late it arrives.
:::

::: demonstracao
Take a repeat of an event that occurred at instant $o$. When it arrives, the stream's clock reads $m$. If $o < m - W$, it is old and is discarded without counting. If $o \ge m - W$, the original's identifier is still kept, because the memory covers exactly that interval, and it is recognised.
:::

The proof depends on one word: **occurrence**. If the counter uses the time of arrival, a Pix from 14:00 delivered again at 14:20 looks new. With the time at which the fact happened, it is old and leaves. The saving is large: at the peak, $741 \times 600 = 444{,}600$ identifiers. At 40 bytes each, as a guess, that is under 18 MB. It fits in the memory of any machine.

What is lost are the **new** events that arrive more than ten minutes late. They do not enter the minutes count and need to enter the weeks one. Count them: if there are many, there is an outage further along the queue that nobody saw.

## Wait for the late event or decide with what there is?
In reports, people usually wait for the window to close before publishing a correct number. Whoever decides about a payment cannot. Tyler Akidau and colleagues, from Google, wrote the model that separates two questions: which window the fact happened in, and **when** to publish the result, knowing that it may change. They cite abuse detection as an example in which most of the data now is worth more than all of it later [@akidau2015, p. 1802].

For Pitanga, this becomes three rules. The minutes counter always publishes, without waiting. The weeks one waits and closes in the small hours. And the **decision taken is not rewritten** when the late event arrives. It opens a check, as in [aula:fraudelinha].

## The snapshot of the state decides how much is reread
If the counter's machine breaks, the state in memory vanishes. The engine returns to the last **snapshot** written and rereads the queue from there. How often should it take the snapshot?

Call the interval $I$ and the time to replace the machine $R$. The break falls at any point in the interval, so, on average, $I/2$ worth of events already counted is reread, plus those that arrived during $R$. The average return takes

$$ T = \Big(\frac{I}{2} + R\Big)\frac{\lambda}{\mu-\lambda} . $$

With a snapshot every 10 minutes, replacement in 1 minute and the numbers of the peak, that is $360 \times 2.86 \approx 1{,}030$ seconds, 17 minutes. With a snapshot every minute, $90 \times 2.86 \approx 257$, a little over 4 minutes. A frequent snapshot costs constant writing, and keeping only what changed since the previous one reduces that cost, a feature that Flink describes [@carbone2017, p. 1724].

Notice what the formula does **not** reward. Lowering the snapshot from 10 seconds to 1 changes almost nothing, because $R$ dominates. Replacing the machine faster or raising $\mu$ yields more. Before fine-tuning a number, see whether it is still the largest term.

## Rule and model age at different paces
Why keep handwritten rules, if the model gets more right? The common answer is "because they explain better". There is a stronger architectural reason: **the time it takes to change**.

A new scam appears on Tuesday. The model only learns after someone labels it, and labels arrive over weeks. In Ant Financial's system, the model is rebuilt every day, and the authors explain that they do not train on the spot because labels come late, from people's feedback [@titant2019, p. 7]. A rule written on Tuesday afternoon protects on Tuesday evening.

Haste charges for itself. A new rule is production code that holds people's money. It needs the same care: run first in **shadow**, counting whom it would hold; have an owner and an expiry date; apply to a small share before applying to everybody; and be possible to switch off in a minute. Rules without an expiry pile up, and two years later nobody knows which of them traps Noêmia.

In the design, that is a box: a single place from which the decision reads the rules in force, with a version. If each service keeps its own copy, there are minutes in which two people are judged by different books.

## The model trained on a state that nobody would have seen
Line 1 of the case hides an earlier stage: somebody trained the model on the history. From what instant was the training data?

The table has three values of the counter for account A. The one from 10:19 only became **visible** at 10:22, because of the stream's delay. Two Pix from account A, at 10:05 and at 10:20. Which count should be used for training?

```sql rodar
create table payment(id int, account text, moment time);
insert into payment values
 (1, 'A', '10:05'), (2, 'A', '10:20'), (3, 'B', '10:20');
create table state(account text, n int, made time,
  visible time);
insert into state values
 ('A', 1, '10:00', '10:01'), ('A', 4, '10:19', '10:22'),
 ('A', 9, '11:00', '11:01'), ('B', 2, '10:10', '10:11');
select p.id,
  (select arg_max(n, made) from state s
    where s.account = p.account) as latest,
  (select arg_max(n, made) from state s
    where s.account = p.account and made <= p.moment) as made_by,
  (select arg_max(n, made) from state s
    where s.account = p.account
      and visible <= p.moment) as as_read
from payment p order by p.id;
```

Three answers for the 10:20 Pix. The first column uses the last value that exists: 9, calculated **forty minutes after** the payment. That is peeking at the future. The model learns that frauds have a high count, because the high count came after the fraud, and it shines in the test.

The second uses what had already been calculated by then: 4. It is the correction that almost every guide recommends. But at 10:20, in production, the service would read **1**, because the 4 was not yet visible. The third column is the honest one. A model trained with the second expects a world more up to date than its own.

The defect has an even more common version, in which the two teams use the same word for different things. Xuanhe Zhou and colleagues cite a fraud case at a digital bank: in the service, "account balance" was the current one; in training, the previous day's. And they report that checking consistency between the two sides can take months, up to a year [@zhou2025, p. 2].

The most direct defence is not to reconstruct: **write down, at each decision, what the service read**, with value and age. That record is the best training set there is, because it is the world the model will meet. It is also the evidence for the review a customer may ask for [@lgpd, art. 20]. The cost is keeping personal data with a time limit and an owner, as in [aula:lgpd].

## Degrade by signal, and not the whole system
"Model or rule" is a light switch. With three shelves, you can do better. Write the table with the risk department, on a calm day.

| What is good | Mode | What is done | What is lost |
|---|---|---|---|
| Everything | Full | Model and rules | Nothing |
| Minutes old; weeks and exact counter good | Without minutes | A **reduced** model, trained without those signals | The burst across accounts and devices |
| Only the exact counter | Local | Amount, new destination and limit per account | The person's habits |
| Model not answering | Rules | The rules, with whatever signals there are | What only the model combines |
| Not even the exact counter | Minimum | A low ceiling per payment, and the rest waits for confirmation | Almost everything; call someone |

Three details separate the good table from the handsome one. **Each row was rehearsed**, by switching the signal off on purpose. **The mode goes into the record** of each decision. And **the mode does not apply to the whole bank** if the problem is in one part: if partition 7 of the counter fell behind, only its accounts change mode. Age is measured per partition, and the worst partition is the one that matters, not the average.

The National Monetary Council's resolution includes, among the requirements for those connected to financial market systems, controls to **prevent, detect and respond** to fraud [@cmn4893, art. 3-A, II]. The text does not say how. A rehearsed table, with an owner and a record, is one way of showing that the control exists even when something is down. That reading is this lesson's.

# quebre
## A blank field silenced the monitoring for almost three years
In October 2012, a large Australian bank merged data from two systems. A field that said whether the account was personal or commercial was left **empty** in 778,370 accounts. The automatic rules for monitoring money laundering depended on that field. Without it, they did not work as they should on those accounts [@cba2018, p. 11].

Nothing went down. The system ran every day and raised alerts about the other accounts. The error was found in June 2014. The cause was corrected in September. Filling in **all** the affected accounts only finished in October 2015. The document, signed by the bank and the regulator, says that the number of transactions left unmonitored is unknown, and attributes the delay to a lack of assurance processes [@cba2018, p. 11, 20].

This is monitoring for laundering, done after the payment, and not the anti-fraud of this case. The anatomy is the same. Read it with the lesson's tools:

- The state was **present and incomplete**, and nobody told the two apart.
- The rule, faced with the blank, stayed **silent**. The silence was read as "nothing suspicious".
- The repair had three dates: finding it, stopping the error and **redoing the past**. The third was the longest. Whoever plans only the first two promises half.

The test that would catch this is cheap: every day, how many **active** accounts were not assessed by any rule? The number should be close to zero. It does not look at the quality of the alert. It looks at whether someone was left out.

## The new kind of event that nobody announced
The same document brings a second case, even closer to an event stream. The bank created a new code, 5000, for certain cash deposits at the machines. It was meant to fix an error message on the customer's screen. The process that looked for large deposits, to report them to the authority, went on searching for only the two old codes.

From November 2012 to September 2015, **53,506** mandatory reports failed to go out. It was the authority that noticed, when it looked for two that should have arrived [@cba2018, p. 10].

Change the names. The Pix team creates a new kind of payment, by tapping the phone. The risk counter filters by kind and ignores it. The count stays low **for whoever uses the novelty**, and the latency dashboard looks splendid. The defence is a rule at the edge of the counter: an unknown kind is not ignored, it goes to a list with an alarm. And an agreement about the event, between those who produce and those who consume it, the subject of [aula:sdcontrato].

The penalty agreed between the bank and the regulator, for a larger set of failures than these two, was 700 million Australian dollars, subject to the court's approval [@cba2018].

## Rereading the queue holds the customer again
The counter is back and is rereading 40 minutes of events. The team, proudly, used the same program that decides. It rereads Socorro's Pix from 14:05, already completed, finds the count high and orders a **hold**. At 14:50 Socorro receives a notice about a payment that she made, and that has already arrived.

Rereading is safe for what only **counts**. It is dangerous for what **acts**. Separate the two into different programs: one updates state, and the other takes decisions and never reads the past. If you need to reread with the one that acts, to correct decisions, do it with the actions switched off and a person looking at the list of what would change.

## A supplier's number is not your number
This lesson cites work from Feedzai, Ant Financial, eBay and a Belgian payments company. All of it was written, wholly or in part, by whoever built what it measures. The Railgun prototype was tested with 500 events a second, on one computing machine, with no replica in the queue [@railgun2020, p. 5]. The authors themselves say that recovery after failure still had to be validated [@railgun2020, p. 6]. It is exactly the part that decides your Friday night.

That does not make the texts useless. The **mechanism** they describe, such as the stepped window that misses an event, can be checked on paper. The **performance** can only be checked at your own place. In an interview, cite the mechanism and say that you would measure the number.

And part of the literature is missing. Almost nothing we read describes the outage of an anti-fraud system, how long it lasted and what was lost. Companies publish what worked. The absence is information: when someone says "nobody has that problem", the most likely thing is that nobody published it.

## The new customer has no state, and that is not a crime
Noêmia opened her first account yesterday to receive her salary. All her shelves are empty. If the system treats empty as suspicious, she will be stopped at every purchase of the first week, exactly when she is deciding whether to trust the bank. If it treats empty as clean, whoever opens accounts to receive scam money is grateful.

Neither. "Never seen" is a third value, with a rule of its own: initial limits explained when the account is opened, which grow with use; light confirmations; a fast review path. The reduced model, trained only on new accounts, tends to serve her better than the full one with holes in it.

Measure the result by age of account. If first-week accounts are held far more often, the problem may be the design of the state, and not their behaviour. Why the same cut-off weighs more on those with little history is proved in [aula:fraudelinha].

## Whoever shares the device shares the suspicion
State per device is one of the most useful signals and one of the most unfair. A phone used by three people in the family, a library computer, the residents' association's machine: to the counter, it is "one device with many accounts". It is the same picture as a phone used for scams.

The key does not know the difference. Whoever decides has to combine: a shared device **and** old accounts behaving as they always do is a household. A shared device **and** accounts opened in the same week, all sending to the same destination, is another conversation. And the mark on the device has to **expire**. A phone sold at a market cannot carry to its new owner what it did with the old one.

## The defence must not bring down what it defends
Kenji, from operations, made the right request at the start of the lesson: no heavy sums in the payments database. There are other ways for the protection to become the cause of the outage.

**Sharing resources.** The counter and the balance on the same server compete at the worst hour. The small exact counter lives next to the balance. The rich one does not.

**Trying again without limit.** The state service is slow, the decision tries again, and the load doubles on something that was already slow. One attempt, with a short deadline, and then the degraded mode. The cycle in which retrying sustains the outage is in [aula:breaker].

**Rereading at full force.** Coming back at four times the speed writes four times more into the state store, which is the same one the decisions read. The counter's recovery delays payments that were fine. Give the rereading a speed ceiling, and treat the return time as a choice: faster for the state or calmer for whoever is paying now.

All three have the same shape. A slow path and a fast one meet in a resource that nobody designed as shared. On the whiteboard, circle each box touched by both. Those are the places to ask "and if this one gets slow?".

## When not to build this
Two paths, a queue, a snapshot, three shelves and five modes ask for a team on call. A credit union with 50 thousand Pix a day has fewer than one a second on average. A counter in the database itself, with a good index, answers in a few milliseconds, always up to date, with no queue at all. The option refused in the first pass is the **right** one there.

Another way out is to use the service of someone who has already built it, from the central cooperative or a supplier. The age of the state, the modes and the record are still your questions, now in the contract. "What was the age of the state in the worst minute of last month?" is a good question for a supplier, and the reaction to it says a lot.

The signal for changing is a measurement: reading the history has begun to weigh on the payment's deadline, or the missing signals live outside your database. Before that, the big design is a cost without an owner. Saying so out loud, in an interview that was expecting boxes, usually counts in your favour.

## What the dashboard shows and what it should show
| The common dashboard | What it does not see | The number that is missing |
|---|---|---|
| Response time | That the answer used old data | Age of the state at the read, per partition, in the worst case |
| Process alive | That it no longer counts anything | Distance to the end of the queue, in seconds |
| Alerts per hour | That a group of accounts was left out | Active accounts not assessed |
| Model precision for the month | That half of the decisions were by rule | Share of decisions in each mode |
| Service errors | That the blank became zero | "Never seen" and "unavailable" reads |

The right-hand column fits in a five-line dashboard. In an interview, naming two of them already shows that you have run something.

# agora
## The sheet that goes with the design
One page, filled in before the first line of code exists. The values are Pitanga's, invented.

| Question | Answer |
|---|---|
| Decision deadline | 150 ms; the path uses 75 in the common case |
| Keys | Account, device and destination |
| Signal that may not lag | Quantity and sum per account, next to the balance |
| Maximum age of the minutes | 60 s to leave the model, 20 s to come back |
| Maximum age of the weeks | 36 hours |
| Measured floor of the age | 1.5 s on an ordinary day |
| What the state returns | Value, age, since when it counts and origin |
| Return target | 5 minutes after a 15-minute stop, at the peak |
| Counter capacity | 3,000 events a second, because of the target above |
| Repeat | Ignored by the Pix code, within the 10-minute window |
| Hot account | Split by the Pix code, only above 100 a second |
| Modes | Full, without minutes, local, rules, minimum; each rehearsed monthly |
| What is recorded per decision | Signals read, age of each, mode, version of the rule and of the model |
| Owner and expiry | Risk department; expires in six months or after each outage |

The row "measured floor of the age" stops anyone from asking for an impossible limit. The "return target" justifies the size of the machine. They are the two that almost no document has.

## Lines for the difficult passages
**When placing the first box.** "Before speed: which piece of information decides this case, and how old may it be?"

**When separating the paths.** "This one prepares, this one decides. They only meet here, in the state. If the lower one stops, the upper one carries on, and knows it has old information."

**When caught without an answer.** "I said the return was immediate, and it is not. Let me do the sum: the queue holds 900 seconds of events."

**When refusing something.** "We can count everything on the spot. The price is a long read in the system that moves the money. For 50 thousand a day, I would accept it."

**When closing.** "What I would measure in the first week is the age of the state at the read, per partition. If it is bad, nothing else I drew matters."

## Seven questions Yara still has
**"And if the volume doubles?"** The average goes to 185 and the peak to 1,482. The state in memory hardly changes, because it depends on how many accounts exist, and not on how many Pix they make. What breaks first is the return: with the same machine of 3,000, a 15-minute stop goes from 5 to 15 minutes.

**"Why not ask a language model?"** The deadline is 150 ms, the decision has to repeat identically in a review, and the case is about counting and comparing. Such a model can help the analyst summarise the history, off the path, with the decision in her hands.

**"Won't the fraudster discover your rule?"** They will test it. That is why the limits are not kept in a public place, vary by account and look at the set of signals. The message to the customer gives the kind of reason. And the rule has a short life.

**"You keep all this about every person?"** Each signal has a purpose and a time limit. The minutes counter erases itself. The record of the decision stays while it can be contested. What nobody uses leaves the design.

**"And if the model is wrong about a whole group?"** We measure unfair holds by age of account and by region, with a sample reviewed by people. If the difference goes past what was agreed, the group goes back to the rules while it is investigated.

**"Who switches this off at three in the morning?"** The person on call can move to a **more** cautious mode alone. For a less cautious mode, it takes two people, and it is recorded.

**"What did you leave out?"** Mule accounts, which receive and pass on; recovering the money; the scam in which the victim herself confirms. The first asks for a look at the network of destinations. The last, no count solves, and [aula:fraudelinha] shows why.

## The same question at three heights
Yara asks: "And if the state service goes down?". Three correct answers, at different heights.

**Someone starting to design.** "I use the local rule by amount." Right and short. It shows that a plan exists.

**Someone who has operated.** "It depends on the signal. The exact counter lives next to the balance and carries on. I lose the minutes and the weeks, and fall into local mode, per partition. The dashboard shows the share in each mode. When it comes back, I wait for the age to fall to 20 seconds." It shows that the outage has parts and that the return is an event.

**Someone who answers for the whole.** All that, and more: "That trade-off belongs to risk, and not to me. I took three options with expected loss and people stopped, she chose and will reassess in six months. The minimum mode affects those with little history more, so I agreed a fast path with customer service. And we rehearse once a month, because a plan that does not run does not exist".

The height does not come from more technology. It comes from how many people fit in the answer.

## Exercises
::: exercicio 1. Which shelf?
Say whether each signal belongs to now, minutes or weeks, and what happens if it lags by a day. (a) Is the device the usual one? (b) The destination received from 40 different accounts in the last hour. (c) The amount is double the largest ever sent. (d) The customer has changed her password a moment ago.
:::
::: solucao
(a) The device used comes in the request, **now**; the list of usual ones belongs to the **weeks**. With a day's lag, a device new yesterday looks strange: a slight nuisance.

(b) **Minutes**. With a day's lag, the signal is useless.

(c) The amount belongs to now; the largest ever sent, to the **weeks**. With a day's lag, it is almost always still right.

(d) It looks like weeks and belongs to the **minutes**, or even to the exact path. The password change followed by a high Pix is what matters, and the interval may be seconds. It is the classic mistake of classifying by subject, and not by the speed at which the signal loses value.
:::

::: exercicio 2. The zealous limit
A signal arrives within 4 s, is published every 10 s and the read takes 0.05 s. The risk department asks for a maximum age of 12 s. For what fraction of the time will the signal be accepted? And with a limit of 4 s?
:::
::: solucao
The age goes from 4.05 to 14.05 s, growing along with the clock. Since reads fall at any point in the cycle, the fraction accepted with 12 s is $(12 - 4.05)/10 = 79.5\%$. In a fifth of the decisions the model will be without the signal, with everything working.

With 4 s, never: the floor is 4.05. To meet the 12 s always, publish every 7.95 s or less. The conversation with risk changes from "we cannot" to "we can, and it costs publishing a little more often".
:::

::: exercicio 3. When can you leave the rule?
A stop of 900 s, arrival of 741 a second and capacity of 1,000. At what moment, after the return, does the age fall to 60 s? And to 20 s? Assume the queue is read in order.
:::
::: solucao
After $t$ seconds, the queue holds $900 \cdot 741 - 259\,t$ events. The age is the time those events represent: the queue divided by 741, that is, $900 - 259t/741$.

For 60 s: $t = 840 \cdot 741/259 \approx 2{,}403$ s, 40 minutes. For 20 s: $880 \cdot 741/259 \approx 2{,}518$ s, 42 minutes. Hysteresis cost less than two minutes in this return. It is cheap here, because at the end the age falls quickly.
:::

::: exercicio 4. The counter that starts afresh
A counter with window $W$ starts empty at instant 0 and receives every event from then on, with no delay. Prove that, from instant $W$ onwards, it is right. Before that, in which direction does it err? What does this imply for a rule that holds when the count goes past $k$?
:::
::: solucao
At instant $t \ge W$, the window is $[t-W, t]$, contained in $[0, t]$. The counter received every event from that period, so the count is exact. For $t < W$, the events of $[t-W, 0)$ are missing, and it can only count **too few**.

A rule of the kind "went past $k$" therefore never holds anyone by mistake during the restart, and may let things through. It is a known error, on one side only and with a time to end. You can compensate by lowering $k$ during those minutes, and saying so in the record. For a rule of the kind "the account usually has movement and today had none", the error turns to the other side.
:::

::: exercicio 5. Two parts or three?
The hottest account receives 222 events a second, and each part can take 100. With three parts chosen by the Pix code, the average load is 74. The team proposes two larger parts, of 120 each, so as to add up fewer at the read. Which number is missing before deciding?
:::
::: solucao
The load on two parts would average 111, for a ceiling of 120: a margin of 8%. Three numbers are missing. The **variation** of the load in the worst second, because 222 is an average of the peak. The cost of the **return**: with an arrival of 111 and a capacity of 120, a 15-minute stop takes $900 \cdot 111/9 = 11{,}100$ s to resolve, more than three hours. And the recipient's expected growth.

The second number ends the discussion. With three parts of 120, the return takes $900 \cdot 74/46 \approx 1{,}448$ s, 24 minutes. Adding up three counters at the read costs a millisecond. The split is decided by the return, as is the capacity.
:::

## A qualifying case
::: exercicio 6. Banco Pitanga's Friday
Bento got the job. Six months later, on a payday Friday, the facts:

- At 18:05 the minutes counter stopped. At 18:06 local mode came in, as planned.
- The local rule approves low amounts and holds the rest. In 40 minutes, 38 thousand Pix went to an analysis queue that serves 300 an hour.
- At 18:40 someone restarted the counter from empty. The age fell to 2 seconds, and the model came back at 18:41.
- Between 18:41 and 18:50, 112 payments went through from a scam that sends several Pix in a row from the same account.
- The exact counter, next to the balance, had been off since an update in May. Nobody had noticed.
- The latency dashboard stayed green the whole time.
- The director wants, by Monday, "the cause and the correction". A colleague suggests raising the age limit to 30 minutes, "so that it does not happen again".

Write the analysis on one page. Separate what happened, why each protection did not protect and what changes, in order.
:::
::: solucao
More than one order is defensible. A good answer goes through these points.

**There were two outages, and the second was the expensive one.** The 18:05 stop had the right mode. The fraud damage began at 18:41, when the bank **thought** it was back. The empty counter had a good age and an incomplete window until 18:50. The decision looked only at the age.

**The first correction is a field.** The state declares since when it has been counting. The model only comes back with a good age **and** a complete window. It is small and closes the exact case that occurred.

**The second is to switch the exact counter back on,** which would have caught the run from the same account with or without the other. It had been failing in silence since May. So the correction includes the alarm: active accounts without an exact count.

**Local mode protected and stopped too many people.** 38 thousand held at 300 an hour is more than five days of queue. The plan never fitted the staff. The cut-off by amount needs another sum, the one in [aula:numantifraude], and a confirmation by the customer herself in place of the queue. This was probably the damage to the most people, and no fact on the list mentions them. Ask: how many gave up, how many missed a deadline, who told them?

**The 30-minute suggestion makes everything worse.** It would have left the blind model in place of the rule. It is worth answering with respect, because the intention is to avoid the queue, and the queue is a real problem. Its remedy is in the previous paragraph.

**The green dashboard is a cause, and not a detail.** Age at the read, share per mode and accounts not assessed come in before any improvement to the model.

**The 112 payments have victims.** Tell them, start the dispute process and preserve the record, before Monday's meeting. Analysing the incident without blame is in [aula:aposincidente].

**What remains to be known:** why the counter stopped at 18:05; whether the scam waited for the outage or only coincided; who could switch the model back on alone, and why.

**Marking criteria.** Seeing the second outage and its cause (3 points). Finding the exact counter switched off and its silence (2). Treating the 38 thousand as damage, and not as success (2). Refusing the 30-minute limit with an argument (1). Putting the victims before the report (1). Saying what is not known (1). Whoever proposes changing the queue technology loses points.
:::

## A small piece of research you can do
**Question.** In your system's automatic decisions, how old is the data used, and who knows it?

**Method.** Choose a service that decides with data prepared by another. For a week, record in each decision the age of each piece of data read. Before looking at the result, ask three people on the team to write down the median age and the worst they expect.

**Data.** Median, 99th percentile and worst case, by hour of the day, and the three estimates.

**What the result allows.** Finding the hours when the data is oldest and measuring the distance between what the team believes and what happens. The second finding tends to move the budget more than the first.

**Threats to validity.** The machines' clocks may differ: record the difference between them too. A week without an outage shows only the good day. And high age does not mean a wrong decision; for that, recalculate a sample with current data and count how many would change.

# lembrar
## What is firm and what is a bet
| Statement | What it rests on |
|---|---|
| An age limit below the floor switches the signal off for ever | Proof in this lesson, and a single-author experiment |
| The return depends on the margin, and not on the length of the outage alone | Proof in this lesson, with constant arrival |
| A stepped window can miss an event at the edge | Example run here and a supplier's paper |
| Splitting by the event's code keeps the count | Proof in this lesson |
| "Exactly once" holds inside the engine | Paper by the authors of Flink |
| Fetching the state weighs more in the worst case than the model | A supplier's account; measure at your own place |
| An empty field can silence monitoring for years | One case, documented by bank and regulator |
| Five modes is a good number | This lesson's choice |

## The current debate: count beforehand or learn the summary?
**Counters chosen by people.** Each signal has a name and can be explained to a customer or an auditor. They cost maintenance: a team ends up with hundreds of them.

**Learned summary.** Feedzai's network keeps a vector of numbers per card and does without the counters. On two real data sets, the authors report better performance than that of the models with counters [@branco2020, p. 1, 8]. The state shrinks to a single thing per key.

**This lesson's reading.** The vector changes the question about the outage. A lost counter is rebuilt by rereading 10 minutes. A summary that depends on the account's **whole** history is rebuilt by rereading everything, or comes back from a copy. And, if a purchase went in twice, there is no way of subtracting it. For those who answer to a customer who was stopped, counters still have the advantage. I would change my mind with a method for rebuilding the vector in minutes and a way of saying, truthfully, why it led to the hold.

## Who may see the whole network?
The scam crosses banks, and each one sees its own part. A joint view would spot the account that receives from forty places. In Brazil, the rules already oblige institutions to share indications of fraud, as [aula:fraudelinha] describes.

The objection is serious. A wrong mark starts following the person through every bank, and a place that sees everything is also a place that leaks everything. The architecture problem is the usual one, with more people in it: the age of the mark, who corrects it and how long the correction takes to reach everybody. A shared indication is a **state**, and everything this lesson said about state applies to it.

## Open problems
::: aberto How much does a second of delay cost?
The papers we read choose the age limit by experience. Rajula measures the drop with an artificial load and a fixed rule, and warns that the results do not hold for a specific system [@rajula2026, p. 1-2]. **How to investigate:** recalculate past decisions with the state aged on purpose by 1, 10, 60 and 300 seconds, and measure those that change and those that were fraud. **Data:** the record of decisions with value and age. **Threat:** fraudsters would react to a slower system, and the past does not show that.
:::

::: aberto Recovering quickly without delaying the present
The authors of Railgun leave recovery as work to be validated [@railgun2020, p. 6], and the comparison between engines shows unstable behaviour after failure [@vogel2024, p. 10-11]. **How to investigate:** vary the speed ceiling of the rereading and measure, together, the return time and the worst case of live decisions. **Data:** a load environment with programmed outages. **Threat:** an artificial load does not have the hot keys of real life.
:::

::: aberto Knowing what the incidents taught
We did not find, in this search, a public collection of anti-fraud incidents with duration, cause and damage. **How to investigate:** read regulators' decisions, like the one we used here, and classify the failure: old state, empty state, unknown event, wrong rule. **Data:** official documents from a few countries. **Threat:** only what was serious and was discovered becomes a case.
:::

## For Monday
1. In each of our decisions, when is the data from? Is it recorded?
2. What does the service do when the state comes back empty? And who chose that?
3. If the counter stops for 15 minutes at the peak, how long until it is back? Has anyone done the sum?
4. Which active accounts were not assessed by any rule yesterday?
5. If a new kind of payment appears tomorrow, who tells the counter?
6. When did we last switch a signal off on purpose?

## What would make this lesson change its mind
If an engine starts recovering large states in seconds, the sum of the return loses weight, and capacity can be smaller. If payment databases start keeping rich counts at no cost to the write, the two paths join again in more cases. And, if a serious measurement shows that the common scam does not change with a minute's delay, the minutes shelf becomes a luxury. None of the three seems close to us, and all three can be measured.
