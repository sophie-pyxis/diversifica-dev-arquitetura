# ideia
## "Senior" answers four questions at once
The first pass defined seniority by how someone decides. That is a choice, and it is worth saying what it leaves out. When a company writes "senior" in an advert, the word may be answering four different questions.

| Question | What it measures | How it is checked | What it does not guarantee |
|---|---|---|---|
| For how long? | years of work | CV | that the person learnt from them |
| Under what name? | post held | employment record, contract | that the post asked for what you ask for |
| How well? | judgement and results | work observed | that they will decide here as they decided there |
| With how much responsibility? | size of what is delivered unsupervised | track record, references | that they want the same load again |

The four usually travel together, which is why the word works from day to day. They come apart in the cases that matter: someone with twenty years on the same system, someone who got the title early in a small firm, someone who decides very well and never held the post.

Public career frameworks choose the fourth question. SFIA describes seven levels of responsibility. At the third, the person works under general direction and manages their own work. At the fifth, they give authoritative guidance in their field and answer for significant results, from analysis to evaluation [@sfia2024]. The UK government describes the senior technical architect, third of five steps, as someone working on large or multiple pieces of work that are complex or risky [@ddat2026]. Neither defines the level by years.

The job title alone is losing value as information. Chen, Waldman and Yin model title inflation: a firm gives a grander name than the work deserves, and so blurs what other firms would read in the promotion. In the model, the practice can even help, because people like the title. It does harm when the promotion was what led someone young to invest in learning [@chen2026]. This is theory, and not measurement. Will Larson, who writes about technical careers, tells the practical side: companies struggling to hire senior people raise the title and leave the work the same [@larson2020, chapter "Designing a Staff-plus interview loop"].

::: definicao Signal of seniority, in this lesson
An observable behaviour in the conversation that is **more likely in someone who decides well than in someone who decides badly**. If $B$ is "decides well" and $s$ is what was heard, the strength of the signal is the ratio
$$ R = \frac{\Pr(s \mid B)}{\Pr(s \mid \text{not } B)}. $$
With $R = 1$, hearing $s$ teaches nothing, however impressive it sounds.
:::

The definition has an uncomfortable consequence, which returns in "Break it on purpose": a signal weakens when many people learn to produce it.

## Length of career predicts little, and two large studies disagree on how much
Common sense seems to settle the question: more years, better work. Two bodies of research measured it, 24 years apart.

Quiñones, Ford and Teachout gathered 44 results, covering 25,911 people, in 1995. The estimated correlation between experience and performance was 0.27 [@quinones1995]. In 2019, Van Iddekinge and colleagues asked what an employer would ask: does the experience someone brings *before* joining predict performance in the new job? With 44 samples and 11,785 people, the correlation was 0.06 [@vaniddekinge2019].

To feel the difference, square the numbers. The share of the variation in performance that goes along with experience would be about 7% in the first case and 0.4% in the second.

Who is right? Both, because they measure different things.

- **Experience of what.** In the 1995 study, counting *how many times* someone did something (0.43) and looking at the *task*, rather than the job or the firm (0.41), gave the highest correlations [@quinones1995]. Years are the commonest measure and one of the weakest.
- **Where it was gained.** The 2019 study looks only at what came from outside. Part of what you learn in a firm stays there: the systems, the people, the shortcuts. That explanation is this lesson's. The authors themselves note that earlier experience helps a little more right at the start [@vaniddekinge2019].

Not even experience similar to the vacancy rescued the number: 0.07 [@vaniddekinge2019]. The authors close by urging caution on anyone selecting by it.

Brazilian law reached a limit by another route. Article 442-A of the CLT, the labour code, forbids asking applicants for more than six months of experience in the same kind of activity [@clt2026]. "Senior, minimum eight years" runs into it. [aula:contratar] covers what selection may and may not ask for. For a doubt about a real case, consult a lawyer.

## The law uses the clock because the clock can be proved
If years predict so little, why are they still everywhere? Because they can be checked, and in some places that is worth more than precision.

The CLT shows both uses. In article 442-A, it *limits* the clock at the front door. In article 461, it *uses* it: two people in the same role, doing work of equal value, must earn the same, provided the difference is no more than four years in the firm and two years in the role. The same sentence of the law asks for equal productivity and the same technical quality [@clt2026].

Look at the design. Time does not define who is better. It marks how far the automatic comparison holds. It is a poor criterion for recognising judgement and a useful one for preventing abuse, because nobody has to trust a manager's opinion to count years.

The lesson applies to companies. Replacing "eight years" with "decides well under uncertainty" improves the question and opens room for personal preference. Whoever gives up the clock has to put something else checkable in its place: written examples, the same questions, separate marks.

## In medicine, more years did not always come with better care
The most uncomfortable case comes from a profession that requires long training and records results.

Niteesh Choudhry, Robert Fletcher and Stephen Soumerai reviewed 62 evaluations linking time in the profession with knowledge or quality of care. In 32 of them, 52%, performance fell with the years on everything measured. Another 13 showed a fall on some measures, and 13 showed no link. In two, performance rose at first and then fell. In only two did it rise throughout, one on everything and the other in part [@choudhry2005].

A later study shows the missing piece. Yusuke Tsugawa and colleagues analysed 736,537 hospital admissions in the United States, comparing doctors *in the same hospital*. Adjusted 30-day mortality was 10.8% with doctors under 40 and 12.1% with those aged 60 or over. But **among those who saw many patients, the difference disappeared** [@tsugawa2017].

It is an observational study, and age mixes length of career, era of training and type of case. Even so, the clue is a good one. The problem looks less like "having many years" and more like "having many years and little current practice". For an interview, the question changes: instead of "how long have you been doing this?", ask "when was the last time, and how many in the past year?".

## In software, the excellent people did not have more years
Three studies of quite different kinds point the same way.

Sabine Sonnentag gave a software design task to 40 professionals and compared 12 high performers with 12 moderate ones. The two groups **did not differ in length of experience**, and none of the differences between them was explained by it. High performers planned little by little, as they worked, and made more use of the feedback they received. Moderate performers spent more time analysing requirements [@sonnentag1998].

That last finding is awkward. This lesson praises the question before the cut, and there the people who analysed most at the start were not the ones who did best. The same high performers, however, named understanding the problem as a useful strategy [@sonnentag1998]. One possible reading, which is this lesson's: asking helps when the answer changes the design, and gets in the way when it serves to put things off. [aula:abrircaso] shows how to choose the question that rules an option out.

Sebastian Baltes and Stephan Diehl heard from 335 people who program, in three groups. One was made up of very experienced people, with a median of 35 years of practice. In the younger groups, years and self-assessment went together. Among the very experienced, that link did not appear [@baltes2018, p. 10]. The authors' conclusion: experience is not necessarily related to expertise [@baltes2018, p. 1].

Paul Li, Andrew Ko and Jiamin Zhu interviewed 59 experienced people at a single company and came out with 53 qualities of great engineers. On deciding, the recurring point was that book knowledge is not enough. The people they admired knew what *should* happen and also what *probably would* [@li2015, p. 5]. These were opinions of professionals in one city, and only 3 of the 59 were women, a limit the authors record themselves.

## Experience teaches when the feedback arrives
If years do not guarantee it, what turns time into judgement? The best answer came from two researchers from traditions seen as rivals.

Daniel Kahneman spent his career studying the errors of intuition; Gary Klein, studying professionals who get things right quickly. Together, they arrived at two conditions for trusting someone's intuition: the environment has to be predictable enough, and the person has to have had the chance to learn its regularities. A feeling of certainty is no proof [@kahneman2009].

Robin Hogarth, Tomás Lejarraga and Emre Soyer named the two kinds of place. A learning environment is **kind** when what you learn matches the situation in which you will apply it. It is **wicked** when it does not [@hogarth2015]. In a wicked one, more years can fix a wrong lesson more firmly.

The same person lives in both. They may have excellent intuition for one thing and no reason to trust it for another.

| Decision | Feedback arrives | What tends to muddle it |
|---|---|---|
| Why is this query slow? | in minutes | almost nothing |
| Does this interface confuse users? | in weeks | people who give up do not complain |
| Own system or ready-made service? | in years | the team changed, the price changed |
| Was this split into services a good one? | in years, if it comes | nobody sees the road not taken |

The classification is this lesson's. It explains why architecture is a craft in which experience so readily misleads: the biggest decisions sit at the bottom of the table.

```svg alt="Four growing bars: slow query, minutes; confusing screen, weeks; own or service, years; split into services, years and dashed" legenda="The longer the bar, the later the person finds out whether they were right. The last is dashed because the feedback may never arrive. Lengths are illustrative."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="400">how long until the feedback</text><text x="16" y="46" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">kind</text><text x="384" y="46" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">wicked</text><path d="M80 41H300" stroke="#64748b" stroke-width="2"/><path d="M0 -6L10 0L0 6z" fill="#64748b" transform="translate(300 41)"/><text x="16" y="76" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">slow query</text><text x="384" y="76" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">minutes</text><rect x="16" y="84" width="14" height="16" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="16" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">confusing screen</text><text x="384" y="128" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">weeks</text><rect x="16" y="136" width="96" height="16" rx="5" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="16" y="180" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">own or service</text><text x="384" y="180" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">years</text><rect x="16" y="188" width="270" height="16" rx="5" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="16" y="232" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">split into services</text><text x="384" y="232" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">years, if it comes</text><rect x="16" y="240" width="368" height="16" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/></svg>
```

And it explains the fourth part of this lesson's sentence. "What I learnt" is not a flourish of humility. It is proof that the person *went looking* for the feedback the work did not hand over by itself.

## Judgement can also stop growing, and the reason most often given is not age
If practice with feedback forms judgement, its absence should make judgement stall. Baltes and Diehl asked people who program about this. Of 205 people, 41.5% had seen performance decline over time, their own or a colleague's. The reason most often given was losing motivation, and what most often took motivation away was unchallenging work, tasks that had become routine [@baltes2018, p. 9].

The same survey asked who monitors their own work regularly. It was 38.7% of 204 people, and the commonest way was review by colleagues [@baltes2018, p. 8]. These are reports, and not measurements. Even so, they show that seeking feedback is a minority habit even among people willing to answer a survey about expertise.

Put that together with the hospital study and the idea of a kind environment. The question "how many years?" becomes three: **how many times, with what feedback, and when was the last one?** Someone with five years may answer them better than someone with twenty. The opposite can happen too, and that is why you ask.

## What belongs to the neighbouring lessons
[aula:arquetipos] separates level, role and authority for people who lead without managing. [aula:tradeoff] teaches you to compare options with criteria and weights; [aula:reversivel], to measure the cost of going back. [aula:star] gives the story its shape, and [aula:naosei], what to do when there is no answer. The subject here is a single one: **which behaviour, in a short conversation, reveals judgement, and how not to be fooled by it**.

# imagine
## What the seamstress has that your next decision may not
The story gets the main thing right. The seamstress does not show knowledge by reciting types of thread. She asks the question whose answer changes the cut, and says what is gained and what is lost: it costs less, and it will not stand the rain.

The analogy misleads in three ways, and each matters in an interview.

- **Her feedback is quick.** If the coat shrinks, the customer is back the following week. Before long she has seen dozens of wet fabrics. Someone who chooses a platform sees the result years later, if they are still at the company. The same time in a profession teaches different amounts.
- **The fabric does not react.** It shrinks today as it did ten years ago. A supplier changes its price when it notices that you depend on it. A team changes its mind. What was learnt can expire.
- **The question was short.** She asked one thing and cut. Had she asked twenty, the customer would have gone elsewhere. Asking is cheap up to a point, and the seamstress also shows seniority by stopping.

One scene is still missing. The story does not say what happened to the previous coat, the one that shrank. The question was probably born there. In an interview, tell that scene: it is the part the other person cannot guess.

# preveja
## We predict that we will recognise a senior person by listening
The question in this lesson had a sum behind it. The most dangerous prediction in an interview does not: "I know it when I see it".

Sam Khosravi and Amir Payberah tested something close to that. They gave programming, system design and code review tasks to 48 professionals from Sweden, the Netherlands, Rwanda and Uganda. Then they asked each person how they rated the competence of people from the other countries. The senior people from Rwanda performed comparably to the Europeans on much of the work, and in the security review they came close to the Swedes and ahead of the Dutch. The Europeans still gave their competence much lower marks [@khosravi2026, p. 1, 6-7].

There is a detail every interviewer should keep. In the programming exercise, 69% of the solutions from Rwanda used the direct, less efficient route. In the interviews, several people explained that they *knew* the better one and had not written it [@khosravi2026, p. 5]. Someone marking only the paper writes "does not know". One more question, "and if the list were huge?", would show something else.

The study is small, the sample was not drawn at random, and part of the data from Uganda was excluded over integrity problems [@khosravi2026, p. 6, 9]. It does not measure hiring. It shows that judgement about other people's competence can drift apart from measured performance.

## We predict that a confident voice means competence
Cameron Anderson and Gavin Kilduff watched groups solving tasks. People with more dominant personalities were rated as more competent by colleagues, by outside observers and by the research staff. That still held after allowing for their actual ability. The route was behaviour: they did more of the things that *look like* competence, and that predicted the rating [@anderson2009].

An interview is almost the ideal setting for that mistake: little time, little information and one person talking. "Ready-made service, of course, everyone uses one" sounds more confident than "it depends on the volume". In Zilda's case, the first was the wrong one for that day.

## We predict that a good decision ends well
Many people ask "and did it work?" and stop there. The answer colours the assessment of everything else. In a registered replication of a classic experiment, with 692 people, the same decision got higher marks when the outcome was good, and the effect was large. It happened even with people who said the outcome should *not* count [@aiyer2023].

In this lesson, the consequence is practical for both sides of the table. Whoever tells the story should say what they knew **before** the outcome. Whoever listens should ask about that before asking how it ended. [aula:star] shows the order of the story.

## We predict that more experience brings better self-assessment
Baltes and Diehl asked for the same mark twice. The first time, on a plain scale from "novice" to "expert". The second time, the scale came with a description of each step. The very experienced people *raised* their own mark after reading the descriptions; the less experienced stayed where they were. The effect is small, and the authors warn that they cannot know which mark was the right one [@baltes2018, p. 10].

Even with that caveat, there is a practice to take away. "From 0 to 10, how much do you know?" measures mostly what the person imagines the numbers mean. Describe the steps, or swap the question for a case.

::: exemplo A prediction to test on yourself
Write it now, before you go on: in how many months will your team need to review the last big decision it made? Note the number and the date. Most teams cannot answer, and that is already information. At the end of the lesson, a one-page sheet turns that answer into a habit.
:::

# rodar
## The same decision told by three people
Zilda decided. Six months later, the subject comes up in an interview, with the prompt "tell me about a choice between building and buying". Imagine three answers from three people in that room. The lines are fictional, and all three are honest.

**Ivo:** "We evaluated the options and kept our own, because it gave more control. It was a good decision, it is running to this day."

**Caetano:** "I argued for the ready-made service, but it depends on the context. Every choice has a cost. In our case, the team preferred to keep our own, because of the price."

**Zilda:** "At 50 thousand orders a month, our own cost 800 and the service 900. We kept our own. What we lost: Rosana went on looking after it on some weekends, and that did not fit in the 800. The sum turned at 100 thousand, so we set the review at 80. The volume came in at twice what I had predicted, and it passed 80 without anyone noticing. Since then I check every month, with a warning on the dashboard."

See what each answer lets the other person check.

| | Ivo | Caetano | Zilda |
|---|---|---|---|
| What was gained | "more control" | "the price" | £100 a month, at a stated volume |
| What was lost | nothing | "every choice has a cost" | weekends of a person with a name |
| When the choice changes | does not say | "depends on the context" | 100 thousand, with a review at 80 |
| What was learnt | nothing | nothing | the prediction was wrong, and the routine changed |
| What you could ask next | "what control?" | "depends on what?" | "why 80?" |

The last row helps most. An answer with judgement **opens better questions**. Ivo's forces the interviewer to dig. Caetano's uses the right words, "depends" and "cost", with nothing inside them. It is the most treacherous of the three, because to a tired listener it sounds like Zilda's.

Notice too that Zilda does not hide the bad part. She says she got the prediction wrong before anyone asks. And she says who paid the cost that was not on the sheet.

## Two minutes of follow-up questions
Here is the rest of the conversation with Zilda. The questions come from Iracema, who runs the interview at Cooperativa Aroeira, a fictional company. The notes on the right are what she wrote down.

| Line | What Iracema noted |
|---|---|
| **Iracema:** "Why 80 thousand, if it ties at 100?" | |
| **Zilda:** "Switching would take about four months, and we were growing by nearly 5 thousand a month. Twenty thousand of slack." | her own sum, with a rate and a deadline |
| **Iracema:** "And where did the 5 thousand come from?" | |
| **Zilda:** "From the previous six months. I assumed it would continue. That was what went wrong: sales signed a large chain, and I had not asked." | separates data from assumption; names the cause |
| **Iracema:** "Who thought you were wrong?" | |
| **Zilda:** "Caetano, from the start. He said nobody would watch the volume. He was right about that, because it passed 80 without anyone noticing." | credits the person who disagreed |
| **Iracema:** "So the condition did not work." | |
| **Zilda:** "The condition was right and had no owner. Now it has: I look on the 5th, and the dashboard warns at 80." | the learning became a mechanism |
| **Iracema:** "And if the company were ten times smaller?" | |
| **Zilda:** "At 5 thousand orders? I would not even do this sum. I would keep what exists and spend the time on something else." | rigour that fits the size of the decision |

The conversation got better where it got uncomfortable. When Iracema says "so the condition did not work", Zilda could have defended herself. She separates two things, the condition and the warning, and admits that the second was missing. That moment is not rehearsed word for word. It depends on having thought about the matter earlier, without an audience.

Notice the last answer too. Knowing when *not* to analyse is judgement. Someone who applies the same sheet to everything shows method, and little sense of size.

## The turning point is not the point at which to switch
Now the question an experienced person on the panel would ask: "why review at 80, if the sum turns at 100?". Zilda answered "to leave time". You can work out how much.

Call the volume $v$, in thousands of orders a month. Her own system costs $700 + 2v$, the service costs $900$, and the turning point is $v^* = 100$.

**First adjustment: the warning.** Switching systems takes $L$ months, and the volume grows by $g$ thousand a month. To be ready when the volume reaches the target, the team has to start at
$$ v_{\text{warning}} = v_{\text{target}} - g\,L. $$
With growth of 5 thousand a month and a 4-month switch, that gives $100 - 20 = 80$. Zilda's number was right *for that rate*. If the volume grows by 10 thousand a month, the right warning is 60, and 80 will already be late.

**Second adjustment: the cost of switching.** Changing is not free. There is migration, training, rework. Suppose it costs $K$ pounds, once, and the company's money costs $r$ a month.

::: teorema When to switch, if volume only grows
Suppose that the monthly cost of the company's own system rises without stopping over time, from a value below the service, that the service has a fixed price $S$, and that switching costs $K$ and cannot be undone. The moment that minimises the total cost, brought to today's value at the rate $r$, is the one at which the company's own starts to cost $S + rK$ a month.
:::

::: demonstracao
Let $p(t)$ be the monthly cost of the company's own system at time $t$. If the switch happens at $T$, the total cost from today on is
$$ C(T) = \int_0^T e^{-rt} p(t)\,dt + e^{-rT} K + \int_T^\infty e^{-rt} S\,dt. $$
The derivative with respect to $T$ is
$$ C'(T) = e^{-rT}\,\bigl(p(T) - rK - S\bigr). $$
The factor $e^{-rT}$ is positive. Since $p$ only grows, the part in brackets starts negative and turns positive exactly once, when $p(T) = S + rK$. Before that, waiting lowers the cost; after it, waiting raises it. So that point is the minimum.
:::

In words: while the company's own costs only a little more, putting off the switch saves the interest on $K$. Switch when the monthly difference pays that interest. In Zilda's case, $2(v - 100) = rK$, that is,
$$ v_{\text{target}} = 100 + \frac{rK}{2}. $$

The program combines the two adjustments. The switching cost and the interest of 1% a month are invented.

```python rodar
FIXED, PER_THOUSAND, SERVICE = 700, 2, 900


def tie():
    return (SERVICE - FIXED) / PER_THOUSAND


def worth_switching(switch_cost, monthly_rate=0.01):
    return tie() + switch_cost * monthly_rate / PER_THOUSAND


def warning(target, growth_per_month, months_to_switch):
    return target - growth_per_month * months_to_switch


print("tie:", tie())
for cost in [0, 3000, 6000]:
    target = worth_switching(cost)
    warnings = [warning(target, 5, m) for m in (2, 4, 6)]
    print(
        f"switch of {cost}: worth it at {target:.0f}; warn at",
        warnings,
    )
```

With a free switch, the target is 100 and the warning for 4 months is 80, as in the lesson. With a switch of £6,000, it is worth waiting until 130, and the warning rises to 110. **The 80 thousand is a good time to review, and not necessarily to switch.** The words agreed in the meeting were "look again", and they were the right ones.

```svg alt="Volume band from 40 to 160 thousand: up to 70, go to your own; from 70 to 130, stay where you are; above 130, go to the service. A marker at 80 says time to review" legenda="The middle band exists because switching costs money. The warning at 80 tells you to look, and not to change."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">thousand orders a month, switch costs 6,000</text><rect x="20" y="96" width="90" height="44" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><rect x="110" y="96" width="180" height="44" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="290" y="96" width="90" height="44" fill="#33300f" stroke="#facc15" stroke-width="2"/><text x="200" y="123" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">stay where you are</text><text x="20" y="196" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">← go to your own</text><text x="380" y="196" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">go to the service →</text><path d="M110 140V152" stroke="#6aaeff" stroke-width="2"/><text x="110" y="170" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">70</text><path d="M200 140V152" stroke="#e6edf3" stroke-width="2"/><text x="200" y="170" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">100</text><path d="M290 140V152" stroke="#facc15" stroke-width="2"/><text x="290" y="170" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">130</text><path d="M140 62V96" stroke="#f472b6" stroke-width="3"/><circle cx="140" cy="62" r="6" fill="#f472b6"/><text x="132" y="54" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">80: time to review</text><path d="M200 78V96M200 140V152" stroke="#e6edf3" stroke-width="2"/><text x="206" y="86" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">tie</text></svg>
```

The drawing shows one more consequence. Suppose going back from the service to the company's own also costs £6,000. By the same reasoning, it only pays to go back when the company's own is £60 cheaper, at 70 thousand orders. Between 70 and 130 thousand, **the best choice is to carry on with what you already have**, whichever it is. Two companies with the same volume and the same competence can both be right with opposite answers. An interviewer who accepts only one of them is measuring coincidence.

## How many results separate judgement from luck?
There is a mathematical reason not to judge Zilda for getting the volume right or wrong. Results take a long time to say anything.

Imagine two people who make bets of the kind "it will pass 100 thousand or it will not". One is right half the time, like someone tossing a coin. The other is right 70% of the time, which would be excellent judgement for that kind of question. How many bets does it take to tell them apart? The rule below calls someone "better than the coin" only when the number of hits would be rare for the coin: a chance of 5% at most.

| Bets with a known result | Hits required | Chance of recognising the person who is right 70% of the time |
|---|---|---|
| 10 | 9 | 15% |
| 20 | 15 | 42% |
| 30 | 20 | 73% |
| 50 | 32 | 86% |

With ten decisions, the excellent person goes unnoticed 85% of the time. And ten big decisions, with a known result, are more than many people have in a decade. **Three success stories do not prove judgement, and one story of failure does not disprove it.** That is why the conversation has to look at how the person decided.

The table also carries advice for anyone who wants to learn. Big decisions give little feedback. Small predictions give plenty: "how long will this task take?", "how many people will use it in the first month?". Written down with dates, they add up to fifty in a year. The bets in the table are treated as independent, which flatters the sum; in real life, several decisions in the same project are right or wrong together.

## What the sum does not know
The formula is clean because it left things out. Say them aloud, because saying them is half of the judgement.

- **Volume does not grow in a straight line.** Zilda's prediction was 60 thousand, and 120 came. Uncertain growth calls for a range. If the rate may lie between 2 and 10 thousand a month, the 4-month warning lies between 92 and 60. The question becomes which of the two mistakes hurts more. Warning too early costs a meeting. Warning late costs months of paying more, or a rushed switch.
- **The company may not last long enough.** The theorem assumes a long future. If the system will be shut down in two years, compare the saving over those months with $K$ and forget the interest.
- **Interest does not capture Rosana.** Her tiredness has no price on the sheet. If she leaves, the company's own no longer costs $700 + 2v$, because nobody else knows how to look after it.
- **The price of the service changes too.** The yellow line in the lesson's drawing is flat by assumption.

The value of being able to wait for more information is the subject of [aula:opcoes]. The full list of what goes into the cost is in [aula:tco].

In an interview, nobody expects the integral. What they expect is the sentence it justifies: "the tie is at 100 thousand; since switching costs money and takes time, I would start looking at 80 and would be in no hurry to switch before about 130". Three numbers, three reasons.

# linhas
## Line 1: the cost that only appears to someone who has done the caring
"A fixed £700, including the hours of care." The start of the sentence is accounting. The end is experience.

In the study by Li and colleagues, deciding well depended on knowing the context along several dimensions: the technology, the business, the tools, the people in the organisation [@li2015, p. 5]. Rosana's hours only reach the sheet if someone knows that Rosana exists. That is why "who looks after this today?" yields more than many technical questions. It brings a person, a timetable and a cost to the table.

In a story of your own, look for the equivalent. What cost did you see that the sheet did not show? Who was paying it? If the answer is "nobody", look a little longer.

## Lines 2 and 3: every straight line is an assumption
"£2 for every thousand orders" and "£900 for any volume" are two assumptions about the future. The first says that the cost always grows at the same pace. In practice, it climbs in steps: one more server, one more person. The second says that the supplier will not touch the price.

The signal of judgement here is not knowing the price. It is separating what was checked from what was assumed. "It is in the contract, until December" and "I am assuming" fit in the same sentence, and the second part does not weaken the first. [aula:tresmarcas] shows how to mark each one.

## Line 4: the right sum for the wrong day
"At 50 thousand orders, 800 against 900." There is no mistake in that line. It only answers a smaller question than the one that was asked. The company expects to grow, and the line speaks of today.

Many weak interview answers are like that: correct, with the wrong time frame. The repair is a short question people ask themselves before speaking: **"until when is this true?"**.

## Line 5: in a tie, something else decides
When the costs are equal, insisting on the sum is a waste of time. A practised person changes criterion and says so: "on cost, it is a tie; so I would look at who will take care of it and how hard it is to leave". The sentence shows that they know what the sum is for and where it stops.

## Imagining the opposite of what the dashboard shows
The five lines have something in common: anyone reading them with experience imagines a sixth, which is not written. "What if Rosana leaves?" "What if the price changes?"

Rafael Rodrigues, in a dissertation at PUCRS, interviewed 13 investment fund managers to reconstruct how they decided. One difference between experts and novices stood out: the experts could build scenarios contrary to what the indicators said. The novices had trouble imagining a financial context different from the one they were used to [@rodrigues2017, p. 73]. The experts explained that they had learnt not to depend too much on the numbers on the screen.

The study is qualitative and small, and the split between experts and novices came from the interviews themselves. It does not prove that the habit causes better results. It works as an exercise: before defending a choice, write down **one plausible situation in which it would be a mistake**. If you cannot imagine any, you probably do not know the choice well yet.

## Anatomy of the four-part sentence
The sentence in this lesson has four parts: what I gain, what I lose, when I change my mind, what I learnt. Each has a version that sounds good and says nothing. Use the table to revise your stories before a conversation.

| Part | Sounds good and says nothing | Can be checked | The question that separates them |
|---|---|---|---|
| Gain | "more flexible" | "changing a rule took 1 day; before, it was 9" | flexible to do what? |
| Loss | "every choice has a cost" | "we lost the night report for two weeks" | who missed it? |
| Condition | "depends on the context" | "above 100 thousand a month, I would switch" | what number would make you change? |
| Learning | "I learnt to plan better" | "I now review the volume on the 5th of every month" | what do you do today that you did not do then? |

Three remarks on the middle column.

**The loss needs someone in it.** "We lost performance" is abstract. "The search screen began to take three seconds, and the support team complained" shows that you went to see who was left with the cost.

**The condition has to be able to happen.** "If something better comes along" fits everything, always. A good condition can be checked by someone else, on a date, without you in the room.

**The learning has to change an action.** Tell it in four steps: the rule you used to follow, the fact that contradicted it, the new rule and **the next time you used it**. The fourth step is nearly always missing, and it is the one that shows the lesson stayed. [aula:historiaserro] works through the whole story.

## How many parts per answer?
All four, in every answer, turn into a formula, and formulas are tiring. Use the list for revision, and not as a script. A two-minute question usually has room for three parts. The fourth is left for the next question, which you can invite: "if you like, I can tell you what changed afterwards".

If the decision was not yours, say whose it was and what your part was. Speaking of someone else's choice as your own is the fastest way to lose the trust the four parts build.

## A way to measure judgement without knowing the right answer
There is a deeper problem. For many architecture decisions, nobody knows which one was right. So how do you assess the person deciding?

David Weiss and James Shanteau proposed looking at two things that can be observed without an answer key. An expert **tells apart** different cases and **treats alike** similar ones. Their index divides one by the other [@weiss2003].

$$ I = \frac{\text{how much the marks vary between different cases}}{\text{how much the marks vary on the same case, repeated}} $$

Imagine three people giving a risk mark, from 0 to 10, to four proposals. Without warning, the same proposals come back a month later. The numbers are invented.

```python rodar
from statistics import mean


def index(pairs):
    means = [mean(p) for p in pairs]
    overall = mean(means)
    between = 2 * sum((m - overall) ** 2 for m in means) / (len(pairs) - 1)
    within = sum((a - b) ** 2 / 2 for a, b in pairs) / len(pairs)
    return round(between / within, 1)


marks = {
    "Ana": [(2, 3), (5, 5), (8, 7), (9, 9)],
    "Beto": [(5, 2), (6, 8), (5, 7), (8, 4)],
    "Cida": [(5, 5), (5, 6), (5, 5), (6, 5)],
}
for person, pairs in marks.items():
    print(person, index(pairs))
```

Ana separates the proposals well and almost repeats her marks. Beto contradicts himself so much that the difference between two proposals disappears in the noise. Cida is the most interesting: she is very consistent and gives everything a 5. Her consistency helps nobody to decide.

The index has a limit that has to be stated with it. **A person can discriminate and repeat perfectly, and be wrong every time.** It tells you who is *not* showing expertise. It does not tell you who is right. The authors themselves speak of a partial definition [@weiss2003].

You can run this test on your own. Choose five old proposals, mark them, put the marks away, repeat in a month. [aula:decisao] tells what happened when software professionals estimated the same task twice without noticing: they disagreed with themselves a good deal.

## What the better forecasters wrote
Can we know which *words* go along with good judgement? A forecasting tournament offers a rare clue, because there the right answer turns up later.

Welton Chang and colleagues analysed forecasts of political and economic events made over four years. Training that lasted less than an hour improved accuracy by 6% to 11% over people without it, and practice helped too, on its own account [@chang2016, p. 509]. Judgement can be trained, at least for that kind of question.

They also classified the written justifications. Those comparing the case with **other similar cases** went with the smallest errors of all: 0.17 on the study's standardised scale, where lower is better. Those mentioning the need to look for information stood at 0.38, and those about updating the forecast, at 0.44. Comparing with similar cases was the only one of the ten principles linked, with statistical significance, to smaller errors [@chang2016, p. 515-516].

It is an association. Less difficult questions may attract more comparisons, and politics is not architecture. Even so, the hint fits any interview. Before defending a choice, say **which other cases it resembles and how they ended**: "of the three times I have seen a team keep its own system, two switched within two years". A sentence like that shows organised memory, and not only opinion.

## The follow-up questions, seen from both sides
A good panel is not satisfied with the first answer. These are the questions that usually separate people who lived it from people who memorised it, with the reason for each. The list is this lesson's.

1. **"What number would make you change your mind?"** Someone who only memorised "it depends" has no number.
2. **"Who disagreed, and what was that person's best argument?"** Someone who lived the discussion can defend the other side.
3. **"What did you know on that day?"** It separates the decision from the outcome.
4. **"And if it were ten times larger? And ten times smaller?"** It shows whether the person understands the reason or only the case.
5. **"What would you do differently today?"** Someone who answers "nothing" about an old story is saying they did not learn, or do not trust the panel.
6. **"When was the last time this happened?"** It brings in recent practice, the thing that made the difference in the hospital study.

If you are the one answering, train with all six. Take a story and answer every one aloud. Where you get stuck, the story is not ready yet, or the fact is not in your memory and has to be looked up.

If you are the one asking, put the same ones to everybody. The comparison only holds that way, and [aula:contratar] explains why.

## What changes between mid-level, senior and principal
The same question gets good answers of different sizes. The table follows the idea of growing responsibility in the public frameworks [@sfia2024; @ddat2026]. The examples are this lesson's.

| | Mid-level | Senior | Principal |
|---|---|---|---|
| The problem arrives | described | half described | as a discomfort |
| The choice is between | two solutions given | solutions the person found | solving, postponing or not doing it |
| The cost counted | to the person's own team | to neighbouring teams | to the company, for years |
| The condition for change | "if it gets slow" | "above 100 thousand" | "above 100 thousand, or if we lose the person who looks after it" |
| The learning | changed how I work | changed how the team works | changed how the company decides this |

In Brazil, Nádya Muzulon studied something close to this in engineering. The thesis heard 392 professionals and 20 company representatives. In the eyes of employers, cognitive and personal competences weigh most at junior level; at the middle level, social ones come in strongly; from senior people, accumulated experience is expected in every dimension studied [@muzulon2025]. These are perceptions and self-assessments, and not a measure of performance.

Do not try to sound one level up. A mid-level answer, exact and honest, is worth more than a principal one with no facts in it. And if the vacancy is staff or principal, [aula:arquetipos] helps you find out *which* work is going by that name.

# quebre
## Talking like someone who knows is a real skill, and a different one
Zilda went wrong by forgetting a cost. Interviews have a similar failing: forgetting what they cannot measure.

The sociology of science separates two kinds of expertise. **Contributory** expertise belongs to those who do the work. **Interactional** expertise belongs to those who have lived with the group so long that they master its language, without being able to do the work [@arsal2021]. The second is not fraud. A good science journalist has it. So does a good product manager. It lets different groups work together.

The problem is with the instrument. **A conversation measures interactional expertise.** Someone who spent years beside the people deciding can tell decisions fluently. Someone who decided and speaks little may seem less. The four-part sentence does not solve this alone, because it is language too.

Larson reaches the same point through practice: very experienced people grow diplomatic, and hearing about the work is never as useful as seeing the work [@larson2020, chapter "Designing a Staff-plus interview loop"]. Three ways to see it:

- ask the person to **use** the reasoning on a new case, with numbers that change halfway;
- look at a **record** from the time: a document, a proposal, a review, always without confidential data;
- let them **ask questions** about a system of yours and watch which ones they choose.

If you are the one being interviewed, you can offer it: "may I do this sum here with you?". The offer is already a better signal than the sentence.

## When everybody learns the phrase
A course like this one teaches people to say "what I gain, what I lose, when I change my mind". What happens to the signal when the phrase spreads?

Use the ratio $R$ from the first part, with invented numbers. Before any training, 80% of the people who decide well state a condition for change, and so do 20% of those who decide badly. $R = 0.80 / 0.20 = 4$. If half the applicants decide well, hearing the phrase takes the chance from 50% to 80%.

After a year of videos teaching the phrase, 95% of the first group and 85% of the second say it. Now $R \approx 1.12$, and the chance goes from 50% to 53%. The phrase is still handsome. It tells you almost nothing.

```svg alt="Before: 80% of those who decide well and 20% of those who decide badly say the phrase, ratio 4. After: 95% and 85%, ratio 1.1" legenda="Compare the two bars in each group. When they are almost equal, hearing the phrase stops telling you anything. Numbers invented for the lesson."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="400">who says the phrase</text><text x="16" y="54" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">before it is fashionable</text><text x="384" y="54" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">ratio 4</text><text x="16" y="82" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">decides well</text><rect x="124" y="68" width="168" height="19" rx="4" fill="#34d399"/><text x="299.0" y="83" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">80%</text><text x="16" y="112" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">decides badly</text><rect x="124" y="98" width="42" height="19" rx="4" fill="#fb8b8b"/><text x="173.0" y="113" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">20%</text><text x="16" y="154" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">after it is fashionable</text><text x="384" y="154" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">ratio 1.1</text><text x="16" y="182" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">decides well</text><rect x="124" y="168" width="200" height="19" rx="4" fill="#34d399"/><text x="330.5" y="183" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">95%</text><text x="16" y="212" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="400">decides badly</text><rect x="124" y="198" width="178" height="19" rx="4" fill="#fb8b8b"/><text x="309.5" y="213" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">85%</text></svg>
```

What keeps a signal valuable is that it **costs more to those who lack the quality**. Memorising "above a certain volume, I would switch" costs little. Answering "what volume, and why?" requires having thought. That is why the follow-up questions are worth more than the first answer, and why this lesson spends more time on the sum than on the phrase.

A retrospective survey suggests that the preparation game has grown. With 911 responses from software communities, Vitalii Romaniuk reconstructed how people remember four eras, from 2005 to 2026, and found a history of interviews with more stages and more burden. He describes technical hiring as a skill of its own [@romaniuk2026, p. 1]. It is a text by a single author, without peer review, with people who volunteered and answered from memory.

## What looks like seniority and is something else
Some traits pass for judgement with no relation to it. They are worth naming, because they enter the mark without anyone noticing.

**Age, in both directions.** Baltes, Park and Serebrenik analysed 24 popular articles about older people who program. The commonest definition of "old" was 40 or over, and the second, 30 or over [@baltes2020, p. 5]. Among the advice they found was hiding the signs of age in the CV. It is a profession that asks for twenty years of experience and finds those who have them odd.

**Gender, added to age.** Sterre van Breukelen and colleagues interviewed 14 people, mostly veteran women in software development. One, with a director's post and senior level, said she still met people who explained technical concepts on the assumption that she would not understand [@breukelen2023, p. 5]. In some companies it was the opposite: their experience was recognised as having particular value [@breukelen2023, p. 1].

**Origin.** This is the finding by Khosravi and Payberah, seen in "Predict". The mark given to a country did not follow the measured performance of its people.

**Resemblance to the panel.** Larson describes the process that looks for "someone like us": the feeling that the person would already be part of the team. It rests more on how they show confidence than on what they can do [@larson2020, chapter "Designing a Staff-plus interview loop"].

The antidote is the same in all four cases: decide beforehand which behaviours count, ask the same questions, write down what was said and only then give the mark. "Has a senior presence" is not a note. "Gave a number for changing their mind and explained the sum" is.

## People who were never allowed to decide do not have the story either
There is a quieter bias. The four-part story requires having decided, having stayed to see the outcome and having had permission to correct it. Those three things are unevenly shared out. Someone who worked as a contractor, left before the outcome or saw another person sign their idea arrives with fewer complete stories, and not with less judgement. This is an inference of the lesson. We did not find in this search a study that measured it in interviews.

If that is your case, there are two honest ways out. Tell a decision that is **small and yours**: the order of tasks, what to test first, when to call for help. The four parts fit in it. Or use someone else's decision and say so clearly: "I did not decide, I was there. With what I knew, I would have set a review, and I can explain why".

If you are running the conversation, ask: "was this decision yours? If not, what would you have done?". It costs twenty seconds and recovers good people.

## When "you are senior" becomes a bill for someone else to pay
The word is also used to push work around. "You are senior, sort it out" moves a problem of organisation onto one person. In this lesson's case, Rosana looks after the system on some weekends. Zilda's decision saves the company £100 a month. Part of that saving comes out of somebody's rest.

A senior decision makes that visible at the table where it is taken. Three questions help: does the extra work have an end date? Is it paid or compensated? Did the person doing it agree, being able to refuse? If the answer to any is "I do not know", the sum is not finished. The rules on working hours and on-call duty in Brazil have a law of their own, which changed in 2026: [aula:sustentavel] explains.

It applies to you as well. In an interview, stories of sleepless nights spent saving a project impress people. An attentive panel asks what was done so that it would not happen again. If the answer is "nothing, it worked out", what they heard was effort, and not judgement.

## A condition nobody wrote down: England, in 2020
Zilda's case is small. The same mistake, on the scale of a country, has a date.

Between the end of September and the beginning of October 2020, **15,841 positive COVID-19 cases** failed to reach the English system that alerted contacts. That was about 20% of the cases in those days. The cause: the data travelled through spreadsheets, and one of them reached its row limit. Whatever went past the limit was cut off. An estimated 48 thousand recent contacts were not alerted in time [@fetzer2021].

A spreadsheet for moving that data may have been a reasonable choice when cases were few. The row limit is a **condition of validity** like Zilda's: the choice works up to a volume, known in advance to whoever made the program. From what the study reports, the failure came to light when the cases were already missing, and not through a warning before the limit.

Thiemo Fetzer and Thomas Graeber used the accident as a natural experiment, since some areas were hit much harder than others by chance. Their conservative estimate: tracing contacts on time was associated with 63% fewer new infections and 66% fewer deaths linked to those cases, over the following six weeks, relative to the cases that were missed [@fetzer2021].

What we do **not** know matters. The article measures the consequences, and not the decision. It does not say who knew about the limit, nor whether anyone gave warning. It is tempting to write a lesson here about careless people. The lesson the case supports is smaller and more useful: a known limit has to become an alarm, because remembering is not a mechanism.

## A condition that was written down, and later expired: Discord
Discord told its own decision in writing, in two parts, six years apart.

The first version of the service, from 2015, kept everything in a single MongoDB replica set. The 2017 text says this was deliberate, in order to build quickly, and that everything was planned for a painless change later. In November 2015, at **100 million messages**, the data and the index no longer fitted in memory, and response times became unpredictable. The team migrated to Cassandra [@discord2017].

It is almost this lesson's sentence: we gained speed, we lost scale, we switch when memory runs out. The switch began when the signs were already showing. A warning at 80 would have come earlier.

The second part is the more instructive. In 2017 there were 12 machines. At the start of 2022 there were 177, with trillions of messages, frequent on-call alerts and unpredictable response times once again. The team switched again [@discord2023]. The 2017 decision was not wrong. **It had an expiry date too.**

Both stories were told by the company itself, which gains by looking competent. The options that lost and the people who disagreed are missing. Even so, it is a good model of how to tell a choice without pretending it would last for ever.

There is a Brazilian example of the same kind, with the warning given in advance: the numbering of the CNPJ, the company registration number, was going to run short, and the format changed on an announced date. [aula:decisao] tells the case and what it cost everyone who had assumed it would always be digits.

## "It depends" can also be a hiding place
Too much of the signal is a defect. Some people answer everything with conditions and never choose. The listener does not know what they would do on Monday.

Three tests separate care from escape.

- **Is there a choice for today?** "Today, our own. I would review at 80." Without the first sentence, the second is postponement.
- **Are the conditions few?** Two or three that would change the choice. A list of ten says the person does not know which one matters.
- **Does the rigour fit the size?** A decision that can be undone in an afternoon does not need a scheduled review. [aula:reversivel] helps you measure.

Sonnentag's study returns here: the moderate performers spent more time analysing requirements and spoke more about things unrelated to the task [@sonnentag1998]. Analysis alone is not a signal of seniority.

## If the machine does the junior work, where does the next senior person come from?
The path that forms judgement is changing, and the signals change with it.

Sumin Yu and Taesup Moon interviewed 14 people in South Korea, eight at the start of their careers and six seniors. The pattern they describe is *absorption*: entry-level tasks are now done by seniors with the help of AI. Beginners lose the productive struggle with the problem, through which expertise used to form [@yu2026, p. 1]. One of the seniors defined the level by knowing how work should *not* be done, and regretted that younger people no longer saw the bad examples [@yu2026, p. 6]. These are few interviews, from the authors' own network, in one country.

Dana Feng, Bhada Yun and April Wang followed 20 professionals in three phases. The experienced ones kept control by delegating in detail; the beginners swung between trusting too much and avoiding the tool [@feng2026, p. 1].

On the machines' side, one group put together 100 senior-level tasks, with deliberately incomplete instructions. The best system got the behaviour right about 61% of the time, and only 35% when code quality counted as well. The revealing detail: given extra guidance on *how to investigate or design*, the systems rose 24.6 points in correctness and 2.3 in quality [@ehrenberg2026, p. 1, 8]. A large part of the difficulty lay in **deciding what the request did not say**. That is a good description of senior work. The text is from December 2026 and deals with tools that change every month; the scoreboard will age before the idea does.

For an interview, two pieces of advice. Tell how you *checked* something a tool produced, because that shows judgement. And if you train people, deliberately keep some hard problems for those who are starting out. [aula:usoia] covers declaring that use.

# agora
## A decision sheet that fits on half a page
The habit behind the fourth part of the sentence is writing before you know the outcome. This is Zilda's sheet, filled in on the day of the decision. The case is fictional.

| Field | What she wrote |
|---|---|
| Decision and date | Keep our own order system. 3 March. |
| Who decided, who disagreed | Zilda. Caetano preferred the service, for its predictability. |
| What we gained | £100 a month, at 50 thousand orders. |
| What we lost, and who pays | Some of Rosana's weekends. |
| What I assumed without checking | Growth of 5 thousand a month; service price unchanged. |
| What would change my mind | 100 thousand orders, or Rosana leaving. |
| Warning | 80 thousand orders. Who looks: Zilda, on the 5th of each month. |
| Bet | 60 thousand orders in September. Confidence: 70%. |
| In September | *120 thousand. I was wrong by 100%. I now look at the volume every month and ask the sales team before predicting.* |

Three fields do the heavy work. **What I assumed** says where to look when it goes wrong. **Warning** has a person and a day, and not an intention. **Bet** is small, has a date and gives feedback, which is what big decisions deny.

The last row is written months later, without erasing the ones above. If the sheet is corrected, it stops teaching. [aula:corrigirfonte] shows how to record a change without losing what came before.

## A plan for the week before the interview
1. **Choose three decisions of yours.** One that worked, one that went wrong, one still open. The open one shows how you think when you do not know the ending.
2. **Fill in the sheet for each**, with what you remember. Put a question mark beside anything you are unsure of. [aula:fichahistoria] helps you separate what may and may not be said.
3. **Find the number in each condition.** If there is no number, write the event that would make you change.
4. **Answer the six follow-up questions** aloud, to someone who does not know the case.
5. **Cut.** Keep the two-minute version. Save the rest for when they ask.

If you have fewer than three decisions of your own, see the two honest ways out in "Break it on purpose".

## If you are the one asking: a marking sheet
Agree the sheet before the first conversation and use the same one with everybody. The descriptions are this lesson's and need adjusting to the vacancy.

| Part | 0 | 1 | 2 |
|---|---|---|---|
| Gain and loss | only the gain | mentions a loss in general | says who felt the loss and how much |
| Condition | none, or "it depends" | a vague event | a number or fact someone else could check |
| Decision and outcome | tells only the ending | mixes what they knew with what they found out later | separates the two without help |
| Learning | a general phrase | an intention | a change of practice, with the next time |
| New case | repeats the old story | adapts with help | changes the choice when the number changes, and explains |

Four precautions are worth more than the sheet.

- **Write what the person said before giving the number.** A mark without a quotation is an impression.
- **Give every zero a second chance.** Ask in another way. The zero may belong to your question.
- **Note the manner of speaking separately.** If it weighed, you will have somewhere to see it.
- **Do not add everything up without thinking.** A zero in "new case" is more worrying for a post that decides alone than for one with daily support.

The sheet has not been validated. It organises the conversation and leaves a trail, which is what allows you to correct it later. [aula:contratar] shows the whole process, and [aula:viesavaliar] the commonest mistakes of those who give the marks.

## When not to use this
- On a question of fact: "which port does the service use?" asks for the port.
- In an emergency. Act, and record afterwards.
- When the decision was someone else's and you may not talk about it.
- As a ruler for judging colleagues in a corridor conversation. The four parts were designed for people who had time to prepare.

## Exercises
::: exercicio 1. Which of the four questions?
An advert asks for a "senior with 7 years, who has already been a tech lead, to run the migration alone and make good decisions". Say which of the four questions (time, title, quality, responsibility) each piece answers, and which of them an interview can check best.
:::

::: solucao
"7 years" is time, and in Brazil it exceeds the limit in article 442-A of the CLT. "Has already been a tech lead" is title. "Run alone" is responsibility. "Good decisions" is quality. An interview checks responsibility well, with questions about what the person did unsupervised, and part of quality, with a new case. Time and title are checked on paper and tell you less. A rewrite: "you will lead the migration with autonomy; in the conversation, we will work through a similar case".
:::

::: exercicio 2. Redo the turning-point sum
Another company's own system costs a fixed £1,200 and £3 for every thousand orders. The service costs £1,800. The volume is 120 thousand and grows by 8 thousand a month. The switch takes 5 months and costs £9,000, with interest of 1% a month. Work out the tie, the volume at which it is worth switching, the volume for the warning and in how many months it arrives.
:::

::: solucao
Tie: $(1800 - 1200) / 3 = 200$ thousand. Target with the switching cost: $200 + 0.01 \times 9000 / 3 = 230$ thousand. Warning: $230 - 8 \times 5 = 190$ thousand. There are $70$ thousand to go, or $70 / 8 = 8.75$ months. A good spoken answer: "the tie is 200 thousand; since the switch costs money and takes time, I would decide by about 190, nearly nine months from now, and I would watch the rate every month, because the rate sets the date".
:::

::: exercicio 3. What is the phrase worth?
In one process, 70% of people who decide well and 35% of those who decide badly mention a condition for change. Half the applicants decide well. (a) You heard the condition: what is the chance that the person decides well? (b) You then ask "why that number?". Among those who mentioned the condition, 80% of the good and 20% of the bad explain. The person explained. And now?
:::

::: solucao
(a) $0.35 / (0.35 + 0.175) = 0.667$: 67%. (b) The ratio for this question is $0.8 / 0.2 = 4$. The odds go from $2$ to $1$ up to $8$ to $1$, or $8/9 = 89\%$. The second question multiplies the odds by 4, and the first by 2. Both sums assume the given numbers, which nobody has measured for your process. The exercise shows where the time is best spent: on the follow-up question.
:::

::: exercicio 4. Kind or wicked?
For each task, say whether the learning environment is kind or wicked and propose **one** change that would make it kinder: (a) hiring people; (b) fixing slow queries; (c) estimating deadlines; (d) choosing a database for five years.
:::

::: solucao
(a) Wicked: you only see the results of those who joined, never of those who were turned down, and the feedback is slow. Change: write down each interviewer's prediction and check it in a year. (b) Kind: feedback in minutes, same situation. (c) Wicked in most teams, because the deadline is renegotiated and the original estimate vanishes. Change: keep the first estimate and compare. (d) Wicked: one case every five years, without seeing the road not taken. Change: split it into short bets, such as "the volume passes X in six months", and study cases from other companies. A good answer to (d) admits that the change helps little.
:::

::: exercicio 5. Prove the band where you stay put
The company's own system and the service have constant monthly costs, with a difference $d$ in favour of the one you are *not* using. Switching costs $K$, once, and the monthly interest is $r$. Show that switching pays if, and only if, $d > rK$. Then work out the band of volume in which you stay put in Zilda's case, with $K = 6000$ in both directions and $r = 1\%$.
:::

::: solucao
Switching today saves $d$ a month, for ever. Today's value of that saving, in continuous time, is $\int_0^\infty d\,e^{-rt}\,dt = d/r$. It pays when $d/r > K$, or $d > rK$. If $d \le rK$, the switch gains nothing. Here, $rK = 60$. The difference is $2\lvert v - 100 \rvert$. It does not exceed 60 when $\lvert v - 100 \rvert \le 30$: from 70 to 130 thousand orders. Inside the band, the right answer depends on where you already are, and not only on the volume.
:::

## Qualifying exercise: two candidates and one vacancy
::: exercicio 6. Who showed more judgement?
Livraria Jurema, a fictional bookseller, is looking for a senior person to look after the search on its site. The notes from two interviews, with the same questions:

**Marta**, 14 years of career, principal title. She told of replacing a search engine. "We evaluated four options with a criteria matrix. It became 40% faster. There is always a cost, of course." Asked what number would change her mind: "it depends a lot on the business context". Asked who disagreed: "the team was aligned". She spoke clearly and confidently. The panel wrote "principal presence".

**Dalva**, 5 years of career, mid-level title. She told of changing one search field. "I did not decide the tool, I decided the order of the fields. Clicks on books went up and on magazines went down, which I had not looked at. The magazine editor complained within a week. I put half of it back, and today I check all four sections before publishing." Asked about ten times the volume: "I do not know. I would measure the indexing time first". She spoke softly and stopped twice to think. The panel wrote "lacked strategic vision".

The post involves deciding alone, with three teams, on a service that brings in 30% of revenue. Say what the notes support, what they do not support and what you would do before deciding. Write up to a page.
:::

::: solucao
**What the notes support.** Dalva showed all four parts in a small decision: gain, a loss with someone who felt it, a step back, a new habit. She also showed a limit stated clearly and a first step. Marta showed method and a result, with no concrete loss, no number for change and no disagreement.

**What they do not support.** That Marta decides badly: vague answers can come from confidentiality, from haste or from a poor question. That Dalva can handle three teams: nobody asked. "Principal presence" and "lacked strategic vision" describe no behaviour at all. Length of career, given what the research shows, does little to break the tie.

**One defensible answer: another short conversation with both, on the same new case.** For example, search doubles in cost and one team wants to leave the shared service. Watch what they ask, what condition they propose and what they do when a number changes halfway.

**Another defensible answer: decide now, with support agreed.** If the post cannot wait, choosing Dalva requires saying who supports her in the first months and which decisions she takes alone. Choosing Marta requires recording the doubt and asking her referees about a decision she revised.

**Marking criteria (12 points).** Separates behaviour from impression in the notes (3). Does not treat the absence of a signal as proof of inability, in either case (2). Recognises that Dalva's story is smaller than the post and says what remains to be checked (2). Uses time and title with the weight the research allows (1). Proposes the same next step for both (2). Points out the risk that manner of speaking weighed (1). Says what would change their mind (1). Points are lost by anyone who picks one of them as if the notes were enough.
:::

## A research project that fits in a semester
**Question.** Is a condition for change with a number, stated in an interview, linked to deciding better on a new case?

**Method.** Invite 40 people who work with software. Each tells a decision, following a fixed script, and then solves a written case in which the information arrives in three stages. Two trained people mark the four parts in the story. Two others, who have not heard the story, assess the case: did the person change their mind when the new data called for it? Did they hold firm when it did not?

**Data.** Agreement between assessors, and the association between the number of checkable parts and the mark on the case, with an interval. With 40 people, only a strong association, above about 0.45, would show up reliably. Say so before you start.

**Threats.** Fluent speakers may do better on both tasks; measure fluency separately. The written case is a game, without consequences. Volunteers differ from people looking for a job. Ask for consent, store what was said without names and delete the recordings on the agreed date.

# lembrar
## What is firm, what is argued over and what is this lesson's
**Firm.** Years of experience, counted alone, predict little about performance in a new job [@vaniddekinge2019]. A feeling of certainty is not proof of being right [@kahneman2009]. Knowing the outcome changes the mark given to the decision [@aiyer2023]. Switching only pays when the difference covers the cost of the switch: that is arithmetic.

**Argued over.** How much experience helps when it is measured by task, and not by year. Whether the decline seen in medicine comes from age, from dwindling practice or from the era of training. What happens to beginners' development in teams that use AI.

**This lesson's.** The definition of a signal, the four-part sentence, the six follow-up questions, the sheets and the table of levels. They are tools put together from the research cited. As far as this search reached, nobody has tested whether the four-part sentence improves hiring.

## The underlying debate: does expertise live in the person or in the place?
::: debate Measure the person or measure the encounter
On one side, the tradition that looks for expertise **in the person**: telling cases apart, being consistent, accumulating patterns. Weiss and Shanteau measure it that way, and so does nearly every interview. On the other, the idea that judgement depends on the **environment**. Kahneman and Klein require a predictable place with a chance to learn; Hogarth and colleagues classify the place before the person.

The difference is practical. If expertise lives in the person, hire the best and they will be good here. If it depends on the place, the same person can be excellent in a company that measures results and ordinary in another that hides them. In the system design task of the study by Khosravi and Payberah, people in Sweden improved with experience, and those in the Netherlands showed almost no difference between beginners and seniors. The authors attribute it to knowledge being shared within teams [@khosravi2026, p. 5-6]. It is a small sign that the place produces judgement too.

Van Iddekinge's low number for experience brought from outside fits the second idea, without proving it.

A position that reconciles the two, and it is this lesson's: hire for the habit of seeking feedback, because it travels, and look after the place so that feedback exists.
:::

## Open questions
::: aberto Three questions and how to investigate them
- **Which interview behaviour predicts good decisions in architecture?** The studies cited deal with general performance or short tasks. A possible method: record predictions made by people who were hired and compare them, two years later, with their interview marks. Threat: you only observe those who were hired.
- **Does judgement survive a change of company?** Method: follow the same people before and after the move, with small, dated predictions. Threat: the tasks change along with it.
- **Can judgement be formed without entry-level tasks?** Yu and Moon describe the loss through interviews. What is missing is comparing teams that reserve problems for beginners with teams that do not. Threat: those who reserve them already care more about training.
:::

## What would make this lesson change its advice
- A meta-analysis showing that years on the *same task*, brought from outside, predict performance well. The advice to put time in second place would fall.
- An experiment in which asking for the four parts made the choice worse, by favouring fluent speakers.
- Evidence that conditions with numbers lead people to review too early and spend more than they save.

## For Monday
1. Take your team's most expensive decision and write what would change your minds. Put a name and a day on it.
2. Replace one requirement in years, in a vacancy or a promotion criterion, with a behaviour that can be checked.
3. Make a small bet, with a date and a confidence. Check it. Repeat the following week.
4. Give someone who is starting out a properly hard problem, with time to get it wrong.

## Phrases to take with you
- "Today I would do X. I would change if Y went above Z."
- "The people who paid for that choice were the support team."
- "I did not decide that. I was there, and would have done one thing differently."
- "I got the prediction wrong by 100%. What changed was the routine, and not only my opinion."
- For interviewers: "what did you know on that day?".
