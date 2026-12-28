# ideia
## Four sentences that look alike and age at different speeds
On the first pass, Vera separated what had been checked from what was a guess. Her sheet can separate more than that. Look again at the sentences that went round the coach station between 9 and 9.20: "the site has stopped", "it is the database", "everything will be back at 10", "we will update you at 9.50". All four are statements. All four fit in one message. And each can fail in its own way.

::: definicao Four kinds of sentence in a crisis
**Checked fact:** someone looked and saw. It may change later, but it was true at the time written beside it.

**Hypothesis:** an explanation that has not been tested yet. It is already true or false; nobody has found out which.

**Forecast:** a statement about what has still to happen. Nobody can know today, however well they investigate.

**Commitment:** something the speaker has the power to keep. If it fails, the failure belongs to whoever promised.
:::

The division is this lesson's own, built on an old distinction. People who study uncertainty call it **epistemic** when it comes from our not knowing something that is already one way or the other, and separate it from uncertainty about the future, which no investigation removes. Anne Marthe van der Bles and colleagues, in a study of trust we shall return to, note that the second kind is readily accepted in forecasts, while the first is often hidden [@vanderbles2020]. "It is the database" carries the first kind. "Back at 10" carries the second. Treating both alike is where almost every bad statement begins.

The fourth kind is what rescues the first hour. The team does not control the cause, does not control the duration and controls entirely the time at which it will speak again. That is why Vera's message ends with a commitment and not with a forecast.

| Sentence | Kind | What brings it down | Who answers for it |
|---|---|---|---|
| The site stopped at 9 | Checked fact | A mistake in the check | Whoever looked |
| It is the database | Hypothesis | A test | Whoever is investigating |
| Back at 10 | Forecast | Time | Nobody can answer for it |
| Next update at 9.50 | Commitment | Forgetting | Whoever writes |

## News is worth what somebody does with it
Elza wanted the cause in the message. Vera replied that the cause would not help anyone travel. The answer sounds like common sense. It is also a result in decision theory, and it is worth writing down, because it says when Vera would be right and when she would not.

Picture a passenger. She can wait for the site, go to the desk or give up the trip. Call the set of those actions $A$. The cause of the outage is unknown: call it $\theta$. The outcome of each action, for her, is $u(a, \theta)$.

::: teorema Information that does not change the choice has no value for the choice
If there is an action $a^*$ that is best for every possible value of $\theta$, then knowing $\theta$ before choosing does not raise the expected outcome.
:::

::: demonstracao
Someone who does not know $\theta$ picks a single action and obtains $\max_a \mathbb{E}[u(a,\theta)]$. Someone who knows picks afterwards and obtains $\mathbb{E}[\max_a u(a,\theta)]$. The second is never smaller than the first. By assumption, $\max_a u(a,\theta) = u(a^*,\theta)$ for every $\theta$. So the second equals $\mathbb{E}[u(a^*,\theta)]$, which is what the uninformed person already achieved by choosing $a^*$. The difference is zero.
:::

For the passenger, going to the desk is the best way out whether the fault lies in the database, the payments or the network. The cause is worth nothing to her decision. "The desk is selling as normal" is worth a great deal, because it changes the action. The same theorem shows the exceptions. If the cause is a theft of passwords, the person needs to change theirs. If the tap water has been cut off because of contamination, boiling, waiting and buying are no longer equivalent. **When the cause changes what the person should do, it goes into the message even unconfirmed, with the doubt stated beside it.**

There is a limit the sum cannot see. People want to know why, even when the answer changes nothing. They want respect as well as instructions. The theorem measures value for the choice, and curiosity and dignity fall outside it. They have their time: the account given afterwards, which is the subject of [aula:aposincidente].

## Three traditions, three purposes for the same message
Anyone looking for teaching on crisis communication finds three families of texts that rarely quote each other.

**The reputation tradition.** It was born in public relations and asks how the organisation comes out of the crisis. The manual of the CDC, the federal public health agency of the United States, sums up the purpose of this kind of communication in two verbs: explain and persuade [@cerc2018, p. 4-5].

**The protection tradition.** It comes from public health and civil defence and asks how people come through the danger. The same manual describes it as giving information so that each person can decide, in a short time and with incomplete data. Its first two principles are to speak early and to speak correctly. The explanation of the second deserves attention: correct information includes what is known, **what is not known** and what is being done to find out [@cerc2018, p. 3-4]. This is the tradition of Reynolds and Seeger's model, cited in the lesson.

**The waiting tradition.** It comes from research on queues and services and asks what it costs to wait without knowing. Here the public is whoever stands at the bus stop, and the measures are minutes and satisfaction.

The three give similar advice on a calm day and part company under pressure. Faced with an ugly, still uncertain hypothesis, the first asks "does this harm us?", the second asks "will anyone be hurt if we stay quiet?" and the third asks "will the person wait or leave?". The coach station uses the third almost all the time. The minute there is danger, the second rules. The lesson recommends using the first only to check the tone, and never to decide what to hide.

```svg alt="Four stacked cards: checked fact, hypothesis, forecast and commitment. Solid arrows run to the public message only from the first and the last; the forecast has a dashed one" legenda="Read the arrows. The fact and the commitment go out whole. The hypothesis stays with the team. The forecast goes out only as a range, with its basis beside it."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="16" width="196" height="54" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="112" y="39" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">checked fact</text><text x="112" y="59" font-size="15" text-anchor="middle" fill="#b9c5d2">the site has stopped</text><rect x="14" y="84" width="196" height="54" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="112" y="107" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">hypothesis</text><text x="112" y="127" font-size="15" text-anchor="middle" fill="#b9c5d2">it is the database</text><rect x="14" y="152" width="196" height="54" rx="10" fill="#2a2140" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="3 4"/><text x="112" y="175" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">forecast</text><text x="112" y="195" font-size="15" text-anchor="middle" fill="#b9c5d2">back at 10</text><rect x="14" y="220" width="196" height="54" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="112" y="243" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">commitment</text><text x="112" y="263" font-size="15" text-anchor="middle" fill="#b9c5d2">update at 9.50</text><rect x="296" y="16" width="92" height="258" rx="12" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="342" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">public</text><text x="342" y="160" font-size="15" text-anchor="middle" fill="#e6edf3">message</text><path d="M210 43H284" stroke="#34d399" stroke-width="3"/><path d="M296 43l-12 -6v12z" fill="#34d399"/><path d="M210 247H284" stroke="#facc15" stroke-width="3"/><path d="M296 247l-12 -6v12z" fill="#facc15"/><path d="M210 179H284" stroke="#c084fc" stroke-width="3" stroke-dasharray="6 5"/><path d="M296 179l-12 -6v12z" fill="#c084fc"/><text x="250" y="170" font-size="15" text-anchor="middle" fill="#c084fc">a range</text><path d="M210 111H246" stroke="#fb8b8b" stroke-width="3"/><path d="M246 98V124" stroke="#fb8b8b" stroke-width="4"/><text x="272" y="116" font-size="15" text-anchor="middle" fill="#fb8b8b">stays</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M210 43H286"/></circle></svg>
```

## The neighbours that call for another conversation
| Conversation | Central question | Where it is in the course |
|---|---|---|
| The first hour | What can be said now, without knowing the cause? | This lesson |
| Roles in the incident | Who commands, who touches the system, who speaks? | [aula:incidente] |
| Four audiences, one fact | How does the same truth serve different readers? | [aula:incpolitico] |
| The account afterwards | How do we tell what happened without hunting for a culprit? | [aula:aposincidente] |
| Incident and problem | Is the service back, or is the cause gone? | [aula:itil] |
| Words of probability | How much is "likely"? | [aula:probabilidade] |

The most frequent confusion is with the third row. Deciding **whom** to write for assumes that somebody has already decided **what** can be said. The first hour takes care of that.

# imagine
## The lift teaches how to speak and hides who cannot hear
**Where it is right.** The second voice repaired nothing and changed the experience of the people trapped. It gave a place ("third floor"), an assurance that could be checked ("there is air and light"), an honest doubt and a time. Those are the four elements of Vera's message.

**Where it misleads.** In the lift, everyone hears the same voice at the same moment and nobody has anywhere to go. At the coach station people can act, and so what still works matters more than calm. A message that only soothes someone who could have gone to the desk does harm.

**What it hides.** The loudspeaker in the lift reaches everyone inside. In a real crisis, part of the public never receives the message: they are offline, do not read that language, have no account with the service, cannot see the screen. The silence those people hear is the same as the silence of the first voice. The section "Break it on purpose" shows a case in which the customers hit hardest were the very ones the company could not reach.

# preveja
## Does saying "we do not know" destroy trust? It depends how you say it
Elza's fear is a common one: admitting doubt sounds weak. The fear can be tested, and it has been. Van der Bles, van der Linden, Freeman and Spiegelhalter ran five experiments, with 5,780 people in all. One of them ran inside the BBC news website, with readers allocated at random to see a number on its own, the number with the word "estimated" or the number with a range. Showing the range made people perceive more uncertainty. Trust in the number and in those who produced it fell little or not at all [@vanderbles2020].

John Kerr and colleagues repeated the idea during the pandemic, in 12 countries, with 10,519 people, and then with a further 2,309 in the United Kingdom. They found a difference that matters to anyone writing a statement. The **numerical range** barely affected trust. A **vague sentence**, warning that uncertainty exists without saying how much, lowered trust in the number. In the second study, the fall compared with a message containing no doubt at all was 0.25 standard deviations, a small effect. On trust in the source, the two studies do not point the same way, and the team avoids drawing a conclusion [@kerr2023].

Read that against the 9.20 message. "We do not yet know the cause or when it will be back" is a vague sentence. It is honest, and the research suggests one can do better. Compare:

- **Vague:** "We do not yet know when it will be back."
- **With a size:** "We do not yet know when it will be back. Similar outages have lasted from twenty minutes to five hours."

The second says more, costs one line and requires somebody to have kept a record of earlier outages. The section "Watch it unfold" shows the sum.

::: limite What these studies did not test
The texts were public statistics, such as unemployment and hospital admissions, read at home by people who were not stuck in a queue. Nobody here measured a company talking about a service that was down. Carrying the result over to the coach station is this lesson's bet, resting on a finding that appeared in many countries.
:::

## The price of certainty arrives later
The confident message seems to win in the first minute. Eleonore Batteux and colleagues wanted to see the second. In November 2020, 328 residents of the United Kingdom read the announcement of an imaginary vaccine. One randomly chosen group heard "60% effective", firmly. The other heard "between 50% and 70%", with the explanation that the data did not yet allow more. Straight after the announcement, the two groups trusted the speaker equally. A week later, in the story, a better study came out: 40% [@batteux2022].

Trust fell in both groups. It fell further among those who had heard certainty. The gap between them, which had been nil, became 0.34 standard deviations. Notice that 40% also lay outside the range promised to the second group. Stating the doubt offered protection even when the range was wrong.

Charlotte Dries and colleagues reached a compatible result with 800 people and another vaccine story: communicating uncertainty cushioned the loss of trust when the evidence changed, and explaining the reason for the uncertainty did not appear to do harm [@dries2024]. Of this study we have read only the abstract.

Translated with care to 9.03: Nilo's draft, "the problem is in the database, everything will be back at 10", would probably be received as well as Vera's. The difference would show at 9.40 and at 10.

## Doubt travels more slowly
There is a cost, and it too has been measured. Olga Stavrova and colleagues analysed more than 2 million messages about scientific findings on a social network and saw that the more uncertain ones were shared less. An experiment with controlled texts repeated the pattern [@stavrova2024]. These are items of science news, and not service notices.

The practical consequence is awkward. One passenger's firm guess ("the database is down, it will be all day") runs faster than the company's careful note. Those who write honestly have to make up for it with what the rumour lacks: a set time, a fixed place to look and a useful instruction.

## The person repairing it misjudges the duration, almost always the same way
"In about ten minutes I will know", said Nilo. It took eighteen. Roger Buehler, Dale Griffin and Michael Ross measured the pattern in 1994. People underestimated the time their own tasks would take, though not other people's. When estimating, they pictured the plan going well and set aside the earlier occasions when it had not. When the experiment obliged them to connect the forecast with past experience, the optimism vanished [@buehler1994].

Three rules follow, and the translation is the lesson's. Ask the duration of someone who is **not** doing the repair. Ask about the last few times, and not about the plan. And use Nilo's estimate to decide when to go back to Nilo, never as a promise to the public. The subject has its own lesson, [aula:faixa].

## Interrupting the person who is fixing it has a cost, but not where you might think
The first pass says that Nilo loses the thread with every question. The laboratory tells a less obvious story. Gloria Mark, Daniela Gudith and Ulrich Klocke set 48 people, most of them students, to answer emails in a simulated office, with and without interruptions. Those who were interrupted finished **sooner**: about 20.5 minutes against 22.8, not counting the time spent on the interruptions, and with no more errors. They wrote less and reported more stress, more frustration and more effort [@mark2008, p. 2-3].

The result does not acquit the interruption. Answering email is a short task with a visible end. Looking for a fault means holding a chain of suspicions in your head, and the study did not measure that. What it does knock down is the naive version of the argument. **Separating the person who speaks from the person who repairs is not justified by a few minutes gained. It is justified because people under pressure cut corners.** In an investigation, cutting corners means writing the guess down as the cause.

## A correction does not give you back a blank page
One last prediction that fails: "if the hypothesis is wrong, we will correct it". Nathan Walter and Rebecca Tukachinsky brought together 32 studies, with 6,527 people, on information that was later corrected. The correction works, and does not erase everything. The average residual effect is small. It grows in three situations: the wrong information came from a credible source, was repeated several times or took a long time to be corrected. It shrinks when the correction is coherent and comes from the **very source** of the mistake [@walter2019]. We read the abstract of this meta-analysis; the authors' text would not open for us.

Those three situations describe an official statement rather well: the source is credible, the sentence is repeated on every channel, and the correction waits for the next meeting. The same synthesis supplies the script for the repair. Whoever made the mistake corrects it, early, with an explanation that takes the place of the old one.

# rodar
## How much longer? Ask the outages of the past
Vera does not know when the site will be back. She can, however, open a notebook. Suppose the coach station has written down how long its last eleven outages took, in minutes. The numbers are invented:

12, 18, 25, 31, 40, 55, 70, 95, 130, 190, 310.

It is 9.20, and this outage has already lasted 20 minutes. The two that ended before that no longer serve for comparison: today's has outlived them. Nine remain. Now the promise of 10 am can be examined. Being back at 10 means lasting at most 60 minutes. Of the nine, four lasted that long or less. **The sentence "everything will be back at 10" would have been wrong in 5 out of 9 similar outages.** Nilo was not lying. He was describing the better side of a coin.

The program repeats the sum at three moments. "Half by" is the total duration that half of the remaining outages did not exceed. "Left" takes off what has already gone. The last column is the smallest total that covers at least eight in ten.

```python rodar
past = [12, 18, 25, 31, 40, 55, 70, 95, 130, 190, 310]


def forecast(so_far):
    left = [d for d in past if d > so_far]
    n = len(left)
    middle = left[(n - 1) // 2]
    high = next(d for k, d in enumerate(left, 1) if k / n >= 0.8)
    return n, middle, middle - so_far, high


print("so far  cases  half by  left  8 in 10 by")
for t in (0, 20, 60):
    n, middle, more, high = forecast(t)
    print(f"{t:>6}  {n:>5}  {middle:>7}  {more:>4}  {high:>10}")
```

Read the middle row as Vera would. Of the outages that reached 20 minutes, half were over by minute 70, that is, by 10.10. Eight in ten were over by minute 190, or 12.10 pm. That fits into one sentence: "in similar outages, half were back by 10.10; a few went past midday". It is not a promise. It is the experience of the house, with the size of the doubt on show.

::: limite Eleven cases are few
With eleven outages, changing one changes the table. And "similar" is a judgement: a supplier's failure and roadworks outside are not draws from the same bag. Use the sum to turn down promises with no basis and to give an order of magnitude. Do not use it to promise.
:::

## The longer it takes, the longer it is still likely to take
Compare the "left" column. Twenty minutes into an outage, half of those remaining would need up to another 50 minutes. At 60 minutes, up to another 70. The waiting already done did **not** shorten what was to come. It lengthened it.

Intuition objects, because it learned from another kind of waiting. A cake that has been in the oven for 30 minutes is closer to coming out. A search for a fault that has lasted an hour has now proved that the fault is not one of the common ones. The quick repairs would already have worked.

To say this precisely, use the **ending rate** $h(t)$: the chance, per minute, that the outage ends now, given that it has reached minute $t$.

::: teorema If the ending rate falls, the remaining wait grows
Let $T > 0$ be the duration, with a continuous ending rate $h$. If $h$ does not increase with time, then, for every $s > 0$, the chance that the outage lasts another $s$ minutes, $\Pr[T > t + s \mid T > t]$, does not decrease as $t$ grows.
:::

::: demonstracao
By the definition of the rate, $\Pr[T > t] = \exp\left(-\int_0^{t} h(x)\,dx\right)$. Dividing the two cases,
$$ \Pr[T > t + s \mid T > t] = \exp\left(-\int_0^{s} h(t + x)\,dx\right) $$
If $t' > t$, then $h(t' + x) \le h(t + x)$ for every $x$, because $h$ does not increase. The integral with $t'$ is less than or equal to the other, and the minus sign reverses the comparison: the probability with $t'$ is greater than or equal.
:::

The theorem is conditional. It remains to know whether system outages behave that way. Štěpán Davidovič, an engineer at Google, gathered durations published on the status pages of three internet companies, with 798, 350 and 2,186 incidents, and compared them with internal data from his own company. In all of them, most end quickly and a few drag on for a very long time. The shape resembles a lognormal distribution, and he warns that he did not test whether it is the best description [@davidovic2021, p. 5-6]. In a lognormal, the ending rate rises at first and then falls for ever. So the rule of the "left" column holds **after** a certain point, and not in the first minute. Our table shows both stretches: from 0 to 20 minutes, the remaining half fell from 55 to 50; from 20 to 60, it rose to 70.

The lesson [aula:riscooper] takes the same effect to an outage at a bank. For the writer, the consequence is direct. If at 9.20 you said "it should take an hour" and at 10.20 you repeat "it should take an hour", you may be right both times. And the public will be fully entitled to think you do not know what you are saying. That is why the range has to go out with an explanation the first time: "if it goes past 10.10, it is probably one of the long ones".

```svg alt="Two timelines. At 9.20, half of similar outages end within 50 minutes. At 10.00, half of those still running end within 70 minutes" legenda="The solid bars are the time already gone. The outlined ones are what is left until half of similar outages end. The second starts later and is longer still."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="16" y="30" font-size="16" font-weight="700" fill="#e6edf3">at 9.20</text><rect x="16" y="42" width="54" height="34" fill="#6aaeff"/><rect x="70" y="42" width="135" height="34" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="43" y="64" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">20</text><text x="137" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">up to 50 left</text><text x="214" y="64" font-size="15" fill="#a9b7c6">10.10</text><text x="16" y="114" font-size="16" font-weight="700" fill="#e6edf3">at 10.00, if still down</text><rect x="16" y="126" width="162" height="34" fill="#facc15"/><rect x="178" y="126" width="189" height="34" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="97" y="148" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">60</text><text x="272" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">up to 70 left</text><text x="367" y="182" font-size="15" text-anchor="end" fill="#a9b7c6">11.10</text><path d="M16 200H384" stroke="#475569" stroke-width="2"/><text x="200" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">waiting longer brought the end no nearer</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3.4s" repeatCount="indefinite" path="M16 200H384"/></circle></svg>
```

## If a time has to be given, which time?
Sometimes a time cannot be avoided. The inspector has to decide whether to hold the 11 o'clock coach. Saying too early has a cost: the person comes back and finds the site still down. Saying too late has another: they gave up a purchase they could already have made. Suppose each minute of lateness against the promise costs $c_a$ and each minute of needless slack costs $c_f$.

::: teorema The time of least cost is a quantile
Let $T$ be the duration, with continuous distribution $F$. The promise $p$ that minimises the expected cost $c_a\,\mathbb{E}[(T-p)^+] + c_f\,\mathbb{E}[(p-T)^+]$ satisfies
$$ F(p) = \frac{c_a}{c_a + c_f} $$
:::

::: demonstracao
Raise $p$ by one very small minute. If the outage is not over yet, which has chance $1 - F(p)$, the lateness shrinks and $c_a$ is saved. If it is already over, which has chance $F(p)$, the slack grows and $c_f$ is spent. The derivative of the cost is therefore $c_f F(p) - c_a (1 - F(p))$. It starts negative, because $F$ starts at zero, and grows with $p$, because $F$ does not decrease. The minimum lies where it vanishes: $F(p)(c_a + c_f) = c_a$.
:::

It is the same sum as deciding how many newspapers to buy for resale. If being late hurts as much as having slack, say the half: 10.10. If being late hurts four times more, $4/(4+1) = 0.8$, and the time is 12.10 pm. **A team that promises the likeliest time is saying, without noticing, that breaking the promise costs no more than being careful.** Hardly any public agrees.

The theorem settles the number and leaves the form open. Beidi Hu, Celia Gaertig and Berkeley Dietvorst compared forms in eight experiments with 5,323 people, using delivery and navigation apps. A range pleased people more than a point, and more even than a cautious point placed at the end of the range [@hu2025]. There is a limit: according to the magazine of the university where two of the three work, people who saw "from 15 to 75 minutes" did not like it. A range that is too wide stops informing [@walton2025].

It remains to choose which side of the range deserves more words. Evgeny Kagan, Kyle Hyndman and Andrew Davis gave 319 people the chance to learn about one part of the distribution of a wait: the short side, the middle or the long side. The long side was preferred to the middle by 78% and to the short side by 68% [@kagan2026, p. 25]. It is a 2026 paper, not yet published in a journal. It fits what can be heard at any counter. The question from someone with an appointment is "how late could this go?". Answer that one first.

## How often to speak
The coach station agreed on 30 minutes. Why not 10, or 60? Speaking costs somebody's attention. Silence costs the attention of everyone who is waiting, and costs more with each minute, because the last update ages.

A small model shows the trade. Each message takes $K$ minutes of the writer's time. There are $N$ people waiting. Between one update and the next, the search for information grows in a straight line with the time since the last: at minute $x$ after it, the $N$ people use up $c N x$ minutes of staff time per minute. With interval $\tau$, the average cost per minute is

$$ C(\tau) = \frac{K}{\tau} + \frac{c N \tau}{2} $$

::: teorema The best interval falls with the root of the audience
The cost $C(\tau)$ is smallest at $\tau^* = \sqrt{2K/(cN)}$. Using $r\,\tau^*$ instead of $\tau^*$ multiplies the cost by $(r + 1/r)/2$.
:::

::: demonstracao
For positive numbers, the two terms $K/\tau$ and $cN\tau/2$ have a constant product, $KcN/2$. A sum of two positive numbers with a fixed product is smallest when they are equal: $K/\tau = cN\tau/2$, which gives $\tau^*$. At that point each term equals $C(\tau^*)/2$. With $\tau = r\tau^*$, the first is divided by $r$ and the second multiplied by $r$. The sum is $C(\tau^*)\,(1/r + r)/2$.
:::

With six minutes per message, 40 people waiting and $c = 1/3000$, all invented values, the best interval comes out at 30 minutes. Two readings matter more than the number.

**The curve is shallow near the bottom.** Speaking every 20 or every 45 minutes costs 8% more than every 30. Arguing over 25 or 35 is a waste of time. Speaking every 90 costs 67% more. The expensive mistake is the long silence.

**The audience enters through its root.** With four times as many people waiting, the best interval falls to a half, 15 minutes, and not to a quarter. Anyone agreeing the rhythm on a calm day can agree two: the ordinary one and the bank holiday one.

The model assumes that every message says something. If it does not, $K$ is still paid and the clock of doubt does not go back to zero. A real case of that appears further on.

## What was measured at the bus stop
The waiting tradition has a good field study on giving notice. Kari Watkins, in a doctoral thesis at the University of Washington, placed pairs of researchers at 14 bus stops in Seattle. One watched and noted the time each person arrived; the other asked how long the person thought they had been waiting. There were 655 usable interviews. Those who did not check the real-time forecast thought they had waited longer than they had. Those who did check it, did not. The typical wait people reported was 7.5 minutes against 9.9 [@watkins2011, p. 3, 49-50].

Part of the gain is not even psychological: people who know when the bus is due leave home later and really do wait less. The comparison also deserves suspicion. Nobody allocated the app at random, and people who use a bus app may differ in many other ways.

Michael Hui and David Tse found, in the laboratory, that the effect of information depends on the length of the wait. In short waits, giving notice made no difference. In medium ones, stating the duration helped more than stating the place in the queue. In long ones, the order was reversed [@hui1996]. We know this study from its abstract. If the pattern holds outside the laboratory, there is a possible translation: when an outage becomes long, showing **which step** the team has reached may help more than repeating a time that has already changed three times.

::: experimento Build your own table of outages in an afternoon
(1) List the last twenty interruptions that the public felt, with start and end. (2) Put the durations in order. (3) For 20, 60 and 120 minutes already gone, count how many were still running and how long half of those took to end. (4) Ask three people on the technical team, without showing them the table, how long they think an outage lasts once it has passed the hour. (5) Compare. If the answers fall below the table, you know where the next broken promise will come from. The sum needs only paper. Do not use the result to appraise the people who answered.
:::

# linhas
## Vera's sheet, with the columns it lacked
The sheet in the prediction held the sentence and the name of whoever had checked it. To last beyond an hour, it needs two more columns: **when** it was checked and **what would bring the sentence down**. The first exists because facts age. The second, because it makes you think of the test before falling in love with the explanation.

| Sentence | Kind | Checked by | At | What would bring it down | Goes out? |
|---|---|---|---|---|---|
| The site is not selling | Fact | Vera, tried to buy | 9.15 | A purchase that goes through | Yes |
| The desk is selling | Fact | Vera, went there | 9.16 | A queue that does not move | Yes |
| Tickets already bought are valid | Fact | Boarding inspector | 9.17 | A passenger turned away | Yes |
| It is the database | Hypothesis | Nobody | | A direct query to the database | No |
| Back by 10.10 in half of cases | Forecast | Notebook of outages | 9.18 | The clock | As a range, if asked |
| Update at 9.50 | Commitment | Vera | 9.20 | Vera forgetting | Yes |

The row that protects most is the second. "The desk is selling" was true at 9.16. If the message sends forty people there, by 9.35 it may no longer be. A fact that the message itself alters needs checking again before the next message.

## A hypothesis on its way to the public
The first pass says that the hypothesis stays "on someone's list, without vanishing and without going to the public". That is a small state machine, and it is worth drawing, because crises fail in the arrows and not in the boxes.

```svg alt="An open hypothesis leads to being tested. From there, one arrow goes to confirmed and another to fallen. Confirmed goes to the public only if it changes what the person does; fallen stays on the sheet with its time" legenda="Read from top to bottom. The question on the right decides whether a confirmed cause matters to the public. The fallen hypothesis does not vanish: it stops someone repeating it."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="120" y="12" width="160" height="42" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="200" y="38" font-size="15" text-anchor="middle" fill="#e6edf3">open hypothesis</text><path d="M200 54V84" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 94l-6 -12h12z" fill="#94a3b8"/><text x="212" y="78" font-size="15" fill="#a9b7c6">owner and test</text><rect x="120" y="96" width="160" height="42" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="122" font-size="15" text-anchor="middle" fill="#e6edf3">being tested</text><path d="M160 138L92 178" stroke="#fb8b8b" stroke-width="2.5"/><path d="M82 184l7 -11l6 10z" fill="#fb8b8b"/><path d="M240 138L308 178" stroke="#34d399" stroke-width="2.5"/><path d="M318 184l-13 -1l6 -10z" fill="#34d399"/><rect x="10" y="188" width="150" height="42" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="85" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">fallen, 9.40</text><rect x="240" y="188" width="150" height="42" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="315" y="214" font-size="15" text-anchor="middle" fill="#e6edf3">confirmed</text><path d="M315 230V262" stroke="#facc15" stroke-width="2.5"/><path d="M315 272l-6 -12h12z" fill="#facc15"/><rect x="190" y="274" width="200" height="38" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="290" y="298" font-size="15" text-anchor="middle" fill="#e6edf3">does it change actions?</text><text x="85" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">stays on the sheet,</text><text x="85" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">with the time</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 54V96V138L318 184"/></circle></svg>
```

The most forgotten arrow is the one on the left. At 9.40, the guess about the database fell. If nobody records that, at 11 someone on the next shift will revive it, with the same conviction.

Where does so much conviction come from? "It has been that twice before", said Nilo. That is how experience works. Alexandre Cerqueira interviewed 20 officers of the fire service of the Brazilian state of Espírito Santo, for a doctoral thesis on intuition in natural disasters. They describe deciding with information that is incomplete, scattered and not always true, and say that those who have lived through more cases read the scene better. They also describe the risk: using intuition without enough experience, when reports conflict, can create danger [@cerqueira2020, p. 85, 117-118]. The thesis also records the opposite fall, drawing on other authors: carrying into the new case an assumption from the old one, despite signs to the contrary [@cerqueira2020, p. 71].

Vera's question, "did you see it, or do you think so?", does not disrespect Nilo's experience. It asks experience to state its own name. His guess is very useful for choosing **where to start looking**. It is of little use for telling forty people what happened.

## Seven lines and the job of each
The 9.20 message has five short sentences. Below is a version for a larger outage, with the reason for each line. The text is fictional.

| Line | Example | Why it is there |
|---|---|---|
| 1. Time | "Updated at 9.20" | Without it, nobody knows whether what they are reading still holds |
| 2. What people feel | "It has not been possible to buy through the site or the app since 9 am" | Uses the public's words, and not the team's |
| 3. What works | "The ticket desk is selling as normal" | Changes the reader's choice |
| 4. What to do | "Anyone travelling before midday should come to the desk" | Spares each person the task of working it out |
| 5. What is assured | "Tickets already bought are valid" | Answers in advance the question that would jam the phones |
| 6. What is not known | "We do not yet know the cause. In similar outages, half were back by 10.10; a few went past midday" | Gives the doubt a size |
| 7. Next update | "At 9.50, right here" | It is the commitment, with a time and a place |

The apology is missing from the list on purpose. If there is room, a short sentence of acknowledgement fits straight after line 2: "we know that some of you are due to travel now". What should be avoided is spending the first line on the company's feelings. The CDC manual places empathy among its six principles, alongside giving people something useful to do, and says that acting restores some sense of control [@cerc2018, p. 3].

How much to write? Michele Wood and colleagues compared short and long alerts for mobile phones, in a study of imminent dangers. The longer ones reduced the wish to go looking for confirmation before acting [@wood2017]. We know the study from its abstract. The message has to be complete enough for the person not to need a second source. Brevity that sends everyone to the telephone has saved nothing.

## What three regulators decided to write into rules
In some sectors, rhythm and content are no longer a courtesy. Comparing the rules is instructive, because each answers a different failure. We read all three on 28 December 2026.

**Aviation in Brazil.** Resolution 400 of Anac, the civil aviation agency, covers the duty to inform passengers about delays and cancellations. Article 20 was reworded on 23 September 2026. The airline must give notice as soon as it knows and keep the information up to date for as long as the problem lasts. The notice contains, at a minimum, the situation and the expected departure time **when known**, the alternatives and how to obtain assistance. On digital channels, it must show the date and time of the last update. The reason is owed in writing to anyone who asks for it [@anac400, art. 20]. Notice the order: the alternative is in the minimum package, and the cause comes on request.

**Electricity in Brazil.** Normative Resolution 1,137, of 2025, obliged distributors to warn people who had lost power. Aneel, the electricity agency, explains the trigger: either when the cause, the area and the expected time are known or, if that does not happen, **one hour** after the interruption is recognised. The notice goes to everyone affected, whether or not they have complained, by text message and by messaging app [@aneel2026, items 5.1-5.3]. The second half of the trigger is the first hour turned into a rule. Not knowing the cause is no longer a reason to stay silent.

**Telecommunications in Australia.** On 8 November 2023 a large operator went down, with effects on emergency services, public services and businesses. The government concluded that market incentives, among them that of keeping a good relationship with customers, had not been enough to make companies communicate during outages [@acma2024, p. 1, 18]. The standard that came out of it applies to large failures: as a rule, 100,000 services or more, for more than 60 minutes. It requires the area affected, the expected time of repair and the expected time of the **next update**. A material change is announced as soon as practicable. Without one, there is a minimum: every six hours on the first day and once a day afterwards. And the text of the update with no news is laid down: a statement that nothing material has changed [@norma2024, sections 5, 13, 14].

| Rule | What triggers it | If the cause is unknown | What to do with no news |
|---|---|---|---|
| Anac, art. 20 | Knowing about the event | Inform all the same | Keep it current, with date and time |
| Aneel, item 105 | Cause known, or one hour | One hour is the limit | The explanation we read does not say |
| Australia, section 14 | A large outage | Inform all the same | Say that nothing has changed, every 6 hours |

The Australian floor of six hours would be absurd at the coach station, and that is a lesson about standards: they fix the least that is tolerable, for the worst case, in one sector. Copying the minimum as the target is a common mistake. And nothing in this section is legal advice. Deadlines for authorities, personal data and contracts call for whoever answers for those things in your organisation, from the first minute.

## What is a warning worth? One government tried to put it into figures
The Australian standard came with a cost-benefit analysis, and it shows how far the numbers reach. The agency estimated the annual benefit by multiplying four things: people affected, minutes saved per well-informed person, value of a minute and large outages per year. The value of an hour was half the median wage, 26.61 Australian dollars [@acma2024, p. 43-44].

| Input | Low scenario | High scenario |
|---|---|---|
| People affected | 2.1 million | 20.4 million |
| Time saved per person | 6 minutes | 20 minutes |
| Large outages per year | 0.5 | 0.3 |
| Benefit per year, in Australian dollars | 2.8 million | 54.3 million |

The higher figure is 19 times the lower. For the standard to pay for itself in ten years, the benefit would have to exceed about 18 million a year [@acma2024, p. 45]. If every value in the range were equally likely, the chance of that would be 71%; that last sum is ours, done with their numbers.

The document is frank about its weakest part: the minutes saved vary a great deal and are not readily estimated, and so it chose values that the agency considers conservative. That is the heart of the matter, and **nobody measured it**. Even so, the sum is useful. It shows that the benefit lies in the time of the people waiting, and not in the operator's reputation, and that this time grows with the number of people, while the cost of writing the message hardly grows. Redo it at your own scale: forty people who save ten minutes each make almost seven hours of life, bought with six minutes of Vera's.

## The update with no news has three jobs
The review question in the first pass said to send the message even with nothing new. What should it say? Compare two versions for 10.20.

- "We are still working to resolve this. We apologise for the inconvenience."
- "10.20. The site is still not selling. We have ruled out the database and the network; we are testing the service that confirms payments. The queue at the desk is 25 minutes. Next update: 10.50."

The second brings no solution either. It does three things. It **renews the facts**, with a new time: the desk is still selling, and now the queue is known. It **shows movement**, by saying what has been eliminated, which helps in a long wait. And it **renews the commitment**. If none of the three is possible, perhaps nobody is investigating, and that is the news that is missing.

Saying what has been ruled out seems to break the rule against publishing hypotheses. The difference is in the state: "it is not the network" is a checked fact. Take care only with a security failure, where telling people what you have ruled out may help whoever is on the other side.

## How to withdraw a wrong sentence
Suppose the guess had gone out at 9.05, by mistake, and fallen at 9.40. Research on corrections suggests a script. The assembly is the lesson's.

1. **At once, in the same place and with the same reach.** Those who read the wrong sentence need to come across the right one.
2. **In the same voice.** A correction from the original source works better [@walter2019].
3. **The right version first.** "The fault is in the confirmation of payments. At 9.05 we said it was the database; that was wrong."
4. **Without leaving a hole.** If the true cause is still unknown, say what takes its place: "the database was examined and is fine; we are still looking".
5. **With the consequence.** "Anyone who put off a trip because of that message can rebook free of charge."

Deleting the old message in silence is the worst way out. Those who saw it keep the wrong version, and those who notice it has gone begin to distrust the others.

# quebre
## Thirty-eight minutes to say "it was a mistake"
Saturday 13 January 2018, Hawaii. At 8.07 am, phones, radios and televisions warned that a ballistic missile was heading for the state and that this was not a drill. It was one. The report of the US Federal Communications Commission, the FCC, reconstructed what followed, minute by minute [@fcc2018, p. 11-14].

| Time | What happened | Who already knew |
|---|---|---|
| 8.07 | The false alert goes out | Nobody outside the room |
| 8.09 | The governor is told that it was false | The head of the state |
| 8.12 | The agency cancels further retransmission, without telling the public | The agency |
| 8.13 to 8.26 | The phone lines jam; counties, radio and television stations are told | Part of the press |
| 8.20 | First message on a social network: there is no missile | Followers of the account |
| 8.27 | The team meets to decide how to correct it on the official channel | |
| 8.45 | The correction reaches the phones | Everyone |

The truth was in the agency's hands within two minutes. It took 13 to appear on the internet and 38 to arrive by the same road as the mistake. Technology was not lacking: according to the operators, the messages went through within seconds once they were sent [@fcc2018, p. 19]. What was missing is described in one line of the report: the agency had never imagined issuing a false alert and had no procedure for correcting one. The checklist for the exercise did not include telling the person responsible for public information [@fcc2018, p. 18].

What went on at the other end was studied too. CDC researchers read 14,530 public messages from that morning, in two periods of 38 minutes, before and after the correction. Before it, many people were trying to **confirm** the alert. Afterwards new themes appeared: not knowing what to do, distrust of the authorities and complaints about the **delay in correcting it** [@murthy2019]. Another group measured, in 1.2 million messages from 14,830 people, that expressed anxiety rose by 3.4% every 15 minutes while the alert stood uncorrected, and stayed high for at least a week [@jones2020, abstract].

The case is not about who pressed the button. The report itself lists the screen, the script of the exercise, the lack of supervision and the confirmation that one person could give alone. That is the subject of the next lesson. For the first hour, three questions remain, and they fit on one sheet: **if our own warning is wrong, how does the correction go out, who can send it without a meeting, and is the text already written?**

## People found out from outside first
Monday 28 August 2023, a public holiday in the United Kingdom. At 8.32 am, a flight plan with a rare combination of waypoints brought down the system that processes flight plans and, twenty seconds later, its backup. Air traffic control fell back on typing plans in by hand and, later, restricted traffic. More than 700,000 passengers were affected. An independent panel, appointed by the regulator, examined communication as a subject in its own right [@caa2024, p. 4, 8-10].

The appendix with the timeline lets us set the clocks side by side [@caa2024, p. 59-61]:

- 8.32, the system stops.
- 9.23, a manager tells the control rooms to prepare.
- 9.28, a message goes to the internal group for major incidents.
- 10.43, air traffic control informs the European traffic authority.
- 10.45, regional airports discover the problem **from the news**.
- 11.02, the press office is brought in.
- 11.47, first joint call with airlines and airports.

That is three and a quarter hours between the event and the first conversation. The panel heard consistent criticism on four points: the delay in the first notice, the lack of regular updates, the unsuitable channel and the closing down of communication too early. And it drew a conclusion that the idea of "news is worth what somebody does with it" would predict: without information, airlines and airports decided less well, and the impact on passengers was worse than it needed to be [@caa2024, p. 19].

The defence deserves a hearing too. Air traffic control argued that precautionary warnings could cause more confusion than they avoided. The airlines replied that they would rather have the warning even if the problem was resolved without consequence. The panel sided with them and recommended earlier notice and frequent updates, preferably **at times agreed beforehand** [@caa2024, p. 20]. It is the coach station's rule, written by a commission that had about seven months to think.

The same timeline shows a quieter defect. Read what each party heard at the end of the morning and in the early afternoon [@caa2024, p. 61-64]:

| Time | Who heard | What they heard or published |
|---|---|---|
| 11.40 | One airport | The fault has been identified |
| 12.12 | One airline publishes | There is no indication of a solution |
| 13.26 | Internal | Test plans processed successfully |
| 13.45 | One airline | The issue has not been resolved |
| 14.02 | Another airline | A solution may have been found |
| 14.11 | One airline publishes | There is no solution at present |
| 14.15 | One airport | The fault has been found and resolved |

Within four minutes, "there is no solution" and "it is resolved" were circulating together. Each sentence may well have been true for whoever said it. "Identified" at 11.40 sits badly with the fact that the system specialist was not called until 11.53, or the manufacturer until 12.39 [@caa2024, p. 61-62]. The report does not comment on this contradiction; the reading is this lesson's. The known remedy is a set of status words with an agreed meaning: *under investigation*, *cause confirmed*, *repair being tested*, *service back*, *consequences closed*. Five statuses, and only one person authorised to move from one to the next.

## Keeping the time and saying nothing
Here the research presents this very lesson with a bill. The British regulator commissioned interviews with 42 passengers from that day. One of them spent five hours sitting inside the plane. The updates came **every 30 minutes**. The update was that further information was awaited [@transportfocus2024, p. 20].

The rhythm was perfect and almost useless. At the end of the five hours, the crew had run out of permitted hours, and the flight did not leave. Another person, at another airport, summed up what was missing: had they known, they would not have checked in yet and would have stayed outside [@transportfocus2024, p. 12]. They were not asking for the cause. They were asking for the fact that changed their choice.

Keeping to the time is a necessary condition, and not a sufficient one. A statement with no new sentence, nothing ruled out and no alternative, repeated three times, teaches the public not to read the fourth. If the third update in a row brings nothing, the question stops being "what do I write?" and becomes "who needs to decide something on behalf of these people?".

::: limite What 42 interviews allow us to say
The research is qualitative, carried out about five months later, with people chosen because their flight had been delayed or cancelled. It shows **how** the lack of information does harm. It does not say how often. The panel tried to run a survey with a large sample and could not: the airlines declined to help with the contacts [@caa2024, p. 7].
:::

## The channel went down with it
On 5 April 2022, a maintenance script at Atlassian deleted the sites of 775 customers, which took up to 14 days to come back. The company published its own account [@atlassian2022]. The cause was known within a few hours. By that measure, it was a well-behaved crisis.

Communication failed for a reason that no message template solves. Along with the sites, the **contact details** of their administrators were deleted. And the support form required the address of a site that no longer existed. The customers hit hardest were those who could be neither warned nor heard. The first update on the status page came out at 9.03, an hour and twenty-five minutes after the start. The first broad message to the public, 41 hours after the failure.

The account answers the question "why did we not speak publicly sooner?" directly: the company gave priority to direct contact and admits it should have spoken widely much earlier. On the forecast, it says that instead of waiting for the full picture it should have been open about what it knew and what it did not know, and that even a rough estimate would have helped customers to plan [@atlassian2022]. The narrator is the interested party, after the event. Even so, it is rare for a company to write this against itself.

Test your own case with one question: **do the contact list, the notice page and the writer's login depend on the system that may go down?**

## The coincidence that became an explanation
On 18 November 2025, part of Cloudflare's network began returning errors. The system fell over and came back in cycles of a few minutes, which did not look like an internal fault. At the same moment, the company's status page, hosted outside its own network, went down as well. The team suspected an enormous attack. The loss of the page was a coincidence. The cause was a configuration file that had doubled in size after a change in a database [@cloudflare2025].

Think of Nilo with those data. Two independent signals, the same hour, a recent history of attacks. The hypothesis was a **good** one, and it was wrong. The company told it in its account the same day, already as a fallen hypothesis, with a clear statement that there had been no attack. Had it gone out at 11.40 as the cause, customers might have set off defence plans against an enemy that did not exist. The account does not say whether that was ever considered; the exercise is the lesson's.

The lesson is not to distrust bad hypotheses. It is that no amount of plausibility turns the second line of the sheet into the first.

## Keeping quiet communicates too
Those who wait for the cause imagine that they are in a neutral silence. Donald Ferrin, Peter Kim and colleagues tested reticence, that is, replying with a request to wait while neither admitting nor denying, against apology and denial, after a breach of trust. In two experiments, with participants from two countries, it came off worse. Faced with an accusation of dishonesty, it does not remove the guilt. Faced with a failure of competence, it gives no sign that anything will change. It combines the weak points of the other two [@ferrin2007, abstract]. These are situations between people and accusations of wrongdoing, and not service outages.

Notice the difference between reticence and honest doubt. "We will not comment" holds back something that is known. "We do not know yet, and at 9.50 we will say what we know" holds back nothing.

Silence also has a long memory. Clésio Teixeira and Sónia Sebastião gave a questionnaire to 1,741 residents of regions struck by the collapse of the mining dams at Mariana and Brumadinho, in Brazil. Most kept themselves informed through television. The companies' channels were hardly used, and people said they did not trust the information in them [@teixeira2023, p. 374-379]. The study is a snapshot, years later, and responsibility for the deaths weighs more than any statement. What can be drawn from it is modest. **A channel that nobody trusts does not start being read when the crisis comes.** The first hour begins in the calm months.

A master's dissertation from the Institute for Energy and Nuclear Research, in São Paulo, reaches the same point through interviews with journalists and communication professionals, two of whom had worked at Brumadinho. It recommends a standing committee, simulation and a spokesperson chosen **beforehand** [@santos2020, abstract, p. 117-118].

## Politeness can empty a sentence
There is a way of not saying that passes for good manners. Anely Ribeiro, in a doctoral thesis at the Federal University of Paraná, used the linguistic theory of politeness to examine what organisations and authorities said in the press after an air accident in São Paulo in 2007. On the first day, a statement said that "at this moment" it was not possible to determine the extent of the damage. She classes the utterance as vague and impersonal and interprets it as a sign of missing information and preparation. She also records, in the same statement, a telephone number for the families and the promise to announce any relevant fact [@ribeiro2010, p. 180-190].

This is discourse analysis: it shows what the sentences do, and does not measure what the public felt. It leaves a useful test for revising a draft. **The vague sentence and the honest sentence about doubt use the same words. What separates them is whether the next line holds a telephone number, a time or an action.**

## Those the rhythm does not reach
In the air traffic case, the **smaller** airports and airlines received the information later than the large ones [@caa2024, p. 19]. Among passengers, those who had no direct notice found out through relatives or social networks [@transportfocus2024, p. 30]. Inequality needs no ill will. It follows the contact list.

Three questions to ask on a calm day. Who uses the service and is on no list at all? Does the message make sense when a screen reader speaks it, or is the information inside an image? Do the people at the front, at the desk and at the door, get the news **before** the public, or will they learn it from the mouth of someone who is angry?

The last is the most forgotten and the most unfair. That day, passengers reported that staff gave wrong or contradictory information [@transportfocus2024, p. 28]. The staff probably did not know either.

## When this method is no use
- **Someone is in danger.** Warn them at once, with the instruction to stay safe, even with incomplete information. The rhythm comes later.
- **The public is one person.** Telephone. A press statement to somebody alone in a lift is an insult.
- **Speaking increases the harm.** During an intrusion, what goes out is decided with security and legal colleagues. Say that there is a restriction, instead of pretending there is no crisis. The lesson [aula:crisecyber] deals with this.
- **The outage is smaller than the message.** A three-minute failure at three in the morning does not need seven lines. Agree the threshold beforehand.
- **Nobody is repairing it.** Regular updates on a problem with no owner are theatre. Sort out the owner first.

# agora
## Exercises, from the sheet to the examining board
::: exercicio 1. What kind of sentence is this?
A clinic has lost its electronic diary. Class each as fact, hypothesis, forecast or commitment, and say what goes out to the public: (a) "The diary has not opened since 7.40, I checked in two rooms"; (b) "It must be yesterday's update"; (c) "It will be back before lunch"; (d) "Anyone with an appointment today will be seen, the coordinator has confirmed it"; (e) "We will ring every one of tomorrow's patients by 6 pm"; (f) "The test results system is fine", said by someone who has not opened the system.
:::

::: solucao
(a) Fact, goes out with the time. (b) Hypothesis, stays with the team. (c) Forecast with no basis; it would go out only as a range, with earlier outages beside it. (d) A fact about a decision already taken, with who confirmed it; it is the most useful line for anyone in the waiting room. (e) Commitment, provided somebody has counted the patients and the people free to ring them. A commitment with no sum behind it is a forecast in disguise. (f) **Hypothesis**, despite the tone. The verb is in the present, and nobody looked. It is the most deceptive item, because a negative sentence ("there is no problem in X") is rarely treated as something to check.
:::

::: exercicio 2. The repair shop's notebook
A bicycle repair shop wrote down the last ten failures of its card machine, in minutes: 5, 8, 10, 15, 20, 30, 45, 60, 120, 240. The machine stopped 15 minutes ago. (a) What is the chance, by the notebook, that it will be back in the next 15? (b) What time covers half of the remaining cases? (c) The owner loses far more by promising too early: three times more than by promising late. What total number of minutes should she say?
:::

::: solucao
Only failures that went past 15 minutes count: 20, 30, 45, 60, 120, 240. That is six. (a) Being back within another 15 means lasting up to 30: two in six, 33%. (b) Half is three: up to 45 minutes in all, or 30 more. (c) $3/(3+1) = 0.75$. The smallest total that covers at least 75% is 120 minutes, which covers five in six (83%); 60 covers four in six (67%) and falls short. Answer: "within two hours of the start". With six cases, the difference between 60 and 120 is a single failure. The owner would do well to say "it usually takes less than an hour; it has taken four" and to accept cash or a bank transfer meanwhile.
:::

::: exercicio 3. Who pays for the rhythm?
In the model in the text, a team has $K = 8$ minutes per message, $N = 100$ people waiting and $c = 1/4000$. Find the best interval. The director wants a message every 10 minutes "to show commitment". How much more does that cost? And what does the model leave out that might prove her right?
:::

::: solucao
$\tau^* = \sqrt{2 \times 8 \times 4000 / 100} = \sqrt{640} \approx 25.3$ minutes. With 10 minutes, $r = 10/25.3 \approx 0.395$, and the factor is $(0.395 + 1/0.395)/2 \approx 1.46$: 46% more.

The model assumes that informing people is the only benefit. She would be right if the first minutes were different: at the start, facts change quickly and each message replaces old information. She would also be right if there were danger. She would not be right if the reason were only to look busy. A good answer proposes short intervals in the first half hour and the agreed interval afterwards.
:::

::: exercicio 4. When the cause goes in
Use the theorem about information that does not change the choice. At 6 am a bakery finds that the early batch of bread has a strange taste. The possible causes are too much salt, old flour or residue from a cleaning product. It has already sold 80 loaves. Should the cause go into the notice to customers before it is confirmed?
:::

::: solucao
Yes, the serious possibility should go in. The customer's actions are to eat, throw away or seek treatment. With salt or old flour, throwing it away settles the matter. With a cleaning product, anyone who has already eaten and feels ill needs to find a health service and **say what they ate**. The best action changes with the cause, so the theorem's assumption fails and the information has value.

The notice: "Do not eat bread bought today between 5 and 6 am. We do not yet know the cause, and we have not ruled out contact with a cleaning product. If you have eaten it and feel anything unusual, seek medical help and take the bread with you. Next update at 7 am." The doubt is stated, and the instruction is the safest for every cause. Who confirms it and what to report to the food safety authority are matters for whoever answers for them.
:::

::: exercicio 5. Prove that in one case the clock has no memory
Suppose the ending rate is constant, $h(t) = \lambda$. Show that the time already gone does not change the forecast of what is left. Then say why this is the assumption hidden in anyone who repeats "it should take another hour" all morning.
:::

::: solucao
With $h$ constant, $\Pr[T > t] = e^{-\lambda t}$. So
$$ \Pr[T > t + s \mid T > t] = \frac{e^{-\lambda (t+s)}}{e^{-\lambda t}} = e^{-\lambda s} $$
The right-hand side does not contain $t$. What is left always has the same distribution, with mean $1/\lambda$. Anyone who says "another hour" at 9, at 10 and at 11 is acting as if the outage were like that, without memory. It may be true in a process where everything depends on an outside event that arrives at random. In the outages examined by Davidovič, the shape suggests something else: after a certain point the rate falls, and what is left grows. The honest repetition would be "another hour and a half".
:::

::: exercicio 6. Rewrite the statement
At 2 pm, a university published: "Please be informed that, owing to a momentary instability in our servers, some users may be experiencing difficulties. Our team is already working on it and the service will be restored shortly. Thank you for your understanding." The enrolment deadline is 6 pm. Nobody has been able to log in since 1.10. At 1.50, the registry decided to extend the deadline to midday the next day. Find five defects and rewrite it.
:::

::: solucao
(1) There is no time. (2) "Momentary instability" is a hypothesis and a forecast in two words. (3) "Some users may" contradicts the checked fact: nobody can get in. (4) "Shortly" is not a commitment. (5) The only information that changes the reader's life, the extension, was left out.

"**2 pm. The enrolment deadline has been extended to midday tomorrow.** The portal has been down for everyone since 1.10 pm. If you have not finished, you will not lose your place and you do not need to come to the registry. We do not yet know the cause. Next update: 2.45 pm, on this page and at the entrance to the three buildings." The notice begins with the decision, because that is what lets the person walk away from the screen.
:::

## A qualifying case: the city's water
::: exercicio 7. Thirty minutes, three pressures
You are in charge of communication at a fictional water company. It is **6.30 am** on a Wednesday. Facts on the sheet:

- 6.05: the chlorine sensor at the North station fell to zero. Checked by the operator on shift, who saw the panel.
- 6.12: the chemist on call thinks the sensor is faulty; it happened in March and in June. A manual measurement has been requested. Result expected at **7.10**.
- The North station serves 60,000 people, a hospital and eleven schools. The schools open at 7.
- At 6.20, a resident posted a photograph of yellowish water. Nobody knows the street. It already has 900 shares.
- The director writes: "Do not release anything until we have the lab result. A false alarm cost us dearly in June."
- The head of the hospital asks, by telephone, whether the water can be used in the 7 o'clock dialysis session.
- The sensor's record: of 14 falls to zero in the last three years, 12 were faults and 2 were a real lack of chlorine.

Write: (1) the decision at 6.30 and what goes to each recipient; (2) the argument, with numbers, against or in favour of the director; (3) what happens at 7.10 under each result; (4) what changes in the house rules afterwards.
:::

::: solucao One defensible answer, with comments
**(1) Decision.** Separate by severity and by ability to act. The hospital gets a telephone call **now**: "the sensor reads zero; we do not know whether it is faulty; the manual result comes at 7.10; call on your reserve and on the team that looks after the dialysis water". Decisions about patients belong to the clinical team, and it can only decide well if it knows now. The schools get a message before 7: use bottled or stored water until further news at 7.15. The public gets one at 6.40: "The chlorine sensor at the North station failed at 6.05. We are checking whether the problem is the device or the water. Until 7.15, as a precaution, drink boiled or bottled water in the districts listed. Washing and cleaning can continue. Next update: 7.15." The photograph is answered with a request: street and time. Instructions on water use must be the ones the health authorities approved beforehand; here they are illustrative.

**(2) The argument.** The chemist is probably right: 12 in 14 falls, 86%, were faults. The director uses that number to stay silent. The right number for the decision is the other one: 2 in 14, about 14%. The comparison is between two errors. Warning for nothing costs 35 minutes of boiled water for 60,000 people and a little trust. Silence when it is real exposes 60,000 people, with a hospital among them. If $D$ is the harm of silence and $A$ the cost of a needless warning, warning pays when $0.14\,D > 0.86\,A$, that is, when the harm is more than six times the cost of the warning ($12/2 = 6$). Anyone defending silence has to maintain that it is not. And the worry about the false alarm is legitimate: the answer to it is **doubt stated**, and not silence. With 14 cases, the true rate may be quite different; that strengthens the case for caution.

**(3) At 7.10.** *Fault:* "7.15. The manual measurement showed normal chlorine. The water is safe to drink. The sensor will be replaced today." Same channels, same voice, without deleting the earlier one. The hospital is told first. *Real lack:* the instruction stands, gains an area and a time for review, and the authorities come in. The 6.40 message needs no retraction in either case. That is the test of a good first-hour text. *Late result:* the 7.15 update goes out all the same.

**(4) Afterwards.** Agree with the hospital a direct line and a rule that needs no consultation: sensor at zero, warning within five minutes. Write the text beforehand. Repair the sensor that keeps failing: 12 false alarms taught a competent chemist to distrust the device, and the next fall may be the real one.

**Another answer stands up:** warn only the hospital and the schools at 6.30, and the public at 7.15, with the result in hand. The argument is that 35 minutes of boiling for 60,000 people, repeated at every false alarm, uses up the compliance that will be needed on the real day. It is a serious position if the text says what it would do should the photograph of yellow water acquire a street before 7.10.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Recipients | One text for all | Hospital before the public | Orders by severity and by power to act |
| Numbers | "It is nearly always a fault" | Uses the 14% | Compares the two errors and says what 14 cases do not guarantee |
| Doubt | Hides it or dramatises it | Says it is not known | Gives a time, a reversible instruction and what would change it |
| Correction | Not foreseen | A text for one result | A text that needs no retraction under either |
| People | The director is the villain | Recognises the director's fear | Turns the June alarm into a change of rule |

## For Monday: one sheet, made on a calm day
What follows fits into forty minutes with three people: one who repairs, one who serves the public and one who decides.

1. **Threshold.** How many minutes and how many people call for the first message?
2. **Voice.** Who writes, who stands in and what may that person publish **without asking permission**?
3. **Rhythm.** How often, and who sets the alarm?
4. **Place.** Where does the news live, and does that place survive the fall of the system?
5. **Statuses.** The five agreed statuses and who moves from one to the next.
6. **Correction.** If the warning itself is wrong, how and through whom does the repair go out?
7. **The absent.** Who receives nothing through any of these channels?

The weight of evidence behind each item is uneven. Separating the speaker from the repairer and agreeing times are supported by official inquiries and repeated practice, with no experiment. Stating the doubt with a size has good experiments, on another subject. The five statuses are this lesson's proposal.

## A research project that fits in a term
**Question.** Do incident updates that say what has been ruled out reduce requests for support, compared with those that say only "we are still working on it"?

**Method.** A study of public status pages. Gather the texts of incidents from 10 to 20 services that publish their history. Two people classify each update, without conferring: it brings a new fact, something ruled out, an alternative, a forecast, a commitment with a time, none of these. Measure the agreement between them. If a partner organisation accepts, cross it with the number of support requests per minute.

**Analysis.** For each incident, compare the 15 minutes after each update with the 15 before it, within the same incident. That way, large and small incidents are not mixed.

**Threats to validity.** The team may publish more detail precisely when the end is near, and then requests would fall anyway. Compare updates from the same relative moment of the incident. Those who publish a history may communicate better than average. And a request is not confusion: some people give up without calling.

**Ethics.** Public texts may be analysed. Support data only in aggregate, with no names or content of conversations.

# lembrar
## What is firm and what is a bet
| Statement | Standing |
|---|---|
| Information that does not change the choice does not improve the choice | Proved in this lesson |
| If the ending rate falls, what is left grows | Proved; that it does fall in system outages is suggested by data from four companies |
| The time of least cost is a quantile, and not the likeliest time | Proved, if both costs are proportional to the error |
| A numerical range barely shakes trust | Measured with thousands of people, on public statistics |
| Stating the doubt protects when the news changes | Measured in two experiments about vaccines |
| A correction does not erase everything | Measured in a meta-analysis, with a small residual effect |
| An agreed rhythm reduces the harm of an outage | Recommended by an official inquiry; in this search we found no experiment |
| Interruptions make the repairer slower | Did not appear in the study we read; more stress did |

The last two rows are the most quoted in training courses and the least demonstrated. Go on doing both. Only do not say that science has proved them.

## What is in dispute today
::: debate Speak early or speak correctly?
**Speak early.** The CDC manual puts "be first" before "be right", because the first source often becomes the preferred one [@cerc2018, p. 3]. The air traffic panel sided with those who asked for a warning even at the risk of a needless alarm [@caa2024, p. 20].

**Speak correctly.** Hawaii is the opposing argument. A quick, wrong warning cost 38 minutes of fear and, as measured on social networks, days of anxiety.

**Where each is right.** The two sides quarrel because they treat the message as one block. Separated into kinds, the quarrel shrinks: checked facts go out early, commitments too, hypotheses wait. One true conflict is left, when the hypothesis is serious and there is no time to check. In that case the doubt goes out with it, and the instruction has to be the safest one for every possible cause.
:::

::: debate Is a vague time a polite lie?
Gad Allon, Achal Bassamboo and Itai Gurvich modelled a firm that says only "high demand" or "low demand", with nobody able to check. The model shows that even such loose talk can help both sides, under certain conditions, because the firm also loses when it lies too much [@allon2011, abstract]. Qiuping Yu, with two of them, looked at data from a call centre and concluded that very detailed announcements may not be necessary [@yu2017, abstract].

**Against** stands the common sense of anyone who waits and the measured preference for knowing the worst case [@kagan2026, p. 25]. The two fit together: few words are enough if they are reliable and speak of the long side. "It may go past midday" has five words.
:::

::: debate Should a machine write the first message?
A language model turns Vera's sheet into seven lines within seconds, in three languages. It also turns a hypothesis into a fluent statement without warning. The risk is exactly what this lesson tries to avoid: erasing the difference between the four sentences. A prudent use, which is the lesson's proposal: the machine receives **only** the rows marked "goes out", and a person checks the time and each fact before publishing. In this search we found no study comparing incident statements written with and without such help.
:::

## Open questions, and how to investigate each
::: aberto What happens if the range is wrong as well?
Kerr and colleagues ask whether admitting uncertainty still protects the speaker when the true value falls **outside** the announced range [@kerr2023]. Batteux and colleagues have a favourable clue, from a single case. **How to investigate:** an experiment with service notices, three widths of range and an end inside or outside it. **Data:** trust in the next message and the choice between waiting and leaving. **Threat:** in the laboratory nobody misses the coach. **What would change the conclusion:** if a broken range costs as much as a broken time, prudence would mean stating only the long side.
:::

::: aberto Does the shape of the long wait change what we should say?
Kagan and colleagues show that two waits with the same mean and the same variation are felt differently, depending on whether the worst case is rare and distant or likely and near, and note that the decision to reveal that shape is still a delicate one for the provider [@kagan2026, p. 4, 27]. **How to investigate:** repeat it with people who are already waiting, and not choosing beforehand. **Threat:** those already waiting have invested time and may judge differently.
:::

::: aberto How do people react to an emergency on social networks?
The CDC researchers end by asking for more studies of human reactions to emergencies in the age of social networks, so that messages protect lives [@murthy2019]. **How to investigate it in Brazil:** compare questions asked on networks during power cuts before and after the rule requiring notice within an hour. **Data:** the share of messages asking whether it is widespread, when it will be back and whom to ring. **Threat:** weather and the size of failures change from year to year, and those without power also run out of battery.
:::

## What would make this lesson change its advice
If an experiment in a real service showed that updates with no news increase requests instead of reducing them, the fixed rhythm would give way to "speak when there is something". If the duration of outages proved predictable within the first ten minutes, giving a time would no longer be reckless. And if the public came to treat every doubt as weakness, measured in action and not in opinion, candour would still be the right thing to do, with another argument: that people are entitled to know what is not known.

## Take this with you on Monday
- **When someone says "it is such and such":** "did you see it, or do you think so? What test would bring it down?".
- **When they ask what time it will be back:** "how long did the last ones that got this far take?".
- **When they want to wait for the cause:** "does the cause change what the person should do?".
- **When the update comes in empty:** "what have we ruled out, what still works and what time do we come back?".
- **When everything is calm:** "if our own warning is wrong, how does the correction go out?".

The last is the only one that cannot be answered on the spot.
