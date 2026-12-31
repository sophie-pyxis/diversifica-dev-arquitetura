# ideia
## Between the value and the rule there is a step, and the principle lives there
Almost every organisation has sentences that everyone approves and procedures that few people read. The principle sits between the two. It is general enough to serve cases that nobody foresaw and concrete enough to turn some of them down.

```svg alt="Four descending steps: value, principle, rule and check, each with the council's example" legenda="Go down the steps. Each is more exact than the one above and changes more often. The principle, highlighted, is the first that can turn a proposal down."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">more general, lasts longer</text><rect x="16" y="38" width="236" height="48" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="58" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Value</text><text x="28" y="77" font-size="15" fill="#e6edf3" text-anchor="start">respect people's time</text><path d="M38 88L53.8 110.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M59 118L57.6 105.5L47.8 112.4z" fill="#a9bdd3"/><rect x="60" y="94" width="236" height="48" rx="8" fill="#17202c" stroke="#facc15" stroke-width="4"/><text x="72" y="114" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Principle</text><text x="72" y="133" font-size="15" fill="#e6edf3" text-anchor="start">ask once</text><path d="M82 144L97.8 166.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M103 174L101.6 161.5L91.8 168.4z" fill="#a9bdd3"/><rect x="104" y="150" width="236" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="116" y="170" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Rule</text><text x="116" y="189" font-size="15" fill="#e6edf3" text-anchor="start">no repeated field</text><path d="M126 200L141.8 222.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M147 230L145.6 217.5L135.8 224.4z" fill="#a9bdd3"/><rect x="148" y="206" width="236" height="48" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="160" y="226" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Check</text><text x="160" y="245" font-size="15" fill="#e6edf3" text-anchor="start">compare the lists</text><text x="384" y="282" font-size="15" fill="#a9b7c6" text-anchor="end">more exact, changes more</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M270 62L314 118L358 174L388 230"/></circle></svg>
```

The table shows the same intention of the council of Vale do Ipê in five forms. Notice that each answers a different question. Swapping one for another is the most common mistake of anyone writing a first list.

| Form | At the council | Question it answers | What happens if it is missing |
|---|---|---|---|
| Value | Respecting people's time | What matters to us? | Nobody knows why the rule exists |
| Principle | Not asking again for what the council already knows | What do we prefer when two good options compete? | Each team decides by taste |
| Rule | The field "address" enters a form only with authorisation | What do we do in this exact case? | The principle has no teeth |
| Standard | The address follows the format of the national register | In what format? | The pieces do not fit |
| Objective | Reduce the enrolment form from 9 to 5 fields by June | How much, and by when? | Nobody knows whether there was progress |

::: definicao Architecture principle
A lasting preference, stated before the cases, that restricts the acceptable options in a set of decisions. It comes with the **rationale**, which makes it open to discussion, and with the **implication**, which says who will have to change and what that costs. A set of principles is useful when two reasonable people, faced with the same proposal, often arrive at the same answer.
:::

The last sentence is this lesson's choice. It turns "a good principle" into something that can be measured, and the part *Watch it unfold* shows how.

## Who defines it, and what changes from one definition to another
Borgers and Harmsen gathered 27 years of publications and found 15 different definitions of an architecture principle [@borgers2018, p. 614]. The differences have consequences.

- **Principle as a property of the design.** Greefhorst and Proper describe it as a normative statement about a property that the design must have in order to meet what is essential. Haki and Legner follow this line [@haki2021, p. 1338]. People who think this way write sentences about systems and data.
- **Principle as a limit on freedom.** In the same work, principles deliberately restrict the space of choice in order to reach expected results [@haki2021, p. 1338, 1349]. People who think this way ask which freedom is being removed, and from whom.
- **Principle as means and result together.** A dissertation at Radboud University, by van Boekel, concludes that the sentence must contain the approach **and** the effect it produces. If either is missing, the sentence becomes a rule, a target or a wish [@boekel2009, p. 86].
- **Principle as part of a set.** Borgers and Harmsen state that analysing a principle in isolation is of no use, because the effect comes from the combination [@borgers2018, p. 615].

On one point the literature separates two worlds. A scientific principle, such as gravity, holds by itself. A normative principle holds only if somebody looks after it, because it needs procedures in order to be followed [@haki2021, p. 1338]. "Data has an owner" does not describe how organisations are. It describes how somebody would like them to be.

## Where the list with name, rationale and implication came from
The founding reference is an article of 1990 about Star Enterprise, a company created by Texaco and Saudi Arabia's oil company. It inherited incompatible equipment and systems that did not talk to each other, and the team recorded the principles that guided the new architecture [@richardson1990]. The survey by Haki and Legner counts 18 principles in that case, in four layers, each with a statement, a rationale and implications [@haki2021, p. 1342].

TOGAF, twenty-one years later in the edition cited by that survey, brings 21 example principles with the same structure [@haki2021, p. 1342]. The official text of the standard requires registration to read, and that is why we describe it here through what these works say about it. The lesson [aula:prelim] shows at which point of the method the principles are agreed.

Haki and Legner compared the published lists. They removed repetitions and whatever was not a principle, and arrived at 45, which they grouped into eight families: integration, data consistency, standardisation, compliance, technology independence, modularity, reuse and usability [@haki2021, p. 1355]. "Ask once" belongs to the data consistency family, which includes capturing data a single time [@haki2021, p. 1348].

## Three things that dress up as a principle
The same study found, in the published lists, many sentences that do not work as principles, and separated them into three types [@haki2021, p. 1355]. The examples are this lesson's.

1. **The result in disguise.** "Reduce technology costs." It is the expected effect, not the choice that leads to it. Repair: ask "by doing what, and by not doing what?".
2. **The team practice in disguise.** "Review the architecture every quarter." It says how the architecture team works, not how services should be. Repair: move it to the working agreement.
3. **The technical standard in disguise.** "Use database X, version 15." It changes with the next contract. Repair: write down the reason that led to the product and keep the product in a separate list.

## The law has debated principles and rules for more than half a century
People who write architecture principles repeat, often without knowing it, a legal discussion. Three authors made it precise. We read Dworkin and Alexy through a Brazilian article that sets them out [@souzacruz2006, p. 50-53], and Humberto Ávila through that article and a critical review [@alvarenga2018].

**Ronald Dworkin, in the 1960s.** The difference lies in how each is applied. A rule works in an all-or-nothing fashion: if a will requires three witnesses and there are two, it is not valid. A principle has **weight**. When two of them clash, one yields in that case, and neither stops existing because of it.

**Robert Alexy.** A principle is an optimisation command: it orders something to be achieved as far as circumstances allow. In a clash, the task is to say under which **conditions** one prevails over the other. That condition, once written, begins to work as a rule.

**Humberto Ávila, in Brazil.** He rejects part of both. Rules can also yield to strong reasons, and so all-or-nothing does not serve to separate them from principles. The difference lies in what each norm describes. A rule describes a **behaviour**. A principle points to a **state of affairs** to be reached, without saying at once which behaviour leads to it [@alvarenga2018, p. 158-159]. Ávila adds a third kind, the postulates, which guide how to apply the other two, such as proportionality and reasonableness. The review disagrees with him on this point and finds the category unnecessary [@alvarenga2018, p. 160-161].

Each position leaves the council a tool.

| Author | The question he teaches us to ask | In "Ask once" |
|---|---|---|
| Dworkin | What weighs here, and what yields without dying? | The principle yields for allergies and still holds for the address |
| Alexy | Under which condition does one win? Can it be written down? | "When the data changes quickly and a mistake hurts somebody, ask again" |
| Ávila | Which state of affairs do we want, and which behaviours does it need? | We want nobody to repeat information; for that, look it up, keep it current and let people correct it |

Ávila's question is the best one for reviewing an architecture list. Take a sentence such as "data is shared" and try to describe the state of affairs and the behaviours. If only the state comes out, the implication is missing. If only the behaviour comes out, you have written a rule and called it a principle.

The loan has a limit. In law, a principle comes from an order with public authority, appeals and a duty to give reasons. In a company, it comes from a committee that can change it on Thursday. The word is the same, and the force is not.

## "Ask once" is already law in Brazil
The council in this lesson is invented, and its principle has a legal version. It is worth reading, because it shows a principle, a guideline and a rule dealing with the same idea.

| Text | What it says, in our words | Which step it is |
|---|---|---|
| Law 14,129 of 2021, article 3, XII | Requirements must be presented at once and in one go | Principle and guideline |
| Law 14,129 of 2021, article 3, XIII | No proof is required of a fact already proved by a valid document or piece of information | Principle and guideline |
| Law 14,129 of 2021, article 24 | Among the duties of the service provider: remove unnecessary requirements, including through interoperability | Duty |
| Decree 9,094 of 2017, article 2 | A federal body that needs a document held in an official database must fetch it there and may not demand it from the person, unless a law says otherwise | Rule, with a written exception |

The first two rows and the third are in the Digital Government law [@lei14129], and the last is in the decree that simplified federal services, as worded in 2020 [@decreto9094]. The decree applies to the federal executive. A local council has to check which norms bind it with whoever looks after its legal affairs.

Brazil's federal audit court points out that Estonia follows the same idea [@tcu2021, p. 6]. The part *Watch it unfold* tells what it cost, in Brazil, to go from the sentence to the service.

# imagine
## What the shoe rack teaches and what it hides
The shoe rule gets the essentials right. It has a reason that any visitor understands, costs something to those who live in the house and really does turn something away.

It hides three difficulties.

- **The person who buys the rack lives in the house.** In organisations, one group usually writes the principle and another buys the rack. The pruning team pays for the connection to the register, and the gain appears at the enrolment counter. The lesson [aula:ea] shows why this breeds resistance.
- **The visitor sees the rule being followed.** There are shoes by the door. An architecture principle lives in a document, and it can be broken for years without anyone noticing.
- **The house has one rule.** An organisation has ten, and one day two of them collide. What happens when the visitor wears an orthopaedic shoe that cannot come off? The reason helps: the worry was dirt on the floor, and a cover solves it. Someone who knows only the statement turns the visitor away. Someone who knows the reason finds the cover.

That last point is the best argument for writing the reason down. It serves to persuade, and it serves even more to decide the cases that the statement did not foresee.

# preveja
## Things look clearer to whoever wrote them
Before publishing a list, its authors usually predict that everyone will understand it in the same way. The evidence points the other way.

In a survey of professionals in the Netherlands, 20.8% of those who **created** the architecture said that principles and other prescriptions were open, always or frequently, to several interpretations. Among those who had to **use** them, the figure was 39.8% [@foorthuis2012, p. 142]. The difference was statistically significant.

There is a more direct test, carried out at that country's statistics office. Two researchers who knew the organisation assessed, each alone, whether a real project followed nine principles. They talked beforehand to agree the meaning of each. Of 21 comparable marks, only 3 coincided, fewer than chance would be expected to give. In 6 of them, one said "passed" and the other "failed" [@foorthuis2012, p. 105]. They were two people who worked there and studied the subject, with the same papers on the table.

## Four predictions to distrust
**"If everyone agreed in the meeting, the principle is good."** Total agreement is often a sign that the sentence takes nothing from anyone. Ask who will work more because of it.

**"More principles give more control."** The experts heard by Haki and Legner argue the opposite: few, so that they can be enforced and followed up [@haki2021, p. 1349]. It is the opinion of 26 experienced people, not a measured effect. We did not find, in this search, a study that says what the right number is.

**"The principle decides."** It narrows the options. The one who decides is still a person, and the part *Line by line* shows that even a group that agrees with the principle can reach answers that contradict one another.

**"People will break it out of ill will."** The same thesis gathered 134 publications on compliance. Part of that literature explains non-compliance through a calculation of cost and benefit. Another part explains it through norms that are confusing, too numerous or hard to find, and through a lack of capacity to follow them [@foorthuis2012, p. 165-166]. Before policing, it is worth asking which of the two stories is happening.

::: exemplo The opposite-sentence test
Write the opposite of the principle and ask whether a serious organisation could adopt it. The opposite of "Ask once" is "Always ask, to make sure that the data is current". A hospital may prefer that for allergies. So the sentence decides something. The opposite of "Put quality first" is "Do not care about quality". Nobody would sign it. The test is a tool of this lesson, with no study validating it. It catches emptiness and lets other defects through, such as a missing reason.
:::

# rodar
## A principle can be tested before it is published
The definition in the part *The idea* says that a good principle often leads different people to the same answer. That can be measured. Two people assess the same proposals, alone, and compare their answers.

Counting the matches is not enough. If both say "go ahead" almost every time, they will match a great deal by chance. **Cohen's kappa**, proposed in 1960 [@cohen1960], discounts that part. With $p_o$ as the proportion of equal answers and $p_e$ as the proportion expected by chance:

$$ \kappa = \frac{p_o - p_e}{1 - p_e} $$

The value 1 is total agreement. Close to 0 is what drawing lots would give. Below 0, people disagree more than chance.

The example uses 20 fictional proposals to the council, assessed by Lia and Caio. First they use "Treat residents well". Then they use "Ask once", with the implication and an example beside it.

| | "Treat residents well" | "Ask once" |
|---|---|---|
| Both say "go ahead" | 9 | 11 |
| Lia says "go ahead", Caio says "review" | 5 | 1 |
| Lia says "review", Caio says "go ahead" | 3 | 1 |
| Both say "review" | 3 | 7 |
| **Equal answers** | 12 of 20, 60% | 18 of 20, 90% |
| **Expected by chance** | 54% | 52% |
| **Kappa** | 0.13 | 0.79 |

Work out the first column on paper. Lia said "go ahead" to 14 of the 20 proposals, 70%, and Caio to 12, 60%. If each answered without looking at the proposal, both would say "go ahead" in $0.7 \times 0.6 = 42\%$ of cases and "review" in $0.3 \times 0.4 = 12\%$. The sum, 54%, is chance. Kappa is $(0.60 - 0.54)/(1 - 0.54) = 0.06/0.46 \approx 0.13$. In the second column, each said "go ahead" to 12. Chance is $0.36 + 0.16 = 52\%$, and kappa, $0.38/0.48 \approx 0.79$.

With the vague sentence, they agree on 12 out of 20 and kappa is 0.13. It looks like more than half, and it is almost all luck. With the worked sentence, they agree on 18 out of 20, and kappa rises to 0.79.

The numbers are invented. The jump, however, has a real parallel. At the statistics office of the Netherlands, the first assessment of a project by two people gave a kappa of −0.086, statistically the same as chance. The team then wrote operational definitions: what counts as following, what counts as breaking, in which document to look. A second project was assessed, and kappa went to 0.520, with 14 equal marks and no extreme divergence [@foorthuis2012, p. 105-106].

```svg alt="Agreement scale from 0 to 1. The first assessment sits slightly below zero, at minus 0.086; the second, at 0.520, inside the moderate band" legenda="The dashed line is what chance would give. The first assessment landed there. After the operational definitions, the point entered the moderate band and did not reach the substantial one."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="185" y="40" width="59" height="138" fill="#1b2f4a"/><rect x="247" y="40" width="59" height="138" fill="#173a30"/><text x="239.35" y="32" font-size="15" fill="#6aaeff" text-anchor="end">moderate</text><text x="251.75" y="32" font-size="15" fill="#34d399" text-anchor="start">substantial</text><path d="M20 178H376" stroke="#a9b7c6" stroke-width="2"/><path d="M58 40V186" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><path d="M368 172V186" stroke="#a9b7c6" stroke-width="2"/><text x="58" y="204" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="58" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">chance</text><text x="368" y="204" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="368" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">total</text><circle cx="31.3" cy="78" r="8" fill="#fb8b8b"/><text x="68" y="74" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">−0.086</text><text x="68" y="94" font-size="15" fill="#e6edf3" text-anchor="start">1st assessment</text><circle cx="219.2" cy="134" r="8" fill="#facc15"/><text x="205.20000000000002" y="130" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">0.520</text><text x="205.20000000000002" y="150" font-size="15" fill="#e6edf3" text-anchor="end">2nd assessment</text></svg>
```

::: limite Two projects, two people
It was a small study. The second project was a different one, the same people had already practised, and there was no comparison group. The author himself calls 0.520 moderate agreement and says that human judgement will not reach 1 [@foorthuis2012, p. 106-108]. He also warns that too much definition does harm, because nobody reads or remembers an excess of rules.
:::

## The result that contradicts the previous one
The story above suggests a lesson: define things in more detail and people will come to agree. One study points the opposite way, in another field, and it has to enter the account.

John and Valerie Braithwaite compared the inspection of nursing homes for older people in Australia and in the United States. Australia used 31 broad standards, of the type "the dignity of residents is respected by staff". The United States had passed 500 federal standards by 1986, and many teams checked more than a thousand, once the state ones were added [@braithwaite1995, p. 313, 320].

| Where | What was compared | Result |
|---|---|---|
| Australia, 50 homes | An independent assessor and the official team, on the same visit | A coefficient of 0.93 for the total score, before they conferred |
| Wisconsin, 20 homes | A state team and a federal team, about a month apart | Agreement on 8% of the 437 deficiencies cited |
| Tennessee, 21 homes | Two teams, one day apart | 25% of the first team's deficiencies were also seen by the second |

The figures are on pages 312 to 318 of the article [@braithwaite1995, p. 312-318]. The vague standards produced more agreement, and the exact ones less. The article calls this the **reliability paradox**: detailing one part of the norm can make the whole less reliable.

The explanation lies in the number of rules, not in precision itself. Faced with more than a thousand items, each team ends up checking the ones it knows. With a pharmacist on the team, pharmacy deficiencies appear. Whole items are forgotten. With 31, the team can sit down, go through them all, put together what each person saw and notice that information is missing about one of them [@braithwaite1995, p. 320-321].

The authors are careful. The samples are small, the two countries' methods differ, and they write that the hypothesis may be wrong. They also point out that agreeing is not being right: a shallow inspection can be very reliable and miss medication errors that the American one found [@braithwaite1995, p. 333-334].

How do the two studies fit together? They changed different things. At the statistics office there were nine principles, and the team clarified the meaning of each. In the United States, clarification arrived as **more items**. The reading of this lesson is as follows: detail the meaning, hold down the quantity and protect the conversation between assessors. What broke the agreement was not clarity. It was the list that nobody could get through any longer.

## How much information a principle carries
"Put quality first" approved all three proposals. There is a way of saying, in a number, that it did not help. If a share $p$ of the proposals receives "review" and the rest receives "go ahead", the average surprise of the answer, measured in bits, is:

$$ H(p) = -\,p \log_2 p - (1-p)\log_2 (1-p) $$

When $p = 0$, the answer was already known before the question, and $H = 0$. The principle informed nothing. In the example of the short text, "Ask once" sent 2 out of 3 for review, which gives 0.92 bits, close to the maximum of 1.

This does not mean that a principle should turn down half of everything. A principle may refuse little and be worth a great deal, if the few refusals prevent disasters, or if teams already follow it when preparing the proposal. The useful reading is as an alarm: if in a year it has never changed a proposal, neither at the table nor before it, take it off the list or rewrite it.

## Three companies, from the statement to the effect
The study by Haki and Legner followed three companies with more than 5,000 people and looked at the whole path: the principle, what it forced to change and what came afterwards [@haki2021, p. 1351-1353].

| Company | The principle | What it forced people to do | What the company reported |
|---|---|---|---|
| A, with several brands | Reuse parts of systems across brands | Find repeated functions and build a list of common modules | 294 common modules; app projects 70% faster |
| B, worldwide, with about 150 local heads of technology | Standardise processes and data | One worldwide system, single master data and an approval process | From 150 data centres to 4; about 3 billion dollars in savings over several years |
| C, with many repeated applications | Reuse and integrate | Eight domain owners, each with about 30 applications, and a common platform | Projects 40% faster and 50% cheaper, in an internal assessment |

The middle column tells the story. Companies B and C both wanted integration. Company B replaced everything with a central system. Company C kept its applications and placed a platform between them. The **same principle** led to two opposite architectures, because the starting point was different [@haki2021, p. 1351-1353]. Whoever copies another organisation's statement does not copy the implication, and that is where the work lies.

The second finding is that no principle acted alone. Standardising worked only with a process that enforced the standard. Reusing asked for systems split into modules. Integrating asked for consistent data [@haki2021, p. 1353, 1355]. A list that says "reuse" without saying "split into modules" asks for an effect and forgets its condition.

The figures come from the companies themselves. The part *Break it on purpose* says what they do not prove.

## From a sentence to a service: the price of "once" in Brazil
What happens when a whole country adopts our council's principle? Brazil's federal government lets us follow the path in public documents.

**The sentence existed.** The decree of 2017 and a law of 2018 already banned asking citizens for a document that the government itself holds [@tcu2021, p. 5].

**The counter went on asking.** In the audit judged in 2021, the federal audit court looked at the list of 4,217 services on the gov.br portal. The identity card was required in 1,350, and the taxpayer number, the CPF, in 1,160. The conclusion was that, despite the bans, the requirement was still excessive and recurrent [@tcu2021, p. 5].

**The implication had not been paid for.** The central office listed what was delaying the connections between systems [@tcu2021, p. 20]. The right-hand column is this lesson's.

| What was in the way | Which part of the principle was missing |
|---|---|
| The connection was seen as an improvement and given low priority | Those who lose time when it does not exist were not in the conversation |
| Agencies lacked qualified people | The implication had neither people nor money |
| Technical delays in the services pushed the connections back | The principle depended on another queue |
| The central team had little availability to help | Support was part of the implication |
| There was legal doubt about sharing | The exception and the limit were not written clearly |
| The data was of low quality | The premise "we already know" was not true |

**The common piece was built.** Conecta gov.br, launched in 2020, connects those who need the data to those who hold it. A decree of 2019 freed federal bodies from signing an agreement for each exchange [@conecta2026, p. 13]. A case study of November 2026 records 3.5 billion transactions since the start and 731 services supported by the platform [@conecta2026, p. 13, 22].

**The benefit is an estimate.** The same study reports R\$ 18.52 billion of economic benefit since 2020. It warns that these are potential gains, not reductions recorded in a budget [@conecta2026, p. 37]. The method lists repeated tasks that disappear, works out the time and multiplies it by average income or salary [@conecta2026, p. 38]. About two thirds of the total comes from a single query, the one for the CPF [@conecta2026, p. 39].

::: limite Who measured, and what was left out
The study was carried out by a consultancy, and opens with a presentation by the very office that created the platform. The savings calculator also belongs to that office. The sum assumes that each query replaced a task that somebody would have done. A query repeated three times in the same request may count three times. We found no independent evaluation comparing connected and unconnected services.
:::

The lesson for the council is direct. The statement cost an afternoon. What changed the counter was people, money, a common piece, a legal rule and somebody checking whether the requirement had left the form.

# linhas
## Each part has a service to provide
The four-part structure is repeated in almost all the material on the subject. What each part does when the discussion heats up is rarely explained.

| Part | The service it provides | How to tell whether it is good | At the council |
|---|---|---|---|
| Name | Being quoted from memory in the meeting | Somebody uses it without reading | Ask once |
| Statement | Separating what is accepted from what is not | The opposite can be written without sounding absurd | The council does not ask again for the person's own data that it already holds and uses for the same purpose |
| Rationale | Solving the case that nobody foresaw | It explains when the rule stops making sense | Each copy takes people's time and goes stale |
| Implication | Showing the price before the agreement | It has a team name, a deadline and a cost | Each service connects to the register; eight days per form, paid by the common budget |

The statement in the table differs from the one that opened the lesson. It gained "the person's own" because of the tree and "for the same purpose" because of the law. A good principle is rewritten after meeting real cases.

Borgers and Harmsen add pieces that the lists forget: the main action the principle asks for, the **preconditions** for it to work, control data such as authorship and version, and quality criteria for the set [@borgers2018, p. 615]. The precondition is the one most often missing. For "Ask once" it is: the register is right more often than the person would be when typing. If that is not true, following the principle makes the service worse.

## The statement always misses on one side
Every short sentence misses in two ways. It reaches cases it should not, and leaves out cases it should catch. The theory of rules calls this being over-inclusive and under-inclusive, and Kaplow separates that defect from the choice between deciding before or after [@kaplow1992, p. 557]. The rationale is what lets you see both.

| Case at the council | What the statement orders | What the rationale asks for | Defect |
|---|---|---|---|
| The tree's address | Review | Let it be asked: the council does not know | Over-inclusive |
| Confirming the address by phone, for every service | Nothing: it is not a form | Review: it takes the person's time all the same | Under-inclusive |
| Allergy, before the vaccine | Review, if already held | Ask: the data changes and a mistake is serious | Over-inclusive |
| Asking for a photo of a document that is in the register | Nothing: the photo is not a register field | Review: it is the same information in other clothes | Under-inclusive |

Filling in a table like this, with four cases, takes twenty minutes and improves the text more than an hour of debate about words. The over-inclusive rows show the exceptions that will come. The under-inclusive rows show where people will go around the principle, often without noticing. The second group tends to be forgotten, because nobody asks for an exception to do something the text does not forbid.

This also explains why lengthening the statement does not help. Each new word fixes one case and creates another. There comes a point where it is better to leave the statement short, keep the rationale clear and list the known cases beside it.

## When it pays to write beforehand, and when to decide case by case
The law has long discussed whether it is better to set an exact **rule** or an open **standard**. Louis Kaplow organised the discussion with an economic distinction: the rule is given content before people act, and the standard afterwards. "Do not exceed 55 miles per hour" is a rule. "Do not drive too fast" is a standard. The rule costs more to write. The standard costs more at each use, because somebody has to interpret it every time. So the more frequent the situation, the more the rule pays off [@kaplow1992, p. 557, 559-560, 577].

The reasoning can be adapted to architecture. The adaptation is this lesson's. Writing and teaching a rule costs $F$. Deciding a case with it costs $c_r$, and without it, $c_s$. The rule does not suit a share $m$ of the cases. Deciding case by case also goes wrong, in a share $\varepsilon$. Each mistake costs $h$. There are $n$ cases.

::: teorema From how many cases the rule pays off
Let $g = (c_s - c_r) - (m - \varepsilon)\,h$ be the gain per case. If $g > 0$, the rule costs less than deciding case by case exactly when $n > F/g$. If $g \le 0$, it does not pay off with any number of cases.
:::

::: demonstracao
With the rule, the expected total cost is $F + n\,(c_r + m\,h)$. Without it, it is $n\,(c_s + \varepsilon\,h)$. The rule costs less when $F < n\,(c_s + \varepsilon h - c_r - m h) = n\,g$. If $g > 0$, dividing by $g$ gives $n > F/g$. If $g \le 0$, the right-hand side is not positive, and $F$ is positive, so the inequality never holds.
:::

```svg alt="Two cost lines. Case by case starts at zero and rises quickly; with the rule starts at 40 hours and rises slowly. They cross at 10 cases" legenda="The solid line starts higher, because writing the rule costs 40 hours. It rises more slowly. After the yellow point, at 10 cases, the rule is cheaper."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="212" y="34" width="160" height="180" fill="#173a30"/><path d="M52 30V214H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 214.0L372 39.0" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="9 5"/><path d="M52 164.0L372 89.0" stroke="#34d399" stroke-width="4"/><circle cx="212" cy="126.5" r="7" fill="#facc15"/><text x="52" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="212" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="372" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="44" y="169.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><text x="44" y="216.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="20" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">total hours</text><text x="212" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">cases decided</text><text x="285.6" y="66" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">case by case</text><text x="365.6" y="148.0" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">with the rule</text><text x="292" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">the rule pays off</text></svg>
```

With invented numbers: writing and teaching costs 40 hours, a case discussed from scratch costs 6, and with the rule, 1. The rule fails in 10% of cases, discussion goes wrong in 5%, and each mistake costs 20 hours. The gain per case is $5 - 0.05 \times 20 = 4$ hours, and the rule pays off from the eleventh case. The council decides on forms every week, so it is worth it. For a decision that comes up once every two years, a short principle and a conversation are cheaper than a detailed rule.

The same sum says when a rule should die. The gain per case reaches zero when $m = \varepsilon + (c_s - c_r)/h$, which here gives 0.30. If more than 30% of cases call for a fair exception, the rule costs more than it helps, even once written. Long before that, exceptions that **resemble** one another already indicate that the text is wrong. That is the case of the pruning.

## A few simple rules can beat a complete manual
Psychology and strategy arrived, by paths of their own, at a defence of short rules.

Gigerenzer and Gaissmaier reviewed research on **heuristics**, strategies that ignore part of the information on purpose. The abstract of the review reports that, in some settings, ignoring information leads to more accurate judgements than weighing and adding everything. The example given is that of situations with low predictability and few cases to learn from [@gigerenzer2011]. The word that matters is "some". The same review treats as a question for research in which setting each heuristic works.

In strategy, Bingham and Eisenhardt studied what companies learn when they repeat a process, such as entering a new country. They learn simple rules, in an order: first those that say how to act, and later the more sophisticated ones. Over time the set becomes small on purpose and more strategic [@bingham2011]. We read the abstracts of these two works.

How much structure is right? Davis, Eisenhardt and Bingham built a simulation of organisations that have to seize opportunities with more or fewer rules. Two results matter here [@davis2009, p. 413].

- **The error is not symmetrical.** In general, it is better to err on the side of too much structure than too little. In the model, lacking rules costs more than having some to spare.
- **The less predictable the environment, the smaller the ideal amount of structure**, and the narrower the range that works. In a calm environment, many lists will do. In a turbulent one, few amounts of rule work out, and they need looking after all the time.

It is a computer model, with assumptions of its own. It helps to ask a question that almost never appears when principles are reviewed: "how predictable is our environment?". The council's forms are predictable, and can have rules. Helping people in a flood is not, and needs two or three principles that anyone can remember while standing in water up to the knees.

## Checking means asking four questions, not one
"Does the project follow the principle?" looks like a single question. Foorthuis and colleagues showed that there are four, and that confusing them explains part of the quarrels [@foorthuis2012, p. 101-103].

| Check | The question | The council's pruning |
|---|---|---|
| Correctness | Was the principle applied with the meaning it had? | Asking for the tree's address is not asking for the person's |
| Justification | Did it make sense to apply it, or not to apply it, here? | The exception is justified: the council does not know where the tree is |
| Consistency | Were the principles that go together applied together, without contradiction? | Whoever checks the register also respects the purpose |
| Completeness | Were all the mandatory ones looked at? | Nobody checked how long the photo is kept |

The second question brings the most useful idea. It also applies to those who **followed** the principle. Following a rule where it makes no sense is a defect, and the study calls it blind conformance [@foorthuis2012, p. 101-102]. A review that looks only for breaches will never find it.

## From the principle to the evidence, without losing the way
A principle does not check itself. Between it and the proof there are two steps, and each can betray the one before.

| Step | At the council | Where it tends to get lost |
|---|---|---|
| Principle | Not asking again for what is already known | |
| Derived rule | A form may not have a field held in the register, unless an exception is recorded | The rule compares field names, not meanings: the "address" of the tree and of the person look the same |
| Check | A program compares the list of fields with the register's, for each form published | The program sees the digital form and ignores the paper one |
| Evidence | Monthly report: repeated fields, open exceptions, expired exceptions | The report becomes a target, and somebody renames the field in order to pass |

The automated check is cheap and covers a lot. It answers only the completeness question and part of the correctness one. The other two call for conversation. Keep the link between the steps: when the derived rule becomes a nuisance, the team has to be able to go back to the reason and ask whether the rule still serves it. The lesson [aula:normacodigo] deals with the division between automated control and judgement.

## The exception is data, and the text can already include it
A principle with no foreseen exception produces two behaviours: hidden breaches or obedience that does harm. The Brazilian federal decree shows a better design. When the body cannot obtain the document from the official database, the proof may be a written declaration signed by the person, who answers for it if it is false [@decreto9094, art. 3, sole paragraph]. The system's failure does not go back to the counter. The way out is written, is cheap for the person being served and has a consequence for whoever abuses it.

It is worth separating three types of exception, because each calls for a different response.

- **Of time.** The licensing system does not check the register yet. It receives a date, an owner and a plan.
- **Of meaning.** The pruning address is something else. It should not be an exception: the statement needs to change.
- **Of conflict.** Social services do not share a family's situation. Another principle, or the law, prevails there. It needs a written boundary.

How many exceptions are too many? Write, together with the principle, the share of cases in which you **expect** an exception. Then you can work out when what is observed departs from what was expected. The table assumes 10% of expected exceptions and shows the number that chance would produce less than 5% of the time.

| Cases | Exceptions that call for a conversation | Chance | With one exception fewer |
|---|---|---|---|
| 8 | 3 or more | 3.8% | 18.7% |
| 20 | 5 or more | 4.3% | 13.3% |
| 40 | 8 or more | 4.2% | 10.0% |

For 8 cases, the sum fits on paper. The chance of no exception is $0.9^8 \approx 43.0\%$. That of exactly one is $8 \times 0.1 \times 0.9^7 \approx 38.3\%$. That of exactly two is $28 \times 0.1^2 \times 0.9^6 \approx 14.9\%$. Added together, they give 96.2%. That leaves 3.8% for three or more. For 20 and 40 cases, a spreadsheet with the binomial distribution does the same.

In 8 forms, 3 exceptions already call for a conversation. In 40, it takes 8. The sum assumes that cases are independent, which is rarely exact: three exceptions from the same department in the same month may have a single cause. Use the number as a bell, never as a verdict. Reading the **reasons** for the exceptions is worth more than counting them.

## Making it count without becoming the police
A normative principle needs somebody to look after it. This is often understood as policing. Foorthuis's review, with 134 publications, identified 45 tactics and organised them into four focuses [@foorthuis2012, p. 153, 167-168]. The council's examples are ours.

| Focus | The idea | At the council |
|---|---|---|
| Inducement | Those who follow gain something | The common budget pays for the connection to the register |
| Enforcement | Those who do not follow lose something | The form with repeated fields is not published |
| Assessment | Somebody looks, and the result is visible | Monthly report of repeated fields |
| Support | Those who want to follow are able to | The integration team helps to connect the form; there is a ready-made template |

The first two rows assume that people work out cost and benefit. The last assumes that they want to comply and cannot. The third serves both [@foorthuis2012, p. 167]. Before choosing, find out what is happening. Punishing people who have nobody to build the connection only produces a renamed field.

In the Dutch survey, 83.5% of people said that financial incentives or sanctions were never or seldom used to encourage compliance [@foorthuis2012, p. 135]. The organisation asks the project to pay for everybody's benefit and does not help to pay. The lesson [aula:ea] works through that sum.

## Two department heads quote the same sentence
On the same morning, Lia receives two messages about "Ask once".

**Anselmo, from Finance:** "We have 1,200 families entitled to a property tax exemption who don't apply, because the form demands proof of income. Social Care already holds that income. The principle says the council does not ask again for what it already keeps. Please confirm, in writing, that they are in breach."

**Dalva, from Social Care:** "Finance wants the income of the families we look after. The principle says *for the same purpose*. They told us what they earn in order to receive a benefit, and not for the tax office. Please confirm, in writing, that the request breaks the principle."

The sentence is the same, and both readings fit inside it. The numbers are invented. Notice what the two are asking for: neither wants a conversation. Each wants the person who wrote the sentence to declare the other at fault.

### What is at stake for each of them
Anselmo may end the year with a thousand families paying a tax they do not owe, and that troubles him for real. Dalva spent years persuading people who fear the State to say what they earn. If one of them thinks the information ended up at the tax office, the others will stop talking. Both are defending the same families.

Lia is no ordinary referee. She is the one who wrote "for the same purpose". And Finance pays for half of the team that connects the systems. If she sides with Anselmo, people will say it was the budget. If she sides with Dalva, they will say she is protecting her own text.

### Do trained readers take sides less?
Dan Kahan and colleagues put problems of statutory interpretation to 253 judges, 217 lawyers, 284 law students and 800 members of the public in the United States. On contested issues, the judges were divided by values, like the public. When interpreting the law, though, only the public's answers followed each person's values. Those of judges and lawyers did not. Those of students did, only a little less than the public's [@kahan2016].

The result gives some hope: the craft of reading rules seems to protect against taking sides. It also sets limits. The cases were invented for the study, the protection held for legal reasoning and not for other matters, and I read only the abstract. A judge does not depend on funding from one of the parties. Lia does. Experience with principles does not entitle her to think herself neutral. What she can do is make her reading open to checking.

### The answer that declares no winner
Lia answers both of them in the same message, in four parts:

1. **What the sentence decides.** The council should not ask for proof from someone who has already given it for the same purpose.
2. **What it does not decide.** Whether granting an exemption is "the same purpose" as granting a benefit. "I wrote those words and did not think of this case."
3. **Who decides.** The legal team says whether the law allows it. If it does, the three areas that signed the principle choose the reading, and it goes on record beside the statement.
4. **A way out to try.** Social Care asks the family at the next appointment: "would you like us to send your income band for the exemption?". The band goes, and not the amount.

There is a defensible alternative: Lia gives the ruling alone, the same day. It is quick, and the families may receive the money sooner. The price is becoming a court. From then on, each department would bring a quarrel in search of a verdict, and the principle would belong to whoever interprets it.

**The price of the choice she made.** The way out reaches only those who come back for an appointment, and some of the 1,200 will pay for another year. Anselmo leaves without the letter he wanted. Dalva will have to ask one more question at a crowded counter. And Lia has admitted, in writing, that her text has a hole in it.

::: exercicio Write the other side's reading
Choose a principle in your organisation that two areas use against each other. Write each one's reading, in up to three sentences, so that **the area itself** would sign it. Then write what the sentence does not decide and who should decide it.
:::

::: solucao
With "Buy before you build": the purchasing area reads "every new request starts with a market search, because keeping a system of our own costs money for years". The product area reads "we buy what is the same in any company, and working out delivery charges is what sets us apart". The sentence does not decide what counts as "the same". Whoever answers for the company's results decides, with one case from each side.

**Marking, from 0 to 5.** Each reading would be accepted by those who hold it (2, one per side). Neither uses "they only want" (1). It says what the text does not settle (1). It names who decides, and that is not the author of the answer (1).
:::

**One step up.** A principal is wary of a principle quoted against a person: it has stopped guiding choices and become a weapon. Her remedy is a short list of readings already decided, kept with the text. Those who lead can look further. The mayor signed the principle at the same ceremony where Anselmo was given a target for exemptions and Dalva a target for families supported, and never put the two together. The heads fight over the sentence because it is the only paper they both signed. A shared target, "entitled families who receive both benefits", would take away their reason to look for a referee.

## When two principles pull in opposite directions
The council has "Ask once" and "Keep the minimum". Home vaccination reveals the clash. In order never to ask about allergies again, the council would have to keep a piece of health data about the whole town. There are four known ways to deal with the conflict.

1. **Fixed order.** One principle always wins. It is predictable and cheap, and fails when the upper one gains very little and the lower one loses too much.
2. **Weight in the case.** You compare how badly each is affected. It is fairer and slower, and the answer depends on who does the weighing.
3. **Written boundary.** The text says where each one rules: "health data is kept only in the health service". It solves the clash that has already appeared and not the next one.
4. **Another option.** You look for a design that serves both. The vaccination team asks about allergies on the spot, because that data changes, and looks up the rest.

The fourth should be the first attempt. A conflict between principles is often a sign that there are only two options on the table.

The conflict is not a defect of a badly written list. The public list of an American university recognises in writing that the principle of sharing data will continually clash with that of protecting it, and says that neither may cancel the other [@northwestern]. Marosin, van Zee and Ghanavati report having found conflicting principles in practice and propose to represent them in a goal model, in which a program gives a warning when two of them push the same goal in opposite directions [@marosin2016].

Two pieces of guidance help to write the set. State the conflicts you already know, with their boundary. And limit the size: with 4 principles there are 6 pairs that may clash, and with 20 there are 190. Nobody checks 190 pairs.

## The group can agree with everything and contradict itself
Now the most surprising result of the lesson. Suppose that the council reuses a piece of data only when two conditions are true: **we already have the data** and **the purpose is the same**. Three people vote on the address for a new service.

```svg alt="Voting table. Ana: yes, yes, yes. Bento: yes, no, no. Clara: no, yes, no. Majority: yes, yes, no" legenda="Read each row: every person's answer is coherent. Now read the last one: the majority accepts both conditions and rejects the conclusion."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="146" y="24" font-size="15" fill="#d3dde8" text-anchor="middle">do we have</text><text x="146" y="43" font-size="15" fill="#d3dde8" text-anchor="middle">the data?</text><text x="242" y="24" font-size="15" fill="#d3dde8" text-anchor="middle">same</text><text x="242" y="43" font-size="15" fill="#d3dde8" text-anchor="middle">purpose?</text><text x="338" y="24" font-size="15" fill="#d3dde8" text-anchor="middle">reuse</text><text x="338" y="43" font-size="15" fill="#d3dde8" text-anchor="middle">it?</text><text x="12" y="82" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Ana</text><rect x="104" y="56" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="146" y="82" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">yes</text><rect x="200" y="56" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="242" y="82" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">yes</text><rect x="296" y="56" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="338" y="82" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">yes</text><text x="12" y="130" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Bento</text><rect x="104" y="104" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="146" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">yes</text><rect x="200" y="104" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="242" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">no</text><rect x="296" y="104" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="338" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">no</text><text x="12" y="178" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Clara</text><rect x="104" y="152" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="146" y="178" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">no</text><rect x="200" y="152" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="242" y="178" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">yes</text><rect x="296" y="152" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="338" y="178" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">no</text><text x="12" y="238" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Majority</text><rect x="104" y="212" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="4"/><text x="146" y="238" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">yes</text><rect x="200" y="212" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="4"/><text x="242" y="238" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">yes</text><rect x="296" y="212" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="4"/><text x="338" y="238" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">no</text><path d="M12 206H384" stroke="#facc15" stroke-width="2"/></svg>
```

The majority says that the data exists. The majority says that the purpose is the same. And the majority says that it should not be reused. Each person was coherent. The group was not: it accepts both conditions and rejects the conclusion they compel.

In legal theory the phenomenon is known as the **doctrinal paradox**, observed in courts with several judges. List and Pettit showed that it does not come from bad luck with majority voting [@list2002, p. 92-93, 97-99].

::: teorema List and Pettit, in words
Consider a group that judges at least two propositions and their conjunction. No voting procedure manages, at the same time, to: accept any combination of coherent individual opinions; treat all people equally; decide each question by looking only at the votes on it, by the same criterion for all; and always guarantee a complete and coherent collective result [@list2002].
:::

::: demonstracao
We show here the majority case with three people, which is the one in the figure. The general theorem is in the article. Ana accepts both conditions, and therefore the conclusion. Bento accepts only the first. Clara accepts only the second. Each set is coherent. The first condition has the votes of Ana and Bento, and the second those of Ana and Clara: both pass by 2 to 1. The conclusion has only Ana's vote and loses by 1 to 2. The group accepts both conditions and rejects their conjunction, which is incoherent. So majority voting, question by question, fails in this case.
:::

The practical consequence is that the committee has to choose **beforehand** what will be voted on. If it votes on the conditions, the decision follows from them, and the recorded reason is true. If it votes on the conclusion, the decision reflects the will of the majority, and there is no reason that the majority supports. For a group that promises to justify its decisions by principles, voting on the conditions is more faithful to the promise. The price is accepting, at times, a conclusion that the majority would reject.

One sign that this has happened: the minutes say "approved" and, when it comes to writing the reason, nobody agrees on the wording.

## The limit that no internal principle removes
"Ask once" has a built-in risk. Read in haste, it becomes "if we already have it, we can use it". Brazil's Supreme Court dealt with this point in 2022, when it judged the federal decree on data sharing. The court kept the decree with a binding reading: sharing personal data between public bodies requires a legitimate, specific and explicit purpose, compatibility with the purpose that was stated and a limit to the minimum necessary, besides the other guarantees of the data protection law and publicity about what is shared [@stf2022].

In architectural terms, there is a hierarchy. The law stands above the principle, and the house principle operates only within what the law allows. Write this into the list, so that nobody uses "Ask once" as an authorisation. The four questions for each field are in [aula:lgpd]. The text here does not replace the guidance of whoever looks after legal affairs.

# quebre
## What remains to be proved
Principles are recommended in almost every architecture method. The proof that they improve results is much smaller than the confidence with which they are recommended. Borgers and Harmsen, who spent years on the subject, wrote in 2018 and repeated in 2019 that empirical evidence of the effect of architecture principles is lacking [@borgers2018, p. 607; @borgers2019, p. 534].

The most complete study we read, by Haki and Legner, deserves to be read with its limits in view.

| What the study offers | What it allows us to conclude | What it does not allow |
|---|---|---|
| 26 experts, with 10 years of experience on average, recruited at a conference and in professional groups [@haki2021, p. 1342] | What practitioners consider useful | That it is useful: 25 of the 26 already used principles |
| Three large companies, with 12 interviews [@haki2021, p. 1343] | How a principle becomes a change, step by step | How often that happens |
| Company B with about 3 billion dollars in savings, after several years [@haki2021, p. 1351] | That the case is large | That the principle was the cause: there was also a new worldwide system and a 200 million contract |

The companies were chosen **because** they had a long history with principles. That is a good criterion for understanding the mechanism, and a poor one for knowing whether it usually works. Those who adopted principles and gave up do not appear.

The study itself offers a more careful reading, worth keeping. The principle is the **means**. The implication is the **way**. The rationale is the expected **end** [@haki2021, p. 1350]. If the implication does not happen, the principle does not reach the end, however good the statement may be.

## A public list, read with a magnifying glass
Northwestern University, in the United States, publishes the architecture principles of its administrative systems area. It is a gesture of transparency, and that is why we can learn from it. The critical reading is this lesson's, and many lists have the same problems, because they use sentences that circulate among organisations.

| What the page says, in short [@northwestern] | What the test shows |
|---|---|
| Applications are user-friendly | The opposite would have no defenders. It does not separate proposals |
| Decisions seek the maximum benefit for the whole organisation | It decides only if somebody says how to measure. Two areas can invoke it against each other |
| Applications do not depend on a specific technology | It has a serious opposite: taking full advantage of what one supplier offers. It refuses something and has a price |
| A conflict with a principle is resolved by changing the initiative | It admits no exception |
| Standards will be followed, unless there is a compelling business reason, with a process for exceptions | It admits exceptions |

The last two rows come from the same page. The first says that the initiative always gives way. The second provides for exceptions. The reader does not know which one applies. The slip is common when principles are gathered little by little, and only the consistency check finds it.

## When the principle arrives late or vague
Van Boekel's dissertation examined the principles of a Dutch financial services company, Stater, and the project that was supposed to follow them. The texts included no impact, motivation or conflicts. The work reports that the detailed versions were not ready when a large project began, that there was too much room for interpretation and that the lack of concrete guidance led the integration team to redo work, with delay and cost [@boekel2009, p. 87-89].

The author is cautious. The dissertation says that it is hard to know how much of the problem better wording would have prevented. What remains is an order of work: a principle detailed after the contract becomes a demand, not guidance.

Another finding is uncomfortable for people in the field. In the case studied by Kotusev, Kurnia and Dilnutt, principles were used almost only among architecture professionals, and did not build a bridge to the business [@kotusev2023, p. 7]. It is a single case. Even so, the question is worth asking: in your organisation, has anyone outside technology ever quoted a principle?

## The same principle in different houses
A list that worked in one organisation may not work in another, and the difference does not always lie in the text. Stephan Aier studied, with questionnaire data, how principles are grounded, managed and supported by guidance. The abstract reports that all the relations between these mechanisms and the effect of principles were significantly moderated by the **culture of the organisation** [@aier2012]. To moderate means to change the strength of the relation: the same practice helps more in one place than in another. We did not have access to the full text, and for that reason we do not describe the direction of each effect.

There is a practical version of this idea. Imagine the principle "Ask once" in two places.

- **Where people follow what is written.** The risk is blind conformance. Pruning would start to use the person's address, because "we are not allowed to ask again". This place needs explicit permission to ask "does it make sense here?".
- **Where people trust those they know.** The risk is the corridor agreement. The exception exists, everyone knows, and nobody recorded it. This place needs recording to take two minutes and bring no punishment.

Both portraits are this lesson's, and neither describes a country or a type of person. The same organisation may have both on different floors. The question to ask before copying a list is: "what do people here do when a rule gets in the way?".

## The traps of governing by principles
Financial regulation lived through a similar experiment. In the 2000s, the British regulator began to prefer principles to detailed rules. Julia Black studied this turn and described seven paradoxes [@black2008, p. 3-5]. Five of them appear in any architecture committee. The right-hand column is our translation.

| The paradox | In architecture |
|---|---|
| Principles are general, and in time receive very specific interpretations | The committee's minutes become the real rulebook, and only the longest-serving know it |
| They give freedom, and uncertainty makes people conservative | The team copies the last approved project, even when it does not fit |
| They give flexibility to those who supervise, who also become conservative | The committee avoids deciding and asks for one more document |
| They leave room for internal control, and overload it | Those who most need guidance are the teams with the fewest people to interpret |
| They help to create trust, and work only if it already exists | Where there is fear, everyone asks for an exact rule, for protection |

Black's conclusion is not to go back to rules. She observes that many of these problems also appear with detailed rules. What reduces them is the relationship between those who write and those who apply [@black2008].

::: debate Flexible principles or exact rules?
Kaplow would give an answer about cost: it depends on how many times the case is repeated [@kaplow1992]. Black would give an answer about relationships: it depends on having the trust to interpret together [@black2008]. Foorthuis and colleagues would give an answer about measurement: it depends on two people reaching the same judgement, and that improves with operational definitions up to a point [@foorthuis2012, p. 107-108].

The three combine into a sequence. Start with the principle and examples. Watch the cases. When one type of case keeps coming back, turn it into a rule, linked to the principle it came from. Keep the principle for what is rare and new.
:::

## Medicine adopted four principles, and the criticism serves us
No field uses principles in decisions as serious as medicine does. The public starting point is the Belmont Report, from the United States, which deals with research on people. Among the injustices of the past it cites the Tuskegee study, in which poor, rural black men were denied an effective treatment so that the syphilis research would not be interrupted [@belmont]. The report explains why a list of rules would not be enough: rules do not cover complex situations, at times they clash and they are difficult to interpret. It proposes three broad principles: respect for persons, beneficence and justice.

Beauchamp and Childress spread a version with four for the whole of biomedical ethics: autonomy, non-maleficence, beneficence and justice. It is taught in health courses all over the world. Three criticisms of it apply to any architecture list.

**The principles may be no more than chapter headings.** Clouser and Gert, who called this practice principlism in order to criticise it, say that the principles do not guide action. They would be names for collections of matters to consider, with no systematic relation to one another, and the conflicts would have no solution because there is no common theory underneath [@clouser1990]. An architecture list with "security", "agility" and "cost" suffers from the same trouble.

**People value them and do not use them.** A study of 2012 measured participants' preference among the four principles and then presented dilemmas. On average, they preferred doing no harm. That preference was not related to what they judged right in each case [@page2012]. These were written scenarios, not real care.

**The consensus behind them may not exist.** Christen, Ineichen and Tanner asked 317 medical students and professionals to rate how moral 14 values were. Those linked to the four principles received lower ratings than others on several dimensions, which goes against the idea that they express a morality shared by all [@christen2014]. The study's suggestion is a beautiful one: they would work as **bridges** between moral and practical considerations.

We read all three works through their abstracts. Together, they suggest a test of use: take ten decisions from the last year and ask whether anyone could rebuild them from the principles. If not, the list is an index of subjects. An index is useful for not forgetting anything, and misleads when it is presented as a criterion.

## A principle that aged in public
The internet has written architecture principles, and the document that gathered them in 1996 opens with a rare warning: some that seemed untouchable had already been abandoned, and others, sacred at that moment, would be too. The principle of constant change is perhaps the only one that will survive [@rfc1958, section 1].

The most instructive case is the robustness principle, which guided protocols for decades: be conservative in what you send and liberal in what you accept. It had a clear reason. Specifications were imperfect, and it was more important to get the network running than to perfect the text. Many people credit it with part of the internet's success.

In 2023, the Internet Architecture Board published a review. Silently accepting what arrives wrong, the document says, is no longer considered best practice in all scenarios [@rfc9413, section 2]. The damage is slow. One program sends something outside the standard, and the others tolerate it. The defect spreads, becomes the standard in fact, and whoever arrives later has to imitate the defect in order to talk to the rest [@rfc9413, section 4]. The principle that helped the network to be born began to make it harder to maintain.

Notice what changed. The statement was the same. The **rationale** had a hidden premise, that programs already installed could not be updated. When updating became feasible, the rationale lost part of its force. The document is careful: where programs cannot be updated, the new guidance does not apply [@rfc9413, section 3].

Three signs of ageing come out of this story:

1. **The premise of the rationale is no longer true.** You can only notice this if it is written down. That is what the precondition field is for.
2. **Following the principle creates work for those who arrive later**, while those who wrote it feel nothing.
3. **People quote it to end the conversation**, and nobody remembers the problem it solved.

The review took decades and was carried out in full view, by a group with the legitimacy to do it. An organisation has to answer the question beforehand: who can change a principle here?

| Who | May | Why |
|---|---|---|
| Anyone who applies it | Ask for a review, with a case | They are the first to notice that it has aged |
| Those affected who do not apply it | Be heard before the change | They often pay for the implication |
| The group that looks after the list | Propose new wording and test it | They see the whole and the conflicts |
| Whoever answers for the organisation | Approve, with a date and a reason | The change takes freedom from somebody |
| Nobody | Alter it in silence | Old decisions quote the old text |

The table is this lesson's proposal. The last row is the one most often broken: keep the versions, so that people know which one was valid on the day of each decision.

## The harm of a rule with no principle above it
The most serious case we found happened in the Netherlands, and deserves to be read by anyone who likes exact rules.

The country paid a childcare allowance in advance and checked afterwards. The law said that, if there was an amount to return, the person owed the whole of the recovery. The tax administration read this as all or nothing: without proof of part of the spending, the family returned the allowance for the **whole year**, even when acting in good faith. There were cases of about 30 thousand euros a year, with several years added up, because of much smaller differences [@veneza2021, p. 4-5].

The Venice Commission, an advisory body of the Council of Europe, examined the case at the request of the Dutch parliament. Its report records that the approach was not softened by any proportionality test or by a clause for cases of excessive hardship, and that the risk had been pointed out when the law was made [@veneza2021, p. 5]. The choice of whom to investigate used an automated risk model, which had citizenship among its indicators. The data protection authority concluded that discriminatory data had been used [@veneza2021, p. 4, 6].

Between 25 and 35 thousand people were classified as having acted with malice or gross negligence. In 94% of those cases, the classification was not justified [@veneza2021, p. 6]. In October 2019, the highest administrative court changed its reading **of the same law** and began to apply general principles of good administration and proportionality. In January 2021, the government fell [@veneza2021, p. 6].

The text of the law was the same on the eve of the 2019 ruling and on the day after it. What changed was having, above the rule, a principle able to ask whether the result made sense. The parliamentary committee wrote that the principles that should have protected people were argued away for years [@veneza2021, p. 7].

For those who design systems, three questions remain to be asked before automating a rule. What happens to someone who made a small mistake in good faith? Who, with a name and authority, can say that the result is absurd? How many people have to complain before somebody looks at the rule, and not at the person? The report warns that it did not investigate causal links between isolated facts. The system did not create the rule. It made it possible to apply it to many people, quickly and without conversation.

## Who pays for other people's principle
"Ask once" looks good for everyone. Look again, from the side of those who are left out.

- **An error spreads.** If the address is wrong in the register, it is now wrong at the school, at the health centre and in the pruning. Before, each counter corrected its own. The principle needs a visible way for the person to correct the data once, and to see the correction reach everyone.
- **Those who are not in the register vanish.** People with no fixed address, newcomers or those who avoid the state out of fear may be turned away by a system that "should already know". The Digital Government law keeps face-to-face service among its principles, according to the public and the service [@lei14129, art. 3, XVI].
- **Data changes hands without notice.** The convenience of not filling in a form has another side: the person does not notice that the information has travelled.
- **Power shifts.** Whoever controls the register begins to decide what counts as a valid address, a valid name, a family. That is a choice about people, made in a technical meeting.

A list of principles written only by those who do not pay the price tends to call "implication" what is, for somebody else, a loss. Invite those who work at the counter and those who are served there before closing the text.

# agora
## A routine for writing four principles that work
1. **Gather 15 real decisions** from the last year that caused discussion. Without them, the list comes out of published lists.
2. **Look for the preference that repeats.** What would have shortened three of those discussions?
3. **Write the statement and its opposite.** If the opposite is absurd, start again.
4. **Write the rationale from the side of whoever feels the problem**, not of whoever writes the rule.
5. **Write the implication with name, deadline and cost**, and ask each person named whether they accept it.
6. **State the precondition and the boundary** with the law and with the other principles.
7. **Test it.** Two people who did not take part assess the 15 decisions, alone. Work out kappa and talk about the divergences.
8. **Add two examples**, one that goes ahead and one that is reviewed.
9. **Set the review date** and what brings it forward: similar exceptions, a precondition that no longer holds, a year without changing a single proposal.

Step 7 is the one that almost nobody takes and the one with the best evidence of them all, small as it is [@foorthuis2012, p. 105-107].

When not to write principles: if the organisation cannot yet follow any, start with a single joint decision. If the decision is unique and will not come back, record the decision.

## A principle filled in
| Field | Text |
|---|---|
| Name | Ask once |
| Statement | The council does not ask again for the person's own data that it already holds and uses for the same purpose |
| Rationale | Each repeated request takes time and creates a copy that goes stale |
| Implication | Each service checks the register. Rute's integration team connects two forms a month. The common budget pays |
| Precondition | The register is right for at least 95 of every 100 addresses, measured by sample every quarter |
| Boundary | It does not authorise a new use of the data. Health data stays in the health service |
| Goes ahead | Enrolment shows the address and asks "is this still correct?" |
| Is reviewed | The summer fair asks for a taxpayer number, which the service does not use |
| Exception | Requested in writing, with a reason, an owner and an end date |
| Review | June 2027, or at the third similar exception |

The values are fictional. The enrolment example carries an important detail: showing and asking is different from asking again, and keeps the person in control of the data.

## What the principle saves in the records
Without written principles, each decision record argues the same fundamentals again. That is why, in the author's own practice, they come before the records. Here is another of the council's principles, with a field that lists tend to forget, the one about what becomes more expensive:

| Field | Text |
|---|---|
| Name | Test without real people |
| Statement | Personal data does not enter a test environment without protection |
| Rationale | In testing, more people have access and fewer are watching |
| Implication | The integration team keeps a register of invented people, and every service tests with it |
| Becomes more expensive | Finding the fault that appears only with real data; the invented register takes three weeks to prepare |

That half-year, enrolment, vaccination and pruning each needed a test environment. Without the principle, there would be three records arguing about risk and access from scratch, perhaps with three answers. With it, vaccination and pruning write one line: "follows Test without real people". Only enrolment has something to discuss. It needs addresses with real-life typing errors to test the connection to the register, and it asks for an exception: addresses without names, a person responsible and a date for deleting them.

The record is short where the choice has already been made and long where there is still a choice. How to write it is the subject of [aula:adr].

### Why the principle is level 5
The course sorts decisions into five levels, by reach. It is an **original model by Sophie Pyxis**, the author of the course, published in the [adr_hub](https://github.com/sophie-pyxis/adr_hub) project, and the table is in [aula:adr]. The last level carries this lesson's name: **principle**. Three reasons put it there, and "being important" is not one of them.

**Who changes together.** A testing rule for pruning would change one service. "Test without real people" changes all of them, including those that do not exist yet.

**What it costs to go back.** A wrong record gets replaced. A wrong principle has already been quoted. If the council gives this one up in two years, somebody reopens each record that wrote "follows" and stopped arguing there. What it saves on the way out, it charges on the way back.

**Who pays.** The cost falls on people who were not in the meeting. That is why three areas sign, and each answers for one field of the sheet:

| Who signs | Field they answer for | At the council |
|---|---|---|
| Architecture | Implication: can we comply? | The integration team creates and maintains the invented people |
| Business | Becomes more expensive: do we accept the cost? | The departments accept a three-week wait for the invented register |
| Legal | Statement: does the law ask for this, or for more? | Says what counts as protection when there is an exception |

The business signature has one more reason. In the case studied by Kotusev and colleagues, principles circulated almost only among architecture professionals [@kotusev2023, p. 7]. Whoever signs for the cost has cause to remember the sentence. It is this lesson's bet, with no study testing it.

The level also says what a smaller record may **not** do. Enrolment asks for an exception, with an end date. It does not write, in its own record, that the principle has fallen. In the published project, the program refuses to let a record at a lower level replace one at a higher level. Whoever wants to change the sentence brings the case, and the conversation goes back to the three signatures. With nobody asking, it goes back once a year.

All this takes time, and level 5 should have few residents. "The pruning report fits on two pages" may be a good rule, written in a solemn tone. It changes one team, and it is level 1.

::: exercicio Repair the sentences
Say what type of defect each sentence has and rewrite it as a principle, a rule or an objective: (a) "Data is a strategic asset"; (b) "Use the messaging service of brand Z"; (c) "Reduce incidents by 30%"; (d) "The committee meets on Tuesdays"; (e) "Prefer buying to building".
:::

::: solucao
**(a)** A value with no choice. A version that decides: "Every piece of shared data has a person who answers for it, and data with no such person is not shared". Now there is a refusal.

**(b)** A product in disguise. Look for the reason: "Services communicate through messages when the sender does not need the answer at once". The brand goes into a list of standards.

**(c)** A legitimate objective. Do not turn it into a principle. It lacks the deadline and the definition of incident.

**(d)** A working agreement. It goes into the calendar.

**(e)** It is almost a principle, because the opposite can be defended. It does not say when: "We buy what is the same in any council and build what exists only here". It also lacks the rationale and the implication, such as the cost of leaving the supplier.
:::

::: exercicio Work it out and interpret
Two people assessed 50 proposals with the same principle. Both said "go ahead" in 40. Both said "review" in 1. In the other 9 they disagreed: in 5 only the first said "go ahead", and in 4 only the second. (1) Work out the proportion of equal answers and kappa. (2) Is the principle clear? (3) What would you do next?
:::

::: solucao
**(1)** Equal answers: $41/50 = 0.82$. The first said "go ahead" in 45, and the second in 44. By chance, $0.90 \times 0.88 + 0.10 \times 0.12 = 0.804$ is expected. Kappa is $(0.82 - 0.804)/(1 - 0.804) \approx 0.08$.

**(2)** 82% of equal answers looks excellent, and kappa says that it is almost all chance. There is a caveat: when almost everything receives the same answer, kappa is low even with good agreement. What is known for certain is that, when one of the people wanted to review something, the other agreed 1 time in 10. For the refusals, which are the reason the principle exists, it is not clear.

**(3)** Read the 9 divergences, find out what each person understood, write the missing definition and repeat with other proposals, chosen to include more difficult cases.
:::

::: exercicio Should the rule live?
For two years a team has followed the rule "every new service goes through a full security review". In 60 services, 24 asked for an exception, and in 21 of them the later review agreed that the exception was fair. Deciding case by case takes 8 hours; with the rule, 2. Each mistake costs 25 hours. Deciding case by case, the team would go wrong in 5%. The rule is already written. (1) Is it worth keeping? (2) What data would you ask for before answering senior management?
:::

::: solucao
**(1)** The rule did not suit $21/60 = 35\%$ of cases. The gain per case is $(8 - 2) - (0.35 - 0.05) \times 25 = 6 - 7.5 = -1.5$ hours. As it stands, it costs more than it helps, and the cost of writing it is in the past and does not count. The limit would be $0.05 + 6/25 = 29\%$.

**(2)** What the 21 exceptions have in common. If 18 of them are services with no personal data and no outside access, the rule should not die. It should gain a boundary: "full review for services with personal data or outside access". That would leave 3 exceptions in 42 cases, or 7%, and the gain would be positive again. Ask too for what the model hides: a security mistake may cost far more than 25 hours, and an average erases the rare, serious accident. With a single very expensive case, the sum changes sides.
:::

::: exercicio Vote in two ways
A committee of five decides whether a system will be replaced. The policy says: replace it if, and only if, it **is insecure** and **has no cheap repair**. Two people think both things are true. One thinks only that it is insecure. Two think only that it has no cheap repair. (1) What comes out if they vote on the conditions? (2) And if they vote on the replacement? (3) What should the minutes say?
:::

::: solucao
**(1)** Insecure: 3 out of 5. No cheap repair: 4 out of 5. Both pass, and the policy orders the replacement.

**(2)** Only two people think that both conditions hold. The replacement loses by 2 to 3.

**(3)** First, that the voting rule was chosen beforehand. Then, the count for each condition and the contradiction. The most productive course is not to hide it: the group disagrees about a fact that can be checked. One security test and two repair quotes settle more than a third vote.
:::

::: exercicio Has the principle aged?
Since 2015 a cooperative has had the principle "Every report comes from the central database". The written rationale: "the branches have no stable connection". Today they all do. The principle generates 9 requests for exceptions a month, almost all from branches that want their own report on the same day, while the central database takes three days. The department that looks after the database says that, without the principle, each branch will publish a different number. (1) Which signs of ageing appear? (2) Should the principle fall? (3) Write a new version, with a rationale and a precondition.
:::

::: solucao
**(1)** The premise of the rationale no longer holds. The exceptions resemble one another. Those who defend the principle now use a reason different from the one that is written.

**(2)** The old reason has fallen, and another has appeared, a good one: avoiding numbers that contradict one another. Keeping the text with the new reason hidden is the worst way out, because nobody can challenge it. Knocking everything down throws away a real protection. A good answer separates the two things: what has to be shared is the **definition** of the number, not the place the report comes from.

**(3)** A possible version: "Each indicator has a single, published definition, and every report uses it. Rationale: two branches with different sums make incompatible decisions. Precondition: the definitions are available to the branches on the same day. Implication: the database department stops producing reports and starts maintaining definitions and checking samples." Notice who loses: the database department loses one function and gains another. If this is not said, it will resist, and with good reason.
:::

::: exercicio Qualifying question: fourteen principles and a crisis
The University of Vale Claro is fictional. Three years ago it approved 14 architecture principles. The vice-chancellor asks whether to keep them. You receive these data.

- Of the 210 proposals assessed, 9 changed because of a principle. In 7 of them, the principle was the same: "A single register of people".
- An internal survey says that 78% know the principles. 60 people answered, out of 2,400, and 41 of them work in technology.
- Two people assessed 30 proposals separately. Kappa was 0.15 for the set and 0.66 for "A single register of people".
- The student support office keeps a list of its own, in breach. It argues that the single register exposes those who receive financial help.
- The head of technology says that the principles saved £2 million. The sum multiplies the 210 proposals by an average saving that the same person estimated.
- Two principles say "Prefer ready-made solutions" and "Keep command of the knowledge".

In up to two pages, recommend what to do with the list. Deal with the evidence, the office in breach and the conflict between the two principles. Say what you would measure in the coming year.
:::

::: solucao
There are defensible answers in different directions.

**A. Reduce to a few principles and rewrite them.** It keeps "A single register of people", with a new boundary, and adds two or three that grow out of the 210 proposals. It is the most common of the good answers.

**B. Suspend the list and work through recorded decisions.** Defensible if the argument is that 13 principles changed almost nothing in three years. It has to explain what happens to the single register.

**C. Keep it and make it operational.** Defensible if the person notices that 9 changes in 210 may hide proposals that arrived already adjusted. It has to propose how to check this, for example with drafts or interviews.

**On the evidence.** The 78% comes from 2.5% of the people, with technology far above its weight, and "know" is not "use". The kappa of 0.15 shows that assessing the set is almost drawing lots. That also weakens the figure of 9 changes, because the refusals depended on who assessed. The £2 million has no basis: the average saving is assumed, and the sum credits savings even to the 201 proposals in which nothing changed.

**On student support.** A weak answer orders compliance. A good one notices that the office is invoking the purpose of the data, which the law protects, and that the single register can hold the identity without holding the financial help. The breach is information: the principle has no boundary. Justification, and not only correctness, has to be examined.

**On the conflict.** "Ready-made solution" and "command of the knowledge" are the two sides of a choice that changes from subject to subject. One way out is a sentence saying when each one rules. An excellent answer points out that listing both without a boundary makes it possible to justify any decision, and that this helps to explain the low kappa.

| Criterion | Weight |
|---|---|
| Clear and reversible recommendation, with what is lost | 25% |
| Criticism of where each number comes from | 30% |
| Handling of the office in breach | 20% |
| Solving the conflict with a boundary or a new option | 15% |
| A measure for the coming year that could come out badly | 10% |
:::

## A feasible research project
**Question.** Does adding two examples to a principle increase agreement among the people who apply it?

**Design.** Choose six principles from an organisation and 24 real proposals, without names. Bring together at least 40 participants. Draw lots for who receives the principles with examples and who receives them without. Everyone assesses the same proposals, alone.

**Measure.** Agreement within each group, with a version of kappa for more than two people, and time spent per proposal. Record the hypothesis and the analysis before looking at the data.

**Threats to validity.** The examples may teach people to pass the test without teaching the principle; so include proposals that are very different from the examples. Agreeing is not being right: a panel with people from several areas has to say what the good answer would be. Participants from a single organisation limit the reach.

**Why it is worth it.** The known result comes from two assessors [@foorthuis2012]. A modest experiment would already be a step forward.

# lembrar
## What is well supported and what is not
| Claim | Support today |
|---|---|
| Rules pay off more the more often the case is repeated | Economic argument, with clear conditions [@kaplow1992] |
| A group can accept the reasons and reject the conclusion | Proved [@list2002] |
| Those who use principles see them as more ambiguous than those who create them | Measured in one survey, in one country [@foorthuis2012, p. 142] |
| Operational definitions bring assessors closer together | Observed in two projects, with two people [@foorthuis2012, p. 105-106] |
| More items on the list can reduce agreement between assessors | Observed in nursing homes in two countries, with small samples [@braithwaite1995] |
| Principles complete one another and work as a set | Observed in three selected companies [@haki2021, p. 1355] |
| Having principles improves the organisation's results | Evidence is lacking, according to those who study the subject [@borgers2019, p. 534] |

## Open questions and how to investigate them
::: aberto The effect on decisions
**Question:** are decisions made with principles better, or only faster and more like one another? **Method:** follow units that adopt the list on different dates. **Data:** decision time, rework and reversals within 12 months. **Threat:** the list often arrives together with a new head, who changes everything at the same time. **What would change the conclusion:** decisions that are more uniform and reversed as often as before would indicate that principles produce uniformity, not quality.
:::

::: aberto The life of a principle
Haki and Legner suggest comparing architecture principles with general norms for system quality and admit that their set is not complete [@haki2021, p. 1356]. How long a principle lasts is also unknown. **Question:** what causes a principle to be withdrawn, and who withdraws it? **Method:** an archaeology of documents, comparing versions of public lists over the years. **Data:** archives of university and government pages. **Threat:** forgotten lists look long-lasting.
:::

::: aberto Principles read by machines
Marosin and colleagues showed that principles can be represented in a formal model that warns about conflicts [@marosin2016]. With language models, another possibility appears: asking the program to assess the proposal against the list. **Question:** does the program agree with people more than they agree with one another? **Method:** repeat the kappa test with the program as a third assessor. **Threat:** if people begin to copy the program's answer, agreement rises and judgement disappears. The lesson [aula:normacodigo] discusses what should stay with people.
:::

::: aberto Who takes part in the writing
**Question:** are principles written with those affected followed more often, or do they change in content? **Method:** compare two lists for the same subject, one made by the technical team and the other by a mixed group, and ask third parties to assess what each one protects. **Threat:** participation for show, in which the text was ready beforehand. We did not find, in this search, a study that makes this comparison in enterprise architecture.
:::

## What to take away
A principle is a decision made once in order to guide many. The rationale solves the unforeseen case. The implication shows who pays. The precondition says when to stop. The test with two people shows whether the sentence means the same thing to someone who did not write it.

If you have energy for a single change to your list, choose the most quoted principle, ask two people to apply it to the last ten proposals and read, together with them, the answers that differ. The conversation is usually worth more than the number.

In the next lesson, [aula:capacidade], the question changes. Principles say how to choose. Capabilities show what is worth choosing about.
