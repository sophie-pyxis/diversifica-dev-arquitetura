# ideia
::: limite Read this first
This lesson is about designing a system. It is not legal advice. Banco Alameda, Ana and the team are invented, and so are their numbers. The Pix rules were read on **29 December 2026**, in the public documents of the Banco Central do Brasil, Brazil's central bank, in the versions shown. Several of them already have a date for changing in 2027.

If you have been caught by a scam and want to know what to do now, go to "Break it on purpose": there is a table of official channels, in the order you should use them.
:::

## Accepting, settling, crediting and seeing are four facts
The first pass split the path into two races. Now let us name what happens in each. Almost every fault in receiving a Pix payment starts with a vague sentence, "the Pix has arrived", used for four different facts.

::: definicao The four facts of a payment received
1. **Accept.** The receiver's bank tells the central bank that the account exists and can receive. There is no money yet.
2. **Settle.** The central bank moves balances between the two banks' accounts. From here there is no way back.
3. **Credit.** The receiver's bank records the amount in the person's ledger.
4. **See.** The person gets the notice, or opens the screen and finds the money.
:::

The division is the lesson's. Each fact, though, is in an official document. The central bank's flow separates the confirmation sent by the receiving bank, the transfer between the banks' accounts, the credit to the person's account and the message to them [@fluxospix, p. 31].

The second fact has a definition in the rules. Settlement is done at the moment when, in the central bank's records, the balances of the two accounts involved change. Once done, it is irrevocable and unconditional [@res195, regulation, art. 40]. Those accounts are not Ana's or the payer's. They are the **PI accounts**, which banks keep at the central bank for this purpose alone.

Hold on to the consequence. After settlement, Alameda **has already received** the 250 reais. If its system goes down at that instant, the bank has the money and Ana does not have the number on her screen. The delay in the second stretch is a debt the bank owes her. That is why the name "screen delay" misleads.

## Who rules each stretch is written in nine documents
A Pix project starts with a reading list. This is ours, with the version in force on the day we read it.

| Question | Document | Version read |
|---|---|---|
| When is settlement final? | Regulation of the SPI, the settlement system [@res195] | text with amendments up to March 2026 |
| When to reject, hold and return? | Pix regulation [@bcb1] | text with amendments up to September 2026 |
| In how many seconds? | Timing manual [@bcbtempos] | 7.0 |
| What are the validation and settlement limits? | Instrução Normativa 243 [@in243] | text with amendments up to October 2024 |
| In what sequence? | Flow manual [@fluxospix] | 2.1; 2.2 applies from 1 February 2027 |
| How does the message travel? | Communication interfaces manual [@icom] | 1.12 |
| What is a repeat, and how is it handled? | SPI message catalogue [@catspi] | 5.13 |
| What does the person see? | Minimum user experience requirements [@requisitos] | 7.3; 7.4 applies from 1 March 2027 |
| How is money returned in a fraud case? | Guide to the special return mechanism [@guiamed] | 4.4 |

The right-hand column is part of the design. Two of these documents already have a published successor. Anyone who writes a limit into the code without saying which version it came from leaves the next team an investigation. In [aula:consignado] there is an example of a rule that changed five times in a year.

## "Instant" joins two ideas that used to live apart
Payment systems knew two recipes. In **real-time gross settlement**, each order moves money between banks straight away. In **netting**, many small orders are added up, and only the difference is paid later.

Mauro Arcese, Domenico Di Giulio and Vitangelo Lasorella worked on TIPS, the European instant payment system, and explain the split. Gross settlement served large amounts between banks, on expensive central machines. Retail went to netting, because its volumes did not fit that architecture. The price of netting was the wait: until the final transfer there was no guarantee, and the money was not available to the receiver [@arcese2021, p. 7]. The page numbers are the printed ones.

An instant payment wants the volume of the second and the certainty of the first. The Brazilian rule defines it by both ends: transmission **and the availability of funds to the receiver** happen in real time, at every hour of every day of the year [@res195, regulation, art. 2, II]. Notice whom the definition protects. It does not end at the bank. It ends at the person.

That answers a common doubt in meetings. "Our Pix settles in two seconds" is a sentence about the central bank. "The money is available to Ana in two seconds" is a sentence about Alameda. The rule asks for the second.

## Final between the banks, and not for ever in Ana's account
The word "irrevocable" is often stretched to places it does not reach. It describes the transfer **between the two banks**. The credit to Ana's account has another rule.

Her contract with Alameda must carry a prominent clause: the bank may hold and debit amounts received by Pix, without asking for authorisation at the time, in the cases covered by the return mechanism [@bcb1, regulation, art. 41-C, § 1]. These are cases of well-founded suspicion of fraud and of failure in the system itself. And if Alameda credited more than it received through its own mistake, it may take back the difference [@guiamed, p. 21].

People who come from cards look here for a chargeback. It is not the same mechanism, and the guide says so in full: not recognising the purchase is not enough, and a seller in good faith cannot be debited because the mechanism exists [@guiamed, p. 13].

For the design, three consequences remain. The ledger needs entries that **undo**, with a reason and a link to the original, and never deleted lines. Ana's money has one more state, **held**, which shows in the balance and cannot be spent. And the screen has to explain both without contract language.

The reverse also holds. If the bank can take money away, it needs to prove why it did. Someone who loses 250 reais on a Tuesday night does not want to hear about articles. They want to know who asked, for which payment, what they can do and until when.

## An argument from 1984 says where to put the certainty
Jerome Saltzer, David Reed and David Clark wrote that some guarantees are complete only at the ends, with the knowledge of whoever uses the system. The layer below can help performance, but it cannot promise alone [@saltzer1984].

Ana's case shows the whole idea. The network between the banks confirms each packet. The central bank's interface confirms each message saved. The settlement system confirms each transfer. None of these confirmations proves that Ana can spend the money. Only Alameda's ledger proves that, and only a check between the ledger and the central bank proves that the ledger is right.

Three decisions in this lesson come from there:

- the key that prevents a repeated credit lives **in the ledger**, next to the entry, and not in the queue;
- the proof that nothing was lost is a **check** against the central bank's list, and not the absence of errors in the log;
- the screen shows the ledger's version, so that people know which certainty it speaks of.

## What stays with the neighbouring lessons
The availability index, the percentiles and the dispute statistics are in [aula:metricapix], worked out again from public data. The return read as a compensation is in [aula:saga]. Saving the fact and the notice in one transaction is the subject of [aula:outbox]. The limit on key directory queries is in [aula:gateway]. The money a bank sets aside so that it can pay is in [aula:liquidez]. Splitting the time for a fraud score belongs to [aula:fraudelinha], and the number the screen shows, to [aula:saldoreal].

Here we follow **one** payment received, from the central bank's message to Ana's screen, and ask three things at each step. How much time may it spend? What happens if the message comes early, late or twice? What is left to do if the machine stops exactly there?

# imagine
## The relay is right about the handover and hides three things
The baton teaches the main point: you do not run the second leg before receiving the first. Crediting before settlement is that mistake. The time gained is only apparent, because the race may be annulled.

The commentator who numbers the handovers is also right. She does not need a clock that agrees with the runners'. She needs consecutive numbers, and the courage to say "18 is missing" instead of making something up.

**The first thing the picture hides: the baton is a copy.** On the track there is only one baton. If the third runner has it, the second does not. A payment message is not like that. It can arrive twice, and both are the same. A runner does not receive two batons; a bank does.

**Next: on the track, the team stops when the baton falls.** Everyone sees it. In a system, a reader that has crashed does not say so. The one who notices is the one waiting on the other side, and the wait looks like slowness.

**Finally: nobody tries to steal the baton.** In Pix, a small share of the races is set up by someone who wants them to be fast. The speed that helps Ana also helps whoever needs to make the money vanish. The whole design in the second half of this lesson exists because of that difference, and no sporting analogy shows it.

# preveja
## Four predictions that fail once you read the official flow
**"The payer saw 'completed', so Ana already has the money."** The two notices leave by separate paths. After settlement, the central bank tells Ana's bank and tells the payer's bank. Each credits or debits, and each speaks to its own customer [@fluxospix, p. 31-32]. Nothing makes Ana's notice arrive first. It is perfectly possible for the person across the counter to show the receipt while Ana's screen stays the same. Both systems are right, and the conversation between the two people becomes tense.

**"If our system goes down, we lose payments."** You lose **sales**, and that is serious enough. Not money. An order is settled only after the receiver's bank confirms that it can receive it [@res195, regulation, art. 37 and 38]. A stopped bank does not confirm. The order expires in 40 seconds, the central bank rejects it, and the amount is free again for the payer. A small and dangerous group remains: the orders confirmed an instant before the crash. The "Line by line" part proves that it has a maximum size.

**"A single queue solves the ordering."** The central bank delivers messages by reading, and allows up to six readers at once per channel [@icom, p. 25]. With two readers there is no longer a single order of arrival. With one there is, and throughput falls to a sixth. The useful question comes first: which pairs of messages **need** an order?

**"Answering fast improves everyone's time."** It improves the indicator. But confirming an account without checking it moves the problem to after settlement, where there is no rejection. There, the only way out is another payment, in the opposite direction.

## The common mistake has one root: telling the story along the happy path
All four predictions look at a payment that works. In it, the order arrives once, the bank accepts, the outcome comes afterwards and the machine does not stop. It is also the only path shown in the demonstration to the board.

The happy path has one sequence. The others have dozens, and nobody imagines them all in a meeting. In the next part, a small program does it for us. Before you look, take a guess: how many different situations can a single Pix payment be in, if the order and the outcome may repeat, swap places and find the bank down?

::: exemplo Write before you go on
Choose one of these rules for Alameda, and say what it lets through:
1. credit when the order arrives;
2. credit when the settlement message arrives;
3. credit when the settlement message arrives, if that payment has not been closed yet.

The third looks perfect. It has a fault that does not involve money.
:::

# rodar
## Sixteen steps, and six of them belong to Ana's bank
The flow manual describes a payment between two banks connected directly to the central bank. The receiver's part starts at the sixth step [@fluxospix, p. 31]:

| Step | Who acts | What happens |
|---|---|---|
| 6 | Central bank | Sends the order to the receiver's bank |
| 7 and 8 | Alameda | Reads the order, validates Ana's account and makes a **provisional credit note** |
| 9 | Alameda | Asks for the payment to go ahead |
| 10 and 11 | Central bank | Receives the request and transfers between the banks' accounts |
| 12 | Central bank | Tells Alameda that it is finished |
| 13 and 14 | Alameda | Reads the message and makes the credit effective |
| 15 and 16 | Alameda and Ana | The notice goes out, and Ana receives it |

The expression in step 8 is the most valuable on the page. The regulator foresaw an intermediate state: the credit exists as a note and not as money. A team that skips this state ends up keeping the information somewhere without a name, such as a queue, a variable or an error log.

```svg alt="Three columns: central bank, Alameda and Ana. The order goes from the central bank to Alameda, which makes a provisional note and replies that it accepts. The central bank settles and sends the outcome. Alameda records the credit and notifies Ana" legenda="Read from top to bottom, with the step numbers from the manual. The dashed yellow box is a note: Ana cannot see it or spend it. The green box is money in the ledger."
<svg viewBox="0 0 400 402" font-family="system-ui"><rect width="400" height="402" fill="#0f1419"/><rect x="8" y="8" width="104" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="60" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Central bank</text><rect x="148" y="8" width="104" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Alameda</text><rect x="288" y="8" width="104" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="340" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Ana</text><path d="M60 44V372M200 44V372M340 44V366" stroke="#475569" stroke-width="2"/><path d="M60 82H196" stroke="#c084fc" stroke-width="2.5"/><path d="M187 76L196 82L187 88" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="128" y="74" font-size="15" text-anchor="middle" fill="#e6edf3">6 order</text><rect x="142" y="98" width="116" height="44" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="117" font-size="15" text-anchor="middle" fill="#facc15">provisional</text><text x="200" y="135" font-size="15" text-anchor="middle" fill="#facc15">note</text><path d="M200 176H64" stroke="#6aaeff" stroke-width="2.5"/><path d="M73 170L64 176L73 182" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="130" y="168" font-size="15" text-anchor="middle" fill="#e6edf3">9 accept</text><rect x="10" y="194" width="100" height="40" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="60" y="219" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">settles</text><path d="M60 268H196" stroke="#c084fc" stroke-width="2.5"/><path d="M187 262L196 268L187 274" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="128" y="260" font-size="15" text-anchor="middle" fill="#e6edf3">12 outcome</text><rect x="142" y="284" width="116" height="40" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="309" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">credit</text><path d="M200 360H336" stroke="#34d399" stroke-width="2.5"/><path d="M327 354L336 360L327 366" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="270" y="352" font-size="15" text-anchor="middle" fill="#e6edf3">15 notice</text><text x="340" y="388" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">sees it</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M60 82H200V176H60V268H200V360H340"/></circle></svg>
```

Three of these steps carry the central bank's clock. Alameda's time starts when the order becomes **available for reading** and ends when the reply **reaches** the central bank [@bcbtempos, p. 9]. Half of them must fit in 1.4 seconds, and 95%, in 2.3 seconds [@bcbtempos, p. 10]. Both ends lie outside the bank's walls. If Alameda's reader sleeps for half a second between one read and the next, that half second is already on the bill.

Now look, in the same table, for a clock covering steps 13 to 16. There is none. We will come back to that.

## Every possible story of one payment
The program below does what nobody can do in their head. It starts from a newly arrived order and visits **every** reachable situation, with these freedoms:

- the central bank may reject for lateness at any moment before settling;
- the order and the outcome may be processed in any order;
- the bank may crash after processing a message and before confirming that it was read. The message then comes back.

In each situation it looks for five faults. This is the idea of model checking, in miniature.

```python rodar
def steps(e, rule):
    """Every possible next state from a given one."""
    spi, order, notice, note, credits, closed = e
    # the SPI rejects as late or, if accepted, settles
    if spi in ("waiting", "accepted"):
        yield "rejected", order, 1, note, credits, closed
    if spi == "accepted":
        yield "settled", order, 1, note, credits, closed
    if order:  # the bank processes the order
        new = "accepted" if spi == "waiting" else spi
        n, c = note, credits
        if rule == "early":
            c = min(2, c + 1)
        elif not (rule == "tombstone" and closed):
            n = 1
        for stays in (0, 1):  # 1: crashed before confirming
            yield new, stays, notice, n, c, closed
    if notice and spi != "waiting":  # processes the outcome
        c = credits
        if spi == "settled" and rule != "early":
            if rule == "no memory" or not closed:
                c = min(2, c + 1)
        for stays in (0, 1):
            yield spi, order, stays, 0, c, 1


def faults(e):
    spi, order, notice, note, credits, _ = e
    if credits > 1:
        yield "credited twice"
    if credits and spi != "settled":
        yield "credited without settlement"
    if not (order or notice) and spi in ("settled", "rejected"):
        if spi == "settled" and credits == 0:
            yield "settled and not credited"
        if note:
            yield "a provisional note is left over"


def explore(rule):
    start = ("waiting", 1, 0, 0, 0, 0)
    seen, queue, found = {start}, [start], set()
    while queue:
        e = queue.pop()
        found.update(faults(e))
        for s in steps(e, rule):
            if s not in seen:
                seen.add(s)
                queue.append(s)
    return len(seen), sorted(found)


for rule in ("early", "no memory", "unique key", "tombstone"):
    total, found = explore(rule)
    print(f"{rule}: {total} states")
    for a in found or ["no fault"]:
        print("   ", a)
```

There are at most 32 situations, and each rule trips on some of them. Read from top to bottom.

**Crediting early** creates money. The order may be rejected after the credit, and a repeat credits again. These are the two expensive faults.

**No memory** waits for settlement, and credits once per delivery. As delivery may repeat, Ana receives 500.

**A unique key** gets the money right in every situation. One discreet fault remains: a repeated order, processed after the end, reopens the provisional note. If the screen adds the notes into a "to come" field, Ana sees a phantom payment. If a report adds them, the closing does not match. The same happens when the rejection is read before the order.

**A tombstone** records that the payment has ended, even if nothing was credited. A message that arrives later finds the mark and does nothing. No fault, in any of the situations.

::: limite What this exploration does not prove
The program checks the **design**, with one payment, one bank and these faults. It does not check the real code, or two payments competing for the same account, or a mistake by the central bank. Nor does it say that the outcome arrives: it says that, **when** the messages run out, the state is right. For the case where a message does not come, there is the reconciliation.
:::

## The night the reader stopped for three minutes
A Monday, 19:02. Alameda is receiving 40 Pix payments a second. Jandira is on call. A new version of the message reader goes live and hangs. The numbers are invented.

1. **19:02:10.** The reader stops. No order is read and no reply goes out.
2. **19:02:50.** The first unanswered orders reach 40 seconds and are rejected. The people who were paying see a failure message. The rules say it must make clear that the error is the institution's, and not the payer's [@requisitos, p. 15].
3. **19:05:10.** Jandira brings back the previous version. Reading starts again.
4. **19:05:20.** The backlog is gone, and response time returns to normal.

Two groups were left behind, and they call for different work.

The first is large. In three minutes about $40 \times 180 = 7{,}200$ orders arrived that nobody answered. None was settled. The damage is people who could not pay the chemist, and no program mends that.

The second is small. Between Alameda's reply and the reading of the outcome there are, say, 0.8 seconds. At the instant of the crash, about $40 \times 0.8 = 32$ payments were inside that interval. Some were settled: the money entered the bank, and 32 people, at worst, could not see it. With the average value of R\$440 per Pix payment in 2025 [@gestaopix2025, p. 16], that is about R\$14,000.

Jandira's dashboard showed 7,200 in red and did not show the 32. That is the part of the story worth remembering. **The number that frightens is the lost sales; the debt is in the small number.**

The return also has its arithmetic. If each of the six readers takes 40 milliseconds per cycle and brings ten messages, reading runs at 1,500 messages a second. The backlog has two per payment, the order and the rejection: 14,400. As 80 a second keep arriving, draining takes $14{,}400 / (1{,}500 - 80) \approx 10$ seconds. In that interval a new order waits behind the old ones, and close to 400 good payments go over 2.3 seconds. We assumed that everything left behind is delivered. The manual does not say for how long the interface keeps an unread message.

An improvement comes straight out of this sum: on returning, look at the time of each order first. An order more than 40 seconds old does not deserve a fraud query or an account check. Answering quickly the ones that still have time saves real people.

## The race that Ana's bank usually loses
Now swap Ana for someone who lends their account to a scam. The payment arrives in the same way. No step in the table changes. What changes is what happens next: the money leaves within minutes.

Researchers in Manaus published in 2026 an open simulator of Pix, called PixSim, fitted to the central bank's public data. It starts from a case described in the regulator's own training material, in which the first accounts passed the money on two to four minutes after the credit [@pixsim2026, p. 2]. For the victim's delay in complaining, it uses two groups: 35% with a median of 20 minutes, and the rest with a median of 120 hours [@pixsim2026, p. 6].

A sum on a napkin shows the size of the problem. Suppose that the time until the money leaves and the time until the complaint are exponential and independent, with medians $m_s$ and $m_r$. The chance of the complaint coming first is

$$ P = \frac{m_s}{m_s + m_r} $$

With $m_s = 3$ minutes and $m_r = 20$, that gives 13%. In the group that takes five days, close to zero. Mixing the two, **less than 5%**. The exponential shape is the lesson's choice, made to fit on one line. The simulator, with far more detail, reached a similar order of magnitude: with no defence before settlement, 6.5% of the victims' value comes back through the return mechanism, 15% comes back through precautionary holds by the receiving bank, and 78.5% is lost [@pixsim2026, p. 13-16].

The authors are clear about how far this goes. It is a model, with some parameters assumed and others fitted. The simulation does not deal with detection at the receiving bank, because simulated accounts are easier to tell apart than real ones [@pixsim2026, p. 2]. And one of the periods in 2026 was not reproduced, which they record as a failing of the model.

Even so, the conclusion for the architect is firm, because it comes from the fraction above. Halving $m_r$ helps little while $m_s$ is a matter of minutes. What changes the result is **acting before the money becomes available**. In Ana's bank, that has an exact place: between steps 8 and 14.

# linhas
## Reading the next message is the receipt for the last one
Line 2 of the code in the prediction brings a list of arrivals with 18 repeated. Where does a repeat come from, in the real case? The interface manual answers with rare precision [@icom, p. 19-25].

The central bank does not call Alameda. It is Alameda that goes to fetch. The reader asks for the first message and receives, along with it, an address for the next read. It saves the message and only then uses the new address. **Using the new address is what says "the last one is safe".** To finish, the reader says that it is done, and that confirms the last messages.

```svg alt="The reader asks for a message; the interface returns message 1 and address 2; the reader saves message 1 and uses address 2, which confirms it is safe. A crash before saving makes the message come back; a crash after saving and before asking makes it repeat" legenda="Read from top to bottom. Each X marks a place where the machine may stop. In both the message is delivered again; only at the yellow one was it already saved, and the key has to recognise it."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="8" y="8" width="130" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="73" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">Reader</text><rect x="262" y="8" width="130" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="327" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">BCB interface</text><path d="M73 44V296M327 44V296" stroke="#475569" stroke-width="2"/><path d="M73 80H323" stroke="#6aaeff" stroke-width="2.5"/><path d="M314 74L323 80L314 86" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="72" font-size="15" text-anchor="middle" fill="#e6edf3">anything for me?</text><path d="M327 120H77" stroke="#c084fc" stroke-width="2.5"/><path d="M86 114L77 120L86 126" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="112" font-size="15" text-anchor="middle" fill="#e6edf3">message 1 + address 2</text><rect x="18" y="138" width="110" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="73" y="162" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">saves 1</text><path d="M73 214H323" stroke="#6aaeff" stroke-width="2.5"/><path d="M314 208L323 214L314 220" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="230" y="207" font-size="15" text-anchor="middle" fill="#e6edf3">address 2</text><text x="318" y="236" font-size="15" text-anchor="end" fill="#34d399">1 is safe</text><path d="M150 130L166 146M166 130L150 146" stroke="#fb8b8b" stroke-width="3.5"/><text x="174" y="144" font-size="15" text-anchor="start" fill="#fb8b8b">crash: comes back</text><path d="M150 168L166 184M166 168L150 184" stroke="#facc15" stroke-width="3.5"/><text x="174" y="182" font-size="15" text-anchor="start" fill="#facc15">crash: repeats</text><path d="M327 276H77" stroke="#c084fc" stroke-width="2.5"/><path d="M86 270L77 276L86 282" fill="none" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">message 2 + address 3</text><text x="200" y="318" font-size="15" text-anchor="middle" fill="#a9b7c6">using the new address confirms the last one</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M73 80H327V120H73V214H327V276H73"/></circle></svg>
```

Read the figure looking for the weak point. If Alameda asks for the next one **before** saving, it confirms something it may still lose. If it crashes **after** saving and before asking, the message comes back. Only these two positions exist for the crash. The first loses somebody's money; the second repeats a line. The manual tells you to choose the second, and warns that a repeat may happen even when everything is right [@icom, p. 25].

The manual adds three pieces of advice that hold for any queue reader:

- save and pass on; do not process anything between two reads, because the delay makes everyone wait longer and causes more repeats [@icom, p. 24];
- a repeated message carries the same storage identifier, which serves to recognise it [@icom, p. 25];
- when sending, an error in the 500 family means "it may have been saved". The way out is to send again, because the system is idempotent [@icom, p. 15].

Two identifiers appear there, and mixing them up is a common fault. The **storage** one recognises the same message delivered twice. The **payment** one, which the catalogue calls the end-to-end identifier, recognises the same Pix payment, even if it comes in another message. If the payer's bank resends the order, each sending gets a different receipt number [@icom, p. 16]. The catalogue is explicit: control is per operation, and never per message [@catspi, p. 15]. The key in Ana's ledger is the payment's.

## Six readers, and the sum behind throughput
How many payments a second fit in this design? Let there be $k$ readers, $m$ messages per read and a cycle of $c$ seconds, which adds the round trip of the request and the save. The maximum throughput is

$$ V = \frac{k \cdot m}{c} $$

The manual fixes $k \le 6$ per channel and $m \le 10$ [@icom, p. 20, 25]. The cycle is yours. At 40 milliseconds, $V = 6 \cdot 10 / 0.04 = 1{,}500$ messages a second. Each Pix received uses at least two, the order and the outcome, which gives 750 payments a second. If the team forgets to ask for messages in packs, $m = 1$, and the same hardware handles 75.

Compare that with what is demanded. In the entry test, a bank with more than 10 million accounts has to answer 40 thousand orders in ten minutes, close to 67 a second, and consume 99% of the messages within 200 milliseconds [@roteirospi, p. 9-10]. The busiest day the central bank records in its report had 313 million transactions [@gestaopix2025, p. 14]. Divided by the seconds in a day, that is 3,627 a second across the whole country, on average, and the day's peak is above it.

The formula teaches where to work. The save is inside $c$. Replacing a 30-millisecond save with a 5-millisecond one does more for throughput than any new machine in the next stage. That is why the first step only stores and passes on.

## Only three pairs need an order
With six readers, the order of arrival stops existing. That is a problem only if somebody depends on it. Let us list who does.

**The order and the outcome of the same payment.** The outcome may be processed first. The tombstone solves it, and the reason deserves a proof, because it frees the design from an expensive demand.

::: teorema The state of a payment depends only on the set of messages
Give each payment one of three states: **nothing** < **noted** < **closed**. When the order is processed, the state becomes the greater of the current one and *noted*. When the outcome is processed, it becomes the greater of the current one and *closed*, and the credit is recorded only on the passage to *closed*. Then the final state and the number of credits are the same for any order of arrival and any number of repeats.
:::

::: demonstracao
The state after processing a list of messages is the greatest of *nothing* and the values of the messages. The maximum does not change when the terms swap places, or when a term repeats. So the state depends only on which messages appeared.

The credit happens when the state passes to *closed*. As the state never goes down, that passage happens at most once. It happens if, and only if, the outcome appeared. It remains to see that the content of the outcome does not depend on the order: for one payment, the central bank either settles or rejects, and settlement is not undone. So there is only one possible outcome, and the number of credits is 1 if it is "settled" and 0 if it is "rejected".
:::

Anyone who has read [aula:crdt] recognises the construction: a value that only goes up and a maximum operation. The provisional note can exist only in the middle state. A team that keeps it in a separate table, without the state, reopens the phantom that the program found.

**Two entries in the same account, on the screen.** Adding 250 and taking away 30 gives the same in any order. The final balance does not need a sequence. The **screen** does, because it shows the path. That is what the version number in line 1 is for, and the waiting in line 8.

**A credit and a debit with a limit.** If Ana has 100, receives 250 and pays 300, the order decides whether the payment goes through. There is no trick here: somebody has to decide the sequence for that account, in one place. The ledger does it.

Everything else commutes. Two payments to different people do not mind each other. That is the licence to split the work by account, and research supports it: Tarcisio Ceolin Junior sums up, in a doctoral thesis at PUCRS, that requests without conflict may be processed in parallel without hurting strong consistency [@ceolin2023, abstract]. The central bank itself warns that settlement may not follow the chronology in which orders arrive [@res195, regulation, art. 38].

The European system made the opposite choice at its core, and by the same reasoning. There are few bank accounts, and almost every payment touches one of the big ones. There is nothing to split. The authors put the parallel work at the edges and a single thread at the centre, which applies an ordered list of requests in memory [@arcese2021, p. 13-15]. In their tests, latency stayed below 230 milliseconds up to 7 thousand payments a second and went above 1.3 seconds at 8 thousand, when the components at the edge became saturated [@arcese2021, p. 22]. The lesson for Alameda: run in parallel by account, and within each account do one thing at a time.

## How long the screen should wait for the missing number
Line 8 stores the early event, and line 9 asks whether it can go on yet. What is missing is the line that says **until when**. The problem has had a name since the 1980s. François Baccelli, Erol Gelenbe and Brigitte Plateau separated the total delay into three parts: the network that shuffles, putting things back in order, and delivering [@baccelli1984, abstract]. The second is the one Ana feels when the screen holds 19 while waiting for 18.

The waiting time is a percentile you choose. If 99.9% of late events arrive within 800 milliseconds, waiting longer almost never helps: the event has probably been lost. Once the time is up, the screen asks the ledger. Two rules complete the design:

- **the time counts from the first gap**, and not from each new event, or a busy account waits for ever;
- **the ledger's answer carries the version**, and everything stored with a lower or equal number goes in the bin.

There is one case the gap does not show. If the **last** event is lost, there is no next number to give the absence away. The screen stays at 18, content and wrong. The remedy is for the channel to repeat the latest known version from time to time, or for the screen to ask when it is opened. [aula:eventos] shows who suffers most from this.

## The group in doubt has a maximum size
Let us go back to the 32 payments of Jandira's night. How many can there be, in the worst case?

::: teorema If the bank stops accepting, the doubt closes by itself
Let $L$ be the maximum time for settlement, counted from before the order is sent, and $D$ the longest time between a settlement and its credit while the reader is working. Suppose that the bank stops accepting orders and reading outcomes at instant $T$. Then:
1. every payment settled and not credited was accepted in the interval from $T - L - D$ to $T$;
2. from $T + L$ onwards, no other payment joins this group.
:::

::: demonstracao
Take a payment settled and not credited. It could be settled only after being accepted, so the instant of acceptance $a$ is at most $T$. Let $s$ be the instant of settlement. The time $L$ started running before the acceptance, so $s \le a + L$.

If $s + D \le T$, the credit would have been made while the reader was still working. As it was not, $s > T - D$. Joining the two inequalities, $a \ge s - L > T - D - L$. That proves the first part.

For the second, $s \le a + L \le T + L$. After $T + L$, every accepted order has been settled or rejected, and no new one was accepted.
:::

With $L$ at 40 seconds, the practical sentence is: **forty seconds after the stop, the list of payments in doubt is ready and grows no further.** The team is not chasing a moving target. It can query, credit and check calmly.

```svg alt="Timeline: before the band, payments already credited; in the yellow band, from T minus L minus D to T, the acceptances in doubt; at T the bank stops; at T plus L the list closes" legenda="Time runs to the right. The pink line is the stop. After the green line, no new payment joins the list."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M20 150H384" stroke="#94a3b8" stroke-width="2.5"/><rect x="96" y="84" width="104" height="66" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="148" y="112" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">in doubt</text><text x="148" y="132" font-size="15" text-anchor="middle" fill="#facc15">accepted here</text><path d="M200 50V166" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="40" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">stops</text><path d="M322 50V166" stroke="#34d399" stroke-width="3"/><text x="322" y="40" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">closes</text><path d="M206 100H316" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><text x="261" y="90" font-size="15" text-anchor="middle" fill="#6aaeff">SPI settles</text><text x="261" y="120" font-size="15" text-anchor="middle" fill="#6aaeff">or rejects</text><text x="52" y="142" font-size="15" text-anchor="middle" fill="#34d399">credited</text><text x="96" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">T − L − D</text><text x="200" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">T</text><text x="322" y="184" font-size="15" text-anchor="middle" fill="#a9b7c6">T + L</text><text x="200" y="216" font-size="15" text-anchor="middle" fill="#e6edf3">only the yellow band can lack a credit</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M20 150H384"/></circle></svg>
```

The proof also hands over a warning. The value of $L$ depends on the channel. On the secondary channel, used for scheduled payments, the limit is 45 minutes [@in243, art. 19]. It receives large volumes in the small hours, by design: between midnight and eight, each institution may send ten times as many operations a second as during the day [@icom, p. 17]. Changing a version at three in the morning, "because it is quiet", may open a window of doubt more than 60 times longer. The quiet hour for someone watching the screen is not the quiet hour for the queue.

And there is a condition hidden in the proof. It supposes that the bank **stops** accepting. The worst design is one that accepts through one component and credits through another: the first is still up, the second has crashed, and the group in doubt grows all night. If crediting has stopped, the right answer to the next order is not to accept it. Refusing a sale for 40 seconds is bad. Piling up debt with people who do not know about it is worse.

## Three lists, and what to do with each difference
Once the list is closed, recovery is a comparison. The central bank offers the data by message: the balance of the bank's account, the details of one entry, or the list of entries in an interval of up to 24 hours [@res195, regulation, art. 16, III; @catspi, p. 20]. On the other side are the provisional notes and the ledger.

```python rodar
# note at the bank, settlement in the SPI, ledger credit
accepted = {"E1": 250, "E2": 40, "E3": 90, "E4": 15}
spi = {"E1": 250, "E2": 40, "E5": 70}
ledger = {"E1": 250, "E9": 33}

for key in sorted(accepted.keys() | spi.keys() | ledger.keys()):
    a, s, c = (m.get(key) for m in (accepted, spi, ledger))
    if s and c:
        action = "matches" if s == c else "amount differs: stop"
    elif s:
        action = "credit now" if a else "credit and investigate"
    elif c:
        action = "credit without settlement: stop, investigate"
    else:
        action = "undo the note"
    print(key, "|", action)
```

Read the actions in the order in which they hurt.

**E2** is one of the 32: it was noted and settled, and was not credited. The program credits it, with the same key. If the late message arrives afterwards, the key refuses it.

**E5** was settled and the bank has no note. That should not exist, because settlement requires the bank's acceptance. Credit it, because the money is somebody's, and investigate, because a component accepted without noting.

**E9** is the case that stops everything. There is a credit and there is no settlement. Either the bank credited early, or the list came incomplete. Correcting automatically, here, is taking money from a person on the strength of a list that may be wrong. Call people.

**E3 and E4** were noted and not settled. The note goes. Do that only after $T + L$: before then, absence from the list means nothing.

::: exemplo The Saturday trap
The reconciliation may fail because of the calendar. A settlement made on a non-business day receives the accounting date of the next business day, in Brasília time, although the recorded instant follows universal time [@res195, regulation, art. 40 and 43]. A Pix payment on Saturday at 22:00 appears with Monday's date. Anyone comparing "Saturday's entries" on the two sides finds hundreds of differences that do not exist. Compare by key, and use the date only to choose the interval.
:::

## A budget of 2.3 seconds is divided by risks
The indicator asks for 95% of replies within 2.3 seconds. The path has four stages: read, validate the account, assess fraud and reply. What target should each team get? The intuitive answer, "each one meets its own P95", is wrong, and [aula:metricapix] shows why percentiles do not add up. There is a rule that always works.

::: teorema Divide the time and divide the risk too
Let $X_1, \dots, X_n$ be the times of the stages, $q_i$ the limit of each and $\alpha_i$ the chance that stage $i$ goes over its limit. Then

$$ \Pr\Big[\sum_i X_i > \sum_i q_i\Big] \le \sum_i \alpha_i $$

with no assumption about the dependence between stages.
:::

::: demonstracao
If the sum of the times goes over the sum of the limits, at least one stage went over its limit. If none did, adding the inequalities $X_i \le q_i$ would give the opposite. So the event on the left is contained in the union of the events $X_i > q_i$. The probability of a union is at most the sum of the probabilities.
:::

To meet 5% with four stages, give each a limit that it breaks in 1.25% of cases. That is, the P98.75 of each stage, with limits that add up to 2.3 seconds. It is stricter than seems necessary, and the program shows how much of the strictness is excess.

```python rodar
from random import Random


def percentile(values, p):
    return sorted(values)[int(len(values) * p / 100)]


def simulate(together, n=20_000):
    """Four stages; `together`: they slow down at once."""
    r, stages = Random(7), [[], [], [], []]
    for _ in range(n):
        shared = r.gauss(0, 1)
        for s in stages:
            z = shared if together else r.gauss(0, 1)
            s.append(0.30 * 2.0**z)  # median of 0.30 s
    sums = [sum(t) for t in zip(*stages)]
    return sum(percentile(s, 95) for s in stages), sums


for together in (False, True):
    p95s, sums = simulate(together)
    within = sum(s <= 2.3 for s in sums) / len(sums)
    print("slow together" if together else "independent")
    print(f"   sum of the four P95s: {p95s:.1f} s")
    print(f"   P95 of the sum: {percentile(sums, 95):.1f} s")
    print(f"   within 2.3 s: {within:.0%}")
```

With independent stages, the sum of the four P95s exaggerates: 3.8 seconds against a true 2.6. Many people conclude that they may relax. The second half of the output explains the danger. When the stages slow down **together**, the sum of the P95s becomes the truth. And they usually do slow down together: they share the database, the network, the machine and the peak hour. The guarantee that does not depend on independence exists for that day.

The program's numbers are invented, and neither scenario meets the target. That is on purpose. The sum says how big the cut has to be before anyone chooses where to cut.

## What has to fit in the reply, and what must not be there
Before acceptance, only what changes the acceptance goes in. This is Alameda's list.

| Work | Before accepting? | Why |
|---|---|---|
| The account exists, is open and belongs to the person named | Yes | The rules require rejection when there is a problem identifying the receiver [@bcb1, regulation, art. 39] |
| The payment has already been seen | Yes | Reply the same as the first time [@catspi, p. 15] |
| The person is marked for confirmed fraud | Yes, from a local store | A bank that confirmed the fraud must reject that person's payments, except returns [@bcb1, regulation, art. 89, § 2] |
| Suspicion without confirmation | Yes, with a short time limit | It decides between accepting and accepting with a hold |
| Asking the central directory about the person | No | The guide recommends querying the whole base from time to time and leaving the result ready [@guiamed, p. 19] |
| Notice to the phone | No | Only after the credit |
| Points, reports, models | No | They read the ledger afterwards |

The fifth line is a general lesson. The regulator saw that there is no time to ask during the race and told banks to **ask beforehand**. The rule requires an update at least every six months [@bcb1, regulation, art. 89, § 3], and the guide suggests, for example, every month. The older the store, the cheaper the acceptance and the worse the decision. It is the same exchange as the delayed replica, under another name.

It remains to decide what to do when the suspicion check does not answer in time. Accepting without looking opens the door. Rejecting everything punishes everyone for one component's failure. Between the two there is a way out, and it depends on the next section.

## Three answers to a suspicion, with different people carrying the loss
The receiving bank has three moments to act, and each puts the cost of a mistake on a different person.

```svg alt="Three moments on a line: before settlement, reject, and a mistake falls on the payer; on credit, hold for up to 72 hours, and a mistake falls on the receiver; afterwards, return if a balance remains, and a mistake falls on the payer" legenda="Time passes from left to right. Under each action is the person who carries the mistake. No column is empty."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M30 40H384" stroke="#475569" stroke-width="3"/><circle cx="68" cy="40" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="68" y="24" font-size="15" text-anchor="middle" fill="#6aaeff">before</text><rect x="6" y="64" width="124" height="170" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="68" y="90" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Reject</text><text x="68" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">the money</text><text x="68" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">never leaves</text><text x="68" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">if wrong, hurts</text><text x="68" y="204" font-size="15" text-anchor="middle" fill="#6aaeff">the payer,</text><text x="68" y="223" font-size="15" text-anchor="middle" fill="#6aaeff">at once</text><circle cx="200" cy="40" r="9" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#facc15">on credit</text><rect x="138" y="64" width="124" height="170" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="90" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Hold</text><text x="200" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">comes in, held</text><text x="200" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">up to 72 h</text><text x="200" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">if wrong, hurts</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#facc15">the receiver,</text><text x="200" y="223" font-size="15" text-anchor="middle" fill="#facc15">for days</text><circle cx="332" cy="40" r="9" fill="#0f1419" stroke="#f472b6" stroke-width="3"/><text x="332" y="24" font-size="15" text-anchor="middle" fill="#f472b6">after</text><rect x="270" y="64" width="124" height="170" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="332" y="90" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">Return</text><text x="332" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">if there is</text><text x="332" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">still a balance</text><text x="332" y="182" font-size="15" text-anchor="middle" fill="#a9b7c6">if wrong, hurts</text><text x="332" y="204" font-size="15" text-anchor="middle" fill="#f472b6">the payer,</text><text x="332" y="223" font-size="15" text-anchor="middle" fill="#f472b6">for good</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M30 40H384"/></circle></svg>
```

**Reject before settling.** It requires *well-founded* suspicion [@bcb1, regulation, art. 39]. It is the only one of the three in which the money never leaves the other side. If the bank was wrong, the damage is a payment that failed, and both people know at once.

**Accept and hold.** Here suspicion is enough, without having to be well founded. The amount comes in and is held for up to 72 hours, while somebody looks into it [@bcb1, regulation, art. 39-B]. The rule has an architectural detail: the hold must happen **simultaneously with the credit**. The operating guide says "as soon as the credit to the account is made" [@guiamed, p. 19]. The difference looks like wording, and it is design. If credit and hold are two commands, there is an instant when the money is free, and a program on the other side may be waiting for it. Save both in the same transaction. The list of criteria that the assessment must look at is in the article: earlier notifications, age of the account, time of day, the payer's profile and others the bank may choose.

**Return afterwards.** The money is already free, and perhaps already gone. It depends on a balance, on a deadline and on another institution. This is the path that [aula:saga] details.

Now the open question can be answered. When the suspicion check does not reply, one defensible way out is to accept with a hold the cases that a simple local rule considers risky, and to accept the others. It is a choice with victims on both sides, and so it has to be written down beforehand, with the name of whoever approved it. [aula:descarte] helps to write it.

## Returning is a new payment, with its own clock
When Ana receives by mistake and wants to give the money back, nothing returns along the same rail. Alameda debits her account and sends a **return order**, which has its own key and does not reuse the original payment's [@catspi, p. 16]. It may be partial, and there may be several, up to the total amount [@bcb1, regulation, art. 40].

That creates a rule the ledger must keep: the sum of the returns never exceeds the amount received. Two returns of 150 on a Pix of 250, requested from two devices, each pass alone and together go over. The check and the entry have to be in the same command, as in [aula:corrida].

And the roles are reversed. In the return, Alameda becomes the sender, and the other bank has to accept. If it refuses, Ana has already been debited. So the debit also goes through a provisional state. A team that built the four stages of receiving with care reuses all of it, mirrored.

# quebre
## The stretch that nobody is held to
The failure in the first pass was in the sum: the average hid the tail. There is an earlier failure, that of not measuring. Go through the list of indicators in the timing manual and look for the interval between settlement and the credit to the receiver's account. In this reading, it did not appear. The manual measures the payer's bank's preparation, the receiver's bank's reply, the payer's experience and the dispute deadlines [@bcbtempos, p. 9-18].

That does not mean delay is allowed. The definition of an instant payment requires funds to be available to the receiver in real time [@res195, regulation, art. 2, II]. It means that the regulatory dashboard may be entirely green with Ana still without the money.

It is a known pattern: an organisation looks after what it is held to. The remedy is an in-house indicator, with an owner. Alameda wrote its own like this:

- **what it measures:** from the instant the outcome becomes available to the entry in the ledger, and from the entry to the version appearing in the channel;
- **target:** 95% within 2 seconds, 99.9% within 10 seconds;
- **beside it:** how many payments settled more than a minute ago are still without a credit. The target for that number is zero;
- **who sees it:** the person on call, on the same dashboard as the official indicator.

The third line is the one that would have shown Jandira's 32. The first two numbers are targets invented by the bank in this lesson, and not a rule.

## The memory that forgets too soon
The catalogue defines a 24-hour window for idempotency in the payment and return cycle [@catspi, p. 18]. It is the central bank's promise about what **it** remembers. A hurried team reads the sentence as an instruction for the bank and sets its own memory of repeats to the same length. It works for months.

```python rodar
import sqlite3

DAY = 24 * 60  # in minutes
PIX = ("E77", 250)
deliveries = [(0, *PIX), (3, *PIX), (30 * 60, *PIX)]


def with_expiry():
    seen, balance = {}, 100
    for minute, key, amount in deliveries:
        last = seen.get(key)
        if last is None or minute - last >= DAY:
            seen[key] = minute
            balance += amount
    return balance


def with_ledger():
    b = sqlite3.connect(":memory:")
    b.execute("create table book (key text unique, amount int)")
    b.execute("insert into book values ('opening', 100)")
    for _, key, amount in deliveries:
        b.execute(
            "insert or ignore into book values (?, ?)",
            (key, amount),
        )
    return b.execute("select sum(amount) from book").fetchone()[0]


print("24-hour memory:   ", with_expiry())
print("key in the ledger:", with_ledger())
```

The third delivery arrives 30 hours later. Where would it come from? From home. A reader restored from an old copy, a file reprocessed after an incident, a queue of failures that somebody resent on Monday. The central bank has nothing to do with it.

A comparison with the European system helps to see why. There, the removal of repeats at the output does not keep a list. It keeps **one number**: the last position processed, and it discards everything before it. That works only because the sequence is single and strict [@arcese2021, p. 17-19]. Alameda reads with six readers and has no sequence. It needs one key per payment, and the key has to last as long as the entry. The ledger already keeps entries for years. Putting the unique key there does not cost a new table, and no cleaning schedule can delete it by mistake.

## Asking too often also brings a system down
In April 2025 the Indian instant payment system, UPI, suffered a large outage. According to the press that covered the case, the operator linked it to an excess of status queries: banks were asking again and again whether a transaction had finished. It then told banks to monitor and moderate those queries, above all the repeated ones about the same transaction [@inc42upi]. We read the news report, and not the original circular.

The mechanism is not hard to reconstruct, and the reconstruction is ours. When the system slows down, more transactions go unanswered. Each one generates questions. The questions keep the system busy, and it slows down further. It is the cascading failure of [aula:cascata], fed by people who only wanted to know.

Pix made a design choice that deserves to be seen alongside. The catalogue says that there is no need to send a query to find out whether an operation finished. When in doubt, resend the **same** operation: if it has already been processed, the earlier reply comes back; if not, processing starts [@catspi, p. 15]. Question and request become a single message. The number of message types falls, and the path of doubt is the same as the everyday path, tested millions of times.

The choice does not remove the risk. Resending without a pause also overloads, and that is why the interface has a token limit per institution [@icom, p. 17]. But it takes one mistake off the air: that of asking, hearing "not found", concluding that it failed and paying again with another key.

## The redundancy that failed together
On 27 February 2025, a hardware failure in the storage system stopped TARGET services, the European infrastructure. The large-value system was down for about ten hours, and the securities one for about eight. The instant payment system had a partial disruption of one hour. The first suspicion was the database. The cause was another: a critical component and the mechanism meant to replace it failed at the same time, something the supplier said it had never seen. The later review listed twenty actions [@ecb2025, p. 65].

Three readings serve Alameda.

**Two copies are not independent because there are two of them.** Same supplier, same version, same command: the common failure gets in through the likeness.

**The wrong diagnosis costs hours.** While people investigate the database, the clock runs. It is worth having a procedure that does not depend on knowing the cause: stop accepting, wait for the list to close, reconcile, come back.

**The instant service suffered by association.** It depended on the other for part of its work.

The Brazilian SPI states that it has two processing centres active at the same time, with synchronous copying, recovery within fifteen minutes and zero data loss [@pfmispi, p. 9]. And it describes what it does on returning: it identifies the orders it had received and not settled, and rejects those over 40 seconds, so that none stays in an undefined state [@pfmispi, p. 15]. These are the operator's statements about itself, made in a transparency document.

Fifteen minutes without Pix call for an answer from Alameda that is not technical. What does the screen say? "Try again" is bad advice when the outage is general. Say what is known: Pix is unavailable, the money of anyone who tried to pay has not left, and the bank will tell them when it is back.

## Signing is the most dangerous act in the system
Nothing we have seen protects against someone who issues a **valid** order. An order signed and sent in line with the rules is presumed legitimate and is settled [@res195, regulation, art. 41]. Whoever controls the signing key controls the bank's money. The public case of 2025 is told in [aula:c4ctx].

The rules changed in response to that kind of risk, and show four defences worth copying in any system that moves money.

- **Separate the keys.** The certificate that opens the connection cannot be the one that signs messages. If an attack is suspected, the guidance is to replace both together, even if only one seems exposed [@informe3].
- **Limit the amount for those in transition.** Institutions connected through a technology provider, or not yet authorised in their own right, are limited to R\$15,000 per Pix, with exceptions for those that prove controls [@bcb1, regulation, art. 37, §§ 3 and 4].
- **A floor that brakes by itself.** Since March 2026 a bank may set a minimum balance on its settlement account. If an order would go below that floor, it is rejected, and the account may be blocked automatically until somebody unblocks it by hand [@res195, regulation, art. 26-A and 36, § 4].
- **A separate door for looking and stopping.** There is access through the internet, outside the message channel, to see the balance and block sending, with two people needed to give the command [@informe10].

The third item is a rare and good idea: a stop that does not need to understand the attack. It only needs to notice that money is leaving beyond what was agreed.

And on the **receiving** side? The same team that protects the outgoing signature has to check the incoming one. A "settled" message that did not come from the central bank creates money in somebody's account. The three-list reconciliation is the second barrier: it catches the credit without settlement, even if late.

## When protection hurts honest people
A precautionary hold keeps back the money of someone who has not been accused of anything yet. [aula:metricapix] shows that, in October 2026, more than half of the payments held were released in the end. For someone who sells lunches and buys the ingredients in the late afternoon, 72 hours are three days of work.

The rules recognise this and give the person four guarantees, which are also four screen requirements:

1. **Immediate notice**, with the reason, the amount, the payer's name, the date and time of the transaction and the 72-hour maximum [@requisitos, p. 44].
2. **Being able to give it back.** While the amount is held, the person may return all of it to the payer [@bcb1, regulation, art. 39-B, § 9]. The guide explains the use: the sale can be completed by another means [@guiamed, p. 20].
3. **An automatic end.** With no evidence, the hold stops at once and the person is told.
4. **Contesting the mark.** If the review ended in a marker for suspected fraud, the person may ask for it to be cancelled. The bank answers within seven days and keeps the reasons. Without a request, the mark stays for five years [@bcb1, regulation, art. 78-HC and 78-HD].

The fourth item deserves more attention than it gets. The mark follows the CPF, the person's tax number, and other banks look it up. A mistake by Alameda may close doors that Alameda does not see. Treat the decision to mark as the gravest in the system: two people, a written reason, a sample reviewed by somebody who took no part.

There is also a phrase that screens hide behind. "Security review" says nothing. "We are holding R\$250 that Rui sent at 14:02. We will decide by Thursday at 14:02. You can give the money back now" says everything the rules ask for and everything the person needs to plan the day.

Jane Ngan reconstructed the history of this kind of scam in the United Kingdom, with documents, parliamentary inquiries and victims' accounts. In her view, the hurry for instant payments went ahead despite known risks, and responsibility was pushed onto the individual under the name of consumer education [@ngan2025, abstract]. The argument is a brake on a tempting way out. Writing more warnings on the screen is cheap and hands work over to others. Before the next warning, ask what the bank could have done in that second and did not do.

## Seventy-two hours, from the end that answers the phone
The four guarantees above are in the rules. At 6.05 pm on a Friday, they depend on Corina, who has five minutes per call. The scene is composite and fictional, with invented numbers.

**5.40 pm.** Higino fits made-to-measure furniture. A new customer pays him R\$1,840 by Pix, and Alameda holds it. The amount is high for his account, and the payer has never paid him before. The time limit ends on Monday at 5.40 pm. On Saturday, at 7 am, he has to pay for the van and his assistant.

**6.05 pm.** He rings. Corina reads on her screen: "security restriction; do not give details". She says so, in other words. He asks until when. She may not say. He shouts. She asks him to hold.

**6.11 pm.** He hangs up and rings again. Someone else answers, and the story starts over.

### Three reasonable people and a bad instruction
Orestes, in fraud analysis, wrote the instruction. He has a good reason: people who deceive also ring up, and every detail about **criteria** teaches someone to slip under them. Corina wants to help, and her score drops when a call runs long. Higino wants to plan his Saturday.

Notice what the instruction hides. The reason, the amount, the payer's name, the time and the maximum period **had already been sent to Higino**, because the notice is compulsory [@requisitos, p. 44]. The text of the regulation, read on 29 December 2026, orders the hold to be communicated at once and limits it to 72 hours [@bcb1, regulation, art. 39-B, §§ 3 and 4]. Corina was forbidden to repeat what the bank had written minutes before. And nobody told him the way out that suited him best: return the whole amount to the payer and be paid by other means. The guide says that this function exists precisely to protect people held without cause, above all when it is urgent [@guiamed, p. 20].

Orestes had put two different things into one word, "details": **what happened to the money**, which belongs to Higino, and **how the bank becomes suspicious**, which is not for telling.

### Saying more costs time, and so does silence
Domingas, who coordinates the call centre, does the sums for one day. Sixty people with held money ring up. Each rings 2.6 times on average, and each call lasts 6 minutes: 15.6 hours. If the first call takes 10 minutes and settles more, at 1.3 calls per person, that is 13 hours. The 1.3 is a bet, to be checked in a two-week trial.

The choice has two prices. The average per call, which appears on her dashboard every month, worsens from 6 to 10 minutes. And someone with bad intentions who rings will hear, calmly, what they have already read in the notice. The first price is Domingas's. The second is small, provided that Corina confirms who is speaking and **never** says which signal lit up, or that the money "will come through". She does not know whether it will.

::: exemplo The new script, with what it may not say
"I've confirmed your details. The bank has held R\$1,840 that So-and-so sent today at 5.40 pm, to check for fraud. The decision will come by Monday at 5.40 pm at the latest. It may come sooner, and I can't promise that. If you need to be paid today, there is a way: return the whole amount to the payer, in the app, and agree another method. Would you like me to stay on the line while you decide?"

**Left out of the script:** the criterion used, a guess about the outcome, and the word "suspect" to describe Higino.
:::

That Friday nobody said this. The customer was honest, the money was released on Sunday, and Higino paid for the van with cash borrowed from his brother-in-law.

### What research shows at the other end of the line
Lailah Vilela and Ada Ávila Assunção studied, from the inside, a Brazilian call centre with 2,285 people. The length of each call earned a mark. In one department, going from 4 min 46 s to 5 min 02 s dropped the assessment from eight to one [@vilela2004, p. 1072-1073]. **Sixteen seconds.** There was a script even for tone of voice, and real situations did not fit inside it [@vilela2004, p. 1074-1075].

The same article blocks a hasty conclusion. Part of the hurry came from a regulator's demand, that 95% of calls be answered in under ten seconds [@vilela2004, p. 1072]. That rule protects the people in the queue. The company, according to the authors, met it by squeezing each person instead of adjusting how many there were. It is a telephone company's call centre, in 2002, studied after complaints to the trade union. It is not a portrait of them all.

::: exercicio Forty seconds on the phone
A cake maker has rung. The bank held R\$960 at 9.15 am on Wednesday, and she delivers a cake tomorrow. Write what you would say and read it aloud. It has to fit in 40 seconds.
:::
::: solucao
One version: "Thank you, I've confirmed it's you. The bank has held the R\$960 that arrived today at 9.15, to check for fraud. The latest it can take is Saturday at 9.15 am, and you'll be told when there's a decision. I can't speed it up or know the outcome. If the money is for tomorrow's cake, you can return the whole amount to the payer and be paid another way. Shall I show you where that is?"

**Marking, from 0 to 5.** It gives the amount, the time and the right deadline: Wednesday plus 72 hours is Saturday (2). It offers the return as her choice, without pushing (1). It admits what it does not know (1). It reveals no criterion and does not treat her as guilty (1). If it ran past 40 seconds, cut the apology, and not the deadline.
:::

**One step up.** A principal treats Corina's screen as part of the Pix design, with the same care as Higino's screen, and puts on the dashboard how many people rang again the same day. A director finds her own signature in two places. She holds Orestes to the fraud that got through and Domingas to the length of the call. **Nobody is held to Higino's Saturday.** And the 72 hours, which the rules give as a limit, became the team's working plan because she never asked how many of those hours were analysis.

## If you have been caught by a scam, start here
This table is for using, not for studying. It applies to Pix in Brazil and was read on 29 December 2026. Hurrying helps: the money usually leaves the receiving account quickly.

| Order | What to do | What to know |
|---|---|---|
| 1 | In **your own** bank's app, in the Pix area, look for "MED" or "Contestar Pix" and register the dispute. If you cannot, call the bank's customer service | It covers scams, coercion, a stolen phone and transactions you did not make, even if your password was used. The time limit is 80 days [@guiamed, p. 12-14] |
| 2 | Write down the reference number | You will need it in the next steps [@senado2026] |
| 3 | File a police report (*boletim de ocorrência*). In some states it can be done online | It serves as evidence [@senado2026]. The bank **may not** demand the report before opening the request; it may ask for documents afterwards [@guiamed, p. 14] |
| 4 | If the bank does not solve it, go to its ombudsman and to Procon, the consumer protection office | The central bank points to these routes for the individual case [@cartabc, p. 144] |
| 5 | Register a complaint with the central bank, online or by telephone on **145**, Monday to Friday, 8:00 to 18:00 | The bank has up to 10 business days to reply. The central bank does not decide your case; it uses the complaint for supervision [@cartabc, p. 144-146] |
| 6 | Go to the public defender's office or a lawyer | The return mechanism does not exhaust your rights |

To protect yourself from now on, there are two free central bank services. **BC Protege+** tells institutions that you do not want accounts opened in your name [@protege]. **Registrato** shows accounts, debts and Pix keys linked to your CPF [@agbrasil2026]. Both need a silver or gold gov.br account. Get in by typing the official address. Nobody from the central bank calls offering help to recover a Pix payment, and anyone who charges to do so is trying the second scam. That last sentence is the lesson's advice.

The mechanism does **not** serve for a purchase that is late, a change of mind or a Pix payment sent to the wrong person by mistake [@guiamed, p. 13]. In a mistake, ask the receiver to return it, through your bank.

And if **your** money was held because of an unfair dispute? Answer the bank with what proves the sale: messages, an invoice, proof of delivery. If the amount is debited, you may contest the return [@guiamed, p. 18].

## What the courts have been asking the receiving bank
Anyone designing the receiving side should read two decisions of the Superior Tribunal de Justiça, Brazil's highest court for non-constitutional matters. We read the news reports, and not the full rulings. Nothing here replaces a lawyer.

In January 2025, by majority, the Third Panel decided that a digital bank was not liable for a scam merely because the account used was one of its own. If the institution fulfilled its duty to verify the holder's identity and to prevent money laundering, there is no defect in the service. If it did not, there is [@stjleilao2025].

In October of the same year, unanimously, the same panel added another piece. If it is proved that the bank, within a reasonable time, did not monitor and did not act against suspicious movements in an account **used repeatedly** for unlawful ends, it is liable. In the case judged, the bank was not ordered to pay, because the victim did not bring that proof or ask for the burden to be reversed [@stjconta2025].

For the architecture, the two decisions become one question: three years from now, will we be able to show **what we knew about that account, on what day, and what we did**? That calls for a record of the decision with the version of the rule and the data used, and not only the result. The record that protects the honest bank is the same one that helps the victim.

## When this design is too much
A co-operative with two thousand members may need almost none of this. Smaller institutions take part through another one, which connects to the central bank and settles for them. The contract defines the connection between the two [@res195, regulation, art. 7, § 2].

In that case, six readers, tombstones and a budget per stage are the supplier's problem. Three things are still yours, and cannot be contracted out:

- the **unique key in the ledger**, because the supplier repeats messages too;
- the **daily reconciliation** between your ledger and its list;
- the **decision about the person's account**: holding, marking, telling and listening.

The sign that it is time to grow is not volume. It is the first time the supplier went down and you could not say who had money to receive.

# agora
## An afternoon with the Pix team, in six questions
This route is for reviewing a receiving flow that already exists. Set aside two hours and invite the people who run it, who answer customers and who look after fraud. Ask to see the screen, the log and the code, and not the diagram.

1. **Show one of today's Pix payments in its four stages.** Acceptance, settlement, credit and notice, with the four times. If one of the times does not exist, you have found the blind stretch.
2. **Where does the key that prevents a repeated credit live?** If the answer has an expiry date, ask what happens the day after.
3. **What happens to an order that arrives after the outcome?** Ask for it to be simulated in a test environment.
4. **If crediting stops now, does acceptance stop with it?** Who switches it off, and in how many seconds?
5. **When was the last reconciliation with the central bank's list, and what did it find?** "It never finds anything" is a sign that it may be comparing the wrong thing with itself.
6. **Show the message the person gets when their money is held.** Read it aloud. Would anyone understand how long they have to wait?

The answers fit on one page. Whatever has no answer becomes the work list, in this order: 4, 2, 5, 3, 6 and 1. The first four protect money.

## The decision record, filled in
The lesson's main choice, in the short format of [aula:adrmodelo].

**Title.** Credit Pix on the outcome, with a unique key in the ledger and a joint stop.

**Context.** We receive 40 Pix payments a second at peak. The outcome arrives by reading, with repeats and no global order. In August, a faulty version left 32 payments without a credit for four hours (an invented case).

**Decision.** (1) The order creates a provisional note, invisible to the person. (2) The outcome creates the entry and the notice in the same transaction, with the payment key unique in the ledger. (3) A closed payment never reopens. (4) If crediting has been stopped for more than five seconds, acceptance stops. (5) Forty-five seconds after every stop, an automatic reconciliation compares the three lists.

**Alternatives turned down.** Crediting on acceptance: it creates money if the order is rejected. A cache of repeats, with 24 hours: it forgets before a reprocessing. A single reader to keep the order: throughput falls to a sixth, and the order is not needed.

**Consequences.** We refuse sales when crediting stops. The commercial director knows this and has signed. The entries table gains a constraint, and saving becomes a little slower.

**Review when.** The 40-second limit changes; the number of readers allowed changes; or the reconciliation finds a credit without a settlement.

Item 4 causes the most argument, and that is why it is written down. It trades a visible damage, the lost sale, for an invisible one. Without the record, in the next outage somebody switches acceptance back on "so as not to lose sales".

## Exercises
::: exercicio The size of the doubt
The bank receives 120 Pix payments a second on the primary channel. The time between acceptance and credit is 0.5 seconds on average. The reader and acceptance stop together at 10:00. (a) How many payments are in doubt, on average? (b) What is the limit given by the theorem, with $L = 40$ s and $D = 1$ s? (c) At what time can the reconciliation start?
:::

::: solucao
(a) By Little's law, the average quantity in the interval is $120 \times 0.5 = 60$. (b) The interval is $L + D = 41$ seconds long, so there are at most the acceptances of that period: $120 \times 41 = 4{,}920$. (c) At 10:00:40, with some slack for differences between clocks. Item (a) is what you expect; item (b) is what is guaranteed. The distance between the two shows how pessimistic the limit is: it supposes that every settlement takes the maximum time.
:::

::: exercicio A tombstone without an order
The team proposes saving space: record the tombstone only for **settled** payments. The rejected ones do not move money. What goes wrong? Show a sequence.
:::

::: solucao
The rejection is read first and, as it creates no tombstone, nothing is recorded. Then the late order is processed, finds an unknown payment and creates the provisional note. The outcome has already gone by and does not return. The note stays for ever. The money is right, and the "to come" field and any report that adds up notes are wrong. There is another cost: the bank replies "accepted" to an order that is already dead.

The alternative that really saves space is another one: give notes an expiry. A note more than $L$ seconds old without an outcome can be looked up and undone. That trades memory for one more routine.
:::

::: exercicio The budget with a guarantee
The path has three stages. The reading team promises 0.3 seconds with 0.5% of breaches. The accounts team promises 0.6 seconds with 1%. How much time and how much risk are left for the fraud assessment, if the target is 2.3 seconds in 95% of cases? And if the internal target is 2.0 seconds in 99%?
:::

::: solucao
Time: $2.3 - 0.3 - 0.6 = 1.4$ seconds. Risk: $5\% - 0.5\% - 1\% = 3.5\%$. The assessment has to answer within 1.4 seconds in 96.5% of cases. With the internal target, 1.1 seconds are left, and the risk becomes $1\% - 0.5\% - 1\% = -0.5\%$. It is impossible to guarantee it this way. The way out is to renegotiate the risk of the first two stages, and not to squeeze the third. The theorem gives a sufficient condition: the target may still be met in practice, but nobody can promise it.
:::

::: exercicio Holding and crediting
Write, in SQL, the receipt with a precautionary hold in a single transaction. The account has the columns `balance` and `held`; the available amount is the difference. Explain what is seen if the machine crashes in the middle.
:::

::: solucao
```sql
begin;
insert into ledger (key, account, amount, kind)
  values ('E77', 'account-1', 250, 'pix received');
insert into hold (key, account, amount, until)
  values ('E77', 'account-1', 250, '2026-12-29 14:02');
update account set balance = balance + 250,
                   held = held + 250
  where id = 'account-1';
commit;
```
The excerpt is for reading and was not run. If the machine crashes before `commit`, nothing happened, and the message will be delivered again. If it crashes afterwards, everything happened, and the ledger's unique key refuses the repeat. At no instant does another transaction see the larger balance with the smaller hold. With two commands in separate transactions, it would.
:::

::: exercicio When the race assumption fails
The fraction $m_s/(m_s+m_r)$ assumed independent times. Give one reason for them to be dependent in real life, and say in which direction the error goes.
:::

::: solucao
A large, fast scam attracts attention: the person notices at once, and whoever received the money also moves faster. Both times fall together. If they fall in the same proportion, the fraction does not change. Another path: accounts used many times have automatic exits, with a very small $m_s$, and reach many victims. Weighting by victim, and not by account, makes the result worse. The exercise shows that the median of a mixed group misleads: work it out by type of scam and add up afterwards, as in [aula:taxabase].
:::

## A qualifying case: the 0.9-second proposal
Alameda wants to advertise "your Pix arrives in less than 1 second". The product director brings the proposal and the data. The numbers are invented.

| Fact | Value |
|---|---|
| 1. Acceptance time today, half and 95% | 0.7 s and 1.9 s |
| 2. Time from settlement to credit, half and 95% | 0.2 s and 0.6 s |
| 3. Share of acceptance spent on fraud assessment, on average | 0.45 s |
| 4. Precautionary holds per day, and how many are released | 310, and 190 released |
| 5. Accounts marked for confirmed fraud in the month | 420 |
| 6. Of these, how many the engine had already flagged at the first payment received | 260 |
| 7. Complaints of the "my Pix has not arrived" kind, per month | 1,150 |
| 8. Of these, how many were holds without an understandable notice | 610 |

The proposal: assess fraud **after** the credit, in the background. Acceptance would fall to 0.25 seconds. The fraud team is against it. Customer service is in favour, because "half the complaints are about delay".

**Write the recommendation in up to two pages.** Say what the data allow you to conclude, what still has to be asked and what to do on Monday.

::: solucao One defensible answer, and other possible ones
**What the data say.** Customer service's sentence is wrong. Of the 1,150 complaints, 610 (53%) are about badly explained holds, and not about delay. Speeding up acceptance solves none of them.

Moving the assessment to after the credit takes the bank out of the only position where the race is won. Fact 6 gives the size: 260 of 420 accounts (62%) were flagged at the **first** payment received. In the background, that signal would arrive with the money already free. The rules also restrict it: the precautionary hold must be simultaneous with the credit, which is incompatible with "afterwards" [@bcb1, regulation, art. 39-B].

**What can be promised.** The advertisement mixes clocks. The bank controls acceptance and credit. Settlement and the other bank's time are not its own. "In less than 1 second" would be false in a good share of cases, and fact 1 already shows 95% at 1.9 seconds for acceptance alone.

**The recommendation.** (1) Turn down the proposal. (2) Rewrite the hold notice and measure again in 30 days; it is the cheapest change, for 53% of the complaints. (3) Shorten the assessment without moving it: account data ready in a local store, a simple rule first and a model only for what the rule does not decide. (4) Advertise what is true: "you get the notice as soon as the money is available".

**What still has to be asked.** How many of the 190 released each day are the same people, repeated? What is the loss per account flagged late? How much of the 0.45 seconds is waiting for another team?

**Another defensible answer** accepts background assessment for **small** payments from someone who always pays the same person, with a precautionary hold only for the rest. It has to show what that does to low-value, repeated scams, and who approves the limit.

**Marking criteria.** Worth most: noticing that the main complaint is not about speed (3 points); using fact 6 and the simultaneity requirement (3); separating what the bank controls from what it does not (2); proposing a measure with a deadline and a number (1); saying who loses with each choice (1). A point is lost by writing "improve the experience" without saying whose.
:::

## A research project that fits in one term
**Question.** How much time passes between settlement and visibility for the receiver, and how much of it varies between institutions?

**Why it matters.** We did not find a public indicator for this stretch in this reading.

**Method.** Volunteers with accounts at five or more institutions send Pix payments of R\$0.01 to themselves, at random times, for four weeks. The payer's receipt carries the date and time of the transaction. A second device records when the notice arrives and when the balance changes. The protocol goes through the ethics committee, and nobody uses a third person's account.

**Data.** About 20 payments a day per pair of institutions give more than 500 observations per pair over the period. Compare medians and P95s with resampling intervals, in blocks of days.

**Threats to validity.** The device's clock and the receipt's are different: measure the drift against a time source before each session. The notice depends on the phone's system: analyse the balance separately from the notice. A minimum-value payment between accounts of the same person may be treated differently. And volunteers have better devices than the country's average.

**What would change this lesson's conclusion.** If the P95 of visibility is the same as that of settlement at almost all of them, the blind stretch is a problem of rules, and not of practice.

# lembrar
## What is firm, and with what support
| Statement | Support |
|---|---|
| After settlement there is no way back, only another payment | Rule in force |
| Settlement requires the acceptance of the receiver's bank | Rule in force |
| Messages may repeat, and the bank has to handle it | Official manual |
| The state of the payment does not depend on the order of messages, with three states and a tombstone | Proof in this lesson, under its conditions |
| The doubt closes within a known time after the stop | Proof in this lesson, if acceptance stops with it |
| Scam money usually leaves within minutes | The regulator's case and a simulator; data per transaction are missing |
| Holding before the money is free recovers more than asking for it back | A consequence of the race, with support from simulation |

The last two lines are weaker than the others. They come from a case told in training and from a model with declared assumptions. The central bank publishes monthly totals, and not the time between the credit and the exit.

## The debate: how much friction is an instant payment worth
One position defends the pause. If the damage happens in minutes, a compulsory interval in suspicious cases gives the victim back the time the system took away. The Brazilian rule already lets the payer's bank hold a suspicious order for up to 30 minutes by day and 60 at night [@bcbtempos, p. 5], and the receiver's bank keep it for 72 hours.

The other position remembers who pays for the pause. Most of what is held back is honest. People who sell in the street, who are paid by the day or who have no savings feel the wait in a way the average does not show. A master's dissertation at USP, with nine interviews and a questionnaire of about 300 answers, found that people's distrust of Pix comes from scams and from interactions, and not from failures in the system [@miura2025, p. 10 of the PDF]. The sample had far more schooling than average, as the author records, so the opinion of those who would feel the pause most is poorly represented.

Both positions may be right for different people. What decides is the pair of numbers that almost no dashboard shows together: how much the pause prevented, and what it took from whom.

## Open problems
**How much does exchanging information between banks shorten the race?** The central bank plans a direct, automated flow between the institution that placed the hold and the one that started the payment [@gestaopix2025, p. 25]. *How to investigate:* compare the time to a decision before and after adoption, at institutions that join on different dates. *Threat:* whoever adopts first is usually whoever was already doing better.

**Does tracing across several accounts change the game or change the player?** The PixSim authors project that it increases the share recovered, and warn that the projection depends on assumptions with no published data yet [@pixsim2026, p. 19]. *How to investigate:* the official series for 2026 and 2027, split by change of rule. *Threat:* people who commit fraud adapt too.

**How do you verify the code, and not only the design?** Our program explores 32 situations of a design. The distance to the real system is large. *How to investigate:* generate the sequences from the model and run them against the system in a test environment. *Threat:* a simulation of the central bank made by the same team repeats the team's mistakes.

**Is there such a thing as a fair hold?** In the documents we read there is no public target for how many holds may be unfair. *How to investigate:* samples reviewed by independent people, with results by income band and type of account. *Threat:* income data are themselves sensitive.

## What would make this lesson change its mind
A design that credited on acceptance would become defensible if acceptance came with a guarantee: if the rules made settlement compulsory after it. Today they do not, because the time limit may run out in between.

The joint stop would no longer hold if the group in doubt were always reconciled and credited in seconds, without people. Then accepting during the outage would cost little.

And the key in the ledger would matter less if delivery came in a single sequence. That was the European choice at the centre of the system. It suits whoever has few accounts and controls both ends.

## Five questions for Monday
1. Between "settled" and "credited", how many of our payments are there right now? Who can answer without raising a ticket?
2. If crediting stops, does acceptance stop?
3. What was the last difference the reconciliation found, and who explained it?
4. How many honest people did we block yesterday, and what did we tell them?
5. Which version of the manual did each number in the code come from?
