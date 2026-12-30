# ideia
## The computer is usually the newest part
The word mainframe makes people picture an old machine. The audit reports tell another story. In 2025 the audit office of the United States Congress, the GAO, listed the 11 federal systems most in need of modernisation. The systems were between 23 and 60 years old. The hardware they ran on was between six months and 23 years old [@gao2025]. Nine years earlier, the same office had described the central file of income tax payers: about 56 years of life, written in assembly language, on an IBM mainframe already swapped for a more modern model [@gao2016, p. 28].

So what is sixty years old is something else. To decide between coexisting, moving and replacing, you need to know what. This lesson separates six layers, from the quickest to change to the hardest:

- **Hardware.** The equipment. It gets replaced every few years.
- **Runtime.** The operating system, the screen manager, the night-time scheduler, the password vault.
- **Data.** The files, the databases and the way each number is stored.
- **Text.** The program, in COBOL or another language.
- **Rule.** What the program decides: cut the penny, add the dependant, block the account.
- **People.** Those who know why the rule is like that, and what to do when it fails at three in the morning.

```svg alt="Table with six layers and four paths. Coexisting keeps almost everything; moving changes runtime and hardware; converting also changes the text; replacing changes the rule too. People may change in all four" legenda="Read down a column: each red square is one thing to prove. Read the whole first row: no path leaves people where they were. The table is this lesson's own."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="142" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">coexist</text><text x="214" y="40" font-size="15" text-anchor="middle" fill="#a9b7c6">move</text><text x="290" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">convert</text><text x="362" y="40" font-size="15" text-anchor="middle" fill="#a9b7c6">replace</text><text x="12" y="75" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">People</text><path d="M130 82L142 58L154 82Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M202 82L214 58L226 82Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M278 82L290 58L302 82Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M350 82L362 58L374 82Z" fill="none" stroke="#facc15" stroke-width="3"/><text x="12" y="113" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Rule</text><circle cx="142" cy="108" r="11" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="214" cy="108" r="11" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="290" cy="108" r="11" fill="none" stroke="#34d399" stroke-width="3"/><rect x="349" y="95" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="151" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Text</text><circle cx="142" cy="146" r="11" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="214" cy="146" r="11" fill="none" stroke="#34d399" stroke-width="3"/><rect x="277" y="133" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="349" y="133" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="189" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Data</text><circle cx="142" cy="184" r="11" fill="none" stroke="#34d399" stroke-width="3"/><path d="M202 196L214 172L226 196Z" fill="none" stroke="#facc15" stroke-width="3"/><path d="M278 196L290 172L302 196Z" fill="none" stroke="#facc15" stroke-width="3"/><rect x="349" y="171" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="227" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Runtime</text><circle cx="142" cy="222" r="11" fill="none" stroke="#34d399" stroke-width="3"/><rect x="201" y="209" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="277" y="209" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="349" y="209" width="26" height="26" rx="5" fill="#fb8b8b"/><text x="12" y="265" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Hardware</text><path d="M130 272L142 248L154 272Z" fill="none" stroke="#facc15" stroke-width="3"/><rect x="201" y="247" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="277" y="247" width="26" height="26" rx="5" fill="#fb8b8b"/><rect x="349" y="247" width="26" height="26" rx="5" fill="#fb8b8b"/><circle cx="22" cy="300" r="8" fill="none" stroke="#34d399" stroke-width="3"/><text x="36" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">stays</text><path d="M104 308L112 292L120 308Z" fill="none" stroke="#facc15" stroke-width="3"/><text x="127" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">may change</text><rect x="236" y="292" width="16" height="16" rx="3" fill="#fb8b8b"/><text x="259" y="305" font-size="15" text-anchor="start" fill="#a9b7c6">changes</text></svg>
```

The three paths of the first pass touch different layers. Between moving and replacing there is a fourth, which conversations tend to hide inside one of its neighbours: **converting**, that is, translating the text into another language and promising that the rule stayed the same.

::: definicao Coexist, move, convert and replace
**Coexist**: the text and the runtime stay; screens, APIs and copies of data grow around them. **Move**: the text stays and the runtime changes. **Convert**: the text changes and the rule, by promise, stays. **Replace**: the rule is rewritten, and may change on purpose. Each layer that changes is a **duty of proof**: someone has to show that the result is still acceptable.
:::

The definition is this lesson's own. It is a tool for reading proposals. When a supplier says "migration", ask which layers change. The answer tells you what has to be proved, and the proof is where the schedule comes from.

## Four risks, and no path avoids them all
The question "which path carries the least risk?" has no answer, because the word risk joins four things together.

| Risk | What can happen | What increases it |
|---|---|---|
| To the result | The sum comes out different and nobody notices | Converting and replacing |
| To continuity | The support, the part or the person comes to an end | Coexisting without a plan |
| To money | The promised saving never appears | Moving and converting, during the crossing |
| Of paralysis | The rule needs to change and cannot | Coexisting; and any project that freezes the old system |

The fourth is the one people forget. Two cases in this lesson turn on it, one from Brazil and one from the United States, and in both the old system calculated correctly. The trouble was not being able to change in time.

The table has a practical consequence. Standing still is also a bet, with its own risk and its own expiry date. The difference is that nobody signs it. A replacement project has a budget, an owner and a committee. The decision not to replace tends to happen for want of a meeting.

## "Legacy" is a compliment with a complaint inside
Keith Bennett defined legacy systems in 1995, informally, as large systems that we do not know how to cope with and that are vital to the organisation [@bennett1995]. Both halves matter. The system reached thirty only because it was needed every single day.

The people who work with them agree. Ravi Khadka and colleagues, in the Netherlands, interviewed 26 professionals and then surveyed another 198. People value the old systems highly, and the obstacles they point to are also about business and organisation [@khadka2014].

Governments have begun to write the definition without mentioning age. In August 2026 the United Kingdom adopted one that rests on **unacceptable burden or risk**, and it states that age, type of technology and being out of fashion do not count. A system is legacy when it fails any one of seven criteria. They include a lack of support, a lack of people who understand it and an inability to meet the current need [@gdslegado2026]. By that ruler, a COBOL program with a team, a contract and tests is not legacy. A three-year-old system that only one person understands is.

## What belongs to the neighbouring lessons
What it costs to keep two environments is in [aula:dualrun]. The price of changing supplier belongs to [aula:lockin], and the written plan for leaving, to [aula:saida]. Comparing the outputs of both sides with real traffic is [aula:sombra]. Diverting one journey at a time is in [aula:strangler], and the system whose answers only one person knows, in [aula:pessoachave]. Classifying dozens of applications at once is the subject of [aula:setecaminhos].

Here the object is one: a large system, which calculates somebody's money or entitlement, and a comparison of the paths by what each can spoil.

# imagine
## The oven gets the recipe right and the unseen cake wrong
**Where it works.** Customers compare cake with cake, not oven with oven. That is the insurer's constraint: what is protected is the result. The story is also right to separate the equipment from the recipe, which are different layers.

**Where it misleads.** The baker tastes the cake and knows at once whether it has changed. A calculation has no taste. A one-penny difference passes through the kitchen, the packaging and the delivery without anyone pulling a face. That is why the proof, here, has to be built.

**What it hides.** In the cake shop, the person who can light the fire appears in passing, as part of the problem. On the mainframe, that person is the only complete documentation. They turn up in almost every case below, sometimes by their absence.

# preveja
## "COBOL is to blame" explains less than it seems to
In March 2020 millions of people in the United States claimed unemployment benefit at the same time. Several state systems seized up, and the news elected a culprit: a language from 1959.

Michael Navarrete, an economist at the Federal Reserve Bank of Atlanta, turned the headline into a measurable question. He compared the 28 states that still used COBOL in their benefit system with the 22 that had already replaced it. From March to December 2020, card spending fell by 2.8 percentage points more in the first group. The share of claims delayed by more than 70 days rose by an extra 2.1 points [@navarrete2026, p. 1, 14].

The number is large, and it is worth reading what it measures.

- **COBOL is a marker, not the isolated cause.** The author uses the language as an indicator of a system that was not modernised. He writes that COBOL can do the same tasks as a modern language. The delay may come from a poor website, from the lack of a mobile version or from the platform [@navarrete2026, p. 2, 6].
- **Before the pandemic, the picture was reversed.** The states with COBOL had a **smaller** share of very late claims. The old system became a limit when volume exploded and the rules changed in a hurry [@navarrete2026, p. 9].
- **The states were not drawn at random.** Those that had replaced it tended to be the ones with less generous benefits. The author controls for this, tries other methods and acknowledges the threat [@navarrete2026, p. 7, 19].
- **The estimate changed with revision.** The abstract of a 2021 version spoke of 3.7 points [@navarrete2021]. The 2024 thesis already had 2.8 [@navarrete2024].

The lesson for your own prediction: an old system can be the most reliable one in the house in an ordinary year and the worst in the year the law changes. Asking "does it work?" covers half the subject. The other half is "how long does it take to accept a new rule?".

## "Moving is cheap, because nothing changes"
The text changes little. Almost everything else changes, and everything else was not documented. In the largest change of this kind that the British government describes, eleven benefit systems left the mainframe with the program converted and the rule kept. The service that ran the pension system's night batches had to be redesigned from top to bottom: it was old and complex and, in the team's words, nobody was left who knew it [@dwp2021].

## Those who study the subject tend to sell one of the answers
Search for "cost of leaving the mainframe" and the answers contradict each other with great confidence.

| Who is speaking | What they claim | What they sell |
|---|---|---|
| IBM, in a 2013 presentation | In 96% of 97 studies with customers, leaving would cost more than staying [@ibmeagle2013, p. 5] | The mainframe |
| AWS, read on 29 December 2026 | The tool that analyses and converts is free; you pay for what gets created in the cloud [@awstransform2026] | The destination |
| GAO, in 2026 | One completed exit expected to save 48 million dollars and saved zero [@gao2026, p. 15] | Nothing |

IBM's 97 studies were done free of charge, by the company itself, for customers who were thinking of leaving. It is a sample chosen by someone with an interest in the result, and it still informs: it shows that 93 calculations can be built in which staying is better. The free tool informs too. It shows that the supplier does not see conversion as the costly part.

We did not find, in this search, an independent study with many migrations, cost measured before and after, and a published method. Anyone who says "most of them save" or "most of them fail" owes you the source.

# rodar
## One pension system, three documents and a rule that nobody moved
Seguradora Jequitibá's morning is invented. There is a real case, with public documents, in which the same system went through two of the three paths. It is the one that works out and pays the State Pension in the United Kingdom.

```svg alt="Timeline of a British pension system: 1988 goes live; 2005 gets a new screen; 2013 the audit finds it stable; 2021 it leaves the mainframe; 2021 another audit finds 134,000 people underpaid" legenda="From top to bottom, the same system. Green marks the two paths, coexist and move. The red one was born long before 2021, and neither path touched it."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><path d="M70 20V330" stroke="#94a3b8" stroke-width="3"/><circle cx="70" cy="36" r="9" fill="#6aaeff"/><text x="54" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">1988</text><text x="92" y="38" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">goes live</text><text x="92" y="58" font-size="15" text-anchor="start" fill="#e6edf3">on the mainframe</text><circle cx="70" cy="102" r="9" fill="#34d399"/><text x="54" y="107" font-size="15" text-anchor="end" fill="#a9b7c6">2005</text><text x="92" y="104" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">coexist</text><text x="92" y="124" font-size="15" text-anchor="start" fill="#e6edf3">a new screen on top</text><circle cx="70" cy="168" r="9" fill="#facc15"/><text x="54" y="173" font-size="15" text-anchor="end" fill="#a9b7c6">2013</text><text x="92" y="170" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">audit 1</text><text x="92" y="190" font-size="15" text-anchor="start" fill="#e6edf3">stable, 2.3% of the cost</text><circle cx="70" cy="234" r="9" fill="#34d399"/><text x="54" y="239" font-size="15" text-anchor="end" fill="#a9b7c6">2021</text><text x="92" y="236" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">move</text><text x="92" y="256" font-size="15" text-anchor="start" fill="#e6edf3">leaves the mainframe</text><circle cx="70" cy="300" r="9" fill="#fb8b8b"/><text x="54" y="305" font-size="15" text-anchor="end" fill="#a9b7c6">2021</text><text x="92" y="302" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">audit 2</text><text x="92" y="322" font-size="15" text-anchor="start" fill="#e6edf3">134,000 underpaid</text></svg>
```

**Coexist.** The system went live in the late 1980s; the 2013 audit says 1987, with full roll-out in 1991, and the 2021 one says 1988 [@naopensao2013, p. 11; @naoerro2021, p. 24]. In 2005 the department put a new layer on top, so that staff would not need the old screens. Eight years later, the audit found the whole robust, stable and well managed. It met its availability target in 23 out of 24 months. It cost 8.9 million pounds in the year, or 2.3% of the cost of the service [@naopensao2013, p. 4].

Stop at that percentage. A service with about six thousand people spent two pence in every pound on the computer that everyone wanted to replace. The saving available from replacing it had a low ceiling. The reason to leave was on another line of the same report: the supplier had announced that it would stop supporting the environment in 2020, because the people who knew it were becoming scarce [@naopensao2013, p. 5]. It was a risk to continuity, not to money.

**Move.** The department brought the project in-house in 2016. It began with one of the smallest systems, the winter fuel payment, and went up in size as it learned. By March 2021 eleven systems had left the mainframe, with about 26 million lines converted and 10 billion rows of data. The team states that it did not lose a day of operation and that the batches became 50% to 60% quicker [@dwp2021]. The account comes from those who did the work, not from an audit. The sequence, from smallest to largest, is the part any organisation can copy.

**What stayed in place.** Six months later, another audit examined the payment of those same pensions. It estimated that 134,000 people had been underpaid, over many years, by a total of 1.053 billion pounds [@naoerro2021, p. 2, 42]. The calculation was not defective. The error sat between the systems. When a person turned 80, or when their spouse retired, someone had to review the amount. The prompt for that review was set **by hand**, by the caseworker, and sometimes it was never set, or it was set and nobody acted. The rules were fully understood only by a small group of specialists [@naoerro2021, p. 8, 26].

::: limite What this case does not prove
The change of platform did not cause the underpayments: they came long before it. Nor can you say that it should have solved them, because that was not its aim. What the case shows is narrower. A faithful move carries along what the system **does not do**, and nobody notices the absence, because it was already there.
:::

This lesson's reading: the question "is the new output the same as the old one?" is necessary and has a blind spot. Add another, for the people who deal with the public: "what do you do by hand because the system does not?". The list that comes out tends to be the most valuable part of the rule, and it is in no program.

## The same 32 screens, by two paths, in Argentina
Comparing paths is hard because nobody migrates the same thing twice. One Argentine public agency did. Juan Manuel Rodriguez and colleagues, from UNICEN, describe both attempts on the same 32 transactions, with 261,688 lines of COBOL, which hold personal, work and benefit records [@rodriguez2013, p. 2].

| | Wrap (2009) | Rewrite (2010) |
|---|---|---|
| What was done | An automatic layer around each transaction | Read the code, redesign it and rewrite it in another language |
| Time | 5 days | 13 months |
| People | 1 | 8 developers and 3 specialists |
| Reported cost | 3,000 dollars | 320,000 dollars |
| Resulting code | The same, plus the layer | 44,154 lines |
| Proof | Communication tested; the calculation was not touched | The same cases on both sides, compared |

If the story ended here, wrapping would win by a hundred to one. It goes on. Six of those transactions accounted for 56% of the mainframe's load, and the agency was about to buy more capacity, at around 2 million dollars a year. The thin layer took away no load at all: every new call still landed in the same place, and the old text was still there, now with two layers to maintain. The rewrite avoided the purchase, and the authors conclude that it paid for itself [@rodriguez2013, p. 7].

Three caveats. The saving is an **avoided** purchase, estimated by the department itself, and not an expense that fell. The paper does not make clear what part the authors played in the project they assess. And the rewritten part was, in good measure, queries and input checks; a calculation engine tends to be harder.

Notice what human reading found along the way: 12 of the 32 transactions did almost the same thing [@rodriguez2013, p. 3]. An automatic translation would have produced 12 brand-new copies. Reading took three months and erased work from the months that followed.

## The bill charges for the fullest hour, not for the work
The Argentine case depends on a commercial detail that changes the comparison between the paths. In IBM's traditional model, the monthly price of a good part of the software follows the **peak** of use, measured as a rolling four-hour average. Call the consumption in hour $h$ by the name $c_h$. The amount charged for the month is proportional to

$$ P(c) = \max_h \; \tfrac{1}{4}\,(c_h + c_{h-1} + c_{h-2} + c_{h-3}) $$

IBM itself explains the effect: a few very full hours can set the price of the whole month, even if the rest of the month is quiet. That is why it created alternative models, in which you pay for the total consumed, without looking at the peak [@ibmtfp2019, p. 6]. Both models exist. Which one applies to you is in the contract, and this reading was done on 29 December 2026, from a 2019 document.

The program below uses an invented day, with the night process, the screens and the statement query.

```python rodar
# made-up load, in units per hour, from 00:00 to 23:00
night = [70, 75, 80, 80, 60, 20] + [0] * 16 + [30, 60]
screens = [5] * 8 + [40, 60, 65, 60, 50, 60, 60, 55, 40] + [15] * 7
extract = [2] * 8 + [20, 25, 25, 25, 20, 20, 20, 15, 10] + [5] * 7


def billed(*parts):
    hour = [sum(p[h] for p in parts) for h in range(24)]
    windows = [sum(hour[(h - k) % 24] for k in range(4)) / 4 for h in range(24)]
    peak = max(windows)
    return peak, windows.index(peak), sum(hour)


for name, parts in {
    "everything": (night, screens, extract),
    "without statements": (night, screens),
    "without screens": (night, extract),
    "night only": (night,),
}.items():
    peak, hour, total = billed(*parts)
    print(f"{name:20}peak {peak:5.2f} at {hour:02}:00, total {total}")
```

Taking statements off the mainframe removes 17% of the work and lowers the peak by 2.4%. Taking off statements **and** screens removes 65% of the work and lowers the peak by 8.4%. The team celebrates two thirds of the load gone, and the bill barely moves, because the night is what sets it.

```svg alt="Bars for the 24 hours of the day. The night process makes the highest point, between 00:00 and 03:00. Screens and statements fill the middle of the day, below the billed line" legenda="The red line is the average of the four fullest hours. Almost all the yellow sits under it: taking it away eases the machine and barely moves the bill. Made-up numbers."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><rect x="44" y="100.0" width="11" height="112.0" fill="#6aaeff"/><rect x="44" y="92.0" width="11" height="8.0" fill="#34d399"/><rect x="44" y="88.8" width="11" height="3.2" fill="#facc15"/><rect x="58" y="92.0" width="11" height="120.0" fill="#6aaeff"/><rect x="58" y="84.0" width="11" height="8.0" fill="#34d399"/><rect x="58" y="80.8" width="11" height="3.2" fill="#facc15"/><rect x="72" y="84.0" width="11" height="128.0" fill="#6aaeff"/><rect x="72" y="76.0" width="11" height="8.0" fill="#34d399"/><rect x="72" y="72.8" width="11" height="3.2" fill="#facc15"/><rect x="86" y="84.0" width="11" height="128.0" fill="#6aaeff"/><rect x="86" y="76.0" width="11" height="8.0" fill="#34d399"/><rect x="86" y="72.8" width="11" height="3.2" fill="#facc15"/><rect x="100" y="116.0" width="11" height="96.0" fill="#6aaeff"/><rect x="100" y="108.0" width="11" height="8.0" fill="#34d399"/><rect x="100" y="104.8" width="11" height="3.2" fill="#facc15"/><rect x="114" y="180.0" width="11" height="32.0" fill="#6aaeff"/><rect x="114" y="172.0" width="11" height="8.0" fill="#34d399"/><rect x="114" y="168.8" width="11" height="3.2" fill="#facc15"/><rect x="128" y="204.0" width="11" height="8.0" fill="#34d399"/><rect x="128" y="200.8" width="11" height="3.2" fill="#facc15"/><rect x="142" y="204.0" width="11" height="8.0" fill="#34d399"/><rect x="142" y="200.8" width="11" height="3.2" fill="#facc15"/><rect x="156" y="148.0" width="11" height="64.0" fill="#34d399"/><rect x="156" y="116.0" width="11" height="32.0" fill="#facc15"/><rect x="170" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="170" y="76.0" width="11" height="40.0" fill="#facc15"/><rect x="184" y="108.0" width="11" height="104.0" fill="#34d399"/><rect x="184" y="68.0" width="11" height="40.0" fill="#facc15"/><rect x="198" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="198" y="76.0" width="11" height="40.0" fill="#facc15"/><rect x="212" y="132.0" width="11" height="80.0" fill="#34d399"/><rect x="212" y="100.0" width="11" height="32.0" fill="#facc15"/><rect x="226" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="226" y="84.0" width="11" height="32.0" fill="#facc15"/><rect x="240" y="116.0" width="11" height="96.0" fill="#34d399"/><rect x="240" y="84.0" width="11" height="32.0" fill="#facc15"/><rect x="254" y="124.0" width="11" height="88.0" fill="#34d399"/><rect x="254" y="100.0" width="11" height="24.0" fill="#facc15"/><rect x="268" y="148.0" width="11" height="64.0" fill="#34d399"/><rect x="268" y="132.0" width="11" height="16.0" fill="#facc15"/><rect x="282" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="282" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="296" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="296" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="310" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="310" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="324" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="324" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="338" y="188.0" width="11" height="24.0" fill="#34d399"/><rect x="338" y="180.0" width="11" height="8.0" fill="#facc15"/><rect x="352" y="164.0" width="11" height="48.0" fill="#6aaeff"/><rect x="352" y="140.0" width="11" height="24.0" fill="#34d399"/><rect x="352" y="132.0" width="11" height="8.0" fill="#facc15"/><rect x="366" y="116.0" width="11" height="96.0" fill="#6aaeff"/><rect x="366" y="92.0" width="11" height="24.0" fill="#34d399"/><rect x="366" y="84.0" width="11" height="8.0" fill="#facc15"/><path d="M44 78.8H380" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="8 5"/><text x="384" y="52.79999999999998" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">what the bill charges: 83.25</text><path d="M44 212H380" stroke="#94a3b8" stroke-width="2"/><text x="50" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">00:00</text><text x="134" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">06:00</text><text x="218" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">12:00</text><text x="302" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">18:00</text><rect x="44" y="248" width="14" height="14" fill="#6aaeff"/><text x="64" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">night</text><rect x="142" y="248" width="14" height="14" fill="#34d399"/><text x="162" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">screens</text><rect x="250" y="248" width="14" height="14" fill="#facc15"/><text x="270" y="260" font-size="15" text-anchor="start" fill="#a9b7c6">statements</text></svg>
```

::: teorema Leaving the valley does not pay
Let $w_h \ge 0$ be the consumption of the part taken away. The fall in the bill, $P(c) - P(c-w)$, is never negative and never exceeds the average of $w$ in the **old** peak window. If the part taken away consumes nothing in that window, the bill does not fall.
:::

::: demonstracao
Write $m_h(c)$ for the average of the four hours that end at $h$. It is linear: $m_h(c-w) = m_h(c) - m_h(w)$. Since $w \ge 0$, $m_h(c-w) \le m_h(c)$ at every hour, and the maximum does not rise. The fall is not negative.

Let $h^*$ be the hour at which $m_h(c)$ is largest. Then $P(c-w) \ge m_{h^*}(c-w) = P(c) - m_{h^*}(w)$. So the fall is at most $m_{h^*}(w)$. If the part taken away consumes nothing in that window, $m_{h^*}(w) = 0$, and the fall is zero. ∎
:::

The theorem gives an instruction. Before choosing what to move in order to save, ask for the month's curve hour by hour and mark the fullest window. Under the peak model, **the first piece to leave for money lives inside that window**. Under the total-consumption model the order is different, and statements are worth their 17%. The same architecture has two exit orders, and a clause decides between them.

The price per unit usually falls with volume, which makes the sums worse for those who leave little by little. The lesson [aula:dualrun] works through that in full.

## What Serpro chose, and what it left out
In Brazil, Serpro keeps about 400 solutions on the mainframe, some with thirty or forty years of continuous operation. In May 2026 the state-owned company described in public how it thinks about the paths [@serpro2026]. It says it does not work with either extreme. A plain change of location is ruled out because it adds little. Total replacement is ruled out on risk and cost, for critical systems of the state. What remains is gradual transformation, with automatic conversion as one of the tools, starting with the systems of least impact.

The text is corporate communication, with no figures on results. Three statements in it, however, are rare in material of this kind.

- **Expectations are held down.** The project's manager says the code does not improve: much of the original structure goes along.
- **There is a stage for finding what should not go.** The diagnosis looks for unused code before converting.
- **The tool ties you down too.** The libraries that imitate the old commands work well and can create dependence on whoever supplies them.

The third deserves attention. Those who leave the mainframe to escape one supplier may arrive at another, smaller one, which owns the piece that makes the converted program behave like COBOL. The lesson [aula:lockin] teaches how to measure that rope before signing.

One of Serpro's own applications, which looks after network passwords, was the case study of a dissertation at the State University of Rio de Janeiro in 2025. Jefson Florêncio combined an automatic translator with artificial intelligence assistants and took the result to services in the cloud. The abstract reports technical feasibility and better performance [@florencio2025]. One application proves that it can be done, and still says little about the other 399.

## Three banks in the same country, three answers
H. Emre Hayretci followed from the inside the modernisation of three large banks in Turkey, between 2014 and 2020. They compete for the same customers, under the same rules. They chose opposite paths, and each choice has a biography.

- **Bank A stayed.** It had half its logic on the mainframe and half outside, with data on both sides, and spent a great deal of effort keeping them equal. Even so, it preferred to retain and refurbish little by little. The stated reason was the memory of a failed attempt to replace everything with a package [@hayretci2021, p. 24, 38].
- **Bank B had already left** completely, in an earlier programme. Its question was a different one: taking what already ran on common servers to a new platform [@hayretci2021, p. 39].
- **Bank C decided to rewrite.** The mainframe had served it well for twenty years. Then the number of digital customers multiplied the transactions, the usage bill rose above that of its competitors, and new people learned COBOL and left [@hayretci2021, p. 26, 38].

The author does not say which bank did best. What you learn is the question each was answering. A was answering the fear of repeating a failure. C was answering a curve of cost and a curve of people, both rising. Copying a neighbour's answer without having the neighbour's problem is the most expensive shortcut in this subject.

## The clock that the contract does not show
The insurer's contract ends in 18 months, and everyone knows the date. There is another deadline, with no date on the wall: the day the last person who can explain a rule leaves. It fits into a short calculation.

Suppose each person has the same chance $a$ of leaving in a year, through retirement, a new job or illness, and that departures are independent. After $t$ years, each has left with chance $q = 1-(1-a)^t$. A rule known by $k$ people is left with nobody with chance $q^k$. If $n_k$ rules are known by exactly $k$ people, the expected number of ownerless rules is

$$ E(t) = \sum_k n_k\, q^k $$

Take 40 rules that are not written down: 20 in one person's head only, 15 in two people's and 5 in three people's. With $a = 15\%$, after three years $q$ is 38.6%, and the sum gives about 10 lost rules. After five years, close to 17. The numbers are invented; the shape of the sum is not.

Two uses. The first is choosing where to start the interviews: the 20 rules with a single owner account for almost 8 of the 10 losses expected in three years. The second is comparing with the project's schedule. A five-year programme that only intends to listen to people "in the module phase" is planning to hear them late.

::: limite Where the sum is optimistic
People of the same generation leave together, and that breaks the independence: two who retire in the same year count as one. The sum also treats a rule as known or not known, and many people know **half** of it. Both errors point the same way. The real loss tends to be larger.
:::

Documenting a rule takes it out of that sum, on any path. That is why the interview comes before the choice.

## From the case to the method: the same piece, four questions
Put the stories together and a short script remains, to be used **per piece** and not for the whole mainframe.

1. **What can this piece spoil?** The result, continuity, money or the ability to change. Pick the worst.
2. **Which layer has to change for that risk to fall?** If the problem is support for the runtime, change the runtime. If it is a rule that cannot keep up with the law, changing the runtime does not help.
3. **How do you prove that the rest stayed the same?** Without an answer, the schedule is a guess.
4. **What do people do around it?** Ask before, because afterwards the list disappears.

# linhas
## Lines 1 and 2: cutting the penny may have been a decision, or the silence of the language
Otília says that a director asked for the cut. Perhaps so. There is another explanation, and whoever documents the rule needs to know it.

In COBOL, the cut is what happens when nobody says anything. IBM's manual explains: when the result has more decimal places than the field that will receive it, the excess is truncated, **unless** the person writes the word ROUNDED [@ibmcobol2024, p. 283]. Several stories, then, produce exactly the same program. Two of them:

- a director decided to protect the customer, and the programmer left the word out on purpose;
- nobody thought about it, the word was left out, and the price came out cut for thirty years.

In Brazil there is a third, and it tends to surprise people. The law of the Real Plan, in the chapter on conversion to the new currency, says that in all payments, settlements and accounting records amounts below one centavo shall be **disregarded** [@lei9069, art. 12, § 1º]. Whoever adapted a program in 1994 may have put the cut there because of the law. Whether it reaches the price of an insurance policy in 2026 is a question for the legal department, not for architecture. The lesson [aula:reversivel] uses the same article to talk about what does not come back.

The text of the program does not tell the three apart. It records **what** is done and is silent about **why**. That puts a ceiling on any tool that reads code, with or without artificial intelligence. It can extract "the value is truncated at two places". It cannot extract "because of a promise to the customer", because that part was never written there.

::: definicao Three states of a rule
**Declared**: there is a document, a law or a contract that asks for it. **Inherited**: the program carries it out and someone can explain the reason. **Orphan**: the program carries it out, customers depend on it and nobody knows whether it was a decision. The classification is this lesson's own.
:::

The class changes what to do. A declared rule is checked against the document. An inherited one gets written down today, with the name of whoever told it. An orphan needs a new decision, taken by whoever answers for the business, because keeping it is already choosing.

## Lines 3 to 6: the error that never cancels out
On the case's sheet, three of the four values go up by a penny. Someone will say that, over millions of accounts, the pennies even out. They do not, and it can be proved.

::: teorema The difference between rounding and cutting has one side only
For every value $v \ge 0$, let $T(v)$ be the cut to pence and $R(v)$ the rounding that goes up from the halfway point. Then $R(v) - T(v)$ is zero or one penny, never a negative value.
:::

::: demonstracao
Count in pence and write $v = n + f$, with $n$ a whole number and $0 \le f < 1$. The cut gives $T(v) = n$. Rounding gives $n$ when $f < \tfrac12$ and $n+1$ when $f \ge \tfrac12$. The difference is $0$ in the first case and $1$ in the second. ∎
:::

Since no term is negative, the sum only grows. If the first digit left over is spread evenly from 0 to 9, half the accounts differ, and each account costs half a penny on average. With 2 million charges a month, that is 10,000 pounds a month, always from the customer's pocket to the company's.

```python rodar
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal as D

P = D("0.01")
old = lambda v: v.quantize(P, ROUND_DOWN)
new = lambda v: v.quantize(P, ROUND_HALF_UP)


def count(values):
    gap = [new(v) - old(v) for v in values]
    n = sum(g != 0 for g in gap)
    return f"{n} of {len(gap)}, sum {sum(gap)}"


def band(start, end, divisor):
    return [D(n) / divisor for n in range(start, end)]


whole = band(1000, 2000, 100)
tenths = band(10000, 20000, 1000)
print("a thousand values already in pence:", count(whole))
print("ten thousand values with a third place:", count(tenths))
print("only those with 4 left over:", count(tenths[4::10]))
print("only those with 5 left over:", count(tenths[5::10]))
```

Look at the four lines as four test plans. The first has a thousand cases and finds nothing, because it uses whole pence. The third also has a thousand cases, now with a third decimal place, and also finds nothing. The fourth has a thousand cases and finds a thousand. **The size of the test did not change. Where it went looking did.**

That is the weak point of "we ran a whole month in parallel". A month brings the values that turned up that month. The rule that acts only on 29 February, on the hundredth day or on the third dependant may not have turned up. Real data and boundary cases find different things, and a serious switch uses both.

## The day a 147-day account stopped a newspaper
The most instructive case about "the same as before" is in a paper by three people who took part in the change. The company is that of The New York Times. The home delivery system had run on the mainframe since 1979 and had more than two million lines of COBOL. An attempt to rebuild it, from 2006 to 2009, failed. In 2015 the company chose to convert the code to Java for less than a tenth of what the earlier attempt had cost [@demarco2018, p. 1].

On the **first day** of operation, someone rang to say they had not received the paper for 147 days. The program that worked out the credit kept the days in a two-digit field, which goes up to 99. The new system reported the overflow and stopped a critical night process. The team repeated the case on the mainframe. There, the value was cut in silence: the sum came out **wrong**, and the process carried on [@demarco2018, p. 4].

The language manual confirms the mechanism. If the value does not fit and the program has not said what to do about it, truncation rules apply [@ibmcobol2024, p. 284]. In a two-digit field, 147 becomes 47: the sum is this lesson's, because the paper does not give the value that was left.

Which of the two systems was right? There are three honest answers.

| Answer | What you do | The price |
|---|---|---|
| Same means same | The new one also cuts to 47 | Reproduces an error that takes money from the customer |
| The new one is right | The field grows, and the credit comes out correct | It is no longer equivalent; the comparison reports a difference |
| Stopping is better | The case goes to a person to decide | The batch must know how to set one case aside and go on |

The third is usually missing from the conversation. The defect in the new system was less that it noticed the overflow than that it let **one case** bring down all the others. Before the switch, agree in writing: a difference found becomes equality, correction or a review queue, and who decides.

In that project, testing took 70% to 80% of the time, and going live slipped by a year. There were almost no tests of the old system to reuse. The system produced more than 3,500 files and reports a day, and the team did not know all the recipients [@demarco2018, p. 3]. The people who sign the paper call it a success, and it is. It is also the best available portrait of where the money in a conversion goes.

## The same text can behave differently
Andrey Terekhov and Chris Verhoef showed, in 2000, why the promise "the language changes and the rule stays" is hard to keep. Their examples fit into three lines.

- Adding 1.005 to −1 gives 0.005 in COBOL. The literal translation into Visual Basic, with the usual numeric type, gives slightly less than that, because the two store fractions in different ways [@terekhov2000, p. 114].
- Switching to the currency type fixes that case and breaks another. Adding 1.00005 to −1 now gives twice the right answer, because the type has only four places [@terekhov2000, p. 115].
- Putting 100 into a two-digit field gives 00 in COBOL. The Java version shows 100 [@terekhov2000, p. 116].

The most uncomfortable example does not even change language. Between two versions of IBM's own COBOL, the same command, without one letter altered, aligns the word to the right in one and to the left in the other. A migration course quoted in the paper calls this the same syntax with different behaviour; the paper calls it the **homonym** problem [@terekhov2000, p. 117]. If not even the same language guarantees the same rule, "the code did not change" is not proof.

The technical way out is to imitate the old type inside the new language: build a piece that cuts, overflows and aligns like COBOL. It works, and it charges later. The program becomes COBOL written in Java. That is what the newspaper found: the converted code demanded knowledge of COBOL's habits, which Java programmers did not have, and it became hard to recruit people interested in working on it [@demarco2018, p. 4]. The company left the mainframe and took its staffing problem along.

## The machine that translates: what had been measured by the end of 2026
Since 2023, artificial intelligence programs have been translating code. The useful question is no longer "can they?" and has become "who checks, and with what?".

| Study | What it tested | Result | The limit |
|---|---|---|---|
| Pan and colleagues, 2024 | 1,700 samples across C, C++, Go, Java and Python; no COBOL | From 2.1% to 47.3% correct translations, depending on the model [@pan2024] | Models from 2023; we read the abstract |
| Dau and colleagues, 2026 | 143 pairs of COBOL and Java, with a model trained for COBOL | 83.9% pass the tests first time [@dau2026, p. 15] | Short exercises, far from an insurer's system |
| Entin and colleagues, 2026 | COBOL to C, with tests generated by code analysis | From 29% to 39% unaided; from 58% to 72% with the method [@entin2026, p. 11] | The reference is an open compiler, not the mainframe's |
| Kalohia, 2026, in the financial sector | Extracting business rules from 3.4 million lines | 93% of the rules checked were right; 70% less effort to document [@kalohia2026, p. 47, 48] | 158 of 881 programs, chosen with specialists |

The numbers cannot be compared with one another: each row measures a different thing. What they have in common is where the person stands. In the last one, human review is compulsory, and the failures reported are rules that were missed and rules assigned to the wrong business area [@kalohia2026, p. 48, 49]. The paper itself gives a rare warning: recovered rules may reflect outdated or unfair policies, and should be reviewed rather than obeyed [@kalohia2026, p. 49].

The study that matters most to this lesson came from a team at American Express, in October 2026. It took a COBOL program of 33,429 lines, generated 849 test cases and made the Java version agree with the old one on **all** of them. The cases passed through 95.7% of the paragraphs and 78.1% of the branches in the program [@ferenczi2026, p. 4]. Many people would sign off the switch that day.

The team then asked the next question: if there were a defect, would this test see it? It planted 450 defects in the Java version, one at a time, and ran the tests again. They found 214, less than half [@ferenczi2026, p. 5, 6].

```svg alt="Bars with the share of planted defects the tests caught: deleted write 100%, negated condition 93%, deleted assignment 68%, flipped comparison 51%, AND for OR 29%, sign 16%, rounding 0%" legenda="From top to bottom, the defect gets quieter. The last one is exactly Seguradora Jequitibá's. Seven of the ten types in the American Express study, counting only defects that some test reached."
<svg viewBox="0 0 400 263" font-family="system-ui"><rect width="400" height="263" fill="#0f1419"/><text x="172" y="31" font-size="15" text-anchor="end" fill="#e6edf3">deleted write</text><rect x="182" y="16" width="160" height="20" fill="#17202c"/><rect x="182" y="16" width="160" height="20" fill="#34d399"/><text x="392" y="31" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">100%</text><text x="172" y="62" font-size="15" text-anchor="end" fill="#e6edf3">negated condition</text><rect x="182" y="47" width="160" height="20" fill="#17202c"/><rect x="182" y="47" width="149" height="20" fill="#34d399"/><text x="392" y="62" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">93%</text><text x="172" y="93" font-size="15" text-anchor="end" fill="#e6edf3">deleted assignment</text><rect x="182" y="78" width="160" height="20" fill="#17202c"/><rect x="182" y="78" width="109" height="20" fill="#34d399"/><text x="392" y="93" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">68%</text><text x="172" y="124" font-size="15" text-anchor="end" fill="#e6edf3">flipped comparison</text><rect x="182" y="109" width="160" height="20" fill="#17202c"/><rect x="182" y="109" width="82" height="20" fill="#facc15"/><text x="392" y="124" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">51%</text><text x="172" y="155" font-size="15" text-anchor="end" fill="#e6edf3">AND swapped for OR</text><rect x="182" y="140" width="160" height="20" fill="#17202c"/><rect x="182" y="140" width="46" height="20" fill="#facc15"/><text x="392" y="155" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">29%</text><text x="172" y="186" font-size="15" text-anchor="end" fill="#e6edf3">sign of the number</text><rect x="182" y="171" width="160" height="20" fill="#17202c"/><rect x="182" y="171" width="26" height="20" fill="#facc15"/><text x="392" y="186" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">16%</text><text x="172" y="217" font-size="15" text-anchor="end" fill="#e6edf3">rounding</text><rect x="182" y="202" width="160" height="20" fill="#17202c"/><text x="392" y="217" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">0%</text><text x="200" y="249" font-size="15" text-anchor="middle" fill="#a9b7c6">planted defects the test caught</text></svg>
```

The last bar is the one that matters to Seguradora Jequitibá. Of the 35 rounding and precision defects that the tests did reach, **none** was noticed. The authors' explanation is the same as our four-line program's: the cases almost never touched the boundary values [@ferenczi2026, p. 6, 7].

::: limite One program, one team
It is a paper not yet peer reviewed, about a single confidential program, and the defects were planted at random. Nor does zero in 35 mean impossible: with 35 attempts, a true chance of up to 8% would still be compatible with zero hits. The pattern is clear enough to act on and too small to become a law.
:::

Keep the method, which any team can repeat: **before trusting the test, break the program on purpose and see whether the test complains**. The name is mutation testing. Twenty defects planted by hand, in one afternoon, say more than the coverage percentage.

## Proving instead of testing: how far mathematics reaches today
There is a path stronger than testing. Instead of trying inputs, you ask a logic program whether **there is any** input on which the two sides disagree. If it demonstrates that there is none, equality holds for all of them.

A preprint from October 2026 does this from COBOL to Python and is unusually frank. Of 2,345 programs, 782 reached the proof stage, and 606 were proved equal. On programs written by other people the rate falls to 52.6%; on those written by the author himself it is 92.3%. In two public collections that imitate business applications, no program could be proved from end to end [@blain2026, p. 1].

The detail that matters is in the section on limits. The logic used works with exact fractions. It **does not model** field overflow, truncation on storing or rounding [@blain2026, p. 4]. A certificate of equality issued by that tool could be right, on its own terms, and Seguradora Jequitibá would still charge a penny more.

That makes three independent methods with the same hole. The test with whole values does not see the penny, the 849 manufactured cases did not see it, and the formal proof left it out of the model. The commonest rule in a system that handles money is the one the tools check worst. Until that changes, someone has to walk to the boundary on foot.

## The old system is a judge, not the truth
To know whether a result is right, you need someone or something to say what was expected. In research on testing this is called an **oracle**, and the lack of one is a central problem in the field: when nothing else will do, the one who decides is a person, with what they know of the subject [@barr2015].

In a system switch, the old one plays the oracle. That is lucky, because it answers any question for free. It is also a limit, which a table with four squares shows.

| | The new one gives the same | The new one gives something different |
|---|---|---|
| **The old one is right** | All is well | A defect in the new one: the test finds it |
| **The old one is wrong** | A copied error: the test **approves** it | A repair or another error: the test complains |

The bottom left square is invisible to any comparison. It appears only with a second source: the law, the contract, a person who recalculates by hand, a complaint. The bottom right one causes friction, because the team did well and the report shows red. The 134,000 underpaid pensions lived in the bottom row.

An inexpensive practice follows. Before comparing millions of lines with the old system, choose thirty cases and ask someone to work them out **from the rulebook**, without looking at the system. If the old one gets one of them wrong, you have discovered something more important than the migration.

## What the word "equivalent" has to list
Put the cases in this section together and "the new one does the same" becomes a list. Each item has already brought somebody down.

- **Value.** The same penny, with cases on the boundary.
- **Overflow and absence.** What happens with 147 in two digits, with an empty field, with an impossible date.
- **Order.** IBM mainframes use another character code, EBCDIC, and letters and digits sort differently. A report may carry the same lines in another order.
- **Time.** The same answer in minutes, in place of two seconds, is another answer. You will see a case in the next part.
- **Neighbourhood.** The files that leave in the small hours and that someone, somewhere, reads.
- **Failure.** Does one bad case stop one case or all of them?

The item on order is general knowledge among people who migrate; the others each have a case cited in this lesson.

# quebre
## The system nobody could change because it was going to be switched off
This case is Brazilian. The Federal Revenue's social security collection ran on Dataprev's mainframe. The platform was to be decommissioned, to end dependence on a single supplier, and that was written into an agreement signed with the Federal Prosecution Service. It was a defensible decision. Completion was planned for February 2010.

From 2009, changes to the old system were **practically suspended**, waiting for the new one. The new one was late, several times over, and arrived only in December 2013. In the meantime, the Revenue's requests piled up unanswered. The Federal Court of Accounts, the TCU, stepped in because the delay threatened to let tax claims of around 12.1 billion reais expire in 2014 [@tcudataprev2015].

Not one centavo came out wrong. The harm, had it happened, would have come from the **freeze**. The TCU followed the case until May 2015 and considered its orders fulfilled, so the figure is the size of the risk avoided, and not of a loss.

The rule that comes out of this is short to write and tough to keep: *every freeze on the old system has a maximum term and a list of exceptions, and the changes the law demands go over the top of it.* When the new system's date slips, the freeze does not slip with it. It ends, and the old system starts taking changes again.

A decade later, the same court returned to the social security systems. In 2026 it named the limitations of a system from the 1990s among the reasons why automatic granting of benefits had not shortened the queue as expected. The move to newer platforms was completed that year, and the audit recorded that it was not yet possible to measure any improvement [@tcuinss2026]. Another inspection, months later, linked the systems' outages to the complexity of the structure, to accumulated technical problems and to shared components [@tcuprev2026]. Changing the platform solved the dependence of 2009. It was not a remedy for the other illnesses.

## The engine that got the sum right and arrived late
In Australia, a system from the 1980s works out most social benefits. The rules are written inside the program, and a change of policy takes months. In 2018 the government began to buy a new calculation engine, to replace the heart of the old system without replacing the rest.

The national audit office looked at the project in 2020 and described three weak points.

- **The documentation had gaps from the start.** Some records were lost when the word processor changed. In place of paper, the agency relied on people who knew the system. The audit called that a partially effective control, because the person may leave, or may not know everything [@anao2020, p. 42].
- **The agency declined to fill the gaps.** The argument was that the system was going to be switched off. The audit warned that, if it carried on, this would be needed [@anao2020, p. 42].
- **The risk was downgraded at the wrong moment.** The risk of not being able to switch off the old one on time was "critical" in 2014. It stopped being so in July 2017, **after** the assumption fell that a single solution would replace it [@anao2020, p. 40].

The new engine was finished for one kind of pension and ran in parallel with the old one. According to the agency's public account, the result was **identical**: right amount, right date. The old one answered in two seconds. The new one took minutes. After 784 claims and 191 million Australian dollars, the government ended the project, in July 2023 [@itnews2023]. The old one carries on.

The case separates two things that the vocabulary mixes up. The engine passed the test of equal value and failed the test of service. And the proof of performance came at the end, although it was cheap at the start: work out **one** benefit, on the final structure, with an ordinary day's load, and look at the clock.

Notice also what got worse. For years, the plan to switch off served as a reason not to document. The plan fell, and the system went on with the same gaps and a few people fewer. Documenting the old system is the only spending in the project that pays on all three paths.

## The saving that vanished between two documents
In the United States, the housing department took systems off a mainframe with money from a modernisation fund. The project used 13.85 million dollars from the fund, was completed and expected to save about 48 million by 2029.

In March 2026 the department itself told the GAO that there had been no saving against the starting point and there would be none. The annual cost did fall after the exit. The costs of taking the environment to the cloud and of the transition grew, and swallowed the difference [@gao2026, p. 15, 16].

Is that a failure? It depends on the goal that was written down. If it was to leave an environment whose support and people were dying out, the project got there. If it was to spend less, it did not. The avoidable mistake is to sell a continuity risk **as** a saving, because money gets approved faster. Years later, a technical success appears in a report as a missed target.

## What happens to a successful conversion, years later
Accounts of conversion usually end on the day of going live. Stefan Strobl, in a thesis at the Vienna University of Technology, went back to four large systems and looked at what came next. Two findings change how the subject reads.

**The airport.** One of them tried to leave the mainframe several times and failed. One of the attempts was the automatic translation from COBOL to Java, described in a paper by the team that did it, in 2010 [@sneed2010]. Those who read only the paper find a method making progress. Those who read the thesis know that the customer had to start again by another path [@strobl2019, p. 85].

**The insurer.** An insurance company, like Jequitibá, converted its benefit calculation from COBOL to Java, with a good battery of tests. It worked, and a small team maintained it. Years later, Strobl found the price. The code ran only on top of a closed component, owned by the company that did the conversion. That component prevented the server from being upgraded. When the supplier decided to end support, it handed over the component's code [@strobl2019, p. 86].

The thesis also brings the counterpoint to the freeze. At the airport, when a flight took off and came back, the old system patched the departure record. The team decided to change that **in the old system**, during the switch, against the wishes of management. It was the biggest functional change in years. The author counts it among the factors of success, and its absence among the reasons for the earlier failures [@strobl2019, p. 82].

## The system that has been leaving since the year 2000
Another GAO case sounds like a joke and is a study about time. The system that pays the United States' defence contracts was born in 1964. In March 2000 the department announced that it would be retired in October 2002. In 2025 it was still there. It had no modernisation plan and no end date. The people on the team were, on average, over 60 [@gao2025].

Do the money sum with the figures reported. Modernising would cost from 60 to 90 million dollars and save from 870,000 to 2.6 million a year. In the best combination, payback would take 23 years. In the worst, 103. By that sum, the sensible decision would be to stay forever.

The sum is right and answers the wrong question. It puts zero on the line "nobody can work on it any more". A system can be a loss to leave **and** reckless to keep. When that happens, the business case has to bring in the risk by name, with the date on which the team loses the last person who masters each part. Making the spreadsheet balance by inflating the saving repeats the mistake of the previous story.

## Coexisting piles up debt too, and it does not show on the screen
The British pension system was described as robust and stable. The same report, one page further on, lists what the stability was hiding [@naopensao2013, p. 5].

- The disaster recovery test was not annual. Under the rotation adopted, that system could go four years without being tested.
- It did not have the government's security accreditation. The department concluded that accrediting it would cost more than the risk justified.
- The audit trail did not show how changes to the system were made.
- A pension claim made on the internet was printed, scanned and typed in again.

No item stopped the month's payment. All of them grow with time, and the last one shows the commonest way of coexisting badly: a digital door at the front and a person typing at the back.

So choosing to coexist asks for its own list, with dates. Recovery test done this year. Access reviewed. Changes recorded. Rules written down. Coexisting with that list up to date is a strategy. Without it, it is postponement.

## A rule nobody can explain may have to be explained
There is a legal reason for sorting out the orphan rules. Brazil's data protection law gives a person the right to ask for a review of decisions taken solely by automated processing that affect their interests [@lgpd, art. 20]. A price, a refusal or a block worked out in the small hours may fall under it, depending on the case.

When the request arrives, "the system has always done it like that" is no answer. Someone will have to state the criterion. If the criterion is only in the program, the answer depends on whoever can still read it. This lesson gives no legal opinion: take the concrete situation to the legal department. The point for architecture is that writing the rule down has value **before** and **regardless of** any switch.

## "Dinosaur", "human risk" and other words that get in the way
Every report on this subject has a sentence about people, almost always as a threat: they are scarce, they are expensive, they are about to retire. It is true that they are scarcer. The GAO recorded in 2016 that the United States' social security agency was rehiring retired staff to maintain its COBOL systems [@gao2016, p. 28]. In Brazil, the manager in charge of the matter at Serpro says there are fewer and fewer specialists and that newcomers show little interest [@serpro2026].

The same evidence allows another reading. Agnieszka Ciborowska and colleagues heard 30 people who work with COBOL and 74 who work with current languages. Average experience was 22.3 years in the first group and 9.8 in the second. Faced with a defect, both looked for the cause in rather similar ways [@ciborowska2021, p. 5, 9]. The sample is small and was formed through the field's own lists and forums. Even so, it does not support the idea of a craft apart, practised by people apart. They are experienced professionals with worse tools.

History helps to distrust the disdain. Nathan Ensmenger shows that, in the late 1960s, programming was seen as a field open to women, and that reliable observers of the time put their presence close to 30% [@ensmenger2010, p. 116]. Many systems we now call legacy were written in that period. Those who treat them as rubbish are talking about somebody's work.

There is also an injustice of design. The project asks Otília to teach all she knows to those who will make her work unnecessary. If the offer ends there, her silence is reasonable. A decent proposal says beforehand:

- what happens to her job and her pay during and after the change;
- that the time spent teaching comes out of another task, instead of being added to being on call;
- that she takes part in deciding what is a rule and what is an accident, with her name on record;
- that there is a path of paid study, if she wants one.

The lesson [aula:pessoachave] deals with depending on a few people, and [aula:racional], with choosing without tipping the cost onto those who stay.

## When each path is the worst choice

| Path | Do not choose it when | The sign that shows up first |
|---|---|---|
| Coexist | The law changes every year and each change takes months | The queue of requests only grows |
| Move | The problem is the rule, the screen or the work done by hand | Nobody can say what gets better for the people who use it |
| Convert | There is no way to compare with the old one, or the new team does not accept the code | The proposal talks of coverage and never of boundaries |
| Replace | Nobody can list the rules, and the deadline is a contract's | The analysis "will be done as we go" |

The last row finds support in action research done inside an energy company, discussed in [aula:racional]: people agreed on what the new system should have and disagreed on what the old one **already did**.

# agora
## The sheet per piece, filled in
The first pass asked you to separate screens, processes, calculations and data. This is Seguradora Jequitibá's sheet, on one page. The numbers are invented.

| Piece | The worst risk today | Layer that changes | Path | How it is proved | Who knows |
|---|---|---|---|---|---|
| Customer service screens | Paralysis: each new field takes 3 months | None; it gains an API in front | Coexist | The new screen shows the same as the old one in 200 cases | Samira |
| Price calculation | Result | Runtime | Move | A real cycle plus boundary cases | Otília |
| Night process | Continuity: a single scheduler, out of support in 14 months | Runtime | Move | Same files, same finishing time | Otília and the on-call team |
| Reports | Money: 60 a day, unknown use | None | Switch off those without a reader | Thirty days without complaint, with a copy kept | Nobody knows for sure |
| Data | Result: old number format | Data | Move last | Totals and counts per table, every day | Fábia |

Three things to notice. The "who knows" column has a "nobody", and that counts as a finding. A fifth path turned up uninvited: **switching off**. And the calculation, the piece everyone wanted to rewrite, is the one that changes least.

## One hour with the person who looks after the system
Book an hour, with an invitation that says what it is for and what happens to their work afterwards. Take these questions and write down the person's own words.

1. Tell me about the last time the system did something that surprised someone. What was it?
2. Which customer, product or date has a treatment of its own?
3. What do you check in the morning before saying the night went well?
4. What do the departments do by hand because the system does not?
5. Which rule do you think is wrong and keep all the same? Who asked for it?
6. If you were away for three months, what would break first?
7. Which part would you delete today without fear? And which should nobody touch?
8. Who else knows this?

The fifth question separates an inherited rule from an orphan. The seventh tends to surprise, because those who maintain an old system know what in it has already died. Give the notes back the next day for them to correct, and put their name on the document, if they want it.

## The heir has something to lose as well
That hour of conversation supposes that someone will receive what was said. That person still has to be heard. The freight railway in this scene is fictional.

The program that makes up the trains decides which wagon may stand next to which. Teobaldo has looked after it for 27 years and retires on 30 June. Today is 3 February: there are **21 weeks** left. There are 64 rules for making up a train, and 19 are written down. The other 45 live with him.

Maiara has been with the company for three years and was chosen to learn. The director, Romeu, announced it at the meeting: "it's an honour, and a sign of our trust". She thanked him. That evening, she began answering messages from recruiters.

### Four fears, and only one was spoken
**Romeu** said his: a train made up wrongly. He already has the solution in his pocket, to hire Teobaldo back as a consultant at £18,000 a month for a year. That is £216,000, and he sleeps at night.

**Teobaldo** would like the contract, and that embarrasses him. If he teaches everything by June, nobody will need him in July. If he teaches slowly, they will say he was hiding things. He chose neither; he noticed that the arrangement makes any pace look like self-interest.

**Maiara** looks at Teobaldo and sees 27 years without being able to change departments, because nobody else knew. She does not look down on the system. She fears becoming the next irreplaceable person, on a learner's salary.

**Cleonice**, who runs the on-call team, was told that she would "lend Teobaldo for two hours a week". Nobody told her who would answer the phone in those hours.

### Two hours a week do not reach June
Maiara timed the first three rules. Each took about three hours of both of them, between explaining, finding the real case and writing the test. For 45 rules, that is 135 hours.

| Pace | When it ends |
|---|---|
| 2 hours a week, as promised | 68 weeks: May of the following year, at Teobaldo's empty desk |
| 8 hours a week | 17 weeks, with four to spare |

The second row has an owner and a price. Eight hours of Teobaldo's come out of the on-call rota. And, so that nobody inherits alone, two people learn: Maiara and Adalberto, from yard operations, who knows the wagons and does not program. Together that is 24 hours a week, or 408 over 17 weeks. The enquiry portal for customers, promised for May, moves to August.

Romeu could refuse. The consultancy contract costs more money and delays nothing. It is a reasonable answer, with one flaw: in June of next year the question comes back unchanged, with Teobaldo one year further from the system. He settled in between. The 8-hour plan starts at once, and the contract shrinks to ten separate days, used when Maiara and Adalberto call.

Maiara put her conditions in writing, and Romeu signed two of the three: rotation within 18 months, with the date and the name of whoever comes after her; and the work recognised in her grade, and not only in speeches. The third, choosing her next department, he said he could not promise. She accepted, because she had heard a "no" instead of a "we'll see".

### Not everything lost is a rule, and not everything lost is missed
Joe, Yoong and Patel interviewed 17 people in five small and medium-sized companies in New Zealand about what disappears when an experienced expert leaves. Besides knowledge of the subject, there were business relationships, the memory of the house, and knowledge of processes and of who decides [@joe2013]. It is a small study, and we read the abstract. It corrects Maiara's spreadsheet: 45 rules do not include **whom Teobaldo rings** when the yard at Serra Funda says that the wagon does not exist. She added a sheet of telephone numbers, with the reason for each.

The counterpoint comes from far away. Pierre Azoulay and colleagues followed what happened in subfields of biomedicine after the premature death of 452 eminent scientists. Publications by those who had collaborated with them fell by about 21%. Those by people who had **not** rose by almost 9% [@azoulay2019]. Outsiders came in with other ideas. A railway is not a science: a wrongly made-up train derails, and Teobaldo is alive and answers the phone. The question that carries over is a good one all the same: which of the 45 rules exists only because nobody dared to ask Teobaldo? He, when asked, laughed and crossed out four.

::: exercicio Answer the honour
You are Maiara. Write the reply to "it's an honour", in up to six sentences. You want to learn the system and do not want to be tied to it. Teobaldo will read the message.
:::
::: solucao
One version: "Romeu, I want to do this, and I want to do it properly. At two hours a week we finish in May of next year; at eight, we finish before Teobaldo leaves. I am asking for three things: his eight hours off the on-call rota, agreed with Cleonice; a second person learning alongside me; and a date, within 18 months, for me to pass this on. He did this work for 27 years with nobody beside him, and I do not want the company to repeat that with him or with me. Which of these can you decide this week? If something is not possible, I would rather know now."

**Marking, from 0 to 5.** Accepts or refuses clearly (1). Brings the sum of the weeks (1). Asks for conditions that protect the company too, and not only her (1). Treats Teobaldo with respect, without using him as a warning of what she does not want to be (1). Asks for an answer with a date and allows for a no (1). Threatening with another company's offer, without meaning to leave, loses a point.
:::

**One step up.** For each old system, a principal counts how many people know it, and who was the last to leave it **by choice** for another department. Romeu has something to remember. Teobaldo asked for an assistant in three budgets running. There were three cuts, each one justified, and he signed all three. The February rush is the sum of them. The risk was never the retirement, whose date had been known for decades.

## Exercises
::: exercicio 1. Which path is this?
Say whether each proposal is coexisting, moving, converting or replacing, and which layer changes. (a) "We will recompile the programs on common servers." (b) "A tool generates Java from the COBOL." (c) "The new app calls the mainframe through an API." (d) "We bought a ready-made insurance system and are adapting the products to it."
:::

::: solucao
(a) **Move**: hardware and runtime change; the text stays. (b) **Convert**: the text changes too; the rule is a promise. (c) **Coexist**: nothing changes in the old system, and a new layer is born. The mainframe's load does not fall, and may rise. (d) **Replace**: the rule becomes the package's. "Adapting the products" means that some prices will change, and customers have to be told.
:::

::: exercicio 2. Choose the cases
The days-late field has three digits. The penalty is 2% and applies only from the 31st day. The final value is cut to pence. Write eight test cases that are worth more than eight hundred drawn at random.
:::

::: solucao
A good answer covers each boundary from both sides: 30 and 31 days late (the rule changes there); 0 days; 999 and 1,000 days (the field overflows there); one value whose penalty ends in 4 at the third place and another that ends in 5, to tell cutting from rounding; and an empty or negative value.

For the rounding pair, look for values whose 2% penalty leaves something over: 10.20 × 0.02 = 0.204 and 10.25 × 0.02 = 0.205. In the first, cutting and rounding both give 0.20. In the second, 0.20 and 0.21. Eight hundred random cases with common delays, from 1 to 90 days, would never visit the thousandth day.
:::

::: exercicio 3. The piece that saves nothing
Under the peak contract, the night load is 80 units for four hours in a row. The daytime load never goes above 60. The board wants to move half the daytime load "to cut the bill in half". How much does it fall? And if the night drops to 50?
:::

::: solucao
The bill follows the peak, which is 80 and comes from the night. The daytime load consumes nothing in the peak window, and by the theorem the fall is **zero**.

If the night drops to 50, the peak becomes the day's, 60. The bill falls from 80 to 60, that is, 25%, and not 37.5%, because another window took its place. After that, moving daytime load begins to pay. The order is night first, day second.
:::

::: exercicio 4. Prove it
Consider rounding **to even**: when exactly half is left over, you go to the even penny. Show that the difference between it and the cut is never negative either. Then compare it with common rounding: in which cases do the two differ, and to which side?
:::

::: solucao
Write $v = n + f$ pence, with $0 \le f < 1$. The cut gives $n$. Rounding to even gives $n$ if $f < \tfrac12$; $n+1$ if $f > \tfrac12$; and, at $f = \tfrac12$, whichever of $n$ and $n+1$ is even. In all three cases the result is $n$ or $n+1$, and the difference from $n$ is $0$ or $1$. It is never negative. ∎

Common rounding always gives $n+1$ at $f = \tfrac12$. The two differ only when $f = \tfrac12$ and $n$ is even, and there the common one gives a penny **more**. Swapping one for the other also has one side only. It is rarer and, for that reason, slips by more readily: on the case's sheet, 10.005 becomes 10.01 in one and 10.00 in the other.
:::

::: exercicio 5. Read the chart of someone who is selling
An IBM presentation says: "in 96% of mainframe exit cases, customers end up spending more". On the same page it is written that these are 97 cost studies made by the company's team between 2007 and 2011 [@ibmeagle2013, p. 5]. What can the sentence say, and what can it not?
:::

::: solucao
They are **cost studies** made to help people choose, not measurements of those who left. "End up spending" suggests an observed result that the note does not support.

The sample is of customers the company served, in free analyses of its own, between 2007 and 2011. It does not represent those who left without calling IBM, nor today's prices.

What the sentence can say: for those who count everything, including licences, power and test environments, the result often turns round. The useful question for your case is which lines of the sum are missing, and on which side.
:::

::: exercicio 6. Zero errors in a thousand
The team compared a thousand accounts drawn at random and found no difference. It concludes that fewer than one account in a thousand differs. Is that right? And what changes if the accounts come from a month with no expired contract?
:::

::: solucao
No. With zero errors in $n$ independent draws, the 95% confidence limit is close to $3/n$. Here, up to 3 accounts in a thousand are still compatible with what was seen. The derivation is in [aula:saida]. To state "fewer than one in a thousand", some three thousand would be needed.

The second part is worse. The draw holds for the population it was drawn from. If that has no expired contract, the test says **nothing** about that rule, with a thousand accounts or with a million. Add cases built for the situations the month did not bring.
:::

## A qualifying case: the pensions of Serra Branca
::: exercicio 7. Recommend and defend
The civil servants' pension fund of the state of Serra Branca, which is fictional, works out 90,000 pensions on a mainframe. What is known:

- The contract expires in 24 months. The supplier offers to renew for five years, with a 30% discount.
- Spending on the environment is 9 million a year, 3% of the agency's total cost.
- A reform changes the calculation rules in 14 months. On the current system, the last change of that size took 11.
- Four people know the calculation. Two may retire within a year and a half.
- One company proposes to convert everything in 10 months, for 12 million, with "95% test coverage".
- Another proposes a new system in 30 months, for 40 million.
- Last year 1,100 people went to court over a wrong amount. Nobody knows how many are right.

Recommend, with one path per piece, what is left for later, what would change your mind and the sentence you would say to the four people.
:::

::: solucao A defensible answer, with comments
**The fact in charge is the reform**, not the contract. In 14 months the rule changes, by law, wherever the system happens to be. The last change took 11, and the slack is 3. Converting in 10 months at the same time would put two teams on the same program: the one that translates chases a moving target, and those who know the calculation are claimed by both sides.

**Recommendation.** Carry out the reform on the current system. Negotiate a short renewal, of 24 to 30 months, and treat the five-year discount with suspicion: 30% of 9 million is 2.7 million a year, less than 1% of the agency's cost. Start now, and pay well for, the writing down of the rules with the four people, using the reform as the occasion. The screens get a new layer. The conversion of the calculation waits until after the reform, with the rules written and boundary cases ready.

**The court cases come in during the first week.** They may be a calculation error, a disputed rule or work done by hand. A sample of a hundred, recalculated by a specialist, tells which. If the current calculation is wrong, "the same as the old one" stops being a goal. Copying faithfully would be converting the error.

**"95% coverage" does not answer** whether the test would find a penny. Ask the company to plant 30 defects, ten of them in rounding and dates, and to show how many it finds.

**What would change the recommendation.** The supplier refusing a short term; the two people announcing their departure before the reform; or the sample showing that the calculation is often wrong. In that last case, replacing the calculation moves up the list.

**The sentence.** "We are going to write down with you what the system decides and why. The time comes out of being on call, your names stay on the document, and what happens to each of your posts afterwards is on this sheet, signed."

**Another defensible answer** renews for five years with a clause allowing exit without penalty from the third. It gains a discount and time. It loses the pressure to leave, and has to say what will replace that pressure.

**How to mark it** (10 points): sees the conflict between the reform and the conversion (3); separates paths per piece (2); treats the court cases as evidence about the rule (2); questions the coverage with a request that can be checked (1); treats the people as part of the decision (1); says what would change its mind (1). An answer that only compares the three budgets stays below 4.
:::

## A small and workable piece of research
**Question.** What share of an old program's rules has a known reason?

**Method.** Choose a calculation program of 500 to 2,000 lines. List the decisions it takes: each condition, limit, cut and exception. For each one, look for the reason in a document, a law or a contract, and then with two people heard separately. Classify it as declared, inherited or orphan.

**Result.** The share of each class, and the agreement between the two people. Compare with what an artificial intelligence assistant answers when it reads only the code, counting how many times it **invents** a reason.

**Threats.** One program does not represent the others. People who are interviewed may, in good faith, rebuild a plausible reason. So always ask for a second sign: an email, a date, a name.

**Size.** One person, four to six weeks. The analysis serves the system even if the study never comes out.

## For Monday
1. Choose **one** program that calculates money and ask who can explain it.
2. Look in it for a value that ends in 5 at the third place and see what happens.
3. Ask those who deal with the public what is done by hand around it.
4. Ask for the month's usage curve, hour by hour, and for the pricing clause.
5. Write, in three lines, why the system is where it is and who decided.

# lembrar
## What is firm, what is a sign and what is opinion
| Statement | Strength | Where it comes from |
|---|---|---|
| The hardware is usually newer than the program | Firm, for the United States government | Two GAO reports |
| An old system can calculate correctly and fail to change | Firm | Two audit cases and one economic study |
| Proving equality takes most of a conversion | Strong sign | One case described by those who ran it |
| Tests with good coverage may not see rounding | Strong sign | One program, one study without review |
| Leaving the mainframe saves money | In dispute | Numbers from those who sell both sides |
| Listening to people before choosing the path | This lesson's opinion | Reasoning from the cases |

## A live debate: does artificial intelligence change the choice?
::: debate Converting became cheap, so convert?
**In favour.** Reading millions of lines was the expensive part. With 93% of rules extracted correctly and 70% less effort to document [@kalohia2026, p. 47, 48], the analysis that took months fits into weeks. The supplier charges little or nothing for the tool. The path that used to be refused on schedule comes back to the table.

**Against.** The cost that fell was the cost of **writing**. The cost of proving remains. At the newspaper, testing took 70% to 80% of the time [@demarco2018, p. 3], and the slice the machine made cheaper was the other one. With 984 rules in the study's reference set, a 7% error is almost 70 rules, and nobody knows beforehand which.

**What separates the two sides** is a question about your system: is there an automatic way of saying whether the result is right? Where there is, the machine that writes fast helps a great deal. Where there is not, it produces, faster, something that nobody can approve.
:::

This lesson's reading is that artificial intelligence makes it cheaper to **understand** before deciding. Using it first to write down the rules, and only then to translate the code, serves all four paths, including the one of staying.

## Open problems, and how to investigate them
::: aberto How many boundary defects does a month of real data let through?
**Why it is open.** The 2026 study measured manufactured cases, not production data [@ferenczi2026, p. 7].
**Method.** Take a calculation program that already exists in two versions. Plant rounding, overflow and sign defects. Run a real month and a set of boundary cases, and compare what each finds.
**Threat.** A planted defect is not a committed one. It is worth repeating with historical defects from the system itself.
:::

::: aberto How much does it cost to stay?
**Why it is open.** The reports add up maintenance and do not estimate the change that was never made. The Australian audit recorded that the agency could not split the cost by part of the system [@anao2020, p. 32].
**Method.** For a year, follow the queue of change requests in an old system and in a replaced one, from the date of the request to the date in production, with the value given by whoever asked.
**Threat.** People with a new system ask for different things.
:::

::: aberto What happens to the people afterwards?
**Why it is open.** We did not find, in this search, a study that followed the careers of those who maintained the mainframe after the exit.
**Method.** Interviews with people who went through a switch more than two years ago, in all three roles: those who stayed, those who changed technology and those who left.
**Threat.** Those who left unhappily are harder to find.
:::

## What would make this lesson change its advice
A set of migrations with cost measured before and after, by people with no product to sell, would change the table of risks. A method that proved the equivalence of whole programs, with files, order and time, would take most of the schedule out of conversion. And a change of contract that charged for total consumption, and not for the peak, would reverse the order in which the pieces leave.

## If you keep four sentences
- Ask which **layer** changes; each one brings a proof.
- Staying is also a decision, and needs a date and a signature.
- Test the boundary on purpose, because the common case does not visit it.
- The rule nobody wrote down lives in a person. Start with them, and with respect.
