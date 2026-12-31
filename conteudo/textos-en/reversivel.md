# ideia
## "Can we go back?" is three questions, and each has its own answer
The first pass measured the way back in days. It is a good start, and it hides a difference that shows up at the worst moment. When someone asks "can we go back?", they may be asking three things.

1. **Does the state go back?** Can the system return to how it was, with the same data and the same behaviour?
2. **Does the spending go back?** Do the money and work already applied have any use outside this choice?
3. **Does the world around it go back?** Are the people who were notified, charged, refused or served left as they were?

The answers are independent. The alerts team at Banco Alameda can put the old program back on air in minutes: the state goes back. The three weeks spent comparing formats do not, even if the chosen format is excellent. And the customer who got a debt alert by mistake has already read it.

::: definicao Reversibility, in this lesson
A choice is **reversible until date $t$, at cost $R(t)$, for group $G$**, when there is a known and already rehearsed procedure which, started by $t$, takes the system to a state that group $G$ accepts as equivalent to the previous one, spending at most $R(t)$.
:::

The definition belongs to this lesson. It has four pieces that the loose word drops: a deadline, a price, a test done beforehand and a group of people who say whether the result will do. Remove any of them and what remains is a soothing phrase. "It is reversible" says little. "It is reversible until Friday, in 4 hours, rehearsed on Tuesday, and users will not notice" says a lot.

Notice the word *equivalent*. Almost nothing goes back to being identical. What gets agreed, beforehand, is which differences matter.

## Where the one-way door came from
The image everyone quotes is in the letter Amazon sent to its shareholders in 2016, about the year 2015. The text separates two kinds of decision. Type 1 decisions are consequential and irreversible, or nearly so: a door which, once walked through, does not let you back. They call for method, consultation and calm. Type 2 decisions are two-way doors, which can be reopened, and should be made quickly, by one person or a small group [@bezos2016, p. 5].

The letter's target tends to get lost in quotation. It describes a defect of growing companies: starting to use the heavy, type 1 process on almost everything. The result would be slowness, unreflective fear of risk and too little experimenting. The opposite error, treating a one-way door as if it were two-way, sits in a footnote, with an honest reservation: whoever does that by habit goes under before getting large, so there is survivorship bias in what the letter observes [@bezos2016, p. 5].

Three things the letter does not offer. It does not say how to find out what kind of door you have. It does not say what to do with a door that changes kind after it has been opened. And it brings no data showing that sorting improves results: it is an account by someone who runs a company, addressed to those who invest in it. The image is good. This lesson deals with the three gaps.

Software architecture had come close to the idea more than ten years earlier. Martin Fowler recounts hearing an Italian economist, Enrico Zaninotto, name irreversibility as one of the great sources of complexity, and read agile methods as a way of containing complexity by **reducing what is irreversible**, instead of attacking the other sources. Fowler's conclusion turns the common sense of the profession upside down: one of the most important tasks of anyone who does architecture is to remove architecture, by finding ways to eliminate irreversibility from designs [@fowler2003, p. 3].

The two ideas look the same and call for different work. The letter tells you to **sort** the door and adjust the process. Fowler tells you to **change** the door. Those who only sort accept the cost of going back as a fact of nature. Those who change it ask what made it so high. The difference between the two attitudes is the difference between the options in the decision you saw in the first pass: waiting three weeks, or storing the format version in every record.

## Between the two sides of the door there are at least five ways back
The door has two positions. Practice has more. Ordered from cheapest to dearest, these are the forms of return a team meets.

| Form | What happens | Example at Banco Alameda | What is left afterwards |
|---|---|---|---|
| Switch | Both ways are ready; one is swapped for the other | The sending time is a setting | Nothing, if nobody has written data |
| Undo | An inverse step restores the previous state | Read `telephone` and write it again as `phone` | The work of converting |
| Compensate | The fact stays, and another fact corrects it | Send a second alert, with an apology | The memory of whoever received it |
| Fix forward | There is no return; the new thing gets repaired | Correct the new version of the program | The new way, for good |
| Indemnify | The harm stays, and someone pays for it | Refund the penalty charged in error | The harm and the bill |

The third row has a long history in databases. Hector Garcia-Molina and Kenneth Salem proposed in 1987 breaking long transactions into a sequence of smaller ones, with the guarantee that either all of them finish or **compensating transactions** correct what was half done [@garcia1987]. To compensate is not to undo: between the fact and the correction, other people saw the fact. The lesson [aula:saga] takes care of that design.

```svg alt="Five ways of going back: switch and undo leave no mark outside the team; compensate, fix forward and indemnify leave larger and larger marks" legenda="From top to bottom, the bar shows how much stays in the world after the return. The length is illustrative. The dashed line marks the leap: below it, someone outside has already been reached."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="146" y="42" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">Switch</text><text x="160" y="42" font-size="15" text-anchor="start" fill="#a9b7c6">nothing stays</text><text x="146" y="86" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">Undo</text><text x="160" y="86" font-size="15" text-anchor="start" fill="#a9b7c6">the work stays</text><text x="146" y="152" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">Compensate</text><rect x="158" y="134" width="62" height="26" fill="#facc15" opacity=".75"/><text x="146" y="196" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">Fix forward</text><rect x="158" y="178" width="124" height="26" fill="#facc15" opacity=".75"/><text x="146" y="240" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">Indemnify</text><rect x="158" y="222" width="186" height="26" fill="#fb8b8b" opacity=".75"/><path d="M14 118H386" stroke="#e6edf3" stroke-width="2" stroke-dasharray="7 5"/><text x="386" y="112" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">the leap</text><text x="228" y="154" font-size="15" text-anchor="start" fill="#a9b7c6">someone saw it</text><text x="290" y="198" font-size="15" text-anchor="start" fill="#a9b7c6">the new stays</text><text x="251" y="242" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">the harm stays</text></svg>
```

The right-hand column is the one that decides the rigour. The first two forms leave the world almost as it was. The last three leave a mark. **The important leap lies between the second and third rows**, and not between "quick" and "slow". A 45-day conversion that gives everything back is expensive and clean. A mistaken alert is compensated for in ten minutes and leaves a mark.

## The same idea was born four times
Fields that hardly read each other arrived at their own definitions of the irreversible. Together, they cover the three questions at the start.

**In economics, the irreversible is what cannot be resold.** An investment is irreversible when what was bought is worth little to anyone else. Andrew Abel, Avinash Dixit, Janice Eberly and Robert Pindyck showed that a firm's two freedoms have opposite effects. Being able to expand later lowers the wish to invest now, because there is something to gain by waiting. Being able to **disinvest** later raises the wish to invest now [@abel1996]. In the language of options, having a way back is holding a put option, and it is worth something even if it is never used. The arithmetic of options is in [aula:opcoes]; what matters here is the consequence: making the way back cheaper is a way of buying courage.

**In computing, the irreversible is what erases.** Rolf Landauer observed in 1961 that computers use functions with no single inverse, in which the input cannot be deduced by looking at the output, and tied this logical irreversibility to a minimum physical release of heat [@landauer1961]. The heat does not concern us. The definition does: it is the cleanest of all, and the part "Line by line" turns it into a proof about databases.

**In law, the irreversible is what the final judgment cannot repair.** The Brazilian Code of Civil Procedure lets a judge grant a request early, before all the evidence is heard, and forbids doing so when there is a danger that the effects of the decision will be irreversible [@cpc2015, art. 300, § 3]. It is the rule of rigour according to the way back, written into statute, and it has a problem that people in technology rarely see. We come back to it.

**In ecology, the irreversible is what does not grow again in the lifetime of whoever decides.** Environmental economics started from there to show that, under uncertainty, there is value in not closing paths. The lesson [aula:decisao] tells that story and does the basic sum. The part "Break it on purpose" brings the next chapter, in which the argument stops holding.

## The price of going back has a date
The sheet in the first pass gives one number per choice. A column is missing: **when**. The same part costs one thing before its first use, another a month later and another in the middle of the season. In the author's practice, the review of a design begins with this question: **"what in here becomes expensive after the first day?"**.

Look at three parts of a fictional system, the booking of visits to a travelling exhibition. The numbers are hours of work to change your mind, invented for the lesson.

| part | before first use | after a month | in the middle of the season |
|---|---|---|---|
| booking screen | 3 | 3 | 4 |
| sending notices to schools | 4 | 8 | 8 |
| visit code, printed on each school's poster | 2 | 48 | 184 |

Before the first day, the code is the **cheapest** of the three. A review that looked only at that column would spend the morning on the screen. What makes the code dearer is not the technology. It is the paper stuck on the walls of people the team does not know.

```svg alt="Bars at three dates. The screen costs 3, 3 and 4 hours to change. The printed code costs 2, 48 and 184 hours" legenda="The height is the number of hours needed to change your mind. The blue bar hardly moves. The red one starts lower and grows because other people came to depend on the code."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M20 222H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(20 12) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M5 16h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /><path d="M15 12h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-6a1 1 0 0 1 1 -1" /><path d="M15 4h4a1 1 0 0 1 1 1v2a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1v-2a1 1 0 0 1 1 -1" /></g><text x="54" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">screen</text><g transform="translate(150 12) scale(1.2)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21h-9a3 3 0 0 1 -3 -3v-1h10v2a2 2 0 0 0 4 0v-14a2 2 0 1 1 2 2h-2m2 -4h-11a3 3 0 0 0 -3 3v11" /><path d="M9 7l4 0" /><path d="M9 11l4 0" /></g><text x="186" y="32" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">printed code</text><rect x="34" y="219.5" width="40" height="2.5" fill="#6aaeff"/><rect x="82" y="220.4" width="40" height="1.6" fill="#fb8b8b"/><text x="54" y="211.54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 h</text><text x="102" y="212.36" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2 h</text><text x="78" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">before</text><text x="78" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">first use</text><rect x="158" y="219.5" width="40" height="2.5" fill="#6aaeff"/><rect x="206" y="182.6" width="40" height="39.4" fill="#fb8b8b"/><text x="178" y="211.54" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 h</text><text x="226" y="174.64" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">48 h</text><text x="202" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">after</text><text x="202" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">one month</text><rect x="282" y="218.7" width="40" height="3.3" fill="#6aaeff"/><rect x="330" y="71.1" width="40" height="150.9" fill="#fb8b8b"/><text x="302" y="210.72" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">4 h</text><text x="350" y="63.120000000000005" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">184 h</text><text x="326" y="244" font-size="15" text-anchor="middle" fill="#e6edf3">in the middle</text><text x="326" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">of the season</text><path d="M102 190L210 150L314 60" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M102 190L210 150L314 60"/></circle><text x="56" y="100" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">going back</text><text x="56" y="120" font-size="15" text-anchor="start" fill="#facc15">gets dearer by itself</text></svg>
```

This gives the order of the conversation: first what grows fastest, and not what costs most today. The question has a limit. It does not authorise settling everything early. It applies to what **binds**: a name others quote, a format others write, an access model, a printed promise. The rest can wait for better information.

## Neighbours that share the subject
**A backup** is material for going back. Reversibility is the ability to use it in time. It is possible to have five copies and almost no way back, and a real case is waiting for you further on.

**Lock-in** is the cost of leaving a supplier, a particular kind of return in which another party has an interest in your staying. It is in [aula:lockin].

**A review trigger** says when to reopen a decision. Reversibility says how much it costs to act after reopening. The trigger lives in [aula:adrvivo].

**An architecture decision** is a choice whose cost of going back passes the agreed limit. How to estimate that cost, in four parts, is the subject of [aula:decisao]. This lesson starts where that one ends: given that going back is expensive, what to do so that it costs less, how long to keep the way back open and at what point to stop pretending that it exists.

# imagine
## What the hat and the tattoo show and what they hide
**Where they are right.** Care follows the cost of undoing, and not how important the choice feels at the time. Someone who tries on ten hats in five minutes is using the shop as a laboratory.

**Where they mislead.** The two objects have a fixed kind. A hat is always a hat. The choices in a system change kind with use. The name of a field is a hat on Monday and, six months later, is drawn on the skin of four systems that read it.

**What they hide.** The hat goes back on the shelf only because the shop kept its place and your old one stayed on the counter. Somebody paid for that shelf. In the story, the way back looks like a property of the hat. It is a property of the **shop**. People who work with systems build shelves, or find out on the day of the problem that the old hat went in the bin.

And one person is missing from the scene. When the choice is yours and the body is someone else's, the question "can we go back?" changes owner. A credit limit cut by mistake is a hat for the bank, which restores it with a click. For the person whose medicine was refused at the till, it is not.

# preveja
## We want to be able to go back, and we like less what we can return
Most people believe they prefer a choice they can undo. Daniel Gilbert and Jane Ebert tested what happens afterwards. In one of the studies, photography students chose prints to keep. Some could change their minds; the others could not. Those who could liked their prints less, although the students believed that the chance would make no difference. In another study, most people wanted the chance to change, even though that chance disturbed the process that makes a person satisfied with what they chose [@gilbert2002].

Lottie Bullens and Frenk van Harreveld reviewed the research that followed. According to the abstract of the review, earlier studies consistently show less satisfaction and more regret in reversible choices, and interest has moved to the reason why [@bullens2016]. A study after Gilbert and Ebert's puts a limit on the result. People who tend to look for the best possible option were more satisfied with a reversible choice of poster; people who settle for a good option were more satisfied with the irreversible one [@shiner2015].

What does this teach a team? Less than it seems, and it is worth saying what it does not teach. The studies measure satisfaction with personal objects, and not the quality of a decision or the outcome of a project. Nobody should make a system irreversible so that people will like it. The use is another one, and it is this lesson's inference: **a reversible choice goes on occupying the mind.** If "we can change it later" does not come with a date and a criterion, the argument about the first word of the alert returns on Monday, on Wednesday and the week after. The choice that is cheap to undo needs a sentence that closes it: "it stays *Good morning* until the 30th, and we reopen only if replies fall".

## The defect that takes time to appear does not respect your window
The most common prediction of anyone releasing a new version is: "if it goes wrong, we will see it soon". Often it is true. The team that built Gandalf, the system that watches releases in the infrastructure of the Azure cloud, reports that most catastrophic problems appear within an hour. The same text shows the rest. One defect was noticed only more than 32 hours after the release; in another, machines began to fail between 24 and 72 hours later. That is why the system keeps two watches: one looks at the hour around the change and answers in minutes, the other looks at thirty days [@li2020, p. 5, 6 and 11].

On the data side, the delay is longer. Google's reliability book records that, in the company's experience, most problems of integrity and of hijacked accounts are reported or detected within 60 days, and uses that figure to choose how long to keep what was deleted [@sredados, first layer].

These are accounts by the companies themselves, about their own systems. Do not copy the numbers. Copy the question: **when does this kind of error tend to be noticed here, and will the way back still exist on that day?** A program that crashes is noticed in minutes. A sum rounded the wrong way is noticed at month end. One permission too many is noticed in next year's audit. If the old copy disappears in a week, the way back covers the first case and neither of the others.

## Almost nobody goes back, and that proves little
At Meta, 5.4% of deployments fail, and most of the failures are caught in the first phases, with little or no effect on users. After a deployment finishes, 0.92% are undone or patched by hand [@grubic2023, p. 3]. A reader of these numbers may conclude that the way back is hardly used and, therefore, costs a lot for what it delivers.

The article itself gives the opposite reading. Teams accept releasing with no human check **because** there are tests, health checks and an automatic return [@grubic2023, p. 12]. The way back pays even while idle. It is what Abel and colleagues said of investment: the freedom to leave raises the wish to enter.

The authors also warn that 0.92% is a ceiling for the defects that slipped through, because people sometimes go back for other reasons [@grubic2023, p. 14]. And there is something the number does not reach: it counts releases of **programs**. Swapping the binary of a service that stores nothing is the purest two-way door there is. Nobody should carry that calm over to the customer table.

## Having a way back and using it are two skills
Another prediction that fails: that the team will go back when the time comes. The way back exists, it has been rehearsed, and nobody calls it. Each person waits for a clearer sign, the repair always seems ten minutes away, and the window closes while everyone tries. Why it is hard to interrupt something that is going badly, and what research does and does not show about it, is the subject of [aula:matar].

For the way back, the known remedy is to take the choice out of the bad hour. In Azure's releases, the order to stop can come from the watching system itself, at any time within the window, if the impact passes what was agreed [@li2020, p. 6]. A small team can achieve the same with a sentence written the day before, answering four questions:

- **Which number** says go back? "More than 20 alerts with no record in 10 minutes."
- **Who** may give the order, without asking permission? The person on call, alone.
- **Until what time** do we try to repair before going back? Fifteen minutes, timed by someone else.
- **What is done** with whatever was written in between? Records marked version 2 go into a queue, and Lia checks them in the morning.

The fourth is the one most often missing. Without it, the person on call hesitates with good reason: they know how to press the button and do not know what happens to the data. The numbers in the example are invented. What matters is that they are chosen by rested people.

::: exemplo Three predictions to test before the next change
**Whoever says "we can always go back"** is thinking of the program. Ask what will have been written, sent and read by then.

**Whoever says "we have a copy"** is thinking of the file. Ask when someone last restored one, how long it took and what is lost between the copy and now.

**Whoever says "there is no way back"** is thinking of returning to the same place. Ask whether an equivalent place exists, and who needs to accept it.
:::

# rodar
## How long is it worth keeping the way back open?
In the meeting, the team chose to store the format version in every record. Suppose it also decides to keep a copy of the history in the old format. That copy costs work every day: writing to both, checking, repairing differences. And it protects against an error nobody knows to exist. When should it be switched off?

Call $p$ the chance that there is a hidden error in the new format. If there is one, it takes time to appear, and on each day there is the same chance $\lambda$ of someone noticing it; the average time until notice is $1/\lambda$. Keeping the copy costs $c$ days of work per day. If the error appears while the copy is alive, going back is cheap. If it appears after the switch-off, it costs $\Delta$ days **more**. Keeping the copy for $T$ days, the expected cost is

$$ C(T) = cT + p\,\Delta\, e^{-\lambda T}. $$

The first part grows with the window. The second falls, because the error has more time to show itself.

::: teorema The window that costs least
Let $k = p\Delta\lambda/c$. If $k \le 1$, the best choice is not to keep the copy. If $k > 1$, the best window is
$$ T^* = \frac{1}{\lambda}\,\ln\frac{p\,\Delta\,\lambda}{c}. $$
And, whatever the speed at which the error appears, it is never worth keeping the copy for more than $p\Delta/(ec)$ days, where $e \approx 2.718$.
:::

::: demonstracao
The derivative is $C'(T) = c - p\Delta\lambda e^{-\lambda T}$, which grows with $T$; so $C$ is convex. If $k \le 1$, then $C'(0) = c - p\Delta\lambda \ge 0$, and $C$ does not fall anywhere: the minimum is at $T = 0$. If $k > 1$, the derivative starts negative and vanishes when $e^{-\lambda T} = c/(p\Delta\lambda)$, which gives $T^*$.

For the ceiling, write $m = p\Delta/c$. Then $T^*(\lambda) = \ln(m\lambda)/\lambda$. Differentiating in $\lambda$, the numerator is $1 - \ln(m\lambda)$, positive before $m\lambda = e$ and negative after it. The largest value occurs at $\lambda = e/m$ and equals $\ln(e)\cdot m/e = m/e = p\Delta/(ec)$.
:::

Now put numbers in. The team thinks there is a 20% chance of a hidden error, that going back without the copy would cost 45 days more and that keeping both formats takes half a day of work per day. The numbers are invented for the lesson.

```python rodar
from math import e, exp, log

p, delta, c = 0.20, 45, 0.5


def window(average):
    rate = 1 / average
    k = p * delta * rate / c
    days = log(k) / rate if k > 1 else 0
    cost = c * days + p * delta * exp(-rate * days)
    return days, cost


print("average notice | keep it for | expected cost")
for average in (1, 3, 7, 10, 17, 30):
    days, cost = window(average)
    print(f"{average:>9} days | {days:>5.1f} days  | {cost:.1f}")
print("with no copy at all:", p * delta)
print("longest window:", round(p * delta / (c * e), 1), "days")
```

Read the middle column from top to bottom. It rises, comes close to 6.6 days and then **falls to zero**. That is the part that goes against intuition. When the error appears quickly, a short window is enough. When it appears too slowly, the copy is almost never alive on the day it would be needed, and keeping it is paying for comfort. The long window is justified only in the middle of the range.

The lesson is not "switch it off early". It is to work on the right numbers. An automatic check that compares the two formats every day raises $\lambda$: the error that would take 30 days to be noticed now takes 3, and a useless copy becomes a protection that brings the expected cost down from 9.0 to 4.2 days. **Watching pays more than keeping.** Lowering $c$, by leaving the copy to a program and not to a person, has a similar effect.

```svg alt="Curve of the cheapest window: it rises to 6.6 days when the error takes about a week to be noticed and falls to zero when it takes 18 days or more" legenda="The horizontal axis is how long the error takes to be noticed. The vertical axis is how many days to keep the copy. The yellow dot is the ceiling. To the right of the dashed line, keeping the copy costs more than it protects."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M52 30V210H384" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M331 60V210" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><path d="M55.9 184.3L59.8 167.0L63.6 152.8L67.5 140.6L71.4 130.0L75.2 120.5L79.1 112.1L83.0 104.5L86.9 97.7L90.8 91.6L94.6 86.0L98.5 81.0L102.4 76.5L106.2 72.4L110.1 68.8L114.0 65.6L117.9 62.8L121.8 60.3L125.6 58.1L129.5 56.3L133.4 54.7L137.2 53.5L141.1 52.5L145.0 51.8L148.9 51.3L152.8 51.1L156.6 51.1L160.5 51.3L164.4 51.8L168.2 52.4L172.1 53.3L176.0 54.3L179.9 55.5L183.8 56.9L187.6 58.5L191.5 60.3L195.4 62.2L199.2 64.3L203.1 66.5L207.0 68.9L210.9 71.5L214.8 74.2L218.6 77.0L222.5 80.0L226.4 83.1L230.2 86.3L234.1 89.7L238.0 93.2L241.9 96.9L245.8 100.6L249.6 104.5L253.5 108.5L257.4 112.6L261.2 116.8L265.1 121.1L269.0 125.6L272.9 130.1L276.8 134.8L280.6 139.5L284.5 144.4L288.4 149.3L292.2 154.4L296.1 159.5L300.0 164.8L303.9 170.1L307.8 175.5L311.6 181.1L315.5 186.7L319.4 192.4L323.2 198.2L327.1 204.0L331.0 210.0L334.9 210.0L338.8 210.0L342.6 210.0L346.5 210.0L350.4 210.0L354.2 210.0L358.1 210.0L362.0 210.0L365.9 210.0L369.8 210.0L373.6 210.0L377.5 210.0" stroke="#6aaeff" stroke-width="4" fill="none"/><circle cx="154.6" cy="51.1" r="7" fill="#facc15"/><text x="154.3" y="37.12" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">ceiling: 6.6 days</text><text x="326.35" y="52" font-size="15" text-anchor="middle" fill="#fb8b8b">from here on,</text><text x="326.35" y="32" font-size="15" text-anchor="middle" fill="#fb8b8b"></text><text x="336" y="80" font-size="15" text-anchor="start" fill="#fb8b8b">do not</text><text x="336" y="98" font-size="15" text-anchor="start" fill="#fb8b8b">keep it</text><text x="52" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="129.5" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="207" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="284.5" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="362" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="44" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="44" y="167" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><text x="44" y="119" font-size="15" text-anchor="end" fill="#a9b7c6">4</text><text x="44" y="71" font-size="15" text-anchor="end" fill="#a9b7c6">6</text><text x="218" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">days until someone notices the error</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">days with the copy</text></svg>
```

::: limite What this model leaves out
The chance of noticing the error is the same every day. At month end it jumps, and the window needs to reach that day even if the formula says less. The model also counts the team's work, and not harm to customers, which may outweigh everything else. And it treats $\Delta$ as fixed, when it grows with what gets written. With $\Delta$ growing, the decision not to keep a copy needs to be made again, and not inherited.
:::

## Starting with a few reduces what cannot go back, and only that
Sending the new program to a small share of people is the most common way of making an error cheaper. Google's reliability workbook does the sum in one line: if the new version fails on 20% of requests and receives 5% of the traffic, the total failure is 1% [@srecanario, section on risk and error budget]. The damage is proportional to the exposure.

Use the lesson's three questions to see what small exposure buys.

- **The state:** 5% of the records go back, instead of all of them. You still need to know **which** ones. With no mark on each record, the team has a problem that is small and impossible to locate.
- **The spending:** it does not change. The work of building has already been done.
- **The world:** 5% of people suffer the whole error. For each of them, exposure was 100%.

The third line calls for care in choosing who goes first. If the test group is always the same branch, the same neighbourhood or whoever has no account manager to complain to, the organisation has made its own way back cheaper at the expense of those with less of a voice. Draw lots, tell people and have a way of correcting each case ready.

There is also a limit on learning. With 500 customers, an error that hits 1 in every 1,000 has a chance of not appearing of $(1 - 0.001)^{500} \approx 0.61$. **The test passes without seeing the error 6 times in 10.** With 3,000 customers, the chance of missing it falls to 5%. The small test catches the common defect. The rare one appears only with time or with people, and that is why the return window still matters after the test ends.

## The order of the steps decides how much it costs to stop halfway
Almost no change is a single step. Changing the history format has five. If one of them fails, the earlier ones have to be undone. So the question changes: in what order should they be done, so that stopping halfway costs as little as possible?

Each step $i$ has a chance $q_i$ of failing and a cost $r_i$ of being undone once completed. Suppose the failures are independent, a step that fails leaves no effect and the order is free.

::: teorema Leave for last what is expensive to undo and seldom fails
The expected cost of undoing is as small as possible when the steps follow the increasing order of
$$ v_i = r_i \cdot \frac{1 - q_i}{q_i}. $$
:::

::: demonstracao
Compare two orders that differ only in two neighbouring steps, $a$ and $b$. What comes before and what comes after costs the same in both: the chance of passing both is $(1-q_a)(1-q_b)$ in either order, and the sum of the costs of undoing them does not change either. What remains is the difference between the two. With $a$ first, $r_a$ is paid when $a$ passes and $b$ fails: $(1-q_a)\,q_b\,r_a$. With $b$ first, the payment is $(1-q_b)\,q_a\,r_b$.

The first order is better or equal when $(1-q_a)\,q_b\,r_a \le (1-q_b)\,q_a\,r_b$. Dividing by $q_a q_b$, that is $v_a \le v_b$. If any order has neighbours out of increasing order of $v$, swapping them does not raise the cost. Repeating the swaps leads to the increasing order, which is therefore optimal.
:::

```python rodar
from itertools import permutations

# step: (chance of failing, days to undo)
steps = {
    "delete the old field": (0.02, 200),
    "tell the other departments": (0.05, 20),
    "convert the old records": (0.10, 30),
    "write in the new format": (0.20, 8),
    "read both formats": (0.10, 1),
}


def expected(order):
    reach, to_undo, total = 1.0, 0, 0.0
    for name in order:
        q, r = steps[name]
        total += reach * q * to_undo
        reach *= 1 - q
        to_undo += r
    return total


every = sorted(permutations(steps), key=expected)
for name in every[0]:
    q, r = steps[name]
    print(f"{r * (1 - q) / q:>7.0f}  {name}")
print("best order: ", round(expected(every[0]), 1), "days")
print("worst order:", round(expected(every[-1]), 1), "days")
```

The program tried all 120 orders. The best is the one the formula predicts, and it is also the one the first pass recommended for another reason: read both formats before writing the new one. Deleting comes last. The distance between the best and the worst order runs from 2.8 to 89.5 expected days, with **the same five steps**. The numbers are invented; the shape of the answer is not.

One step tends to leave its place in real life: telling the other departments. Telling them early seems polite. After the announcement, other teams change their programs, and undoing starts to need meetings. The formula says to tell them late. Respect says to tell them early. A way out: announce the **intention** early, with a probable date, and declare the new format final only at the place the sum indicates.

The order is not always free. Old records cannot be converted before something exists to read them. Where there is a dependency, the sum holds among the steps that can change places. The full route, with the phases that live together on air, is in [aula:expandir].

## An open door can be closed by whoever comes later
Each choice was judged on its own line. They stack up. If the format changed ($f$) and later a report began to use the new field ($g$), going back on the format first requires going back on the report:

$$ (g \circ f)^{-1} = f^{-1} \circ g^{-1}. $$

Read from right to left: the last step is undone first, then the one before it, as you take off your shoes before your socks. The consequence is hard. **If $g$ has no way back, $f$ no longer has one either**, however cheap it looked on its own line. The team sorted the format correctly on day 1 and, on day 40, a neighbouring team locked the door without knowing it existed.

This calls for a modest practice: write down the date on which the way back stops being promised, somewhere other people can see it. "Until 30 March, this field may go back to its old name; do not build anything permanent on it." The notice protects both sides. Those who depend on it know the risk. Those who made the change know until when they may be wrong.

## A whole case: 221 schools with the wrong day
The case is composite and fictional, with invented numbers. It starts three months before the problem, because that is where the way back was bought.

**The request, in January.** The Caravana do Céu takes an astronomy exhibition to schools, on two lorries. The director, Isaura, wants to replace the booking system before the season, which opens on 1 April. Ataíde is the principal. Belmira manages the team. Tibério writes the program. Ione talks to the schools.

Ataíde brings the table of the three parts and proposes spending on two of them:

- **Visit code:** two days with six schools, to choose a format that fits on the poster and never needs to change.
- **Sending notices:** a **switch** that turns sending off without taking the system down. It costs 8 hours.
- **Screen:** decided in ten minutes, with the promise of another look in May.

Belmira is not pleased: "that is three days, and the season has a date". The two of them redo the plan in front of Isaura, and the monthly report leaves the first delivery. The director accepts and asks for this to be written down, with her name on it. She is the one who will go without the report.

**The day, 14 April.** At 17:40, Tibério puts live a version that improves the wording of the notices.

```svg alt="Timeline of an afternoon. 17:40, new version live. 17:52, a school calls. 18:00, the cause. 18:05, sending is turned off, with 312 notices already sent. 10:05 the next day, corrected version. On the left, what the system was doing; on the right, what people knew" legenda="Read from top to bottom. The system is on the left and people are on the right. Between 17:40 and 18:05 the notices go out. After that, sending stays off for 16 hours."
<svg viewBox="0 0 400 404" font-family="system-ui"><rect width="400" height="404" fill="#0f1419"/><rect x="193" y="66" width="14" height="180" fill="#6aaeff" opacity=".35"/><rect x="193" y="246" width="14" height="126" fill="#fb8b8b" opacity=".35"/><g transform="translate(84 8) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="118" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">system</text><g transform="translate(256 8) scale(1.2)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="290" y="28" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">people</text><path d="M200 48V396" fill="none" stroke="#a9b7c6" stroke-width="3"/><circle cx="200" cy="66" r="7" fill="#6aaeff"/><text x="216" y="71" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">17:40</text><text x="182" y="63" font-size="15" text-anchor="end" fill="#e6edf3">new version</text><text x="182" y="82" font-size="15" text-anchor="end" fill="#e6edf3">notices going out</text><circle cx="200" cy="126" r="7" fill="#f472b6"/><text x="184" y="131" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">17:52</text><text x="218" y="123" font-size="15" text-anchor="start" fill="#e6edf3">a school calls:</text><text x="218" y="142" font-size="15" text-anchor="start" fill="#e6edf3">the day is wrong</text><circle cx="200" cy="186" r="7" fill="#f472b6"/><text x="184" y="191" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">18:00</text><text x="218" y="183" font-size="15" text-anchor="start" fill="#e6edf3">the cause: a digit</text><text x="218" y="202" font-size="15" text-anchor="start" fill="#e6edf3">was cut off</text><circle cx="200" cy="246" r="7" fill="#fb8b8b"/><text x="216" y="251" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">18:05</text><text x="182" y="243" font-size="15" text-anchor="end" fill="#e6edf3">sending is off</text><text x="182" y="262" font-size="15" text-anchor="end" fill="#e6edf3">312 already sent</text><circle cx="200" cy="306" r="7" fill="#facc15"/><text x="184" y="311" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">19:00</text><text x="218" y="303" font-size="15" text-anchor="start" fill="#e6edf3">a visit is cancelled:</text><text x="218" y="322" font-size="15" text-anchor="start" fill="#e6edf3">no notice leaves</text><circle cx="200" cy="372" r="7" fill="#34d399"/><text x="216" y="377" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">10:05</text><text x="182" y="369" font-size="15" text-anchor="end" fill="#e6edf3">next day: a</text><text x="182" y="388" font-size="15" text-anchor="end" fill="#e6edf3">rehearsed version</text><circle class="pulso" r="4" fill="#ffffff"><animateMotion dur="7s" begin="0s" repeatCount="indefinite" path="M200 50V394"/></circle></svg>
```

At 17:52, a school calls Ione: the notice says the 3rd, and the visit is on the 13th. At 18:00, Tibério understands. The new text cuts off the first digit of two-digit days. Notices leave about every five seconds, one per school: 312 in 25 minutes.

There are three paths, and each makes something worse:

| path | how long | worse |
|---|---|---|
| put yesterday's version live | 10 minutes, no rehearsal | it cannot read the 9 bookings made since 17:40 |
| correct it and go through rehearsal | 50 minutes | some 600 more notices leave in the meantime |
| turn off the sending switch and correct calmly | 1 minute | **all** notices stop, and not only the wrong ones |

Tibério wants to correct it on the spot: "it's one line". Ataíde asks how long he has been awake. Belmira decides: "Turn it off. We fix it tomorrow, with the rehearsal, and nobody writes to any school tonight." At 18:05 sending stops.

That left what does not come back. Of the 312 notices, **221 had the wrong day**. No button recalls them. The next morning, Ione writes to all 312, because those who received the right day also need to know that theirs is right. The text has three lines, begins with the correct date and gives a phone number.

**What nobody foresaw.** At 19:00, the second lorry broke down, and someone cancelled the next day's visit. The cancellation was a notice. Sending was off. At seven in the morning, 38 children from a rural school travelled 70 kilometres to a closed gate.

**What was said in the room.** Tibério's first sentence was "it's my fault, it was one line". Ataíde's was: "The switch is my design. I wrote what it stopped, and I did not write what else it stopped." Isaura rang the rural school herself, before the meeting. It was the only thing the director did in someone's place, and it was the one only she could do.

**What was left in writing.** "Sending now has two switches: reminders and cancellations. Turning off the first does not touch the second. Whoever turns either one off tells Ione, who telephones the visits in the next 24 hours. Rehearsed on 22 April, with 40 test notices. Accepted by Ione, for the schools."

**Who gained.** Some 440 schools that would have received the wrong day during a hurried correction. They will never know. **Who lost.** The 38 children, and the teacher who had persuaded the families. Isaura too, who in June still did not have the report she had given up. **What the 8 hours in January bought** was one minute at 18:05. What was missing was not the way back. It was the list of what it took along with it.

**In one sentence:** a cheap way back also has a column for what gets worse.

# linhas
## On the inside, a database change is a function, and the way back is its inverse
Line 3 of the sheet, "format written in the history: 45 days", is the most expensive one. It is worth opening up, because the reason applies to any database.

Think of the contents of a table as a point. A change of format takes each possible content in the old format, $a$, to a content in the new format, $f(a)$. Going back means having a function $g$ that returns $a$ from $f(a)$. When does it exist?

::: teorema The way back exists if, and only if, nothing got confused
Let $f: A \to B$ be the change of format. There is a $g: B \to A$ with $g(f(a)) = a$ for every $a$ if, and only if, $f$ is **injective**: different contents in $A$ remain different in $B$.
:::

::: demonstracao
If $g$ exists and $f(a) = f(a')$, then $a = g(f(a)) = g(f(a')) = a'$; so $f$ is injective. In the other direction, if $f$ is injective, each $b$ that came from some $a$ came from only one. Define $g(b)$ as that $a$, and choose any value of $A$ for those $b$ that came from nowhere. Then $g(f(a)) = a$ always.
:::

This is Landauer's logical irreversibility applied to a table [@landauer1961]. Changing `phone` to `telephone` is injective: no record gets confused with another. Keeping only the area code is not: millions of numbers become "11". No tool, however expensive, gives back what two equal rows no longer say.

When the change is described by rules between two schemas, the very idea of an inverse becomes slippery, because a rule may allow several results for the same input and several inputs for the same result. Ronald Fagin had to give a formal definition of an inverse for this case, and showed how to build it, when it exists, for an important family of rules [@fagin2007].

## A Brazilian law that ordered the remainders to be thrown away
There is an example of a non-injective $f$ that a whole country ran on the same day. On 1 July 1994, balances in cruzeiros reais became balances in reais. The conversion law says to use four decimal places in the quotient and, in every payment and accounting record, to disregard whatever is less than one centavo of a real. The leftovers held by financial institutions were to go to the National Treasury, for programmes against hunger and poverty [@lei9069, art. 12].

The law leaves the value of the parity to the Central Bank. For the sum, use 2,750 cruzeiros reais per real, which gives 27.50 per centavo, and consider only whole balances in cruzeiros reais.

```sql rodar
with accounts as (
  select range as before from range(0, 27500)
), switched as (
  select before, floor(before / 27.5)::int as centavos
  from accounts
)
select count(distinct before) as values_before,
       count(distinct centavos) as values_after,
       min(before) filter (where centavos = 4) as lowest,
       max(before) filter (where centavos = 4) as highest
from switched;
```

There are 27,500 possible values before and 1,000 after. Someone who now has 4 centavos may have had any value from 110 to 137 cruzeiros reais. From the new balance, **there is no way back**, and that is not a defect in any bank's system. It is in the rule. The law did well to say, in writing, where the leftovers went: since information is lost, somebody needs to decide who keeps it.

Currency conversion is rare. The same design turns up every week in small changes:

| Change | What gets confused | What to keep in order to go back |
|---|---|---|
| Round or shorten a number | Values close together | The remainder, or the original value |
| Merge repeated records | Who was who before the merge | The list of which became which |
| Join two fields into one | Where one ended and the other began | Both fields |
| Replace seven statuses with three | Those that fell into the same one | The old status |
| Replace empty with a default value | "I do not know" and "it is zero" | A mark saying "was filled in" |
| Delete a column | Everything it said | The column, somewhere else |
| Replace text with a one-way code | The text | Nothing; here losing is the aim |

The last row is a reminder that irreversible is sometimes what you want. Passwords are stored that way on purpose. Whoever protects personal data wants to erase with no way back, and the lesson [aula:descarte] shows how to prove that it was erased.

The second row is the most treacherous. Merging two records looks like tidying. If the merge was wrong and joined two people with the same name, the orders placed afterwards belong to one of them, and nobody knows which. The fifth row is the subject of [aula:null].

## How much space it takes to buy the way back
If the problem is loss, the remedy is to keep what would be lost. How much space does that need? Less than people imagine, and it can be worked out exactly.

::: teorema The size of the return ticket
Let $n$ be the largest number of old contents that fall into the same new content. Then there is a note $h(a)$, with $n$ possible values, such that the pair $(f(a), h(a))$ allows a return. No note with fewer than $n$ values does.
:::

::: demonstracao
For each $b$, number from $0$ to at most $n-1$ the $a$ with $f(a) = b$, and call the number of $a$ by the name $h(a)$. If $(f(a), h(a)) = (f(a'), h(a'))$, the two are in the same group and have the same number, so $a = a'$. The pair is injective, and the previous theorem gives the way back.

If $h$ had fewer than $n$ values, take a group with $n$ contents. Two of them would receive the same note, because there are more contents than values. They would have the same pair, and there would be no way back.
:::

In the currency case, each centavo receives 27 or 28 values. The note needs 28 values, which fit in 5 bits, because $2^4 = 16$ is too few and $2^5 = 32$ is enough. **Five bits per account was the price of being able to go back.**

```sql rodar
with switched as (
  select range as before,
         floor(range / 27.5)::int as centavos
  from range(0, 27500)
), ticket as (
  select *, before - ceil(centavos * 27.5)::int as rest
  from switched
)
select min(rest) as lowest_rest, max(rest) as highest_rest,
       count(*) filter (
         where ceil(centavos * 27.5)::int + rest <> before
       ) as wrong_returns
from ticket;
```

With the remainder kept, all 27,500 returns come out right. It is what the team at Banco Alameda does when it stores the format version in every record: a small field that says by which route that record came.

## The way back that works on day 1 may fail on day 2
The theorem of the way back has a hidden hypothesis: it speaks only of contents that **came** from the old format. In the minute after the change, someone writes something new. If the new format can say what the old one could not, a content with no pair is born.

::: teorema The way back in use
Let $U \subseteq B$ be the set of contents that may exist after some time in use with the new format. A way back with no loss and no extra agreement exists if, and only if, $f$ is injective and $U \subseteq f(A)$.
:::

::: demonstracao
If both conditions hold, each content in $U$ has exactly one old counterpart, and the inverse finds it. If $f$ is not injective, the first theorem already rules it out. If there is a $u \in U$ outside $f(A)$, no old content is transformed into $u$; whichever $a$ is chosen to represent it, once taken to the new format again, gives $f(a) \ne u$. Something of what $u$ said was lost.
:::

The most common example is innocent. The telephone field accepted one number and now accepts several. The change is injective: whoever had one still has one. With the first customer who registers two, the way back ceases to exist without a choice: which of the two stays?

This separates two dates that almost every plan mixes up. The **date of the switch** is when the new program goes in. The **date of the first record with no pair** is when going back starts to lose something. Between the two, the return is clean. The second can be postponed on purpose: release the format that accepts several telephones and keep, for two weeks, the screen that only lets people enter one. The new capacity exists and nobody uses it. If the format causes trouble, the way back is whole.

```svg alt="Timeline with three stretches: before the switch, a clean return; between the switch and the first record with no pair, a clean return; after it, the return loses data, and the loss grows" legenda="Read from left to right. The return does not end on the day of the switch. It ends at the first record the old format cannot express. The middle stretch can be lengthened on purpose."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="14" y="92" width="106" height="62" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="67" y="118" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">before</text><text x="67" y="140" font-size="15" text-anchor="middle" fill="#e6edf3">clean return</text><rect x="120" y="92" width="130" height="62" fill="#3a3a1c" stroke="#facc15" stroke-width="2.5"/><text x="185" y="118" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">stretchable</text><text x="185" y="140" font-size="15" text-anchor="middle" fill="#e6edf3">clean return</text><rect x="250" y="92" width="136" height="62" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="318" y="118" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">in use</text><text x="318" y="140" font-size="15" text-anchor="middle" fill="#e6edf3">return loses</text><path d="M120 60V92M250 60V92" stroke="#e6edf3" stroke-width="2.5"/><text x="120" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">switch</text><text x="262" y="48" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1st record with no pair</text><path d="M250 220H386V180Z" fill="#fb8b8b" opacity=".6"/><path d="M14 220H386" stroke="#94a3b8" stroke-width="2"/><text x="14" y="208" font-size="15" text-anchor="start" fill="#a9b7c6">what a return loses</text><text x="132" y="242" font-size="15" text-anchor="middle" fill="#34d399">zero</text><text x="330" y="242" font-size="15" text-anchor="middle" fill="#fb8b8b">grows</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M14 166H386"/></circle></svg>
```

The point at which new data stops going to the old system, in a migration, is a close relative of this second date. Planning it is in [aula:corte], and the double writing that postpones it, in [aula:bidirecional].

## The database that keeps the ticket by itself
How far can this be automatic? Kai Herrmann and colleagues, from the technical university in Dresden, built a prototype in which several versions of the schema live together in the same database. The team writes the change in a language of its own, in which every operation has a way out and a way back. Whatever an operation would lose goes into **auxiliary tables**, created by the system itself. The article proves that data written in one version is read without loss in the other, also in sequences of changes and after new writes [@herrmann2017, p. 4, 7 and 8].

The gain in writing is large. In the authors' example, creating the second version took 3 lines in their language and 359 in hand-written SQL; moving the data to it took 1 line against 182 [@herrmann2017, p. 9]. The price is in the article too: reading and writing through the version that is not physically stored costs more, and the cost grows with the number of changes between the two [@herrmann2017, p. 3].

Two reservations. It is a research prototype, evaluated by its authors, and we did not find in this search a study of its use in a company. And it settles the first of the lesson's three questions, that of the state. The auxiliary table does not call back an alert that was sent.

The lesson that remains for those without this tool is the principle: **the way back is written together with the way out**, on the same day, by the same person, while they still remember what each field meant.

## Four locks, and loss is only the first
Injectivity explains when going back is impossible. Many possible returns do not happen either. A database change becomes irreversible, in practice, by four routes.

**1. The information was lost.** It is the theorem. The database tool does little to help you notice. In PostgreSQL, for example, dropping a column is quick and does not remove the data from the disk at once: the column becomes invisible, and the space is recovered over time [@pgalter, notes]. The command looks light, the table does not shrink, and for whoever queries it the data no longer exists. Do not mistake what remains on the disk for a way back: it is not promised to anyone.

**2. The new format has already said new things.** It is the way back in use. It does not depend on any error. It depends on success. Databases know how to travel in time: PostgreSQL restores a copy and replays the writes up to the chosen moment. Whatever came after that moment stays out of the restored database. The manual compares the matter to stories about time travel and parallel universes, and the comparison is technical: each recovery opens a new **timeline**, so as not to overwrite the old one [@pgpitr, section on timelines]. Going back in time returns the past and leaves people's week of work in another universe.

**3. The data left home.** A file sent to a partner, a report, a spreadsheet on somebody's computer. The database goes back; the copies do not. The number of those copies is almost never written down.

**4. Going back also stops the service.** A change that rewrites the whole table blocks those who use it, and going back may rewrite it once more. Willie Silva followed the database of a Brazilian accounting system over 72 months, with 1,499 change operations. In 64 of those months there was some change, and in 63 of them there was at least one operation able to block access to the data [@silva2023esquema, p. 35 and 36]. In his experiments, the industry's suggestions cut the stopped time a great deal and, in very large databases, not enough for whoever uses the system [@silva2023esquema, abstract].

The same dissertation brings a finding worth keeping for the part "Break it on purpose". When trying to replay the history of changes on an old copy, the author discovered that the schema control tool could not reproduce all of them. The company had never needed to do it, and did not know [@silva2023esquema, p. 69 and 70].

::: exemplo The format line, reread with the four locks
| Lock | Question | Answer at Banco Alameda |
|---|---|---|
| Loss | Do two different alerts become equal? | No, if the date keeps its time of day |
| Novelty | Does the new format say something the old one does not? | Yes, the sending channel; postponed by two weeks |
| Copies outside | Who receives the history? | Customer service, through a daily file |
| Stoppage | Does going back block the table? | Yes, for hours; it will be done in batches |

Three of the four have an answer that makes going back cheaper **without changing the chosen format**. The number 45 was not a property of the format. It was a property of the plan.
:::

## Four commands for four kinds of damage
At two in the morning, going back is a command that somebody types. If there is only one, with options, a tired person picks the wrong option. In the author's practice, each kind of damage has a **verb of its own**, and each verb says when it is not the answer.

| verb | what it does | what is lost | it is not the answer when |
|---|---|---|---|
| repeat | runs again what failed | nothing, if the step tolerates repetition | the failure always returns the same |
| undo | applies the inverse step | what the old way cannot say | the new format has already been used |
| rebuild | deletes the result and works it out again | hours, and corrections made by hand | the source no longer keeps the past |
| delete | destroys the source | everything that has no copy | somebody still asks "what if?" |

"Force" is not on the list. It is the name given when nobody wanted to say what the command does.

```svg alt="Staircase of four steps going down: repeat, undo, rebuild and delete. A dot goes down the steps. On the last there is a padlock and the words type the name" legenda="Each step goes a little deeper into loss. The first three only ask for the command. The last one asks the person to type the name of what is going to disappear."
<svg viewBox="0 0 400 338" font-family="system-ui"><rect width="400" height="338" fill="#0f1419"/><rect x="14" y="20" width="372" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(24 34) scale(1.25)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="64" y="45" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">repeat</text><text x="64" y="66" font-size="15" text-anchor="start" fill="#e6edf3">loses nothing</text><rect x="72" y="86" width="314" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(82 100) scale(1.25)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="122" y="111" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">undo</text><text x="122" y="132" font-size="15" text-anchor="start" fill="#e6edf3">loses what is new</text><rect x="130" y="152" width="256" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(140 166) scale(1.25)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4l-8 4l8 4l8 -4l-8 -4" /><path d="M4 12l8 4l8 -4" /><path d="M4 16l8 4l8 -4" /></g><text x="180" y="177" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">rebuild</text><text x="180" y="198" font-size="15" text-anchor="start" fill="#e6edf3">loses hours</text><rect x="188" y="218" width="198" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(198 232) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="238" y="243" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">delete</text><text x="238" y="264" font-size="15" text-anchor="start" fill="#e6edf3">loses the source</text><rect x="14" y="288" width="372" height="40" rx="9" fill="#2a1518" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(24 294) scale(1.1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="60" y="313" font-size="15" text-anchor="start" fill="#e6edf3">the last one asks for the target's name, typed</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M360 34L360 100L360 166L360 232"/></circle></svg>
```

Two safeguards complete the staircase, and they serve only for its lower end.

**First the plan with its price, then the order.** The dangerous command, called on its own, does not run. It prints the steps, the order, how many rows disappear and what it costs. To run it, the person repeats the command with the number somebody approved. The lazy way to call it becomes the safe way, and the approval speaks of a number, and not of an idea.

**The name of the target, typed.** "Are you sure?" gets an automatic yes. Typing `agenda-rehearsal` forces you to read whether it says `rehearsal`.

Research explains why this should be kept for few cases. Anthony Vance and colleagues followed, with brain imaging and eye tracking, people who saw security warnings over a working week. Attention fell sharply over the week, with only partial recovery from one day to the next. Warnings that changed their look resisted better [@vance2017]. We read the abstract, and these were security warnings, and not operating commands. The reading for our field is the lesson's: **confirmation on everything is confirmation on nothing**. If your team types the target's name ten times a day, it no longer reads it.

The price of the four verbs is real. Experienced people type more, and there are four texts to maintain. If two verbs have the same effect, join them.

## What the law already knew about the door that does not open again
The rule in the last two lines of the sheet, "up to 2 days, on the spot; above 20, with a comparison", has a cousin in the Brazilian Code of Civil Procedure. The judge may grant a result early when the right seems probable and delay is dangerous. Not when there is a danger that the effects will be irreversible [@cpc2015, art. 300]. It is the one-way door forbidden to decisions made with little information.

Fabrício Pozatti devoted a master's dissertation at PUCRS, a university in Porto Alegre, to showing where the rule fails. There are cases in which immediate satisfaction of the right is necessary **and** produces irreversible effects. Applying the ban to the letter sacrifices the probable right to protect the improbable one. He argues that the rule may be set aside in the concrete case, looking at the degree of probability, the goods at stake and the size of the harm to **both parties** [@pozatti2017, abstract]. Leandro Pamplona, at the same university and still under the previous code, disagreed about the remedy and not about the problem: instead of opening exceptions by proportionality, he proposed creating a separate measure for urgent and irreversible cases, with compensation if the hurried judgment turned out wrong [@pamplona2010, introduction and conclusion].

Pamplona's table of contents gives a name to what is missing from the one-way door: **reciprocal irreversibility** [@pamplona2010, contents, item 2.4.1]. Acting has no way back, and neither does not acting. The sentence "it is irreversible, so let us take our time" supposes that waiting is reversible. When it is not, calm is one of the two bets, and not a safe place.

The code also offers two tools that work outside court. The first is the **security deposit**: whoever asks for the measure may have to leave a guarantee to cover the other side's harm, with an exemption for those who cannot pay [@cpc2015, art. 300, § 1]. The second is liability: whoever obtained the measure and lost in the end answers for the harm it caused [@cpc2015, art. 302]. Translated to Thursday's meeting: if the board wants to start now with the uncertain format, the good question is not "is it safe?". It is "who sets aside the 45 days, and which budget do they come from if it goes wrong?".

The comparison has a limit. A lawsuit has two parties, a judge and rules of evidence. A team tends to be party and judge at once, and the harmed customer is not in the room. That is a reason to take the question more seriously, and not less.

# quebre
## The return that made it worse: 45 minutes at Knight Capital
The message in the first pass, "all undone, have a good weekend", was wrong and did not hurt much. There is a public case in which undoing is what hurt most.

On 1 August 2012, the American broker Knight Capital launched a new program in its system for sending orders. The account below is by the securities regulator of the United States, in the order that closed the case. The program was copied to seven of the eight servers. The eighth kept the old one, with a function abandoned years before and still able to run. To switch on the new function, the team had reused the same flag that used to switch on the old one. Orders passing through the eighth server woke the forgotten code, which began to buy and sell without stopping [@sec2013, p. 5 and 6].

The team looked for the cause with the system on air. In one of the attempts, it **uninstalled the new program from the seven servers where it was right**. The flag went on arriving. Without the new program, the seven began to do what the eighth was doing [@sec2013, p. 8]. In about 45 minutes there were 4 million executions, and the loss passed 460 million dollars [@sec2013, p. 2 and 6].

Compare this with the lesson's definitions. The way back for the **program** existed and was carried out successfully. What did not go back was the rest of the state: the reused flag, which customers were already sending. The combination "old program with new flag" had never existed before, and so it was not a return. It was a third state, which nobody had tested.

One rule remains that fits on a line: **going back leads to a known place only when everything goes back together**. For each change, list what it touched besides the program: flags, settings, queues, formats, scheduled tasks. Whatever is not on the return list defines the third state.

::: limite What this case does not prove
The document is a settlement with the regulator, which was looking for failures of control. The company accepted it without admitting or denying the findings [@sec2013, p. 1]. The decision to uninstall was taken under pressure, with poor information. The case shows that a return can make things worse. It does not show how often that happens.
:::

## Forty-three seconds that cost a day: GitHub
On 21 October 2018, routine maintenance cut the link between two GitHub sites in the United States for 43 seconds. The system that looks after the databases did what it should: it elected new primary servers on the west coast. The link came back, and the programs began to write there [@github2018].

Why not go back east straight away? Because each side already had writes the other did not have. In the east, a few seconds that had not been copied. In the west, almost 40 minutes of work by people all over the world by the time the team understood the situation. The company wrote that those writes took every option off the table except carrying on forward. The service was degraded for 24 hours and 11 minutes [@github2018].

It is the theorem of the way back in use, with a clock. At second 43, the return was almost clean. At minute 40, it was gone. Nobody made a decision in that interval: **the door closed through normal use**. One of the busiest databases had 954 writes stuck on the wrong side [@github2018]. Small in volume, enough to prevent the return.

Two details of the account deserve copying. The team **chose** to stay degraded for longer so as not to lose data, and said so plainly: among the lesson's three questions, it put the state of the data ahead of the comfort of users. And the time to restore the copies was known, because the procedure is tested every day; what they had never done was rebuild a whole cluster from them. Knowing the part is not the same as knowing the whole return.

## Five ways back and only one open: GitLab
On 31 January 2017, while dealing with a load problem, a member of the GitLab.com team deleted the data folder of a database, thinking they were on the secondary server. It was the primary. They noticed within a second or two. About 300 gigabytes had already gone [@gitlab2017].

Deleting by mistake is human, and the company's account treats the person with respect. What matters is what came next. The table sums up the ways back that the text describes [@gitlab2017].

| Way back | What was believed | What there was |
|---|---|---|
| Daily logical copy | One copy a day, kept outside | The store empty: the tool was of an incompatible version and was failing |
| Warning that the copy failed | An email if anything went wrong | The emails were rejected on arrival |
| Disk image in the cloud | On for every server | Not on for the database ones, because the other copies would be enough |
| Secondary server | Ready to take over | Already wiped, waiting to be rebuilt |
| Image for the test environment | For testing, and not for disasters | The only one that worked, made by hand 6 hours earlier |

The return happened by the route nobody had planned, through luck of the calendar. Copying the data took about 18 hours, on slow disks chosen to save money. About six hours of writes were lost, with an estimate of 5,000 projects, 5,000 comments and 700 accounts [@gitlab2017].

Look at the third row. The disk image was off **because** the other copies were trusted. Each protection lowered the guard of the next. Whoever counts return mechanisms is counting trust, and not returns. Google's book on reliability closes its chapter on data with the same lesson: you only know that you can recover a recent state if you actually recover it [@sredados, section on testing recovery].

The three cases cover three pieces of the definition. At Knight, the **whole state** was missing. At GitHub, the **time** ran out. At GitLab, there was no **rehearsal**.

```svg alt="Three cases and the piece missing from each: Knight Capital, the whole state; GitHub, time; GitLab, the rehearsal" legenda="Each row is a real case. On the left, what the team had. On the right, dashed, the piece of the definition that was missing."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">what they had</text><text x="384" y="28" font-size="15" text-anchor="end" fill="#a9b7c6">what was missing</text><rect x="14" y="42" width="182" height="58" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="105" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Knight Capital</text><text x="105" y="88" font-size="15" text-anchor="middle" fill="#a9b7c6">the old program</text><path d="M196 71H236" stroke="#fb8b8b" stroke-width="2.5"/><path d="M246 71l-11 -6v12z" fill="#fb8b8b"/><rect x="248" y="42" width="138" height="58" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="317" y="77" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">whole state</text><rect x="14" y="116" width="182" height="58" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="105" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">GitHub</text><text x="105" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">the east side alive</text><path d="M196 145H236" stroke="#facc15" stroke-width="2.5"/><path d="M246 145l-11 -6v12z" fill="#facc15"/><rect x="248" y="116" width="138" height="58" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="317" y="151" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">time</text><rect x="14" y="190" width="182" height="58" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="105" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">GitLab</text><text x="105" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">five routes</text><path d="M196 219H236" stroke="#c084fc" stroke-width="2.5"/><path d="M246 219l-11 -6v12z" fill="#c084fc"/><rect x="248" y="190" width="138" height="58" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><text x="317" y="225" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">rehearsal</text></svg>
```

## When waiting has no way back either
The rule "if it is irreversible, wait and learn" has a theorem behind it, and the theorem has conditions. Larry Epstein set them out in 1980. Alistair and David Ulph examined the case of global warming and showed that not even the plainest model of the problem satisfies Epstein's sufficient conditions. So that result cannot be used to say whether irreversibility recommends doing more or less now [@ulph1997]. They propose another condition, and the lesson for us lies in the doubt.

The reason is the same as in reciprocal irreversibility. There are two things that do not come back. Money put into a building does not. Gas released into the air does not either. Each pulls prudence to one side.

Bring it to the bank. Replacing an old system is hard to undo. Keeping the old system for two more years is too: the people who know it retire, the supplier ends support, the contracts renew. An honest comparison has two columns.

| | If we act and are wrong | If we wait and are wrong |
|---|---|---|
| What is lost for good | The old format of the new records | The knowledge of whoever leaves in June |
| What is lost and comes back with work | 45 days | 3 weeks |
| Who feels it first | Customer service | The team that inherits the system |

When only the first column is written, the meeting almost always decides to wait, and calls it prudence. **Ask for the second column.** The cost of delay has its own lesson, [aula:atrasocusto].

A recent theoretical paper takes the point somewhere uncomfortable. Nicholas Kirk studies games in which failure is final and people react to what they learn. In those models, more precise information can **raise** the chance of collapse, because each piece of bad news is able to set off a reaction with no way back [@kirk2026, abstract]. It is theory, in a preprint, about crises such as bankruptcies and runs. It is no licence to hide a problem from anyone. It serves as a reminder that "let us announce the doubt and see what happens" is also an act, and that a run of customers is not undone by a second alert.

## Keeping things in order to go back has a dark side
The hat shelf takes up space, and sometimes it takes up someone's life.

**Keeping may hurt those who asked to be erased.** Two-stage deletion, in which data leaves the screen and is destroyed only after a period, is one of the best protections against error. The same Google chapter that recommends it notes that the period depends on the organisation's policy and on the applicable laws, and that keeping data for much longer than 60 days may not be justified [@sredados, first layer]. When a person asks for their data to be erased, the way back that protects the company goes against the request. The deletion period is a decision about people, and not a technical setting.

**Keeping costs attention.** Each switch that allows a return is one more path in the program, and each path needs testing. The abandoned code at Knight was exactly this: an old possibility nobody had removed. A way back with no end date becomes the next trap. The regulator's document notes that the old code had been left on the servers since 2003 [@sec2013, p. 12].

**Being able to go back also holds you.** Avinash Dixit studied firms that can enter a market and leave it, paying at each crossing. Even with small costs, a band appears in which nobody moves: those outside do not enter, and those inside do not leave, although the situation that led to the position has passed [@dixit1989]. Inertia, then, is not always laziness. It may be the sensible response to a round-trip cost. You can see the difference by asking "if we were on the other side, would we come back here?". If the answer is no from both sides, it is the band. If it is no only from here, it is time to leave.

## The temporary fix that is born with its replacement
"We'll change it later" is the most common promise of a way back, and the least kept. The patch works, nobody loves it, and in five years nobody knows why it exists.

The author's practice is to write three things on the day the temporary fix is born: **the replacement**, **the fact that calls it** and **the boundary** that will keep the exchange small. At the Caravana, the distances between schools were typed by hand by Ione, because the city's map service did not yet cover the rural area. The record says: "Typed table until the service covers the rural area. The rest of the system asks for the distance in one place only, in the same format the service uses. When it covers the area, the table is deleted. If it does not by March, the bet is reviewed."

The last sentence is the one missing from almost every patch. A fact may never happen, and then the temporary fix needs a date on which the question returns. The boundary has a cost too: it is code written for an exchange that may not come. It is worth it when the replacement has a name. If nobody knows what would take its place, it is not temporary. It is the solution, and deserves to be treated as one.

There is a person inside this. Whoever wrote the patch needs to agree to retire their own work. Invite them to lead the exchange.

## "It is reversible" as a sentence of power
The sorting is done by someone, in a room, and it changes who decides. According to the 2016 letter, the two-way door dispenses with wide consultation. Whoever gains the right to call a choice reversible gains the right not to consult. Three signs show that the word has become a shortcut.

**The return is promised by someone who will not pay for it.** The board says "if it goes wrong, we go back". Going back will be four nights for the on-call team and three days of customer service apologising. A possible rule: only those who carry out the return may declare it cheap.

**The reversibility is the company's.** A credit model can be switched off in a minute. The people refused during the trial do not know there was a trial, do not receive the offer again and may have borrowed at a higher price elsewhere. For them the decision was final. In this lesson's definition, group $G$ has to be written down. If $G$ is "the product team", the sentence "it is reversible" is true and small.

**The return never comes.** "We will revisit it later" is a polite way of ending disagreement. A choice that was declared reversible and never had a review date should be treated as final, with matching rigour. The disagreement of whoever lost the vote deserves that, and the lesson [aula:discordar] shows how to record it.

### A cheap way back shortens the study, and not the list of who needs to know
The 2016 letter gives the two-way door to one person or a small group. It does not ask how many teams walk through the door. The author's five-level model, set out in [aula:adr], answers that first: reach chooses the level, and difficulty in going back moves it up one. Ease of going back **moves it down none**.

| | clean, cheap way back | costly way back, or one that leaves a mark |
|---|---|---|
| one team | level 1: the team decides today | level 2: the technical lead joins in, with a trial |
| several teams | level 3: decided quickly, with comments and architecture | level 4: three options, cost over three years, management signs too |

The row separates who takes part. The column separates how much to study. At Banco Alameda, the text of the message sits in the first box, and Bento picks the word. Suppose now that the sending time comes to apply to every channel. It still goes back in one day, and the rigour stays light. But four teams organise themselves around nine in the morning, and calling the choice reversible does not tell them.

The format of the history is the hard case. Data and customer service read those records: several teams, level 3. Forty-five days to go back: up to 4. Management would have to sign a record format, and Lia thought that was too much. Noemi did not argue with the rule. She asked: "what would make this a 3 again?". The answer was on the table: store the version in each record and rehearse the way back. With a shorter way back, management's signature was no longer needed. **Whoever makes going back cheaper also gains one approval fewer**, and for a legitimate reason.

The wrong path reaches the same place without the work: write "it is reversible" and stay at level 3. That is why the record should carry the proof beside the level: "goes back in 6 days, rehearsed on 12 March". In [adr_hub](https://github.com/sophie-pyxis/adr_hub), the author's published project, the level is a number the person chooses, and no field asks about the way back. Add the sentence to the context. Moving up a step because of the way back is a rule of experience; we found no study that tests it.

::: debate Sort, or make cheaper?
**In favour of sorting.** It is quick, anyone understands it, and it attacks a real ill: committees to choose the word in an alert.

**In favour of making it cheaper.** The kind of door is not a fact, it is a result of design. Whoever sorts early freezes what could improve. It is Fowler's position.

**This lesson's position.** Sort in order to distribute attention, and spend the attention on making the return cheaper. A choice in the expensive band should leave the meeting with one question answered: what would bring it down to the middle band, and how much does that cost? If nobody asked, the comparison of three options compared the destinations and forgot the routes.
:::

## Deciding the direction without closing the door
"Reversible" often turns into an excuse for not deciding. There is a useful state in between, which the author uses in practice: the **direction**. It says where you are heading, what is still to be proved and on what date you decide.

Customer service at Banco Alameda wants to see the history of alerts while talking to a customer. Bento has already built, in his evenings, a screen of his own, where the person can look things up and take notes. The bank's reporting tool offers a ready-made dashboard, which only shows.

| option | gains | loses |
|---|---|---|
| our own screen | notes beside the alert | someone has to maintain it every month |
| ready-made dashboard | live this week | no notes |
| both, each with its own sums | everyone happy today | two totals for the same day, sooner or later |

Rosa, from customer service, needs something now. Lia fears one more program without an owner. Bento defends the screen with technical arguments, all correct, and there is another he does not mention: he was the one who built it.

Noemi proposes starting with the dashboard, and puts a piece in between. The dashboard does not read the table the program writes to. It reads a **published list**, with names that do not change: customer, day, channel, status. The team can redo the sums behind it without breaking the screen, and change the screen without redoing the sums. The PostgreSQL manual recommends making liberal use of this device, the view, because it hides table details that may change behind a stable interface [@pgviews]. The more general idea is in [aula:ocultar].

The piece has a price. It is one more thing to maintain, and it protects only the name. If "status" comes to count scheduled alerts as well, the screen stays up and says something else. A change of **meaning** calls for telling the readers, even when the name is the same.

Then Noemi writes the record:

- **Today:** ready-made dashboard, reading the published list.
- **Direction:** our own screen, if taking notes during the call is missed.
- **Still to be proved:** in how many calls the person needed to take a note. Rosa counts for eight weeks.
- **Rule:** above 1 in 10, the screen goes into the quarter's plan. Below that, the screen is closed, with thanks.
- **Who decides:** Lia, on 20 May.

### Who writes the rule for stopping?
Itamar Simonson and Barry Staw compared ways of getting people to let go of a course that is going badly. Setting a **minimum target** beforehand, which changes the course if it is not reached, was among the most effective [@simonson1992]. William Boulding and colleagues tested something similar with executives and bring a serious limit. Committing to a rule **written by the person themselves** helped little. What helped more was a rule already determined, or bringing in another person when the moment came to decide. No device removed the attachment altogether [@boulding1997]. We read the two abstracts. The situations were investments and product launches, and not screens.

That is why, in the rule above, Rosa counts, Lia decides, and the number does not come from Bento. This protects him too. If the screen comes back, nobody will say that it was because he insisted.

What is missing is the conversation that the record does not hold. Bento heard "not for now" and understood "I wasted my time". Noemi tells him what remains of his work: the published list uses the four names he chose, and the record says so. She does not promise that the screen will return. A **direction** used to sweeten a no is a lie. If you already know that the screen will never come, the right word is "rejected".

::: exercicio Direction or refusal?
A colleague proposed replacing the sending tool. The team said "that is the direction, but not now". Write the record in five lines. Then say what sign would show that it was a refusal in disguise.
:::
::: solucao
The five lines are: what holds today, the direction, what is still to be proved and who measures it, the rule with a number, who decides and when. An example of a rule: "if alerts run more than 30 minutes late on three days in a month, we try the replacement with 500 customers".

The disguise shows when there is no number, when there is no date or when nobody was given the task of measuring.

**Marking, from 0 to 5.** Separates what holds today from the direction (1). A rule with a number, written beforehand (1). The person who measures is not the one who proposed (1). A date and the name of whoever decides (1). Points out one sign of a disguised refusal (1).
:::

**One step up.** A principal counts how many directions the organisation has open and how many have passed their date. A director knows that each "for now" of hers is holding someone: she either sets a date or lets the person go free.

## What we did not find
We looked for studies comparing teams that sort decisions by reversibility with teams that do not, measuring time or outcome. We did not find any in this search, made in Crossref, arXiv and the Brazilian library of theses. The company accounts support the claim that automatic return and gradual release go together with frequent releases. Economic theory supports the claim that being able to leave changes the willingness to enter. Logic supports the claim about when the way back exists. The link between "using the image of the two doors" and "deciding better" remains the experience of serious people, and not a measured result.

# agora
## The return sheet, filled in
The most useful answer in this lesson fits on half a page and travels with the change. This is the model, with the case of the history format. Everything is fictional.

| Field | Entry |
|---|---|
| Change | The alert history starts to record channel, date with time and format version |
| Equivalent means | Every alert can still be found by customer and by day; the order of the columns does not matter |
| Who accepts | Lia, for data; Rosa, for customer service |
| Return step | Read both formats; write in the old one; convert the records marked version 2 |
| Rehearsed on | 12 March, with a copy of 200,000 alerts; it took 3 h 10 min |
| First record with no pair | First alert with two channels; the screen allows it only on 2 April |
| Window | Until 2 April, return with no loss. From 2 to 30 April, the second channel is lost. After that, only forward |
| Who watches | Daily comparison of the two formats; a difference above 0 alerts the on-call person |
| What does not go back | Notices already sent; the daily file already delivered to customer service |
| Who pays for the return | 6 days of the alerts team, set aside in the quarter |
| If the window passes | Lia removes the old copy and takes this sheet off the board on 5 May |

Three fields do the heavy work. **"Equivalent means"** stops the return from turning into an argument. **"Rehearsed on"** separates a plan from a hope. **"If the window passes"** stops the shelf from turning into a store room.

The sheet is not for everything. For the wording of the alert, one sentence is enough: "back in 1 day, by changing the setting". Demanding the sheet for a cheap choice recreates the ill that the 2016 letter describes.

## The six o'clock card
The return sheet, above, is filled in calmly. This card is read in a hurry. It exists because going back usually has **two paths, and neither brings everything**.

```svg alt="From a live problem two paths leave. The long one is a new change that goes through rehearsal, 50 minutes. The short one puts yesterday's version live, 10 minutes, no rehearsal. Outside both, a box says what does not come back: the notice already sent" legenda="The upper path buys proof and pays in time. The lower one buys time and pays in proof. The dashed box sits outside both: no path goes through it."
<svg viewBox="0 0 400 338" font-family="system-ui"><rect width="400" height="338" fill="#0f1419"/><rect x="12" y="104" width="84" height="66" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(38 108) scale(1.25)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="54" y="160" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">live</text><rect x="136" y="14" width="248" height="92" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(146 22) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="184" y="42" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">a new change</text><text x="148" y="70" font-size="15" text-anchor="start" fill="#e6edf3">goes through rehearsal</text><g transform="translate(146 78) scale(0.9)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="176" y="95" font-size="15" text-anchor="start" fill="#a9b7c6">50 minutes</text><rect x="136" y="168" width="248" height="92" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(146 176) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="184" y="196" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">yesterday's version</text><text x="148" y="224" font-size="15" text-anchor="start" fill="#e6edf3">no rehearsal</text><g transform="translate(146 232) scale(0.9)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="176" y="249" font-size="15" text-anchor="start" fill="#a9b7c6">10 minutes</text><path d="M96 124H114V60H126" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M134 60l-9.600000000000001 -6v12z" fill="#6aaeff"/><path d="M96 150H114V214H126" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M134 214l-9.600000000000001 -6v12z" fill="#facc15"/><rect x="12" y="278" width="372" height="50" rx="9" fill="#14181f" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(24 288) scale(1.2)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="64" y="299" font-size="15" text-anchor="start" fill="#a9b7c6">neither path brings back:</text><text x="64" y="319" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">the notice already read</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M96 124H114V60H130"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" begin="0s" repeatCount="indefinite" path="M96 150H114V214H130"/></circle></svg>
```

| field | new change, with rehearsal | yesterday's version, directly |
|---|---|---|
| time | 50 minutes | 10 minutes |
| who may order it | whoever is on call | whoever is on call, with a second person on the line |
| choose this if | the damage has stopped | the damage grows every minute |
| do not choose it if | you have been awake for 15 hours | there is already data only the new version can read |
| before anything | turn off reminders (1 minute) | turn off reminders (1 minute) |
| the switch **also** stops | nothing: cancellations have their own | the same |
| what does not come back | notices sent; Ione writes to the schools | the same, and the bookings since the change |

The sixth line did not exist on 14 April. To copy:

| field | new change, with rehearsal | previous version, directly |
|---|---|---|
| time, measured in the rehearsal of __/__ | | |
| who may order it, without asking permission | | |
| choose this if | | |
| do not choose it if | | |
| before anything | | |
| the switch **also** stops | | |
| what does not come back, and who looks after it | | |

If going back is impossible, the card has one line only: "there is no way back after ____". Calling that a return plan would be worse than having no card.

## Three jobs at six o'clock
That afternoon, each person did one part and almost did another's. Compare it with where you work.

**The principal** answers for the design of the way back, in January. At six o'clock, he describes the three paths and what each makes worse. He does **not** decide alone which one to take, because the damage is in the schools, and not in the code. And he does not take over the keyboard: the person who knows the version is Tibério.

**The manager** decides on the spot, because hers is the team that will work into the night, and she knows who is tired. She does **not** ask for "one more try" to save the date, and does not discuss the design of the switch at six o'clock. That is for Thursday.

**The director** paid for the way back three months earlier, when she gave up the report. In the crisis, she makes the phone call that only she can make. She does **not** walk into the room to ask who did it. If she does, the next mistake will be reported later.

There is a test for a calm week. Ask the three of them, separately: "if it goes wrong today at six, who orders the return?". Three different names are the cheapest defect you will repair this month.

## Working with AI: it finds what the change touched, and does not decide whether you can go back
**What it prepares well.** The list of what a change touches besides the program: flags, queues, formats, texts, scheduled tasks. After April, the team began to ask the assistant one fixed question: "if I turn this off, what **else** stops?". The first time, five answers came. Two were true, and nobody knew about one of them. The other three did not exist. It also drafts the rehearsal script and the message to the schools.

**What it does not know.** A machine that gives each change a risk score helps to distribute attention, and not to do without the way back. Rui Abreu and colleagues tested this at Meta, with 181 thousand changes and 305 severe incidents. Looking only at the 5% of changes with the highest score, the best language model, trained on the company's own history of incidents, caught 26.2% of the incidents. An ordinary regression caught 18.7%. The models without that training came out **below** the regression [@abreu2025, p. 6 and 7]. Read it the other way round: even with the best one, almost three in every four incidents came from changes outside that group. It is a single company, of a size yours does not have [@abreu2025, p. 8].

The consequence fits in one rule: **a low risk score does not shorten the card**. The change of wording on 14 April would have been given a low score by anyone.

**What the person decides and signs.** What "equivalent" means. Who pays for the return. Whether the affected group accepts it. And the command on the last step, which no assistant types.

**How to check it.** Each item on the machine's list is opened in the place where it says it is. The rehearsal is carried out, and not described. Ask for the time, the version and the output of the command; "the return was tested successfully" is a sentence, and not a proof.

## The following week, in minutes
Choose a part that is going to change this month. It takes about four and a half hours, by the lesson's estimate.

| day | what to do | minutes |
|---|---|---|
| Monday | list the parts and the price of going back at three dates | 45 |
| Monday | mark the one that grows fastest, and whom to talk to | 15 |
| Tuesday | fill in the six o'clock card | 40 |
| Tuesday | ask colleagues and the assistant what else the switch stops; check each answer | 30 |
| Wednesday | rehearse one of the two paths on a copy, with a clock | 90 |
| Thursday | ask three people who orders the return | 20 |
| Friday | take to management one expensive return and the price of making it cheaper | 30 |

With one hour only, rehearse. A card that was never rehearsed is an optimistic text.

::: exercicio Is the switch worth its 8 hours?
A switch that turns sending off costs 8 hours. Without it, a sending error costs 60 hours of repair and phone calls. With it, 12. (1) If the chance of such an error in the season is 1 in 4, is it worth it? (2) Below what chance does it stop being worth it? (3) What cost in the Caravana case does this calculation not see?
:::
::: solucao
(1) The switch saves $60 - 12 = 48$ hours when the error happens. On average, $0.25 \times 48 = 12$ hours, against a cost of 8. It is worth it.

(2) The break-even point is $8/48 \approx 0.17$, one chance in six.

(3) The two sides that do not fit in the team's hours. The schools that did not receive the wrong day are a gain nobody sees. And the switch itself caused harm, the cancellation that did not go out. The calculation assumes that the protection hurts nobody. Always ask what else it stops.

**Marking, from 0 to 5.** Correct calculation (1). Break-even point (1). Notes the invisible gain of those who were spared (1). Notes that the protection also caused harm (2).
:::

**One step up.** A director does not see the switch in the monthly report, because the part that avoided the problem appears nowhere. If she praises only the person who put out the fire, in a year nobody will ask for 8 hours in January. Ask, once a quarter: "which way back did you buy, and what did I give up for it?".

## Exercises
::: exercicio 1. Which of the three returns is missing?
For each case, say whether it is the state, the spending or the world around it that does not go back. (a) The council renames a bus route and gives up within a week. (b) A hospital sends a test result to the wrong person by mistake. (c) A cooperative buys 40 scales that only talk to its own system, and changes system.
:::

::: solucao
(a) The state goes back: the old name is restored. Part of the world does not: whoever missed the bus in the week of the change does not recover the day. (b) The state goes back, because the sending can be cancelled in the system. The world does not: the other person has read it. This is the gravest case, and no technical work reaches it. (c) The spending does not go back: the scales are worth little to anyone else. It is irreversibility in the economic sense, and the system can be undone without trouble.

Common mistake: answering "it goes back" when only the state was examined.
:::

::: exercicio 2. Injective or not?
A register keeps the full name in one field. The team wants to split it into "first name" and "rest", cutting at the first space. (a) Is the change injective? (b) And if, besides cutting, the program removes repeated spaces? (c) After the change, someone registers "Iracema", with only a first name. Does the way back still exist?
:::

::: solucao
(a) Yes, if the cut is at the first space and nothing else changes: joining the two with a space returns the original. A name with no space ends up with an empty "rest", and to go back the space must not be added in that case. (b) No. "Ana  Lima", with two spaces, and "Ana Lima" become the same pair. The loss looks harmless; decide whether it is part of "equivalent". (c) Yes. "Iracema" with an empty rest is what "Iracema" would have become; the content is in $f(A)$. It would cease to exist if the new screen allowed, for example, a first name with a space inside, such as "Maria Clara". On return, "Maria Clara" and "Souza" would become "Maria Clara Souza", which when cut again would give "Maria" and "Clara Souza".
:::

::: exercicio 3. The window with harm to customers
Use the window formula with $p = 0.05$, $c = 0.5$ day per day, and an error that takes 10 days on average to be noticed. (a) With $\Delta = 45$ days, is it worth keeping the copy? (b) Customer service estimates that a late error would cost 155 more days of work with customers. What changes?
:::

::: solucao
(a) $k = p\Delta\lambda/c = 0.05 \times 45 \times 0.1 / 0.5 = 0.45$. It is less than 1: by the sum, it is not worth keeping the copy. (b) Now $\Delta = 200$ and $k = 0.05 \times 200 \times 0.1/0.5 = 2$. The window is $10 \times \ln 2 \approx 6.9$ days. The same error, with the same chance, came to deserve a week of copying because someone counted another department's work. The most important number in the exercise was not with the team doing the sum.
:::

::: exercicio 4. The order that protects
Three steps can be done in any order. X fails 50% of the time and costs 10 days to undo. Y fails 10% of the time and costs 2. Z fails 1% of the time and costs 1. In what order should they be done? Does the result confirm the advice "start with whatever is cheapest to undo"?
:::

::: solucao
Work out $v = r(1-q)/q$. For X, $10 \times 0.5/0.5 = 10$. For Y, $2 \times 0.9/0.1 = 18$. For Z, $1 \times 0.99/0.01 = 99$. The order is X, Y, Z.

The advice fails: X is the most expensive to undo and comes first, because it is the one that fails most. If it fails right at the start, nothing else needs undoing. The expected cost of that order is $0.5 \times 0.1 \times 10 + 0.5 \times 0.9 \times 0.01 \times 12 = 0.554$ day. In the opposite order, Z, Y, X, it is $0.99 \times 0.1 \times 1 + 0.99 \times 0.9 \times 0.5 \times 3 = 1.4355$ day.
:::

::: exercicio 5. Proof: two notes are worth the product
Two changes are made in sequence, $f$ and then $g$. The greatest confusion of $f$ is $n$ to 1, and that of $g$ is $m$ to 1. Show that a note with $n \cdot m$ values is always enough to go back on both. Is it always necessary?
:::

::: solucao
By the theorem of the ticket, there is an $h_f$ with $n$ values that makes $(f, h_f)$ injective, and an $h_g$ with $m$ values that makes $(g, h_g)$ injective. Keep $(h_f(a), h_g(f(a)))$, which has at most $n \cdot m$ values. From $g(f(a))$ and $h_g(f(a))$ you recover $f(a)$. From $f(a)$ and $h_f(a)$ you recover $a$.

It is not always necessary. Take $A = \{1, 2, 3\}$, with $f$ sending 1 and 2 to $x$ and 3 to $y$. Here $n = 2$. Let $g$ be the function sending $x$ and $y$ to $z$; $m = 2$. The product is 4, and the composite confuses 3 contents, so that 3 values are enough. Equality happens only when some group of $g$ is made of $m$ contents each of which joined $n$ old ones.
:::

## A qualifying case: the single register of Rede Ipê
Rede Ipê, a fictional network, has 31 low-cost clinics and five patient registers. The board wants a single one by September, because a public contract worth 9 million reais a year requires unique identification. You receive four papers.

1. **From technology.** "The merge is reversible. We have a daily copy of all five databases. Going back takes one night."
2. **From the data team.** "In a sample of 4,000 pairs that the program considered the same person, human review disagreed on 32. We expect to merge 210,000 pairs."
3. **From nursing.** "Allergy is read from the register at the moment of giving the injection. If two wrong people are merged, one person's allergy disappears or shows up in the other."
4. **From social care.** "About 1,100 patients use a social name, and three of the five registers have no such field. The program says to keep the name in the oldest register."

A social name, in Brazil, is the name by which a trans person is known and has the right to be called. The director asks: "Is it a two-way door?". Write the answer on one page, with the decision you recommend, what would make the way back real, the window and what does not go back.

::: solucao
**The short answer: today, no.** Paper 1 speaks of the state and of the day of the switch. On the second day, each clinic writes appointments into registers already merged. Going back to the previous night's copy erases those appointments; not going back keeps the wrong merges. It is the way back in use, with the lock of novelty.

**The size of the error.** 32 in 4,000 is 0.8%. In 210,000 pairs, that is about 1,680 wrong merges, if the sample represents the whole. A strong answer asks how the sample was drawn, because common names and namesakes in the same family may have a much higher rate, and gives a range: treating the sample as random, the approximate 95% interval runs from 0.5% to 1.1%, or from 1,100 to 2,300 merges.

**What does not go back.** An injection given with the wrong allergy. That harm does not enter a sum in days, and the window sum cannot be used to accept it. It has to be taken out of the way by other means.

**What would make the way back real.** (a) Not merging: **linking**. A new identifier points to the source registers, which continue to exist. A wrong link is undone by cutting the link. (b) Recording in every appointment which source register the person came from. (c) Showing the allergies from all the linked registers, with their source, and never choosing one. The error that remains is showing one allergy too many. (d) Asking the person to confirm at the next appointment. (e) Rehearsing the separation of 200 pairs before the first clinic.

**The social name.** The rule of the oldest register erases the name by which the person is called, in three of the five cases without leaving a trace. It is a loss of information and it is disrespect, and the second is not made good by an apology in the system. The field goes in before any linking, and the social name prevails at the front desk.

**Recommended decision.** Meet the contract's requirement with the identifier and the links by September, without fusing records. Fusion, if it is ever needed, is another decision, for pairs already confirmed by the person. The price is living with the five registers for longer and paying for that.

**Defensible answers that differ.** Someone may recommend fusing only the pairs with an identical document number and human review, accepting a longer deadline. Someone may postpone the contract. Both are acceptable if they say who pays and what is lost. Mind the cost of waiting: without the contract there is less care, and that does not come back either.

**Marking criteria (10 points).** Distinguishes state, spending and world: 2. Sees that the way back ends with use, and not with the switch: 2. Works out the error and questions the sample: 2. Treats clinical harm outside the average: 2. Proposes a design that makes the return cheaper, instead of only asking for more time: 1. Treats the social name as a requirement, and not as a detail: 1. Anyone who answers "it is reversible because there is a copy" loses 3 points.
:::

## To use on Monday: six questions
1. When we say it goes back, are we talking about the system, the money or the people?
2. What is the first record the old way will not be able to read, and can it be postponed?
3. On what day do we rehearse the return, with how much data, and how long did it take?
4. What did this change touch besides the program?
5. Until what date is the return promised, and do those who depend on us know it?
6. If we do nothing, what stops being recoverable?

If there is time for only one, choose the second. It is the least asked, and it tends to yield two weeks of clean return for a day of work. That yield is the lesson's estimate: measure your own.

::: experimento Rehearse a small return
Choose your team's latest schema change. On a copy, apply the way out, write ten records through the new program and try the way back. Note three numbers: how long it took, how many records changed and how many people you had to call. Repeat with a change from six months ago. If the second fails, you have repeated, on a small scale, what the dissertation from UFRN found in a real company.
:::

## A small and feasible piece of research
**Question.** Are teams right when they classify a change as reversible?

**Method.** In a repository with schema changes, choose 60 of them by lot. Ask three people, separately, to mark each one as "returns with no loss", "returns with loss" or "does not return". Then run the way out, ten new writes and the way back, on a copy, and compare the contents.

**Measure.** The proportion of right answers by kind of change, the agreement among the three people and the number of returns that the change file itself claimed to exist and that failed.

**Threats.** Open projects may have plainer changes than a company's. The ten writes you choose decide whether a record with no pair appears; publish them. People who classify knowing it is a test pay more attention than on an ordinary day.

**What could be concluded.** If most errors fall in "returns with no loss" that in fact loses something, the list of the seven changes that confuse, in the part "Line by line", deserves to be a mandatory check. If errors are few and scattered, the list is dead weight, and this lesson should say so.

# lembrar
## What is firm and what is still discussed
**Proved, within the hypotheses.** A return with no loss exists when the change does not confuse contents and for as long as use has not created anything outside the old format. The return ticket has a minimum size. The order of the steps has an optimal rule when the steps are free. The window has a ceiling.

**Reported by those who operate.** Defects appear hours or days after the release. Data problems may take weeks. The return that was never rehearsed fails on the day it is needed. These are accounts by large technology companies and regulators. Scale, money and culture are very different in a team of six.

**Measured in the laboratory.** People want to be able to go back and, in several studies, like less what they choose that way. None of those studies measured a team's decision.

**Expert opinion.** That separating one-way from two-way doors improves an organisation's decisions.

## Three open discussions
**Should the way back be automatic in the database?** The Dresden prototype shows that a way out and a way back can be given to a family of changes, with proof [@herrmann2017]. What remains to be known is how much of it survives a real database, with programs nobody can alter. *How to investigate:* take the public history of changes of ten open systems, count how many fit the operations with a guaranteed return and measure the reading cost of the rest. *Threat:* the public history shows the changes that went well enough to stay.

**Does the record need to go back too?** When a program goes back by itself in the middle of the night, what is written about what happened? A 2026 paper studies this meeting between rollback and audit trail. It describes two mismatches: the record says the release failed and the new program is still on air; or the record says it went back and the return broke halfway [@qin2026, p. 2]. The proposal is to treat the trail as the truth and make the system agree with it again before writing the end of the story. In the authors' tests, with induced failures, that design kept record and reality in agreement in 600 of 600 attempts; the design it was compared with, in 200 of 600 [@qin2026, p. 1]. It is a preprint, on their own system, and the authors leave evaluation on large fleets for later. For banks the question is immediate: a return that goes missing from the record is a return the audit will find for itself.

**Who decides that it is reversible?** We did not find, in this search, work that observes who gains and who loses when a choice receives that label. *How to investigate:* follow the decisions of three teams for six months, note who declared the reversibility, who would carry out the return and who would suffer the error, and see how many promised returns took place. *Threat:* the presence of a researcher changes how careful the teams are.

## What would change this lesson's advice
- If studies showed that making the way back cheaper leads teams to decide worse, through overconfidence, the emphasis would return to comparing before choosing. The hypothesis is plausible, and the GitLab table is a warning in that direction.
- If ordinary databases came to offer a way out and a way back with a guarantee, half of the part "Line by line" would become history.
- If the law changes the period or the manner of erasing personal data, the window sum changes on the same day.

## If you keep four sentences
1. "Can we go back?" asks about the system, the money and the people; answer all three.
2. The way back does not end on the day of the switch, but at the first record the old way cannot read.
3. Watching pays more than keeping, and a return with no rehearsal is a hope.
4. Do not accept the kind of door: ask how much it costs to change it.
