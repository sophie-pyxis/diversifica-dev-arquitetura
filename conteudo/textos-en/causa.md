# ideia
## To cause is to change what would have happened
The first pass left you with three questions: what explains both, who was left out of the data and whether the group was picked for being extreme. They look like three tricks. They are three faces of a single idea, and it begins by saying what "cause" means.

Think of Renata, one of the 25 people at the wholesaler who took the course and were promoted. Did the course cause her promotion? To answer, you would need to know what would have happened **to the same Renata**, in the same year, had she not taken the course. If she would have been promoted anyway, the course changed nothing. If not, it did.

::: definicao Causal effect
For a person, a shop or a city, the **effect** of an action on a result is the difference between what happens **with** the action and what would happen **without** it, with everything else at the same starting point. The second term is called the **counterfactual**: the result of the path not taken.
:::

Notice what is missing. One of the two paths is never seen. Paul Holland named this the **fundamental problem of causal inference**: it is impossible to observe both results on the same unit [@holland1986, p. 947]. No database solves it, however large. The second Renata is not in another table. She does not exist.

Every serious technique about causes is an attempt to arrange an **honest stand-in** for the missing Renata: a group that shows, on average, what would have happened. The question that runs through this lesson is: **who is playing the part of the path not taken, and do they deserve the part?**

## The difference you see is effect plus starting point
Go back to Patrícia's two bars: 50% and 20%. The stand-in chosen there was "people who did not take the course". Do they deserve the part? The sum tells you how far off they are.

$$ \underbrace{50 - 20}_{\text{what you see}} \;=\; \text{effect of the course on those who took it} \;+\; \text{difference in starting point} $$

The second term is the distance that would exist between the two groups **even with no course at all**. The sheet lets you estimate it. Of those who took it, 80% had a high rating. Of those who did not, 20%. If each group were promoted at the rates of those who did not take it, 60% with a high rating and 10% with a low one, the first would have $0.8 \times 60 + 0.2 \times 10 = 50\%$ and the second $0.2 \times 60 + 0.8 \times 10 = 20\%$. The difference in starting point is 30 points. It is the whole difference. For the course, zero is left.

The equality always holds, and the part called "Line by line" proves it. It explains why more data does not help. With 150 thousand people in place of 150, the difference in starting point would still be there, measured far more precisely.

## Three doors through which the mistake comes in
Correlation, survivors and the return to the average are taught as separate subjects. The equality above joins them. In all three, the comparison was built through a **door** that let different people through.

| Door | Who gets through | The question that reveals it | At the wholesaler |
|---|---|---|---|
| The way in | Those already doing well receive the action | "How does someone get into this group?" | Managers nominate people close to promotion |
| The way out | Only those who stayed are measured | "Who was here and no longer is?" | The 4.6 score comes from 5 of the 12 enrolled |
| The result itself | The group was picked for an extreme value | "Was this group picked because of the number I am now comparing?" | The ten worst shops of the month receive a visit |

```svg alt="Three doors: through the way in, only people already doing well pass; through the way out, some people leave without being counted; through the result, only those with the worst number pass" legenda="At each door, see who gets through and who is left outside. The mistake is to compare the two sides as if they were alike."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><rect x="8" y="8" width="384" height="118" rx="12" fill="#17202c"/><text x="22" y="32" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">1. Way in</text><text x="380" y="32" font-size="15" text-anchor="end" fill="#a9b7c6">only strong starters get in</text><rect x="177" y="44" width="46" height="74" rx="4" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><circle cx="214" cy="84" r="3.5" fill="#6aaeff"/><g transform="translate(50 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(86 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(122 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(258 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(294 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(330 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M160 84H244"/></circle><rect x="8" y="134" width="384" height="118" rx="12" fill="#17202c"/><text x="22" y="158" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Way out</text><text x="380" y="158" font-size="15" text-anchor="end" fill="#a9b7c6">those who left are not counted</text><rect x="177" y="170" width="46" height="74" rx="4" fill="#0f1419" stroke="#facc15" stroke-width="3"/><circle cx="214" cy="210" r="3.5" fill="#facc15"/><g transform="translate(50 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(86 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(122 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(258 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(294 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(330 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><path d="M150 234H236" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M246 234l-11 -6v12z" fill="#fb8b8b"/><rect x="8" y="260" width="384" height="118" rx="12" fill="#17202c"/><text x="22" y="284" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">3. The result</text><text x="380" y="284" font-size="15" text-anchor="end" fill="#a9b7c6">only the lowest get in</text><rect x="177" y="296" width="46" height="74" rx="4" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><circle cx="214" cy="336" r="3.5" fill="#c084fc"/><rect x="38" y="318" width="22" height="44" rx="3" fill="#6aaeff"/><rect x="74" y="326" width="22" height="36" rx="3" fill="#6aaeff"/><rect x="110" y="334" width="22" height="28" rx="3" fill="#6aaeff"/><rect x="248" y="352" width="22" height="10" rx="3" fill="#fb8b8b"/><rect x="284" y="354" width="22" height="8" rx="3" fill="#fb8b8b"/><rect x="320" y="350" width="22" height="12" rx="3" fill="#fb8b8b"/></svg>
```

The first door is the **common cause**, or confounding: something earlier pushes both the action and the result. The second is **survivorship bias**. The third is **regression to the mean**. The names help you search. The question helps you catch the mistake in the meeting.

There is a fourth situation that is not a door: the arrow the other way round. Perhaps the promotion comes first, and the course is the prize for those who moved up. Checking the dates settles it. It is the cheapest check of all, and the most forgotten.

## Predicting and acting are different questions
The cockerel is excellent for predicting the sun. Much of what people do with data is of this kind and needs no cause. If you want to know how many people to put on the tills tomorrow, you can use any signal that follows the footfall, without asking why.

Everything changes when the question has a verb of action: expand, cut, visit, forbid. Judea Pearl separates the two worlds with one mark. Questions of association are answered by looking at the data as they are. Questions of cause ask what would happen if conditions **changed**, and that is not written in any table of frequencies. It has to come from an assumption about how the world works [@pearl2009, p. 99].

One consequence makes analysts uncomfortable: **there is no causal conclusion without a causal assumption**. People who present one and say "this is only what the data show" have hidden the assumption, sometimes from themselves. Saying which one it was is already half the work.

## Three centuries from "always together" to "what if not"
This lesson's definition is newer than it looks. In the eighteenth century, David Hume thought of cause as constant company: one thing comes close to another, before it, and the two always appear together. For him, nobody **sees** a cause produce an effect. They see a sequence that repeats. The cockerel passes Hume's three tests with room to spare.

In 1843, John Stuart Mill took a decisive step. Observing, he wrote, shows what comes together and what comes after. To prove the cause, you must reverse the process and **produce** the effect with your own hands. Holland, who rereads them both, points to what was missing in Hume: the idea that the action could have been another, and that the effect is precisely the difference [@holland1986, p. 950].

The idea of writing down several possible results for the same unit, one for each treatment, appeared in agricultural research. The earliest explicit reference that Holland found is a talk by Jerzy Neyman in 1935, about the yield that **each** plot would give with **each** variety [@holland1986, p. 953-954]. A plot can receive only one. The other harvests stay on paper.

It is worth remembering this origin when someone treats the subject as a novelty from technology. The method was born among people who had to decide what to plant, with few plots, a lot of wind and no second chance in the same year. It is a situation much like Patrícia's.

## Two traditions, and a disagreement about what can be a cause
Two ways of writing this idea dominate research. The tradition of Donald Rubin and Paul Holland starts from each unit's two paths, as you saw with Renata. Pearl's starts from a drawing of arrows that says what influences what. Pedro Teixeira, in a dissertation at Fundação Getulio Vargas, compared the assumptions of both and showed where they part and where they complete each other [@teixeira2020]. For a meeting, they ask for the same thing in different languages. One says "show me your stand-in". The other says "show me your drawing". How the drawing decides whether a number should be split by group is in [aula:lermetrica], and is not repeated here.

The disagreement that matters is another one. Holland defends a motto he coined with Rubin: no causation without **manipulation**. Only something that could, in principle, have been different for the same unit can be a cause. The schooling a person receives can be a cause of a test score. Their race or gender, he says, cannot [@holland1986, p. 946, 959].

Read that with care, because it has been used to silence questions. The rule does not say that discrimination does not exist. It says that the question must be asked about something that somebody does. "Does being a woman cause a lower salary?" is badly put. "Do assessors give a lower mark to the same CV when the name is a woman's?" is a perfect causal question: the name on the page can be swapped. The second version has another virtue. It places the cause in **the person who assesses**, and not in the person assessed.

# imagine
## Where the cockerel is right and where he misleads
**Where he is right.** Order in time is not enough. The crowing comes before the sun every day, without fail, and does not bring it about. And the test that knocks the idea down is an intervention: shut the cockerel in and see whether the day breaks. Nobody needed statistics. They needed to change one thing and leave the rest alone.

**Where he misleads.** In the farmyard, we know the answer before we start. We know the astronomy, and the story makes us laugh. At the wholesaler, nobody knows whether the course is the cockerel or the sun. The joke suggests that confusing cause with company is something absent-minded people do. The one who went wrong in the story of the course was a serious professional, with a correct number in her hand.

**What he hides.** The cockerel gains nothing from the confusion. People do. Those who sell the course prefer one reading, and those who want to cut the budget prefer another. Always ask who would like the arrow to exist, and put the question to yourself as well.

# preveja
## When a good result is common, anything seems to work
Imagine a hundred people with a pain that goes away by itself in three cases out of four. Eighty drink a herbal tea, and sixty get better. Twenty do not, and fifteen get better. Does the tea work?

Most people say yes, because they see sixty improvements after the tea. The rates are equal: 60 in 80 is 75%, and so is 15 in 20. Helena Matute and colleagues reviewed twenty years of experiments on this **illusion of causality**. Two conditions feed it. The first is a **frequent** result: when it occurs 75% of the time, the illusion is much stronger than when it occurs 25% of the time, even with no effect at all. The second is a frequent action, because it multiplies the coincidences [@matute2015].

Bring that into the company. Targets are met in most months. Projects usually finish. Customers, on the whole, renew. Anything done before that will seem to have worked, and will seem so even more if it is always done. That is why nobody manages to end the Monday meeting: it came before almost every good result of the year.

## Offering money does not cure it, showing how cures it a little
Could it be a lack of attention? Aranzazu Vinas, Fernando Blanco and Helena Matute tested that. In two experiments, they paid people for accurate judgements. It made no difference. In the third, instead of paying, they explained what to do: compare what happens **with** and **without** the cause. The illusion shrank [@vinas2025].

The finding is a comfort and a guide. People who confuse cause with company are not lazy. They lack a procedure. "Pay attention" does not help. "Where is the row for those who did not do it?" does. The effect of the instruction was small, and the study used a fictitious medical treatment on a screen, with a plain result. A real meeting is noisier.

## The sentence gets stronger with each mouth
We predict that when a news story exaggerates, the person who wrote the story is to blame. Petroc Sumner and colleagues followed the chain. They compared 462 press releases from British universities with the original articles and with 668 news stories. A third of the releases claimed a cause more strongly than the article did. When the release exaggerated, 81% of the stories exaggerated too. When it did not, 18% [@sumner2014]. The exaggeration was already leaving the university. The study is itself observational, and its authors speak of an association.

At the other end of the chain, Noah Haber and colleagues examined the 50 health articles most shared on social media in 2015 and the news about them. A third of the articles and almost half of the news stories used language too strong for what the method allowed. And 58% of the stories got the question, the result or the population of the study wrong [@haber2018].

The chain exists inside a company. The analyst writes "is associated with". The manager sums up "is related to". The slide says "increases". The board repeats "increased 2.5 times". Nobody lied, and each person cut one word. Patrícia's newsletter is the last mouth.

::: experimento Follow a sentence through your company
Choose a claim from the last quarterly report with "generated", "increased" or "thanks to". Go back to the document it came from, and then to the one before. At each stage, copy the verb. Mark the point where it gained strength. Then ask the question that decides whether it was serious: would the decision taken with the strong sentence be different with the weak one? If the answer is no, correct the text and move on. If it is yes, you have found a decision that needs to be reviewed.
:::

## We predict that controlling for a lot solves it
"But we adjusted for age, job, area and years of service." The sentence is reassuring. How close to the truth do you get by adjusting very well?

The cleanest answer came from advertising, because there it is possible to know the truth and the guess at the same time. Brett Gordon, Robert Moakler and Florian Zettelmeyer took 663 randomised experiments run on Facebook. They pretended that the randomisation did not exist. They tried to recover the effect with modern methods of adjustment and **more than five thousand characteristics** of each user. For results at the top of the funnel, such as visiting a page, the randomised experiments showed a median increase of 29%. The better of the two methods estimated 83%. The other, 173% [@gordon2022].

Neither the wholesaler nor your company will have five thousand variables. What was missing there was not quantity. It was the very information that the advertising auction used to choose whom to show the ad to. At the wholesaler, it is what managers knew when they nominated people and never wrote down. Adjustment only removes a door that somebody recorded.

Do not conclude that adjusting is useless. The result holds for digital ads, where the effect is small and the choosing is fierce. In other cases, a good design without randomisation comes close, and the next part brings one.

# rodar
## The same programme, measured in two ways
Patrícia's case is invented. This one is not, and it has the same shape. Damon Jones, David Molitor and Julian Reif created a broad wellness programme, with cash incentives, for a large employer in Illinois with more than 12 thousand people. A random draw decided who **could** take part. More than half of those drawn joined.

First, they looked the way almost every company report looks: those who took part against those who did not. Participants spent less on health care and had better habits. A handsome slide. But that was already true **in the year before the programme**. Healthier people sign up for health programmes.

Then they compared those drawn with those not drawn. In one year, there was no effect that could be claimed on spending, habits, productivity or reported health. And the precision was good enough to say more: the study's interval rules out 83% of earlier published estimates on spending and absence [@jones2018].

Zirui Song and Katherine Baicker ran another test in a warehouse retail chain, with almost 33 thousand people at 160 sites. Twenty sites were drawn to receive the programme. After 18 months, people at those sites **reported** more exercise, 69.8% against 61.9%, and more care with their weight. In clinical measures, spending, absence and performance, there was nothing that stood out from chance [@song2019].

Read both studies with the same fairness that Anselmo showed. They do not show that looking after your health is useless. They show that those programmes, over that period, did not do what the slide promised. And there is an uncomfortable detail, raised by the first authors. Even without improving anyone, the programme can make money for the company, if it attracts and keeps healthier people. A cause that nobody would advertise.

## When the city draws the lots for you
Drawing lots is not always possible. Sometimes the world hands out the action in a way that has nothing to do with who receives it. That is called a **natural experiment**.

The most famous is more than 150 years old. In London, many believed that cholera came from bad air. The doctor John Snow suspected the water. Two companies supplied the same streets, sometimes neighbouring houses. In 1852 one of them, Lambeth, moved its intake to a cleaner stretch of the Thames. The other, Southwark and Vauxhall, went on drawing water close to the sewage. Then came the epidemic of 1853 and 1854.

| Water in the house | Houses | Deaths from cholera | Deaths per 10,000 houses |
|---|---|---|---|
| Southwark and Vauxhall | 40,046 | 1,263 | 315 |
| Lambeth | 26,107 | 98 | 37 |
| Rest of London | 256,423 | 1,422 | 59 |

A difference of more than eight times [@freedman2002, p. 5]. What convinces is not the size alone. It is the **door**. Rich and poor, large houses and small, received water from both companies, and hardly anyone chose with cholera in mind. David Freedman, a statistician who spent his career distrusting models, concludes that conviction came from the design of the study and the size of the effect, and not from the sophistication of the technique [@freedman2002, p. 5].

```svg alt="Two water companies serve the same streets: one draws clean water and has 37 deaths per ten thousand houses; the other draws near the sewage and has 315" legenda="Look at the houses first: they are neighbours and alike. The only difference is the pipe. The bars share the same scale."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M24 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="39" y="38" width="12" height="18" fill="#6aaeff"/><path d="M45 56V92" stroke="#6aaeff" stroke-width="4"/><path d="M86 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="101" y="38" width="12" height="18" fill="#c98a5e"/><path d="M107 56V112" stroke="#c98a5e" stroke-width="4"/><path d="M148 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="163" y="38" width="12" height="18" fill="#6aaeff"/><path d="M169 56V92" stroke="#6aaeff" stroke-width="4"/><path d="M210 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="225" y="38" width="12" height="18" fill="#c98a5e"/><path d="M231 56V112" stroke="#c98a5e" stroke-width="4"/><path d="M272 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="287" y="38" width="12" height="18" fill="#6aaeff"/><path d="M293 56V92" stroke="#6aaeff" stroke-width="4"/><path d="M334 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="349" y="38" width="12" height="18" fill="#c98a5e"/><path d="M355 56V112" stroke="#c98a5e" stroke-width="4"/><path d="M20 92H350" stroke="#6aaeff" stroke-width="6"/><path d="M50 112H384" stroke="#c98a5e" stroke-width="6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M20 92H350"/></circle><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="4s" repeatCount="indefinite" path="M50 112H384"/></circle><text x="200" y="146" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">same streets, two pipes</text><text x="20" y="182" font-size="15" text-anchor="start" fill="#6aaeff">Lambeth: cleaner water</text><rect x="20" y="192" width="35" height="26" rx="4" fill="#6aaeff"/><text x="64" y="211" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">37</text><text x="20" y="246" font-size="15" text-anchor="start" fill="#c98a5e">Southwark: near the sewage</text><rect x="20" y="256" width="299" height="26" rx="4" fill="#c98a5e"/><text x="328" y="275" font-size="17" text-anchor="start" fill="#c98a5e" font-weight="700">315</text><text x="200" y="314" font-size="15" text-anchor="middle" fill="#a9b7c6">deaths per 10,000 houses</text></svg>
```

When you look for a natural experiment in your company, look for an arbitrary line: the branch that received the system first because the engineer lived nearby, the cut-off by joining date, the queue that ended at a round number. Then be suspicious. Whoever drew the line may have known something.

## The draw that Brazil held in front of the cameras
In 2003 the federal government began to draw municipalities at random to audit how they used public money. The draw was held alongside the national lottery, with the press and political parties invited to watch [@ferraz2008, p. 707]. The idea was to be fair and transparent. As a bonus, it created one of the best sources of causal knowledge about politics in the country.

Claudio Ferraz and Frederico Finan asked whether publicising corruption changes votes. Comparing towns with and without a scandal would not do: they differ in press, income, history. The authors compared towns where the **same level** of corruption was found, and where the audit came out **before** the 2004 election in some and **after** it in others. The order came from the draw. With two irregularities found, publication before the vote reduced the chance of re-election by seven points, or 17%. Where there was a local radio station, the fall was eleven points [@ferraz2008, p. 705].

Keep that manoeuvre, because it fits the wholesaler. The draw did not decide **who** would be audited for ever. It decided **when**. It is what Patrícia proposed for the 60 nominees: everyone does it, half of them wait. A waiting list drawn by lot is the most acceptable experiment there is in a company, because nobody goes without.

Someone has already done this with a leadership course. Martin Grill, in Sweden, randomised managers in local government: 30 received the training, 29 waited. The survey was answered by the 439 people in their teams, four times in 18 months, and not by the managers. The way of giving feedback on work improved more in the teams of those who took the course [@grill2025]. The number of managers is almost the same as Patrícia's. The difference lies in **what** was measured: a behaviour that the course taught, seen by people who live with it, and not promotion, which depends on vacancies, budget and luck. It is a single study, with few managers, and the measure is one of perception. It is worth having as a model of design, and not as a verdict.

## Paying to bring in people who were already coming
A common interview question is whether to invest in a channel because the people who come through it buy more. eBay was able to answer. People who clicked on search ads bought a lot, and the usual sum showed an excellent return. Thomas Blake, Chris Nosko and Steven Tadelis went to check with a series of large-scale field experiments.

The return they measured was a fraction of what the usual sum gave. For ads tied to the company's own name, there was no measurable benefit in the short term: people searching for "eBay" would have got there anyway. For the others, the ads influenced people who were new or bought little. But most of the spending went on people who already bought often, and the average return was **negative** [@blake2014].

It is the way in, in its pure form. The click did not bring the person. The wish to buy brought both the click **and** the purchase. To find out, someone had to experiment. It is nearly always possible to switch something off for two weeks in a few cities, and the request usually sounds absurd until it has been made once.

## When the queue runs out, the comparison begins
Pronatec, a Brazilian federal programme of vocational courses, served millions of people. They were not chosen at random. Comparing those who took it with those who never applied would repeat the mistake of the two bars. Thiago Rosa, in a thesis at the University of Brasília, found an arbitrary line in the bureaucracy itself.

Among the people who applied and did not get in, there were two kinds. About 591 thousand **did not turn up** to confirm. Another 155 thousand wanted to get in and were left out through lack of places, a cancelled class or missing papers [@rosa2021, p. 59]. The first group is a terrible stand-in: giving up says something about each person's life and wishes. The second is far better, because they tried to get in and were stopped by something outside their control. Comparing with that group, and with official records of formal employment, the thesis finds odds of employment between 16% and 20% higher in most of the following seven years [@rosa2021].

Two other results of the work deserve a frame. Where many people graduated in the same labour market, everyone's chances of employment fell in the short term. The effect of a course on one person is not the effect of training the whole town. And the group stopped for missing papers may not be quite so detached from its own exclusion. That second caveat is ours.

## A cut-off makes neighbours almost equal
There is one last way to find an honest stand-in, and companies are full of it. Whenever a rule says "from this number upwards, you receive it", those who are slightly below and slightly above the line are almost alike, and only one side received it. It is called **regression discontinuity**. Compare the neighbours of the line, and not the two whole sides.

The same thesis by Rosa brings a case. A federal internet programme set the capacity to be installed in each municipality by population bands, with cut-offs at 20 thousand, 40 thousand and 60 thousand inhabitants. A town of 19,900 and one of 20,100 are twins in almost everything, except for the cable they received. The author compared votes near the cut-offs and found no relationship between internet speed and election results [@rosa2021].

The method has three weak points, and all three can be found in a company. Someone can **push** cases over the line, like the salesperson who rounds up a score to earn the bonus. Look for a suspicious pile immediately above the cut-off. Another rule may use the **same** number, and then you cannot tell which of the two acted. And the answer holds for those **near** the line. The effect of a scholarship on those who almost passed says nothing about those who came last.

At the wholesaler, if one day the course is offered to anyone rated 8 or more, Patrícia will have a study ready made: comparing, a year later, those who were rated 7.9 with those who were rated 8.0.

# linhas
## The raw difference, proved
The equality that opened this lesson can be proved in four lines. It is worth doing, because it shows what a random draw buys.

For each person, call $Y_1$ the result if they take the course and $Y_0$ the result if they do not. Let $D = 1$ for those who took it. You observe only $Y_1$ for those who took it and $Y_0$ for those who did not.

::: teorema Observed difference = effect on those who took it + difference in starting point
$$ E[Y_1 \mid D{=}1] - E[Y_0 \mid D{=}0] = \underbrace{E[Y_1 - Y_0 \mid D{=}1]}_{\text{effect on those who took it}} + \underbrace{E[Y_0 \mid D{=}1] - E[Y_0 \mid D{=}0]}_{\text{difference in starting point}} $$
If $D$ is decided by a random draw, the second term is zero on average.
:::

::: demonstracao
Add and subtract $E[Y_0 \mid D{=}1]$, the average that those who took it would have **without** the course. The left-hand side becomes $E[Y_1 \mid D{=}1] - E[Y_0 \mid D{=}1] + E[Y_0 \mid D{=}1] - E[Y_0 \mid D{=}0]$. The first two terms share the same condition and join in $E[Y_1 - Y_0 \mid D{=}1]$. That proves the equality, without any assumption.

In a random draw, $D$ does not depend on anything the person brought along, including what would happen to them without the course. So $E[Y_0 \mid D{=}1] = E[Y_0 \mid D{=}0]$, and the second term is zero.
:::

The words "on average" are not decoration. A draw with six people can put the three best on the same side. A draw does not guarantee equal groups. It guarantees that the difference is only luck, and luck can be measured.

The program repeats Patrícia's sum. It uses the rates of those who did not take the course to estimate what would have happened to those who did.

```python rodar
# (took it, promoted), (did not take it, promoted)
sheet = {
    "high": ((40, 24), (20, 12)),
    "low": ((10, 1), (80, 8)),
}
took = sum(a[0] for a, _ in sheet.values())
rest = sum(b[0] for _, b in sheet.values())
seen_took = sum(a[1] for a, _ in sheet.values()) / took
seen_rest = sum(b[1] for _, b in sheet.values()) / rest

no_course = 0
for (n1, _), (n0, p0) in sheet.values():
    no_course += n1 / took * p0 / n0

print(f"what you see:            {seen_took - seen_rest:.0%}")
print(f"took it, without course: {no_course:.0%}")
print(f"starting difference:     {no_course - seen_rest:.0%}")
print(f"effect on those who did: {abs(seen_took - no_course):.0%}")
```

## What "zero" means with 150 people
Now a sum that the meeting did not do. Within each rating group, the difference was 0 points. The director concluded that the course is useless, and Anselmo held him back. Statistics backs Anselmo with numbers.

Among the 60 people with a high rating, the margin of error of the difference between 24 in 40 and 12 in 20 is 26 points either way. Among the 90 with a low rating, 20 points. Joining the two groups with weights for precision leaves a margin of about **16 points**. The data fit a useless course. They also fit a course that raises the chance of promotion by 10 points, which would be excellent, and one that lowers it.

```svg alt="A ruler from minus 30 to plus 30 points, with the measured zero in the middle and a band of 16 points either way, which contains the effect of 10 points" legenda="The dot is what was measured. The band is what the data cannot rule out. The effect of 10 points, which would already be worth the budget, lies inside it."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><rect x="110" y="76" width="179" height="40" rx="8" fill="#1d3a5c" stroke="#6aaeff" stroke-width="2"/><path d="M20 96H380" stroke="#94a3b8" stroke-width="2"/><path d="M32 90V102" stroke="#94a3b8" stroke-width="2"/><text x="32.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">−30</text><path d="M88 90V102" stroke="#94a3b8" stroke-width="2"/><text x="88.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">−20</text><path d="M144 90V102" stroke="#94a3b8" stroke-width="2"/><text x="144.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">−10</text><path d="M200 90V102" stroke="#94a3b8" stroke-width="2"/><text x="200.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M256 90V102" stroke="#94a3b8" stroke-width="2"/><text x="256.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">+10</text><path d="M312 90V102" stroke="#94a3b8" stroke-width="2"/><text x="312.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">+20</text><path d="M368 90V102" stroke="#94a3b8" stroke-width="2"/><text x="368.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">+30</text><circle cx="200" cy="96" r="9" fill="#facc15"/><circle cx="256" cy="96" r="8" fill="none" stroke="#34d399" stroke-width="3"/><text x="186.0" y="58" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">measured: 0</text><text x="242.0" y="58" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">excellent: +10</text><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">difference at equal rating</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#a9b7c6">points of promotion rate</text></svg>
```

So there are two different sentences: "the 30-point advantage is explained by the earlier rating" and "the course has no effect". The sheet supports the first. About the second, it does not know.

And the draw of 30 and 30? With an 80% chance of seeing the effect, it detects only differences of about 33 points. To see 10 points, from 40% to 50% promoted, you would need about **385 people in each group**. That is why the wholesaler should measure something closer to the course, as the Swedish study did. Promotion is a rare, slow result, full of other causes.

## Half of those drawn did not go: now what?
A draw decides who **may**. Who actually goes is another story. In Illinois, a little over half joined. Suppose that at the wholesaler 30 people are drawn, 18 finish the course and 12 drop out, while nobody on the waiting list manages to get in. Later, 15 of the 30 drawn and 12 of the 30 waiting are promoted. Set the margin of error aside for a moment, to see the sum.

The temptation is to compare the 18 with the rest. That reopens the way in, because people who finish a course are different from people who give up. The protected comparison is the 30 against the 30, 50% against 40%: **10 points**. That is the effect of **offering** the course, dropping out included, and it is the right number for deciding the budget.

And the effect of **taking** it? You can get there with one assumption.

::: teorema From the effect of offering to the effect of taking
If being drawn changes the result only for those who take the course because of the draw, and if nobody gets in without being drawn, then
$$ \text{effect on those who took it} = \frac{\text{effect of offering}}{\text{fraction that took it}} $$
:::

::: demonstracao
Let $c$ be the fraction that takes the course when drawn. The draw puts, on average, the same fraction $c$ of people of that kind in both groups, although in the waiting group nobody knows who they are. For the others, $1 - c$, being drawn changes nothing, by assumption. The average difference between the groups is therefore $c \times (\text{effect on those who take it}) + (1-c) \times 0$. Divide by $c$.
:::

In the example, $10 \div 0.6 \approx 17$ points. Notice that the sum never looks at the 18 people separately.

The assumption can fail. If being drawn already brings prestige, even to someone who drops out, the draw affected people who did not take the course, and the division inflates the result. And the margin of error is also divided by 0.6, that is, it **grows**. With many people dropping out, the division returns a huge and useless number. When that happens, the important news is the dropping out, which is the subject of [aula:cursoaplicado].

## What waiting for the result is worth
Waiting looks expensive because the wait has a date and the wrong decision does not. You can compare the two in the same currency. The numbers are invented. Expanding the course costs 200 thousand. If it works, it brings in 500 thousand through teams that stop losing people. If it does not, it brings in nothing. Today the room believes there is a 40% chance that it works.

Expanding now yields, on average, $0.4 \times 500 - 200 = 0$. It is a bet with no expected gain. Now suppose a random draw that costs 20 thousand, in organisation and delay, and that reveals the truth. In 40% of cases it will say "it works", and the company expands and gains 300 thousand. In the other 60%, it does not spend. The average is $0.4 \times 300 - 20 = 100$ thousand. The information is worth more than it costs.

No draw reveals the whole truth. Suppose it is right eight times in ten, in both directions. In 32% of cases it will say "yes" correctly, and in 12% it will say "yes" by mistake. The average falls to $0.32 \times 300 - 0.12 \times 200 - 20 = 52$ thousand. It is still better than deciding today.

The answer changes in situations you can recognise. If the room were already 90% sure, with good reasons, expanding now would yield $0.9 \times 500 - 200 = 250$ thousand, and the same test would lead to a lower average. **Test what is in doubt and expensive.** What almost everyone knows, or what is cheap, do and follow up. The reasoning behind delaying in order to learn is in [aula:opcoes].

## How strong would the hidden cause have to be?
When there is no random draw, someone can always say "there must be something behind it". To stop that from becoming a wild card that knocks down any study, the objection needs a size. Tyler VanderWeele and Peng Ding show how to measure it.

Work with ratios. Those who took the course were promoted 2.5 times as often. A hidden common cause has two arms: how many times more common it is among those who took it, $RR_1$, and how many times it multiplies promotion, $RR_2$. The most it can manufacture by itself is [@vanderweele2017]

$$ B = \frac{RR_1 \times RR_2}{RR_1 + RR_2 - 1} $$

At the wholesaler we know the cause. A high rating appears in 80% of those who took the course and 20% of those who did not: $RR_1 = 4$. And it takes promotion from 10% to 60%: $RR_2 = 6$. So $B = 24/9 \approx 2.67$. That is more than 2.5. The earlier rating is strong enough to explain everything, as the sheet showed.

Turning the formula round gives the **E-value**: the smallest strength, equal in both arms, that a hidden cause would need in order to erase the result.

$$ E = RR + \sqrt{RR\,(RR-1)} \qquad\Rightarrow\qquad 2.5 + \sqrt{2.5 \times 1.5} \approx 4.4 $$

The objection now has a face: "you are saying there is something four times more common among those who took the course, which also quadruples promotion. What?". At the wholesaler, the answer comes at once. In another case it may not come, and the result leaves the room stronger.

::: limite The E-value absolves nobody
It measures one hidden cause at a time and does not say whether it exists. It does not deal with people who left the count, or with errors of measurement. A high value with an obvious door is still a bad result.
:::

## The planes, with the sum that is usually missing
The story is told like this: the military wanted to reinforce the parts of the plane with most holes, and Abraham Wald replied that they should reinforce the parts **without** holes, because the planes hit there did not come back. It is an excellent anecdote, and it hides the best part. Wald did not make a clever guess. He did a sum.

Marc Mangel and Francisco Samaniego published a summary of the memoranda and an example with hypothetical numbers. Of 400 planes, 380 come back. Those that came back have 102 holes, counted by part. And the share of the area that each part occupies is known [@mangel1984, p. 260].

The reasoning: if hits spread over the area, the engine, with 26.9% of the area, should have 26.9% of the holes. Among those that came back, it has 18.6%. The **missing** holes are in the planes that did not return. The chance of surviving a hit on one part is the ratio between holes seen and holes expected, multiplied by the overall chance of surviving a hit, which comes from another equation and is 0.851.

```python rodar
parts = {
    "engine": (0.269, 19),
    "fuselage": (0.346, 39),
    "fuel system": (0.154, 18),
    "the rest": (0.231, 26),
}
OVERALL = 0.851  # chance of surviving any single hit
total = sum(hits for _, hits in parts.values())

for name, (area, hits) in parts.items():
    seen = hits / total
    chance = seen / area * OVERALL
    print(f"{name:12} expected {area:.0%}  seen {seen:.0%}  survives {chance:.0%}")
```

The engine is the weak point: a 59% chance of surviving a hit there, against more than 90% on any other part. Those are the values in the article's table [@mangel1984, p. 264].

```svg alt="Four parts of the plane with two bars each: holes expected by area and holes seen on those that came back; on the engine, those seen are well below those expected" legenda="Compare the two bars of each part. Where the blue one, the holes seen, falls well below the grey one, planes are missing."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="44" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">engine</text><rect x="126" y="14" width="151" height="22" rx="4" fill="#64748b"/><rect x="126" y="40" width="104" height="22" rx="4" fill="#6aaeff"/><text x="282.64" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">27%</text><text x="236.16" y="57" font-size="15" text-anchor="start" fill="#6aaeff">19%</text><text x="14" y="112" font-size="16" text-anchor="start" fill="#e6edf3">fuselage</text><rect x="126" y="82" width="194" height="22" rx="4" fill="#64748b"/><rect x="126" y="108" width="214" height="22" rx="4" fill="#6aaeff"/><text x="325.76" y="98" font-size="15" text-anchor="start" fill="#a9b7c6">35%</text><text x="345.92" y="125" font-size="15" text-anchor="start" fill="#6aaeff">38%</text><text x="14" y="180" font-size="16" text-anchor="start" fill="#e6edf3">fuel system</text><rect x="126" y="150" width="86" height="22" rx="4" fill="#64748b"/><rect x="126" y="176" width="99" height="22" rx="4" fill="#6aaeff"/><text x="218.24" y="166" font-size="15" text-anchor="start" fill="#a9b7c6">15%</text><text x="230.56" y="193" font-size="15" text-anchor="start" fill="#6aaeff">18%</text><text x="14" y="248" font-size="16" text-anchor="start" fill="#e6edf3">the rest</text><rect x="126" y="218" width="129" height="22" rx="4" fill="#64748b"/><rect x="126" y="244" width="143" height="22" rx="4" fill="#6aaeff"/><text x="261.36" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">23%</text><text x="274.79999999999995" y="261" font-size="15" text-anchor="start" fill="#6aaeff">26%</text><path d="M274 51H337" stroke="#fb8b8b" stroke-width="0"/><rect x="14" y="296" width="16" height="16" rx="3" fill="#64748b"/><text x="38" y="310" font-size="15" text-anchor="start" fill="#e6edf3">expected by area</text><rect x="196" y="296" width="16" height="16" rx="3" fill="#6aaeff"/><text x="220" y="310" font-size="15" text-anchor="start" fill="#e6edf3">seen on returners</text></svg>
```

Notice a detail that the anecdote erases. The fuselage is the part with the **most** holes, and 94% of the hits on it do not bring the plane down. The engine was not "without holes". It had 19. What gave it away was having **fewer than it should**. To use the idea in a company, this second number is always what is missing: how many cases would you expect if nobody had left?

There is also the assumption. The sum needs to know how hits are spread. Wald recognised that data on survivors do not allow you to discover that and the vulnerability at the same time: someone has to bring one of the two from outside [@mangel1984, p. 266]. Not even a genius extracts the cause from the table alone.

## Surviving makes risk look like wisdom
Jerker Denrell took the argument to management books. Anyone who observes existing firms sees only those that are left, and books and magazines prefer the winners. Risky practices, even when unrelated to performance in the whole population, seem linked to success among the survivors [@denrell2003]. A small example, invented for the lesson, shows why.

A hundred cautious firms earn 10 every year. A hundred daring firms earn 40 or lose 20, with an even chance of each. The average of the two strategies is the same: $(40 - 20)/2 = 10$. Those that lose close down. The following year, the survey visits whoever is still open: a hundred cautious firms with an average of 10 and fifty daring ones with an average of 40. The book is called "What daring firms have in common". Every number in it is right.

The question that takes it apart is not about the daring firms we visited. It is: "how many started?".

## How much of the jump was a return?
The exercise in the short part used identical shops, and the return to the average was complete. Real shops have differences that stay. So how much should you expect?

Write the month's score as quality, which lasts, plus luck, which changes: $X_1 = Q + e_1$ and $X_2 = Q + e_2$, with the same average $\mu$. Call $\rho$ the fraction of the variation that comes from quality. When two months are compared with no action at all, $\rho$ is the correlation between them.

::: teorema The expected return
If quality and luck follow normal distributions and one month's luck does not depend on the other's, a group chosen for its score in the first month, with average $m$, will have in the second month, without anyone doing anything, an expected average of
$$ \mu + \rho\,(m - \mu). $$
:::

::: demonstracao
The second month's luck has average zero and does not depend on the first, so $E[X_2 \mid X_1] = E[Q \mid X_1]$. With normal distributions, $E[Q \mid X_1]$ is a straight line in $X_1$ through the average, with slope $\mathrm{Cov}(Q, X_1)/\mathrm{Var}(X_1)$. Since $e_1$ does not depend on $Q$, that covariance is $\mathrm{Var}(Q)$, and the slope is $\mathrm{Var}(Q)/[\mathrm{Var}(Q)+\mathrm{Var}(e)] = \rho$. So $E[X_2 \mid X_1] = \mu + \rho(X_1 - \mu)$. Take the average within the chosen group and the result appears.
:::

With an average of 50 and the ten worst at 33:

| Correlation between months | Expected score without a visit | Rise that does not belong to the visit |
|---|---|---|
| 0 (only luck) | 50 | 17 |
| 0.3 | 44.9 | 11.9 |
| 0.6 | 39.8 | 6.8 |
| 0.9 | 34.7 | 1.7 |

The table turns a suspicion into a measurement. Work out the correlation between two months **without** visits. If it is 0.6 and the visited shops rise to 50, you can say that about 7 of the 17 points would have come anyway. The other 10 deserve investigation. The best remedy is still to draw lots for visits among the twenty worst.

Francis Galton met the phenomenon with seeds and then with the height of families: children of very tall parents tend to be tall, and less so than their parents. He looked for an explanation in heredity, in the weight of ancestors [@galton1886]. The sum above uses no heredity at all. The same holds for shops, scores and footballers. Adrian Barnett and colleagues add what makes the effect worse: an imprecise measure, and following only those who were chosen by their first value [@barnett2004].

## The way out also manufactures relationships
One last mechanism, less well known. Suppose a company hires people with excellent technique **or** excellent conversation. In the population the two have no relation: each appears in 10% of people, at random. Among those **hired**, a strong and false relation appears.

Count a thousand candidates. Excellent technique: 100. Excellent conversation: 100. Both: 10. Hired: 190. Among the 100 hired with excellent conversation, 10 have excellent technique: 10%. Among the 90 hired **without** excellent conversation, all have excellent technique: 100%. Someone will look at the team and say that people who are good at conversation are weak in technique. The sentence describes the hiring door, and not the people.

Gareth Griffith and colleagues raised the alarm about this in studies of covid-19 made with people who were tested, admitted to hospital or had downloaded an app. In one of them, the association between a blood pressure drug and the disease went from "twice the risk" to "mild protection" depending on the slice of the sample [@griffith2020]. In a company, the slices are called "people who answered the survey", "people who opened a ticket" and "people who still work here".

## The time that nobody could have lost
One version of the way out deceives specialists. "People who complete the two-year track stay six years in the company on average; the others, three." Does the track keep people? To **complete** a two-year track you must have been in the company for two years. Anyone who left in the eighth month went, by definition, into the group of "the others". The name is **immortal time**: a period in which the favoured group could not leave.

A review quoted by Edouard Fu found this mistake in 57% of the observational studies it examined [@fu2023]. The repair is called a **target trial**: before opening the data, write down the experiment you would run if you could. Who could enter? What would each group do? **On which day does the count begin?** Then imitate it with the data that exist. For the track, day zero is the day of **enrolment**, and the comparison is between those who enrolled and those who could have enrolled on that day, whether they finished or not.

# quebre
## People who answered the survey were already better
The 4.6 score for the course spoke for five of the twelve people. How much does that distort a large, well-made survey? Mark Czeisler and colleagues measured it. In April 2020, 4,039 people in the United States answered questions about mental health and were invited to answer three more times. Only 939, or 23%, completed all four.

How were the people who later disappeared doing, **in April**? Worse. Those who answered only once had 43% more symptoms of depression and 30% more of anxiety than those who stayed to the end, after allowing for age, income and other characteristics [@czeisler2021]. Looking only at people who answered everything would show a healthier population than there was, and a calmer course of events than took place.

Staff surveys have the same door. People who are exhausted do not open the form. People who have left do not receive it. A rise in the satisfaction score may mean that the dissatisfied have gone. That is why the response rate should come beside the score, **and** so should the comparison between those who stopped answering and those who stayed, using the last answer each one gave.

In the financial market, the door is closed on purpose. Guilherme Cordeiro, in a dissertation at Fundação Getulio Vargas, studied 1,106 Brazilian equity funds between 2004 and 2012, counting those that were closed or merged. He describes the practice of shutting the funds with the worst results in order to preserve the record of the whole, which overstates the return of what is left [@cordeiro2012]. A ranking of "our ten-year products" has the same flaw in any sector: only those that reached ten appear.

## The case everyone cites against studies without a random draw
For years, large observational studies suggested that hormone therapy after the menopause **reduced** the risk of heart disease. Then came a large randomised trial, and the risk was **higher**: 24% more over an average of five and a half years, 68% more in the first two. The popular lesson settled like this: observation deceives, randomisation gets it right.

Miguel Hernán and colleagues were not satisfied. They went back to the observational data on the same nurses and analysed them **as if they were a trial**: at each moment, those who started the therapy against those who did not, with the count beginning on that day. The risk in the first two years came out 42% higher, similar to the randomised one, although with a wide margin, from 8% lower to 120% higher. The remaining differences shrank when they considered how long ago each woman's menopause had been [@hernan2008].

Their conclusion: most of the discrepancy came from the time since the menopause and the length of follow-up, and not from the lack of a random draw. The way of setting up the comparison also weighed. Leaving out the beginning of use hides the period of greatest risk, and people who reach the count have already been through it. It is the way out. That changes what you do on Monday. Before saying "without randomisation it cannot be done", check day zero.

## Causes without a random draw exist, and denying them can kill
Nobody drew lots to make children smoke for forty years. We know that cigarettes cause lung cancer all the same. The road was long. Among the critics was Ronald Fisher, one of the creators of the analysis of randomised experiments. He proposed a common cause: a gene that would lead people both to smoke and to fall ill.

The objection was legitimate and had a size. That is why it could be faced. Researchers looked for identical twins in which one smoked and the other did not. Same genes, different conduct. In a Finnish study with 22 pairs in which at least one had died, the smoker died first in 17. In the nine deaths from heart disease, the smoker died first in all of them. For lung cancer, the numbers were tiny [@freedman2002, p. 15-16]. Freedman sums up: Fisher was refuted by well-designed studies and relevant data, and not by general arguments.

In 1965 Austin Bradford Hill wrote the nine viewpoints that help to judge a cause without randomisation. They are applied to an investigation in [aula:a3]. Kristen Fedak and colleagues reread them in the light of present-day biology and note that only one is accepted by almost everyone as indispensable: the cause comes **first** [@fedak2015]. The others are clues. Hill never offered them as a checklist.

## "Correlation is not causation" is also a weapon
The sentence is right and can be used to do nothing. When someone shows that harassment complaints cluster around one manager, and hears "correlation is not causation", what is being demanded is a standard of proof that nobody asked of the sales dashboard on the same morning.

Two questions help to separate care from manoeuvre.

1. **What does it cost to act if we are wrong, and what does it cost not to act?** Setting aside a suspect machine costs little. Expanding a course budget for a year costs more. Protecting someone who reports abuse does not wait for statistics.
2. **Is the standard the same for good news?** If the company demands randomisation to believe in a problem and a coloured bar to believe in a success, the method has become a shield.

Demanding proof is a power. Those who have it should use it first on their own project. That is what Patrícia did.

## What a random draw does not buy
Angus Deaton and Nancy Cartwright, an economist and a philosopher, listed what is usually overpromised. Randomisation does not make the groups equal in everything; only on average. It does not guarantee a precise estimate. And the result holds for **those who took part**; carrying it to other people requires an argument that the experiment itself does not provide [@deaton2016].

At the wholesaler, this acquires names:

| What can go wrong | How it shows | What to do |
|---|---|---|
| The groups talk to each other | Those waiting learn from those who went | Draw whole shops, and not people |
| The effect on one is not the effect on all | If everyone goes, there are still the same management posts | Measure competence, and not only promotion |
| Those waiting lose heart | "They did not choose me" | Explain the draw and the date beforehand |
| People disappear | Those doing badly stop answering | Count everyone drawn, including those who did not go |
| Only volunteers enter the draw | The result does not hold for those who refused | Describe who refused |

The fourth row has a rule with a name: **intention-to-treat analysis**. Compare the groups **as they were drawn**, even if someone who was drawn did not go. Taking out the absentees rebuilds the door that the draw had closed. The Illinois study showed how participants and non-participants were already different.

The last item in the table is no argument against drawing lots. Leonardo Rosa, in a dissertation at the University of São Paulo, analysed the programme Jovem de Futuro, in which state secondary schools were **drawn at random** to receive management support and money. There were gains in test scores in four of the five regions [@rosa2015]. The fifth region asks the question that no draw answers alone: what was different there?

## The average effect hides those who lose
"The course has zero effect" can be true in two ways. Nobody changed. Or half gained 10 points, and half lost 10. The average is the same, and the decision is the opposite.

Unequal effects are the rule. In Pronatec, Rosa's thesis found a **smaller result for women**, a stronger one for young people and **none** for those who applied on their own account, without referral by a ministry [@rosa2021]. The single number of 16% to 20% describes none of these groups. The first of them also calls for a question that the spreadsheet does not ask: did the course teach less, or did the market pay less for the same certificate? The two answers lead to different actions, and only the first is the course's problem.

The risk on the other side is as great. Anyone who opens a result into twenty groups finds one that shines by chance, as you can see in [aula:lermetrica]. The way out has three parts: write down **beforehand** which groups will be examined and why, treat unexpected findings as questions for the next round and never conclude "it worked for A and not for B" only because A passed the test and B did not. The difference between the two also has to be tested, and it is nearly always uncertain.

## When the arrow goes round in a circle
Some relationships have no beginning. A team with good results receives the best projects, and the best projects give good results. An attractive shop sells more, and the shop that sells more receives the refurbishment. Asking "what causes what" of a snapshot leads nowhere, because both arrows exist.

What helps is to add dates and a starting point. Did the **January** refurbishment change **March** sales, compared with shops that had the same sales in December? And did March sales change the June refurbishment? Those are two questions, each with its own comparison. Sometimes the most useful answer is not an effect but the loop: a small initial advantage, perhaps from luck, that the prize system itself feeds. Whoever hands out projects can break it by drawing lots for some of them.

## Controlling for the wrong thing makes the sum worse
"We adjusted for everything we had" sounds like rigour. Carlos Cinelli, Andrew Forney and Judea Pearl gathered eighteen small drawings in which adding a variable helps, changes nothing or **spoils** the result [@cinelli2022]. Two of the ways to spoil it fit the wholesaler.

**Adjusting for the path.** The course improves conversations with the team, and the conversations lead to promotion. If you compare people with the same conversation score **after** the course, you will have erased what it did.

**Adjusting for a consequence of two causes, even if it comes before.** This one is treacherous. The rule "if it came before, you may adjust" fails when the earlier variable is itself the fruit of two hidden causes, one linked to the action and the other to the result. The authors show that adjusting for it creates a relationship that did not exist [@cinelli2022, p. 5]. Hence the value of drawing the arrows before choosing the columns.

## No correlation can mislead too
People learn that correlation is not causation and draw the twin conclusion, which is false: "there is no correlation, so there is no cause". Think of a house with a good thermostat. The heater works harder on cold nights, and the living room stays at 21 degrees all year. If you cross the heater's bill with the temperature **of the room**, you will find no relation at all, and you might suggest switching it off.

Companies have many thermostats. Management puts more people in the shops with longer queues, and satisfaction comes out similar in all of them. An analyst concludes that the number of people on the tills does not influence satisfaction. It influences it so much that someone uses it every day to hold it still.

The warning sign is this: **is the action decided by looking at the result it is meant to change?** When the answer is yes, everyday data hide the effect, sometimes reverse its sign, and only a variation that does not come from the decision, such as an unexpected absence or a random draw, can show it.

## The sum puts a ceiling on what the coincidence can explain
Not every question about cause calls for an experiment. When the number is made of known parts, some of the answer comes out of a sum. The rest is a list of things that happened nearby, and it proves nothing.

At Anselmo's wholesaler, overtime cost 69,300 this month, against 60,000 the month before. In the same week that the curve rose, Caio released a new rota program in some of the shops. The director has already written the notice: "suspend the program". The numbers are invented.

Anselmo takes two pairs of numbers. Before, 2,000 hours at 30. Now, 2,100 hours at 33, because the annual pay rise started that month.

- **Price of the hour:** $3 \times 2{,}000 = 6{,}000$.
- **Quantity of hours:** $100 \times 33 = 3{,}300$.
- **Sum:** 9,300, the whole difference.

The rota program does not change the value of the hour. So even if everything said about it is true, it explains 3,300 at most, or 35% of the rise. **The sum did not find the cause. It put a ceiling on the accusation.** The other 65% came from a pay rise that everyone in that room had approved.

The author's practice keeps the two things apart on the sheet. On top, the cause that is calculated: price, quantity, new item, item that left. Below, headed "same week", what is listed: the new rota, a bank holiday, two shops under repair. A named person says whether any item on the list explains the part, and how they checked. How to split the parts of a bill is in [aula:focus].

### Of the 3,300, how much belongs to the program?
This is where the tools of this lesson come back. The program went into 12 of the 40 shops.

| Shops | Hours before | Hours after | Change |
|---|---|---|---|
| With the new program | 600 | 606 | +1% |
| Without the program | 1,400 | 1,494 | +7% |

Hours rose almost only where the program was **not** in use. The table does not prove that it helps. The 12 shops were chosen by Caio, who may have started with the best organised ones, and one month is little. It shows that suspending the program would be a bet against what can be seen.

::: limite The part is not the ultimate cause either
"It rose because there were 100 extra hours" is arithmetic. Why there were more hours is left unanswered. The decomposition says **where** to look, how large it is, and whom to call into the conversation. It also assumes that the parts do not move together. If the pay rise led somebody to ask for more hours, some of the quantity was born of the price.
:::

### Why coincidence convinces, and when to listen to it
Closeness in time is not a foolish clue. Benjamin Treynor Sloss, who founded the area at Google that looks after live services, wrote that roughly 70% of outages come from changes in a running system [@sloss2016]. That is one company's experience, with technical failures, and without the method behind the count. It justifies **looking at the list first**. It does not justify skipping the check, because whoever looks only for recent changes will always find one. In any week of a living company, something was released.

Interests help to explain the hurry. The director wants to show that he acted. Suspending a program is visible and costs him little. The people manager knows about the pay rise and kept quiet, because nobody asked and the sum seemed to go against her area. Caio knows that the table favours him, and fears looking as if he had made up a defence. That is why Anselmo was the one who brought it.

| Path | Gains | Loses |
|---|---|---|
| Suspend now | A quick gesture | The 12 shops go back to the spreadsheet, and the next release will be announced later and more quietly |
| Keep it and say nothing | Peace for a month | The suspicion stays, unexamined |
| Keep it, draw lots for the next 14 shops among the 28, and look again in two months | A fair comparison | Two months of doubt, and half of the shops wait |

The director accepts the third and asks for a sentence for the notice. Anselmo writes: "of the extra overtime cost, two thirds come from the pay rise. The rest is in the shops without the new rota. We will compare by drawing lots and come back in May".

::: exercicio Set the ceiling
A clinic's telephone bill rose from 1,000 to 1,260. The plan went from 50 to 60 per line, and the lines from 20 to 21. In the same week a new receptionist arrived, and some say that she "is always on the phone". Work out the parts, say what the ceiling is on what she explains, and write what you would tell the person who made the comment.
:::
::: solucao
Price: $10 \times 20 = 200$. Quantity: $1 \times 60 = 60$. Sum: 260. The plan is per line, and not per call: calling more does not change the bill. Her ceiling is zero, or 60 if the new line was opened for her, and that was the clinic's decision. The sentence: "the bill went up because of the plan and one extra line. She had no part in it. Since her name went round, I want the correction to go round too".

**Marking, from 0 to 5.** The parts close at 260 (1). Sees that the bill does not depend on the number of calls (2). Attributes the new line to whoever decided on it (1). Repairs the reputation, and not only the number (1).
:::

**One step up.** A principal brings the sum before the story takes shape, because undoing an accusation costs more than avoiding one. A director notices who kept quiet: if the manager who knew about the pay rise did not speak, the meeting's problem was not statistical. She opens the next one by asking "what did we approve that moves this number?".

## When the cause becomes a culprit
The most human mistake is left. "What caused the fall?" becomes "who caused the fall?" in one breath. The sums in this lesson are about averages of groups. A course may raise the chance of promotion by 10 points and not have been the reason for Renata's promotion. The question about **one** person is harder than the question about a hundred, because her path not taken has no stand-in. If you have to investigate a single case, reconstruct the sequence, as in [aula:a3], and do not point to an average.

There are also people on the other side of the draw. Experimenting with people calls for three kinds of care, even when the law requires none of them: say that there is a draw, do not leave anyone worse off than they would be without it and agree beforehand what will make the company stop. Health experiments follow rules of their own and go through an ethics committee. If there are personal data, the conversation starts in [aula:lgpdpapeis]. And if the test touches pay, hours or dismissal, call the legal team before, and not after.

# agora
## Exercises, from the door to the proof
::: exercicio 1. Which door is this?
For each sentence, say through which door the comparison was built, or whether the arrow may be reversed. (a) "Customers who talk to support cancel more. Support is driving customers away." (b) "Our ten-year customers love the product." (c) "We told off the five worst salespeople and four improved." (d) "Teams with more meetings deliver later." (e) "People who use the dashboard sell more."
:::

::: solucao
(a) The way in: people who talk to support already had a problem, and the problem leads to cancelling. (b) The way out: people who did not like it never reached ten years. (c) The result itself: they were chosen for doing badly that month. (d) Possibly a reversed arrow: the delay leads to meetings. There may also be a common cause, such as a difficult project. (e) The way in: good salespeople look for tools. It may even be true that the dashboard helps. The sentence alone does not separate the two.

In (d) and (e), more than one answer is acceptable. What is not acceptable is stopping at the sentence.
:::

::: exercicio 2. The app's difference in starting point
Invented numbers. A shop has 400 customers with the app, and 300 of them already spent a lot. It has 600 without the app, and 150 already spent a lot. Among those who spent a lot, 50% came back in the month, with or without the app. Among the others, 20%, with or without. (a) What is the return rate in each group? (b) How much of it is difference in starting point? (c) Is it worth paying to push the app?
:::

::: solucao
(a) With: $(300 \times 0.5 + 100 \times 0.2)/400 = 170/400 = 42.5\%$. Without: $(150 \times 0.5 + 450 \times 0.2)/600 = 165/600 = 27.5\%$. (b) Within each band the difference is zero, so all 15 points are starting point. (c) The data show no effect at all on returning. Before deciding, offer the app to a part of the customers drawn at random. "Already spent a lot" may be a rough portrait of the customer, and a difference could be hidden in either direction.
:::

::: exercicio 3. How much was a return?
In a call centre, the average service score is 70. The twelve people with the lowest scores in March averaged 52 and received training. In April, they averaged 64. Between other pairs of months without training, the correlation of the scores is 0.5. How much improvement would you expect without training? Is what is left an effect?
:::

::: solucao
Expected with no action: $70 + 0.5 \times (52 - 70) = 61$. The return explains 9 of the 12 points. Three are left. They may be an effect, they may be chance: with twelve people, a remainder of that size is common. The honest sentence is "the score rose 12 points, of which about 9 would have happened anyway; the other 3 cannot be attributed with confidence". To find out, draw six of the twelve worst next time, and put several months together.
:::

::: exercicio 4. An objection with a size
Invented numbers. Staying in the company for two more years is 1.6 times more common among people who work from home. A colleague objects: "that is because people who work from home have more years of service". You find that long service is twice as common among people who work from home and makes staying twice as likely. (a) Does the objection explain everything? (b) How strong would a hidden cause have to be, at least, to do so?
:::

::: solucao
(a) $B = (2 \times 2)/(2 + 2 - 1) = 4/3 \approx 1.33$. The most that this cause can manufacture is 1.33, less than 1.6. Once it is discounted, at least $1.6/1.33 = 1.2$ is left. It explains a part, and not all. (b) $E = 1.6 + \sqrt{1.6 \times 0.6} \approx 2.6$ in both arms. That is a modest strength. A combination of job, age of children and distance from home could get there. The result deserves a better study, and not a headline.
:::

::: exercicio 5. Do Wald's sum with customers
Two thousand customers joined: 40% on the basic plan, 35% on the medium and 25% on the full one. Today 1,000 are active: 250 on basic, 400 on medium and 350 on full. The report says: "our typical customer is on the medium plan". Work out what the report is missing.
:::

::: solucao
The entries were 800, 700 and 500. Those who remain are $250/800 = 31\%$, $400/700 = 57\%$ and $350/500 = 70\%$. The basic plan was the largest on entry and lost almost seven in every ten people. The report's sentence is true for those who stayed, and hides where the company is bleeding.

As with the planes, a number from outside the survivors' table was needed: how many joined each plan. You still have to ask why. A basic plan may attract people who only wanted to try it.
:::

::: exercicio 6. Proof
Two qualities $A$ and $B$ are independent in the population, with $P(A) = p$ and $P(B) = q$, both between 0 and 1. People enter the sample if they have **at least one**. Show that, within the sample, (a) $P(A)$ is higher than in the population and (b) having $B$ makes $A$ less likely.
:::

::: solucao
Let $S$ be the event "entered". $P(S) = 1 - (1-p)(1-q)$, less than 1.

(a) Anyone with $A$ always enters. So $P(A \mid S) = p/P(S) > p$.

(b) Anyone with $B$ always enters, so, among those with $B$, being in the sample adds nothing: $P(A \mid B, S) = P(A \mid B) = p$, by independence. Anyone **without** $B$ enters only if they have $A$: $P(A \mid \text{not } B, S) = 1$. Since $p < 1$, within the sample having $B$ reduces the chance of having $A$, from 1 to $p$.

With $p = q = 0.1$, these are the hiring numbers. No person changed. What changed was who was looked at.
:::

::: exercicio 7. Repair the sentence without emptying it
Rewrite each sentence so that it says what the data allow and is still useful. (a) "The new layout increased sales by 12%": sales rose 12% in the month of the layout, which was December. (b) "Mentoring reduces the loss of talent": people who signed up for mentoring leave less. (c) "Nothing suggests that the change of shift causes accidents": there were 3 accidents in 20 new shifts and 2 in 20 old ones.
:::

::: solucao One possibility
(a) "Sales were 12% higher in the month of the new layout. December usually rises; compared with last December, the increase was so much." (b) "People who sign up for mentoring leave less. We do not yet know whether that is the mentoring or the kind of person who signs up. For the next group there are more applicants than places, and we will draw lots."

(c) "With 20 shifts on each side, the data do not distinguish 'no risk' from 'a much higher risk'. Until we have more months, we are keeping the extra break." The original sentence uses a lack of proof as proof. It is the opposite mistake to the other two, and the most dangerous.
:::

## A qualifying case: the cameras on the buses
::: exercicio 8. Two pages for the assembly
Company and numbers are invented. The Linha Verde co-operative has 200 buses. Last year it installed cameras with a sound alert in the 40 with the **most** incidents. An incident is any record, from sharp braking to a collision.

| | Year 1, no camera | Year 2 |
|---|---|---|
| The 40 with a camera | 10.0 per bus | 6.0 |
| The other 160 | 3.0 per bus | 3.2 |

The correlation between two years, measured before the cameras, is 0.5. The supplier says: "a 40% reduction, while the rest got worse". Six of the 40 buses with a camera left service in the middle of year 2 and were not included in the average. The union says that drivers began to record fewer incidents, because the camera films the cab. The board wants cameras across the whole fleet.

Write the recommendation for the assembly: how much of the fall may belong to the camera, what is not known and what to do.
:::

::: solucao A defensible answer, with comments
**The return to the average.** The fleet averaged $(40 \times 10 + 160 \times 3)/200 = 4.4$. With no action, the 40 worst would go to $4.4 + 0.5 \times (10 - 4.4) = 7.2$. Of the 4 points of fall, 2.8 were expected.

**What the others did.** Here is the surprise. The 160 had few incidents, so they should have **risen**, to $4.4 + 0.5 \times (3 - 4.4) = 3.7$. They ended at 3.2. They did not get worse: they did better than expected. Something helped the whole fleet, such as less rain, a campaign or less recording.

**What is left.** If that general improvement was 0.5 per bus, the 40 would go to 6.7, and the camera would explain 0.7. If it was proportional, $3.2/3.7 \approx 0.86$, the 40 would go to about 6.2, and the camera would explain 0.2. Instead of 40%, something between 4% and 10% of what you would expect without a camera. And that is before the other doubts.

**Who left the count.** Six buses are 15% of the group. If they left because of a collision, the worst cases vanished from the average, and the real result is worse than 6.0. It is the first thing to find out, and it takes an afternoon.

**What is being measured.** If the camera changes the recording, the fall may exist only on paper. Use a measure that does not depend on the driver: insurance claims paid, brake parts, treatment of injured people.

**Recommendation.** Do not extend it to the whole fleet yet. Among the next 80 buses with the most incidents, draw 40 at random to receive it now and 40 in eight months. Compare collisions and claims, counting every bus drawn. Agree with the union, beforehand, what the camera records, who sees it and for how long.

**Marking criteria.** A weak answer accepts or rejects the 40%. An average one mentions the return to the average without working it out. A good one works out the 7.2 and asks about the six buses. An excellent one realises that the 160 should also have moved, uses that, and treats the drivers' complaint as information about the **measure**, and not as an obstacle. Recommending immediate installation is defensible if the person shows that the cost is low and that a single serious collision avoided pays for it, **and** says that the decision rests on cost, and not on a proven effect.
:::

## A research project that fits into one semester
**Question.** Does showing "the row for those who did not do it" beside a result change managers' decisions, compared with showing only the result?

**Why it matters.** Explaining the comparison reduced the illusion in the laboratory [@vinas2025]. In this search we did not find a test with decisions at work.

**Design.** Six short reports of projects. For each person and each report, a random draw decides the version: only the result of those who took part, or both groups. In three reports the project had no effect; in three it did.

**Measure.** How much of the budget the person would keep, from 0 to 100. What matters is the **distance** between projects that work and projects that do not. A version that only makes everyone more sceptical does not help.

**Size.** With each person seeing both versions, about 34 people detect an effect of half a standard deviation. Recruit 45, because people disappear.

**Threats.** An imaginary budget does not hurt. People who agree to take part may already like data. And the order of the reports teaches: randomise that too.

**Care.** At the end, say which reports were fictional, and return to each person only their own result.

# lembrar
## What is in dispute today
**How far to trust data without a random draw.** Facebook's 663 experiments advise pessimism [@gordon2022]. The new reading of hormone therapy advises framing the question better before giving up [@hernan2008]. Both are right, on different ground. In advertising, the choice of who sees the ad is made by a machine that uses what you cannot see. In medicine, records tend to hold a good part of what the doctor saw. Ask, in your case: **did whoever decided write down the reason?**

**Design or model.** Freedman argued that conviction comes from the design of the study, and that mathematical models hide assumptions [@freedman2002, p. 1]. Pearl replies that assumptions always exist, and that a drawing of arrows is precisely what exposes them [@pearl2009, p. 99]. The dispute continues, and practice can use both: draw the arrows to discover which comparison you need, and look for that comparison in the world.

**What an experiment teaches people who did not take part.** Deaton and Cartwright ask us to find out **why** something works, and not only whether it worked [@deaton2016]. It is the difference between knowing that the course went well for 30 managers in Sweden and knowing whether it will at your wholesaler.

## Three open questions and how to investigate each one
::: aberto Is a waiting list drawn by lot accepted as fair?
**Where it comes from.** Patrícia's proposal and the practice of the Swedish study. The literature measures the effects of programmes; on how people in the queue receive the draw, we found little in this search.
**Method.** In companies with more applicants than places, randomise the **explanation** given: "we draw lots to be fair", "we draw lots in order to learn" or only the date.
**Data.** Perceived fairness, withdrawals, conversations with people who waited.
**Threat.** People who take offence may leave without answering. It is the way out once again.
**What would change the conclusion.** More withdrawals among those who wait by lot than among those left waiting by their manager's choice.
:::

::: aberto How wrong are we when we evaluate in-house courses without a random draw?
**Where it comes from.** The exercise done in advertising [@gordon2022], on ground where the data cover few people and managers do the choosing.
**Method.** Gather in-house courses that had a random draw. Hide the draw and estimate the effect with the usual methods. Compare.
**Data.** Staff records, with a data protection agreement.
**Threat.** Companies that draw lots are unusual, and may choose better in any case.
**What would change the conclusion.** Small errors when the earlier rating is available. Then a plain adjustment, like Anselmo's, would be enough in many cases.
:::

::: aberto How should we report who disappeared?
**Where it comes from.** People who stopped answering were worse at the start [@czeisler2021].
**Method.** Randomise readers of a staff survey report to three formats: only the score; score and response rate; score and a band that assumes the worst and the best case for those who disappeared.
**Data.** The decision taken and the confidence declared.
**Threat.** A wide band may be read as incompetence on the part of whoever measured.
**What would change the conclusion.** If the band leads people to ignore the report, the remedy has to be another: listening to those who left.
:::

## Verbs that fit what you know
| What you have | What you can say | What you cannot say yet |
|---|---|---|
| Two numbers that move together | "People who do X tend to have Y" | "X increases Y" |
| The same, with similar groups compared | "The difference remains, allowing for Z" | "X increases Y", without saying what was left out |
| Before and after, with no comparison | "Y changed in the period of X" | "Thanks to X" |
| Before and after, with a group without the action | "Y changed more where there was X" | Certainty that the two would have moved together |
| A random draw, with everyone counted | "X increased Y in these people, by so much, with this margin" | "X increases Y anywhere" |

The fourth row has a name and a sum in [aula:pdca], and the ladder of evidence for an investment is in [aula:roiarmadilha]. Tests with users of a product are in [aula:shadow].

## How to ask the question without closing the door
Anselmo asked "and whom do managers nominate for the course?". He could have said "that is selection bias". The second sentence is right and ends the conversation: the presenter has to defend herself against a term she may not know, in front of the person who approves the budget.

Three kinds of care raise the chance that the question will be heard. The first is to ask about the **process**, and not about the mistake: "how does someone get into this group?" is something anyone can answer, and often the presenter finds the problem alone. The second is to recognise what is right about the number: "50% is correct, and I want to use it". The third is to bring a way out. Patrícia changed sides because there was a path in which the course went on, with a draw, and she left as the person who proposed the fair comparison.

If you are the one presenting, get there first. Write on the slide: "what else could explain this, and what we did about it". One line already changes the tone of the room, and spares you the hardest question.

## Take this into Monday
The sheet that Anselmo began to take to meetings, filled in with the case of the course.

| Question | What he wrote |
|---|---|
| What is the action, and who decides to take it? | Taking the course. Managers nominate |
| Who plays the part of the path not taken? | Those who did not take it. A poor stand-in: 20% with a high rating against 80% |
| The way in: what leads to the action **and** to the result? | The earlier rating |
| The way out: who is no longer in the data? | People who left the company during the year. Ask for the number |
| The result itself: was the group chosen for being extreme? | Not in this case. In the shop visits, yes |
| Do the dates fit? | Course in March, promotions in November. Yes |
| After comparing like with like, how much is left, and with what margin? | 0, with 16 points either way |
| How strong would a hidden cause have to be? | 4.4 times in both arms. The rating has 4 and 6 |
| Can I draw lots for who starts first? | Yes: 60 nominees, 30 places |
| What does it cost to act wrongly, and not to act? | A year of budget; a course that may be good, cut |
| Which verb fits today? | "Those who take it are promoted more often. The earlier rating explains the difference" |

**When not to use it.** Faced with a risk to people, protect first and investigate later. If the decision needs only a prediction, such as next Saturday's rota, you can do without the cause. If the action is cheap and reversible, do it and measure, instead of debating. And if nobody will change anything because of the answer, spare everyone the meeting.
