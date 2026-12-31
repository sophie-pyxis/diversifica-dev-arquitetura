# ideia
## A CV sums up, a case lets people open it
A CV says where you have been. A case lets someone look at what you did. At the start of a career, that difference helps: Nilza has one line of experience in the field and three pieces of work that anyone can open.

::: definicao Checkable evidence
Something another person can verify without having to believe you. They open a file, redo a sum, run a program or ask someone who saw it. If accepting the sentence requires trust in whoever wrote it, the sentence is an opinion. Opinions may go in, under that name.
:::

The lesson [aula:evidencia] separates fact, opinion and hypothesis for people going to an interview. Here the subject is narrower: what a person finishing an internship has to show, and how to show it without puffing it up and without shrinking.

## Three signs, and none of them is speed
Nobody assessing someone for a junior post expects a great work. This course proposes three signs for this rung:

1. You explain in your own words what the program does.
2. You ask in the first hour, not on the third day.
3. You separate what the artificial intelligence wrote from what you checked.

All three are about trust. A junior will work with less company. Whoever takes them on needs to know that they notice when they have not understood, that they say so early, and that they do not hand over as theirs something they have never read. The signs belong to this course. Each company has its own, written down or not, and it is worth asking what they are before putting the folder together.

# imagine
## You test a chair by sitting; a program, only in part
The picture of the joiner is right on two points. The object speaks better than the poster. And saying that one leg came ready-made protects the maker, because the question would have come anyway.

It fails on one. Whoever sits on a chair finds out at once whether it holds. A program may accept twenty slips correctly and go wrong on the twenty-first, months later, in silence. That is why, in a programmer's case, the proof is not only "it works". It is "it works in these cases, I checked like this, and here I have not tested".

# preveja
## Making it work and being able to explain it are two skills
Many people would bet that whoever wrote a correct program can explain it. Teemu Lehtinen, Aleksi Lukkarinen and Lassi Haaranen tested that on an introductory course in Finland, made for people who were already in work and wanted to learn something new. After handing in an exercise, each person answered questions about their **own** program [@lehtinen2021, p. 2 and 3].

In the first exercise, 72 programs passed every automatic test. In 27 of them, the person got at least one question wrong about what they had only then written [@lehtinen2021, p. 4 and 5]. That is more than a third.

Did it announce anything? In the same exercise, those who got the program **and** the questions right did much better in the four chapters that followed: a median of 98% of the points, against 50% for those who got only the program right. In the second exercise the difference was smaller and could have been chance [@lehtinen2021, p. 5].

::: limite The size of this conclusion
It was one course, with 125 people who agreed to take part, in English, which was not the first language of many of them. Some of the wrong answers may come from difficulty in writing English, and the authors warn of that. Getting the explanation wrong did not cause the poor result later: the two went together. Notice too a finding that is kind to people starting again: age and level of education had no relation to getting the questions right [@lehtinen2021, p. 5].
:::

For your case, the consequence is practical. A program that works shows half. The other half is you, without the file open, saying what line 9 does.

## The machine's help can raise certainty without raising knowledge
James Prather and colleagues observed 21 beginner students solving a problem with artificial intelligence assistants at hand, recording their eye movements and interviewing them at the end. Twenty finished. The interesting part is the road [@prather2024, p. 1].

Half did well: they used the suggestions to write faster what they were already going to write, and ignored the bad ones. The other half, ten people, struggled. Nine of those ten reached the end with the machine's help, and most seemed to believe they had understood more than they had [@prather2024, p. 21].

One of them sums up the risk. They copied the whole answer, passed the tests and, in the interview, praised the assistant for working like a teacher. The researchers had watched something else happen [@prather2024, p. 17 and 18].

The study is small and took place at a university. The tools change fast. What it offers you is an honest question, to ask alone before writing "I did it": **if the assistant were taken away now, could I do this again? And could I explain it?** If the answer is no, it may still go into the case. With another sentence.

# rodar
## Nilza's program, and the line the assistant did not ask about
You can already read lists of dictionaries and walk through them with `for`. This is the core of the first version, the one the assistant suggested. The slips are invented.

```python rodar
slips = [
    {"material": "cardboard", "weight": 148, "reject": False},
    {"material": "cardboard", "weight": 90, "reject": True},
    {"material": "metal", "weight": 60, "reject": False},
]
total = {}
for slip in slips:
    material = slip["material"]
    total[material] = total.get(material, 0) + slip["weight"]
print(total)
```

The program runs, with no error at all, and shows 238 kilos of cardboard. Nilza added it up by hand and got 148. The extra 90 are **reject**, material that is not sold and goes into nobody's account.

The assistant did not get the programming wrong. It did not know what reject is, because she had not told it. The repair has two lines:

```python rodar
slips = [
    {"material": "cardboard", "weight": 148, "reject": False},
    {"material": "cardboard", "weight": 90, "reject": True},
    {"material": "metal", "weight": 60, "reject": False},
]
total = {}
for slip in slips:
    if slip["reject"]:
        continue
    material = slip["material"]
    total[material] = total.get(material, 0) + slip["weight"]
print(total)
```

Those two lines are worth more in the case than the other twenty-two. They show something no request to the assistant would have brought by itself: Nilza knows the shed, distrusted a number and went to check.

## The card filled in, with the three columns
Each piece of work in the case fits on a card like this one.

| Field | What Nilza wrote |
|---|---|
| What it does | Adds up the weight on the slips by material, without the reject |
| I did | Writing of 9 lines, 3 invented examples, the reject fix |
| The assistant wrote | 15 lines; 4 were changed |
| Another person did | Caio: the idea of the total by material and a test with an empty slip |
| I checked like this | I added up 20 slips by hand; one difference, which was the reject |
| Who reviewed | Tainá, in two rounds. The second asked for clearer names |
| Does not work yet | A weight written with a comma. The program stops |
| Who can confirm | Tainá and Caio |

```svg alt="Three bands: I did, the machine wrote, I checked. The last one includes what was not checked, the commas" legenda="The third band is the one people read most closely. It includes what was left unchecked."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="12" width="376" height="70" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="26" y="38" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">I did</text><text x="26" y="65" font-size="14" text-anchor="start" fill="#e6edf3">9 lines</text><text x="146" y="65" font-size="14" text-anchor="start" fill="#e6edf3">the reject rule</text><text x="280" y="65" font-size="14" text-anchor="start" fill="#e6edf3">3 examples</text><rect x="12" y="94" width="376" height="70" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="26" y="120" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">The machine wrote</text><text x="26" y="147" font-size="14" text-anchor="start" fill="#e6edf3">15 lines</text><text x="146" y="147" font-size="14" text-anchor="start" fill="#e6edf3">names of variables</text><text x="280" y="147" font-size="14" text-anchor="start" fill="#e6edf3">the comments</text><rect x="12" y="176" width="376" height="70" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="26" y="202" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">I checked</text><text x="26" y="229" font-size="14" text-anchor="start" fill="#e6edf3">20 slips by hand</text><text x="146" y="229" font-size="14" text-anchor="start" fill="#e6edf3">every line read</text><text x="280" y="229" font-size="14" text-anchor="start" fill="#facc15">not: commas</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M390 40V210"/></circle></svg>
```

Fill it in during the week the work happens. Three months later nobody remembers how many lines they changed, and memory tends to be generous.

## How to show the sign that leaves no file
The first sign, explaining, is shown in conversation. The third is on the card. And the second, asking early? It happens on some afternoon and vanishes.

Nilza found three old requests for help in her messages and copied the times, without clients' names:

- **March.** Got stuck at 2 pm and called at 3.40. A hundred minutes.
- **June.** Got stuck at 10.15 am and wrote at 10.50, with what she had tried. Thirty-five minutes.
- **September.** Got stuck at 4 pm, wrote at 4.20 and added a hypothesis. It was the right hypothesis.

Three cases do not prove a trend, and she chose which ones to show. She wrote that underneath. Even so, the short list says something that "I am proactive" would not: there is a bad beginning, a change, and each day's message to check. Including March's bad case is what lent credit to September's.

## Three readers, three speeds
The same folder will pass through people with different amounts of time. Think of each one when you arrange the order.

**The president of the co-operative** has one minute. She reads the first three lines and wants to know which problem this solves. The first page opens with a sentence in the words of someone who does not program: "this program checks the cardboard total before the pay run".

**The reviewer from inside**, such as Tainá, has ten minutes and goes straight to the file. For her, what matters is opening it and running it without asking for help. Nilza asked Caio to follow the instructions on another computer. He got stuck on the second step: it did not say where to put the example slips. One line solved it.

**The reader from outside**, in another company, does not know what reject is or who Osvaldo is. For that person, each house term needs five words of explanation.

If the folder can please only one of them, choose the reviewer. It is the only reading in which someone really checks, and it is the one the other two usually borrow: "Tainá, have you seen it? Is it really any good?".

## The blank page
Copy this structure. Two pages are enough.

1. **Who I am, in two lines.** What I do today and what I am looking for.
2. **Work 1**, with the full card. The one you would explain most confidently.
3. **Work 2**, with the card. Preferably something another person uses.
4. **A mistake of mine.** What happened, who was affected, what I changed.
5. **Three requests for help**, with times.
6. **What I do not do without company yet.**
7. **Who can confirm**, with each person's permission.

Item 6 is the most frightening and the one that most guides a good appointment. If the post demands exactly that, it is better for both sides to know now.

# linhas
## The 0 to 5 rubric for the three signs
A **rubric** is a table that describes what each mark looks like. Use it to assess yourself and then ask someone to use it with you. Comparing the two marks teaches more than either of them.

| Mark | Explains in your own words | Asks early | Separates the machine from what you checked |
|---|---|---|---|
| 0 | does not try | hides being stuck | hides having used it |
| 1 | reads the code aloud | tells days later | says "I used it a bit" |
| 2 | explains with the screen open | tells at the end of the day, without detail | says which parts, without having read them all |
| 3 | explains the usual case without the screen | asks in the first hour, with what was tried | read everything and tested the usual cases |
| 4 | predicts what happens if the input changes | gathers questions and respects the other person's time | found and fixed a mistake of the machine's |
| 5 | explains it to someone who does not program and says where the explanation fails | writes the answer down for the next person | says what was not checked and the risk of that |

For most places, a steady 3 on all three signs already makes a good conversation about a junior post. That yardstick is this lesson's, not a study's.

Printing a rubric does not teach by itself. Anders Jonsson, Ernesto Panadero and colleagues compared 15 studies judged to be of good quality on using rubrics to learn. In the ones that worked best, two things recurred: someone explained what the rubric said and how to use it, and there was a sequence of producing, getting feedback and **redoing** [@jonsson2025]. So leave time for the second version.

## What does not count, even when it is true
- **Hours.** "I worked a lot" describes the cost, not the result.
- **A list of tools.** Ten names of programs with no work beside them say that you have read ten names.
- **A certificate without practice.** It works as the start of a conversation. This course, by the way, gives no certificate.
- **A number without a sum.** "40% faster" calls for the measurement before, the one after and who took them.
- **Praise from memory.** "Everyone liked it." Swap it for one person who agrees to confirm.
- **What the machine said about you.** An assistant hands out praise freely.

## Two papers the law requires
Interns in Brazil have a piece of evidence that many people forget to ask for. On leaving, the organisation must hand over the **statement of the internship**, with a summary of the activities, the periods and the performance assessment [@lei11788, art. 9]. And at least every six months the organisation sends the college a report of activities, which the intern must be shown [@lei11788, art. 9].

Ask for both. If the summary comes back vague ("computing activities"), offer a draft with the three pieces of work, and let the person who guides you correct it. Keep the signed copy.

Saying that the law requires the paper does not mean that the internship counts as experience in every selection. The bill that said so was vetoed in May 2026, and Congress had not yet considered the veto on 30 December [@veto2026]. Each public notice and each company decides what it accepts.

## What stays out of the folder
A case leaves the building. Before you send it, look for: people's names, addresses or earnings; passwords; screens of the live system; documents that are not yours. Swap them for invented data and say so. Ask for permission to show what was made inside the organisation, in writing, from someone who can give it. If the answer is no, describe the work without the file and offer to remake an example from scratch.

# quebre
## Assessors are people too, and likeness pleases them
Lauren Rivera studied how elite professional service firms choose whom to hire. She carried out 120 interviews with employers and followed a hiring committee from the inside. Besides competence, evaluators looked for people like themselves in leisure, experiences and manner of presenting themselves. Often this weighed more than concerns about productivity [@rivera2012].

These firms are a long way from a recycling co-operative. The mechanism, however, may exist anywhere: one person looks at another and thinks "they are one of us". Nilza, at 46, coming from the buses, does not look like the people who are usually hired in computing. The lesson [aula:viesavaliar] deals with the problem from the assessor's side.

What does the case do for her? It offers a subject that is not herself. In front of an open program, the conversation moves from "do they fit the team?" to "what happens if the weight comes in empty?". It does not solve the injustice. It shifts the ground a little.

Access to the internship itself is not equal either. At three universities in the United States, 40% of 536 computing students had done at least one. In academic performance there was no significant difference between those who had and those who had not. In economic status, there was [@kapoor2020]. If you are putting a case together without having managed to get an internship, the door that did not open says little about your ability.

## Without an internship, the folder still fills up
Open software projects show the work and the review in public. In an international entry programme, 85.7% of the contributions from 2,456 participants were accepted after review. The kinds of task included documentation and fixing errors, not only new code [@popoola2024, p. 5 to 7]. Each one carries with it the conversation that improved the work, visible to anyone who wants to check.

A program that helps the neighbourhood association counts too, with the person who uses it as a witness. And the exercises in this course count, if they come with the card and with what you changed.

## A sentence said by you and another said about you
When the post opens, there will be a conversation without Nilza in the room. Tainá, Fábio and the president of the co-operative will talk about her for a few minutes. What is said depends on who saw what.

To **sponsor** someone is to use your own reputation to open a door: "I put my name to this". It is different from giving advice. Nobody can oblige another person to sponsor them, and asking for it out of the blue is awkward. What Nilza can do is supply material. She sends Tainá three lines that fit into speech, with the facts and the limits. And she shows Fábio the program **before** the decision, with a real question: "what would it take for you to trust this total?".

This is politics, in the plain sense of the word: people with different interests deciding something in common. Fábio wants someone to clear his backlog. Tainá wants someone who does not need five of her hours a week. The president wants to know what it costs. Knowing the interests is not manipulation. Manipulation would be telling each of them something different. Nilza tells all three the same truth and answers each one's doubt.

And Caio? He wants the post too, is 19 and knows more programming. The two of them agreed a rule over coffee: each may show the shared work, with the sentence about authorship that both have read. It did not settle the contest. It kept the contest from spoiling what they had built.

## Caio's folder has the opposite problem
Caio has been programming since he was 14 and has thirty-one projects on a public page. Seven work. The first version of his folder held all thirty-one, with one line for each.

Tainá opened three at random. Two would not run without a file that existed only on his computer. "I know that you know," she said. "The folder does not." Caio cut it to two projects, wrote how to open each one and asked Nilza to test them on the computer by the scales.

His weak sign was another: asking early. In the first months he had lost two days adding up the reject without saying that he did not know the word. He was tempted to leave that out. He put it in, with a message from today beside it, and explained what had changed: now he lists the words he does not know before writing the first line.

The two folders ended up alike in form and very different in content. Nilza's is strong on the work and honest about the code. Caio's is strong on the code and honest about the work. Beginners often copy the case of someone they admire. Copy the form. What convinces is the part that could only be yours.

## Trusting the machine too much, on the very things you do not know yet
Hao-Ping Lee and colleagues asked 319 people who use artificial intelligence at work when they stop to think critically about the answer. Those who trusted the tool more reported thinking less. Those who trusted themselves more, for that task, reported thinking more [@lee2025].

These are reports, not measurements of what each person did. But look at a beginner's position: little confidence in oneself, a lot in the machine. It is the combination in which people check least. That is why the line "I checked like this" has to exist on the card, even if the answer is "I do not know how to check it yet". That is an excellent question to take to Tainá.

# agora
## Exercises
::: exercicio 1. Fact, opinion or ornament
Classify and repair: (a) "I have an analytical profile"; (b) "Fábio used the program in two closings"; (c) "I drastically reduced errors"; (d) "I think the list helped newcomers".
:::
::: solucao
(a) Ornament. Swap it for a case: "I noticed that the cardboard total did not match and found the reject". (b) A fact, which Fábio can confirm. (c) Ornament that looks like a measurement. If nobody counted, write "I have not measured it". (d) An opinion, and well presented, because it says "I think". It is better with the fact beside it: "two people use it; one asked three questions on the first day".
:::

::: exercicio 2. Explain without opening
Choose a program of yours of up to 30 lines. Close the file and record two minutes of explanation. Then open it and compare. Mark each line you forgot or explained wrongly.
:::
::: solucao
Use the first column of the rubric. If you told what each line **says**, you are near 1 or 2. If you told what the program **does** and what would happen with a different input, you are between 3 and 4. The forgotten lines are often the ones you copied. Rewrite one of them your own way.
:::

::: exercicio 3. The sentence about authorship
You and a colleague made a program. The assistant wrote nearly all of it, she had the idea, you tested it and found two mistakes. Write the sentence about authorship in three lines at most, and say whom you would show it to first.
:::
::: solucao
"Idea and first request: Lúcia. Code: nearly all by the assistant; we read it together. Tests and fixing of two mistakes: me. The tests are in the file alongside." Show it to Lúcia first. If she disagrees with a word, change the word or record both versions. From 0 to 5: mentions the other person; mentions the machine and how much; states your share with a concrete verb; points to where it can be checked; was read by whoever appears in it.
:::

::: exercicio 4. After a no
The co-operative chooses Caio. The president tells Nilza: "we liked you very much, it was close". Her internship ends in two months. Write what she does at three moments: the same day, that week and until the end of the internship. Include one thing she decides **not** to do.
:::
::: solucao
**The same day.** She says thank you, says that she would like to understand it better and asks for a date for that. She does not argue the decision while emotions are high. She congratulates Caio, if she can; if not today, tomorrow.

**That week.** She asks two questions that can be answered with facts: "what did Caio show that I did not?" and "what would I need to show, and by when, for a next post, if there is one?". She takes notes. If she hears "nothing, it was close", she asks whether another post is planned, and accepts that there may not be one.

**Until the end.** She asks for the statement of the internship, settles permission to take the three pieces of work, and starts looking elsewhere. She hands the program to Caio with a page explaining what does not work.

**What she does not do.** Belittle Caio's work, or stop learning with him. Nor does she promise to stay for a "perhaps".

From 0 to 5: asks with facts; has a date; looks after the relationship with Caio; protects a future elsewhere; recognises the loss without turning it into a verdict on herself.
:::

## A piece of research that fits into one term
**Question.** Does the line "I checked like this" lead people to find more of the machine's mistakes?

**Method.** Students receive three short programs written by an assistant, each with a mistake of meaning, like the one with the reject. By drawing lots, half fill in the full card and half a card without that line. Compare how many mistakes each group finds.

**Threats.** The line may only take up more time; record the minutes. Planted mistakes are not the same as real ones. People who know the subject of the program find the mistake by another route, so ask beforehand.

# lembrar
## What is firm and what is not
**Firm.** What the law requires at the end of the internship, on the date it was read. That, on one course, some of the people who made the program work could not explain it.

**Well supported, with limits.** That having an internship on the CV brings a few more invitations: in a Belgian experiment, 22.9% against 20.4% [@baert2021, p. 7]. Nobody there measured the effect of a case like this one.

**Changing fast.** What is expected of beginners when the machine writes code. The studies here are from 2024 and 2025, with tools that have already changed.

**Unanswered in this search.** We did not find an experiment comparing junior applicants with and without a card of authorship like the one in this lesson.

**How far we read.** Of the ten works in this lesson, four were read only in the abstract: Rivera, Kapoor and Gardner-McCune, Lee and colleagues, Jonsson and colleagues. Of those, the lesson states only what the abstract says.

## Moving up is not compulsory, and the time may be another
Perhaps you put the folder together and find that you want six more months beside someone. Or that you prefer the scales and the people to the screen, and use what you learnt there. The case serves that purpose too: it shows you what you enjoyed.

## One rung up
**On the junior rung**, the folder changes subject. Out go the proofs that you understand what you made. In come the deliveries without company, the mistakes found by your own tests and the dates you warned that you would miss. The lesson [aula:dossiejunior] shows how.

**Whoever runs the place** looks at the two cases and sees a problem that was in neither. Nilza knows the work, Caio knows the machine, and the co-operative only has money for one person. The choice is hers, and it hurts either way. What is within her reach is something else: stating the criteria **before** reading the folders, explaining the decision with facts to the person who did not stay, and not using somebody's hope to gain two more months of work. The sentence "it was close" comforts the speaker. The listener needs to know close to what.
