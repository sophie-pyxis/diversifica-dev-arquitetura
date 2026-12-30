# ideia
## What has to be independent is the release
The most cited definition fits on one line: a style in which independently deliverable interface applications are composed into a greater whole [@jackson2019]. The word that carries the weight is *deliverable*. Dividing code into folders, or into repositories, does not create a micro-frontend.

::: definicao Micro-frontend, as this lesson uses the term
A piece of the interface that meets three conditions at once:

1. **Owner.** One team answers for it, from the request through to operation.
2. **Release.** That team publishes a new version without the others rebuilding or republishing anything.
3. **Composition.** The piece meets the others at the moment the page is assembled, and not before.
:::

The third condition rules out a very common arrangement: publishing each piece as a package and letting the shell join them all at build time. The result is lean, because the tool removes repeated copies. But changing a comma in one piece means rebuilding and publishing the whole set. Jackson advises firmly against this route, because it puts back into the release the coupling that was taken out of the code [@jackson2019]. Silva, Rodrigues and Conte make the same reservation when they discuss assembly on the server, which may already happen at build time: joining pieces as packages is the simplest route and fails to deliver independent release [@silva2025, p. 3].

That gives a test with a single question. **If the library team fixes an error today at 3 pm, who else has to act for the fix to reach the screen?** If the answer is "nobody", the split exists. If it is "we raise a request with the shell", you have a package under another name.

## Authors agree on the sentence and disagree on the size of the piece
| Source | What it calls a micro-frontend | What that changes |
|---|---|---|
| Jackson, 2019 | usually one piece per page, with a container application around it [@jackson2019] | one team per screen; little talk between pieces |
| Peltonen, Mezzalira and Taibi, 2021 | two possible cuts: several pieces on the same screen, or one at a time [@peltonen2021, p. 9-10] | the choice of cut comes before the tool |
| Kojo and others, 2025 | it also counts when the whole page belongs to a single piece [@kojo2025, p. 11] | half the people in the company itself did not recognise the style |
| Männistö and others, 2023 | components released together with the service that feeds them [@mannisto2023] | the motive was configuration per customer, and not separating teams |

The third row deserves attention. At a Brazilian online marketplace for handicrafts, the eight professionals linked to the interface answered a questionnaire after the change. **Half said that it was not a micro-frontend** [@kojo2025, p. 11]. The authors suspect the usual definitions, which talk about composing the screen from several components, and there each page belonged to one whole piece. If even the people who built it disagree on the name, two companies that say "we use micro-frontends" may have done opposite things. Ask about the cut.

## A cut by page talks little; a cut by piece talks all the time
```svg alt="Above, three pages, each with the shell and one area. Below, a single page with the shell and all three areas" legenda="The purple frame is the shell. Above, the person downloads one area at a time. Below, they download all three, and the styles and faults of one can reach the others."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">cut by page</text><rect x="16" y="40" width="116" height="92" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="24" y="66" width="100" height="58" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="74" y="58" font-size="15" text-anchor="middle" fill="#c9d5e2">shell</text><text x="74" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Enrolment</text><rect x="142" y="40" width="116" height="92" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="150" y="66" width="100" height="58" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="58" font-size="15" text-anchor="middle" fill="#c9d5e2">shell</text><text x="200" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Library</text><rect x="268" y="40" width="116" height="92" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="276" y="66" width="100" height="58" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="326" y="58" font-size="15" text-anchor="middle" fill="#c9d5e2">shell</text><text x="326" y="100" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Grants</text><path d="M124 140C130 156 146 156 152 140" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M250 140C256 156 272 156 278 140" fill="none" stroke="#facc15" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M124 140C130 156 146 156 152 140"/></circle><text x="200" y="176" font-size="15" text-anchor="middle" fill="#facc15">changing team means changing page</text><text x="16" y="212" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">cut by piece</text><rect x="16" y="226" width="368" height="118" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="246" font-size="15" text-anchor="middle" fill="#c9d5e2">shell</text><rect x="26" y="256" width="170" height="78" rx="7" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="111" y="300" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Enrolment</text><rect x="206" y="256" width="168" height="34" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="290" y="279" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Library</text><rect x="206" y="300" width="168" height="34" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="290" y="323" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Grants</text><text x="200" y="368" font-size="15" text-anchor="middle" fill="#facc15">three teams on the same screen</text></svg>
```

In the **vertical cut**, each team owns whole screens. A person changes team when they change page. In the **horizontal cut**, several teams share the same screen, and they have to coordinate what appears there [@peltonen2021, p. 10].

The difference shows up in four accounts that return throughout the lesson.

| Account | Cut by page | Cut by piece |
|---|---|---|
| copies downloaded at once | one area per visit | every area on the screen |
| talk between pieces | through the page address | through events, in the browser |
| styles that may collide | the shell's and one piece's | everybody's |
| screen broken by one piece | that page | part of a page, if there is a plan for it |

The university in the lesson has all three areas on the same home page, a cut by piece. If each area were a page, much of the 710 KB problem would vanish from the first visit. Keep that idea: **before buying a tool to share packages, see whether a cut by page solves it.**

## Four places where the page can be assembled
The shell in the lesson runs in the browser. There are other places, and each one changes who pays and who has to agree.

| Where it is joined | How | What it gains | What it charges |
|---|---|---|---|
| at build time | packages merged into one file | no repeated copy | everybody publishes together |
| at the origin server | the server fetches fragments of HTML and returns the finished page | the person receives content on the first request | the server waits for the fragments and has to bear the load |
| in the delivery network | marks in the HTML are replaced close to the person | fragments are stored near those who use them | each supplier implements it in its own way |
| in the browser | the shell loads programs from each team | pieces can be swapped without reloading the page | bytes, collisions and faults reach the device |

Peltonen, Mezzalira and Taibi describe the last three and record the complaint in the third row: the markup language is not implemented in the same way by every supplier [@peltonen2021, p. 11-13]. The first row is in the table because many teams adopt it and are surprised later.

The four can live together. A news page may come from the server, and the basket from the browser. What does not help is choosing by what the fashionable tool does best.

## The idea is older than the name
The name appeared in 2016, in a consultancy's technology bulletin [@jackson2019]. The practice goes further back, and knowing its predecessors helps to tell what is new from what is a label.

**2001.** Suppliers of delivery networks and servers sent the W3C the ESI language, for assembling pages from pieces stored in different places. The document itself warns that it is a note for discussion, without W3C endorsement [@esi2001]. The motive was to relieve the origin server. Teams do not appear in the justification.

**2007.** Daniel and colleagues compared ways of integrating applications at the presentation layer. Their opening remark is still current: there was plenty of research on integrating data and applications, and little on integrating screens [@daniel2007].

**2010.** Facebook described BigPipe: the page is split into pieces, called *pagelets*, which the server sends as they become ready. Without that, one slow query held up all the others [@jiang2010]. Once more, the reason is speed.

**2015.** A European fashion retailer, Zalando, wanted to leave a single system and created an architecture of fragments with different owners [@zalando2021]. Here the reason changes: autonomy for many teams. What happened next is in "Break it on purpose".

The sequence shows that **two different forces lead to the same technique**. One wants the page faster. The other wants the team freer. They sometimes pull in opposite directions, and the case of Edna on the bus is that conflict in miniature.

## What you buy is a decision that needs no meeting
Swap the technical question for another one for a moment: **which decisions does a team start making alone?** A screen has two kinds of decision, and the cut frees only one of them.

| Decision | Who keeps it | Why |
|---|---|---|
| order of the fields in the grants form | the area | nobody else is affected |
| day the call for grants is published | the area | it is the motive for the split |
| colour and name of the "Renew" button | everyone together | the person crosses all three areas |
| moving to a new version of the visual library | everyone together, with a deadline | the weight falls on the same page |
| where the person signs in and out of the portal | the shell | an error there closes everything |

Conway wrote that the design of a system is limited by the communication among those who make it, and [aula:conway] shows what is known about that. One consequence fits here. If the three teams already decide almost everything together, splitting the screen does not change the conversation and adds a contract to it. If they already work apart and bump into each other at release time, the split makes official what exists. To name the kind of relationship between the shell and the areas, use [aula:interacao].

## In a store app, the second condition weakens
The field study cited further on deals with a **mobile app** of more than 40 pieces [@silva2026]. That calls for care with the name. On the web, publishing a piece means replacing a file on the server, and the person receives it on the next visit. In an installed app, the program on the device came from a single build. If the pieces were joined there, each team has its own code and ownership, and the date of arrival to the public is the same for all.

There are arrangements in between: web screens opened inside the app, or programs downloaded after installation, within what each store's rules allow. Read those rules before you design. The point for the decision is this: **in an installed app, ask how far independent release goes.** If it stops at the build, the gains are those of modules with owners, which are good, and the argument about the release queue no longer holds. The 3 pm test answers again: does the fix reach those who have already installed the app today?

## Four neighbours that are not the same thing
- **Code splitting.** The tool cuts one program into files that arrive when they are needed. It is one program, with one release. It solves bytes and does not solve waiting between teams.
- **Modules in one repository.** The boundaries exist in the code, with an owner and a checked rule, as in [aula:modular]. There is one release. Many companies stop here, and rightly so.
- **Component library.** Buttons and fields that look alike for everyone. It often comes with micro-frontends and divides nothing on its own.
- **BFF.** A server made for one experience, the subject of [aula:bff13]. It sits behind the screen. An interface piece may have its own, or may not.

The most cited sibling is the microservice. The analogy helps up to a point, and that point is the person's device. Two services can live on different machines, with their own memory and processor. Two pieces of a screen share the same tab, the same processor, the same style sheet and the same patience. The price of separating servers is in [aula:micro].

# imagine
## The market is right about ownership and hides three things
The picture gets the essential right: the structure is shared, the stall belongs to those who work in it, and opening does not depend on the neighbour. It is also right about the repeated generator, which is the package downloaded three times.

**It hides who carries the weight.** At the market, the extra generator stays in the stall, and the trader pays for the fuel. On the page, the generator goes into the shopper's rucksack. The team that repeats the package feels nothing. That shift is the economic centre of the lesson.

**It hides how thin the walls are.** A badly written sign does not change the lettering on the sign next door. A style rule does, and a faulty program can freeze the whole tab. The stalls on a screen share more than the awning.

**And it suggests that every market needs stalls.** A family that sells cheese and bread sets up one table. If one team looks after everything, the partition only gets in the way.

# preveja
## The sum is visible; the mistake is about who sees it
People who get the 710 KB wrong have usually added each package once. It is a reasonable guess, because inside a single program the tool does that by itself. Repetition is born in the space **between** programs, where no team's tool looks.

Four other guesses turn up in meetings. All of them have some answer in a study, even though the studies are small.

**"With smaller pieces, newcomers learn faster."** In part. At the handicraft marketplace, hiring and settling in new people was among the most harmed aspects, alongside testing. Learning one piece became more gradual, and understanding the whole became harder [@kojo2025, p. 10]. In another Brazilian study, participants partly agreed that it helps and pointed to the difficulty of setting up the environment [@antunes2024, p. 7].

**"Independent teams talk less."** It depends on the change. In the same study, some people said that independence may **increase** coordination when a change crosses pieces [@antunes2024, p. 8].

**"The repeated package is already stored in the browser, from another site."** Not any more. Since version 86, Chrome stores files separately for each site, to stop a page from finding out where the person has been. A file downloaded on one site is downloaded again on the next [@chrome2020]. Between pieces of the **same** site, reuse is still possible, if the file's address is identical. Three teams that each wrap the same package inside their own file produce three addresses.

**"Splitting will make the page faster."** It may, and for the wrong reason. If the comparison is with a page that loaded everything at once, the gain comes from loading less, which a single interface can also do. The eight participants in the PUC-Rio study did not think that the style, in itself, improves the first load. They pointed to repeated dependencies [@antunes2024, p. 7]. The next section does that sum.

# rodar
## What Edna downloads depends on how many areas she visits
Go back to the numbers on the sheet and suppose, now, that each area is a page. Edna opens the library, then enrolment, then grants. Three arrangements compete.

- **Single bundle**: the first page brings all three areas and both shared packages.
- **Loose pieces**: each area brings everything it uses, with its own copies.
- **Pieces with a shared bundle**: each area brings what is its own, and what is shared arrives once.

```svg alt="Bars of the total downloaded after each area. Single bundle: 370 for all three. Loose pieces: 190, 470 and 710. Pieces with a shared bundle: 190, 330 and 370" legenda="Running total in KB, using the sheet's made-up sizes. In each trio, the order is that of the key. Loose pieces beat the single bundle on the first area and lose from the second onwards."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><path d="M44 210H388" stroke="#94a3b8" stroke-width="2"/><rect x="52" y="121.2" width="30" height="88.8" rx="3" fill="#94a3b8" opacity=".85"/><text x="67" y="115.2" font-size="15" text-anchor="middle" fill="#94a3b8">370</text><rect x="86" y="164.4" width="30" height="45.6" rx="3" fill="#fb8b8b" opacity=".85"/><text x="101" y="158.4" font-size="15" text-anchor="middle" fill="#fb8b8b">190</text><rect x="120" y="164.4" width="30" height="45.6" rx="3" fill="#34d399" opacity=".85"/><text x="135" y="158.4" font-size="15" text-anchor="middle" fill="#34d399">190</text><text x="101" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">library</text><rect x="166" y="121.2" width="30" height="88.8" rx="3" fill="#94a3b8" opacity=".85"/><text x="181" y="115.2" font-size="15" text-anchor="middle" fill="#94a3b8">370</text><rect x="200" y="97.2" width="30" height="112.8" rx="3" fill="#fb8b8b" opacity=".85"/><text x="215" y="91.2" font-size="15" text-anchor="middle" fill="#fb8b8b">470</text><rect x="234" y="130.8" width="30" height="79.2" rx="3" fill="#34d399" opacity=".85"/><text x="249" y="124.80000000000001" font-size="15" text-anchor="middle" fill="#34d399">330</text><text x="215" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">+ enrolment</text><rect x="280" y="121.2" width="30" height="88.8" rx="3" fill="#94a3b8" opacity=".85"/><text x="295" y="115.2" font-size="15" text-anchor="middle" fill="#94a3b8">370</text><rect x="314" y="39.6" width="30" height="170.4" rx="3" fill="#fb8b8b" opacity=".85"/><text x="329" y="33.599999999999994" font-size="15" text-anchor="middle" fill="#fb8b8b">710</text><rect x="348" y="121.2" width="30" height="88.8" rx="3" fill="#34d399" opacity=".85"/><text x="363" y="115.2" font-size="15" text-anchor="middle" fill="#34d399">370</text><text x="329" y="230" font-size="15" text-anchor="middle" fill="#e6edf3">+ grants</text><rect x="96" y="246" width="14" height="14" rx="3" fill="#94a3b8"/><text x="118" y="258" font-size="15" text-anchor="start" fill="#e6edf3">single bundle</text><rect x="96" y="268" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="118" y="280" font-size="15" text-anchor="start" fill="#e6edf3">loose pieces</text><rect x="96" y="290" width="14" height="14" rx="3" fill="#34d399"/><text x="118" y="302" font-size="15" text-anchor="start" fill="#e6edf3">pieces, shared bundle</text></svg>
```

| Total downloaded, in KB | library | + enrolment | + grants |
|---|---|---|---|
| single bundle | 370 | 370 | 370 |
| loose pieces | 190 | 470 | 710 |
| pieces with a shared bundle | 190 | 330 | 370 |

Someone who opens one area and leaves **gains** from loose pieces: 190 against 370. Someone who visits two already loses. Jackson describes this effect in words: building each page separately works as a form of code splitting, the first load may improve and later navigation may get worse [@jackson2019].

The third row settles the discussion. It is never worse than the other two in this sum, and it can be had **without micro-frontends**, with a single interface that splits its code by page. So bytes are no argument in favour of micro-frontends. At best, they stop being an argument against.

A 2021 study illustrates the confusion. An application built with micro-frontends scored 99 in a measuring tool, against 86 for the single version. The abstract itself credits the improvement to loading the pieces on demand and warns that shared libraries still have to be dealt with [@wanjala2021]. They are two simple applications, and the style was not the only thing that varied.

## The repeated copy has an owner, and they are not in the meeting
Economists give the name **externality** to the cost that a decision throws on people who took no part in it. The repeated package is a clean case. The team saves hours of coordination, and the public pays in waiting and in data.

You can put both sides on the same sheet. The inputs are made up: 60 thousand visits a month, a connection that delivers 1.5 megabits per second and 24 hours of work a month to maintain the agreement among the three teams.

```python rodar
extra_kb = 340
megabits_per_second = 1.5
visits_per_month = 60_000
agreement_hours = 24

wait = extra_kb * 8 / 1000 / megabits_per_second
public_hours = wait * visits_per_month / 3600
gb = extra_kb * visits_per_month / 1e6

print(f"each visit waits {wait:.1f} s longer")
print(f"the public waits {public_hours:.0f} h a month")
print(f"the public downloads {gb:.1f} GB of repeats")
print(f"the teams spend {agreement_hours} h on the agreement")
```

That is 30 hours of the public's time against 24 of the teams'. **Neither add nor subtract the two.** An hour of salary and an hour made up of 1.8-second waits are different things, and no formula decides for you how much one is worth against the other. The sum has another use: it makes visible the side that nobody represents. Whoever decides now writes "we accept 30 hours of public waiting to save 24 of ours", and that sentence can be challenged.

Change the values. With 6 thousand visits, the public waits 3 hours, and perhaps the agreement is not worth it. With 600 thousand, it is 302. The decision changes sides without a single line of code changing.

The classic remedy for an externality is to bring the cost back to whoever decides. On the web, that has a practical form: a **weight limit per page, checked in the pipeline**, which rejects the release of anyone who goes over it. The university's 400 KB are that price. Without it, each team acts sensibly and the total comes out bad.

## A rule chooses the copy, and it does not look for the smallest total
To share a package between programs built on different days, something has to decide the version when the page is assembled. One widespread technique, called module federation, works like this: each piece declares the version it **brings** and the range of versions it **accepts**. On the page, each one receives the highest available version that fits its own range [@webpackmf].

It looks as if this rule avoids every useless copy. Here is a case in which it does not. Enrolment has already brought 20.1 and still accepts 19. The other two accept only 19.

```python rodar
brings = {
    "enrolment": (20, 1),
    "library": (19, 4),
    "grants": (19, 2),
}
accepts = {
    "enrolment": ((19, 0), (21, 0)),
    "library": ((19, 0), (20, 0)),
    "grants": ((19, 0), (20, 0)),
}


def suits(version, span):
    return span[0] <= version < span[1]


def tool_rule(brings, accepts):
    available = set(brings.values())
    return {area: max(v for v in available if suits(v, span)) for area, span in accepts.items()}


def smallest_set(brings, accepts):
    available, left = set(brings.values()), dict(accepts)
    chosen = []
    while left:
        tops = tool_rule(brings, left)
        v = min(tops.values())
        chosen.append(v)
        left = {a: f for a, f in left.items() if not suits(v, f)}
    return chosen


uses = tool_rule(brings, accepts)
for area, version in uses.items():
    print(area, "uses", version)
copies = set(uses.values())
print("the rule loads", len(copies) * 140, "KB")
minimum = smallest_set(brings, accepts)
print("the minimum would be", len(minimum) * 140, "KB:", minimum)
```

Enrolment took the newer version because it could. The library and grants could not. The result: two copies, 280 KB, when 19.4 suited all three. The rule has a good reason to be like that, because whoever declares the newer version has probably tested with it. The price is 140 KB per visit, and those who look after the page can avoid it: pin 19.4 until everyone accepts 20.

Notice the practical consequence. **Widening the accepted range does not reduce weight on its own.** Enrolment was flexible and two copies came out all the same. Someone has to look at the whole set.

## The repetition has been measured, and hardly anyone knew they had it
Lauinger and others examined more than 133 thousand websites looking for outdated libraries and stumbled on repetition. On the list of most visited sites, 4.2% of those using the jQuery library loaded the **same version** two or more times in the same document. Another 10.9% loaded **different versions** together [@lauinger2017, p. 11]. On one government site, a single page brought thirteen copies, twelve of them injected by the site's own programs [@lauinger2017, p. 11-12].

The study is from 2017 and deals with pages in general, without asking who used micro-frontends. Three things in it are useful here.

**The probable cause is the same.** The authors say they can only speculate, and they mention joining components built separately into one document [@lauinger2017, p. 12]. That describes a shell with pieces.

**The defect gives no warning.** Repetition does not necessarily break anything, so they suspect that many people do not know they have it. A measure that goes off only when something breaks will not find it.

**Two versions may compete for the same place.** jQuery registers itself in a variable shared by the whole page and, without special care, only the last copy loaded can be reached. When the copies arrive in an uncertain order, it may be hard to predict which version wins [@lauinger2017, p. 11]. It is the grey title again, this time in a program.

## How much of the change has to fit inside one area
The split gives time back only when the change lives **inside** one piece. When it crosses two, it costs more than before, because now there are two releases and a contract in between. The break-even point can be found with five numbers.

Let $m$ be the changes per month, $q$ the share of them that touch one area only, $s$ the hours of waiting that each of those saves, $k$ the extra hours of each change that crosses, and $F$ the monthly cost of keeping each of the $n$ pieces. The balance is

$$ qms - (1-q)mk - nF. $$

It is positive when

$$ q > \frac{k + nF/m}{s + k}. $$

With made-up numbers, $s = 6$ h, $k = 4$ h and $F = 10$ h:

| Pieces | Changes per month | Share that has to fit inside one area |
|---|---|---|
| 3 | 20 | 55% |
| 6 | 20 | 70% |
| 3 | 8 | 77.5% |
| 6 | 8 | 115%: it never pays |

The last row is the most useful. With many pieces and few changes, **not even a perfect split pays for itself**. And $q$ is a number you already have: read the last twenty changes and count how many touched one area only. If it was eleven, the cut into three pieces breaks even. If it was eight, change the cut before you change the technology.

The model is this lesson's and leaves things out. It does not count the bytes, which fall on someone else. And it supposes that the cut does not change the way people work, when a new boundary often leads teams to propose smaller changes.

# linhas
## The smallest number of copies has a recipe, and it can be proved
The previous program found one version that suited all three teams. The recipe it used solves any case of this kind.

::: teorema Smallest set of versions
Each piece accepts a continuous range of versions, and there is a finite list of available versions, with at least one in each range. Repeat: for each piece still without a version, find the highest available one it accepts; among those, choose **the lowest**; give it to everyone who accepts it. The number of versions chosen is the smallest possible.
:::

::: demonstracao
Let $t_i$ be the highest available version in the range of piece $i$. Suppose the recipe chose $k$ versions, $v_1, \dots, v_k$, and call $p_j$ the piece that set the choice $v_j$, that is, $v_j = t_{p_j}$.

*The choices grow.* In round $j$, $v_j$ is the lowest $t_i$ among those left. Whoever remains for later has $t_i \ge v_j$. If it were equal, the piece would accept $v_j$ and would have left. So $v_1 < v_2 < \dots < v_k$.

*Two of these pieces never fit the same version.* Take $j < m$. Piece $p_m$ remained after round $j$, so it does not accept $v_j$. It accepts $v_m > v_j$, and its range is continuous, so the range starts above $v_j$. As for $p_j$, it accepts no available version above $v_j$, which is its highest. No available version suits both.

*Conclusion.* The pieces $p_1, \dots, p_k$ require $k$ different versions, whatever the method. Nobody can do it with fewer, and the recipe did it with $k$. $\blacksquare$
:::

It is a known argument in problems about ranges: instead of examining every solution, you show $k$ witnesses that cannot share anything. The application to package versions and the proof are this lesson's.

::: teorema When the tool's rule is already the best
Suppose each piece accepts from the version it brought up to the end of the same major version, for example from 19.2 up to before 20. Then the rule "the highest that fits" loads exactly one copy per major version present, and no method loads fewer.
:::

::: demonstracao
Look at the pieces on major version $m$. The highest available in that group, $M$, was brought by one of them. All the others brought something lower than or equal to $M$ and accept up to the end of $m$, so they accept $M$. All of them receive it: one copy. Pieces on different major versions have ranges that do not touch, so each group needs its own. $\blacksquare$
:::

The second result explains why the challenge in the short part tells you to count versions, and not teams. It also shows where the waste in the previous example comes from: it appears only when someone accepts **two** major versions. That is exactly the situation of a team in the middle of a move.

**Where the proof stops.** It trusts that the declared range is true. Semantic versioning promises that only a major version brings an incompatible change [@semver]. People make that promise. Decan and Mens went to measure compliance in four package ecosystems and found differences between them and over time [@decan2021]. A single copy that breaks one of the pieces costs more than two copies. And, for libraries that keep global state, two copies on the same screen may not even work: that is why there is an option to demand a single one, which warns when the chosen version does not suit someone [@webpackmf].

## The last rule wins because the standard says so
The grey title in the short part was not the browser's whim. The style cascade compares the rules that reach the same element through a fixed sequence of criteria. When origin, context, layer and specificity tie, the **last in document order** wins, and sheets linked separately count as if they had been joined in the order in which they were linked [@cascade5].

Read that with the eyes of whoever assembles the page. The order in which the sheets come in now depends on which piece answered first, or on where the shell placed it. So the colour of the title depends on something **no team controls**. The defect may appear only on a slow network and vanish on the machine of the person investigating.

Three defences, from the cheapest to the strongest:

| Defence | What it guarantees | What it does not guarantee |
|---|---|---|
| area prefix in the name, written or generated | two teams never use the same name | that a rule for all titles will not leak |
| style layers in an agreed order | who wins, whatever the order of arrival | anything, if someone forgets to use the layer |
| Shadow DOM | selectors from outside do not reach the inside, and vice versa | that the three areas will look alike |

The last row has a trap. The wall that stops the neighbour's rule also stops the shared sheet, the one that kept the buttons alike. What crosses is what is **inherited**, such as the font and the colour of the text. So agreed values, such as colours and spacing, usually travel in CSS custom properties, which are inherited too. Isolating without agreeing on those values swaps one title of the wrong colour for three different titles.

## One element name, one owner per document
There is a harder collision than style. The browser lets you create your own elements, such as `uni-button`. Each name goes into a registry, and the standard says to throw the `NotSupportedError` error if anyone tries to register a name that is already there [@htmlce].

Put that together with what you have seen. Enrolment uses version 20 of the visual library, and the others use 19. Both versions register `uni-button`. The first to arrive registers. The second receives an error, and its piece may stop there. **The two copies do not only add weight: they fight over a name.**

The current standard already provides a way out, a registry with limited scope, created so that several libraries can live together without agreeing on anything [@htmlce]. Check support in your public's browsers before relying on it. Until then, the usual solution is less elegant: put the major version in the element's name.

## Ten pieces, two versions of each, six assemblies
"Test the assembled page" is good advice with a size problem. During a move, each piece may be on the new or the old version. With ten pieces, that is $2^{10} = 1{,}024$ possible pages. Nobody tests that on every release.

NIST gathers observations that most failures come from a single factor or from the combination of **two**, and that progressively fewer failures depend on three or more [@kuhn2010, p. 5]. If the goal is to see every combination of each **pair** of pieces, six assemblies are sufficient for ten pieces.

```python rodar
from itertools import combinations

pieces = [set(trio) for trio in combinations([2, 3, 4, 5, 6], 3)]
assemblies = [["N" if m in trio else "O" for trio in pieces] for m in range(1, 7)]
for m, row in enumerate(assemblies, 1):
    print(m, " ".join(row))


def pairs_seen(a, b):
    return {(row[a], row[b]) for row in assemblies}


complete = sum(len(pairs_seen(a, b)) == 4 for a, b in combinations(range(10), 2))
print("pairs of pieces:", complete, "of 45 complete")
print("all combinations:", 2 ** len(pieces))
```

```svg alt="Grid of six assemblies by ten pieces. The first has every piece on the old version; in each of the others, six pieces are on the new one" legenda="Each row is a page to test. Choose any two columns and look down: all four combinations of new and old appear."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="218" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">pieces</text><text x="92" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="122" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="152" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="182" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="212" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="242" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="272" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="302" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="332" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="362" y="44" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="62" y="73" font-size="15" text-anchor="end" fill="#a9b7c6">1</text><rect x="79" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="92" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="109" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="122" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="139" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="152" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="169" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="182" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="199" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="212" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="229" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="242" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="259" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="272" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="289" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="302" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="319" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="332" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="349" y="54" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="362" y="72.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><text x="62" y="103" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><rect x="79" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="92" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="109" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="122" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="139" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="152" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="169" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="182" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="199" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="212" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="229" y="84" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="242" y="102.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="259" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="272" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="289" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="302" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="319" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="332" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="349" y="84" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="362" y="102.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><text x="62" y="133" font-size="15" text-anchor="end" fill="#a9b7c6">3</text><rect x="79" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="92" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="109" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="122" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="139" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="152" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="169" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="182" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="199" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="212" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="229" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="242" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="259" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="272" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="289" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="302" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="319" y="114" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="332" y="132.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="349" y="114" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="362" y="132.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><text x="62" y="163" font-size="15" text-anchor="end" fill="#a9b7c6">4</text><rect x="79" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="92" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="109" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="122" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="139" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="152" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="169" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="182" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="199" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="212" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="229" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="242" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="259" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="272" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="289" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="302" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="319" y="144" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="332" y="162.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="349" y="144" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="362" y="162.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><text x="62" y="193" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><rect x="79" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="92" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="109" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="122" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="139" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="152" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="169" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="182" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="199" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="212" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="229" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="242" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="259" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="272" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="289" y="174" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="302" y="192.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="319" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="332" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="349" y="174" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="362" y="192.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><text x="62" y="223" font-size="15" text-anchor="end" fill="#a9b7c6">6</text><rect x="79" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="92" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="109" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="122" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="139" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="152" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="169" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="182" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="199" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="212" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="229" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="242" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="259" y="204" width="26" height="26" rx="4" fill="#232c38" stroke="#64748b" stroke-width="1.5"/><text x="272" y="222.5" font-size="15" text-anchor="middle" fill="#a9b7c6">O</text><rect x="289" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="302" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="319" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="332" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><rect x="349" y="204" width="26" height="26" rx="4" fill="#34d399" stroke="#34d399" stroke-width="1.5"/><text x="362" y="222.5" font-size="15" text-anchor="middle" fill="#0f1419">N</text><text x="26" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6" transform="rotate(-90 26 142)">assemblies</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">N: new version.  O: old version.</text></svg>
```

::: demonstracao Why it works
Assembly 1 has everyone on the old version. Each piece receives a different trio among assemblies 2 to 6 and is new in those three. There are $\binom{5}{3} = 10$ trios.

Take two pieces, with trios $A \ne B$. *Old and old* appears in assembly 1. *New and new*: two trios drawn from five numbers have at least one in common, because $3 + 3 > 5$. *New and old*: as the trios have the same size and are different, there is a number in $A$ that is not in $B$. *Old and new*, for the same reason, with the roles swapped. All four combinations appear. $\blacksquare$
:::

NIST itself sets the limit: testing pairs may miss 10% to 40% of defects, or more, and is not sufficient for critical systems [@kuhn2010]. And the technique chooses **which** pages to assemble. Deciding whether the assembled page is right is still the job of whoever writes the test.

## The agreement with the shell fits on one page
The shell is the only program that everyone has to respect. So what it promises needs to be small and written down. A model, filled in for the university:

| Subject | What was agreed |
|---|---|
| Entry | each area publishes a file at a fixed address, which points to the current version |
| What the shell hands over | language, the person's identity and the place to draw |
| What the area announces | "I have finished", "I have failed" and "I want to go to another area", through events with registered names |
| Deadline | five seconds; after that the shell shows the area's notice |
| Notice | text and phone number written by the owner of the area, stored in the shell |
| Weight | 400 KB per page, checked in each area's pipeline |
| Shared packages | one major version, with two weeks to follow a move |
| Changes to this agreement | all three teams approve; the old version is valid for 60 more days |

Two rows are often missing. The **notice stored in the shell** is one of them: if the text of the notice lives inside the piece that failed, it fails too. The other is the last. Changing the agreement is the only release that belongs to everyone again, and it needs a slower route than the others.

The less the pieces talk, the smaller the table. Jackson recommends that they exchange as little as possible, because talk brings back the coupling you wanted to avoid [@jackson2019]. Silva, Rodrigues and Conte suggest events with definitions gathered in one place, so that nobody depends directly on a neighbour [@silva2025, p. 7]. The two positions complete each other, with one caveat from this lesson: **an event without an owner is a dependency nobody sees.** If the library listens for "enrolment finished" and enrolment changes the content of the message, nothing breaks at build time.

## On the server, the slowest piece sets the pace of the page
Assembling on the server relieves the phone and creates another dependency. If the page goes out only when every fragment arrives, it is as punctual as the whole set. Suppose each fragment answers within the deadline 99% of the time, with no link between them. The whole page meets the deadline $0.99^n$ of the time: 97% with three fragments, 90.4% with ten, 81.8% with twenty. It is the same sum as the chain of services in [aula:micro], seen from the screen. Why the worst case dominates when you wait for many is the subject of [aula:cauda].

There are two old remedies. The first is **not to wait for everyone**: send the skeleton and fill it in as the fragments become ready, like BigPipe [@jiang2010]. The second is **to go on without what is missing**. Back in 2001, the ESI language already provided an alternative address for a fragment and the option of continuing without it in case of error [@esi2001].

Both require a decision that is not technical. For each fragment, someone has to answer: does the page make sense without it? The list of reserved books can be missing for a moment. The value of the grant cannot. Showing an empty grants area, with no notice, is worse than being late, because the person concludes that they have no grant.

## The screen also keeps state, and two owners disagree
Edna changes her phone number in the enrolment area. The grants area, open on the same page, goes on showing the old one. No program failed. Each piece kept its own copy of the same data, and only one learned of the change.

One of the participants in the study from the state of Amazonas proposed this case as a problem to add to the list: each piece looking after its state on its own [@silva2025, p. 7]. There are three ways out, from the loosest to the tightest.

1. **Do not repeat.** Each item of data appears in the area that owns it, and the others show a way to get there. It is the best one when the design allows it.
2. **Announce that it changed, without giving the value.** The event carries the identifier. Whoever cares fetches the data again from the server. A late or repeated notice does no harm.
3. **Keep it in a common place on the page.** It works and ties everyone to the format of what is stored. A renamed field becomes a change for three teams.

Zalando chose a relative of the second way out: the pieces of the new platform do not share state with each other in the browser, and each follows the data through the common schema [@zalando2021b]. The question of who is in charge of the data is the same as in [aula:bancoserv], only now inside a tab.

## Separating the first page: a route with an exit
The decision does not have to be between everything and nothing. One separated page teaches what a presentation cannot teach, as long as the exit is agreed beforehand. For the university, over eight weeks:

| When | What is done | Signal to go on |
|---|---|---|
| week 1 | measure the last twenty changes, the days of waiting and the page weight on an inexpensive phone | the waiting exists and is concentrated |
| weeks 2 and 3 | write the shell agreement and name who looks after it | all three teams sign, including the part about the deadline |
| weeks 4 and 5 | separate grants as a page of its own, with today's content and no new feature | the new page weighs the same or less |
| week 6 | bring the page down on purpose, in a test environment | the notice appears, with a phone number that someone answers |
| weeks 7 and 8 | let the grants team publish alone | at least three releases without asking anyone for anything |

**No new feature** is the row most people cut, and it is the one that keeps the measurement honest. If the separation arrives together with a better form, nobody will know where the praise came from.

The exit is also written at the start: for three months, the old page stays ready to return, and whoever runs the portal knows the number that would bring it back. For example, if fewer than half of the grants releases go out without depending on another team, the cut was wrong. Choosing which page to separate is the same choice as in [aula:primeirajornada].

## The move ends when the last team ends
The short part accepts 510 KB for a few weeks. How many? The extra weight lasts until the **last** team moves, and the last one takes longer than the average.

Suppose each team takes 3 weeks on average, with independent and highly variable times, in the exponential model. The average wait for the last one is

$$ E[\max] = \mu \left(1 + \frac{1}{2} + \dots + \frac{1}{n}\right). $$

The reason is short. With $n$ teams under way, the first finishes on average after $\mu/n$. That leaves $n-1$, and the next takes $\mu/(n-1)$, and so on to the last, which takes $\mu$.

```python rodar
def average_wait(teams, weeks):
    return weeks * sum(1 / i for i in range(1, teams + 1))


for teams in (1, 3, 10, 40):
    print(teams, "team(s):", round(average_wait(teams, 3), 1))
```

With three teams, 5.5 weeks; with ten, almost nine; with forty, close to thirteen. The model is optimistic in one respect: it supposes that every team moves some day. In real life there is the team that was disbanded and left its piece running, and then the wait has no end. In an app with more than 40 pieces and 10 million users, slow upgrades of shared dependencies appeared among the frustrations reported [@silva2026]. The deadline in the agreement exists to swap an average for a ceiling.

# quebre
## It worked, and it was not necessary
The most useful study for someone deciding is also the most uncomfortable. Kojo and others, from the University of São Paulo, followed a handicraft marketplace with more than 7 million products. The screen lived inside an old Java system, next to a second interface program built with abandoned libraries [@kojo2025, p. 5-6].

The company created an entry point for requests, a shared set of visual parts and micro-frontends by page. It worked. The participants named more advantages than disadvantages. And the authors' conclusion was this: the adoption succeeded and **was not strictly necessary**. A single interface, separated from the old system and with current technology, could have reached comparable results [@kojo2025, p. 12, 14].

Two details support that reading. Only one of the eight people mentioned scale, the benefit that appears most in the style's publicity. And the authors warn that some of the complaints could come from the **technology used**, and not from the architecture [@kojo2025, p. 10, 12]. What made the route convenient was that the company already had microservices, with infrastructure and habits in place.

It is one case, with eight replies and no comparison with another company. Even so, the question it leaves applies to any proposal: **how much of the gain would come from changing the technology and keeping one interface?** If nobody worked it out, the proposal is comparing old with new, and not two ways of doing the new.

## Going back to yesterday's version helps only if the data allows it
The short part offers to take grants back in ten minutes and warns about the data. That warning is worth opening, because it is the point where the independence of the screen usually ends.

The new form recorded one more field: the family's income divided per person. Yesterday's version does not know the field. Three things can happen. It ignores it, and all goes on. It erases it on saving again, and those who had filled it in lose the information without knowing. Or it rejects the record, and the screen breaks for those people and for nobody else.

**The release of a piece is independent only while the contract with the server accepts both versions.** That requires an order: first the server learns to accept the field and to preserve it when it does not come; then the screen starts sending it; last, when no old version is running, the field becomes mandatory. It is the change in stages of [aula:paralela].

And remember who still has the old version open. A person who loaded the page at 8 am is still using the 8 am program at noon, with the three areas of that moment. For a while, **every** combination of versions is live, including those you have already undone. A record of each piece's version in every error reported saves hours of investigation.

## Eight people liked it and hesitated
Antunes and colleagues, from PUC-Rio, moved an application used by geophysicists at a large energy company, without touching the version in use. They then took eight people from the two teams through an exercise and a long group discussion, with 21 statements to agree or disagree with [@antunes2024, p. 5-6].

The exercise was to add a field to a form, with help allowed. Two of the eight did not finish because of trouble preparing the environment [@antunes2024, p. 8]. Nobody should draw a percentage from that. But keep the reason: the difficulty was **assembling the set**, and not writing the field.

In the final questionnaire, people found the architecture useful and reasonably usable, and the intention to adopt it was neutral, leaning slightly negative. The authors offer an explanation: the teams already worked on separate applications and repositories, so the problem the style solves hardly existed there [@antunes2024, p. 8]. It looks like a contradiction, and it is coherence. A tool can be good and unnecessary in the same room.

## The company that joined the release back together
Zalando published its own journey. In 2015, the architecture of fragments allowed many teams to work on the shop without waiting for each other. Some years later, the list of problems was different [@zalando2021]:

- different technologies, bundling and release practices in each fragment, with an uneven experience for shoppers;
- a high barrier to contributing, because every new feature meant building and operating a fragment, with server and screen;
- usage measurement and comparison tests redone by each team.

In 2018, the company began a platform that unified the technology and **centralised release and operation**. Teams remained organised by product feature and started writing parts in a single repository. In March 2021, about 90% of the traffic already went through it. There is a detail that is rare in this kind of text: the authors admit that the lines of ownership became blurred, with several teams contributing to the same part [@zalando2021].

The company kept "micro frontends" in the title of the article. By the three conditions of this lesson, the new parts fail the second, because there is a single release. The name outlived the property that defined it.

::: debate What does this case prove?
**In favour of going back.** The retailer's pain was exactly what theory predicts: independence multiplied fixed cost and unevenness on the screen. When the visual set and the measurement became shared, the divided release lost part of its value.

**Against generalising.** The account comes from the team that built the new platform, on a blog that also recruits. There is no before-and-after measurement. And a company with people to maintain its own platform is not yours.

**What remains.** The order of events. First the company needed loose teams to get out of the single system. Then it needed coherence. A style can be right for five years and stop being right without anyone having made a mistake. When going back is worth it is the subject of [aula:monolito].
:::

## Twelve problems with names, and the most frequent is the crossing point
Silva, Rodrigues and Conte, from the Federal University of Amazonas, gathered twelve typical problems and asked 20 professionals whether they had seen them and how much harm they do, from 1 to 10 [@silva2025, p. 4-5].

| Problem | Have seen it | Harm (median) | At the university in the lesson |
|---|---|---|---|
| screen that joins pieces from many owners | 95% | 8 | the home page, with all three areas |
| no automated pipeline | 90% | 10 | each area would publish by hand, in three ways |
| piece too large | 90% | 7 | enrolment, library and grants turn back into one |
| circular dependency | 85% | 8 | enrolment waits for grants, which waits for enrolment |
| no version control of the pieces | 70% | 9 | the shell does not know what to go back to |
| one team owns everything | 55% | 8 | three pieces, the same four people |
| pieces too small | 35% | 7 | one for the renew button |

Read the first row with care. Several participants disagreed with the proposed solution, avoiding screens that aggregate, because **joining pieces is the purpose of the style** [@silva2025, p. 7]. The final version of the catalogue changed the advice: the screen aggregates, and each piece deals with its own failure.

And read the harm column without exaggeration. There were 20 people, partly invited directly, and the statistical tests separated few pairs of problems from each other [@silva2025, p. 5]. The order between a 7 and an 8 means nothing. The 10 for the missing pipeline is the firmest signal, and it matches this lesson's sum: without automation, each extra piece is extra manual work.

The same group then went into the field, at a company whose app joins more than 40 pieces. Among the five factors linked to the problems were badly defined boundaries and **deliberate trade-offs** [@silva2026]. The second factor is a good reminder. Part of what looks like a mistake was a choice, and the right question is whether it still holds.

## The benefit research announces is not always the one people tick
A dissertation from the University of Brasília followed a pilot at a large Brazilian credit data company and heard eight professionals. The discussion highlights parallel development among the positive impacts. In the questionnaire, **one person in eight** ticked that item. Five ticked the maintenance of the code [@amorim2025, p. 106-107]. Among the challenges, five named integrating different technologies, and three named performance on the user's device [@amorim2025, p. 105-106].

This is not a case of bad faith. The author describes three teams working on different parts, and the people answered about what they felt. Both can be true. The episode teaches how to read studies on this subject: compare the text of the conclusion with the table of replies.

The same care applies to the review that everyone cites. It started from 173 sources, and **43** gave motives, benefits or issues [@peltonen2021, p. 1]. Of those, only 3 were peer-reviewed papers. The other 40 were blog posts, videos, books and podcasts [@peltonen2021, p. 25]. Most of the numbers in circulation count how many sources *mention* something. That 22 mention freedom of technology and 2 mention a performance gain [@peltonen2021, p. 32] shows what is talked about. How much is gained, no table there measures. One of the authors worked at one of the companies named as adopters, a fact the article itself states on its first page.

## Free choice of technology in each piece is the most cited benefit and the dearest
The freedom of each team to choose its own technology leads the review's list. Whoever uses it in full pays the greatest weight, because different packages cannot be shared.

A dissertation from the Federal University of Santa Maria showed that it can be done: it integrated parts in Angular, React and Vue in the animal health platform of the state of Rio Grande do Sul. The result is one of **feasibility**. The size of the files generated was left for future work [@perlin2024, p. 42]. That it works does not answer how much it costs.

There is one use in which mixing makes clear sense: the **passage**. An old screen lives alongside the new one while the replacement happens, page by page, as in [aula:strangler]. The mixture has an end date. As a permanent state, it splits hiring, tests and the visual library by three.

A similar motive, less often mentioned, appears in cattle farming. The +Precoce platform, from Embrapa and the Federal University of Mato Grosso do Sul, had finished modules that never reached the system, because of version conflicts and the work of reviewing the code again. Module federation was used to take them to farmers [@schio2023]. There, the independent piece solved a queue of finished things, and not a quarrel between teams.

## Small teams: three answers that do not match
::: debate Should a team of four use it?
**No.** Pavlenko and colleagues, summarised in the review, report that their small team spent more time on architecture and tools than on features, and consider the style unsuitable for small teams or those with little experience [@peltonen2021, p. 18].

**Yes, for another reason.** Männistö and colleagues report that a small organisation can benefit. Their reason was to configure the screen for each customer and make that cheaper, and **not** independence between teams. They used the browser's own features, without an interface framework on top [@mannisto2023].

**They already do.** In a survey of 200 professionals, 39% of the people from start-ups said they had implemented the style, and 53.84% of adopters named complexity as a significant barrier [@sutharsica2025]. People who answer a survey on the subject tend to be interested in it, so the real share is probably lower.

**This lesson's reading.** The answers change because the problem changes. With no waiting between teams, the main reason disappears. If another reason remains, such as assembling different screens per customer, compare the style with the cheapest solution for **that** reason, which is often configuration.
:::

## Sameness everywhere is a poor goal; sameness where it matters is a standard
Difference in appearance is the second most cited problem in the review, in 10 of the 43 sources [@peltonen2021, p. 37]. The usual reaction is to demand that everything be identical. In 1989 Grudin was already arguing against it: consistency is an unreliable guide, and designers would do better to look at people's work environments [@grudin1989].

An enrolment screen, used twice a year by people in a hurry, and a catalogue screen, used every week, may have different designs for good reasons. But there is a floor. The W3C accessibility guidelines require, at level AA, that repeated navigation appear in the same relative order and that components with the same function be **identified** in the same way across a set of pages [@wcag22]. For someone using a screen reader, "Renew" in one area and an unnamed icon in another are two different things.

That gives a criterion for the cut. The team decides the layout of its own area. These belong to everyone: names of actions, order of navigation, keyboard focus, contrast and error messages.

In Brazil, this has the force of law. Article 63 of the Brazilian Inclusion Act (Lei Brasileira de Inclusão) makes accessibility mandatory on the websites of companies with a head office or representation in the country and of government bodies, following international best practice [@lbi2015]. What it requires in your case is for a lawyer to say.

There is also a failure that exists only on the assembled page. Conformance applies to the full page and cannot be achieved by leaving a part out [@wcag22]. Three pieces approved on their own can form a page with three main headings, repeated identifiers and a keyboard order that skips the area in the middle. The review found accessibility named as a problem in **one** of the 43 sources [@peltonen2021, p. 37]. The silence probably says more about who writes than about the absence of the problem; that supposition is this lesson's.

And who looks after the shared library? Lamine and Cheng interviewed nine leaders of well-known projects of this kind. They describe the tension between allowing adjustments and keeping the standard, and argue for growing the library **from the bottom up**, from parts that have already worked in the products [@lamine2022, p. 3]. Jackson says the same from practice: creating a shared collection too early is one of the most common mistakes, and the collection needs a custodian, even while accepting contributions from everyone [@jackson2019].

## The neighbour's piece is inside your house
A program loaded on the page has access to everything there: what the person types, what the other pieces show and, if it is stored there, the identity of whoever signed in. Nikiforakis and colleagues studied that power across more than three million pages and showed that important sites trusted suppliers of programs that a determined attacker could compromise [@nikiforakis2012].

Between teams in the same company, trust is greater, and the consequence is the same. **The security of the whole page is that of the piece with the weakest pipeline.** If the grants team publishes without review, it can read the enrolment form, by accident or through an intrusion.

There is a way to raise a real wall: the embedded frame, `iframe`, served from another origin. It isolates style, memory and access. Jackson notes that for that very reason it makes navigation, direct links and fitting the screen size harder [@jackson2019]. Keep it for what needs the wall, such as a payment or a supplier's piece. For the rest, treat permission to publish in any piece as permission to publish in all of them.

## The shell and the shared library belong to everyone, and that is a risk
Lorena asked what would happen if the shell went down, and silence answered. The silence has a logic. Each team gains from a good shell and loses time when it improves it. If nobody asks for it, each one waits for another to do it, and the most critical part becomes the least cared for. Jackson describes the version of this for the visual library: saying that it belongs to everyone usually means that it belongs to no one [@jackson2019].

Three arrangements solve it, and each has its price.

- **Rotating custody.** Each team looks after the shell for a month. It is cheap and spreads knowledge. Long changes are left half done when the shift changes.
- **A platform team.** It gives continuity. It requires a scale that justifies dedicated people and may become a new queue, exactly what the split wanted to avoid. When that team pays for itself is the subject of [aula:plataformatime].
- **One owner among the three, with reserved hours.** It works well in small cases. The hours have to appear in the plan, or the shell loses to the call for grants every week.

The Zalando case can be read from here. It took the second option all the way, and the platform grew so much that it absorbed the release. **The more the shell does, the less independent the pieces are.** So the size of the shell is a measure to follow, as much as the weight of the page.

## When the page slows down, whose alarm goes off?
At 9 am on a Monday, the university's home page starts taking eight seconds. Enrolment looks at its own dashboard: all green. Library, the same. Grants, the same. Each piece loads quickly in its own team's measurement, made with the piece alone on the screen.

The slowness lives in the sum: three programs compete for one phone processor. The review found monitoring named as a problem by a single source [@peltonen2021, p. 37], and the participants in the PUC-Rio study found investigating errors more laborious, above all in the interactions between pieces [@antunes2024, p. 8].

Three agreements take the problem out of limbo. The **whole page** has its own measure and owner, and that owner is whoever looks after the shell. Each error record carries the name and version of every piece present, and not only of the one that failed. And processor time is shared out like weight: a limit per piece, checked on a modest device. Without the first, the other two produce data that nobody reads.

## Five green dashboards and a customer with a printed screen
Nair walks up to an optician's counter with a sheet of paper in her hand. The page said £389 and "ready in 2 days". The till says £742 and nine days. Percival, who has sold there for eleven years, already knows what happened: the price was for the frame without the lenses, and so was the date. He gives a discount from his own allowance and apologises for a page he has never seen from the inside. The chain of opticians, the people and the numbers in this scene are fictional.

The product page has five pieces, from five teams: frame, prescription, price, delivery date and shop. In the afternoon, the five people responsible meet, and each opens their own dashboard.

**Teodora, price:** Mine showed the right amount for the frame.

**Wanderley, prescription:** Mine saved the prescription without an error.

**Teodora:** Except it saved it after I had shown the price.

**Wanderley:** Nobody told me there was an "after".

Both are telling the truth. The defect lives between the pieces: when the prescription arrives, the price is not told.

### The part no dashboard shows
The dashboards read, in order, 99.2%, 98.5%, 99.0%, 98.8% and 99.4% of visits without an error. If the failures were independent, the whole page would work in 95.0% of visits. Júnia, an analyst, watched recordings of anonymous visits and counted something else: 91.2%.

In ten thousand visits, 880 end badly, and the five dashboards explain 500. The other 380 failed **without any piece failing**. Percival was serving that number without knowing it was a number.

Why had nobody seen it? Each team is judged by its own dashboard, and whoever made that rule wanted clarity: an owner, a measure, accountability. Looking at the seam spends one team's hours to improve another team's result. That is not laziness. It is what the rule pays for.

### Who agrees to own the page
Three proposals appear, and the first sounds like common sense.

*One shared target for all five.* It is cheap and seems fair. Tobias Kretschmer and Phanish Puranam studied the idea in a formal model: rewarding collaboration without solving the difficulty of coordinating can leave the organisation **worse off** than if the joint gain were ignored [@kretschmer2008]. We read the abstract, and it is a model, with no company data. The translation is ours: with a shared target and nothing else, five teams start answering for something none of them can see.

*A team that owns the whole page.* It solves the view and creates a gate that everything passes through. Teodora refuses: her team took a year to be able to release without asking permission.

*One person who owns the page, with narrow power.* She watches ten visits a week, keeps the number for the whole page and can demand one thing only: that two teams sit down together within three days.

They chose the third. Júnia accepted, with a condition and a cost in plain sight. The condition: one day a week, taken out of her current work and not added to it. The cost: the improvement she was preparing for the shop finder slips by two months, and the shop team, which was waiting for it, did not create the problem.

Katherine Kellogg, Wanda Orlikowski and JoAnne Yates observed an interactive marketing organisation in which communities from different trades worked together at speed. Making work visible and legible to others allowed the whole to be adjusted along the way. The same study says what that did not do: conflicts over territory continued, and rework appeared, along with speed in the place of quality [@kellogg2006]. Here too we read the abstract. It is a good warning for Júnia: showing the whole page will not make Teodora and Wanderley agree about who waits for whom.

They did not agree. The settlement was one line long: while there is no prescription, the price appears as "frame, without lenses". Teodora did not like it. The price on its own brought more clicks, and she will watch her own dashboard fall.

**One step up.** A principal designs the measure for the page together with the split, and not a year later. A director asks who wrote five targets that can all be met while the customer is misled. The answer is usually herself. And she asks how much Percival has spent on discounts: the bill for the seam was in the shop's till, recorded as kindness.

::: exercicio The invitation to look together
You are Júnia. Write the message to the five teams that presents the 380 cases and asks for the first meeting, in up to seven sentences, without pointing at a culprit.
:::
::: solucao
One version: "I watched recordings of visits to the product page. In every ten thousand, 880 end badly. Your dashboards explain 500, and they are right. The other 380 happen with all five pieces working: the most common is the price appearing without the lenses, because the prescription arrives later. In the shop, that becomes a discount given by the salesperson. I would like to show three recordings on Thursday, for twenty minutes, and leave with the order between prescription and price agreed. If any team thinks that order makes its number worse, bring the number, because it is part of the decision."

**Marking, from 0 to 5.** Separates what the dashboards explain from what they do not, with numbers (2). Shows the effect on a person outside the room (1). Asks for a small decision, with a date (1). Makes room for whoever loses by it (1). Marks are lost for the sentence "the prescription team broke the price".
:::

## Who is left with the bill in Brazil
In the TIC Domicílios 2025 household survey, 65% of internet users in Brazil go online **only by mobile phone**. In the two lowest income classes, D and E, it is 87%. Among Black people (*pretas*), 73%; among mixed-race people (*pardas*), 69%. More than half of those with a mobile phone, 52%, are on a prepaid plan [@ticdom2025, p. 4].

Put that next to the earlier sum. The 340 KB of repeats do not fall evenly on the public. They weigh more on those with the plainest device and the shortest plan. A study of 1,900 public service websites, in developing and developed countries, concluded that, in the former, these sites generally exceed the affordability target adopted by the UN broadband commission, and that reducing page sizes would bring several countries closer to it [@habib2023].

The starting point is already heavy. The median page on mobile loaded 646 KB of JavaScript in 2025, and 251 KB of what arrived, measured after decompression, went unused [@almanac2025]. In 15 thousand popular pages, half of the JavaScript files had at least 70% unused functions [@kupoluyi2022]. Micro-frontends did not invent this waste. They can add to it a kind that no team sees on its own.

Where does the number come from? One route is to start from time and device. Russell does this sum every year for a worldwide public, with a modest Android phone and a connection of 9 megabits per second. To load the essentials in three seconds, a page with little program code can weigh 2 MiB, with 0.3 MiB of JavaScript. A page where half of the essentials are JavaScript drops to 1.2 MiB [@russell2025]. The difference teaches something: **a KB of program costs more than a KB of image**, because the device has to read it and run it. Repeating a library repeats the dearest kind of byte. The values are one specialist's recommendation, and a quarter of devices and networks fall below his baseline. If your public uses a slower connection, do the sum again.

That is why the lesson puts the weight limit in the agreement, and not on the list of future improvements. **Whoever is not in the room needs a number to speak for them.**

# agora
## Exercises, from the sheet of weights to the decision
::: exercicio 1. Two visits, three arrangements
On the university portal, with one page per area, Kenji opens enrolment and then grants. Work out the total downloaded with a single bundle, with loose pieces and with pieces that share the common packages. Which of the three would you choose if 80% of visits opened one area only?
:::

::: solucao
**Single bundle:** 370 KB on the first page and zero on the second. **Loose:** 80 + 140 + 60 = 280 for enrolment and 40 + 140 + 60 = 240 for grants, 520 in total. **With a shared bundle:** 280 on the first and 40 on the second, 320 in total.

With 80% of visits to one area only, loose pieces tie with shared-bundle pieces on those visits and lose on the other 20%. They never win. The shared bundle is the choice on bytes, and the work of keeping the agreed version still has to go on the scales. Notice that a single interface split by page would have the same 320 KB. The exercise gives no reason to divide teams.
:::

::: exercicio 2. The rule and the minimum
Four pieces use the same library. They bring and accept: A brings 3.0 and accepts from 1.0 up to before 4.0; B brings 1.5 and accepts from 1.0 up to before 2.0; C brings 2.2 and accepts from 2.0 up to before 3.0; D brings 2.6 and accepts from 2.4 up to before 4.0.

How many copies does the rule "the highest that fits" load? What is the minimum? Show the witnesses.
:::

::: solucao
Available: 1.5, 2.2, 2.6 and 3.0. By the rule, A uses 3.0, B uses 1.5, C uses 2.6 and D uses 3.0. That is **three** copies.

By the recipe: the highest for each are A 3.0, B 1.5, C 2.6 and D 3.0. The lowest is 1.5, which suits B and A. C and D remain, with 2.6 and 3.0. The lowest is 2.6, and it suits both. That is **two** copies: 1.5 and 2.6.

Witnesses: B and C. B accepts only below 2.0, and C from 2.0 onwards. No version suits both, so two is the minimum.
:::

::: exercicio 3. Are four assemblies sufficient for four pieces?
Each piece may be on the old or the new version. You want to see all four combinations of each pair. Show that four assemblies are sufficient for three pieces and are **not** sufficient for four.
:::

::: solucao
**Three pieces.** OOO, ONN, NON and NNO. In any pair of columns, OO, ON, NO and NN appear, once each.

**Four pieces.** With four assemblies and four combinations to cover, each pair has to show each combination exactly once. Replace O by $-1$ and N by $+1$. Each piece becomes a vector with four positions. In each column, half is $-1$ and half is $+1$, so it is perpendicular to the vector $(1,1,1,1)$. Two different pieces have inner product $1 + 1 - 1 - 1 = 0$, so they are also perpendicular to each other.

Four pieces would give five non-zero vectors, all perpendicular in pairs, in a space of four dimensions. That is impossible. So four assemblies cover at most three pieces. $\blacksquare$
:::

::: exercicio 4. The team that does not move
The visual library released version 21. There are eight teams, with an average of 3 weeks to follow. By the lesson's model, what is the average wait for the last one? The contract sets four weeks. What do you propose for those who miss the deadline, without taking their area offline?
:::

::: solucao
The sum $1 + 1/2 + \dots + 1/8$ is 2.718. Times 3, that is **8.2 weeks**, twice the deadline. Announcing that the deadline exists will not make it happen.

A defensible proposal has three parts. The team that maintains the library offers the move ready-made, as a change to review, instead of an announcement. The page's weight limit opens an exception with an end date for the old version, visible on the dashboard. Once the date passes, new features in that area wait for the move; fixes still go through. A piece with no active team becomes a decision for whoever runs the portal: hand the area to another team or switch it off.

An answer that only tells someone to chase the teams does not attack the cause, which is that the work of moving falls eight times on people who gain nothing from it.
:::

::: exercicio 5. Qualifying examination: the municipal portal
A fictional municipality has a portal with property tax, health and school enrolment. One team looks after each area. The proposal on the table: three micro-frontends on the same home page. The data that arrived:

- Of the last 24 changes, 10 touched one area only. The other 14 also touched the person's identity or the menu.
- The health area was held up for 9 days, in March, by a defect in property tax.
- 78% of visits come from mobile phones. The home page weighs 410 KB today. The proposal was measured at 640 KB, on a laptop, on the town hall network.
- The head of department wants to "start with health this very term".
- The property tax team has two people, and one leaves in August.

Write the recommendation in up to one page. Say what you would do first, what you turn down, which data is missing and what would change your answer.
:::

::: solucao
**There is more than one good answer.** This is one.

*Recommendation.* Do not split the home page now. Separate the **release of health** as pages of its own, a vertical cut, with the menu and identity published separately and with a named owner.

*Why.* Ten of 24 changes, 42%, fit inside one area. The others pass through identity or menu, which belong to the shell. Splitting the three areas does not touch the cause: the shared part is what changes all the time. The 9 days for health, on the other hand, are real, and a cut by page solves them without adding up the packages of all three areas on the same screen.

*What I turn down.* The 640 KB measurement as proof that "it came out acceptable". It is already 56% higher and was made on the wrong device and network. I also turn down creating a piece for property tax, which in August will have one person.

*What is missing.* Why the menu and identity change so much: if it is a project that ends in June, the 42% changes. How many visits open one area only. How long the page takes on an inexpensive phone.

*What would change my mind.* If, three months after the shell settles, more than 60% of changes fit inside one area and the teams are still waiting for each other, the cut by piece comes back to the table.

**Marking criteria (10 points).**

| Criterion | Points |
|---|---|
| uses 10 of 24 and identifies the shell as the cause | 3 |
| treats the 9 days as a real problem, with a solution for it | 2 |
| rejects the measurement made on a laptop and asks for another | 2 |
| considers the property tax team as a limit, blaming nobody | 1 |
| states what would change the decision, with a number | 2 |

An answer in favour of the split can receive full marks. It has to separate identity first, show a weight limit that fits a phone and say who operates property tax in September. An answer that decides by the style and only then looks for the data loses points.
:::

## A small piece of research: how many pages load the same library twice?
**Question.** On pages that use module federation, how often does the same library arrive in more than one copy, and how much does that weigh?

**Why it is worth doing.** The measurement we have is from 2017 and does not separate those who use micro-frontends [@lauinger2017]. In this search we did not find a survey that counts copies on real pages assembled with micro-frontends.

**Data.** Public pages whose code exposes the names of the federation environment. Define the starting list before looking at the results. Respect each site's rules and visit each page only a few times.

**Method.** Open the page in an automated browser, with a phone's screen and network. Record the files, the bytes transferred and the versions that the sharing environment declares. Count copies per library and separate those of the same version from those of different versions. Work out the minimum with this lesson's recipe. The difference between what was loaded and the minimum is the measure of interest.

**Pilot.** Ten pages, with two people checking by hand whether the copies really are of the same library.

**Threats.** Those who leave the names visible may be less careful than those who hide them. The home page may not represent use. And the same library, wrapped without being declared, does not appear in the environment and is left out of the count, which pushes it down.

**What would change the conclusion.** If the difference from the minimum is small on most pages, this lesson's alarm is exaggerated for those who already use the tool, and the care should go to the other bytes.

# lembrar
## What is firm, what is opinion and what has yet to be measured
| Claim | What kind of support exists |
|---|---|
| the last style rule wins when the others tie | standard |
| an element name can be registered only once in the common registry | standard |
| different sites do not reuse each other's file in Chrome | manufacturer's documentation |
| the recipe finds the smallest number of versions | proof, with stated premises |
| complexity is the most cited problem | count of sources, 13 of 43 [@peltonen2021, p. 37] |
| teams release faster after the split | reports from adopters, with no comparison group |
| the page gets lighter | depends on what was there before |

The row about releases carries most weight in a presentation and has least support. In this search we did not find a study that measured release time before and after, with similar teams that did not change.

## Open problems
::: aberto Sharing types without tying the builds together
When the shell calls a piece built by another team, the type tool does not see both sides. Lando and Hasselbring describe the evolution of module federation in that direction and treat type safety, performance and consistency across environments as challenges that remain [@lando2025, p. 1]. **Method:** record one term's integration failures and classify how many a type contract would have caught earlier. **Threat:** a defect found on one's own machine is not recorded. **What would change the conclusion:** if most failures are of behaviour, and not of form, the effort on types yields little.
:::

::: aberto Detecting the problems without relying on someone noticing
Silva, Rodrigues and Conte call for automated methods to find the problems in the catalogue and recognise that it does not yet cover differences in appearance, global state and a poor choice of how to assemble [@silva2025, p. 9]. **Method:** write a detector for two of them, a circle between pieces and missing versions, and compare it with the assessment of those who maintain the system. **Threat:** those who maintain it may have grown used to the problem. **What would change the conclusion:** many alarms that the team considers a conscious choice.
:::

::: aberto Does the gain come from the split or from the renovation?
Kojo and others suspect that a single interface, with current technology, would have come close to the same result [@kojo2025, p. 12]. **Method:** follow two similar areas in the same company, one renovated as a single interface and the other in pieces, with the same measures of release and weight. **Threat:** the keenest team usually ends up with the new style. **What would change the conclusion:** a clear advantage for the pieces even with the same technology on both sides.
:::

## A sheet for Monday
1. Take the last twenty changes to the interface. How many touched one area only?
2. Of those, how many waited for another team before going live? How many days?
3. Open the most used page on an inexpensive phone, away from the company network. How much does it weigh? Is any library repeated?
4. Ask who owns the shell. If the answer takes a while, settle that before splitting.
5. Try the cheapest solution: code splitting by page and modules with owners, as in [aula:modular].
6. If there is still a queue, separate **one page**, the one that waits most, with the agreement written down.
7. Set the date of the review and the number that would make you go back.

**Do not use it** when one team looks after everything, when most changes cross areas or when nobody can maintain the shell. And be wary when the motive is that other companies use it: the review found exactly that reason among those declared by adopters [@peltonen2021, p. 27].

## What would make this lesson change its mind
Three results would change the tone. A study with a comparison showing faster release **without** a heavier page. Browsers in which the scoped registry and style isolation work for the whole public, which would lower the price of the cut by piece. And a way of building that removes copies between teams without forcing them to publish together.

To compare this style with others in the same family, go to [aula:outrosestilos]. To decide with criteria and weights, go to [aula:matrizestilo].
