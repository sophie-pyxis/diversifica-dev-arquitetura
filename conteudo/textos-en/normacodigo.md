# ideia
## The machine does not see the regulation: it sees what is left of it
*Official texts read on 30 December 2026, for study. Nothing here is legal or audit advice. Confirm scope, wording and deadlines with the people who answer for them in your organisation.*

The first pass gave you two questions: can the machine see the fact? Is there a single answer? They work in a meeting. What is missing is **why** they work, what to do when the answer is "more or less", and what to tell the person who asks "so, what percentage?".

Start with a small case. The regulation asks for a "periodic and timely" review of access permissions [@cmn4893, art. 3, § 9, II]. Banco Jequitibá decided that this means 90 days. Bento's rule reads two things: the date of the last review and whether there is a signature. Yesterday's date, signature present, green light.

Except that the manager signed 214 permissions in four minutes, without opening any of them. The rule saw a date and a signature. The regulation asked for a **review**. The distance between the two is not a flaw in the program. It exists in almost every automatic rule, and it can be described precisely.

::: definicao Trace, in this lesson
What the machine can read about a situation: a date, a region, a list, a signature. Two situations with the same trace are **the same to the rule**, even if one meets the regulation and the other does not.
:::

## Two fences around one truth
If the review is more than 90 days old, the bank's own agreement has been broken, no argument. A recent date is a **necessary** condition: without it, the bank fails. Does a recent date guarantee that somebody reviewed anything? No. The condition is not **sufficient**.

That gives two fences. The outer one marks off what certainly fails. The inner one, when it exists, marks off what certainly meets. Doubt lives in between.

```svg alt="Red rectangle, fails; inside it, a yellow area, does not know; in the centre, a green area, meets; a dashed outline, the truth, runs through the middle of the yellow area" legenda="The rule answers with certainty only in the red and the green. The dashed outline is the regulation: it cuts through the yellow area, and the machine does not see it."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The rule sees two fences, not the truth</text><rect x="14" y="42" width="372" height="196" rx="14" fill="#fb8b8b" fill-opacity="0.14" stroke="#fb8b8b" stroke-width="2.5"/><rect x="62" y="74" width="276" height="154" rx="70" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="96" y="96" width="196" height="110" rx="52" fill="none" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><rect x="124" y="122" width="136" height="58" rx="28" fill="#34d399" fill-opacity="0.3" stroke="#34d399" stroke-width="2.5"/><text x="200" y="64" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">fails</text><text x="200" y="91" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">does not know</text><text x="192" y="156" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">meets</text><text x="192" y="114" font-size="15" fill="#e6edf3" text-anchor="middle">truth</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M34 214 C120 236 300 238 330 200 C330 150 300 150 250 150"/></circle><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">dashed: the regulation, unseen by the rule</text></svg>
```

::: teorema The rule that never lies
Gather all situations into groups with the same trace. A rule that reads only the trace and never gives a wrong verdict has to answer like this:
**1.** "meets", only in groups where every situation meets;
**2.** "fails", only in groups where none does;
**3.** "does not know", in every mixed group.
So a rule with two answers and no errors exists only when **there is no mixed group**, that is, when the trace settles the answer.
:::

::: demonstracao
The rule receives only the trace. So it gives the same answer to every situation in a group. In a mixed group, one situation meets and another does not. Answering "meets" is wrong for the second. Answering "fails" is wrong for the first. That leaves an answer that asserts nothing. In the other groups, the single answer from line 1 or line 2 is right for every situation, and "does not know" would be excess caution. With no mixed group, the third answer is never used. With one mixed group, any two-answer rule is wrong about somebody.
:::

The two questions from the first pass are the two halves of the theorem. "Can the machine see the fact?" asks about the trace. "Is there a single answer?" asks whether a mixed group exists.

The argument also gives the only two ways to shrink the doubt, and they are very different:

- **See better.** Add to the trace the time spent on each permission, or how many were removed. The mixed group splits.
- **Decide earlier.** Someone with authority writes: "for us, a review is a signature within 90 days". The group stops being mixed because the **question has changed**.

The second is legitimate and common. The danger is doing it without noticing, inside a program, and still calling the result "the regulation".

## Core and penumbra: the law got there first
The English theorist Herbert Hart described something very similar with words. Every rule has a core of settled meaning, where applying it raises no doubt. It also has a penumbra of debatable cases, where the words neither clearly apply nor are clearly ruled out. His example is the sign that bans vehicles from the park [@baratella2020, p. 30]. A car, yes. A scooter? We read the idea in Angelo Baratella's dissertation, at the Catholic University of Paraná, and not in Hart's book.

The translation is tempting: the machine takes the core, the person takes the penumbra. It helps, and it misleads on one point. The two pictures measure different things. Hart's penumbra comes from the **words**. Our "does not know" comes from the **trace**. "Within ten days" has little penumbra and becomes a large "does not know" if nobody records the date of the contract. "Sensitive data" has a great deal of penumbra and can be decided by a machine on the day the bank labels every field.

So the question "is this rule clear?" does not replace "what can the machine read?". You need both.

## A forty-year-old quarrel
In 1986, a group at Imperial College announced that it had put part of the British nationality statute into a program. In the same year, Philip Leith published a reply with an undiplomatic title, about fundamental errors in legal logic programming. In his view, the team had a muddled idea of the legal process [@leith1986]. We read the abstract.

The debate came back under another name, **rules as code**: publishing the law also in a form that a program can run. Leith's criticism reappears almost unchanged. Whoever encodes the law does not copy it. They choose a reading and freeze it. [aula:regula60] and [aula:ibscbs] show languages made for this, on texts that are already calculations. Here the question is the one in the middle: security and risk regulations, where one article tells you to make a list and the next tells you to act prudently.

A third tradition came in through the back door. Infrastructure teams began to write files saying what a system may or may not have, and to block changes that break the file. They call it **policy as code**. Ruben Opdebeeck and colleagues examined 10,560 of these files in 499 open projects and found 12 subject categories, with infrastructure and security in front [@opdebeeck2026]. The file says what is forbidden. When the rule comes from a regulation, two more things have to be said: **which reading** of the text it carries out, and **who** approved it. That demand is this lesson's, not the study's.

## What stays with the neighbours
Finding the duty in an article belongs to [aula:norma]. Proving that a control happened, and what an "I found nothing" is worth, to [aula:controleevidencia]. The new controls of Resolution 5,274 are in [aula:cmn5274]. When to block and when to warn, with the arithmetic of warnings, in [aula:fitness] and [aula:tiposfitness]. The choice between a rule and a standard, in [aula:principios].

Four questions remain here. How much of a regulation becomes code, and why does that answer have so many numbers? What happens to the meaning on the way? When does automation satisfy the rule and spoil its reason? And who gains power when the number lives in a program?

# imagine
## What the pool still hides
**The turnstile does not know why it exists.** It checks the card. The reason was to prevent drowning: to get a card, a person took a swimming test. The club stopped asking for the test in March. The turnstile still works, and nobody noticed, because it never checked the test. It checked the card.

**The turnstile changes who gets in.** The grandfather who forgot his card goes home. The thin boy slides underneath. People adapt to what is checked, and the adaptation does not always go where the club wanted.

**Whoever sets the turnstile runs the pool.** The maintenance technician can change the opening hours by turning a screw. He was never elected to the club's board and has no wish to run anything.

**The lifeguard makes mistakes too.** She gets tired, chats, favours the people she knows. The fair comparison is not between a turnstile and a perfect lifeguard. It is between the mistakes of one and the mistakes of the other, and between who can complain about each.

# preveja
## Fifty-two programs for one speed limit
No rule looks more ready for the machine than a speed limit. The fact is a number. The sign is another. Predict: if 52 people each program, alone, the count of violations for the **same** trip, with the same data, will the results be similar?

Lisa Shay and colleagues ran the test. A car with a sensor recorded its speed over a one-hour commute. The number of tickets went from **none** to **one per reading** above the limit. One of the groups received a specification reviewed by someone from law, and the spread shrank without disappearing [@shay2016]. We read the abstract of the chapter, not the full text.

Make your own version. The program below has an invented trip of 60 seconds, and seven defensible readings of "went over the limit".

```svg alt="Speed line over 60 seconds, with four stretches above the dashed limit of 80: one short and low, one long and high, one medium and a one-second peak" legenda="What is in red went over 80. Count the violations before running the program, and write down your rule."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A 60-second drive, with a limit of 80</text><rect x="82" y="137.6" width="17.4" height="10.4" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><rect x="140" y="90.8" width="69.6" height="57.2" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><rect x="221.2" y="106.4" width="52.2" height="41.6" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><rect x="319.8" y="70" width="5.8" height="78" rx="4" fill="#fb8b8b" fill-opacity="0.35"/><path d="M24 158.4L82 158.4L82 137.6L99.4 137.6L99.4 153.2L140 153.2L140 90.8L209.6 90.8L209.6 148L221.2 148L221.2 106.4L273.4 106.4L273.4 163.6L319.8 163.6L319.8 70L325.6 70L325.6 168.8L372 168.8" fill="none" stroke="#6aaeff" stroke-width="3" stroke-linecap="round" /><path d="M24 148H372" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/><path d="M24 200H372" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" /><text x="26" y="142" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">80</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M24 158.4L82 158.4L82 137.6L99.4 137.6L99.4 153.2L140 153.2L140 90.8L209.6 90.8L209.6 148L221.2 148L221.2 106.4L273.4 106.4L273.4 163.6L319.8 163.6L319.8 70L325.6 70L325.6 168.8L372 168.8"/></circle><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">time, one reading a second</text><text x="200" y="248" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">how many violations do you count?</text></svg>
```

```python rodar
from itertools import groupby

LIMIT = 80
# a 60-second stretch, one reading a second
drive = [(10, 78), (3, 82), (7, 79), (12, 91), (2, 80), (9, 88), (8, 77), (1, 95), (8, 76)]
readings = [v for lasts, v in drive for _ in range(lasts)]


def stretches(margin=0, minimum=1):
    above = groupby(readings, lambda v: v > LIMIT + margin)
    sizes = [len(list(g)) for over, g in above if over]
    return sum(s >= minimum for s in sizes)


cases = [
    ("every second above", sum(v > LIMIT for v in readings)),
    ("every unbroken stretch", stretches()),
    ("stretch of 5 s or more", stretches(minimum=5)),
    ("stretch, margin of 10", stretches(margin=10)),
    ("both conditions", stretches(margin=10, minimum=5)),
    ("one per trip", int(max(readings) > LIMIT)),
    ("average of the trip", int(sum(readings) / 60 > LIMIT + 5)),
]
for name, tickets in cases:
    print(f"{name:<24}{tickets:>3}")
```

From 25 to zero, with the same trip. No line is wrong. Each answered a question the text did not ask: what is **one** violation? Is there a margin? How much time counts?

The article had a penumbra nobody could see, because the number 80 drew all the attention. The same goes for "ten days after contracting" and for "access from outside the network". The number is there. The **unit** of counting is not.

## "People trained in law will encode it the same way"
The 52 were programmers. Predict what happens with three people experienced in encoding statutes, faced with the same articles.

Alice Witt and colleagues did this with provisions of the Australian copyright statute. Elias Horner and co-authors, among them Guido Governatori, who signs both papers, summarise the figures. Working separately, the coders gave things the same names in 0% to 10% of cases. **No** rule came out identical, and only 3% said the same in other words. After agreeing a shared vocabulary, exact agreement rose to between 30% and 56% on terms and between 10% and 30% on rules. Counting equivalent ones, rules reached 26% to 53% [@horner2025, p. 25-26].

| | Alone | With an agreed vocabulary |
|---|---|---|
| Identical terms | 0% to 10% | 30% to 56% |
| Identical rules | 0% | 10% to 30% |
| Rules with the same meaning | about 3% | 26% to 53% |

Read the table from two sides. Agreeing the words **first** was what helped most, and it costs one meeting. And even with that, in the best case almost half the rules still said different things. The original paper concludes that technical validation improves similarity and does not replace legal evaluation [@witt2023]. Of that one, we read the abstract.

It is three people and one statute. The number does not travel. The order of work does: glossary first, then the rule.

## "When in doubt, the program will be more generous"
Some people fear that automating will loosen the regulation. Predict what fifteen teams did with an open-ended phrase, "undue hardship", when turning a passage of United States bankruptcy law into a program.

The experiment by Nel Escher and colleagues appears in [aula:ibscbs] for its structural errors. Here the open-ended phrase is what matters. Of the nine teams with only computer scientists, **none** noticed that the phrase was ambiguous. Six repeated it for the user to answer. The six mixed teams did notice, and **five** settled it by replacing the courts' standard with something sharper and **harsher** [@escher2024, p. 21-23]. "Minimal standard of living", for instance, became the official poverty line. Many courts had already forgiven the debts of people above it.

The motive is honest. The people from law thought computers work better with clear lines, and chose the reading that fitted. The tool chose the interpretation.

Keep the question for the next rule you read: *is this threshold here because someone decided it, or because it was what could be programmed?* The authors treat the tilt towards the harsher side as something to investigate, not as a general law [@escher2024, p. 28].

## "A person makes fewer mistakes than the machine"
INSS, Brazil's social security institute, refuses benefit claims in two ways: through staff analysis and through automatic processing. The federal audit court examined refusals from both. Predict which made more mistakes.

Among the **manual** refusals of 2023, 13.20% were faulty. Among the **automatic** ones from January to May 2024, 10.94%. Both are above what the court considers acceptable [@tcu2025]. We read the official news item, not the ruling.

Do not conclude that the machine is better. The periods differ, and so do the claims that reach each queue. Conclude that "leave it to a person" is not another word for safe. The rapporteur pointed to one cause of the human error: productivity was counted by number of cases, and refusing is the quickest way out [@tcu2025]. A person with the wrong target is a machine too.

The case returns in "Break it on purpose", with the report from the inside. There the difference between the two kinds of mistake becomes clear.

# rodar
## The check that almost every dashboard paints green
Go back to the access review. Bento's rule reads the deadline and the signature. Eight invented cases were looked into afterwards, one by one, by Odete. The program gathers the cases with the same trace and answers as the theorem says it must.

```python rodar
from collections import defaultdict

# what the machine sees (days, signature) and the truth
# a person found out later: was it a real review?
cases = [
    (30, True, True),
    (45, True, True),
    (45, True, False),
    (80, True, True),
    (80, True, False),
    (95, True, False),
    (120, True, False),
    (20, False, False),
]
seen = defaultdict(set)
for days, signed, meets in cases:
    seen[days <= 90, signed].add(meets)
names = {(True,): "MEETS", (False,): "FAILS"}
for (on_time, signed), answers in seen.items():
    verdict = names.get(tuple(answers), "DOES NOT KNOW")
    print(f"on time={on_time!s:<5} signed={signed!s:<5}", verdict)
```

Look at the first line. On time and signed: it is the most common case in the bank, and the honest answer is **does not know**. Bento's dashboard showed "meets".

That does not make the rule useless. It is right whenever it says "fails", and that is a real service. The mistake is in the name of the other light. Replace "meets" with **"not refuted"**. A sentence such as "of the 1,200 permissions, 1,143 were not refuted, and 57 fail" says what the machine knows. What to do with the 1,143 is a decision: drawing 30 a month for Odete to open, for example. The size of that sample is in [aula:respostaseguranca].

The honest half of the rule has a good property: an alarm from it needs no debate. To block, use the outer fence. To **let through** with nobody looking, you need the inner one, which is much rarer.

## One percentage, four answers
"How much of the regulation has already become code?" The board wants a number. We will produce four, all of them true.

We chose 20 orders from Resolution 4,893: the 18 in paragraphs 8, 9, 11 and 12 of article 3, which detail vulnerabilities, access, network and certificates, and two deadlines, the one for presenting the annual report by 31 March and the one for reporting a contract within ten days [@cmn4893, art. 3, §§ 8, 9, 11 and 12, art. 8, § 2, II, and art. 15, § 2]. For each, we asked which fence a program can have.

| Mode | What the machine manages | Orders |
|---|---|---|
| **Decides** | Both fences, if the source list is complete | 3 |
| **Refutes** | Only the outer one: it shows failure, not success | 13 |
| **Only locates** | Says whether a document or a tool exists | 4 |

The classification is ours, made by one person, and "Line by line" shows each entry. Someone else would change a few. The volume of checks below is invented.

```sql rodar
create table duty(mode text, how_many int, checks int);
-- machine mode, orders in the rule, checks a month
insert into duty values
  ('decides',       3, 4100),
  ('refutes',      13,  880),
  ('only locates',  4,   20);
select mode, how_many,
  round(100.0 * how_many / sum(how_many) over ()) as pct_orders,
  round(100.0 * checks / sum(checks) over ()) as pct_checks
from duty order by checks desc;
```

```svg alt="Four bars for the same list: 15% decides alone, 80% helps, 100% has some file and 82% of the month's checks" legenda="The first three bars count orders. The last counts checks, with invented volumes. None is false."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">How much of the rule became code?</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">orders the machine decides alone</text><rect x="14" y="66" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="66" width="46.5" height="22" rx="4" fill="#6aaeff" /><text x="332" y="83" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">15%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.4s" repeatCount="indefinite" path="M14 77H60.5"/></circle><text x="14" y="112" font-size="15" fill="#e6edf3" text-anchor="start">orders where it helps</text><rect x="14" y="118" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="118" width="248" height="22" rx="4" fill="#34d399" /><text x="332" y="135" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">80%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="2.8s" repeatCount="indefinite" path="M14 129H262"/></circle><text x="14" y="164" font-size="15" fill="#e6edf3" text-anchor="start">orders with some file found</text><rect x="14" y="170" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="170" width="310" height="22" rx="4" fill="#a9b7c6" /><text x="332" y="187" font-size="17" fill="#a9b7c6" text-anchor="start" font-weight="700">100%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="3.2s" repeatCount="indefinite" path="M14 181H324"/></circle><text x="14" y="216" font-size="15" fill="#e6edf3" text-anchor="start">checks in the month it decides</text><rect x="14" y="222" width="310" height="22" rx="4" fill="#24303f" /><rect x="14" y="222" width="254.2" height="22" rx="4" fill="#f472b6" /><text x="332" y="239" font-size="17" fill="#f472b6" text-anchor="start" font-weight="700">82%</text><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="3.6s" repeatCount="indefinite" path="M14 233H268.2"/></circle><text x="200" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">the same list of 20 orders</text></svg>
```

- **15%** of the orders the machine decides alone.
- **80%** it decides or refutes.
- **100%** have some file that a program can find.
- **82%** of the month's checks belong to orders it decides.

Somebody picks one of these for the slide. Whoever wants a budget for people picks 15%. Whoever sells a tool picks 100%. Neither is lying.

::: teorema Every percentage fits
Take a list with at least one automated order and one that is not. By giving the orders positive weights, the automated share can be **any** number between 0 and 1, ends excluded.
:::

::: demonstracao
Give a total weight of $x$ to the automated ones, shared equally among them, and a total weight of $1-x$ to the others, shared the same way. With $0 < x < 1$, every weight is positive, and the automated share is $x$.
:::

The proof has two lines and a large consequence. A percentage of automation without the **unit**, the **mode** and the **weight** tells you nothing. With all three, it tells you a good deal: "of the 20 orders in this passage, counted one by one, the machine decides 3 and refutes 13".

## The same picture in a list the world uses
Our count has 20 orders and one person classifying. Is there something larger and public?

There is. CIS, an organisation that publishes secure configuration recommendations, has a list for Kubernetes, a system that spreads programs across machines. The open tool kube-bench transcribes the list and labels each recommendation as automated or manual. We counted the file for the newest version it carries, 2.0 [@kubebench].

There are **131** recommendations: 65 automated and 66 manual. Half. And of the 66 manual ones, 38 come with a check command all the same. The program shows something, and a person concludes.

```svg alt="Bars by family: server with 47 automated, 12 with a command and 1 for a person; machines, 12 and 13; etcd, 6 and 1; control plane, 1 and 4; permissions, 11 and 23" legenda="Blue, the program concludes. Yellow, the program shows and the person concludes. Purple, only the person. The last bar has no blue."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Who checks each family of rules</text><text x="130" y="71" font-size="15" fill="#e6edf3" text-anchor="end">server</text><rect x="138" y="54" width="169.2" height="24" rx="4" fill="#6aaeff" /><text x="222.6" y="71" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">47</text><rect x="307.2" y="54" width="43.2" height="24" rx="4" fill="#facc15" /><text x="328.8" y="71" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">12</text><rect x="350.4" y="54" width="3.6" height="24" rx="4" fill="#c084fc" /><text x="362" y="71" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">60</text><text x="130" y="107" font-size="15" fill="#e6edf3" text-anchor="end">machines</text><rect x="138" y="90" width="43.2" height="24" rx="4" fill="#6aaeff" /><text x="159.6" y="107" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">12</text><rect x="181.2" y="90" width="46.8" height="24" rx="4" fill="#facc15" /><text x="204.6" y="107" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">13</text><text x="236" y="107" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">25</text><text x="130" y="143" font-size="15" fill="#e6edf3" text-anchor="end">etcd</text><rect x="138" y="126" width="21.6" height="24" rx="4" fill="#6aaeff" /><text x="148.8" y="143" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">6</text><rect x="159.6" y="126" width="3.6" height="24" rx="4" fill="#facc15" /><text x="171.2" y="143" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">7</text><text x="130" y="179" font-size="15" fill="#e6edf3" text-anchor="end">control plane</text><rect x="138" y="162" width="3.6" height="24" rx="4" fill="#facc15" /><rect x="141.6" y="162" width="14.4" height="24" rx="4" fill="#c084fc" /><text x="164" y="179" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">5</text><text x="130" y="215" font-size="15" fill="#e6edf3" text-anchor="end">permissions</text><rect x="138" y="198" width="39.6" height="24" rx="4" fill="#facc15" /><text x="157.8" y="215" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">11</text><rect x="177.6" y="198" width="82.8" height="24" rx="4" fill="#c084fc" /><text x="219" y="215" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">23</text><text x="268.4" y="215" font-size="15" fill="#a9b7c6" text-anchor="start" font-weight="700">34</text><rect x="14" y="240" width="14" height="14" rx="4" fill="#6aaeff" /><text x="34" y="252" font-size="15" fill="#6aaeff" text-anchor="start">program</text><rect x="134" y="240" width="14" height="14" rx="4" fill="#facc15" /><text x="154" y="252" font-size="15" fill="#facc15" text-anchor="start">command helps</text><rect x="276" y="240" width="14" height="14" rx="4" fill="#c084fc" /><text x="296" y="252" font-size="15" fill="#c084fc" text-anchor="start">person</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M138 48H354"/></circle><text x="200" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">131 recommendations, counted in the file</text></svg>
```

Look at the last bar. The 34 recommendations on permissions and policies are **all** manual. Their wording explains it: "minimise access", "use the administrator role only where required". The machine lists who has the role. It does not know who needs it.

This is not a flaw of whoever wrote the tool. It is the same boundary as in the theorem, in a text that was born technical and written to be checked. A regulation written by a council, with other concerns, is unlikely to do better. That last sentence is our inference.

Raiff Silva's dissertation, at the Federal University of Campina Grande, shows the shape from another angle. He sorted security recommendations into three levels, from those measured automatically to those that need action by the organisation, and looked at how many conditions the collected evidence met: **90%** at the first level, **58%** at the second and **20%** at the third [@silva2024, p. 50, 105]. Our reading: the fall is not laziness about automating. It is the part of the work that leaves no trace on a server.

## Twenty green checks and one doubt
One rule has three answers. What about a dashboard with twenty rules? It needs a way to combine the answers without losing the third.

The logician Stephen Kleene published a table for this in 1938, designed for calculations that may never finish. Besides true and false, there is a value for the undefined [@marcos2026, opening sections]. For "do all the rules meet?", it says: one failure decides it is no; with no failure, one doubt leaves the question open; only with twenty yeses is the answer yes. In numbers, with failure 0, doubt 1 and yes 2, the dashboard is the **lowest** of the values.

```python rodar
MEETS, UNKNOWN, FAILS = 2, 1, 0
NAME = {2: "MEETS", 1: "DOES NOT KNOW", 0: "FAILS"}


def check(disks, expected):
    if any(d == "not encrypted" for d in disks):
        return FAILS
    return MEETS if len(disks) >= expected else UNKNOWN


def dashboard(answers):
    return min(answers, default=UNKNOWN)


print("Python's all([]):", all([]))
print("empty list:", NAME[check([], 2)])
print("one bad in a short list:", NAME[check(["not encrypted"], 2)])
print("19 greens and one doubt:", NAME[dashboard([2] * 19 + [1])])
print("18 greens, doubt, failure:", NAME[dashboard([2] * 18 + [1, 0])])
for n in (1, 5, 20):
    print(f"{n:>2} checks, 2% doubt each:", f"{1 - 0.98**n:.0%} of days with a doubt")
```

The first line is the trap in "Break it on purpose". In Python, "every item in an empty list passes" is true. The language of Open Policy Agent, widely used for policy as code, does the same and warns you in the manual: if the set is empty, the statement with `every` is true [@opa2026]. Both follow classical logic. The one who has to say that two disks were expected is you.

The third line of output is less obvious. An incomplete list with one bad disk already answers "fails". To refute, the list does not have to be whole. To approve, it does.

The last three are the price of the single number. With 2% doubt per check, and independent checks, a dashboard of twenty rules wakes up without an answer **one day in three**. It is tempting to treat the doubt as green. The repair is a different one: show three counts side by side, meets, fails and does not know, and put a name next to the third.

## Run the rule on the past before switching it on
There is a cheap rehearsal that almost nobody does: apply the new rule to last month's requests, blocking no one, and look at **who** would have been stopped.

A fictional cooperative wants to stop registrations with an incomplete address. The rule is "no house number, or a postcode that does not match". There were ten thousand requests in the month.

```sql rodar
create table request(area text, number text, code_ok boolean);
insert into request select 'town', 'yes', true
  from range(9600);
insert into request select 'town', 'yes', false
  from range(60);
insert into request select 'rural', 'no', true
  from range(140);
insert into request select 'rural', 'yes', true
  from range(200);
select area, count(*) as requests,
  count(*) filter (number = 'no' or not code_ok) as stopped,
  round(100.0 * count(*) filter (number = 'no' or not code_ok)
        / count(*), 1) as pct
from request group by all order by area desc;
```

In total, 200 in 10,000 stop: **2%**. It looks prudent, and it is the number that would go into the minutes. By area, 0.6% stop in town and **41%** in the countryside, where many houses have no number.

The rule sees the fact, and there is a single answer. The two questions of the first pass were answered "yes". A third was missing: **does the trace mean the same thing for everyone?** "No number" is carelessness in town and the true address in a rural area.

Three precautions make the rehearsal useful. Split the result by group before looking at the total. Read ten blocked cases, with a name and a story, and not only the count. And invite to that reading someone who serves the group, because the column that matters may not even exist in your table. The same idea, applied to models, is in [aula:shadow].

## The rule ages too, and that changes the queue
"Your turn" worked out in how many months a rule pays for itself: building divided by the monthly gain. That sum assumed nothing changes. Regulations change, and the bank's own decisions change more.

::: teorema The gain that is left
A rule costs $B$ hours to build and saves $g$ hours a month. Each month, with chance $p$, something changes and forces you to reread and redo, at a cost of $R$ hours. On average, the monthly gain is $g - pR$. If it is positive, the rule pays for itself in about $B/(g - pR)$ months. If $p \ge g/R$, it **never** does.
:::

::: demonstracao
The average spent on change in a month is $p \cdot R + (1-p)\cdot 0 = pR$. The average balance of the month is $g - pR$, and that of $m$ months is $m(g - pR) - B$. It reaches zero at $m = B/(g-pR)$ when $g > pR$, and never does if $g \le pR$, which is the same as $p \ge g/R$. These are averages: an unlucky year may hold three changes.
:::

```python rodar
def months(build, gain, chance, redo):
    net = gain - chance * redo
    return build / net if net > 0 else None


rules = [
    ("regions", 40, 8, 1 / 24, 12),
    ("access", 120, 20, 1 / 6, 60),
    ("access, 1 every 3 months", 120, 20, 1 / 3, 60),
]
for name, b, g, p, r in rules:
    m = months(b, g, p, r)
    text = f"{m:.1f} months" if m else "never pays off"
    print(f"{name:<27} no change {b / g:.0f} months, with change {text}")
print("chance that wipes out the access gain:", f"{20 / 60:.0%}")
```

The numbers are still invented, and the order of priorities has changed. The regions rule barely feels it, because the list of countries changes little. The access rule doubles its payback time if the bank touches the criterion every six months. If it does so every three, the automation becomes a job.

So before "how long does it take to build?", ask **"how many times has this changed in the last two years?"**. The version record of the policy answers. And the sum suggests a way out: take out of the program whatever changes often. If the "90" lives in a table, and not in the code, $R$ falls from 60 hours to a conversation and one line.

What this sum does not see is risk. A rule that does not pay for itself in hours may be worth it for the harm it prevents. Say that aloud, with the harm beside it, instead of inflating the gain.

# linhas
## The twenty orders, one by one
This is the classification behind the 15%, 80% and 100%. The text is paraphrased; check the original [@cmn4893, art. 3, §§ 8, 9, 11 and 12].

| Order | Trace that refutes | Mode |
|---|---|---|
| § 8, I. Periodic tests on systems | Last test older than the bank's deadline | Refutes |
| § 8, II. Scans for rogue devices | The same | Refutes |
| § 8, III. Periodic analysis of resources | The same | Refutes |
| § 8, IV. Penetration tests | More than a year without a test | Refutes |
| § 8, V. Timely correction | Flaw open beyond the bank's deadline | Refutes |
| § 9, I. Limit access to the network | Unregistered device with a live session | Refutes |
| § 9, II. Periodic and timely review | Permission not reviewed in time | Refutes |
| § 9, III. Several factors for outside access | Outside entry without a second factor | Decides |
| § 11, I. Segment the network | Open path between office and production | Refutes |
| § 11, II. Firewall rules and monitoring | Exposed port not on the list | Refutes |
| § 11, III. Criteria for outside connections | Missing document | Only locates |
| § 11, IV. Measures against improper connections | Missing measure | Only locates |
| § 11, V. Processes for unusual events | Missing tool | Only locates |
| § 11, VI. Authorised devices only | Unauthorised device on the network | Refutes |
| § 12, I. Monitor the use of certificates | Certificate with no record of use | Refutes |
| § 12, II. Safekeeping procedures | Missing document | Only locates |
| § 12, III. Prevent the sharing of keys | The same key in two places | Refutes |
| § 12, IV. Validate revoked certificates | Revoked certificate that was accepted | Refutes |
| Art. 8, § 2, II. Report by 31 March | Date of presentation | Decides |
| Art. 15, § 2. Report within ten days | Dates of contract and of notice | Decides |

Three remarks on the table, in order of importance.

**"Decides" has small print.** The ten-day deadline is decidable only after a person has said that the service is **relevant**, a word that [aula:cmn4893] studies. The machine decides the second half of a question whose first half is not its own. And § 9, III, depends on a complete list of outside entries.

**Almost every "refutes" needs a decision by the bank first.** The number of days, the list of ports, the register of devices. The regulation does not bring them. The partial exception is the penetration test, for which another article sets a minimum of once a year [@cmn4893, art. 22-A, I].

**The "only locates" ones mislead most.** "There is a document called connection-criteria.pdf" is a fact, and a program checks it in a second. If it goes on the dashboard in the same colour as the others, the dashboard starts to measure the existence of files.

## Every adjective in the regulation hides a signature
Take the second line of § 9: periodic and **timely** review. A guide from NIST, the United States standards institute, has a clean way of opening up sentences like this. One requirement in its catalogue says to disable temporary accounts after a period defined by the organisation. The assessment script splits it into two separate statements: **the period has been defined**; and **the accounts are disabled after the period** [@nist8011, p. 42].

The first is a decision by people, with a date and a name. The second is a comparison. Whoever merges the two into one rule hides the decision inside the comparison.

| Word in the text | Missing decision | Who signs | After that, the machine compares |
|---|---|---|---|
| Periodic | How often | Owning area and compliance | Date of the last one with the interval |
| Timely | How many days, by severity | Owning area and risk | Age of the flaw with the limit |
| Adequate | In relation to what | Legal, with the area | Almost nothing: only what became a list |
| Improper | What is proper | Owning area | What turned up with what is listed |
| Relevant | Criteria and who applies them | Whoever the policy names | Whether there is a classification, and its date |

The same guide has a note worth a poster. Where assessing something automatically is not efficient, a manual test, an examination or an interview is used [@nist8011, p. 42]. And NIST's assessment catalogue treats the three methods, **examine, interview and test**, as parts of the same craft, not as stages to outgrow [@nist80053a, section 2.4.2]. The interview is not automation that is not ready yet.

## A requirement has six parts, and the rule tends to lose two
Immanuel Kunz and colleagues, from a German research institute, propose taking each requirement apart into six pieces before writing any check: who must act, the action, the resource it acts on, the means, the scope and the purpose [@kunz2026, p. 5]. Not every requirement carries all six. We applied them to § 9, III, which asks for several authentication factors to enter the institution's network from outside.

| Part | In the text | In Bento's rule |
|---|---|---|
| Who | The institution | Jequitibá |
| Action | Implement | Require |
| Resource | Access to the corporate network | The entries on the network team's list |
| Means | Multiple factors | Second factor switched on |
| Scope | From outside environments | **Only the virtual private network** |
| Purpose | Not stated in this item | **Blank** |

The translation lost things in the last two rows. The scope shrank: the portal of the supplier that repairs the cash machines is also an outside entry, and was not on the list. And the purpose stayed empty. Without it, nobody notices that a second factor sent to the **same** compromised computer satisfies the rule and does not help.

The method asks you to write down what is missing, instead of filling it in with what seems natural. The authors themselves say they do not expect to translate every requirement in full. Their aim is to lighten the load on manual checking, including by keeping in the same place the evidence that a person produces [@kunz2026, p. 9].

## Forty-five minutes with Karina
Karina has four hours a week. Asking her to "validate the rule" spends one of those hours and returns a "looks fine". The Witt study suggests a better order, because a shared vocabulary was what brought the coders closest. The script below is this lesson's own.

**Ten minutes, the words.** Three or four terms, one per line. "Review: someone who knows the work looks at each permission." "Contractor: anyone not on the payroll, including the school's intern." Whoever programs uses those names in the file.

**Twenty-five minutes, the cases.** Bento brings eight situations **without** the answer. Karina answers aloud, and someone takes notes.

| Situation | Karina answers |
|---|---|
| Reviewed 89 days ago | Meets |
| Reviewed 91 days ago, and the reviewer was on leave | Fails; the leave explains it and does not change it |
| 214 approved in four minutes | I do not know; I want to see it |
| Reviewed yesterday by someone who has left the company | Fails |
| Permission created today, never reviewed | Meets until day 90 |
| The staff list did not arrive | I do not know |
| A loading robot, with no person behind it | "Who owns the robot?" |
| A director's permission, reviewed by the director | Fails |

**Ten minutes, what was surprising.** Nobody had foreseen the robot. The last row created an order that was in no document: nobody reviews themselves.

The table is the part Karina signs. She has not read a line of code. And the eight cases run with the rule, every day, as a rehearsal. If one day an answer changes, somebody has touched the reading.

## Four layers, and who may touch each one
```svg alt="Four stacked boxes: text, from the regulator; reading, from legal; number, from the owning area and compliance; code, from the team" legenda="Read from top to bottom. Each layer has a different person who signs. Igor's change, in Break it on purpose, was in the third box, through the door of the fourth."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Four layers, four signatures</text><rect x="14" y="44" width="172" height="40" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="100" y="70" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">text</text><text x="214" y="70" font-size="15" fill="#e6edf3" text-anchor="start">the regulator</text><path d="M100 84V94" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" /><rect x="14" y="96" width="172" height="40" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="100" y="122" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">reading</text><text x="214" y="122" font-size="15" fill="#e6edf3" text-anchor="start">legal</text><path d="M100 136V146" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" /><rect x="14" y="148" width="172" height="40" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="174" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">number</text><text x="214" y="174" font-size="15" fill="#e6edf3" text-anchor="start">owner and compliance</text><path d="M100 188V198" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round" /><rect x="14" y="200" width="172" height="40" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="100" y="226" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">code</text><text x="214" y="226" font-size="15" fill="#e6edf3" text-anchor="start">the team</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M100 44V240"/></circle><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">number changed? not a code change</text></svg>
```

An automatic rule that comes from a regulation has four layers, and each changes for its own reason.

1. **Text.** The article, with the date of its wording. Only the regulator changes it.
2. **Reading.** "We take periodic review to require looking at each permission, not approving in bulk." It changes when legal changes its mind, or when guidance arrives.
3. **Number.** 90 days; regions A and B; two factors. It changes when the bank accepts more or less risk.
4. **Code.** How the comparison is made. It changes when the system changes.

When all four live in the same file, whoever can change the last can change the three above it, and the screen shows it all with the same face: one different line. Separating them needs no new tool. The number goes into its own file, and the tool that stores the code starts to require, for that file, the approval of someone outside the team.

The study of the 499 projects shows that this care matters. Among changes to policy files, the most common was tidying up without changing the effect, at 30.9%. Then came **tightening** the rule, at 21.2%, fixing a defect, 17.4%, and **loosening** it, 16.3% [@opdebeeck2026, p. 9]. One change could have more than one reason. Tightening and loosening together come close to one change in three. All of those altered what is allowed. In half the projects, a quarter of the developers or fewer touched these files.

They are open projects, with no regulator behind them. They serve to show how often a change to a rule arrives dressed as a change to code.

## The sheet for one rule, filled in
::: exemplo Jequitibá's rule 7: access review
**Text.** Resolução CMN 4.893, art. 3, § 9, II, added by 5.274, of 18 December 2025. Read on 30 December 2026.
**Reading.** Each permission is looked at by someone who knows the person's work. Approving in bulk is not a review. Eight cases answered by Karina, 12 March 2026.
**Number.** 90 days. Contractors, whom the text singles out, are reviewed first. Access team and Lauro, 20 March 2026.
**Trace.** Date of the last review; who reviewed; how many permissions in the same minute.
**Mode.** Refutes. Does not decide.
**Fails.** Past the deadline, or with no reviewer.
**Does not know.** More than 20 permissions approved in the same minute; staff list more than a day old; fewer than 1,000 permissions on the list, because the usual figure is close to 1,200.
**Not refuted.** Everything else. Draw 30 a month for Odete.
**Rehearsal cases.** One that must fall, one that must pass, one that must raise doubt, and the empty list.
**Exception.** Only with a name, a reason and a last day. Today: 2.
**To be reread on** 20 March 2027, or on the day the article changes.
:::

The names and numbers are invented. The field that causes most discomfort is **mode**. Writing "refutes, does not decide" stops someone, six months later, from adding the rule to the pile of those that decide.

The field that takes most work is **rehearsal cases**. In an experiment where fourteen people encoded passages of Italian law, writing the cases for testing took the same time per character as encoding the norm itself, and the authors had not expected that [@cristani2025, p. 7]. Encoding took two hours a page on average, from 54 minutes to almost four hours [@cristani2025, p. 8]. Whoever budgets only for the rule has budgeted for the smaller half.

The same experiment is a caution against this lesson. Its authors conclude that encoding law is a reliable process, with a 6% error rate [@cristani2025, p. 8]. They measured correctness against rehearsal cases built in the study itself. Witt and colleagues measured one person against another, and the picture was far worse. Both can be true: each person encodes well **the reading they made**.

## The rule is a control too, and answers to the regulation
An automatic rule does not stand above the resolution. It is one of the monitoring mechanisms that article 21 says to set up, and so it inherits three duties from the text.

**Someone tests it.** The mechanisms go through periodic tests by internal audit, where applicable [@cmn4893, art. 21, § 2]. "Who tests the rule?" is a question audit can ask tomorrow. The rehearsal cases are half of the answer.

**It leaves a record.** The data and records of these mechanisms stay available to the Central Bank for five years [@cmn4893, art. 23, VIII]. When that period starts is a doubt that [aula:controleevidencia] discusses. For a rule, keeping the result does not settle it: in 2029, someone will see "not refuted" in May 2027 and ask **with which number**. Keep the version of the rule together with the answer.

**It corrects.** The same article asks you to identify and correct deficiencies. A rule that has been red for a hundred days, with everyone used to it, shows that the first half works.

The reading that an automatic rule is one of these mechanisms is this lesson's. It looks natural, and it is still for Karina to confirm.

## Six answers, not two
The author's practice in design reviews uses more lights than the traffic signal. It is not research; it is experience. Together with the three from the first pass, that makes six:

| Answer | What it means | Who acts |
|---|---|---|
| **Meets** | Both fences confirm | Nobody |
| **Fails** | The outer fence fell | The owning area, by the deadline |
| **Does not know** | The trace is not enough, or did not arrive | Whoever looks after the source of the data |
| **Waits for something outside** | Our side is ready, and another team or company is missing | Whoever chases it, with a date |
| **Departs, on record** | Does not meet, someone accepted it, there is an end | Whoever signed |
| **The rule has to change** | The case is legitimate, and the rule did not foresee it | Whoever signs the reading |

The fourth protects against an optimistic "meets". The fifth is an exception with an owner, the subject of [aula:alcada]. The sixth is the most valuable and the least used: it says the flaw is on our side. Without a place for it, the team uses the fifth for ever, and the wrong rule collects a hundred right exceptions.

# quebre
## The perfect rule, the lorries and what it was not watching
If any rule was made for the machine, it is the one on driving hours. Lorry drivers in the United States have a limit on working hours, so that they do not drive while sleepy. For decades, control was a paper logbook. Garry Gray and Susan Silbey listened to drivers who described it bluntly: lying in the logbook was common, and the company knew [@gray2014, p. 120].

In December 2017 an electronic device, hard to cheat, became compulsory [@walton2020]. The fact became visible. There is a single answer. Both questions of the first pass get a "yes".

Alex Scott, Andrew Balthrop and Jason Miller compared small firms, which were forced to change, with large ones that already used the device. They used millions of roadside inspections. The rule was obeyed more. And the small firms most affected appear to have started driving more dangerously. Their crash counts **did not fall** relative to the large firms, and may have risen [@scott2020]. We read the abstract of the paper.

The outreach piece from one author's university gives the proportions. In one-truck firms, 43% fewer violations of hours and 26% more violations for unsafe driving, such as speeding [@walton2020].

```svg alt="Green bar going down, 43% fewer violations of hours; red bar going up, 26% more violations for unsafe driving; a lorry drives above" legenda="Down is fewer, up is more. Both bars are the same group of firms, before and after the device became compulsory."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Watched got better, unwatched got worse</text><path d="M20 140H380" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" /><rect x="70" y="140" width="80" height="86" rx="4" fill="#34d399" /><text x="110" y="190" font-size="19" fill="#0f1419" text-anchor="middle" font-weight="700">-43%</text><rect x="250" y="88" width="80" height="52" rx="4" fill="#fb8b8b" /><text x="290" y="121" font-size="19" fill="#0f1419" text-anchor="middle" font-weight="700">+26%</text><text x="110" y="130" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">watched</text><text x="290" y="78" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">not watched</text><text x="110" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">hours of work</text><text x="290" y="164" font-size="15" fill="#e6edf3" text-anchor="middle">unsafe driving</text><g class="move"><animateTransform attributeName="transform" type="translate" values="-10 0;250 0;-10 0" dur="7s" repeatCount="indefinite"/><rect x="20" y="44" width="40" height="22" rx="4" fill="#6aaeff" /><rect x="62" y="50" width="16" height="16" rx="4" fill="#facc15" /><circle cx="32" cy="69" r="5" fill="#a9b7c6"/><circle cx="66" cy="69" r="5" fill="#a9b7c6"/></g><text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">violations, one-truck firms, United States</text></svg>
```

The authors' explanation comes from criminology: the offence is **displaced** to where nobody is looking. The day now had an hour at which it ended, and the delivery still had an hour at which it was due. What was left was to speed up.

::: limite What this case does not prove
It is one country, one sector and a little over a year and a half of data. The effect shows up in small firms. Being less tired may have saved people whom the count does not separate. And the authors speak with caution: the firms "appear" to have changed, and the number of crashes "may" have risen.
:::

The lesson is not "do not automate". It is another. The **reason** for the rule was to arrive alive. The rule measured hours. While the logbook lied, the distance between the two stayed hidden. The device exposed it. Before switching on a rule that will really be obeyed, ask the area two questions: *what will become harder for you? And where will that go?*

## Six hundred and twenty-three scenarios, and no paper to explain them
Between January and June 2025, the automatic routine at INSS, Brazil's social security institute, concluded 543,419 claims for six types of benefit. It refused 280,231 [@inss2026, p. 12]. The institute's own internal audit went to see how it decided, in a report dated 6 January 2026.

The first finding is about documents. The routine works through "scenarios", combinations of answers and data that lead to a decision. There were 623 on file, 536 of them active. Audit asked for their description. The department answered that it **did not have** a report specifying them all [@inss2026, p. 14]. The system showed the code and the name of each [@inss2026, p. 15]. One type of benefit was being refused and granted by machine without appearing in the ordinance that governs the automation.

Translate that into the four layers. The text existed. The code existed. The reading and the number, in the middle, lived only inside the program.

The second finding is about the trace. For survivors' pensions, the routine used answers to questions on a form. One of them: "is this an emancipated child?". To emancipate is to make a minor legally responsible for themselves, under certain conditions, and there is a minimum age. Somebody answered "yes" for a child aged **1** [@inss2026, p. 21]. The claim was processed. The date of birth was in the same record.

In another case, the form asked a representative what **his** relationship to the deceased was and whether **he** had a disability. He told the truth about himself. The benefit was for an 11-year-old boy, the deceased's son, and it was refused [@inss2026, p. 21]. In a third, the person ticked that they had no documents proving the partnership and attached the documents, in the field with that name. The routine read the tick and did not open the attachment [@inss2026, p. 18-19].

Of the 261 refused claims the team examined, in **110**, or 42%, the refusal rested on information that did not match the attachments or the government database [@inss2026, p. 26]. Fifteen were reversed after a new claim. Every one of those reversals was made **by people** [@inss2026, p. 26].

Now for the comparison left hanging in "Predict". The automation was wrong at a rate similar to that of people, according to the audit court. The mistake, though, was of another kind. A tired member of staff goes wrong here and there. A badly written rule goes wrong **in every identical case**, on the same day, and with the same confidence.

### What the dashboard measured
The automation had a target: 55% of claims concluded by machine by December. And a single indicator, the percentage concluded automatically [@inss2026, p. 52-53]. It did not separate grants from refusals. It did not count how many people came back with the same claim, which happened with 78 of the 261 [@inss2026, p. 26].

It is the "percentage of automation" from "Watch it unfold", with hundreds of thousands of claims behind it. It rose in the same way when the decision was good and when it was bad.

::: limite How to read this audit
The report is by INSS itself, and that counts in its favour: the house wrote down its own flaw. The sample was drawn from **refused** claims and from six types of benefit. It does not hold for all the institute's automation, nor does it say how many refusals were wrong in the end. The audit court returned to the subject in June 2026 and ordered changes, so that people are told about pending items that could raise the value of their benefit [@tcu2026]. We read the report in the parts cited, and the court's news item.
:::

The recommended repair fits any company: map and document **all** the scenarios, update the internal regulation, send to a person the cases in which the data contradict each other, and measure reversals and repeat claims alongside speed [@inss2026, p. 55-57].

## When it worked, and why
It would be dishonest to stop at the failures. Martin Kellogg and colleagues put automatic verifiers in place of part of the code audit at a large cloud company. One of the checks was: does every encryption key have at least 256 bits?

Seven core service teams began to run the check on every change. The **external** auditors accepted the result as evidence [@kellogg2020, p. 2, 8]. In 1,426 runs, there were three alarms, quickly dealt with. And something turned up that nobody was looking for: four services had been handing over **incomplete** evidence in the manual audits. The teams had not realised that certain passages also created keys [@kellogg2020, p. 9].

What does this case have that the others lacked?

- **Both fences.** The verifier was built never to let a failure through. When it cannot prove, it rejects. The authors say auditors prefer manual examination to a tool that might miss a defect [@kellogg2020, p. 8].
- **The complete list.** It reads all the code, not a sample chosen by the team.
- **A narrow question.** "At least 256 bits" was already a number. The regulation behind it says "strong encryption". Someone had done the translation earlier.
- **Work that disappears.** It replaced a task the teams hated.

Now for the size of the gain. One developer estimated the saving at **two hours every six months**, per team and per control [@kellogg2020, p. 9]. It is little for a slide. The larger gain was another: no longer having to trust that the team had remembered everything.

The authors go further and bet that every check now done by reading code can be automated [@kellogg2020, p. 10]. Notice what the sentence includes. It speaks of checks **already** written to be carried out by someone who does not know the system. The hard translation happened before they arrived. Three of the four authors were from the company, and the first did part of the work as an intern there [@kellogg2020, p. 1]. That does not invalidate the numbers and deserves to be said.

## The program that writes the rule, and the exam it marks itself
Language models already write rules from sentences. Vatsal Gupta and Darshan Sreenivasamurthy gave 485 access control sentences to such a tool. It discarded the ambiguous ones and was left with 389. Of these, 95% became a file that the program accepts [@gupta2026, p. 4].

"Accepts" means that there is no spelling mistake in the code. Meaning was measured with tests, and the tests were generated by the tool itself. In cases that should **allow**, 82% passed; in those that should block, 99%. The authors point out the risk: they intend to separate whoever writes the rule from whoever writes the test, so that the two do not go wrong together [@gupta2026, p. 4].

Two numbers deserve a second look. The ambiguous sentences left before the count: 96 out of 485. They are the ones that would give Karina work. And a rule that blocks everything passes 100% of the blocking tests.

Horner and colleagues measured models against an encoding made by specialists, of a consumer protection code. They found results close to the specialists', when the models were well guided. And they found a flaw that instructions did not cure: the sentence that refers to **another** paragraph. The model made up a name for the clause cited and did not connect it to the real clause. The rule sat there, correct in form, never firing [@horner2025, p. 26]. A rule that never fires is green every day.

A reasonable way out: the model writes the draft and proposes the hard cases. A person who has **not** seen the draft writes what each case should answer. It is the separation that Gupta and Sreenivasamurthy still plan. Whether it works in this use is our bet.

## From 90 to 120, at 6.40 on a Tuesday evening
Igor, from Bento's team, gets a message from Rui, the collections manager. The scene, the names and the numbers are invented.

**Rui:** "On Friday, 31 contractors on the campaign lose their access. Their review has expired. Selma, who does the reviews, is on holiday. The campaign runs until the 20th. Can you hold it?"

Igor opens the rule's file. There is a `90`. He writes `120`, with the description "adjust threshold". A colleague approves in four minutes. The dashboard turns green. Rui sends a heart.

Five weeks later, Karina is reading the list of changes for something else and stops at that line. She had signed 90 days.

### Nobody did anything in secret
**Rui** had 31 people about to stop, hired by the day, and a target that was not his. He asked for help from the person who always helped. He did not know that "90" was a legal decision. He thought it was a setting.

**Igor** followed the process he was given. The tool asked for one approval, and he got it. Nobody had ever told him that this number was of another nature. Solving things in ten minutes is what the team praises in him.

**Bento** answers for two curves: rules live and alarms open. Both improved on Tuesday.

**Karina** has four hours a week for technology. A question to her comes back, on average, in nine days. Rui had three.

**Lauro** will have to explain, in the annual report, why the bank kept to 120 days while saying 90.

And there are those who are not in the conversation: the customers whose data those 31 accounts can reach, and Selma, who came back from holiday responsible for a review that the system says is up to date.

One detail complicates the case, on purpose. The regulation says "periodic and timely". It **does not say 90.** A hundred and twenty days might even be defensible, with a reason. What was broken was the bank's own decision, and the right of the person who signed it to know.

### Whoever writes the number writes the policy
Mark Bovens and Stavros Zouridis described this shift in public bodies more than twenty years ago. When the system decides, the power to choose leaves the counter and goes to those who design the system. They ask who controls the power of these people [@bovens2002]. Danielle Citron was harsher: when rules are put into programs, programmers inevitably alter them, in a way that the public and the courts cannot review [@citron2008]. Of both, we read the abstract. They deal with the state. Carrying them over to a bank is our step.

A common suspicion is that technical teams always loosen. The study of open projects points the other way: changes of effect tightened more often than they loosened [@opdebeeck2026, p. 9]. Igor is not a pattern. The risk is that the change is **invisible** in both directions.

And why did Rui not go to Karina? Gray and Silbey observed factories, lorries and laboratories. People who talk often with whoever looks after the rule tend to see them as an **ally**. People who have autonomy and almost never meet them tend to see them as an **obstacle** [@gray2014, p. 122, 127]. Ruthanne Huising compared two groups that looked after safety rules in laboratories. One went to the bench every week and also did the dull work, such as dealing with contaminated waste. The other outsourced that part and turned up for the annual inspection. The first got scientists to comply of their own accord. The second collected complaints and lost the role [@huising2014]. We read the abstract. It is an observational study, with two groups. It suggests that Karina's authority is built on an ordinary Wednesday, not in the legal opinion.

### Three ways out, and the price of each
**Go back to 90 today and open a case.** It is clean on paper. The 31 stop, in the middle of the campaign. Igor becomes the example, and the next person to touch a number will write an even vaguer description.

**Accept 120 and sign afterwards.** Nobody stops. The bank teaches that the way is to change first. And Karina starts signing what has already happened, which is the opposite of deciding.

**Separate the number and give it a quick way through.** The 31 become an exception with a name, a reason and an end on the 20th. The number goes back to 90 and moves to a file that changes only with approval from Karina or Lauro. In return, the two promise an answer within **one working day** for requests with a deadline.

The third is the one we choose, and it is expensive. The one-day promise eats one of Karina's four weekly hours. Two new rules will wait another month. And Lauro has to write in the report that, for five weeks, the agreement was broken. The temptation to say "it was only an adjustment" will appear. The channel, if anyone asks for the line to be deleted from the history, is the integrity office.

::: exercicio The comment on the change
It is Tuesday, 6.44 in the evening. You have been asked to approve Igor's change: `90` to `120`, "adjust threshold". Write the comment, in up to 90 words. Igor will read it today and audit will read it some day. Do not use the words "wrong" or "forbidden".
:::

::: solucao
One version: "Igor, this number is a decision signed by Karina and Lauro on 20 March, because of art. 3, § 9, II. I cannot approve on their behalf. Rui's problem is real and has a deadline. I suggest an exception for the 31, until the 20th, with the name of whoever answers for it. I have already written to Karina with the three facts and asked for an answer by 3 tomorrow. If she cannot, I will speak to Lauro. Shall we draw up the list together now?"

**Marking, from 0 to 5.** One point each: says whose decision it is; recognises Rui's need; offers a route that fits the deadline; takes on a step of your own, with a time; can be read by audit without exposing Igor. Take off a point if the comment gives a lecture on governance.
:::

**One step up.** A principal does not correct the line. She corrects the fact that a legal decision and a font size live in the same kind of file, with the same door. She looks for the other numbers like it, and there are fourteen. A director looks at two numbers she produced herself: the target of "rules live", which Bento was given in January, and Karina's four hours, which she approved in the budget. With a nine-day queue, she had already chosen who would write the policy. She had only not told anyone.

## Who pays when the rule is automatic
**Those at the edge.** The child whose form was filled in by someone else. The customer with two surnames. The rule was written for the middle, and the edge has nobody to call.

**Those who need to contest.** A person's decision has a name. A scenario's decision has a code. If the automatic decision affects someone and uses personal data, Brazilian law provides for a request for review, the subject of [aula:titular].

**Those who had the work before.** The reviewer who checked by hand knew why three permissions were odd. When the rule replaces her, that knowledge walks out of the door. Ask her to write the rehearsal cases, with her name on the sheet.

**Those left with the "does not know".** Doubts do not vanish. They gather in a queue, on someone's lap. If there are 60 a day, the person learns to say "meets".

## When not to automate
- **The text has only now changed**, and nobody yet knows how it will be read. Write the reading first.
- **The trace comes from the person being assessed**, who gains if it looks good. The number will improve, and nobody knows about the rest. Kunz and colleagues, who defend compliance metrics, warn that they lose their value when they become targets [@kunz2026, p. 12].
- **What is at stake is large, rare and cannot be undone.** Closing someone's account. Declaring a crisis. The machine brings the facts.
- **It happens three times a year.** Two people and a list cost less.
- **Nobody will look after the "does not know".** Without an owner for the third answer, you will have a two-answer rule that sometimes lies.

# agora
## On Monday: one rule in one hour
Choose an automatic rule that already exists and that someone says comes from a regulation. Do not choose the most important. Choose the one that turns up most in the report.

1. **Ten minutes: find the text.** Article, paragraph and date of the wording. If nobody knows, write "origin unknown". That is a finding.
2. **Ten minutes: find the number.** Who chose it? Where is it signed?
3. **Fifteen minutes: test the fences.** Make up a situation that passes the rule and breaks the regulation. Make up another that falls to the rule and meets it. If you found the first, the green light is now called "not refuted".
4. **Ten minutes: empty the list.** In a rehearsal copy, run the rule with no data at all. What does it answer?
5. **Ten minutes: look at the last five changes.** Did any of them alter what is allowed? Who approved it?
6. **Five minutes: write the sheet**, with the missing fields left blank. A visible empty field is worth more than an invented sheet.

## Exercises
::: exercicio 1. Basic: decides, refutes or only locates?
Classify, and say what would change the mode. **(a)** "The responsible director must have been appointed." **(b)** "The contract must state the countries where the data may be kept." **(c)** "Management resources must be adequate for monitoring the service."
:::

::: solucao
**(a) Decides**, if there is an official record of appointments. The answer is yes or no. Whether the director does the job is another question. The regulation also asks that there be no conflict of interest [@cmn4893, art. 7, sole paragraph], and that goes back to people.

**(b) Refutes**, in most places. A program that looks for country names in the contract finds their absence. If it finds "Ireland", it does not know whether that is where the data sit or the address of the court. It becomes **decides** when the location becomes a field filled in by whoever read the clause. The reading is still human, and was done once.

**(c) Only locates.** "Adequate" depends on the service. It changes to **refutes** if the bank writes down a minimum, such as "alert of downtime within five minutes". Whoever wrote the minimum answers for it.
:::

::: exercicio 2. Intermediate: the percentage on the slide
An area has 40 orders. The machine decides 4, refutes 16, only locates 12, and does nothing on 8. The 4 it decides account for 9,500 of the month's 10,000 checks. The director's slide says: "95% of compliance automated". Rewrite it in up to two lines, without losing the good news.
:::

::: solucao
The sums: 4 of 40 is 10%; 4 plus 16, 50%; with the 12, 80%; by checks, 95%.

One version: "Of the 40 orders, the machine decides 4 and points out failures in another 16. Those 4 cover 95% of the month's checks, which gave X hours back to the team. The other 20 depend on people, and here is who they are."

The good news is real: the volume came off somebody's back. The mistake on the slide is the word **compliance** next to a weight made of **checks**. Whoever writes "95%" and is asked about the other 5% will discover, in front of the board, that they are 36 orders.
:::

::: exercicio 3. Intermediate: how much the rule can change
A rule costs 80 hours to build and saves 10 a month. Each change in the criterion costs 25 hours. **(a)** At what monthly chance of change does it never pay for itself? **(b)** If it changes on average every five months, how long does it take to pay off? **(c)** Keeping the number in a table costs 15 more hours now and cuts each change to 5 hours. Is it worth it?
:::

::: solucao
**(a)** $p \ge g/R = 10/25 = 40\%$ a month.

**(b)** $p = 1/5$. The balance is $10 - 0.2 \times 25 = 5$ hours a month. That is $80/5 = 16$ months. With no change, it would be 8.

**(c)** The balance rises to $10 - 0.2 \times 5 = 9$. That is $95/9 \approx 10.6$ months. It is worth it: you spend 15 hours and the rule pays off five months sooner. It is also worth it for a reason outside the sum: the number gets a door of its own, and Igor's Tuesday does not happen again.
:::

::: exercicio 4. Advanced: prove it
Two orders, A and B. For each, a rule answers "meets", "fails" or "does not know", and **never** gives a wrong verdict. The dashboard combines the two by the lowest value. **(a)** Prove that the dashboard also never gives a wrong verdict on "A and B both meet". **(b)** Show with an example that it may answer "does not know" when the right answer is within reach of a rule that read both traces together.
:::

::: solucao
**(a)** If the dashboard says "meets", the lowest value is the highest possible, and both rules said "meets". Since they are never wrong, A and B meet. If the dashboard says "fails", at least one said "fails". It is not wrong, so that order does not meet, and "A and B" is false. If the dashboard says "does not know", it asserts nothing.

**(b)** Order A: "the change was approved by Ana". Order B: "whoever wrote the change did not approve it". The machine knows that Ana wrote the change, and the approval signature is illegible. A is "does not know". B is "does not know". The dashboard answers "does not know".

Now read the two together. If Ana approved, B fails, because she wrote it. If someone else approved, A fails. In both cases "A and B" is false, and a single rule would answer "fails" without needing the signature.

The dashboard is **safe**, and it is not complete. Combining answers loses the relation between the questions. When two doubts always turn up together, it is worth writing a single rule for the pair.
:::

::: exercicio 5. Advanced: the reason ran away
A hospital has the rule: "an emergency patient must be seen by a member of the team within 15 minutes". A badge sensor starts to measure it. Compliance goes from 71% to 96% in two months. Which three measures would you ask for before celebrating, and what would each show?
:::

::: solucao
**What happens after the 15 minutes.** The time to the first real care. If it has not fallen, the team has started to "see" the patient from the door.

**The neighbour.** The time for those already admitted, or departures without discharge. It is the case of the lorries: the effort may have come from somewhere.

**The fence.** Draw 20 badge records and ask what happened in that minute. It shows the size of the mixed group.

A fourth would be to ask the nurses what became harder. It is the cheapest, and tends to be the first to answer. If the three measures are good, celebrate: the rule worked.
:::

## Qualifying case: the board wants a hundred per cent
Cooperativa Mandacaru, fictional, has 300,000 members. You are the principal architect. The board meeting is in 40 minutes. There are five papers in the folder:

1. Director Nair's proposal: **100% of access and network controls automated by June**, with a single dashboard. The area's bonus tied to the number.
2. A spreadsheet: 60 rules live, 52 green, 5 red, 3 with no data for more than two weeks. The 3 show up as green.
3. An email from the lawyer, from November: "I have read 11 of the 60. The others I have not seen".
4. A note from audit: in a sample of 25 permissions "up to date", 6 had been approved in bulk.
5. A note from the call centre: the rule that blocks accounts for a "mismatched address" stopped **140 members** from a rural settlement in one week. The houses have no number. The standard reply is "please wait for the analysis".

::: exercicio What do you say to the board, and what do you do before you go in?
Write **(a)** what you do in the 40 minutes; **(b)** what you say, in up to 150 words; **(c)** the counter-proposal to Nair's target; **(d)** what you do not know.
:::

::: solucao Commented solution
**(a) In the 40 minutes.** First, the 140 members: ask for the block to become a warning for people who live in areas without house numbers, with someone releasing accounts today. It is the only item where waiting for the meeting hurts somebody. Second, ring Nair before going in. She must not hear this for the first time in front of the board. Third, change the three rules without data to "does not know".

**(b) What you say.** "We have 60 rules live. Five point to failures, with an owner and a date. Three have no answer, and until this morning the dashboard showed them as good; we have corrected that. Of the 52 that report no failure, legal has read the translation of 11 at most. Audit showed that, for access reviews, 'up to date' sometimes means 'signed in bulk'. And one rule blocked 140 members because their house has no number. They are already being released, by people. The programme is worth it, and it will go on. I ask for the target to change. Automating everything would lead us to turn judgement into an arbitrary number, and the next list of 140 would be longer."

**(c) The counter-proposal.** Three numbers in place of one: rules with a signed reading (today, 11 of 60); rules with a rehearsal case that fails on purpose; days that a "does not know" waits for someone. No bonus on percentage automated. And a request with a price: eight more hours of legal time a week until June.

**(d) What I do not know.** Whether the 11 readings are of rules that are still the same. Whether 6 in 25 holds for all permissions: with 25 cases, the true share may be close to 10% or to 45%. Whether there are other groups like the settlement. And why Nair wants 100%: there may be a demand I do not know about.

**Marking, from 0 to 10.** Acting for the 140 before the meeting: 2. Telling Nair first: 1. Calling the three "does not know": 1. Separating "no failure" from "meets": 2. A counter-proposal with at least one number tied to reading or to doubt: 2. Stating what you do not know, with the limit of the sample: 1. Keeping support for the programme: 1. Lose 2 for using the papers to bring Nair down, and 2 for leaving out the members to save time.

A different and defensible answer: accept the 100%, provided "automated" means "with a declared mode", including the mode "a person decides". The risk is that the board hears only the number.
:::

## A research project that fits in one semester
**Question.** Does seeing the rule's mode ("decides", "refutes", "only locates") change what a person concludes from a green dashboard?

**Method.** An experiment with 80 people who read control reports. All get the same dashboard, with 20 rules. Half see "meets". Half see "not refuted", with the mode beside it. Questions: "what is the chance that there is an irregular permission?", "would you ask for a sample?". Random draw of who sees what, and hypotheses registered beforehand.

**Data.** The estimated chance, the request for a sample and the reading time.

**What threatens the answer.** The words "not refuted" are odd and may draw attention for that alone; include a third group with another odd phrase and no mode. A dashboard on paper has no boss and no deadline. And 80 people detect only a large difference.

**If nothing shows up.** That is useful too. It would show that changing the label is little, and that the way forward is not to merge the rules into a single number.

# lembrar
## What is firm and what is a bet
| Statement | What it rests on |
|---|---|
| Resolution 4,893 asks for monitoring mechanisms, with tests, and does not say how much of them is automatic | Official text, on 30 December 2026 |
| A rule that reads only the trace needs a "does not know" when there is a mixed group | Proved here |
| A percentage of automation without unit, mode and weight does not inform | Proved here |
| Competent people encode the same text in different ways | Two small studies, one on a speed limit and one on copyright |
| Fifteen, eighty and a hundred per cent on the 20 orders | This lesson's classification, by one person |
| Half of the Kubernetes list is labelled manual | This lesson's count in a public file, version 2.0 |
| Obeying a rule more can displace the offence | One large study, in one sector, in cautious language |
| An automatic routine without documented scenarios refuses claims over contradictory data | An audit by the body itself, on a sample of refusals |
| A narrow check, with both fences, can replace part of an audit | One case in one company, told by authors linked to it |
| Separating whoever writes the rule from whoever writes the rehearsal case helps | This lesson's bet, to be tested |

**How far we read.** Of the 28 works in this lesson, 7 were read only in the abstract: Bovens and Zouridis, Citron, Huising, Leith, Scott and colleagues, Shay and colleagues, and Witt and colleagues. The Witt figures come from another paper, with one author in common. Hart's book comes in through a dissertation. The resolution, the court's two news items and the university's piece were read in full. The others, in part, on the pages each reference states.

## What is in dispute
::: debate Should the regulator publish the rule already in code?
**For.** Each bank translates the same article alone, and each goes wrong in its own way. An official version would save the repeated work and leave the penumbra in plain sight, because whoever encodes is forced to ask.

**Against.** Leith's criticism still stands: the program fixes one reading, and law lives on being able to argue about it [@leith1986]. Horner and colleagues recall that the authentic reading belongs to the courts, and that in many cases there is no answer key [@horner2025, p. 25]. Official code with a flaw would go wrong in every bank on the same day.

**This lesson's position.** The most useful request is smaller: that the regulator publish **cases**. "In this situation, it meets; in this one, it does not." Cases serve those who read and those who program, and they do not freeze the text.
:::

::: debate Should the machine be able to block?
**Yes.** Whoever only warns teaches people to ignore. The cloud company's case blocked the change, and the teams accepted it [@kellogg2020, p. 8].

**With caution.** There, the rule had both fences and a narrow question. The 140 members in the fictional case and the child in the real one were blocked by rules that only seemed to have them.

**This lesson's position.** Blocking a change to a **system** with the outer fence is reasonable: whoever is blocked is in the house and has someone to ask. Blocking a **person** who depends on the service demands more: a human route, on the same day, and the list of those blocked read every week.
:::

::: debate Does legal need to read code?
**Yes, a little.** If the rule is the reading, whoever signs the reading has to check it.

**No.** Reading code is another craft. [aula:regula60] tells of a test in which five of seven law students did not see an inverted sign.

**This lesson's position.** Legal reads **rehearsal cases**. "Approved 89 days ago by someone who has left the company: what should it answer?" That is their language, and the program can run it.
:::

## Open problems, and how to investigate each
In 2024, Florian Angermeir and colleagues looked for literature reviews on continuous security compliance. Of 110 results, three were left, and a search through the references brought one more. They conclude that the subject is under-researched, and among the obstacles they list insufficient leadership and dependence between teams, alongside the technical ones [@angermeir2024, p. 3-4, 6]. There is room for new work.

| Question | Possible method | What threatens the answer |
|---|---|---|
| How much of a Brazilian risk regulation does each mode reach? | Five people classify the same orders, without talking; measure agreement | Training makes the answers alike |
| Does translation into code always pull towards the harsher side? | Repeat Escher's experiment with a phrase that favours the company, not the person | One phrase does not stand for the others |
| Do metrics derived from the text reach the same result as a traditional audit? | Apply both to the same system; Kunz and colleagues ask for this comparison [@kunz2026, p. 12] | Auditors who know about the metric |
| Does a number with its own door change who decides? | Compare changes before and after the separation, in the same company | Those who adopt it were already careful |
| Is the offence displaced in digital security rules, as on the roads? | Measure the unwatched neighbour before and after each new rule | Finding the right neighbour |

## A sheet to take away
1. **What trace does the rule read?** Two different situations may share it. And does it mean the same for everyone?
2. **Mode:** decides, refutes, only locates or person.
3. **What does green mean?** If it is "not refuted", write that.
4. **Whose number is it?** Does it live somewhere with its own door?
5. **A bad case on purpose, and an empty list.** Do they run with the rule?
6. **Who receives the "does not know"**, and within how many days?
7. **Where does the effort go** of those who are watched?
8. **Can someone blocked** by mistake speak to a person today?

## What would make this lesson change
- Guidance from the Central Bank on automatic controls, or an official list of cases for Resolution 4,893. Check the text before using the 20 orders: the wording is that of 30 December 2026.
- A classification of the same orders by five people that disagreed strongly with ours. The 15% and the 80% would fall, and the question would get better.
- A study comparing, on the same system, automatic checks and a traditional audit, with what each let through.
- A new reading of the lorry data. A 2026 paper returns to the subject, and of it we saw only the title.
