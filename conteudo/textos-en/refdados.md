# ideia
## A reference serves a class of systems, and you have one
The first pass said that the supplier's model is a checklist. Now it is worth knowing why it can only be that, even when it is very good.

The definition most used in research comes from Samuil Angelov and colleagues: a generic architecture, made for a **class** of systems, which serves as a base for designing the concrete architectures of that class [@ataei2026, p. 3]. The deciding word is "class". Whoever writes a reference does not know how many requests your bank receives, who answers to the auditors or that Rita is on holiday in January. And they cannot know: if they did, they would have written your architecture, and it would be of use to nobody else.

From there, Angelov, Jos Trienekens and Paul Grefen drew four differences from a concrete architecture [@angelov2008, p. 5-6]. It is generic. It has no clear group of stakeholders. It stays at a high level of abstraction. And it needs qualities that a concrete architecture does not need, such as being applicable in different contexts. The same authors recall that some people refuse the word "architecture" for this, and speak of useful concepts that capture pieces of one.

```svg alt="Three steps joined by arrows: reference model, for many systems; reference architecture, for one class of systems; your architecture, for one problem" legenda="Each arrow is a round of choices. The first was made by somebody else. The second is the only one you can defend in a meeting."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="14" y="14" width="248" height="62" rx="8" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="138" y="40" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Reference model</text><text x="138" y="62" font-size="15" text-anchor="middle" fill="#b9c5d2">functions and flow</text><text x="276" y="41" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">many</text><text x="276" y="62" font-size="15" text-anchor="start" fill="#b9c5d2">systems</text><path d="M138 76V98" stroke="#a9bdd3" stroke-width="2.5"/><path d="M138 108l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="108" width="248" height="62" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="138" y="134" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Reference architecture</text><text x="138" y="156" font-size="15" text-anchor="middle" fill="#b9c5d2">parts, links, patterns</text><text x="276" y="135" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">one class</text><text x="276" y="156" font-size="15" text-anchor="start" fill="#b9c5d2">of systems</text><path d="M138 170V192" stroke="#a9bdd3" stroke-width="2.5"/><path d="M138 202l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="202" width="248" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="138" y="228" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Your architecture</text><text x="138" y="250" font-size="15" text-anchor="middle" fill="#b9c5d2">with owner, cost, date</text><text x="276" y="229" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">one</text><text x="276" y="250" font-size="15" text-anchor="start" fill="#b9c5d2">problem</text><text x="154" y="93" font-size="15" text-anchor="start" fill="#b9c5d2">somebody's choices</text><text x="154" y="187" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">your choices</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M138 170V202"/></circle></svg>
```

The vocabulary confuses even those who work with it. In a 2014 survey, 34% of people said there was no common understanding of the term, and some gave TOGAF or ITIL as an example of a reference architecture [@ataei2026, p. 12]. The table separates the neighbours.

| What it is | What it is for | Does it say which technology to use? | Example at the bank |
|---|---|---|---|
| Reference model | Dividing a subject into functions and showing the flow between them | No | "Collect, store, prepare, query" |
| Reference architecture | Giving parts, links and patterns to a class of systems | Sometimes | Gustavo's design with eight boxes |
| House standard | Fixing a choice for a family of requirements | Only the class | "Events between systems use a queue", from [aula:fased] |
| Method | Saying in what order to work | No | The cycle in [aula:togaf] |
| The organisation's architecture | Supporting this business, with these people | Yes, with a reason | Six functions, at small volume |

The first two rows come from the literature [@angelov2008, p. 3]. The others are this lesson's.

## The model itself says what it does not do, and almost nobody reads that page
The best-known public example in data is volume 6 of the set on large volumes of data published by NIST, the standards institute of the United States. It has five roles: whoever **provides** the data, whoever **turns** it into an answer, whoever offers the **infrastructure**, whoever **consumes** it and whoever **orchestrates**, that is, sets the requirements and checks that they were met. Around the five are two fabrics: management, and security with privacy [@nist2019, p. 11-12].

The document is honest about its limits. It says that it does not represent the architecture of any specific system, that it is a tool for describing and discussing, and that it brings no detailed specification for any organisation's systems, nor any recommendation for integrating products [@nist2019, p. 3]. The opening pages carry a surprising notice: the series gathers external perspectives, and the reports **do not represent an official NIST position** [@nist2019, p. ii]. People who write "NIST compliant" in a proposal have usually not seen that sentence.

Now compare the five roles with the supplier's eight boxes.

| Role or fabric in the public model | The supplier's boxes | What was left out of the design |
|---|---|---|
| Provide the data | None | What the source promises to deliver, when and in what format |
| Turn it into an answer | Collect, prepare, query, train models | |
| Infrastructure | Store, serve in real time | |
| Consume | None | Who uses the answer and what they do with it |
| Orchestrate | None | Who sets the rule and checks that it was followed |
| Management fabric | Operate | |
| Security and privacy fabric | Control access | |

The matching is this lesson's reading. Gustavo's design covers well what he sells. The three empty rows are work for people: agreeing with the source, listening to users, answering for the rule. None of them appears on the invoice. One of them, as you will see, is exactly the one Rita asked for.

## Describing what exists or arguing for what should exist
Two references with the same drawing may have been born in opposite places. Angelov and colleagues call **practice-driven** those that sum up systems already working, and **research-driven** those that propose what is still hard to build. The first describe the past in order to prescribe the future. The second imagine the future and, often, are never adopted [@angelov2008, p. 4-5].

There are also two goals: to **facilitate** the design for those who are starting, or to **standardise** so that systems can work together. A mapping of three decades, with 162 references, found facilitation as the main goal in about 73.5% and standardisation in 26.5% [@ataei2026, p. 3, 10-11]. The difference changes how free you are. Deviating from a reference that facilitates costs an explanation. Deviating from one that standardises may cost the conversation with the neighbouring system.

And there is a third origin, which research says little about: the reference made in order to sell. That does not make it false. The supplier has seen hundreds of clients and knows where they stumble. It only means reading the design with three questions:

1. Does this sum up what has already worked, and in how many places, or does it propose something new?
2. Does this want to help me design, or does it want me to be compatible with somebody?
3. Does whoever wrote it gain if I use more boxes?

## What TOGAF shows at the door, and what stayed behind it
TOGAF belongs to The Open Group, and its chapters ask for registration. We did not register. What follows comes from two public pages, read on 30 December 2026, and no chapter was opened.

The first is the library page. It arranges the documents in four sections that go from the general to the particular: foundation documents, generic ones, those of one industry and those of one organisation [@togaflib]. It is the same descent as in the drawing above, applied to a bookshelf. It is worth copying: keep the public model, the supplier's reference and your bank's design on different shelves, with different names. When they sit in the same folder, within a year nobody knows which of them is in charge.

The second is the page of a reference model for integrated information infrastructure, which used to be part of the standard. The page presents it as **historical** content, based on an earlier version and still useful for compatibility with older programs and machines [@g179]. A reference has an age. Those who adopt one without noting the version lose the chance to know when it grew old.

What the chapters say about choosing reference models in the data phase, this lesson does not know and does not invent. How the choice fits the cycle is in [aula:fasec].

## Deficiency and imposition: the two ways of not fitting
The first pass treated adaptation as cutting. What has a reason stays, what has none goes. That is half the work.

Diane Strong and Olga Volkoff followed the introduction of a packaged management system for three years and studied the misfits. They found two types in all six of the domains they analysed. A **deficiency** is what the organisation needs and the product does not bring. An **imposition** is what the product brings with it and forces the organisation to change [@strong2010]. They studied a management system, not a data architecture. Carrying it over is this lesson's step, and the pair serves well.

::: definicao Adapting a reference
Comparing what it brings with what the problem asks for and giving each difference a destination and a reason. There are five destinations: **keep** what fits; **postpone** what nobody asks for yet; **replace** a part with another that plays the same role; **add** what is missing; and **refuse** what would do harm.
:::

```svg alt="Two overlapping rectangles. On the left, only in the reference: real time and training models. In the middle: collect, store, prepare, query, access and operate. On the right, only in the problem: keep the rule and agree with the source" legenda="The meeting tends to discuss the left-hand strip, because it has a price. The right-hand strip has no box in the design, and so nobody asks about it."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="14" y="28" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">The reference brings</text><text x="386" y="28" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">The problem asks</text><rect x="14" y="42" width="250" height="170" rx="8" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="136" y="42" width="250" height="170" rx="8" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="75" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">real time</text><text x="75" y="110" font-size="15" text-anchor="middle" fill="#e6edf3">training</text><text x="75" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">models</text><text x="200" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">collect</text><text x="200" y="95" font-size="15" text-anchor="middle" fill="#e6edf3">store</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">prepare</text><text x="200" y="145" font-size="15" text-anchor="middle" fill="#e6edf3">query</text><text x="200" y="170" font-size="15" text-anchor="middle" fill="#e6edf3">access</text><text x="200" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">operate</text><text x="325" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">keep the</text><text x="325" y="106" font-size="15" text-anchor="middle" fill="#e6edf3">rule</text><text x="325" y="142" font-size="15" text-anchor="middle" fill="#e6edf3">agree with</text><text x="325" y="164" font-size="15" text-anchor="middle" fill="#e6edf3">the source</text><text x="75" y="240" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">imposition</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">fit</text><text x="325" y="240" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">deficiency</text><text x="75" y="264" font-size="15" text-anchor="middle" fill="#b9c5d2">postpone</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#b9c5d2">keep</text><text x="325" y="264" font-size="15" text-anchor="middle" fill="#b9c5d2">add</text><text x="200" y="302" font-size="15" text-anchor="middle" fill="#e6edf3">Those who only cut never look right.</text></svg>
```

The right-hand strip is the one that brings projects down. Go back to Rita's request: "I want to prove which rule applied to each decision". The first pass answered with collect, store and query. Ask again with a real request in hand. In March, the rule asked for a minimum income of 1,500. In June, it went down to 1,300. In September, somebody asks why Zilda was refused in April. The bank collected her request, stored it and can query it. And April's rule? If it lived in a line of a program that was changed in June, it is nowhere.

A ninth function is missing: **keep each version of the rule and link the decision to the version that applied**. It was not in the supplier's design. Nor was it in the first pass's count of six functions, which is now corrected: six from the model and at least one of the bank's own.

## Neighbours that look after one piece
How many layers the data goes through, and what each one promises, is in [aula:medallion]. When it is worth having more than one type of database, in [aula:poliglota]. The price of depending on whoever drew the design, in [aula:lockin]. Whether the organisation is ready to divide its data by domain, in [aula:mesh]. Scoring options without fooling yourself, in [aula:matrizestilo]. And turning each difference into a work package is the subject of [aula:lacuna]. Here the subject is the step in the middle: receiving a design made for many and leaving with one that answers for this problem.

# imagine
## The pattern knows how to sew, and does not know who will wear it
**Where it is right.** The pattern carries experience that nobody needs to repeat. Whoever drew it has already got the armhole wrong, and the ease, and the order of the seams. And it reminds you of what does not show in the photograph, such as the side seam.

**Where it misleads.** A sewing pattern comes with sizes printed on it: 10, 12, 14. A reference architecture almost never carries its size. It does not warn you "for those who receive more than a million records a day". You find out it was a snow coat when you have already cut the cloth.

**What it hides.** Sometimes whoever draws the pattern sells the cloth. That does not spoil the pattern. It explains why the cape has three layers.

And the story in the first pass spoke only of leaving pieces out. Think of the wearer. If the person uses a wheelchair, the coat needs to be shorter at the back and longer at the front, and **there is no piece for that in the pattern**. No cut will solve it. You have to draw a new piece, and note that it is yours, because the next edition of the pattern will not bring it either.

# preveja
## Those who adopt expect more than they say they received
Samuil Angelov and colleagues asked practitioners what they were looking for when they used a reference architecture and what they achieved. The survey is from 2014, and the numbers below come from the review that takes it up again [@ataei2026, p. 12-13].

```svg alt="Bars in pairs. Faster design: 61 per cent sought it, 35 per cent said they achieved it. Systems that interoperate: 55 and 37 per cent" legenda="Compare the two bars in each pair. The difference is 26 points in the first and 18 in the second. They are people's opinions, not measurements of the system."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="96" y="12" width="18" height="16" rx="3" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="120" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">sought</text><rect x="220" y="12" width="18" height="16" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="244" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">said achieved</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Faster design</text><rect x="14" y="70" width="280.59999999999997" height="26" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="304.59999999999997" y="89" font-size="16" text-anchor="start" fill="#b9c5d2">61%</text><rect x="14" y="102" width="161.0" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="185.0" y="121" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">35%</text><text x="14" y="158" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Systems that interoperate</text><rect x="14" y="168" width="252.99999999999997" height="26" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/><text x="277.0" y="187" font-size="16" text-anchor="start" fill="#b9c5d2">55%</text><rect x="14" y="200" width="170.2" height="26" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="194.2" y="219" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">37%</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#b9c5d2">What people declared, in 2014.</text></svg>
```

The quick reading is "references do not work". The data do not say that. More than a third of the people said they had designed faster. What the data say is that the promise, in the mouth of those who adopt, runs ahead of the result. And nobody has yet explained why: the 2026 review records the difference as an open gap, with no well-established explanation [@ataei2026, p. 12].

## "Large clients buy the whole package"
The sentence in the fifth line of the case works better than it should. Paul DiMaggio and Walter Powell offered an explanation in 1983. Faced with uncertainty, organisations copy one another. They become alike, they gain an air of legitimacy, and that does not necessarily make them more efficient [@dimaggio1983].

Notice what the sentence hides. "Buy" is not "use". "Large clients" have large teams to run what they bought. And the list of those who bought does not include those who gave up. The question that takes the sentence apart without a quarrel is short: **"of those clients, how many use all eight, and may I speak to one of my size?"**

Jacky Swan, Sue Newell and Maxine Robertson studied manufacturers in four European countries and concluded that the "best practice" announced by sellers was illusory and could be disruptive. In practice, firms reconfigured the system for their own context. The gap between the talk and the use came from different interests: the seller gains from the standard solution, the user has a problem of their own [@swan1999]. We read only the abstract, and the study deals with production systems of the 1990s. The tension it describes is the one in the meeting with Gustavo.

## Three guesses to write down before you go on
1. The "collect" box is one of eight. How many architecture decisions fit inside it: one, three or eight?
2. Among general data references published by researchers, how many in ten deal with keeping the description of the data: almost all, half or fewer than half?
3. Two companies say "we follow 75% of the model". Do they have similar architectures?

Answers 1 and 3 are in the next part. Answer 2 is in "What general references forget", in the part on what goes wrong.

# rodar
## The bank's sheet, with the ninth row
Iara returns to the room with the table that came out of the meeting. This time there is a column for the destination and one for the reason, and the reason has to name a person or an obligation. Prices from the first pass, made up, in thousands a month.

| Function | Destination | Reason | Price |
|---|---|---|---|
| Collect | Keep | Davi and Rita | 4 |
| Store | Keep | Davi and Rita | 2 |
| Prepare | Keep | Davi: times in different formats | 6 |
| Query | Replace: the relational database the team already runs | Small volume; see the sum below | 5, to be reviewed |
| Serve in real time | Postpone | Nobody asks for it. Comes back if the fraud area signs | 0 |
| Train models | Postpone | Nobody asks for it. Comes back with a question that a query cannot answer | 0 |
| Control access | Keep | Legal duty; personal data | 3 |
| Operate | Keep | Davi: somebody answers on Sunday | 5 |
| **Keep versions of the rule** | **Add** | Rita; not in the model | to be estimated |
| **Agree with the source** | **Add** | The accounts area changes the form without warning | people's time |

The last two rows cost little money and a good deal of conversation. Without them, the project delivers six connected boxes and does not answer Rita.

## Open one box and count the decisions
"Collect" takes up one rectangle. Yikang Huang and colleagues reviewed 42 texts by practitioners on how to bring data from one place to another. They found **8 architecture decisions, with 59 options** and 36 reasons for choosing between them [@huang2026, p. 1]. That is the answer to the first guess. The study is still under peer review, used texts by practitioners rather than papers, and heard five experts.

The eight questions, in our own words, and the bank's answers:

| Decision hidden in "collect" | At Banco Alameda |
|---|---|
| What sources does the data come from? | The proposals system and the core system |
| Where does it go? | To a single place, with a copy of the original |
| How is it brought: in batches or without stopping? | One batch a day, before dawn |
| With what implementation? | A routine of our own; no new product |
| What triggers it? | The clock; and a button, for doing it again |
| How is it watched and governed? | A count on leaving and on arriving; a warning to Davi |
| At what point of the preparation does it come in? | The original is kept; preparation comes later |
| How is it offered to those who need it? | One table per subject, with an owner |

A person interviewed in the study summed up the limit of any design: going from the concept to the implementation is different, because the product has its own assumptions about how things ought to work [@huang2026, p. 11]. Another thought that some of the options would not matter in their case. Both are right. The complete list protects you from forgetting, and tires those who already know what they want.

## The size that the reference did not print on the pattern
The public model was born for volumes that overwhelm traditional methods [@nist2019, p. 1]. What is Alameda's volume? Numbers from the case, made up: 400 requests a day, 12 records per request, 2 thousand characters per record.

$$ 400 \times 12 \times 2{,}000 = 9.6 \text{ million characters a day} $$

That is about 3.5 gigabytes a year and **17.5 in five years**. It fits on a memory card. It fits, with room to spare, in the relational database the team already looks after.

This does not make the reference useless. The **functions** still hold: somebody has to collect, prepare and control access, with 17 gigabytes or with 17 thousand times more. What stops holding is the **technology** the design suggests for each one, because it was chosen for another size. It is the difference between copying the functions and copying the parts.

::: exemplo The question of size
Before discussing a box, write your number beside it: how many records a day, how many people querying, how many minutes of waiting are acceptable. Then ask whoever brought the design: "from what number does this part start to pay off?". Whoever can answer knows the part. Whoever cannot knows the leaflet.
:::

## What waiting costs, and when waiting is the mistake
"And what if you need it next year?", asked Gustavo. The first pass answered with a good sentence. Let us answer with a sum.

Keeping a function ready that nobody uses costs $c$ a month. If the need arrives $m$ months from now, waiting saves $c \cdot m$. In exchange, a bill for rework $R$ arrives: redoing parts of what was designed without it. Waiting pays when

$$ R < c \cdot m $$

For real time, $c = 12$ thousand:

| The need arrives in | Waiting pays if the rework costs less than |
|---|---|
| 3 months | 36 thousand |
| 6 months | 72 thousand |
| 12 months | 144 thousand |
| 24 months | 288 thousand |

```svg alt="A line rising from zero to 288 thousand in 24 months. Below it, waiting pays; above it, build now. Marks at 3 months, 36 thousand, and at 12 months, 144 thousand" legenda="Mark the likely month at the bottom and the cost of rework on the vertical. The point fell below the line: wait. It fell above: build. What decides is the slope, which is the monthly price of the idle box."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 34V214H330" fill="none" stroke="#64748b" stroke-width="2"/><text x="48" y="159.0" font-size="15" text-anchor="end" fill="#b9c5d2">100</text><path d="M56 154.0H320" stroke="#22303f" stroke-width="1.5"/><text x="48" y="99.0" font-size="15" text-anchor="end" fill="#b9c5d2">200</text><path d="M56 94.0H320" stroke="#22303f" stroke-width="1.5"/><path d="M56 214.0L320 41.20000000000002V214.0z" fill="#173a30"/><path d="M56 214.0L320 41.20000000000002" stroke="#facc15" stroke-width="3.5"/><text x="226.5" y="185.2" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">waiting pays</text><text x="128.6" y="72.4" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">build now</text><circle cx="89" cy="192.4" r="5" fill="#facc15"/><text x="99" y="206.4" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">36</text><circle cx="188" cy="127.60000000000001" r="5" fill="#facc15"/><text x="198" y="141.60000000000002" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">144</text><text x="122" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">6</text><text x="188" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">12</text><text x="254" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">18</text><text x="320" y="234" font-size="15" text-anchor="middle" fill="#b9c5d2">24</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#b9c5d2">months until the need arrives</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#b9c5d2">Vertical: cost of rework, thousands.</text></svg>
```

And if the need **may** never arrive? Suppose a 40% chance that it appears within three years and, if it does, on average in month 18. The expected time with an idle box is $0.4 \times 18 + 0.6 \times 36 = 28.8$ months, or 345.6 thousand. The rework is only paid in 40% of cases. So waiting pays as long as $0.4\,R < 345.6$, that is, as long as the rework costs less than 864 thousand.

Doubt favours waiting. It is the part of the sum that the argument "better safe than sorry" tends to hide: guarding against something that may not happen is paid for every month, with certainty.

::: limite When this sum lies
It supposes that waiting hurts nobody. If the postponed function protects people, as access control does, the right-hand side gains a harm that is not measured in thousands. It also supposes that you can add it later. Some choices do not come back: **data that was not kept in April does not exist in September**. Postpone parts that can be connected later. Do not postpone what records the past.
:::

That is why the ninth function, keeping versions of the rule, has no sum for waiting. Each month without it wipes out a piece of the proof. The price of one day without recording is in [aula:fasec].

## The postponed box had a person inside it
Go back to the bank's sheet, to the row nobody discussed:

| Function | Destination | Reason | Price |
|---|---|---|---|
| Train models | Postpone | Nobody asks for it. Comes back with a question that a query cannot answer | 0 |

Iara reads the row to the room and is about to move on to the next. From the other side of the table, Nádia says: "**I** ask for it".

She was hired four months ago to build models. She left a job to do it. Since October she has been tidying spreadsheets of times with Davi, waiting for the platform. Iara's sheet has now postponed the platform, and with it the work she was promised.

### What the rule sees and what it does not
Iara has a good rule: a function stays when a signed need uses it. "I would like to work on that" is not a need of the bank's. If the rule gives way for Nádia, tomorrow it gives way for Gustavo. Keeping the box costs 15 thousand a month. In a year, that is 180 thousand to keep a promise Iara did not make.

Nádia is not asking a favour. She has a hypothesis about applications that take too long, and nobody asked her what it was. She is also afraid, and with reason: whoever has no function is the first row of the next cut.

Davi has another interest and admits it: he likes the help. If Nádia goes to the models, he is back to tidying times alone.

And there is Helena, the director, who opened the post after an event at which "every mature bank" had a modelling team. She hired the person before she had the question.

::: exercicio Before you read Iara's way out
Write how you would open the conversation with Nádia, in up to six lines, knowing that the box is **not** coming back this year. Say what is decided, what is not and what you offer.
:::
::: solucao
"Nádia, the modelling function will not come in this year: it costs 15 thousand a month, and no department has signed a need for it. That is decided. What is not decided is your work, and I should have talked to you before the meeting. I would like to hear your hypothesis about the slow applications. I have a piece with no owner and wondered whether it interests you. And if it does not, I would rather know now, so that we can talk to Helena about the post."

**Marking, from 0 to 5.** Gives the whole bad news in the first sentence (1). Separates the box from the person (1). Owns what was missing, without blaming whoever did the hiring (1). Offers something concrete, and not "new challenges" (1). Leaves the door open for a no (1).
:::

### Three paths, and none gives the promise back
**Keep the box so as not to hurt anyone.** Nádia gets the role and, in six months, an unused platform with her name on the invoice.

**Postpone and leave the subject alone.** This is the most common. She stays with the spreadsheets, works it out by herself and leaves at the first offer. The bank will say that the market is competitive.

**Postpone and talk.** This is what Iara did, one day late. She offered the ninth function, the one that exists in no model: keeping the versions of the rule and linking each decision to its own. It is a hard problem, with no owner, and the first one the auditors will look at. With it came one afternoon a week to test her hypothesis on the data that already exists. **Date to decide: 30 June.** If a department signs the question, the box comes back to the table.

Berrin Erdogan and Talya Bauer followed 244 sales staff in 25 shops of a chain in Turkey. Those who felt overqualified for the post tended to be less satisfied and to leave more. Where people had more power over their own work, those effects shrank [@erdogan2009]. We read the abstract. A shop is not a data team, and the study measures what people feel, and not whether the post really was too small. It supports one part of Iara's bet: giving Nádia a piece **to be in charge of**, and not a list of tasks. It does not promise that she will stay.

**The price.** Nádia accepted until June and said, in so many words, that she would look for a job in July if nothing changed. Iara wrote that on the sheet as a risk. Davi lost half of his help. And Helena had to acknowledge, in front of the team, that the post had come before the problem.

**One step up.** A principal adds a column to the deviation register: *who works on this piece, and have we talked to that person?* A postponed function is cheap in the design and may be dear in people. For those who run the organisation, the pattern is also copied in the staff plan. Helena turned down Gustavo's package and had bought, months earlier, one of the eight boxes in the form of a hire.

## "We follow 75% of the model" says almost nothing
The supplier proposes an indicator: the bank uses six of the eight functions, so it is 75% compliant. How many different architectures have that score?

They are the ways of choosing which two are left out: $\binom{8}{2} = 28$. One of them cuts real time and training models. Another cuts access control and operation. The first is prudent. The second is the disaster in "Break it on purpose". **Both score 75%.**

Even if the two cross-cutting ones are fixed, six functions remain that may be in or out, and $2^6 = 64$ possible architectures, before any product is chosen. The sentence "we follow the model" agrees with all of them. That is the answer to the third guess, and the reason this lesson insists on recording deviations: the information lies in **which** parts changed and **why**, and no percentage carries it.

## How many projects pay for a reference made at home
Sometimes the organisation decides to have its own reference, for its teams. When does it pay off?

Let $I$ be the effort to create it, $s$ what each project saves with it and $a$ what each project spends on learning it. The break-even point is

$$ n = \frac{I}{s - a} $$

The effort has a measured scale. In the nine reference projects studied at the clients of a consultancy, it was about 4 thousand to 97 thousand hours; the two largest were at banks [@martinez2017, p. 6]. Take the smallest, 4 thousand hours, and suppose, with made-up numbers, 300 hours saved and 60 of learning per project. That gives $4{,}000 / 240 \approx 16.7$: **17 projects** only to break even.

Alameda has two data projects. Making its own reference would be expensive vanity. For the bank, the public one and the supplier's, read with a pencil in hand, are more than enough. Notice too what happens if the learning goes up from 60 to 250 hours: it takes 80 projects. Poor documentation does not delay the return, it destroys it.

# linhas
## Line 1: separate the structure from the product before discussing the design
When a drawing mixes functions and brands, the conversation slides towards the brands. There is a quick way to separate the two: look for the **same** reference published for another environment and see what changes.

One supplier of a data platform, Databricks, publishes its reference in editions for three clouds. We opened all three on 30 December 2026. The lanes are the same: source, ingestion, transformation, query and processing, serving, analysis and storage. What changes is the name inside each one [@databricks2026].

| What the design shows | AWS edition | Google edition | What this teaches |
|---|---|---|---|
| Continuous ingestion | IoT Core, Kinesis and DMS | Pub/Sub and Datastream | The function is stable; the name belongs to the place |
| Batch ingestion | AppFlow and Glue | Cloud Data Fusion | The same |
| Storage | S3 | Cloud Storage | The same |
| Dashboards | QuickSight | Looker | The same |
| Transform and query | The platform itself | The platform itself | What does **not** change between editions is what is for sale |

The last row is this lesson's reading, and it is the most useful. Compare editions and see what stood still. If it is a function, it is structure. If it is a brand, it is the product of whoever drew it.

The page is open about this. It says that the references show only that cloud's services and the platform itself, although partner tools exist, and that the services were chosen to illustrate, without exhausting the options [@databricks2026]. The information you need in order not to copy is there, in two sentences. The drawing is large and the sentences are small.

## Lines 2 and 3: go down from the sentence to the part, and come back up
"Prove the rule used" is not a requirement that a box can meet. It is a sentence. Taking it apart shows what needs to exist. The technique is the one in [aula:fasec]; here it serves to check the model.

| What Rita needs to show | Data needed | Function that brings it | Is it in the model? |
|---|---|---|---|
| Which request it was | Request number | Collect | Yes |
| What the person stated that day | A copy of the request as it arrived | Store | Yes, if the original is kept |
| Which rule applied | Text of the rule, version and period | Keep versions of the rule | **No** |
| Which version was applied to this request | A link between decision and version | Keep versions of the rule | **No** |
| Who changed the rule, and with what authority | A record of the change | Keep versions of the rule; operate | In part |
| The answer within an agreed time | A query that somebody has already tested | Query | Yes |

Now go up: take each box of the model and ask which row of the table it supports. The boxes with no row are impositions. The rows with no box are deficiencies. The round trip takes an hour and is the whole adaptation in miniature.

Go down **before** opening the supplier's design. Whoever sees eight boxes first starts to phrase needs that fit into eight boxes.

## Line 4: the functions nobody asks for have support in the law
In the meeting, access control and operation survived because Rita and Davi remembered. Memory is a weak control. In Brazil, part of this does not depend on remembering.

Brazil's General Data Protection Law, the LGPD, requires security measures, technical and administrative, to protect personal data. And it says they must be observed **from the conception stage** of the product or service [@lei13709, art. 46]. It also requires a record of processing operations [@lei13709, art. 37]. And it asks that only the minimum needed for the purpose be processed [@lei13709, art. 6].

| Duty | What changes in the adaptation |
|---|---|
| Security from conception | Access control cannot go on the postponed list |
| Record of operations | Missing from the supplier's design? It becomes a row to add |
| Minimum needed | A box that collects "everything, because it may be useful" is an imposition, and is refused |

The third row turns the usual advice to keep everything upside down. Here the **refuse** of the definition finds its use: it is not postponing, it is not doing. This is not legal advice; whoever interprets the law for your case is your legal team. Design that starts from the law is in [aula:lgpd].

In the NIST reference, security and management are fabrics that wrap the five roles, because they affect all of them [@nist2019, p. 10, 19]. The drawing tells the truth. The commercial proposal, which lists eight priced items, turns the fabric into two lines that somebody can strike out. If you can change only one thing in the supplier's proposal, put access and operation inside the price of every other function. What does not appear alone is not cut alone.

## Line 5: turn the supplier's sentence into questions they can answer
| Sentence heard | Question that makes it useful |
|---|---|
| "Large clients buy the whole package" | How many use each part after a year? |
| "It is what mature companies have" | Any of our size? May we talk without you in the room? |
| "It is all integrated" | What happens if I change this part for another? |
| "It follows such and such an institute's model" | Which of its roles are not in your design? |
| "You will need this in the future" | How much does it cost to connect it later, in writing? |

The last question is worth money: the answer is the $R$ in the sum for waiting. A supplier who commits to that number has made the wait safe.

## A deviation is recorded in one row, on the day it is born
In 2005, Bas Graaf, Hylke van Dijk and Arie van Deursen published the evaluation of a reference that was really in use: the one for the program that controls the copiers of Océ, a maker of printing equipment. It served several generations of machines, and the evaluation found few design flaws. The weak point was elsewhere. The parts that could vary were not marked. And **there was no defined way of recording where each product followed the reference and where it moved away from it** [@graaf2005, p. 70].

The consequence runs in both directions. The unrecorded difference gets in the way of taking something new from the reference to the product. And it gets in the way of bringing back to the reference what the product taught [@graaf2005, p. 72].

```svg alt="The reference on top and your architecture below, with the deviation register in between. One arrow goes down with the news; another goes up with what was learned" legenda="Those who think only of compliance draw the arrow that goes down. The one that goes up keeps the reference alive, and it depends on the same register."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="90" y="16" width="220" height="54" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="40" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">The reference</text><text x="200" y="60" font-size="15" text-anchor="middle" fill="#b9c5d2">version and date</text><rect x="90" y="206" width="220" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="230" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Your architecture</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#b9c5d2">what runs today</text><rect x="110" y="112" width="180" height="52" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200" y="134" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Deviation register</text><text x="200" y="154" font-size="15" text-anchor="middle" fill="#b9c5d2">what and why</text><path d="M100 70V196" stroke="#a9bdd3" stroke-width="2.5"/><path d="M100 206l-6 -11h12z" fill="#a9bdd3"/><path d="M300 206V80" stroke="#a9bdd3" stroke-width="2.5"/><path d="M300 70l-6 11h12z" fill="#a9bdd3"/><text x="84" y="132" font-size="15" text-anchor="end" fill="#b9c5d2">goes down</text><text x="84" y="152" font-size="15" text-anchor="end" fill="#b9c5d2">news</text><text x="314" y="132" font-size="15" text-anchor="start" fill="#b9c5d2">goes up</text><text x="314" y="152" font-size="15" text-anchor="start" fill="#b9c5d2">what was</text><text x="314" y="172" font-size="15" text-anchor="start" fill="#b9c5d2">learned</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M300 206V72"/></circle><text x="200" y="282" font-size="15" text-anchor="middle" fill="#e6edf3">Without the register, both arrows stop.</text></svg>
```

This is the bank's sheet. Each deviation takes one row.

| No. | Part of the reference | What we did | Why | What we lost | Who decided | Back on the table when |
|---|---|---|---|---|---|---|
| 1 | Serve in real time | Postponed | No need uses it | Rework estimated at 90 thousand if it arrives | Iara, 14 January 2027 | The fraud area signs a dated request |
| 2 | Train models | Postponed | The same | Little: it can be connected later | Iara, 14 January 2027 | There is a question that a query cannot answer |
| 3 | Query on its own platform | Replaced by the relational database | 17.5 gigabytes in five years; the team already runs it | A migration, if the volume grows a great deal | Davi, 14 January 2027 | It passes 500 gigabytes or 1 minute per query |
| 4 | Does not exist | Added: versions of the rule | Rita has to prove the rule behind each decision | Three weeks of work; a part only we maintain | Rita, 14 January 2027 | The supplier offers something equivalent |
| 5 | Collect "every field" | Refused | Data with no stated purpose | Questions not yet asked cannot be answered | Rita, 14 January 2027 | There is a written purpose |

The trigger numbers belong to the case. Four fields deserve a defence.

**What we lost.** Without it, the sheet is advertising. Every adaptation loses something, and deviation 5 really does lose: one day somebody will want that field.

**Who decided.** A person, with a date. "The project" does not answer the telephone.

**Back on the table when.** This is what separates postponing from forgetting. The condition has to be visible to those who were not in the meeting.

**The version of the reference**, at the top of the sheet: name, edition and date read. Without it, two years from now nobody will know whether the difference came from a choice of yours or from a change in the model.

You also need to write down what is **not** a deviation. If the reference says a part is variable, using the variant needs no row. If you only disagree about the name, note the translation and move on. Nobody reads a sheet with forty rows. When a row asks for more than a sentence of explanation, it deserves a complete decision record, like those in [aula:adrmodelo].

## A good reference says where you may change it
Some make this work lighter. The one Pouya Ataei published in 2024 marks which components are variable and advises on what to do with them. Of the data catalogue, for example, it says that it can be reduced or left out in organisations with few sources, when the origin of each piece of data is not a great concern [@ataei2024].

The advice is good, and notice the condition. The bank has two sources and **does** care about origin. Reading only the first half, the catalogue would go. Reading the whole sentence, it stays. Leaving out a part because the reference allows it is still a decision of yours.

The common architecture for statistical production, created by the official statistics offices of several countries, takes the other road. Those who already use another standard may **map** what they have to what it asks for, without rebuilding from scratch. And when a constraint prevents full compliance, it accepts whatever compliance is practical, because there is still a gain [@cspa2014, p. 16]. Translated to the sheet: "complies with adaptation" is a legitimate destination, as long as somebody writes down which one.

## Test the design with scenarios before you sign
Evaluating a reference is hard for those who created it. The usual methods ask stakeholders to tell concrete situations, and a reference has neither a clear group of stakeholders nor a concrete context. The scenarios become thousands, one for each possible context, or stay so general that they test nothing [@angelov2008, p. 7-8]. To get people from the business, Angelov and colleagues offered a five-hour course on the subject and received 25 people [@angelov2008, p. 10].

Those who **adopt** are in a better position, and almost never use the advantage. You have a context, you have stakeholders and you know their names. What is impossible for the author fits into one of your afternoons. This inference is the lesson's.

Océ shows what can be found. With sixteen scenarios, most were already supported by the design. One, however, exposed a serious flaw: the reference did not accept more than one path for the paper, needed for printing on both sides [@graaf2005, p. 67, 70]. The same evaluation records what was missing: the marketing and maintenance areas were not consulted, and that limited the view [@graaf2005, p. 67].

Four scenarios for the bank, with what the supplier's design answers:

| Scenario | Answer the bank needs | Does the design provide it? |
|---|---|---|
| In September, somebody contests a refusal from April | April's rule, within two working days | No: the function is missing |
| The accounts area changes the form on a Friday | The batch stops and warns Davi, instead of recording it wrongly | In part: it detects failure, not a change of meaning |
| A customer asks for her data to be erased | All the copies located in a single place | The design does not mention it |
| The person who operates it leaves the company | Another takes over in two weeks | It depends on the part, not on the design |

Four rows, and three reveal work that has no box. Call somebody from maintenance into the room. They are the ones Océ forgot, and they tend to know the scenario that hurts.

## When the reference changes edition, compare three things, not two
Two years later, the new edition comes out. The common reaction is to compare the new one with what the bank has. That gives two drawings, many differences and no explanation. The third is missing: **the edition you used**. With all three, each difference explains itself.

| Did the reference change here? | Had we deviated here? | What to do |
|---|---|---|
| No | No | Nothing |
| No | Yes | The deviation still holds; check only the trigger |
| Yes | No | Assess the news: in principle, it suits you |
| Yes | Yes, and now it brings what we added | Retire the home-made part, if the new one does the same |
| Yes | Yes, and in another direction | Sit down and decide again; it is the only case that needs a meeting |

At the bank, suppose the new edition brings a module for rule versions. That is the fourth row. Deviation 4 foresaw it in the trigger field: "the supplier offers something equivalent". The conversation starts with the right question, and not with the surprise of somebody who finds out, late, that they were maintaining by hand something that now comes ready-made.

People who work with code know this three-way comparison, used to merge versions of a text. It only works because somebody kept the common origin. That is why the name and edition of the reference go at the top of the sheet.

# quebre
## What has been measured about using a reference
The supplier says it speeds things up. The architect says it prevents forgetting. What has research found?

Pouya Ataei and four colleagues, among them Elisa Nakagawa, of the University of São Paulo, brought together 57 publications from 1994 to 2026 and scored the strength of the evidence in each one. **None reached the highest band**, that of large industry studies or controlled experiments. Almost half, 47.4%, propose concepts or methods with limited validation [@ataei2026, p. 10]. The text is a preprint from December 2026, not yet peer reviewed, and a single person gave the scores.

| What is said | What evidence exists |
|---|---|
| It speeds up design | 61% sought it, 35% said they achieved it, in a 2014 survey |
| It makes systems interoperate | 55% sought it, 37% said they achieved it, in the same survey |
| It transfers knowledge | It is the most cited goal; they found no controlled study that measures it |
| It improves the quality of the system | One controlled experiment, in one case, with a gain in ease of change |
| It is used in industry | 35 of 162 references, 21.6%, reached the two highest levels of maturity |

All the rows come from the same review [@ataei2026, p. 3, 10-13]. The authors' conclusion fits in one sentence: using a reference is a decision of context, and not a good practice by default [@ataei2026, p. 24].

The nine practitioners they interviewed gave the highest score for importance to one gap: there is a lack of proof that using the reference **causes** quality [@ataei2026, p. 11, 13]. The practical recommendation is to measure beforehand. Note, before adopting, how long a design decision takes and how many defects appear. Without the "before", the "after" proves nothing [@ataei2026, p. 23].

::: limite What this table does not authorise
"There is no strong proof that it works" is different from "there is proof that it does not work". The 2014 survey asks for the perception of those who used one, and is more than ten years old. And almost everything comes from software engineering in general; on **data** references specifically, we found no study that compares projects with and without one.
:::

## Nine projects, 28 people and no figure for savings
The study with the most detail from the inside is by Silverio Martínez-Fernández and colleagues, at an international consultancy, everis. There were nine reference projects at clients: banks, insurers, industry and government. Twenty-eight people answered, in three roles: those who designed, those who built the common parts and those who made applications on top of them [@martinez2017, p. 6-7].

The good side: 82% mentioned lower development cost, through reusing parts, and 78%, better maintenance. The bad side: 63% mentioned the learning curve; 28%, the loss of freedom; 22%, standing still while waiting for the common part to gain a function [@martinez2017, p. 9-10].

Now for what lies between the lines.

- **Nobody showed numbers.** The architects explained why the cost went down and gave no estimate of how much [@martinez2017, p. 9].
- **The weight does not fall on those who design.** No architect mentioned complexity as a drawback. Those who built and used did [@martinez2017, p. 10-11].
- **Learning the basics takes two weeks; understanding in depth, more than a year.** This is the account of one person who made applications [@martinez2017, p. 13].
- **Whoever supplies the reference gains from it.** One architect said that being known as the author of successful references brings prestige. Another, that once you have defined a client's reference you have more chance of developing its applications, because you already know it [@martinez2017, p. 12].

The last point is not an accusation. The company took part in the study and left the sentence in the paper. It is a map of interests, and it holds for any proposal: the design that makes your life smoother also smooths the next sale.

::: limite Who chose the sample
The projects were named by two managers of the consultancy itself, and the authors warn that they may have chosen the most successful ones. Some of the people had never worked without a reference [@martinez2017, p. 14-15]. It is a rich portrait of a house, told by those who live in it.
:::

## What general references forget
João Pedro de Carvalho Castro, Maria Júlia De Grandi and Cristina Dutra de Aguiar, of the University of São Paulo and the Federal University of Minas Gerais, asked a concrete question: which reference is suitable for building a repository of scientific data that other people can find, open and reuse? They examined 323 records and ended up with 23 works [@castro2025, p. 1, 6].

Seven were general references for large volumes of data, some of them much cited. All seven allow analysis at scale. **Three look after metadata**, the description that says what the data mean and where they came from. **None** lets you find the original data through the description, and none meets the principles the repository had to meet [@castro2025, p. 7-8]. That is the answer to the second guess: fewer than half.

The references were not wrong. They were made to answer questions about a great deal of data quickly, and they do. Anyone who copied them for another purpose would build a fast system in which nobody finds anything, and would discover the gap once it was finished. What happens to a place like that is in [aula:pantano].

The same paper brings the best example of honest adaptation that we found. The group had created two references for the same purpose. One leaves the original data with whoever produced them, and gains flexibility and respect for data ownership. The other brings everything together in one cloud, and gains performance and less work for those who supply data. Each gives up what the other protects, and the authors say so plainly [@castro2025, p. 10, 12]. **Same authors, same subject, same principles, two opposite designs.** If even a single team does not arrive at a single design, be wary of anyone who brings the "right model" ready-made.

## The reference may be crooked before it reaches you
Angelov and colleagues proposed that a reference has a better chance of success when three things match: the **context** in which it was born, the **goal** and the **design**. One that wants to standardise the whole market and was written by three people in a laboratory, without the manufacturers, is crooked inside. The proposal came from an analysis of 24 references, in which misalignment went along with the problems reported [@ataei2026, p. 14].

Other groups used the same ruler in new areas. In one, only one of eight references was aligned. In another, five of 24 had no alignment at all between goal, context and design [@ataei2026, p. 14]. And in the mapping of three decades, among those that came to be applied in industry, 77% had had industry's participation in their creation [@ataei2026, p. 15].

The ruler looks backwards. Nobody has tested it as a prediction: classify first, wait, and see who did well [@ataei2026, p. 15]. Use it as a conversation, and not as a score. Three questions translate it to your table: who was in the room when this was written? Does the stated goal match the level of detail? Did anybody like us take part?

## What is lost by copying a supplier's reference
John Klein and colleagues, when creating a reference for the defence area, explained why they did not use the existing ones: they were too general or were not vendor-neutral [@klein2016]. We read only the abstract, and it sums up this lesson's dilemma. The public one does not decide. The supplier's decides for you.

Copying the second seems to save time. The bill for what is left along the way:

| What is lost | How it shows in practice | What saves you |
|---|---|---|
| **What lies outside the drawing** | Tools the supplier does not sell do not appear, and the team concludes they do not exist | Comparing with a neutral model, role by role |
| **The size** | Parts for millions of records, used for hundreds | Writing your number beside each box |
| **The reason** | Nobody knows why the part is there, and nobody dares remove it | The "why" column of the sheet |
| **The deficiencies** | What has no box is not discussed | Going down from the need before opening the design |
| **The way out** | The links between parts use the supplier's own format | Asking, for each part, what it can be exchanged for |
| **The negotiating table** | The design is already in the minutes when the price arrives | Adapting before asking for a proposal |

The fifth row has a lesson of its own, [aula:lockin]. The sixth is the most forgotten. A design approved with the product's name inside it is a purchase already decided, without anybody having compared prices.

::: debate Copy, adapt or start from scratch
**Copying** has serious defenders. Whoever uses the part as it comes receives fixes, documentation and trained people. Each adaptation is one more thing to maintain alone. This weighs more when the team has three people.

**Starting from scratch** has a good argument: nobody is tied to somebody else's imagination. It has a known cost: forgetting what does not hurt in the first month, such as access, backups and operation.

**Adapting** costs the discipline of recording. Without the record, it is the worst of the three: it has the strange parts of the copy and the loneliness of starting from scratch.

**Where each one is right.** Copy when your problem is the common one and your size is that of the pattern. Start from scratch when there is no reference for your class. Otherwise, adapt, and doubt yourself if the sheet goes beyond ten rows. Ten deviations in eight boxes say that you chose the wrong reference.
:::

The "ten rows" is this lesson's practical guess.

## A reference that states its price at the door
The common architecture of the statistics offices, from 2014, does something rare. Among the changes it asks of those who join, it includes a **sense of compromise**: accepting that nothing will be optimised for local use, because the target is corporate or international use [@cspa2014, p. 10]. It also warns that it was designed for offices with maturity in architecture and a modern technical environment, and that it covers statistical production, not the whole organisation [@cspa2014, p. 6].

It is the label missing from Gustavo's design: who it is for, what it covers, what you give up.

In 2017, the same group produced the first version of a common statistical **data** architecture. And it approved a second phase for 2018, to reach a more robust version, **validated against use cases**, with guidance on implementing it [@hlgmos2018, p. 4-5]. The order deserves attention: the design came before the validation. Those who adopted the first version helped to test it, knowingly or not.

What we do not know: how many offices use it today and with what result. The group's page refused our reading, and the reports we opened tell what was produced, not what changed in each office.

## The Brazilian statistics office adapted, and the second version got smaller
The geosciences directorate of IBGE, Brazil's statistics and geography office, needed to describe how official geographical information is produced. In 2018 it found no similar reference, in Brazil or abroad. So it started from one that served a neighbouring subject: the international model of **statistical** production processes, which the office itself already used. It kept the structure and the logic, and changed the content to what belongs to maps, measurements of the Earth and the environment [@ibge2025, p. 8-9].

Three decisions recorded in the document hold for any adaptation.

- **The name.** They replaced "business processes" with "production processes", to make clear what it was about, and kept the English acronym, because people already used it and because it helps comparison with the original model [@ibge2025, p. 5].
- **The test with people.** The first version went through a workshop with about 80 technical staff. The second was opened to comments from the whole directorate and then simulated on real products, with about 30 [@ibge2025, p. 8].
- **The cut.** The second version, published in 2025, went down from **46 to 35 processes**. Among those that left were the ones devoted only to metadata, because looking after the description of data runs through the whole of production and does not fit in one stage [@ibge2025, p. 10].

The last point confirms, by another road, the NIST fabrics. A cross-cutting function drawn as a box becomes the task of somebody at the end of the queue. And the reduction goes against the intuition that adapting always means adding.

::: limite Who tells the story
The document is IBGE's own, not an external evaluation. It describes the model and the changes; it does not measure whether production got better. And it deals with processes, which are relatives of reference architectures, and not the same thing.
:::

## Whoever proposes the reference tends to be the one who evaluates it
Look at how data references are tested.

Daniel de Souza, in a master's dissertation at the University of Brasília, proposed one for processing data streams and tested it by building a concrete architecture. The experiment shows a technical trade-off well: counting distinct visitors approximately used about 57 thousand kilobytes of memory, against 1.68 million for the exact count, with an error close to 2% [@souza2015, p. 54]. This proves that **that technique** works. It does not compare the reference with what the team would do without it.

Andreiwid Corrêa, in a doctoral thesis at the University of São Paulo, did the first half of the work in a way that is hard to beat: the requirements came from the problems found in **561 websites of Brazilian municipalities** that publish public accounts. The validation used the perception of outsiders and a prototype [@correa2017]. We read only the abstract.

Ataei's was evaluated at a subsidiary of a company with more than 6 thousand people, with a prototype and a known method of analysis [@ataei2024]. One case.

These are honest works, with what one person can do in a master's or a doctorate. The pattern, however, is clear: whoever creates evaluates, once, soon after creating. Nobody goes back three years later to see what is left. That is why your deviation sheet is worth more than it seems. It is the observation that the literature does not have.

## Who pays when the design arrives ready-made
**Those who build on top.** At the consultancy studied, those who made applications were the ones who most often mentioned the learning curve: nine out of ten [@martinez2017, p. 10]. These people are rarely in the meeting that chooses. Invite one.

**The small team.** A reference designed for a national bank, adopted by a cooperative, gives three people the work of twenty. The drawing does not show how many hands it asks for. Ask.

**Those who are in the data.** The "collect" box does not distinguish a company's address from the address of a person under threat. A general reference does not know who is in your records. If there are children, health or location, the adaptation starts there, and not with the technology.

**Those who were not imagined.** If the model supposes that every source is a system connected to the network, the unit that sends a spreadsheet once a month becomes an "exception". The right name is another: it is a source the design did not foresee. That is the design's deficiency, not the unit's.

# agora
## A plan of five meetings
1. **First meeting, with no design in the room.** Write the needs, one sentence each, with the name of whoever signs. Take each sentence down to the data and the function it demands.
2. **Second meeting.** Write your numbers: records a day, people querying, acceptable wait, how many people operate it.
3. **Third meeting.** Open a neutral model and the supplier's reference. Compare them role by role. Mark impositions and deficiencies.
4. **Fourth meeting.** Give each difference a destination: keep, postpone, replace, add or refuse. Do the sum for waiting on the two most expensive boxes.
5. **Fifth meeting.** Fill in the deviation sheet, with the version of the reference at the top. Invite one person who will build on top and one who will answer on Sunday. Ask each: "what is missing here?"

The number of meetings is this lesson's suggestion. The order matters more: whoever opens the design in the first meeting rarely goes back to step 1.

## Exercises, from recognition to the test
::: exercicio 1. Which destination is this?
Give one of the five destinations, with a sentence of reason: (a) the reference brings a data catalogue, and the library has three tables and one person; (b) it brings a database specialised in text, and the team already runs a relational one whose text search is good enough; (c) it says nothing about erasing the data of those who ask; (d) it says to collect the phone location of whoever opens the choir's app; (e) it brings access control, and nobody asked for it.
:::

::: solucao
(a) Postpone, or replace with a page describing the three tables. The function stays; the part waits. (b) Replace: same role, another part, already known. (c) Add. It is a deficiency, and it has support in law. (d) Refuse. No purpose justifies it, and postponing would leave the door open. (e) Keep. "Nobody asked" is no reason to remove a cross-cutting function.

Notice (a) and (b): the function and the part had different destinations. Whoever gives a single destination to the whole box loses that difference.
:::

::: exercicio 2. Structure or product?
You receive two editions of the same reference. In edition 1: "ingestion by Alpha, storage in Beta, transformation in Zeta, dashboards in Gamma". In edition 2: "ingestion by Delta, storage in Epsilon, transformation in Zeta, dashboards in Theta". What is structure, what is illustration and what is for sale? What question do you ask?
:::

::: solucao
Structure: the four functions, the same in both. Illustration: Alpha, Beta, Gamma and their counterparts, which change with the environment. For sale: Zeta, the only brand that did not change.

The question: "what part of what we write in Zeta works outside it, and what will we have to rewrite?" It is not an accusation. It is the size of the rope, the subject of [aula:lockin].
:::

::: exercicio 3. The sum for waiting
A function costs 8 thousand a month while idle. The supplier promises, in writing, to connect it later for 70 thousand. (a) From which month does waiting pay? (b) A director says that the need arrives in 6 months, for certain. What do you recommend? (c) And if she says "perhaps, about 30%, at some point in the next two years", with an average of month 12 if it happens?
:::

::: solucao
(a) $70 / 8 = 8.75$. If the need arrives from the ninth month onwards, waiting pays.

(b) In 6 months, waiting saves 48 thousand and costs 70. Build now, if the certainty is real. Ask her to sign the need, with a date. Half of all certainties vanish at that request, and that proportion is a guess of ours.

(c) Expected months with an idle box: $0.3 \times 12 + 0.7 \times 24 = 20.4$. Savings: 163.2 thousand. Expected rework: $0.3 \times 70 = 21$ thousand. Waiting pays with room to spare. Before signing, ask the question the sum does not ask: while you wait, does any data disappear that cannot be recovered?
:::

::: exercicio 4. The same score
A public body measures the "compliance" of its departments with a model of 10 functions. Two departments scored 80%. (a) How many combinations give that score? (b) If 3 of the 10 are cross-cutting and mandatory, in how many of them is at least one cross-cutting function missing? (c) Propose a better measure.
:::

::: solucao
(a) $\binom{10}{2} = 45$. (b) Those that cut only ordinary functions are $\binom{7}{2} = 21$. In the others, $45 - 21 = 24$, at least one cross-cutting function is missing. **More than half the ways of scoring 80% leave a hole in security or operation.**

(c) Three numbers, instead of one: cross-cutting functions present, out of 3; differences with a reason and an owner, out of all differences; and differences whose review trigger has passed. A department with 60% and everything explained is in better shape than one with 80% and no reasons.
:::

::: exercicio 5. The sheet that is no use
Criticise and rewrite: "Deviation 4. We do not use the quality module for strategic reasons. Impact: low. Owner: IT. Review: when convenient."
:::

::: solucao
"Strategic reasons" hides the reason. "Low" does not say for whom. "IT" does not answer. "When convenient" never comes.

Rewritten, with made-up facts: "Deviation 4. We did not switch on the quality module. Reason: it costs 9 thousand a month, and today there are two tables, checked by a daily count. We lose: the count does not notice a wrong value, and a changed address gets through. Decided by: Caio, 3 February 2027. Back on the table: with five tables, or at the first error that reaches a customer."

The good version is longer and admits a weakness. That is why it convinces.
:::

## Qualifying question: the seven o'clock bus
::: exercicio 6. The Jequi Consortium
The Jequi Consortium, fictional, brings together 14 municipalities that hire school transport. The committee decides in two weeks whether to sign for a data platform. The documents:

- **Supplier's proposal.** A reference with ten functions, for 96 thousand a month. "Three networks like yours already use it." Without prediction by machine learning, 61 thousand.
- **Need 1, education departments.** To know, by 7 in the morning of the next day, how many children were transported on each route.
- **Need 2, internal control.** To recalculate the bill paid to the transport companies in any month of the last five years.
- **Need 3, families' association.** To receive a warning when the bus is more than 10 minutes late. The request is signed and has a date: the start of term.
- **Volume.** 380 buses, one position every 30 seconds, 6 hours a day, 200 days a year, about 100 characters per position.
- **Payment rule.** It changed four times in five years. The system keeps the current one. When asked, the supplier replied: "the rule stays in your application".
- **Sources.** Nine municipalities have trackers on their buses. Five send a spreadsheet once a month.
- **Team.** Two people. One leaves in March.
- **References.** Of the three networks mentioned, one replied: "we use the dashboards; the rest is switched off".

Write the recommendation on one page, with the deviation sheet, what is still to be found out and what would make you change position.
:::

::: solucao
**What the documents say when they are crossed.** There are $380 \times 120 \times 6 = 273{,}600$ positions a day, close to 13 a second. In a year, 54.7 million, some 5.5 gigabytes. Small for the reference, which was made for a great deal more.

**The trap.** Whoever learned the first pass by heart will postpone real time. Here it has a name, a signature and a date: need 3. It stays. What does not have to stay is the large part. Thirteen records a second and a warning with a tolerance of 10 minutes fit into something modest.

**The deficiency.** Need 2 is not met by any of the ten functions. Without the four old rules, no month before the last change can be recalculated. The supplier's reply is correct, and it says whose work it is. It is the most urgent task, because whoever remembers the old rules may be the person who leaves in March.

**The source the design did not see.** Five of the 14 municipalities send a monthly spreadsheet. For them, needs 1 and 3 are impossible with any platform. Signing without saying so promises a warning to families who will not receive one.

**The children.** A bus's position together with a passenger list reveals where a child is. The law requires children's and adolescents' data to be handled in their best interest, with rules of its own [@lei13709, art. 14]. Keeping the position apart from the list, with short and recorded access, comes before the first line of technology. Ask for an opinion from whoever answers for this at the consortium.

**Answer A: adapt, in two stages.** Now: recover the old rules, connect the nine municipalities, a daily count and a simple warning. Later: the five that are missing, with an agreement for daily sending or a tracker. Machine learning postponed, with a trigger. Ask for a price per function, not for the package.

**Answer B: start without a platform.** One person, an ordinary database and three months of measurement. Defensible, because the team is tiny and one of the networks mentioned uses only the dashboards. The risk is the departure in March: with one person, anything home-made is fragile.

**Answer C: contract it as operated by the supplier, with a reduced scope.** Defensible for the same reason that weakens B. It demands a written way out and data in an open format.

**What stands up least** is signing for the ten functions, or the nine, "because three networks like ours use it". One of them has already said that it does not.

**What to find out first.** Where the old rules are, on paper or in memory; how many children live in the five municipalities without trackers; how much each function costs separately; who holds the telephone at 6 in the morning.

**What would change the recommendation.** If the old rules no longer exist, need 2 has to be renegotiated with internal control, and no architecture solves it.

**Marking criteria.** A good answer (1) does the volume sum and uses it; (2) keeps real time and replaces the part; (3) finds the missing rules and puts them first; (4) tells the families of the five municipalities what will not happen; (5) deals with the children's location before the technology; (6) uses the reply from the network mentioned without taking it as general proof, since it is only one; (7) records deviations with a loss and an owner. Whoever chooses between A, B and C without saying what would change the choice loses marks.
:::

## A piece of research that fits in one semester
**Question.** In data projects that started from a reference, does recording the reason for each deviation shorten the time to decide when the reference changes version?

**Method.** Choose six to ten projects that use the same public reference. Reconstruct the deviations by comparing the design with what runs. Classify each one: with a recorded reason, with a reason only in memory, with no known reason. Present the teams with a real change in the reference and measure the time to the decision, with the conversation recorded.

**Data.** Designs, decision records and interviews. No names of people or clients.

**Threats to validity.** Teams that record may be better at everything. One way out is to compare deviations **within** the same team, those recorded and those not. The researcher's comparison also makes mistakes: ask a second person to classify a part, and report how far the two agree.

**What would change the conclusion.** If the deviations without a record are decided as quickly as the others, the sheet serves for giving account, and not for deciding. It would still have value, under another name.

# lembrar
## What is firm and what is a bet
**Firm, by reasoning.** A reference serves a class and, for that reason, cannot know your size, your sources or your rule. A compliance percentage does not distinguish a prudent cut from a hole. Waiting pays as long as the rework costs less than the monthly fee for the months of waiting, provided no data is lost in that time.

**Firm, by document.** The NIST model says that it is not the architecture of any system, and the series warns that it is not an official position of the institute. IBGE adapted an international model and, in the second version, went from 46 to 35 processes.

**Measured, with caution.** Those who adopt seek more than they say they achieve. The learning curve is the most common complaint at the consultancy studied. Among seven general data references, three look after metadata. These are perceptions, one case and one review with its own criteria.

**This lesson's bet.** That the deviation sheet improves later decisions. The Océ case shows the problem that arises without it. We found no study that measures the gain from having one.

## Three open discussions
**Does the reference cause quality, or do good teams use references?** The 2026 review treats this question as the most important gap for those who work in the field [@ataei2026, p. 13]. *How to investigate:* measure decision time and defects before adoption, and compare with a similar unit that has not adopted yet. *Threat:* the unit that adopts first tends to be the keenest.

**How long does a reference last in a field that changes fast?** One of the people interviewed in the same review said that the current wave of artificial intelligence makes teams discard established references and start again; the authors say that this needs following over time [@ataei2026, p. 15, 20]. *How to investigate:* follow the versions of a public reference and count, at each edition, how many parts changed name, how many changed function and how many disappeared. *What would change the conclusion:* if the functions stay and only the names change, the field moves more slowly than it seems.

**Who will read the reference from now on?** Seven of the nine people interviewed linked its future to artificial intelligence programs: as readers that build systems from the design, or as the force that makes references old [@ataei2026, p. 20]. If a program is going to build the system from the reference, it will build all ten boxes, because nobody told it about the others. This last sentence is the lesson's inference, and it gives a cheap experiment: hand over the reference with and without the deviation sheet, and compare what comes out.

## What would make this lesson change its advice
A study that followed faithful copies and adaptations for some years and showed the copies with fewer failures and lower cost, even in small organisations. The argument of those who copy is serious: a standard part has more people looking after it. If the data confirmed it, the best advice would be to change the problem to fit the pattern. In some subjects, such as payroll, perhaps it already is.

## For Monday
1. Find the reference your project says it follows. Note the name, the edition and the date. If nobody knows the edition, you already have the first deviation.
2. Write your number beside three boxes of the design.
3. Look for a signed need that has no box. It is the question nobody asked.
4. Choose the most expensive unused part and ask how much it costs to connect it later, in writing.
5. Fill in one row of the sheet, with the field "what we lost". Show it to whoever disagreed with the decision.

And when should you do **none** of this? With one source, one question and one person who reads the answer, a scheduled query is enough, and the reference asks for ten minutes of reading, so as not to forget access and backups. Come back to it when the second source or the first audit appears.
