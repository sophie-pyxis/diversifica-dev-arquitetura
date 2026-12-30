# ideia
## A supplier's name is an incomplete address
Raoni asked "which SAP?" and it sounded like a joke. It was the most serious question of the meeting. "SAP" is the name of a company. Under it sit products from different generations, sold under different contracts and run by different people.

Information security had the same problem earlier and solved it in writing. To know whether a published flaw affects you, you have to say **exactly** which program you have. The standards institute of the United States published a grammar for that. A full name has eleven attributes: kind, vendor, product, version, update, edition, language, market edition, target system, target machine and one free field [@cpe2011, p. 9]. The market edition is kept apart from the version because it describes something else: the kind of customer the product was tailored for [@cpe2011, p. 13].

Read Zuleide's sentence with that grammar. Vendor: SAP. The other ten fields: blank.

The most useful detail in the standard fits in two phrases. A field with no value may mean **any value** or **not applicable**, and the grammar forbids confusing the two [@cpe2011, p. 10]. Head office's ECC has no public or private edition: there, "not applicable" is an answer. The release of the S/4HANA in Sobral exists, and nobody wrote it down: there, the blank is a debt. On architecture cards, both tend to appear as the same empty cell.

::: definicao An identified SAP system
An SAP system is **identified for design** when six facts are written down: the **product** (ECC, S/4HANA), the **edition** (public, private, own installation), the **release** (the year, or the package in ECC), **who installs** the next one, its **date**, and **when maintenance ends** for that release.

Each fact answers a design question. What may I change? Who changes things without asking me? When do I need to test? Until when will someone mend it?

The definition is this lesson's own. The naming standard covers the first three facts. The other three come from the contract and the calendar.
:::

## The same system has one name in the contract, another in the brochure and another on the screen
Ofélia read "RISE" and thought the company had bought a fourth system. She read correctly. It is the paperwork that mixes three vocabularies.

```svg alt="Three rows of names: in the contract GROW and RISE; in the brochure SAP Cloud ERP and SAP Cloud ERP Private; in the drawing S/4HANA public edition and S/4HANA private edition" legenda="Go down one column. The same system changes name twice before it reaches the diagram. Translation published by SAP, read in December 2026."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="8" y="50" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">contract</text><rect x="104" y="16" width="138" height="56" rx="6" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="173" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">GROW with SAP</text><path d="M173 74V90" stroke="#94a3b8" stroke-width="2.5"/><path d="M173 96l-6-9h12z" fill="#94a3b8"/><rect x="254" y="16" width="138" height="56" rx="6" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="323" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">RISE with SAP</text><path d="M323 74V90" stroke="#94a3b8" stroke-width="2.5"/><path d="M323 96l-6-9h12z" fill="#94a3b8"/><text x="8" y="132" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">brochure</text><rect x="104" y="98" width="138" height="56" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="173" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">SAP Cloud ERP</text><path d="M173 156V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M173 178l-6-9h12z" fill="#94a3b8"/><rect x="254" y="98" width="138" height="56" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="323" y="122" font-size="15" fill="#e6edf3" text-anchor="middle">SAP Cloud</text><text x="323" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">ERP Private</text><path d="M323 156V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M323 178l-6-9h12z" fill="#94a3b8"/><text x="8" y="214" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">drawing</text><rect x="104" y="180" width="138" height="56" rx="6" fill="#14302a" stroke="#34d399" stroke-width="2"/><text x="173" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">S/4HANA</text><text x="173" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">public edition</text><rect x="254" y="180" width="138" height="56" rx="6" fill="#14302a" stroke="#34d399" stroke-width="2"/><text x="323" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">S/4HANA</text><text x="323" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">private edition</text><text x="200" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">only the bottom row tells you who sets the date</text></svg>
```

SAP's own training material gives the translation in a table [@sapcamadas]. **GROW with SAP** is the sales package that leads to *SAP Cloud ERP*, the marketing name of the public edition. **RISE with SAP** is the package that leads to *SAP Cloud ERP Private*, the private edition. The same material warns that *SAP Cloud ERP*, with nothing after it, also serves as an umbrella for both. So the newest name is also the most ambiguous.

There is a second trap, which the table doesn't show. SAP documents from 2026 also mention an **SAP ERP, private edition**: ECC, from the previous generation, running in a private cloud [@sap2031; @sapcompat, slide 5]. "We moved to the private cloud" does not prove that a company has left ECC. Ask.

Why would a supplier change names so often? We found no study of this case, and the plainest answer is that sales names serve sales. What matters to the design is the rule: **package and brand go in the contract column; the box in the diagram gets the technical name**.

## The edition says who decides what the contract didn't foresee
The short part explains the edition by its calendar. There is a deeper explanation, and it comes from the economics of contracts.

No contract foresees everything. Oliver Hart and Sanford Grossman asked who decides about what was left out. They called it the **residual right of control**, and proposed that owning a thing means having that right: deciding how it is used in everything the contract doesn't say [@hart2016, p. 373].

Apply it to the three homes. The reading is this lesson's; Hart was not talking about ERPs.

| Something nobody foresaw comes up | Public edition | Private edition | Own installation |
|---|---|---|---|
| A field moves in the new version | SAP decides and tells you | the company sees it before setting the day | the company decides whether to install |
| The factory needs to stop the upgrade at its busiest time | the date isn't hers | she reschedules, within the limit | she sets no date |
| The system goes ten years without an upgrade | it doesn't happen | it breaks the contract | it is allowed, and the risk is hers |

So "which edition?" means: **who has the last word when something unwritten happens?** Hart adds a point that changes the buying conversation. Control is like any other good: sometimes it is best for one side to hold all of it, and sometimes to split it [@hart2016, p. 373]. Keeping the decision is expensive for a company without people to exercise it. A company that "runs its own system" and never upgrades it kept the right and gave up its use.

## Why the public edition has no button to put things off
Marisol said she doesn't get a button to put it off until next year. That sounds like bad will. It is architecture.

SAP's material explains that the technical names separate two arrangements: many customers in the same environment, or one customer per environment [@sapcamadas]. The first is called **multi-tenancy**. A research team at Delft University of Technology helped a Dutch maker of business systems move a product from one arrangement to the other, and described what changes. The supplier deploys **one** instance instead of hundreds or thousands. In exchange, the customer stops having a branch of the program of its own: whatever is different has to fit into configuration [@bezemer2010, p. 1 and 2 of the paper].

Put the two sentences together. If there is one instance, there is one version. A button to put things off for Jurema would force the supplier to keep two, and the second customer would ask for a third. The single date and the limit on changing the standard are **the same decision**, seen from two sides. Anyone negotiating "we want the public one, but on our own date" is asking for another product.

This also shows where the lower price comes from. The saving is born out of the very thing that annoys you.

## There are three clocks, and the product's is the most misleading
The ruler in the short part shows SAP's commitment to S/4HANA until the end of 2040. Read again what was promised. The 2022 announcement explains it: until 2040, there will be **at least one release** of S/4HANA in maintenance [@sapritmo2022]. The promise belongs to the line. Each release has an end of its own.

```svg alt="Mainstream maintenance bars: ECC with packages 0 to 5 and S/4HANA 2020 until the end of 2025; S/4HANA 2021 until the end of 2026; ECC with packages 6 to 8 and S/4HANA 2022 until the end of 2027; S/4HANA 2023 until the end of 2030; S/4HANA 2025 until the end of 2032" legenda="Each bar ends on 31 December, touching the mark of the following year. The red ones have already ended at the yellow line. Two of them belong to the new product."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M152 34V262" stroke="#334155" stroke-width="1.5"/><text x="152" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2026</text><path d="M220 34V262" stroke="#334155" stroke-width="1.5"/><text x="220" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2028</text><path d="M288 34V262" stroke="#334155" stroke-width="1.5"/><text x="288" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2030</text><path d="M356 34V262" stroke="#334155" stroke-width="1.5"/><text x="356" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">2032</text><text x="110" y="57" font-size="15" fill="#e6edf3" text-anchor="end">ECC, pack 0-5</text><rect x="118" y="42" width="34" height="20" rx="6" fill="#fb8b8b"/><text x="110" y="88" font-size="15" fill="#e6edf3" text-anchor="end">ECC, pack 6-8</text><rect x="118" y="73" width="102" height="20" rx="6" fill="#6aaeff"/><text x="110" y="119" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2020</text><rect x="118" y="104" width="34" height="20" rx="6" fill="#fb8b8b"/><text x="110" y="150" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2021</text><rect x="118" y="135" width="68" height="20" rx="6" fill="#fb8b8b"/><text x="110" y="181" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2022</text><rect x="118" y="166" width="102" height="20" rx="6" fill="#6aaeff"/><text x="110" y="212" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2023</text><rect x="118" y="197" width="204" height="20" rx="6" fill="#34d399"/><text x="110" y="243" font-size="15" fill="#e6edf3" text-anchor="end">S/4HANA 2025</text><rect x="145.2" y="228" width="244.8" height="20" rx="6" fill="#34d399"/><path d="M187.0 30V262" stroke="#facc15" stroke-width="3"/><text x="187.02" y="22" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">10 January 2027</text></svg>
```

These are the three clocks.

**The line's.** This is the one that goes into the board's presentation. It says the choice isn't a dead end.

**The release's.** Up to release 2022, it was five years of mainstream maintenance. From 2023 on, it is seven [@sapritmo2022]. This is the clock that decides whether a serious fault gets mended.

**The right to use.** This is the least known. Some ECC functions were carried into S/4HANA inside *compatibility packs*, for a limited time. When that time runs out, what expires is the **right to use** them, and not only the maintenance [@sapcompat, slide 3]. In the presentation of February 2026, the limit was 31 May 2026 for most of those functions in a company's own installation, with exceptions until 2030, and the end of 2030 under cloud contracts [@sapcompat, slides 6 and 7]. A company can be on the new product, on a maintained release, using a function it no longer has the right to use.

Notice what this does to the sentence "we're on S/4HANA, so we're fine". It answers the first clock and is silent about the other two.

## Three traditions answer the same question in different ways
"What is this system?" has three serious answers, and each one sees what the others miss.

**The identification tradition** asks for the full name. It comes from security and licence management. It gains precision: two people who fill in the same fields are talking about the same thing. It loses power: the naming standard even tells you not to store data about one particular installation in the name [@cpe2011, p. 13], and life happens in the installation.

**The economics of contracts** asks who decides where the paper is silent. It explains why two companies with the same program live in opposite situations. It loses history: it assumes parties who know what they signed.

**The social study of technology** asks what the people around it believe can be done. Cadili and Whitley work here, and the "Predict" part tells their case. It explains why the same product looks rigid in one place and flexible in another. It loses measurement: believing that something can change doesn't make SAP change the date.

This lesson's card joins the three: name, control and neighbourhood. If you can take only one question to the first meeting, take the second. **Who decides the day of the next version** tends to reveal the other two.

## What stays with the neighbouring lessons
[aula:trocaversao] compares the ways out when support ends. [aula:nucleo] deals with configuring, extending or changing. [aula:saplimpo] grades extensions. [aula:lockin] discusses being tied to a supplier. This lesson keeps the step that comes before all of them: **knowing which system is in front of you, and proving it**.

# imagine
## What the hammock shows and what it hides
The analogy is right about the essentials. The hook is the same, and what changes is who may drill into the wall and when it will be rebuilt. It is also right about something that goes unnoticed: the woman who owns her home has the most freedom and nobody to warn her about the roof.

It misleads in three places.

**In the hotel, the works improve the room.** In a system, the new version may improve the whole and spoil your own corner. Zuleide's label gains nothing when a field moves.

**In the rented house, there is one wall at a time.** In a system, the walls touch. A hole in dispatch may show up in billing, because the areas use the same records. [aula:erpcrm] shows which ones.

**If you live in one place, you don't live in the other two.** Jurema lives in all three at once, and that is common. In January 2026, the German-speaking user association asked its members which SAP ERPs they use. The answer was 56% on their own S/4HANA, 54% on ECC or earlier generations, 17% on the private edition and 5% on the public one [@dsag2026].

Add them up: 132%. The answers overlap, because the same company ticks more than one. If every company uses at least one of the four, the average is **1.32 systems per company that answered**. This is an association of customers, and 2026 compares better with 2024 than with 2025, because the way of collecting answers changed [@dsag2026]. It does not represent Brazil. It serves to knock down the idea that "which SAP does the company have?" asks for a single answer.

The analogy leaves out the person who works at the hotel. Somebody gets the notice of the works, moves the guests to other rooms and checks the hooks one by one. At Jurema that person is Marisol, and she comes back in this lesson with a sum in her hand.

# preveja
## Twelve versions frighten more than three. Should they?
Nearly everyone looks at the twelve and thinks: four times as many versions, four times the risk. The sum deserves a little calm.

Suppose that SAP changes the product every half-year, and that one half-year of change has a chance $q$ of breaking the label. Suppose one half-year has no influence on another. In six years there are twelve half-years of change, **in all three places**. The public edition delivers the change in twelve instalments. The private one packs four half-years into each of its three.

The chance that the label breaks at least once in six years is the same:

$$ 1-(1-q)^{12} = 1-\left[(1-q)^{4}\right]^{3} $$

With $q = 5\%$, it is 46% in both cases. **Frequency doesn't change the amount of change; it changes the size of each bite.** What the twelve versions charge extra is work with a date on it: twelve times somebody has to set the days aside, set up the test and look at the result.

The sum rests on a strong assumption: that the private edition ends up receiving the same changes as the public one. It fails in two ways. The two have different contents, and the public one has fewer doors for the kind of alteration that tends to break. And four half-years of change together may get in each other's way. The "Watch it unfold" part puts a number on that second effect.

## The first guess about what will run out tends to be wrong
Try it with colleagues. It is 10 January 2027. Which of these systems is already **outside** mainstream maintenance: an ECC 6.0 with enhancement package 8 or an S/4HANA 2021?

The natural guess is "ECC, of course, it's the old one". The program below applies the rules SAP announced. For ECC, maintenance of packages 6 to 8 runs until the end of 2027, and that of packages 0 to 5 stopped at the end of 2025 [@sapcompat, slide 5]. For S/4HANA, it is five years up to release 2022 and seven from 2023 on [@sapritmo2022].

```python rodar
from datetime import date

TODAY = date(2027, 1, 10)


def end(year):
    # rule announced in 2022: 5 years before release 2023, 7 after
    return year + (7 if year >= 2023 else 5)


cards = [("ECC 6.0, packages 0 to 5", 2025), ("ECC 6.0, packages 6 to 8", 2027)]
for year in (2020, 2021, 2022, 2023, 2025):
    cards.append((f"S/4HANA {year}", end(year)))

print("On 10 January 2027, mainstream maintenance:")
for name, year in cards:
    days = (date(year, 12, 31) - TODAY).days
    if days < 0:
        text = f"ended {-days} days ago"
    else:
        text = f"{days} days left"
    print(f"{name:<25} end of {year}  {text}")
```

The old product still has a year ahead of it. The "new" one, in release 2021, ended ten days ago. Release 2020 ended together with the ECC on a low package.

The reason for the wrong guess is familiar to people who study judgement: we answer the question that comes with less effort. "Which is the oldest?" has an immediate answer. "Which has no maintenance?" sends you off to find the release. The word "old" describes the product's generation; maintenance runs by release. Saying that this is the mechanism here is this lesson's reading. We found no study that has measured it with business systems.

## The answer "it depends on the edition" comes too soon
There is an opposite mistake, made by people who have already learnt the lesson. They memorise it: public is rigid, private is flexible. And they stop asking.

Sarah Cadili and Edgar Whitley followed a decision like this from the inside. The central accounting department of a multinational, renamed Petrolco, had to adopt SAP hosted at another site of the group. There were two candidates, one in the United States and one in Europe. **The product was the same.** The project team saw the American installation as rigid and the European one as open [@cadili2005, p. 180 to 183].

Why? The American one had served many units for years, and touching it bothered everyone. The European one had not even gone live. The authors note that both met most of the requirements, according to the project's own technical lead, and that the team was equally distant from the configuration of both [@cadili2005, p. 182]. The difference in flexibility came from the **network of people around it**: how many units already depended on that arrangement, and how much room to negotiate each one offered.

It is a single case, at an early stage, and the decision had not been taken when the paper was written. It does not prove that the edition doesn't matter. It suggests that the edition says what is allowed, and the neighbourhood says what is possible. A system's card deserves one more line: *who else depends on this environment, and who has to agree to a change in it*.

# rodar
## Each corridor sentence rules out some systems, and none rules out all
Go back to the start of the conversation. Zuleide says "SAP", Tadeu says "the machine is ours", Marisol says "it arrives in August". Raoni listens like someone playing a guessing game: at each clue, he crosses out whatever doesn't fit.

The program does the same with five possible arrangements. It simplifies: each arrangement has three marks at most. A sentence keeps alive only the arrangements that carry all its marks.

```python rodar
systems = {
    "ECC on site": {"ecc", "site"},
    "ECC, private cloud": {"ecc", "cloud"},
    "S/4HANA on site": {"s4", "site"},
    "S/4HANA, private": {"s4", "cloud"},
    "S/4HANA, public": {"s4", "cloud", "august"},
}
sentences = [
    ("We use SAP", set()),
    ("It's S/4HANA", {"s4"}),
    ("The server sits in our room", {"site"}),
    ("It's S/4HANA and it's in the cloud", {"s4", "cloud"}),
    ("SAP installs the new one in August", {"august"}),
]


def fits(clues):
    return [n for n, has in systems.items() if clues <= has]


for sentence, clues in sentences:
    left = fits(clues)
    print(f"{sentence}: {len(left)} of 5")
    if len(left) < 3:
        print("   ", " or ".join(left))
```

"We use SAP" rules out nothing. That is why the sentence sounds true and doesn't help. "It's S/4HANA" leaves three. The month of August leaves one, and it came from the person who **lives** the calendar, not from the person who signed the contract.

```svg alt="Four sentences in a row leave five, three, two and one possible arrangement" legenda="Read from top to bottom. The first sentence does not clear a single square, and it opens this story."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="32" font-size="16" fill="#e6edf3" text-anchor="start">"We use SAP"</text><rect x="236" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="300" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="332" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="364" y="16" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M24 40v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M24 60l-6-8h12z" fill="#94a3b8"/><text x="14" y="84" font-size="16" fill="#e6edf3" text-anchor="start">"It is S/4HANA"</text><rect x="236" y="68" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="68" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="300" y="68" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="332" y="68" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="364" y="68" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><path d="M24 92v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M24 112l-6-8h12z" fill="#94a3b8"/><text x="14" y="136" font-size="16" fill="#e6edf3" text-anchor="start">"and it is in the cloud"</text><rect x="236" y="120" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="120" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="300" y="120" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="332" y="120" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="364" y="120" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><path d="M24 144v14" stroke="#94a3b8" stroke-width="2.5"/><path d="M24 164l-6-8h12z" fill="#94a3b8"/><text x="14" y="188" font-size="16" fill="#e6edf3" text-anchor="start">"the new one: August"</text><rect x="236" y="172" width="26" height="26" rx="6" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="268" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="300" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="332" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="364" y="172" width="26" height="26" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="200" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">full squares: arrangements still possible</text></svg>
```

There is a lower limit to this game. Each yes-or-no question splits the candidates into two groups. With five candidates, two questions can tell apart four at most. You need **three**. Exercise 5 asks for the proof and a good sequence.

The real game has one more rule, though: people may be mistaken. Someone who heard "cloud" in a presentation may repeat the word about an ECC hosted elsewhere. So the card asks for two different things: the **clue**, which came from a person, and the **proof**, which came from the contract or from the version screen of the system itself. A clue is enough to start the design. Approving it takes proof.

## Upgrade always or now and then: a curve with a bottom
The second question in the conversation is Tadeu's: "then isn't it better to save it all up and test once?". Sometimes it is. You can say when.

Call $T$ the number of half-years between two upgrades. Each upgrade has a **fixed** part, of $F$ days: booking people, copying data, setting up the environment, writing the report. And it has a part that grows with the amount of piled-up change, $a\,T^k$. The exponent $k$ is the question that matters. If $k = 1$, two half-years together give twice the work of one. If $k > 1$, they give more than twice, because the changes get in each other's way: when the label fails, there are more suspects.

The cost per half-year is

$$ C(T) = \frac{F + a\,T^{k}}{T} $$

With $F = 6$ and $a = 2$, one version per half-year costs the 8 days of the short part. The program compares three rhythms: the public edition's, one jump every two years and the private edition's seven-year limit. The result is in testing days per year, with invented figures.

```python rodar
FIXED = 6  # days spent on any upgrade
CHANGE = 2  # days for one half-year of piled-up change


def per_year(halves, k):
    jump = FIXED + CHANGE * halves**k
    return 2 * jump / halves


print("k     public  private  at the limit  lowest cost")
for k in (1.0, 1.2, 1.5, 2.0):
    v = [per_year(h, k) for h in (1, 4, 14)]
    if k > 1:
        best = (FIXED / (CHANGE * (k - 1))) ** (1 / k)
        where = f"{best / 2:.1f} years"
    else:
        where = "never: put it off"
    print(f"{k:<6}{v[0]:>6.1f}{v[1]:>9.1f}{v[2]:>14.1f}  {where}")
```

```svg alt="Three curves of yearly cost against the interval between upgrades: with k equal to 1 the curve only falls; with 1.5 it falls until about one year and eight months and rises slowly; with 2 it falls until about one year and rises fast" legenda="Follow each line from left to right and find its lowest point. If piled-up changes get in each other's way, waiting stops being free. The figures are invented."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M44 214H384M44 214V24" stroke="#64748b" stroke-width="2" fill="none"/><text x="38" y="173" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M44 168.0H384" stroke="#1f2937" stroke-width="1"/><text x="38" y="127" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><path d="M44 122.0H384" stroke="#1f2937" stroke-width="1"/><text x="38" y="81" font-size="15" fill="#a9b7c6" text-anchor="end">30</text><path d="M44 76.0H384" stroke="#1f2937" stroke-width="1"/><text x="38" y="35" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><path d="M44 30.0H384" stroke="#1f2937" stroke-width="1"/><text x="92" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="140" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="188" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="236" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="284" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="332" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="380" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><path d="M68.0 140.4 L72.8 149.6 L77.6 156.2 L82.4 161.1 L87.2 164.9 L92.0 168.0 L96.8 170.5 L101.6 172.6 L106.4 174.4 L111.2 175.9 L116.0 177.2 L120.8 178.3 L125.6 179.4 L130.4 180.3 L135.2 181.1 L140.0 181.8 L144.8 182.5 L149.6 183.1 L154.4 183.6 L159.2 184.1 L164.0 184.6 L168.8 185.0 L173.6 185.4 L178.4 185.7 L183.2 186.1 L188.0 186.4 L192.8 186.7 L197.6 187.0 L202.4 187.2 L207.2 187.5 L212.0 187.7 L216.8 187.9 L221.6 188.1 L226.4 188.3 L231.2 188.5 L236.0 188.7 L240.8 188.9 L245.6 189.0 L250.4 189.2 L255.2 189.3 L260.0 189.5 L264.8 189.6 L269.6 189.7 L274.4 189.8 L279.2 190.0 L284.0 190.1 L288.8 190.2 L293.6 190.3 L298.4 190.4 L303.2 190.5 L308.0 190.6 L312.8 190.7 L317.6 190.8 L322.4 190.8 L327.2 190.9 L332.0 191.0 L336.8 191.1 L341.6 191.1 L346.4 191.2 L351.2 191.3 L356.0 191.4 L360.8 191.4 L365.6 191.5 L370.4 191.5 L375.2 191.6 L380.0 191.7" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="330" y="184" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">k = 1</text><path d="M68.0 140.4 L72.8 147.8 L77.6 152.8 L82.4 156.2 L87.2 158.6 L92.0 160.4 L96.8 161.6 L101.6 162.5 L106.4 163.1 L111.2 163.5 L116.0 163.7 L120.8 163.8 L125.6 163.8 L130.4 163.8 L135.2 163.6 L140.0 163.4 L144.8 163.1 L149.6 162.9 L154.4 162.5 L159.2 162.2 L164.0 161.8 L168.8 161.4 L173.6 161.0 L178.4 160.6 L183.2 160.2 L188.0 159.7 L192.8 159.3 L197.6 158.8 L202.4 158.4 L207.2 157.9 L212.0 157.4 L216.8 157.0 L221.6 156.5 L226.4 156.0 L231.2 155.5 L236.0 155.1 L240.8 154.6 L245.6 154.1 L250.4 153.6 L255.2 153.1 L260.0 152.7 L264.8 152.2 L269.6 151.7 L274.4 151.2 L279.2 150.8 L284.0 150.3 L288.8 149.8 L293.6 149.4 L298.4 148.9 L303.2 148.4 L308.0 148.0 L312.8 147.5 L317.6 147.0 L322.4 146.6 L327.2 146.1 L332.0 145.7 L336.8 145.2 L341.6 144.8 L346.4 144.3 L351.2 143.9 L356.0 143.4 L360.8 143.0 L365.6 142.5 L370.4 142.1 L375.2 141.6 L380.0 141.2" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><text x="330" y="122" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">k = 1.5</text><path d="M68.0 140.4 L72.8 145.9 L77.6 148.8 L82.4 150.1 L87.2 150.2 L92.0 149.6 L96.8 148.4 L101.6 146.8 L106.4 144.9 L111.2 142.8 L116.0 140.4 L120.8 137.9 L125.6 135.2 L130.4 132.4 L135.2 129.6 L140.0 126.6 L144.8 123.6 L149.6 120.5 L154.4 117.4 L159.2 114.2 L164.0 111.0 L168.8 107.7 L173.6 104.4 L178.4 101.1 L183.2 97.8 L188.0 94.4 L192.8 91.0 L197.6 87.6 L202.4 84.2 L207.2 80.8 L212.0 77.3 L216.8 73.9 L221.6 70.4 L226.4 66.9 L231.2 63.4 L236.0 59.9 L240.8 56.4 L245.6 52.9 L250.4 49.3 L255.2 45.8 L260.0 42.3 L264.8 38.7 L269.6 35.2 L274.4 31.6 L279.2 28.0" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="3 4"/><text x="206" y="42" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">k = 2</text><text x="52" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">testing days a year</text><text x="214" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">years between two upgrades</text></svg>
```

Read the rows from top to bottom. With $k = 1$, putting things off always pays, and the public edition looks like a punishment. With $k = 1.5$, the best is to jump every year and eight months, and waiting seven years costs as much as following the public one. With $k = 2$, the seven years cost **57 days a year**, and the best rhythm is close to one year.

**The argument between "always up to date" and "when we can" is an argument about $k$**, and hardly anyone says what theirs is. Tadeu speaks as if $k$ were 1. The supplier's material speaks as if it were a good deal higher. Neither has measured it.

And you can measure it at home. At each upgrade, write down how many half-years it gathered and how many days it took, with the fixed part kept apart. With four or five records you can already see whether the curve bends. We found no study that publishes this exponent for business systems. The shape of the function is this lesson's own, and the 4 days a year in the short part use the most optimistic assumption, that the size of the change doesn't weigh at all ($a = 0$, with $F = 8$).

## The public edition's calendar, seen from the inside
SAP's training material describes what happens each February and August [@saplancar]. Six weeks before, a notice arrives by email. First the **test system** changes. Three weeks later, development and production change.

So Marisol's window isn't six months. It is **three weeks**.

Three details in the same material change the design of the label. Improvements to functions the company already uses arrive by themselves; entirely new processes come in only if it switches them on. Many functions, once activated, **cannot be switched off**. And an extension made on the previous release may not be accepted by a system that has already been upgraded, while the environments sit on different releases.

The release code carries the date. 2708, for example, means August 2027 [@saplancar]. A contract, a notice or a screen that says "2702" already answers two questions on the card.

### The sum Marisol brought to the meeting
"Sixteen days a year" sounds like little for a whole company. Marisol asked for two minutes and wrote on the board.

Of the 8 days for each version, 5 belong to dispatch in Santiago, 2 to IT and 1 to architecture. Dispatch has four people. In February, two are on holiday. That leaves two people for 15 working days, **30 person-days**. The 5 days of testing take **17%** of that, exactly when there are fewer hands to pack.

"In your report, the public edition costs 16 days a year. At my dock, it costs a sixth of February. It's the same number."

Raoni had presented the company's average. The average was right, and it erased two things: **whose** the days were and **when** they fell. The case is invented; you can redo the sum with your own team.

What changed afterwards? Head office began sending one person for three days in each window, and the list of tests fell from 20 labels to 12. That has a real price: the person from head office loses six days a year of their own work, and some combinations are no longer tested. Marisol wrote down which.

### Which twelve?
The old twenty had been chosen by habit: the ones that go out most. That tests the common case a lot, and the meeting of two rare things very little.

The standards institute of the United States studied what triggers failures in programs. In one set of failures from a NASA system, 67% appeared with **one** wrong value alone, and 93% with **two** at most [@nist2010, p. 5]. Hence a practical rule: make sure every **pair** of values appears in some test.

Jurema's label depends on four things. The program builds the shortest list it can, one label at a time, always choosing the one that covers most pairs not yet seen.

```python rodar
from itertools import combinations, product

factors = {
    "roll": ["cotton", "canvas", "knit"],
    "printer": ["old", "new"],
    "destination": ["Chile", "export"],
    "batch": ["short", "long"],
}


def pairs(case):
    return set(combinations(enumerate(case), 2))


every = list(product(*factors.values()))
missing = set().union(*(pairs(c) for c in every))
print(len(every), "possible labels,", len(missing), "pairs")

chosen = []
while missing:
    best = max(every, key=lambda c: len(pairs(c) & missing))
    chosen.append(best)
    missing -= pairs(best)
    print(" + ".join(best), "| left:", len(missing))
```

**Six labels cover every pair in twenty-four combinations.** Fewer than six is impossible: there are three kinds of roll and two printers, and each of the six meetings needs a label of its own. Marisol kept those six, plus the six that go out every day.

The limit is in the source itself: 7% of the failures were left over, and they needed three or more conditions together. And the technique sees only the factors that somebody remembered to list. The people who pack remember a fifth one, the damp in the paper, which architecture would never have written.

# linhas
## Line 1: inside the name ECC there is a number that decides everything
"SAP ECC, installed in 2009" hides a one-digit piece of information. ECC 6.0 received **enhancement packages**, numbered up to 8; zero means none. By the ruler SAP published in 2026, packages 0 to 5 lost mainstream maintenance at the end of 2025. Packages 6 to 8 run until the end of 2027 and can buy extended maintenance until the end of 2030 [@sapcompat, slide 5].

Extended maintenance costs, according to the 2020 announcement, **two percentage points** more on the maintenance base. A company that doesn't sign up for it falls into customer-specific maintenance, which deals with problems that are already known, at the same price as before [@sapnews2020].

In October 2026, SAP added a fact that many cards don't record: the **database underneath**. For ECC on a third party's database, the support and resale agreements end at the close of 2030. After that, the tools for converting that system to S/4HANA are no longer available, and the supported path becomes a new implementation [@sap2031]. One more line on the card, "database: which?", separates those who still have two ways out from those who will have one.

Comparing the ways out is the subject of [aula:trocaversao]. What matters here is the effect on the reading: Jurema's head office is not identified yet. The package and the database are missing.

## Line 2: "SAP installs it" is a sentence about who carries the test
In the public edition, the work of installing left the company. The work of **checking** stayed. The economics of contracts helps you see the exchange: the company handed over the right to choose the date and got back the duty to be ready on it.

The exchange can be excellent. A company without a team to run an ERP gains a professional operation. The mistake lies in recording the gain and forgetting the duty. On the card, the line "who installs: SAP" always asks for its companion: **"who checks: name, and how many days"**.

## Line 3: the seven-year limit isn't for every release
Here the short part simplifies. The seven years apply to releases from 2023 on. Sobral's S/4HANA was installed some years ago. Raoni asks for the release, and Tadeu reads it off the screen: **2021**.

Go back to the program's output in "Predict". Mainstream maintenance for release 2021 ended on 31 December 2026. The conversation takes place on 10 January.

The private edition's contract asks the company to stay within mainstream maintenance [@sapcamadas]. Sobral left it ten days ago. While the whole room worried about head office's ECC, the modern system was the one at fault. What that means in practice depends on the contract, and it is a conversation for today, with the operator and with the legal team.

Nobody hid anything. The date was in a public presentation. One cell was missing from the card.

What does Raoni do in the first hours? First, he **confirms**: he asks for an image of the version screen, because Tadeu may have read the test system. Second, he **measures the real harm**: is there a serious ticket open? Is a change in the law due in the next few months that depends on a fix from the supplier? With neither, the urgency belongs to the contract and not to the operation. Third, he **tells the people in charge the same day**, along with what is still unknown. Fourth, he **pauses changes of their own** in Sobral until there is a date, so as not to add to the work of the upgrade that is coming.

There are two tempting things he doesn't do: he doesn't rush to install the new version over a weekend, and he doesn't wait for the operator's answer before speaking up.

```python rodar
FIELDS = [
    "product",
    "edition",
    "release",
    "database",
    "who installs",
    "next date",
    "maintained until",
    "owner",
]
NA = "not applicable"

cards = {
    "Head office": {
        "product": "ECC 6.0",
        "edition": NA,
        "who installs": "the company",
        "next date": NA,
    },
    "Sobral": {
        "product": "S/4HANA",
        "edition": "private",
        "release": "2021",
        "database": "HANA",
        "who installs": "the operator, on the agreed day",
        "next date": "2028",
        "owner": "Tadeu",
        "maintained until": "2026",
    },
}

for place, card in cards.items():
    missing = [f for f in FIELDS if f not in card]
    print(f"{place}: {len(card)} of {len(FIELDS)} fields")
    for field in missing:
        print("   ask:", field)
    end = card.get("maintained until", "")
    date = card.get("next date", "")
    if end.isdigit() and date.isdigit() and date > end:
        print(f"   conflict: upgrade in {date}, ends in {end}")
```

The program does two things that a pretty spreadsheet doesn't. It separates an **empty** field from one that is **not applicable**, as the naming standard recommends. And it crosses two filled fields: an upgrade planned for 2028 on a release maintained until 2026 is a contradiction, even on a complete card. **A full card isn't a right card.**

## Line 4: from request to need, and from need to three designs
"Change the standard program" came from head office, because there it had always been done that way. The request carried the history of one system into the other two.

The need fits on one line: *every roll leaves with its destination, batch and weight readable*. It holds for all three homes. The design doesn't.

| | Head office, ECC | Sobral, private | Chile, public |
|---|---|---|---|
| Likely path | an extension at the points provided; changing the standard only with a written reason | an extension kept apart from the standard | an extension allowed in the cloud, reading the delivery through a published interface |
| Who tests | dispatch at head office | dispatch in Sobral | dispatch in Santiago and one person from head office |
| When | at each package installed | at each release, and before leaving maintenance | in the three weeks of February and of August |
| What ages first | the system itself | the release | the extension |

The last row is the one Raoni puts first. A design that doesn't say **what in it will age first** isn't finished yet.

## Why there is a best rhythm: the proof
In "Watch it unfold", the "lowest cost" column came from a formula. It is worth seeing where it comes from, because the conclusion is stronger than the figures.

::: teorema The best interval between upgrades
Let $C(T) = \frac{F}{T} + a\,T^{k-1}$, with $F > 0$, $a > 0$ and $T > 0$. If $k > 1$, there is a single interval of lowest cost, and it is
$$ T^{*} = \left(\frac{F}{a\,(k-1)}\right)^{1/k} $$
If $k \le 1$, there is none: putting off always lowers the cost per half-year.
:::

::: demonstracao
The derivative is $C'(T) = -\frac{F}{T^2} + a(k-1)T^{k-2} = \frac{a(k-1)T^{k} - F}{T^2}$. Its sign depends only on the numerator.

If $k > 1$, the numerator starts at $-F$, near zero, and grows without stopping. It changes sign once, when $T^k = \frac{F}{a(k-1)}$. Before that point the cost falls; after it, the cost rises. So there is a minimum, and only one.

If $k \le 1$, then $a(k-1)T^k \le 0$, and the numerator is always negative. The cost falls for every $T$.
:::

Three consequences come out of the formula without any arithmetic.

**Making the fixed part cheaper means upgrading more often.** If an automated test cuts $F$, $T^{*}$ goes down. A team that automates and keeps the same calendar has left part of the gain on the table.

**The more changes of your own, the shorter the interval should be.** Altering the standard raises $a$ and probably $k$. The company that has changed the system most is the one that can least afford to put things off, and it is often the one that does so most.

**The curve is shallow near the bottom.** With $k = 1.5$, the best interval is 3.3 half-years and costs about 10.9 days a year; with 4 half-years, 11.0. Getting the rhythm slightly wrong costs next to nothing. That is good news: the date of the upgrade can be chosen by the busy season, the year-end closing and the holidays.

The model ignores the contract's time limit, which pushes the interval down. And it ignores something more serious, which deserves a clock of its own.

## Security fixes run on another clock
A major version and a security fix are often called by the same word, "update". They are different decisions. In the first, waiting costs piled-up work. In the second, waiting leaves open a door that everyone already knows about.

Steve Beattie and colleagues put the two fears on the same chart. Applying too soon exposes you to a faulty fix. Applying too late exposes you to the attack. They gathered 136 records of flaws from 1999 to 2001. Leaving out 24 that were not fixes, 112 remained, and **20 were corrected again or withdrawn**, 18%. The risk of the fix being bad fell fast up to certain points, and the authors suggested two good moments: 10 and 30 days after release [@beattie2002, p. 237 and 241].

The data are a quarter of a century old. Attackers have become faster, and fixes have changed. Don't copy the numbers. Copy the question: *for this fix, which fear is growing faster this week?*

The consequence for the card is a line that separates the two: **who installs security fixes, and in how many days?** In the public edition, the answer is SAP. In an own installation, it is the company, alone. The one that "runs its own system" often has that field blank.

## In Brazil, a version that is sold has to carry its own validity
Brazil's software law has a provision that few people in technology know. The licence contract or the tax document must state the **technical validity period of the version** sold. During that period, the seller is obliged to provide technical services for the program to work properly [@lei9609, arts. 7 and 8].

The Federal Court of Accounts used those articles in an audit of large software makers, SAP among them. The report ties technical validity to the duty to correct errors, and observes that **it isn't always clear what a version is**: there are corrections, packages and new features that don't change the main number [@tcu2569, paragraphs 304 to 311]. It is the same doubt as our card's, voiced by auditors.

The decision that came out of it ordered guidance for federal bodies not to sign a contract that refers to a **rule outside the contract** [@tcu2569, item 9.1.1.1.1.1]. For anyone building a card, it is excellent advice: a date that lives on a supplier's web page can change without your signature.

The work is from 2018, and deals with public purchasing and licence contracts. A cloud subscription has another shape, and how far the law reaches into a private contract is a question for the legal team. The question an architect takes with her is short enough to write down: *what is the technical validity of the version we are buying, and on which page of the contract is it?*

# quebre
## The robot depended on a position, and nobody had promised the position
The label robot read the delivery screen. In February, a field moved, and 140 rolls left with no destination. The fix in the short part swaps the screen for a published interface. Why does that help, if the interface can change too?

The difference lies in **who promised what**. The name of a field in a published interface is part of a contract: there is documentation, and a change is announced. The position of a field on a screen is part of no contract at all. Anyone who uses it has built on an accident.

Contracts break too, and this has been counted. José Laerte Xavier analysed 317 libraries in the Java language, at the Federal University of Minas Gerais in Brazil. Of 501,645 changes to interfaces, 140,460 broke compatibility: **28%**. In the median library, 14.8% [@xavier2017, p. 54 of the PDF]. The effect on those who use them was much smaller: at the median, 2.5% of the clients of a changed type were hit, but in a quarter of the cases it passed 13% [@xavier2017, p. 60 of the PDF].

Aline Brito and colleagues went to ask why. They followed 400 libraries for 116 days and heard from the people responsible for 59 confirmed breaks, in 19 projects. The most common reasons were creating a new function, making the interface leaner and helping maintenance [@brito2018, p. 1 and 8]. Whoever breaks your label is probably improving something.

These are open libraries and not a commercial ERP, which has other incentives and another policy. What carries over is the shape of the risk: most people feel nothing, and a minority feels a lot. The label needs to know which group it is in **before** February.

If you already have robots, you don't need to throw them out tomorrow. Petr Průcha started from companies' complaints about maintaining them and showed, in 12 processes, that **variation in running time** closely follows the success rate, with a correlation of −0.91 [@prucha2023, p. 1]. It is a small study and a preprint. Even so, it gives you a cheap watch: a robot that has begun to take irregular amounts of time is worth looking at before it fails. Until the interface arrives, measure that, and don't let the robot print an empty field.

## "In December, SAP switches us off"
Jurema's board is going to discuss the future of head office. The consultancy Aroeira, also fictional, prepared the first slide. A red background, a countdown, one sentence: *"On 31 December 2027, SAP switches off your system"*.

Raoni knows it is wrong. The system will still start up on 1 January. What ends is mainstream maintenance, with the extended kind on sale until 2030.

Nara, from Aroeira, isn't naive. She has watched three boards put the matter off until it became an emergency. "With the right sentence I get fifteen minutes of attention. With the complete sentence, I get a *let's look at it in the second half*." She also has an interest, and says so before anyone asks: if the project goes ahead, Aroeira is a candidate.

Tadeu hated the slide for another reason. Seventeen years of his work had turned into a time bomb in red. He keeps a list of 212 alterations he made to the system and hasn't shown it to anyone. "They'll look at it as proof of guilt," he thinks.

**The research is on Nara's side, and that is why the case is hard.** Huoy Min Khoo, Cecil Chua and Daniel Robey studied how an organisation got people to take part in an SAP upgrade that would bring them little benefit. The frame that motivated most was the negative one, which presented **someone outside as a threat**. And there was a side effect: speaking like that strengthened the position of the IT group itself [@khoo2011]. In an earlier piece of work on the same subject, the message that worked was survival: take part so that the organisation can go on operating [@khoo2009].

It is a case study, of which we read only the abstract. It says what moves people; it doesn't say what happens the second time the threat doesn't come true.

Raoni has three possible answers.

**Let it pass.** The slide works, and the meeting moves on. In 2028, with the system running, someone will remember the sentence. The next date, which may be true, will be worth less. And Tadeu will have learnt that his list is ammunition.

**Correct it in the meeting, in front of everyone.** The truth comes out, and Nara loses her authority in the first minute. The board goes away remembering the quarrel. Her work, which is good, goes down with it.

**Ring Nara beforehand and offer a better sentence.** Raoni suggests: *"The system doesn't stop in 2027. What stops is the mending of serious faults, unless we pay more. And in 2030 we lose one of our two ways out."* It is frightening enough, and every word has a source.

He chooses the third. It costs him: he spends the evening checking documents and gives up being seen to correct the consultancy. And the sentence is longer, so Nara is right to fear that somebody will yawn.

That leaves Tadeu. Raoni doesn't ask for the list. He asks: "which three of your alterations would the company miss on the first day?". Tadeu answers without opening the file. The following week he brings all 212, already with a new column: *who uses it*. In 74 of them, the column was empty.

::: exercicio Swap the fear for three facts
A colleague is about to send this message to 60 people at the Sobral factory: "If you don't test by Friday, SAP will cancel our contract". What is known: the release left mainstream maintenance ten days ago; the contract asks the company to stay within it; the operator hasn't answered yet. Write the message you would send instead, in five sentences at most.
:::
::: solucao
One possible version: "Our version of the system passed its maintenance date on 31 December. The contract asks us to upgrade, and we are agreeing the date with the operator. To set it, I need to know whether your screens work in the new version. It takes 40 minutes per person, by Friday, between 2 pm and 4 pm, with someone beside you. If Friday is impossible on your shift, reply with another time by Wednesday."

**Marking, from 0 to 5.** It doesn't state a cancellation, because nobody knows (2). It gives the true reason with a date (1). It says how long it takes and offers a way out to those who can't (1). It asks for one clear action (1). Take off a point if the message blames someone for the missed date.
:::

**One step up.** A principal notices that the red slide existed only because the truth, told in 2024, opened no space in anyone's diary. A director asks the question that hurts: *what did I do with the last warning that arrived in a calm voice?* If only fright gets a hearing, the company has taught everyone to frighten.

## Who wasn't in the room when the edition was chosen
Go back to Petrolco, the company in Cadili and Whitley's study. Of the three teams in accounting, one keyed in and processed: the one that would use the system most. It was hardly heard. Someone on that team told the researchers that all they knew was that SAP would be implemented, and that the people on the project never gave a thought to what they did [@cadili2005, p. 179].

The project manager had a point too: it is hard to decide while you are trying to bring everyone up to speed [@cadili2005, p. 180]. Both sentences are true at the same time.

The detail that changes the reading appears in the appendix. One of the hosting options carried the possibility that that team's work **would be taken elsewhere** [@cadili2005, p. 189]. The authors record it as a likely impact. We did not find in the paper any statement that somebody had told the people.

So "choosing the edition is technical" was false for a concrete reason. Along with the calendar and the limit on change, the box contained somebody's job.

What does an architect do when she discovers that in the middle of the analysis? Keeping quiet is comfortable, and leaves a whole team without time to prepare. Telling people on her own in the corridor breaks trust and may spread something that hasn't even been decided. The middle road asks for courage: take a written line to the people in charge, *"this option may take away the work of the processing team; who tells them, and by when?"*, and ask for the answer to go into the same minutes as the choice. If the option is barred by contract or collective agreement, it is a matter for the legal team and for human resources.

**One step up.** People in charge often read "impact on people: to be assessed". A director hands the paper back with a question: *how many, who, and why did I find this out on page 189?*

## A real case: the date that wasn't set in stone
Australia's Department of Defence began to replace hundreds of applications with a single S/4HANA. The national audit office examined the first stage, budgeted at 364 million Australian dollars [@anao2021, paragraphs 3 and 4].

Even the reviewers called the schedule "aggressive". The stated reason was an old logistics system that was believed **not to be fully supportable beyond late 2020** [@anao2021, paragraph 2.19]. An independent review in 2018 found serious problems and warned that the programme was being shaped by the haste to replace one single piece [@anao2021, paragraph 2.20].

In 2019, with the leaders and the integrator at the table, they looked for options. They found a way to support the old system for longer. The first operation moved from the end of 2020 to mid-2022, and later to the end of 2022. The delay had a price too: keeping the old one would cost about 11.6 million a year [@anao2021, paragraphs 2.22 and 2.23].

**The date that organised the whole programme was a belief, and it was tested only after the plan had grown up around it.** The report doesn't say that anyone lied, or that the replacement was unnecessary. On the whole, it judged the administration of the stage largely effective.

Another finding in the same report speaks to Nara and Raoni. The integrator took part in the board that decided on changes to its own contract, and the audit called this an actual conflict of interest [@anao2021, paragraph 29]. Whoever sells the solution can, and should, tell you the deadline. **Checking the deadline is work for your own side.**

The lesson for the card is one more column beside each date: *who said it, in which document, and what would happen the next day*.

## Who gains from more versions?
There is a suspicion that comes up over coffee and rarely in the minutes: the supplier releases versions because it lives off them. Economics has taken the suspicion seriously.

Glenn Ellison and Drew Fudenberg showed two reasons why a software monopolist may release **more upgrades than would be good for society**. It happens when the new version reads the old one and the old one doesn't read the new. Those who upgrade impoverish the network of those who stayed [@ellison2000]. Jiří Střelický and Krešimir Žigić studied the upgrade price, that discount for people who already have the previous version. In their model, the discount **doesn't lower the price for any group** of users [@strelicky2013, p. 46].

These are mathematical models, with a single supplier and customers with no alternative, and we read Ellison and Fudenberg's only in the abstract. Neither deals with a cloud subscription, where the new version is included in the price. They support a modest sentence: *the supplier's interest in the rhythm exists and may differ from yours*. They don't support the claim that the August version is useless.

There are numbers on the other side too. In the 2026 survey of the German-speaking user association, nearly half of those still investing in ECC plan to switch by the end of 2030, already paying for extended maintenance, and 37% by the end of 2027. The association's chairman puts the delay down to complexity, a shortage of people and tight budgets [@dsag2026]. Being late isn't being stubborn.

## An upgrade is a project, even when it is called "technical"
One expensive mistake lives in the adjective. "It's a **technical** upgrade" tends to mean "we don't need you".

Onivaldo Valentim followed the move from R/3 to ECC 6.0 in a Brazilian drinks company. The project went well. Even so, the company spent **a week** without talking to one of its legacy systems, which had to change its own database before it worked again [@valentim2010, p. 86]. The author's conclusion: the difficulties of upgrading are the same as those of implementing, or equivalent [@valentim2010, p. 94].

His most revealing table compares those who sponsor with those who use. For the sponsors, change in the business processes earned a mark of 8.3 for importance. For the key users, **6.1**, the lowest of the seven. It was the item on which the groups differed most [@valentim2010, p. 83]. One possible reading, which is this lesson's: those who decided saw a transformation, and those who worked saw the same screens with the buttons moved. It is a single company, and the author warns that he doesn't generalise.

Christian Barth and Stefan Koch interviewed executives, consultants and managers of recent upgrade projects. They listed 14 success factors, with many similarities to implementation and some differences; among the most important are the make-up of the team and having several environments [@barth2019]. Khoo and Robey, in another study, looked at the decision to upgrade SAP and Windows in a large company. It came out of the meeting between business need, risk policy, dependence on the supplier and **the people available**, which can put everything off [@khoo2007].

All three pieces of work keep coming back to people. The card in the short part has a line for the owner. It also needs a line for her hours.

## When the card gets in the way
**When it becomes a catalogue.** One card per system, with 60 fields, in a tool nobody opens. The six facts in this lesson fit on a postcard. More fields need a question that somebody really asks.

**When it becomes a weapon.** Sobral's card showed an expired release. If the first question is "whose fault is it?", the next card will arrive filled in with optimism.

**When it freezes.** Every deadline here was read at the end of December 2026. The supplier changed the rhythm in 2022 and added conditions in 2026. A card without a **reading date** is a well-formatted rumour.

**When it gives a false sense of choice.** Knowing that Sobral is out of date doesn't create people to upgrade it. The card opens the conversation about money and holidays. Who has that conversation with the board is another story, told in [aula:capacidade].

# agora
## For Monday: one card per system
Set aside an hour. Bring in the people who run it, who pay for it and who use it. Take one card per system, and not a spreadsheet.

1. **Ten minutes.** Write down what people say, in their own words. "We signed for RISE." "The screen changes in August." These are clues.
2. **Fifteen minutes.** Fill in the six facts: product, edition, release, who installs, next date, end of maintenance. For ECC, add the package and the database. Where you don't know, write **ask**. Where it doesn't exist, write **not applicable**.
3. **Fifteen minutes.** Beside each fact, the proof: a system screen, a page of the contract, a supplier's document. And the date on which someone read it.
4. **Ten minutes.** Look for a contradiction between two filled fields. An upgrade after the expiry date? A cloud system that "the company" installs?
5. **Ten minutes.** Write down two people: who checks the test, and who else depends on this environment. Add up each one's days.

One of Jurema's cards, after the conversation:

| Fact | Chile | Proof |
|---|---|---|
| Product | S/4HANA | system screen, read on 11 January 2027 |
| Edition | public; in the contract, GROW | proposal, page 3 |
| Release | 2608; the next is 2702 | calendar received |
| Who installs | SAP | contract |
| Next date | test in February; production three weeks later | calendar received |
| End of maintenance | not applicable: each release is replaced by the next | SAP's material |
| Who checks | Marisol and one person from head office, 5 and 3 days | agreed in the minutes |
| Who else depends on it | the online shop reads the deliveries | **ask** for the volume |

## Five questions in writing for the seller
The best time to learn the rhythm is before signing. In writing, because a spoken answer changes with the person. Raoni sent this to Sobral's operator:

*"Good morning. To complete the card for our system I need five answers, and I accept 'I don't know' with a date. (1) What are the technical name and the release of what is installed today? (2) Until what day does that release get corrections for serious errors, and in which clause or document is that written? (3) Do we use any function whose right of use is limited in time? (4) To set the next version, how many days' notice do I need to give, and who else shares the calendar with me? (5) What happens, in concrete terms, on the day after it expires? If the rule is on one of your web pages, please send me the version as a file: the page may change."*

Notice three choices. The first question is humble, because someone who doesn't know the name of their own system has to tell somebody. The fifth asks for a consequence, and not a date. And the last sentence turns an address into proof, which is what the court of accounts asked for in another way.

Whoever receives this text gains too. The person at the operator now has something to take to their own manager in order to get the answer.

## Exercises
Companies, people and figures are fictional. Write before you open the solution.

::: exercicio 1. Basic: which column does it go in?
Put each term in the right column: sales package, brand, technical product, release or operation. (a) RISE with SAP; (b) S/4HANA Cloud Public Edition; (c) 2708; (d) SAP Cloud ERP; (e) "the server is in Osasco"; (f) enhancement package 7.
:::
::: solucao
(a) sales package. (b) technical product, with the edition already in it. (c) release: August 2027, in the public edition. (d) brand, and an ambiguous one: on its own, it may cover the public and the private. (e) operation. (f) release, in the world of ECC 6.0.

If you put (d) under technical product, go back to the table of names. On the diagram, that word would leave the reader not knowing who sets the date.
:::

::: exercicio 2. Basic: which card goes to the top of the pile?
It is 10 January 2027. There are four systems: an S/4HANA 2022 of the company's own; an S/4HANA 2023 in the private edition; an ECC 6.0 with package 5; a public S/4HANA, release 2608. Order them by how urgent the conversation about maintenance is, and say what is still to be asked.
:::
::: solucao
**First, the ECC with package 5.** Its mainstream maintenance stopped at the end of 2025. You still need to know the database underneath, because that decides whether conversion will still be possible after 2030.

**Second, the S/4HANA 2022.** Five years: the end of 2027. It is the company's own, so nobody will force the matter. You still need to know whether it uses a compatibility function, whose right of use has a separate deadline.

**Third, the public one.** It has no end of maintenance to watch, and it does have a **test in February**. If the question were "what needs work next month?", it would come first.

**Fourth, the private 2023**, until the end of 2030.

The order changes with the question. A single list of urgency hides that.
:::

::: exercicio 3. Intermediate: your own rhythm
A company measures three upgrades and estimates $F = 10$ fixed days, $a = 1$ and $k = 2$, with $T$ in half-years. (a) What is the best interval? (b) What does it cost per year, compared with upgrading every half-year and every four years? (c) An automated test cuts $F$ to 2.5. What changes, and what does the company lose if it doesn't change the calendar?
:::
::: solucao
(a) $T^{*} = \sqrt{10/1} = 3.16$ half-years, close to a year and seven months.

(b) The cost per year is $2(F + aT^2)/T$. At the best interval, $2 \times 20 / 3.16 = 12.6$ days. With $T = 1$, 22 days. With $T = 8$, $2 \times 74/8 = 18.5$ days.

(c) $T^{*} = \sqrt{2.5} = 1.58$ half-years, half of what it was. The cost at the new point is $2 \times 5/1.58 = 6.3$ days a year. If the company keeps the old calendar, it pays $2 \times (2.5 + 10)/3.16 = 7.9$. It has already gained almost five days a year and leaves another day and a half on the table.

The threat to the sum: three measurements are not enough to trust $k$. With data like that, present the range and not the decimal places.
:::

::: exercicio 4. Intermediate, spoken: the director asks "are we up to date?"
You have 40 seconds in the lift. Head office is on ECC with package 8. Sobral is on S/4HANA 2021, private edition, expired ten days ago. Chile is up to date. Record your answer. Then listen to it and check.
:::
::: solucao
One possible version: "In two out of three, yes. Chile is up to date, and head office has maintenance until the end of this year. Sobral passed its date on 31 December: it still works, and a serious fault may go unmended. I'm speaking to the operator today. By Friday I'll bring you the possible date and what it costs. I need one thing from you: that nobody schedules an opening in Sobral before then."

**Marking, from 0 to 5.** Answers yes or no in the first sentence (1). Tells the bad news without drama and without hiding it (1). Says what may happen in the language of someone who runs a business (1). Promises a date of your own (1). Asks for a decision that only she can take (1). Take off a point for explaining the difference between the editions in the lift.
:::

::: exercicio 5. Advanced: three questions are the minimum
There are five possible arrangements: ECC on site, ECC in a private cloud, S/4HANA on site, private S/4HANA and public S/4HANA. (a) Prove that two yes-or-no questions cannot identify any one of them for certain. (b) Give a sequence of three that does. (c) Which sequence would you use with someone from finance?
:::
::: solucao
(a) Two yes-or-no questions have four combinations of answers at most. With five arrangements, at least two fall into the same combination. Whoever hears the two answers doesn't know which of the two it is.

(b) "Is it ECC?" If yes, "is it in the cloud?" settles it. If not, "is it in the cloud?" separates S/4HANA on site; and, for the two that remain, "does SAP choose the day of the new version?". In the worst case, three.

(c) Someone from finance doesn't see a release or a server. They see paper: "what does the last invoice say?", "is it a licence you bought or a monthly subscription?", "who signs the amendment when the version changes?". These are open questions, which can be worth more than one bit. The proof in (a) holds for yes or no. **Choose the question by what the person is able to see.**
:::

::: exercicio 6. Advanced: maintained and without the right
A company runs its own S/4HANA 2023 and discovers that it still uses a function brought from ECC in a compatibility pack. It is January 2027. According to the presentation you read, the right to use most of those functions in an own installation ran until 31 May 2026. The team replies: "the release is maintained until 2030, so it's all fine". Write the answer, with what you know, what you don't know and who needs to come in.
:::
::: solucao
**I know:** maintenance of the release and the right to use a function are different deadlines. The document says that in the second case it is the use that expires, and not only the mending.

**I don't know:** whether this function is among the exceptions, such as transport, customer service and process manufacturing, which have a longer deadline under conditions; whether the company negotiated another date; whether the use is real or only a screen that someone opened. The document itself points to a report for checking the use.

**Who comes in:** the people who run it, to carry out the check; the contracts team and the legal team, to say what was signed; the owner of the process, because the function may be the way goods get dispatched every day.

**What not to write:** "we're in breach". A supplier's presentation gives the general rule, and it is the contract that counts for your company. An answer that accuses before it checks shuts the mouth of whoever has the information.
:::

::: exercicio 7. Advanced, written: the question Tadeu almost didn't ask
After the meeting, Tadeu sends Raoni a message: "I saw that the new factory is going to the public one and that you don't touch the program there. So I can plan: what is left for me?". Raoni doesn't decide Tadeu's future and doesn't know the board's plans. He believes Tadeu's knowledge will be badly needed for two years, and doesn't know about afterwards. Write the reply in six sentences or so, and say what Raoni should do besides replying.
:::
::: solucao
One possible version: "Thank you for asking me straight out. I don't decide that, and I've heard nothing about your job, good or bad. What I can see: for the next two years head office stays on ECC, and you're the only person who knows why each alteration exists. After that, I don't know. On the public one somebody has to know the processes and design extensions, and that can be learnt; would you like me to ask for you to join the Chile project? I'll take your question to Lívia, who can answer it, with your name if you'll let me."

Besides replying, Raoni has to **take the question to whoever decides** and come back with an answer or with a date. And he has to look at his own plan: if the transition depends on Tadeu for two years, that is a written risk, with a second person learning, and not a favour.

**Marking, from 0 to 5.** Doesn't promise what he can't (2). Says what he knows and what he doesn't, without empty comfort (1). Offers one concrete step (1). Passes it to whoever decides and asks permission to use the name (1). Take off two points for answering only "don't worry".

**One step up.** A director knows that the conversation about the job begins on the day the diagram goes up on the wall, and not on the day she schedules it. If the design retires a system, the page about what happens to the people who look after it comes out the same week.
:::

## A qualifying question: buying Umbu Spinning
Jurema is going to buy Umbu Spinning. The visit lasts one day. You come back with these notes:

- The IT manager says: "We're in the cloud, everything's up to date".
- The commercial proposal, from 2024, says "SAP Cloud ERP Private".
- An invoice from 2025 charges for "extended maintenance".
- One user's screen shows a menu that Tadeu recognises as ECC.
- The head of production says that "nothing changes in August, here it's September, when the spinning stops".
- The main contract is with the law firm and arrives in ten days. The board wants the opinion in five.

Write, on one page at most: which systems Umbu may have; which statement you already rule out; what goes into the five-day opinion; and what changes in the price or the timetable of the purchase under each hypothesis.

::: solucao
**There is no single answer.** Two readings can be defended. *Hypothesis A:* there is one system, ECC in a private cloud; the 2024 proposal was made and not carried out, or the name covers a journey still under way. *Hypothesis B:* there are two, with private S/4HANA being implemented and ECC still in use in production. The invoice for extended maintenance weighs in favour of there being an ECC, and it may also refer to an old release of S/4HANA, because SAP offered extended maintenance for some of those until 2025.

**What can already be ruled out:** "everything's up to date", in the sense of a system on a current release. Whoever pays for extended maintenance is past the mainstream kind. And the public edition: the September stop is set by the factory, and not by SAP.

**The five-day opinion** carries both hypotheses, with the clue for each, and three direct requests that don't depend on the contract: an image of the version screen, the name of the database and the list of people who receive the operator's notices. It also says what the opinion does **not** cover.

**In the deal:** under A, the buyer inherits a change of system with a date; the price or a reserve has to reflect that. Under B, it inherits a project halfway through, with two costs at the same time and a tired team. In both, it is worth making completion conditional on reading the contract.

**Criteria, from 0 to 10.** Keeps more than one hypothesis alive, with a clue for each (3). Rules things out with a reason, and only what can be ruled out (2). Makes requests that can be answered in a day (2). Ties each hypothesis to price, timetable or condition (2). Treats the manager as someone who described his world, and not as someone who lied (1). Take off two points for choosing one hypothesis and presenting it as fact.
:::

## A research project that fits into a semester
**Question.** Does the effort of upgrading a business system grow more than in proportion to the time since the last upgrade?

**Method.** Gather records of 20 to 30 upgrades in different companies. For each one, note the half-years since the previous one, the working days by area, the number of alterations of the company's own and the edition. Fit $\ln(\text{days} - F)$ against $\ln T$; the slope estimates $k$. Interview three companies whose result strayed from the curve.

**Data.** Project sheets and tickets. Ask for the numbers, and not for people's names.

**Threats.** Companies that put it off for long may have had a more complicated system from the start, and the delay would be a symptom and not a cause. Declared days tend to forget the work of the people who use the system. And companies that gave up on the upgrade won't be in the sample.

**Why it is worth it.** This lesson's whole model depends on a number that nobody has shown us.

# lembrar
## What is firm and what is a bet
**Documented by the supplier**, read in December 2026: the three ways to have S/4HANA and the rhythm of each; five years of maintenance up to release 2022 and seven from 2023 on; ECC's dates by package; the difference between maintenance and the right to use. A supplier's document tells you the rule. It doesn't tell you how the rule works in your company.

**Proved here:** six labels are the fewest that cover every pair; total exposure doesn't depend on frequency, if the changes are independent; there is a single best rhythm when $k > 1$; two questions don't identify five arrangements.

**Measured in studies, with limits:** published interfaces break too, with 28% of the changes in Java libraries; one Brazilian company found the same difficulties in an upgrade as in an implementation; a frame of threat motivated users in one case.

**This lesson's reading:** the edition seen as a residual right of control; the reason for the wrong guess about the "old" one; the advice not to use fright.

**How far we read.** Of the 26 works in this lesson, five were read only in the abstract: the three by Khoo and colleagues, the one by Barth and Koch and the one by Ellison and Fudenberg. The others were read in full or in part; the list of sources says which pages.

## What is in dispute today
**Is a compulsory upgrade care or imposition?** Those who defend the public edition point out that an outdated system gathers flaws and that few people upgrade of their own accord. Those who resist point out that the date falls in somebody's busy season. Both are right about different facts. The decision changes with your $k$, the size of your team and the price of stopping.

**Can the supplier be the only source about its own deadline?** Nearly everything known about dates comes from it. The user association publishes research of its own and negotiates, and a court of accounts has questioned clauses and charges. These are partial counterweights. An architect who reads only the seller's material knows half the table.

**Technical name or market name?** Some people find it pedantic to correct "SAP Cloud ERP" on a diagram. The argument in favour is practical: the same name covers two owners of the calendar. So is the argument against: the board bought that name, and a drawing that doesn't mention it seems to be about something else. Write both, the technical one in the box and the commercial one in the legend.

## Open questions, and how to investigate
**What does a public edition upgrade really cost the people who use it?** We found no independent measurement. A work diary in five companies, over two cycles, would already teach a lot. The threat: people who agree to be observed tend to be the organised ones.

**Does fright wear out?** Khoo and colleagues looked at one upgrade. You would need to follow the same organisation through three or four, counting how many times the announced deadline moved and how many people turned up to the next test.

**Does perceived flexibility come from the contract or from the neighbourhood?** Cadili and Whitley raised the question with one case. A study comparing companies on the same edition, with different numbers of dependants, could pull the two apart.

## What would make this lesson change
A new announcement of deadlines would change the figures, and the card with a reading date exists for that. A serious measurement of $k$ close to 1 would prove Tadeu right, and the advice would become to save up more. And a study showing that the frame of threat charges no price later would weaken Raoni's choice.

## Five questions to take with you
1. What is the technical name, and in which document is it?
2. Who decides the day of the next version, and who checks it?
3. Until when can **this release** be mended, and until when may I **use** each function?
4. Who said that date, and what happens the day after it?
5. Whose are the testing days, and in which month do they fall?

Go back to the hammock. Before you buy the hook, ask whose wall it is.
