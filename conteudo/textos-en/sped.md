# ideia
## The file is a statement, and somebody signs it
The first pass showed a file that checks itself. What it claims is still to be said. The rule calls digital tax bookkeeping the **totality of the information** needed to work out the taxes, and asks for it to be given from the declarant's own standpoint [@sinief0209, clause 1, § 1, and clause 4, § 3].

The two ideas together carry weight. The file promises to be complete. And it tells the story from the point of view of whoever tells it. The same sale appears in the seller's books as an outgoing item and in the buyer's as an incoming one, with different codes, and both may be right.

::: definicao Three kinds of field
In this lesson we split the content of a tax file into three kinds:
1. **transcribed**, what already existed in a document: number, date, invoice amount;
2. **classified**, what a person or a rule decided: the type of operation, the tax treatment;
3. **calculated**, what follows from the others: sums, balances, counts.
:::

The rule supports this split. It says that the records store the information in the documents, **as well as classifications and adjustments made by the taxpayer** [@sinief0209, clause 8, sole paragraph]. The names of the three kinds are ours.

Each kind goes wrong in its own way. The transcribed one fails by omission or copying, and a comparison with the origin catches it. The calculated one fails by arithmetic, and redoing the sum catches it. The classified one fails by judgement, and no program that looks only at the file knows whether that cheese was really entitled to that treatment. A checker that promises "zero errors" is speaking of the first two.

## A promise from 2007 and a family that grew
SPED was created by decree in January 2007. In its current wording, it is the instrument that unifies the reception, validation, storage and authentication of the books and documents of accounting and tax records, in a single computerised flow [@decreto6022, art. 2]. The bookkeeping for ICMS and IPI, the EFD ICMS/IPI, came with an obligation from January 2009 [@sinief0209, clause 3].

It replaced paper books: incoming goods, outgoing goods, inventory, the calculation of the two taxes. The list has grown since. Control of production and stock came in and, in September 2025, the book of fuel movements [@sinief0209, clause 1, § 3]. Read the block structure that way: each block is a book that stopped being printed. This explains repetitions that would look like a design mistake to anyone who saw only a database.

The practical guide says that the aim was to streamline processes and reduce obligations [@guia325, p. 2]. Whether that happened is a question for research, and the last part returns to it.

## Neighbours that get confused
- **The invoice is the event; the bookkeeping is the month.** The NF-e is authorised one by one, before departure. The EFD gathers everything afterwards, per establishment. See [aula:nfe].
- **The validator is not the tax office.** The PVA checks structure and arithmetic and logical consistency before sending [@sinief0209, clause 10, § 2]. The receipt proves that the file arrived. Neither says that the tax is right.
- **Rectifying is not supplementing.** Rectifying swaps the whole file. Supplementing is forbidden [@sinief0209, clause 13, §§ 1 and 3].
- **EFD ICMS/IPI is not the whole of SPED.** There are files for accounting, for contributions and others, with rules of their own. And the calculation of IBS, CBS and IS lies outside this one [@guia325, p. 7]: [aula:ibscbs].

# imagine
## What the removal sheet gets right, and what it leaves out
The sheet is right on the central point: whoever counts the boxes in the lorry does not know about the guitar behind the door.

It misleads on two points.

**In a house move, the family wants the guitar.** In bookkeeping, interests are mixed. Forgetting a purchase makes the company pay more. Forgetting a sale makes it pay less. Whoever checks needs to know which way the omission pushes, because people react differently to each.

**In a house move, only the family has the list.** Here, every box has a second list, in somebody else's house. The supplier booked the sale that you forgot to book as a purchase. The tax office can lay the two side by side. The forgotten guitar, in this case, has a witness.

# preveja
## "It passed the validator" seems to say more than it does
The sentence is true, and useless for the question people usually ask. A test shows the size of the mistake. The ERP has six invoices. The generator may forget any combination of them. How many of the possible files pass the count?

::: experimento Every possible omission
```python rodar
from itertools import combinations


def close(invoices):
    body = ["|C001|0|"] + [f"|C100|{n}|" for n in invoices]
    return body + [f"|C990|{len(body) + 1}|"]


def count_matches(file):
    return int(file[-1].split("|")[2]) == len(file)


in_erp = [10, 11, 12, 13, 14, 15]
files = [
    close(choice)
    for how_many in range(len(in_erp) + 1)
    for choice in combinations(in_erp, how_many)
]
approved = sum(count_matches(f) for f in files)
complete = sum(len(f) == len(in_erp) + 2 for f in files)
print("possible files:", len(files))
print("approved by the count:", approved)
print("complete:", complete)
```
:::

They all pass, including the file with no invoices at all. The count did not give the incomplete file a bad mark. It gave no mark.

It is tempting to conclude that the count is useless. It serves another purpose, and the next part says which.

## "The mistake always helps the company"
This is the guess of someone looking from outside, and sometimes of the person in charge: if something is missing, it was to pay less. The sum shows that it depends on what is missing.

::: experimento Which way the omission pushes
Amounts and rate are invented.
```python rodar
RATE = 0.18
sales = {10: 500, 11: 80, 12: 300}
purchases = {901: 200, 902: 150}


def tax(sales, purchases):
    debit = sum(sales.values()) * RATE
    credit = sum(purchases.values()) * RATE
    return debit - credit


def without(invoices, number):
    return {n: v for n, v in invoices.items() if n != number}


right = tax(sales, purchases)
print(f"complete:               {right:7.2f}")
for name, value in (
    ("sale 12 missing", tax(without(sales, 12), purchases)),
    ("purchase 902 missing", tax(sales, without(purchases, 902))),
):
    print(f"{name:<24}{value:7.2f}  ({value - right:+.2f})")
```
:::

The forgotten sale lowers the tax. The forgotten purchase raises it, because it takes a credit away.

Who errs more in which direction, in real life? Almunia and colleagues had access to value added tax returns in Uganda, where seller and buyer each report every transaction. The two sides reported different amounts 79% of the time. By the authors' estimate, most companies erred in their own favour, and **25% erred against themselves**, systematically [@almunia2024]. The article asks, in its title, whether these firms are strategic or confused. The answer is that there are both.

Uganda is not Brazil, and there the invoice was not authorised before departure. What we can use is the question. Faced with a difference, "who wanted this?" should not come first. First comes "which way does it push, and where in the process is it born?".

## Three guesses to correct
**"If one is missing, I send only the missing one."** The rule does not allow it [@sinief0209, clause 13, § 3].

**"A cancelled invoice does not go in."** It does, with a status code of its own, with the key and without amounts [@guia325, p. 63]. A checker that compares only the valid ones will report the cancelled ones as extras, and somebody will delete them.

**"The voided number goes in too."** It used to. That information stopped being compulsory in December 2021, and the code was discontinued from 2023 [@guia325, p. 63]. The rule has a date, and a filter written in 2019 does not know it.

# rodar
## A check made after the filter cannot see the filter
The experiment with 64 files can become a proof, and it holds for any size.

::: teorema The closing record does not detect omission
Let $N$ be the set of invoices at the origin and $F$ any filter, which lets through $F(N) \subseteq N$. Let $g$ be a generator that writes the invoices it receives and then calculates counts and sums over what it wrote. Let $V$ be a validator that reads only the file and approves when counts and sums agree. Then $V$ approves $g(F(N))$ for every $F$.
:::
::: demonstracao
$V$ redoes, over the file, the same sums that $g$ did over the same content. Equal sums over equal data give equal results, whatever the set received. So $V$ always approves, and the approval does not depend on $F$. An answer that is the same in every case says nothing about which of them happened.
:::

The proof is ours and has a declared limit: $V$ reads only the file. The real PVA does much more than count. It checks tables, dates and relations between records. An invoice with an impossible field falls there. The invoice that is not in the file, however, offers no field to check.

What does the count protect, then? The road **after** the closing: a file cut short in a copy, a line deleted by mistake in an editor, a change made by hand. It is a protection for transport.

## Each check looks at one stretch of the road
Saltzer, Reed and Clark gave this idea its shape in 1984. They analyse the transfer of a file between two machines and show that protecting each stretch is insufficient: only whoever stands at the ends can say whether the file arrived right. The protections in the middle are justified as a gain in performance [@saltzer1984].

In bookkeeping, one end is the goods that left. The other is the file delivered. There are at least three stretches between them, and three possible checks:

- **from inside:** the file agrees with itself;
- **against the ERP:** the file agrees with what the system knows;
- **against the other side:** the file agrees with what the customer or the supplier has.

::: experimento Six defects, three checks
Before you run it, choose a single check for the cooperative. Then see what it would let through.
```python rodar
REAL = {10: 500, 11: 80, 12: 300}


def build(invoices, drops_line=False, wrong_sum=False):
    lines = [(n, v) for n, v in sorted(invoices.items())]
    total = sum(v for _, v in lines) + (50 if wrong_sum else 0)
    count = len(lines)
    if drops_line:
        lines = lines[:-1]
    return lines, count, total


def inside(file):
    lines, count, total = file
    added = sum(v for _, v in lines)
    return len(lines) != count or added != total


def against(file, listed):
    return dict(file[0]) != listed


no_12 = {10: 500, 11: 80}
swapped = {10: 500, 11: 800, 12: 300}
cases = {
    "line lost in the copy": (build(REAL, drops_line=True), REAL, REAL),
    "total typed by hand": (build(REAL, wrong_sum=True), REAL, REAL),
    "filter forgot 12": (build(no_12), REAL, REAL),
    "amount copied wrong": (build(swapped), REAL, REAL),
    "ERP already wrong": (build(swapped), swapped, REAL),
    "goods left, no invoice": (build(no_12), no_12, no_12),
}
print(f"{'defect':<24}{'file':>8}{'ERP':>5}{'customer':>10}")
for name, (file, erp, customer) in cases.items():
    signs = (inside(file), against(file, erp), against(file, customer))
    a, b, c = ("saw" if s else "-" for s in signs)
    print(f"{name:<24}{a:>8}{b:>5}{c:>10}")
```
The data are invented. "Customer" is the list of invoices the buyer received.
:::

Read by column. The check from inside is the only one that sees the altered total, and it also catches the lost line. The comparison with the ERP catches the filter and the wrong copy. Only the other side sees the mistake that was already in the ERP.

Now read the last row. The goods that left without an invoice show up nowhere. None of the three documents knows about them. For that case you have to leave the paper.

```svg alt="Four stretches in a row: goods, ERP, file and SEFAZ. The count covers the last stretch, the checker covers from the ERP to the file, the stock count covers from the goods onwards" legenda="Each coloured band is a check. The start of the band is the first point it can see: whatever happened before that gets through."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="8" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="50" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">goods</text><path d="M94 37h12" stroke="#e6edf3" stroke-width="3"/><rect x="108" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="150" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">ERP</text><path d="M194 37h12" stroke="#e6edf3" stroke-width="3"/><rect x="208" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="250" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">file</text><path d="M294 37h12" stroke="#e6edf3" stroke-width="3"/><rect x="308" y="16" width="84" height="42" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="350" y="43" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">SEFAZ</text><path d="M250 62V100" stroke="#c084fc" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="250" cy="100" r="6" fill="#c084fc"/><path d="M250 100H342" stroke="#c084fc" stroke-width="3"/><path d="M340 94L350 100L340 106z" fill="#c084fc"/><text x="346" y="122" fill="#c084fc" font-size="15" text-anchor="end">count</text><path d="M150 62V148" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="150" cy="148" r="6" fill="#6aaeff"/><path d="M150 148H342" stroke="#6aaeff" stroke-width="3"/><path d="M340 142L350 148L340 154z" fill="#6aaeff"/><text x="346" y="170" fill="#6aaeff" font-size="15" text-anchor="end">against the ERP</text><path d="M100 62V196" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="100" cy="196" r="6" fill="#f472b6"/><path d="M100 196H342" stroke="#f472b6" stroke-width="3"/><path d="M340 190L350 196L340 202z" fill="#f472b6"/><text x="346" y="218" fill="#f472b6" font-size="15" text-anchor="end">against the customer</text><path d="M50 62V244" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 5"/><circle cx="50" cy="244" r="6" fill="#facc15"/><path d="M50 244H342" stroke="#facc15" stroke-width="3"/><path d="M340 238L350 244L340 250z" fill="#facc15"/><text x="346" y="266" fill="#facc15" font-size="15" text-anchor="end">stock count</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M50 66H350"/></circle></svg>
```

## Purchases can be found before anybody rings
The lesson's checker compares the invoices **issued**. And those received? The cooperative knows of a purchase only when the paper, the file or the lorry arrives. The tax office knew earlier. There is a national service that distributes to each company the documents of interest to it that **others** issued [@moc7, Overview, item 5.7].

The design of that service is a lesson in integration. Each document receives a sequential number, specific to that recipient and without gaps, in the order in which it reached the national environment. The company states the last one it holds and receives a batch of up to 50 following documents. A hole in the stored sequence is proof that something failed on the way, and the service lets you ask for the missing number [@moc7, Overview, items 5.7.4.4 and 5.7.4.5].

Compare it with the count at the start of this lesson. That one was made by whoever writes, after the filter. This one is made **by whoever sends**, at the origin. That is why it reports absence.

::: experimento What to save first
The program crashes once, on the batch that contains number 3. See what each order of saving leaves behind.
```python rodar
national = {1: "invoice F1", 2: "invoice F2", 3: "cancel F1", 4: "invoice F3", 5: "invoice F4"}


def batch(last, limit=2):
    new = [n for n in sorted(national) if n > last]
    return new[:limit]


def download(saves_pointer_first):
    stored, pointer, crashed = {}, 0, False
    while new := batch(pointer):
        if saves_pointer_first:
            pointer = new[-1]
        if not crashed and 3 in new:
            crashed = True
            continue
        for n in new:
            stored[n] = national[n]
        pointer = new[-1]
    return stored


for first in (True, False):
    stored = download(first)
    missing = [n for n in range(1, max(stored) + 1) if n not in stored]
    order = "pointer first" if first else "document first"
    print(f"{order:<16} stored {sorted(stored)} gaps {missing}")
```
Our own simulation, with batches of two documents.
:::

Saving the pointer before the document loses two. The numbering without gaps shows which, and the repair is to ask for each one. Saving the document first avoids the loss, at the price of receiving some twice.

There is a time limit, and it is short. Documents stay available for about three months and, when there is nothing more to fetch, you must wait an hour before asking again [@moc7, Overview, items 5.7 and 5.7.4.4]. Whoever switches this service on at the end of the year does not recover March by this route. The 14 late purchases of the story in the next part would have appeared here weeks before the deadline.

## Stock is the witness that does not read invoices
There is an equation that ties paper to the world. The guide writes it for the stock record: the closing balance is the opening one, plus incoming goods, production and internal movements, less outgoing goods and consumption [@guia325, record K200]. If every movement was booked, the calculated balance matches the shelf.

::: exemplo Twenty-four cheeses
Serra Miúda started the month with 200 cheeses. It produced 1,000 and sold 950, according to the invoices. The calculated balance is 250. The count in the cold room found 226.

The 24 missing may have left without an invoice, gone off, been given as samples, been miscounted or been produced in smaller number than was written down. The equation does not say which. It says that **some paper is wrong**, which none of the three earlier checks could say.
:::

Notice the cost. Counting lines is free and instant. The comparison with the ERP costs 500 reais a month in the lesson's case. The physical count stops the cold room. The order, cheap first and expensive later, makes sense. Stopping at the cheap one because it said "matches" does not.

Which items to count, and how often, is a sampling problem, dealt with in [aula:reconciliar]. What matters here is the legal consequence of the record: a company that books stock also signs that balance. Who is obliged to which version of the stock control depends on activity and turnover, with a timetable spread over several years [@sinief0209, clause 3, § 7]. Confirm it with whoever answers for tax.

# linhas
## The vertical bar is an unguarded border
The format is unusually frank: fields separated by `|`, one line per record. The guide forbids the bar itself inside a text field, non-printing characters and spaces at the edges [@guia325, p. 19]. There is no way to "escape" the bar. If it comes in a customer's name, the record gains a field.

::: experimento A name that breaks the line
```python rodar
def record(*fields):
    return "|" + "|".join(fields) + "|"


def read(line):
    return line.split("|")[1:-1]


def safe_record(*fields):
    for field in fields:
        if any(ord(c) < 32 or c == "|" for c in field):
            raise ValueError(f"forbidden character in {field!r}")
        if field != field.strip():
            raise ValueError(f"space at the edge of {field!r}")
    return record(*fields)


name = "ALPHA DAIRY | BRANCH 2"
print(len(read(record("0150", "C77", name, "1058"))), "fields")
for attempt in (name, "ALPHA DAIRY "):
    try:
        safe_record("0150", "C77", attempt, "1058")
    except ValueError as error:
        print(error)
```
:::

The naive program wrote four fields, and the reader finds five. Everything after that shifts by one place. Refusing at the moment of writing is better than cleaning in silence: the name with the bar came from some master record, and somebody has to correct it there.

Another rule in the same passage catches anyone who compares text. Upper and lower case count as equal [@guia325, p. 20]. Your checker needs to use the same ruler, or it will report differences that the tax office does not see.

## Block 9 closes a sum that includes itself
The lesson's challenge asked for the totals per record type, including those of the totals themselves. Why does this not become an endless circle? Because the number of lines depends on the **number of types**, not on the values written in them.

::: demonstracao
Let $t$ be the number of record types before block 9. The block adds four types: `9001`, `9900`, `9990` and `9999`. Each type gets one `9900` line, so there are $t + 4$ of them. Block 9 holds those lines, the opening, its own closing and the closing of the file: $t + 4 + 3 = t + 7$. None of these sums uses the content of the lines, only $t$. So every total can be known before writing.
:::

In the lesson's example there were seven types: `0000`, `0001`, `0990`, `C001`, `C100`, `C190` and `C990`. Block 9 has $7 + 7 = 14$ lines, the number the program showed.

## The child knows its parent by position
The `C190` does not carry the invoice number. It belongs to the `C100` that came before. The order of the lines is therefore **data**. Sorting the file by code, inserting lines in parallel or joining two files with a text tool may move children to another family without changing a single count.

The summary also has a uniqueness rule: within the same invoice, there cannot be two `C190` records with the same combination of tax treatment, type of operation and rate [@guia325, p. 106]. Whoever generates per item needs to group before writing. A program that adds up after rounding each item may differ by cents from one that rounds at the end. Choose one of the two and use the same in the checker.

## From the invoice summary to the month's tax
The chain of amounts goes on upwards. The total of debits in `E110` must equal the sum of ICMS in the outgoing summaries, with exclusions. Left out, for example, are the documents booked late, with code 01 [@guia325, record E110]. Their tax is paid with surcharges, separately [@guia325, p. 5].

Here lives an expensive and discreet mistake. An invoice from March, found in May, goes into May's file with the code for late bookkeeping. If the generator marks it as regular, every sum agrees, and March's tax has gone to May without the surcharges. It is a mistake of the **classified** kind: the arithmetic is perfect, and the label is wrong.

An honest checker therefore compares four things per invoice, and not only the number: key, status, period and amount. The key of the `C100` record in the guide includes the status and the invoice key [@guia325, p. 65]. Use the same identity.

::: experimento Four invoices on each side, and six findings
The counts are equal. Before you run it, say what you would conclude from them alone.
```python rodar
def check(origin, file):
    findings = []
    for key in sorted(origin.keys() | file.keys()):
        if key not in file:
            findings.append((key, "missing from the file"))
        elif key not in origin:
            findings.append((key, "does not exist at origin"))
        else:
            fields = ("status", "month", "amount")
            pairs = zip(fields, origin[key], file[key])
            for field, right, written in pairs:
                if right != written:
                    text = f"{field}: {right} became {written}"
                    findings.append((key, text))
    return findings


origin = {
    "A10": ("regular", 5, 500),
    "A11": ("cancelled", 5, 0),
    "A12": ("regular", 5, 300),
    "A13": ("late", 3, 90),
}
file = {
    "A10": ("regular", 5, 500),
    "A11": ("regular", 5, 80),
    "A13": ("regular", 5, 90),
    "A77": ("regular", 5, 40),
}
print("invoices:", len(origin), "and", len(file))
for key, finding in check(origin, file):
    print(key, finding)
```
The data are invented. "Late" abbreviates bookkeeping after the period.
:::

The list comes out ready for work because each line says **what became what**. `A11` shows a cancelled invoice that came back to life with 80 reais. `A13` shows the March invoice that lost its label. These are different repairs, in different places of the generator. A report that said "4 discrepancies" would send somebody to look for everything again.

## Two clocks in one file
The `0000` record carries the version of the layout. It decides how to read the rest, as [aula:canonico] discusses. Rectification complicates matters: it uses the layout **in force in the period reported**, with the validation program **up to date on the day of transmission** [@guia325, p. 5].

Think about what this demands of the ERP. To correct January in April, it needs January's rules, the master records as they were in January and the invoice that was missing. If the system keeps only the customer's current address, the rectified file tells a story that did not happen. The problem has a name in modelling: one date for when the fact held and another for when it was recorded. Keeping both is cheaper than reconstructing them.

## The window for correcting without permission
The deadline in the rule is the fifth day of the following month, and the state may change it [@sinief0209, clause 12]. Free rectification runs until the last day of the third month after the month reported [@sinief0209, clause 13, II].

::: experimento Dates the program works out
The first case is the guide's own example, to check the sum. The filing deadline uses the general rule. Replace `filing_day` with that of your state.
```python rodar
from calendar import monthrange
from datetime import date


def add_months(year, month, how_many):
    index = year * 12 + (month - 1) + how_many
    return index // 12, index % 12 + 1


def windows(year, month, filing_day=5):
    filing = date(*add_months(year, month, 1), filing_day)
    y, m = add_months(year, month, 3)
    free = date(y, m, monthrange(y, m)[1])
    return filing, free


for year, month in ((2013, 1), (2026, 11), (2026, 12)):
    filing, free = windows(year, month)
    print(f"{month:02}/{year}: file by {filing:%d/%m/%Y}, correct by {free:%d/%m/%Y}")
```
:::

Free rectification does not postpone delivery [@sinief0209, clause 13, § 6]. And it loses its effect in some cases, such as a period under tax inspection [@sinief0209, clause 13, § 7], unless state law allows it. After the third month, as a rule, permission is needed, with proof of an error of fact. States may waive it for ICMS [@sinief0209, clause 13, § 9].

```svg alt="Timeline from November 2026 to March 2027: month reported, filing on 5 December, free correction until 28 February, and after that only with permission" legenda="The green band is the space in which finding a mistake costs work. The yellow one, after it, is where it costs work and depends on somebody else saying yes. Dates under the general rule."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><path d="M10 78V136" stroke="#475569" stroke-width="2"/><text x="48" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">Nov</text><path d="M86 78V136" stroke="#475569" stroke-width="2"/><text x="124" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">Dec</text><path d="M162 78V136" stroke="#475569" stroke-width="2"/><text x="200" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">Jan</text><path d="M238 78V136" stroke="#475569" stroke-width="2"/><text x="276" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">Feb</text><path d="M314 78V136" stroke="#475569" stroke-width="2"/><text x="352" y="156" fill="#a9b7c6" font-size="16" text-anchor="middle">Mar</text><rect x="12" y="82" width="72" height="50" rx="7" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="48" y="103" fill="#e6edf3" font-size="15" text-anchor="middle">month</text><text x="48" y="122" fill="#e6edf3" font-size="15" text-anchor="middle">reported</text><rect x="98" y="82" width="214" height="50" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="205" y="113" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">correct freely</text><rect x="316" y="82" width="74" height="50" rx="7" fill="#3d3515" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="353" y="113" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">ask</text><path d="M98 82V46" stroke="#e6edf3" stroke-width="3"/><text x="98" y="36" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">5 Dec: file</text><path d="M314 132V180" stroke="#e6edf3" stroke-width="3"/><text x="386" y="198" fill="#e6edf3" font-size="16" text-anchor="end" font-weight="700">28 Feb: window ends</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.4s" repeatCount="indefinite" path="M98 140H312"/></circle></svg>
```

The drawing suggests when to run the checker. Once before delivery, of course. And again **at the end of the second month after**, when suppliers' late invoices have arrived and there is still time to correct without asking. The second run is a recommendation of this lesson.

# quebre
## The tax office holds the other half of the conversation
The invoice missing from your file usually exists elsewhere. It was authorised and is in the tax office's database. The buyer booked it as a purchase. What happens when the administration compares the two sides and says so?

**Uganda, by experiment.** Almunia and others drew 1,235 pairs of seller and buyer with diverging amounts. Some received a letter, others did not. Among those notified, 23.8% of the differences were corrected. In the group without a letter, 1.6%. The correction came almost always from the seller, even when only the buyer had been notified: somebody rang somebody [@almunia2025, p. 3-4].

**Ecuador, by natural experiment.** Carrillo, Pomeranz and Singhal followed companies notified of undeclared revenue. Most did not answer. Those that did raised their revenue and also their reported costs, by 96 cents for each dollar [@carrillo2017]. The tax barely changed.

The two stories teach opposite things, and both hold. Comparison works and gets the parties talking. And a checker that looks at **one side only** of the sum pushes the problem to the side nobody is looking at. If the cooperative's dashboard measures only missing sales, the mistakes will stay in the purchases. The remark about the dashboard is ours.

There is also the case in which both sides agree and lie. In Ecuador, 4.7% of the companies that could do so deducted invoices from front companies in 2015, created to sell paper [@carrillo2023, p. 428]. The invoice exists, the file brings it, and the goods never existed. It is the mirror image of goods without an invoice: perfect paper for a false event. Checking that the **physical receipt** exists is another department's work, and the checker should ask for that proof when a new supplier shows a high amount.

## "Did it pass the validator? Then send it"
It was the last day of the deadline, 16:10. The new checker had run for the first time the day before. Dora sent the message, and this was the conversation.

::: exemplo Six messages
**Dora:** Renato, the checker found 17 invoices missing from the file. Three are sales in contingency. Fourteen are supplier purchases we entered late. The validator approves it as it stands.

**Renato, director:** If the validator approves, what is the problem?

**Dora:** It has no way of seeing an invoice that is not there.

**Renato:** If it is late there is a fine. Send it today and we rectify later. Isn't that what rectification is for?

**Dora:** The three sales I can put in within an hour. The purchases need the goods-in check, and Lívia leaves at five.

**Renato:** Then sort it out. Whatever you do, don't miss the deadline.
:::

The names and numbers are invented. Notice that nobody proposed fraud. Renato is protecting the cooperative from a fine and believes, with some reason, that the rule provides for correction. Dora is asking him to understand a difference her sentence did not make clear: correcting what is **discovered** later is not the same as delivering in the knowledge that something is missing.

What makes the situation dangerous is the last message. "Then sort it out" hands the decision back to whoever has less power, and keeps the reckoning for whoever has more.

What is known about this kind of pressure? Buttross, Schmelzle and Rao asked 168 management accountants to decide on an improper deduction of expenses. Pressure from the superior had a particularly strong effect. The severity of the violation weighed too. The size of the amount did not, to a significant degree [@buttross2011]. We read only the abstract, and it is an experiment with members of a professional association, far from a real deadline and a real boss. It suggests that "it is a tiny amount" does not explain what people do, and that the position of whoever asks explains a good deal.

Go back to the program that showed which way an omission pushes. It changes the conversation, because the 17 invoices are not alike.

| Group | Effect on the tax | Is there time today? |
|---|---|---|
| 3 sales | if missing, the cooperative reports less than it owes | yes, one hour |
| 14 purchases | if missing, the cooperative pays more than it owes | no, still to be checked |

Dora answered with the table and one sentence: "I deliver at 17:30 with the three sales. The 14 purchases stay out today because goods-in has not been checked, and they go into the rectification by the 20th. I am recording this in the ticket, with the list, and I need your agreement in writing and the legal team's opinion on delivering with a known gap."

The price of this way out is real. The cooperative pays too much tax for a few days and spends hours on a second file. Dora is thought difficult that afternoon. And there is a risk she cannot assess alone: the rule asks for the **totality** of the information, with no exception for what goes against the declarant. Delivering with a known gap, even against oneself, may bring a penalty. That is why the legal team is in the sentence and not in a footnote. Another defensible answer would be to be a day late and accept the fine. The decision belongs to whoever answers for the company, with the full information in hand.

::: limite When it stops being a deadline and becomes something else
If the order were "leave the three sales out", the matter would change in nature. The law treats as a crime the act of suppressing or reducing tax by omitting information from the authorities, or by omitting an operation from a book required by tax law [@lei8137, art. 1, I and II]. At that point it is not time to negotiate skilfully. It is time not to carry it out, to keep the record and to go to the integrity channel, the legal team or a lawyer of your own. This lesson does not interpret the law for your case.
:::

**One step up.** Months later, Renato told the story at a meeting as an example of a team that "made a fuss on the last day". A director should read it the other way round. The alarm rang on the last day because the checker had been switched on the day before. The purchases were late because goods-in closes at five and nobody measures how many invoices are left for tomorrow. And the phrase "if the validator approves" had been going round for years, without anybody correcting it in the room where budgets are decided. The cooperative's board has a better question than "did we deliver on time?". It is "with how many known gaps did we deliver?". If the answer is always zero, distrust the gauge.

## After ninety days, silence confirms
The query of invoices received sometimes brings a surprise: a purchase nobody made. It may be a mistyped CNPJ, a supplier who mixed up branches, or somebody using the cooperative's name.

The recipient can answer with an event: confirm, say that the operation did not take place, or say that it is unknown. The period is 90 days from authorisation, in the wording in force since June 2026. It used to be 180. When the period ends without an answer, the operation is taken to have **happened** [@sinief0705, clause 15-C, *caput* and § 6].

For a designer, this is the opposite of the rule for an invoice with no answer. There, silence means nothing, and the company has to investigate. Here, silence has a meaning set by the rule, and against whoever kept quiet. The same system needs two treatments for absence. A queue of invoices received without a purchase order, sorted by days remaining, settles most of it. Its natural owner is whoever buys, not Dora.

## Rectify everything to change one line
Replacing the whole file looks excessive. There is a good reason: a single state, with no pieces that must be applied in order. The receiver does not have to guess whether the supplement arrived before the main file. It is the same choice discussed in [aula:reconciliar], between comparing states and following changes.

The cost appears on the sender's side. The new file carries **everything again**, including whatever has changed in the master records since then. Correcting one invoice may alter 40 others without anybody asking. So, before rectifying, compare the new file with the previous one and read the list of differences. It needs to contain what you meant to change and nothing else.

::: exemplo One line of the rectification record
Period: March. Reason: purchase invoice 4471 missing. Expected differences: one `C100`, one `C190`, the totals that depend on them. Differences found: the expected ones, plus 12 participants with a new address. Decision: put the addresses back to what held in March. Checked by: two people.
:::

## The file nobody locked
A file like this says whom the cooperative sells to, for how much, how often and how much it holds in stock. If it sells to individuals, it carries their document numbers. The SPED decree limits access to defined users, within their powers, and recalls commercial, tax and banking secrecy [@decreto6022, art. 4].

Those protections begin **after** sending. Before that, the text file went through a shared folder, Dora's computer, an e-mail attachment to the accountant and the copy the checker made in order to compare. The new checker increased the number of places.

The care is routine. A folder with access by name. Comparison done on the server, with a report that brings the key and the difference, and not the whole file. A date for deleting working copies, without touching the transmitted file and its receipt, which must be kept [@guia325, p. 6]. Whoever looks after personal data in the company takes part in that list.

## The checker that learns the generator's mistake
The lesson's design asks for an **independent** checker. Independence is not another program. It is another source and another rule.

If the checker reads the same database view the generator uses, and the view already excludes contingency, the two agree in the absence. If the same person wrote both rules from the same list of statuses, there is one act of forgetting. Test it like this: **plant a mistake**. Deliberately remove an invoice from a copy of the file, in a test environment, and see whether the checker reports it. Do the same with a changed amount, a cancelled invoice and an invoice from the wrong month. An alarm that has never rung has not proved that it works.

How many mistakes should you plant? It can be worked out. If the checker catches a fraction $p$ of mistakes of that kind, the chance of catching $k$ in a row is $p^k$. To be able to say "it catches more than 90%", we want a 90% checker to pass them all with a chance of no more than 5%:
$$ 0{.}9^{k} \le 0{.}05 \quad\Longrightarrow\quad k \ge \frac{\ln 0{.}05}{\ln 0{.}9} \approx 28{.}4 $$
That is 29 hits in a row. One mistake a month would take more than two years. Five a month get there in six months. The sum assumes mistakes that are independent and similar to real ones. If all the planted ones are alike, you have proved the same thing 29 times.

# agora
## Exercises, from recognition to design
::: exercicio 1. What kind of mistake is this?
Say whether the field is transcribed, classified or calculated, and which check would catch the mistake: (a) the amount of invoice 31 is 1,200.00 in the file and 120.00 in the invoice; (b) the month's total of debits is 50 reais higher than the sum of the summaries; (c) a return was booked as an ordinary sale.
:::
::: solucao
(a) Transcribed. The comparison with the origin catches it, if it compares the amount and not only the number.

(b) Calculated. The check from inside catches it: redo the sum of the summaries.

(c) Classified. The check from inside does not see it, because the sums agree. The comparison with the ERP sees it only if the ERP is right and the mistake was born in the generator. If the ERP also calls the return a sale, only a person, or a rule that links the invoice to the original sale, will notice.
:::

::: exercicio 2. The sum that approved the checker
The lesson's decision: 18 thousand reais to build, 500 a month, against six corrections of 40 hours at 120 reais an hour. (a) What fraction of the corrections must the checker avoid to pay for itself in the first year? (b) And in the second? (c) The lesson gave the checker as the choice. With these numbers, is the choice beyond dispute?
:::
::: solucao
(a) The checker costs $18{,}000 + 12 \times 500 = 24{,}000$. The corrections cost $6 \times 40 \times 120 = 28{,}800$. The fraction is $24{,}000 / 28{,}800 \approx 83\%$: it must avoid five of the six.

(b) In the second year it costs 6,000. The fraction falls to $6{,}000/28{,}800 \approx 21\%$: avoiding two of the six already pays.

(c) No. In the first year the margin is narrow, and a checker that catches only missing invoices does not avoid corrections due to wrong classification. The decision stands over two years or more, or if the risk of a fine enters the sum. Write the premise down: "all six corrections were due to a missing invoice". The lesson says so. If two had another cause, the first year would not pay.
:::

::: exercicio 3. A closing record that detects omission
The lesson's theorem says that a closing record calculated after the filter is blind. Propose a minimal change to the generator so that the working file itself, before delivery, reports the omission. Say what it still does not see.
:::
::: solucao
Count **before** the filter, somewhere else, and carry the number along. For example, a manifest made by the issuing service at the moment of authorisation: quantity, sum of the amounts and a digital fingerprint of the set of keys. The generator writes the file, and the checker compares it with the manifest.

The theorem no longer applies because the sum now depends on the origin, and not on what got through. What stays invisible: the invoice that the issuing service did not register either, goods without an invoice and wrong classification. The manifest is internal. It does not go into the official file, whose layout is fixed.
:::

::: exercicio 4. Dora's message
Rewrite Dora's first message so that Renato cannot answer "if the validator approves, what is the problem?". No more than 60 words.
:::
::: solucao
One version: "Renato, I need a decision by 16:30. Today's file omits three sales, 8 thousand reais, and reports less tax than we owe. I can add them in an hour. It also omits 14 purchases, which I can check only tomorrow. The validator cannot see absence. I propose delivering at 17:30 with the sales and rectifying the purchases by the 20th. Do you agree, in writing?"

From 0 to 5: it asks for a decision with a time; it states the effect in money, not in records; it separates the two groups; it brings a proposal with a date; it explains the validator in one sentence, without a lecture.
:::

## A qualifying case: the month in which everything agreed
Cooperativa Vale do Butiá, fictional, has a checker that compares the authorised invoices with the file every month. For 14 months, zero difference. In October a notice arrives from the tax office: nine sales from August appear in customers' books and not in its own. They add up to 61 thousand reais.

The investigation finds three facts. The nine invoices left in contingency on the same day. The issuing service stored them with the status "transmitted later". The checker reads the authorised invoices from the **same table** as the generator, with the same filter. The window for free rectification of August runs until 30 November.

The IT manager proposes to fix the filter in both programs and rectify August. The accountant wants to stop everything and review the 14 months. The chairman asks whether the notice is already a tax inspection.

Write the recommendation on one page.

::: solucao
**What the 14 months of zero were worth.** Nothing about contingency. Generator and checker had the same source and the same filter, and agreed in the absence. The zero measured the coherence of two programs, not completeness.

**The chairman's question comes first.** If the period is under tax inspection, rectification may have no effect. A notice may or may not be the start of one. That is a legal question, settled by the text of the notice and state law. Nobody transmits anything before the answer.

**August.** Prepare the file with August's layout, compare it with the one delivered and expect the list of differences to hold the nine invoices, their summaries and the dependent totals. Deadline: the free window closes on 30 November. Work with two weeks to spare.

**The other months.** Do not review everything in the same way. First search the issuing service's database for every invoice with a contingency type of issue over the 14 months, and cross it with the files. That is one query, not 14 reviews. If it finds a handful, review those months. If it finds many, the accountant was right.

**The repair.** Change the checker's **source**, and not only the filter: the list of authorised keys taken from the record of authorisations, without interpreting the internal status. And plant mistakes of different kinds every month.

**What is not known.** Why the status "transmitted later" exists and who else reads it. There are probably other reports with the same hole.

**Criteria, out of 10.** Explains why zero proved nothing: 3. Puts the legal question before transmission: 2. Limits the review with a query that can be refuted: 2. Changes the source, and not only the filter: 2. States what is not known: 1. Whoever only fixes the filter settles August and stores up the next fright.
:::

## A research project that fits in one term
**Question.** Where are the differences between authorised and booked invoices born: omission, amount, status or period?

**Data.** Three to five volunteer companies, 12 months of authorised keys and of delivered files, without customer or product names, under a confidentiality agreement.

**Method.** Match by key, classify each difference by kind and by the direction of its effect on the tax. Two people classify separately and measure their agreement. Compare with the 25% of companies that erred against themselves in Uganda, bearing in mind that there the unit is the company, and here it is the invoice.

**Threats.** Volunteer companies tend to be the well-organised ones. Rectification erases the original mistake: the first version delivered must be kept. And the study may reveal a real tax problem, so the agreement on what to do in that case comes before collection, with legal support.

# lembrar
## For whom did SPED get cheaper?
The guide speaks of streamlining and of reducing obligations. Lima, Galegale, Arima and Côrtes asked 20 companies what really happened between 2007 and 2013. The result was a rise in compliance costs, temporary and permanent, weighing more on smaller companies. For 65% of those interviewed, a critical factor was the survival of old obligations that the new one had already made unnecessary. The authors also saw signs that administrative cost had moved from the public side to the taxpayer. And most of those interviewed still thought that the project would bring society more benefit than cost [@lima2016].

Read it with the limit the authors themselves declare: 20 companies, not chosen at random, and public spending data of poor quality. It is not a portrait of the country. It is a reason to measure.

On the other side of the counter, Dantas interviewed tax auditors in Sergipe. In the abstract, technology improved the work in part, with gaps in training, in dissemination and in improving its use [@dantas2019]. The data arrive complete, and do not always meet someone who knows what to ask.

Majolo proposed, in a law dissertation, that these obligations go through regulatory impact analysis. The requirement is recent in the federal administration, and the author points to doubt about how far it reaches into taxation. The argument is that the analysis protects the citizen and also gives legitimacy to the work of the tax office [@majolo2022].

## Why ask again for what has already been reported?
Serra Miúda's sales were authorised invoice by invoice. The tax office has the invoices. Why deliver, the following month, a file that repeats them?

The best defence lies in what the invoice does **not** have: the purchase as seen by the buyer, the adjustments, the credit the company believes it has, the stock. There, the file brings new information. The second defence is redundancy: two sources that can disagree make a check.

The criticism is good too. For a company's own invoices, the repetition is almost a copy, and each copy is a chance for a mistake. The rule already recognises this: since 2020, the state may dispense with information in the file on internal operations that it received by electronic document [@sinief0209, clause 4, § 4].

::: debate Check two or receive one?
Those who defend two sources recall that the copy made by the taxpayer reveals what the **taxpayer** understands. Those who defend one answer that the difference between copies mostly measures software defects.

This lesson's position: redundancy is worth having when the sources are independent and somebody looks at the difference. Without both conditions, it is only double work. The Uganda study helps here. Seller and buyer both reported each transaction, and the comparison existed on paper. Behaviour changed only when somebody sent the letter [@almunia2025].
:::

## What is firm and what is a choice
| Statement | Where it comes from |
|---|---|
| There is no supplementary file | rule, read on 30/12/2026 |
| A closing record after the filter does not detect omission | our proof |
| Block 9 has seven lines more than the earlier types | our proof, on the guide's rule |
| Comparing both sides brings corrections | experiment in Uganda |
| Correcting one side may shift the mistake | study in Ecuador |
| Checker with its own source and a planted mistake | our recommendation |
| Deliver the sales and leave the purchases for later | Dora's choice, with a risk to be validated |

Of the 15 works in this lesson, 3 were read only in abstract, and the others in full or in the parts indicated. Layout, deadlines, status codes and states with their own rules **age**. The guide we read already brings new fields for January 2027. Check the version every month, and leave the tax decision with whoever answers for it.

## Open questions
**How much error is born in the copy?** In this search we did not find a Brazilian study comparing authorised invoices with the books of the same company. The states hold both sides. A study with anonymous data would tell whether the monthly file adds information or noise.

**Notify or punish?** The Uganda experiment tested letters. It is still to be seen whether an automatic notice, at the moment of delivery and without a threat, would correct more among confused companies than among strategic ones. The difficulty is telling them apart beforehand.

**What is left of the file with the new taxes?** The guide leaves IBS, CBS and IS out. While the two systems live together, the same sale will feed different calculations. How to prove that they start from the same set of invoices is an architecture question that will reach your project. See [aula:ibscbs].

## What would make this lesson change its advice
If the official validator came to receive the list of authorised keys and to report absences, much of the reason for a checker of your own would go. If your state dispenses with a company's own invoices, the effort should move to purchases and stock. And if the company's single source were the record of authorisations itself, the comparison with the ERP would become a test of the ERP, and not of the file.

## Four sentences to take away
- Approved by the validator means well formed, not complete.
- Ask which way the omission pushes before asking who made the mistake.
- A checker that drinks from the same source agrees with the mistake.
- Correcting what was discovered later differs from delivering in the knowledge that something is missing.
