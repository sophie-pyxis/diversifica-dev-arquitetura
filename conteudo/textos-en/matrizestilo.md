# ideia
## A matrix answers a smaller question than it seems
The Ipê record says "modules won, 30 to 29". It looks like an answer about architecture. It is an answer about the record: *with these weights and these scores, which sum is larger?* Between the two lie three different jobs, and the same table tends to be used for all of them.

| Job | The question | What it produces | The typical mistake |
|---|---|---|---|
| Eliminate | Which option breaks a condition that is not negotiable? | A shorter list | Scoring the condition, and letting it be compensated |
| Rank | With what we agreed, who adds up to more? | An order and a distance | Reading the order and forgetting the distance |
| Test | How wrong would we have to be for the order to change? | A short list of what is still unknown | Moving one number only and saying "it is firm" |

[aula:tradeoff] deals with the second job from the inside: what a weight means, why a dominated option never wins, how a poor competitor changes the winner and at which weight, taken alone, the choice flips. Here those sums are a starting point. The subject of this lesson is the third job, when the rows of the table are **styles** and somebody has to decide whether to trust the result.

## Firm does not mean right
A choice can withstand every change of weight and be wrong, because a criterion was missing. Another can flip at a breath and be excellent, because the top two are equally good. The two words need to be kept apart.

::: definicao Margin, worst case and firm choice
The **margin** is the difference between the total of the first option and that of the second. The **worst case**, for a size of error agreed beforehand, is the smallest margin obtained when all the numbers are wrong at once, within that size, against the first. The choice is **firm for that error** when the margin in the worst case is still positive.
:::

Notice the "for that error". Saying "the choice is firm" without saying firm against what is saying little. "Firm for an error of half a point in every score" is a sentence somebody can contest.

There is another confusion of names, and it gets in the way of talking to people who build models in other fields. Andrea Saltelli and colleagues separate two questions. **Uncertainty analysis** asks how uncertain the result is. **Sensitivity analysis** asks **which** inputs are responsible for that uncertainty [@saltelli2019, p. 2-3]. In economics, they note, the second name is used for the first question [@saltelli2019, p. 10]. In architecture meetings too. The lesson's sentence, "move the weights and see whether it changes", mixes the two, and that does no harm as long as both get done: first *does it change?*, then *because of whom?*.

## A row with a style in it is a strange kind of row
A table of laptops compares finished objects, which exclude one another and have already been measured. A table of styles has none of those three guarantees.

**Styles do not exclude one another.** You can have modules inside and a notice by event at one edge. [aula:outrosestilos] shows the sum for choosing by part. Before you compare three rows, ask whether the fourth, a mixture with a written boundary, would not be the best.

**The score does not belong to the style.** The 1 for operation that services received describes the Ipê chain today, with no on-call. In a company with on-call and a delivery pipeline in place, the same style would get 3. Whoever copies the score from a catalogue copies somebody else's company. What lies behind those ready-made scores is in [aula:estilos].

**The score is a promise.** Mikael Svahnberg and Claes Wohlin insist on two words when they present their method: what is measured is the **perceived** potential. The detailed design, the implementation and even the organisation of the team can take the system away from what the style promised [@svahnberg2005, p. 4-5 of the file].

The first practical rule of the lesson comes out of this. **Do not put the name of a style in the row. Put a concrete design, with the team that will look after it.** "Services" has no operation score. "Four services at the provider we already use, looked after by Omar and one other person, with no on-call until March" has one.

## Twenty years of attempts to automate the choice
The wish to turn the choice of a style into a calculation is old, and what each attempt added helps to show what was left out.

| Work | What it adds to the sum | How the numbers are born |
|---|---|---|
| Svahnberg and colleagues, Sweden, 2003 | Measuring disagreement and using it as a meeting agenda [@svahnberg2003] | Pairwise comparison, by professionals |
| Babu and colleagues, India, 2010 | Letting the criteria influence one another, with a network instead of a tree [@babu2010, p. 1-3] | An online questionnaire [@babu2010, p. 5] |
| Santos, Federal University of Rio de Janeiro, 2020 | Changing the weights by the profile of the person asking, to find the most critical service [@santos2020] | Several criteria, compared in pairs |

All of them call the result decision support, and the first is the most careful about it: the recommendation is there to spark the conversation, and should not be used without reflection [@svahnberg2005, p. 4 of the file]. In the parts we read of the three, the evaluation stops at the moment of choice. None goes back years later to ask whether the chosen system behaved as the score said. The absence is understandable, because the study would take years. It also limits what can be promised: **the matrix organises a judgement, and nobody has shown that it improves it**. [aula:tradeoff] gathers the little that has been measured.

## What a good matrix delivers
It delivers three sentences, and only the first has a winner.

1. "With what we agreed, modules are in front by one point."
2. "The order changes if release counts 6, if operation counts 2, or if any score for modules is one point too high."
3. "What is most worth finding out is how many days a change waits, because that decides the weight of release."

The second sentence holds a surprise. Estela asked about release, and everybody looked at release. Nobody asked about the weight of operation, which Omar defended. It is also one point away from the flip. The next part starts there.

# imagine
## The two flats teach the question and hide who is going to live there
**Where the comparison is right.** The value of quiet was not in the spreadsheet or in the person's head. It appeared when they saw that the choice depended on it. It is the best service a matrix provides: turning "I do not know which" into "I do not know how much quiet is worth".

**Where it misleads.** A flat can be visited beforehand. You close the window and listen. A style only lets you hear the noise after months of building work. The equivalent of the visit is a small experiment, and the part "Break it on purpose" discusses what it can and cannot answer.

**What it hides.** Whoever chooses the flat sleeps in it. At Ipê, Estela approves the weight, Omar wakes up to the phone and Graça looks at the person who is ill while the screen spins. They are three different kinds of quiet, and the spreadsheet has a single column.

# preveja
## Moving one weight at a time feels prudent and leaves almost everything out
Before you read on, predict. The Ipê scores stay still. Each of the three weights can go up by 1, down by 1 or stay. That makes 27 combinations. In how many do modules stay in front?

Whoever moves only one at a time sees six cases, besides the starting one.

| Weight that changes | Down 1 | Up 1 |
|---|---|---|
| Release, today 5 | modules, by 3 | **services, by 1** |
| Operation, today 3 | **services, by 2** | modules, by 4 |
| Speed, today 2 | tie | modules, by 2 |

Two cases flip and one ties. The program counts all 27.

```python rodar
from itertools import product

weights = (5, 3, 2)
modules, services = (2, 4, 4), (4, 1, 3)


def margin(w):
    return sum(p * (a - b) for p, a, b in zip(w, modules, services))


def count(step):
    board = {"modules": 0, "tie": 0, "services": 0}
    for move in product((-step, 0, step), repeat=3):
        f = margin([p + t for p, t in zip(weights, move)])
        name = "modules" if f > 0 else "services" if f < 0 else "tie"
        board[name] += 1
    return board


print("one point: ", count(1))
print("half point:", count(0.5))
```

With one point, modules stay in front in 15 of 27. The picture of "it only flips if release counts 6" was optimistic: it saw one corridor, and the building has other floors.

The habit of moving one at a time is common among highly trained people. Saltelli and colleagues read the 280 most cited articles on sensitivity analysis in 19 fields, published between 2012 and 2017. Of the sensitivity analyses, 42% moved one input at a time [@saltelli2019, p. 18-22]. They list the reasons, and several are likeable: the person trusts the starting point and, if only one thing changed, it is clear what caused the effect. One is less likeable. Moving everything may show a result that is too wide, which the owner of the problem does not want to hear [@saltelli2019, p. 12-13].

The authors make a reservation that matters a lot to us: if the model is linear, one at a time is enough [@saltelli2019, p. 23]. The weighted sum is linear in the weights. So why did it fail here? Because our question is not "how much does the margin change". It is "who wins", and **winning is a sign, not a quantity**. Small effects that flip nothing alone can flip it together. The good news is that, because it is linear, there is an exact short cut, and the part "Line by line" proves it.

## The scores start to agree with the favourite before the room notices
Imagine that the Ipê scores were given in this order: first, everything about modules; then, everything about services. By the second round, somebody already had a liking for modules. Does that move the scores?

Dan Simon, Daniel Krawczyk and Keith Holyoak gave volunteers the choice between two job offers and measured, before, during and after, how much each feature appealed to them. The preferences kept changing to match the choice. The features of the winning offer came to be worth more than they had been at the start, and those of the losing one, less. And the shift came **before** the commitment to the choice [@simon2004].

Translate that to the room. The person does not falsify the score. They come to think, sincerely, that speed matters slightly more, because the option they are warming to is fast. Weights and scores stop being inputs to the decision and become part of it.

Edward Russo brings together the studies on this distortion and offers two useful pieces of information. The first: people do not notice. When he explained the effect to participants and asked them to estimate their own, the estimate had almost no relation to the real size [@russo2018]. The second: there are two ways to reduce it in part. Show all the information at once, instead of in a queue. And assess each piece of data **before**, and separately from, the decision it will feed [@russo2018].

A caution about method. Martine Nurek and Olga Kostopoulou asked 50 family doctors to think aloud in front of cases. Spoken support for the favourite diagnosis did not change with the type of scale used, and criticism of the rival did [@nurek2016]. The effect exists, and the way of measuring also pushes the result.

For our sheet, this becomes four cheap rules. The link with architecture belongs to the lesson, and none of these studies tested it.

1. **Fill it in by column.** Give the operation score to all three styles, then the speed score to all three. Whoever fills it in by row builds a favourite.
2. **Steps and weights before scores, and no total on the screen until the end.** Whoever has seen the total knows which weight would change it. The order is debatable, and the part "Line by line" explains why.
3. **Write alone, show together.** The average of four equal scores said aloud is the score of the first person who spoke.
4. **Write what would make the score different.** "I gave 1 for operation because there is no on-call" can be checked. "I gave 1" cannot.

## Experts do not agree about styles, and the disagreement has an address
Another prediction that fails: "if we call experienced people, the scores will match".

In the study by Svahnberg and Wohlin, eight experts compared five styles on six qualities. There was agreement, for the most part, on three of the styles and three of the qualities. On maintainability and reliability there was mostly disagreement [@svahnberg2005, p. 15 of the file]. [aula:outrosestilos] tells the case of the microkernel, the style that divided the group most.

What makes this study worth reading is where the disagreement goes. The authors do not take the average and move on. They use the spread to find **where** to talk. Instead of "we discuss the matrix for two hours", the meeting receives a short list: this score, for this style, divided the room.

The same idea was tested with a company. Danaher Motion Särö, in Sweden, makes programs for vehicles that carry loads by themselves in factories. Thirteen professionals compared three candidate architectures on five qualities. Each person spent about one hour on the questionnaire and three hours in the meeting [@svahnberg2003, p. 9-11 of the file]. That is 52 hours of work, adding everybody up.

The meeting dealt with twenty questions. Ten had come out of a formula that measures the spread of the answers, and those were the ones that produced conversation. The other ten, chosen by looking at the charts, mostly had one or two people outside the majority and ended in a comment. Several questions became investigations. And there was a surprise: architecture C, which nobody expected to see doing so well, opened the discussion about combining parts of it with B, the first-placed one [@svahnberg2003, p. 11 of the file].

It is a single case, told by those who created the method, and people's confidence went up, which does not show that the choice was good. Keep the design of the meeting. The most useful product of the matrix was the agenda.

# rodar
## The map of all the weights fits on one sheet
The meeting discussed one weight. You can look at all of them at once. Suppose the room has ten points to share among the three criteria, with at least one for each. There are 36 ways of sharing. The drawing shows who wins in each one.

```svg alt="Triangular map with 36 ways of sharing ten points. Modules win in 27, on the left and at the top. Services win in 8, in the bottom right corner. One is a tie. The record, with release 5 and operation 3, is right next to the border" legenda="To the right, release counts more. Upwards, operation. Speed takes what is left of the ten points. See how far the frame is from the border."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">operation</text><text x="26" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><rect x="44" y="36" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="56" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="88" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><rect x="44" y="68" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="88" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="68" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="88" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="120" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><rect x="44" y="100" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="100" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="100" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="44" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="132" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="184" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="44" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="212" y="164" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="231" y="184" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><text x="26" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="44" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="212" y="196" width="38" height="28" rx="5" fill="#173a30" stroke="#facc15" stroke-width="4"/><text x="231" y="216" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="254" y="196" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="273" y="216" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><text x="26" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="44" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="228" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="189" y="248" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="212" y="228" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="231" y="248" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="254" y="228" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="273" y="248" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="296" y="228" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="315" y="248" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><text x="26" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="44" y="260" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="63" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="86" y="260" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="105" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="128" y="260" width="38" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="147" y="280" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">M</text><rect x="170" y="260" width="38" height="28" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="189" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">=</text><rect x="212" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="231" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="254" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="273" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="296" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="315" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><rect x="338" y="260" width="38" height="28" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="357" y="280" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">S</text><text x="63" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="105" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="147" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="189" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="231" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="273" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="315" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="357" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="212" y="334" font-size="15" fill="#a9b7c6" text-anchor="middle">release</text><text x="388" y="60" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">M: modules, 27</text><text x="388" y="84" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">S: services, 8</text><text x="388" y="108" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">frame: the record</text></svg>
```

Modules win in 27, services in 8, and one is a tie. Events do not appear in any: they are worse than services on all three criteria, and an option like that never wins.

The map says three things that the sum did not.

**Where the room is.** The Ipê record (5, 3, 2) is right next to the border. Another company, with weights (3, 5, 2), would be well inside the modules area, and the same record, with the same scores, would deserve a different degree of trust.

**In which direction the flip lies.** From there, moving one point leads to services in three ways: from operation to release, from speed to release, or from operation to speed. In two of the three, the one losing the point is operation. Whoever defends it is holding the choice in place. Omar should know that before he steps out to take a call.

**What is not worth discussing.** No way of sharing favours events. If somebody in the room still believes in them, the subject is the score, or a missing criterion, and not the weight. At Ipê one is missing: nobody put on the sheet "how many new systems will want to know about each sale".

Do not read 27 out of 36 as a 75% chance of being right. The count treats all the ways of sharing as equally reasonable, and management does not think so. The map shows **position**, not probability.

## Four people, four maps, and an average that hides the quarrel
Ask each person in the meeting to share out the ten points alone. The numbers are invented, in the spirit of what each one says.

| Who | Release | Operation | Speed | Who wins | By how much |
|---|---|---|---|---|---|
| Estela, management | 7 | 1 | 2 | services | 9 |
| Omar, operations | 2 | 7 | 1 | modules | 18 |
| Lian, team 2 | 6 | 2 | 2 | services | 4 |
| Graça, counter | 2 | 2 | 6 | modules | 8 |
| **Average** | 4.25 | 3 | 2.75 | modules | 3.25 |

The average hands it to modules with some room to spare. The room is split down the middle. Whoever takes only the last row to the board is telling the truth about the sum and hiding the meeting.

Notice who decides the size of the margin. Omar alone weighs more in the result than Estela and Lian together, because his distance is greater. That is not unfair in itself. It is something the group needs to see. Show the four rows and ask one question per person: *what do you know that the others do not?* Lian knows that his part was ready one Tuesday and went out the following Friday week. That is the missing data, and no average would bring it.

## A margin of one point does not survive rounding
Graça gave modules a 4 for speed. If the scale had decimals, she might have said 3.7, or 4.3. Every whole number on the sheet hides a rounding of up to half a point either way. That is already an error, even if nobody got anything wrong.

Suppose the true scores lie anywhere in that range, with the same chance, and that one has nothing to do with another. The weights stay still. How often is the first on the sheet really the first?

```python rodar
from collections import Counter

weights = (5, 3, 2)
# deviation of a score, in twentieths: -0.45 to +0.45
deviations = range(-9, 10, 2)


def sum_of_errors():
    dist = Counter({0: 1.0})
    for p in weights:
        for sign in (1, -1):  # score of one, then of the other
            new = Counter()
            for v, chance in dist.items():
                for d in deviations:
                    new[v + sign * p * d] += chance / 10
            dist = new
    return dist


errors = sum_of_errors()
for margin in (1, 2, 3, 4, 5, 6):
    firm = sum(c for v, c in errors.items() if 20 * margin + v > 0)
    print(f"margin {margin}: really in front {100 * firm:.0f}% of the time")
```

```svg alt="Bars. With a margin of 1 point, 64 per cent. With 2, 77. With 3, 87. With 4, 94. With 5, 98. With 6, 99. The dashed line marks 50" legenda="Compare the first bar with the coin line. In green, the margins above 90%. Result of the program above, for weights 5, 3 and 2."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">really in front, in %</text><path d="M20 226H388" stroke="#a9b7c6" stroke-width="2"/><rect x="28" y="111" width="48" height="115" fill="#fb8b8b"/><text x="52" y="132.8" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">64</text><text x="52" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="88" y="87" width="48" height="139" fill="#fb8b8b"/><text x="112" y="109.4" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">77</text><text x="112" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><rect x="148" y="69" width="48" height="157" fill="#fb8b8b"/><text x="172" y="91.4" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">87</text><text x="172" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><rect x="208" y="57" width="48" height="169" fill="#34d399"/><text x="232" y="78.79999999999998" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">94</text><text x="232" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><rect x="268" y="50" width="48" height="176" fill="#34d399"/><text x="292" y="71.6" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">98</text><text x="292" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><rect x="328" y="48" width="48" height="178" fill="#34d399"/><text x="352" y="69.79999999999998" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">99</text><text x="352" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><path d="M20 136H388" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">margin on the sheet, in points</text><text x="200" y="292" font-size="15" fill="#facc15" text-anchor="middle">dashed line: tossing a coin, 50</text></svg>
```

With a margin of one point, the first-placed option is really in front 64% of the time. It is slightly better than a coin. To get past 90%, the margin has to be four points, in a total of thirty.

The assumption of independence is generous. If the same person gave all the scores and likes modules, the errors go the same way, and the sum gets worse. So use the number as a **floor for suspicion**: below four points, with these weights, treat it as a tie, whoever filled it in.

With other weights, the limit changes, and you can find it without a program. Each rounded score has an uncertainty with variance $1/12$. The margin joins two scores per criterion, multiplied by the weight, and the variances add up:

$$ \sigma = \sqrt{2 \cdot \frac{1}{12} \sum_k w_k^2} = \sqrt{\frac{\sum_k w_k^2}{6}} $$

For Ipê, $\sum_k w_k^2 = 25 + 9 + 4 = 38$, and $\sigma \approx 2.5$. If the sum of the errors behaves more or less like a bell curve, 90% certainty calls for a margin of $1.28\,\sigma \approx 3.2$. As the sheet only has whole margins, the limit is 4, the same one the program found.

The formula tells you something else. With five criteria of weight 2, the sum of the weights is still 10, and $\sigma$ falls to 1.8. **Sharing the decision among more, different criteria reduces the noise of rounding.** Only that of rounding. If whoever filled it in likes modules and gave them 0.3 extra in every score, the margin gains $0.3 \times 10 = 3$ points with three criteria or with thirty. Error with no direction cancels out when you add. Error with a direction accumulates. That is why a matrix with forty rows gives a feeling of precision it does not have: it cleaned up the small error and kept the large one.

There is also an effect of choosing the largest among several. With many options that are almost equal, the first-placed one tends to be the one that was lucky in its scores, and its total disappoints later. [aula:adrmodelo] shows the sum.

What to do with a declared tie is in the first pass: choose the one that is cheapest to undo and agree on the measurement. What this sum adds is the limit, written down beforehand. "A tie is anything below four" holds if it was agreed before adding up. Afterwards, it is a defence.

## The same mean, the same margin, and only one of them is worth measuring
Estela asked how many days a change waits. Two weeks of measuring delay the work. Are they worth it? The matrix does not answer, because it treats uncertainty as distance to the flip. The other side is missing: **how much is lost if the choice is wrong**.

Put money in. The numbers are invented, in thousands of pounds a year. Each day of waiting per change costs 24. Staying with modules costs $24 \times D$, where $D$ is the mean wait. Going to services costs 120, with on-call and a pipeline, whatever the wait. The two tie at $D = 5$, which is the limit Estela put in the record.

Now imagine two companies. Both believe that the mean wait is 4.9 days. Both have modules in front by 2.4.

| | What each one believes | Modules, on average | If it knew beforehand | How much knowing is worth |
|---|---|---|---|---|
| Ipê | 1 day (30%), 4 days (40%) or 10 days (30%) | 117.6 | 81.6 | **36.0** |
| Neighbour | 4.6 days (50%) or 5.2 days (50%) | 117.6 | 115.2 | **2.4** |

The column "if it knew beforehand" switches, in each case, to the cheaper option. At Ipê: $0.3 \times 24 + 0.4 \times 96 + 0.3 \times 120 = 81.6$. At the neighbour: $0.5 \times 110.4 + 0.5 \times 120 = 115.2$.

```svg alt="Two panels with the same mean, 4.9 days. In Ipê, bars at 1, 4 and 10 days, and knowing is worth 36. In the neighbour, two bars at 4.6 and 5.2, next to the tie line, and knowing is worth 2.4" legenda="The colour says who wins in each case, and the height, the chance. In the neighbour, the colour keeps changing and it costs almost nothing. In Ipê, the pink bar is far from the line: there the mistake is expensive."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Ipê</text><text x="388" y="24" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">knowing is worth 36</text><path d="M30 110H388" stroke="#a9b7c6" stroke-width="2"/><path d="M200 36V116" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="60" y="74" width="24" height="36" fill="#34d399"/><rect x="156" y="62" width="24" height="48" fill="#34d399"/><rect x="348" y="74" width="24" height="36" fill="#f472b6"/><text x="40" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="104" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="168" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="232" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="296" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="360" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="12" y="162" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Neighbour</text><text x="388" y="162" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">knowing is worth 2.4</text><path d="M30 248H388" stroke="#a9b7c6" stroke-width="2"/><path d="M200 174V254" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="183" y="188" width="9" height="60" fill="#34d399"/><rect x="202" y="188" width="9" height="60" fill="#f472b6"/><text x="40" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="104" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="168" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="232" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="296" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="360" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="200" y="292" font-size="15" fill="#a9b7c6" text-anchor="middle">days of waiting; dashed: tie, 5</text><rect x="60" y="304" width="14" height="14" rx="2" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="80" y="317" font-size="15" fill="#e6edf3" text-anchor="start">modules</text><rect x="220" y="304" width="14" height="14" rx="2" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="240" y="317" font-size="15" fill="#e6edf3" text-anchor="start">services</text></svg>
```

Both are at the same distance from the flip. The neighbour's choice is even more **likely to flip**: half of its possibilities change the winner, against 30% at Ipê. And measuring there is worth almost nothing because, flip or no flip, the difference is small. At Ipê, the smaller chance hides a large error.

James Felli and Gordon Hazen made this criticism of the usual sensitivity analysis in medical decisions. The common measures look only at whether the decision changes. They ignore the size of what is gained or lost by the change, which is often small, and so they overstate sensitivity. The authors propose using the value of perfect information, which joins the two things [@felli1998]. The definition and other uses of that value are in [aula:caso]. Whoever will not give percentages to the futures can compare the options by their largest regret, which uses none; the example is in the same lesson.

Translated for the record: **"it is close to flipping" tells you to talk; "it is an expensive mistake if it flips" tells you to measure**. They are different queues. If measuring the wait costs 10 thousand in delay, Ipê should measure, and the neighbour should choose today and carry on.

# linhas
## Line 1: "weight 6" and "weight 5" exist only in company
One doubt holds up many meetings. If the weights add up to 10 and release goes to 6, do the others have to come down? The Ipê sheet let the sum go to 11. Does that change the result?

::: lema Weights only state proportions
Multiplying all the weights by the same positive number does not change the order of the options. So raising one weight while leaving the others still, and then putting the sum right, gives the same order as raising that weight and shrinking the others in the same proportion.
:::

::: demonstracao
If each weight $w_i$ becomes $c\,w_i$, with $c > 0$, every total becomes $c$ times what it was, and the order is kept. For the second part, let the weights be $(w_1 + t, w_2, \dots, w_n)$, with sum $S + t$. Dividing them by $S + t$ and multiplying by $S$ does not alter the order, by what has been proved. The result has sum $S$, and the weights $w_2, \dots, w_n$ all appear multiplied by the same factor $S/(S+t)$.
:::

The (6, 3, 2) of Estela's question is the same as 5.45, 2.73 and 1.82 in a total of ten. Nobody needs to redo the sum. What really changes is something else: shrinking the others *in the same proportion* is a choice. If release goes up because somebody took only from operation, the result is another one, and harsher on modules. At (6, 2, 2), services win by 4. **When somebody asks for more weight on a criterion, ask whose it comes from.**

## Lines 2 to 4: a score needs a sentence that somebody can prove wrong
"Operation: 1" cannot be checked now or corrected six months from now. The table swaps numbers for situations. It is a proposal for Ipê, and the limits are invented.

| Score | Separate release | Light operation | Fast answer |
|---|---|---|---|
| 4 | A team releases without telling anybody | Today's people look after it, in office hours | The counter gets the answer at once, without leaving the system |
| 3 | It gives notice, and does not wait | Needs one more alert | One trip over the network |
| 2 | It waits for a shared date, weekly | Needs on-call one day a week | Two or three trips |
| 1 | It waits for another team's part to be ready | Needs on-call every night | The answer comes later |
| 0 | It releases only with everybody stopped | Nobody here knows how to look after it | There is no guaranteed answer |

Writing the steps changes scores. The 3 for events on release describes somebody who "gives notice, and does not wait". And their 2 for speed does not hold: if the confirmation comes later, it is 1. Events were already last, and the correction does not change the winner. What remains is the habit of letting the sentence rule the number.

How to write steps that two people read the same way is the subject of [aula:rubrica].

::: debate Weights before the scores, or after?
**Before.** The studies on distortion show that a preference contaminates what comes after it. A weight agreed without knowing whom it favours is harder to bend. It is also what Russo suggests: assess each piece separately from the decision [@russo2018].

**After.** A weight makes sense only when you know the size of the difference. "Operation counts 3" may be a lot or a little, depending on whether the options go from "nobody notices" to "on-call every night" or only up to "one more alert". [aula:tradeoff] shows what happens when the range changes and the weight does not.

**Where each is right.** The second argument asks for the **range** to be known, not the options. Written steps resolve the deadlock. With the 0 and the 4 described, the question about weight is complete before any score: *how much is it worth to go from "nobody here knows how to look after it" to "today's people look after it", compared with going from "releases only with everybody stopped" to "releases without telling anybody"?* The order is then: steps, weights, scores, total. The reconciliation belongs to the lesson.
:::

## Line 5: the worst case is found criterion by criterion
The record shows the margin, 1. It remains to know how much error it can take when everything is wrong together. There are nine numbers on the sheet for two options: three weights and six scores. Testing all the combinations looks like a lot of work. There is an exact short cut.

::: teorema Error only in the weights, error only in the scores
Let $F$ be the margin, $w_k$ the weights and $d_k$ the difference between the scores of the first and the second on criterion $k$.

1. If each weight can be wrong by up to $\varepsilon$, the smallest possible margin is $F - \varepsilon \sum_k \lvert d_k \rvert$.
2. If each score can be wrong by up to $\delta$, the smallest possible margin is $F - 2\delta \sum_k w_k$.
:::

::: demonstracao
The margin is $\sum_k w_k d_k$. In the first case, replacing $w_k$ with $w_k + e_k$, where $\lvert e_k \rvert \le \varepsilon$, adds $\sum_k e_k d_k$. Each term is at least $-\varepsilon \lvert d_k \rvert$, and reaches that value when $e_k$ has the opposite sign to $d_k$. As each $e_k$ is chosen without depending on the others, all the terms reach the minimum at the same time.

In the second, the difference $d_k$ changes by at most $2\delta$: the score of the first goes down by $\delta$, and that of the second goes up by $\delta$. The margin loses $2\delta w_k$ on each criterion, again independently.
:::

At Ipê, $F = 1$ and the differences are $-2$, $3$ and $1$, with sizes adding up to 6. The weights can take an error of $1/6$ of a point each. The scores can take $1/(2 \times 10) = 0.05$. **Five hundredths of a point per score**, on a scale in which nobody used half a point.

The Danaher case shows the other extreme. By the published numbers, architecture B scored 0.475, and C, 0.338 [@svahnberg2003, p. 10 of the file]. We redid the sum. C is better only on cost, which counted 24.6%. For it to move in front, shrinking the others in the same proportion, cost would have to count 72%. A room discussing whether cost is 25% or 35% is not discussing the choice.

If weights and scores are wrong together, the sum is still separate for each criterion: in each one, work out the four products with the weight at its maximum and minimum and the difference at its maximum and minimum, and keep the smallest. Add up the smallest ones. The reason is that each criterion has its own weight and its own scores, and the product of two numbers that vary within ranges reaches its minimum at one of the four ends.

::: exemplo A margin that can take it
With the same weights, an option with scores (4, 3, 4) against another with (2, 2, 3) has a margin of 15. Let each weight be wrong by 1 point **and** each score by 0.25. The worst case is $4 \times 1.5 + 2 \times 0.5 + 1 \times 0.5 = 7.5$. With an error of half a point in each score, 4 are still left. This choice is firm, and you can say against what.
:::

## Line 6: one at a time may never find a winner
The theorem settles two options. With many, moving one weight at a time can hide a whole style. The example uses published numbers: the scores that the eight experts of Svahnberg and Wohlin gave to five styles on six qualities [@svahnberg2005, p. 19 of the file].

| | Microkernel | Blackboard | Layers | MVC | Pipes and filters |
|---|---|---|---|---|---|
| Efficiency | 0.274 | 0.186 | 0.110 | 0.121 | 0.309 |
| Functionality | 0.228 | 0.261 | 0.179 | 0.188 | 0.144 |
| Usability | 0.121 | 0.134 | 0.274 | 0.319 | 0.152 |
| Reliability | 0.207 | 0.103 | 0.270 | 0.239 | 0.180 |
| Maintainability | 0.124 | 0.171 | 0.283 | 0.198 | 0.225 |
| Portability | 0.194 | 0.077 | 0.366 | 0.157 | 0.207 |

The program runs two tests. In the first, it starts from equal weights and varies **one** of them from 0 to 100%, shrinking the others. In the second, it shares out ten points in every possible way.

```python rodar
from collections import Counter

scores = {
    "microkernel": (274, 228, 121, 207, 124, 194),
    "blackboard": (186, 261, 134, 103, 171, 77),
    "layers": (110, 179, 274, 270, 283, 366),
    "MVC": (121, 188, 319, 239, 198, 157),
    "pipes, filters": (309, 144, 152, 180, 225, 207),
}


def winner(weights):
    return max(scores, key=lambda e: sum(p * n for p, n in zip(weights, scores[e])))


def one_at_a_time():
    found = Counter()
    for k in range(6):
        for pct in range(0, 101, 5):
            weights = [(100 - pct) / 5] * 6
            weights[k] = pct
            found[winner(weights)] += 1
    return found


def share(points, parts):
    if parts == 1:
        yield (points,)
        return
    for x in range(points + 1):
        for rest in share(points - x, parts - 1):
            yield (x,) + rest


one = one_at_a_time()
every = Counter(winner(p) for p in share(10, 6))
total = sum(every.values())
for e in scores:
    print(f"{e:16} one at a time: {one[e]:3}   all: {100 * every[e] / total:4.1f}%")
```

The microkernel never appears in the one at a time test. Whoever stopped there would cross it off the list. It wins in 6% of the ways of sharing, and you can guess which: those that value efficiency **and** functionality together. On efficiency alone it loses to pipes and filters. On functionality alone it loses to the blackboard, an arrangement in which several parts read and write in the same place. On the two added together, it is the best: $0.274 + 0.228 = 0.502$, against 0.453 and 0.447.

It is the portrait of a good option in the middle, and the most common test does not see it.

There is a geometrical argument for this getting worse with more criteria. Saltelli and colleagues compare a cube with the sphere that fits inside it, because moving one at a time never leaves the sphere. In three dimensions, the sphere takes up about half of the cube. In ten, 0.25% [@saltelli2019, p. 11-12]. A matrix with ten criteria and a one at a time test examined a tiny part of what could happen.

```svg alt="Grid of 25 pairs of weights, with release from 3 to 7 and operation from 1 to 5. A yellow cross marks the nine cases of the one at a time test. The worst value on the cross is minus 5, and the worst on the grid, in the corner, is minus 9" legenda="The number is the margin of modules, with speed at 2. Look for the worst case inside the cross and then in the bottom right corner."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">operation</text><text x="60" y="61" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="80" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="106" y="60" font-size="15" fill="#34d399" text-anchor="middle">+11</text><rect x="138" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="164" y="60" font-size="15" fill="#34d399" text-anchor="middle">+9</text><rect x="196" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="222" y="60" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+7</text><rect x="254" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="280" y="60" font-size="15" fill="#34d399" text-anchor="middle">+5</text><rect x="312" y="36" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="338" y="60" font-size="15" fill="#34d399" text-anchor="middle">+3</text><text x="60" y="103" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="80" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="106" y="102" font-size="15" fill="#34d399" text-anchor="middle">+8</text><rect x="138" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="164" y="102" font-size="15" fill="#34d399" text-anchor="middle">+6</text><rect x="196" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="222" y="102" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+4</text><rect x="254" y="78" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="280" y="102" font-size="15" fill="#34d399" text-anchor="middle">+2</text><rect x="312" y="78" width="52" height="36" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="1.5"/><text x="338" y="102" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="60" y="145" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="80" y="120" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="106" y="144" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+5</text><rect x="138" y="120" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="164" y="144" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+3</text><rect x="196" y="120" width="52" height="36" rx="5" fill="#173a30" stroke="#facc15" stroke-width="3.5"/><text x="222" y="144" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><rect x="254" y="120" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="280" y="144" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−1</text><rect x="312" y="120" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="338" y="144" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−3</text><text x="60" y="187" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="80" y="162" width="52" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><text x="106" y="186" font-size="15" fill="#34d399" text-anchor="middle">+2</text><rect x="138" y="162" width="52" height="36" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="1.5"/><text x="164" y="186" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><rect x="196" y="162" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="222" y="186" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−2</text><rect x="254" y="162" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="280" y="186" font-size="15" fill="#f472b6" text-anchor="middle">−4</text><rect x="312" y="162" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="338" y="186" font-size="15" fill="#f472b6" text-anchor="middle">−6</text><text x="60" y="229" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="80" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="106" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−1</text><rect x="138" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="164" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−3</text><rect x="196" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#facc15" stroke-width="3.5"/><text x="222" y="228" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">−5</text><rect x="254" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="280" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−7</text><rect x="312" y="204" width="52" height="36" rx="5" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><text x="338" y="228" font-size="15" fill="#f472b6" text-anchor="middle">−9</text><text x="106" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="164" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="222" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="280" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="338" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="222" y="286" font-size="15" fill="#a9b7c6" text-anchor="middle">release</text><text x="222" y="310" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">yellow frame: one at a time</text></svg>
```

The remedy needs no program. **Test the corners that somebody would defend.** Ask each person in the room for their own way of sharing, as in the table of the four people. They are real combinations, with an owner, and tend to lie far from the centre.

## After line 6: the second round is for inventing a row
The record ends with a question about weight. There is another that yields more: *what new row would beat all of these?*

Stuart Pugh, who gave his name to a matrix widely used in engineering, worked like this, in rounds. Daniel Frey and colleagues simulated on a computer a team that works this way. Between one round and the next, it can combine two candidates: it takes one of the best and looks for another that is strong exactly where the first is weak [@frey2008, p. 51]. Their conclusion is that a couple of combinations born from reading the matrix are worth more than all the care taken over the consistency of the sum [@frey2008, p. 56]. It is a model, with strong assumptions: in it, the combination inherits the best of both sides, and the authors warn that in real life not every mixture is possible.

The same simulation brings a number about error. If the uncertainty in assessing is the same size as the difference between the options, choosing the one with the highest estimated value delivers on average about 75% of what the best would deliver [@frey2008, p. 54]. The sum may be perfect and the choice may lose a quarter of the value, because the input was poor.

Do the exercise with Ipê. Read the sheet by column and look for opposite pairs. Modules are strong on operation and speed, and weak on release. What services have that is good on release comes from **one** thing: each team releases alone. Is there a way to release parts separately while keeping a single system? There are a few, such as leaving the new part switched off until the right time, and [aula:branchabs] deals with them. If that takes the release score of modules from 2 to 3, the total goes to 35, with no on-call at all.

The discussion between 30 and 29 used up an hour. The row that makes 35 was not on the sheet.

# quebre
## How much would on-call have to count for the sum to work?
The impossible option won because on-call was left in the footnote. A practical person suggests: "make on-call a criterion, with a really high weight". How high would be high enough?

Suppose that whoever meets the condition gets 4 and whoever does not gets 0, with weight $P$. Failing it costs $4P$. The other criteria, with weights adding up to $W$ and scores from 0 to 4, can give back at most $4W$. To guarantee that no future score makes up for the failure, you need $P > W$. At Ipê with release at 6, $W = 11$: on-call would have to count more than **all the other criteria put together**.

A criterion that counts more than the rest added up is no longer a criterion. It is a filter in disguise, with one drawback: in the next matrix, somebody adds two rows, $W$ grows, and the protection disappears without warning. A filter written as a filter does not age like that.

But the filter deserves a question too, and it is usually missing: *does this condition belong to the world or to the budget?* "Controlled medicines must be registered" belongs to the world. "We have no on-call" belongs to the budget, and has a price: the proposal in the first pass mentioned 6 thousand a month. Treat the second like this: take the option off the list and, beside it, write what it costs to bring it back. It is 72 thousand a year. The board may find that cheap. If the option disappears without the price, nobody will have turned anything down, because nobody knew.

## A matrix with six criteria, weights and a winner
In 2012, the United States nuclear agency, the NNSA, had to review the choice of a facility to process uranium. The previous design was from 2007, estimated at between 1.4 and 3.5 billion dollars, and costs had risen a great deal. The team did a new analysis of alternatives. There were six alternatives, six criteria, weights in percentages and a commercial program that compared each alternative with all the others. The one with the highest score won. The approved range was 4.2 to 6.5 billion [@gao2014, p. 11 and 28].

Seen from a distance, it is a well-made matrix. The watchdog of the US Congress, the GAO, read the papers [@gao2014, p. 27-28].

- The bulk of the analysis was done in **three days**.
- The six alternatives were variations of the same idea, a single building. According to the project's people, the team was "wedded" to it.
- Carrying on as before was not considered.
- The benefits of each alternative were not quantified.
- Nobody tested what happened to the estimates if the main assumptions changed.

In December 2013, an independent review by the Department of Defense estimated the chosen alternative at 9.8 billion, over 50% above the top of the range. In the same month, those in charge proposed something else: smaller, separate buildings. In April 2014, a peer review recommended something similar. The family of solutions that the matrix had not looked at became the plan [@gao2014, p. 11-12].

```svg alt="Three rows. In 2007, a range of 1.4 to 3.5 billion. In 2012, of 4.2 to 6.5. In 2013, a point at 9.8" legenda="The two ranges were estimated by the agency, and the point by outsiders. The 2012 matrix chose the best of six versions of the same idea. Data from GAO (2014, p. 11)."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">estimated cost, in billions of dollars</text><text x="20" y="50" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2007</text><rect x="69" y="58" width="74" height="26" rx="4" fill="#6aaeff"/><text x="105.75" y="77" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">1.4 to 3.5</text><text x="20" y="112" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2012</text><rect x="167" y="120" width="80" height="26" rx="4" fill="#facc15"/><text x="207.25" y="139" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">4.2 to 6.5</text><text x="20" y="174" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2013, independent review</text><circle cx="363" cy="194" r="9" fill="#fb8b8b"/><text x="347.0" y="200" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">9.8</text><path d="M20 214H388" stroke="#a9b7c6" stroke-width="2"/><path d="M20 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M90 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="90" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><path d="M160 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="160" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><path d="M230 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="230" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><path d="M300 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><path d="M370 210v8" stroke="#a9b7c6" stroke-width="2"/><text x="370" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text></svg>
```

What did the matrix do wrong? Almost nothing. It compared well six versions of the same answer. **The mistake was in the list of rows, and no sum about weights would find it.** The test of the corners, the rounding and the value of knowing more all work inside the table.

The GAO compared three of the agency's analyses with 24 best practices. The best of them met 11, and the uranium one, 6 [@gao2014, p. 22 and 27]. Four practices suit a choice of style with almost no adaptation [@gao2014, p. 14-15]:

1. do the analysis without a solution decided in advance;
2. include the alternative of carrying on as before;
3. record why each option was eliminated;
4. test the estimates against risks and changes in the assumptions.

::: limite What this case does not prove
It does not prove that a better analysis would have avoided the rise in cost: one-of-a-kind nuclear buildings are hard for anybody to estimate. Nor does it say that the separate buildings turned out better; the report is from 2014 and stops there. And the assessor has a role: the GAO exists to find faults. What it documents is that the table was complete and the search was not.
:::

The question for your sheet: *if every row were forbidden tomorrow, what would we do?* If the answer is a row that was not there, the matrix started too soon. At Ipê, the three rows are three styles for a **new** system. Nobody wrote "mend what we have".

## The method's alarm went off, and the sum carried on
Methods more elaborate than the sum come with built-in alarms. They protect only those who look. An article from 2010 serves as an example, because it published all the numbers.

The authors compare four styles for a small and famous program, which builds an index of words. They use a network of pairwise comparisons: "pipes and filters is 9 times better than layers on performance", and so on. This type of method works out an index of how inconsistent the answers are. The article itself gives the limit: 0.08 when there are four options, and above it the comparison must be excluded or done again [@babu2010, p. 3]. Three pages later, the performance table appears with an index of **0.245** and goes into the sum [@babu2010, p. 6].

Pipes and filters win, with 0.067, against 0.051 for a design based on data types. Their highest score, on performance, comes from the table that the alarm condemned. The article does not test what would happen without it and states that the result is better than that of other approaches, without showing a comparison [@babu2010, p. 7].

We redid the case with the most ordinary sum, using the weights and the scores of the survey that the article publishes. Pipes and filters make 166, and data types, 148. The winner is the same. The lesson is not that the answer was wrong. **A seven-page calculation and a one-minute one arrived at the same place, and the longer one gave the impression of having proved more.**

Take two questions to any matrix whose method has a name of its own: *what alarm does this method have, and what did it flag?* And: *does the one-minute sum give the same winner?* If it does, use the short one. If it does not, the difference between the two is the subject of the meeting.

## The score changed because the company changed
The first pass warns: with a score of 2 for operation, services win at the current weight. It is 32 to 30. That makes the operation score something you can **buy**, and not a fact about services.

Put the same sheet on two dates. The numbers are invented.

| | Today | A year from now, with on-call and a pipeline |
|---|---|---|
| Modules: release, operation, speed | 2, 4, 4 | 2, 4, 4 |
| Services: release, operation, speed | 4, 1, 3 | 4, 3, 3 |
| Modules total | **30** | 30 |
| Services total | 29 | **35** |

A matrix with one date only forces one answer only. With two, a path appears: modules with boundaries today, investment in operations during the year, and a date to redo the sheet. The order matters. Preparing operations serves both futures. Splitting into services before that serves one.

Beware of the optimism of the second column. It describes a company that does not exist yet, and whoever fills it in tends to be whoever wants to get there. Beside each future score, write who will produce it, with what money and by when. A future score without an owner is a wish.

## Three criteria, one worry
After the meeting, somebody improves the sheet: besides "separate release", they add "team autonomy", with weight 3. Modules get 2 and services, 4. The score goes to 41 to 36 for services.

Nobody changed their mind. The same worry went in twice. It is the relative, inside the matrix, of the two signs that tell the same story, from [aula:outrosestilos]. A short test: *can I imagine a style that does well on one of these criteria and badly on the other?* If nobody in the room can give the example, it is a single criterion with two names. The effect of the shape of the list on the weights is in [aula:tradeoff].

## The experiment answers the score, and sometimes erases the question
When one score decides, the honest way out is to test. Bruno Antognolli and Fabio Petrillo studied proofs of concept, the short experiments that serve this purpose. They searched the academic literature for anybody describing **how** to do them. Of 172 documents, none met the criterion. The articles told the result, not the process [@antognolli2026, p. 4].

The case they report teaches more than the definition. A bank compared two tools for controlling changes to tables. One did better on audit and on undoing changes. The team preferred the other, closer to what they already did. The experiment showed a third thing: with the changes written the way that team writes them, in plain SQL, the advantage in undoing **disappeared**, and both needed manual work. The one chosen was the team's favourite [@antognolli2026, p. 10].

Read it as a matrix. The score "undoes changes: better" was true on the data sheet and false in that house. No discussion of weights would have found that out.

There are two cases, assessed by those who created the method, and the authors ask for more validation [@antognolli2026, p. 14]. They also give a name to a common defect: the experiment that decides the architecture and leaves no record [@antognolli2026, p. 12]. A year from now, somebody will read "operation: 3" without knowing that a three-day test, with a tenth of the load, is behind the number.

An experiment on a style has limits of its own, and these belong to the lesson. It answers well questions about speed and about fitting in with what exists. It answers badly "how many days will a change wait", because waiting is born of three teams over months, and not of two people over two weeks. For that one, the good data is the past: open the list of changes for the last half-year.

## What a matrix that nobody will obey is for
Not every matrix exists to decide. Ann Langley followed the use of formal analysis in three organisations and found four purposes: to inform, to communicate, to direct and control, and to symbolise. Her conclusion is that analysis and conversation go intertwined, and not on opposite sides [@langley1989]. Use changes with who asks, who does it and who receives it.

This changes the question from "is the matrix honest?" to "what is this matrix for, and does everybody here know?".

| Purpose | When it is legitimate | When it deceives |
|---|---|---|
| To inform | The choice is still open | The choice has been made, and the room does not know |
| To communicate | Showing the board what the team has concluded, and saying that it has | Presenting as the result of the sum what was its starting point |
| To direct | Getting three teams to look at the same criteria | Using the criteria to silence those who disagree |
| To symbolise | Marking that the decision was treated with care | Being the only care there was |

A matrix made after the choice can be useful. It forces the price into writing. It only needs one line at the top: *"We already preferred modules. We filled in this sheet to look for reasons against."* And the reason against has to appear. An after-the-fact sheet with no contrary finding is propaganda.

## Three adjustments, all defensible
A big wheel on a seafront is going to replace the system that controls its cabins. There are two designs on the sheet: **A**, services rented from the group's parent company, and **B**, modules built by the in-house team. Anísio, an analyst on a contract until March, filled in the matrix. The wheel, the people and the numbers in this scene are fictional.

The folder kept the versions.

| Version | What changed, and the reason written down | A | B |
|---|---|---|---|
| 1 | first sheet | 20 | 29 |
| 2 | A's operation, from 1 to 3: "the group provides support" | 28 | 29 |
| 3 | Weight of cost, from 3 to 2: "the budget is already secured" | 26 | 26 |
| 4 | B's timing, from 3 to 2: "the team is on holiday in January" | 26 | 24 |

Between one version and the next there was a visit from Humberto, the director, always polite: "Would you take another look at that score?". At the fourth, he said: "now it is coherent".

Read the reasons calmly. All three are true. Nobody lied, and no score is absurd on its own. The test this lesson teaches, a sentence that someone could prove wrong, passes on all three lines.

### What stayed in the notebook
The defect lies in what was not changed. Anísio had two more doubts in his notebook, as good as the others. B's integration deserved 3, and not 2, because the ticket office already uses the same data. And A's cost deserved 1, and not 2, because the rent rises every year. Both favour B. Nobody asked for them, and he did not offer.

With all five corrections, A scores 24 and B scores 25. By this lesson's criteria, it is a tie. The sheet was not falsified. **The search for errors stopped at the moment the sum arrived where it was wanted.**

That gives a cheap alarm: keep the versions and look at the direction of the adjustments. Three in the same direction prove nothing, because three coins also land alike one time in four. But they call for the question: "what correction would we make if the result had come out the other way?".

### Each in their own chair
Humberto has a reason he did not mention. The group contract includes maintenance of the motors with a discount of £180 thousand a year, and it depends on A. It is a legitimate reason and a large one. Only it is not a criterion on the sheet, and he was embarrassed to say that the matrix had been requested after the choice.

Cândida, Anísio's manager, noticed at version 3. She kept quiet because she thought Anísio had agreed. Anísio kept quiet because he thought she knew. And Mauro, who leads the in-house team, will receive a sheet according to which his work is worse, with numbers that are not the reason.

There are studies of this in public works. Bent Flyvbjerg brings together two of them, in which professionals described, in interviews, how forecasts were redone until they served. In one account, the estimate for a tram line was two to three thousand passengers a day; an elected official wanted twelve to fifteen thousand and, when refused, asked for someone else to "revise" the sum. In another, a planner adjusted everything against his will. The project disappointed, and the politician blamed the staff who had done the sums [@flyvbjerg2005, p. 14 and 15].

Be careful with the size of the evidence. These are selected accounts from large works, with public money in dispute, and the text itself lists rival explanations: technical error and sincere optimism [@flyvbjerg2005, p. 8 and 9]. Humberto fits optimism better than he fits lying. What matters for Anísio is how the story ends: when the sum fails, the name on the sheet belongs to whoever filled it in.

### What Anísio could do
He could hand over version 4 and be left in peace until March. He could refuse in public, and be right for an afternoon. Or he could separate the two things the sheet was mixing. He wrote to Cândida and Humberto, together:

"I attach the four versions and a fifth, with two corrections I had not shown. The fifth gives 24 to 25, a tie. If there is a reason outside these criteria to prefer A, I suggest writing it on the first line, signed by whoever decides. The sheet then serves to show what A costs us. I would rather not send version 4 on its own."

Humberto took two days to reply. He wrote the line: "We choose A because of the group contract, worth £180 thousand a year. On the technical criteria, the designs are tied." Mauro did not like the decision, and was able to discuss the real one.

The price is Anísio's. He embarrassed a director, and his contract ends in March. No lesson should call that small. It is why he wrote to both, and not to one, and offered a way out that Humberto could sign. If the request had been to hide a risk to people in the cabins or to alter a tender document, the conversation would be another, and its place is the ethics channel, the safety channel or the legal team.

::: exercicio "Would you take another look at that score?"
Your manager asks, for the third time, that you review a score, always of the same option. Write the reply, in up to five sentences.
:::
::: solucao
One version: "I have reviewed it: the score goes from 2 to 3, because the support really exists. I took the chance to go through the others with the same care, and two of option B's change as well. The new result is 24 to 25, inside our tie limit. If there is a reason to prefer A that is not on the sheet, I can help to write it, because then it decides in the open. The versions are all in the folder, with the date and the reason for each change."

**Marking, from 0 to 5.** Accepts the correction that is fair (1). Applies the same care to the other options (2). Invites the outside reason, without accusing (1). Leaves the trail in view (1). Zero for changing the score without recording it, even if the change is right.
:::

**One step up.** A principal asks to see the versions, and not the last sheet. A director, in Humberto's place, discovers that he never asked for a lie: he asked for "another look" three times, and the post did the rest. If the decision is already made, saying so on the first day spares the team from having to prove the opposite of what it thinks.

## Who is not in the columns
Graça spoke of the person who is ill in front of the counter. The "speed" criterion came from her, and then became a weight of 2. Three presences tend to disappear in that passage.

**Whoever uses it and does not decide.** If stock fails at ten, the three styles leave the person at the counter in different situations. No column asks what she is able to tell the customer.

**Whoever will look after it and has not been hired yet.** The operation score assumes somebody. If that person is Omar, he sleeps less. The column says "1", and not "Omar".

**Whoever will undo it.** The cost of the way back rarely goes in, because nobody in the room plans to come back. It can be a row: "how many weeks to leave this design, two years from now". For how to estimate it, see [aula:reversivel].

The repair is not to add more weights. It is to read the result aloud as a story, with names: "we chose that Omar takes calls by day, that Lian waits for the shared date, and that Graça has the answer at once". If anybody mentioned is startled, the matrix is not finished.

## When the matrix is not worth it
- **There is one option.** If a filter left a single row, there is nothing to add up. Write the filter.
- **The way back costs less than the meeting.** Try it.
- **You do not know yet what the system has to do.** Weights on requirements that nobody has are fiction with decimals.
- **The disagreement is about values or power.** If two departments are fighting over who is in charge, the fight will show up in the weights, and there it is harder to settle than in the open.
- **The case calls for a mixture.** If each part of the system has its own pain, a matrix for the whole system chooses the average style, which may suit none of them.

# agora
## The Ipê sheet, redone
The original record had six lines. This one fits on a page and answers the three sentences of the first part. The numbers are those of the lesson.

| Field | Ipê |
|---|---|
| Decision and deadline | Design of the new ordering system; board, tomorrow |
| Did we have a favourite? | Lian, modules. Estela, services. Written before the scores |
| Conditions that eliminate | With no night on-call, whatever needs it goes out. Price of creating one: 6 thousand a month |
| Rows | Mend the current one; modules; modules with notice by event for stock only; services, with on-call |
| Criteria | Release, operation, speed. Each score with the sentence that justifies it |
| Weights | One set per person, with the average beside them |
| Result | Modules 30, services 29 |
| Error it can take | Weight: 1/6 of a point. Score: 0.05. Agreed tie limit: 4 |
| Reading | **Tie** |
| What decides | Days of waiting per change. Up to 5, modules |
| Who measures, by when | Lian; six months of past changes; two weeks |
| Tie-breaking rule | The cheapest to undo |
| Who pays | Omar, no change; Lian, who goes on waiting for the shared date |

The first new row, "mend the current one", has no score yet. It is there so that nobody repeats the uranium case.

## One hour, four people, one sheet
1. **Ten minutes, in silence.** Each person writes the favourite and the reason. Then they read it aloud. A declared favourite does less harm than a hidden one.
2. **Ten minutes.** Conditions that eliminate, and the price of each one that belongs to the budget. The list of rows, with "carry on as before" and at least one mixture.
3. **Ten minutes.** What 0 is and what 4 is on each criterion. Then the weights, one set per person, and the tie limit.
4. **Fifteen minutes.** Scores by column, each person on their own sheet, with the sentence. Show them together. Talk **only** about the scores where the distance is more than one point.
5. **Five minutes.** Add up. Read who wins with each person's weights.
6. **Ten minutes.** The score or weight that decides: who finds out, how, by when, and what each result will mean.

The script brings together ideas from the studies cited and has not been tested as a whole. If there are only twenty minutes, do steps 2 and 6.

## How to count the waiting without waiting six months
The number that decides the Ipê sheet already exists, scattered about. Lian can find it in two days, with these rules. They belong to the lesson, and each one avoids a common mistake.

1. **Write the definition before opening the data.** "Waiting" goes from the day the part was ready and tested to the day it reached the shops, counting working days only.
2. **Take all the changes of the last six months**, not the ones people remember. The one that waited ten days is famous for having waited ten days.
3. **Note the reason for the wait in one word**: another team, approval, testing, calendar. Only the first counts for our question. If the most common reason is approval, no style helps.
4. **Show the median, the mean and the list.** If they tell different stories, look for what is special about the largest ones.
5. **Count what did not happen too.** Ask each team which change it gave up on because it would have to wait. That does not go into the number. It goes into a line below it.
6. **Agree on the reading.** Up to 5, modules. Above 5, the sheet is redone with weight 6. Between 4 and 6, a tie, and the cheapest to undo applies. Written and signed before Lian starts.

The sixth rule protects Lian. Without it, whoever dislikes the number will argue about the definition.

## What Estela takes to the board
A matrix is not something to read aloud. This is, in one minute. The numbers are those of the lesson.

::: exemplo The one-minute text
We recommend modules, with boundaries between the three parts, for six months. It is a choice by tie-break: on our sheet, modules and services are one point apart, and one point is within our error. We broke the tie by what is cheapest to undo.

What would change our minds is a number we do not have yet: how many days a finished change waits for another team. If it passes five, services are worth it. Lian brings that number in two weeks, from what has already happened this half-year.

Services need on-call at night, which costs 72 thousand a year. We are not turning that expense down. We are saying that it only pays for itself if the wait is long.

Who feels the choice: Lian goes on waiting for the shared date, and Omar goes on not being called in the early hours.
:::

Four paragraphs, and the word "matrix" does not appear. The sheet goes as an attachment, for anybody who wants to contest a score. Notice what the board can do with this text: approve, ask for the number first, or buy the on-call. All three are decisions. "Modules won 30 to 29" only allows them to agree.

## In the Brazilian federal service, the sheet has rules
Whoever works in a Brazilian federal body does not choose whether to compare. Normative Instruction SGD/ME No. 94, of 2022, the rule for buying technology, requires a preliminary study with a **comparative analysis of solutions**. Besides the economic side, the qualitative ones go in: what other bodies adopted, the alternatives on the market, adapting the environment, the models for providing the service, extending or replacing what already exists [@in94, art. 11, II].

Two requirements match this lesson. The comparison of costs considers only the viable solutions, and the ones that are not viable must be **recorded** in the study [@in94, art. 11, III and § 1]. It is the separation between filter and sum, with the reason for elimination in writing. And the working must allow somebody to check where each price came from [@in94, art. 11, III, b].

There is an absence, in the article we read: it does not require a test of what happens if a weight or an estimate is wrong. Nothing stops the team from adding the row "error it can take". The rule is about buying, not about internal design, and this reading is not legal advice. For a real process, what counts is the wording in force and the body's own advisers. Weights in tenders by technique and price are the subject of an exercise in [aula:tradeoff].

## Exercises
::: exercicio 1. How much error can this sheet take?
A laboratory compares two designs with weights 4, 3 and 3. Design A has scores 4, 3 and 2. B has 2, 3 and 4. (a) Who wins, and by what margin? (b) What equal error in all the weights produces a tie, in the worst case? (c) And in all the scores? (d) Which weight changes nothing, however much you move it?
:::

::: solucao
(a) A makes $16 + 9 + 6 = 31$. B makes $8 + 9 + 12 = 29$. Margin 2.

(b) The differences are 2, 0 and $-2$, with sizes adding up to 4. The error is $2/4 = 0.5$ per weight: with 3.5 and 3.5, the two tie.

(c) $2/(2 \times 10) = 0.1$ per score.

(d) The second, because the difference on it is zero. The discussion about that weight can be cancelled, with one reservation: if the **score** of one of the two changes, it starts to matter.
:::

::: exercicio 2. Prove that the corners are enough
The weights of a matrix can vary, each one, between a minimum and a maximum. The scores are fixed. Prove: if option A beats B at all the corners, that is, in all the combinations in which each weight is at its minimum or maximum, then A beats B at any point of the range. Why does this not guarantee that the one at a time test is enough?
:::

::: solucao
The margin $\sum_k w_k d_k$ is a sum in which each term depends on one weight only. Fix the other weights. As a function of $w_k$, the margin is a straight line, and a straight line over an interval reaches its smallest value at one of the ends. So, starting from any point, we can take the first weight to one end without increasing the margin, then the second, and so on to the last. We arrive at a corner with a margin smaller than or equal to that of the starting point. If the margin is positive at all the corners, it is positive at the starting point.

The one at a time test visits points at which only one weight is at an end and the others are in the middle. With two weights or more, those points are not corners. At Ipê, with one point of variation, the worst corner is $(6, 2, 1)$, with margin $-12 + 6 + 1 = -5$. The worst case of one at a time was $-2$.
:::

::: exercicio 3. The weight that does not protect
A team decided that "keep the record for twenty years" is compulsory and made it a criterion, with weight 8 and scores 0 or 4. The other weights add up to 10, with scores from 0 to 4. (a) Build a case in which an option that does not keep the record wins. (b) What minimum weight would prevent that for ever? (c) What would you propose?
:::

::: solucao
(a) The option that fails can make up to $10 \times 4 = 40$ on the others. The one that complies makes $8 \times 4 = 32$ plus whatever it has. If it has less than 8 on the others, for example a mean score of 0.5, it adds up to 37 and loses.

(b) More than 10. And "for ever" is optimistic: a new criterion with weight 2 would already demand more than 12.

(c) Take it out of the sum. Write it as a condition, with the source of the obligation and who checks it. If the condition has a price, write the price.
:::

::: exercicio 4. Measure, or choose today?
Staying with modules costs 24 thousand a year for each day of waiting. Services cost 120 thousand. The team thinks the wait is either 2 or 8 days, with the same chance. (a) What is the choice by the mean? (b) How much would knowing the exact number be worth? (c) A two-week measurement costs 10 thousand and is right in 80% of cases, both ways. Is it worth it?
:::

::: solucao
(a) The mean is 5 days, or 120 thousand: a tie with services.

(b) Knowing, you pay 48 with 2 days and 120 with 8 days, a mean of 84. It is worth $120 - 84 = 36$ thousand.

(c) If the measurement says "2 days", that is true in 80%: modules cost on average $0.8 \times 48 + 0.2 \times 192 = 76.8$, and are chosen. If it says "8 days", modules would cost $0.2 \times 48 + 0.8 \times 192 = 163.2$, and services are chosen, for 120. The mean is $(76.8 + 120)/2 = 98.4$. The measurement is worth $120 - 98.4 = 21.6$ thousand and costs 10. It is worth it.

Notice that the matrix would say "tie" and stop. A tie with a lot of money on both sides is exactly when measuring pays most.
:::

## A qualifying case: the diagnostic centre
::: exercicio 5. The sheet that arrived ready-made
The Girassol Diagnostic Centre, fictional, receives requests from 14 hospitals and returns results. There are five teams and three people in operations, with on-call until 22:00 on weekdays. A consultancy delivered this matrix and recommends "services connected by events". The numbers are invented.

| Criterion | Weight | Modules | Services | Events |
|---|---|---|---|---|
| Evolving separately | 4 | 2 | 4 | 4 |
| Operation | 2 | 4 | 2 | 1 |
| Answer to the hospital | 2 | 4 | 3 | 4 |
| Cost | 2 | 4 | 2 | 3 |
| **Total** | | **32** | **30** | **32** |

The report says: "events win on the criterion with the largest weight, which breaks the tie".

**What you found out in two days.**
- The scores were given by one person only. The consultancy resells the event platform.
- In the changes of the last half-year, waiting for another team had a median of 3 days and a mean of 11. Two releases frozen at the end of the year pull the mean up.
- Nine hospitals want to be told when the result is out. The other five check every ten minutes and cannot change this year.
- One of the three people in operations leaves in March.
- An internal rule says that no result may be lost or delivered twice without notice.
- Nobody assessed improving the current system.

Write the recommendation in up to two pages. Say what the matrix tells you and what it does not, what changes with the new facts, your choice, who pays for it and what would change it.
:::

::: solucao A defensible answer, commented
**What the sheet tells you.** A tie between modules and events, with services two points behind. Given the size of the weights, a margin like that does not survive rounding. "Win on the criterion with the largest weight" does not break the tie: that weight is already in the sum, and counting it again is using it twice.

**What it does not tell you.** Whoever gave the scores had an interest in the result. That does not make them false, and it means redoing them with the five teams, by column, with the sentence beside each. The row "improve the current one" is missing. So is the condition about losing or repeating results, which is a filter.

**What the facts change.**
- *Operation.* With two people from March, the 1 for events is optimistic. If it falls to 0, and that of modules to 3, both go to 30, and the tie remains. What changes is the risk to people.
- *Evolving separately.* Median 3 and mean 11 tell different stories. Most of the time the wait is short. The large problem is the two freezes, and they have a known cause, a calendar. Changing the calendar costs less than changing the style.
- *Answer.* Nine hospitals want notice, and five cannot receive it. There is no single style for all of them.
- *Filter.* With events, "do not lose or repeat without notice" means keeping each notice until it is confirmed and recognising repeats. It is possible, and it is work. It has to appear in the cost.

**Choice.** Modules with boundaries, and events in **one** place: the notice that a result is ready, for the nine hospitals. The five go on checking. It is a mixture with a written edge, and the matrix did not even have it as a row. Along with it, end the end-of-year freeze or cut it to one week.

**Who pays.** The five teams go on with a shared date. Operations look after one new piece, which means replacing the person who leaves before March.

**What would change it.** A median wait above 5 days, measured without a freeze, for three months. Or the remaining five hospitals asking for notice, together with new systems wanting to hear the same facts.

**Another defensible answer.** Ask for four weeks: redo the scores, gather the changes of the half-year and try the notice with one hospital. It is worth it if the choice is expensive to undo and if the date allows. The request has to say what each result will mean.

**Weak answer.** Changing the weights until the tie breaks. Or turning events down because the consultancy has an interest: the interest tells you to check, and does not decide.
:::

| Marking criterion | Weak | Good | Excellent |
|---|---|---|---|
| Reading the tie | Accepts the tie-break by the largest weight | Says it is a tie | Shows that the weight would be counted twice and how much error the sheet can take |
| Waiting | Uses the mean of 11 | Notes the difference from the median | Separates the calendar from the style and proposes touching the cheaper one |
| Interest | Ignores it or accuses | Asks for new scores | Redoes them by column, with sentences, and keeps the option on the list |
| Rows | Three | Adds the current one | Adds the current one and a mixture with a boundary |
| People | Do not appear | Mentions the departure in March | Makes the plan depend on the replacement and says who waits |

## A research project that fits in one semester
**Question.** Does filling in the matrix by column, instead of by row, reduce the tendency of the scores to follow the favourite?

**Method.** Recruit 60 to 80 people with some experience of system design. Give everybody the same case, with three styles and four criteria. Allocate half at random to fill it in by style and half by criterion. Beforehand, ask for a provisional favourite. After the scores, ask for the weights.

**Measurement.** For each person, the difference between the mean score of the favourite and that of the others. Compare the groups. Register the hypothesis and the effect size that would matter before collecting.

**Threats to validity.** Declaring the favourite may create the effect you want to measure: leave a third without declaring. The written case is cleaner than life. And scores less favourable to the favourite are not, in themselves, better: with no answer key, the study measures consistency, not accuracy.

**Ethics.** At the end, say what was tested. Do not use performance appraisal marks or real cases from the participants' company.

# lembrar
## What is firm, and what is still a bet
| Claim | What support it has |
|---|---|
| Only the proportions between weights matter | Proved |
| The worst case of errors in weights or scores has a one-line formula | Proved, for the weighted sum |
| Moving one at a time may never show a winner | Demonstrated with the published scores of a study |
| Preferences change to match the choice, before commitment | Measured in experiments with job choices |
| Scoring by column reduces this in architecture | A bet by this lesson, supported by studies in other fields |
| Measuring disagreement yields a better agenda | One industrial case, reported by those who created the method |
| Those who use a matrix choose better styles | We did not find anybody who has measured it |

## Is one at a time enough, or is it a mistake?
Two serious reviews give opposite advice, and it is worth understanding why.

::: debate Which sensitivity test should you do?
**Enough, most of the time.** Henk Broekhuizen and colleagues brought together 569 studies on uncertainty in decisions with several criteria, with an eye on health. They conclude that varying the values directly should be enough for most decisions, because it is intuitive and takes little work. More complex methods come in when several uncertain inputs have to change together or depend on one another [@broekhuizen2015].

**A common mistake.** For Saltelli and colleagues, moving one at a time leaves unexamined almost the whole space of what could happen, unless the model is linear [@saltelli2019, p. 11-12, 23].

**Where each is right.** The two agree on the condition: the problem appears when many things are uncertain at once. The disagreement is about how often that happens. In a matrix of styles, **all** the scores and all the weights are uncertain, which puts us in the hard case. In return, the calculation is a sum, and the worst case comes out in one line, with no random draws and no program. The answer for Monday morning joins the two positions: use the worst-case formula, which is as cheap as one at a time and does not have its defect. This reconciliation belongs to the lesson.
:::

## What is still open
::: aberto Does a choice made with a matrix age better?
**Why it is open:** the methods we read measure agreement, confidence or consistency on the day of the choice. Antognolli and Petrillo ask for studies over time for proofs of concept, for the same reason [@antognolli2026, p. 13-14]. **How to investigate it:** gather decision records with a matrix and without, and count, over three years, how many choices were undone and at what cost. **Threat:** teams that make matrices may be the ones that already work with more care.
:::

::: aberto Which combination of methods for which difficulty?
**Why it is open:** Davide Falessi and colleagues compared decision techniques for architecture, concluded that none is the best and presented the work as a first attempt at deciding how to decide [@falessi2011]. **How to investigate it:** give the same case to groups with different methods and record which difficulty each one met, instead of only the result. **Threat:** learning a new method on the day of the experiment puts it at a disadvantage.
:::

::: aberto Can style scores come from data?
**Why it is open:** the published scores we used are the perception of eight people, and the authors warn that other concrete candidates would give different numbers [@svahnberg2005, p. 18-19 of the file]. **How to investigate it:** in a company with several systems, compare the score given beforehand with measurements taken afterwards: days of waiting per change, calls out of hours, response time. **Threat:** the system changes, and the later measurement also speaks of the team and of the year.
:::

## Take this to the next matrix
1. Are the rows concrete designs, with a team, and do they include "carry on as before"?
2. Did what eliminates stay out of the sum, with the price beside it?
3. Does each score have a sentence that somebody could prove wrong?
4. Was the tie limit agreed before adding up?
5. Who wins with each person's weights?
6. Which number, if I knew it, would change the choice, and how much does a mistake cost?
7. When you read the result with people's names, is anybody startled?

**What would change this lesson.** A study that followed choices for years and showed that groups without a matrix make fewer mistakes, or as many. A set of style scores that were measured, not perceived, and that held from one company to another. Or proof that, with experienced people, preference does not move the scores. Until then, the matrix keeps a modest and good role: showing the room which question still has no answer.
