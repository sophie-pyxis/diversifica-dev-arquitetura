# ideia
## The same word, three definitions, and the difference shows on the worst day
The Ponto Firme sheet used three questions in everyday language. Standards use shorter sentences, and they do not say the same thing.

| Property | International standard | United States government | Brazilian authority |
|---|---|---|---|
| Confidentiality | not disclosed to anyone without authorisation | preserving restrictions on access and disclosure, including to protect privacy | personal data not available or disclosed to anyone without authorisation |
| Integrity | being **accurate and complete** | guarding against **improper** change or destruction; includes authenticity and proof of authorship | not changed or destroyed without authorisation **or by accident** |
| Availability | accessible and usable when asked for | **timely** and **reliable** access | accessible and usable, on demand, by those with authorisation |

The first column is the ISO wording, as quoted by Björn Lundgren and Niklas Möller [@lundgren2017]. The second comes from the law that FIPS 199 repeats [@fips199, p. 2]. The third is from the 2024 incident regulation of the ANPD, Brazil's data protection authority [@anpd2024, art. 3].

Read the middle row. Rui's share went from 10 to 100. Suppose Duda, who is authorised, had mistyped it. By ISO, integrity was lost: the number is not accurate. By the American definition of loss, which speaks of **unauthorised** modification [@fips199, p. 2], the answer is debatable. By the Brazilian one, accidents are included. Three serious teams, three answers. **Before you classify an incident, write down which definition your sheet uses.** This lesson uses the ANPD's, because it is the one that binds whoever handles personal data in Brazil.

::: definicao Incident, as used in this lesson
A **confirmed** adverse event that takes at least one of the properties away from data. The Brazilian regulation lists four: confidentiality, integrity, availability and **authenticity** [@anpd2024, art. 3, XII]. The fourth is about origin: the data came from whoever it seems to have come from. The American government keeps it inside integrity.
:::

## Where the trio came from
Nobody invented it in a day, and the texts show it being built.

**1972 and 1975: three violations.** Jerome Saltzer and Michael Schroeder, in an article that still repays reading, report that specialists found it useful to separate three harms: someone **reads** what they should not, someone **modifies** what they should not, someone **prevents use** by those entitled to it. They cite James Anderson's 1972 report as an example of that separation [@saltzer1975]. Today's three words are not there as a trio. The idea is complete, seen from behind: they name what goes wrong.

**1977: the three names together.** A workshop of auditors organised by the American standards body defined computer security as the protection of system data and resources from accidental and deliberate threats to **confidentiality, integrity and availability** [@nbs1977, p. 11-4]. It is the oldest text with the trio that we found in this search. Notice two details that were lost along the way. The definition was born among **auditors**, and not among people fighting intruders. And it spoke of accidents.

**1987: business objects.** David Clark and David Wilson observe that the discussion of the time revolved around hiding things. The American government had a whole book of criteria for keeping secrets. For banks and companies, they write, the main concern is different: preventing fraud and error. And the mechanisms for that are **different** [@clark1987, p. 184-185].

**2004: the table.** FIPS 199 turned the trio into a form. Each type of information gets a low, moderate or high impact for each property [@fips199, p. 2-3]. That is where the table Ponto Firme adopted comes from.

```svg alt="Vertical timeline: 1975, three violations; 1977, the three names together at an auditors' workshop; 1987, integrity first in business; 2004, three scores per information type; 2024, four properties in the Brazilian rule" legenda="Read from top to bottom. The list was not invented in one go: each step answered whoever was using it, first those who kept secrets, then those who balanced the books."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><path d="M84 30V286" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="84" cy="40" r="8" fill="#6aaeff"/><text x="66" y="45" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1975</text><text x="104" y="42" font-size="15" text-anchor="start" fill="#e6edf3">three violations: read, change, block</text><text x="104" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">Saltzer and Schroeder</text><circle cx="84" cy="98" r="8" fill="#34d399"/><text x="66" y="103" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">1977</text><text x="104" y="100" font-size="15" text-anchor="start" fill="#e6edf3">the three names together</text><text x="104" y="120" font-size="15" text-anchor="start" fill="#a9b7c6">auditors' workshop, NBS</text><circle cx="84" cy="156" r="8" fill="#facc15"/><text x="66" y="161" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">1987</text><text x="104" y="158" font-size="15" text-anchor="start" fill="#e6edf3">in business, integrity first</text><text x="104" y="178" font-size="15" text-anchor="start" fill="#a9b7c6">Clark and Wilson</text><circle cx="84" cy="214" r="8" fill="#c084fc"/><text x="66" y="219" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">2004</text><text x="104" y="216" font-size="15" text-anchor="start" fill="#e6edf3">three scores for each information type</text><text x="104" y="236" font-size="15" text-anchor="start" fill="#a9b7c6">FIPS 199</text><circle cx="84" cy="272" r="8" fill="#fb8b8b"/><text x="66" y="277" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">2024</text><text x="104" y="274" font-size="15" text-anchor="start" fill="#e6edf3">four properties in the Brazilian rule</text><text x="104" y="294" font-size="15" text-anchor="start" fill="#a9b7c6">ANPD</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M84 30V286"/></circle></svg>
```

The order of the letters, C, I, A, survives as if it were an order of importance. It is not. The NIST guide for industrial systems says that information security programmes usually think in that order, and that a plant thinks in another: **people's safety** first, then availability, integrity and confidentiality [@nist80082, p. 37].

## Integrity is two things, and the computer checks only one
Clark and Wilson draw a distinction that is worth the whole article. There is **internal consistency**: the numbers in the system agree with one another. And there is **external consistency**: what the system says matches the world. A computer checks the first. It cannot see the second, because it has no eyes on the shelf [@clark1987, p. 186-187].

For the first, accounting created the **well-formed transaction**: nobody changes a balance by hand, only through operations that keep the books balanced and leave a record. Before the computer, bookkeepers were told to write in ink and to correct with a new entry instead of erasing. For the second, it created **separation of duty**: whoever buys, whoever receives and whoever pays are different people. An error then needs them to act together [@clark1987, p. 186-187].

Go back to Rui's share. He was the one who found the error, because the figure did not agree with **his**. The system was consistent with itself. The second person was the control, without anyone having planned it.

## Those who think the trio is wrong
**Too little and too much.** Lundgren and Möller, philosophers, treat the trio as a definition and test it with counterexamples. A safe with a time lock is secure **because** it denies access, and availability fails. So it is not necessary. An employee with authorised access decides to hand documents to outsiders and is stopped on the way. None of the three properties was lost, and there was a breach. So the trio is not sufficient. Their proposal is to measure by **appropriate access**: each person has the right access, no more and no less, for a given stakeholder [@lundgren2017].

**It is part of something larger.** Algirdas Avižienis and colleagues, from the field of dependable systems, describe security as the combination of confidentiality, integrity and availability, the last one **for authorised actions only**. Two of the three also belong to dependability, beside absence of harm and ease of maintenance [@avizienis2004, p. 5 of the preliminary version]. Those who look after failures and those who look after attacks work on the same attributes, in separate teams.

**It serves, if read broadly.** Spyridon Samonas and David Coss review the history and conclude that the trio will stay at the centre of practice, because the additions proposed since the 2000s fit in a wider reading of it [@samonas2014].

All three are right about different things. As a **definition**, the trio fails. As a **list of questions for after an incident**, it works, and that is how this lesson uses it. The question it does not ask is Lundgren and Möller's: secure **for whom**?

## Neighbours it is confused with
- **Threat.** The trio says what was lost. The six letters in [aula:ameaca] help you imagine how it could be lost.
- **Privacy.** Data may be well kept and used for something the person never agreed to. See [aula:lgpd].
- **Consistency and availability in distributed databases.** The theorem uses similar words for another choice. It is in [aula:cap].
- **Encryption and keys.** One of the means, with its own lesson: [aula:cripto].

What stays here: **finding the lost property, choosing the repair by it, and noticing when protecting one spoils another.**

# imagine
## The cupboard has an owner, and she is not in the room
**Where it fits.** The same cupboard loses in three ways, and each one calls for a different repair. The better lock helps the first and may get in the way of the third. The conflict is already there.

**Where it misleads.** When paper goes missing, you can tell. Copied data stays where it was. Confidentiality is the only one of the three whose loss **leaves nothing missing**. And the swapped page has different handwriting, different ink. The swapped number has the same typeface as its neighbours.

**What it hides.** A cupboard is one place. Data lives in several: in the system, in the backup, in Celeste's spreadsheet, on the phone of whoever photographed the screen. Repairing the cupboard does not repair the copies. And the analogy does not say whose minutes they are. The association keeps them; the residents are the people they are about. If the minutes get out, it is not the cupboard that loses a job or its peace.

# preveja
## "Security means not leaking"
You counted three properties in incident 4. Almost everyone starts with one. The word "leak" became a synonym for incident, and the padlock became the symbol for all of it. The habit has a history: the first criteria came from people who kept military secrets, and Clark and Wilson's complaint is precisely that business inherited a ruler made for another question [@clark1987, p. 184-185].

The price of the habit is measuring only what frightens. Two of Ponto Firme's four incidents exposed nothing. A report that counts leaks would say the co-operative had half the problems it had.

## "We have a backup, so availability is taken care of"
Make a guess before you read on. Among Brazil's federal public bodies, how many test whether the copy comes back?

The Federal Court of Accounts, the country's public audit body, asked 422 of them, between 2020 and 2021, and 410 answered:

- **74.6%** had no formally approved backup policy [@tcu2021, p. 46].
- **52.7%** ran no restore tests at all [@tcu2021, p. 17].
- **60.2%** did not keep at least one copy out of the network's reach. The figure includes 25 that said they made no copies at all [@tcu2021, p. 22].

These are the bodies' own answers, with documents attached. It is reasonable to suppose that reality is no better than what was declared. The last line is the most serious. An intruder who reaches the system over the network also reaches the copy on the same network.

And when the attack comes? Hannah Neprash and colleagues gathered 374 extortion attacks on health services in the United States, from 2016 to 2021. In **one in five**, there is a record that the data came back from backup. The share fell over time: 35% of attacks in 2016, 14% in 2021 [@neprash2022]. "There is a record" carries weight in that sentence: the absence of a report does not prove that restoring failed. It is the direction that worries.

## "A system being down is a nuisance, not harm"
Here the studies disagree, and the disagreement teaches.

Saira Ghafur and colleagues looked at English hospitals in the week of the WannaCry attack, in May 2017. Infected hospitals had about 6% fewer admissions a day. Deaths in the emergency department **did not rise**. The authors themselves call mortality a crude measure of harm [@ghafur2019].

Hannah Neprash, Claire McGlave and Sayeh Nikpay matched attacks on American hospitals with the claims records of the public insurance for older people. Activity fell by 17% to 24% in the first week. Among patients who were **already in hospital** when the attack began, deaths in hospital rose by **34% to 38%** [@neprash2026].

Both things may be true. The first study measures everyone who came to the emergency department, in an attack that lasted a few days. The second measures those who could not go elsewhere, in many attacks. The lesson for any system: **ask about whoever has no alternative**. The service average does not speak for that person. Of the second study we read only the abstract, and the percentage is relative: it says how much the risk grew, and not what it was.

## "More security never does harm"
Sung Choi, Eric Johnson and Christoph Lehmann followed 3,025 American hospitals between 2012 and 2016. They compared those that had a data breach with the others, before and after. In the three years following the breach, the time between arrival and an urgent test rose by up to 2.7 minutes, and 30-day mortality, in a group of seriously ill patients, rose by up to 0.36 percentage points [@choi2019].

The authors' explanation is the **repair**: new security measures that slow down the people giving care. They did not observe the measures. They observed the time and the breach. There may be another cause linked to both, and the technique used reduces that doubt without removing it. We read the abstract. What remains is a warning strong enough to change a meeting: the reaction to a loss of confidentiality may charge its price in availability, and the bill arrives in another department.

## "If whoever changed it had permission, integrity is preserved"
It is the most comfortable prediction for people who manage access. The British postal case, in the next part, takes it apart. A system can change numbers with permission, through a defect, for years, and convince a court that the person is the one in the wrong.

# rodar
## Four cases with an official report, one sheet
Ponto Firme put four incidents on one sheet. Let us do the same with four real cases, told by public documents. Read the table before the stories and try to fill in the last column from memory.

| Case | Did someone see? | Did someone change? | Did someone go without? |
|---|---|---|---|
| Irish health service, 2021 | yes | yes, the files were encrypted | yes |
| British Post Office, from 2000 | not the issue | **yes, the system itself** | no |
| Faulty security update, 2024 | no | no sign in the sources read | **yes** |
| Official gazette of Feira de Santana, 2025 | **yes** | no | no, there was too much access |

Only the first had an attacker. In the other three, the harm came from inside: a defect, a protection, a publication.

## Ireland: the three properties come back on different dates
On 14 May 2021, Ireland's public health service discovered that a group had encrypted part of its computers and copied data. The demand was for almost 20 million dollars, and it was not paid. The country's auditor general told what happened next [@irlanda2022, p. 157].

**Availability fell further than the attack brought it down.** To contain the spread, the service **switched off its whole network**, in about four thousand locations. The shutdown hit every system, whether or not its files had been encrypted [@irlanda2022, p. 157]. The decision was defensible, and it was a conscious exchange: less use now, to lose less of the rest. Five centres stopped radiotherapy. Old images became out of reach [@irlanda2022, p. 161].

**Recovery did not wait for the backup.** Systems would have had to come back from disks and tapes, one by one, and that would have taken much longer than using the decryption tool, which the attackers themselves posted a week later [@irlanda2022, p. 157, 163]. Full recovery took **130 days** [@irlanda2022, p. 159]. An internal audit in 2019 had already pointed to the lack of a standard for backup and recovery [@irlanda2022, p. 163].

**Integrity was left to the end, and hurt in silence.** For weeks, teams wrote on paper. Without the automatic prompts, some information may not have been recorded. Afterwards, somebody had to type it all in and check that it was complete. The service reported that **some data is irretrievable** [@irlanda2022, p. 161].

**Confidentiality did not come back.** The service obtained a court order forbidding the sharing of its data. In August 2022, fifteen months later, the people whose data had been taken **had yet to be informed** [@irlanda2022, p. 165].

It is Ponto Firme's incident 4, at the scale of a country. The timeline shows what the sheet did not: each property has its own clock.

```svg alt="Three recovery bars in Ireland: use came back in 130 days; truth came back in part, with irretrievable data; the secret does not come back" legenda="Each property has its own clock. The first bar ends. The second ends in pieces. The third runs on to the right, with no end. Only the top one has a measured length."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">days since 14 May 2021</text><path d="M120 40V214" stroke="#a9b7c6" stroke-width="2"/><text x="110" y="75" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">Use</text><text x="110" y="131" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">Truth</text><text x="110" y="187" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">Secret</text><rect x="120" y="56" width="67.6" height="28" rx="4" fill="#facc15"/><text x="196" y="76" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">130 days</text><rect x="120" y="112" width="67.6" height="28" rx="4" fill="#6aaeff"/><rect x="187.6" y="112" width="90" height="28" rx="4" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 5"/><text x="286" y="132" font-size="15" text-anchor="start" fill="#6aaeff">part is lost</text><rect x="120" y="168" width="244" height="28" rx="4" fill="#fb8b8b"/><path d="M364 168l18 14l-18 14z" fill="#fb8b8b"/><text x="242" y="188" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">does not come back</text><text x="200" y="238" font-size="15" text-anchor="middle" fill="#e6edf3">people told: not yet</text><text x="200" y="260" font-size="15" text-anchor="middle" fill="#e6edf3">fifteen months later</text></svg>
```

## The British Post Office: the system that lied with no intruder
Since 2000, post office branches in the United Kingdom have recorded their cash in a system called Horizon. When it said money was missing, the person in charge of the branch had to make it good. Many were prosecuted.

They complained almost from the start. The company replied that the system was robust and that neither it nor the supplier could change a record without the branch knowing. In 2019, a judge examined both claims. He concluded that the first version of the system **was not remotely robust**, given the number and type of defects found [@bates2019, § 975]. And that editing transactions without the branch's knowledge **was possible**: statements to the contrary were, in his words, factually wrong [@bates2019, § 522-523].

The public inquiry, in 2025, measured the consequence. Many hundreds of people were convicted of crimes they did not commit, and many thousands were held responsible for losses that **did not exist** [@horizon2025, § 1.9].

Put that to the three questions. Nobody stole data. The system hardly ever went down. The property lost was integrity, in both of the ways Clark and Wilson separated. The internal books failed through a defect. And the match with the world, the money in the drawer, **had no accepted second pair of eyes**: when the person said "nothing is missing here", the system counted for more than they did.

Rui's share, at Ponto Firme, is the small version. The difference is that somebody believed him.

## A protection that took use away
On 19 July 2024, the company CrowdStrike distributed a content update for the security program it installs on Windows computers. The file expected 21 fields, and the program supplied 20. Reading the field that did not exist brought the operating system down [@crowdstrike2024, p. 2]. Ten days later, about 99% of the sensors were back in contact [@crowdstrike2024, p. 1].

No secret was lost, as far as the report describes. What stopped the computers was a **control**, with high privilege, updated fast because threats change fast. The same speed that protects the first two properties exposed the third. The technical path of the defect and the changes promised are in [aula:aposincidente].

Keep the question that is missing from many purchases: **if this security product fails, what stops with it?**

## Feira de Santana: when everyone can read
On 20 September 2025, the official gazette of a municipality in Bahia, Brazil, published a list linked to the suspension of a transport benefit. It carried the full names of more than 600 people together with a piece of health data. The edition stayed online for a few hours [@anpd2026, item 5.2, 7.98].

The ANPD's investigation report, from October 2026, treats the event as an incident through loss of confidentiality [@anpd2026, item 5.5]. It proposes warnings with corrective measures, among them an **assessment step before publishing** in the gazette and the preparation of impact reports [@anpd2026, item 8.21, 8.23]. It is the proposal of those who investigated. We have not read the final decision.

The case matters for one more reason. An official gazette exists so that everyone can read it. Publicity is its mission, and availability is a virtue. The flaw was using the most available channel of all for data that called for the opposite. Taking it down within hours restored the page, and not the secret.

## The more copies, the more places to leak from
The cases suggest that the properties fight. One of the fights can be measured. Suppose that, on the day you need it, each place that keeps the data has a 5% chance of being down. And that, over a year, each place has a 2% chance of being exposed. The places fail independently of one another. The numbers are invented.

There are two ways to spread. **Copying**: any single place gives the whole data back, and any single place gives it away. **Splitting**: the data becomes pieces, and a certain number are needed together to rebuild it. Adi Shamir showed in 1979 how to split data so that fewer pieces than agreed **say nothing** about it. He already saw the double gain: the scheme stays useful after accidents that destroy half the pieces and failures that expose almost all the others [@shamir1979].

```python rodar
from math import comb

DOWN = 0.05
LEAK = 0.02


def at_least(k, n, chance):
    return sum(comb(n, i) * chance**i * (1 - chance) ** (n - i) for i in range(k, n + 1))


print("arrangement       no use    exposed")
for name, k, n in (
    ("1 place", 1, 1),
    ("2 copies", 1, 2),
    ("3 copies", 1, 3),
    ("5 copies", 1, 5),
    ("2 of 3 pieces", 2, 3),
    ("3 of 5 pieces", 3, 5),
    ("5 of 5 pieces", 5, 5),
):
    no_use = 1 - at_least(k, n, 1 - DOWN)
    exposed = at_least(k, n, LEAK)
    print(f"{name:14} {no_use:9.3%} {exposed:10.3%}")
```

Read the first three lines. Each new copy brings absence down and pushes exposure up, almost in step with the number of places. It is the fight in its pure state. Now read "2 of 3 pieces". Absence fell from 5% to 0.7%, **and** exposure fell from 2% to 0.1%. The arrangement won on both sides.

The last line shows the excess: demanding all five pieces almost removes exposure and leaves the data out of reach more than one day in five.

The lesson is not that everybody should split secrets. It is that a conflict between properties is, very often, a conflict **between two arrangements**, and not a law. The price turned up elsewhere: complexity, more pieces to run, and people who know how to put the parts together at three in the morning. And the assumption of independent places is a strong one. Three servers with the same password are a single place.

## The copy that helps availability may not help integrity
Rui does not know since when the share has been wrong. The question changes the role of the copy. For an outage, yesterday's will do. For a silent error, yesterday's **brings the error with it**. You need a copy from before it.

```python rodar
PLANS = {
    "7 daily": set(range(1, 8)),
    "30 daily": set(range(1, 31)),
    "7 daily, 4 weekly, 12 monthly": (
        set(range(1, 8)) | {7 * s for s in range(1, 5)} | {30 * m for m in range(1, 13)}
    ),
}

for name, ages in PLANS.items():
    print(name, "-", len(ages), "copies")
    for found in (2, 10, 45, 200):
        clean = [i for i in ages if i >= found]
        if clean:
            back = min(clean)
            end = f"go back {back} days"
        else:
            end = "no clean copy"
        print(f"  error seen after {found:3} days: {end}")
```

The third plan keeps 22 copies, fewer than the second, and it is the only one that survives an error discovered after a month. The price is in the number on the right: going back 60 days means redoing two months of correct entries. In practice, nobody goes all the way back. The old copy serves as a **witness**, to find the right value and correct only what changed.

A rule for Ponto Firme follows: **you choose how long to keep copies by how long an error takes to be seen**, and not by the size of the disk. Celeste checks the shares every Friday. With that check, seven days would almost do. Without it, twelve months are too few.

Keeping copies for longer also charges a price in secrecy: last year's copy has the members who left. The law asks for a reason and a time limit for that. The subject is in [aula:lgpd].

## The Ponto Firme sheet, a year later
The co-operative had 6 thousand reais and three controls that added up to 9. It chose to limit reading and record share changes, for 5 thousand, and used the thousand left over for **one** restore rehearsal, instead of twelve. The numbers and the outcome are invented.

The rehearsal took place in March. The copy came back in six hours, and Duda discovered that the list of passwords needed to open it was inside the copy itself. Without the rehearsal, the discovery would have waited for the day of the next extortion. The fix cost a sheet of paper in an envelope, at two people's homes.

The change log paid for itself in May. Celeste saw a share go from 12 to 21, at ten at night, through Marli's account. It was not fraud. Two digits had been swapped. With a name and a time, the conversation took a minute.

Limited reading created the problem of the year. On the day the fabric was delivered, nobody in the cutting room could see the members' phone numbers. Rui called Duda, who sent the list **in a message**, and confidentiality was lost in the most common way: somebody helping. The team blamed no one. It created a screen with only name and phone number, for whoever is on duty.

| Property | Prevents | Notices | Brings back |
|---|---|---|---|
| Confidentiality | a screen with the minimum for each role | who read, by sample, every month | nothing does: tell people and support them |
| Integrity | limits, and a second person for large changes | Friday check | previous value, from the log |
| Availability | a sheet printed the day before the meeting | someone tests access in the afternoon | rehearsed copy, with the key kept outside it |

The team also redid the impact scores, **twice**. The first time, thinking of the co-operative. The second, of the member the data is about. The phone number on the member list scored 2 in confidentiality for the co-operative: it would be embarrassing. For a member who moved away to escape someone, the score is 3, with room to spare. The larger of the two stayed. No formula would have found that difference. It took somebody in the room who knew of the case, without saying whose it was.

That makes nine boxes, and no small co-operative fills them all in the first year. The table is there to **show the gap**. The temptation is to spend everything on the first column. In the four cases at the start of this part, the size of the harm was decided in good measure by the other two. The most instructive empty box is the one at the top right: for confidentiality there is no way back, and the money has to go in before.

# linhas
## Line 1 asks about people, and each answer has its own kind of proof
"Did someone see? Did someone change? Did someone who needed it go without?" The three look alike in form. They are very different in what can be **proved**.

- **Went without** is proved with a clock and a complaint.
- **Changed** is proved by comparing with something: another copy, another person, a sum that should agree.
- **Saw** is not proved by looking at the data. It is the same as before.

That difference has a theory, and the theory explains why the phrase "there is no evidence of a leak" says so little.

## No single execution shows that the secret is kept
Think of a system as the set of everything it can do. Each thing it does, from beginning to end, is an **execution**. Many rules can be checked one execution at a time. "The balance is never negative" is like that: find one execution with a negative balance, and the rule is broken.

Michael Clarkson and Fred Schneider show that secrecy does not work that way. To say that a part does not leak is to say that what the public sees **would be the same if the secret were different**. The sentence compares executions. They gave a name to this kind of requirement, which speaks of the set and not of each member: **hyperproperty** [@clarkson2010, p. 1157-1158]. The program below has two systems with the same possible answers.

```python rodar
from itertools import product


def quiet(secret, luck):
    return "ok" if luck else "try again"


def talker(secret, luck):
    return "ok" if secret else "try again"


for system in (quiet, talker):
    answers = {}
    for secret, luck in product((0, 1), repeat=2):
        seen = system(secret, luck)
        answers.setdefault(secret, set()).add(seen)
    every = set().union(*answers.values())
    print(system.__name__)
    print("  answers that exist:", sorted(every))
    print("  with secret 0:", sorted(answers[0]))
    print("  with secret 1:", sorted(answers[1]))
    print("  keeps the secret:", answers[0] == answers[1])
```

Show someone a single answer, "try again". It exists in both systems. Only a person who compares what happens with secret 0 and with secret 1 finds out that the second gives everything away. The example is ours, in line with what the authors describe.

::: teorema Secrecy cannot be checked execution by execution
Take a criterion that approves a system when each of its executions, seen on its own, belongs to a permitted set. No criterion of that kind approves exactly the systems that keep a secret.
:::

::: demonstracao
Suppose one exists, with permitted set $P$. The system that answers by a draw, without looking at the secret, keeps the secret. So the criterion approves it, and all its executions are in $P$. There are four: secret 0 or 1, with the answer "ok" or "try again".

Now take the system that answers "ok" when the secret is 1 and "try again" when it is 0. Its two executions are among those four, hence in $P$. The criterion approves it. But whoever sees the answer knows the secret. Contradiction.
:::

The point of the proof is that **taking away** executions from a secure system can make it insecure. The authors draw attention to this: choosing one among the options the design left open preserves ordinary rules and can destroy the secret [@clarkson2010, p. 1158-1159].

Three consequences for Monday. The **access log** shows who read, and not what could be deduced. A **test** that runs once does not verify secrecy; you have to run pairs that differ only in the secret and compare. And "we found no evidence of access" is worth something only when followed by "and we would have found it, because we record this and that".

## The secret's only sensor may be a frightened person
The program showed that looking at data does not reveal whether it has been seen. In real life, somebody sometimes knows. The scene is composite and fictional, with invented numbers.

**Tuesday, 4.22 pm.** Tainá buys timber and fittings for a furniture factory. She has worked there for seven months. A moment ago she typed her password into a page that looked like a supplier's portal. The page flickered and went back to the start. She understood at once.

Behind her there is a poster: "19 days without a dangerous click". Last month the counter went back to zero, and the name of the colleague who had clicked was read out at the general meeting. As a joke. He laughed.

Tainá changes her password, closes the computer and goes home.

**Wednesday, 11.10 am.** She tells Renan, in the coffee queue. He says: "let's go now, I'll come with you".

### What changed in 18 hours and 48 minutes

| Property | Had she told at 4.30 pm | When she told |
|---|---|---|
| Confidentiality | Close the open sessions; perhaps nothing would have left | Her account can read the folder with 340 employees' documents. The detailed log keeps 12 hours. Nobody can say that it was opened, or that it was not |
| Integrity | Nothing had changed | At 7.05 pm a supplier's bank account was changed in the register. Payment goes out on Friday: **there is time** to undo it |
| Availability | Intact | Intact |

Read the last column from top to bottom. What was secret became a doubt that can no longer be settled. What was true can still be repaired, because she spoke on Wednesday and not on Friday night. **Telling late was still worth a great deal.** It was the first thing Edmar, who is responsible for security, said to her.

Changing the password was a good reflex, and it did not close the sessions already open. She had no way of knowing. The person who knew was the one she was afraid to call.

### The poster meant well
Edmar put the poster up in March. He wanted the subject to exist on the factory floor, and not only in his office. The numbers encouraged him: known clicks fell from 14 to 1 a month. He took them to the management.

On Wednesday afternoon he looks at the other column. **Reports** of suspicious messages fell from 40 to 6. Did the clicks fall, or did people stop telling? The two numbers cannot separate the cases. The indicator he showed management improves when somebody hides.

The factory's owner has a legitimate and hurried interest: he wants to know who it was, because 340 people's documents are at stake. Tainá is two months from a permanent post. Renan, who came with her, now has his name in the case as well.

### What the studies support
**Fast reporting works.** Daniele Lain and colleagues followed 14,733 employees of one company for 15 months, with eight fake test messages for each. Almost a third, 32%, clicked on at least one. Of the reports that came in, about 10% arrived in the first five minutes and 30% to 40% within half an hour [@lain2022, p. 7, 11 of the arXiv version]. Detection by people worked. The voluntary training offered to those who slipped did **not** help: that group clicked more afterwards [@lain2022, p. 9-10]. It is a single company, and the clicks were on tests.

**Shame silences.** Karen Renaud and colleagues asked people who had caused an incident to say what they had felt. Guilt and shame were common, and the company's reaction eased them or made them worse. Among the effects the study describes is a person losing the voice to admit what they did [@renaud2021, p. 9-12 of the repository version]. It draws on 124 participants with usable answers, recruited online: accounts, and not a measure of how much is hidden.

### Edmar's decision
He does not give the owner the name that afternoon. He says what the company needs in order to act: the time, the account, what it reaches, the changed register and what is not known. If the name is needed to investigate, it will go to whoever investigates. The person will be told first. The owner is annoyed, and Edmar leaves the room with less credit than he had going in.

On Thursday the poster comes down. In its place there is one sentence: "clicked? Call extension 40. Nobody loses anything by telling". That has a price, which he accepts in writing. Somebody careless, for the third time, will be protected too. The limit he draws is a different one: slipping and telling carries no punishment. Knowing and denying it, when asked, will mean a conversation. And management has lost the only security number it understood at a glance.

Notifying the 340 people and the authority has its own rule and deadline, which this lesson shows further on. The clock does not wait for certainty about the folder.

::: exercicio The first two minutes
Somebody comes to your desk and says in a low voice: "I think I did something stupid yesterday". Write what you say and ask in the first two minutes, in order. Give also one sentence you wanted to say and swallowed.
:::
::: solucao
A defensible order: "Thank you for coming. There is still a lot we can do. What time was it, and what did you type or open? Do you have a session open anywhere? I am going to close everything now, in front of you. Does anyone else know? I will need to tell two people what happened, and I will tell you who they are before I speak to them." Sentences swallowed: "why didn't you come yesterday?" and "there was training on this".

**Marking, from 0 to 5.** Thanks before asking (1). Asks for time and reach, which are what allow action (1). Acts in front of the person (1). Says who will be told, without promising total secrecy (1). Recognises the swallowed sentence and why it would cost the next report (1).
:::

**One step up.** A principal designs for the late report: a detailed log of 12 hours assumes that people tell on the same day. Management can look back at last month. The name was read out at the general meeting, everybody laughed, and nobody on the board said a word. That was where the factory lost its 18 hours.

## "It will come back one day" is not a promise
Availability has the opposite trap. Bowen Alpern and Fred Schneider separated two kinds of requirement. In a **safety** requirement, in the technical sense, something bad never happens; if it does, there is a moment that shows it, and it cannot be undone. In a **liveness** requirement, something good eventually happens; and you can never say, looking at what has happened so far, that it failed, because it may still happen [@alpern1985, p. 181-182].

"The system will answer" is of the second kind. On the day of the general meeting, with the room full, nobody can prove that the promise was broken: it may answer tonight. Add a deadline, "it answers within ten seconds", and it changes kind. In the eleventh second, there is a fact.

Clarkson and Schneider make the same observation about availability: the maximum response time is a requirement that can be checked in each execution, and the **mean** can only be checked in the set [@clarkson2010, p. 1188]. That is why a contract with an average leaves the meeting with nothing to complain about. Deadlines and service targets have their own lesson in [aula:sla].

The same authors leave a warning for people who like tidy tables: the three properties **are not independent**, and there is no formalisation that deals with all three at once. Denying the reading of a value can be described as confidentiality or as unavailability [@clarkson2010, p. 1188-1189].

```svg alt="Three rows: went without is proved with a clock; changed is proved by comparing with another source; was seen leaves no mark on the data and calls for comparing executions" legenda="The same sheet, three kinds of proof. The last row explains why the phrase no evidence of a leak says so little."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="14" y="14" width="128" height="70" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="78" y="55" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">Went without</text><path d="M146 49L197.0 49.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M206 49L197.0 43.5L197.0 54.5z" fill="#facc15"/><rect x="210" y="14" width="176" height="70" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="45" font-size="15" text-anchor="middle" fill="#e6edf3">look at the clock</text><text x="298" y="67" font-size="15" text-anchor="middle" fill="#e6edf3">one fact proves it</text><rect x="14" y="98" width="128" height="70" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="78" y="139" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Changed</text><path d="M146 133L197.0 133.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M206 133L197.0 127.5L197.0 138.5z" fill="#6aaeff"/><rect x="210" y="98" width="176" height="70" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="129" font-size="15" text-anchor="middle" fill="#e6edf3">compare with</text><text x="298" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">another source</text><rect x="14" y="182" width="128" height="70" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="78" y="223" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">Was seen</text><path d="M146 217L197.0 217.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M206 217L197.0 211.5L197.0 222.5z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M146 217L206 217"/></circle><rect x="210" y="182" width="176" height="70" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="213" font-size="15" text-anchor="middle" fill="#e6edf3">data looks the same;</text><text x="298" y="235" font-size="15" text-anchor="middle" fill="#e6edf3">compare worlds</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#a9b7c6">from top to bottom, proof gets harder</text></svg>
```

## What checks integrity, and what only seems to
A checksum answers "is this file the same as yesterday's?". It is useful against changes in transit and against a faulty disk. It does not answer "is this file **right**?". If the wrong share was saved by the program, its checksum is perfect. A chained log, in which each line protects the one before, has the same limitation: it guarantees that nobody has touched the lie.

Four checks, from the weakest to the strongest, in this lesson's order:

1. **Form.** The share is a positive number. It catches a slip of the finger, and does not catch 100 instead of 10.
2. **Relation.** The sum of the shares equals the total recorded in the minutes. It catches Rui's share, if the total comes from somewhere else.
3. **Change.** A share does not grow tenfold in a day without a request attached. It catches what is possible and odd.
4. **World.** Rui confirms his share. It is the only one that looks outside.

The first three belong to the computer and cost little. The fourth costs people's time, and so it is used by sample, or you let each person see and challenge their own data. Showing data to the person it is about is both a right of theirs and the best detector the co-operative has.

In larger systems, the same idea becomes architecture. A thesis from the Federal University of Campina Grande proposes adding to the publish and subscribe pattern dedicated pieces to control access, **check the integrity of data and programs** and keep keys, and tries it out with household energy meters [@silva2019]. The list shows the price: to have two properties, the design gained three pieces that need to be up.

## The system's score is three scores
The correction to Duda's report was to replace the average with the highest score. The rule applies to each property: the system inherits, in **each one** of the three, the highest impact among the information it keeps [@fips199, p. 4]. The result is a trio, and not a number.

::: teorema The average punishes those who keep little and absolves those who keep a lot
A system keeps one piece of information with high impact, 3, and $n$ with low impact, 1. The average is $\dfrac{3+n}{1+n}$, which falls to 1 as $n$ grows. The maximum is 3 for any $n$.
:::

::: demonstracao
$\dfrac{3+n}{1+n} = 1 + \dfrac{2}{1+n}$. The fraction shrinks with each piece of information added and becomes as small as you like. The maximum of a set does not shrink when you add elements.
:::

By the average, the cheapest way to lower the protection demanded for the balance would be to register more menus. An indicator that improves when nothing has improved is wrong, however correct the arithmetic.

The maximum has a cost too. It treats the system of menus and balances as critical throughout. And it hides the **sum**: a thousand low-impact addresses, together, may become a high-impact list. The Brazilian regulation recognises this when it puts "large-scale" data among the criteria for relevant risk [@anpd2024, art. 5, VI]. A score per item, on its own, does not see the aggregate. Ask: **what could someone do with all this together?**

In the financial sector, the requirement is written with the three words. A resolution of Brazil's National Monetary Council says that the cyber security policy must seek to ensure the confidentiality, integrity and availability of data and systems, and that the institution must verify that the cloud supplier ensures all three **and recovery** [@cmn4893, art. 2, 12]. The fourth word is a good addition. It turns a quality into an act you can ask to see.

## Write the requirement so that someone can fail it
Scores from 1 to 3 choose where to work. They do not say when the work is finished. For that, each score of 3 becomes a sentence with a measure. How to write such scenarios is in [aula:atributos]; here are three, for the balance of the shares.

| Property | Vague sentence | Sentence that can be failed |
|---|---|---|
| Confidentiality | "restricted access" | only the treasurer and the member herself read a balance; in the March list of reads, with 20 drawn, none is by anyone else |
| Integrity | "reliable data" | every change has an author and a time; the sum of the shares agrees with the minutes every Friday; an error planted on purpose is found within 7 days |
| Availability | "high availability" | at the general meeting, 10 seconds per query; on any other day, back within 8 hours, losing at most one day of entries |

Read the second row. **Planting an error** in a test environment, or by agreement with the treasurer, is the rehearsal that integrity lacks. Almost everybody has heard of testing whether the copy comes back. Few people test whether anyone would notice.

The confidentiality sentence is the weakest of the three, and the theory in this part explains why. It checks **recorded reads**. It does not reach the photo of the screen, or what can be deduced from what is public. Write that limitation next to it.

## Line 5, and the order of repair
"Copied, locked, asked for money." The incident took all three. Repair does not happen in all three at once, and the natural order misleads. All the pressure is on availability: the room is full. But restoring without knowing when the intruder came in may bring back what they left. And restoring over the top erases what would tell the story.

A defensible order, ours: (1) **stop** what is still leaving or changing, even if that takes use down; (2) **serve by hand** those who cannot wait; (3) **choose the copy** by when the error or the intruder came in, and not by which is newest; (4) **check** a sample against an outside source; (5) **tell** the people whose data went out, without waiting for the other steps to end. Step 5 is usually left to last because nobody is complaining about it yet.

# quebre
## Protecting one may break another
Duda's average went wrong by joining properties that do not mix. The next mistake is treating them as allies. Each control pushes one up and, often, another down.

| Control | Helps | May hurt | Sign that it did |
|---|---|---|---|
| Sign-in with more steps | confidentiality | availability | people who leave the screen open |
| Encrypting the disk and the copies | confidentiality | availability | nobody knows where the key is |
| More copies | availability | confidentiality | a copy forgotten at a supplier |
| Keeping copies for years | integrity | confidentiality | data on people who asked to leave |
| Logging everything | integrity | confidentiality | the log became the best target |
| A check by two people | integrity | availability | a queue on Friday afternoon |
| Stopping at the first odd sign | integrity | availability | service halted by a false alarm |

The table is ours. The encryption row has support in an official document. The European guidelines on data breaches give the loss of the key, for well-encrypted data, as an example of **loss of availability**. If there is no copy, the loss is permanent [@edpb2022, p. 8]. The best padlock in the world, without its key, does the attacker's work.

```svg alt="Triangle with secret, truth and use at the corners; on each side, examples of controls that help one and hurt the other" legenda="Pick a side and read what is written on it: they are controls that are good for one end and dangerous for the other."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M200 74L88 206M200 74L312 206M112 226H288" stroke="#a9b7c6" stroke-width="2.5"/><rect x="120" y="30" width="160" height="44" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="58" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">Secret</text><rect x="14" y="206" width="104" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="234" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Truth</text><rect x="282" y="206" width="104" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="334" y="234" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">Use</text><rect x="26" y="112" width="124" height="50" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="88" y="133" font-size="15" text-anchor="middle" fill="#e6edf3">copies for years;</text><text x="88" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">log everything</text><rect x="250" y="112" width="136" height="50" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="318" y="133" font-size="15" text-anchor="middle" fill="#e6edf3">lost key;</text><text x="318" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">more copies</text><rect x="126" y="176" width="148" height="28" rx="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="195" font-size="15" text-anchor="middle" fill="#e6edf3">stop on alarm</text><text x="200" y="278" font-size="15" text-anchor="middle" fill="#a9b7c6">each side is where a repair can hurt</text></svg>
```

## Breaking the glass: the exception that became routine
The most studied clash happens in hospitals. A person arrives unconscious. The record is protected, and whoever is on duty is not on the list. Denying access hurts. Opening it to everyone hurts too.

Ana Ferreira and colleagues, in Portugal, described the way out that many adopted, called **breaking the glass**. The system lets through someone who would not have the right, warns that the action is exceptional, asks for the reason and records it. They put it into a university hospital where more than 500 doctors use the system every day [@ferreira2006]. It is a clever exchange: availability wins on the spot, and confidentiality is settled afterwards.

"Afterwards" is where it breaks. Lillian Røstad and Ole Edsberg read the logs of a hospital with that mechanism. The exceptions were **so frequent and widespread that they could not be called exceptions**. The log grew huge, the reasons came from a ready-made list or said nothing, and checking for misuse was not feasible [@rostad2006]. The glass was broken all day long.

Read the finding as design, and not as blame. If many people need the exception, the **rule** is wrong: a role, a shift or a team is missing from the list. The authors draw that conclusion, and use the well-written reasons as a clue to what should change in the rule.

Ross Koppel and colleagues went to see what happens when there is no glass to break. They observed and interviewed hundreds of people who work in healthcare. They found dozens of ingenious ways round the access rules, used by professionals who wanted to give care [@koppel2015]. A control that prevents the work does not produce security. It produces a parallel path, with no record.

::: exemplo Four questions before installing an exception
1. How many times a day should it be used? Write the number down **beforehand**. 2. Who reads the log, on which day, and how many lines can they read? 3. What happens when use goes past double the forecast? The right answer is usually "we change the rule". 4. Does the person whose data was opened find out?
:::

## Open or closed when it breaks
Every control fails one day. The design question is which way. A door that **fails open** lets people through. One that **fails closed** locks. In a fire, the corridor door should open. On the vault, it should lock.

There is no general answer, and that is why it has to be written down. At Ponto Firme: if the sign-in service goes down on the day of the general meeting, should the voting figures appear for those already in the room? Probably yes, on a sheet printed the day before. And the screen for changing shares? No. **The same outage calls for opposite answers for reading and for changing.** Those who do not decide beforehand leave the decision to a programming library.

The NIST guide for industrial systems reasons in this way. It gives as an example the delay that encryption adds to each message, says to check whether it harms the operation, and asks for a compensating control when the equipment cannot support what is recommended [@nist80082, p. 227].

## The encryption that blinded the watcher
An American case shows a door that failed open without anyone knowing. In 2017, personal data of at least 145.5 million people was exposed at the credit company Equifax. The audit office of the United States Congress heard the company and retraced the steps [@gao2018].

Equifax had a device that inspected network traffic for signs of intrusion. To look inside encrypted connections, it depended on a digital certificate. The certificate **expired about ten months before** the breach and was not replaced. The device stayed on, and encrypted traffic began to pass **without inspection**. The intruders ran commands and took data out over an encrypted connection. When someone replaced the certificate, the signs appeared [@gao2018, p. 14].

Three readings.

- **Encryption protects whoever is talking, whoever they are.** The same mechanism that keeps the customer's secret keeps the intruder's. Inspecting solves one problem and creates another: a point where everything is opened. It is a choice, and not a fault on one side.
- **The control did not go down; it stopped having an effect.** Had it blocked the traffic, someone would have complained the same day. It failed open, in silence. For that kind of failure, the design question is another one: **who notices that the control is not controlling?** A false signal, sent every week on purpose, gives the answer.
- **The sound log told what was lost.** The records of the actions were neither erased nor damaged, and with them the company reconstructed the commands and the data taken [@gao2018, p. 14-15]. The integrity of one piece made it possible to measure the loss of confidentiality in another. Without it, the notice to the people affected would be a guess.

The auditor also points to failures in separating databases and to passwords stored unencrypted [@gao2018, p. 16]. The certificate does not explain the whole case. It explains the **delay**.

## Updating takes it down; so does not updating
The most common conflict appears in no security drawing. Every fix installed interrupts something, and the people using it ask you to wait.

In England, the digital health authority warned in March and April 2017 that a fix had to be applied. On 12 May, WannaCry arrived. The national auditor found that **all** the infected organisations had systems that were unpatched or unsupported, and that all could have protected themselves with relatively simple action [@nao2017, p. 6, 10]. At least 80 of the 236 hospital trusts were affected; 34 were infected, and 46 suffered disruption without infection [@nao2017, p. 11]. Some of these switched systems off as a precaution.

It is tempting to read carelessness. The report shows another layer. Part of the equipment, such as scanners, had an old system built in that the hospital could not update on its own, and suppliers' support was often poor [@nao2017, p. 18]. Stopping a scanner for an afternoon is visible harm, with a first name and a surname. The attack is a maybe.

The exchange, in one sentence: **a small and certain loss of availability now, against all three properties, uncertain, later**. Whoever decides with the waiting room full always chooses later. Two ways out take the decision away from the heat of the moment. One is to agree the downtime window **beforehand**, on the calendar, as you agree the cleaning. The other is to accept that certain machines do not get updated and to separate them from the network, which the report also names as a possible protection [@nao2017, p. 18].

## Two correct models that together stop everything
The fight between secrecy and truth has a pure form, known since the 1970s. The military model arranges people and papers in levels. So that the secret does not come down, nobody reads above their level, and nobody writes below it [@clark1987, p. 185-186]. Kenneth Biba turned the model upside down to protect integrity: what is less trustworthy must not contaminate what is more trustworthy [@clark1987, p. 191]. In other words, nobody reads below, and nobody writes above.

::: teorema With the same levels, one corridor is left
If a system uses the same scale of levels for secrecy and for integrity, and applies both rules to everyone, each person can read and write only at their own level.
:::

::: demonstracao
Let $s$ be the person's level and $o$ the paper's. To read, secrecy demands $o \le s$, and integrity demands $o \ge s$. So $o = s$. To write, secrecy demands $o \ge s$, and integrity, $o \le s$. Again, $o = s$.
:::

Nothing circulates. Availability, which neither model mentions, is the one that pays. The way out is not to choose one of them. It is to see that secrecy and trust are **different scales**: a rumour may be top secret and not trustworthy at all; the price list is public and has to be right. Ponto Firme does this without theory when it gives separate scores to each column.

Clark and Wilson went further. They noted that, in Biba's model, turning raw data into trusted data would depend on someone outside the system, and that this does not work where data entry is the main task [@clark1987, p. 191]. A company lives on receiving data of low trust and **checking it**. The check is the centre, and not the exception.

## The secret that protected the error
So far, the conflict has been between well-meaning people. There is a worse use. The word "confidential" also serves to hide the fact that integrity was lost.

The supplier of the Horizon system kept logs of known errors. In 2016, the people accused asked for those logs, by their correct name. The answer from the Post Office's solicitors was that they had not set out facts about defects and that, for that reason, showing such documents, **"if they exist"**, was neither relevant nor proportionate [@bates2019, § 575-576]. The judge wrote that the claim of irrelevance was wrong and had no rational basis, and that the "if they exist" was disturbing: the logs did exist [@bates2019, § 577].

Notice the circle. To see the proof of the defect, you first had to prove the defect. The side with access to the information was the side that gained from the doubt.

A design rule follows. **The log of errors in a piece of data should be readable by whoever answers for that data.** At Ponto Firme, Rui sees every change to his own share, with time and author, without asking anyone. If there is ever a reason to hide a part, the sheet says which, who decided and where to appeal. Lundgren and Möller's question comes back with force: secure for whom?

## The postponement that cost the library
[aula:ameaca] tells how the British Library left the second factor out of its internal domain, for practicality and cost. What matters here is what was lost, and at what pace.

The attackers copied about 600 gigabytes, almost half a million documents: **confidentiality**. They encrypted and **destroyed** servers, which the authors of the report name as the harm that weighed most: **availability**. The library had secure copies of its digital collections, and had **nowhere to restore them**. Some of the older programs could not come back, for lack of a supplier or because they do not work in a secure environment [@britishlibrary2024, p. 2, 7-8]. And each set of data had to be validated before coming back: **integrity** [@britishlibrary2024, p. 7].

Two controls worked. One database specially protected by encryption was not compromised, as far as is known. And no card data leaked, because the rule forbade **keeping** it [@britishlibrary2024, p. 7]. The second is the cheapest of all confidentiality controls: not having the data.

The sentence that sums up the case for a recovery plan: **a copy of the data is not a copy of the place where it works**.

## What Brazilian law asks for, and when
The data protection law uses neither the word confidentiality nor the word availability. It describes. Whoever handles data must protect it from unauthorised access and from **accidental or unlawful** situations of destruction, loss, alteration and communication [@lgpd2018, art. 46]. Destruction and loss are availability. Alteration is integrity. The law was never only about leaks.

The ANPD regulation gave the names and the clock [@anpd2024]:

- **What an incident is.** A confirmed adverse event that violates the confidentiality, integrity, availability **or** authenticity of personal data (art. 3, XII).
- **When to give notice.** If it can significantly affect people's rights and involves at least one criterion: sensitive data; data on children, adolescents or older people; financial data; authentication data; data under secrecy; or large-scale data (art. 5). The text includes among significant effects **preventing the use of a service** (art. 5, § 1).
- **To whom and by when.** To the ANPD and to the people, within three working days of learning that personal data was affected (arts. 6 and 9). Small organisations have twice as long in both cases (arts. 6 and 9, § 6).
- **What to keep.** A record of every incident, **including those not notified**, for at least five years (art. 10).

Read the second item with the co-operative's incident 3 in mind. The system went down at the general meeting, nobody saw anything, nothing changed. It is an incident, because availability was lost. Does it need notice? The figures were shares, financial data, and the vote was put off. The Ponto Firme sheet did not even ask the question. It only thought of it for incident 1.

The European guidelines, read here in a version already replaced, point the same way: a temporary loss of availability is also a breach, and whether you give notice depends on the effect on people [@edpb2022, p. 8-9]. This section explains the rule, and does not replace legal advice for a case.

## Where the trio fails people
**Who counts as affected.** The FIPS impact table measures harm to the organisation, to assets and to individuals, in that order [@fips199, p. 2]. At the Post Office, the organisation was receiving money that was not missing. By its own table, low impact. Always ask for the three scores **twice**: for the co-operative and for the person the data is about.

**Who has to prove it.** When integrity fails, somebody carries the doubt. If the house rule is "the system is right until proved otherwise", the doubt falls on whoever has least access to the evidence. A fair rule gives the person the record of changes and a channel that somebody reads.

**Harm without loss.** Using accurate, secret and available data to shut someone out of a service appears in none of the three columns. It is a problem of purpose, and another part of the law deals with it.

# agora
## Exercises
The difficulty rises. Try before you open the solution.

::: exercicio 1. Name the loss
For each case, say which property was lost and what the first repair is. (a) A school sends the right report to the wrong family. (b) A server's clock is an hour slow, and attendance goes into the day before. (c) The key to an encrypted file was wiped with the computer of someone who left. (d) A program shows yesterday's balance, with today's date.
:::

::: solucao
(a) **Confidentiality.** Asking for it back helps little. The first repair is to tell the exposed family and to check the recipient before the next message. (b) **Integrity**, by accident. Correcting the clock does not correct the past: mark the interval and redo it. (c) **Availability**, permanent if there is no other copy of the key. The real repair comes earlier: a key kept in two places, with a test. (d) **Integrity.** The number was true once. The claim "today's balance" is false. Showing the time of the data repairs more than speeding the system up.
:::

::: exercicio 2. The trio of scores
A system keeps three pieces of information, with scores for confidentiality, integrity and availability: machine schedule (1, 1, 2); member list (3, 2, 1); notice board (1, 1, 1). (a) Give the system's score. (b) The list moves to another system. What is the new score? (c) What does the sum not show?
:::

::: solucao
(a) The highest in each column: **(3, 2, 2)**. No single piece of information has that trio. The system needs more than each one. (b) **(1, 1, 2)**. Separating lowered the demand on two properties without lowering any score. (c) The other system is now worth (3, 2, 1) and needs an owner. And somebody will copy the list back to the notice board, "to make things quicker". The sum assumes that data stays where it was put.
:::

::: exercicio 3. How long to keep
A wrong share takes up to 45 days to be noticed, because the check is monthly and sometimes late. The co-operative keeps 30 daily copies. (a) What happens with an error noticed on day 45? (b) Give two different fixes. (c) Which of them also improves confidentiality?
:::

::: solucao
(a) All 30 copies already contain the error. There is no witness. (b) Keep one copy a month, besides the daily ones; or check every week, so that the error is seen within 7 or 8 days, inside the 30. (c) The second. It allows you to keep **less** for less time. Early detection is the rare control that helps all three at once. The price is Celeste's time, every week.
:::

::: exercicio 4. Four pieces
Use the program's chances: each place has a 5% chance of being down on the day and 2% of being exposed in the year, independently. (a) Work out the chance of not being able to use the data and the chance of exposure for "2 of 4 pieces". (b) Compare with "2 of 3". (c) Which assumption would you attack first?
:::

::: solucao
(a) No use: at most one place standing. $0.05^4 + 4 \times 0.95 \times 0.05^3 \approx 0.048\%$. Exposure: at least two exposed. $1 - 0.98^4 - 4 \times 0.02 \times 0.98^3 \approx 0.234\%$. (b) "2 of 3" gives 0.725% and 0.118%. The fourth piece improves use fifteen times and doubles exposure. Neither wins on both sides.

(c) Independence. If all four pieces are with the same supplier, under the same administrator account, one password exposes them all, and one unpaid bill takes them all down. The sum becomes that of the single place, with four times the work.
:::

::: exercicio 5. Promise in a way that can be held to account
(a) "The system will be available during the general meeting." (b) "The mean response time over the month will be at most two seconds." (c) "Every request will be answered." For each promise, say whether it is possible to point to the moment it was broken. Rewrite the ones that do not allow it.
:::

::: solucao
(a) Only after agreeing what "available" means. Rewritten: "between 7 pm and 10 pm, every query answers within ten seconds". The first eleven-second query breaks it. (b) There is no moment: the mean belongs to the month. A one-hour request fits inside it. Add a maximum or a percentile, with the period. (c) It is pure liveness: no moment refutes it. Add a deadline.

No rewriting is right without the person who uses it. Are ten seconds good enough for voting? Ask Marli.
:::

::: exercicio 6. The glass and whoever checks it
A hospital records 200 exception accesses a day. One person checks 20, drawn at random. Suppose two improper accesses a day. (a) What is the chance of catching at least one in a day? (b) A basic filter sets aside 30 suspicious accesses, such as same family or same department, and gathers 80% of the improper ones there. The person checks 20 of those 30, drawn at random. What is the chance now? (c) What improves things more than the filter?
:::

::: solucao
(a) Each improper access is drawn with a chance of 10%. The chance of both escaping is $0.9^2 = 0.81$, treating the draws as independent. At least one is caught on **19%** of days. (b) Each improper access is caught with $0.8 \times 20/30 \approx 0.533$. The chance is $1 - 0.467^2 \approx$ **78%**. (c) Reducing the 200. If 150 come from a department that should be on the list, change the list. That leaves 50, and one person checks almost half with no filter at all.

The filter has a cost the sum does not show: it also points at people who looked up their own father for a good reason. Whoever checks has to begin by asking, and not by accusing.
:::

## A script for the next incident
It fits on one page and works while the room is still full.

1. **The three questions, with times.** Who saw, what changed, who went without. Write "we do not know" when that is the case.
2. **Who has no alternative?** One person serves those first, by hand.
3. **What is still leaving or changing?** Decide in writing whether it is worth taking use down to stop it.
4. **Since when?** The answer chooses the copy. With no answer, treat the newest as suspect.
5. **Was personal data affected?** If so, note the time you learned of it. The three-working-day clock has started.
6. **Who tells the people, and what?** What happened, to which data, what to do now.
7. **Afterwards.** One line per property: what was lost, what came back, what does not come back.

## A qualifying case: the Vale Verde laboratory
The Vale Verde laboratory, fictional, processes tests for 40 health centres. On **Friday, at 6 am**, the screens show a demand for money. There are 1,400 results in the queue; 60 are for patients who cannot wait for the weekend.

- **Yesterday's** copy comes back in 10 hours. Nobody has checked it.
- The copy from **9 days ago** was checked last week and comes back in 6 hours.
- The logs show a strange access **12 days** ago.
- Three doctors rang in the past week to complain of results "that do not fit". The office replied that the system was right.
- The analysers keep the last **15 days** of measurements in their own memory.
- The group says it copied everything and shows ten real names.
- Management wants "everything up by 6 pm" and asks that nobody mention a leak "without confirmation".
- The laboratory does not count as a small organisation.

**Task.** Say what was lost and how certain you are. Choose the copy. Put the first 24 hours in order. Say when the notification deadline falls and what can be said. Write the sentence for the three doctors.

::: solucao
**What was lost.** Availability: certain, visible. Confidentiality: very likely. Ten real names show access; its extent is unknown. Integrity: **a serious suspicion, and the most dangerous one**. The three calls came after the strange access and were dismissed with the Post Office's sentence. A swapped result can hurt someone today.

**The copy.** Both are from **after** the access 12 days ago. The 9-day copy was "checked", and you need to know how: opening it is not checking it. Neither can come back as the truth. The 9-day copy comes back first, read-only, because it is quick and serves for comparison. The analysers' memory covers 15 days, starts before the access and is the only outside witness. Copy it **now**, before use wipes the older measurements.

**The first 24 hours.** (1) Isolate the network and preserve a copy of the current state. (2) Copy the analysers' memory. (3) The 60 urgent ones: result read on the analyser, checked by two people, given by phone, recorded on paper. (4) Ring the three doctors and redo those tests. (5) Restore the 9-day copy in a separate environment. (6) Compare a sample with the analysers, starting with the days after the access. (7) Tell the 40 health centres that results from the last 12 days are being checked. "Everything up by 6 pm" fits in the hours and does not fit in safety.

**The deadline.** The laboratory learned on Friday that personal data had been affected: unavailable, for certain. It is health data, sensitive, and on a large scale. Three working days counted from Monday end on **Wednesday**, with no public holiday in between. The exact count is for the legal team to confirm. There is no need to wait for proof of the copying: the loss of availability is already an incident. What can be said: "we lost access; there are signs that data was copied; we are checking whether results were altered". Management's phrase, "without confirmation", applies to what is not known, and not to keeping quiet about what is.

**The sentence for the doctors.** "You warned us, and we replied that the system was right without checking. We are redoing those three tests now. Until then, please treat results since the 3rd as unconfirmed and ring us on this number."

**Another defensible answer.** Restore yesterday's copy in a separate environment, because it has more data to compare with the analysers. It costs four more hours. Putting it into use without comparison is not defensible.

**Marking criteria (10 points).** Puts integrity at the centre, starting from the calls (2). Notices that both copies are later than the access (2). Uses the analysers' memory as an outside source and preserves it early (1). Serves the 60 by a route that does not depend on the system (1). Separates certain, likely and suspected (1). Counts the deadline and does not wait for proof of the leak (2). Speaks to those who warned (1). Loses 3 for putting yesterday's copy live at 4 pm and declaring the incident closed.
:::

## A research project that fits in a term
**Question.** In incidents announced by Brazilian public bodies, which property does the notice say was lost, and which do the facts described show?

**Method.** Gather 60 public incident notices. Two people, without talking to each other, mark for each one: the property **declared**, the property **described** and the repair announced. Agreement between the two is measured before any conclusion.

**Data.** The difference between the two columns. The hypothesis is that integrity is the most absent: described and not declared, or not mentioned at all.

**Threats to validity.** You only see those who gave notice. The notice is written by someone with an interest in it. And a short text may omit things for lack of space.

**What would change the conclusion.** Equal columns. The organisations would be naming well what they lose, and the problem would lie elsewhere.

# lembrar
## What is firm, what is reasonable and what is missing
**Firm.** Secrecy is not verified by looking at one execution at a time. A promise without a deadline cannot be refuted. The average of scores falls when you add unimportant information. Splitting data can improve, at the same time, what copying forces you to exchange. These are deductions, with the assumptions written down.

**Reasonable, with studies.** Attacks on hospitals reduce care, and those already admitted seem to pay more. Measures taken after a breach appear together with slower care. Access exceptions become routine when the rule does not keep up with the work. These are specific contexts, almost all in healthcare and in rich countries.

**Weak or missing.** We did not find in this search a study that measures how much silent integrity error exists in ordinary systems, or how long it takes to be seen. The British Post Office shows that it can be decades. It is the property with least data, and that fits its nature: those who did not notice do not report.

There is data on another question, that of repetition. A dissertation from the University of Brasília used an American database of breaches and estimated the time to the next incident, by sector. Critical sectors have shorter intervals [@santos2025]. The database counts **disclosed** breaches, almost always exposure of data. Once again, what gets measured is the first column.

## The debate that goes on
**Trio, quartet or something else?** The Brazilian regulation uses four properties. The American government keeps three and holds authenticity inside integrity. Lundgren and Möller would replace the list with a relation: appropriate access, for someone [@lundgren2017]. Samonas and Coss would widen all three [@samonas2014]. For Monday's work, the difference is smaller than it looks, as long as the sheet says **which** list it uses and **for whom** the loss was measured.

**Which comes first?** The honest interview answer is "it depends on the data and the harm". The complete answer adds "and on the moment". In the minute of the emergency, availability. The following week, integrity. Confidentiality, once lost, only asks for honesty with those who were exposed.

**One theory for all three?** Clarkson and Schneider record that there was no formalisation, in 2010, that dealt with the three together, and that they are not independent [@clarkson2010, p. 1188-1189]. We have not checked whether someone produced one later. If you need the answer, start with those who cite them.

## Three open questions and how to investigate each
**How long does a silent error live?** *Method:* in a system with a complete log, take a year of manual corrections and measure the distance between the error and the correction. *Data:* days, by type of field. *Threat:* only discovered errors get in. *What would change the conclusion:* half the errors found on the same day; long-lived copies would lose their reason.

**Does the security repair slow the service?** Choi and colleagues saw the association, without seeing the measures [@choi2019]. *Method:* record the date and type of each new measure and compare service times before and after, in units that received it on different dates. *Threat:* the measure arrives together with other changes. *What would change the conclusion:* no delay in units that rehearsed the measure with the people who give care.

**Does early notice do good or harm?** Giving notice on the third day, with little certainty, lets people protect themselves and may frighten them for nothing. *Method:* compare what people did after early, vague notices and after late, precise ones. *Threat:* incidents differ in severity. *What would change the conclusion:* nobody acting on any notice, which would change the question to "what help to offer".

## Take this into Monday
1. Take the last five incidents and answer the three questions for each one. Count the columns.
2. Ask to see a backup **come back**. Note the start time and the end time.
3. Ask how long an error could have been in your most important data without anyone noticing. Compare it with how long you keep copies.
4. Find the most used access exception. Who reads its log?
5. Choose one screen for reading and one for changing. If sign-in goes down, what does each one do?
6. Find out who counts the hours when personal data is affected. If nobody does, it is you until further notice.

## When the trio does not help
To decide **whether** a piece of data should exist, it is no use: start with the purpose. For physical risk, put people's safety above all three. For comparing organisations, it misleads, because those who measure better report more. And for an event's shopping list, the whole sheet is an exaggeration: a copy and a person who checks will settle it.

Once the lost property is found, the next step is usually to reduce who can read and who can change. That is the subject of [aula:menorpriv].
