# ideia
## Two identical lists that do not say the same thing
Someone goes to the market with a shopping list. A detective follows, writing down everything that goes into the trolley. At the till, the two pieces of paper carry the same words. They are still different things, and the difference shows when something does not match.

If the trolley does not match the shopping list, the trolley is wrong: the shopper goes back to the shelf. If it does not match the detective's list, the list is wrong: the detective crosses it out and corrects it. The example comes from the philosopher Elizabeth Anscombe, and the philosophy of language calls the difference **direction of fit** [@green2020, section 3.1]. Some sentences must fit the world. Others are sentences the world must fit.

An interview brief mixes the two lists in a single paragraph. "The network has 40 branches" belongs to the detective: if there are 38, you correct the sentence. "We want an app by March" belongs to the shopper: if March arrives with no app, the sentence still stands, and it is the world that has fallen short.

::: definicao Decoding
To decode a brief is to say, for each sentence: **what would have to change if it and the world disagreed**, **who can change it** and **how many designs it still allows**. Whatever is left unanswered after that is the hidden question.
:::

The definition belongs to this lesson. It swaps a label, which you memorise, for three questions, which you ask.

## Seven kinds of sentence, and what to do with each
The first pass used four labels. The three questions in the definition put them in order, and bring out three more that tend to go by without a name.

| Kind | In the Ipê brief | What changes if it does not match | What to do |
|---|---|---|---|
| Fact | "40 branches" | the sentence | ask how old it is and who counted |
| Assumption | "would bring 20% more requests" | the sentence, once someone measures | mark it, and see what it decides |
| Constraint | "by March" | the design, which has to fit | ask who set it and what it costs to break it |
| Goal | not stated | the world | ask for it, with a number |
| Symptom | "goes down every Monday" | the world, and nobody has said how far | turn it over: what would good look like? |
| Ready-made solution | "new app" | the design has already been chosen | ask what it would solve |
| Presupposition | "new" assumes there is one already | nobody notices there is anything to change | say it out loud and confirm |

Look at the fourth row. The Ipê brief has a fact, a limit, an annoyance and an answer. **The goal is not there.** This is common, and it is the reason the lesson exists: the most important part of the problem tends to be the one people think they have already told you.

## A symptom is half a goal
"The booking system goes down every Monday" looks like a fact, because you can check it. Yet nobody would put it in a brief if it did not bother them. The sentence carries two things: a description, which is the detective's, and a displeasure, which is from the shopping list.

The second half is missing: how much would be acceptable. Going down one Monday a month? Serving everybody, with a wait? When you ask "what would have to happen on Monday for you to say it worked?", you complete the symptom and turn it into a goal. Davi did this when he replaced "the system goes down" with "cope with 9000 requests on Monday".

The gain is practical. A symptom admits countless solutions and no proof that any of them worked. A goal with a number lets you say, in June, whether it did.

## A ready-made solution is a question that has already adapted to you
In 1968 Robert Taylor interviewed professionals who staffed the desks of specialist libraries. He wanted to understand an odd job: helping people to ask not for what they know, but for what they do not know [@taylor1968, p. 180]. He described four levels of a need [@taylor1968, p. 182]:

1. the need as felt, perhaps a vague unease, which the person cannot even put into words;
2. the conscious need, a long and muddled description in their head;
3. the formalised need, a clear sentence about what is in doubt;
4. the **compromised** need, recast to fit what the person imagines the desk can offer.

The fourth level is what reaches you. Someone who needs help with appointments knows they are talking to technology people, and so asks for a piece of technology. "App" is Ipê's need translated into what Marta supposes is sold there.

This changes the tone of the conversation. A ready-made solution is neither stubbornness nor ignorance. It is a courtesy: the person did part of your job, with the vocabulary they had. Taylor reports that people often cannot define what they want, yet can discuss why they need it [@taylor1968, p. 185]. The question that opens the way is therefore about use: "when the app exists, what will be different on Monday?".

Taylor's study is old and qualitative. He recorded long interviews and proposed categories, without counting how often each thing happened. What he gives is a map, not a measurement.

```svg alt="Four steps going down from left to right. At the top, felt: something is wrong on Monday. Then conscious: nobody can book. Then formalised: serve everyone on Monday. At the bottom, compromised: I want an app. An arrow goes back up from compromised to formalised." legenda="Taylor's four levels with the Ipê case. The brief hands you the bottom step. To decode is to climb at least one."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="10" y="14" width="214" height="54" rx="8" fill="#241a33" stroke="#c084fc" stroke-width="2"/><text x="20" y="36" font-size="15" fill="#c084fc" font-weight="700">1. felt</text><text x="20" y="57" font-size="15" fill="#e6edf3">Mondays feel wrong</text><rect x="46" y="78" width="214" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="56" y="100" font-size="15" fill="#6aaeff" font-weight="700">2. conscious</text><text x="56" y="121" font-size="15" fill="#e6edf3">nobody can book</text><rect x="82" y="142" width="214" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="92" y="164" font-size="15" fill="#34d399" font-weight="700">3. formalised</text><text x="92" y="185" font-size="15" fill="#e6edf3">serve everyone on Monday</text><rect x="118" y="206" width="214" height="54" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="128" y="228" font-size="15" fill="#facc15" font-weight="700">4. compromised</text><text x="128" y="249" font-size="15" fill="#e6edf3">"I want an app"</text><path d="M332 233H362V169H306" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M296 169L307 163V175z" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M332 233H362V169H306"/></circle><text x="390" y="282" font-size="15" text-anchor="end" fill="#f472b6">to decode is to climb</text></svg>
```

## Requirements engineering reached the same division through logic
In 1997 Pamela Zave and Michael Jackson wrote a paper on what a set of requirements needs in order to be complete. The central distinction is grammatical. In the **indicative** mood are the sentences about how the world is, with or without the machine you are going to build. In the **optative** mood, the sentences about how we would like it to be [@zave1997, p. 7 of the manuscript]. They are the two lists from the market.

They add a piece the detective did not have. Let $R$ be what is wanted in the world, $S$ what the machine will do and $K$ what is known about the world. The work is finished when
$$ S, K \vdash R $$
that is, when the machine and the knowledge together guarantee the wish [@zave1997, p. 20 of the manuscript].

Read the formula with the case in hand. $S$ is "a new app exists". $R$ is "nobody is left without a place on Monday". $K$ is missing, and it is a $K$ that nobody said: that requests would spread out, or that the server would hold more. Without that sentence the argument does not close. **The hidden question is the premise missing for the requested solution to produce the desired effect.** This reading is the lesson's own, and the section "Line by line" shows how to use it.

## Other trades had to learn this too
Anyone who thinks that separating request from problem is a consultant's trick can look at Brazilian law.

- The Civil Code says that, in declarations of will, intention counts for more than the literal meaning of the words [@codigocivil, art. 112].
- The Code of Civil Procedure says that a claim put to a judge is interpreted from the whole of what was submitted, and in good faith [@cpc, art. 322, § 2].
- The public procurement law requires the study that opens a purchase to show the **problem to be solved**, from the point of view of the public interest, and the best solution to it. First the problem, then the solution [@lei14133, art. 18, § 1].

The three rules deal with very different situations, and none mentions interviews. What they share is the admission that the word spoken and the thing intended come apart, and that someone has the duty to bring them together without making things up.

The British government's service manual is more direct still. It warns that a team may be handed a solution that is already defined and that, before researching, it should question that solution and rewrite it as a problem. Its example: "an interactive map of contact centres" becomes "how to help someone who needs a face-to-face appointment to find the nearest one" [@govuk2026].

## How often this really happens
In the survey that compared companies in Brazil and Germany, one of the problems on offer was having stakeholders who struggle to separate a requirement from a solution they already know. In Germany, 13 of the 41 companies placed it among their five biggest problems, and it came fourth. In Brazil it did not reach the five most cited, a list led by communication flaws with the customer [@fernandez2015, p. 2-3].

There are two ways to read this. Perhaps the problem is smaller there. Or perhaps it goes by another name: a team that receives a ready-made solution and builds it without asking only finds out later, and then calls it communication. The study does not allow a choice between the two readings. The companies volunteered to take part, so the numbers describe that group.

## What stays with the neighbouring lessons
- Turning a vague word, such as "critical" or "millions", into a number belongs to [aula:pistas]. Here the unit is the sentence; there, the word.
- Which questions to ask, in what order, and what each is worth is in [aula:abrircaso].
- The time for each part of the interview is in [aula:metodosd].
- Marking the origin of each of **your** claims belongs to [aula:tresmarcas]. Here you mark other people's.
- Writing the full quality requirement belongs to [aula:atributos].

# imagine
## The note does not answer back, and the fridge has no boss
The note gets the main thing right: four short sentences that look alike call for four different attitudes. One is carried out, one is respected, one goes in the diary and the last is investigated.

It misleads in two ways. The first: whoever wrote it has left the house, and you have to guess. In an interview, the person is in front of you. Guessing when you can ask is the mistake, even when the guess comes out right.

The second: at home, everyone wants dinner to go well. In an organisation, whoever wrote the brief may gain from one of the solutions, may have promised the app in a meeting, or may know that the problem is elsewhere and not want to say so there. The sentence "guests are coming" left something out by oversight. In a brief at work, sometimes it was left out on purpose, and asking takes more care than courage.

# preveja
## Twenty-six sheep, ten goats and the captain's age
"There are 26 sheep and 10 goats on a ship. How old is the captain?" French and German researchers put this question to primary school children, and many answered with a sum on the numbers in the text [@verschaffel2002, p. 66]. The problem has no answer. They gave one.

It would be comfortable to conclude that children read badly. Lieven Verschaffel, who reviewed this literature, concludes something else: they read the rules of the game very well. School teaches, without saying so, that every problem a teacher sets has a solution, that there is only one, that the text holds everything needed and that the outside world stays out of the sum [@verschaffel2002, p. 70]. Inside those rules, answering "36" is sensible.

Replace "teacher" with "interviewer" and read the rules again. Anyone who has sat sixteen years of exams walks into the room with all four installed. The Ipê brief breaks every one: it may have no solution by March, it admits several, it hides what matters and it can only be solved with the outside world.

Age is no cure. In 2011, 68 future primary school teachers in the United States solved eight problems in which the direct sum gives an absurd answer. Taking reality into account, they were right, wholly or in part, 33% of the time. Without the two best-known problems, counting buses and lift trips, it was 16% [@contreras2011, p. 582].

## Warning "watch out for the catch" hardly helps
If the problem is forgetting the world, the fix seems to be reminding people of it. That has been tested several times, with discouraging results.

- Japanese children were told, at the top of the test, that some problems were odd and that they should write down the difficulties. Realistic answers did not rise significantly [@verschaffel2002, p. 68].
- In 2025, 131 people aged 14 to 61, outside school, were invited to think about reality before answering. No detectable effect. When the invitation was to think about **which operation to use**, they did worse [@wisenocker2025].
- In project planning, Roger Volkema saw something similar in 1983: telling people that formulating the problem well is important hardly changed the ideas they produced [@volkema1983].

What worked was changing the scene. Pupils who got the bus problem wrong on paper did far better when they had to telephone and order the vehicles for an outing [@verschaffel2002, p. 68]. And 229 students who practised on yes-or-no questions tied to the situation, in place of the usual sums, did worse on those questions and then showed more good sense in new problems [@kirkland2021].

Two habits follow, both better than telling yourself to "read carefully". Both are suggestions of this lesson:

1. **Pretend to make the call.** Before drawing, imagine you are about to telephone and order the solution. What would the person at the other end ask before taking the order?
2. **Swap "how many" for "does it fit".** Instead of "how many requests a day?", ask "on Monday, is there room for everyone?". The second question forces you to look at the situation.

## Understanding the text is not understanding the question
Sérgina Alencar gave 114 final-year students at a state school in Fortaleza, Brazil, four questions from Enem, the national exam at the end of secondary school. She asked first what the text was about and then what it had to do with what the question wanted.

On the question best understood, 76% explained the text well, and 57% managed to connect it to what was asked [@alencar2009, p. 79, 81]. That is a gap of 19 points between understanding the text and knowing what it wants from you. On another question the opposite happened: 41% showed they had understood the text, and 54% found the connection. The author concludes that understanding one does not guarantee the other.

It is a single school, with four questions about Portuguese language. For us it works as a warning: repeating the brief in other words proves you have read it. You still have to prove that you know **what it wants from you**. Those are two sentences, and both are worth saying: "I understand the booking system goes down on Mondays; and I understand you want from me a way for that to stop by March. Is that it?".

## What comes first shuts the door on the rest
In an experiment published in 2026, 58 medical students read twelve cases. Some of these carried a striking and misleading detail, at the start or at the end. Without the detail, mean accuracy was 0.27, on a scale from 0 to 1. With the detail at the end, 0.17. With the detail at the start, 0.11 [@alessa2026, table 3].

The most interesting part is the time. With the detail at the start, people read the rest of the case **faster**: 0.44 seconds a word, against 0.49 [@alessa2026, table 5]. The group's hypothesis is that they had already decided, and the rest became a formality. The paper itself admits that another explanation, of someone reading on only to confirm, also fits. The instructions asked for speed, which may have increased the effect.

In the Ipê brief the ready-made solution comes at the end, which is lucky. Many begin with it: "Design an app to...". Our suggestion is to read the sentence, write "ready-made solution" beside it and **carry on at the same pace**. That is what the label is for. It lets you store the idea without debating it now.

## "I have seen this case": subject and structure
Faced with a new brief, memory looks for a similar one. What it uses to compare makes a difference. In 1981 Michelene Chi, Paul Feltovich and Robert Glaser asked people to sort physics problems into groups. Those with more training sorted by the principle that solved the problem; those with less, by what appeared in the text [@chi1981]. It became the classic example of what separates an expert from a beginner.

Thirty years later Andrew Mason and Chandralekha Singh repeated the task in large classes, of more than a hundred students each, with some of the original problems. The order held: lecturers first, then graduate students, then beginners. But the overlap between beginners and graduate students was wide, and grouping by appearance was far less common than in the older study. For the pair, calling one whole group novices and the other experts is not justified [@mason2011, p. 12, 19 of the manuscript].

Bring this to the interview. The Ipê brief speaks of clinics, bookings and an app. Someone guided by the subject recalls the last health app they saw. Someone guided by the structure sees another family: **arrivals concentrated on a place with a fixed limit**. Ticket sales, school enrolment and tax returns on the last day are closer relatives of Ipê than a patient-record app is.

You do not need twenty years of career to make that switch. Write the case in one line without using any word from the trade. "Many people arrive on the same day, and there is room for two thirds." The resulting sentence searches memory for the cases that help. The suggestion is the lesson's; the research is about physics, not architecture.

# rodar
## A brief whose ready-made solution touches people's faces
The Ipê case has a harmless ready-made solution: at worst, money is wasted. Here is one where building what was asked for would hurt someone. Everything is invented: the network, the people and the numbers. Iara is the candidate. Caio leads.

**Brief:** "Casa Aberta has 26 neighbourhood libraries. More and more books go missing. We need facial recognition at the entrance to put an end to the losses. The solution must run on the cloud the council has already contracted. We have £300,000, which expires in December."

### First minute: the sentences, one by one
**Iara:** "I will read aloud and say what each sentence is to me. *26 libraries*: a fact. *More and more go missing*: a symptom, with a hidden comparison, more than when? *Facial recognition*: a ready-made solution. *Put an end to the losses*: a goal, only it says zero, and zero tends to be a figure of speech. *The council's cloud*: it looks like a solution, and I suspect it is a constraint. *£300,000 by December*: a constraint, with an amount and a date."

**Caio:** "Why is the cloud not a ready-made solution?"

**Iara:** "Because if I disagree with it, nothing changes. There is a contract. Facial recognition, though, was chosen by someone, and someone can unchoose it. Am I right about the contract?"

**Caio:** "You are. It runs until 2029."

*What she did:* she separated two sentences that look the same by asking **who can change this**. "Must run on the cloud" and "we need facial recognition" are phrased alike.

### Second minute: completing the argument
**Iara:** "Let me try to finish the sentence for you. *If there is facial recognition at the entrance, books stop going missing, because...* Because anyone taking a book without checking it out would be identified. Is that the reason?"

**Caio:** "That is what the board imagines."

**Iara:** "So the request assumes that books leave through the door, in the hands of someone who did not check them out. Has that been verified?"

**Caio:** "They took a sample. Of 200 books recorded as lost, 124 were in another library of the network, on the wrong shelf. Another 46 were borrowed properly and never came back. For 30, nobody knows."

### Third minute: the sum
**Iara:** "So 62% did not go missing, they moved house. 23% have a name and a phone number on file. The camera could only act on the 30, which are 15%. With a sample that size, somewhere between 11% and 21%. On its best day, four out of five books keep going missing."

**Caio:** "But the board has already announced it."

**Iara:** "I understand. I can keep that as a communication constraint: someone will need to explain the change. And there is a stronger reason than the sum. Neighbourhood libraries are used by children. A face is biometric data, and the law treats it as sensitive. I would call whoever looks after data protection before any design with a camera."

The classification of biometric data as sensitive is in the Brazilian law [@lgpd, art. 5, II]; the details are in [aula:lgpd].

### Fourth minute: the question that goes up on the board
**Iara:** "I would change the target. From *put an end to the losses* to: **how do we know, within a day, which shelf of which library each returned book is on?** The book returned to the wrong branch enters the system as *it is here* instead of *it has gone*. With that, I tackle the 62%. The 23% call for a reminder message, which is cheap. The 15% I would leave to measure again in six months."

**Caio:** "And what would change that answer?"

**Iara:** "The sample. If the 200 books came from a single library, my percentage belongs to it, and not to the network. Where did they come from?"

**Caio:** "Good question. I did not prepare that answer."

Notice three things. Iara did not say the board was wrong; she said what the board was assuming. The sentence with "because" did all the work. And her last question went back to the first kind in the table: even the fact that helped her needed an origin.

```svg alt="Bar divided into three parts: 124 books on the wrong shelf, 62 per cent; 46 borrowed and not returned, 23 per cent; 30 unexplained, 15 per cent. A bracket shows that the camera reaches only the last part." legenda="The requested solution reaches only the pink piece. The whole bar is 200 books, all recorded as lost."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="10" y="26" font-size="16" fill="#e6edf3" font-weight="700">200 "missing" books</text><rect x="10" y="40" width="235" height="56" fill="#6aaeff"/><rect x="245" y="40" width="88" height="56" fill="#facc15"/><rect x="333" y="40" width="57" height="56" fill="#f472b6"/><text x="127" y="75" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">124</text><text x="289" y="75" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">46</text><text x="361" y="75" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">30</text><path d="M333 104V112H390V104" fill="none" stroke="#f472b6" stroke-width="2.5"/><text x="390" y="132" font-size="15" text-anchor="end" fill="#f472b6">the camera acts only here</text><rect x="10" y="150" width="14" height="14" rx="3" fill="#6aaeff"/><text x="32" y="162" font-size="15" fill="#e6edf3">on another branch's shelf: 62%</text><rect x="10" y="176" width="14" height="14" rx="3" fill="#facc15"/><text x="32" y="188" font-size="15" fill="#e6edf3">borrowed, never returned: 23%</text><rect x="10" y="202" width="14" height="14" rx="3" fill="#f472b6"/><text x="32" y="214" font-size="15" fill="#e6edf3">unexplained: 15%</text></svg>
```

## The same reading, when the post is principal
For a more senior post, you are expected to decode the organisation as well. The sentences are the same; the questions about them change. With two more minutes, Iara would go on like this.

**Iara:** "Who wrote this brief, and who will read my answer?"

**Caio:** "The board wrote it. The council of trustees decides, and it has representatives from the neighbourhoods."

**Iara:** "So there are two questions with the same text. The board wants to know *how to do the camera*. The trustees may want to know *whether it makes sense*. I would answer both, in order of importance: the second first."

**Caio:** "And if the trustees only want to approve?"

**Iara:** "Then my job is to leave in writing what is being assumed: that books leave through the door. If the losses continue a year from now, someone will be able to see which assumption failed. And what happens to the £300,000 if it is not spent?"

**Caio:** "It goes back to the council."

**Iara:** "That explains the hurry better than the books do. I will note it as a constraint, because it is real: *the solution needs something useful to buy by December*. Tag readers for the 26 branches might fit. I would check the price before promising."

The last exchange shows something no label captures. A budget deadline creates a second goal, that of spending well before the date, and it lives alongside the first. Pretending it does not exist produces correct proposals that nobody approves. Naming it without judgement lets you look for a way out that serves both.

## The Monday that carries on into Wednesday
Davi treated Monday's 3000 requests with no room as a number that ends there. There is a question the sheet does not answer: **what does someone who failed to book do next?** If they call again on Tuesday, the symptom has another shape.

The program replays the week in two ways: with everyone who was left out coming back, and with half of them coming back. The numbers are those of the first pass.

```python rodar
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
requests = [9000, 4000, 3800, 3900, 3300]
LIMIT = 6000


def week(factor, returning):
    queue = 0
    parts = []
    for day, new in zip(days, requests):
        total = round(new * factor) + queue
        no_room = max(0, total - LIMIT)
        parts.append(f"{day} {no_room}")
        queue = round(no_room * returning)
    return ", ".join(parts)


for name, factor in (("today", 1.0), ("with the app", 1.2)):
    for who, back in (("all return", 1.0), ("half return", 0.5)):
        print(f"{name}, {who}:")
        print("  no room:", week(factor, back))
```

If everyone comes back, today the overflow reaches Tuesday and ends. With the app people like, **the whole week overflows until Thursday**: 4800, 3600, 2160, 840. The brief would have to be rewritten, from "goes down every Monday" to "only works on Friday".

If half give up, the booking system looks better. It is a false improvement: 1500 people a week went away today, and 3000 would go with the app, 2400 on Monday and 600 on Tuesday. A dashboard that shows only the requests with no room would call that progress.

The model has a hole worth seeing. Tuesday's 4000 requests may **already include** people who failed on Monday. In that case I have counted those people twice. It is the question the sum brought: "are those 4000 requests or people?". A single word in the report changes the size of the problem.

# linhas
## The sentence with "because" finds the hidden question
The first pass said that the hidden question links the symptom to the number. There is a way of finding it that does not depend on inspiration. Write the requested solution and the goal in a single sentence, and leave a gap:

**If we do** (solution), **then** (the symptom ends), **because** ( ? ).

What goes in the gap is the knowledge $K$ of Zave and Jackson's formula. If it is true, the requested solution works, and your analysis was quick and cheap. If it is false, you have shown the reason without contradicting anyone. If nobody knows, it is the question.

| Requested solution | Symptom that should end | The missing "because" |
|---|---|---|
| new app | bookings go down on Monday | the server would hold more, or requests would spread out |
| facial recognition | books go missing | books leave through the door unchecked |
| one more dashboard | meetings decide nothing | data is missing, not someone to decide |
| change supplier | support is slow | the delay is at the supplier |
| hire three people | the project is late | the delay comes from too few people |

::: teorema The weakest premise
Let $S$ and $R$ be sentences that may be true or false. The sentence "if $S$, then $R$" completes the argument, that is, $S$ and it guarantee $R$. And it is the weakest that does so: any $K$ that completes the argument implies it.
:::
::: demonstracao
From $S$ and "if $S$, then $R$" follows $R$, which proves the first part. For the second, suppose that $S$ and $K$ together guarantee $R$. Take a situation where $K$ holds. If $S$ holds there too, then $R$ holds; if $S$ does not hold, the conditional is true for want of a case. In both, "if $S$, then $R$" is true. So $K$ implies it. $\blacksquare$
:::

The result is well known in logic, and it serves here in two ways. It guarantees that the gap can **always** be filled, if only with the empty sentence "because, well, an app fixes it". And it warns that this empty sentence is the minimum answer, with no explanation at all. When someone replies "because it fixes it", they have not given a reason. Ask for a stronger $K$, one that speaks about the world: how many, when, who.

## Why you cannot deduce the problem from the solution
You may think: if they asked me for an app, I can reason backwards and work out what for. You can get a guess. Logic takes you no further, and you can measure how far.

::: teorema A solution says less than one bit about the goal
Let $D$ be a set of $n \ge 1$ designs. Call a goal any non-empty set $G \subseteq D$, that of the designs that would serve. If all you know is that design $d$ serves, there remain $2^{n-1}$ possible goals out of the initial $2^n - 1$. The information obtained, assuming goals equally likely, is less than 1 bit.
:::
::: demonstracao
The goals that contain $d$ correspond to a free choice of which of the other $n-1$ designs also serve, so there are $2^{n-1}$. The information is $\log_2 \frac{2^n-1}{2^{n-1}} = \log_2\left(2 - 2^{1-n}\right) < \log_2 2 = 1$. $\blacksquare$
:::

With ten possible designs there are 1023 goals, and knowing that the app serves still leaves 512. You have eliminated half, the same as a yes-or-no question. **Marta spoke a whole sentence, with conviction, and your knowledge of her goal grew by less than a coin toss.**

The model exaggerates on one point: in life, goals are not equally likely. Someone who asks for an app for a clinic probably does not want to sell the building. Your experience rules out many of the 512, and that is useful and dangerous. Useful, because it gives the first guess. Dangerous, because the guess is yours, and you hear it in her voice.

## The verb does not tell you the kind of sentence
Zave and Jackson use the indicative and optative of grammar as an image. In everyday English, verbs blur the two. "Should" does three jobs:

- "The system **should** keep the data for five years." An obligation. Ask: whose?
- "On Monday there **should** be about nine thousand requests." An assumption. Ask: measured?
- "The app **should** be ready in March." It could be either. Ask: is that a promise or a forecast?

"Need" looks like necessity and is often preference. "We want" looks like a wish and is sometimes an order. "Will" looks like a certain future and is nearly always a hypothesis. The test that decides does not look at the verb; it comes from the market list. **Imagine the sentence is false in June. Does someone correct the sentence, or does someone run to fix the world?**

| Sentence | If it is false | Kind |
|---|---|---|
| "Reception opens at 7" | the sheet is corrected | fact |
| "Reception needs to open at 7" | someone changes the hours | goal or constraint |
| "Reception will open at 7 after the works" | depends on who promised | assumption or promise |

Between goal and constraint, the difference is one of role. The goal is what makes the work worth doing; the constraint is what must not be broken on the way. "Serve everyone on Monday" is Ipê's goal. "By March" is a constraint. If the deadline falls away, the work still makes sense. If the goal does, it does not.

## The presupposition hides in the small words
Compare "we want an app" with "we want a **new** app". The second sentence tells you that there is an old one, and tells you without notice. Linguistics calls this presupposition: the information a sentence treats as already accepted [@beaver2021].

The classic way to recognise it is to negate the sentence and see what is left. "We do not want a new app" still suggests that an app exists. What survives negation is presupposed. What dies with it is what the sentence asserts.

Some words nearly always carry one:

| Word | Sentence | What it takes as given | Question |
|---|---|---|---|
| new, another | "a new app" | there is one, and it will not do | "what does the current one do well?" |
| back, again | "get back to growth" | it once grew, and stopped | "when did it stop, and what changed then?" |
| remain | "remain the leader" | it leads today, by some measure | "by which measure?" |
| still, already | "we still use a spreadsheet" | we ought not to | "who likes the spreadsheet, and why?" |
| the | "**the** problem with bookings" | there is only one, and everyone knows which | "if I ask three people, do I hear the same?" |
| every, always | "goes down every Monday" | someone counted | "in the last ten Mondays, how many?" |

Listeners tend to accept the presupposition without noticing. Scholars call this accommodation: the conversation goes on as if the information had always been there [@beaver2021]. Among friends, it saves effort. In front of a brief, it is how an assumption gets into your design without passing through you.

## Climb to the reason, and know where to stop
Asking "why?" climbs from the solution to the need. The trouble is that this ladder has no top. Zave and Jackson play with the case of a turnstile for the entrance to a zoo. The goal is to stop people who have not paid from getting in. Why? So that the zoo makes a profit. Then would it not be better to cut costs? Or sell the land? And what is the profit for? For the owner's happiness, and by then you are talking about religion or family [@zave1997, p. 4 of the manuscript].

Their way out is to state, along with the goal, **what the subject is**: the zoo entrance. It is the subject that limits how far you climb. In practice, stop climbing when the answer goes beyond the reach of the people in the room. "To serve everyone on Monday" is within Marta's reach. "For the network to make a profit" is too, but designing a booking system is no longer the best way there. Come back down one step.

The thesis of Antonio de Padua Oliveira, at PUC-Rio in Brazil, gives a tip for making the question pay: he reports that whys were answered more readily when tied to a well-defined business situation [@oliveira2008, p. 39]. "Why do you want an app?" asks for a thesis. "Last Monday, when bookings went down, why did Joel write on paper instead of asking people to call later?" asks for a memory.

Going down is the opposite movement, with "how?". "Serve everyone on Monday. How?" More capacity, requests spread out, fewer requests needed. Now there are three families of solution, and the app is one item inside one of them.

```svg alt="Ladder with three steps. At the top: the network makes a profit, outside the subject. In the middle, highlighted: nobody turned away on Monday. Below, three boxes: more capacity, spread out requests, avoid requests. The app appears attached to the box for spreading out." legenda="Climb with why, go down with how. The middle step is the highest that still belongs to the conversation, and from it come paths the original request was hiding."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="90" y="12" width="220" height="42" rx="8" fill="#17202c" stroke="#64748b" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="38" font-size="15" text-anchor="middle" fill="#a9b7c6">the network profits</text><text x="390" y="38" font-size="15" text-anchor="end" fill="#a9b7c6">too far</text><rect x="60" y="92" width="280" height="48" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="3"/><text x="200" y="122" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">nobody turned away on Monday</text><path d="M200 92V62" stroke="#64748b" stroke-width="2.5"/><path d="M200 54L194 64H206z" fill="#64748b"/><text x="212" y="78" font-size="15" fill="#a9b7c6">why?</text><rect x="8" y="188" width="120" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="68" y="215" font-size="15" text-anchor="middle" fill="#e6edf3">capacity</text><rect x="140" y="188" width="120" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="215" font-size="15" text-anchor="middle" fill="#e6edf3">spread out</text><rect x="272" y="188" width="120" height="44" rx="8" fill="#241a33" stroke="#c084fc" stroke-width="2"/><text x="332" y="215" font-size="15" text-anchor="middle" fill="#e6edf3">avoid</text><path d="M200 140V160H68V186M200 160V186M200 160H332V186" fill="none" stroke="#a9bdd3" stroke-width="2.5"/><text x="212" y="156" font-size="15" fill="#a9b7c6">how?</text><path d="M200 232V252" stroke="#a9bdd3" stroke-width="2.5"/><rect x="110" y="252" width="180" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">app: the request</text></svg>
```

## The number in the brief is nearly always an average
When a brief brings a number, it tends to come summarised: per day, per month, per branch. The hurried reading in the first pass used the average and concluded that it fitted. How much an average can hide has an exact limit.

::: teorema What an average allows
Let $x_1, \dots, x_k \ge 0$ have mean $m$. Then $m \le \max x_i \le k\,m$, and both extremes can occur.
:::
::: demonstracao
The maximum cannot be below the mean, because then every value would be below it, and so would the sum. And the maximum does not exceed the sum, which is $k\,m$, since the others are not negative. The first extreme occurs when all are equal; the second, when one holds everything and the others are zero. $\blacksquare$
:::

At Ipê the mean is 4800 over five days. The worst day can be any value between 4800 and 24,000, and the limit of 6000 lies inside that range. **The number given does not decide**, and you know that before seeing the table by day. The mean would only guarantee slack if $k\,m$ fitted the limit, that is, with a mean of up to 1200 requests a day.

When the mean does not decide, the sentence in the brief that speaks of time, place or group tells you what detail to ask for. "Every Monday" asks for days. "At the town centre branch" asks for branches. "Older people complain" asks for age.

## Concrete first, abstract later
There is an order for going through the sheet, and it goes against a common piece of advice, to "think big from the start". A 2025 paper, with two experiments and one correlational study on working people, managers and executives, argues that it is better to begin **concrete**, to gather all the symptoms, and only then climb to the abstract, where they combine into a theory about causes. Those who begin at the top tend to leave out the symptoms that do not fit what they already know [@park2025]. We read the abstract, which does not give the size of the effect.

The consequence for the room is small and useful. Before saying "it is a peak problem", list: bookings go down, patients give up calling, Joel writes on paper. Joel's paper does not fit "peak problem". It points to something else: on Monday, **there are appointments the system does not know about**. If nobody types them in later, Tuesday begins with a wrong diary. Whoever climbed too fast lost that symptom.

## Sentences can fight in threes without fighting in pairs
Sorting sentence by sentence lets one defect through: each is right, and together they do not fit. The most visible case is the pair. "New app" and "20% more requests" clash with "goes down every Monday" as soon as you put them side by side.

The treacherous case is the trio. Go back to Casa Aberta and suppose that equipping one entrance costs £20,000, a number invented for this example.

- "26 libraries" and "£300,000": it fits, if the equipment is cheap or if not all of them get it.
- "26 libraries" and "a camera at every entrance": it fits, if there is money.
- "£300,000" and "a camera at every entrance": it fits, for up to 15 entrances.
- All three together: 26 times £20,000 is £520,000. **It does not fit.**

No pair reveals the problem. A brief with seven sentences has 21 pairs and 120 groups of two or more, and nobody tests 120 groups out loud. Nor is there any need. Only the sentences that limit or demand something can fight, and nearly always over a resource: money, time, people, space. So the check fits in one question per resource: **adding up everything the brief asks of this resource, does it fit what the brief gives?**

When it does not, resist sorting it out alone. Saying "I will consider only 15 libraries" is a decision about which neighbourhoods are left out. Show the sum and ask which of the three sentences gives way. The answer tells you more about the priorities of whoever is asking than any direct question about priorities.

## The Ipê sheet, filled in
Here is what fits on half a page, and what Davi would have in hand when he started to draw.

| Sentence | Kind | Still to find out | If nobody knows |
|---|---|---|---|
| 40 branches | fact | how old it is | I use 40 |
| goes down every Monday | symptom | what "goes down" means, and what would be acceptable | nobody waits more than a day |
| new app | ready-made solution | what "because" supports it | I treat it as one option |
| by March | constraint | who set it | I treat it as firm |
| "new" | presupposition | what the current one does | I do not switch it off |
| 20% more requests | assumption | where it came from | I test with 0% and with 20% |

**Hidden question:** what has to cope with Monday?

**The "because" of the request:** an app would reduce Monday's requests. The network itself assumes the opposite: 20% more.

The last line is the strongest on the sheet. Two sentences from the same brief, placed side by side, contradict each other, and nobody had to bring in outside information.

## Thirty seconds to give back what you read
The sheet is for you. For the room, the format that fits into speech has four parts:

"I understand that **what hurts** is bookings going down on Monday. **What does not move** is March. **What has already been suggested** is an app, and I am keeping the idea. **What I do not yet know** is what a good Monday would be for you. May I start there?"

The third part is the one most often forgotten. Whoever asked for the app needs to hear that the idea has not been thrown out. If you skip it, they will spend the rest of the conversation trying to bring it back.

## When the brief is two pages long
Not every brief fits in three sentences. Requests for proposals and cases handed out in advance come in pages, and then reading in order and labelling everything uses up time you do not have. A sequence that works for long texts, proposed by this lesson:

1. **Look for the end.** The request tends to be in the last paragraph or in the title. Mark the sentence that says what they expect from you: a design, a choice, a plan, an opinion.
2. **Look for the verb of the world.** A sentence that says what will be different for somebody. If there is none, write at the top: "goal: not stated".
3. **Circle the numbers and dates.** For each, note the unit and whether it is measured, contracted or wished for.
4. **Only then read from the beginning**, looking for sentences that go against what you marked.
5. **Set aside what changes nothing.** Company history, praise, project names. Do not delete it: sometimes there is a presupposition in there.

The order seems to contradict the advice to read without jumping to the solution. The difference lies in what you look for first. Here you go after the **request** and the **goal**, which guide the reading, and not after the solution, which ends it.

For a two-page case, allow fifteen minutes for this. If you have ten in all, do steps 1 to 3 and say out loud that you did not read the rest with care. Pretending you did is the only mistake with no repair.

# quebre
## The system that met everything that was written
In 2011 the British government announced a single service for proving who a person is, to be used by every department. It was called Verify. In 2017 an official assessment described it as an innovative technical success, which performed to specification and did not produce the promised benefits [@nao2019, p. 6].

Read that sentence with the formula from the first section. $S$ was ready. $R$ did not come. What failed was $K$, what was assumed about the world.

In 2019 the national auditor listed the numbers. 25 million people were expected to be signed up by 2020; there were 3.6 million. 46 services were expected to be connected by March 2018; there were 19. Of every hundred people who tried to prove their identity, 48 succeeded at the first attempt, against 90 forecast [@nao2019, p. 6-7].

And there was a sentence the brief had not brought. The service did not handle businesses, nor people acting on behalf of someone else, such as an agent who deals with a client's taxes. The tax office, which meets that public every day, kept its own system, the one Verify was meant to replace [@nao2021, p. 20].

The hidden question would have fitted on one line: **"who enters a government service on behalf of somebody else?"**. We do not know whether someone asked it and was not heard. The report concludes that the needs of all the intended users were not fully understood, and also cites repeated optimism, high prices and adoption that was not compulsory. A case with so many causes does not prove the value of one question. It shows the size of what a question can carry.

The same auditor, gathering lessons from several programmes, heard from digital leaders that teams rush to a solution under pressure of time and spend too little on understanding the need [@nao2021, p. 18].

## Ten thousand specifications also hide the problem
The natural reaction to a vague brief is to ask for detail. You can go wrong that way too. In the British army's recruitment contract, signed in 2012, there were **ten thousand specifications** for the supplier. The auditor records that the army did not take the chance to simplify its own recruiting process before putting a new system on top of it. The programme was tied to a made-to-measure solution, and it ran late [@nao2021, p. 24].

Each of those specifications was, to some degree, a ready-made solution: it described how things were already done. A brief of ten thousand sentences has the same defect as one of three. **The goal may not be in any of them.** When you receive a large document, look first for the sentence that says what will be different in the world. If you do not find it, you already have your first question.

## Decoding too much is also a mistake
So far the ready-made solution has been a suspect. Some defend the opposite, with good arguments. Eric von Hippel and Georg von Krogh hold that, in informal problem solving, need and solution are often discovered **together**. Someone sees a tool, notices that it would solve something they had not even thought about, and formulates the problem only afterwards, if at all. Demanding the formulation first costs time and narrows what can be seen [@vonhippel2016].

People who use a service every day are in that position. If Joel, at reception, says "I want a button that books the same appointment for next month", he may be bringing ten years of observation in one sentence. Putting him through five whys would be a waste and a little insulting.

Three signs, proposed by this lesson, that a ready-made solution deserves to be treated as information:

- the person asking is the one who will use it, and has already done by hand what they are asking for;
- the solution is small and can be undone;
- the person can describe a concrete situation in which it would have helped.

And three signs that it is worth going back a step: the person asking will not use it; the solution is expensive or cannot be reversed; it affects people who are not in the room.

## The same analysis, told in a way that closes doors
Bruna decoded Ipê as well as Davi did. Look at how she told it.

**Bruna:** "You asked for the wrong thing. Your problem is not an app, it is capacity."

All correct and of no use. Marta now has to defend the app, because defending it has become defending herself. And Bruna stated a cause, capacity, that nobody measured. The mean, the server and Monday all point that way; even so, there are clinics where the Monday queue disappears once every follow-up no longer has to be booked on that day.

Allen Solem studied how the way a problem is stated changes what a group finds. Groups of three discussed an assembly line limited by the pace of one slower person, who had to stay. When the statement, read aloud, pointed to the **situation**, groups reached the more ingenious solution, rotating the posts, more often than when it pointed to people's behaviour [@solem1976]. It is an experiment from 1976, which we read in the abstract. The lesson suits the case: talk about the day, the queue and the limit, and not about whoever asked.

"On Monday 9000 requests arrive and 6000 fit. The app may help or make it worse, depending on what it does with those 3000" says the same as Bruna said, and keeps Marta on your side.

## Sometimes the person speaking is a messenger
Taylor recorded a situation anyone in technology will recognise. A competent person comes to the desk with a request that belongs to someone else, of higher rank. They do not know the reason, and may not say that they do not. Whoever is at the desk needs to bring the true owner of the question into the conversation **without diminishing the messenger** [@taylor1968, p. 186].

In an interview, whoever leads is always something of a messenger: they read out a brief that another person may have written. At work, it is the rule. The signs are answers such as "that is what I was told" and "I think it is for the board". Pressing on with "why?" at that point embarrasses, and does not inform.

Three sentences that help, suggested by the lesson:

- "What do you think the board will look at first when this is ready?" The messenger usually knows that.
- "May I write what I understood in five lines, for you to take back?" The document travels to the owner without exposing anyone.
- "Who would be most frustrated if we did exactly what is written?" The answer is sometimes the name of the person you need to hear.

## Who is not in the brief
The first pass showed four people talking about Ipê: the director, the receptionist, the patient and Davi. The official brief has three sentences, and only one of them came from someone with a name and the power to sign. "Patients give up calling" appeared later, when someone asked.

That is no accident. The brief is written by those who have access to the people who design. A symptom from those without that access tends to arrive as a statistic, or not to arrive. So the sheet gains a line that no logic asks for: **who feels this and has not been heard?** At Casa Aberta, it was the children who would walk past the camera. In Verify, those who act for someone else.

There is an honest limit. In an interview you are not going to hear Dona Cida. What you can do is say that she exists and what you would check with her. Speaking **for** her, as if you knew, swaps one silence for another.

## The border between kinds is soft
Separating sentence by sentence looks mechanical, and people have tried to do it by machine. Jonas Winkler and Andreas Vogelsang built a tool that warns when a sentence in a specification does not look like a requirement, and tested it with students. The abstract reports that it may help, **provided it is accurate enough** [@winkler2018]. If the warning itself is often wrong, whoever trusts it goes wrong with it.

The reason for the difficulty is in the brief, and not in the tool. "By March" was a constraint in the first pass because the contract ended there. If it were the date of the network's anniversary, it would be a wish. **The same sentence changes kind when you find out where it came from.** The label is a dated guess. Write it in pencil.

Language models have their own version of the problem. One group added an irrelevant sentence, looking like data, to school maths problems. Of the problems the models of the day could solve, no more than 18% went on being solved consistently with every type of distraction. Telling the model it could ignore what did not matter helped, without solving it [@shi2023, p. 2]. Those are models from 2022, and the numbers have changed since. The use we recommend stands: before asking an assistant for a design, ask it to sort the sentences by kind and point to the missing "because". Then compare it with your sheet. It will find what you forgot, and it will invent at least one fact.

## If you are the one writing the brief
Anyone who leads interviews or opens projects produces briefs. What this lesson has shown becomes four rules for the other side of the table.

1. **Write the symptom with a number and a place.** "On Monday, 3000 people cannot book" yields more than "the booking system has problems".
2. **If someone already has a solution in mind, say so, and say it is an idea.** Hiding it makes people guess. Presenting it as an order makes people obey.
3. **Say where each limit comes from.** "By March, because the contract ends" saves a question and gains an alternative: renewing for three months.
4. **In an assessment, say that the brief is incomplete.** The rules of the school game are strong, and those who follow them are no less able. Someone who has never seen an interview like this needs to hear that asking counts in their favour.

## When not to decode
- **It is an emergency.** If bookings are down now, they come back first. The sheet comes later.
- **The request is small and can be undone.** Doing it and showing it costs less than analysing.
- **The brief is already the decision of someone who could decide.** A law, a court order or a signed contract calls for compliance. Your analysis goes to the implementation, and your disagreement to the right channel.
- **You are using the analysis to delay.** If the third round of questions changed no line on the sheet, draw.

# agora
::: exercicio Warm-up: six sentences
Classify each sentence and say who or what would change if it were false: (a) "The choir has 60 voices." (b) "Rehearsals need to fit in the church hall." (c) "Half stay away when it rains." (d) "We want a message group for notices only." (e) "The conductor is staying on until December." (f) "Nobody should miss a rehearsal for not knowing that its time had changed."
:::
::: solucao
(a) A fact; the sentence is corrected. (b) A constraint; the rehearsal plan changes. It is worth asking whether there is another hall. (c) It has the form of a fact and the use of a symptom; ask who counted, and how many absences would be acceptable. (d) A ready-made solution; someone can give it up. (e) Ambiguous: it may be a fact, with a signed contract, or a hope. "Staying on" presupposes that the conductor is already there and that remaining is in doubt. (f) A goal; it is the world that changes.

Sentence (f) is the most valuable, and it shows that (d) may be too much: a notice on the door and a call to those who do not use a mobile also satisfy (f).
:::

::: exercicio Negate to see what stays
Find the presupposition in each sentence with the negation test and write the question that confirms it: (a) "We need to go back to answering within 24 hours." (b) "The bottleneck is the purchasing department." (c) "The new process has not yet been adopted by everyone."
:::
::: solucao
(a) "We do not need to go back to answering within 24 hours" still says that answers once took that long. Question: "when that happened, how many requests were there a day?".

(b) "The bottleneck is not the purchasing department" still says that there is a bottleneck, and only one. Question: "if purchasing became instant, by how much would the total time fall?".

(c) "The new process has already been adopted by everyone" still says that there is a new process and that full adoption is expected. Question: "did those who have not adopted it lose anything with it?". That one tends to be the most revealing of the three.
:::

::: exercicio Three gaps
Complete "If we do..., then..., because..." and say what the cheapest measurement would be to test the reason: (a) "Let us give tablets to the field agents, because reports arrive late." (b) "We need a chatbot. The phone is always engaged." (c) "Change the database. The system is slow."
:::
::: solucao
(a) Because the delay lies in typing or carrying the report. Test: in ten late reports, how long passed between the visit and the writing, and between the writing and the arrival? If the wait is for a manager's signature, the tablet does not touch it.

(b) Because a large share of the calls ask things a prepared text can answer. Test: write down the reason for a hundred calls. If seventy are to cancel something the system does not let people cancel, the robot will repeat the frustration with better manners.

(c) Because the time is spent inside the database. Test: measure one slow operation and see how much of it is waiting for the database. If it is a tenth, an infinitely fast database improves things by 10%.
:::

::: exercicio An average with a floor
Twelve health centres see, on average, 70 people a day. Each can handle 100. (a) Between what values can the busiest centre be? (b) You find out that none sees fewer than 40. Redo it. (c) Which question decides?
:::
::: solucao
(a) By the theorem, between 70 and $12 \times 70 = 840$.

(b) The sum is 840. The other eleven add up to at least $11 \times 40 = 440$, so the busiest has at most 400. In general, with a floor $a$, we have $\max \le k\,m - (k-1)\,a$.

(c) The range from 70 to 400 still contains the limit of 100, and the average still does not decide. The question that decides has a place in it: "at any centre, does the queue reach the pavement, and at which?". Anyone who works in the network answers without opening a report.
:::

::: exercicio How much showing a second design teaches
Use the model from the theorem about the ready-made solution. You already know that design $d$ serves. Now you show a second one, $d'$, and ask: "would this one serve too?". (a) How many goals remain if the answer is yes? And if it is no? (b) How many bits does the answer bring? (c) What does that suggest for the interview?
:::
::: solucao
(a) Of the $2^{n-1}$ goals that contain $d$, half contain $d'$ and half do not: $2^{n-2}$ are left either way.

(b) Exactly 1 bit, with goals equally likely. Showing $k$ different designs brings $k$ bits, while the initial request brought less than one.

(c) That showing two or three rough alternatives and hearing "this one yes, that one no" can teach more about the goal than debating the original request. And the "no" teaches as much as the "yes". The model assumes that the person answers from their goal, and not out of politeness; so prefer alternatives that do not look like your favourite design.
:::

::: exercicio Take the person out of the dock
Rewrite to point to the situation, without losing any information: (a) "The sales staff do not fill in the record." (b) "The data team takes too long." (c) "Older people cannot use the app."
:::
::: solucao
(a) "Half the records arrive without a phone number. They are filled in standing up, during the sale." (b) "A report request takes twelve days, nine of them waiting its turn." (c) "The app asks people to read a small code, with a thirty-second limit, and many people over 70 do not finish."

In each case the new version demanded a fact the first did without. That is part of the gain: the sentence that accuses tends to hide that nobody went to look. The facts above are invented for the exercise.
:::

::: exercicio Qualifying level: the school that wanted to predict who would leave
The fictional network Passo Firme offers evening technical courses, in 14 branches, to 8000 students. The brief: "Drop-out has exploded. We want an artificial intelligence that predicts who is going to leave, integrated with the student system, by the start of term."

You ask and are told:

- drop-out went from 18% to 24% in a year, that is, from 1440 to 1920 people;
- 300 of those who left answered a questionnaire: 141 mentioned a change in working hours, 84 mentioned transport, 45 mentioned marks and 30, other reasons;
- the secretary says, in passing, that an evening bus route was cut in February, and it served five branches;
- in those five, with 2400 students, drop-out went from 17% to 35%. The total number of students per branch hardly changed.

On one page: (a) build the sheet of sentences; (b) write the "because" of the request and say whether it holds; (c) calculate how much of the increase comes from the five branches; (d) propose what to do, with what would change your mind.
:::
::: solucao
**One defensible solution, with the criteria at the end.**

*(a)* "Exploded" is a symptom, and the number corrects it: it rose by a third, from 18 to 24 in every hundred. "An artificial intelligence that predicts" is a ready-made solution. "Integrated with the student system" is a constraint, if the system is staying. "By the start of term" is a constraint, of unknown origin. The goal was not stated; I assume it is for more people to finish the course, and not to know in advance who will not.

*(b)* "If we predict who is going to leave, drop-out falls, **because** someone will do something in time for those people, and that something works." The gap has two parts, and neither appears in the brief. Who will do it, and what? For someone who has lost their bus, an encouraging call does not bring the bus back.

*(c)* In the five branches, departures went from 408 to 840, up 432. In the other nine, with 5600 students, from 1032 to 1080, up 48. **Of an increase of 480, 432 come from the five: 90%.** The rate in the nine went from 18.4% to 19.3%.

*(d)* I would begin with transport: talk to the council and the bus company, look into a minibus or finish classes earlier in those branches, and measure in two months. It is an answer that needs no prediction. A model trained on this data would probably learn to point at "studies in one of the five branches", which we already know.

What would change my mind: if the five branches were already getting worse before February, or if something else changed in them at the same time. I ask for drop-out month by month. The questionnaire also calls for care. 300 out of 1920 answered, fewer than one in six, and people who work late may answer less. It mentions work more than transport, and that does not contradict the sum: work may explain the usual drop-out, and the bus the **increase**.

Prediction does not die. For the nine branches, where causes are scattered, it may help to decide whom to call first, as long as there is something to offer on the call, and nobody loses a place or a grant for having been "predicted".

**Marking criteria.** More credit to those who (1) notice that the goal is missing; (2) find both parts of the "because"; (3) separate the level of drop-out from its increase; (4) calculate the 90% and say what threatens the interpretation; (5) treat the secretary's remark as a clue, and not as proof; (6) remember the possible harm to whoever is marked as a likely leaver. Proposing the model first is defensible if the answer says what action it triggers. Those who choose an algorithm lose marks.
:::

## A small piece of research that fits in a term
**Question.** Does completing the sentence "if..., then..., because..." before drawing help people find the missing premise?

**Basis.** Reminding people to think about reality had little or no effect on maths problems [@wisenocker2025; @verschaffel2002, p. 68], and changing the form of the task had some [@kirkland2021]. The incomplete sentence is a change of form. We looked for this test with architecture briefs and did not find it, which does not prove it does not exist.

**Method.** Forty people, four fictional briefs of three to five sentences, each with a ready-made solution whose "because" is false. Draw lots for half to receive the sentence with the gap; the other half gets the advice "read carefully and think about the context". Everyone has three minutes to write down what they would ask.

**Measure.** Two people who do not know who received what mark whether any of the questions, answered truthfully, would reveal the false premise. Report the agreement between the two.

**Analysis.** Compare the proportion of premises found per person in the two groups, with a confidence interval. With forty people, only large effects show; say so before looking at the data.

**Threats.** The advice may sound like a telling-off, and the sentence like help. The briefs were written by someone who knows the answer. And finding the premise in three minutes on paper is not finding it in a conversation, with someone watching.

# lembrar
## What is firm and what is practice
**Proven, with the hypotheses stated:** the conditional "if the solution, then the goal" is the weakest premise that completes the argument. Knowing one accepted solution eliminates at most half of the possible goals, when all are equally likely. The mean of $k$ non-negative values only guarantees that the largest lies between $m$ and $k\,m$.

**Measured, with limits:** most people who solve school problems answer the text and forget the world, and a warning hardly corrects it [@verschaffel2002, p. 67-68; @wisenocker2025]. A misleading detail at the start lowers accuracy and the time spent reading the rest, among medical students [@alessa2026]. In a group of German companies, separating requirements from known solutions is a frequent problem [@fernandez2015, p. 3].

**Teaching practice:** the seven kinds, the sentence with "because", giving it back in thirty seconds, the signs for trusting or doubting a ready-made solution.

::: debate Does the problem come before the solution?
**It does.** The British government's manual tells teams to rewrite the solution they receive as a problem before researching [@govuk2026], and the Brazilian procurement law asks for the problem before the solution [@lei14133, art. 18, § 1]. The audited cases show the price of haste [@nao2021, p. 18].

**They come together.** Von Hippel and von Krogh argue that formulating first is expensive and limits what is found, and that need and solution often appear at the same instant [@vonhippel2016].

The disagreement shrinks when you ask **who pays if it goes wrong**. Someone trying out a tool at their own desk can discover the problem along the way. Someone about to spend public money, or to affect thousands of people who did not choose it, owes them the problem in writing. This reconciliation is the lesson's, and the second pair of authors might find it too cautious.
:::

::: debate A reading error or a rule of the game?
Is someone who answers "36" for the captain's age failing, or playing a bad game well? Verschaffel gathers arguments for the second reading, and cites Alan Schoenfeld, for whom that behaviour is a way of making sense of things, inside school [@verschaffel2002, p. 70].

For those who lead interviews the difference is serious. If it is a failure, the candidate's silence says something about them. If it is a rule, it says something about the exams they have sat, and a sentence of warning at the start ought to change the result. The tests with written warnings had little effect; those that changed the situation had more. A "do stop me and ask", said by someone who really does stop and answer, is closer to the second type.
:::

## Open problems
::: aberto What gets people out of exam mode
Changing the setting helps, warning hardly does, and the authors themselves differ on the mechanism. The 2025 study found worse results when people were led to think about operations [@wisenocker2025]. *How to investigate:* give the same architecture brief in three scenes, a written test, a conversation with the assessor and a phone call to whoever "ordered" the system, and count the questions about the world. *Threat to validity:* conversation and phone call also give more time and more answers. *What would change the conclusion:* if the written test with a right to ask yielded as much as the phone call, what matters would be the permission, and not the scene.
:::

::: aberto Closing early or confirming all along
The experiment with medical students measured less reading time after a misleading clue at the start, and the authors recognise that this may be early decision or a search for confirmation [@alessa2026]. The two call for different repairs: in the first, slowing down; in the second, looking for what contradicts. *How to investigate:* follow where the eyes go in the rest of the brief, with the ready-made solution at the start or at the end. *Threat:* reading a clinical case on a screen, in a hurry, is different from listening to someone. *What would change the conclusion:* if those who close early also reread the sentence that contradicts them, "slow down" would be poor advice.
:::

## For Monday morning
1. Take the last request you received and complete: "if we do this, then..., because...". Send the sentence to whoever asked and check whether that is it.
2. In a meeting, note every "new", "back to", "still" and "the problem". Choose one and ask about what it takes as given.
3. When you hear a solution, say out loud "I am keeping that idea" and write it down. See how the conversation changes.
4. When you are given an average, ask for the worst day, the worst branch or the group that complains most.
5. Read a request that **you** wrote and look for the goal. If it is not there, rewrite it.

## What to take to a panel
Read the brief slowly and in order, even if the solution comes in the first line. Say the kind of each sentence and who could change it. Complete the "because" and ask whether it is true. Treat the ready-made solution with respect: it is the way someone found of asking for help. Distrust averages and small words. And give back four things in thirty seconds: what hurts, what does not move, what has already been suggested and what you do not yet know.
