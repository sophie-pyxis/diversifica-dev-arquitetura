# ideia
## A dashboard spends the one thing the board cannot buy
The first pass said that a dashboard shows a few numbers, each with a limit, an owner and an action. It remains to say why "a few" is a necessity rather than a matter of design taste.

Herbert Simon gave the reason in 1971. A world rich in information is poor in something else: whatever information consumes. And it consumes the attention of the people who receive it [@simon1971, p. 40-41]. He drew a consequence that still surprises. Most of the cost of a piece of information is paid by the reader, and that cost is measured in the reader's time [@simon1971, p. 41].

Simon also offered a test for any system that claims to help senior people. The system relieves the organisation only if it absorbs more information than it gives out, that is, if it listens and thinks more than it speaks. The design question stops being "what information does it supply?" and becomes "how much information does it allow us to hold back?" [@simon1971, p. 42-43]. A dashboard with forty charts fails that test, even when all forty are correct.

The problem is still measured in pages. The British institute for governance professionals and the company Board Intelligence report that the pack for a board meeting averaged 220 pages in 2025. Reading time stayed near four hours per meeting, according to accounts that the text itself calls anecdotal [@cgi2026, p. 4-5]. Divide one by the other and you get 65 seconds a page. It is no surprise that 63% of the people asked said they were not confident the pack had been read in full [@cgi2026, p. 4].

::: limite Whoever did this sum also sells the solution
Board Intelligence sells software for putting board packs together. The report adds up answers from 1,857 people since 2018 and does not describe how they were chosen. Use the figures as a sign of a real discomfort, and not as a measure of boards in general.
:::

## The word "dashboard" covers objects that hardly resemble each other
Alper Sarikaya and colleagues gathered 83 real dashboards, plus the literature of several fields, to find out what people mean by the word. They found a word in dispute. For Stephen Few, it is a display read at a glance, for watching conditions that call for a timely response. For Steve Wexler and colleagues, it is any visual display of data that helps people monitor or understand [@sarikaya2019, p. 2].

The authors do not take sides. They separate two genres: the **visual** one, a page tiled with charts and large numbers, and the **functional** one, a way of following data that change [@sarikaya2019, p. 2]. The distinction settles many arguments. A printed sheet can be an excellent dashboard in the second sense. A screen full of coloured tiles may be one only in the first.

::: definicao Executive dashboard, in this lesson
An agreement about the attention of a group that decides. It says which numbers the group commits to look at, how often, from what value it will act, who speaks for each one and what will be done. The screen is the visible part of the agreement. Without the agreement, what remains is decoration.
:::

The definition belongs to this lesson. It changes the order of the work: first the agreement is negotiated, then it is drawn.

| Object | Question it answers | Who uses it | When it goes wrong |
|---|---|---|---|
| Executive dashboard | What needs a decision from us today? | People who decide on money, priority and people | It becomes a report read aloud |
| Operations dashboard | What is out of the ordinary now? | People on shift | It becomes wall decoration |
| Alert | Does someone need to get up? | One person on call | It rings so often that nobody hears it |
| Report | What happened, in detail? | People who need to check | It is sent to people who needed to decide |
| Free exploration | What do I not yet know how to ask? | People who analyse | It is mistaken for an official number |

Designing the screen, with versions and retirement, is in [aula:painel]. Choosing each indicator is in [aula:bomkpi], and the links between them are in [aula:arvore]. Here the subject is use: what happens when people with power look at a sheet together.

## Three births, and the same stumble
The idea was invented more than once.

**In France**, the *tableau de bord* had been in use for at least 50 years by 2001, when Véronique Malleret, Annick Ancelin-Bourguignon and Hanne Nørreklit asked why the American balanced scorecard had been received there without enthusiasm. Their hypothesis is that each method carries the culture and ideology of the place where it was born, and that this tends to be forgotten when a method travels [@malleret2001]. We read only the abstract of that work, so we stop here. The warning is enough for anyone who is handed a ready-made dashboard from another head office.

**In the United States**, John Rockart and Michael Treacy named executive information systems in the early 1980s. The promise was to bring the critical indicators to the desks of those in charge, with no intermediary [@mcclemens2000, p. 1-2]. Neil McClemens studied such systems in British companies for a doctoral thesis at the University of Sheffield. He found three failures, and all three had the same cause: the data people wanted were not there, or arrived late [@mcclemens2000, p. 208].

**In banking**, the turn came through regulation. After the 2008 crisis, the Basel Committee published principles for aggregating risk data and taking them to senior management. They treat a report as a piece of governance, with demands on accuracy, clarity and frequency [@bcbs2013]. In 2023, the Committee itself assessed 31 large banks and found only two that met every principle [@bcbs2023].

The stumble common to all three is to treat the dashboard as a screen problem. What failed, each time, stood behind the screen: who sends the data, when, and what happens if they are bad.

## Two uses of the same number: checking and talking
Robert Simons, of Harvard, separated two uses of a measurement system. In **diagnostic** use, senior managers set the target, let operations run and look only at what strayed. In **interactive** use, they return to the number often and use it to discuss what they do not yet know. The Clear Ridge cooperative does the first when it skips deliveries at 96%. It would do the second if it spent half an hour asking why milk consumption has changed in the new neighbourhood.

The two compete for the same meeting. Diagnostic use saves attention. Interactive use spends it on purpose, on a chosen subject. A common executive dashboard covers only the first, and a board that has nothing else becomes good at correcting deviations and blind to whatever has no defined limit.

The Brazilian evidence is useful precisely because it is not very encouraging. Ana Paula Capuano da Cruz and colleagues surveyed 98 companies from the list of the country's largest. Interactive use was associated with diagnostic use. Neither was associated with better performance, financial or otherwise. What was associated was the system of beliefs, meaning the values that senior managers communicate [@cruz2020, p. 111-112].

::: limite What this study allows us to say
It is a questionnaire, answered mostly by people in accounting and control, about what they perceive. The authors warn that the sample fell below 15% of the intended population and does not support generalisation [@cruz2020, p. 112]. It does not prove that measuring is useless. It shows that the link between "we use indicators" and "we do better" does not appear on its own.
:::

## How many numbers fit: the sum that replaces the magic number
The first pass said there is no proven quantity. There still is none. But you can work out a ceiling for **your** meeting, from what it is able to decide.

Count how many decisions fit. If each one takes about seven minutes, twenty minutes hold three when someone has prepared well, and two when nobody has. Then look at the history: in what fraction of weeks does a typical number on your sheet leave its limit? Call that fraction $q$. With $k$ numbers, the expected count of exceptions is $kq$. What spoils the meeting are the weeks in which more exceptions turn up than decisions are possible.

Suppose three decisions per meeting and numbers independent of each other. What is the largest $k$ for which overflow happens in at most one week in ten?

| Fraction of weeks outside the limit | Largest quantity of numbers |
|---|---|
| 1 in 10 | 18 |
| 2 in 10 | 9 |
| 3 in 10 | 6 |

The table is this lesson's own sum, using the binomial distribution, and not a research finding. It says something that the question "how many numbers?" hides: the answer depends on how calm the numbers are. A stable operation can bear a larger sheet. An operation in crisis needs a smaller one, and that tends to be where someone asks for more charts.

Numbers that rise and fall together make things worse, because the reds arrive on the same day. In that case, check whether you have three problems or one problem with three names. The tree in [aula:arvore] helps to separate them.

The excess has an address in Brazil too. In 2024, Mário Roberto Ferreira used the freedom of information law to ask the 69 federal universities which of them had an indicator dashboard: 35 had one, 5 had one in part and 29 had none. At the university where he worked, the management documents of a single year held 247 different indicators [@ferreira2025, p. 41-42]. The difficulty there was not a shortage of numbers. It was deciding which of them the university's leaders commit to look at.

## A dashboard also decides who is heard
Rob Kitchin, Tracey Lauriault and Gavin McArdle helped to build a dashboard of the city of Dublin and wrote a criticism of their own field. For them, a dashboard does not reflect the city like a mirror. It frames it. It chooses what appears, hides what was not measured and defines which questions fit [@kitchin2015, p. 20].

The criticism holds for a cooperative. The case in the first pass has a row called "days to pay farmers". Someone put it there. If the sheet had only milk rejected, deliveries and visits, the 42 families would wait all the same, and the meeting would end with a feeling that everything was in order.

So this lesson adds a question to the three in the first pass. Besides limit, owner and action, ask: **who is affected by this number, and who would speak for them if the number did not exist?**

# imagine
## The cockpit teaches about silence and misleads about control
**Where it is right.** An unlit light informs too. It says that someone thought about that value, defined a range and is watching. An executive dashboard has to earn that trust: green saves time only if everyone believes it.

**Where it misleads.** In an aircraft, the lever moves the aircraft. Kitchin and colleagues use this very comparison in order to reject it: the city is not a machine, like an aeroplane, to be tuned with levers guided by indicators [@kitchin2015, p. 15]. Nor is an organisation. Between the red number and the improvement there are people, contracts, rain and a budget. Whoever reads the dashboard as a cockpit expects Monday's decision to change Tuesday's number, and changes the plan too soon.

**What it hides.** The crew practised the checklist together before take-off. The light works only because of that training, which nobody sees in a photograph of the cockpit. And something else is missing from the photograph: the passengers. They have no dial, and they are the reason for the flight.

# preveja
## People in charge often get their own number wrong
The most common prediction is that experienced people know their numbers and only need the detail. A study in Chile tested this. Paloma Carrillo, Daniel Chen, Manuel Ramos-Maqueda and Bernardo Silveira asked the managers of family courts to recall their own court's case clearance rate. The figure was two months old. Among them, 31% were out by more than 25% [@carrillo2026, p. 3].

The figure had been available all along, on a platform run by the judiciary. In a little over a year, the typical person had logged in six times, and more than 35% had never logged in. And 70% agreed that tracking indicators was among the most important tasks of the job [@carrillo2026, p. 2-3].

Three facts sit together there: the person finds it important, the data exist, and the person does not know the value. The error had no direction. It was neither optimism nor pessimism, it was imprecision [@carrillo2026, p. 22]. Keep this for the day someone says that one more report is what is missing.

## More alarms, less response
Another prediction that fails: "when in doubt, warn". James Bliss measured the opposite in his doctoral thesis at the University of Central Florida. He gave 138 students a main task and alarms that were true 25%, 50% or 75% of the time. About 90% of people did not respond to all of them. They matched how often they responded to how often the alarm told the truth [@bliss1993].

So a person who ignores half of the reds may be acting reasonably. They have learned that half of them were nothing.

A sum shows how cheaply this habit is created. Suppose each number turns red by chance in 5% of weeks, with nothing having changed, and that the numbers do not depend on each other. The chance of at least one false red on the sheet is $1 - 0.95^k$.

| Numbers on the sheet | Weeks with at least one false red |
|---|---|
| 4 | 19% |
| 12 | 46% |
| 30 | 79% |

With thirty numbers, a Monday without a false alarm becomes the exception. In real life numbers move together, and the exact figure changes. The direction does not.

## A looser limit does not always help
If false alarms wear people out, loosening the limit looks like the way out. Jared LeClerc and Susan Joslyn tested the idea with decisions about salting roads before a cold night. Many false alarms made people follow the advice less, with a medium effect (d of 0.50). Loosening the limit a little improved nothing. Loosening it a lot made things worse, because frosts came with no warning [@leclerc2015, p. 6].

What helped was stating the uncertainty. People who were also given the probability of freezing followed the advice more and decided better [@leclerc2015, p. 6, 9]. These are students facing a game, and not a board. Even so, the result suggests one more line on the dashboard, and a cheap one: "3.4%, a little above the limit; it has moved between 2.2% and 3.6% since January".

## The meeting talks about what everyone has already seen
People predict that bringing together those with different information will reveal what each one knows. A type of experiment shows that this happens only by half. Each participant receives part of the facts: some are the same for everyone, others are held by one person only. The best decision appears only if the exclusive facts are spoken.

Ivan Moser and colleagues repeated the design with 174 people in Switzerland, in groups meeting in person, by video and in virtual reality. A fact known to everyone entered the conversation with a probability of 81%. A fact known to one person only, with 59%. The way of meeting did not change that [@moser2020].

A dashboard is, by definition, information that everyone has. This lesson's reading is that it can make the imbalance worse: the sheet pulls the conversation towards what is on it, and Jurema goes home without having said that all the tanks came from the same manufacturer. The remedy costs a minute. Before discussing a red, whoever chairs asks: **"what do you know about this that is not on the sheet?"** And asks first the person closest to the problem.

## Green reassures more than it should
People who trained the boards of English hospitals describe the habit: attention goes to red, and whatever is green or amber is ignored. A steady decline goes unnoticed as long as it does not cross the line. So does a steady improvement, as long as it stays on the wrong side [@riley2021, p. 252].

Their example is the best argument. Two services were red, with the same downward arrow. Drawn over time, one was improving and the other was getting worse [@riley2021, p. 253]. The colour answers "which side of the line are we on". People in charge also need to know "which way are we heading".

# rodar
## Twenty minutes are a budget, and "red first" can spend it badly
The Clear Ridge meeting ended in eighteen minutes because only two items called for a decision. Put a third one on the table and the rule "whatever crossed its limit comes first" begins to show its own limits.

Suppose the board estimates, for each item, how many minutes it takes and how much is lost if the decision waits until the following week. All the values are invented.

| Item | Colour | Minutes | Loss if it waits | Loss avoided per minute |
|---|---|---|---|---|
| Pay the 42 families | red | 8 | 24 thousand | 3.0 thousand |
| Warm tanks | red | 7 | 14 thousand | 2.0 thousand |
| Lorries with no reserve | green | 6 | 15 thousand | 2.5 thousand |
| Website visits | no limit | 5 | 0 | 0 |

The first three add up to 21 minutes. The meeting has 20. A choice is needed, and every combination that fits can be checked.

| Combination | Minutes | Loss avoided |
|---|---|---|
| Payment and lorries | 14 | 39 thousand |
| Payment and tanks | 15 | 38 thousand |
| Tanks and lorries | 13 | 29 thousand |
| Payment and website | 13 | 24 thousand |

The best combination leaves one red out and deals with one green. The difference is small, and with losses estimated by eye it proves nothing about the tanks. What it proves is that colour and priority are different things. Colour says that a value crossed a line. Priority depends on what is lost by waiting and on the time the decision takes.

There is a second finding in the table, and it is worth more. If Jurema sends a paragraph the day before and her item falls from 7 to 6 minutes, all three fit in 20. The loss avoided rises from 39 to 53 thousand. One minute of preparation gained more than any argument about the order.

```svg alt="Two strips of twenty minutes. The first holds payment, 8 minutes, and lorries, 6, with 6 left over. In the second, with the tanks at 6 minutes, all three fit" legenda="Each strip is the whole meeting. The tanks need 7 minutes and 6 are left. One paragraph the day before makes the third item fit."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">with no preparation</text><rect x="20" y="34" width="140" height="50" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="90.0" y="56" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">payment</text><text x="90.0" y="76" font-size="15" fill="#fb8b8b" text-anchor="middle">8 min</text><rect x="164" y="34" width="104" height="50" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="216.0" y="56" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">lorries</text><text x="216.0" y="76" font-size="15" fill="#34d399" text-anchor="middle">6 min</text><rect x="272" y="34" width="104" height="50" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 4"/><text x="324.0" y="56" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">spare</text><text x="324.0" y="76" font-size="15" fill="#a9b7c6" text-anchor="middle">6 min</text><text x="20" y="106" font-size="15" fill="#facc15" text-anchor="start">Tanks need 7: left out. Avoids 39 thousand.</text><text x="20" y="144" font-size="15" fill="#a9b7c6" text-anchor="start">with one paragraph the day before</text><rect x="20" y="154" width="140" height="50" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="90.0" y="176" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">payment</text><text x="90.0" y="196" font-size="15" fill="#fb8b8b" text-anchor="middle">8 min</text><rect x="164" y="154" width="104" height="50" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="216.0" y="176" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">lorries</text><text x="216.0" y="196" font-size="15" fill="#34d399" text-anchor="middle">6 min</text><rect x="272" y="154" width="104" height="50" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="324.0" y="176" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">tanks</text><text x="324.0" y="196" font-size="15" fill="#fb8b8b" text-anchor="middle">6 min</text><text x="20" y="226" font-size="15" fill="#facc15" text-anchor="start">All three fit in 20 minutes. Avoids 53 thousand.</text></svg>
```

::: exemplo How to use this without a spreadsheet
The day before, whoever looks after the dashboard writes three things beside each red: how much is lost per week of waiting, how many minutes the decision takes and what the owner needs. Then they look at the greens with one question: **is any of them one step from falling, with no reserve left?** That one goes on the sheet under the name "watch", even though it has not crossed the line.
:::

The loss from waiting is the cost of delay, which has its own lesson in [aula:atrasocusto]. When the comparison involves many items and scores, the precautions are in [aula:wsjfconta].

## A process that has not changed turns red one week in four
Now look at the limit. Imagine that milk rejected at Clear Ridge always stays around 2.8%, with a natural wobble of 0.3 points. Nothing changes at the cooperative for years. The limit is 3%. Run the simulation.

```python rodar
import random


def weeks(how_many, centre, wobble, seed):
    luck = random.Random(seed)
    return [luck.gauss(centre, wobble) for _ in range(how_many)]


def summary(milk, limit):
    pairs = list(zip(milk, milk[1:]))
    bad = [(a, b) for a, b in pairs if a > limit]
    better = sum(b < a for a, b in bad) / len(bad)
    green = sum(b <= limit for a, b in bad) / len(bad)
    return len(bad) / len(pairs), better, green


red, better, green = summary(weeks(20_000, 2.8, 0.3, 7), 3.0)
print(f"red weeks: {red:.0%}")
print(f"next week improves by itself: {better:.0%}")
print(f"next week is green again: {green:.0%}")
```

In a quarter of the weeks the sheet is red, and nobody has done anything wrong. The second line is the most dangerous. After a red week, the next one is better 88% of the time, with no action at all. The third says that it returns to green in 75%.

Think about what this does to a board. On one Monday the number is red and someone is told off. On the next Monday it is green. The telling-off seems to have worked. After a few months, the board is certain that pressure improves milk, and its proof is a wobble that would have happened anyway. The technical name is **regression to the mean**: after an extreme value, the next one tends to be less extreme.

The control chart exists to avoid this trap, and how to build one is in [aula:controle]. Noise, time of year and mixed groups are in [aula:lermetrica]. For the executive dashboard, keep the consequence: **a limit chosen without looking at how the number wobbles turns luck into merit and bad luck into blame.**

## Red moves people: an experiment with rural clinics
If the limit is so fragile, perhaps colour is good for nothing. An experiment in Pakistan shows that it is good for something, and shows by which path.

Michael Callen, Saad Gulzar, Ali Hasanain, Muhammad Yasir Khan and Arman Rezaee worked with the health department of the province of Punjab. Inspectors began to record their visits to clinics in an app. The data went to a dashboard seen by 35 district officials and by their superiors. The research team added one detail: a visit that found three or more absences, in a staff of about seven, was highlighted in red. Nobody outside the research team knew the rule [@callen2019, p. 1-2, 16].

That allows a strong comparison. A clinic with two absences and one with three are almost the same. Only the second turned red. In later surprise visits, a doctor was present in 23.6% of the clinics not highlighted and in 41.3% of those highlighted. The difference is 17.7 points, with a standard error of 8.2 [@callen2019, p. 3, 18].

The steps along the path matter more than the size of the effect:

1. **The data arrived.** The visit was now recorded on the spot, with a photograph and a location.
2. **Red pulled one clinic out of many.** The province had 2,496 clinics [@callen2019, p. 2].
3. **Someone with authority looked.** Officials said they opened the dashboard about once a week [@callen2019, p. 18].
4. **That person acted.** The most likely action, according to government partners, was a verbal reprimand [@callen2019, p. 17].
5. **The effect appeared 10 to 20 days later** [@callen2019, p. 18].

Take away any step and the effect vanishes. A dashboard without the third step is an archive. Without the fourth, it is a worry.

::: limite Four cautions about the result from Pakistan
The comparison uses 130 reports from 112 clinics, and the approximate interval for the effect runs from 2 to 34 points (this lesson's sum, with 1.96 standard errors). The time window was chosen by the team after testing many, although the effect appears in several of them. The rest of the clinic staff did not change their behaviour. And the starting point was very poor: few organisations have a quarter of the expected attendance. We read the 2019 version, which came before the one published in a journal.
:::

The same study carries a warning about who reads. The effect varied with personal characteristics of the official in charge of the district, and was smaller where there was less political competition [@callen2019, p. 3, 19]. The screen was the same. What changed was who sat in front of it and what they were able to do.

## What 292 studies say about giving numbers back to those who do the work
Pakistan is one case. Medicine has a collection of them. The Cochrane review of audit and feedback, updated in 2025, brought together 292 randomised studies in which health professionals received a measure of their own work compared with a standard. In 177 of them it was possible to compare with people who received nothing [@ivers2025].

The gain exists and is modest. The typical improvement, the median, was 2.7 percentage points in the desired practice. In the meta-analysis, the mean was 6.2 points, with an interval from 4.1 to 8.2. A quarter of the results showed no improvement or got worse [@ivers2025].

It is more useful to know when the effect grows. It was larger when there was a lot of room for improvement, when the measure was about the individual and not the team, when the comparison was with those who did best, and when the feedback came with an action plan. Three results go against common sense. The number of indicators made no detectable difference. Nor did writing the plan jointly. And repeating the feedback was linked to a **smaller** effect [@ivers2025].

::: limite How far this helps a board
In 81% of the studies, the people receiving the measure are doctors, looking at their own work. A board receives the measure of other people's work. The comparisons between types of feedback are associations across different studies, and not random allocations. We read only the abstract and the Cochrane page. And there is a tension with other lessons at this level: individual measurement does better in these studies and, in other work, becomes surveillance. See [aula:prodindividual] before you put people's names on a sheet.
:::

What can be taken away: a number alone moves little. A number with room to improve, a better example and a written step moves a little more. Anyone who promises to transform a company with dashboards is selling an effect that this collection, the largest we found, does not show.

## Simplifying the sheet helped where a reminder to open it was not enough
The second experiment is the one in Chile. The 49 family courts were randomly allocated to receive, or not, a simplified version of the dashboard, with a few statistics made prominent, and monthly emails reminding them to use the platform. A third version also brought up a window with the best number and the two worst compared with a similar court [@carrillo2026, p. 6-7].

The simplified dashboard improved the case clearance rate by 0.36 standard deviations, and the timely scheduling of hearings by 0.25 [@carrillo2026, p. 18]. The comparison with a similar court had a smaller and uncertain effect on clearance. And there was a cost: in all three groups the share of hearings held on the first date set went down [@carrillo2026, p. 18].

The path is surprising too. The simplified dashboard did not make people log in more often. The gain came from understanding better what they already saw [@carrillo2026, p. 22]. Counting visits to the dashboard would therefore have said that the redesign had failed.

::: debate A figure in the abstract that the table does not confirm
The abstract of the paper speaks of a gain of "about one" standard deviation in the clearance rate. The main table gives 0.36. We read the body of the text and did not find the sum that leads from one to the other. We use the table. There is a lesson here for dashboard makers: the sentence at the top and the number at the bottom need to be checked together, even in a good study. This is a working version, from February 2026, with 49 courts and five months of follow-up.
:::

## A whole case: the green that came from silence
Vento Norte rents out bicycles at 120 stations. It is fictional, with invented numbers. The contract with the city asks for bikes to be available at least 92% of the time. The dashboard shows 96%, green, for the fourteenth month. On Friday, Amarília, the director, takes this sheet to the board.

### Thursday, 5 pm
Dorival, the principal architect, checks a sum and notices that it uses 111 stations. He asks Ivanilda, the operations manager, where the other nine are. She already knows: "they have sent no signal since Monday's storm. They are all in the same district".

```svg alt="One hundred and twenty circles, one per station; nine neighbouring ones are empty and dashed" legenda="Each circle is a station. Notice that the silent ones are neighbours: the gap did not fall at random."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="12" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">120 stations: 111 report, 9 are silent</text><circle cx="22.0" cy="50" r="6.5" fill="#34d399"/><circle cx="40.8" cy="50" r="6.5" fill="#34d399"/><circle cx="59.6" cy="50" r="6.5" fill="#34d399"/><circle cx="78.4" cy="50" r="6.5" fill="#34d399"/><circle cx="97.2" cy="50" r="6.5" fill="#34d399"/><circle cx="116.0" cy="50" r="6.5" fill="#34d399"/><circle cx="134.8" cy="50" r="6.5" fill="#34d399"/><circle cx="153.6" cy="50" r="6.5" fill="#34d399"/><circle cx="172.4" cy="50" r="6.5" fill="#34d399"/><circle cx="191.2" cy="50" r="6.5" fill="#34d399"/><circle cx="210.0" cy="50" r="6.5" fill="#34d399"/><circle cx="228.8" cy="50" r="6.5" fill="#34d399"/><circle cx="247.6" cy="50" r="6.5" fill="#34d399"/><circle cx="266.4" cy="50" r="6.5" fill="#34d399"/><circle cx="285.2" cy="50" r="6.5" fill="#34d399"/><circle cx="304.0" cy="50" r="6.5" fill="#34d399"/><circle cx="322.8" cy="50" r="6.5" fill="#34d399"/><circle cx="341.6" cy="50" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="360.4" cy="50" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="379.2" cy="50" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="22.0" cy="72" r="6.5" fill="#34d399"/><circle cx="40.8" cy="72" r="6.5" fill="#34d399"/><circle cx="59.6" cy="72" r="6.5" fill="#34d399"/><circle cx="78.4" cy="72" r="6.5" fill="#34d399"/><circle cx="97.2" cy="72" r="6.5" fill="#34d399"/><circle cx="116.0" cy="72" r="6.5" fill="#34d399"/><circle cx="134.8" cy="72" r="6.5" fill="#34d399"/><circle cx="153.6" cy="72" r="6.5" fill="#34d399"/><circle cx="172.4" cy="72" r="6.5" fill="#34d399"/><circle cx="191.2" cy="72" r="6.5" fill="#34d399"/><circle cx="210.0" cy="72" r="6.5" fill="#34d399"/><circle cx="228.8" cy="72" r="6.5" fill="#34d399"/><circle cx="247.6" cy="72" r="6.5" fill="#34d399"/><circle cx="266.4" cy="72" r="6.5" fill="#34d399"/><circle cx="285.2" cy="72" r="6.5" fill="#34d399"/><circle cx="304.0" cy="72" r="6.5" fill="#34d399"/><circle cx="322.8" cy="72" r="6.5" fill="#34d399"/><circle cx="341.6" cy="72" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="360.4" cy="72" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="379.2" cy="72" r="6.5" fill="#34d399"/><circle cx="22.0" cy="94" r="6.5" fill="#34d399"/><circle cx="40.8" cy="94" r="6.5" fill="#34d399"/><circle cx="59.6" cy="94" r="6.5" fill="#34d399"/><circle cx="78.4" cy="94" r="6.5" fill="#34d399"/><circle cx="97.2" cy="94" r="6.5" fill="#34d399"/><circle cx="116.0" cy="94" r="6.5" fill="#34d399"/><circle cx="134.8" cy="94" r="6.5" fill="#34d399"/><circle cx="153.6" cy="94" r="6.5" fill="#34d399"/><circle cx="172.4" cy="94" r="6.5" fill="#34d399"/><circle cx="191.2" cy="94" r="6.5" fill="#34d399"/><circle cx="210.0" cy="94" r="6.5" fill="#34d399"/><circle cx="228.8" cy="94" r="6.5" fill="#34d399"/><circle cx="247.6" cy="94" r="6.5" fill="#34d399"/><circle cx="266.4" cy="94" r="6.5" fill="#34d399"/><circle cx="285.2" cy="94" r="6.5" fill="#34d399"/><circle cx="304.0" cy="94" r="6.5" fill="#34d399"/><circle cx="322.8" cy="94" r="6.5" fill="#34d399"/><circle cx="341.6" cy="94" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="360.4" cy="94" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="379.2" cy="94" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="22.0" cy="116" r="6.5" fill="#34d399"/><circle cx="40.8" cy="116" r="6.5" fill="#34d399"/><circle cx="59.6" cy="116" r="6.5" fill="#34d399"/><circle cx="78.4" cy="116" r="6.5" fill="#34d399"/><circle cx="97.2" cy="116" r="6.5" fill="#34d399"/><circle cx="116.0" cy="116" r="6.5" fill="#34d399"/><circle cx="134.8" cy="116" r="6.5" fill="#34d399"/><circle cx="153.6" cy="116" r="6.5" fill="#34d399"/><circle cx="172.4" cy="116" r="6.5" fill="#34d399"/><circle cx="191.2" cy="116" r="6.5" fill="#34d399"/><circle cx="210.0" cy="116" r="6.5" fill="#34d399"/><circle cx="228.8" cy="116" r="6.5" fill="#34d399"/><circle cx="247.6" cy="116" r="6.5" fill="#34d399"/><circle cx="266.4" cy="116" r="6.5" fill="#34d399"/><circle cx="285.2" cy="116" r="6.5" fill="#34d399"/><circle cx="304.0" cy="116" r="6.5" fill="#34d399"/><circle cx="322.8" cy="116" r="6.5" fill="#34d399"/><circle cx="341.6" cy="116" r="6.5" fill="#34d399"/><circle cx="360.4" cy="116" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="3 2.5"/><circle cx="379.2" cy="116" r="6.5" fill="#34d399"/><circle cx="22.0" cy="138" r="6.5" fill="#34d399"/><circle cx="40.8" cy="138" r="6.5" fill="#34d399"/><circle cx="59.6" cy="138" r="6.5" fill="#34d399"/><circle cx="78.4" cy="138" r="6.5" fill="#34d399"/><circle cx="97.2" cy="138" r="6.5" fill="#34d399"/><circle cx="116.0" cy="138" r="6.5" fill="#34d399"/><circle cx="134.8" cy="138" r="6.5" fill="#34d399"/><circle cx="153.6" cy="138" r="6.5" fill="#34d399"/><circle cx="172.4" cy="138" r="6.5" fill="#34d399"/><circle cx="191.2" cy="138" r="6.5" fill="#34d399"/><circle cx="210.0" cy="138" r="6.5" fill="#34d399"/><circle cx="228.8" cy="138" r="6.5" fill="#34d399"/><circle cx="247.6" cy="138" r="6.5" fill="#34d399"/><circle cx="266.4" cy="138" r="6.5" fill="#34d399"/><circle cx="285.2" cy="138" r="6.5" fill="#34d399"/><circle cx="304.0" cy="138" r="6.5" fill="#34d399"/><circle cx="322.8" cy="138" r="6.5" fill="#34d399"/><circle cx="341.6" cy="138" r="6.5" fill="#34d399"/><circle cx="360.4" cy="138" r="6.5" fill="#34d399"/><circle cx="379.2" cy="138" r="6.5" fill="#34d399"/><circle cx="22.0" cy="160" r="6.5" fill="#34d399"/><circle cx="40.8" cy="160" r="6.5" fill="#34d399"/><circle cx="59.6" cy="160" r="6.5" fill="#34d399"/><circle cx="78.4" cy="160" r="6.5" fill="#34d399"/><circle cx="97.2" cy="160" r="6.5" fill="#34d399"/><circle cx="116.0" cy="160" r="6.5" fill="#34d399"/><circle cx="134.8" cy="160" r="6.5" fill="#34d399"/><circle cx="153.6" cy="160" r="6.5" fill="#34d399"/><circle cx="172.4" cy="160" r="6.5" fill="#34d399"/><circle cx="191.2" cy="160" r="6.5" fill="#34d399"/><circle cx="210.0" cy="160" r="6.5" fill="#34d399"/><circle cx="228.8" cy="160" r="6.5" fill="#34d399"/><circle cx="247.6" cy="160" r="6.5" fill="#34d399"/><circle cx="266.4" cy="160" r="6.5" fill="#34d399"/><circle cx="285.2" cy="160" r="6.5" fill="#34d399"/><circle cx="304.0" cy="160" r="6.5" fill="#34d399"/><circle cx="322.8" cy="160" r="6.5" fill="#34d399"/><circle cx="341.6" cy="160" r="6.5" fill="#34d399"/><circle cx="360.4" cy="160" r="6.5" fill="#34d399"/><circle cx="379.2" cy="160" r="6.5" fill="#34d399"/><rect class="move" x="8" y="39" width="384" height="22" rx="8" fill="#facc15" fill-opacity=".16"><animate attributeName="y" calcMode="discrete" values="39;61;83;105;127;149" dur="6s" repeatCount="indefinite"/></rect><g transform="translate(14 184) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M13.41 10.59l2.59 -2.59" /><path d="M7 12a5 5 0 0 1 5 -5" /></g><text x="46" y="202" font-size="15.5" fill="#34d399" text-anchor="start" font-weight="700">96% measured where they report</text><g transform="translate(14 216) scale(1.0)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="46" y="234" font-size="15.5" fill="#a9b7c6" text-anchor="start" font-weight="700">in the silent ones, nobody knows</text><text x="200" y="268" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">The green spoke only for the green ones.</text></svg>
```

Nobody lied. The program averages those that answer, and those that do not answer drop out of the sum. Ivanilda had told the field team and had not told the dashboard. She says so before anyone asks.

### What can be claimed with nine silent stations
The 111 that report have 96%. The nine may be perfect or stopped. Do the two extreme sums, as if every station weighed the same.

- **Worst case:** the nine at zero. $111 \times 96 / 120 = 88.8\%$.
- **Best case:** the nine at a hundred. $(111 \times 96 + 9 \times 100)/120 = 96.3\%$.

::: teorema The range that coverage allows
If a fraction $c$ of the cases was measured, with average $x$, and every value lies between 0 and 1, then the average of all lies between $c\,x$ and $c\,x + (1-c)$. Knowing nothing more about those missing, the range does not shrink.
:::

::: demonstracao
The average of all is $c\,x + (1-c)\,y$, where $y$ is the average of those not measured. Since $0 \le y \le 1$, the value lies between $c\,x$, with $y = 0$, and $c\,x + (1-c)$, with $y = 1$. Both extremes can happen, and so no smaller range is guaranteed.
:::

The width of the range is $1-c$, the part that did not speak. Joel Horowitz and Charles Manski dealt with a neighbouring problem, that of data contaminated by error. They showed that often the value cannot be known and can be fenced in, and argued that estimating the limits is more natural than insisting on a single number [@horowitz1995]. I read the abstract.

With this, the colour gains a rule that fits in a program.

```python rodar
def colour(measured, report, total, minimum):
    coverage = report / total
    worst = measured * coverage
    best = worst + (1 - coverage)
    if worst >= minimum:
        name = "green"
    elif best < minimum:
        name = "red"
    else:
        name = "grey"
    return f"{worst:.1%} to {best:.1%}: {name}"


for measured, report in [(0.96, 111), (0.96, 118), (0.90, 118)]:
    print(report, "stations,", colour(measured, report, 120, 0.92))
```

```svg alt="Three possible ranges against the 92% minimum: the first crosses the line and is grey, the second is above and green, the third below and red" legenda="Each bar runs from the worst to the best possible value. Entirely right of the line: green. Entirely left: red."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M184 40V232" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="184" y="28" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">agreed minimum: 92%</text><rect x="8" y="52" width="152" height="22" fill="#0f1419"/><g transform="translate(10 51) scale(0.92)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="38" y="68" font-size="15" fill="#e6edf3" text-anchor="start">111 of 120, 96%</text><text x="388" y="68" font-size="16" fill="#a9b7c6" text-anchor="end" font-weight="700">grey</text><rect x="107" y="80" width="180" height="20" rx="5" fill="#a9b7c6" fill-opacity=".85"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M112 90H282H112"/></circle><rect x="8" y="114" width="152" height="22" fill="#0f1419"/><g transform="translate(10 113) scale(0.92)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="38" y="130" font-size="15" fill="#e6edf3" text-anchor="start">118 of 120, 96%</text><text x="388" y="130" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">green</text><rect x="242" y="142" width="41" height="20" rx="5" fill="#34d399" fill-opacity=".85"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M247 152H277H247"/></circle><rect x="8" y="176" width="152" height="22" fill="#0f1419"/><g transform="translate(10 175) scale(0.92)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="38" y="192" font-size="15" fill="#e6edf3" text-anchor="start">118 of 120, 90%</text><text x="388" y="192" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">red</text><rect x="100" y="204" width="41" height="20" rx="5" fill="#fb8b8b" fill-opacity=".85"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M105 214H136H105"/></circle><path d="M30 238H384" stroke="#64748b" stroke-width="2"/><text x="88" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">88%</text><text x="184" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">92%</text><text x="280" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">96%</text><text x="200" y="286" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A range that crosses the line has no colour.</text></svg>
```

**Green** only when even the worst case passes the minimum. **Red** only when not even the best case reaches it. In between, **grey**: we cannot say yet. With 96% measured, green requires $0.92/0.96 = 95.8\%$ coverage, or 115 of the 120 stations. That can be worked out beforehand and written next to the number.

### Friday, 8 am: three possible sheets
| What to take | Gains | Gets worse |
|---|---|---|
| Green, with a footnote | The meeting runs smoothly | If someone finds the note later, the other thirteen sheets fall under suspicion |
| Remove the number this week | Nothing false on the screen | The board notices the hole and imagines the worst |
| Grey, with the range, the reason and a date | Says what is known | Amarília takes an unanswered question to people who wanted an answer |

Amarília chooses grey. She does not like it. "The board will ask me whether it is good or bad." Dorival answers: "you say that it is between 88.8 and 96.3, that the minimum is 92, and that on Wednesday we will know".

In the room, one board member says he has never seen a grey dashboard. A second asks something else: "has this happened before, in any of the fourteen months?". Amarília does not know. She says that she does not know, and that she will bring the answer on Wednesday.

### Wednesday
Bráulio, from the field team, visited all nine. Seven had no power, with the bikes locked in. In two only the sensor had broken, and the station worked like the others. The sum redone: $(111 \times 96 + 2 \times 96)/120 = 90.4\%$. **Red.** A green on Friday, with a note underneath, would have been a mistake with a date on it.

And the board member's question? Dorival redid the fourteen months with the new rule. Eleven stayed green. Three turned grey.

### Who won, who lost, what stayed in writing
The people of the storm district **won**: the repair moved to the front of the queue. The board won: it now knows what the colour means. Ivanilda **lost**: she saw fourteen months of green become eleven, through a flaw in a sum that was not hers. Amarília told the board so in these words: "the old rule counted only those that answered. Our own team found it". Amarília herself lost too, a week's peace.

**What stayed in writing:** the rule of the three colours; the coverage next to the number; who changes the colour; and a deadline for grey, of ten working days.

**What nobody foresaw:** the following month, three other numbers on the sheet turned grey, and the board complained about a "dashboard that says nothing". Grey had become a hiding place. The rule gained a line: once the deadline passes, the colour of the **worst case** applies. Two of the three were settled within a week.

**The sign that it is time to change:** a quarter of the sheet in grey for two months. Then the problem is the collection, and not the rule. The quarter is this lesson's rule of thumb.

# linhas
## The limit is a price disguised as a number
Line 1 says "3% at most". Where does the 3 come from? Usually from a habit, a standard or a round number. There is a way to work it out, and it shows what the limit hides.

Begin with two questions about money. How much does it cost to act? The five visits cost 5 thousand. How much loss is avoided, if the problem is real? Call the cost $c$ and the loss avoided $b$. If the chance of a real problem is $p$, acting pays when the expected gain exceeds the cost:

$$ p \cdot b > c \quad\Longleftrightarrow\quad p > \frac{c}{b} $$

The chance $p$ depends on the value that appeared on the sheet. Model it like this: in good weeks, milk rejected stays around $\mu_0 = 2.5$; when there is a problem, it stays around $\mu_1 = 4.0$. The wobble is the same in both cases, $\sigma = 0.5$. Before looking at the number, the chance of a problem is $\pi = 0.2$.

::: teorema The limit that pays
With normal wobble, equal in both states, $\mu_1 > \mu_0$ and $b > c$, acting pays exactly when the value $x$ exceeds
$$ x^* = \frac{\mu_0+\mu_1}{2} + \frac{\sigma^2}{\mu_1-\mu_0}\,\ln\frac{(1-\pi)\,c}{\pi\,(b-c)} $$
:::

::: demonstracao
By Bayes' rule, the ratio between the chances of there being and not being a problem, after seeing $x$, is $\frac{\pi}{1-\pi}\cdot\frac{f_1(x)}{f_0(x)}$, where $f_1$ and $f_0$ are the normal densities of the two states.

Acting pays when $p > c/b$, which is equivalent to $\frac{p}{1-p} > \frac{c}{b-c}$. Putting the two together, the condition is $\frac{f_1(x)}{f_0(x)} > \frac{(1-\pi)\,c}{\pi\,(b-c)}$.

The logarithm of the ratio of densities is $\frac{(x-\mu_0)^2-(x-\mu_1)^2}{2\sigma^2} = \frac{\mu_1-\mu_0}{\sigma^2}\left(x-\frac{\mu_0+\mu_1}{2}\right)$. It increases with $x$, because $\mu_1 > \mu_0$. Taking logarithms on both sides and isolating $x$ gives the expression in the statement.
:::

This is the classic criterion for deciding between two states, used in radar and in diagnosis. What matters here is reading the formula. The first term is the halfway point between normal and problem. The second pushes the limit one way or the other, according to the price of each error.

| Loss avoided when the problem is real | Limit that pays | False red in a good week | Problem that slips through |
|---|---|---|---|
| 8 thousand | 3.57% | 2% | 19% |
| 20 thousand | 3.30% | 6% | 8% |
| 60 thousand | 3.08% | 12% | 3% |

The cooperative's 3% limit is not wrong. It makes sense, with these figures, only if letting a bad week through costs about 95 thousand. Writing "3%" was writing a price. The board ought to know which.

```svg alt="Two bell curves, one around 2.5% and the other around 4%, cut by a limit at 3.3%" legenda="The two curves overlap, so no limit is always right. Moving the line to the left makes the yellow area larger and the purple one smaller. The price of each error says where to stop."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><polygon points="204.0,190 204.0,153.9 208.4,159.9 212.8,165.2 217.2,169.8 221.6,173.8 226.0,177.1 230.4,179.9 234.8,182.2 239.2,184.0 243.6,185.5 248.0,186.6 252.4,187.5 256.8,188.2 261.2,188.7 265.6,189.1 270.0,189.3 274.4,189.5 278.8,189.7 283.2,189.8 287.6,189.9 292.0,189.9 296.4,189.9 300.8,190.0 305.2,190.0 309.6,190.0 314.0,190.0 318.4,190.0 322.8,190.0 327.2,190.0 331.6,190.0 336.0,190.0 340.4,190.0 344.8,190.0 349.2,190.0 353.6,190.0 358.0,190.0 362.4,190.0 366.8,190.0 371.2,190.0 375.6,190.0 380.0,190.0 380.0,190" fill="#facc15" fill-opacity="0.55"/><polygon points="100,190 100.0,190.0 102.6,189.9 105.2,189.9 107.8,189.9 110.4,189.9 113.0,189.8 115.6,189.8 118.2,189.8 120.8,189.7 123.4,189.6 126.0,189.5 128.6,189.4 131.2,189.3 133.8,189.1 136.4,188.9 139.0,188.7 141.6,188.4 144.2,188.0 146.8,187.6 149.4,187.2 152.0,186.6 154.6,186.0 157.2,185.2 159.8,184.4 162.4,183.4 165.0,182.3 167.6,181.0 170.2,179.5 172.8,177.9 175.4,176.1 178.0,174.1 180.6,171.9 183.2,169.4 185.8,166.7 188.4,163.8 191.0,160.6 193.6,157.2 196.2,153.6 198.8,149.7 201.4,145.5 204.0,141.2 204.0,190" fill="#c084fc" fill-opacity="0.6"/><polyline points="20.0,188.6 29.0,187.2 38.0,185.0 47.0,181.3 56.0,175.7 65.0,167.6 74.0,156.7 83.0,142.9 92.0,126.7 101.0,109.2 110.0,91.9 119.0,76.7 128.0,65.7 137.0,60.4 146.0,61.5 155.0,68.8 164.0,81.4 173.0,97.5 182.0,115.1 191.0,132.3 200.0,147.8 209.0,160.6 218.0,170.6 227.0,177.8 236.0,182.7 245.0,185.9 254.0,187.8 263.0,188.9 272.0,189.4 281.0,189.7 290.0,189.9 299.0,190.0 308.0,190.0 317.0,190.0 326.0,190.0 335.0,190.0 344.0,190.0 353.0,190.0 362.0,190.0 371.0,190.0 380.0,190.0" fill="none" stroke="#34d399" stroke-width="3"/><polyline points="20.0,190.0 29.0,190.0 38.0,190.0 47.0,190.0 56.0,190.0 65.0,190.0 74.0,190.0 83.0,190.0 92.0,190.0 101.0,190.0 110.0,189.9 119.0,189.7 128.0,189.4 137.0,188.9 146.0,187.8 155.0,185.9 164.0,182.7 173.0,177.8 182.0,170.6 191.0,160.6 200.0,147.8 209.0,132.3 218.0,115.1 227.0,97.5 236.0,81.4 245.0,68.8 254.0,61.5 263.0,60.4 272.0,65.7 281.0,76.7 290.0,91.9 299.0,109.2 308.0,126.7 317.0,142.9 326.0,156.7 335.0,167.6 344.0,175.7 353.0,181.3 362.0,185.0 371.0,187.2 380.0,188.6" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M20 190H380" stroke="#a9b7c6" stroke-width="2"/><path d="M204.0 34V190" stroke="#e6edf3" stroke-width="2.5" stroke-dasharray="6 4"/><text x="130.0" y="50" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">good week</text><text x="282.0" y="50" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">problem</text><text x="204.0" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">limit 3.3%</text><text x="100" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">2%</text><text x="180" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">3%</text><text x="260" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">4%</text><text x="340" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">5%</text><rect x="20" y="226" width="15" height="15" rx="3" fill="#facc15"/><text x="42" y="239" font-size="15" fill="#a9b7c6" text-anchor="start">false alarm: a good week that crosses the line</text><rect x="20" y="250" width="15" height="15" rx="3" fill="#c084fc"/><text x="42" y="263" font-size="15" fill="#a9b7c6" text-anchor="start">missed problem: it stays before the line</text></svg>
```

::: limite What the model leaves out
It assumes two states, normal wobble and money as the only measure. Milk thrown away is also somebody's work. A family that has not been paid does not fit into $b$. And people who investigate learn something, even when the alarm was false. Use the sum to find out what the current limit is assuming, and not to replace the conversation.
:::

The formula also explains the experiment with salt on the roads. There the best limit was the one that respected the price of both errors, and removing alarms beyond it made people comply less [@leclerc2015, p. 6]. Separate limits for "look" and "act" fit the same reasoning: looking costs little, and so it can be triggered sooner.

## The owner of a number answers for explaining it, and not for getting it right
"Owner: Jurema." The word seems clear and shelters three responsibilities: making sure the number is right, explaining what happened and making it change. Jurema can look after the first two. The third depends on a car, on five farming families and on the heat.

Research on accountability separates two forms. Under **process** accountability, people answer for how they thought and acted. Under **outcome** accountability, they answer for what happened. Welton Chang, Pavel Atanasov, Shefali Patil, Barbara Mellers and Philip Tetlock randomly allocated more than a thousand people in a ten-month forecasting tournament. Answering for the outcome improved accuracy more than answering for the process. Answering for the process made people share better what they knew, and that helped those who read it. Combining the two recovered part of both gains [@chang2017, p. 610].

Forecasting is different from management: a forecaster does not need anyone's car. Carrying this over to the dashboard is this lesson's inference, and it suggests a rule that is short to write. **The owner always answers for the process, and for the outcome to the extent that they control the outcome.** What they do not control goes on the sheet as a request, with the name of the person who can grant it.

This also protects against an abuse. An owner with no power to act is a lightning rod. The meeting ends with someone to blame and no decision.

## An agreed action works like an "if, then" plan
"Action: visit 5 farms" was written before the number rose. That order matters, and psychology has a name for it: an **implementation intention**, a plan in the form "if X happens, I will do Y".

Peter Gollwitzer and Paschal Sheeran summarise their own meta-analysis of 94 studies. People who made such a plan reached their goal more than people who only stated the goal, with an effect of d = 0.65, medium to large [@gollwitzersd, p. 8]. The effect is stronger when starting or staying on course is hard, and when the person already wants the goal [@gollwitzersd, p. 13-14].

Two limits before taking this to a board. These are one person's plans about their own behaviour, and not agreements between departments. And the plan does not create the will: if nobody wants to visit the farms, writing down the action produces only another line.

A good agreed action has four parts, and the one at Clear Ridge had two.

| Part | How it was | How it becomes |
|---|---|---|
| Trigger | above 3% | above 3.3% in one week, or above 3% in three in a row |
| First step | visit 5 farms | Jurema picks the 5 from the temperature log and tells them the same day |
| Who releases the resource | not stated | Dalva releases a car and up to 5 thousand, without waiting for the meeting |
| When to give up | not stated | if two visits find no cause, the item comes back to the table |

The third row changes the nature of the dashboard. With the authority written down, many of the reds are settled on Thursday, and Monday is left for what is hard.

## Stating uncertainty in one line
The sheet gains when it admits what it does not know. The difficulty is doing so without it becoming an excuse. A line with three parts is usually enough: the value, the range in which it normally moves and how far the data can be trusted.

| Situation | Sentence on the sheet |
|---|---|
| Number within its wobble | "3.1%. Above 3%, within its usual movement. Look again on Monday." |
| Real change | "4.2%. It had never passed 3.2% in 20 weeks. Act." |
| Incomplete data | "4.2%, from 3 of 4 points. Hilltop did not report. It may be worse." |
| New formula | "4.2% on the new calculation; 3.9% on the old one. Both stay until March." |
| We do not know the cause | "4.2%. Cause still unknown. Jurema visits two points by Thursday and reports back." |

The third row is the one most often missing from dashboards. A point that did not send its data disappears from the average, and the sheet improves. Silence from whoever is worst off is one of the most common ways for a number to turn green. Always write **how many** the number came from.

The fifth row asks for courage from the person who writes and, even more, from the person who reads. If the answer to "we do not know" is a telling-off, next week there will be an invented cause. What to do about that fear is the subject of [aula:medonumero].

## The passport: owner, date, colour rule, coverage and source
A number travels. It leaves the sheet, enters an email, becomes someone else's slide. In the author's practice, it carries five lines with it, like a passport. If one is missing, it gets no colour.

```svg alt="Card for a number with owner, date, colour rule, coverage and source" legenda="At the top, what the board sees. Below, the five lines that support the colour."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><rect x="8" y="8" width="384" height="74" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><g transform="translate(20 24) scale(1.6)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="70" y="38" font-size="17" fill="#e6edf3" text-anchor="start" font-weight="700">Bikes available</text><text x="70" y="64" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">between 88.8% and 96.3%</text><rect x="18" y="94" width="374" height="36" rx="8" fill="#17202c"/><g transform="translate(28 100) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="60" y="117" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">owner</text><text x="166" y="117" font-size="15" fill="#e6edf3" text-anchor="start">Ivanilda explains and acts</text><rect x="18" y="136" width="374" height="36" rx="8" fill="#17202c"/><g transform="translate(28 142) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="60" y="159" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">date</text><text x="166" y="159" font-size="15" fill="#e6edf3" text-anchor="start">Thursday, 6 am; full day</text><rect x="18" y="178" width="374" height="36" rx="8" fill="#17202c"/><g transform="translate(28 184) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="60" y="201" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">colour rule</text><text x="166" y="201" font-size="15" fill="#e6edf3" text-anchor="start">whole range above 92%</text><rect x="18" y="220" width="374" height="36" rx="8" fill="#17202c"/><g transform="translate(28 226) scale(1.0)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="60" y="243" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">coverage</text><text x="166" y="243" font-size="15" fill="#e6edf3" text-anchor="start">111 of 120 stations</text><rect x="18" y="262" width="374" height="36" rx="8" fill="#17202c"/><g transform="translate(28 268) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="60" y="285" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">source</text><text x="166" y="285" font-size="15" fill="#e6edf3" text-anchor="start">only one, with its address</text><g class="move"><path d="M3 -6l9 6l-9 6z" fill="#facc15"/><animateTransform attributeName="transform" type="translate" calcMode="discrete" dur="7.5s" repeatCount="indefinite" values="0 112;0 154;0 196;0 238;0 280"/></g><text x="200" y="326" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">A line missing? No colour yet.</text></svg>
```

**1. Owner.** Whoever explains it and asks for help, as the earlier section showed. Write the role; the name of the person in it sits in a single list, to be changed in one place.

**2. Two dates.** That of the data ("day closed on 11 June") and that of the check ("compared with the field count on 2 June"). *Because* "updated today" may be a program that ran today over Tuesday's data. *Price:* the second date is embarrassing. There are numbers that nobody has checked for two years.

**3. The colour rule, and who may change it.** The rule is written before the value. The person who changes it is not the owner of the number, and the change appears on the sheet with its date. *Because* whoever is held to the colour should not choose the limit alone. *Price:* one more conversation when the rule really is wrong.

**4. Coverage.** How many it came from, out of how many it should have come from.

**5. A single source, with an address.** Every screen reads from there.

The British government's guide for producers of statistics points the same way. It asks for commentary to give measures of coverage and completeness where they exist, and for a number based on data still incomplete to carry the word "provisional" in its title and text [@gaf2018]. The page warns that it is under review; I read the version online in December 2026. It speaks to producers of official statistics, and not to boards. It serves as a model, and not as an obligation.

**When not to use the whole passport.** For a reference number that nobody takes to a decision. And in minute-by-minute operation, where filling in five lines costs more than looking again.

### The day that is not over yet
At 3 pm, Vento Norte's dashboard shows 2,100 trips today, against 5,300 yesterday. It looks like a fall. It is half a day. The author's practice separates two uses. **A monitoring sheet ends on the last complete day.** A work list shows the present, and says that it is the present. *Price:* the board sees today's problem only tomorrow. That is why the alert exists, and it is another tool. *When not to use it:* on the day of a crisis, when the present is the subject. Reading incomplete periods is in [aula:lermetrica].

Hayeong Song and Danielle Szafir tested line and bar charts with missing data, and measured the impression of quality and the confidence in the conclusion according to how the gap was filled and shown [@song2019]. Going by the abstract, which is what I read, the outcome is preliminary guidance, and not a recipe. It already serves as a warning: hiding the hole is a design choice too, and somebody makes it.

### The cause is calculated; the coincidence is listed
Maintenance spending rose from 80 to 98 thousand in one month. In the same week, the workshop moved to a new address. The ready-made sentence is "it was the move". Before that, do the sum.

```svg alt="Waterfall from 80 to 98 thousand: more repairs add 8, price 4.4 and a new item 5.6; beside it, in a dashed frame, the workshop move" legenda="The coloured bars add up to the difference. The axis starts at 70, to fit. The dashed frame is not in the sum. Invented numbers."
<svg viewBox="0 0 400 342" font-family="system-ui"><rect width="400" height="342" fill="#0f1419"/><path d="M14 210H386" stroke="#64748b" stroke-width="2"/><rect x="20" y="156.0" width="56" height="54.0" rx="3" fill="#a9b7c6"/><text x="48" y="148.0" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">80</text><g transform="translate(36 216) scale(1.0)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="48" y="258" font-size="15" fill="#e6edf3" text-anchor="middle">Feb</text><path d="M76 156.0H94" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 3"/><rect x="94" y="112.8" width="56" height="43.2" rx="3" fill="#6aaeff"/><text x="122" y="104.8" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">+8</text><g transform="translate(110 216) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="122" y="258" font-size="15" fill="#e6edf3" text-anchor="middle">repairs</text><path d="M150 112.8H168" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 3"/><rect x="168" y="89.0" width="56" height="23.8" rx="3" fill="#c084fc"/><text x="196" y="81.03999999999996" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">+4.4</text><g transform="translate(184 216) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="196" y="258" font-size="15" fill="#e6edf3" text-anchor="middle">price</text><path d="M224 89.0H242" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 3"/><rect x="242" y="58.8" width="56" height="30.2" rx="3" fill="#fb8b8b"/><text x="270" y="50.79999999999998" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">+5.6</text><g transform="translate(258 216) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l8 4.5l0 9l-8 4.5l-8 -4.5l0 -9l8 -4.5" /><path d="M12 12l8 -4.5" /><path d="M12 12l0 9" /><path d="M12 12l-8 -4.5" /><path d="M16 5.25l-8 4.5" /></g><text x="270" y="258" font-size="15" fill="#e6edf3" text-anchor="middle">new</text><path d="M298 58.8H316" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 3"/><rect x="316" y="58.8" width="56" height="151.2" rx="3" fill="#a9b7c6"/><text x="344" y="50.79999999999998" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">98</text><g transform="translate(332 216) scale(1.0)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="344" y="258" font-size="15" fill="#e6edf3" text-anchor="middle">Mar</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M48 156H122V113H196V89H270V59H372"/></circle><rect x="12" y="272" width="376" height="58" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><g transform="translate(24 289) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="58" y="296" font-size="15" fill="#e6edf3" text-anchor="start">Same week: the workshop moved.</text><text x="58" y="318" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">A coincidence, until someone proves it.</text></svg>
```

In February there were 400 repairs at 200 each. In March, 440 at 210, plus 5.6 thousand for a new item, the locks. Quantity explains $40 \times 200 = 8$ thousand. Price explains $10 \times 440 = 4.4$ thousand. The new item, 5.6. The sum is 18, and it closes the difference. The split between quantity and price follows a convention: here, the price applies to the new quantity. Choose one and keep it.

The workshop move goes on another line, under another title: **"in the same week"**. It may have caused the 40 extra repairs. It may have nothing to do with them. The people who can say are those who work there, and the sheet asks instead of concluding. *Because* a coincidence with a date is the most convincing explanation and the least checked. *Price:* the board leaves the room without a culprit. *When not to use it:* if the variation fits the usual swing, explain nothing. Cause and coincidence have their own lesson, [aula:causa].

### The day the money runs out, at this pace
The maintenance budget is 1,080 thousand a year. At the end of June, 570 had been spent. The sheet said "53% used at mid-year", and nobody reacted. The same information in another form: 510 is left. The cheapest month of the half-year cost 80, and the dearest, 98. So $510/98 = 5.2$ months and $510/80 = 6.4$. **At this pace, the money runs out between the first week of December and the second of January.**

*Because* a date starts the conversation that a percentage does not: December falls before the end of the year, and someone has to choose now what changes. *Price:* the date is alarming, and sometimes for nothing, if spending has a season. *When not to use it:* for spending that comes all at once, such as an annual licence. Always write "at this pace" beside it, or the date becomes a promise. Real forecasting, with seasons and anomalies, is in [aula:preverc].

Notice that this line needs a passport too. Whose is it? Ivanilda's. What is the date of the data? 30 June, month closed. What colour is it? Red if the nearest date falls before 31 December **and** the farthest does too. Here only the nearest does. By the three-colour rule it is grey, and the deadline for settling it is the next bill.

### The blank card
::: exemplo Passport for a number
**Number, in the reader's words:** ______

**Decision it supports:** ______

**Owner:** ______ **Needs whom:** ______

**Data from:** ______ (day closed? yes / no) **Checked on:** ______ **against:** ______

**Green when:** ______ **Red when:** ______ **Grey for up to:** ______ days; after that, ______

**Who may change this rule:** ______ **Last change:** ______

**Coverage:** ______ of ______ **Do those missing have something in common?** ______

**Single source:** ______

**Variation, by calculation:** quantity ______ price ______ new item ______ item gone ______

**In the same week, without proof:** ______
:::

The question "do those missing have something in common?" is worth more than it seems. The nine stations were neighbours. When a gap has an address, it is not chance, and the worst case becomes more likely.

## An average of four protects little; an average of twenty protects nothing
In the lesson, four points averaging 95% hid one at 84%. How much can an average hide? There is an exact limit.

::: teorema The worst case hidden by an average
If $n$ values are at most $M$ and their average is $\bar{x}$, then the smallest is at least $n\bar{x} - (n-1)M$, and there is a set of values in which it is exactly that, as long as this sum does not give an impossible value, below the minimum of the scale.
:::

::: demonstracao
The sum of the $n$ values is $n\bar{x}$. The other $n-1$ add up to at most $(n-1)M$. So the smallest is at least $n\bar{x}-(n-1)M$. If all the others equal $M$, equality holds.
:::

With four points and an average of 95%, the worst can be at $4 \times 95 - 3 \times 100 = 80$%. With ten, at 50%. With twenty, at **zero**. A network of twenty points can show "95%, green" while one of them throws away all the milk it receives.

```svg alt="With an average of 95%, the worst point can be at 80% among 4, at 50% among 10 and at 0% among 20" legenda="The green line is the average, the same in all three cases. The bar is the lowest value it still allows. The more points there are, the less the average guarantees about the worst."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">The worst point the average still allows</text><text x="20" y="69" font-size="15" fill="#a9b7c6" text-anchor="start">4 points</text><rect x="116" y="48" width="220" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="116" y="48" width="176.0" height="30" rx="5" fill="#6aaeff"/><text x="346" y="69" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">80%</text><text x="20" y="121" font-size="15" fill="#a9b7c6" text-anchor="start">10 points</text><rect x="116" y="100" width="220" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="116" y="100" width="110.00000000000001" height="30" rx="5" fill="#6aaeff"/><text x="346" y="121" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">50%</text><text x="20" y="173" font-size="15" fill="#a9b7c6" text-anchor="start">20 points</text><rect x="116" y="152" width="220" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 3"/><text x="346" y="173" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">0%</text><path d="M325 42V188" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 4"/><text x="325.0" y="206" font-size="15" fill="#34d399" text-anchor="middle">average: 95%</text></svg>
```

The practical consequence is cheap: every average on the dashboard carries beside it **the worst case and how many are outside the limit**. "95% on average; worst point, 84%; 1 of 4 outside." When the groups differ greatly in size, a simple average misleads as well, and the subject becomes that of [aula:taxabase].

People who run hospitals reported the same discomfort. In Nicholas Kroll and Henry Potts's interviews with English boards, some said that looking at data for the whole organisation hid problems in one division or specialty [@potts2026, p. 8].

## How often to look, and why late data are not cured by meetings
"Every Monday" is also a choice with a price. Suppose a problem begins on any given day and causes a loss of $w$ per week until someone notices. If the group looks every $T$ weeks and the data arrive with a delay $a$, the problem stays hidden, on average, for $T/2 + a$. If $r$ problems appear per week and each meeting costs $h$, the weekly cost is

$$ C(T) = r\,w\left(\frac{T}{2}+a\right) + \frac{h}{T} $$

::: demonstracao Finding the cheapest interval
The derivative is $C'(T) = \frac{rw}{2} - \frac{h}{T^2}$. It is zero at $T^* = \sqrt{\frac{2h}{rw}}$. The second derivative, $\frac{2h}{T^3}$, is positive, so the point is a minimum.
:::

Put in invented figures. The meeting costs 2 thousand in people's hours. A problem like the tanks appears every ten weeks and costs 14 thousand a week. Then $rw = 1.4$ thousand, and the best interval is 1.7 weeks. Monday at Clear Ridge is about right. For a matter in which $rw$ is 50 a week, the sum gives close to nine weeks: it belongs in a review every two months, and not every Monday.

The most instructive letter is $a$. It does not appear in $T^*$. **Late data do not change the best interval and go straight into the cost.** Meeting more often to look at data from three weeks ago recovers none of the three. That was the defect McClemens found in the systems that died: Monday's information that was only complete on Wednesday [@mcclemens2000, p. 208-209].

The sheet can mix rhythms. Fast numbers come in every week. Slow ones have a set date and stay out in between, with the note "next reading in March". This also reduces the temptation to explain a value that has not had time to change.

## Before designing, six questions for the person who asked
The Clear Ridge sheet has been working for a year. In January Otília, a milk producer elected by the members, joins the board. In her first week she asks Nilo, who looks after the dashboard: "I want a complete view of the cooperative, on a single screen".

Nilo knows how to do it. In three weeks he would have a handsome screen with thirty numbers. In the author's practice, ten minutes of conversation come first. There are six questions.

| Question | What Otília answered | What changed in the design |
|---|---|---|
| One line per subject, or only the next milestones? | "One line. I don't know the subjects yet" | Four lines, with names written in full |
| What goes in, and what stays out on purpose? | "I want to see the price paid to producers" | A number nobody used to show went in |
| Which fact changes the colour, and who says so? | "I thought it was you" | The owner of the number now appears on the screen |
| Which place is the only source? | "I get three spreadsheets" | One, with the other two closed |
| How often, and where do you want to see it? | "On Sunday evening, on my phone" | A short sheet, not a wide screen |
| Who answers for whatever has no owner yet? | Silence | It became a question for Dalva |

The fourth and sixth answers are not about design. They are decisions that only someone in office can take, and the finished dashboard would have stalled on them.

### What the request also means
Why does anyone ask for "everything"? Martha Feldman and James March noted, in 1981, that organisations systematically gather more information than they use and keep asking for more. Their explanation is that using information is surrounded by social norms, and so has symbolic value [@feldman1981]. We read the abstract, which presents a theory, not a measurement.

Read the scene generously. Otília arrives at a table where the others have known one another for ten years. Asking for the complete view shows that she takes the office seriously, and frees her from depending on what her colleagues choose to tell her. Nilo fears that asking looks like not knowing. Jurema hears "complete view" and thinks of one more number with her name under it.

There are two reasonable routes. Delivering the whole screen serves the symbol, and three weeks later it may help with nothing. Delivering the short sheet serves the decision, and may sound like "the newcomer does not need to see everything". Nilo chooses the short sheet and deals with the other interest in the open: he gives Otília access to the full data and books twenty minutes with each owner of a number. The price is time from Jurema, Caio and Lívia, in a delivery week, and Dalva has to authorise it.

### The panel that leaves, what would bring it back, and what is not measured yet
Otília also asked for milk production over the next five years. Nilo tested it on the history. Repeating the last month was wrong by 9%, and an elaborate model was wrong by 8%. Three months ahead, both were wrong by more than 20%. The numbers are invented. The five-year panel stayed out, with the condition for its return written beside it: "goes in when we have two years of collection with no change of meter". Taking a panel out is also a decision, and the condition stops the removal from looking like neglect.

The opposite case calls for the opposite. The board agreed to follow complaints about deliveries, and the Hilltop point has no channel to receive them. The line **stays**, with the text "not yet measured at Hilltop; the point needs a phone line". Zero would look like a good result. Removing the line would look like forgetting. There is a cost: someone may use the gap against Nilo. That is why it says what is missing and who can settle it.

::: exercicio "I want to see everything"
The finance director of a chain of theatres, newly arrived, asks for "a dashboard with everything, by Friday". Write your answer in up to six sentences. Then say which interest of his you tried to serve beyond the dashboard.
:::
::: solucao
One version: "On Friday you will have a sheet with what we already measure. To get the next one right, I need ten minutes. What is the first decision you will take in February? What do you not want to find out from someone else? Where do the numbers you already receive come from? Meanwhile, I have opened the full folder to you." The interest: finding his feet in a new place without depending on those who were already there. Friday's sheet shows goodwill. The questions prevent the useless screen.

**Marking, from 0 to 5.** Delivers something on the date (1). Asks about the decision, not the chart (2). Asks about the source of the numbers (1). Names a legitimate interest, without treating it as vanity (1).
:::

**One step up.** A principal treats the request for a dashboard as the cheapest interview she will ever have with the people who run the place. A director turns the question inwards: what am I afraid of not knowing? And she notices something else. If a newcomer needs a screen in order not to be surprised by colleagues, what the board lacks is conversation, and no panel replaces it.

## What the banking rule adds to the sheet
Banks have the most demanding written version of this agreement. It serves as a checklist even for a cooperative.

- **The limit travels with the number, and so does the recommendation.** The report should place risk in the context of limits and of the agreed appetite, and propose action where appropriate [@bcbs2013, § 58].
- **What was already decided comes back on the sheet.** The status of measures approved earlier is part of the report [@bcbs2013, § 58].
- **The higher in the organisation, the more explanation in words.** At the top the data arrive more aggregated, and interpretation has to grow with them [@bcbs2013, § 62].
- **The board answers for what it asks for.** It is up to the board to define its own needs and to complain when the report does not serve [@bcbs2013, § 64-65].
- **Frequency follows the speed of the risk**, and rises in a crisis [@bcbs2013, principle 10].
- **From time to time, someone asks whether the report still serves** [@bcbs2013, § 69].

In Brazil, Resolution CMN 4,557, of 2017, requires financial institutions to produce timely management reports for the executive board, the risk committee and the board of directors. The topics include deficiencies in the risk structure and the actions to correct them, and mitigating actions with an assessment of how effective they are [@cmn4557, art. 7º, X]. The text also carries a duty that any board could adopt: those in charge must understand the **limitations of the information** in these reports [@cmn4557, art. 51, II]. We read the wording that the Central Bank of Brazil published on 28 December 2026. The obligations vary with the size of the institution. To apply this to a real case, consult the risk department and legal counsel.

Notice what this list asks for and the first pass did not: the memory of earlier decisions. A sheet that shows only today's number leaves the board not knowing whether what it decided in October came to anything.

## The Clear Ridge sheet, redone
This is the complete model, with the same fictional facts.

| Field | Milk rejected |
|---|---|
| Decision it supports | Whether to send a team to the farms this week |
| Value and date | 4.2%, week ending 14 December, data from yesterday |
| Usual wobble | between 2.0% and 3.2% over the last 20 weeks |
| Direction | third week of increase in a row |
| Limits for looking and for acting | 3% and 3.3% |
| Worst case | Hilltop, 16% rejected; 1 of 4 points outside the limit |
| Who is affected | five families, who lose income and work |
| Owner | Jurema, for the explanation and for the action |
| Needs from whom | Dalva, to release the car |
| Decided before | on 23 November: buy two thermometers; installed |
| Review this number in | March, or when the shop opens |

That is eleven rows for a single number, and the dashboard does not show them all. The front carries value, direction, limit, worst case and request. The rest is one tap away. The record exists so that someone, one day, can disagree with the limit knowing where it came from.

# quebre
## A hospital received the signs and filed them as settled matters
The average that covers up Hilltop is an arithmetical error. The next case is more serious, because the numbers were on the table.

Between 2005 and 2009, patients at Stafford hospital, in England, suffered from an unacceptable standard of care. A public inquiry, which reported in 2013, examined why nobody acted. Among the causes is an institutional culture that gave more weight to positive information about the service than to information capable of causing concern [@francis2013, p. 10].

Three scenes from the first volume show how this happens in an ordinary meeting.

**The bad number becomes an action plan.** In May 2007, the board learned that the hospital was among the worst 20% in a survey. Another survey showed staff who would not want to be treated there. The answer was an action plan, and then another. The report describes the reaction as more administrative than concerned about care [@francis2013, p. 98].

**Mortality becomes a records problem.** Faced with more deaths than expected in certain groups, the review examined the accuracy of the diagnosis codes, and not the quality of care. The minutes recorded that mortality was at the low end of the national benchmark and that there was no obvious major problem. An expert heard by the inquiry was heavily critical of that comparison [@francis2013, p. 439-440].

**Complaints stay off the dashboard.** The chair of the board did not read individual complaints. The reason given was that they offer a partial view and that, once resolved, they need not reach the top. The inquiry replied that this ignored their value in showing what was going wrong [@francis2013, p. 250].

The first scene has a limit, an owner and an action. The second has checked data. The third has a criterion of relevance. Each would pass a hurried audit of the dashboard, and together they left people at risk.

::: debate Was the dashboard the problem?
There are two readings. One says that the dashboard lacked clinical measures, and that the repair is to measure better. The report gives it support: the clinical dashboards of the time were considered inadequate [@francis2013, p. 170]. The other says that the board already had enough signs and that the defect lay in what it counted as news. The first asks for one more indicator. The second asks for a different conversation. For this lesson, both are true in order: without the second, the first produces a new number for the same treatment.
:::

## A dashboard can say how much is done and keep quiet about how much is left
Crossrail, the railway line that crosses London, had an opening date: December 2018. It did not open. The British public audit office reconstructed the story in 2019.

Throughout the programme, the reports taken to the board and the sponsors emphasised what had been built and the share completed, and not the risk that remained to delivery. The auditors add an uncomfortable sentence: their own analysis of the state of the programme between 2015 and 2018 was made with information contained **in those same reports** [@nao2019, p. 26]. The sign was on the sheet. The emphasis was elsewhere.

The schedule used as a baseline was a set of separate plans. The company knew it was ambitious and used it to put pressure on contractors. Without a realistic, integrated plan beside it, information was missing for decisions such as the opening date [@nao2019, p. 27].

Two rules follow. Every number for "how much we have done" needs its partner, "how much is left, and with what risk". And a target set to apply pressure is no use as a forecast: the two may coexist, on different rows and under different names. What happens to those who are measured by the target is in [aula:goodhart]. The colour of a project, and who may change it, is in [aula:status].

## Teaching the board to read: everyone liked it, and the randomised trial found no difference
In England, the public health service created a 90-minute training session for hospital boards. It taught them to replace colours with control charts. Its history is a short course in how to evaluate any dashboard redesign.

**The starting point.** In 30 randomly chosen hospital trusts, the board papers held 1,488 charts. Only 88, or 6%, gave any idea of the role of chance [@schmidtke2016].

**The first evaluation was excellent.** Among 583 participants, 97% said the training would improve their decisions. Before it, 72% of board papers had from zero to five control charts. After 6 to 12 months, 85% had six or more [@riley2021, p. 252]. There was no comparison group.

**The randomised evaluation was another matter.** Sixteen hospitals that did not yet use the method were allocated at random: half trained at once, half waited. Use grew by 30 points among those trained. And it grew by 29 among those waiting. The adjusted difference was 9 points, with an interval from 34 fewer to 52 more [@schmidtke2024].

```svg alt="Dots showing the change in each hospital: eight waiting, mean of plus 29; seven trained, mean of plus 30" legenda="Each dot is a hospital; the white bar is the group mean. The means are almost equal, and the spread within each group is huge. Data from table 1 of the 2024 study."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M62 174H384" stroke="#334155" stroke-width="1.5"/><text x="54" y="179.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><path d="M62 94H384" stroke="#334155" stroke-width="1.5"/><text x="54" y="99.0" font-size="15" fill="#a9b7c6" text-anchor="end">+50</text><circle cx="142" cy="79.6" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><circle cx="142" cy="201.2" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><circle cx="142" cy="47.6" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><circle cx="142" cy="174.0" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><circle cx="160" cy="174.0" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><circle cx="142" cy="137.2" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><circle cx="124" cy="174.0" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><circle cx="142" cy="33.2" r="6.5" fill="#6aaeff" fill-opacity="0.85"/><path d="M96 127.6H188" stroke="#e6edf3" stroke-width="3"/><text x="192" y="132.6" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">+29</text><text x="142" y="230" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">waiting</text><circle cx="302" cy="166.0" r="6.5" fill="#facc15" fill-opacity="0.85"/><circle cx="320" cy="166.0" r="6.5" fill="#facc15" fill-opacity="0.85"/><circle cx="302" cy="87.6" r="6.5" fill="#facc15" fill-opacity="0.85"/><circle cx="302" cy="154.8" r="6.5" fill="#facc15" fill-opacity="0.85"/><circle cx="302" cy="126.0" r="6.5" fill="#facc15" fill-opacity="0.85"/><circle cx="284" cy="158.0" r="6.5" fill="#facc15" fill-opacity="0.85"/><circle cx="302" cy="55.6" r="6.5" fill="#facc15" fill-opacity="0.85"/><path d="M256 126.0H348" stroke="#e6edf3" stroke-width="3"/><text x="352" y="131.0" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">+30</text><text x="302" y="230" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">trained</text><text x="20" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">change in the use of control charts (points)</text></svg>
```

The result allows more than one reading. The authors' explanation is a tide: the method was spreading through the country, board papers are public, and waiting hospitals copied their neighbours. The training's own icons appeared in three of the eight hospitals in the waiting group [@schmidtke2024]. The study is also small, and the interval is compatible with a large effect as well as with harm. What it does **not** allow is the claim that the training caused the growth seen in the first evaluation.

For anyone about to redesign a dashboard, a question remains: "if we had done nothing, would this have improved too?" The next lesson, [aula:metricaplataforma], answers that question with sums.

## In the meeting, presenters claim improvement, and nobody challenges it
Kroll and Potts took the next step: they watched recordings of 13 board meetings in hospital trusts that already used the charts well. They compared each claim with the matching chart.

Of 99 claims that could be checked, 71 were supported by the chart and 28 were not. Executive directors made 25 of the unsupported claims, and 20 of those said that something had improved. Among the claims that could not be checked, 19 of 23 were also about improvement. In none of these cases did anyone on the board challenge the claim [@potts2026, p. 9].

And the decisions? In 13 meetings, six were directly linked to a number on the dashboard. All of them asked for further investigation, and all were supported by the chart [@potts2026, p. 9]. Is six a few or a lot? The study does not say, because other decisions were not counted. But the number is a good mirror. Count your own.

::: limite What weighs against this study
One of the authors worked in the training team during the research and collected the data alone. The hospitals were advanced users, and the meetings were public, which may inhibit challenge. A detail of arithmetic: the paper gives the 72% an interval from 62% to 88%. We redid the sum and got 62% to 80%, which is also what you obtain by turning the published interval for the 28% inside out.
:::

## The same green, three chairs
Thursday, 5 pm, nine silent stations. The sheet goes out early tomorrow.

**Dorival, principal,** answers for the rule. He shows the range, writes the three colours, redoes the old months. *What he does not do:* decide alone that the sheet goes out in grey. Nor does he tell Amarília, without Ivanilda knowing, that "operations did not let us know".

**Ivanilda, manager,** answers for the stations and for the people in them. She sends Bráulio, says when she will know, tells what the team needs. *What she does not do:* mend the number for Friday with a good estimate. Nor does she ask Dorival to "wait until Monday" to find the problem.

**Amarília, director,** answers for what is said to the board. She chooses the sheet, takes on the unanswered question, protects those who brought the bad news. *What she does not do:* ask "can we not leave it green, this once?". That sentence, said one time, teaches the whole team not to ring at 5 pm.

The test of the three chairs is the phone call. If the manager is slow to ring, ask what happened the last time somebody rang. The answer tends to be higher up, and [aula:mamensageiro] deals with it.

**One step up.** Whoever chairs the board would look at the contract. It fines Vento Norte when availability falls below 92%, and says nothing about a silent station. As it stands, **losing the signal pays better than showing the failure**. Nobody had to be dishonest for the dashboard to learn to keep quiet. The missing change is one line in the contract: no signal for more than two days counts as stopped.

## AI writes the sentence, and the sum checks the sentence
An assistant is good at turning a table into three sentences for someone who reads standing up. The risk lives in the same sentences: it writes "availability remains stable at 96%" with the confidence of someone who visited the stations.

| Step | The assistant | The program | The person |
|---|---|---|---|
| Find holes | Looks for numbers without a date, an owner or coverage | Counts how many answered | Asks why the others did not |
| Give the colour | Nothing | Applies the rule | Writes the rule and answers for it |
| Write the sentence | Proposes two versions | Compares every number in the sentence with the table | Chooses, cuts the adjective, signs |
| Explain the variation | Lists what changed in the same week | Does the sum of quantity and price | Asks those who work there |

**The check has three steps.** First, the program: every number in the sentence exists in the table, with the same date. Second, the word: "stable", "improved" and "because of" stay only if there is a sum behind them. Third, a person who did not write it reads the sentence and says how many stations it speaks for. If they cannot tell, the coverage is missing.

The last line belongs to the director. When the board asks "where did this come from?", the answer cannot be the name of a tool.

## When whoever controls the dashboard changes what it shows
In June 2020, Brazil's Ministry of Health stopped publishing the cumulative count of Covid-19 cases and deaths as it had been doing. Political parties and the Brazilian Bar Association went to the Supreme Court.

In his opinion on the merits, of March 2021, the rapporteur stated that the abrupt interruption of the collection and publication of epidemiological data, needed to maintain the historical series, offends access to information, the transparency of public administration and the right to health. He voted to oblige the ministry to maintain daily publication, with cumulative numbers, exactly as it did until 4 June 2020. He also voted to prevent the government of the Federal District from adopting a new way of counting cases and deaths [@stf2021, p. 8-9]. Research linked to the Federal University of Pará treated the case as emblematic of the link between the right to information and the right to health [@campos2023, p. 148].

The episode teaches three things to any dashboard. **Removing a number is a decision**, and needs a reason, a date and an author. **The series is worth more than the point**: without the cumulative figures, nobody can compare. **Changing the calculation in the middle of the series is also a way of hiding**, even when the new calculation is defensible. So every change of formula on an executive dashboard ought to appear on the sheet itself, with the old value and the new side by side for a while.

This creates a tension with the first pass, which says to remove whatever does not lead to action. The rule is still good for the meeting. For a public dashboard, or for a number that protects people outside the room, "nobody here acts on this" is no reason to make it disappear. The cooperative took visits off the sheet and kept them in a report that anyone can open. That second half makes a difference.

## Public dashboards and board dashboards fail in similar ways
Damir Ivanković and colleagues assessed 158 Covid-19 dashboards, from 53 countries, in July 2020. A panel of 17 experts judged how many were useful for action. There were 20, or 12.7%. Only 20 dashboards stated both their purpose and their audience. About a quarter did not say where the data came from [@ivankovic2021].

What the best 20 had in common would fit on the Clear Ridge sheet: they know whom they are talking to; they control the quantity of information; they say where the data come from; they link the timeline to the decisions taken; they show what is close to the person; they break down by group; they tell a story [@ivankovic2021]. The judgement comes from experts, and not from those who used the dashboards, as the study itself warns.

Ricardo Matheus, Marijn Janssen and Devender Maheshwari studied two dashboards in Rio de Janeiro, one for traffic and one for buses. They found transparency possible and difficult. The risks they list include bad data, fragmented responsibility for quality and a dashboard that blurs the picture by offering only the view defined by those in power [@matheus2018, p. 6].

## The most beautiful room never worked, and the telex kept the government going
Between 1971 and 1973, Chile tried to build a dashboard for an entire economy. The project was called Synco, known in English as Cybersyn. Salvador Allende's government had nationalised companies and needed to follow them, and it called in the British cybernetician Stafford Beer to design the system. Edén Medina reconstructed the story from documents and interviews.

The design anticipated much of what this lesson recommends. Each factory would have about five critical variables. A program discarded values within the expected range and passed on only what mattered. If a variable left its range, **the warning went first to whoever ran the company**, with a period in which to put it right. Only after that period did the warning move up a level. For Beer, choosing the period well meant choosing the size of each factory's autonomy [@medina2014, p. 141-142].

The famous part is the operations room: seven armchairs in a circle, screens on the walls, large buttons instead of a keyboard. There was a prototype. It never came into use [@medina2014, p. 143-144]. What the government used every day was the part with no beauty at all, the telex network. During the strike of October 1972, about two thousand telexes a day helped to coordinate 200 loyal lorries against 40 thousand striking drivers [@medina2014, p. 147].

The distance between design and practice is the best lesson. One engineer on the project recalls that results went straight to the central control room, without first notifying the factory's managers [@medina2014, p. 146]. The rule that protected autonomy was the first to fall. And a system that spoke of participation was often built without talking to the people who worked the machines [@medina2014, p. 157].

From Synco, take the rule that did not survive: **red warns first whoever can repair it, with an agreed period, and only then the board.** A dashboard that shows everything to the top at the same moment takes away the team's chance to solve it. And it teaches the team to hide.

## Executive systems die slowly, and still pay for a licence
In the companies McClemens studied, the end was rarely a switch-off.

In one, the system was so late that people went back to receiving the numbers by fax. It stayed on, almost forgotten, costing about £20,000 a year in licence fees [@mcclemens2000, p. 208]. In another, the person who looked after the system proposed removing it and spending the money on something else. The answer was that it still felt like something the company ought to have [@mcclemens2000, p. 210]. In a third, the team asked whether each department would pay for its use. Nobody thought it was worth it [@mcclemens2000, p. 210].

Wendy Bussen and Michael Myers followed a similar failure in a large organisation in New Zealand. They compared the case with the lists of success factors in the literature and concluded that the narrow factors explained less than the social, political and economic context, much of which the project team did not control [@bussen1997].

The early sign is the same in McClemens's stories: someone asks for "the number" by message, because the one on the dashboard does not arrive in time. When this happens to yours, the dashboard is already over. It only remains to say so.

## Do dashboards make money? An answer that shrank when it was revised
Ron Berman and Ayelet Israeli studied online shops that began to use a descriptive dashboard. The working version, from 2020, found a rise of 13% to 20% in average weekly revenue, with more than a thousand shops [@berman2020, p. 5]. The version published in 2022, with more than 1,500 shops and another method, found 4% to 10% [@berman2022].

The two versions agree on what matters most here. Only those who **used** the dashboard gained; those who merely installed it did not. The gain did not come from changing prices or advertising. It came alongside other tools that the shop adopted, and the dashboard served to find out which of them worked [@berman2022]. In the working version, the gain appeared in small shops, and not in large ones [@berman2020, p. 5].

::: limite Why this still does not prove that your dashboard pays for itself
The shops were not allocated at random. Those who decide to adopt a dashboard may be more willing to improve. The authors use methods to reduce this problem, and recognise that not everything can be read as cause [@berman2020, p. 4]. These are online shops, where the decision and the result live in the same system. In a cooperative, between the red and the good milk there is a dirt road.
:::

The fall from 13-20% to 4-10% does not discredit the study. It shows peer review at work. Take the habit to the dashboard: a large effect in the first sum deserves a second one, with another method.

## Who pays for the dashboard
The sheet costs time to people who are not in the room. Someone measures the temperature of the tank, types it in, checks it, explains it. In McClemens's stories, one person was employed almost full time to keep the system up to date, and the numbers still arrived a week late [@mcclemens2000, p. 211].

The cost that is hardest to see is power. In Pakistan, red became a verbal reprimand for doctors. Attendance rose. The study does not ask whether those clinics lacked transport, medicine or safety. A dashboard gives those above a quick way to press those below, and does not give the opposite path.

One corrective fits on a single row. For each number demanded of a team, the sheet shows **what that team asked the board for and how many days it has been waiting**. From that day on, the board can turn red as well.

# agora
## Exercises, from reading the sheet to the proof
::: exercicio The sentence that fits on a phone
The sheet says: "Waiting time for an appointment: 34 days. Limit: 30. Owner: Otávio". Otávio needs the board to release two of a doctor's afternoons by Friday. There are 210 people waiting. Write up to three sentences for someone who will read standing up.
:::

::: solucao
"Waiting time for an appointment: 34 days, for a limit of 30. There are 210 people in the queue. Otávio asks, by Friday, for two of the doctor's afternoons a week to get back to 30."

Check four things: the fact with its limit, who is affected, the request with a person and a date, and what is expected to be achieved. The last part is the one most often missing. If Otávio cannot say how much the two afternoons will yield, the honest sentence is "I do not yet know how long it will take to get back to 30; I will bring the sum on Wednesday".
:::

::: exercicio How many reds are real?
A dashboard has 20 numbers. In an ordinary week, 2 have a real problem. The limit flags 80% of real problems and also 10% of the numbers with no problem. How many reds appear, on average? What fraction is true? What happens if the limit is tightened and begins to flag 95% of the real ones and 30% of those with no problem?
:::

::: solucao
In the first case, $2 \times 0.8 = 1.6$ true and $18 \times 0.1 = 1.8$ false. That is 3.4 reds, and 47% are real.

In the second, $1.9$ true and $5.4$ false. That is 7.3 reds, and 26% are real. The dashboard now misses fewer problems and raises three times as many false flags. If the meeting decides only three items, the gain on paper becomes a loss in the room: the chance that the two real problems are among the three discussed now depends on choice, and not on the dashboard. This is the situation in which people learn to respond to only some of the alarms.
:::

::: exercicio What an average allows you to hide
A chain has 12 shops. The dashboard shows "average satisfaction: 88 out of 100". What is the lowest score a shop can have? And if the dashboard also says that the second worst has 80?
:::

::: solucao
By the theorem, the lowest is at least $12 \times 88 - 11 \times 100 = -44$, which does not exist on the scale. The limit, then, is zero: the average guarantees nothing about the worst shop.

With the second worst at 80, the other 11 have at least 80 and at most 100. The most they can add up to is $80 + 10 \times 100 = 1,080$. The total is $1,056$. The sum gives $-24$, and the worst can still be zero. Knowing the second worst hardly helps. What helps is showing the worst.
:::

::: exercicio What price is the limit hiding?
In the formula for the limit, use good weeks around 2.5, bad weeks around 4.0, a wobble of 0.5, a chance of a problem of 0.2 and a cost of acting of 5 thousand. The board insists on acting from 3.5%. What loss avoided $b$ is it assuming? What would you say to it?
:::

::: solucao
The halfway point is $3.25$, and $\sigma^2/(\mu_1-\mu_0) = 0.25/1.5 = 1/6$. The equation is $3.5 = 3.25 + \frac{1}{6}\ln R$, with $R = \frac{0.8 \times 5}{0.2\,(b-5)} = \frac{20}{b-5}$. So $\ln R = 1.5$ and $R = 4.48$. That gives $b - 5 = 4.46$, and $b$ is close to 9.5 thousand.

The sentence for the board: "with 3.5%, we are saying that a week of warm tanks costs less than 10 thousand. Does anyone here believe that?" If the answer is no, the limit comes down. If it is yes, the limit is right and the conversation is over. Either way, the discussion has left the round number and moved to what is lost.
:::

::: exercicio Prove the effect of asking for more numbers
A group decides at most $m$ items per meeting. There are $k$ numbers on the sheet, and each one leaves its limit with probability $q$, where $0 < q < 1$. Show that the chance of there being more exceptions than decisions increases when a number is added, whatever the dependence between the numbers. Then say in what case it does not increase.
:::

::: solucao
Let $X_k$ be the count of exceptions among the first $k$ numbers and $B$ the indicator that the new number left its limit. Then $X_{k+1} = X_k + B \ge X_k$. The event $X_k > m$ is contained in $X_{k+1} > m$, and so $\Pr[X_{k+1} > m] \ge \Pr[X_k > m]$. Independence was not used.

The difference between the two is $\Pr[X_k = m,\ B = 1]$. It is zero when the new number never leaves its limit in the weeks when the meeting is already full. This happens, for example, if it is only ever red together with another that already counts and the group treats the two as one item. It also happens if $k < m$, because there is still room. The question asks for "increases"; what is proved is "does not decrease", and equality has these cases.
:::

::: exercicio What colour is this nursery?
A network has 40 nurseries. The agreed minimum is 85% attendance. This week, 36 sent their data, with an average of 91%. Treat the nurseries as the same size. (a) Calculate the range and the colour. (b) How many would have to report, with the same average, for the colour to be green? (c) The four missing are on the same avenue, which is being dug up. What do you write on the sheet?
:::

::: solucao
(a) Coverage is $36/40 = 0.9$. The worst case is $0.9 \times 91 = 81.9\%$, and the best, $91.9\%$. The minimum of 85% sits in the middle: grey. (b) It takes $c \ge 0.85/0.91 = 0.934$, or 37.4 nurseries. That is 38. (c) "Attendance between 81.9% and 91.9%, for a minimum of 85%. Four nurseries are missing, all on the avenue being dug up. It may be worse than the average. The coordinator phones them by Thursday."

**Marking, from 0 to 5.** Right range (1). Right colour (1). Rounds 37.4 up (1). Notices that the gap has an address (1). Gives a person and a date (1).
:::

## A qualifying case: the green sheet at St Edwiges hospital
The hospital and all the numbers are invented. The board meets once a month. You have been asked to say whether the current dashboard serves, on one page, with a recommendation.

**Facts.**
1. The dashboard has 26 numbers. Over the last twelve months, 2 or 3 were red at each meeting.
2. Patient satisfaction stands at 91%, for a minimum of 90%, and has been green for fourteen months.
3. Written complaints rose from 40 to 95 a month over the same period. They are not on the dashboard. The complaints office warned the board by email twice.
4. The satisfaction survey is answered by 11% of the people treated. It was 28% two years ago.
5. Waiting time in the emergency department was red in five of the twelve months. In all five, there was pressure. In four, it improved the following month.
6. The clinical director says that the dashboard "has never failed us". The finance director wants to add twelve numbers for an audit.
7. In twelve sets of minutes, there are eleven decisions. Three mention a number on the dashboard. One of those is "monitor closely".
8. Nursing staff asked, seven months ago, for a second monitor in triage. The request does not appear in any minutes.

::: solucao A defensible answer, and where another good answer would disagree
**Recommendation.** Keep the dashboard for one more cycle and change three things at the very next meeting: include complaints, with one example read aloud; show the response rate beside satisfaction; open the sheet with the list of pending decisions and requests. Do not add the twelve numbers; serve the audit with a separate report.

**Why.** Fact 4 takes away the support for fact 2. With 11% responding, 91% describes those who responded. You cannot say that satisfaction fell, and you cannot say that it held either. Fact 3 points the opposite way and is the only sign that comes from people who took the trouble to write. The Stafford case shows the cost of treating this as noise.

Fact 5 looks like proof that pressure works. Without a comparison, it is what you expect of a number that wobbles: after a bad month, the next is usually better. Four out of five is compatible with pressure that works and with pressure that is useless. A chart of the twelve months, with the usual wobble, separates the two better.

Fact 7 is the strongest against the current dashboard. Twenty-six numbers and twelve meetings produced two decisions that name an action. Fact 8 shows that the dashboard carries demands in one direction only.

**Where a good answer may disagree.** Someone may recommend rebuilding the dashboard from scratch, arguing that mending it preserves the undeserved trust of fact 6. That is defensible if it comes with a plan for the two months with no sheet. Someone may defend the twelve audit numbers, if there is a legal duty to take them to the board. In that case, the answer has to say where they go without competing for the twenty minutes.

**What is still unknown.** Who answered the survey and who stopped answering; what the 95 complaints are about; the volume of patients, because 95 in a hospital that has doubled in size is another story; who wrote the word "monitor".
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Use of the facts | Repeats the list | Links 2, 3 and 4 | Links 2, 3 and 4 and says what still cannot be concluded |
| Cause | "The pressure worked" | Remembers that a comparison is missing | Explains regression to the mean and proposes how to check |
| Recommendation | "Improve the dashboard" | Changes with a person and a date | Changes, what not to do and when to review |
| People | Do not appear | Mentions patients | Mentions patients and those who ask and are not heard |
| Uncertainty | Total certainty | "Data are missing" | Says which data would change the recommendation |

## A small piece of research you can carry out
**Question.** After a board begins to open its meeting with the exceptions, with a written request, does the fraction of items that end in a decision increase?

**Method.** Use minutes or recordings of six meetings before and six after the change, in at least two boards. One of them starts two months after the other, in an order drawn at random. Define "decision" before reading: a verb of action, a person and a date. Two people classify each item without knowing whether the meeting is from before or after. Measure the agreement between them.

**Data.** Item, minutes, colour, decision or not, who proposed it, whether anyone challenged. Ask for permission and do not record names in the analysis spreadsheet.

**Threats to validity.** Twelve meetings per board give little certainty. People who know they are observed change. The change usually comes together with a new manager or a crisis. "More decisions" may mean smaller decisions: record their size.

**What would change the conclusion.** If the board that is still waiting improves at the same pace as the other, the cause is something else. That is what happened in the English hospitals.

# lembrar
## What is firm and what is still a bet
**Firm.** The attention of those who decide is the scarce resource, and the sheet competes for it. Averages hide bad cases to an extent that can be calculated. A number that wobbles turns red for no reason and improves with no remedy. Alarms that lie teach people not to respond. Highlighting a problem for someone with the power to act can change what happens far away; Pakistan and Chile show this with experimental designs, under rather particular conditions.

**Likely.** Showing less, more clearly, helps more than reminding people to open it. A plan written beforehand helps people act, with the caveat that the evidence is about individuals.

**A bet.** That an executive dashboard improves a company's results. The most favourable study is about online shops and was not randomised. The Brazilian study of large companies did not find the link. Anyone selling dashboards as certain profit is ahead of the evidence.

## Three discussions that continue
**Colour or a chart over time?** Those who defend control charts show that colour hides improvement and decline. Among the people interviewed by Kroll and Potts, some found colour more accessible, and one thought their hospital had overdone the charts. Another worry was that looking at the trend might make someone forget a target missed for months [@potts2026, p. 8]. Both questions are legitimate: "has it changed?" and "is it good enough?". The sheet can answer both, in separate columns.

**Does comparing with others help?** In Chile, the comparison with a similar court did not outdo the simple dashboard and concentrated attention on the numbers that the window highlighted [@carrillo2026, p. 23]. The banking rule does not ask for comparison between departments. If you compare, choose groups that are truly alike and publish the criterion.

**Who should read the dashboard?** One of the developers McClemens interviewed said that, if he started again, he would build the system for middle managers, and only later for the top [@mcclemens2000, p. 210]. The idea goes against the name of this lesson. It may be that the best executive dashboard is the dashboard of those who operate, with the board invited to look.

## Open questions and how to investigate each one
**Does the dashboard change the decision or only accompany it?** Riley and colleagues ask for research on how long the effect of the training lasts, and Schmidtke and colleagues say that the use of charts still has to be linked to the quality and safety of care [@riley2021, p. 252; @schmidtke2024]. *Method:* random allocation of the date on which each unit receives the new dashboard, with the decisions read by people who do not know the date. *Data:* minutes, time to action, outcome for the people served. *Threat:* contagion between units, which has already spoiled one experiment. *Would change the conclusion:* an effect on decisions with no effect on outcomes.

**How long does the gain from simplifying last?** The paper on Chile proposes investigating persistence and the use of artificial intelligence to build dashboards [@carrillo2026, p. 24]. *Method:* follow the courts for two years. *Threat:* the Chilean judiciary redesigned the platform after the experiment, and the comparison group came to an end.

**How can the sheet be evaluated without waiting a year?** Marco Tulio Nogueira Silva proposed, in a master's dissertation at the Federal University of Minas Gerais, a checklist for visualisation in executive systems and applied it with users of two commercial products [@silva2011]. A checklist finds defects on the screen. *Still unknown:* whether the score on that list predicts better decisions. *Method:* give the same situation on two sheets, one with a high score and one with a low score, and measure accuracy and time. *Threat:* deciding in a test is different from deciding with real money.

## A week to give five numbers a passport
The times are the lesson's estimate and add up to four hours and twenty minutes.

| Day | What to do | Minutes |
|---|---|---|
| Monday | Choose the five numbers that appear most in the minutes | 30 |
| Monday | Write, for each, how many it comes from and how many it should come from | 40 |
| Tuesday | Work out the range and the colour of each with the worst-case rule | 40 |
| Tuesday | Ring the owner of every number that changed colour, **before** showing anyone | 50 |
| Wednesday | Agree who may change the rule and how many days grey lasts | 30 |
| Thursday | Separate calculated cause and coincidence in the month's largest variation | 40 |
| Friday | Tell the board what changed on the sheet, with the old value beside it | 30 |

Tuesday's call is the step that decides whether there will be a second week. Someone who finds out in the meeting that their green has turned grey does not send the next incomplete number. They send one that is too complete.

## A sheet for Monday
1. Take the current dashboard and the last three sets of minutes. Cross out every number that appears in no decision. Do not delete it yet: ask whom it protects.
2. For each number left, write what it costs to act and what it costs not to act. If the limit does not match, mark it for review.
3. Put beside each average the worst case and how many are outside.
4. Replace the point with the line of the last twenty weeks, even a small one.
5. Write the action as "if, then", with the person who releases the resource.
6. Add a block: earlier decisions, with what came of them, and requests waiting for the board, with the days of waiting.
7. Agree that each week a different person has the role of challenging one claim of improvement.
8. Set the date on which the whole sheet will be reviewed. The script for that meeting is in [aula:revisarmetrica].

**When not to use an executive dashboard.** When the decision happens only once, write a one-page memo. When the answer has to come in minutes, use an alert. When the group does not yet agree on what it wants, talk first: the sheet will give a disagreement the look of agreement. And when people are afraid to show a bad number, begin with [aula:medonumero]. No sheet design solves that.
