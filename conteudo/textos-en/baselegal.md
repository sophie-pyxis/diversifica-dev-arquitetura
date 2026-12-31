# ideia
## Permission lives in the pair, and a line in the register has five parts
In the first pass, Nair asked "what for?" and never "which data?". There is a formal reason for that swap. The law requires all processing to rest on one of the conditions in article 7, or in article 11 when the data is sensitive [@lgpd]. And processing is an **operation with a purpose**. The address, on its own, is neither allowed nor forbidden. What is missing is what will be done with it.

::: definicao A line in the register
A line is a set (data, purpose, basis, people affected, period). A use is **covered** at a given moment when there is a live line with the same data and the same purpose, the basis still holds for that person at that moment, and the principles of the law are respected. Having the line is necessary. It is not sufficient.
:::

That last sentence matters. The law itself says that doing without consent does not do away with the other obligations [@lgpd, art. 7, para. 6]. Whether the fields are the minimum, whether the screen shows too much and whether two purposes are compatible are questions for [aula:lgpd]. The subject here is different: **how to choose the basis, what it brings with it, when it dies, and how to prove it was alive**.

The period is often forgotten. A basis has a beginning and an end. The contract for the bed ends when the bed has been delivered, the guarantee has run out and the time limit for the obligations has passed. Rui's consent ended on 19 August. A register with no dates answers "may we?" and cannot answer "were we allowed to?".

## Choosing the basis means choosing a package of duties
Many people treat the basis as a legal label, filled in at the end. It decides what the system has to be able to do. The table compares the four that Varanda uses or is considering. Everything in it comes from the text of the law [@lgpd].

| What changes | Consent | Contract | Legal obligation | Legitimate interest |
|---|---|---|---|---|
| Who can end it | the person, at any time (art. 8, para. 5) | the end of the contract | the end of the legal period | an objection where the law is breached (art. 18, para. 2), or a new weighing-up |
| What has to be proved | that there was a yes, and how (art. 8, para. 2) | that the contract needs the data | which rule obliges | a concrete situation and strictly necessary data (art. 10) |
| Request for deletion | applies to data processed with consent, with exceptions (art. 18, VI) | does not arise from that item | keeping it is allowed (art. 16, I) | does not arise from that item |
| Full copy in a reusable format | yes (art. 19, para. 3) | yes (art. 19, para. 3) | not provided for there | not provided for there |
| Passing it to another controller | asks for specific consent, unless exempt (art. 7, para. 5) | as the contract requires | as the rule requires | goes into the weighing-up |
| Sensitive data | yes, specific and set apart (art. 11, I) | no such condition; there is the regular exercise of rights, including in a contract (art. 11, II, d) | yes (art. 11, II, a) | not on the list |

Read the consent column as someone about to build the system. It asks for a way out, a history, the text that was shown, a path for deletion and a notice to whoever received the data. Anyone who picks consent "because it is the safest" has ordered five features. If they do not exist, the basis chosen is the most fragile of all.

General rights, such as access and correction, hold whatever the basis. Their design is in [aula:titular].

## Some bases come from a person's will, others from a reason
The conditions on the list are not variations of the same yes. They answer in different ways the question "why is this acceptable?".

**From the person's will.** Consent turns what was forbidden into something allowed because **she** wanted it. If the will is flawed, through error, pressure or lack of information, the permission never existed. If the will changes, the permission ends. The contract lives nearby: the person wanted to buy, and the data is the means of doing what she asked for.

**From a reason that holds even without her will.** Legal obligation, protection of life and the exercise of rights in proceedings hold even if the person dislikes them. Nobody asks the customer's leave to keep the tax document.

**From a reason that has to be weighed.** Legitimate interest sits in the middle. There is a reason, and it may lose to the person's rights. Daniel Azevedo observes that almost all the conditions on the list are tied to a public interest, with two exceptions: consent and legitimate interest [@dazevedo2021]. Those are precisely the two that a sales team goes looking for.

Mixing the three kinds produces odd sentences. "The customer consented to the invoice" asks leave for something that allows no refusal. "We have a legitimate interest, because she accepted the terms" uses the will to prove a reason. When a justification mixes the families, one of the two is usually missing.

## Ten doors, and Varanda uses four
Article 7 lists ten conditions. Looking at all of them once keeps the team from living with only two.

| Condition | What it asks | At Varanda |
|---|---|---|
| I, consent | can the person truly say no, and leave later? | newsletter by email |
| II, legal or regulatory obligation | which rule, which article? | the tax document for the sale |
| III, public policy | am I the public administration? | no |
| IV, studies by a research body | am I a research body, by the law's definition? | no |
| V, contract, and steps before it at the person's request | without this data, does the contract go unfulfilled? | delivery, assembly, exchange |
| VI, regular exercise of rights in proceedings | is there, or may there be, a case in which this is a defence? | debt recovery in court |
| VII, protection of life | is there a risk to life or physical safety? | no, day to day |
| VIII, health care | is it a procedure by a health professional, service or authority? | no |
| IX, legitimate interest | which concrete situation, with what minimum, and does the person expect it? | fraud prevention, under review |
| X, credit protection | is it credit risk analysis, within its own law? | instalment sales, under review |

The right-hand column is this lesson's hypothesis for the invented shop. In a real company the decision belongs to the data protection officer, with legal.

Look at condition V. It has two requirements that vanish in conversation: the data is **necessary**, and the person is a **party** to the contract. The address of the neighbour who will take in the bed for the customer belongs to someone who signed nothing.

## Consent was once almost everything; the longer list was fought over
Why do so many teams think of consent first? Part of the reason is history. Daniel Azevedo, in a dissertation at the Federal University of Paraíba, traced the path of the law. Legitimate interest was **not** in the preliminary draft. It came in after the second public consultation, with criteria for weighing the interests of both sides [@dazevedo2021, p. 101]. He concludes that the idea is subjective and that the law's procedures, above all the proportionality test, make up for that subjectivity [@dazevedo2021].

So the current list is a settlement. On one side stood those who feared an open door. On the other, those who said that asking leave for everything would stall the economy and empty the request of meaning. Both worries are still right, and "Break it on purpose" shows the evidence for each.

Felipe Gabriades de Souza, at FGV, calls it a myth that consent ranks above the other conditions [@souza2024]. Mariana Fogli, at UFMG, goes further and argues that on digital platforms it is neither adequate nor sufficient, because people have no means of understanding what happens to the data [@fogli2023]. The two are talking about different settings. A furniture shop's newsletter is easier to grasp than a social network's advertising. Consent suits the first case well, if it is done well.

## Five neighbours that get mistaken for the legal basis
- **The privacy policy.** It informs. Informing is a duty, and it authorises nothing. "It is in the policy" answers a different question.
- **Access permission.** Téo's profile in the system says what he can open. The basis says what the company may do. The two can be connected, and [aula:rbac] shows how attributes enter the rule.
- **The contract with the partner.** A clause between Varanda and the mattress shop creates duties between the two. It creates no basis towards the customer. Each company's role is in [aula:lgpdpapeis].
- **Anonymisation.** If the data is no longer personal, the question of the basis disappears. That goes for the set that remains, not for the operation that produced it. [aula:anonimo] tests whether the way back to the person is really closed.
- **The record of operations.** Article 37 requires a record to be kept, with special attention to legitimate interest [@lgpd]. That is the evidence. Building it is the subject of [aula:lgpdregistro]. This lesson looks after the decision each line holds.

# imagine
## The neighbour's key is right about the agreement and misleads in three ways
**Where the comparison works.** The key did not change, the person did not change, and still the use became wrong. The mistake left no mark on the lock. That is how purpose drift shows up in a system: no break-in, no stolen password, an authorised user doing something else.

**Where it misleads.** First, the key comes back. You ask, and it returns to your drawer. An address copied to a partner is still there after you ask. Second, you chose the neighbour, and you meet on the landing. Varanda's customer did not choose the mattress shop and may not even know its name. Third, watering plants is an agreement between two people of similar strength. Between a person in a hurry and a form with one large button, the strengths differ.

**What it hides.** Some entries to the house do not depend on any agreement. Firefighters break the door down if there is a fire. The gas engineer comes in because a rule requires the inspection. The comparison suggests that a yes settles everything, and the law has nine conditions that do not ask for one.

**A test for your own comparison.** Swap the key for a photograph of the key. If the argument still stands, it is about trust. If it falls, it was about an object you can hand back, and data cannot be handed back.

# preveja
## Five guesses about the yes, and what was measured
The prediction in the first pass asked whether a discount would release the use. The five below are relatives of that guess. Write down your own bet before each answer.

**"If people trade data for money, we know what privacy is worth to them."** Alessandro Acquisti, Leslie John and George Loewenstein offered real gift cards to women leaving two shops in a shopping centre near Pittsburgh. One card was worth 10 dollars and was anonymous. The other was worth 12, and purchases were tied to the person's name. Those given the anonymous card first kept it in 52.1% of cases. Of those given the identified card first, only 9.7% swapped it for the anonymous one [@acquisti2013, p. 264]. The choice was the same: two dollars against a name. What changed was the **starting point**. The figure a person accepts describes the question as much as it describes the person. It is a three-day experiment in a single place, and the effect is large.

**"More control leaves people better protected."** Laura Brandimarte, with Acquisti and Loewenstein, tested the opposite. When people felt more control over the release of their own data, they became more willing to reveal sensitive information, to the point where they could end up more exposed [@brandimarte2012]. A screen full of switches can give a feeling of control without giving protection.

**"Whoever clicked accept has read it."** Jonathan Obar and Anne Oeldorf-Hirsch invented a social network and invited 543 people to sign up. The policy called for close to half an hour of reading. Of the participants, 74% skipped the text by the quick route. Those who opened it spent, on average, 73 seconds there. And 98% missed the trap clauses, such as the one that handed over a first-born child as payment [@obar2018]. A click proves that there was a click.

**"The system stored what the person chose."** Célestin Matte, Nataliia Bielova and Cristiana Santos looked at what cookie banners recorded **behind** the screen. On 1,426 sites using a common consent standard, 141 recorded a yes before the person had chosen, and 27 recorded a yes after the person had refused. In the 560 they tested in depth, 54% had at least one suspected violation [@matte2020, p. 1]. The word "suspected" is the authors'. The lesson for the gatekeeper: between the screen and the register there is a program, and it makes mistakes too.

**"Legitimate interest means something good for the person."** Lin Kyi and colleagues asked 400 users whose interests these would be. The commonest answer was the right one, the company offering the service, with 367 ticks. But 64 people ticked that the interest would be **their own** [@kyi2023, p. 9]. What changed acceptance of a use the most was who benefits from it. Security and fighting fraud bothered people less. Personalised advertising bothered them more [@kyi2023, p. 9 and 10].

## The thread that joins the five
In all of them, somebody took a **gesture** for a **will**: the accepted price, the feeling of control, the click, the stored field, the word on the screen. Brazilian law seems to share the suspicion. It puts the burden of proof on whoever collects, voids generic authorisation and lets people leave at any time [@lgpd, art. 8, paras 2, 4 and 5]. Those are three defences against a gesture that does not say everything.

# rodar
## The gatekeeper needs two clocks
Sílvio fixed the rule: each person's latest statement counts. One detail is missing, and it turns up with the first request made outside the system. Rui wrote a **letter**. It is dated 19 August. The shop typed it in only on the 24th. On the 21st, a newsletter went out. Was that wrong?

There are two questions, and each needs its own answer. What **was true** on the 21st? Rui had already left. What did the shop **know** on the 21st? It still had the yes. A single date field cannot answer both. The register has to keep when the person said it and when the shop learned it. The program below asks both questions for three dates. People and dates are invented.

```sql rodar
CREATE TABLE statement (
  person TEXT, purpose TEXT, answer TEXT,
  said DATE, learned DATE);
INSERT INTO statement VALUES
 ('Bia','newsletter','yes','2025-02-10','2025-02-10'),
 ('Rui','newsletter','yes','2025-03-01','2025-03-01'),
 ('Rui','newsletter','no','2026-08-19','2026-08-24'),
 ('Noa','newsletter','yes','2024-06-02','2024-06-02'),
 ('Noa','newsletter','no','2026-01-15','2026-01-15'),
 ('Noa','newsletter','yes','2026-09-05','2026-09-05');

CREATE TABLE sending (day DATE);
INSERT INTO sending VALUES
 ('2026-08-21'), ('2026-08-25'), ('2026-12-19');

SELECT e.day, m.person,
  arg_max(answer, said) FILTER (learned <= e.day)
    AS shop_knew,
  arg_max(answer, said) AS was_true
FROM sending e JOIN statement m ON m.said <= e.day
GROUP BY ALL ORDER BY e.day, m.person;
```

Read Rui's row for 21 August. The shop knew "yes" and the truth was "no". On the 25th the two columns agree. The gap lasts five days and has a name: the **withdrawal delay**. Nobody acted in bad faith, and Rui got a message after asking to leave.

The law speaks of a free and accessible procedure, at any time [@lgpd, art. 8, para. 5]. It does not say how many hours the register may take. This lesson's reading is that the delay should be measured, published inside the organisation and reduced, and that a letter may not be worth less than a button. Researchers who formalise consent draw a similar distinction, between withdrawing for the future and withdrawing with effect on what was already collected [@robol2022, p. 4]. The Brazilian law ratifies processing carried out before the withdrawal, as long as there is no request for deletion [@lgpd, art. 8, para. 5].

```svg alt="Timeline for August: Rui writes on the 19th, a sending goes out on the 21st and the shop records the letter on the 24th. The stretch from 19 to 24 is in red" legenda="On top, what was true. Below, what the shop knew. The red stretch is the delay. The dot is the letter travelling. The sending on the 21st fell inside it."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="106" y="30" font-size="16" fill="#a9b7c6" text-anchor="middle">19</text><text x="182" y="30" font-size="16" fill="#a9b7c6" text-anchor="middle">21</text><text x="296" y="30" font-size="16" fill="#a9b7c6" text-anchor="middle">24</text><rect x="106" y="44" width="190" height="150" fill="#3a1c22"/><text x="20" y="62" font-size="15" fill="#e6edf3" text-anchor="start">it was true</text><text x="20" y="136" font-size="15" fill="#e6edf3" text-anchor="start">the shop knew</text><rect x="20" y="72" width="86" height="34" rx="4" fill="#34d399"/><text x="63.0" y="95" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">yes</text><rect x="106" y="72" width="278" height="34" rx="4" fill="#fb8b8b"/><text x="245.0" y="95" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">no</text><rect x="20" y="146" width="276" height="34" rx="4" fill="#34d399"/><text x="158.0" y="169" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">yes</text><rect x="296" y="146" width="88" height="34" rx="4" fill="#fb8b8b"/><text x="340.0" y="169" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">no</text><path d="M182 40V200" stroke="#facc15" stroke-width="4"/><text x="106" y="220" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">letter</text><text x="188" y="240" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">sending</text><text x="296" y="220" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">typed in</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" repeatCount="indefinite" path="M106 126H296"/></circle></svg>
```

## Keeping only today's state erases the evidence
A table with one column, "accepts: yes or no", looks cleaner. It loses something that does not come back.

::: teorema The current state cannot answer about the past
Suppose the system keeps, for each person, only the latest answer. Then no function of that table can say, for every possible history, whether the use on an earlier date was covered.
:::

::: demonstracao
Take two histories. In the first, the person said yes in January and never changed. In the second, they said yes in January, no in March and yes in June. After June the table is the same in both: "yes". In April the use was covered in the first and not in the second. A function receives the same input and can give only one answer. So it is wrong in one of the two.
:::

Notice what the proof uses: the person who **came back**. Noa is that person. The cheap solution is never to alter a line and always to add one. The history becomes the source, and today's state becomes a query.

The price is that the history is personal data as well. It says that Rui left, and when. Keep it with a purpose of its own, which is to prove, with a time limit and narrow access. The law allows data to be kept to comply with a legal or regulatory obligation [@lgpd, art. 16, I]. Whether proving consent fits there, and for how long, is a question for legal.

## Bia's yes covers the text Bia read
The second way out that Nair suggested to Téo hung on one phrase: "the text people agreed to". To answer, the system has to know **which** text. The shop changed its form three times, and only the third version mentions partners. The program separates who may receive each kind of message. The data are invented.

```sql rodar
CREATE TABLE wording (version INT, covers TEXT);
INSERT INTO wording VALUES
 (1,'shop news'), (2,'shop news'),
 (3,'shop news'), (3,'partner offers');

CREATE TABLE active_yes (person TEXT, version INT);
INSERT INTO active_yes VALUES
 ('Bia',1), ('Noa',3), ('Ivo',2), ('Lena',3), ('Caio',NULL);

SELECT t.covers, count(*) AS people,
  string_agg(s.person, ', ' ORDER BY s.person) AS who
FROM active_yes s JOIN wording t USING (version)
GROUP BY t.covers ORDER BY people DESC;

SELECT person AS no_evidence
FROM active_yes WHERE version IS NULL;
```

Five people show up as "yes" on any dashboard. Four may receive the shop's news. Two may receive the partner's offer. Caio may receive nothing on this basis, because nobody knows what he agreed to. If the shop sends the offer to all five, it will have been wrong with three, and it will be able to show a yes for every one of them.

Rewriting the text today does not widen yesterday's yes. The authority reasons the same way when it says that changing the premises undermines the basis that was adopted [@anpdcookies, p. 18].

## Withdrawal cuts a line, and the data may stay
Dona Alzira buys a bed and accepts the newsletter. A week later she leaves the newsletter. What happens to her email? And what if the shop also uses it to announce when the van will arrive?

::: teorema When a piece of data can leave
As far as purposes go, a person's data can be deleted exactly when no live line needs it. Withdrawing a consent removes the lines that rest on it, and only those.
:::

::: demonstracao
If some live line needs the data, deleting it blocks a use that is still covered. If none does, the purpose has ended for all of them, which is the case where processing comes to an end, and the rule becomes to delete, with the exceptions in the law. Withdrawal reaches the consent given for specific purposes. Lines with another basis do not depend on it and remain.
:::

| Use of Dona Alzira's email | Basis | After she leaves |
|---|---|---|
| newsletter | consent | stops |
| van notice | contract | continues until delivery |
| reply to an open complaint | to be assessed with legal | continues if it has a line of its own |

Two opposite failures appear here. The first deletes the whole email, and the bed arrives unannounced. The second keeps the email "because we still need it" and lets the next campaign find it. What separates them is the pair: the gatekeeper answers per **use**, and the email stays in the shop without being available for the newsletter.

```svg alt="An email joined to three uses by three threads: newsletter, van notice and complaint. A cross cuts only the newsletter thread" legenda="Each thread is a line in the register. Withdrawal cuts its own thread. The data leaves the shop only when no thread is left. The dot shows a van notice, which still gets through."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><rect x="12" y="92" width="96" height="60" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="60" y="128" font-size="18" fill="#e6edf3" text-anchor="middle" font-weight="700">email</text><rect x="226" y="14" width="162" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="307" y="39" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">newsletter</text><text x="307" y="60" font-size="15" fill="#fb8b8b" text-anchor="middle">consent</text><path d="M108 110L150 84M178 66L222 43" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4" fill="none"/><path d="M154 62l20 26M174 62l-20 26" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><rect x="226" y="92" width="162" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="307" y="117" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">van notice</text><text x="307" y="138" font-size="15" fill="#34d399" text-anchor="middle">contract</text><path d="M108 122L223 121" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M223 121L215.1 116.8L215.1 125.4z" fill="#34d399"/><rect x="226" y="170" width="162" height="58" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="307" y="195" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">complaint</text><text x="307" y="216" font-size="15" fill="#6aaeff" text-anchor="middle">under review</text><path d="M108 138L223 199" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M223 199L218.0 191.5L214.0 199.1z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M108 122L223 121"/></circle><text x="60" y="180" font-size="16" fill="#facc15" text-anchor="middle">stays</text><text x="60" y="200" font-size="16" fill="#facc15" text-anchor="middle">in the shop</text></svg>
```

## A drift made of reasonable steps
Nobody proposed selling the addresses on day one. Here is a possible story, over two years.

1. The address comes in to **deliver** the bed.
2. Someone uses it to **announce a recall** of that bed's screws.
3. Then, to **offer maintenance** for the bed.
4. Then, to **offer furniture** that goes with it.
5. Then, to **offer the partner's mattresses**.

Each step looks small next to the one before. The fifth, next to the first, is the request Nair refused. Bert-Jaap Koops, who devoted a paper to the concept, defines function creep as an **imperceptibly transformative**, and therefore contestable, change in a data-processing system's proper activity. What looks like a straight line changes its nature on the way [@koops2021].

::: teorema Being compatible does not pass along
If "compatible with" means "close enough to", purpose A may be compatible with B, and B with C, without A being compatible with C.
:::

::: demonstracao
Place the purposes on a line, with distance measuring how strange the change would seem to the person, and call compatible whatever is at most 1 away. With A at 0, B at 1 and C at 2, A and B are compatible, so are B and C, and A and C are 2 apart. With $n$ steps of size 1, you reach distance $n$ without ever failing a step.
:::

The line is a model, and nobody measures strangeness with a ruler. The practical consequence holds for any notion of closeness: **always compare with the purpose stated at collection**, and never with the most recent use. That is how the law puts it. Further processing may not be incompatible with **those** purposes, the ones that were stated [@lgpd, art. 6, I]. In the register, this asks for a column almost nobody has: *original purpose*. The factors for judging compatibility are in [aula:lgpd].

```svg alt="Five stones in a row, from delivering the bed to selling to the partner. Between neighbours there is a green mark; from the first to the last, a red arc with a cross" legenda="Follow the dot's steps: each looks short. The arc above measures the distance to the origin. Decide by looking at the arc, and not at the step."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><path d="M44 130C110 20 290 20 356 130" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M188 34l24 26M212 34l-24 26" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><ellipse cx="44" cy="150" rx="27" ry="17" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="44" y="156" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="44" y="192" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">deliver</text><path d="M77 152l5 6l10 -13" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="122" cy="150" rx="27" ry="17" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="122" y="156" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><text x="122" y="212" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">recall</text><path d="M155 152l5 6l10 -13" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="200" cy="150" rx="27" ry="17" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="200" y="156" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><text x="200" y="192" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">upkeep</text><path d="M233 152l5 6l10 -13" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="278" cy="150" rx="27" ry="17" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="278" y="156" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="278" y="212" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">furniture</text><path d="M311 152l5 6l10 -13" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="356" cy="150" rx="27" ry="17" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="356" y="156" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">5</text><text x="356" y="192" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">partner</text><text x="200" y="86" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">far from the origin</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M44 126L83 116L122 126L161 116L200 126L239 116L278 126L317 116L356 126"/></circle></svg>
```

## Two working days hold only if almost nothing needs an analysis
Nair serves four shops and answers in two days. How many requests can she take? Suppose the analyses arrive at no set time and she gets through 12 a week on average. The numbers are invented. In the most widely used queue model, the average time between request and answer is $1/(\mu - \lambda)$, with $\mu$ going out and $\lambda$ coming in. [aula:little] explains where such results come from.

| Requests per week | Average wait, in working days |
|---|---|
| 4 | 0.6 |
| 8 | 1.25 |
| 10 | 2.5 |
| 11 | 5 |

From 10 to 11 requests, the wait doubles. Hiring someone else helps. Before that comes a cheaper question: how many of those 10 **really** need an analysis? In the first pass, two of the three requests already had a line. If 6 of the 10 repeat a recorded pair, the system answers at once and Nair is left with 4. The promise of two days becomes comfortable again.

The gatekeeper is cheap when it answers alone whatever has already been decided. It becomes expensive when every question turns into a meeting. And when it becomes expensive, people learn another way to the data.

# linhas
## Six questions, in this order, before you write down the basis
Teams tend to open the list in article 7 and look for the condition that lets the project through. The order below does the opposite: it starts with what could end the conversation. It is this lesson's proposal, and not an official script.

1. **Can it be done without personal data?** If so, stop here. The problem is over, and the project got lighter.
2. **Which sentence describes the purpose?** Write "in order to…", with a verb and a result. If two people read it and imagine different uses, rewrite it.
3. **Is there sensitive data, or something that reveals it?** Then the list is the one in article 11, and legitimate interest and credit protection leave the table [@lgpd].
4. **Does a rule require it?** Find the article. "Accounts has always asked for it" is not a rule.
5. **Does the contract with this person go unfulfilled without it?** If the answer is "it would be worse", this is not the one yet.
6. **Does the person expect this use, and can they say no without losing anything?** If they expect it and the impact is small, examine legitimate interest. If the use is optional and the no is free, consent fits. If neither will do, perhaps the answer is not to do it.

The sixth question has the way out that gets forgotten most. The absence of a basis is not a hole in the form. It is an answer.

```svg alt="Ladder of six steps with the questions: no data, purpose, sensitive, rule, contract and expectation. Each step has a way out to the side" legenda="Climb from the bottom up. The first two questions can close the matter before any basis. The red band is what remains when no door fits: do not do it."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><rect x="12" y="228" width="228" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="22" y="250" font-size="15" fill="#e6edf3" text-anchor="start">1. no personal data?</text><text x="392" y="250" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">stop: solved</text><rect x="12" y="186" width="234" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="22" y="208" font-size="15" fill="#e6edf3" text-anchor="start">2. what for, in one line?</text><text x="392" y="208" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">vague: rewrite</text><rect x="12" y="144" width="240" height="34" rx="6" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="22" y="166" font-size="15" fill="#e6edf3" text-anchor="start">3. sensitive data?</text><text x="392" y="166" font-size="15" fill="#c084fc" text-anchor="end" font-weight="700">art. 11</text><rect x="12" y="102" width="246" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="22" y="124" font-size="15" fill="#e6edf3" text-anchor="start">4. does a rule require it?</text><text x="392" y="124" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">art. 7, II</text><rect x="12" y="60" width="252" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="22" y="82" font-size="15" fill="#e6edf3" text-anchor="start">5. contract fails without it?</text><text x="392" y="82" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">art. 7, V</text><rect x="12" y="18" width="258" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="22" y="40" font-size="15" fill="#e6edf3" text-anchor="start">6. expected, and free to refuse?</text><text x="392" y="40" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">art. 7, I or IX</text><rect x="12" y="270" width="376" height="34" rx="8" fill="#3a1c22" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="292" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">none fits: do not do it</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M6 262V10"/></circle></svg>
```

## Article 8, verb by verb, becomes a list of parts
Consent takes up a whole article. Read by someone who designs systems, each paragraph places an order [@lgpd, art. 8].

| The text says | The system needs |
|---|---|
| in writing or by another means that **demonstrates** the will (main clause) | a record of the gesture: channel, time, screen or paper |
| if in writing, in a clause **set apart** (para. 1) | the yes kept apart from acceptance of the contract |
| the **burden of proof** is on the controller (para. 2) | the exact version of the text that person saw |
| no processing where consent is **flawed** (para. 3) | a review of the screen's design: no pre-ticked box, no hidden refusal |
| **specific** purposes; generic authorisation is void (para. 4) | one yes per purpose, and not one yes for everything |
| **withdrawal** at any time, free and accessible (para. 5) | a way out as visible as the way in, and the history of both |
| a **change** of purpose or of other details must be announced prominently (para. 6) | knowing who accepted which version, so as to tell only those people |

The third row brings down many databases. They store `accepted = true` and the date. They do not store **what**. If the website's text changed four times, nobody knows what Bia said yes to. The fix costs one table of versions and one more number on each statement.

The Brazilian authority reinforces this in a guide on cookies: if the premises of the consent change, the earlier basis is compromised. A new consent is needed, or another basis, with the matching information [@anpdcookies, p. 18].

## Between the yes and the way out, the basis decides who pays for inertia
A newsletter can rest on consent, as at Varanda. Under certain conditions it can also rest on legitimate interest with an unsubscribe option, as in example 5 of the Brazilian guide. The two look almost the same on screen. They share out silence in opposite ways.

Picture a thousand customers. Of these, 200 want the messages, 300 do not, and 500 do not mind. Only 30% of people ever touch a setting, whether to join or to leave. The numbers are invented.

| | Has to opt in (consent) | Has to opt out (unsubscribe) |
|---|---|---|
| Wants it and gets it | 60 | 200 |
| Wants it and goes without | 140 | 0 |
| Does not want it and gets it | 0 | **210** |
| Does not mind and gets it | 0 | 500 |
| Size of the list | 60 | 910 |

In the first column, the cost of inertia falls on the shop, which fails to speak to 140 interested people. In the second, it falls on 210 people who wanted none of it. Neither column is neutral. A team that looks only at the last row chooses the second without noticing what it chose.

Now hide the way out, and suppose only 15% manage to use it. The people bothered rise from 210 to 255. The screen changed, and on paper the basis is still the same. That is why the authority treats the ability to leave as a safeguard, and not as a courtesy [@anpdli, p. 18 and 21].

The model leaves out what matters most in a real decision: how much the message bothers people, and whom. A few pennies' worth of annoyance for 210 people is one case. An advert that reveals a pregnancy or a debt is another, and there a single person is reason enough to reject the design.

## Fraud: the same word on two lists
The exercise in the first pass took religion out because legitimate interest does not appear in article 11. Someone may answer: "but article 11 mentions fraud prevention". It does, within a narrow frame.

Item g of part II admits sensitive data when it is **indispensable** to prevent fraud and ensure the safety **of the person concerned**, in processes of **identification and authentication of registration in electronic systems**. And it gives way to the person's rights [@lgpd, art. 11, II, g]. The authority's guide recommends applying here the same balancing test as for legitimate interest [@anpdli, p. 34 to 36].

| Use proposed at Varanda | Data | Where to examine it |
|---|---|---|
| Assess whether a purchase looks like fraud | amount, address, returns | art. 7, IX, with the minimum |
| Confirm by face that it is the customer herself logging in | biometrics, sensitive | art. 11, II, g, if truly indispensable; would a code by message do? |
| Distrust people who shop near a certain church | reveals religion | neither; and there is a risk of discrimination |

The third row is the trap. Nobody asked for a "religion" field. Ordinary data came to reveal it. The law extends the rule for sensitive data to processing that **reveals** sensitive data and may cause harm [@lgpd, art. 11, para. 1].

## "It is in the contract" is not the test
Téo may try another route: putting into the purchase contract a clause that allows the address to be passed to partners. The Brazilian text speaks of data **necessary for the performance** of the contract [@lgpd, art. 7, V]. Writing the clause does not make the data necessary.

The Court of Justice of the European Union examined this idea with care in 2023, in a case about a social network. To rest on the contract, the processing has to be **objectively indispensable** to a purpose that is part of the obligation. Whoever processes must be able to show why the main object cannot be achieved without it. Being mentioned in the contract, or being useful, does not count in itself. What decides is the absence of a workable, less intrusive alternative [@metabk2023, § 98 and 99]. The ruling is European and binds nobody here. It serves as a demanding reading of a similar text.

A tabletop test: delete the data and follow the contract to its end. Does the bed arrive without the address? No. Does the bed arrive without the partner knowing the address? Yes.

## The partner's offer, redone with the authority's guide in hand
The first pass left three routes for Friday. The Brazilian guide on legitimate interest has two examples that come very close to them.

In example 5, a college sends students and staff, by email and app, offers from its **own** publishing house. It shares the database with nobody and lets people unsubscribe. The analysis accepts legitimate interest, because there is an earlier relationship, an expectation and a way out [@anpdli, p. 17 and 18]. In example 6, a college tells its staff about a discount at a language school. The interest belongs to a **third party**, and the authority accepts that too, with a balancing test, prior information and an unsubscribe option [@anpdli, p. 20 and 21].

See what the two have in common: **the message comes from someone who already knows the person, and the data stays at home**. Téo's request turned that round.

| Route | Does the data change hands? | What still has to be examined |
|---|---|---|
| Ask each customer and pass on only those who said yes | yes | specific consent for the sharing (art. 7, para. 5), and how a withdrawal reaches the partner |
| Mention the partner in the shop's newsletter | no | whether it fits the text the person agreed to; if not, another yes or another basis, assessed |
| Leaflet in the delivery box | no | **who** gets the leaflet |

The last cell deserves attention. If the leaflet goes into every box, the shop has selected nobody, and the address served only for delivery. If it goes "only to people who bought a double bed", the shop used purchase history to select people. That is a new use, a small one, and it needs its own line. The same paper, in the same box, changes its nature according to the rule that decided to put it there. This distinction is the lesson's reading, to be taken to legal.

Nor is the guide's example a safe-conduct. A college has a daily bond with its staff. Someone who bought a bed once may expect nothing from the shop a year later.

## The discount does not fill in the basis, and sometimes gets in the way
A customer who gets a discount still does not know why the mattress shop has her address. The first pass said as much. There is a second problem: the benefit touches the **freedom** of the yes.

The law does not forbid a benefit in exchange for data. It requires a prominent notice when the data is a condition for a product or service [@lgpd, art. 9, para. 3]. What the Brazilian authority examined, in a serious case, was payment taking the place of the decision. "Break it on purpose" tells that story.

In Europe, the court held that a yes is not free if the person has no genuine choice or cannot refuse without detriment. In the social network case, whoever refuses should be able to use the service, with an equivalent alternative, if necessary for an **appropriate** fee [@metabk2023, § 143 and 150]. The European board of authorities went further for large platforms: offering only the choice between accepting behavioural advertising and paying does not, in most cases, produce valid consent [@edpbpay2024, p. 3].

For a shop, three questions help to weigh a discount:

1. **Does whoever refuses pay more than before?** A new discount differs from a price that went up for those who said no.
2. **Is the benefit larger for those who have less?** Ten reais do not weigh the same in every home.
3. **Does the person understand what they are giving, in the same place where they see what they gain?** If the gain is in large type and the giving is in the footer, the offer has already answered.

## Public does not mean ownerless, or without purpose
Téo returns with another idea: "That architect's phone number is on her page. It is public." The law separates two situations, and neither is a free-for-all.

If access to the data is public, processing must take into account the purpose, the good faith and the public interest that justified **making it available** [@lgpd, art. 7, para. 3]. If the person herself made it manifestly public, consent is not required, and the rights and principles still hold [@lgpd, art. 7, para. 4]. A new use is possible in both cases, with a legitimate and specific purpose and with the rights preserved [@lgpd, art. 7, para. 7].

The architect put the number on her page to receive clients. Calling to hire her fits that. Calling to offer her furniture at a trade discount may fit, and calls for an assessment. Joining her number to two thousand others and selling the list does not fit: what she made public was an invitation, and the list is something else. The exemption from consent removed one door. The question "what for?" is still at the entrance.

## A broad purpose silently releases everything beneath it
Someone suggests simplifying the register: instead of ten purposes, only one, "customer relations". The gatekeeper would be fast. What is lost?

Ji-Won Byun, Elisa Bertino and Ninghui Li designed, in 2005, an access control in which purposes form a **tree**. "Marketing" sits above "newsletter by email", which sits above more specific things. Authorising a node authorises everything below it. The model also accepts **prohibited** purposes, and the prohibition beats the permission when the two meet [@byun2005, p. 3].

Two design rules follow:

- **Record the leaf, and not the branch.** Whoever authorises "marketing" has today authorised whatever somebody will invent beneath it next year. The law calls generic authorisation void [@lgpd, art. 8, para. 4].
- **Write down the no as well.** "Address: prohibited for third-party offers" is a useful line. It outlives changes of staff, and the next Téo finds the answer with a date and a reason.

::: limite Where the tree misleads
Real purposes do not form a tidy tree. "Preventing fraud" and "collecting debts" cross over. The model decides well on what has already been classified. It does not know whether the person asking told the truth about the purpose. How to tie the declared request to the real use is discussed in [aula:lgpd].
:::

## "We already have the data, we want to train a model"
The last question of the first pass came from an interview. The short answer was right: it is a new use. Here is the long one, in four requests.

**A question the model will answer.** "Improve the experience" will not do. "Predict which deliveries will be late" will. The European board gives the example of a newspaper that wants to keep former subscribers in case it launches a magazine one day. There is no concrete plan, and so the interest is neither real nor present [@edpbli2024, p. 9]. "One day we will use it for artificial intelligence" is the same sentence.

**The distance to the origin.** The address came in for delivery. Predicting late deliveries is close. Predicting who can pay more is far away, even though it uses the same columns.

**What leaves the set.** Predicting delays needs neighbourhood, time, weight and distance. It does not need a name. You can almost always train with less than you have, and the proof is to train a version with fewer fields and compare.

**What happens when somebody leaves.** If the basis is consent, leaving reaches the next training run. What to do with the model already trained is a hard question, which [aula:lgpd] discusses. Decide beforehand: the answer "we do not know how to take it out" weighs against this basis, as it weighed in the iris case.

The European court did not shut the door on improving a product with data. It doubted that this reason would prevail when the scale is large, the impact is high and the person does not expect it [@metabk2023, § 122 and 123]. Those are three dials the team can turn.

## A line of the register, filled in
Nair created a sheet that fits on one screen. This is the newsletter's. The data are invented.

| Field | What is written |
|---|---|
| Data | email |
| What for | to send, at most twice a month, news about the shop's own furniture |
| Original purpose | the same, since the first collection |
| Basis | consent, art. 7, I |
| Why this one and not another | the person can refuse without losing anything, and the shop wants them to choose |
| Evidence | version 3 of the text, channel, date said, date learned |
| How it ends | button in every message, phone, shop, letter; maximum delay of one day |
| Who receives it | the company that sends the emails, as processor |
| Prohibited | advertising partners; matching with purchase history |
| Who answers for the line | Sílvio |
| Review when | the text, the supplier or the frequency changes |

The field "why this one and not another" is the most valuable for whoever comes later. It shows that others were considered. For legitimate interest, the guide suggests keeping more: the nature of the data, the legitimacy of the interest, the weighing-up and the expectations [@anpdli, p. 26].

## A no that teaches the way back
A refusal is a document too. Nair's to Téo fits into a few lines:

*"Téo, the request does not go through as it stands. The address was given for delivery, and selling a partner's offer is another purpose, with no line and no basis. That does not depend on the address being ours.*
*What it needs in order to come back: the partner's name, the sentence the customer would read, who answers for withdrawals and what happens to the data after the campaign.*
*Two designs hand over no address at all and may go out sooner: the offer in our own newsletter, if the agreed text allows it, or the leaflet in every box.*
*I will answer any of the three in two working days. If you disagree, the decision is the board's, and I will take both arguments."*

The last sentence is the one that keeps the door open. It says that there is an appeal, and that the appeal does not run through hiding the spreadsheet.

# quebre
## Money in exchange for an iris: when the payment decides for the person
Sílvio's mistake was to forget a way out. This case asks whether the way in was ever free.

In November 2024, the Brazilian authority opened an inspection of the company Tools for Humanity, which collected people's irises to create a proof that somebody is a unique human being. Participants received cryptocurrency. In January 2025, a preventive measure suspended the payment in Brazil. For the inspectors, payment in money can interfere with the free expression of will, above all when the person is in a vulnerable situation. Also weighing on the decision were the nature of the data, which is sensitive, the impossibility of deleting the biometrics collected, and a withdrawal with no practical way back [@iris2025a].

The company appealed and asked for 45 days to adjust its app. On 11 February 2025, the governing board turned it down. The rapporteur's vote says that, to meet an immediate financial need, people often treat the money as the deciding factor and ignore the risks and the very purpose of the collection. And the suspension could be done without touching the program, by postponing appointments [@iris2025b].

Three lessons for design:

- **The way out is part of the basis.** If the data cannot be deleted, "withdraw" is a word with no effect, and the question about consent began badly.
- **"The system does not allow it" was not accepted as a deadline.** There was a manual way to stop. Every basis needs a stop button that does not depend on a new release.
- **The size of the payment is not neutral.** Think back to the 10-dollar and 12-dollar cards: the choice followed the way the offer was made.

This is a preventive measure and an administrative appeal, and not a conviction. We read the two official news items, and not the whole case file. We did not check where the case stands today.

## The pre-ticked box and the signed paper proved nothing
Two European judgments deal with evidence, which is where the gatekeeper fails most.

In the first, from 2019, a lottery company showed a box **already ticked** to accept cookies. The court decided that this is not valid consent: the person has to act, and failing to untick is not acting [@planet2019, § 62, 63 and 65].

In the second, from 2020, a Romanian telephone operator had contracts with a clause saying that the customer had been informed and had consented to a copy of their identity document. The court answered that it is for the company to **demonstrate** the person's act and the information given beforehand. There was another revealing detail. Anyone who refused the copy had to **declare in writing** that they refused. That extra demand may harm the freedom to say no [@orange2020, § 50 to 52].

The second case is an uncomfortable mirror. Refusing took more work than accepting. Count the steps where you work: how many to say yes, how many to say no, how many to leave later.

## Changing the basis when the first one falls
In the social network case decided in 2023, the company relied on **several** conditions at once. The court went through them one by one. On personalised advertising, it said that people cannot reasonably expect it without their consent, even though the service is free, and that legitimate interest will not serve there [@metabk2023, § 117]. On "improving the product", it did not rule the idea out, and doubted it at that scale [@metabk2023, § 122 and 123].

Is changing the basis forbidden? The Brazilian text has no express rule for every change. What it does have is the requirement to state the purpose, and good faith. Think of Rui. The shop asked whether he agreed. He said no. The next day the shop goes on sending, now "on legitimate interest". Even if that basis had been sound from the start, the question would have been a **performance**. If the person's answer changes nothing, do not ask.

This lesson's rule, stricter than the text: the basis is chosen **beforehand**, one per purpose, and a change is treated as a new use, with a date, a reason and a notice. The study by Kyi and colleagues found screens in which the same purpose had two switches, one for consent and another for legitimate interest [@kyi2023, p. 2 and 6]. Whoever turns one off does not know whether they have turned anything off.

## Withdrawing is harder than accepting, and it has been measured
Gayatri Kancherla and colleagues looked at the way out on the 200 most visited sites of a world ranking, under European law. The percentages below refer to the sites each test was able to examine [@kancherla2025, p. 1 and 2].

| What was tested | Result |
|---|---|
| Leaving requires another interface or another medium | about 20% |
| Leaving requires more steps than accepting | about 21% |
| Advertising and analytics cookies continue after leaving | 57.5% |
| Third parties were told of the yes, and not of the withdrawal | 74.2%, or 101 of 136 |

The last row is what Nair fears in the proposal to "ask each customer". The yes travels, and the no stays at home. The authors note an irony: a third party that only ever received the yes keeps a proof of consent that no longer holds [@kancherla2025, p. 13].

Brazilian law requires those with whom the data was shared to be told when there is correction, deletion, anonymisation or blocking, so that they repeat the procedure, except where that is impossible or disproportionate [@lgpd, art. 18, para. 6]. An honest project tests that path before opening the first one. With three partners, if each processes the withdrawal in 95% of cases, independently, the chance of it reaching all of them is $0.95^3$, close to 86%. With ten, close to 60%.

```svg alt="The shop sends a yes to three partners by solid arrows. A withdrawal leaves the customer, reaches the shop and gets to only one of the three partners" legenda="In green, the yes, which reached everyone. In red, the way out. The dot shows the path that worked. On the other two, the dashed arrow stops half-way."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><rect x="10" y="96" width="88" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="54" y="129" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">customer</text><rect x="146" y="96" width="76" height="54" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="184" y="129" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">shop</text><path d="M98 114L143 114" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M143 114L135.1 109.7L135.1 118.3z" fill="#34d399"/><path d="M98 134L143 134" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M143 134L135.1 129.7L135.1 138.3z" fill="#fb8b8b"/><rect x="300" y="18" width="90" height="48" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="345" y="48" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">partner 1</text><path d="M222 112L297 32" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M297 32L288.5 34.8L294.7 40.7z" fill="#34d399"/><path d="M222 130L297 54" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M297 54L288.4 56.6L294.5 62.7z" fill="#fb8b8b"/><rect x="300" y="98" width="90" height="48" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="345" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">partner 2</text><path d="M222 116L297 112" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M297 112L288.9 108.1L289.3 116.7z" fill="#34d399"/><path d="M222 136L267 134.8" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M261 128.8l12 12M273 128.8l-12 12" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><rect x="300" y="178" width="90" height="48" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="345" y="208" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">partner 3</text><path d="M222 120L297 192" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M297 192L294.3 183.4L288.3 189.6z" fill="#34d399"/><path d="M222 140L267 184.4" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M261 178.4l12 12M273 178.4l-12 12" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><path d="M14 186H40" stroke="#34d399" stroke-width="4"/><text x="48" y="191" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">the yes</text><path d="M14 212H40" stroke="#fb8b8b" stroke-width="4"/><text x="48" y="217" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">the way out</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M98 134H222L297 54"/></circle></svg>
```

## People who build services ask on forums
Lin Kyi and colleagues read 319 questions about legitimate interest, asked by people who build services, on three public forums. Applying this basis is complex for them. Among 94 accepted answers on one of the forums, 73.4% were legally sound, 20.2% partly so and 6.4% wrong [@kyi2025, p. 5 and 11]. The picture is better than one might fear, and the authors explain why: many questions were of low complexity. Some answers invoked the interest without mentioning the balancing test [@kyi2025, p. 13].

A doubt that reaches a forum is a doubt that found nobody inside the company. If your team asks strangers whether it may keep a piece of data, the gatekeeper exists and the counter is closed.

## Whoever keeps records is the one who shows up
The neighbour's case and Téo's have a side you can point at. This one does not.

Sílvio was the first to support the register. While other areas put it off, he filled in the marketing lines within a week. In November, Nair checks the evidence, person by person. The list has 8 thousand names. For 3 thousand there is a date and a text. For the other **5 thousand** there is only a `yes`, brought over from the old system. Nobody knows what those people said yes to, or when.

The biggest campaign of the year is a month away. Sílvio's target, which feeds into his pay, is to finish December with a list of 7,500.

"These people open the emails," he says. "They like them. And I filled in everything you asked for. Téo still has a spreadsheet with customers' phone numbers and has never recorded a single line. I am the one who will miss the target."

Nair goes quiet, because almost all of it is true. People probably do like them. He did cooperate. And the register, the way she built it, finds problems only where somebody wrote something down. The area that writes nothing looks clean.

The last sentence is true as well, and it settles nothing: his target depends on a number he has no means of proving.

There are at least three reasonable answers.

**Cut the 5 thousand today.** It is the most consistent with the burden of proof, which falls on whoever collected [@lgpd, art. 8, para. 2]. The price: her oldest ally pays alone, in front of everyone, and the other areas learn that keeping records means turning yourself in.

**Let December go by and ask again in January.** It saves the campaign and the relationship. The price: Nair now **knows**. Every December sending goes out with the flaw known and noted, and the date of the email in which she found out will be there.

**Stop sending where there is no evidence, and share the cost.** The 5 thousand leave the campaign. Anyone who buys at the shop or takes a delivery finds the question again, in a contact that was going to happen anyway. Asking for the new yes by email uses the very address in doubt, and goes ahead only if legal agrees. In the same week, Nair's check begins in Téo's area, with the same ruler and a fifteen-day deadline. And she goes with Sílvio to the board to propose that December's target count **people with evidence**, and not names on a list.

Nair chooses the third. It is not painless. The campaign shrinks. The board may keep the target as it is, and then Sílvio loses money for having been correct. Téo will say he is being singled out, and Nair has to show that the order of the queue has a written criterion. She also has to tell Sílvio something hard: "I should have started with whoever had recorded nothing. I started with you because that was where I was able to look."

::: exercicio Two minutes with the board
Write what Nair says to the director, with Sílvio in the room, in no more than nine lines. The request is to change how the target is counted. The director will ask: "Why would I reward a smaller list?"
:::

::: solucao How to mark it, from 0 to 5
**One point for each item.** (1) It states the number with its good and bad halves: 3 thousand with evidence, 5 thousand without. (2) It explains the burden of proof in one sentence, without threatening a fine. (3) It shows that the flaw came from the migration and that Sílvio is the one who made it possible to find. (4) It asks for an exact decision, with a date. (5) It says what is lost.

**One possible answer.** "We have 8 thousand names and evidence for 3 thousand. If someone asks what the other 5 thousand said yes to, we cannot answer, and answering is our obligation. The flaw comes from the change of system. We found it only because Sílvio recorded his whole area. We stop those sendings today, and the campaign gets smaller. I ask that December's target count people with evidence, starting at 3 thousand. If it goes on counting names, we will be paying for names nobody can vouch for, and the next area will think twice before showing us theirs. The other areas go through the same check by the 15th. I need the answer by Thursday, because the campaign is put together on Friday."

**Lose a point** for using Téo as an argument in front of the director, or for leaving Sílvio alone to explain a flaw that belongs to the whole organisation.
:::

**One step up.** A principal sees the bias of the instrument: a register measures **confession**, and not risk. So she publishes the coverage next to the result, with the list of areas that have not yet answered, and draws lots for the order of the checks. A director sees her own signature on the scene. She was the one who paid for list size and asked for honest records in the same meeting, and the two requests met in Sílvio. Before demanding more care, she can ask which other targets in the organisation become easier to hit when nobody checks the basis.

## When the register does not save you, and when it gets in the way
- **The written purpose is false.** The gatekeeper reads what was declared. Whoever writes "delivery" in order to run a campaign gets through.
- **The line is right and the use is unfair.** Processing may have a basis and still discriminate. The principle of non-discrimination is another door [@lgpd, art. 6, IX].
- **The person has no means of saying no.** The guide for public bodies explains why consent rarely serves when the state is exercising its power, and treats as void the acceptance required to complete an enrolment [@anpdpp, p. 11 and 12]. At work, the strengths are unequal too: see [aula:dadospessoastime].
- **An emergency.** If there is a risk to life, the condition exists, and the record is written afterwards. A gatekeeper that cannot open in an emergency will be torn off the wall.
- **A one-person shop.** A sheet with six lines and a notebook of withdrawals do the job. The authority provides separate treatment for small organisations, and [aula:lgpdpapeis] covers it.

# agora
## Exercises for paper
::: exercicio 1. Which door?
Varanda wants to: (a) keep the tax document for the sale; (b) phone to arrange the assembly; (c) send a birthday voucher; (d) keep the recording of a call from a customer who threatened to sue the shop. Give one condition to examine in each case, and say what is still unknown.
:::

::: solucao
(a) Legal obligation, art. 7, II: what is missing is the article of the tax rule and the period, from accounts. (b) Contract, V: what is missing is confirmation that assembly was sold. (c) What was the date of birth collected for? If it was to check age or credit, the voucher is a new use. Consent may fit, or legitimate interest, assessed, with a way out. (d) Regular exercise of rights, VI: what is missing is whether the caller was told of the recording, and until when there is a risk of proceedings. Different answers may be right if they say what is missing. Whoever wrote "consent" for all four did not read the list.
:::

::: exercicio 2. Were they allowed to?
Ada said yes on 3 March, no on 10 May (by letter, typed in on 14 May) and yes on 2 July. There were sendings on 12 May, 20 May and 5 July. For each, say what was true and what the shop knew. Which one calls for a conversation with Ada?
:::

::: solucao
On 12 May, the truth was no and the shop knew yes. On 20 May, no and no: if the sending went out all the same, the failure is the gatekeeper's. On 5 July, yes and yes. The one on 12 May calls for an apology and reveals a delay of four days. The one on 20 May is more serious, because the shop knew. A table with nothing but today's state would say "yes" and hide both.
:::

::: exercicio 3. The step and the arc
A library collects a phone number to say that a reserved book has arrived. Later it uses the number to warn about late returns, to invite people to the reading club, and for an electoral survey by a candidate who supports the library. Where does the chain break? Show it by the method of the step and by the method of the arc.
:::

::: solucao
By the step: from reservation to late return is close; from late return to reading club is a medium jump; from club to electoral survey is a large one. By the arc, always comparing with the reservation: the late return serves the same loan; the club is another activity and asks for its own line; the electoral survey has no relation at all to the reservation, serves somebody else and may reveal political opinion, which is sensitive data. The method of the step could still be pushed along with an intermediate use. The arc could not.
:::

::: exercicio 4. What leaves and what stays
A record has name, email, phone and address. Live lines: delivery (name, address, phone; contract, until Friday), newsletter (name, email; consent), guarantee (name, phone; contract, for a year). Today the person withdraws from the newsletter. What can leave today? And on Saturday?
:::

::: solucao
Today the email leaves, because no other line uses it. On Saturday the address leaves, if the guarantee does not provide for a visit. Name and phone stay until the end of the guarantee. If the email also receives the delivery confirmation, a line is missing: write it before deleting, or delete and accept that the confirmation goes by phone.
:::

::: exercicio 5. Nair's queue
Nine requests arrive a week and Nair answers 10. By the lesson's model, what is the wait? The director offers two options: an intern who raises capacity to 12, or a month to publish a guide that prevents 4 repeated requests a week. Compare them.
:::

::: solucao
Today, $1/(10 - 9) = 1$ week. With a capacity of 12, $1/(12 - 9)$, a third of a week, close to 1.7 working days. With the guide, $1/(10 - 5)$, a fifth of a week, or 1 day. The guide wins on the sum and arrives only after a month. One question is missing: are the 4 repeats really repeats? A new case that looks like an old one is exactly what the gatekeeper is there to catch. And the intern cannot inherit the decision, because the responsibility is not theirs.
:::

::: exercicio 6. Prove or refute
"The more consents the company collects, the better protected it is."
:::

::: solucao
Refute it with a case. The shop asks for consent to deliver the bed as well. The customer withdraws before delivery. By the rule the shop created, delivery must stop. By the contract, it must happen. The extra consent created a conflict that did not exist. It also brought a burden of proof and a promise of a way out that is not true. Asking for a yes that cannot be withdrawn misleads whoever answers.
:::

## Qualifying case: the Rota Clara card
A fictional case, with all the data invented. Allow ninety minutes. There is more than one answer you can defend.

Rota Clara runs the buses in a medium-sized city. The card holds name, tax number, photo, every journey with time and route and, for 6 thousand people, the **reason for free travel**: age or a health condition. There are 90 thousand cards. Six requests arrived in the same week:

1. The fares team wants to go on debiting journeys.
2. The city council wants "the journey data" to redesign the routes.
3. A chain of chemists offers 200 thousand reais a year to send vouchers to "frequent passengers near our shops".
4. Security wants to match the photo with cameras to find people who lend out the free-travel card.
5. The data team wants to keep everything "for artificial intelligence, in the future".
6. A passenger asks to leave the newsletter. The system has only "card active" or "card cancelled".

The current consent is a single box at registration: "I agree to the use of my data to improve services". Anyone who does not tick it gets no card. The board wants the chemists' deal, because the money pays for two accessible buses.

**Tasks.** (a) Answer each request: goes ahead, goes ahead with changes, or does not go ahead, with the basis to examine. (b) What is the single box worth? (c) Redesign request 3 so that no data leaves, and say what still worries you. (d) Which two changes to the system come first? (e) Write to the board, in no more than twelve lines, without using the word "fine" for a penalty.

::: solucao A solution with comments
**(a)** *1 goes ahead*: contract, with the minimum needed to debit. *2 goes ahead with changes*: the council needs counts by route, stop and time band, and not people; if it needs more, the law and the agreement that authorise it must be in writing, and the reason for free travel does not go. *3 does not go ahead like this*: a new purpose, a third party's interest, and how often someone is near a chemist may suggest a health condition. *4 does not go ahead like this*: biometrics are sensitive; article 11, II, g, speaks of identification and authentication of registration, and watching everybody at the turnstile to find a few is unlikely to be indispensable; examine human checks by sampling. *5 does not go ahead*: "in the future" is not a specific purpose; the interest has to be present and concrete. *6 goes ahead today*: and the system does not allow it, which is a defect and not an answer.

**(b)** Very little. It is generic, and generic authorisation is void. It is a condition for a service people may depend on to get to work, so the "yes" says little. Fares do not need it: they have the contract.

**(c)** Rota Clara puts the voucher on every bus on certain routes, or on the back of every receipt. No data leaves and nobody is selected. The route that serves a hospital is still a worry. The income will be lower, and the board has to hear that before signing.

**(d)** Move the reason for free travel to a place of its own, with narrow access, where the turnstile receives only "entitled". And replace the single field with statements per purpose, with both dates.

**(e)** One possible answer: "We recommend accepting three of the six requests, with changes to two of them. Fares go on. The council receives counts, which answer its question. The passenger leaves the newsletter today, by hand, while the system does not allow it. The chemists' proposal uses where and when people travel in order to sell medicines, and nobody was told that when they got the card. There is a version that uses nobody's data: the voucher on every bus on the route. It brings in less. If it brings in half, it pays for one bus, and not two. Matching photos would watch 90 thousand people to find a few; we propose checks by sampling. Keeping everything for the future stays out until there is a question. The single box at registration does not protect us, and the new text goes out in thirty days. We ask for a decision on the chemists by Friday, in the knowledge that the choice is between money and trust, and that it is yours."
:::

::: solucao Marking criteria, from 0 to 10
**2 points**: each request has its own purpose and basis; no single basis for everything. **2**: notices that being often near chemists may reveal health. **2**: treats the single box as void or useless and keeps fares on the contract. **2**: the redesign for the chemists removes the selection of people, as well as the sending of the file. **1**: tells the board what it loses. **1**: serves the passenger today, without waiting for the system.

**Take points off** anyone who approves request 2 "because it is the council", or who rejects everything without offering another design. Accept a defence of request 4 with strong safeguards, if it faces the word *indispensable*.
:::

## For Monday: one list, one hour
1. Choose **one** mailing list that is in use.
2. Draw twenty people from it by lot.
3. For each, look for: what they read, when they said yes, by which channel.
4. Count how many have all three answers. That number is your evidence coverage.
5. Try to leave the list yourself, by the route an outsider would take. Count the steps and the time.
6. Ask who else receives this list, and how a withdrawal gets there.
7. Write the register line with the field "why this basis and not another".
8. Show the result first to whoever looks after the list. The conversation is about the list, and not about the person.

## A study that fits into one term
**Question.** How long does a withdrawal take to reach every place that uses the data, depending on the channel by which it was made?

**Method.** In an organisation that authorises the study, create twenty test records, with members of the team who agree. Each gives the yes and then withdraws it by one of four channels, drawn by lot: button, phone, counter, letter. Follow them for sixty days.

**Measure.** The delay until the shop records it, until the last sending, and until each processor or partner stops.

**Threats to validity.** Twenty cases show problems and do not estimate frequency. Test records may get special treatment, if somebody knows. A partner may stop for another reason: include records that do not withdraw, for comparison.

**What would change practice.** If the letter lags far behind the button, the organisation is offering a right of a different quality to people who do not use the app.

# lembrar
## What is firm and what is a bet
**It is in the text of the law**, read on 30 December 2026: the ten conditions of article 7 and the separate list in article 11; the burden of proof for consent; the voiding of generic authorisation; free and accessible withdrawal; the minimum under legitimate interest; the record of operations. The latest change to the law shown in the text kept by Brazil's lower house is from February 2026.

**Proved here, on plain models.** Today's state does not prove the past. Compatible does not pass along. Withdrawal cuts lines, and not necessarily the data.

**Measured outside Brazil.** The value someone accepts for a piece of data depends on how the offer begins. Screens store the opposite of what the person chose. The way out rarely reaches third parties. These are websites and shops in Europe and the United States, and the direction may hold here without the percentages holding.

**This lesson's reading.** The six questions in order, the *original purpose* column, the rule against changing the basis in silence and the one about counting people with evidence. Take them to legal before you adopt them. Nothing here is legal advice.

**How far we read.** Of this lesson's 24 works, 5 were read only in the abstract: Koops; Brandimarte and colleagues; Obar and Oeldorf-Hirsch; Fogli; Souza. The European ruling on a tennis federation, about the sale of members' data, would not open for us. So it is not used as an argument.

## What is in dispute
**Should consent shrink?** Fogli argues that it is neither adequate nor sufficient on digital platforms [@fogli2023]. Souza defends the plurality of bases [@souza2024]. On the other side, taking away the person's yes may leave the choice only with whoever collects. This lesson's way out is modest: use consent where the no is cheap, and strengthen the other doors where it is expensive.

**Is a commercial interest legitimate?** In Brazil, the guide accepts promoting your own activities and even a third party's interest, with a weighing-up [@anpdli, p. 17 to 21]. In Europe, the board of authorities also accepts that a commercial interest may be legitimate, case by case, and refuses to treat this basis as the automatic choice [@edpbli2024, p. 5 and 8]. The dispute lives in the third step, the weighing-up, where two serious people reach different answers.

**Paying for data.** The Brazilian measure on irises dealt with sensitive data that cannot be erased. It says little about a ten-real voucher in exchange for an email. Where the line falls between the two, we found no official answer.

## Open questions, and how to begin on each
In this search we found no Brazilian studies that answer these three. That does not prove there are none.

| Question | Possible method | Data | What can mislead |
|---|---|---|---|
| Does requiring the basis before the use prevent drift, or push it out of the system? | compare areas before and after the gatekeeper | logged access, and spreadsheets found in audits | an audit finds more where it looks more |
| Does someone who gets a written refusal come back with a better request? | draw lots for two refusal templates, with and without the way back | requests redone, and their quality | the person may give up and tell nobody |
| Do different people judge compatibility the same way? | the same twenty cases for lawyers, customers and teams | agreement between assessments | written cases hide the details of real life |

## What would make this lesson change its advice
If the authority publishes a rule on changing the basis, it replaces ours. If Brazilian measurements show that the gatekeeper only produces hidden spreadsheets, the energy should go into smoothing the legitimate path before closing the others. And if the law changes the list of conditions, the table of ten doors ages the same day: check the date at the top of the register.

## Eight questions to take with you
1. What for, in a sentence two people read the same way?
2. What was the purpose at collection, and how far away is it?
3. Why this basis, and not its neighbour?
4. Who can end it, by what route, and how fast?
5. What do we show if someone asks for one person's evidence?
6. Does the no take more steps than the yes?
7. Who else does a withdrawal have to reach?
8. Which area has not yet appeared in the register, and why?
