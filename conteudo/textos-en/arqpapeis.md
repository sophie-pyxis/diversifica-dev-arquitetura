# ideia
## The role shows in the exchanges, not on the badge
Ask “what does an architect do?” and you get a list of tasks. The list is long, changes from company to company and helps nobody on Monday. This lesson asks another question: **what changes in other people's work because she exists?**

The answer lives in the exchanges. Teca does not deliver software. She delivers an option the product owner did not have, a number that fits in the project manager's calendar, a rule that stops two branches from missing each other. If none of that arrives in time, the job exists and the role does not.

::: definicao Exchange agreement, in this lesson
A written agreement between the architect and another person, with five parts:

**what she receives**, without which she cannot help;

**what she brings**, in a form the other person can use;

**when**, with a first meeting and a return;

**who decides**, by name;

**what comes back**, after the decision has met practice.
:::

The fifth part was not in the first pass and is the one most often missing. A decision that never comes back to whoever proposed it teaches nothing.

Who answers for each kind of decision is the subject of [aula:papeis] and [aula:raciprojeto]. How whole **teams** relate to one another is in [aula:interacao]. The focus here is the conversation between the architect and **each person**.

## The word carries an old separation, and somebody did the separating
“Architecture” came from building, and with it came a history that technology companies rarely tell. Joana Silva, in a doctoral thesis at the Federal University of Minas Gerais, follows the path by which **drawing** came apart from **building**. In Alberti's treatise, printed in 1485, architecture already appears as an activity of reason, independent of the building work [@silva2021, p. 11]. When decisions came to be drawn away from the site, the masons stopped taking part in the creation, and work they had coordinated from within began to receive its orders from outside [@silva2021, p. 70].

The thesis starts from Sérgio Ferro, a Brazilian architect and painter, for whom that separate drawing is also an instrument of power over those who build. And it does not stop at criticism. Silva shows the other side: released from the building work, drawing became a tool for thinking, and it can serve a conversation that includes those who build and those who live there.

A software team is not a building site. People who write software usually have a salary, a voice and the chance to change jobs. Even so, the warning survives the distance. **Every design made far from those who carry it out does two things at once: it helps people think, and it distributes power.** An honest exchange agreement looks at both. The question “what do you bring?” takes care of the first. “What comes back?” and “who decides?” take care of the second.

## Four designs for the role, and each one changes the conversation
There is no single architecture role. There are designs, defended by different people for different reasons.

**The one who teaches.** Martin Fowler, writing about Extreme Programming, describes a technical reference who spends the day among the programmers, helping and showing. Instead of taking the important decisions, she teaches other people to take them, and so multiplies what she knows [@fowler2004].

**The one who provides a service.** Roland Faber, cited in the first pass, treated architecture as a service to developers. According to the summary that a group at the University of São Paulo gives of the work, there is a preparation phase, with quality requirements, an overview and a skeleton that runs, and a support phase, in which the person sits with the team and programs alongside it [@dediana2010, p. 9].

**The ones who meet as a group.** The same University of São Paulo group describes the third design, used at Locaweb, a Brazilian hosting company: no separate job. Each team lends one person, and together they look after what crosses teams [@dediana2010, p. 3].

**The ones at three heights.** Antonio Martini, in a doctoral thesis at Chalmers University, studied large Swedish companies and proposed three linked roles: a chief, with the high-level decisions; people in between, each looking after a set of teams; and one person inside each team [@martini2015tese, p. 165-167].

| Design | Where the authority comes from | Where it tends to fail |
|---|---|---|
| Teaching | Technical respect | It does not reach forty teams |
| Providing a service | Perceived usefulness | It only works for those who ask |
| A group from the teams | Everybody's presence | The team's diary beats the group's |
| Three heights | The job title, in part | The middle step is not recognised |

The last column gathers warnings from the texts themselves and inferences made by this lesson. One detail in Martini is worth gold: in the companies he studied, the middle step and the one inside the team often **already existed in practice, without a name**. Having no name, they had no slot in the diary, and architectural debt grew in the gap between teams [@martini2015tese, p. 165-166].

Before agreeing exchanges, then, find out which design you are in. Teca is one person for five branches: she stands between the service and the three heights, with nobody on the lower steps. That is why the tech lead appears in the most important conversation of the week.

## Each role brings a different missing piece
Why agree inputs with four people, and not with one? Because what architecture lacks lives in different places.

Eduardo Almeida, of the Federal University of Bahia, with Iftekhar Ahmed and André van der Hoek, interviewed 27 architects, 13 of them in Brazil, and then heard another 46 in a questionnaire [@almeida2022, p. 4-5]. The subject was meetings around the whiteboard. One of the questions was what had been **missing** in the meetings that caused trouble later. Each person ticked up to five items from a list of sixteen.

```svg alt="Bars with the number of mentions: information about the problem, 29; what matters most, 24; how to tell if it worked, 19; assumptions that hold, 19; building details, 19" legenda="The five gaps most often ticked by 46 architects in the study by Almeida and colleagues. On the right, in this lesson's reading, the chair where the answer usually sits."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="388" y="20" font-size="15" text-anchor="end" fill="#a9b7c6">ticks from 46 people</text><text x="12" y="44" font-size="15" text-anchor="start" fill="#e6edf3">information about the problem</text><rect x="12" y="52" width="203" height="16" rx="4" fill="#facc15"/><text x="223" y="66" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">29</text><text x="388" y="66" font-size="15" text-anchor="end" fill="#facc15">product</text><text x="12" y="94" font-size="15" text-anchor="start" fill="#e6edf3">what matters most</text><rect x="12" y="102" width="168" height="16" rx="4" fill="#facc15"/><text x="188" y="116" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">24</text><text x="388" y="116" font-size="15" text-anchor="end" fill="#facc15">product</text><text x="12" y="144" font-size="15" text-anchor="start" fill="#e6edf3">how to tell if it worked</text><rect x="12" y="152" width="133" height="16" rx="4" fill="#c084fc"/><text x="153" y="166" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">19</text><text x="388" y="166" font-size="15" text-anchor="end" fill="#c084fc">product, operations</text><text x="12" y="194" font-size="15" text-anchor="start" fill="#e6edf3">assumptions that hold</text><rect x="12" y="202" width="133" height="16" rx="4" fill="#34d399"/><text x="153" y="216" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">19</text><text x="388" y="216" font-size="15" text-anchor="end" fill="#34d399">developers</text><text x="12" y="244" font-size="15" text-anchor="start" fill="#e6edf3">building details</text><rect x="12" y="252" width="133" height="16" rx="4" fill="#34d399"/><text x="153" y="266" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">19</text><text x="388" y="266" font-size="15" text-anchor="end" fill="#34d399">developers</text></svg>
```

Read the list asking who holds each answer [@almeida2022, p. 14].

- *Enough information about the problem* (29 of 46) and *what matters more than what* (24). Product holds it, and so do the people being served.
- *How to tell if it worked* (19). Product and operations, together.
- *Whether the assumptions hold when it is built* (19) and *building details* (19). Those who program.

The two gaps mentioned most are not technical. **Architecture suffers less from not knowing how to design and more from designing without information that was sitting in another chair.** Linking each item to a role is this lesson's reading; the study lists the items without saying whose they are.

In the same questionnaire, when people chose the most valuable qualities of an experienced architect, “interacting well with project management” had 4 mentions in 46 [@almeida2022, p. 10]. Perhaps that conversation goes well and nobody misses it. Perhaps it is the forgotten chair.

::: limite Who answered
The participants were found by invitation and referral, and they speak of perceptions, with nobody having observed the meetings. The questionnaire only heard architects: what the other chairs think was missing, this study does not tell.
:::

## Three boundaries: the word, the meaning and the interest
Paul Carlile, studying the design of a vehicle, proposed that the boundaries between specialisms have three degrees of difficulty [@carlile2004]. The division helps you see what kind of conversation Teca is having.

**The boundary of the word.** A shared vocabulary is missing. “Record” means the animal's registration to the engineer and the history of the visit to the front desk. You resolve it by transferring: a glossary of one line.

**The boundary of meaning.** The words are the same and mean different things. “Ready on Friday” means working, to the team, and trained, to the branch. You resolve it by translating, with an example in hand.

**The boundary of interest.** Everybody understands, and somebody loses. The shared rule for the record forces one branch to redo finished work. No glossary resolves that. You have to negotiate, and each side changes something of what it knew how to do.

The classic mistake is to treat the third as if it were the first. Teca explains the rule again, more slowly, with a better drawing. The tech lead had understood it the first time. She does not disagree with the drawing: she disagrees with the bill she is going to pay.

Beth Bechky saw the boundary of meaning at close range, in a factory. The misunderstandings between those who designed, those who made prototypes and those who assembled came from different languages, workplaces and ways of seeing the product. What undid them was somebody creating common ground that took the other person's work into account, and everybody's understanding came out changed [@bechky2003]. That ground is usually a thing you can point at. For the engineer, an example that runs does more than ten pages.

# imagine
## What the zone on the track teaches, and what it hides
**Where it is right.** There is a stretch in which the exchange works, with a beginning and an end. Outside it, both runners may be excellent and the team loses. The next part puts numbers on that zone.

**Where it misleads.** In a relay, the baton travels one way. In architecture, it goes and comes back. The runner who received it finds a hole in the track and has to warn those still to run. If there is no way back, the second race repeats the stumble of the first.

**What it hides.** The runners have practised the pass hundreds of times, together. In a clinic, Teca and the product owner may be talking for the third time in their lives. The image makes the pass look like a gesture. It is a habit, and a habit asks for repetition with the **same** people.

There is one more thing the track does not show: who stayed in the stands. The baton passes between four roles, and the receptionist who answers the phone is not in any lane.

# preveja
## Those who offer help think they are more available than they are
Ask an architect to give her own availability a mark. Then ask a team for the same mark. The numbers will not match, and you can predict the direction of the error.

Niklas Reiter did this in his master's thesis at the Technical University of Munich, in four large German companies, with 21 people from three groups: agile teams, enterprise architecture and executives [@reiter2018, p. 2]. The scale ran from 1, “never available”, to 10, “always available”.

```svg alt="Three bars on a scale of 1 to 10: teams give 3.9; architects, 5.5; executives, 6.3" legenda="The same availability, assessed from three places, in Reiter's thesis. Those furthest from the request give the highest mark. There are 21 people."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">availability, marked from 1 to 10</text><text x="12" y="58" font-size="15" text-anchor="start" fill="#e6edf3">those who ask: teams</text><rect x="12" y="66" width="330" height="18" rx="5" fill="#17202c"/><rect x="12" y="66" width="129" height="18" rx="5" fill="#fb8b8b"/><text x="388" y="81" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">3.9</text><text x="12" y="114" font-size="15" text-anchor="start" fill="#e6edf3">those who answer: architects</text><rect x="12" y="122" width="330" height="18" rx="5" fill="#17202c"/><rect x="12" y="122" width="182" height="18" rx="5" fill="#facc15"/><text x="388" y="137" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">5.5</text><text x="12" y="170" font-size="15" text-anchor="start" fill="#e6edf3">those further off: executives</text><rect x="12" y="178" width="330" height="18" rx="5" fill="#17202c"/><rect x="12" y="178" width="208" height="18" rx="5" fill="#6aaeff"/><text x="388" y="193" font-size="17" text-anchor="end" fill="#6aaeff" font-weight="700">6.3</text></svg>
```

The teams gave 3.9. The architects gave themselves 5.5. The executives gave 6.3 [@reiter2018, p. 129]. **The further you are from the request for help, the better served it looks.** All the groups pointed to the same cause: the architects' lack of time.

The painful detail is in another question. On communication, 6 of the 7 team members interviewed said that the expectation was not met. One recurring reason was the indirect route: the question went through an intermediary [@reiter2018, p. 122]. Meanwhile one of the architects, satisfied with the feedback he was getting, offered as proof that there were no complaints [@reiter2018, p. 127]. Among the executives, somebody explained the silence in another way: many teams saw architecture as an ivory tower, and so gave hardly any feedback [@reiter2018, p. 127].

Silence, then, has two opposite readings. One is “all is well”. The other is “they have given up talking”. Only by asking those who stopped asking do you find out which it is.

::: limite Seven people are not “the teams”
The percentages in the thesis, such as 85.71%, correspond to 6 out of 7. There are four companies, in 2018, all in the middle of a change to agile methods, and that weighs on the answers. The order of the three marks is what matters. The size of the difference may be another in your organisation. Measure it there.
:::

## “Have you got five minutes?” tends to give wrong advice
The approachable architect answers in the corridor. It looks like the best of all worlds: no meeting, no queue. Medicine has studied exactly that scene.

In a hospital in Denver, doctors asked colleagues for quick opinions, without the colleague seeing the patient. Marisha Burden and her team followed 50 of those requests. In 47, another person carried out a full consultation on the same day, with an examination and the notes, and was not the one who had given the quick opinion. The information passed on in the corridor was wrong or incomplete in 24 of the 47 cases. The advice changed in 28 of the 47. And, when the information was poor, the advice changed in 22 of 24 [@burden2012].

The person giving the advice was no worse. They answered well the question they heard. **The defect came in with the question.** Whoever asks has already chosen what to tell, and chooses according to what they think the problem is.

Carrying this over is this lesson's step, and the study is of a single hospital, with few cases. Even so, it suggests a cheap rule for Teca. In the corridor, she gives **direction**: where to look, whom to talk to, which risk to check. A decision that binds somebody waits until she has seen the thing, with the team, on the screen. And she answers the question with another: “what have you already ruled out, and why?”.

## Being the bridge tires one person and relieves a team
When the clinic grows, the natural prediction is: “Teca is great with everybody, so let her talk to everybody”. A field study with teams helps to see the price.

Jennifer Marrone, Paul Tesluk and Jay Carson started from a paradox. Teams that keep in contact with the outside world benefit, and the people who make that contact tend to end up overloaded. By separating the two levels, they found both things. For each **person**, building more bridges came with more overload, and that harmed the team's willingness to stay together. For the **team**, more bridges in total came with much less overload among its members [@marrone2007].

The abstract does not say how many bridges are too many, and the study is not about software. The suggestion we draw from it for the agreement is to share them out. Instead of Teca talking to twenty people, each branch has somebody who talks to Teca and to the other branches. The sum of the bridges grows, and nobody becomes **the** bridge.

## Product and architecture disagree less than people imagine, and in the expected places
Another common prediction: the product owner only wants new features, and the architect only wants to tidy the house. Martini and Jan Bosch put the two sides in the same room, with a questionnaire. There were 15 people from four large companies, six from product and nine from architecture, giving marks from 0 to 4 to the weight of each criterion when choosing between a feature and a repair [@martini2015tese, p. 153-156].

```svg alt="Five criteria with two points each. Market: architecture 2.05 and product 3.1. Customer: 2.15 and 3.1. Advantage: 2.85 and 3.5. Maintenance: 2.05 and 1.8. Risk: 1.7 and 1.5" legenda="The longer the line between the circle and the square, the greater the disagreement. It is large on the market and small on maintenance and risk. Data from Martini, with 15 people."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><circle cx="24" cy="20" r="7" fill="#6aaeff"/><text x="38" y="25" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">architecture</text><rect x="180" y="13" width="14" height="14" rx="2" fill="#facc15"/><text x="202" y="25" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">product</text><text x="12" y="64" font-size="15" text-anchor="start" fill="#e6edf3">market attraction</text><path d="M30 78H370" stroke="#263241" stroke-width="2"/><path d="M204 78H294" stroke="#a9b7c6" stroke-width="4"/><circle cx="204" cy="78" r="7" fill="#6aaeff"/><rect x="286" y="71" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="108" font-size="15" text-anchor="start" fill="#e6edf3">value for one customer</text><path d="M30 122H370" stroke="#263241" stroke-width="2"/><path d="M213 122H294" stroke="#a9b7c6" stroke-width="4"/><circle cx="213" cy="122" r="7" fill="#6aaeff"/><rect x="286" y="115" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="152" font-size="15" text-anchor="start" fill="#e6edf3">advantage over others</text><path d="M30 166H370" stroke="#263241" stroke-width="2"/><path d="M272 166H328" stroke="#a9b7c6" stroke-width="4"/><circle cx="272" cy="166" r="7" fill="#6aaeff"/><rect x="320" y="159" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="196" font-size="15" text-anchor="start" fill="#e6edf3">maintenance cost</text><path d="M30 210H370" stroke="#263241" stroke-width="2"/><path d="M204 210H183" stroke="#a9b7c6" stroke-width="4"/><circle cx="204" cy="210" r="7" fill="#6aaeff"/><rect x="176" y="203" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="240" font-size="15" text-anchor="start" fill="#e6edf3">risk</text><path d="M30 254H370" stroke="#263241" stroke-width="2"/><path d="M174 254H158" stroke="#a9b7c6" stroke-width="4"/><circle cx="174" cy="254" r="7" fill="#6aaeff"/><rect x="150" y="247" width="14" height="14" rx="2" fill="#facc15"/><text x="30" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">weight, from 0 to 4</text><text x="370" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text></svg>
```

The large distances are where you would expect: market attraction (3.1 against 2.05) and value for a specific customer (3.1 against 2.15). The small ones are a surprise. On maintenance cost and on risk, both sides gave low and **similar** marks [@martini2015tese, p. 156]. And, faced with the list of effects of architectural debt, they agreed on taking seriously whatever spreads to other parts (2.8 and 3.0). The effect that product marked highest was double effort, with 3.2 [@martini2015tese, p. 157].

Eight of these people answered how much effort to spend on obtaining that information. Six said 20% of development time and two said 10%, with the same split in both roles [@martini2015tese, p. 158-159].

The lesson for the exchange is direct. “This will cause maintenance problems” speaks to a criterion that weighs little for **both**. “This will spread to the other four branches, and every new feature there will take twice as long” speaks to what both already take seriously. The authors warn that the sample is too small for any statistical test; use it as a clue to what to ask.

# rodar
## The handover zone has an end, and it comes before halfway
The image of the baton says there is a right moment. Something more precise can be said.

Advice given on day $t$ is worth the product of two things. The first is how much Teca already knows about the problem, which grows fast at the start and then levels off: $1 - e^{-kt}$, where $k$ is the rate at which she learns. The second is how much of the work can still be changed, which falls from everything to nothing by the end of the delivery, on day $T$: $1 - t/T$.

$$ V(t) = \left(1 - e^{-kt}\right)\left(1 - \frac{t}{T}\right) $$

On day zero she knows nothing, and the advice is worth zero. On the last day she knows everything, and it is worth zero as well. The best day lies in between. How far in between?

::: teorema The best single day to advise comes before halfway
For any rate $k > 0$, the function $V$ has a single maximum in $[0, T]$, and it is smaller than $T/2$.
:::

::: demonstracao
Differentiating and multiplying by $T e^{kt}$, which is positive, the sign of $V'(t)$ is the sign of $g(t) = k(T - t) - \left(e^{kt} - 1\right)$. The first term falls with $t$ and the one subtracted rises; so $g$ only falls. Since $g(0) = kT > 0$ and $g(T) = -(e^{kT} - 1) < 0$, there is exactly one point at which $g$ is zero, and the maximum is there.

At the halfway mark, with $x = kT/2 > 0$, we have $g(T/2) = x - (e^{x} - 1)$. Since $e^{x} > 1 + x$ for every $x > 0$, that value is negative. The point at which $g$ is zero has already gone by. Therefore the maximum comes before $T/2$.
:::

The result holds even for those who learn very slowly. In that case, the best date gets close to halfway, and never passes it.

Here is one sum in full, with invented numbers. The delivery takes ten days, and Teca learns at a medium rate, $k = 0.3$ per day.

1. **On day 3.6.** She already knows $1 - e^{-1.08} = 0.66$ of what there is to know. It is still possible to change 1 − 0.36 = 0.64 of the work. The advice is worth 0.66 × 0.64 = 0.42.
2. **On day 8.** She knows $1 - e^{-2.4} = 0.91$, and only 0.20 of the work can still change. The advice is worth 0.91 × 0.20 = 0.18.

The table repeats the sum for three rates.

| Rate of learning | $k$ | Best day | Value on the best day | Value on day 8 |
|---|---|---|---|---|
| Slow | 0.1 | 4.4 | 0.20 | 0.11 |
| Medium | 0.3 | 3.6 | 0.42 | 0.18 |
| Fast | 1.2 | 2.0 | 0.73 | 0.20 |

In a ten-day delivery, somebody who learns at a medium rate is most useful around day three and a half. Compare with the last column: on day 8, the same advice is worth less than half. The review booked for the day before, so common, falls exactly where knowledge is at its peak and usefulness is almost nil.

```svg alt="Chart in which what is known rises, what can still change falls, and the value of the advice peaks between the third and fourth day, before the delivery is halfway through" legenda="The yellow line is the product of the other two. The shaded area, from day 2 to day 5, is where it stays close to its peak: the handover zone."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="92" y="36" width="108" height="170" fill="#3a3312"/><path d="M20 206H384" stroke="#64748b" stroke-width="2"/><path d="M20.0 206.0L29.0 193.7L38.0 182.3L47.0 171.7L56.0 161.9L65.0 152.8L74.0 144.4L83.0 136.6L92.0 129.3L101.0 122.6L110.0 116.3L119.0 110.5L128.0 105.1L137.0 100.1L146.0 95.5L155.0 91.2L164.0 87.2L173.0 83.5L182.0 80.1L191.0 76.9L200.0 73.9L209.0 71.2L218.0 68.6L227.0 66.3L236.0 64.1L245.0 62.1L254.0 60.2L263.0 58.4L272.0 56.8L281.0 55.3L290.0 53.9L299.0 52.6L308.0 51.4L317.0 50.3L326.0 49.3L335.0 48.3L344.0 47.4L353.0 46.6L362.0 45.8L371.0 45.1L380.0 44.5" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="8 5"/><path d="M20.0 36.0L29.0 40.2L38.0 44.5L47.0 48.8L56.0 53.0L65.0 57.2L74.0 61.5L83.0 65.8L92.0 70.0L101.0 74.2L110.0 78.5L119.0 82.8L128.0 87.0L137.0 91.2L146.0 95.5L155.0 99.8L164.0 104.0L173.0 108.3L182.0 112.5L191.0 116.8L200.0 121.0L209.0 125.2L218.0 129.5L227.0 133.8L236.0 138.0L245.0 142.2L254.0 146.5L263.0 150.8L272.0 155.0L281.0 159.2L290.0 163.5L299.0 167.8L308.0 172.0L317.0 176.2L326.0 180.5L335.0 184.8L344.0 189.0L353.0 193.2L362.0 197.5L371.0 201.8L380.0 206.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="2 5"/><path d="M20.0 206.0L29.0 194.0L38.0 183.5L47.0 174.3L56.0 166.3L65.0 159.5L74.0 153.6L83.0 148.7L92.0 144.6L101.0 141.3L110.0 138.7L119.0 136.8L128.0 135.4L137.0 134.5L146.0 134.2L155.0 134.2L164.0 134.7L173.0 135.6L182.0 136.7L191.0 138.2L200.0 140.0L209.0 142.0L218.0 144.2L227.0 146.6L236.0 149.2L245.0 152.0L254.0 155.0L263.0 158.0L272.0 161.2L281.0 164.6L290.0 168.0L299.0 171.5L308.0 175.1L317.0 178.8L326.0 182.5L335.0 186.3L344.0 190.1L353.0 194.0L362.0 198.0L371.0 202.0L380.0 206.0" fill="none" stroke="#facc15" stroke-width="4"/><path d="M150 134V206" stroke="#34d399" stroke-width="2"/><circle cx="150" cy="134" r="6" fill="#34d399"/><path d="M200 200V212" stroke="#e6edf3" stroke-width="3"/><text x="388" y="34" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">what is known</text><text x="28" y="24" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">what can still change</text><text x="388" y="122" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">value of the advice</text><text x="145.6" y="228" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">best</text><text x="220" y="228" font-size="15" text-anchor="start" fill="#e6edf3">halfway</text><text x="388" y="228" font-size="15" text-anchor="end" fill="#a9b7c6">end</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20.0 206.0L29.0 194.0L38.0 183.5L47.0 174.3L56.0 166.3L65.0 159.5L74.0 153.6L83.0 148.7L92.0 144.6L101.0 141.3L110.0 138.7L119.0 136.8L128.0 135.4L137.0 134.5L146.0 134.2L155.0 134.2L164.0 134.7L173.0 135.6L182.0 136.7L191.0 138.2L200.0 140.0L209.0 142.0L218.0 144.2L227.0 146.6L236.0 149.2L245.0 152.0L254.0 155.0L263.0 158.0L272.0 161.2L281.0 164.6L290.0 168.0L299.0 171.5L308.0 175.1L317.0 178.8L326.0 182.5L335.0 186.3L344.0 190.1L353.0 194.0L362.0 198.0L371.0 202.0L380.0 206.0"/></circle></svg>
```

::: limite What the model leaves out
Work is rarely finished at a constant rate, and “knowing” does not grow by itself: it grows because somebody showed something. If the part Teca needs to see is the last to be built, the zone moves to the right. The theorem depends on the shape of the two curves. What it teaches with confidence is the **reason** for the hurry: each day, the room for change shrinks for everybody, and the gain from knowing a little more gets smaller.
:::

## One pass is not enough: the second conversation corrects the first
The model chooses **one** moment. In practice, Teca may have two, and the second does something else.

The whiteboard research asked what changes between the agreed design and what was built. The interfaces of the main components were the item ticked most, by 34 of the 46 people [@almeida2022, p. 13]. It is the part that crosses teams, the one the architect most needs to know has changed. And the reasons given most often accuse nobody: something had been simplified too much (28), or a better solution turned up (23) [@almeida2022, p. 13]. “The team misunderstood the design” had 3 mentions.

So the return has a short agenda, with three questions for the engineer. What was more complicated than it looked? What did you find better than what we agreed? Did any boundary change? The third matters to the other four branches.

A good agreement has both dates in writing: the first before halfway, to change course; the second soon after practice has replied, to change **what is agreed next time**.

## The same test pays for one person and not for another
The challenge in the first pass asked for one fact in three languages. It remains to show that the sum behind it has a part that changes with whoever is looking.

The average loss without a test is £1,350, against £900 for the test. That assumes a test that is always right. The engineer knows that three records do not reproduce a full day. The project manager wants to know from what chance upwards it is worth it. The product owner wants to know what changes if the answer is bad.

The average saving is the average loss multiplied by the chance that the test is right. Work it out on paper: 0.25 × 6 × 900 = 1,350.

| The test is right | Average saving | Cost of the test | Is it worth it? |
|---|---|---|---|
| 100% of the time | 1,350 × 1.0 = £1,350 | £900 | Yes |
| 80% of the time | 1,350 × 0.8 = £1,080 | £900 | Yes |
| 60% of the time | 1,350 × 0.6 = £810 | £900 | No |

With a test that is right 80% of the time, the average saving falls to £1,080, and the test still pays. With 60%, it falls to £810, and it no longer does. The number that decides was not in any of the three messages. **The engineer had it**, and it only appears if somebody asks “how far do you trust this test?”.

The tipping point is still missing. A whole delay costs 6 × 900 = £5,400, and 900 ÷ 5,400 = 16.7%. With a perfect test, it pays above a 16.7% chance of delay. That is the right information for the project manager, because he can say whether 25% is a firm guess or an average between 5% and 45%.

Translating, then, is more than changing words. It is taking to each person the part of the sum that **only they** can correct.

## Teca's week fits on one sheet
The examples have invented numbers. The routine works for any architect who serves more than one team.

1. **List the week's conversations**, one per line, with the role, what came in and what went out.
2. **Mark the ones that came late.** Was the work already past halfway? Note who could have warned you sooner, and whether that person knew they should.
3. **Mark the ones with no return.** Those are the ones you think went well.
4. **Count the decisions that were yours.** For each, write which other team felt the effect. If there is none, the decision was not yours.
5. **Look for the role that does not appear.** Four weeks without talking to whoever looks after the dates is a fact, and not a relief.
6. **Ask for the mark.** Once a quarter, one person from each team gives your availability a mark from 1 to 10. Write down your own before you look.

## The same problem in five working days
At the clinic, Teca is the only architect and changes hats during the day. To see the hats, imagine a larger network, with one person under each. The problem is the one Keila described on Wednesday: the internet drops in the afternoon, and the animal's record vanishes from the screen. The division below is the author's model, and the names change from company to company.

| Role | The question | The day | Sign of a good day |
|---|---|---|---|
| Solutions, with Teca | How does booking work with no internet? | Listens to the front desk at North, draws two options, talks to project, supplier and security, writes the record | The team knows what to build and why |
| Enterprise, with Moema | Which other branches have this, and who has already solved it alone? | Finds two different solutions for the same outage in the purchase list, rings both branches, prepares the forum's conversation | A branch uses the shared rule without being told to |
| Domain, with Jonas | Which part of the record can be out of date for an afternoon? | Sits with two vets, separates what is record from what is visit, writes the rule in their words | Two branches say “record” and mean the same thing |
| Technical, with Keila | How do we save here and merge later, losing nothing? | Builds a trial with Bia, switches the network off on purpose, reviews what broke | The team settles the next similar case alone |
| Cloud, with Otto | Why does the connection drop, and what does it cost to stop it? | Reads the network measurements, compares the price of a backup line, adjusts access rights | A new branch opens with the backup already on |

At the end of the afternoon, the five talk for fifteen minutes.

“Allergies and doses cannot be out of date”, says Jonas. “The rest of the record can.”

“Then the local copy holds very little”, Keila replies. “It drops from three weeks to one.”

“The backup line covers the short outages”, says Otto. “Not the long ones.”

“South has already bought one”, Moema tells them. “Nobody knew.”

Teca rubs the second option off the drawing. She was right given what she knew that morning. None of the five had the answer, and each brought the part the others lacked. Take Jonas out of the conversation, and the clinic treats an animal with an old dose. Take Moema out, and the network pays twice.

Few people work with five chairs. In the nine Brazilian companies that Mayara Figueiredo and colleagues studied, the solution and software roles appeared in all of them, under various names, and the enterprise role did not always. In three, whoever did solutions also carried the enterprise work [@figueiredo2014, p. 1239-1240]. The study also warns that this is not a staircase, where one role ends and the next begins: people work in parallel and meet many times [@figueiredo2014, p. 1243]. Domain and cloud are not in that division. They come in here through the author's practice.

In another survey, of 105 professionals from 24 Brazilian states, 59% said their company has nobody hired as a software architect, and 68% that someone without the title does that work [@gracianoneto2025, p. 5]. Asked what these people do, the answers given most often were developing, with 27 mentions, designing the architecture, with 25, and defining solutions, with 20. Guiding teams came with 15 [@gracianoneto2025, p. 5]. These are mentions, not hours. In this search we did not find a study that measured an architect's week with a clock or a diary.

That is why the exercise is worth more than the organisation chart. Take your last Tuesday and write down, hour by hour, what you did and under which hat. If a hat does not appear in two weeks, someone is waiting for an answer to its question. If all five appear, agree which one can wait. The comparison between solutions and enterprise, with a whole day of each, is in [aula:ea].

# linhas
## With whoever looks after the product: options she can refuse
The product person decides what comes first. Teca helps when she changes the **set** of choices, and gets in the way when she brings a single one, gift-wrapped.

A good option for this conversation has four sentences: what becomes possible, what it costs, what it **rules out** later, and until when it can be chosen. The third sentence is the one most often missing. “It can be done in a week” is true and hides that, after that, every new branch will take another week.

What she receives in return also needs a form. “Priority” usually comes as an ordered list, and a list does not tell the distance between first and second. Ask: “if only the first item is ready by March, what happens to you?”. The answer reveals the weight, which was the second largest gap in the meetings studied by Almeida and colleagues [@almeida2022, p. 14].

Where do the three paths come from? Someone who masters only one tool brings one option with three names. Richards and Ford take caching products as their example: for an architect, knowing ten of them, with the pros and cons of each, is worth more than being an expert in only one [@richardsford2020, p. 11]. A developer needs depth to build. An architect needs range to choose. They also state the price: the person gives up part of a speciality, and whoever tries to keep them all wears out [@richardsford2020, p. 28-29]. It is advice from practice, with no measurement. In Teca's agreement, it explains why she needs Keila and Bia: the depth she left behind lives with the two of them. A start that fits into this week: read about one alternative to a tool you already use.

Martini found a sore point on this boundary. When the companies set up a group with architecture and product to divide time between features and repairs, the participants rated the idea well, with a median of 5 out of 6. The difficulty was political: some product people were afraid of losing staff dedicated to features [@martini2015tese, p. 169]. It is Carlile's third boundary, the one of interest. Anyone who walks into that conversation with a better diagram is answering the wrong question.

## With whoever looks after the project: days, dependencies and what is hidden
The project manager receives three things nobody else brings: a range in days, with the chance beside it; the list of what has to be ready **before** what; and what looks finished and is not.

The third is the most valuable. “The integration is ready” may mean that both sides answered a test message. Teca knows what is missing: the case of the record with no owner, the branch with no internet, the way back after an error. Saying so on Monday is information. Saying so on Friday is an accusation.

From him, she receives the dates and, above all, **the reason for each one**. A date that comes from a contract with the laboratory and a date that comes from a wish deserve different projects. The same word, “deadline”, hides both. How to estimate in ranges is in [aula:faixa].

## The Friday report that changed who was in charge
It began as a kindness. Teca visited the five branches and, on Fridays, sent ten lines to everyone: how each one is doing, what got stuck, what comes next. People thanked her. The director, Helena, always replied.

On the tenth Friday, Helena replied to all: “Teca, why is North late? What's the new date?”.

Teca knew. She wrote: “the test with the laboratory was missing; it should be the 18th”.

Raul, the project manager, read his own project's new date in an answer to somebody else. Keila, from North, read that her branch “was late”, without having been asked. On Monday, she didn't open the door to Teca's visit: “send it in writing and I'll answer”.

### Nobody took anybody's place
Teca didn't want Raul's role. She wanted the branches to see one another, and the report was the only piece of her work that anyone praised. Helena has twenty minutes on a Friday and asks whoever has already written. Raul didn't complain, because complaining about a useful report would look like jealousy. And he had stopped writing his own: “Teca already sends one”.

Scott DeRue and Susan Ashford proposed that leadership forms in exchanges like these. One person **claims**, with a gesture; the others **grant**, or don't; and the role comes to be recognised by everyone [@derue2010]. It is a theory. Lisa Marchiondo, Christopher Myers and Shirli Kopelman put it to the test with scenes on video and in writing. When a colleague accepted the claim, those watching saw more leadership in the person who had made it. When the colleague rejected it, it was **the colleague** who rose in the eyes of those watching [@marchiondo2015]. We read both abstracts. These are people judging short scenes, and not ten weeks of work.

Through these lenses, the story changes colour. The report was a claim that Teca didn't notice making. The thank-yous, Raul's silence and Helena's question were grants. **Whoever publishes other people's progress ends up answering for it.** That last sentence is the author's practice, and the study didn't test it.

### The following Friday
Stopping without explanation would punish the branches. Copying Raul in changes nothing: he was already reading it. Teca goes to see him on Monday, before coffee.

“I gave out your date on Friday. It wasn't mine to give.”

“It was right”, says Raul.

“It was. And now Helena is going to ask me.”

They agree it in writing. The progress report becomes Raul's, using her template. Each branch writes its own line, and Keila approves North's. Teca keeps three lines about **boundaries**: what one branch changed that affects another. And both use the same rule when the question lands on the wrong desk: if the person is present, hand over; if not, say only what is on record and take the question to them.

On Friday, Helena writes to Teca again. The reply is one line: “that one is Raul's, copied here; on my side, North's local copy of the record now works for South too”.

**Who paid.** Raul's first two reports came out on the Monday, and Helena said that “it was better before”. Teca lost the work that showed most, in a role that already shows little. And the lines written by the branches are more optimistic than hers were: someone will have to check them.

**One step up.** A principal checks from time to time who is answering the questions from above, and hands back those that aren't theirs, including the flattering ones. A director looks at her own sent folder. Helena never appointed Teca to anything. She replied ten times to the person who wrote best, and **ten replies are worth an appointment**. The manager she had chosen herself was demoted without her noticing.

::: exercicio The question on the wrong desk
In a meeting with senior management, you are asked why the team of Davi, a colleague who isn't there, missed the deadline. You know the reason from a corridor conversation: he lost a member of the team and hasn't told his manager. What do you say there, in up to three sentences, and what do you do afterwards?
:::
::: solucao
There: “Davi answers for that, and he isn't here. What is on record is the new date, the 18th. I'll ask him to write to you by tomorrow.” Afterwards, you ring Davi the same day, tell him the question and the answer you gave, and warn him: “they'll want the reason. I think it's better coming from you”.

**Marking, from 0 to 5.** Says whose answer it is, without leaving management empty-handed (1). Keeps to what is on record, and doesn't hint at knowing more in order to look important (2). Tells the colleague the same day, with the words used (1). Leaves the difficult news with him (1). If the hidden reason puts someone at risk, everything changes: tell Davi that the matter has to go up today, with him or without him.
:::

## With the team's technical reference: the rule and its reason
This is the conversation in which Teca decides, and so it is the one that asks for most care. The tech lead knows the real limits: who is going on holiday, what breaks in the afternoon, the part of the system nobody likes to touch.

A shared rule that survives brings four parts: what must happen, the reason, how to check it and **when it does not apply**. Without the reason, the first exception becomes a quarrel. Without the last part, the first exception becomes a secret.

The size of the rule matters. In the Locaweb group, the standards said what must be done, and not how, and dealt only with the boundaries between systems. And there was a test of humility: if the teams did not adopt a standard, the group concluded that **the group** had failed to create something of value [@dediana2010, p. 6].

Notice the inversion. The usual reaction to an ignored rule is to enforce it. There, the ignored rule came back to the table as a defect of those who wrote it. That is not always fair: there are security rules nobody adopts for pleasure. It serves as a first hypothesis.

## With those who build: something that works, and a way back
The engineer receives from Teca a small example that works, with the hard case inside it. An example that only covers the happy path transfers confidence, and not knowledge.

What comes back from her is the richest part of the agreement: the interface that had to change, the time a call really takes, the assumption that fell. For that to happen, the path has to be short. In the companies Reiter studied, developers could hardly ever talk directly to the architects [@reiter2018, p. 122].

Should the architect program? The discussion is an old one. Almeida and colleagues cite a survey of open projects, with interviews, that found a benefit when architects write code [@almeida2022, p. 3]. We have not read the original study. In the German companies, the teams' request was similar: concrete solutions, hands on, instead of presentations [@reiter2018, p. 103]. The reason that seems strongest to us is information. Those who write a little code get the feedback without having to ask. The limit is clear too: if Teca takes on the week's urgent tasks, she becomes one more person on the team and abandons the other four branches.

Richards and Ford give this risk a name, the bottleneck trap. The architect keeps the code everybody depends on, usually the framework, and shares the day with meetings. The team waits for her. The way out they suggest is to give the critical part to the team and build a business feature that will only be needed one to three iterations later [@richardsford2020, p. 34]. At the clinic, the local copy of the record goes to Keila's team; Teca builds the vaccine reminder screen, planned for next month. If a meeting eats her afternoon, nobody stops. The question that shows whether the trap has already closed: which task is waiting for you today?

## The conversations the list did not have
The first pass listed four roles. Real architecture touches others, and their absence tends to appear only in the incident.

| Who | What only this person knows | What they need from Teca | Sign that the conversation does not exist |
|---|---|---|---|
| Front desk at the branches | What people do when the system goes down | To know what will change at the desk, beforehand | There is a notebook under the keyboard |
| The animals' owners | Why they give up halfway | A path that does not require an app | There are only accounts from those who managed |
| Those who operate the system | What fails at three in the morning | Limits, signals and what to switch off first | The person on call asks “is this ours?” |
| Security and privacy | What must not happen | The map of the data, early | The review is the last step |
| People who use a screen reader, or have low vision | What the screen does not say | To be invited at the prototype stage | “Accessibility is for phase 2” |
| The laboratory's supplier | What changes without notice | The volume and the peak hours | The change arrives as an error |

You do not need a weekly meeting with each of them. You need an agreement to exist, even if it says “twice a year, and call me if such a thing changes”.

## A request for help in five lines
The corridors of Denver showed that a poor question spoils the advice. Medicine has also tested the repair, at shift handover, when one person passes their patients to another.

A programme called I-PASS standardised that handover in five parts. In the original study, in nine hospitals and 10,740 admissions, medical errors fell from 24.5 to 18.8 per 100 admissions, and preventable events that caused harm, from 4.7 to 3.3 [@starmer2014]. The comparison is before and after, in the same hospital, and the package included training and follow-up, besides the format. There is no way to know how much is due to the five parts.

In Brazil, Deydson Soares introduced the system on the paediatric ward of a university hospital in São Paulo, in a master's thesis defended at the University of São Paulo in 2022. The handovers were recorded before and after. More relevant information came to be passed on **without making them longer**, and what grew most was the mention of what was pending and of the plan in case something went wrong [@soares2022]. Those are the two items a hurried conversation tends to skip.

Adapted by this lesson for a request to architecture, it looks like this:

1. **Weight.** “This is blocking Friday's delivery” or “I am curious”.
2. **Situation.** What the system does today, in two sentences.
3. **What has already been tried and ruled out**, with the reason.
4. **What may happen, and the plan if it does.**
5. **Return.** The person who received it repeats in their own words what they understood and what they will do.

The fifth line is the one that looks dispensable and the one that catches the error. It costs thirty seconds. The lesson [aula:interacao] shows the same format at the end of a partnership between teams.

## The same request, in two versions
The format looks bureaucratic until it is used. Compare. The case is fictional.

**Corridor version.** “Teca, is it all right if we keep the animal's photo with the record?” She pictures an identity photo, a small one, and says yes.

**Five-line version.**

1. *Weight:* it is blocking Friday's delivery at the North branch.
2. *Situation:* the record sits in the database shared by all five branches; today it holds only text.
3. *Already ruled out:* keeping it on the vet's phone, because she changes phones; sending it by message, because the owner did not give permission.
4. *What may happen:* there are three photos of the wound per visit, of about 4 megabytes each. If the branch loses its internet, we need to go on seeing patients.
5. *Return:* I will write on Friday to say what was settled.

The answer changes completely. The photos go somewhere else, and the record keeps their address. A photo of a wound taken at home may show people, and that brings privacy into the conversation. And the branch with no internet reappears. Teca answers by repeating: “I understand that these are photos of wounds, three per visit, and that the visit cannot stop. I will ask North to store them locally and send them later. It becomes a rule for all five if it works for two weeks”.

The engineer spent four more minutes writing. What she bought was not a better answer to the same question. **It was another question.**

**When the request is a good one and does not fit into the week.** Teca has three bad answers within reach: accept and delay something else in silence, refuse without explaining, or say “I'll see”. A model sentence, taken from the author's practice, shows the exchange: “I can look at it. What I owe right now is the record rule, for Friday. Would you rather swap it for that, or do this on Monday?”

The first part says that the request counts. The second puts on the table what would be left behind. The third hands the choice back. There is a limit: people can only trade away what is theirs. If another branch is waiting for the record rule, the question goes to both of them, together. And a request that involves danger to someone is not up for exchange. It goes to the front.

## In Brazil, whoever signs a building project says which part they answer for
Building has an institution that technology lacks. In Brazil, every contract for construction or engineering services, written or verbal, is subject to a Technical Responsibility Note, the ART (*Anotação de Responsabilidade Técnica*), which defines for legal purposes who is technically responsible for the undertaking [@lei6496, art. 1 and 2]. For architects there has been, since 2010, a Record of Technical Responsibility, the RRT (*Registro de Responsabilidade Técnica*), which starts from the authorship and co-authorship of the services [@lei12378, art. 45 and 46].

What matters here is the form, and not the fine. A person records that they answer **for that service**. Designing and carrying out may have records from different people. The question “who answered for this?” has an answer before the problem.

None of this applies to Teca. The law deals with regulated professions, and designing a booking system does not call for registration with a professional council. The idea can be copied all the same: beside each design that changes hands, one line saying **who answers for which part, and what was left with nobody**. The last half does most of the work. As for what a contract of yours requires, ask somebody qualified in law.

## An architecture group, with the numbers on the table
The group design, from Locaweb, has the most concrete description we found of a Brazilian company. The mechanics are worth seeing [@dediana2010, p. 3, 7-8].

- About twenty people, one or more from each of the thirteen teams. The authors estimate that above twenty the format breaks.
- Ten per cent of each one's time. A three-hour meeting at the start of the month and a one-hour one two weeks later.
- The person who leads **facilitates and does not decide**. Decisions come out by rough consensus.
- When consensus does not come, she decides, so as not to block. And the group treats that as a symptom: it later returns to the question “why can we not agree?”. The most common cause was lack of knowledge.
- A list of requests open to the whole company.
- Quarterly goals, few of them and the same for every team.

Do the sum that the text does not do. Twenty people at 10% add up to two people full time. It is the same cost as hiring two architects. What you buy is something else: twenty points of contact with the real system, instead of two. What you lose is something else too: nobody wakes up thinking about the whole. The account confirms the price. When the team's meeting and the group's fell at the same time, the team's usually won [@dediana2010, p. 10].

The goals existed for a reason that matters to the conversation with product. When the choice lay only with whoever looks after the product, architectural work could be dropped in favour of features, because that person was rarely able to assess it [@dediana2010, p. 6]. The goals put architecture at the table **as one more interested party**, with clear requests, instead of a voice that complains at the end.

## The middle step carries the message up
In Martini's proposal, the person in between looks after a set of teams. They receive the direction from technical leadership, take to the teams whatever might make one get in another's way, and send back up the real state of the system [@martini2015tese, p. 165-166].

The upward flow is what the companies had least of. Those at the top made commitments based on wrong assumptions about the system, for lack of a reliable path for the information to arrive [@martini2015tese, p. 165]. The validation was good and weak at the same time: in a questionnaire with participants from seven units, the median agreement was 5 out of 6, and after six months of use the companies reported signs of better conversation [@martini2015tese, p. 169]. Those are opinions of people who helped to build the proposal. The author himself calls the evaluation preliminary.

For the clinic, the minimum version fits in one sentence: in each branch, one person who already knows the system from the inside has **half an hour a week, by name in the diary**, to tell Teca what has changed. Without the half hour, it is goodwill. Goodwill runs out in the first difficult week.

## The size of the organisation changes the agreement
The same model does not serve one team and forty. The table sums up the texts of this part with the lesson's own judgement, and the bands are approximate.

| Size | Who plays the role | What to write down | First sign that it has been outgrown |
|---|---|---|---|
| One or two teams | Someone on the team, for a few hours | Who decides when they disagree | The same person explains the same thing for the third time |
| Three to eight teams | One architect and one person per team with a set slot | The five parts, for four roles | A decision has been waiting for more than a week |
| Nine to twenty teams | A group with people from the teams, and someone to facilitate | The boundaries, and goals that are few and shared | The group's meeting is always the first to be cancelled |
| More than that | Three heights, with the middle step recognised | The message's path upwards | The top promises what the system does not do |

Moving down a row too early costs meetings. Moving too late costs missed connections. The mistake we saw described most is another: copying the last row in a company that is on the second.

## Teca's agreement, filled in
| | Product owner | Project manager | Tech lead | Engineer |
|---|---|---|---|---|
| Teca receives | What comes first, and what happens if the second runs late | Dates and the reason for each | The limits of the team and the branch | What failed and what turned out better than agreed |
| Teca brings | Three paths: what each allows, costs and rules out | A range in days, with chance and dependencies | A shared rule, with reason and exception | An example that runs, with the hard case |
| First meeting | Before it enters the sprint | On the sprint's Monday | Before halfway | On the first day of the task |
| Return | At the review | When the range changes | A month after the rule | When a boundary changes |
| Who decides | Product owner | Project manager | Teca | Engineer |
| If they disagree | Her choice stands, with the risk in writing | His date stands, with the chance in writing | An exception with a deadline, reviewed in a month | Hers stands, and Teca changes the example |

The last row was written with everybody on a calm day. It is what makes the agreement hold on a bad one. People and rules are fictional; what the agreement needs to contain comes from the definition at the start of the lesson.

# quebre
## Three stamps on a drawing nobody checked
On the night of 17 July 1981, two suspended walkways in the lobby of a hotel in Kansas City collapsed. According to the report of the United States government's technical body, 113 people died and 186 were injured [@nbs1982, p. v]. The case is taught as a calculation error. Read through the roles, it is a case of exchanges.

The original design hung the second-floor walkway and the fourth-floor one from the **same** steel rods, which came down from the ceiling. Because it was hard to fabricate, the steel company proposed splitting each rod in two: one from the ceiling to the fourth floor, another from the fourth to the second. It looked like an assembly detail. The fourth floor came to carry the weight of the second as well, and the load on its connection doubled [@nbs1982, p. vi-vii; @hyatt1988, p. 529].

```svg alt="Two diagrams. On the left, a single rod from the ceiling holds both floors, and the fourth-floor connection carries one walkway. On the right, one rod goes from the ceiling to the fourth floor and another from the fourth to the second, and the fourth-floor connection carries two" legenda="Look at the yellow circle on the fourth floor. With one rod, the connection holds only its own walkway. With two, it also holds the one below. The drawing simplifies the real part."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M20 52H190M210 52H380" stroke="#a9b7c6" stroke-width="7"/><rect x="20" y="120" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="24" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">4th floor</text><rect x="20" y="200" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="24" y="191" font-size="15" text-anchor="start" fill="#a9b7c6">2nd floor</text><rect x="210" y="120" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="214" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">4th floor</text><rect x="210" y="200" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="214" y="191" font-size="15" text-anchor="start" fill="#a9b7c6">2nd floor</text><path d="M140 52V214" stroke="#34d399" stroke-width="5"/><path d="M130 138h20M130 218h20" stroke="#34d399" stroke-width="6"/><path d="M318 52V136" stroke="#fb8b8b" stroke-width="5"/><path d="M346 118V214" stroke="#fb8b8b" stroke-width="5"/><path d="M308 139h20M336 114h20M336 218h20" stroke="#fb8b8b" stroke-width="6"/><circle cx="140" cy="128" r="13" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="318" cy="128" r="17" fill="none" stroke="#facc15" stroke-width="4"/><text x="105" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">as designed</text><text x="295" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">as built</text><text x="105" y="40" font-size="15" text-anchor="middle" fill="#e6edf3"></text><text x="105" y="246" font-size="15" text-anchor="middle" fill="#34d399">one rod</text><text x="295" y="246" font-size="15" text-anchor="middle" fill="#fb8b8b">two rods</text><text x="105" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">connection load: 1</text><text x="295" y="272" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">connection load: 2</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M346 200V118L318 128V56"/></circle></svg>
```

A court later examined the conduct of the engineers responsible for the structure. The decision describes five exchanges that failed [@hyatt1988, p. 528-530].

**The ambiguous delivery.** The project engineer said he expected the steel company to design that connection. The drawing he sent said, by the conventions of the field, that the connection **was already** designed. The steel company worked on that reading. Each side thought the decision was the other's.

**The figure that stayed in the draft.** Information about loads was in the preliminary sketches and did not make it into the final drawing.

**The right question, from the person with least power.** A technician in the office noticed the change from one rod to two and took the doubt to the engineer. He was told it was basically the same concept.

**The question from another role.** One of the architects also asked whether the arrangement was safe, and was assured that it was. The commission that judged the case concluded that the assurance was given without the necessary calculations.

**The stamp.** The fabrication drawings came back with the review stamps of the contractor, the structural engineers and the architects [@nbs1982, p. vi]. The office's internal procedure required connections of that type to be checked in detail, and nobody checked that one.

Three roles signed. **Three stamps added up to zero checks, because each one counted as proof for the other two.**

The technical report holds a fact that complicates the tidy story. Even with the single rod, the original connection would have had only about 60% of the strength that the city's building regulations required [@nbs1982, p. iii]. The change did not spoil a good design. It took away the margin left in a design that was already fragile. The botched exchange was the last place where the error could have been seen.

Take from here four questions for any drawing that changes hands:

1. What does this document say **is already decided**? Did the person receiving it read the same thing?
2. What was in the draft and did not come through?
3. “It is basically the same thing”: who did the sum?
4. What does my “reviewed” mean? Write it: “I checked the measurements; I did not check the load”.

::: limite What this reading leaves out
The court decision deals with the professional registration of two engineers and of their company, and looks at what they owed. The contractor, the steel company, the architects and the owner appear in passing. Other investigations may distribute the causes differently. And a case chosen because it ended in tragedy does not tell how often a bad exchange ends well.
:::

## The ivory tower is sometimes a lack of time
It is tempting to read the distance between architecture and teams as arrogance. In Reiter's four companies, the word that comes back most is **capacity**. The architects did not have the hours to respond. Demand was much greater than the time available, and the teams said they felt poorly served [@reiter2018, p. 122-123].

The difference matters, because the remedies are opposite. Against arrogance, you train listening. Against lack of time, training people to listen makes it worse: the person listens better and answers even later. The repair is the one in the first pass, to stop deciding what does not need you.

There is a clue to tell the two cases apart. Ask the architect which requests she **turned down** in the last month. Someone short of time has a list and regrets it. Someone who is distant did not notice there had been requests.

Lack of time is one of several ways in which the role fails without anyone having behaved badly. The list below comes from the author's practice, with no study behind it, and is told through Teca.

| Way of failing | How it shows at the clinic | Cure |
|---|---|---|
| Invisible | She maps the five branches for three months, and nothing circulates | One page in the second week: the record rule and its reason |
| Blocking | The rule becomes a toll, and North opens a spreadsheet of its own | A ready-made path that saves North some work |
| Picked a side | The teams say “Teca speaks for the directors” | Criteria written before the case, the same for all five |
| Wrong language | The design is right, and nobody uses it | The same decision told as cost, time and risk |
| Only reacts | The whole week is other people's meetings | Two fixed hours for her own agenda |

The cures pull against each other. Publishing early solves the first way of failing and can open the second, if what circulates is an order. That is why the first page had better **help** someone do something. The one that forbids comes later, except where there is danger. This weighs more on whoever is first in the job: the custom she creates, good or bad, is the one the next person will inherit.

To find out which one you are in, ask two teams: “what have I written that you used this month?”

## The agreement can become a ritual too
Six months later, Teca's sheet is still on the wall. The Monday conversations take place, with the same four questions, and the answers come ready-made. Nothing that is said changes anything. How do you notice?

- **No return has brought a surprise** in the last four weeks. Either the design became perfect, or people stopped telling.
- **Whoever decides has never been challenged.** A living agreement is used to disagree from time to time.
- **The first meeting has drifted towards the end.** It started on the third day of the sprint and now falls on the eighth.
- **Somebody fills in the sheet for everyone.** The field is right, and the conversation did not happen.

The remedy is to do less. Cut the conversation that changes nothing, say that you have cut it and wait a fortnight. If nobody misses it, it was not an exchange. If somebody complains, that person has told you what the conversation was for, and the agreement can be rewritten from their sentence.

The same goes for the whole agreement. It is a crutch for people who are not yet in the habit of seeking each other out. When the habit arrives, the sheet can go. The danger is in throwing it away on the day a new person joins: to a newcomer, the habit is invisible.

## The role changes while the company changes
An agreement is a photograph. Thomas Mayer and Jan Recker followed a German car maker for two years during its move to agile methods at scale and looked only at the architecture role. They found competing expectations about what the person should do, more pressure to conform, more role conflict. People reacted by taking on responsibilities, communicating more, studying more and deciding more intensively. Their working environment became **less** stable, and not more [@mayer2026].

We read only the abstract, and it is one case. It warns of a trap: in the middle of the change, the dedicated architect accepts everything that was left without an owner. Six months later, the job description is the sum of the company's gaps. If Teca notices that the agreement has grown by three lines without losing any, it is time to review it.

## Translating is work, and it tends to stay invisible
Whoever takes the same fact to four people makes four versions, answers four sets of questions and appears in zero deliveries. At the end of the quarter, the product owner has a feature to show and the engineer has working software. The architect has a meeting that did not go wrong.

That produces two bad habits. The first is manufacturing documents to have something to show. The second is going back to deciding everything, because decisions show. Both are understandable answers to a poor measure. The partial solution is to record the effect in the other person's voice: “because of the range in days, the project manager brought the test forward”. One line a month, written by him.

Translation also weighs unevenly **on those who listen**. The newest person, the one who speaks the language of the meeting as a second language, the deaf person in a meeting with no captions, the one who works another shift: to them, the spoken version arrives by halves. An agreement that exists only in conversation favours those who are always in the conversation.

## Newcomers change the meeting, and that is good
The architects heard by Almeida and colleagues have a double view of newcomers in design meetings. They say that newcomers need more context and take the subject off course. They also say that it matters to have them there, because they do not carry the idea of what “cannot be done” [@almeida2022, p. 8]. One of the people interviewed says that a question from somebody who does not know forces you to explain, and that this is when you discover you did not understand what you thought you understood [@almeida2022, p. 10].

Put that together with the technician at the hotel. The question that would have avoided the worst was asked, by somebody with no power to insist. The problem was not a lack of attentive people. It was in what happened to the question. A decent agreement says what to do when the person asking does not accept the answer: **the doubt stays open, with a name and a date, until somebody shows the sum.** How to look after that climate is the subject of [aula:segpsico].

## When one of the chairs is taken by an agent
An agent that writes code also receives and brings, and the exchange with it has a defect of its own. In a demonstration published in 2026, changing only the wording of the request made the same service come out with quite different structures, from 141 to 827 lines, with no record of why [@konrad2026, p. 2-3]. It is an example from the authors, and not an experiment.

In Teca's agreement, the agent comes in **through the chair of whoever uses it**. The engineer still answers for what comes back. Two lines change. What Teca brings now includes the shared rule in a form the agent can read. And what comes back now includes the list of what it chose without asking. “The agent did it” is not the name of somebody who decides.

## What is not known about all this
It is worth saying clearly, before somebody pastes this lesson into a presentation.

- We did not find, in this search, a study that compares teams with and without a written exchange agreement and measures the product afterwards. The definition at the start is a proposal organised from neighbouring studies.
- The studies of architects read here are, almost all of them, of **perception**. They tell what people think.
- Zhiyuan Wan and colleagues heard 32 people in 21 organisations about architecture in practice, and most of the difficulties appeared in management, documentation, tools and process, and not in design technique [@wan2023, p. 1]. That supports the focus of this lesson, and it is one more set of interviews.
- The firmest numbers come from medicine and building. There, a person may die, the roles are regulated and the handover is repeated every day. Your project differs on all three points.

::: debate Is it better to have an architect or to train the team?
**In favour of having the person:** somebody needs to wake up thinking about the whole; the middle step, without a name, let debt grow between the teams; and a group at 10% of its time loses to the day's diary.

**In favour of training the team:** every decision that leaves the team loses information; a person with no hours becomes a queue; and knowledge that stays in one head leaves with it.

**Where each is right:** with one or two teams, train and distribute. With many teams and boundaries that change, have the person **and** the group, and measure the queue. The mistake is to hire the person so as not to have to talk.
:::

# agora
## Exercises, from recognition to decision

::: exercicio 1. What is missing from this agreement?
“Teca will support the booking team whenever needed.” Rewrite it with the five parts of the exchange agreement. Invent what is missing and mark what you invented.
:::

::: solucao
One possible version: “From the booking team, Teca **receives** the sprint's list of integrations, on Monday. She **brings** the shared rule for each integration and an example that runs. **When:** by the third day of the sprint, and again at the review. **Who decides:** Ravi, the team's technical reference, except for the format of the record, which is Teca's. **Return:** Ravi tells her which boundary changed.”

Everything in it was invented, and that is the point: “support whenever needed” says nothing that can be kept or called in. Notice that “whenever needed” also hands the team the work of noticing that it needs help.
:::

::: exercicio 2. Which boundary is this?
For each scene, say whether the problem is one of word, meaning or interest, and what to do first. (a) The front desk calls a “squeeze-in” what the team calls a “booking with no time”. (b) Product and engineering agree that it “works without internet”; for one that means looking up, for the other it also means saving. (c) The city-centre branch understands the new rule and refuses to adopt it, because it will lose the report the owner asks for every week.
:::

::: solucao
(a) Word. One glossary line, with the front desk's term on the screen. (b) Meaning. An example resolves it: “the internet goes down at 3 pm; where does the visit booked at 3.10 pm appear?”. (c) Interest. Explaining again does not help. Find out what the report guarantees to whoever produces it, and negotiate: the rule applies, and the report goes on existing by another route until a set date.

The most common mistake is to answer (c) with a training session.
:::

::: exercicio 3. The best day
Use the zone model with a delivery of 20 days. (a) Without calculating, say the latest day on which a single piece of advice can be at its best. (b) Teca learns at the rate $k = 0.2$ per day. Check that the best day lies between the sixth and the seventh.
:::

::: solucao
(a) Before day 10, by the theorem. (b) The sign of $V'$ is that of $g(t) = k(20 - t) - (e^{kt} - 1)$. For $t = 6$: $0.2 \times 14 - (e^{1.2} - 1) = 2.8 - 2.32 = 0.48 > 0$. For $t = 7$: $0.2 \times 13 - (e^{1.4} - 1) = 2.6 - 3.06 = -0.46 < 0$. Since $g$ only falls, the zero lies between the two.
:::

::: exercicio 4. How often does the test have to be right?
In the laboratory case, with a 25% chance, a 6-day delay and £900 a day, from what rate of being right does the £900 test pay for itself? And if the engineer says the test is right 70% of the time, what minimum chance of delay justifies it?
:::

::: solucao
The average saving is $0.25 \times a \times 6 \times 900 = 1350a$. To go above 900, $a > 900/1350 \approx 66.7\%$. With $a = 0.7$, the saving is $c \times 0.7 \times 5400 = 3780c$, and the test pays when $c > 900/3780 \approx 23.8\%$.

At 25%, the test pays by a narrow margin. A decision that tight calls for the question that costs nothing: what else would we learn from it? And the sum ignores the case in which the test warns of a delay that would not have come.
:::

::: exercicio 5. The stamp
Write the text that should go with the word “reviewed” in three situations: you checked only the names of the fields; you read everything and did not understand one part; you had no time.
:::

::: solucao
“I checked the names of the fields against the shared rule. I did not check volumes, nor what happens without internet.” “I read everything. I did not understand why the record is saved twice; my review does not cover that part until somebody explains it to me.” “I did not review it. Ravi can look at it by Wednesday.” The third is the hardest to write, and it is the one that would have changed most at the hotel in Kansas City: it removes the false proof from in front of the other two.
:::

## A qualifying question: the network that grew
::: exercicio 6. Eleven branches and one architect
The clinic bought another network and went from five to eleven branches, with seven teams. Teca is still on her own. Management asks for a proposal for the architecture role, in two pages, by Friday. The facts:

- Teca gave herself 7 for availability. The teams gave, on average, 4. Two teams did not reply.
- The director wants to hire two more architects “to deal with the queue”.
- One of the networks has Anselmo, who for nine years has solved every integration problem, without a title. He says he does not want to be a manager and that he is tired.
- In the last three months, 96 requests reached Teca. She classed 70 as “from one team only”. A tech lead disputes it: she says that in 15 of those the other team only found out later.
- The most experienced product owner is against an architecture group: “it will take people away from the features that pay the bills”.
- The receptionists of the network that was bought use a notebook to write down what the system does not accept. Nobody has asked what is in it.

Write the proposal. Deal with these points: (1) what the numbers say and do not say; (2) which design for the role you choose, and why; (3) what to do about Anselmo; (4) the reply to the product owner; (5) what you would do before Friday.
:::

::: solucao One defensible answer, with comments
**(1) Numbers.** The distance between 7 and 4 goes in the expected direction, and the two silences are worth more than the average: ring both teams. The 70 requests “from one team only” are Teca's classification, and the challenge changes the sum. If 15 affected other teams, those that cross go from 26 to 41 in three months, from 27% to 43%. The criterion of reach is being applied by the person who sees the effect least. None of this says whether the decisions were good.

**(2) Design.** Hiring two people for the queue increases the flow of a process that should not exist. I propose a group with one person from each team, at 10% of their time, with Teca facilitating, and a weekly hour for what crosses. Seven people at 10% add up to 0.7 of a person: less than one hire, and with seven points of contact. The group writes only the boundaries. **Price:** seven diaries, and the risk that the team always wins. **Review** in three months, with the teams' mark and the count of those that crossed without warning.

**(3) Anselmo.** He already stands on the middle step, with no name and no hours. Asking what he wants comes before any design. An honest offer: recognised time, two people learning with him, and shared on-call duty. If the answer is no, the risk is the company's, and recording what only he knows starts next week, in paid hours. Treating him as a “single point of failure” describes the network's problem as if it were his.

**(4) The product owner.** She is right about the fact: there will be fewer hours for features. The conversation is about interest, and not about explaining. Take her the 15 cases in which another team found out later, with the days lost in each, and ask her to say which number would convince her. Invite her to set the group's goals. If the 15 cases cost less than the group will cost, she has won the argument.

**(5) Before Friday.** Read the receptionists' notebook, with them. That is where the hard cases are that every example lacks.

**Another answer that holds up:** hire **one** person for the network that was bought, alongside Anselmo, and postpone the group until the integration is finished. It is preferable if the teams of that network do not trust the others yet: a group with half its chairs in silence takes the other half's decisions.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Numbers | Uses 7, 4 and 70 as facts | Notices the two silences | Redoes the sum with the 15 disputed and says who classified |
| Design | “Hire” or “set up a committee” | Chooses one and gives a reason | Gives a price, a review and the condition for choosing the other |
| Anselmo | Appears as a risk | Appears with his tiredness | Is consulted first, and the proposal accepts a no |
| Interest | Explains better to the product owner | Recognises her loss | Says what evidence would bring the proposal down |
| Who is missing | Only the technical roles | Mentions the front desk | Goes to the notebook before writing |

## A research project that fits in one semester
**Question.** When the person reviewing a design writes down **what they did not check**, do boundary defects appear sooner?

**Method.** A study in stages, with teams from one organisation that agree to take part. In weeks drawn at random, each team starts to write two lines in each review: “I checked” and “I did not check”. The same team's earlier weeks serve as the comparison.

**Data.** For each defect involving more than one team, the date it was born and the date it was seen. Two people classify, without knowing the week of origin.

**Analysis.** Difference in time to discovery, by team, with an interval. Register the plan beforehand.

**Threats to validity.** Writing “I did not check” may make the team look for more defects, and not only sooner. Those who agree to take part may already communicate well. And the effect of novelty tends to vanish: observe for at least three months.

**Ethics.** The sentence “I did not check” may become evidence against whoever wrote it. Agree beforehand that it does not enter performance reviews, and stop the study if it does.

# lembrar
## What is firm, what is measured and what is opinion
**This is a sum.** In the zone model, the best day for a single piece of advice comes before halfway through the delivery. It holds for as long as the two curves hold.

**This is measured, in other fields.** A corridor question arrives incomplete or wrong about half the time, in one hospital [@burden2012]. Standardised handovers came along with fewer errors [@starmer2014] and with more information in the same time [@soares2022].

**This is reported by people who work with architecture.** What meetings lack most is information about the problem [@almeida2022]. Those who offer rate themselves better than those who receive rate them [@reiter2018]. Product and architecture come closer when the subject is debt that spreads [@martini2015tese].

**This is proposed by this lesson.** The five-part agreement, the five-line request and the sheet for the week.

## Today's debate: a role, a person or a function spread out?
For thirty years people have discussed whether architecture needs a person. The current conversation has changed its question. Large companies have the person, autonomous teams make the choices, and the hard part is the middle. Mayer and Recker show that this middle moves while the company changes [@mayer2026]. A Polish survey of 54 practitioners shows that architectural decisions are often taken by people without the title [@borowa2026], a subject that [aula:papeis] develops.

If the function spreads, the word “architect” comes to describe **a conversation that somebody has to lead**, and the useful question is no longer who has the badge. It becomes: this week, who received, who brought, who decided and what came back?

The other side of this is serious. A function that belongs to everybody may belong to nobody. The Locaweb teams were doing well, each on the inside, when the whole was left with nobody to look after it [@dediana2010, p. 3].

## Three open questions, and how to investigate each one
::: aberto Does a written agreement improve the exchange or only document it?
**Why it is open:** proposals for large-scale roles have been assessed by opinion, and the author himself asks for longer validation [@martini2015tese, p. 171].

**Method:** draw at random which teams start the agreement first and which start three months later.

**Data:** boundary defects, time waiting for a decision and the availability mark, before and after.

**Threat:** teams talk to each other and copy the practice ahead of time.

**What would change the conclusion:** if the gain appears as early as the week of **writing** the agreement and does not grow afterwards, the credit belongs to the conversation.
:::

::: aberto Whom does research on architecture fail to hear?
**Why it is open:** the whiteboard study heard only architects [@almeida2022], and the one on product and architecture had six product people [@martini2015tese, p. 153].

**Method:** repeat the question “what was missing?” to the four chairs of the **same** meeting, separately.

**Data:** the four lists, and how far they overlap.

**Threat:** each person may name what the other chairs lack, and not their own.

**What would change the conclusion:** if the lists coincide, everybody lacks information equally, and translating between roles matters less than this lesson supposes.
:::

::: aberto What happens to the role when a machine does the translating?
**Why it is open:** summarising the same fact for four audiences is something language models already do, and we found no study that follows the effect on the role.

**Method:** a four-week diary with architects who use these tools, with copies of the generated texts and interviews with those who received them.

**Data:** what the text left out, who noticed and when.

**Threat:** those who use the tool because they like it tend to report well of it.

**What would change the conclusion:** if the recipients notice no difference and the returns keep coming, the valuable part of the role was in asking, and not in writing.
:::

## Take this into Monday
Choose **one** person you exchange work with, in any role. Fifteen minutes.

1. “What do you need to receive from me to decide better, and in what form?”
2. “Until what day does that still change anything for you?”
3. “What do I need to know that only you know?”
4. “Who decides when we disagree?”
5. “What mark, from 1 to 10, do you give my availability?” Say yours afterwards.

Write the answers in five lines and send them back for the person to correct. The correction is the part that counts.

**When not to use it.** In a small team that sits together, the agreement already exists in the conversation; writing it down only adds paper. When the person is overloaded, the first step is to take work away, and not to add a meeting about how to ask for work. And, if the organisation wants the agreement so as to have somebody to blame later, refuse: a paper that serves as evidence against somebody stops receiving the truth.

## What would make this lesson change its advice
If a study with a comparison shows that teams with no architect, with well-written boundaries, produce as well as those that have one, the defence of the role shrinks to moments of change. If the return from practice can be read straight from the software and its operation, with nobody telling it, the fifth part of the agreement changes form. What this lesson bets will remain is the reason for both things: **those who decide far from the effect need somebody to tell them, in time, what they are not seeing.**
