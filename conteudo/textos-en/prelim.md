# ideia
## Before the first decision there is another: how decisions are made
The short part agreed three destinations for a request. What is left to notice is what that conversation was. Nobody there decided anything about accounts. People decided **who would decide**, and in what order the rules would be read. It is a decision of another kind, and almost every organisation takes it without noticing.

Political economy gave it a name worthy of a state. James Buchanan and Gordon Tullock, in 1962, separated two moments: the choice of the rules, which they called **constitutional**, and the choices made later, under those rules. In the first, the question is not "what do I want?" but "under which rule am I willing to live, without knowing which side I will be on?" [@buchanan1962, ch. 6 and 7].

Elinor Ostrom reached a similar separation by another road. She studied how communities look after a shared resource, irrigation water, fisheries, forest, with no single owner and no government directing every gesture. Her framework distinguishes the situation in which people act, the situation in which they write the rules for acting, and the situation in which they decide who may write them [@ostrom2009, p. 414].

::: definicao Preliminary Phase, in this lesson
It is the work of choosing and recording **the rules under which architecture decisions will be made**: who decides each kind of case, with which principles, with which part of the method, and who may change those very rules. It ends when real requests go through the rules and reach the right desk. The definition is ours.
:::

```svg alt="Three stacked floors: who changes the rules, who writes the rules and who decides the case. A dashed arrow takes the hard case from the bottom floor to the top" legenda="Go down to apply, go up to correct. The Preliminary Phase is the work of the two upper floors, before the lower one starts."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="16" width="330" height="66" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="43" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">Who changes the rules</text><text x="28" y="66" font-size="15" text-anchor="start" fill="#e6edf3">leadership signs the charter</text><path d="M180 82V92" stroke="#a9b7c6" stroke-width="2.5"/><path d="M180 98l-6-10h12z" fill="#a9b7c6"/><rect x="14" y="98" width="330" height="66" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="28" y="125" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">Who writes the rules</text><text x="28" y="148" font-size="15" text-anchor="start" fill="#e6edf3">those affected take part</text><path d="M180 164V174" stroke="#a9b7c6" stroke-width="2.5"/><path d="M180 180l-6-10h12z" fill="#a9b7c6"/><rect x="14" y="180" width="330" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="207" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Who decides the case</text><text x="28" y="230" font-size="15" text-anchor="start" fill="#e6edf3">team, forum or risk</text><path d="M344 213H372V49H354" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M345 49l12-6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M344 213H372V49H350"/></circle><text x="200" y="286" font-size="15" text-anchor="middle" fill="#fb8b8b">the case that did not fit goes back up</text></svg>
```

The top floor is the one most often missing. A team writes three rules, they fail in one case, and up comes the question nobody answered: who may change them? If the answer is "whoever is in most of a hurry", the rules last until the first hard request.

## What the official method places in this phase
Of the 10th Edition of TOGAF, this lesson read the introductory part. It presents the phase as the preparation for creating the architecture capability, which includes tailoring the framework itself and defining principles [@togaf10, section 3.4]. The part that details the steps of each phase was not read. For that, we use people who did read it. A dissertation at PUC-Rio, in Rio de Janeiro, summarises the phase, in version 9.1, as the preparation that leadership needs in order to begin, including the definition of principles and of a framework specific to the organisation [@chequer2013, p. 35]. A thesis at the University of Technology Sydney describes it as setting up the practice, with the method tailored to the constraints of those who will use it [@kempegowda2018, p. 90]. The same thesis suggests revisiting it when the organisation merges, shrinks or reorganises [@kempegowda2018, p. 118].

We translate this into seven questions. The list is this lesson's, and it fits on one page.

| Question | What happens without an answer |
|---|---|
| Which part of the organisation is inside? | Every meeting reopens the question of size |
| Who asked for it, and what do they expect? | The first result disappoints someone important |
| Who decides each kind of case? | The case goes to whoever shouts |
| Which principles hold, and which win in a conflict? | Each area quotes its own |
| Which parts of the method are left out? | The team fills in everything out of fear |
| With what people, time and money? | Architecture becomes a favour |
| Who changes these answers, and when? | They change in the corridor |

Leaving parts out, the fifth question, does not betray the method. The text itself recommends adapting the cycle to the organisation and warns that it imposes no fixed order on the phases [@togaf10, section 3.4]. The author's practice answers with three verbs. It is the choice of someone working with few people, with no study that tests it.

| Verb | Parts of the method | At Banco Alameda |
|---|---|---|
| Use | Principles, vision, capabilities, data and applications, technology | Two principles and the design for opening accounts |
| Adapt | Opportunities and plan; implementation governance | A roadmap with risks in place of the whole process; a record and the forum in place of the formal contract |
| Slim down | Change management | A quarterly review of the roadmap; an old record marked as superseded |

The middle row changes most from house to house. If a supplier does the building, or if a regulation asks for proof, the formal contract comes back.

The series guide on setting up the practice also exists, and we saw its public record [@g184].

## Mandate, sponsorship and legitimacy are not the same thing
People starting an architecture practice usually say "we have support". The word hides three things that can be missing separately.

- **Mandate** is what is written: the decision the team may take or stop.
- **Sponsorship** is a person with power who spends that power on the work.
- **Legitimacy** is the willingness of the other areas to accept the decision even when they lose.

| What there is | What is missing | How it looks day to day |
|---|---|---|
| Mandate | Legitimacy | Everyone asks for an opinion and nobody changes the plan |
| Sponsorship | Mandate | Everything moves for as long as the director is in post |
| Legitimacy | Mandate | Teams consult, and the serious case slips away |
| Mandate and sponsorship | Legitimacy | Exceptions by shortcut, compliance for show |

The definitions are this lesson's. What research shows is that the lack of one of them leaves marks of its own. Kristian Hjort-Madsen followed twelve United States federal agencies obliged to plan with enterprise architecture. In three, adoption stayed on paper, with little effect on routine. They were agencies with someone in charge of technology and with the planning required. None of those areas controlled its own budget, and the decisions to spend were taken in another room, without looking at the architecture [@hjortmadsen2009, p. 339-340].

The question worth a whole Preliminary Phase comes from that case: **does the decision to spend pass through the place where architecture speaks?** If it does not, the principles are literature.

## "You can use my name"
A fictional chain has 22 hotels. Graça, vice-president of operations, sponsors the decision charter and gives Otoniel, the principal architect, the sentence everyone wants to hear: "if anyone resists, tell them it came from me".

Otoniel uses the sentence three times in five weeks. It works the same day. The third time, the charter orders that the status of every room have a single source, the front desk system. Mirtes, who coordinates housekeeping, writes back: "noted". In the third month he visits the hotels and finds that 14 of the 22 keep a parallel spreadsheet. On paper, everyone obeys the rule.

It is the last row of the table above: mandate, sponsorship and no legitimacy.

**The conversation that was missing.** Otoniel goes to see Mirtes without quoting anybody.

- **Otoniel:** What does the spreadsheet know that the system does not?
- **Mirtes:** That the room was turned down. To the system, it is ready when the room attendant leaves. The supervisor goes in afterwards and sends back one in every nine.
- **Otoniel:** Why didn't you tell me that in March?
- **Mirtes:** You didn't ask. You said it was an order from Graça.

The charter had a mistake in it, and the borrowed name hid it. **Whoever invokes a higher authority gets the obedience and loses the objection.** And the objection was the information the rule lacked.

Gary Yukl and Bruce Tracey asked subordinates, peers and bosses to rate how each manager influenced them. Reasons, inspiration and consultation were the most effective tactics for winning commitment. Pressure, alliances with third parties and invoking a rule or the right to command were the least [@yukltracey1992]. "It was Graça's order" uses the last three at once. We read the abstract. It is an association, and the reverse path is possible: perhaps people turn to orders precisely when the case is already difficult. The full picture of these tactics is in [aula:influencia].

### Four months of sponsorship, and how to spend them
Then the news arrives: Graça is going to run the operation in another country. She leaves in four months. It is no rare misfortune. In the agencies you will meet in "Break it on purpose", half of those who had already left the post had stayed less than two and a half years [@gao1893, p. 8].

Otoniel can use the sentence more often, while it is still worth something. Or he can list what only Graça can do and that will stand without her.

| Request to Graça | Why only she can | Does it last without her? |
|---|---|---|
| Ring the 14 hotels and order them to stop the spreadsheet | Everyone obeys | No |
| Put a line in the approval of spending: "which charter decision does this carry out?" | The budget is hers | Yes |
| Present the charter to whoever will replace her, with Mirtes in the room | The invitation carries her weight | Yes |
| Admit in public that the rule on rooms was wrong | The mistake went out in her name | Yes |

He takes the last three and leaves the first one out. The rule changes: the source is the front desk system, **after** the supervisor. The spreadsheets die when it has that field, in June.

**The price.** Until June there are two sources, against a principle the charter carries in bold. Graça was put out: she wanted to leave the matter settled, and was handed an apology to sign. And her successor may read the charter and refuse it. Otoniel prefers to find that out while Graça is still in the building.

There is one case in which the name should be used without delay: when the rule protects someone from harm and there is no time to persuade. Then the sponsor speaks in person. A message is too little for something serious.

::: exercicio The sponsor who leaves in sixty days
Your sponsor retires in sixty days. You have three requests in the drawer: that he press a director who does not reply; that he include architecture in the approval of contracts; that he praise your team at the end-of-year party. Choose one, write the request in four sentences and say what you will do with the other two.
:::
::: solucao
The second changes a process, and it stays standing. One version: "In sixty days, the charter loses your voice and is left with whatever is written down. I ask for one line on the contracts form: which charter decision does this contract carry out. The area making the request answers it, not us. Would you sign it with me and with whoever takes your place?" The director who does not reply deserves a visit from you, to find out why. As for the praise, ask for it now and in private: that he tell each person what he saw.

**Marking, from 0 to 5.** Chooses what survives the departure (2). Includes the successor (1). Does not spend his name on a fight that is still yours (1). States the cost to whoever will fill in the line (1). The version above loses the last point: it does not mention the new work.
:::

**One step up.** A principal counts how many times she used someone else's name this quarter. If the number rises, the charter is losing strength of its own. Graça, from where she sits, has a more awkward question: why did she offer her name, and not her presence? "Tell them it came from me" costs one sentence and leaves the architect alone with the anger. An hour in the room with Mirtes, in March, would have shown the rejected room before the rule went out.

## Not every effect on others calls for a collective decision
It is tempting to send to the forum whatever affects someone else. Buchanan and Tullock disagree with a domestic example. The colour of your colleague's car affects your day a little. Even so, you prefer her to choose alone, because the alternative would be an assembly on colours that would also reach your car [@buchanan1962, ch. 5].

The argument has two parts. First, leaving the decision to each person has a cost for the others, the **external cost**. Second, deciding together costs time, talk and bargaining. The existence of the first cost is **not enough** to justify the second. It is only worth gathering when the harm avoided is greater than the effort of reaching agreement [@buchanan1962, ch. 5 and 6].

That is rule 3 of your first pass, with its foundation. "In all other cases, the team itself decides" includes many things that lightly touch other teams. A Preliminary Phase that sends every effect on others to the forum confuses the existence of an effect with the case for acting on it.

## The rival theory: rules emerge, and writing first makes them stiff
There is a serious objection to all this. Practices that work were often not born from a founding charter. They were born from people who solved cases, earned trust, and only later wrote down what they already did. Writing first would be guessing.

Research arms both sides. Hjort-Madsen concludes that the adoption of enterprise architecture tends to **reinforce** the arrangements of power that already exist, and that transformation only appeared where a larger reform was already under way [@hjortmadsen2009, p. 1]. If so, a charter does not create authority. Three Finnish researchers, after hearing 54 experts, recommend not getting lost in refining the method, and looking after commitment and understanding [@seppanen2018, p. 56].

On the other side, Ostrom compared communities that lasted with communities that collapsed. Those that lasted had clear limits on who takes part, an agreed way of changing the rules, monitoring, and a quick, cheap place for settling conflict [@ostrom2009, p. 422]. The rules came from those who used them, and not from outside. A review of over a hundred studies supported that list in about two thirds of the cases; part of the rest criticised a rigid reading of it [@ostrom2009, p. 422-423].

The synthesis we propose for practice: **write little and early, with those who will be affected, and set the date on which you will correct it**. Three rules and two principles tested on cases will hold. A forty-page manual approved before the first case is a bet on guesswork.

## When to redo the foundation
The phase has "preliminary" in its name, and it does not happen only once. Four events call for the charter to be reopened, and all four have a date, so they can be put in the diary.

- **The sponsor changes.** The new person reads the charter in the first week and says whether they stand by it. Their silence is not support.
- **The scope changes.** A merger, a sale, an area that joins.
- **The regulation changes.** A control that was a choice becomes an obligation, and its weight goes up.
- **The rule has stopped deciding.** A quarter in which no hard case went through the charter shows that decisions have found another path.

Otherwise, resist. A charter reopened after every defeat stops being a rule, and the next person who is crossed will know what to do.

## What is left to the neighbouring lessons
How to write a good principle is in [aula:principios]. The four senses of "responsible" and the handing over of a decision are in [aula:quemdecide]. The charter of decision rights by type of subject is in [aula:cobit], and the running of the forum in [aula:board]. What to cut from the method is the subject of [aula:tailoring]. Here we stay with the act of **founding**: at what moment to agree, with whom, how much to agree, how to test what was agreed, and what happens when the rule changes in the middle of the game.

# imagine
## The building gets reach right
The room, the façade and the beam teach the central idea: the size of the group that decides follows the reach of the effect. And they teach the exception. With the beam, enlarging the group does not help. A hundred neighbours in agreement do not hold up a slab. Some decisions depend on the number of people, and some depend on **who knows and answers for it**. The forum is of the first kind; the risk authority, of the second.

## What the floor plan does not show
**The building association already existed.** Whoever buys a flat receives a ready-made set of rules and accepts them by signing. In a company, people were there before the rule, they were already deciding, and the Preliminary Phase asks some of them to stop. What the building presents as moving in is, in a company, a loss for someone.

**The wall deceives.** In a building, a room and a façade can be told apart at a glance. In a bank, almost nobody knows on the spot whether a field on a screen is a room or a beam. The request "change the wording of the acceptance" looks like the colour of a wall and may be structure, if the wording supports a consent. That is why the rule needs cases, and not only definitions.

**The caretaker is missing.** The story says who decides and is silent about who receives the request, recognises its kind and takes it to the right desk. That unglamorous work settles whether the rules are read or framed.

**Those who rent do not vote.** Many people live with the consequences of the assembly without a seat in it. In architecture, they are the person at the counter, the contractor who runs the queue, and the customer. When you write the list of who decides, ask who lives there and does not appear.

# preveja
## Those who already know their side read a different rule
Request C has a written answer, and in a real meeting there would be two sincere opinions. The person from the channel would read "it affects several teams, it belongs to the forum". The person from risk would read "it touches a control, it is mine". Neither would be pretending.

Psychology calls this **self-serving bias**. Linda Babcock, George Loewenstein and Samuel Issacharoff gave the same court case, with the same 27 pages, to pairs of business students. One received the role of the person suing, the other, of the person being sued. Both had to predict the judge's award and try to settle. In the group with no intervention, those suing predicted on average about 21.8 thousand dollars **more** than the other side, and 35% of the pairs did not settle, even though it cost them dearly [@babcock1997, p. 917-919].

In the other group, each person wrote, before negotiating, the weak points of their **own** case. The gap between the predictions fell to under 5 thousand, and only 4% ended without a settlement [@babcock1997, p. 918-919]. There were 49 pairs, students, working for marks. The effect is large, and it is wise to expect a smaller one between directors with years of history.

There are two lessons for the Preliminary Phase. The first concerns the **calendar**. Agree the rule before there is a case with a name and an owner, while nobody knows which side they will be on. That is the condition that Buchanan and Tullock assume for a good rule [@buchanan1962, ch. 7]. The second concerns the **method**: if the case already exists, ask each area to write the best argument against its own position, and only then discuss the rule.

::: exemplo Three sentences that give away a made-to-measure rule
"Let us define that critical integrations belong to our area." Ask which integration the person has in mind. "The forum decides, except on strategic projects." Ask who declares a project strategic. "This rule applies from the next one." Ask which is the current one. All three may be fair. All of them need an opposite case as a test: would the rule still seem good if it benefited the other area?
:::

## The obstacle expected and the obstacle found
Faced with a practice that is not moving, the usual prediction is "we lack method" or "we lack a tool". The Finnish survey of 54 experts asked item by item. The unsuitability of the method was the **least** important item: 24% had met it, and 3% considered it a high challenge. At the top was a poor understanding of purpose and goals. Among the comments, a narrow mandate appears, with architecture seen as something for the IT people [@seppanen2018, p. 51-52].

The context makes the finding stronger. In Finland, the law obliges the public sector to use enterprise architecture. Of the organisations represented in the survey, 85% had started and 17% had completed the adoption [@seppanen2018, p. 50]. Obligation produces beginnings. Finishing depends on something else. The sample is small and made up of people connected with the subject, which the authors acknowledge [@seppanen2018, p. 55].

| Common prediction | What the evidence suggests checking |
|---|---|
| "We need to choose the right framework" | Can people say what it is for? |
| "We need support from leadership" | Has leadership already said no to someone because of this? |
| "We need a forum" | Does the money pass through it? |
| "We need training" | Did those who decide change any decision after the last one? |

## Write down the forecast before publishing the charter
Your team has predictions about its own charter too, only nobody has noted them. Do it in five minutes, on the day of the signature. Each person writes, without showing the others, three numbers for the first month: what share of the requests will end with the team, the forum and risk; how many will come back because they were at the wrong desk; and how many nobody will know how to classify.

Keep the papers and open them in thirty days. If almost everyone predicted 70% with the team and the record shows 30%, the marks are too broad, and delegation has turned into paper. If nobody predicted doubts and a dozen appeared, examples are missing. If the numbers match, excellent, and be a little suspicious: perhaps the hard requests were not even recorded.

The value of the exercise lies in the divergence between people. One forecast of 80% and another of 20%, for the same rule, show that two people in the same room signed different charters. It is cheaper to find that out before the first case.

## Nobody predicts the effect of a rule by reading the rule
A decision rule looks neutral until it meets people. The Brazilian case that you will see in "Break it on purpose" is that of an assembly of professional politicians, which approved a set of internal rules and only months later realised what they produced. The political scientist who studied the episode considers it plausible that the consequences were not fully anticipated, because the procedure was new [@gomes2006, p. 206].

If they did not foresee it by reading, neither will your team. The way out is to stop reading and **pass cases** through the rule. That is the subject of the next part.

# rodar
## Test the rule with every possible case
Three requests showed that the rule works in three situations. How many are there? If a request may or may not have each of four marks, there are $2^4 = 16$ combinations. Nobody goes through them in their head, and almost all the failures of a rule live in a combination that was not imagined.

The test uses three weighted rules and four marks. First, count in how many combinations more than one rule fits. Then reverse the order of the list and see how many answers change, under two ways of reading: "the first that fits" and "the most serious wins". Finally, look for a mark with no rule.

The three rules of the charter have these weights, and the list is in this order:

| Order on the page | Mark | Who decides | Weight |
|---|---|---|---|
| 1st | control | risk | 3 |
| 2nd | teams | forum | 1 |
| 3rd | high spend | directors | 2 |

The fourth mark is personal data, and no rule mentions it. Rules compete only when the request has at least two of the three marks that have a rule. That makes four cases, and each appears twice, with and without personal data: 4 × 2 = 8 of the 16 combinations.

| Marks on the request | First that fits, in page order | First that fits, in reverse order | The most serious, in any order |
|---|---|---|---|
| control and teams | risk | forum | risk |
| control and high spend | risk | directors | risk |
| teams and high spend | forum | directors | directors |
| control, teams and high spend | risk | directors | risk |

Compare the second column with the third, row by row. Then look at the fourth, which has a single answer.

In half of the combinations, rules compete. Reading by the first that fits, **all** eight of those answers change when someone reorders the page. Reading by the most serious, none does. And a gap appears: a request that involves only personal data falls to the team for lack of a rule, and not because someone decided so. It may even be the right choice. It needs to be a choice.

::: experimento Do it with your own charter, in twenty minutes
Write down the marks your organisation uses, from three to five. List the combinations of two marks; with five marks, there are ten. For each one, ask two people from different areas to write, without talking, who decides. Where the answers diverge, there is a dispute the charter has not settled. Where both write "I do not know", there is a gap. The exercise is this lesson's, and the divergences usually surprise whoever wrote the charter.
:::

## How many areas must agree
Sending something to the forum is one thing. Another is for the forum to demand that every area agrees. Buchanan and Tullock drew the choice with two curves. As more people must agree, the harm someone suffers for having been left out falls, and the effort of reaching agreement rises. The best rule is the one that minimises the **sum**, and so it changes with the kind of decision [@buchanan1962, ch. 6].

The effort does not rise in a straight line. Near unanimity, each person realises that their yes is indispensable and can charge for it. Negotiation becomes a contest of stubbornness [@buchanan1962, ch. 6].

The example uses nine areas and invented formulas of that shape. The harm to those left out is $D(1-k/9)^2$, and the effort, $2k^2/9$, where $k$ is the number of areas that must agree.

Work it out for the single source for status, with harm $D = 12$. When 4 areas agree, the harm is 12 × (5/9)² = 3.7, and the effort, 2 × 16 ÷ 9 = 3.6. The sum is 7.3.

| Areas that agree | Harm to those left out | Effort | Sum |
|---|---|---|---|
| 1 | 9.5 | 0.2 | 9.7 |
| 2 | 7.3 | 0.9 | 8.1 |
| 3 | 5.3 | 2.0 | 7.33 |
| 4 | 3.7 | 3.6 | 7.26 |
| 5 | 2.4 | 5.6 | 7.9 |
| 6 | 1.3 | 8.0 | 9.3 |
| 7 | 0.6 | 10.9 | 11.5 |
| 8 | 0.1 | 14.2 | 14.4 |
| 9 | 0 | 18.0 | 18.0 |

The sum is almost a tie between 3 and 4 areas. The other two decisions use the same calculation with different harms:

| Decision | Harm $D$ | Best number of areas | Cost at the best point | Cost with one alone | Cost with all |
|---|---|---|---|---|---|
| Order of the fields | 1 | 1 | 1.0 | 1.0 | 18 |
| Single source for status | 12 | 4 | 7.3 | 9.7 | 18 |
| Account without verification | 120 | 8 | 15.7 | 95 | 18 |

```svg alt="Three curves. The harm to those left out falls as more areas agree, the effort to agree rises, and the sum has its lowest point at 4 areas" legenda="The case of the single source for status, with invented numbers. Follow the solid line to the yellow point: fewer areas hurt someone, more areas jam."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><path d="M50 226H370" stroke="#2b3a4d"/><text x="42" y="231.0" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M50 180H370" stroke="#2b3a4d"/><text x="42" y="185.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><path d="M50 134H370" stroke="#2b3a4d"/><text x="42" y="139.0" font-size="15" text-anchor="end" fill="#a9b7c6">10</text><path d="M50 88H370" stroke="#2b3a4d"/><text x="42" y="93.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M50 42H370" stroke="#2b3a4d"/><text x="42" y="47.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="58" y="248" font-size="16" text-anchor="middle" fill="#a9b7c6">1</text><text x="172" y="248" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">4</text><text x="362" y="248" font-size="16" text-anchor="middle" fill="#a9b7c6">9</text><polyline points="58,138.8 96,159.2 134,176.9 172,191.9 210,204.2 248,213.7 286,220.5 324,224.6 362,226.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><polyline points="58,224.0 96,217.8 134,207.6 172,193.3 210,174.9 248,152.4 286,125.8 324,95.2 362,60.4" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="2 4"/><polyline points="58,136.7 96,151.0 134,158.5 172,159.2 210,153.1 248,140.1 286,120.4 324,93.8 362,60.4" fill="none" stroke="#34d399" stroke-width="3"/><path d="M172 159V228" stroke="#facc15" stroke-width="2" stroke-dasharray="3 3"/><circle cx="172" cy="159" r="7" fill="#facc15"/><text x="66" y="56" font-size="15" text-anchor="start" fill="#fb8b8b">harm to those left out</text><text x="66" y="78" font-size="15" text-anchor="start" fill="#6aaeff">effort to reach agreement</text><text x="66" y="34" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">sum of the two</text><text x="210" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">areas that must agree, out of 9</text></svg>
```

Three decisions, three rules. The order of the fields stays with one area. The single source for status asks for four of the nine, perhaps those that read or write the status. The account without verification asks for almost all. Notice the cost of getting it wrong. Applying unanimity to the order of the fields costs 18 where 1 would do. Applying a solo decision to the account without verification costs 95 where 15.7 would fit.

::: limite What the sum hides
The numbers are invented; the shape of the curves is the argument. The model treats the areas as equal, and in real life the question is usually **which** four, and not how many. Nor does it serve for the beam: when the decision depends on knowledge or on legal responsibility, adding up agreements does not replace the person who answers for it. That is why the first pass sent the control to the risk authority, and not to a larger quorum.
:::

## Having a vote is not having power
If the forum votes, the Preliminary Phase must say how much each area's vote is worth. Two formulas appear in almost every conversation: one vote each, or votes according to who pays. The second looks fair and hides a surprise.

Dennis Leech studied the International Monetary Fund, where votes follow each country's contribution. The ability to influence a decision is **not** equal to the share of the votes. In ordinary decisions, the largest contributor had much more power than its 17%. In those that require 85%, the same 17% gave it a veto, and the whole body lost capacity to decide [@leech2002, p. 1-2].

You can measure power by counting in how many combinations an area's vote is **decisive**: with it the proposal passes, without it, it does not. Let us compare votes by funding with the same votes limited by a cap. The areas and the numbers are invented.

Start with votes according to who pays. There are 100 votes, and the proposal passes with 51. The channel has 50 and needs one more area. The other three together add up to 26 + 22 + 2 = 50 and do not pass without it. The channel is decisive in 7 combinations: with credit, with operations, with risk, with each of the three pairs and with all three together. Each of the others is decisive in only one, when it stands alone beside the channel. The total is 7 + 1 + 1 + 1 = 10.

| Area | Votes, no cap | Times it decides | Power |
|---|---|---|---|
| Channel | 50 (50%) | 7 | 70% |
| Credit | 26 (26%) | 1 | 10% |
| Operations | 22 (22%) | 1 | 10% |
| Risk | 2 (2%) | 1 | 10% |

Now nobody may have more than 30 votes. The total falls to 80, and the majority to 41. Two of the three large areas are enough: 56, 52 or 48 votes. Each large area decides in 4 combinations: with each of the other two, with and without risk.

| Area | Votes, with a cap of 30 | Times it decides | Power |
|---|---|---|---|
| Channel | 30 (38%) | 4 | 33% |
| Credit | 26 (32%) | 4 | 33% |
| Operations | 22 (28%) | 4 | 33% |
| Risk | 2 (2%) | 0 | 0% |

In the first arrangement, the channel has half of the votes and 70% of the power. Credit, with 26%, and risk, with 2%, have **the same** power: each only serves to complete the channel's majority. The cap corrects the exaggeration, and the three large areas become equal. And it produces another effect, which nobody asked for: the vote of risk never decides anything again. It is still at the table, with a seat, a badge and zero power.

Two conclusions for the charter. Changing the cap or the majority changes who rules, even without touching the votes, and so **the rule must be tested on paper before it is signed**. And a mandatory control is not protected by a vote. It is protected by the rule of weight 3, which takes it out of the voting. The idea of measuring power by the position in which someone turns the result, with a different count, is in [aula:stake].

## What the week of preparation is worth
The short part named the price of the phase: a week before the first design. Does it pay for itself? It depends on how many decisions will come and on how many would go to the wrong desk.

Let $P$ be the cost of the preparation in hours, $n$ the number of decisions, $e$ the cost of a decision that goes to the wrong desk and comes back, and $p_0$ and $p_1$ the proportion of them before and after the rule. The preparation pays when

$$ n\,(p_0 - p_1)\,e > P $$

Suppose five people, for five days, at six hours a day: 5 × 5 × 6 = 150 hours of preparation. Each decision that goes to the wrong desk costs 30 hours.

| Decisions at the wrong desk | The preparation pays with | Balance with 6 decisions | Balance with 40 decisions |
|---|---|---|---|
| from 35% to 10% | 150 ÷ (0.25 × 30) = 20 decisions | 45 − 150 = −105 hours | 300 − 150 = +150 hours |
| from 15% to 10% | 150 ÷ (0.05 × 30) = 100 decisions | 9 − 150 = −141 hours | 60 − 150 = −90 hours |

Replace the numbers with those of your organisation. The gain is always decisions × fall in the proportion × hours per mistake.

With six decisions ahead, the week of five people is a loss in both cases. An hour's conversation would settle it. With forty, and a third of them going to the wrong place today, it pays comfortably. And if only 15% go astray, not even forty decisions are enough.

The sum explains why the same phase is indispensable in one place and bureaucracy in another. It also suggests the first task. Before proposing the Preliminary Phase, **measure $p_0$**: take the last twenty decisions that involved more than one area and count how many went to a desk and came back. If there are two, write five lines and move on. The model is this lesson's. It ignores bad decisions taken at the right desk, and it treats the mistake as lost hours, when sometimes it is a fine.

# linhas
## Why the weight resists and the order does not
The table of cases showed that "the first that fits" depends on how the page is arranged. It is possible to say exactly when, and the proof brings a side effect that changes how the rule should be watched.

A charter has rules $1, \dots, m$. Rule $i$ looks at a mark $a_i$, points to who decides, $d_i$, and has a weight $w_i > 0$. The weights are all different, and so are those who decide. A request is a set of marks. If no rule fits, the team decides, with weight zero. Reading **by the most serious** chooses, among the rules that fit, the one with the greatest weight.

::: teorema What each reading guarantees
(a) Reading by the most serious, reordering the list never changes who decides. (b) Under it, adding a mark to a request never takes it to a desk of lower weight. (c) Reading by the first that fits agrees with it on every possible request if, and only if, the list is in decreasing order of weight.
:::
::: demonstracao
(a) The set of rules that fit depends only on the request. The greatest weight in that set is unique, because the weights are different, and it does not depend on the order in which the elements are read.

(b) With one more mark, the rules that fitted still fit, and perhaps another joins them. The greatest value of a set that has only gained elements does not go down.

(c) If the list is in decreasing order, the first rule that fits is the one of greatest weight among those that fit, and the readings agree. If it is not, there are two rules $i$ and $j$, with $i$ before $j$ and $w_i < w_j$. Take the request that has exactly the marks $a_i$ and $a_j$. The first reading answers $d_i$; the second, $d_j$. As these are different, the readings disagree on that request.
:::

Part (c) gives a quick test for any charter: look at the neighbouring pairs and ask which of the two is more serious. Part (b) looks like plain good news. Read it again, from the point of view of the person asking. If adding a mark can only move the request up, **leaving out a mark can only move it down**. Whoever wants a quick approval gains by not declaring that the request touches a control. The rule is solid, and the declaration is the weak point.

The first pass already warned that whoever asks must declare honestly. The theory shows that an appeal does not settle this. Suppose that leaving out a mark saves $g$ hours and that, when discovered, it costs $m$ hours of rework and explanation. If a fraction $f$ of the requests decided by the team is reread, leaving marks out does not pay when $f\,m > g$. With $g = 20$ and $m = 200$, rereading one in ten already evens it out. The number is invented, and the recipe is practical: reread by lot, with the same care given to a forum request, a small part of what did **not** go up.

::: limite Watching has a cost in trust
Rereading by lot treats everyone the same and accuses nobody. Rereading on suspicion teaches people to hide better. And most omissions are not cunning: they are a person who did not know that the wording of the acceptance was a control. The result of the rereading should correct the list of examples first, and people only afterwards.
:::

## A technical standard has already named the four readings
Deciding who may access a file is the same problem in miniature. Several policies fit the same request and contradict each other. The open standard XACML, from the OASIS consortium, obliges whoever writes the policy to declare **how** the answers are combined, and offers a menu [@xacml30, section 2.3 and appendix C].

| Combination in the standard | What it does | Equivalent in a charter |
|---|---|---|
| First applicable | The first rule that fits applies | The list in the first pass |
| Deny overrides | One "no" brings down every "yes" | The risk authority's veto |
| Permit overrides | One "yes" beats every "no" | The right to proceed in an emergency |
| Only one applicable | If two fit, it is an error | Remits with no overlap |

The lesson is not to copy the language of the standard. It is to notice that the standard **does not let** anyone publish rules without saying how to settle a conflict between them. Most governance charters publish the rules and forget that line. Write it at the top: "if more than one rule fits, the most serious applies; the other areas are told".

The last row of the table is the most ambitious. Remits that never overlap need no tie-break. In a bank that is usually impossible, because risk and operations look at the same request from different sides. When someone says that they have designed remits with no overlap, ask for the table of combinations.

## When nobody answers, the charter answers
Every remit has a hole: the deadline that passes in silence. Brazil's Economic Freedom Act (Law 13,874 of 2019) chose a side for certain public acts of approval. Among the rights it lists is that of knowing, at the time of the request, the longest time the analysis may take. Once that time is over, silence counts as **tacit approval**, with the exceptions the law itself brings [@lei13874, art. 3, IX].

The exceptions teach more than the rule. One of them removes approval by silence when the person asking is a public servant, or a close relative of one, and the request goes to the body where they work [@lei13874, art. 3, § 7]. The lawmakers realised that, there, silence could be arranged.

Take the same table to your charter.

| Kind of request | Deadline passed with no answer | Reason |
|---|---|---|
| Crosses teams, can be undone | Approved, with notice to the areas | Delay costs more than the error |
| Crosses teams, hard to undo | Goes up to leadership | The forum did not cope, and someone needs to know |
| Touches a mandatory control | Remains **refused** | Silence is not verification |
| Request from someone on the panel | Never approved by silence | Those who judge cannot benefit from their own delay |

The table is this lesson's, and the law cited deals with acts of public administration, and not with companies. The common point is that choosing which side silence takes is a decision about governing. If the charter says nothing, the choice is made by overloaded diaries.

## The rule that decides about the rules
The top floor of the drawing asks for an answer: who changes the charter, and with how much difficulty? The Brazilian Constitution is a good model of a graded answer. An ordinary law changes by one path. The Constitution itself only changes by **three fifths** of the votes, in two rounds, in each House. And some matters cannot even be the object of a proposal that tends to abolish them, such as the secret ballot and individual rights and guarantees [@cf1988, art. 60, § 2 and § 4].

Those are three degrees of rigidity in the same document. An architecture charter can bear the same three, at human size:

| Degree | In the Constitution | In Banco Alameda's charter | Who changes it |
|---|---|---|---|
| Light | Ordinary law | Examples and record templates | The architecture team |
| Hard | Amendment | Rules and weights | The affected areas, with leadership |
| Out of reach | Clauses that cannot be abolished | Verification required by regulation | Nobody inside |

The same text brings a second good idea. The transitional provisions set a **revision** for after five years from promulgation, by absolute majority, lighter than an amendment [@cf1988, ADCT, art. 3]. Those who wrote it knew that they did not know everything, and agreed in advance on a date when changing would be less hard. An architecture charter does the same with one line: *valid for six months; on 15 March, we review it with the cases in hand*.

The scheduled revision settles a deadlock of founding. Wary areas accept an imperfect rule when they know there will be a day to correct it. Without that date, each one fights for the perfect rule now, because it imagines that it will be for ever.

## A veto only works if whoever vetoes cannot be punished for it
"The risk authority decides" fits in four words. Making it true demands more. The rule of Brazil's National Monetary Council on risk management shows how much. It orders the bank to appoint a director for risk management and builds protections around the post [@cmn4557, art. 44]:

- The duties must be **written** into the internal rules.
- The person acts independently and may speak to the risk committee, to the chief executive and to the board **without the executive directors present**.
- Access to the information needed is guaranteed.
- Other functions are allowed, provided there is no conflict of interest.
- Appointment and dismissal belong to the **board**, and not to the executives whom the person contradicts.
- If the person is dismissed, the fact is published, and the reasons go to the Central Bank.

Read the list backwards and it becomes a diagnosis. A veto is for show when whoever holds it depends, for bonus or post, on the person who asked; when they receive filtered information; when they must ask leave to take the matter up; or when they can be replaced in silence.

The detail about leaving is the cleverest. Dismissal is not forbidden. It is required to have an audience and a reason. In an internal charter, this fits on one line: *a change of the person in this role is communicated to the forum, with the reason*. The rule applies to institutions authorised by the Central Bank, within the scope it defines. To know what applies to yours, ask your legal or compliance area. The position of this function in the lines of defence is in [aula:tresLinhas].

## Setting up the committee is the light part
The Brazilian decree on the Federal Digital Government Strategy orders each body of the federal executive to set up a **digital governance committee**, or an equivalent, to deliberate on digital government and the use of technology. Each body's plans pass through it. The parameters for setting it up were left to a later act [@decreto12198, art. 5 and 6].

It is a Preliminary Phase by decree, and it has one virtue: it prevents the subject from having no table. The text does not say, nor could it, what makes the table work in each place: which requests arrive, who speaks for those who serve the public, what happens when the committee and the budget disagree. Whoever receives such an order has half of the Preliminary Phase done. The other half is the cases.

## Who writes the rule changes what it is worth
Ostrom's list brings a condition that governance charters usually skip. In the communities that lasted, **most of the people affected by the rule could take part in writing and changing it** [@ostrom2009, p. 422]. Translate that to the bank. A charter written by architects alone, however good, reaches the other areas as a rule from outside.

Two other conditions on the list deserve a place on your page. Sanctions start **mild** and grow with repetition. There is a **quick, cheap, nearby** place for settling conflicts [@ostrom2009, p. 422]. Compare that with what is seen in companies: the first failure produces a presentation to the directors, and a doubt about remit waits for the monthly committee.

The transposition has a limit. People who fish or irrigate share a resource that runs out and depend on it to live. The areas of a bank share systems and answer to a common leadership. What can be used is the question the list asks, and not a guarantee that the result will repeat.

::: exemplo The fifteen-minute desk
The fictional Banco Alameda created a place for the doubt "whose is this?". Every day, at 9.30, three people are available for fifteen minutes: one from architecture, one from risk and one from operations, in rotation. They do not decide the request. They decide **where it goes**, and write one line. In the first weeks the queue has ten doubts a day. When it falls to one, the examples in the charter already cover almost everything, and the desk becomes weekly. It is the condition of the quick, cheap place, at the smallest size we could imagine.
:::

## How many principles fit in a foundation
The temptation of the first week is to list everything you believe in. Kazem Haki and Christine Legner asked 26 experts what they thought of architecture principles. On a scale from 1 to 5, the statement "they should be few, so that they can be enforced and traced" scored 4.00. The idea that they should weigh on project decisions scored 4.38; on the choice of projects, 4.31; and on the **budget**, 4.08, with the greatest disagreement between people [@haki2021, p. 1370].

Expert opinion is not proof of effect. It does point, though, to the same place as the other studies in this lesson: money is where agreement ends. If a principle does not change the choice of a project, it is an engineering preference with a solemn name. If it does, it also saves work: without a written principle, each decision record argues the same foundation again, as [aula:principios] shows. Write down beside each one what it makes dearer. Alameda's first principle makes every campaign that promises an instant account dearer.

For a founding, we suggest **two principles, and four at most**, chosen by conflict, and not by importance. Ask: which argument repeats itself here every month? The principle that would settle it goes into the charter. "Systems must be secure" settles no argument at all, because nobody is against it. "No account opens with verification pending" does, because someone wants the opposite. The other principles can be born later, from the cases, at the pace that [aula:principios] describes.

## The team charter needs a plan too
The Preliminary Phase brings together people who will work with each other. Organisational psychology has studied the effect of writing down, at the start, how the team will function. John Mathieu and Tammy Rapp followed 32 teams of MBA students in a business simulation. Those that kept up high performance for longest had **both** things: a good charter for working together and a good plan for how to compete [@mathieu2009]. We read the abstract. It supports a single sentence, and a useful one: agreement about how to work, with no plan about what to do, did not hold up the result.

For an architecture team, the consequence is not to leave the Preliminary Phase with rules alone. Leave with the rules and with the first real case in the diary, with a date. The case is the subject of phase A, in [aula:fasea].

# quebre
## An assembly changed the rule in the middle of the game, and the game began again
Between 1987 and 1988, Brazil wrote the Constitution that is in force today. Before discussing any article, the National Constituent Assembly needed a Preliminary Phase of its own: a set of internal rules. The political scientist Sandra Gomes studied what those rules did to the outcome, and her article is one of the best readings we found for anyone setting up governance [@gomes2006]. Our interest here is the mechanism, and not the merit of either side.

The first set of rules was decentralised. The work began in 24 subcommittees, went up to thematic committees and reached a drafting committee, which put the text together. In November 1987, the draft had 496 articles [@gomes2006, p. 197-200].

Then came the detail that nobody had commented on. Under the rules, a passage approved by a few people in a committee could only be removed in the full assembly with **280 votes**, the absolute majority. Those who wanted to keep it did not have to gather anything. Those who wanted to change it had to gather half of the house plus one [@gomes2006, p. 205 and 208]. Nor was replacing a whole chapter allowed.

A bloc dissatisfied with the draft understood that the problem lay in the rule, and went after it. In January 1988, a new set of rules was approved by 290 votes to 16, with part of the house outside the chamber in protest [@gomes2006, p. 209]. It reversed the burden: from then on, **keeping** any passage required the 280 votes [@gomes2006, p. 210].

```svg alt="Two equal bars, with 250 votes and the cut-off line at 280. Under the first rule the text stays; under the second it falls" legenda="The blue bars are equal. What changed is who has to reach the yellow line. The 250-vote example is hypothetical; the rules are those of 1987 and 1988."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="42" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Rule 1: 280 votes to change</text><rect x="20" y="54" width="360" height="34" rx="4" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><rect x="20" y="54" width="225" height="34" rx="4" fill="#6aaeff"/><text x="132" y="77" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">250 in favour</text><path d="M272 46V96" stroke="#facc15" stroke-width="3"/><text x="280.0" y="77" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">280</text><text x="20" y="110" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">the text stays</text><text x="20" y="142" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Rule 2: 280 votes to keep</text><rect x="20" y="154" width="360" height="34" rx="4" fill="#17202c" stroke="#a9b7c6" stroke-width="1.5"/><rect x="20" y="154" width="225" height="34" rx="4" fill="#6aaeff"/><text x="132" y="177" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">250 in favour</text><path d="M272 146V196" stroke="#facc15" stroke-width="3"/><text x="280.0" y="177" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">280</text><text x="20" y="210" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">the text falls</text><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">same strength, opposite result</text></svg>
```

The cost came with it. The earlier amendments, apart from those proposed by citizens, fell. More than ten thousand new ones were presented. Questions that split the house in half risked having no majority at all, and the process only moved when the party leaders began to negotiate the text before the vote [@gomes2006, p. 211]. Nor did the bloc that changed the rule win everything it expected.

| What happened in the assembly | What to look for in your charter |
|---|---|
| Nobody noticed, at first, who needed 280 votes | Who must act for something to change? And for it to stay? |
| The committee that drafted the text did not resemble the full assembly | Does whoever writes the proposal represent whoever bears it? |
| The rule was changed when it was already known who would lose | Does the revision date exist before the quarrel? |
| Changing the rule annulled the work done | What happens to decisions taken under the old rule? |

The first row is the one most useful to daily work. In every charter there is a **side that wins by silence**. "The forum has five days to object; after that, it is approved" and "the forum has five days to approve; after that, it goes back" use the same forum, the same time and the same people. The results are opposite. If your charter does not say what happens when nobody answers, it has already chosen a side, and you do not know which.

A case study, however good, does not prove that the rule caused the final text. The author herself records the difficulty of separating the weight of the rules from the weight of people's values [@gomes2006, p. 218]. But she shows that the preferences measured at the start did not predict the outcome, and that the rule explains a good part of the difference.

## Competitors had to found a shared governance
Building rules between areas of one company is already hard. Brazil's Open Banking demanded it of competitors. Large banks, cooperatives, payment institutions and digital lenders had to decide together on the standards for sharing data, and each standard helped some and weighed on others. The rules of the Central Bank let us see how the founding was done, and then redone.

**First version, June 2020.** A circular created an **initial** structure on three levels: a council that deliberates, a secretariat that organises and technical groups that propose. The council had seven votes: three from institutions offering accounts and credit, separated by size; three from payments and digital lending; and one from an independent member. The Central Bank could attend, without a vote. The council's first task was to write its own internal rules, which had to be public. And the circular set the day by which the council would have to decide on the permanent structure: 25 October 2021 [@circ4032, art. 1 to 6].

**Second version, July 2024.** A resolution brought guidelines for the permanent structure, which was to operate by 2 January 2025 [@resbcb400, art. 1]. The number of votes in the general meeting came to follow how much each institution pays of the running costs, with a **ceiling of 3%** for any of them. Changing the statute requires **four fifths** of the possible votes. The senior management body has ten voting members, with seats reserved by category [@resbcb400, art. 5, 6 and 8].

| Founding problem | How the rules answered |
|---|---|
| Those with most money would rule everything | Votes by category; later, a ceiling of 3% |
| Those who write the rules would protect themselves | An independent seat; public internal rules |
| The provisional rule would become eternal | A set date for the permanent structure |
| Changing the rule would be tempting at the first defeat | Four fifths to touch the statute |
| A standard good for the sector and bad for the customer | What the body approves on standards depends on the Central Bank |

The third row brings the most human lesson. The initial date was October 2021. The guidelines for the permanent structure came out in 2024. The texts do not explain the interval, and so we will not guess. What can be seen is that, even with a regulator, a deadline and a rule, the provisional lasted longer than planned. In your company, with no regulator, count on that and write down what happens if the date passes.

Nor do we know, from the rules, whether this governance decided better than another would. They show the design, and not the result.

## Twenty-four posts with the same name and different powers
In 1996, a United States law created the post of head of technology in each large federal agency. Other laws widened the role, the latest in 2014. In 2018, the audit office of Congress compared 35 expected responsibilities with what the internal rules of 24 agencies said. **None** covered them all, and most covered little of planning and almost nothing of workforce management [@gao1893, p. 13-14].

The gap between name and power shows best in a comparison. In Agriculture, the person in charge took part in 19 of the 23 boards that review technology resources **without the right to vote**. In Transportation, they chaired or voted in 12 of 14 [@gao1893, p. 22].

```svg alt="Two rows of dots. In Agriculture, 19 of 23 boards in red, without a vote. In Transportation, 12 of 14 in green, voting or chairing" legenda="Each dot is a board that reviews technology resources. The colour shows the seat held by whoever runs that area in the agency. Both agencies have a post with the same name."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="20" y="38" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Agriculture: 23 boards</text><circle cx="28.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="43.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="59.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="74.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="90.4" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="106.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="121.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="137.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="152.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="168.4" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="184.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="199.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="215.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="230.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="246.4" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="262.0" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="277.6" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="293.2" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="308.8" cy="60" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><circle cx="324.4" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="340.0" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="355.6" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="371.2" cy="60" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="90" font-size="15" text-anchor="start" fill="#a9b7c6">in 19, present without a vote</text><text x="20" y="122" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Transportation: 14 boards</text><circle cx="28.0" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="43.6" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="59.2" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="74.8" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="90.4" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="106.0" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="121.6" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="137.2" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="152.8" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="168.4" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="184.0" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="199.6" cy="144" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="215.2" cy="144" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><circle cx="230.8" cy="144" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="174" font-size="15" text-anchor="start" fill="#a9b7c6">in 12, chairs or votes</text><circle cx="28" cy="212" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="42" y="217" font-size="15" text-anchor="start" fill="#a9b7c6">chairs or votes</text><circle cx="28" cy="236" r="6.5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="241" font-size="15" text-anchor="start" fill="#a9b7c6">present, no vote</text><circle cx="28" cy="260" r="6.5" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="42" y="265" font-size="15" text-anchor="start" fill="#a9b7c6">not stated in the report</text></svg>
```

Among the factors that helped, 13 of the 24 people named their position in the hierarchy. One said that, to book a meeting with the head of the agency, they had to write a document that passed through several desks first [@gao1893, p. 26]. And the post turns over: the median stay of those who held it permanently was 2.5 years, counting those who had already left. In an earlier audit, people in the post had themselves estimated 3 to 5 years for effective work [@gao1893, p. 8 and 67].

Put the two numbers together and the Preliminary Phase gains a reason that few people mention. If the sponsor leaves before the work matures, **the agreement must outlive the person**. Sponsorship lives in someone. A mandate lives in a document that the next person finds on the desk. Those who have only the first redo the Preliminary Phase with every change of director.

These are answers to a questionnaire and analysis of documents in one government. The report does not measure whether agencies with a well-described role spent better.

## Three ways of obeying the same order
Back to Hjort-Madsen's twelve agencies. The same obligation, in the same government and the same years, produced three patterns [@hjortmadsen2009, p. 339-344].

| Pattern | How many | What was seen | What the Preliminary Phase should have asked |
|---|---|---|---|
| Accepted | 3 | They did it to get the money; same routine | Where is the money decided? |
| Improved | 7 | They used the demand to put technology in order and catch the attention of their leaders | How do we reach business planning? |
| Transformed | 2 | A reform already under way used architecture as an instrument | Which larger change already has an owner? |

The bottom row holds the best news and the greatest warning. In the two cases where something deep changed, the force came from outside architecture. This suggests a piece of advice for the phase: look for the change that leadership **already wants**, and offer the charter as a tool for it. These are twelve cases, with about 21 people interviewed, at the beginning of adoption, and the classification is the researcher's.

## Starting the pilot before knowing who decides
Finland chose two agencies to test its national enterprise architecture method. The projects began **before** there were governance processes or defined authorities above them [@seppanen2014, p. 33]. There was plenty of autonomy, and no destination. The doctoral study by Ville Seppänen, who followed both, describes what came next: projects driven by technology, difficulty in getting the right people, and support from leadership that those interviewed considered insufficient [@seppanen2014, p. 90 and 113-114].

One of the remarks sums up the original problem: the person doubted that it could ever succeed if the technology area owned and coordinated the work [@seppanen2014, p. 97]. The project responded with more communication about the benefits. Communicating better does not change whose desk it is.

The order can be debated. Waiting for national governance to be ready might have meant never starting. The safer lesson is another one: a pilot without governance serves to **find out which decisions were left without an owner**. If that is the agreed product, it is a success. If the agreed product is a model, it ends in a drawer.

## The organisation chart shows an arrow, and the arrow does not command
Hjort-Madsen's thesis also brings the case of a large hospital in Copenhagen. On paper, three layers defined the architecture: the national health authority, the body that brought together the region's hospitals, and the hospital itself. The drawing suggested that the upper two could dictate the course of the lower one. The analysis found something else: in practice, **nobody had a clear mandate** to demand the integration requirements from the hospital [@hjortmadsen2009, p. 17].

Anyone who saw only the drawing would blame the hospital's rebellion. Those who interviewed people heard a system owner say that enterprise architecture would probably mean little for his choices [@hjortmadsen2009, p. 18]. He was not disobeying. He was describing reality.

The test for your organisation is short. Take each arrow in the governance drawing and ask: when did the box above last say no, and the one below stop? An arrow without an example is a wish. Mark it with a dashed line until the first case appears.

## The architecture that only documents
Researchers at the University of St. Gallen asked participants at events in the field, in Germany and Switzerland, how architecture management worked in their companies. The data from 94 answers formed three groups. The largest, with 53, had governance, influence on design and an integrating role. Another, with 22, looked after the business and had low values in almost everything else. The third, with 19, served as a source of information for technology, with no influence on decisions [@aier2011, p. 650].

In a second survey, the first group reported achieving more in almost all the benefits asked about, with scores of around 3 on a scale of 5. The group turned only towards the business came last [@aier2011, p. 651-652]. The result troubles anyone who imagines that the way out is to swap the technology extreme for the business extreme.

A Preliminary Phase can decide this without noticing. If the charter says what the team **documents** and does not say what it **decides**, a practice of the third kind has been born. The test is in the verbs. Count how many are "survey", "map" and "maintain", and how many are "approve", "refuse" and "recommend by such a date". The answers are perceptions of people who attend architecture events, and the survey does not follow companies over time. The association may run both ways: companies that decide well may give architecture more room.

## What Brazilian agencies say decides success
Karoll Ramos, in a doctorate at the University of Brasília, interviewed people in charge of technology in federal agencies and gathered 259 factors they considered critical for governance. Three appeared most often: aligning the technology plan with the institution's plan, **having the areas that serve the public take part** in that plan, and mapping processes [@ramos2015, p. 180]. She crossed the interviews with the database of the Federal Court of Accounts on technology governance. Two thirds of the factors coincided in the two sources [@ramos2015, p. 180].

The second factor is the heart of the Preliminary Phase, spoken by those who live the problem: the area that serves the public must be in the room when the rules are made. The limit of the study lies in its target. It explains the score on the court's index, which is a measure of governance declared in a questionnaire, and not the service that the citizen received.

## "Support from leadership" explains everything and, for that reason, explains little
Almost every list of success factors begins with support from leadership. Raymond Young and Ernest Jordan went beyond the list: on the basis of case studies, they argue that it is the **most** important factor for project success, and not one among many [@young2008]. We read the abstract.

Accept the thesis and the question gets harder. Support how? A case study that ends well almost always finds leaders who gave support, partly because what succeeds receives support. For the Preliminary Phase, swap the adjective for acts that can be counted in the quarter:

- Did leadership **refuse** any project for going against a principle?
- Did it answer a deadlock in the forum in less than a week?
- Did it ask for a recorded decision before approving a budget?
- Did it defend the risk authority when that person said no to someone important?

Four "no" answers describe leaders who like architecture and do not use it. It is better to know that in the first week. The list is this lesson's, and counting acts has a weakness too: leaders can learn to produce them.

## A founding that never ends, a founding that takes over
Two opposite diseases appear in this phase.

**The one that never ends.** The team discusses principles for four months, because a principle is comfortable and a real request is not. The sign is the lack of cases: nobody has brought a request with a name. The remedy is a short deadline and the rule that the charter is only approved after deciding three real requests.

**The one that takes over.** The architecture team writes the charter and, by coincidence, everything passes through it. Whoever writes the rule on the upper floor gains power on the lower one, and it is naive to pretend otherwise. The sign is in the count: in how many lines does architecture decide? In how many can someone undo what it decided? An honest charter has at least one situation in which architecture loses.

## Who loses when the rule is written down
**Those who decided by custom.** A coordinator has settled the doubts about customer records for ten years, by word of mouth. The charter hands that to the forum. Nobody consulted her, and she finds out from the minutes. The bank loses its best source of cases and gains an opponent with good reason.

**Those without a seat.** The rules speak of teams, and the contractor who runs the queue is not a team on the organisation chart. One question per charter corrects part of this: who bears the effect and is not on this list?

**Those who speak another language inside the company.** "Risk authority", "forum", "principle" are the words of whoever writes. A person at the counter with a good reason to take a request up may not know which mark to declare. If using the charter demands vocabulary, it protects those who already had a voice.

**When not to do the phase.** With a single team, a spoken agreement will do. If leadership has already decided and wants the forum's signature, the charter will be used as decoration, and refusing to write it may be the best service. If there is an open crisis, solve the crisis with whatever rule exists and write the charter later, using the crisis as the first case.

# agora
## The one-page charter
This is the document that the Preliminary Phase delivers. It is filled in for Banco Alameda, with fictional data. If yours does not fit on one page, it is probably deciding cases and not rules.

| Field | Filled in |
|---|---|
| Scope | Opening personal accounts, from the channel to the core system |
| Who asked, and what they expect | Director of operations: 90% of accounts ready within one working day |
| Principle 1 | No account opens with verification pending |
| Principle 2 | Each piece of data has one official source |
| Who decides, from most to least serious | Risk authority; directors, for spending above the limit; forum; team |
| If more than one rule fits | The most serious applies; the other areas are told |
| If nobody answers | Forum: approved in 5 days if it can be undone. Risk: remains refused |
| Doubt about remit | Fifteen-minute desk, every day, 9.30 |
| What we removed from the method | Full description of the current state; technology catalogue |
| People and time | Three people for six months, half their diary; budget from the director of operations |
| Where it is kept | Four shelves: principles; decisions; models and maps, with a date and an owner; ready-made standards |
| Who changes this charter | The affected areas, with leadership; the examples, the architecture team |
| Validity | Until 15 March, with a review based on the recorded cases |

Three fields have more evidence behind them: what happens when nobody answers, from the Constituent Assembly; where the money comes from, from the twelve United States agencies; and the expiry date, from the Constitution and from Open Banking. The others are good practice with no test that we found. The four shelves are the author's practice, and the date on the maps has a reason: an old drawing misleads more than a missing one. **When not to use it:** a single team, or fewer than about twenty decisions between areas ahead.

## One week, from invitation to signature
| Day | What to do | What not to do |
|---|---|---|
| 1 | Gather the last twenty decisions between areas. Note who decided and how many desks each one visited | Open a document of principles |
| 2 | Talk, one by one, with those who decide today, including by custom. Ask what must not be lost | Announce the new rule |
| 3 | Write two principles and the rules, with the areas in the room. Each one argues a case in which the rule harms it | Discuss the case that is on fire |
| 4 | Pass ten of the twenty requests through the rule. Mark disputes and gaps | Correct the rule at each case; note it and correct at the end |
| 5 | Adjust, agree what happens in silence and the review date. Leadership signs | Book another meeting to close the text |

The second day is the one most often skipped and the one that prevents most enmity. The individual conversation finds out who loses with the rule **before** it is announced, and sometimes finds out that the custom was better than the proposal.

## The conversation with the person who will lose the decision
The dialogue is fictional. For ten years, the customer records coordinator has decided which system counts when two of them disagree. The charter hands that to the forum.

- **Architect:** When two systems disagree about the status, you are the one who settles it today. I want to understand how.
- **Coordinator:** I look at the date of the last update and at whether the customer was called. The system never tells you about the call.
- **Architect:** That is not written down anywhere. The proposal is that the forum should define the source, because four teams depend on it now.
- **Coordinator:** So you are going to decide something that I know and you do not.
- **Architect:** That is the risk. Three requests. That you write down the five strangest cases you have seen, so that we can test the rule with them. That you have a vote when the subject is customer records. And that you say, in March, whether the rule turned out worse than you.
- **Coordinator:** And if it did?
- **Architect:** The charter says that it changes. And you are on the list of those who change it.

Three things hold that conversation together. The architect asked before announcing. He acknowledged the loss aloud. And he offered actual power, a vote and a place in the review, and not thanks.

## Exercises
::: exercicio 1. Principle, rule or task?
Classify each sentence and say where it lives: charter, examples or to-do list. (a) "Each piece of data has one official source." (b) "A request that affects more than one team goes to the forum." (c) "Survey the systems that store addresses." (d) "This charter is valid until 15 March." (e) "Changing the wording of the acceptance touches a control, because it supports the consent."
:::
::: solucao
(a) Principle: it guides choices and does not say who decides. Charter. (b) Decision rule. Charter. (c) Task. To-do list; if it appears in the charter, someone confused founding with working. (d) A rule about the rule itself, from the top floor. Charter. (e) An example that teaches how to recognise the mark. It goes to the examples, which the team can update without reopening the charter.
:::

::: exercicio 2. The order hides a choice
A charter reads by the first that fits: 1. spending above the limit, directors; 2. touches a control, risk; 3. several teams, forum. The weights agreed in the meeting were: control 3, spending 2, teams 1. (a) On which requests does the charter go wrong? (b) What is the smallest repair? (c) Which repair will survive the next edit of the text?
:::
::: solucao
(a) By part (c) of the theorem, the pair out of order is spending and control. The charter goes wrong on every request that has **both** marks, with or without several teams: the directors decide what belonged to risk. That is two combinations among the eight possible with three marks. (b) Swap lines 1 and 2. (c) Write the weight beside each rule, and the sentence "the most serious applies". Swapping lines works until someone reorders the page.
:::

::: exercicio 3. Is it worth preparing?
A network of schools expects 15 decisions between areas this year. Today, 6 of the last 20 went to the wrong desk, and each cost 40 hours. The preparation costs 60 hours and should reduce the proportion to 10%. Is it worth it? And if it is a single school, with 4 decisions?
:::
::: solucao
Today, $p_0 = 6/20 = 30\%$. The expected gain is $15 \times (0.30 - 0.10) \times 40 = 120$ hours. Against 60 of preparation, it is worth it. With 4 decisions, the gain is $4 \times 0.20 \times 40 = 32$ hours. It is not.

A mature answer distrusts the 30%: it is 6 in 20, and the true proportion may be much lower or higher. It also asks whether the single school could manage a preparation of 10 hours, an afternoon with five written lines. Then it becomes worth it again. The size of the preparation is a choice, and not a given.
:::

::: exercicio 4. The side of silence
Rewrite the sentence "the forum has five days to analyse" in three ways: one in which silence approves, one in which it refuses and one in which it sends the request up. Say to whom each version gives power.
:::
::: solucao
**Approves:** "with no answer in five working days, the request is approved and the areas are told". It gives power to whoever asks and punishes a slow forum. It suits what can be undone.

**Refuses:** "with no answer in five working days, the request remains refused". It gives power to those who do not want change and to those who do not read their inbox. It suits a mandatory control.

**Sends up:** "with no answer in five working days, the request goes to the director of operations, with a record of the delay". It gives power to leadership and makes the queue visible. It suits what is hard to undo. If almost everything goes up, the forum is too small or badly designed.
:::

::: exercicio 5. Find the veto for show
The charter of a fictional bank says: "the head of risk may veto any launch". Other information: she reports to the commercial director; she receives the request two days before the launch; her bonus depends on revenue from new products; she has vetoed nothing in three years. Compare this with the protections in the regulation and propose three changes, in order.
:::
::: solucao
Three protections are missing: independence from whoever asks, because she reports to the commercial side; access to information in time, because two days do not allow analysis; and absence of conflict, because the bonus grows with what she ought to stop.

A defensible order: **first, the time**, because it changes next week: requests arrive with twenty days' notice, or do not enter the calendar. **Then, whom she reports to**, because it needs leadership and corrects the cause. **Finally, the bonus**, which depends on the annual cycle. Whoever puts the reporting line first is also right, if leadership is willing now.

"Vetoed nothing" proves nothing on its own. It may be a show, or it may be that nobody brings absurdities because they know that she exists. Ask for the requests that **changed** after passing through her.
:::

## A qualifying question: three weeks, four versions of the truth
The fictional Alameda Group has bought a finance company. You are asked for the Preliminary Phase of the joint architecture, in three weeks. The data are invented and contradict each other.

- The chief executive says: "you have a free hand". The finance company's technology budget is still approved by its own director.
- The finance company has an architecture committee with impeccable minutes. Of the last 40 decisions, 38 were approved unanimously, and the average response time was 34 days.
- The bank has a charter with three rules. In a sample of 20 decisions between areas, 9 passed through two desks or more. The risk area says that "hardly anything reaches" it. The channel team says that "everything goes to risk".
- A regulation requires a certain identity control to be verified before the opening. The finance company verifies afterwards, within 24 hours, and says that the regulator has never complained.
- The person who coordinates the finance company's committee is the most respected person there, and was passed over for your post.

**Question.** What do you deliver in three weeks? Who decides what, for how long, and what is left out on purpose? Defend it against the best alternative.

::: solucao Commentary and criteria
There is no single answer. One defensible response:

**One matter does not wait.** The identity control leaves the scope of negotiation: the finance company's practice needs to be examined now by compliance and legal. "The regulator has never complained" describes luck, and not authorisation. Architects do not interpret the regulation alone.

**A free hand without a budget is sponsorship without a mandate.** Before the first rule, one question to the chief executive: do the finance company's technology expenses above such an amount pass through the joint charter, yes or no? If not, the scope of the Preliminary Phase shrinks, and that is said in writing.

**The committee's numbers deserve another reading.** Unanimity in 38 of 40, with a wait of 34 days, is compatible with a rubber stamp: the hard cases are settled beforehand or do not even arrive. Looking at the two that were not unanimous teaches more than the 38.

**The bank's contradiction is settled with data.** If "hardly anything reaches us" and "everything goes there", the two areas are talking about different things. Nine in twenty with more than one desk suggests that requests **pass** through risk without risk deciding. Taking the nine and retracing the route costs one day.

**Delivery.** A provisional charter for six months, with three rules, only for decisions that cross the two companies. What is internal stays as it is in each. The finance company's coordinator writes the charter too, and has a vote. The review date is set.

**The best alternative** adopts the bank's governance outright. It is quicker and clear, and it wins if the companies are to merge within a few months. It loses if the finance company is to stay separate, because it arrives as a victor's rule.

| Criterion | Insufficient | Good | Excellent |
|---|---|---|---|
| Authority | Trusts the free hand | Notices that the budget is somewhere else | Turns it into a yes or no question and says what changes in each case |
| Evidence | Quotes the numbers as they came | Distrusts the unanimity | Proposes the smallest check that separates the explanations |
| Mandatory control | Treats it as a forum matter | Sends it to risk | Separates what is urgent, what is legal and what is design |
| People | Ignores the coordinator | Invites them to take part | Gives a vote and a place in the review, and expects the conflict |
| Size | Designs the permanent governance | Reduces the scope | Says what was left out, why, and until when |
:::

## A research project that fits in a semester
**Question.** Does a decision charter tested on cases before it is signed reduce the proportion of decisions that pass through more than one desk?

**Method.** In an organisation with at least six similar units, draw lots for the order in which they receive the five-day workshop. Measure, each month, the proportion of decisions between areas that visited more than one desk. Compare units that have been through it with those still waiting. The random order allows the difference to be attributed to the workshop with more confidence than a before and after.

**Data.** Records of requests, minutes and a short interview with whoever asked. Define "wrong desk" before looking at the data, with two people classifying separately.

**Threats.** The units talk, and one unit's charter leaks to another. The workshop may improve recording, and so make more detours appear. Six units are few: the study will give a direction, and not a precise number.

**What would already be a contribution.** The initial measurement. We did not find, in our search, a study that counts how many desks an architecture decision visits.

# lembrar
## What is firm and what is a bet
| Claim | Strength | Basis |
|---|---|---|
| Reading by the most serious gives the same result in any order | Proved | The theorem in the lesson |
| Those who already have a side read the same information differently | High | Experiments with randomly assigned roles [@babcock1997] |
| Reversing the burden of the majority changes what can be approved | High for the mechanism | One well-documented assembly [@gomes2006] |
| A post created by law can be left without power to decide | High | 24 agencies, with rules compared [@gao1893] |
| Without control of the budget, architecture becomes a formality | Medium | Three of twelve agencies, one researcher [@hjortmadsen2009] |
| Rules last longer when those affected help to write them | Medium, in another field | Shared natural resources [@ostrom2009] |
| Doing the Preliminary Phase improves the outcome of the architecture | Low | No comparison found |

The last row deserves the same honesty as in the neighbouring lessons. Nobody that we found has compared organisations with and without this phase. What supports the advice is a set of mechanisms known from other places, and a sum that says **when** it does not hold.

## Three open discussions
**Does writing create authority or only describe it?** For Buchanan and Tullock, the rule agreed beforehand organises what comes later. For Hjort-Madsen, architecture tends to reinforce arrangements that already exist. The two ideas can live together if the charter plays the part of a **test**: the first decision that crosses someone powerful shows whether it describes or commands. Until then nobody knows, not even those who wrote it.

**Ask for participation or spare people?** Ostrom suggests that those affected should write. The sum of costs says that each extra area makes agreement dearer. One way is to take part in the rule and delegate in the case: many people in the week of the charter, few in each decision. What is not known is how long that legitimacy lasts when people change posts.

**One person, one vote, or each according to what they pay?** Open Finance stayed in the middle, with votes proportional to funding and a ceiling of 3%. Inside a company, the question appears in disguise: should the area that funds the platform weigh more in the forum? There is no general answer. There is an obligation to write the answer down before anyone needs it.

::: aberto Three questions and a path for each one
**1. How long does a charter take to stop applying?** Method: gather dated charters and draw decisions taken 3, 12 and 24 months later, asking whether the desk that decided was the one foreseen. Threat: decisions outside the charter may not be recorded. **What would change this lesson:** if adherence is already low at three months, the six-monthly review we suggest comes too late.

**2. Which side of silence produces least regret?** Method: for requests of similar seriousness, draw lots between "approved on expiry" and "goes up on expiry", with the agreement of leadership, and count how many were undone within six months. Ethical threat: nothing that touches a control or a customer enters the draw.

**3. Who leaves marks out, and why?** Method: reread by lot requests that did not go up and interview whoever asked, without punishment. Separate lack of knowledge, haste and intention. Threat: the promise not to punish must be true, or the data are worthless.
:::

## What to take from here
The Preliminary Phase is short when it asks the right question. It is not "which documents does the method ask for?". It is "when two reasonable people disagree, what happens?". A good charter answers that on one page, says what silence means, protects those who can say no, and marks the day on which it will be corrected.

The sign that it worked appears later, and it is discreet. Someone important wants an exception, opens the charter, sees who decides, and takes the request to the right desk without phoning first. The next lesson, [aula:fasea], starts there: with who decides already agreed, what is left is to agree what to promise.
