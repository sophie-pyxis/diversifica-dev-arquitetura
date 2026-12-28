# ideia
## The name of the role does not tell you the decision
Take the word custodian and cross Australia with it. Richard Varhol and colleagues, at Curtin University, put into one table what each state or territory government writes about two data roles in health. In the Australian Capital Territory, the **custodian** authorises use, and the steward looks after operations. In the Northern Territory it is the other way round: the custodian maintains the collection, and the **steward** authorises. In New South Wales and Tasmania, authorisation goes back to the custodian [@varhol2025, appendix 1].

The documents are official, come from one country and deal with the same kind of data. Someone who moves from Darwin to Hobart with the title of custodian arrives with the same card and a different authority.

The first pass already showed the way out: write down the decision, and not only the title. What is still missing is why these three decisions, where each one comes from and what is lost when two of them end up in the same hands.

::: definicao A data role, in this lesson
A role is permission to have the last word on **one kind of question** about a dataset, together with the duty to answer for that word. The **owner** decides the **purpose**: what the data is for, what it means and when it stops being needed. The **custodian** decides the **means**: how to store, copy, protect and recover it. Whoever answers for the **product** decides the **promise**: what is delivered, to whom, when, and with how much notice of change.
:::

Purpose, means and promise are this lesson's words. They work as a test: faced with a request, ask which of the three changes. If more than one changes, the request needs more than one answer.

The lesson [aula:donosdados3] studies the owner beside those who look after the product and the order of work. What is new here is the custodian, the role people talk about least and the one that shows up most when something is lost.

## The custodian is older than the computer
The role came from at least three places, and each left a mark.

**From the archive.** Margareth da Silva devoted her doctorate, at the University of São Paulo, to archival custody. The Brazilian dictionary of archival terms defines custody as the legal responsibility to keep and protect archives, *regardless of any ownership* [@silva2015, p. 38]. A century ago, the British archivist Hilary Jenkinson split that responsibility in two. **Physical defence** protects against fire, damp and theft. **Moral defence** protects against tampering, and the main danger, he said, is the archivist, who may do wrong without meaning to [@silva2015, p. 148].

**From contract law.** Brazil's Civil Code has a chapter on deposit: someone receives a thing to keep until its owner asks for it back. The keeper must treat it with the care they give to what is theirs, article 629. And article 640 says what they may **not** do: use the thing, or pass it to somebody else, without express leave from the person who left it [@codigocivil, arts. 627, 629 and 640].

**From information security.** The Brazilian federal rule on the inventory of assets requires the people responsible to be recorded for each one, both *owners and custodians* [@gsi2021, art. 6]. DNIT, the transport infrastructure agency, wrote the clearest definition we found when it applied that rule. The custodian looks after assets that do not belong to them, by delegation from the owner, and applies the controls the owner has communicated. The owner may delegate routine tasks, and the responsibility stays with them [@dnit2021, arts. 4 and 17].

All three say the same thing, centuries apart. Whoever keeps something answers for keeping it. Keeping it does not bring the right to use it.

```svg alt="Three origins of the custodian, the archive, the deposit contract and information security, point to the same rule: keep without using" legenda="Read from top to bottom. Three traditions that were born apart arrived at the same rule."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="290" height="54" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="37" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">archive</text><text x="28" y="58" font-size="15" text-anchor="start" fill="#e6edf3">keep it safe, never alter it</text><path d="M304 41H346" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="80" width="290" height="54" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="28" y="103" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">deposit contract</text><text x="28" y="124" font-size="15" text-anchor="start" fill="#e6edf3">do not use it without leave</text><path d="M304 107H346" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="146" width="290" height="54" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="169" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">security</text><text x="28" y="190" font-size="15" text-anchor="start" fill="#e6edf3">apply the owner's controls</text><path d="M304 173H346" stroke="#94a3b8" stroke-width="2.5"/><path d="M346 41V214" stroke="#94a3b8" stroke-width="2.5"/><path d="M346 200L346 226" stroke="#94a3b8" stroke-width="2.5"/><path d="M346 226L351.3 216.3L340.7 216.3z" fill="#94a3b8"/><rect x="14" y="228" width="372" height="48" rx="10" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="200" y="258" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">keeping gives no right to use</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M304 41H346V222"/></circle></svg>
```

::: limite What the comparison with a deposit does not allow
The Code speaks of a movable thing that is given back. Copied data stays where it came from, and "giving it back" does not erase the copy. The comparison is this lesson's own. It helps us think, and it does not say that Caio is a depositary before the law. For personal data, the law that applies in Brazil is the LGPD.
:::

## Data protection law repeats the split when the custodian is another company
If the chain of clinics hires a cloud service to store the appointments, the custodian becomes a company. Brazil's LGPD calls this figure the **processor**. Article 39 requires it to process the data according to the instructions of the **controller**, the organisation that decides. And article 42 says what happens when it steps out of line: if it does not follow the lawful instructions, it is jointly liable for the harm, as though it were a controller [@lgpd, arts. 39 and 42].

The sentence has a practical consequence. A custodian who decides the purpose is not protected by the explanation "I only did the technical part". In that act, they changed roles. The roles in the law have their own lesson, [aula:lgpdpapeis].

One caution: Caio is an employee of the chain, and not a processor. Within the organisation, it is the whole chain that answers to the patient. The card on the wall divides the work of deciding, and not the company's liability.

## In finance, the custodian also exists to check the one who decides
So far the custodian obeys the owner. The securities market adds a function that hardly any data manual mentions: the custodian is a **second source**.

Whoever manages a client's money decides what to buy and sell. The shares are kept by another firm, the custodian, and it is the custodian that tells the client what is in the account. If the manager and the custodian are the same house, the client only has the word of the one who decides. In 2009, the United States Securities and Exchange Commission reformed this rule after a series of misappropriation cases, several of them involving managers who kept their clients' assets themselves. The reform encourages an independent custodian, requires the statement to go **straight** from the keeper to the client and asks for a surprise check every year, to provide *another set of eyes* [@sec2010, p. 1456-1462].

In Brazil, CVM Resolution 32 requires the custodian to act with loyalty to investors, to separate their assets from its own and to **reconcile every day** what it holds with what the central depository shows [@cvm2021, arts. 12 and 13].

Bring that to the clinic. Suppose the board asks how many appointments were booked in March. If the number comes from Íris, who is judged by it, it is worth asking Caio for the same count, taken straight from the database. The reason is not distrust. It is reconciliation. Caio does not decide what counts as a no-show. He can say, without asking leave, how many rows there are.

The Commission itself points out the limit. Misappropriation also happened in accounts held by an independent custodian [@sec2010, note 35], because the one who decides can give a false order to an honest keeper. The second source catches the invented number. It does not catch the wrong order that was carried out correctly.

## Three explanations for where a decision belongs, and they do not agree
**The decision goes where the knowledge is.** Michael Jensen and William Meckling separate two kinds of knowledge. **General** knowledge costs little to pass on. **Specific** knowledge costs a lot. There are two ways to bring knowledge and decision together: move the knowledge to whoever decides, or move the decision to whoever knows. When moving the knowledge costs more, the decision should travel [@jensen1995, p. 4-6]. A delegated decision creates a second problem, that of making sure the person uses it for the common goal and not for their own [@jensen1995, p. 1-2].

Apply it to the clinic. What missing an appointment means, to people who treat patients, is Íris's knowledge. What happens to the copy when the disk fails is Caio's. What the rota team does with the number at seven in the morning is Lúcia's. That makes three kinds of knowledge that are costly to move, in three people.

**The decision goes to whoever owes loyalty.** The legal scholar Sara Rosenbaum studied the stewardship of health data and describes it as a relationship of **trust**: whoever manages the data owes loyalty to the people whose data is there [@rosenbaum2010]. On this reading, the main question is no longer "who knows most?" and becomes "who is obliged to think of the patient?". The idea has a serious critic. Lina Khan and David Pozen examine the proposal to treat platforms as *information fiduciaries* and warn that it may breed complacency: the word loyalty reassures, while the business model stays the same [@khan2019].

**The decision appears in the work.** Elena Parmiggiani and Nana Kwame Amagyei studied an ecological network whose data is spread over many places. Instead of roles named from above, they saw **several centres of decision** with some autonomy, formed in the very practice of preparing and maintaining the data [@parmiggiani2025]. Anyone who follows this reading is wary of the card on the wall: the governance already exists, and the card either describes it or gets in the way.

The three explanations look in different places. The first looks at knowledge, the second at interest and the third at what people already do. In this lesson, the first decides the initial design. The second works as a veto: if the person who knows most also gains from the use, somebody else checks. The third corrects the card after a few months of real requests.

## Five subjects do not fit neatly into three roles
The most cited academic framework on the subject is by Vijay Khatri and Carol Brown. They separate **governing** from **managing**. Governing means saying which decisions exist and who takes them. Managing means taking them and carrying them out. Their example: governance settles who has the right to set the quality standard; management chooses the measures [@khatri2010].

The framework has five subjects: principles, quality, metadata, access and life cycle. Foivos Anastasopoulos's dissertation, at Leiden University, reproduces the table with the questions for each one and the candidate roles [@anastasopoulos2016, p. 35]. Two details catch the eye of anyone looking for the custodian. The backup and recovery programme sits inside the subject of **access**. And none of the candidate roles is called custodian.

| Subject | What is purpose | What is means | What is promise |
|---|---|---|---|
| Principles | What the appointments are for | | Whom they are meant for |
| Quality | Which error is serious for the patient | How to measure and correct | The level that users can expect |
| Metadata | The meaning of "no-show" | Where the definition is recorded | The notice that it has changed |
| Access | Who may see it, and for what | How the system applies this | How to ask and when it comes |
| Life cycle | Until when it makes sense to keep it | How to copy and erase | How long the old version stays up |

The table is this lesson's own. It shows why arguing about "who owns quality" tends to stall a meeting: quality has a piece in every column. Dividing by subject forces someone to be in charge of what they do not know. Dividing by **kind of question** cuts each subject at the point where knowledge changes hands.

The literature itself gives a warning about what gets written in this field. Ibrahim Alhassan, David Sammon and Mary Daly examined 31 papers and counted 110 data governance activities. Most were of the *defining* kind. Accounts of *implementing* and *monitoring* were missing [@alhassan2016]. A card of roles is, from top to bottom, a defining activity. The next parts of this lesson deal with the rest.

## The product role exists because someone is on the other side
The third role is the newest. Zhamak Dehghani described it in 2020, as part of the *data mesh* proposal: a person in the domain, with deep knowledge of who uses the data, who answers for measures such as quality, time to use and satisfaction [@dehghani2020]. M. Redwan Hasan and Christine Legner studied companies in traditional industries and list this figure among five mechanisms that bring those who supply data closer to those who consume it, beside the data contract, the catalogue and the life cycle [@hasan2024].

A larger study, outside the world of data, helps to predict what will happen to Lúcia. Julian Bass and Andy Haxby listened to 93 practitioners in 21 organisations about the *product owner* in large projects. The role did not fit into one person. It became a team, with someone who sponsors, someone who negotiates, someone who looks after release dates and someone who assesses risk [@bass2019, p. 2-5]. The lesson's conclusion: write the product role's **decision** in one line, because the list of tasks will grow, and other people will join it.

What a data product needs to have is in [aula:dataproduct], and the order of the work is in [aula:podados].

# imagine
## The choir shows the split and hides who is being sung about
**Where it is right.** The three people look after the same music and ask different questions. Whoever stores the sheet music can say "this page is torn, it will not survive another copy", and the conductor needs to hear it. That is a warning, and not a veto on the repertoire. The choir also shows the most common short cut: whoever needs to sing today looks for the person with the key, because the person with the key is right there.

**Where it misleads.** With sheet music, the stored copy is the same as the one that is sung. With data, storing already means choosing: which fields to copy, how many versions to keep, what to throw away when space runs out. Caio takes small decisions about the meaning of the data every week, often without knowing it. The King's College London study, further on, shows one of them costing a great deal.

**What it hides.** Sheet music is not about anybody. The appointments are about people who booked a consultation, and none of them is in the story. If the chain added a fourth figure to the choir, it would be someone in the audience who finds out, halfway through the concert, that the words of the song are the letter she wrote to her doctor.

# preveja
## We predict that a small change in the code is small in meaning
Bruno bet on it: "you only need to change a filter". The size of the change in the code and the size of the change in meaning do not go together. A one-line filter can rewrite the story of a whole year.

The literature on no-shows itself displays the scale of the confusion. Leila Dantas and colleagues, at PUC-Rio in Brazil, gathered 105 studies from many specialties and found an average rate of 23%, ranging from 13.2% in Oceania to 43.0% in Africa [@dantas2018]. A study of clinics run by the State of São Paulo defines a no-show as failing to attend *without any notice* [@bittar2016, p. 19]. By the São Paulo definition, the patient who rings an hour before did not miss the appointment. By the definition of our chain's rota team, they did.

Comparing two no-show rates without reading the two definitions means comparing two decisions, and not two places.

## We predict that whoever stores the data knows its value
People who use the data every day imagine that the technical team knows how important each folder is. The technical team imagines that, if something were vital, someone would have said so. At King's College London, the two assumptions lived side by side for years. The consultancy that investigated the 2016 outage wrote that users did not know they were storing critical data in an unsuitable place, and that the IT team did not know how important it was [@pa2017, p. 6 and 11].

The right prediction is silence: if nobody said it, nobody knows. The owner's role includes **saying**.

## We predict that the custodian only carries things out
The card suggests that Caio follows orders. In practice, whoever stores also decides, and decides under pressure. Varhol and colleagues interviewed 11 custodians in nine Australian health organisations. They found a role that is sometimes an add-on to somebody else's job, and most participants reported no formal training for it. Complex requests could take up to 12 months. The caution came from laws that vary from place to place, from fear of losing the public's trust and from managers who did not know the data [@varhol2025].

Notice the mechanism. Someone who is not clear about what they may decide, and knows they will be blamed if something leaks, learns to say "not yet". Delay, there, is a decision taken by someone who should not be deciding. The study is small, relies on the custodians' own accounts and covers one sector in one country. It helps us recognise the mechanism, and not measure how often it happens.

## We predict that silence means everything is in order
If the backup were not working, someone would have complained. The sentence sounds sensible and reverses the path of the information. People who use the data only discover that the copy has failed on the day they need it. Until then, a good copy and a dead copy produce exactly the same signal: none.

The same goes for improper use. The patient who received an advert does not know that the appointments were its source. For the two most serious questions on the card, **the absence of complaints is not information**. Only a deliberate act produces the signal: restoring on purpose, drawing a sample of accesses and asking what they were for. A task that exists to produce a signal nobody asks for is the first to be cut in a busy week. That is why it needs a name and a date on the card.

## We predict that the right name solves it
The organisation replaces "responsible for data" with "Data Steward", has a badge made and expects people to act differently. Stefaan Verhulst, who has studied the subject for years, separates four current meanings of the word *steward*: a set of skills, a function in the company, an intermediary organisation and a list of principles [@verhulst2025, p. 2]. A term with four meanings guides nobody at eight o'clock on a Monday morning.

The test is cheap. Show a real request to three colleagues and ask who answers it. If the three answers differ, the problem is in the card. The lesson [aula:quemdecide] shows that not even the most complete table guarantees a better result on its own.

# rodar
## Bruno's filter moves the rate from 12% to 20%
Bruno, Caio, Lúcia and Íris are looking at the same appointments. Here they are in miniature, with invented numbers: 200 appointments booked in a month. In 150 the person came. In 24 they did not come and gave no notice. In 16 they gave notice on the day itself. In 10 they gave more than a day's notice, and the slot could be used.

```sql rodar
create table appointments (status text, total integer);
insert into appointments values
  ('came', 150),
  ('vanished', 24),
  ('notice on the day', 16),
  ('notice before', 10);

with t as (
  select
    sum(total) filter (status = 'vanished') as vanished,
    sum(total) filter (status = 'notice on the day') as day,
    sum(total) filter (status = 'notice before') as before,
    sum(total) as everyone
  from appointments
)
select 'Bruno: only those who vanished' as rule,
       round(100.0 * vanished / everyone, 1) as rate from t
union all
select 'rota: whoever left the slot empty',
       round(100.0 * (vanished + day) / everyone, 1) from t
union all
select 'rota, without the returned slots',
       round(100.0 * (vanished + day) / (everyone - before), 1) from t
union all
select 'everyone who did not come',
       round(100.0 * (vanished + day + before) / everyone, 1) from t
order by rate;
```

Four rules, four rates, from 12% to 25%. No patient behaved any differently, and none of the sums is wrong. Whoever chooses the rule chooses the size of the problem the board will see.

The example separates two decisions that usually travel together. The one about the **numerator**: does notice on the day count? The one about the **denominator**: does a slot returned in time belong in the total? Bruno only asked for the first. If Caio had applied the request without asking, the second would have been settled by whatever was already in the code, and nobody would have known there was anything to decide.

## Why Íris proposed two counts instead of choosing one
Íris did not settle for the middle. She chose the only option that destroys no information, and this can be proved.

::: teorema Separating lets you add later; adding does not let you separate
If the appointments store the counts of "vanished" and "notice on the day" in distinct fields, any rule that adds any combination of them can be worked out later. If they store only the sum, no calculation recovers the parts.
:::
::: demonstracao
Let $a$ and $b$ be the counts. Storing the pair $(a,b)$, the rules $a$, $b$ and $a+b$ are functions of what was stored. Storing only $s = a+b$, the months $(24,16)$ and $(10,30)$ leave the same record, $s = 40$, and have different values of $a$. A function gives a single result for each input. So there is no function of $s$ that returns $a$ in both cases.
:::

The consequence helps to order the roles. When in doubt about the **meaning**, store the finest form that has an acceptable cost. This buys time for the owner to decide. Storing more has a price too, and it is not only disk space: each field about a person is one more field to protect and to erase. The LGPD asks for the minimum necessary for the purpose [@lgpd, art. 6, III]. Between "store it fine" and "store little" there is a real tension, and the person who resolves it is the owner, after listening to whoever looks after privacy.

## Every extra signature on the form opens a door
The broken form in the first pass accepted the signature of *anyone with access*. It looks like a demanding rule. It gets weaker with every new person who gains access.

::: teorema Approval by any key
Suppose $k$ people have the power to approve. Each of them, faced with a request that should be refused, approves it by mistake with probability $e$, independently. The person asking can try someone else after a refusal. The chance that the improper request goes through is $1-(1-e)^k$, and it never falls as $k$ grows.
:::
::: demonstracao
The request is only stopped if all $k$ people refuse. Each refuses with probability $1-e$, and the decisions are independent, so all refuse with probability $(1-e)^k$. The complement is $1-(1-e)^k$. Since $0 \le 1-e \le 1$, the power does not grow with $k$, and the complement does not fall.
:::

With $e = 5\%$, one person lets through 1 improper request in 20. With 2 people, the chance is 9.8%. With 10, 40.1%. With 20, 64.2%. Nobody became less careful. What changed was the number of doors.

::: limite What this sum assumes
It assumes that the person insists until the list runs out and that refusals are not shared. A visible record of refusals breaks the second assumption: whoever receives the request sees that Íris has already said no. It is a cheap repair, and it works better when the record keeps the reason.
:::

## A copy nobody has tested is a bet
Caio's decision has a sum behind it too. A backup can stop working in silence: the disk fills up, the program changes version, the password expires. Suppose this happens at random, $\lambda$ times a week on average, and that only a restore test finds it. Caio tests every $T$ weeks and repairs whatever he finds. An accident falls in any week. What is the chance that the copy is dead that day?

::: demonstracao The chance of needing the copy when it is no use
If $u$ weeks have passed since the last test, the copy has already failed with probability $1-e^{-\lambda u}$. The accident falls anywhere in the interval with equal chance, so the average is
$$ \frac{1}{T}\int_0^T \left(1-e^{-\lambda u}\right)du = 1-\frac{1-e^{-\lambda T}}{\lambda T}. $$
For small $\lambda T$, this is close to $\lambda T/2$.
:::

Take one silent failure a year on average, a number invented for the sum.

| Test every | Chance that the copy is no use on the day of the accident |
|---|---|
| 4 weeks | 3.8% |
| 13 weeks | 11.5% |
| 26 weeks | 21.3% |
| 52 weeks | 36.8% |

Read the table with the roles in hand. **Which row is acceptable** is a question for Íris: she knows what losing a month of appointments costs. **How to reach that row** is a question for Caio: test more, keep another copy elsewhere, watch the size of the file. Caio cannot choose the row on his own, and Íris cannot demand the top one and refuse the hour of downtime that the test needs. How to work out loss and recovery time is in [aula:backuprestaura].

```svg alt="Bar chart of the chance that the copy is no use: 3.8% with a test every 4 weeks, 11.5% every 13, 21.3% every 26 and 36.8% every 52" legenda="Taller bars are worse. Íris chooses the height she accepts. Caio chooses how to get there."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M24 204H384" stroke="#64748b" stroke-width="2"/><rect x="40" y="187.3" width="60" height="16.7" rx="4" fill="#34d399"/><text x="70" y="179.28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">3.8%</text><text x="70" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">4</text><rect x="128" y="153.4" width="60" height="50.6" rx="4" fill="#facc15"/><text x="158" y="145.4" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">11.5%</text><text x="158" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">13</text><rect x="216" y="110.3" width="60" height="93.7" rx="4" fill="#fb923c"/><text x="246" y="102.28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">21.3%</text><text x="246" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">26</text><rect x="304" y="42.1" width="60" height="161.9" rx="4" fill="#fb8b8b"/><text x="334" y="34.08" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">36.8%</text><text x="334" y="224" font-size="16" text-anchor="middle" fill="#a9b7c6">52</text><text x="204" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">weeks between restore tests</text></svg>
```

## Three copies may be worth little more than one
The usual reaction to the table is "then let us have three copies". King's College and GitLab had several, as the next part tells. The sum shows why that did not save them.

Suppose $n$ copies. With probability $c$, a common cause brings them all down at once: they live on the same equipment, use the same password, depend on the same alert that nobody reads. Outside that case, each one fails on its own with probability $q$.

$$ \Pr[\text{none works}] = c + (1-c)\,q^n $$

::: teorema The floor of the common cause
However many copies are made, the chance that none works never falls below $c$.
:::
::: demonstracao
The second term is a product of numbers between 0 and 1, so it is not negative. The sum is therefore at least $c$. When $n$ grows and $q<1$, $q^n$ tends to zero, and the chance tends to $c$ without crossing it.
:::

With $q = 11.5\%$ and $c = 2\%$, one copy fails in 13.3% of accidents, two in 3.3%, three in 2.1% and ten in 2.0%. The third copy adds almost nothing, and the tenth adds nothing. Separating the causes is worth more than adding copies: another place, another password, another person checking.

The sum divides the conversation between the roles. Íris does not need to know how many copies there are. She needs to hear from Caio **what would bring them all down at the same time**. The values of $c$ and $q$ are invented. In real life, $c$ is the number nobody has, and the question is still a good one.

## Moving the knowledge or moving the decision: a sum in hours
Jensen and Meckling's idea can be put into half a page of a spreadsheet. For each kind of request, estimate two costs of leaving the decision with each person: the hours needed to **teach** them what they do not know, and the hours of **repair** that their position tends to cause. The numbers below are invented, in hours per request.

| Request | With Íris | With Caio | With Lúcia | Lowest |
|---|---|---|---|---|
| Change what counts as a no-show | 1 + 1 = 2 | 6 + 2 = 8 | 3 + 2 = 5 | Íris |
| Change the way of copying | 9 + 1 = 10 | 0 + 1 = 1 | 7 + 1 = 8 | Caio |
| Change the delivery time | 3 + 1 = 4 | 4 + 1 = 5 | 1 + 1 = 2 | Lúcia |
| Allow a new use | 1 + 2 = 3 | 5 + 6 = 11 | 2 + 7 = 9 | Íris |

The first part is the cost of moving knowledge. The second is the cost of control. In the last row, Lúcia learns fast, 2 hours, and still should not decide: someone who gains when the data circulates tends to approve too much, and the repair is expensive.

The exercise is worth more for the discussion than for the result. Where two people estimate the same cell with very different numbers, there is knowledge that one of them did not know the other had. And the table ages. Good documentation lowers the first part, and a decision that needed to stay close to Lúcia may change hands.

## A role with only one person stops when they stop
In the first pass, Íris went on holiday and the request stood still. Add up holidays, sick leave, courses and full days, and suppose that each holder is available on 85% of days. A request that touches all three roles finds the three of them on the same day with a chance of $0.85^3 \approx 61\%$. On two days in every five, somebody is missing.

Give each role a deputy who is available equally often. The role is only empty if both are away: $0.15^2 = 2.25\%$. The chance of all three roles answering on the same day rises to $0.9775^3 \approx 93\%$. The sum assumes that absences are independent, and in December they are not.

The whole gain comes from three more names on the card, with the condition the first pass already set: a **written limit**. A deputy with no limit is a second owner, and an earlier section showed what happens when the doors multiply.

::: experimento Do it with your last ten requests
Pick ten requests about data that reached your team. For each one, write down whether it changed the purpose, the means, the promise or more than one. Beside it, write who actually answered. Count two things: how many were answered by someone who only had the key, and how many touched the purpose without anyone noticing. Ten cases do not measure a rate. A single one of the second kind already justifies the conversation.
:::

# linhas
## Three tests give you the kind of question
The repaired form in the first pass begins with "kind of decision". Someone has to fill in that field, and that is where people go wrong. These three tests were written for whoever receives the request without knowing the data.

1. **Purpose test.** If I told the person whose data is there what is going to be done, would they find it strange? Would any figure the board has already seen change its value? A yes takes the request to the owner.
2. **Means test.** Could the request be met without any number or any reader changing? Then it belongs to the custodian.
3. **Promise test.** Once it is met, will someone rely on it every week? Then the product has to accept it.

```svg alt="A request goes through three questions in sequence; each yes leads out to a role: owner, custodian or product; three noes mean the rule already exists" legenda="Go down through the questions. Each yes leaves on the right, towards a role. A request may leave through more than one."
<svg viewBox="0 0 400 334" font-family="system-ui"><rect width="400" height="334" fill="#0f1419"/><rect x="14" y="14" width="190" height="58" rx="10" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="109" y="39" font-size="16" text-anchor="middle" fill="#e6edf3">Would the person</text><text x="109" y="60" font-size="16" text-anchor="middle" fill="#e6edf3">find it strange?</text><path d="M204 43L262 43" stroke="#c084fc" stroke-width="2.5"/><path d="M262 43L252.3 37.7L252.3 48.3z" fill="#c084fc"/><text x="232" y="34" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">yes</text><rect x="264" y="19" width="122" height="48" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="325" y="49" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">owner</text><path d="M109 72L109 100" stroke="#94a3b8" stroke-width="2.5"/><path d="M109 100L114.3 90.3L103.7 90.3z" fill="#94a3b8"/><rect x="14" y="102" width="190" height="58" rx="10" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="109" y="127" font-size="16" text-anchor="middle" fill="#e6edf3">Same numbers,</text><text x="109" y="148" font-size="16" text-anchor="middle" fill="#e6edf3">same readers?</text><path d="M204 131L262 131" stroke="#facc15" stroke-width="2.5"/><path d="M262 131L252.3 125.7L252.3 136.3z" fill="#facc15"/><text x="232" y="122" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">yes</text><rect x="264" y="107" width="122" height="48" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="325" y="137" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">custodian</text><path d="M109 160L109 188" stroke="#94a3b8" stroke-width="2.5"/><path d="M109 188L114.3 178.3L103.7 178.3z" fill="#94a3b8"/><rect x="14" y="190" width="190" height="58" rx="10" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="109" y="215" font-size="16" text-anchor="middle" fill="#e6edf3">Will someone rely</text><text x="109" y="236" font-size="16" text-anchor="middle" fill="#e6edf3">on it every week?</text><path d="M204 219L262 219" stroke="#34d399" stroke-width="2.5"/><path d="M262 219L252.3 213.7L252.3 224.3z" fill="#34d399"/><text x="232" y="210" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">yes</text><rect x="264" y="195" width="122" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="325" y="225" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">product</text><path d="M109 248L109 276" stroke="#94a3b8" stroke-width="2.5"/><path d="M109 276L114.3 266.3L103.7 266.3z" fill="#94a3b8"/><rect x="14" y="278" width="372" height="42" rx="10" fill="#17202c" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="304" font-size="16" text-anchor="middle" fill="#a9b7c6">none: a rule already exists, follow it</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M109 14V278"/></circle></svg>
```

Ask all three, always, and in this order. The first comes first because a "yes" there suspends the others: there is no point in discussing the format of a delivery whose use has not been approved.

| Request at the chain of clinics | Purpose | Means | Promise | Who answers |
|---|---|---|---|---|
| Send the appointments to the cleaning company | yes | no | no | Íris |
| Replace the disk with a faster one | no | yes | no | Caio |
| Deliver at 6 am instead of 7 am | no | no | yes | Lúcia |
| Add the reason for the visit to the dashboard | yes | no | yes | Íris, then Lúcia |
| Move the copy to another country | yes | yes | no | Íris, with Caio |
| Stop publishing the old file | no | no | yes | Lúcia, with notice |
| Encrypt the patient's telephone number | no | yes | maybe | Caio; Lúcia, if users can no longer read it |
| Join the appointments to the birthday list | yes | no | no | Íris |
| Keep it for five more years "to be safe" | yes | no | no | Íris, with the legal team |
| Correct a time that was mistyped | no | no | no | whoever recorded it, under the existing rule |

The fifth row is a surprise. Moving to another country looks like pure means, because the file is the same. The law on who can demand access changes, and the LGPD rules on international transfer come into the conversation. The last row matters too. A great deal is no role's decision: it has already been decided and only needs doing. Taking it to the owner is what turns governance into a queue.

## The full card has six fields per role
The card on the wall has one line per role. It settles the common requests. This is the working card, filled in for the appointments. All of it is fictional.

| Field | Íris, owner | Caio, custodian | Lúcia, product |
|---|---|---|---|
| Decides | Use, meaning, retention period, disposal | Where and how to store, copy, protect and recover | What is delivered, to whom, when, with what notice |
| Must listen to | The data protection officer; the legal team; Lúcia about the effects | Íris about how much can be lost | Those who consume; Caio about what is feasible |
| Does not decide alone | A new use that benefits her own department | Leaving something without a copy; sending the data to a third party | Changing the meaning of a field |
| Must warn | When the importance of the data changes | When the tolerance cannot be met | Thirty days before changing or ending |
| Deputy and limit | Noel: routine uses; a new use waits | Rui: restore and block; erasing waits | Dora: postpone a delivery; promising waits |
| Evidence kept | Request, answer and reason | Date and result of the last restore test | Version, date and list of who was told |

The field most often missing from ready-made templates is the third. It translates the rule of article 640 for the office: each role has a limit that is not crossed without leave. The fourth field corrects the silence that brought King's College down. The last one serves whoever arrives later.

The UK Government wrote the split the same way, in other words: the owner is accountable for the data and decides major changes, and the custodian captures, stores and disposes of it in line with what she required [@gds2026, section 6]. In the United States, the NIST guide to security plans gives the *information owner* the rules of use and the decision on who has access, and says in a note that this responsibility **stays with them when the information is shared** with another organisation [@nist2006, p. 5-6]. Sending the file does not send the duty along with it.

## The owner owes the custodian a keeping order
Many cards say what the custodian owes the owner and say nothing about the reverse. The DNIT rule is an exception: it is for the owner to **communicate** the security requirements to all custodians [@dnit2021, art. 17]. Without that communication, the custodian guesses.

::: exemplo The keeping order for the appointments, in half a page
**What it is.** The appointments of every clinic, since 2015.

**If it vanishes.** The clinics go back to paper the same day. After two days, patients travel for nothing.

**How much can be lost.** At most the last four hours.

**How soon it must be back.** By 7 am the next day.

**Who may not see it.** Nobody outside operations and the two teams that use the rate. The name of the specialty already reveals something about health.

**What counts as an acceptable copy.** One outside the building, with a restore test every four weeks. The owner accepts one hour of downtime on Sundays for the test.

**When to erase it.** The period is being checked with the legal team. Until they answer, nothing is erased.

**Signed by** Íris, on 4 January 2027. Valid until the next review, in July.
:::

The sixth line shows the price of the demand. Íris asked for a test and **gave up the hour** that it costs. At King's College, the IT department asked for that window, and the institution refused without understanding what it was refusing [@pa2017, p. 13].

## The way back up: what the custodian has to say
The order goes down. Something has to come up. Caio knows things that Íris has no way of knowing, and the card should oblige him to tell. Begin with four warnings.

- **"I am not managing it."** The four-hour tolerance has not been met since such a day, for such a reason.
- **"I left something out."** This field or this folder has no copy. I need you to accept that or give me the resources.
- **"This looks wrong."** There are 300 appointments booked for 1900.
- **"This is being used in a new way."** Someone downloads the whole table every night.

The second warning is the acceptance of a risk, with an owner and a date, which is the subject of [aula:alcada]. The third and the fourth are not Caio's decisions. They are observations that only he can make.

## When the roles disagree, the decision changes question
The card shares out the questions and does not prevent the answers from colliding. The three possible collisions have different ways out.

**Purpose against means.** Íris approves a researcher's use of the appointments. Caio answers that he cannot protect the output with what he has. Caio has not vetoed the use. He has stated the price. Íris chooses between paying, cutting the request down or accepting the risk in writing, if it is within her authority. What must not happen is Caio complying in silence, or Íris calling a limit unwillingness.

**Purpose against promise.** Íris orders a use to stop the same day. Lúcia had promised thirty days' notice. If a person is being harmed right now, the purpose wins, and Lúcia explains the broken promise. If not, the notice is honoured. The question "is anyone being harmed right now?" has to be on the card, because on the day nobody remembers to ask it.

**Means against promise.** Caio wants to stop the system on Saturday to test the restore. Lúcia promised the Saturday file. Neither is in charge of the other, and the question goes up to Íris in another form: what is a Saturday's delay worth against knowing that the copy works?

In all three cases, the discussion improves when it stops being "who is in charge" and becomes a question that has an owner. If even that does not settle it, the way forward is in [aula:escalar2].

## Changing a meaning is a small building job, with steps in order
Bruno's five-minute change, done properly, has seven steps and three roles.

1. **Íris** writes the two definitions, with an example of each and a borderline case: "gave notice at 8 am for the 8.30 am appointment".
2. **Lúcia** lists who uses the number today, including the spreadsheets she only knows by hearsay.
3. **Caio** works out the last twelve months under both rules, the old and the new.
4. **Íris** looks at the difference before authorising it. If the rate falls from 20% to 12% and someone could take that for an improvement, the notice has to say that nothing improved.
5. **Lúcia** sets the date, publishes the two versions side by side for a month and tells those who use them.
6. **Caio** changes the rule and keeps the previous one, with its start and end dates.
7. **Lúcia** retires the old version and asks the two teams what broke.

Step 4 is the one most often skipped. A number that changes by definition and is read as a result brings praise or punishment to people who did nothing. The dispute between two definitions that already live side by side has its own lesson, [aula:conflitonumero].

## Disposal takes four pairs of hands
The line that was missing from the card deserves the full text, because it brings all the roles together.

**Who decides.** The owner, because only she can say whether the data is still needed. The LGPD orders personal data to be erased once processing ends and allows it to be kept in some cases, among them to meet a legal obligation [@lgpd, art. 16].

**Who checks.** The legal team. For patient records, Brazil's Law 13,787 of 2018 sets a minimum of 20 years after the last entry [@lei13787, art. 6]. Are the appointments part of the patient record? The Federal Council of Medicine lists what the record must contain: identification, clinical history, tests, progress, procedures [@cfm2002, art. 5]. The appointment time is not written on the list, and the appointments may be evidence of care. That is a question for a qualified person, and not for this lesson.

**Who carries it out.** The custodian, in the copies too.

**Who proves it.** Someone who did not carry it out. The next part tells what happens when nobody sits in that fourth chair.

The Federal Council of Medicine gives a clue about how mixed these hands are in the real world. Under its resolution, keeping and handling the record falls to the treating doctor, the head of the team, the head of the clinic and the technical director [@cfm2002, art. 5]. That is four chairs with the same verb. Each organisation has to say what each one decides.

## Totals also count people
The third way out of the holiday case, releasing numbers without names, left a risk hanging: "in a neighbourhood with a single patient, the total is a person". The roles divide that risk like this.

- **Íris** decides the smallest group that may appear. It is a choice about harm, and not about technique. A threshold of 10 in a large city may be too loose for a mental health clinic in a small town.
- **Caio** applies the threshold and looks for the **subtraction** gap. If one report says "23 patients in the neighbourhood" and another, with the same filter, says "22 under the age of 70", the difference is one person aged 70 or over, in a known neighbourhood.
- **Lúcia** controls **how many cuts** go out. Each new table is one more possible subtraction.

Notice that the risk does not live in any one table. It lives in their sum. That is why the decision cannot be taken request by request, by people who do not talk to each other.

## When the custodian is a company, the card becomes a contract
Today almost all data lives on another organisation's machine. The sole paragraph of article 640 of Brazil's Civil Code gives a useful image: a keeper who has leave to hand the thing to a third party is liable if they chose badly [@codigocivil, art. 640]. The image is this lesson's, and it is the contract that rules. Four questions turn the card into clauses.

- Who in your company can open our data, and how do I find out?
- What else do you use what we store for? Improving your product is a **purpose**, and purpose is ours.
- Whom do you hire to do your part? I want to know before it changes.
- When we leave, what proof do I receive that you erased it?

The third question looks excessive until it is read beside the broker's case, in the next part. Clauses have their own lesson, [aula:clausulas].

## The card needs four measures, or it becomes a picture on the wall
The review quoted at the start noted that a lot is written about defining and little about monitoring. Four small measures cover what is missing, and none of them serves to judge people.

1. **Right address first time.** Out of every ten requests, how many reached the person who answers without passing through anyone else? It measures how clear the card is, and not how hard Íris works.
2. **Age of the last restore test.** In days, for each critical dataset. An empty field counts as the worst value.
3. **Custodian's warnings in the quarter.** No warnings in three months is suspicious. Either there is no problem at all, or there is one and nobody told.
4. **Requests with no role.** How many fell outside the three questions. Each one is a missing line.

Be careful with the first. If it becomes a target, people stop recording the requests that went astray, and the number improves by itself. The mechanism is in [aula:goodhart]. Use the four as the agenda for a half-hour conversation every three months, with the list of cases beside it.

## One person with two roles writes two answers
In the small clinic, Íris is also the product owner, and sometimes the person who looks after the computer comes in once a week. The first pass accepted the combination on one condition: knowing in which role you are speaking. One way of meeting it is to answer in two lines, each with its own verb. "As owner, I **authorise** the use by the rota team. As product owner, I **promise** 7 am on working days."

Writing them separately reveals conflicts that the voice hides. If the second line pushes the first, "I authorise it because I have already promised it", the order has been reversed. The combinations that do harm, and what each rule forbids, are in [aula:donosdados3].

# quebre
## A recent graduate decided what to show Facebook
Request 1 at the chain of clinics, using the appointments in adverts, looks invented for a lesson. An American online therapy company, BetterHelp, was accused by the Federal Trade Commission of doing something much bigger.

According to the complaint, the company asked visitors to fill in a questionnaire about sadness, medication and thoughts of death, and promised that it would stay between the person and the therapist. Between 2017 and 2018, it sent Facebook lists with more than 7 million email addresses, and more than 4 million were matched to accounts on the social network [@ftc2023, §§ 21-27 and 52].

The passage that matters to this lesson is in paragraph 16. In 2017, the company handed most of the decisions about advertising on Facebook to someone in a **junior** marketing analyst post, a recent graduate with no experience in the field and little training in protecting health data. They had carte blanche to choose which information to send [@ftc2023, § 16].

Look at the case through the three questions. The **purpose** changed, from treating to advertising, and nobody appears in the account with the function of saying yes or no to that. The **means** existed and was well used from a technical point of view: the emails went out scrambled by a *hash* function, and the complaint explains that this protected nobody from the recipient, who knew how to rebuild the link [@ftc2023, § 49]. The **promise** to visitors said the opposite of what was being done.

The temptation is to blame the junior person. The document points elsewhere: they sat in a chair the company had left empty. In 2023, the Commission approved a settlement with a payment of 7.8 million dollars and a ban on sharing health data for advertising [@ftcordem2023].

::: limite How to read a complaint
The text comes from the authority that made the accusation, and the company settled without admitting or denying the allegations [@ftcordem2023]. It shows what the Commission says it found. It does not carry the version of the person who did the work, who would have the most to tell about how the role worked from the inside.
:::

## King's College: keeping half of it was a decision, and the owner did not know
On 17 October 2016, a part of King's College London's main storage system failed. Replacing the part brought the whole system down, and some of the data was lost. The university hired PA Consulting, which held about 30 interviews and read the documents [@pa2017, p. 2 and 4].

The report has a line that would suit the opening of any course on governance. For lack of space on tape, some shared folders were **never** copied outside the main equipment. It was a conscious decision, with no written rationale, and it was **not communicated to the data owners** [@pa2017, p. 10].

Go over the path again with the roles.

| What happened | Whose decision it was | What was missing |
|---|---|---|
| Leaving folders with no independent copy | The owner's: it means accepting a loss | The warning "I left something out" |
| Users kept research and budgets in a shared folder | The product's: to say where each thing goes | Guidance on where to store things |
| Tape copies failed and the daily report said they had *completed* | The custodian's | The difference between "it finished" and "it worked" |
| A full recovery test was asked for and refused | The owner's: to give up the hour of downtime | Explaining what the refusal meant |

The sources for each row are on pages 6, 10, 11, 13 and 14 of the report [@pa2017]. The second column is this lesson's reading.

The case spoils two comfortable stories. The first puts the blame on the technical team. It did make mistakes, and the report says so plainly. It also asked for the test window and was told no. The second story says that "governance" would have prevented everything. The university **had** a data governance strategy and policies. The report notes that they were not linked to the IT services that should have fulfilled them [@pa2017, p. 11]. A role written in one place and a disk bought in another do not meet by themselves.

## GitLab: several ways of copying and nobody in charge of testing
On 31 January 2017, an accidental deletion wiped the main database of GitLab.com. When the team went looking for the copies, the storage where they should have been **was empty**. The copying program was using an old version and failing. The failure alerts went out by email and were rejected by the server that received them. About six hours of changes were lost, with an estimated effect on 5,000 projects, 5,000 comments and 700 new accounts [@gitlab2017].

The company published its analysis with a series of whys. Why was the backup procedure not tested regularly? Because it had no owner, and so nobody was responsible for testing it [@gitlab2017].

The difference from King's College is instructive. There, the role existed and decided in silence. Here, the role **did not exist** for that question: there were specialists, tools and several ways of copying, and one person was missing, with the sentence "I prove that it comes back". The case also appears in [aula:replica], from the technical side.

## Morgan Stanley: the removals firm received the decision to erase
In 2016, the broker Morgan Stanley Smith Barney closed two data centres. It hired a **removals** firm to take away about 4,900 pieces of equipment and get rid of the data. The removals firm had no experience of this, relied on a specialist partner, stopped working with it and began to sell the disks to another firm without erasing them [@sec2022, p. 2-4].

The United States Securities and Exchange Commission described the rest. Documents arrived bearing the name "certificate", and they were receipts for something else. Nobody read them. The discovery came almost a year later, from a consultant in Oklahoma who bought disks in an online auction, found client data and wrote to say so. The broker notified about 15 million clients and paid a penalty of 35 million dollars, without admitting or denying the findings [@sec2022, p. 4-5 and 10].

```svg alt="Four chairs of disposal in a row: decides, checks, does it and proves; the fourth is empty, with a dashed outline" legenda="Read from left to right. In the broker's case, the first three chairs had someone in them. The fourth was empty."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><circle cx="52" cy="52" r="16" fill="#c084fc"/><path d="M30 108v-14a22 22 0 0 1 44 0v14z" fill="#c084fc"/><path d="M22 74V160M82 118V160M22 116H82" stroke="#c084fc" stroke-width="5" fill="none" stroke-linecap="round"/><text x="52" y="190" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">decides</text><text x="52" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">owner</text><path d="M90 138L113 138" stroke="#94a3b8" stroke-width="2.5"/><path d="M113 138L103.3 132.7L103.3 143.3z" fill="#94a3b8"/><circle cx="151" cy="52" r="16" fill="#6aaeff"/><path d="M129 108v-14a22 22 0 0 1 44 0v14z" fill="#6aaeff"/><path d="M121 74V160M181 118V160M121 116H181" stroke="#6aaeff" stroke-width="5" fill="none" stroke-linecap="round"/><text x="151" y="190" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">checks</text><text x="151" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">legal</text><path d="M189 138L212 138" stroke="#94a3b8" stroke-width="2.5"/><path d="M212 138L202.3 132.7L202.3 143.3z" fill="#94a3b8"/><circle cx="250" cy="52" r="16" fill="#facc15"/><path d="M228 108v-14a22 22 0 0 1 44 0v14z" fill="#facc15"/><path d="M220 74V160M280 118V160M220 116H280" stroke="#facc15" stroke-width="5" fill="none" stroke-linecap="round"/><text x="250" y="190" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">does it</text><text x="250" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">custodian</text><path d="M288 138L311 138" stroke="#94a3b8" stroke-width="2.5"/><path d="M311 138L301.3 132.7L301.3 143.3z" fill="#94a3b8"/><path d="M319 74V160M379 118V160M319 116H379" stroke="#fb8b8b" stroke-width="5" fill="none" stroke-linecap="round" stroke-dasharray="4 9"/><text x="349" y="190" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">proves</text><text x="349" y="212" font-size="15" text-anchor="middle" fill="#a9b7c6">nobody</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M90 138H320"/></circle></svg>
```

Here the failure lies in disposal's **fourth pair of hands**. There was someone to decide, a contract and someone to carry it out. Nobody was there to prove it. The checking role was filled by the interested party, who sent its word by email.

## In Brazil, the Supreme Court dealt with a request made to the keeper
Serpro is the federal government's public data-processing company. In 2022, Brazil's Supreme Court judged two cases together. One of them concerned the sharing of **driving licence** data between Serpro and Abin, the intelligence agency [@stf2022, headnote, item 1].

Read the arrangement in this lesson's words. People who took out a licence handed over their data in order to drive. The request reaches whoever has the machine, and the machine is able to meet it. The question that is missing is the one about purpose: are driving and being the subject of intelligence analysis compatible purposes?

The court did not forbid sharing between public bodies. It set conditions. Legitimate, specific and explicit purposes must be chosen, their compatibility with the purpose stated to the person must be checked, and what is passed on must be limited to the minimum necessary. For intelligence activities, it required a formal procedure, with reasons given **beforehand**, and an electronic record of access, so that anyone who abuses it can be held to account [@stf2022, items 1 and 4].

Compare it with the repaired form in the first pass. The field "kind of decision" comes first, approval belongs to whoever answers for the purpose, and the reason is written down. The access record is the evidence the custodian keeps.

The decision was by majority, with partly dissenting votes, and the judgment covers public bodies. Our chain of clinics is fictional and private. What carries over is the order of the questions. Who should decide for the whole government, and with how much independence, is the other half of the same judgment, and it is in [aula:federar].

## A clear role also produces delay
These cases might suggest that more roles bring more safety. The research with Australian custodians shows the price. One person said that data from a state department sometimes took more than two years to arrive [@varhol2025]. In Rachel Canaway and colleagues' survey of primary care data, also in Australia, building trust between citizens, clinicians, custodians and researchers appears as a condition for use, beside barriers to access [@canaway2022].

Data that does not circulate also does harm, and the victim does not complain, because they do not know that there was an unanswered question about them. An honest card measures both sides: improper uses that went through and good uses that waited.

There is also a defect that clarity creates. When everyone knows exactly where their role ends, the sentence "that is not mine" becomes more common. The custodian sees the error, concludes that meaning belongs to the owner and carries on. That is why the four warnings in the previous part are **duties**, and not favours.

## Those who clean the data know more than the role lets them say
Jean-Christophe Plantin worked for six months, in 2014, in the team that prepares data at a large social science archive in the United States, and held 15 interviews. The people there know each dataset from the inside and, over time, notice flaws in the study itself. The manual tells them not to get carried away: the job is to make the data available, and not to criticise whoever produced it [@plantin2018, p. 2 and 9-10]. The archive keeps a long record of what was repaired. What goes out is a note a few sentences long. Management considered publishing the whole record and gave up, for fear of the questions that would follow [@plantin2018, p. 12-14].

This is the boundary of a role working too well. The custodian gives no opinion on the content, the split stays clean, and those who use the data lose the warning that only the custodian could give. The work vanishes from the final product, and the person vanishes with it.

For the chain of clinics, the lesson fits into one field on the card: **what Caio noticed**. He does not decide the meaning. He signs the observation, with his name, and whoever uses the data reads it.

## The patient who does not come is not in any role
Go back to Íris's decision. "Did not come" and "late notice" are labels on people. At the cardiology clinic examined in the São Paulo study, the reasons most often given by people who missed appointments were lack of transport, 29.0%, forgetting, 23.5%, and lack of money, 16.3% [@bittar2016, p. 23]. At the oncology clinic in Ribeirão Preto, 370 of 3,137 first appointments did not take place, 11.8% [@mazza2019, p. 27].

A chain that uses the count to refuse a new appointment to someone who "missed two" punishes people who did not have the bus fare. None of the three roles does wrong by letting this through: the use was approved, the storage is in order, the delivery went out on time. The design has no chair for the question. Two corrections are possible. Put on the owner's sheet the duty to answer **who could be harmed by this use**. And listen, before deciding, to someone who represents patients; in a Brazilian public service, the local health council is the route.

::: debate Whose duty is it?
**One side.** The owner owes loyalty to the patient, and the post has to say so in full. This is the tradition of stewardship as a relationship of trust [@rosenbaum2010].

**The other side.** Íris is judged by the board, which wants full lists. Declaring loyalty to the patient without changing who judges her produces comfort, and not protection. This is Khan and Pozen's worry about the fiduciary model, brought inside a company [@khan2019]. Taking the criticism this far is the lesson's own step.

**What settles it.** Look for the last profitable request that the owner refused because of the patient. If there has never been one, the second side describes your organisation better.
:::

## What nobody has shown about the three roles
We looked for a study comparing organisations with and without this three-way split, measuring data loss, improper use or response time. We did not find one in this search. What exists is of another kind: proposed frameworks, case studies, interviews with people who hold the role and disaster investigations.

Investigations have a bias of their own. They look back from a failure and find the role that was missing. Organisations where the role was also missing, and nothing happened, get no report. The cases in this part prove that failure **can** come from there. They do not say how often it does.

# agora
## Exercises, from the question to the card
::: exercicio 1. Purpose, means or promise
Classify each one and say who answers: (a) also keeping the appointments on paper; (b) showing reception how many times the person has missed one; (c) replacing "clinic 3" with "Centre branch" in the report; (d) no longer copying the photos of documents, to save space.
:::
::: solucao
(a) Means, Caio. If the paper is in plain view at reception, who sees it changes, and the question becomes one of purpose.

(b) Purpose, Íris. The number exists, and the use is new: reception starts to treat the person on the basis of it. Lúcia comes in later.

(c) Promise, Lúcia. The meaning is the same, and readers need notice. If someone matches tables on the old name, something breaks.

(d) It looks like means and it is purpose. Saving space is technique. Accepting that the photos may be lost is for the owner. This was the question nobody asked at King's College.
:::

::: exercicio 2. The rate that improved by itself
March is the month in the miniature: under the rota's rule, 40 absences in 200 appointments. In April, already under Bruno's rule, there were 26 in 200, and another 18 people gave notice on the day. The board wants to reward the clinics for the fall. What do you show?
:::
::: solucao
Under the old rule, April had $26 + 18 = 44$ absences, 22%, against 20% in March. Under the new rule, March had 24, 12%, against 13% in April. **Under both rules the rate went up.** The "fall" from 20% to 13% compares different rules. The error in the process is at step 4 of the change: nobody worked out the old months under the new rule before publishing.
:::

::: exercicio 3. How many keys
The form accepts the signature of any of the 8 people with access, and each one approves 3% of improper requests by mistake. (a) What is the chance that an improper request goes through, if the person asking insists? (b) The director proposes requiring **any two** signatures out of the 8. Does that solve it?
:::
::: solucao
(a) $1 - 0.97^8 \approx 21.6\%$.

(b) The request goes through if at least two of the eight make a mistake. The chance that none does is $0.97^8 \approx 78.4\%$, and that exactly one does is $8 \times 0.03 \times 0.97^7 \approx 19.4\%$. That leaves about 2.2%. The error becomes almost ten times smaller. The design is still wrong: the eight people have the key, and none of them answers for the purpose. Besides, independence is fragile, because the second person sees the first one's signature. One signature from someone who answers for the question is worth more than two from people who do not.
:::

::: exercicio 4. How often to test
Íris accepts at most a 5% chance that the copy is no use on the day of an accident. The copy fails in silence twice a year on average. How many weeks can Caio leave between tests? Use the approximation $\lambda T/2$ and check it with the exact formula.
:::
::: solucao
$\lambda = 2/52$ a week. The approximation requires $\lambda T/2 \le 0.05$, or $T \le 0.1 \times 52/2 = 2.6$ weeks. In the exact formula, with $T = 2.6$, $\lambda T = 0.1$ and the chance is $1 - (1-e^{-0.1})/0.1 \approx 4.8\%$. Caio proposes a test every two weeks. If that does not fit, he goes back to Íris with the price, and **she** decides between paying or accepting more risk. Lowering the requirement on his own would be the King's College decision all over again.
:::

::: exercicio 5. Prove it
Show that, if every kind of question has **exactly one** role, no request goes unanswered and none receives two answers to the same question. Show too, with an example, that this does not guarantee that the request is met.
:::
::: solucao
Let $D$ be the rule that takes each kind of question to a role. Since $D$ is a function, defined for every kind and with a single value for each, every question opened by a request has one role, and only one. A request opens a set of questions, and its answer is the collection of the answers. There is no gap and no dispute.

This does not guarantee that it is met. The function says who answers, and not that the person is there, that they know, or that they say yes. With Íris on holiday and no deputy, $D$ is still perfect and the request still stands still. Nor does it guarantee **coherence**: Íris may approve a use that Caio cannot protect. The proof covers the list of roles. Whether it works depends on the rest of the card.
:::

::: exercicio 6. The fourth copy or the test
Caio has money for one thing only: a fourth copy, the same as the three that exist, or a person from another team who tests the restore and reduces the common cause from 2% to 0.5%. Each copy on its own fails with 10%. What should he take to Íris?
:::
::: solucao
Today: $0.02 + 0.98 \times 0.1^3 \approx 2.1\%$. With the fourth copy: $0.02 + 0.98 \times 0.1^4 \approx 2.0\%$. With the test: $0.005 + 0.995 \times 0.1^3 \approx 0.6\%$. The test cuts the chance more than threefold, and the copy hardly at all. Caio can choose on his own, because it is means. He takes Íris one sentence: "the chance of losing everything falls from 2 in 100 to 6 in 1,000, and I need one hour of downtime a month". It is the hour of downtime that needs her yes.
:::

## A qualifying case: the laboratory that asked for "only a copy"
A laboratory that works with the chain wants to study delays in tests. It asks for "only a copy of the 2025 appointments, without the names". The facts arrive like this, and not all of them agree.

1. The board has already announced the partnership at a party.
2. Caio says that the copy takes an hour and that removing the names is straightforward.
3. The table without names still has date of birth, neighbourhood, clinic and time.
4. The laboratory says it cannot study delays without the exact time.
5. Lúcia remembers that there is a weekly file with totals per clinic, already delivered to two teams.
6. Íris is the owner of the appointments. Her department's budget receives 10% of the contract with the laboratory.
7. The contract says that the laboratory may use the data "to improve its services".
8. Last year the chain hired a data protection officer who works four hours a week.

**Question.** Say who decides what, in what order, and write the reply to the laboratory. Defend your position before a panel that includes a health researcher and a lawyer.

::: solucao A defensible answer, and where the panel presses
**Separate the questions.** The request changes the purpose (another organisation's research), the means (a copy outside the house) and creates a promise (there will be a request in 2026). Fact 7 hides a **second purpose**: improving the laboratory's services is not studying delays.

**Íris's conflict.** By fact 6, the owner gains from a yes. The criterion from the first part applies here: when the person who knows also gains, somebody else checks. Íris writes the opinion and **does not sign alone**. The clinical director may sign, with the data protection officer consulted and the conflict declared. If that director is the one who announced the partnership at the party, the panel will notice. One way out is to ask for an opinion from someone outside the contract.

**The data.** Removing names does not solve it. Date of birth, neighbourhood and time point to few people. There is a middle way: age in bands, the day of the week and the length of the delay instead of the exact time, and small clinics grouped together. This deals with fact 4: the laboratory needs the **delay**, and not necessarily the booked time.

**The path.** First, offer the file of totals in fact 5, which already exists. If it does not serve, allow the laboratory to run the analysis inside the chain and take away only the result. Only after that, a reduced copy, with a time limit, a ban on any other use and proof of disposal.

**The reply.** "We want this study to happen. To begin now, here is the weekly file. For delay per appointment, we propose that the analysis runs here, with one of your people. The present contract allows a use that we have not discussed with patients, and we need to change clause 7 before any copy. We will answer within ten working days. The decision belongs to the clinical director, with an opinion from operations and from the data protection officer."

**What sinks an answer.** Approving because there are no names. Refusing everything without offering a path. Missing fact 6. Handing the decision to the data protection officer, who advises and has four hours a week. Leaving Caio as the one who "granted" it.

**Another defensible position.** Refuse any release of data in this round, because of the announcement and the badly written contract, and start again with a clean request. It costs months and protects trust. The panel will ask who the patients are who are harmed by delays that nobody studied. You need to have an answer.

**Marking criteria.** Found the two purposes (2 points). Dealt with Íris's conflict (2). Saw that removing names does not protect on its own (2). Offered a path in order (2). Wrote a reply the laboratory understands (1). Said what the choice costs, and whom (1).
:::

## A research project that fits into one semester
**Question.** In an organisation, are requests about data that change the purpose recognised as such by whoever receives them?

**Method.** Gather 120 real requests, with no personal data, from three departments. Two trained people classify each one into purpose, means and promise, without talking. Measure the agreement between them before going on. Then compare it with the path the request actually took: who answered, in how many days, with what justification.

**Main measure.** Among the requests that changed the purpose, the fraction answered by someone without that authority, with its confidence interval.

**Threats.** A request made in the corridor leaves no record, and the true fraction should be higher. The three departments are the ones that agreed to take part. People who know they are being studied answer with more care: use old requests.

**What would change the lesson.** If the fraction is close to zero with no card at all, the roles already exist in practice, as Parmiggiani and Amagyei suggest [@parmiggiani2025], and writing the card is a record, and not a repair.

# lembrar
## What is firm and what is a choice
**Firm.** That keeping does not authorise using has support in law and in rules, in fields that did not copy each other [@codigocivil, art. 640; @lgpd, art. 39; @dnit2021, art. 17]. That the same title carries opposite authorities is documented within a single country [@varhol2025, appendix 1]. The sums in this lesson are theorems, and hold within their assumptions.

**Observed in cases.** That the lack of a role for one precise question leads to loss or improper use appeared in four investigations. They are cases chosen because they went wrong.

**The lesson's choice.** Dividing into purpose, means and promise. There are other divisions: by subject, by system, by department. This one was chosen because it can be applied to a request without knowing the organisation chart.

## Three debates that continue
**Should the person who decides the purpose be the one who knows the data best?** Jensen and Meckling answer that the decision tends to go to the knowledge, with control over interest [@jensen1995]. The stewardship tradition answers that duty weighs more than knowledge [@rosenbaum2010]. With health data, the second answer is stronger, because the harm falls on people who are not in the room. With fridge temperature data, the first will do.

**Should the role come before or after the practice?** A card written one January afternoon will get the boundary of some request wrong. A card that only describes what is done repeats the usual vices. This lesson's middle way is to write early, count the requests that did not fit and correct within three months.

**Does the custodian have to be a person?** Much of the work of keeping is already done by programs that apply access rules, copy and erase. The program applies what someone decided and does not send the warning "this looks wrong" about something nobody foresaw. Verhulst includes preparing data for artificial intelligence among the principles of those who look after it [@verhulst2025, p. 7]. Who answers when the automatic rule goes wrong is a question about roles, and not about tools.

## Open questions
::: aberto How much does the split cost in a small organisation?
**Question.** From what size do the three roles improve the answer more than they delay it? **Method.** Adopt the card at different times, by lot, in clinics or schools of the same chain. **Data.** Response time, improper requests approved, the custodian's warnings. **Threat.** The units talk, and the card leaks from one to another.
:::
::: aberto Does the custodian's warning go up?
**Question.** How many of the storage failures known to the technical team reach whoever answers for the data? **Method.** Compare the technical log of failures with the minutes and emails of the owning department, over a year. **Data.** Pairs of failure and warning, with the delay between them. **Threat.** An organisation that opens its log for research is already better organised than average.
:::
::: aberto Implementing and monitoring
Alhassan and colleagues' review noted the lack of accounts of implementing and monitoring governance [@alhassan2016]. It dates from 2016. Repeating the same count with later papers is a feasible master's project, and the result may be that the gap is still there or that it has moved.
:::

## For Monday morning
1. Choose **one** dataset that would hurt to lose. Only one.
2. Write three lines: who decides the purpose, who decides the means, who decides the promise.
3. Show a real request to each of the three people, separately, and ask: "is this yours?". Where two say yes, or none does, the boundary is wrong.
4. Ask whoever stores it for the date of the **last restore test**, and not of the last copy. If there is no date, set one.
5. Ask whoever stores it: "what has no copy and I do not know about it?".
6. Give each role a deputy, with one sentence setting the limit.
7. Set a date three months ahead to reread the card with the requests that did not fit.

**When not to use it.** One department's own spreadsheet, with no personal data, that can be rebuilt in an hour does not need three names. The card costs attention, and attention spent there is missing from the patients' appointments.

**What would make this lesson change its mind.** A comparative study showing that a single person, well chosen and with time set aside, protects as well as three roles and answers faster. The split exists to correct missing knowledge and conflict of interest. If one person could gather the knowledge and another could check the interest, perhaps two roles would do.
