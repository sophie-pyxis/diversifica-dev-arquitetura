# ideia
## Two are techniques, the third is a result
The first pass set masking, tokenising and anonymising side by side, like three tools from the same drawer. That helps you start and gets in the way soon after. Masking and tokenising are things you **do** to a value. Anonymising is something you **achieve**, or fail to achieve, for a whole set of data. Nobody "applies anonymisation" the way one applies a filter. You apply a treatment, and then you check whether the result is anonymous.

::: definicao Mask, token and anonymity, in this lesson
Let $x$ be a value that points at a person, such as a registration number.
- A **mask** is a function $m$ that erases part of $x$. What is left is the set $m^{-1}(y)$ of all the values that would give the same mask $y$. The original is still kept somewhere.
- A **token** is a code $t(x)$ that replaces $x$. There is separate information, a table or a key, with which someone gets from $t(x)$ back to $x$, or checks whether a given $x$ matches $t(x)$.
- A published set is **anonymous to someone** when that person, with what they have and what they could reasonably obtain, cannot connect any information in it to an individual.
:::

The definition belongs to this lesson. Notice that only the third item mentions an observer. The mask and the token are the same for everybody. Anonymity changes with whoever is looking, and it changes over time, because what can be "reasonably obtained" grows with every new dataset somebody publishes.

From it comes the question that organises the rest: **what is the way back, who can take it, and what does it cost?**

| | Mask | Tokenise | Anonymise |
|---|---|---|---|
| What changes | What is seen of the value | The whole value, swapped for a code | The set: rows vanish, become bands or become totals |
| Way back | The original, which stays in the database | The table or the key, kept apart | There should be none; that is what you test |
| What can still be linked | The same person in lists with the same mask | The same person in datasets with the same token | Through whatever is left in the other columns |
| What it protects well against | The eyes of whoever serves you, a photo of the screen, a paper on the desk | A stolen copy of the analysis database | Publication to anyone at all |
| What it does not protect against | Whoever reads the database or the API | Whoever has the key; whoever recognises the row from the other columns | A future dataset; a group in which everyone gave the same answer |

## Brazilian law looks at the result, and the result has a date
Brazil's data protection law, the LGPD, calls **anonymised data** that which relates to someone who cannot be identified, considering the reasonable technical means available **at the time** of processing [@lgpd, art. 5, III]. It calls **anonymisation** the use of those means so that the data loses the possibility of association, direct or indirect, with an individual [@lgpd, art. 5, XI]. The text read is the one updated by the Chamber of Deputies, on 29 December 2026.

Article 12 takes anonymised data out of the reach of the law, with two doors back in. The first is that the process **has been reversed** using one's own means. The second is that it **can be reversed** with reasonable effort. Paragraph 1 says that what is reasonable must be measured by objective factors, such as cost and time, given the technologies available [@lgpd, art. 12].

**Pseudonymisation** appears further on, in the article about public health studies: the data loses the possibility of association, except through additional information kept separately by the controller in a controlled and secure environment [@lgpd, art. 13, § 4]. That is an almost literal description of a token vault. The law does not say that pseudonymised data escapes it.

Three consequences for whoever designs:

1. "Anonymous" is not an attribute of a column. It is a claim about a set, on a date, in the face of certain means. Whoever makes the claim has to show the working.
2. Whoever keeps the token table has, by definition, their own means of getting back. For that organisation, the tokenised database is personal data.
3. Masking does not even appear in the law under that name. The preliminary study by the ANPD, the Brazilian data protection authority, lists it next to tokenisation among the techniques of **pseudonymisation** [@anpdestudo2024, p. 22].

Fernanda Potiguara Carvalho, in a dissertation at the University of Brasília, compared what the law requires with the known limits of the technique. Her conclusion is that the LGPD took few of them into account, and that concepts, procedures and more objective parameters are missing [@carvalho2021, p. 3]. You will see below what the authority has already published to fill that gap, and what it has not.

## The same words change meaning in the next room
A good part of the quarrels on this subject are about vocabulary. It is worth arriving at the meeting with this table.

| Who is speaking | Word | What it means |
|---|---|---|
| LGPD | Anonymisation | The result: losing the association, given reasonable means [@lgpd, art. 5, XI] |
| Guide by two Brazilian federal bodies, November 2026 | *Descaracterização* | An umbrella term for anonymising or pseudonymising; also the name of the mask on the taxpayer number [@guiatransp2026, p. 47] |
| The card industry | Tokenisation | Swapping the card number for a substitute; recovering the number from the token must not be feasible [@pci2011, p. 6] |
| State laws in the United States | De-identification | A role similar to anonymisation in Europe, with a definition that varies by state [@gadotti2024] |
| Computer science | De-identification | A family of techniques that keeps one row per person [@gadotti2024] |

The last difference is expensive. A foreign supplier who promises *de-identified* data may be saying "I removed the fields on the list" and not "nobody can get to the person". Ask for the definition, not the adjective.

## Four neighbours that borrow the name
**Encrypting.** Encrypted data comes back whole to whoever has the key. It protects the file at rest and the file in transit. When the program opens the data to work on it, the protection has ended at that point. Encrypting the whole disk does not stop anyone with access to the database from reading names.

**Deleting.** Whoever deletes the record settles the way back in that one place. The backups, the exported files and the partner who received the data last year are still there. Nor does deleting the original make anonymous the derived dataset that stayed: it is judged by what it contains.

**Blacking out.** The Brazilian guide describes redaction as a **permanent** concealment, one that prevents viewing and recovery [@guiatransp2026, p. 40]. The important word is recovery. A black rectangle drawn over the text of a digital file may leave the text underneath, waiting for a copy and paste. Test the redaction by selecting what it covers.

**Aggregating.** Swapping rows for totals removes the individual record, and it is the safest of the four paths for publishing. Even so, a sum over one person is that person's value, and the difference between two sums may be too. Both cases have a program in [aula:trilhas].

All four are useful. The mistake is to use one of them and write another in the report.

## Three eras, three ideas of protection
**Remove the name.** Until the 1990s the practice was to take out the direct identifiers. Andrea Gadotti and colleagues point out that the attack on this is older than it seems: linking records from two datasets was proposed in 1959, and became famous in 1997, when Latanya Sweeney crossed data from a health plan with an electoral roll she had bought and found the record of the governor of Massachusetts [@gadotti2024].

**Hide the person in a group.** Sweeney's answer, with Pierangela Samarati, was to require each published row to be equal to at least $k-1$ others in the columns that someone outside could know [@samarati1998]. That was the birth of k-anonymity.

**Limit what the answer reveals.** In 2006, Cynthia Dwork and colleagues gave up describing the published table and began to describe the **process** that publishes. Differential privacy requires the answer to be almost as likely with your data as without it [@dwork2014, p. 17].

The first two ask "what does the table look like now?". The third asks "what changes if you leave?". The section "Watch it run" proves what each one guarantees. The section "Break it on purpose" shows where each one failed in real life.

## The observer need not be a stranger
The race has four observers, and the right protection changes with each.

- **Yara**, who works on the desk, needs to confirm that she is talking to the right person. The mask will do.
- **Otto**, who analyses registrations, needs to count people without knowing who they are. The token will do.
- **Nilza**, a journalist, wants to know the ages of the people who run. A total will do.
- **Flora's neighbour** knows Flora. Against her, neither mask nor token does anything, because she does not use the document: she uses what she saw in the street.

The fourth is the one usually missing from the minutes. The European Data Protection Board, in guidelines put out to consultation in July 2026, makes this question the starting point: to which entities is the data meant to be anonymous? And it gives an example that suits any public page. If the text goes to the press, the test has to consider investigative journalists, with skills above the average [@edpb2026, p. 6-7]. It is a consultation version and applies to Europe. As a list of questions, it crosses the ocean well. What the European court decided about those who receive codes without the table is in [aula:lgpd].

## Why whoever publishes tends to promise too much
The choice of technique has a crooked economy. The gain from publishing more detail stays with the publisher: praise, a paper, a partnership. The cost of a person being recognised falls on that person, months later, and rarely comes back to whoever decided, because it is hard to prove which file the information came from. Economics calls this an **externality**: a cost that does not show up in the accounts of the one who causes it. This reading belongs to the lesson.

Three predictions follow, and you can check them at work. The word "anonymised" will appear with no working beside it. The test, when there is one, will be done by the people who want to publish. And the technique chosen will be the one that keeps the most detail among those with a respectable name. The European board comes close to the same point from the side of words: whoever handles data should not use "anonymous" or "de-personalised" if people can still be identified [@edpb2026, p. 15].

The remedy is economic too: put the cost back on whoever decides. A signature under the sentence about the risk, a second person who tries to break the file and a review date do that without spending on tools.

## What belongs to the neighbouring lessons
Purpose, necessity and legal basis are in [aula:lgpd]. The roles of controller and processor are in [aula:lgpdpapeis]. Row filters and column masks inside the database are the subject of [aula:mascara]. Keeping, changing and losing the key belong to [aula:cripto]. The full test of the way back to the person, with a script and a record, is the lesson [aula:anonimo]. The measures *k* and *l* of a spreadsheet were introduced in [aula:hackathon], and noise in a workplace survey of five people in [aula:metricaspessoas]. The work here is to choose the technique and write, in one honest sentence, the risk that remains.

# imagine
## The three photos get the essential right and mislead in three places
The comparison with the workshop photos gets right what matters most: blurring, numbering and counting are different operations, and the question is what still points at someone. It misleads in three places.

**The photo is one; the data repeats.** The blurred face appears on one poster. The mask of a registration number appears in every list of the year. Two lists with the same mask can be laid side by side, and what one hides the other fills in.

**The drawer looks far away.** At the workshop, the list of numbers sits in a piece of furniture. In a system, the token table often lives on the same server, with the same administrator and the same backup as the database it was meant to protect. If whoever takes the database also takes the drawer, the token was wasted work.

**"Forty people, half of them beginners" is a total on its own.** Nobody publishes one total. They publish May's and June's, by class, by neighbourhood, with the sum. Each total looks harmless, and together they form a system of equations. The section "Watch it run" shows a double release in which each part follows the rule and the pair gives the person away.

What the image hides completely is **who decides**. The people in the photos did not choose the caption. Whoever chooses the technique is deciding a risk on behalf of those who will carry it.

# preveja
## "With no name, nobody knows who it is"
The most common prediction has been measured many times, and the result always points the same way. With a few ordinary columns, almost everyone ends up alone.

| What is known from outside | Who is unique or recognised | Source |
|---|---|---|
| Date of birth, gender and five-digit postcode | 87% of the population of the United States, probably | [@sweeney2002, p. 2] |
| Four points of place and time | 95% of the people in a dataset of 1.5 million | [@demontjoye2013] |
| Fifteen demographic characteristics | 99.98% of people in the United States, by a model | [@rocher2019] |
| Day and month of birth and school code | 30.92% of the students in the Brazilian School Census of 2018 | [@alvim2022, p. 389] |
| The same, plus year of birth | 81.13% of the same students | [@alvim2022, p. 389] |

The second row has a detail that undoes another intuition. The authors made the data coarser, in space and in time, to see whether people would blend together. Uniqueness falls slowly, roughly with the 1/10 power of the resolution [@demontjoye2013]. To halve uniqueness would take a resolution about a thousand times worse, because $2^{10} = 1024$. Rounding a little comforts the publisher and barely changes the published.

## "I hid four digits, so there are ten thousand possibilities"
This one looks like arithmetic and not opinion. But document numbers often carry **check digits**, calculated from the others. In the Brazilian taxpayer number, the CPF, the last two are of that kind [@nery2021]. Whoever hides a check digit has hidden nothing: it can be worked out again. The section "Watch it run" does this sum with an invented number.

## "With ten people in the group, they are protected"
The minimum-group rule is good against one question, "which of these rows is hers?", and has nothing to say to another, "what did she answer?". If all ten gave the same answer, the second question has a certain answer without anyone finding any row. The short part already warned you. What surprises is how little it takes to do harm when there are **two** releases, each with its groups in good order. Keep your guess: if May leaves three possible answers for a person, and June leaves three, how many are left for someone who reads both?

## "With noise, you cannot trust the number or find anything out"
Differential privacy suffers from the opposite mistake: people imagine too much or too little. Rachel Cummings, Gabriel Kaptchuk and Elissa Redmiles ran surveys with 2,424 people, recruited on a paid-task platform, showing descriptions of the technique similar to the ones companies use. The descriptions set expectations in a haphazard way, sometimes a misleading one [@cummings2021, p. 1]. Expectations were poorly aligned with both forms of the technique, the one that trusts the collector and the one that does not, which the authors read as the lack of a coherent mental model of the collection [@cummings2021, p. 15].

So writing "we protect your data with differential privacy" on the race website tells people little. A useful sentence says against whom and against what: "the public table does not let anyone know whether you took part; our team still sees your record".

## "In here there is no problem"
The last naive prediction is about place: the risk would be on the internet, not in the company. But it is inside the company that one's own means live. The test database copied from production, the file Otto exported to a spreadsheet, the error log that writes the whole number when something fails: none of them went through the public page, and all of them have more people looking than the team imagines.

And those inside know the people. A token hides a colleague's number. It does not hide that only one person on the team runs the night race. The best-informed observer of all often has a staff badge.

## The mistake of those who already know the subject
People who have studied the famous attacks tend to predict that **every** dataset falls. The data does not say that. Khaled El Emam and colleagues reviewed the attacks published up to 2010 and found only 14 that did re-identify people. On average, about a quarter of the records, but with an interval from 5% to 48%. Only 2 of the 14 attacked data prepared under some existing standard, and the only one of those in health succeeded in 0.013% of cases [@elemam2011].

Before celebrating, read the footnote. In 2015 the journal published a correction: it had not been declared that all the authors did consultancy in de-identification and that the first had founded a company in the field [@elemam2015]. That does not make the numbers false. It changes the care with which one reads the conclusion. And the review stops in 2010, before location data and today's models.

The two extreme predictions, "nothing falls" and "everything falls", both excuse a person from doing the sum. Let us do it.

# rodar
## Being alone is normal, and it can be calculated
The program in the first pass found one person in six on their own. Was that bad luck? The question has an exact answer.

::: teorema How many people end up alone
Suppose $n$ people are spread independently over $m$ combinations of columns, and let $p_j$ be the chance of combination $j$. The expected fraction of people alone in their own combination is
$$ S = \sum_{j=1}^{m} p_j\,(1-p_j)^{n-1} $$
If the combinations are equally likely, $S = (1 - 1/m)^{n-1} \approx e^{-n/m}$.
:::

::: demonstracao
Pick a person. They fall into combination $j$ with chance $p_j$. The other $n-1$ do not fall into $j$ with chance $(1-p_j)^{n-1}$, because they are independent of that person and of each other. Summing over $j$ gives the chance that this person is alone. The expected fraction is the average of that chance over the $n$ people, and it is the same for all. In the uniform case, $p_j = 1/m$ and the sum has $m$ equal terms.
:::

The formula has a short reading: what decides is the ratio between **people** and **possible combinations**. Each new column multiplies the combinations. The people do not multiply with it. With 5,000 registrations, ten age bands, three genders and a hundred postcode prefixes there are 3,000 combinations, and $e^{-5000/3000}$ gives 19% of people alone. Swap the band for the year of birth, with some 60 options, and there are 18,000 combinations: 76%.

The assumption of equality is optimistic and pessimistic at once. In real data most people crowd into the common combinations and are better protected than the average. Those who are rare are alone almost always. The average hides precisely the person the rule was meant to protect.

## Fewer numbers fit behind the mask than it seems
The same sum lets you measure a mask. The race's registration number is invented: eight digits and one check digit. The mask hides the first three and the check digit. The program counts how many complete numbers fit behind it, and then how many people on a list are alone with the mask they have.

```python rodar
import random
from collections import Counter


def digit(base):
    total = sum(p * int(d) for p, d in enumerate(base, 2))
    return str(total % 11 % 10)


def bib(rng):
    base = f"{rng.randrange(10**8):08d}"
    return base + digit(base)


def mask(numero):
    return "***" + numero[3:8] + "*"


def candidates(mascara):
    bases = [f"{i:03d}{mascara[3:8]}" for i in range(1000)]
    return {b + digit(b) for b in bases}


def alone(people):
    rng = random.Random(5)
    roll = {bib(rng) for _ in range(people)}
    groups = Counter(mask(n) for n in roll)
    return sum(g == 1 for g in groups.values()) / len(roll)


print("look like:", 10**4, "numbers")
print("are:", len(candidates("***41702*")), "numbers")
for people in (200, 5_000, 50_000):
    print(f"list of {people}: {alone(people):.0%} alone behind the mask")
```

Two results, two lessons.

**I hid four, three count.** The check digit is a function of the others. Hiding information that can be calculated hides nothing.

::: teorema The size of the hiding place
Take a number with $a$ free digits and $v$ check digits, calculated from the free ones. A mask that hides $h$ free digits and any check digits has exactly $10^h$ valid numbers behind it. If it hides free digits and leaves check digits in view, it has at most $10^h$, and each visible check digit may reduce that total.
:::

::: demonstracao
Each choice of the $h$ hidden free digits completes the $a$ free digits and determines all the check digits. Different choices give different numbers. So there are $10^h$ candidates. A visible check digit adds a condition, and only the choices that meet it are left.
:::

The CPF has nine digits and two check digits calculated from them [@nery2021]. The format used by the Brazilian federal government, with the first three and the last two hidden [@guiatransp2026, p. 47], hides five positions and has a **thousand** numbers behind it, not a hundred thousand.

**The same mask protects or points, depending on the list.** With 200 people, all are alone. With 50,000, it is still 61%. The theorem's sum agrees: the five visible digits form 100,000 combinations, and $e^{-50000/100000} = 0.61$. In a small list, the mask is a new name. It does not say who the person is, but it lets you say "this is the same one as on the other list".

Does that condemn the CPF mask? No, and it is worth understanding why. The guide published by the federal comptroller's office and the ANPD in November 2026 says what it is for: it appears **next to the full name**, to tell apart people with the same name, and it hides digits so that the number is not used for fraud. Only the minimum needed for transparency is published [@guiatransp2026, p. 47]. The person is identified on purpose. The mask protects the **number**, and not the identity. It became a mistake when someone removed the name, left the mask and called the spreadsheet anonymous.

```svg alt="Bars with the share of people who are alone behind the same mask: 100% in a list of 200, 95% in one of 5,000 and 61% in one of 50,000" legenda="The mask is the same in all three lists. What changes is how many people there are to be confused with. A long bar means little protection."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">alone behind the mask</text><text x="14" y="62" font-size="15" text-anchor="start" fill="#e6edf3">list of 200</text><rect x="14" y="68" width="320" height="18" rx="4" fill="#17202c"/><rect x="14" y="68" width="320.0" height="18" rx="4" fill="#fb8b8b"/><text x="388" y="83" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">100%</text><text x="14" y="118" font-size="15" text-anchor="start" fill="#e6edf3">list of 5,000</text><rect x="14" y="124" width="320" height="18" rx="4" fill="#17202c"/><rect x="14" y="124" width="304.0" height="18" rx="4" fill="#facc15"/><text x="388" y="139" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">95%</text><text x="14" y="174" font-size="15" text-anchor="start" fill="#e6edf3">list of 50,000</text><rect x="14" y="180" width="320" height="18" rx="4" fill="#17202c"/><rect x="14" y="180" width="195.20000000000002" height="18" rx="4" fill="#34d399"/><text x="388" y="195" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">61%</text></svg>
```

## A fixed token keeps the shape, even without keeping the name
A token can be made in several ways, and the choice sets what it lets slip.

| Way | How it is born | Does the same person always have the same code? | Who can get back |
|---|---|---|---|
| Table | A random draw, noted in a table | Yes, if the table reuses it | Whoever reads the table |
| Keyed function | A digest calculated with a secret key | Yes | Whoever has the key and a list of candidates |
| Cipher that keeps the format | Encrypts the number into another of the same size | Yes, with the same key and the same setting | Whoever has the key |
| Random per row | A new code for each row, not noted | No | Nobody, through the code |

The first three are **deterministic**: same input, same code. That is what lets you count registrations per person without seeing the person. And it is what the next program examines. The key is drawn on the spot and appears nowhere.

```python rodar
import hashlib
import hmac
import secrets
from collections import Counter

areas = ["Harbour"] * 9 + ["Hill"] * 5 + ["Meadow"] * 3 + ["Island"] * 1


def fixed_token(value, key):
    return hmac.new(key, value.encode(), hashlib.sha256).hexdigest()[:8]


def trial():
    key = secrets.token_bytes(32)
    fixed = [fixed_token(a, key) for a in areas]
    loose = [secrets.token_hex(4) for a in areas]
    return fixed, loose


fixed, loose = trial()
print("areas:", sorted(Counter(areas).values()))
print("fixed token:", sorted(Counter(fixed).values()))
print("token per row:", len(set(loose)), "different")
```

::: teorema The histogram passes through the token
If $t$ is deterministic and never gives two values the same code, the list of counts of $t(x_1), \dots, t(x_n)$ is equal to the list of counts of $x_1, \dots, x_n$. If the real counts are known and all different, each code is tied to a single value.
:::

::: demonstracao
As $t$ does not merge values, $t(x_i) = t(x_j)$ exactly when $x_i = x_j$. So $t$ carries each group of equal rows to a group of the same size. The counts agree. If they are all different, the code that appears $c$ times can only be that of the value that appears $c$ times.
:::

The key did not leak, nobody broke the cryptography, and the neighbourhood with one registration is still the neighbourhood with one registration. The theorem holds for any deterministic cipher, however good. The lesson is one of design: **tokenise the identifier, not the columns with few values**. Neighbourhood, age band and event call for grouping. And when nobody needs to find the person again, prefer the code per row, or no code at all.

## What k-anonymity guarantees, with every condition written down
::: definicao k-anonymity
Choose the columns that someone outside could know: the **quasi-identifiers**. The table is k-anonymous when every combination of values in those columns appears in at least $k$ rows [@sweeney2002, p. 8].
:::

::: teorema The promise of k
Suppose the attacker (1) knows that the person is in the table, (2) knows about them only the chosen quasi-identifiers, and (3) has no reason to prefer one row to another within the group. In a k-anonymous table, the chance of pointing at the right row is at most $1/k$.
:::

::: demonstracao
By assumptions (1) and (2), all that can be concluded is that the row belongs to the group with that combination. By the definition, the group has $g \ge k$ rows. By assumption (3), each is equally likely, and the chance of being right is $1/g \le 1/k$.
:::

The theorem is true, and its three conditions are where it breaks. The second depends on the publisher having guessed what the world knows. The third falls with any extra information. And the conclusion speaks of the **row**, not of what is in it. The table can be perfect and reveal everything:

::: teorema Two good tables, one exposed person
For any $k \ge 2$ there are two tables, each k-anonymous and with $k$ different answers in every group, that together reveal with certainty the answer of a person present in both.
:::

::: demonstracao
Let $r$ be the person's answer. In the first table, put them in a group with answers $r, a_2, \dots, a_k$. In the second, in a group with $r, b_2, \dots, b_k$, where no $b_i$ equals any $a_j$. Each group has $k$ rows and $k$ different answers. Whoever knows the quasi-identifiers knows which group the person is in, in each table. The answer belongs to both sets, and their intersection is $\{r\}$.
:::

The program does this with $k = 3$. A 55-year-old runner answered, in May and in June, what time of day she trains. The two tables use different bands, and the data is invented.

```python rodar
may = {
    ("40 to 59", "04"): {"afternoon", "evening", "morning"},
    ("60 or over", "04"): {"morning", "afternoon", "evening"},
}
june = {
    ("50 to 69", "041"): {"evening", "night", "lunchtime"},
    ("70 or over", "041"): {"morning", "afternoon", "lunchtime"},
}


def options(table, group):
    return table[group]


in_may = options(may, ("40 to 59", "04"))
in_june = options(june, ("50 to 69", "041"))
print("May alone:", len(in_may), "possible times")
print("June alone:", len(in_june), "possible times")
print("both:", in_may & in_june)
```

That was the question left hanging. Three options in May, three in June, one left. Srivatsava Ganta and colleagues named the problem a **composition attack** and measured it on two census datasets. With $k = 5$ in both releases, about 12% of the people in one dataset and 60% of those in the other had their sensitive value fully revealed [@ganta2008, p. 5]. The risk falls as $k$ grows, and the property does not go away: joining two k-anonymous tables does not give a k-anonymous table.

```svg alt="Two circles that cross. In May's, afternoon and morning; in June's, night and lunchtime; in the shared part, only evening" legenda="Each circle is a table that follows the rule. The shared part is what someone who read both knows. Always ask what has been published before."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><circle cx="145" cy="130" r="98" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="255" cy="130" r="98" fill="#17202c" fill-opacity="0.6" stroke="#c084fc" stroke-width="2.5"/><text x="110" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">May</text><text x="290" y="24" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">June</text><text x="97" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">afternoon</text><text x="97" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">morning</text><text x="304" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">night</text><text x="304" y="148" font-size="15" text-anchor="middle" fill="#e6edf3">lunchtime</text><text x="200" y="136" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">evening</text><text x="200" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">3 options in each, 1 in both</text></svg>
```

## What differential privacy guarantees
The second era promises something about the table. The third promises something about the **process**.

::: definicao Differential privacy
A random process $M$ is $\varepsilon$-differentially private if, for any two datasets $D$ and $D'$ that differ in one person's data, and for any set $R$ of answers,
$$ \Pr[M(D) \in R] \le e^{\varepsilon}\,\Pr[M(D') \in R] $$
The number $\varepsilon$, read "epsilon", measures how much the answer can change because of one person. Smaller protects more [@dwork2014, p. 17].
:::

For a count, one person changes the result by at most 1. Adding Laplace noise with scale $1/\varepsilon$ meets the definition [@dwork2014, p. 32]. The proof fits on one line: the density at $z$ is proportional to $e^{-\varepsilon|z - c|}$, and swapping the count $c$ for $c \pm 1$ changes the exponent by at most $\varepsilon$.

What does that mean for the person? It means a ceiling on the reader's **change of mind**.

::: teorema How much someone can learn about you
Suppose someone already knows every row of the dataset except yours, and gives chance $q$ to a fact that affects only your row. After seeing any answer from $M$, the odds in favour of that fact, $q/(1-q)$, are multiplied by at most $e^{\varepsilon}$.
:::

::: demonstracao
Fix the other rows. The fact being true or false gives two datasets $D$ and $D'$ that differ in you. By Bayes' rule, the odds afterwards are the odds before times $\Pr[M(D) = z]/\Pr[M(D') = z]$, with densities in place of probabilities when $z$ is continuous. By the definition, the ratio is at most $e^{\varepsilon}$. The value of the other rows did not enter the sum: the limit is the same whatever they are.
:::

Someone who does **not** know the other rows faces the same limit when those rows are independent of the fact. When they are not, the guarantee weakens, and the second sentence of the next section deals with that.

The table applies the theorem to someone who gave the fact a 10% chance beforehand.

| $\varepsilon$ | At most, afterwards | Best guess on a "yes or no" that was 50% |
|---|---|---|
| 0.1 | 11% | 52% |
| 1 | 23% | 73% |
| $\ln 3 \approx 1.1$ | 25% | 75% |
| 5 | 94% | 99% |
| 10 | 99.96% | nearly 100% |

Dwork and Smith argue that the choice of $\varepsilon$ is a social question, but that safe values should not go above $\ln 3$, as the review by Gadotti and colleagues reports [@gadotti2024]. The last rows show the other side: with $\varepsilon = 10$ the theorem is still true and promises almost nothing.

The program puts the promise to the test. Someone knows that 40 people answered "yes", apart from you, and tries to guess your answer from the published count. With no noise, they would be right every time.

```python rodar
import math
import random


def laplace(rng, scale):
    lado = 1 if rng.random() < 0.5 else -1
    return lado * rng.expovariate(1 / scale)


def hits(eps, times, rounds=4000):
    rng = random.Random(11)
    right = 0
    for _ in range(rounds):
        answer = rng.randrange(2)
        count = 40 + answer
        seen = [count + laplace(rng, 1 / eps) for _ in range(times)]
        guess = sum(seen) / times > 40.5
        right += guess == answer
    return right / rounds


for eps, times in ((0.1, 1), (1, 1), (1, 10), (5, 1)):
    spent = eps * times
    ceiling = 1 / (1 + math.exp(-spent))
    print(f"eps {eps} x {times:2}: right {hits(eps, times):.0%}, ceiling {ceiling:.0%}")
```

Compare the second and third lines. With the same protection per query, ten releases take the guess from 69% to 88%, because the average wipes out the noise. The ceiling rises with it: the losses **add up**, and ten times 1 is 10. That is composition, the property k-anonymity lacked. Here it exists, and it has a price: there is a budget, and it runs out.

```svg alt="Bars with the best possible guess on a yes-or-no question: 52% with epsilon 0.1; 73% with 1; 75% with 1.1; 99% with 5; 50% is what a coin toss gives" legenda="The dashed line is a coin toss. The distance to it is the most the release can give away about one person. Notice where the bar reaches the end."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">best possible guess, by epsilon</text><text x="52" y="64" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">0.1</text><rect x="64" y="47" width="135.20000000000002" height="24" rx="4" fill="#34d399"/><text x="388" y="65" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">52%</text><text x="52" y="106" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">1</text><rect x="64" y="89" width="189.8" height="24" rx="4" fill="#facc15"/><text x="388" y="107" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">73%</text><text x="52" y="148" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">1.1</text><rect x="64" y="131" width="195.0" height="24" rx="4" fill="#facc15"/><text x="388" y="149" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">75%</text><text x="52" y="190" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">5</text><rect x="64" y="173" width="257.40000000000003" height="24" rx="4" fill="#fb8b8b"/><text x="388" y="191" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">99%</text><path d="M194 38V212" stroke="#e6edf3" stroke-width="2" stroke-dasharray="6 5"/><text x="194" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">50%: a coin toss</text></svg>
```

## What differential privacy does not guarantee
Five sentences nobody should promise in its name.

1. **"Nothing will be found out about you."** If the study shows that people who live on the hill train early, someone who knows you live on the hill learns something about you, whether you took part or not. NIST sums it up: it does not prevent inferences about an individual, only those that depend on that individual's data [@nist226, p. 10].
2. **"It works for any dataset."** Daniel Kifer and Ashwin Machanavajjhala show that one person's effect can appear in **other** people's rows, as in a network of friends or when exact totals have already been published. Then noise calibrated for one row protects less than it seems [@kifer2011, p. 1-2]. Six people from the same family in the race are a case.
3. **"It is per person."** Only if the sum was done per person. If the unit is the training session, someone who trains a hundred times may have a total loss of up to $100\,\varepsilon$. NIST recommends a unit at least the size of a person [@nist226, p. 23].
4. **"The data is protected."** The answer is. The original dataset is still whole, with whoever keeps it. NIST's pyramid puts access control and security in the bottom layer, on which all the others depend [@nist226, p. 4-5].
5. **"We use differential privacy, so it is fine."** Without the value of $\varepsilon$ and the unit, the sentence says nothing. NIST does not recommend a number, recognises that the choice is open research and asks for the value to be published [@nist226, p. 14].

# linhas
## Line 12 of the program decides without asking
`Counter(no_names)` counts combinations of age and postcode. Who chose those two columns? Line 11, which nobody usually reviews. It is the list of **quasi-identifiers**, and choosing it is a claim about the world: "this someone outside may know; the rest they may not".

The claim ages. Finishing time was not on the list, because the organisers thought of it as internal data. On Sunday, the race scoreboard showed the times live. A column that was a secret became a quasi-identifier without a single line of code changing.

Gadotti and colleagues put this weakness first among the limits of the method: it is very hard to know what an attacker has within reach, and a single extra column often brings the protection down [@gadotti2024]. The practical defence is to turn the burden round. Treat **every** column as a quasi-identifier and write down the reason for each exception.

## Article 12 read as a list of evidence
Each expression in the article asks for a paper in the project folder. The translation belongs to this lesson, and how your case is classified is work for the lawyers.

| In the text of the law | Question for the team | Evidence to keep |
|---|---|---|
| "is reversed" | Has anyone got back to the person, even by accident? | A record of incidents and tests |
| "own means" | What do **we** have that would allow the way back? | A list of internal datasets, token tables, backups |
| "reasonable effort" | Which path would someone try first? | The written test, with who tried, for how long and with what |
| "cost and time" | What would it cost, in hours and in money? | The sum, with a date |
| "technologies available" | What has changed since the last sum? | The date of the next review |

The second row is the most forgotten. Deleting the name from the analysis database and keeping the source with the same registration number leaves one's own means intact. For the organisation, nothing has been anonymised.

The last row rules out the eternal stamp. The European board uses the same logic: the chance of re-identification tends to grow with time, and data that has stopped being anonymous goes back to being personal, with all the obligations [@edpb2026, p. 14].

A common slip is to swap the technique for a clause: "the partner undertakes not to re-identify". The board accepts the contract as a complement, and warns that a contractual ban is not the same as a legal ban. The parties can revise it or ignore it [@edpb2026, p. 14]. In Brazil the sentence is not a rule, and the reasoning is sound all the same.

## The paragraph almost nobody reads
Paragraph 2 of article 12 says that data used to form the **behavioural profile** of a person, if identified, may also be considered personal [@lgpd, art. 12, § 2]. It speaks of a use, not of a format.

Think of the shoe shop that sponsors the race. It receives only totals: women aged 30 to 39 from the hill buy a certain model. Nothing there belongs to anyone. The shop then applies the pattern to an identified customer and decides which offer she will see. The totals are still anonymous. Her profile is not. The European distinction runs the same way: what is inferred about a known person is personal data, and that does not make the set the pattern came from personal, as long as the pattern holds for the population at large [@edpb2026, p. 21-23].

For the design, the consequence is to record **what will be done with the result**, not only how it was produced. Classifying a real case calls for the data protection officer and the lawyers.

## What the ANPD has written, and what is still in the queue
The law left the authority the task of ruling on standards and techniques [@lgpd, art. 12, § 3]. On 29 December 2026, this was the picture.

- **A preliminary study, in consultation since January 2024.** It says in so many words that anonymising does not bring the probability of re-identification to zero, and that the way it is done affects that probability [@anpdestudo2024, p. 8]. It proposes a process in stages: define the acceptable risk, apply the techniques, measure the risk that is left and compare [@anpdestudo2024, p. 19-20].
- **No numerical limit.** The study rejects a single measure for all cases and leaves it to whoever handles the data to define the acceptable risk. Sensitive or financial data may lower that limit [@anpdestudo2024, p. 19].
- **The regulatory action is still open.** The agenda page shows it as "in progress" [@anpdagenda2026]. We did not find a final version of the guide.
- **A neighbouring guide came out.** The one on transparency, with the comptroller's office, from November 2026, has the format of the CPF mask and a table that separates anonymising, pseudonymising, blacking out and aggregating [@guiatransp2026, p. 40 and 47].

For whoever has to decide today, the lack of a number is not a lack of criteria. You choose the limit **before** measuring, write down why and show the measurement. Choosing after seeing the result is something else.

## Three European questions, applied to the three techniques
The European board's text proposes three criteria. The set does not isolate anyone's record. It cannot be linked to records of the same person in another dataset. And it does not allow a specific and meaningful inference about someone. If it passes all three, it can be considered anonymous. If it fails one, the analysis goes on [@edpb2026, p. 18-21]. The table applies the criteria to the race and is this lesson's reading.

| Release | Isolates someone? | Links to another dataset? | Allows inference about someone? |
|---|---|---|---|
| Rows with the number masked | Yes, in a small list | Yes, through the mask and the other columns | Yes |
| Rows with a fixed token | Yes: the code is a name | Yes, with whoever received the same code | Yes |
| Rows in groups of 10 | No, in the chosen columns | Perhaps, through the columns off the list | Yes, if the group gave the same answer |
| Totals with a minimum of 10 | No | Little | Perhaps, by subtraction between tables |
| Totals with noise and a budget | No | Little | Little, and how much is written in $\varepsilon$ |

The case of the uniform group has an example in the text itself: two people equal in everything, with the same illness, pass the first criterion and fail the next ones [@edpb2026, p. 20].

## Inside the token vault
A vault has four parts, and safety lives in the separation between them: who **asks** for a token, who **generates** it, where the match is **kept** and who may ask for the way **back**.

```svg alt="The registration arrives with the number, the vault returns the token and the analysis database keeps only the token; the way back goes through a separate door, with a reason and a log; the key stays outside both databases" legenda="The green arrow is used all day long. The dashed one is rare, asks for a reason and leaves a log. If one theft reaches both boxes at the bottom, the token did not protect."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="10" y="14" width="150" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="85" y="38" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Registration</text><text x="85" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">has the number</text><rect x="240" y="14" width="150" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="315" y="38" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Key</text><text x="315" y="59" font-size="15" text-anchor="middle" fill="#e6edf3">outside both</text><rect x="10" y="150" width="150" height="76" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="85" y="176" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Analysis</text><text x="85" y="198" font-size="15" text-anchor="middle" fill="#e6edf3">token only</text><text x="85" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">and answers</text><rect x="240" y="150" width="150" height="76" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="315" y="176" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Vault</text><text x="315" y="198" font-size="15" text-anchor="middle" fill="#e6edf3">number, token</text><text x="315" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">with a log</text><path d="M85 70V140" stroke="#34d399" stroke-width="3"/><path d="M85 150l-7 -12h14z" fill="#34d399"/><text x="96" y="112" font-size="15" text-anchor="start" fill="#34d399">swap</text><path d="M315 70V140" stroke="#c084fc" stroke-width="2.5"/><path d="M315 150l-7 -12h14z" fill="#c084fc"/><path d="M160 188H230" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M240 188l-12 -7v14z" fill="#fb8b8b"/><text x="200" y="252" font-size="15" text-anchor="middle" fill="#fb8b8b">way back: reason, permission, log</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M85 70V140"/></circle></svg>
```

The card industry guide, from 2011, brings three precautions that apply to any document number.

- **A token key is a real key.** If the token is calculated with a key, losing it compromises every token already made and every future one. It cannot be within reach of any system outside the vault [@pci2011, p. 7].
- **Digest and mask together give the number away.** Someone with the digest of a number and also its truncated version rebuilds the original with almost trivial effort [@pci2011, p. 6]. The mask leaves few candidates, and the digest confirms which one it is.
- **Going back is a separate operation.** Creating a token and undoing it call for different permissions.

The second precaution is the union of two theorems in this lesson. The mask leaves $10^h$ candidates. A digest without a key lets you test each one.

::: teorema A digest without a key does not hide a short number
If an identifier has $N$ possible values and the published code is a public digest of it, with no secret, whoever tests every value finds the original with at most $N$ calculations, and on average $(N+1)/2$ if the values are equally likely.
:::

::: demonstracao
The digest is a known function. Calculate it for each of the $N$ values and compare. The original is among them, so the search ends in at most $N$ steps. If it is equally likely to be in each position, the average position is $(1 + 2 + \dots + N)/N = (N+1)/2$.
:::

With four digits that is 10,000 calculations. With nine, 1 billion. At a hypothetical rate of 10 million per second, less than two minutes. No digest function solves this, however modern: the problem is in the size of $N$, not in the function. What solves it is the **secret**. With a 256-bit key, whoever does not have it cannot even make the first test.

Sandra Díaz-Santiago, Lil María Rodríguez-Henríquez and Debrup Chakraborty, of Cinvestav, in Mexico, gave the subject formal definitions. They observed that the market was adopting tokenisation without a cryptographic study, and proposed three notions of security, depending on what the attacker can see [@diazsantiago2014, p. 393-394]. Their question is a good one for a supplier: *secure against whom? Against someone who sees only the tokens, or also against someone who has seen a few numbers with their tokens?*

## When the token has to look like the number
Old systems sometimes refuse a code with letters. The way out is to encrypt the number into another number of the same size. NIST standardised two methods in 2016. Since then researchers have found weaknesses, and the 2025 draft **removed** one of them, FF3. For the one that stayed, it turned advice into a requirement: the set of possible values must have at least 1 million elements [@nist38g, p. 1 and 11]. It is a public draft; check the version in force before choosing.

A race with four-digit numbers has only 10,000 values and does not qualify. Nor does a five-digit postcode. When the value is short, use the table with a random draw.

## The amendments to k-anonymity, and what each one closes
K-anonymity protects the row and forgets the answer. The amendments try to fix that.

| Amendment | Requires | Closes | Leaves open |
|---|---|---|---|
| l-diversity | At least $l$ well-represented answers in each group [@machanavajjhala2006] | A group in which everyone gave the same answer | Different but similar answers; a group very unlike the population |
| t-closeness | Each group's spread of answers close to the overall spread [@li2007] | Jumps in opinion caused by the group | A good part of the usefulness; two releases |
| Differential privacy | An answer almost the same with and without the person [@dwork2014] | Composition, with a sum | Precision in small groups; the choice of $\varepsilon$ |

Ninghui Li and colleagues give the example that brings down the first amendment. In a population with 1% of "positive" answers, a group that is half and half meets the diversity rule and multiplies by fifty the suspicion about whoever is in it [@li2007, p. 108]. Counting different answers is not enough. You have to ask what the reader now believes.

Aloni Cohen went further, in 2022. The methods built on groups share a belief: if **every** column is treated as a quasi-identifier, there is protection. He proved that there is not, for a large class of methods used in practice. When the program generalises as **little** as necessary and follows a hierarchy, the very fact that it stopped there tells you what was there before [@cohen2022, p. 1-2]. The care taken with usefulness becomes a clue.

For whoever is at the desk, the consequence fits in one sentence: *a minimum group is a good floor for tables of totals, and a poor certificate for rows of people.*

## Before the technique, choose the door
Half the arguments about technique disappear when someone asks which way the data will leave. NIST's guide for public bodies in the United States describes four doors [@nist188, p. 33].

| Door | What happens | Can it be recalled? | What it asks of the technique |
|---|---|---|---|
| Release and forget | It goes on the internet | No | The most: totals, noise, a budget |
| Use agreement | It goes to those who signed up to rules | In part, if the person complies | Rows with no identifier, in groups, and the contract as support |
| Synthetic with validation | Generated data goes out; the final sum runs on the original | The generated data, no; the original never left | An examination of the generator and a review of the result |
| Controlled room | Nobody takes anything away; the question goes in and the result comes out | Yes: you close the door | A token per project and a review of what leaves |

The same guide reminds us that repeated releases have to be seen in the light of earlier ones, and presents five questions used in the United Kingdom, one for each part of the access: project, people, data, setting and output [@nist188, p. 34]. Their value lies in being **independent**. Well-treated data in a poor setting fails, and nobody makes up for one "no" with four "yes".

In the race, the door changes the answer. Nilza publishes in the newspaper, and hers is the first door: totals only. A researcher studying training times can go in through the fourth and see rows with a token, in a room, for two weeks. Her technique is weaker, and the risk may be smaller.

## Before the door, ask whether the data needs to travel
The four doors assume that something will leave. The earlier question is missing: **which columns need to leave the room?** The company that times the race needs the bib number, the starting wave and the category. The entries database also holds the identity document, an emergency telephone number, the payment method and a free-text field in which some people mentioned an operation.

Wagner, from the timing company, asked for the whole database: "Send everything, we will delete what we do not use". He was not being careless. At the previous event a column was missing, and his team spent Saturday night cutting up spreadsheets. Someone who has already paid for a shortage asks for a surplus.

Mirela, who looks after the database, had three possible answers.

| Answer | What happens to the data | What it costs |
|---|---|---|
| Send everything and hide it there | It has already left when protection begins | Nothing today. Later, trusting every person on the other side |
| Send everything masked | It leaves masked, and the free text escapes the rule | One rule per column, including those nobody will use |
| **Reduce before copying** | Only three columns leave | One more table, a daily job, and a new column only on request |

The third creates, beside the database, a small copy with the approved columns, and gives access **only to that copy**. Wagner's credential does not even exist in the source database. None of the techniques in this lesson has to work to protect what was not copied.

The card industry knows this saving well. The guide from the council that maintains the standard explains how separating the systems that touch card data reduces what has to be assessed, the cost and the risk, the last one by gathering the data into fewer, more controlled places [@pciescopo2017, p. 7]. The guide is about networks, and the same principle holds here: each system that does not receive the data stops being a problem.

It sounds plain once it has been said. At the table, it often goes wrong for a human reason. Awanthika Senarath and Nalin Arachchilage asked 24 software developers for a design with the minimum of data. Nineteen said they had trouble limiting collection, because at that moment they did not know the full potential of the data. And most of those who tried ended up limiting storage, and not collection or sharing [@senarath2018, p. 3]. It is a small study, with an imaginary healthcare system. It describes Mirela's room well: **keeping less looks prudent, and asking for less looks risky.**

Mirela did not reply with a lesson on the law. She asked: "Which column was missing last time?". It was the starting wave. She put that column on the list before he asked for it and offered what Wagner really wanted, which was not to lose another night: a rehearsal file, with invented entries, ten days before the race. If something was missing, there would be time.

The price became visible the following week. The organisers decided, at the last minute, to award team prizes, and the column was not in the copy. It had to be requested, approved and rebuilt: a whole day. Mirela reported that day in the final report, next to what had not left. A protection that hides its own cost loses the next argument.

::: exercicio "We will delete it"
A partner writes: "It is quicker to send the full database. We have a confidentiality contract and we delete it at the end". Answer in up to five lines.
:::

::: solucao
"The contract helps, and we will keep it. Even so, I would rather you had nothing to delete: I am sending three columns, number, wave and category. On Friday you will receive a rehearsal file with invented data. If a column is missing for the timing, tell me which and what for by Tuesday, and I will answer the same day. That way race week does not depend on a cut-up spreadsheet."

**Criteria.** Does it recognise what the contract does without trading the reduction for it? Does it name the columns? Does it settle the other side's fear, which is a shortage? Does it give dates on both sides? An answer that only says "for security reasons, we cannot" leaves the partner without a path and teaches them to ask somebody else.
:::

A principal turns the reduced copy into a ready-made pattern, so that the next partner gets it in a day: the safe option also has to be the quickest. A director asks how many full databases are already with former partners, and who confirmed that they were deleted.

## The sentence this lesson's objective asks for
Choosing the technique is half the task. The other half is to say what remains, with no adjective. The lesson proposes a sentence with five gaps:

*After **[technique]**, **[who]** can still **[what]**, using **[which means]**, until **[date or event that forces a review]**.*

Filled in for the race:

| Use | Risk that remains, in one sentence |
|---|---|
| Desk screen, with a mask | Anyone who queries the database or the API still sees the whole number, with their work password, until the API cuts the field too |
| Analysis database, with a token | Otto still recognises rare people from the other columns; whoever has the vault key can get back to anyone; review at every new column |
| Health partner, with its own token | The partner still recognises people it already serves, by date and neighbourhood; review if it brings in another dataset |
| Public page, with totals of 10 or more | Whoever compares it with last year's table may find who joined, by subtraction; review before each release |
| Public page, with noise and $\varepsilon = 1$ a year | Whoever reads everything published in the year takes a suspicion of 10% to at most 23% about a fact that is only in the person's row; review when the budget runs out |

Only the last carries a number that can be proved. The others carry a path that can be tested. All five are better than "the data is anonymised", because each can be challenged by someone who knows the case.

## What noise costs, and when it is not worth it
For a count with Laplace noise of scale $1/\varepsilon$, the error goes beyond $t$ with chance $e^{-\varepsilon t}$. Solving for 5%, the error stays below $\ln(20)/\varepsilon \approx 3/\varepsilon$ in 95% of cases.

| $\varepsilon$ | Error in 95% of cases | In a group of 20 | In a group of 2,000 |
|---|---|---|---|
| 0.1 | up to 30 | 150%: useless | 1.5% |
| 0.5 | up to 6 | 30% | 0.3% |
| 1 | up to 3 | 15% | 0.15% |

The noise is the same for any group size, so it weighs heavily on small ones and hardly at all on large ones. From that comes an honest division of labour. For large totals, noise is cheap and protects with proof. For small groups, it destroys the information, and the real choice is between not publishing, joining periods or opening a controlled room. The sum for averages of small teams is in [aula:metricaspessoas].

There is also the version with no trust in the collector: the noise goes in on the person's device, before sending [@gadotti2024]. It protects even against the organisation. It costs far more precision, because each answer carries its own noise, and it pays off only with a great many people.

# quebre
## The program with the digest has two faults, and the fix cures one and a half
The short part swapped plain SHA-256 for a keyed digest, one per department. The datasets no longer link. Notice what still stands: the health team can still find the record, so the data is still personal. The shape of the counts is there too, by the histogram theorem. If the purchases dataset has a single "size XXL T-shirt", its code points at one person only, with or without a key.

The same failure appears in real cases, and the order of the next ones goes from the most famous to the closest to home.

## The mask that exists only on the screen
The most common fault in this lesson needs no mathematics. The app shows `***.456.789-**`, and the response that came from the server carries the whole number. It is the screen that cuts it. Anyone who opens the browser's tools, reads the network log or saves the response to a file has everything.

To find this fault, follow the value and not the screen. Choose an **invented** record, with a number that stands out in a search, and look for that number in five places: in the API response, in the error log, in the exported file, in the message queue and in the copy used for testing. Wherever it appears whole, the mask has not arrived. The rule that follows is short: **cut the field at the point where it stops being necessary**, as close to the database as possible. The filter inside the database itself is in [aula:mascara].

There is a quieter variation. Two screens in the same organisation use different masks: one hides the beginning, the other hides the end. Each follows its own house rule. Whoever has both side by side reads the complete number. It is composition again, with no total involved, and the correction is one of governance: **a single mask per type of data**, across the whole organisation.

## The case that founded the field was less certain than people say
The story of the governor of Massachusetts is told as proof that three columns are enough. Luc Rocher, Julien Hendrickx and Yves-Alexandre de Montjoye went back to it in 2019, with a model trained on a 5% sample of the census. From date of birth, gender and postcode, the chance of him being unique was **58%**, and that of the identification being right, 77% [@rocher2019].

Both halves of that sentence matter. The famous identification had about one chance in four of being wrong, and that comforts nobody: 77% is enough to embarrass, to deny a job or to feed a rumour. And with more columns the uncertainty vanishes. The same paper estimates 99.98% with fifteen [@rocher2019].

The study also brings down a much-used defence: "we published only a sample, so nobody can be sure the row is hers". The certainty can be **calculated** from the sample itself.

## Experts, a rule followed, and even so
The course platform edX gathered 597,692 people registered in 17 courses from Harvard and MIT. One in five was removed altogether, and the published file kept 476,532 [@cohen2022, p. 11]. Statistics professionals prepared the file with $k = 5$, to comply with United States education law. Cohen examined it [@cohen2022, p. 8-9].

- Using together the columns that the team itself admitted were potentially public, 33,925 students, or 7.1% of those published, were **unique**. Part of that uniqueness is doubtful, because many people left fields blank. Counting only those who are unique without ambiguity, there are 9,125, or 1.9% [@cohen2022, p. 10]. The team had tested subsets of columns, one at a time.
- Even in the main subset, 245 people were unique. The author suspects the order of operations: after grouping by those columns, rows were deleted to meet another rule, and the first one stopped holding.
- By crossing it with public pages from a professional network, he recognised three people.

The second failure deserves a frame on the wall. **K-anonymity does not survive a later clean-up.** You test on Tuesday, someone removes duplicates on Wednesday, and the file published on Thursday is not the one that was tested. The test has to run on the final file, in the last step, always. Differential privacy has the opposite property: nothing done later with the answer, without going back to the dataset, makes the guarantee worse [@dwork2014, p. 19].

## Fifty million Brazilian students
The educational census by Inep, the federal institute for education statistics, had one row per student, with about 90 attributes and no name. Mário Alvim and Gabriel Nunes, of the Federal University of Minas Gerais, with three colleagues in Australia, were called in by the institute itself to measure the risk. The numbers in the section "Predict" come from there: in 2018, three ordinary pieces of information isolated 30.92% of students, and four isolated 81.13%, about 39.1 million people [@alvim2022, p. 389].

Three findings apply to any dataset.

**The code that does not change adds up the years.** Datasets from successive years used the same code per student. Starting from an edition in which nobody could be recognised with certainty, and adding three more years with three innocent columns, 36.31% became recognisable [@alvim2022, p. 390]. It is the composition attack on a national scale, helped along by a fixed token.

**Those at the edges pay first.** Dozens of students were unique by school code alone. Most of those schools are in rural areas or in indigenous or *quilombola* communities, the latter founded by people who escaped slavery [@alvim2022, p. 390]. A national average would hide that.

**Knowing the column is worse than finding the row.** The share of students about whom something sensitive could be deduced was far above the share recognised, because whole groups had the same answer [@alvim2022, p. 389].

Nunes's dissertation, which gave rise to the paper, concluded that the institute's methods were insufficient and compared alternatives with differential privacy, measuring how much usefulness is lost in each [@nunes2021]. What happened afterwards, with the datasets taken down, the criticism from the comptroller's office and a court decision, is in [aula:podados]. The conflict is real on both sides. That data supported research on inequality, and the children in it were not consulted.

## Taste identifies too, and a little noise does not help
In 2006, a film service published ratings given by 500,000 subscribers, with no names, for a competition. Arvind Narayanan and Vitaly Shmatikov showed that eight ratings, two of which could be completely wrong, with dates that could be off by two weeks, were enough to isolate 99% of the records [@narayanan2006, p. 12].

The case teaches two things the race does not show. The first: there are no "identifying columns" there. Each film is a column, and there are thousands. Nobody can separate the ones the world knows from the ones it does not. The second: the attack tolerates error. "We altered the values a little" does not protect when the set of values is already unique. That noise is different from the noise in differential privacy, which is calibrated to hide **a whole person**, and not one value.

Shopping lists, routes, pages visited and training histories are of this kind. In Brazil, Eduardo Duarte Neto's dissertation, at the Federal University of Ceará, dealt with location requests. He first wrote an attack, which identified the true position at a high rate in requests already protected by earlier methods, and only then proposed his own [@duarteneto2019]. That is the right order: whoever proposes a protection without trying to bring it down is giving an opinion.

## Synthetic data is not a free pass
"So let us generate made-up people who resemble the real ones." The idea is good for testing systems. As protection, it needs examining. Theresa Stadler, Bristena Oprisanu and Carmela Troncoso assessed several generators and concluded that synthetic data either does not prevent inference or does not keep its usefulness. And unlike the old methods, there is no predicting which of the two will happen [@stadler2022, p. 1]. Those outside the pattern remain vulnerable, because the model learns that they are there.

The review by Gadotti and colleagues confirms the warning and tempers it: that study's attack works poorly against ordinary people, and later work has shown leaks beyond the extremes as well [@gadotti2024].

## The danger of testing in the laboratory and concluding about the world
An in-house test with 100 people was right 99% of the time. How often would it be right with 10,000? Rocher, Hendrickx and de Montjoye proposed a law for this extrapolation in 2025. In their example, a technique that is right 99% of the time among 100 people and 80% among a thousand would be right about 21% of the time among 10,000 [@rocher2025]. The mistake runs both ways. A small test can frighten too much. And whoever celebrates "only 21%" forgets that this is 2,100 people in 10,000.

## What happens to those left out
Suppressing small groups protects and erases. In the race's table, the 72-year-old disappears. Once, that is care. In every table, every year, the organisation starts planning a race in which there is nobody over seventy, because that is what the data shows. The same happens with the village, with the new neighbourhood, with the event that has only now been created.

No technique solves this. Some choices help: joining periods instead of deleting; publishing the count of those left out, without saying where; and asking the group what it prefers. Being counted is also in a person's interest.

::: debate Formalists and pragmatists
Gadotti and colleagues use Rubinstein and Hartzog's names for the two sides [@gadotti2024]. The **formalists** want a guarantee that does not depend on context: if the protection assumes nobody has the other dataset, it is a bet. The **pragmatists** answer that the risk depends on who receives, on contract, on access and on motive, and that demanding a total guarantee kills valuable uses.

The first are right when the data goes on the internet: there is no context to control there, and no way back. The second are right when ten identified researchers use the data in a controlled room. The question that separates the cases belongs to this lesson: **if I find out tomorrow that I was wrong, can I recall it?** When the answer is no, use the formalists' ruler.
:::

::: limite What these cases do not prove
They are cases that became papers, and that favours the ones that worked for the attacker. Studies of uniqueness measure who **could** be found, not who was. Few measure harm. And almost all the numbers come from the United States and Europe; the Brazilian census is a valuable exception and speaks of a single dataset.
:::

# agora
## Forty-five minutes with a file that is about to leave
Choose a file that your organisation publishes, sends to a partner or copies for testing. Call in someone who produces it, someone who receives it and someone who took no part in either. Do not put the real file on the table: use the **list of columns** and ten invented rows.

1. **Write down the door.** Internet, partner, controlled room or internal team.
2. **List the observers.** At least four, and one of them knows the person.
3. **Mark each column**: identifies on its own, identifies in combination, sensitive, harmless. For "harmless", write the reason.
4. **Look for the check digit and the fixed token.** Can any hidden code be worked out? Does any code repeat between files?
5. **List what has already gone out** with the same people.
6. **Choose the technique by use**, not by file.
7. **Write the sentence about the risk that remains** and the review date.
8. **Ask the person who took no part** to say how they would try. Only say it, without trying it on real people.

The form filled in for the fictional race:

| Field | Answer |
|---|---|
| File and owner | Registrations by age band; race team |
| Door | Public page |
| Observers | Press; health partner; neighbours; anyone with last year's list |
| Columns that go out | Wide age band and total |
| Columns that stay | Number, postcode, time, team, training time |
| Technique and setting | Total with a minimum of 10; what is missing is announced without saying where |
| Already published | Overall total for 2025; live scoreboard with times |
| Risk that remains | Whoever compares with 2025 may find who joined in a small band |
| Who tried to break it | Someone from finance, for an hour, with both tables |
| Review on | Before the next release, or if the scoreboard changes |

## The person from finance came back with a name
The race has a second file to publish, with training times by team and age band. The city council will use it to decide which streets to light first. Otto prepared it all in three weeks, tested the minimum group of 10, and it passed. Publication is announced for Friday.

Following the eighth step, Mirela asks Bruna, from finance, to say how she would try. Saying was all she had to do. To explain it better, Bruna opens the file beside two pages that were already online. In 40 minutes, without looking for anyone, she arrives at one single person. And she **knows her**: she is a colleague from the same corridor. One of the columns says something about her that Bruna should not know.

On Thursday, at 4 p.m., she tells Otto that the file cannot go out. He asks: "Who did you find?".

### The proof of the defect is also a leak
Otto's question is reasonable. With no way of checking, he would have to throw away three weeks because someone said "trust me". And the file serves a good cause: there are people training in the dark.

Bruna is in a worse position than it seems. She is new, she is from another department, and she will appear as the person who delayed the street lights. If she gives the name, she proves everything in five seconds and exposes her colleague a second time. If she does not, it may look like exaggeration.

And Otto? He tested his own work and concluded that it was good. There is research that helps us read this without calling him dishonest. Don Moore, Lloyd Tanlu and Max Bazerman gave five ambiguous accounting cases to 139 professional auditors. Those who imagined they had been hired by the company under examination approved the accounts 29% of the time; those who imagined they were working for an investor, 21% [@moore2010, p. 39]. In another experiment, with ordinary people in roles drawn by lot, the tilt persisted in their **private** estimates, which paid money for being right. People noticed some influence from the role, and underestimated its size [@moore2010, p. 42-43].

The cases were hypothetical, the difference between the auditors is modest, and that study's second measure, the value they themselves gave the accounts, could not be told apart from chance. The reading for the race is this lesson's: Otto looked for the combinations he already had in mind. The gap lives in those he did not imagine. **To ask people to be impartial about their own file is to ask for something they may be unable to do, even if they want to.**

### Show the path, and not the arrival
Mirela proposes a third way out, between the name and silence. Bruna writes down the **path**: which files she used, which columns she crossed, how many steps she took and how many people were left at the end. One. Nothing about who it is, or about what the column said.

Mirela already has access to the database, because of her work. She retraces the path alone and answers Otto with three words: "It gets there". He does not need the name in order to believe it, because the proof now belongs to someone who was allowed to see.

The file does not go out on Friday. It goes out two weeks later, with three large regions in place of the teams. The price is real: the new table shows that the northern region trains in the dark, and no longer shows **in which street**. The council asked for a site visit, which will take a month.

The colleague is left. To tell her in the corridor would be to relieve one's own conscience and pass the weight along. To keep it for ever will not do either. Mirela takes the fact, without the content, to the data protection officer, whose role includes advising whether she must be told, and how. Bruna deletes her notes, and the record says that she did. The meeting's sheet gains a sentence it lacked: testing on real people's data calls for authorisation and the script in [aula:anonimo].

::: exercicio A report that does not leak
You were authorised to test a file and arrived at one person. Write the record that goes to the team, in up to five lines. Say what was left out, and who receives what was left out.
:::
::: solucao
"Test of 10 September, 40 minutes, no special tool. I used the new file and two public pages of ours. Crossing three columns in two steps, I reached a unique record, and the remaining column carries sensitive information. I asked Mirela to repeat the path, and she confirmed it. I recommend not publishing in this format."

Left out are the name, the exact combination of values and the content of the column. The columns used go to Mirela, separately. The decision to tell the person goes to the data protection officer.

**Marking, from 0 to 5.** Gives means, time and number of steps (1). Gives no clue to who it is (1). Another person, with legitimate access, confirmed it (1). Makes a recommendation (1). Gives a destination to what was left out, including the notes (1).
:::

**One step up.** A principal writes down, before the test, what happens if it succeeds: who confirms, who decides, who speaks to the person affected. And they choose as the tester someone who gains nothing from the publication. A director looks at the date. The announcement came before the test, and so Bruna's hour had only one welcome answer. It was that calendar, and not Otto, that put a new person in the position of spoiling the party.

## Exercises
::: exercicio 1. Which technique for which use?
A fictional recycling cooperative has five uses for its register of families. Give the technique and the risk that remains: (a) a driver confirms the address on a phone; (b) a team works out how many families miss three collections in a row; (c) the council receives the total per neighbourhood; (d) a contractor tests a new system; (e) a university studies the effect of distance on take-up.
:::

::: solucao
(a) A mask over what the driver does not need, such as telephone and document. What remains: whoever loses the unlocked phone exposes the day's route.

(b) A fixed token, with a key for this use only. What remains: families unique by neighbourhood and pattern of absence; whoever has the key can get back to all of them.

(c) A total with a minimum per neighbourhood. What remains: subtraction between months, and a neighbourhood in which everyone was absent.

(d) Invented data, not derived from the real data. What remains: little about people, and the test may miss a fault that only real data provokes. Copying the database "without the names" is the answer that appears most often and the worst one: the door is the least controlled of the five.

(e) A controlled room, with a token per project and distance in bands. What remains: a researcher may recognise someone; the agreement and the review of what leaves cover part of it. If the university does not accept the room, the question may fit in a ready-made table.
:::

::: exercicio 2. How many people alone?
A file has 12,000 people. The columns are month of birth (12), gender (3) and neighbourhood (50). (a) How many people are alone, on average, if the combinations are equally likely? (b) And swapping the month for the day of the year (365)? (c) Why should the real number of people alone in (a) be greater than zero in a true file?
:::

::: solucao
(a) $m = 12 \times 3 \times 50 = 1{,}800$. $S \approx e^{-12000/1800} = e^{-6.67} \approx 0.13\%$, some 15 people.

(b) $m = 365 \times 150 = 54{,}750$. $S \approx e^{-12000/54750} = e^{-0.219} \approx 80\%$, some 9,600 people. One column changed.

(c) Because the combinations are not equally likely. A neighbourhood with 20 people has 36 combinations of month and gender for them alone, and a good part end up on their own. The uniform average hides the small neighbourhood.
:::

::: exercicio 3. The mask and the digest
A system publishes, for each person, the mask `***41702*` of the registration number and the SHA-256 digest of the whole number, "which is irreversible". The number has eight free digits and one check digit. (a) How many digests must be calculated to find the original? (b) Which of the two pieces of information should go out? (c) What if the digest had a secret key?
:::

::: solucao
(a) At most 1,000: the mask leaves three hidden free digits, and the check digit can be worked out. On average, 500.5.

(b) It depends on the use, and never both. To confirm at the desk, the mask. To link records internally, a keyed token, which need not be published. The digest without a key suits neither.

(c) Someone without the key cannot test candidates. The digest still works as a fixed name: the same person in two files stays linked. Different keys per file undo the link.
:::

::: exercicio 4. Prove the price of the budget
A dashboard answers counts, each with Laplace noise and $\varepsilon = 0.2$. (a) How much is spent in 15 queries? (b) Someone gave a fact about a person a 50% chance. How much can they give it, at most, after the 15? (c) The team proposes to answer with the **same** noise when a question is repeated. Does that change (a)?
:::

::: solucao
(a) The losses add up: $15 \times 0.2 = 3$.

(b) The odds, which were 1 to 1, become at most $e^3 \approx 20$ to 1, or 95%. The dashboard that seemed prudent per query is not prudent per month.

(c) Yes. The same answer, kept and repeated, is processing of something already published and spends nothing. Only new questions spend. The care needed is to recognise questions that are the same and are written in another way.
:::

::: exercicio 5. Build the counterexample
Show that a table can be k-anonymous with $k = 5$, have 5 different answers in every group and still raise the suspicion about someone a great deal. Then say which amendment would catch the case.
:::

::: solucao
Take a population in which 1% answers "I owe more than a year of fees". Publish a group of 10 people with six of those answers and four other distinct answers, one of each. The group has 10 rows, so it passes $k = 5$, and it has 5 different answers. Whoever knows that someone is in it goes from 1% to 60% suspicion.

T-closeness catches it, because it compares the group's spread with the population's. L-diversity that only counts different values does not. The stricter versions of l-diversity, which ask for well-represented values, would also complain here, since one answer dominates.
:::

## A qualifying case: the dataset everyone wants
::: exercicio Decide with facts that pull in different directions
The fictional Vale Aberto library network has 380,000 loans by 42,000 people over five years. A foundation offers funding to publish the "anonymised" dataset, in rows, for research on reading. The facts:

1. The foundation requires open access, with no registration.
2. The proposed file has a fixed code per person, age band, neighbourhood, title and week of the loan.
3. An internal test found a smallest group of 8 in age band and neighbourhood. Title and week were not in the test.
4. A researcher showed that collection policies in two neighbourhoods improved with similar data.
5. Eight neighbourhoods have fewer than 60 active readers. Three of them are the ones with the lowest income.
6. The collection has titles on health, religion and rights.
7. The technical team has two people and no experience with differential privacy.
8. The management has already announced publication for March.

Write a one-page recommendation, with the technique for each audience, the sentence about the risk that remains, what changes in the announcement and what would make you change your mind.
:::

::: solucao
**There is no single answer.** A good answer shows the working, chooses different doors for different audiences and says who loses.

**What the facts say.** The test in item 3 answers the wrong question. With a fixed code, title and week, each person becomes a list of readings, of the same kind as the film ratings: a few known readings isolate the row, and the rest comes with it. Item 6 makes what is found out serious. Item 1 closes the way back. Publishing the rows in open access cannot be sustained, with any $k$ tested only on age and neighbourhood.

**A defensible recommendation.**
- *Open page:* totals by title and quarter, by region and not by neighbourhood, with a minimum of 20 people, and without crossing title with age band. Small neighbourhoods appear added together, with a notice.
- *Research:* a controlled room or a machine belonging to the network, with a new code per project, week swapped for month and sensitive subjects grouped into a single class.
- *March:* what is announced is the page of totals and the call for projects. The word "anonymised" leaves the text.

**The sentence about the risk.** "After aggregating, whoever compares quarters may still deduce that a rare book was borrowed by someone in a small region, until we review the cells under 20 at each edition."

**A rival answer, also good.** Refuse the money and publish only the page. It is cheaper for a team of two and loses item 4. It holds if there is nobody to run the controlled room.

**A weak answer.** "Use differential privacy", without giving the unit, the budget or who will implement it, against item 7. Another weak one: remove only the fixed code. Neighbourhood, band, title and week still isolate many people.

**How to mark it.** Two points for noticing that the test left columns out. Two for different doors per audience. Two for the sentence about the risk with an observer and a date. Two for the effect on small neighbourhoods, including that of vanishing from the statistics. Two for what would change the decision: the foundation accepting registration, or a re-identification trial on invented data with the same shape.
:::

## A research project that fits in one term
**Question.** Do the open-data pages of Brazilian councils that use the word "anonymised" describe any measurement that supports it?

**Why it matters.** The ANPD's study asks for the risk to be defined and measured. We did not find a survey that says how often this appears on public pages.

**Method.** Draw 60 municipalities at random, by region and size. Read **only the documentation** of the datasets, never the rows, and code it: is there any mention of the technique, the minimum group, the date of the test, earlier releases, a contact? Two people code separately, and their agreement is reported.

**Analysis.** The proportion for each item, with a confidence interval. With 60 municipalities, the margin is about 13 points either way in the worst case.

**Threats to validity.** The documentation may leave out a test that was done. Municipalities with no portal are left out, and they are the smallest. The word varies: search also for "pseudonymised", "masked" and "without identification".

**Ethics.** Do not download the datasets and do not try to recognise anyone. If reading the documentation shows an evident risk, tell the public body in private before publishing anything.

# lembrar
## What is firm, what is custom and what is a bet
| Claim | What kind of support it has |
|---|---|
| Removing the name does not anonymise | Measured on many datasets, including that of Brazilian students |
| Behind a mask with $h$ free digits hidden there are at most $10^h$ numbers | Proof |
| A deterministic token keeps the counts | Proof |
| Joining two k-anonymous tables can reveal a person | Proof and measurement |
| Differential privacy limits what is learned because of your row, and the losses add up | Proof, within the assumptions |
| $\varepsilon$ up to 1 is reasonable | Informed opinion; NIST quotes it and does not adopt it as a rule |
| A minimum group of 5 or 10 | Custom; no study we read fixes a value |
| Re-identification happens a lot in practice | Open: the published cases are few and hand-picked |

## Open problems
::: aberto Which value of $\varepsilon$ to choose, and who chooses
NIST treats the choice as research in progress and recommends no number [@nist226, p. 14]. **Question:** do people informed about what each value allows choose values similar to those of the publishers? **Method:** describe the risk as chances, as in this lesson's table, and ask randomly assigned groups with different descriptions to choose. **Threat:** the research by Cummings and colleagues shows that the description shapes the expectation [@cummings2021]. The instrument is part of the result.
:::

::: aberto Testing systems that answer free questions
The review by Gadotti and colleagues considers it an open problem to stop attacks when the system answers queries, and records that automated searches for flaws still accept only a limited query language [@gadotti2024]. **How to investigate:** build a dashboard with invented data, plant a secret answer and measure how many questions an automated searcher takes to find it, with and without a budget. **Threat:** invented data tends to be more regular than real data, and that favours the defender.
:::

::: aberto Protecting without erasing small groups
The study of the Brazilian censuses found unique students above all in rural, indigenous and *quilombola* schools [@alvim2022, p. 390]. We did not find in this search any assessment of how those groups prefer to appear in statistics. **How to investigate:** workshops with the communities, with three versions of the same table: suppressed, added to neighbours and with noise. **Threat:** whoever agrees to come to the workshop already trusts whoever organises it.
:::

## Take this to Monday
1. Swap "anonymised" for a sentence with who, what, by which means and until when.
2. Look for hidden codes that can be worked out: check digits, digests with no key.
3. Give one key per purpose, and take the token table off the same server and out of the same backup.
4. Run the test on the final file, after the last clean-up.
5. Before publishing, lay the previous version beside it.
6. Ask whether it can be recalled. If it cannot, publish totals.
7. Say who was left out of the table, without saying where.

**What would change this lesson.** The ANPD's final guide, which may fix standards and names. The final version of the European guidelines. A study that counted real harm, and not only possibilities. Until then, the rule of the first pass is still good: test the combination that is left. Now you can also ask *left for whom*, and write the answer with a number or with a path.
