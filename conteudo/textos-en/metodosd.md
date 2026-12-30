# ideia
## The script is a budget, and what it buys is evidence
A system design interview lasts forty-five minutes because the room, the diary and people's attention have limits. Within that limit, the person assessing needs to leave with answers to a few questions: does she understand the problem before solving it? Does she know where the system is tight? Does she choose for a reason? Does she see what can go wrong? Each question can only be answered if there is a moment in the conversation where the answer can appear.

::: definicao Interview script
A script is a division $(t_1, \dots, t_n)$ of the total time $T$, with $\sum t_i = T$, together with two things: what each part should leave demonstrated, and a rule that says where the time comes from when a part runs late.
:::

The definition belongs to this lesson. The part usually missing is the last one. Almost everyone who prepares memorises a split of minutes. Few people decide in advance what they will cut. Without the rule the cut still happens, and the clock makes it: it always takes from the end.

Notice what the definition leaves out. It does not say that the parts happen in single file, nor that the candidate controls the order. It says how much of each thing needs to have happened by the time the door opens.

## Forty-five minutes is a custom, not a measurement
Where does the number come from? Mahnaz Behroozi, Chris Parnin and Titus Barik describe the on-site stage of the technical interview as a series of one-to-one conversations, each lasting forty-five minutes to an hour [@behroozi2019, p. 1]. Denae Ford and colleagues, when they set up mock interviews with people from nine companies, used sessions of about forty-five minutes: thirty of interview and fifteen of reflection, with room for feedback [@ford2017, p. 2]. The format appears as a fact of the diary. Neither text justifies it.

It would be reasonable to suppose that longer conversations assess better. Todd Thorsteinson gathered the studies that reported the length of the employment interview and found no relation between length and validity, nor between length and reliability [@thorsteinson2018]. We read the abstract only, and the study covers interviews in general, without separating system design ones. Even so, it corrects an intuition: ten more minutes do not, on their own, buy a better assessment. What is done with the minutes weighs more than how many there are.

::: limite What we did not find
We looked for empirical research on the **system design** interview: how time is divided, what predicts the mark, whether the mark predicts the work. We did not find any in this search. What exists measures **coding** interviews, at a whiteboard or on a screen, or observes professionals designing outside a selection process. This lesson joins the two lines and says so when the bridge between them is our own inference.
:::

## What is known about people who design well, and about the beginning
The order of scope, estimate, drawing and detail looks like common sense. There is evidence for its first part.

Cynthia Atman and colleagues gave the same task, designing a playground, to 19 experienced engineering practitioners, and compared them with 26 first-year and 24 final-year students. Everyone spoke their thoughts aloud. The experienced group spent more time on the whole task, more time scoping the problem, and gathered more information in more categories [@atman2007]. The authors conclude that scoping the problem and gathering information are major differences between those starting out and those with a long road behind them.

Two cautions before turning this into a rule. First, it is a comparison between groups: it shows that experienced people scope more, not that scoping more makes someone experienced. Second, time there was not as short as yours. Anyone who doubles the scope in a forty-five minute room takes the other half from somewhere.

## The order of the script is not the order of thought
In 2024 Mary Shaw and Marian Petre gathered what is known about how software designers move through alternatives. One pattern comes from the study by Kees Dorst and Nigel Cross of nine professionals designing a litter bin for trains: the person explores the problem, ventures a partial solution, and the partial solution shows new things about the problem [@shaw2024, p. 5]. The two evolve together. The same text reports Raymonde Guindon's result: designers jump between levels of abstraction, even when they were trained to go from the top down [@shaw2024, p. 5].

This creates an honest tension with the script. If thought jumps, why agree on a queue of parts?

Because the script serves the person listening. Whoever assesses you cannot see your thinking; they see what you put on the table. A conversation that jumps without warning looks lost, even when the reasoning is right. The way out we propose is to allow the jump and **announce it**: "something that came up in the drawing takes me back to scope; I need one answer". The jump becomes evidence that you learn from your own drawing.

::: debate Queue or back and forth?
**The queue** protects against the most expensive mistake, which is designing the wrong thing well. The data from Atman and colleagues favour it: experienced people invest in the beginning [@atman2007].

**Back and forth** describes real work better. The data gathered by Shaw and Petre favour it: problem and solution adjust to each other [@shaw2024, p. 5]. The design script published by Google's reliability team has five questions in approximate order, and warns that in practice one jumps between them [@google2018].

The two positions speak of different things. One is about *how much* time the beginning receives; the other is about *how many times* you return to it. A script can reserve eight minutes for scope and spend five at the start and three later, when the drawing asks the question nobody had asked. That is how we read it: the script controls totals, not the order of every sentence.
:::

## What stays with the neighbouring lessons
The whole conversation fits here; the pieces have lessons of their own.

- The first five minutes, with what to ask and the sum that follows, are in [aula:abrircaso].
- Turning the brief into facts and clues is in [aula:decodificar] and [aula:pistas].
- The sum with an error range, and the proof of how errors add up, are in [aula:ordemgrandeza].
- Why a structured interview predicts better, how much it predicts and what Brazilian law requires are in [aula:contratar]. The biases of those who give marks are in [aula:viesavaliar], and the marking scale is in [aula:rubrica].
- A thirty-minute business case, with no system to draw, is in [aula:cases30].

# imagine
## The radio clock is right about the end and misleads about the middle
The presenter protects the closing, and in that the image teaches the main point: some parts cannot be the last to receive time. It also shows that the adjustment is made there and then, not at the end.

The image misleads in one respect. On the radio, the presenter knows the interview and the listener does not interrupt. In your room there is another person with a purpose of their own, who can change the agenda with one question. The radio script is an order; yours is a proposal, agreed in the first minute and agreed again when needed.

It also hides a difference in power. The presenter decides what to cut. You decide less: the person leading may want more of what you were about to cut. That is why the cutting sentence ends in a question.

# preveja
## "I will notice when I am running late"
Most of us predict our own time badly. Roger Buehler, Dale Griffin and Michael Ross asked people to predict when they would finish academic and everyday tasks. The predictions were too optimistic. Speaking aloud as they predicted, they imagined the future going well and rarely consulted what had already happened in similar cases. When the experiment led them to connect the prediction with their own experience, the optimism disappeared [@buehler1994].

The consequence for practice is direct, and it is our inference: do not ask yourself "how long do I take to draw it?". Time three drawings and use the average. If it comes to thirteen minutes, your plan has thirteen, not ten.

There is a second reason not to trust the feeling. Running late and being absorbed feel the same from the inside. Minute 18 of the overall drawing is pleasant precisely because the drawing is coming along.

## "I will stop to think when I need to"
Courtney Schriek's master's thesis, at Utrecht, tested a card game that makes designers stop and ask about assumptions, risks and trade-offs. She set three compulsory pauses in a two-hour session: at 15, 45 and 105 minutes [@schriek2016, p. 24]. Of the six student groups that used the cards, four changed their language markedly when the first pause began, and only then started to talk about risks and assumptions [@schriek2016, p. 42].

Maryam Razavian and colleagues came close to the same place by another route. In one-hour sessions with 12 student groups, lecturers asked questions that challenged the reasoning of some of the groups. Of the 22 times students questioned their own reasoning, 16 came right after a question from outside [@razavian2016]. The study is exploratory and warns that the gain depends on knowing the subject.

The detail that matters is that the people in the first study had the cards on the table from the start. What was missing was a set time. The bridge to an interview is ours, and it suggests a cheap practice: **choose in advance the minute at which you will stop and look at the whole**. In the plan from the first pass that minute is 23, when the overall drawing ends and twenty-two remain. The question at the pause is a single one: "with what is left, what does this person still need to hear from me?".

## "If I talk the whole time, I show my reasoning"
Talking and showing reasoning are different things. In the 2022 study by Behroozi, Parnin and Brown, the quality of speech was also measured by the rate of words with content, leaving out the "so", "yeah" and "okay" [@behroozi2022, p. 297-298]. Someone who talks to fill silence produces sound, not information. The section "Line by line" separates the kinds of speech and says which one gets in the way of thinking.

## "I have done this case before, so I will do well"
Repeating the same case helps, and it misleads. A master's dissertation at Unifenas, in Brazil, compared two forms of practical test with 21 medical students, who repeated the assessment three weeks later. The format of the test did not change the mark. The second attempt did: marks went up in both formats, which the author links to the effect of having been tested at all [@matos2018].

Someone who practises ticket sales ten times gets better at ticket sales. To find out whether you have got better at designing, change the case and keep the clock.

# rodar
## A whole case, with what each person said
Lívia showed how to walk along the clock. What is missing is a complete conversation, with content, so that the parts stop being labels. The case, the people and all the numbers below are invented. Yara is the candidate, for a principal-level role. Otávio leads.

**The brief, read by Otávio:** "Design ticket sales with reserved seats for the Cortina Aberta theatre network."

### Minutes 0 to 8: scope
**Yara:** "Before I start, let me agree the time with you. I thought of eight minutes of questions, five of estimates, ten for an overall drawing, two points in depth and the last eight for risks and close. Would you change anything?"

**Otávio:** "That works. I may interrupt."

**Yara:** "Good, please do. First question: do they already sell tickets in some way today? What hurts?"

**Otávio:** "They sell through the website. It works on an ordinary day. On the day the winter festival goes on sale the site goes down, and last year two families arrived with tickets for the same seat."

**Yara:** "So there are two different pains: going down, and selling the same seat twice. If I could only solve one, which would it be?"

**Otávio:** "The seat. A slow site is annoying. A repeated seat turns into a row at the door."

**Yara:** "Noted: *never sell the same seat twice* is worth more than answering fast. Now size. How many theatres and how many seats?"

**Otávio:** "Sixty theatres, four hundred seats on average, five performances a week. They usually fill seventy per cent."

**Yara:** "And at the festival?"

**Otávio:** "Twenty thousand seats open at ten in the morning. They expect a hundred and fifty thousand people in the first ten minutes."

**Yara:** "How long does a person have to pay after choosing the seat?"

**Otávio:** "Eight minutes today. Why?"

**Yara:** "Because the seat is held in the meantime. I think that number will come back. Last one: what is out of scope? I assume that resale between people, a loyalty scheme and setting prices are not included."

**Otávio:** "They are not."

**Yara:** "I have two open questions left, with an assumption for each. I assume payment is an outside service, and I assume concession tickets are checked at the door. If either is wrong, let me know."

*What stayed on the table:* the order of the two pains, stated by the person asking; the ordinary volume and the worst day's; the payment window, which nobody had offered; and two assumptions labelled as assumptions.

### Minutes 8 to 13: estimate
**Yara:** "On an ordinary day: sixty times four hundred times five gives a hundred and twenty thousand seats a week. Seventy per cent, eighty-four thousand. Twelve thousand a day. In a day of eighty-six thousand seconds, that is one ticket every seven seconds. The ordinary day asks for nothing."

**Yara:** "At the festival: a hundred and fifty thousand people, some eight screens each, in six hundred seconds. That gives two thousand requests a second, almost all reads. Writing is smaller: twenty thousand seats, about two and a half per purchase, eight thousand purchases in ten minutes, thirteen a second."

**Otávio:** "So what is the problem?"

**Yara:** "Two things. High reading on a small piece of data: twenty thousand seats fit in the memory of any machine. And the held seat. If everything sells in ten minutes, that is thirty-three seats a second. With an eight-minute window, four hundred and eighty seconds, thirty-three times four hundred and eighty gives sixteen thousand. **Eighty per cent of the house can be held by people who have not paid yet.** With three minutes it would be six thousand, thirty per cent."

**Otávio:** "Interesting. And if half of them give up?"

**Yara:** "Then half of the sixteen thousand comes back on sale eight minutes later, for people who have already left thinking it was sold out. The payment window is the most important decision in this system, and today it is probably a value someone typed in once."

*What stayed on the table:* the sum did not stop at volume. It found what is tight, and what is tight is a business rule.

### Minutes 13 to 23: overall drawing
Yara draws six boxes and numbers the arrows as she speaks.

**Yara:** "One: the person comes in through a waiting room, which lets through a pace the rest can take. Two: she sees the seat map in an in-memory copy, which may be a couple of seconds behind. Three: when she chooses, the request goes to booking, which owns the truth about the seat, in a relational database. Four: payment, outside. Five: issuing the ticket, which only happens after payment is confirmed."

**Otávio:** "Won't the late map show a taken seat as free?"

**Yara:** "It will. The screen may be wrong; booking may not. If the person clicks a seat that has already gone, she hears it there and then and picks another. I accept that annoyance in exchange for not reading from the database two thousand times a second."

**Yara:** "Let me walk through a whole purchase to see if anything is missing. I come in, wait, see the map, choose F12, booking holds it for three minutes, I pay, the ticket comes out. And if I close the browser after paying? An arrow is missing: issuing sends an email, so the ticket does not depend on an open screen. I'll add it."

*What stayed on the table:* few boxes, one owner for the data that matters, and a defect she found herself by simulating use.

```svg alt="Six boxes in two rows. Above, person, waiting room and in-memory map. Below, booking in the database, outside payment and ticket issuing. Arrows numbered one to five follow the purchase. Booking is highlighted in yellow as the owner of the seat." legenda="Follow the numbers. The yellow box is the only one that can say the seat is yours. The map may be out of date without causing a double sale."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">reads: 2,000 a second</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">writes: 33 a second</text><rect x="8" y="44" width="92" height="54" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="54.0" y="76" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Person</text><rect x="140" y="44" width="118" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="199.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Queue</text><text x="199.0" y="87" font-size="15" text-anchor="middle" fill="#a9b7c6">a few at a time</text><rect x="292" y="44" width="100" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="342.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Seat map</text><text x="342.0" y="87" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 2 s old</text><rect x="276" y="178" width="118" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="335.0" y="202" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Booking</text><text x="335.0" y="221" font-size="15" text-anchor="middle" fill="#a9b7c6">owns the seat</text><rect x="142" y="178" width="98" height="54" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="191.0" y="202" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Payment</text><text x="191.0" y="221" font-size="15" text-anchor="middle" fill="#a9b7c6">external</text><rect x="6" y="178" width="98" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="55.0" y="202" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Ticket</text><text x="55.0" y="221" font-size="15" text-anchor="middle" fill="#a9b7c6">by email</text><path d="M100 71L139 71" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="139.0,71.0 130.0,66.0 130.0,76.0" fill="#94a3b8"/><circle cx="119" cy="53" r="11" fill="#c084fc"/><text x="119" y="58" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">1</text><path d="M258 71L291 71" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="291.0,71.0 282.0,66.0 282.0,76.0" fill="#94a3b8"/><circle cx="274" cy="53" r="11" fill="#c084fc"/><text x="274" y="58" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><path d="M342 98L342 177" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="342.0,177.0 337.0,168.0 347.0,168.0" fill="#94a3b8"/><circle cx="342" cy="136" r="11" fill="#c084fc"/><text x="342" y="141" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><path d="M276 205L241 205" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="241.0,205.0 250.0,210.0 250.0,200.0" fill="#94a3b8"/><circle cx="259" cy="187" r="11" fill="#c084fc"/><text x="259" y="192" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><path d="M142 205L105 205" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="105.0,205.0 114.0,210.0 114.0,200.0" fill="#94a3b8"/><circle cx="124" cy="187" r="11" fill="#c084fc"/><text x="124" y="192" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M100 71H342V205H105"/></circle></svg>
```

### Minutes 23 to 37: two points in depth
**Yara:** "I have fourteen minutes for two points. The first I would choose is the contest for the same seat, because it is pain number one. The second is the payment that does not answer. Would you swap either?"

**Otávio:** "No. Go for the seat."

**Yara:** "Each seat at each performance is a row, with three states: free, held and sold. Held has an owner and an expiry time. To hold it I make a single write, with a condition: *change to held if it is free, or if the previous holder's time has run out*. If two people ask for F12 at the same instant, the database serves one at a time on that row. The second finds the condition false and gets a no."

**Otávio:** "And three seats together?"

**Yara:** "All or nothing, in the same transaction, always asking for the rows in the same order. If each person asked in a different order, two purchases could end up waiting for each other."

**Otávio:** "Why not a distributed lock in memory? It is faster."

**Yara:** "It would be faster, and it would give me two places that could disagree about who owns the seat. It is thirty-three writes a second, spread over twenty thousand rows. The database copes with room to spare, so I am not buying speed I do not need with the very risk the client called the worst."

**Otávio:** "What if someone's machine has the wrong time?"

**Yara:** "Expiry is compared with the database's clock, the same for everyone. The screen shows a countdown to help, but it does not decide."

*Minute 30.* **Yara:** "Seven minutes for payment. I send the charge and no answer comes. Three things may have happened: it never arrived, it arrived and failed, it arrived and worked. I do not know which. If I release the seat, I may sell someone else something already paid for. So I created a fourth state: *being checked*. The seat stays held and the system asks the payment service, using the same order number, what happened to that order."

**Otávio:** "And if it never answers?"

**Yara:** "There is a limit. After fifteen minutes I release the seat, mark the order for automatic refund and tell the person. That creates a bad case, someone who paid and has no seat, and I prefer it to two families in the same seat. But that preference is not mine: it is a question for whoever runs customer service."

*What stayed on the table:* a mechanism, an alternative refused with a number, a time limit, and a decision handed back to the person who should take it. The theory is in [aula:falhaparcial] and [aula:lockdist].

### Minutes 37 to 42: risks and choices
**Yara:** "I'll stop here, though there is more to say. What worries me. First, fairness: the waiting room can serve in order of arrival, or by a draw among those who arrived by ten. Order of arrival rewards people with better internet. I would take that choice to the network, with both options written down. Second, automated buying by bots, which I have not dealt with. Third, the window: going from eight to three minutes may push out people who pay slowly. I would test it on an ordinary performance before the festival."

**Otávio:** "What did you refuse?"

**Yara:** "Splitting stock, booking and payment into services with their own databases. The network has a small team, write volume is low, and I would lose the transaction that guarantees the seat. I would revisit that if another company needed to sell the same seats."

### Minutes 42 to 45: close
**Yara:** "Three sentences. The seat has one owner only, the booking database, and everything else may be behind. What worries me is the payment window, because it holds up to eighty per cent of the house. I would start by measuring, at the next big sale, how long people really take to pay."

**Yara:** "And one question of mine: of what I said, what would you have challenged more?"

## What Otávio wrote
Ten minutes later, with the room empty, Otávio fills in the form. It is the only piece of the conversation the other people in the decision will read.

- **Understands the problem.** "Separated *going down* from *selling twice* and asked which came first. Asked about the payment window without any hint from me."
- **Finds what is tight.** "Dismissed the ordinary day in one sentence. Reached the sixteen thousand held seats. Did not say where the eight screens per person came from."
- **Drawing.** "Six boxes. Simulated a purchase and corrected the issuing by herself."
- **Depth.** "Conditional write, buying several seats, the database clock. On payment, created a *being checked* state and set a fifteen-minute limit."
- **Judgement.** "Refused the in-memory lock and the separate services, both with the number of writes. Handed three decisions back to the network."
- **Doubt.** "I do not know whether she understands over-the-counter sales. I will ask at the next stage."

Compare it with the form he would write if she had made the same drawing without giving reasons: "six boxes, relational database, waiting room, seemed confident". The system would be the same. The evidence would not.

Two features of this form are worth copying if you are the one assessing. It records **what was said**, not adjectives. And it separates the doubt from the mark, instead of deducting in silence.

## What each part left as evidence
Listening to the conversation misleads, because it flows. Now read it as someone who has to fill in an assessment form afterwards.

| Part | The assessor's question | Evidence left | What would weaken it |
|---|---|---|---|
| Scope | understands before solving? | ranked two pains with one question | a memorised list of questions, with the answers never used |
| Estimate | finds what is tight? | 16 thousand held seats | stopping at "two thousand a second" |
| Drawing | organises and checks? | simulated a purchase and found a missing arrow | twelve boxes with product names |
| In depth | knows the mechanism and the reason? | a conditional write, and why not the lock | naming the technique without the failure case |
| Risks | judges? | refused an option with a number and a trigger | "I see no major risks" |
| Close | sums up and prioritises? | three sentences and a first step | repeating the whole drawing |

Three details deserve a second reading.

**The best evidence cost a ten-second question.** "How long does a person have to pay?" is in no list of famous questions. It came up because Yara pictured the seat between the click and the payment.

**Three times the decisions went back to the person who should take them**: the order of the queue, the person who paid and has no seat, the window. This is not dodging the answer. She gave her own preference and said whose word is final.

**She named no product.** Otávio may ask which database, and she should know how to answer. The name comes after the reason.

## Where Yara lost ground, because nobody gets everything right
The conversation above is good, and it is not perfect. An attentive assessor would note:

- She did not ask how the network sells at the box office. If there are over-the-counter sales from the same stock, the design has to serve both.
- The bots appeared as one sentence, at the end. In a sale with a hundred and fifty thousand people, they deserved a question during scope.
- The figure of eight screens per person came out of nowhere and was not labelled as an assumption. The read estimate depends on it entirely.
- She spoke of measuring "at the next big sale" without saying what she would do with the result. One sentence would settle it: "if nine in ten pay within two minutes, the three-minute window works".

Keep the format of this list. When you practise, always write both columns: what was demonstrated and what was left owing. The second is the one that changes the next conversation.

# linhas
## How much time to give each part, seen as a sum
The first pass proposed 8, 5, 10, 14, 5 and 3 and warned that this is a convention. More can be said: there is an argument that explains why nobody should give the same time to everything, and why one part shrinks more than the others when time runs short.

The idea is that each minute yields less than the one before. The first minute of scope may change the whole design; the fifteenth almost never does. Every part has a diminishing yield. If it diminishes, there is a point at which the next minute is worth more elsewhere.

::: teorema Sharing out the time
Let $v_1, \dots, v_n$ be functions of time, each increasing, with a derivative that is continuous and strictly decreasing for $t \ge 0$. Among all divisions $t_i \ge 0$ with $\sum t_i = T$, a division maximises $\sum v_i(t_i)$ if, and only if, there is a number $\lambda$ such that
$$ v_i'(t_i) = \lambda \ \text{ when } t_i > 0, \qquad v_i'(0) \le \lambda \ \text{ when } t_i = 0 $$
:::
::: demonstracao
*If the condition holds, it is a maximum.* Let $s$ be any other division. Since each $v_i$ is concave, it lies below its tangent: $v_i(s_i) \le v_i(t_i) + v_i'(t_i)(s_i - t_i)$. If $t_i > 0$, the last term is $\lambda (s_i - t_i)$. If $t_i = 0$, it is $v_i'(0)\, s_i \le \lambda s_i = \lambda(s_i - t_i)$. Adding over $i$, $\sum v_i(s_i) \le \sum v_i(t_i) + \lambda \left(\sum s_i - \sum t_i\right)$, and the bracket is $T - T = 0$.

*If it is a maximum, the condition holds.* Suppose $t_i > 0$ and $v_i'(t_i) < v_j'(t_j)$ for some $j$. Moving a small amount $\varepsilon$ from $i$ to $j$ changes the total by $\varepsilon\,(v_j'(t_j) - v_i'(t_i)) + o(\varepsilon)$, which is positive for small $\varepsilon$, and the division would not be a maximum. So every part with positive time has a derivative at least as large as all the others. Between two parts with positive time the derivatives are equal; call that value $\lambda$. A part with zero time has a derivative of at most $\lambda$. $\blacksquare$
:::

The problem is a classic example of convex optimisation; the book by Boyd and Vandenberghe solves a sibling, sharing power among communication channels, with the same conditions [@boyd2004, p. 245]. Here $\lambda$ has a plain reading: it is the **price of a minute**. When every part is well served, one more minute is worth the same in any of them.

To see numbers, give each part a weight $w$, the most it can yield, and a pace $\tau$, the time by which it has already delivered close to two thirds of that: $v(t) = w\,(1 - e^{-t/\tau})$. The derivative is $\frac{w}{\tau} e^{-t/\tau}$, and setting it equal to $\lambda$ gives $t = \tau \ln \frac{w}{\tau \lambda}$.

```python rodar
from math import exp, log

parts = {
    "scope": (20, 4.0),
    "estimate": (10, 2.5),
    "drawing": (20, 5.0),
    "two points": (40, 9.0),
    "risks": (15, 2.5),
    "close": (8, 1.5),
}


def minutes(price):
    return {
        name: max(0.0, pace * log(weight / (pace * price)))
        for name, (weight, pace) in parts.items()
    }


def share(total):
    low, high = 1e-9, 100.0
    for _ in range(80):
        middle = (low + high) / 2
        if sum(minutes(middle).values()) > total:
            low = middle
        else:
            high = middle
    return minutes(high), high


for total in (45, 30, 14):
    plan, price = share(total)
    print(f"{total} minutes, price {price:.2f} a minute")
    print("  " + ", ".join(f"{n} {t:.0f}" for n, t in plan.items()))
```

The weights and paces are invented, and were chosen so that 45 minutes would give something close to the plan in this lesson. So the first line proves nothing. The other two teach.

- **With 30 minutes everything shrinks, but not equally.** The two points in depth lose five minutes; the close loses one.
- **With 14 minutes the long part falls from 16 to 5**, and the close still has one. Short parts that yield quickly hold out; the long part absorbs.
- **The price of a minute rises** from 0.73 to 2.58. A two-minute digression costs three and a half times more in a fourteen-minute conversation than in a forty-five minute one.

```svg alt="Three stacked bars. With 45 minutes, 8, 4, 9, 16, 5 and 3. With 30 minutes, 5, 3, 5, 11, 4 and 2. With 14 minutes, 3, 1, 2, 5, 2 and 1." legenda="The same person, with three lengths. Follow the pink band: it is always the largest and it is the one that loses most minutes."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">45 minutes</text><rect x="14.0" y="34" width="65.6" height="28" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="46.8" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">8</text><rect x="79.6" y="34" width="32.8" height="28" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="96.0" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><rect x="112.4" y="34" width="73.8" height="28" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="149.3" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">9</text><rect x="186.2" y="34" width="131.2" height="28" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="251.8" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">16</text><rect x="317.4" y="34" width="41.0" height="28" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="337.9" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="358.4" y="34" width="24.6" height="28" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="370.7" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><text x="14" y="88" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">30 minutes</text><rect x="14.0" y="96" width="41.0" height="28" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="34.5" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="55.0" y="96" width="24.6" height="28" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="67.3" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><rect x="79.6" y="96" width="41.0" height="28" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="100.1" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="120.6" y="96" width="90.2" height="28" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="165.7" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">11</text><rect x="210.8" y="96" width="32.8" height="28" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="227.2" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><rect x="243.6" y="96" width="16.4" height="28" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="251.8" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><text x="14" y="150" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">14 minutes</text><rect x="14.0" y="158" width="24.6" height="28" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="26.3" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><rect x="38.6" y="158" width="8.2" height="28" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="46.8" y="158" width="16.4" height="28" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="55.0" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><rect x="63.2" y="158" width="41.0" height="28" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="83.7" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="104.2" y="158" width="16.4" height="28" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="112.4" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><rect x="120.6" y="158" width="8.2" height="28" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><rect x="14" y="208" width="14" height="14" rx="3" fill="#6aaeff"/><text x="34" y="221" font-size="15" text-anchor="start" fill="#e6edf3">scope</text><rect x="144" y="208" width="14" height="14" rx="3" fill="#facc15"/><text x="164" y="221" font-size="15" text-anchor="start" fill="#e6edf3">estimate</text><rect x="274" y="208" width="14" height="14" rx="3" fill="#34d399"/><text x="294" y="221" font-size="15" text-anchor="start" fill="#e6edf3">drawing</text><rect x="14" y="232" width="14" height="14" rx="3" fill="#f472b6"/><text x="34" y="245" font-size="15" text-anchor="start" fill="#e6edf3">two points</text><rect x="144" y="232" width="14" height="14" rx="3" fill="#c084fc"/><text x="164" y="245" font-size="15" text-anchor="start" fill="#e6edf3">risks</text><rect x="274" y="232" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="294" y="245" font-size="15" text-anchor="start" fill="#e6edf3">close</text></svg>
```

The second reading justifies the rule from the first pass, "the middle absorbs it". And it changes if the weights change. If the person leading says they want to see depth, the weight of the two points goes up and another part pays. The question "where would you like more time?" at minute zero is a way of asking for the weight.

## Reserving the end is worth more than rushing
The model above supposes that you control every minute. You do not. Scope turns into a good conversation, the estimate gets stuck, the drawing needs a correction. What happens to the close?

::: teorema The block that stretches
Suppose the parts before the detail run late, in total, by $D$ minutes against the plan, that the detail has $e$ planned minutes and can shrink to zero, and that risks and close take what was planned. If the detail absorbs the delay, the end stays intact exactly when $D \le e$. If the detail keeps its $e$ minutes, the end stays intact exactly when $D \le 0$.
:::
::: demonstracao
The detail starts $D$ minutes later than planned. In the first case it lasts $\max(0, e - D)$ and ends at the planned time if $e - D \ge 0$; if $D > e$, it starts after the time at which it should have ended, and the end loses $D - e$. In the second case it lasts $e$ and ends $D$ later than planned, which preserves the end only when $D \le 0$. $\blacksquare$
:::

The statement is short and the effect is large, because delay is the common case. The program draws conversations in which each part takes, on average, 16% longer than planned.

```python rodar
from random import Random

PLAN = (8, 5, 10, 14, 5, 3)
DRAWS = 20_000


def conversation(draw, protect_end):
    clock = 0.0
    for part, planned in enumerate(PLAN):
        if part == 5:
            return 45 - clock
        spent = planned * draw.lognormvariate(0.1, 0.3)
        if protect_end and part == 3:
            spent = min(spent, max(0.0, 37 - clock))
        clock += spent


def measure(protect_end):
    draw = Random(45)
    left = [conversation(draw, protect_end) for _ in range(DRAWS)]
    full = sum(s >= 3 for s in left) / DRAWS
    none = sum(s <= 0 for s in left) / DRAWS
    return full, none


for name, protect in (
    ("follows the plan", False),
    ("protects the end", True),
):
    full, none = measure(protect)
    print(f"{name}: full close {full:.0%}, no close {none:.0%}")
```

With no rule, two thirds of the conversations finish with no close at all. With the rule of ending the detail at minute 37, that falls to a tenth. The draw assumes independent delays and an invented average, so read the direction and not the decimal place.

One detail of the result is uncomfortable: even with the reservation, only 44% of the conversations have the full three minutes of close. The reason is that the risks part also runs over. Protection needs **two stops**, one at 37 and another at 42. The third exercise measures how much that second stop buys.

```svg alt="Bars with the share of conversations that finish with no close. Following the plan, 67 in every 100. Protecting the end, 10 in every 100." legenda="Each bar counts simulated conversations. Both people run equally late; the only difference is what they do at minute 37."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">of every 100 conversations, how many</text><text x="14" y="48" font-size="15" text-anchor="start" fill="#a9b7c6">finish with no close</text><text x="14" y="82" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">follows the plan</text><rect x="14" y="92" width="330" height="24" rx="6" fill="#17202c"/><rect x="14" y="92" width="221" height="24" rx="6" fill="#fb8b8b"/><text x="388" y="110" font-size="18" text-anchor="end" fill="#fb8b8b" font-weight="700">67</text><text x="14" y="152" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">protects the end at minute 37</text><rect x="14" y="162" width="330" height="24" rx="6" fill="#17202c"/><rect x="14" y="162" width="33" height="24" rx="6" fill="#34d399"/><text x="388" y="180" font-size="18" text-anchor="end" fill="#34d399" font-weight="700">10</text></svg>
```

## Thinking aloud is three different things
Almost all advice on technical interviews says "think aloud". Psychology uses the expression in a narrow sense, and the difference decides whether talking helps or hinders.

In 1980 Anders Ericsson and Herbert Simon proposed that a person can speak what they are thinking without changing their accuracy, and that accuracy changes when the instruction asks for something extra, such as explaining or describing. Mark Fox, Ericsson and Ryan Best tested that proposal in a meta-analysis of 94 studies, with almost 3,500 participants. Speaking one's thoughts had an effect indistinguishable from zero, $r = -\text{0.03}$. Asking for an explanation is another procedure, and there the prediction is that performance changes [@fox2011].

Jonathan Schooler, Stellan Ohlsson and Kevin Brooks add a caveat. In four experiments, verbalising hindered problems that depend on a flash of insight, and did not hinder those solved step by step [@schooler1993].

With that, separate:

| Kind of speech | Example | What to expect |
|---|---|---|
| Letting out what is already in your head | "thirty-three times four hundred and eighty…" | little effect on accuracy |
| Explaining to someone | "I choose the database because write volume is low" | changes the thinking, and asks for time |
| Narrating to look busy | "so, okay, now I'm going to think here about the part…" | does not inform |

The first row describes a laboratory. The second is what the design interview asks for, almost always without saying so. **Explaining is extra work**, and extra work needs time in the script. That is why fourteen minutes serve two topics, not five. The link between the meta-analysis and the division of time is an inference of this lesson.

::: exemplo Asking for silence without losing the room
"I need one quiet minute to put three options in order. I'll come back and tell you all three."

The sentence does four things: it asks, says how long, says what for and promises what comes next. After the minute, start with the options and not with the path to them: "there are three; I go with the second, because of the write volume".
:::

## What the whiteboard shows and what it loses
Nicolas Mangano and colleagues analysed more than fourteen hours of design by eight pairs of professionals in front of a whiteboard. The sessions lasted one hour and forty-seven minutes on average, on the same two-page brief [@mangano2015, p. 4 of the manuscript]. Three of their numbers serve your script.

- **The pairs stopped to review what they had done every 9 minutes, on average, for 49 seconds** [@mangano2015, p. 16 of the manuscript]. Carry this over to the interview with care: four or five one-minute stops in forty-five. In Yara's case, they are the passages between parts.
- **They simulated use about 18 times per session**, saying how the data or the person would move through the design. This served to propose, refine, evaluate and uncover consequences [@mangano2015, p. 15-16 of the manuscript]. That was how Yara found the missing arrow.
- **In 76% of the times an alternative was discussed, nothing of it stayed on the whiteboard** [@mangano2015, p. 17 of the manuscript].

The third is the most useful. Two people working together have no need to record the refused alternative, because both were there. Whoever assesses you was there too, but will write the form later, looking at the board or at a photo of it. **If the refused option is not written down, it may as well never have existed.** Reserve a corner with two columns, "chose" and "refused because", and one line for each decision. It costs ten seconds a line. The advice is ours; the data are theirs.

The pairs used lists and free-form sketches far more than formal notation [@mangano2015, p. 10 of the manuscript]. So can you. A box needs a name, an owner and an arrow with a verb. The levels of detail are in [aula:c4cont].

In a video call the whiteboard changes its nature. The person draws in a tool they may never have opened, and whoever leads sees a screen, without the hands. Agree beforehand which tool it will be, and have a plan that does not depend on it: boxes as text, one per line, with the arrows written as "map reads from booking". A text drawing made calmly informs more than a diagram that fights with the cursor.

## Four ways off the plan, and what each one costs
The plan exists to be remade. Four situations account for most of the changes we see in practice sessions; the list is teaching experience, not a study.

**The change of scale.** At minute 30: "what if there were ten festivals on the same day?". Go back to the estimate out loud, for a minute or two, and say what stays the same before saying what changes. In Yara's case, writes go from 33 to about 330 a second, spread over ten times more seats. Booking still serves. The waiting room and the map copy, which receive twenty thousand reads a second, need more machines. Cost: three to five minutes, taken from the second point in depth.

**The question that opens a new topic.** "How would you detect bots?" Ask whether the person wants that in place of what was agreed. If so, swap. If it is curiosity, answer in one sentence with the first measure you would try and go back. Cost: thirty seconds or fourteen minutes, and the other person decides which.

**The disagreement.** "I wouldn't use a relational database here." Before defending, ask for the reason. It may be a test, a preference or a missing fact. "What are you seeing that I haven't seen?" is an honest question and buys time to think. If the reason changes the estimate, change your mind out loud. If it does not, say what would have to be true for you to agree. Cost: two minutes well spent, because this is the scene that most resembles the job.

**The mistake found late.** At minute 33 you realise that the scope estimate was ten times too small. Say so at once: "I was out by ten; it is three hundred and thirty, not thirty-three. The database still copes, the payment window does not change, and the waiting room has to be bigger". Cost: one minute. Hiding it costs more, because the person leading may already have noticed.

What the four have in common: the person says what changes, what stays and where the time comes from.

## Lines for the passages
What gets lost most often on the day is the sentence that changes the subject. Write your own; these serve as moulds.

| Moment | What to say |
|---|---|
| Opening | "I thought of dividing it like this. Would you like more time on any part?" |
| Closing scope | "I have two more doubts. I will assume this and this, and carry on." |
| Dropping the estimate | "120 or 130 gives the same design. I'll stop here." |
| Going back to scope | "The drawing brought up a question that changes everything: does the box office sell from the same stock?" |
| Choosing the detail | "I would go for the seat, because it is the biggest pain. Would you prefer another point?" |
| Being interrupted | "Good question. Shall I answer now in one sentence, or keep it for the risks?" |
| Cutting yourself short | "This is good for another ten minutes. I'll stop, to talk about what can go wrong." |
| Not knowing | "I don't know that limit. I would find out by measuring like this." |

The last one has a lesson of its own, [aula:naosei].

## What changes when the role is principal
Titles change meaning between companies, and no public ruler defines "principal". A ruler of responsibility can be used instead. SFIA, an international framework of digital skills, describes seven levels. At the fifth, the person works under broad direction, influences critical decisions in their domain and assesses a range of solutions [@sfia5]. At the sixth, they have defined authority over a significant area, including technical, financial and quality aspects, influence the formation of strategy and speak to audiences with divergent objectives [@sfia6]. Treating "senior" as close to the fifth and "principal" as close to the sixth is this lesson's reading, not SFIA's.

The contrast helps because it shows what does **not** change: the technical demand. The sixth level adds; it does not replace. Sabine Sonnentag's research points in the same direction. In 29 software projects, the 33 people named by colleagues as excellent, out of 200, did not spend more time than the others on design, coding or testing. They took part in more review meetings and consultations [@sonnentag1995]. It is an old study, based on peer nomination, and it describes work, not interviews.

There is also a warning from someone who has listened to many people in these jobs. Will Larson reports that companies tend to have weak processes for the top of the technical career, and that a common mistake is to look for someone like a senior, only better at everything [@larson2020, chapter "Designing a Staff-plus interview loop"]. He describes four different ways of doing the job: those who guide a team, those who look after the direction of an area, those who go into hard problems and those who extend the reach of someone in senior management [@larson2020, chapter "Staff engineer archetypes"]. It is a practitioner's reading based on conversations, not a study. Its use for your script is one question, asked before the day of the interview: **what kind of work does this role do, and what does the design conversation want to see?** A role that looks after an area's direction gives weight to the transition. One that goes into hard problems gives weight to the second point in depth.

In terms of conversation, five things come to be expected.

| Topic | Solid answer | What more is expected of a principal |
|---|---|---|
| Problem | asks for volume and deadline | asks which pain matters most and who loses if it stays |
| Options | compares two techniques | includes "do not build" and "buy" among the options |
| Decision | states the choice and the reason | says whose decision it is and what would change it |
| Transition | draws the destination | says how to leave the current system without stopping sales |
| Afterwards | mentions monitoring | says which measure, at which limit, changes the plan |

The time budget follows. A possible split for that role is scope 9, estimate 4, drawing 8, two points 13, transition and risks 8, close 3. It still adds up to 45. The drawing loses two minutes, because boxes are the part most people know how to do, and judgement gains three.

### The same topics, with the weight moved
It is worth seeing the principal split minute by minute, still with Cortina Aberta.

- **0 to 9, scope.** Beyond volume and deadline: who signs off the change to the payment window? What happened last year after the repeated seat? Has the network tried to solve it before? The answers say whether the problem is technical or whether someone already knew and could not act.
- **9 to 13, estimate.** The same one, with an extra line: how many days a year are festival days? If there are three, paying all year for festival capacity is a decision, and deserves to be said. Talking about cost has its own lesson, [aula:custo60].
- **13 to 21, drawing.** The same boxes, with a mark on each: exists already, buy, build.
- **21 to 34, two points.** One of them may stop being a mechanism and become a boundary: who owns the seat when the box office and the website sell from the same stock?
- **34 to 42, transition and risks.** How to leave the current system, with a criterion for stopping and for going back.
- **42 to 45, close.** What is decided, who decides, when it is reviewed.

### Three questions that test this height
Whoever leads usually raises the level with short questions. Recognise what each one is looking for.

1. **"What if you can't hire anyone?"** It looks for whether the design depends on a team that does not exist. A good answer removes pieces, and says which capability is lost.
2. **"Who will be against it?"** It looks for whether you see people in the system. At Cortina Aberta, the shorter window may annoy the people who answer the telephone and help those who pay slowly. A good answer names that group's real loss, not their resistance.
3. **"What would make you give up on this idea?"** It looks for a limit. "If the median time to pay goes above two minutes, the three-minute window does not work, and I would go back to the waiting room as the main control."

None of the three asks for more technology. All three ask you to have thought about the day after the drawing.

### The same question, two answers
**Otávio:** "How do you replace the current site with this one?"

**Solid answer:** "I would develop the new booking, test it in parallel and switch over one night."

**Principal's answer:** "The first thing to change is not even the system: it is the eight-minute window, which is a setting, and which already reduces the part of the house that is held. Then I would move one small theatre to the new booking, with the old one switched off for that theatre only, because two owners of the same seat is what we want to avoid. If in four performances there is no repeated seat and no complaint about the window, ten more move. If there is, that theatre goes back within a day, and I need the network to accept, beforehand, that this may happen. The festival waits for the second year, unless the network wants to run the risk, and then I show what is still untested."

The second is not more technical. It has an order, a criterion for stopping, a way back and a conversation with the person paying. It is also longer, and that is a danger: the listener may have lost the thread halfway. Practise the two-sentence version: "I change the window tomorrow, because it is a setting. Then I switch theatre by theatre, each with a single owner, and with a way back within a day."

# quebre
## What the experiment with 48 students shows, and what it does not
The most cited study on technical interviews and pressure is from 2020. Behroozi, Shirolkar, Barik and Parnin randomised students to solve the same programming problem at a whiteboard. One group was alone in a room. The other solved it while speaking aloud in front of a person who watched.

| Measure | In private | Watched |
|---|---|---|
| Participants in the analysis | 22 | 26 |
| Did not solve the task | 36.3% | 61.5% |
| Median of correct tests, out of 3 | 3 | 1 |
| Mean of correct tests, out of 3 | 2.29 | 1.58 |

The difference in marks is significant, with an effect of $d = \text{0.57}$ [@behroozi2020, p. 484-486]. Notice what changes with the number you choose. The abstract says performance falls by more than half, and that is the **median**, from 3 to 1. By the **mean**, the fall is about 31%. Both sums are right. Anyone who repeats "half" without saying half of what promises more than the data deliver.

```svg alt="Two pairs of bars. Median: 3 correct tests alone and 1 watched. Mean: 2.29 alone and 1.58 watched." legenda="The same two groups, summarised in two ways. The median jumps because the middle person in one group got everything right, and the middle person in the other got one."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">median of correct tests</text><text x="96" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">alone</text><rect x="104" y="38" width="270" height="20" rx="4" fill="#34d399"/><text x="96" y="80" font-size="15" text-anchor="end" fill="#a9b7c6">watched</text><rect x="104" y="64" width="90" height="20" rx="4" fill="#fb8b8b"/><text x="104" y="106" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">from 3 to 1: down 67%</text><text x="14" y="140" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">mean of correct tests</text><text x="96" y="166" font-size="15" text-anchor="end" fill="#a9b7c6">alone</text><rect x="104" y="150" width="206" height="20" rx="4" fill="#34d399"/><text x="96" y="192" font-size="15" text-anchor="end" fill="#a9b7c6">watched</text><rect x="104" y="176" width="142" height="20" rx="4" fill="#fb8b8b"/><text x="104" y="218" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">from 2.29 to 1.58: down 31%</text></svg>
```

Three limits change how the result can be used in this lesson.

**Two things changed together.** Those who were watched were also speaking aloud. The experiment does not separate the weight of each. The meta-analysis by Fox, Ericsson and Best, on speech in laboratory conditions, found an effect close to zero for thinking aloud [@fox2011]. If it holds here, the main suspect is the audience, not the speech. The 2020 authors recall other work in which speaking during the task increased errors [@behroozi2020, p. 489]. The question is open.

**The person watching did not converse.** They answered "complete to the best of your ability" and nothing more [@behroozi2020, p. 483]. The authors say they do not know whether someone who interacts would help or hinder [@behroozi2020, p. 488]. A design interview is conversation. The result does not carry over to it whole.

**They are students, on a coding problem.** Nobody there had a job at stake.

What can be taken away is a piece of prudence: being watched costs attention, above all at the beginning, which many people in the study described as the hardest part [@behroozi2020, p. 485]. It is a good reason for the first minutes of your script to be questions, which you can bring prepared, and not a drawing you have to invent.

## The second study has a fragile comparison group
Two years later, Behroozi, Parnin and Brown compared recorded interviews, with nobody in the room, with the whiteboard ones. The recorded ones had more words with content per minute (75.5 against 63.7), and the speech was judged effective in 83% of them, against 54% [@behroozi2022, p. 299]. It seems to settle the matter.

Read the method first. The whiteboard group was not randomised alongside: it is the data from the 2020 study. Their problem was a different one. The time limit was 30 minutes, and for the recordings it was one hour. One group wrote on a whiteboard, the other in an editor [@behroozi2022, p. 296-297]. The authors themselves warn that the differences limit the comparison of correctness [@behroozi2022, p. 300]. Four things changed at once, and only one of them was someone's presence.

That does not make the study useless. It shows that it is possible to assess well without an audience, which matters to those who design processes. But it cannot be used to tell a candidate "you lose so many per cent by speaking live".

## One case measures little, even when well run
Medicine went through this problem earlier. In 1975 Ronald Harden and colleagues replaced the traditional clinical examination with a series of short stations, each with a set task and marking list, to have more control over what was being assessed [@harden1975]. The format spread, and decades of data make it possible to ask what made it reliable.

Michael Brannick, Habibe Erol-Korkmaz and Matthew Prewett gathered 188 reliability coefficients from 39 studies. The average across stations was 0.66, with an interval of 0.62 to 0.70, and it rose with more stations and with more examiners at each. Interpersonal skills came out less reliable across stations than clinical ones [@brannick2011]. Cees van der Vleuten and Lambert Schuwirth sum up the strongest claim in the field: reliability depends less on standardising and more on **sampling**, that is, on gathering several observations, by several people, in several contexts [@vandervleuten2005].

Bring that into your room. A forty-five minute conversation about ticket sales is **one** observation. The person may have done badly because they have never bought a ticket in their life, and well because they once worked in a box office. Two consequences, which are our inference:

- **For the assessor:** two short cases, with two people, say more than one long case with one. The sum of how the average mark improves is in [aula:rubrica].
- **For the person assessed:** a refusal after one case is a noisy measurement. Learn from the feedback, and do not conclude from it who you are.

The advice seems to quarrel with what the defenders of structure say in [aula:contratar]. The quarrel is smaller than it looks. Structure ensures that the observations speak of the same thing; sampling ensures that there are enough of them. A very well structured case is still one case.

## The assessor does not see the same thing as you
Ford, Barik, Rand-Pickett and Parnin analysed 70 evaluations of mock interviews, made by people from nine companies. The criterion was called "problem solving". Some of the assessors read it as knowledge of algorithms; others, as knowing how to converse while solving [@ford2017, p. 4]. There were differences between companies in five of the six criteria and, in the pairs where the analysis located the difference, the same company was always present [@ford2017, p. 3].

These are practice interviews, at one university, and the companies were partners of the department. Even so, the finding has a consequence for the forty-five minutes: **the weight of each part is not written in the brief**. Asking about it at the start is not weakness. It is the information that most changes how the time is divided.

One criterion on that form deserves criticism. It included keeping eye contact and not slouching in the chair [@ford2017, p. 2]. That measures a way of being in the room, not a way of designing systems. People think while looking at the board, at the table, at nowhere. Whoever builds the form can remove that line without losing anything they need to know. Whoever is being assessed can mention it once, if they wish: "I look at the drawing while I think; I am listening".

## Preparation has a cost, and it does not fall equally
This course teaches you to practise for a forty-five minute conversation. It is right to say who pays for that.

Stephanie Lunn and colleagues heard from 740 computing students at three universities in Florida. Hours of paid work, inside or outside the field, were associated with when and how much people prepared, with a much stronger link for those already working in the field. And preparation was associated with the number of offers received [@lunn2021, p. 14-16]. These are associations, in data reported by the people themselves, and the authors decline to read a cause into them [@lunn2021, p. 19]. They fit what Behroozi, Parnin and Barik read in comments on a programming forum, where practice time appears as one of six recurring complaints [@behroozi2019, p. 3].

In Brazil we found little. An undergraduate dissertation at the Federal University of Ceará heard 18 people who recruit software engineers, in six groups. At the technical stage, three problems among early-career people appeared: superficial use of terms, expectations not aligned with the test, and presenting work they had not done [@setubal2023, p. 46]. Notice that the second is partly a failure of whoever sets the test: expectations are aligned by saying what they are.

The practical consequence for you: practise the conversation, not hundreds of cases. Three cases practised with a clock and feedback, and revisited, teach what twenty read ones do not. That proportion is teaching experience, not a measurement; the plan with intervals is in [aula:planotreino].

## When the script turns into theatre
The script can go wrong in a way nobody notices at the time. The person keeps to the minutes, goes through every part, uses the right sentences and does not answer what was asked. Some signs:

- The scope has the same eight questions in any case.
- The estimate is made and never used again.
- The detail is the topic the person knows, not the one the estimate pointed to.
- The cut is announced elegantly at a moment when the person leading wanted to go on.

The criterion that separates method from theatre is one question: **would any decision in your design be different if the answer during scope had been another?** In Yara's case, yes. If the payment window were one minute, the estimate would not have pointed to it, and the second point in depth would be another. If nothing would change, the scope was decoration.

There is a more recent version of the same problem: the generated script, read out. Nathalia Gomez and colleagues tested an interviewer simulated by artificial intelligence with 20 students; several people reported gains in confidence and in clarity when explaining decisions, and problems with the rhythm of the conversation [@gomez2025, p. 1]. It is a small study, with no comparison group, and it measures perception. Using one to practise out loud seems reasonable. Bringing the ready-made answer into the room is another matter, and [aula:usoia] deals with how to declare the use.

## When not to use this split
- **A thirty-minute conversation.** One point in depth, not two. Shrink the detail first, as the sharing sum showed.
- **The person leading has brought a design.** The exercise is critique. Replace "overall drawing" with "what I understood" and spend the time on risks.
- **A take-home task with a defence.** The scope has already been done in writing. Start with the decision.
- **The person leading wants to explore a single topic.** Follow. Say in one sentence what you are leaving out, so that the absence is a choice made by both.

## If you are the one leading
All this changes sides when you are in the other chair. The 2020 authors offer guidance that they themselves call hypotheses to be tested: letting the person think alone for a few minutes and asking for the explanation afterwards, not during [@behroozi2020, p. 489]. We add what follows from this lesson.

1. Say in the invitation how long it lasts, what the criteria are and whether there will be a whiteboard, paper or a screen. The authors of the programming forum study recommend exactly that, handing over the criteria beforehand [@behroozi2019, p. 2].
2. Open with the weight: "I am more interested in the detail than in a pretty drawing".
3. Offer two minutes of silence after the brief, to everyone, and not only to those who seem to need it.
4. Announce the time halfway and with ten minutes left. Measuring whether the person looks at the clock is not worth losing what they never got to say.
5. Write the evidence, not the impression: "refused the lock with the number of writes a second", instead of "seems mature".
6. Make sure the last questions are theirs.

Item 4 is debatable, and worth debating. If the job involves running meetings with a finishing time, managing time is part of what is being assessed. Then say so beforehand. What is unfair is assessing a skill in secret.

# agora
::: exercicio Warm-up
The plan is 8, 5, 10, 14, 5 and 3. You finish the overall drawing at minute 27. At which minute do you end the detail, how many points fit and what do you say to the person leading?
:::
::: solucao
The detail still ends at minute 37, so ten minutes remain instead of fourteen. One point treated well fits, or two short ones. A point that gets as far as the failure needs six to seven minutes in Yara's case; two do not fit. The sentence: "I have ten minutes for detail; shall I take one point to the end or two on the surface?". The answer also tells you what the person values.
:::

::: exercicio The held seat
A smaller house in the same network opens 3,000 seats, and everything would go in five minutes. The payment window is eight minutes. How many seats can be held at the same time? What window would limit held seats to half the house?
:::
::: solucao
That is $\text{3,000} / 300 = 10$ seats a second. In $480$ seconds it would be $\text{4,800}$, more than the house has. The answer is 3,000: **the whole house can be held without a single ticket paid for**. To limit it to 1,500, the window is $\text{1,500} / 10 = 150$ seconds, two and a half minutes.

The sum is the same relation between arrival, length of stay and number present that is in [aula:little]. It supposes that people take the whole window, so it is a worst case. Say so when you present it: "in the worst case, and I would measure the real time".
:::

::: exercicio The second stop
The simulation in "Line by line" showed that reserving the end at minute 37 leaves the close whole in fewer than half of the conversations. Change the program so that risks also stop, at minute 42, and compare.
:::
::: solucao
```python rodar
from random import Random

PLAN = (8, 5, 10, 14, 5, 3)
DRAWS = 20_000


def left_for_the_close(draw, stops):
    clock = 0.0
    for part, planned in enumerate(PLAN[:-1]):
        spent = planned * draw.lognormvariate(0.1, 0.3)
        if part in stops:
            spent = min(spent, max(0.0, stops[part] - clock))
        clock += spent
    return 45 - clock


for name, stops in (
    ("no stops", {}),
    ("stop at 37", {3: 37}),
    ("stops at 37 and 42", {3: 37, 4: 42}),
):
    draw = Random(45)
    left = (left_for_the_close(draw, stops) for _ in range(DRAWS))
    full = sum(s >= 3 - 1e-9 for s in left)
    print(f"{name}: full close in {full / DRAWS:.0%}")
```
Two stops take the full close from 44% to 99%. The price shows up elsewhere: some conversations end with short risks. That is acceptable because the most important risk comes first. If you can only remember one number during the conversation, remember 37; if you can manage two, 37 and 42.
:::

::: exercicio Who shrinks more
In the model in the section "Line by line", each part yields $w_i (1 - e^{-t_i/\tau_i})$. Suppose that all of them receive some time before and after the total falls from $T$ to $T - \Delta$. Show that part $i$ loses $\Delta\, \tau_i / \sum_j \tau_j$, regardless of the weights. Check it with the move from 45 to 30 minutes.
:::
::: solucao
At the optimum, $t_i = \tau_i \ln \frac{w_i}{\tau_i \lambda} = \tau_i\left(\ln \frac{w_i}{\tau_i} - \ln \lambda\right)$. If the price goes from $\lambda$ to $\lambda'$, part $i$ changes by $-\tau_i (\ln \lambda' - \ln \lambda)$. The changes add up to $-\Delta$, so $\ln \lambda' - \ln \lambda = \Delta / \sum_j \tau_j$. Substituting, the loss is $\Delta\,\tau_i/\sum_j \tau_j$. $\blacksquare$

The paces add up to $4 + \text{2.5} + 5 + 9 + \text{2.5} + \text{1.5} = \text{24.5}$. With $\Delta = 15$, the two points in depth lose $15 \times 9 / \text{24.5} \approx \text{5.5}$ minutes and the close loses $15 \times \text{1.5}/\text{24.5} \approx \text{0.9}$. The program showed, rounded, 16 to 11 and 3 to 2.

The lesson takes the matter away from taste: the part that gives way is not the least important one. It is the **slowest to yield**. The weight decides how much it receives; the pace decides how much it gives back.
:::

::: exercicio Mend the answer
Rewrite in up to three sentences: "So, I would use microservices, with Kafka and a cache, because it scales better and it's what the market uses, and then you can grow a lot."
:::
::: solucao
One version, for the Cortina Aberta case: "I keep a single service for booking, because it is thirty-three writes a second and I need a transaction to guarantee the seat. I separated the reading of the map into an in-memory copy, which takes the two thousand requests a second and may lag by two seconds. I would split booking into another service if a second company came to sell the same seats."

What changed: each choice gained a number, a trade-off and a trigger. The product names went, and nobody missed them. Other mistakes, with their repairs, are in [aula:erros].
:::

::: exercicio Qualifying level: two forms, one conversation
A fictional company recorded, with consent, Ravi's interview for a principal role. Two people assessed the same recording without talking to each other.

| Criterion (1 to 5) | Assessor A | Assessor B |
|---|---|---|
| Understands the problem | 5: "asked which pain came first" | 3: "spent 14 minutes asking" |
| Drawing | 2: "was incomplete" | 2: "the payment part was missing" |
| Depth | 4: "one point, all the way to failure" | 2: "covered only one of the two points" |
| Judgement | 4: "refused an option with a number" | 4: "said when he would change his mind" |
| Communication | 5: "announced every cut" | 2: "went quiet twice for a minute" |

The invitation said "45 minutes, system design". The criteria were not sent. The person leading interrupted at minute 6 to tell a story about the company, for five minutes. (a) Where do the marks disagree about the fact and where do they disagree about the value of the fact? (b) What do you recommend in this case? (c) What changes in the process? Write up to one page.
:::
::: solucao
**There is no single answer.** This is a defensible one, followed by the marking criteria.

*(a)* On drawing and judgement the two agree. On the other three, **they describe the same fact and give it different values**: fourteen minutes of questions, a single point, silence. That is not settled by reviewing the recording, because nobody saw it wrongly. It is settled by saying what the job needs. There is also a fact neither recorded: five of the fourteen minutes of scope belonged to the person leading. Take them away and nine remain, one more than the usual split.

*(b)* I would not take the average. A's is 4.0; B's, 2.6; the midpoint, 3.3, describes neither reading. I would give both of them three written questions, before they talk to each other: for this job, is one point taken to failure worth more or less than two on the surface? Is an announced minute of silence a problem in this work? Does the interruption change your mark for scope? If doubt remains, a short conversation about the missing part, payment, with twenty minutes and advance notice. The reason for giving that chance is that the gap has a known cause in the process, not that Ravi "deserves it".

*(c)* Send the criteria with the invitation. Write, for each criterion, what a 2 is and what a 4 is. Take what the person leading says off the clock. Remove "did not go quiet" from communication, or justify in writing why the job needs it.

**Marking criteria.** A good answer (1) separates fact from value, instead of saying that someone got it wrong; (2) finds the five hidden minutes; (3) refuses the average with a reason; (4) proposes something that would also hold for other people in the same process; (5) admits what it does not know, for example whether other candidates were interrupted too. Marks are lost by deciding on sympathy and by turning the solution into a new six-stage process.

**Another defensible answer:** keep the mark from the process as it stands and refuse, if the other people took the same test under the same conditions and the job demands breadth. It only holds if the conditions really were the same, and the interruption puts that in doubt.
:::

## A small piece of research that fits in two months
**Question.** Does telling the candidate the weight of each part change how they divide the time, and does it improve agreement between assessors?

**Design.** Twenty-four volunteers, from a community or a class, in forty-five minute mock interviews with the same fictional case. Half, at random, receive the weights in the invitation; the other half receive only the length. The person leading follows a fixed script. Three people mark the recordings without knowing the group.

**Measures.** Minutes per part, counted from the recording. Number of alternatives refused out loud. Agreement between the three marks, per part.

**Analysis.** Difference of means with an interval, and the complete list of results, even those that show nothing. With twelve per group only a large difference will appear: for a standardised difference of 0.57, the one in the 2020 study [@behroozi2020, p. 486], twelve per group are few. Treat the result as a pilot and use it to work out the size of the next one.

**Threats.** A volunteer is not a candidate, and there is no job at stake. A single case may favour those who know ticket sales. The person leading may guess the group from the opening words. Record with permission, delete on the agreed date and do not use the recordings to assess anyone for real; [aula:lgpd] explains why.

# lembrar
## What is firm and what is custom
**Proved, within the model:** if each minute yields less than the one before, the best split equalises the value of the last minute of each part; and when time shrinks, what yields most slowly gives up most.

**Measured, with limits:** people with engineering experience scope the problem more [@atman2007]. Professionals at a whiteboard stop to review every nine minutes, on average, and almost never leave the refused alternative in writing [@mangano2015, p. 16-17 of the manuscript]. Being watched while speaking reduced students' accuracy on a coding problem [@behroozi2020, p. 486].

**Custom, useful and debatable:** forty-five minutes, the order of the parts, the numbers 8, 5, 10, 14, 5 and 3.

::: debate Explain during or afterwards?
**During.** This is what the design interview does. The assessor sees the path, can ask and can help. At work, designing together is like that too.

**Afterwards.** The authors of the 2020 study suggest that the person solves first and explains next, to separate the ability to solve from the reaction to an audience [@behroozi2020, p. 489].

A middle way fits in forty-five minutes: two or three moments of short, announced silence, each followed by an explanation. Whoever chooses "afterwards" gains a cleaner measurement of reasoning and loses the conversation. Whoever chooses "during" gains the conversation and also measures comfort with an audience. If the job has a large audience, that may be fair. The criterion is to declare which of the two things is to be measured.
:::

::: debate Does the clock belong to you or to the person leading?
Some argue that managing time is part of what is assessed at a high level, and that announcing it spoils the measurement. Others answer that a hidden rule measures familiarity with the game, and that familiarity depends on having had someone to practise with. The study with 740 students gives weight to the second side: preparation and life circumstances go together [@lunn2021, p. 14-16].

Our position: the skill may be assessed, provided it is announced. Say "you manage the forty-five minutes". Whoever reads that in the invitation arrives knowing what will be looked at.
:::

## Open problems
::: aberto Does the person leading help or hinder when they converse?
In the 2020 experiment the person watching stayed quiet, and the authors say they do not know whether someone who interacts would improve or worsen performance [@behroozi2020, p. 488]. For the design interview, which is all conversation, it is the central question. *How to investigate:* the same case, three randomised conditions (silence, neutral questions at fixed minutes, free conversation), with marks given by people who do not know the condition. *Threat to validity:* "free conversation" varies with the person leading; several people would have to lead in all conditions. *What would change the conclusion:* if neutral questions already recovered what the audience took away, the problem would be the silence, and the repair would cost almost nothing.
:::

::: aberto Does what holds for students hold for professionals?
Both experiments used students from one university, and the authors ask for studies with professionals and with people who are really looking for a job [@behroozi2022, p. 301]. Length of career may change everything: more practice in technical conversation, more to lose, less recent whiteboard training. *How to investigate:* repeat the design with people with five to twenty years of experience and an architecture case. *Threat:* those who agree to take part in a study tend to be those who feel comfortable with it. *What would change the conclusion:* an equal effect among professionals would indicate that experience does not protect against the audience.
:::

## For Monday
1. Write your split on a card, with both stops marked: end of the detail and end of the risks.
2. Design three cases against a stopwatch. Note how long each part really took and correct the card.
3. Record one of them. Count how many refused alternatives appear **in writing**. If it is zero, start there.
4. Practise three sentences: the one for minute zero, the one for the cut and the one for the minute of silence.
5. Ask a colleague to change the order halfway, and practise saying what was left for later.

## What to take to a panel
Agree the clock and ask for the weight of the parts. Make the estimate work: it chooses what goes in depth. Explain choices, instead of narrating gestures. Leave in writing what you refused. Stop twice, once to save the risks and once to save the close. For a principal role, say whose decision each one is, how to leave what exists today and which measure would make you turn back. And if everything goes out of order, the question that puts the conversation back together stays the same: what does this person still need to hear from me?
