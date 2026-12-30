# ideia
## To authorise is to register, not to approve
The first pass said that an invoice is valid only once authorised. The rule defines the NF-e as a document of digital existence, made valid by two things: the electronic signature of the issuer and the authorisation of the tax administration, given **before** the event that creates the tax [@sinief0705, clause 1, § 1].

What does that authorisation guarantee? Less than the name suggests. It results from formal rules and does not confirm the tax information in the invoice [@sinief0705, clause 4, § 3, I]. The tax office checks the issuer's standing, the authorship, the integrity, the layout and the number [@sinief0705, clause 6]. A wrong rate in a well-filled field may pass.

The second function matters most to anyone who designs systems. The authorisation **uniquely identifies** an invoice by issuer, number, series and authorisation environment [@sinief0705, clause 4, § 3, II]. To authorise is therefore to occupy a place in a sequence. Whoever arrives later with the same place is refused.

::: definicao Natural key and access key
The **natural key** is what the law uses to say that two invoices are the same one: state, issuer, model, series and number, within an authorisation environment.

The **access key** is the 44-position text that carries the natural key plus four more pieces of information: year and month of issue, type of issue, an eight-position numeric code and a check digit [@moc7, Overview, items 2.2.6 and 2.2.7].
:::

The numeric code exists for security. Everything else in the key can be deduced by someone who knows the company, so the manual asks for those eight positions to be random [@moc7, Overview, item 2.2.6.1]. Keep this detail in mind. It explains the most common rejection of the day we are about to analyse.

## Four situations that screens tend to mix up
"The invoice had a problem" may mean four things, and each has its own owner, deadline and repair.

| Situation | What exists at the tax office | What to do |
|---|---|---|
| Rejected | nothing: the number is still free | fix the cause and send again with the same number |
| Authorised with a mistake | a valid invoice | correction letter, cancellation or another invoice, depending on the mistake |
| No answer | nobody knows | query with the stored key |
| Issued in contingency | nothing yet, or an advance notice | transmit within the deadline and follow up |

The second row surprises people who come from other systems. After authorisation, the correction letter cannot reach whatever sets the amount of tax, a change of sender or recipient, or the date of issue or departure [@sinief0705, clause 14-A]. An authorised invoice is a published fact. It is corrected by **another fact**, which the manual calls an event, and not by editing.

There used to be a fifth situation, "denied", in which the tax office registered the invoice and refused its use because of an irregular registration. For the NF-e it became a cause of rejection on 1 August 2024 [@sinief0705, clause 7, I, "g" and "h"]. An old system may still have that state. Read it as history, not as a new path.

## Neighbours that look like the same thing
- **The DANFE is not the invoice.** It is the paper that travels with the load and makes the query easier. The invoice is the file.
- **Contingency is not a draft.** An invoice in contingency counts as issued at the moment the rule sets, under a condition: if the authorisation never comes, the effect is undone [@sinief0705, clause 11, § 12].
- **Resending is not issuing in contingency.** Resending repeats the same request to the same place. Contingency makes another request, through another door.
- **The NFC-e is another model.** The consumer receipt is model 65, with its own deadlines and contingency. The rejection data we will look at come from it, and we will say so.

The doubt about a request with no answer, in general, is the subject of [aula:falhaparcial]. Here it gains three elements the general lesson lacks: the law says who may break the tie, the number is scarce, and a lorry is waiting.

# imagine
## Where the ferry is right and what it hides
The radio gets the main point right: the answer may be lost on the way back, and whoever stands on the quay cannot tell that from a request that never arrived.

The story hides three things.

**The quay has a single harbour master.** With the NF-e, the plan for a silent radio is to call **another** authority, which can also say yes. The two do not talk at the time. The ferry could leave with two clearances.

**The ferry comes back, and the goods do not.** If the clearance was wrong, the crew returns. Food delivered to a shop has already been sold.

**The ferry's form has no owner.** In a company it does: somebody answers for every sheet of security paper used, and that person is hardly ever on the quay at five in the morning. The section "Break it on purpose" tells that conversation.

# preveja
## Whose fault is "no answer", usually?
The commonest guess is that SEFAZ is down. The 2018 manual of good practice for NFC-e issuers suggests looking inwards. It observes that close to 70% of companies had no contingency issue at all on a given day, or had few. It concludes, with the caveat that this is what "apparently" happens, that most contingency came from how the software handles communication failures and from the quality of the connection [@boas2018, item 15].

This is an observation by the people who run the service, with no published method, about the consumer receipt. Even so, it changes the first question on call. Before "is SEFAZ down?", ask "are other companies issuing?".

## The day the same invoice was refused nineteen times
The same manual lists, as an example, the 50 most frequent rejections of a single day, with the number of refusals and the number of different access keys [@boas2018, item 27 and annex]. Divide one column by the other.

::: experimento Who insists without fixing
Before you run it, place a bet: which rejection leads, a tax mistake, a wrong record or a repeated invoice?
```python rodar
rejections = [
    (539, "duplicate, different key", 2_721_610, 143_958),
    (778, "product code does not exist", 2_172_567, 75_344),
    (204, "duplicate", 1_614_137, 252_662),
    (291, "expired certificate", 487_647, 22_500),
    (383, "wrong tax code", 453_302, 43_387),
]
for code, name, times, invoices in rejections:
    mean = times / invoices
    print(f"{code}  {name:<28}{times:>9}{mean:>6.0f} per invoice")

repeated = sum(t for c, _, t, _ in rejections if c in (539, 204))
total = sum(t for _, _, t, _ in rejections)
print(f"duplicates: {100 * repeated / total:.0f}% of these five")
```
:::

The leader is 539: the invoice already exists, **with another access key**. Each key refused for that reason knocked on the door 19 times, on average. The third, 204, is also repetition. Together they make 58% of the refusals among the top five. The mistake that keeps the tax office busiest, in this picture, is not knowing that the invoice has already been authorised. The second is not reading the answer.

The average hides the distribution, and the sum is ours. A single program in a loop may have produced much of the number. That strengthens the point: a loop without a brake is visible to whoever is on the other side.

So the brake was built over there. By the manual's preferred criteria, more than 30 identical rejections of the same invoice may leave the taxpayer for up to an hour receiving rejection 656, improper consumption, for **every** request. After 50 blocks, access may stay suspended until the company contacts the state [@moc7, Annex I, item 4.3.1]. The rule allows suspension even for those who erred without intent [@sinief0705, clause 19-B].

Translate that to the yard: one invoice with a wrong product code, in a loop without a limit, can stop the other 39.

## Three guesses to correct before moving on
**"If I query and find nothing, the invoice was not authorised."** Not being on file **now** differs from never being on file. The request may be on its way.

**"The new number avoids a double invoice."** It does not. The next section shows what it does buy.

**"I will query later, when I can."** There are two clocks. Ordinary cancellation runs for 24 hours after authorisation, and only if the goods have not moved [@sinief0705, clause 12]. And the query by key has a limit: the manual speaks of 180 days from issue and provides for refusing a key more than six months old [@moc7, Overview, item 5.4]. Silence has an expiry date.

# rodar
## The new number does not avoid a double invoice: it gives each one a name
Two worlds are possible after the silence: the request never arrived, or it arrived and the answer was lost. There are three plans: insist at home with 103, send 103 to the reserve, or send a 104 to the reserve. Six cases fit on one screen.

::: experimento Every world at once
Look for the cases with two invoices in the list. Then see in which of them you can say "cancel 103" without causing confusion.
```python rodar
def authorise(base, number):
    if number in base:
        return "duplicate"
    base.add(number)
    return "authorised"


plans = {
    "103 again at home": ("home", 103),
    "103 at the reserve": ("reserve", 103),
    "104 at the reserve": ("reserve", 104),
}
for plan, (target, number) in plans.items():
    print(plan)
    for arrived in (False, True):
        bases = {"home": set(), "reserve": set()}
        if arrived:
            authorise(bases["home"], 103)
        answer = authorise(bases[target], number)
        invoices = [(who, n) for who in bases for n in sorted(bases[who])]
        world = "1st one arrived" if arrived else "never arrived"
        print(f"  {world:<18}{answer:<12}{invoices}")
```
The program is a simplification: each authority refuses a repeated number in its own file, and the two files do not talk.
:::

**Insisting at home is safe.** A single authority, with a memory, refuses the repetition. The flaw of this plan is another: home is silent, and the lorry does not leave.

**103 at the reserve may create two invoices with the same natural key.** Both are authorised.

**104 at the reserve may also create two invoices.** The difference is that they have different names. "Cancel 103" becomes a sentence with a single meaning.

::: teorema No immediate plan is perfect
Suppose home does not answer, the reserve does not consult home, and the issuer knows only its own messages. A plan that always delivers an authorised invoice, in both worlds, produces two authorised invoices in one of them.
:::
::: demonstracao
In both worlds, the issuer has seen exactly the same thing: it sent 103 and received nothing. A plan that depends only on what it saw therefore does the same in both. In the world where the request never arrived, the only possible invoice comes from the reserve, because home does not answer. So the plan asks the reserve for an invoice. In the other world it asks too, and the reserve authorises, because it does not know about home. Since home had already authorised 103, there are two.
:::

The statement and the proof belong to this lesson, and the argument is that of indistinguishability, which [aula:falhaparcial] develops. The practical consequence is to take an impossible target off the table. The question is no longer "how do we never have two?" and becomes "how do we notice and undo the spare one in time?".

```svg alt="Two timelines. In the upper one the request is lost going out. In the lower one the authorisation is lost coming back. The ERP side is identical in both" legenda="Cover the right half with your hand. What is left, on the left, is all the ERP can see, and it is the same in both worlds."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="82" y="24" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">what the ERP sees</text><text x="286" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">what happened</text><path d="M168 10V292" stroke="#475569" stroke-width="2" stroke-dasharray="5 5"/><rect x="12" y="40" width="140" height="104" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="82" y="64" fill="#a9b7c6" font-size="15" text-anchor="middle">world 1</text><text x="82" y="94" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">sent 103</text><text x="82" y="124" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">… silence</text><rect x="284" y="74" width="106" height="40" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="337" y="99" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">file: empty</text><path d="M180 84H214" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><path d="M212 78L222 84L212 90z" fill="#facc15"/><path d="M229 77l14 14M243 77l-14 14" stroke="#fb8b8b" stroke-width="4"/><text x="180" y="138" fill="#fb8b8b" font-size="15" text-anchor="start">lost going out</text><rect x="12" y="172" width="140" height="104" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="82" y="196" fill="#a9b7c6" font-size="15" text-anchor="middle">world 2</text><text x="82" y="226" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">sent 103</text><text x="82" y="256" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">… silence</text><rect x="284" y="206" width="106" height="40" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="337" y="231" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">file: 103</text><path d="M180 214H272" stroke="#facc15" stroke-width="3"/><path d="M270 208L280 214L270 220z" fill="#facc15"/><path d="M280 238H254" stroke="#34d399" stroke-width="3" stroke-dasharray="6 4"/><path d="M256 232L246 238L256 244z" fill="#34d399"/><path d="M223 231l14 14M237 231l-14 14" stroke="#fb8b8b" stroke-width="4"/><text x="180" y="270" fill="#fb8b8b" font-size="15" text-anchor="start">lost coming back</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M180 214H270"/></circle></svg>
```

## The system's authors wrote this in the manual
The most interesting part of the contingency manual is a design confession. It says that more than one authorisation environment exists, that keeping them in step in real time is technically impossible and that, for this reason, two invoices with the same natural key may be authorised, one in each environment [@moc7, Annex III, item 2.1.3.6].

Their answer had three parts, and each is a lesson in architecture:

1. **Make the collision visible.** The type of issue went into the access key. So the two invoices never share the same 44-position key, even with the same number.
2. **Accept the imperfect state.** The manual warns that mistakes in the applications will inevitably happen, and treats both invoices as valid, because the tax office authorised both.
3. **Say who cleans up.** The company promptly cancels the one that did not travel with the goods.

This order deserves to be copied. First, an identity that cannot be confused. Then, a recognised intermediate state. Last, an owner for the clean-up. Many projects start with the third part and discover, when trouble comes, that they cannot tell the two copies apart.

## How long to wait before changing doors
Ipê-Roxo waits three minutes. Where does a number like that come from? If you knew when the service would return, you would decide without error: back soon, wait; back late, change at once. Since you do not know, you can choose the limit that protects you from the worst case.

Call $c$ the cost of each minute stopped and $B$ the cost of entering contingency: paper, checking, clean-up the next day. Let $T$ be the waiting limit and $v$ the instant at which the service would return. Let $b = B/c$, the cost of contingency measured in minutes.

::: teorema Wait until waiting costs as much as leaving
The worst case, against someone who could guess $v$, is
$$ R(T) = 1 + \max\left(\frac{T}{b}, \frac{b}{T}\right) $$
and its smallest possible value is 2, at $T = b$.
:::
::: demonstracao
The guesser pays $\min(v, b)$, in minutes. If the service returns before the limit, $v \le T$, you pay $v$. The ratio $v / \min(v, b)$ is 1 when $v \le b$ and at most $T/b$ after that, below $R(T)$.

If the service returns right after the limit, you have paid $T + b$. The guesser would pay $\min(T, b)$. If $T \le b$, the ratio is $(T + b)/T = 1 + b/T$. If $T \ge b$, it is $(T + b)/b = 1 + T/b$. Later returns do not raise the ratio, because you have already stopped paying for the wait. The larger of $T/b$ and $b/T$ is never below 1, and equals 1 only at $T = b$.
:::

::: experimento The three-minute limit, checked
A minute stopped costs 120, from the 7,200 an hour in the lesson. If entering contingency costs 360 each time, an invented number, then $b = 3$.
```python rodar
RESERVE = 3
ONE_SECOND = 1 / 60


def worst_case(limit):
    back = limit + ONE_SECOND
    paid = limit + RESERVE
    ideal = min(back, RESERVE)
    return paid / ideal


print("wait until   worst case (times the ideal)")
for limit in (0, 1, 2, 3, 5, 10, 30):
    print(f"{limit:>5} min{worst_case(limit):>14.1f}")
```
:::

The problem is an old acquaintance of people who study algorithms that decide without seeing the future. The proof above is ours. Use it with three cautions.

**It protects from the worst case, not the average.** With a history of outages you can do better: if almost every outage ends within a minute, wait two.

**The cost of a minute is not constant.** At 04:50, a minute is worth nothing. At 05:55, it is worth the whole delivery window. The right limit may shrink as the hour goes by.

**The timeout of the call is another number.** The NFC-e manual reports that many companies wait 20 to 50 seconds for an answer, and suggests a small number of repeats, for instance three [@boas2018, item 28]. Three minutes have room for some of those attempts.

## Four doors, and what brings each one down
The rule leaves the choice to the company and sets no hierarchy among the forms [@moc7, Annex III, item 2.1]. The table compares them by what matters to the design: what each door depends on. Rules read on 30 December 2026.

| Door | It needs | Afterwards |
|---|---|---|
| Wait | time | nothing |
| SVC, the reserve | internet, certificate **and** activation by the home SEFAZ | nothing to resend to home |
| EPEC, the advance notice | internet and the national environment | send the invoice within 168 hours |
| FS-DA, the security paper | special paper in stock and a printer | send the invoice within 168 hours |

The third column comes from the manual [@moc7, Annex III, item 2] and from the deadline in the rule [@sinief0705, clause 11, § 7]. The second holds the costliest trap. The reserve **is not a service the company turns on**. The state has to activate it, and activation was conceived, at first, as the act of a person, useful above all for long and foreseeable stops [@moc7, Annex III, item 2.1.3.3]. A design that has only the SVC has no plan for a short outage, nor for its own internet.

EPEC was created partly for that: a route through another address, with a small file, when the SVC has not been activated [@nt2014001, item 2]. Since October 2026 it has not been available to issuers in Paraíba and Paraná [@sinief0705, clause 11, § 19]. A company with branches in several states therefore needs a plan **per state**, kept as data with an effective date, and not as an `if` in the code. The subject continues in [aula:ibscbs].

```svg alt="Matrix of three doors by three situations. SVC opens only if the state switched it on. EPEC fails without internet. Security paper works in all three" legenda="Read by column: choose the situation and see which doors stay open. The internet column leaves only one. EPEC also depends on the state."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="152" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">state switched</text><text x="152" y="43" fill="#a9b7c6" font-size="15" text-anchor="middle">SVC on</text><text x="252" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">state</text><text x="252" y="43" fill="#a9b7c6" font-size="15" text-anchor="middle">did not</text><text x="352" y="24" fill="#a9b7c6" font-size="15" text-anchor="middle">company has</text><text x="352" y="43" fill="#a9b7c6" font-size="15" text-anchor="middle">no internet</text><text x="8" y="85" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">SVC</text><rect x="108" y="56" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="85" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ yes</text><rect x="208" y="56" width="88" height="46" rx="7" fill="#2a3139" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="252" y="85" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">× no</text><rect x="308" y="56" width="88" height="46" rx="7" fill="#2a3139" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="352" y="85" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">× no</text><text x="8" y="141" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">EPEC</text><rect x="108" y="112" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="141" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ yes</text><rect x="208" y="112" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="252" y="141" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ yes</text><rect x="308" y="112" width="88" height="46" rx="7" fill="#2a3139" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="352" y="141" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">× no</text><text x="8" y="197" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">FS-DA paper</text><rect x="108" y="168" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="197" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ yes</text><rect x="208" y="168" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="252" y="197" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ yes</text><rect x="308" y="168" width="88" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="352" y="197" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">✓ yes</text></svg>
```

# linhas
## Save the invoice before sending it, with the random code inside
The day's list began with 2.7 million refusals for "duplicate with a different key". How does a company produce the same invoice with another key? The manual describes the rule: an invoice with that natural key already exists, and something else differs, such as the numeric code [@moc7, Annex I, rule 2B08-10].

The likely path is this. The program builds the file, draws the numeric code and sends it. Time runs out. Somebody clicks "issue" again. The program **builds it again**, draws another code and sends an invoice that, as far as it knows, is the same one.

::: experimento Build it again or read it from disk
```python rodar
import random


def build(number, draw):
    return number, draw.randrange(10**8)


def sefaz(base, invoice):
    number, code = invoice
    if number not in base:
        base[number] = code
        return "100 authorised"
    if base[number] == code:
        return "204 duplicate: it is your invoice"
    return "539 duplicate: the key is another"


def issue(saves_first, draw):
    base, disk = {}, {}
    invoice = build(103, draw)
    if saves_first:
        disk[103] = invoice
    sefaz(base, invoice)
    invoice = disk.get(103) or build(103, draw)
    return sefaz(base, invoice)


draw = random.Random(7)
print("builds it again:", issue(False, draw))
print("reads the disk: ", issue(True, draw))
```
The program is ours. It assumes that the first request arrived and that the answer was lost.
:::

Both answers are refusals, and they are worth very different things. The 204 confirms that **your invoice** is there. At the state's discretion, when the cryptographic digest of the file equals that of the authorised invoice, the answer may even bring the authorisation protocol [@moc7, Annex I, rule 2B08-20]. Repeating the same file becomes a query. The 539 leaves you without the key of the invoice that exists: the rejection text provides for showing it, but the rule is optional.

The design rule follows, in one sentence: **draw, sign and save before transmitting; when repeating, transmit what was saved.** It is the same idea of storing the intention before the effect, which [aula:outbox] develops. The difference is that here the exact text matters, because the signature and the key depend on it.

## The number is born when the invoice is saved, not when the screen opens
Numbering is sequential, per establishment and per series [@sinief0705, clause 3, II]. Databases offer ready-made counters, and many of them **do not give back** the number when the operation is undone. For an internal code, a gap bothers nobody. Here, each gap is a question from the tax office.

::: experimento Two people gave up on the sale
```python rodar
def number_on_opening(sales):
    following, invoices = 103, {}
    for sale, gave_up in sales:
        number = following
        following += 1
        if not gave_up:
            invoices[number] = sale
    return invoices, following


def number_on_saving(sales):
    following, invoices = 103, {}
    for sale, gave_up in sales:
        if gave_up:
            continue
        invoices[following] = sale
        following += 1
    return invoices, following


sales = [("V1", False), ("V2", True), ("V3", False), ("V4", True), ("V5", False)]
for rule in (number_on_opening, number_on_saving):
    invoices, following = rule(sales)
    gaps = [n for n in range(103, following) if n not in invoices]
    print(rule.__name__, sorted(invoices), "gaps:", gaps)
```
:::

The second rule leaves no gap, and charges a price. Assigning the number and saving the invoice must happen in the same transaction, and whoever issues on the same series waits their turn. It is a queue of one. For Ipê-Roxo's volume, the wait is a matter of thousandths of a second. For hundreds of invoices a second, the way out is to open **more series**, one per issuing point, each with its own counter. The rule allows series, and the state may limit how many [@sinief0705, clause 3, §§ 1 and 2]. The ranges from 890 upwards have reserved uses [@moc7, Overview, item 2.2.8].

In the states without voiding, this section has gained weight. The best lost number is the one that was never born.

## Voiding a number shuts the door on a late request
Go back to 103. The sale left with 104. You query, and the answer is "not on file", rejection 217 [@moc7, Overview, item 5.4.4]. Is it over?

Not yet. The query photographs an instant. If the request was stuck in some queue along the way, it may arrive a second later and be authorised. The company would have a valid invoice that nobody is looking for any more.

**Voiding** the number (*inutilização*) solves this. The taxpayer declares that it will not use the number, by the 10th of the following month [@sinief0705, clause 14]. From then on the authoriser refuses that number, with rejection 206 [@nt2023002, p. 9]. To a student of distributed systems this is a tombstone: a record that takes the place so that a late message cannot revive what has died. This reading is ours. The rule speaks of breaks in the sequence, not of late messages.

```svg alt="Timeline of number 103: sending, a query that finds nothing, a tombstone, and the late request that hits the tombstone and turns back" legenda="Follow the yellow dot, which is the late request. Without the tombstone in the middle, it would reach the file and become an authorised invoice."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="40" y="24" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">ERP</text><text x="336" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">tax office file</text><path d="M40 34V290" stroke="#6aaeff" stroke-width="3"/><path d="M336 34V290" stroke="#34d399" stroke-width="3"/><text x="52" y="56" fill="#e6edf3" font-size="15" text-anchor="start">05:02 sends 103</text><path d="M40 66H250" stroke="#facc15" stroke-width="3"/><rect x="250" y="54" width="24" height="24" rx="7" fill="#3d3515" stroke="#facc15" stroke-width="2"/><text x="282" y="72" fill="#facc15" font-size="15" text-anchor="start">stuck</text><path d="M262 78V236" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="52" y="110" fill="#e6edf3" font-size="15" text-anchor="start">05:31 query: not on file</text><path d="M40 120H322" stroke="#6aaeff" stroke-width="3"/><path d="M320 114L330 120L320 126z" fill="#6aaeff"/><text x="52" y="162" fill="#e6edf3" font-size="15" text-anchor="start">05:32 tombstone on 103</text><path d="M40 172H314" stroke="#c084fc" stroke-width="3"/><path d="M312 166L322 172L312 178z" fill="#c084fc"/><path d="M322 196V166q0-14 14-14t14 14v30z" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="336" y="186" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">103</text><text x="52" y="268" fill="#fb8b8b" font-size="15" text-anchor="start">05:33 arrives: refused (206)</text><path d="M262 236H308" stroke="#facc15" stroke-width="3"/><path d="M313 229l14 14M327 229l-14 14" stroke="#fb8b8b" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M40 66H262V236H308"/></circle></svg>
```

::: limite The rule changed in three states, and the design lost its tombstone
Since 1 November 2026, the voiding request has not applied to Acre, Bahia and São Paulo [@sinief0705, clause 14, § 6]. The service was switched off in those states on 11 November 2026 and may answer with a 404 error or with rejection 998 [@nt2023002, items 2.5 and 5.1]. Read on 30 December 2026.

A program that treats 404 as "service down" may repeat that request for ever. And the question "what stops 103 from being authorised later?" lost its old answer. Two things reduce the risk: the move to an answer on the same connection, seen next, and the refusal of a late issue date. For a normal invoice, the rule speaks of more than 30 days, or another limit set by the state [@nt2025001, rule B09-20]. The procedure to adopt is a decision for whoever answers for tax.
:::

## The system is giving up on promising an answer later
The original design accepted batches. The company sent one, received a **receipt** and came back later to collect the result. The states undertook to process 95% of the volume within three minutes [@moc7, Overview, item 4.3].

The receipt looks like a good idea, and it creates one more place to get lost. Now there are two silences: that of the sending and that of the collecting. In 2025, a technical note made an answer on the same connection compulsory for a batch of a single invoice. The reasons given were fewer steps, fewer problems in companies' programs and less contact with the tax office [@nt2025001, item 2.3]. The October 2026 version of another technical note provides for the end of the asynchronous request, with production on 5 April 2027, still to come at the date of this reading [@nt2023002, p. 4].

The lesson is not that synchronous is better. [aula:sincassinc] deals with that choice. What we see here is a national service trading **throughput for clarity**: each answer closes the matter, and the queue goes back inside the company, which is where Ipê-Roxo's design had put it.

## Closing the sequence: one outcome per number
The issuing queue exists so that the yard does not stop. The sequence control exists so that people can sleep. The daily question is: does any number we sent lack an outcome?

::: experimento The nine o'clock board
The hours field counts from authorisation. Compare Minas Gerais and São Paulo for invoice 104, and look for the invoice that has already missed the ordinary deadline.
```python rodar
NO_VOIDING = {"AC", "BA", "SP"}


def outcome(invoice, state):
    status, covered_by, hours = invoice
    if status == "authorised" and covered_by is None:
        return "ok"
    if status == "authorised":
        if hours <= 24:
            return f"cancel (covered by {covered_by})"
        return "past 24 h: take it to the tax team"
    if status == "not on file":
        if state in NO_VOIDING:
            return "keep the proof of the query"
        return "request voiding by the 10th"
    return "query with the stored key"


invoices = {
    101: ("authorised", None, 5),
    102: ("authorised", 106, 5),
    103: ("authorised", 107, 30),
    104: ("not on file", 108, 5),
    105: ("no answer", 109, 5),
}
for state in ("MG", "SP"):
    print(state)
    for number, invoice in invoices.items():
        print("  ", number, outcome(invoice, state))
```
The data are fictional, and the outputs are labels of this lesson. Each company confirms the procedure with whoever answers for tax.
:::

Invoice 103 is the costliest line. It was authorised, the sale left with 107, and 30 hours went by. Ordinary cancellation is over. The state may accept a late request in exceptional cases [@sinief0705, clause 12, sole paragraph]. May is not must. The cost of not querying early shows up here: one sale with two tax debits and a conversation with the finance department.

There is also a 168-hour period for cancellation by substitution, created for the invoice that plays the part of a consumer receipt. The wording we read takes effect on 5 May 2027 [@sinief0705, clause 12-A]. Do not apply it to Ipê-Roxo's sale, which is between companies and involves transport.

## The check digit, seen through the remainder
The lesson's challenge showed that swapping `A` for `6` keeps the CNPJ valid. Is that bad luck with one example? No. We can say which swaps get through.

::: teorema The invisible swaps
Take a code checked by the sum $\sum_i p_i\, x_i$ modulo 11, with weights $p_i$ between 2 and 9. Replacing a single character of value $a$ by one of value $b$ leaves the sum unchanged if and only if $a - b$ is a multiple of 11.
:::
::: demonstracao
The sum changes by $p_i (a - b)$. Since 11 is prime and $p_i$ lies between 2 and 9, 11 does not divide $p_i$. So 11 divides the product only when it divides $a - b$.
:::

Among the ten digits, the largest difference is 9: no swap gets past the sum. With letters, values go up to 42, and pairs appear at distances 11, 22 and 33.

::: experimento How many pairs are invisible
```python rodar
import string

value = {c: ord(c) - 48 for c in string.digits + string.ascii_uppercase}


def blind(symbols):
    pairs = [(a, b) for a in symbols for b in symbols if a < b]
    same = [a + b for a, b in pairs if (value[a] - value[b]) % 11 == 0]
    return len(same), len(pairs), same


for name, symbols in (("digits only", string.digits), ("with letters", list(value))):
    bad, every, listed = blind(symbols)
    print(f"{name}: {bad} of {every} swaps pass ({100 * bad / every:.1f}%)")
print("swaps with A:", [p for p in listed if "A" in p])
for a, b in ("0O", "1I", "8B", "5S", "2Z", "6G"):
    caught = (value[a] - value[b]) % 11 != 0
    print(a, b, "the sum changes" if caught else "the sum stays")
```
:::

That makes 43 pairs in 630. The good news is in the last lines: the confusions of someone copying by hand, such as `0` and `O`, `1` and `I`, `8` and `B`, change the sum. The flaw lives in pairs that do not look alike, such as `A` and `W`. This suggests that the greater risk is not the person typing, but the program that swaps letters by mistake.

There is a second gap. Remainders 0 and 1 become the same digit, 0. A swap that takes the remainder from 0 to 1, or the reverse, also gets past that digit. If every remainder were equally likely, this would happen in 2 out of every 110 swaps that change the sum. In the CNPJ, the second digit gives another chance to catch it. The access key has a single digit for 43 positions [@ntconjunta2025, item 5].

How much this matters depends on the mistakes people make. Verhoeff's doctoral thesis, published in 1969, analysed pairs of right and wrong codes from Dutch payment centres. Among the 12,112 pairs of six digits, 78.9% differed in one position only [@verhoeff1969, p. 14]. Swaps of neighbours came to 1,237 [@verhoeff1969, p. 16], about 10% by our own count. These were people copying numbers by hand or by machine, in the 1960s. The share may differ on a screen with automatic filling.

::: debate The letters that may confuse
The joint technical note on tax documents says that `I`, `O`, `U`, `Q` and `F` should not be accepted in the CNPJ. It adds that the request was made to the federal revenue service and **still has to be confirmed** [@ntconjunta2025, item 4]. The revenue service's questions and answers speak of any of the 26 letters [@receitacnpj, question 1].

Both are official documents, and the second comes from whoever generates the number. Refusing those letters in your own records would turn a request into a rule. Accept all 26 and let the registry query decide.
:::

The bar code on the DANFE changed too. The old standard encodes pairs of digits and does not accept letters. The joint note suggests switching to another character set when a letter appears, which widens the figure [@ntconjunta2025, item 6]. The warehouse scanner joins the list of places to test, next to the database.

# quebre
## Plan B fell in the same flood
In May 2024, rain flooded Porto Alegre. The city houses the data centre that runs the Virtual SEFAZ of Rio Grande do Sul, SVRS, which several states use to authorise documents.

Two finance departments told the story, each from where it stood.

**Santa Catarina**, a user of SVRS, published on the 6th that the national reserve, SVC-AN, had been activated because of instability. The notice also said that the normal environment was still working, for those who had no trouble [@sefsc2024].

**Bahia** published on the 8th that emergency action had been taken, with some services moved to a cloud environment, and slowness already back to normal. It also explained that its NF-e is authorised by Bahia's own tax office, and that the dependence lay in other documents, such as the consumer receipt [@sefazba2024].

Three lessons, and the reading is ours.

**The reserve has to live somewhere else.** The rule splits the states between two reserves, so that one authorises for the other. Whoever uses SVRS day to day does not have SVRS as a reserve [@moc7, Annex III, item 2.1.3.1]. In 2024 Santa Catarina's reserve was the national one, and that is the one that opened. If both doors stood in the same building, the availability sum would be fiction. At 99.9% each and with independent failures, both are down together 0.0001% of the time. In the same flooded building, they fall together in 100% of the floods.

**One state has different doors for different documents.** A company in Bahia that asked "is SEFAZ down?" needed to answer with another question: for which model of invoice?

**The fixed address broke other people's plan.** Companies were told to check whether their network allowed only the network numbers of the old data centres. Those changed with the move to the cloud, while the name of the service stayed the same [@sefazba2024]. Much network protection is written by number. The rule that protects on normal days shuts the emergency exit on a bad one. Test the contingency with the network rule switched on, and not on a programmer's machine.

The notices come from the departments themselves. In this search we did not find an independent report with hours of stoppage or the number of invoices affected.

## The key to the drawer at five in the morning
Ipê-Roxo's technical rule was ready in May: three minutes without an answer, contingency. In August, Jandira waited 50 minutes again with the lorries loaded. The program offered the security paper. The paper was in a locked drawer, and the key was with Otávio, from the tax team, who arrives at eight.

Nobody had been careless. Otávio locked the drawer after July. That month, dispatch used contingency 22 times. He checked them one by one: in 19, other companies in the state were issuing normally. It was the warehouse network. Each use cost him an afternoon of transmitting, querying, cancelling and explaining.

::: exemplo What each person defends, in their own words
**Jandira:** "I have one hour, and yoghurt does not wait for a meeting. If I ring at five and he does not pick up, I am the one who decides, and then it is my fault."

**Otávio:** "I sign the answer to the tax office. Contingency is for technical trouble. If it becomes a hurry button, one day they will ask me why we had 22 problems in a month."

**Celina, from operations, who manages both:** "I only heard about the drawer when the customer rang."
:::

The numbers are invented. The tension is not. The rule said **when** to enter contingency and was silent on **who** may decide. A padlock filled the silence.

What does research help us see? Koppel and colleagues studied bar-code checking of medicines in five hospitals. The abstract reports 15 types of workaround and 31 types of cause [@koppel2008]. The people working around the check were not a careless group: the work environment produced the workaround. A hospital is not a warehouse, and we read only the abstract. It serves to raise a suspicion: 19 improper uses in a month say more about the warehouse network than about Jandira. The issuers' manual points the same way, as we saw.

Celina had three reasonable ways out.

She could leave the decision **with Otávio alone**, on call at five. That protects the rule and wakes a person 22 times a month to say yes almost every time. She could leave it **with Jandira alone**. That protects the window and drops on her a tax responsibility she neither asked for nor was prepared to carry. Or she could write the condition beforehand and **separate deciding from checking**. She chose the third.

::: exemplo The card on the dispatch wall
**May open contingency without ringing anybody:** whoever runs the shift, if the invoice has gone three minutes without an answer **and** the service status query, made over the mobile network, has also failed or reported a stop.

**Must ring the tax team:** if the phone shows the service as normal. In that case the problem is ours, and the first attempt is to issue over the phone.

**Recorded on its own:** time, number without an answer, new number, result of the test, name of whoever decided.

**By nine:** Otávio checks each case. Wrong use in good faith becomes a repair to the network or to the card, not a warning.

**Every month:** Celina receives how many times, for which cause, and what was repaired.
:::

The choice has a price. Otávio lost his prior veto and will clean up wrong uses that a phone call would have avoided. Jandira gained autonomy, and also a record with her name on it. Celina took on the most expensive part, the warehouse network, and can no longer say that she did not know.

Notice what makes the card work: the test over a **second path**. Without it, the rule would ask Jandira to guess whose failure it is. With it, an argument about trust becomes a question answered in 20 seconds. Technical design settles part of the quarrel. The other part, who answers for what, is settled only in writing. A conversation like this has a script in [aula:dizernao], and the doubt nobody wants to own appears in [aula:falhaparcial].

**One step up.** A director would look at the budget. The warehouse network appeared three times on the request list and lost to projects with a visible return. Its cost was hidden in Otávio's afternoons and in the knot in Jandira's stomach. As long as the board demands delivery from one and blames the other for the fines, with nobody answering for the common cause, the two will fight over a key. The number missing from the dashboard is "contingencies from an internal cause". It belongs to whoever can pay for the repair.

## When contingency becomes normal
The option "always issue in contingency" was turned down in the lesson's decision. It is worth seeing why it tempts. It works: no lorry waits, and the rejection shows up only at night.

The trouble is what gets lost in the shift. A rejection before departure costs a correction. After departure, the invoice must keep its number and series, and cannot change whatever sets the tax, the buyer or the dates [@sinief0705, clause 11, § 8]. The mistake is now stuck to delivered goods. And if the recipient cannot confirm the authorisation after the 168 hours, it is the recipient who must notify the tax office [@sinief0705, clause 11, § 10]. The company has passed its doubt on to the customer.

One signal works as an alarm: the share of invoices in contingency over the months. If it rises without a public outage, plan B is hiding a defect in plan A.

## The certificate expires on an ordinary day
The fourth rejection of that day in 2018 was 291, for the validity date of the signing certificate: 487 thousand refusals, over 22.5 thousand keys [@boas2018, annex]. It is the most predictable failure on the list. The expiry date is written inside the certificate itself, and the manual recommends a warning one month ahead [@boas2018, item 8].

Why does it show up so often? The technical advice already exists. What is usually missing is an owner. The certificate was bought by the accountants, installed by IT and is in a director's name. The warning goes to the e-mail address of somebody who has left the company.

Notice too that **none of the four doors helps completely**. The reserve and the advance notice ask for a signature. The security paper lets the lorry leave, but the invoice will still have to be signed and transmitted within the deadline. An expired certificate turns a five-minute problem into a race against 168 hours. Put the date on the same dashboard as the contingencies, with two people warned, and rehearse the replacement.

## The stored file is not the PDF
A silent mistake shows up months later. The company keeps the image of the DANFE and throws the file away. The rule asks for the digital file, in the issuer's keeping, for the period set by law, available when the tax office asks. The recipient must also check validity and authorisation [@sinief0705, clause 10]. Keep the authorisation answer with it: without that, the file proves the intention to issue, and not the authorised issue. That last sentence is advice from this lesson.

# agora
## Exercises, from recognition to design
::: exercicio 1. Which situation is this?
Classify each and say the next action: (a) the ERP received rejection 539, and the screen shows "error 539, try again"; (b) invoice 210 was authorised with the right address and the wrong price, and the lorry is still in the yard two hours later; (c) invoice 211 was printed on security paper yesterday at 05:20, and the service came back at 07:00.
:::
::: solucao
(a) The invoice already exists with another key. Trying again produces the same refusal and counts towards the block for improper consumption. The action is to find the key of the existing invoice, in the message or in the local record, and query it. Change the text on the screen as well.

(b) It is a valid invoice with a mistake in the amount. The correction letter does not reach the price. Within 24 hours and before the goods move, the usual path is to request cancellation and issue another. Whoever answers for tax confirms it.

(c) The rule says to transmit **immediately** once the problem ends, with a ceiling of 168 hours counted from issue. The ceiling is 05:20 on the seventh day after, and the duty began at 07:00. Whoever schedules it for the sixth day is reading the ceiling as if it were the rule.
:::

::: exercicio 2. The right waiting limit
A flower wholesaler loses 40 a minute when stopped. Entering contingency costs 600, because a supplier charges per event. (a) Which limit protects from the worst case? (b) How much does it pay in the worst case, and how much would someone who guessed right pay? (c) History shows that, of 50 outages, 46 lasted up to 4 minutes and the others more than two hours. Does the limit change?
:::
::: solucao
(a) $b = 600/40 = 15$ minutes.

(b) If the service returns right after 15 minutes, it has paid $15 \times 40 + 600 = 1{,}200$. Someone who guessed right would pay 600.

(c) It does, if the history can be trusted. Compare a limit of 4 with one of 15 minutes. In the 46 short outages both pay only the wait, the same amount. In the 4 long ones, the first pays $160 + 600 = 760$ and the second 1,200. The limit of 4 wins on this history. The threat is the sample: 50 past outages do not promise that the next one will look the same, and the limit of 15 is the protection of someone who does not trust them.
:::

::: exercicio 3. The proof for swapped neighbours
Show that swapping two neighbouring characters of a CNPJ changes the check sum, unless their values differ by a multiple of 11. Use the weights 2, 3, ..., 9, 2, 3, ...
:::
::: solucao
Let $x$ and $y$ be the values, with weights $p$ and $q$. The sum goes from $p x + q y$ to $p y + q x$. The difference is $(p - q)(x - y)$. Neighbouring weights differ by 1 or, at the return from 9 to 2, by 7. Neither is a multiple of 11. Since 11 is prime, the sum stays the same, modulo 11, only if 11 divides $x - y$.

One caveat remains: the sum changes, and even so the digit may stay the same when the remainders are 0 and 1.
:::

::: exercicio 4. Write the plan per state
Ipê-Roxo has opened branches in Minas Gerais, São Paulo and Paraná. Write a table of data, without code, that lets the program know, on any date, which door to try and what to do with a number that was not authorised.
:::
::: solucao
One row per state, rule and period: `state`, `rule`, `value`, `valid from`, `valid to`, `source`, `read on`, `confirmed by`. Examples, with what this lesson read on 30 December 2026:

| state | rule | value | valid from |
|---|---|---|---|
| MG | reserve | SVC-AN | check the act |
| SP | reserve | SVC-AN | check the act |
| PR | reserve | SVC-RS | check the act |
| PR | accepts EPEC | no | 01/10/2026 |
| SP | accepts voiding | no | 01/11/2026 |

The manual that shares out the reserves dates from 2020 and quotes an act of 2012 [@moc7, Annex III, item 2.1.3.1]. That is why the date is left open: somebody needs to check whether the split still holds. An answer without a column for the source and for who confirmed it loses half its value.
:::

::: exercicio 5. Answer Otávio out loud
You are the architect. Otávio says: "You people programmed a button that makes me work and exposes me." Answer in up to one minute, without promising what you do not control.
:::
::: solucao
A possible answer: "You are right about two things. The button went out without saying who decides, and the clean-up landed entirely on you. Of the 22 cases, 19 were our own network, and that is mine to repair, with a date I will bring on Thursday. Until then, I propose the test over the phone before the button, and the record ready by nine. What do you need to see in that record to answer the tax office calmly?"

Score from 0 to 5, one point per item: it recognises what is true in the complaint; it separates the fact, 19 out of 22, from the judgement; it takes on what is yours, with a date; it does not promise zero wrong uses; it ends with a question that Otávio can answer better than you.
:::

## A qualifying case: the morning of the two invoices
Cerâmica Pau-Ferro, fictional, is in Minas Gerais. At 05:02 the ERP sends invoice 880, for 48 thousand reais. No answer. At 05:06, with the SVC active, it sends 881 for the same sale. Authorised. The lorry leaves at 05:20 with the DANFE of 881.

At 05:31 the normal service returns. The program queries 880: "not on file". At 05:32 it requests voiding. The answer is a rejection, and the text says the number has already been used. At 05:40 somebody queries again: 880 is **authorised, at 05:31:50**.

At 09:00 three proposals are on the table. The tax team wants to cancel 880. IT wants to "fix the database" and mark 880 as voided. The sales team suggests using 880 for the next sale to the same customer, for the same amount.

Write the decision: what happened, what to do today, what to change in the design and what you do not know.

::: solucao
**What happened.** The request for 880 was in transit. The query at 05:31 told the truth of that instant. The invoice was authorised seconds later, and the voiding request lost the race.

**Today.** Invoice 880 is authorised and did not travel with any goods. The manual says to cancel the invoice that did not cover the transport, and the rule gives 24 hours from authorisation. The ordinary deadline ends at 05:31:50 the next day. Cancel today, with the 05:31 query, the 05:40 query and invoice 881 on file.

**What to refuse.** Marking in the database something other than what the tax office registers creates a divergence that will surface only in the bookkeeping. Using 880 for another sale describes an operation with a date, a time and perhaps items that are not its own. It is the gravest of the three proposals, and deserves a clear no, explained without accusing whoever made it.

**The design.** After "not on file", wait an interval and query again before closing the number. Treat the rejection of the voiding request as **a clue that the invoice exists**, and query at once. Raise an alarm at 12 hours for an invoice that is covered by another and still authorised.

**What is not known.** How long a request may stay in transit. Without that limit, no wait is a guarantee: it only reduces the risk. In São Paulo, Bahia and Acre, without voiding, the second query stops being extra care and becomes the only automatic defence. The case is fictional. The exact rejection text and the procedure must be confirmed.

**Criteria, out of 10.** Timeline with the race explained: 3. Right deadline, counted from authorisation: 2. Reasoned refusal of both proposals: 2. Design change that treats the rejection as information: 2. Stated doubt: 1. Whoever writes "SEFAZ made a mistake" loses the first three.
:::

## A research project that fits in one term
**Question.** What share of a company's contingencies has an internal cause?

**Data.** The company's own issuing record for six months: time of sending, time of answer, reason for contingency. And the status of the service, queried every few minutes over a second network path, respecting the minimum interval the manual asks for.

**Method.** For each contingency, check whether the second path was also failing within a five-minute window. Two assessors classify the doubtful cases without seeing the shift or the name of the issuer. Report the proportion with a confidence interval.

**Threats.** The second path may have a failure of its own. One company does not represent the others. And measuring changes behaviour: if the team learns that "internal cause" turns into blame, it will record things differently. Agree beforehand that the data will not be used to assess people.

# lembrar
## Why the tax office wanted to stand in the middle of the sale
A system that stops lorries at five in the morning needs a good reason. Research shows that there is one, and that the size of the effect depends on the place.

**Peru.** Bellon and colleagues used the staged arrival of the electronic invoice, with tax data on more than 53 thousand companies. Reported sales, purchases and tax rose more than 5% in the first year, with the effect concentrated in small companies and in sectors with lower compliance. The money collected did not rise with them: accumulated credits offset part of it. And more companies left the market after the announcement, which may be flight from scrutiny or a cost of adapting they could not pay [@bellon2022].

**São Paulo.** Naritomi studied the programme that rewards people who ask for the receipt. Revenue reported by retailers grew at least 21% over four years, compared with wholesalers [@naritomi2019, p. 3033]. The mechanism there is the consumer as a witness, and not authorisation before departure.

**Ceará.** Two dissertations looked at the NF-e in its first years. Barbosa compared sectors that were and were not obliged, and found higher revenue in the former. She warns that other variables were missing and that the policy explains only part of the rise [@barbosa2011, p. 55-56]. Sousa described the change from inside the finance department: inspection came to look more at the present, at a distance, with electronic checking in place of manual [@sousa2010, p. 115-117].

**Brazilian states.** Conceição associated adoption with an average rise of 9.05% in ICMS revenue, with data from 2008 to 2016, according to the abstract [@conceicao2019].

None of these studies measures your warehouse. They measure reporting and revenue. The cost of waiting, of storing paper and of cleaning up numbers was left out of the sum, and it is what this lesson deals with. Bellon and colleagues help us not to be naive on either side: the electronic invoice made issuing cheaper and, at the same time, some companies did not survive it.

## What is firm and what is a choice
| Statement | Where it comes from |
|---|---|
| Authorisation does not confirm the tax | rule, read on 30/12/2026 |
| Two authorities that do not talk can authorise two invoices | our proof, and acknowledgement in the manual |
| Duplicate rejection led one day of NFC-e | official example from 2018, one day, no method |
| Waiting until it costs as much as leaving limits the loss to twice the ideal | our proof, constant cost |
| Save before transmitting | our recommendation, resting on rules 204 and 539 |
| Three minutes at Ipê-Roxo | a choice, with invented numbers |

Of the 17 works in this lesson, 2 were read only in abstract, and the others in full or in the parts indicated. Contingency rules, rejection codes and dates **age quickly**. The technical note on the new taxes alone had at least three versions in December 2026, in the list we consulted. Before you program, open the portal, write down the version and ask for confirmation from whoever answers for tax. This lesson is not tax advice.

## Open questions
**The lost tombstone.** What do the states without voiding recommend for a request that may arrive late? We found no written answer. A formal request for clarification, with the Cerâmica Pau-Ferro scenario, would be a good start.

**How much does silence cost?** The studies measure what the tax office gains. Nobody we read measured minutes stopped per invoice, by size of company. An issuing record from several companies, with voluntary participation, would be a beginning. The threat is selection: whoever agrees to take part tends to be whoever already measures.

**Does the end of the receipt reduce double invoices?** The change planned for April 2027 creates a before and an after. Comparing the rate of rejections 204 and 539 in the two periods is feasible for a state, which has the data. The difficulty will be separating that effect from the changes of the tax reform, in the same year.

## What would make this lesson change its advice
If the reserve came to consult home before authorising, the new number would no longer be needed. If the status query said "not on file **and will not be accepted**", the second wait would end. And if a study showed that most stoppages come from the public service, and not from the company, the dispatch card would lose its first question.

## Four sentences to take away
- To authorise is to occupy a place in the sequence, not to receive a compliment.
- The new number does not avoid the second invoice: it lets you know which one to cancel.
- Save before you send, and repeat what you saved.
- The rule says when to change doors; somebody still has to say who holds the key.
