# ideia
## The failure is given; only the cause is open
Three questions look alike and ask for different work.

| Question | What it fixes | What it looks for |
|---|---|---|
| "What could go wrong?" | nothing | possibilities, each with its own doubt |
| "What is the worst case?" | the size of the damage | an extreme scene |
| "It failed. What happened?" | the failure, as a fact | a story that leads from today's plan to that point |

The third is the premortem. The person who created the technique, the psychologist Gary Klein, considers it a mistake to swap it for the first. In his version, a crystal ball that never fails shows that the plan has turned into a fiasco, and each person has two minutes to write down why [@klein2021].

::: definicao Premortem
Let $F$ be the fact "the project failed" and $C_1, C_2, \dots$ the possible causes. The exercise **assumes** $F$ and asks for causes $C_i$ that explain it. The result is a list, with actions.

By Bayes' rule, the weight of a cause within the failure is

$$ \Pr[C_i \mid F] = \frac{\Pr[F \mid C_i]\,\Pr[C_i]}{\Pr[F]} $$

The exercise talks about the left-hand side. It does not report $\Pr[F]$, the chance of failing, because it began by assuming that it equals 1.
:::

The formula is this lesson's, not Klein's. It prevents a common mistake. After forty minutes of talking about disaster, the group leaves with the feeling that disaster has become more likely. Nothing in the exercise measured that. What grew was the number of paths that someone can describe. If Rita, Davi and Noa want to know the chance of rain on 5 June, they need another source, such as the town's weather records.

## A 1989 experiment, and what it did not measure
The idea behind the technique has a name: **prospective hindsight**. You travel to the future in thought and look back. In 1989, Deborah Mitchell, Edward Russo and Nancy Pennington separated two things that usually come together: time (is the event in the future or in the past?) and certainty (did it happen, or might it?) [@mitchell1989].

Time had little influence. Certainty had a great deal. Faced with a sure event, explanations became longer, held a larger share of reasons told as episodes, and were more often in the past tense. A second experiment suggested that the difference did not come from spending more time explaining. It came from the *kind* of explanation people chose [@mitchell1989].

A rule and a caution follow.

**The rule.** The word that does the work is "failed". Saying "imagine 6 June" without saying that it went wrong supplies the time and leaves out the certainty. Rita was right to insist: "not what could go wrong, but what happened".

**The caution.** A longer and more concrete explanation is not a more *correct* one. The abstract of the study speaks of the form of the reasons, not of how many proved true. When a text says that the technique "raises the ability to predict by so many per cent", ask what was counted. We read the abstract, not the full article, and so this lesson claims only what is in it.

## From home remedy to famous technique
Klein says he invented the exercise about thirty years before 2021, to reduce problems in his own company's projects, with no larger ambition. It later reached boardrooms, wildland firefighting, the United States Army and the financial markets, encouraged by Daniel Kahneman and Richard Thaler [@klein2021].

The script changed along the way, and the changes tell what was failing.

| Step | In the original version | What was added, and why |
|---|---|---|
| prepare | the group already knows the plan | |
| assume | the crystal ball shows a fiasco | |
| write | two minutes, each person alone | |
| read | one reason at a time, in rounds, starting with the leader | |
| act | | two more minutes: "what can **I** do?", to reduce discouragement |
| weigh | | likelihood, impact and ease of prevention |

The table sums up the author's own account [@klein2021]. Notice the second-to-last row: action came in later. For years, the famous technique could end as a list of fears on the wall.

Notice the fourth row too. Klein has the leader speak first, as an example of candour. The lesson returns to this, because there is a reason to do the opposite.

## The relatives, and what each one sees best
| Practice | Starts from | Sees well | Sees badly |
|---|---|---|---|
| Risk list ([aula:raid], [aula:registrorisco]) | what is already known | what repeats across projects | what is new in this one |
| Risk families ([aula:riscoarq]) | ready-made categories | the family nobody mentioned | what falls between two families |
| Failure mode analysis | each step of the process | detail by step | what is not a step, such as the queue outside |
| Devil's advocate ([aula:discordar]) | one person in the role of critic | the weak argument | what that person does not know |
| The outside view ([aula:atraso]) | what happened to similar projects | the probable size of the delay | the specific cause here |
| **Premortem** | the failure that has already happened | what one person knows and has not said | what nobody in the room knows |
| Retrospective ([aula:retro]) | what really happened | the real cause | it only arrives afterwards |

There is a near twin that is hardly ever cited outside its own field. The United States government's manual of analytic techniques, from 2009, describes the **"What if?"** analysis: assume that the event has already occurred, think backwards in concrete terms and produce a list of **signs** that would let you notice its beginnings, to be checked from time to time [@primer2009, p. 24]. The reason is the same: the discussion stops being "will it or won't it happen" and becomes "how would it happen". The useful difference is at the end. The manual comes out with signs to watch, and the premortem usually comes out with tasks. This lesson's sheet asks for both.

The last cell in the row in bold is the most important one in this lesson. The exercise **gathers knowledge that is already in the room**. Noa knew about the two steps at the gate. The premortem did not discover the steps: it created a moment in which saying so was the task, not an interruption.

The main limit comes from that sentence. If nobody in the room uses a wheelchair, or has a brother who does, the sheet comes out without the steps, however well the session is led. Whom you invite decides more than how you ask.

## What stays with the neighbouring lessons
Keeping and following up the assumptions and risks that come out of this is the work of the notebook in [aula:raid]. The four families of architecture risk are in [aula:riscoarq]. Looking back after the fact is [aula:retro]. Bringing people along with the change that the plan asks for is the next lesson, [aula:mudar]. What stays here is the part in the middle: getting a group that believes in the plan to see, for forty minutes, what each person already suspects.

# imagine
The camping trip gets three things right. The family pretends to be **back already**, and so each remark is an episode, not a fear. Each person remembers what is theirs: whoever slept by the wall remembers the groundsheet, whoever cooked remembers the tin opener. And the bag can still be changed.

It misleads in three others.

**Everyone wants the same trip.** Nobody in the living room gains from a wet tent. In an organisation, someone sold that deadline, someone chose that supplier, and someone hopes for a promotion through the project. Saying "the supplier was late" can sound like "you chose badly". The family does not bear that cost, and the working group does.

**The bag takes everything.** Groundsheet, tin opener and coat all fit. At the party, the money for all four repairs would be £1,800, and there is £1,000. The exercise produces more causes than funds. Choosing between them is another job, which "Watch it unfold" handles with numbers.

**The family has camped before.** The causes come from memory. Someone who has never camped imagines a bear and forgets the groundsheet. In a project that has never been done, the exercise gives back what the group lived through in *other* projects, dressed in this one's clothes. That helps, and it does not cover what is truly new.

# preveja
## What is not on the paper vanishes from the mind
The question in the short part is how many causes only one person saw. There is another, harder one: looking at a list of causes, can you tell the size of what is missing from it?

Baruch Fischhoff, Paul Slovic and Sarah Lichtenstein tested this with a situation every driver knows: the car that will not start. One group saw a diagram with six types of cause and a seventh branch, "all other problems". Another group saw the same diagram with three branches fewer. Both estimated how much of the failures belonged to each branch [@slovic1980, p. 8, 9].

If people noticed the gap, the "other" branch would grow until it absorbed what had vanished. In the full diagram it held 7.8%. With starting system, ignition and mischief removed, it should have gone to 46.8%. It went to 14% [@slovic1980, p. 9].

```svg alt="Two pairs of bars: drivers should have given 46.8% to other problems and gave 14%; mechanics should have given 44.1% and gave 21.5%" legenda="How much people gave to the “all other problems” branch after three branches had vanished from the diagram. The dashed bar is what they would have given had they noticed the gap. Data from Slovic, Fischhoff and Lichtenstein (1980)."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="14" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Ordinary drivers</text><text x="100" y="67" font-size="15" fill="#a9b7c6" text-anchor="end">expected</text><rect x="110" y="52" width="205.92000000000002" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="323.92" y="67" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">46.8%</text><text x="100" y="93" font-size="15" fill="#a9b7c6" text-anchor="end">given</text><rect x="110" y="78" width="61.60000000000001" height="20" rx="3" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="179.60000000000002" y="93" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">14.0%</text><text x="14" y="132" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Mechanics</text><text x="100" y="173" font-size="15" fill="#a9b7c6" text-anchor="end">expected</text><rect x="110" y="158" width="194.04000000000002" height="20" rx="3" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="312.04" y="173" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">44.1%</text><text x="100" y="199" font-size="15" fill="#a9b7c6" text-anchor="end">given</text><rect x="110" y="184" width="94.60000000000001" height="20" rx="3" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="212.60000000000002" y="199" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">21.5%</text></svg>
```

The test was repeated with professional mechanics, with about fifteen years of experience on average. "Other" should have reached 44.1% and stopped at 21.5%. Experience was little help in noticing what was missing [@slovic1980, p. 12]. The groups of mechanics were small, with 13 and 16 people, and the figures are averages.

There is a second finding, more useful still. People who saw the pruned diagram judged it *less likely* that the car would fail [@slovic1980, p. 9]. A short, well-drawn list does more than forget causes: it reassures.

That is what happens with the file called "last year's risks". It has columns, colours and owners. It looks complete. This is why the lesson recommends using it **after** writing in silence, and never before.

## In a group, we talk about what everyone already knows
The second mistake in prediction is to think that gathering people gathers what they know.

Li Lu, Connie Yuan and Poppy McLeod brought together 65 studies in which the necessary information was shared out among the participants, with 3,189 groups. The groups mentioned information common to everyone far more than information held by one person: the difference was two standard deviations. When the right answer depended on joining the pieces, they were eight times less likely to find it than groups in which everyone knew everything [@lu2011].

Translate that to the square. The rain is common information. The gate with steps belongs to Noa alone. In an open conversation, the rain gains talking time because it is common, and each repetition makes it seem more important. The steps depend on Noa interrupting a conversation that is going well.

The data also say what helps. The quality of the decision followed the share of exclusive information that reached the table. *Coverage* weighed more than the proportion of time spent on it [@lu2011]. For whoever leads the session, this means: have every paper read once, even quickly, before discussing any of them.

## Planning together can make the plan more optimistic
The third mistake is to expect the group to correct each person's optimism. Roger Buehler, Deanna Messervey and Dale Griffin compared time predictions made in a group with those made by people alone. The group's were more optimistic. Discussion increased attention to the factors that would lead the task to go well [@buehler2005].

Seen from inside, it makes sense. The meeting exists *in order to* make the plan, and every useful remark is a way forward. An objection looks like a step back. The premortem does not make people more pessimistic by nature. It changes the task, and with it what counts as a useful remark. For forty minutes, helping means finding the flaw.

# rodar
## How many causes did nobody see?
The three people's sheet has four causes. The question that reassures or alarms is a different one: how many were left out? Counting what nobody wrote seems impossible. There is a way, and it comes from people who count fish and butterflies.

The intuition is this. If each cause was remembered by almost everyone, the list is near its end. If almost all were remembered by one person only, the group cast its net a few times in a full lake. The causes named once and twice inform us about those named zero times. The ones named by many, such as the rain, tell us almost nothing [@chao2017, p. 11].

::: teorema A floor for what was missed
There are $m$ people writing without talking to each other. Cause $i$ is remembered by each person with chance $p_i$, the same for all. Let $Q_0$, $Q_1$ and $Q_2$ be the numbers of causes remembered by zero, one and two people. Then, on average,

$$ E[Q_0] \;\ge\; \frac{m-1}{m}\cdot\frac{E[Q_1]^2}{2\,E[Q_2]} $$
:::

::: demonstracao By the Cauchy-Schwarz inequality
The chance that cause $i$ is remembered by exactly $k$ people is $\binom{m}{k}p_i^k(1-p_i)^{m-k}$. Adding over the causes:

$$ E[Q_0]=\sum_i (1-p_i)^m, \quad E[Q_1]=m\sum_i p_i(1-p_i)^{m-1}, \quad E[Q_2]=\frac{m(m-1)}{2}\sum_i p_i^2(1-p_i)^{m-2} $$

Take $a_i=(1-p_i)^{m/2}$ and $b_i=p_i(1-p_i)^{(m-2)/2}$. The product is $a_ib_i=p_i(1-p_i)^{m-1}$. The inequality $(\sum a_ib_i)^2\le\sum a_i^2\sum b_i^2$ gives

$$ \left(\frac{E[Q_1]}{m}\right)^2 \le E[Q_0]\cdot\frac{2\,E[Q_2]}{m(m-1)} $$

Isolate $E[Q_0]$ and simplify $m(m-1)/m^2=(m-1)/m$. ∎
:::

The result is Anne Chao's, from 1987. The presentation we follow is the review that she and Robert Colwell wrote thirty years later [@chao2017, p. 10, 11]. When nothing was named exactly twice, $Q_2=0$ and the fraction does not exist. The version used in that case replaces $Q_1^2/(2Q_2)$ with $Q_1(Q_1-1)/2$ [@chao2017, p. 11].

On the party sheet, $m=3$, $Q_1=3$ (sound, toilets, wheelchair) and $Q_2=0$. The floor is $\frac{2}{3}\times\frac{3\times 2}{2}=2$. **Four causes on paper suggest at least two more that nobody wrote.**

The program repeats the sum and applies it to a real case, told straight afterwards.

```python rodar
def unseen(named_by, m):
    q1 = named_by.count(1)
    q2 = named_by.count(2)
    trim = (m - 1) / m
    if q2 > 0:
        return trim * q1 * q1 / (2 * q2)
    return trim * q1 * (q1 - 1) / 2


party = {"rain": 3, "sound": 1, "toilets": 1, "wheelchair": 1}
counts = list(party.values())
u = unseen(counts, 3)
print("causes on the sheet:", len(counts))
print("floor for those nobody saw:", round(u, 1))

# English clinic: two groups, 61 and 72 risks
a, b = 61, 72
shared = ((17 + 11 / 2) + (16 + 14 / 2)) / 2
total = (a + 1) * (b + 1) / (shared + 1) - 1
seen = a + b - shared
print("risks in common:", shared)
print("seen by someone:", round(seen))
print("estimated total:", round(total))
```

## The real case: two groups, one service, 190 risks
Henry Potts and colleagues ran the experiment that is missing in almost every company. They brought together two groups from the same English health service, which monitors patients' blood clotting. Each group had five people, with the same professions. One used a method of "what if..." questions, in two hours. The other used a detailed analysis of failures by step, in six hours, lunch included [@potts2014].

The first found 61 risks. The second, 72. Less than half of each list appeared in the other. The authors applied the fish-counting reasoning, treating a partial match as half, and reached about 190 risks in total [@potts2014]. Two careful groups would have seen 110, with some 80 still missing.

```svg alt="Two circles that barely overlap: 61 risks in one, 72 in the other, about 23 in common; around them, dots standing for about 80 unseen risks" legenda="Each circle is one group's list for the same service. The middle piece is what both saw. The dots outside are an estimate. Data from Potts and others (2014); drawing made for this lesson, not exactly to scale."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><rect x="8" y="8" width="384" height="236" rx="14" fill="#0f1419" stroke="#5b6b7d" stroke-width="2" stroke-dasharray="6 5"/><circle cx="105" cy="61" r="3" fill="#5b6b7d"/><circle cx="44" cy="111" r="3" fill="#5b6b7d"/><circle cx="350" cy="178" r="3" fill="#5b6b7d"/><circle cx="82" cy="62" r="3" fill="#5b6b7d"/><circle cx="337" cy="59" r="3" fill="#5b6b7d"/><circle cx="190" cy="59" r="3" fill="#5b6b7d"/><circle cx="356" cy="189" r="3" fill="#5b6b7d"/><circle cx="347" cy="140" r="3" fill="#5b6b7d"/><circle cx="338" cy="186" r="3" fill="#5b6b7d"/><circle cx="313" cy="51" r="3" fill="#5b6b7d"/><circle cx="37" cy="149" r="3" fill="#5b6b7d"/><circle cx="379" cy="77" r="3" fill="#5b6b7d"/><circle cx="346" cy="61" r="3" fill="#5b6b7d"/><circle cx="42" cy="82" r="3" fill="#5b6b7d"/><circle cx="35" cy="161" r="3" fill="#5b6b7d"/><circle cx="343" cy="204" r="3" fill="#5b6b7d"/><circle cx="27" cy="93" r="3" fill="#5b6b7d"/><circle cx="368" cy="174" r="3" fill="#5b6b7d"/><circle cx="139" cy="46" r="3" fill="#5b6b7d"/><circle cx="36" cy="72" r="3" fill="#5b6b7d"/><circle cx="373" cy="115" r="3" fill="#5b6b7d"/><circle cx="95" cy="54" r="3" fill="#5b6b7d"/><circle cx="40" cy="72" r="3" fill="#5b6b7d"/><circle cx="35" cy="126" r="3" fill="#5b6b7d"/><circle cx="376" cy="124" r="3" fill="#5b6b7d"/><circle cx="33" cy="115" r="3" fill="#5b6b7d"/><circle cx="31" cy="87" r="3" fill="#5b6b7d"/><circle cx="71" cy="53" r="3" fill="#5b6b7d"/><circle cx="354" cy="139" r="3" fill="#5b6b7d"/><circle cx="377" cy="112" r="3" fill="#5b6b7d"/><circle cx="344" cy="154" r="3" fill="#5b6b7d"/><circle cx="198" cy="60" r="3" fill="#5b6b7d"/><circle cx="344" cy="199" r="3" fill="#5b6b7d"/><circle cx="364" cy="56" r="3" fill="#5b6b7d"/><circle cx="146" cy="136" r="74" fill="#1b2f4a" fill-opacity="0.75" stroke="#6aaeff" stroke-width="2.5"/><circle cx="254" cy="136" r="79" fill="#3a3216" fill-opacity="0.75" stroke="#facc15" stroke-width="2.5"/><text x="118" y="132" font-size="22" fill="#6aaeff" text-anchor="middle" font-weight="700">61</text><text x="121" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">questions</text><text x="278" y="132" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">72</text><text x="278" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">by step</text><text x="198" y="142" font-size="18" fill="#e6edf3" text-anchor="middle" font-weight="700">~23</text><rect x="110" y="218" width="180" height="22" rx="4" fill="#0f1419" stroke="none" stroke-width="2"/><text x="200" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">~23 on both lists</text><rect x="60" y="14" width="280" height="26" rx="4" fill="#0f1419" stroke="none" stroke-width="2"/><text x="200" y="32" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">about 80 risks nobody saw</text></svg>
```

Three details of that study are worth a whole meeting.

- The twelve most serious hazards in the long analysis had no full match in the short list [@potts2014].
- The problem that incident investigations had already pointed out, communication with other services, hardly appeared on either list [@potts2014].
- One group raised whether patients understood their treatment. The question was "parked", because it did not fit the structure of the method, and was left out of the result [@potts2014].

The study has limits that the authors state: one service, one session per method, the same team leading both. And neither method was a premortem. What it supports is more general: **one good session sees a part**. The final number also depends on the assumptions behind the sum. Read "190" as "far more than 110".

## Where the model misleads
The assumption that "each cause has the same chance of being remembered by any person" is false in every working group. It is false even at the party.

For the wheelchair, the chance of Noa remembering was almost 1, because the brother was left outside. Rita's and Davi's was almost zero. The sum treats the cause as "little remembered in general". In truth it is **well remembered by those who lived it**.

That changes the advice. Under the model's assumption, if you want to see more, you invite more people. If each person remembers a cause with chance $p=0.3$, the chance that someone remembers is $1-(1-p)^m$:

| People | 1 | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|
| Someone remembers | 30% | 51% | 66% | 83% | 94% |

The curve climbs fast and tires. It is where the idea that five people are enough comes from.

Now change the assumption. Suppose the chance is 0 for anyone who has never needed a ramp. Eight organisers without that experience reach $1-(1-0)^8=0$. **Inviting more people of the same kind multiplies by zero.** The gain comes from one different person, not from the ninth similar one.

```svg alt="Eight similar people have no chance of recalling the local cause; five similar people and one resident have 80 per cent" legenda="The cause is local: only people who live by the square know it. Compare the top and bottom groups. The green person changes more than three blue ones do. Invented numbers."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="14" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Eight people from the organisation</text><circle cx="28" cy="50" r="9" fill="#6aaeff"/><path d="M15 77q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="60" cy="50" r="9" fill="#6aaeff"/><path d="M47 77q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="92" cy="50" r="9" fill="#6aaeff"/><path d="M79 77q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="124" cy="50" r="9" fill="#6aaeff"/><path d="M111 77q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="156" cy="50" r="9" fill="#6aaeff"/><path d="M143 77q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="188" cy="50" r="9" fill="#6aaeff"/><path d="M175 77q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="220" cy="50" r="9" fill="#6aaeff"/><path d="M207 77q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="252" cy="50" r="9" fill="#6aaeff"/><path d="M239 77q0-15 13-15t13 15z" fill="#6aaeff"/><text x="330" y="58" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">0%</text><text x="330" y="80" font-size="15" fill="#fb8b8b" text-anchor="middle">recall it</text><path d="M14 100H386" stroke="#2f3b48" stroke-width="2"/><text x="14" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Five, plus one resident of the square</text><circle cx="28" cy="152" r="9" fill="#6aaeff"/><path d="M15 179q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="60" cy="152" r="9" fill="#6aaeff"/><path d="M47 179q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="92" cy="152" r="9" fill="#6aaeff"/><path d="M79 179q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="124" cy="152" r="9" fill="#6aaeff"/><path d="M111 179q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="156" cy="152" r="9" fill="#6aaeff"/><path d="M143 179q0-15 13-15t13 15z" fill="#6aaeff"/><circle cx="188" cy="152" r="9" fill="#34d399"/><path d="M175 179q0-15 13-15t13 15z" fill="#34d399"/><rect x="168" y="134" width="40" height="52" rx="8" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="4 4"/><text x="330" y="160" font-size="24" fill="#34d399" text-anchor="middle" font-weight="700">80%</text><text x="330" y="182" font-size="15" fill="#34d399" text-anchor="middle">recall it</text></svg>
```

The question behind the invitation stops being "how many?". It becomes: "who lives a part of this project that none of us lives?". Whoever cleans the square, sets up the stage, comes by bus, answers the phone the next day.

## £1,000 for four causes
The decision in the short part offers three proposals. A computer would find two more that fit the money, such as ramp with generator. Which is best? A sum needs two more numbers for each cause: the chance of it happening and how many people it reaches. All those below are invented.

| Cause | Action and price | Chance | People reached | Chance × people |
|---|---|---|---|---|
| rain | sports hall, 600 | 30% | 200 | 60 |
| too few toilets | two more, 400 | 80% | 40 | 32 |
| sound | test the generator, 500 | 25% | 80 | 20 |
| steps at the gate | ramp, 300 | 100% | 12 | 12 |

```python rodar
from itertools import combinations

price = {"hall": 600, "toilets": 400, "ramp": 300, "generator": 500}
reaches = {"hall": 200, "toilets": 40, "ramp": 12, "generator": 80}


def best(chance, required=()):
    options = []
    for n in range(1, 5):
        for group in combinations(price, n):
            if sum(price[x] for x in group) > 1000:
                continue
            if any(x not in group for x in required):
                continue
            gain = sum(chance[x] * reaches[x] for x in group)
            options.append((round(gain), group))
    return max(options)


chance = {"hall": 0.3, "toilets": 0.8, "ramp": 1.0, "generator": 0.25}
print("rain 30%:", *best(chance))
print("with ramp:", *best(chance, ["ramp"]))
dry = chance | {"hall": 0.05}
print("rain 5%:", *best(dry))
print("with ramp:", *best(dry, ["ramp"]))
```

Read the output in two passes.

**First pass.** With a 30% chance of rain, the best package is hall and toilets. If the forecast falls to 5%, the hall goes and toilets with generator come in. The recommendation depends on a number that nobody in the room knows. If you can gather only one piece of data before spending, gather that one.

**Second pass.** In the two unrestricted answers, the ramp does not get in. It answers the only *certain* cause, and still it loses, because it reaches twelve people. The sum is correct. It is the criterion that hides a choice: it trades twelve people **left outside** for forty people **in a queue**. They are harms of different kinds, added up as if they were the same.

The repair is to put the condition before the sum: first, nobody is left out; then, as much as possible with what remains. That is what the word `required` does in the program. The package becomes hall and ramp, or toilets and ramp if rain is unlikely.

In Brazil, the condition is more than a preference. The Brazilian Inclusion Law guarantees disabled people the right to culture and leisure on equal terms, with access to spaces that offer cultural services or events [@lbi2015, art. 42]. What this demands of a particular party depends on the place and on who organises it, and is a question for the local council or for a lawyer. The reasoning holds beyond the law: **some causes are limits, not terms in a sum**. People's safety, legal duty and exclusion come in before the arithmetic.

The same caution applies when people are replaced by scores from 1 to 5. What happens to those scores is in [aula:matrizrisco].

# linhas
## Why each person writes before anyone speaks
The fourth line of the sheet, "nobody talked before writing", is the one with most research behind it. And it was born of a riddle.

In the 1950s, group brainstorming became famous. Experiments went on to show something else: adding up the ideas of people who work **alone** yields more than bringing the same people together. Brian Mullen, Craig Johnson and Eduardo Salas combined the studies and confirmed the loss in quantity and in quality. It was greater in larger groups, when the experimenter was present, and when ideas were said aloud instead of written down [@mullen1991].

Michael Diehl and Wolfgang Stroebe went after the reason, with four experiments. There were three suspects: leaning on the efforts of others, fear of being judged and **production blocking**, which means having to wait your turn. Blocking accounted for most of the loss [@diehl1987]. While Davi talks, Noa cannot. And while she waits, she forgets or gives up.

The practical conclusion is a good one. The main problem is the **queue**, not anyone's shyness. Paper and silence remove the queue without asking anyone to change their temperament.

An important reservation, because the short part exaggerates on purpose. A group linked to Klein's team compared individual and group premortems, with 43 students. It found no significant difference in the fall in confidence or in understanding of the plan [@keysor2020]. The study is too small to prove that the two are equal. It serves as a reminder that "write first" was tested mostly on ideas in general, and little on causes of failure.

There is a halfway house between writing alone and talking: **passing the paper**. Each person writes, puts the sheet in the middle of the table, picks up someone else's and adds something. Heather Gilmartin and colleagues used this in hospitals and clinics for veterans in the United States, before a programme of follow-up after discharge. In ten sessions with about ten minutes of writing, 116 professionals produced 217 unique ideas about what would make the programme fail. The yield varied a great deal: a group of two reached 7 barriers, and one of eleven reached 100 [@gilmartin2019].

The authors point to the same advantage as the experiments: nobody waits their turn. And they warn that they did not compare the method with another [@gilmartin2019]. For a group in which speaking is costly, passing the paper has one more gain. Someone who reads "the on-call team won't have access" in another person's handwriting can write "I think so too" without being the first to stand out.

## Why permission changes the sum for whoever speaks
Noa knows about the steps. In an ordinary meeting, what does she weigh before speaking? A small model helps us see. It is the **volunteer's dilemma**, by Andreas Diekmann [@diekmann1985], with letters and numbers from this lesson.

Let $q$ be the chance that speaking changes the plan, $B$ what Noa gains if it does and $S$ the social cost of looking negative. She speaks when $qB > S$. Now add the other people. If three know about the same problem, each can think "someone will say it". With $k$ people who know, each speaking with chance $r$, the chance that someone speaks is $1-(1-r)^k$.

In the equilibrium where everyone acts alike, each person is indifferent between speaking and waiting:

$$ qB - S = \left[1-(1-r)^{k-1}\right] qB \quad\Rightarrow\quad (1-r)^{k-1} = \frac{S}{qB} $$

The chance that **nobody** speaks is $(1-r)^k=\left(\frac{S}{qB}\right)^{k/(k-1)}$. With $S/(qB)=0.5$, it is 25% for two people, 35% for three and 46% for ten. **The more people know, the greater the chance that the matter dies in the corridor.** The model assumes that speaking is a favour to the group, that one voice is enough and that everyone weighs equal costs.

The premortem moves all three pieces. The cost $S$ falls, because pointing out flaws has become the task. The cost of **not** writing rises, because a blank sheet shows. And nobody waits for the others, because everyone writes at the same time. The fourth piece, $q$, does not depend on the meeting. It depends on what happened to the sheet last time.

## Why only three causes, and not twelve
The request "write down every cause you can" seems generous. It can work the other way round.

Lawrence Sanna and Norbert Schwarz asked students, before a real exam, to list three or twelve thoughts about doing well or doing badly. Thinking of **three** ways to fail had the same effect as thinking of **twelve** ways to succeed. And thinking of twelve ways to fail was equivalent to thinking of three ways to succeed [@sanna2004].

The explanation lies in the effort. Three failures come quickly, and the person concludes: "yes, that could happen". Twelve are hard to squeeze out. The difficulty becomes an argument: "if it is this hard to find reasons, it will probably go well".

The study is about a person's own performance in an exam, not about team projects. As a guide for leading the session, it suggests two precautions. Ask for two or three causes per person and let the volume come from adding them up. And stop when the round runs dry, without squeezing. That is what Rita did when she asked Noa for "one more", not "ten more".

## Does the leader speak first or last?
Here two serious pieces of advice collide.

Klein has the leader open the round, as an example of candour [@klein2021]. The version of the technique for system security, by Shamal Faily, Simon Parkin and John Lyle, does the same: it starts with the team leader or the most senior person [@faily2012, p. 2].

The argument against comes from the short part: the first voice pulls the others. And when the first voice belongs to the person who assesses your work, it pulls harder.

Both are right under different conditions. The way out lies in the order of the steps.

| Situation | Who reads first | Why |
|---|---|---|
| everyone has written, papers on the table | the leader, with a cause **that concerns them** | what the others wrote is already fixed; the example frees people |
| nobody has written | nobody: go back to the paper | any first voice becomes the anchor |
| there is fear of reprisal | someone from outside reads everything, shuffled | the boss's example does not erase what people have seen before |

The phrase "that concerns them" makes a difference. "The supplier failed", said by the boss, teaches people to point outwards. "I took three weeks to approve the contract" teaches something else. The next topic shows why this matters.

## The cause that points inwards
Linnea Gandhi, Annie Duke and Maurice Schweitzer tested the premortem with 2,345 people, in three studies registered in advance and one pilot. There were predictions about matches, fantasy football, health goals and anagrams. The comparison was with imagining success, with imagining the outcome without saying whether it was good or bad, and with doing nothing [@gandhi2021].

The exercise lowered confidence, above all against those who imagined success. And it brought a side effect: people came to blame what was **outside** their control more, such as weather and luck, and their own effort or skill less. When it came to acting to improve the outcome, there was no difference between the groups [@gandhi2021].

This is a conference poster, which we have not found published as an article. And the participants worked alone, on personal goals. Even so, it hits on something visible in any meeting room. Reread the party sheet: "it rained", "the sound failed". Who did that? Nobody.

The repair fits in one more question, in the second round: **"what did we do, or fail to do, for this to become a failure?"**.

| The cause as it came out | Rewritten with our part in it |
|---|---|
| it rained | we knew it might rain and asked for the hall only on the eve |
| the sound failed | nobody was responsible for the generator |
| there were too few toilets | we counted those who confirmed, not those who usually turn up |
| the wheelchair could not get in | we chose the gate from a photograph |

The right-hand column already contains the action. The left-hand one does not.

## From cause to an action that survives the week
A cause changes the plan only if it becomes a commitment. The most studied form is the sentence **"if X happens, I do Y"**, which ties the response to a sign. Combined with the habit of imagining the obstacle first, it was gathered in a meta-analysis with 24 comparisons and 15,907 participants. The effect on reaching goals was small to medium, $g=0.336$, with a 95% interval from 0.229 to 0.443. The authors warn that there are signs of publication bias and that the real effect may be smaller [@wang2021].

The goals were almost always individual. Carrying the number over to a project would be an exaggeration. The form, though, solves a concrete problem: "keep an eye on the weather" tells nobody when to act.

::: exemplo A completed sheet (the fictional party)
**Date of the imagined failure:** 6 June. **Who wrote:** Rita, Davi, Noa. **Who we failed to invite:** someone who cleans the square.

| Cause, with our part in it | Action | Who | By | Sign: "if..." |
|---|---|---|---|---|
| the gate has steps and nobody measured | hire the ramp | Noa | 20/05 | if the shop has not confirmed by 18/05, Noa rings the school next door |
| we counted only those who confirmed | two more toilets | Davi | 25/05 | if confirmations pass 250, ask for a third |
| hall requested late | book it | Rita | 01/06 | if the forecast on 02/06 passes 50%, change venue |
| nobody looks after the generator | **no owner** | | | Rita decides on Friday: find someone or give up the stage |

**Accepted out loud:** if the whole street loses power, the party ends early.
:::

Three parts of that sheet are often missing. **Who we failed to invite** is a reminder that the list has a hole with a name. **No owner** is a permitted state, with a date to end it. And **accepted out loud** records the risk that the group decided to run, so that nobody is blamed later for everyone's choice. Who may accept a risk on behalf of others is the subject of [aula:alcada].

## A forty-minute script
1. **Before.** Send the plan. Ask that the person leading not be the one who defends the project most.
2. **5 min.** Read aloud: "It is [date]. It failed, without any doubt. The question is why."
3. **5 min.** Silence. Two or three causes per person, on separate papers. Allow people to hand them in without reading.
4. **10 min.** Round: one new cause at a time, without debate. Note how many people wrote each one.
5. **5 min.** Second question: "what did we do for this to happen?".
6. **5 min.** Separate the limits (exclusion, law, safety) from the rest.
7. **8 min.** Choose up to five causes. For each: action, person, date and sign.
8. **2 min.** "It was wonderful. What did we do?" One sentence per person.

The last step has a cost that the lesson has to declare. In an experiment with 53 students, those who imagined success ended up more confident in the plan than those who imagined failure, and only failure differed from the group that did no exercise at all [@keysor2020]. The good story does not question the plan. This is why it comes at the end, with the actions already written, and serves to send people away willing. Putting that step earlier is a risk this lesson prefers to avoid.

## The same sheet, applied to an architecture
A fictional bank, Banco Alameda, is going to replace the system that works out card limits. The architect, Teresa, gathers six people before approving the design: development, operations, data, credit risk, customer service and the supplier.

She uses the variation proposed by Faily, Parkin and Lyle for security, with a news story in place of the generic sentence. The authors ask for a scene serious enough to matter, believable enough to be taken seriously and **vague enough to allow several causes** [@faily2012, p. 2]. Teresa's story: "Saturday, 11 a.m. Banco Alameda customers cannot pay at the supermarket till. The problem lasts all day."

Compare it with a bad scene: "the database went down and the replica did not take over". It already carries the cause. Everyone will explain the replica.

| Who wrote it | Cause | Where it lives in the design |
|---|---|---|
| operations | the on-call team had no access to the new system | nowhere |
| data | the overnight load finished at noon | the arrow between two boxes, with no time on it |
| credit risk | the limit went to zero for anyone who had moved house | a rule that only the old system knows |
| customer service | nobody knew what to answer, and the queue brought the phones down | nowhere |
| development | the payment's waiting time was longer than the till's | a default number that nobody chose |
| supplier | the automatic update went in on Friday night | a line in the contract |

The third column is what that variation contributes. After the round, the group takes the project's documents and **sticks each cause on the place in the design where it would happen**. When there is no such place, that is noted too [@faily2012, p. 2]. The examples are ours.

Two of Teresa's causes have nowhere to be stuck. The diagram was not wrong: it showed boxes and arrows, and the failure happened on call and on the phone. If she sorted the six causes into the families of [aula:riscoarq], she would see that the people family has two and that almost nothing fell under suppliers. The sorting comes **afterwards**, as a question: "in this empty family, is there really nothing, or was someone missing from the room?".

The meeting resulted in three changes to the design, one request to the customer service director and one open question about the contract. The probability of failure remained unknown, and Teresa wrote that at the top of the page.

## What to answer to the cause that hurts
The round asks those listening to keep silent, and that is hard when the cause is you. Whoever leads can agree on three permitted replies, and only three:

- "Noted. Did anyone else write something similar?" It counts people without judging.
- "What did you see that made you think of this?" It asks for a fact, not a defence.
- "Thank you. We will come back to this one when we choose." It postpones the debate without erasing the cause.

And two replies that end the exercise, even when said with a smile: "but that has already been sorted" and "that's an exaggeration". The first may even be true. If it is, the person who wrote it did not know, and that is a new cause: what was agreed did not reach the people who needed it.

## When to do it, and when it is too late
The value of finding a cause depends on what can still be changed. A short sum helps. Let $D$ be the damage if the cause happens, $p$ its chance and $c(t)$ the cost of prevention if it is discovered on day $t$. It is worth acting while $c(t) < pD$. The cost rises with time: the ramp costs 300 in May, perhaps 600 on the eve, and on the morning of the party there is no ramp at any price.

Too early fails as well. Before a plan exists, "why did it fail?" receives only general answers: not enough money, not enough people. Klein sets the meeting at the start of the project, **after** the group already knows the plan [@klein2021].

Two moments work well, and the suggestion is this lesson's:

- **When the plan exists and the money has not yet gone out.** This is the full session.
- **Before each step that cannot be undone.** Ten minutes: "this step went wrong; what was it?". Signing a contract, deleting old data and announcing a date are steps like that.

## For those who are not in the room, or do not want to speak
Done in writing, the exercise is more accessible than a meeting, as long as someone looks after a few details.

**At a distance.** A document in which everyone watches the others typing recreates the first voice. Collect by private message or form and publish everything at once.

**Without names.** It helps those who fear reprisal, and takes away your chance to ask more. A halfway house: no names on the sheet, and an invitation to approach whoever is leading, in private.

**In another format.** Offer the question in advance, accept audio or drawings and read every cause aloud. Two causes written calmly the day before are worth more than two minutes of haste. The haste is a choice about the leader's energy, not part of what makes the technique work.

**The scene is not for everyone.** Imagining disaster can be painful for someone who has lived through one. Describe the failure of the *project*, not people's suffering. Allow someone to join only for the actions.

## Checking the sheet after the end
Almost nobody goes back to the sheet when the project ends. That is where an exercise turns into learning. Compare the list with what actually happened and do two sums.

| | Was on the sheet | Was not |
|---|---|---|
| **Happened** | 4 | 6 |
| **Did not happen** | 14 | |

In this invented example, the group foresaw four of the ten problems that appeared: $4/10=40\%$ **coverage**. And of the 18 causes written, four happened: $4/18\approx 22\%$ **confirmation**.

The second sum misleads anyone who reads it in a hurry. A cause that did not happen may be an exaggeration, or it may have been **prevented by the action**. The ramp was hired, and everyone got in. So split the 14 into three: prevented, with the action that prevented it; did not happen by luck; made no sense. The split is a judgement, and two people should make it without conferring.

The first sum is the more valuable. Look at the six problems nobody wrote and ask, for each one: **did someone who was not in the room know about this?** If the answer is yes for four of the six, the next invitation has already written itself. Then take the six to [aula:retro], which deals with what to do about them.

# quebre
## What the research supports, study by study
The technique's fame is far greater than the research on it. This is the list of what we found, with what each study measured.

| Study | Who took part | What it measured | Result |
|---|---|---|---|
| Veinott, Klein and Wiggins, 2010, as told by Klein [@klein2021] | 178 students, a university's plan against a hypothetical epidemic | confidence in the plan | the largest fall came with the premortem, against free critique and pros and cons |
| Gallop, Willy and Bischoff, 2016 [@gallop2016] | teams; the abstract does not say how many | quality of the risks and of the changes to the plan | better than brainstorming |
| Peabody, 2017, three studies [@peabody2017] | 52 cadets; 72 and 82 people from a university | fouls and fixation in field exercises; number of reasons | fewer fouls in the field, with no extra time; alone, people listed no more reasons than with the "worst case" |
| Keysor and others, 2020, poster [@keysor2020] | 53 and 43 students | confidence and understanding | confidence falls; group and individual do not differ |
| Gandhi and others, 2021, poster [@gandhi2021] | 2,345 people, alone | confidence, type of cause, action | confidence falls, causes move outwards, action does not change |
| Bettin and others, 2022 [@bettin2022] | the team itself, six people | what came up | 30 failures and 33 solutions, 15 of them new to everyone |
| Gilmartin and others, 2019 [@gilmartin2019] | 116 health professionals, ten sessions | number of ideas and satisfaction | 217 unique ideas; there was no comparison |
| Roose, Lehman and Veinott, 2023 [@roose2023] | ten game teams, 68 people, a year-long project | reasons and revision of the plan | 17.8 reasons per team; few reduced the size of the game |

Three conclusions fit in that table.

**Lowering confidence is the most repeated finding.** It appears in groups and in people alone, with different authors.

**Almost nobody measured whether the project went better.** The study with cadets comes closest: timed field exercises, in which teams with a premortem committed fewer fouls [@peabody2017]. It is an encouraging result, in a short task. In this search we did not find a study that allocates work projects at random and compares time, cost or quality months later. A brief review by people who teach the technique, in 2025, also describes the research as recent and scarce [@parsons2025, p. 2].

**The people who study it tend to be the people who created or teach it.** Klein is an author of the first. Elizabeth Veinott takes part in four of the eight and works at the university where the dissertation was written. That does not invalidate anything. It calls for more care, and for studies by people with no fondness for the method.

There is also a reading detail. In the 2020 poster, the confidence test in the second experiment appears as $F(1,42)=0.85$ with $p=0.772$. The two numbers do not match: that $F$ would give a $p$ close to 0.36. It is probably a typing error, and the conclusion of "no difference" does not change. The case teaches us to redo the sum before citing a poster.

## Lower confidence is not always better confidence
Suppose the group says: "we have a 90% chance of delivering". After the exercise, it says 70%. Did it improve?

It depends on the truth. A common way to measure is the square of the distance between the stated chance and the real one.

| Real chance | Error when saying 90% | Error when saying 70% | The exercise |
|---|---|---|---|
| 60% | 0.09 | 0.01 | helped |
| 90% | 0.00 | 0.04 | got in the way |

Welton Chang, Elissabeth Berdini, David Mandel and Philip Tetlock made this criticism of the structured techniques used in intelligence analysis. They treat bias as if it ran in one direction only. Anyone pushing against overconfidence has no way of knowing whether they have gone too far and created underconfidence. For the authors, what is missing is scientific testing that shows when these techniques help and when they harm [@chang2017].

The effect may go beyond the number. Derek Koehler reviewed the studies in which people explain or imagine a possibility. The pattern is that they come to believe in it *more*, because they treat it as true for a while and set the alternatives aside [@koehler1991]. A group that spends an hour narrating the failure may leave convinced of it.

There is a direct test of a neighbouring technique. David Mandel, Christopher Karvetski and Mandeep Dhami compared intelligence analysts trained in a step-by-step method for comparing hypotheses with colleagues from the same cohort who used their own judgement. The method improved the assessment of the information. **It did not improve the probabilities**, and the group without the method was a little more accurate. What really helped was statistics: adjusting the numbers so that they added up to 100% and averaging across people cut the mean error by 61% [@mandel2018].

The premortem was not tested there. The lesson we take is about dividing the work. Use the sheet to find **causes**. For the **chance**, ask each person for a number, in secret, and take the average.

An alternative comes from another side: training the people, instead of adding an exercise. Anne-Laure Sellier, Irene Scopelliti and Carey Morewedge gave 290 postgraduate students a short training session against confirmation bias. Weeks before or after, without warning, they solved a case inspired by the decision to launch the space shuttle *Challenger*. Those already trained chose the worst solution less often: 58.8%, against 72.2% [@sellier2019]. Even trained, more than half got it wrong. Neither way out removes the need for someone from outside asking about the missing data.

For too much conviction about failure, the tested way out is not to stop imagining. Edward Hirt and Keith Markman asked people to explain one outcome or two different outcomes. With two, the exaggeration fell, even when the second was not the opposite of the first. The second had to be plausible [@hirt1995]. For the party, that suggests asking for **two distinct failures**: "the party did not happen" and "the party happened, and half the people went home sad". The steps appear in the second.

## The study that contradicts the promise
Ian Newby-Clark and colleagues asked people to describe a pessimistic scenario before predicting when they would finish a task. It was almost an individual premortem. The scenario **neither changed the prediction nor made it more accurate**. People consistently considered it less plausible, and carried on with the optimistic date [@newbyclark2000].

The fifth experiment suggests that will is involved, and not only forgetting. And there is a valuable exception: when predicting **someone else's** finishing time, they did take the pessimistic scenario into account. The authors conclude that producing bad scenarios may not work for correcting the predictions people make about themselves [@newbyclark2000].

How can this be reconciled with the table above? The differences between the studies give clues, and the reconciliation is ours.

| | Newby-Clark and colleagues | Premortem studies |
|---|---|---|
| whose plan it is | the person's own | often other people's |
| the failure is | a possible scenario | a given fact |
| the measure | the predicted date | stated confidence |

The first row has an immediate use. If the people writing the causes are only those who made the plan, expect little. **Invite someone who has nothing to lose with the date.**

## The list that everyone saw and nobody cut
The study with the ten game teams deserves one more minute. They identified the risk of a game that was too big, with too many levels and branches. They proposed solutions. And few teams shrank the game, which surprised the researchers themselves [@roose2023].

The cause was known, had a solution and stayed in the plan. Cutting scope is not a task you hand to Davi by Friday. It means giving up something that someone wanted. The sheet with owner and date works well for **additions** ("hire the ramp") and badly for **renunciations** ("drop the stage").

Treat the renunciation as a decision, not as a task. Write what goes, who loses by it and who has the authority to accept that. If nobody in the room has it, the result of the exercise is a request to whoever does, in the form shown in [aula:pedido].

## A real case: the hurricane that was rehearsed
In July 2004, about 300 officials from cities, from the state and from the United States government spent eight days on an exercise. Its name was *Hurricane Pam*, an invented category 3 hurricane that struck New Orleans. In the script, water came over the levees, more than a million people left and up to 60,000 died [@pam2006].

Thirteen months later came Hurricane Katrina. In January 2006, a Senate committee heard from those who had taken part. The senator chairing the session said that the imagined problems had anticipated the real ones: shelters without food or water, blocked roads, hospitals without fuel for their generators [@pam2006].

It was the largest premortem anyone could ask for. What happened to it?

```svg alt="List of five themes from the exercise: leaving before the storm, levees breaking and finishing the plan had no action; handing out water and food and assessing rescued people were adopted" legenda="Read from top to bottom. The cross marks what had not become action by August 2005; the green tick, what had. This lesson's summary of the 2006 United States Senate hearing."
<svg viewBox="0 0 400 338" font-family="system-ui"><rect width="400" height="338" fill="#0f1419"/><rect x="10" y="10" width="380" height="40" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="200" y="35" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">July 2004: the imagined hurricane</text><rect x="10" y="64" width="380" height="46" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2"/><text x="50" y="83" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Leaving before the storm</text><text x="50" y="102" font-size="15" fill="#fb8b8b" text-anchor="start">off the agenda, after a funding cut</text><path d="M22 79l15 16m0-16l-15 16" stroke="#fb8b8b" stroke-width="3.5"/><rect x="10" y="118" width="380" height="46" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2"/><text x="50" y="137" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Levees that break</text><text x="50" y="156" font-size="15" fill="#fb8b8b" text-anchor="start">off the agenda, after the same cut</text><path d="M22 133l15 16m0-16l-15 16" stroke="#fb8b8b" stroke-width="3.5"/><rect x="10" y="172" width="380" height="46" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2"/><text x="50" y="191" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Finishing the plan</text><text x="50" y="210" font-size="15" fill="#fb8b8b" text-anchor="start">postponed; workshops only in July 2005</text><path d="M22 187l15 16m0-16l-15 16" stroke="#fb8b8b" stroke-width="3.5"/><rect x="10" y="226" width="380" height="46" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="50" y="245" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Handing out water and food</text><text x="50" y="264" font-size="15" fill="#34d399" text-anchor="start">adopted by the National Guard</text><path d="M20 250l7 8 13-17" fill="none" stroke="#34d399" stroke-width="3.5"/><rect x="10" y="280" width="380" height="46" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="50" y="299" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Assessing rescued people</text><text x="50" y="318" font-size="15" fill="#34d399" text-anchor="start">adopted by the health department</text><path d="M20 304l7 8 13-17" fill="none" stroke="#34d399" stroke-width="3.5"/></svg>
```

**The most important theme left the agenda.** Funding was cut, the exercise shrank, and the state left out two subjects: people leaving *before* the storm and the possibility of the levees breaking, instead of water coming over the top [@pam2006]. There is more than one version of this. The federal representative said that each question produced five more, and that the group chose to deal only with the response. The contractor said that three of the eight days covered the period before the hurricane arrived, and that earlier exercises had already dealt with leaving [@pam2006].

**Someone knew who would be left behind.** A city document, shown at the hearing, said that more than 57,000 households in New Orleans had no access to a car. The emergency manager of a neighbouring area stated that the numbers of people who depended on public transport had been made known during the exercise [@pam2006]. It is Noa's wheelchair on another scale: a cause known to those who were close to it, which did not turn into buses.

**The follow-up was left for later.** A session set for September 2004 was postponed, and critical workshops resumed only in late July 2005. The federal representative said that many people walked away seeing gaps in the plan and hoping to gain one more year [@pam2006].

**And one part worked.** The state's National Guard used what it learned to hand out water and food. The health department adopted the way of assessing rescued people [@pam2006]. These were the parts with a body that could act on its own.

The comparison between what became action and what did not is ours, based on the testimony. It runs the risk of every story told after the ending, in which everything looks obvious. Even so, it leaves a question for any exercise: **what did we take off the agenda for lack of time, and who is left behind because of it?** Another case of a calculated risk with no change to the plan, Brumadinho, is in [aula:risco].

## When the people who receive the service are on the sheet
The opposite case exists too. During the pandemic, a health centre in San Diego, near the border with Mexico, offered free covid-19 tests to a community with little access. Borsika Rabin and colleagues adapted the premortem for interviews with 11 patients, seven of them in Spanish, and 8 members of staff. The question was why the programme would not work "for you" [@rabin2024].

The article does something rare: it publishes, suggestion by suggestion, **what changed**. Seven proposals from patients and eleven from staff led to some change, above all in the way results were delivered. The interviews pointed to short opening hours, texts that were too long and a form that made no provision for people without an address in the country [@rabin2024]. These are the steps at the gate, seen by those who trip on them.

One line of the table is the most honest: signs to organise the flow of people were tried, and people did not follow them [@rabin2024]. Not every action works, and recording that is worth as much as recording a success.

The study has no comparison group. What it offers is a format any team can copy: three columns, **proposal, what we did, what happened**, published for those who made the proposals.

Another team, which used the exercise with barbershop customers to plan a health programme for Black men, describes the obstacle that remains. Those who created the programme may hesitate to change it, even when faced with its weak points. Their suggestions: provide for the premortem from the start, with time and money for changes, and hand the leading of it to someone outside the project. They estimate at least a month to rework the plan after the exercise [@wippold2025].

## When what happens most is missing
Hospitals have for years used a heavy version of the same reasoning, failure mode analysis. Nada Shebl, Bryony Franklin and Nick Barber compared what two English teams foresaw with what was recorded as an incident. Of the 22 comparable incidents, nine were of types the teams had not foreseen. Seven of those nine were **doses that were not given**, the most frequent type on record [@shebl2012].

The teams imagined the wrong dose, the wrong route, the wrong test. They did not imagine what does not happen. **An omission is hard to see, because it has no scene.** At the party, "nobody told the neighbours" is an omission. Ask about them in so many words: "what did we fail to do?". And open last year's record *after* the round, to see what the group forgot.

A piece of Brazilian research shows the other end. Mabel Cavalcanti led the same analysis in the pharmacy of a university hospital in the Northeast of Brazil. The team found 21 failure modes, prioritised three and opened up nine causes. **Three** received an action [@cavalcanti2016, p. 20-23].

The other six have written reasons, and they teach more than the successes. Premises that were bad for organising the work and a slow prescribing system were left out because the team had no authority over them. Distractions while picking the medicines had the highest score among the causes, 12. They were considered quick to spot, because the pharmacist can see the room through a glass partition [@cavalcanti2016, p. 21, 22].

Seeing the distraction through the glass does not prevent the wrong medicine. The author records the difficulty of gathering the team, the short time and the weight of opinion in the scores, and warns that the study did not measure the effect of the actions [@cavalcanti2016, p. 26, 27]. The pattern repeats itself: **the cause that depends on another department leaves the list out of politeness**. It should leave as a request, with a name and a date.

## Seven ways to spoil a session
Klein lists three common mistakes: asking "what could go wrong?", letting the round lose its pace, and allowing one person, usually the most senior, to read out the whole list in one go [@klein2021]. The other four come from the studies and cases in this lesson.

| What you see | What is happening | What to do on the spot |
|---|---|---|
| the sentences begin with "maybe" | the failure has gone back to being a possibility | reread the scene: "it has already happened" |
| one person reads five causes in a row | the round has become a presentation | "one at a time; whose is the next?" |
| each cause opens a debate | time will run out at the third | note it and move on; the debate comes with the choice |
| all the causes are the weather, the supplier, the government | the blame has moved outwards | go on to the question "what did we do?" |
| the room laughs at a cause | the next one will not be written | read it again, in a normal tone, and ask what the person saw |
| nobody has written anything about the date | there is a forbidden subject | write it yourself, on a paper like the others: "the deadline was already impossible" |
| 38 actions, one owner | the choice has not been made | cut to five and redistribute |

The second-to-last row calls for care. If you are leading and put your own cause in the pile, you need to say so at the end. The room may think that someone spoke, and go looking for who it was.

## Who pays
**Whoever speaks.** The premortem grants a licence with an end time. If, the following week, the person who pointed at the deadline is called negative, the licence was false, and the next exercise will yield rain. What makes it safe to speak is in [aula:segpsico].

**Whoever gets the task.** The person who saw the problem often leaves with it. Noa pointed out the steps and is now hiring the ramp. Once is reasonable. If it is always like that, the person who most needs the access is the one who works hardest for it, and learning to stay silent starts to pay. Ask who *can* do it before looking at who spoke.

**Whoever could not go.** In one of the studies with health teams, four clinics went without the session, because of scheduling difficulties or because overtime would have to be paid to those attending in their lunch hour [@gilmartin2019]. The missing voices are often those of people who do not control their own diary. Include their time in the project's budget.

**Whoever prevents.** The hired ramp does not become a story. If all goes well on the 5th, someone will say that the exercise was an overreaction. Record at the end what was avoided, with the modesty of someone who cannot prove it.

# agora
## Exercises
::: exercicio 1. Repair the question
Say what each opening question brings about and rewrite it: (a) "What are the project's risks?"; (b) "Imagine December. What may have happened?"; (c) "The server failed at launch. Why?"; (d) "What did the sales team do wrong for this to fail?".
:::

::: solucao One possible version
(a) It asks for a familiar list, and last year's will arrive. (b) It changes the time and leaves the doubt; in the 1989 experiment, certainty was what changed the explanations [@mitchell1989]. (c) It already hands over the cause. (d) It picks the culprit before the question.

One version for all four: "It is 15 December. The launch failed, without doubt. Write two or three reasons. Then, for each one, what **we** did or failed to do."
:::

::: exercicio 2. How many were left out?
Six people wrote causes for an office move. Five causes were named by one person, two by two people and three by four or more. (a) Work out the floor for those not seen. (b) On another day, two groups listed 12 and 9 causes, with 4 in common. Estimate the total. (c) Say why neither number should go into a report without an explanation.
:::

::: solucao
(a) $m=6$, $Q_1=5$, $Q_2=2$. The floor is $\frac{5}{6}\times\frac{25}{4}\approx 5.2$. Ten causes seen, at least five not seen.

(b) By the same sum as in the Potts study: $\frac{(12+1)(9+1)}{4+1}-1=25$. $12+9-4=17$ were seen; some eight would be missing.

(c) Both sums assume that people wrote without talking to each other and that the chance of remembering a cause does not depend on who is remembering. The second assumption is false when someone has unique experience. Besides, "two identical causes" depends on whoever sorts the papers: are "no signal" and "bad internet" one or two? The more generous the sorter, the greater the overlap and the smaller the total. Use the number to decide whether another round is worthwhile, not to promise coverage.
:::

::: exercicio 3. More people or different people?
A common cause is remembered by any person in the organisation with chance 0.4. A local cause is remembered with chance 0.8 by someone who lives by the square and 0 by the others. Compare a group of six people from the organisation with one of five plus a resident. The resident remembers the common cause with the same chance of 0.4.
:::

::: solucao
Common cause: both groups have six people with chance 0.4, and $1-0.6^6\approx 95\%$ in each. Local cause: 0% in the first group and 80% in the second.

Swapping one person cost nothing on the common cause and brought in the local one. The argument has a limit: if the resident feels invited for show, her chance of *writing* is not her chance of *remembering*. The invitation needs to come with the right question and with the promise that the answer can change the plan.
:::

::: exercicio 4. Where the decision turns
With the numbers in the £1,000 table, call the chance of rain $c$. (a) From what $c$ does hall with toilets beat toilets with generator? (b) With the ramp required, from what $c$ does the hall beat the toilets? (c) What would you do if the forecast said "between 5% and 25%"?
:::

::: solucao
(a) $200c+32 > 32+20$ gives $c>10\%$. (b) $200c+12 > 32+12$ gives $c>16\%$. (c) The range crosses both limits, and the sum does not decide. Three defensible paths remain: pay for an option, such as a deposit that holds the hall until a date; wait for a better forecast, if booking still fits in the time; or choose by the worst regret. The numbers of people reached are guesses too. Before arguing about 10% against 16%, ask whether "200" is not "120".
:::

::: exercicio 5. The cause that points inwards
Rewrite with the team's part in it, without accusing anyone: "the supplier was late"; "users did not take it up"; "the board changed its mind"; "there was not enough time".
:::

::: solucao Examples
"We asked for delivery on the eve and agreed no warning of delay." "We showed the finished screen to the people who would use it, and only then asked." "We did not write down what the board decided in March, or what would make it change." "We accepted three new requests without dropping any."

Check each sentence with two questions. Does it say something we **could do** differently? And is it still true? "The supplier was late" may be the supplier's fault alone. Looking for our part does not mean inventing blame.
:::

::: exercicio 6. Did the exercise improve the forecast?
A team said 80% before and 60% after, on ten similar projects. Seven went well. Use the square of the distance and say what the data support.
:::

::: solucao
The observed frequency is 70%. The distance is the same in both cases, $(0.8-0.7)^2=(0.6-0.7)^2=0.01$. The exercise swapped one exaggeration for another, in the opposite direction.

With ten projects, though, the evidence is weak: seven out of ten is also compatible with a real chance of 50% or 85%. And the projects may have improved *because of* the exercise, which would change the real chance between "before" and "after". Measuring calibration takes many cases, and measuring effect takes a comparison. The study by Chang and colleagues asks for both [@chang2017].
:::

## Qualifying exercise
::: exercicio 7. The premortem that everyone praised
A fictional hospital is going to replace its appointments system on 1 September. On 10 June, the project leaders held a premortem. The data, all invented:

- 14 people took part: nine from technology, three from the board, one head nurse and the project manager. Reception was not invited, "because they do not know the plan".
- The conversation was open. The manager spoke first.
- The list has 41 causes. 33 are external (supplier, internet, government, user resistance).
- 38 causes have an owner and a date. The owner of 29 of them is the same analyst.
- Average confidence in the deadline fell from 85% to 60%.
- Two causes mentioned in the coffee break did not get onto the list: "reception uses its own spreadsheet to squeeze in urgent patients" and "the date was promised to the press".
- The system at another hospital in the network, replaced the year before, ran four months late.
- On 20 July, 30 of the 38 actions are marked as done.

The board wants to present the case at a conference as an example of good practice and asks you whether the date is safe. Write the answer, in up to one page, with what the data show, what they do not show and what to do in the six weeks that remain.
:::

::: solucao Marking criteria and two defensible answers
A good answer covers the points below.

1. **It answers neither "yes" nor "no" about the date.** The exercise assumed the failure and did not measure its chance. The only information about time is the neighbouring hospital, a single case, which ran four months late.
2. **It reads the 41 with suspicion.** An open conversation with the manager speaking first reduces exclusive information. The floor for those not seen cannot be worked out, because nobody recorded how many people thought of each cause.
3. **It sees the external proportion.** 33 of 41, or 80%, point outwards. "User resistance" appears as weather, not as something the project brought about.
4. **It separates done from effect.** 30 of 38 actions ticked do not say whether the causes became smaller. Twenty-nine with one person is a new risk, created by the exercise itself, of the kind described in [aula:pessoachave].
5. **It gives weight to the coffee break.** The spreadsheet for urgent patients is the exclusive information of those who were not there. The date promised to the press explains why nobody said aloud that the date was the problem.
6. **It declines the conference, for now.** The outcome is missing. Telling the process as an attempt is honest. Telling it as a success is not.

**Answer A: keep the date, with a condition.** Within a week, repeat a short exercise with reception, nursing and patients who depend on urgent slots. Redistribute the 29 actions. Set 10 August as a decision point, with written signs: urgent slots working in one department, on-call team with access, return to the old system rehearsed. Without all three, the date falls, and the sentence for the press is ready in advance. It can be defended for making use of the time that remains.

**Answer B: propose moving the date now.** The neighbouring case and the ignored spreadsheet are enough reason not to expose patients to an uncertain September. The cost of postponing is known, and that of a reception at a standstill is not. It can be defended by the asymmetry of the harm and by honesty. It has to say who loses from the postponement.

A weak answer praises the list, suggests "strengthening communication" and promises to keep a close watch. An answer that condemns the whole exercise loses marks too: it brought 41 causes, and two coffee-break remarks that someone was honest enough to report.
:::

## For Monday
Choose a plan that can still change and that involves at least three people.

1. Write the scene in two sentences: a date, a certain failure and no cause.
2. Ask: "who lives a part of this that none of us lives?". Invite that person and say why.
3. Ask for two or three causes per person, in writing, before the meeting.
4. Count how many people named each one. If almost all are unique, the list is far from its end.
5. Separate the limits. Then choose up to five.
6. Note what was left without an owner and what the group accepted.
7. Set aside ten minutes, in two weeks, for a single question: "what changed in the plan because of that sheet?".

If the answer to the last one is "nothing", the exercise did not work, however much everyone enjoyed it.

## A research project that fits in one semester
**Question.** Does writing before speaking increase the number of exclusive causes that reach the final list of a premortem?

**Method.** Twelve to twenty teams on project modules at a university. Allocate half at random to write in silence and half to talk from the start. All receive the same scene and the same time. Before the allocation, each person privately hands in one cause that they believe only they know.

**Measures.** The proportion of the private causes that appear on the final list. The number of internal and external causes, classified by two people who do not know the group. One month later, the number of changes made to the plan, with the document before and after.

**Threats.** Asking for the private cause is already a small premortem, the same for both groups, and may shrink the difference. Student teams have little to lose. Twenty teams detect only large effects: record that in advance, with the calculation. The module mark must not depend on the result, and taking part must be voluntary, with approval from the ethics committee.

**Why it is worth doing.** The studies we found compare the premortem with other techniques. Hardly any vary one step at a time, and that is what the person leading a session needs.

# lembrar
## The debate: inside view or outside view?
A team that plans can look at its own steps, the **inside view**, or at what happened to similar projects, the **outside view**. Which one does the premortem belong to?

Bent Flyvbjerg and colleagues, in a 2024 text on the tendency to think one's own project is unique, place the premortem in the list of methods that bring the outside view, next to reference class forecasting. The argument is that each of them gives back to the decision the variation that the plan ignores [@flyvbjerg2024, p. 18].

Our reading is different. The causes come from the memory and imagination of the people in the room. Nobody consulted other projects. The exercise **widens the inside view**, which is useful, and does not report how often projects like this run late. The Newby-Clark experiment strengthens the doubt, because the bad scenario did not correct the time prediction [@newbyclark2000].

The two sides agree on what to do. Use the reference class for the question "how much?", and the premortem for the question "by what route?". In the hospital case, the neighbour's four-month delay answers the first. The spreadsheet for urgent patients answers the second. Neither replaces the other.

## What is still open
::: aberto Does the project end better?
We did not find a randomised comparison in work projects lasting months. The way forward would be to allocate at random, among teams in the same organisation, who does the exercise at the start, and to measure time, cost and changes to the plan. The greatest threat is conversation between teams. The study with games itself, which lasted a year, had no comparison group in what the abstract describes [@roose2023].
:::

::: aberto Which step does the work?
Certainty, silence, social licence, rounds and the question about actions all come in the same package. The 1989 experiment isolated the first in people working alone [@mitchell1989]. Taking the package apart in teams is still to be done.
:::

::: aberto Can confidence be lowered without pushing the blame outwards?
The 2021 poster showed both effects together [@gandhi2021]. The question "what did we do?" is our proposal, with no test that we know of. A short study, with and without that question, would answer it.
:::

::: aberto Does it help to foresee the harm of an artificial intelligence?
Stephen Dorton and colleagues argue that it does. They took four factors linked to the harms of predictive policing, in which a program indicates where the police should go. They showed that three resemble risks already found in premortems of other systems [@dorton2023]. The comparison was made **after** the harms were known, which makes similarities easier to find. The missing test is to record the sheet beforehand, store it with a date and check it years later. And this lesson's question still holds: was anyone who lives in the area being watched in the room?
:::

::: aberto Does it work for a whole field?
In 2022, ten researchers in the United States ran the exercise on their own discipline, implementation science, and arrived at six threats. One of them is to repeat the gap between research and practice that the field was born to close [@beidas2022]. The group acknowledges that much of it coincides with criticism already published. A field that examines itself has the same limit as a team: it sees what its members live.
:::

## What would make this lesson change its advice
- A randomised study, in real projects, in which the exercise changed neither the plan nor the result. The lesson would then recommend only consulting similar projects.
- A comparison in teams showing that open conversation brings as many exclusive causes as writing. The initial silence would stop being a rule.
- Proof that the fall in confidence usually goes too far. The exercise would always need to come with a measure of calibration.

## When not to use it
**When the decision has been made and cannot be undone.** The exercise becomes theatre, and those who spoke regret it. Make a response plan.

**When the question is "how long?" or "how much?".** Look for the record.

**In place of a required method.** Where lives are at risk, standards demand their own analyses. The authors of the 2022 study state clearly that the technique does not guarantee complete coverage and that, in those cases, it complements and does not replace [@bettin2022].

**When whoever speaks will pay for it.** First put the safety of those who speak in order.

**Every week.** One imagined disaster a month becomes scenery. Save it for beginnings and for steps that cannot be undone.
