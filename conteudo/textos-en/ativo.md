# ideia
## "Asset" means two things, and the second is narrower
When a director says "our system is an asset", she is usually right in the economic sense: the company lives off it. When the accountants reply "no, it is not", they are usually right too. They are talking about different things.

In the economic sense, an asset is whatever helps to produce value later. By that measure, assets include the team that knows the system, the trust of customers and the habit of testing before release. In the accounting sense, an asset is something that went through a series of gates and earned a line on the balance sheet, with an amount of money. Almost everything that holds up a technology company stays outside.

CPC 04, the Brazilian standard aligned with IAS 38, sets up four gates for software built in-house.

1. **Identity.** The resource can be separated from the company and sold, licensed or rented, or else it arises from a legal or contractual right [@cpc04, item 12].
2. **Control.** The company can obtain the benefits and restrict other people's access to them [@cpc04, item 13].
3. **Phase and proof.** The spending is development, and the six points have been demonstrated [@cpc04, items 54 and 57].
4. **Cost.** Only what was spent from the date of the proof onwards, and is directly linked to creating the software, goes in [@cpc04, items 65 to 67].

```svg alt="Four gates in sequence, top to bottom: identity, control, proof of the six points and direct cost after the date. Whatever fails at any gate leaves on the right, to expense" legenda="Go down gate by gate. A no at any height leads to expense. Passing the first three is not the end: the fourth still sorts each cost by its date and its link to the software."
<svg viewBox="0 0 400 368" font-family="system-ui"><rect width="400" height="368" fill="#0f1419"/><rect x="14" y="14" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="36" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">1. Identity</text><text x="28" y="57" font-size="15" fill="#a9b7c6" text-anchor="start">can it be separated?</text><path d="M250 41H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 35l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="32" font-size="15" fill="#fb8b8b" text-anchor="middle">no</text><path d="M60 68V88" stroke="#34d399" stroke-width="2.5"/><path d="M54 81l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="84" font-size="15" fill="#34d399" text-anchor="start">yes</text><rect x="14" y="90" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="112" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">2. Control</text><text x="28" y="133" font-size="15" fill="#a9b7c6" text-anchor="start">is it really ours?</text><path d="M250 117H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 111l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="108" font-size="15" fill="#fb8b8b" text-anchor="middle">no</text><path d="M60 144V164" stroke="#34d399" stroke-width="2.5"/><path d="M54 157l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="160" font-size="15" fill="#34d399" text-anchor="start">yes</text><rect x="14" y="166" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="188" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">3. Proof</text><text x="28" y="209" font-size="15" fill="#a9b7c6" text-anchor="start">six points shown?</text><path d="M250 193H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 187l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="184" font-size="15" fill="#fb8b8b" text-anchor="middle">no</text><path d="M60 220V240" stroke="#34d399" stroke-width="2.5"/><path d="M54 233l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="236" font-size="15" fill="#34d399" text-anchor="start">yes</text><rect x="14" y="242" width="236" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="28" y="264" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">4. Cost</text><text x="28" y="285" font-size="15" fill="#a9b7c6" text-anchor="start">direct, after the date?</text><path d="M250 269H292" stroke="#fb8b8b" stroke-width="2.5"/><path d="M284 263l8 6-8 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="270" y="260" font-size="15" fill="#fb8b8b" text-anchor="middle">no</text><path d="M60 296V316" stroke="#34d399" stroke-width="2.5"/><path d="M54 309l6 8 6-8" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="74" y="312" font-size="15" fill="#34d399" text-anchor="start">yes</text><rect x="296" y="14" width="92" height="282" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="342" y="160" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">expense</text><rect x="14" y="318" width="374" height="38" rx="8" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="201" y="343" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">cost of the asset</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M14 41V314"/></circle></svg>
```

The second gate explains an absence that bothers people. The team does not appear on the balance sheet because the company does not control people. The standard says so plainly: control over the benefits of skilled staff and their training is not enough to form an asset [@cpc04, item 15]. The program stays when someone resigns. The knowledge of why it was written that way often does not. The balance sheet records what remains under control, and an architect needs to remember the room that walked out.

::: definicao Internally generated intangible asset
A non-monetary, identifiable resource without physical substance, controlled by the entity, from which future benefits are expected, created by the entity itself, and whose development has passed the six points. Its cost is the sum of direct spending **from** the date on which it passed [@cpc04, items 8, 13, 57 and 65].
:::

## The deciding word is "demonstrate"
Read the condition in the standard again. The asset is recognised only if the entity *can demonstrate* every aspect [@cpc04, item 57]. The sentence does not ask whether the project is feasible. It asks what the company can show.

That difference changes the technical team's work. An excellent project with no record produces an expense. An average project with a technical proof, an approved budget and a defined use produces an asset from that date. The balance sheet does not measure the quality of software. It measures the moment when doubt became small enough and someone wrote down why.

The standard also says which kind of evidence weighs more: the company uses its own judgement, based on the evidence available at the time, and gives greater weight to external evidence [@cpc04, item 23]. The opinion of the person who wants the project is worth less than a test with customers, a signed contract or an independent report.

## In Brazil, the gate used to be much wider
The Brazilian Companies Act of 1976 had a group called **ativo diferido**, the deferred asset. It held expenses that would contribute to the results of more than one year [@lei6404, article 179, original wording]. There was no requirement of control. A reorganisation project, a study or the roll-out of a system could stay on the balance sheet because the benefit would come later.

The door was closed in two stages. Law 11.638, of 2007, created the intangible group and narrowed the deferred one, which began to exclude anything that was only a cost reduction or an efficiency gain. In December 2008, a provisional measure, turned into Law 11.941 in 2009, took the deferred asset off the list. Anyone with an old balance could keep it until it was fully amortised [@lei6404, articles 179 and 299-A].

The story helps to explain a common mismatch. People who learned accounting in Brazil before 2008 learned that "spending with a future benefit is an asset". That was a correct reading of the law at the time. Today a future benefit is one of the conditions, and the one that takes the least effort to claim.

## The same line of code, three sets of accounts
The accounting gate is not the only way to decide whether software is an investment. There are at least three, and they disagree at the most interesting point: **what to do with failure**.

| Who measures | What for | What counts as an asset | And the project that failed? |
|---|---|---|---|
| Company accounts, CPC 04 | informing investors and lenders | development after the proof | expense, or written off if already an asset |
| National accounts, SNA manual | measuring a country's economy | spending on creating software and research | for research, it goes into the value |
| Economics of intangibles | explaining growth and profit | spending estimated by formula, including organisation and brand | goes in, diluted in the estimate |

The second row surprises anyone who comes from accounting. When it explains the new series of the country's accounts, IBGE, the Brazilian statistics office, quotes the international rule for research with no market price: by convention, it is worth the sum of its costs, *including those of research that did not work out* [@ibge2015, p. 6]. For a country, the wrong turnings are part of the price of finding the right one. The same office reports that software was already a fixed asset in the 1993 manual, but only entered Brazilian investment in the series with 2010 as its reference year [@ibge2015, p. 5].

The movement goes on. The 2025 revision of the international manual recommends treating data produced for own use as capital assets too. Experimental estimates for the United States suggest that its economy would have grown about 0.07 of a percentage point faster per year between 2002 and 2024 with that change, and measured productivity slightly less [@bea2026]. The world is the same in both calculations. What changed is what gets called investment.

Who is right, the company or the country? Each rule serves its own question. The country wants to know how much effort went into creating capacity. Someone lending money to a company wants to know what it has today. A frequent mistake in presentations is to justify an accounting treatment with an argument from national accounts: "software is investment, GDP recognises it". It does, for another purpose and with the failures inside.

## What the gate tries to balance
There is an old argument about the height of this gate, and goodwill does not settle it.

On one side is the idea that the balance sheet has gone blind. If factories appear and programs do not, the profit of anyone who invests in software is punished, and readers lose information. David Aboody and Baruch Lev studied US software companies under the 1985 rule, which allowed part of development to be capitalised. The capitalised amount moved with share returns, and the authors found no support for the complaint that judgement would spoil the quality of earnings [@aboody1998].

On the other side is uncertainty. Richard Barker, Andrew Lennard, Stephen Penman and Alan Teixeira propose changing the question. The problem would not be that something is intangible. It would be **how much doubt there is about the return**, and whether the spending can be separated from the rest. When doubt is large, any amortisation plan misses the target, and the error contaminates the profit of later years. Booking an expense, in that case, also informs: it warns that the outcome is uncertain [@barker2020, p. 1, 12, 15-16].

CPC 04 sits in the middle. It obliges companies to capitalise once doubt has fallen, and forbids it while doubt is still large. The price of that middle ground is handing the decision to judgement. The rest of this lesson is about how that judgement is made, measured and sometimes abused.

## The industry asked for the rule and then asked for its end
Aboody and Lev's study holds an episode worth a whole lesson in accounting politics. The US rule that allowed software to be capitalised dates from 1985. In March 1996, the software industry itself asked for it to be abolished.

What changed in eleven years? Not the nature of programs. At first, companies capitalised a lot and amortised little, because there was no old asset yet. Profit went up. In time, instalments from the past caught up with the new amounts. By 1995, the effect of amortisation on profit almost cancelled that of capitalisation. The authors raise the possibility that this loss of advantage helps to explain the request [@aboody1998].

It is a hypothesis, and they write it as one. The mechanism, though, is certain, and [aula:capex] proves it: capitalising improves profit while spending grows. Anyone who hears that "the rule no longer reflects the reality of the industry" can ask in which year the rule stopped helping.

## The 80% slide
One image turns up in almost every talk on the subject: the market value of large US companies was 20% intangible in 1975 and reached 80% in 2020. The suggested conclusion is that accounting can no longer see the economy.

Brownen-Trinh, Clatworthy, Livne and Xu redid the sum and took it further back. In 1965, the share was already close to 60%. The year 1975 was a low point for the stock market, and starting there exaggerates the change. Using equity and earnings forecasts, their models explained about 87% of market value on average [@iasb2026evid, paragraph 42].

There is also a flaw in the definition. The share is worked out as a difference: market value minus equity. Whatever is left over gets the name "intangible", and it has room for expectations, interest rates and enthusiasm. Calling the remainder an asset means naming it before looking inside. The study is cited here from the summary by the IASB staff.

## Who owns the software?
The control gate has a legal answer in Brazil, and it depends on the relationship. Under the Brazilian Software Act, unless otherwise agreed, the rights in a program belong to the employer, the party hiring the services or the public body when it was developed during a contract meant for that, or one in which that activity is foreseen. A program that someone writes with no link to the contract and without company resources belongs to that person [@lei9609, article 4].

The word "unless" matters more than it seems. A consultancy contract may leave ownership of the software with the supplier and give the client a licence. Having the repository inside the company does not settle the question. Before discussing technical feasibility, someone needs to read the intellectual property clause.

A program is also rarely home-made all the way through. It uses open libraries that anyone can download. The company controls what it wrote, and not the public parts. The capitalised cost is that of its own work, and this tends to come out right on its own, because the library had no price. The care needed is not to describe the whole as exclusive in a report that other people will read. This last recommendation is this lesson's reading, and not the text of the standard.

## What it should not be confused with
**Registering the program, or a patent.** A registration helps to prove control. It does not prove feasibility or use. I return to this with the case of a Brazilian university.

**The market value of the company.** The gap between what the stock market pays and the equity is not the cost of forgotten intangibles. The standard itself says so [@cpc04, item 50].

**Amortisation period.** How many years to spread the cost over is the question of [aula:depreciar]. Here the question is whether there is anything to spread.

**CAPEX.** The budget envelope and the balance sheet line have different owners. Where the two meet is in [aula:capex].

# imagine
The greenhouse gets it right in separating visits from building. It is also right to show that the money for the visits was not wasted: without it, the greenhouse would stand in the wrong place. Expense is not another word for waste.

It misleads in three ways. The family knows the day it puts the greenhouse up. In a system built little by little, the search goes on during the works, and nobody rings a bell when doubt ends.

The finished greenhouse is a single thing. A system has parts, and one of them may be proven while another is still a bet. Deciding what counts as "a greenhouse" will turn out to be harder than deciding the date.

And the greenhouse does not vanish when the plan changes. Abandoned software loses almost everything on the same day, because it served a single use inside a single company. The analogy hides that fragility, and two cases in the part on failures show it with amounts.

# preveja
## Intuition gets the date wrong because it already knows the ending
Anyone who answers "it becomes an asset, because it is building work" makes a mistake that is well known: judging the past with today's information. In December, the system exists and works. It seems plain that it was already feasible in March. In March, nobody had a way to show it.

The standard protects itself from this effect with two locks. Cost counts from the date on which the criteria were met [@cpc04, item 65], and what has been an expense does not come back [@cpc04, item 71]. The locks are hard on purpose. Without them, every year end would offer the chance to choose, with the result in hand, how much of the past to reclassify.

Science faced the same temptation and reached a similar solution. Brian Nosek and colleagues describe the problem of someone who forms a hypothesis after seeing the data and, in good faith, comes to believe they had it all along. The remedy they defend is **preregistration**: writing the question and the analysis plan before looking at the result [@nosek2018]. The date of the six points plays that role on the balance sheet. It separates what was known from what was discovered.

The comparison also shows where the remedy fails. A vague preregistration accepts any result. Minutes that say "the project is considered feasible", without saying what test was done and what result would have sunk it, have the same defect.

## Is capitalising common or rare? The same number answers both
Try to predict: do companies usually capitalise what they spend on development? Two large surveys, with authors in common, give answers that seem to clash.

| Survey | What was counted | Result |
|---|---|---|
| 2019, research and development in general [@mazzi2019] | cases in which **everything** became an expense | 62.2% |
| 2021, software [@dionysiou2021, p. 5] | cases in which **something** became an asset | 62.2% |

The number is the same by coincidence, and the meaning is the opposite. In the second survey, with 40,241 observations of companies in 39 countries between 2015 and 2019, Brazil is among the places where more than 80% of observations capitalise software [@dionysiou2021, p. 5].

The authors explain the difference by uncertainty. Software for internal use has a shorter schedule, a more predictable cost and a use that the company itself defines, without depending on a market [@dionysiou2021, p. 7]. It is a reasonable conjecture, and they present it as one.

There is another explanation, less elegant, that the report itself allows. Commercial databases do not separate software built in-house from software bought ready-made, and companies rarely disclose that split [@dionysiou2021, p. 7, 38]. A purchased licence goes through the gates with far more room: the standard treats the probability condition as always met when the intangible is acquired separately [@cpc04, item 25]. Part of the 62.2% may be buying, and not creating.

The amounts cool the conversation too. Capitalised software came to 0.6% of total assets on average, and 0.2% at the median [@dionysiou2021, p. 6]. Many companies capitalise, and almost all of them capitalise little.

## People who decide up close prefer the expense
A third study listened to the people behind the numbers. Mazzi, Slack, Tsalavoutas and Tsoligkas interviewed 11 professionals who prepare financial statements and 10 who audit them, from several countries. The same leaning appeared in both groups: when in doubt, expense [@mazzi2026, p. 1, 15-17].

The reason most often given was fear of being wrong in public. Capitalising today opens the possibility of a write-down tomorrow, with explanations to give. Booking an expense closes the subject. In separate conversations, someone who prepares and someone who audits used the same comparison for the act of capitalising: gambling [@mazzi2026, p. 19].

These are 21 interviews, gathered from people who agreed to talk. They do not measure frequency. They explain a mechanism: the standard writes "shall be recognised", and the room hears "may be recognised, if you want the trouble".

Keep the three results together. The broad survey says that capitalising software is common. The one on research in general says that not capitalising is common. The interviews say that the personal preference is not to capitalise. All three can be true, because they measure different populations. Anyone who quotes only one in a meeting will sound confident and be incomplete.

## Three predictions to test
**The team uses an agile method, so there is no way to capitalise.** False as a rule. Some companies give exactly that reason in their notes [@iasb2026jan, paragraph 32]. The IASB staff concluded that the two ways of developing have the same economic substance: in both, the question is when, and on what evidence, the criteria were met [@iasb2026out, paragraphs 43 and 44].

**If the project failed, capitalising it was wrong.** Not necessarily. The decision is judged by the evidence that existed on the day. A failure calls for a write-down now. It calls for correcting the past only if the evidence was already insufficient and that could have been known, a subject that [aula:depreciar] treats as an error.

**A good feature brings a probable benefit.** Ronny Kohavi and colleagues gathered the experience of controlled tests at Microsoft: only about a third of the ideas improved the measure they set out to improve. A third changed nothing, and a third made it worse [@kohavi2009, p. 7-8]. These are ideas that someone competent wanted to build. The text admits a bias, because people test more when they are in doubt. Even so, "the team believes it will help" is weak evidence for the fourth point of the standard.

# rodar
## The calendar of the proof matters more than the size of the spending
At Candeia, 50 stayed out of the asset because of a date. Had the proof come out in month 2, with the same team and the same code, the 50 would have gone in. That invites one honest question and one dishonest one. The dishonest one is "how do we bring the date forward on paper?". The honest one is "how do we find out sooner whether this works?".

The second has an answer that operational research knows well. Suppose a project is only useful if every part works. Each part costs $c_i$ to build and test, and has a chance $p_i$ of working. In what order should you work?

::: teorema First, whatever removes doubt for the least money [@deshpande2013, p. 3 of the file]
If the project stops at the first part that fails, and the chances are independent, expected spending is lowest when the parts are done in increasing order of $c_i / (1 - p_i)$.
:::

::: demonstracao
Take two neighbouring parts, $a$ and then $b$, and let $P$ be the chance that the project reaches them. The expected spending on both is $P(c_a + p_a c_b)$. With the order swapped, it is $P(c_b + p_b c_a)$. What comes before and after does not change, because the product $p_a p_b$ is the same. The first order is better when $c_a + p_a c_b \le c_b + p_b c_a$, that is, $c_a(1-p_b) \le c_b(1-p_a)$, or $c_a/(1-p_a) \le c_b/(1-p_b)$. As long as a neighbouring pair is out of this order, swapping it does not raise the cost. After a finite number of swaps, all the parts are in increasing order.
:::

The result is known in the field as a rule for testing a conjunction; the proof above is this lesson's. Apply the rule to a fictional ordering system and measure two things: expected spending, and how much of the development happens **after** technical doubt has ended. Doubt ends when no remaining part has a chance below 95%. That cut-off is invented, because the standard gives no number.

| Part | Cost | Chance of working | Cost ÷ chance of failing |
|---|---|---|---|
| payment | 30 | 70% | 30 ÷ 0.30 = 100 |
| delivery pricing | 40 | 80% | 40 ÷ 0.20 = 200 |
| reports | 60 | 98% | 60 ÷ 0.02 = 3,000 |
| screens | 90 | 99% | 90 ÷ 0.01 = 9,000 |

The rule says to follow the last column, from smallest to largest. Now work out expected spending in the two orders. The cost of each part is multiplied by the chance that the project is still standing when the part begins.

**Comfort first:** screens, reports, delivery pricing, payment.

| Part | Chance of reaching it | Expected spending |
|---|---|---|
| screens | 100% | 90.0 |
| reports | 99% | 60 × 0.99 = 59.4 |
| delivery pricing | 0.99 × 0.98 = 97% | 40 × 0.97 = 38.8 |
| payment | 0.97 × 0.80 = 78% | 30 × 0.776 = 23.3 |
| total | | 211 of 220 |

**Doubt first:** payment, delivery pricing, reports, screens.

| Part | Chance of reaching it | Expected spending |
|---|---|---|
| payment | 100% | 30.0 |
| delivery pricing | 70% | 40 × 0.70 = 28.0 |
| reports | 0.70 × 0.80 = 56% | 60 × 0.56 = 33.6 |
| screens | 0.56 × 0.98 = 55% | 90 × 0.549 = 49.4 |
| total | | 141 of 220 |

What is missing is what comes after the proof. In the first order, the last doubt is payment, which is also the last part: 0 is left. In the second, doubt ends with delivery pricing, and reports and screens are left: 60 + 90 = 150.

Both orders deliver the same system. Starting with the screens pleases people in demonstrations, costs 211 on average and leaves doubt to the end: when it finally goes, there is no development left to capitalise. Starting with payment and delivery pricing costs 141 on average, because failure, when it comes, comes cheap. And 150 of the 220 is spent after the proof.

Read the consequence in the right direction. **The order is good because it saves money and reveals failure early.** The larger asset is a side effect. If someone proposes reordering the project only to enlarge the asset, the sequence has stopped serving the project. The rule assumes independent chances and a project that is useless by halves. When single parts already have a use, the reasoning is different, and it is the subject of the next heading.

## One game, three balance sheets
What is "the asset" when a system has several parts? In October 2026, the IASB staff took this question public with a case [@iasb2026out, appendix B]. In January, a company approves a game with five features. The first two use known techniques. The third is only proven at the end of June. The game is released in October with those three. The last two are abandoned in December.

The document compares three ways of defining the unit. The amounts below are this lesson's: 10 a month on features 1 and 2 together, 10 on the third, 10 on the last two.

```svg alt="A year with three bands per view. In view A, the whole project, nothing becomes an asset. In view B, each feature, 125 enters. In view C, the smallest useful set, 70 enters, from July to mid-October" legenda="The same spending of 290 in three views. In each one, the first band is features 1 and 2, the second is feature 3, and the last is features 4 and 5. Green is what enters the asset. The dates come from the IASB case; the amounts are invented."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="24.0" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">Jan</text><text x="204.0" y="22" font-size="15" fill="#facc15" text-anchor="middle">proof</text><text x="309.0" y="22" font-size="15" fill="#c084fc" text-anchor="middle">release</text><path d="M204.0 30V266" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M309.0 30V266" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><text x="24" y="52" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">A. Whole project</text><text x="384" y="52" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">asset 0</text><rect x="39.0" y="58" width="270.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="71" width="270.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="84" width="330.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><text x="24" y="128" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">B. Each feature</text><text x="384" y="128" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">asset 125</text><rect x="39.0" y="134" width="270.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><rect x="39.0" y="147" width="165.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="160" width="330.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="204.0" y="147" width="105.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><text x="24" y="204" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">C. Smallest useful set</text><text x="384" y="204" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">asset 70</text><rect x="39.0" y="210" width="165.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="223" width="165.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="39.0" y="236" width="330.0" height="11" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><rect x="204.0" y="210" width="105.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><rect x="204.0" y="223" width="105.0" height="11" fill="#1f6b50" stroke="#34d399" stroke-width="1.5"/><rect x="24" y="276" width="16" height="14" fill="#1f6b50" stroke="#34d399"/><text x="48" y="289" font-size="15" fill="#e6edf3" text-anchor="start">enters the asset</text><rect x="200" y="276" width="16" height="14" fill="#3f2529" stroke="#fb8b8b"/><text x="224" y="289" font-size="15" fill="#e6edf3" text-anchor="start">stays in expense</text></svg>
```

- **View A, the whole project.** Features 4 and 5 stay uncertain until they are abandoned. Their doubt contaminates everything. Asset: zero, even with the game selling since October.
- **View B, each feature.** The first two go in from 15 January, and the third from 30 June. Asset: $90 + 35 = 125$. Yet nobody meant to sell the first two on their own.
- **View C, the smallest set that brings a benefit.** The first three form the unit, which is proven on 30 June. Asset: $20 \times 3.5 = 70$.

The staff lean towards the third, and warn that this is an initial leaning, with no decision by the board [@iasb2026out, paragraphs 34 to 38]. Its appeal is that it ties the unit to what management really intends to use. An architect will recognise the idea: it is the cut that teams call the first useful version.

The result is uncomfortable and instructive. Between zero and 125, no line of code changed, no date changed, no amount was hidden. **What changed is what was called one thing.** The decision about the unit comes before the six points, and almost never appears in the minutes. Put it in the minutes.

## Why a large unit is almost never ready
View A has a problem that grows with size. If the unit passes only when *all* the parts are proven, the chance for the whole is the product of the chances.

| Parts in the project | Chance that each one is already proven | Chance that all are |
|---|---|---|
| 1 | 95% | 95% |
| 4 | 95% | 81% |
| 8 | 95% | 66% |
| 20 | 95% | 36% |

Eight parts that are almost certain make a doubtful whole. The sum assumes independence, and parts of the same project tend to fail together, so the numbers show the direction and not the size.

Architecture enters here with an argument of its own. If the parts have clear contracts between them and can be used separately, each one can be a unit, with its own proof, its own date and its own life. If everything depends on everything, the accountants cannot separate what the engineers did not. **The boundary of the asset follows the boundary of the system.** Splitting only on paper, when the parts have no use of their own, does not pass: the test is the benefit that management expects, and not the shape of the diagram.

## A single rate ages in silence
Companies with hundreds of small projects look for a shortcut: find out once what fraction of spending is development, and apply the same rate every year. The table follows a company that spends 100 a year and uses 78% for ever. The work changes: with more systems to maintain, the real fraction of development falls to 58%. The capitalised amount is amortised over three years, starting the year after.

Each year's sum has three steps. The **excess** is 78 minus the real fraction. What **comes back** as an expense is a third of the excesses of the three previous years. The **effect on profit** is the excess minus what comes back. In year 4, for example: an excess of 78 − 66 = 12; (0 + 4 + 8) ÷ 3 = 4 comes back; profit is 8 higher than it should be.

| Year | Real fraction | Excess in the asset | Comes back as expense | Effect on profit | Undue balance |
|---|---|---|---|---|---|
| 1 | 78 | 0 | 0 | 0 | 0 |
| 2 | 74 | 4 | 0 | 4.0 | 4.0 |
| 3 | 70 | 8 | 1.3 | 6.7 | 10.7 |
| 4 | 66 | 12 | 4.0 | 8.0 | 18.7 |
| 5 | 62 | 16 | 8.0 | 8.0 | 26.7 |
| 6 | 58 | 20 | 12.0 | 8.0 | 34.7 |
| 7 | 58 | 20 | 16.0 | 4.0 | 38.7 |
| 8 | 58 | 20 | 18.7 | 1.3 | 40.0 |
| 9 | 58 | 20 | 20.0 | 0 | 40.0 |
| 10 | 58 | 20 | 20.0 | 0 | 40.0 |

```svg alt="Ten years. The bars for the effect on profit rise to 8, fall and reach zero in year 9. The line for the undue balance rises to 40 and stays there" legenda="Bars: how much the year's profit was higher than it should have been. Line: how much extra sits on the balance sheet. By year 9 profit no longer gives anything away, and the balance sheet is still wrong by 40."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M30 220H388" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="77" y="204.8" width="22" height="15.2" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="88" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="113" y="194.5" width="22" height="25.5" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="124" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="149" y="189.6" width="22" height="30.4" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="160" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="185" y="189.6" width="22" height="30.4" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="221" y="189.6" width="22" height="30.4" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="232" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><rect x="257" y="204.8" width="22" height="15.2" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="268" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><rect x="293" y="215.1" width="22" height="4.9" rx="2" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="304" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="340" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="376" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><polyline points="52,220.0 88,204.8 124,179.3 160,148.9 196,118.5 232,88.1 268,72.9 304,68.0 340,68.0 376,68.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="52" cy="220.0" r="4" fill="#fb8b8b"/><circle cx="88" cy="204.8" r="4" fill="#fb8b8b"/><circle cx="124" cy="179.3" r="4" fill="#fb8b8b"/><circle cx="160" cy="148.9" r="4" fill="#fb8b8b"/><circle cx="196" cy="118.5" r="4" fill="#fb8b8b"/><circle cx="232" cy="88.1" r="4" fill="#fb8b8b"/><circle cx="268" cy="72.9" r="4" fill="#fb8b8b"/><circle cx="304" cy="68.0" r="4" fill="#fb8b8b"/><circle cx="340" cy="68.0" r="4" fill="#fb8b8b"/><circle cx="376" cy="68.0" r="4" fill="#fb8b8b"/><text x="340" y="56" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">40</text><text x="30" y="28" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">line: undue balance</text><text x="30" y="50" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">bar: extra profit</text><text x="160" y="180" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">8</text><text x="358.0" y="206" font-size="15" fill="#6aaeff" text-anchor="middle">zero</text><text x="210" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">years with the same rate</text></svg>
```

Year 9 is the interesting one. Profit is right. Amortisation of the old excess cancels the new excess, and no alarm based on results goes off. The balance sheet, though, carries 40 that should not exist. There is a short sum for that size.

::: teorema The error that stays
If a company capitalises $x$ too much every year and amortises it in $n$ equal instalments from the following year, after $n$ years the effect on yearly profit is zero and the undue balance at the end of each year is $x(n+1)/2$.
:::

::: demonstracao
After $n$ years, each year receives $x$ of new excess and returns an instalment $x/n$ of each of the $n$ previous excesses, that is, $x$. The effect is zero. At the end of the year, the whole $x$ remains from the newest excess, $x(n-1)/n$ remains from the one before, and so on down to $x/n$. The sum is $\frac{x}{n}(1 + 2 + \dots + n) = x(n+1)/2$.
:::

With $x = 20$ and $n = 3$, it gives 40, as in the table. The lesson for whoever runs the controls is to look for the error where it lives: compare the rate in use with the real work, rather than waiting for profit to complain. The model is invented. The part on failures shows a bank that used 78% for more than a decade.

# linhas
## The six points, with the evidence each one calls for
Candeia's case treated the six points as one block. In real life, each one depends on a different person and is ready on a different day. **The date of the asset is the date of the last one.**

| Point in item 57 | The real question | Who knows | Evidence that holds | Weak evidence |
|---|---|---|---|---|
| (a) technical feasibility | has the hardest part already worked? | engineering | test of the risky part, with date and result | "the technology is well known" |
| (b) intention to complete | has someone with power decided to go all the way? | sponsor | minutes of approval | a card on the task board |
| (c) ability to use or sell | are there permissions, data, integration and people to operate it? | operations, security, legal | opinions with nothing pending | "we will sort it out later" |
| (d) probable future benefit | who will use it, and what changes? | the business | use measured in a pilot, a contract, a cost that goes away | estimated return with no source |
| (e) resources to complete | are money and people secured to the end? | finance | budget approved for the total | approval of the first phase |
| (f) measurable cost | can this software's spending be separated? | financial control | records by project and by nature | an allocation made in December |

Two of the points are deceptive. The third looks redundant and almost never is: a finished system that cannot go live for lack of an approval is not in a condition to be used. The fifth asks for the total. The standard accepts a business plan that shows the resources and the ability to secure them [@cpc04, item 61]. Funds released for three months of a twelve-month project prove three months.

On the fourth, internal use counts. If the software will not be sold, its usefulness has to be demonstrated [@cpc04, item 57]. The benefit can be a cost reduction [@cpc04, item 17]. And if it only works together with other assets, the group is assessed, through the concept of a cash-generating unit [@cpc04, item 60].

## What goes into the cost, hour by hour
Once the date has passed, there is still a sieve. Directly attributable spending goes in: services and materials used, and the pay and benefits of those who created the software [@cpc04, item 66]. Administrative and general costs not linked to preparing the asset stay out, as do training and **identified inefficiencies** [@cpc04, item 67].

Look at an invented week for one person on the team, after the date.

| Hours | What they did | Probable destination | Why |
|---|---|---|---|
| 16 | wrote the delivery module | cost of the asset | direct creation |
| 6 | tested the module | cost of the asset | test to check that it works |
| 5 | fixed a fault in another system, already live | expense | keeps what exists |
| 4 | department meetings | expense | not linked to this software |
| 3 | trained the customer service staff | expense | training |
| 4 | redid a screen because of a specification error | expense, if the inefficiency is identified | item 67 |
| 2 | studied an alternative for a future version | expense | research |

That is 22 hours out of 40. The same person, on the same project, in the same week. Anyone who multiplies a full salary by the number of months in the project is capitalising meetings, training and rework.

The rework row is the most delicate. Redoing things is part of learning, and almost all development redoes something. The word in the standard is "identified": when there is a recognised failure, with a name and a cost, it does not improve the asset. Turning this into a hunt for culprits destroys the information, because nobody records mistakes any more. Agree the rule beforehand and treat the row as data about the project, with no person's name on it.

## Once the system is live
Most of a program's life comes after its release, and the standard is sparing with it. Most later spending keeps up the benefit expected from the asset that already exists, and only on rare occasions does it enter the asset's value [@cpc04, item 20].

"Rare occasions" sounds odd to anyone who releases versions every week. The question that separates the cases is what the system does now that it did not do before. But this question has a practical difficulty, measured in another field.

Kim Herzig and two colleagues at Saarland University read, one by one, 7,401 task records from five open Java projects. The aim was to check the labels: is this really a bug fix, or is it an improvement? Of the records marked as bugs, 33.8% were something else, such as a new feature, documentation or internal reorganisation [@herzig2013, p. 392]. The two who did the classifying disagreed with each other on 340 of the 3,093 cases read twice [@herzig2013, p. 393].

The study is not about accounting, and open projects are not companies. It tests the raw material. If the split between maintaining and improving comes from the type marked in the task tool, it can be wrong a third of the time in the most common category. The three point to a cause that any team will recognise: in many tools, "bug" is the option already selected, and almost nobody corrects it later [@herzig2013, p. 396].

The consequence costs little to apply. Draw forty tasks a quarter. Two people classify them without seeing each other's answer. If they disagree a lot, the problem is the rule, and not the people. The exercises give the sum.

## When the improvement is a new asset
Suppose Candeia's system has been live for a year and receives three pieces of work, with invented amounts.

| Work | Cost | What changes | Probable reading |
|---|---|---|---|
| move to a newer version of the language | 30 | nothing the shop would notice | expense: it maintains |
| speed up the orders screen | 25 | the same, faster | expense, unless it opens a use that did not exist |
| sell to other bookshops, with separate accounts | 90 | a service that did not exist | candidate, with a new unit and new proof |

The third goes through the four gates again, from the start. Having passed once gives no free pass to what comes later. Was there a search for alternatives? That is research again. Was demand from other bookshops shown, or assumed?

The forgotten question is missing: did the work **replace** anything? If the old accounts module was switched off, its balance cannot stay on the balance sheet next to the new one. Professionals consulted by the IASB point to this as a real difficulty, because it is rare to know how much of the old amount belongs to the part that was replaced [@iasb2026jan, paragraph 22]. Whoever records cost by module from the start has the answer. Whoever recorded "project, 200" will be estimating.

## Until it is ready, it is tested every year
An asset already in use is tested when there is a sign of loss. An intangible **not yet available for use** is tested at least once a year, sign or no sign [@cpc01, item 10]. That makes sense: it is the period in which most money piles up and least is known.

CPC 01, the Brazilian standard aligned with IAS 36, also lists signs that the company has to consider, and several of them live in the technical area: an adverse change in the technological environment, an asset that becomes idle, a plan to discontinue the operation, and evidence *in an internal report* that performance is or will be worse than expected [@cpc01, item 12].

Read the last one slowly. A status report with a red light is, for the standard, a source of information about the value of the asset. If the project board says "late and with no solution" and the balance sheet says all is well, one of the two sheets is wrong. The link between them rarely exists by process. It exists when someone decides to create it.

## Software that belongs to another company
For software accessed by subscription, the 2021 decision of the IFRS committee says to look at what the configuration created. If the customer does not control what was configured and the activity produces no separate resource, there is no intangible asset. Additional code can be a different story, if the customer obtains the benefits and restricts others' access [@ifric2021]. The expense calendar for each type of contract is in [aula:capex].

The technical question that settles most doubts fits on one line: *if we cancelled the subscription tomorrow, what would still work in our hands?* A connector of your own, running on your own infrastructure, goes on existing, although it loses its usefulness. A rule written inside the supplier's screen disappears with it.

## Development that has no phases
The standard asks for the research phase to be separated from the development phase, and says to treat everything as research if that cannot be done [@cpc04, items 52 and 53]. The text was written with a staged project in mind. In short cycles, the team researches on Monday and builds on Wednesday.

Professionals consulted by the IASB reported three pains: saying when research ended, saying what "one asset" is, and tracking costs without detailed timesheets. Some audit firms saw a pattern: large companies tend to expense everything, and small ones to capitalise as much as they can [@iasb2026jan, paragraphs 18, 22 and 23].

In October 2026, the staff put three routes on the table.

| Route | How it works | Gains | Risks |
|---|---|---|---|
| A, by activity | asks of each task whether it is research or development | accepts research in the middle of the works | needs continuous and costly records |
| B, by phase, with guidance | sets a start for development and includes everything after it | a single decision per project | may capitalise research |
| C, without phases | only the six points remain | suits short cycles | gives judgement more weight and raises the risk of capitalising early |

The initial leaning is towards the third [@iasb2026out, paragraphs 49 to 59]. None of this is in force yet. A Brazilian company closing its 2026 accounts applies CPC 04 as it stands, with item 53 whole.

The United States has already changed its rule for internal-use software. The stages have left the text. Capitalisation starts when management has authorised the project and committed to paying for it, and when it is probable that the project will be finished and used. There is a brake: while there is significant development uncertainty, through untested novelty or requirements that are still changing a lot, the condition is not met. It applies to years beginning after 15 December 2027, with early adoption allowed [@iasb2026jan, paragraphs 9 to 11].

## Data and artificial intelligence go through the same gates
In January 2024, guidance from the Ministry of Finance on data as a company resource came into force in China. It invented no criteria: it applied the same points to data, including feasibility, intention, usefulness and measurable cost [@iasb2026dados, appendix A]. What changed was the invitation.

The result of the first year fits into three numbers. About 100 of the 5,400 listed companies recognised data on their 2024 balance sheets. The data came to between 1% and 2% of assets on average. And close to a quarter of the companies that recognised it **changed the amount afterwards** [@iasb2026dados, paragraph 31]. The numbers come from two surveys cited by the IASB, which we did not open. Even so, the share of corrections says something about how hard it is to answer "what is ours, what did it cost and what does it bring" when the resource is a table that changes every day.

With AI applications, the reported practice is to book an expense, because feasibility and benefit can only be demonstrated near the end [@iasb2026dados, paragraph 20]. It matches the model in the previous part: when doubt is the last thing to leave, almost nothing remains to be capitalised. Tuning someone else's model adds the question of control. If the contract ends, one company reported that it loses the model and keeps its own data [@iasb2026dados, paragraph 11].

## Tax has another calendar and another definition
Being an expense or an asset on the balance sheet does not settle tax on its own. Law 11.196, known in Brazil as the *Lei do Bem*, allows a company that meets the conditions to deduct, in the same period, spending on technological research and on developing innovation that tax law would class as an operating expense [@lei11196, article 17].

The definition is different too. For that law, innovation includes adding functions that bring incremental improvement and a real gain in quality or productivity [@lei11196, article 17, § 1]. The same work can be development for CPC 04, innovation for the incentive, both or neither.

The consequence for the technical team is practical: it will be asked for two similar records, with different questions, for different readers. It is worth designing a single log that serves both, with the date, the nature of the work and what was learned. Eligibility is for the tax specialists, who need to confirm the wording and the conditions in force that year.

## In a bank, the balance sheet gains and capital does not
A financial institution has one more reader, and that reader does not like intangibles. In Brazil, intangible assets are among the items deducted when capital is worked out [@cmn4955, article 5]. Capitalised spending improves the year's profit and is deducted from capital all the same. In the prudential sum, capitalising buys no time.

The European Union loosened this rule in 2020 and replaced full deduction of software with a prudential amortisation of up to three years, counted from the date on which it becomes available for use [@eba2020]. The choice of period shows distrust: three years is less than many core systems last. The regulator asks what that software would be worth if the bank failed, and the answer tends to be little.

For anyone designing systems in a bank, the question changes from "can we capitalise it?" to "who loses if we capitalise it and it goes wrong?". The British case in the next part answers.

# quebre
## A rate of 78% that nobody could explain
In November 2023, Royal Bank of Canada settled with regulators in the United States, Ontario and Quebec over how it accounted for the software it developed. The bank neither admitted nor denied the findings. The documents are public and describe the method in rare detail.

Large projects were assessed one by one. Small ones, estimated at up to 5 million Canadian dollars, went into a pool, and the bank capitalised **78% of the cost of all of them**. The reason was understandable: looking project by project would take too much work. By 2020 the pool held more than 1,200 projects and used up 600 to 700 million Canadian dollars a year [@sec2023, paragraphs 9 to 12].

Where did the 78% come from? From 2008 to 2016, from a division: salaries, benefits and professional fees over total cost, which also included rent, utilities and training. If the result came out near 78, the rate stayed [@sec2023, paragraph 15]. Look at what that sum measures. It says how much of the spending was *on people*. It does not say how much of those people's work was *development*. Planning and maintenance went into the asset because people did those too [@osc2023, paragraph 22].

In 2017 the bank began to carry out studies: a survey of those who worked on the projects and a sample of the projects. The settlement with the Ontario regulator lists what went wrong, and the list would do as a statistics exam [@osc2023, paragraphs 24 and 25]:

- When a survey answer did not match the internal idea of how much a given role should spend on development, the answer was **replaced** with another value.
- The sample had 27 to 45 projects a year, for a pool of more than a thousand.
- Maintenance and decommissioning projects were coded as development. When they turned up in the sample, they were taken out of it as outliers. Nobody went back to the pool to look for others like them.
- Cancelled projects stayed in the asset.

The second item can be fixed with more data. The first and the third cannot: every piece of data against the 78% was removed before counting. The study had no way to disagree with the rate. **A control that cannot give an uncomfortable answer is not a control.**

Now the proportions, which the regulators also record. There was no allegation of dishonesty, no evidence of harm to investors and no material effect on the financial statements. The bank corrected its processes before it knew of the investigation [@osc2023, paragraphs 32 to 39]. The payment to the United States was set at 6 million dollars, less whatever was paid in Canada [@sec2023, item IV.B]. It is a case of poor records, and not of fraud. That is why it is so useful: most companies reading this lesson are closer to it than to the WorldCom of [aula:capex].

Compare it with the fixed-rate model. A bank making billions a year in profit would not see the difference in its results. The error shows only to someone who compares the rate with the work.

## The system that never went live, and the capital that was already spent
In 2007, the UK's Co-operative Bank decided to replace its core systems. In 2013, it cancelled. An independent review, published in 2014, reconstructed the path.

The programme cost 349 million pounds up to cancellation. While it ran, the spending turned into an intangible asset. In 2012, with the programme paused, the bank wrote down 150 million. In mid-2013, on cancellation, another 148.4 million. The rest related to parts that were delivered and worked [@kelly2014, paragraphs 7.60 to 7.62].

```svg alt="A bar of 349 million pounds split in three: 150 written down in December 2012, 148.4 written down in June 2013 and 50.6 that remained, with parts delivered" legenda="Six years of spending in one bar. The two red parts add up to 298.4 million, recognised as a loss within six months. The green amount is the difference worked out by this lesson."
<svg viewBox="0 0 400 224" font-family="system-ui"><rect width="400" height="224" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">£349 million</text><text x="20" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">programme spending, 2007 to 2013</text><rect x="20" y="70" width="154.7" height="66" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="174.7" y="70" width="153.1" height="66" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="327.8" y="70" width="52.2" height="66" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="97.36389684813753" y="100" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">150</text><text x="251.26647564469914" y="100" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">148.4</text><text x="353.9025787965616" y="100" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">50.6</text><text x="97.36389684813753" y="122" font-size="15" fill="#fbb" text-anchor="middle">Dec 2012</text><text x="251.26647564469914" y="122" font-size="15" fill="#fbb" text-anchor="middle">Jun 2013</text><path d="M20 150v10H327.8v-10" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="173.9025787965616" y="182" font-size="15" fill="#fb8b8b" text-anchor="middle">recognised as a loss: 298.4</text><path d="M353.9 140v52" stroke="#34d399" stroke-width="2"/><text x="380" y="210" font-size="15" fill="#34d399" text-anchor="end">parts delivered</text></svg>
```

Six years of spending, six months of loss. Between the two, the warnings. The review lists seven outside assessments between 2008 and 2011, and all of them pointed to failings in scope, planning, governance or capability [@kelly2014, paragraphs 7.44 and 7.45]. The programme had three responsible executives in five years [@kelly2014, paragraph 7.29]. Reports to the board spoke of satisfactory progress in spite of the hiccups [@kelly2014, paragraph 7.50].

Set this beside the six points. Technical feasibility, ability to use, resources to complete: each outside assessment was evidence about one of them. CPC 01 names an unfavourable internal report as a sign of impairment. The review does not say that the accounting was irregular on this point, and we cannot say so either. The question that remains is one of process: *who, in that bank, had the task of taking the project report to the desk of whoever valued the asset?*

The case has a second floor. Since intangibles are deducted from capital, the asset was recorded in a service company of the same group, and not in the bank. At first, the bank deducted the amount anyway. In October 2010 it stopped deducting it, in a change that the review calls deliberate, made to ease capital in the short term [@kelly2014, paragraphs 11.23 to 11.27]. When the system died, the blow came all at once. The accounting regulator's review led the bank to redo its 2012 figures, and its main capital ratio fell from 8.8% to 7.4% [@kelly2014, paragraph 11.32].

The dissenting opinion deserves a place on the record. Some of the people interviewed thought that the programme had improved and was stopped too soon. The review contradicts them [@kelly2014, paragraphs 7.57 to 7.59]. There is no way to run history again.

## Down to zero in a day, with no technical assessment
Between 2007 and 2013, the BBC tried to build a system to produce and store programmes in digital form. It spent 125.9 million pounds, or 98.4 million after deducting what it received from a supplier that left. In May 2013, it closed the programme and wrote the assets down to zero [@nao2014, paragraphs 2.17 and 3.2 to 3.3].

The audit office recorded a detail that turns the previous case upside down. When it cancelled, the BBC **did not have** a technical assessment of whether the system could be completed, or of what that would cost [@nao2014, paragraph 2.17]. And something survived: an archive database, with about 5,200 registered users and 640 people a week. It cost 5.3 million a year to run, against 780 thousand for the old system, which had not yet been switched off [@nao2014, paragraph 3.7].

An asset worth zero that hundreds of people use every week sounds like a contradiction. It is not. Book value looks at the net benefit expected. A system can be used and, at the same time, cost more than it gives back. The auditors also warn that their review lasted four weeks and relied on other people's studies [@nao2014, paragraph 2].

Notice why everything fell together. The explanation given to Parliament was that much of what had been made could only be used if the whole were completed [@nao2014, paragraph 2.18]. That is view A of the game, lived out: one large unit in which nothing is worth anything until everything is. **Parts that work on their own are good architecture and also limit the loss.**

## What the three cases have in common
| | Royal Bank of Canada | Co-operative Bank | BBC |
|---|---|---|---|
| Where it failed | measuring what development is | the link between the warnings and the value | the unit, too large |
| Signal ignored | answers replaced, cases removed | seven outside assessments | simple deliveries taken for progress |
| What was missing | a rule that could give another number | someone to carry the warning | useful parts that stood alone |
| Source | settlements with regulators | independent review | public audit |

The BBC's entry in the "signal ignored" row comes from a precise finding: it delivered the most straightforward parts first, and they were not reliable indicators of what was left [@nao2014, paragraph 7]. It is the model's "comfort first", with real amounts.

Three cases do not prove frequency. They were chosen because a good public document exists, and that happens when something goes wrong. Companies where the process worked do not produce audit reports.

## Does capitalising do good or harm? It depends on what you compare
The literature on the effects is large and divided. The IASB's own review, of October 2026, describes the recent evidence as mixed [@iasb2026evid, paragraph 14].

| Study | What it compared | What it found | What it does not settle |
|---|---|---|---|
| Aboody and Lev, 1998 [@aboody1998] | software companies under the 1985 US rule | the capitalised amount moves with returns and later earnings | those who capitalise chose to |
| Mohd, 2005 [@mohd2005] | before and after the same rule, and capitalisers against the rest | a smaller information gap between investors | one rule, one country |
| Oswald, Ryu and Zarowin, 2026 [@oswald2023] | British companies required to change in 2005 | those that began to capitalise stopped cutting research to hit targets and invested better | the groups differ in industry and size |
| Motohashi, Takada and Tseng, 2025, cited in [@iasb2026evid, paragraph 57] | Japan, before and after capitalising was banned | without it, more patents, and patents that were cited less | we read the IASB's summary |
| Almaghrabi and others, 2024, cited in [@iasb2026evid, paragraph 63] | 311 British companies | the signal in the capitalised amount is weaker when the chief executive is overconfident; good governance makes up for it | confidence measured by the tone of the text |

The third is the strongest on cause, because the law changed, and not the company's wishes. It brings a result that goes against the usual suspicion. Required to capitalise, the companies went on managing their profit. The instrument changed: instead of **cutting** research, they began to **capitalise** a larger fraction [@oswald2023, p. 2-4]. Dressing things up on paper costs a company less than cancelling a good project. It is an awkward defence of capitalising: it improves investment because it offers a less destructive way of tidying the number.

One piece of data holds optimism back. In the survey of 39 countries, the companies that capitalise software tend to be larger, more indebted and to have incentives to hit earnings targets [@dionysiou2021, p. 6]. It is an association, gathered from databases. It does not say that the capitalised amount is false. It says that the reason for capitalising may not be the evidence alone.

Against this, David Johnstone and Stephen Penman argue that a capitalised amount informs only if the reader can judge the chance of error or bias. When doubt about the project is large, the asset can give too much confidence [@iasb2026evid, paragraph 61]. The two positions meet in one condition: capitalising is worth as much as the process that decides it.

## A result that lost a piece and had to be redone
There is a specific fear for people who work on projects: once capitalised, a bad project becomes harder to kill, because its death shows up as a loss on the books.

Nicholas Seybert tested this in 2010, in an experiment with MBA students. Those who had started the project persisted more with a bad one when the spending was capitalised, and the effect was larger among people attentive to their own image [@seybert2010]. The article also had a survey of executives. In 2015, the journal published a partial retraction, which withdrew that section [@seybert2015]. The reason was doubt about where the data came from.

In 2016, the author repeated the survey with 79 experienced executives. The answers went in the same direction: they think that management would be more likely to continue a failing project when it is capitalised. The new article warns that repeating the result does not vouch for the original data [@seybert2016].

How should you use this? The experiment still stands, with students and paper. The repeated survey measures executives' *beliefs*, and not decisions. The mechanism is plausible and moderately supported. What a company can do about it costs little: the person who decides to continue should not be the one who signed off the asset. Closing projects has a lesson of its own, [aula:matar].

## The decision nobody takes alone
The picture of a professional who reads the standard and applies it does not match what the interviews show. The treatment comes out of a conversation between those who prepare and those who audit, back and forth, and each side attributes part of the caution to the other. One of the preparers said that, in practice, the judgement stops being management's and becomes the auditors' [@mazzi2026, p. 22-23].

This does not make the result arbitrary. It makes the result sensitive to who is in the room and what they brought. A technical team that arrives with the test of the hard part, dated, changes the conversation. A team that is not invited leaves the other two negotiating about something neither of them has seen working.

## Who pays for the measurement
To separate hours, someone has to record hours. Detailed logging costs time and changes the working relationship: the same sheet that supports the asset can become a ruler for individual productivity. Three precautions reduce the harm. Record by project and nature, in half-day blocks. Agree in writing that the data will not be used to assess people. And do not let anyone know which answer pleases: the story of the 78% shows what happens when an organisation already knows the number it wants.

There is also an effect on prestige. If work that "becomes an asset" gets the applause, whoever keeps the system running looks like a cost. Maintenance goes to expense because it preserves a benefit that already existed, and not because it is worth less. The British bank's case ends with that bill: during the years of the programme, other improvements were put off while everyone waited for the new platform, and a backlog of overdue work was left on the old systems [@kelly2014, paragraph 7.63].

# agora
## One page that protects the date
The record below is Candeia's, with invented amounts in thousands of pounds. It fits on one page and is written on the day, by someone who saw the evidence.

| Field | Completed example |
|---|---|
| the unit, in one sentence | ordering system: order, payment and delivery. Reading suggestions stay out |
| why this unit | it is the smallest set the shop can use |
| date on which all the points had passed | 10 April |
| point that was ready last | (c), security opinion on payment |
| technical feasibility | payment and delivery pricing tested on 2 April; report in the repository |
| intention and resources | minutes of 28 March; budget approved up to the release |
| benefit | 300 orders a month taken by telephone; a pilot with two shops cut the time from 9 to 4 minutes |
| control | code belongs to the bookshop; the consultancy contract assigns the rights, clause 8 |
| how hours are separated | by project and nature, in half-day blocks |
| what would overturn this conclusion | refusal by the payment provider; cost to complete above 260 |
| who wrote it, who reviewed it, who decides | technical lead; internal audit; financial control |

The most useful field is the last but one. Written at the start, it says what will count as a sign of loss before anyone has a reason not to see it. When the provider refuses, the conversation about a write-down will already have an agreed trigger.

Do not use the page for small amounts: ask financial control above what value it wants to be told. And do not write it backwards. An April record created in December, dated April, is a false document. A December record that gathers evidence from April, with the date on which it was written, is honest, and the accountants decide what it is worth.

## The forty-minute conversation
The page works best when it comes out of a conversation. This one is invented, between Teresa, technical lead, Caio, from financial control, and Lívia, from internal audit.

**Caio:** Can we capitalise from February? Development started there.

**Teresa:** It started with the screens. The big doubt was payment, and it only ended on 2 April. I have the test report.

**Lívia:** What bad news could that test have shown?

**Teresa:** Refusals above 5%, or a response slower than three seconds. We got 1.2% and a second and a half. If it had gone badly, we would have changed provider, and the project would have slipped by about three months.

**Lívia:** So everything was ready in April?

**Teresa:** Security was missing. The opinion came out on the 10th. Without it, we could not take cards.

**Caio:** And the budget?

**Teresa:** Approved on 28 March, up to the release.

**Caio:** I will go with 10 April. What was spent before that is an expense, screens included. And the reading suggestions?

**Teresa:** We do not know whether they work. I will keep them out of the unit and tell you if that changes.

Notice three moves. Lívia's question, "what could have gone wrong?", separates a test from a demonstration for an audience. Teresa offers the date that *delays* the asset, because the question was about what was ready. And Caio says out loud who decides. Nobody asked Teresa to classify anything: she brought facts with dates.

## Five questions for Monday
1. **What rate or rule do we use to separate development from the rest, and how old is it?** If nobody knows where it came from, start there.
2. **Which switched-off system still has a balance in the asset?** Cross the list of shutdowns with the register. The Canadian bank began to assign two people to do this every month [@osc2023, paragraph 29].
3. **Which project has been capitalised for more than a year with nobody using it?** That is where the yearly test matters.
4. **Who takes a red report to whoever values the asset?** If the answer is "nobody", name someone.
5. **What became "one asset" in the last decision, and is it written down?**

## Exercises
::: exercicio 1. Gate by gate
Say at which gate each cost stops, if it does: (a) a security course for the team; (b) a customer list built by the company itself; (c) a comparison of three databases; (d) a module of your own, proven, but with no money secured to finish it; (e) fixing a fault in a system in use.
:::

::: solucao
(a) At control: the company does not control people or what they learned, and training is an expense by an express rule. (b) The text itself forbids it: internally generated customer lists are not recognised, because the spending cannot be separated from the business as a whole [@cpc04, items 63 and 64]. (c) At the phase: a search for alternatives is research. (d) At the proof, point (e): resources to complete. (e) At the cost: it maintains a benefit that already existed.
:::

::: exercicio 2. Redo the week
In the table of 40 hours, the person's pay with on-costs is 100 an hour. How much goes into the asset? How much would go in if the company capitalised their whole month, with four identical weeks? What rate should this team use?
:::

::: solucao
22 hours a week go in, or 2,200. Over four weeks, 8,800, against 16,000 if everything were capitalised: an excess of 7,200. The rate would be 55%.

The caveat is worth half the marks. One week of one person estimates nobody's rate. It shows the method. For the rate, you would need to draw weeks, people and projects at random, and repeat it when the work changes.
:::

::: exercicio 3. The error that does not show
A company capitalises 12 too much a year and amortises over five instalments from the following year. (a) What is the undue balance after many years? (b) In which year does the effect on profit disappear? (c) In year 10, the company finds the error and starts using the right rate. What happens to profit in the following years, if it does not correct the past?
:::

::: solucao
(a) $12 \times 6 / 2 = 36$. (b) In year 6: five instalments of earlier excesses add up to 12 and cancel the new excess. (c) The new excess becomes zero, but the old instalments go on: 12, 9.6, 7.2, 4.8 and 2.4, which add up to 36. Profit is *lower* than it should be for five years, and the team that fixed the process seems to have made results worse. That is why the correction has to be discussed with the accountants, who assess whether it is an error to be corrected backwards.
:::

::: exercicio 4. Two people, forty tasks
Ana and Bruno classify 40 tasks as development or maintenance, without seeing each other's answer. Both mark development on 22 and maintenance on 8. Only Ana marks development on 7. Only Bruno, on 3. Work out the plain agreement and the agreement beyond chance, $\kappa = (p_o - p_e)/(1 - p_e)$. What do you do with the result?
:::

::: solucao
They agree on 30 of 40: $p_o = 0.75$. Ana marks development on 29 of 40, or 0.725. Bruno, on 25 of 40, or 0.625. Chance would give $p_e = 0.725 \times 0.625 + 0.275 \times 0.375 = 0.556$. So $\kappa = 0.194 / 0.444 = 0.44$.

"They agree on 75%" sounds good, and a good part of it would come from chance. The next step is to read the 10 disagreements, and not to take the average. If 7 of them are small improvements to existing screens, a rule for small improvements is missing. Rewrite the rule, draw another 40 and measure again. The eligible rate lies between 62.5% and 72.5% depending on the person: until that shrinks, the company should not claim a rate with greater precision.
:::

::: exercicio 5. The order that reveals
A project has three parts and is only useful whole: A costs 50 and has a 90% chance; B costs 20 and has 50%; C costs 60 and has 60%. Find the best order and the expected spending. Then explain why the answer does not allow you to start with B if B depends on A.
:::

::: solucao
The ratios are: A, $50/0.1 = 500$; B, $20/0.5 = 40$; C, $60/0.4 = 150$. The order is B, C, A. Expected spending is $20 + 0.5 \times 60 + 0.5 \times 0.6 \times 50 = 65$. In the order A, C, B, it would be $50 + 0.9 \times 60 + 0.9 \times 0.6 \times 20 = 114.8$.

The proof swapped neighbouring parts freely. If B can only be built on top of A, the swap is forbidden. The technical way out is to build a throwaway version of A, enough to test B. That version is probably research, and it is still worth doing.
:::

::: exercicio 6. Qualifying question: the date at Bem-te-vi
Bem-te-vi is a fictional health insurer. In 2026 it built an appointments app. Invented amounts, in millions of pounds. Spending was 0.6 a month, all year. From June to November, 0.2 of that 0.6 went to triage by artificial intelligence, cancelled in November. The first version, without triage, went into use on 1 October. The departments bring versions that do not fit together:

- **Board**: the decision was taken on 1 January, at a meeting. Half the money was released then; the rest, on 15 June.
- **Engineering**: the integration with doctors' surgeries, the riskiest part, worked on 10 May, with a report.
- **Security**: the opinion on health data came out on 2 July. Without it, the app could not operate.
- **Timesheets**: 71% of the time is marked as development.
- **Internal audit**: reread 40 tasks. One person found 72.5% development, and the other, 62.5%.
- **Finance**: proposes capitalising from January, triage included, "because it was all one project".

Write the technical opinion for financial control: unit, date, amount with a range, treatment of the triage, what is still to be proven.
:::

::: solucao
**Unit.** Appointments and integration, which were used without the triage. Treating everything as one project has a cost that Finance did not see: under the whole-project view, doubt about the triage would prevent capitalising until the end. The triage is assessed separately, never passed the points and is an expense: $6 \times 0.2 = 1.2$.

**Date.** January will not do: feasibility, half the money and the opinion were missing. Nor will 10 May, because the money to complete was not there yet. Two defensible answers remain.

- *15 June*, for someone who holds that the opinion was probable and that the ability to use had already been demonstrated. They need to show in writing, with an earlier date, that the risk was low.
- *2 July*, for someone who holds that, with health data, not being allowed to operate means not having the ability to use. It is the safer reading when there is no earlier evidence.

**Amount.** Capitalising stops on 1 October. Spending on appointments in that interval is 0.4 a month, adding up to 1.4 from 15 June or 1.2 from 2 July, rounding off two days. Only the development share goes in.

| Date | At 62.5% | At 71% | At 72.5% |
|---|---|---|---|
| 15 June | 0.88 | 0.99 | 1.02 |
| 2 July | 0.75 | 0.85 | 0.87 |

Finance's proposal would give $9 \times 0.6 = 5.4$, more than five times the largest amount in the table.

**What is missing.** Resolve the disagreements in the 40 tasks. Check whether the hours include meetings and training. See the contract of whoever did the integration, for control. Agree with financial control on amortisation from 1 October.

**Answers that do not pass.** Choosing May because "it is the technical proof", without looking at the other five points. Using 71% without saying that two independent readings differ by 10 points. Capitalising the triage and writing it off in November, "since it comes to the same thing": the year's result would close equal, and the company would have declared feasible something it never demonstrated.

**Marking criteria.** Unit justified by use, 20 points. Date tied to the last point, with the alternative presented, 25. Triage separated, with a reason, 15. Amount with a range and the source of the rate, 20. Gaps and an owner for each, 10. Decision handed to financial control, without asking for a favourable answer, 10.
:::

## A research project that fits into a semester
**Question.** Do Brazilian companies that describe agile development in their notes capitalise a smaller fraction of software spending?

**Data.** Financial statements for 2021 to 2025 of listed companies, at the CVM, the Brazilian securities regulator. Choose 50 from technology, retail, finance and health. Collect additions to intangibles, technology spending when disclosed, and the text of the accounting policy.

**Method.** Have two people code the text: mentions short cycles, mentions item 57, says when capitalising starts, separates bought from built in-house. Publish the descriptive table before any regression. Complete it with eight interviews, four in accounting and four in engineering **at the same companies**, with the same question: "on what day did this system become an asset, and how do you know?".

**Threats.** Companies that write about agile methods may be those that invest more in technology. The IASB staff found it hard to tell from annual reports who uses agile methods, even when looking for it [@iasb2026jan, paragraph 30]. The comparison between the two interviews at the same company is the most original part, and it does not depend on sample size.

# lembrar
## What is being argued about now
**The rule may change, and it has not changed yet.** In November 2026, the IASB staff recommended two fronts in parallel: a targeted review of the recognition criteria in IAS 38 and better information in the notes. They also say that they found no appetite, among people who use balance sheets, for *more* recognised assets. What those people ask for is to be able to compare [@iasb2026nov, paragraphs 6 and 20]. A new discussion on software developed in short cycles is planned for early 2027 [@iasb2026out, paragraph 68]. These are staff recommendations. What counts is the standard in force.

**Recognise or explain.** One current wants to widen what goes on the balance sheet. Another wants to keep the gate and show more in the notes: how much was spent, on what, what was abandoned. The second has gained ground. For the technical team, that means questions about projects will also come from the reporting department, and with a deadline.

**Duty or choice.** On paper, whoever demonstrates the six points must recognise the asset. In interviews, those who prepare and those who audit describe something that looks like a choice. The two descriptions have lived side by side for almost thirty years, and neither has cancelled the other.

## Value on paper and real use, at a Brazilian university
A 2025 master's dissertation at the University of Brasília shows the problem from the side opposite to the banks: the asset that exists and does not appear. The university had 867 intellectual property protections, of which **312 were computer programs**, and 48 transfers of programs to third parties. On its balance sheets from 2018 to 2024, the recorded intangible referred mainly to *purchased* software [@fernandes2025, p. 40-42].

The author avoids the hasty conclusion. The missing record may come from the difficulty of separating research from development and of measuring the cost of each [@fernandes2025, p. 43]. He proposes a procedure for the university and uses a scale of technological maturity as support, without fixing a level at which capitalising begins [@fernandes2025, p. 5]. The IASB staff mention the same scale as possible additional information [@iasb2026out, paragraph 59].

The case pulls apart three things that usually travel together. Registering a program proves who owns it. Having someone use it proves usefulness. Knowing what it cost, and from what day, requires a process that nobody had a reason to create. It is a study of a single institution, and the procedure had not yet been put into practice and measured.

## Open problems, and how to investigate them
::: aberto Who abandons later: those who capitalised or those who booked an expense?
The evidence that capitalising traps a bad project comes from the laboratory and from opinion.
**Method:** follow software projects in the same company above and below the amount at which it starts to capitalise. The threshold is arbitrary, and the projects near it are alike.
**Data:** date of the first serious warning and date of closure.
**Threat:** teams may size a project to fall on one side of the threshold. Test for a suspicious build-up of projects near it.
**What would change the conclusion:** equal time between warning and closure on both sides.
:::

::: aberto Would two companies give the same project the same date?
We found no experiment in this search that measures this for software. Users of balance sheets report that the level of capitalisation varies a lot and that the reason is rarely clear [@iasb2026jan, paragraph 28].
**Method:** hand the same file, with six dated documents, to 60 professionals. Half also receive a written rule about the unit.
**Measure:** spread of the dates in the two groups.
**Threat:** a case on paper has no boss, no target and no audit.
:::

::: aberto What should be done with a system that learns by itself?
Professionals point out that, in AI applications, it is hard to separate development, improvement and maintenance when the system is adjusted all the time [@iasb2026dados, paragraph 18]. The IASB staff think that the difficulty is similar to that of software in short cycles, and not a case apart [@iasb2026dados, paragraph 36].
**Method:** take the history of a model in use, with the date and cost of each adjustment, and ask three accountants to classify it.
**What would change the conclusion:** if disagreement is much larger than for ordinary software with the same number of versions, the case is one apart.
:::

## What to take away
A company can depend on something and be unable to put it on the balance sheet. The difference is called control.

The date comes from the last proof, and not from the first good news. Whoever works to find out early what does not work saves money and, along the way, improves the evidence.

The decision about what counts as "one thing" changes the result more than the decision about the date. Write both down.

And the process that decides needs to be able to say no. A rate that no data can shift, a report that never reaches whoever values the asset and a record written backwards all share the same defect.

This lesson is not accounting, legal or tax advice. The treatment of a real case belongs to someone qualified, with the contract and the standard in force in hand.
