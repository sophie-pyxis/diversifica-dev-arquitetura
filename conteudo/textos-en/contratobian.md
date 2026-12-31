# ideia
## "Compliant" is a relation, and two of its three terms are missing
The first pass replaced the word "compliant" with five items: release, operations, test, deadline and consequence. It is worth understanding why the word alone cannot be checked, because the same defect turns up in every clause that quotes a standard.

"Pedro is taller" is neither true nor false. Taller than whom is missing. "The product is compliant" is the same. Jan Tretmans, in one of the founding texts of formal conformance testing, defines the thing like this: conformance is a **relation** between a model of what was built and a specification. Before testing, you have to define the relation, or no useful test can be created [@tretmans1996, p. 53].

::: definicao Alignment, in this lesson
A claim of alignment has three terms: the **product**, with its version; the **specification**, with its release; and the **rule of comparison**, which says what has to match and how it is checked. Without all three, the sentence can be neither kept nor broken.
:::

North's salesperson gave the first term and a piece of the second. The rule of comparison was left to each person's imagination: for him, three equal names; for Lígia, a lookup that touches nothing.

## The standard could bring the rule, and BIAN does not
Whoever writes a standard can put the rule of comparison inside it. W3C, which looks after the web's standards, demands this of its own specifications: a **conformance clause**, which says what may conform and how [@w3cqa2005, section 2.1.1]. The document also recommends offering the ready-made sentence for anyone claiming conformance, with version, kind of product and date, because claims will appear anyway, purchase contracts included [@w3cqa2005, section 2.1.2].

We looked for something like this in BIAN. In the 2020 guide, the word "conform" appears as an intention: two providers that follow the standard ought to be replaceable without great upheaval [@bianguia, p. 56 and 75]. In the pages we read we did not find a list of what must be met before the word can be used. Nor did we in the notes for release 14.0 [@bian14]. There is a product certification, run by a working group of the association [@biancert]. Its rules were not on an open page we could read.

The conclusion is practical. **If the standard does not bring the rule of comparison, the contract has to.** The buyer writes the conformance clause that was missing.

## Four words the salesperson swaps without telling you
| Word | What it claims | What it does not claim |
|---|---|---|
| **Aligned** | Someone compared the product with the standard and made a map | That the map is complete or right |
| **Conforming** | The product meets a list of requirements, by a stated criterion | That it works with your system |
| **Interoperable** | It exchanged messages with **these** other products and it worked | That it meets the standard, or works with others |
| **Certified** | Someone authorised examined one version, on one date, with one scope | That today's version would pass |

The third row surprises people. Two authors connected with ETSI, the European telecommunications standards institute, warn in both directions: a conforming component does not always talk to the others, and systems that talk to each other may not conform. The two tests complete each other. The conformance one is thorough and narrow; the interoperability one is wide and less thorough [@etsi2008, p. 19 and 20].

```svg alt="Two overlapping circles: meeting the standard and talking to your system. There are products only in one, only in the other and in both" legenda="On the left, a conforming product that does not talk to you. On the right, one that talks today and does not follow the standard. The middle needs both tests."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><circle cx="146" cy="142" r="100" fill="#6aaeff" fill-opacity=".16" stroke="#6aaeff" stroke-width="2.5"/><circle cx="254" cy="142" r="100" fill="#34d399" fill-opacity=".16" stroke="#34d399" stroke-width="2.5"/><text x="110" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">meets the standard</text><text x="292" y="28" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">talks to you</text><text x="102" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">conforms,</text><text x="102" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">and jams on</text><text x="102" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">your system</text><text x="200" y="132" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">both</text><text x="200" y="152" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">tests</text><text x="200" y="172" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">passed</text><text x="300" y="132" font-size="15" text-anchor="middle" fill="#e6edf3">works, and</text><text x="300" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">leaves the</text><text x="300" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">standard</text><text x="200" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">Two circles, two different tests.</text></svg>
```

In a contract, choose the word by the question you have. "Will we be able to change supplier?" asks for conformance. "Will it talk to our current account in March?" asks for interoperability. They are two clauses, with two tests.

## "BIAN 14.0" still does not say which file
The second term of the relation is the specification. The first pass asked for the release, and that solves half of it. In release 14.0, the public repository carries **two** families of REST files for the same domains. One uses BIAN's object model. The other is extended with ISO 20022 and annotated for DDD [@bianrepo]. We compared the two by program, on 30 December 2026.

| What we compared | Object model family | Family extended with ISO 20022 |
|---|---|---|
| Domains | 258 | 258 |
| Operations, all added up | 4,580 | the same 4,580 |
| `PaymentOrderInitiation`: data structures | 137 | 52 |
| `PaymentOrderInitiation`: structures with the same name in both | 35 | 35 |
| `PaymentOrderInitiation`: properties declared | 522 | 317 |

The addresses match in all 258. The content of the messages does not. One supplier can deliver the first family, another the second, and both write "BIAN 14.0 compliant" without lying. The products cannot exchange a payment request with each other.

The release, then, goes into the contract in three parts: the number, the **family** and the identifier of the file in the repository, which does not change once published.

## How different two conforming products can be
W3C has a name for the space that is left: **variability**, how much implementations that meet the same specification may differ from each other. It lists seven origins. Three explain almost everything that turns up in a purchase involving BIAN: the **part covered** (one offers three operations, another seven), the **choices left open** and the **extensions**. The most important warning is about the mixture: the effects multiply [@w3cvar2005, section 2].

The multiplication fits in one sum. Suppose the standard leaves open five choices for an operation, with two options each: point or comma in the amount, date with or without a time zone, resend everything or only what changed, 200 or 201 on creating, an error with its own code or a general one. That is $2^5 = 32$ products, all conforming. Two suppliers choosing by the toss of a coin match on everything with a chance of 1 in 32, about 3%.

The real number of choices is larger, and nobody chooses by tossing a coin: the sector has customs. The sum is there to show the direction. **Each choice the contract fixes cuts the space in half.** Fixing all five leaves one. That is the work of this lesson, seen from afar.

The idea is older than APIs. Conformance tests grew up with telecommunication and network protocols, where devices from different makers had to talk from the first day. That is where the implementer's form, the test laboratory and the separation between conformance and interoperability took root [@tretmans1996, p. 49 and 50; @etsi2008, p. 19]. Whoever buys banking software is arriving at a problem others have already studied.

## What belongs to the neighbouring lessons
Asking for proposals and comparing scores is in [aula:rfp]. Checking the company and reading a certificate, in [aula:duedil]. What happens when the contract is silent, and the clauses on exit, data, audit and price rises, in [aula:clausulas]. Rehearsing the exit is in [aula:saida]. What a BIAN operation lacks before it can run was counted in [aula:bianapi]. Measuring lock-in is in [aula:lockin]. Checking conformance **inside** the house, during construction, is in [aula:faseg]. One thing stays here: turning "it follows the standard" into something that two people who disagree can check. Nothing in this lesson is legal advice.

# imagine
## The fitting room gets the gesture right and hides who chose the carpet
The shoe with a 6 on the box teaches the essential: the number is a promise, and walking to the door is the proof. It is also right to ask **each** person for the proof, and not only one.

The image hides three things. **The shoe does not know it is being tried on.** A supplier does, and can prepare the product for that walk. **The shop's carpet is soft.** So is the test environment. **Who chose the walk?** If the seller of one pair suggested the route, the other seller will complain, and perhaps with reason. All three become sections of this lesson.

And there is a fourth. With a shoe, "it fits" is judged by whoever wears it. In a contract, the user is customer service, the buyer is another area, the signature belongs to a third, and the supplier argues with a fourth. That is why the proof has to be in writing.

# preveja
## "The file is official, so following it is safe"
It is the most natural prediction, and one concrete case knocks it down. We opened the 258 files of the family extended with ISO 20022, in 14.0, and looked at what each operation declares for **success**, code 200. In 1,160 of the 4,580 operations, the success response points to the **bad request** structure, the same one as error 400. They are all POST or PUT operations, spread over 237 of the 242 domains that have operations [@bianrepo].

Creating a payment request is one of them. A supplier that generates code straight from that file will return, when everything goes well, a message shaped like an error. And it will **conform to the file**. The bank's system, which expects the details of the request, will receive a code, a status and a text.

In the other family of the same release, we counted zero cases. In release 13.0, we opened three files of the extended family, and the defect was already there; in three from 12.0, it was not. It looks like a slip in the tool that generates the files, and that explanation is a guess of ours. If you use the family, check whether it has been corrected and tell the association.

The lesson is not about BIAN. Every published standard has errors. The clause "as per the file" buys the errors along with it. The sentence that avoids this appears further on.

## "It has a certificate, so it is settled"
A company that went through BIAN certification told what it found. SunTec, which sells pricing and billing systems to banks, mapped more than 70 domains and obtained conformance with release 11.0 and then with 12.0. In the account published by the association itself, it lists four obstacles. The fourth matters here: the certification tested the **rigid shape** of the request and the response, and not whether the two sides meant the same thing. The text records that BIAN acknowledged the problem and that a solution was under discussion [@suntec2026, p. 3].

This is rare and valuable: the one who earned the seal explains what it does not look at. Nor is the defect exclusive. Ed-Fi, which keeps standards for school data in the United States, writes on its own site that its certification is a technical verification and does not guarantee full consistency of meaning, because linking one field to another is an act of interpretation. Its example is excellent: was a pupil who misses the first lesson present? Each school answers in its own way, and the test can only see that a value was sent [@edfi].

## "It passed the three tests, so it works"
Passing three tests proves that it passed three tests. Suppose the defect appears in 2 out of every 100 requests, drawn at random. The chance of its appearing at least once in $n$ requests is $1-(1-p)^n$.

| The defect appears in | 20 requests | 50 requests | 150 requests |
|---|---|---|---|
| 10% of cases | 88% | 99.5% | almost 100% |
| 2% of cases | 33% | 64% | 95% |
| 0.5% of cases | 10% | 22% | 53% |

With 20 requests, a 2% defect escapes two times out of three. The sum assumes cases drawn at random and independent. The rule for zero failures in a sample is in [aula:saida].

Now take away the assumption of the draw. If the supplier **knows** the 50 requests beforehand, the chance of catching a product prepared for them is zero. Write down a guess: does this really happen, in serious products, with public money? The answer is in "Break it on purpose".

# rodar
## Three sieves, and only the last catches the one that memorised
The first pass compared North and South. A third fictional supplier comes in, East. It uses the BIAN names and received the test script two weeks ahead: create a request for 100, change it to 120, look it up three times.

The program passes the three suppliers through three sieves: the names, the published script and 50 drawn cases. It is a small imitation, in memory, with no network or database.

```python rodar
import random


class South:
    """Names of its own, right behaviour."""

    names = {"new-request", "adjust", "look-up"}

    def __init__(self):
        self.amount, self.state = 0, "empty"

    def create(self, amount):
        self.amount, self.state = amount, "created"

    def change(self, amount):
        self.amount = amount

    def look_up(self):
        return self.amount, self.state


class North(South):
    """BIAN names; looking up touches the state."""

    names = {"Initiate", "Update", "Retrieve"}

    def look_up(self):
        before = self.amount, self.state
        self.state = "seen"
        return before


class East(South):
    """Memorised the values in the published script."""

    names = {"Initiate", "Update", "Retrieve"}

    def change(self, amount):
        if amount == 120:
            self.amount = amount


def trial(supplier, first, second):
    p = supplier()
    p.create(first)
    p.change(second)
    seen = {p.look_up() for _ in range(3)}
    return seen == {(second, "created")}


def drawn(supplier, n=50):
    dice = random.Random(2026)
    cases = [dice.sample(range(1, 5000), 2) for _ in range(n)]
    return sum(trial(supplier, a, b) for a, b in cases)


wanted = {"Initiate", "Update", "Retrieve"}
print("supplier    names  script 100->120   drawn cases")
for f in (North, South, East):
    names = "yes" if f.names == wanted else "no"
    script = "passes" if trial(f, 100, 120) else "fails"
    print(f"{f.__name__:<11} {names:<6} {script:<17}", end=" ")
    print(f"{drawn(f)} of 50")
```

Read it by column. The sieve of names fails the only one that works. The published script catches North and lets East through. The drawn cases catch both. East is no monster: someone fixed what the test pointed at, with the deadline pressing, and stopped when it turned green.

Notice the shape of the drawn test. It holds no ready answers. It states a **property**: after a change, three lookups return the new amount and the state does not move. A property holds for any amount, and that is why it can be published whole without giving away the answers. The supplier knows exactly what will be demanded, and does not know with which numbers.

```svg alt="Table of three suppliers and three sieves. North passes only on names. South fails on names and passes the script and the draw. East passes names and script and fails the draw" legenda="Read one column at a time. A tick means it passed; a cross, that it failed. Compare South and East in the second and the third."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="160" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">names</text><text x="250" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">script</text><text x="340" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">draw</text><rect x="10" y="44" width="380" height="46" rx="9" fill="#17202c"/><text x="24" y="72" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">North</text><circle cx="160" cy="66" r="14" fill="#34d399"/><path d="M154 66l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="250" cy="66" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M245 61l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><circle cx="340" cy="66" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M335 61l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><rect x="10" y="102" width="380" height="46" rx="9" fill="#17202c"/><text x="24" y="130" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">South</text><circle cx="160" cy="124" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M155 119l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><circle cx="250" cy="124" r="14" fill="#34d399"/><path d="M244 124l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="340" cy="124" r="14" fill="#34d399"/><path d="M334 124l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><rect x="10" y="160" width="380" height="46" rx="9" fill="#17202c"/><text x="24" y="188" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">East</text><circle cx="160" cy="182" r="14" fill="#34d399"/><path d="M154 182l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="250" cy="182" r="14" fill="#34d399"/><path d="M244 182l5 6 8-12" fill="none" stroke="#0f1419" stroke-width="3"/><circle cx="340" cy="182" r="13" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M335 177l10 10m0-10l-10 10" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="232" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Only the draw tells South from East.</text></svg>
```

::: limite What the imitation does not show
The draw finds defects that appear with many amounts. An error that happens only on the last day of the month, or with two requests at once, stays hidden. For those, write the case on purpose: the turn of the day, the name with an accent, the amount of zero, the two clicks in a row. The draw and the hand-picked case complete each other.
:::

## A ladder of proofs, from paper to the bad day
Not every operation deserves the most expensive proof. Jacarandá built a ladder. The days are invented estimates, for three operations.

| Rung | What you ask for | What it proves | What it lets through | Effort |
|---|---|---|---|---|
| 1 | A declaration filled in: release, family, operations, extensions, gaps | That someone looked | A wrong declaration | 1 day of reading |
| 2 | The supplier's file compared with the standard's, by program | Names, paths and shapes | Behaviour | 1 day |
| 3 | Properties with drawn cases, in a test environment | Behaviour in ordinary cases | Load, failure, simultaneous use | 4 days |
| 4 | A real exchange with **your** system | Interoperability with you | Other partners | 5 days |
| 5 | Provoked failure: connection cut, request repeated, service down | The bad day | What nobody imagined | 5 days |

The choice of rung follows the damage. Looking up a table of bank holidays stops at 2. Creating a payment climbs to 5. The ladder also organises the conversation with a small supplier: it can start at 3 and have a date for 5.

## A buyer's strength shrinks with each signature
The ladder says what to ask for. When is still missing. At each stage, the buyer knows more and can do less.

| Moment | What you can still ask for without a quarrel | If you leave it for later |
|---|---|---|
| Invitation to the companies | The declaration, with the row of gaps | Each answers in its own format, and nothing can be compared |
| Two finalists | Properties, the draw and the real exchange with your system | Only the winner agrees to test, and now without a competitor |
| Before signing | Precedence, owner of the table, change of release, exit | It becomes an amendment, with a price |
| First delivery | Fixes with a deadline, payment tied to acceptance | All that is left is to complain |

The reason lies in the position of the parties, and not in their character. Before the signature, a "yes" wins the client. Afterwards, it is a cost. Jacarandá asked for the declaration in the invitation itself, and two companies dropped out on the spot. Edgar was not pleased. Lígia pointed out that both would have dropped out anyway, only in August.

## The day of the draw, minute by minute
The theorem in the next part asks for the values to come out after delivery. This is a small ritual, and a ritual badly agreed turns into a quarrel. Jacarandá did it like this with South.

| Moment | What happens | Why like this |
|---|---|---|
| Ten days before | The six properties go in writing to both suppliers, with the origin of each | Everyone knows what will be demanded |
| Three days before | Each one delivers its version, and the package identifier is noted | The product is fixed |
| 9 am | One person from each side joins the call; someone from outside engineering says a number | The number becomes the seed of the draw |
| 9.05 am | The program generates the 150 cases on everyone's screen | Nobody chose the values |
| 9.10 to 9.40 am | The batch runs; failures are recorded with request and response | The discussion will be about facts |
| 9.40 am | Whoever failed says whether they accept the failure or suspect the environment | The doubt is recorded on the spot |
| By the next day | One repeat, with the **same** seed | Separates a defect from an accident of the environment |

The seed is the detail that solves everything. With it, anyone can redo the same 150 cases at home. The test cannot be predicted before and can be repeated after.

One thing went wrong, and it is worth telling. The first time, 11 cases failed at South because the test environment had a limit of 100 requests a minute that nobody had noted. The slower repeat passed. The limit went into the declaration, and the question "does it exist in production?" gave the most useful conversation of the day.

## The supplier's declaration, filled in
W3C suggests that the standard offer a blank form, on which each implementation marks what it meets, what is optional and what it added. Filled in and linked to the tests, it becomes stronger [@w3cqa2005, section 2.1.2]. BIAN has a tool that compares APIs with its own and gives a score [@bianportal]. We did not test it, because the portal asks for registration. While your purchase does not depend on it, one page will do.

| Field | South, filled in |
|---|---|
| Product and version | Payment initiation 6.2, published on 3 March |
| Specification | BIAN 14.0, object model family, `PaymentOrderInitiation`, with the file's identifier |
| Operations covered | Initiate, Update and Retrieve for the whole record |
| Operations **not** covered | The two operations on the order; lookups of compliance and of confirmation |
| Names of its own | new-request, adjust, look-up; table attached |
| Extensions | Cancel a scheduled request, marked as "local to South" |
| Where we depart from the file | Creating returns 201, and not 200 |
| Known errors in the standard | Not applicable to this family |
| Who declares, and when | Name, position, 10 March |
| Tests linked | Properties 1 to 6, report attached |

The most important row is "not covered". A trained salesperson answers what was asked. The form asks about the gap.

## The same clause, a year later
Suppose the draft says "compliant with the most recent release of BIAN". It looks prudent. See what it buys, comparing the files of 13.0 with those of 14.0 [@bianrepo].

| Domain | Operations in 13.0 | Still the same in 14.0 |
|---|---|---|
| `PartyAuthentication` | 19 | 19 |
| `CurrentAccount` | 34 | 25 |
| `PaymentInitiation` | 7 | 0: the domain left, and `PaymentOrderInitiation` came in |

With "most recent release", on the day of publication the supplier fell short without touching a line, and the lender gained the right to demand a change that breaks its own systems. Nobody wanted that.

W3C gives advice that suits contracts: quote one precise version; if you want to follow future ones, say what happens when they change [@w3cqa2005, section 2.2.3]. As a clause: "Release 14.0 holds. When another comes out, the supplier delivers within 60 days the list of what changes. Adoption depends on agreement, with both running side by side for 12 months". The periods are an example.

# linhas
## The lookup clause, word by word
The first pass wrote a five-part clause for `Retrieve`. Now it crosses the desk of someone who will want to escape it. This is not cynicism: it is what the lawyer on the other side will do, politely, on the day of the problem.

**"Release: BIAN 14.0."** Which family? Write down the file and the identifier. And write what holds if the file has an error.

**"Operation: Retrieve, the lookup of the request."** The address may have another name in the product. The linking table settles it, provided the table is an **annex** to the contract, and not a document the supplier updates alone.

**"Look up 3 times and compare the state before and after."** Which state? Only the status field, or the date of last change too? An honest service may record "last looked up at" and fail because of it. Write down the fields compared: amount, status, execution date, history.

**"Fixed within 10 working days."** Counted from when? From the written notice, with the test record attached. In which environment? Fixing it in test is not fixing it in production.

**"While the test fails, the delivery is not accepted."** Who runs the test? Which version of it? And who decides whether the failure belongs to the environment? With no answer, each side runs its own test and each is right.

The curious thing is that this clause has a basis in the standard. The BIAN guide states that lookup and notification operations do not change the state of the record in any respect [@bianguia, p. 37]. It is one of its few sentences about **behaviour**. Quote the page in the contract. It takes the demand out of the field of "you made that up".

## Three wordings that look firm and are not
Before you approve a clause, try to meet it with bad will. If you can, rewrite it. Three common sentences do not survive this trial.

| The sentence | How someone meets it without delivering | A better form |
|---|---|---|
| "The supplier shall maintain compliance throughout the term" | Says that it does | "Runs the properties before each release and sends the report" |
| "The solution shall follow BIAN best practice" | Picks one practice and calls it the best | "Follows the attached declaration; whatever is outside it is a breach" |
| "Conformance tests shall be carried out" | Carries out one test, its own, and approves | "The buyer draws 150 cases per property, with the seed noted; none may fail" |

All three have the same defect: the verb describes an **intention**, and the judge of whether it was kept is the one who promised it. The better form replaces the intention with an event, with someone from outside watching. It comes out longer and much less elegant. A good lawyer can shorten it later. What must not vanish is the event.

The opposite care is needed too. "None may fail" in 150 cases, with an unstable environment, fails good people. That is why the ritual of the draw provides for a repeat with the same seed.

## What a test can prove, said with care
Tretmans's definition lets us say precisely what tests give. A set of tests is **sound** when it fails only what really does not conform. It is **exhaustive** when every product that does not conform is failed. The ideal would have both properties. In almost every practical case, the author warns, such a set would be infinite, and we are left with the sound ones: they detect a breach and do not guarantee conformance [@tretmans1996, p. 54].

With a little care you can see why, and draw a rule for contracts from it.

::: teorema A known script does not separate the conforming from the prepared
Take an operation that receives a value from a set $V$ and must return a right answer for each. Let $T$ be a finite script of values from $V$, with $V$ larger than $T$. If $T$ is known, there is a product that passes $T$ and does not meet the specification.
:::

::: demonstracao
Since $V$ is larger than $T$, there is a $v$ in $V$ outside $T$. Build the product that returns the right answer for every value in $T$ and a wrong answer for $v$. It passes $T$, because the script looks only at values in $T$. It does not meet the specification, because it is wrong on $v$.
:::

The proof accuses nobody. It says that the **result** "passed the script" is compatible with both stories, and that the paper alone does not tell them apart. What changes this is a draw made after delivery.

::: teorema The draw gives the test its strength back
If a product is wrong on a fraction $p$ of the values in $V$, and the buyer draws $n$ values at random, with replacement, after the product has been delivered, the chance of the product being failed is $1-(1-p)^n$, whatever the supplier knows about the method.
:::

::: demonstracao
The product is already fixed when the draw takes place, so the fraction $p$ does not depend on the values drawn. Each draw hits a good value with chance $1-p$. With replacement, the draws are independent, and all are good with chance $(1-p)^n$. Failing is the complement.
:::

The last phrase is the one that matters in negotiation: **the buyer can publish the whole method**. What is kept back is the values, until delivery. That is fairer than a secret test, which the supplier can neither prepare for nor contest.

## South's row, and the error that lives in the file
South uses names of its own and passed. With the discovery about the success responses, one more advantage of South's appeared: it departed from the file where the file is wrong, and **said so** in the declaration.

The program below is the embryo of an automatic review. It examines a small, invented specification, with the same kind of slip, and returns questions, and not a score.

```python rodar
spec = {
    "create": {"200": "Error", "400": "Error"},
    "change": {"200": "Request", "400": "Error"},
    "look up": {"200": "Request", "400": "Error"},
}
shapes = {
    "Request": {"fields": ["amount", "date"], "requires": []},
    "Error": {"fields": ["code", "text"], "requires": []},
}


def examine(spec, shapes):
    found = []
    for operation, responses in spec.items():
        for code, shape in responses.items():
            if code.startswith("2") and shape == "Error":
                found.append(f"{operation}: {code} returns Error")
    for name, shape in shapes.items():
        if shape["fields"] and not shape["requires"]:
            found.append(f"{name}: no mandatory field")
    return found


for item in examine(spec, shapes):
    print("ask the supplier ->", item)
```

Three questions out of a dozen lines of rules. The first finds the success shaped like an error. The others find shapes with no mandatory field, which allows an empty request. As the lesson on operations counted, the 14.0 files do not mark mandatory fields either: [aula:bianapi].

So the contract needs an **order of precedence**, and it fits on three lines:

1. The attached acceptance tests come first.
2. Then the declaration of departures, signed by both sides.
3. Last, the BIAN file, where the two above are silent.

```svg alt="Three boxes in order: acceptance tests, declared departures and BIAN file" legenda="If they clash, the higher box prevails. The standard's file speaks only where the two above are silent."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="75" y="14" width="250" height="54" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="37" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">1. Acceptance tests</text><text x="200" y="57" font-size="15" text-anchor="middle" fill="#a9b7c6">what we agreed to measure</text><path d="M200 68V81" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 90l-7 -12h14z" fill="#a9b7c6"/><rect x="45" y="90" width="310" height="54" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="200" y="113" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">2. Declared departures</text><text x="200" y="133" font-size="15" text-anchor="middle" fill="#a9b7c6">where we leave the file, and why</text><path d="M200 144V157" stroke="#a9b7c6" stroke-width="2.5"/><path d="M200 166l-7 -12h14z" fill="#a9b7c6"/><rect x="15" y="166" width="370" height="54" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="189" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">3. BIAN file</text><text x="200" y="209" font-size="15" text-anchor="middle" fill="#a9b7c6">release, family and identifier</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">The top one wins; the bottom one fills in.</text></svg>
```

That way, an error in the standard does not become an obligation. And a hidden departure becomes a breach, because the declaration had a place for it.

## Why write so much, if nobody foresees everything
There is a serious objection: a detailed contract is expensive, and life escapes it. Oliver Hart starts from there. Every contract leaves things out, and the question becomes who decides in the silence [@hart2017, p. 1732]. The theory is in [aula:clausulas]. Three results help you find the dose.

**Detail and trust go together.** Laura Poppo and Todd Zenger examined contracts for information services, against the common view that the two replace each other. They found the opposite: more customised contracts came with stronger relationships, and the combination went along with better performance [@poppo2002]. We read the abstract. It is an association, and not proof that one causes the other.

**The contract keeps what was learned.** Kyle Mayer and Nicholas Argyres followed 11 contracts between the same two computer companies, from 1989 to 1997. The clauses changed more because of what they learned working together than because of the value at stake. The learning was gradual and short in range [@mayer2004]. Here too we read the abstract. For us: the first version of the tests will be poor. Reserve in the contract the date for improving them.

**Costly proof has a purpose too.** Albert Choi and George Triantis show, with a model, that the parties may prefer a clause that is costly to verify to a cheap one. The cost filters out small complaints and leaves the serious threat standing [@choi2008]. It is theory, read in the abstract. The consequence is that not everything has to become an automatic test. The real exchange with your system costs five days, and the mere right to ask for it already changes the care taken on the other side.

## How far up to climb: a sum with five rows
The ladder of proofs costs days. It is worth climbing while the next rung avoids more than it costs. Suppose, with invented numbers, a 30% chance of a serious defect in the product, a cost of 600 thousand reais if it gets through, and a day's work at 4 thousand. The middle column is the chance that the defect has already been caught by that rung.

| Rung | Cost of the rung | Defect caught so far | Loss avoided by the rung |
|---|---|---|---|
| Declaration | 4 thousand | 10% | 18 thousand |
| File | 4 thousand | 25% | 27 thousand |
| Draw | 16 thousand | 65% | 72 thousand |
| Real exchange | 20 thousand | 80% | 27 thousand |
| Provoked failure | 20 thousand | 90% | 18 thousand |

The loss avoided is the chance of the defect, times the damage, times what the rung adds. For the draw: $0.30 \times 600 \times (0.65 - 0.25) = 72$. The first four pay for themselves. The fifth almost does: it avoids 18 and costs 20.

```svg alt="Five pairs of bars. Cost and loss avoided, in thousands of reais: declaration 4 and 18, file 4 and 27, draw 16 and 72, real exchange 20 and 27, provoked failure 20 and 18" legenda="In each pair, compare the top bar with the bottom one. Only in the last does the cost exceed the loss avoided. Invented numbers."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><rect x="12" y="12" width="14" height="14" fill="#facc15"/><text x="32" y="25" font-size="15" text-anchor="start" fill="#facc15">cost</text><rect x="150" y="12" width="14" height="14" fill="#34d399"/><text x="170" y="25" font-size="15" text-anchor="start" fill="#34d399">loss avoided</text><text x="12" y="56" font-size="15" text-anchor="start" fill="#e6edf3">Declaration</text><rect x="12" y="64" width="16" height="11" rx="3" fill="#facc15"/><rect x="12" y="77" width="72" height="11" rx="3" fill="#34d399"/><text x="388" y="56" font-size="15" text-anchor="end" fill="#a9b7c6">4 : 18</text><text x="12" y="108" font-size="15" text-anchor="start" fill="#e6edf3">File</text><rect x="12" y="116" width="16" height="11" rx="3" fill="#facc15"/><rect x="12" y="129" width="108" height="11" rx="3" fill="#34d399"/><text x="388" y="108" font-size="15" text-anchor="end" fill="#a9b7c6">4 : 27</text><text x="12" y="160" font-size="15" text-anchor="start" fill="#e6edf3">Draw</text><rect x="12" y="168" width="64" height="11" rx="3" fill="#facc15"/><rect x="12" y="181" width="288" height="11" rx="3" fill="#34d399"/><text x="388" y="160" font-size="15" text-anchor="end" fill="#a9b7c6">16 : 72</text><text x="12" y="212" font-size="15" text-anchor="start" fill="#e6edf3">Real exchange</text><rect x="12" y="220" width="80" height="11" rx="3" fill="#facc15"/><rect x="12" y="233" width="108" height="11" rx="3" fill="#34d399"/><text x="388" y="212" font-size="15" text-anchor="end" fill="#a9b7c6">20 : 27</text><text x="12" y="264" font-size="15" text-anchor="start" fill="#e6edf3">Provoked failure</text><rect x="12" y="272" width="80" height="11" rx="3" fill="#facc15"/><rect x="12" y="285" width="72" height="11" rx="3" fill="#34d399"/><text x="388" y="264" font-size="15" text-anchor="end" fill="#a9b7c6">20 : 18</text><text x="388" y="25" font-size="15" text-anchor="end" fill="#a9b7c6">thousand reais</text></svg>
```

Now change the damage to 60 thousand, that of a secondary service. Every loss avoided falls to a tenth: 1.8, 2.7, 7.2, 2.7 and 1.8 thousand. No rung pays for itself, not even reading the declaration. That is why "test everything" is bad advice.

Two caveats change the result. The chances of catching are guesses; improve them with your own incidents. And the fifth rung teaches **your** team to deal with an outage, a gain the sum does not see. A decision that hangs on 2 thousand reais in a table of guesses is taken with judgement, and not with the table.

## What BIAN does for you on the way out
The first pass separated tests and exit. They meet in one place: the **linking table**. The BIAN guide is realistic about changing supplier. It expects some mapping work on the physical connection, and the business meaning to hold [@bianguia, p. 75].

| On the day you leave | With a table and tests of your own | Without them |
|---|---|---|
| Understanding what the system does | A list of operations with the sector's names | Interviewing the supplier who is leaving |
| Asking for new proposals | The same annex, with another name on the cover | Writing from scratch, in a hurry |
| Knowing whether the new one conforms | Running the same properties | Finding out in production |
| Getting the data back | The map helps to read the fields; the format still needs a clause | A file nobody understands |

So two lines in the contract are worth more than they look: **the linking table and the tests belong to the buyer**, and the supplier delivers the updated table with each version. BIAN does not give the data back. It gives a common name to what has to come back. The rehearsal still belongs to [aula:saida].

## The test data have an owner too
Almost every batch starts with the same temptation: to use a copy of production, because "it is more real". Those are people, and the supplier's environment is usually the least guarded in the whole story. Generate the data. The draw already does half the work, and the hard cases can be invented: a name with an accent and one with a single character, a document that starts with zero, an amount of one centavo, a date of 29 February.

Three agreements avoid the quarrel on the day. The environment is the same program that will go to production, with its identifier noted. The report, with requests and responses, stays with both sides. And who deletes the test data, and when, is written down, even though the data are invented, because the habit is for the day when they are not.

## Evidence without an argument does not convince
The glue between the result and the conclusion is missing. People who certify medical equipment know the problem. Álvaro Sobrinho, in a thesis at the Federal University of Campina Grande, in Brazil, works with **assurance cases**: the claim, the evidence and the argument that says **why** the evidence supports the claim. He names leaving the argument out as a recurring mistake [@sobrinho2016, p. 5 and 25].

Write the glue in one sentence per operation: "The 150 requests drawn support the claim that a lookup does not alter the request **because** they were drawn after delivery, on the same program that goes to production, comparing the four fields; they support **nothing** about simultaneous lookups". The "nothing" part is what a bundle of reports usually hides.

## In the public sector, the law has already written part of this
A public bank or a state company in Brazil contracts under other rules; Law 14.133 is the general reference for the administration, and state companies should check their own statute with their lawyers. Even for a private buyer, three of its ideas serve as a model, in the wording read on 30 December 2026 [@lei14133].

- **Compatibility is an accepted reason.** When buying goods, naming a brand is an exception and needs a justification; keeping compatibility with standards already adopted is one of the cases (art. 41, I). By the same logic, "we require BIAN" calls for the why.
- **The proof has its moment.** At the judging stage, proof of concept for goods is demanded only from whoever is provisionally first, and it has to be foreseen in the tender (art. 41, II and sole paragraph).
- **Accepting in two stages.** Provisional acceptance comes before the final one, and whatever departs from the contract may be rejected (art. 140). The clause "not accepted while it fails" is a relative of this.

Practice lags behind the law. Graziela Guarda compared technology tenders from two courts with the ten minimum items that the rule of the time demanded. One court's tender had them all. Two from the other, of 2009, lacked three: budget provision, criteria for penalties and criteria for selection [@guarda2011, p. 50, 51, 56 and 61]. These are few tenders and another rule; the penalty criterion, moreover, only became mandatory in 2010. Even so, the kind of gap sounds familiar. The object was described. What was missing was **what happens if it does not come**.

# quebre
## Sixteen medicines
Go back to your guess in "Predict". Does anyone prepare a serious product only for the test script?

In the United States, the government paid incentives to doctors who used a **certified** electronic health record. One of the criteria was to use a standard vocabulary of medicines in prescriptions. The test scripts were public and asked for prescriptions of 16 medicines. According to the government's accusation, the supplier eClinicalWorks read the script and wrote into the program the codes of those 16, instead of building the search over the whole vocabulary. The product was certified [@bassberry2017].

On 31 May 2017, the company and certain employees agreed to pay 155 million dollars to end the lawsuit [@oig2017]. The settlement included no finding of liability [@bassberry2017]. Treat the facts as allegations, because that is what they are. The complaint also alleged more ordinary defects, such as failures in recording actions and in certain orders for tests [@bassberry2017].

The case is the theorem of the script with the name of a medicine on it. Three lessons for the contract:

1. **The script was public, and that was good.** The problem was publishing the **values**. Publish the property: "any medicine in the vocabulary".
2. **The seal passed through other hands.** Doctors declared to the government that they used a certified product, and one analysis of the complaint takes it that they did so in good faith, trusting the official register [@mwe2017]. The buyer carries the risk of the test they did not run.
3. **The data came into the story too.** The complaint said that the product failed to allow data to be taken to another supplier [@bassberry2017]. Tainá's exit clause was no fussiness.

## The case of the one that did it properly and stumbled all the same
Go back to SunTec, now with all four obstacles. The certification process and its questionnaire were changing while the company went through them. The role it needed did not exist: in certain domains, the main function is split among several systems, and it proposed a new category. Operations were missing from the specifications of some domains. And the test looked at the shape [@suntec2026, p. 3].

Read what this does to the sentence "we require a BIAN certified product". An honest supplier may have no certificate because its role does not yet exist on the ruler. And a certificate from 2024 was issued by a ruler that has changed. The account is the company's own, published by the association that certifies; both have an interest in telling a story of overcoming. The obstacles deserve more credit than the gains, because they cost more to admit.

Another supplier, Backbase, says where it had to go beyond the standard: actions on the user's side, such as putting a card in the phone's wallet; paging and sorting in the APIs; and the uneven depth of the data types [@backbase2026]. It is a good list for the "extensions" row of your declaration. If a supplier claims to have extended nothing, ask how it does paging.

## "97% compliant" hides which part is missing
A score looks more verifiable than the word. Do the sum before you accept it. `CurrentAccount` has 34 operations in 14.0 [@bianrepo]. A supplier covering 33 advertises 97%. If the missing one is the operation that makes a payment leave the account, the product is no use. South covers 3 of the 7 operations of `PaymentOrderInitiation`: 43%. And it delivers everything Jacarandá asked for.

The percentage has three questions built into it, and whoever presents it seldom answers all three.

- **A percentage of what?** Operations, fields, domains or tests give different numbers for the same product.
- **Who chose the denominator?** If it is the supplier's own list, 100% is the expected result.
- **Do all the parts weigh the same?** An average treats looking up the history and paying as equals.

Swap the score for a short list: the operations you need, with yes or no beside each. The score can stay on the slide.

## A certificate with an expiry date, and who issues it
Brazil's Open Finance chose another arrangement. The 2021 certification guide said that an API went into production only after passing security tests and functional tests. The functional certificate had an expiry date, and it had to be redone when the API changed version; an internal change of system asked the institution to assess the need [@guiaconf2021, p. 1, 4 and 5]. The Central Bank manual in force provides that the bank may set the schedule for certifying institutions [@in615, section 4.2]. The guide is old, and we did not check today's rule on expiry.

Compare the two designs. In BIAN, joining is voluntary, and the seal helps to sell. In Open Finance, the test is a turnstile. The second exists only because there is an authority. **Your contract** can create a small turnstile: without this month's report, the new version does not go up.

And who pays the examiner? Esther Duflo and colleagues showed in an experiment, in another sector, that the same auditor reports differently depending on who chooses and pays [@duflo2013, p. 4]. The story is in [aula:duedil]. Here the consequence is short: the test report made by the supplier is a beginning. The draw is yours.

## Adopting on paper
Konstantinos Iatridis and Effie Kesidou interviewed 45 Greek companies with the ISO 14001 environmental certificate, during the economic crisis. When the pressure from outside was weak, some kept the certificate without changing their routine: it was enough for legitimacy in the local market. Others changed for real, because they wanted to compete abroad [@iatridis2016]. The same seal, two realities. An environmental standard in Greece is not BIAN, and the step is ours.

The contract can pull towards one of the sides. If it asks "do you have a certificate?", it pays for the paper. If it asks "show me property 3 with these values", it pays for the behaviour.

## The test the competitor says was written for it to lose
Jacarandá ran the contest between North and South again with six properties. North had fixed the lookup and passed five. It failed one: **change only the description of the request, without resending the amount**. The rule said every property had a floor. North was out.

On Thursday a letter reaches the board: "Test 4 describes a feature of our competitor. We request a review of the process". The scene is composite and fictional.

Rute, principal architect, calls Lígia. "Where did number 4 come from?" Lígia opens her notebook and is quiet for a while. She had read South's table on a Tuesday and written the tests on the Wednesday. The partial change was there, well explained, and it seemed a good idea. Nobody in customer service had asked for it. BIAN does not say which of the two forms is right. North requires everything to be resent, and many serious people do it that way.

North is right on one point. That does not make it a good supplier, or Lígia an unfair person. She had two days, because the board wanted the answer within the week. Edgar, from purchasing, has to close within the quarter and sees the letter as a manoeuvre. Renato, the commercial director, introduced North to the house and rings Rute: "I don't want to interfere, I only want to be sure it was fair". South knows nothing yet, and is winning.

**The sum Rute does before she answers.** For each test, where did it come from?

| Property | Origin | Keeps its floor? |
|---|---|---|
| 1. Creating returns what was sent | Request from customer service | Yes |
| 2. A change of amount shows in the lookup | Request from customer service | Yes |
| 3. Looking up does not alter | BIAN, guide, p. 37 | Yes |
| 4. Change only the description | South's table | No: nobody here needs it |
| 5. A repeated request does not pay twice | Risk | Yes |
| 6. An amount with centavos comes back the same | A mistake the house has already made | Yes |

Without the floor on 4, the two are level at five out of five. The decision now depends on the price and the exit, where North is better.

Now South will complain, and will **also** be right on one point: the rule changed after the result. Rute has no clean way out. Keeping 4 is stable and rewards whoever was read first. Removing 4 corrects the origin and looks like a favour to the one who complained, with a director on the phone. Starting again from zero is the cleanest and costs three weeks, which both small suppliers also pay for.

She decides like this. Number 4 loses its floor and stays as information. The six tests gain an "origin" column, published to both at the same hour. The one who runs them again, with drawn values, is a colleague who has read neither table. Both get five working days. And the letter from the board says the difficult sentence: "test 4 was born of reading South's proposal, and that was our failing".

The price: South loses an advantage it won in good faith, and writes a harsh reply. Edgar's quarter slips away. Lígia spends the whole meeting looking at the table, until Rute says, in front of everyone, that she showed the notebook without anyone having to ask twice. And if North wins, there will always be someone to say it was the phone call.

**What research helps us see.** A meta-analysis of 183 studies on justice in organisations separates the justice of the outcome from that of the process. In the process, having a voice counts. A set of criteria counts for more: treating everyone by the same rule, keeping self-interest out, using correct information and **being open to correction** [@colquitt2001, p. 426 and 435]. Rute worked on all four. On Renato's call, she did what she could: she made a note of the conversation and asked him to declare in writing that he had introduced North. The studies are about relations at work, and the step to suppliers is ours. Nor do they promise gratitude. Those who lose remain unhappy with what they lost.

If the letter had brought a sign of personal gain, the path would not be a well-made table. It would be the integrity channel, with Rute doing no investigating of her own.

**One step up.** Those who direct should recognise their own signature on this problem. "An answer this week" was the board's phrase, and it made one person alone, in two days, write the test on which a contract of years depended. The director who reads the scene well does not ask Rute whether the process was fair. She asks how much time it would have taken for two people to write it, and why that time was not given. And she asks that every introduction of a supplier by a director be declared **before** the contest.

## The product that conformed in March
Acceptance is a snapshot. The product goes on changing. A new version, in July, corrects a report and, without meaning to, goes back to recording the lookup as a change. Nobody lied, and the contract was met on the day it was signed.

Three small clauses look after the film, and not only the photograph. The supplier runs the properties **before each release** and keeps the report. The buyer draws again every quarter, or when something strange appears. And a change that alters any row of the declaration is announced with notice. Bank Albilad and Keppri report the internal version of this care: contract tests that run at every change, inside the release pipeline [@albilad2026, p. 1; @keppri2026, p. 2]. Taking it into the contract means extending the pipeline as far as the supplier.

## Asking for too much also breaks things
**The small supplier.** Five rungs of proof cost the same to a company of five people as to one of five thousand. The result may be a single competitor. Pay for the small one's days of testing, or start at rung 3.

**The partner with no reason.** Bank Albilad says that its partners had little reason to change their own interfaces. The answer was twofold: the requirement went into the entry rule **and** came with a kit ready to use [@albilad2026, p. 2]. A requirement without help is a toll.

**The team inside.** Each property is a program that someone maintains. Thirty tests without an owner are, in two years, thirty alarms ignored.

## Who loses when the clause is good on paper
**Those who serve customers.** If the properties came only from engineering, the failure that generates most calls may not be among them. In Rute's table, two of the six were born in customer service. Ask there before you write.

**Those who operate on the supplier's side.** "Fixed within 10 working days" falls on top of someone. A deadline met only with nights in a row produces a poor repair and exhausted people, and the contract fails again. Ask how they organise themselves, and accept different deadlines for different degrees of severity.

**The customer of both.** While buyer and supplier argue about whose failure it is, someone is waiting for their money. Write down what happens to the person affected **before** the blame is found.

## When the short sentence will do
- **The product can be replaced in a day.** A service with none of your data and a substitute at hand does not pay for five rungs.
- **The rule comes from outside.** If there is a mandatory specification with certification, require that one. BIAN can stay in the internal table.
- **You want vocabulary, and not replacement.** For the two teams to understand each other, the linking table is enough. Say in the contract that it is for information.
- **Nobody will run the test.** A verifiable clause that nobody verifies creates the worst situation: everyone thinks they are protected.

# agora
## A technical annex in nine items
The text below is a working model to take to the lawyers, and not a final wording. The periods and numbers are an example. Fill it in for **one** critical operation before you try the whole contract.

| Item | Working text |
|---|---|
| 1. Reference | BIAN 14.0, object model family, file `PaymentOrderInitiation`, repository identifier |
| 2. Coverage | Initiate, Update and Retrieve for the whole record. The rest is on the not-covered list |
| 3. Link | Table of operations and fields. Belongs to the buyer; updated with each version |
| 4. Choices fixed | Amount with a point and two places; date with a time zone; creating returns 201; changing resends everything |
| 5. Departures | Signed list. Whatever is not on it is a breach |
| 6. Properties | Six, with their origin. Cases drawn after delivery, with the seed noted |
| 7. Precedence | Tests, then departures, then the standard's file |
| 8. Change of release | List of what changes within 60 days; adoption by agreement; 12 months side by side |
| 9. Failure | Written notice with the report; fixed within 10 working days, in production; delivery not accepted until it passes |

Exit, personal data, audit and continuity go in clauses of their own. None of them is covered by being aligned with BIAN.

## A ten-minute conversation with the salesperson
**Salesperson:** "We are 100% compliant."

**You:** "Good. With which file? I need to note the family and the release."

**Salesperson:** "With 14.0. I can confirm the family with the team."

**You:** "Please do. And what do you **not** cover in that domain?"

**Salesperson:** "Nothing relevant, I think."

**You:** "There is usually something, and it is not a problem. Another company in the field published where it had to extend the standard. If you send me your list by Friday, it counts in your favour in the evaluation."

**Salesperson:** "And the test, may I see it beforehand?"

**You:** "The properties, today. The values we draw together on the call."

Notice the tone. No question accuses. The question about the gap comes with a reason to answer truthfully. Whoever punishes the first gap declared never receives another.

## Exercises
::: exercicio 1. Find the missing term
Say which of the three terms of the relation is missing from each sentence. (a) "The system is compatible with BIAN 14.0, extended family." (b) "Our version 6.2 passed all the tests." (c) "The fees module 3.1 meets properties 1 to 6 of annex B, against such-and-such a file of 14.0, on 10 March."
:::

::: solucao
(a) The product's version and the rule of comparison are missing: "compatible" how? (b) The specification and the rule are missing: whose tests, about what? (c) Nothing is missing. That does not make it true. It makes it **checkable**, which is what you ask of a clause.
:::

::: exercicio 2. Choose the size of the draw
You want at least a 90% chance of catching a defect that appears in 3% of requests. How many cases do you draw? What changes if the defect appears only in requests above 10 thousand, which are rare?
:::

::: solucao
You need $(0.97)^n \le 0.10$, that is, $n \ge \ln 0.10 / \ln 0.97 \approx 75.6$. That is 76 cases.

If the defect lives among rare amounts, the ordinary draw hardly visits them. Draw **within** the group: 76 cases above 10 thousand, besides the general ones. The number from the formula holds for the group drawn, and not for the one you forgot to include.
:::

::: exercicio 3. The property instead of the example
Turn this into a property: "Send request 555 twice and check that only one payment went out". Say what you would publish and what you would keep back until the day.
:::

::: solucao
**Property:** for every request, sending it two or more times with the same identifier produces a single payment, and the second response reports the same result. With the same identifier and a different amount, the request is refused.

**Publish:** the whole property, including the part about the different amount, and the interval between sendings (from zero to 24 hours). **Keep back:** which requests, how many repeats and at what moments, taken from the seed. The second sentence of the property is the one most suppliers forget. Putting it in view helps, and gives no answer away.
:::

::: exercicio 4. Two letters at the same hour
Write, in up to 90 words each, Rute's notices to North and to South about test 4. The two notices must contain the **same facts**. What may be different?
:::

::: solucao
**Common core:** "Test 4 is no longer eliminating. It was born of reading one of the proposals, and no area of ours needs it. The failing was ours. The other five stand, with the origin of each in the annex. A person who has not read the proposals will repeat the batch, with values drawn on the call, on the 18th. You may send a new version by the 15th."

**For North, at the end:** "The review you asked for was made on this point. On the others, we kept the process."

**For South, at the end:** "You passed the test as it stood. The change is not a defect of yours, and we understand that it is annoying."

**Marking, from 0 to 5.** One point per item: the same facts in both; admits the failing without naming Lígia; says what stands; same date and same chance; the sentence of its own is kind without promising. Take off two points if one letter tells something the other does not.
:::

::: exercicio 5. The floor and the sum
An evaluator proposes replacing all the floors with high weights: "if the lookup that alters weighs 40%, nobody passes without it". Show with numbers that this can fail. Then say when a weight is better than a floor.
:::

::: solucao
A weight of 40 for the lookup and 60 for the rest, with approval at 60. A product with zero on the lookup and top marks on the rest scores 60 and passes. Raising the cut to 61 solves this case and creates another: a product that gets the lookup right (40) and scores 20 out of 60 on the rest adds up to 60 and is failed, with the same mark as the one that cannot even look up properly.

A weight is better when one quality really **makes up for** another: price and time to install, for example. A floor is better when nothing makes up for it: a lookup that alters the request does not become acceptable because the support is excellent.
:::

::: exercicio 6. Prove the two-supplier version
Two suppliers conform to the same file. The file leaves $k$ choices open, with two options each, and the contract fixes $m$ of them. How many different conforming behaviours are left? How many clauses are needed for the two to be obliged to match? What does the sum ignore?
:::

::: solucao
$2^{k-m}$ are left. For only one to remain, you need $2^{k-m}=1$, that is, $m=k$: every choice fixed. With a single one open, there are still two conforming products that disagree.

The sum ignores three things: choices nobody listed, which are not in $k$; choices with more than two options, where the cut is larger; and errors, since a product may disagree by not conforming. The value of $k$ is the hard part. Discovering it is what the real exchange with your system does.
:::

## A qualifying case
::: exercicio 7. The only supplier with the seal
Cooperativa Ipê, with six technology people, has to change its fees system in eight months, when the current contract expires. All the facts are invented.

- **Alfa** has a BIAN product certificate for release 12.0, issued two years ago. The current product follows 13.0. It refuses tests with drawn values: "we are already certified". Price: 100.
- **Beta** is small, has a complete map of its own for 14.0, and no certificate. It accepts the tests, failed two properties out of six and asks for 20 days. Price: 80. Three customers.
- Ipê's chair took part in an Alfa event and liked it.
- The regulator asks Ipê about continuity and access to data. Neither proposal answers.
- Writing and running the tests takes 10 days of two of the six people.

Write the recommendation to the board in up to one page: what to decide now, what to ask of each, what the certificate is worth, and how to talk to the chair.
:::

::: solucao
There is no single answer. One that can be defended:

**Now:** no signature, and a calendar that fits in eight months: four weeks to the decision. Ask the current supplier for the price of a three-month extension, so that the deadline does not negotiate in Ipê's place.

**Alfa's certificate** proves that an earlier version was examined by an earlier ruler. It counts as a sign that the company knows the standard. It does not cover the current product. Ask for the scope, the date and the difference between the two versions.

**To Alfa:** the declaration filled in and the batch on the same terms. The refusal is information, and not proof of a defect. Ask the reason: there may be a fair one, such as the cost of an environment. Offer to run it in their environment, with the seed spoken by Ipê.

**To Beta:** the 20 days, the same for both. And the question the tests do not ask: what happens if it closes? Three customers is few. Deal with that in [aula:duedil] and in guaranteed access to the code and the data.

**To both:** continuity, access to data and exit, in writing, before the final price. BIAN does not answer for that.

**The team:** twenty person-days in a team of six is a lot. Start with three properties, the ones that touch money. Say what will stop meanwhile.

**The chair:** tell them before the meeting, alone. "You liked Alfa, and it may win. For the choice to stand up before the regulator, I need both to sit the same test. Could you put on record that you were at the event?" Do not correct them in public and do not hide the contact.

**Marking criteria.** Saying what the certificate proves and does not prove (2 points); giving both the same conditions (2); separating alignment from continuity, data and exit (2); treating the deadline as a negotiating risk (1); fitting the size of the team (1); looking after the chair's contact with respect and a record (1); saying what would change the decision (1). Whoever approves because of the seal, or fails for lack of it, loses a point.
:::

## A small piece of research you can do
**Question.** How many clauses that quote a standard can be checked by two people who disagree?

**Method.** Gather 30 clauses from contracts or public tenders that quote a technical standard. Two people mark, without talking, whether there is a version, a scope, a rule of comparison, someone who checks and a consequence. Work out the agreement and the frequency of each part.

**What to expect.** A version in some of them; a rule of comparison in few; a consequence that is almost always generic, far from the clause.

**Threats.** Public tenders are more formal than private contracts. The rule may be in an annex you did not see. And a vague clause may be a conscious choice of the parties, and not carelessness.

# lembrar
## What is firm and what is a bet
| Statement | Degree | Why |
|---|---|---|
| Alignment is a relation between product, specification and rule of comparison | Firm | The definition used in formal testing |
| A known script does not tell the conforming from the prepared | Proved | The lesson's theorem, with its premises stated |
| Release 14.0 has two families with different messages | Firm | A count anyone can repeat |
| 1,160 success responses shaped as errors, in one of the families | Firm on 30 December 2026 | It may be corrected at any time |
| BIAN certification looked at shape, and not at meaning | One company's account | Published by the association itself; it may have changed |
| Detailed contracts and good relationships go together | Good evidence, by association | Information services, 2002 |
| Asking for these clauses lowers the cost of changing supplier | A bet | We found no measurement |

**How far we read.** Of the 30 works in this lesson, 3 were read only in the abstract: Poppo and Zenger, Mayer and Argyres, Choi and Triantis. They are the three that hold up the economic part; treat them as a starting point. On the case of the 16 medicines, we read the official notice of the settlement and two analyses by law firms that quote the complaint. The Department of Justice page did not open its text in our reading, and we did not read the complaint.

## Certify more or test more?
**For the seal.** Each buyer who writes their own batch repeats the neighbour's work. A common examiner, with a public ruler, costs everyone less and reaches those with no team to test. Ipê, with six people, needs this more than Alameda.

**For your own test.** The seal examines what is common. What brings your operation down is usually the particular: the centavo, the time zone, the lookup that alters. And the examiner has incentives of its own.

**Where each side is right.** The seal is a good **first filter** and a poor last one. The path that looks most promising is the one Brazil's Open Finance already uses in part: the ruler and the tool are public, and anyone can run them. The Open Finance Brasil repository of conformance tests is open [@ofconf]. If BIAN published executable properties for each domain, half of this lesson would become a ready-made annex. That is a wish of ours, and not a plan we have seen announced.

## When a machine reads the contract and writes the test
An assistant can turn "looking up does not alter" into a program, and that already saves the dullest day on the ladder. Two cautions. Whoever writes the test from the **file** inherits the file's errors: faced with the success response shaped as an error, the machine may conclude that returning an error is right. And if both sides use the same assistant with the same text, the product and the test may be wrong together, and everything turns green. Ask a person who knows the operation for the properties. Let the machine generate the cases. The advice is the lesson's, with no measurement behind it.

## Open problems
::: aberto Can meaning be tested?
**Question.** Which executable properties separate two systems that have the same shape and understand different things?
**Method.** Take pairs of systems with known misunderstandings and look for the smallest property that tells them apart.
**Threat.** The known cases are the ones someone noticed. The example of school attendance shows that sometimes the difference exists only in the local rule [@edfi].
:::

::: aberto Does publishing the method weaken the test?
**Question.** Do suppliers who know the properties, and not the values, deliver better products than those who know nothing?
**Method.** Draw lots to assign suppliers to the two arrangements and measure failures in production for six months.
**Threat.** Few suppliers and very different contracts. Several organisations would have to join in.
:::

::: aberto What is the declaration of gaps worth?
**Question.** Do contracts with a "not covered" list have fewer disputes and fewer amendments?
**Method.** Compare contracts of the same organisation, before and after the form.
**Threat.** The form usually arrives with new people in purchasing, and the effect may be theirs.
:::

These are the lesson's questions. In this search we found no work that answers them for BIAN.

## For Monday
1. Look for "compliant", "compatible" and "conforming" in a contract in force. For each, write the three terms or mark what is missing.
2. Ask a supplier for the list of what it does **not** cover.
3. Swap one example in your script for a property.
4. Ask where each eliminating test came from. If it came from a proposal, tell both sides.
5. Check who owns the linking table.

## What would make this lesson change its mind
If BIAN publishes a conformance clause with executable tests, the contract can point to it, and the annex shrinks. If the success responses are corrected, that example becomes history, and the order of precedence still holds. And if a study appears showing that short clauses with a good relationship change supplier as well as long ones do, the sum of the rungs will have to be redone.
