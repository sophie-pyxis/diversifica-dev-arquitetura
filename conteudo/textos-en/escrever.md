# ideia
## A document is defined by what its reader can do next
The first pass separated three papers: one that asks for a decision, one that asks for comments and one that keeps. The separation looks like a matter of templates, of which headings to put on the page. Look again at Saulo's text. It had context, a proposal and a date. The headings were right. What was missing was **what Marlene could change**.

Approving, commenting and complying are three different powers. A text that does not say which one it hands over leaves each person to choose. Ivone chose to comply, Gil chose to be suspicious and four bakeries chose to wait. None of them misread it.

::: definicao Decision document, state and request, in this lesson
A **decision document** is a text that changes what someone can or must do about a choice. Its **state** says where the choice stands: open, decided, in force or superseded. Its **request** says what is expected of the reader in that state, by when, and what happens if they do nothing.
:::

The last part of the definition is the one almost nobody writes. "What happens if you do not reply" is something the author knows and the reader does not. It comes back throughout the lesson.

| Text | The choice is | The reader can | If they stay silent |
|---|---|---|---|
| Call for information | Still without a proposal | Say what they know | A fact is missing |
| RFC | Open, with a proposal | Change the proposal | It depends on what was agreed |
| Decision memo | Open, with a recommendation | Say yes, no or "come back with this" | The choice does not move |
| Notice | Decided | Comply, or contest it by the proper route | It applies all the same |
| Record | In force | Understand, and propose again if something changed | Nothing |
| Old record | Superseded | Learn why it was dropped | Nothing |

The first pass dealt with the second, third and fifth rows. The other three prevent common mixtures. The **call for information** comes before the RFC, when you do not yet have anything to propose. The **notice** is the honest text for something already settled: Saulo's first version was a notice with a request for opinions glued on at the end.

## The name RFC was born from the fear of sounding like an order
In April 1969, a small group of students and researchers was trying to make computers at different universities talk to each other. Nobody had appointed them to do it. Note number 3 set out how the group's notes would work. Anyone, anywhere, could write one. The minimum length was one sentence. Suggestions without an introduction were fine, and so were questions without any attempt at an answer [@rfc3].

The note gives two reasons for such loose rules, and both are still current. The first: there is a tendency to treat a written text **as if it already had authority**, and the group wanted to discuss ideas that had none. The second: people hesitate to publish something unpolished, and the group wanted to ease that hesitation [@rfc3].

The person who wrote the note said, years later, that he had lain awake worrying that the notes might seem to claim an authority he did not have. The name "request for comments" was chosen to reinforce that nothing there was official [@rfc8700, section 3.1].

Hold on to the idea, because it explains Saulo's problem better than any template: **writing already sounds like deciding**. Whoever wants comments has to work against the paper itself.

## And the name stopped working
The story has a second half, told less often. Twenty-six years later, the same series had to publish a text entitled "Not All RFCs are Standards". The name had gained so much prestige that many people took mere publication as a seal of recognition. The text recalls that each one carries its status on the first page, and that this status tends to vanish when someone quotes it [@rfc1796].

The reversal was then completed. In a text published in 2019, the same author of the 1969 note wrote that RFCs are reserved for reviewed and approved specifications, and that **comments on them are not requested**. Open discussion moved to another kind of document, the draft [@rfc8700, section 3.1]. The initials that mean "request for comments" are, in the place where they were born, the name of the text that no longer asks for any.

Two lessons follow, and they are ours. **The name of a document does not hold its meaning.** In your company, "RFC" will come to mean whatever the last five people did with it. And **the state has to be written on the first line**, because it is the only part that still informs once the name has worn out.

```svg alt="A timeline with three moments of the name RFC: 1969, anyone writes and nothing is official; 1995, a warning is needed that not every RFC is a standard; 2019, comments are not requested" legenda="The name stayed the same and the request to the reader turned inside out. Read from top to bottom. In your team the same swap may take a few months."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><path d="M84 36V214" stroke="#64748b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M84 36V214"/></circle><circle cx="84" cy="36" r="9" fill="#34d399"/><text x="66" y="42" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1969</text><text x="106" y="38" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Comment on anything</text><text x="106" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">anyone may write one</text><circle cx="84" cy="120" r="9" fill="#facc15"/><text x="66" y="126" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">1995</text><text x="106" y="122" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Not every RFC is a standard</text><text x="106" y="144" font-size="15" fill="#a9b7c6" text-anchor="start">the name now sounds official</text><circle cx="84" cy="204" r="9" fill="#fb8b8b"/><text x="66" y="210" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">2019</text><text x="106" y="206" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Comments are not requested</text><text x="106" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">approved texts only</text></svg>
```

## Three traditions reached the same sequence
Asking for comments, deciding and keeping is not an invention of software companies. Three worlds arrived at that order by separate routes.

**Technical communities.** Groups with no common boss and no room have to decide in writing. The IETF, which looks after internet protocols, the Go language, the Rust language and the Apache foundation all have public processes.

**The State.** Whoever will be affected by a rule has the right to speak first. In Brazil, the law on regulatory agencies requires public consultation before a decision on rules of general interest, for at least 45 days, and requires the agency to publish its position on the contributions within 30 working days of deciding [@lei13848, art. 9].

**The private office.** Someone who decides alone asks another person for a text with a recommendation. That is the tradition of the memo, which the lesson [aula:umapagina] follows closely.

Together, the three show how much something varies that each team thinks is self-evident.

| Who | Last call | Silence means | Who decides |
|---|---|---|---|
| Apache, in its lightest mode | Usually 72 hours | Consent [@apache] | Whoever proposed it goes ahead |
| Go | A week after the notice "likely accept" or "likely decline" | That the tendency is confirmed [@goproposta] | A group that meets every week |
| Rust | 10 days, as described in 2018 | That there is no new obstacle [@pep8002] | The team responsible |
| IETF | At least two weeks | Little: apathy is not consensus [@rfc2026, section 6.1.2; @rfc7282, section 2] | Whoever chairs, judging the objections |
| Brazilian regulatory agency | At least 45 days | The law does not say [@lei13848, art. 9] | The board |

Read the third column from top to bottom. **At Apache, to be silent is to agree. At the IETF, a solution with no objection and nobody interested has no useful consensus.** Both are technical, open and successful communities. Both are right, under different conditions, and "Watch it unfold" shows which ones.

## The document goes with a way of deciding
The fourth column of the table hides another confusion. People comment according to how they imagine the decision will be made. If nobody says, each imagines a different way.

| Way of deciding | What a comment does | What to write at the top |
|---|---|---|
| One person decides, after listening | Informs whoever decides | "Dora decides by the 20th. Comments inform, and are not votes" |
| Consent | An objection with a reason holds the proposal | "We go ahead if nobody brings a reason to stop" |
| Vote | Counts as one | "Each shop has one vote. Simple majority" |
| Unanimity | One prevents it | "We only change if all six accept" |

Technical communities mix the ways and say which one applies. Apache prefers not to vote and keeps voting for a few cases. For changes to the code, a vote against is a veto, and a **veto without a technical justification is not valid** [@apachevoto]. The IETF refuses to count: a hundred people for and five against may not be consensus, if the objection of the five has not been answered [@rfc7282, section 6].

In most companies the first row applies, and hardly any RFC says so. The result is predictable. People who commented think they voted, count the comments that match their own and feel betrayed when the decision goes the other way. One sentence prevents the scene: **who decides, and what they will do with what they read**.

## Where this lesson stands
What goes inside each text has its own lesson: the page for one person who decides in [aula:umapagina], the record in [aula:adr] and [aula:adrmodelo], the long technical proposal in [aula:docdesenho]. The meeting summary belongs to [aula:resumoreuniao], and the one that follows a difficult conversation to [aula:acordoescrito]. The order of ideas is in [aula:piramide], and the choice of what to tell each audience in [aula:audiencia].

What stays here is what happens **between** the documents: which to choose, when to open, for how long, how to read those who did not reply, how to answer those who did and what passes from one paper to the next.

# imagine
## What the notes get right and what they hide
**Where they are right.** Each note has a different verb for the neighbour: answer, comment, know. The paper, the handwriting and the table are the same. The verb is what changes.

**Where they mislead.** The neighbour is one person, she likes you and she lives next door. If the note is confusing, she rings the bell. Six bakeries do not. Each settles the doubt alone, as best it can, and you only find out later that the answers do not match.

**What they hide.** The fourth note is missing, the one that turns up most at work: "I moved the pot. What do you think?". It looks like a question and the pot is already in the shade. The neighbour notices. The next time you ask in earnest, she will look at the pot before answering.

**Who does not appear.** The plant also belongs to your brother, who was not at home when you left the notes.

# preveja
## We predict that more time brings more replies
"Let's give it a month, so that everyone can manage." It sounds generous. Stephen Knowles, Maroš Servátka, Trudy Sullivan and Murat Genç tested the idea with 3,276 letters sent to people on the electoral roll in New Zealand. The letter asked for five minutes for a survey, and each reply earned a donation to a charity. At random, some people had one week, others one month and others no deadline [@knowles2021, p. 2 and 10 of the discussion paper].

| Deadline in the letter | Replied |
|---|---|
| One week | 6.6% |
| One month | 5.5% |
| None | 8.3% |

The month was the worst of the three [@knowles2021, p. 11]. In the first three days, 34 replies arrived in the one-week group and 21 in the one-month group [@knowles2021, p. 17]. The authors' interpretation is that a month seems to give **permission to leave it for later**, and those who leave it for later forget.

"No deadline" won, and that calls for care. The same authors recall an older study in which the opposite happened: with payment to the person themselves, 60% returned a questionnaire with a five-day deadline, 42% with three weeks and 25% with no deadline at all [@knowles2021, p. 7]. The two studies agree on one thing and disagree on another. They agree that **the middling deadline, loose and forgettable, loses to the short one**. They disagree about having none.

An RFC without a date has a problem neither of them measured: nobody knows when the choice closes. Keep to what both support. A short deadline, a written date and a reminder.

## We predict that people who were heard accept better
This prediction is right, and how right it is may surprise you. Allan Lind, Ruth Kanfer and Christopher Earley gave a task with a goal to 179 students. Some could give an opinion before the goal was set. Others only afterwards. Others could not. Those who spoke before found the procedure fairer. Those who spoke **afterwards**, when it no longer changed anything, still found it fairer than those who did not speak [@lind1990].

The result is good and dangerous. It says that being heard has a value of its own, beyond changing the outcome. And it hands over the recipe for a sham consultation: open the comments after deciding, and people will be a little more satisfied.

The recipe has a use-by date. Gerdien de Vries, Karen Jehn and Bart Terwel studied what they call **pseudo voice**: the opportunity to comment offered by someone who does not intend to consider the comment. In a Dutch health care organisation, with 137 employees and 14 managers, those who perceived pseudo voice came to speak less, and speaking less went along with more conflict inside the group [@devries2011].

Read the two studies in sequence, because they tell Gil's story. The first time, speaking after the decision even comforts. Once a person understands the game, they stop speaking, and the quarrel moves elsewhere. "If it has been decided, why ask?" is a question from someone who has already understood.

::: limite What these studies do not measure
The first is a laboratory with students and a task with no consequences. The second is a questionnaire in one organisation, and a questionnaire shows that things go together, and not which causes which. We read both only in abstract. The link between them is ours.
:::

## We predict that the list of comments shows what people think
It shows what they thought **after reading the earlier comments**. Lev Muchnik, Sinan Aral and Sean Taylor ran an experiment on a news site where people vote on comments. On more than 100,000 posts, the site's team gave, at random, a first positive vote, a negative one or none. The false positive inflated the score that followed. The false negative had little lasting effect [@muchnik2013].

In a shared document, the first person to comment plays the part of that vote. If it is the director, with an "I like it", you have bought yourself a queue of agreement.

There is a second distortion, an older one. Li Lu, Connie Yuan and Poppy McLeod gathered 65 studies on groups in which each person knows something the others do not. Groups talk far more about what **everyone already knows** than about what only one person knows. When the good answer depends on those separate pieces, they find it eight times less often than groups in which everyone knows everything [@lu2011].

It would be nice to say that writing solves this. The same review does not allow it: talking by computer or face to face **did not change** either the amount of exclusive information that came out or the quality of the decision [@lu2011]. Paper alone does not draw out what only Marlene knows. The question does: "what happens to the early-morning order in your shop?".

Two measures follow. Ask for the replies **before showing the others'**, at least in the first round. And put to each person the question that only they can answer.

## We predict that a field filled in was thought about
The section "Break it on purpose" in the first pass showed the record with the decision "to be defined". It is the most common prediction of people who create templates: if the field exists, someone will think about it. The lesson [aula:adr] brings the measure of this in Brazilian government, with analyses in which every alternative was present and hardly any had its risk assessed. What matters here is the RFC version: **the "open questions" field filled in with "none"**. Whoever writes "none" is saying, without meaning to, that the text is a notice.

# rodar
## What silence means depends on who was silent
At the deadline, four bakeries have replied and two have not. What do the two think? The honest answer is a sum with three questions: did the person **see** the text and have time, would they **speak** if they disagreed, would they **speak** if they agreed.

The program does the sum for three situations. The numbers are invented. In all of them, before opening the RFC, you estimate that 40% of people would disagree with the proposal. Then the person is silent. What should you estimate now?

```python rodar
def disagrees(before, saw, against, for_it):
    quiet_against = before * (1 - saw * against)
    quiet_for = (1 - before) * (1 - saw * for_it)
    return quiet_against / (quiet_against + quiet_for)


cases = [
    ("technical list", 0.95, 0.90, 0.30),
    ("4 a.m. bakery", 0.40, 0.50, 0.20),
    ("the boss wrote it", 0.90, 0.15, 0.50),
]
print("before opening: 40% disagree")
for name, saw, against, for_it in cases:
    p = disagrees(0.40, saw, against, for_it)
    print(f"{name:17} silent: {p:3.0%} disagree")
```

**On the technical list**, almost everyone reads and those who disagree speak. Silence brings the chance of disagreement down from 40% to 12%. This is Apache's world, where to be silent is to consent.

**At the bakery that opens at 4 a.m.**, the person may not even have seen it. Silence teaches almost nothing: from 40% to 37%. Whoever reads "no reply, so they agree" is making the information up.

**When the boss wrote it**, everyone saw it, those who liked it praised it and those who did not swallowed it. The chance of disagreement **rises**, from 40% to 51%. There, silence is a warning.

```svg alt="Three bars. Before, all at 40 per cent disagreement. After the silence: technical list 12, four a.m. bakery 37, text by the boss 51" legenda="The dashed line is what you thought before opening. The bar is what the silence should make you think. The same lack of reply lowers, keeps or raises the doubt."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="46" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">technical list</text><rect x="20" y="56" width="64.80000000000001" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="92.80000000000001" y="75" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">12%</text><text x="20" y="112" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">4 a.m. bakery</text><rect x="20" y="122" width="199.8" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="243.8" y="141" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">37%</text><text x="20" y="178" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">the boss wrote it</text><rect x="20" y="188" width="275.40000000000003" height="26" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="303.40000000000003" y="207" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">51%</text><path d="M236.0 34V222" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="236.0" y="24" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">before: 40%</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">disagree, after the silence</text></svg>
```

::: teorema When silence is a sign of disagreement
Let $c$ be the chance that the person disagrees before reading, with $0 < c < 1$. Let $v$ be the chance that they see the text in time, $d$ the chance that they reply if they saw it and disagree, and $e$ the chance that they reply if they saw it and agree, with $v > 0$ and $vd$, $ve$ less than 1. Silence lowers the chance of disagreement if $d > e$, leaves it unchanged if $d = e$ and raises it if $d < e$.
:::

::: demonstracao
Someone who disagrees is silent with chance $1 - vd$. Someone who agrees is silent with chance $1 - ve$. Both are positive. By Bayes' rule, the ratio between the chances of disagreeing and agreeing, after the silence, is
$$ \frac{c}{1-c} \cdot \frac{1 - vd}{1 - ve} $$
The first factor is the ratio from before. The whole change is in the second. It is less than 1 when $1 - vd < 1 - ve$, that is, when $vd > ve$. Since $v > 0$, this is the same as $d > e$. The other two cases follow in the same way. The chance grows together with the ratio, which completes the proof.
:::

The theorem takes silence out of the territory of opinion. **To be silent is only to agree when those who disagree speak more than those who agree.** And when $v$ is small, both terms stay close to 1, and silence says almost nothing in either direction.

It also explains the two traditions in the table of the first part. Apache can treat silence as consent because it speaks to contributors who follow the list, in a place where disagreeing is expected. Its rule comes with a condition: whoever proposed has to be ready to listen if someone objects [@apache]. The IETF asks in another way. Instead of "does everyone agree?", it suggests "can anyone not live with this?" [@rfc7282, section 2]. It is a way of raising $d$: the question goes looking for whoever disagrees.

Brazilian law chose a similar middle ground. In the Civil Code, silence counts as agreement **when circumstances or usage allow it** and the law does not require an express declaration [@codigocivil, art. 111]. Without an agreed custom, to be silent is not to sign.

On Monday, this becomes a line at the top of the RFC. Choose one and write it:

- "Anyone who does not reply by 14 May agrees." Use it with people you know have read it.
- "I need a yes or a no from each shop." Use it when a missing reply tells you nothing.
- "Silence does not count as agreement. I will call whoever does not reply." Use it with those who have less time or less power.

## A week with a reminder beats a month without one
The New Zealand experiment showed that attention falls fast. A small model says what to do about it. The person receives the RFC and, on the first day, replies with a 10% chance. Each day attention falls to three quarters of the previous day's. A reminder brings attention back to the start. The numbers are invented.

```python rodar
def replies(days, reminder=None, chance=0.10, keeps=0.75):
    missing, attention = 1.0, 1.0
    for day in range(1, days + 1):
        if day == reminder:
            attention = 1.0
        missing *= 1 - chance * attention
        attention *= keeps
    return 1 - missing


print(f" 7 days, no reminder        {replies(7):4.0%}")
print(f"14 days, no reminder        {replies(14):4.0%}")
print(f"45 days, no reminder        {replies(45):4.0%}")
print(f" 7 days, reminder on day 5  {replies(7, 5):4.0%}")
print(f"14 days, reminder on day 11 {replies(14, 11):4.0%}")
```

Going from 7 to 45 days gains 4 points. A reminder on the fifth day gains 11. **The extra time buys little; the second message buys a lot.**

::: teorema An infinite deadline does not guarantee a reply
If the chance of replying on day $t$ is $p\,r^{t-1}$, with $0 < p < 1$ and $0 < r < 1$, then the chance of ever replying, however long the deadline, is no more than $p/(1-r)$.
:::

::: demonstracao
The chance of replying on one of the days is at most the sum of the chances of each day, because the chance of a union does not exceed the sum. The sum $p + pr + pr^2 + \cdots$ is geometric and equals $p/(1-r)$. A finite deadline adds fewer terms, all positive, and stays below the same value.
:::

With $p = 0.10$ and $r = 0.75$, the ceiling is 40%. The model reaches 34% and stops. Whoever needs more than that has to move $p$, with a more direct question, or $r$, with a reminder.

The Brazilian law on agencies asks for at least 45 days [@lei13848, art. 9, § 2]. The sum above does not say the law is wrong. Those who respond to a public consultation sometimes have to commission a study, gather members and write ten pages. The model holds for five-minute replies. **The deadline should fit the work the reply takes**, and not how important the subject is to you.

::: limite What the model leaves out
People put the date in their diary, reply on the last day and talk to one another. In the experiment, there was a small rise in replies near the end of the one-month deadline [@knowles2021, p. 16]. The program ignores all of this. It serves to compare "more days" with "one more message".
:::

## Too early kills the proposal, too late kills the comment
When should you open the RFC? There is a Brazilian study that looked at this patiently. Leandro Carneiro analysed more than twenty years of public consultations at Anatel, the telecommunications agency, comparing the text that went out to consultation with the text approved in the end. That is 1,436 consultations and 77,301 contributions [@carneiro2024, p. 121 and 122].

He found a tension any team will recognise.

**Opened early**, the immature proposal risks dying. Many of the consultations that were shelved carried texts that were still raw or a sharp change of course, used as a test of an idea [@carneiro2024, p. 189]. The yearly average of consultations that came to nothing was 10.3% between 1999 and 2013 and 1.5% between 2014 and 2020 [@carneiro2024, p. 141].

**Opened late**, the mature proposal hardly changes. With each round of debate there is more accumulated effort and going back costs more. Over the years, the approved text became more and more like the text that had gone out to consultation [@carneiro2024, p. 189].

The agency answered the tension by creating an earlier stage: a call for input, in which it asks about the problem before a draft exists. It is the first row of this lesson's table of documents. The author records the price: two rounds take longer, and the second meets a text that resists more [@carneiro2024, p. 145].

```svg alt="A scale from raw to finished. On the left, questions without a proposal. In the middle, the RFC with a proposal and doubts. On the right, the notice. A green band marks the middle as the place of the RFC" legenda="The further right, the more it costs to change the text. Before the green band, ask about the problem. After it, announce. The RFC lives in the middle, where there is already something to discuss and it can still change."
<svg viewBox="0 0 400 208" font-family="system-ui"><rect width="400" height="208" fill="#0f1419"/><rect x="136" y="20" width="128" height="146" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="70" y="50" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">ask</text><text x="70" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">no proposal</text><text x="70" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">it may die</text><circle cx="70" cy="136" r="9" fill="#6aaeff"/><text x="200" y="50" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">RFC</text><text x="200" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">a proposal</text><text x="200" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">and doubts</text><circle cx="200" cy="136" r="9" fill="#34d399"/><text x="330" y="50" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">announce</text><text x="330" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">it is ready</text><text x="330" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">it won't change</text><circle cx="330" cy="136" r="9" fill="#fb8b8b"/><path d="M20 136H376" stroke="#a9b7c6" stroke-width="3"/><path d="M388 136l-13 -7v14z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 136H376"/></circle><text x="20" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">raw</text><text x="380" y="192" font-size="15" fill="#a9b7c6" text-anchor="end">finished</text><text x="200" y="192" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">change is still cheap</text></svg>
```

From this comes a test of two questions, which is ours. **Do I already have a proposal someone could turn down?** If not, send a call for information. **Is there a comment that would make me change?** If not, send a notice. When both answers are yes, it is time for the RFC.

::: limite What one agency does not prove
The improvement after 2013 coincides with a large internal reorganisation, and the author himself discusses both causes [@carneiro2024, p. 141-142]. The study compares texts by computer program, and similar words are not the same as similar meaning. The step from the agency to your team is ours.
:::

## How many papers the choice deserves
The three documents cost days. The first pass said to use them when the choice is expensive to undo. It is possible to be more exact with four numbers, which you can estimate in a minute:

- $h$, the chance that there is a problem you do not see and someone outside does;
- $a$, the chance that this person speaks, if you ask;
- $D$, the cost of finding the problem later;
- $C$, the cost of asking, adding up the writing, everyone's reading and the waiting.

Asking pays when $h \cdot a \cdot D > C$. The table uses hours of work and invented numbers.

| Choice | $h$ | $a$ | $D$ | Expected gain | $C$ | What to do |
|---|---|---|---|---|---|---|
| One format for six shops | 50% | 60% | 200 | 60 | 25 | RFC, memo and record |
| Changing the packaging supplier | 30% | 60% | 60 | 11 | 25 | Memo and record |
| File names in one team | 20% | 80% | 5 | 1 | 8 | A two-line record |
| One format, with the shop silent out of fear | 50% | 10% | 200 | 10 | 25 | Mend the fear first |

The last row is the one that teaches. The problem is the same size as in the first, and the RFC stops being worth it because **nobody will speak**. The conclusion is not to decide alone. It is to change the channel: call, visit the shop at 5 a.m., ask someone they trust.

The sum forgets what does not fit in hours. A person affected has a reason to be heard even if they add no information. The court that examined the London case, told in "Break it on purpose", separates the two reasons: consultation improves the decision and avoids the sense of injustice of whoever will bear it [@moseley2014, § 24]. The formula only sees the first.

## Two weeks, day by day
The calendar is our suggestion. It brings together the short deadline, the reminder, the announced tendency and the table of answers.

| Day | What happens | Who does it |
|---|---|---|
| 1 | The RFC goes out with state, reason, options left aside, open questions and date | The author |
| 1 | A private question to each person who knows something only they know | The author |
| 2 to 4 | Replies reach **only the author**, so that nobody copies anybody | Those who comment |
| 5 | All are published together. The reminder follows | The author |
| 5 to 8 | Open conversation about what has been published | Everyone |
| 9 | A call to those who have not replied | The author |
| 10 | "This is the tendency. Who sees a reason against it?" | The author |
| 13 | A memo to whoever decides, with the unsolved objection | The author |
| 15 | Decision, record and table of answers come out **on the same day** | The decider and the author |

That is about three hours of writing for the person proposing and half an hour for each person commenting. If that seems a lot, go back to the previous table: perhaps the choice only calls for a record.

## What happens to a thousand real proposals
The Go programming language receives proposals in public and keeps them all. Masanari Kondo and colleagues studied 1,091 of them. When the data were collected, 448 had been declined and 337 accepted; the rest were waiting or under discussion [@kondo2025, p. 1 and 3].

Three numbers help to calibrate your expectations.

- **Declining is normal.** There were more declines than acceptances. A process in which everything passes is deciding somewhere else.
- **A month is the middle.** Half the declines came within 31 days, and half the acceptances within 37. A quarter took more than three months [@kondo2025, p. 4].
- **Deadlock is rare.** "No consensus" explained 5.8% of the declines. The most common reasons were an unfeasible proposal, at 22.8%, and a proposal overtaken by another or stalled, at 18.1%. Another 10.3% already had an alternative, and 8.7% were duplicates [@kondo2025, p. 5].

The last item is a compliment to the archive. Almost one in five declines happened because the answer **already existed** somewhere. The document that sets out the process lists among its goals keeping old proposals findable, so that work is not repeated [@goproposta].

The Go process has one more piece worth copying. Before the decision, the group changes the state to "likely accept" or "likely decline" and says so. A week then begins for someone to bring something new. If nothing changes, the decision comes out [@goproposta]. The person who was going to disagree finds out the tendency **while they can still speak**. It is the same idea as the warning that an agreement is ending, which the lesson [aula:expectativa2] found at the Central Bank.

For Saulo, it would go like this on 14 May: "Comments have closed. The tendency is to adopt the format, with a new field for party orders. If you see a reason not to do this, tell me by the 18th".

# linhas
## Four conditions for a request for comments to be real
In 1985, an English barrister argued before a judge that a consultation only has content if it meets four conditions. The case was the closure of two schools. The judge accepted. Twenty-nine years later, the Supreme Court of the United Kingdom endorsed all four, remarking that it is hard to see how any of them could be improved [@moseley2014, § 25].

They are four lines, and they serve as a ruler for the three in Saulo's RFC.

| Condition | What it protects | In the bakeries' RFC |
|---|---|---|
| The proposal is still being formed | Speaking before it is settled | "Proposal", and not "from June it will be like this" |
| There are enough reasons to respond intelligently | Understanding what is at stake | The reason and what was left aside: **missing** |
| The time is adequate | Being able to reply | 14 May, for shops that open at 4 a.m. |
| The replies are conscientiously taken into account | Not talking to the wall | The list of answers: **missing** |

The text received in the first pass had a proposal, open questions and a date. It passes the first condition and perhaps the third. The other two depend on lines it does not have: **why this, and not something else** and **what I will do with what you say**.

The court added two remarks that hold for any team. The level of detail depends on who is being consulted: a local authority understands a drier text than residents in economic difficulty do. And the demand is higher when you are about to **take away** something the person already has than when you are about to withhold something new [@moseley2014, § 26]. Marlene loses the way of ordering she knows. She deserves more explanation than someone who is about to gain a screen.

## The first sentence carries the request
Five openings for the same subject. Read only the first column and try to say what the reader does.

| Confusing opening | What it wants to be | Opening rewritten |
|---|---|---|
| "Please find material on orders." | Call for information | "I want to understand how your shop takes orders today. Three questions, by Friday." |
| "Sharing a proposal for alignment." | RFC | "This can still change. I need your objections by 14 May, especially about party orders." |
| "As discussed, for your awareness." | Memo | "I ask you to approve the single order format by the 20th. It costs 40 hours of work." |
| "We hope to count on everyone's cooperation." | Notice | "It is decided: from 1 June orders arrive in the single format. What changes for you is below." |
| "Minutes of the definition on orders." | Record | "On 20 May we decided to use a single format, because three formats were causing delivery errors." |

The openings on the left have one thing in common: they are **polite and ask for nothing**. "Alignment", "awareness" and "cooperation" avoid the verb. The reader has to guess, and guessing takes work and carries risk.

Those on the right say three things: the state, the request and the date. The notice seems drier. It is also the most respectful of the five, because it does not pretend there is a choice that does not exist.

## Answer every comment in a public table
The fourth condition asks for replies to be conscientiously considered. How does someone outside know they were? The Brazilian law on agencies created a visible proof: the position on the contributions is published [@lei13848, art. 9, § 5]. A team can do the same with five columns.

| Who | What they said | Answer | Reason | Where it changed |
|---|---|---|---|---|
| Shop 2, counter | There is no place for party orders | Accepted | They are a third of Saturday's orders | Field "date of the event" |
| Marlene, shops 3 and 4 | Will convert the old orders, if someone shows her once | Accepted | Settles question 1 | Section "conversion" |
| Gil, shop 2 | Had it not been decided? | Explained | The first version said it had. That was my mistake | Note at the top |
| Ivone, shop 1 | Has already started to change | Explained | She can keep it; the final format comes out on the 20th | Nowhere |
| Shop 6 | The early-morning order closes before the system opens | Accepted in part | The system's hours do not change now; paper is valid until 6 a.m. | Section "exceptions" |
| Shop 4, till | Wanted to use the old spreadsheet | Declined | It was dropped in record 3, because of version errors | Nowhere |

Four answers are enough for almost everything: **accepted**, **accepted in part**, **declined** and **explained**. Each carries a reason. The column "where it changed" prevents the most cowardly answer, "thank you, we will consider it".

The IETF's rule helps with the hardest row, the one that declines. An issue raised has to be **addressed**, and addressing it does not oblige anyone to accommodate it. The group may recognise that the flaw exists, conclude that mending it is not worth the price and go ahead. What it cannot do is go ahead without having answered [@rfc7282, section 3]. The same document warns that "forget it, do what you want" is not agreement: the person has given up, and the objection is still unanswered [@rfc7282, section 2].

## The sheet for those who comment
Half the work belongs to those who read, and nobody teaches that half. A useful comment says which type it is, because each type calls for a different answer.

| Type | Example | What the author should do |
|---|---|---|
| Missing fact | "We close the till at 8 p.m., and the order arrives at 9 p.m." | Correct the text |
| Objection with a reason | "This doubles the early-morning work, because the paper will be typed up later" | Change it, or explain why not |
| Preference | "I liked the spreadsheet better" | Note it; no need to change |
| Question | "Who will teach me to use it?" | Answer in the text, for everyone |
| Support | "It works for my shop" | Thank them, and ask whether there is a catch |

Three habits help those who comment.

1. **Say whether you can live with it.** "I don't like it, but it works here" and "I cannot operate like this" sound alike in a text and call for opposite things. The IETF's question, about what someone cannot accept, also serves the person writing the comment [@rfc7282, section 2].
2. **Bring the case, and not the rule.** "Last Saturday, at 5.10 a.m., Dona Cida ordered two cakes" is worth more than "the process is inadequate".
3. **Speak about what only you can see.** Saying what the others have already said adds one voice, and the twentieth voice teaches little.

The person proposing can send the table along with the RFC. It eases the hesitation that the 1969 note already feared: someone with a small fact finds out that small facts count.

## How far the text can change before you need to ask again
The comments worked and the proposal changed. The bakeries commented on one text and will receive another. Do you need to reopen?

Always reopening never ends. Never reopening allows everything to be swapped once people have left the room. A rule in three questions, which is ours:

1. **Would someone who stayed silent have spoken, if they had seen this version?** Paper until 6 a.m. only affects the shop that asked for it. Do not reopen; tell people.
2. **Does the change take something from someone that the earlier version kept?** If the new text ends Sunday deliveries, reopen for those who deliver on Sundays.
3. **Has the reason changed?** If the proposal was to reduce errors and is now to reduce cost, it is another proposal.

When an answer is "yes", reopen **only the new part and only for those it reaches**, with a short deadline. When all three are "no", send the final version with the list of what changed.

The British Supreme Court decided a neighbouring point in the same case. During the consultation, central government announced a grant that changed the figures a little, less than five weeks before the end. The local authority did not tell residents. The court held that it was not obliged to reopen for that, because the news did not add a possibility substantially different from those that should already have been in the text [@moseley2014, § 32]. The court's question is a good one for an RFC: **does the news open a road nobody had seen, or does it change the price of a road already known?**

## What passes from one paper to the next
The three documents tell the same choice at different moments, and the temptation is to copy. Each passage leaves something behind and requires something new.

| Passage | Take | Leave behind | Add |
|---|---|---|---|
| RFC to memo | The final proposal, the strongest unsolved objection, who was not heard | The conversation, the comments accepted | Recommendation, price and deadline for the decision |
| Memo to record | The choice, the reason, the option turned down | The argument meant to convince | Date, who decided, the consequence accepted, when to review |
| Record to the next RFC | The old reason, with its date | The certainty that it still holds | What has changed since then |

The most important cell is in the first row: **the strongest unsolved objection**. It is what the decider most needs to know and what the author least wants to tell. A memo that says "the bakeries were consulted" hides the information that the consultation took two weeks to produce.

The second cell that tends to be missing is "who was not heard". The shop that did not pick up the phone has to appear in the text that goes to the board. The decider may think it does not matter. They cannot be left not knowing.

## The three texts, in full
The case is fictional and the numbers are invented. Notice how the size falls and the verb changes.

::: exemplo RFC, version 2, of 5 May
**State: open. It can still change. Comments by 14 May.**

**Proposal.** A single order format for the six bakeries, inside the till system.

**Why now.** Record 9 told us to use the till system, and each shop fills it in its own way. Today there are three formats. In April, 23 deliveries went wrong, and 15 of them came from orders copied from one format to another.

**What we left aside.** Staying as we are: the error continues. A single spreadsheet: we tried it, and it was dropped in record 3 because each shop used a different version. Hiring someone to copy: it costs more than the errors.

**Open questions.** Who converts the old orders? What is missing from the format for your shop? What happens to orders placed out of hours?

**What I will do with your reply.** I will publish them all on this page by the 16th, with what changed and what did not, and why. Silence does not count as agreement: I will call those who do not reply.

**Who decides.** Dora, from the board, by 20 May.
:::

::: exemplo Memo, of 17 May
**To Dora. I ask for your decision by 20 May.**

I recommend adopting the single format from 1 June. It costs 40 hours of work, most of it to convert old orders. If it prevents the copying errors, that is about 15 fewer wrong deliveries a month.

**The objection I did not solve.** Two shops take orders before the system opens. I propose accepting paper until 6 a.m., which keeps part of the problem.

**Who was not heard.** Shop 5. I called twice and nobody answered. It also opens at 4 a.m.

**If you say no**, we carry on as today and I come back in August with a count of errors.
:::

::: exemplo Record 10, of 20 May
**State: in force. Supersedes record 9.**

**Context.** Record 9 chose the till system without fixing the format, and three appeared. 15 of April's 23 wrong deliveries came from copying between them.

**Decision.** A single format, in the till system, from 1 June. Paper accepted until 6 a.m.

**Turned down.** A single spreadsheet, for the reason in record 3. Staying as we are.

**Consequences.** 40 hours of conversion. Orders on paper go on being copied by hand.

**Review if** wrong deliveries from copying pass 5 in a month, or if the system starts opening at 4 a.m. Decided by Dora. Discussion in the RFC of 5 May.
:::

The record is less than half the size of the RFC. In return, it has two lines neither of the others had: what it supersedes and what would make it change.

## The two texts that were missing: before the proposal and after the decision
The full sequence has five papers, and the first and the last tend to be forgotten.

::: exemplo Call for information, of 22 April
**State: there is no proposal yet.** I want to understand why 23 deliveries went wrong this month. Three questions, five minutes, by Friday.

1. Tell me about the last order that went wrong in your shop. What happened, step by step?
2. At what times do orders arrive, and by what route?
3. What should I ask that I have not asked?

I have decided nothing. If a proposal comes out of this, you will receive it to comment on.
:::

Question 1 asks for a case, and not an opinion. Question 3 is the shortest and the one that yields most: that is how the early-morning order would have come up, three weeks sooner. And the last sentence separates this paper from the next, so that nobody thinks the matter is already moving by itself.

::: exemplo Notice, of 20 May
**State: decided.** From 1 June, orders arrive in the single format, in the till system.

**What changes for you.** A new field for the date of the event. Old orders will be converted by 28 May, by Marlene and me.

**What does not change.** Orders on paper are still valid until 6 a.m.

**Why.** Fifteen of April's 23 wrong deliveries came from copying between formats. The discussion and the answers to each comment are in the RFC of 5 May.

**If it goes wrong in your shop**, call me the same day. On 1 July I will publish the count of errors.
:::

The notice does not ask for an opinion, and even so it gives the person two things: a channel for the problem and a date on which the result will be shown. **Owning that it is decided is not the same as closing your ears.**

## When to reopen a recorded decision
The first pass ended with someone wanting to go back to the spreadsheet. The answer was: if the reason no longer exists, write an RFC. The rule has a well-known formulation. John Ousterhout, a professor who founded two companies, proposes not reconsidering a decision **unless there is significant new information**. Without it, the new discussion is likely to reach the same place and spend everyone's time [@ousterhout]. The Go process adopts the same rule for proposals already decided [@goproposta].

He insists on the other side as well. Decisions made with little information sometimes come out wrong, and one that nobody corrects can be catastrophic [@ousterhout]. The rule does not protect the decision. It protects the reason.

What happens to those who come back with nothing new? Among the declined Go proposals, 14.7% reappeared. Of those that reappeared, more than half were declined again, and about a quarter were accepted [@kondo2025, p. 4]. Coming back pays off for one in four. The research did not separate those who brought new information. It would be the first thing to check.

That is why the "review if" in record 10 has a number and a fact. It says beforehand **what information reopens the conversation**. Whoever wants the spreadsheet back knows what they need to show.

# quebre
## The consultation that hid the choice
In 2012, the British government handed local authorities the task of creating their own council tax relief for poor families, and cut by about 10% the money that paid for it. Haringey, in London, proposed passing the bill on to those who received the relief. The law required it to consult those concerned first.

The authority did many things right. It delivered the document by hand to the 36,000 homes that received the benefit. It enclosed a questionnaire and a prepaid envelope. It gave from 29 August to 19 November. The letter said: "be heard, have your say" [@moseley2014, § 10, 12, 16 and 17].

The problem lay in three words of the letter: **"this means that"**. The government cut the money, and this means that your relief will go down. It did not mean that. The authority could raise the tax, cut services or use its reserves. An internal report mentioned the option of absorbing the cut and rejected it. The consultation document did not say that other ways existed, or why they had been left aside [@moseley2014, § 9, 17 and 19].

The questions in the questionnaire followed the same line. They asked **how** to share the loss among the poor, and not **whether** the loss should fall on them [@moseley2014, § 21].

Back came 1,251 questionnaires and 36 letters and messages. On the first question, 43% agreed and 44% disagreed. Some people suggested the hidden ways: at least ten spoke of cutting services and at least eleven of raising the tax [@moseley2014, § 22]. An anti-poverty campaigner wrote asking why the cut could not be absorbed, as other authorities were doing. The authority's reply was to ask which group he wanted to protect, and with whose money [@moseley2014, § 22].

In 2014, the Supreme Court held the consultation unlawful, unanimously. Fairness called for a brief reference to the other ways and to the reason each was turned down. Birmingham, with a similar proposal, had done this in a few lines, and the court quoted its text as fair [@moseley2014, § 29 to 31].

What to take to any RFC:

- **Look for the "this means" in your text.** There is almost always a choice of yours hidden there. "The supplier has ended support, which means we will migrate in June" skips three questions.
- **A long deadline and delivery by hand do not mend a narrow question.** Of the four conditions, the second failed, and that was enough.
- **Say what you turned down, in one line per option.** The cost is small. The court said so in as many words: it would not have been onerous [@moseley2014, § 30].

```svg alt="Two paths from the funding cut. In the letter, an arrow leads only to losing the relief. In the ways the court listed, four arrows: reduce the relief, raise the tax, cut services and use reserves" legenda="On the left, what residents read. On the right, the ways the court listed. The dashed boxes are the ones left out of the letter."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="100" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">in the letter</text><text x="300" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">what existed</text><rect x="16" y="38" width="168" height="36" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="100" y="61" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">funding cut</text><rect x="216" y="38" width="168" height="36" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="300" y="61" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">funding cut</text><path d="M100 74V116" stroke="#a9b7c6" stroke-width="3"/><path d="M100 126l-7 -12h14z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M100 74V120"/></circle><text x="110" y="102" font-size="15" fill="#fb8b8b" text-anchor="start">"means"</text><rect x="16" y="128" width="168" height="36" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="100" y="151" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">less relief</text><path d="M222 74V246" stroke="#a9b7c6" stroke-width="2.5"/><path d="M222 108H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="90" width="152" height="36" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="308" y="113" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">less relief</text><path d="M222 154H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="136" width="152" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="308" y="159" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">higher tax</text><path d="M222 200H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="182" width="152" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="308" y="205" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">cut services</text><path d="M222 246H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="228" width="152" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="308" y="251" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">use reserves</text></svg>
```

::: limite What the case does not prove
The court judged whether the consultation was lawful, and not whether the decision was good. It also refused to order the consultation to be repeated two years later [@moseley2014, § 33]. One of the judges noted that there is no general duty to consult, and that the requirements change with the law and the context [@moseley2014, § 35 and 36]. A private company is not under this rule. We use the case as a ruler for honesty, and not as law.
:::

## Many identical comments weigh little, and that can be defended
If a comment were a vote, organising a campaign would settle it. Steven Balla and colleagues examined what happened to more than a thousand campaigns of identical messages sent to the United States environmental agency between 2012 and 2016 [@balla].

The agency replied: 81% of the campaigns analysed in detail appear in the response documents, almost the same as the 79% of comments from organisations. It changed little. Measuring on how many points the final rule moved in the direction requested, the average was 0.42 for organisations and 0.26 for campaigns, a difference that did not hold in all of the study's calculations [@balla, p. 13-15 of the discussion paper]. And the **size** of the campaign made no difference at all: a thousand or a hundred thousand messages met the same fate [@balla, p. 17].

The authors' explanation is that the campaigns carry feeling and little new technical or legal information [@balla, p. 19]. There are two readings, and both deserve space.

**In the agency's favour.** Ten thousand people who send the same sentence bring one fact: many people care. The fact does not say whether the emission limit should be 5 or 7.

**Against it.** If only what comes in technical language counts, only those who can pay for it are heard. Brazil has numbers on this. At the insurance agency, between 2019 and 2023, 37% of the contributions from regulated companies were accepted and 18.3% of those from interested individuals [@mdic2025, p. 84]. The same report cites research on Anatel in which contributions written in vocabulary similar to the agency's own were more likely to be accepted [@mdic2025, p. 83].

The second finding is more troubling than the first. **The way of writing works as a pass.** In the bakeries' RFC, "the early shift can't do it" is worth as much as "there is an operational window incompatibility". Whoever receives has to translate what arrived, instead of waiting for it to arrive translated.

## Eighteen million comments nobody made
In 2017, the United States communications agency proposed repealing the net neutrality rules and opened the proposal to comments. More than 22 million arrived. An investigation by the attorney general of New York State concluded that nearly **18 million were fake** [@nyag2021, p. 3].

The fakes came from both sides. Broadband companies paid 4.2 million dollars for a campaign in favour of the repeal. The firms hired used the names and addresses of people who had never been asked, in more than 8.5 million messages. The attorney general found no evidence that the companies knew of the fraud, and said that they ignored warning signs. On the other side, a 19-year-old student sent more than 7.7 million on his own, with identities generated by a program [@nyag2021, p. 4 to 6].

The aim of the paid campaign is written in an internal document: to give the decision **cover** [@nyag2021, p. 4]. It is a word to remember. A process that counts comments creates a market in comments. A process that answers reasons offers little profit to those who manufacture names, because a thousand copies of one reason receive one answer.

In your team nobody will buy eight million names. The small version exists: three colleagues who have agreed to write "I agree" in the first hour. The defence is the same. Read reasons, and not scoreboards.

## Replying became law, and the routine changed
What makes an organisation answer those who commented? Goodwill explains part of it. Carneiro counted: of the 77,301 contributions Anatel received in the period he studied, 47.6% got an answer. The law that requires a reply is from 2019, and the consultations analysed begin twenty years earlier [@carneiro2024, p. 121 and 122]. The answer varied a great deal by department: in some units, less than 15% [@carneiro2024, p. 124].

In the electricity sector, Marcos Tomazini examined 1,077 hearings and consultations at Aneel, the electricity agency. Among the 189 consultations, 71 had neither an analysis of the contributions nor a published rule: 37.6%. Among the 888 hearings, the proportion was 9.5% [@tomazini2021, p. 53].

A diagnosis commissioned by the federal government and the Inter-American Development Bank listened to people who work in the agencies. A civil servant at Anatel said that the system had always had a field for replying, and that many consultations ended up without an answer because there was no obligation. When the law came, replying entered a **checklist** that is gone through every time a rule is approved [@mdic2025, p. 24].

The lesson is modest and good for a team. The field existed and nobody filled it in. What changed was a step with a date, tied to an event that already happened. If you want replies to comments, put "publish the table of answers" on the same list as "announce the decision", and not in a stray reminder.

::: limite Numbers that count acts, and not quality
A one-line reply counts as a reply. The three works measure whether there was a response, and not whether it was good. The dissertation on Aneel uses the agency's own data, and what it calls a lack of analysis may include processes still under way.
:::

## When the big decision does not go through paper
The opposite error to too many documents is the decision nobody wrote down. In 2004, a British commission examined the use of intelligence before the Iraq war. One of its conclusions dealt with the way of deciding: the **informality** and the restricted character of the procedures risked reducing the scope for informed collective political judgement. The risk was greater, it said, on a subject where the facts are hard to come by [@reinounido2005, p. 10 and 11].

The government's response is almost a lesson in documents. In future cases, a small group of this kind would work as a formal committee. And the secretariat's job includes preparing **papers and minutes**, making sure that the views of those who should be heard are considered and that discussions are recorded and distributed to those who need to act [@reinounido2005, p. 11].

Notice when paper is missed. If the facts are clear, a conversation will do. When they are uncertain, the text forces you to separate what is known from what is assumed, and gives someone outside the room the chance to say "this is not right". The more uncertain the decision, the more it needs a document, and the more people will say there is no time.

::: limite The reading comes from one side
We read the commission's conclusion inside the document in which the government responds to it, and not the full report. The document tells what the government promised, and not whether it kept the promise.
:::

## Six ways the process becomes decoration
The names are ours.

- **The farewell RFC.** The program is already finished, and the text goes out to satisfy the rule. Test: if everyone disagreed, would anything change?
- **The eternal RFC.** With no date and no owner, it receives comments for months. Nobody decides, and the version that counts is the one someone built.
- **The memo in copy.** It goes to eleven people, "for decision". Each thinks another will reply. A memo has **one** recipient.
- **The victory record.** It tells why the choice was self-evident and does not mention who disagreed. A year from now, those who disagreed will tell the story differently.
- **The toll.** Every change requires all three papers, from swapping the database to the colour of the button. People learn not to call things changes.
- **The rubber-stamp reply.** "We thank you for the contribution, which will be considered" on every row of the table. It is worse than silence, because someone spent time pretending.

The toll deserves a counterweight. The Go process lists cases that are **exempt** from a proposal, such as internal changes nobody outside can see [@goproposta]. Write your list of exemptions before you write the template.

## Who the text leaves outside
**Those with no time to read.** The two shops that open at 4 a.m. are not uninterested. The timing of the request was chosen by someone who works from 9 to 6.

**Those who find writing difficult.** A process held only in writing measures the writing along with the idea. Offer another route, such as a call or a voice message, and **transcribe** the reply into the table, with the name, if the person wishes.

**Those who read in another language.** People who arrived in the country recently, or who work in a branch abroad, reply less and more briefly. That does not measure how much they care.

**Those who are afraid.** Disagreeing in writing leaves a trail. Say who reads it and how long the text is kept, and accept an objection without a name, delivered by someone else.

**Those who are not even on the list.** The customer who orders the party cake will not comment on the bakeries' RFC. Someone has to write their line. The lesson [aula:audiencia] deals with who is left off the mailing list.

## A machine can tell you that your proposal will be declined
Kondo and colleagues asked another question of the Go proposals: can a language model predict the decline? Reading the proposal and the discussion, it reached an accuracy measure of 0.88, on a scale where 1 is perfect. Reading only the proposal, before any comment, it fell to 0.67 [@kondo2025, p. 2].

The authors see in it a help for triage. There is a better use and a worse one. The better is before sending: ask the machine for the most likely reasons for a decline and answer them in the text. The worse is to let it decide what deserves to be read. The model learned from what **has already been declined**. The proposal that changes the course of a project tends to resemble the ones it never accepted.

The gap between 0.67 and 0.88 brings good news to those who write RFCs. What most helps to predict the end is the conversation, and the conversation only exists if someone asks.

# agora
## Exercises, from the first line to the proof
::: exercicio 1. Which document is this?
State where the choice stands and what the reader can do. (a) "Please note that the canteen now closes at 2 p.m." (b) "We are trying to understand why Monday deliveries run late. What do you see from there?" (c) "I propose changing the on-call rota. I will change whatever is needed until Friday." (d) "We chose the 12-hour rota because the 8-hour one left the early hours uncovered." (e) "I propose the 12-hour rota, which starts on Monday. Suggestions are welcome."
:::
::: solucao
(a) Decided; a notice. The reader complies or contests it. (b) No proposal; a call for information. They say what they know. (c) Open; an RFC. They can change the proposal until Friday. (d) In force; a record. They understand the reason. (e) The impostor: the choice is decided, and the text pretends it is open. Mend it in one of two ways. Either "it starts on Monday, and in a month we review it with you", or "I propose starting on the 1st; objections by Thursday".
:::

::: exercicio 2. Rewrite the opening
"Dear all, as previously aligned, please find attached the proposed revision of the purchasing process, for your appreciation and any considerations." The text goes to four people. One of them decides. The other three use the process. The real deadline is the 12th.
:::
::: solucao
These are two texts. For the three who use it: "The purchasing process can still change. I need your objections by the 8th, especially about urgent purchases". For the one who decides, after the 8th: "I ask you to approve the revision of the purchasing process by the 12th. I recommend the option with a single approver. One objection remains unsolved, on page 1". Criterion: each opening needs a state, a verb and a date, and the person who decides cannot receive the same request as those who comment.
:::

::: exercicio 3. What does this silence tell you?
You sent an RFC to 12 people and 5 did not reply. Beforehand, you estimated that 30% would disagree. Among the 5, the chance that they saw it is 50%; those who disagree reply with a 60% chance, and those who agree, with 40%. (a) What chance of disagreement do you give each of the 5? (b) What if the chance that they saw it were 100%? (c) What is more worthwhile: improving visibility or calling the 5?
:::
::: solucao
(a) Someone who disagrees is silent with chance $1 - 0.5 \times 0.6 = 0.70$. Someone who agrees, with $1 - 0.5 \times 0.4 = 0.80$. Disagreement after the silence is $0.3 \times 0.70 / (0.3 \times 0.70 + 0.7 \times 0.80) = 0.21/0.77 = 27\%$. Almost nothing changed. (b) The chances of silence become 0.40 and 0.60: $0.12/(0.12 + 0.42) = 22\%$. Even with everyone reading, silence says little, because those who agree also tend to be silent. (c) Calling. Perfect visibility takes you from 27% to 22%; a call gives you the answer.
:::

::: exercicio 4. Find the "this means"
An RFC says: "The contract for the time-clock system ends in August. As a result, every site will use the mobile app from July. We would like to hear suggestions about the training". Point to the hidden choice, compare it with the London case and rewrite it in up to five lines.
:::
::: solucao
The end of the contract forces you to do something, and not to adopt the app. Other ways: renewing for a year, changing supplier, keeping a clock at sites without a mobile signal. The request for suggestions about training is Haringey's narrow question: how, and not whether. A rewrite: "The time-clock contract ends in August. I propose the mobile app. I left aside renewing, because the price rose by 40%, and another clock, because of the building work at the sites. This can still change. What stops the app at your site? By the 10th". Note that the 40% price is a detail of the exercise: in a real text, give the source.
:::

::: exercicio 5. Reopen or tell people?
The rota RFC received comments, and the final text brings three changes: (a) the break went from 15 to 20 minutes; (b) Sundays off are now drawn by lot, and used to follow seniority; (c) the text now says that the rota is meant to reduce overtime, and used to say it was meant to cover the early hours. What do you do with each?
:::
::: solucao
(a) Tell people. Nobody loses, and it is hard to imagine someone who would have been silent before and would speak now. (b) Reopen for those with the longest service, with a short deadline: the change takes away something the earlier version kept, and that group had no reason to comment. (c) It is another proposal. The new reason changes the test of success: a rota that covers the early hours may increase overtime. Go back to the start, or restore the old reason. Common mistake: treating (c) as a detail of wording.
:::

::: exercicio 6. A ceiling for the reminder
In the attention model, the chance of replying on day $t$ is $p\,r^{t-1}$. A reminder on day $k+1$ brings attention back to the start. (a) Show that, with one reminder, the chance of ever replying is no more than $2p/(1-r)$. (b) Why may this ceiling be useless when $p = 0.3$ and $r = 0.5$? (c) In practice, why do ten reminders not multiply the replies by ten?
:::
::: solucao
(a) Up to day $k$, the sum of the chances is at most $p/(1-r)$. From day $k+1$ onwards, the sequence starts again and the sum once more is no more than $p/(1-r)$. Adding the two, the chance of the union is at most $2p/(1-r)$. (b) The ceiling is $0.6/0.5 = 1.2$, greater than 1. A chance never exceeds 1, so the sum tells you nothing. Ceilings by addition are only useful when the chances are small. (c) Because the model assumes that each reminder brings back all the attention. In life, the fifth message from the same person is ignored, and so are their next RFCs.
:::

::: exercicio 7. Who is left out when people reply in private first?
The lesson's calendar collects the replies in private and publishes them together on the fifth day. Give an argument against it, coming from a person with little power, and propose an adjustment.
:::
::: solucao
One argument: "alone, I do not know whether my objection is silly. If I saw someone else saying the same, I would speak". Muchnik's experiment shows that seeing other people's opinions inflates agreement; it does not show that this only does harm. For someone who is afraid, seeing company gives courage. One adjustment: keep the first round private and make clear that the second exists for those who change their mind after reading; or allow a group to reply together. Marking criterion: the answer must recognise that both distortions exist and say which weighs more in that group.
:::

## A qualifying case: the rota at Boa Vereda hospital
::: exercicio The case
The fictional Boa Vereda hospital has 340 nursing staff. The management wants to replace 12-hour shifts with 8-hour shifts. You receive the folder with four papers. The numbers are invented.

1. **An "RFC", of 2 March**: "In view of the new overtime target, the working day will become 8 hours in June. Comments by 1 April on the order in which wards will change."
2. **The comments spreadsheet**: 61 replies. Of these, 38 are the same text against the change, sent by the union. 15 speak of the order of the wards. 8 say that the last bus leaves at 10.40 p.m., and the new shift ends at 11 p.m.
3. **A memo, of 5 April**: "The team has been consulted. There were 61 contributions, most of them standardised. We recommend approval."
4. **A record from two years ago**: "12-hour shift. Chosen because the 8-hour one required three handovers a day, and medication errors were concentrated at handovers. Review if the error rate falls with the new system."

The new medication system was installed a year ago. Nobody has measured the error rate since. From the night shift, with 90 people, came 2 replies.

Write: (a) what is wrong with each paper; (b) the new memo, in up to one page, that you would send today; (c) what you do with the 38 identical texts; (d) what would let the management decide honestly in 30 days.
:::
::: solucao A defensible route
**The papers.** The first is a notice with a narrow question: the overtime target does not force the 8-hour day, and other ways do not appear. The second is a spreadsheet without answers. The third hides three things: the 8 comments about the bus, the silence of the night shift and the content of the majority. The fourth is the best in the folder, and nobody read it: it says why the shift is 12 hours and **what measurement** allows a review.

**Today's memo.** "I ask you to **postpone** the decision on the working day by 30 days. The reason for the 12-hour shift, in the previous record, was medication errors at handovers. The condition for a review was that this rate should fall, and it has not been measured since the new system. Nor do we know how 90 people from the night shift would get home: the last bus leaves before the shift ends. In 30 days I will bring the error rate by time of day, the night shift's reply and three options for overtime, including keeping the 12 hours. If the target cannot wait, the way with least risk is to start with one ward, with measurement."

**The 38 texts.** They count as **one argument and one fact**. The argument receives a written answer, once, sent to all 38. The fact, that many people mobilised, goes into the memo with the number. Do not discard them for being identical, nor add them up as 38 votes.

**The 30 days.** A new text that says what is open; the error measurement; conversations at 6 a.m. and 6.30 p.m., at the shift changes, with one question about getting home; the table of answers published before the decision.

**Another answer that also deserves a high mark.** Recommending straight away that the RFC go back to the start, without a memo, on the grounds that the consultation was flawed from its first sentence. It is harsher and cleaner. It has to explain what the management does about the target in the meantime.
:::
::: exemplo Marking criteria
**Pass:** notes that the RFC already carried the decision; uses the old record and the missing measurement; takes the 8 comments about the bus to whoever decides; treats the silence of the night shift as an absence of information; answers the union on the content.

**Fail:** counts 38 to 23; proposes only a better-written text; accepts "has been consulted" as true; ignores the record.

**Distinction:** sees that the record defined beforehand what would reopen the decision, and that the first task is therefore to **measure**, and not to persuade. Or points out that the question about the order of the wards repeats, line by line, the flaw in the London case.
:::

## A research project that fits in one semester
**Question.** Does showing the options turned down in an RFC change the number and type of comments?

**Method.** An organisation or community with at least 40 RFCs a semester. At random, half go out with a three-line section, "what we left aside and why". The other half use the current template.

**Measure.** Number of people who comment; proportion of comments that discuss **whether**, and not only **how**; changes in the final text; and, three months later, how many decisions were contested or undone. Two people classify the comments without knowing which group they came from.

**Threats to validity.** Whoever writes the section thinks better, and the effect may come from that, and not from the reading: ask everyone for the section and **hide it** from half the readers. Controversial subjects receive more comments: randomise within each type of subject. One community does not represent the others.

**Ethics.** Hiding the section has a cost for readers. Publish it for everyone before the decision closes, and say that a study is under way.

# lembrar
## What is firm, what is reasonable and what is a bet
**Firm.** A middling, forgettable deadline yields less than a short one, in two studies with similar methods [@knowles2021, p. 7 and 11]. Those who speak before the decision consider it fairer than those who do not speak [@lind1990]. The first visible signal changes the ones that follow [@muchnik2013].

**Reasonable.** Saying what was turned down improves the reply. This is the position of a court, with a good argument, and not an experiment [@moseley2014, § 27 to 30]. Asking early, before the proposal, reduces the chance of it dying in consultation, in the case of one agency [@carneiro2024, p. 189].

**Our bet.** The table of answers, the two-week calendar and the three questions for reopening. They are assemblies consistent with what we read, and we did not find in this search a test of any of them in technology teams.

## Discussions that continue
**Is silence agreement?** Apache says yes, with a deadline and with listening. The IETF says that apathy does not count. This lesson's theorem shows that the question is badly put: it depends on who speaks when they disagree. The real discussion is another one, about **who has to prove it**. Does the person proposing have to show that the silent agree, or do the silent have to speak up?

**Does writing include or exclude?** Text gives time to those who think slowly, those who are far away and those who cannot interrupt a meeting. It also charges those who find writing difficult. The review by Lu and colleagues found no difference between the media in how information is shared [@lu2011]. Both losses are real, and the choice depends on who is in the group. Offer both doors.

**Does more participation improve the decision or only make it acceptable?** The British court listed three purposes: deciding better, avoiding the sense of injustice and a democratic principle [@moseley2014, § 24]. The research we read measures the second well and the first badly. Be honest about which of the three you are after. An RFC made to calm people down needs at least to be able to change something.

## Open questions and how to investigate them
::: aberto Do those who come back with new information convince?
The Go study counts how many proposals came back and how many passed, and recommends more support for those who resubmit [@kondo2025, p. 4 and 5]. What is missing is separating those who brought something new. **How to investigate:** read the resubmitted proposals and mark what changed in each, without looking at the outcome. **Threat:** those with more prestige come back more and also convince more.
:::

::: aberto Does replying to everyone increase the next participation?
The Brazilian diagnosis states that publishing the answers raises engagement [@mdic2025, p. 101]. What we read of it rests on interviews and on literature, and not on a comparison before and after. **How to investigate:** follow the same people across several consultations, comparing those who got an answer with those who did not. **Threat:** departments that reply more also deal with subjects that attract better organised people [@carneiro2024, p. 122 and 123].
:::

::: aberto Does a machine that summarises comments erase someone?
Summarising 60 replies in five lines is a natural use of a language model. The 8 comments about the bus, in the hospital case, are the kind of thing a summary loses. **How to investigate:** plant rare and important objections in sets of comments and measure how many survive the summary, made by people and by machines. **Threat:** what counts as "important" has to be decided beforehand, by someone who knows the subject.
:::

## What would make this lesson change its conclusion
- An experiment in which RFCs with a one-month deadline, in paid work and with a long task, receive better comments than those with a week. The advice about the short deadline would hold only for five-minute replies.
- Evidence that publishing the options turned down ties the discussion to them and blocks new ideas. The section should move to the end, or come out after the first round.
- Data in which teams that only use records, with no RFC, undo as few decisions as those that use all three. The RFC would be a cost with no return in that context.

## For Monday
1. Open the last text you sent "for alignment". Write at the top of it, in one line: state, request, date.
2. Look in it for a "this means", an "as a result" or a "therefore". If there is a choice hidden there, tell people about it.
3. In the next RFC, write what silence will mean.
4. Choose the person who knows something nobody else knows and ask them a question that is only theirs.
5. Put "publish the answers" on the list for "announce the decision".
6. In the next record, write "review if", with a number.

## When to use none of this
**When the choice is yours and can be undone in an hour.** Do it, and leave a line explaining it. **When there is danger now.** Act, warn and record on the same day; the order of the papers can wait, and people cannot. **When the decision already exists.** Send the notice and own it. It hurts less than a false consultation. **When the subject is a person.** Performance, conflict and health do not go into an RFC. They go into a conversation, in private.
