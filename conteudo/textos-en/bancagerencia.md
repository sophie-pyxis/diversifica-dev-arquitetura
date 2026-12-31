# ideia
## Three people, three fears, one hour
The post is director of digital product at Pitombeira, the fictional publisher of school textbooks. Nazaré Quirino, a manager for three and a half years, has an hour with the panel. Her written case has been read, and is in [aula:dossiegerencia]. Now come the questions paper cannot answer.

On the other side of the table:

- **Rosaura Lins**, director of operations. She is Nazaré's boss and likes her. She is afraid of losing the person who makes her operation work.
- **Amâncio Teles**, finance director. He wants to know whether the person sitting there has ever looked at a spreadsheet and said "it doesn't fit". He is afraid of hiring enthusiasm.
- **Irene Sampaio**, from the board. She was a teacher for twenty years. She asks about what happens in the classroom and to the people who work there. She is afraid of anyone who treats people as parts.

::: definicao The panel, in this lesson
A **panel** is a conversation in which several people, with different interests, judge whether they can trust you with a decision. What they judge is not the right answer. It is how you reach an answer when information is missing, somebody stands to lose and the question was asked in order to press.
:::

The same question means three things. "How is your team?" is, for Rosaura, "will it hold without you?". For Amâncio, "what does it cost?". For Irene, "is anyone there afraid?". Whoever prepares a single answer serves a single chair.

## What this panel asks that others do not
On a technical step, the panel looks for the decision you took. On this one, it looks for the one you did *not* take, because it belonged to someone else. The questions circle around the three signs: someone is ready for your seat, you cut something you liked, bad news arrives early. The form of the answer changes with them. "I decided" still holds, as long as the listener finds out who did the work.

How to shape a short story is in [aula:star]. A timed mock panel, with a presentation, is in [aula:simulado]. How to say "I don't know" in general is in [aula:naosei]. Here are the manager's questions, with weak, good and excellent answers, and the reason for each mark.

**Before we begin.** Practice improves your chance of being understood. It does not guarantee the post, and the end of the lesson deals with the answer nobody rehearses.

# imagine
## The crossing and the three banks
Anyone who takes a ferry across a river with three passengers knows that each looks a different way. One watches the engine, another the current, another the child by the rail. The same manoeuvre calms one and frightens another.

The image helps with two things. The ferrywoman does not have to convince the three that there is no danger. She has to show that she has seen what they saw. And her silence, in the middle of the river, is always taken as trouble: "I'm steering round a log" calms people more than a perfect manoeuvre without a word.

It misleads in one. On the ferry, everyone wants to arrive. On the panel, one of the three may prefer someone else at the helm, and ask so that you stumble. The honest answer is the same. What changes is that you should not expect a smile.

# preveja
## Four beliefs about panels
### "If I show doubt, I lose"
It depends on where you put the doubt. Erik Løhre and Karl Halvor Teigen showed hundreds of people leaders who took a decision and admitted uncertainty. When the sentence was "it is uncertain", the person seemed more competent than when it was "I am uncertain", with an average difference of 0.45 of a standard deviation and a good deal of variation between studies. Those who declared certainty came out ahead of both. And, asked directly, the same people said they preferred leaders who are open about doubt [@lohre2023].

There is an honest and a dishonest use of this. Honest: saying what, in the world, is uncertain. "Nobody knows next year's call for submissions yet" is true. Dishonest: hiding behind the world some homework you have not done. The authors warn that, when the options are well known, pushing the uncertainty outwards may sound like evasion.

### "An experienced panel can tell who is embellishing"
The data are discouraging. In five experiments, with 246 professional interviewers and 270 novices, attempts to notice embellishment often failed. Honest self-promotion was recognised more often than the deceptive kind. And experience did not help [@roulin2014].

That is a warning to both sides of the table. To those who judge: distrust your nose and ring the person named. To those being judged: embellishing may work at the time. The bill comes later, in the first month, and the whole team pays it.

### "What counts is my answer"
Whoever went in before you counts as well. The section "Watch it unfold" shows how.

### "Apologising for a mistake weakens me"
One study separated two kinds of broken trust. When the lapse was one of competence, apologising worked better than denying. When it was one of integrity, the result was reversed [@kim2004]. We read the abstract. For the panel: tell the error of judgement in plain words. If there was something resembling dishonesty, no technique of answering will fix it, and none should.

# rodar
## The person who went in before you
Heitor, the other internal finalist, was heard at 2 pm. Nazaré, at 3. The three on the panel are serious people, they have a scale and they took notes. Even so, the previous hour came into the room with her.

Jonas Radbruch and Amelie Schiprowski studied real selection processes in which people were assigned almost by chance to evaluators and time slots. A person's mark fell when the others seen by the same evaluator were better, and the one who weighed most was the one immediately before. That contrast created an alternation in the votes and went as far as changing final decisions [@radbruch2024]. In an earlier version of the work, with about 29,000 interviews for study grants, an evaluator who had voted "yes" was 6 percentage points less likely to vote "yes" again. Breaks between conversations reduced the effect [@radbruch2024, p. 1-3].

Put it into a sum. Let $q$ be each person's quality, $m$ the average the evaluator expects and $c$ the strength of the contrast. The first person gets $q$. The second gets her own quality, minus $c$ times how far the first was above the average.

::: teorema Half of the panel in each order mends the sign
With two people, A and B, and a contrast $c > 0$:

1. if A is heard first, B gets the higher mark only when $q_B - q_A > c\,(q_A - m)$;
2. the average of the two orders gives B the higher mark exactly when $q_B > q_A$.
:::

::: demonstracao
**Part 1.** With A first, the marks are $q_A$ and $q_B - c(q_A - m)$. The second is higher when $q_B - q_A > c(q_A - m)$.

**Part 2.** With B first, the marks are $q_B$ and $q_A - c(q_B - m)$. Averaged over the two orders, the difference between B and A is
$$ \frac{1}{2}\Big[(q_B - c(q_A - m) - q_A) + (q_B - q_A + c(q_B - m))\Big] = \Big(1 + \frac{c}{2}\Big)(q_B - q_A). $$
The factor $1 + c/2$ is positive, and the sign is that of $q_B - q_A$. $\square$
:::

Run it with invented numbers. Heitor is worth 4.2 and Nazaré 4.4, on a scale of 5. The expected average is 3.5, and the contrast, 0.3.

```python rodar
mean, contrast = 3.5, 0.3
real = {"Heitor": 4.2, "Nazaré": 4.4}


def marks(order):
    seen, previous = {}, mean
    for name in order:
        mark = real[name] - contrast * (previous - mean)
        seen[name] = round(mark, 2)
        previous = real[name]
    return seen


a = marks(["Heitor", "Nazaré"])
b = marks(["Nazaré", "Heitor"])
print("Heitor first:", a)
print("Nazaré first:", b)
half = {n: round((a[n] + b[n]) / 2, 2) for n in real}
print("half in each order:", half)
```

Heard second, Nazaré loses by one hundredth. Heard first, she wins comfortably. The person is the same.

::: limite The model is a toy
The strength of the contrast is invented, and only the person immediately before counts. With two finalists, nor can the panel hear them in two orders at once. What it can do is similar: each member gives the marks alone, before any discussion, criterion by criterion, comparing with the written scale and not with the person at 2 pm. A break of half an hour helps. And, at the end, read the two sheets again in the opposite order.
:::

```svg alt="Two pairs of bars. With Heitor first, he has 4.20 and she has 4.19. With Nazaré first, she has 4.40 and he has 3.93" legenda="The length shows the distance between the marks, starting from 3.7 and not from zero. Only the order changed. Invented numbers."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="24" y="26" font-size="16" fill="#e6edf3" font-weight="700">Heitor heard first</text><rect x="96" y="38" width="163.4" height="24" rx="4" fill="#c084fc"/><text x="88" y="56" font-size="15" text-anchor="end" fill="#c084fc">Heitor</text><text x="267.4" y="56" font-size="16" fill="#e6edf3" font-weight="700">4.20</text><rect x="96" y="70" width="160.1" height="24" rx="4" fill="#facc15"/><text x="88" y="88" font-size="15" text-anchor="end" fill="#facc15">Nazaré</text><text x="264.1" y="88" font-size="16" fill="#e6edf3" font-weight="700">4.19</text><text x="24" y="124" font-size="16" fill="#e6edf3" font-weight="700">Nazaré heard first</text><rect x="96" y="136" width="75.2" height="24" rx="4" fill="#c084fc"/><text x="88" y="154" font-size="15" text-anchor="end" fill="#c084fc">Heitor</text><text x="179.2" y="154" font-size="16" fill="#e6edf3" font-weight="700">3.93</text><rect x="96" y="168" width="228.8" height="24" rx="4" fill="#facc15"/><text x="88" y="186" font-size="15" text-anchor="end" fill="#facc15">Nazaré</text><text x="332.8" y="186" font-size="16" fill="#e6edf3" font-weight="700">4.40</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">the same people, another order</text></svg>
```

**And if you are the one being judged?** You cannot choose who goes before you. You can choose not to spend energy on it. If you lost narrowly to someone, the real distance may be none at all, and that is worth remembering the following week.

# linhas
## The scale, before the questions
| mark | what the answer does |
|---|---|
| 0 | evades, answers something else or blames someone |
| 1 | uses adjectives: "I'm very close to the team" |
| 2 | gives a fact, without saying what you decided |
| 3 | gives the fact, the decision and who else took part |
| 4 | adds the cost and who lost |
| 5 | adds the limit, or what you would do differently, and answers the fear of the person asking |

A mark of 5 makes two demands, and the second is the one people practise least.

## The first two minutes
"Tell us a little about yourself" is not a warm-up. It is the only question in which you choose the subject. Nazaré used to spend four minutes telling her career in order, and reached the present when Amâncio was already looking at the clock. The new version has four sentences:

"For three and a half years I have managed the team that looks after the editing tools, seven people. Before that, I wrote the program that team maintained. In that time I did three things that I would like you to test today: I prepared someone for my seat, closed my own program and shortened the path of bad news. My gap is a large budget, and I would rather you asked about it early."

The last sentence does the panel a favour, and does her another. The hardest question arrives while she is still fresh.

## Question 1. "Who takes over if you leave tomorrow?" (Rosaura)
**Weak (1).** "The team is very mature, I'm sure they'd manage." No name, no fact. Rosaura, who fears the hole, hears a hole.

**Good (3).** "Jandira Lopes. I was away for three weeks in July and she decided eleven of twelve questions, with Mirela's support." There is a name, a fact and a test.

**Excellent (5).** "Jandira. In July she decided eleven of twelve questions; one of them I would have handled worse. She lacks one thing: she has never negotiated a budget with finance. If I go, I propose staying available for a month, an hour a week, and then disappearing. She knows I'm saying this, and agrees."

*What changed.* A limit, a handover plan and the respect of having agreed it with the person. The last sentence answers Rosaura's fear without her having to confess it.

## Question 2. "Tell us about a cut that hurt you." (Amâncio)
**Weak (0).** "We cut a commercial project that brought no return." It was someone else's. Amâncio notes: it did not hurt her.

**Good (3).** "I closed the answer-key program that I wrote myself. It freed 340 hours a year."

**Excellent (5).** "I closed the program that made my name here. It took 400 hours a year; the new tool takes 60 hours and 38 thousand reais. I asked Otávio for his opinion without telling him I wanted to keep it. The hours went to audio description, which had been stuck for two years. It took me about six months longer than it should have to look at that sum, because it was mine."

*What changed.* The money for the replacement appears before Amâncio asks. And the confessed delay proves that it hurt, better than the word "hurt" does.

## Question 3. "You have 14 million. Where do you cut 10%?" (Amâncio)
Nazaré has never managed more than 2.5 million. This is the question to which she has no answer.

**Weak (0).** "I'd start with the cloud, there's always fat there." A guess dressed as experience. Amâncio asks how much the cloud costs, and she does not know.

**Weak (1).** "I don't know, I've never had a budget that size." Honest, and closed. The panel is left with the gap.

**Excellent (5).** "I don't know where, and I'd rather not guess with one million four hundred thousand. I can tell you how I'd get there. First, what is already signed and can't be cut this year. Then, what renews itself between now and June. With what is left, I'd ask each area what it would stop, before I said anything. Two things I would not cut without coming back here: accessibility and the security of pupils' data. What I'd need to see to give you a number is the list of contracts with dates. If I get it today, I'll bring a first version on Friday."

*What changed.* The "I don't know" came in the first line, without wrapping. After it, a route, two limits, the missing data and a date. She put the uncertainty in a true place: the contracts she has not seen. That differs from saying that "it's all very uncertain".

**And the date is a promise.** If she sends nothing on Friday, this will have been the worst answer of the day.

## Question 4. "Evaristo says you get in the way of sales. What would you say if he were here?" (Irene)
This is the question about people and politics. Irene does not want to know who is right. She wants to see how Nazaré speaks of someone who is not present.

**Weak (0).** "Evaristo promises customers things that don't exist, and then we have to pick up the pieces." It may be true. The panel has now learned how she will speak of them.

**Weak (2).** "We have a great relationship, it was a misunderstanding." Nobody believes it, and Irene knows that he complained in writing.

**Good (3).** "I stopped a project of his this year, and he lost a sale over it. I told him in person beforehand."

**Excellent (5).** "I'd say what I said to him in March. I stopped a project he had sold, and it cost a customer. He is right about one thing: I say no quickly, and sometimes without asking what is at stake. Since then, when a request comes from him, I ask what it is worth before answering. I would make the same cut. I would have rung him two months earlier."

*What changed.* She tells his loss fairly, admits a part without giving up the decision and says what has changed. It is an answer Evaristo could hear from behind the door.

A study at PUC-Rio analysed real job interviews at a company in Rio, line by line. Some people made what they claimed more convincing when they supported it with explanations and stories [@silva2014, p. 125]. That is three interviews, and the study describes the conversation without measuring results. The finding agrees with the scale: a fact that is told beats an adjective.

## Question 5. "Have you ever dismissed anyone?" (Irene)
**Weak (1).** "Yes, it's part of the job." Too dry for a question about somebody's life.

**Weak (1).** "It was awful, I didn't sleep for a week." Sincere, and centred on herself.

**Good (3).** "Once. There was a three-month plan, with support, and the criterion was in writing."

**Excellent (5).** "Once. It was a three-month plan, with a written criterion and a conversation every week. In the second month I realised that I had taken a year to say what was wrong, and I told him so. The dismissal was done with HR, in private, and with time for him to say goodbye. Now I speak in the first week. I'd rather not tell you more, because the story is his as well."

*What changed.* The mistake is hers, and it has a name: delay. The last sentence protects someone who is not present, and Irene notices. How to go about this is in [aula:melhoria] and [aula:desligar].

## Question 6. "Why you, and not Heitor?" (Rosaura)
**Weak (0).** "His team depends on him a great deal." She may well know that. It is not hers to say.

**Weak (1).** "I think we're both excellent." Polite, and it hands the question back empty.

**Excellent (5).** "I won't compare, because I know his work only from a distance. I can say what situation I am good for. If next year is about growing fast, I lack experience at that size, and you should weigh that. If it is about choosing what to stop and holding the team together while it stops, that is what I have been doing for three years."

*What changed.* She gives the panel a criterion instead of a compliment. And she offers a reason not to choose her, which makes the rest worth more.

## Question 7. "And if the answer is no?" (Irene)
**Weak (1).** "I'll go on giving my all as before." Nobody can promise that.

**Weak (0).** "I'd have to rethink whether I stay." It may be true. Said like that, it is a threat.

**Excellent (5).** "I'll be upset, and I'll ask for a conversation in a week, with three questions. If the answers show a way forward, I carry on. If they don't, I tell Rosaura before looking outside. The team won't hear it as a rumour: I'll tell them myself."

*What changed.* Truth, a deadline and care for those who hear it afterwards. What to do in the following weeks is in [aula:dossiegerencia].

## When the question comes three times
The question that presses is rarely the first. Amâncio returns to question 2, and the conversation goes like this:

- **Amâncio:** "That cut freed 340 hours. And the pay for those hours, did it leave the payroll?"
- **Nazaré:** "It didn't. Nobody was dismissed. The hours changed jobs."
- **Amâncio:** "So you saved nothing."
- **Nazaré:** "In money, I spent 38 thousand more over the year. What I bought with it was audio description for eleven books, which outside would have cost close to 150 thousand, by the quotation the editors had asked for."
- **Amâncio:** "And if I say that audio description doesn't sell?"
- **Nazaré:** "It may not. I don't know how much it sells. I know that some of the state schools require accessibility, and that without it a book may not even be considered. If the company decides not to compete for those purchases, my cut loses half its reason, and I'd like to know that beforehand."

Look at the second turn. She accepted the true criticism, "you saved nothing", in one line, without defending herself. Someone who disputes the right part of an objection loses the part where they are right. In the third, she did not win the argument. She showed which decision, above hers, her own depended on. The figures are invented, and what a public purchase requires is in each call for submissions.

To practise this, ask whoever plays Amâncio to say "so what?" after each answer, three times. By the third, what you really think usually comes out.

## What you ask them
Ten minutes are left, and someone says: "any questions for us?". Saying "no" wastes the best part. Nazaré took three questions, in writing:

1. "What will the person you choose have done in a year for you to say you got it right?" If each of them gives a different answer, she has learned more about the post than from the whole job description.
2. "What did the previous person try and not manage?" It shows what is hard there, and whether the difficulty has to do with the person or with the house.
3. "Which decision will I be able to take without asking anyone?" It is the question about real authority. Amâncio's answer was an amount. Rosaura's was a short silence, and that was useful too.

Do not spend the time asking what is on the website, or asking a question that is really a compliment. And write down the answers in front of them: if the post comes, they are the start of the agreement in [aula:chegardiretoria].

# quebre
## The message during the break
Fifteen minutes before the panel, a message arrives from Evaristo: "They asked me about you today. I can speak well of you. Help me too: if they ask about the version for the big customer, will you say you'd reconsider?".

This is not a villain writing. **Evaristo** lost a sale and believes in the version for the customer. To him support is something you trade, and he is offering his. **The panel** will hear both of them without knowing about the message. **Nazaré** needs the support: Evaristo is the only written criticism in her case. And she may sincerely think that the customer's request deserves a second look.

That is why the proposal is difficult. A piece of it is reasonable.

What she could do:

**Accept.** "Of course, it can be reconsidered." She gains a voice in her favour, today. From tomorrow, a technical decision of hers has a known price, and Evaristo knows what it is.

**Not reply.** It avoids the mistake and the conversation. Evaristo goes into the room thinking he was ignored, or that silence was a yes.

**Reply by separating the two things.** "Evaristo, say what you think of me, good or bad. About the customer, the answer doesn't change because of today. If the amount has changed, send it to me on Monday and I'll look at it with you." It costs his support, perhaps the post, and fifteen minutes with a knot in her stomach before the most important conversation of the year.

She sent the third. At the panel, when Irene asked about Evaristo, she did not mention the message. She could have: she would have looked upright at his expense. Reporting serious pressure is a duty. A crooked proposal, refused and without consequence, she settled with the person who made it.

You may disagree, and the disagreement is good practice. If the message had offered money, or threatened someone, the channel would be the company's, the same day; see [aula:conflitointeresse].

**Your turn to write.** Now the message comes from Rosaura, your boss, minutes before: "if they ask, don't mention the mistake in the science book, all right? It looks bad for us". Write the reply, in up to three lines, and what you do if the panel asks. It earns 5 if you tell Rosaura, beforehand, that you will answer truthfully if asked, if you offer a way of telling it that exposes nobody and if you do not promise silence. Take off three if you leave it out before the panel. Take off one if you denounce Rosaura in front of the others without need.

**One step up.** Every company that decides promotions in corridor conversations creates the market in which that message circulates. There is a cheap arrangement, tried out in practice, that helps. In a large group of London hospitals, those hiring for senior posts had to begin writing a letter to the chief executive explaining the choice and the feedback given to those not chosen. The requirement of the letter multiplied by 1.7 the ratio between the odds of a Black or minority ethnic person receiving the offer and those of a white person, with an interval from 1.2 to 2.3. The inequality shrank and did not end [@aryasinghe2025]. The study compares before and after, without random allocation, and the authors say they could not control for how each team applied the programme.

Why the letter works has not been proved. One reading of ours: someone who will have to explain in writing to a person above them thinks twice before writing "looks the part".

## Five ways to waste a good hour
**Answering the question you rehearsed.** Amâncio asked about money and was given the story of the successor. He will not repeat the question. He will make a note.

**Talking for six minutes.** In an hour with seven questions, there are some eight minutes for each, counting the question and the silence. An answer of two minutes leaves room for the second question, which is often the real one.

**Taking the team out of the story.** "I did", "I managed", "I set up". Irene counts the verbs.

**Hiding behind the team.** "We decided", always. Amâncio wants to know what would happen if two people disagreed.

**Mending the previous answer.** "Going back to question two..." Once, to correct a figure, it is excellent. Three times, and the panel begins to doubt them all.

## An honest answer can also be the wrong one
Nazaré told the panel that, in a year of rapid growth, she would lack experience. A friend thought it madness: "you handed them the weapon". He has an argument. Between two people who judge themselves differently, the panel may hear modesty as a shortcoming, and vanity as readiness, and we have seen that experience does not help assessors to tell one from the other [@roulin2014].

Not everyone pays equally for that confusion. In the marks of the retail chain, women were underestimated precisely in the bet on the future [@benson2022, p. 2]. Telling people who are already underestimated to admit their limits, and stopping there, is unequal advice.

What the lesson proposes is an order: first what you can do, with proof; then the limit; last, how you would cover it. A limit on its own becomes a confession. A limit between two facts becomes judgement. And the duty is greater for those who assess: ask *everyone* about their limits, in the same words.

## When it is the panel that is not ready
You are assessing too. Pay attention if nobody can say what the person appointed should have done within a year, if each of them describes a different post, or if they ask about children, age, religion or health. In the first case, ask. In the second, ask them to agree before they decide. In the third, you may say: "that has no bearing on the work; may I speak about my availability?". What the law forbids in a selection, and where to complain, is a matter for [aula:trabalhobr] and for legal advice.

# agora
## The sheet for the night before
One sheet, one row for each chair. Nazaré's is filled in; the last row is yours.

| chair | what she or he tends to ask | the fear, put generously | the proof I bring | what I don't know |
|---|---|---|---|---|
| Rosaura | who takes over, who holds the operation together | being left with a hole in the worst month | three weeks away, 11 of 12 | whether Jandira wants the post now or in a year |
| Amâncio | what it costs, what was cut | paying for enthusiasm | 340 hours, 38 thousand reais, a note from finance | cutting in a budget of 14 million |
| Irene | how people were left | people treated as parts | who was told first, and what they asked | what small schools think of the reader |
| | | | | |

The last column is the most useful. Each row in it is a question that will turn up. For each one, write the first sentence, the one that begins with "I don't know", and the route that follows. People who find their own gaps the night before sleep less and speak better.

If you do not know the people on the panel, ask whoever is organising it who they are, and what each answers for in the company. It is a normal request. Only do not ask for the questions.

## A seventy-five-minute script for practising with colleagues
Four people. Each takes a chair: Rosaura, Amâncio, Irene and you. Those playing the chairs first read that person's fear.

| time | what is done | take care |
|---|---|---|
| 5 min | each chair picks two questions from the list and writes one of its own, hard and fair | nothing about private life |
| 25 min | the panel, without interruption; answers of up to two minutes | one person keeps time |
| 5 min | each chair marks alone, question by question, with the scale | no talking |
| 15 min | the marks are shown together; only those two points or more apart are discussed | quote the sentence, and not the person |
| 20 min | redo the two worst answers, aloud | one version bad on purpose, one good |
| 5 min | you write a commitment: what you will check before next time | with a date |

The design follows what a review of 117 studies found about learning from models and practice. The skill carried over to work more when the models were mixed, good and bad, when the situations were created by the people training, when there were goals, and when their bosses were trained as well [@taylor2005]. That is why the fourth step is not general praise, and the fifth asks for a bad version. We read the abstract.

Repeat it with four other people. If you practise only with friends, you learn to answer your friends.

## Exercises
::: exercicio 1. Give the mark
Irene's question: "how did the team find out about the last cut?". Mark from 0 to 5 and write what is missing.

a) "I was transparent with them."
b) "I told them in a meeting, the same day, before the announcement went out."
c) "I told them the same day, before the announcement, starting with Abel and Caio, who had worked on it for nine weeks. Abel asked whether the work had been in vain, and I said that half of it had. I should have called them in for the decision, and not only for the news."
:::

::: solucao
a) **1.** An adjective in place of the fact.

b) **3.** Fact, timing and decision. What is missing is who lost and how they reacted.

c) **5.** It says who was told first and why, keeps Abel's hard question and points to what she would do differently. It answers Irene's fear, which is of people treated as parts.
:::

::: exercicio 2. An "I don't know" worth having
Rewrite: "I don't have that information". The question was "how many visually impaired pupils use our reader?".
:::

::: solucao
One example: "I don't know the number, and I think nobody in the house does: the registration form doesn't ask, and asking badly would be a problem. I know that 212 schools requested the version with audio description this year. To get the number, I would talk to the schools, and not to the pupils, and to the lawyers first. I can tell you in two weeks whether it is feasible."

The answer separates what she does not know from what nobody knows, gives a neighbouring number, protects sensitive data and sets a date. The numbers are invented.
:::

::: exercicio 3. The sum about order
A contrast of 0.3 and an expected average of 3.5. Heitor is worth 4.2 and is heard first. a) How much does Nazaré have to be worth to draw level? b) What if someone worth 3.0 came before her? c) What does this recommend to whoever organises the afternoon?
:::

::: solucao
a) Her mark is $q - 0.3 \times (4.2 - 3.5) = q - 0.21$. To give 4.2, she has to be worth 4.41.

b) Her mark goes up: $q - 0.3 \times (3.0 - 3.5) = q + 0.15$. She gains 0.15 without having done anything.

c) Marks given alone and by criterion, before any discussion; a break between conversations; reading the sheets again in the opposite order. Drawing lots for the order is fair and does not mend the effect: it only chooses at random who will suffer from it.
:::

::: exercicio 4. The question about someone who is absent
Choose a real person with whom you had a disagreement at work. Write, in up to five lines, the answer you would give if the panel asked what they would say about you. Then read it again imagining that they are behind the door.
:::

::: solucao
One point each: tells the other person's loss fairly; says where they are right; keeps or revises the decision with a reason; says what has changed in the way you work; uses no adjective about them. If you needed a "but" after the compliment, rewrite the sentence.
:::

## A qualifying case: now you chair the panel
::: exercicio 5. Thursday, 6.15 pm
The three have given marks, from 0 to 5, by criterion. Heitor was heard at 2 pm; Nazaré, at 3, with no break; Lívia, from outside, at 5.

| criterion | agreed weight | Heitor | Nazaré | Lívia |
|---|---|---|---|---|
| choosing what to stop | 3 | 2, 3, 2 | 4, 5, 4 | 4, 3, 4 |
| developing people and letting them go | 3 | 1, 2, 1 | 5, 4, 5 | 3, 3, 3 |
| money at that scale | 2 | 4, 4, 5 | 2, 1, 2 | 5, 4, 5 |

The marks are in the order Rosaura, Amâncio, Irene. In the discussion, Rosaura says: "Heitor gives more confidence". Amâncio wants to double the weight of money. Irene thinks nobody should be chosen today.

What do you do, in what order, and what do you tell each person?
:::

::: solucao A defensible answer, with comments
**The sum, with the agreed weights.** Heitor's averages: 2.33; 1.33; 4.33. Total: $3 \times 2.33 + 3 \times 1.33 + 2 \times 4.33 = 19.7$. Nazaré: 4.33; 4.67; 1.67. Total: 30.3. Lívia: 3.67; 3.00; 4.67. Total: 29.3. The maximum is 40.

**What the sum says.** Nazaré and Lívia are level for all purposes: one point in 40, with three people marking. Heitor is far behind.

**The weight.** Changing the weight after seeing the marks is choosing the person and calling it a criterion. It is worth telling Amâncio the effect: with money counting 4, Lívia would go to 38.7 and Nazaré to 33.7. His proposal decides the result. If money really is a knock-out criterion, that should have been said before, and the panel wronged Nazaré. Admit the mistake, and do not hide it in the spreadsheet.

**"Gives confidence".** It is not on the scale. Ask Rosaura for the fact that made her think so, or leave it out.

**The order.** Nazaré came straight after Heitor. If there was a contrast, it helped or harmed her according to whether Heitor had seemed weak or strong on each criterion. Read the sheets again in the opposite order before deciding.

**The decision.** Between the two who are level, a new situation, the same for both, on the point that most separates them: a real budget, without names, with an hour to propose cuts. Irene is right not to decide today; give a date.

**Who to tell.** Each finalist, the same day, the new timetable. At the end, for whoever is not chosen, a real conversation with those who decided, because being heard by the person hiring is linked to staying [@greco2021]. And a letter to the chief executive with the reason for the choice, written before the announcement.

**Marking, from 0 to 5.** One point for doing the sum with the agreed weights; one for refusing the change of weight and admitting the panel's mistake; one for removing "confidence" or asking for the fact; one for treating one point as a draw; one for taking care over the reply to whoever was not chosen. Zero for anyone who announces the result at 6.30 pm.
:::

## For use on Monday
1. Write down the fear of each person who will judge you, in one line, generously.
2. Record your answer to "who takes over if you leave tomorrow?" and count the adjectives.
3. Find the question you dread most and ask a colleague to put it to you three times, in different words.
4. Rehearse an "I don't know" with a route, the missing data and a date.
5. If you are assessing someone this week, give your mark before talking to the others.

## A small piece of research that fits in a term
**Question.** Does marking by criterion, alone and before any discussion, reduce the effect of whoever was heard first?

**Method.** Record six short answers, with actors, at three levels of quality defined beforehand by specialists. Draw lots for the order shown to each evaluator. Half give one overall mark; half use the scale, criterion by criterion. Compare how far the mark for each answer changes according to the one that came before it.

**Threats.** A short video is not a panel. People who take part for free have nothing to lose. And the effect may be too small for a sample of a few dozen; work out beforehand how many you would need.

# lembrar
## What is firm, what is a bet and what is ours
**Well supported.** Whoever comes first changes the mark of whoever comes next. This appeared in large data sets, with people assigned almost by chance.

**Reasonable.** Saying that the world is uncertain counts less against you than saying that you are. It comes from experiments with written stories, read by people who were not going to work with that person.

**Encouraging, with a reservation.** Requiring those who choose to explain in writing reduced an inequality in one group of hospitals. It was a before and after, in one place.

**Ours.** The scale, the seven questions with their answers, the sum about contrast with two names, the seventy-five-minute script and all the numbers.

**How far we read.** Of the nine works, three were read only in the abstract: the one on embellishment in interviews, the one on apologies and the one on practice with models. None of the studies cited observed a panel for a director's post. What we apply to it comes from grants, jobs and written scenarios.

## What is still argued about
::: debate Does a panel of different people decide better?
**In favour.** Each chair catches a risk the other does not see. It was Irene who asked about the team, and Amâncio who asked about the money.

**Against the illusion.** Three people who talk before giving their marks become one person with three voices. The difference helps only when it reaches the table intact.

The London hospitals' programme had both things, a diverse panel and a letter. The result the authors highlight is the letter's [@aryasinghe2025]. Variety at the table may help; the duty to explain was what left a mark on the numbers.
:::

## Three open questions
::: aberto How much of a mark from a director's panel predicts what happens afterwards?
There is plenty of study of interviews for entry-level posts and little for senior ones, because there are few vacancies and each is different. It would take companies pooling their records and keeping the sheets, including those of people not chosen.
:::

::: aberto Is an "I don't know" with a route rewarded on a real panel?
The experiments use texts about fictional leaders [@lohre2023]. What is missing is seeing, with real marks, whether people who admit the gap and say how they would cover it do better than people who guess well.
:::

::: aberto Does practising with an AI assistant help, or does it make everyone alike?
An assistant will ask the seven questions at midnight without tiring. It may also teach everybody the same well-rounded answer. [aula:treino] discusses what has been tested so far; for management panels, we found no study in this search.
:::

## What would make this lesson change its advice
Proof that serious panels consistently punish people who give a reason not to be chosen. Or that answers rehearsed aloud sound worse than improvised ones. If your experience says either, write down in what situation.

## Take this with you
Before you go in, write on a piece of paper the fear of each person who will hear you. Answer it. And when you do not know, say so in the first sentence, so that the second can be of use.
