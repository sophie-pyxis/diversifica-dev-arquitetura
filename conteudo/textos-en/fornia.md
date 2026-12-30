# ideia
## Three things a software contract did not have
Anyone who has bought a booking system knows the conversation: features, price, support, availability. A language model looks like one more item on the same list. It breaks three habits of that conversation.

**First: what you send is raw material.** A booking system keeps your data in order to give it back. A model supplier may want the same data to improve a product that other people use. That use has value for the supplier, and so it has to be forbidden or allowed in writing.

**Second: the product does not promise to be right.** A booking system that adds up wrongly is faulty. A model that invents a departure time is working as sold. The commercial contracts read for this lesson say so in plain words: judging whether the answer is right is up to whoever uses it [@openaicontrato2026, item 4.3; @anthropiccontrato2025, item D.3].

**Third: the product changes and retires.** The program you installed in 2019 still does the same thing. The model that answered yesterday has a date on which it goes off the air, and its replacement answers differently.

::: definicao Contracting AI, in this lesson
Buying the **use** of a model that another company trains, hosts and alters, and settling in writing what happens to what is sent, what is received, what changes and what goes wrong. The model is only one part of the purchase. The others are the rules around it.
:::

This lesson looks after the contract and the data. The choice between renting, buying and building is in [aula:makebuy]. The design of general clauses is in [aula:clausulas]. The risk of a model that decides about credit is in [aula:riscoia].

## "Do you keep it?" is a parcel of six questions
The first pass separated training from keeping. Keeping also comes apart into pieces, and each has its own clock. Here is what two suppliers' pages said on 28 December 2026.

| Piece | What it is | What was written |
|---|---|---|
| Abuse log | A copy for investigating misuse | Up to 30 days by default at OpenAI, unless the law requires longer or it is needed for protection |
| A feature's memory | What a function has to keep in order to work | "Until deleted" for OpenAI's conversations, files and agents |
| Flagged message | A passage the system found suspicious | Up to 2 years at Anthropic |
| Classifier score | The result of the safety analysis | Up to 7 years at Anthropic |
| Feedback sent | The thumbs up or down, with the conversation attached | 5 years at Anthropic |
| An order from outside | What a court orders to be kept | For as long as the order stands |

[@openaidados2026; @anthropicretencao2026]

```svg alt="Bars showing duration: ordinary log, 30 days; flagged message, up to 2 years; feedback sent, 5 years; classifier score, up to 7 years" legenda="One message sent to one supplier, with four different time limits. The first bar is the one that appears in the sales presentation. Periods read on Anthropic's page on 28 December 2026."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">ordinary log</text><rect x="20.0" y="36" width="4.0" height="24" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="32.9" y="54" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">30 days</text><text x="20" y="90" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">flagged message</text><rect x="20.0" y="98" width="69.6" height="24" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="99.6" y="116" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">up to 2 years</text><text x="20" y="152" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">feedback sent</text><rect x="20.0" y="160" width="174.0" height="24" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="204.0" y="178" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">5 years</text><text x="20" y="214" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">classifier score</text><rect x="20.0" y="222" width="243.6" height="24" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="273.6" y="240" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">up to 7 years</text></svg>
```

"Thirty days" was a true and incomplete answer. The Maré Alta agency heard the number and stopped asking. The right request has six lines.

The second line is the most treacherous, because it depends on **your** team. A programmer picks a feature that keeps the whole conversation until someone deletes it, and nobody tells the lawyers. The signed contract is still excellent. The data stays there for ever because of one parameter.

## Who plays which part
Brazil's data protection law uses two roles. The **controller** decides what the data is for. The **processor** handles the data on the controller's behalf and has to follow the instructions it receives [@lgpd2018, art. 5 and 39]. In the agency's case, Maré Alta decides to serve customers with an assistant: it is the controller. The supplier that only processes the messages is the processor. The full concept is in [aula:lgpdpapeis].

The line moves with the use. If the supplier starts to use the messages for a purpose of **its own**, such as training, it stops following someone else's instructions for that piece. This is the lesson's reading, and classifying a real contract is a matter for the lawyers. It explains why the training clause comes first: it decides what kind of relationship this is.

## The same model through five doors
The decision that changes the contract most comes before it: which way you go in. The model may be identical and the rules opposite.

| Door | Which text applies | What you gain | Where it pinches |
|---|---|---|---|
| Ordinary account, free or paid | Consumer terms | Starts in a minute | Training is usually switched on; no processor role |
| Programming interface, direct | Commercial contract and data annex | Clear rules and settings | Foreign law and courts |
| Inside a cloud | The cloud's contract | Retention and region under your control | Its own calendar and list of models |
| Local reseller | The reseller's contract | Your language, a nearby court, a person who answers | One more link, which may also keep data |
| Open model in-house | The model's licence | Nothing leaves | Everything that breaks is yours |

The middle column misleads anyone who compares only prices. The second door and the third may cost the same per message and have different owners for the same problem. When something goes wrong, you will call whoever is in the contract, and not whoever made the model.

The fourth deserves a question that is almost never asked: does the reseller's contract **pass on** the maker's guarantees, or only describe them? "We use such-and-such technology, which does not train on your data" is a sentence about another company.

## Why no contract will cover everything
Oliver Hart and John Moore have studied for decades what economists call **incomplete contracts**: agreements that cannot foresee every situation. Their 1999 paper builds a model to give a rigorous foundation to that idea, which had been under attack for lacking one [@hart1999].

Artificial intelligence is almost a classroom example. Nobody can list today the features the supplier will launch next year, or what they will do with the data. When the list cannot be closed, the question stops being "what has been provided for?" and becomes "**who decides** what has not?". The reading is the lesson's own, and it guides the rest of the text.

In a take-it-or-leave-it contract, the supplier decides. Three things give part of the decision back: being able to leave, needing less and checking. Leaving has a lesson of its own, [aula:saida]. Needing less means masking, cutting down and choosing what not to send. Checking is what almost nobody does.

## The service that fits everywhere
Cobbe, Veale and Singh, of Cambridge and University College London, describe how artificial intelligence came to be sold as a service, through a few large companies that control production and set the conditions of use [@cobbe2023, p. 1-3]. For them the arrangement has an effect on responsibility: it spreads along a chain, and each link can point to the next. Suppliers structure that chain to keep commercial control and to reduce their own legal risk [@cobbe2023, p. 2].

The market's technical name is "general-purpose model". It describes an advantage and a contract problem. The same service writes poems and replies to someone who has missed a flight. The supplier does not know which of the two you do, and writes terms that suit both: broad in what they forbid, cautious in what they promise. The specific use stays entirely on your side. Describing your use in writing, in three lines, and asking for the contract to mention it is the first way to bring the supplier closer to the problem.

## Consumers do not read, and nor do companies
Yannis Bakos, Florencia Marotta-Wurgler and David Trossen followed the browsing of 48,154 monthly visitors to the sites of 90 software companies. One or two in every thousand opened the licence agreement, and most of those read only a small piece [@bakos2014].

The hope in theory was that an attentive minority would discipline the market for everyone. The study found very little minority. For anyone contracting AI in a small company there is a practical consolation here: reading the whole contract once already puts you in a rare group. With the text of one of this lesson's suppliers, it takes less than an hour.

# imagine
## Where the copy shop helps, and what it cannot show
**Where it works.** Publishing, copying, keeping and letting someone leaf through are four different acts. A promise about the first says nothing about the other three.

**Where it misleads.** The notebook comes back to your hand at the end of the day. A message sent to a model does not "come back": it turns into copies, in places with different time limits. Asking for a notebook to be returned makes sense. With a message, what you ask for is deletion, and the one who confirms it is the same company that kept it.

**What it hides.** The family owns the recipes. The agency does not own the story of the customer who wrote at two in the morning because they had missed the flight to a funeral. Beatriz is the one who leaves the notebook at the copy shop, and the recipes belong to other people. Every decision in this lesson is taken by someone who is not the one who loses most if it goes wrong.

# preveja
## The average promise is worse than your supplier's
Two guaranteed requests out of four sounds low. Set against what research has found in terms of use, it is a fair number.

John Newman and Andres Sawicki gathered the public terms of 86 generative AI products, downloaded between January and May 2025, and classified every clause, with at least two people per document [@newman2026, p. 6-9]. Some figures:

| Clause | Share of the 86 that have it |
|---|---|
| Excludes or limits warranties | 97.7% |
| Allows the terms to change without prior agreement | 96.5% |
| Excludes whole kinds of damages | 96.5% |
| Rules out negligence claims | 84.9% |
| Sets a cap on damages | 83.7% |

[@newman2026, p. 25-30]

Only two of the 86 promised to defend the user against an accusation of breaching copyright because of what the system generated [@newman2026, p. 21].

::: limite What this sample is
The authors looked for widely used products and left out cloud services and business offerings that depend on private contracts [@newman2026, p. 7]. It is a working paper, analysed under United States law. It shows what people accept by **clicking**. An agency that signs a commercial contract usually gets more, and that is exactly the argument for not using the ordinary account.
:::

Harshvardhan Pandit and colleagues looked at fewer products in more detail: six services, 21 documents, through the eyes of a European consumer. None of the six gave any assurance of accuracy. All of them allowed the service to change without notice [@pandit2026, p. 5].

## Three guesses that fail
**"We pay, so they do not train."** This is usually true of a business contract, and the detail lies in which account was used. Under the Gemini API terms, Google uses what is sent through the free quota to improve its products, with possible reading by people, and asks users not to put personal or confidential information there. On the paid quota it says it does not. For anyone in Europe, the paid rule applies in both cases [@geminitermos2026]. Same company, same model, same screen. The difference is a billing record.

**"If the data stays in Brazil, we are covered."** Where data is kept and where it is processed may be different places. In Microsoft's documentation, the deployment type called Global allows processing in any region where the model exists, while what is stored stays in the chosen geography [@azuredados2026]. Both sentences are true at once, and the salesperson usually says only the second.

**"We masked the names, so it is anonymous."** This guess is wrong so often that it has a section of its own, in the next part.

## What people write to a machine
One guess is missing, and it is about people. The Maré Alta team expected questions about luggage. A travel agency's customers also say why they are travelling: an operation, a separation, a child who must not find out, a request for asylum. Nobody asked for that data. It arrives because the text box accepts anything.

Brazilian law classes as sensitive any data on health, religion, political opinion, sex life and racial origin, among others [@lgpd2018, art. 5, II]. A form avoids receiving this by not asking. A free conversation has no such device. The consequence for the contract is direct: size the clauses by what people **will** write, and not by what you intend to ask.

# rodar
## One Maré Alta message, from sending to the last deletion
It is 11.40 p.m. A customer writes: "My flight tomorrow was cancelled, I need to reach Recife before my father's wake, my CPF is such-and-such". The CPF is the Brazilian taxpayer number. Samir drew the path of that sentence on a sheet of paper.

1. **The phone sends it to the agency's server.** It stays in the agency's log. Time limit: whatever the agency decides. Nobody had decided.
2. **The mask acts.** It replaces the CPF with a code. It leaves "my father's wake", because that is not a pattern it knows.
3. **The supplier receives it and replies.** One copy goes into the abuse log.
4. **The conversation feature keeps the history**, so that the next question makes sense. Time limit: until someone deletes it.
5. **A tool searches for flights.** The passage with the city and the date goes to a third company, with other terms.
6. **The agency keeps question and answer** to check quality. Time limit: once again, nobody had decided.

The sheet has five copies in three companies, because step 2 only transforms the text. The meeting in the first pass was about one: the copy in step 3. Two of the five belong to the agency itself and depend on no contract at all. Step 5 is what contracts call a third-party service. In OpenAI's, for example, using one also depends on that third party's terms [@openaicontrato2026, item 3.4].

Make this drawing before reading any clause. It tells you **which** clauses to look for.

## The small one that lingers is almost never counted
In the first pass's challenge, the sum was conversations a day times days kept. It is one case of a general relation: what is in stock equals what comes in each day times how long it stays.

$$ \text{kept} = \text{per day} \times \text{days} $$

Use the relation with **two** clocks. Maré Alta sends 2,000 conversations a day, already masked, with 10% slipping through. In the ordinary log, of 30 days, there are 6,000 with some personal data. Now suppose the supplier flags one conversation in every two hundred as suspicious, wrongly most of the time, and keeps those for two years. That is 10 a day, times 730 days: 7,300 whole conversations, and a person may read each one. The entire ordinary log holds 60,000.

Half a per cent of the messages builds a second stock 12% the size of the first. The proportion has a shortcut: 730 divided by 30 is a little over 24, so each 1% of flagged messages adds 24% to what is being kept. At 4.1%, the two stocks are equal. Whoever asked only "for how many days?" was left with the part that disappears quickly.

The mask may not help with this group, because nobody knows what makes a message look suspicious. The customer who writes "I will kill someone if I miss this flight" may be in it.

The rate of one in two hundred is invented, and none of the pages read gives the real one. Ask. It is a question the supplier can answer, and almost nobody puts it: **what fraction of messages from customers like us is flagged, and what happens to it?**

## The mask in numbers
The first pass assumed that 10% of conversations slip through. Where would that number come from? From testing the mask, and the test counts in another way: it says what share of the **pieces of data** it finds, and not of the conversations.

Marcelo Souza Filho, in a master's dissertation at the University of Brasília, trained a model on court texts, for an internal tool of Brazil's Federal Prosecution Service that finds personal data and replaces it with tags. In the test on texts like those used in training, it found 96% of the data, averaged over the types. In 105 new documents, annotated by hand, it found 72.5% [@souzafilho2025, p. 33-36]. A large commercial model, in the same test, reached 79.7%.

The program below asks the question that matters to the customer: what is the chance that **something** slips through in a conversation? If the mask finds each piece with chance $r$ and the hits are independent, a conversation with $k$ pieces passes clean with chance $r^k$.

```python rodar
# out of 100 pieces of personal data, how many the mask finds
hits = {"in the lab": 0.96, "on new texts": 0.725}
conversations_per_day = 2000


def escapes(hit, pieces):
    return 1 - hit**pieces


for where, hit in hits.items():
    print(where)
    for pieces in (1, 3, 5):
        p = escapes(hit, pieces)
        n = round(conversations_per_day * p, -1)
        print(f"  {pieces} per conversation: {p:.0%}, or {n:.0f} a day")
```

A mask that gets 96% right looks excellent, and lets something slip in 12% of the conversations with three pieces of data. With the performance measured on new texts, it is 62%. The laboratory's number and the world's number lead to opposite decisions.

```svg alt="Grouped bars. With 96% of pieces found, 4%, 12% and 18% of conversations with 1, 3 and 5 pieces let something slip. With 72.5%, it is 28%, 62% and 80%" legenda="Compare the two colours in each group. Blue uses the laboratory hit rate; pink, the hit rate on new texts. The height is the share of conversations in which at least one piece got through."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M30 200H384" stroke="#a9b7c6" stroke-width="2"/><rect x="50.0" y="193.0" width="42.0" height="7.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="71" y="186.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">4%</text><rect x="98.0" y="151.0" width="42.0" height="49.0" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="119" y="144.0" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">28%</text><text x="95" y="221" font-size="15" fill="#e6edf3" text-anchor="middle">1 piece</text><rect x="164.0" y="179.0" width="42.0" height="21.0" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="185" y="172.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12%</text><rect x="212.0" y="91.5" width="42.0" height="108.5" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="233" y="84.5" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">62%</text><text x="209" y="221" font-size="15" fill="#e6edf3" text-anchor="middle">3 pieces</text><rect x="278.0" y="168.5" width="42.0" height="31.5" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="299" y="161.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">18%</text><rect x="326.0" y="60.0" width="42.0" height="140.0" rx="5" fill="#3a1a2c" stroke="#f472b6" stroke-width="2"/><text x="347" y="53.0" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">80%</text><text x="323" y="221" font-size="15" fill="#e6edf3" text-anchor="middle">5 pieces</text><text x="36" y="28" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">in the lab</text><text x="36" y="50" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">on new texts</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">personal data per conversation</text></svg>
```

::: limite Three cautions about this sum
The study dealt with legal documents, with eight kinds of data; travel conversations are shorter and more disorderly. In the first test, the reference tags were extracted by a program, which favours a model that learnt from them; in the second they were placed by hand, and the personal data was fictional. And independence is a simplification: one address written strangely tends to come beside another written the same way. The number that serves the agency is the one it measures in its own conversations.
:::

Turn the sum round to find out what to demand. For at most 10% of conversations with three pieces to let something slip, each piece has to be found with chance $\sqrt[3]{0.90} \approx 96.5\%$. For 1%, with chance 99.7%. That is a tall order, and it shows why the mask cannot be the only defence.

## What is left after a perfect mask
Suppose now that it gets everything right. Robin Staab and colleagues, of ETH Zurich, tested whether language models can infer who wrote a text. They used public profiles from a social network. The best model got characteristics such as place, income and age right about 85% of the time at the first attempt [@staab2024, p. 1-2].

They then ran the texts through a commercial anonymisation tool, which removed the direct mentions. Inference of place fell from 86% to 55%. More than half was still possible [@staab2024, p. 8-9]. The authors' example is a person complaining about a kind of junction on the way to work. The name of the manoeuvre is common only in Melbourne.

The customer with the wake did not give her name. She gave the city, the day, the flight and the fact that her father had died. Anyone with the passenger list knows who she is.

Brazilian law has already thought of this. Anonymised data stops being personal data, **unless** the process can be reversed with reasonable effort, considering cost, time and the technology available [@lgpd2018, art. 12]. The last condition changes with the years. The models Staab tested made inference a hundred times cheaper, by his account. A text that was anonymous in 2020 may no longer be so.

## Changing models with the same mark
The agency's fourth request went unanswered: give notice before changing the model. Why does that matter, if the new one is better?

Lingjiao Chen, Matei Zaharia and James Zou compared the March and June 2023 versions of two widely used models. On a task of saying whether a number is prime, one of them fell from 84% to 51% correct; the other rose from 50% to 76%. On generating code that runs untouched, the first went from 52% to 10%, partly because it began to wrap the answer in formatting marks [@chen2023, p. 1-3]. The name of the service stayed the same.

::: limite What Chen and colleagues measured
These are two snapshots, three months apart, of models that have since been withdrawn. Half the numbers in the first task were prime, so 51% is almost a coin toss, and the authors link part of the fall to the model having stopped explaining its reasoning before answering. The study shows that behaviour **can** change a great deal under the same name. It does not say how often that happens today.
:::

The average hides one more thing. Suppose Samir has 200 stored questions, with the right answer beside each. The old model gets 180 right. So does the new one. Is it six of one and half a dozen of the other?

```svg alt="Two models with 180 right out of 200. Between them, 171 questions right in both, 9 the old one got right and the new one gets wrong, 9 the old one got wrong and the new one gets right, and 11 wrong in both" legenda="Both have the same mark, 90%. The pink stretch is nine answers that worked yesterday and break today. It appears only to those who compare question by question. Invented numbers."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">old model</text><text x="380" y="28" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">180 of 200</text><text x="20" y="52" font-size="15" fill="#a9b7c6" text-anchor="start">new model</text><text x="380" y="52" font-size="16" fill="#e6edf3" text-anchor="end" font-weight="700">180 of 200</text><rect x="20.0" y="72" width="266.0" height="44" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="153.0" y="100" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">171</text><rect x="286.0" y="72" width="30.0" height="44" rx="5" fill="#5a1f40" stroke="#f472b6" stroke-width="2"/><text x="301.0" y="100" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">9</text><rect x="316.0" y="72" width="30.0" height="44" rx="5" fill="#1c3a5c" stroke="#6aaeff" stroke-width="2"/><text x="331.0" y="100" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">9</text><rect x="346.0" y="72" width="34.0" height="44" rx="5" fill="#2a3442" stroke="#a9b7c6" stroke-width="2"/><text x="363.0" y="100" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">11</text><rect x="20" y="134" width="14" height="14" rx="3" fill="#34d399"/><text x="44" y="146" font-size="15" fill="#34d399" text-anchor="start">both right</text><rect x="20" y="160" width="14" height="14" rx="3" fill="#f472b6"/><text x="44" y="172" font-size="15" fill="#f472b6" text-anchor="start">worked, now broken</text><rect x="20" y="186" width="14" height="14" rx="3" fill="#6aaeff"/><text x="44" y="198" font-size="15" fill="#6aaeff" text-anchor="start">was wrong, now right</text><rect x="20" y="212" width="14" height="14" rx="3" fill="#e6edf3"/><text x="44" y="224" font-size="15" fill="#e6edf3" text-anchor="start">both wrong</text></svg>
```

Nine questions that worked have stopped working. If one of them is "can I rebook after boarding?", the equal mark comforts nobody. Compare **question by question**, and look first at the ones that got worse.

To find out whether a decline is bigger than chance, count the ones that changed sides. With 14 that got worse and 4 that got better, the chance of such an imbalance coming from luck is about 3%. With 12 and 6 it is 24%, and then 200 questions are too few to decide. The sum uses a fair coin: if nothing really changed, each change falls to one side or the other with the same chance.

Tanay Dixit and colleagues, of the University of Illinois and Adobe, built a tool for this work and report that people who used it found twice as many errors as with manual reading [@dixit2024, p. 1]. The handmade version, a spreadsheet with question, old answer, new answer and a column "worse?", already puts the agency ahead of most.

## What error rate the agency can bear
The sums about data answer "what may leak". The other one is missing: how many wrong answers fit in the business? All the values below are invented, and the shape of the sum works for yours.

There are 60,000 conversations a month. Serving them with people alone would need extra staff at 9,000 a month. The assistant costs 1,200 in invoices and 2,500 in checking, or 3,700. The saving is 5,300. An answer that makes someone lose their trip costs 3,600. So the assistant pays off as long as serious errors, per month, stay below

$$ \frac{5\,300}{3\,600} \approx 1.5 $$

One and a half serious errors in 60,000 conversations is **one in every 41,000**. No test of 200 questions can see a rate like that. By the sum in [aula:saida], zero errors in 200 still allows 1.5%, or 900 a month.

The conclusion changes the project. If the test cannot prove the model is good enough, the design has to stop the serious error from passing through it. Times and amounts come from the flight system, and not from the model's memory. Rebooking requires confirmation on screen. What is left for the model is the text around it, where being wrong costs an apology.

Two honest corrections. People make mistakes too, and the right comparison is with the error rate of the tired team on the bank holiday, which nobody measured. And money does not count everything: whoever missed the wake does not get it back for 3,600.

# linhas
## Line 1, training: the word "improve" is bigger than "train"
Read the two sentences. "We do not train on your data." "We do not use your content to develop or improve the services, unless you agree." The second covers more: tuning filters, building tests, evaluating versions. It is the form that appears in OpenAI's contract for businesses [@openaicontrato2026, item 4.2]. Anthropic's forbids the company itself from training models on the customer's content [@anthropiccontrato2025, item B].

Three gaps deserve a line each on your list.

**The feedback button.** Someone who clicks thumbs up or down may be sending the conversation through another door. On Anthropic's page, whatever goes with a piece of feedback is kept for 5 years [@anthropicretencao2026]. Decide whether your team will have that button.

**The wrong account.** Someone in a hurry pastes the customer's message into the free version. Jennifer King and Kevin Klyman, with three Stanford colleagues, read the policies of six US companies: all of them appeared to use consumers' chats for training by default, while business customers were usually left out [@king2025]. The contract protects the account under contract, and not the person.

**The "unless you agree".** Who, at the agency, can agree? If the answer is "anyone with access to the control panel", the clause lasts until the first careless click.

## What people fear when they fear training
The fear has a basis. One of the papers cited in the first pass extracted passages from GPT-2. Milad Nasr and colleagues went further in 2023: with about 200 dollars of queries, they recovered more than ten thousand training examples from a commercial model in production, using a trick that made it drop its assistant manner [@nasr2023, p. 1]. The authors warned the supplier before publishing and said that the attack was specific to that model [@nasr2023, p. 2].

Notice what the study shows and what it does not. It shows that models hold passages of what they read, and that some can be drawn out. The passages came from texts on the internet, and not from business customers' messages. The risk to the agency is a possibility with a known path, and not a measured event. A clause deals well with risks like that, because it costs little on either side.

## Line 2, keeping: the year the promise changed twice
Some customers negotiate **zero retention**: the supplier processes and does not keep. Banks and hospitals often demand it. The year 2026 showed how much that promise depends on who makes it.

```svg alt="Timeline of 2026: 9 June, Anthropic requires 30 days' retention for certain models; 19 August, OpenAI announces it is keeping zero retention; 1 September, Anthropic announces storage in the customer's cloud; 22 September, OpenAI starts to roll out its system" legenda="Read from left to right. In less than four months, two suppliers changed what they offered on keeping messages. Dates from the official pages, read on 28 December 2026."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><path d="M30 130H376" stroke="#a9b7c6" stroke-width="3"/><path d="M50 130L76 92" stroke="#facc15" stroke-width="1.5"/><circle cx="50" cy="130" r="7" fill="#facc15"/><text x="76" y="48" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">9 Jun</text><text x="76" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">Anthropic</text><text x="76" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">requires 30 days</text><path d="M245 130L250 92" stroke="#6aaeff" stroke-width="1.5"/><circle cx="245" cy="130" r="7" fill="#6aaeff"/><text x="250" y="48" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">19 Aug</text><text x="250" y="68" font-size="15" fill="#e6edf3" text-anchor="middle">OpenAI</text><text x="250" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">keeps zero</text><path d="M281 130L168 158" stroke="#facc15" stroke-width="1.5"/><circle cx="281" cy="130" r="7" fill="#facc15"/><text x="168" y="174" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">1 Sep</text><text x="168" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">Anthropic: kept in</text><text x="168" y="213" font-size="15" fill="#e6edf3" text-anchor="middle">customer’s cloud</text><path d="M339 130L336 158" stroke="#6aaeff" stroke-width="1.5"/><circle cx="339" cy="130" r="7" fill="#6aaeff"/><text x="336" y="174" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">22 Sep</text><text x="336" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">OpenAI</text><text x="336" y="213" font-size="15" fill="#e6edf3" text-anchor="middle">starts rollout</text></svg>
```

On 9 June, Anthropic began to require 30 days' retention for the use of certain more capable models, including from customers with a zero-retention agreement. The stated reason was safety: some abuse shows up only when many messages are compared over time [@anthropiccobertos2026]. On 19 August, OpenAI announced that it would keep zero retention, with a system that analyses patterns in content stored on the customer's own infrastructure [@openaizdr2026]. On 1 September, Anthropic announced a similar arrangement, in which the data stays in a cloud controlled by the customer [@anthropicefs2026]. When read on 28 December, that arrangement was in public testing for eligible customers. The list of models with compulsory retention had grown, with an exception for certain internal uses [@anthropiccobertos2026].

Both companies had defensible reasons. The lesson for the buyer is another one: **the clause applied to the models that existed**. Whoever wanted the new model accepted the new rule. In OpenAI's documentation, the company also reserves the right to make a model ineligible for zero retention, with written notice [@openaidados2026].

The request that comes out of this: "the retention rule applies to **every model we use**, and any exception depends on our acceptance, in writing, before it is switched on". If the supplier refuses, you at least know that each new model is a new contract.

Anyone using models through a cloud has one more layer to look at. In Bedrock, the AWS service, retention is a mode chosen by the customer, by region; in the no-retention mode, a model that requires retention is refused with an error [@bedrockretencao2026]. That is good design: the rule becomes a lock. Notice the "by region": setting up São Paulo does not set up the others.

### Three ways to replace a name
If the data does not need to go, the replacement happens before sending. There are three ways, and they are not equivalent.

**Delete.** "My CPF is [removed]." It is the safest and the one that harms the answer most, because the assistant loses the thread when there are two people in the conversation.

**Replace with a code.** "PERSON_1 is travelling with PERSON_2." The conversation still makes sense, and the agency puts the name back when the answer returns. The table linking code and name stays with the agency, and never goes along. While that table exists, the data is still personal for the agency, because the way back is possible with its own means [@lgpd2018, art. 12].

**Replace with an invented piece of data.** "Rosa Lima" becomes "Célia Prado". The answer comes out natural, and the risk is a different one: a false name that slips through to the customer, or that matches a real person's.

The second is usually the best for customer service. It has a detail that sinks projects: the code has to be **the same** within a conversation and **different** between conversations. If Rosa is PERSON_1 in all of them, the supplier can put her history together without knowing her name, and then the content does the rest.

## Line 3, place: three answers and some paperwork
"Where" divides into keeping, processing and **seeing**. A support team in another country that opens your message is also somewhere.

If personal data leaves Brazil, the law asks for a legal basis [@lgpd2018, art. 33]. The one most used in contracts is the set of **standard clauses** approved by the national authority in 2024. They have to go into the contract whole, without alteration [@anpd2024, art. 16]. And they bring a duty that few small companies know about: publishing on the website, in Portuguese and in plain language, the purpose, the destination country and how people exercise their rights [@anpd2024, art. 17(2)].

In practice, the question for the supplier is short: "does your data processing agreement carry the Brazilian standard clauses, or only the European ones?". Contract templates made for Europe cite European law. The answer may be good, and the lawyers need to see it.

## Line 4, changing: retirement with a date
The silence of Maré Alta's supplier about changes of model has a public answer, and in general a good one. What the pages said on 28 December 2026:

| Supplier | Minimum notice before retiring a model |
|---|---|
| OpenAI, generally available model | 6 months, except for safety or compliance |
| OpenAI, specialised variants | 3 months |
| OpenAI, preview model | May be 2 weeks |
| Anthropic, public model | 60 days |

[@openaiaposenta2026; @anthropicaposenta2026]

Three details change what the table means. These periods are on a documentation page. It is the right-hand pile, the "it is on the website" one. The period may differ when the same model is bought through a cloud: Anthropic warns that platforms operated by partners have their own schedule [@anthropicaposenta2026]. And there is change **without** retirement: a name that points to "the latest version" changes its content without changing its name. Ask for the dated name, and use it.

The sum that matters is the one on your side. If testing and adjusting the assistant takes four months, 60 days' notice is short, as on the wall in [aula:saida]. The gpt-4.1 model, released with an April 2025 date in its name, was due to be shut down on 14 January 2027 [@openaiaposenta2026]. A little under two years. Whoever contracts a model contracts a migration every two years, and it needs an owner and a budget.

### What the built-in migration costs
Suppose each change takes three weeks of one person's time: running the 200 questions, reading the ones that changed, adjusting the text, repeating. At 2,500 a week, that is 7,500. Divided by the model's 21 months of life, it comes to about 357 a month, beside an invoice of 1,200. Almost 30% more, every month, in money that does not appear in the proposal. The values are invented. The instalment exists in any case, and grows with the number of texts tuned for one specific model.

Two habits reduce it. Keeping the test questions from the first day. And writing the assistant's instructions in terms of what it should do, with examples, avoiding tricks that work in one model only.

## Line 5, answering for it: the agency is in the middle
Someone misses a flight because the assistant gave the wrong time. Follow the money in both directions.

**On the customer's side**, the Brazilian rule is hard on whoever sells. A service provider answers for defects and for inadequate information **with no need to prove fault** [@cdc2025, art. 14]. Sufficiently precise information about the service binds whoever published it and becomes part of the contract [@cdc2025, art. 30]. And a clause that tries to remove that liability, in a consumer relationship, is void [@cdc2025, art. 25 and 51, I]. Writing "the assistant may make mistakes" in the footer informs. It is not a shield.

**On the supplier's side**, the contract says the opposite. The user is responsible for evaluating the answer. And there is a cap: what was paid in the previous twelve months, in both commercial contracts read, with some exceptions [@openaicontrato2026, item 14.2; @anthropiccontrato2025, item L.3].

```svg alt="Three boxes in a row: passenger, agency and model supplier. Between passenger and agency, no cap; between agency and supplier, a cap of 12 months of invoices" legenda="The agency answers in full to one side and recovers only a part from the other. The space between the two is the risk that stays with it, however good the supplier."
<svg viewBox="0 0 400 190" font-family="system-ui"><rect width="400" height="190" fill="#0f1419"/><rect x="12.0" y="64" width="108.0" height="56" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="66" y="97" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">passenger</text><rect x="146.0" y="64" width="108.0" height="56" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="97" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">agency</text><rect x="280.0" y="64" width="108.0" height="56" rx="5" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="334" y="97" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">supplier</text><path d="M146 92H124" stroke="#a9b7c6" stroke-width="3"/><path d="M120 92l11 -6v12z" fill="#a9b7c6"/><path d="M280 92H258" stroke="#a9b7c6" stroke-width="3"/><path d="M254 92l11 -6v12z" fill="#a9b7c6"/><text x="133" y="34" font-size="15" fill="#fb8b8b" text-anchor="middle">answers</text><text x="133" y="52" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">in full</text><text x="267" y="34" font-size="15" fill="#6aaeff" text-anchor="middle">answers up to</text><text x="267" y="52" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12 invoices</text><text x="200" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">what is left in the middle</text><text x="200" y="172" font-size="15" fill="#e6edf3" text-anchor="middle">stays with the agency</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M280 108H254"/></circle></svg>
```

Put in some invented numbers. The agency pays 1,200 a month, and the cap is 14,400. A lost trip costs 3,600 on average. The cap runs out at the **fourth** complaint. There are 730,000 conversations a year. If one in every ten thousand ends in a lost trip, that makes 73 cases. The contract covers four, and only if the supplier has breached something. A wrong answer, on its own, is not a breach.

The protection that suppliers mention with pride is usually another one: the defence against accusations of breaching **copyright** [@openaicontrato2026, item 13.1; @anthropiccontrato2025, item K.1]. It is valuable for those who publish texts and images. For those who give out flight times, it protects against the wrong problem.

::: definicao Residual risk, in this lesson
The harm left with the buyer after adding up what the supplier pays, what insurance covers and what the design prevents. It does not vanish for want of a clause. It appears with the first case.
:::

What reduces that space is not in the contract. It is in the design. The assistant **looks up** the time in the flight system and shows it with the link, instead of remembering it. Money and cancellations go through a person. The answer is recorded, so that people know what was said. The section on the person who checks shows why the second measure needs care.

## Line 6, the one missing from the list: being able to prove it
Suppose everything has been signed. How would the agency know whether the supplier had broken its word? Jennifer Cobbe, Michael Veale and Jatinder Singh describe the problem in chains of algorithmic services: each company sees its neighbour, perhaps its neighbour's neighbour, and nothing beyond. They call that limit the **accountability horizon** [@cobbe2023, p. 8-9].

Almost no customer sees the deletion. What can be had is indirect proof: the independent audit report, which OpenAI's contract promises to hand over on request, once a year [@openaicontrato2026, item 5.2]; the setting shown on the control panel, with a dated screenshot; and the bait test, in which the agency invents a customer with an unlikely name, asks for deletion and checks whether it still appears wherever the agency can look. [aula:duedil] teaches how to read the report.

The horizon also hides **who is answering the call**. Yage Zhang and colleagues audited middlemen who resell access to well-known models at a lower price. In 45.83% of the identification tests, the model behind did not match the one advertised, in part of the services examined [@zhang2026, p. 1]. A price far below the official list is a question, and not a stroke of luck.

## Four clauses the agency did not even ask about
Samir's four requests looked after the data and the model. The commercial contract deals with other things that can stop the service in one afternoon. Read on 28 December 2026:

| Subject | OpenAI, services agreement | Anthropic, commercial terms |
|---|---|---|
| Price | A change applies 14 days after it is posted | Applies 30 days after it is posted or notified |
| Changing the terms | The company may, with reasonable notice; at least 30 days if it judges that the change affects the customer's rights | The company may, with 30 days |
| Suspending | By law, for a breach or for a security emergency, even without prior notice | Also if one of its own suppliers stops |
| Ending | A breach not put right in 30 days, or insolvency | The company may without giving a reason, with 30 days |

[@openaicontrato2026, items 6.6, 8.2, 11.2 and 16.13; @anthropiccontrato2025, items H.1, I.2, I.3 and M.3]

Put the last row beside what you saw in [aula:saida]. Thirty days is the time the agency would have to change supplier under one of the contracts. The test of 200 questions, on its own, takes three weeks. Whoever depends on the assistant needs a second path ready beforehand, even if it is only the page of ready-made answers Joana wrote over the holiday.

Suspension for a breach deserves a reading from Joana's point of view. A furious customer writes a threat. The safety system flags it. The account that may be limited is the agency's, because the agency answers for everything that passes through it [@anthropiccontrato2025, item D.5]. Ask how to contest a mistake, whom to speak to on a Sunday and whether the suspension reaches the whole account.

## The answer is yours, and nobody quite knows what that means
Both contracts say that the customer keeps what the model generates [@openaicontrato2026, item 4.1; @anthropiccontrato2025, item B]. It is a good clause, and weaker than it sounds. OpenAI's own text warns that someone else may receive something similar [@openaicontrato2026, item 4.4].

Peter Henderson and Mark Lemley analysed the restrictions that suppliers place on the use of the answers, such as the ban on training a competitor. They argue, under United States law, that a good part of these has a doubtful legal basis, especially because what the model generates would largely have no copyright. And they note that no model creator had gone to court to enforce them, apart from account suspensions [@henderson2025, p. 1327].

For the agency, the practical summary is short. Use the answers in customer service. Do not count on exclusivity over campaign copy made this way. And if one day you want to use the stored answers to train a model of your own, go back to the contract first: it is the kind of use that tends to be barred.

## Banks and governments have one more list
Two references help even those who are not obliged to follow them.

A financial institution that calls a model over the internet is, in general, contracting a cloud computing service. If the service is relevant, the rules of Brazil's National Monetary Council apply: check the supplier's capability beforehand, provide in the contract for the countries, the return and deletion of the data, access to audits and notice of subcontracting, and report to the Central Bank within ten days [@cmn4893, art. 12, 15 and 17]. The rule does not mention language models. The classification is the lesson's reading, and the compliance department has to confirm it.

In Europe, a community of public buyers maintains model clauses for buying artificial intelligence, with a full version, for high-risk systems, and a light one. A law firm that commented on them points out that they are a working document, with no official position from the Commission, and that they do not cover intellectual property, price, delivery dates or liability [@cooley2025]. They serve as a checklist of what to ask about data, documentation and audit. They do not replace the contract.

## How much of the contract is still the agency's size
An agency of twenty people does not negotiate as an equal with one of the largest technology companies in the world. What can be done, in order of effort:

1. **Choose the right door.** A business account, with a commercial contract and a data processing agreement. It costs a registration.
2. **Choose the settings.** Do not record conversations, a shorter period, a region. It costs an afternoon.
3. **Buy through a middleman who negotiates.** A cloud or a local reseller may offer a contract in your language, a local court and its own cap. It costs a margin, and adds a link to the chain.
4. **Ask in writing.** Send the six questions by email and keep the answer. A written answer is worth less than a clause and more than a conversation. Beware: OpenAI's contract says that it is the entire agreement and that conditions placed in a customer's purchase order do not apply [@openaicontrato2026, item 16.1]. The answer has to go into the order form accepted by both sides.
5. **Change what you send.** This depends on nobody else.

Item 5 comes last and should be done first. Every clause is someone else's promise. Data that never left needs no promise.

# quebre
## The airline that said the robot was somebody else
A Canadian passenger lost his grandmother and went to the Air Canada website to buy the ticket for the funeral. The chat assistant told him that he could travel and ask for the bereavement discount afterwards. Another page of the same site said the opposite. The company refused the discount, and the case went to a small claims tribunal in British Columbia, decided in February 2024.

The company argued that it was not liable for what the assistant said and that the right information was on another page. The tribunal treated the first idea as if the company were saying that the robot was a separate entity, responsible for its own acts, and rejected it. The assistant is part of the site, and the company answers for the whole site. It also asked why anyone should have to check one page of the site against another page of the same site [@sookman2024].

::: limite What this case proves
The decision was read through a Canadian lawyer's commentary, because the official text did not open to automated reading. It is a small claims tribunal, in another country, over a small sum, and it binds nobody in Brazil. The company did not explain how the assistant worked, and the commentator himself notes that a better prepared defence might have taken the discussion elsewhere [@sookman2024]. We did not find, in this search, an equivalent Brazilian decision.
:::

The case serves Maré Alta for three reasons. The trade is its own. The mistake was not absurd: it was a plausible answer, with a link beside it. And the defence that failed is the first one that occurs to any company: "it was the system". Ana Luísa Nunes, in a doctoral thesis at the University of Brasília, reaches a neighbouring idea for Brazil by another route: artificial intelligence is an **instrument** of whoever employs it, and the current liability rules can deal with it [@nunes2023].

## The court order that went over the top of the thirty days
In 2025, in the New York Times case against OpenAI, the US courts ordered the company to keep conversations that would normally be deleted. The order reached ordinary users and API customers with no zero-retention agreement. It did not reach those who had that agreement, or the Enterprise and Edu plans. The duty to keep new data ended on 26 September 2025. Part of what was kept between April and September remained held, separately [@openainyt2025]. The account is the company's own, and the company is a party to the case.

Companies that had nothing to do with the quarrel saw their contract's time limit suspended. No supplier breached anything: every contract read for this lesson carries the proviso "unless required by law".

Take from this a distinction worth more than the case. There are three ways for a piece of data not to be there:

1. **They promised to delete it.** This depends on the promise and on nobody ordering otherwise.
2. **It was never kept.** A preservation order cannot reach what does not exist.
3. **It was never sent.** This depends on nobody.

The ladder rises in strength and in cost. The first pass recommended masking before shortening the time limit, because masking depends on the agency alone. Here is a deeper reason for the same order.

## When the policy changed for 102 million people
On 26 June 2024 a new Meta privacy policy came into force, allowing people's posts to be used to train artificial intelligence. On 2 July, the Brazilian data protection authority suspended the policy in the country, with a daily fine of 50 thousand reais. Facebook alone then had about 102 million active users there [@anpdmeta2024].

The preliminary reasons serve as a list for any buyer: an inadequate legal basis, unclear information about the change, obstacles for those who wanted to object, and children's and teenagers' data with no safeguard. The authority also observed that people had posted for friends, many years before that use existed [@anpdmeta2024].

On 30 August the suspension was lifted, with a compliance plan: notices by email and in the app, a simpler way to object, including for people who are not users, and no data from under-18s until the final decision [@anpdmeta2024b]. Idec, a consumer protection institute, criticised the return and said that the plan was insufficient and that the legal basis had not even been properly analysed [@idec2024].

The episode is about a social network, and not about a contract between companies. Carry the scene into the agency. A customer wrote in March to ask about luggage. In October, the agency decides to use the old conversations to improve the assistant. It has changed the use of data it already had, in the same way. The authority's question serves equally: **did the person expect this when they wrote?**

## Shortening the time limit has a price too
It would be comfortable to conclude that keeping less is always better. One of the agency's situations shows the other side. A customer complains: "the assistant told me the refund was in full". Without the record, Maré Alta has no way of knowing. In a consumer relationship the judge may reverse the burden of proof, and in harm involving personal data as well [@lgpd2018, art. 42(2)]. Whoever keeps nothing may be left with no defence.

The way out is to separate **who** keeps and **what**. The agency keeps, in its own hands, the answer given, the date, the model version and what the flight system said, for a written period. The supplier does not need to keep any of it. These are two time limits, with two owners, and the first pass dealt with one.

## The person who checks becomes the person who takes the blame
The agency's decision says that a person checks answers about money. Joana reads 300 a day. After two weeks of right ones, she approves each in four seconds. In the third week, a wrong one gets through. Who made the mistake?

Madeleine Elish studied accidents with automated systems and the way the press told them. She gave the name **moral crumple zone** to what happens to the person who had little control over the system and absorbs the blame when it fails, as the front of a car absorbs the impact to protect the people inside. In this case, the person protects the technology [@elish2019, p. 40-41].

The "human review" clause can be that: a place to put the blame. Three tests separate a real review from a bumper.

- **Does she have time?** Divide the hours by the answers. Four seconds is not a review.
- **Does she have something to compare with?** Does the checker see the fare rule beside the answer, or only the answer?
- **Can she say no?** And how many times did she say it last month? If it was zero, either the model is perfect or nobody is looking.

Joana was the one who asked the right question at the meeting. It would be a sad irony if the contract turned her into the culprit.

## The good contract that nobody configured
Fictional scenes, put together from pieces the documentation shows to be possible.

**The missing region.** Samir switched off retention in São Paulo. On a day of overload, the program began calling another region, where nobody had configured anything. The default there was the model's own.

**The new feature.** Someone turned on internet search so that the assistant would know about strikes. In Google's cloud service, using search means that queries derived from the questions are kept for up to three days, with no way to switch that off; for zero retention, the company points to another feature [@vertexretencao2026]. The contract provided for this. Whoever pressed the button had not read it.

**The reserve.** The supplier went down, and the contingency plan sent the messages to a second one, contracted with a credit card in five minutes. The AWS documentation warns of this risk clearly: a fallback rule may take the request outside, and then the terms of whoever received it apply [@bedrockretencao2026].

None of these failures is about a clause. The data left through a five-minute technical decision, taken by someone who did not know they were contracting. The rule that helps fits on one line: **every new destination for a message is a new contract**.

A one-line rule is also forgotten at six in the evening. In the author's practice, which is experience and not research, a catalogue of instructions for the model, the *prompts*, kept as a form ends up bypassed: filling it in is work, and it does not help whoever fills it in. The same content, as a repository template, gets used, because it moves the work forward. At Maré Alta, the template would have three pieces: the list of allowed destinations, with the contract for each; the assistant's instruction, with the mask already switched on; and an automatic check, which blocks publication when a destination outside the list appears. Samir does not have to remember the rule. He gets the warning at the moment he was about to break it.

## When the assistant stops talking and starts doing
Maré Alta liked the result and wants the next step: the assistant rebooks the flight by itself. The sentence changes little, and the contract changes a great deal. A wrong answer can be corrected by whoever reads it. A wrong action has already happened.

Three new questions appear, and none of the contracts read answers them for the agency. All three are the lesson's own.

**With what power does it act?** An assistant that can only read bookings cannot cancel any. A permission limit is a clause that the system enforces by itself.

**Who gave the order?** A text hidden in a forwarded email may contain an instruction, and the model may obey it. The customer did not ask. The agency did not ask. The record has to show where the instruction came from.

**Can it be undone?** Separate the actions that can be reversed within an hour from those that cannot. The second kind needs confirmation from the customer herself, on screen, with the amount written out.

The supplier's contract still says that responsibility for the use lies with the user. The more the assistant does, the larger the share of that sentence that belongs to the agency.

## What the contract does not reach
**Those who did not sign.** The customer with the wake read nothing, did not choose the supplier and does not know it exists. The law protects her, and the contract was written between two other parties. Telling her, on the first screen, that a machine is replying, which company processes the message and how to speak to a person costs two sentences.

**Those who cannot refuse.** If the assistant is the only channel, "by continuing, you agree" stops being a choice. People who are older, who have low vision, who read with difficulty or who are in a panic pay first for a single channel. A telephone that someone answers is also a data protection clause: it is the way through for those who do not want to write down what happened.

**The power of the seller.** Pandit and colleagues describe terms under which the person answers for what the system generates, without receiving information about how it generates it or control over it [@pandit2026, p. 5-6]. A small agency is in that position before the supplier and, when it publishes its own notice, may put its customers in the same position before itself. Notice what you are about to pass on.

**Those who work there.** The assistant also records what Joana writes, in how many seconds and with which corrections. That record is born to improve the system and may end up in a performance review. If the agency does not intend to do that, write down that it will not, and delete what will not be used. If it does, the conversation is a different one, and has to happen first, with the people concerned and with whoever looks after employment relations.

## In defence of the cap
It is tempting to read the twelve-month cap as bad faith. Try the other side. The supplier sells for pennies a service used to write poems and to guide someone who has missed a flight. It does not see the use, does not choose the customer and does not know what a wrong answer is worth in each place. If it answered for everything, it would have to charge everyone as if they were all hospitals, or turn away anyone who looked risky. The small agency would be the first to be turned away.

The argument is a good one, and it has a limit. It justifies not covering what the supplier cannot see or control. It does not justify limiting what the supplier alone controls: leaking what was in its keeping, training after promising not to, changing the model without notice. Notice that OpenAI's contract takes some cases out of the cap, such as gross negligence [@openaicontrato2026, item 14.2].

Out of this comes a request that a reasonable supplier can hear: "we accept the cap for errors in the answers, which are ours. We want a higher cap, or none, for what happens to the data **while it is with you**". Asking for everything unlimited ends the conversation. Asking for what follows control begins it.

## The criticism from those who think contracts are a distraction
Some people say that this whole conversation is a way to sleep soundly. The clause prevents nothing, the supplier is too big to be held to account and the way forward would be to run an open model in-house.

The criticism is right in its diagnosis. A cap of twelve months of invoices frightens nobody, and checking is hard. It skips the price of the alternative. Running in-house swaps a contract risk for operating risks: updating, protecting, measuring, being on call at night. The first pass turned that option down for lack of a team, and the reason still holds.

Each position has its condition. When the data is so sensitive that it should not leave on the strength of any promise, such as a medical record or a report of wrongdoing, the contract is the wrong tool, and the local model, even a worse one, may be the right one. The model in the University of Brasília dissertation was made with that idea: it finds less data than the large ones, and runs in-house [@souzafilho2025, p. 36]. When the data is ordinary and can be reduced, contract plus mask plus design solve most of it, for less.

There is still a third option, that of not using it. If the assistant answers questions that a well-written page would answer, the page keeps nothing, invents nothing and never retires.

# agora
## The six questions, ready to send
Copy them, change the names and send them in writing. The third column says what a good answer brings.

| Question | Why ask it this way | Sign of a good answer |
|---|---|---|
| Do you use what we send to train, evaluate or **improve** any product? | "Train" is narrow | Cites the item in the contract and says who can authorise an exception |
| Which copies exist, where, for how long, and what makes each period longer? | "How long do you keep it?" receives a single number | A table by type of copy and by feature |
| In which situations may a person read it, from which company and which country? | Support and abuse review are people | Says who, with what record, and how to switch it off |
| In which countries is it kept and processed, and what basis does Brazilian law have there? | These are two places | Brings the Brazilian standard clauses |
| How much notice do you give before changing or retiring the model, and where is that written? | The page may change | A period in the contract and a dated model name |
| If a wrong answer causes harm, what do you pay, up to how much and in which cases? | The honest answer is usually "nothing" | States the cap and what is left out |

An answer of "we do not know", with a date for finding out, is worth more than a "yes" with no document.

## One decision sheet, filled in
A fictional case, in the format that fits on one page.

**Use.** Answering questions about luggage, times and rebooking. **Does not:** refuse a refund, talk about health, give a final price.

**Data.** Free text comes in. The mask replaces CPF, passport, telephone and email. Measured on 400 conversations checked by two people: some data got through in 9%. **If it passes 12%,** switch off.

**What is guaranteed.** No training and no improving: item 4.2. Kept for 30 days: data annex. Region: a setting, with a screenshot of 12 January. Change of model: 90 days, in the signed order.

**What is not.** Harm from a wrong answer: a cap of 14,400, and a wrong answer is not a breach. **It stays with us.** We deal with it by looking up the flight system, checking answers about money and a reserve in the budget.

**Who signs for the risk.** Beatriz. **Review.** In 90 days, or with every new model, new feature or new destination.

The line "what is not" is the most useful on the sheet. A decision that lists only guarantees was not read to the end.

## The notice on the first screen
The message the customer reads before writing is the only part of this work they see. This template has four sentences, in the fictional case:

::: exemplo Text of the notice
You are talking to an automatic assistant from Maré Alta. It can make mistakes: times and amounts count when they appear with the booking link. To reply, we use another company's service, which keeps the conversation for up to 30 days; do not send documents here. To talk to a person, write "person" at any time.
:::

Each sentence does a job: it says this is a machine, says what to rely on, says where the message goes and gives a way out. The notice does not remove the agency's liability. It prevents part of the harm, which is better.

Test it with three people who do not work there. Ask them to explain, in their own words, what happens to the message. If anyone says "it stays between us", rewrite it.

## A conversation about the discount
A fictional scene. The supplier offers 20% off if it can use the messages to "improve the service". Beatriz wants to accept; Samir asks for ten minutes.

**Beatriz:** "It is 240 a month. Everybody does it."

**Samir:** "May I ask what improving means?"

**Beatriz:** "Ask him."

**Samir, in writing:** "What use, by whom, for how long, and how do we withdraw a message afterwards?"

**Supplier:** "Quality evaluation and development. Once incorporated, a message cannot be withdrawn."

**Beatriz:** "It cannot be withdrawn?"

**Samir:** "If the customer with the wake asks us to delete it, we will have to say that we sold it for 240 and that it is not coming back."

**Beatriz:** "What if we sent invented conversations?"

**Samir:** "Then I am in. I will write two hundred, with Joana. He gets his travel examples, and nobody loses anything."

Samir did not say it was illegal, because he did not know. He asked, and the answer did the work. He also had something good to propose instead.

## On Monday, in one hour
1. List every place in the company from which customer text is sent to a model, including someone's personal account. Ask without threats, or the list will come back short.
2. For each one, write down which contract applies. "None" is a frequent answer.
3. Take the most used and open its data retention page. Note the date of reading.
4. Read twenty real messages, with the people who answer them. Count how many bring something you did not ask for.
5. Choose one thing to stop sending this very week.

## Exercises

::: exercicio 1. Three sales phrases
Rewrite each phrase as a question that does not accept "yes" for an answer: (a) "Your data is 100% secure." (b) "We are LGPD compliant." (c) "The model never changes without notice."
:::
::: solucao
(a) "Which incidents have you had in the last two years, how quickly did you tell customers, and may I see the latest audit report?" (b) "In what role do you act in each processing activity, which standard clauses do you use for the transfer and who is your data protection officer?" (c) "What was the last change, when did you give notice, through which channel, and in which item of the contract is the period?"

A good question asks for a dated fact or a document. Accept other wordings that do so.
:::

::: exercicio 2. How accurate the mask has to be
A clinic wants at most 5% of messages with four pieces of personal data to let any through. (a) What hit rate per piece is needed, assuming independence? (b) At 98% per piece, how many of 1,000 such messages slip through? (c) Give one reason for the real result to be worse.
:::
::: solucao
(a) $r^4 \ge 0.95$, so $r \ge \sqrt[4]{0.95} \approx 0.987$, or 98.7%. (b) $1 - 0.98^4 \approx 0.078$, about 78. (c) The hits are not independent: a person who writes in a way the mask does not know writes the whole message like that. Also valid: the mask was measured on texts different from the clinic's.
:::

::: exercicio 3. The equal mark
Model A gets 170 of 200 right, and B gets 172. Comparing one by one, B gets wrong 16 that A got right, and gets right 18 that A got wrong. (a) Check that the numbers add up. (b) Is the change safe? (c) What information is missing?
:::
::: solucao
(a) $170 - 16 + 18 = 172$. (b) The mark does not say. Thirty-four answers changed, 17% of the total. The difference between 16 and 18 is compatible with chance, so there is no sign that B is better or worse **on average**. (c) Which are the 16. If they are all about rebooking, the assistant got worse in the subject that costs most. Also missing: how serious each error is, and whether the set of 200 resembles today's questions.
:::

::: exercicio 4. Who keeps what
For each item, say who should keep it, why and until when, in one sentence: (a) the customer's question; (b) the assistant's answer; (c) the model version; (d) the CPF typed by mistake; (e) the fare shown.
:::
::: solucao One possible answer
(a) The agency, masked, for the period in which a complaint can still arrive, settled with the lawyers. (b) The same, because it is the proof of what was said. (c) The agency, together with the answer, otherwise nobody can reproduce the error. (d) Nobody: replace it with a code on the way in and do not record the original. (e) The agency, with time and source, because fares change. The supplier does not appear on any line. If it keeps one of these, it is for a need of its own, and the contract has to say which.
:::

::: exercicio 5. Draw the incentive
A supplier can protect the data better at a cost $c$. If it does not, a leak happens with chance $p$ and causes harm $D$ to the end customers. The contract limits what it pays to $T$, smaller than $D$. (a) When does it protect out of self-interest? (b) When would it be good for everyone if it did? (c) In what range of costs does the contract fail? (d) Name two ways to shrink that range without raising $T$.
:::
::: solucao
(a) It protects if what it spends is less than what it would avoid paying: $c < pT$. (b) It is good for the group if $c < pD$. (c) In the range $pT < c < pD$, protecting would pay off for everyone, and it does not protect. The range is wider the lower the cap is in relation to the harm.

(d) Reduce $D$, by sending less data: the right-hand side shrinks until it is close to the left. Add losses that do not pass through the contract, such as a penalty from an authority, reputation, or a customer who can leave without trouble, which works like a larger $T$ without touching the clause. Demand the protection as an **act**, and not as a result, with an audit: the obligation no longer depends on the supplier's own sum. The model ignores the fact that the customer can also reduce $p$, and that a very high $T$ raises the price or drives the supplier away.
:::

::: exercicio 6. Qualifying case: the city's complaints office
A fictional city council, with 300,000 residents, wants a language model to summarise and route the messages sent to its complaints office. The facts:

- 900 messages arrive a day. The present queue is 11 days.
- A sample of 200 showed that 14% mention health, 6% report wrongdoing by a council employee and 3% mention a child.
- Supplier A is foreign, with the best model. It keeps data for 30 days, offers zero retention on a list of models, processes outside Brazil, has a 12-month cap and gives 60 days' notice before retiring a model.
- Supplier B is Brazilian, resells A's model in Portuguese, with a local court and a 24-month cap. It did not answer whether it keeps a copy of its own.
- The technical team, of two people, tested an open model in-house: it routes 81% of messages correctly. A's gets 90%.
- The union fears that the reports will identify those who made them.
- The council's secretary wants to announce the service in 40 days.

Make a recommendation of up to one page. Say what you do with the reports of wrongdoing.
:::
::: solucao One defensible answer, with comments
**Recommendation.** Split the flow before choosing a supplier. The screen asks for the subject. Reports of wrongdoing and matters involving children **do not pass through an external model**: they go straight to a person, in a queue of their own. For the rest, use the open model in-house for 60 days, as a suggestion for routing, with the staff confirming. In parallel, send the six questions to A and B. The announcement in 40 days talks about the new queue for reports and the shorter wait, and not about artificial intelligence.

**Why.** The city's problem is the 11-day queue, and not the lack of a model. With 900 messages, 81% correct routes about 729 a day well; 90%, about 810. The difference is 81 messages, which a person corrects because someone was going to read them anyway. In exchange, nothing leaves. A report identifies its author by its content even without a name: the department, the shift, what was seen. The mask does not solve that, as the Zurich study showed for other texts.

**What we accept losing.** Nine points of accuracy, and the upkeep of a system by a team of two. The second is the serious risk of this answer. If one of the two leaves, the plan changes.

**What would change our mind.** B answering in writing that it keeps no copy, with zero retention contracted for the model used and the Brazilian standard clauses. Then the ordinary messages can go outside.

**Another defensible answer.** Contract B now, for the ordinary messages only, with a measured mask, because a team of two operating a model is the weakest link. It depends on the missing answer, and so it cannot start before it.

**Marking criteria.** More marks for those who: treat reports of wrongdoing as a case apart; notice that up to 23% of the messages have a delicate subject (the three groups may overlap), and that the split depends on people marking the right subject; notice B's unanswered question; compare the gain in accuracy with whoever will be checking anyway; include the union; and say what is announced. Fewer marks for choosing by accuracy or nationality, assuming that zero retention solves the reports or promising the 40 days without saying for what. Public contracting has rules of its own, and the answer should say that the lawyers and internal control come in at the beginning.
:::

## A piece of research that fits in one semester
**Question.** What changes, and how often, in the AI suppliers' pages that describe data retention and the retirement of models?

**Method.** Choose six suppliers and the corresponding pages. Save a copy every week for four months. Classify each change: more protection, less protection, clarification or form. Two people classify separately and compare.

**Data.** The public pages and, where they exist, old copies in internet archives.

**Threats.** The page is not the contract, and a change of text may not change the practice. The archive has gaps. Six suppliers do not represent the market. And whoever classifies tends to see a decline in confusing text: hence the second person.

# lembrar
## What is firm, what is a clue and what is a bet
**It is written.** Training, keeping, reading, processing and retiring are different clauses, with different periods. In the commercial contracts read, checking the answer is up to the user, and there is a cap. For the Brazilian consumer, the company that serves them does not get off with a notice.

**It has been measured.** Models can give back passages from their training. They can infer who wrote a text with no names in it. The same service name has changed its behaviour within three months. A mask that does very well in its own test may do much worse on new texts. Each measurement holds for that study's models and texts.

**It is a clue.** Take-it-or-leave-it terms are, in general, favourable to whoever writes them. The samples are of products open to the public and from one period only.

**It is a bet.** That your supplier will do what it signed. It is usually a good bet. Go on calling it by its name.

## Three disagreements that have not ended yet
**Keep in order to protect, or not keep in order to protect?** Suppliers say that certain abuses show up only when many messages are looked at together. Regulated customers say that they cannot leave a copy outside. The answer of 2026, keeping it in the customer's cloud with automated analysis, partly satisfies both sides. It remains to be known how well the analysis works and who audits it. The announcements are the suppliers' own [@openaizdr2026; @anthropicefs2026].

**Who should pay for the model's mistake?** One position says: the user, who chose where to use it. Another says: the maker, the only one who can improve it. Cobbe and colleagues observe that each sees a piece: the supplier does not know the use, and the user does not know the model [@cobbe2023, p. 8-9]. The likely answer is a division, and today's contracts divide in one way only.

**A new law or the law that already exists?** In Brazil, on 16 December 2026 the Chamber of Deputies approved urgent status for the vote on the artificial intelligence bill, with deputies complaining that they did not know the final text [@mobiletime2026]. Up to 28 December, we found no news of a vote on the bill itself. Nunes holds that the current liability rules already reach harm caused with AI [@nunes2023]. For anyone signing a contract this week, the data law and the consumer law apply, together with a clause requiring the text to be reviewed when there is a new law.

## Open problems, and how to investigate them
**Can anyone prove the deletion?** Today people rely on audits and declarations. *Question:* what technical evidence would convince a third party? *Method:* bait with invented data and a deletion request, repeated across several services. *Threat:* not finding the bait does not prove that it has gone.

**How much does human review catch?** Almost every contracting decision promises a person checking. *Method:* plant known errors in a fraction of the answers and measure how many are caught per hour of work and by time of day. *Threat:* people who know that errors have been planted look harder. It also has to be agreed with the people concerned, and the result must never be used to punish them.

**Are negotiated contracts better?** Research reads public terms. Contracts closed between companies stay in drawers. *Possible data:* public contracts, which have to be disclosed. *Threat:* the public sector negotiates in a way of its own.

## What would change this lesson's mind
If suppliers came to answer for errors in the answers, with a cap linked to the harm, the section on the agency in the middle would lose its force. If a mask appeared that resisted inference, and not only pattern search, the order "send less" could give way to "send it masked". If Brazilian law sets duties along the chain, half of the questions will become obligations, and what remains are the ones only your company can answer. The pages cited change: before using a period from this lesson in a meeting, open the page and note the date.

## For those who are starting out
You do not need to understand neural networks to make a difference here. You need Beatriz's question: **where is it written?** Ask it with curiosity, and not as an accusation. People who sell usually like a customer who reads.

And hold on to the image of the 11.40 p.m. message. Behind "personal data" there is someone in a hurry, telling a machine more than they wanted to, because they need help. The contract is the part of the care they will never see.
