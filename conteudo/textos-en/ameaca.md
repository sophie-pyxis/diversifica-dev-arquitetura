# ideia
## A threat is a sentence about what may happen, not a fault someone found
On the Boa Vista sheet, "altered request" accuses nobody and points at no line of code. It describes something that **may** happen with that design. The fault, if there is one, comes later, and it can be repaired without the threat going away.

The text that introduced STRIDE, in April 1999, already drew the line. Loren Kohnfelder and Praerit Garg define three words. A **threat** is a possible occurrence, malicious or not, that harms something in the system. A **vulnerability** is the unfortunate feature that lets it happen. An **attack** is the action of someone who takes advantage of the vulnerability [@kohnfelder1999]. A team that mixes up the three argues about passwords when it should be arguing about the design.

Notice "malicious or not". Later authors narrowed the word. In the study that measured the method, Riccardo Scandariato, Kim Wuyts and Wouter Joosen describe threats as actions that a **malicious agent** might perform [@scandariato2013, p. 2 of the manuscript]. The choice changes the sheet. Under the 1999 definition, the pharmacist who swaps two prescriptions by mistake goes on the list. Under the other one, she stays off it and needs a separate meeting. The Brazilian data protection law is closer to the first: it speaks of "accidental or unlawful" situations [@lgpd2018, art. 46]. This lesson uses the broad definition.

::: definicao Threat model
A threat model brings together four things, for a dated version of a design: the **drawing**, with its zones and arrows; the list of **threats**, each tied to a part of the drawing; the **assumptions** that made the team include or discard each threat; and the **response** given to each one, with a person responsible and a way to check.
:::

The definition is ours. It follows the four questions of the manifesto on threat modelling written by a group of practitioners: what are we working on, what can go wrong, what are we going to do about it, and did we do a good enough job [@manifesto2020]. The third part, the assumptions, hardly ever appears on the sheet. You will see below why it decides whether the rest is valid.

## The same expression is used for different things
Adam Shostack, who looked after the method at Microsoft, opens his account of a decade of use with a warning that the expression has many meanings. "Threat" sometimes means the attacker and sometimes what may go wrong. "Threat model" is sometimes the list of demands ("what are we protecting against?") and sometimes the analysis of a design. And the starting point may be the thing you want to protect, the people who might attack or the software itself [@shostack2008, p. 1-2].

| Starts from | Opening question | Where it helps | What it tends to forget |
|---|---|---|---|
| Software | What arrows and pieces are there? | teams that build | why anyone would care |
| Asset | What would be serious to lose? | little time, sensitive data | indirect routes to the asset |
| Attacker | Who would gain from this? | fraud, organised crime | accidents, and people not on the list |
| Data | Where does this data go? | personal data, exports | stopping the service without touching data |

The last row is the proposal of a 2016 NIST draft, which centres the model on one type of data and recalls the underlying reason: money and time for security are always limited, and you have to decide where they do most good [@nist800154, p. 1]. The two right-hand columns are our own reading.

STRIDE belongs to the first row. It walks through the software. That explains both its strength and its blind spot: it leaves no arrow without a question, and it does not ask who gets hurt.

## Where the six letters came from
The story is told in two ways, and both are worth recording. In 2008 Shostack writes that the method was documented in 1999 in an internal text called "Threats to our software", and he gives three authors' names [@shostack2008, p. 3]. The document in circulation today, kept on Shostack's own site, is called "The threats to our products", is dated 1 April 1999 and carries two names, one of them shared with the first list [@kohnfelder1999]. They may be two texts, or one of the memories may be off. We found no way to decide.

What changed afterwards matters more. The six letters were born as **categories to jog the memory**. The table that says which letters to ask of each kind of piece came later, from an analysis of the company's known flaws that was never published. Shostack is explicit: he does not claim it holds for everyone, because it was tuned to the problems for which Microsoft issued updates [@shostack2008, p. 4-5]. Anyone who applies the table to a health centre is using a filter calibrated for operating systems and office software of the 2000s.

That does not make it useless. It makes the question "what is missing from this list for us?" part of the method.

## Asking by deviation is an engineering idea
STRIDE has an older relative. In chemical plants, the hazard and operability study, known as HAZOP, walks through the installation asking about the effect of **any deviation** from design conditions. A 2010 review describes it as used worldwide, to find both hazards and operating problems [@dunjo2010].

The likeness is one of form, and the comparison is ours: a drawing, a fixed list of questions, a meeting with those who design and those who operate. The difference teaches something too. A chemical deviation has no intentions. A valve does not choose to fail on the worst day. The six letters serve both cases, and the arithmetic of probability only serves the first one well, as "Line by line" shows.

One habit from that world is worth borrowing: ask about operation, and not only about danger. "What happens at the desk once this control is switched on?" is an operability question.

## Each letter is a broken promise
The letters look like names of attacks. It is more useful to read them as the reverse of six promises the system makes.

| Letter | Promise that is lost | Family of controls |
|---|---|---|
| S, pretend | whoever speaks is who they say | authentication |
| T, alter | what arrived is what left | integrity checks |
| R, deny | you can show later who did it | protected log |
| I, expose | only the right people read | read permission, encryption, less data |
| D, stop | it works when people need it | limits, spare capacity, copies |
| E, gain power | each person does only their part | authorisation checked on every request |

T, I and D are the three classic security properties seen from behind, and they have their own lesson in [aula:cia]. S, R and E deal with something else: **who** acts and **what proof** is left. That is why the letter R looked dull to the technical staff and was the most concrete one for Dalva.

```svg alt="Six letters in two columns: S, R and E deal with who acts and with proof; T, I and D deal with data and service; an arrow goes from E to the right-hand column" legenda="On the left, promises about people and proof. On the right, promises about data and service. The dashed line is a reminder that gaining power is usually a means, not an end."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="105" y="26" font-size="15" text-anchor="middle" fill="#facc15">who acts, and what proof</text><text x="305" y="26" font-size="15" text-anchor="middle" fill="#6aaeff">data and service</text><rect x="14" y="44" width="182" height="46" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="75" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">S</text><text x="54" y="73" font-size="15" text-anchor="start" fill="#e6edf3">be who you say</text><rect x="14" y="102" width="182" height="46" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="133" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">R</text><text x="54" y="131" font-size="15" text-anchor="start" fill="#e6edf3">be able to show</text><rect x="14" y="160" width="182" height="46" rx="9" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="36" y="191" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">E</text><text x="54" y="189" font-size="15" text-anchor="start" fill="#e6edf3">only your part</text><rect x="214" y="44" width="172" height="46" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="236" y="75" font-size="22" text-anchor="middle" fill="#6aaeff" font-weight="700">T</text><text x="254" y="73" font-size="15" text-anchor="start" fill="#e6edf3">stay unchanged</text><rect x="214" y="102" width="172" height="46" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="236" y="133" font-size="22" text-anchor="middle" fill="#6aaeff" font-weight="700">I</text><text x="254" y="131" font-size="15" text-anchor="start" fill="#e6edf3">right readers</text><rect x="214" y="160" width="172" height="46" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="236" y="191" font-size="22" text-anchor="middle" fill="#6aaeff" font-weight="700">D</text><text x="254" y="189" font-size="15" text-anchor="start" fill="#e6edf3">keep working</text><path d="M105 214V228H300" stroke="#c084fc" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M300 216l-6 10h12z" fill="#c084fc"/><path d="M300 228V222" stroke="#c084fc" stroke-width="2.5"/><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" repeatCount="indefinite" path="M105 214V228H300V218"/></circle><text x="200" y="252" font-size="15" text-anchor="middle" fill="#c084fc">E is often the road to those on the right</text></svg>
```

The letters are not independent. The 1999 text already said that gaining power can allow tampering, and that pretending to be someone else can hide the author of an action [@kohnfelder1999]. Fabricio Braz's thesis, at the University of Brasília, draws a consequence. He adapted STRIDE to the requirements stage, when there is no design yet, and took E off the list for two reasons: the information it needs does not exist that early, and gaining power is a **means** of reaching other attacks, not a type of harm in itself [@braz2009, p. 71]. So anyone who counts threats by letter may be counting the same story twice.

## What STRIDE does not see, by construction
Three questions fall outside the six letters, and all three matter at the health centre.

**Fraud within the rules.** Someone with another person's card collects a medicine that is not theirs. Access was authorised. No technical promise was broken.

**Harm to privacy without a break-in.** The company that sends the messages learns who collects medicine every week. It is allowed to receive the data. The LINDDUN method was created for that kind of question. Its seven categories are linking, identifying, non-repudiation, detecting, data disclosure, leaving people unaware and unable to intervene, and non-compliance [@liao2026, p. 3]. Look at the third: for privacy, **not being able to deny** is the threat. For STRIDE, the threat is being able to deny. The log that protects Dalva is the same one that lets somebody reconstruct a life. The two lists contradict each other there on purpose, and the team has to choose how much to record.

**Danger to a known person.** The message on the screen can be read by whoever shares the home, or controls the phone, of the person who asked. The reader is not an intruder. It is someone who has the passcode.

None of these is a flaw in STRIDE. The flaw is to present the six-letter sheet as if it were the list of everything that can go wrong.

## A rival theory starts from the loss
STRIDE climbs from the pieces towards the harm. Others argue for the opposite route. The STPA-Sec method, which comes from systems theory, first asks which losses are unacceptable and then **which commands** could take the system there: a command given at the wrong time, one that was missing, one that lasted too long. The focus moves from the intruder to control.

Rishikesh Sahay and colleagues applied both, and a third one, to the same connected ship. STPA-Sec was good at finding hazards in the control structure. It left out, though, known threats inside each component, and its causal factors looked at integrity and availability, without confidentiality [@sahay2022, p. 21, 24]. STRIDE gave structure for listing threats, and would gain from the other method's map of commands. It is a single case, assessed by the people who applied it.

For the health centre, the rival question would be: "what wrong command leaves a person without medicine?". It finds the worker that reserves stock for the wrong person, with no intruder at all. A team with time does both. A team without time does step 2 of this lesson's script, which is the five-minute version of the idea.

## Neighbours it is confused with
- **Penetration testing.** It looks for faults in a system that already exists. Threat modelling works on the design. Dutch organisations use one to feed the other [@verreydt2024, p. 475-476].
- **Risk management.** It weighs the threat against the organisation's other worries. The list with an owner and a deadline is in [aula:registrorisco]; who may accept, in [aula:alcada].
- **Premortem.** It imagines that the project failed and asks why. It is more open and less systematic. See [aula:premortem].
- **Least privilege and layered defence.** They are answers, not questions. They are in [aula:menorpriv] and [aula:umpedido].

What stays here: **how to walk a flow with the six letters, how far the result can be trusted, and what to do with each line that comes out.**

# imagine
## The house is right about the round and wrong about the door
**Where it fits.** The round works because the list is the same at every door. It takes the decision away from the memory of someone in a hurry. And it reveals the window nobody mentioned, which is the method's real gain.

**Where it misleads.** A house has a small number of openings, and you know them all. A system has arrows nobody drew: the spreadsheet the supplier downloads on Fridays, the test account left switched on. The list only asks about what is in the drawing. So the first question of the meeting comes before the six letters: **does this drawing show what runs today?**

**What it hides.** At home, the person doing the round is the person who sleeps there. At the health centre, those who write the list are not those who suffer if it fails. The person collecting the medicine was not in the room. The analogy also suggests that locking everything is right. A house locked from outside keeps the street out and the residents in. Every control charges somebody something, and the second half of this lesson is about that bill.

# preveja
## "With the list in hand, we find almost everything"
You counted two empty letters on one arrow, and the sheet looked complete. Before you go on, make a guess: a trained team, with the method, the documentation and ten days, finds what share of the threats that exist?

Scandariato, Wuyts and Joosen measured it. In two successive years of a master's course in Belgium, 41 students in 10 teams applied STRIDE to a newspaper publishing system. Two experts had prepared the list of what applied and checked every answer [@scandariato2013, p. 9, 14 of the manuscript]. The result has two sides:

- Of the threats the teams wrote down, **81%** were correct [@scandariato2013, p. 20 of the manuscript].
- Of the threats that existed, they found **36%** [@scandariato2013, p. 21 of the manuscript].

Anyone reading the finished sheet sees the first number. The second is invisible, because a forgotten threat leaves no blank line. The authors note that participants found the method not very difficult and did not realise how much they were letting through. They ask that training stress this point, to avoid overconfidence [@scandariato2013, p. 20 of the manuscript].

::: limite What this study does not allow you to say
They were students, in teams, with one system. The system had no controls, by the rules of the exercise. The complete list was the method's catalogue, and not "everything that exists in the world". And the average hides a lot: redoing the sum with the published table, the team in the middle found about 26%, one found 13% and another, 96%. In this lesson, the number is there to knock down certainty, not to forecast your case.
:::

## "Then the second measurement must have confirmed it"
Partly. Katja Tuma and Riccardo Scandariato asked the question again with 110 students and a newer version of the method. The text is in Tuma's thesis, at the University of Gothenburg. Teams that went **element by element** found, on average, 62% of the threats. Teams that went **interaction by interaction** found 49%, and that difference is unlikely to be chance [@tuma2021, p. 70]. The author herself warns that the numbers cannot be compared directly with the 36%, because the versions of the method and the ways of counting differ [@tuma2021, p. 74].

Later, Winnie Mbaka and Tuma repeated the experiment with 45 students. They measured the share of correct answers and the amount per hour, without measuring what was forgotten. Correct answers fell to 40% and 43% of everything written [@mbaka2022, p. 6].

| Study | People | Correct, among those written | Found, among those that existed |
|---|---|---|---|
| Scandariato and others | 41 students | 81% | 36% |
| Tuma and Scandariato, by element | 110 in total | 62% | 62% |
| Tuma and Scandariato, by interaction | 110 in total | 58% | 49% |
| Mbaka and Tuma, by element | 45 in total | 40% | not measured |
| Mbaka and Tuma, by interaction | 45 in total | 43% | not measured |

Read the column of correct answers from top to bottom: 81, 62, 40. The quality of the sheet varied more between studies than between variants of the method. Mbaka and Tuma put part of the fall down to smaller teams, of two people, and to groups that filled the sheet with lines that had no description [@mbaka2022, p. 6-7]. The choice between "by element" and "by interaction", which feeds long arguments, seems to matter less than who is at the table and whether each line is a full sentence. That last conclusion is ours.

```svg alt="Bars per study: Scandariato 81 and 36 per cent; Tuma by element 62 and 62; Tuma by interaction 58 and 49; Mbaka by element 40, with no measure of those found" legenda="Blue bar: what you see on the finished sheet. Yellow bar: what only shows when someone holds the complete list. The empty bar is a question the study did not ask."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#6aaeff">correct, among those written</text><text x="14" y="48" font-size="15" text-anchor="start" fill="#facc15">found, among those that existed</text><text x="134" y="92" font-size="15" text-anchor="end" fill="#e6edf3">Scandariato</text><rect x="144" y="66" width="162" height="17" rx="3" fill="#6aaeff"/><text x="312" y="80" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">81%</text><rect x="144" y="87" width="72" height="17" rx="3" fill="#facc15"/><text x="222" y="101" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">36%</text><text x="134" y="146" font-size="15" text-anchor="end" fill="#e6edf3">Tuma, element</text><rect x="144" y="120" width="124" height="17" rx="3" fill="#6aaeff"/><text x="274" y="134" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">62%</text><rect x="144" y="141" width="124" height="17" rx="3" fill="#facc15"/><text x="274" y="155" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">62%</text><text x="134" y="200" font-size="15" text-anchor="end" fill="#e6edf3">Tuma, interaction</text><rect x="144" y="174" width="116" height="17" rx="3" fill="#6aaeff"/><text x="266" y="188" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">58%</text><rect x="144" y="195" width="98" height="17" rx="3" fill="#facc15"/><text x="248" y="209" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">49%</text><text x="134" y="254" font-size="15" text-anchor="end" fill="#e6edf3">Mbaka, element</text><rect x="144" y="228" width="80" height="17" rx="3" fill="#6aaeff"/><text x="230" y="242" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">40%</text><rect x="144" y="249" width="80" height="17" rx="3" fill="none" stroke="#facc15" stroke-width="1.5" stroke-dasharray="6 5"/><text x="232" y="263" font-size="15" text-anchor="start" fill="#facc15">not measured</text></svg>
```

## "Experts do not make that mistake"
There is less data, and it is encouraging with reservations. In the industrial study by Tuma and colleagues with Volvo, two expert teams analysed the same case. Neither wrote a wrong threat. But 15 of the 27 lines from the team using ordinary STRIDE were marked as having **insufficient information**: the sentence said the phone could be hacked, without saying how or what for [@tuma2019, p. 5-6]. That is two teams and seven people.

Nobody measured there what the two teams missed together. What is known is that each lost things the other saw: only six threats appeared on both sheets [@tuma2019, p. 8].

## "The danger is what everyone said first"
Nilo began with passwords. It is the common route: the first threat that comes to mind is the one you know. The letter R shows what that costs. It was the only one in which, in the Belgian study, wrong answers drew level with right ones. The cause was vague sentences, with no scenario [@scandariato2013, p. 20-21 of the manuscript]. And the letter D was the most forgotten: almost three threats lost for each one found [@scandariato2013, p. 21 of the manuscript].

At the health centre, R came into the conversation through the pharmacy, and D through someone who pressed the operations side. The list opened the question. The right people held the answer. A method without Dalva in the room would have written "R: fine, we have a log".

## "If we use an AI assistant, that is solved"
In 2026, Mbaka and Tuma gave 68 practitioners a smaller task: say whether ready-made threats were real or invented. One group had the system diagram, another had advice from a language model, another had both, another had nothing. Their conclusion is that the extra material **did not improve** the judgement [@mbaka2026]. The participants still found the material useful. Feeling helped and being helped were different things.

That says nothing about **finding** new threats, as the authors warn. The last part returns to the subject with a curious test: what happens when you compare the machine's list with the list for another system.

# rodar
## First, the whole drawing
The first-pass meeting worked with three arrows. To take the flow all the way, the team came back on Thursday and drew the rest. The Boa Vista health centre is still fictional, and so is everything that follows.

The app in the **person's** hand sends the request to the **API**, which replies. The API puts the request in a **queue**. A program called the **worker** reads the queue, reserves the medicine in **stock**, writes in the **log** who asked and sends the message through an outside company, the **notifier**.

That makes seven pieces and seven arrows. How many questions is that? It depends on the rule, and the difference explains many meetings that never end. The classic STRIDE table does not ask all six letters of everything. Of anything outside the system, it asks S and R. Of a program, all six. Of a place that stores data and of an arrow, T, I and D [@scandariato2013, p. 5-6 of the manuscript].

```python rodar
ASKS = {
    "external": "SR",
    "program": "STRIDE",
    "store": "TID",
    "arrow": "TID",
}
PIECES = {
    "person": "external",
    "notifier": "external",
    "API": "program",
    "worker": "program",
    "queue": "store",
    "stock": "store",
    "log": "store",
}
ZONE = {
    "person": "internet",
    "API": "edge",
    "notifier": "company",
}
ARROWS = [
    ("person", "API"),
    ("API", "person"),
    ("API", "queue"),
    ("queue", "worker"),
    ("worker", "stock"),
    ("worker", "log"),
    ("worker", "notifier"),
]

on_pieces = sum(len(ASKS[kind]) for kind in PIECES.values())
on_arrows = len(ARROWS) * len(ASKS["arrow"])
print("questions on pieces:", on_pieces)
print("questions on arrows:", on_arrows)
print("classic table, everything:", on_pieces + on_arrows)

crossing = [(a, b) for a, b in ARROWS if ZONE.get(a, "inside") != ZONE.get(b, "inside")]
print("arrows that cross a boundary:", len(crossing))
for a, b in crossing:
    print("  ", a, "->", b)
print("meeting rule:", len(crossing) * 6)
```

Forty-six questions against twenty-four. The meeting rule, which is ours, asks all six questions of each arrow that crosses a boundary. It trades coverage for focus: it does not look inside the worker or at the stock. In return, the team manages to finish.

The number grows fast. Dimitri Van Landuyt and Wouter Joosen counted, in a document system used in class, about 1,980 candidate threats by element and 1,380 by interaction. Taking trust boundaries into account, the figures fell to 960 and 600 [@vanlanduyt2021]. Boundaries cut more than half the work. They are also the part of the drawing that depends most on opinion.

## Write the whole sentence, or it is no use
"T on arrow 1" is not a threat. It is the address of one. The team adopted a form with five parts, and the rule that no line goes in without all five:

**Who** does it or lets it happen, **what**, **where in the drawing**, **with what harm to whom**, and **assuming what**.

The demand has support in research. The lines rejected in the studies were, in good part, too vague for anyone to assess [@scandariato2013, p. 21 of the manuscript; @tuma2019, p. 6]. Seven threats came out of the flow. They are written by their effect, from the defender's point of view.

| No. | Letter and place | The sentence |
|---|---|---|
| 1 | T, person to API | A request arrives with a prescription other than the one the person confirmed, and they leave without the right medicine. Assumes the API trusts what the device says. |
| 2 | R, log | Someone denies having asked, and Dalva has nothing to show. Assumes only the queue knows who asked, and it empties. |
| 3 | D, API to queue | Too many requests, from many devices, stop the stock system, and the desk stops with it. Assumes desk and app share the same path. |
| 4 | I, notifier | The message shows health data on the locked screen, and someone nearby reads it. Assumes the text names the medicine. |
| 5 | S, notifier | A false message in the centre's name asks for data, and the person replies. Assumes they do not know what the centre never asks for. |
| 6 | I, message company | The company gathers months of messages and knows who is under treatment. Assumes it receives name and reason. |
| 7 | E, support account | Support staff see every request, with no need to. Assumes one shared account for the team. |

Threats 5, 6 and 7 were not on the first sheet. The fifth and sixth appeared because the drawing gained the message company. The seventh came from no arrow: it came from Tom, who asked "and what about us?". It is the kind of threat the arrow rule does not see.

```svg alt="Flow with seven pieces: person, API, queue, worker, stock, log and notifier; two dashed lines mark boundaries; numbers 1 to 6 mark where each threat sits" legenda="Green arrows cross a boundary and get all six letters. Grey arrows stay inside one zone. The circles are the numbers in the table."
<svg viewBox="0 0 400 344" font-family="system-ui"><rect width="400" height="344" fill="#0f1419"/><path d="M14 104H258" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M14 196H258V120H386" stroke="#facc15" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><text x="386" y="142" font-size="15" text-anchor="end" fill="#facc15">boundary</text><text x="188" y="96" font-size="15" text-anchor="end" fill="#facc15">boundary</text><path d="M56 78L56.0 121.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M56 130L61.5 121.0L50.5 121.0z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M56 78L56 130"/></circle><path d="M78 130L78.0 87.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M78 78L72.5 87.0L83.5 87.0z" fill="#34d399"/><path d="M66 170L66.0 213.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M66 222L71.5 213.0L60.5 213.0z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M66 170L66 222"/></circle><path d="M112 242L145.0 242.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M154 242L145.0 236.5L145.0 247.5z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M112 242L154 242"/></circle><path d="M246 234L280.5 211.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M288 206L277.5 206.4L283.6 215.6z" fill="#a9b7c6"/><path d="M246 250L280.5 273.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M288 278L283.6 268.4L277.5 277.6z" fill="#a9b7c6"/><path d="M200 222V58H279" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M288 58l-9-6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 222V58H288"/></circle><rect x="20" y="38" width="92" height="40" rx="9" fill="#3d2738" stroke="#fb8b8b" stroke-width="2"/><text x="66" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Person</text><rect x="20" y="130" width="92" height="40" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="66" y="155" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">API</text><rect x="20" y="222" width="92" height="40" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="66" y="247" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Queue</text><rect x="154" y="222" width="92" height="40" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200" y="247" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Worker</text><rect x="288" y="176" width="92" height="40" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="334" y="201" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Stock</text><rect x="288" y="264" width="92" height="40" rx="9" fill="#16283f" stroke="#6aaeff" stroke-width="2"/><text x="334" y="289" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Log</text><rect x="288" y="38" width="92" height="40" rx="9" fill="#3d2738" stroke="#fb8b8b" stroke-width="2"/><text x="334" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Notifier</text><circle cx="30" cy="112" r="11" fill="#fb8b8b"/><text x="30" y="117.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">1</text><circle cx="30" cy="206" r="11" fill="#fb8b8b"/><text x="30" y="211.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">3</text><circle cx="376" cy="264" r="11" fill="#fb8b8b"/><text x="376" y="269.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">2</text><circle cx="306" cy="30" r="11" fill="#fb8b8b"/><text x="306" y="35.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">4</text><circle cx="334" cy="30" r="11" fill="#fb8b8b"/><text x="334" y="35.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">5</text><circle cx="362" cy="30" r="11" fill="#fb8b8b"/><text x="362" y="35.5" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">6</text><text x="200" y="328" font-size="15" text-anchor="middle" fill="#a9b7c6">7: the support account is on no arrow</text></svg>
```

## Four possible answers, and the order between them
Shostack lists four ways out in order of preference: **redesign**, so that the threat stops making sense; use a **known control**; create a **control of your own**, with caution; or **accept**, following the house policy [@shostack2008, p. 5]. The order has a practical reason. What has left the design does not break, does not expire and needs nobody on call.

The team added a fifth, familiar in risk management: **pass it on** to someone who can look after it better. Passing it on changes who does the work, and rarely changes who suffers.

- **Threat 4, redesign.** The message now says "there is news in the health centre app". The name of the medicine only appears after signing in. It costs one more tap. There is no control to watch over, because the data is no longer there.
- **Threat 6, redesign.** The company receives a device number and the generic text, with no name. What it does not receive, it cannot gather. What remains is that it knows this device uses the centre.
- **Threat 1, known control.** The server ignores the prescription sent by the device and looks up the prescriptions of whoever signed in. Test: in a test environment, send a request with someone else's prescription and check the refusal and the line in the log.
- **Threat 3, redesign and control.** The desk gets its own path to stock. The app gets a limit on the **total**, and not per device. Test: fill the queue in a test environment and collect a medicine at the desk at the same time.
- **Threat 2, known control.** A log with time, account and prescription number, which the app team can write and cannot erase. Test: Dalva finds a request from the week before, on her own, in under two minutes.
- **Threat 7, known control.** Personal accounts, and reading unlocked per support ticket. The method is in [aula:menorpriv].
- **Threat 5, accept in part.** The centre does not control other people's messages. It can promise never to send a web address or ask for data, and repeat that at the desk. Nilo signs for what is left, with a date.

Look at the test for threat 2. It does not check whether the log **exists**. It checks whether the person who needs the proof can use it.

## The new control goes into the drawing and gets the six questions
Iara was about to close the sheet. Dalva asked: "and who reads this log?". The log that settles the letter R keeps, for months, who asked for which prescription. It is a new place with health data, and it opens a letter I that did not exist.

The team did the round again on the new piece only. Two changes came out. The log keeps the prescription **number**, and not the name of the medicine. And the retention period got a date. The law requires security measures from the design of the product through to its operation [@lgpd2018, art. 46, § 2]; what it asks of the records themselves is in [aula:lgpd].

::: exemplo The second-pass rule
Every answer that adds a piece, an arrow, an account or a copy goes back into the drawing. The six letters are asked again, only there. If the second pass creates another piece, do a third. In this lesson's practice it ends quickly, because "redesign" answers take pieces away instead of adding them.
:::

The opposite road exists too. A NIST draft asks that each control be weighed with its bad effects: cost, and loss of function, usability and performance [@nist800154, p. 16]. The desk's separate path, for instance, is one more thing to keep up to date.

## The sheet that leaves the room
This is the part Nilo takes to the board. It fits on one page.

| No. | Answer | Who | How it is checked | What is left |
|---|---|---|---|---|
| 1 | server looks up the prescription | Iara | swapped request is refused, in the test | borrowed account |
| 2 | log with a number | Iara | Dalva finds an old request in 2 min | log read by the wrong person |
| 3 | desk path and total limit | Tom | desk serves with the queue full | app down for hours |
| 4 | message without content | Iara | read ten real messages | someone opens the person's phone |
| 5 | public promise, at the desk and in the app | Nilo | poster in place; questions noted | scam on someone who did not read it |
| 6 | company receives the device only | Nilo | read the contract and one real message | the company knows there is a link |
| 7 | personal accounts | Tom | access list reread every month | whoever has an open ticket |

The last column is the most important one, and it hardly ever appears. Without it, the board reads seven threats "resolved". With it, the board reads seven things that may still happen, and can say whether it accepts them.

One line is missing, the one that did not come from the letters: the person who lives with someone who controls their phone. The team had no answer. It wrote the question on the sheet, with the name of the centre's social worker beside it. A question with an owner is worth more than an "out of scope".

## What brings the sheet back to the table
The team stuck the sheet beside the drawing and agreed five triggers. None depends on somebody remembering security; each one rides on something that happens anyway.

1. **New arrow.** The change request that creates an integration, an export or supplier access carries the line "which letters?".
2. **Assumption knocked down.** If the sentence "only the API writes to the queue" stops being true, every threat it excluded comes back.
3. **More sensitive data.** A medicine name, an age or an address came in: redo the letter I along the whole path.
4. **Incident or near miss.** The first question is whether the sheet foresaw it. If it did, the control failed. If it did not, the question failed.
5. **Expired acceptance.** The date arrived, or the agreed number was passed.

Reopening is not starting again. The health centre team spends ten to fifteen minutes per trigger, by its own estimate, because it only looks at the part that was touched. The full review is for once a year, or for when nobody recognises the drawing any more.

## The same round in a flow that moves money
Change the drawing and watch the letters change weight. At Banco Alameda, a fictional bank, a customer uses the app to ask for a higher transfer limit. The request goes to a limits service, which consults a risk engine and records the new value. Someone in customer service can also change the limit, from another screen.

- **S weighs more.** Whoever has taken someone's phone asks for the increase before transferring. The answer that takes the hurry out of the scam is to redesign **time**: the increase applies from the next day, and the customer gets a notice through another channel. What is left is the person who needs the money today, and for them there is the branch.
- **E lives on the customer service screen.** A person who requests and approves alone has too much power. The known answer is separation of duties: whoever requests does not approve. It is older than the computer, and its origin is in [aula:cia].
- **R changes owner.** The log protects the customer who denies the increase, the member of staff who is accused and the bank. All three need the same line, which none of them can change.
- **D hardly matters.** If limit requests stop for an hour, nobody loses money. At the health centre, the same letter stopped the desk.

The table of letters and controls is the same in both cases. The order is not, and no generic list would supply it. Somebody had to ask who gets hurt, how fast, and whether it can be undone.

## How much time to set aside
In the Belgian study, finding one correct threat cost, on average, 33 minutes of one person's work. Counting the writing, output fell to half, 0.9 an hour [@scandariato2013, p. 19 of the manuscript]. **Writing cost as much as finding.** Later studies found faster rates, between 2.5 and 4.35 an hour, with other ways of counting [@mbaka2022, p. 8].

A one-hour meeting with four people costs four hours. At the Belgian rate, it would yield about seven threats found and few written up. It is a rough sum, carried from one context to another. It serves as a warning: if the one-hour meeting produces forty lines, be suspicious of the lines.

And more time does not guarantee more results. In that study, no relation appeared between the hours spent and the number of correct threats [@scandariato2013, p. 18-19 of the manuscript]. The organisations interviewed in the Netherlands have no stopping rule either: the session usually ends when nobody brings anything new or when every piece has been covered [@verreydt2024, p. 478]. The next part shows a better rule than silence.

## The same method, a toy
The method travels well to other drawings. At the University of São Paulo, Luciano Gonçalves de Carvalho applied STRIDE to connected toys, made up of the doll, the phone and the app that sends data out. The work drew 22 general security requirements from the analysis [@carvalho2017]. The case teaches you to look at the person: a child uses the toy, an adult accepts the terms, and a company receives the data. Three zones, three interests, and the party with least power is the one that talks to the doll.

# linhas
## The trust boundary is a decision
Lines 1 and 2 of the sheet say where the boundary runs, and the rest depends on them. Shostack defines it as the place where the two sides operate at **different privilege levels** [@shostack2008, p. 3]. The definition does not mention a network. A boundary may run inside one server, between two accounts. And the centre's internal network may contain three.

The third arrow, from the queue to the worker, was left for the "second pass" because its ends live in the same zone. Test that claim with three questions: do both ends obey the same people? Does a fault in one give power over the other? Can whoever runs one change the other? If any answer is "I do not know", draw the boundary. A drawing in which everything internal is trusted has a single zone for lack of a question. [aula:zerotrust] starts from that criticism.

## What the drawing cannot say
The drawing STRIDE uses has four shapes: outside party, program, store and arrow. Laurens Sion and colleagues praise the economy and point to four gaps [@sion2020, p. 2-3]:

1. **The controls that already exist.** The encryption of the connection does not show. Someone has to remember it.
2. **The type of data.** "Request" is a label. The drawing does not say there is health data in it, nor that it is the same data as in the message.
3. **The layers underneath.** The arrow assumes an operating system, a cloud, a library.
4. **Where each piece runs.** Two pieces on the same machine fall together.

Everything missing from the drawing goes into people's heads and becomes an assumption. Van Landuyt and Joosen studied exactly those sentences. When the role was clear, most of them served to **exclude** threats: 59%. Another 22% changed the priority, and 19% justified inclusion. The role was only documented in about 30% of cases [@vanlanduyt2021]. Translated to the health centre's sheet: "the connection is encrypted" deletes a threat in four words. If the encryption is removed one day, nobody will remember to dig the threat up again.

Hence a rule for writing: **an assumption that excludes a threat goes on the sheet with the same standing as the threat**, with who guarantees it and how it is checked.

There is a counterpoint. An experiment with 24 master's students showed that having the diagram beside the code improved correctness in security analysis tasks by 41% [@schneider2024, p. 1]. Mbaka and Tuma, however, saw no gain from the diagram when the task was to judge ready-made threats [@mbaka2026]. The two results fit together: the drawing helps you **understand a system you do not know**, and helps little once you have the sentence in your hand.

## Two separate teams are worth more than one long meeting
If one team finds 36% of what exists, how much do two find? The tempting sum is $1 - (1 - 0.36)^2 = 59\%$. It assumes that teams miss things in unrelated places. Teams trained on the same course forget the same things. The program redoes the average with the published table and measures the effect of similarity.

```python rodar
FOUND = [18, 13, 15, 22, 15, 38, 13, 16, 53, 8]
MISSED = [44, 47, 45, 38, 45, 22, 48, 44, 2, 52]
shares = sorted(a / (a + p) for a, p in zip(FOUND, MISSED))
mean = sum(shares) / 10
print("each team:", [f"{f:.0%}" for f in shares])
print(f"mean {mean:.0%}, middle {sum(shares[4:6]) / 2:.0%}")


def together(chance, link, teams):
    s = 1 / link - 1
    escapes = 1
    for i in range(teams):
        escapes *= ((1 - chance) * s + i) / (s + i)
    return 1 - escapes


print("teams together:    1    2    3    4")
for link in (0.001, 0.2, 0.4):
    row = [together(mean, link, n) for n in (1, 2, 3, 4)]
    print(f"link {link:5.3f}     ", *(f"{x:4.0%}" for x in row))
```

"Link" goes from zero, unrelated omissions, to close to one, where everyone forgets the same threats. The second team adds 23 points in the best case and 14 with a link of 0.4. The fourth adds between 5 and 9. The ten shares at the start are our own sums on the study's data [@scandariato2013, p. 18 of the manuscript]; the value of the link is invented, because no study we read has measured it.

The formula behind it is short. Suppose each threat has its own ease $p$, drawn from a distribution with mean $m$, and that teams are independent given the threat. The chance that two teams miss it is

$$ \mathbb{E}[(1-p)^2] = (1-m)^2 + \operatorname{Var}(p). $$

The variance is the price of similarity. It is always added, never subtracted: **threats that are hard for one team are hard for the other**. That is why the second team is worth more when it is **different**. Call the pharmacy, the support staff, someone from another health centre. The gain comes from variety, more than from numbers.

## Write in silence, then talk
If two sheets are worth more than one, why not gather everybody into a larger conversation? Psychology answered before computing did. Michael Diehl and Wolfgang Stroebe compared groups that talk with **nominal** groups, in which the same number of people work apart and their lists are added up. The nominal ones produce more ideas. Their four experiments looked for the reason. Laziness and fear of being judged explained little. What weighed most was **blocking**: while one person speaks, the others wait, and their idea is lost [@diehl1987].

The study was about ideas in general, with laboratory participants, and not about threats. The transfer is ours, and testing it costs little. Give five minutes of silent writing before the round. Whoever speaks least in the meeting goes on the list with the same weight. It was in a silence like that that Dalva remembered the man who denied his request.

Conversation is still needed, for another task: deciding whether the threat makes sense and what to do about it. **Finding pays off apart; judging pays off together.** The second half of that sentence is facilitators' experience, and not a result of the experiment.

## Two sheets tell you how much is missing, and they understate it
Silence does not prove that the list is finished. Two lists made separately offer a better clue. The technique comes from counting animals. Mark the ones you catch today, let them go, catch again tomorrow and see how many already carry a mark. Few repeats mean there are many out there.

If the first team found $n_1$ threats, the second $n_2$ and they share $r$, the estimate of the total, in Chapman's version, is

$$ \hat N = \frac{(n_1+1)(n_2+1)}{r+1} - 1. $$

The idea has already been used with lists of hazards. In an English clinic, Henry Potts and colleagues ran two workshops with different methods on the same day. One found 61 risks, the other 72. Counting a partial match as half, each found about a third of what the other brought, and the estimate went to 190 risks [@potts2014]. The authors apply the formula with reservations. Do the sum with the average overlap, 22.75: $62 \times 73 / 23.75 - 1 \approx 190$.

::: teorema The two-list estimate tends to err on the low side
Let there be $N$ threats, with threat number $i$ found with chance $p_i$ by each of two teams, independently given the threat. Replacing counts with their expected values, the estimate $n_1 n_2 / r$ is less than or equal to $N$, with equality only when all threats are equally likely to be found.
:::

::: demonstracao
The expected values are $n_1 = n_2 = \sum p_i$ and $r = \sum p_i^2$. The Cauchy–Schwarz inequality, applied to the sequences $(p_1, \dots, p_N)$ and $(1, \dots, 1)$, gives

$$ \Bigl(\sum_{i=1}^{N} p_i\Bigr)^2 \le N \sum_{i=1}^{N} p_i^2. $$

Divide both sides by $\sum p_i^2$, which is positive if some threat can be found. The left side becomes $n_1 n_2 / r$, and the right side, $N$. Equality in Cauchy–Schwarz requires proportional sequences, that is, all the $p_i$ equal.
:::

The theorem gives a careful reading for Monday. The number is a **floor**, and not a total. A threat nobody would think of has $p_i = 0$ and leaves no trace in the sum. If the floor is already double your list, carry on. If the floor equals the list, you know that the two teams think alike, which may be good or bad news. With fewer than five threats in common, the sum swings too much to mean anything. That cut-off is our recommendation.

```svg alt="Two overlapping circles inside a rectangle: five threats from the code team only, four from both, four from the desk only, and four or more that nobody saw" legenda="The numbers come from exercise 4. The smaller the shared piece, the more is missing. The rectangle is a floor: it may be larger, and the sum does not say by how much."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="40" width="372" height="190" rx="12" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">what exists: at least 17</text><circle cx="150" cy="128" r="72" fill="#6aaeff" fill-opacity="0.25" stroke="#6aaeff" stroke-width="2.5"/><circle cx="236" cy="128" r="68" fill="#facc15" fill-opacity="0.22" stroke="#facc15" stroke-width="2.5"/><text x="118" y="124" font-size="26" text-anchor="middle" fill="#6aaeff" font-weight="700">5</text><text x="195" y="124" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><text x="266" y="124" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">4</text><text x="116" y="150" font-size="15" text-anchor="middle" fill="#6aaeff">code</text><text x="195" y="150" font-size="15" text-anchor="middle" fill="#e6edf3">both</text><text x="268" y="150" font-size="15" text-anchor="middle" fill="#facc15">desk</text><text x="346" y="110" font-size="26" text-anchor="middle" fill="#fb8b8b" font-weight="700">4</text><text x="345" y="134" font-size="15" text-anchor="middle" fill="#fb8b8b">or more</text><text x="345" y="154" font-size="15" text-anchor="middle" fill="#fb8b8b">nobody</text><text x="345" y="174" font-size="15" text-anchor="middle" fill="#fb8b8b">saw</text><text x="200" y="256" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">10 × 9 ÷ 5 − 1 = 17</text></svg>
```

## The likelihood of an attack depends on what you defend
The health centre's sheet scores "chance" from 1 to 5. For the flood that follows a bank holiday, that makes sense: there is a history. For someone who acts on purpose, chance has another nature. The NIST guide says to estimate it from the attacker's intent, capability and targeting, and keeps historical evidence for events without an adversary [@nist80030, p. 10].

Louis Anthony Cox goes further. Trying to assign probabilities to the actions of an intelligent adversary can give ambiguous or wrong answers, because that adversary **watches and adapts**. The alternative he defends has two levels: the defender imagines the other side's best response to each possible defence, and only then chooses [@cox2008tvc].

A small example, with invented numbers. There are two routes to the same fraud. The first would cost 90 thousand, the second, 60. Last year, 7 out of 10 attempts took the first. You have one unit of protection to divide, and each fraction invested in a route cuts its loss in the same proportion.

- **By history.** The expected losses are $0.7 \times 90 = 63$ and $0.3 \times 60 = 18$. Everything on the first. The attacker sees it and changes route. Loss: **60**.
- **By the other side's response.** Put $x$ on the first and $1 - x$ on the second. What is left is $90(1-x)$ and $60x$. The attacker picks the larger. The maximum is as small as possible when they are equal: $90(1-x) = 60x$, and $x = 0.6$. Loss: **36**.

Last year's chance score told you to put everything in the wrong place. The sum assumes a well-informed adversary, which is the worst case. Most are not. Between the two extremes there is a modest rule: **after closing one route, ask which is the next cheapest**. If it costs the attacker almost the same, the gain was small.

## Risk that could have been expected
The sheet has a legal side, which changes the weight of the postponed line. Brazilian law treats data processing as irregular when it does not provide the security the person can expect, and says to consider, among other circumstances, how it is carried out, **the risks reasonably expected from it** and the techniques available at the time [@lgpd2018, art. 44].

"Reasonably expected" is the question of a threat model made afterwards, by somebody else, with the incident already known. Those who made the sheet beforehand have two things to show: what they expected and why they chose what they chose. Those who did not depend on memory.

The other side frightens teams: the sheet also proves that the threat was known. That is true, and it is no reason to stop writing. The law asks about what could be expected, and not about what was noted down. An evident threat that nobody recorded is still expectable. This is our reading, and not legal advice. A decision about liability calls for a lawyer.

## The sheet says who decided
Line 5 of the sheet postpones an arrow with a reason and a date. Postponing is deciding. The NIST guidance on secure development asks that the response to each risk be recorded, with the rationale for every approved exception, and that exceptions be reread from time to time [@nist800218, p. 11]. In Brazil, when the authority asks for an impact report, it has to carry the controller's analysis of measures, safeguards and mechanisms for reducing risk [@lgpd2018, art. 38]. The threat sheet is not that report. It answers a good part of it, and it already has a date.

# quebre
## Nobody has proved that threat modelling makes the system safer
Start with the largest failing. In 2026, Anh-Duy Tran and colleagues at the University of Leuven published a review of 109 sources, academic and from practice, on the effectiveness of threat modelling. They were looking for studies that compared the security of the same case with and without the method. **They found none** [@tran2026, p. 6 of the authors' version]. The authors say twice that absence of proof is not proof of ineffectiveness. Leuven is also one of the groups that has done most to develop the method, which gives the admission some weight.

What is there, then? Reports of benefits, 27 kinds of them, and of difficulties, 30 kinds. Among the most cited difficulties are tools that do not help, a poor fit with the development process and a learning curve [@tran2026, p. 6-7 of the authors' version]. And there are measurements of the **halfway point**: how many threats are found, in how much time, how many are correct. People who sell the method quote the halfway point as if it were the end.

The study that comes closest to the end took place in New York. Rock Stevens and colleagues taught another method, which starts from whatever is central to each person's mission, to 25 staff of the city's digital defence. They proposed 147 measures, 64% of them new to the organisation. Over 120 days, the measures adopted blocked 541 intrusion attempts and protected five powerful accounts [@stevens2018, p. 621].

Read it with care. The 541 attempts were seen by 1,331 newly installed sensors on machines that had not been watched before [@stevens2018, p. 632]. There was no comparison group: any method that ended with sensors there would have shown attempts. The most solid finding is another one, and it is uncomfortable. Several measures were well known, such as requiring a second factor at sign-in. The organisation complied with the applicable standards, and those measures **were not in use** [@stevens2018, p. 633]. The conversation did what compliance had not done.

::: debate Is it worth it without proof?
**For.** The cost is known, and small beside the project. The mechanism is plausible: changing a drawing costs less than changing a system. And teams report learning. **Against.** The same four hours could pay for an overdue update, and nobody has compared. **Our position.** Do it, on a small scale, and treat it as a bet: write down what the session changed in the design. If nothing changed in three sessions, the method or the choice of flow is wrong.
:::

## The list nobody reopens
Nilo counted sentences as controls. His mistake has a sibling, more common: the correct sheet that nobody picks up again. In the seven Dutch organisations interviewed by Stef Verreydt and colleagues, in ten interviews with thirteen people, everyone agrees that the model should be revisited from time to time. In practice, it **is usually done once** [@verreydt2024, p. 474, 477]. Follow-up stays with the team, competes with product priorities and depends on goodwill [@verreydt2024, p. 478, 480].

The natural reaction is to make it compulsory. The people interviewed fear the effect: the session becomes a box to tick, and teams stop writing down what bothers them [@verreydt2024, p. 476]. It is a small sample, of people who like the method. The fear is, however, consistent with what New York showed about compliance.

One way out that Shostack used: treat a threat as a **bug** and a response as a **feature**, in the team's own work queue [@shostack2008, p. 7]. The queue already has an owner, a priority and a day for looking at it. The separate sheet does not.

## The assumption that aged: the British Library
In October 2023, a criminal group copied about 600 gigabytes of files from the British Library, encrypted systems and destroyed servers [@britishlibrary2024, p. 7-8]. The library published its own report, and one passage of it matters here.

In 2020, the institution began to require a second factor for cloud services. Access to the internal domain was left **out of scope**, for reasons of practicality, cost and the effect on programmes under way, pending a renewal of the infrastructure. The gap was identified and noted as a risk. The report admits that the consequences were perhaps underestimated [@britishlibrary2024, p. 6].

The first unauthorised access was detected precisely on a server in that domain, installed in February 2020 for remote access. The library considers it likely that the missing second factor contributed, and says the exact point of entry cannot be stated with certainty [@britishlibrary2024, p. 6].

Nobody there forgot the letter S. The threat was seen, written down and accepted, for a reason that made sense. What changed was the world around it: the pandemic increased remote access and the number of external partners with accounts [@britishlibrary2024, p. 6]. **The acceptance had a reason and had no trigger.** Compare it with the sentence Nilo signs: "I will come back to this list at the next meeting". A date is good. It is better to say what would bring you back sooner: "or when more than five outside people have an account".

The consequences for readers and for the data are in [aula:cia].

## The priority score wobbles more than it seems
The team ranked four threats by impact times chance: 15, 12, 9 and 8. Suppose each of the eight scores could be wrong by one point, up or down. That makes 6,561 combinations. In how many do the first two stay the same?

```python rodar
from itertools import product

SCORES = {
    "altered": (4, 2),
    "no proof": (3, 4),
    "flood": (3, 3),
    "message": (5, 3),
}


def measure():
    same = tie = change = 0
    for error in product((-1, 0, 1), repeat=8):
        total = {}
        for i, (name, pair) in enumerate(SCORES.items()):
            a, b = (min(5, max(1, n + e)) for n, e in zip(pair, error[2 * i : 2 * i + 2]))
            total[name] = a * b
        order = sorted(total, key=total.get, reverse=True)
        if total[order[1]] == total[order[2]]:
            tie += 1
        elif set(order[:2]) == {"message", "no proof"}:
            same += 1
        else:
            change += 1
    return same, tie, change


same, tie, change = measure()
all_of_them = same + tie + change
print("combinations:", all_of_them)
print(f"same two in front:    {same / all_of_them:.1%}")
print(f"tie at the cut:       {tie / all_of_them:.1%}")
print(f"another two in front: {change / all_of_them:.1%}")
```

Fewer than half. In a fifth of them there is a tie right at the cut-off line, and in almost four out of ten the budget would go to another pair. The model treats every combination as equally likely, which is an exaggeration. It shows how far the decision depends on a point that nobody would defend firmly.

And do people err by more than one point? Julia Wunder and colleagues asked 196 users of CVSS, a widely used severity score for flaws already known, to assess the same flaws. The answers diverged on central criteria. Nine months later, 59 of those people assessed them again, and **68% changed the severity** they themselves had given [@wunder2024, p. 1-2]. If the same person, with an official ruler, changes their mind about a concrete flaw, the score of an imagined threat deserves less faith still.

STRIDE itself had an associated ruler, called DREAD. Shostack recounts that it adds up numbers without defining the scales, and makes the assessment look like a calculation when it is not one [@shostack2008, p. 6-7]. Why multiplying scores swaps the order of risks is proved in [aula:matrizrisco].

What to do instead? Three questions, in order, before any score:

1. **Is the harm irreversible for someone?** Exposed health data does not come back. It goes to the front, whatever the chance.
2. **Can it be taken out of the design cheaply?** The message without content cost one sentence. Do it today, without arguing about its place in the queue.
3. **Does what is left need an order?** Only here do the scores come in, and a tie is settled with a sum or with someone who knows the health centre.

On the first-pass sheet, the two chosen threats survive that filter. The difference is that there is now a reason that does not wobble.

## Fields that have analysed danger for longer have already seen this
Healthcare and aviation have used similar methods for decades, and healthcare has measured what they let through. Nada Atef Shebl and colleagues had two teams in an English hospital analyse the use of two medicines. The teams **did not include missed doses**, which were the failure most often reported in the hospital's own incident database [@shebl2012]. The authors also consider it mathematically invalid to multiply the scores for severity, probability and detection.

The lesson carries over directly: before closing the sheet, open the incident book. Dalva remembered one case from the week before. How many did the centre have in a year? A threat sheet that explains none of the past incidents is looking at another system.

Potts and colleagues reach similar advice. The method gave people a valuable conversation, and cannot be relied on alone as a complete description [@potts2014].

## The well-behaved method that experts do not follow
Shostack defends steps that any competent person can repeat. Ronald Thompson and colleagues watched 12 experts in the security of medical devices, a field in which regulators require threat modelling. They did **not** work through a list in sequence. They switched strategies, followed a use case from end to end, and sometimes started from the solution [@thompson2024, p. 4909-4910]. One of them complained about paths they would like to follow and the process did not allow.

Who is right? The list protects those who do not know where to look. Freedom pays off for those who have seen a hundred systems. The study did not measure which finds more. A reasonable combination, which is our proposal: the full round of the arrows first, and then twenty minutes with no method, with the question "what bad story does this sheet not tell yet?".

## Who signs for other people's risk
Nilo signs that he accepts an altered request for a month. The person who would leave with the wrong medicine was not consulted. The word "accept" hides the difference between running a risk and **imposing** one. Three precautions:

- **Say in the signature who suffers.** "I accept that someone may go without the right medicine" is harder to sign than "I accept risk 1". It is meant to be.
- **A risk to someone's health or safety is not traded for a deadline in a technology meeting.** Take it to whoever answers for that.
- **Do not use the sheet against those who wrote it.** If a recorded threat becomes proof of guilt when something happens, the next sheet will come back blank.

There is also the effect on who is seen as a threat. A support account with too much access is a flaw in the design, and not an accusation against support staff. Write the role, and never the name.

## "We need security's OK by 10 am tomorrow"
A threat sheet supposes that somebody was called in time. Often, nobody was. The message in the title reaches Wilma on a Wednesday, at 4 pm. The scene is composite and fictional, with invented numbers.

The company sells tickets. Benício leads the product that will open sales for a festival on Friday at noon: 60 thousand places. One field is missing on the launch form, "security". Wilma is half of the security team, which has two people for nine teams. She did not know the product existed.

Her first reaction is the expected one: "you always call us on the last day". Benício opens his mailbox and shows her. In **August** he had sent the design through security's own form. He got an automatic reply: "your request is in the queue; estimated wait, 15 weeks".

### The last minute was manufactured by the queue
Do the sum nobody had done. Each team sends about four requests a quarter: that makes 36. Wilma and her colleague manage two reviews a week, 26 a quarter, at six hours each. The queue grows by ten requests every three months. After nine months it holds thirty, and whoever joins it waits **fifteen weeks**. A team that has learned this stops sending anything. It turns up at the last minute, because at the last minute somebody answers.

From Benício's side, security is a hole you drop documents into. From Wilma's side, teams hide what they are doing. Each has evidence.

Research knows both sides. Lena Reinfelder and colleagues interviewed seven security managers at large German companies. Without a structure that brought users into the process, they ended up, unintentionally, with a negative view of them. Out of that distrust came controls nobody could discuss, and from those, more workarounds [@reinfelder2019]. It is seven interviews, and we read the abstract.

### From 4 pm on Wednesday to 10 am on Thursday
Wilma cancels her evening. In three hours with the team she goes through four of the nine arrows in the design. Two threats that matter come out. The **transfer a ticket** screen changes the holder's name without confirming with the person who bought it: somebody with another person's password ends up with their place, and the festival finds out at the gate. And the seat lookup has no limit: a flood stops the sale.

The second is fixed that same night. The first needs a week.

She can **refuse the OK**. The sale slips, the festival's promoter charges a penalty, and the nine teams learn to fill in the field by themselves. She can **give the OK**, with an e-mail saying there was no time. The e-mail protects Wilma, and not whoever is left standing at the gate.

She proposes a third thing: open sales on Friday **without** transfers, which come back in three weeks with confirmation by the buyer. And in the field she writes: "I looked at four arrows out of nine. I did not look at payment, refunds, or the partner's two. I will come back to them by the 20th. With transfers switched on, my opinion is against".

Benício agrees, and pays dearly. People who bought tickets as presents cannot change the name. Customer service gets 400 extra contacts over the weekend, and the promoter complains in writing. Wilma signs a paper that shows five arrows not looked at, with her name on it. If anything happens in one of them, that sheet will be read aloud.

### On an ordinary Monday
That evening's goodwill changes nothing by itself. Andreas Poller and colleagues followed a development group during and after a security consultancy, with testing and training. People understood the subject better and fixed the flaws. The way they built new features **stayed the same**. The group recognised the need to change and defended the structure that prevented it [@poller2017]. It is one group, and we read the abstract. It discourages anyone who expects training alone to do the job.

So Wilma and Benício change the structure. Every new design gets a **twenty-minute** conversation in the week it is born. That is 12 hours a quarter for the 36. The six-hour review is kept for those that move money or people's data, about ten: another 60. The total, 72 hours, fits within the 156 the pair have. What is lost is said to all nine teams: 26 designs a quarter will get only the conversation, and some defect will slip past it.

::: exercicio Answer the message
It is 4.05 pm. You are Wilma, you do not yet know about the August message, and you have read the title of this section. Write your reply, in six sentences at most.
:::
::: solucao
One version: "I can do three hours today, from 5 to 8 pm, with whoever knows the design. I will not get through everything, and I will write down what I saw and what I did not. Tell me now: what in this product touches money, a name or somebody's access? I will start there. If something serious comes up, I would rather propose opening without that part than ask you to stop. And afterwards I want to understand why this reached me today: the mistake may be on our side."

**Marking, from 0 to 5.** Offers something concrete, with a time (1). Says beforehand that the opinion will be partial (1). Asks what would hurt most (1). Shows there is a way out between yes and no (1). Leaves open that the cause may lie with security itself (1). Lose two points for starting with a telling-off, even a deserved one.
:::

**One step up.** A principal reads the queue as part of the design: a control with a fifteen-week wait is a control teams have learned to avoid. The technology director finds her own name in the story. She held Benício to the date and Wilma to "no incidents", and nobody answered for the conversation between the two. In March she turned down security's third post with the words "you are coping". The dashboard showed 26 reviews delivered. There was no line for requests without an answer.

# agora
## Exercises
From the first to the last, the difficulty rises. Try before you open the solution.

::: exercicio 1. Complete the sentence
Another team's sheet says: "Arrow 2: T, data may be altered. High." Rewrite the line with the five parts: who, what, where, with what harm to whom, and assuming what. Use the health centre's flow.
:::

::: solucao
One answer: "An internal program with permission to write to the queue changes the quantity of a request between the API and the worker; stock reserves less than the person needs, and they find out at the desk; assuming that any program on the internal network can write to the queue."

The word "high" disappeared, and nothing was lost. The assumption brought the useful question: **who can write to the queue today?** If the answer is "only the API, and that was checked on Tuesday", the threat leaves the list with a reason and a date.
:::

::: exercicio 2. The piece the rule does not see
The pharmacy asks for a panel, an internal program that reads the log and shows the day's requests. That is one more piece and two more arrows: from the log to the panel, and from the panel to Dalva's screen, which is internal. (a) How many questions does the classic table add? Count the screen as part of the panel, not as a piece of its own. (b) How many does the meeting rule add? (c) What did the second rule fail to ask?
:::

::: solucao
(a) The panel is a program: six. Each arrow asks for three: six. That is **12**, and the total goes from 46 to 58. (b) No new arrow crosses a boundary: **zero**. (c) That the panel shows health data on a screen facing the waiting queue. The threat is I, it lives entirely in the internal zone, and turning the monitor round settles it.

The arrow rule is a place to start. A piece that **gathers** or **displays** sensitive data deserves the full round, in any zone.
:::

::: exercicio 3. Choose the answer
For each threat, choose between redesign, known control, control of your own, passing it on and accepting. Say what is left. (a) The centre's waiting list goes out every night by email, with name and prescription, to three people. (b) Someone makes a thousand requests with their own account. (c) The message company is down for a day.
:::

::: solucao
(a) **Redesign.** Send "the list is ready" and leave the lookup in the system, with a personal sign-in. What is left is whoever has the password. Encrypting the file is a known control and leaves three copies a night, for ever, in three mailboxes.

(b) **Known control.** A limit per account and a clear reply for whoever goes past it. What is left is the attack with many accounts, which is threat 3.

(c) **Accept, with a plan.** The message is a convenience, and the desk carries on. Write down what happens: a poster, and a phone call for anyone waiting for urgent medicine. If the centre comes to depend on the message for something serious, the acceptance falls. That is the trigger.
:::

::: exercicio 4. Two sheets
The development team found 9 threats. The desk team found 8. Four were on both. (a) How many different threats are there? (b) What is Chapman's estimate? (c) What changes if there are 7 matches? (d) Why does neither number say how many threats exist?
:::

::: solucao
(a) $9 + 8 - 4 = 13$. (b) $10 \times 9 / 5 - 1 = 17$. At least four would be missing. (c) There are 10 different ones, and the estimate is $10 \times 9 / 8 - 1 = 10.25$. The sum says almost nothing is missing. It may be true, or both teams may have read the same text the day before.

(d) By the theorem in "Line by line", differences in ease push the estimate down, and what nobody is able to see does not enter the sum. Item (c) is the dangerous case: the number reassures you precisely when the teams are alike.
:::

::: exercicio 5. Each team's gain shrinks
Each threat has ease $p$, drawn at random, and teams are independent given the threat. Show that the new share brought by team $k+1$ is never larger than that brought by team $k$. When are the two equal?
:::

::: solucao
Team $k+1$ brings a new threat when the first $k$ missed it and it did not. The share is $g_{k+1} = \mathbb{E}[p(1-p)^k]$. That of team $k$ is $g_k = \mathbb{E}[p(1-p)^{k-1}]$. The difference is

$$ g_k - g_{k+1} = \mathbb{E}\bigl[p(1-p)^{k-1}\bigl(1-(1-p)\bigr)\bigr] = \mathbb{E}[p^2(1-p)^{k-1}] \ge 0. $$

The term is zero only when every threat has $p = 0$ or, for $k \ge 2$, also $p = 1$. Those are the worlds in which the second team brings nothing: each threat is seen by all or by none.

In practice, stop calling teams when the expected gain costs more than investigating a threat you already have.
:::

::: exercicio 6. When starting with the largest is right
Go back to the two routes, with losses $a > b$, and a budget $B$ between 0 and 1. The attacker sees the defence and picks the worst route. (a) Find the split that minimises the loss. (b) For $a = 90$ and $b = 60$, from what budget is it worth protecting the second?
:::

::: solucao
(a) With $x$ on the first and $B - x$ on the second, what is left is $a(1-x)$ and $b(1-B+x)$. The first falls with $x$, and the second rises. Setting them equal, $x = \dfrac{a - b + bB}{a+b}$. That only holds if $x \le B$, that is, if $B \ge 1 - b/a$. Below that, put everything on the first.

(b) $1 - 60/90 = 1/3$. With a budget of 0.2, everything on the first: the loss is $90 \times 0.8 = 72$. With a budget of 1, the formula gives $x = 0.6$ and a loss of 36, as before.

The rule "start with the largest" is right **as long as the largest is still the largest once protected**. The mistake is not asking when that stops being true.
:::

## A sixty-minute script
The times are our suggestion. It suits a flow with up to six arrows.

1. **Is this drawing what runs today? (10 min)** Whoever operates it corrects it on the wall. Mark the boundaries and ask about spreadsheets, test accounts and supplier access.
2. **What would hurt most, and whom? (5 min)** One sentence per person. Write it before any letter.
3. **The round (20 min).** Six letters on each arrow that crosses a boundary, out loud. The answer "we have a control" needs the name of whoever checks it.
4. **No method (10 min).** What bad story is still missing? Open the incident book.
5. **Answers (10 min).** What can be taken out of the drawing? What is left becomes a control, with a person and a test.
6. **What stays (5 min).** Read out what is accepted, who suffers, the date and the trigger.

In a flow that moves money or health data, do steps 3 and 4 with two separate groups and compare the sheets.

## A qualifying case: the van that shows on the map
The Caminho Certo co-operative, fictional, takes 900 children to school in 40 vans. The new app shows the van's position and announces "on board" and "dropped off". The team has **120 hours** before term starts. Two lists were made separately: the developers' brought 8 threats, the one from drivers and families brought 7, and 2 matched. Six are on the table:

| | Threat | Team score | Fix | Hours |
|---|---|---|---|---|
| A | The map address works for anyone who has it, with no expiry | 12 | personal sign-in | 40 |
| B | A guardian who has lost the right of contact still sees the van | 4 | cut access within an hour | 24 |
| C | The position shown is false or old | 12 | check against a second source | 30 |
| D | Everything goes down at going-home time | 16 | second supplier | 50 |
| E | A weekly spreadsheet goes to the city council with the children's names and addresses | 6 | send totals per route only | 4 |
| F | Nobody knows who looked up a child | 6 | log of lookups | 20 |

- The supplier says the map address "is secret, so it is safe".
- Three families have told the office that they have a court order keeping someone away. The information did not reach the technical team.
- A test showed that a removed account went on seeing the map for two days.
- The council's contract asks for "number of children per route".
- The position was wrong twice in the pilot, because of the device.
- The board has already announced the launch for the first day of term.
- A phone list for each van, with someone on duty, would cost 6 hours.

**Task.** Estimate what is missing from the list. Choose what to do in 120 hours. Say what stays, who suffers and what would bring the decision back. Write the sentence for the board.

::: solucao
**What is missing.** There are $8 + 7 - 2 = 13$ different threats. Chapman gives $9 \times 8 / 3 - 1 = 23$. With two matches, the number swings a lot. It is enough to say that the list is not finished and that the two teams see different things. Set hours aside for a second pass.

**What the score hides.** B scores 4 because someone gave it a chance of 1. Three families are already in that situation. The chance is not low: it is known. The harm may be physical and irreversible, and the person acting has an account and a motive. B is not a break-in: it is a permission that should have ended. The two-day test shows that the natural fix does not work yet.

**One proposal.** E, 4 hours: the contract already asks for the safer thing. B, 24. A, 40: without A, cutting the account achieves nothing, because the address stays open. The phone plan for D, 6. F, 20: without a log, nobody finds out whether B failed. Total: **94**. That leaves 26 hours to try B with real test accounts and for the second pass.

**What stays.** C stays with a label on the screen: "approximate position, updated at…". The people who suffer are the family waiting on the pavement. Trigger: an error of more than ten minutes in any week. D stays with the manual plan. Trigger: one outage at going-home time.

**Another defensible answer.** Launch only the on-board and drop-off notices, with no map, and gain a month. It settles A and C, and reduces B. The sentence for the board is harder, and the risk to the children is lower. Anyone who chooses this way out should say that "dropped off" also gives away a place and a time.

**The sentence.** "On the first day, the app opens for those with the right to see, and closes within an hour for those who have lost that right. The map is approximate. If it goes down, there is a phone number for each van. Today we need the office to give us the three court orders, through a channel only two people read."

**Marking criteria (10 points).** Moves B up despite the score, with the reason (2). Sees that A is a condition for B (1). Uses the two-day test (1). Settles E through the contract, by removing the data (1). Closes within 120 hours, with room for testing (1). Estimates the list and states the limits of the sum (1). Writes what stays, who suffers and the trigger (2). Treats the court orders as sensitive data (1). Loses 2 for accepting "it is secret, so it is safe".
:::

## A research project that fits in a term
**Question.** Does a one-hour STRIDE session leave the design with fewer flaws than an hour of ordinary review?

It is the comparison Tran and colleagues looked for and did not find [@tran2026, p. 6 of the authors' version].

**Method.** Thirty teams of three receive the same design with twelve planted flaws and an incident book. A draw decides who uses the six letters and who reviews freely. Both have an hour and hand in a **corrected design**. Assessors who do not know the group count the flaws that remain.

**Data.** Remaining flaws per team, new flaws created by the correction, and a confidence score given by the team itself.

**Threats to validity.** Whoever plants the flaw chooses what the method finds: ask a third group to plant them, without saying which method it will be. Students differ from professionals. And one hour measures the session, not the habit.

**What would change the conclusion.** Groups equal in flaws and different in confidence. The method would be producing a feeling of security.

# lembrar
## What is firm, what is reasonable and what is missing
**Firm.** Two independent lists tend to underestimate what is missing. The second team is worth more the more different it is. An adversary who adapts makes likelihood taken from the past misleading. These are deductions, with the assumptions written down.

**Reasonable, with studies.** Teams with short training let through between a third and two thirds of the threats in the catalogue. The form of the sentence separates the useful line from the useless one. The rate is between two and four correct threats an hour, leaving out the writing in the oldest study. The comparison between "by element" and "by interaction" gave a result in one experiment and was not settled in another. Almost all of this was measured with students.

**Missing.** There is no study that shows, by direct comparison, that threat modelling makes the system safer [@tran2026]. Anyone who says otherwise should show the control group.

## The debate that goes on
**List or conversation?** The practitioners' manifesto prefers people and collaboration to processes and tools, and values the journey of understanding over the snapshot [@manifesto2020]. The Dutch organisations agree: for them, going through the process is worth more than the document [@verreydt2024, p. 478]. The experiments measure the document. Both sides may be right at once, and that leaves an unanswered question: if the value is in the conversation, how do you know it worked? The column "what changed in the design" is this lesson's attempt.

**Risk at the end or at the beginning?** STRIDE finds first and prioritises later. The variant by Tuma and colleagues asks first what is valuable, and looks only there. With Volvo's experts, the team using that variant found twice as many high-priority threats, 8 against 4, and no vague line. The other found more minor threats and finished earlier [@tuma2019, p. 6, 9]. That is two teams: it is a clue. Anyone with one hour does well to start with step 2 of the script.

**The machine in the room.** Samrudh Vandakudari and Pranav Aggarwal made a test that suits any list, by people or by a program: **would it say that about any system?** They compared nine language models with a fixed list of twenty generic threats, written without looking at any system. Even with a strict judge, the fixed list covered between 51% and 65% of what the experts had written. The models added something of their own, in a smaller amount than coverage suggested [@vandakudari2026, p. 2]. The text is from December 2026, without peer review.

There is also the opposite road, where the machine is part of the system under analysis. A group in Hamburg applied three adapted methods to a product with a language model, in a small company. All three covered tampering with the model's input well, and covered little or nothing of the supply chain and the human side [@diazferreyra2026, p. 57:9]. It is a single case. The gap recalls the health centre's: lists see the component better than the people who depend on it.

Back to the machine that writes the list: another study from December 2026 saw models find valid threats that the human list did not have, a third of them generic [@isedu2026, p. 1]. The two readings fit together. Use the machine as the **second team**, after yours has written its own list, and cut everything that would suit any company.

## Three open questions and how to investigate each
**Does the session change the product?** The project in the previous section starts there. *What would change the conclusion:* corrected designs that are the same in both groups.

**What mix of people finds more?** Theory says variety is worth more than numbers, and no study we read measured how alike teams are. *Method:* the same task for matched pairs (two developers) and mixed pairs (one develops, one serves the public). *Data:* overlap between lists. *Threat:* whoever serves the public knows the case, and not the method. *What would change the conclusion:* mixed pairs with the same overlap as matched pairs.

**How long does an assumption live?** *Method:* take sheets from two years ago and check, one by one, the assumptions that excluded threats. *Data:* the share that stopped being true, and how long it took. *Threat:* only careful organisations keep their sheets. *What would change the conclusion:* assumptions that outlive the system. The British Library suggests the opposite, in a single case.

## Take this into Monday
1. Choose **one** flow with health data, money or children. Draw what runs today, with whoever operates it.
2. Do the round in an hour. One full sentence per line, with the harm and the assumption.
3. Ask someone who serves the public for the same list, without showing yours. Count the matches.
4. Before arguing about scores, take out of the design whatever can be taken out.
5. Beside each acceptance, write who suffers and what would bring you back before the date.
6. Open the incident book. Does the sheet explain the last incident?

## When it is not worth it
If the system has a known flaw with no fix applied, fix it first: what is missing is hands, not imagination. If the flow is a public page with no data and no input, ten minutes are enough. If nobody with the power to change the design is in the room, the session produces frustration. And if the product puts lives at stake, this lesson is the beginning: there are specific standards, and qualified professionals who answer for them.

The name given to what was lost in each threat, and what happens when protecting one thing spoils another, is the next lesson: [aula:cia].
