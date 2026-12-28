# ideia
## The risk belongs to the module, and the person pays most for it
In the first pass, Sônia swapped one question for another. "Who is indispensable?" is about people. "Which part is left with nobody?" is about the work. The swap looks like good manners. It changes what can be done on Monday.

If the problem is Noemi, the ways out are poor: watch her, hold on to her with a pay rise, replace her. If the problem is that the diary and the results have a single name, the way out is clear: a second name. The same fact, described in two ways, leads to two different meetings.

There is another reason to talk about the module. The person who carries the concentration is usually the first to be harmed by it. Noemi fixed the results module from the airport. The clinic lost a few hours. She lost her holiday.

::: definicao Concentration of knowledge, in this lesson
A situation in which necessary work can be done, in the time it is needed, by only a few people. It is a property of the **relation** between three things: the work, the people available and the time the service can bear to wait. **Key person** is a short way of saying "the person on whom the design of the work came to lean". It is neither praise nor an accusation.
:::

The third element is the one most often forgotten. If results could wait twenty days, a single name would not be a risk. If billing had to be back in ten minutes, two names who sleep at night might not be enough. Before counting names, ask: **how long can this part wait?**

This lesson keeps to measuring and reducing that concentration. Finding this risk among the others belongs to [aula:riscoarq]. Changing the habit of rewarding whoever puts out fires is [aula:heroi]. The load that makes people ill is [aula:burnout].

## A count named after an accident, and two definitions that disagree
Software teams use *truck factor* or *bus factor* for the smallest number of people who would have to leave for the project to stop. The image is of someone being run over. It caught on because it shocks, and it has two defects. It makes a joke of colleagues dying. And it suggests that a departure is always sudden, total and final, when the most common one is a holiday. Here the count is called **how many people can leave**.

The idea seems to have a single meaning. Sebastiano Piccolo and colleagues, from Italian universities, showed in 2026 that there are two, and that the literature mixes them [@piccolo2026, p. 1-2].

- **Criticality:** what is the **smallest** group whose departure compromises the work?
- **Redundancy:** what is the **largest** group that can leave without compromising it?

The first number measures the worst case. The second measures the slack. A team may have plenty of slack, with several people free to travel, and still stop if one particular person leaves.

It also remains to say what "stop" means. Almost every method uses a cut-off: the project stops when more than half of its parts are left with nobody. Apply that to the clinic.

| Who leaves | Parts left with nobody | Half or more? | More than half? |
|---|---|---|---|
| Noemi | diary and results: 2 of 4 | yes | no |
| Tadeu | none | no | no |
| Lia | none | no | no |
| Noemi and Tadeu | diary, results and billing: 3 of 4 | yes | yes |

If stopping means losing "half or more", the clinic's number is one. If it means losing "more than half", it is two. Nobody learned or forgot anything between the two definitions. A dashboard that shows a green "2" may be showing a choice of words.

```svg alt="The same clinic measured in two ways: with the cut-off at half or more, one person; with the cut-off at more than half, two people. The results module still has a single name in both" legenda="The team is the same on both sides. Only the definition of stopping changes. Read at the bottom what neither of them shows."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="12" y="12" width="182" height="164" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="103" y="42" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">half or more</text><text x="103" y="104" font-size="48" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="103" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">departure, and it</text><text x="103" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">counts as stopped</text><rect x="206" y="12" width="182" height="164" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="42" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">more than half</text><text x="297" y="104" font-size="48" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="297" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">departures, and it</text><text x="297" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">counts as stopped</text><rect x="12" y="190" width="376" height="66" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="217" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">in both cases:</text><text x="200" y="241" font-size="15" fill="#e6edf3" text-anchor="middle">results and diary have one name</text></svg>
```

## One number per project hides the part that matters
The table shows a flaw larger than the cut-off. For Sônia, losing the results module is already serious, even if it is only 25% of the parts.

::: teorema Plenty of slack does not protect a critical part
For any number $k$, there is a team in which more than $k$ departures are needed to bring down half of the parts, and in which a single departure brings down the most important one.
:::

::: demonstracao
Take four parts. The first has a single name, Ana's. Each of the other three is known by the same $k + 1$ people, and Ana is not among them. To bring down two parts, half of the four, at least one of the last three must fall, and that requires all $k+1$ people to leave. The team's number is therefore greater than $k$. And Ana's departure, alone, leaves the first part with nobody. Call that part "the most important one", and the claim is proved.
:::

The consequence is direct: **count names per module, not per project**. The clinic's sheet, with four lines, says more than any index. The single number is useful for comparing hundreds of projects in a study. For looking after one team, it summarises too much.

There is also a limit on calculation. Piccolo and colleagues proved that finding the exact number, in both versions, is NP-hard: no fast method is known for the general case [@piccolo2026, p. 1, 7-9]. For a team of ten this does no harm, because there are 1,024 combinations and any computer can test them all. For a project with a thousand contributors, what gets published is an approximation.

## Concentrating knowledge is also a good idea
It would be convenient to treat concentration as a mistake. Economics explains why it turns up everywhere. Gary Becker and Kevin Murphy recalled, in 1992, that dividing work raises output: people who devote themselves to a few tasks get better at them. And they proposed that the limit to this division tends to come from the cost of **coordinating** specialists and from the general knowledge available [@becker1992].

Read that way, Noemi is not an accident. She was the one who got good at the results module, and so every new results fault went to her. Each step was sensible. The sum left the clinic without a second key.

So the target cannot be "everyone knows everything". That throws away what is gained by going deep, and it wears out people who have to know it all. The target is more modest: that someone else can keep the service standing, perhaps more slowly, until the specialist returns. **The second person does not have to be another Noemi.** They have to be able to open the theatre.

## Knowing who knows is knowledge too
A team holds two things. One is what each person knows. The other is the **map** of who knows what. The second seems too plain to mention until someone new arrives and asks "who do I talk to about this?".

Research on teams takes that map seriously. Leslie DeChurch and Jessica Mesmer-Magnus brought together 65 studies on what is called team cognition, knowledge organised in common. Teams with more of it coordinated their work better, were more motivated and performed better, even after discounting the effect of behaviour and motivation [@dechurch2010]. These are correlations, which we read in the abstract, and the study covers more than the map of who knows what.

For the clinic, the consequence is that Noemi concentrates two things. She knows how to fix the results module. And she knows that the Friday fault is solved by ringing one person at the laboratory. The second piece of knowledge fits on one line and is hardly ever asked for. When someone leaves, this is often the first fright: nobody knows even whom to ask.

That is why the sheet of names helps before any pairing starts. It publishes the map. Tadeu thought he was not allowed to touch the diary, and Noemi thought nobody wanted to. Both mistakes were about the map, not about the system.

## The investment fund world puts this in a contract
Outside software, some people treat the subject in writing. Investors who hand money to a fund manager for ten years want to know who will be deciding. The international association of those investors, ILPA, recommends that the contract name the people who really determine the results, and not only the founders. If one of them leaves, investors are told immediately and can reconsider their commitment [@ilpa2019, p. 19].

Three habits work for a clinic. **Name by real role**, not by job title. **Agree beforehand** what happens in an absence, while nobody is frightened. And **prepare the succession openly**, saying who is being prepared. The same text asks managers to look after planned and unplanned transitions alike.

What should not be copied is the tone. In a fund, the clause protects the investor. In the clinic, the agreement protects Noemi too.

# imagine
## The copied key opens the door and does not teach anyone to sing
**Where it is right.** Thirty people on the pavement because of one key is the exact shape of the problem. The talent was there. Access was missing. In many teams the dependence is of that kind: a password, a permission, a contact. Before planning months of teaching, see whether what is missing is a copy.

**Where it misleads.** A key is copied in ten minutes, and the copy is identical. Knowing how to fix the results module cannot be copied. It is learned, it takes time, and it is lost without use. People who treat knowledge as a key write a manual in one afternoon and think they have finished.

**What it hides.** The story does not say why only Noemi had the key. Perhaps nobody wanted the task. Perhaps she asked for a copy three times. Perhaps opening the theatre was the one moment when the choir thanked her. The reason changes the repair, and only a conversation will reveal it.

# preveja
## The most common prediction is "if it comes to it, we will manage"
Elgun Jabrayilzade and colleagues asked 269 people who work with software. In the past year, 63% had worked on at least one project where they felt a high risk of being left with nobody who understood it. Only 19% had ever been on a project where that number was communicated to them [@jabrayilzade2022, p. 7]. The risk was felt and not spoken.

The same survey separated two problems that tend to travel together. One is permanent loss. The other is work that stalls when a few people fall ill or go on holiday. The second was reported as more frequent than the first [@jabrayilzade2022, p. 6-7]. It is the clinic's case. A plan made only for resignations leaves out what happens every August.

Before the questionnaire, the group interviewed twelve professionals. Those who had managed described the price: in one case, it took up to six months of one person's work to put the project back on course; in two, parts of the system had to be rewritten from nothing [@jabrayilzade2022, p. 6]. "We will manage" is often true. What the sentence leaves out is the bill.

The sample was recruited partly on social media and inside a tools company, and the answers are perceptions. It shows that the subject is common. It does not measure how many projects really stop.

## "I have seen it done, so I know how"
Lia distrusted the manual with a good sentence: when she fixes something, she finds out what she has not understood. Michael Kardas and Ed O'Brien tested a related idea in six experiments, with 2,225 participants. The more people watched someone do something, the more they believed they could do it. The skill did not improve: not at darts, not in the dance step, not in the game. A small taste of the task, such as holding the juggling pins, was already enough to shrink the illusion [@kardas2018].

The tasks were physical and lasted a few minutes, and we know the study through its abstract. Carrying it over to repairing a system is this lesson's inference. The advice that follows costs little: when knowledge is being passed on, **the person learning has their hands on the keyboard from the first afternoon**. A recorded session, with Noemi explaining and Lia nodding, produces confidence in both and little more.

One person interviewed by Martin Robillard, in a study of 27 professionals at three companies, said the same in other words: during the explanation you seem to have understood everything; when a customer's problem arrives, the story is different [@robillard2021, p. 1298].

## "Anyone who has touched it knows it"
The optimistic count in the first pass added up names in the history. The opposite mistake exists too: counting **too few** people. Fahimeh Hajari and colleagues measured five large open source projects. Looking only at who wrote the files, on average 80% of them had at most one active person who knew them. Counting those who reviewed as well, the share at risk fell to 33% [@hajari2023, p. 7].

So the history errs in both directions. A comma counts as knowledge, and a careful review does not. That is why Sônia's sheet began with a question put to people. The history is useful for finding out **whom to ask**.

## "The machine wrote it, and the name is mine"
There is a new prediction error. Otávio Cury and Guilherme Avelino, of the Federal University of Piauí in Brazil, asked what happens to these counts when part of the code comes from an AI assistant. The history records the author. She may not have understood what she accepted. The two simulated several degrees of this situation, and most scenarios changed the result of the key people calculation [@cury2025, p. 1].

It is a simulation on public projects, and the size of the effect depends on how much you suppose the person failed to learn. The direction is a concern: the number may say "two people know this" when nobody does. The question on the sheet still holds and gains a few words: who would fix this today, without help **and explaining what they did**?

# rodar
## What the second person buys, in numbers
The clinic's sheet treats "having two names" as good and "having one" as bad. How much better is it? A small model answers. Suppose that, on any given day, each person is away with chance $a$, because of holiday, illness, a course or other work. And suppose, for now, that absences have nothing to do with each other. A part with $n$ names is uncovered when all of them are away:

$$ \Pr[\text{nobody}] = a^n $$

With $a = 15\%$, a value made up for this lesson, one name leaves the part uncovered on 15% of days. Two names, on 2.25%. Three, on 0.34%.

::: teorema Each extra name is worth less than the one before
The gain from going from $n$ to $n+1$ names is $a^n(1-a)$, and it shrinks with each name.
:::

::: demonstracao
The gain is $a^n - a^{n+1} = a^n(1-a)$. The next gain is $a^{n+1}(1-a)$, equal to the previous one multiplied by $a$. Since $a < 1$, it is smaller.
:::

The second name removes almost 13 points. The third removes fewer than 2. That is the numerical reason for aiming at "two per module" before any third, and it comes with a condition, which a later section shows.

## The next pairing goes where an absence hurts most
The clinic has time for one pairing. The modules do not all weigh the same. Use the number of faults per month as the weight $w$. The expected harm of a module with $n$ names is $w\,a^n$, and the gain from teaching one more person is $w\,a^n(1-a)$.

| Module | Faults per month | Names today | Gain from one more name |
|---|---|---|---|
| Results | 4 | 1 | 0.51 |
| Diary | 1 | 1 | 0.13 |
| Billing | 2 | 2 | 0.04 |
| Stock | 1 | 2 | 0.02 |

The gain is in faults per month that would no longer find an empty room. The faults for results and diary are those of the case; the other two were invented to complete the sum. The order is clear: results, diary and, only much later, the rest. Notice that billing fails more often than the diary and comes behind it, because it already has two people.

::: teorema Always choosing the largest gain is the best plan
If every pairing costs the same and adds one name to one module, giving each new pairing to the module with the largest gain $w\,a^n(1-a)$ minimises the total harm for any number of pairings.
:::

::: demonstracao
With $k$ pairings, a plan picks $k$ gains, and within each module it has to collect the gains in order, from the first to the last. Inside a module they shrink, by the previous theorem. So the $k$ largest gains in the whole clinic can always be collected without jumping the queue: if one of them is on the list, those that come before it in the same module are larger and are on it too. Always choosing the largest gain available collects exactly those $k$. No other plan adds up to more.
:::

In the first pass, the recommended pairing was Lia on the diary. Here the results module comes first. Both sums are right, because they answer different questions. The first counted **modules with a single name**, and the options on offer did not include the results. The second counts **faults with nobody to attend to them**. Before discussing the plan, agree which of the two the clinic wants to reduce.

## The three choices from the first pass, put through the same sum
Go back to the twenty days of holiday. The results module fails four times a month, and the diary once. In twenty days, expect 2.7 results faults and 0.7 diary faults. One number is missing from the case: the chance $q$ that the person who was prepared solves a fault alone. Suppose 80% for Tadeu, who spent three weeks only on the results, and 60% for someone from outside who tried to learn two modules in the same time.

| Plan | Unattended faults during the holiday | Names on the results afterwards | Who pays |
|---|---|---|---|
| None | 3.3 | 1 | The clinic and the animals |
| Standby for the results | 0.7 | 1 | Noemi, with her rest |
| Pairing only on the results | 1.2 | 2 | The managers, with postponed releases |
| Someone from outside | 1.3 | 1 | The managers, in money; Noemi, by teaching |

If you look only at the second column, standby wins. That is how it perpetuates itself: in the short term, calling whoever already knows is always best. The third column shows that it leaves everything the same for the next holiday. The fourth shows where the good result came from.

And does the pairing pay for itself? Nine afternoons from two people are about 72 hours. Suppose each unattended fault costs 12 hours of work and rework. The pairing has to avoid six. During the holiday alone it avoids about two; after that, at 0.51 a month, it takes almost eight months to make up the rest, supposing that Tadeu, with practice, by then solves them all. The sum includes only the clinic's hours. Noemi's sleep and the animal that waited for a result are not in it, and they should be written beside it.

The values of $q$ and of the cost are made up. Redo it with your own and see whether the order changes. If Tadeu has only a 20% chance of solving a fault, the pairing hardly helps during the holiday (2.8 unattended faults, against 3.3), and it is still the only plan that changes the third column.

## Two names that vanish together count as one
The supposition of unrelated absences is the most fragile. Tadeu and Lia may catch the same flu. They may go to the same wedding, leave for the same company or be cut in the same reorganisation. Let $c$ be the chance of an event that takes everyone at once.

$$ \Pr[\text{nobody}] = c + (1-c)\,a^n \ge c $$

With $c = 2\%$ and $a = 15\%$, one name gives 16.7%; two, 4.2%; three, 2.3%; and ten names, 2.0%. From the third onwards, almost nothing changes.

```svg alt="Bars with the chance of a module being left with nobody: 16.7 per cent with one name, 4.2 with two, 2.3 with three and 2.0 with ten. A line marks the floor of 2 per cent" legenda="The second name buys almost everything. After the third, what remains is the yellow floor: the events that take everyone together. Made-up numbers, calculated for this lesson."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">chance of having nobody</text><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="49.02000000000001" width="56" height="156.98" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="62" y="40.02000000000001" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">16.7%</text><text x="62" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><rect x="128" y="166.51999999999998" width="56" height="39.480000000000004" rx="3" fill="#facc15" stroke="none" stroke-width="2"/><text x="156" y="157.51999999999998" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">4.2%</text><text x="156" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><rect x="222" y="184.38" width="56" height="21.619999999999997" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="250" y="175.38" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">2.3%</text><text x="250" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><rect x="316" y="187.2" width="56" height="18.8" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="344" y="178.2" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">2.0%</text><text x="344" y="229" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">10</text><path d="M20 187.2H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="384" y="130" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">floor: 2%</text><path d="M352 138V163.2" stroke="#facc15" stroke-width="0"/><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">names on the module</text></svg>
```

The floor does not fall with more people from the same group. It falls with **different** people: another team, another city, another shift, a contractor with an agreement, a written record that an outsider can follow. This is the case in which documentation beats pairing. If everyone leaves on the same Friday, only what is written stays.

## The second key rusts
Time is still missing. Tadeu learns the results module in July. By December, nobody has called him again. Does he still know?

Corey Tatel and Phillip Ackerman brought together 457 reports on skills lost through lack of use. Half of what had been gained in training was lost in about 6.5 months when accuracy was measured, and in 13 when speed was [@tatel2025]. These are procedural skills with a motor component, and we read the abstract. In the survey by Jabrayilzade, meanwhile, 76% of people thought that knowledge of a file is lost over time; the median estimate for losing half was four months, with little agreement [@jabrayilzade2022, p. 7]. The first is a measurement of something else. The second is an opinion about the right thing. Both point to **months**, not years.

There is a real case, told to Robillard. A team of four people working full time went, from one day to the next, to spending eight hours a month on the same system. Nobody left. All four names stayed on the sheet. Some time later, their manager realised that the team had forgotten information it had never written down, because nobody imagined needing it [@robillard2021, p. 1297]. It is a single account, with no measurement. It shows a loss that no count of departures records: **the person stayed, and the knowledge went**.

Use a half-life $h$, in months, as a rough draft. After $t$ months without practice, the fraction $2^{-t/h}$ remains. To stay above a level $\theta$ at all times, the interval between practices has to obey

$$ t \le h \log_2 \frac{1}{\theta} $$

With $h = 6.5$ and $\theta = 80\%$, that gives about two months. With $h = 4$, a little over one.

```svg alt="Two curves over twelve months. The one without practice falls from 100 to 28 per cent. The one with practice every two months stays between 81 and 100 per cent" legenda="Dashed: Tadeu learned and was never called again. Solid line: he fixes a fault every two months. Drawing of a simple model, with a half-life of 6.5 months; it is not a measurement of any team."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M50 30V200H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50.0 40.0L56.9 44.2L63.8 48.3L70.6 52.3L77.5 56.2L84.4 60.0L91.2 63.7L98.1 67.2L105.0 70.7L105.0 40.0L111.9 44.2L118.8 48.3L125.6 52.3L132.5 56.2L139.4 60.0L146.2 63.7L153.1 67.2L160.0 70.7L160.0 40.0L166.9 44.2L173.8 48.3L180.6 52.3L187.5 56.2L194.4 60.0L201.2 63.7L208.1 67.2L215.0 70.7L215.0 40.0L221.9 44.2L228.8 48.3L235.6 52.3L242.5 56.2L249.4 60.0L256.2 63.7L263.1 67.2L270.0 70.7L270.0 40.0L276.9 44.2L283.8 48.3L290.6 52.3L297.5 56.2L304.4 60.0L311.2 63.7L318.1 67.2L325.0 70.7L325.0 40.0L331.9 44.2L338.8 48.3L345.6 52.3L352.5 56.2L359.4 60.0L366.2 63.7L373.1 67.2L380.0 70.7" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M50.0 40.0L56.9 44.2L63.8 48.3L70.6 52.3L77.5 56.2L84.4 60.0L91.2 63.7L98.1 67.2L105.0 70.7L111.9 74.1L118.8 77.4L125.6 80.7L132.5 83.8L139.4 86.9L146.2 89.8L153.1 92.7L160.0 95.6L166.9 98.3L173.8 101.0L180.6 103.6L187.5 106.1L194.4 108.6L201.2 111.0L208.1 113.3L215.0 115.6L221.9 117.8L228.8 120.0L235.6 122.1L242.5 124.2L249.4 126.1L256.2 128.1L263.1 130.0L270.0 131.8L276.9 133.6L283.8 135.4L290.6 137.1L297.5 138.7L304.4 140.3L311.2 141.9L318.1 143.4L325.0 144.9L331.9 146.4L338.8 147.8L345.6 149.2L352.5 150.5L359.4 151.8L366.2 153.1L373.1 154.3L380.0 155.5" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><text x="44" y="45" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="216" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">practises every 2 months</text><text x="150" y="172" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">does not practise</text><text x="372" y="178" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">28%</text><text x="50.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">0</text><text x="105.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><text x="160.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><text x="215.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><text x="270.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><text x="325.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><text x="380.0" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><text x="216" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">months</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M50.0 40.0L56.9 44.2L63.8 48.3L70.6 52.3L77.5 56.2L84.4 60.0L91.2 63.7L98.1 67.2L105.0 70.7L105.0 40.0L111.9 44.2L118.8 48.3L125.6 52.3L132.5 56.2L139.4 60.0L146.2 63.7L153.1 67.2L160.0 70.7L160.0 40.0L166.9 44.2L173.8 48.3L180.6 52.3L187.5 56.2L194.4 60.0L201.2 63.7L208.1 67.2L215.0 70.7L215.0 40.0L221.9 44.2L228.8 48.3L235.6 52.3L242.5 56.2L249.4 60.0L256.2 63.7L263.1 67.2L270.0 70.7L270.0 40.0L276.9 44.2L283.8 48.3L290.6 52.3L297.5 56.2L304.4 60.0L311.2 63.7L318.1 67.2L325.0 70.7L325.0 40.0L331.9 44.2L338.8 48.3L345.6 52.3L352.5 56.2L359.4 60.0L366.2 63.7L373.1 67.2L380.0 70.7"/></circle></svg>
```

Now connect that to how often faults happen. The results module fails four times a month: taking turns keeps both people sharp, at no cost. The diary fails once a month: taking turns gives one practice every two months, right at the limit. And a module that fails once a year leaves **both** people rusty. Taking turns is no use there. It needs rehearsal: provoke the fault in a test environment and ask each of them to solve it.

The rule that stays: **a name on the sheet has an expiry date**. Write beside each one when that person last fixed a fault without help.

## Rehearsing a rare fault, in one afternoon
Rehearsal sounds like something for aircraft. A clinic holds its own with a test computer and two hours. The script is this lesson's proposal.

1. **Choose a fault that has already happened.** Inventing a disaster makes for good talk and teaches little. Take the last one Noemi solved.
2. **Reproduce it far from the real service.** A copy of the system, with fictitious data. If there is no copy, that is the rehearsal's first finding.
3. **The second person works, and the one who knows stays quiet for fifteen minutes.** This is the hardest rule to keep. The silence shows what the written record does not say.
4. **Note where they got stuck, not how long they took.** A stopwatch turns a rehearsal into an exam, and people in an exam hide their doubts.
5. **Repair one thing on the same day:** a line in the record, a missing permission, an old phone number.
6. **Write the date beside the name.** That is what renews it.

Failing the rehearsal is the best possible result in May. The same failure in August would have an animal waiting.

## Six weeks of handover, from the invitation to the proof
The script below is for one module and two people. The order matters more than the durations, which are this lesson's suggestion.

1. **A conversation with the person who knows, before any announcement.** "What in this part weighs on you? What would you like to go on doing? What would you be glad to let go?" The plan changes with the answer.
2. **An agreement with the managers.** Which release will wait? Without that, the teaching becomes extra work for someone who already has too much.
3. **First afternoon: the map.** The learner draws what they have understood, and the one who knows corrects it. The other way round, with the expert drawing and the other person nodding, misleads them both.
4. **Real faults, the learner's hands.** The person who knows sits beside them and answers questions. They touch the keyboard only if the service is in danger.
5. **Every surprise becomes a record.** A test, if it is a rule. Two lines, if it is a story: "this field accepts zero because the old laboratory sent it that way".
6. **One fault without help.** The expert hears about it only afterwards.
7. **One real absence.** Three days, then a week, without a phone. Whatever goes wrong joins the list, and nobody looks for a culprit.
8. **A date to practise again.** By the sum above, within two months.

Step 7 has a curious precedent. The central bank of the United States considers it a basic principle of control that people in sensitive positions at a bank stay away from their duties for at least **two consecutive weeks**, including electronic access, with the work done by someone else [@sr9637]. The reason is fraud: many frauds depend on the continual presence of whoever commits them. The side effect is what matters here. A bank that complies finds out every year, in safe conditions, what only one person knows how to do.

Use the mechanism, not the motive. A holiday without a phone is the most honest test there is of the second key. Presenting it as suspicion spoils both.

# linhas
## Asking the question in a way that can be answered
"Who can fix a fault here without help?" is a good question and a delicate one. Asked in public, it produces two distortions. Shy people take themselves off the list. People afraid of looking dispensable put themselves on every line.

Three sources, compared, correct much of this.

1. **The person, in private.** "If this stopped today and you were alone, what would you do first?" A concrete answer is worth more than a yes.
2. **Those who work beside them.** "If Noemi did not answer, whom would you call?" When three people give the same second name, it probably exists.
3. **The history, as a reminder.** "I saw that you worked on the results in March. What was it?" Sometimes it was a comma. Sometimes it was the hardest repair of the year.

On its own, the history is quite good on **who** and less so on **what would happen**. In the study by Avelino and colleagues, 84% of the valid answers agreed, at least in part, with the people identified as main authors. Only 53% agreed, at least in part, that the project would be in trouble without them [@avelino2016, p. 1]. The teams counted on an active community, documentation and people ready to take over, things the history does not see.

When the sources disagree, do not take an average. The disagreement is the finding. If Tadeu says he knows billing and nobody would call him, there is either hidden knowledge or a little too much confidence, and one afternoon of practice settles the doubt.

## Management is also a part with a single name
Sônia began the question with her own name, and the room laughed. It was the best question of the day. Which part of the clinic is left with nobody if **she** leaves?

People who manage tend to concentrate something that appears in no system: approving an expense, talking to the supplier, deciding whether to close early. These are decisions, and a stalled decision is a stalled service too. The line on the sheet looks like this: "Authorise an urgent purchase: Sônia. Can wait: one day."

Here the second key is a written delegation: who decides in her absence, up to what amount, and what has to be reported afterwards. Besides protecting the service, it changes the tone of the conversation. A sheet that begins with management does not look like a hunt for anyone. How to hand over autonomy bit by bit is the subject of [aula:delegar].

## Leaving comes in more than one shape, and each asks for its own preparation
Robillard analysed 41 situations of loss described by professionals and noticed that the image of someone being run over covers only one corner of the picture. He separates three questions [@robillard2021, p. 1295-1297].

- Is the departure **sudden or anticipated**? A resignation with two weeks' notice can be sudden for those who stay.
- Is it **permanent or temporary**? Holidays and leave cause effects similar to those of a departure.
- Is it **complete or partial**? Someone who has retired may answer the phone. Someone who moved to another team, inside the same company, may already have forgotten everything.

The last observation knocks down a common supposition. "She only changed departments, she is right there" is not a plan. The study also records the awkwardness of those who stay: some avoid getting in touch with a former colleague, even when they could.

| Situation | What works | What there is no time for |
|---|---|---|
| Booked holiday | Pairing beforehand, a three-day rehearsal | Nothing: there is time for it all |
| Unexpected leave | A second person already up to date, a record of how to keep things standing | A handover |
| Retirement | Months of working together, written stories, an agreed visit afterwards | Recovering what nobody asked |
| Change of team | Hours reserved in the new role, with an end date | Counting on goodwill |
| Departure within days | A list of what only she does, with the three most urgent items | Teaching everything; choose |

The table is this lesson's. Unexpected leave deserves care: plan for "someone away for three months", without ever asking or guessing who, or why. Pregnancy, illness and caring for family do not go into a risk spreadsheet. The sheet has names on modules. It has no reasons.

## The first morning of an absence nobody expected
Every preparation leaves a gap, and one day it appears at eight in the morning. Haste pushes towards the worst way out, which is to ring the person who is ill. A script written beforehand helps you resist.

1. **Declare what has stopped.** "No results today. We will give more news at eleven." People who are waiting decide better with bad news than with silence.
2. **Cut down to what cannot wait.** Three urgent results, by phone and on paper. The rest joins the queue.
3. **Look in this order:** the written record, the second person, whoever has fixed something similar, the supplier.
4. **Touch only what can be undone.** Copy it first. If you do not know why it is that way, do not improve anything.
5. **If contact with the absent person is truly unavoidable,** a single member of management decides it, with a single question and the freedom not to answer. During sick leave, nobody calls.
6. **At the end of the day, write down what was missing.** That list is the best teaching plan the clinic will ever have.

Item 5 is the one most often broken. When ten colleagues send "one quick question", none of them feels they have disturbed anyone, and the person has worked all day.

## What is lost is not all of one kind
When someone says "she knows everything", it is worth asking what is inside that everything. Each kind is passed on in its own way.

| What she knows | Example in the clinic | How it is passed on | Cost |
|---|---|---|---|
| Where it is | The laboratory password is in the safe | A copy, with access control | Minutes |
| Whom to talk to | The person at the laboratory who sorts it out | An introduction, in a call between three | One conversation |
| How it is done | Resending a stuck result | Do it together, then alone | Afternoons |
| Why it is that way | The field accepts zero because of the old system | Tell the story and write two lines | One conversation, if held in time |
| When to be suspicious | "That error goes away on its own; the other one, never" | Many cases, with someone commenting | Months |

The first three rows are what most plans cover. The fourth is the cheapest and the most forgotten. Among the accounts Robillard collected, one whole theme is people trying to guess the intention of whoever wrote the code [@robillard2021, p. 1297-1298]. The fifth does not fit in a document. The warning is not new: the distinction between what can be written down and what is learned only by doing organises much of the study of knowledge management, and Robillard uses it as his base [@robillard2021, p. 1293].

Start with the top rows. In one day they resolve part of a dependence that looked enormous.

## A record is worth something when an outsider can follow it
The first pass turned down the manual as the only plan. That does not mean it is useless. In the study by Avelino and colleagues, the teams themselves named documentation as the practice that would most help them face the departure of a main author [@avelino2016, p. 8]. In Robillard's, it appears almost always through its defects: it does not exist, nobody can find it, it is old, it is in the wrong format, it is too general [@robillard2021, p. 1298].

The two fit together. People believe in good documentation and live with the bad kind. Three tests tell one from the other:

1. **The outsider test.** Give the text to someone who has never fixed that part and stay silent. Where they stop, a line is missing.
2. **The question test.** Take the last three faults. Would the text have answered any of them?
3. **The date test.** Did whoever changed the system last week change the text?

Medicine has strong evidence that the **format** of a handover matters. In nine hospitals, paediatric residents began to use a fixed script at the change of shift, with training, observation and support to keep up the habit. Across 10,740 admissions, medical errors fell by 23%, and preventable harm by 30%. The conversation did not get longer: 2.4 minutes per patient before, 2.5 after [@starmer2014]. The study compares before and after, with no random allocation, and three of the nine hospitals had no significant fall.

The script alone is not what was tested. What was tested was the script with training and follow-up. A document template sent in a message is not the same intervention.

## Review spreads knowledge without booking a meeting
There is a way to create second people inside normal work: choosing who reviews each change. The custom is to send the review to the greatest specialist. That is the choice that finds most defects today, and the one that concentrates knowledge further.

Hajari and colleagues simulated another rule in five projects. When the files are already known by more than one person, the review goes to a specialist with a light load. When only one person knows them, the review goes to **someone else**, so that they learn. The simulated result: 28% fewer files at risk, a load 12% less concentrated and 3% more knowledge in the review [@hajari2023, p. 1].

It is a simulation on the past of open projects: it supposes that reviewers learn, which depends on how they review. The rule is cheap to try in the clinic. **If the module has a single name, the reviewer is the second person, not the first.**

Peter Rigby and colleagues studied the same question in a web browser and in a project at the company Avaya. They managed to recommend the right successor 34% to 48% of the time, and having successors cut the expected loss by up to 15% [@rigby2016]. The number is modest. It is a brake on anyone promising to eliminate the risk with a tool.

## Copying the key without leaving the door open
There is a conflict that pairing plans tend to hide. Security wants **fewer** people with access. Continuity wants **more** people who are able. A shared password on a piece of paper serves continuity and ruins security: nobody knows who came in, and whoever leaves takes the password in their memory.

Four agreements, proposed by this lesson, serve both.

- **Access under one's own name.** Tadeu signs in as Tadeu. The log shows who did what, and the access ends when he changes role.
- **Permission the size of the task.** Fixing a stuck result does not require the power to delete the client register.
- **A sealed emergency route.** A stored credential, whose location two people know, with an automatic alert when it is used and a change straight afterwards.
- **A test of access together with the test of knowledge.** The fault without help starts at the sign-in screen.

The second key also protects against the opposite of forgetting. Work that only one person sees is work that nobody checks. Most mistakes are honest, and a second reading catches them early.

## Writing rules protects, and where it does not
Zeynep Ton and Robert Huckman followed 48 months of staff turnover in the stores of a large chain in the United States. On average, more departures came with worse margins and service. But the effect depended on how the store was managed. In stores that followed standardised procedures with discipline, a rise in departures had no negative effect. In the others, the effect was strong [@ton2008].

The authors' conclusion is careful: it holds for work that repeats known tasks. It is a study of association, which we read in the abstract. It helps to divide the clinic in two. Resending a stuck result happens every week, and a good page solves it. Finding out why results get stuck is investigative work, and no page contains it. Standardise the first to free people for the second.

There is a price that the spreadsheet does not show. The same procedure that protects the store from someone's departure makes that person more replaceable. Whoever writes the page knows it. The part on what goes wrong returns to the subject.

## Holidays are a right, and that changes the clinic's plan
The case began with a request for twenty days. In Brazil, the law treats holidays as real rest, with pay, and allows them to be split into up to three periods, one of them of at least fourteen days in a row, if the person agrees. Holidays granted after the deadline are paid at double rate [@clt, art. 129, 134, 137].

And if the person is called in the middle? Two cases show that it depends on the evidence.

- In 2018, a regional labour court ordered a company to pay a former employee double for his holidays. There were a holiday notice and a receipt, and the attendance records showed that he had worked [@trt6].
- In 2023, Brazil's Superior Labour Court upheld the refusal of a claim by an analyst who had answered her stand-in's questions by message during her holiday. The regional court had understood that the help was spontaneous, with no obligation, and the higher court does not re-examine evidence [@tst2023, p. 2].

The second case is almost Noemi's. The first judge had decided in the analyst's favour. Read her situation without thinking about who won: someone on holiday answering questions, a stand-in who had not been prepared, and years of litigation. The second key would have cost less than all of that.

So the "paid standby" plan from the first pass is not an arrangement the clinic can make on its own. Before agreeing to any work during a holiday, talk to whoever handles employment matters in the legal team. This lesson is not legal advice. The subject continues in [aula:trabalhobr].

# quebre
## A country forgot how to make a part it had already made
In 2000, the United States government planned to refurbish old submarine warheads. One of the parts used a material with a public name and a secret composition, Fogbank. It had been manufactured in the 1980s. In 2009, the audit office of the US Congress described what happened when it had to be made again [@gao2009].

The knowledge had been lost along two paths at once. Few records of the process had been kept. And almost everyone who understood the production had retired or left. The plant had also been dismantled, except for a pilot facility.

The agency in charge knew. The risk was among the highest in the programme, with a plan in three parts: build the new plant early, practise in the pilot facility meanwhile and research a substitute material. All three failed. The plant opened about a year late. The pilot facility lost its money to other programmes, got some back in 2004 and practised less than planned. The substitute was taken seriously only in 2007. The result was 69 million dollars spent on the problem and a delay of at least a year [@gao2009].

Three lessons fit in a clinic.

- **"We have done it before" does not mean "we know how to do it".** An internal review of an earlier programme had already warned that this sentence is often wrong, according to the audit. The agency had set the substitute aside in 2000, in part, because it trusted that sentence.
- **The plan existed on paper.** What was missing was protection for the time to practise. It is what happens to the pairing afternoon that disappears in the first busy week.
- **The person managing the programme was not in charge of the building work.** They raised the alarm, and nothing changed. A knowledge risk whose owner has no power still has no owner.

::: limite What this case allows us to say
It is a secret material, with documents the public cannot see, described by an auditor. Part of the delay came from the building work and safety rules, and not from forgetting. And there is a question the report does not discuss: does the world lose or gain when people forget how to make nuclear weapons? We use the case for the mechanics of the loss, which are the same in a laboratory that issues test results.
:::

## When the loss is studied in thousands of firms
How much does it cost to be left without someone? The question is hard, because people leave firms that are already doing badly, and then you cannot tell what caused what. Simon Jäger and Jörg Heining used the event nobody chooses. With German records, they compared about 34,000 small firms in which someone died suddenly with similar firms in which that did not happen [@jager2022, p. 1].

It is a study about bereaved families, and the scientific text does not hide it. What it shows helps those who remain.

The firms could not replace the person with a plain new hire. They began to pay those who stayed a little more, about 0.6% in the following year, and to hold on to them longer. The effect was positive for colleagues in the **same** occupation. When the person who died had a specialised or managerial role, colleagues in **other** occupations even lost pay [@jager2022, p. 2]. In the authors' model, the cost of replacing someone is around two years' salary, and higher where few people in the region share the profession [@jager2022, p. 2-3].

Two readings. The first is the one Tadeu needs to hear: in a specialised team, everyone's work depends on the presence of the others, and not only on the most visible person. The second is for the managers: the weekly pairing afternoon looks expensive until it is set beside two years' salary. The cost is estimated by a model, for small firms in one country. Use it as an order of magnitude.

## Two studies of one subject, and numbers that seem to quarrel
What happens to a project when all its main people leave? Guilherme Avelino and colleagues looked at 1,932 popular projects on GitHub. In 16% it had happened, and 41% of those recovered. In most of the recoveries, 86%, a single new person took over [@avelino2019, p. 1, 5-6]. The study is part of his thesis at the Federal University of Minas Gerais, in Brazil [@avelino2018].

Olivier Nourry and colleagues made a similar count in more than 36,000 projects. They found 89% with at least one complete loss, and a recovery of only 27% [@nourry2024, p. 1].

```svg alt="Bars from two studies. Among 1,932 popular projects, 16 per cent lost their main people and 41 per cent of those recovered. Among more than 36,000 projects, 89 per cent lost them and 27 per cent recovered" legenda="Blue: lost all the main people at least once. Green: of those that lost them, how many recovered. The difference comes from who was in the sample. Avelino and colleagues (2019); Nourry and colleagues (2024)."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M20 206H384" stroke="#94a3b8" stroke-width="2"/><rect x="40" y="178.0" width="56" height="28.0" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="68" y="170.0" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">16%</text><rect x="112" y="134.25" width="56" height="71.75" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="140" y="126.25" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">41%</text><rect x="230" y="50.25" width="56" height="155.75" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="258" y="42.25" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">89%</text><rect x="302" y="158.75" width="56" height="47.25" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="330" y="150.75" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">27%</text><text x="104" y="230" font-size="15" fill="#e6edf3" text-anchor="middle">1,932 popular</text><text x="104" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">projects</text><text x="294" y="230" font-size="15" fill="#e6edf3" text-anchor="middle">over 36,000</text><text x="294" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">projects</text><rect x="20" y="14" width="14" height="14" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="42" y="26" font-size="15" fill="#6aaeff" text-anchor="start">lost</text><rect x="20" y="38" width="14" height="14" rx="3" fill="#34d399" stroke="none" stroke-width="2"/><text x="42" y="50" font-size="15" fill="#34d399" text-anchor="start">recovered</text></svg>
```

Sixteen or eighty-nine? Both may be right. The first chose **popular** projects, which have already proved that they interest someone. The second opened the door to a crowd of projects, and most of them depend on a single person. Projects that lost people early seemed less likely to survive [@nourry2024, p. 1].

The lesson applies to any number that lands on Sônia's desk. "Sixty-five per cent of projects depend on two people or fewer" is true for 133 popular open source projects, with the cut-off at half the files [@avelino2016, p. 1]. None of these studies is about clinics, or about paid teams with hours and contracts.

The other useful figure is the one for recovery. Almost always, **one** person was enough. Among the motives of those who took over, the most cited was needing the project [@avelino2019, p. 7]. Someone who uses the module every day has a reason to learn it that no target can create.

## An enormous project that came to depend less on its creator
The earlier cases are about loss. The opposite path also exists, measured over eleven years. In his thesis, Avelino followed 56 releases of the Linux kernel, from 2005 to 2016. In the first, a single person, the one who created the project, was the main author of 45% of the files. In the last, of 10% [@avelino2018, p. 16, 18].

It would be tempting to put this down to growth: the project got bigger, and the slice smaller. The thesis checks and rejects that explanation on its own. The absolute number of that person's files also fell, by 40%. Others came to look after what had been theirs, and they came to spend more time checking and combining other people's work than writing [@avelino2018, p. 16]. The inequality remained large: the Gini index went from 0.88 to 0.78, on a scale where 1 means everything in the hands of one person [@avelino2018, p. 18].

Four things in this case are useful to the clinic.

- **It took time.** Eleven years, and the concentration is still high. Two months of pairing afternoons do not undo a decade.
- **The person who concentrated the work changed role, not importance.** They came to review. Noemi may prefer teaching and reviewing to answering calls, or she may hate the idea. Ask.
- **The files changed hands one by one.** There was no handover day.
- **The project did not stop in the middle.** The second person appeared while the first was still there, which is the best time to appear.

What does not carry over: that project has thousands of contributors, and companies pay many of them. The clinic has three people. And authorship of a file, as we saw, is only a trace of knowledge.

## The remedy that tires people out
If concentrating is risky, why not rotate everyone all the time? Because rotating also costs people something.

Ronnie Santos and colleagues, from the Federal University of Pernambuco and elsewhere, gathered answers from 126 professionals at 40 companies. The more intense the rotation between projects, the **lower** the satisfaction and the **higher** the burnout reported. The sense of doing a piece of work with a beginning, a middle and an end also shrank [@santos2019, p. 142-143]. Earlier studies by the same group had found gains, such as variety and learning, alongside the costs [@santos2019, p. 141].

It is a survey at a single moment, with correlation and no cause. Disorganised places may rotate more and tire people more. The prudent reading is not to treat rotation as a cure. Between "only Noemi" and "everyone on everything" there is a middle that the research does not condemn: **one second person per module, stable, who practises from time to time**.

The cost of teaching also falls on someone. If Noemi spends three afternoons a week teaching and remains responsible for everything, the relief plan has become one more task. Before the first pairing, the managers have to answer: what does she **stop** doing?

## When knowing it alone is the only protection a person has
One account in Robillard's study speaks of teams that guard what they know, because it is how they earn their living [@robillard2021, p. 1295, 1299]. It is tempting to call that selfishness. It is worth looking at what is at stake.

Emanuele Fossatti and Anelise Mozzato listened to 32 people at a university in Rio Grande do Sul, in the south of Brazil: people retiring or already retired, young staff and managers. They found pleasure in teaching and, among younger people, the perception that knowing the work will continue reassures those who leave. They also found resistance on both sides: people who were not open to what they heard and, according to one young person, veterans who did not pass things on for fear of no longer being needed [@fossatti2023, p. 9]. The study also points to prejudice against age and recalls that learning runs in both directions [@fossatti2023, p. 5, 9].

The fear is sometimes a correct reading. There are companies that ask for a handover and then dismiss the person. Someone who has seen that will not be persuaded by a speech about teamwork.

::: debate Is it fair to ask someone to teach what makes them indispensable?
**Yes.** The service looks after people who are not to blame. A stuck result harms an animal and whoever cares for it. Someone paid to maintain the service is also paid so that it does not depend on one body.

**Not like that.** Rare knowledge is what allows a person to negotiate pay, refuse abuse and be heard. Asking someone to hand it over, with nothing in return, increases the power of those who already have it.

**Where this lesson stands.** The request is fair when it comes with three things, said beforehand: what the person gains (time, relief, a new role, recognition in their appraisal and in their pay), what they may stop doing, and a guarantee, in writing, that the plan is not a preparation for dismissing them. If the managers cannot write the third, the person has the right to know why.
:::

Recognition cannot be left for later. Many appraisals reward whoever solved the problem, and not whoever taught someone else to solve it. If teaching does not count, concentration is what the company is paying to have.

## When the sheet of names becomes a weapon
Sônia's sheet has four lines and lives on the wall of the room. Imagine the same idea in a system that updates itself, with a photo, a percentage of changes and a colour for each person. Every step looks like an improvement. At the end, there is a league table of people.

The research leaves that path open: in Jabrayilzade's survey, 61% said they would like the tool to show the names of the main people [@jabrayilzade2022, p. 7]. For knowing whom to teach, the name is necessary. For other purposes, it does damage.

- **With "too many" lines in red,** the person looks like a problem to be eliminated.
- **With too few,** someone looks dispensable. People who test, answer calls and review hardly appear in the history.
- **When cuts come,** the sheet answers a question nobody promised to ask.
- **During someone's leave,** the empty column becomes a reproach.

Three limits, to be agreed before the first name is written: the sheet belongs to the team, which decides who sees it; it plays no part in appraisals or in decisions about dismissal; and reasons for absence are not written on it. These are people's names in a work record, and the rules in [aula:dadospessoastime] apply here. General care with measures of people is in [aula:metricaspessoas].

## When the key person works for another company
Sometimes the only name on the line is not even on the payroll. It is the contractor who installed the system, or the technician who "always answers". The risk is the same, with one difference: the clinic cannot reserve that person's afternoon.

In a federal technology contract examined by Soares Netto, the original list of risks had six items. With a script of prompts, the same team added others, among them the loss of command of the business knowledge and the loss of control over information when professionals are replaced [@soares2013, p. 118]. Both are about people, and nobody had mentioned them from memory.

The preparation goes into the contract, before it is signed: who on the inside follows each repair, in what format the record is delivered, how many hours of handover there are at the end and who checks. Paying someone to fix things and learning nothing from it is a choice, and its price arrives on the day of the change. The clauses are in [aula:clausulas], and the way out, in [aula:saida].

The same logic applies to newcomers. Hiring someone is the first idea of many managers, and the first pass turned it down for a reason worth repeating: the person who would teach the newcomer is Noemi herself. For some months, hiring **increases** the load on whoever already has too much. It works when it comes after a minimal written record and with tasks the new person can do alone from the first week.

## Two ways to fail while doing everything right
**Two names that are one.** Tadeu "helped" with the results for nine afternoons. At every doubt he asked Noemi, and she answered at once. His name went on the sheet. At the first fault without her, he discovers that what he learned was how to ask. The test of the fault without help exists for this.

**The second key nobody is allowed to use.** Lia knows how to fix the diary and has no permission in the system, or no authority to decide at ten at night. The knowledge was copied, and the power was not. Ask the second person to do it all alone once, including signing in and telling the clients.

## When not to use it
- **The module will be switched off.** Write down what is needed to run it until then.
- **The service can wait.** If the report can be a month late, a single name is a reasonable choice. Record that it was a choice.
- **The team has two people.** Two names on everything exhausts them both. Look outside: another team, a contractor, a ready-made service.
- **The problem is another one.** If everyone wants to leave, the second key will not last. Start with [aula:burnout].
- **The activity requires a professional licence.** Whoever signs a clinical report has to be entitled to sign it. Teaching the task does not transfer the legal responsibility.

# agora
## Exercises, from the sheet to the case

::: exercicio 1. Count in two ways
A library has five parts. Catalogue: Ivo. Loans: Ivo and Rosa. Website: Rosa and Davi. Fines: Davi. Rare books: Celeste. (i) How many parts have a single name? (ii) What is the smallest group whose departure leaves more than half with nobody? (iii) What does the number in (ii) hide?
:::

::: solucao
(i) Three: catalogue, fines and rare books. (ii) More than half of five is three parts. Nobody alone brings down more than one. Two people: Ivo and Rosa bring down the catalogue and loans, two parts; Rosa and Davi, the website and fines; Ivo and Davi, the catalogue and fines. With Celeste, add one: Ivo and Celeste, two. No pair reaches three. With three people, Ivo, Davi and Celeste bring down the catalogue, fines and rare books. The number is three.

(iii) "Three people can leave" sounds calm, and three parts depend on one person each. The index looks at the whole. The library needs the lines.
:::

::: exercicio 2. The next pairing
Use $w\,a^n(1-a)$ with $a = 0.2$. Module A: 6 faults a month and two people. Module B: 2 faults and one person. Module C: 1 fault and one person. (i) Which receives the first pairing? (ii) And the second? (iii) What would change if A handled emergencies?
:::

::: solucao
(i) A: $6 \times 0.04 \times 0.8 = 0.192$. B: $2 \times 0.2 \times 0.8 = 0.32$. C: $0.16$. The first goes to B. (ii) B now has two people, and its next gain falls to $2 \times 0.04 \times 0.8 = 0.064$. The largest is now A, with 0.192. (iii) The weight stops being a count of faults and starts to include the harm each one does. If one fault in A is worth ten of the others, its gain becomes 1.92, and A moves to the front. The formula does not decide the weight. The person who knows the consequence does.
:::

::: exercicio 3. The floor
A team of four shares one office. The chance that all of them are away together, because of a power cut or transport, is 3%. Each is away on 10% of days for their own reasons. Calculate the chance that a module known by two of them, and one known by all four, is left with nobody. What would you do after the second person?
:::

::: solucao
Two: $0.03 + 0.97 \times 0.01 = 0.0397$, close to 4%. Four: $0.03 + 0.97 \times 0.0001 \approx 0.0301$. Doubling the people removed less than one point. After the second person, the best spending breaks what they have in common: access from outside the office, a third person somewhere else, or a record that another team can follow.
:::

::: exercicio 4. The name's expiry date
With a half-life of four months and the target of keeping at least 70% of what was learned, how often does the second person need to practise? The module fails every three months. Does taking turns solve it?
:::

::: solucao
$t \le 4 \times \log_2(1/0.7) \approx 4 \times 0.515 = 2.06$ months. With one fault every three months, taking turns would give each person one practice every six. Not even one person alone, attending to them all, would stay within the target. A rehearsal every two months is needed, with a provoked fault in a test environment. Keep the warning: the half-life is a guess. If the person solves the rehearsal comfortably, lengthen the interval.
:::

::: exercicio 5. What kind of departure?
For each case, say whether it is sudden or anticipated, permanent or temporary, complete or partial, and what there is still time to do: (a) a holiday in six weeks; (b) a transfer to another department on Monday; (c) retirement in a year; (d) leave that began today.
:::

::: solucao
(a) Anticipated, temporary and, if there is respect, complete. There is time for pairing and rehearsal. (b) Sudden, permanent and partial on paper. Agree hours per week, with an end date, before the new department takes everything. (c) Anticipated, permanent, perhaps partial afterwards. There is time for it all, and that is why it tends to be put off: book the first afternoon now. (d) Sudden, temporary, complete. There is no handover to be done. Do not call. Use what exists, cut the service to the essential and write down what was missing for next time.
:::

::: exercicio 6. Rewrite the e-mail
"Everyone, we depend too much on Noemi and that is a risk. Noemi, document everything by Friday." Write another version, in no more than six sentences.
:::

::: solucao
One possible version: "The diary and the results have only one person, because we never arranged a second. That is our failing, as managers. I have talked to Noemi, and she would rather start with the results. From Tuesday, Tadeu does the fixing, with her beside him, three afternoons a week. The new report moves to September to make room for this. In August, Noemi travels without a phone."

What changed: the cause left the person; she was heard first; the time has somewhere to come from; there is a result that can be checked. "Document everything by Friday" asks the impossible of someone who already has too much.
:::

::: exercicio 7. Did the text pass the test?
A record says: "If the result gets stuck, restart the service and check." Point out three things an outsider would ask, and rewrite it in up to four lines.
:::

::: solucao
Which service, and where? Check what? And if it gets stuck again? One version: "Sign: the result stays on 'sending' for more than ten minutes. On the reception server, restart 'lab-send' (password in the safe, item 12). Check that the next result goes out within a minute. If it gets stuck again, do not restart a second time: ring the laboratory, extension 4, because the file may be duplicated." The names are invented. The last sentence is worth the most, because it keeps what only experience taught.
:::

## A qualifying case: the transplant and the spreadsheet
::: exercicio 8. The case
A fictional public hospital uses a system of its own to alert the teams when an organ becomes available for transplant. The alert has to go out within 15 minutes, at any hour. Three documents reached the director.

**The IT dashboard:** "How many people can leave: 3. Green." The count used the history of changes, with the cut-off at half the files.

**A letter from Aline,** who has maintained the system for 14 years. She will retire in seven months. She says that the alert module is hers alone; that she tried to teach two people, and both were moved elsewhere; that she has answered calls during her holidays since 2019; and that she "does not want to become anybody's problem".

**A consultancy proposal:** six weeks of recordings with Aline, a manual and an AI assistant trained on the code. The closing sentence: "the dependence will be eliminated".

Additional facts. The alert module failed twice in the last twelve months; both times, Aline solved it from home in under ten minutes. Two professionals are available, Bento and Joana, half-time each. The union asked whether the sheet of names will be used in the next appraisal. There is no money to hire before next year.

Write the reply to the director, in up to two pages: (1) what the green means; (2) the size of the risk; (3) what is good and bad in the proposal; (4) a seven-month plan, with proofs; (5) what to say to Aline and to the union; (6) what would make you change the plan.
:::

::: solucao A defensible answer, with comments
**(1) The green.** It says that three people would have to be lost for half the files to be left without an author. It says nothing about the alert module, which has one name. I replace the dashboard with a sheet that has one line per module, the time each can wait and the date of each person's last repair.

**(2) The risk.** The service can wait 15 minutes. The second person has to be ready, and not "available to learn". Two faults a year look like few, and here the weight is a life that waits. There is also a present risk: Aline has been answering calls on holiday since 2019. That stops now, with an agreed rota, and the legal department has to look at what has already happened.

**(3) The proposal.** Recordings keep stories, and that is valuable before a departure. The flaw is the format: watching gives confidence and little skill [@kardas2018]. The AI assistant may help to find a passage; nobody has shown that it repairs anything at three in the morning. "Eliminated" is a promise that no study supports. I accept two weeks of recorded conversations, led by the people who are going to learn, and turn down the rest.

**(4) The plan.** *Month 1:* Aline, Bento and Joana draw the module; access is checked; she stops answering alone. *Months 2 and 3:* one provoked fault a week in a test environment, with Bento's or Joana's hands. Two real faults a year teach nobody. *Month 4:* Aline takes two weeks, without a phone, with the hospital's supplier on alert; it is the first proof. *Month 5:* repair of what failed in the proof, and a manual route, on paper, for alerting the teams if the system goes down. *Months 6 and 7:* Bento and Joana answer; Aline only observes. *Afterwards:* a rehearsal every two months, with no end date. The price: no new feature in the system for seven months. I say so on the first page.

**(5) The conversations.** To Aline: thank you, by name and in public; her request for help was made twice and lost by us; what would she like to leave done? If she wants to continue as a consultant, that is arranged with a contract and within public service rules, checked by someone who understands them. To the union: the sheet belongs to the team, it plays no part in appraisals, and that will be written and signed before the first name goes on.

**(6) What would change the plan.** If, at the end of month 3, neither of the two can solve a fault alone, the manual route becomes priority one and I seek help from another hospital. If Bento or Joana is moved elsewhere, I return to the director on the same day, because that has already happened twice.

**Marking criteria.** Excellent: sees that the index hides the module; realises that rare faults demand rehearsal; makes the manual route a safety net for the case in which everyone is away; treats Aline as part of the decision; protects people from misuse of the sheet; names the price. Good: sets up pairs with a proof and stops the calls during holidays. Insufficient: accepts the dashboard; accepts the manual as the solution; or asks Aline to postpone her retirement. An answer that recommends replacing the system with a ready-made one is also defensible, if it explains how the hospital gets through the seven months.
:::

## A sheet to start with tomorrow
| Part | Can wait | Who fixes it without help | Last repair | Next step |
|---|---|---|---|---|
| Results | 2 hours | Noemi | 12 May | Tadeu fixes the next one, Noemi beside him |
| Diary | 1 day | Noemi | 3 April | Lia fixes the next one |
| Billing | 3 days | Noemi and Tadeu | 20 May; 8 January | Tadeu practises in June |
| Stock | 1 week | Tadeu and Lia | 2 March; 15 May | Nothing for now |

Five columns, one sheet. Look at Tadeu on billing: the name is there, and his last repair was in January. The case is fictional.

## A research project that fits in one semester
**Question.** Between people who receive a recorded explanation and people who do the fixing with help, who can solve the fault alone two weeks later?

**Method.** Forty students, allocated at random to two groups, with the same small system and the same hour of study. One group watches a recording of someone fixing three faults and may replay it. The other fixes the three, with someone beside them. Before leaving, each person states the chance they give themselves of solving one alone. Two weeks later, everyone receives a new fault of the same kind.

**Measure.** Solved or not, in how long, and the distance between the stated confidence and the result.

**Threats.** The practice group receives a person's attention, and the recording group does not: part of the effect may be company. Two weeks are short for knowledge that has to last months. Students are not under the pressure of a stopped service. With 20 per group, only a large difference will show.

**What would be a surprise.** If the recording ties on results and costs half the time, this lesson's main advice loses force for short tasks, and it would be worth testing on long ones before insisting.

# lembrar
## What is firm, what is reasonable and what has yet to be measured
- **Firm, within the model:** the second name is worth much more than the third; shared absences create a floor; a single number per project can hide the critical part.
- **Measured, in specific contexts:** many open projects depend on one or two people; replacing someone specialised is expensive in small German firms; a shift handover with a script, training and follow-up came with fewer errors in hospitals.
- **Reasonable, by analogy:** an unused skill is lost in months; watching gives more confidence than ability.
- **This lesson's inference:** recording the date of the last repair beside the name; rehearsing rare faults; treating holidays as the best proof.
- **Not found in this search:** an experiment, in paid teams, that compares second person plans and measures whether the service stopped less often.

## The underlying debate: do irreplaceable people exist?
**They do, and pretending otherwise is expensive.** The German study shows that firms do not swap a specialised person the way they swap a part. Those who treat people as interchangeable pay later, in money and in trust.

**Nobody should be, at work.** A service that stops because someone fell ill was badly designed. And being irreplaceable is heavy: you do not take holidays, you do not change role, you do not grow old in peace.

**The two statements fit together.** The person is irreplaceable. The **task** should not be. When Noemi travels, the clinic carries on, and she is missed in the right way: in the chat over coffee, in the idea only she would have had, and not in the frozen screen.

## Three open questions
::: aberto How much knowledge remains when the machine writes the code?
Cury and Avelino showed that authorship counts change under several suppositions, and they warn that these measures may become less reliable [@cury2025, p. 1]. What is missing is measuring the loss in people, and not supposing it. **Question:** can someone who accepted generated code repair it without help a month later? **Method:** pairs of tasks, one written and one generated, by the same person, with a planted fault. **Threat:** those who generate more also deliver more, and the time saved may or may not be spent on understanding.
:::

::: aberto Which of the counts gets the main people right?
Mívian Ferreira, in a master's dissertation at the Federal University of Minas Gerais, compared three algorithms with the answers of teams from 35 open projects. The best of them pointed to the right people in 68% of the systems, and she suggested taking into account how important each part is [@ferreira2017, p. 61-62]. One caveat: the winning algorithm was born in the same research group. Ten years of proposals have not produced a measure accepted by all, and Piccolo and colleagues still had to separate the two senses of the idea [@piccolo2026, p. 1]. **Question:** does any of these measures predict delays better than asking the team? **Data:** booked holidays, which are absences with a known date, in companies willing to take part. **Threat:** teams that prepare for holidays hide the effect, and that would already be good news.
:::

::: aberto What is a fair exchange for the person who teaches?
Fossatti and Mozzato found pleasure in teaching and fear at the same university [@fossatti2023]. **Question:** what changes the willingness to teach: reserved time, recognition, the security of staying on? **Method:** follow teams that change one of those three things at a time. **Ethical threat:** nobody who takes part may end up worse off for having said what they fear.
:::

## What would make this lesson change its advice
- A study of paid teams showing that tested documentation, on its own, holds up the service as well as pairing does.
- Evidence that keeping second people costs more, in tiredness or quality, than the stoppages it avoids.
- A reliable measure of "can fix it without help" that does away with the real proof.

## For Monday
1. Choose the part that can wait the least. Ask the team who fixes it today, without help, and when they last did.
2. If there is a single name, talk to that person **before** any plan. Start with "what weighs on you here?".
3. At the next fault, swap hands: the one who does not know does the fixing, and the one who knows watches.
4. Send the next review of that part to the second person.
5. Book a short, real absence. Three days, without a phone.
6. When it works, thank both of them out loud: the one who learned and the one who taught.
