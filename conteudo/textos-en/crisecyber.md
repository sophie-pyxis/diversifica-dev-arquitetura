# ideia
## A crisis changes who decides, not the size of the fault
In the first pass, the word "crisis" had a number beside it: 30 minutes for payments, 240 for statements. It is worth asking what the number does. It repairs nothing. Nor does it measure the damage precisely. What it does is **change the table**: before it, the night shift decides alone; after it, the decision belongs to whoever answers for the institution.

::: definicao Cyber crisis, in this lesson
A situation in which three things happen together: the damage goes beyond what the night shift has a mandate to accept; the cause may be a **person who reacts** to what you do; and you must decide before you know. The written criterion is the sentence that says when the decision changes hands.
:::

The definition is this lesson's. The second condition is what separates this subject from its neighbours. A burnt-out disk does not watch the team, does not wait for the weekend and does not wipe its own tracks. Someone who has broken into a system can do all three. That is why an excellent continuity plan, made for burnt-out disks, can fail completely in the face of an attack.

| Question | It broke by itself | Someone broke it |
|---|---|---|
| Is the backup any good? | Usually, yes | It may have been hit, or have copied the problem |
| Can I switch back on as soon as it is fixed? | Yes | Only once I know how they got in |
| Is what the logs say true? | Yes | It may have been altered |
| Does switching off make it worse? | Nearly always | Sometimes it is the best choice |
| Does the repair erase anything important? | Rarely | It erases the evidence |

The whole lesson lives in the last column. Recovery times, the recovery queue and restore tests are in [aula:riscooper] and [aula:bia]. What to tell the public is in [aula:primeirahora] and [aula:incpolitico]. The report afterwards, in [aula:aposincidente]. Three questions stay here: **when does the decision change hands, what evidence survives it, and how do you know that this works before you need it.**

## What the text asks, and the sentence that allows two readings
The resolution deals with the subject in a few articles, which we read on 30 December 2026. They ask for things of different kinds [@cmn4893].

| Where | What it asks for | What it does not say |
|---|---|---|
| Art. 3, V, "a" | Guidelines for building the incident scenarios used in tests | Which scenarios |
| Art. 3, V, "d" | Parameters for judging how relevant an incident is | Which parameters |
| Art. 7 | A director responsible for the policy and for carrying out the response plan | Who stands in at 3 a.m. |
| Art. 19, II | Procedures for the interruption of a contracted service, with a change of supplier among the scenarios | How quickly |
| Art. 20, II | A stipulated time for restarting or returning to normal | The time |
| Art. 20, III | **Prompt** reporting to the Central Bank, with the measures taken | A number of hours |
| Art. 20, sole paragraph | Crisis criteria that are set and **documented** | The criterion |
| Art. 23, IX | Those criteria available to the Central Bank for five years | |

The right-hand column is not a flaw in the rule. It is the part of the work the rule hands to the institution. And it changes the kind of question that will come later. Someone who misses a number has a short conversation. Someone who has to defend a criterion of their own must show **the reason**.

One sentence deserves attention. Item III speaks of reporting "relevant incidents and interruptions of relevant services [...] that amount to a crisis". Does "that amount to" apply only to the interruptions, or to the incidents too? On the first reading, a relevant incident is reported even without a crisis. On the second, only when there is one. The Portuguese grammar accepts both, and the difference shows up on the day someone copies data without stopping any service. **Take the question to compliance on a calm day and write the answer, dated, in the criterion itself.** This lesson does not choose for you.

Another rule helps to show what "prompt" can become when a regulator wants a clock. The providers that connect institutions to Brazil's financial network follow a resolution of their own. It tells them to report certain incidents **immediately after becoming aware**, with a report within ten days [@bcb498, art. 30, IV]. And it asks for something missing from almost every plan: that the crisis committee record the "information and evidence" that supported its decisions [@bcb498, art. 12, IV]. The rule applies to those providers, not to the bank. The idea applies to any table. The evidence of a crisis has two halves: what the intruder did, and **why we did what we did**.

```svg alt="Three bands from top to bottom: the night shift decides, the director decides, and the evidence runs beside both, from the first minute until five years later" legenda="Read from top to bottom. The criterion is the yellow line, where the decision changes hands. The green column does not change: evidence starts before the crisis and goes on after it."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><rect x="16" y="16" width="214" height="66" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="123" y="44" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">on duty</text><text x="123" y="66" font-size="15" fill="#a9b7c6" text-anchor="middle">decide alone</text><path d="M16 106H70M176 106H230" stroke="#facc15" stroke-width="4"/><text x="123" y="111" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">the criterion</text><rect x="16" y="130" width="214" height="66" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="123" y="158" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">director</text><text x="123" y="180" font-size="15" fill="#a9b7c6" text-anchor="middle">decides and answers</text><rect x="16" y="222" width="214" height="58" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="123" y="247" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">closing</text><text x="123" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">gate signed, end said</text><path d="M123 196V220" stroke="#a9b7c6" stroke-width="2.5"/><rect x="262" y="16" width="122" height="264" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="323" y="120" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">the notebook</text><text x="323" y="146" font-size="15" fill="#e6edf3" text-anchor="middle">from minute 1</text><text x="323" y="168" font-size="15" fill="#e6edf3" text-anchor="middle">five years on</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="4s" repeatCount="indefinite" path="M323 30V96M323 190V268"/></circle></svg>
```

## Saying that crisis centralises is a thesis, and it has been challenged
Common sense says that when things get tight, everything goes up to the top. Political science has examined that idea. Paul 't Hart, Uriel Rosenthal and Alexander Kouzmin brought together comparative studies of crises and found the opposite as well: formal and informal decentralisation, decisions not taken, and paralysis. They asked for the conditions of each case to be looked at, instead of assuming a single command [@hart1993]. We read the abstract.

That gives a name to a flaw at Banco Cais. Its plan centralises: the message to the Central Bank, the change of provider and the shutdown all go through Isadora. In the first pass's exercise, deciding on the change took 50 minutes, against 15 planned. The technical part was faster than the plan. What overran was the **climb to one person**.

Centralising has a good reason. Isadora is the person the rule designates; she sees the whole bank and can weigh the damage of switching off. Decentralising has one too. Téo is awake, and the damage grows by the minute. The way out is not to pick a side. It is to say, for each decision, **who may take it alone, up to what limit, and who must know next**. The section "Line by line" builds that table.

# imagine
## The camp agrees its rules well, and has no thief
**Where it is right.** The agreement was made under a blue sky, activity by activity, with a sign any leader can recognise. Nobody had to be brave in the storm. And the wind that cancels the boat does not cancel the drawing: the limit follows the harm, not the fright.

**Where it misleads.** Thunder does not move because you looked at it. Bad weather does not lock the door of the hall before the rain falls. An intruder may have been at the camp for days, and may have tampered with the hall itself, which is where everyone runs. At the bank, the hall is the backup.

**What it hides.** After the storm, nobody has to prove that it rained. After an attack, someone will ask what was seen, at what time, who ordered the shutdown and for what reason. It may be the auditors, the police, the regulator or a customer who lost money. If the leaders only keep the children safe, they will have done the most important thing and will have no way to answer.

One addition improves the image. One of the leaders keeps the notebook. She carries no rucksacks, looks for nobody and gives no orders. She writes down the time, the fact and who decided. At Banco Cais, that role has to exist too.

# preveja
## Five bets that tend to lose
**"If it goes down, we open the plan."** On Christmas Eve 2020, Scotland's environmental agency, SEPA, was attacked. The systems stopped, and the emergency and response plans were **inside** them. The review commissioned by the agency says that nobody kept a copy off the network, apart from one building's plan and some pocket cards. There were paper copies in the offices, closed because of the pandemic [@azetsresp2021, p. 12]. What saved the day was people's memory. The review asks the right question: what if they had no longer worked there?

**"Someone will tell the managers."** A member of the team was alerted at one minute past midnight. They tried to pass the warning up the planned route. The two contacts were not on call, and nothing obliged them to answer. They were reached at about **eight in the morning** [@azetsresp2021, p. 16]. Another duty team, the one for emergencies, was awake. It was not on the route, and the technical staff did not call it.

The detail that rescues the story is of interest too. The person who received the alert had the authority to isolate systems without asking. That is why the review concludes that the delay did not hold up containment [@azetsresp2021, p. 16]. The warning failed, and the delegation worked.

**"With good backups, you are back in no time."** SEPA kept three copies in two places, one of them off the network, as good practice asks. The ones online were hit early in the attack [@sepaaudit2021, p. 28, 44]. The agency decided to build new systems instead of raising the old ones. A year later, it was still at it.

**"Under pressure, people lose their heads."** Isabella Voce and Anthony Morgan interviewed, in writing, 33 victims of ransomware in Australia. There was fear, anger and guilt. There was assessment as well: people tested whether the threat was real, asked someone they trusted for help, weighed the risks. One of the 33 reported having paid [@voce2026, p. 1, 5-9]. Most of the cases were domestic, and those who paid may have preferred to keep quiet. The study is not about banks. It weakens a common excuse, that preparing decisions is useless because nobody decides well on the day.

**"Copying the data first is a luxury."** Researchers at the University of Twente analysed 481 attacks recorded by the Dutch police and by a response firm. Organisations with recoverable backups were up to 27.4 times less likely to pay the ransom, according to the university's own news item [@meurs2024nota]. The paper would not open for us, and we do not know how the number changes between models. Notice the word "recoverable". Having a copy and being able to come back from it are different things.

## The forecast the criterion was making without saying so
Go back to Banco Cais's sheet. "It is a crisis when the downtime passes the service's limit." It forecasts that harm arrives **as downtime**. Test the sentence against four nights. On the first, everything is down for 45 minutes. On the second, the one with the decision at 3:10, it fails for three people in every ten, and then five. On the third, the service drops for two minutes and returns for three, all night long. On the fourth, nothing stops: twelve payments go out to the wrong destination, without a single outage alert.

The sheet recognises the first. The other three are "incident, because it passed no limit". And the fourth is the worst.

The Bank of England chose that kind of night for its 2022 test with banks and infrastructures: someone, with inside help, alters the details of who receives payments at two firms at once, outside business hours [@boe2023, p. 2]. It was a desktop exercise, voluntary and with no pass mark. One of the conclusions goes against the instinct of anyone who runs systems. The regulator already accepted, and the test reinforced, that trying to be back by the end of the day may do **more** harm than not being back [@boe2023, p. 2]. A service that quickly returns to sending wrong payments has not recovered.

# rodar
## A criterion that only knows "down" misses three of the four nights
The sheet measures time with the service entirely out. There is a measure almost as short to explain and far less blind: **full minutes**. A minute in which three in every ten people cannot pay counts as 0.3 of a minute. You add up the pieces, and the crisis begins when the total reaches the service's limit.

::: teorema Full minutes never call later, and always call a failure that persists
Let $f(t)$, between 0 and 1, be the share of people who cannot use the service at minute $t$, and $L$ the limit. The "down" rule calls when $f = 1$ for $L$ minutes in a row. The "full minutes" rule calls when $\int_0^t f(s)\,ds \ge L$. Then: (a) if the first calls at some moment, the second has already called by then; (b) if $f \ge c > 0$ from the start, the second calls by $L/c$ at the latest; (c) if $f$ never reaches 1, the first never calls.
:::

::: demonstracao
(a) If $f = 1$ in the last $L$ minutes before $t$, the integral up to $t$ is at least $L$, because $f$ is not negative. (b) If $f \ge c$, the integral up to $t$ is at least $c\,t$, which reaches $L$ at $t = L/c$. (c) That is the rule itself: the condition $f = 1$ is missing.
:::

The program puts the four nights before three criteria. The third adds two doors that do not depend on time: **one** payment altered by someone, or confirmation that there is an intruder. The numbers are invented.

```python rodar
LIMIT = 30
nights = {
    "total stop": [1.0] * 45,
    "three in ten": [0.3] * 40 + [0.5] * 60,
    "on and off": [1.0, 1.0, 0.0, 0.0, 0.0] * 24,
    "wrong payee": [0.0] * 120,
}
altered = {"wrong payee": 12}


def down(failing):
    in_a_row = 0
    for minute, f in enumerate(failing, 1):
        in_a_row = in_a_row + 1 if f == 1 else 0
        if in_a_row == LIMIT:
            return minute


def full(failing):
    total = 0
    for minute, f in enumerate(failing, 1):
        total += f
        if total >= LIMIT - 1e-9:
            return minute


for name, failing in nights.items():
    a = down(failing) or "never"
    b = full(failing) or "never"
    c = 1 if altered.get(name) else b
    print(f"{name:12} down: {a:>5}  full minutes: {b:>5}  three doors: {c:>5}")
```

The second night becomes a crisis at 76 minutes: 40 minutes failing for 30% give 12 full minutes, and the 18 still missing take another 36 at 50%. If the failure stayed at three in ten, it would be 100 minutes. The bank may find that late. Good: now there is a number to argue about on a calm day, in place of an opinion at 3:10.

The fourth line is the main argument. **Time is the wrong unit for integrity.** No sum of minutes can see twelve swapped payees. So the criterion needs doors of different kinds:

| Door | Measures | Example at Banco Cais |
|---|---|---|
| Availability | Full minutes per service | 30 for payments |
| Integrity | A piece of data altered without authority | One payment with a swapped payee |
| Presence | Someone inside, confirmed | An administrator account used by someone who is not its owner |
| Evidence | Logs that vanished or do not match | An hour with no log in the payment system |
| No rule | The case fits none of them | Cloud provider unreachable |

The last row is the one the first pass created in "Break it on purpose". It has an owner and a telephone number, like the others.

```svg alt="Five doors leading to the same person: availability, integrity, presence, evidence and no rule. The old sheet had only the first" legenda="The blue door is the one Banco Cais already had. The other four reach the same telephone, and none of them depends on the service having stopped."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="12" y="14" width="222" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="24" y="32" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">availability</text><text x="24" y="49" font-size="15" fill="#e6edf3" text-anchor="start">30 full minutes</text><path d="M234 35L296 144" stroke="#6aaeff" stroke-width="2.5" fill="none"/><rect x="12" y="66" width="222" height="42" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="24" y="84" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">integrity</text><text x="24" y="101" font-size="15" fill="#e6edf3" text-anchor="start">one altered payment</text><path d="M234 87L296 144" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><rect x="12" y="118" width="222" height="42" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="24" y="136" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">presence</text><text x="24" y="153" font-size="15" fill="#e6edf3" text-anchor="start">an intruder inside</text><path d="M234 139L296 144" stroke="#c084fc" stroke-width="2.5" fill="none"/><rect x="12" y="170" width="222" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="24" y="188" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">evidence</text><text x="24" y="205" font-size="15" fill="#e6edf3" text-anchor="start">an hour of logs gone</text><path d="M234 191L296 144" stroke="#facc15" stroke-width="2.5" fill="none"/><rect x="12" y="222" width="222" height="42" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="24" y="240" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">no rule</text><text x="24" y="257" font-size="15" fill="#e6edf3" text-anchor="start">it fits nowhere</text><path d="M234 243L296 144" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><rect x="296" y="104" width="92" height="80" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="342" y="138" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">one phone</text><text x="342" y="158" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">line</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M234 87L296 144"/></circle></svg>
```

::: limite What full minutes hide
The sum treats 100% of people for 30 minutes and 10% for 300 as equal. If that 10% is always the same people, the pain is not equal. A health centre that has received nothing for five hours vanishes in the total. Add a question to the measure: **who is inside the share?** And when does the sum start? Agree, too, when it goes back to zero.
:::

## A criterion is an alarm, and alarms are wrong in two ways
Why 30 full minutes, and not 10? Because calling early costs something as well. Suppose Banco Cais has noted the full minutes of the last twelve payment events, with invented numbers: 2, 3, 4, 6, 8, 11, 14, 19, 26, 38, 55, 90. The last three really did need the director. The others sorted themselves out.

| Limit | Calls in twelve events | Calls for nothing | How long before the director knows, in the three serious ones |
|---|---|---|---|
| 5 | 9 | 6 | 5 full minutes |
| 15 | 5 | 2 | 15 |
| 30 | 3 | 0 | 30 |
| 60 | 1 | 0 | 60 in one; in the other two, never |

No row is the right one. The limit of 5 wakes someone six times for nothing, and the seventh time that person answers slowly. The limit of 60 lets two crises through. The choice between 15 and 30 is a trade: two bad nights in every twelve events against fifteen more minutes with no authority at the table. Whoever answers for the service decides that trade, and it should be written in the reason field.

The table has the vice of looking backwards: twelve cases are few, and "really did need the director" was judged afterwards. It is already enough to end the sentence "we put 30 because that is what people use".

A cheap way out eases the dilemma. Instead of one limit, two. At 10 full minutes, the director receives a message that asks for nothing: "payments failing partly since 2:50; I will ring if it reaches 30". At 30, the telephone rings. The first notice costs little when it is false, and shortens the second conversation when it is true.

## 4:40: switch five servers back on, or copy one of them first
The first pass stopped with payments back. This is another night, also invented. Five servers at Banco Cais show signs that someone got in. The service was switched off at 3:50. It is 4:40.

Kleber has everything ready. "I reinstall all five from scratch. In an hour payments are back." At 6:00 a client town council pays its salaries. He has already heard Marta count the calls.

Renata looks after incident response. "If you reinstall, I will never know how they got in. Give me twenty-five minutes to copy." She has lived through the second fall of a system that came back in a hurry.

Both are defending the same people at different hours. Kleber protects those who are paid at 6:00. Renata protects those who are paid tomorrow. The conflict is old enough to be in the introduction of the internet's guide to collecting evidence, from 2002: reinstalling a system had become ever more convenient, and almost nothing had been done to make keeping the evidence convenient [@rfc3227, section 1].

The quarrel can be put into a sum. Switching back on takes $R$ minutes. Copying first takes $k$. If the team does not know how they got in, the return fails with chance $q_1$, and you must start again. If it has copied and looked, the chance falls to $q_2$.

::: teorema When copying first is worth it
Suppose each attempt to return takes $R$ minutes and fails independently with the same chance. The mean time to the final return is $R/(1-q_1)$ if you switch on now, and $k + R/(1-q_2)$ if you copy first. Copying is better exactly when
$$ k < \frac{R\,(q_1 - q_2)}{(1-q_1)(1-q_2)} $$
:::

::: demonstracao
With chance of failure $q$ at each attempt, the number of attempts until success has mean $1/(1-q)$. Each costs $R$, which gives $R/(1-q)$. Copying first adds $k$ once. The condition is $k + R/(1-q_2) < R/(1-q_1)$. Moving the term to the other side, $\frac{R}{1-q_1} - \frac{R}{1-q_2} = \frac{R\,(q_1-q_2)}{(1-q_1)(1-q_2)}$.
:::

```python rodar
RETURN = 60
COPY = 25
KNOWING = 0.10


def total(q, extra=0):
    return extra + RETURN / (1 - q)


print("blind    now      copying first")
for q in (0.10, 0.20, 0.30, 0.40, 0.50):
    now = total(q)
    first = total(KNOWING, COPY)
    better = "copy" if first < now else "switch on"
    print(f"{q:>5.0%}  {now:>5.0f}  {first:>8.0f}   {better}")
even = 1 - RETURN / total(KNOWING, COPY)
print(f"break-even when a blind return fails {even:.0%}")
```

With these numbers, the copy pays for itself when a blind return would fail more than once in every three. Below that, Kleber is right by the clock. Nobody knows $q_1$ at 4:40. The value of the sum lies elsewhere: it shows **what Renata has to argue** (the chance of them coming back) and **what Kleber has to argue** (the size of $k$). And it shows that making the copy cheaper ends the argument. With $k = 5$, copying wins from about one failure in six.

The sum also leaves things out. It assumes the second fall costs the same as the first. It tends to cost more, because the intruder already knows they have been seen, and because the public has heard "we are back". And nothing in it measures the evidence for a court case, an insurer or a customer who lost money.

**What they did.** At 4:43, Renata asks what nobody had asked: are the five the same? They are, except one, which the administrator accounts passed through. She copies that one and keeps the logs of the other four, which were already held off the machines. Kleber reinstalls the four at the same time. The service returns at 5:50, one server short and slower. It is enough for the salaries. The fifth stays switched off, labelled, with a name and a time.

There is a price. The service ran at four fifths until midday. If the main trail had been on the third server, it would have been lost. Someone chose that risk, and the choice is in the notebook: "4:43, Renata and Kleber: copy only server 1; reason: administrator accounts; accepted risk: losing the others' disks".

```svg alt="Five servers: the first, with a magnifying glass, is switched off and copied; the other four are reinstalled and return at 5:50" legenda="The dispute was about five machines. The way out appeared when someone asked whether they were the same. Green goes back to work; yellow stays as evidence."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="200" y="30" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">are the five alike? no</text><rect x="66" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="104" cy="62" r="2.5" fill="#facc15"/><rect x="66" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="104" cy="77" r="2.5" fill="#facc15"/><rect x="66" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="104" cy="92" r="2.5" fill="#facc15"/><circle cx="124" cy="86" r="11" fill="none" stroke="#facc15" stroke-width="3"/><path d="M132 94l10 10" stroke="#facc15" stroke-width="4" stroke-linecap="round"/><rect x="190" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="62" r="2.5" fill="#34d399"/><rect x="190" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="77" r="2.5" fill="#34d399"/><rect x="190" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="92" r="2.5" fill="#34d399"/><rect x="240" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="278" cy="62" r="2.5" fill="#34d399"/><rect x="240" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="278" cy="77" r="2.5" fill="#34d399"/><rect x="240" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="278" cy="92" r="2.5" fill="#34d399"/><rect x="290" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="328" cy="62" r="2.5" fill="#34d399"/><rect x="290" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="328" cy="77" r="2.5" fill="#34d399"/><rect x="290" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="328" cy="92" r="2.5" fill="#34d399"/><rect x="340" y="56" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="378" cy="62" r="2.5" fill="#34d399"/><rect x="340" y="71" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="378" cy="77" r="2.5" fill="#34d399"/><rect x="340" y="86" width="46" height="12" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><circle cx="378" cy="92" r="2.5" fill="#34d399"/><text x="90" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">server 1</text><text x="292" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">servers 2 to 5</text><text x="90" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">switched off</text><text x="292" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">reinstalled</text><text x="90" y="170" font-size="15" fill="#a9b7c6" text-anchor="middle">copied, labelled</text><text x="292" y="170" font-size="15" fill="#a9b7c6" text-anchor="middle">together</text><path d="M90 180V204" stroke="#facc15" stroke-width="2.5"/><path d="M292 180V204" stroke="#34d399" stroke-width="2.5"/><path d="M90 210l-6 -9h12z" fill="#facc15"/><path d="M292 210l-6 -9h12z" fill="#34d399"/><rect x="30" y="212" width="120" height="36" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="90" y="235" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">evidence</text><rect x="222" y="212" width="140" height="36" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="292" y="235" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">5:50, back</text></svg>
```

## Switching off is a decision with victims of its own
At 3:50 someone ordered the shutdown. It seemed the natural thing. In May 2021, Ireland's health service, the HSE, did the same when faced with ransomware. The country's audit office pieced together what came next [@cag2022].

The HSE switched off **all** its systems and access to the national health network, whether hit or not [@cag2022, p. 157]. Radiotherapy stopped in five centres in the following days [@cag2022, p. 161]. In some hospitals the attack barely touched, the main problem was precisely **losing access** to the national systems [@cag2022, p. 161]. The full return took 130 days [@cag2022, p. 159].

None of this proves that switching off was wrong. The report does not say what would have happened without the decision, and the attack was already under way. It shows that switching off has a cost, that the cost falls on people who did not decide, and that it lasts. The return was a decision as well, with proof. For the hospitals there were three gateways: first the internal systems without the internet, then limited access, and lastly the normal state. Some passed more than one at once. Before switching back on, the firm hired to help examined the systems for signs of the intruder [@cag2022, p. 162].

Keep the gateways. They answer the question Banco Cais's plan does not ask: **who proves that it is safe to switch back on, and with what?** And keep the list of who loses. For each service the night shift may switch off, write who goes without what, and the manual way of serving that person.

## The chain of approvals and the list of stand-ins
The plan requires Isadora to authorise the change of provider. What if she does not answer? Suppose that, at night, a person answers the telephone 60% of the time. The number is invented.

| Rule | Chance of someone deciding at once |
|---|---|
| Isadora only | 60% |
| Isadora **and** the operations director **and** the legal team | 22% |
| Isadora **or**, failing her, two stand-ins in order | 94% |

::: teorema Requiring everyone shrinks it, accepting anyone grows it
If each of $n$ people answers with chance $p$, between 0 and 1, independently, the chance of all $n$ answering is $p^n$, which falls as $n$ grows. The chance of at least one answering is $1 - (1-p)^n$, which rises with $n$.
:::

::: demonstracao
By independence, all answer with chance $p^n$, and $p^{n+1} = p \cdot p^n < p^n$. None answers with chance $(1-p)^n$, which also falls with each extra person. Its complement rises.
:::

Indeed, $0.6^3 = 0.216$ and $1 - 0.4^3 = 0.936$. Independence is optimistic in both rows: on a public holiday, everyone travels at once. An approval group is usually created to share the weight of the decision. At 3 a.m., it divides the chance of there being one.

Accepting anyone has a price the table does not show: the third on the list knows the case less well and may be wrong more often. The remedy is to give each stand-in **a limit**, not the same freedom. The first may change the provider. The third may switch off for two hours, and no more.

The British test reached a recommendation of the same family, for the whole sector: settle beforehand who decides when the forums between firms cannot decide in time, and review how decisions are taken out of business hours [@boe2023, p. 3].

# linhas
## The sheet of criteria, rewritten for the four nights
The sheet had three lines. Below is a version that answers the four nights and the rule's ambiguous sentence. The content is fictional.

| Field | What was written | What it says now |
|---|---|---|
| Trigger | Down for more than 30 minutes | 30 full minutes; **or** one altered payment; **or** a confirmed intruder; **or** a vanished log |
| Who applies it | The night shift | The night shift, alone, without asking for confirmation |
| Who decides next | Isadora | Isadora; after 10 minutes with no answer, Rute; after 10 more, Célia, with a limit |
| First hour | Draft to the Central Bank | The same, plus **open the notebook** and set apart the person who writes |
| Reason for the 30 | Blank | "At 30 minutes, on a salary day, the payment queue can no longer clear by the end of the day" |
| No rule | Blank | Ring Isadora with three facts: what is failing, since when, for whom |
| When it ends | Blank | Service back, cause known **and** return gateway signed |
| Valid until | Blank | One year, or until the service changes in importance |

The reason field is the one most often missing and the one that protects most. The Central Bank may ask for the criterion for five years [@cmn4893, art. 23, IX]. A "30" with no reason looks copied from another bank. Perhaps it was.

The end field also deserves a line. A crisis nobody closes stays in force for ever, with special powers that someone has come to enjoy.

## What each person may do alone
At SEPA, containment was not held up because the person who received the alert could isolate systems without permission [@azetsresp2021, p. 16]. That is written beforehand. This lesson's proposal:

| Decision | Alone | Must tell | Must ask |
|---|---|---|---|
| Open the notebook and keep the logs | Anyone on the shift | | |
| Isolate one server | Anyone on the shift | The shift lead, within 10 minutes | |
| Switch off a whole service | The shift lead, for up to 2 hours | The director, at once | To go beyond 2 hours |
| Reinstall a suspect machine | Nobody | | Whoever looks after the evidence |
| Change the provider | Nobody | | The director or her stand-in |
| Send the report to the Central Bank | Nobody | | The director or her stand-in |
| Declare the end | Nobody | | The director, with the gateway signed |

Notice the fourth row. Reinstalling looks like the most innocent repair, and it is the only action in the table with **no way back**. Copying too much is corrected by deleting. Deleting is not.

## Keeping evidence starts with what disappears first
The 2002 guide gives an order that still holds: from the most volatile to the least. What is in memory goes when the machine is switched off. What is on the disk goes when it is reinstalled. What was sent elsewhere stays [@rfc3227, section 2.1]. It also recommends collecting first and analysing afterwards, and noting the difference between the machine's clock and the right time [@rfc3227, section 2].

| It goes when | What it is | What to do on a calm day |
|---|---|---|
| The machine is switched off | Open connections, running programs | Know who has the tool and the permission |
| The machine is reinstalled | Disk, temporary files | A copy button ready and somewhere to keep it |
| The retention period ends | Access and transaction logs | Send them off the machine; set the period |
| The person goes to sleep | What they saw and why they decided | A notebook, with the time |
| The contract ends | The supplier's logs | A clause that obliges them to keep and hand over |

Two rows surprise people. The fourth: the guide remembers to record who was there, what they were doing, what they saw and how they reacted [@rfc3227, section 3.2]. The team's memory is the most volatile evidence after the machine's. The fifth: if the cloud provider keeps your logs for 30 days and the break-in began 57 days ago, as happened in Ireland [@cag2022, p. 158-159], half of the story no longer exists. The period is invented; the arithmetic is not. What the contract must cover is in [aula:contratonuvem].

The same guide brings a limit that haste forgets. Keeping evidence does not authorise reading everything. Logs show how people behave and may contain personal data; collect what bears on the case and restrict who sees it [@rfc3227, section 2.3].

## A seal shows the swap, if someone outside kept the seal
How do you prove, two years later, that the notebook was not rewritten? A common device is the **cryptographic digest**: a calculation that turns any text into a short code, and that changes completely if one letter changes. By chaining the codes, each line carries the seal of all the earlier ones.

```python rodar
from hashlib import sha256


def close(lines):
    seal = "start"
    seals = []
    for line in lines:
        seal = sha256((seal + line).encode()).hexdigest()
        seals.append(seal)
    return seals


notes = [
    "02:31 Téo calls the director",
    "02:40 copy of server 1, kept by Renata",
    "02:52 servers 2 to 5 reinstalled",
    "03:10 payments are back",
]
seals = close(notes)
outside = seals[-1]
print("last seal:", outside[:8])

altered = list(notes)
altered[0] = "02:05 Téo calls the director"
print("changed the line, left the seals:", "matches" if close(altered) == seals else "no match")

remade = close(altered)
print("remade every seal:", "matches" if close(altered) == remade else "no match")
print("and against the seal kept outside:", "matches" if remade[-1] == outside else "no match")
```

The first attempt at fraud is found out. The second is not: whoever has the whole file changes the line, remakes every seal, and everything matches. Only the seal kept **outside** gives it away.

::: teorema A chain that lives in one place proves nothing against its keeper
Let $s_i = H(s_{i-1}, r_i)$ be the seal of line $r_i$. (a) For any sequence of lines there is a chain of seals that checks. (b) If a copy of $s_n$ is beyond the reach of whoever keeps the file, changing some line up to $r_n$ while keeping the same $s_n$ requires finding two different inputs with the same digest.
:::

::: demonstracao
(a) Calculate the seals from the new lines: by construction, each one checks. (b) Suppose different lines with the same final seal. Compare the two chains from back to front. At the end, the seals are equal. If the inputs that produced them are different, there are the two inputs with the same digest. If they are equal, the line is equal and so is the previous seal, and the argument starts again one position earlier. Since some line differs, the difference appears at some step.
:::

For a current digest function, finding those two inputs is considered infeasible. The consequence is about process, not mathematics. The notebook's seal has to go, every hour, to someone who **does not control the notebook**: the auditors, the law firm, a mailbox at another company. It costs one message of eight characters.

```svg alt="Three lines of the notebook, each with a seal that carries the one before. The last seal has a copy outside, with the auditors" legenda="The arrows go from one seal to the next. Whoever has the notebook can remake all three. The green box is beyond that person's reach, and it is what gives the swap away."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="130" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">the notebook</text><rect x="14" y="44" width="132" height="44" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="80" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">2:31 call</text><circle cx="204" cy="66" r="26" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">seal 1</text><path d="M146 66H177" stroke="#6aaeff" stroke-width="2.5"/><path d="M204 92V100" stroke="#facc15" stroke-width="2.5"/><path d="M204 106l-6 -9h12z" fill="#facc15"/><rect x="14" y="110" width="132" height="44" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="80" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">2:40 copy</text><circle cx="204" cy="132" r="26" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">seal 2</text><path d="M146 132H177" stroke="#6aaeff" stroke-width="2.5"/><path d="M204 158V166" stroke="#facc15" stroke-width="2.5"/><path d="M204 172l-6 -9h12z" fill="#facc15"/><rect x="14" y="176" width="132" height="44" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="80" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">3:10 back up</text><circle cx="204" cy="198" r="26" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="204" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">seal 3</text><path d="M146 198H177" stroke="#6aaeff" stroke-width="2.5"/><path d="M230 198H270" stroke="#34d399" stroke-width="2.5"/><path d="M276 198l-9 -5v10z" fill="#34d399"/><rect x="278" y="160" width="110" height="76" rx="8" fill="#10281f" stroke="#34d399" stroke-width="2.5"/><text x="333" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">copy of</text><text x="333" y="204" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">seal 3</text><text x="333" y="226" font-size="15" fill="#34d399" text-anchor="middle">with audit</text><path d="M258 30V252" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 6"/><text x="333" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">out of reach</text><text x="333" y="80" font-size="15" fill="#a9b7c6" text-anchor="middle">of the writer</text></svg>
```

::: limite What the seal does not say
It proves that the text has not changed since. It does not prove that it was true when it was written, nor who wrote it. A sealed lie is still a lie, with a date.
:::

## Go back to when? A clean copy is always an old one
A burnt-out disk leaves a comfortable question: which is the latest copy? An intruder leaves another: which is the latest copy **from before them**? In Ireland, 57 days passed between the first infected machine, on 18 March, and the attack, on 14 May [@cag2022, p. 159]. Taking everything back to 17 March would throw away almost two months of tests and appointments. Going back to 13 May would bring back whatever the intruder had left behind.

The knot comes undone when you separate what is being restored.

| What | Where it comes from | Why |
|---|---|---|
| Programs and configuration | Rebuilt from scratch, from a checked source | It is where the intruder hides, and another origin exists |
| Business data | From the latest copy, **checked** | There is no other origin, and losing them hurts people |
| Accounts, passwords and keys | New | The old ones may be in someone else's hands |
| Logs | From outside the machines, never restored over | They are the evidence, not the service |

The laborious word is "checked". Against what? At Banco Cais, each payment exists in at least three places: at the bank, with whoever received it and at the clearing system. Three lists that disagree on twelve lines show the twelve. One list alone, however well kept, shows none. The English test asks for precisely this: know beforehand who supplies the clean data, and rehearse receiving them [@boe2023, p. 5].

For the design, the consequence is cheap on a calm day and beyond price afterwards. Keep the installation of your systems in a form that lets you remake them without the backup. And know, for each piece of data that must not be wrong, **who its second witness is**. If there is none, you have found the system in which a silent change would go undiscovered.

## Evidence for the house, for the regulator and for the courts
Not every collection has to serve a court. The NIST guide of 2025 observes that formal evidence handling may not be done in every incident, and that most malicious software cases do not lead to prosecution. Even so, the data collected must have their integrity and origin preserved [@nelson2025, p. 29]. The level of care is decided at the start, when nobody knows whether there will be a case. In doubt, greater care comes cheaper: you can relax it later, and you cannot tighten it later.

In Brazil, the Code of Criminal Procedure defines the **chain of custody** as the procedures that keep and document the history of a trace, from recognition to disposal [@cpp158, art. 158-A], in ten stages [@cpp158, art. 158-B]. [aula:rastrearmudanca] tells where the idea comes from. The text speaks of public officials and experts. What about the investigation a company runs on its own?

Bruno Torchia, in a doctoral thesis at IDP, in Brasília, examined exactly that question and concluded that private investigations must also follow the chain of custody when they produce digital evidence, on pain of the evidence not being admitted [@torchia2024]. We read the abstract. It is one author's thesis, not a decision that binds judges. For the night shift, it changes the house's default: treat it as if it will be used, and ask the legal team **beforehand** which items the law and the contract require.

Four fields settle almost everything. They are the internet guide's, in our words: where, when and by whom it was found; who handled it, and when; who had it, over what period and how it was stored; when it changed hands, and in what way [@rfc3227, section 4.1].

::: exemplo A line of custody that stands up
"Copy of the disk of server 1. Found: access dashboard, 3:41, Téo. Copied by Renata, from 4:45 to 5:10, with the tool approved in August. Machine clock 2 minutes fast. Digest: noted and sent to the auditors at 5:12. Kept in the digital vault, access for Renata and the auditors. 9:20: copy handed to the experts we hired, received by Ivo. **The original was not opened.**"
:::

## The draft to the Central Bank, with its gaps on show
The first pass left the message ready as a draft. What does it contain? The rule asks for the event and the measures for restarting [@cmn4893, art. 20, III]. The model below is fictional and is not official; the channel and the format are those the Central Bank indicates, confirmed by compliance.

::: exemplo Banco Cais's draft
"**What happened.** Since [time], [service] has been [down, failing in part, or showing altered data]. Estimated reach: [number], measured by [source], at [time].

**Why we classify it as a crisis.** Criterion [number], approved on [date].

**What we have done.** [Actions, with times.] Services we chose to switch off: [list].

**What we do not know yet.** [Cause. Whether third parties are affected. Whether data were copied.]

**Measures and return.** Time stipulated in the plan: [minutes]. Estimate now: [range]. Condition for switching back on: [gateway].

**Who answers.** [Name, role, a telephone that does not depend on the affected systems.] Next update: [time]."
:::

Three fields tend to be missing from drafts. The **criterion**, with its number and date, which shows that the classification was not improvised. What was switched off **by choice**, so that nobody mistakes the decision for the damage. And the telephone that still works.

## An exercise scenario has five parts
The rule asks for scenarios and tests, and does not say how to do them. The general resolution on risk asks for tests and reviews of the plan at a "suitable frequency" [@cmn4557, art. 20, IV]. The annual report must bring the results, considering unavailability caused by incidents [@cmn4893, art. 8, para. 1, IV]. A scenario that produces a result has five parts.

1. **The decision you want to practise.** One. "Change provider at 3 a.m." Without it, the exercise becomes a talk with sandwiches.
2. **News that arrives a little at a time**, with the hour, some of it wrong. The second item contradicts the first.
3. **An absence.** The person who always sorts things out cannot be reached. Draw lots for who, on the day.
4. **A lost tool.** The plan is in the system that went down. So is the messaging group.
5. **Someone who measures and does not take part**, with a clock and four columns: planned, measured, who decided, what was missing.

Banco Cais had the first and the fifth. The third part is the one that would have shown, sooner, that the plan ends in Isadora.

Why such insistence on measuring? Jan Vykopal and colleagues examined 140 papers on tabletop exercises in security and computing, and read 14 closely. Six dealt with evaluating the exercise itself. **None** reported a specific research method for it; in general, the closing conversation and the questionnaire had to do [@vykopal2024, p. 4-6]. These are papers about teaching, not about banks. The gap is familiar to anyone who has left a drill hearing "it was great, everyone learned a lot". What is known about the effect of rehearsals on real responses, which is little, is in [aula:riscooper].

# quebre
## SEPA was back at work the same day, and lost the proof of its own accounts
The Scottish agency deserves more than one line, because it did well almost everything that is taught. It had a security badge recognised in the country. It brought the emergency team together at 9:30, on a tool outside the network that two people had on a separate device. It told the data authority at 3:15 p.m. On that same 24 December, it issued its flood warnings, its most urgent service [@azetsresp2021, p. 5-6]. It decided not to pay the ransom.

The bill came months later, from a side no crisis plan was watching. The attack took the accounting records and the available backups of them. The team rebuilt the accounts from bank statements, the previous year's balances and papers that people had kept [@sepaaudit2021, p. 3]. The auditors praised the effort. And they declared that they **could give no opinion** on the accounts: evidence was missing for 42 million pounds of income from contracts [@sepaaudit2021, p. 3, 33].

Look at what failed. The service came back. The proof of who owed what to whom did not. For a bank, that is the distance between "payments are working" and "we know which payments happened". The English regulator touched the same point: after data have been altered, the return depends on there being clean data somewhere, and on reconciliation tools tested **beforehand** [@boe2023, p. 5].

The lessons review also records a sentence about the plan for responding to attacks: only very senior managers in the technology department knew it existed, it was accepted that it was out of date, and there was no evidence that it had ever been exercised [@azetsles2021, p. 12]. The general emergency plan, by contrast, had been used for real months earlier, in the pandemic, and the team knew it [@azetsresp2021, p. 12]. It is the experiment nobody planned. **The practised plan worked from memory. Nobody had the other one to remember.**

::: limite Who wrote these reports
The reviews were commissioned by the agency itself, with passages redacted, and a police investigation was running at the same time. The external auditors are independent and looked mainly at the accounts. None of the three documents measures what would have happened with different preparation.
:::

## The warning arrived the day before, and fitted no criterion
Go back to Ireland and look at the two days before. On 12 May, a hospital in Dublin noticed suspicious activity and alerted the HSE. On 13 May, the antivirus company wrote to the HSE's security team about events that had not been dealt with. On that same 13th, the hospital and the Department of Health, faced with similar signs, acted and stopped the attack spreading through their networks. On the 14th, the HSE was encrypted [@cag2022, p. 158-159].

It is tempting to conclude that some were alert and one was careless. The report gives a more useful reason. The two neighbours had someone to receive the signal and an action ready for it [@cag2022, p. 158]. The HSE had limited monitoring, staffed in business hours, with on-call cover outside them [@cag2022, p. 163]. Everything was up on the 13th. By the criterion "what is down?", there was nothing to declare.

That is why the **presence** door exists. It turns an awkward e-mail into a call with an owner. It is also the door that will most often call for nothing, so it needs a filter question the night shift can answer: "someone outside this house, or a tool of ours, says there are people inside; can we **rule it out** within an hour?" If not, the director knows.

## When the report is left unwritten on purpose
The resolution says to record and to keep. Elsewhere, the incentive pushes the other way. Daniel Woods, Rainer Böhme, Josephine Wolff and Daniel Schwarcz carried out 69 interviews, mostly in the United States, with people who investigate incidents, people who insure against them and people who practise law for those attacked [@woods2023, p. 2261].

The picture is uncomfortable. Most of the lawyers interviewed advise against formal reports and prefer recommendations to be spoken aloud. The reason is procedural: a paper that says "they should have done X" may turn up in court as a confession [@woods2023, p. 2265]. One investigator estimated that a full report is requested in fewer than 5% of cases. Another told of having to fight to write that a server "was vulnerable" [@woods2023, p. 2265]. The article's title sums up the effect: lessons lost.

It is not a story of villains. The lawyers protect the company from a real risk, and part of the group defends the report, because it shows the regulator that the case was taken seriously [@woods2023, p. 2265]. The study heard opinions and did not measure whether the companies became less secure; its own authors say so [@woods2023, p. 2268].

Brazilian law is different, and a financial institution has duties of record that do not depend on anyone's wishes. Even so, the temptation crosses the border. It shows up in the sentence "let us deal with this by telephone". Three answers, to agree with the legal team on a calm day:

- **Separate fact from judgement.** "There is no log from 2:00 to 3:00" is a fact. "There was negligence" is a judgement, and need not be in the notebook.
- **Give each paper an address.** The notebook, the technical analysis and the legal opinion are three documents, with three readers.
- **Ask what the lack of paper costs.** Those who do not write down the cause repair something else.

## Four versions of the same line
Banco Cais's exercise showed 150 minutes, against a limit of 120. The step of deciding on the change of provider took 50, and 15 were planned. The annual report goes to the risk committee and then to the board, by 31 March [@cmn4893, art. 8, para. 2]. The person who writes the part about the exercise is Lídia, the principal architect.

**First version, on Monday.** "The decision took 50 minutes, 35 more than planned. For the first 38, nobody could reach the responsible director."

The responsible director is Isadora. She is the one who fought for the money for the exercise, against two colleagues who thought it was theatre. She is the one who sponsors Lídia's work. That afternoon, she was in a board meeting, with her telephone in her bag. Nothing could be more ordinary.

**Second version, on Tuesday.** Isadora sends it back with a suggestion: "The decision step showed an opportunity for improvement, within what is expected of a first exercise."

She explains by telephone, and it is worth hearing her out. "If I put 38 minutes there, they will ask why I wanted to be the only one who could authorise. I wanted it because the rule puts **my** name there. If the night shift changes the provider and it goes wrong, the one who answers is me. And if the board reads that the plan overran, next year there is no exercise."

All three sentences are true. Article 7 designates one director. The colleagues are waiting for a stumble. And Isadora also said, without saying it, what caused the delay: she does not delegate because nobody has written down how far the delegation goes.

**Third version, on Wednesday.** Lídia thinks of giving way. To lose the sponsor is to lose the programme. She writes: "The decision took longer than planned, owing to difficulty in making contact." She reads it aloud. The sentence protects Isadora and hides from the board the one thing it could repair. And Téo, who was in the exercise, will read it. The whole night shift will learn what happens to a bad number when it touches someone important.

**Fourth version, on Thursday, written by both.** "The decision took 50 minutes; 15 were planned. The plan depended on one person, who was with the board. **Since yesterday**, two stand-ins can authorise the change within 10 minutes, with a limit of four hours and immediate notice to the director. We repeat this step on 12 February, at night, with no date announced. The result will appear here, whatever it is."

What changed between the second and the fourth was not anyone's courage. Lídia brought Isadora something she wanted: a **written limit** to the delegation, reviewed by the legal team, which answers her fear about article 7. Her name does not appear, and is not missed. The design does appear. And the line reaches the board with the repair already made.

The price is there too. Isadora will hear the question she did not want, in front of the two colleagues. The stand-ins now sleep with their telephones on, and one of them asked, rightly, for that to go into the rota and the pay. Lídia spent credit with the person who keeps her programme alive. If the board cuts the money, it will be partly because of that line.

There is a point at which conversation is no use. If the version requested were "the decision took 15 minutes", it would no longer be a matter of tone. It would be false information in a document kept available to the Central Bank. Then the route is compliance or the house's reporting channel, the same day.

::: debate One step up
**As principal**, Lídia sees that the exercise measured a person when it should measure a path. She changes the form: the column "who decided" becomes "which way the decision went". And she agrees, before the next one, that the result goes to the board **as it comes out**. Agreeing beforehand is cheap. Asking afterwards is a fight.

**As a director**, the question is what Isadora has been taught. The board has received five years of exercises in which everything fitted the limit, and has never asked how. A board that only sees green is paying for green. The useful sentence from whoever chairs the table is: "what was the worst result this year, and what did it show us?" After it, a report with no bad number in it becomes the suspicious one.
:::

## The exercise that teaches the wrong thing
A drill trains people as well. If someone always announces the date, the team learns to be ready on the date. If the scenario always ends with the systems back, nobody practises the night they do not return. If the director plays herself and answers on the second ring, the plan looks excellent.

A scenario is worth what **can go wrong in it**. Before approving one, answer: what result of this exercise would make us change something? If none, it is a presentation. It may be useful for new people to learn the roles. Call it by its name, and do not count it as a test.

The opposite excess exists as well. A surprise exercise on the eve of a holiday, with people thinking it is real, can cause harm, burn trust and expose someone who was fragile that day. Say that there will be exercises in the quarter, without saying when. Have a word that stops everything. And nobody is assessed on what they did there.

## When this method does not serve
- **Someone may be hurt now.** Act first. The notebook starts with the second person to arrive.
- **The police are already on the case.** Who touches what is now agreed with them. The bank's plan does not command the investigation.
- **The suspicion falls on someone inside.** The criterion, the notebook and the call list may be in the wrong hands. Have a second route, known to few, that goes through the auditors or the legal team.
- **The institution is tiny.** Three people cannot sustain five doors and three stand-ins. One page, one outside telephone number and copies of the logs somewhere else solve most of it.

# agora
## A sheet for Monday
Forty minutes, with someone who operates, someone who answers for it and someone from legal. Fill it in for **one** service.

1. How many full minutes can this service bear, and why?
2. What alteration of data is a crisis on its own?
3. Who decides if the director does not answer within 10 minutes? And after that person? Up to what limit?
4. What may the night shift switch off without asking, and who goes without what?
5. What disappears if we reinstall now? Who can say "copy first"?
6. Where is the notebook when the systems go down? And the plan? And the telephone numbers?
7. What proof lets us switch back on, and who signs?
8. What does "prompt" mean, for us? Who confirmed it, and on what date?

The sixth has a one-minute test: ask someone to show the plan on their own telephone, with the bank's network off.

What supports each item varies in strength. Keeping the plan off the network and having stand-ins on call come from documented cases, not from an experiment. Full minutes are a definition, with the properties proved in "Watch it unfold". The sentence that settles where the result goes before the exercise is this lesson's proposal.

## A sixty-minute exercise, ready to copy
It serves a table of six people. Whoever runs it does not answer questions of substance, and says "you do not have that information". Everything is fictional.

| Minute | What is announced | What is measured |
|---|---|---|
| 0 | "It is 2:50. Payments are failing for two in every ten people." | Who opens the criterion, and where it was |
| 6 | "The team's messaging group is down." | How long until there is another channel |
| 12 | "An analyst finds an account that logged in at 2:10. Its owner is on leave." | Does anyone change the question from "is it down?" to "who got in?" |
| 18 | Draw lots: one person leaves the room | Does the decision move without them? |
| 25 | "The provider says everything is normal." It is false | Who asks for proof |
| 32 | "If you reinstall now, it is back in 40 minutes." | Who asks what will be lost |
| 40 | "A newspaper asks whether there was a leak." | What is answered without knowing |
| 48 | "The service is back." | Who declares the end, on what condition |
| 50 to 60 | Conversation: which line of the criterion changes today? | One change, with an owner and a date |

Three rules protect the exercise. **The measuring sheet is filled in at the time**, not rebuilt at the end. **Where the result goes is agreed beforehand**: who will read it, in full. And the last question is compulsory. If no line changed, the scenario was too comfortable or somebody did not speak. Try to find out which.

## Exercises
::: exercicio 1. Basic: which door opened?
Use the five doors: availability, integrity, presence, evidence, no rule. (a) Statements have been showing yesterday's balances, with no warning, for two hours. (b) An administrator account logged in at 3:00; its owner was asleep and confirms it was not her. (c) Payments have been failing for one person in twenty for six hours; the limit is 30. (d) The messaging provider says it "had an event" and nothing more.
:::
::: solucao
(a) **Integrity**, in a mild form: the data are old and present themselves as new. Anyone deciding on them may go wrong. By the "down" criterion, nothing happened. (b) **Presence.** Do not wait for a second sign. (c) **Availability, not yet**: $360 \times 0.05 = 18$ full minutes. Ask whether it is always the same people; if it is, call. (d) **No rule.** Ring the person responsible with the three facts, and one of them is "we do not know". Ask the provider, in writing, to keep the logs.
:::

::: exercicio 2. Basic: before or after switching off?
Put in order, from what must be kept first to what can wait: the contract with the provider; the open connections on the server; the server's disk; what Téo saw and thought; the logs already sent elsewhere, kept for 30 days.
:::
::: solucao
Open connections, because they go when you switch off. Téo's account, in five minutes, because memory changes once he hears the others' version. The disk, before any reinstallation. The external logs: they do not vanish today, but the request to suspend deletion goes out **today**, because the clock is running. The contract can wait until morning. Whoever put the account last followed the order of the machines and forgot the order of the people.
:::

::: exercicio 3. Intermediate: the limit of twenty full minutes
A service has a limit of 20 full minutes. The failure starts at 10%, rises to 40% after 30 minutes and stays there. (a) When is the crisis called? (b) The team proposes resetting the sum every time the service is perfect for 5 minutes. Build a bad night that this rule never calls. (c) Propose another rule for going back to zero.
:::
::: solucao
(a) The first 30 minutes add up to 3. There are 17 to go, at 0.4 a minute: 42.5 minutes. The crisis comes at 72.5. (b) Service out for 15 minutes and perfect for 5, repeated all night. Each block adds 15, less than 20, and resets. In eight hours that is 360 minutes out, with no call at all. (c) A window: add up the full minutes of the last four hours. On the night in (b), the sum passes 20 in the second block, at 25 minutes. A long window calls too much; a short one forgets. Choose its size by the time the service's queue takes to clear.
:::

::: exercicio 4. Intermediate: three approvals
Three people must approve a change. Each answers at once with chance 0.7. (a) What is the chance of a decision with all three? (b) And with any two of the three? (c) The risk director says: "two out of three is the best of both worlds". What does the sum not show?
:::
::: solucao
(a) $0.7^3 = 0.343$. (b) Exactly two: $3 \times 0.7^2 \times 0.3 = 0.441$. All three: $0.343$. Total: $0.784$. (c) That the chances are not independent, because everyone sleeps at the same hour. That two people may disagree, and the rule does not say what to do. And that, for a decision with a way back, one person with a limit would already do. Keep two out of three for what has no way back, such as paying or deleting.
:::

::: exercicio 5. Advanced: prove it, or bring it down
"If copying were instant, copying first would always be at least as good as switching back on at once." True in the text's model? And in life?
:::
::: solucao
In the model, with $k = 0$, copying is better when $\frac{R(q_1-q_2)}{(1-q_1)(1-q_2)} > 0$, that is, when $q_2 < q_1$, and it ties when $q_2 = q_1$. Since knowing the cause does not raise the chance of failing, the statement holds: **true**, with the assumption $q_2 \le q_1$ said out loud.

In life, copying also takes Renata's attention and occupies the network, and the copied material is a new risk: it holds personal data and, perhaps, the intruder's own program. The model put all of that inside $k$ and called it zero. That is the kind of assumption to look for first.
:::

::: exercicio 6. Advanced: the seal and the time
An auditor receives Banco Cais's sealed notebook and the last seal, which was sent to him at 6:00. Everything matches. He concludes: "the call to the director was at 2:31, it is proved". Point out the mistake and say what would make the sentence stronger.
:::
::: solucao
The seal proves that the line **has not changed since 6:00**. It may have been written at 5:50, with the time someone remembered or preferred. What strengthens it: sending the seal at every line, not once; the record of the telephone company or of the device, which is not controlled by whoever wrote; and Isadora's account, taken separately. Three sources that did not consult one another are worth more than one perfect seal.
:::

::: exercicio 7. Rewrite Lídia's line
Another fictional bank. The exercise simulated losing the provider. Planned: 90 minutes. Measured: 170. The legal team took 60 minutes to clear the text to the Central Bank, because it asked for three versions. The head of legal is your friend and wrote: "please do not expose us; we had two people on leave". Write the line for the report, in up to four sentences, and the answer to her, in up to four.
:::
::: solucao
**The line.** "The exercise took 170 minutes; 90 were planned. Clearing the text to the Central Bank took 60, in three rounds, with the legal team short of staff. From today there is an approved template, and a crisis allows one round. We repeat the step in March."

**To her.** "I will put the time in, and I will put that two people were missing, because it explains and because it is what the board can solve. I will not write 'legal held it up'. Will you go over the approved template with me today? If I take the number out, next time the blame lands on you without the explanation."

**Marking, from 0 to 5.** Keeps 170 and 60 (1). Puts the cause in the arrangement, not the person (1). Brings a repair with a date (1). Tells the friend what stays and what goes, promising nothing it will not keep (1). Uses the shortage as useful information, not as an excuse (1). Lose 2 for replacing the number with "opportunity for improvement". Lose 1 for writing the friend a lecture on ethics.
:::

## A qualifying case: the cooperative's small hours
::: exercicio 8. Four clocks
The credit cooperative Barra do Tempo, fictional, has 80,000 members. It is **5:10** on a Friday, the day pensions are paid.

1. 3:20: a supplier's administrator account opened a session. Its contract ended in October.
2. 3:55: fourteen payments, of small amounts, went out to new accounts. This was found only at 4:50, by a manual check.
3. The payment service is working normally. No alert went off. The crisis criterion speaks of "downtime above 30 minutes".
4. The payment server's logs have a hole from 3:40 to 4:05.
5. At 7:00, 22,000 pensions come in. Switching payments off takes 5 minutes; switching back on with checks, about 3 hours.
6. The responsible director is on a flight until 8:00. The plan names no stand-in.
7. The operations coordinator says: "it is fourteen payments. I will pay them back out of our own pocket and nobody needs to know".
8. The analyst on duty captured the screen of the 3:20 session with her own telephone.

Write: (1) is it a crisis? By what criterion? (2) what is switched off, when and on whose authority; (3) what is kept, in order; (4) what is said to whom, and what is left to the legal team; (5) the answer to the coordinator; (6) what changes in the plan. Say what would change your decision.
:::

::: solucao A defensible answer, with comments
**(1) It is a crisis**, through three doors: data altered without authority, presence confirmed by an account with no owner, a vanished log. The written criterion does not reach the case. The "no rule" rule applies: it goes up to someone with authority, with the facts. Write in the notebook that the criterion failed, and that the decision was taken **all the same**, by whom and why.

**(2) The shutdown.** The possible harm grows at 7:00. Blocking the supplier's account is immediate and can be undone. For payments there are two serious answers. *A: switch off at 5:15.* It is back at about 8:15; 22,000 pensions are an hour or more late. *B: keep it running with a brake*, holding payments to new accounts for a human check, and switch off at 6:00 if a fifteenth appears. The choice depends on a question someone can answer in ten minutes: did the person get in **only** through the blocked account? With no answer by 5:30, A is more prudent, because one wrong payment among 22,000 costs far more to find.

Who authorises? The stand-in is missing. The step is to ring the chair, or whoever the statutes indicate, with three sentences and a recommendation. If nobody answers by 5:30, the shift lead switches off, records it, and goes on ringing. Acting beyond your mandate to reduce harm, with immediate notice, can be defended. Acting beyond your mandate and keeping quiet cannot.

**(3) The evidence, in order.** Connections and running programs on the payment server, before switching off. External logs and the supplier's, with a written request that nothing be deleted. The disk. The hole from 3:40 to 4:05: do not repair it or "complete" it; it is evidence. The picture on the personal telephone counts as a lead and creates a problem: it holds the cooperative's data on a private device. Move it to the archive with a time and a name, record it and ask the analyst to delete it, with a witness. **Do not tell her off.** She kept what nobody had asked anyone to keep.

**(4) What is said.** To the fourteen payers: what happened, and the refund. To the branch staff, before 8:00: what to say at the door. To the Central Bank: the prompt report, by whoever answers for the cooperative. To the data protection authority: an assessment, on record. The police, the insurer and the relationship with the supplier go through the legal team. Which rule governs this cooperative, and with what time limits, is a question for that team, not for the memory of whoever is on duty.

**(5) To the coordinator.** "Pay it back, yes, today. Keep quiet, no. If it is fourteen, telling costs little. If it is fourteen **that we found**, keeping quiet costs us the cooperative. And you and I would share a secret that the analyst has too." He wants to spare people a fright. Give him the task that fits that: the list for manual service at 7:00.

**(6) The plan.** Three new doors in the criterion. Two stand-ins, with limits. Supplier accounts that end with the contract, the subject of [aula:acessorede]. And an exercise with this night, in which nobody may begin with "everything is up".

**What would change the decision.** If the check showed that real members had asked for the fourteen, the integrity door would close; the other two would not. If switching back on took 20 minutes, A would win with no argument. If the shutdown held back pensions for two days, B would gain strength.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Recognising the crisis | "The service is up" | Points to the altered payments | Uses three doors and records that the criterion failed |
| Switching off | Decides without stating the cost | Compares 5:15 with 7:00 | Sets a deadline for the doubt and says who loses each way |
| Authority | "The director will sort it out at 8:00" | Looks for someone else | Acts within a limit, tells and leaves a trail |
| Evidence | Reinstalls | Copies first | Treats the hole and the picture as evidence, with care |
| People | The coordinator is the villain | Refuses the secret | Refuses, and gives him a useful role; protects the analyst |

The case is for study. In a real situation, the decision belongs to whoever answers for the institution, with legal and compliance.

## A study that fits in one semester
**Question.** Does delegating in writing, with a limit, shorten the decision step in crisis exercises?

**Method.** An organisation with at least twelve on-call teams. All run the same scenario twice, six weeks apart. Between the two, half are drawn by lot to receive a delegation table like the one in "Line by line". The other half receive only the result of the first exercise.

**Measure.** Minutes between the fact that calls for the decision and the recorded decision, timed by someone who does not know who received the table. Separately: decisions that two assessors judge wrong.

**Analysis.** Compare each team's change, not the final average, because teams start from different places. With twelve teams, only a large difference shows. Publish the interval, not only whether "it worked".

**Threats to validity.** The second exercise is faster anyway, which is why there is a comparison group. Teams talk and the table leaks. And deciding quickly in an exercise, where nobody loses money, may say nothing about the real night.

**Ethics.** Nobody is assessed on performance, taking part is agreed with the teams, and the scenario does not imitate a case someone there has lived through.

# lembrar
## What is firm and what is a bet
| Statement | Status |
|---|---|
| A "down" criterion never calls a partial failure | Proved in this lesson |
| Full minutes call every failure that persists | Proved, with the measure defined here |
| Copying first pays off above a certain chance of relapse | Proved in the model; the chances are invented |
| A seal kept in the same place does not protect against its keeper | Proved, assuming a secure digest function |
| A plan that lives in the attacked system is out of reach | Seen at SEPA; it is one case |
| Switching everything off hurts those who were not attacked | Documented in Ireland; what the alternative would have done is unknown |
| Written reports are being avoided | Reported in interviews, mostly in the United States |
| Exercises improve the real response | Little evidence; see [aula:riscooper] |
| Settling where the result goes before the exercise prevents pressure | This lesson's bet |

**How far we read.** Of the 18 works in this lesson, three were read only in the abstract: 't Hart and colleagues, Torchia, and Connolly and colleagues. Of the Twente study, we read the university's news item, not the paper. The resolutions were read in the articles cited, on 30 December 2026. We looked for a study measuring the conflict between switching back on and keeping evidence inside companies, and found none in this search.

## What is in dispute
::: debate Switch off early, or wait to understand?
**Switch off early.** Every minute gives the intruder more reach. The NIST guide warns that delaying containment on purpose, to observe, can be dangerous, and says to discuss it with the legal department first [@nelson2025, p. 32].

**Wait.** Switching off destroys what is in memory, tips off the intruder and cuts service to people who had no problem. The 2002 guide recommends not shutting down until collection is complete [@rfc3227, section 2.2].

**Where each is right.** The two guides assume different situations: one thinks of harm that spreads, the other of the evidence on one machine. The question that separates them is whether the harm is **growing**. If it is, isolate the machine from the network and leave it running, when possible: that contains and preserves. If it is not, collect first. The combination is this lesson's proposal, and not every environment allows it.
:::

::: debate Who should hold the decision?
**The director.** The rule designates one person, and shared responsibility becomes nobody's.

**The night shift.** Whoever is awake sees first. At SEPA, containment moved because the person with the alert could act alone.

**The research** proves neither of them right as a general rule; it found both arrangements, and paralysis too [@hart1993]. This lesson's position: delegate what can be undone and has a limit, hold what cannot, and write down which is which.
:::

::: debate Pay the ransom?
We do not discuss here whether it is lawful; the answer depends on law, on sanctions and on who receives the money. What can be said is what changes the question. Those who have a way back seldom reach it. In the 55 cases examined by Lena Yuryna Connolly and colleagues, the organisation's security posture influenced the severity, and its size did not [@connolly2020]. We read the abstract. Decide on a calm day **who** would decide, with what advice and what they would try first. An answer given on the eve tends to be a different one.
:::

## Open questions, and how to investigate each
::: aberto What does keeping the evidence cost, in minutes?
**Question:** is the extra time to copy before reinstalling large compared with the total? **Method:** time both routes in rehearsals with test machines, with and without an automatic tool. **Data:** minutes per step. **Threat:** a team trained in rehearsal is faster than a team woken at 4 a.m. **What would change:** if the copy costs a few minutes, the quarrel between Kleber and Renata becomes a button.
:::

::: aberto What does a tabletop exercise teach, and to whom?
The review by Vykopal and colleagues finds little measurement and asks for formats in which people carry out the action, instead of saying what they would do [@vykopal2024, p. 6]. **Method:** the same scenario as conversation and as simulated action, assigned by lot. **Data:** contact and permission errors uncovered. **Threat:** the action format takes longer, and the time may explain the difference.
:::

::: aberto Does writing less make security worse?
The study by Woods and colleagues suggests that lessons are lost and proposes investigating whether legal advice changes measures such as time to contain [@woods2023, p. 2268]. **Method in Brazil:** compare institutions with and without a duty to record, before and after a rule. **Threat:** those who are regulated also receive more attention by other routes.
:::

## What would make this lesson change its advice
If rehearsals showed that delegating with a limit produces more mistaken shutdowns than minutes saved, the delegation table would shrink. If copying first delayed the return by hours in common systems, the rule would become to copy only what is likely to go to court. And if the Central Bank sets time limits, as article 24 allows, half of the criterion stops being the house's choice.

## Take this into Monday
- **When someone says "it did not go down":** "and do the numbers match?".
- **When they want to switch back on:** "what disappears if we do that now?".
- **When the plan ends in a name:** "and if she is on a plane?".
- **When the report comes in green:** "what was the worst result?".
- **When they ask you to take a line out:** "what repair can we put beside it?".

Thunder warns everyone. Those who come in silently are seen only by people who agreed, beforehand, which signs they would look for.
