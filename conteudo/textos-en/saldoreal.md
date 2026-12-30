# ideia
::: limite What this lesson is
Passe da Feira, its people and its numbers are invented. The rules and documents were read on **29 December 2026**. Nothing here is legal, accounting or financial advice. If the doubt is about **your** account, speak to the institution; if it does not solve it, the official channels for Brazil are in [aula:pixreal].
:::

## "What is the balance?" is four questions in the same clothes
The first pass separated balance, hold and available amount. It remains to see why such a common word causes so much confusion. It answers four questions, asked by different people.

| Who asks | What they want to know | The right number |
|---|---|---|
| Lara, in the queue at the stall | Can I spend 60 now? | Available |
| Bento, checking the month | What has really come in and gone out? | Balance, or ledger balance |
| The accountant | How much was there on 31 March? | Balance **on a date** |
| Support | What did the screen show at 14:02, when she complained? | Balance **as it was known** at that time |

No number answers all four. A screen that shows only one, without saying which, leaves people to choose the question and get the answer wrong.

Brazil has a useful public definition. Account sharing under Open Finance requires three amounts to be separated: what is **available** for immediate use, what is **blocked**, and what is available plus whatever is invested automatically. And it warns that the first does not include the overdraft or the investments linked to the account [@ofcontas]. The same specification requires a fourth field, the date and time of the last update, and admits that it may be a few moments ago or "hours or days in the past", depending on how the institution captures the data.

Notice what the standard did. Instead of promising a fresh balance, it obliged each institution to **state the age** of what it sends. It is this lesson's idea, written into a technical standard.

In the United States, a text from the consumer protection agency described the pair of numbers that banks there use. The **ledger** balance is not reduced by holds from pending transactions. The **available** balance is, in general, the ledger one, plus deposits not yet cleared that the bank has already released, less debits authorised and not settled [@cfpb2022, p. 66937]. Hold on to the middle part. There, money that has not really arrived yet may count as available, by the bank's decision. The "Line by line" part shows the risk in that sum.

## The balance is a sum, and the sum has an algebra
Call the **ledger** the sequence of entries in an account, $e_1, e_2, \dots, e_n$, each with its amount $v_i$.

::: definicao Balance at a position
The balance up to position $k$ is $S_k = \sum_{i \le k} v_i$. The **version** of a balance is the position up to which it added. A balance without a position is a number without a date.
:::

Two properties come out of the definition and hold up almost all the engineering of the subject.

**You can carry on from where you stopped.** If you have $S_{17}$, you add the following entries and reach $S_{20}$ without rereading the first ones. Mathematicians say that the sum turns the joining of two lists into the adding of two numbers. That is what makes it possible to keep a copy ready.

**The order does not change the total.** Swapping two entries does not alter the end. It alters the path: the lowest amount of the month, and each balance in between. Many rules about fees, interest and holds look at the path, and not at the end. We will come back to this with a court case.

## An entry on its own does not exist
Zica's ledger says "-80, fruit stall". That money went somewhere: the stall's account received 80. A ledger that notes only one side can add correctly and hide that money was born or vanished.

**Double entry** has solved this for centuries. Each fact goes into at least two accounts, and the sum of everything is zero. David Ellerman showed that the method uses, without saying so, a construction that mathematics formalised only in the nineteenth century. A T-account is a pair of unsigned numbers, debit and credit. Two pairs are equal when their cross-sums are equal: [102 // 100] is worth the same as [2 // 0]. This set of pairs is a group, in which swapping the sides gives the opposite, and he named it the Pacioli group [@ellerman2014, p. 2-5].

His reading corrects an explanation repeated in courses. The "double" is not "it touches two accounts". That holds for any transaction, in any method. What is double is the **two-sidedness** of each account [@ellerman2014, p. 5-7]. And a system with signed numbers and one side only reaches the same result. The advantages of the old method, he says, are human: avoiding the negative number and giving a check that can be done in pencil.

For a programmer, that frees and obliges. It frees: an entry may carry a sign, as in this lesson's code. It obliges: **the sum per transaction has to be zero**, and the one that checks is the database, and not good intentions.

## Lara's money is somebody's debt
There is a trap with signs that brings many integrations down. To Lara, the 420 on the card are her money. To the company that issues the card, they are **a debt to Lara**. In the company's ledger, her account sits on the side of liabilities, next to what the company owes its suppliers. The company keeps the matching money in another account, on the side of what it owns.

That is why the same top-up of 500 appears as a credit on Lara's statement and, in the company's ledger, as **two** lines: money came into the company's bank and the debt to Lara grew. Ellerman shows that the debit and credit pair becomes a signed number in two ways, and that the choice depends on the type of account [@ellerman2014, p. 5]. Anyone who writes the integration without asking "whose sign?" gets half the accounts right and turns the other half upside down.

Seeing it as a debt also explains a design rule. If the sum of all customers' balances does not match the money set aside for them, the problem is not a screen. It is a promise. That is the check accounting makes of the whole system, and no check per account replaces it.

## Whose idea is this?
The story usually starts in 1494, with Luca Pacioli's treatise. B. M. Lall Nigam challenged it in 1986. He described the *bahi-khata*, an Indian system of books, as double entry many centuries older, taken to Italy by traders [@nigam1986, abstract]. The following year, Christopher Nobes answered in the same journal that the evidence was hearsay [@nobes1987, abstract].

We read only the abstracts, and do not settle the dispute. It serves this lesson for another reason. Both sides accept that traders in different places needed the same thing: to know how much they had, without trusting a single memory.

In 1982, William McCarthy took the step that matters to architecture. He proposed that a shared system keep **resources, events and agents**, in a way that serves accountants and people who are not accountants [@mccarthy1982, abstract]. In this view, which is our reading of it, the balance stops being a field somebody updates and becomes a question put to the events. Passe da Feira's ledger comes from there. The ready copy exists for speed, and never for authority.

## What stays with the neighbouring lessons
How to keep a read copy, and rebuild it, is in [aula:leituramodelo]. Writing and then reading, in [aula:lerescrita]. Why a copy falls behind, in [aula:replica]. Keeping events as the source, with the two timelines, in [aula:sourcing]. Splitting a quantity into quotas, in [aula:agregado]. The statement as a document, with what the rules require it to show, in [aula:extrato]. The daily reconciliation on a large scale will be in [aula:reconciliar].

Here we deal with the **number**: which question it answers, when you may decide with it, how to show its age and what happens when it misleads someone.

# imagine
## The notebook gets almost everything right, and the stall next door is missing
Dona Zica's notebook has the two right parts. The lines are the ledger. The total in pencil is the copy, and "up to line 18" is the version. When the cover and the lines disagree, nobody argues with the lines.

**The pencil is a choice.** Ink suggests truth. A total in pencil says, without words, that it may be rubbed out and done again. An app screen has no pencil. Every number on it looks like ink, and so its age has to be written.

**The picture hides the holds.** At the bakery, the person takes the bread and the line is written. On the card, there is an interval between "you may take it" and "it has been paid", and in it the money is promised. You would have to imagine a second pencil, of another colour, with the list of what was agreed and not yet delivered.

**And it hides who else writes.** Dona Zica is the only one who makes notes. In a system, three stalls, an app and an overnight routine write at the same time. The question stops being "what did the sum come to?" and becomes "in what order did we all write?".

The last difference is the most serious. At the bakery, anyone who disagrees opens the notebook and adds up alongside her. In the app, people see only the cover. A fair system gives them a way to the lines.

# preveja
## Four predictions about balances that look obvious
**"If they are going to give me back 50, I can count on it already."** A pending incoming payment is somebody else's promise. A pending outgoing payment is **your** promise. Both appear with the same word, pending, and must be treated in opposite ways. Counting the incoming one too soon is approving today a purchase that depends on someone keeping their word tomorrow.

**"The order of entries does not matter, because the sum is the same."** The total is the same. The number of times the account went negative along the way is not. With a balance of 100 and eleven purchases, the same list may cause one overdraft or ten, depending on the order in which they go in. The "Line by line" part proves which orders are the best and the worst.

**"Updating more often makes the balance more right."** It makes it **newer**. A wrong balance, updated every second, is still wrong, now with an air of care. Right and new are different axes. The first is tested by comparing at the same version; the second, by measuring the distance to the end of the ledger.

**"People who look at their balance all the time are better organised."** Perhaps. But those who are worse off may look less, and those who look a lot may be the ones already at ease. To know whether a reminder helps, you have to draw lots for who receives it. The "Break it on purpose" part brings two studies that came close to that.

## Why so many people answer 420
In the prediction's question, 420 is the answer of someone who did the right sum for another question. They added what is completed, and that is the balance.

The study by Victor Stango and Jonathan Zinman, with American accounts followed for up to three years, quotes a survey in which most people said they had overdrawn because they **thought there was enough money** [@stango2011, p. 3]. They did not get the sum wrong. They used a number that answered something else, or that was old.

::: exemplo Before you go on, try this test
Open the app for an account of yours. Without touching anything, answer: is the large number balance or available? Does it include a credit limit? What time is it from? If you do not know one of the three, imagine someone in a hurry, in a queue, with the sun on the screen.
:::

# rodar
## The available amount is the worst case, and not the likeliest
The code in the prediction worked out `balance - reserved`. Why take away all the holds, if some will be undone? Because the available amount is not a bet. It is a guarantee. The program below tests that by force: it tries **every** possible outcome of the pending items, in **every** order, and keeps the lowest amount the balance reaches.

```python rodar
from itertools import permutations, product

balance = 420
pending = [("honey stall", -60), ("tent hire", -90), ("promised refund", +50)]


def lowest(items):
    """The lowest balance, for any outcome and order."""
    low = balance
    for outcome in product((0, 1), repeat=len(items)):
        pairs = zip(outcome, items)
        amounts = [v for d, (_, v) in pairs if d]
        for order in permutations(amounts):
            now = balance
            for v in order:
                now += v
                low = min(low, now)
    return low


outgoing = sum(v for _, v in pending if v < 0)
hopeful = balance + sum(v for _, v in pending)
print("balance:", balance)
print("lowest possible balance:", lowest(pending))
print("balance minus pending outgoings:", balance + outgoing)
print("counting the pending refund too:", hopeful)
```

The complete search gave 270, the same as taking away the two outgoing items and ignoring the incoming one. It is no coincidence, and the next part proves it. The last line of the output is the trap: counting the promised refund, the program would say 320. Somebody would spend 300, and a late refund would be enough to tip the account over.

```svg alt="Two paths of the balance, starting at 420 and ending at 320. In the first, the incoming payment comes first and the balance never goes below 320. In the second, the outgoing ones come first and the balance reaches 270" legenda="Both paths have the same three pending items and the same end. The yellow line is the available amount: the lowest point that some path reaches."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><path d="M52 20V214H388" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M76 82L168 51L260 88L352 144" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><circle cx="76" cy="82" r="5" fill="#34d399"/><circle cx="168" cy="51" r="5" fill="#34d399"/><circle cx="260" cy="88" r="5" fill="#34d399"/><circle cx="352" cy="144" r="5" fill="#34d399"/><path d="M76 82L168 138L260 175L352 144" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="76" cy="82" r="5" fill="#fb8b8b"/><circle cx="168" cy="138" r="5" fill="#fb8b8b"/><circle cx="260" cy="175" r="5" fill="#fb8b8b"/><circle cx="352" cy="144" r="5" fill="#fb8b8b"/><path d="M52 175H388" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="46" y="87.0" font-size="15" text-anchor="end" fill="#e6edf3">420</text><text x="46" y="180.0" font-size="15" text-anchor="end" fill="#facc15">270</text><text x="200" y="34" font-size="15" text-anchor="middle" fill="#34d399">the incoming payment first</text><text x="258" y="199.0" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">the outgoing ones first</text><text x="374" y="166.0" font-size="15" text-anchor="middle" fill="#e6edf3">320</text><text x="76" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">now</text><text x="352" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">end</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M76 82L168 138L260 175L352 144"/></circle></svg>
```

A practical reading: ask of each part, "can it make the account worse?". If it can, it goes into the sum **now**, in full. If it can only make it better, it stays out until it happens.

## The life of a hold has four endings
A hold is not a small entry. It is an object with a beginning, a time limit and an end. The most common case at Passe da Feira:

1. **10:02.** Lara orders a jar of honey. The stall does not know the weight yet. The system **holds** 60. The balance is still 420, and the available amount falls to 360.
2. **10:09.** The jar weighed less. The stall charges 48. The hold becomes an **entry of 48**, and the remaining 12 return to the available amount.
3. Or the stall gives up. The hold is **cancelled**, and the 60 come back.
4. Or nobody does anything. The time runs out, and the hold **expires**.

```svg alt="A hold of 60 with four exits: confirmed in full, confirmed in part, cancelled or expired, each with what happens to the balance and the available amount" legenda="The dashed box is a promise. The four on the right are the only possible endings, and each hold reaches only one. The bottom one is the one teams forget."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="8" y="104" width="112" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="64" y="127" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Hold</text><text x="64" y="147" font-size="15" text-anchor="middle" fill="#facc15">60</text><path d="M120 131C160 131 150 36 186 36" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M178 30L187 36L178 42" fill="none" stroke="#34d399" stroke-width="2.5"/><rect x="190" y="10" width="202" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="291" y="32" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">confirmed in full</text><text x="291" y="52" font-size="15" text-anchor="middle" fill="#e6edf3">balance falls 60</text><path d="M120 131C160 131 150 102 186 102" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M178 96L187 102L178 108" fill="none" stroke="#6aaeff" stroke-width="2.5"/><rect x="190" y="76" width="202" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="291" y="98" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">confirmed in part</text><text x="291" y="118" font-size="15" text-anchor="middle" fill="#e6edf3">falls 48, 12 back</text><path d="M120 131C160 131 150 168 186 168" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M178 162L187 168L178 174" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><rect x="190" y="142" width="202" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="291" y="164" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">cancelled</text><text x="291" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">60 comes back</text><path d="M120 131C160 131 150 234 186 234" fill="none" stroke="#f472b6" stroke-width="2.5"/><path d="M178 228L187 234L178 240" fill="none" stroke="#f472b6" stroke-width="2.5"/><rect x="190" y="208" width="202" height="52" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="291" y="230" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">expired</text><text x="291" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">60 back; say so</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M64 131H120C160 131 150 36 186 36H290"/></circle></svg>
```

TigerBeetle, a database made for financial entries, documents this design with names of its own. The pending transfer occupies a separate field and does not touch the posted amount. Later it is posted, in full or in part, voided, or it times out. It can be resolved only once [@tigerbeetle]. Two details there hold for any system:

- **the limit is checked when holding**, and not when confirming. If the promise would go over the balance, it fails at once;
- **resolving does not alter the hold**. It creates a new record that points to it. The story of how the money was promised and given back stays whole.

The design is not only for cards. In the Pix settlement system, the central bank does the same with the banks' money: on receiving an order, it blocks the amount in the paying bank's account, and settlement uses exactly what was blocked [@res195, regulation, art. 36 and 39]. If the receiver's bank does not accept, or the time runs out, the order is rejected and there is nothing to undo.

The ending that teams forget is the fourth. A hold with no time limit is money trapped for ever, and nobody complains about it in the right place. The person calls saying "money has gone missing", support adds up the statement and finds everything right. Both are correct: the balance is right and the available amount is wrong.

## A hold that grows by itself
There is a kind of hold that does not come from a purchase. In Pix, when a dispute for suspected fraud arrives, the receiver's bank holds the amount requested or, if smaller, whatever there is. The current wording requires more: if money comes in afterwards, the hold is **topped up**, to the amount requested or until the review ends [@bcb1, regulation, art. 41-D].

That is a balance with memory. Each incoming amount changes two numbers, and the order of the operations counts.

```python rodar
balance, held, claim = 80, 0, 250


def show(text):
    print(f"{text}: balance {balance}, held {held}, available {balance - held}")


def top_up():
    """Hold up to the claim, never more than the money there."""
    global held
    held = min(claim, balance)


show("before the notice")
top_up()
show("notice for 250")
for amount in (100, 40, 90):
    balance += amount
    top_up()
    show(f"{amount} comes in")
claim = 0
top_up()
show("review closed, no fraud")
```

Follow the third line. 100 reais come in and the available amount stays at zero. To the person, the money "has not arrived". To the ledger, it has. Both sentences are true, and the screen has to say both: "received: 100; held: 100, because of the review of the payment of such a day". The Pix rules ask for almost that: immediate notice with the reason, the amount held, the maximum time and the details of the disputed payment [@requisitos, p. 113].

Now imagine the credit and the hold in two separate steps. Between them, the available amount is 100 for an instant. An automatic payment scheduled on that account goes through. The claim for 250 is never completed, and nobody finds the fault, because the two final numbers add up. Crediting and holding have to be in the **same** transaction.

## A day in the life of Zica's card, seen from four places
Dona Zica pays suppliers with the card. Follow one morning. The ledger is the truth; the app's copy is a few seconds behind.

| Time | What happened | Ledger: balance and available | Her screen |
|---|---|---|---|
| 8:00 | Start of the day, version 40 | 700 and 700 | 700, version 40 |
| 8:15 | Hold of 150 at the flour stall | 700 and 550 | 700, version 40 |
| 8:15 and 3 s | The copy catches up | 700 and 550 | 550, version 41 |
| 8:40 | The flour is charged: 150 | 550 and 550 | 550, version 42 |
| 9:10 | A sale of 90 comes in | 640 and 640 | 640, version 43 |
| 9:11 | Correction: the sale was for 80 | 630 and 630 | 630, version 45 |

Three questions that support receives, and where each answer is.

**"At 8:15 the screen said 700 and my next purchase was refused."** The screen was at version 40, and the decision used the ledger, at 41. Both right. If the screen showed "up to entry 40", the support worker would explain it in ten seconds.

**"My balance went down by itself at 9:11."** It went down because somebody corrected it. The correction left two entries: one that undoes the 90 and another of 80. The screen jumped from version 43 to 45. A screen that shows only the final amount turns an honest correction into a fright. Show the correction as a line, with the reason.

**"How much did I have at 9:10?"** It depends on what you mean. At that moment, the system **said** 640. Today we know that it was 630. The two answers serve different requests, and keeping only one of them is losing the other.

## A night of reconciliation, from beginning to end
The first pass wrote the comparison. Around it there is a routine, with people inside. This is the one at Passe, with invented numbers.

1. **1:00. Fix the cut.** The routine notes the last global position of the ledger, say 9,441,207. Nothing after it joins tonight's conversation.
2. **1:01. Add up the ledger to the cut.** Per account, with the version. This runs on a replica, far from the purchases.
3. **1:20. Read the copies.** Each one declares its version. The comparison uses the ledger at **that** version, and not at the cut.
4. **1:35. Separate into three piles.** 79,640 match. 352 are behind. 8 are different.
5. **1:36. Rebuild the late ones** that are more than five minutes behind, and count how many there are. The number goes to the dashboard. A delay that grows night after night is a warning.
6. **1:40. Keep the 8.** Both amounts, both versions, the path that built the copy. Only then, rebuild.
7. **8:30. A person looks at the 8.** Six came from the same minute of the same version of the program. She looks for other accounts from that minute, including among those that "match".
8. **9:00. The team decides whether to tell anyone.** If a person's screen showed a wrong amount and they made a purchase based on it, they deserve to know.

Step 6 before rebuilding is the difference between mending and learning. Step 8 is the one that is almost never written down. And the night's total, 79,640 plus 352 plus 8, has to come to 80 thousand: an account that went into no pile is a fault in the reconciliation.

# linhas
## Line 8 is a promise, and it can be proved
Line 8 of the code takes the reserved amount away from the balance. The search in the previous part tested one case. Now for all of them.

::: teorema The available amount is the lowest balance that can still happen
An account has balance $S$ and pending items with amounts $p_1, \dots, p_n$, positive or negative. Each pending item may end at any amount between zero and $p_i$, and in any order. Then the lowest possible balance, over all outcomes and moments, is

$$ D = S + \sum_{p_i < 0} p_i $$
:::

::: demonstracao
**No outcome goes below $D$.** At any moment, the balance is $S$ plus the sum of the amounts already resolved. Each resolved amount is at least $p_i$, if $p_i$ is negative, and at least zero, if it is positive. The items still open contribute zero, which is also not less than a negative $p_i$. So the sum is at least $\sum_{p_i<0} p_i$.

**Some outcome reaches $D$.** Resolve first all the negative items, in full, and no positive one. At that moment the balance is exactly $D$.
:::

::: teorema Accepting up to the available amount is the most generous rule that never fails
A new purchase of amount $v$ keeps the account from going negative in every outcome if, and only if, $v \le D$.
:::

::: demonstracao
The purchase comes in as one more negative pending item. The lowest possible balance becomes $D - v$. If $v \le D$, it is greater than or equal to zero, and no outcome leaves the account negative. If $v > D$, it is negative, and the first proof shows an outcome in which that happens.
:::

It is a short proof with two large consequences.

**Anyone who approves above $D$ is betting.** It may be a good bet: the bank knows the person and takes the risk. But it is credit, and it should have the name, the price and the authorisation of credit.

**The hidden assumption is "between zero and $p_i$".** If the final charge may go over the hold, as in a hotel that adds the minibar, the theorem does not protect. Either you hold the maximum, or you forbid charging above what was held. TigerBeetle refuses a posting that exceeds the hold [@tigerbeetle].

The idea of accepting only what fits in any outcome belongs to the *escrow* method, by Patrick O'Neil, created so that long transactions would not lock an amount in great demand [@oneil1986, abstract]. In [aula:agregado] it appears dividing seats into quotas.

## Checking and deducting in a single gesture
The theorem speaks of an instant. The real system has two stalls charging at the same time. If each reads $D = 100$ and deducts 80, both respected the rule and the account broke.

The first pass's solution puts the condition and the change in the same command. It is worth looking at why that is enough. The database queues the two writes to the same row. The second finds the amount already deducted and the condition false. No row changes, and the program learns that from the count. The rule does not depend on whoever wrote the program having remembered to lock.

Three conditions hold this up:

- the available amount is **one column** or fits in a locked row. If it is worked out on the spot, by adding a table of holds, the command does not protect: two simultaneous sums do not see each other. [aula:corrida] shows that case;
- the hold and the deduction go into the **same transaction**. Deducting without saving the hold creates a gap nobody can explain;
- the `CHECK` constraint stays as a second lock, for the program that somebody will write two years from now.

And when the account is in too much demand? A large stall receives hundreds of credits a minute, and they all wait on the same row. Before splitting the account into pieces, look at the sign of the operation. **Credits need no condition.** They only improve $D$. They can be saved in the ledger without touching the available amount and added in batches, with a small delay on the side of safety. Only the debit needs the locked row. This asymmetry, which comes from the theorem, solves many cases without any new component.

## The same list, ten times the fees
A bank processes the day's debits overnight. The account does not have enough for all of them. In what order do they go in? The final balance is the same. The number of debits without cover is not.

::: teorema Largest first is the worst order; smallest first is the best
An account has balance $B \ge 0$ and receives only positive debits. Call an overdraft each debit that leaves the account negative. Among all orders, "largest to smallest" produces the most overdrafts, and "smallest to largest", the fewest.
:::

::: demonstracao
As there are only debits, once the account goes negative it does not come back. The covered debits are, therefore, the first $k$ in the order, for the largest $k$ whose sum does not exceed $B$.

Put the debits from largest to smallest and let $k$ be the number covered. The sum of the $k$ largest is at most $B$. In any other order, the sum of the first $k$ is at most the sum of the $k$ largest, and also does not exceed $B$. So every order covers at least $k$. Hence largest first covers the minimum.

The other side is the same. If some order covers $m$ debits, the sum of the $m$ smallest is at most the sum of those $m$, and does not exceed $B$. So smallest first covers at least $m$.
:::

```python rodar
from itertools import permutations


def overdrafts(balance, debits):
    """How many debits post with no balance to cover them."""
    n = 0
    for d in debits:
        balance -= d
        n += balance < 0
    return n


purchases = [990] * 10 + [10_000]  # in cents
print("in the day's order:", overdrafts(10_000, purchases))
largest = sorted(purchases, reverse=True)
print("largest first:     ", overdrafts(10_000, largest))

small = [5, 12, 20, 33, 41, 60]


def every():
    return [overdrafts(90, p) for p in permutations(small)]


cases = every()
print(len(cases), "orders: from", min(cases), "to", max(cases))
print("smallest first:", overdrafts(90, small))
print("largest first:", overdrafts(90, small[::-1]))
```

```svg alt="Two rows with the debits 5, 12, 20, 33, 41 and 60 and a line at the balance of 90. From smallest to largest, four are covered and two are overdrafts. From largest to smallest, one is covered and five are overdrafts" legenda="The width of each block is the amount of the debit. Both rows have the same length. Only the blocks that end before the yellow line are covered."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">smallest first</text><rect x="12" y="40" width="8" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="23" y="40" width="23" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34.7" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><rect x="49" y="40" width="41" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="69.9" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><rect x="93" y="40" width="70" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="128.20000000000002" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">33</text><rect x="166" y="40" width="87" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="209.6" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">41</text><rect x="256" y="40" width="129" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="320.7" y="65" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><text x="12" y="124" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">largest first</text><rect x="12" y="138" width="129" height="40" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="76.5" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">60</text><rect x="144" y="138" width="87" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="187.6" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">41</text><rect x="234" y="138" width="70" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="269.0" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">33</text><rect x="307" y="138" width="41" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="327.3" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><rect x="351" y="138" width="23" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="362.5" y="163" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><rect x="377" y="138" width="8" height="40" rx="5" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><path d="M210 32V190" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="210.00000000000003" y="208" font-size="15" text-anchor="middle" fill="#facc15">balance 90</text><text x="388" y="26" font-size="15" text-anchor="end" fill="#a9b7c6">2 overdrafts</text><text x="388" y="124" font-size="15" text-anchor="end" fill="#a9b7c6">5 overdrafts</text><rect x="14" y="222" width="18" height="16" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="40" y="236" font-size="15" text-anchor="start" fill="#34d399">covered</text><rect x="170" y="222" width="18" height="16" rx="3" fill="#46222b" stroke="#fb8b8b" stroke-width="2"/><text x="196" y="236" font-size="15" text-anchor="start" fill="#fb8b8b">overdraft</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M12 60H376"/></circle></svg>
```

The first two numbers are not invented by the lesson. They are an American court's example: 100 dollars in the account, ten small purchases that add up to 99 and one of 100. In the day's order, one overdraft. From largest to smallest, ten [@gutierrez2012, p. 7]. The full story is in "Break it on purpose".

The lesson for a designer is uncomfortable. The expression `order by amount desc`, in an overnight routine, decided how much people paid. It did not look like a business decision. **Every ordering of entries in which the path creates a charge needs an owner, a written reason and a sentence that people understand.** The order in which the facts happened is usually the easier one to defend, and it requires keeping the time of the fact, and not only the time of processing.

## How often it is worth noting the total
Adding up the whole ledger at each query is slow. Saving the balance at each entry costs one more write. There is a middle way: note the total every $k$ lines and add the rest. What is the best $k$?

Let $C$ be the cost of saving a note, $a$ the cost of reading a line and $r$ the number of queries per entry. With a note every $k$ lines, a query reads, on average, close to $k/2$ lines after the last one. The cost per entry is

$$ f(k) = \frac{C}{k} + \frac{r \, a \, k}{2} $$

::: demonstracao The point of least cost
For two positive numbers, the sum is at least twice the square root of the product, with equality when they are equal. Here, $f(k) \ge 2\sqrt{C \, r \, a / 2}$, with equality when $C/k = r a k/2$. Solving, $k^* = \sqrt{2C/(r a)}$.
:::

Put in invented numbers: saving costs 50 times as much as reading a line, so $C = 50a$.

| Account | Queries per entry, $r$ | $k^*$ | What to do |
|---|---|---|---|
| Lara's card | 100 | 1 | Save the balance at each entry |
| A stall, queried every hour | 0.25 | 20 | Note every 20 lines |
| Internal rounding account | 0.01 | 100 | Note every 100 lines |

The case in the first row is that of almost every app: people look far more than they spend. The lesson's choice, keeping the balance ready, is not a hunch. It is the corner of the formula where $r$ is large.

The European instant payment system uses the same idea for something else. It takes snapshots of its state from time to time and, after a crash, loads the last one and reapplies only what came after it [@arcese2021, p. 16]. There, $r$ is the number of crashes, and what is saved is recovery time.

One rule goes with any note: it keeps **the position**, and it can be thrown away. If deleting all the notes changes some balance, they have stopped being a copy and become a source, without anyone deciding so.

## Two dates on each line, and three answers to the same question
Go back to the accountant's question: how much was there on 5 March? The ledger below is Bento's. On the 9th a late charge arrived, dated 4 March, for 200. It was a mistake: the right amount was 20. On the 12th the error was undone and entered again.

Each line keeps two dates. `belongs` is the day the fact belongs to. `learned` is the day the ledger learned it.

```svg alt="A plane with two dates. Across, the day the fact belongs to; up, the day the ledger learned it. The question about 5 March gives 420 if asked on 5 March, 220 on 10 March and 400 on 15 March" legenda="Each dot is an entry. To answer, add the dots to the left of 5 March and below the line you choose. Raising the line changes the answer about the same day."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><path d="M70 20V200H388" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><text x="114" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">2 Mar</text><text x="260" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">5 Mar</text><text x="64" y="159.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><text x="64" y="101.5" font-size="15" text-anchor="end" fill="#a9b7c6">10</text><text x="64" y="44.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M70 154H246" fill="none" stroke="#6aaeff" stroke-width="2.5"/><text x="262" y="159.0" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">balance 420</text><path d="M70 96H246" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="262" y="101.5" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">balance 220</text><path d="M70 39H246" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="262" y="44.0" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">balance 400</text><circle cx="114" cy="188" r="6" fill="#facc15"/><circle cx="246" cy="154" r="6" fill="#facc15"/><circle cx="202" cy="108" r="6" fill="#facc15"/><circle cx="202" cy="74" r="6" fill="#facc15"/><text x="190" y="124.0" font-size="15" text-anchor="end" fill="#facc15">-200</text><text x="190" y="78.5" font-size="15" text-anchor="end" fill="#facc15">+200, -20</text><text x="230" y="242" font-size="15" text-anchor="middle" fill="#e6edf3">day the fact belongs to</text><text x="8" y="14" font-size="15" text-anchor="start" fill="#e6edf3">day the ledger learned it</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M70 200V39"/></circle></svg>
```

```sql rodar
create table ledger (n int, belongs date,
                     learned date, amount int);
insert into ledger values
  (1, '2026-03-02', '2026-03-02', 500),
  (2, '2026-03-05', '2026-03-05', -80),
  (3, '2026-03-04', '2026-03-09', -200),
  (4, '2026-03-04', '2026-03-12', 200),
  (5, '2026-03-04', '2026-03-12', -20);
select known_by, sum(amount) as balance_on_5_march
from ledger, (values (date '2026-03-05'), (date '2026-03-10'),
                    (date '2026-03-15')) t(known_by)
where belongs <= '2026-03-05' and learned <= known_by
group by known_by order by known_by;
```

Three answers, and none is a lie. On 5 March, the ledger said 420. On 10 March, it said that on the 5th there had been 220. On 15 March, it said 400.

Who uses each one? Today's screen shows the last. Support needs the first to understand the complaint of the 5th. And whoever charged interest on the 10th based on 220 needs all three: the amount used, the right amount and the difference to give back. Without the `learned` column, the undue interest cannot even be found.

The technical name is a bitemporal record. Solange Alves de Souza proposed, in a doctoral thesis at USP, a model in which each object carries four time marks: the start and end of what was recorded, and the start and end of what held in the world [@souza1998, abstract]. In a ledger of entries, the lean version with two dates is usually enough, because nothing is deleted. [aula:sourcing] goes deeper into the two timelines.

The rule that makes this work is old: **you do not correct an entry; you enter the correction.** Lines 4 and 5 do that. The rubber removes the question along with the error.

## Three ages live in a balance
Line 12 of the code measured the delay in entries. It is the best measure for a program. To a person, "3 entries behind" says nothing. There are three ages, and each misleads in its own way.

| Age | How it is measured | When it misleads |
|---|---|---|
| In position | last in the ledger minus the copy's version | An account idle for a month: zero delay, and the copy may be switched off |
| In the time of the fact | now minus the time of the last entry | An idle account: it looks old, and it is up to date |
| In the time of checking | now minus the last time the copy **confirmed** that there was nothing new | This is the one that matters, and almost nobody keeps it |

The third age requires the copy to record "I looked, and there was nothing" as well. Without that, a broken copy and a quiet account are identical. [aula:replica] deals with the same silence.

So what should you show? Doug Terry imagined a baseball game and asked what each reader of the score needs. Whoever records the runs needs the latest value. The person on the radio, who reads the score every half hour, accepts an old value, as long as it **existed** and never goes backwards [@terry2013, p. 9]. He mentions banks in order to question a habit: it is assumed that bank data always need the strongest consistency, and what decides is also **who is reading** [@terry2013, p. 12]. The balance screen is the person on the radio. Authorisation is whoever records the runs.

For the market card, the translation is this:

- **age of checking under 10 seconds:** show the available amount, without fuss, with "a moment ago";
- **between 10 seconds and 2 minutes:** show the time in full, "at 14:02";
- **over 2 minutes:** show the amount in a faded tone, with the time and a note that the purchase will be checked when paying;
- **with no confirmation since installation:** do not show a number. "We could not check" is better than yesterday's amount looking like today's.

The limits are invented. The form is not: the screen changes its **sentence**, and not only its colour.

## The number's contract, in eight lines
All of this fits in the reply that the balance service returns. The excerpt is an example for reading.

```yaml
account: "lara-01"
version: 3                # up to which entry we added
balance: 42000            # in cents, always a whole number
held: 6000                # open holds of every kind
available: 36000          # balance minus held; never the limit
credit_limit: 0           # separate, with its own name
checked_at: "2026-12-29T17:02:11Z"
good_for: "showing"       # never for authorising
```

Four choices deserve a defence. The amount in cents avoids fractions that the computer does not store exactly. The credit limit stays out of the available amount, as in the Brazilian sharing standard. The time goes in the universal standard, and the screen converts it. And the last line is a warning to the next person who writes code: this number authorises nothing. A field that says what may **not** be done with it avoids the meeting in which somebody "takes advantage" of the balance service to approve purchases.

## A number that changes by itself also has to be heard
When the balance updates live, sighted people see the number change. Someone using a screen reader may know nothing of it, or be interrupted every second. The web accessibility guidelines deal with both sides. Status messages must be able to be announced by assistive technology without taking the person's focus. And information that updates by itself, next to other content, must be able to be paused, hidden or have its frequency controlled, unless it is essential [@wcag22, success criteria 4.1.3 and 2.2.2].

In practice, at Passe: announce once, with the whole sentence, "available: 360 reais; purchase of 60 pending". Do not announce each step of the animation. Never use colour alone to separate pending from completed. And write the sign: "minus 60" sounds different from "60" to someone listening.

There are also people who do not want the number to appear. The button that hides the balance is used on the bus, at the counter and at home. It protects from glances, and sometimes from demands and from violence. Remember the choice from one use to the next, do not show the amount in the notification and do not leave it in the thumbnail of the open app.

## When the delay really weighs
The answer "the screen is a few seconds behind" usually ends the conversation. You can do better: in how many queries does that delay change anything?

Suppose that a person's entries arrive at random, with an average of $\lambda$ an hour, and that the copy is $a$ hours behind. The chance of there having been at least one entry in that interval is $1 - e^{-\lambda a}$. With 4 entries an hour on a market Saturday and 9 seconds of delay, that gives 1%. With an hour of delay, 98%.

The model is optimistic at one point, and it is worth knowing which. People do not spend at random. **They look at the balance right after buying.** The query and the entry come together, and the delay falls exactly at the time when it shows most. To measure it, do not use the day's average: count, among the queries made within one minute of a purchase, how many showed a version from before it. That is the number that explains the calls to support.

The sum also shows where to invest. Bringing the delay down from 9 to 3 seconds improves little for someone who checks out of curiosity. Showing the purchase the person has only now made, on the device itself and with the word "pending", solves almost all the cases that hurt.

## Money with a set purpose asks for more than one number
The city council in this story loads 200 reais onto Lara's card that are good only for food. Added to her own 300, they make 500. The screen that shows 500 lies at the clothes stall.

The balance here is not a number. It is a list: free 300, food 200. Ellerman generalises double entry in exactly this way, replacing each number with an ordered list of them, and everything that held still holds, part by part [@ellerman2014, p. 1, 3]. The entry now says **from which part** it came.

A question arises that the single number was hiding: in a food purchase, which part should be used first? The money with a purpose, almost always, because it is the least flexible. Spending the free money first would leave Lara with 200 that do not pay for the bus. The order of use is another decision that looks like a programming detail and decides somebody's life. Write it down.

The available amount also changes its question: "available **for what**?" For food, 500. For the rest, 300. The opening screen shows both, by name. The theorem holds for each question, with the pending items of that part.

## Friday's balance can already be worked out
Lara has 360 available on Monday. On Wednesday, a fee of 200 goes out. On Thursday, a payment of 150 comes in. On Friday, the tent hire goes out, 280. Can you know today whether it will fall short?

Add in date order: $360 \to 160 \to 310 \to 30$. It does not. Now take out the incoming payment, which depends on somebody else: $360 \to 160 \to -120$. It falls short on Friday, and the cause is Thursday.

The two lines together say something that neither says alone: **the hire depends on a payment that is not yours yet.** It is the theorem of the available amount, now with a calendar. The pessimistic forecast counts only what goes out; the optimistic one counts everything. The distance between them is the size of the dependence.

A screen that shows this on Monday gives four days to act. The insufficient balance notice, on Friday, gives none. Keep both forecasts out of the large number: a forecast is not a balance, and dressing one in the other's clothes repeats the mistake of the limit.

## The lowest balance of the month can be joined up too
The sum has the property of carrying on from where it stopped. Other questions about the path do not, if you keep too little. "What was the lowest balance in March?" cannot be answered with each week's balance. With two numbers per stretch, it can.

::: teorema Two numbers that join up
For a stretch of entries, keep $s$, the sum, and $m$, the lowest value the partial sum reaches, counting the zero at the start. For two stretches in a row, the sum of the whole is $s_1 + s_2$, and the lowest value is $\min(m_1,\; s_1 + m_2)$.
:::

::: demonstracao
The sum is immediate. The partial sums of the whole are of two kinds. Those that end in the first stretch have minimum $m_1$. Those that end in the second are worth $s_1$ plus a partial sum of the second, and have minimum $s_1 + m_2$. The overall minimum is the smaller of the two.
:::

With this pair per day, the lowest balance of the month comes from 31 reads, and not thousands. The same recipe serves for the day the account went negative, or to know whether a scheduled payment fits at any point in the week. What does not join up this way is whatever depends on **late entries**: an amount dated 4 March changes the path of the whole of March. That is why daily summaries also keep the date on which they were worked out, and a late entry orders a rebuild from that day on.

## Interest by the day, and the correction that does not redo the month
An account earns, or is charged, a rate $t$ a day on the balance at the end of the day. In a month of $n$ days, the total is $t \sum_{d=1}^{n} S_d$. A late entry arrives, dated the 4th. Do the 28 days have to be redone?

::: teorema Each entry earns on its own
If the rate is the same for any balance, an entry of amount $v$ dated $d$ contributes $t \cdot v \cdot (n - d + 1)$ to the month's total.
:::

::: demonstracao
The entry goes into $S_d$ and all the following balances, up to $S_n$. That is $n - d + 1$ days, with $v$ in each. As the total is a sum of balances, and each balance is a sum of entries, the contributions separate.
:::

So correcting a late entry is one multiplication. Bento's wrong charge of 200, dated 4 March, touched 28 days. Replaced by 20, the difference is 180 times 28 times the rate.

The theorem's condition is the part people forget. If the rate changes when the balance is negative, or above some amount, the entries stop being independent, and then the path has to be redone. Almost every real product has that break. The theorem serves to know **when** the shortcut holds, and to distrust the system that always uses it.

## Dividing 100 by three without losing a cent
Three people split a purchase of 100 reais. The sum gives 33.33 each, and a cent is missing. In a ledger that adds up to zero, a cent cannot be missing: the transaction is refused.

The rule is to decide who keeps the remainder before making the entry. In cents, $10{,}000 = 3 \times 3{,}333 + 1$. Two pay 33.33 and one pays 33.34. The sum closes by construction, and the choice of who pays the cent is written down, stable and the same on every repeat. Rounding each part alone, and hoping the sum matches, is the origin of many a "one-cent difference" that nobody looks for any more. Look for it. A cent left over every day is a small fault; the same program, with another table, gets reais wrong.

## Six sentences a machine can test
The theorems and rules in this part become tests. Instead of examples chosen by hand, draw sequences of entries, holds and repeats at random, and check sentences that must always hold:

1. the sum of the lines of each transaction is zero;
2. `available` is never greater than `balance`;
3. after resolving all the holds, `available` equals `balance`;
4. deleting the notes and working them out again gives the same numbers;
5. applying the same entry twice gives the same as applying it once;
6. the version that a screen shows never goes down.

The third sentence finds the forgotten hold. The fourth finds the copy that became a source. The sixth deserves a story of its own, in the next part.

# quebre
## Authorised with money, charged without
The fault in the first pass was deciding from the copy. It has a relative in which the decision was right and the person paid all the same.

The American text on unexpected fees describes the case, known there by the initials APSN: authorise positive, settle negative. People look at the available amount, see that it covers the purchase and use the card. The bank authorises. Days later the purchase is charged. In the meantime other transactions went in, in an order the person does not know, and the account no longer covers it. The bank charges an overdraft fee on a purchase that it approved itself when there was enough [@cfpb2022, p. 66936-66938].

The agency's argument was that the person could not avoid the harm. They did everything right: they checked, compared and spent less than they saw. What brought them down was the distance between authorising and settling, which they do not control.

An important caveat. That text was guidance, and **it was withdrawn** on 12 May 2025, together with dozens of others from the same agency [@cfpb2025]. The withdrawal concerns the document's force in that country. The design fault it describes still exists wherever there are holds, settlement and fees.

By the theorem of the available amount, the case should not happen: the hold for the purchase had already been deducted. It happens through three cracks:

- the hold **expired** before the charge, and the money looked free again;
- the final charge was **larger** than the hold;
- the fee is worked out on **another** number, the ledger one, or in another order.

The first is the most common with cards, and has a cheap repair: when a hold expires, say so, and keep the information that a charge may still arrive. The third is one of governance. The number that decides the fee has to be the number the person saw.

## A bank that chose the most expensive order
In April 2001 the bank Wells Fargo changed its routine in California. Before, it processed the day's debits from smallest to largest. It started processing card purchases from largest to smallest. Between 2005 and 2007 it charged more than 1.4 billion dollars in overdraft fees [@gutierrez2012, p. 5, 7].

Two customers went to court. One paid 143 dollars in fees for going 49 over her balance. The other paid 506 for going 120 over [@gutierrez2012, p. 8]. The first judge concluded that the dominant, and indeed only, reason for the change was to increase the number of overdrafts. He ordered the practice to stop and 203 million to be given back [@gutierrez2012, p. 5-6].

The appeal court, in 2012, neither acquitted nor confirmed everything. It decided that federal law prevents a state from regulating the **order** of a national bank's entries. But it does not prevent the bank from answering for **misleading** customers about it, and it sent the case back for further analysis [@gutierrez2012, p. 6]. The litigation went on afterwards. Here we use the 2012 decision, which is the one we read.

The detail that matters to a programmer is in the facts. According to the first court, the bank reinforced the expectation that purchases went in in the order in which they were made, while it did the opposite [@gutierrez2012, p. 6]. The screen told one story, and the overnight routine ran another.

**The test that catches this.** Rebuild a day's screen with only what the person saw, and work out the fees. Compare them with the ones charged. If the difference is not zero, either the screen lies or the routine has to change.

## The credit limit dressed as a balance
"Available: R\$1,300." Lara has 300 reais and an overdraft limit of 1,000. The screen added the two. From real number 301 onwards, each purchase is an expensive loan, and nothing on the screen has changed its face.

Brazil discussed exactly this. In 2018 the banking federation announced self-regulation rules for overdrafts. Idec, a consumer protection institute, criticised the set as insufficient, and pointed to showing the balance separately from the limit on the statement as the most effective measure [@idec2018]. The account sharing standard went the same way: available without the overdraft [@ofcontas].

Why does it weigh so much? Eduardo Arakaki studied in his dissertation, at Fundação Getulio Vargas, what leads someone to **recurrent** use of an overdraft. Individual factors, such as income and schooling, and macroeconomic ones, such as food inflation and unemployment, move the risk, above all among people with lower income and schooling [@arakaki2025, abstract]. It is not a study about screens, and it does not prove that a screen causes anything. It says who is closer to the edge. For these people, a number that mixes their own money with borrowed money costs more.

The design rule is dry: **the limit never goes into the available amount, and never appears in the same colour, the same size or the same word.** And the moment of crossing the line deserves a question, "this purchase uses 40 reais of a loan, at such a cost; continue?", and not a notice afterwards.

## Two equal totals, two wrong accounts
The nightly check added up the copies of all the accounts and compared them with the sum of the ledger. They matched: 4,815,220 on both sides. The team went to bed. In the morning, Zica had 90 too much and Bento, 90 too little.

An entry was applied to the wrong account. The total does not change, because what left one went into the other. **The sum checks the system's money, and not each person's money.** The better the ledger closes, the more this error hides: double entry guarantees a zero sum, and an entry in the wrong account also adds up to zero.

The check that catches it is the first pass's: per account, at the same version. When there are millions of accounts, the temptation of a sample appears. Do the sum first. There are 200 thousand accounts and 5 are wrong. Drawing a thousand, the chance of finding at least one is

$$ 1 - \Big(1 - \frac{5}{200{,}000}\Big)^{1000} \approx 2.5\% $$

A sample is excellent for estimating a **rate** and almost useless for finding a rare case. To find it, go through them all, little by little: over ten nights, a tenth a night, starting with those that changed.

And, on finding a difference, resist the impulse to copy the right amount over it. First keep the two numbers, the version and the time. The wrong copy is the only witness to the fault. Then rebuild the copy from the ledger, and look for the other accounts that went along the same path in that minute.

## The balance that went backwards
Bento opens the app and sees 640. He changes tab, comes back, and sees 700. Nothing was returned. The app asked two copies, and the second was further behind than the first. He calls support thinking that he gained 60 reais, or that he lost 60, depending on the order.

Without a version, the device has no way of knowing which answer is newer. With one, the rule fits on a line: **ignore every reply with a version lower than the one already on the screen.** The worst that happens is that the number stands still for a few seconds, with the time beside it.

The rule has a limit. If the person changes devices, the second does not know what the first showed. The way out is for the service to receive, along with the request, the last version the person saw, kept in their session. [aula:lerescrita] develops this idea.

## The support worker and the customer look at different numbers
Lara calls: "my balance is wrong". The support worker opens her own system and reads 420. Lara sees 360. The two spend eight minutes arguing, each of them right.

The support screen was made by another team, longer ago, and shows the balance. The app's shows the available amount. Nobody decided that they would differ. Nobody noticed either, because each team tests its own.

The repair is cheap and is rarely in a plan: support needs a button that shows **exactly what the customer sees**, with the version and the time, beside the internal numbers. With it, the conversation starts with "I can see your 360 here; what is missing is 60 for the honey stall, held at 10:02". Without it, the best trained person in the world will defend the wrong number with confidence.

The same question applies to the cash machine, the PDF file and the voice assistant. Make a list of every place where the balance appears. Write, beside each one, which of the numbers it shows and how old it is. It is common to find three definitions in a single company.

## Two correct balances and a promise made over lunch
Two messages went out in the same minute, from two neighbouring rooms. The scene is composite and fictional, with invented numbers.

**Virgílio, sales, to 15 stalls:** "Confirmed! The R\$6,000 advance for each of you lands on Friday."

**Adalgisa, finance, to Virgílio:** "I saw the message. That's 90 thousand. We have 71."

Virgílio opens his screen: **R\$118 thousand**. He replies with a photo of it and the words "the system says otherwise". Adalgisa reads that as a challenge. He thought he was helping.

The association that runs the street market has one account. The sales screen shows the balance. The finance screen shows what is available for advances. Both say "Balance", in the same typeface.

| Part | R\$ thousand | Who sees it |
|---|---|---|
| Account balance | 118 | both |
| Held for purchases not yet charged | -32 | finance only |
| Council money that may pay only for cleaning | -15 | finance only |
| **Available to advance** | **71** | finance only |

The table takes ten minutes to build and ends the argument about **who is right**. The hard one remains: 15 stallholders are now counting on 6 thousand on Friday, and two of them have signed to buy stock for cash because of it.

### What each of them protects
Virgílio has spent the year persuading stalls not to move to the market in the next district. His word is what he has to offer. Adalgisa answers for it if a purchase already approved cannot be paid, and answers to the council if the cleaning money turns into advances. Neither of them hid anything. The 118 had been on his screen for two years, and the 71 on hers, and nobody had put the two together.

In the next room, someone suggests: "pay the 90; the holds rarely come in full". It is this lesson's theorem turned inside out. There would be 19 thousand missing, taken from promises already made to other people. It may work. If it does, the association learns that it can.

### Why 118 looked like the right answer
Maurice Schweitzer and Christopher Hsee ran four experiments on how people communicate uncertain information that only they hold, when something is at stake for them. The vaguer the information, the further the reported value stretched towards the convenient side, even with the gain and the cost of exaggerating held constant. And there was a brake: people went as far as they could **justify to themselves** [@schweitzer2002]. We read the abstract.

The bridge to this scene is the lesson's. The experiments had no balances and no market. But two numbers with one name are slack ready for use: each area keeps the one that suits it, with a clear conscience. The finding also brings good news. If exaggeration depends on slack, giving each number its own name does more than asking for honesty from people who already think themselves honest.

### Friday, with a price for each
Adalgisa could refuse the lot and send Virgílio to explain himself. She would win the argument, and the stalls would lose their Friday. The two build another way out: **4 thousand per stall on Friday**, 60 in all, and the rest on the Wednesday after, **if** the holds are settled and the balance allows. That leaves 11 thousand of slack. The first draft said "the rest on Wednesday". Adalgisa crossed it out: it would be the same promise again, with another date.

The prices are real. Virgílio goes back on his word in writing, with 15 people reading. Adalgisa accepts the thinnest slack of the year. And the two stalls that have already bought need a phone call before the general message. One of them loses the deposit it paid.

::: exercicio The message that undoes the other one
Write Virgílio's message to the 15 stalls, in up to six sentences. It goes out today, Wednesday.
:::
::: solucao
One version: "On Monday I confirmed R\$6,000 for each stall on Friday, and I was wrong: I looked at the account balance without taking off what was already committed. On Friday, R\$4,000 will land for each of you. The other 2,000 depends on purchases still to be charged, and I'll tell you by next Tuesday whether it comes on the Wednesday. Please don't count on it until then. If you've already committed to something because of my message, ring me today, because I want to look at each case. The mistake was mine, and not finance's."

**Marking, from 0 to 5.** It gives the right amount and the day in the first two sentences (1). It separates the guaranteed from the possible, with a date for knowing (2). It owns the mistake without blaming the screen or Adalgisa (1). It looks for those who have already acted on the promise (1). Take a mark off for "for operational reasons".
:::

**One step up.** A principal does not merge the screens into one number. She names both, "in the account" and "free to advance", and puts on each the question it answers. A director goes back to Monday's meeting. She was the one who asked "how much cash do we have?", heard 118 and said "great, tell them, then". Nobody deceived her. **She asked a question with two answers and rewarded the faster one.** The following week she starts asking: "how much can we promise today, and what have we already promised?".

## The hold that nobody buried
Ask for the list of holds open for more than thirty days. In a new system, it comes back empty. In a three-year-old system, it brings surprises: a stall that closed, a test made in production, a charge that failed halfway.

Each of these lines is somebody's money, standing still. The amount of each is small, and so no complaint gets far. Added together, they become a number that accounting asks about and nobody explains.

The repair has three parts. Every hold is born with a time limit, chosen by the type of purchase. A daily routine expires those that have gone past it, with a record for each. And somebody receives the weekly count by stall, because ten expired holds from the same place are a faulty terminal, and not ten coincidences.

## Showing more is not caring better
The most common defence of the live balance is moral: information helps people to organise themselves. What is known is more interesting.

Stango and Zinman made use of an accident. People on a research panel, with their accounts followed, were answering questionnaires. Some of these carried questions about overdraft fees. Answering one of them reduced the chance of paying that fee in the month by 3.7 points, from a base of 30%. The effect built up with new questionnaires and lasted up to two years. It was strong among people with less schooling and less financial knowledge, and did not show clearly among the others [@stango2011, p. 4]. The questions brought almost no new information. They **reminded**.

And people did not start to keep more money. They made fewer debit purchases and cancelled automatic charges, the ones that are hardest to foresee [@stango2011, p. 5]. We used the preliminary version, from 2011, deposited by the authors at an American regional reserve bank.

Daniel Ben-David, Ido Mintz and Orly Sade went further, with a randomised experiment in a personal finance app in the United States and Canada. Warning people when it was needed reduced overdraft use. Simpler messages worked better. And those who responded most were people with middle and high incomes and with fair or good credit. For people in a difficult situation, they say, it may be harder to act after the warning [@bendavid2026, abstract].

Put the two together, with caution, because they measure different things in different places. A reminder at the right time may help more than a number that is always visible. And a warning does not create money. Saying "your balance is low" three times a day to someone who already knows it is passing on anxiety.

A team that wants to help measures what happened after the warning, by income band, and accepts switching off what does not help. And it offers something that can be done: postponing a charge, changing a date, cancelling a subscription in two taps.

## Who the screen did not imagine
**Those who are not the only person using the account.** In a dissertation at USP on financial inclusion, an interviewee who works in social assistance describes grandmothers who do not go to the bank or use the app. A child or grandchild looks after the account and the card, and sometimes borrows from it [@miura2025, p. 113]. The design assumes one person and one device. For that grandmother, the real-time balance is seen by someone else. A paper statement, a voice message or a second trusted contact, chosen by her, serve better than a chart.

**Those without a network.** The stall is at the end of the street, and the signal drops. The screen keeps the last number. If it does not say the time, the person decides with yesterday's amount.

**Those who are afraid of being seen with their balance.** The large number on the app's opening screen is the choice of someone who never had to hide it.

**Those who are paid in cash and load it a little at a time.** Several small top-ups a day make the statement a long list. Grouping helps reading, and hides the entry she is looking for. Offer both, and remember the choice.

## When a real-time screen is the wrong answer
**If almost nobody looks.** A building's shared account with ten queries a month is fine with the previous day's balance, labelled "yesterday's position".

**If the ledger answers in time.** The copy only adds work. It is the first question, and the most often skipped.

**If the team cannot run the reconciliation.** A copy without reconciliation is worse than none: it has the speed of a serious system and the reliability of a rumour.

**If the number will decide something that cannot be undone.** Cutting off a benefit, closing an account, refusing a cash withdrawal. In those cases, ask the ledger, and record the version used.

A public case shows how far this goes. In the British Post Office's system, the difference between the till and the number on the screen became a debt for whoever worked at the counter. [aula:conflitonumero] tells that story. The lesson we bring here is one line long: **anyone charged on the strength of a number must be able to open the lines that make it up.**

# agora
## An hour with the balance screen open
Bring together the people who write the code, who answer customers and who design the screen. Open a test account and answer, in order. Note down what nobody knows.

1. **What question does this number answer?** Ask each person to write the answer alone. If the sentences differ, the screen confuses people too.
2. **Up to which entry does it go?** If the service does not return a version, stop here: it is the first task.
3. **What is left out of it?** Holds, limit, automatic investment. Does each have its own line on the screen?
4. **Who uses this number to decide?** Search the code for whoever calls the balance service. Every call that approves, refuses or charges is a fault waiting for its day.
5. **What happens to a hold that nobody resolves?** Show the oldest one still open.
6. **When was the last reconciliation per account, and how many were different?**
7. **Switch off the device's network.** Does the screen say the time of the number?

The fourth question usually yields more than all the others together.

## The screen's sentences, ready to adapt
| Situation | Avoid | Prefer |
|---|---|---|
| Purchase on hold | "Transaction processing" | "R\$60 held for the honey stall. If it is not charged by Friday, it comes back to you" |
| Expired hold | (nothing) | "The honey stall's R\$60 came back. The stall may still charge; if so, we will tell you" |
| Correction | "Adjustment" | "We corrected the 9:10 sale: it was R\$80, and not R\$90" |
| Old data | "Balance" | "Available at 14:02. We will check again when you pay" |
| Hold for review | "Blocked balance" | "R\$100 held until 12 March, because of the review of Rui's payment. See what you can send us" |
| Use of the limit | "Available: R\$1,300" | "Your money: R\$300. Limit, which is a loan: R\$1,000" |

They all say how much, why and until when. Test them with people who do not work at the company, and ask them to explain in their own words what they can spend.

## The decision record, filled in
**Title.** Two numbers with different jobs: one decides, the other shows.

**Context.** 80 thousand accounts, a hundred balance queries for each purchase, a peak at the Saturday market. In June, a promotion authorised purchases from the copy and left 212 accounts negative (an invented case).

**Decision.** (1) `available` lives in the account's row, next to the ledger, and changes in the same transaction as the entry or the hold. (2) The app reads a copy that carries a version and a time of checking. (3) The copy's service does not accept calls from whoever authorises; access is denied, and not only discouraged. (4) The credit limit has its own field and is never added in. (5) The day's debits go in in the order in which the purchases were made.

**Alternatives turned down.** Reading everything from the ledger: it cannot take the Saturday. Authorising from the copy below some amount: it concentrates the error on those who have little. Processing from largest to smallest, "because the rent matters more": it is the order that produces the most overdrafts, and the justification does not survive the list of fees.

**Consequences.** The screen may be a few seconds behind, and says so. The team keeps up a reconciliation every night.

**Review when.** There are fewer than five queries per purchase; the reconciliation finds more than ten different accounts in a month; or the ledger answers queries in under 20 milliseconds at peak.

Item 3 is what turns the decision into architecture. A rule that depends on memory lasts until the next promotion.

## Exercises
::: exercicio Three numbers
An account has a balance of 900. Pending: outgoing 200, outgoing 350, incoming 400. (a) What is the available amount? (b) What is the highest balance that can still happen? (c) The person tries to spend 400. Accept or refuse? Show the outcome that justifies it.
:::

::: solucao
(a) $900 - 200 - 350 = 350$. (b) The highest amount appears if only the incoming one is confirmed: $900 + 400 = 1{,}300$. (c) Refuse. If the two outgoing ones are confirmed before the incoming one, the balance goes to 350, and spending 400 would leave the account at $-50$. Accepting would be lending 50 for an unknown time.
:::

::: exercicio The order that nobody chose
A balance of 90 receives debits of 5, 12, 20, 33, 41 and 60. (a) How many are covered in the best order, and how many in the worst? (b) The program sorts by entry identifier, which is random. Is the rule neutral?
:::

::: solucao
(a) From smallest to largest: $5 + 12 + 20 + 33 = 70$ and, with 41, it goes over. That is 4 covered and 2 overdrafts. From largest to smallest: 60 fits, and with 41 it goes over. That is 1 covered and 5 overdrafts. The lesson's program confirms it, testing the 720 orders. (b) It is neutral on average and unfair in each case: two people with the same day pay different fees, and neither can explain why. Neutral is not the same as defensible.
:::

::: exercicio The interval between notes
A system saves a balance every 50 lines. Measurements: saving a note costs 2 milliseconds, reading a line costs 0.01 milliseconds, and there are 4 queries per entry. (a) Is the interval good? (b) How much is saved with the best one?
:::

::: solucao
(a) $k^* = \sqrt{2 \cdot 2 / (4 \cdot 0.01)} = \sqrt{100} = 10$. At 50, it is five times too large. (b) The cost is $f(50) = 2/50 + 4 \cdot 0.01 \cdot 50/2 = 0.04 + 1 = 1.04$ milliseconds per entry. With 10: $0.2 + 0.2 = 0.4$. Less than half. Notice that erring upwards becomes expensive slowly: the curve is flat near the minimum, and $k = 8$ or $k = 13$ give almost the same.
:::

::: exercicio Redoing the interest
On 10 March, a routine charged interest to anyone who had less than 250 on 5 March. Bento was charged. Using the lesson's table, write the query that finds all the accounts charged by mistake, and say what is missing from the ledger to answer it.
:::

::: solucao
```sql
select account,
       sum(amount) filter (where learned <= '2026-03-10') as used,
       sum(amount) as correct
from ledger
where belongs <= '2026-03-05'
group by account
having sum(amount) filter (where learned <= '2026-03-10') < 250
   and sum(amount) >= 250;
```
The excerpt is for reading. For Bento, `used` is 220 and `correct` is 400. The `account` column is missing, which the lesson's example left out because it has only one person. And there is a question the query does not ask: did other decisions use the wrong amount in the same period? A refused purchase leaves no entry, and shows up only if the decision kept the version.
:::

::: exercicio Prove it or give a counterexample
"If each account matches at its own version, the sum of the copies equals the sum of the ledger."
:::

::: solucao
False. Zica transfers 50 to Bento. Zica's copy has already applied the outgoing side, and Bento's has not yet applied the incoming one. Each matches at the version it declares. The sum of the copies is 50 below the sum of the ledger. The money has not vanished: it is between the two versions. To compare totals you need a common cut, a **global** position in the ledger up to which all the accounts were read. The version per account serves the person; the global position serves accounting.
:::

## A qualifying case: "only one more second"
Passe da Feira has 80 thousand accounts. A supermarket chain wants to accept the card, on one condition: authorise within 300 milliseconds in 99% of cases. Today it is 420. The partnerships manager proposes authorising from the copy "only when the amount is small". The data are invented.

| Fact | Value |
|---|---|
| 1. Authorisation today, 99% | 420 ms, of which 260 ms are waiting for the row of the **supermarket's** account, which receives the credit |
| 2. The copy's delay, half and 99% | 0.4 s and 9 s |
| 3. Purchases up to 30 reais | 71% of purchases, 18% of the value |
| 4. Accounts with less than 30 reais available on an ordinary day | 22 thousand |
| 5. Interval between two purchases by the same person under 9 s | 0.6% of purchases |
| 6. Revenue from the partnership per month | R\$95 thousand |
| 7. Open complaints of a "wrong balance" | 340 a month, of which 290 are expired holds without notice |

**Write the recommendation.** Up to two pages, with what to do this week, this quarter and what to turn down.

::: solucao One defensible answer, and another
**The diagnosis changes the question.** Of the 420 milliseconds, 260 are waiting for the supermarket's account, which is receiving. Credits need no condition. The supermarket's credit can be saved in the ledger without competing for its balance row, and added in one-second batches. About 160 milliseconds would be left, and the target would fit **without** authorising from the copy. It is an estimate: percentiles do not subtract, as [aula:metricapix] shows, and the gain has to be measured at one supermarket before signing.

**Why turn down the proposal.** Fact 4 says that 22 thousand accounts, more than one in four, have less than 30 reais. It is the part of the customer base in which a small purchase most readily goes over the balance. The rule "only small amounts" concentrates the error on those who have less. Fact 5 shows that the case is not theoretical: 0.6% of purchases happen inside the copy's bad delay.

**This week.** Give notice of expired holds. They are 290 of the 340 complaints, 85%, and do not depend on the partnership.

**This quarter.** Separate credit from debit in the supermarket's account, measure again and only then sign the target. Put in the contract the measurement of **our** stretch, and not that of the supermarket's network.

**Another defensible answer.** Authorise from the copy with a ceiling per person and the bank taking the loss, with no fee and no negative balance for the customer. That is credit, and so it goes through the credit department, with a total limit and a monthly review. It becomes more attractive if mending the supermarket's account takes six months.

**Marking criteria.** Seeing that the wait is on the receiving side (3 points); using the asymmetry between credit and debit (2); saying on whom the error falls, with fact 4 (2); separating the complaints from the partnership (2); deadline, measure and a condition for going back (1). A point is lost by approving the proposal quoting only fact 6.
:::

## A research project that fits in one term
**Question.** Do people understand the difference between balance, available amount and limit on the screens they use? Which way of showing it reduces the error?

**Method.** An experiment with 300 participants, recruited outside the internet too: markets, service centres and residents' associations. Each person sees one of three fictional screens: a single number; balance and available; balance, available and the sentence with a reason and a time limit. The task is to say whether a purchase can be made and how much is left. The screen is drawn at random.

**Data.** Proportion of right answers and time, by screen. With 100 per group, a difference between 60% and 80% of right answers is detected with a good margin; one between 60% and 68% is not. Write that down before collecting.

**Threats to validity.** A fictional screen does not have the hurry of the queue. Attention in an experiment is greater than in life. And those who agree to take part may have more schooling. Report the result by schooling band, even if the groups become small, and say that they did.

**What would change this lesson.** If the single-number screen gets as many right answers as the others, the sentences we recommend would be decoration.

# lembrar
## What is firm, and with what support
| Statement | Support |
|---|---|
| The available amount is the lowest balance that can still happen | Proof in this lesson, if the charge does not exceed the hold |
| From largest to smallest is the order that produces the most overdrafts | Proof in this lesson, with debits only |
| That same order was used to multiply fees | A 2012 court decision, with the facts from the first trial |
| Showing the limit as one's own money confuses people | A consumer institute's position and the Brazilian standard's definition; we found no experiment in this search |
| Reminders reduce overdraft fees | One study with real accounts and one randomised experiment, outside Brazil |
| The effect is the same for everyone | There is **no** support; both studies found differences, in directions that cannot be compared directly |

The last line deserves a second reading. In the first study, reminding helped most those with less schooling. In the second, people with middle and high incomes responded most. Similar countries, different measures, different samples. Whoever quotes only one of them is choosing the conclusion.

## The debate: keep the balance or work it out?
One position says that a stored balance is one more copy, and every copy may diverge. Always work it out from the entries, with disposable notes. It is the view that McCarthy's model inspires: keep events, derive the rest.

The other says that, in an account, the balance is the **rule**, and not a summary. If it is not in a row that can be locked, there is no way to refuse the second purchase. Databases made for entries follow this line, and keep posted and pending amounts in the account itself [@tigerbeetle].

Both fit in the same system, in different places. The balance that **decides** lives next to the ledger, changes in the same transaction and is locked. The balance that **shows** is derived, has a version and can be deleted. The confusion starts when one does the other's work.

## Open problems
**How old can a balance be before it harms someone?** This lesson's limits, 10 seconds and 2 minutes, were invented. *How to investigate:* cross the age of the number on the screen with purchases refused soon afterwards. *Threat:* people who are refused also look more.

**How do you show uncertainty without frightening people?** "Between 270 and 420" is honest and difficult. *How to investigate:* the experiment in the "Your turn" part, with a fourth screen. *Threat:* the result depends on familiarity with ranges.

**Can an artificial intelligence answer "can I spend?"** The experiment by Ben-David and colleagues studied automatic warnings, and concluded that they help and are not enough in every case [@bendavid2026, abstract]. Generated answers, which may get the number wrong in a confident voice, still have to be studied. *How to investigate:* measure how many answers quote the right available amount, with the time. *Threat:* the model changes between one test and the next.

**How do you check an account without reading what the person bought?** Reconciliation needs the amounts, and not the descriptions. *How to investigate:* routines that receive only the amount, the account replaced by a code and the position. *Threat:* the pattern of amounts also identifies people.

## What would make this lesson change its mind
If reading the ledger becomes as fast and cheap as reading the copy, the copy no longer pays for itself. The test is the first row of the table of intervals.

If the house rule allows a negative balance at no cost, the available amount loses part of its function. It is still useful as information, and stops being a barrier.

And if people understand a single number better than three with sentences, the right thing is to show one, the available amount, and leave the others a tap away.

## Five questions for Monday
1. Who, in our code, approves or charges using the number made for showing?
2. In what order do we process the day's debits, who chose it and where is it written?
3. What is the oldest open hold, and who owns it?
4. If I delete all the copies today, do they come back the same?
5. Can a person charged on the strength of a number see the lines that make it up?
