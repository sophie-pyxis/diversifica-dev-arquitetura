# ideia
## "Minimum" means three things, and meetings tend to mix them
When Tiago, Lia and Sônia say "the minimum", each hears a different word. The **floor** is what the law or common sense does not allow to be missing. The **start** is the first version of something that will grow. The **balance point** is the right amount for the size of the school, which may stay that way for years.

The three lead to different decisions. The floor is not negotiable for lack of time. The start needs a rule that says when to grow. The balance point needs a rule that says when to **shrink**. A project that calls everything "minimum" tends to treat the floor as a start, and leaves for later the very thing that could not wait.

::: definicao Minimum viable governance, in this lesson
A set of agreements about a few datasets in which three conditions hold at once. **It covers the floor**: no dataset able to hurt someone lacks an owner and an access rule. **It fits**: the people who exist can carry it out, in the time they have. **Nothing is spare**: removing any item would leave a failure that someone would feel.
:::

The definition is the lesson's own. The word "viable" lives in the second condition, and "minimum" in the third. Notice that the first does not depend on the other two. If the floor does not fit in the time available, the right answer is to hold less data, and not to take worse care of what you hold.

## To govern is to decide who decides
Vijay Khatri and Carol Brown separate two things that get confused. To manage is to take and carry out decisions. To govern is to define **which decisions must exist and who takes them** [@khatri2010]. Breno, when he updates a telephone number, manages. The school, when it agrees that only Breno and Sônia open the enrolments spreadsheet, governs.

Their article organises the subject into five domains: principles, quality, metadata, access and life cycle. It is worth placing the school's four agreements beside them.

| Khatri and Brown's domain | The school's agreement | Is it covered? |
|---|---|---|
| Principles: what the data is for and who is accountable | Owner | In part |
| Metadata: what the data means | Definition | Yes |
| Access: who may see and use it | Access | Yes |
| Quality: is the data fit for use? | Check | Yes |
| Life cycle: how long to keep it | None | **No** |

The fifth domain was left out of the four agreements, and it is honest to say so. Does the school keep the record of someone who left six years ago? As long as the answer is "I don't know", there is a risk without an owner. This lesson's proposal is not to create a fifth agreement, but to hang a question on the first: **the owner also says when to delete**. The safe way to do that is in [aula:revisaodados].

Brazilian research shows that the split into five is not sacred. In a dissertation defended at the Catholic University of Brasília, Nirian dos Santos started from the five domains, listened to two companies that were mature in the subject and ended with four, because metadata and access appeared together in decisions [@santos2016, p. 56]. Two cases do not overturn a model. They remind us that the list is there for asking questions.

## Small is not large, shrunk
Almost everything written about data governance was born in enormous companies. Kristin Weber, in her thesis at St. Gallen, builds a reference model for global corporations, with their roles and committees [@weber2009]. She and her colleagues defend an idea that plays in the school's favour: there is no single design, and the right one depends on the organisation's strategy, structure, sector regulation and way of deciding [@weberotto2009].

The thesis adds a useful admission. Size appears among the conditions that influence the design, but the science of the time had little to say about how each condition acts [@weber2009, p. 50].

And what happens when one of these models is taken to an organisation with ten staff? Carolyn Begg and Tom Caira ran the test in Scotland. They chose the simplest model they could find, that of Khatri and Brown, and worked with ten organisations of fewer than 30 people, the voluntary sector included [@begg2012, p. 7]. The result deserves a slow reading.

- All of them recognised that their systems were too open to internal abuse, and that they relied on trusting people to make up for it [@begg2012, p. 9].
- None had documented what its data meant. The meaning passed by word of mouth [@begg2012, p. 9].
- The model's terms made no sense to them. "Metadata" was not understood even after it was explained [@begg2012, p. 9].

The authors conclude that even the simplest model did not suit small organisations [@begg2012, p. 12]. These are ten cases in one region, with the researchers acting as consultants. Even so, the finding guides two choices in this lesson. The agreements have names anyone understands: owner, definition, access, check. And access comes first, because it was the hole that all of them could already see.

## In a small house, the roles fit in fewer people, and the decisions are the same
A large company's model spreads governance over a sponsor, a committee, an owner, a steward and a technical team. Anyone reading the list in a school with two people available concludes that it is not for them. The mistake lies in counting chairs, when what matters is counting decisions.

| Decision that must exist | In a large company | At the school |
|---|---|---|
| How much time and money to give | Sponsor | The board, once a year |
| Settling conflicts | Committee | Sônia, in the 40-minute meeting |
| What the data means and who sees it | Data owner | Sônia, for enrolments; Lia, for donations |
| Keeping it right day to day | Steward | Breno |
| Applying access in the system | Technical team | Breno |

Two rows end in the same name: Breno corrects the data and also opens the door. In a bank that would be a control problem. At the school it is unavoidable, and calls for something in return: another person looks at the access list from time to time. The decisions are still five. What shrank was the number of badges, and with it the number of meetings needed to agree what is already agreed.

## The expression came from projects, and brought an ambiguity
"Minimum viable" reached governance from the world of digital products, where it names the first version that lets you learn from real users. Sandeep Mathur and colleagues studied the term in data science initiatives at a transport agency in Australia. They start from a well-put dilemma: too much governance stifles innovation, and too little wastes resources. From the case they draw eight principles for finding the measure [@mathur2023]. It is a single case, and we read only its abstract.

The transfer carries a risk. A minimum product may fail, and people learn from the failure; the user loses a few minutes. A minimum protection that fails teaches at the expense of those who were in the data. So the logic of "launch and correct" suits the definition, the check and the meeting agenda. For access, turn it round: **start closed and loosen with what you learn**.

## Two schools: "it depends" and "nobody goes below this"
**The school of it-depends** is that of Weber and colleagues. The design should fit the context, and copying the neighbour's is a mistake.

**The school of the common floor** comes from information security. The CIS, a non-profit security body, sets apart a first group of 56 measures it calls essential hygiene, meant for small organisations with few specialists [@cisig1]. NIST, in the United States, published a quick-start guide that counts schools and non-profits among its readers, while taking care to say that the framework is not one-size-fits-all [@nist1300].

Both are right about different parts of the problem. **How much** depends: how many datasets, how many meetings, what formality. The **floor** does not: a child's address is worth the same in a school of 40 pupils and in a network of 40,000. Note also that 56 measures, for two people with 6 hours a month, are no longer minimal. One area's minimum becomes another's excess when nobody checks the condition "it fits".

## This lesson's neighbours
Who owns, who keeps and who uses is in [aula:donos] and [aula:papeldado]. How to write and test the access rule is [aula:politicaacesso]. What to do when the company already lives on spreadsheets is [aula:governancareal]. Who is controller and who is processor before the law stays in [aula:lgpdpapeis]. Using the DAMA guide so as not to forget topics is in [aula:dmbok].

What stays here: how much the minimum is, why access goes to the front of the queue, and how to know it has grown too large.

# imagine
## The camp gets one thing right: the rules are made by those who sleep there
The camp is a better image than it looks. Elinor Ostrom spent decades studying groups that share a resource, such as fishers, irrigators and forest communities. She looked for the rules that guaranteed success and gave up: they varied too much from place to place. What recurred in long-lived groups were principles. It is clear who belongs. The rules suit the place. Those affected help to make them. Someone checks, and answers to the group. There is a quick, cheap way to settle quarrels [@ostrom2009, p. 422].

Read that again with the music school in mind. An access list, a rule the size of the house, a conversation with users, a check and a short meeting: the four agreements and the 40 minutes a month have illustrious relatives. The parallel is the lesson's own. Ostrom was talking about water and fish, which run out when too much is taken; data does not run out.

The image misleads on one serious point. At the camp, those at risk are sitting round the fire and can complain. With enrolments, the one at risk is the child whose address is in the spreadsheet, and that child was not invited to the meeting.

# preveja
## "We all know each other here"
It is the most common sentence in small teams, and it describes a real advantage. In the ten Scottish organisations, small size did help to correct mistakes, because people talked every day [@begg2012, p. 9].

The prediction fails when it stretches that advantage to access. Trust prevents bad faith in those inside. It does not prevent the computer left open, the account of someone who left in August, the attachment sent to the wrong address. Most exposures in a small organisation need no villain. Sônia's question, "who gets hurt?", works because it accuses nobody.

## "I know who has access"
Diana Smetters and Nathan Good, in a research laboratory, swapped the question for a measurement. They looked at more than ten years of use of a document system. Among 49,672 documents and folders, only 5.2% had their permission set or changed on purpose [@smetters2009, p. 9]. The rest inherited the rule of the folder where they landed.

Two consequences follow. The first: what decides access, almost always, is the place where the file was saved, and nobody notices having decided. The second: people belonged to far more sharing groups than their own accounts, in earlier studies, had suggested. The study also found three closed groups whose only member was, in practice, "anyone on the network" [@smetters2009, p. 6]. Whoever created them probably thought they were private.

It is a single organisation, of people used to technology. What it suggests for the school is a ten-minute exercise: write down from memory who can open the enrolments spreadsheet, and then look at the sharing screen. The difference between the two lists is the first item on the agenda.

## "First we open it, then we close it"
It looks as if the order does not matter: in the end, the list will be the same. It matters for three reasons, and only one is technical.

**The past does not close.** Removing access today does not call back the copy downloaded yesterday. What stood open for a month has to be treated as seen.

**Taking away is different from not giving.** Someone who never had access asks, explains and receives the part they need. Someone who had it and lost it feels accused. The same rule, in the other order, costs a quarrel. This reading is the lesson's own, and anyone who has ever collected keys will recognise it.

**The initial state stays.** The 94.8% of files that inherited the folder's permission show the strength of inertia: what holds on the first day tends to hold on the thousandth. If the first day is open, the whole organisation will be open, without anyone having chosen it.

## "We're small, the law isn't for us"
The law is for everyone, with a simplified mode for some. Resolution 2 of 2022, from the Brazilian data protection authority, includes non-profits in the small-scale category and gives them double deadlines, simplified records and an exemption from appointing a data protection officer, provided there is a channel for people to use [@anpd2022, art. 2, 9, 11, 14].

There is an exit door from that regime, and it passes close to the school. Those who carry out **high-risk** processing lose the benefit. High risk is the sum of at least one general criterion, such as large scale or the possibility of significantly affecting people's rights, and at least one specific one. Among the specific ones is the use of data about children and adolescents [@anpd2022, art. 3, 4]. The music school already meets the second half. Whether it meets the first is an assessment that calls for a qualified person. The conclusion that belongs in this lesson is smaller and safe: **having pupils under age takes the school out of its comfort zone**.

The first fine the authority imposed, in 2023, went to a micro-enterprise. The section "Break it on purpose" tells why.

## "Everyone has complied by now"
The Brazilian figures are better and worse than people imagine. A national survey of non-profit organisations interviewed 1,306 of them in 2025. In 52% there is an area or person responsible for applying the data protection law; in 2022 it was 29%. The jump comes above all from religious organisations, from 27% to 76%. In culture and recreation, where our school would probably fall, the figure stood still at 33% [@cetic2026, p. 27].

Among those with a website, 67% publish an information security policy [@cetic2026, p. 26]. But only 46% have a website, and only 31% gave any internal training on the law [@cetic2026, p. 26, 27]. These are declared figures, given by telephone by the organisation's leaders. Among Brazilian companies the picture is similar: in 2025 only 14% had appointed a data protection officer, and 38% of small ones held any meeting on data protection, against 66% of large ones [@ceticpriv2026, p. 4, 6]. Even taken at face value, they tell this lesson's story: writing is more common than teaching.

# rodar
## The silence that refuses is found in a day; the one that allows, perhaps never
The first pass ended with the idea that a missing list means "no". It is more than half a century old. Jerome Saltzer and Michael Schroeder wrote it down in 1975 among the design principles for protected systems: base access on permission, and not on exclusion. Their argument is about **how mistakes reveal themselves**. When the system refuses by mistake, someone complains and the mistake shows up soon. When it allows by mistake, nothing happens, and the failure may go unnoticed in normal use [@saltzer1975].

```svg alt="Two kinds of error: refusing by mistake brings a complaint within a day; allowing by mistake stays silent until the check" legenda="Each line is an error that begins on the same day. The yellow dot is the moment someone notices."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#34d399" font-weight="700">refused by mistake</text><path d="M20 62H56" stroke="#34d399" stroke-width="10" stroke-linecap="round"/><circle cx="60" cy="62" r="9" fill="#facc15"/><text x="80" y="67" font-size="15" fill="#e6edf3">complaint the next day</text><text x="20" y="120" font-size="15" fill="#fb8b8b" font-weight="700">allowed by mistake</text><path d="M20 148H352" stroke="#fb8b8b" stroke-width="10" stroke-linecap="round"/><circle cx="360" cy="148" r="9" fill="#facc15"/><text x="380" y="180" font-size="15" text-anchor="end" fill="#e6edf3">only at the check, if there is one</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M20 148H352"/></circle><text x="20" y="214" font-size="15" fill="#a9b7c6">time runs to the right</text></svg>
```

This can be turned into a sum. The sheet has datasets with a list and, by oversight, some without. For a forgotten dataset, call $B$ the loss per day of those who cannot work and $E$ the loss per day of exposure. A wrongful block lasts $d$ days, until the complaint. A wrongful opening lasts until the next check; if checks come every $T$ days and the oversight falls on any day at all, it lasts $T/2$ on average.

::: teorema When closed by default is better
Closing by default costs less than opening by default, for each forgotten dataset, if, and only if,
$$ B\,d < E\,\frac{T}{2} $$
:::

::: demonstracao
With the closed default, a forgotten dataset causes a block for $d$ days, at a cost of $Bd$. With the open default, it causes exposure from the moment of the oversight until the next check. If that moment is uniform over the interval of $T$ days, the mean time remaining is $T/2$, at a cost of $E\,T/2$. The number of forgotten datasets multiplies both sides and disappears from the comparison.
:::

With a monthly check and a complaint within a day, $T/2 = 15$ and $d = 1$. The open default would win only if a day without access cost fifteen times more than a day of exposure. For the menu, it does: nobody is hurt by its being open, and the kitchen stops if it is closed. For enrolments, it does not.

The theorem also shows a dependence that tends to go unnoticed. **The less an organisation checks, the stronger the argument for closing.** Whoever says "leave it open, we'll review it later" has to be the one who reviews most, and tends to be the one who reviews least.

::: limite The case where closing does harm
There is data whose blocking hurts at that very instant: a pupil's allergy during an outing, the family's telephone when the pupil falls ill. There $B$ is enormous. The way out is to open an exception **before** the emergency, with a name and a record, as the section "Line by line" explains. Using the rare case to open the whole spreadsheet every day swaps one risk for a larger one.
:::

## How often to check
The enrolments check can be weekly, monthly or twice a year. A right point exists, and it is not "whenever we can".

::: teorema The interval that balances
A check costs $c$ hours. Errors appear at a rate of $\lambda$ a month, and each uncorrected error causes harm $h$ a month, measured in equivalent hours. Checking every $T$ months, the mean monthly cost is $\dfrac{c}{T} + \dfrac{\lambda h T}{2}$, and it is the smallest possible when
$$ T^{*} = \sqrt{\frac{2c}{\lambda h}} $$
:::

::: demonstracao
In an interval of $T$ months, $\lambda T$ errors appear on average, each waiting $T/2$ on average for the check, which gives harm $\lambda T \cdot h \cdot T/2$ per interval, or $\lambda h T/2$ per month. Add $c/T$. The derivative is $-c/T^2 + \lambda h/2$, which is zero at $T^{*}$. The second derivative, $2c/T^3$, is positive, so the point is a minimum.
:::

The problem of when to inspect something that fails silently has long been studied in reliability engineering, with models far more general than this one; in some versions the harm depends on the length of the interval in which the failure happens [@munford1989]. The square root brings good news for those with little time: if errors quadruple, doubling the frequency of checks is enough. And bad news: halving the interval doubles the work and does not double the benefit.

## The menu is not expensive; treating it equally is
At the school, time is fixed. Of the 6 hours a month, let us say 3 are for checking. The figures for errors and harm below are invented for the lesson. The program shares out the hours in the best possible way, first between the two critical datasets and then among all three.

```python rodar
from math import sqrt

# hours per check, errors per month, harm per month of error
DATASETS = {
    "enrolments": (1.0, 2.0, 8.0),
    "donations": (1.5, 1.0, 6.0),
    "menu": (0.5, 3.0, 0.1),
}


def share_out(names, hours):
    def root(n):
        c, errors, harm = DATASETS[n]
        return sqrt(c * errors * harm)

    total = sum(root(n) for n in names)
    total_harm = 0
    for n in names:
        c, errors, harm = DATASETS[n]
        months = total * sqrt(c / (errors * harm)) / hours
        total_harm += errors * harm * months / 2
        print(f"  {n}: every {months * 30:.0f} days")
    print(f"  mean harm per month: {total_harm:.1f}")


print("critical ones only, with 3 hours")
share_out(["enrolments", "donations"], 3)
print("all three datasets, with the same 3 hours")
share_out(["enrolments", "donations", "menu"], 3)
```

The result surprises anyone expecting a disaster. Including the menu with the right weight makes things only a little worse: it gets a look every three months, and enrolments lose almost nothing. The damage comes from the other proposal, Tiago's. If the 3 hours are split into **equal** parts, one for each dataset, mean harm rises to 12.6, half as much again as with the short list. Donations would be checked every 45 days, and the menu every 15.

```svg alt="Bars of mean harm per month: short list 8.2; three datasets with weights 9.1; three datasets treated equally 12.6" legenda="The shorter the bar, the better. All three use the same 3 hours a month. The jump is in the last one: sharing equally."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#a9b7c6">mean harm per month</text><text x="20" y="64" font-size="15" fill="#e6edf3">the two critical ones only</text><rect x="20" y="72" width="189" height="24" rx="4" fill="#34d399"/><text x="219" y="90" font-size="16" font-weight="700" fill="#34d399">8.2</text><text x="20" y="126" font-size="15" fill="#e6edf3">all three, with weights</text><rect x="20" y="134" width="209" height="24" rx="4" fill="#6aaeff"/><text x="239" y="152" font-size="16" font-weight="700" fill="#6aaeff">9.1</text><text x="20" y="188" font-size="15" fill="#e6edf3">all three, equally</text><rect x="20" y="196" width="290" height="24" rx="4" fill="#f472b6"/><text x="320" y="214" font-size="16" font-weight="700" fill="#f472b6">12.6</text></svg>
```

This gives a more precise version of what the first pass taught. The list of critical datasets is a cheap way of coming close to the right split without doing any sum. Those who can give different weights may include more things. Those who only know how to treat everything the same need a short list.

## How many critical datasets fit in six hours?
The condition "it fits" in the definition can be worked out too. See where the school's 6 hours go.

| Use of time | Hours a month |
|---|---|
| 40-minute meeting, two people | 1.3 |
| Checks | 3.0 |
| Access requests and corrections | 1.7 |

The meeting costs almost the same with two datasets or with five. The rest grows with the list. Two datasets consume 4.7 hours, which is about 2.3 hours each. A third critical dataset, such as the recital photos, would take the total to around 8.4. **It does not fit.**

There are only three honest ways out. Check each one less, knowing from the theorem how much harm that brings. Find two and a half more hours a month from someone. Or reduce what the photos demand: publish fewer, keep only those with permission, delete the rest at the end of the year. The fourth way out, putting the photos on the list and not mentioning the time, is the most common. It turns the three datasets into badly kept ones, and the sheet goes on saying that everything is agreed.

## Access gathers like dust
People join projects, ask for access, finish and leave. Coming in has a request. Going out has nothing. Suppose two new accesses a month, each needed for six months.

```python rodar
def build_up(months, new, use, review=None):
    entries, picture = [], {}
    for month in range(1, months + 1):
        entries += [month] * new
        if review and month % review == 0:
            entries = [m for m in entries if month - m < use]
        needed = sum(1 for m in entries if month - m < use)
        if month % 12 == 5:
            picture[month] = (len(entries), needed)
    return picture


cases = {"no review": None, "every 6 months": 6}
for name, review in cases.items():
    print(name)
    table = build_up(36, 2, 6, review)
    for month, (total, needed) in table.items():
        spare = total - needed
        note = f"{total} accesses, {spare} unused"
        print(f"  month {month}: {note}")
```

Without a review, in month 29 there are 58 live accesses and 46 serve no purpose. With a clean-up every six months, the total stops growing at 22. There are still 10 unused right before the next clean-up, and that is the price of not looking every day.

There is a way to get the same effect without a meeting: give each access an **end date** at the moment it is granted. Those who still need it ask again, and asking takes a minute. The question of who acts when nobody does anything, covered in [aula:noventadias], has an answer here that is almost always right: the access ends.

## Eight copies are not eight times the same spreadsheet
Go back to Breno's decision in the first pass. Suppose 120 pupils, with name, timetable, telephone and address. Sending the whole spreadsheet to the eight teachers puts $8 \times 120 \times 4 = 3{,}840$ pieces of information into circulation. Sending each one the name and timetable of their own class puts $120 \times 2 = 240$. That is sixteen times less, for the same work on Monday.

The number of copies matters for another reason. If each copy has a 2% chance of ending up in the wrong hands during the term, the chance that at least one does is $1 - 0.98^8 \approx 15\%$. The 2% is invented, and independence between the copies is an assumption. The shape of the sum, though, does not depend on them: **risk grows with the copies, and harm with the columns**. The 3 hours Breno spent cut both.

# linhas
## Sônia's question becomes a test that someone else can apply
"Who gets hurt?" is a great question and a poor criterion, because two people answer it differently. The school turned it into a one-sentence rule in the first pass. Here it takes the shape of a test with four questions, in the order that rules things out fastest.

| Question | If the answer is yes |
|---|---|
| 1. Does it identify a person, alone or together with another file? | It is critical |
| 2. Does it support published accounts, a payment or an obligation? | It is critical |
| 3. If it vanished today, would some activity stop tomorrow? | It is critical |
| 4. None of the above | Free use, with the date on which the question will be asked again |

The "together with another file" in the first question catches what slips through. A timetable without names looks harmless. Beside the class list pinned to the noticeboard, it says where a child will be on Thursday at five.

Run the ruler a second time in the other direction, to test for excess. If more than half the datasets came out critical, go back to the first question and look for what can be **deleted**. The cheapest way to take a dataset off the list is to stop holding it. Anyone who asks for a date of birth in order to work out an age can keep the year.

## The four agreements for enrolments, in full
The sheet in the first pass had yes and no. This is the version to pin up beside the computer.

::: exemplo Enrolments, March version
**Owner:** Sônia. She decides what goes into the spreadsheet, who sees it and when to delete. When she is away, Lia decides.
**Definition:** an enrolled pupil is someone who signed the term's agreement and has not yet asked to leave. People on the waiting list do not count. Those who pause still count until the end of the month.
**Access:** Breno and Sônia, everything. Each teacher, name and timetable of their own class. All access ends on 31 July. If there is no list, the answer is no, and the request goes to Sônia.
**Check:** every first Tuesday, Breno draws ten records by lot and compares them with the signed agreement. He notes how many were wrong and what caused it.
**When to delete:** telephone and address go in the term after the pupil leaves. Whatever the accountant needs to keep sits in another file, without the address.
:::

Notice the size. Five lines, one person per line and no technical words. The definition of a pupil settles the school's most common quarrel, the one about why the coordinator counts 118 and the treasurer 126. The last line is the one missing from the model of four. How long to keep each thing depends on tax and contract duties, and deserves a conversation with the school's accountant before it becomes a rule.

## Why ten records drawn by lot, and what they miss
Checking 120 records every month does not fit in 6 hours. Ten drawn by lot do. What do they show?

If 5% of the records are wrong, the chance that a sample of ten finds none is close to $0.95^{10} \approx 60\%$. The monthly check, by itself, is blind to rare errors. Over three months, with independent draws, the chance of seeing nothing falls to $0.95^{30} \approx 21\%$. The value lies in repetition and in what is done with the error found: asking **what caused it** is worth more than correcting it.

Two cheap adjustments widen the view. Draw only from records that are new or changed in the month, because that is where errors are born. And keep one "trap" record, with an agreed error, to know whether the check is really being done. If it goes three months unnoticed, the task has turned into a signature.

## What Brazilian rules ask of small organisations
No rule lists the four agreements. They are the lesson's own. But each has support in an official text, and it helps to know which.

| Agreement | Where it rests |
|---|---|
| Owner and channel | Small organisations need not appoint a data protection officer, but must offer a channel of communication [@anpd2022, art. 11] |
| Definition and record | The record of processing may be simplified [@anpd2022, art. 9] |
| Access | Measures against unauthorised access are everyone's duty [@lgpd, art. 46]; the authority's guide recommends the lowest level of access each activity needs [@anpdguia2021, p. 11] |
| Check and size | The programme should be adapted to the structure, scale, volume and sensitivity of the data [@lgpd, art. 50] |

Three recommendations in the 2021 guide are worth gold in a small organisation. Do not share accounts or passwords between staff. Change the password that came from the factory. Use a second proof of identity for access to personal data [@anpdguia2021, p. 11-12]. The first is the one that annoys most, because the office's single account is convenient. Without it, though, the access list is fiction: nobody knows who opened the file.

The guide does not bind; it presents good practice. The Resolution, for its part, allows a **simplified policy** on security, which takes cost, structure and volume into account, and says that the authority considers its existence when assessing the organisation [@anpd2022, art. 13]. The sheet pinned beside the computer is a good draft of that policy.

Because there are children, one article weighs more than the others. Their data must be processed in their best interest, and taking part in activities cannot be made conditional on giving more information than is strictly necessary [@lgpd, art. 14]. The enrolment form that asks for the parents' occupation needs a reason connected with the lessons. This is a reading by someone who teaches data, and not a legal opinion: the school should take the sheet to a qualified person, above all to find out whether its processing counts as high risk.

## The forty-minute meeting has five items, always the same
An agenda that changes every month needs preparation, and preparation is what is missing. The school's is fixed.

1. **Access requests waiting** (5 minutes). Who asked, what for, the answer.
2. **What the check found** (10 minutes). How many errors and the most common cause.
3. **One disagreement** (15 minutes). Only one a month, the one that got in the way most.
4. **What goes on and what comes off the critical list** (5 minutes).
5. **Who did not come and should have** (5 minutes). A teacher, a mother, an older pupil.

The fifth item is Ostrom's principle applied to a small room: those affected help to make the rule. She reports an experiment in which villagers shared a resource. When they were given a rule from outside, with rare inspection, they ended up taking more than when they could talk and had no rule at all [@ostrom2009, p. 425-426]. A teacher who helped to write the access list does not go round it.

If the agenda fits in twenty minutes for three months running, hold the meeting every two. A meeting that outlives its reason is the first sign of excess.

## The emergency door is agreed beforehand
A pupil falls ill, and Breno and Sônia do not answer. A teacher needs the family's telephone number within two minutes.

The classic solution is the glass to be broken: an exceptional access that any authorised person can use, and that leaves a mark. At the school, it is a sealed envelope at reception, with each pupil's name and emergency number. Whoever opens it signs, with the time and the reason. The following Tuesday, Sônia reads the signatures and replaces the envelope.

A warning comes from the study by Smetters and Good. Among the errors they found were people missing, through a spelling mistake, from the emergency groups themselves. The defect would be discovered only when the access was most needed [@smetters2009, p. 8]. An emergency door that has never been tested is decoration. Open the envelope once a term, on purpose, and see whether anyone answers those numbers.

## The floor also has a side that opens
It would be a mistake to conclude that governing means closing. The school's donations show the other side: they go on the critical list because someone has the right to **see** the accounts.

If the school has a partnership with the city council or another public body, this is law in Brazil. The organisation must publish, on the internet and in a visible place at its premises, every partnership with the public administration. The minimum list includes the purpose, the amounts and the state of the accounts. It also includes the total paid to the team out of partnership money, with the roles and the pay planned for each one [@lei13019, art. 11].

So the same access agreement has to answer two questions. **Who may not see it?** and **who has the right to see it?** In the donations spreadsheet, the total per project is public; the name of a donor is shown only if that person agreed. A sheet that speaks only of prohibition is half done, and gets used as a shield by those who do not want to account for themselves. The criterion for telling the two sides apart is Sônia's again: who gets hurt if this is seen, and who gets hurt if it is not?

## The recital photos, settled in an afternoon
The challenge in the first pass put the photos among the critical ones. What to do with them remains to be said, because there none of the four agreements writes itself.

::: exemplo Recital photos, first version
**Owner:** Tiago, who organises the recitals.
**Definition:** an official photo is one the school took. Those the families take are theirs, and the school asks aloud, at the start, that they do not publish other people's children.
**Access:** the full folder, only Tiago and Sônia. The publishable ones, in another folder, open to the team.
**Check:** before publishing, Tiago compares with the term's list of permissions. Without permission the photo does not go out, even if it is the best one.
**When to delete:** the ones not chosen, in 30 days. The published ones, when the family asks.
:::

Two folders solve more than a long rule, because they use what Smetters and Good measured: the permission that holds is the folder's. The line about deleting in 30 days is the one that saves most work. Out of 400 photos per recital, the school keeps 20. The dataset is still critical, and now it fits.

## How to say no to someone likeable
The access rule is tested by people we are fond of. Rehearsing the answer keeps it from depending on Breno's mood.

::: exemplo Four requests in one week
**Piano teacher:** I need Lívia's mother's number.
**Breno:** What for? If it is a change of time, I will ring now. If it is a talk about the pupil, I will take a note and she will call you back today.
**Treasurer of the parents' association:** Send me the list of families, it is for the party invitation.
**Breno:** I will send the invitation. The list does not leave here.
**Supply teacher:** I am here only until Friday. I need Wednesday's class.
**Breno:** Names and timetable, ending on Friday. Done.
**Director:** Send me everything, it is urgent.
**Breno:** What do you need to decide? Perhaps a single figure will do.
:::

In none of the four cases was the answer a bare no. Breno asks for the purpose and serves the purpose, instead of the file. The fourth request is the hardest, because it comes from the person in charge. The sheet needs to say that the rule holds for the director too, or it will stop holding for everyone the following week.

## One sheet for twenty schools
If every music school in the state writes its sheet alone, twenty Brenos will spend the same hours to reach similar texts. The law already opens another path: rules of good practice may be drawn up individually **or through associations** [@lgpd, art. 50].

Mário de Melo, in a master's dissertation on the law and small businesses, arrives at a modest and sensible prediction. Governance programmes will not appear through the isolated initiative of each small organisation; the tendency lies with the bodies that represent them, with models approved by the authority [@melo2021, p. 63]. The work is earlier than Resolution 2 and discussed proposals for it.

The shared model saves the writing, and not the deciding. The association can write the definition of a pupil, the retention period and the meeting agenda. Who the owner is, who goes on the list and what is left out remains each house's choice. A sheet with another school's name in the footer is a sign that the copying went too far.

## When to grow, and in what order
The minimum is not a vow of poverty. In its decision the school wrote three conditions for reviewing the choice. Here they gain a next step, so that growing does not mean starting again.

| What happened | What changes | What does not change |
|---|---|---|
| A third dataset now holds personal data | It goes on the list before its first use | The 40-minute meeting |
| The list passed ten datasets | The check is automated; a program draws the records | A person decides on each error |
| Two owners disagree every month | Someone above both settles it, by a deadline | The owners remain owners |
| Health data came in | Its own access list, a talk with a qualified person | The four agreements |
| The school became a network | Decide what is shared and what belongs to each site, as in [aula:federar] | The floor, the same everywhere |

The order matters. Automate the check before creating a committee. A machine that draws records costs an afternoon. A committee costs an afternoon a month, for ever. And buy a catalogue only when people start getting lost in the list, because a tool bought before it is needed stays empty.

## The first month, hour by hour
The 6 hours are the limit. This is one possible route, in order of harm avoided.

| Week | What to do | Hours |
|---|---|---|
| 1 | Look at who has access to enrolments today, close everything, reopen for two | 1.5 |
| 2 | Cut the teachers' lists; agree the end date | 1.5 |
| 3 | Write the enrolments sheet and read it aloud to a teacher | 1.5 |
| 4 | First check of ten records; 40-minute meeting | 1.5 |

```svg alt="Four weeks in sequence: look and close, cut the lists, write the sheet, check and meet, each taking an hour and a half" legenda="Read from top to bottom. Each step uses 1.5 hours. Access takes the first two, because it protects the most."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M40 40V250" stroke="#94a3b8" stroke-width="3"/><rect x="76" y="18" width="300" height="48" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="92" y="48" font-size="15" fill="#e6edf3">look at who sees, and close</text><circle cx="40" cy="42" r="18" fill="#0f1419" stroke="#fb8b8b" stroke-width="2.5"/><text x="40" y="48" font-size="16" font-weight="700" text-anchor="middle" fill="#fb8b8b">1</text><rect x="76" y="84" width="300" height="48" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="92" y="114" font-size="15" fill="#e6edf3">each teacher, their own class</text><circle cx="40" cy="108" r="18" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="40" y="114" font-size="16" font-weight="700" text-anchor="middle" fill="#facc15">2</text><rect x="76" y="150" width="300" height="48" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="92" y="180" font-size="15" fill="#e6edf3">write the sheet, read it aloud</text><circle cx="40" cy="174" r="18" fill="#0f1419" stroke="#6aaeff" stroke-width="2.5"/><text x="40" y="180" font-size="16" font-weight="700" text-anchor="middle" fill="#6aaeff">3</text><rect x="76" y="216" width="300" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="92" y="246" font-size="15" fill="#e6edf3">check ten records and meet</text><circle cx="40" cy="240" r="18" fill="#0f1419" stroke="#34d399" stroke-width="2.5"/><text x="40" y="246" font-size="16" font-weight="700" text-anchor="middle" fill="#34d399">4</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M58 40V250"/></circle><text x="200" y="296" font-size="15" text-anchor="middle" fill="#a9b7c6">week by week, 6 hours in all</text></svg>
```

Donations already had the four agreements and wait for the second month. The menu does not appear. And the first week begins by **looking**, before closing, because the list of current access tells you who will complain on Monday. Warn those people first. Closing without warning teaches people to go round.

# quebre
## A school, an app and the staff spreadsheet
The British government publishes, for schools, examples of incidents to study. One of them is the story of the silence that allows, in digital form.

A member of staff uploaded to the school's app a spreadsheet with the details of all the staff: name, address, bank account, information about disabilities and national insurance number. Every user of the app could open it, and that included families. The mistake stayed up for more than 24 hours, until **a parent** gave the alert. The school took the file down, asked families to delete any copies, reported to the authority and told the staff. One of the reasons for reporting was the lack of control over any further distribution [@govuk2026].

The text does not say which school it is, or how many people opened the file. Short as it is, it confirms three things in this lesson. The file inherited the permission of the place where it landed. The person who found it was someone outside the team. And the request to delete was made with no means of knowing whether it was met, the same hope as in Breno's first option.

Compare it with another example on the same page. A tablet was stolen from a nursery, with the children's details on it. It was switched off, encrypted, protected by a password, and was wiped remotely. The nursery judged that there was no risk to report [@govuk2026]. Two small organisations, two strokes of bad luck, opposite consequences. What differed was what had been agreed the day before.

## Brazil's first fine went to someone who did not answer
In July 2023 the Brazilian authority imposed its first fine, on a micro-enterprise that offered lists of messaging contacts to candidates in a municipal election [@anpdautos2023]. The case file is public, and teaches more through its path than through the amount.

There were three penalties. A fine of 7,200 reais for processing data without a legal basis. A warning for not having appointed a data protection officer. And another fine of 7,200 reais for **not answering the inspectors' requests** [@anpdautos2023, p. 52-56]. The report's calculations give much smaller amounts, 396 and 2,880 reais; the minimum set for each infringement pushed the bill up, and the ceiling of 2% of turnover held it at 7,200 [@anpdautos2023, p. 53, 56].

The case is not one of badly controlled access, and it would be dishonest to use it as if it were. It shows something else. Size limited the amount, and did not spare the company the penalty. And half the fine came from there being nobody to receive the letter and answer it. An owner with a name, and a channel that someone reads every week, cost less than any technical control. It is the first agreement, seen from outside.

## Three minimum lists, and none is the size of the school
Anyone looking for a ready-made "minimum" finds several, and comparing them teaches distrust of the word.

| List | For whom | Size | What it assumes |
|---|---|---|---|
| First CIS group [@cisig1] | Organisations with little security expertise | 56 measures | Someone who understands networks and computers |
| NIST quick-start guide [@nist1300] | Small businesses, schools, non-profits | 6 functions, with actions for each | Time to read and choose |
| Brazilian authority's guide [@anpdguia2021] | Small-scale organisations | 17 pages and an attached list | That there is an internal network, for some of the measures |

All three deal with **security**. None asks what "enrolled pupil" means, or who settles it when two figures disagree. And the CIS notes that its first group is aimed at organisations whose data is of low sensitivity, mainly about employees and finance [@cisig1]. The school, with children's addresses, has that group's size and more delicate data.

Use the lists the other way round. First write the five-line sheet. Then go through one of the lists with a pencil and mark what would hurt someone if it were missing. At the school, three or four items are left: individual accounts, a second proof of identity, a tested backup and a computer that locks itself. The rest is noted, with the date of the next reading.

## The same manual weighs sixty times more in a small house
Suppose a manual takes 40 hours a month to comply with, whatever the size of the organisation adopting it. In a company of a thousand people at 160 hours, that is 0.025% of working time. In a school of ten, 2.5%. The ratio is a hundred to one. If the school had sixteen people, it would still be more than sixty.

The example is invented, and the shape is general: a cost that does not vary with size weighs in inverse proportion to size. It is the argument of those who ask for different rules for small organisations, and it is right about the **work**. It says nothing about the **harm**, which depends on the data. So good simplification cuts paper and keeps protection. Bad simplification does the opposite, and both present themselves under the same name.

## The checklist that saved lives, and the one that changed nothing
Short lists have a reputation for miracles, and the reputation was born in operating theatres. In 2009 a study in eight hospitals in eight cities followed the adoption of a 19-item list. Deaths fell from 1.5% to 0.8%, and complications from 11% to 7% [@haynes2009].

Later the Canadian province of Ontario encouraged its use in all its hospitals. Another team compared the three months before with the three after, in 101 hospitals and more than 200,000 procedures. Adjusted mortality went from 0.71% to 0.65%, a difference compatible with chance. Complications hardly moved [@urbach2014].

::: debate What explains the difference?
One reading: the first study compared before and after without a control group, in hospitals that chose to take part, and some of the gain may have another origin. Another: in Ontario the list arrived as a requirement, and ticking the items is not the same as having the conversation they provoke. Both fit the data, and the abstracts we read do not decide between them.
:::

For the school, the consequence is the same under both readings. **Having the four agreements in writing proves nothing.** A sheet filled in out of obligation gives the feeling of care and no care. The test is to ask a teacher in the corridor: "who can see the pupils' telephone numbers?". If the teacher knows, the sheet exists. If not, paper exists.

## Whoever decides the rule is not whoever presses the button
Lujo Bauer and colleagues interviewed thirteen people who managed access, to files or to rooms. Three problems kept coming back. Several people made and applied the same policy. Those who decided were not those who carried it out. And the system could not always do what was wanted [@bauer2009].

The details make you laugh and cry. One administrator would look for the owner of a folder and discover that the owner had left the university. Another department noted on paper cards who had received each key; when the lock was changed, nobody corrected the cards [@bauer2009, p. 903-904]. Those who decide usually cannot see the rule in force: they have to ask for a report from those who carry it out [@bauer2009, p. 904].

At the school there are only Sônia and Breno, and the problem already exists. Sônia decides that the teacher who left loses access. Breno is the one who needs to know, the same day. The repair fits in one line of the leaving form: "tell Breno". Ask him as well to show Sônia the screen once a month. The document says what was wanted. The screen says what is.

## Too closed breaks things too
A refused access that nobody resolves produces a copy. The teacher who waited three days asks a colleague, who photographs the screen and sends it by message. The school now has a leak that appears on no list, created by the rule itself.

That is why the access agreement needs a second number beside the list: **how soon a request is answered**. At the school, one working day. If Sônia cannot manage that, the rule is wrong, and not the teachers. Saltzer and Schroeder already included in their list what they called psychological acceptability: protection has to be comfortable enough to be used correctly without thinking [@saltzer1975].

Count the ways round. Once a term, ask without punishment: "did anyone have to find a way round in order to work?". Each one is a request for change that never reached the meeting.

### A ready-made path instead of the form
The repair comes from what people tell you. Breno suggested a request form, with name, purpose, deadline and signature. Sônia asked what the piano teacher would gain by filling it in. Nothing. She only wanted to tell three families about a change of time.

The author's practice swaps the form for a **ready-made path**: a way of doing the job that already carries the rule inside it and saves work for whoever uses it.

| What the team needs | The form would ask for | The ready-made path delivers |
|---|---|---|
| To tell families something | Access to the phone numbers, with a reason | The teacher writes the message and picks the class; the office sends it |
| To start the term | Permission to see the spreadsheet | The class list, with names and times, arrives on the first day and ends on 31 July |

In the first row nobody asks for the phone number, because nobody needs it. The rule is the same as before, and it has stopped being an obstacle. One test tells the two apart: would the person choose this path if the rule did not exist? If not, it is a form under another name. The path has an owner and a cost too, and it comes out of the same 6 hours. Start with the request that repeats most.

### The AI the team already uses without saying so
When Sônia asked her question without punishment, Tiago told her about his own way round. He pastes the class list into a free AI assistant and asks for a message to each family. It saves him an hour a week. The list carries children's names and times and, that week, a comment about one pupil's family.

Tiago has company. The University of Melbourne, in partnership with KPMG, which helped to fund the work, surveyed 48,340 people in 47 countries between late 2024 and January 2025. Among those who use AI at work, 48% said they had put company information into a public tool, and 56% had used it without knowing whether they were allowed to [@gillespie2025, p. 75].

The same study weakens the quickest answer, which is to ban it. Putting sensitive information into a public tool was reported more often where the organisation **bans** AI, 67%, than where there is a policy on its use, 56%, and where there is no policy at all, 33% [@gillespie2025, p. 75]. This does not prove that the ban causes the leak. An organisation that already had the problem may have banned AI because of it, and people who know the rule are better at recognising their own lapses. What can be said is that neither the ban nor the written rule holds on its own.

::: exemplo AI, first version of the sheet
**Allowed:** messages, recital invitations, lesson plans.

**Stays out:** a pupil's name, contact details, photo or any comment about them.

**Ready-made path:** a message template with [pupil] and [time] in place of the data. AI helps with the wording, and Breno fills in the fields inside the school.

**Who answers:** Sônia, within one working day. A person reads everything before it is sent.

**Review:** every six months, because the tool changes its own rules.
:::

The third line does most of the work: Tiago keeps the hour he gained, and the child's data stays in. The others cover what the template did not foresee. And the sheet has a limit that no ready-made path removes: if the AI's output weighs in a decision about someone's health or rights, a person reviews it and answers for it.

Tiago spoke up because the question came without a telling-off. Had he been given one, the next tool would not have come up in conversation. Who decides this in an organisation with several teams is in [aula:papeis]. What the supplier keeps is in [aula:fornia].

## A bad rule is not the same as too many rules
There is a legitimate fear that the minimum is the first step of an endless staircase. Research on rules in organisations helps to separate fear from mechanism.

Martin Schulz followed the production of rules at a large American university over time. Bureaucratisation theory predicted that rules breed rules, faster and faster. He found the opposite: the more rules there were, the fewer new ones were born, because situations already had an answer [@schulz1998]. One university is not the world. But the result suggests that growth is not destiny. What swells a small organisation usually comes from outside: the ready-made model, the consultant, the funding call.

Leisha DeHart-Davis asked the opposite of the question about useless bureaucracy: what makes a rule work? From a study of city employees, she proposed five attributes that act together. The rule is written down. The means lead to the end. The control is in proportion. It is applied to everyone alike. And people understand the reason [@dehart2009]. Put the rule "all access ends on 31 July" through that sieve. It passes all five, provided the coordinator also loses access on the date and the sentence "because teachers leave in the middle of the year" is written beside it.

## What real programmes say when someone listens
Michael Walsh, John McAvoy and David Sammon reread twenty case studies of data governance programmes. They conclude that the theory does not resonate with those who practise, and that managing people and their behaviour is what most influences the outcome [@walsh2025]. We read only the abstract, and published case studies tend to come from organisations larger than ours.

It stands as a warning to anyone who likes tables, those in this lesson included. If the conversation with Tiago works only once he has learned the word "metadata", the conversation is wrong.

## The day Sônia leaves
The school's whole arrangement passes through one person. She is the owner, approves requests, reads the signatures on the envelope and runs the meeting. It works so well that nobody notices how fragile it is. One day she accepts another job.

What is lost is not the sheet, which is on the wall. It is the reasons. Why does the waiting list not count as pupils? Because in 2024 someone counted it, and the published accounts came out wrong. The newcomer does not know that and changes the rule back. Half the agreements of a small organisation live in stories like this, and the ten Scottish organisations passed on the meaning of their data in exactly this way, from person to person [@begg2012, p. 9].

Two cheap habits protect. Write the **why** beside each rule, in one dated sentence. And let the deputy do the job for real twice a year, with Sônia in another room. The first real absence should not be the first rehearsal. How to measure and reduce this concentration belongs to [aula:pessoachave].

## Who pays for the minimum
**Breno pays in hours.** The hours of the agreement, shared with one other person, come on top of those he already had. In non-profits this work is often voluntary and invisible. Write it into the job description, and take something else out.

**The owner pays with her name.** Making Sônia the owner without giving her the power to say no is handing over blame. The agreement holds only with something in return: the board commits itself in writing not to go over her head.

**Families pay if nobody tells them.** The school decided what is critical without a mother in the room. Tell them, on one page, what data the school holds, who sees it and whom to complain to. It is a duty and it is a courtesy.

**Someone may pay with surveillance.** Recording who opened the spreadsheet protects the pupils. The same record can measure what time Breno arrives. Agree the use of the record with him, and say what it will **not** be used for. That belongs to [aula:dadospessoastime].

## When the minimum becomes an excuse
The word also protects those who do not want to act. Three signs show that the minimum has become a ceiling.

The first is the date. "For now" without a scheduled review is the endless makeshift of [aula:noventadias].

The second is an outdated size. The school opened another site, began to keep health reports in order to adapt lessons, and the sheet still says "two datasets". A health report is sensitive data, with greater protection in law, and it changes the floor.

The third is pride. "We've never had a problem" may mean that there was none, or that nobody checked. An organisation that checks finds errors. Zero errors in a year deserve the same suspicion as too many.

# agora
## Exercises, from the critical list to the sum of the interval
::: exercicio 1. Classifying
Apply the four-question test to five datasets at a neighbourhood club: the list of the month's birthdays pinned up in the hall; the key register; subscriptions paid; the table of the internal tournament; the spreadsheet of dietary restrictions for the holiday camp.
:::

::: solucao
Birthdays: they identify people, so they go on; the cheapest way out is to ask permission or stop pinning them up. Keys: they support no accounts, but if the register vanished the club would stop, third question, so it goes on. Subscriptions: published accounts, on. Tournament: if it has only team nicknames, free use; with children's names, back to the first question. Dietary restrictions: on, with extra care, because they may reveal health or religion, which are sensitive data. An answer that marks everything as critical without proposing to delete anything is incomplete.
:::

::: exercicio 2. The right default
A forgotten dataset, if blocked, costs 40 a day until the complaint, which takes 2 days. If open, it costs 5 per day of exposure. The check happens every 60 days. Which default should you choose? And if the check became weekly?
:::

::: solucao
Closing costs $40\times 2 = 80$. Opening costs $5\times 30 = 150$. Closing is better. With a check every 7 days, opening costs $5\times 3.5 = 17.5$, and opening becomes better. The rule "closed by default" is strong because almost nobody checks every week. Those who really do check earn the right to open more.
:::

::: exercicio 3. The interval
Checking donations costs 1.5 hours. One error appears a month, and each uncorrected error causes harm equivalent to 6 hours a month. Work out the best interval. What changes if the check is automated and comes to cost 0.1 hours?
:::

::: solucao
$T^{*} = \sqrt{2\times 1.5/(1\times 6)} = \sqrt{0.5} \approx 0.71$ months, close to 21 days. With 0.1 hours, $T^{*} = \sqrt{0.2/6} \approx 0.18$ months, or 5 to 6 days. The cost fell fifteen times, and the interval about four. Automation pays also because it reduces harm, and not only work.
:::

::: exercicio 4. Ten records
The school draws 10 records a month. How many months in a row without finding an error does it take to state, with 95% confidence, that fewer than 5% of the records are wrong?
:::

::: solucao
Look for the smallest $n$ with $0.95^{n} \le 0.05$. That gives $n = \ln 0.05/\ln 0.95 \approx 58.4$, or 59 records: six months. The sum assumes independent draws and a stable error rate. If the office changed hands in the third month, the count starts again.
:::

::: exercicio 5. The rule through the sieve
A charity has the rule: "All data sharing must be approved by the board". Analyse it with DeHart-Davis's five attributes and rewrite it.
:::

::: solucao
It is written down. The means do not lead to the end: the board does not know the data and approves everything. The control is out of proportion: it covers a supplier's telephone number and a child's health report. It will not be applied alike, because nobody waits for the board in a trivial case. The reason does not appear. A better version: "Data that identifies a person we serve goes out only with the programme coordinator's yes, within one working day, with a purpose and an end date. The reason: these people told us things they would not tell others." The rest is free.
:::

::: exercicio 6. When the short list stops being enough
Two datasets have the same checking cost $c$ and weights $w_1 > w_2$, where $w = \lambda h$. The hours add up to $H$ a month. Compare the harm of the best split with that of the equal split and show when the difference is large.
:::

::: solucao
If dataset $i$ receives $x_i$ hours, its interval is $c/x_i$ and the harm is $w_i c/(2x_i)$. In the equal split, $x_i = H/2$, and the total harm is $\dfrac{c\,(w_1+w_2)}{H}$. In the best one, $x_i$ is proportional to $\sqrt{w_i}$, and the harm is $\dfrac{c\,(\sqrt{w_1}+\sqrt{w_2})^2}{2H}$. The ratio between the two is
$$ \frac{2\,(w_1+w_2)}{(\sqrt{w_1}+\sqrt{w_2})^2} $$
With equal weights, it is 1. When $w_2$ tends to zero, it tends to 2. Treating two datasets alike costs, at most, double. With $n$ datasets and a single important one, the same sum gives $n$. That is why Tiago's mistake is tolerable in a school with three spreadsheets and disastrous in a company with three hundred.
:::

## A qualifying case: the teaching clinic that grew
**The situation, fictional.** Clínica Ipê is an association offering speech therapy by supervised students. It has four staff, 30 students a term and 400 children in care. These are the facts.

- The treatment records are in a shared folder. The password is the same for everyone, and is on a piece of paper on the noticeboard.
- Thirty students leave every six months. Nobody has changed the password in two years.
- The supervisor needs to see every record. Each student treats 13 children on average.
- A city council wants to sign an agreement and asks for "the data governance policy" within 20 days.
- A consultant offered a 60-page manual at a price that fits the year's budget.
- The coordinator has 8 hours a month for the subject.
- Last term a mother asked who had read her son's record. Nobody could answer.

**The task.** Decide what to do in the first three days, in the 20 days and in six months. Write the sheet for the treatment records. Answer the council in no more than ten lines. Say what you do not know.

::: solucao
**What is not open to discussion.** Change the password today, and today put an end to the single password. In the last two years about 120 students passed through, and all of them can still open the records. This is health data about children, and no answer should begin with the manual or the council.

**What can be defended in two ways.** **First way:** one folder per student, with that student's 13 children and an end date on the last day of term. It takes more work every six months and makes responsibility clear. **Second way:** access by pair or by shift, because children miss sessions and colleagues stand in. It opens a little more and avoids the photograph of the screen. The choice depends on how often people stand in, a figure the case does not give and which you ask the supervisor for.

**The council.** Send the one-page sheet, say since when it has applied and what is still missing, with dates. An agreement that receives a bought manual receives a promise the clinic does not keep. If the agreement demands a longer document, negotiate the deadline.

**The mother.** She deserves an answer, late as it is: we do not know, this was wrong, and from such a date we will know. She is the only party with no way of finding out by herself.

**What is not known.** Whether there was improper access, and whether there is a duty to notify anyone. That question goes to a qualified person in the first week. The volume and type of data also make it risky to assume that the simplified regime applies.

**Marking criteria.** Access settled before the document (30%). Former students recognised as a present exposure (20%). A sheet that fits in 8 hours a month (15%). An honest answer to the council (15%). An answer to the mother (10%). The legal doubt separated and passed on (10%).

**The mistake that fails.** Buying the manual and leaving the password on the noticeboard.
:::

## To use on Monday
Set aside forty minutes and do three things, in this order.

1. Open the sharing screen of the most sensitive file you know. Count the people. Remove those who have left.
2. Write one line for each agreement: owner, definition, access, check. On the owner's, add how long to keep it.
3. Ask someone who uses the file: "whom would you ask for access?". If the answer is "nobody, I already have it", go back to step 1.

If you have only ten minutes, do the first.

## A small study that fits in a semester
**Question:** in small organisations, does the list of who people **think** has access match the list of who does?
**Method:** in 15 to 20 organisations, choose a sensitive file with the coordinator. Ask three people for the list from memory. Compare with the sharing screen, without the researchers seeing the file's contents.
**Data:** names too many and too few on each list, reduced to counts; time since someone last left the team; whether accesses have an end date.
**Analysis:** the share of unknown accesses, with a confidence interval that respects grouping by organisation.
**Threat to validity:** those who agree to take part take better care than average, and the result will be optimistic. Open links, which show no names, need a count of their own.
**Care:** the study finds real failures. Agree beforehand that the organisation will receive the result the same day, and that nothing will identify anyone.

# lembrar
## What is firm and what is a bet
**Proved, within the assumptions.** Closing by default costs less whenever blocking by mistake is cheaper than half a checking interval of exposure. The interval that balances work and harm grows with the square root of the cost. Treating everything alike can multiply harm by the number of datasets.

**Measured, elsewhere.** Ten small organisations knew that their systems were too open. In one document system, 5.2% of items had a permission chosen on purpose. In Brazil, a little over half of non-profits say they have someone responsible for the data law. The same checklist had a strong result in one study and no detectable result in another.

**Reasonable bet.** The four agreements with the question about deleting, the five-item agenda, the four-week route and the growth ladder are the lesson's proposals. They have support in separate pieces of research. Nobody has tested the set, as far as we know.

## What is still under discussion
**Does an equal floor for all protect or exclude?** Those who defend the common floor point out that the harm to the person does not depend on the size of whoever held the data. Those who defend adaptation point out that a fixed demand weighs far more on the small. Mário de Melo, on the Brazilian law, considers it disproportionate to require a data protection officer of most small businesses [@melo2021, p. 30]. Resolution 2 stood in the middle: it waived the post, kept the channel, and withdrew the benefit from those who pose high risk [@anpd2022, art. 3, 11]. It is a rule that varies with risk, and not only with size. The doubt that remains is practical: how many small organisations know which side they are on?

**Rules in writing or agreed by word of mouth?** The Scottish cases show that conversation works in tiny groups [@begg2012, p. 9]. They also show the limit: when someone outside needs the data, or when someone leaves, the spoken agreement does not follow. This lesson chose to write a little. We cannot say at how many people writing starts to pay.

**Should governance start from value or from risk?** Many texts begin with the data that earns. This lesson began with the data that hurts, because the school had no time for both. A company that lives by selling analysis may make the opposite choice for the second phase. For the first, the argument about silence still holds.

## Three open questions and how to investigate each
::: aberto Which model really serves those with fewer than thirty people?
**Why it is open:** Begg and Caira concluded that the simplest model did not fit and asked for further studies [@begg2012, p. 12]. In 2026 an assessment proposal made for small and medium-sized firms still presents itself as a contribution of method, without a test of results [@pradervand2026].
**Method:** two or three short sheets, drawn by lot among organisations in the same association, with spare access measured after six months.
**Threat:** the attention of the research improves everyone. Include a group that only answers the first and last measurement.
**What would change the conclusion:** if the sheet does not beat a visit from someone who asks to see the screen, the value is in the visit.
:::

::: aberto Does an end date on every access reduce the spare ones, or only create automatic renewal?
**Why it is open:** it is the same doubt as with laws that expire, in [aula:noventadias]. We did not find, in this search, an experiment in small organisations.
**Method:** half of new accesses with an end date, half without, by lot. Measure real use after renewal.
**Threat:** those who renew without needing to look like users. Compare with the opening log.
:::

::: aberto Does telling families change what the school keeps?
**Why it is open:** the principle that those affected take part in the rule comes from other resources [@ostrom2009, p. 422], and carrying it over to personal data is an assumption.
**Method:** schools that publish a one-page notice for families, compared with schools that have yet to publish. Count the fields collected on the enrolment form, before and after.
**Threat:** the school that publishes first already cared more. Draw lots for the order.
:::

## What would make this lesson change its mind
If weekly checks were cheap and automatic in any organisation, the argument for starting closed would lose strength for low-harm data. If a study showed that closing on the first day produces more clandestine copies than it prevents exposures, the order of the agreements would have to change: first the deadline for answering requests, then the list. And if the school found that it can teach without telephone numbers and addresses, half of this lesson would no longer be needed there. That would be the best possible news.

## Take this with you
- The floor does not depend on size; the number of meetings does.
- Those who do not check need to close.
- A short list is worth it because almost nobody knows how to give weights.
- Every access is born with a date to end.
- A short deadline for answers protects the rule from ways round it.
- The safest data is the data you stopped holding.
