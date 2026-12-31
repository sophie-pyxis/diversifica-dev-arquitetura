# ideia
## The attachment point is a contract in which the supplier chose the question
The first pass showed a marked place, a list of data and an answer. That is already a contract, only too short to work with. When something goes wrong, the argument is always about what nobody wrote down.

::: definicao Extension point, in five clauses
An **extension point** is an agreement between a routine and code it does not know, in five parts: (1) the **moment** at which the routine asks; (2) the **list** it hands over, with position, type and meaning; (3) the **answer** it accepts and what it does with each value; (4) what it does **if nobody answers**; (5) what it does **if the answer fails**. (This wording is the lesson's own.)
:::

TOTVS's public material for people who write entry points asks for the first three in writing: the moment it fires, the position and type of each item in `PARAMIXB`, and the effect of the return [@totvspe; @totvspelista]. The fourth is settled by design: the routine asks through `ExistBlock` and, if there is no function with that name in the compiled repository, carries on alone [@totvspe]. The fifth is left to you, and the Watch it run part shows that it is the most expensive of the five.

The idea of a contract between two routines comes from Bertrand Meyer: each side expects a benefit and accepts an obligation, and no demand may stay hidden from the other [@meyer1992, p. 41-42]. Clauses four and five are the ones that usually stay hidden. The new detail here is who calls whom. With a library, you call other people's code. At an extension point, other people's code calls yours, at the moment it chose, with the data it chose. You do not control the question. The architecture of that style, with a core and plugged-in parts, is in [aula:microkernel]; what matters here is the connection of a single part.

## What Protheus calls extension is three things
The word "customisation" covers paths with different prices.

| Path | Who decides the moment | What breaks on upgrade |
|---|---|---|
| Entry point | The standard routine | If the point goes, or changes its list or its place |
| REST service in TLPP | Whoever calls from outside | If the routine it calls inside changes |
| Altered copy of the routine | You | Everything the supplier changed in the original |

Lars Brehm, Armin Heinzl and Lynne Markus argued in 2001 that ERP packages do not fit the division between "off the shelf" and "custom built". There is a range of tailoring between configuring and modifying the code, with consequences for the risk of the implementation and the difficulty of upgrading [@brehm2001]. Ben Light studied two cases in which modifying brought real gains, with the warning to weigh the effect on future maintenance [@light2001]. The choice between the paths, with the sums over the years, is the lesson [aula:nucleo]. This one starts after it: you have decided to use the attachment point and the service. What has to be right for that decision to be worth it?

## Where the documentation confirms, and where it changes the subject
TLPP publishes an endpoint with an annotation on the function, such as `@Post`, and hands the function an `oRest` object to read the request and build the response [@totvsrest]. The server's documentation makes a distinction that avoids a common mistake: the status code written in the annotation is for documentation only, and the code the client receives depends on what the program sets in `oRest` [@totvsrestavisos]. The published contract and the behaviour are **two things**, and nothing keeps them equal except a test.

# imagine
## The guest is right about the mark and hides what happens when she faints
**Where it is right.** The text of the play does not change from town to town. The guest only needs to know her own page. If she does not come, the show goes on.

**Where it misleads.** On stage, the audience notices when the guest says the wrong line. At an entry point, an answer of the wrong type may be ignored in silence, as TOTVS itself warns [@totvspeproblemas]. The play continues, and nobody in the theatre knows that the line did not count.

**What it hides.** There is a third situation between coming and not coming: the guest walks on, starts to speak and is taken ill. Does the cast carry on as if she had said yes? To everything? The printed page does not say. The company finds out the answer on the night it happens, unless somebody agreed it beforehand.

# preveja
## Intuition checks the rule and forgets the road to it
Faced with the program from the first pass, people who get it wrong tend to look for the defect in the comparison with 5000. That is where the business rule is, and it is the part somebody read with care. The real failures live around it: the type that came back, the position that changed, the function that was not compiled in that environment.

TOTVS's troubleshooting page is a good list of what goes wrong in practice, and no item in it is "the rule was wrong". The ones it gives: the function does not fire, because the name has an extra prefix or is not in the compiled repository; the list arrives empty, because not every point hands over data; an error inside the extension rises and brings the whole standard operation down; a return of the wrong type is ignored; it works in one environment and not in another, because of version or module; a window opened in the middle of a write locks or crashes [@totvspeproblemas].

Keep that list in mind for the next ticket. Before reading the rule, answer: did it **run**? One log line at the start of the function, with the version and the number of items received, separates half of the cases in a minute.

## Predict who gets the blame
The program below puts a watcher between the routine and the extension. It checks the list on the way in and the type on the way out. Before running it, say which of the four calls it accuses and which of the two parties it blames.

```python rodar
def call(hook, paramixb, expects=(str, float), returns=bool):
    types = tuple(type(x) for x in paramixb)
    if types != expects:
        return "blame the routine: the list changed"
    answer = hook(paramixb)
    if type(answer) is not returns:
        return "blame the extension: return type"
    return "go on" if answer else "refuse"


def limit(p):
    return p[1] <= 5000


def text(p):
    return "no" if p[1] > 5000 else "yes"


print("as agreed       ", call(limit, ["000001", 9000.0]))
print("returned text   ", call(text, ["000001", 9000.0]))
print("swapped order   ", call(limit, [9000.0, "000001"]))
print("sent a discount ", call(limit, ["000001", 10.0]))
```

The fourth line is the one nobody predicts. The routine sent the discount in place of the amount. Both are numbers. The watcher finds nothing wrong, the rule compares 10 with 5000 and approves. **Checking types catches a text swapped for a number, and not a number swapped for another.** For that one, only a test case with known values will do, and it has to go through the real routine.

# rodar
## Whoever builds the "I don't know" answer decides the company's policy
What happens when the rule cannot answer? Say the limit depends on a credit service, and the service has gone down. The program tries the two possible choices with a small order and a large one.

```python rodar
credit_is_up = True


def limit(paramixb):
    if not credit_is_up:
        raise ConnectionError("credit service is down")
    return paramixb[1] <= 5000


def consult(hook, paramixb, on_failure):
    try:
        return hook(paramixb)
    except Exception as error:
        print("   logged:", error)
        return on_failure


for up in (True, False):
    credit_is_up = up
    for policy, default in (("open", True), ("closed", False)):
        r = [consult(limit, ["000001", v], default) for v in (800, 9000)]
        print(f"up={up} fails {policy}:", *r)
```

With the service up, the two choices are identical. No test run on a normal day tells them apart. With the service down, the policy that fails **open** approves the order for 9000, and the one that fails **closed** refuses the one for 800.

```svg alt="With the service up, 800 is stored and 9000 refused; when it is down, failing open stores both and failing closed refuses both" legenda="Read one row at a time. The dashed box is each policy's error: open approves the large order, closed turns the small one away."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><g font-size="16" fill="#a9b7c6" text-anchor="middle"><text x="212" y="28">order 800</text><text x="328" y="28">order 9000</text></g><text x="14" y="73" font-size="15" fill="#e6edf3">service up</text><rect x="158" y="42" width="108" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="212" y="73" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">stores</text><rect x="274" y="42" width="108" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="328" y="73" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">refuses</text><text x="14" y="135" font-size="15" fill="#e6edf3">down, fails open</text><rect x="158" y="104" width="108" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="212" y="135" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">stores</text><rect x="274" y="104" width="108" height="50" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 4"/><text x="328" y="135" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">stores</text><text x="14" y="197" font-size="15" fill="#e6edf3">down, fails closed</text><rect x="158" y="166" width="108" height="50" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 4"/><text x="212" y="197" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">refuses</text><rect x="274" y="166" width="108" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="328" y="197" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">refuses</text></svg>
```

TOTVS's public template for an entry point chooses to open. The return variable starts as true, the function returns true if the list does not arrive as expected, and the error handling logs the failure and returns true again [@totvspemodelo]. The guidance calls this a fail-safe default and explains what it means by that: not blocking the standard routine [@totvspe].

In security, the same expression means the opposite. Jerome Saltzer and Michael Schroeder wrote in 1975 that the safe default is **not to give** access, and they gave the practical reason: a defect in a mechanism that grants permission tends to fail by refusing, which is soon noticed; a defect in a mechanism that refuses tends to fail by allowing, which may go unnoticed in normal use [@saltzer1975, section I.A.3].

Both pieces of guidance are right about different questions. A point that adds a button to the screen should fail open: stopping invoicing because of a button is absurd. A point that **authorises** spending is a permission mechanism, and opening in silence erases the control. The mistake lies in copying the template without reading the fifth clause. The TLPP excerpt drawn in the first pass does this: `lOk` starts as `.T.`, and, without the list, the order for 9000 goes through. For a credit limit, change the starting point.

And there is an inconsistency worth noticing inside the product itself. In the function that validates the user of the REST server, any return that is not true is treated as a refusal, and the documentation explains that this is a protection against defects [@totvsauth]. Same language, same kind of error, opposite decision. Whoever made the two chose according to the risk of each place. Do the same.

::: teorema When opening pays
During an outage, let $q$ be the fraction of orders the rule would have refused, $L$ the average loss from approving one of them and $B$ the average loss from turning away an order that would have been accepted. With no other option, failing open costs less than failing closed when
$$ \frac{q}{1-q} < \frac{B}{L} $$
:::
::: demonstracao
Per order, opening costs $qL$ on average, because only the orders the rule would refuse cause a loss. Closing costs $(1-q)B$, because only the good ones are missed. The condition $qL < (1-q)B$ divided by $(1-q)L$, which is positive, gives the result. $\square$
:::

With invented numbers: 2% of orders go over the limit, each one brings an average loss of £900, and turning away a good order costs £60 in rework and lost customers. Opening costs $0.02 \times 900 = 18$ per order. Closing costs $0.98 \times 60 = 58.80$. Opening pays. If the average loss is £5,000, opening costs 100, and closing pays. The sum belongs to whoever answers for credit. The programmer's part is to take the question to them before the day of the outage.

The way out that almost always beats both is in neither of them. A boolean only knows how to say yes and no. The service around it knows how to say **not yet**: keep the order as pending, or answer 503, which means a temporary inability and may carry a header with the suggested time to try again [@rfc9110, section 15.6.4]. If the type of the point has no room for "I don't know", the doubt has to be settled before the routine, and not inside it.

## The extension lives inside somebody else's write
Some points run **in the middle of a transaction**, before or after the write. TOTVS's guidance forbids opening a window there, because it locks or crashes [@totvspeproblemas]. The reason is general: a transaction holds database rows, and whoever holds makes others wait. A network call inside the point has the same effect, with no window in sight.

::: teorema The ceiling for those who share a row
If every write needs the same row, such as that of a counter or of a product's balance, and holds it for $S$ seconds, the system cannot exceed $1/S$ writes per second.
:::
::: demonstracao
The intervals during which the row is held do not overlap, because only one transaction has it at a time. In a period of $T$ seconds there is room for at most $T/S$ whole intervals, plus two incomplete ones at the ends. Dividing by $T$ and letting $T$ grow, the rate cannot exceed $1/S$. $\square$
:::

At 20 thousandths of a second per write, the ceiling is 50 per second. A credit query that takes 300 thousandths, made inside the point, changes $S$ to 0.32 and the ceiling to 3.1. The rule looks quick to whoever tests it alone. The price shows up in the queue at the counter, on a busy day.

The second effect is not about time. What the extension does **outside the database** does not go back.

```python rodar
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE orders (number, amount)")
db.execute("CREATE TABLE notices (number)")
sent = []


def store(number, amount, hook):
    db.execute("BEGIN")
    db.execute("INSERT INTO orders VALUES (?, ?)", (number, amount))
    hook(number)
    if amount > 5000:
        db.execute("ROLLBACK")
    else:
        db.execute("COMMIT")


def sends_at_once(number):
    sent.append(number)


def notes_in_same_transaction(number):
    db.execute("INSERT INTO notices VALUES (?)", (number,))


for hook in (sends_at_once, notes_in_same_transaction):
    db.execute("DELETE FROM orders")
    store("000123", 800, hook)
    store("000124", 9000, hook)

listing = "SELECT number FROM {} ORDER BY number"
print("orders: ", db.execute(listing.format("orders")).fetchall())
print("sent:   ", sent)
print("noted:  ", db.execute(listing.format("notices")).fetchall())
```

Order 000124 was undone, and its notice had already gone out. A shop received confirmation of an order that does not exist. The version that notes the notice in a table, in the same transaction, vanishes along with the order. Another process reads the table later and sends. That is the pattern in the lesson [aula:outbox]. The short rule to keep here: **inside the point, talk only to the transaction's own database.**

# linhas
## Blaming the right party saves the week
The watcher in the Predict part uses an idea with a name. Robert Findler and Matthias Felleisen start from the simple case: if the argument is outside the agreement, the blame falls on the caller; if the result is outside, the blame falls on the function [@findler2002, technical report, p. 1]. Their work is the hard case, in which a **function** is passed as an argument and the defect only shows much later, far from the place where the contract was made.

That is your situation. You hand Protheus a function. The routine calls it months later, on a screen you did not open. When the limit "doesn't work", three people have an explanation: the TLPP programmer thinks the upgrade changed the list, the supplier thinks the customisation is wrong, and the consultancy thinks nobody tested. The watcher answers with one log line: which list arrived, which answer left, who broke the agreement.

Put this in the function itself, in every extension that decides something. There are three checks: the list exists and has the expected length; each position used has the expected type; the return is of the agreed type. TOTVS's template already brings the first [@totvspemodelo]. And log the **version** of your extension, because the question "which code was running on Tuesday?" will come.

::: limite What a watcher cannot see
It does not know whether position 2 is an amount or a discount when both are numbers. It gives no protection for the extension that was never called, because silence leaves no record. And the watcher itself runs inside the extension: if the environment is wrong, so is the watcher.
:::

True isolation would be something else. Michael Swift, Brian Bershad and Henry Levy built a layer that isolates extensions of the Linux kernel. In 2000 tests with injected faults, it recovered the system from 99% of the faults that used to crash it [@swift2003]. An entry point has no such layer: TOTVS warns that an unhandled error inside it can abort the whole operation [@totvspeproblemas]. The error handling you write is the only wall.

## Response codes say whose turn it is to act
The first pass separated 400, "fix what you sent", from 422, "what you sent is right and the rule refused". The HTTP standard gives the grounds: 422 fits when the server understands the format, the syntax is correct, and it still cannot process the instructions [@rfc9110, section 15.5.21].

| Situation | Code | Who acts, and how |
|---|---|---|
| A field is missing | 400 | Whoever programmed the shop fixes it |
| No credential, or no right | 401, 403 | Whoever administers access |
| Method the address does not accept | 405 | Whoever programmed the shop; the response **must** list the accepted ones in `Allow` |
| The rule refused | 422 | A person: salesperson or customer |
| The rule could not answer | 503 | Nobody yet; the shop tries again |
| Defect in the service | 500 | The ERP team |

The 405 row mends a gap in the first pass: the standard obliges the server to send the `Allow` header with the accepted methods [@rfc9110, section 15.5.6], and the solution to the challenge returns only the code and the message.

Now compare this with what gets published. TOTVS's open contract for entering a sales order, `OrdersPublic`, declares two responses for `POST`: 200 and 500 [@ttalkpedidos]. Whoever integrates by reading only the contract does not know how to tell "the customer went over the limit" from "the server broke". And look at the product field: it points to **Datasul**, and not to Protheus. The first pass told you to look for a ready-made API before writing your own. The search only ends when you confirm **which product** the contract was written for and whether it is installed in your environment.

The body of the error is also something to agree on. TOTVS's model has a code, a message for the person and a field described as a more detailed technical message [@ttalktipos]. The IETF's model has a title, a detail and a type, and recommends that the detail help the caller correct the problem, rather than carry debugging information [@rfc9457, section 3.1.4]. Either will serve. The care lies in the content. The public examples of a TLPP service return the internal error description to the client [@totvsrestmodelo], while the checklist in the same material asks for no sensitive data in the message [@totvsrest]. The server's documentation shows the better road: a trace code for the client and the real error in the internal log [@totvserro]. Follow that one.

## Repeating without duplicating means keeping the question next to the answer
The first pass ended with a debt: protection against the same order sent twice. Why is it needed? The shop sends, the ERP writes, and the connection drops before the response. The shop does not know whether it was written. The standard says that a client should not automatically repeat a method that is not idempotent, unless it has some way to know that repeating is safe [@rfc9110, section 9.2.2]. `POST` is not. It falls to the contract to make the repeat safe.

The usual solution is a key chosen by the sender. An IETF draft standardises the `Idempotency-Key` header; on 30 December 2026 it is at version 09, still in progress. It suggests 422 when the key comes back with other content and 409 when the first attempt is still being processed [@idempotencia2026, p. 6-7].

```python rodar
import hashlib
import json
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE requests (key TEXT PRIMARY KEY, mark, number)")
orders = []


def create(key, body):
    text = json.dumps(body, sort_keys=True)
    mark = hashlib.sha256(text.encode()).hexdigest()
    with db:
        old = db.execute(
            "SELECT mark, number FROM requests WHERE key = ?",
            (key,),
        ).fetchone()
        if old and old[0] != mark:
            return 422, "key used with another body"
        if old:
            return 201, old[1]
        number = f"{len(orders) + 1:06}"
        orders.append(body)
        db.execute(
            "INSERT INTO requests VALUES (?, ?, ?)",
            (key, mark, number),
        )
    return 201, number


print(create("a1", {"customer": "000001", "amount": 800}))
print(create("a1", {"amount": 800, "customer": "000001"}))
print(create("a1", {"customer": "000001", "amount": 900}))
print(create("b2", {"customer": "000001", "amount": 800}))
print("orders stored:", len(orders))
```

Three details hold the result up. The key is stored **in the same transaction** that writes the order: if it came afterwards, a crash between the two would create the second order. The mark of the content is computed with the fields in a fixed order, and so the second call, with the fields swapped, is recognised as equal. And the third call fails loudly: answering 201 with the old order would make the shop believe it had sold 900.

The program serves one call at a time, so 409 does not appear. In a service with several simultaneous calls, the table's unique key is what stops both from getting through, as [aula:corrida] shows. The last call shows the limit of the idea: another key with the same content is **another order**. The customer who wants two identical boxes has that right. Deciding what counts as a repeat belongs to the business, and the key only carries the decision. The lesson [aula:umpedido] follows one order through every control.

## A published contract changes in one direction
Once the shop is using the service, which changes are safe? The answer depends on the side.

```python rodar
BEFORE = {
    "asks": {"customer": "required", "amount": "required"},
    "returns": {"number", "status"},
}
AFTER = {
    "asks": {
        "customer": "required",
        "amount": "required",
        "channel": "required",
        "note": "optional",
    },
    "returns": {"number", "current_status"},
}


def compare(before, after):
    for field, kind in after["asks"].items():
        if field not in before["asks"]:
            breaks = kind == "required"
            yield field, f"new in request, {kind}", breaks
    for field in sorted(before["returns"] - after["returns"]):
        yield field, "gone from response", True
    for field in sorted(after["returns"] - before["returns"]):
        yield field, "new in response", False


for field, what, breaks in compare(BEFORE, AFTER):
    print(f"{field:<15} {what:<25} {'BREAKS' if breaks else 'ok'}")
```

The asymmetry has a reason. In the **request**, the shop is the one sending: demanding one more field refuses every old shop. In the **response**, the ERP is the one sending: removing a field breaks whoever read it, and adding one does no harm, if the shop ignores what it does not know. Asking for less and returning more is safe; asking for more and returning less breaks. The lesson [aula:versaoapi] develops this, and [aula:expandir] shows how to cross the change with both versions running.

```svg alt="In the request, asking for less is safe and asking for more breaks; in the response, returning more is safe and returning less breaks" legenda="Follow the arrow. Whoever receives decides what is safe: the service receives the request, the shop receives the response."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="16" width="86" height="230" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="55" y="137" font-size="17" font-weight="700" fill="#e6edf3" text-anchor="middle">Shop</text><rect x="302" y="16" width="86" height="230" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="345" y="137" font-size="17" font-weight="700" fill="#e6edf3" text-anchor="middle">Service</text><path d="M100 48H288" stroke="#94a3b8" stroke-width="2.5"/><path d="M300 48l-12-6v12z" fill="#94a3b8"/><path d="M300 160H112" stroke="#94a3b8" stroke-width="2.5"/><path d="M100 160l12-6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M100 48H288"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 160H112"/></circle><g text-anchor="middle"><text x="200" y="36" font-size="16" font-weight="700" fill="#e6edf3">request</text><text x="200" y="78" font-size="16" fill="#34d399">ask for less: safe</text><text x="200" y="104" font-size="16" fill="#fb8b8b">ask for more: breaks</text><text x="200" y="148" font-size="16" font-weight="700" fill="#e6edf3">response</text><text x="200" y="190" font-size="16" fill="#34d399">return more: safe</text><text x="200" y="216" font-size="16" fill="#fb8b8b">return less: breaks</text></g></svg>
```

The program sees only the form. Alexander Lercher and colleagues interviewed 17 people from 11 companies about the evolution of APIs between services. All of them considered that deleting or renaming breaks. Only 5 mentioned changes of **behaviour**, such as changing a date's time zone, among those that break [@lercher2024, arXiv version, p. 7]. In our service, lowering the limit from 5000 to 3000 does not change a comma of the contract and refuses orders that went through yesterday.

::: experimento What 17 public versions of a contract show
TOTVS publishes on GitHub the schemas of its standard order message. This is the message exchanged between products, and not this lesson's REST service. On 30 December 2026 we compared the 17 versions available there, from 2.000 to 4.009 [@ttalkorder], each with the one before it, counting the fields that come in and go out.

| Step | How many | What happened |
|---|---|---|
| Within the same major version | 14 | 12 only added fields |
| 3.002 to 3.003 | one of them | `Status` stopped being text and became an object |
| 3.003 to 3.004 | another | the structure was reorganised, and 63 paths moved |
| From 2.000 to 3.000 | 1 | one path went out and 12 came in |
| From 3.007 to 4.000 | 1 | 74 paths went out and 68 came in |

The discipline exists: almost every minor version only adds, and the great break got a new number. And the discipline fails, in 2 out of 14. In 4.003, the comparison also flags two new fields that are born marked as mandatory for Protheus, which may break whoever sends. **Limits:** this is a count by a program of the lesson's over the published files, without knowing which versions were installed at customers, or whether anybody suffered from the changes.
:::

Jerin Yasmin, Yuan Tian and Jinqiu Yang measured the general picture. Among 251 versions of REST APIs that broke the previous one, 87.3% had given no notice in the earlier version about anything to be discontinued [@yasmin2020, p. 2, 5]. The optimistic reader of contracts assumes there will be a warning. Test like someone who will not get one.

## Five tests that cross the upgrade
The extension survives the new version when somebody checks that the attachment point is still the same. TOTVS distributes a test engine for TLPP and AdvPL, PROBAT, with functions that call a REST address and return header, body and code for comparison [@totvsprobat]. Confirm whether your environment has it: the documentation says from which version it comes in the package. The tool matters less than the list.

| Test | What it proves | The defect only it catches |
|---|---|---|
| Order at the limit and one pound above, through the real routine | The rule is connected | The function was not compiled in this environment |
| Known customer and amount checked in the log | The positions in the list mean the same | A discount in place of the amount |
| Rule that fails on purpose | The fifth clause is the agreed one | Silent approval during an outage |
| Same key sent twice | Repeating is safe | Duplicate order |
| Response compared with the published contract | Contract and behaviour match | A field renamed only in the code |

The first is the most forgotten and the most valuable. A test that calls your function directly passes even when the standard routine never calls it. Write it from the outside in.

# quebre
## The supplier's example skips the routine this lesson tells you to use
TOTVS's public template for a customer `POST` locks the table, fills in the fields and writes straight to it [@totvsrestmodelo]. It is a good example of **how** TLPP writes a service. As a model for integration, it contradicts the first pass's advice, which is to call the standard routine. The text in the same repository recommends writing through a work area for common operations and warns that a direct SQL command goes around the dictionary's validations and triggers [@totvsquery]. In those pages we did not find a statement that filling in the fields in TLPP runs the validations of the customer **screen**. Ask the supplier, for each table, which automatic routine is supported, and treat the example as an example.

The repository says this of itself: it was made for artificial intelligence assistants, it does not guarantee the final quality of the code and it asks for human curation [@totvsrepo]. An assistant that has read this template will write services that write straight to the table, with a good appearance and green tests. The review needs to ask what no test generated along with the code asks: **through which door did this order enter the ERP?**

## The password in the address
The REST server's documentation shows two authentication schemes. In the second, called OAuth2, the person asks for a token by sending user name and password in **the URL itself**, by `GET` [@totvsauth]. Two problems, and neither is peculiar to TLPP.

The first is the kind of grant. The 2012 standard provided for the direct exchange of user name and password for a token [@rfc6749, section 4.3]. The security recommendation published in 2025 says it **must not be used**: it exposes the person's credential to the client program, increases the places from which the password can leak and does not fit two-step authentication [@rfc9700, section 2.4]. The second is the place. Addresses stay in the logs of servers and intermediaries and in histories, which the body of a request does not usually do. That last sentence is the lesson's.

What do you do with a product that offers this? First check what your version has: the page presents itself as supporting documentation, and the official reference is what counts. If that is the scheme, put an intermediary in front, with the recommended flow, and leave the ERP's server reachable only through it. Use one technical account per system, with rights only to what the service does. The difference between identifying and authorising is in [aula:oauth].

## What direct alteration charges, measured in a Brazilian ERP
The option refused in the first pass was to copy and alter the routine. There is a rare portrait of what that becomes. In 2015, in a master's dissertation at the Federal University of Sergipe, Lidiany Santos catalogued the changes the university's team had made to **one module** of its integrated academic management system: 311 variations, of 24 types [@santos2015, p. 109-110].

The details are worth more than the total. A single request, allowing outside lecturers to use the module, required changes at 87 points in the code [@santos2015, p. 107]. The changes were marked with a tag in a comment, so that they could be found again on upgrade. Some came without the task number, and one had the tag misspelt, which made it invisible to the search [@santos2015, p. 105-107].

Santos took 310 of the 311 changes out of the original code and rewrote them as extensions, with a technique that intercepts calls. Then she upgraded the module. Six errors appeared. Four were corrected; one required a design conflict to be settled, and the other came from two classes that had **ceased to exist** in the new version [@santos2015, p. 112-113]. The extension became cheaper to reapply and went on depending on what the supplier decided to delete. Of the eleven people in the team who answered the questionnaire, nine had no experience with the technique [@santos2015, p. 118]. It is a single case, in one module, and the author says it does not generalise.

Fernando Luizão, in a dissertation at the State University of Londrina, started from the same discomfort in a web ERP: the team copied the original and altered it, and the versions multiplied. He separated the customisations into modules with a precedence rule and reported fewer versions and customer code isolated from the original, at the cost of learning the new structure [@luizao2011, p. 104]. Both works point to the same place as the entry point. And they show the bill it does not remove: somebody has to **know** the attachment point.

## "Let this one through, they're an old customer"
The message reaches Ivo at 6.40 pm on a Friday. Ivo is the only person at Rede Aurora, the fictional chain, who programs in TLPP.

*"Ivo, the usual restaurant's order is stuck. It's £12,000, the party is tomorrow. The new limit is yours, isn't it? Put in an exception for them, please. On Monday we'll look at it properly. Dalva."*

Dalva is the sales director. She is asking for nothing absurd. The customer has been with them for nine years and has never paid late. The £5,000 rule was written with new customers of the online shop in mind, and nobody told her team it would apply to everyone. If the cake does not go out, she is the one who will ring the restaurant.

Ivo knows how to do it. It is one line, an `If` on the customer's code, compiled in five minutes. He also knows three things Dalva has no way of knowing. The line will stay there after Monday. Nobody but him will know it exists. And if this customer's next order is for £60,000, it will approve that too.

The person who answers for credit is Marta. Her telephone is off: it is her son's birthday.

**What is at stake is not the exception.** Healthy companies make exceptions every week. What is at stake is that the rule ended up in a place where only one person can read it, and so that person became, without wanting to, the credit authority. Mark Bovens and Stavros Zouridis described the public version of this. When systems replace the staff at the counter, discretion does not disappear: it passes to those who analyse and design the system, and the question arises of who controls **that** decision [@bovens2002]. They write about large state agencies, and the bridge to a bakery is the lesson's. The movement is the same.

### Three answers Ivo can defend
**Write the line and tell people on Monday.** The party happens. Dalva remembers who helped. The price comes in instalments: the rule stops applying to anyone who has Ivo's number, and Marta finds out about the exception from the auditors. If Ivo leaves, nobody knows how many such lines there are.

**Refuse and point to the rule.** It is within his remit, and it protects the control. He also hands Dalva the proof that "IT gets in the way of sales", in a situation in which the sale was good. Next time she does not ask: she tells the shop to split the order into three of £4,000. Marie-Claude Boudreau and Daniel Robey followed an ERP in a large government agency and saw this: people first avoided the system and then went on to work around its limitations in ways nobody had planned [@boudreau2005].

**Open the exception in a visible place, with the name of whoever decided.** It is the best of the three and costs the most that evening. Dalva writes that she takes responsibility for the order, with an amount and a deadline. Ivo stores a record with a cap, an end date, an owner and a reason. Marta gets the notice and can undo it. It only works if the exceptions table exists before that Friday, and if somebody has said that a sales director **may** take responsibility for £12,000. If she may not, the right answer is to look for Marta's deputy, and the lack of a deputy is the true finding of the evening.

```python rodar
from datetime import date

EXCEPTIONS = [
    {
        "customer": "000777",
        "cap": 20000,
        "until": date(2027, 1, 31),
        "owner": "sales director",
        "reason": "summer campaign",
    },
]


def limit(customer, amount, today):
    for e in EXCEPTIONS:
        if e["customer"] == customer and today <= e["until"]:
            return amount <= e["cap"], f"exception by {e['owner']}"
    return amount <= 5000, "general rule"


for today in (date(2027, 1, 15), date(2027, 2, 1)):
    print(today, limit("000777", 12000, today))
print(date(2027, 1, 15), limit("000001", 12000, date(2027, 1, 15)))
```

Compare it with the hidden `If`. The £12,000 order goes through today, one for £60,000 would not, and in February the general rule returns without anybody having to remember. The program that reads the table does not change from one exception to the next, so opening one requires no compiling and does not depend on Ivo. The register of exceptions with an expiry date is in [aula:alcada].

::: exercicio Answer Dalva
You are Ivo, it is 6.45 pm, the exceptions table does not exist, and Marta is not answering. Write the reply to Dalva, in up to eight lines, and the message to Marta, in up to four.
:::
::: solucao
**To Dalva:** "Dalva, I've seen the order and I understand the hurry. I'm able to let it through, but I can't take the decision: the limit is Marta's, and she isn't answering. I've rung Renata, the finance director and her manager, and I'm waiting until 7.30. If she approves, I'll release this order only, for £12,000, and undo the release on Monday. Please send me the amount in writing and that you support it, so she can decide quickly. If nobody can authorise it tonight, I'll tell you at 7.30, so that you can arrange with the restaurant to deliver a part within the limit."

**To Marta:** "Marta, a £12,000 order from the restaurant was held by the new limit. Renata took the decision, and her message is attached. The release covers this order only and I'll remove it on Monday at 9 am. The rule didn't foresee old customers: can we look at that together this week?"

**Marking, from 0 to 5.** One point per item: recognises that the request is reasonable; separates being able from being entitled to decide; looks for whoever decides instead of stopping at the refusal; limits the release to one order, with a time to undo it; leaves a record for whoever was not there. Take two points off if the answer proposes splitting the order into parts to **slip under** the limit. The solution's partial delivery is different: whatever is above the limit goes on waiting for the decision.
:::

The dependence on Ivo also has a number. Guilherme Avelino and colleagues estimated how many people would have to leave for a project to be in serious trouble. Among 133 popular GitHub projects, 65% depended on one or two [@avelino2016, p. 1]. These are open projects, and not ERP extensions. It serves to take the shame out of the conversation: depending on one person is common, and it is still a risk that somebody has to accept by name.

**One step up.** Whoever is in charge may read the scene as a problem of Dalva's discipline or Ivo's firmness. Notice what the board did not do. It approved a credit rule without hearing those who sell, did not name who decides in Marta's absence, and let a process of the whole company depend on one programmer's telephone on a Friday evening. All three can be settled in a one-hour meeting, and none of them is code.

# agora
## Exercises, from the counter to the qualifying exam
::: exercicio Whose turn is it?
Give the response code and who acts, in each case. (a) The amount came as the text "eight hundred". (b) The customer is blocked for non-payment. (c) The ERP's database is under maintenance until 6 am. (d) The shop sent `DELETE /orders`. (e) The same key arrived again with another customer.
:::
::: solucao
(a) 400: what was sent is malformed, and whoever programmed the shop fixes it. (b) 422: the order is right and a rule refused it; a person acts, given a reason in words they understand. (c) 503, with the suggested time for a new attempt: nobody needs to change anything. (d) 405, with `Allow: POST`. A 404 would say the address does not exist, and it does. (e) 422, following the IETF draft: the key was reused with other content. Many people answer 409, which the draft keeps for a first attempt still in progress.
:::

::: exercicio The five clauses of a point
Write the contract of the fictional point `ZZVALPED`, from the first pass, with the five clauses. Say which of them the first pass left open.
:::
::: solucao
**Moment:** before the order is written, inside or outside the transaction (the first pass does not say, and it changes everything). **List:** position 1, customer code, text; position 2, total amount in pounds, number. It remains to be said whether the amount includes delivery and discount. **Answer:** true stores, false refuses; another type is a defect and goes to the log. **Nobody answered:** it stores. **The answer failed:** this was open. For a credit limit, the recommendation is not to store, to log, and to return "try again" to the caller. Whoever wrote only "returns true or false" described one clause out of five.
:::

::: exercicio Open or closed
A rule checks whether the delivery address is complete. In 10% of orders it is not. A delivery with an incomplete address costs £35 on average. Turning away a good order costs £8. During an outage of the address service, does it pay to fail open or closed? From which value of $q$ does the answer change?
:::
::: solucao
Opening costs $0.10 \times 35 = 3.50$ per order. Closing costs $0.90 \times 8 = 7.20$. Opening pays. The answer changes when $35q = 8(1-q)$, that is, $q = 8/43$, about 18.6%. The sum considers only average money. If the incomplete address were for a medicine, the loss would not fit in an average, and neither would the decision.
:::

::: exercicio The contract that changed without changing
The service starts rounding the amount down before comparing it with the limit. The published schema is the same. Does the change break anybody? Which test would find it?
:::
::: solucao
It breaks the agreement on behaviour: 5000.90 used to be refused and is now accepted. No comparison of schemas finds this. A boundary test with 5000, 5000.01 and 5000.99 does, written by whoever **uses** the service and run against the new version before it goes live. Notice that the test in the first pass's repair uses 5000 and 5001: with rounding down, it goes on passing. That is a good reason to choose cases by the unit of the data, pence, and not by the round number.
:::

::: exercicio Qualifying level: prove that repeating is safe
Consider the program that stores key, mark and number in the same transaction as the order. (a) Prove that, with calls one at a time and crashes at any moment, each key produces at most one order. (b) Show where the proof fails if the key is stored in a later transaction. (c) The team deletes keys older than 24 hours. Which assumption about the shop has become necessary?
:::
::: solucao
(a) Claim: at every moment with no open transaction, there is an order for key $k$ if, and only if, there is a row for $k$ in the table of keys. At the start neither exists. A transaction that reaches its end stores both; one that falls before the end stores neither, because the transaction is indivisible. So the claim is preserved. A second order with key $k$ would only be created if the query did not find the row for $k$ while an order already existed, which the claim forbids. $\square$

(b) Between the two transactions there is a moment with an order and no key. A crash there breaks the claim, and the next repeat creates the second order. Storing the key **before** does not solve it either: the crash leaves a key with no order, and the repeat returns success for an order that does not exist.

(c) The shop cannot repeat after 24 hours. That has to be in the contract, because a queue stopped over the weekend breaks the assumption without anybody noticing. One more defence is to keep the key in the order itself as well, with a unique index, for as long as the order exists.

**Marking, from 0 to 10.** Four points for (a), two of them for stating what is preserved; three for (b), one for seeing that the reverse order also fails; three for (c), two for turning the assumption into a clause of the contract.
:::

## A research outline that fits in three weeks
**Question.** In a base of ERP extensions, how many say what they do when they fail? **Data.** Your company's entry points, with permission, or public examples in TLPP. **Method.** Two people classify each one, without talking: opens, closes, brings the operation down, or impossible to tell. Measure the agreement before discussing. Then mark whether the point only adds something or authorises something. **Hypothesis.** Most of those that authorise also open, because the copied template opens. **Threats.** A public example is not production code; an error log may exist outside the function. **What would sink the hypothesis.** Similar proportions of "closes" in the two groups would already be a surprise; more "closes" among those that authorise would show that somebody thought about it.

# lembrar
## What is firm, what was measured and what is the lesson's reading
**Proved here.** When opening costs less than closing, in a model of average costs. The ceiling on writes for those who compete for one row. The safety of repeating, with calls one at a time.

**Standard.** The meaning of 405, 422 and 503 and the definition of an idempotent method. The end of the password grant is a security recommendation published in 2025. The idempotency key header is still a draft, and expires on 25 May 2027 if it does not move forward.

**Documented by TOTVS, read on 30 December 2026.** How the routine finds the function, what goes in `PARAMIXB`, the annotations, the authentication and the message schemas. These are public pages on GitHub and on the support site. TDN, the official reference, refuses automated reading and was not opened for this lesson. **Names of points, positions in lists and automatic routines are to be confirmed there, for your version.**

**Measured by others.** The scattering of changes in one module of a Brazilian university ERP, the missing notices in REST APIs and the dependence on one or two people in open projects. None of these studies looked at Protheus.

**The lesson's reading.** The public examples open when they ought to ask, when the point authorises something. It is a judgement on examples, and not on the product or on what companies have in production.

## Open questions
::: aberto Can the contract state the behaviour, and not only the form?
The tools compare fields. Lercher and colleagues show that few teams treat a change of behaviour as a break and propose automating the analysis of impact [@lercher2024, arXiv version, p. 1, 7]. **How to investigate:** ask those who use a service to write three examples of input and response they rely on, run them on every version for six months and count the breaks the schema did not flag. **Threat:** people who write examples tend to write the ones that already work.
:::

::: aberto Who should isolate the extension?
Operating systems showed that a good part of extension failures can be contained, at a cost. In an ERP, the extension shares the transaction on purpose, because it needs to write along with it. Isolating it would protect the routine and break that guarantee. In this search we did not find a study that measures this trade-off in ERPs. **What would change the conclusion:** a measurement of how many stoppages of standard routines were born in extensions.
:::

## For Monday
1. List the entry points that **authorise** something. For each one, find out what it returns when it fails.
2. Look for customer codes, user codes and amounts written inside the extensions. Each one is an exception with no owner.
3. In the test environment, switch off the service a rule depends on and place an order. Write down what happened, and show it to whoever answers for the rule.
4. Open your service's contract and see whether it declares the rule's errors, and not only 200 and 500.
5. Ask who, apart from the usual person, could compile a correction tomorrow.

The order that comes in through this service has to match the right customer, in [aula:mestreerp]. If each document created from outside costs a licence, the sum is in [aula:licencaindireta].
