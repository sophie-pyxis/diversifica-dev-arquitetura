# ideia
## A test environment is a statement about production
When the change passes in the Partial Copy and somebody says "it's approved", there is a hidden sentence: *what happened here will happen there*. That sentence is a prediction. It can fail, and the way it fails depends on what was left out of the copy.

::: definicao Test environment
It is a system that imitates production in some dimensions and not in others. A test in it only supports conclusions about the dimensions it imitates.
:::

Which dimensions? The table brings together what the help and the guide say about each type, read on 30 December 2026, with what this lesson adds in the last column.

| Environment | What it brings | What no test there shows |
|---|---|---|
| Scratch org | nothing, beyond what you put in; lasts up to 30 days [@sfdx, p. 75] | what exists in production and nobody wrote down |
| Developer and Developer Pro | configuration, no records; 200 MB and 1 GB of data [@sfsandbox] | messy records |
| Partial Copy | configuration and a sample of up to 10,000 records per object, in 5 GB [@sfsandbox; @sfparcial] | volume, rare cases, links broken by the sample |
| Full | everything, with production's space [@sfsandbox] | competition with whoever is serving, and everything that changed after the copy |

The last column is never empty, not even for the Full. So the useful question is not "which environment is like production?". It is "which difference would make this test lie?".

## More alike does not mean better
Intuition says that the most faithful environment teaches most. Medicine has tested a version of this idea, because very realistic training manikins are expensive. A 2012 review gathered 24 studies comparing high- and low-fidelity simulators for teaching how to listen to the chest, surgical techniques and resuscitation. Both helped, compared with no training. Between them, the average difference was 1% to 2%, with no clear advantage for the expensive one in nearly all the studies [@norman2012].

Learning to operate is not the same as finding a fault in software, and carrying the idea across is this lesson's doing. What it teaches is the right question: faithful **in what**? To hear a heart murmur, what counts is the sound, and not the manikin's skin. For the booster date, what counts is the puppy's age, and not the other 179,999 animals. A Developer with five well-chosen animals is faithful in the dimension that matters to Caio. A Full with no three-week-old puppies would not be.

## Three versions of the same truth
The first pass said that the repository is the source of truth. The guide uses those words for packages [@sfdx, p. 280]. But there are three things to compare, and confusing them is the origin of almost every delivery surprise.

- **The intention**: what is in the repository, with author, date and reason.
- **What was delivered**: the package version, an object that does not change once created [@sfdx, p. 281].
- **The state**: what is in the organisation now, including what somebody did by hand.

When intention and state move apart, the name is **drift**. [aula:drift] deals with it in infrastructure, with tools that compare by themselves. Here the problem is the same, with a human complication: the platform was made for people to change the configuration on screens, and they have good reasons to.

## What stays with the neighbours
Building once and moving the same artefact is [aula:umafoto]. Testing at every push is [aula:ci]. Invented data, with a method, is [aula:sintetico]. Who may see what in the copy is [aula:sfacesso]. The order in which automations run, which also changes from one environment to another, is [aula:sfflow].

# imagine
## What the rehearsal teaches, and what it hides
The empty room, the stage and the numbered script get a good deal right. Three things are missing from the comparison.

- **The audience.** No rehearsal has a thousand people coughing. On opening night, production will be serving clinics while the load runs.
- **The actor who improvised.** If somebody changed a line on stage, on Thursday, and the director did not note it, the script still has the old one. On Friday, the old one is back. That was Caio's phone number.
- **Who is rehearsing at the same time.** There is only one stage. When one company has the set taken down to start again, another may have left three weeks of work on it. That is the scene in the practical part.

# preveja
## "The sample is real, so it shows what is real"
Lúcia found 340 records with no phone number among 10,000. You can carry that number to production: if the sample is random, it is about 3.4%, or some 6,000 animals out of 180,000. A common fault shows up in a sample.

And a rare one? Suppose some of the chain's animals have two responsible families, and the reminder fails with them. Predict: if there are 10 cases among the 180,000, what is the chance that at least one falls in the sample of 10,000?

```python rodar
def chance_of_seeing(cases, sample, total):
    none = 1.0
    for i in range(cases):
        none *= (total - sample - i) / (total - i)
    return 1 - none


print("cases in total   chance of showing in the sample")
for cases in (1, 5, 10, 50, 100):
    c = chance_of_seeing(cases, 10_000, 180_000)
    print(f"{cases:14} {100 * c:12.0f}%")

hidden = 0
while chance_of_seeing(hidden + 1, 10_000, 180_000) < 0.95:
    hidden += 1
print("nothing showed? there may still be about", hidden)
```

Less than half. With a single case, 6%. With 100, it is almost certain, and the table's 100% is rounded. The last line is the most useful one for the meeting: a clean test on 10,000 animals is still compatible with **about 50 cases** hidden in the chain. James Hanley and Abby Lippman-Hand treated this question in 1983, in medicine: if nothing goes wrong, is everything all right? [@hanley1983]. The answer is that zero in a sample is a limit, and not a guarantee.

The sample serves the doubt "what is common?". For "what is rare and serious?", look in production with a query, without copying anything, and take the cases you find to the test as invented data of the same shape.

## "The copied records match one another"
Salesforce's help explains how the sample is made: up to 10,000 records of each object, at random. Only master-detail relationships, or **required** lookups, are respected. With ordinary lookups, the child may come without the parent [@sfparcial].

The program imitates the worst case, on a smaller scale: 18,000 animals, 60,000 visits, a thousand of each in the copy, drawn without looking at the link.

```python rodar
import random


def copy(animals, visits, ceiling):
    dice = random.Random(2)
    owner = [dice.randrange(animals) for _ in range(visits)]
    took_animals = set(dice.sample(range(animals), ceiling))
    took_visits = dice.sample(range(visits), ceiling)
    with_animal = sum(owner[c] in took_animals for c in took_visits)
    with_visit = len({owner[c] for c in took_visits} & took_animals)
    return with_animal, with_visit


a, b = copy(18_000, 60_000, 1_000)
print("visits copied: 1000, with their animal:", a)
print("animals copied: 1000, with some visit:", b)
```

Almost all the copied visits point to an animal that did not come. A report of "animals with no visit for a year" would accuse more than 90% of the chain, and the program would be right. The fault is in the sample. Before you raise a ticket about an odd result in the Partial Copy, count the missing links. Before you create the copy's template, check which relationships are required in your own records.

## "Copying less data always means losing tests"
Many people defend the Full for fear of missing faults. It is worth looking at what you gain. Caio's doubt, the booster at 21 days, was settled with five invented animals, because he **chose** the case. Real data covers what nobody imagined. Chosen data covers what somebody thought of and that may not exist in the copy. These are two questions, and a team that has only real data is good at testing the past.

# rodar
## The mask that protects and the mask that hides the fault
The decision in the first pass told you to replace names and phone numbers in the Partial Copy. How you replace them decides what the test can find.

In 2010, a research team tested programs that depend on databases, with data protected by a popular technique, k-anonymity. With $k = 7$, test coverage fell from more than 70% to less than 30% [@grechanik2010]. The paper proposes protecting selectively, by looking at what the program uses.

In 2024, a group at the University of Milano-Bicocca asked a similar question with 19 faults in 17 phone apps: can you reproduce the failure after anonymising the data that caused it? Deleting the whole text allowed between 11% and 19% to be reproduced, depending on the configuration. Keeping a single signal, the presence of a special character, improved this a good deal [@masserini2024, p. 6 to 8]. One of the faults only happened with dates of 29 February [@masserini2024, p. 8].

The two studies point the same way and measure different things: coverage in one, reproducing a known failure in the other. Neither dealt with CRM. What Patas do Vale can take from them is the principle: **find out which shape in the data causes the fault, and preserve the shape**.

The example compares two replacements on four invented records.

```sql rodar
CREATE TABLE person (id INTEGER, name VARCHAR, phone VARCHAR);
INSERT INTO person VALUES (1, 'Ana Meadow', '020 5550-0101'),
  (2, 'Beto', NULL), (3, 'Cida King', '5550-0103'),
  (4, 'Ana Meadow', '020 5550-0101');
CREATE TABLE history (person INTEGER, field VARCHAR,
  before VARCHAR);
INSERT INTO history VALUES (1, 'phone', '020 5550-0188'),
  (3, 'name', 'Cida Meadow');

CREATE TABLE safe AS SELECT id, 'Person ' || id AS name,
  '000 0000-' || lpad(id::VARCHAR, 4, '0') AS phone FROM person;
CREATE TABLE useful AS SELECT id,
  'Person ' || dense_rank() OVER (ORDER BY name) AS name,
  regexp_replace(phone, '[0-9]', '0', 'g') AS phone
  FROM person;

SELECT * FROM (
  SELECT '1 original' AS copy,
    count(*) - count(phone) AS empty,
    count(*) FILTER (WHERE length(phone) < 13) AS short,
    count(*) - count(DISTINCT name) AS repeated FROM person
  UNION ALL SELECT '2 replaces all', count(*) - count(phone),
    count(*) FILTER (WHERE length(phone) < 13),
    count(*) - count(DISTINCT name) FROM safe
  UNION ALL SELECT '3 keeps the shape', count(*) - count(phone),
    count(*) FILTER (WHERE length(phone) < 13),
    count(*) - count(DISTINCT name) FROM useful
) ORDER BY copy;

SELECT field, before AS still_in_history
FROM history ORDER BY field;
```

The full replacement left the records tidy: everyone with a phone number, all of the same length, no repeated name. Lúcia's fault vanished with them. The second replacement kept the empty one, the number without its area code and the two "Ana Meadow" records, without showing who they are. Run a count like this before and after the mask. If the three numbers change, the mask is doing the testing for you.

```svg alt="Three versions of the same three records: the original has one empty phone and one repeated name; in the full replacement both vanish; in the one that keeps the shape, both remain with the names replaced" legenda="Look for yellow: a repeated name and an empty phone. The middle column has neither, and the test loses what it came to look for."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="70" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">original</text><rect x="8" y="42" width="124" height="54" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="70" y="64" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Ana Meadow</text><text x="70" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">5550-0101</text><rect x="8" y="104" width="124" height="54" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="70" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Beto</text><rect x="26" y="133" width="88" height="18" rx="3" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="8" y="166" width="124" height="54" rx="8" fill="#16304f" stroke="#6aaeff" stroke-width="2"/><text x="70" y="188" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Ana Meadow</text><text x="70" y="209" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">5550-0101</text><text x="200" y="26" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">replaces all</text><rect x="138" y="42" width="124" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Person 1</text><text x="200" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0001</text><rect x="138" y="104" width="124" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Person 2</text><text x="200" y="147" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0002</text><rect x="138" y="166" width="124" height="54" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="188" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Person 3</text><text x="200" y="209" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0003</text><text x="330" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">keeps the shape</text><rect x="268" y="42" width="124" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="330" y="64" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Person 1</text><text x="330" y="85" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0000</text><rect x="268" y="104" width="124" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="330" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Person 2</text><rect x="286" y="133" width="88" height="18" rx="3" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="268" y="166" width="124" height="54" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="330" y="188" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Person 1</text><text x="330" y="209" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">0000-0000</text><text x="70" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">empty, repeated</text><text x="200" y="250" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">fault is gone</text><text x="330" y="250" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">fault remains</text></svg>
```

There is a limit that care does not remove. Preserving the shape preserves information. A record with four rare animals and an address in a small town may point to a family, replaced name and all. Whether the result is still personal data is for whoever looks after data protection to decide, with help from [aula:lgpd].

## What the law asks before the mask
Brazil's data protection law, the LGPD, has no article about test environments. It has a principle that arrives before one. **Necessity** means limiting processing to the minimum for the purpose, with data that is relevant, proportionate and not excessive [@lgpd2018, art. 6, III]. The law also asks for security measures from the design of the product onwards [@lgpd2018, art. 46, § 2º].

Take the principle to Monday's meeting. The purpose is to test a vaccine reminder. Caio's doubt is answered with zero people. Lúcia's, with a sample in which the shape is what counts and the name is not needed. Téo's calls for volume, and you can get volume with invented records by the thousand. None of the three calls for the names of 95,000 people. That changes the tone of the conversation: the mask stops being the repair for an exaggerated copy, and the first question becomes why copy at all.

If the real copy really is necessary, write down the reason, who goes in, how long it exists and who deletes it. That is four lines. The legal assessment belongs to whoever answers for data in the company.

## The order matters, and the history remembers
The last line of the example shows what many routines forget. The name was replaced in the table of people, and the old name is still in the field's **history** of changes. In Salesforce, whoever refreshes a Full chooses whether to bring the history: up to 30 days, for organisations on the Hyperforce infrastructure [@sfrefazer]. Comments, attachments and integration logs are other places where the original hides.

An order that works after each new copy:

1. **Open it to few people.** For a Partial Copy and a Full, you can name a group instead of all active users [@sfrefazer]. Only those who will do the masking go in.
2. **Switch off whatever goes out.** Reminders, integrations and scheduled tasks. The copy came with production's configuration, and a vaccine reminder to real families, sent from a test environment, is an incident.
3. **Replace the data, history included.** There is a hook for running a program after each creation or refresh, `SandboxPostCopy` [@sfrefazer].
4. **Only then switch on change capture and copies to other systems.** Switched on earlier, they would carry the original values to one more place.
5. **Look for the original.** Choose five real people, with authorisation, or plant five fictional ones in production, and search for the names in every object of the copy. The expected result is zero.
6. **Open it to the team.**

Step 4 is the author's own practice, and not the result of a study. The reason is a logical one: a change log keeps the previous value, so masking after switching capture on **publishes** what you meant to hide.

# linhas
## Lines 2 to 4: what "refresh" deletes
Refreshing a sandbox updates its configuration from the source. If it uses a copy template, it redoes the data too. The organisation's code **changes** each time, and the environment may end up on another instance [@sfrefazer]. Three consequences for the calendar:

- **Whatever was made there and is not in the repository is gone.** The word "refresh" misleads people who don't administer. In messages to the team, call it "delete and copy again".
- **Whatever connects to the environment has to be configured again.** Integrations that store the organisation's code fail.
- **The interval counts from the request**, and not from the day the copy was ready [@sfrefazer]. And a new copy that nobody activates within 30 days is deleted [@sfrefazer].

Five days sounds short. Put it in the campaign's calendar, which has 15: you can refresh on day 0, on day 5 and on day 10. With half a day of masking each time, the third copy leaves four and a half days of testing. Every request for "one more copy" spends a third of the campaign.

## Line 7: measure twice before you multiply
Téo measured 10,000 animals in 4 minutes and multiplied by 18. The sum assumes that doubling the work doubles the time. You can test the assumption on the sample itself, with two more measurements. The times are invented.

```python rodar
import math

measured = [(2_500, 0.9), (5_000, 1.9), (10_000, 4.0)]
(n1, t1), (n2, t2) = measured[-2:]
exponent = math.log(t2 / t1) / math.log(n2 / n1)
total = 180_000
print("in the same proportion:", round(t2 * total / n2), "min")
print("measured exponent:", round(exponent, 2))
predicted = t2 * (total / n2) ** exponent
print("with the exponent:", round(predicted), "min")
```

Doubling from 5,000 to 10,000 took a little more than twice as long. An exponent of 1.07 looks like nothing, and at 18 times the size it adds 17 minutes. Sunday's load took 81, between the two sums. The second is not "the right one": extrapolating 18 times from three points is fragile, and in production other people are using the system. What you gain is a **range**, from 72 to 89, instead of a number. With a window of 120, the decision is the same at both ends. If the window were 80, the range would tell you to buy time on a Full.

## Line 1: the part nobody knows has changed
The reminder's three parts travelled together because somebody wrote the list. What helps you write it? In Developer and Developer Pro sandboxes, and in scratch orgs, there is **source tracking**, which points out which parts changed. It does not exist in a Partial Copy, in a Full or in production [@sfdx, p. 223].

Read that sentence again with Caio's scene in mind. In the places where people fix things in a hurry, the platform does not note the difference for you. What remains is to download the organisation's metadata and compare it with the repository. The guide for version 68.0 mentions a skill for coding agents that compares two organisations and produces a drift report [@sfdx, p. 77]. We have not tested it. What matters is that the comparison runs at a set time, and not when somebody remembers.

## One environment, several changes: when joining helps
With a single Partial Copy, the teams go in together. If the set fails, nobody knows whose fault it is, and each change has to be tested alone. Is it worth joining them? That depends on how many faults reach it.

Suppose each change has a fault with chance $q$, independently of the others. With $k$ together, the set passes with chance $(1-q)^k$. If it fails, there are $k$ more tests, one for each change. The expected number of tests **per change** is

$$ \frac{1}{k} + 1 - (1-q)^k $$

for $k \ge 2$, and 1 for a change on its own.

```python rodar
def tests_per_change(together, fault):
    clean = (1 - fault) ** together
    if together == 1:
        return 1
    return 1 / together + (1 - clean)


print("together   comes out clean   tests per change")
for fault in (0.1, 0.3):
    print(f"fault in {fault:.0%} of the changes")
    for together in (1, 2, 4, 8):
        clean = (1 - fault) ** together
        t = tests_per_change(together, fault)
        print(f"{together:8} {clean:14.0%} {t:16.2f}")
```

With 10% of faults, joining four cuts the tests almost by half. With 30%, joining saves nothing, and the set of eight comes out clean 6% of the time. So the argument "each team in turn or everyone together?" has a hidden variable: the quality of what arrives. Testing earlier, in each person's Developer, is what makes it possible to share the stage. The model ignores faults that only exist in the **combination** of two changes, which is the strongest reason for joining them at least once before production.

## Three sides, and not two
Comparing production with the new version shows differences, but does not say **who** changed. The third side is missing: the last version installed.

::: teorema When installing erases nobody's work
For one part, let $b$ be its value in the last version installed, $n$ its value in the new version and $p$ its value in production. Installing $n$ does not undo a change made by hand if, and only if, $p = b$ or $p = n$.
:::

::: demonstracao
There was a change by hand when $p \ne b$. Installing writes $n$. The change is lost when it existed, $p \ne b$, and the value written is another, $n \ne p$. Negating the two conditions together: nothing is lost when $p = b$ or $p = n$.
:::

```python rodar
base = {"phone": "3300", "days": "365", "text": "Hello"}
new = {"phone": "3300", "days": "21", "text": "Hi", "channel": "SMS"}
production = {"phone": "3377", "days": "365", "text": "Good day"}


def compare(base, new, production):
    for part in sorted({*base, *new, *production}):
        b, n = base.get(part), new.get(part)
        p = production.get(part)
        if p == b or p == n:
            status = "safe to install"
        elif n == b:
            status = f"would erase {p}, done by hand"
        else:
            status = f"clash: {p} in production, {n} in 1.5"
        print(f"{part:9} {status}")


compare(base, new, production)
```

The phone number would be erased, and the new version does not even touch it: it only repeats the old value. That is the treacherous case, because whoever reads the list of changes in 1.5 does not see the phone. In the text there is a real clash, and only a person can decide. The test of "production equals the version" would flag four differences. With three sides, two are harmless.

```svg alt="Four parts compared in three columns: last version, new and production. Days and channel install; phone would have its fix erased; text calls for a decision" legenda="Compare the first column with the third. The same: nobody touched it, and it can be installed. Different: somebody changed it by hand, and the second column says whether that work is lost."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="150" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="700">last</text><text x="234" y="26" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">new</text><text x="328" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">production</text><rect x="8" y="40" width="384" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="18" y="64" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">days</text><text x="150" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">365</text><text x="234" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">21</text><text x="328" y="64" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">365</text><text x="382" y="87" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">installs</text><rect x="8" y="106" width="384" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="18" y="130" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">channel</text><text x="150" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">none</text><text x="234" y="130" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">SMS</text><text x="328" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle" font-weight="400">none</text><text x="382" y="153" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">installs</text><rect x="8" y="172" width="384" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="18" y="196" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">phone</text><text x="150" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3300</text><text x="234" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3300</text><text x="328" y="196" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">3377</text><text x="382" y="219" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">would erase the fix</text><rect x="8" y="238" width="384" height="58" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="18" y="262" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">text</text><text x="150" y="262" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Hello</text><text x="234" y="262" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Hi</text><text x="328" y="262" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="400">Good day</text><text x="382" y="285" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">somebody decides</text></svg>
```

# quebre
## Going back is not installing the previous version
The interview answer in the first pass already warned you. The guide is explicit: you can install a lower version of a package on top of a higher one, but that is **not** a rollback, and rollback is not possible [@sfdx, p. 328]. The program imitates the guide's upgrade rules: a part with the same name is overwritten; a removed part goes; a field with users' data stays, marked as deprecated [@sfdx, p. 327].

```python rodar
def install(org, old, new, with_data=()):
    after = dict(org)
    for part in old:
        if part not in new:
            if part in with_data:
                after[part] = "deprecated, with data"
            else:
                after.pop(part, None)
    after.update(new)
    return after


v14 = {"flow": "reminder 1", "phone": "3300"}
v15 = {"flow": "reminder 2", "phone": "3300", "channel field": "active"}
production = dict(v14, phone="3377")
print("before 1.5:    ", production)
with_15 = install(production, v14, v15)
print("with 1.5:      ", with_15)
again = install(with_15, v15, v14, {"channel field"})
print("1.4 on top:    ", again)
```

Three things are different from the start. The right phone number did not come back, because it belonged to no version. The new field is still there, with data in it. And what the Flow has already sent does not come back at all.

So plan the way out before the way in:

- **separate switching on from installing.** The part arrives switched off, and a configuration record activates it. Switching off takes a minute;
- **change the structure in two steps**, as in [aula:expandir]: first add, then remove once it is proven;
- **write down what will be done about what has already gone out.** Who rings the families that received the wrong reminder?

The installation itself is safer than the way back. In production, the platform requires a failure in any part to undo the whole operation [@sfmeta, p. 47]. And a validation made against production, with the tests passed, holds for 10 days for a quick delivery, without running the tests again [@sfmeta, p. 52]. Use it with care: in 10 days, somebody may have changed something by hand.

## Forty-five minutes with the right version in seven places
The most cited public case of an incomplete delivery is an American brokerage, in 2012, told by the regulator. The new program was meant for eight servers. One was missed. No second person reviewed it, and no written procedure asked for that [@sec2013, p. 6]. On opening day, the eighth server used old code and sent millions of orders in about 45 minutes. The loss went beyond 460 million dollars [@sec2013, p. 2, 6].

The detail that matters here is another one. Trying to stop the problem, the team **uninstalled** the new version from the seven servers where it was right. That made everything worse, because the seven went back to having the faulty code [@sec2013, p. 8]. Going back, in a hurry and unrehearsed, spread the failure. [aula:reversivel] uses the same case to discuss decisions; here it answers a routine question: have we rehearsed the way back, in the Partial Copy, with somebody timing it?

A Salesforce organisation is one, and not eight servers. The forgotten part has another name: the permission left out of 1.3. A study of 546 real configuration errors, in one commercial storage product and four open programs, helps you know where to look. Among parameter errors, 12.2% to 29.7% were **inconsistency between values**, each acceptable on its own. And 21.7% to 57.3% of the cases involved configuration outside the system being examined [@yin2011]. Checking part by part finds neither kind. The test has to go down the whole path, as the front desk would.

## Forbidding hands does not put an end to hands
The natural reaction to Caio's phone number is to take away everyone's right to touch production. Before you do, look at why people touch it. Aaron Weiss, Arjun Guha and Yuriy Brun describe the dilemma on servers: the configuration language gives control, and the terminal is the most direct way of finding and fixing the fault. Using both causes drift. Using only the first means giving up the tool that solves the problem [@weiss2017, p. 1].

Their proposal turns the rule round. The person fixes by hand, and a program **deduces** the correction missing from the configuration text. In 42 scenarios, the first suggestion was the right one 76% of the time [@weiss2017, p. 8 and 9]. The judge of the suggestion was one of the authors, on faults that they had introduced themselves [@weiss2017, p. 9]. We know of nothing equivalent for Salesforce. The principle works without the tool: **the emergency fix ends when it enters the repository**, and whoever made it at 6 pm on Friday should not be the only person responsible for remembering.

::: debate Should a committee approve every change?
Many companies respond to an incident with an approval meeting. The DORA programme, which researches software delivery through surveys, reports that formal, external approval goes with worse performance, and that it found **no** evidence that it lowers the failure rate [@dora2026]. It suggests review by peers during the work, with automatic tests. These are associations in answers from volunteers, and the programme belongs to a company that sells cloud. On the other side, separating whoever makes from whoever approves may be required by a standard or a contract, and the page itself shows how to meet that with a recorded review. At Patas do Vale, with four people, the practical question is another: who, besides Caio, can look at a Flow and say that it is wrong?
:::

## It passed the tests. And then?
The first pass brought the 75% coverage minimum and a study of coverage. The social side is missing. A team followed a small software company from the inside and asked why its integration tests did not follow the textbook. The conclusion is in the title: there are "good" organisational reasons for "bad" testing. Rigour was decided by the relationship with customers, by the date and by the effort available [@martin2007, p. 1]. The test also served as a **demonstration**, to sell [@martin2007, p. 3].

It is a single company, and observing does not prove cause. But the idea turns on a light: an environment can have two uses, testing and showing, and the two ask for opposite things. Whoever tests wants to break it. Whoever shows needs nothing to break before Friday.

# agora
## "Anyone against?"
Wednesday, 5.40 pm. Caio writes in the project group:

*"Everyone, tomorrow at 8 am I'm refreshing the Partial for the last round on the vaccine. Anyone against?"*

Lúcia sends a thumbs up. Téo sends another. Marina is at an appointment. Nobody writes anything more.

At 10.10 pm, Marina receives a private message from Ravi, the consultant who has spent three weeks building the bookings for baths and grooming:

*"Marina, sorry about the hour. There are three weeks of my work inside the Partial. It isn't in the repository. I was going to put it there on Friday. Can you hold Caio off without saying it was me?"*

**Stop here.** There are ten hours until the button. You are Marina. Before you answer him, answer for yourself: what is Ravi really asking for? What does Caio need? And why did an open question in the group not work?

### What is trapped in that environment
Do the sums that the two of them are doing, each alone.

**Caio** has the campaign in nine days. He wants to test with recent records, because the current copy is two months old. If he doesn't refresh tomorrow, he loses days that don't come back.

**Ravi** reckons on four days to rebuild from memory, or two to extract what is there. Extracting is tedious: in the Partial Copy there is no source tracking, so nobody has the list of what he changed. Everything has to be downloaded and compared with the repository.

**Ravi's contract** says: weekly delivery to the repository. In the three Friday reports, he wrote "on schedule".

Now the part that is in no message. Helena, who runs the chain, watches a demonstration every Friday at 11 am. In the first week, Ravi built the screen in a Developer, and she asked to see it "with the real animals". It was Caio himself who said: "do it straight in the Partial, it's quicker". Since then, the approval environment has become a stage. Ravi hid a delay. He also followed a shortcut that he was offered.

### The answer at 10.25 pm
Marina does not promise secrecy, and does not expose anyone in the group:

*"Thank you for telling me today, and not tomorrow at 9. I'll ask Caio to hold. I won't make up another reason, because he will plan on what I tell him. I would rather you told him, and I'll join the call at 7.30 if you like. What I can guarantee is that the conversation will be about saving the work and the date."*

At 7.30, Caio listens and is angry. He is right: he asked. Ravi says that he saw the message and did not have the courage to answer in public. Marina asks a question that changes the direction: "Caio, when you asked whether anyone was against, what would somebody have had to confess in order to say yes?"

### Three paths, and what each one costs
**Refresh at 8, as announced.** Caio loses nothing. The chain pays for four days of Ravi's rebuilding, and everyone learns that whoever speaks up at the last minute loses. If the work were a day's worth, it would be a fair answer.

**Postpone until after the campaign.** Ravi extracts calmly. The vaccine is approved on records from two months ago, and the fault that only exists in new records appears with families waiting.

**Postpone two days, with both of them extracting together.** Caio knows production and quickly says what is not Ravi's. The vaccine's test window falls from six days to four. They have to choose what will not be tested, and Lúcia chooses: the report per clinic, which can wait, stays out.

They took the third. The real price appeared later. Caio spent two days on somebody else's project, and the report per clinic went out with an adding error in May. Ravi told Helena that the Friday reports had been wrong. She asked whether she could trust the next one. The question hurt, and it was fair.

### The new rule, written by the two of them
1. Nothing **lives** in the Partial Copy. Whoever needs a place to build has a Developer.
2. The date of the next copy goes in the calendar, five days ahead.
3. The notice changes shape. Instead of "anyone against?", it says: *"On the 14th I delete the Partial. By the 12th, each person writes here: nothing of mine, or I need N days."* Silence does not count as a yes.
4. Friday's demonstration uses the latest package version, even if there is less in it.

The fourth rule cost one Friday with nothing new to show. It was the hardest to defend with Helena.

### What research helps you see
Amy Edmondson defined **psychological safety** as the belief, shared in a team, that people there can take risks with one another: ask for help, admit an error, ask a question. In 51 teams at a manufacturing company, it went with learning behaviour [@edmondson1999, p. 350]. The article explains why "anyone against?" gets thumbs up: asking for help or admitting an error can make a person look incompetent to those who decide about them [@edmondson1999, p. 351]. Ravi is a consultant, and his contract comes up for renewal in July.

The caution: these are teams from **one** industrial company, and the study does not deal with outside contractors. Nor does it say that safety means nobody is held to account. Ravi should have put the work in the repository.

**One step up.** Helena would read this scene looking for what she herself had set up. She asked to see it, every Friday, "with the real animals". It was a reasonable request, and it decided, without anyone noticing, where the work would be built. She measured Ravi by what appeared on the screen, and received a screen. Whoever runs a company rarely chooses a test environment. They choose what they praise at 11 am on Friday. If the demonstration's first question were "which version is this?", Ravi's second week would already have been in the repository.

::: exercicio The notice that calls for an honest answer
Write Caio's message, in up to six sentences, for the next refresh. The readers include a new consultant who doesn't know anybody.
:::

::: solucao
*On Tuesday the 14th, at 8 am, I will delete the Partial Copy and copy production again: whatever exists only there is gone. By Sunday the 12th, each person answers here with one of two sentences: "nothing of mine there" or "I need N days to take it out". If it is the second, I will help you extract it; last month it took two days. If somebody does not answer, I will ring them before I delete anything. After the copy, the environment stays closed for half a day while we replace the personal data. If you would rather not write in the group, talk to me directly.*

One point per item, up to five: says that the content **disappears**, without the verb "refresh" on its own; gives a date and a deadline for answering; asks everybody for an answer, so that nobody gives themselves away by speaking; treats "I need days" as normal, with help; says what happens with silence. Lose a point for telling Ravi's story as an example, even without his name.
:::

## Exercises
::: exercicio 1. What the test did not say
Complete: "it passed in X, therefore Y; I don't know Z". (a) The Flow got five cases right in a Developer. (b) The load of 10,000 finished in the Partial Copy. (c) The package installed in a scratch org.
:::

::: solucao
(a) The rule holds for the cases somebody thought of; I don't know which shapes of record exist. (b) The program copes with real data at that scale; I don't know the time with 180,000, nor with clinics using it. (c) The package brings everything it needs to exist in an empty place; I don't know whether it clashes with what is already in production. Item (c) catches the opposite of what the others catch, and that is why it is worth having all three.
:::

::: exercicio 2. How many to see one
The chain wants a 95% chance that a fault present in 1 in every 1,000 animals shows up in the sample. How big does it need to be? And if it is 1 in every 60,000?
:::

::: solucao
The chance of seeing none in $n$ draws is about $(1 - f)^n$. We want $(1 - f)^n \le 0.05$, or $n \ge \ln 0.05 / \ln(1 - f)$. For $f = 0.001$, $n \approx 2{,}995$: the Partial Copy, with 10,000, does it with room to spare. At 1 in 60,000, there are three animals in the whole chain, and the approximate sum would ask for almost 180,000, that is, the entire chain. The exact calculation, without replacement, gives about 114,000. Either way the conclusion is the same: do not look for rarity with a sample. Run a query in production.
:::

::: exercicio 3. Three sides by hand
Last version installed: `limit = 10`, `queue = A`, `screen = blue`. New version: `limit = 10`, `queue = B`, `screen = green`. Production: `limit = 15`, `queue = A`, `screen = green`. What happens to each part on installing?
:::

::: solucao
`limit`: somebody changed it by hand, and the new version would erase it. Find out who and why; if 15 is right, take it to the repository first. `queue`: nobody touched production; it installs. `screen`: it was changed by hand to the same value as the new one; it installs with no loss, and it is worth asking how that happened, because somebody received the change before approval.
:::

::: exercicio 4. The wrong mask
A team replaced every CPF in the copy, the Brazilian taxpayer number, with random numbers of 11 digits. Name two faults that the test stopped finding and one that it invented.
:::

::: solucao
It stopped finding: two records with the same CPF, because the draw separated them, and CPFs that were empty or had fewer digits, which became complete. It invented: the CPF has check digits, and random numbers almost never pass validation, so screens that work start refusing to save. The repair: the same input always gives the same output, empty stays empty, and the output respects the validation. Keep the key to the replacement outside the environment, or do not keep it.
:::

::: exercicio 5. The price of the Full
A Full costs £8,000 a year. The team reckons that, without it, there is a 5% chance a year of a load overrunning the window, at a loss of £33,000. Buy it? What other sum changes the answer?
:::

::: solucao
Expected loss without the Full: $0.05 \times 33{,}000 = 1{,}650$ pounds a year. Even if it removed the risk altogether, it would cost almost five times as much. They would be equal at a chance of 24%. Three things change the sum. Running in batches with a time to stop reduces the **loss**, and almost for nothing. The Full serves other doubts, such as the seven-year report. And it adds a risk that was left out: one more copy of the data of 95,000 people. The numbers are invented; what counts is writing down the terms, so that somebody can disagree with one of them.
:::

## Qualifying question
::: exercicio 6. Four teams and a date that does not move
A fictional chain of opticians merges two companies on 1 August, by contract. There are 60 days left. Four teams touch the same Salesforce: prescriptions, stock, billing and a consultancy that is migrating 900,000 customers. The edition is Enterprise: 25 Developer sandboxes, one Partial Copy, no Full. The prescriptions are health data. The migration was tested with 20,000 records. The billing team fixes production by hand almost every day, with good reason. The board wants a weekly approval with everyone in the room.

Write the plan for environments and delivery on one page. Say what you buy, what you forbid, who pays the cost and what would make you postpone.
:::

::: solucao
Two lines are defensible.

**Buy a Full.** Going from 20,000 to 900,000 means multiplying by 45, and the date is unforgiving. The Full serves two complete rehearsals, with 29 days between one request and the next: requests around day 5 and day 34. It costs money, masking of health data and discipline over who goes in.

**Do not buy, and migrate in waves.** Inactive customers first, in production itself and weeks earlier; active ones shop by shop. Each wave measures the next. It costs living with two sets of records for a while and explaining that to the counter staff.

In both cases: one Developer per team; the Partial Copy only for approving, with a calendar; a three-sided comparison before each delivery; billing's fixes go back to the repository the same day, with somebody assigned to it.

Marking, from 0 to 10. **Two** for showing that the 20,000 do not support the forecast, with a range. **Two** for making the refresh intervals fit the calendar. **Two** for dealing with the health data before the copy, and for saying that lawfulness is decided by whoever looks after data protection. **One** for not forbidding billing's hands without offering a quick path. **One** for answering the board with something better than refusing the meeting: what it decides there, and what the teams approve among themselves. **One** for the way out: what is done at 3 am on 1 August if the load stops halfway. **One** for a postponement criterion with a number and the name of whoever decides. Lose two for stating that going back means reinstalling the previous version.
:::

## A research project that fits in one term
**Question.** How much of an organisation's configuration has been changed by hand since the last delivery, and for what reason?

**Method.** In five volunteer companies, compare production with the last delivered version every week, for 12 weeks. For each difference, have a five-minute conversation with whoever made the change: what happened, why there, what it would have taken to go through the repository.

**Measure.** Drifted parts per week, time until they return to the repository, and reasons, classified by two people separately.

**Threats.** Whoever agrees to take part may already look after this well. Knowing that somebody is comparing changes behaviour. And the list of who touched what can turn into punishment: agree beforehand that results come out by type of reason, and not by person.

# lembrar
## What is firm and what carries a date
| Statement | What supports it |
|---|---|
| a clean sample does not prove absence | an exact sum, assuming a random draw |
| installing is only safe if production equals the base or the new version | proof |
| a strong mask weakens the test | two studies, on systems that are not CRM |
| intervals, sizes and numbers per edition | Salesforce Help, read on 30 December 2026 |
| there is no package rollback | guide for version 68.0, Winter '27 |
| external approval does not lower failures | association in surveys |
| people hide delays when speaking up is costly | theory backed by one study of 51 teams; applying it to consultants is this lesson's reading |
| mask before switching capture on | the author's practice, with a logical argument |

How far we read: of the 17 works in this lesson, five were read only as abstracts or catalogue records: the 2010 one on privacy and testing, the 1983 one on zero cases, the 2012 review of simulators, the 2011 study of configuration errors and the dissertation from Unicamp, the State University of Campinas.

## The debate: how much process fits four people
::: debate Follow the whole pipeline or only what hurts?
Salesforce's guide describes a complete path: project, repository, throwaway environments, packages, automation. A 2025 dissertation from Unicamp starts from the difficulty organisations have in knowing what level they are at and which practices to put first. Its author adjusted a diagnostic instrument, applied it in 13 organisations and recommended practices to suit each profile. The participants said they intended to adopt 68.5% of the recommendations [@araujo2025]. Intention is not adoption, and the abstract does not measure what changed afterwards. The idea, though, goes against the habit of copying a large company's pipeline. For Patas do Vale, the order might be: repository, comparison before installing, a calendar for the Partial Copy, and only then scratch orgs at every push. A team that starts with automation tends to automate a path that nobody walks.
:::

## Open questions
::: aberto How do you measure the distance between an environment and production?
We say "similar" without a unit. You can count parts that differ, compare the share of empty fields, measure the age of the copy. It remains to be known which of these measures predicts an escaped fault. A company can start with one cheap piece of data: for each fault found in production, note which difference in the environment hid it.
:::

::: aberto Can you protect the person and keep the fault?
The studies from 2010 and 2024 show loss and partial ways out [@grechanik2010; @masserini2024, p. 8]. Neither settles the case in which the rarity itself, the fault, identifies somebody. It is a problem for two fields, testing and privacy, and the two use different measures.
:::

## What would make this lesson change its advice
Source tracking in Partial Copy and Full; a sample that respects every link; a true package rollback; or a change in the refresh intervals. Reread the help before each plan: intervals and numbers belong to Salesforce and to your contract.

## Five questions for Monday
1. What exists today in an environment and in no repository?
2. When was production last compared with the last delivered version?
3. Does our mask preserve empty values, repeats and formats?
4. Who can delete an environment, and how do the others find out?
5. What does management see every week, and where does that force the team to work?
