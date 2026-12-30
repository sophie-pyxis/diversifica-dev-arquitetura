# ideia
## A "status" is a claim about someone else's house
When the Vizinhança app writes "sent, waiting for confirmation", it speaks of something it did not see. The money is at the person's bank. Settlement happens in a system run by the Banco Central do Brasil, the country's central bank. Vizinhança stands outside and repeats what it was told, at the moment it was told.

::: definicao Status of a request, in this lesson
A complete status has five parts:

1. **State**: where the request is, in the vocabulary of whoever carries it out.
2. **Source**: who said so.
3. **Moment**: when the source said it. It is a different time from the one at which the screen was drawn.
4. **Next step**: what the person can do, including nothing.
5. **Deadline**: how long this state may last, and what happens afterwards.
:::

The first pass took good care of the first and the fourth. The third appeared in the last question. This long part fills in the rest. The deadline deserves special attention: someone waiting without one does not know whether they are waiting or have been forgotten.

## Three requests that look alike, with clocks of different sizes
In Open Finance, Brazil's scheme for sharing financial data and services between institutions, "request" covers at least three things. All of them begin with a tap on "authorise", and all show a screen with stages. The likeness ends there.

| | Payment | Sharing data | Moving a loan to another bank |
|---|---|---|---|
| What the person wants | To pay now | To let one bank read another's data | To swap an expensive debt for a cheap one |
| Time for her to authorise | 5 minutes | 60 minutes | Uses the data authorisation already given |
| How long the process takes | Seconds, or up to 60 minutes with a review | Minutes to create; then it lasts for the period chosen | Working days |
| Good ending | `ACSC` | Authorised | `PORTABILITY_COMPLETED` |
| Source of the deadline | [@pagamentos] | [@consentimentos] | [@cmn5057, art. 8; @portabilidade] |

I read these documents on 29 December 2026. The middle column holds a trap: anyone who reuses the 60-minute count for data on the payment screen will show a deadline twelve times longer than the true one.

The column on the right is the newest. The portability service entered the scope manual in force since 3 November 2026, and starts with personal loans that are not deducted from wages [@in759, section 8]. The case of loans that **are** deducted from wages is in [aula:consignado].

```svg alt="Three rows: payment with 5 minutes to authorise, 40 seconds to send and 30 or 60 minutes of review; sharing data with 60 minutes to authorise; moving a loan with 3 working days for the bank's offer, payment on the same day and 2 working days to confirm" legenda="Each row is a kind of request, read from left to right. In white, the deadline for each stage. The payment review happens only on suspicion of fraud."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Payment</text><rect x="12" y="38" width="120" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="72" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">authorise</text><text x="72" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">5 min</text><rect x="140" y="38" width="120" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">send</text><text x="200" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">40 s</text><rect x="268" y="38" width="120" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="328" y="61" font-size="15" text-anchor="middle" fill="#a9b7c6">review</text><text x="328" y="83" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">30 or 60 min</text><text x="14" y="132" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Sharing data</text><rect x="12" y="142" width="184" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="104" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">authorise</text><text x="104" y="187" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">60 min</text><rect x="204" y="142" width="184" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="296" y="165" font-size="15" text-anchor="middle" fill="#a9b7c6">valid for</text><text x="296" y="187" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">what she chooses</text><text x="14" y="236" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Moving a loan</text><rect x="12" y="246" width="120" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="72" y="269" font-size="15" text-anchor="middle" fill="#a9b7c6">bank's offer</text><text x="72" y="291" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">3 working days</text><rect x="140" y="246" width="120" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="269" font-size="15" text-anchor="middle" fill="#a9b7c6">pay off</text><text x="200" y="291" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">same day</text><rect x="268" y="246" width="120" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="328" y="269" font-size="15" text-anchor="middle" fill="#a9b7c6">confirm</text><text x="328" y="291" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2 working days</text></svg>
```

## What the Central Bank says users must be told
Much of what the first pass presented as good practice is an **obligation**. The Customer Experience Manual for Open Finance, version 9.0, was issued in July 2026 and must be followed by every participating institution [@in760, art. 1]. I turned what it says about status into screen requirements:

| The manual asks for | What it becomes as a requirement |
|---|---|
| Feedback on the person's actions along the journey; in an error, saying clearly what it was and how to proceed (3.4) | No state without a sentence. No failure that says "an error occurred". |
| Simple language, without technical terms (3.4) | `ACPD` never appears on screen. |
| When sending the person to the bank, making clear that it is **not over yet** (4.1.2, IV) | "You still need to confirm at your bank", and not "done". |
| Stating the **maximum time** to confirm the transaction (4.1.2, IV) | Counting down the 5 minutes is mandatory. |
| Showing the receipt when the payment takes effect (4.1.2, VIII) | A receipt only at `ACSC`. |
| In portability, giving the limit **date and time** of the counter-offer and saying what happens if the person does not respond (4.1.6, IV) | "By Friday, 18:00. With no answer, the move goes ahead." |
| Offering a place where current and pending requests can be seen (4.1.8) | A list, and not only the screen of the moment. |

Pix, the instant payment system, adds another layer. Its user experience requirements, version 7.3, have a chapter for those who initiate payments. If the bank needs extra time because it suspects fraud, **the app that initiated the payment** must also tell the person and offer to cancel. For that to be possible, the bank has to tell the app [@requisitosux, p. 116].

Read that last rule as an architect. It says that responsibility for the screen does not end where your system ends.

## Which version is in force today, and how to check tomorrow
Manuals age. The table records what I found in the Central Bank's rules system and in the public repositories on 29 December 2026.

| Document | Version in force | Rule |
|---|---|---|
| API Manual | 7.0, since 1 July 2025 | IN BCB 615/2025 |
| Customer Experience Manual | 9.0, of 9 July 2026 (parts apply since 1 October 2026) | IN BCB 760/2026 |
| Data and Services Scope Manual | 8.0, since 3 November 2026 | IN BCB 759/2026 |
| Monitoring Manual | 3.0, of 29 January 2026 | IN BCB 706/2026 |
| Pix user experience requirements | 7.3; 7.4 applies from 1 March 2027 and 8.0 from 1 July 2027 | Pix rulebook |
| Payments API | 4.0.0 | Open Finance repository |

The API Manual is the oldest on the list. I looked for a later version and there is none. Number 615 appears with no revocation, and no instruction published after it and linked to Open Finance's two parent rules issues another. On 30 December I also opened, one by one, numbers 771 to 803, the last one the system showed.

The public repository has a lag worth knowing about. On 30 December 2026, its latest change was dated 19 December 2025. The Central Bank required version 1.1.0 of the portability API in production from 3 November 2026 [@in770, art. 1 and 2]. In the repository, the newest I found is 1.0.0. The states I cite further on come from it. **When the repository and the rule disagree, the rule wins.** The same care applies to the Payments API: 4.0.0 is the newest **in the repository**. Ask for the current version through the developer portal.

Checking takes three steps. Open the rule by its number in the Central Bank's search. See whether it has been revoked and by which one. Look for the start date in the last article, because it is often different from the date of the rule.

## The progress bar was born with an experiment that partly failed
Showing how far a long job has got is a habit with a date. In 1985, Brad Myers presented the percent-done indicator as an interface technique and ran an experiment with it. People preferred to have the indicator. The second part of the study tried to confirm that they prefer constant response times and that the indicator reverses that preference. **The results were not significant**, and he said so in the abstract [@myers1985].

The story is a warning. The confirmed part became standard in every system. The part that failed is hardly ever cited. Forty years later, there is still little evidence on **what** a waiting screen should say, and a good deal of certainty that it should say something.

A request in Open Finance breaks one premise of that bar. A percentage assumes you know how much work is left. Here, what is left is with another company. A bar that reaches 90% and stops is a bar that made up the 90. That is why this lesson's design uses **named stages** and a **time limit**, and never a percentage.

## The codes came from abroad, and each country chose its own
`RCVD`, `ACCP` and `ACSC` are codes from ISO 20022, an international standard for financial messages. That helps systems in different countries to talk. It does not guarantee that the states are the same.

The British Open Banking standard uses the same family and another selection. Between "checked" and "settled" it has `ACSP`, settlement in process, where Brazil uses `ACPD`. And it has a state Brazil does not use: `ACCC`, to say that the money reached the account of **the person being paid** [@ukstatus]. The Brazilian one stops at `ACSC`, whose name speaks of the payer's account and whose description is "carried out by the account holder institution or by the settlement system" [@pagamentos].

The difference matters in the shop. With `ACSC`, you can tell the buyer "paid". To tell the seller "the money is in your account", the right source is the seller's bank. Those are two claims, with two sources. Who receives the Pix and what they can conclude is in [aula:pixreal].

## What stays with the neighbouring lessons
Why an answer that did not come leaves doubt, and how to repeat without paying twice, is in [aula:falhaparcial] and [aula:idem]. How to sign and resend a notice is in [aula:webhook]. When to call and when to notify is in [aula:sincassinc]. Putting answers from several banks on one screen is in [aula:comporapi]. What happens inside the bank when it suspects fraud is in [aula:fraudelinha]. Here there is a single subject: what to tell the person, with what certainty and until when.

# imagine
## What the coat teaches, and where it misleads
**Where it is right.** "The seamstress has it, the zip is missing, come back on Thursday" has all five parts of the definition. State: received, one piece missing. Source: the seamstress. Moment: now, at the counter. Next step: come back. Deadline: Thursday. An experienced assistant does this without thinking. A program does it only if someone wrote it.

**Where it misleads.** At the repair shop, the assistant can go to the back and look at the coat. The app cannot. It asks the other house, and the other house may be slow, answer with a new code or be closed. The app's honest sentence would have one more part: "that is what I was told at 14:02".

**What it hides.** Three things:

- **The coat does not move on its own.** Money does. Between the question and the answer, the state may have changed.
- **Nobody leaves two coats by mistake.** Someone who does not know whether they paid pays again, and now there are two payments.
- **"Come back on Thursday" creates an obligation.** If there is no coat on Thursday, the shop has lost more than if it had said nothing. The deadline on the screen is a promise, and it needs an owner.

# preveja
## "I have waited this long, it must be nearly there"
Make this prediction before reading the table. One person has paid and has been waiting for 5 seconds. Another has been waiting for 30. Which of the two has less time to go?

Instinct points to the second, who has already spent 30 seconds of the wait. The program uses a thousand invented payments: 970 end between 2 and 6 seconds, 20 take from 10 to 40, and 10 go into review and take from 5 to 30 minutes.

```python rodar
from bisect import bisect_right
from statistics import median


def a_thousand_payments():
    quick = [2 + 4 * i / 969 for i in range(970)]
    slow = [10 + 30 * i / 19 for i in range(20)]
    review = [300 + 1500 * i / 9 for i in range(10)]
    return sorted(quick + slow + review)


def still_open(t):
    return [x - t for x in times[bisect_right(times, t) :]]


def say(s):
    return f"{s:.0f} s" if s < 90 else f"{s / 60:.0f} min"


times = a_thousand_payments()
print("waited so far  still open  half end within")
for t in (0, 5, 7, 15, 30, 41):
    left = still_open(t)
    print(f"{t:>11} s {len(left):>11} {say(median(left)):>16}")
```

For someone at 5 seconds, half end within 1 more second. For someone at 30, half end within **7 more minutes**. The longer the person has waited, the longer there is to go.

```svg alt="Bars of the time left for half of those still waiting: 4 s at the start, 1 s at 5 s, 26 s at 7 s, 21 s at 15 s, 7 minutes at 30 s and 17 minutes at 41 s" legenda="Read from top to bottom. The wait that remains shrinks until 5 seconds and then shoots up."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">waited</text><text x="100" y="24" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">half still take longer than</text><text x="84" y="56" font-size="15" text-anchor="end" fill="#a9b7c6">0 s</text><rect x="100" y="38" width="55" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="162.94" y="57" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">4 s</text><text x="84" y="92" font-size="15" text-anchor="end" fill="#a9b7c6">5 s</text><rect x="100" y="74" width="14" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="122" y="93" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">1 s</text><text x="84" y="128" font-size="15" text-anchor="end" fill="#a9b7c6">7 s</text><rect x="100" y="110" width="110" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="218.218" y="129" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">26 s</text><text x="84" y="164" font-size="15" text-anchor="end" fill="#a9b7c6">15 s</text><rect x="100" y="146" width="104" height="26" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="211.911" y="165" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">21 s</text><text x="84" y="200" font-size="15" text-anchor="end" fill="#a9b7c6">30 s</text><rect x="100" y="182" width="192" height="26" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="300.381" y="201" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">7 min</text><text x="84" y="236" font-size="15" text-anchor="end" fill="#a9b7c6">41 s</text><rect x="100" y="218" width="219" height="26" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="326.585" y="237" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">17 min</text><text x="14" y="272" font-size="15" text-anchor="start" fill="#a9b7c6">bar length is on a scale of tens</text></svg>
```

There is no mystery. Someone still waiting at 30 seconds no longer belongs to the quick group. The time spent is a **clue** that the case is one of the slow ones.

::: teorema A long wait gives away the slow case
Suppose a share $q$ of requests is slow and the rest quick. Let $S_L(t)$ and $S_R(t)$ be the chances that a slow and a quick request are still open at time $t$. If the ratio $S_R(t)/S_L(t)$ decreases with $t$, the chance that the request is slow, given that it is still open, only increases.
:::

::: demonstracao
By Bayes' rule,
$$ \Pr[\text{slow} \mid \text{open at } t] = \frac{q\,S_L(t)}{q\,S_L(t) + (1-q)\,S_R(t)} = \frac{1}{1 + \frac{1-q}{q}\cdot\frac{S_R(t)}{S_L(t)}} . $$
When the ratio $S_R/S_L$ decreases, the denominator decreases, and the fraction increases.
:::

The consequence for the screen is direct. **The same sentence does not suit 3 seconds and 30.** "Almost there" is probably true at the start and probably false later. The screen has to change the subject at chosen moments: here, near 7 seconds and again near 40.

The moments come from **your** measured times. There are official markers too. In Pix, the Central Bank expects payers to receive the result within 6 seconds in half of cases and within 10 in 99% of them [@bcbtempos, p. 11]. Past 10, the person is in a rare case, and deserves to know.

## "Rejected is bad"
The second guess is to translate by appearance. The first pass showed the "accepted" that accepted nothing. Its neighbour is the "rejected" that rejects nobody.

In loan portability, `REJECTED` means that the request to move ended without a move. One of the listed reasons is that the person **accepted the counter-offer** from the bank she was already with [@portabilidade]. She got lower interest without leaving. A red screen saying "request rejected" tells the best news of the month as if it were a failure.

The state alone does not choose the sentence. It takes the pair of **state and reason**. And colour is a claim too.

## "Authorised, so it is paid"
The third guess confuses two stories that run together. The consent has its states and the payment has its own. The consent becomes `CONSUMED` when the payment is **created**, and not when it is paid. If the payment is rejected later, the consent stays spent [@pagamentos].

Showing "authorisation complete" with a large green tick lets the person close the app too soon. And whoever writes "try again" after a rejection has to know that "again" means starting the whole authorisation over, at her bank, with another 5 minutes on the clock.

## "If no notice came, nothing changed"
The last guess is about silence. A webhook notice can be lost, arrive late or arrive twice. The API Manual sets targets for time and availability for almost every interface and **leaves webhooks out** of both [@in615, sections 5.3 and 5.4]. The notice is a speedy courtesy. The guarantee is still the question.

# rodar
## One sentence for each stretch of the wait
The prediction showed that the chance of everything being fine falls with time. That can be turned into a script. Vizinhança's has five stretches, and each one changes the sentence, the action and the pace of the questions.

| Stretch | What the person reads | What she can do | Why it changes here |
|---|---|---|---|
| 0 to 2 s | (only the disabled button) | Nothing | A sentence that flashes by gets in the way |
| 2 to 10 s | "Sending through your bank" | Wait | Where almost everyone ends |
| 10 to 40 s | "This is taking longer than usual. Do not pay again" | Leave and be told | Past what Pix expects in 99% of cases |
| after 40 s, with no review | "Still no answer from your bank. We asked at 14:02" | Look at the statement, ask for help | Pix's settlement limit is 40 seconds |
| in `PDNG` | "Your bank is reviewing it. Answer by 14:32" | **Cancel** | The rule's review deadline |

The fourth stretch is the most delicate. Under the Pix rule, an ordinary order that is not settled within 40 seconds is rejected [@bcbtempos, p. 3]. The temptation is to write "not paid". The app does not know that. It knows that the deadline has passed and that nobody has told it the ending. After the deadline, a rejection is likely, and the right sentence is still "no answer", with the time.

## The review deadline changes at 8 p.m.
When the bank suspects fraud, it has up to 30 minutes to decide from 8 a.m. to 8 p.m. on working days. At other times and on other days, it has 60 [@bcbtempos, p. 5]. A fixed "within 30 minutes" is false every night and every Sunday.

```python rodar
from datetime import datetime, timedelta


def limit(asked, holidays=()):
    working = asked.weekday() < 5 and asked.date() not in holidays
    daytime = 8 <= asked.hour < 20
    return 30 if working and daytime else 60


def sentence(asked, holidays=()):
    m = limit(asked, holidays)
    by = asked + timedelta(minutes=m)
    return f"by {by:%H:%M} ({m} min)"


christmas = datetime(2026, 12, 25).date()
for text in ("2026-12-23 19:59", "2026-12-23 20:00", "2026-12-25 10:00", "2026-12-26 10:00"):
    p = datetime.fromisoformat(text)
    print(text, "->", sentence(p, (christmas,)))
```

Two details for anyone putting this into production. Holidays come from a calendar that someone maintains: the program treats Christmas as an ordinary Friday if nobody says otherwise. And the rule's clock starts when the bank receives the confirmation of the payment, and not when the state became `PDNG` [@bcbtempos, p. 5]. If the app counts from the last change of state, it will promise too much time. Count from the creation of the payment, and the error stays on the safe side.

The text of the rule says "from 8h to 20h" and does not settle the exact minute of 20:00. The program chose 60. At those edges, show the longer deadline: nobody complains about an early answer.

Smart transfers, from one account to another belonging to the same person, are outside this extended deadline [@bcbtempos, p. 5]. For them, a screen that promises "review within 30 minutes" describes something the rule does not provide for.

## Asking more and more slowly costs a known delay
The notice did not arrive. How often should you ask? The program compares two rules: every second, and with intervals that grow by 50% each time, up to a maximum of one minute.

```python rodar
def fixed(step):
    t = step
    while True:
        yield t
        t += step


def growing(first, ratio, ceiling):
    t = step = first
    while True:
        yield t
        step = min(step * ratio, ceiling)
        t += step


def find_out(moments, end):
    for n, t in enumerate(moments, 1):
        if t >= end:
            return n, t - end


for end in (4, 38, 1700):
    a = find_out(fixed(1), end)
    b = find_out(growing(1, 1.5, 60), end)
    print(
        f"outcome at {end} s:"
        f" fixed {a[0]} questions, delay {a[1]:.0f} s;"
        f" growing {b[0]}, delay {b[1]:.0f} s"
    )
```

For a payment that is resolved in 4 seconds, it makes no difference. For one that spends 28 minutes in review, the first rule asks 1,700 questions and the second asks 37. The price is 31 seconds of delay in the news, after 28 minutes of waiting.

```svg alt="At the top, 38 equal marks, one per second. Below, eight dots further and further apart; the end comes at 38 seconds and the last question at 49" legenda="Each mark or dot is a question to the bank. The distance between the green line and the last dot is the delay."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="24" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">every second: 38 questions</text><path d="M31 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M38 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M45 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M52 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M59 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M66 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M73 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M80 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M87 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M94 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M101 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M108 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M115 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M122 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M129 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M136 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M143 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M150 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M157 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M164 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M171 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M178 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M185 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M192 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M199 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M206 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M213 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M220 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M227 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M234 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M241 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M248 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M255 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M262 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M269 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M276 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M283 40V62" stroke="#6aaeff" stroke-width="3"/><path d="M290 40V62" stroke="#6aaeff" stroke-width="3"/><text x="24" y="100" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">growing intervals: 8 questions</text><circle cx="31" cy="126" r="7" fill="#facc15"/><circle cx="42" cy="126" r="7" fill="#facc15"/><circle cx="57" cy="126" r="7" fill="#facc15"/><circle cx="81" cy="126" r="7" fill="#facc15"/><circle cx="116" cy="126" r="7" fill="#facc15"/><circle cx="169" cy="126" r="7" fill="#facc15"/><circle cx="249" cy="126" r="7" fill="#facc15"/><circle cx="369" cy="126" r="7" fill="#facc15"/><path d="M24 126H374" stroke="#a9b7c6" stroke-width="1.5"/><path d="M290 110V152" stroke="#34d399" stroke-width="3"/><text x="290" y="172" font-size="15" text-anchor="middle" fill="#34d399">end: 38 s</text><text x="388" y="196" font-size="15" text-anchor="end" fill="#facc15">learned at 49 s</text><path d="M369 136V180" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/></svg>
```

::: teorema The delay is proportional to the time already waited
If the first question is asked at $d$ and each interval is $r$ times the previous one, with $r > 1$, then an outcome at $T \ge d$ is discovered with a delay smaller than $(r-1)T + d$, and the number of questions is $\lceil \log_r(1 + (r-1)T/d) \rceil$.
:::

::: demonstracao
The $k$-th question happens at $t_k = d(1 + r + \dots + r^{k-1}) = d(r^k - 1)/(r-1)$. The first one to reach $T$ is the smallest $k$ with $r^k \ge 1 + (r-1)T/d$, which gives the count. The outcome happened after $t_{k-1}$, so the delay is smaller than $t_k - t_{k-1} = d\,r^{k-1}$. From the formula for $t_{k-1}$, $d\,r^{k-1} = (r-1)t_{k-1} + d < (r-1)T + d$.
:::

With $r = 1.5$, the delay is at most half the time waited, plus the first wait. It is a trade you can explain to anyone: "if you have waited ten minutes, you can wait one more". The one-minute ceiling bounds the worst case.

Why not ask all the time? The manual requires each institution to handle at least 300 calls a second, adding up everyone who queries it [@in615, section 5.1.2]. Three hundred open screens asking every second would use up that minimum on their own. Whatever exceeds the capacity receives code 529, "overloaded". Code 429, which points at **whoever** is asking too much, is for interfaces with a quota per caller, and service interfaces, such as payments, have no such quota [@in615, sections 5.1.1 and 5.1.2]. So one app's excess costs all the others their answers.

The app can also stop asking when nobody is looking. If the person has left, the server asks at a slow pace and sends a notification at the end. The screen speeds up only when someone comes back to it.

## One whole payment, from the tap to the end
Put the pieces together in an invented story. It is Saturday, 26 December 2026. Tomé is buying a second-hand cooker for R\$620 on Vizinhança.

| Time | What happened in the systems | What Tomé read |
|---|---|---|
| 14:02:00 | Consent created | "Confirm at your bank by 14:07" |
| 14:03:10 | He authorises; the bank returns the journey to the app | "Authorised. It still has to be sent" |
| 14:03:12 | Payment created, `RCVD` | "Your bank received the request at 14:03" |
| 14:03:15 | The bank is suspicious and holds it, `PDNG`. The notice is lost | "Sending through your bank" |
| 14:03:25 | The fifth question finds the `PDNG` | "Your bank is reviewing it. Answer by 15:03. Cancel" |
| 14:20 | He puts the phone away | Nothing changes |
| 14:41:30 | The bank releases it, sends it, and the Pix settles: `ACSC`. The notice arrives | Notification: "Your payment has been updated" |
| 14:41:31 | The server asks and confirms | "Paid at 14:41. See receipt" |

Four decisions in the table deserve a second look. The review deadline is 15:03, and not 14:33, because it is Saturday. It counts from 14:03, when the bank received the order, and not from the discovery. The ten seconds between `PDNG` and the right sentence are the price of the lost notice. And the woman selling the cooker, on another screen, read "wait" for 38 minutes and "you can hand it over" at 14:41, without learning that there had been a review.

Write a story like this for each path in your system. It is the test script, the agenda for the talk with the support team and the best review of wording there is.

## A slow answer is normal, and does not deserve a fright
The API Manual classes service interfaces, payment among them, as high frequency. For these, 95% of each day's answers must arrive within 1.5 seconds [@in615, sections 5 and 5.3]. Read the other side of the sentence: a bank that meets the target may take longer than that 5% of the time.

The script of growing questions makes eight queries in 49 seconds. If each has a 5% chance of being slow, and one does not influence another, the chance that **some** query is slow is $1 - 0.95^8 = 34\%$. One in three people waiting will meet a slow answer from a healthy bank. In real life slowness comes in clusters, and the number changes. The lesson stays.

That is why a query that fails does not change the sentence. It only stops refreshing the time. The screen goes on saying "sent; last answer at 14:02", which is true. The sentence changes when **the time since the last good answer** passes a limit, such as three intervals in a row. The manual also sets 15 seconds as the maximum wait for an answer, for whoever asks and whoever answers [@in615, section 5.5]. Waiting longer than that brings nothing.

Showing a red error at every lost query teaches the person to ignore red. On the day of an `RJCT`, she will not look.

## When three people have to approve
Not every account has a single owner. In a company or an association, a payment may need two or three signatures. The consent gains a state of its own, `PARTIALLY_ACCEPTED`: someone has approved and others are missing [@pagamentos].

The clock changes too. The 5 minutes apply to the **first** approval. The others have until 23:59 on the day of the request, Brasília time, when the payment is immediate. When it is scheduled, until the day before the first date [@pagamentos].

Imagine the Morro Verde Residents' Association, which is fictional. Irene requests the electrician's payment at 9 a.m. and approves it. Caio and Dona Zefa are still to approve. Three people look at three screens, and each needs a sentence:

| Who is looking | What they need to know | Sentence |
|---|---|---|
| Irene, who made the request | Who is missing and until when | "1 of 3 approvals missing. Expires today at 23:59" |
| Dona Zefa, who is missing | That it depends on her, and what she is approving | "Irene requested R\$480 for Eletro Sol. Approve or refuse by 23:59" |
| The electrician | Whether he can start | "Payment not confirmed yet" |

The manual requires approvers to be told in time to act, and asks for rules for when one of them refuses, with notice to the others [@in760, section 4.1.7]. The frequent mistake is to notify only the person who made the request. Irene stares at a still screen, and Dona Zefa does not even know there is a request.

There is a delicate question in the first row. Saying **who** is missing helps to solve it and exposes the person: "Dona Zefa has not approved yet" may turn into pressure in the association's group chat. The name belongs on the screen of someone who is also an approver. For the electrician, never.

Notice that trying to pay too early spoils nothing. The specification has an error of its own for that, and says it neither spends nor invalidates the consent [@pagamentos]. So the app can translate that error as "approval still missing", and not as a failure.

## The countdown cannot trust the phone's clock
The consent expires in 5 minutes. The screen shows "4:12 left". Where does that number come from?

```python rodar
def left_wrong(expires, phone):
    return expires - phone


def left_right(expires, server, elapsed):
    return expires - server - elapsed


server = 1000
expires = server + 300
phone = server + 200
print("fast phone clock, direct sum:  ", left_wrong(expires, phone), "s")
print("with the time in the answer:   ", left_right(expires, server, 0), "s")
print("forty seconds later:           ", left_right(expires, server, 40), "s")
```

The phone in this sum is 200 seconds fast. That happens with a clock set by hand, with a replaced battery, with the wrong time zone. Subtracting the phone's time from the expiry time shows 100 seconds instead of 300. The person hurries, mistypes the password and gives up.

The right sum uses two things the phone does well: reading the time **the server wrote in the answer** and measuring how much time has **passed** since then. Measuring a duration does not need the correct time. Under the specification, the answer carries the moment when the consent expires [@pagamentos]. The server's time comes in the header of the same answer.

A margin is missing. The answer took some time to arrive, and the person will still spend a few seconds between the last tap and the arrival of the request at the bank. Show a little less than what is left, and change the button to "start again" a few seconds before the end. And remember what the first pass said: the bank decides whether it has expired.

# linhas
## The state lines: notices arrive out of order, and the screen must not go backwards
The story in the prediction is a list in order. On the network, the order is lost. The query made at 9 seconds may be answered after the notice sent at 10. A program that stores "the last one to arrive" shows "paid" and, a moment later, "sent, waiting".

```python rodar
from itertools import permutations

RANK = {"RCVD": 0, "SCHD": 1, "PDNG": 2, "ACCP": 3, "ACPD": 4}
FINAL = {"ACSC", "RJCT", "CANC"}


def join(a, b):
    if a == b:
        return a
    if a in FINAL and b in FINAL:
        return "CONFLICT"
    if "CONFLICT" in (a, b):
        return "CONFLICT"
    if a in FINAL or b in FINAL:
        return a if a in FINAL else b
    return max(a, b, key=RANK.get)


def screen(arrivals):
    state = "RCVD"
    for new in arrivals:
        state = join(state, new)
    return state


def every_order(notices):
    return {screen(o) for o in permutations(notices)}


print("overwriting: ", ["ACSC", "ACPD"][-1])
print("joining:     ", screen(["ACSC", "ACPD"]))
notices = ["RCVD", "PDNG", "ACCP", "ACPD", "ACSC", "ACPD"]
print("720 orders:  ", every_order(notices))
print("two finals:  ", every_order(["ACCP", "ACSC", "RJCT"]))
```

The first line of the output is the defect: overwriting takes paid back to pending. The `join` function changes the question. Instead of "which arrived last?", it asks "which of the two knows more?". With it, all 720 possible orders of six notices end on the same screen.

```svg alt="States stacked from RCVD to ACPD; above them, side by side, RJCT, ACSC and CANC; at the top, conflict" legenda="The screen only moves up. Two different final states meet at conflict, and a person is called."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><path d="M200 286L200 300" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 242L200 256" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 198L200 212" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 154L200 168" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 124L70 98" stroke="#fb8b8b" stroke-width="2.5"/><path d="M70 66L200 44" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 124L200 98" stroke="#34d399" stroke-width="2.5"/><path d="M200 66L200 44" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 124L330 98" stroke="#6aaeff" stroke-width="2.5"/><path d="M330 66L200 44" stroke="#a9b7c6" stroke-width="2.5"/><rect x="150" y="300" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="322" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">RCVD</text><rect x="150" y="256" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="278" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">SCHD</text><rect x="150" y="212" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="234" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">PDNG</text><rect x="150" y="168" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="190" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ACCP</text><rect x="150" y="124" width="100" height="32" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="146" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ACPD</text><rect x="20" y="66" width="100" height="32" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="70" y="88" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">RJCT</text><rect x="150" y="66" width="100" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="88" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">ACSC</text><rect x="280" y="66" width="100" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="330" y="88" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">CANC</text><rect x="130" y="12" width="140" height="32" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 4"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">CONFLICT</text><text x="330" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">knows more</text><path d="M330 296V208" stroke="#a9b7c6" stroke-width="2.5"/><path d="M330 200l-7 12h14z" fill="#a9b7c6"/><text x="330" y="318" font-size="15" text-anchor="middle" fill="#a9b7c6">knows less</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M200 316V82"/></circle></svg>
```

::: teorema Joining does not depend on order or on repetition
Put the states in a partial order: `RCVD` < `SCHD` < `PDNG` < `ACCP` < `ACPD`, all of them below each final state, the three final states unrelated to one another, and `CONFLICT` above everything. If `join(a, b)` returns the smallest state that is above both, the result of joining any list of notices is the same in any order and with any repetition.
:::

::: demonstracao
Every pair of states has a smallest state above both: between non-final states, the larger of the two; between a non-final and a final state, the final one; between two different final states, `CONFLICT`. The least upper bound is commutative, associative and idempotent ($a$ joined with $a$ is $a$), because its definition speaks only of the **set** of elements. Joining a list gives the smallest state above all those that appear in it. Order and repetition do not change that set.
:::

The same construction lies behind data types that converge without coordination, the subject of [aula:crdt]. What it gives here is a screen that only gains information.

Three precautions separate the theorem from real life:

- **The order is this lesson's choice.** The specification lists the states and what each one means. In the part I read, it does not publish a diagram with every permitted transition. Check against real records before adopting it. If a scheduled payment can go back from review to scheduled, the design has to change.
- **`CONFLICT` is an alarm, and not a screen.** Two different final states for the same payment mean a defect somewhere. The person reads "we are checking with your bank", and someone on the team is called.
- **An unknown code stays out of the order.** Store it, show "in progress" and raise a warning. Do not fit it in by guesswork.

Notice `SCHD`, which the first pass left out. It is the payment **scheduled successfully**. It may stay in that state for weeks, and it can be cancelled until 23:59 on the day before the date set [@pagamentos]. A scheduled payment that stands still is not a delay. A screen that shows a spinning wheel for next month's Pix causes alarm for nothing.

## The `ACSC` line: when a sentence can be definitive
`final = ["ACSC", "RJCT", "CANC"]` decides more than the loop. It decides which sentences can be said without reservation.

::: teorema Only a final state supports a definitive sentence
Call a sentence definitive if no future notice can contradict it. If two different final states can still be reached from a state $s$, no sentence about the outcome, said in $s$, is definitive.
:::

::: demonstracao
Suppose the sentence said in $s$ states the ending $x$. There is a continuation that ends in $y \neq x$, and there the sentence is contradicted. If the sentence states no ending, it is not about the outcome.
:::

From `ACPD` you can reach `ACSC` and `RJCT`. So "paid" at `ACPD` is a bet, even when it is won 99 times out of 100. The shop may place that bet, and hand over the coffee before the confirmation. It is a business decision, with a cost and an owner. What it may not do is write "paid" on the buyer's receipt.

And after `ACSC` there is still a story: a refund, a dispute. They do not contradict "it was paid". They are new facts, with their own line on the screen.

## The line that is not there: the notice does not say what changed
Reading the webhook documentation in a hurry, you might think the notice carries the new state. It does not. The body of the message has one mandatory field: the time of the event. The address says which payment changed [@webhook]. The convention explains why: the notice says that **something** changed, and whoever receives it must query to find out what [@convencao].

That changes the design in three ways.

1. **The notice is an invitation to ask.** It brings forward the next question in the script. It does not feed the screen.
2. **Repeated notices are harmless.** Ten notices cause, at most, one query at a time.
3. **A false notice cannot say "paid".** The state comes from a connection that the app opened to the bank. That protection is lost when someone "optimises" and starts trusting the body of the notice.

The time of the event has a use of its own: measuring how late the news was. The difference between it and the moment the screen changed is the delay the person felt.

## The bank owes the app this news
If the app depends on the bank to know, what obliges the bank to tell? The resolution that created Open Finance answers. The account holder institution must inform the initiator, in good time, that the request took effect or **why it was not possible**. The reasons must be standardised by the convention among participants. And each impossibility has to be documented, with reason and evidence [@resconj1, art. 26].

Three practical consequences follow.

The first: a reason that arrives empty is a case to open with the other side, and not a detail. The same resolution requires each institution to offer the others a technical support channel for this [@resconj1, art. 30].

The second: the app cannot pass the blame along. Each participant answers for reliability and availability in the sharing it takes part in [@resconj1, art. 31]. The sentence "the problem is with your bank" may be true and still leave the person with nowhere to go. Say who has to act next, and offer your help in getting there.

The third: keep what you were told. For each payment, store the list of states received, with the time of the event, the time you learned of it and the identifier of the conversation between the systems. When the person calls to ask, the support team reads the history instead of repeating the screen.

## The `RJCT` line: seventeen reasons, five things to do
The first pass's sentence for a rejection is the same in every case. The API offers more. It has 17 reason codes for a rejected payment [@pagamentos]. Seventeen sentences would be too many. What organises them is the reader's question: **who can solve this?**

| Who solves it | Reasons that fall here | What the screen says |
|---|---|---|
| The person, now | Not enough balance; amount above the limit; identical accounts | What happened and the action: "Choose another account or adjust the limit at your bank" |
| Whoever is charging | Invalid or expired charge; amount different from the code | "Ask for a new code from whoever is charging you" |
| The app | Payment different from the one authorised; invalid detail | "The mistake was ours. We are looking into it" |
| Nobody here; wait | The infrastructure failures, from five origins; the old generic code; the failure to schedule | "The system is down. Nothing was paid" |
| The person's bank | Rejected by the bank or by the settlement system; not stated | "Your bank did not authorise it. Only the bank can say why" |

The count: three, two, two, seven and three. Seventeen.

The third row is the one least often seen in apps. When the fault is the app's own, the screen tends to say "try again", and the person repeats a defect. The number in that row of the dashboard measures the quality of your own code.

The table is this lesson's interpretation. Take it to those who serve the public, with ten real cases, and correct it.

## The table of sentences is a contract, and contracts are tested
The first pass's table has seven sentences. The API has eight states. Nobody noticed, because no program compared the two lists. This one does.

```python rodar
from_api = {"RCVD", "CANC", "ACCP", "ACPD", "RJCT", "ACSC", "PDNG", "SCHD"}
sentences = {
    "RCVD": "Your bank has received the request",
    "PDNG": "Your bank is reviewing it",
    "ACCP": "Checked, not sent yet",
    "ACPD": "Sent, waiting for confirmation",
    "ACSC": "Paid",
    "RJCT": "Not paid",
    "CANC": "You cancelled it",
}
banned = {"ACCP": ["paid"], "ACPD": ["paid"], "PDNG": ["paid", "fraud"]}

print("no sentence:", sorted(from_api - set(sentences)))
print("sentence left over:", sorted(set(sentences) - from_api))
for state, words in banned.items():
    said = [w for w in words if w in sentences[state].lower()]
    print(state, "says what it must not:", said or "nothing")
```

The first line finds the forgotten `SCHD`. The last ones check something else: whether the sentence for an intermediate state uses a word that belongs only at the end, or accuses someone of fraud. It is a poor test, word by word, and it catches the most common mistake: the text review that "improves" the `ACPD` sentence to "payment made".

Run it at two moments. When someone changes a sentence. And when a new version of the specification comes out, with the list of states read from the published file itself. A new state then fails the test at the team's desk, and not on the screen of someone who is paying.

The test does not know whether the sentence is **understood**. For that you need people, as in the research suggested in "Your turn".

## The reason that gets lost on the way
Look at the last group again. The specification says to report **suspicion of fraud** with the code `NAO_INFORMADO`, "not stated", together with other checks that have no code of their own [@pagamentos]. The app receives "not stated" and cannot know whether there was a suspicion, a defect or something else.

There is a defensible reason: telling a third party that the bank suspects that payment exposes the person and may help those who commit fraud. And there is a cost. The manual asks for messages that are clear and specific about the problem [@in760, section 3.4]. The app cannot be specific about what it was not told.

The honest way out is to say **where** the answer is: "Your bank did not authorise it and did not tell us why. Talk to the bank on this number." Two sentences that look better are worse. "Suspicious payment" accuses without knowing. "Unknown error" makes the person try three more times, and three attempts in a row look even odder to the bank.

## What the seller's screen must not know
The same payment appears on two screens, the payer's and the receiver's. The second should know less.

In Pix Automático, the recurring payment, through Open Finance, the manual forbids telling the receiver that the balance or the limit fell short. The message to the receiver has to be generic, and the payer is advised to go to their own bank [@in760, section 4.1.4.4]. The maximum amount the payer authorised must not be shown to the receiver either [@in760, section 4.1.4.2].

The rule belongs to that product. The reason serves them all: "no balance" is information about someone's life. The building manager does not need it to know that the payment did not come. In the design, this means **two translations** of the same state, made on the server. Hiding in the seller's app a field that the server sent protects nobody.

## One authorisation, many payments
In Pix Automático, the person authorises once and pays every month. Now there are **two** objects with lives of their own, and a screen that shows only one is confusing.

The authorisation may be active and March's charge rejected. April's charge may be scheduled and the authorisation withdrawn yesterday. If the screen says "Gym: active", the person concludes that March was paid.

The manual treats the two separately. Notifications about the **authorisation** are mandatory for the initiator, and the person cannot turn them off. Notifications about each **payment** are optional there, because the duty to notify lies with the bank, which has them on by default [@in760, section 4.1.4.4]. There is also a case in between: the first payment, a one-off, fails and the authorisation may or may not go on. The screen has to say which of the two happened [@in760, section 4.1.4.2, VI].

The design that works has a header and a list. In the header, the authorisation: active, until when, maximum amount, a button to withdraw it. In the list, each charge with its state and its date. Never a single state for the whole.

## Cancelling, withdrawing and giving up have clocks of their own
Three verbs appear on the same red button.

| Verb | What it affects | Until when | What to say beforehand |
|---|---|---|---|
| **Cancel** a payment | One payment under review or scheduled | Scheduled: until 23:59 the day before [@pagamentos] | That the payment will not be made |
| **Withdraw** a consent | The whole authorisation | At any time. Takes effect within a day for payments, at once for data [@resconj1, art. 15] | That it cannot be undone, and what will stop happening |
| **Give up** a loan move | The request to move | Before the current bank sends the data for the payoff [@in760, section 4.1.6, V] | That the loan stays as it is |

The "within a day" in the middle calls for care. Someone withdraws at 11 p.m. and has a charge at 8 a.m. A screen that says "authorisation cancelled" promises more than the rule guarantees. "Cancellation requested at 23:02. It takes effect within a day; check tomorrow's charge" is longer and true.

The manual also requires a confirmation that explains the consequences before withdrawing [@in760, section 4.1.8]. And it forbids obstacles: unnecessary screens, language that causes insecurity, offers along the way [@in760, section 2]. The two rules meet at a fine point. Explaining the consequence once is care. Asking "are you sure?" three times is an obstacle.

## The age of a state warns you before the complaint does
The person feels her own wait. The team has to see everyone's. A dashboard that shows how many payments are in each state misleads, because a steady number can hide people who are stuck.

```python rodar
LIMIT = {"RCVD": 10, "PDNG": 60 * 60, "ACPD": 40}


def dashboard(stuck):
    for state, limit in LIMIT.items():
        ages = [s for e, s in stuck if e == state]
        over = sum(s > limit for s in ages)
        oldest = max(ages, default=0)
        print(f"{state}: {len(ages)} open, oldest {oldest} s, {over} past the deadline")


print("10:00")
dashboard([("RCVD", 2)] * 90 + [("ACPD", 5)] * 200 + [("PDNG", 900)] * 8)
print("10:05")
dashboard([("RCVD", 2)] * 90 + [("ACPD", 5)] * 185 + [("ACPD", 290)] * 15 + [("PDNG", 1200)] * 8)
```

At 10:00 and at 10:05, there are 200 payments in `ACPD`. The count has not moved. The oldest went from 5 to 290 seconds, and 15 are past the deadline. **Age** tells what quantity hides.

Three rules make this dashboard useful for acting:

- The limit for each state comes from the sheet of sentences. If the screen promised 40 seconds, the alarm sounds at 40.
- The alarm has an action: query again, open a case with the bank, change the sentence for those waiting.
- The change of sentence is automatic. Someone who is stuck reads "no answer since 14:02" without anyone on the team having to press a button.

Split it by bank as well. Fifteen stuck payments spread about are bad luck. Fifteen stuck at the same bank are an outage there, and the next people to choose that bank deserve to know before they try. The manual allows a bank to be made unavailable for selection, as an exception, while a ticket is open about an error that blocks the journey, with a clear notice to users [@in760, section 4.1.2, II]. The relation between queue, age and arrival is in [aula:falhaparcial].

## Linking an account is a request too, and it ends on the phone
There is a fourth journey, which sits between the others. To pay without being taken to the bank's app every time, the person **links** the account once. The standard period is five years, and she can shorten it, lengthen it or leave it open-ended [@in760, section 4.1.3.1].

Linking has a step the other journeys lack. After confirming at the bank and coming back, the person still has to approve, with a fingerprint or the device's password, the creation of a security key [@in760, section 4.1.3.1, VIII]. Anyone who closes the app on seeing "confirmed by the bank" leaves the link half made. Weeks later, she tries to pay and does not find the account on the list.

The sentence in the middle has to carry what is missing: "Your bank has confirmed. One more tap on this phone to finish." And the link is valid **on that device** [@in760, section 4.1.3.2, III]. A new phone needs a new link, and the screen showing the empty list should say so, instead of looking as if the account had vanished.

Notice the pattern that repeats across the four journeys: the most dangerous moment comes right after a partial confirmation. The person feels she has finished. The screen is the only one that knows she has not.

## Moving a loan is counted in working days, and the calendar is part of the state
Here the clock changes scale. Once the person accepts a new bank's offer, the request reaches the current bank. Under the rule, that bank has up to **three working days**, when the move runs through Open Finance, to send the data for the payoff; through other systems, five [@cmn5057, art. 8]. In that interval it may make a counter-offer.

The API's states tell this story [@portabilidade]:

1. `RECEIVED`: received. The three days start on the **next working day**.
2. `PENDING`: in the counter-offer stage. The ball is with the current bank and with the person.
3. `ACCEPTED_SETTLEMENT_IN_PROGRESS`: the person stayed with the new offer. The new bank pays off the old debt on the same day.
4. `ACCEPTED_SETTLEMENT_COMPLETED`: paid. The old bank has two working days to confirm.
5. `PORTABILITY_COMPLETED`: finished.

There is also `PAYMENT_ISSUE`, when the amount did not match and needs adjusting, as well as `CANCELLED` and the `REJECTED` we have already seen.

Ask someone to work out the date. The request comes in on Thursday, 24 December 2026. Friday is Christmas. The first working day is Monday the 28th, and the third is Wednesday the 30th. A screen that says "within 3 days" makes the person open the app on Sunday and conclude that something went wrong. A screen that says "by Wednesday, 30 December" causes no phone calls at all.

If that Thursday were the 31st, Friday would be a holiday, and the sum would move again. **Show a deadline in working days as a date.** The sum belongs to the program, and never to the person waiting.

# quebre
## "Try again" looks like help and may be a second payment
The most common sentence on error screens has three meanings, and two of them are dangerous.

- **Asking again** is safe. It only asks.
- **Resending the same payment**, with the same idempotency key, is safe if the bank recognises the key.
- **Making another payment** may charge twice.

The reader does not know which of the three the button does. Sometimes, neither does whoever programmed it. The spent consent makes it harder: after a rejection, "again" requires a new authorisation, and a new authorisation creates a payment with another key. If the "rejection" was only a missing answer, and the first payment went through, there are now two.

Vizinhança's rule: the button says what it does. "See whether it has been paid" appears while there is no final state. "Make another payment" appears only at `RJCT` or `CANC`, with the amount and the destination written out. Between the two, there is no "try again".

## Money set aside looks like money lost
The first pass translates `RJCT` as "Not paid. Nothing left your account". At the end of the story, that is right. In the middle of it, there is a subtlety. Before sending, the bank runs its security checks and **holds the amount** in the account [@bcbtempos, p. 9]. During the review, the person may open the statement and see R\$900 less.

If the app says "nothing left" and the statement shows less, one of the two screens seems to be lying. At `PDNG` and `ACPD`, prefer: "The amount may appear as held at your bank until the answer comes." At `RJCT`: "Not paid. If the amount still appears as held, your bank will release it." How long the bank takes to release it, the rule I read does not say. Ask the banks you work with before promising.

## What silence does to those who wait
A still screen is unpleasant. Why? Research separates ingredients that usually come mixed together.

**Uncertainty, more than delay.** Archy de Berker and colleagues asked 45 people to guess whether they would get an electric shock on the hand. Stress, both reported and measured in the body, followed **uncertainty**, which is greatest when the chance is 50% [@deberker2016]. A shock that was almost certain caused less stress than a doubtful one. A laboratory with shocks is not a payment, and the transfer belongs to this lesson. It suggests that "this will take 30 minutes" may trouble people less than "soon".

**The worst case, more than the average.** In 2026, Evgeny Kagan, Kyle Hyndman and Andrew Davis ran experiments with 1,114 people, in which choices between waits had real consequences in money or time. People avoided more variable waits and, when they could choose which information to receive, preferred to know about the **worst** cases [@kagan2026, p. 1, 3-4]. A second study in the same text corrects a hasty reading: more variation was not always unwelcome. What people avoided most was a long wait concentrated at one point, such as "almost always quick, and sometimes half an hour" [@kagan2026, p. 1, 3-4]. A payment that may go into review has that shape, in this lesson's reading. The text has not yet been peer reviewed, and the people were recruited online. For the screen: "almost always within 10 seconds; if there is a review, by 14:32" says more than "average time: 6 seconds".

**The right information depends on the length of the wait.** In 1996, Michael Hui and David Tse compared telling people the duration with telling them their place in the queue. In short waits, neither made a difference. In medium ones, duration helped more; in long ones, it helped less than the place in the queue [@huitse1996]. The reading for us: do not fill the first 5 seconds with numbers. During a review, show the time limit. For a loan move, which takes days, show the **stage**.

**The reason for the delay.** In another experiment, Hui and colleagues saw that it matters whether the delay threatens the success of the task, and that this changes with how close the person is to the end [@hui1998]. "Your bank is reviewing it" is a delay that threatens. The screen should not disguise it as slowness.

**A stop near the end hurts more.** Robert Bray analysed 4.68 million parcel deliveries in China, with the tracking that customers could see. An idle period near the end lowered the rating more than the same period at the start. In a 100-hour delivery, shifting the activities towards the end was worth as much as arriving 27 hours earlier [@bray2023, p. 812]. A payment stuck at "sent", one step from the end, is the short version of that. It is also where the screen tends to have least to say.

The other classic studies on waiting, and how much weight they carry, are in [aula:sincassinc].

## Transparency also shows what is not moving
Showing the work usually helps. Until it shows that the work is not happening. Ryan Buell, Ethan Porter and Michael Norton studied the app through which Boston residents ask the city for repairs. Those who received photographs of the finished work sent 60% more requests over the next thirteen months. In another study, seeing the requests and the city's work raised trust by 14%. But those who also saw the **backlog** of unsolved requests trusted the city no more than those who saw nothing [@buellporter2021].

A handsome timeline with one step stuck for three days is an advertisement for your own failure. That is no reason to hide the step. It is a reason for the timeline to show, at each stage, who has the request and until when. And for the team to look at the same screen the person looks at.

## Three versions of one sentence, on a Friday afternoon
The Boston example says what happens when the screen shows what has stopped. What is missing is who decides to show it. The scene is composite and fictional, with invented numbers.

Vizinhança is about to launch loan portability. One sentence is missing: the one for the fourth working day, when the person's current bank has not yet replied. There are three drafts in the document, each with an author.

1. **"Nearly there! Your request is on the home straight."** That is Petrônio's, who answers for the product.
2. **"Request in progress, subject to analysis by the institutions involved."** That is Ursulina's, from legal.
3. **"Your current bank has not replied yet. Its deadline was yesterday."** That is Agenor's, who coordinates support.

Each sentence protects someone. Petrônio's protects the person from anxiety, and his own drop-out dashboard. Ursulina's protects the company from stating what it cannot prove. Agenor's protects whoever is waiting, and the calls from the pilot, which his team answers with nothing to say. **None of the three wants to deceive Zenaide**, who is in the pilot and has already told her husband that the instalment will go down.

### The sum that took one sentence off the table
Agenor had asked for the times from the pilot. Of 500 requests, 430 got the current bank's reply within three working days, which is the limit in the Brazilian rules for moves through Open Finance [@cmn5057, art. 8, II]. Seventy went over. Of those, 28 were answered in the two days that followed.

So, for someone reading the screen on the fourth day, the chance of "nearly there" being true is 28 in 70, or 40%. It is the same trap as the first prediction in this lesson, that a long wait must be almost over. Petrônio looks at the number and crosses out his own sentence. "On the second day it would be a good one." It would, and it is kept for the second day.

### Ursulina's objection improves Agenor's sentence
"Its deadline was yesterday" states that another institution broke a rule. What if the reply arrived and our system lost it? Agenor had written like someone who knows. What Vizinhança knows is less: **we have not received it**, up to a certain time.

A real dispute remains. The bank in question is Vizinhança's partner in another product, and Petrônio dreads Monday's phone call. The options are to name the bank or to write "the other institution". Leaving the name out avoids the call and leaves Zenaide not knowing whom to chase. Naming it gives her the next step and costs Petrônio an unpleasant conversation. They name it, on one condition of his: to tell the bank **before** the launch, showing it the screen.

The sentence that went live, as someone would read it on a Thursday: *"As of 9 am today, we have not received a reply from Bank So-and-so, where your loan is. The deadline was yesterday, Wednesday. We have chased it again today. We will write to you by 6 pm on Friday, with or without a reply. Your loan stays as it is, and so does the instalment: please pay it as usual."*

The last part came from support. Two people in the pilot had stopped paying, thinking the move was already in force.

### Whoever brings bad news pays a little for it
Petrônio had a fear he did not quite put into words: that people would be angry with the app for a delay that was not its own. Research supports him. Leslie John, Hayley Blunden and Heidi Liu ran eleven experiments, and in general whoever brought bad news was seen as less likeable, even when entirely blameless. The effect grew when the news was **unexpected**. And it shrank when the good intentions of the person bringing it were clear [@john2019]. We read the abstract. They were people, and not screens.

If it holds here too, the study does not say to keep quiet. It suggests two things for the text. Warn on the first day that some requests run past the deadline, so that the fourth day is no surprise. And show what the app is doing for the person, "we have chased it again today", as long as the chasing exists. A well-meant sentence with nobody chasing is the worst of the three.

::: exercicio The next day's sentence
Zenaide read the sentence above on Thursday. It is now Friday, 5.50 pm, and there has been no reply. Write what Zenaide reads, in up to four sentences. Then, in two sentences, what you say to Petrônio, who suggested leaving the message until Monday.
:::
::: solucao
**To Zenaide:** "We promised you news by 6 pm today, and Bank So-and-so has still not replied to us. Your loan is still there, on the same terms: please pay the instalment as usual. You can complain to the bank directly, with this request number, or withdraw from the move here. We will write again by 12 noon on Tuesday."

**To Petrônio:** "I'd have liked better news too. But the one thing we promised, and that depends only on us, is to write today."

**Marking, from 0 to 5.** It keeps the promise to write, even with nothing new (1). It says what is known and up to what time (1). It gives her a step she can take, without pushing (1). It sets a new date that depends on you, and not on the bank (1). It answers Petrônio with the commitment, without accusing him of hiding anything (1).
:::

**One step up.** A principal takes this argument out of Friday afternoon: every state that can run late is born with its late sentence, an owner for the chasing and the date of the next message. A director notices the contract she herself signed with the partner bank, with a volume target and not one line on reply times. Petrônio feared the phone call because **she had never said which side she would take when it rang**. Saying so, in writing, costs less than any of the three sentences.

## The result that arrived after the person had left
A hospital lives with the same problem under another name. The person is discharged, and the test is not ready yet. The result arrives days later. Who reads it?

Christopher Roy and colleagues followed 2,644 discharges from two teaching hospitals in the United States. In 41% of them, some result arrived after the person had left. Of those results, 9.4% possibly called for action. The team asked doctors about a part of them and received 105 answers. In **65**, the doctor did not know about the result [@roy2005].

The "pending" state existed in the system. What was missing was someone **in charge** of looking when it changed. The step to payments belongs to this lesson, and the harm does not compare. The structure is the same: a request that changes state after everyone has closed the screen.

For each state that may last longer than the person's attention, answer in writing: who is told when it changes, by what means, and what happens if the notice is not read? At Vizinhança, `PDNG` sends a notification with the bank's name and the amount. On the locked phone screen, the text is more discreet, "your payment has been updated", because someone else may be looking. The amount appears after unlocking.

## A receipt is an image, and images can be made up
A shop that does not trust its own screen asks: "show me the receipt". The person shows the phone, and the shop hands over the goods. That moves the decision to an image that the buyer controls.

Glener Pizzolato, at the Federal University of Pampa, organised the scams that use Pix into a taxonomy of fifteen types and put together a set of 142 real receipts, from 13 institutions, so that others can study how to detect fakes [@pizzolato2026]. That the research exists already says something: in shops, the receipt plays a part it was not made for.

For the design, the rule is short. **The seller confirms through her own source**: the shop's screen, fed by the server, or the notice from her bank. The receipt serves the person who paid, as a record and for a dispute. It should carry the transaction identifier, which allows it to be checked. And a shop that receives an image in place of a confirmation needs a kind sentence at the ready: "it has not appeared here yet; as soon as it is confirmed, I will hand it over".

## A status notification is also a scam's favourite disguise
"Your payment is on hold. Click to release it." The false sentence imitates the true one, and arrives at the moment when the person is anxious for news. Whoever designs status messages is, without meaning to, teaching the format that will be copied. That calls for rules the imitation cannot follow:

- **The message never asks for anything.** It informs, and tells the person to open the app. Anyone who gets a request for a password, a code or a deposit knows it is not the real one.
- **No clickable address.** The person opens the app the way she always does.
- **The app confirms.** Everything the message says is in the list of requests, with the same time. What is not there is false.
- **Text from third parties does not become a link.** The Pix requirements already follow this logic: the description that comes with a payment is shown character by character, without turning an address into a link [@requisitosux, p. 16].

Tell the person these rules once, at the first purchase, and always keep them. A single exception, in a rushed campaign, undoes the learning. The list belongs to this lesson, and how well it works with the people who use your app is a question to test.

## A rule that puts a price on delay
Brazil tells the bank how much time it has and, once the deadline passes, orders a rejection. India added a piece in 2019 and renewed it on 24 December 2026, when it gathered its rules protecting payers into a single text. It deals with transactions that failed through no fault of the payer. In an instant transfer where the money left and did not arrive, reversal is automatic by the next day. In a payment to a shop that did not receive the confirmation, within five days. After the deadline, **100 rupees a day**, credited without the person having to ask [@rbi2026, item 4.8 and table 1].

Two ideas are worth copying even without a rule. The first is to treat "it left and nobody knows whether it arrived" as a category with its own deadline, and not as bad luck. The second is "without the person having to ask": the system knows it is late before any complaint.

The same text has a third idea, close to Vizinhança's case. In the mobile payment system, the third-party app used to pay must also take the complaint there and then, connected to the dispute system, which gives a number for tracking its status [@rbi2026, item 5.5]. Whoever showed the button to pay shows the button to complain. I found no assessment of the effect of these rules on failures or on people.

## The screen that works only for those who read fast
Danielle Sousa, in her master's research at the Catholic University of Brasília, interviewed people who use Open Finance and people who avoid it. The barriers included a lack of clear information, security, quality problems and trust [@sousa2024]. These are interviews, and not a measurement of the country. All four, though, meet on the status screen: that is where the person decides whether the system can be trusted.

Manuela Lorenzo, in her doctorate at Fundação Getulio Vargas, found perceptions of Pix that change with socioeconomic group, with concerns of their own about security and inclusion [@lorenzo2025]. A sentence tested only with colleagues has been tested with one group.

Four defects shut people out of the screen and never appear in an error report:

- **The state shown only by colour.** Green and red disappear for some people, and on a screen in the sun. Write the word.
- **The silent change.** Someone using a screen reader does not notice that "sent" became "paid" if the page does not announce it. The technical criterion is in [aula:comporapi].
- **The time that vanishes.** "2 min ago" grows old on an open screen. A screenshot sent to the support team, with "2 min ago", says nothing. "At 14:02" does.
- **Whose time?** Show the person's local time and store Brasília's: the deadlines in the rules use Brasília, and the state of Acre is two hours behind.

## The missing number
How many people are stuck in the middle? The Central Bank requires the **conversion rate** to be monitored: out of all authorisation requests, how many reach the end [@in706, section 2.6.2]. The target moves: 80% of the average of the three best institutions. The index counts those who finished. It does not say why the others stopped, nor how many thought they had finished.

On 29 December 2026, I looked in official sources for the share of initiated payments that are completed, and did not find it. Market texts give numbers that disagree with one another, with no method. Take it as a warning: if someone shows you an "Open Finance rate", ask what is underneath the division.

# agora
## The sheet of sentences
Fill in one row for each state **before** programming, with someone from the support team in the room. The example is Vizinhança's.

| State | What we know | The screen says | Buttons | Deadline and what follows |
|---|---|---|---|---|
| Consent pending | The person has yet to authorise | "Confirm at your bank by 14:05" | Open the bank; give up | 5 min; then start again |
| `RCVD` | The bank received it | "Your bank has received the request" | None | Seconds |
| `PDNG` | The bank is reviewing it | "Your bank is reviewing it. Answer by 14:32" | **Cancel** | 30 or 60 min; after that, it will not be paid |
| `ACCP`, `ACPD` | Checked; sent | "Sent. Waiting for confirmation" | Let me know | 40 s; then "no answer since 14:02" |
| `ACSC` | Completed | "Paid at 14:03" | Receipt | End |
| `RJCT` | Rejected, with a reason | The sentence for the reason's group | Depends on the group | End |
| `CANC` | Cancelled on request | "You cancelled at 14:10" | Make another payment | End |
| `SCHD` | Scheduled | "Set for 5 January" | Cancel | Until 23:59 the day before |
| New code | We do not know | "In progress" | Help | Team told at once |
| Two final states | A defect | "We are checking with your bank" | Help | A person takes over |

The "what we know" column is the one that keeps the others from lying. If it is empty, the sentence cannot claim anything.

## Four tests that fit in an afternoon
1. **Shuffle.** Send a payment's notices in ten different orders. Is the final screen the same?
2. **Mute.** Switch off the webhook. How long does the screen take to discover the end?
3. **Invent a code.** Answer `XPTO`. Does the screen crash, say "paid" or say "in progress"?
4. **Read aloud.** Show each sentence to an outsider and ask two things: "has the money gone?" and "what would you do now?".

The fourth test costs least and fails most.

## Exercises
::: exercicio 1. Where is the mistake?
The screen says: "Payment approved! You will receive the confirmation shortly." The state is `ACCP`. Point out two problems and rewrite it.
:::
::: solucao
"Approved" claims an outcome that can still be contradicted: from `ACCP` you can reach `RJCT`. "Shortly" is not a deadline. One version: "Checked by your bank at 14:02. It still has to be sent. This usually takes less than 10 seconds." If the shop wants to hand the goods over at once, that is the shop's decision, and it stays off the payer's screen.
:::

::: exercicio 2. How many questions?
First question at 2 seconds, intervals that double, no ceiling. The outcome happens at 100 seconds. How many questions are asked, and what is the delay?
:::
::: solucao
The moments are 2, 6, 14, 30, 62 and 126. That is **6** questions, and the delay is 26 seconds. The formula agrees: $\lceil\log_2(1 + 100/2)\rceil = \lceil\log_2 51\rceil = 6$. The theorem's limit is $(2-1)\cdot 100 + 2 = 102$ seconds, well above what happened: it is a worst case.
:::

::: exercicio 3. The date of the counter-offer
A loan move request through Open Finance is received on Tuesday, 29 December 2026. 1 January (a Friday) and the weekend are not working days. Until which day does the current bank have its three working days? What does the screen say?
:::
::: solucao
The count starts on the next working day: Wednesday the 30th is the first; Thursday the 31st, the second; Friday is a holiday; Monday, 4 January, is the third. The screen: "Your current bank can make you an offer until Monday, 4 January. If you accept none, the move goes ahead."

One caution: 31 December usually has special banking hours. The official calendar of working days is a piece of data to fetch, and not to deduce.
:::

::: exercicio 4. The notice that "saves" a call
A colleague proposes an agreement with a partner bank: the webhook notice will carry the state, and the app will stop querying. What gains and risks do you point out?
:::
::: solucao
You gain one call and a few tens of milliseconds. You lose the protection against a notice that is false, or repeated with an old state; compatibility with the other banks, which follow the convention; and a single path through the code. If the notice is lost, the app still needs the query, so the query cannot be deleted. A balanced answer: accept the notice's state as a **hint** for bringing the query forward, and only move the screen to a final state after querying.
:::

::: exercicio 5. Prove that "joining" protects against delay and not against error
Show that, with the `join` function, a single mistaken final notice takes the screen to a place it cannot leave on its own. What does that require of the rest of the system?
:::
::: solucao
Let $x$ be a final state claimed by mistake. For every non-final state $s$, `join(x, s) = x`. For the correct final state $y \ne x$, `join(x, y)` is `CONFLICT`. Since the result never goes down in the order, no list of later notices leads to $y$. The property that protects against delay, only going up, is the same one that prevents the correction.

It requires three things. Accept final states only from the authenticated query. Treat `CONFLICT` as an incident, with someone able to correct it by hand and record why. And store every notice received, so that the correction has evidence. A system that often needs to correct final states should use versions numbered by the owner of the state, instead of this order.
:::

::: exercicio 6. When should the sentence change?
With the prediction's thousand payments, the team wants to change "sending" to "this is taking longer" at the moment when the chance that the case is slow goes above 50%. The slow ones are the 30 that do not end within 6 seconds. The quick ones end spread evenly between 2 and 6 seconds. What moment is that?
:::
::: solucao
We want fewer than 30 quick ones still open. At $t$ between 2 and 6, about $970 \times (6-t)/4$ quick ones remain. Setting that equal to 30: $6 - t = 120/970 \approx 0.124$, or $t \approx 5.9$ seconds. Before that, whoever is waiting is probably quick.

The result is almost the end of the quick group, and that is no coincidence: with only 3% of slow cases, suspicion takes a while to win. If the team changes the sentence at 3 seconds, it will alarm 727 quick people to warn 30 slow ones. The 50% limit is a choice. If paying again is an expensive mistake, it is worth warning a little earlier.
:::

## A qualifying case
::: exercicio 7. The market that hands over early
The Feira da Vila platform, which is fictional, brings together 400 market stalls. Shoppers pay in the app, with a Pix initiated through Open Finance, and collect on the spot. The facts:

- 96% of payments reach `ACSC` within 8 seconds. 3% are rejected. 1% go into review.
- Stalls hand over when the screen shows green. Today it turns green at `ACCP`, "so as not to form a queue".
- Last Saturday, out of 12,000 payments, 40 were handed over and then rejected. The average amount is R\$35.
- The support team receives 150 messages every Saturday asking "did I pay?".
- One stallholder asks to see the reason for a rejection, "to know whom to trust".
- The webhook was down for 25 minutes that Saturday. The screens showed "sent" until they were closed.
- The board wants to replace all the sentences with an animation: "it feels lighter".

Write the recommendation on one page. Say what changes on the buyer's screen, on the seller's and on the server, with the sum.
:::
::: solucao
There is no single answer. A good one goes through these points.

**Green at `ACCP` has a known price.** Forty handovers at R\$35 are R\$1,400 every Saturday, paid by the stalls. Waiting for `ACSC` costs up to 8 seconds in 96% of purchases. The decision may even be to keep the early handover, if the market takes on the loss and there is a ceiling per purchase. What cannot be sustained is a screen that says "paid" without knowing, and leaves the bill with whoever believed it.

**Two screens, two truths.** For the buyer: sent, paid, rejected with a reason. For the seller: "wait" and "you can hand it over". The stallholder does not see the reason. "No balance" tells of someone's life, and a rejection caused by a system failure would become a reputation for not paying. Her request has a legitimate problem behind it, the loss, and that is the one to solve.

**The 1% in review is 120 purchases every Saturday.** Thirty minutes standing in front of the stall is not a plan. The screen offers to cancel and pay another way, and says that the purchase will be handed over **only** once it is paid. On Saturdays the review deadline is 60 minutes, and not 30, because it is not a working day. Whoever wrote 30 got it wrong.

**The 150 messages measure the screen.** Sort a sample: which state was the person in when she asked? If most were at "sent" while the webhook was down, the repair is the backup query, and not an automatic reply from support.

**The 25 minutes without notices** show that the query does not exist or had stopped. With growing intervals and a ceiling of one minute, each screen would discover the end at most one minute late. Test it by switching off the notice on purpose the following week.

**The animation hides the question.** It serves the first two seconds. After them, the person wants words and a time.

**Marking criteria.** Removing the green from `ACCP`, or taking on the risk with an owner and a ceiling (3 points). Separating the two screens and refusing the seller the reason, with an argument (2). Noticing Saturday's 60 minutes (1). A backup query with the delay worked out (2). Using the messages as data (1). Saying what is still unknown, such as the reasons for the rejections (1). Answers that offer only "improve the webhook" lose points.
:::

## A small piece of research you can do
**Question.** Do people understand your status sentences the way you wrote them?

**Method.** Write the sentences for five states on cards. Show them to ten people of varied ages and occupations, one at a time, in random order. For each card, ask: "has the money left the account?", "can I take the product now?" and "what would you do now?". Write down the exact words.

**Data.** For each sentence, how many people answered the three questions in line with the real state.

**What the result allows.** Finding sentences that lead people to pay again or to leave too soon. A single person who says "I would pay once more" on reading "sent" is reason enough to rewrite.

**Threats to validity.** Ten people reveal problems, and not proportions. Nobody is in a hurry or has money at stake in front of a card. And whoever asks signals the answer without meaning to: have someone else run it.

# lembrar
## What is firm and what is a bet
| Statement | What it rests on |
|---|---|
| Only a final state supports a definitive sentence | Proof in this lesson |
| Joining by the order gives the same screen in any order of arrival | Proof in this lesson; the order of the states is its own choice |
| Stating the time to confirm is mandatory | Manual 9.0, read on 29 December 2026 |
| Pix review and settlement deadlines | Timing manual 7.0, read on the same date |
| Uncertainty troubles people more than delay | One laboratory with 45 people and shocks; the transfer is this lesson's |
| A stop near the end weighs more | 4.68 million parcels, in another industry |
| Five groups of reasons are enough | This lesson's proposal, to be tested with the support team |

## Today's debate: say everything, or say what is needed?
**Say more.** The manual asks for clear and specific messages. People have a right to know what is happening to their money. Hiding a stage moves the doubt to the support team.

**Say less.** Each extra stage is one more chance to misunderstand. The manual itself forbids unnecessary information and language that causes insecurity [@in760, section 2]. A seven-step tracker for something that lasts 4 seconds is noise.

**This lesson's reading.** The amount of information follows the duration and what the person can do. In 4 seconds, nothing. In 30 minutes, the time limit and the cancel button. In three days, the stage, the date and who has the request. The criterion that settles most arguments is: **does this information change what she does now?** If it does not, it goes in the details, one tap away.

## Who should break the news?
The payment appears in three places: in the app that initiated it, at the person's bank and in the shop. The Pix rule says the first two must tell the person about the review [@requisitosux, p. 7, 116]. She may receive two messages with different words about the same fact and think there are two payments.

The manual tries to solve this with a common terminology, which every institution must use [@in760, section 4.1.9]. One choice is left to each team: the app's notification should name the bank, the amount and the time, so that the second message is recognised as the same news.

## Open problems
::: aberto Forecasting the wait without promising
Kagan and colleagues show that people want to know about the worst case, and that revealing the distribution may help or hinder, depending on its shape [@kagan2026, p. 4]. **Investigate:** in real payments, compare "by 14:32" with "almost always within 5 minutes, 14:32 at the latest". **Measure:** second payments and contacts with support. **Threat:** those who go into review are already a different group from the others.
:::
::: aberto The reason the bank cannot tell
How do you tell the truth to someone stopped on suspicion, without exposing her to a third party or teaching those who commit fraud? The current specification answers with "not stated". **Investigate:** messages that say where to ask, tested with people who were stopped by mistake. **Threat:** those who were stopped by mistake and gave up do not appear in the sample. The other side of this question is in [aula:fraudelinha].
:::
::: aberto How many are left in the middle
I did not find, in an official source, how many initiated payments are completed and at what point the others stop. **Investigate:** publish the conversion by stage and by reason, with the denominator written down. **Threat:** giving up after a change of mind and giving up for not having understood leave the same record.
:::

## For Monday morning
1. Open your app and look for "try again". Ask whoever programmed it what the button does.
2. List the codes that arrive from the other end and those that have a sentence. The difference is today's risk.
3. Find the place where the screen says "paid". Which state permits that word?
4. Switch off the notices in a test environment and time how long the screen takes to discover the end.
5. Replace one "soon" with a time. A single one already shows you where the missing information lives.

## What would change this lesson's mind
- A new state in the API that confirms the credit to the receiver, like the British one. The shop would then have a better source.
- A notice with the state signed and numbered by its owner. The query would stop being necessary in order to believe it.
- An experiment with real payments showing that a time limit raises anxiety or makes more people give up.
- A new version of the manuals. The tables in this lesson have a date, and need to be checked before use.

When not to use this design: if everything is resolved in one second, a screen with stages is a burden. Show the result. The care with states and deadlines is for the request that may get stuck in the middle.
