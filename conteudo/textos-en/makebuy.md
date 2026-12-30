# ideia
## Three verbs hide questions that can have different answers
On the first pass, Caminho chose between building, buying and renting. The three verbs are good for opening a conversation and poor for closing it, because each one packs four independent decisions into a single word.

::: definicao Origin of a system, in this lesson
The origin of a system is the answer to four questions. **Who writes** the program? **Who operates** it from day to day? **Who can change** what it does? **Who else uses** the same program? Building, buying and renting are three common combinations of answers. There are others.
:::

The definition belongs to this lesson, and its job is to show what the verbs wipe out. If you commission a program from a contractor, is that building or buying? The writer is an outsider, and the program serves one company. If you download an open source program and run it yourself, is that buying without a licence fee, or building without writing? It depends on who is going to change it.

| Arrangement | Who writes | Who operates | Who can change it | Who else uses it |
|---|---|---|---|---|
| Build | the in-house team | in-house | in-house | nobody |
| Commission | a contractor | in-house or the contractor | depends on the contract | nobody |
| Buy and operate | supplier | in-house | the supplier; in-house configures | many customers |
| Rent as a service | supplier | supplier | the supplier | many customers |
| Open source | a community | in-house | anyone, in their own copy | anyone |
| Share between peers | another, similar organisation | in-house | both, each in its own copy | sister organisations |

The last row looks exotic, and it is Brazilian. Federal universities in Brazil have for years used systems written by another federal university. The part called "Break it on purpose" tells one of those stories.

A large organisation usually needs more steps than three. The Norwegian labour and welfare agency, NAV, sorted its systems into five models, from fully in-house to a whole process handed to third parties. In all five, the agency remained the owner of the system and answered for its direction. What changed was who developed it, who maintained it and who answered for the technical side [@lassenius2025, p. 22]. Hold on to that separation. You can outsource the work. Nobody manages to outsource responsibility for the result.

## The question dates from 1937, and computers had nothing to do with it
In 1937, Ronald Coase published a paper with a question that sounded naive: if the market coordinates so well, why do firms exist? The answer, as Klotz sums it up, is that contracting in the market has a cost too. When organising inside works out cheaper than contracting outside, a firm is born [@klotz2026, p. 2-3].

Oliver Williamson turned the idea into something you can examine. He looked at each exchange and asked three things. Is what gets invested in it useful for anything else, or only for this relationship? How uncertain is what will happen? How often does it recur? The first question has a technical name, **asset specificity**, and it matters most of the three [@klotz2026, p. 3].

Take that to the counter at Caminho. A barcode reader works in any shop, and buying one ties nobody down. An exchange rule written for Caminho's policy, connected to Caminho's stock and known by three people at Caminho, is no use for anything else. The more the system resembles the rule rather than the reader, the more fragile the relationship with whoever supplies it, because both sides know that nobody can walk away for free.

The theory has a part that people who defend building tend to skip. If doing it inside lets you control everything, why not do everything inside? Williamson answers with the impossibility of **selective intervention**. It would be wonderful to bring an activity in-house, let it run as well as it did in the market, and step in only when that helped. He argues that this does not hold: the promise to intervene only for good is not credible, and the larger firm is more exposed to internal politics [@williamson2009, p. 467-468]. Translated for Bento's meeting: the in-house team also has a queue, contested priorities and a manager in a hurry. Building swaps negotiation with the supplier for negotiation with the corridor.

What happens to the relationship **after** the signature, when a contest among many turns into a conversation between two, is covered in [aula:tco] and in [aula:lockin]. This lesson keeps the decision that comes first.

## Who decides what the contract did not foresee?
A second school looked at the same problem and put its finger somewhere else. Sanford Grossman and Oliver Hart start from a fact that anyone who has signed a contract knows: listing everything that might happen is expensive. Some situations are left without a rule. Somebody will hold the right to decide in them, and the authors call this the **residual right**. For them, owning something means having bought that right. And the purchase has a price nobody sees: when one side gains it, the other loses it, and distortion follows [@grossman1986].

This is the lens that helps most in software, in this lesson's reading. A service contract says what happens when the system goes down. It rarely says what happens when Caminho decides to accept exchanges without a label in January. In a system of its own, Caminho decides. In a rented one, the supplier decides, according to what its other customers are asking for as well.

That gives a better question than "do we want control?". Everyone wants control. Ask instead: **which unforeseen decision are we unwilling to leave with another company?** If the meeting cannot give one example, control is carrying weight out of habit.

Hart returned to the subject with Andrei Shleifer and Robert Vishny, in a model of public services. A contractor has a stronger incentive than an employee to improve the service **and** to cut its cost. The trouble is that the cutting goes too far, because the contractor ignores the damage to quality that the contract cannot describe. Two opposite conditions follow. The case for doing it in-house is strong when cutting cost can badly hurt quality in a way nobody can write into the contract, and when innovation matters little. The case for contracting is strong when the cutting can be watched, by contract or by competition, and when innovation matters a lot [@hart1997].

The three applied the model to prisons, refuse collection and schools. It fits the counter: response time can be watched with a clock, and care with a customer's data cannot. NAV offers a software version: its contracts did not mention the internal quality of the code, and anyone who spotted something to improve faced only risk, because they would pay for the repair if they got it wrong [@lassenius2025, p. 19]. The supplier was not wicked. The contract was paying for something else.

## Where you cut decides more than which verb you pick
Both schools assume that the thing to be bought has already been cut out. Carliss Baldwin asked where the cut comes from. She sees production as a network of tasks that pass material, energy and information to one another. Turning one of those transfers into a purchase takes work: you have to **define** what passes, **count** or measure it, and **pay** for it. She calls this the mundane cost, to tell it apart from the cost of bad faith, which is what interests Williamson [@baldwin2007wp, p. 4 and 15-17].

That cost is low where the crossing is thin and high where it is thick. A crossing is thin when little passes and what passes is quick to describe. The boundaries between modules are, by definition, the thin places [@baldwin2007wp, p. 18-19]. The conclusion works as a design rule: **buy at the boundary, never in the middle of a module**. Where the exchange of information is dense and changes all the time, she recommends a transaction-free zone, staffed by people who work together [@baldwin2007wp, p. 4-5].

```svg alt="Two groups of tasks, tightly linked inside, with a single arrow between them; one dashed line crosses the arrow and another runs through the middle of a group" legenda="The two dashed lines are possible places for a contract. The yellow one crosses a single link. The red one crosses several, and each would have to be described, measured and paid for."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><rect x="24" y="30" width="136" height="128" rx="14" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><rect x="256" y="30" width="126" height="128" rx="14" fill="#12302a" stroke="#34d399" stroke-width="2"/><path d="M120 56L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M56 130L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M56 130L120 56" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M118 122L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M118 122L120 56" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M118 122L56 130" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L60 70" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L120 56" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L56 130" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><path d="M90 96L118 122" stroke="#6aaeff" stroke-width="1.5" opacity=".7"/><circle cx="60" cy="70" r="8" fill="#6aaeff"/><circle cx="120" cy="56" r="8" fill="#6aaeff"/><circle cx="56" cy="130" r="8" fill="#6aaeff"/><circle cx="118" cy="122" r="8" fill="#6aaeff"/><circle cx="90" cy="96" r="8" fill="#6aaeff"/><path d="M345 76L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M296 128L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M296 128L345 76" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M350 134L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M350 134L345 76" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M350 134L296 128" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L290 60" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L345 76" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L296 128" stroke="#34d399" stroke-width="1.5" opacity=".7"/><path d="M320 100L350 134" stroke="#34d399" stroke-width="1.5" opacity=".7"/><circle cx="290" cy="60" r="8" fill="#34d399"/><circle cx="345" cy="76" r="8" fill="#34d399"/><circle cx="296" cy="128" r="8" fill="#34d399"/><circle cx="350" cy="134" r="8" fill="#34d399"/><circle cx="320" cy="100" r="8" fill="#34d399"/><path d="M160 96H246" stroke="#facc15" stroke-width="3"/><path d="M256 96l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M160 96H246"/></circle><path d="M208 34V158" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M92 40V150" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="4 4"/><text x="208" y="22" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">one crossing</text><text x="92" y="20" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">many</text><text x="92" y="182" font-size="15" text-anchor="middle" fill="#fb8b8b">cut here: every</text><text x="92" y="202" font-size="15" text-anchor="middle" fill="#fb8b8b">change is a contract</text><text x="290" y="182" font-size="15" text-anchor="middle" fill="#facc15">buy here: little to</text><text x="290" y="202" font-size="15" text-anchor="middle" fill="#facc15">define and to count</text></svg>
```

Notice what this does to the opening question. "Should we build or buy the exchange system?" assumes that the system is one piece. If it has five pieces with thin boundaries, there are five decisions. If the boundaries are thick, buying any of the five will hurt, and the first job is an architectural one. How to find those boundaries is the subject of [aula:contexto2] and of [aula:modular].

## Depending for lack of hands is different from depending for lack of knowledge
Charles Fine and Daniel Whitney, at MIT, studied manufacturing and reached a distinction that fits on a napkin. A company may depend on a supplier for **capacity**: it knows how to make the item, and would rather not make it now for reasons of time, money or attention. Or for **knowledge**: it needs the item and does not know how to make it [@fine1996, p. 15].

Their example is a car half shaft. Two carmakers buy the same part from the same supplier. One hands over the basic requirements. The other hands over the detailed tests the part must pass and, when something fails, helps to find the answer, because it also makes similar shafts. Both "depend on the supplier". Only the first is in the supplier's hands [@fine1996, p. 16].

The paper's thesis is that the skill of deciding and steering this choice is itself a core competence. Whoever buys has to go on knowing how to write a good specification, find someone to meet it and check what arrives. Those skills are needed by those who make and by those who buy [@fine1996, p. 14 and 18]. Their figure carries two questions worth a whole meeting, paraphrased here: what is the least knowledge it pays to keep at home? And, if you get off the bus, can you get back on?

NAV got off and got back on. It took years, and the bill comes further down.

## "It sets us apart" has an expiry date
The other big reason to build comes from strategy. In the resource-based view, lasting advantage comes from what is valuable, rare and hard to imitate. If a system supports a core competence, keeping it inside protects its value, even when buying would be cheaper [@klotz2026, p. 3].

The phrase comes up in every architecture meeting, and the research that applied it to technology brought a result that hardly anyone quotes. Klotz summarises a 1995 study by Mata and colleagues: hardware and **proprietary software** can usually be imitated, and so are unlikely to give an advantage that lasts. What resists is the ability to conceive, develop and use technology, because it depends on relationships and on history [@klotz2026, p. 3]. The secret is in the kitchen, and not in the recipe.

That changes the test of what sets you apart. Instead of asking "does this system differentiate us?", ask three things:

1. Would the customer choose another shop if this part were identical to the competitor's?
2. If the competitor copied the system tomorrow, what would it still not have?
3. In three years, will this still be rare?

Exchanges at Caminho fail the first. If the chain competed by accepting any return without argument, the answer would change, and that condition is written in the first-pass record. The third question has become tougher: if writing made-to-measure software becomes cheap for everyone, having a made-to-measure system stops being rare. Klotz calls this the rarity paradox [@klotz2026, p. 7].

## Neighbours that answer other questions
| Question | Lesson |
|---|---|
| Has the market already turned this into something ordinary? | [aula:wardley] |
| What does each option cost over five years? | [aula:tco] |
| How much weight should each criterion have, and does it hold? | [aula:ponderar] |
| Once we choose, how tied are we? | [aula:lockin] |
| Which supplier, among those that passed? | [aula:rfp] |
| Is what this supplier promises true? | [aula:duedil] |
| How do we prove that we can leave? | [aula:saida] |

This lesson keeps three things: what separates the origins, how to use gates and weights without one swallowing the other, and what the evidence says about choices of this kind.

# imagine
## The peanut gets it exactly right, and the party ends too soon
**Where it works.** The allergy is not a point lost on taste. It changes who can sit at the table. That is how a requirement works, and the image also shows that the right thing to ask the caterer is "show me the separate kitchen", and not "are you careful?".

**Where it misleads.** A party lasts one evening. A system lasts ten years, and in ten years the guest changes, the recipe changes and so does the owner of the catering firm. At the party, whoever cooks everything works for one Saturday. Whoever builds a system cooks every day, including after the person who knew the recipe has left.

**What it hides.** The family knows who has the allergy because she is family. In a company, the person with the allergy is usually outside the room: the customer who will ask for her data to be erased, the assistant at the counter, the person who uses a screen reader. If nobody asks, the comparison starts without the gate, and the spreadsheet looks lovely.

# preveja
## Builders distrust what comes from outside, and research cannot yet say by how much
There is a name for ill will towards what someone else made: the **not invented here** syndrome. David Antons and Frank Piller reviewed the literature and describe it as a negative attitude towards knowledge from outside, able to lead people to reject something useful. The same paper warns that the idea is among the most cited in the field and that its causes, attitudes and effects were still poorly understood [@antons2015].

We read the abstract, and it asks for caution in two directions. The bias stands as a serious hypothesis. And calling someone "not invented here" does not prove that they are wrong. Bento wanted to build. Júlia did not accuse him of anything: she asked what was different about exchanges at Caminho. The question tests the argument, and the label only shuts the conversation down.

The opposite bias has no established name that we know of. Call it **no work, because it is ready-made**. It leads the board to approve the licence and forget the integration, the migration, the training and the two people who will run it. The full list of those lines is in [aula:tco].

## Even people who write software misjudge their own speed
The question "how long would our team take?" decides many comparisons, and the people best placed to answer it get it badly wrong. A 2025 experiment by the METR institute drew lots over 246 real tasks from 16 experienced people, in open source projects they knew well. In half of the tasks, they could use artificial intelligence tools.

Beforehand, they expected to spend 24% less time with the tool. When it was all over, they thought they had spent 20% less. The measurement showed 19% **more** [@becker2025, p. 1-2]. The confidence interval runs from 2% to 39% more [@metr2026].

The result has aged, and the interesting part is how. In February 2026, METR itself reported that it had repeated the study with newer tools and that the estimate had changed sign, with intervals that include zero. It also warned that it does not trust the estimate: many people refused to work without the tool, and that contaminates the sample. The authors' guess is that the gain in 2026 is already larger than the one measured in 2025 [@metr2026]. On the other side, three experiments in companies, with 4,867 people in total, found 26% more tasks completed, with a standard error of 10 points [@cui2026].

What is left for your meeting is not a number. It is the distance between feeling and measuring. People who had done the work got the sign of the effect wrong straight after doing it. So when somebody says "with today's tools we can do it in a month", ask for one finished slice and a clock.

## Three predictions to test in your own company
1. **The first person to speak sets the verb.** If the request arrives as "we need to buy an exchange system", building and reusing vanish from the list. Test: count how many different options were in the first document and how many in the last.
2. **The requirement turns up after the favourite.** Test: look at the date on which each requirement was written. The ones born after the proposals tend to be shaped like whoever was going to win, or whoever was going to lose.
3. **The system you want to replace loses its voice.** Nobody invites the people who use the notebook at the counter. Test: ask what the notebook does that no option does.

All three are guesses by this lesson, written to be checked. In this search we did not find a study that measures them in software choices.

# rodar
## A gate is not a big weight
Júlia turned down the idea of "knocking a few points off" the rented service. Otávio can try another route: what if the requirement joins the total with an enormous weight? The size of that weight can be worked out, and the result ends the argument.

::: teorema When the total respects the requirement
Scores run from $a$ to $b$. On the requirement, anyone who passes scores at least $d$ above anyone who fails. The weight of the requirement is $w$, from 0 to 1, and the other criteria share $1-w$. The total never puts a failed option above one that passed if, and only if,
$$ w \ge \frac{b-a}{(b-a)+d} $$
:::

::: demonstracao
Let $r$ be the weighted average of an option's other scores. The difference between the total of the one that passed and the total of the one that failed is $w$ times the distance on the requirement, plus $(1-w)$ times the difference between their two values of $r$.

The distance on the requirement is at least $d$. The difference between the $r$ values is at least $-(b-a)$, when the one that passed gets the lowest score on everything else and the one that failed gets the highest. In the worst case, the difference is $wd-(1-w)(b-a)$.

If that value is greater than or equal to zero, the failed option never overtakes. If it is negative, the worst case is itself an example in which it does. Isolating $w$ gives the formula.
:::

On Caminho's scale, $b-a=4$ and $d=1$. The weight would have to be **80%**. That leaves 20 points to share between control, cost, speed and team, and the comparison stops existing. If the scale allows tenths, $d$ is 0.1 and the weight rises to 97.6%. A gate is a different sort of rule, and trying to imitate one with numbers ruins both instruments.

The program below checks the formula by counting. It builds every pair made of one option that fails and one that passes, and sees how often the total picks the wrong one.

```python rodar
# requirement score: 1 or 2 fails, 3 or more passes
# "rest" is the average of the other scores, from 1 to 5
def swaps(weight):
    wrong = total = 0
    for fails in (1, 2):
        for passes in (3, 4, 5):
            for rest_f in range(1, 6):
                for rest_p in range(1, 6):
                    total += 1
                    out = weight * fails + (100 - weight) * rest_f
                    ok = weight * passes + (100 - weight) * rest_p
                    wrong += out > ok
    return wrong, total


for weight in (10, 25, 50, 70, 79, 80):
    wrong, total = swaps(weight)
    print(f"weight {weight}: the failed one wins {wrong} of {total}")
```

With a weight of 10, the mistake Caminho nearly made, the failed option wins in 60 of the 150 pairs. With 50, it still wins in 14. Only at 80 does the mistake disappear. Change the scale to 1 to 10, by swapping the two `6` limits for `11`, and watch the threshold climb to 90%.

The question that tells you whether a criterion is a gate or a weight is in [aula:ponderar]: is there any discount that would make this failure acceptable?

## Too many gates choose nobody
If a gate is so strong, why not use plenty of them? Because they multiply. Suppose that each option passes each requirement with the same chance $p$, and that the requirements are unrelated. The chance that one option passes $k$ gates is $p^k$. The chance that **none** of the $n$ options is left is $(1-p^k)^n$.

| Gates | Chance that each option passes them all | Chance that none is left, with three options |
|---|---|---|
| 3 | 51% | 12% |
| 6 | 26% | 40% |
| 10 | 11% | 71% |

The table uses $p=80\%$, an invented number. In real life requirements travel together: a supplier that is careful with privacy tends to be careful with access logs. The sum exaggerates, and the direction stands. Ten reasonable requirements, each defended by one department, wipe out the whole market. The team then does one of two things: it declares that "we have to build", or it makes an exception for the favourite. Both tend to be decisions that nobody took on purpose.

Three questions keep the list short:

- **Which law, contract or promise creates it?** If the answer is "it is good practice", turn it into a weight.
- **Who gets hurt if it fails?** Write down the person's role, and not "the company".
- **Does it apply today, on a date or in the contract?** A requirement can be met now, by a set day or as a signed obligation. Those are three gates of different widths, and mixing them throws out suppliers that only needed time.

## "Do you erase the data?" has four possible answers
Bento asked one question and heard "we believe so". The score stayed at 2. A ladder of evidence stops that score from depending on who picked up the phone.

| Rung | What you have in hand | Good for |
|---|---|---|
| 1. Statement | A sentence from the seller | Finding out who to talk to |
| 2. Document | A page describing the feature | Getting on to the list |
| 3. Demonstration | Someone erases a record in front of you | Comparing |
| 4. Your own test | You create a fictional person, ask for erasure and look for traces | Getting through the gate |

The rung you demand depends on the damage that could be done. For the colour of a button, the first will do. For personal data, Caminho asked for the fourth. Brazilian law requires personal data to be erased once processing ends, with exceptions such as a legal obligation [@lei13709, art. 16]. Hiring a service does not write the shop out of the story: the customer will ask the shop. The full routine for checking a supplier belongs to [aula:duedil].

## If writing got faster, did building get cheaper?
The question of the moment deserves a sum before an opinion. The whole-life cost of a system has one part for **writing the first version** and another for maintaining, operating, fixing and adapting it. A rule repeated in the field puts the second part between 60% and 80% of the total, and Klotz, who quotes it, records estimates starting at 40% [@klotz2026, p. 2-3].

If writing is a share $f$ and the team delivers $g$ more tasks in the same time, writing time falls to $1/(1+g)$ of what it was. Total cost falls by

$$ f\left(1-\frac{1}{1+g}\right) $$

```python rodar
# share = slice of whole-life cost spent on writing version one
def total_cut(share, extra_tasks):
    time = 1 / (1 + extra_tasks)
    return share * (1 - time) * 100


print("writing    26% more     double   ten times")
for share in (0.20, 0.30, 0.40):
    row = [total_cut(share, g) for g in (0.26, 1.0, 9.0)]
    print(f"{share:7.0%}", *(f"{x:10.1f}%" for x in row))
```

With 26% more tasks, the average gain in the study by Cui and colleagues, whole-life cost falls by about **6%** if writing is 30% of it. At double the speed, it falls by 15%. Even writing ten times faster does not reach 30%. The ceiling is the share $f$ itself.

The sum assumes that the tool helps only with writing. If it also shortens maintenance, the gain grows. If it produces code that nobody understands, the gain shrinks. And there is the other side of the table: sellers use the tools too, and a supplier spreads its cost over many customers. Klotz draws attention to this and concludes that fast writing changes the answer for common utilities and for applications that set a company apart, and changes little for regulated and critical systems [@klotz2026, p. 6 and 10-11]. It is a conceptual analysis, with no measurement, and the author says so.

For Caminho, the useful sentence is this: writing speed does not settle who will be looking after it in 2031.

# linhas
## Line 1: the weights were agreed beforehand, and that is half the work
Why agree them first, how to elicit weights without asking "what is important?" and how to test whether the order holds are in [aula:ponderar]. One remark belongs here alone. Caminho's four criteria, control, cost, speed and team, are not independent when it comes to origins. Building tends to win on control and to lose on speed, every time. So the weight of control almost decides between building and renting by itself, as the first-pass challenge shows: the order flips near 40. When two criteria pull in opposite directions by nature, the discussion about the weight **is** the discussion about the choice. Have that conversation with examples, and not with percentages.

## Line 2: a well-written requirement fits in five fields
"Must comply with the law" eliminates nobody, because nobody knows when it has been met. Compare it with the card Júlia wrote after the meeting.

| Field | Caminho's requirement |
|---|---|
| What has to happen | A customer's data is erased when she asks and there is no duty to keep it |
| Where it comes from | The Brazilian data protection law; the legal team judges when it applies |
| How it is checked | Fictional sign-up, erasure request, search in screens, reports and backups |
| Threshold for passing | Nothing found in screens and reports; expiry period for backups declared in writing |
| Who can change the requirement | Júlia proposes, the board decides, with the reason in the minutes |

The last field is the one that protects the gate. Every requirement will be challenged by whoever lost their favourite option, and sometimes they will be right. The card says who they should talk to. And look at the fourth field: a backup almost always keeps the data for a while longer. A requirement that pretends otherwise eliminates the honest suppliers and lets through the ones that say nothing.

## Line 3: what research found about doing it in-house
Transaction cost theory makes a testable prediction: the more specific the investment, the more is done inside. Robert David and Shin-Kap Han wanted to know whether it holds up. Instead of telling stories, they gathered 63 papers containing **308 statistical tests** and looked at them one by one [@david2004, p. 44].

| What was tested on the make or buy choice | Tests | In the predicted direction | In the opposite direction |
|---|---|---|---|
| Asset specificity | 45 | 58% | 4% |
| Uncertainty | 37 | 24% | 16% |
| Both together | 21 | 52% | 5% |
| All tests of the theory, on any subject | 308 | 47% | 10% |

The numbers come from their tables [@david2004, p. 46 and 48]. Three things stand out.

Specificity holds up reasonably well. When what is specific is **people's skills**, support rises to 75%, in 12 tests [@david2004, p. 47]. That matches NAV and the half shaft: what ties you down is the knowledge.

Uncertainty alone hardly helps to predict anything. The phrase "the market changes a lot, so let us build" has weak support. The theory already said that uncertainty matters only together with specificity, and few studies tested the two together.

And there is an uncomfortable gap. The tests show what companies **choose**. On whether the choice works out, the authors write that there was no evidence either way [@david2004, p. 52].

Another meta-analysis, by Inge Geyskens, Jan-Benedict Steenkamp and Nirmalya Kumar, came out in 2006 with a more optimistic tone. It found strong support for the theory in the make or buy choice, did not find specificity more predictive than uncertainty, and concluded that an arrangement aligned with the features of the exchange improves performance [@geyskens2006]. We read only the abstract of this second one.

Why do two syntheses of the same subject differ? One counts how many tests came out significant. The other combines effect sizes. Counting punishes small studies, in which a real effect does not reach significance. Combining may inherit the habit of publishing more of what worked. The explanation is this lesson's own, and it is a good reason not to quote either of them alone.

Two studies of a single industry help to show the mechanism.

- **Aircraft.** Silke Forbes and Mara Lederman looked at United States airlines that hand routes to regional companies, owned or contracted. Ownership shows up more where the weather is bad and where the route is more tightly connected to the rest of the network, in other words where the agreement has to be adapted all the time and where getting it wrong is expensive [@forbes2009].
- **Technology.** Michael Leiblein, Jeffrey Reuer and Frédéric Dalsace showed that comparing the performance of those who make with that of those who buy is misleading. Once the model takes account of the features of the firm and of the exchange, neither outsourcing nor doing it inside wins in itself. What counts is the alignment between the arrangement and the contractual risk [@leiblein2002].

Keep the second one for when somebody brings a chart of "companies that build grow faster". Companies that build are different in many other ways.

::: limite An aircraft is not software
None of these studies measures shop exchange systems. David and Han found 27 different measures of specificity [@david2004, p. 47], which makes it dangerous to carry percentages across. Use the direction, and not the number.
:::

## Line 4: buying ready-made means accepting another company's way of working
The middling score for "buy" hides the most expensive decision, which comes after the signature. The product expects one process. Caminho has another. Somebody gives way.

| What you do | Example at Caminho | What happens at the next update |
|---|---|---|
| **Adopt** the product's process | The shop starts to ask for the reason for the exchange from a fixed list | Nothing |
| **Configure** within what is provided | A 30-day limit instead of 15 | Check it |
| **Extend** through the door the product offers | A program of your own tells the stock system through the API | Test the door |
| **Modify** the product from inside | Changing the screen and the rule in the supplier's code | Redo it, at every version |

Ben Light studied two projects for integrated systems with modifications. His conclusion sums up the balance well: modifying can bring real benefit, and each case has to be weighed by its effect on future maintenance [@light2001].

That effect can be worked out. If there are $m$ modifications, each takes $h$ hours to redo and test, and $u$ versions arrive each year, the annual toll is $m \times h \times u$. Twelve modifications of six hours, with two versions a year, add up to 144 hours a year and 720 in five years. The numbers are invented. The formula teaches that the **number of versions** multiplies the debt, and that a product updated every week by its supplier will not take any modification at all.

The Federal University of Paraíba, in Brazil, lived through that sum. It adopted another university's system and began to alter the code, while the original kept releasing versions. Merging the two lines became an optional activity, done rarely because it was gruelling, full of conflicts, and quite often broke another module [@araujo2013, p. 71]. Anyone who stops merging has acquired, without deciding to, a system of their own.

The author of the dissertation also records where the pressure came from. The academic module was modified a great deal, because each university is free to set its own rules. The staff and assets modules followed federal laws and hardly needed changing [@araujo2013, p. 82]. This is Williamson's specificity, seen from the registry counter: where the rule is the same for everyone, buying works. Where the rule is yours, the product fights you.

## Line 5: renting hands over the operation, and the calendar as well
The highest total at Caminho belonged to the rented service, and its advantages are real. Nobody installs anything, nobody swaps a disk, the new version arrives by itself. The other side of that sentence is that **the new version arrives by itself**. The counter screen changes on a Tuesday in December because the supplier published it.

Three questions show what is really being rented:

1. **Who chooses the day of the change?** Ask whether there is notice, a test environment and a period in which you can postpone.
2. **What happens to a request that only we have?** It goes on a public list, becomes a paid project or does not exist.
3. **Who sees our data, and where?** The answer feeds the privacy gate.

## NAV's five questions applied to the counter
To share its systems out among the five models, NAV looked at five factors: how unique the need is, whether the system does a core task, how critical it is, how complex, and whether it uses technologies the agency wants to keep. The stronger they were, the stronger the case for bringing it inside. Ready-made parts and rented services would be used wherever possible for the rest [@lassenius2025, p. 22].

| Factor | Exchanges at Caminho | Points towards |
|---|---|---|
| Unique need? | No; Bento answered "nothing" | buy or rent |
| Core task? | It matters, and it is not why the customer chooses the shop | buy or rent |
| Critical? | On Saturdays and at Christmas, yes | demand availability from whoever supplies it |
| Complex? | Not very, with one exception: the link to stock | keep that link in-house |
| Technology worth keeping? | The stock API belongs to the chain | keep that link in-house |

The answers belong to the fictional case. The fourth and fifth rows are the interesting ones: they do not point to the system, but to **one piece** of it.

## Commissioning: who owns the program the contractor wrote?
The table of arrangements left one cell open: in a commissioned system, who can change it "depends on the contract". In Brazil, there is a rule for when the contract is silent. Law 9,609 of 1998 says that, unless agreed otherwise, the rights to a program developed during the contract, when development is what the contract is for, belong to whoever did the hiring [@lei9609, art. 4º].

It is a good start, and it does not solve the practical problem. Holding the right to a program is different from being able to change it. You still have to receive the code, with its history. You still have to manage to assemble and release it without the contractor. And you still have to know what the contractor brought along: libraries and parts of its own, used for many customers, are often left out of the agreement. Three questions in the first month are worth more than a handsome clause in the last:

- Has the code lived in a repository of ours since day one?
- Has anyone here ever released a version alone?
- What is on the list of things that are not ours?

Drafting clauses belongs to [aula:clausulas], and reading a real contract is work for a lawyer. Other countries have other rules, so check yours.

## What has to stay at home when you buy
Fine and Whitney drew a ladder of skills. At the top are the ones that any buyer needs. Further down come those that demand more and more knowledge of the thing itself [@fine1996, p. 17-18]. Translated to software, it shows which rung your team is standing on.

```svg alt="Staircase of nine skills, from finding who can supply to making it in-house; the first four are the minimum for buying" legenda="Each step needs more knowledge of the thing being bought. The blue bars are the minimum for buying well. The further down a team gets, the shorter the way back. Adapted from Fine and Whitney."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="12" y="14" width="170" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="14" width="5" height="22" fill="#6aaeff"/><text x="26" y="30" font-size="15" text-anchor="start" fill="#e6edf3">find who can supply</text><rect x="12" y="41" width="194" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="41" width="5" height="22" fill="#6aaeff"/><text x="26" y="57" font-size="15" text-anchor="start" fill="#e6edf3">write what you need</text><rect x="12" y="68" width="218" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="68" width="5" height="22" fill="#6aaeff"/><text x="26" y="84" font-size="15" text-anchor="start" fill="#e6edf3">compare proposals</text><rect x="12" y="95" width="242" height="22" rx="4" fill="#6aaeff" opacity=".28"/><rect x="12" y="95" width="5" height="22" fill="#6aaeff"/><text x="26" y="111" font-size="15" text-anchor="start" fill="#e6edf3">check what arrived</text><rect x="12" y="122" width="266" height="22" rx="4" fill="#facc15" opacity=".28"/><rect x="12" y="122" width="5" height="22" fill="#facc15"/><text x="26" y="138" font-size="15" text-anchor="start" fill="#e6edf3">improve the proposal</text><rect x="12" y="149" width="290" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="149" width="5" height="22" fill="#34d399"/><text x="26" y="165" font-size="15" text-anchor="start" fill="#e6edf3">help with technique</text><rect x="12" y="176" width="314" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="176" width="5" height="22" fill="#34d399"/><text x="26" y="192" font-size="15" text-anchor="start" fill="#e6edf3">help with operation</text><rect x="12" y="203" width="338" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="203" width="5" height="22" fill="#34d399"/><text x="26" y="219" font-size="15" text-anchor="start" fill="#e6edf3">improve it later</text><rect x="12" y="230" width="362" height="22" rx="4" fill="#34d399" opacity=".28"/><rect x="12" y="230" width="5" height="22" fill="#34d399"/><text x="26" y="246" font-size="15" text-anchor="start" fill="#e6edf3">make it in-house</text><text x="392" y="30" font-size="15" text-anchor="end" fill="#6aaeff">minimum</text><text x="392" y="49" font-size="15" text-anchor="end" fill="#6aaeff">to buy well</text><text x="392" y="278" font-size="15" text-anchor="end" fill="#34d399">you can go back to making</text></svg>
```

Applying it to Caminho is this lesson's doing. The team of two manages the first four rungs: finding who can supply, writing what it needs, comparing replies and checking what arrived. It manages the fifth, improving the proposal, for the stock part. It cannot help the supplier technically, and does not need to. In payments, it reaches only the third, and that is a risk worth writing down.

The ladder also shows how the way back gets lost. Nobody decides to forget. The person who wrote requirements leaves, the vacancy becomes a service subscription, and two years later the specification is being written by the supplier itself. The plainest sign to watch: **who wrote the last change request, us or them?**

## One decision per piece
Bento and Otávio split the system into pieces and discussed them one at a time.

```svg alt="Five parts of the exchange system: counter screens, buy; rules, configure; link to stock, build; refund the money, use what exists; report, build small" legenda="Blue belongs to the supplier, green to the chain, purple was already there. The in-house team looks after the two green parts, and not the whole system."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="14" y="16" width="176" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="102.0" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">counter screens</text><text x="102.0" y="56" font-size="15" text-anchor="middle" fill="#6aaeff">buy</text><rect x="210" y="16" width="176" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="298.0" y="37" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">exchange rules</text><text x="298.0" y="56" font-size="15" text-anchor="middle" fill="#6aaeff">configure</text><rect x="112" y="108" width="176" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200.0" y="129" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">link to stock</text><text x="200.0" y="148" font-size="15" text-anchor="middle" fill="#34d399">build</text><rect x="14" y="200" width="176" height="50" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="102.0" y="221" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">refund the money</text><text x="102.0" y="240" font-size="15" text-anchor="middle" fill="#c084fc">use what exists</text><rect x="210" y="200" width="176" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="298.0" y="221" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">purchasing report</text><text x="298.0" y="240" font-size="15" text-anchor="middle" fill="#34d399">build small</text><path d="M190 41L210 41" stroke="#94a3b8" stroke-width="2.5"/><path d="M120 66L160 108" stroke="#94a3b8" stroke-width="2.5"/><path d="M170 158L120 200" stroke="#94a3b8" stroke-width="2.5"/><path d="M230 158L280 200" stroke="#94a3b8" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M120 66L160 108"/></circle></svg>
```

| Piece | Origin | Reason |
|---|---|---|
| Exchange record and counter screens | Buy | Every shop does it the same way |
| Exchange policy rules | Configure in the product | Limits and reasons change; the format is common |
| Link to stock | Build | This is where the chain really is different |
| Refunding the money | Use the payment service already in place | Regulated, and mistakes are expensive |
| Report for purchasing | Build small, on exported data | A question of their own, with a short life |

The decision to buy still stands, and now everyone knows where the team of two belongs: on the link to stock. Klotz describes the same movement on a larger scale. Instead of replacing the whole platform, a company keeps the base it bought and builds the modules in which it is different [@klotz2026, p. 12]. The risk of this design is pretending there is a boundary where there is none. If the counter screen has to ask the stock system ten questions per exchange, the crossing is thick, and the cut is in the wrong place.

## The smallest piece needs an origin too: the purchasing report
In Caminho's table, the last row says "build small". Small pieces get little discussion, and they are the ones that stay live for years without an owner. This one is worth opening up.

Lara looks after purchasing. She wants to know **why returns are rising**: the size came out wrong, the seam split, the photo misled. The product they bought already has a dashboard, which shows totals per shop and per week. It does not separate causes or let anyone write a comment. Bento offers an app of their own, with the causes worked out and a comment field. The amounts are invented.

| Option | Cost per month | Gains | Loses |
|---|---|---|---|
| Only the product's dashboard | 0 | It is live today | Lara sees the rise and does not know the reason |
| App on all the time | 310 | Causes and comments at any hour | Pays for 720 hours a month for a Monday reading |
| App open on Mondays and Tuesdays, in working hours; dashboard the rest of the time | 35 | Causes at the time of the decision | Two screens to maintain, one of them sometimes closed |
| Both, each with its own calculation | 310 | Each area keeps its own | Two totals of returns for the same week |

The fourth option is seldom proposed aloud. It happens, when the two screens are born in different months. So Bento and Lara's first decision is not about the screen: **one calculation, published in one place, and the screens read from there**. With it, the choice of screen becomes cheap to undo. The same device, in another scene, appears in [aula:reversivel].

They chose the third. The rhythm of the decision set the hosting: purchases close on Tuesday, and on Thursday nobody needs the causes. For the days when the app is closed, a five-line summary goes out by message.

### What Bento left unsaid, and what Lara noticed
Bento lost the argument over the whole system. This app is what was left for him to build, and the team has two people. He defends the idea with good arguments and speaks a little too fast. Lara notices, and she has an interest of her own: if she praises it too much, she becomes the only user of a tool she cannot maintain. Otávio, who pays for the hosting, hears "app" and thinks of one more system for ever.

The conversation changes when Lara asks: "how will we know that we can switch it off?". They write it down there and then:

- **It stays** if, in four months, at least three orders to suppliers have changed because of a cause shown there.
- **It goes** if people look only at the total. In that case, the product's dashboard answers.
- **Who counts:** Lara notes the orders. **Who decides:** Otávio, in May, and not Bento.

The author's practice is to write the **retirement criterion on the day the piece is born**. Agreeing beforehand on a minimum to reach was among the three most effective techniques in an experiment on letting go of projects that go badly [@simonson1992]. And the last line has support of another kind. Mark Keil and Daniel Robey interviewed 42 systems auditors about projects in trouble. In most cases, what made the organisation change course was somebody such as a senior manager, internal audit or an outside consultant. No factor always turned things around [@keil1999]. We read both abstracts. The second heard only auditors, who tend to remember the part played by audit, and deals with large projects. For a small app, the lesson that remains is modest: do not ask whoever built it to be the only person deciding its end.

The arrangement has a human cost. Bento will work for four months on something that may finish. Otávio tells him so beforehand, and not in May: "if it goes, the work was not wasted. We will know which causes matter, and that goes into the request to the product's supplier".

::: exercicio Give a small piece an origin and an end
A company canteen wants to let people know when the queue is short. The options: a poster with the quietest times, an app with a camera, a form filled in at the till. Choose the origin, say at what hours it has to work, and write the retirement criterion.
:::
::: solucao
A defensible answer starts with the poster, based on two weeks of counting. It costs an afternoon, and the queue matters only from 11.30 am to 2 pm. If the poster does not shift the times within a month, the form comes in for one more, only in that interval. The camera stays out: it records people to answer a question that a count settles. Retirement: "it goes if the midday wait does not fall from 12 to 8 minutes in two months. The till measures; the canteen manager decides".

**Marking, from 0 to 5.** The origin follows the size of the question (1). The hours come from the decision (1). The criterion has a number and a date (2). Whoever decides the end is not whoever built it (1).
:::

**One step up.** A principal keeps a list of the small pieces, with the date on which each one should have gone. A director reads something else in that list: why does a good person need an app of his own to have something that is his? Perhaps Bento lacks a part of the system where his contribution shows, and that is settled in another conversation.

## The right origin today may be the wrong one in three years
The choice has an age. Toyota developed and made practically all its engines, designed its transmissions and outsourced 70% of their production, and depended on suppliers for the whole of its electronics. As electronics grew in value and importance in the car, it began to bring that knowledge inside [@fine1996, p. 15-16]. NAV made the opposite move with part of its portfolio: core systems tied to old technology, or near the end of their lives, stayed with the suppliers, because learning to look after them was not worthwhile [@lassenius2025, p. 22].

A common sequence in small organisations, in this lesson's reading, is to rent in order to learn, buy or build once the need is clear, and go back to renting when the thing becomes ordinary. It works only if two conditions are looked after from the start: the data comes out whole, and somebody writes down what was learned from the rented service. Without the first, the sequence jams. Without the second, the company builds a copy of the service it wanted to leave.

That is why the decision record asks for an event, and not only a date. "Read again when exchanges start to set us apart" is good. "Read again if more than 10% of exchanges fall outside the product's rule" is better, because somebody can count it.

# quebre
## A billion dollars to buy ready-made and change everything
The most instructive case about buying ended up in a subcommittee of the United States Senate. Between 2004 and 2012, the Air Force tried to replace hundreds of old logistics systems with one integrated commercial product. It spent 1.1 billion dollars, and nothing went into use. When it was cancelled, the estimate was that another 1 billion would deliver a quarter of what had first been wanted [@senado2014, p. 1 and 8].

The decision to buy had a good reason behind it. The product already carried proven practices, and the hope was to reduce the need for adaptation. In 2006, the programme's strategy put it in so many words: **do not modify the commercial software**, test thoroughly, have a single governance structure and look after the change with people. In the 2012 post-mortem, the Air Force itself concluded that the programme had done the opposite on all four [@senado2014, p. 2 and 10-11].

What happened between one document and the other? When the contractor proposed changing the process to fit the product, staff asked for the product to be changed. The report adds six programme managers in eight years, poor training and a risk identified in 2004 that nobody dealt with [@senado2014, p. 2-3 and 9]. There is also a pure purchasing mistake: the tender did not distinguish **integrated** software from **integratable** software. Three parts arrived that did not yet work together, and two years went on trying to join them [@senado2014, p. 6].

A caution about the source. The report comes from a political investigation and leans heavily on the account of the contractor, which had an interest in showing its client as resistant. "Cultural resistance" is a comfortable diagnosis for whoever made the sale. The question the text leaves unanswered is whether people on the ground were right in any of their refusals. Whoever repairs aircraft knows things the product does not.

What to take away: **buying is a decision about your own process**. An organisation that will not change the way it works is not buying. It is building on top of another company's code, in the most expensive spot there is. And the rule "do not modify", written in a document, is worth nothing if nobody has the authority to say no to the fiftieth reasonable request.

## An agency that brought everything back, and what the accounts showed
NAV manages a third of the Norwegian state budget. It was created in 2006 with about 300 systems and 600 contracts, and decided to hand the development of most of them to suppliers. The reasoning was that the best knowledge is in the market, and that it was not for the agency to compete for it. The choice was made by the technology department and **was not treated as strategic** at the time [@lassenius2025, p. 7-8].

Ten years later, the journey back began. The stated reason was cost. Along with it came lack of control, slowness and a recurring complaint: the argument over what was a defect, already paid for, and what was a change, charged separately. Switching supplier was expensive too, because knowledge piled up with them and not with the agency [@lassenius2025, p. 17-18]. In about three years, most of it came home. The number of developers went from 90 to 309 [@lassenius2025, p. 25].

The outcome is a lesson in honest accounting:

| What was expected | What was measured |
|---|---|
| Spend less | Total spending on technology staff stayed about the same |
| "Double the output for half the price" | There was no productivity data, either before or after |
| More work done | From 1,400 to 1,750 person-years, for the same money |
| Deliver faster | From four big releases a year to continuous release |
| Use more rented services | It did not happen; there had been too much optimism in 2016 |

The rows come from the study [@lassenius2025, p. 38-41]. The average cost of a person-year fell from 1.8 to 1.1 million kroner. The paper speaks of 34%; with the rounded values it shows, the sum gives 39%. The difference must come from rounding, and we quote both.

Three cautions before waving the case as a flag. One of the authors worked at the agency during the research. The 61 people interviewed were mostly participants in the change, and the authors themselves warn that the picture may be idealised [@lassenius2025, p. 12 and 51-52]. And everything happened together with the adoption of a new way of working, so nobody can say how much of the speed came from bringing the work home. The four-year contracts were honoured to the end, and the suppliers helped with the handover, and were paid for it. Without that cooperation, the story might have been another one.

The same authors' literature review found only one case of a failed return, and they suspect that failures do not get published [@lassenius2025, p. 4].

## Built over thirty years, replaced by a product, and now?
The reverse case exists as well. The department that looks after veterans in the United States has used, for more than thirty years, an electronic health record that is technically complex, expensive to maintain and poor at exchanging data with other services. Three attempts to replace it since 2001 did not succeed. The fourth, in 2017, was to buy the same commercial product chosen by the armed forces, so that a person's data would live in a single system [@gao2025, p. 1 and 5-6].

The reason is a good one, and no total of scores would have captured it: integration with one particular neighbour. Execution has been hard. The system went into five hospitals between 2020 and 2022, and the roll-out stopped in April 2023, over patient safety and complaints from users. By mid-2024, 12.7 billion dollars had been committed. An independent estimate from 2022 put the whole life at 49.8 billion, and the audit office was pressing for that number to be updated. According to the report's highlights page, in September 2024, 75% of 1,670 users disagreed that the new system made them as efficient as possible [@gao2025, p. 6-9].

What cannot be concluded: that the old system was the better choice. Nobody has measured the world in which it carried on. The report covers the first five hospitals and records improvement since 2022. In December 2024, the department announced that it would resume, with four sites planned for mid-2026 [@gao2025, p. 9]. We have not checked what happened afterwards. What can be concluded is modest and useful. **A system made at home over decades holds thousands of decisions that nobody wrote down.** Anyone who compares the new product with the old one's list of functions is comparing two lists, and not two kinds of work.

## The fourth way: using the neighbour's system
The Federal University of Paraíba had old, fragile systems and nobody who understood them. Around 2010, the team studied two ways out: develop, or adopt a successful system from another institution. It visited the Federal University of Rio Grande do Norte, which had written its own, estimated the cost of developing from market averages, and concluded that adopting was far more viable in money terms. The cooperation agreement was signed in November 2010 [@araujo2013, p. 48-49].

This is an origin that the three verbs do not reach. The writer is a peer, with the same problems and no interest in selling. The code comes along, so it can be changed. And it can be changed **too much**, as the previous part showed with the merging of versions.

The source is an account by an analyst who took part in the implementation, with no comparison with the road not taken. It serves to show that the option exists, and where it hurts.

In the Brazilian federal government, looking for this option is an obligation. Normative Instruction 94, of 2022, requires the preliminary study to compare solutions by looking at what other bodies with a similar need have adopted, the market alternatives, the public software available, the different models of provision, and the possibility of acquiring it as goods or hiring it as a service. Solutions that are not viable are put on record [@in94, art. 11]. It is, in the language of regulation, what this lesson argues for: open the list before you open the spreadsheet, and keep the reason for each refusal. We read the text published on the government portal; check for amendments before you use it.

## Nine to seven: were the people who decided satisfied?
Kai Petersen and colleagues gathered 22 industrial cases in which the origin of a part of the software was chosen. The final decision was seen as negative in nine, positive in seven and neither in the rest. The study also noted that the published methods for this choice are almost all optimisation, with determined answers, and that the processes used for architecture decisions in groups seemed to serve better [@petersen2018].

What do the nine mean? Less than it looks. "Seen as negative" is perception, measured afterwards, by those who lived with the result. These are 22 selected cases, not a random sample. And nobody knows whether the other options would have been better. Even so, the score knocks down a common expectation: that a decision made with a method tends to end well.

The remark about methods has a practical consequence. A weighted spreadsheet assumes that the options are given, the scores are known and only the sum is missing. In real cases, the options change during the conversation. That is what happened at Caminho when somebody asked "and if the supplier brings the proof?".

## Twenty years of studying outsourcing, and what they explain
Research on handing technology to third parties is extensive. Mary Lacity and colleagues gathered 164 empirical papers published between 1992 and 2010 and coded 741 relationships between causes and effects. Two separate models came out. One explains the **decision**: motives, features of the exchange and of the firm, and the influences on it. The other explains the **outcome**: the capabilities of client and supplier, features of the relationship, the contract and the way the decision was made [@lacity2010].

Notice what changes from one to the other. The capabilities of both sides and the quality of the relationship appear in the outcome. This lesson's reading: nearly all the energy goes into the choice, and hardly any into who will steer the relationship afterwards. We read the abstract, which gives no effect sizes, and the period ends before today's rented services.

## The decision now taken inside the editor
There is a recent change that few companies have noticed. When a programming tool with artificial intelligence receives a request, it decides by itself whether to write the function or bring in a ready-made library. It is build or buy in miniature, hundreds of times a week, often without telling anyone.

A research protocol registered in 2026 to study this gathers what has been observed so far: in an analysis of 2,430 requests, the tool built its own solution in 12% of cases, and the preferred library changed from one version of the model to another [@lulla2026, p. 2]. The protocol has no results yet. It will test which instructions manage to steer those choices.

While the result is on its way, the precaution is cheap: the list of components that enter the system needs an owner and a review, whether a person or a machine made the choice.

## A country also decides whether to build, and its answer is plural
A recent choice shows the same structure at another size. Governments are asking whether to buy access to language models, usually from foreign companies, or to build their own. A group that includes people who led the public models of Singapore and Switzerland wrote a guide to that decision [@lu2026, p. 1].

Three points in the text serve any company. The first: between buying and building there is a scale, and not a wall. It goes from using someone else's interface, through hosting a licensed model or adjusting an open one, to training from scratch, with cost and autonomy rising together [@lu2026, p. 4-5]. The second: building means having **control over how it evolves**, and not doing everything with your own hands. A university, a laboratory or a controlled company can do it [@lu2026, p. 4]. The third: in both countries, the home-made model lives alongside bought ones, used for what is ordinary or not very sensitive [@lu2026, p. 16].

The authors' interest is in plain sight. People who built are telling us why building made sense. The motive the text gives for Singapore is to build up capability, which matches Fine and Whitney: sometimes you build in order to go on knowing, and the product is the knowledge. If that is the reason, write it that way in the record, because the system will be judged by a different yardstick. Hiring artificial intelligence has its own lesson in [aula:fornia].

## Whoever recommends gains from the answer
Look for the interest behind each voice. The consultancy that implements products writes about the risks of building. The one that hires out people writes about the risks of products. One of the recent papers on the subject, with a decision-support method, is by four people at Accenture, which sells both sides, and is illustrated with a single case [@misra2026, p. 1-2]. The framework in a Finnish dissertation of 2026, on building or buying sales agents, was born in a consultancy and validated in one workshop [@nurmi2026]. That does not make them false. It makes it compulsory to ask what was left out.

There is interest at home too. People who program would rather build, people who operate would rather someone else did the operating, and people who answer for the budget would rather have the line that fits this year. In the meeting at Caminho, each person was protecting something legitimate. The method is there to put those interests on the table, and not to pretend that nobody has any.

And some people pay without being in the room. When NAV brought the work back, people whose jobs were to liaise with the suppliers were left without a place. One team lead said that many of them spent months with nothing to do, and were frustrated. When they left, the agency lost knowledge of the business [@lassenius2025, p. 27]. At the veterans' department, the people who paid were the ones giving care. One line of the decision record ought to have this heading: **who works differently on Monday, and who asked them**.

# agora
## The decision record, filled in
A choice of origin outlasts the memory of whoever made it. The template below fits on one page. It is filled in for Caminho, and serves as a starting point for yours.

| Field | Caminho's decision |
|---|---|
| Problem, with no solution mentioned | On Saturdays the exchange queue doubles, and the notebook cannot say who exchanged what |
| Unforeseen decision we do not hand over | Accepting or refusing an exchange outside the rule |
| Gates | Erase data when asked, proved by our own test. Only this one |
| Options examined | Build, buy and operate, rent, join another chain's system |
| Out, and why | Rent: no proof of erasure. Join: no similar chain agreed to talk |
| Origin by piece | Counter bought; link to stock built; payment on the current service |
| What we will not modify | The product's code. Who can grant an exception: Bento, with a written reason |
| Who works differently | Counter staff; two heard before the choice, six more in the pilot |
| What would make us go back | Erasure test accepted; exchanges start to set us apart; losing the two people who operate |
| Date for reading again | February, after the Christmas exchanges |

The fifth field is the one that saves most time later. In a year somebody will ask why they did not rent, and the answer will be there, with the condition that would change it. Records of this kind have a lesson of their own in [aula:adr].

## Ninety minutes for a decision of this size
The times are this lesson's suggestion.

1. **Ten minutes with no solution on the table.** Each person writes the problem in one sentence, without naming a product. If the sentences disagree, that is what the meeting is about.
2. **Ten minutes to open the list.** Read the table of arrangements at the start of this lesson and ask of each one: "does this exist here?".
3. **Fifteen minutes for the gates.** Three at most. Each with an origin, a test and an owner.
4. **Fifteen minutes to cut into pieces.** Draw what passes between them. Thick arrows are not to be cut.
5. **Twenty minutes to compare**, piece by piece, only what got through.
6. **Ten minutes of swapped defence.** Whoever prefers building argues for buying, and the other way round. An argument that nobody can defend sincerely is weak.
7. **Ten minutes to write** the record, with the refusals and the date for reading again.

A small, reversible decision does not deserve ninety minutes. If switching later costs a week, choose and move on.

## When the whole team is you
Many people decide the origin of a system alone, between one support call and the next. An honest version for that size fits on four lines.

1. **Rent or use ready-made by default.** Your hour is the scarcest resource, and operating costs hours every week, holidays included.
2. **One gate only:** can I get my data out in a file that another program opens? Test it today, with the real data.
3. **Build only the glue.** A small program that carries data from one service to another is yours, fits in your head and can be thrown away.
4. **Write down where the passwords, the contract and the glue are.** The person who will need this is not you.

The argument against building, here, is not a technical one. It is that there is no second person.

## A conversation with whoever lost
Bento wanted to build and was told no. The decision is right, and the relationship with him matters too: he is the one who will operate the product. Compare two conversations.

**The one that shuts the door.** "It has been decided, the numbers were clear." The numbers were 3.25 and 2.45, and Bento knows that the scores for control and speed were chosen by people.

**The one that leaves work to do.** "You were right about one thing: the link to stock is ours, and it will be built. I would like you to look after it. And I would like you to write what would make us review the purchase. If that day comes, the discussion starts from your page." Bento leaves with part of what he wanted, and the company leaves with the condition for going back written by the person most motivated to watch for it.

The same goes for the supplier you turned down. Say which gate was missed and what would open it. It is fair, it costs one e-mail, and it keeps an alternative alive for the next renewal.

## Exercises
::: exercicio 1. Classify without using the three verbs
A clinic uses an open source diary program, installed and updated by a contractor. The clinic asked for a new screen, and the contractor wrote it. Answer the four questions in the definition. Who is in trouble if the contractor closes?
:::

::: solucao
Who writes: the community, plus the contractor for the new screen. Who operates: the contractor. Who can change it: anyone with access to the code, which in practice means the contractor, because the clinic does not program. Who else uses it: other clinics, except for the new screen.

If the contractor closes, the program goes on existing and another firm can take over. The new screen depends on the clinic having its code and the right to use it. That is the question missing from the contract. Open source changes **who is allowed** to change things. It does not guarantee **who knows how**.
:::

::: exercicio 2. The weight that would imitate the gate
A school compares systems with scores from 0 to 10. On the requirement of working with a screen reader, 7 or more passes. Scores are whole numbers. What minimum weight would make the total never prefer one that failed? And if there are only three levels of score, 0, 5 and 10, with 5 failing?
:::

::: solucao
First case: $b-a=10$ and $d=1$, because 6 fails and 7 passes. The weight is $10/11 \approx 91\%$.

Second case: $d=5$, from the failing 5 to the passing 10. The weight is $10/15 \approx 67\%$. A coarser scale needs a smaller weight, and even so only a third is left for everything else. The conclusion does not change: put the requirement outside the total.
:::

::: exercicio 3. How many gates the list can take
Four suppliers, each passing each requirement with a chance of 90%, independently. With how many requirements does the chance of nobody being left go above 10%? Does the independence assumption make the result pessimistic or optimistic?
:::

::: solucao
Look for the smallest $k$ with $(1-0.9^k)^4 > 0.10$. The fourth root of 0.10 is 0.562, so we need $0.9^k < 0.438$. With $k=7$, $0.9^7=0.478$ and the chance is 7.4%. With $k=8$, $0.9^8=0.430$ and the chance is 10.5%. The answer is **eight**.

If passes travel together, whoever passes one tends to pass the others. It becomes more likely that at least one gets through everything. Independence is, in this case, pessimistic. The opposite also exists: a requirement for installation on your own premises and another for operation by the supplier almost exclude each other, and then the sum is optimistic.
:::

::: exercicio 4. The tool that doubles the speed
A system would cost 2 million over eight years if built, of which 25% for writing. Rented, it would cost 1.8 million over the same period. The team says that, with new tools, it delivers twice as many tasks when writing. Does the comparison flip? And if the gain also reaches a third of the remaining cost, with the same intensity?
:::

::: solucao
Writing costs 0.5 million. At double the speed, it falls to 0.25. The total goes to 1.75 million, below 1.8. The comparison flips by 0.05 million, or 3%, far less than the uncertainty of the estimates. Say "a tie".

In the second case, a third of 1.5 million is 0.5, which falls to 0.25. The total goes to 1.5 million, with an advantage of 0.3. What decides is an assumption about maintenance, and not the speed of writing. That is what deserves a pilot. And someone still has to ask whether the supplier, with the same tools, will lower its price.
:::

::: exercicio 5. Where to use the scissors
A system has three parts. Between A and B pass 4 types of message, stable for two years. Between B and C pass 30 types, and 12 changed in the last quarter. The market offers one product that does B, one that does A and one that does B and C together. The budget allows only one purchase. What do you recommend examining first, and why?
:::

::: solucao
The boundary between B and C is thick and changes a lot. Buying B alone puts a contract right on top of it, and every change becomes a negotiation. It is the worst of the three, by Baldwin's logic.

Buying A cuts at the thin crossing. Buying B and C together does too: the only boundary left is the same thin crossing, from the other side. Between those two, the criterion stops being the boundary and becomes everything else: where the organisation is different, where it hurts most today, which product gets through the gates. One caution: 30 types of message may be a sign that B and C are a single module that somebody separated by mistake. If so, redesigning may pay better than buying.
:::

## Qualifying case: the Umbu Network's admissions desk
The Umbu Network, fictional, brings together 60 community nurseries. It wants a system for its waiting list. A municipal law sets the priority criteria, and the council has changed them three times in four years. The numbers are invented.

| Fact | Build | Buy and operate | Rent |
|---|---|---|---|
| Cost over six years | 3.1 million | 2.4 million | 1.9 million |
| Ready in | 14 months | 6 months | 2 months |
| Changing a priority criterion | 2 weeks | 2 months, charged separately | "in the next cycle", no date |
| Shows why one child went ahead | yes, if made that way | partial report | does not show it |
| Team today | 2 people, one leaves in March | the same | the same |

Three more facts. The next admissions period opens in five months. A nursery cooperative in another city has a system of its own and agrees to hand over the code, without support. And the public defender's office has already asked, twice, for an explanation of the order of the list.

::: exercicio 6. Recommend and defend
Write a recommendation of up to one page. Say what the gates are, how you cut the system, what origin each piece has, what happens five months from now, what would change your mind and what information is missing.
:::

::: solucao Annotated solution
There is no single answer. A defensible one follows.

**Gate.** Explaining the order of the list. Families have a right to understand why they are waiting, and the defender's office has already asked. Renting goes out while it does not show this. "Changing a criterion in time to comply with the law" is the second gate, with a threshold: before the admissions period that follows the change. "Being ready in five months" is **not** a gate. It is a strong wish, with an alternative: open the period with the current process, reinforced.

**Cut.** The priority rule is the part that is specific, unstable and has to be explained. Family records, documents and notices are the same in any network. The cut goes between the rule and the rest. Little crosses it: the list of children with their priority data, and the ordered list with the reason for each position.

**Origin.** Rule: built, small, with tests written from the law. The rest: bought, if the product accepts an order worked out outside it. That condition has to be tested before anything is signed, and it decides the case.

**The cooperative's code** deserves a visit. It may serve as a basis for the rule. Without support and with one person leaving, adopting it whole is building with a head start and the same maintenance bill.

**In five months.** The period opens with the current process, with a spreadsheet of the rule checked by two people and the explanation of the order printed. It is not elegant, and it gets through the gate.

**What would change the recommendation.** The product not accepting an outside order. The supplier of the service showing the explanation and a contractual deadline for changing criteria. The person leaving in March not being replaced: then building anything is out.

**What is still unknown.** Who maintains the rule in three years. What waiting costs a family. What the nurseries do today outside the list, because they know the neighbourhood.

**Marking criteria.** (1) Separates gate from wish and justifies each. (2) Does not treat the three cost figures as decisive: the difference between 2.4 and 1.9 buys an unmet obligation. (3) Cuts the system instead of choosing a verb. (4) Recognises the risk of a one-person team. (5) Says what happens on the date. (6) Names who is affected. A recommendation to build everything can score highly if it solves item 4. So can one to rent, if it turns both gates into clauses with a test **before** signature. Choosing by the lowest cost line fails.
:::

## A piece of research that fits in one term
**Question.** Does opening up the list of origins, before comparing, change the choice?

**Method.** Twenty real teams with a decision pending. Half receive the table of six arrangements and the question per piece. Half follow their usual process. Lots are drawn by team.

**Data.** How many options enter the record, how many pieces have different origins, what the choice was. Six months later, the same question to the people affected: "what do you do today that you did not do before?".

**Threat to validity.** A team that agrees to take part is already more careful. Six months do not show maintenance. And more options may mean confusion, and not quality. That is why the choice is described, and not scored.

# lembrar
## Where the people who study this disagree
::: debate What decides: the cost of contracting or the knowledge you want to keep?
Williamson's line answers with cost: do it inside when the relationship is too specific and risky for a contract. The tests give that prediction real and partial support, 58% in its most direct form [@david2004, p. 48].

The competence line answers with knowledge: do inside whatever you cannot afford to forget. Fine and Whitney put the ability to decide and to steer at the centre, and not the item [@fine1996].

They disagree on one concrete case. An activity that is specific and **has no strategic importance** stays inside, according to the first, to escape the contractual risk. According to the other it can go, provided somebody still knows how to specify and check. This lesson's reading is that the second helps more in software, because the first thing to be lost is the ability to understand what was delivered. NAV is an example: it could not challenge proposals it did not understand [@lassenius2025, p. 18].
:::

::: debate Has writing software become cheap enough to change the answer?
In 2026, part of the market bet that it had, and that many rented services would lose their reason to exist. Klotz examines seven factors and concludes that the thesis is overstated for most categories. He adds a point that is often missing: building with rented artificial intelligence creates another dependency, on the supplier of the model. The company owns the code and rents the hand that writes it [@klotz2026, p. 1, 7 and 9-10].

The experiments point in different directions depending on the date, the task and the experience of those taking part [@becker2025; @cui2026; @metr2026]. All of them measure writing tasks. None measures eight years in the life of a system.
:::

## What remains unanswered
::: aberto Does the aligned choice work out?
**Why it is open:** David and Han found no tests comparing how arrangements perform in the conditions in which the theory recommends them [@david2004, p. 52]. The 2006 meta-analysis sees improvement with alignment [@geyskens2006]. In software, this search did not find a study with that comparison.
**Method:** follow decisions from the start, recording the features before the choice, in organisations that decided similar things in different ways.
**Data:** planned and actual cost and time, use, requests met, decision reviewed or not.
**Threat:** those who choose to build tend to have better teams; the effect of the team gets confused with that of the choice.
**What would change the conclusion:** if misaligned decisions do as well as aligned ones, the skill of steering matters more than the origin.
:::

::: aberto Is bringing it back worthwhile?
**Why it is open:** the NAV study found no clear saving and warns that earlier work measures success through the perception of those who took part [@lassenius2025, p. 6 and 38-40].
**Method:** before and after, with a group of systems that stayed outside as a comparison.
**Data:** cost per system, time to change, incidents, people leaving.
**Threat:** the systems brought back are the most important, and get more attention.
**What would change the conclusion:** if the gain also appears where the way of working did not change, it belongs to the origin, and not to the new method.
:::

::: aberto Who chooses when the tool chooses?
**Why it is open:** the protocol by Lulla and colleagues records that there was no controlled experiment on what governs these choices [@lulla2026, p. 1].
**Method:** theirs, with tasks in which building and bringing in are both possible, varying the instructions given to the tool.
**Data:** choice made, notice given or not, licence and maintenance of the chosen component.
**Threat:** the model changes every few months, and the result ages with it.
**What would change the conclusion:** if a written ban is obeyed almost always, governance can be a text file. If not, it needs a barrier at delivery.
:::

## When to use none of this
If the choice is cheap to undo, experiment. If a law already settles the origin, discuss how to comply with it well. If the organisation has nobody to operate and nobody to check, the first decision is about people, and any verb will fail without it. And if the decision has already been taken and only "the document" is missing, refuse to be the ornament: write that it was a choice by the board, with the reason it gave. An honest record of a preference is worth more than a spreadsheet made to order.

## Six questions to take in on Monday
1. What is the problem, said without a product's name?
2. Which unforeseen decision are we unwilling to leave with another company?
3. What are the gates, and which test of ours proves each one?
4. Where is the crossing between the pieces thin?
5. If we buy, who has the authority to say no to the next request for a modification?
6. After we sign, who here will still be able to say whether what arrived is right?

The next question, "and how tied are we?", belongs to [aula:lockin].
