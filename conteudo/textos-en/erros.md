# ideia
## A weak answer is almost never a wrong answer
Vicente's first answer contains no lie. Kafka stores messages. Kubernetes looks after programs on several machines. All of that can grow. Even so, Lurdes can do nothing with what she heard. The problem lives in the distance between what was said and what someone would need to know in order to decide.

::: definicao Mistake in an interview answer, in this lesson
The difference between what the listener needs in order to judge a decision and what the answer gave them. The difference may come from something false, from something missing, or from something that was said and did not arrive.
:::

The definition belongs to this lesson, and what it buys is a separation of three defects that ask for three repairs.

| Defect | At Teatro Aurora | Who notices | Repair |
|---|---|---|---|
| **False** | "It is 45 GB a day", when it is 389 | Whoever redoes the sum | Replace the number and say what changes |
| **Absent** | Nobody mentioned the day the queue fills | Whoever has a list, or has lived through it | Add a sentence |
| **Not received** | "My design has resilience" | Whoever asks the other person to repeat it | Say it again, with what happens |

```svg alt="Three bands: false, with a cross, asks for a replacement; absent, with a dashed circle, asks for an addition; not received, with an arrow stopped by a wall, asks to be said again" legenda="Look at the symbol in each band, then at the verb on the right. The second defect is the hardest to notice, because there is nothing to point at."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="12" y="12" width="376" height="70" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 33l28 28M62 33l-28 28" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><text x="84" y="41" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">False</text><text x="84" y="66" font-size="15" text-anchor="start" fill="#e6edf3">45 GB, and it was 389</text><text x="376" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">replace</text><rect x="12" y="92" width="376" height="70" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><circle cx="48" cy="127" r="17" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="6 6"/><text x="84" y="121" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Absent</text><text x="84" y="146" font-size="15" text-anchor="start" fill="#e6edf3">what if the queue fills?</text><text x="376" y="121" font-size="15" text-anchor="end" fill="#a9b7c6">add</text><rect x="12" y="172" width="376" height="70" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><path d="M30 207H46M56 207H60" stroke="#6aaeff" stroke-width="4"/><path d="M52 190V224" stroke="#a9b7c6" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M28 207H48"/></circle><text x="84" y="201" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Not received</text><text x="84" y="226" font-size="15" text-anchor="start" fill="#e6edf3">“it has resilience”</text><text x="376" y="201" font-size="15" text-anchor="end" fill="#a9b7c6">say it again</text></svg>
```

Most interview advice deals with the first defect: study more, memorise the numbers. Vicente did not need that. Ten minutes of practice changed the answer without teaching any technology, because his defects were of the second and third kinds.

The word "mistake" also has another meaning at this level of the course. Telling the story of a mistake you made at work belongs to [aula:historiaserro]. Here the mistake is in the answer itself, and you still have time to repair it.

## What is missing makes no noise, for the speaker or for the listener
A wrong number can be challenged. An absence gives the hand nothing to hold. Hunter Gehlbach, Carly Robinson and Angus Fletcher showed this with 1,261 adults in the United States. They all read about a school threatened by a lack of water and decided whether it should merge with another. One group read the arguments on both sides. The others read only half, nearly all of it in favour of one way out, and **nobody was told** that the other part was missing [@gehlbach2024].

Those who read half thought that they had enough information. They also declared **more** confidence in the decision than those who had read everything: 71 against 65, on a scale from 0 to 100 [@gehlbach2024]. The effect is small, the case is invented and people answered online. The direction is what matters: the gap did not reduce certainty.

Take that into the practice room, with the caveat that this step belongs to the lesson. Vicente came out of the first answer satisfied because **he** had the other half in his head. An assessor without a list might have come out satisfied too, because she would not know what she had not heard. Lurdes's list gives the absence a body. It turns "something was missing" into "what happens when the queue fills was missing".

There is a second reason why silence slips by. Carl Martin Allwood asked 16 people to think out loud while they solved two statistics problems, and followed how they found their own errors. Most errors, 78%, ended up inside a stretch of the solution that made the person stop and evaluate. Among the errors that **nobody noticed**, only a third had triggered such a stop [@allwood1984]. The error that escapes is usually the one that does not bother you. A missing sentence bothers you even less than an odd sum.

## Where the four signals come from
The first pass gave four signals: assumption, number with a unit, failure and rejection. They did not come from research that measured which answers get people hired. We did not find that study. The list is a choice of this lesson, and each item rests on an argument that you can dispute.

**The assumption** exists because the question is not enough. Someone who hears "50 a second" without the "assuming" does not know whether the number belongs to the theatre or to you. The word says who answers for it. It also leaves the door open. Rahul Mohanani, Burak Turhan and Paul Ralph gave the same wish list to 42 and then to 34 participants. For some, it arrived under the name "requirements". For others, "ideas". Those who received "requirements" created solutions that were less original and more practical [@mohanani2021]. The label changed what people felt free to touch. Calling an assumption an assumption keeps the conversation free to change the number.

**The number with a unit** exists because "scale" is not a property of a system on its own. Martin Kleppmann makes the argument in a page: saying that something is or is not scalable, without saying which load grows and how, means nothing. The useful question is what options exist if the system grows in a particular way [@kleppmann2017, p. 10-11].

**The failure** exists because that is where systems break in practice. Ding Yuan's group studied 198 real failures, sampled at random from the serious ones, in five widely used distributed systems. Forty-eight were catastrophic, meaning that they hit all users or most of them. In 92% of those, the damage came from **handling badly a problem that was not fatal** and that the program itself had reported [@yuan2014, p. 250]. The bad day started small, and nobody had thought about the next step. That is exactly the sentence that Vicente did not say.

**The rejection** exists because only a discarded alternative shows that there was a choice. Mark Richards and Neal Ford tell how they arrived at the second law in their book, the one that puts the why above the how. In their training sessions, they kept the drawings that the groups made. Rereading them later, they had the how, and the reason for each decision had been lost [@richardsford2020, p. 19]. A listener who hears only the design is in the same position.

| Signal | Question it closes | If it is missing, the listener thinks |
|---|---|---|
| Assumption | Where did this come from? | "Does she know that she made it up?" |
| Number with a unit | How much? | "Does it work for ten or for ten thousand?" |
| Failure | What if it goes down? | "Only thought about the good day" |
| Rejection | Why not the other one? | "This is the only one she knows" |

There are four because four fit in the memory of someone who is nervous. Cost, security and data protection were left out, and in some cases they are worth more than any of the four. The lessons [aula:custo60] and [aula:regula60] deal with them.

## Starting with the product name is starting with the surface
Why do so many capable people open with a list of products? A classic study in physics helps to think about it. Michelene Chi, Paul Feltovich and Robert Glaser asked experts and novices to sort problems into groups. Novices grouped them by the objects visible in the statement. Experts grouped them by the principle that solved each one [@chi1981].

The bridge to interviews is ours. "Kafka" is the visible object. "Keeping requests while whoever processes them is down" is the principle. Two people may have the same knowledge and show different layers of it, and an assessor sees only the layer on show. Vicente has worked with queues for years and spoke like a novice. Opening with the product does not prove a lack of experience, and it does make the experience invisible.

There is also a practical and honest reason. The product name is short, safe and proves contact with the tool. The principle means choosing words on the spot. So the repair is not to ban names. It is to change the order: need first, name afterwards.

## Four pushes that produce weak answers
A weak answer has causes, and several are known outside interviews. Rahul Mohanani and colleagues mapped 65 articles on biases in software engineering and found 37 biases studied. The three most frequent were anchoring (26 articles), confirmation (23) and overconfidence (16) [@mohanani2020, p. 5 of the manuscript]. The count says what has been **researched** most, and not what happens most. Even so, those three, and a fourth, turn up in an interview. The link with each kind of remark belongs to this lesson.

- **Anchoring.** The first number spoken pulls the ones that follow. Someone who started with 45 GB chooses the rest of the design for 45 GB, and the correction reaches only the number.
- **Confirmation.** After proposing the queue, you look for reasons for the queue. The phrase "I rejected" forces you to look for a reason against.
- **Overconfidence.** The sentence comes out polished, and polish passes for proof.
- **Fixation.** Whatever came first takes the space of the alternatives. The only research on fixation that the map found is the one about the "requirement" label, cited above [@mohanani2020, p. 8 of the manuscript].

The same map warns that little is known about how to reduce these biases in practice. One way out that it highlights is to change the **task**, and not the person [@mohanani2020, p. 2 of the manuscript]. The four signals are an attempt at that: instead of asking you to be less confident, they ask for four sentences that confidence tends to skip.

## Neighbours that get mistaken for this subject
| If the problem is | The lesson is |
|---|---|
| You do not know the answer | [aula:naosei] |
| The question is crooked or aggressive | [aula:pegadinha] |
| Telling a mistake from your past | [aula:historiaserro] |
| Dividing the 45 minutes | [aula:metodosd] |
| Asking before drawing | [aula:abrircaso] |
| Repairing an answer that has already started | this lesson |

# imagine
## The margin of a text is patient, and a conversation is not
**Where the analogy is right.** The reviewer's notes do not say "this is wrong". They say what is missing before anyone can believe it. That is the tone of the practice session, and it is the tone you can take with yourself: "how much?" instead of "what a bad answer".

**Where it misleads.** Text waits. You can reread the sentence as often as you like, and it is still there. Speech disappears. The person who answered remembers what they meant, and not what they said. That is why practice needs another person with a sheet of paper, or a recorder.

**What it hides.** Whoever holds the red pen has power. They decide which gap deserves a note. If they only ever ask "how much?", the next answer will come full of numbers and empty of people. Before you practise, agree out loud what will be noted, as Lurdes did. And swap places: a person who has assessed once learns to hear their own answer.

# preveja
## "The names will impress" depends on who is listening
Many people predict that familiar terms count in their favour. Research gives two answers, and both are useful.

The first says **yes, for people who do not know the subject**. An experiment from 2008, with lay people, students and experts, showed good and bad explanations of psychological phenomena. Half carried a sentence of neuroscience that added nothing to the logic. Lay people and students found the explanations with the useless sentence more satisfying, and the effect was larger precisely in the bad explanations. Experts did not fall for it. We report this result through the summary that Pearl Väth and colleagues give of it [@vath2024].

In 2024, that group redid the idea with 430 participants at several levels of knowledge. The useless term again helped more among those who knew less. Unlike the original, though, they did not confirm that the effect was larger in bad explanations. They also noticed something more uncomfortable: the distance between the mark for good explanations (0.89) and for bad ones (0.20) was small [@vath2024]. Telling a good explanation apart is hard for everyone.

The second answer says that **decoration costs**. Daniel Oppenheimer replaced common words with complicated ones in texts and asked how intelligent the author seemed. The more complicated, the less intelligent. His explanation is fluency: what takes effort to read counts against the author [@oppenheimer2006].

::: debate Does jargon help or hurt the person answering?
**It helps.** An exact term saves time. "Idempotent" says in one word what would take a sentence, and shows that you talk to the field.

**It hurts.** In front of someone who does not know the term, it covers the lack of an explanation. In front of someone who does, it calls for the next question.

**Where this lesson stands.** The experiments used texts, and not technology interviews. What you can take away is the criterion: a term that replaces an explanation you **could** give is economical. One that replaces an explanation you do **not** have is a risk, and the risk grows with the listener's knowledge.
:::

## The market asks for the new thing, and picks something else
If the list of products gets in the way, where does the habit come from? Part of it comes from job adverts. Jonas Fritzsch and colleagues heard from 591 software professionals in 2020, nearly all in Germany. There were 558 answering as applicants and 130 as people who hire, and some answered on both sides [@fritzsch2021, p. 4 of the manuscript].

On the applicants' side, 82% agreed that using trending technologies makes them more attractive to future employers. On the hiring side, 59% admitted that trends influence their adverts. Yet, forced to choose between two profiles, 39% preferred experience with established technology and 20%, with trending technology. The rest did not want to generalise [@fritzsch2021, p. 4 and 5 of the manuscript].

```svg alt="Bars: 82% of applicants believe trending technology helps them; among those hiring, 39% prefer established technology and 20% prefer trending" legenda="The first bar is a belief, and the two below are a choice. The 41% missing at the bottom did not want to generalise. Data from Fritzsch and colleagues, 2021."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Applicants and the people who hire</text><text x="16" y="58" font-size="15" text-anchor="start" fill="#e6edf3">Applicants: trends help me</text><rect x="16" y="66" width="368" height="20" rx="5" fill="#1f2937"/><rect x="16" y="66" width="302" height="20" rx="5" fill="#facc15"/><text x="310" y="82" font-size="16" text-anchor="end" fill="#0f1419" font-weight="700">82%</text><text x="16" y="120" font-size="15" text-anchor="start" fill="#e6edf3">Hiring: I prefer established</text><rect x="16" y="128" width="368" height="20" rx="5" fill="#1f2937"/><rect x="16" y="128" width="144" height="20" rx="5" fill="#34d399"/><text x="168" y="144" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">39%</text><text x="16" y="182" font-size="15" text-anchor="start" fill="#e6edf3">Hiring: I prefer trending</text><rect x="16" y="190" width="368" height="20" rx="5" fill="#1f2937"/><rect x="16" y="190" width="74" height="20" rx="5" fill="#fb8b8b"/><text x="98" y="206" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">20%</text></svg>
```

The circle closes by itself. The advert names the trend to attract people. People learn the trend to meet the advert. And the final choice looks at something else. The sample is a convenience sample from a single country, so the numbers do not hold for the Brazilian market. The question does: "is this name here because the problem asks for it, or because the advert mentioned it?".

Two years later, the same group published advice for both sides. For applicants: organise the CV by project, with the technology inside the context where it was used, and state your real level in each. For people who hire: name in the advert only what is essential, and mark the rest as desirable [@fritzsch2023, p. 6 of the manuscript].

## "If nobody asked, it was because they understood"
Speakers tend to think that they were understood more often than they were. The lesson [aula:scqa] shows the experiment and what it does to the opening of a text.

The assessor's silence makes the prediction worse. In ordinary conversation, asking for a repair is commonplace. Mark Dingemanse and an international team recorded informal conversations in 12 languages from five continents. In 48.5 hours examined in full, someone asked for clarification **once every 1.4 minutes**, on average [@dingemanse2015]. "Huh?", "who?", "she had a boy?".

If a conversation between friends has one of these requests every minute and a half, ten minutes of interview without any deserve suspicion. The comparison is ours, and the situation is different: an interviewer may be taking notes, following a script or saving the doubt for the mark. That is why the request has to come from you: "so far, is it clear which problem the queue solves?".

## "The first idea is usually the best"
In multiple-choice exams, almost everyone has heard that you should not change your answer. Justin Kruger, Derrick Wirtz and Dale Miller summarise what research has found: most changes go from wrong to right, and people who change usually improve their score. The belief survives because changing and getting it wrong hurts more and stays in the memory [@kruger2005].

An interview is not a multiple-choice exam, and the result does not carry over whole. What carries over is the suspicion about your own memory. You remember very well the time you corrected a number and the room went strange. The times when the correction went down well never became a story.

## "I would notice if I were wrong"
Leonid Rozenblit and Frank Keil asked people to say how well they understood ordinary objects and phenomena. The marks were high. They show that this illusion is stronger for explanations of **how something works** than for facts, procedures or stories [@rozenblit2002]. System design is made of that material. The feeling of clarity arrives before the explanation, and it only goes away when you try to say the second sentence.

It is the best reason for practising out loud. In your head, "if it fills, we handle it" seems complete. Said to Lurdes, it asks for a verb.

# rodar
## The second answer has a hole too, and finding it is part of the practice
The answer that Vicente gives at the end is much better. It passes all four signals. Now read it again, with a piece of information that nobody had asked for: Teatro Aurora has **800 seats** and is selling **20 performances**. These numbers are invented for this lesson.

That makes 16 thousand seats in all. At 50 bookings a second, they run out in 320 seconds, a little over five minutes. The ten-minute queue holds 30 thousand requests. In other words: in a ten-minute outage, the queue accepts almost **two requests for each seat that exists**.

So what sits in the queue is not a booking. It is an attempt. If the screen says "booked", the theatre will have lied to at least 14 thousand people. If it says "your request is in the queue, the answer comes by 8 pm", the same queue is honest. The technical part did not change. The promise did.

| Question | Sum | What it changes |
|---|---|---|
| How many requests fit in the outage? | 50 × 600 = 30 thousand | The size of the queue |
| How many seats are there? | 800 × 20 = 16 thousand | What the screen may promise |
| How many go without a seat? | 30 thousand − 16 thousand = 14 thousand | The notice, and who handles the complaints |
| How soon does it sell out? | 16 thousand ÷ 50 = 320 s | Whether holding ten minutes is worth it |

Two lessons come out of this. The first: **a right number can answer the wrong question**. "30 thousand" was well calculated and hid the most important question in the case. The second: an answer with all four signals is still open to repair. The list says when it is possible to **start** checking. It does not say that the checking is over. For the next number you say, keep this question: does it count who **can** or who **will try**?

If Lurdes had asked "and how many seats are there?", the best reaction would be the one that Vicente practised: "I had not considered that. Is it 16 thousand? Then the queue holds attempts, and I would change the message on the screen". No defence, one consequence.

## A wrong sum changes the decision only when it crosses a limit
The first pass used a limit of 3 times: a smaller error, one line of correction; a larger one, review the design. It is a rule of thumb, and now we can say when it fails.

A design decision often has the form "this option works up to capacity $C$". You stated a load $x$. The right load is $f$ times larger, that is, $f x$, with $f > 1$.

::: teorema The limit that matters
Suppose that the option works for every load up to $C$ and does not work above it. If the stated load was $x \le C$ and the right one is $f x$, with $f > 1$, the choice has to change exactly when $f > C/x$.
:::

::: demonstracao
With $x \le C$, the option was accepted at the stated load. It remains acceptable if, and only if, $f x \le C$. Since $x > 0$, that is equivalent to $f \le C/x$. So it stops working exactly when $f > C/x$.
:::

The ratio $C/x$ is the **slack** in the design. With a slack of 10 times, you survive an error of 8.6 without touching anything. With a slack of 1.2, you have to change after an error of 30%. The limit of 3 times assumes a typical slack that nobody measured.

Apply it to the challenge in the first pass, with 45 GB a day in the place of 389. Suppose that the plan was to keep everything for a period, with three copies, on a set of disks of 40 TB. The 40 TB are invented.

```python rodar
DISK_TB = 40
COPIES = 3


def fits(gb_a_day, days):
    tb = gb_a_day * days * COPIES / 1000
    return tb, DISK_TB / tb


for days in (30, 90, 365):
    said, slack = fits(45, days)
    right, _ = fits(388.8, days)
    result = "changes" if 388.8 / 45 > slack else "stays"
    if slack < 1:
        result = "never fitted"
    print(
        f"{days:3} days: said {said:4.1f} TB, slack {slack:4.1f}x, right {right:5.1f} TB: {result}"
    )
```

The same error, of 8.6 times, changes nothing when 30 days are kept and brings the design down when 90 are kept. With a year, the plan did not fit even with the wrong number: the slack was less than 1, and the theorem does not even apply. That is why the correcting sentence needs two halves. "It is 389, not 45" is the first. "With 30 days it still fits; with 90, it does not" is the one that shows reasoning.

```svg alt="Two lines with the same error. At 30 days the right value is 35 TB and stays under the limit of 40. At 90 days it is 105 TB and goes past the limit" legenda="The blue circle is the value stated; the filled one is the right value. The error has the same relative size on both lines. Only the second crosses the limit, and only that one changes the design."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="16" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">The same error of 8.6 times</text><text x="16" y="54" font-size="15" text-anchor="start" fill="#a9b7c6">keeping 30 days</text><path d="M16 78H133" stroke="#34d399" stroke-width="8" stroke-linecap="round"/><circle cx="30" cy="78" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="4"/><circle cx="133" cy="78" r="10" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M30 78H133"/></circle><text x="139.05745454545456" y="108" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">35 TB: it fits</text><text x="16" y="132" font-size="15" text-anchor="start" fill="#a9b7c6">keeping 90 days</text><path d="M16 156H367" stroke="#fb8b8b" stroke-width="8" stroke-linecap="round"/><circle cx="57" cy="156" r="9" fill="#0f1419" stroke="#6aaeff" stroke-width="4"/><circle cx="367" cy="156" r="10" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M57 156H367"/></circle><text x="373.2058181818182" y="186" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">105 TB: it does not</text><path d="M150 40V214" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="157.8181818181818" y="232" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">limit: 40 TB</text></svg>
```

## Checking twice in the same way repeats the same failure
When in doubt, many people redo the sum exactly as they did it before. It helps little, and you can see why.

Suppose that a check lets an error through for two reasons. The first is a **blind spot in the method**: you forgot the seconds in the day, and you will forget them again. Call that chance $c$. The second is distraction, with chance $q$, which varies from one attempt to the next.

::: teorema Repeating has a floor
If the blind spot exists with probability $c$ and, when it does not, each check fails with probability $q < 1$, independently, then the chance that $n$ equal checks let the error through is $c + (1-c)\,q^n$. It falls as $n$ grows and never goes below $c$.
:::

::: demonstracao
With probability $c$ there is a blind spot, and all of them fail. With probability $1-c$ there is not, and all $n$ fail together with probability $q^n$, by independence. Adding the two cases, the chance is $c + (1-c)q^n$. Since $q^n$ falls and tends to zero when $0 \le q < 1$, the sum falls and tends to $c$, without going past it.
:::

With $c = 0.2$ and $q = 0.3$, invented numbers, one check lets through 44% of the errors. Two, 27.2%. Three, 22.2%. From there on, effort buys almost nothing. **Changing the method** attacks $c$, which is the part that repetition cannot reach.

Caution shows up in a place where a wrong sum costs lives. Alain Koyama and colleagues reviewed 13 studies on hospitals that require two people to check a medicine. Among the three of good quality, one found fewer errors with double checking, another found no difference, and the third only measured whether the rule was followed. The review concludes that the evidence is insufficient, and notes that few studies say whether the second person checked **independently** [@koyama2020]. A lack of proof is not proof that it does not work. But "someone looked at it again" is not, on its own, a guarantee.

## Five minutes of conversation, with the repairs marked
Vicente's practice went on. This excerpt is invented, like the rest of the case, and shows the three defects appearing and being treated without drama.

**Lurdes:** What if ten thousand people open the screen in the same minute?

**Vicente:** Then I put a cache in.

**Lurdes:** A cache of what?

*A restricted request. She understood everything except one part. Vicente answers only that part.*

**Vicente:** Of the seat map. It is the same for everyone.

**Abigail:** The same? What about the seat that has this moment been sold?

*The question brings a fact. The map changes with every sale.*

**Vicente:** You are right, it changes. Correction: I store the **layout** of the hall, which does not change, and fetch separately only the list of free seats. That list may be a few seconds old. The write checks again before selling.

*A correction in four beats: what went out, what came in, what changes, and a risk accepted.*

**Lurdes:** How many seconds?

**Vicente:** Assuming 50 sales a second, 2 seconds are 100 seats. In a hall of 800, that is a lot. I would use 1 second and test it.

**Abigail:** I would not show any seat. I would sell "the best available".

**Vicente:** What do you gain with that?

**Abigail:** Nobody fights for the same seat.

**Vicente:** That solves it better than mine. The people who lose are those who want to sit near the exit or need an accessible seat. I would do both: best available at the opening, and the map after the first hour. The accessible seats stay in a separate choice, from the start.

Count what happened. Vicente was wrong once, changed his mind once and held a position. At no point did he apologise or defend what had fallen. The mistake about the map **improved** the impression, because it brought out the check at the write, which he had not yet mentioned. The best idea in the conversation came from Abigail, and he used it while saying what it costs.

## Four checks that fit in ten seconds
They all take a path different from the original one, and none needs paper. The example is the same sum: 3 thousand events a second, of 1.5 KB.

1. **By round blocks.** That is 4.5 MB a second. A day has almost 100 thousand seconds. It gives some 450 GB. The number stated, 45, is ten times lower: someone lost a zero.
2. **Backwards.** If it were 45 GB a day, divided by 86,400 seconds, that would be about 0.5 MB a second. With events of 1.5 KB, some 350 events a second. The question said 3 thousand.
3. **Units only.** Events per second × KB per event × seconds per day. What is left is KB per day. If something else is left, a step is missing.
4. **Per person.** Divide by something that a person can picture. There are 259 million events a day. If the service has 1 million people, that is 259 events each. It makes sense for a messaging app. For a tax return app, it does not.

Replacing 86,400 with 100 thousand raises the result by 15.7%. For choosing between ideas, that will do. For buying disks, redo it. The lesson [aula:ordemgrandeza] shows how to carry the error of each part through to the end.

The fourth check is the most forgotten and the only one that looks at the world. The first three find errors in the sum. It finds errors of **meaning**, which is what escaped at Teatro Aurora.

## Correct now or at the end: count how many sentences depend on the number
In the middle of the explanation, you notice that the number you gave two minutes ago is wrong. Interrupting costs something. So does waiting.

A rule that can be justified is to look ahead. If the next sentences **use** the number, each one is born wrong and will have to be undone. If they do not, the correction can wait.

Suppose that correcting costs 20 seconds, now or later. Each sentence built on the wrong number costs another 15 seconds to redo. The times are invented. With three sentences ahead, waiting costs 20 + 3 × 15 = 65 seconds. With none, it costs the same 20 and does not cut the reasoning.

| Sentences that will still use the number | Correct now | Correct later |
|---:|---:|---:|
| 0 | 20 s, and it cuts the thread | 20 s |
| 1 | 20 s | 35 s |
| 3 | 20 s | 65 s |

There is a risk that the table does not show: forgetting. Allwood saw that the closer the suspicion came to the error, the greater the chance of finding it [@allwood1984]. If you decide to wait, write a question mark next to the number, on the board, in full view. The mark tells the panel that you saw it, and reminds you to come back.

## Fifteen seconds, and what each one bought
The first pass ends with the answer in fifteen seconds. See how the time was shared out and what the panel gained. The times are a proposal of this lesson.

| Part | Seconds | What the panel can do with it |
|---|---:|---|
| "Assuming 50 bookings a second" | 3 | Correct the starting point |
| "a queue holds 10 minutes of outage" | 4 | Redo the sum: 30 thousand |
| "If it gets full, we stop accepting and say so" | 4 | Ask who says so and how |
| "I rejected microservices: we are 4 people" | 4 | Disagree with a reason |

Each line opens a question that helps you. It is the opposite of the first answer, where the only possible question was "so what?". A good answer does not close the conversation. It chooses where the conversation goes next.

# linhas
## Line 1: take the name away and see whether anything is left
"I would use Kafka, Kubernetes and NoSQL." Delete the three names. What is left is "I would use". That is the test of the first line, and it takes three seconds.

Now go the other way. Each name was there for some reason, which stayed in Vicente's head. Write the reason, and only then give the name back.

| Name spoken | Need it may have been hiding | Sentence with the need in front |
|---|---|---|
| Kafka | Keeping requests while someone is offline | "I need to hold 30 thousand requests for ten minutes; a queue does that" |
| Kubernetes | Adding and removing machines on opening day | "The sale lasts five minutes and the rest of the month is quiet; I want machines on only for the opening" |
| NoSQL | Writing a lot, with few kinds of query | "I only need to find a request by its number; I will not join tables" |

Look at the third. Once the need is written down, a doubt appears: selling numbered seats has to stop two people buying the same one. That asks for a guarantee which some databases in this group give and others do not. The name alone would have hidden the question. The exercise is for this: either the need justifies the part, or the part falls before someone knocks it over.

## Line 2: "it scales well" has to say what grows, up to where and what breaks first
"All of that scales very well" is true of any system, and so it separates none. For the sentence to inform again, it needs three parts.

1. **What grows.** Requests a second, people at the same time, performances on sale, size of each file. Kleppmann calls these numbers load parameters and warns that the best one depends on the design [@kleppmann2017, p. 11].
2. **From how much to how much.** "From 50 to 500 a second."
3. **What breaks first.** "Writing the seat, because everyone wants the same performance."

The whole sentence: "if bookings go from 50 to 500 a second, the queue copes and the seat write does not; I would split by performance". It admits a limit. That is why it convinces. Someone who says that nothing breaks has not looked.

## Line 3: an assumption has a value, an origin and a consequence
"Assuming 50 bookings a second" is already good. Two more pieces make it excellent.

- **Value:** 50 bookings a second.
- **Origin:** "I guessed it from 800 seats and a busy opening".
- **Consequence:** "if it is 500, I change the write, and the rest stays".

The origin protects you from faking precision. The consequence says which assumptions deserve discussion. Many change nothing, and saying so saves time: "I assume a single time zone; if not, I touch the screen and not the design". The lesson [aula:abrircaso] shows how to find out which questions can change a design.

## Line 4: failure asks for four verbs
"We handle the error" is the polite version of "I have not thought about that". The repair is a short sequence.

| Verb | Question | At Teatro Aurora |
|---|---|---|
| **Notices** | How does the system know? | The queue passes 24 thousand requests, 80% of the limit |
| **Holds** | What stops getting worse? | The screen stops accepting new requests |
| **Tells** | Who finds out, and in what words? | "Sales are back at 8 pm. Your seat is **not** booked" |
| **Returns** | How does it leave that state? | It accepts again when the queue falls to 10 thousand |

Vicente said the second and the third. The first and the last were missing, and they are the ones that Abigail would have asked about next.

The order also tells a story about real systems. In the study by Yuan and colleagues, 35% of the catastrophic failures came from three lapses in the code that handles the problem: a handler that was empty or only took a note, one that brought everything down through excess of zeal, and one with a "to do later" reminder [@yuan2014, p. 250]. The bad day had been foreseen. What was missing was finishing the sentence.

The study covers five data systems and failures recorded in public defect lists. The team itself warns that the result may not hold for other types of system [@yuan2014, p. 251].

## Line 5: a rejection is better with the day on which you would change your mind
"I rejected microservices: we are 4 people." There is an option, a reason and a number. The next step is the **trigger**: "with three teams, I would reopen the conversation".

The trigger does two jobs. It shows that the rejection depends on a condition, and not on taste. And it gives anyone who disagrees a way in: "but we **do** have three teams". The conversation turns to the fact. The lessons [aula:tradeoff] and [aula:umadecisao] go deep into this.

Beware of the decorative rejection. "I rejected writing everything on paper" ticks the list and insults the listener. The alternative has to be one that a sensible person would defend, as Abigail did.

## Line 6: eight more weak answers, and the sentence that repairs them
The sheet for the case showed two defects. Long practice sessions show others. The table belongs to this lesson, built from the ideas in this text, and not from a count.

| What you hear | What the listener lacks | Repair sentence |
|---|---|---|
| An answer to another question | Knowing whether it was a dodge or a slip | "I noticed that I answered about the database, and you asked about the screen. Going back:" |
| Five minutes without a pause | A chance to correct the course | "I will stop here. Shall I go on with failure or with cost?" |
| "It depends" | On what | "It depends on the size of the team. With 4, I choose this one; with 40, the other" |
| A design for a million people, in a theatre | A sense of size | "I overdid it. For 16 thousand seats, one machine with a copy will do" |
| "What would you prefer?" at every step | A position | "I would start with this one, because of the deadline. Do you see an obstacle?" |
| A memorised, perfect answer | A link with the case | "That holds in general. Here one thing changes: the seats are numbered" |
| Two sentences that contradict each other | Which one counts | "I said that we could lose a request and then that we could not. The second counts" |
| A hint ignored | A sign that you heard | "You have asked twice about the seat. There is something there. Let me look" |

All the sentences on the right have the same shape: **they name what happened and move on**. None apologises for more than half a line.

## Another whole case: the library that sends reminders
To see that the four signals do not depend on a theatre, change the subject. The question: "how would you remind people who have an overdue book, across a city's libraries?". Case and numbers are invented.

**Weak answer.** "I would build an event-driven, asynchronous notification service, and use machine learning to personalise it."

**What can be done with it.** Nothing. We do not know how many books, who reads the reminder, or what the city gains.

**Repair, sentence by sentence.**

- "Assuming 200 thousand open loans and 10% overdue, that is 20 thousand reminders." *Assumption and number.*
- "Sent within an hour, that is fewer than 6 a second. A task that runs in the morning will do." 20 thousand ÷ 3,600 = 5.6. *The number knocks out the events.*
- "If sending fails, the task notes it and tries in the afternoon. Anyone without a registered phone goes on a list for the desk." *Failure, and who is left out.*
- "I rejected personalising. I do not know whether the tone of the reminder changes returns, and testing two texts for a month would tell me." *Rejection, with the data that would overturn it.*

The repaired answer is more modest and harder to knock down. It also exposes something that the first one covered: perhaps the best repair is not technical. If half of the delays come from a branch that closes early, a returns box on the street is worth more than any reminder. Showing the number brings that question out.

## The same gap, when the post is for a principal
In more senior posts, the weak answer changes clothes. The product names disappear, and organisational words come in: single platform, team autonomy, governance, long-term vision.

"I would create a single platform for the 30 teams." Apply the same four signals.

| Signal | In the technical post | In the principal post |
|---|---|---|
| Assumption | 50 bookings a second | "Assuming that 20 of the 30 teams repeat the same work" |
| Number | 10 minutes of outage | "That is about 20 people full time redoing the same thing" |
| Failure | The queue fills | "If only 8 teams join within a year, the platform costs more than it saves, and I stop" |
| Rejection | Microservices | "I rejected making it compulsory. I lose speed and gain knowing whether it is any good" |

The most common defect at this level is the failure that only happens to other people: "the risk is that the teams resist". Rewrite it with yourself inside: "the risk is that I build something nobody asked for". The lesson [aula:senioridade] deals with the signs that this kind of post looks for.

## Correcting yourself out loud has a grammar
Emanuel Schegloff, Gail Jefferson and Harvey Sacks described in 1977 how people repair speech in conversation. The strongest pattern is that speakers repair themselves far more than others repair them, and that the conversation is organised to offer that chance first [@schegloff1977]. Correcting yourself is not an accident in conversation. It is the normal way of conversing.

That explains something that assessors do. A pause after your sentence, a "hmm", an "are you sure?" are often the turn that they gave you to repair it before someone else does. The reading for interviews is ours.

A good correction has four beats.

1. **Stop.** "One moment."
2. **Say what goes out.** "The 45 GB are wrong."
3. **Say what comes in.** "It is about 400 a day."
4. **Say what changes, or that nothing does.** "With 90 days kept, one disk will not do. I would move the old data somewhere cheaper."

```svg alt="Four steps in a column: stop; say what goes out, with 45 GB a day struck through; say what comes in, about 400; say what changes, one disk will not do" legenda="Read from top to bottom. Step 2 is the one most often skipped: without it, the person taking notes does not know what to cross out."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><circle cx="34" cy="36" r="17" fill="#17202c" stroke="#a9b7c6" stroke-width="3"/><text x="34" y="42" font-size="17" text-anchor="middle" fill="#a9b7c6" font-weight="700">1</text><text x="66" y="31" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="700">Stop</text><text x="66" y="53" font-size="15" text-anchor="start" fill="#e6edf3">“One moment.”</text><path d="M34 55V75" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="34" cy="94" r="17" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="34" y="100" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><text x="66" y="89" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">What goes out</text><text x="66" y="111" font-size="15" text-anchor="start" fill="#e6edf3">45 GB/day is wrong</text><path d="M66 106H142" stroke="#fb8b8b" stroke-width="2.5"/><path d="M34 113V133" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="34" cy="152" r="17" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="34" y="158" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">3</text><text x="66" y="147" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">What comes in</text><text x="66" y="169" font-size="15" text-anchor="start" fill="#e6edf3">“It is about 400.”</text><path d="M34 171V191" stroke="#a9bdd3" stroke-width="2.5"/><circle cx="34" cy="210" r="17" fill="#17202c" stroke="#c084fc" stroke-width="3"/><text x="34" y="216" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">4</text><text x="66" y="205" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">What changes</text><text x="66" y="227" font-size="15" text-anchor="start" fill="#e6edf3">“One disk will not do.”</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M34 36V210"/></circle></svg>
```

The second beat is the one that people skip. "It is 400, actually" leaves a doubt: 400 in the place of what? The person taking notes needs to know what to cross out.

The correction grows with the size of the error.

| Error | Example | Correction |
|---|---|---|
| Swapped word | Said "queue" meaning "table" | "Table, sorry." And go on |
| A sum that does not change the choice | 389 in the place of 350 | "It is 389. The design stays" |
| A sum that changes the choice | 389 in the place of 45 | The four beats |
| A premise that falls | The seats are numbered | "That changes the base. I need a minute to redo it" |

The last line asks for what looks like a waste of time and is not. Redoing it in silence for a minute, after saying so, is better than patching while talking.

## When they disagree: four sentences that sound the same
"I would use microservices here." The first pass separated requirement from preference. In practice there are four cases, and the tone does not help to tell them apart.

| What it may be | How to find out | What to do |
|---|---|---|
| **A new requirement** | "What are you seeing that I have not considered?" | Change, and say what changed |
| **A preference** | The answer brings no new fact | Keep it, with a criterion and a trigger |
| **A test** | The person wants to see you reason under disagreement | The same: criterion, and not volume |
| **A slip by the person asking** | The fact quoted does not match the question | "I understood 4 people in the question. Has that changed?" |

You do not need to know which one it is. The same question serves all four.

Two opposite impulses get in the way here, and both have been measured.

**Giving in too much.** Axel Franzen and Sebastian Mader repeated in Switzerland, with 210 people, a famous experiment: five confederates give the same wrong answer about the length of a line, and the sixth person answers afterwards. In the six rigged rounds, those who earned nothing for being right were wrong 1.97 times on average, that is, 33%. Paying for right answers brought it down to 1.47, about 25%. On questions of political opinion, group pressure moved the answers by 38 percentage points on average [@franzen2023]. They were students, facing a unanimous group. A panel that disagrees together looks like that.

**Listening too little.** Ilan Yaniv and Eli Kleinberger measured how far people change an estimate after receiving advice. They give less weight to someone else's opinion than to their own. Their explanation is that you know your own reasons and cannot see the other person's [@yaniv2000].

Put the two together. In front of **many people**, the tendency is to give in without a reason. In front of **one person**, it is to discount what they know. The question "what are you seeing?" corrects both, because it brings the hidden reason to the table. This seam belongs to the lesson.

## When the person who got it wrong is the one who decides
So far, you have corrected yourself. Now the scene turns. At the end of a session, Lurdes brings in a guest: Noêmia, who ran the technology department of a cinema chain. She plays the most important person on the panel. The case is still fictional.

**Noêmia:** There are forty of you, so you can run microservices.

**Vicente:** ... Yes, that would be worth considering.

The question said four. Vicente heard the slip and let it pass. Ten minutes later, the panel is discussing a design for a team that does not exist, and the fault looks like his.

Why stay silent? Start with the simplest explanation: he may have doubted his own memory. There is another, and it is not a weakness of character. **Correcting someone touches that person's position in front of others.** The technical name is a threat to face, that is, to the public image that each of us keeps up in a conversation.

Aviation studied this because, in the analysis of accidents, lower-ranking crew members were often unable to make a superior change course. Ute Fischer and Judith Orasanu gave 157 pilots, all men, from three airlines in the United States, eight situations in which a colleague in the cockpit made an error. They asked for the exact sentence that each would say. Captains mostly used commands. First officers mostly used **hints**, such as "that patch on the radar looks nasty". At high risk, first officers became more direct, and the hint stayed in first place [@fischer1999, p. 2-3]. When they compared men and women, rank explained the choice, and gender did not [@fischer1999, p. 4].

The most useful finding comes next. Another 63 pilots rated the sentences as the people receiving them. The favourites were not the commands. They were the ones that said what to do in the name of the **shared task**, such as "I think we need to turn about now". And sentences with the reason were rated as more effective than those without, and no more forceful [@fischer1999, p. 5]. These are written answers to a questionnaire. Even so, a contradiction remains that teaches something: people give high marks to a way of correcting that they themselves hardly use. The bridge to interviews belongs to this lesson.

| Way of saying it | Example | What is lost |
|---|---|---|
| Silence | "That would be worth considering" | The fact, and then your whole answer |
| Hint | "A team of that size changes quite a lot" | Noêmia may not notice that it is about her |
| **Shared task, with a reason** | "I need to check a premise of ours: I wrote down four people. With forty, I would change the answer" | A few seconds, and a small risk of friction |
| Verdict | "You read it wrong" | The relationship, in exchange for nothing |

The third sentence gives Noêmia a dignified way out: she can say "you are right, it is four" or "I changed the case on purpose". You do not need to know which.

**The price is not the same for everyone.** Someone who depends on the job, who is the only different person in the room or who has already been cut off twice pays more for the same sentence. Saying "be brave" passes the bill to those with less power. Whoever chairs the panel can make correction cheaper for everyone, at the cost of one line in the opening: "if I get a number wrong, correct me; it counts in your favour".

**One step up.** In a post for a principal or a director, the scene moves. Now the wrong number is in the mouth of the person who chairs the committee, it has already been told to the board and it has become a promise. Correcting it in the room exposes the person; staying silent makes you sign underneath. There are two reasonable ways out:

- **Before the meeting, in private, in writing.** It protects the relationship and the fact. It fails if there is no time, or if the private conversation turns into a request to forget the matter.
- **In the meeting, tied to the decision.** "Before we vote: the cost I have is 6 million, and not 4. At 6, the second option moves ahead." It protects the decision and charges a price to the person who was wrong.

The question that separates the two is: **will someone decide with the wrong number before I can speak in private?** If so, speak in the room. If not, find the person today, and record the right version in the minutes. When a panel asks "tell us about a time when you disagreed with your directors", this is the choice it wants to hear. The lessons [aula:pedido] and [aula:limitesdiscordar] go further, and [aula:incpolitico] deals with a conflict that has already blown up.

## The assessor can repair the answer too
If you are Lurdes, the absence that you heard has two readings: the person did not think of it, or thought of it and did not say so. Writing "did not mention failure" and moving on chooses the first without proof. A short question separates the two.

| What was missing | Question that does not give the answer away | Question that does |
|---|---|---|
| Assumption | "Where did that number come from?" | "You are assuming 50 a second, right?" |
| Number | "How much would that be?" | "Some 30 thousand?" |
| Failure | "What could go wrong there?" | "What if the queue fills?" |
| Rejection | "What else did you consider?" | "Why not microservices?" |

The middle column gives the chance and leaves the reasoning with the person answering. The one on the right is good for getting someone unstuck, and whatever comes after it is worth less as evidence. What matters is using **the same column for everyone**. If one candidate gets "what could go wrong?" and another gets "what if the queue fills?", the answers cannot be compared.

Note two things separately: what was said before the question and what was said after it. A person who completes the four signals at the first question has shown that they know and that they forget to say so. It is a small defect, one that a week of working together can train away. A person who, when asked, says "the queue does not stop" has shown something else.

## Three ways of asking for a repair, and what each one asks in return
Interviewers rarely say "I did not understand". The study of 12 languages found three forms of asking for a repair, from the vaguest to the most exact, present in all of them [@dingemanse2015]. Each asks for a different answer. The examples belong to this lesson.

| Request | Example in the interview | What to give back |
|---|---|---|
| **Open** | "How do you mean?" | Say it all again, in other words and with an example |
| **Restricted** | "Who tells them?" | Only the missing part: "the screen itself" |
| **Offer** | "So the person loses their turn?" | "Yes" or "no", and one sentence |

The common mistake is to answer a restricted request with the whole explanation. The person asked "who tells them?" and gets two minutes about queues. They learn two things: that you did not listen, and that asking is expensive.

The study brings one more clue. People choose the most exact request that they can make [@dingemanse2015]. If all the panel can say is "how do you mean?", it has lost the whole thread. Go back to the problem, and not to the last detail.

# quebre
## The list of signals can give a low mark to those who know most
Abigail ticked "yes" on hearing "resilience". The problem looks like hers, and it is older than she is. Medicine went through it when assessing conversations with simulated patients.

In 1999, Brian Hodges and colleagues had 42 people at three levels of experience conduct two clinical interviews. The same examiner filled in a list of items, of the "did or did not" kind, and an overall mark. On the overall mark, the more experienced did better. **On the list, they did worse** than students and residents [@hodges1999]. A common reading is that experts reach the diagnosis by a shorter path, without going through every item. The abstract we read does not test that explanation.

Twenty years later, Timothy Wood and Debra Pugh went to check. They noted that the doctrine rested on two psychiatry stations and repeated the comparison with 27 stations of internal medicine. In only one did the list stop growing with experience while the overall mark grew. In 13, the two grew equally. Their conclusion is that the list works, and that the choice depends on what you want to measure [@wood2019].

| | Hodges and colleagues, 1999 | Wood and Pugh, 2019 |
|---|---|---|
| Who | 42 people, from students to family doctors | Residents from year 1 to year 4 |
| How much | 2 stations | 27 stations |
| List and experience | The list falls | Almost always rises along with it |

The difference changes the advice. A list of four signals is neither useless nor sufficient. It works better when each item asks for **what was said**, and not for a "yes". And it needs a final question from outside the list: "if I had to run this on Monday, what would I still be missing?".

## The signal that everyone learns to say stops separating people
Suppose that this lesson works and that every candidate starts to say "assuming 50 a second". In six months, the sentence distinguishes nobody. It is the fate of any measure that becomes a target, covered in [aula:goodhart].

There is a defence, and it does not lie in hiding the list. It lies in asking for the next step. "Assuming 50 a second" can be memorised. "What if it is 500?" requires the assumption to be connected to the rest. The test works for your practice: after each signal, have someone ask a follow-up question. If the answer jams, the signal was decoration.

## Three practice rounds did not repair the question that was missing
Does more practice solve it? A study of a neighbouring type of interview recommends caution. Muneera Bano, Didar Zowghi and colleagues followed computing students who interviewed simulated clients to find out what a system should do. In the first semester, 110 students in 28 groups gave rise to a list of **34 mistakes**, in seven themes. In the second, 138 students in 34 groups held three interviews each, followed with the list.

To measure progress, the team analysed the recordings of nine groups: three with the best final marks, three in the middle and three with the worst. The greatest difficulties were wording questions, **forgetting questions** and the order of the conversation. In wording, the average did not improve from the first to the third interview. In forgetting, it **got worse** in all nine [@bano2019, p. 18-21 of the manuscript].

And there was correction along the way. After each interview, the tutor commented on the group's minutes, and the class received collective feedback [@bano2019, p. 7 of the manuscript]. Only listening and the style of conversation showed signs of improvement [@bano2019, p. 23 of the manuscript].

This can be explained without blaming anyone. The three interviews were with different people, and the later ones asked for questions more specific to the subject. The team suggests that the groups did not notice that each person had goals of their own, and stopped asking what they "had already asked" [@bano2019, p. 20-21 of the manuscript]. Notice: the list of questions was complete for **another** conversation.

For your practice, two consequences follow, and they belong to this lesson. Repeating the case guarantees nothing about what is missing. And the comment "you forgot to ask X" repairs that X, in that case. What travels is the question that generates the others: "what does this person, in this case, need to know that I have not yet said?".

## The sum was done, and the conclusion was not
Renate Sebastiani's dissertation, at PUCRS, looked at statistics exams from engineering classes in Rio Grande do Sul, in the south of Brazil, and classified the errors. You can read the result as a portrait of weak answers, with the advantage of being on paper.

She gathered 357 answers. She looked closely at the 302 that contained some error and still made sense [@sebastiani2010, p. 38]. In those, the calculations were almost always there: only 2% left them out. The **conclusion** was missing in 20.9%. Among the errors found, the conclusion stage had the largest share, 30%, against 10.5% at the stage of the main calculation. And the most common slip was writing the conclusion as an absolute certainty, when the method only allows talk of probability [@sebastiani2010, p. 63-65].

A caveat: the correct answers were left out of this count. The numbers describe **how people go wrong**, and not how often each stage is missing in a whole class.

In an interview the same thing happens. "It is 389 GB a day." Silence. The sum is right, and the missing sentence is the one that nobody calculates for you: "so keeping a year is expensive, and I would ask whether anyone really needs a year".

## Two people heard the same answer
You practised, and a colleague said that the answer was weak. How much is that opinion worth?

Celpe-Bras is the official exam of Portuguese for foreigners in Brazil. In the oral test, two people assess at the same time: one talks, the other watches. If the marks diverge a lot, the test is reassessed. In her thesis, Liliane Neves analysed the marks of 29,831 candidates, in seven consecutive editions [@neves2018].

She used kappa, a measure of agreement that discounts what would happen by chance: 1 is total agreement, 0 is the agreement of chance. In the seven editions, the pair stayed between 0.40 and 0.45 [@neves2018, p. 137]. In the fifth edition, 733 tests diverged. On those, the first pair had stood at 0.17, which is what you expect from a group chosen for diverging. The second pair, more experienced and created to resolve the conflict, stood at **0.13** [@neves2018, p. 138]. The author observes that the stage meant to break the tie agrees less than the one that produced the tie [@neves2018, p. 151].

One possible explanation, and it is ours, is that only cases that are hard to judge get that far. Even so, this is a national exam, with a grid of criteria and trained people. A colleague, with a list of four items, on a Tuesday night, will not be more stable.

That changes what you do with the feedback. One person's **mark** is worth little. Their **report** is worth a lot: "I did not understand what happens when the queue fills" is a fact about what arrived, and nobody needs to agree with it. Ask for reports, and not for marks. If two people did not hear the same thing, the defect is in the answer.

## Not every pause is a defect
Many people correct what was not wrong: the pause, the accent, the "um", the glance to the side. It is worth separating what is yours from what belongs to the channel.

Namkje Koudenburg and colleagues had pairs talk over headsets for five minutes. In some of the pairs, the sound started to arrive one second late halfway through. People did not identify the delay, and even so they reported less of a feeling of being part of the conversation [@koudenburg2013]. There were 72 students in the first of the three studies. They were not interviews.

On a video call, delays happen. Both sides feel that something did not fit and look for the cause in the person. Two measures help: saying at the start "if I take a while, it may be the connection", and agreeing on a sign for interrupting.

The assessor has the larger part in this. A pause, an accent, a stammer, the use of an interpreter or of text on the screen say nothing about the quality of a design. If the rubric rewards "fluency" and the work does not require talking fast, the rubric is wrong. The lesson [aula:contratar] shows how to take that out of an assessment, and [aula:branco] helps those who lost the thread.

## The famous number about pressure needs one more word
The first pass cites the experiment by Behroozi and colleagues with 48 students: when watched, they did much worse. The lesson [aula:metodosd] read the whole article and shows the small print. The fall of more than half is in the **median** of correct tests, from 3 to 1. By the mean, the fall is about 31%. And those who were watched also talked out loud, so two things changed together [@behroozi2020, p. 484-486].

The study still supports what matters here: freezing in front of someone does not prove that you do not know. It does not say how much **you** will lose, nor does it speak of interviews in which you design while conversing.

## When repairing makes it worse
**The error is small and the room is moving forward.** Going back three minutes to replace 350 with 389 costs more than it is worth. Save it: "at the end I will correct a number".

**You correct every sentence.** Three corrections in a minute send the message that nothing there is firm. If you notice that this is happening, stop and restart the passage: "I will redo this part from the beginning".

**The correction turns into a confession.** "Sorry, I always get sums wrong, I am terrible at this." The person who heard a wrong number now hears a judgement about you, made by you. The whole sentence was "it is 389".

**The person asking made the slip, and it does not matter.** The assessor said "Redis" meaning something else. If it does not change the answer, go on.

**The mistake is not yours.** Sometimes the conversation goes badly because the question was badly made, the person arrived late or decided beforehand. Redo what can be redone and stop looking in yourself for what is not there. A bad result, in a single interview, says little about you.

# agora
## Exercises, from the sentence to the proof
::: exercicio 1. False, absent or not received?
Classify each defect and write the repair sentence. (a) "I keep 5 years of data, about 2 TB", at 10 GB a day. (b) "I use a cache to improve performance", and the person asks "of what?". (c) The answer describes the purchase and does not mention a declined payment.
:::
::: solucao
(a) **False.** 10 GB × 365 × 5 = 18,250 GB, or 18 TB. "I got that wrong: it is 18 TB, and not 2. With that, I would keep the old data somewhere cheaper."

(b) **Not received.** The term took the place of the explanation. "The list of performances changes once a day and is read thousands of times. I keep a ready copy for one minute."

(c) **Absent.** There is nothing to correct, only something to add. "If the payment is declined, the seat becomes free again in ten minutes and the person is told."
:::

::: exercicio 2. Give the need back
Rewrite without the product name and say whether the name deserves to return: "I would put in an API Gateway, Redis and Elasticsearch" for a neighbourhood library, with 3 thousand readers and 20 thousand books.
:::
::: solucao
The need behind the first: a single door for the website and the app. Behind the second: not repeating the same read. Behind the third: finding a book despite a typing error.

With 20 thousand books, an ordinary database searches in well under a second, and many already have text search. The first two needs hardly exist at this size. The third exists and does not require a new product. Repaired answer: "assuming 3 thousand readers and 20 thousand books, one database will do. I would reject a separate search engine until search takes more than a second or the collection grows a hundredfold". If you wanted to keep one of the names, you need the number that justifies it.
:::

::: exercicio 3. The slack decides
You said "2 thousand requests a second", and the design handles 9 thousand. Someone corrects you: it is 7 thousand. (a) Is the error above the limit of 3 times from the first pass? (b) Does the design change? (c) What do you say?
:::
::: solucao
(a) Yes: 7 thousand ÷ 2 thousand = 3.5. (b) No. The slack was 9 thousand ÷ 2 thousand = 4.5, more than 3.5. (c) "It is 7 thousand, and not 2. The design still copes, but the slack fell from 4.5 to 1.3 times. I would keep it and agree on a warning at 8 thousand." The rule of thumb would have told you to redo everything. The sum shows that what changed was the **time** until the next problem.
:::

::: exercicio 4. Prove when changing the method pays
In this lesson's model, a check fails with chance $c + (1-c)q$. Compare two strategies with the same effort: repeating the method, or using a second, independent method, with the same $q$ and a blind spot of its own with chance $c$. Show which lets fewer errors through.
:::
::: solucao
Repeating fails with chance $R = c + (1-c)q^2$. Two independent methods fail together with chance $T = (c + (1-c)q)^2$.

Write $s = c + (1-c)q$. Then $R - T = c + (1-c)q^2 - s^2$. Expanding, $s^2 = c^2 + 2c(1-c)q + (1-c)^2q^2$. So

$$ R - T = c(1-c) - 2c(1-c)q + (1-c)q^2\,(1-(1-c)) = c(1-c)(1 - 2q + q^2) = c(1-c)(1-q)^2 $$

The result is never negative, and it is positive whenever $0 < c < 1$ and $q < 1$. Changing the method wins. The gain is nil if there is no blind spot ($c=0$), if it is certain ($c=1$) or if every check always fails ($q=1$). With $c=0.2$ and $q=0.3$: $R=0.272$, $T=0.1936$, a difference of 0.0784.

The weak point is the word "independent". Two methods that use the same wrong number from the question have the same blind spot.
:::

::: exercicio 5. Choose the answer to the request
The panel says: (a) "Huh?"; (b) "How many seats?"; (c) "So you sell more than you have?". Write what to give back in each case.
:::
::: solucao
(a) An open request: start again from the problem, in other words. "The theatre sells a lot in a few minutes. I want nobody to buy a seat that does not exist." (b) Restricted: "16 thousand". Nothing else. (c) An offer, and a dangerous one, because a quick "no" would be false. "We accept more **requests** than seats. The sale only counts when the seat is written, and the screen says so."
:::

::: exercicio 6. The wrong number belongs to the director
You are in an interview for a principal post. The director says: "since you already have 90% of the data in the cloud, the rest takes a month". The question says **9%**. There are three more people on the panel. Write your sentence, in no more than 35 words. Then say in which case you would leave it for the end.
:::
::: solucao
A good answer: "Let me check a premise. I wrote down 9% of the data in the cloud, not 90%. At 9, a month is too short, and I would start with customer service. Which holds?" That is 33 words.

The criterion, one point for each item: it gives **both** numbers; it says what changes; it lets the director choose the way out; it judges nobody. "You are mistaken" loses the point for the way out. "It is 9", and nothing more, loses the one for the consequence.

Leaving it for the end works when no later sentence uses the number. Here they all do, because the whole deadline depends on it. Waiting would mean letting the panel build on an error that you saw.
:::

## A qualifying case: the answer that passed everything
::: exercicio 7. Two assessors, one answer
**The case is fictional.** Cooperativa Umbuzeiro delivers baskets from 40 farmers to 6 thousand homes. Interview question: "how do you tell families when a delivery is late?". The candidate's answer:

"Assuming 6 thousand deliveries a day and 5% late, that is 300 notices. I send them by text message. If sending fails, I try three times and record it. I rejected an app of our own: it costs money to maintain, and the notice is one sentence."

**Assessor 1:** "All four signals are there. High mark."

**Assessor 2:** "She did not ask who has no mobile phone. And three attempts at six in the morning wake the family. Middle mark."

The coordinators report that, in the last selection, the pair disagreed in 4 out of 10 cases. Write an opinion of up to one page: which mark you would give, what you would ask the candidate and what you would change in the way of assessing.
:::
::: solucao Comments and criteria
There is no single mark. There are opinions that can be defended and opinions that cannot.

**One defensible position:** a high mark with a caveat. The answer allows everything to be checked, and the sum is right: 5% of 6 thousand is 300. The two gaps are real and cheap to test with one question: "who does not receive this notice?". If she answers well, what was missing was time. If she does not see the problem, what is missing is the eye for it.

**The opposite position can be defended too:** if the work is serving families, not thinking of who is left out is a central gap, and the list of four signals does not capture it. Then the defect is in the list.

**What cannot be defended:** giving a middle mark without having asked the question. The candidate would be punished by a criterion that nobody told her about.

**In the way of assessing:** add an item from the case ("whom does the design leave out?"), write down what was said instead of "yes", and give the marks separately before talking. Disagreeing in 4 out of 10 does not prove that either of them assesses badly. With ten cases, the margin is wide. It is worth rereading the four together to see whether the disagreement is about what they heard or about what they value.

| Criterion | Points |
|---|---:|
| Redoes the sum and separates what is right from what is missing | 2 |
| Proposes the question that tells lack of time from lack of an eye for it | 3 |
| Recognises that the list may be wrong too | 2 |
| Changes the assessment process with something that can be done tomorrow | 2 |
| Treats the candidate fairly: criterion stated beforehand, a chance to complete | 1 |
:::

## How to practise: be wrong early, with someone who corrects you
Two findings about error and learning help to set up the practice.

The first is that an error made with **certainty** is the one that is best corrected. Janet Metcalfe and Bridgid Finn repeated the effect in a series of experiments with general knowledge questions: when a person is confidently wrong and receives the right answer straight away, they remember the correction better than when they were wrong and unsure. One likely reason is that, in those cases, they already knew part of the answer [@metcalfe2011]. So, in practice, say the number **before** checking it, and say how certain you are. The condition is that the correction comes soon. Be wrong a lot where the cost is low.

The second is that encouraging errors works better for **new** tasks. Nina Keith and Michael Frese gathered 24 studies, with 2,183 people. Training by exploring and making errors, with the instruction to learn from them, had an average advantage of 0.44 standard deviations over other kinds of training, which avoided errors or did not mention them. In tasks different from those trained, the advantage was 0.80. There is small print: 21 of the 24 studies taught the use of programs or searches on a computer, and all but one were done in a laboratory [@keith2008, p. 15, 21 of the manuscript]. The bridge to interviews is ours. The reason to try it is that an interview is almost always a case that you did not practise.

A 40-minute session, with three people, looks like this. The times belong to the lesson.

1. **Five minutes.** Agree on what will be noted. One answers, one assesses, one writes down what they heard.
2. **Eight minutes.** The answer, with no interruption beyond the assessor's questions.
3. **Five minutes.** The person who wrote reads it aloud. Nobody comments yet.
4. **Seven minutes.** The person who answered says what is missing, looking at what was read. Then the others complete it.
5. **Five minutes.** Second answer, with only **one** change.
6. **Ten minutes.** Swap places, with another case.

Step 3 is the one that teaches most, and the first to be cut when time is short. It shows what arrived. Hearing your own answer read by someone else reveals the silence that memory fills in. The plan for several weeks is in [aula:planotreino], and the full rubric, in [aula:rubrica].

## A notebook of repairs
After each session, write three lines. In a month, you will have a map of **your** defects, and it is worth more than any ready-made list. This example is invented.

| Date | What reached the listener | Type | New sentence |
|---|---|---|---|
| 3 March | "There is a database that copes with everything" | Not received | "The database copes with 200 writes a second; above that, the queue holds them" |
| 5 March | "What if the shop's internet goes down?" | Absent | "Without internet, the shop sells and sends later, for up to 4 hours" |
| 10 March | "Is it 12 thousand a day or an hour?" | Not received | "12 thousand **a day**, about 8 a minute" |
| 12 March | "You did not say what you discarded" | Absent | "I discarded writing directly: the shop would stop along with it" |

Read the third column from top to bottom. Two "not received" and two "absent", no "false". Studying more technology would change nothing here. The next session should be out loud, with someone from outside the field.

Count what does **not** repeat as well. A defect that appeared once may have come from the case, from tiredness or from the listener. Three times, in different cases, and it is yours.

## A research project that fits in two months
**Question.** Does reading aloud what the other person heard help to find what is missing, more than receiving a mark?

**Method.** Sixty students answer a design case, in writing and out loud. A draw divides them into two groups. The first receives a mark with comments. The second receives only the transcript of what a listener noted. Everyone answers a **second case**, a different one.

**Data.** How many of the four signals appear in the second case, counted by two people who do not know the group, and how many gaps the person pointed out before getting help.

**Threats.** Listeners take notes of different quality: use the same listener in both groups. People who know the list start to follow it: show the list only at the end. The size is small for subtle effects, so publish a null result too.

**What would change the lesson.** If the mark works as well or better, step 3 of the session loses its reason to exist.

# lembrar
## What is firm, what is disputed and what belongs to this lesson
| Statement | Standing |
|---|---|
| People with half the information may be more certain | Measured in an experiment with 1,261 people, on an invented case |
| Terms with no function please those who do not know the subject | Measured in 2008 and again in 2024, with texts |
| Serious system failures grow out of small problems handled badly | Measured in five data systems |
| Changing an answer usually improves the score | A repeated result, in multiple-choice exams |
| Repeating a check has a floor | Proved in this lesson, for a small model |
| Lists of items punish those who know more | In dispute: 1999 says yes, 2019 says almost never |
| Rank changes the way people correct someone | Measured in pilots, with written answers |
| The four signals raise the chance of being hired | We did not find anyone who measured it |
| The limit of 3 times and the session times | Choices of this lesson |

## Three debates
::: debate Who should find what is missing: the candidate or the panel?
**The candidate.** At work, nobody will remind you of the day the queue fills. Noticing on your own is part of what is being assessed.

**The panel.** An interview has 45 minutes, and silence may be a lack of time. Whoever does not ask records an absence that may not exist.

**Where this lesson stands.** The panel asks once, in open words: "what could go wrong there?". If the answer comes, what was missing was time. That also makes the mark fairer, because everyone gets the same chance. The lesson [aula:contratar] shows how to plan those questions.
:::

::: debate Does correcting yourself show care or insecurity?
**Care.** You check what you say, and the people who work with you can trust your numbers.

**Insecurity.** The listener may keep the stumble and forget the repair.

**Where this lesson stands.** We did not find an experiment with technical interviews that settles it. The studies on admitting mistakes, read in [aula:historiaserro], favour those who admit and show progress. Our bet is the short correction, with a consequence. If one day the measurement says the opposite, the lesson changes.
:::

::: debate If an AI assistant reviews the answer, is practice still worth it?
**Less so.** It points out the missing number in seconds and never gets tired.

**More so.** It will not be in the room. And it does not show what **a person** understood, which is the hardest defect to see.

**Where this lesson stands.** Use the assistant to find the false and the absent. Use people to find out what did not arrive. And check any sum it does.
:::

## Open questions
::: aberto Which defects really weigh in a design interview?
**Why it is open:** the study by Bano and colleagues classifies the mistakes of people who **ask** clients questions [@bano2019]. We did not find, in this search, an equivalent classification for people who answer design questions.
**Method:** record simulated interviews, classify the defects and compare them with marks given by professionals.
**Data:** how far each type of defect lowers the mark.
**Threat:** simulated interviews lack the pressure of a job.
**What would change:** if "not received" weighs more than "absent", practice should start with speech, and not with the list.
:::

::: aberto Does the assessor's hint help everyone equally?
**Why it is open:** the three forms of asking for a repair appear in 12 languages [@dingemanse2015], in informal conversations. An interview has power on one side only.
**Method:** the same hint, given as open, restricted or as an offer, to people chosen by a draw.
**Data:** how many change the answer in the direction of the hint.
**Threat:** people who have had many interviews recognise hints.
**What would change:** if vague hints only help those with experience of interviews, they measure familiarity, and should go.
:::

## What would make this lesson change its advice
- A study showing that answers without a number, in real selection cases, are rated as well as those with one.
- A repeat of the half-information experiment in which people who are told that something is missing **remain** equally certain. Then Lurdes's list would protect nobody.
- Evidence that correcting out loud lowers the mark, even with the consequence stated.

## For Monday
Choose an answer that you have already given, in an interview or in a meeting, and take it through this sheet. It takes ten minutes.

1. Write the answer as you said it, without improving it.
2. Cross out each product name. Does what is left say anything?
3. Circle each number. Does it have a unit? Does it have an origin?
4. Finish the sentence: "when this fails, the system notices through ___, holds with ___, tells ___ and returns when ___".
5. Finish the sentence: "I rejected ___ because ___, and would change my mind if ___".
6. Check one number by a path different from the original.
7. Read it to someone and ask only this: "what did you understand?".

If there is time for only one step, do the seventh. It is the only one that shows the defect that you cannot see.
