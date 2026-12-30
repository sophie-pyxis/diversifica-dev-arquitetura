# ideia
## To promote is to sign for a behaviour
When a program changes, somebody reads the difference between two versions of the code. When a prompt changes, the difference is three words, and nobody can read their effect. When the supplier swaps the model underneath, there is no difference to read at all. The system behaves in another way, and the repository is the same.

That is why promotion is a separate act. Somebody looks at the evidence and says: "from now on, this behaviour is ours, and I answer for it".

::: definicao Promotion, in this lesson
A **package** is everything that determines the answer: instruction, model with the date of its version, parameters, sources it consults, tools it may use and rules that filter the output. **To promote** is to point the production alias at a package that has passed a criterion written beforehand, with the name of the person who decided and a tested way back.
:::

The definition has four pieces, and each one fails in its own way.

| piece | without it |
|---|---|
| whole package | one thing is evaluated and another released |
| criterion written beforehand | any result looks good enough |
| name of the person who decided | everybody took part and nobody answers for it |
| tested way back | you find out in the small hours that going back does not go back |

## The model is half of the package
A study by Wanqin Ma, Chenyang Yang and Christian Kästner shows why the package has to be a single thing. They combined four ways of writing the same instruction with five models from the same supplier, on a task of spotting offensive comments. Moving to a newer model **lowered** accuracy in 58.8% of the combinations. And in 55% of the moves, the same new model helped some instructions and harmed others [@ma2024, p. 4].

These are two datasets, one task and models from 2022 and 2023. The exact number has aged. The lesson that stays: "this model is better" is not a complete sentence. Better **with which instruction** and **at which task** is missing.

A 2026 report found the same from the other side, changing only the instruction. Adding generic, well-meant rules helped one task and, in the worst fall observed, brought another down from 26 to 9 correct answers in 30 [@commey2026, p. 1]. It has a single author, 30 cases per task and small models.

```svg alt="A box with five pieces: instruction, dated model, parameters, sources and filters. The production alias points to it. The previous version waits below, with an arrow back" legenda="The alias points to the whole box. Changing any piece makes a package nobody has evaluated."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="14" y="40" width="190" height="200" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="109" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">the evaluated package</text><rect x="28" y="52" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="72" font-size="15" text-anchor="middle" fill="#e6edf3">instruction</text><rect x="28" y="89" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="109" font-size="15" text-anchor="middle" fill="#e6edf3">dated model</text><rect x="28" y="126" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">parameters</text><rect x="28" y="163" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="183" font-size="15" text-anchor="middle" fill="#e6edf3">sources</text><rect x="28" y="200" width="162" height="29" rx="5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2.5"/><text x="109" y="220" font-size="15" text-anchor="middle" fill="#e6edf3">filters</text><rect x="256" y="52" width="130" height="50" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="321" y="83" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">production</text><rect x="256" y="178" width="130" height="50" rx="6" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="321" y="209" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">previous</text><path d="M256 77H214" stroke="#34d399" stroke-width="3"/><path d="M214 71l-9 6 9 6z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M256 77H212"/></circle><path d="M321 178V112" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><path d="M315 112l6-9 6 9z" fill="#facc15"/><text x="312" y="146" font-size="15" text-anchor="end" fill="#facc15">way back</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#a9b7c6">one piece changes: another package</text></svg>
```

## What stays in the neighbouring lessons
How to build the cases is in [aula:golden]. Why a score is not a test is in [aula:avalnaoteste]. The model that judges another is in [aula:juiz]. Comparing in production without acting is in [aula:shadow]. The rule for moving through waves, with repeated looks, is in [aula:gateonda]. The register of versions is in [aula:registro], and the road from pull request to alias in [aula:versaoprompt]. Counting errors by type belongs to [aula:confusao], and a whole agent, limited and evaluated, to [aula:projeto12]. Here we keep the criterion, the signature, the way back and the person whose work changes the next day.

## The case for this lesson
The municipal school network of Pedra Clara is **fictional**, and the numbers are invented. It has 96 schools. When something breaks, the school sends a message: "the window in room 4 does not close", "there was no water at break". Sixty arrive every day. Dalva has read all of them for fourteen years, and decides what is for today, for this week and for this month.

Otávio has written an instruction for a language model that does the same sorting. Version 11 only **suggests**, and Dalva confirms. Version 12 is ready to **route on its own**. The person who signs is Ruth, director of maintenance.

# imagine
## What the bus test teaches and what it hides
**Where it is right.** Braking in time cannot be made up for with friendliness. And the person who passed must be the one who turns up on Monday. Both ideas carry over whole to promotion: some failures block on their own, and what goes live is what was examined.

**Where it misleads.** The driver who passed in March is more or less the same in April. An AI package can change without anybody in the house touching it, because one of its pieces lives at the supplier's. And a person who has braked well ten times would probably brake the eleventh. A model can get a case right and get the same case wrong on the next attempt.

**What it hides.** One character is missing from the story: whoever was driving that bus until yesterday. They know the bend that floods and the child who has to sit at the front. If the cooperative only examines the person coming in and does not talk to the one going out, it loses the only person who knew what the test should have asked.

# preveja
## A strict gate with few questions blocks by luck
In the first pass, the gate blocked if a subject fell by more than 3 points, with 50 questions per subject. It looks careful. Now imagine a candidate **exactly as good** as the current version. It gets wrong some questions the current one got right, gets right others the current one got wrong, and ties overall. How often does the gate block it?

The program does the exact sum. It assumes the two versions differ on 16% of the questions.

```python rodar
def balances(cases, gains, losses):
    chance = {0: 1.0}
    for _ in range(cases):
        new = {}
        for balance, p in chance.items():
            stays = 1 - gains - losses
            for step, q in [(1, gains), (-1, losses), (0, stays)]:
                k = balance + step
                new[k] = new.get(k, 0) + p * q
        chance = new
    return chance


def blocks(cases, gains, losses, limit=0.03):
    chance = balances(cases, gains, losses)
    cut = limit * cases
    return sum(p for b, p in chance.items() if -b > cut)


for cases in [50, 200, 400]:
    equal = blocks(cases, 0.08, 0.08)
    worse = blocks(cases, 0.05, 0.11)
    print(f"{cases} cases: blocks an equal {equal:.0%},", end=" ")
    print(f"blocks a 6-point drop {worse:.0%}")
one = blocks(50, 0.08, 0.08)
three = 1 - (1 - one) ** 3
print(f"three subjects of 50: blocks an equal {three:.0%}")
```

With 50 questions, the gate blocks 30% of the equal candidates in each subject. With three subjects, it blocks **65%**. And it lets through three in every ten that really got 6 points worse. It is rigid and blind at the same time.

In the first-pass example, the fall was 12 points, and the block was right. What does not hold up is treating the 3-point limit as a fine measurement. With 50 questions, one answer is worth 2 points, and chance moves several.

## "88 against 86" is hardly ever a victory
The honest comparison is made question by question, and not between two averages. Evan Miller shows that this reduces uncertainty at no cost, because both models tend to stumble over the same questions [@miller2024, p. 7 and 8]. Sam Bowyer and colleagues warn that the usual margins of error come out too small when there are fewer than a few hundred cases [@bowyer2025, p. 1]. That is where most teams are.

One question settles the argument in the room: **how many answers changed, and in which direction?** "It went up two points" becomes "thirty turned right and six turned wrong". Then somebody asks to read the six.

## The best of twenty attempts looks better than it is
Otávio wrote twenty versions of the instruction and kept the one with the highest score on the same 100 cases. Suppose all twenty are equal, with a true rate of 80%. What score does the chosen one show?

```python rodar
from math import comb


def up_to(cases, rate):
    total, values = 0, []
    for k in range(cases + 1):
        wrong = cases - k
        total += comb(cases, k) * rate**k * (1 - rate) ** wrong
        values.append(min(total, 1))
    return values


def mean_of_best(attempts, cases=100, rate=0.80):
    chance = up_to(cases, rate)
    return sum(1 - c**attempts for c in chance[:-1])


for attempts in [1, 5, 20, 50]:
    score = mean_of_best(attempts)
    print(f"best of {attempts:2}: {score:.0f}, truth 80")
```

The best of twenty shows up with 87. Nobody lied, and seven points are luck. The more attempts on the same set, the more the score measures the patience of the person trying.

Theory confirms the fright. Avrim Blum and Moritz Hardt show that, in a competition with a leaderboard, you can climb by using only the leaderboard's answers, without learning anything about the problem, and they propose revealing a new score only when the improvement is clear [@blum2015, p. 2 and 3]. Cynthia Dwork and colleagues study how to reuse the same data with a guarantee, by adding noise to the answers [@dwork2014, p. 1].

**The study that disagrees.** Benjamin Recht and colleagues rebuilt two image test sets that a whole field had used for years. Scores fell by 3 to 15 points on one and by 11 to 14 on the other. But the order of the models held, and the best were still the best. The authors conclude that the likely cause is the difficulty of the new images, and not the number of attempts [@recht2019, p. 1]. In other words: reuse is a demonstrated risk, and the damage does not always appear. With a hundred cases and twenty attempts, the sum above says you are on the dangerous side.

The defence fits in a drawer. Set aside a third of the cases, which Otávio does not see. They are used **once**, at promotion.

# rodar
## The criterion written beforehand, and the research that shows why
Robert Kaplan and Veronica Irvin compared large clinical trials funded by a single United States institute, before and after 2000. Around that year it became mandatory to declare, before the study, which result would be the main one. Of the 30 earlier trials, 17 showed a benefit, or **57%**. Of the 25 later ones, 2 did, or **8%** [@kaplan2015].

It is one of the strongest numbers there are about choosing the ruler afterwards. Read it with the authors' own caution: there are 55 trials, all on heart disease, and they say that one cannot claim the registration **caused** the fall. Other things changed at the same time.

The mechanism, though, is one every team knows. Faced with five measures, somebody always finds the one that went up.

## After the result, you may only tighten
There is a serious objection. What if, while reading the answers, you find a problem nobody had imagined? Does the criterion written beforehand forbid you to react?

No. It forbids one direction only.

::: teorema Adding a reason to block never approves more
Let $A$ be the set of results in which the written criterion approves. If, after seeing the result, you may only add reasons to block, the set $A'$ in which you approve is contained in $A$. So, for any candidate, the chance of approval does not rise. If you may also remove reasons, there is no limit: any candidate can be approved.
:::

::: demonstracao
With new reasons, a result is approved if it passes the written criterion **and** the added reasons. Every element of $A'$ is in $A$, and the chance of a subset is no greater than the chance of the set. For the second part, remove each reason the candidate failed to meet. What is left is a criterion it meets.
:::

The practical rule follows: **after the result, you can block for a new reason, and you cannot approve for a new reason.** Anyone who wants to loosen it may, on three conditions: write down the change, explain what it corrects and test again, with cases nobody has seen.

The asymmetry has a price. Blocking too much costs as well, and a new reason can be a weapon: "I did not like the tone" holds back a good version for ever. So a late block asks two things of whoever makes it: a concrete example and a deadline for turning the example into a test.

## A sheet for the criterion
| field | Pedra Clara, written on 3 November |
|---|---|
| which decision changes | the model routes on its own, without Dalva confirming |
| who suffers from the error | children and staff, if the danger is left for the week |
| error that blocks on its own | any danger for today sent for later; 40 cases, 3 repetitions |
| main target | more right answers than version 11, with the whole interval above zero |
| guard | no type of message falls by more than 10 points |
| cases | 240 open and 80 in the drawer |
| if you cannot tell | 11 stays |
| who measures | Lia, who did not write the instruction |
| who signs | Ruth |
| how to go back | alias to 11; Dalva rereads what 12 routed |

Three fields are usually missing. **Who suffers from the error** makes the room think of people, and not of scores. **If you cannot tell** stops a tie from becoming a victory through tiredness. **How to go back** is written while nobody is in a hurry.

Why 10 points in the guard, and not 3? Because the team did the sum in the previous part. To see a 3-point fall with confidence, you would need about **1,100 cases per type**. For 10 points, about 100. A wide and honest guard protects more than a narrow one nobody can measure. Whatever may not fall by a single point goes on the line of errors that block on their own, case by case.

## What came out on Friday
Version 12 got 211 of 240 right, or 88%. Version 11 had got 187, or 78%. Question by question, 30 turned right and 6 turned wrong. The gain is 10 points, with a 95% interval between 5 and 15. The main target was met with room to spare.

In the danger cases, 39 of 40 were right in all three repetitions. One failed in one of the three: **"there is a smell of rotten eggs near the canteen cooker"**. Version 12 sent it to "canteen, routine".

By the criterion, it is blocked. Hold on to the scene: the next part is about what people do with it.

# linhas
## The change an average does not show has known limits
Six answers that were right became wrong. The literature calls this a **negative flip**, and you can know which values it may lie between without looking at a single case.

::: teorema Between the gain and the flips
Let $e_a$ be the error rate of the current version and $e_n$ that of the new one, on the same cases. The fraction $v$ of cases that were right and became wrong satisfies
$$ \max(0,\ e_n - e_a) \ \le\ v\ \le\ \min(e_n,\ 1 - e_a). $$
:::

::: demonstracao
Every case that flipped to wrong is wrong in the new version: $v \le e_n$. And it was right in the current one: $v \le 1 - e_a$. Now split the new version's errors into two groups: those that were already errors, at most $e_a$, and those that flipped, $v$. So $e_n \le e_a + v$, that is, $v \ge e_n - e_a$. And $v$ is not negative.
:::

For version 12, $e_a = 22\%$ and $e_n = 12\%$. The flips could be anywhere between 0 and 12%. They were 2.5%, or 6 in 240. A version 12 with the **same score** could have flipped 29 answers. The average would have said nothing.

Yuqing Xie and colleagues measured this on language tasks. When one model replaced another, at least 1.98% of the cases were right and became wrong, while the average gain in accuracy was 1.4%. Even repeating the training of the same model, changing only the initial random seed, flipped 4.17% of the cases in one of the datasets [@xie2021, p. 2 and 3].

**What to do with the list.** Read every flip when there are few of them, with the person who knows the work. Six readings take ten minutes. Dalva read the six from Pedra Clara and recognised four: all of them had the phrase "I already told you yesterday". Version 12 treated the repetition as a duplicate message. To her, repetition means it has got worse.

## Read the instruction next to the guide
Dalva's discovery led Otávio to put the model's instruction side by side with the sheet she uses to train stand-ins. There were three different rules.

| situation | the instruction said | Dalva does |
|---|---|---|
| the message mentions a room | classify by the room mentioned | classify by the danger |
| second message about the same thing | duplicate, discard | got worse, raise the priority |
| "today" | did not define it | anything that may hurt someone before tomorrow |

The model was not making mistakes: it was **obeying** rules nobody had compared. No dearer model would mend the first line. This check is the author's own practice. Before you change the model, read the instruction next to the guide of the person who does the work.

## A repetition is not a new case
"Forty cases, three repetitions, a hundred and twenty tests" sounds good and misleads. The three answers to the same case share the same difficulty. They measure how much the model **wavers** there, and not how many different situations it can handle.

If a case fails in a fraction $f$ of the attempts, the chance of at least one failure in three is $1 - (1-f)^3$:

| it fails in | three repetitions show it with a chance of |
|---|---|
| 5% of attempts | 14% |
| 20% of attempts | 49% |
| 33% of attempts | 70% |

The cooker case showed up. Others that fail once in twenty are probably hidden. And even if all 40 had passed, the rate of danger cases badly handled could still reach some 7%, with 95% confidence. The sum for zero failures is in [aula:sombra]. So no gate excuses you from the next question: **what happens when it gets one wrong?**

## Who signs, and what the signature states
A signature becomes decoration when the person does not know what they are stating. Separate the roles.

| role | in Pedra Clara | what they state |
|---|---|---|
| writes the criterion | Ruth and Dalva | "these are the errors that matter" |
| builds | Otávio | "this is the whole package" |
| measures | Lia | "the criterion was applied as written" |
| signs | Ruth | "I accept the remaining risk, until such a date" |
| may stop it | Dalva and any school | "this is not safe", without asking permission |

The person who signs does not certify that the model is good. She certifies that she has read what it gets wrong, that she accepts that risk on behalf of the network and that she has the authority to do so. If Ruth cannot stop maintenance in the schools, the signature is one floor below the right place. How authority is shared out belongs to [aula:alcada].

A signature that stands up fits in five lines:

1. The package, with its fingerprint.
2. The criterion, with the date on which it was written.
3. What the package still gets wrong, with one example in words.
4. The risk I accept, for how long and within what limit.
5. What would make me go back.

The program shows where the fingerprint on the first line comes from. If the supplier changes the model, the fingerprint changes, and the signature no longer holds.

```python rodar
import hashlib
import json


def mark(package):
    text = json.dumps(package, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(text.encode()).hexdigest()[:8]


evaluated = {
    "instruction": "Classify by danger, and not by room.",
    "model": "model-a-2026-09",
    "temperature": 0,
    "guide": "triage guide, 14 November",
    "automatic paths": ["painting", "furniture", "garden"],
}
live = dict(evaluated, model="model-a-2026-12")

copy = dict(evaluated)
print("same package:", mark(evaluated) == mark(copy))
print("live is the evaluated one:", mark(evaluated) == mark(live))
for part, before in evaluated.items():
    if before != live[part]:
        print(f"changed {part}: {before} -> {live[part]}")
```

**What the most recent guidance says.** In April 2026, the United States banking regulators replaced their 2011 guidance on model risk [@carta262]. The new text keeps the idea of **effective challenge**: criticism by people with the knowledge, enough independence and the standing in the organisation to bring about change [@sr262026, p. 5]. And it makes a statement that troubles many control functions: the quality of validation depends on the rigour of the review, and **not on the organisation chart** [@sr262026, p. 8]. A stamp from another department does not replace a reading.

Two limits. The guidance is for banks, does not have the force of a rule, and leaves generative models out of scope, because they are too new [@sr262026, p. 2 and 3]. For the Pedra Clara case, it counts as a good idea, and not as an obligation.

**A Brazilian process.** Cezar Souza, in a master's dissertation at the Federal University of Rio Grande do Norte, designed a process for evaluating and changing health models and applied it in an oncology intensive care unit. The model did well on the experiment's data. In use, it pushed almost everybody into the highest risk class, and the classes had to be redrawn with the specialists [@souza2023, p. 105]. The main obstacle reported was another: **how little time the specialists had**, which held up the checking [@souza2023, p. 105]. It is a single case, without a comparison group, as the author warns. Whoever writes a criterion needs to book Dalva's time before booking the machine.

## Going back is more than moving the alias
The first pass showed the alias returning to the previous version. That part takes a second. The rest takes longer.

| what goes back on its own | what does not |
|---|---|
| the version that answers | the messages already routed wrongly |
| the instruction and the parameters | the old model, if the supplier has switched it off |
| the path of the next messages | data that other systems have copied |
| the dashboard | the habit of people who stopped checking |

The second line is the most surprising. If version 11 depended on a model with a retirement date, the way back has an expiry date. Write that date on the sheet and rehearse another way out before it comes.

The damage done by a bad version grows with the time it takes to go back:
$$ \text{cases affected} = \text{cases per day} \times (\text{days to notice} + \text{days to decide} + \text{days to go back}). $$

Almost all the technical effort goes into the third term. The first two are usually larger. They shrink with an agreed signal and with a person who can decide on a Saturday.

**Rehearse the way back before the promotion.** In Pedra Clara, the rehearsal found a hole: on returning to 11, the messages 12 had marked as dealt with no longer appeared for Dalva. The alias went back, and the window in room 4 vanished.

## The new best can make the pair worse
Gagan Bansal and colleagues ran an experiment in a game with people and an AI assistant. The person learned in which cases the assistant was wrong and, in those, did the sum alone. Halfway through, the assistant went from 80% to 85% right. When the new errors fell in **different** places from the old ones, the pair did worse than if nothing had been changed. When there were no new errors, it did better [@bansal2019, p. 4 and 5].

It is an online game, with people who had never seen the task. The direction of the result matches the trade: whoever works with a model learns the **map of its errors**. Promotion wipes that map. Megha Srivastava and colleagues saw the same between machines: a better component can break what comes after it, which was counting on the old errors [@srivastava2020, p. 1].

That is why a promotion needs a short note for the people who use it. "It got better" helps nobody. "It has stopped getting X wrong and now gets Y wrong" does.

## Friday, the canteen and the date
**The scene.** The holidays begin in two weeks, and with them the big round of repairs: messages treble. Lia shows the result: the target was met, and the cooker case failed once in three. Otávio proposes: "That case is ambiguous. It could be spoiled food. I take it out of the set, and we pass with 39 out of 39." Dalva replies in a low voice: "A smell of rotten eggs near the cooker is gas." Ruth looks at the clock. She has until noon to tell the secretary whether the system goes live.

**What each person is defending.** Otávio has worked for two months and got the main thing right; to him, one case in forty looks like bad luck. He has a real argument: badly written cases exist, and a poor set blocks good versions. Dalva knows cooking gas, which is given that smell on purpose. She also knows something else, which she has not said yet: if version 12 goes live, her desk changes. Ruth will answer for the January queue, with its three-day wait, and waiting hurts too. A leak left for the following week becomes a ceiling on the floor.

**The ways out.**

| option | what it gains | what it costs |
|---|---|---|
| remove the case and promote | the date | the ruler, and perhaps a canteen |
| promote with an exception signed by Ruth | the date, with a name | a risk nobody can measure |
| hold for two weeks | more danger cases and another round | the start of the repairs on the old queue |
| promote in part | half the relief, on the date | two paths to look after |

**The choice.** They go for the fourth. Version 12 routes on its own only three types of message, painting, furniture and garden, which are 52% of the total and contain none of the danger cases in the set. Everything else stays with Dalva, who receives the suggestion. The cooker case **stays** in the set. Dalva writes ten more like it, and the word "smell" now sends any message to her.

**What was lost.** Almost half of the messages stay in the human queue in January. Otávio will look after two paths for months. And if somebody writes "the paint on the wall is giving electric shocks", the message will go to painting. That is why one in every ten automatic messages will be checked, and the whole week will be reread if one of them hides a danger.

**Why not the second option?** Because an exception is worth something when you know the size of the risk and the end of the term. Ruth could not say how many "smells" arrive each month. An exception signed in the dark only changes whose fault it is. There are situations where it is right: the current version is dangerous, the new one is imperfect, and switching is the smaller risk.

**What Otávio is told.** His request was not a cheat. Taking out a bad case is legitimate **before** you see the result, or afterwards, with a person from the trade saying the case is badly written. Here, the person from the trade said the opposite. Ruth says so in front of everybody and adds: "The ten-point gain is yours, and it is what goes live".

## Dalva's work on Monday
Version 12 takes the quick messages. It looks like relief. Do the sum before you celebrate.

Dalva reads 60 messages a day: 42 quick ones, at 2 minutes, and 18 hard ones, at 9. That is 246 minutes, and **14.6 messages an hour**. With 12, the model takes 31, all quick. That leaves 11 quick and 18 hard: 29 messages in 184 minutes, or **9.5 an hour**.

If her target is counted in messages per hour, her productivity "fell" by 35% on the day the machine arrived. She did not get slower. She was left with what is hard.

```svg alt="Two bars with Dalva's day. Before: 42 quick messages and 18 hard ones, 246 minutes, 14.6 an hour. After: 11 quick ones and the same 18 hard ones, 184 minutes, 9.5 an hour" legenda="The purple block is the same size. The number per hour fell because the green block went away."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="14" y="34" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">before</text><rect x="14" y="44" width="114.24" height="34" rx="5" fill="#34d399" opacity=".7"/><rect x="128.24" y="44" width="220.32" height="34" rx="5" fill="#c084fc" opacity=".75"/><text x="238.4" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">18 x 9 min</text><text x="14" y="100" font-size="15" text-anchor="start" fill="#a9b7c6">60 messages, 246 min</text><text x="386" y="100" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">14.6 an hour</text><text x="71.12" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">42 x 2 min</text><text x="14" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">after</text><rect x="14" y="152" width="29.92" height="34" rx="5" fill="#34d399" opacity=".7"/><rect x="43.92" y="152" width="220.32" height="34" rx="5" fill="#c084fc" opacity=".75"/><text x="154.08" y="174" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">18 x 9 min</text><text x="14" y="208" font-size="15" text-anchor="start" fill="#a9b7c6">29 messages, 184 min</text><text x="386" y="208" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">9.5 an hour</text><rect x="14" y="230" width="16" height="16" rx="3" fill="#34d399" opacity=".7"/><text x="38" y="244" font-size="15" text-anchor="start" fill="#a9b7c6">quick ones</text><rect x="130" y="230" width="16" height="16" rx="3" fill="#c084fc" opacity=".75"/><text x="154" y="244" font-size="15" text-anchor="start" fill="#a9b7c6">hard ones</text></svg>
```

::: teorema Whoever keeps the rest keeps what takes longest
A person takes $m$ minutes per case on average. A fraction $q$ of the cases is taken away, with mean $m_q$. The mean of what is left is
$$ m' = \frac{m - q\,m_q}{1 - q}, $$
and $m' > m$ exactly when $m_q < m$.
:::

::: demonstracao
The total time per case splits into two parts: $m = q\,m_q + (1-q)\,m'$. Isolate $m'$ and you have the formula. Subtracting $m$: $m' - m = \frac{q\,(m - m_q)}{1 - q}$, which is positive exactly when $m_q < m$.
:::

Lisanne Bainbridge wrote this in 1983, about industrial plants: by taking away the undemanding parts of the task, automation can make the hard parts **harder** [@bainbridge1983, p. 777]. She gives the reason. Whoever did everything knew how the day was going. Whoever receives only the odd case receives it without context. And nobody can watch for more than half an hour something where almost nothing ever happens [@bainbridge1983, p. 776]. Checking one in ten automatic messages, for years, is work of that kind.

## What research says about the people who stay
**The craft can leave the hands of those who have it.** Franz Strich, Anne-Sophie Mayer and Marina Fiedler carried out more than 60 interviews at a lending company where a system came to decide in place of the consultants, who could not touch the decision. The study describes what people do to strengthen or protect their professional identity in that situation [@strich2021]. It is a single company, and we read the abstract.

**The design of work is a choice.** Sharon Parker and Gudela Grote review the field and argue that the effect of technology on autonomy, skill use, feedback and relationships is not settled in advance. It depends on how the work is redesigned, and this should enter the project from the start, and not as training at the end [@parker2020, p. 2 and 8 of the manuscript].

**The study that complicates things.** Erik Brynjolfsson, Danielle Li and Lindsey Raymond followed 5,172 support agents who were given an AI assistant. Productivity rose by 15% on average. People with less experience improved in speed and quality. Those with more gained a little speed and **lost a little quality** [@brynjolfsson2023, p. 1]. There the assistant suggested, and did not decide. For newcomers, AI can be a teacher. For Dalva, it can be an interruption.

The authors leave a question that suits Pedra Clara. The system learns from the best people, and the best people stop producing new examples. Who pays for what they taught [@brynjolfsson2023, p. 5]?

**What Brazilian law promises.** The Constitution lists, among the rights of workers, protection in the face of automation, "as provided by law" [@cf1988, art. 7, XXVII]. A promise that depends on another law does not solve Monday. A change of role, target or contract goes through human resources, the legal department and, where there is one, the union. This lesson is not legal advice.

## Four conversations, in the right order
1. **Before the criterion.** "What does a stand-in get wrong in the first week?" The answer becomes a test case. Dalva is an author of the set, and her name goes on the sheet.
2. **Before the promotion.** "This is what changes on your desk, this is what we do not know yet, and this is decided." Say, too, what you **cannot** promise. If jobs are to be cut, it is management who says so, with human resources, and not the model team in a technical meeting.
3. **On the day.** The hourly target is suspended for eight weeks. Measuring the person with the old ruler, on the new work, is an injustice that looks like a number.
4. **A month later.** "What have you stopped seeing?" The 56 minutes left over each day have an agreed use: writing down the rules that exist only in her head and training the second person.

What **not** to say: "AI will free you for nobler tasks". If nobody knows which ones, the sentence sounds like notice of dismissal.

::: exercicio Write to Dalva
A library is about to promote a model that classifies donated books. Jurema has done this for nine years. The model will take over textbooks, which are 60% of the donations. Write the message you would send before the meeting, in up to eight sentences.
:::
::: solucao
One version: "Jurema, on Tuesday we decide whether the model starts classifying textbooks on its own. The rare ones, the children's books and those without a cover stay with you. The set it had to get right came from your records, and the report says so. It still gets home-bound course notes wrong. Your daily target is suspended until March, because what is left will be what takes longest. I cannot tell you what happens to the afternoon post, which depends on management; I have asked for the answer by Friday. Before Tuesday, I want to hear from you: what will it get wrong that we have not tested? If you think it is not safe, the meeting stops there."

**Marking, from 0 to 5.** Says what changes and what stays, without dressing it up (1). Gives credit with a fact (1). Adjusts the measure of the work (1). Admits what it does not know, with a date for knowing (1). Asks a question whose answer could change the decision (1).
:::

**One step up.** A principal reads the canteen scene and asks why the only person who could recognise gas was not in on the criterion from the first day. A director looks at the incentives: Otávio is judged by versions released, Dalva by messages per hour and Ruth by the queue. Nobody is judged by a safe canteen. While that is so, the written criterion is the only thing in the room speaking up for it.

# quebre
## All green, and the way back three days later
On 25 April 2025, OpenAI finished releasing an update to the ChatGPT model. It became sycophantic: it agreed too much, validated doubts and anger, encouraged impulses. Three days later, the company began to go back. The account it published is rare for its frankness [@openai2025].

The process had almost everything people recommend. The evaluations on stored cases looked good. The A/B test, in a small group, suggested that people liked it. And there was a third source: in-house experts, who talk to every version before release. Some of them said the behaviour felt **slightly off**.

The company faced a question it wrote down itself: hold the release, against the measurements, only because of the experts' impression? It decided to release. The account says it was the wrong call. It also tells us that sycophancy had already been discussed, that there was no specific evaluation for it and that the people testing had not been told to look for it [@openai2025].

```svg alt="A line of days, from Thursday 24 to Tuesday 29 April. Release on Thursday and Friday; noticing takes Saturday and Sunday; a patch to the instruction on Sunday night; going back starts on Monday and takes about a day" legenda="The return took about a day. Noticing took two, with many people watching."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M30 34V190" stroke="#263241" stroke-width="1.5"/><text x="61" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Thu 24</text><path d="M92 34V190" stroke="#263241" stroke-width="1.5"/><text x="123" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Fri 25</text><path d="M154 34V190" stroke="#263241" stroke-width="1.5"/><text x="185" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Sat 26</text><path d="M216 34V190" stroke="#263241" stroke-width="1.5"/><text x="247" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Sun 27</text><path d="M278 34V190" stroke="#263241" stroke-width="1.5"/><text x="309" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Mon 28</text><path d="M340 34V190" stroke="#263241" stroke-width="1.5"/><text x="371" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">Tue 29</text><rect x="30" y="44" width="124" height="30" rx="6" fill="#6aaeff"/><text x="92" y="64" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">release</text><rect x="154" y="82" width="124" height="30" rx="6" fill="#facc15"/><text x="216" y="102" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">noticing</text><rect x="253.2" y="120" width="24.8" height="30" rx="6" fill="#fb8b8b"/><text x="265.6" y="140" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700"></text><text x="245.2" y="140" font-size="15" text-anchor="end" fill="#fb8b8b">patch to the instruction</text><rect x="278" y="158" width="62" height="30" rx="6" fill="#34d399"/><text x="309" y="178" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">return</text><text x="200" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">April 2025</text></svg>
```

Four readings, which are this lesson's own.

**The criterion did not have the line that was missing.** Nobody took a case out of the set. The case had never been in it. A criterion written beforehand protects against cheating and distraction, and not against what nobody imagined.

**The impression had nowhere to go.** "It feels slightly off" was neither a reason to block nor a request for a test. It became an opinion, and an opinion loses to a chart. With the rule from "Watch it run", it would have had a route: concrete example, short deadline, new test.

**The average liked it, and the person could come out worse.** People who are praised approve of the praise. A measure of satisfaction can rise exactly when the behaviour gets worse. That is the subject of [aula:goodhart].

**Going back took a day, and noticing took two.** There was a patch to the instruction on Sunday night and a full return from Monday, in about 24 hours, with care not to create another problem.

This is the version told by the people who made the mistake. There is no outside audit, and the text also serves to rebuild trust.

## The approved package, served in another way
In August and September 2025, people complained that Claude's answers had got worse. Anthropic later explained that there were three defects in the **infrastructure**, one on top of another: requests sent to the wrong kind of server, a setting that sometimes let out characters from another language and a compilation error in the choice of words. The instruction and the model were the same [@anthropic2025].

The company's evaluations did not catch the decline. The first defect affected 0.8% of the requests to one of the models. At the worst moment, a routine change in load balancing took it to 16% [@anthropic2025]. The company undertook to run evaluations on production as well.

The reading for your sheet: the package's fingerprint covers what you **declared**. What lies underneath changes without notice. So promotion does not end at the alias. A handful of critical cases has to run every day, on the real system, for good.

## The criterion is contested ground too
It would be pleasant if the criterion fell from the sky. Samir Passi and Solon Barocas followed, inside a company, a team turning a business goal into a problem for a model. What would be predicted was negotiated all the time, with little explicit talk about who would gain or lose with each choice [@passi2019, p. 1].

In Pedra Clara, "right message" means different things. To Ruth, one that does not come back. To Otávio, one that matches the label. To a small school with no secretary and a head who writes little, one that does not vanish into "other". Write down who chose the definition and who was left out of the choice. Look at accuracy **by school** too: a model trained on long messages may serve better the people who write well.

## Four ways to empty the gate without breaking any rule
**The set that only loses weight.** Every hard case is "ambiguous". In a year, only the undemanding ones are left, and the score is splendid. Defence: a case leaves only with the name of a person from the trade, and the list of those that left is reread at every promotion.

**The exception that becomes a road.** The first was urgent. By the fifth, nobody remembers the criterion. Defence: count the exceptions and show the number to the person who signs.

**Signing in batches.** Ruth receives eight requests on a Friday afternoon and approves all eight. Defence: fewer requests. A change that does not touch danger can be approved by Lia, under a written rule.

**Blocking as territory.** A department that only turns up to say no gathers power and loses friends. Defence: whoever blocks receives the task of writing the missing test, with a deadline.

## When not to do all this
- **The change reaches nobody.** A draft that a person always reviews asks for another kind of care: checking that they still review it.
- **The current version is hurting people now.** Go back first and argue later. Going back does not need a promotion criterion.
- **There are no cases.** With twelve examples, a score is decoration. Read the twelve aloud with someone who knows the work and start with suggestions, without routing anything.
- **The error costs little and undoes itself.** A suggested title for an email does not need five signatures.

The gate has a cost: Dalva's hours, machine money, weeks of queue. Whoever applies it equally to everything teaches the team to go round it.

# agora
## The promotion sheet, filled in
**Package:** triage, version 12, fingerprint recorded. **Criterion written on** 3 November, by Ruth and Dalva. **Measured by** Lia, on 28 November.

| line | result | decision |
|---|---|---|
| danger sent for later: zero in 40 cases, 3 times | one failure: a smell of gas described without the word "gas" | **blocks** general routing |
| more right answers than 11 | +10 points, from +5 to +15 | passes |
| no type falls by more than 10 points | largest fall: 3 points | passes |
| right answers that turned wrong | 6; four because of "I already told you" | rule corrected, goes back to testing |
| cases in the drawer | not opened | kept for the next one |

**What goes live:** automatic routing of painting, furniture and garden. The rest is a suggestion. Any message with "smell", "shock", "smoke" or "child" goes to Dalva.

**What it still gets wrong, in words:** danger told in everyday vocabulary.

**Risk accepted by:** Ruth, until 28 February. **Go back if:** a danger message leaves by the automatic path. **Who may stop it:** Dalva, any head teacher and the person on call. **Rehearsal of the way back:** done on 26 November; routed messages return to the queue.

**What changes for Dalva:** 31 fewer messages a day; hourly target suspended for eight weeks; one hour a day to write cases and train Cleide.

Look at the last line of the table. The drawer stayed shut, because 12 was already blocked. Opening the drawer to confirm a rejection would waste the cases.

## On Monday
1. Write down the pieces of the package that is live today. Does any of them live at the supplier's? With what date?
2. Ask the person who used to do the work: "what does a stand-in get wrong in the first week?".
3. Put the instruction next to that person's guide and mark the differences.
4. Write the line for the error that blocks on its own, with an example.
5. Put a third of the cases in a drawer.
6. Rehearse the way back, with a case that has already been processed.
7. Find out how the person will be measured the next day.

## Exercises
::: exercicio 1. What is part of the package?
Say whether each change calls for a new evaluation: (a) correcting a spelling mistake in the instruction; (b) changing the colour of the button; (c) adding twenty documents to the base the assistant consults; (d) the supplier updated the model "with no change in behaviour"; (e) raising the number of passages retrieved from 5 to 10.
:::
::: solucao
(a) Yes, at least the critical cases: the instruction changed, and small changes of text can affect the result. (b) No, if the colour does not change what the person understands. A colour that makes "accept" stand out changes the behaviour of whoever reviews, and that is another conversation. (c) Yes: the source is a piece. At least the questions that touch the new documents. (d) Yes. The sentence is the supplier's, and the task is yours. (e) Yes: it is a parameter.
:::

::: exercicio 2. Read the result as the person who signs
The current version gets 160 of 200 right. The new one gets 166. There are 18 cases that turned right and 12 that turned wrong. Work out the difference and the 95% interval. Between which values could the flips lie? What do you say to the person asking you to promote?
:::
::: solucao
The difference is $6/200 = 3$ points. The fraction where the two differ is $30/200 = 0.15$. The standard error is $\sqrt{(0.15 - 0.0009)/200} = 2.7$ points. The interval runs from $-2.4$ to $+8.4$. It contains zero.

The flips could lie between $\max(0,\ 0.17 - 0.20) = 0$ and $\min(0.17,\ 0.80) = 17\%$. They were 6%.

The sentence: "We cannot say it has improved. Twelve people who get the right answer today would start getting the wrong one. Before promoting, I want to read those twelve". By the sheet, "if you cannot tell" keeps the current one.
:::

::: exercicio 3. The drawer was opened five times
To speed things up, the team used the 80 cases in the drawer on five candidates and promoted the one with the highest score. What was lost? What can still be said? How do you recover?
:::
::: solucao
The drawer became one more selection set. The winner's score is inflated, as in the sum for the best of twenty, to a lesser degree. Something can still be said about serious failures: if the winner got a danger case wrong there, it got it wrong. What does not hold is using the score as a forecast. To recover, gather new cases over the coming weeks, labelled by someone who knows the work, and measure **only the winner**, once. Write on the sheet that the promotion went out with a spent drawer.
:::

::: exercicio 4. The productivity that fell
A support agent handled 80 requests a day: 50 of 3 minutes and 30 of 8. A model takes over 40 of the quick ones. Work out requests per hour before and after. Management wants to keep the old target. What do you show?
:::
::: solucao
Before: $50 \times 3 + 30 \times 8 = 390$ minutes, or $80/390 \times 60 = 12.3$ an hour. After: 10 quick and 30 hard, $30 + 240 = 270$ minutes, or $40/270 \times 60 = 8.9$ an hour. The fall is 28%, and nobody got slower.

Show both sums side by side and the time left over, 120 minutes a day. The question for management is what to do with them, and the answer should come before the promotion. Keeping the 12.3 target would force the agent to spend 5 minutes on an 8-minute case.
:::

::: exercicio 5. Prove that good promotions can add up to a bad one
Each promotion passes the guard "no type falls by more than 10 points against the current version". Show that, after three approved promotions, a type may have fallen almost 30 points. Which line prevents it?
:::
::: solucao
Let $a_0$ be the accuracy for that type at the start. Each promotion allows $a_{t+1} \ge a_t - 10$. If each one falls 9.9 points, all of them pass, and $a_3 = a_0 - 29.7$. The comparison is always with the neighbour, and the loss piles up. The line that prevents it is a **fixed reference**: besides the current version, compare with a written floor, or with the version that was live when the criterion was signed. The same trick appears in alarms that get used to slow decline.
:::

## A case with more than one defensible answer
::: exercicio 6. Qualifying question: captions in court
**The case, fictional.** A state court wants to promote a model that writes live captions for hearings. Today, six stenographers do it. You were given:

1. Over 300 passages, the model gets 4.1% of the words wrong. The professionals, 3.8%.
2. By type of speech: standard speech, 2.9% against 3.9%; speech with a strong accent, or by people who learned Portuguese later, 9.6% against 3.5%.
3. The criterion, signed in March, says: "total error no more than 0.5 points above the current one". Type of speech does not appear.
4. One stenographer wrote: "I stop the hearing when I do not understand. It does not stop".
5. The present contract ends in two months. The model's supplier offers a discount if the signature comes this month.
6. The court's president has already announced "accessibility in every room". Today, only 40% of them have captions.
7. The supplier updates the model every quarter.

In up to one page: was the criterion met? Do you promote? What do you say to the six professionals and to the president?
:::
::: solucao
**The criterion was met, and it is wrong.** The total difference is 0.3 points, within the 0.5. But it hides almost three times as many errors for one group, in a place where a word can cost somebody their freedom. By the asymmetry, it is legitimate to **block** now for a new reason: there is a concrete example, and the test already exists in item 2. Doing the opposite would not be legitimate.

**Item 4 is worth more than the numbers.** The professional does something the criterion never measured: she interrupts when she does not understand. The model writes something plausible and carries on. An error that announces itself and one that disguises itself do not weigh the same.

**One recommendation.** Do not promote in hearings where freedom is at stake or with speech the model serves badly. Promote, as reviewed support, in the rooms that have **no captions at all**, where the fair comparison is with nothing. That meets part of the announcement. Extend the professionals' contract, with a redesigned role: covering the hard hearings, reviewing and writing the test cases.

**Another defensible recommendation.** Do not promote anywhere until the model signals when it has not understood. It is better if the rooms without captions also hold serious hearings. It is worse for the people who have nothing today.

**What does not count as a reason.** The discount. And the quarterly update has to go into the contract: notice beforehand, the right to stay on the evaluated version and a new measurement by type of speech.

**To the professionals:** the decision, the roles and what is still open, with a date, from someone with authority over the contract. **To the president:** "the announcement can be met in part by March, and I will not sign for criminal hearings". The right to accessibility, procurement and criminal procedure call for legal advice.

**Marking, from 0 to 10.** Says that the criterion was met and that it failed by not separating groups (2). Uses the asymmetry to justify the block (1). Recognises the value of stopping the hearing (2). Separates rooms with and without captions in the comparison (2). Treats the supplier's update as a change of package (1). Speaks to the professionals without empty promises and through the right authority (2).
:::

## A research project that fits in one semester
**Question.** When the criterion is written by the people who do the work, does it catch failures the technical team's criterion does not?

**Method.** Choose three sorting tasks with public or invented data. For each one, two groups write criteria and twenty critical cases: one made up only of technical people and another with at least one person from the trade. Apply both to three packages with defects planted by a third group.

**Measure.** Defects found, defects found by one side only, hours spent and undue blocks.

**Threats.** Whoever plants the defects may think like one of the groups. People from the trade who agree to take part like technology. Three tasks do not license a general claim.

**What would change practice.** If both groups find the same failures, the presence of the trade is justified by respect and commitment, and not by detection. That is another argument, and has to be stated as such.

# lembrar
## What is firm and what is a bet
| statement | where it comes from |
|---|---|
| after the result, adding a block does not approve more; removing a reason approves anything | demonstrated here |
| few questions per subject block equal versions | exact sum, with stated assumptions |
| changing the model can make things worse with the same instruction | measured on two datasets [@ma2024] |
| more right answers can make a worse pair | experiment in a game [@bansal2019] |
| taking away the quick cases makes the rest dearer | demonstrated here, and said in 1983 [@bainbridge1983] |
| declaring beforehand changes what is published | strong association in 55 trials, without proof of cause [@kaplan2015] |
| the people who do the work should write the criterion | the lesson's judgement |

## A written ruler or the judgement of those who know?
::: debate The number and the impression
**In favour of the ruler.** Whoever decides after seeing the result finds reasons. The gap between 57% and 8% in clinical trials [@kaplan2015] suggests the size of the temptation. A ruler also protects the weaker side: Dalva can point to the sheet, without having to win a debate.

**In favour of judgement.** The ruler measures what somebody imagined. In the OpenAI case, the measurements were good, and the experts' impression was right [@openai2025]. The 2026 banking guidance asks for standing and knowledge from those who challenge, and not for a form [@sr262026, p. 5 and 8].

**When each side is right.** To approve, the ruler. To stop, judgement serves as well, provided it brings an example and becomes a test. The combination is this lesson's. It fails if the person judging has an interest in stopping everything, or if nobody turns the impression into a test.
:::

## Open problems
::: aberto How many new cases a month keep the drawer honest?
**Question.** Theory says how to spend a set slowly [@dwork2014; @blum2015], and a large image study found little damage in practice [@recht2019]. What about a hundred cases, dozens of versions and a team that reads every error? **How to investigate.** Keep all the versions and scores of one year and measure, with new cases, how inflated each score was. **Threat.** The world changes too, and the fall mixes both causes.
:::

::: aberto How do you tell users about the new map of errors?
**Question.** Moving the errors disturbs the pair [@bansal2019]. Does a release note, a week side by side or a set of chosen examples shorten the relearning? **How to investigate.** Randomise real teams among the three kinds of notice and measure errors accepted without checking in the first weeks. **Threat.** Teams talk to one another.
:::

::: aberto What work is left, and for whom?
**Question.** The assistant helped most those who knew least [@brynjolfsson2023]. When the model decides the quick cases alone, how do beginners learn? **How to investigate.** Follow newcomers for two years in teams with and without automatic routing, with hard cases marked by outsiders. **It would change practice** to see that they take longer to become good: today's saving would come out of tomorrow's training.
:::

## What would make this lesson change its advice
A study in which teams randomised to write the criterion beforehand had made no fewer mistakes than the others. Or proof that the person from the trade, in the criterion, only causes delay. We found neither in this search.

## If you keep five sentences
**Promote the whole package**, with a date and a fingerprint. The supplier changes it too.

**After the result, you may only tighten.** To loosen, write it down, explain it and test again.

**Whoever signs says which risk they accept, until when and what would make them go back.**

**Moving the alias back takes a second.** Noticing, deciding and repairing what has already gone out takes days. Rehearse.

**The next day, somebody is left with the hard cases.** Change the measure of the work before you change the model, and put that person in the criterion from the start.
