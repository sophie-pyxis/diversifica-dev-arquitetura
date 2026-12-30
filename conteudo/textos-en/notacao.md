# ideia
## A notation is an agreement, and the drawing keeps half of it
The workshop of the first pass had four drawings and four ideas. The trouble was between the two. It is worth separating the pieces, because each one breaks in its own way.

::: definicao Visual notation, in this lesson
A **notation** brings together three things. A set of **symbols**: shapes, colours, lines. A set of **meanings**: service, queue, database, alert. And an **agreement** saying which symbol stands for which meaning. The sheet shows only the symbols. The agreement lives in the key, in the memory of whoever drew it, or in the group's custom.
:::

When the agreement lives only in Samir's memory, the sheet is incomplete and looks complete. That is the most common situation, as the part "Predict" will show with numbers.

The ideal is a one-to-one correspondence. It fails in four ways, and not in only one.

```svg alt="Four rows linking rectangles, which are symbols, to circles, which are meanings: one to two, two to one, a loose rectangle and a loose circle" legenda="Rectangle: symbol. Circle: meaning. The agreement is whole when each rectangle has one circle and each circle one rectangle."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Four ways to break the agreement</text><text x="24" y="50" font-size="15" fill="#a9b7c6" text-anchor="start">symbol</text><text x="150" y="50" font-size="15" fill="#a9b7c6" text-anchor="start">meaning</text><path d="M60 88L170 73" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M60 88L170 103" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><rect x="34" y="78" width="26" height="20" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="180" cy="73" r="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="180" cy="103" r="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="206" y="85" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Overload</text><text x="206" y="105" font-size="15" fill="#a9b7c6" text-anchor="start">one symbol, two meanings</text><path d="M60 135L170 150" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M60 165L170 150" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="34" y="125" width="26" height="20" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="34" y="155" width="26" height="20" rx="4" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><circle cx="180" cy="150" r="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="206" y="147" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Redundancy</text><text x="206" y="167" font-size="15" fill="#a9b7c6" text-anchor="start">two symbols, one meaning</text><rect x="34" y="202" width="26" height="20" rx="4" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="206" y="209" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Excess</text><text x="206" y="229" font-size="15" fill="#a9b7c6" text-anchor="start">symbol with no meaning</text><circle cx="180" cy="274" r="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="206" y="271" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Deficit</text><text x="206" y="291" font-size="15" fill="#a9b7c6" text-anchor="start">meaning with no symbol</text></svg>
```

**Overload** is the failure in the workshop's key: blue rectangle for service and for alert. **Redundancy** is the opposite: half the team draws a queue as a bar, half as a pipe, and the reader looks for a difference that does not exist. **Excess** is the cloud icon someone added "to look nice", which makes the reader ask what it means. **Deficit** is the most treacherous. There is an important idea, such as "this service belongs to another company", and no symbol for it. Nobody complains about a missing symbol.

The classification comes from an older field, which compared modelling languages with the concepts they should express. Daniel Moody brought it to the look of symbols and made it the first of his principles. The summary we use here is by Agnes Koschmider and colleagues [@koschmider2018, p. 4].

## The philosopher who had already done the check
In 1968, without a thought for software, Nelson Goodman asked what separates a musical score from a painting. Both are marks on paper. Why can an orchestra play **the same** work from a score, while nobody can repeat a painting from another one?

His answer is a list of requirements for a set of marks to be, in fact, a notation [@giovannelli2017, section 3]. In the workshop's language:

- **Each mark belongs to one symbol only.** A scribble cannot be queue and service at once.
- **You can always decide which symbol the mark belongs to.** Between one blue and a slightly lighter blue there are infinitely many blues. If each stood for something, nobody would know where they were.
- **Each symbol points to one kind of thing,** and two symbols do not point to the same one.
- **You can always decide which symbol fits each thing.** If a component is "half service, half database", the notation gets stuck.

The first two are about marks. The others are about meaning. Forty years before Moody, clarity and distinction were already there, with an addition that diagram guides forget: the fourth requirement is about the **world**, not about the drawing. When two people cannot decide whether a box is a service or a database, changing the symbol does not help. What is missing is a definition of the types.

English fails that list, and is excellent for conversation. A "bank" holds money and also holds back a river. Goodman did not say that all communication should be notation. He said what you gain when it is: two people, far from each other, arrive at the same work. That is what we ask of a diagram that goes on the wall.

## From maps to software: where the principles came from
The concern is old in cartography. In the 1960s the Frenchman Jacques Bertin published a theory of graphic signs in maps and diagrams. He listed the **visual variables**, the things you can change in a mark: position, in two directions, and also shape, size, colour, lightness, orientation and texture. Each serves one kind of information. Shape separates categories. Size shows quantity. Using the wrong one confuses, even with a key [@genon2016, p. 4].

Computing took a long time to use this. Engineers argued for years about the **meaning** of a symbol and chose its look in an afternoon. In 2009 Moody published a proposal to change that: nine principles for designing notations, drawn from theory and evidence in several fields. He called it the "physics" of notations, because it deals with what the eye perceives and not with logic [@moody2009].

The idea caught on. One of the works that test it counts more than 1,250 citations [@elattar2022]. Another line, the *cognitive dimensions* of Thomas Green and Marian Petre, offers broad questions for assessing any notation, from programming languages to diagrams. Researchers at the University of Namur observe that the two share a weak point: they bring no detailed procedure for applying them [@genon2016, p. 2]. Keep that sentence. It returns in the part "Break it on purpose".

## The nine principles, in the workshop's language
The list below follows the summary by Koschmider and colleagues [@koschmider2018, p. 4-5]. The last column is ours.

| Principle | What it asks for | On the workshop wall |
|---|---|---|
| Semiotic clarity | One symbol, one meaning | Alert cannot look the same as Workshop |
| Perceptual discriminability | Symbols that differ clearly | Shape and colour change together |
| Semantic transparency | The look suggests the meaning | Cylinder for a database, not for a queue |
| Complexity management | Divide what is too large | One sheet per subject |
| Cognitive integration | Link one sheet to another | The same name on both |
| Visual expressiveness | Use several visual variables | Shape, line and colour, not only colour |
| Dual coding | Text next to the symbol | "queue" written on the bar |
| Graphic economy | Few symbols | Four, not fourteen |
| Cognitive fit | Different notations for different audiences | One for Edu, another for programmers |

Two of them belong to other lessons. Dividing the figure is the subject of [aula:umponto] and [aula:c4]. Adapting to the audience is the subject of [aula:doisdesenhos]. Here we keep those that deal with the symbol itself.

Read the middle column as if looking for a fight, because there is one. Expressiveness asks for more variation. Economy asks for fewer symbols. Transparency asks for detailed pictures. Discriminability prefers clean shapes. A list of principles does not say which one yields when two collide.

## What C4 decides and what it leaves to you
Anyone who has studied [aula:c4] may think that notation is already settled. It is not, and on purpose. The model's official page says that it does not dictate a notation. The blue and grey boxes in the examples are not a rule [@brownc4].

What it recommends is almost a checklist of this lesson. Every diagram has a title and a key. Every element carries its type in writing and a short description. Every line has a single direction and a label that matches it. Colour should be used consistently, with black and white printers and people who cannot tell certain colours apart in mind. And the key also applies to those who use UML or ArchiMate, because not everyone knows those symbols [@brownc4].

Compare it with the nine principles. C4 bets on **text** and on **few types**, and gives up self-explaining symbols. It is a choice, with a gain and a price. The winners are people who draw in any tool and people who read in grey. The losers are those who look from afar: a wall of rectangles with words looks like a wall of rectangles. Adding one shape per type respects the model and gives the distance back.

## Three questions, at three moments
Much of the confusion about a "good symbol" goes away when you ask **at what moment** of reading it has to work.

1. **Telling apart.** "Are these two of the same type?" It happens in a fraction of a second, before any key. It depends on difference between symbols.
2. **Guessing.** "What could this be?" It happens at the first meeting. It depends on likeness to the world or on custom.
3. **Remembering.** "What was it again?" It happens in the second week. It depends on how many symbols there are, on use and on someone having explained why.

A symbol can do well at one moment and badly at another. The rectangle with "queue" written on it is guessed by anyone who reads English, and cannot be told apart from a distance. The abstract shape that nobody guesses may be the fastest to find once learned. When two people disagree about a symbol, they are usually answering different questions.

## Likeness, trace and convention
There is a useful division for the second moment, guessing. The philosopher Charles Peirce separated signs by their relation to what they represent. The **icon** resembles the thing: an envelope for a message. The **index** has a direct link with it: smoke for fire, an alarm light switched on by the fault itself. The **symbol**, in his sense, works by convention: the word "queue", the diamond for a decision.

Over the years, Peirce came to suspect that pure cases are rare, and that almost every icon is partly convention [@atkin2022, section 3]. The cylinder is the perfect example. It resembles an old storage disk. People born after those disks learned the cylinder as a convention and never saw the thing it imitates.

The consequence is practical. "Use icons that look like the thing" assumes that the person knows the thing. When the diagram is about queues, contracts and events, the thing has no appearance. What is left is convention, and convention is taught. That is why a key is not a sign of failure.

## What this lesson does not cover
Contrast between text and background, with the WCAG sums, is in [aula:contraste]. Which form the eye **measures** most precisely is in [aula:precisaovisual] and in [aula:eixo]. Here nobody measures: the question is about **identity**. "What thing is this?" is different from "how much is this?", and the two call for different variables. The arrangement of boxes and arrows is in [aula:cruzamentos].

# imagine
## Where the jars of salt and sugar get it right
The kitchen comparison has a virtue worth spelling out. Salt and sugar **look** the same once the jars are open. The symbol is needed precisely because the thing does not introduce itself. With software it is worse: nobody has ever seen a message queue. All the reader has is the drawing.

It is also right about the broken light. A channel fails without warning. The jar with a different shape keeps working because the hand took the place of the eye. The part "Watch it unfold" turns that into a rule you check by counting.

## Where they mislead
In the kitchen, the mistake shows up at the first spoonful. In a diagram, Samir and Rute argue for half an hour about different boxes, and may leave the room **in agreement**. A symbol with two meanings does not produce a shock. It produces a false agreement, which shows up only when someone builds the wrong thing.

The kitchen also has two jars. A notation has ten, twenty, and they live together on the same sheet. With two, any difference will do. With twenty, each new symbol has to differ from **all** the others, and the room for differences runs out. How many fit is a sum, and we are going to do it.

Finally, the cook knows his own jars. The person who arrived today does not. Whoever chose the symbols is their worst judge, because they can no longer not know. Researchers call this the curse of knowledge, and there is a whole experiment on how large it is.

# preveja
## We predict that the key is there, and it almost never is
Think of the coloured diagrams you saw last month. How many explained what each colour meant? Most people answer "about half".

Yosser El Ahmar counted. In her doctoral thesis, at the University of Lille, she examined more than 3,500 UML diagrams from open projects. About a fifth of them had deliberate visual variation, almost always in colour. Among those that varied colour, **4%** had a key or any explanation. And 14% of those keys no longer matched the drawing [@elahmar2018, p. 20-21].

```svg alt="Twenty-five sheets with coloured boxes; only one has the green outline of a sheet with a key" legenda="Proportion found by Yosser El Ahmar in open-source projects. Look for the sheet with a key and notice how long it takes."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Of 25 diagrams with colour, one explains it</text><rect x="22" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="27" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="40" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="27" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="63" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="68" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="81" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="68" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="104" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="109" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="122" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="109" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="145" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="150" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="163" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="150" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="186" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="191" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="204" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="191" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="227" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="232" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="245" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="232" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="268" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="273" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="286" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="273" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="309" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="314" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="327" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="314" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="350" y="44" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="355" y="50" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="368" y="50" width="9" height="8" rx="1" fill="#f472b6"/><rect x="355" y="64" width="9" height="8" rx="1" fill="#facc15"/><rect x="22" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="27" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="40" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="27" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="63" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="68" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="81" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="68" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="104" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#34d399" stroke-width="3"/><rect x="109" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="122" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="109" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="121" y="112" width="11" height="11" rx="1" fill="#34d399"/><rect x="145" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="150" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="163" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="150" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="186" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="191" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="204" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="191" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="227" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="232" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="245" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="232" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="268" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="273" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="286" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="273" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="309" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="314" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="327" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="314" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="350" y="92" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="355" y="98" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="368" y="98" width="9" height="8" rx="1" fill="#f472b6"/><rect x="355" y="112" width="9" height="8" rx="1" fill="#facc15"/><rect x="22" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="27" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="40" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="27" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="63" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="68" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="81" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="68" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="104" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="109" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="122" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="109" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="145" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="150" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="163" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="150" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="186" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="191" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="204" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="191" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="227" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="232" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="245" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="232" y="160" width="9" height="8" rx="1" fill="#facc15"/><rect x="268" y="140" width="32" height="36" rx="4" fill="#17202c" stroke="#46566a" stroke-width="1.5"/><rect x="273" y="146" width="9" height="8" rx="1" fill="#6aaeff"/><rect x="286" y="146" width="9" height="8" rx="1" fill="#f472b6"/><rect x="273" y="160" width="9" height="8" rx="1" fill="#facc15"/><text x="16" y="206" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">green: has a key (4%)</text></svg>
```

The author also interviewed eight practitioners. Most said that they add a key, or would like to [@elahmar2018, p. 19]. The distance between what is said and what is published is the useful part of the finding. Nobody is against keys. A key is the last item on the list, and the deadline comes first.

One caution in reading this. The sample is of public repositories, and nine in every ten diagrams were class diagrams. We do not know whether companies' internal documents do better.

## We predict that experts design better symbols
Who should choose the symbols of a notation: a committee that has mastered it, or a hundred economics students who have never seen it? The professional answer is the committee.

Patrice Caire, Nicolas Genon, Patrick Heymans and Moody tested it. They asked 104 untrained students to draw nine concepts of a requirements language called i*. Then they showed symbols, without a key, to another 65 people and asked them to guess the meaning.

```svg alt="Bars of correct guesses: 17.4% for the original, 38.9% for the one redone by principles, 41.7% for the best rated and 67.4% for the most drawn, with a line at 67%" legenda="Mean correct guesses by 65 people who had never seen the i* notation. The principles doubled the score. Lay people, with the most common drawing, almost quadrupled it."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Who guesses the symbol without a key</text><text x="16" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">original, by experts</text><rect x="16" y="63" width="53.94" height="22" rx="3" fill="#fb8b8b"/><text x="77.94" y="79" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">17.4%</text><text x="16" y="110" font-size="15" fill="#a9b7c6" text-anchor="start">redone by principles</text><rect x="16" y="117" width="120.59" height="22" rx="3" fill="#facc15"/><text x="144.59" y="133" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">38.9%</text><text x="16" y="164" font-size="15" fill="#a9b7c6" text-anchor="start">best rated by lay people</text><rect x="16" y="171" width="129.27" height="22" rx="3" fill="#6aaeff"/><text x="153.27" y="187" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">41.7%</text><text x="16" y="218" font-size="15" fill="#a9b7c6" text-anchor="start">most drawn by lay people</text><rect x="16" y="225" width="208.94" height="22" rx="3" fill="#34d399"/><text x="236.94" y="241" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">67.4%</text><path d="M223.7 44L223.7 262" fill="none" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><text x="219.7" y="280" font-size="15" fill="#e6edf3" text-anchor="middle">67%: threshold used</text></svg>
```

The original symbols, created by experts, were guessed 17% of the time. With nine options, chance gives 11%. The same concepts redrawn following Moody's principles rose to 39%. The most common drawings among lay people reached 67% [@caire2013, p. 5].

The second surprise is in the middle bar. Other lay people **voted** for the best drawing of each concept. The winning set stayed at 42%, well below the most frequent drawings. What people think is best was not what worked best [@caire2013, p. 6]. The lesson [aula:cruzamentos] brings the same mismatch with metro maps.

## We predict that pictures are a universal language, and they are not
A team at the Federal University of Sergipe, in Brazil, showed 116 people aged 60 to 90, in the city of Aracaju, fifteen pictures giving guidance about medicines. They come from an official set in the United States, made to do without words. The criterion came from an international standard for signs: at least 67% correct.

**One** picture passed, with 68%. The other fourteen did not. There was a picture that nobody got right. Age, income and schooling changed the chance of a correct answer for some of them [@barros2014].

Another study took symbols from malaria tests to 293 health workers in Belgium, the Democratic Republic of the Congo, Cambodia and Cuba. They were symbols from a standard, used by people who work with them. Of eighteen, only three passed 67% overall. The one for biological risk was recognised by 94% in Cuba and by 8% in the Congo [@hermans2011].

The right prediction is: **a picture without a word works for those who already know the picture.** What looks "natural" in a symbol is somebody's training. That goes for the cylinder. It looks like a database because you have already seen a hundred of them, not because databases are round.

## We predict that text is enough, and colour saves two seconds
After so much suspicion of colour, many people conclude that it is decoration. El Ahmar tested that too. Ninety-five people looked for classes of a certain type in diagrams. The type appeared in three ways: background colour, border colour or a written word.

The mean time of those who got it right was 9.0 seconds with background colour, 9.6 with border colour and 11.0 with text [@elahmar2018, p. 119]. Correct answers were similar: 431, 416 and 411, out of 475 possible for each way. Colour saved about 18% of the time, and accuracy barely changed.

The two halves of the lesson fit together. Colour is a good **accelerator** and a terrible **sole carrier**. Whoever removes it loses speed. Whoever depends on it alone loses the information when the printer fails.

::: experimento The covered key
Take one of your team's diagrams. Cover the key, if there is one. Ask someone from another area to say what each kind of symbol and each kind of arrow is. Write down the answers without correcting. Then uncover the key. Count how many meanings the person got right, how many wrong and, above all, how many wrong **with certainty**. Those are the symbols to change first.
:::

# rodar
## The rule of two differences is a code that survives failures
The lesson's sentence asks for "at least two differences between symbols". Why two, and not three? There is an exact answer, borrowed from the theory that protects messages against noise.

Describe each symbol by a list: shape, colour, line. Workshop is (rectangle, blue, solid). The **distance** between two symbols is the number of positions in which the lists differ. Workshop and Queue, in the first version, are at distance 1. Workshop and Alert, at distance 0. Moody calls this count visual distance [@koschmider2018, p. 4].

A printer without colour erases one position from all the lists at once. Let us call each position a **channel**.

::: teorema How many failures the notation can take
The symbols all stay distinct after the loss of **any** $k$ channels if, and only if, the smallest distance between two of them is at least $k+1$.
:::

::: demonstracao
Suppose the smallest distance is $k+1$ or more. Take two symbols. They differ in at least $k+1$ channels. Losing $k$ channels erases at most $k$ of those differences. One is left, and the two stay distinct.

Now suppose two symbols are at distance $d \le k$. Choose to lose exactly the $d$ channels in which they differ, plus any others until you reach $k$. The two become the same. So the notation cannot take the loss of any $k$ channels.
:::

With $k = 1$, the rule is distance 2. **Two differences protect against the loss of one channel, whichever it is.** That is the lesson's rule, now with its reason. A single difference, however vivid, does not protect against its own loss. Three would protect against two failures at once: a grey copy read by someone too far away to see the dashed line.

The program checks the workshop before and after the repair.

```python rodar
from itertools import combinations

before = {
    "Workshop": ("rectangle", "blue", "solid"),
    "Queue": ("rectangle", "green", "solid"),
    "Database": ("cylinder", "green", "solid"),
    "Alert": ("rectangle", "blue", "solid"),
}
after = {
    "Workshop": ("rectangle", "blue", "solid"),
    "Queue": ("bar", "purple", "solid"),
    "Database": ("cylinder", "green", "solid"),
    "Alert": ("rectangle", "yellow", "dashed"),
}
channels = ["shape", "colour", "line"]


def distance(a, b, lost=None):
    return sum(x != y for i, (x, y) in enumerate(zip(a, b)) if i != lost)


def report(name, symbols):
    pairs = list(combinations(symbols, 2))
    smallest = min(distance(symbols[a], symbols[b]) for a, b in pairs)
    print(f"{name}: smallest distance {smallest}")
    for i, channel in enumerate(channels):
        same = [f"{a}-{b}" for a, b in pairs if distance(symbols[a], symbols[b], i) == 0]
        print(f"  without {channel}: {', '.join(same) or 'none'}")


report("before", before)
report("after", after)
```

Notice the first line of "without shape". Queue and Database would also be confused if shape disappeared, in a thumbnail for example. The first pass did not see that pair, because the constraint there was colour. The smallest distance sees every pair and every failure at once.

## How many symbols fit
Demanding two differences costs room. With four shapes and four colours there are 16 combinations. How many can you use?

```svg alt="Grid of four shapes by four colours, with the four cells on the diagonal lit" legenda="Two symbols in the same row share a shape; in the same column, a colour. Only those sharing neither row nor column stay distinct if one of the two disappears."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">16 combinations, 4 safe ones</text><text x="134" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">blue</text><text x="208" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">green</text><text x="282" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">purple</text><text x="356" y="54" font-size="15" fill="#a9b7c6" text-anchor="middle">yellow</text><text x="16" y="91" font-size="15" fill="#e6edf3" text-anchor="start">box</text><rect x="100" y="63" width="68" height="44" rx="8" fill="#1c2a3a"/><rect x="112" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#6aaeff" stroke-width="2.8"/><rect x="186" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="260" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="334" y="73" width="44" height="24" rx="2" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><text x="16" y="139" font-size="15" fill="#e6edf3" text-anchor="start">bar</text><rect x="112" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M122 121v24M146 121v24" fill="none" stroke="#46566a" stroke-width="1.3"/><rect x="174" y="111" width="68" height="44" rx="8" fill="#1c2a3a"/><rect x="186" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#34d399" stroke-width="2.8"/><path d="M196 121v24M220 121v24" fill="none" stroke="#34d399" stroke-width="2.8"/><rect x="260" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M270 121v24M294 121v24" fill="none" stroke="#46566a" stroke-width="1.3"/><rect x="334" y="121" width="44" height="24" rx="0" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M344 121v24M368 121v24" fill="none" stroke="#46566a" stroke-width="1.3"/><text x="16" y="187" font-size="15" fill="#e6edf3" text-anchor="start">cylinder</text><path d="M116 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="134" cy="171" rx="18" ry="4" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><path d="M190 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="208" cy="171" rx="18" ry="4" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="248" y="159" width="68" height="44" rx="8" fill="#1c2a3a"/><path d="M264 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#c084fc" stroke-width="2.8"/><ellipse cx="282" cy="171" rx="18" ry="4" fill="#17202c" stroke="#c084fc" stroke-width="2.8"/><path d="M338 171v20a18 4 0 0 0 36 0v-20" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="356" cy="171" rx="18" ry="4" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><text x="16" y="235" font-size="15" fill="#e6edf3" text-anchor="start">oval</text><ellipse cx="134" cy="229" rx="23" ry="12" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="208" cy="229" rx="23" ry="12" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><ellipse cx="282" cy="229" rx="23" ry="12" fill="#17202c" stroke="#46566a" stroke-width="1.3"/><rect x="322" y="207" width="68" height="44" rx="8" fill="#1c2a3a"/><ellipse cx="356" cy="229" rx="23" ry="12" fill="#17202c" stroke="#facc15" stroke-width="2.8"/></svg>
```

Four. If two symbols were in the same row, they would share a shape and have only one difference. The same goes for the column. The general case has a ceiling that is quick to work out, known in coding theory as the Singleton bound.

::: teorema The notation's ceiling
Suppose channels with $q_1 \le q_2 \le \dots \le q_n$ options. If all symbols are at distance at least $d$ from each other, then their number is at most $q_1 q_2 \cdots q_{n-d+1}$, the product of the $n-d+1$ **smallest** amounts.
:::

::: demonstracao
Erase from the lists the $d-1$ channels with the most options. Each pair of symbols loses at most $d-1$ differences and had at least $d$. They stay distinct. That leaves $n-d+1$ channels, with $q_1 \cdots q_{n-d+1}$ possible combinations. Distinct symbols cannot outnumber the combinations.
:::

With four shapes, three colours and two kinds of line, and distance 2, the ceiling is $2 \times 3 = 6$. There are 24 possible combinations and only 6 fit safely. One symbol more forces some pair to have a single difference.

Two lessons come out of the sum. First: **the channel with the most options does not help on its own.** Swapping four colours for forty does not raise the ceiling, because it is the one erased in the proof. What helps is widening the poor channels or adding a new one. Second: there is an almost unlimited channel, the **written word**. With the type written in every box, each pair of symbols gains a difference. That is why the lesson's cheapest advice is also its strongest.

::: limite What the sum assumes
It treats every difference as equal. Blue and green count as much as blue and white, and they should not. It also assumes that the person sees all the channels that have not failed. The rule is a design check. Testing with people is still necessary.
:::

## The same sum with grey ink
In the first-pass challenge, the contrast between the workshop's blue and green came to 1.2. You can do the same for each pair of colours in your palette. The program converts each colour into the WCAG measure of light and compares the pairs. The reference of 3 is what WCAG asks for in graphical parts needed for understanding, against the neighbouring colour [@wcag1411].

```python rodar
from itertools import combinations

colours = {
    "blue": "6aaeff",
    "green": "34d399",
    "purple": "c084fc",
    "dark blue": "1d3557",
    "yellow": "facc15",
}


def light(code):
    parts = [int(code[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    lighter, darker = sorted((light(a), light(b)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


for name, h in colours.items():
    print(f"{name:12} light {light(h):.2f}")
print()
for a, b in combinations(colours, 2):
    c = contrast(colours[a], colours[b])
    print(f"{a:12}{b:12}{c:5.1f}  {'passes' if c >= 3 else 'no'}")
```

Only the pairs with dark blue pass. The other four colours are all of medium lightness: pleasant together on screen and almost twins in grey. It is a common trap. People who build a "harmonious" palette tend to equalise lightness without noticing, and erase the very thing that would survive copying.

The printer is not the only case. A review of studies with large populations estimates red-green deficiency at about 8% of men and 0.4% of women of European origin, and between 4% and 6.5% of men of Chinese and Japanese origin [@birch2012]. At 8%, the chance of at least one such person among eight men is $1 - 0.92^8$, about 49%. Samir worked with Edu for years without knowing. It was the expected case, not the rare one.

The limit of the sum matters too. WCAG contrast measures lightness. It does not simulate Edu's sight. A pair may pass here and still be uncomfortable for someone, or fail and be distinct to those who see all colours. Use the sum to rule out bad pairs, and ask the people.

## Arrows are symbols too
Almost every conversation about notation is about boxes. Arrows are usually worse. In the same diagram, an arrow from A to B may mean:

- A **calls** B;
- the **data** goes from A to B;
- A **depends** on B;
- A comes **before** B in time;
- whoever looks after A **asks** something of whoever looks after B.

Often two of those readings point in **opposite** directions. The screen looks up the orders service: the call goes from the screen to the service, and the data goes from the service to the screen. One person draws the call, another reads the data, and both think the figure is clear. It is overload with the sign reversed.

The distance sum works for lines in the same way. A line has few channels: dash, thickness, head, colour and text. Dash and head are the ones that best survive copying. Text is the only one that states the **sense**. "Looks up orders" leaves no doubt about who starts. If the figure has to separate call, event and load, the lesson [aula:assincc4] works on the symbols for each.

A short rule avoids most of the damage: **one figure, one meaning for the arrow.** Write it in the key: "the arrow leaves whoever starts the call". Whoever needs to show the flow of data makes another figure.

## Make your notation in an hour
The route gathers what we have seen. The order is the lesson's.

1. **List the meanings, without drawing.** What kinds of thing and of link does the figure have to separate? Cut those that change no decision.
2. **Count.** More than six or seven? Go back to step 1 or split the figure.
3. **Ask where the figure will live.** Wall, projector, phone, screen reader, copied document. Note which channels may fail.
4. **Give shape to what matters most.** The type of box goes into shape. The state, into the outline. Colour repeats one of the two.
5. **Write the type in every box** and the verb on every arrow.
6. **Check the distance** in every pair. Less than 2? Change it.
7. **Make the key now**, before the boxes, and put it on the same sheet. Only with what appears in the figure.
8. **Test it with three outsiders**, as in the next sections.

## The key that answers
Most keys are a list of symbols in order of appearance. The method of Nicolas Genon and colleagues, taken from cartography, asks for more [@genon2016, p. 3-5]. Adapted to the workshop:

1. **A title that states the subject and the limit.** "Orders of the Augusta Street shop, March 2026". Without it the reader does not know what was left out.
2. **Symbols grouped by the question they answer.** One group "what kind of thing is it?", with shape. Another "whose is it?", with outline. Another "how do they talk?", with line. Each group has a name.
3. **One channel per group.** If shape states the type, it states nothing else.
4. **Only what appears on the sheet.** A standard key with twenty items, five of them used, sends the reader looking for what does not exist.
5. **What is free, declared as free.** "The size of the boxes has no meaning."

The second step does a hidden service. By naming the group, you find out whether its symbols really answer the same question. "Service, database, critical" is not a group: the first two are types, and the third is a state. It is the moment to notice that "critical" needs another channel, because a database can be critical too.

## Before the key, the question
The workshop's sheet now has shape, text and a key. Even so, one morning in April, Edu stops in front of it and asks: "fine, and what do I do with this?".

In the author's practice, every figure carries three lines with it: the **question** it answers, **how to read** it and what to **conclude**. For the workshop wall:

- **Question:** the order has stopped. Whose turn is it?
- **How to read:** follow the arrow. The bar with divisions is a queue: each division is waiting for someone.
- **Conclusion:** it is almost always the Workshop's turn. The Queue does not move by itself.

The key says what the symbol means. The question says **what the sheet is for**, and so it helps to choose the symbols. If the question is "whose turn is it?", the missing symbol is the one for the person responsible, and the one for the database could go. If the question does not fit in one sentence, the figure is doing too much work. "Whose turn is it, and what does each part cost?" makes two sheets.

C4 asks for a title on every diagram, with its type and subject, and a key [@brownc4]. That identifies the sheet. The question is an extra request, from the author, and the two live together: the title at the top, the question right below.

### The drawing is Samir's, and the question is Edu's
Rute proposes changing three symbols to answer Edu's question. Samir says: "we have already been through this, it is fine". He spent two evenings on the new version.

It is tempting to read attachment. There is indeed an effect like that. In four studies, Michael Norton, Daniel Mochon and Dan Ariely saw people place more value on what they had put together themselves, boxes, origami and bricks, and **expect others to agree**. The effect vanished when the piece was left incomplete or was taken apart [@norton2011]. We read the abstract. These are objects, and not diagrams.

But the effect describes people on average, and proves nothing about Samir. He has reasons too: the team took a month to learn today's symbols, and each change costs that again. And the study applies to Rute, who likes **her** proposal. Whoever uses the word "attachment" for the other person tends to forget that part.

| route | gains | loses |
|---|---|---|
| Rute redoes it and sticks it on top | the sheet improves today | Samir stops looking after it, and the next change will have nobody to make it |
| leave it as it is | peace and familiar symbols | Edu goes on asking |
| test both with the same question | an answer that is nobody's taste | an afternoon, and someone will lose |

They run the test. They put the two sheets in front of four people from the shop, with the question "order 31 has stopped, whose turn is it?", and count correct answers and time. The rule comes **first**: if it is a tie, the familiar one stays, because changing has a cost. Rute's wins on one symbol, the one for the turn, and loses on the other two. The new sheet joins the two, and the footer says "Samir, Rute and Edu". Edu is there because the question is his. Four people reveal a large problem and measure nothing precisely.

The cost that remains is Samir's. He saw part of his work lose in front of his colleagues. Rute speaks to him afterwards, with no false comfort: "two of the three symbols I wanted to change were worse than yours".

::: exercicio Write the three lines
Take a diagram that is on a wall or in a document of yours. Write the question, how to read it and the conclusion. Then show someone the figure alone, without the three lines, and ask them to say what question it answers.
:::
::: solucao
There is no single answer. Three results are common. The person says your question: the figure works. The person says another: theirs may be better, and it is worth a conversation. The person says "it shows the system": the figure answers nothing in particular.

**Marking, from 0 to 5.** The question fits in one sentence and there is someone who asks it (2). "How to read" names only one symbol, the most confusing (1). The conclusion could be false (1). The result of the test was written down, even against you (1).
:::

**One step up.** A principal takes care that arguments about taste become tests with a rule written beforehand. A director looks at something else: who, in that room, can say that the drawing by the longest-serving colleague does not help, and what happens to that person afterwards.

## The guessing test, with a score
Show one symbol at a time, without a key, and the list of possible meanings. The person chooses one. That is how public signs are tested. The plain share of correct answers hides something: being wrong in scattered ways is different from being wrong **together**. Caire and colleagues proposed a score that goes from $-1$ to $1$ [@caire2013, p. 5-6]:

$$ T = \pm \frac{f_{\max} - n/s}{n - n/s} $$

Here $n$ is the number of answers, $s$ the number of options and $f_{\max}$ the count of the most chosen answer. The sign is positive if the most chosen is the right one, and negative if it is another. Zero is chance. Negative is the dangerous case: the symbol teaches the **wrong** meaning.

The example uses invented answers from 12 people for the workshop's symbols.

```python rodar
options = ["service", "queue", "database", "alert"]
answers = {
    "service": [5, 3, 1, 3],
    "queue": [1, 9, 1, 1],
    "database": [0, 1, 11, 0],
    "alert": [7, 1, 0, 4],
}


def transparency(right, counts):
    n, s = sum(counts), len(counts)
    largest = max(counts)
    score = (largest - n / s) / (n - n / s)
    hit = counts[options.index(right)] == largest
    return score if hit else -score


print("symbol  correct  transparency")
for symbol, c in answers.items():
    share = c[options.index(symbol)] / sum(c)
    score = transparency(symbol, c)
    print(f"{symbol:8}{share:8.0%}{score:12.2f}")
```

Service and alert have similar shares of correct answers, 42% and 33%, and opposite scores. Service is weak. Alert is **lying**: seven people in twelve saw a service in it. The first is solved with a key. The second needs another drawing, because the key would have to fight the first impression.

## How many people does it take to test a symbol?
It depends on what you want to decide. A symbol that eight people out of twelve get right scores 67% in the test. The real proportion, for similar people, lies between 39% and 86%, with the usual confidence of 95%. Twelve people do not prove that it passed.

Now the other side. If one in twelve gets it right, the real proportion lies between 1% and 35%. Twelve people are more than enough to **fail** it. With three you can already see a disaster: a good symbol, which 85% would understand, makes two or more get it wrong about 6% of the time. If two out of three got it wrong, suspect the symbol and not bad luck.

| I want to know | People | What the result allows |
|---|---|---|
| Is there a disastrous symbol? | 3 to 5 | Changing the worst ones |
| Which of two drawings is better? | 20 to 30 per drawing | Seeing only large differences |
| Does the symbol pass 67%? | 100 or more | Claiming it with some margin |

With 67 correct out of 100, the interval still goes from 57% to 75%. The numbers in the table are the lesson's, from this sum. A team is almost always in the first row, and that is good news: the most useful test is also the cheapest.

# linhas
## What has been tested, principle by principle
Moody drew the principles from theories of perception and from studies in other fields. That gives them a good starting point. It does not make them tested **on software diagrams**. The table separates what we found measured in people from what we found only as argument.

| Principle | Test with people that we read | What appeared |
|---|---|---|
| Semiotic clarity | Yes, 136 people | Failures affect comprehension, effort and time [@figl2013b] |
| Perceptual discriminability | Yes, 136 and 154 people | Helps accuracy [@figl2013; @figl2013b] |
| Semantic transparency | Yes, opposite results | Helps people recognise symbols [@caire2013]; did not change accuracy on processes [@figl2013] |
| Visual expressiveness | Yes, with colour | Colour speeds up the search [@elahmar2018] |
| Dual coding | In part | Explaining the reason for the symbol helps memory [@caire2013] |
| Graphic economy | Not on this subject | Argument from memory |
| Complexity management, integration, cognitive fit | Not in this search | Belong to other lessons |

The table is the lesson's and covers only what we read. Koschmider and colleagues made the broadest survey for process languages: 14 related works, and the conclusion that they confirm the principles and call for more precise definitions [@koschmider2018, p. 14-15].

The two studies that seem to contradict each other deserve to be opened.

## One experiment on each side
**In favour of self-explaining symbols.** In the last of the five studies by Caire and colleagues, 83 people first learned a set of symbols and then identified them, without looking. Those who learned the originals were wrong 16% of the time. Those who learned the most common drawings among lay people were wrong 3%. The transparency of each symbol, measured in the previous study, predicted 43% of the variation in recognition [@caire2013, p. 7].

**Against, or almost.** Kathrin Figl, Jan Recker and Jan Mendling gave 154 students process models with four sets of symbols for the decision points. The questions were about the **behaviour** of the process: can this happen before that?

```svg alt="Weight bars: knowing how to model 0.14; distinct symbols 0.09; symbol that pops out 0.09; attractive symbol 0.04; self-explaining symbol minus 0.02" legenda="Standardised coefficients from Figl, Recker and Mendling. The two in grey cannot be told from zero. All together they explain 15% of the variation in accuracy."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">What weighed on accuracy, in 154 people</text><text x="16" y="61" font-size="15" fill="#e6edf3" text-anchor="start">knowing how to model</text><rect x="212" y="46" width="126" height="22" rx="3" fill="#6aaeff"/><text x="346" y="62" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">0.14</text><text x="16" y="99" font-size="15" fill="#e6edf3" text-anchor="start">distinct symbols</text><rect x="212" y="84" width="81" height="22" rx="3" fill="#34d399"/><text x="301" y="100" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0.09</text><text x="16" y="137" font-size="15" fill="#e6edf3" text-anchor="start">symbol that pops out</text><rect x="212" y="122" width="81" height="22" rx="3" fill="#34d399"/><text x="301" y="138" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0.09</text><text x="16" y="175" font-size="15" fill="#e6edf3" text-anchor="start">attractive symbol</text><rect x="212" y="160" width="36" height="22" rx="3" fill="#a9b7c6"/><text x="256" y="176" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">0.04</text><text x="16" y="213" font-size="15" fill="#e6edf3" text-anchor="start">self-explaining symbol</text><rect x="194" y="198" width="18" height="22" rx="3" fill="#a9b7c6"/><text x="220" y="214" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">-0.02</text><path d="M212 42L212 232" fill="none" stroke="#e6edf3" stroke-width="2"/></svg>
```

Symbols distinct from each other and symbols that stand out from the page helped accuracy. Self-explaining symbols did not. They only reduced the effort that people **said** they felt. Nothing changed the time [@figl2013, p. 21-23].

::: debate Does transparency help or not?
**Caire and colleagues** say yes, with a large effect. **Figl and colleagues** found no effect on accuracy.
The tasks are different. In the first, the question is "what does this symbol mean?". In the second, the symbols had already been explained, and the question was about the logic of the whole. A transparent symbol solves the vocabulary. It does not solve the reasoning.
The reading that reconciles the two is this lesson's: **transparency helps those who do not know the notation yet, and discriminability helps everyone.** If the workshop takes on new people every month, both matter. If the diagram circulates only among people who have used it for years, the first weighs little.
:::

Look at the size as well. In Figl's study, everything together, including experience with modelling, explains 15% of the variation in accuracy. What weighed most was **knowing how to model**. Good symbols help. They do not replace teaching people to read.

## The reason for a symbol is worth as much as the symbol
The finding that is cheapest to apply is almost hidden in Caire's paper. One of the groups learned the symbols redrawn by experts **with a sentence explaining the choice** of each. Accuracy rose significantly compared with the group that saw the same symbols without explanation, and reached 96%. By the authors' sum, the sentence was worth more than doubling the symbol's transparency [@caire2013, p. 7-8].

In practice, the workshop's key can have three columns, and not two:

| Symbol | Means | Why |
|---|---|---|
| Divided bar | Queue | Each division is an order waiting its turn |
| Cylinder | Database | It is the drawing almost everyone already uses |
| Dashed outline | Event | It does not stay there: it passes and is gone |

The third column costs one line. It also works as a test. If you cannot write the reason, the choice was arbitrary, and the reader will have to memorise it.

## When the best notation is a paragraph
Not every piece of information has to become a drawing. Rodi Jolak and colleagues compared the two with 240 students from four universities. In pairs, one person explained a software design to the other, from a diagram or from a text. The diagram produced more discussion and made people remember more details [@jolak2020].

The experiment has a fourth round that changes the story. The authors improved the **text**: they organised the parts and added the reasons for the choices. The improved text increased recall and discussion compared with the original, and people rated the explanation they received lower [@jolak2020].

The ingredient repeats itself. In Caire's study, the sentence with the reason for the symbol. In this one, the reason for the decision. In two experiments by different groups, **stating the reason helped people remember**. Before spending a week choosing icons, write two sentences about why the system is like this, and put them under the figure.

## Shape first, say the notations. Colour first, says the eye
Moody recommends giving the main weight to **shape** [@koschmider2018, p. 4]. The science of visual search puts a difficulty in the way. Jeremy Wolfe and Todd Horowitz keep a list of what guides attention without effort. Colour, motion, orientation and size are among the **undoubted** attributes. Shape is among the probable ones, because something in it guides the eye and it is still not clear what [@wolfe2017].

So is colour better? It depends on the moment of reading. To **find** all the queues from afar, colour is faster, and the 2 seconds in El Ahmar's study point the same way. To **identify** a box in grey, on the wall, the shape is still there and the colour is not. The two recommendations answer different questions, and the rule of two differences accommodates both: shape carries the meaning, and colour repeats it to speed things up.

The same authors give the rule that decides whether a symbol stands out. The target is more salient the more it **differs** from its neighbours and the more the neighbours are **alike** [@wolfe2017]. The second half is the forgotten one. On a sheet with twelve colours, nothing stands out. A red box stands out if all the others are neutral. If you want to highlight a service at risk, the work is to tone down the rest.

Pourang Irani and Colin Ware took the idea of shape to the limit: they drew diagrams with shaded solids in three dimensions, in place of UML outlines. People found parts of the structure with about half the errors and remembered them better [@irani2003]. Almost nobody adopted it. The gain was real, and so was the price: nobody draws a shaded cone on a whiteboard during a meeting. **A notation has to be good to read and possible to make.**

## The rival lens: what the notation does to the people who work in it
Green and Petre's cognitive dimensions ask questions that the nine principles do not. They do not look only at the symbol standing still. They look at the person **working** with the notation. El Ahmar's summary lets us bring some of them to the workshop [@elahmar2018, p. 27-28]:

- **Premature commitment.** Does the notation force you to decide too early? If placing a box requires choosing the technology, whoever is still thinking will guess.
- **Hidden dependency.** Is there a link the drawing does not show? Two services reading the same table with no arrow between them.
- **Error proneness.** Does the notation invite mistakes? Symbols that are neighbours in the menu and almost alike on screen.
- **Consistency.** Can someone who has learned half guess the other half? If dashed means "asynchronous" on an arrow, it cannot mean "planned" on a box.
- **Diffuseness.** How much room does it take to say one thing? Ten symbols for "the order was paid" are tiring.

The last item quarrels with Moody's graphic economy, and the fourth completes it. The two lenses do not really compete: one asks whether the symbol is well perceived, the other whether the language is good to use. El-Attar's result, which the next part discusses, suggests why both are needed. A notation may improve for the eye and stay the same for the hand.

## Seven symbols or four?
"Seven at most, plus or minus two" is the most quoted rule on this subject, and it is usually quoted wrongly. Nelson Cowan reviewed decades of experiments and recalls that George Miller's famous number was a rough estimate. The limit on what we hold at once, when we can neither group nor repeat, seems to be three to five items [@cowan2001].

Does that tell us to use four symbols? Not directly. Someone reading a diagram has the sheet in front of them and can consult the key. And, with use, symbols move into long-term memory, which has no such limit: you tell 26 letters apart without effort. The number applies to the **first reading**, when the symbols are still new.

The first pass's condition, "six or seven types", is a warning sign, not a law of the mind. It is better with the right reason: each extra type sends the reader back to the key while she is trying to follow an idea. For someone who reads once a year, four is already a lot. For someone who uses it every day, twelve may be few.

## What is not in the key speaks too
A larger box looks more important. Two boxes close together look like the same team. One at the top seems to be in charge. None of this is in the key, and the reader understands it all the same. Researchers call this set **secondary notation**: everything that varies in the drawing without being part of the agreement [@genon2016, p. 5].

The danger is accidental variation. Samir made the Workshop box larger because the name was long. Rute understands that the Workshop is the centre of everything. El Ahmar found a lot of this: in about two thirds of the diagrams, the variation in colour came from the program's settings, not from a choice [@elahmar2018, p. 20-21].

The rule that solves it is short: **what varies must mean something, and what means nothing must not vary.** The same size for the same level. The same thickness for the same arrow. Whatever variation remains is a message.

# quebre
## The yellow wristband
In some hospitals, staff put coloured wristbands on patients to warn of a risk. One nurse worked in two of them. In the case reported in 2005 in the American state of Pennsylvania, she put a yellow wristband on a patient, with the meaning of the other hospital: no blood to be drawn from that arm. Here, yellow meant **do not resuscitate**. The patient had a cardiac arrest, and the team nearly failed to respond [@ict2005]. The patient came to no harm [@aha2008, p. 1].

```svg alt="Two identical yellow wristbands with different meanings in two hospitals; below, a yellow wristband with the words fall risk printed on it" legenda="At the top, one symbol with two meanings. Below, a single meaning and two signals: if the colour fails, the word remains."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">The same colour, two hospitals</text><rect x="16" y="44" width="150" height="34" rx="17" fill="#facc15"/><text x="182" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">at hospital A</text><text x="182" y="77" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">do not resuscitate</text><rect x="16" y="96" width="150" height="34" rx="17" fill="#facc15"/><text x="182" y="110" font-size="15" fill="#a9b7c6" text-anchor="start">at hospital B</text><text x="182" y="129" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">no blood from this arm</text><path d="M16 146L384 146" fill="none" stroke="#46566a" stroke-width="1"/><text x="16" y="170" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">The repair: agreed colour and printed word</text><rect x="16" y="184" width="150" height="34" rx="17" fill="#facc15"/><text x="91" y="206" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">FALL RISK</text><text x="182" y="198" font-size="15" fill="#a9b7c6" text-anchor="start">everywhere</text><text x="182" y="217" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">fall risk</text></svg>
```

It is the workshop's symbol overload, with another consequence. Each hospital, on its own, had a notation without a defect. The failure was born at the **border**, with a person who crossed from one side to the other. The state's safety body asked the institutions, and 139 answered, a third of the total. About four in every five used wristbands to say something beyond identity, with no shared standard for the colours [@ict2005].

The repair was a lesson in notation. Three years later, the American hospital association recommended [@aha2008, p. 2-4]:

- **A small, shared agreement:** red for allergy, yellow for fall risk, purple for do not resuscitate.
- **Two differences:** the word printed on the wristband, besides the colour. And nothing written by hand.
- **An interval when switching:** those already using these colours with another meaning should stop using them for about six months before adopting the new agreement.
- **The symbol is not the truth:** the wristband is an alert, and the patient's record must be checked.

The third point is the one companies forget. Changing the meaning of a symbol is more dangerous than creating a new one, because people's memory does not update along with the document. If purple used to mean "legacy" and comes to mean "cloud", there will be a time when both readings share the same room. Retire the symbol for a while.

A caveat about the source. The details of the case come from institutions that were promoting standardisation, and we read the state body's announcement in a trade magazine, not the full report. We did not find a study measuring how many incidents the standardisation avoided.

## British wiring: changing the meaning with the lights on
The wristband shows a switch made with an interval. There is the opposite case, in which stopping is not possible. The colours of electrical wires tell the electrician which of them is live. Until 2004, in fixed installations in the United Kingdom, black was neutral. In three-phase circuits, blue was one of the phases. The standard then adopted the European colours, and blue became **the neutral**.

Read that again from the point of view of someone opening a box in the wall. The same blue wire may be the neutral or a phase, depending on the year of the work. It is the most dangerous overload possible, and it was created by a standardisation. The committee knew it. A technical text of the time records the concern and the judgement that the risk was manageable, because other European countries had made similar changes [@chapman2004].

The transition plan deserves to be copied [@cook2004, p. 2-3]:

- **A period of coexistence:** two years in which new work could follow one system or the other, **never both together**.
- **Nothing retroactive:** old installations did not have to be redone.
- **A mark at the border:** where old wire meets new wire, unambiguous identification, with letters and numbers besides colour.
- **A notice at the door:** on the distribution board of a mixed installation, a sign saying that there are two conventions there.

Translate it to diagrams. A company with 400 figures does not redo them in a month. It can forbid mixing **within** a figure, date the convention in the key and put a notice on the pages where both appear. "Figures before March use a diamond for a decision." The sentence costs a minute.

We did not find, in this search, a study counting the accidents linked to the switch. The case teaches how to design the transition, not what its result was.

## What an ambiguity costs, in seconds
An experiment from 2025 measured the price. Forty-four people read fragments of process models with an eye tracker. Some had an ambiguity planted in them; others did not. When the fragment could be understood in two ways in relation to the real work, the mean time rose from 25.8 to 39.5 seconds, and perceived difficulty more than doubled. When the ambiguity was in the layout, the time almost doubled: from 27.2 to 51.7 seconds [@abbad2025].

The authors did not measure accuracy, and the reason is instructive. In an ambiguous model, **two different answers may be right**. There is no answer key. It is the situation of Samir and Rute: neither of them read it wrongly.

Time is the good part of ambiguity, because whoever hesitates has at least noticed. The expensive part is the reader who does not hesitate. She does not show up on any stopwatch.

## The most used theory is little verified
Dirk van der Linden and Irit Hadar gathered seventy works that applied Moody's principles to some notation. In those that created new notations, most adopted the theory with little critical thought, rarely asked whether it suited the context and gave few details that anyone could check [@vanderlinden2019].

In an earlier report, with 37 of those works, the authors had noticed that almost none consulted those who would use the notation. Most did not even justify the choice of the theory [@vanderlinden2016, p. 225-226].

The problem has two halves. One belongs to those who apply it. The other belongs to the theory. "Symbols should be clearly distinguishable" is good advice and does not say **how much**. Koschmider and colleagues give an example: the principle asks for expressive colour, but red suggests danger in one country and luck in another. The same notation gets different marks depending on who assesses it [@koschmider2018, p. 2-3].

Maria das Graças Teixeira, in a thesis at the Federal University of Espírito Santo, in Brazil, faced these gaps. She pointed to two: the theory brings no method of application, and it does not help create symbols consistent with the things in the domain. She proposed a step-by-step process for the first and the use of an ontology, that is, a rigorous description of the kinds of thing that exist in the domain, for the second. She evaluated it with one experiment and two case studies [@teixeira2017].

## For those who draw, the gain did not appear
Almost all the tests measure people who **read**. Mohamed El-Attar asked about those who **make** the diagram. In three experiments with software professionals, he compared notations improved according to the principles with the original versions, in the task of building models. The results do not indicate a clear advantage for the improved versions [@elattar2022].

It is a result that calls for care on both sides. It does not say that the principles are bad: they promise reading. It says that the argument "let us change the notation to work faster" lacks that support. The gain, if it comes, goes to those who read later. And the price of the switch is paid by those who draw now. When cost and benefit fall on different people, the switch does not happen by itself.

## The familiar bad symbol against the good unfamiliar one
Suppose your new notation is better on every criterion. Is it worth switching? Thirty people, in a long experiment on identifying icons, show the tension. At first, what weighs most is how close the picture is to the function. With practice, **familiarity** comes to weigh more, and its effect lasts [@isherwood2007].

The consequence is uncomfortable for people who like to redesign. An arbitrary symbol, used for five years, is engraved. The transparent substitute starts from zero for everyone who could already read. Its advantage belongs to those who have yet to arrive.

::: exemplo A switching sum, with invented numbers
The workshop has 12 people who read the board 10 times a week. The present notation costs 4 seconds per reading more than the new one, once learned. Learning the new one costs 40 minutes per person, adding up mistakes and questions. The weekly gain is $12 \times 10 \times 4 = 480$ seconds, or 8 minutes. The cost is $12 \times 40 = 480$ minutes. The switch pays for itself in 60 weeks. If two new people join each month, each learning faster in the new notation, the period shrinks. **High turnover favours transparent symbols. A stable team favours familiar ones.**
:::

## "It is the standard" is an argument with a number inside
The sentence ends many meetings. It is right on one point: a notation is worth more the more people know it. We can say **how much** more.

Compare a standard notation with a home-made one. Learning enough of the standard costs $c_P$ minutes for those who do not know it. The home-made one, with a key on the sheet, costs $c_L$ minutes for everyone, because nobody knew it. Let $x$ be the fraction of readers who already know the standard. The mean cost per reader is $(1-x)\,c_P$ on one side and $c_L$ on the other. The standard wins when

$$ x > 1 - \frac{c_L}{c_P}. $$

With invented numbers, 40 minutes for the standard and 10 for the home-made one, the standard pays only if more than **75%** of the readers already know it. If the home-made one is badly made and costs 30, the standard already wins once the fraction goes above 25%.

The inequality teaches three things. The right question is not "is it the standard?" but "how many of **our readers** already know it?". Counting the people who draw gives the wrong answer, because almost all of them know it. And the sum changes sides with the audience: the same standard may win in the engineering document and lose on the operations poster.

The model leaves out two costs in the standard's favour. Tools already draw it. And the person who leaves the company takes the learning along. It also leaves out a cost against it: a large standard brings dozens of symbols, and someone always uses one that nobody else in the room knows.

## Product icons: three problems, one of them invisible
The first pass turned down the supplier's icons because they state the brand and not the function. There are two more problems.

**The icon helps less when people read in another language.** In an experiment with data diagrams, iconic pictures improved understanding of the domain. The gain was smaller among participants who had English as a second language [@masri2008]. It is the opposite of what you expect from a picture "without a language". If your team comes from several countries, test with it.

**The icon ages by someone else's decision.** The supplier changes the logo, the product's name or the design of the pack. The figure on the wall ends up with symbols from two periods, and the reader looks for the difference between them. It is redundancy created from outside.

When should you use them, then? As a second channel, next to the written type, in figures whose subject **is** the product: a deployment, an invoice, a plan to migrate between suppliers.

## The whole theory assumes that the person can see
All nine principles speak of appearance. For someone using a screen reader, a diagram with distance 3 between all its symbols is worth the same as a blank sheet. The WCAG colour criterion asks for another **visual** signal alongside, and the text itself notes that other forms of perception are dealt with elsewhere [@wcag141].

Nuno Guerreiro, Vasco Amaral and Miguel Goulão, from NOVA University Lisbon, translated the principles into **sound**. They proposed a short sound for each element of a class diagram, with the same demands: one sound, one meaning, sounds clearly different from each other. With 31 participants, almost all the proposed sounds were preferred to those of the comparison [@guerreiro2023, p. 9]. It is preference, not performance, and the study was not run with blind people as its audience. The work is worth reading because it shows that the one-to-one agreement is not a visual idea.

The cheap repair needs no sound at all. The same information as a list does it: "Workshop, service. Orders, queue. The Workshop sends orders to the queue." If you cannot write the list from the figure, the figure is incomplete for everyone.

## The notation you did not choose also decides for you
Whoever defines the symbols defines what can be said without effort. BPMN, a process notation widely used in companies, was created for talking with business people. Caire and colleagues state that none of them took part in designing the symbols, nor in tests before the release [@caire2013, p. 2].

Notice what is missing from common architecture notations. There is a symbol for service, database and queue. There is seldom one for "this depends on a single person", "this is expensive" or "nobody knows who looks after this". The lack of a symbol is not neutral: it pushes the subject out of the conversation. When a team creates a dotted outline for "no owner", the services without an owner start to appear in meetings. A key is a list of what the group agrees to see.

# agora
## Exercises, from checking to proof
::: exercicio 1. Find the four failures
A key contains: blue rectangle, service; light blue rectangle, old service; cloud, with no explanation; solid arrow, call; thick arrow, call. In the drawing there is also a dashed arrow that is not in the key, and three services from another company drawn like the rest. Classify each problem.
:::

::: solucao
Solid arrow and thick arrow for a call: **redundancy**. Cloud with no explanation: **excess**. A service from another company with no mark of its own: **deficit**. Dashed arrow: it has a meaning that the key does not record, and for now it is **excess** for the reader. Blue and light blue have different meanings, and the agreement is right. Their problem is another: distance 1, and in a channel that disappears in grey. There is no overload in writing. It appears in use, because the blue rectangle stands for "our service" and "someone else's service": it is the same defect as the deficit, seen from the side of the symbol.
:::

::: exercicio 2. Work out the distance
Four symbols: A (box, blue, solid, "API"), B (box, blue, dashed, "external API"), C (oval, blue, solid, "task"), D (box, grey, solid, "API"). The channels are shape, colour, line and text. What is the smallest distance? Losing which channel confuses which symbols?
:::

::: solucao
A-B: line and text, 2. A-C: shape and text, 2. A-D: colour only, **1**. B-C: shape, line and text, 3. B-D: colour, line and text, 3. C-D: shape, colour and text, 3. The smallest is 1. Only the loss of **colour** confuses anyone: A and D. The cheapest repair is in the text: if D is a retired API, write "retired API".
:::

::: exercicio 3. How many fit?
You have five shapes, four colours and three kinds of line. How many symbols fit, at most, with distance 2? And with distance 3? What if you add a sixth shape?
:::

::: solucao
Sort the options: 3, 4, 5. With $d = 2$, the ceiling is the product of the two smallest: $3 \times 4 = 12$. With $d = 3$, only the smallest: 3. The sixth shape changes nothing, because shape is already the richest channel, and it is the one that leaves the sum. A fourth kind of line raises the ceiling from 12 to 16. Invest in the poor channel.
:::

::: exercicio 4. The transparency score
Twenty people see a symbol for "risk" and choose among five meanings. The counts are: risk 6, attention 9, error 3, stop 2, new 0. Work out the share of correct answers and the score $T$. What do you do?
:::

::: solucao
The share is 30%, above the 20% of chance. The number expected by chance is $20/5 = 4$. The most chosen is "attention", with 9, and it is not the right one: $T = -(9-4)/(20-4) = -0.31$. The above-chance share misleads. The largest group learned something else. Before changing the drawing, ask whether "risk" and "attention" really need to be two meanings. Often the failure is in the list of meanings, not in the symbol.
:::

::: exercicio 5. Read the result calmly
An internal report says: "with the new notation, correct answers rose from 70% to 82%; therefore the notation is better". There were 20 people on the old one and 22 on the new, in different weeks, and the second group had already seen the first version. Point out three problems and propose a better test.
:::

::: solucao
**Order:** the second group already knew the system, and the gain may be practice. **Size:** 14 correct in 20 against 18 in 22. If the real chance were the same, a difference of this size would be common. The standard error of the difference is $\sqrt{0.7 \times 0.3/20 + 0.82 \times 0.18/22} \approx 0.13$, larger than the 0.12 observed. **Measure:** we do not know what counted as "correct", nor whether the questions favoured the new notation. Better test: each person sees both notations, with different systems and random order, and the questions are written by someone who drew neither.
:::

::: exercicio 6. Prove it: the written word protects everything
A notation has $N$ symbols, all different in at least one visual channel. Show that, if each symbol carries the name of its type in writing, and the names are all different, the new notation withstands the loss of any channel. When does that guarantee fail in real life?
:::

::: solucao
Add the channel "text". Any two symbols already differed in at least one visual channel, and now they also differ in the text. The distance becomes at least 2, and the theorem guarantees resistance to the loss of one channel.

In real life the proof depends on one word: the loss of **one** channel. A thumbnail on a phone loses the text and the thin lines together. Those are two channels, and the guarantee does not cover it. It also fails if the name is an acronym the person does not know: the text is there, and for her it is not a channel.
:::

::: exercicio 7. Prove it: the ceiling can be reached
Show that, with three channels of $q$ options each, there are $q^2$ symbols at distance 2. Conclude that the theorem's ceiling is exact in this case.
:::

::: solucao
Number the options of each channel from 0 to $q-1$. For each pair $(a, b)$, create the symbol $(a, b, c)$ with $c = (a + b) \bmod q$. That is $q^2$ symbols. Take two of them, from different pairs. If they differ in $a$ and in $b$, the distance is already 2. If they share $a$ and $b \ne b'$, then $c \ne c'$, because $c - c' = b - b'$ is not a multiple of $q$. The distance is 2. The case of the same $b$ is alike.

The theorem's ceiling, with $n = 3$ and $d = 2$, is $q \times q = q^2$. It has been reached. The third channel works as a check digit, the same idea as the last digit of a bar code.
:::

::: exercicio 8. One arrow, two truths
A diagram shows "Portal → Registry" with no label. The Portal team says the arrow is right, because the Portal calls the Registry. The data team says it is the wrong way round, because the information comes from the Registry. An auditor asks: "if the Registry stops, does the Portal stop?". Write the key and the label that settle it, and say what is still unanswered.
:::

::: solucao
Key: "the arrow leaves whoever starts the call". Label: "looks up member details". Now both teams read the same thing: the Portal starts, and the data comes back in the reply.

The auditor's question is still open. Dependence does **not** follow from the call. The Portal may keep a copy and carry on for hours without the Registry. Add to the label what happens on failure, "uses a copy up to 24 hours old", or make another figure only for dependencies. The solution loses marks if it claims that the arrow already answers the auditor.
:::

## A qualifying case: the notation of the cooperative network
Cooperativa Raiz Forte, a fictional organisation, brings together five farming cooperatives. Each has its own system diagrams. The board wants **one** notation for all by the end of the term. The data are invented.

| Fact | Value |
|---|---|
| People who draw diagrams | 14 |
| People who only read | 160, of whom 40 change each year |
| Notations in use | three with adapted UML, one of their own, one with no key |
| Diamond | "decision" in three cooperatives, "external system" in one |
| Where they are read | phone in the field, grey paper in the office |
| Test of the supplier's icon pack, 12 readers | 78% correct among those who already use the product, 31% among those who do not |
| Opinion of the 14 who draw | 11 prefer to keep UML |

Three proposals are on the table. **A:** UML for all, because it is the standard. **B:** the supplier's icon pack. **C:** a small notation, made with readers, with four shapes and the type written down. **Write a recommendation of up to one page, with a plan for the switch.**

::: solucao
**Defensible answer 1: proposal C.** There are 160 people who read and 14 who draw, and a quarter of the readers are new each year. It is the situation in which symbols that can be guessed pay off most. Shape and text survive grey paper. The cost falls on the 14, and the recommendation has to say so and offer a ready-made template.

**Defensible answer 2: a reduced UML with text.** Use three or four UML symbols, always with the type written down and with a key on the sheet. It makes use of what 11 of the 14 already know and of the existing documentation. Its weakness is that nothing shows that the readers understand those symbols. Whoever chooses this path should propose the guessing test before settling.

**Proposal B does not hold.** The test shows 31% among those who do not use the product. On a small phone, detailed icons lose their shape.

**The diamond is the critical point**, and decides the mark. It already has two meanings. Giving it a single meaning **while keeping the symbol** repeats the yellow wristband: for months, someone in one cooperative will read "decision" where another wrote "external system". Retire the diamond for a period and create other symbols for the two meanings.

**Marking criteria (10 points).** Decides from those who read, not from those who draw (2). Deals with the diamond and proposes retirement with a time limit (2). Uses the constraint of grey and phones to choose channels (1). Says who pays the cost and how they will be helped (1). Proposes a test with readers before adoption (2). Has a plan for the old diagrams: convert the most read, mark the rest with the date and the notation (1). Says what would change the decision (1). Lose 3 points for justifying UML **only** because it is the standard, without asking who reads.
:::

## A research project that fits in one term
**Question.** Does adding the written type and a sentence of reason to the key reduce the mistakes of people reading a container diagram for the first time?

**Why it matters.** The effect of the sentence of reason comes from one study, with a requirements language and students [@caire2013]. We did not find, in this search, a repetition with architecture diagrams.

**Method.** Four versions of the same fictional diagram: with and without the written type, with and without the reason in the key. Each person sees one only, by random draw. Identification questions and reasoning questions, kept separate, because Figl and colleagues show that symbols may help with some and not with others.

**Data.** Correct answers and time by kind of question. Experience with diagrams. A second measurement after two weeks, without the key, to separate understanding from remembering.

**How many people.** The effect of the sentence of reason in the original study was large. Effects from a first measurement tend to shrink on repetition. Plan for a medium effect, of 0.5 of a deviation: about 64 people on each side of a plain comparison, for an 80% chance of detecting it.

**Threats to validity.** Students may not represent people at work. An invented notation favours the conditions with help. The second measurement loses people along the way, and those who vanish may be those who were wrong most often.

# lembrar
## What is proved, what was measured and what is advice
| Claim | Kind | Support |
|---|---|---|
| Two differences withstand the loss of any channel | Proved, in the model | Failures theorem |
| The number of safe symbols has a ceiling | Proved, in the model | Ceiling theorem |
| Distinct symbols help comprehension | Measured, small effect | [@figl2013; @figl2013b] |
| Symbols made by lay people are guessed more often | Measured, large effect, students | [@caire2013] |
| Explaining the reason for a symbol helps memory | Measured, one study | [@caire2013] |
| Colour speeds up the search | Measured, 95 people | [@elahmar2018] |
| A picture without a word depends on culture and training | Measured, in health | [@barros2014; @hermans2011] |
| A better notation speeds up those who draw | Did not appear | [@elattar2022] |
| Six or seven types at most | Advice | Warning sign, not a limit of the mind |

"One symbol, one meaning" is the only item that all the authors read here defend. The others have conditions.

## Open questions and how to investigate each
::: aberto How much difference is enough?
**Question.** What size of difference, in each channel, makes two symbols distinct at first glance? **State.** The theory asks for clearly distinct symbols and gives no measure. The surveys point to this lack of definition as the main obstacle [@vanderlinden2019; @koschmider2018]. **How to investigate.** Pairs of symbols with graded differences, brief display, many repetitions per person. **Threat.** A laboratory result, with a perfect screen, may not hold on the wall.
:::

::: aberto Do the principles add up or quarrel?
**Question.** When two principles collide, which should yield? **State.** The studies read test one or two at a time. **How to investigate.** An experiment in which each principle is switched on and off in combination with the others. **What would change.** If one of them dominated, the list of nine would become a short list with a priority. **Threat.** Each notation carries out the principles in its own way, and the result may belong to the notation.
:::

::: aberto Can machines read our symbols?
**Question.** Is a diagram that is good for people good for language models that read images? **State.** A 2026 study reversed arrows in UML diagrams while keeping the names of the classes. Accuracy about direction fell by about 33%, on average, in eight open models: they answered from what the names suggested, not from what the arrow showed. One extra link in the figure made the result about 12% worse [@cheng2026, p. 2]. **How to investigate.** The same pairs, with and without the verb written on the arrow. **What would change.** If the verb solves it, redundant text comes to serve three readers: the one who sees, the one who listens and the machine.
:::

## A ready-made key to adapt
Copy it, delete what you do not use and put it on the same sheet as the drawing. The examples are from the fictional workshop.

| Question | Channel | Options | Why |
|---|---|---|---|
| What kind of thing is it? | Shape, with the type written | Box: service. Bar: queue. Cylinder: database | One shape per type, recognisable in grey |
| Whose is it? | Outline | Single: ours. Double: another company's | The outline survives copying |
| Who starts the conversation? | Head of the arrow | Leaves whoever calls | One reading only for the arrow |
| Does it wait for the reply? | Dash of the arrow | Solid: waits. Dashed: does not wait | The gap recalls the wait that is not there |
| What is free? | Size and position | Mean nothing in this figure | Avoids reading power where there is none |

Then check aloud: no channel answers two questions, no question uses two channels without saying so, and nothing on the sheet was left out of the table.

## What would make this lesson change its advice
An experiment with architecture diagrams in which the written type **hindered** reading, by taking up room and adding clutter. It is possible in dense figures, and we did not find the test. We would change the advice from "always" to "up to so many boxes".

A repetition of Caire's study with professionals, in which the experts' symbols won. Drawing with lay people would then be worth it only for lay audiences.

And a year-long follow-up in a company that switched notation, measuring real misunderstandings. None of the studies read here observes work for that long. If nothing changed, the honest conclusion would be that the conversation around the drawing matters more than the drawing.

## For Monday
- **Read only the column of symbols in the key.** Look for repeats. It takes a minute.
- **Remove the colour.** Print in grey or use the screen filter. Which pairs became one?
- **Write the type in every box.** It is the cheapest second difference there is.
- **Add the "why" column** to the key.
- **Show it to an outsider, without the key.** Change first the symbol she got wrong with certainty.
- **Are you going to change what a symbol means?** Retire it for a while before reusing it.
- **Create a symbol for what nobody wants to see:** a service without an owner, dependence on one person, high cost.

And when should you not worry? In a scribble between two people in the same conversation. The agreement there is spoken, lasts ten minutes and is corrected on the spot. Notation starts to matter when the drawing will be read by someone who was not in the room.
