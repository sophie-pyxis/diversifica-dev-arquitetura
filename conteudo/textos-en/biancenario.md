# ideia
## A scenario is a sample of the work, and every sample leaves something out
The first pass showed what the scenario is for: talking and finding dependencies. It remains to say what kind of knowledge it produces, because that is where teams go wrong.

BIAN's 2020 guide asks for a scenario with a clear beginning, end and goal, and with enough content for a business person to judge it. And it rules out four readings: it is not prescriptive, it does not impose a serial link, it is not exhaustive and it need not repeat what another scenario has already shown [@bianguia, p. 47]. An exchange on the drawing means that a dependency exists **in that case**. When and how it happens is left open.

::: definicao Scenario, in this lesson
A finite list of **exchanges**, from the event that sets the case off to the state in which it ends. Each exchange has someone who asks, someone who answers, the verb and the reason. The scenario states "in this case, this was needed". It does not state "this is all there is".
:::

The definition has a consequence that guides the whole lesson. A scenario proves **presence**. If the exchange appears on the sheet and everyone agrees, the dependency exists. It does not prove **absence**: what is not on the sheet may not exist or may not have been remembered. That is why the greater value does not lie in drawing the sheet. It lies in questioning it.

## The same word serves four trades
People who come from another field bring another scenario in their heads.

| Trade | What it calls a scenario | What it uses it for |
|---|---|---|
| Interaction design | A concrete story of someone using something | Thinking about use without freezing the solution |
| Requirements engineering | A situation described with goal, context, actors, resources and episodes | Finding and validating what the system has to do |
| BIAN | A sequence of requests between domains | Showing the role of each domain in one case |
| Strategic planning | A possible future | Testing the strategy against what may change |

John Carroll, from the first trade, sums up the strength of the idea: scenarios are concrete and flexible at the same time, they admit several points of view and they bring together people with different knowledge [@carroll2000].

The second trade has a Brazilian school. At the Pontifical Catholic University of Rio de Janeiro, Karin Breitman and Julio Leite worked with a model in which a scenario has a goal, a context, resources, actors and episodes, uses natural language and is tied to a lexicon of the field's own words [@breitman1998, p. 1-2]. The point about the lexicon deserves the attention of anyone who uses BIAN. Before swapping "block" for Control, it is worth writing down what "block" means to the people who deal with customers.

The fourth trade does not appear again in this lesson. It is on the list to prevent the meeting in which half the room is talking about a customer and the other half about 2035.

Practice has always been more varied than the textbooks. Klaus Weidenhaupt and colleagues visited industrial projects that used scenarios, in the late 1990s, and saw that real use often falls outside what the books describe, and that teams had trouble managing the collection of scenarios [@weidenhaupt1998]. If your team has invented its own way of writing the sheet, it is in good company. What you cannot do without is the date and the name of whoever maintains it.

## Three gaps the sheet gives away
A journey that has been questioned properly reveals three defects that a map of domains, alone, conceals. Each one has a visible sign on the sheet.

::: definicao Missing domain
An exchange in which nobody can say **who answers**. The work exists, and no domain on your map is responsible for it.
:::

::: definicao Step with no owner
An event that calls for action, with or without a deadline, and from which **no exchange leaves**. Everyone knows that it happens. Nobody was asked to act.
:::

::: definicao Repeated conversation
The same question put **more than once** to the same person, or the same data fetched again by domains that could have been given it.
:::

The names and definitions are this lesson's. The first defect shows at the tip of the arrow. The second shows where there should be an arrow and there is none. The third shows when you count identical arrows. Three readings of the same sheet, then, each with the eye in a different place.

```svg alt="Three panels. In the first, an arrow reaches a box with a question mark. In the second, an event with no arrow at all. In the third, three areas point at Joana with the same question" legenda="Each gap needs the eye in a different place: at the tip of the arrow, where there is no arrow, and on identical arrows."
<svg viewBox="0 0 400 348" font-family="system-ui"><rect width="400" height="348" fill="#0f1419"/><text x="12" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Missing domain</text><rect x="12" y="38" width="130" height="40" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="77" y="63" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Case</text><path d="M142 58H245" stroke="#a9b7c6" stroke-width="2.5"/><path d="M254 58l-12 -7v14z" fill="#a9b7c6"/><rect x="256" y="38" width="132" height="40" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="322" y="63" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="12" y="112" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Step with no owner</text><circle cx="32" cy="144" r="14" fill="#facc15"/><text x="32" y="150" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">!</text><text x="56" y="150" font-size="15" text-anchor="start" fill="#e6edf3">the review ended</text><text x="388" y="150" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">no arrow</text><text x="12" y="200" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Repeated conversation</text><rect x="12" y="222" width="100" height="66" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="62" y="260" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Joana</text><path d="M284 227H123" stroke="#c084fc" stroke-width="2.5"/><path d="M114 227l12 -7v14z" fill="#c084fc"/><rect x="286" y="214" width="102" height="27" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="337" y="232.5" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Contact</text><path d="M284 259H123" stroke="#c084fc" stroke-width="2.5"/><path d="M114 259l12 -7v14z" fill="#c084fc"/><rect x="286" y="246" width="102" height="27" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="337" y="264.5" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Case</text><path d="M284 291H123" stroke="#c084fc" stroke-width="2.5"/><path d="M114 291l12 -7v14z" fill="#c084fc"/><rect x="286" y="278" width="102" height="27" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="337" y="296.5" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Card</text><text x="200" y="332" font-size="15" text-anchor="middle" fill="#e6edf3">“Who are you?”, three times</text></svg>
```

## The journey belongs to the person, and the scenario belongs to the house
Katherine Lemon and Peter Verhoef reviewed the research on customer experience and sorted the touch points by who controls them: the company, its partners, the person herself and the world around her [@lemon2016, p. 76]. A journey passes through all four. A BIAN scenario shows the first well, shows the second when there is a domain at the border, and tends to say nothing about the last two.

| Who controls it | Example in this lesson's journey | Does it appear in the scenario? |
|---|---|---|
| The co-operative | Customer service, app, block | Yes |
| Partners and the financial system | The other bank, the Pix directory | At the border |
| The person herself | Borrowing a phone, finding the co-operative's number | Almost never |
| The world around her | Police station, mobile operator, family | Almost never |

Keep the last column in mind. What the scenario does not show goes on happening, and sometimes it is what decides whether the journey ends well.

## What belongs to the neighbouring lessons
Mapping an action to a verb is the subject of [aula:bianapi]. Finding your way around BIAN's areas is in [aula:bian] and [aula:areabian]. The inner shape of domains belongs to [aula:sd]. The route of an incoming Pix payment, with hold and return, is in [aula:pixreal]; the payroll loan, in [aula:consignado]. Choosing between waiting for the answer and receiving a notice belongs to [aula:sincassinc]. Sharing out responsibilities in a matrix belongs to [aula:raciprojeto].

# imagine
## What the rehearsal shows, and what the audience never sees
**Where it is right.** In rehearsal, the gap shows up in the body. The actress holds out her hand for the letter, and there is nobody on the other side. The script said "she receives the letter" without saying from whom. Reading aloud would have passed over it. Walking through the scene does not.

**Where it misleads.** The play has a script, and the rehearsal is there to follow it. In the bank, the script is being discovered. When the scene gets stuck, the fault may lie with the cast or with the play, and the rehearsal does not say which.

**What it hides.** There is work between the scenes. Someone changes the set in the dark, someone keeps the key to the theatre, someone stays late waiting for the electrician. None of that is on any sheet, and without it there is no play. Bank journeys have this work in the dark too: the person who checks a list every morning because one day it went wrong. Always ask who that person is.

# preveja
## "We have all the domains, so none is missing"
A reference list helps to find what is missing, and this has been measured. Chetan Arora, Mehrdad Sabetzadeh and Lionel Briand worked with three industrial cases. They asked experts to build models of the domain, removed requirements on purpose, in simulation, and watched how much support the model lost. The answer was almost proportional: the more you leave out, the more elements of the model have no match. And the sensitivity to a **missing** requirement was more than four times greater than to an **incomplete** one [@arora2019].

The reading for us: comparing the journey with BIAN's map tends to show what is absent altogether and to let through what is half done. "Nobody looks after the devices" shows up. "The block does not cover the card that lives inside the phone" slips by.

The study measured whether the clue **exists** in the model. The authors warn that it is still unknown whether people manage to use it [@arora2019]. Having the map on the wall is not the same as consulting it.

## "If each area does its part, the journey works"
It is the most common prediction, and the one a single sheet can most quickly disprove. Imagine six perfect areas, each fulfilling everything in its description. If an event is in nobody's description, it sits still, and the six go on being perfect.

Medicine knows the phenomenon well. Richard Cook, Marta Render and David Woods call discontinuities in care **gaps**. They are most visible at the boundaries: a change of shift, a transfer from one hospital to another. Most are anticipated and bridged by the people who work there, and so they seldom turn into accidents [@cook2000].

The finding has two sides. Gaps are normal, and not a sign of bad people. And whoever bridges them is often invisible, until the week they go on holiday.

## "The customer tells it once, and the system remembers"
Those who design the journey looking at systems see an open case and assume the account is in it. Those who listen to the calls tell another story. Make a prediction about your own work: how many times does someone who loses a phone state their document number before the problem is over? Write a number down. Then listen to three calls, with authorisation, and count.

## "We will find the problems in the meeting"
Adam Porter, Lawrence Votta and Victor Basili set 48 graduate students, in 16 teams of three, to look for faults in specifications. One group read freely, another with a checklist, another with a script in which each person looked for one type of fault. The third way found more. And the meeting that gathered the findings brought no net gain [@porter1995].

The study uses "scenario" for the reading script, and not for a customer journey. We take one thing from it: **dividing the search** between people works better than asking everyone to look for everything. The next part applies this to the three gaps. The participants were students, and the specifications were small.

# rodar
## The evening Joana's phone was taken
Cooperativa Ipê already had its three payment scenarios. Dalva proposed a case in which everything goes wrong at once. The story, the times and the amounts are invented. The Pix rules quoted are real, and the sources are beside them.

**6.40 pm.** Joana's phone, unlocked, is taken at a bus stop. **6.52 pm.** A Pix payment of R\$ 1,800.00 leaves her account. **7.10 pm.** From her sister's house, she rings the co-operative.

Asking each area for its piece gives you a scenario in an hour. The team made the first sheet that way, with the truth of what happens today. The domains and verbs were checked against the files of release 14.0 on 30 December 2026 [@bianrepo].

| No. | Who asks | Who answers | Verb | What for |
|---|---|---|---|---|
| 1 | Joana | ContactHandler | Initiate | Record the contact |
| 2 | ContactHandler | PartyAuthentication | Evaluate | Find out whether it is her |
| 3 | ContactHandler | CustomerCase | Initiate | Open the case |
| 4 | CustomerCase | PartyAuthentication | Evaluate | Find out whether it is her, again |
| 5 | CustomerCase | PositionKeeping | Retrieve | See what left the account |
| 6 | CustomerCase | CreditCard | Control | Block the card |
| 7 | CreditCard | PartyAuthentication | Evaluate | Find out whether it is her, once more |
| 8 | CustomerCase | **?** | ? | Take the stolen phone off the trusted list |
| 9 | CustomerCase | FraudDiagnosis | Evaluate | Examine the 6.52 pm Pix |
| 10 | CustomerCase | PaymentRail | Request | Ask for the money to be recovered |
| 11 | (the Pix directory) | PaymentRail | | Give notice that the other banks' review has ended |
| 12 | CustomerCase | Correspondence | Initiate | Write to Joana |
| 13 | Joana, with a new phone | PartyAuthentication | Evaluate | Get back in |

The sheet looks good. It has a beginning, an end and familiar domains. Now the real work starts.

## First reading: who answers?
Rui read only the third column and stopped at row 8. "Who looks after the list of devices?" Caetano answered that it was the app. "So if Joana rings, who takes it off the list?" The app only took a device off the list at the request of someone **inside** the app. Joana no longer had the app.

It was a domain missing from Ipê's map. The data existed, in a table the screen team had created three years earlier, with no business owner.

The reference list helped to put a name to it. In BIAN, three domains touch the subject. IssuedDeviceAdministration looks after credentials issued to customers, from cards to passwords, and has a part about devices. CustomerAccessEntitlement keeps what each customer may do, by channel and device. PartyAuthentication assesses, among other things, the device that presents itself [@bianrepo].

Choosing between them called for a distinction nobody had made. **The phone is Joana's. The credential that lives inside it was issued by the co-operative.** The team decided:

- the credential on each device, with its issue and cancellation, goes to IssuedDeviceAdministration;
- what Joana may do on each channel, with temporary restrictions, goes to CustomerAccessEntitlement;
- the question "is this device trustworthy now?" goes to PartyAuthentication, which consults the other two.

BIAN gave the candidates. The decision was Ipê's, and it is written down with its reason.

## Second reading: where does no arrow leave from?
Dalva covered the columns and read only the **events**, including those that come from outside. She stopped at row 11.

When a customer disputes a Pix payment as fraud, her bank opens a recovery of funds in the Central Bank's directory. The banks that received the money have up to 7 calendar days to review it. When the review ends, the recovery changes state. Then comes the part that matters: the payer's bank has **72 hours to ask for the return**. If it does not ask, the directory closes the recovery by itself, and the other banks release the money they were holding [@guiamed, p. 15-16, 18].

Dalva asked: "who, here, notices that the review has ended?" The system received the change of state and stored it. Nobody looked. "And who asks for the return?" Silence.

The co-operative had done everything right up to that point. It opened the request quickly, listened to Joana, examined the case. And it could lose her money for want of an arrow. The step with no owner did not show on the sheet because the sheet shows only what somebody does.

```svg alt="Timeline from Friday to Tuesday. The 72-hour deadline starts on Friday at 5 pm and ends on Monday at 5 pm. The checks are on Friday and Tuesday at 9 am" legenda="The yellow bar is the deadline. The green marks are the mornings when somebody looks at the list. Monday, in red, is a public holiday."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">October 2026</text><path d="M20 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="28" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">Fri 9</text><path d="M110 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="110" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">Sat 10</text><path d="M200 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">Sun 11</text><path d="M290 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="290" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b">Mon 12</text><path d="M380 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="372" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">Tue 13</text><path d="M20 68H380" stroke="#a9b7c6" stroke-width="2.5"/><rect x="50" y="92" width="270" height="38" rx="7" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="185" y="117" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">deadline: 72 hours</text><path d="M20 150V190M380 150V190" stroke="#34d399" stroke-width="4"/><text x="28" y="176" font-size="15" text-anchor="start" fill="#34d399">check</text><text x="372" y="176" font-size="15" text-anchor="end" fill="#34d399">check</text><path d="M320 130V214" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="314" y="212" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">ended Mon, 5 pm</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M50 111H320"/></circle><text x="200" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">The whole deadline fitted between two checks.</text></svg>
```

## Third reading: who has already asked this?
Bento, from customer service, counted how many times Joana answers each question. He needed no system: he listened to the calls.

| Question | How many times | How many were needed |
|---|---|---|
| Who are you? | 4 (rows 2, 4, 7 and 13) | 2: one on the call, another with the new phone |
| What happened? | 3 | 1 |
| Which payments do you not recognise? | 2 | 1 |

The fourth identity check has a reason to exist: it is another day, on another device. The two in the middle have none. They exist because each area trusts only its own question.

There is a cost you can count. If each check takes 90 seconds and each account 4 minutes, the excess is $2 \times 1.5 + 2 \times 4 = 11$ minutes per case. With 1,200 cases a year, that is 220 hours of calls. And there is a cost that stays out of the sum: Joana tells three times, to three strangers, how they took the phone out of her hand.

## The clock changed the order of the exchanges
The first sheet had no times. When Bento added them, the team saw something else.

| Time | What happened |
|---|---|
| 7.10 pm | Joana rings |
| 7.14 pm | Identity confirmed |
| 7.22 pm | Case opened |
| 7.40 pm | Card blocked |
| 7.48 pm | Another Pix leaves, for R\$ 900.00 |
| 8.02 pm | The phone's access is cut, through a request in the screen team's chat group |

Between the identity being confirmed and the access being cut, 48 minutes went by. The second Pix left in that interval. The scenario had the right content; the task list was complete. What nobody had asked is **which exchange cannot wait**.

## The sheet rewritten
The second version has 14 exchanges. What changed is the order, one domain, one owner and what travels with the request.

| No. | Who asks | Who answers | Verb | What goes with it, or the deadline |
|---|---|---|---|---|
| 1 | Joana | ContactHandler | Initiate | |
| 2 | ContactHandler | PartyAuthentication | Evaluate | Returns a proof: "confirmed at 7.14 pm, valid for this case" |
| 3 | ContactHandler | CustomerAccessEntitlement | Update | **Before anything else:** cut the access |
| 4 | ContactHandler | IssuedDeviceAdministration | Control | Cancel the credential on the device |
| 5 | ContactHandler | CustomerCase | Initiate | Carries the proof and the account, already written down |
| 6 | CustomerCase | PaymentRail | Request | Open the recovery, within minutes |
| 7 | CustomerCase | CreditCard | Control | Carries the proof; does not ask again |
| 8 | CustomerCase | PositionKeeping | Retrieve | |
| 9 | CustomerCase | FraudDiagnosis | Evaluate | After opening, and not before |
| 10 | CustomerCase | Correspondence | Initiate | Reference number, deadline and what may go wrong |
| 11 | PaymentRail | CustomerCase | Update | "The review has ended" |
| 12 | CustomerCase | PaymentRail | Request | Ask for the return. **Deadline: 72 hours.** Owner: Dalva |
| 13 | CustomerCase | Correspondence | Initiate | The result, whatever it is |
| 14 | Joana, with a new phone | PartyAuthentication | Evaluate | New credential straight after |

The order between 6 and 9 comes from the rule. The bank must not judge the merits or ask for documents, such as a police report, before opening the recovery. It may ask afterwards. The guide recommends opening within 10 minutes of the end of the call, and sets a limit of 30 minutes between complaint and opening in 95% of cases [@guiamed, p. 14]. The first sheet examined first and opened later. It looked like prudence and spent the time in which the money might still be there.

```svg alt="Two time bars. In the first, the phone can reach the account for 52 minutes, and another Pix leaves at 7.48 pm. In the second, the cut comes at 7.15 pm" legenda="The exchanges are almost the same. The order changed, and with it the time of exposure. Invented times."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="12" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">First sheet</text><rect x="20" y="66" width="312" height="24" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><rect x="332" y="66" width="48" height="24" rx="5" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="2"/><text x="20" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">7.10 pm</text><text x="380" y="60" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">cut 8.02 pm</text><circle cx="248" cy="78" r="9" fill="#facc15"/><text x="248" y="112" font-size="15" text-anchor="middle" fill="#facc15">7.48 pm: another Pix</text><text x="12" y="150" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Rewritten sheet</text><rect x="20" y="186" width="30" height="24" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><rect x="50" y="186" width="330" height="24" rx="5" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="2"/><text x="20" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">7.10 pm</text><text x="100" y="180" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">cut 7.15 pm</text><text x="215" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">the rest of the case can take its time</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">Red: the stolen phone can still get in.</text></svg>
```

## "Block" meant four different things
The longest discussion of the afternoon was about one word. Dalva asked each area to write, without talking, what happens when someone says "block".

| Area | "Block" means | Can it be undone? |
|---|---|---|
| Customer service | Nobody gets into the account through the app | Yes, with new proof |
| Cards | The card stops buying | It depends: suspended comes back, cancelled does not |
| Fraud | Money that came in is held | Yes, after the review |
| Legal | A court order freezes the balance | Only by whoever ordered it |

Joana says "block everything". She wants the first and the second. She hears from someone that "the account is blocked" and understands that she will not be able to pay the rent. That is something else: her bills go on being paid, and what stopped was that phone's access.

This is the job of Breitman and Leite's lexicon: the scenario uses the field's own words and is tied to a list in which each one is explained [@breitman1998, p. 1]. Ipê began to use three expressions: **cut the access**, **suspend the card** and **hold the amount**. BIAN's verb stayed in the next column, for those who integrate systems. In the sentence spoken to Joana, neither vocabulary appears.

## Which gap do we repair first?
The three readings produced too many gaps for two months of work. The team put numbers on them, all invented, to compare the main ones over a year with 1,200 cases.

| Gap | Sum | Amount a year |
|---|---|---|
| Access cut late: a second Pix leaves in 6% of cases, R\$ 900 on average | 1,200 × 0.06 × 900 | R\$ 64,800 |
| Return not asked for: 35% of cases would have something to return, 18% miss the deadline, R\$ 640 on average | 1,200 × 0.35 × 0.18 × 640 | R\$ 48,384 |
| Repeated questions: 220 hours at R\$ 60 | 220 × 60 | R\$ 13,200 |

The order of the exchanges comes first, and it is the cheapest to change: it needs no new system, it needs the agent to cut the access before opening the case.

The sum has an injustice built in. The first two rows are **customers'** money; the third is a cost to the co-operative. Adding all three hides who pays. And none of them measures what Joana feels when she repeats the story. The team settled on the order of the table and noted why the third must not be left for ever: it is the only gap that affects **every** case.

## The rule that assumes a phone in your hand
One last finding came from Joana, or from the person playing her. The rule obliges banks to offer the dispute inside the app, without depending on an agent [@guiamed, p. 27]. It is progress for many people. For someone who has lost the phone, the main door is inside the device the thief took.

The guide provides for the customer service route as an alternative [@guiamed, p. 14, 27]. The scenario shows that, in **this** journey, the alternative is the only one. So it has to work at 7.10 pm on a Friday, over a borrowed phone, for someone who does not know her own account number by heart.

## A calm journey has the three gaps too
So as not to learn from disaster alone, the team repeated the exercise on an ordinary day. Mário asks for a higher limit on his card. He is already a customer, and everything goes well.

| No. | Who asks | Who answers | Verb | What happened |
|---|---|---|---|---|
| 1 | Mário, in the app | CreditCard | Update | Asks for a limit of R\$ 6,000 |
| 2 | CreditCard | Mário | | "Send us your proof of income" |
| 3 | Mário | **?** | ? | Sends a photo of his payslip |
| 4 | CreditCard | CustomerCreditRating | Retrieve | Looks up the credit rating |
| 5 | CreditCard | Correspondence | Initiate | "Your limit is now R\$ 4,500" |

**Who answers?** In row 3, the photo went to a mailbox read by three areas. BIAN has a domain for document services, with published files [@bianrepo]. Ipê had the work and had nobody responsible for it: how long to keep the payslip, who may see it, when to delete it. The question about personal data is in [aula:lgpd].

**Where does no arrow leave from?** Mário asked for 6,000 and received 4,500. A partial refusal is an event, and nobody was asked to explain the reason. He will ring.

**Who has already asked?** Two months earlier, Mário had sent the same payslip for a loan.

No alarm rang and no indicator turned red. The journey ended "successfully". Calm gaps cost less per case and happen a thousand times more often.

## A second way in
There is a federal programme, Celular Seguro ("Safe Phone"), in which a person reports the theft and partner institutions are alerted to take measures, such as blocking bank apps. The person may also register someone they trust to raise the alert [@celularseguro]. If the co-operative took part, the journey could begin **without Joana on the line**: an alert arrives, and the first exchange is the cut.

It does not fit on the same sheet. The trigger is different, the proof of identity is different, and there is no conversation. The team opened a second scenario, "an outside alert arrived", with a question at the top: if the alert was a mistake, who gives the access back, and on what proof?

# linhas
## Each row of the sheet has five fields, and the empty one tells you more than the full one
A well-written exchange answers five questions: who asks, who answers, with which verb, for what reason and what goes with it. The first pass used three fields and the wait. When the scenario is there to find gaps, the empty fields are the product.

| Empty field | What it usually means | The question that settles it |
|---|---|---|
| Who answers | A missing domain, or a disputed responsibility | If this fails today, who gets called? |
| Who asks | An event with no owner | How does anyone find out? |
| Verb | A badly defined action, or one the domain does not offer | What changes in the world if it works? |
| Reason | An inherited exchange, which may not need to exist | Who would miss it? |
| What goes with it | A question that will be repeated later | What will the next person have to ask again? |

The practical rule is to forbid filling in out of politeness. "To be decided", with a name and a date, is worth more than a plausible domain written so that the sheet looks nice.

## Two absences have a shape, and the third needs a count
It is worth writing the three gaps precisely enough for a program to look for them. A scenario is a list of exchanges $t = (a, b, v, q)$: $a$ asks, $b$ answers, $v$ is the verb and $q$ is what is asked or sent. Add the set $E$ of the **events** in the case, including those from outside, and mark which ones **call for action**.

- **Missing domain:** there is an exchange with $b$ empty.
- **Step with no owner:** there is an event in $E$ that calls for action and is not the cause of any exchange.
- **Repeated conversation:** the same question $q$ appears in more than one exchange, with the same expected answer, and nothing has changed between them.

You find the first by reading the list of exchanges. You find the third by counting. You cannot find the second in the list of exchanges at all: you need to have written $E$ beforehand. That is why it is the most dangerous, and the one that most often escapes. **Make the list of events before the list of exchanges**, with different people if you can.

## The table of who asks what
To find a repeated conversation, turn the sheet round. Put the questions in the rows and the domains in the columns. Mark P for whoever asks **Joana**, C for whoever consults another domain, R for whoever receives it ready and D for whoever is responsible for the information.

| Information | ContactHandler | PartyAuthentication | CustomerCase | CreditCard | FraudDiagnosis |
|---|---|---|---|---|---|
| Confirmed identity | P | D | P | P | |
| Account of what happened | P | | P and D | | P |
| Disputed payments | | | P and D | | P |
| Stolen device | P | | C | | |
| Number to call back | P | | P | | |

This is the first version of the journey. The work consists of swapping P for R wherever the answer already exists. The aim is not one P per row at any price. When the risk changes, asking again is protection. The question that separates the cases: "if the answer were different from the first one, would we do something different?". If not, it is habit.

Health care separates three kinds of continuity, and the division helps here. Jeannie Haggerty and colleagues, in a synthesis made in Canada, speak of continuity of **information**, when what is known goes along with the person; of **management**, when the actions follow a coherent plan; and of **relationship**, when somebody stays [@haggerty2003].

| Continuity | Break in Joana's journey | Repair |
|---|---|---|
| Of information | Each area asks again | The proof and the account travel with the case |
| Of management | The review ends and nobody asks for the return | An owner for the next step, with a deadline |
| Of relationship | Three strangers hear the same story | A name and a number to go back to |

Systems tend to repair the first and stop. The authors say that continuity is what the **person** experiences, and not what the organisation arranged [@haggerty2003]. The case may hold all the data, and Joana may still feel that she is starting from nothing.

## A 72-hour deadline does not fit inside "we look every working day"
The team wanted to solve the step with no owner through a routine: someone looks at the list every morning, at 9 am, from Monday to Friday. It seems enough for 72 hours. It is worth doing the sum.

::: teorema When a periodic check guarantees the deadline
A new state gives a deadline $J$ for acting. The check happens at fixed times, with a longest interval $G$ between two in a row. After seeing it, the person takes at most $d$ to act. The action always comes within the deadline if and only if $G + d \le J$.
:::

::: demonstracao
The state may change right after a check. The wait until the next one comes as close to $G$ as you like, and never exceeds it. Adding the action, the total time in the worst case approaches $G + d$. If $G + d \le J$, no case misses the deadline. If $G + d > J$, choose a change so close to the check that the wait exceeds $J - d$; that case misses the deadline.
:::

Now the numbers. From Monday to Friday at 9 am, the longest interval runs from Friday at 9 am to Monday at 9 am: $G = 72$ hours. Since $J = 72$, any $d$ above zero already fails the routine. It does not guarantee even an ordinary week.

With a public holiday, the loss stops being theoretical. Take a case on the 2026 calendar: the review ends on Friday 9 October, at 5 pm. The deadline runs in hours, and not in working days, and ends on Monday 12 October at 5 pm. The 12th is a national holiday in Brazil. The next check is on Tuesday at 9 am, 88 hours after the change and **16 hours after the end**.

| Routine | $G$ | With $d = 4$ h | Guarantees 72 h? |
|---|---|---|---|
| Working days, at 9 am | 72 h | 76 h | No |
| Working days, with a Monday holiday | 96 h | 100 h | No |
| Every day, at 9 am | 24 h | 28 h | Yes |
| The system gives notice within minutes, with someone on call | under 1 h | close to 5 h | Yes |

Ipê chose the last row, with the third as a reserve: a notice that fails in silence is another step with no owner.

## How long does Joana wait? Add the deadlines, and not the hopes
Customer service wanted an honest sentence to say on the first evening. The guide lets you build it from the maximum time for each step [@guiamed, p. 15-18].

| Step | Who acts | Maximum time |
|---|---|---|
| Review the suspicion | Banks that received the money | 7 calendar days |
| Ask for the return | Joana's bank | 72 hours |
| Return | Each bank that received, one after another | 6 hours each, in 99% of cases |

With one bank on the other side, that is 7 days, plus 3 days, plus 6 hours: 10 days and 6 hours. If the money passed through four banks, the last step reaches 24 hours, and the total 11 days. The guide makes the same remark about the four banks [@guiamed, p. 17-18].

The deadline says when she will have an **answer**, and not that she will have the money. The return reaches whatever balance there is in the receiver's account. If the account is empty, the request is refused for lack of funds, and banks that followed the rules are not obliged to cover it with their own money [@guiamed, p. 16, 18].

The sentence Ipê approved: "We have cut the access and opened the request for the return. The answer may take up to 11 days. We may recover everything, part of it or nothing, because it depends on what is still in the other account. Bento will ring you next Friday, even if there is no news."

The last part costs the most and is worth the most. It turns a silence into an agreement.

## What the rule says must be told, and to whom
The other side needs to hear as well. The Pix regulation says that the receiver must be told promptly when the amount is held in the account and when the return is completed [@bcb1, regulation, art. 41-F]. Ipê's sheet did not have this exchange, because that evening it was the payer's bank. The following week, it will be the receiver's.

Hence a rule for journeys that cross institutions: **write the sheet from both sides**. The same case becomes two sheets with a shared centre. The exchanges at the border have to appear on both, with the same name and the same deadline. If one sheet says "within minutes" and the other says "on the next working day", the gap lies in the difference.

## Three rules you can read straight off the sheet
From what we have seen comes a short examination, which fits in a forty-minute meeting.

1. **Every tip has a name.** No exchange without someone who answers. If two domains dispute it, write both and mark who decides, with a date.
2. **Every state with a deadline has a way out.** For each event that calls for action: which exchange it sets off, who the owner is and what happens if the deadline passes.
3. **Every repeated question has a reason.** Either the answer travels with the request, or it is written down which risk justifies asking again.

A fourth rule came from the clock: **mark the exchange that cannot wait**. In every scenario of harm in progress there is an action that stops the bleeding. It comes before recording, classifying and saying thank you.

## Putting scenarios together gives a map, and the map grows only where you have walked
BIAN calls the map of available connections among a group of domains a wireframe. If the scenario is a trip, the wireframe is the street plan [@bianguia, p. 49]. It is usually assembled from the exchanges in a collection of scenarios [@bianguia, p. 50].

::: teorema A map built from scenarios never shows a connection that nobody travelled
Let $W(C)$ be the set of connections that appear on some sheet of the collection $C$. If $C \subseteq C'$, then $W(C) \subseteq W(C')$. And a real connection that is on no sheet of $C$ is not in $W(C)$.
:::

::: demonstracao
If a connection is in $W(C)$, it appears on a sheet of $C$. That sheet is also in $C'$. So the connection is in $W(C')$. The second statement is the definition itself, read backwards.
:::

The result seems plain, and its consequence is often forgotten. A map that has stopped growing may be complete, or may have been fed always with the same kind of story. Five scenarios of successful payment do not discover the domain that looks after stolen devices.

The release notes for 14.0 show BIAN itself growing this way: the section on what is new lists five payment scenarios, from external transfer to card payment, and new connection diagrams for payments, cards and products [@bian14, p. 21-22].

## How many sheets to write? Six instead of thirty-two
Joana's evening has variations. Take five yes-or-no questions: was the phone unlocked? Did any Pix go out? Was the card in the phone's wallet? Did she come to the branch, instead of ringing? Has she got her number back? That makes $2^5 = 32$ combinations, and nobody writes 32 sheets.

A software testing technique offers a middle way: choose a small set in which **each pair** of conditions appears together in all four combinations. For five yes-or-no questions, six sheets are enough.

| Sheet | Unlocked | Pix sent | Card in the phone | Came to the branch | Got the number back |
|---|---|---|---|---|---|
| 1 | no | no | no | no | no |
| 2 | no | no | no | no | yes |
| 3 | no | yes | yes | yes | no |
| 4 | yes | no | yes | yes | no |
| 5 | yes | yes | no | yes | yes |
| 6 | yes | yes | yes | no | yes |

We checked with a program that the ten pairs of columns show all four combinations, and that with five sheets this is impossible. The technique covers pairs. A defect that appears only when three conditions meet may escape. And the table does not know what is serious: sheet 6, with the phone unlocked, a Pix sent and the card inside, deserves more time than sheet 1.

The guide speaks of fifteen to twenty scenarios for an area such as payments or customer servicing, depending on the scope [@bianguia, p. 49]. Six variations of one journey fit within that number.

## Three measures tell you whether the sheet came true
An approved sheet is a promise. Three numbers, taken from the records, say whether it is being kept, and each one corresponds to a gap.

| Gap | Measure | Ipê's starting point | Warning sign |
|---|---|---|---|
| Missing domain | Cases in which someone had to ask by message or internal phone | 38 in 100 | Any request outside the system to cut access |
| Step with no owner | Longest time between "review ended" and the house's action | Unknown | Going beyond 24 hours |
| Repeated conversation | Identity checks per case | 4 | More than 2 |

The values are invented. Notice the second row: the co-operative did not know its own number. That is common. Nobody measures what nobody owns.

Use the **longest** time, and not the average, when there is a deadline. If 99 cases take one hour and one takes 80, the average is 1.8 hours and looks splendid. That one missed the 72 hours. And distrust the first measure if it falls too fast: people may have stopped recording the request made on the side, and not stopped making it.

## How much have we still not seen?
Two pairs read the same sheet without talking. The first found 12 gaps, the second 9, and 6 were the same. That is 15 different gaps. By the two-list sum, explained in [aula:dependencia], the estimated total is $12 \times 9 / 6 = 18$. Some 3 would be missing.

Read it as a floor. Lionel Briand and colleagues compared estimates of this kind with real inspections: they tend to fall below the truth, and with few people none is precise enough [@briand2000, p. 1, 3]. The number serves one decision: is another round worth it? Three or more estimated gaps, in a case that touches money, call for one more.

# quebre
## Two correct sheets can create a third that nobody wrote
The first pass broke for want of a sheet. There is a more treacherous break, in which every sheet is right.

Ipê wrote two scenes about blocking. In scene A, customer service orders a block on the app and the card; later, reinstatement orders both to be released. End: everything released. In scene B, a release from an old case arrives late, for both; then customer service orders a block on both. End: everything blocked. Each scene is coherent, and the team approved both.

Now look through the eyes of each domain, which sees only what reaches it.

| | What the app receives | What the card receives |
|---|---|---|
| Scene A | block, release | block, release |
| Scene B | release, block | release, block |
| The scene nobody wrote | block, release | release, block |

```svg alt="Three rows and two columns. In scene A, app and card receive block and then release. In B, release and then block. In the third, dashed, each one receives a different order" legenda="Compare the third row with the two above, one column at a time. Each column has already appeared in an approved scene; the whole row has not."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="150" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">App</text><text x="310" y="26" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Card</text><text x="10" y="70" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Scene A</text><rect x="86" y="40" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="159" y="75" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="159" y="65" font-size="15" text-anchor="middle" fill="#fb8b8b">1. block</text><text x="159" y="87" font-size="15" text-anchor="middle" fill="#34d399">2. release</text><rect x="240" y="40" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="313" y="75" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="313" y="65" font-size="15" text-anchor="middle" fill="#fb8b8b">1. block</text><text x="313" y="87" font-size="15" text-anchor="middle" fill="#34d399">2. release</text><text x="10" y="146" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Scene B</text><rect x="86" y="116" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="159" y="151" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="159" y="141" font-size="15" text-anchor="middle" fill="#34d399">1. release</text><text x="159" y="163" font-size="15" text-anchor="middle" fill="#fb8b8b">2. block</text><rect x="240" y="116" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="313" y="151" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="313" y="141" font-size="15" text-anchor="middle" fill="#34d399">1. release</text><text x="313" y="163" font-size="15" text-anchor="middle" fill="#fb8b8b">2. block</text><text x="10" y="222" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Nobody</text><text x="10" y="242" font-size="15" text-anchor="start" fill="#fb8b8b">wrote it</text><rect x="86" y="192" width="146" height="60" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="159" y="227" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700"></text><text x="159" y="217" font-size="15" text-anchor="middle" fill="#fb8b8b">1. block</text><text x="159" y="239" font-size="15" text-anchor="middle" fill="#34d399">2. release</text><rect x="240" y="192" width="146" height="60" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="313" y="227" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700"></text><text x="313" y="217" font-size="15" text-anchor="middle" fill="#34d399">1. release</text><text x="313" y="239" font-size="15" text-anchor="middle" fill="#fb8b8b">2. block</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#e6edf3">Each column sees only its own queue.</text></svg>
```

In the third row, the app thinks it is in scene A. The card thinks it is in scene B. Each follows an approved sheet. The result is an app released and a card blocked, a state that both sheets forbid.

Rajeev Alur, Kousha Etessami and Mihalis Yannakakis studied this trap. Their example is more frightening: two operators adjust, in a plant, two quantities that have to be equal. Two correct diagrams imply a third in which they come out different [@alur2003, p. 101]. The cause lies in the model: each part has only its own local view, and the behaviours combine in unexpected ways. They also show that one version of the problem can be checked by a program in acceptable time, with a list of the missing scenes [@alur2003, p. 100].

Sebastián Uchitel, Jeff Kramer and Jeff Magee made a method out of it. Implied scenes point at holes in the specification. Each one has to be judged by people: is it wanted or unwanted? The answer becomes a new scene, positive or negative, and the process starts again [@uchitel2004].

::: exemplo Ipê's repair
Both commands now carry the **case number**. Each domain keeps which case last blocked it, and accepts a release only from the same case. The late release, from an old case, is refused on both sides. The implied scene is no longer possible, and the team wrote one more sheet: "a release from an old case is refused and recorded".
:::

The question to take to the meeting, with no formula: "if two requests reach two domains in a different order, what happens?".

## The sheet does not show what the source drawing did not have
A journey reveals gaps inside the ground it covers. A Brazilian case documents the limit.

Carlos Eduardo da Silva, Eduardo Luiz Gomes and Soumya Sankar Basu created a method for drawing domains out of process models and applied it in the transport department of Natal, in the state of Rio Grande do Norte [@dasilva2022, p. 429-430]. The method was born in Gomes's master's dissertation, at the Federal University of Rio Grande do Norte [@gomes2020]. It is not BIAN, and the question is the same: which responsibilities appear when we follow the work?

The experts confirmed the result, with one exception: two contexts belonged to an outside body, and the method had not noticed. The reason was looked into: the information was not in the original process model [@dasilva2022, p. 441]. And something good happened. On seeing the map, the experts remembered other areas of the business, which were not in the processes studied, and wanted to include them [@dasilva2022, p. 441].

Two lessons. What the source drawing leaves unsaid, the analysis does not invent. And a concrete drawing on the table makes people remember what it lacks. The second effect may be worth more than the method.

The same article reports an application by two outsiders. They gave other names to two contexts, tied one of them to another area and left out the generic ones, such as document printing [@dasilva2022, p. 443]. Knowledge of the domain changed the answer. It is two processes and two people: good as a warning, and not as a measure.

## The reference model has its own gaps
Comparing your sheet with BIAN helps. It is worth knowing where BIAN itself goes quiet. The guide states that the definitions cover mainstream behaviour and the happy path, and that errors and exceptions were generally left out [@bianguia, p. 43]. The files confirm it. In the 2,689 event channels published for release 14.0, the notices are created, updated or notified. None says "expired", "failed" or "was abandoned" [@bianrepo]. The count is this lesson's, from 30 December 2026.

So the reference list is good for finding a **missing domain** and weak for finding a **step with no owner**. Anyone who uses BIAN alone as the answer key will declare complete a sheet that does not know what to do when the deadline passes.

One detail in the release notes asks for the same careful reading. The table of figures shows 362 end-to-end scenarios in 13.0 and the same 362 in 14.0 [@bian14, p. 6]. Further on, the document lists five new payment scenarios [@bian14, p. 21]. Five others may have left, or the table may not have been updated. The document does not explain, and we do not know. A catalogue's figure also needs someone responsible for it.

## The handover is the place where things get lost
The step with no owner and the repeated conversation are born at the same point: the passage from one area to another. The strongest evidence about it comes from hospitals. Amy Starmer and colleagues followed nine hospitals before and after a programme that standardised the handover at shift change, with training. Medical errors fell by 23% [@starmer2014].

Three cautions when bringing this to a bank. The study compared before and after, and other changes in the period may have helped. The programme included training and follow-up, and not only a form. And a shift hands a whole person over to another, while a banking journey hands pieces over to many places.

What we can use is the form: whoever hands over says what is left to do and what may go wrong, and whoever receives **repeats what they understood**. In exchanges between systems, that becomes three fields: next step, deadline and alarm condition. In row 12 of the rewritten sheet, that is exactly what had been missing.

## Whoever found the gap was left holding it
Read row 12 of the rewritten sheet again: *Ask for the return. Deadline: 72 hours. Owner: Dalva.* And remember why it is there. Dalva covered the columns, saw that nobody was watching for the end of the analysis and asked aloud. The room thanked her and wrote down her name.

Dalva's diary, four months later, at Cooperativa Ipê:

- the return of the Pix, with on-call duty;
- Mário's payslip, because she was the one who noticed it went to a mailbox without an owner;
- the second scenario, "an outside alert has arrived";
- the work she was hired for, which is looking after payments.

At the last scenario session, Dalva read the whole sheet and said: "It all looks right to me." Bento, from customer service, thought it odd. In the corridor, she explained: "I saw two gaps. I have no arms left for seeing gaps."

**This lesson's technique is still good. What failed is what the organisation does to people who use it well.** Whoever sees the step without an owner becomes the owner, and the room learns not to see.

### Nobody did this out of malice
The team wrote Dalva's name because they trusted her, and because an empty row is uncomfortable. Caetano, from the app, kept quiet for fear that it would fall to him, and felt relieved. Ivana, the general manager, likes people who "pick it up and sort it out", and said so at the end-of-year party while looking at Dalva. Dalva herself accepted. It was the money of someone like Joana.

Two studies help to see the bill. Mark Bolino and William Turnley surveyed 98 couples. The more individual initiative a person showed at work, as rated by the partner who lived with them, the higher the overload, the stress and the conflict between work and family [@bolino2005]. Diane Bergeron and colleagues examined records of 3,680 people at a professional services firm that appraised by results. Among those who gave the same time to their own tasks, the ones who spent **more** time helping the organisation had smaller pay rises and advanced more slowly [@bergeron2011].

We read both abstracts. These are associations: people who take more initiative may differ in many other ways. And the firm in the second study measured individual results; where help counts in the appraisal, the picture may change. The message for the sheet is modest. A row with somebody's name on it is also a piece of that person's career.

### Finding and carrying are two decisions
Rui, who runs the sessions, took a change in the sheet to Ivana. There are two columns where there was one: **who saw it** and **who answers for it**. The second is never filled in at the same meeting. The row stays as "no owner until Friday", and Ivana decides, with one compulsory question: *what comes off that person's desk?*

There were alternatives. A rota of owners shares the weight, and puts a 72-hour deadline in the hands of someone who has never seen the case. A team set up only for gaps relieves everybody and teaches departments to push things away. Ipê kept the manager's decision.

The return of the Pix went to the treasury, which had an on-call rota. The payslip went to credit. Dalva kept the second scenario, because she wanted to.

**The price.** Between the meeting and Friday, the row really has no owner, and a live case may fall into the hole. So, for gaps where a customer's money is running out, Ivana answers in person until then. She was called on a Sunday. And the treasury took six weeks to do well what Dalva used to do in two hours.

::: exercicio Hand back what fell into your lap
You pointed out a problem and left the meeting responsible for it, with nothing taken off your desk. Write the message you send, in up to six sentences, to whoever distributes the work. Then write the sentence that the person running the meeting should have said when you pointed out the gap.
:::
::: solucao
The message: "On Thursday I pointed out that nobody tells the family when a test is rescheduled, and the row was left in my name. The problem is serious and I want somebody to look after it well. Today it takes four hours a week, out of the monthly close. I see two ways: hand it to the call centre, which already phones families, or leave it with me, and the cost report goes to Nilo. I need the choice by Tuesday. Until then, I'll make the calls for this week's cases." The person running it: "Thank you for seeing that. We'll decide later who answers for it, and it doesn't have to be you."

**Marking, from 0 to 5.** Keeps the problem important, without regretting having raised it (1). States the cost in hours and what goes undone (1). Offers options that protect the people being served (1). Asks for a choice by a date and covers the interval (1). The sentence for whoever runs the meeting separates seeing from carrying (1).
:::

**One step up.** A principal counts, each quarter, how many rows each name carries, and distrusts a sheet on which only one person finds gaps. A general manager listens to her own praise. "Pick it up and sort it out" was said with affection, and the room understood the rule: seeing costs. In the year Dalva stopped speaking, the list of gaps got shorter, and Ivana showed it to the board as a sign of improvement.

## The examination that protects may empty the hands that protected
Cook, Render and Woods bring a warning against the rush to repair. The people at the sharp end build bridges over the gaps, and organisational change can destroy them unnoticed, besides creating new gaps [@cook2000].

Before the sheet was rewritten, someone in the back office, Marlene, used to open the Pix directory screen every late afternoon on her own account. Nobody had asked. If the co-operative automates the notice and moves Marlene to another job, it wins the common case. And it loses the eye that found it odd when a recovery was stuck, an amount looked strange, or a customer had rung in tears.

Ask before you redesign: "what does somebody do here that is not in the job description?". Put the answer on the sheet with the name of the work, and with due credit.

## When the sheet becomes theatre
**The approved scenario nobody uses.** Lemon and Verhoef record the criticism of mapping done only with insiders: it tends to be turned towards the organisation and not centred enough on the person served, which may explain why many such maps do not work [@lemon2016, p. 79]. If no real Joana has read the sheet, write that in the footer.

**The sheet that does not age.** Breitman and Leite followed scenarios through projects and saw that few stay unchanged. They merge, split, are consolidated and deleted. Treating this only as a change of version is not enough, because the change transforms the collection [@breitman1998, p. 7]. Ulf Bergmann's thesis, from the same university in Rio, works on the next problem: the information that ties requirements to the system becomes unreliable when each part evolves at its own pace, and he proposes recording the changes as transformations so as to update it automatically [@bergmann2003].

**The avalanche of exceptions.** The same authors, Breitman and Leite, give a name to a familiar effect: each exception leads to another scenario, which has exceptions, and the collection soon becomes unreadable. They call it the cascade effect [@breitman1998, p. 7]. This lesson's remedy is to choose by consequence: write the exception that changes what the person hears, loses money or breaks a deadline.

## Exceptions come in types, and the sheet usually has only one
Nick Russell, Wil van der Aalst and Arthur ter Hofstede separate five types of exception in processes: the task failed, the deadline passed, a resource was missing, a notice came from outside, a rule was broken [@russell2006, p. 4-6]. Run Joana's journey through them.

| Type | In the journey | Was it on the sheet? |
|---|---|---|
| Task failed | The cut in access did not respond | No |
| Deadline passed | The 72 hours went by | No |
| Resource missing | There is no fraud analyst at night | No |
| Notice from outside | The other bank disagrees that it was fraud | No |
| Rule broken | The Pix is more than 80 days old | No |

None of the five was on the first sheet. Five questions of one minute each produced five conversations. Teams tend to write only the first row, because it is the one that programs show.

## Whoever rang at 7.10 pm may not be Joana
The whole sheet assumes good faith. Read it once with somebody else on the line. Whoever took the phone may have the messages, the photos of documents and the sister's number. If they ring and say they are Joana, what do they get?

The exercise changes how you look at each exchange. Separate the actions into two groups.

| Action asked for by phone | If it is Joana | If it is the thief |
|---|---|---|
| Cut the access | Stops the harm | Bothers Joana for one evening |
| Suspend the card | Protects | Bothers Joana for one evening |
| Change the contact number | Helps | Hands over the account |
| Register a new device | Helps | Hands over the account |

The first two are safe even when the proof is weak: the worst case is a nuisance. The last two demand strong proof, of another kind and, if possible, at another moment. The team rewrote row 2: proof by phone is good for **closing** doors. Opening one calls for different proof.

The rule settles a conflict that seemed to have no way out. Customer service wanted speed, and security wanted rigour. Both were right, about different actions.

## Who the journey leaves out
**Those who cannot ring.** Joana had a sister nearby and spoke the language of customer service. Someone who does not use the phone by voice, someone who lives alone, a foreigner, a teenager with a joint account: each of them breaks row 1. Ask somebody to say "and what if it is…" about the **first** exchange.

**The person on the other side.** The account that received the Pix may belong to a swindler or to someone whose name was used. The hold reaches both. Ipê's sheet does not show that person, and ought to carry at least the sentence: "the other side has a journey too". It is in [aula:pixreal].

**Those who work at night.** Every "within minutes" on a sheet is somebody's shift. If the scenario creates on-call duty, the cost and the rest time are part of the decision.

## When not to write a scenario
- **To measure volume.** The sheet tells one case. Load is added up in another table.
- **To decide whether the exchange is synchronous.** The scenario shows the dependency, and the timing is another decision [@bianguia, p. 47].
- **To replace a rule.** The Pix rule is in the regulation, and the sheet is only a reading of it, with a date.
- **When only one person has the doubt.** Ask that person.

# agora
## A plan for ninety minutes
You need little: one case, a wall and people who do the work. The times are this lesson's suggestion.

| Minutes | What to do | What comes out |
|---|---|---|
| 0 to 10 | Choose **one** case with a date, a person and an end | One opening sentence and one closing sentence |
| 10 to 25 | List the events, including those from outside | The list $E$, with what calls for action |
| 25 to 45 | Write the exchanges as they are **today** | The first sheet |
| 45 to 60 | Three people, three readings: who answers, where no arrow leaves from, who has already asked | Gaps marked |
| 60 to 70 | Add times and find the exchange that cannot wait | The new order |
| 70 to 85 | Give each gap an owner and a date | The list of what is pending |
| 85 to 90 | Say who was not in the room | The invitation for next time |

Write what happens today, and not what ought to. The temptation to correct while writing erases precisely what you came to look for.

## The sheet for a step that had been orphaned
| Field | Ask for the return of the Pix |
|---|---|
| Event | The directory reports that the review has ended and allows the return to be requested |
| How we find out | An automatic look at the changes of state, every few minutes |
| Who acts | The case, in CustomerCase. Person responsible: Dalva; on her day off, Bento |
| What they do | Check the review and ask for the return, or record why not |
| Outside deadline | 72 running hours |
| House deadline | 24 hours |
| Alarm | At 24 and at 48 hours with no action; after 60 hours, it calls whoever is on duty |
| If it passes | The amount is released on the other side. Tell Joana the same day, plainly |
| How to test it | A simulated review that ends on a Friday at 5 pm, before a public holiday |

## Exercises
::: exercicio 1. Classify the gap
Say whether it is a missing domain, a step with no owner or a repeated conversation. (a) The customer changes address in the app, and the letter with the card keeps going to the old one, because the card keeps its own records. (b) A customer dies, and the family cannot find anyone to close the account: each area says it is another one. (c) A document sent by the customer arrives unreadable; the system marks it "unreadable", and nothing else happens.
:::

::: solucao
**(a)** A repeated conversation in waiting: the data exists in one place and the other does not receive it. Today the customer will have to tell it again. If nobody were responsible for the address across the whole house, it would be a missing domain as well.

**(b)** A missing domain **on that house's map**: the work exists, and nobody answers for it. Notice that several areas hold pieces. What is missing is someone responsible for the whole result.

**(c)** A step with no owner. The event was noticed and recorded, it calls for action, and no exchange leaves from it. Who should tell the customer?
:::

::: exercicio 2. The deadline and the routine
A dispute needs an answer within 48 running hours. The team checks the queue at 8 am and 4 pm, on working days only, and takes up to 3 hours to answer. Does the routine guarantee the deadline? What is the smallest change that does?
:::

::: solucao
The longest interval runs from Friday at 4 pm to Monday at 8 am: 8 hours on Friday, 48 on Saturday and Sunday and 8 on Monday, 64 hours. With 3 hours of action, that is 67, above 48. It does not guarantee it.

A check on Saturday at 4 pm leaves the longest interval at 40 hours, from Saturday at 4 pm to Monday at 8 am. With 3, that is 43, within the 48. **But** a Monday holiday takes the interval from Saturday at 4 pm to Tuesday at 8 am: 64 hours again. The change that always guarantees it is an automatic notice with someone on call, or a check on every day of the year, whose longest interval is 16 hours.
:::

::: exercicio 3. Is asking again a defect?
Joana confirms her identity when she rings. Ten minutes later, on the same call, she asks to raise her Pix limit. The system asks for a new check. Is it a repeated conversation?
:::

::: solucao
It is repeated and it has a reason. The risk changed: blocking is an action that protects, and raising a limit is one that exposes. If a swindler got past the first proof, the second, of another kind, may still stop him. Apply the lesson's question: "if the answer were different, would we do something different?". Yes.

What would be a defect: asking for **the same** proof again, because whoever answered the first will answer the second. And, on an account that has only now suffered a fraud, the right answer may be not to raise any limit on that call.
:::

::: exercicio 4. Find the scene nobody wrote
Two systems send commands to two diaries. Scene A: Reception books the visit in both; then Rescheduling cancels it in both. Scene B: Rescheduling cancels in both, referring to an old visit; then Reception books in both. Write an implied scene and propose a rule that prevents it without making the diaries talk to each other.
:::

::: solucao
Diary 1 receives "book, cancel". Diary 2 receives "cancel, book". Each one sees an approved scene. At the end, the first is empty and the second has a visit.

**Rule:** each command carries the visit number, and a cancellation is valid only for the number stated. In diary 2, the cancellation of a visit that has not yet arrived is kept and applied when it does arrive. Both end up the same, whatever the order. It remains to decide for how long to keep a cancellation with no match, and what to do when it never meets its visit.
:::

::: exercicio 5. How many sheets are needed?
A journey has four yes-or-no questions. Prove that four sheets are not enough for every pair of questions to appear in all four combinations, and show five that are.
:::

::: solucao
**Four will not do.** With four sheets, each pair of columns has to show the four combinations, once each. So every column has two "yes" and two "no". Swap "yes" for "no" throughout a column, where needed, so that the first sheet is "no" in all of them; this does not change the property. Each column is then defined by which sheet, among the other three, is also "no". There are three choices and four columns: two columns choose the same sheet and are identical. Identical columns never show "yes, no". Contradiction.

**Five will do.** Write 0 for "no" and 1 for "yes": 0000, 0111, 1011, 1101, 1110. In any pair of columns, the first sheet gives 00; the sheet in which the first column of the pair is 0 gives 01; the sheet in which the second is 0 gives 10; the other two give 11.
:::

## A qualifying case
::: exercicio 6. The journey of the account of someone who has died
Cooperativa Ipê receives 40 notices of death a month. The data are invented and, in part, do not agree:

- Customer service says that the family rings "three or four times" before it is settled. The accounts area says that the average time is 9 days.
- The family hands the death certificate to customer service, to cards, to insurance and to loans.
- Direct debits go on until the account is closed. In 6 of the last 40 cases, the account was debited after the notice.
- The insurance is claimed only if the family asks. Nobody knows how many did not ask.
- The director wants "one scenario per product". The customer service manager wants a single one.
- There is a budget for two months and four people.

Write, in up to one page: which scenarios to make, which gaps you can already see, what changes first and what you still need to know.
:::

::: solucao
There is more than one good answer. One of them:

**How many scenarios.** A single one for the trunk, with the family as the one who asks: gave notice, proved it, stopped what was running, learned what to do. Then a short one for each product that has its own rule. Drawing by product repeats the organisation that makes the family hand over the certificate four times.

**Visible gaps.** *Repeated conversation:* the certificate, four times. *Step with no owner:* nobody tells the family that there is an insurance policy. It is the most serious, because those who lose do not know that they lost. *Missing or disputed domain:* who is responsible for the whole case, and not for one product.

**The exchange that cannot wait.** Suspending the debits, at the first contact. Six cases in 40 are 15%, and each one is a family receiving a charge in the name of someone who has died.

**What changes first, within two months.** One contact person per family; the certificate received once and passed round; the suspension at first contact; the insurance looked up without being asked. None of that needs a new system.

**The numbers that do not agree.** Nine days may be the time for **accounts**, counted from complete documentation. The "three or four calls" happen before the clock starts. Measure from the first call to the last debit, with the family, in 20 cases.

**What you still need to know.** What the law allows before probate, from someone qualified to say so. How many families had insurance and were not told.

**Marking criteria.** Pointing at the insurance notice as a step with no owner (2 points); putting the suspension before everything else (2); explaining the difference in the numbers through the definition of the clock (2); choosing the number of sheets with a reason (2); including the family and those who answer the phone in the room (1); calling a qualified person for the legal part (1). An answer loses a point if it proposes a system before proposing an owner.
:::

## A small piece of research you can carry out
**Question.** Does dividing the three readings among three people find more gaps than three people reading everything?

**Method.** Two sheets of different journeys, each with 12 gaps planted by someone who does not take part. Six teams of three. Half start with divided reading on sheet 1 and free reading on sheet 2; the other half do the reverse. Thirty minutes per sheet.

**Measure.** Planted gaps found, by type, and gaps that were **not** planted and turned out to be real.

**Threats to validity.** Whoever does the second sheet has already learned from the first; that is why the order alternates. Planted gaps may be more visible than natural ones. Six teams show a direction, and not the size of an effect.

**Care.** Fictional journeys, with no real customer's case. Results per team, never per person.

# lembrar
## What is firm and what is a bet
| Statement | Degree | Why |
|---|---|---|
| A scenario proves presence, and not absence | Firm | Follows from the definition, and the guide says it is not exhaustive |
| Checking on working days does not guarantee a deadline of 72 running hours | Proved | A sum over the worst case |
| Correct sheets can imply an unwanted scene | Proved | A formal result, with the example rebuilt here |
| Reference lists help you see what is absent | Good evidence, in three cases | It is still unmeasured whether people use the clue |
| Standardising the handover reduces errors | Good evidence, in hospitals | The leap to banks is ours |
| The three readings find most of the gaps | A bet | It is this lesson's proposal; the research project tests part of it |

## Write the sheet first, or draw it from the records?
**In favour of writing it with people.** Only the conversation shows what nobody does. The system's record does not keep the arrow that does not exist, and the step with no owner is exactly that. The conversation also creates the agreement: those who wrote the sheet remember it.

**In favour of drawing it from the records.** People tell you the process they imagine. The system shows that the identity check happens four times, and not two. And it shows the rare paths that nobody remembers to mention.

**Where each side is right.** Use the record to correct the sheet: order, time, repetition. Use the conversation to find the gap and give it an owner. A team that looks only at records concludes that everything that happens is recorded. Marlene, who opened the screen every late afternoon, appeared in no record as part of the process.

## From the sheet to the architecture, one decision at a time
The scenario ends where the technical part begins, and the temptation is to leap straight to drawing systems. Each gap leads to a different type of decision.

| What the sheet showed | Decision it calls for | Where to study it |
|---|---|---|
| Missing domain | Who is responsible for the result and for the data | [aula:registrocontrole], [aula:mapacap] |
| Step with no owner | Notice, deadline, alarm and person | [aula:eventos], [aula:raciprojeto] |
| Repeated conversation | What travels with the request, and for how long it is valid | [aula:bianapi], [aula:canonico] |
| An order that matters | What stops the harm first | [aula:saga] |
| A scene nobody wrote | Identifying which case each command belongs to | [aula:idempotente] |

The table has a political use. When someone says "an integration platform will solve this", ask which row it solves. It is usually the third. The first two need a person who says "that is mine".

## Will a language model write the sheet for us?
It produces a plausible journey in seconds, with BIAN domains and verbs in place. The danger is in the word plausible. The three gaps are precisely the points at which your house **differs** from the plausible. A generated sheet fills row 8 with a domain that sounds right, and the question "who looks after the list of devices?" is never asked.

There is one good use: asking the tool to **attack** a sheet written by people. "Which outside event is missing here?", "which different order would break this?". It proposes, and whoever knows the work judges. It is the same division that Uchitel, Kramer and Magee made for implied scenes: the machine finds, the person decides whether it is wanted [@uchitel2004]. And never paste customer data or details of fraud defences into an outside tool.

## Open problems
::: aberto How do you know that a collection of scenarios is enough?
**Question.** At what point does a new sheet stop revealing new gaps?
**Method.** Record, in ten areas, how many unseen gaps each scenario brought, in the order in which it was written. Then compare with the following year's incidents.
**Threat.** Teams choose first the cases they remember best; the curve may flatten for lack of imagination, and not of defects.
:::

::: aberto Does the rewritten sheet survive daily operation?
**Question.** Six months later, do the exchanges happen in the agreed order?
**Data.** Records with times, compared with the sheet.
**Threat.** The record sees only what goes through a system. A phone call that settles the case looks like a deviation.
:::

::: aberto Who gains from less repetition?
**Question.** Does carrying the proof of identity from one area to another cut the person's time without raising fraud?
**Method.** A draw per call, with a risk limit and an agreed stop.
**Threat.** Fraud is rare, and the study may end with no cases to compare. What will count as evidence has to be agreed beforehand.
:::

These are the lesson's questions. In this search we found no study that answered them for BIAN scenarios, and that does not prove there is none.

## For Monday
1. Choose a journey that hurts and write only the list of **events**, including those that come from outside.
2. Beside each one that calls for action, put a person's name. Where the pencil stops, there is the step with no owner.
3. Listen to three customer calls, with authorisation, and count how many times the same question is asked.
4. Take an outside deadline and work out: longest interval between checks, plus the time to act. Compare.
5. Ask whoever has been in the house longest: "what do you check every day without anyone having asked?". Say thank you and write it down.

## What would make this lesson change its mind
If the Pix rule changes the deadlines, the 72-hour sum has to be redone; the reading date is in the sources. If a study shows that divided readings find no more than free reading, the ninety-minute plan loses its middle part. And if your journey has one area, one system and no handover, the sheet will confirm what you already know. In that case, spend the ninety minutes on another journey.
