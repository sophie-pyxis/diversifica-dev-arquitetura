# ideia
## A drawing language is a promise between whoever draws and whoever reads
A box with the name "diary" is not wrong. It promises nothing, that is all. ArchiMate exists so that the box and the arrow promise something, and the same thing to everyone.

Marc Lankhorst, Erik Proper and Henk Jonkers say, in the abstract of the article that documents the design of the language, where the need came from: in many organisations, an integrated view of business and technology was still far from existing, and without it nobody can analyse the effect of a change that crosses the two. The language was born with the declared intention of becoming an open standard, with a structure that could be extended without losing its clarity [@lankhorst2010].

::: definicao Model, view and notation, in this lesson
A **model** is a list of elements and of relationships between them. Each element has a **type**, and each relationship has a **type** and a **direction**.

A **view** is a cut of the model, chosen to answer somebody's question.

The **notation** is the set of shapes, colours and arrowheads that shows the cut.

The **grammar** says which types of relationship may connect which types of element, and in which direction.
:::

The list in the first pass, with who acts, what gets done and the sentences, is already a model. It does not contain a single drawing. This surprises anyone who thinks ArchiMate is its symbols. The symbols are the part you see. The grammar is the part that works.

## The quarrel between rigour and freedom is older than the computer
Zoe Zarwin and colleagues tell the history of models from long before information systems. Clay tablets with marks for goats and quantities were already models with a convention. As the marks grew complicated, dividing lines appeared on the tablet, to say what kind of thing went in each part [@zarwin2014, p. 10-11]. Thousands of years later, the paper form did the same: the blank space is the grammar, and what is written in it is the model [@zarwin2014, p. 15].

Two of their observations are useful to the clinic. The first: in every age there is a tension between more formality and more flexibility [@zarwin2014, p. 14]. The argument between Iolanda and Téo is not the sign of an immature team. It comes with the trade.

The second is about checking. Before machines, the person who made sure that the text followed the rule was the scribe, and that is why the training was long [@zarwin2014, p. 13]. Today the tool checks the form, and many people concluded that training has lost its purpose. What is left for it is the part the tool does not do: choosing well what to say.

## Right in the grammar, false in the world
"The tailor alters the dress" is a well-formed sentence. It may also be a lie: her sister did the altering. Grammar does not know that, and no drawing tool ever will.

Cameron Spence, in a doctoral thesis at the University of Reading, organised this difference into three questions about a set of models, starting from earlier work on the quality of models:

1. **Syntax.** Does the drawing follow the agreed language?
2. **Truth.** Does what it states really happen?
3. **Completeness.** Is a drawing missing that ought to exist?

The three have separate answers [@spence2021, p. 177-178]. A model may be spotless on the first and wrong on the second. That is what happened at the clinic, in the part "Break it on purpose": the rules passed, and the direction was reversed.

Keep the order of cost in mind. A program answers the first question in seconds. The second demands somebody from reception reading aloud. The third demands knowing what the models are for. When a team says "the model has been validated", ask which of the three was answered. It is almost always the first, which is the cheapest.

## What changed in version 4, and what that does to your drawing
Version 3 is from 2016. 3.1 came in 2019 and 3.2 in 2022, with small improvements. Version 4 came out in April 2026 [@opengroup2026] and went deeper. The account comes from Lankhorst, who has coordinated the development of the language since the start [@lankhorst2026]. The text of the specification requires registration and acceptance of a licence, and this lesson did **not** read it: it works from what the author has published openly.

| Change | What it was | What it becomes | Effect on the clinic's drawing |
|---|---|---|---|
| Fewer concepts | 60 | 42 | less to study in one morning |
| Common behaviour | business, application and technology processes, kept apart | a single concept of process | "Confirm attendance" no longer has to be born human or automatic |
| Domains instead of layers | a cake, with the business on top | parts with no order of importance | nobody is "underneath" any more |
| Elements withdrawn | contract, gap, constraint, representation and the interactions | become cases of other elements | a contract is now a business object |
| Quantity at the ends of a relationship | did not exist | minimum and maximum | you can say "every service has at least one process behind it" |

The sentence from the first pass, with subject, verb and object, is still at the centre. The author says so in as many words: the idea is alive, and has only stopped appearing in the drawing of the general framework [@lankhorst2026].

The reason for replacing "layer" with "domain" deserves attention. The old word suggested a rigid hierarchy, with the business served by the applications and these by the infrastructure. Lankhorst calls that a misreading of the language [@lankhorst2026]. A badly chosen word taught for years an order that nobody wanted to teach. It is a good warning about the names you choose.

The second row of the table brings the advantage the author stresses most: being able to postpone the decision about who performs a process, a person or a machine. It is a real advantage. It also opens a place in which to hide a decision that has already been taken. The scene in "Your turn" happens there.

## "Serves" is the word that hides a whole conversation
At the clinic, "Reserve slot serves Book appointment". Change the names to two practices and two patients, and the same relationship becomes ambiguous.

Julio Nardi, Ricardo Falbo and João Paulo Almeida, in Espírito Santo, Brazil, analysed services in ArchiMate with a theory about commitments between people. Their example is car insurance. Two insurers play the role of the one who insures, and John and Mary, of the one who is insured. The drawing says that the insurance is used by the insured. Question: who has a contract with whom? There are four possible combinations, and the drawing tells none of them apart [@nardi2014, p. 5]. You cannot even know whether John is already a customer or only somebody to whom the insurance was offered.

The criticism was made of version 2 of the language. Its substance is still useful: "serves" describes a **function** on offer, and not the **promise** that somebody made to somebody. If the question is "who complains to whom when it is late?", the arrow does not answer. Write the promise beside it: what was promised, by whom, to whom, by when.

## Who gains from a common language, and who pays for it
A common language is valuable for a different reason from a good tool. A hammer serves whoever holds it. A language serves when the **other** person knows it too. This creates a curious situation: the first team to learn pays for the study and gains almost nothing, and the tenth gains a great deal from what the nine before it paid.

At Aroeira, the five people studied for one morning. The gain appeared when the supplier read the view without asking questions. If no supplier read it, the morning would have bought only a better conversation among the five. That would already be something. But the case for the project would have to be that, and not "the market uses it".

There are also those who gain before everyone else. A standard feeds courses, exams, certificates and tools. The best open explanation of version 4 that we found was written by someone who works for a tool supplier, and sits on a page that ends with an invitation to see the product. That does not make the explanation false. It calls for a reading with two questions: what does this person know better than anyone? And what would they have no reason to tell? Lankhorst knows why each concept left. How many teams bought the tool and stopped using it is a question for another source.

The practical consequence is to decide **with whom** your team needs to be understood. If the answer is "with the supplier and the auditors, who already read ArchiMate", the standard pays for itself. If it is "with reception and with the director", invest in sentences and a good key, and keep the grammar for indoors.

## Neighbours it is mistaken for
| If you want to | Use | Why |
|---|---|---|
| show one system from the inside, in levels | [aula:c4] | it has few types and levels with names |
| say what the organisation does, without saying how | [aula:mapacap] | it does not depend on who performs it |
| choose between a list, a matrix and a drawing | [aula:catalogos] | the same relationship fits all three |
| adapt the sheet to each audience | [aula:visoes] | it deals with who reads and what they decide |
| choose shapes and colours that do not confuse | [aula:notacao] | it deals with the eye, and not with grammar |
| follow a promise all the way to the machine | [aula:archirastreio] | it uses this lesson's relationships in a chain |

ArchiMate is not a method either. It does not say where to begin or when to stop. [aula:togaf] deals with a method, and the two can be used apart.

# imagine
## The tailor's sentence is right about order and misleads about richness
**Where the image is right.** Changing the order of the words changes who acts and who is acted upon. No dictionary prevents the mistake, because each word is right on its own. In the drawing it is the same: correct boxes, arrow reversed.

**Where it misleads.** English has thousands of verbs. ArchiMate has a handful of relationships. "The tailor alters, unpicks and blesses the dress" becomes, in the drawing, a single arrow. Whoever reads needs to know that the language threw the difference away on purpose. It was made for what many people need to say, and not for everything somebody would like to say.

**What it hides.** A sentence is spoken by someone, in a room, in a tone of voice. The drawing travels without its author. Six months later, the arrow is still there, and nobody remembers that Iolanda drew it with a doubt. Sentences have "I think". The drawing does not, unless you invent a way of writing the doubt on it. The sheet in "Your turn" keeps a place for that.

# preveja
## "With the right symbol, everyone understands better"
That is the bet of anyone who buys the language to "align the business". Spence went to test it. He carried out 68 interviews with people from several companies, about half of them strangers to him. He showed models of the same case in two ways: with the ArchiMate notation or with coloured rectangles. He asked people to explain, in their own words, what each kind of box meant.

The result went against the bet. With the notation, the comprehension score was 0.10 **lower**, on a scale from 0 to 1. In the business domain, 11 of the 13 concepts were explained less well with it [@spence2021, p. 271, 283]. Somebody remarked that the cylinder icon got in the way [@spence2021, p. 265].

Curiously, people found the elements slightly **more useful** with the notation. That second difference may be chance, and the author says so [@spence2021, p. 284]. The combination is dangerous: a drawing that looks more serious and is understood less.

::: limite What this study allows us to say
Almost nobody there had studied the language. It measures first-time readers, who are the ones at the clinic's desk, and not those who use it every week. The difference in comprehension scraped through the statistical test, at 0.046 for a limit of 0.05 [@spence2021, p. 284]. The author himself gave the scores. And he warns that he tested the **boxes**, and not the arrows [@spence2021, p. 287]. We did not find, in this search, an equivalent study of the arrows.
:::

A second experiment points the same way by another path. Gregor Polančič and Katja Kous showed 298 people, most of them students, maps of processes with the same content in different notations. A notation created for that kind of map beat ArchiMate on accuracy, speed and efficiency. And people found it **less** comfortable to use [@polancic2024]. Notice the pattern that repeats: what people say about a drawing and what they get right with it travel apart. The two authors helped to create the winning notation, which calls for caution about the size of the victory. The advice does not change: to find out whether a drawing works, ask a question about it, and not "was that clear?".

The better prediction is modest. For someone who will read once, use words in the box and colour with a key. Keep the icon for someone who will read fifty times.

## "The arrow speaks for itself"
It does speak, and loudly. Julie Heiser and Barbara Tversky showed diagrams of machines with and without arrows. Without arrows, people described **what the machine is like**. With arrows, they described **what it does**, in order [@heiser2006].

Take that to the clinic's drawing. The person at reception sees an arrow from "Reserve slot" to "Book appointment" and reads: *first reserve, then book*. The language meant: *the reservation helps the booking*. Both readings are reasonable, and only one is in the key. The bridge between the study and ArchiMate is ours: they tested pumps and brakes, and not companies.

Téo, from systems, went wrong in another way. He read the arrow as **who calls whom**, which is how program calls are drawn. Lankhorst says that this is the most frequent argument when he shows a drawing to technical people, and that no direction is right by nature: there is a choice that was made, which is to point to where the service is delivered [@lankhorst2025].

## "Anyone who knows UML already knows this"
Perhaps fewer people know it than you imagine. Kleinner Farias and colleagues questioned 222 professionals from 140 Brazilian technology companies. About 28% had used UML in their daily work [@farias2018, p. 1]. The study is from 2018 and the sample was not drawn at random. It is enough to knock down the sentence "everyone here reads diagrams". Before supposing a common language, ask.

## "If the tool accepted it, it is right"
The tool checks types. The "Watch it unfold" part shows that there is one mistake no type check can find, and proves why.

# rodar
## Of the 27 sentences the pieces allow, only 3 are right
The clinic agreed on three parts: who acts, action and object. And three relationships: assignment, serving and access. How many different sentences can be put together, choosing a part, a relationship and another part?

There are $3 \times 3 \times 3 = 27$. The clinic's rules accept one for each relationship: whoever acts **does** an action, an action **serves** an action, an action **accesses** an object. Three in 27. A sentence put together at random has one chance in nine of passing.

That is why checking types helps so much. Sentence 4, "Appointment, assignment, Web Diary", was one of the 24 refused. A program would have found it in the blink of an eye, and it spent a week on the wall.

```svg alt="Three three-by-three grids, one per relationship, with 27 squares; only three are ticked: assignment from who to action, serving from action to action and access from action to object" legenda="The row says where the arrow leaves; the column, where it arrives. Turning an arrow mirrors the square across the diagonal. Only the tick for serving sits on it."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="115" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">assignment</text><text x="81.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">W</text><text x="114.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">A</text><text x="147.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">O</text><rect x="67" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="81.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="100" y="56" width="29" height="30" rx="5" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="114.5" y="77" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">✓</text><rect x="133" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="147.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="67" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="81.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="100" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="114.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="133" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="147.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="67" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="81.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="100" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="114.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="133" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="147.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><text x="228" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">serving</text><text x="194.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">W</text><text x="227.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">A</text><text x="260.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">O</text><rect x="180" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="194.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="213" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="227.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="246" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="260.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="180" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="194.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="213" y="92" width="29" height="30" rx="5" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="227.5" y="113" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">✓</text><rect x="246" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="260.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="180" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="194.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="213" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="227.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="246" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="260.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><text x="341" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">access</text><text x="307.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">W</text><text x="340.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">A</text><text x="373.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">O</text><rect x="293" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="307.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="326" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="340.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="359" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="373.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="293" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="307.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="326" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="340.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="359" y="92" width="29" height="30" rx="5" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="373.5" y="113" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">✓</text><rect x="293" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="307.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="326" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="340.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="359" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="373.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><text x="5" y="77" font-size="15" text-anchor="start" fill="#a9b7c6">W who</text><text x="5" y="113" font-size="15" text-anchor="start" fill="#a9b7c6">A act</text><text x="5" y="149" font-size="15" text-anchor="start" fill="#a9b7c6">O obj</text><path d="M180 56L279 158" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="192" font-size="15" text-anchor="middle" fill="#facc15">on the dashed line, turning the arrow</text><text x="200" y="212" font-size="15" text-anchor="middle" fill="#facc15">gives back the same square</text></svg>
```

Now the question that matters: if somebody draws a **correct** arrow the wrong way round, does the check notice?

- Assignment reversed: an action does whoever acts. Refused.
- Access reversed: an object accesses an action. Refused.
- Serving reversed: an action serves an action. **Accepted.**

::: teorema The reversed arrow no type check can find
Consider a relationship $r$ and the set $P_r$ of pairs of types it accepts, in the order in which they leave and arrive. A check that looks only at types notices the reversal of an arrow between types $a$ and $b$ if, and only if, the pair $(b, a)$ is **not** in $P_r$.
:::
::: demonstracao
The check receives the reversed arrow as the pair $(b, a)$ and answers by looking only at whether it belongs to $P_r$. If it does not, the check refuses, and the reversal is noticed. If it does, the check accepts, exactly as it would accept an arrow drawn in that direction on purpose. The two situations reach it as the same input; it cannot give different answers.
:::

The most important case is $a = b$, a relationship between two elements of the **same** type. There the reversed pair equals the original, and the reversal is never noticed. Serving connects an action to an action. It is precisely the relationship that the first pass called "the one most often reversed". The commonest mistake lives in the only place the machine cannot see.

A recent example confirms the boundary without meaning to. Vahid Tavakkoli and colleagues built a tool that keeps the model in files and checks relationships against the version 3.2 table. In the tests, it found every planted defect, 240 out of 240 [@tavakkoli2026, p. 1]. The eight kinds of planted defect include a loose end, an invalid relationship, a repeated code and a missing owner. A valid relationship with its direction reversed is not among them. The perfect score is true, and answers only the first of the three questions.

What catches the reversed arrow is reading aloud with someone who works there. "Booking an appointment helps to reserve a slot" sounds odd to Lia within two seconds.

## Skipping a box without lying
Lia asks: "does the Web Diary help the booking?". The model has no arrow between the two. It has two arrows in a row: the Web Diary **does** Reserve slot, which **serves** Book appointment. Everyone would conclude yes. Can that always be concluded?

Only three combinations of the clinic's relationships fit together in a way that allows a conclusion. This table belongs to the lesson, for the clinic's subset. The specification has its own, a larger one, which was neither read nor copied here.

| First | Then | I can conclude | Why |
|---|---|---|---|
| A **does** x | x **serves** y | A serves y | whoever performs the help, helps |
| A **does** x | x **accesses** o | A accesses o | whoever performs the access, accesses |
| x **serves** y | y **serves** z | x serves z, from afar | the help is passed on, and weakens |
| x **serves** y | y **accesses** o | **nothing** | helping someone who reads the file is not reading the file |

The last row is the trap. Reserve slot serves Book appointment, and Book appointment accesses the Appointment. A hurried reader concludes that the reservation touches the appointment's record. It may, and it may not. The drawing did not say. If the Appointment holds health data, that mistaken conclusion becomes an access permission nobody asked for.

::: teorema When the chain allows a conclusion
Follow arrows from $x$ to $y$, in the clinic's subset. There is a valid conclusion by the table if, and only if, no "serves" comes before an "accesses". When it exists, it does not depend on the order in which you join the pairs.
:::
::: demonstracao
A "does" can only be the first arrow, because it leaves whoever acts, and no arrow arrives at whoever acts. An "accesses" can only be the last, because it arrives at an object, and nothing leaves an object. In the middle there are only "serves".

The possible chains are, therefore: an optional "does", some "serves", an optional "accesses". If there is a "serves" and then an "accesses", at some moment the two have to be joined, and the fourth row concludes nothing, whatever the order of joining. If those two are not both there, three forms remain. "Does" followed by "accesses" gives "accesses", with a single join. "Does" followed by several "serves" gives "serves": joining the "serves" to one another first, or the "does" to its neighbour first, leads to the same result. "Serves" alone give "serves". In no case does the order change the answer.
:::

```svg alt="At the top, the Web Diary does the reservation, which serves the booking, and a green dashed arrow joins the ends; at the bottom, the reservation serves the booking, which accesses the appointment, and the link between the ends is crossed out" legenda="Follow the solid arrows and ask whether the dashed one is true. At the top, always. At the bottom, the drawing does not say."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="8" y="18" width="116" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66.0" y="46.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Web Diary</text><rect x="142" y="18" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="46.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Reserve</text><rect x="276" y="18" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="334.0" y="46.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Book</text><path d="M124 41L133.0 41.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M142 41L133.0 46.0L133.0 36.0z" fill="#a9bdd3"/><path d="M258 41L267.0 41.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M276 41L267.0 46.0L267.0 36.0z" fill="#a9bdd3"/><text x="133" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">does</text><text x="267" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">serves</text><path d="M66 64V112H334V74" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M334 64l-6 11h12z" fill="#34d399"/><text x="200" y="106" font-size="15" text-anchor="middle" fill="#34d399">serves: I can conclude</text><rect x="8" y="140" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="66.0" y="168.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Reserve</text><rect x="142" y="140" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="168.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Book</text><rect x="276" y="140" width="116" height="46" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="334.0" y="168.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Appointment</text><path d="M124 163L133.0 163.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M142 163L133.0 168.0L133.0 158.0z" fill="#a9bdd3"/><path d="M258 163L267.0 163.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M276 163L267.0 168.0L267.0 158.0z" fill="#a9bdd3"/><text x="133" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">serves</text><text x="267" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">accesses</text><path d="M66 186V234H334V196" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="3 6"/><text x="200" y="228" font-size="15" text-anchor="middle" fill="#fb8b8b">nothing to conclude</text><path d="M192 240l16 16M208 240l-16 16" stroke="#fb8b8b" stroke-width="3"/></svg>
```

Skipping a box is a good way to make a sheet for the board. The derived arrow needs a mark, so that nobody thinks someone confirmed it. And it carries a loss: "serves, from afar" does not say whether the help is indispensable. [aula:archirastreio] starts at that point.

## Two people model the same fact. How far do they agree?
A common language keeps its promise only if two people, looking at the same clinic, write the same sentences. This can be measured in an afternoon. Give Nara and Téo the same 40 facts in ordinary English and ask each to choose the relationship. Then cross the answers. The numbers are invented.

| row: Nara; column: Téo | does | helps | uses | total |
|---|---|---|---|---|
| **does** | 9 | 1 | 0 | 10 |
| **helps** | 3 | 14 | 3 | 20 |
| **uses** | 0 | 4 | 6 | 10 |
| **total** | 12 | 19 | 9 | 40 |

They agree along the diagonal: $9 + 14 + 6 = 29$ in 40, or 72.5%. It looks good. But part of the agreement is luck. If each answered at random, keeping their own proportions, they would agree in

$$ \frac{10 \times 12 + 20 \times 19 + 10 \times 9}{40^2} = \frac{590}{1600} \approx 36.9\% $$

of the cases. What matters is how far they went beyond that, divided by the furthest they could have gone:

$$ \frac{0.725 - 0.369}{1 - 0.369} \approx 0.56 $$

A little more than half the way between luck and perfect agreement. This measure is known as *kappa*. Its value on its own tells you to do nothing. What does is looking at **where** the disagreement is. Here, 7 of the 11 lie between "helps" and "uses". The two do not disagree about the whole language. They disagree about one border.

The conversation that settles it takes ten minutes, with three real examples on the table, and ends in a sentence in the key: *"if what arrives is information, the relationship is uses; if it is work done, it is helps"*. Do it again with 20 new facts. If the disagreement stays on the same border, perhaps the two relationships should become one in the subset. A distinction that two careful colleagues cannot repeat is informing nobody.

## How many translations a common language avoids
The argument can be given a size. Suppose $n$ teams, each with its own way of drawing, all of which need to read everyone's drawings. Each pair needs a translation. There are $n(n-1)/2$ pairs.

| Teams | Pairs to translate | Teams to train in a common language |
|---|---|---|
| 2 | 1 | 2 |
| 3 | 3 | 3 |
| 5 | 10 | 5 |
| 10 | 45 | 10 |

With two teams, translating is cheaper: one conversation against two trainings. With three, it is a draw. With ten, the difference is large. It is the best argument in favour of the standard, and it is right within its own suppositions.

The suppositions are strong. The sum supposes that every team exchanges drawings with every other. In life, each exchanges with two or three. Ten teams that talk in a row, each with its neighbour, have nine pairs, and not 45. The sum also supposes that training removes translation. The previous section showed that two trained people still disagree on the border between two relationships.

Before proposing the language for "the whole company", draw who exchanges drawings with whom. It is a small map, on one sheet. The teams in the middle of it are the first to benefit. Those at the edge will receive a training to solve a problem they do not have, and will say so. They will be right.

## Improving a collection takes more than drawing correctly from now on
Spence measured a real case. In one company, of 2,738 architecture pages, 328 followed the agreed syntax: 12% [@spence2021, p. 200, 202]. Suppose the team decides: "from today, only correct drawings go in". How many new ones does it take to reach half?

If there are $c$ correct pages in $n$, and $m$ new ones come in, all correct, the correct share becomes $(c+m)/(n+m)$. To reach 50%:

$$ \frac{328 + m}{2738 + m} = \frac{1}{2} \quad\Rightarrow\quad m = 2082 $$

That is 2,082 new and perfect pages. Correcting the old ones would give the same result with 1,041. And deleting the ones nobody uses tends to be quicker than either. The sum belongs to the lesson, with his numbers.

The thesis gives the general rule. The quality of the set rises only when the correct share **among the new ones** is greater than the correct share of the collection [@spence2021, p. 191-192]. At first this is almost automatic: at 12%, any care improves the average. At 80%, one month of haste knocks down what took a year. That is why the clean-up programme moves fast in the first quarter and gets stuck in the fourth.

# linhas
## Line 1: is whoever acts a role, a person or a department?
"Who acts: Reception and Web Diary." The language separates the **role**, a responsibility for doing something, from the **actor**, a person or an organisation able to act. At the clinic, Lia is the actor, and Reception is the role. One person may have three roles. A role may spend the afternoon with nobody in it.

The distinction sounds like a school exercise. It is the one most often mixed up. In Spence's study, the business actor was among the least understood concepts: several people described it as a department, because the examples were departments, and left out the main part, the ability to act [@spence2021, p. 270].

Swapping one for the other has consequences. Wilco Engelsman and colleagues asked professionals to translate a business model into ArchiMate. Some began with the company as the actor and turned it, on the other side, into its departments. The authors observe that this may destroy the link between the two models [@engelsman2020, p. 5]. There were seven assignments from an evening course, marked by the first author. That is little for a rate and enough for a warning: **when the box changes size halfway, the arrow stops connecting the same thing**.

Diorbert Pereira devoted a master's dissertation, in Espírito Santo, to tidying up this piece of vocabulary. He proposes a reference for the division of labour, relations between people and kinds of unit, and records that existing architecture approaches have a limited scope and, in some cases, no well-defined meaning [@pereira2015]. For Monday morning, a short rule will do: write the role in the box. If the question is "who covers Lia's holidays?", add the person, with the date.

## Line 2: the verb decides whether it is an action or a drawer
"Book appointment" starts with a verb. "Diary" does not. The verb rule catches most mistakes. Three cases remain.

**Process or function?** A process has a beginning, an end and a result: *book appointment* ends with an appointment booked. A function is a grouping of what is always done: *front desk*. In version 4, both are common to all the domains, which removes the question "is it business or application?" and leaves this one.

**Action or capability?** "Being able to rebook on the same day" is what the clinic is capable of. It still exists at three in the morning. [aula:capacidade] deals with this, including the criticism of the place the language gave to capability.

**Service or action?** The service is what is promised to the outside; the action is how it is kept indoors. "Book an appointment in up to two minutes" is a service. "Find a free slot, check the insurance, save" is what lies behind it. Whoever draws for reception tends to need only the first.

The confusion between neighbouring words is not a beginner's affair. Wilco Engelsman and Roel Wieringa followed experienced architects from an organisation of 3,000 people as they used a language of goals connected to ArchiMate. They used the ideas of stakeholder and goal well, and wrote down as a **requirement** what was a goal [@engelsman2012, p. 314]. The authors' answer was to simplify the language. It is a good order: when competent people always go wrong at the same point, suspect the point first.

## Line 3: the object is not the sheet of paper
"What is acted upon: Appointment." The object is the **information**, and not the place where it sits. The appointment may be in the system, on a slip of paper and in Lia's memory. Three places, one object. The old version had an element for the paper itself, and version 4 withdrew it [@lankhorst2026].

The difference settles a common quarrel. "Where is the appointment?" asks for a place. "Who may change the appointment?" asks about the object. Mixing the two leads to drawing one box per screen.

## Lines 4 to 6: three relationships, three questions, and what is missing between them
Each arrow answers a question. It pays to learn the question by heart, and not the line style.

| Relationship | Question | If it disappears tomorrow |
|---|---|---|
| assignment | who does this? | somebody has to take over |
| serving | what help does this need? | the work gets worse, or stops |
| access | what information does this read or write? | the work goes blind, or mute |

In the right-hand column, notice "gets worse, or stops". The language does not separate the two. Help that speeds things up and help without which nothing moves are the same arrow. Whoever reads the drawing to decide on switching off a system needs that information and does not have it. The remedy is cheap: one word beside the arrow, *speeds* or *requires*. The key explains.

On access, the language lets you say whether it is reading, writing or both. Always say it. An access arrow without that hides the difference between someone who looks up the time and someone who can delete it.

## Lines 7 to 9: the same story in two notations
The clinic has people who draw in C4 and people who draw in ArchiMate. The two drawings of the same fact have opposite arrows, and both are right.

| The fact | C4 | ArchiMate |
|---|---|---|
| reception uses the Web Diary | arrow from reception to the Web Diary, "books appointments in" | arrow from the Web Diary to reception, "serves" |
| the Web Diary stores in the database | arrow from the Web Diary to the database, "writes to" | the database serves the Web Diary |
| the reminder notifies the patient | arrow from the reminder to the patient, "notifies" | the reminder serves the patient |

On the third row, the arrows coincide, and that is why the confusion lasts: in some cases the wrong reading comes out right. A team that mixes the two notations on the same wall needs one sentence on each sheet: **"the arrow points to what is used"** or **"the arrow points to whoever receives the help"**. It is a handful of words. They prevent the Saturday meeting in the part "Break it on purpose".

## Line 10: the refused sentence informs too
The team laughed at sentence 4 and corrected it. Before correcting it, it pays to ask what the person **meant**. "Appointment, assignment, Web Diary" was written by someone who saw the appointment "inside" the Web Diary. What they knew was true: the appointment lives there. The grammar had, in the clinic's subset, no relationship for "lives in".

Zoe Zarwin and colleagues argue something similar in an article on natural modelling: languages evolve with use, and people need a middle ground between flexibility and form [@zarwin2014, p. 1]. A refused sentence has three destinations. It is wrong, and is corrected. A relationship is missing from the subset, and is added with a written reason. Or it does not need to be in the drawing, and becomes a note. The one destination that will not do is the fourth, which is the commonest: forcing the sentence into a relationship the tool accepts.

## Ask the list what it is missing
So far, we have read what the model says. A model in the form of a list also answers questions about **absence**, and those tend to pay better. Four of them suit almost every organisation.

| Question to the list | What it may mean | At Aroeira |
|---|---|---|
| Which action has nobody to do it? | forgetfulness, doubt or invisible work | Confirm attendance |
| Which object does nobody use? | information kept for no reason | old copy of the insurance table |
| Which object is written by two actions from different areas? | two truths in dispute | the patient's telephone number |
| Which action helps no other and is promised to nobody? | a report nobody reads, or a missing arrow | Issue receipt |

Each answer has two readings: missing **in the world**, or missing **from the drawing**. The list does not know which. Does nobody do the confirming, or did nobody write down who does? So the result of the query is an agenda for a conversation, and never a conclusion. "The model shows that nobody uses this table" is a dangerous sentence. "The model does not record who uses this table; do you know?" is the same information at the right size.

The novelty in version 4 comes in here. With a minimum and a maximum at the ends of a relationship, the organisation can write the rule: every service needs at least one process that realises it [@lankhorst2026]. The first question in the table becomes an automatic check. It is a good exchange, with one precaution. A rule that demands filling in produces filling in. If the tool will not save without saying who does it, somebody will write "to be defined" or the manager's name. Prefer the rule that **warns** to the one that **blocks**, while the question still has an honest answer that does not fit the field.

## A view is a question with a frame
One last piece is missing. Lia's view answers "what does booking depend on?". Three decisions produced it, and none of them is written on the drawing:

1. **Which types go in.** Role, action, object. Servers stayed out.
2. **How far to walk.** One step from "Book appointment".
3. **What is done with whatever stayed out.** The Web Diary vanished. A reader may conclude that there is no system.

Write the three at the foot, on one line: *"Shows one step from Book appointment. There are systems behind it that do not appear."* The second sentence protects the reader from the conclusion that the cut itself invites them to draw.

# quebre
## What 51 studies complained about, and what the new version answered
In 2026, Martin Rod and Magdaléna Šteklová gathered a decade of criticism of the language. They started from 360 records, kept 51 studies read in full and compared each complaint with what version 4 changed [@rod2026]. The numbers come from the abstract; the full text did not open for us.

| Complaint | Studies, out of 51 |
|---|---|
| there is no way to express things in the domain | 31 |
| the meaning of an element is ambiguous | 16 |
| it is complex and has too many concepts | 13 |
| it is hard to align the layers | 12 |

Version 4 meets 25 of the 51, mostly on the last two rows. More than half of the extensions proposed, 13 in 22, find no counterpart in it. The authors conclude that expressiveness and the meaning of value, risk and security were left to whoever uses the language [@rod2026].

Read the table with the creators' manifesto beside it. Among the principles they declare are simplicity rather than comprehensiveness, and the needs of the many ahead of the wants of the few [@lankhorst2026]. The most frequent complaint is the price of a principle. It is not a defect that somebody forgot to repair. Anyone who needs to model risk precisely will extend the language or use another, and should know that before starting.

A caveat about the 51. An article that proposes an extension has to find something missing. The list measures what researchers found insufficient, and not how often that troubles a clinic.

## When the language has holes, its users feel them
Does a hole in the language change anything for the person who draws? Jan Recker and colleagues asked 528 people who modelled processes in another notation, BPMN. Those who perceived more deficiencies in the language found it less useful and harder to use [@recker2011]. It is association, measured by opinion, and we read the abstract. It fits what one sees: when the right box does not exist, people use the wrong box, and stop trusting the result.

From this comes a rule for your subset. **Count the makeshifts.** If in one month three people used "serves" to say "is in charge of", a relationship is missing. Add it with a name and a definition, or decide, in writing, that this information does not go into the drawing.

## Two correct models that will not join
Aroeira buys Jacarandá clinic, also fictional, which has its own drawings in ArchiMate. Somebody promises to join the two in a week. Same language, same tool.

Birger Lantow examined this problem between ArchiMate and the language of a commercial tool. The abstract separates two kinds of difference: those that come from the **constructs of the language** and those that come from the **models themselves** [@lantow2014]. Between the two clinics, the first kind does not exist. The second appears within the first hour.

| The difference | Aroeira | Jacarandá | Joining without talking produces |
|---|---|---|---|
| size of the box | "Book appointment" | "Find slot", "Check insurance", "Save" | three new actions beside one that already contains them |
| the same word | "Diary" was banned | "Diary" is the system | one box with two meanings |
| another word | Appointment | Encounter | two objects for the same thing |
| what was left out | servers do not go in | servers go in | it looks as if only Jacarandá has servers |
| when it was true | March this year | two years ago | one drawing of two dates |

No row is anybody's mistake. They are decisions that each team took for its own question. The common language guaranteed that the **arrows** understand each other. It does not guarantee that the boxes speak of the same size of world.

One way out that fits the deadline is not to join the models. Choose a question that belongs to both clinics, for instance "who is able to book an appointment at the other branch?", and make a new view, with someone from each reception in the room. The boxes it asks for are the ones worth aligning. The rest can stay in two drawers, with the date written on the front.

There is power at that table too. The question "which word stays, Appointment or Encounter?" looks like one for a dictionary. To the team that was bought, it tells them whose house this is now. Choosing one of **their** words, when it is as good as yours, costs little and is noticed.

## Exchanging the drawing for a machine that reads
One path under study is to ask a language model to find architecture problems in ordinary texts. Christin Pagels and colleagues compared two programs at this task, with invented documents. One of them was right 88% of the times it pointed to a problem, and found only 22% to 25% of those that existed [@pagels2026, p. 6]. Whoever reads the short, clean list may conclude that everything else is well. It is the same mistake as the green dashboard: the absence of a warning is no warning of absence.

## When grammar turns into police
There is a way to spoil everything with good intentions. Architecture starts to send drawings back because of the notation. "The arrow is wrong", "the type is missing", "use the correct element". Each remark is true. Within three months, fewer drawings arrive. The optimistic reading is that the teams have learned. The other is that they have stopped showing.

Notice what sending it back teaches. Someone who brought a draft with an important idea and heard about arrows concludes that form is what gets discussed there. Next time, they bring something spotless and late, when nothing can be changed any more. The review comes to receive only what is finished.

A different order costs little. First, repeat the idea in your own words and ask whether that is it. Second, discuss the idea. Third, offer to put the drawing into the notation, or do it together in ten minutes. The correction of form becomes a service, and not a toll. And when the wrong arrow **changes** the meaning, as with the Saturday stoppage, speak of it first, because there it is the idea.

There is a sign to follow: the share of review comments that deal with notation. If it goes past half, grammar has taken the place of the conversation. The measure is this lesson's, and the limit is a guess. What matters is looking at it now and then.

## The drawing becomes a wall
A common language brings together those who speak it and keeps away those who do not. The two effects come together.

Ralf Abraham studied what makes an architecture artefact work as a bridge between different communities. He gathered eleven properties from the literature, discussed them with nine architects and reached twelve. The borders they help to cross are of three kinds: that of **words**, that of **meanings** and that of **interests** [@abraham2013]. A formal notation helps with the first. It may help with the second, with conversation. With the third, it helps not at all. Two departments may agree about every arrow and disagree about who loses the budget.

Natalia Levina and Emmanuelle Vaast saw something more in two field studies. Not every object named as a bridge makes a bridge. It starts to work when some people change their own practice a little to accommodate the other side, and use the object **together** [@levina2005]. We read the abstract. Translated to the clinic: Lia's view became useful when Iolanda agreed to take the word "assignment" out of it, and not when Lia learned the word.

One sign gives the wall away. At the meeting, somebody asks "what is that little circle?", receives a lesson in notation and asks nothing else. The silence that follows tends to be read as agreement.

::: debate One language for everybody, or each in their own?
**On one side**, those who defend a single language recall the cost of translation. Every free drawing needs someone to explain it, and that person leaves. The clinic lived through this with the word "diary".

**On the other**, the experience of those who model. Spence describes as common the habit of drawing everything at least twice: once for fellow architects and once for whoever decides [@spence2021, p. 209]. Zoe Zarwin and colleagues argue that the middle ground between rigour and freedom is normal in the history of models, and not a deviation [@zarwin2014, p. 1].

Both positions fit in the same team, if each keeps to its place: **rigour in the model, freedom on the sheet**. What does not work is the reverse, a sheet full of symbols made from a model that does not exist.
:::

## In Brazil, the language appears more in universities than in research on its use
Searching for the name of the language in the Brazilian national library of theses, we found three works, all from the Federal University of Espírito Santo, and all about the **meaning** of the concepts. Among them is Rômulo Arpini's master's dissertation, on how to connect who does something to what is done in several languages [@arpini2012]. It is line 4 of the clinic's sheet, studied in full.

On use, Silvano da Luz Júnior reviewed studies of enterprise architecture in health. ArchiMate was the tool most often cited, in nine works, 17% of what he counted, ahead of the others [@luzjunior2021, p. 41]. He also used it to draw the systems of a university hospital in Recife. We did not find, in this search, a survey of how many Brazilian organisations adopt it or with what result. If somebody gives you a number, ask for the source.

## When to leave the language in the drawer
- **The drawing will live for an hour.** On a whiteboard, with the people present, free boxes are better.
- **The question is about order and exceptions.** "What happens if the patient does not answer?" asks for a process drawing, with paths.
- **Nobody will maintain it.** An out-of-date formal model misleads more than a draft, because it looks cared for.
- **The discussion is about money or power.** The drawing may become a polite way of not discussing.

The scene in the next part is of that last kind.

# agora
## The box with nobody in it
The new supplier of the Web Diary sent a proposal with something new: reminders by text message, with automatic confirmation. Iolanda is preparing the view for Thursday's meeting. "Confirm attendance" appears as a process, linked to the reservation and to the appointment. In version 4 of the language, she may leave open whether a person or a machine performs it. She does.

On Wednesday, Lia walks past the room, looks at the wall and asks the question that the language taught her to ask:

- "Where is whoever does 'Confirm attendance'? All the others have someone."
- "That one is still open," answers Iolanda.
- "Open for whom?"

Two people at reception spend the morning on the phone confirming appointments. The contract of one of them, Edneia, ends in March.

Iolanda knows more than the drawing says. On Monday, Graciano, the director, asked her: "do not put reception there yet; I have not decided, and I do not want corridor talk". He was not lying. He did the sums with the supplier, and none of them closes without knowing how many patients answer text messages. The clinic sees many older people.

**What is at stake for each of them.** Graciano wants time to decide without fear spreading, and is afraid of losing Lia, who knows everyone by name. Lia wants to know whether she should tell Edneia to look for work, and noticed that she was the last to know about two other changes. The supplier needs the confirmation in the package, because it pays for the discount. Iolanda promised, on the first day, that "now reception can find itself in the drawing". The empty box is the first time that promise costs anything.

The language allows the blank, and the blank says something. Lucy Suchman asked, in 1993, whether categories have politics. The answer to be read in her abstract is that defining the categories into which others will be fitted is an exercise of power [@suchman1993]. The box with no owner is a category like that. For the person who drew it, it means "to be decided". For the person who works there, it means "they decided without me".

### What can be done by Thursday
**Leave it as it is.** The drawing is still correct by the grammar. Graciano gains a week. Lia has already seen it, and over lunch will tell Edneia a version worse than the true one. The next view Iolanda takes to the desk will be read in search of what is missing.

**Draw reception, as it is today.** It is true today, and it answers Lia. The meeting with the supplier starts to look like a decision against the proposal. Graciano, who asked for patience, finds out in the room that he was not heeded.

**Write the doubt in the box.** "Who does it: to be decided. Decides: Graciano, by 14 March. Today: reception." The language has no symbol for this; it is a note of the clinic's own, and the key explains it. Before hanging it up, Iolanda tells Graciano that she is going to do it and why, and Graciano, or she with his authorisation, speaks to Lia and Edneia.

```svg alt="On the left, the process Confirm attendance with an empty dashed box where the doer should be; on the right, the box says today reception, later undecided, and below it Graciano by 14 March" legenda="Both drawings pass the grammar. Compare what each one tells the person who works there."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="100" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">on Wednesday</text><text x="296" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">on Thursday</text><rect x="40" y="44" width="120" height="50" rx="9" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 6"/><text x="100" y="76" font-size="24" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><path d="M100 94L100.0 121.0" stroke="#64748b" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M100 130L95.0 121.0L105.0 121.0z" fill="#64748b"/><rect x="26" y="132" width="148" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="100.0" y="156.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Confirm</text><text x="100.0" y="176.0" font-size="15" text-anchor="middle" fill="#b9c5d2">attendance</text><path d="M200 36V220" stroke="#475569" stroke-width="2"/><rect x="222" y="40" width="148" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="296.0" y="65.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">today: reception</text><text x="296.0" y="85.0" font-size="15" text-anchor="middle" fill="#b9c5d2">later: undecided</text><path d="M296 98L296.0 121.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M296 130L291.0 121.0L301.0 121.0z" fill="#a9bdd3"/><rect x="222" y="132" width="148" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="296.0" y="156.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Confirm</text><text x="296.0" y="176.0" font-size="15" text-anchor="middle" fill="#b9c5d2">attendance</text><text x="296" y="212" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Graciano, by 14/3</text><text x="100" y="212" font-size="15" text-anchor="middle" fill="#fb8b8b">who does it?</text></svg>
```

This lesson takes the third. The price falls on Graciano, who loses the silence he asked for, and on Iolanda, who spends credit with him. There is also what the note does **not** solve: whether the job ends or not. That conversation belongs to whoever directs, with what the law and the contract require, and fits in no box. If there is doubt about Edneia's rights, the route is the personnel department or employment advice, and not the key.

And if Graciano says no? Then Iolanda takes the whole process out of Thursday's view and writes at the foot: "Confirm attendance is not on this sheet". It is worse than the third, and it is honest. What she should not do is answer Lia with "it is only a matter of notation".

::: exercicio Two one-minute conversations
Write what Iolanda says to Graciano on Wednesday afternoon and what she says to Lia afterwards. Up to 90 words each. The two have to be compatible: if Graciano heard the one for Lia, he would not feel betrayed, and the reverse holds too.
:::
::: solucao
**To Graciano:** "Lia saw the empty box and asked who does it. If I say it is notation, she will not believe me, and she will be right. I want to write: today it is reception; the decision is yours, by 14 March. It does not change what you decided, which is that you have not decided. It changes who tells them. Would you rather speak to her and Edneia today, or do you authorise me to say this and only this? Without one of the two, I take the process off the sheet."

**To Lia:** "You were right: something was left unsaid. Today reception does the confirming. The supplier has offered to do it by text message. It is not decided; Graciano decides, by 14 March. I do not know what happens to Edneia's contract, and I will not guess. He will speak to you both on Friday. How many patients do not even use text messages? That has to go into the sums, and you are the one who knows."

**Marking, one point each.** Does it say who decides and by when, in both? Does it separate what is known from what is not? Does it avoid promising a job or a dismissal? Does it give Lia something that changes the decision, and not only a piece of news? Would the two speeches survive being read side by side?
:::

**One step up.** Someone at principal level notices that "we have not decided yet" has a use-by date: it holds while the people affected know that there is a decision. Someone who directs can see their own part in the plot. Graciano asked for silence to avoid corridor talk, and the silence is what created the corridor talk. In the two earlier changes, reception found out from the drawing on the wall. The clinic taught Lia to look for empty boxes. Next time, a sentence on Monday costs less: "I am studying this, I decide on such a day, and I want to hear from you first".

## Forty minutes to the first view
1. **5 min.** Write the question and the name of whoever will read. Without both, stop.
2. **10 min.** Three columns: who acts, what gets done, what is used. Only words that the people in the room use.
3. **10 min.** The sentences, one per line. Someone who works there reads each one aloud.
4. **5 min.** Cross out what the question does not need. Up to eight boxes.
5. **5 min.** Draw, with the relationship written on the arrow.
6. **5 min.** Fill in the key and the foot. Hand the pen to whoever disagreed most.

The last step is not a courtesy. Whoever holds the pen corrects; whoever watches nods.

## The view sheet, filled in
| Field | Aroeira Clinic |
|---|---|
| Question | What does booking depend on? |
| Who will read it, and what they decide afterwards | Lia; whether the system can stop on Saturday |
| The arrow points to | whoever receives the help |
| Words used | performs, helps to, uses |
| How far it goes | one step from Book appointment |
| What exists and does not appear | the Web Diary, which does the reservation |
| Derived arrows | none |
| Doubts written on the sheet | who confirms attendance: to be decided, Graciano, 14 March |
| Read aloud by | Lia and Téo, on 3 March |
| Valid until | the change of supplier |

"What exists and does not appear" and "doubts" are the two rows that almost no sheet has. They are also the ones that prevent this lesson's two misunderstandings.

## The same list answers a question about personal data
A list of sentences shows its worth when somebody arrives with a question nobody foresaw. In April, Aroeira's data protection officer asks: **"who reaches the patients' telephone numbers?"**. There is no drawing about that. There is the list, with the relationships that touch the object Telephone:

1. Book appointment **accesses** Telephone, reading and writing.
2. Confirm attendance **accesses** Telephone, reading.
3. Send reminder **accesses** Telephone, reading.
4. Reception **does** 1 and 2. The Web Diary **does** 3.
5. Check insurance **serves** Book appointment.

By the joining table, "does" followed by "accesses" allows a conclusion. So Reception and the Web Diary reach the telephone number. The fifth sentence is the trap: Check insurance helps the booking, and you may **not** conclude that the insurance person sees the number. Whoever skips that rule will report an access that does not exist, or request a permission nobody needs.

The answer fits in three lines, with a caveat: *"From what is recorded, the telephone number is reached by reception, which reads and writes, and by the Web Diary, which reads for the reminder. We have not recorded who else has access outside the process, such as the supplier's support and the backups. I will ask Téo by Thursday."*

The caveat is half the value. The model describes the agreed work, and improper access lives precisely outside it. The rules on personal data are in [aula:lgpd]; the person who decides what is allowed is the officer, and not the arrow.

## Four questions for the supplier who asked for "your ArchiMate"
1. **In which version?** A version 4 file may not open in a 3.2 tool. Agree the format as well.
2. **To answer what?** Ask for the question. It saves you from sending the whole model.
3. **What will you do with it?** A drawing with every system and its owner is information about where the organisation is weak. Send the cut.
4. **Will you send it back?** If they correct something and keep the correction, within a month there will be two models.

## Exercises
::: exercicio 1. Role, action, object or service?
Classify: (a) Triage; (b) Nurse on duty; (c) Test result; (d) "Result within 48 hours"; (e) Release result; (f) Marta, a nurse.
:::
::: solucao
(a) It depends, and that is the right answer: it may be an action with no verb or a room. Ask, and write "Perform triage" or "Triage room". (b) Role. (c) Object. (d) Service: a promise to the outside, with a deadline. (e) Action. (f) Person, or actor. In the drawing of the routine, use (b); in the holiday rota, (f).
:::

::: exercicio 2. Turn the arrows round
A library's subset has: role, action and object, with the clinic's three relationships, and one more: "Record loan **comes before** Notify overdue", which connects an action to an action. Which relationships does a type check notice when reversed? What would you do about the others?
:::
::: solucao
It notices assignment and access. It does not notice "serves" or "comes before", because both connect the same type at each end. For "comes before", there is extra help: look for circles. If A comes before B and B comes before A, some arrow is reversed. That catches part of the mistakes, and not all: a single reversed arrow may close no circle. For the rest, reading aloud by someone who works there.
:::

::: exercicio 3. Can it be concluded?
At Aroeira: Téo **does** Update insurance table. Update table **serves** Check insurance. Check insurance **serves** Book appointment. Book appointment **accesses** Appointment. Say what can be concluded about (a) Téo and Book appointment; (b) Téo and Appointment; (c) Update table and Book appointment.
:::
::: solucao
(a) Téo serves Book appointment, from afar: there is a "does" followed by two "serves". (b) Nothing: a "serves" comes before the "accesses". To know whether Téo sees appointments, ask, and draw the direct arrow if it exists. (c) Update table serves Book appointment, from afar. If somebody uses (a) to say that the clinic stops when Téo goes on holiday, one piece of information is missing: does the help speed or require?
:::

::: exercicio 4. The collection that does not improve
A team has 400 drawings, 60 within the rule. In one quarter, 40 new ones came in, 10 within the rule. Management asks why "quality is not moving". Work out before and after. What share of the new ones would have to be right for the average not to fall, once the collection is at 70%?
:::
::: solucao
Before: $60/400 = 15\%$. After: $70/440 = 15.9\%$. It went up, because 25% of the new ones were right, more than the collection's 15%. At 70%, the new ones have to be more than 70% right. At the same 25%, the collection would get worse every month. The answer to management is that the indicator moves slowly because the stock is large, and that withdrawing the 200 that nobody has opened in a year pays better than demanding perfection from the new ones.
:::

::: exercicio 5. Rewrite without notation
Turn into three sentences for the directors, without using "assignment", "serves", "access", "process" or "layer": Reserve slot serves Book appointment and Confirm attendance; the Web Diary is assigned to Reserve slot; the supplier's server serves the Web Diary.
:::
::: solucao
One version: "To book or confirm an appointment, reception needs the system to show the free times. What shows them is the Web Diary. It runs on the supplier's computers, so, if those stop, reception can neither book nor confirm." Three sentences, one consequence. If your version began with the server, turn it round: whoever directs starts from what the patient notices.
:::

## A qualifying case: three drawings of the same school
A technical college, which is fictional, is about to change its enrolment system. You receive three drawings of the same subject and two hours to say which to trust.

- **Drawing A**, made by a consultancy in ArchiMate 3.1, two years ago. 64 boxes, no key. The tool reports zero errors. In it, "Issue invoice serves Enrol student".
- **Drawing B**, in C4, made last month by the system's team. 9 boxes, with a title and a key. It shows an arrow from enrolment to "Invoicing system", with the text "requests invoice from".
- **Drawing C**, a photo of the office whiteboard. 7 boxes with people's names. One arrow goes from "Ivani" to "green spreadsheet", and another, from "green spreadsheet" to "enrolment ok".

Facts you established by phone: the "green spreadsheet" lists students with grants, and their enrolment produces no invoice. Drawing A has a box "Grants module", which was switched off last year. The directors want to present drawing A to the new supplier "because it is the official one".

Write up to one page: what each drawing knows that the others do not, which contradictions are real and which belong to notation, what you take to the supplier and what you say to the directors.

::: solucao
**A contradiction of notation.** A says that issuing the invoice serves enrolment; B shows the arrow leaving enrolment. It is the same fact: enrolment uses the invoice. The arrows are opposite because one points to whoever receives the help and the other, to whoever is called.

**A real contradiction.** The grants module exists in A and does not exist in the world. "Zero errors" answers only for syntax. The green spreadsheet exists in the world and appears only in C. Whoever follows A or B will plan an enrolment in which everyone produces an invoice, and students with grants will be billed.

**What each one knows.** A shows the link with the rest of the college, past its date. B is the most reliable about the current system. C is the only one that knows the exception, and shows that it depends on Ivani. A photo of a whiteboard is worth more here than the official drawing, being recent and made by the people who work there.

**To the supplier.** A new cut, of about ten boxes, with a key: enrolment, the invoice, the grant as a rule and the spreadsheet as the place where it lives today. Ivani's name becomes the role, "Grant checking". With it, the question that matters most: "how does your product handle enrolment without billing?".

**To the directors.** "The official drawing has a module that we switched off. If the supplier quotes from it, we will pay for a connection that does not exist and discover the grants in February, with wrong bills at students' homes. I will bring a new sheet by Friday. I need an hour with Ivani."

**Marking, from 0 to 10.** Recognises the false contradiction of the arrows (2). Finds the dead box and says why the tool did not report it (2). Treats the photo as a serious source (2). Replaces the person's name with the role on the sheet that leaves the college, without forgetting that only she knows the rule (2). Speaks to the directors in consequences and dates (2). Whoever prefers to correct A instead of making a new cut loses no points, if they say who will check the other 60 boxes and what that costs.
:::

## A study that is missing and fits in a semester
**Question.** Does someone who has never studied ArchiMate read the serving arrow in the right direction? Does a sentence in the key change that?

**Method.** 60 people from customer-facing departments, drawn at random into three groups: arrow with no text; arrow with the word "serves"; arrow with "helps to" and the key "the arrow points to whoever receives the help". Each one sees four views and answers eight questions of the kind "if this stops, who feels it?". The measure is the share of right answers.

**Threats to validity.** The subject may help people to guess: use invented names in half the views. Those who volunteer may read diagrams better than average. Eight questions measure one afternoon's reading, and not use at work.

**Why it is worth it.** Spence's study left relationships out and suggests them as the next step [@spence2021, p. 287-288]. The result fits on one line of a guide, for any notation.

# lembrar
## What is proved, what was measured and what is a choice
**Proved, within the clinic's subset.** Of the 27 possible sentences, three pass. A type check does not notice a reversed arrow when it connects two elements of the same type. A chain allows a conclusion when no "serves" comes before an "accesses". These are proofs about three relationships, and not about the official table.

**Measured, with limits.** In 68 interviews, the notation lowered comprehension a little for people who had not studied it. In one company, 12% of the pages followed the agreed syntax. Arrows make people read a drawing as a sequence. In 51 studies, the commonest complaint is the lack of ways to say things in the domain.

**Stated by those who made the language.** The numbers for version 4, the reasons for the changes and the direction of the arrows come from texts by its coordinator, who works for a tool supplier. He is the best source on the intention, and not an independent source on the result.

**Chosen by this lesson.** The subset of three relationships, the joining table, the view sheet, the "to be decided" note and the word *speeds* or *requires* beside the arrow.

**How far we read.** Of the 23 works, 10 were read only in abstract: Lankhorst, Proper and Jonkers; Heiser and Tversky; Rod and Šteklová; Recker and colleagues; Abraham; Levina and Vaast; Lantow; Pereira; Arpini; Suchman. On The Open Group's page, we saw only the announcement of the version. The specification was not read, because it requires registration.

## The underlying debate: what is a grammar for, if the reader does not know it?
If the notation gets in the way of people who have not studied it, why keep the grammar? Because the two have different readers. The notation speaks to people. The grammar speaks to whoever maintains the model, and to the program that checks, derives and compares.

The position of this lesson: **invest in the grammar, economise on the notation**. A list of well-formed sentences can become a sheet for Lia, a file for the supplier and a query for Téo. A beautiful drawing with no list behind it becomes nothing.

Those who disagree have a good argument. Keeping a grammar takes discipline, and almost every team already has free drawings that "work". If nobody derives, compares or reuses, the list is work with no use. The honest answer is a test: in the last six months, how many times did somebody need to answer "what else uses this?" and had to ask around? If it was twice, draw freely. If it was twenty times, start the list.

## Open questions
::: aberto Do the arrows get in the way more than the icons?
The only experiment we found on this language with comprehension by concept measured boxes [@spence2021, p. 287]. The study in the previous part is a beginning. **What would change the lesson:** if the key does not help at all, the advice becomes to write sentences and give up the arrow for people who read only once.
:::
::: aberto Does postponing the decision help the project or hide the conflict?
Version 4 allows you not to say whether a process belongs to people or to a machine, and the author presents this as a gain [@lankhorst2026]. We did not find a study of the effect on the people affected. **How to investigate:** in automation projects, compare views with and without the note "who decides and when", and measure at what moment the departments found out. **Threat:** those who agree to write down the doubt may already talk more.
:::
::: aberto Who should look after the extensions that the standard did not take in?
Thirteen of the 22 extensions studied were left with no counterpart in version 4 [@rod2026]. Each organisation can create its own, and two drawings with different extensions stop understanding each other. **How to investigate:** compare the extensions within one sector, such as health, and see how much coincides. **Threat:** published extensions are those of researchers, and not of those who operate.
:::

## What would make this lesson change its advice
- If your readers already know the notation, use it without guilt. The difference measured belongs to people who have not studied it.
- If the question is always about a single system, C4 answers with less study.
- If the tool starts to ask, at each "serves", *"who stops if this stops?"*, reading aloud loses half its purpose. The other half is the conversation.

## Four sentences to take away
1. Grammar checks the sentence; only people check the truth.
2. The serving arrow points to whoever receives the help, and the machine does not notice when it is reversed.
3. Write at the foot what exists and does not appear.
4. A box with no owner is a message to somebody. Write who decides, and when.
