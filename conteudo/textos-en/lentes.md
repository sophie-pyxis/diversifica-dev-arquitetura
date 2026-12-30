# ideia
## Three answers that are not of the same kind
BIAN, DDD and C4 often appear in a table with three columns, as if they were three brands of the same product. They are different in nature, and half of the confusion comes from there.

**BIAN is an organised vocabulary.** Release 14, from February 2026, has 322 *Service Domains* [@bian14, p. 6]. The association itself explains that the map in which they appear is one way of arranging them, and that other criteria would lead to other layouts of the same set [@bianmapa]. The vocabulary is the stable part of the agreement; the arrangement on the wall is not.

**DDD brings a rule about boundaries.** A bounded context says where a model holds. Evans asks for the boundary to be marked by the organisation of teams, by use in parts of the program and by concrete things such as the code base and the database schema [@evans2015, p. 2]. There is no ready list of contexts to consult: each company discovers its own. See [aula:contexto2].

**C4 is a way of drawing.** It defines four levels of detail for showing the structure of a system. Its author says that it describes software, and imposes no process, team structure or way of delivering [@c4faq]. The content of the drawing comes from you.

| | BIAN | DDD | C4 |
|---|---|---|---|
| Nature | reference vocabulary | rule for drawing boundaries | way of drawing |
| Who maintains it | an industry association | each team | each team, with one author's rules |
| Does it come filled in? | yes | no | no |
| It changes when | a release comes out | the business or the team changes | what runs changes |
| Typical mistake | copying it as an organisation chart | drawing it with no owner | mixing levels |

## An older idea: describing through views
The need for several descriptions of the same system has been recognised for decades. In 1995 Philippe Kruchten proposed five views, each for one group of concerns, with scenarios stitching them together [@kruchten1995, p. 1-2]. Around the same time, a group in London was working with *ViewPoints*: each participant keeps their own description, in whatever notation they prefer, and coordination happens through rules between them, with no central model [@easterbrook1994, p. 1-2].

The ISO/IEC 42010 standard, heir to IEEE 1471, settled three terms that help here [@boucke2008, p. 68-69]:

::: definicao Concern, viewpoint and view
A **concern** is someone's interest in the system: cost, failure, deadline. A **viewpoint** is the set of conventions for building and reading one type of description. A **view** is the result of applying a viewpoint to a specific system.
:::

With these terms, the table becomes sharper. "Container diagram" is a viewpoint. "Banco Alameda's container diagram" is a view. The bank's context map is another view. BIAN is neither: it is a source of names that can feed a view, such as "our systems by industry domain". Saying "we have BIAN" without having made that view is like owning a dictionary and no text.

## What "you cannot work it out" means
The short part said that you cannot work out one lens from another. We can say this precisely, and the precision gives us a tool.

::: definicao One lens determines another
Let $P$ be the set of pieces. A lens is a function $f$ that gives each piece a label. Lens $f$ **determines** lens $g$ when pieces with the same label in $f$ always have the same label in $g$:
$$ f(p) = f(q) \implies g(p) = g(q) \quad \text{for all } p, q \in P $$
:::

In this lesson's example, context does not determine domain: three pieces in Payments, two domains. Domain does determine context there, but only because there is a single context. That is an accident of a small example, and the "Run it" part shows the coincidence coming apart with three more pieces.

# imagine
The park's three maps get the essential right: each serves one job, and none is wrong for leaving out what the others show.

The analogy misleads on one point. In the park, the tree is in the ground, and anyone who doubts the map can go and look. In a bank, the "piece" that the maps share is not visible. Three people can say "payment service" and think of different things, without noticing. Before the maps, you need a list of pieces that everyone recognises.

Susan Leigh Star and James Griesemer studied something like this at a museum of zoology, where amateurs, professionals and administrators cooperated with different interests. They gave the name **boundary objects** to things that adapt to each point of view and remain recognisable in all of them [@star1989]. The inventory of pieces plays that part. It is the tree on the three maps.

# preveja
## The costly prediction: one to one to one
The most frequent guess is that a domain becomes a context, which becomes a service. It is attractive because it turns three decisions into one. Those who follow it buy a design made by other people, for another purpose, and use it as the plan of their own system.

C4 itself shows that not even the number of *boxes* is fixed. The official guide follows a company as it grows. While a single team looks after everything, each microservice appears as a group of containers inside one system. When each service gets its own team, each is promoted to a software system, with a diagram of its own [@c4micro]. **Not a line of code has to change for that.** What changed is who answers, and the drawing followed.

Kruchten already warned that views drift apart with size: the larger the project, the greater the distance between the logical view and the development one, and also between the process view and the physical one [@kruchten1995, p. 12]. In an example with three pieces, one to one looks natural. It is in the large system, where the shortcut is most wanted, that it holds least.

## Guessing by the name
The "Break it" part tells of a team that swapped one label for the most similar one. How wrong does that method go? The program uses a common measure of similarity between texts. It tries to find, among four names in release 14, the successor of five names that went out of use. The right successor is the one announced in the release notes [@bian14, p. 10-11].

```python rodar
from difflib import SequenceMatcher

in_14 = ["Payment Confirmation", "Payment Settlement", "Payment Order Initiation", "Payment Rail"]
announced = {
    "Payment Order": "Payment Confirmation",
    "Payment Execution": "Payment Settlement",
    "Payment Instruction": "Payment Order Initiation",
    "Payment Initiation": "Payment Order Initiation",
    "ACH Operations": "Payment Rail",
}


def most_similar(name):
    return max(in_14, key=lambda other: SequenceMatcher(None, name, other).ratio())


for old, new in announced.items():
    guess = most_similar(old)
    print(f"{old:20} guess: {guess:25} {'right' if guess == new else 'WRONG'}")
```

One right out of five, with only four options. And the right one is the case where only the name was changed. For *changes of meaning*, textual similarity did not help once. These are five cases chosen from the payments changes, and not a general measure of the method. The lesson is narrower and more useful: when a reference is reorganised, close names may mark precisely the things that were separated.

# rodar
## Measuring how much one lens says about another
The definition of "determines" becomes a query. For each label of one lens, count how many different labels appear in the other. If any has more than one, the question "so which is it?" has no single answer. The inventory below is fictional: this lesson's three pieces, plus three more.

```sql rodar
create table pieces (piece text, domain text, context text, team text);
insert into pieces values
  ('payment service',  'Payment Order',     'Payments',  'Blue'),
  ('payment database', 'Payment Order',     'Payments',  'Blue'),
  ('runner',           'Payment Execution', 'Payments',  'Blue'),
  ('app screen',       'Payment Order',     'Channels',  'Green'),
  ('records screen',   'Party Reference Data Directory', 'Channels',  'Green'),
  ('customer records', 'Party Reference Data Directory', 'Customers', 'Green');

with pairs as (
  select 'piece' src, piece a, 'domain' dst, domain b from pieces
  union all select 'domain', domain, 'context', context from pieces
  union all select 'context', context, 'domain', domain from pieces
  union all select 'context', context, 'team', team from pieces
  union all select 'team', team, 'context', context from pieces
), answers as (
  select src, dst, a, count(distinct b) many from pairs group by all
)
select src, dst, count(*) as labels, count(*) filter (many > 1) as ambiguous
from answers group by src, dst order by ambiguous, src, dst;
```

Read from top to bottom. Each context has a single team, and each piece a single domain: zero ambiguity. The green team looks after two contexts, so knowing the team is not enough to know the model. Between domain and context, the doubt runs both ways. *Payment Order* appears in Payments and in Channels, because the app screen also deals with orders. And Channels uses two domains.

```svg alt="Three columns of dots joined by lines. On the left, three domains; in the centre, three contexts; on the right, two teams. The lines between domain and context cross. From context to team, each context has a single line" legenda="Follow the lines. From the middle column to the right, each dot has one path only. From the left to the middle, some dots have two, and that is where a human decision is needed."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="70" y="28" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">domain</text><text x="248" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">context</text><text x="352" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">team</text><path d="M120 86L248 86" stroke="#facc15" stroke-width="2.5"/><path d="M120 86L248 156" stroke="#facc15" stroke-width="2.5"/><path d="M120 156L248 86" stroke="#a9b7c6" stroke-width="2.5"/><path d="M120 226L248 156" stroke="#facc15" stroke-width="2.5"/><path d="M120 226L248 226" stroke="#facc15" stroke-width="2.5"/><path d="M248 86L352 110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M248 156L352 210" stroke="#a9b7c6" stroke-width="2.5"/><path d="M248 226L352 210" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="120" cy="86" r="8" fill="#c084fc"/><text x="106" y="82.0" font-size="15" fill="#e6edf3" text-anchor="end">Payment</text><text x="106" y="100.0" font-size="15" fill="#e6edf3" text-anchor="end">Order</text><circle cx="120" cy="156" r="8" fill="#c084fc"/><text x="106" y="152.0" font-size="15" fill="#e6edf3" text-anchor="end">Payment</text><text x="106" y="170.0" font-size="15" fill="#e6edf3" text-anchor="end">Execution</text><circle cx="120" cy="226" r="8" fill="#c084fc"/><text x="106" y="222.0" font-size="15" fill="#e6edf3" text-anchor="end">Party Ref.</text><text x="106" y="240.0" font-size="15" fill="#e6edf3" text-anchor="end">Data Dir.</text><circle cx="248" cy="86" r="8" fill="#34d399"/><text x="248" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">Payments</text><circle cx="248" cy="156" r="8" fill="#34d399"/><text x="256" y="144" font-size="15" fill="#e6edf3" text-anchor="start">Channels</text><circle cx="248" cy="226" r="8" fill="#34d399"/><text x="248" y="211" font-size="15" fill="#e6edf3" text-anchor="middle">Customers</text><circle cx="352" cy="110" r="8" fill="#6aaeff"/><text x="352" y="137" font-size="15" fill="#e6edf3" text-anchor="middle">Blue</text><circle cx="352" cy="210" r="8" fill="#6aaeff"/><text x="352" y="237" font-size="15" fill="#e6edf3" text-anchor="middle">Green</text><text x="200" y="272" font-size="15" fill="#facc15" text-anchor="middle">yellow: one domain, two contexts</text></svg>
```

The result guides what to store. **Where ambiguity is zero, store one piece of information and work out the other.** Writing the team on each piece would repeat what the context already says, and one day the repetition will disagree. Where there is ambiguity, the label has to be on the piece, put there by someone.

Zero ambiguity in today's inventory is not a law either. "Each context has a single team" may be a rule the bank wants to keep. "Each domain falls in a single context" would be a coincidence. The query finds the fact; deciding whether it is a rule is work for people.

## A question only two lenses can answer
At 3 a.m. the payment database stopped. The person on call knows which pieces depend on it, because the container diagram has the arrows. The board asks something else: which of the bank's activities were hit, and who has to be called? No lens answers alone. The path is to follow the C4 arrows and, at the end, read the labels of the other two.

```sql rodar
create table pieces (piece text, domain text, context text);
insert into pieces values
  ('payment database', 'Payment Order',     'Payments'),
  ('payment service',  'Payment Order',     'Payments'),
  ('runner',           'Payment Execution', 'Payments'),
  ('app screen',       'Payment Order',     'Channels'),
  ('statement',        'Current Account',   'Accounts');
create table depends (piece text, needs text);
insert into depends values
  ('payment service', 'payment database'), ('runner', 'payment database'),
  ('app screen', 'payment service'), ('app screen', 'statement');

with recursive hit as (
  select 'payment database' as piece
  union
  select d.piece from depends d join hit h on d.needs = h.piece
)
select domain, context, count(*) as pieces
from hit join pieces using (piece)
group by all order by domain, context;
```

The query starts from one piece and gathers, round by round, whatever depends on the pieces already hit. Two domains and two contexts. The Channels team does not appear next to the database in the diagram, and it still has to be told: the screen depends on the service, which depends on the database. Accounts stays out. The screen uses the statement, but the statement does not use the screen, and the direction of the arrow decides.

This is what the work of labelling is for. The answer comes out in seconds, and it is right only if the arrows *and* the labels are right. A mistake in any lens becomes a mistake in the answer, with no warning.

## The vocabulary's calendar
How much work does a new BIAN release bring? One way to estimate is to compare file names in the public repository. We counted on 26 December 2026: the release 13 folder has 250 API descriptions, and 11 of those names do not exist in the release 14 folder [@bianrepo]. If a bank uses $k$ names chosen at random, the chance of having to review at least one is $1 - (1 - 11/250)^k$.

```python rodar
gone, total = 11, 250
for used in [1, 5, 10, 30]:
    any_change = 1 - (1 - gone / total) ** used
    print(f"{used:2} labels: {any_change:.0%} chance of having to review at least one")
```

"At random" is the fragile assumption. The changes came together: **all five** names starting with *Payment* in release 13 disappeared. A bank that had labelled only loans had no work. One that had labelled payments had to review everything. The average hides both.

One caution about the official numbers. The notes list 18 new domains and 7 obsolete ones, and the table of totals goes from 327 to 322 [@bian14, p. 6, 10]. The two do not add up directly, and the document does not explain the criterion behind the table. That is why the sum above uses file names, which anyone can check.

Changing is not a defect in a reference. Tiago Volpato, in a dissertation at the University of São Paulo, starts from the opposite problem: many reference architectures do *not* evolve as they should and lose their usefulness to the industry they describe. He proposes factors for assessing whether one of them can be sustained over time [@volpato2018]. For those who use one, the conclusion is to be prepared: choose a reference that changes, and store its names in a way that makes the change cheap.

# linhas
## The relation between views is a thing in its own right
If no lens can be worked out from another, the link between them has to be *written* somewhere. Nelis Boucké and colleagues reviewed what had been published on this and found a fragmented field, in which each group had a different name for similar things. They organise the relations by use [@boucke2008, p. 70-72]:

| Use | Question | At Banco Alameda |
|---|---|---|
| check | do the views contradict each other? | is there a piece in the diagram that nobody runs? |
| compose | what do I see by joining two? | which domains go down if this database stops? |
| trace | where did this decision come from? | why are there two domains in this context? |
| transform | can one be generated from the other? | generate the diagram from the inventory |

The paper's central recommendation is to treat the relation as seriously as the view [@boucke2008, p. 78]. In practice, the "domain" column of an inventory is not a detail of C4. It is a relation between two views, with an author, a date and a justification.

## Not every label means "is the same as"
"Our Payments context *is* Payment Order" can mean at least four things. People who work with vocabularies have faced this before. The W3C's SKOS recommendation offers relations for linking concepts from different lists: **exact**, **close**, **broader**, **narrower** and **related** match [@skos, section 10].

The specification has a precious detail. A close match is *not transitive*, to avoid errors piling up when lists are combined; an exact one is [@skos, section 10]. In the bank's words: if the supplier's product is close to *Current Account*, and *Current Account* is close to our Accounts context, nothing follows about the product and our context. Two "almosts" can add up to a "no".

```sql rodar
create table product (supplier_name text, relation text, domain text);
insert into product values ('Order engine',  'exact', 'Payment Order'),
                           ('Notice centre', 'close', 'Payment Order'),
                           ('Account vault', 'broad', 'Current Account');
create table house (domain text, relation text, context text);
insert into house values ('Payment Order',   'exact', 'Payments'),
                         ('Current Account', 'close', 'Accounts');

select supplier_name, context,
       case when p.relation = 'exact' and h.relation = 'exact' then 'can be used'
            else 'a person checks' end as conclusion
from product p join house h using (domain)
order by supplier_name;
```

Only the chain made of two exact matches goes through without a check. The other two rows are not wrong. They are asking for a person. A supplier that says it is BIAN compliant offers the *first* half of the chain. The second is yours, and it has a lesson of its own: [aula:contratobian].

```svg alt="Three boxes in a row: supplier's product, BIAN domain and the bank's context. Above, two exact links lead to an exact link. Below, two close links lead to a question mark" legenda="Compare the two paths. Two equals make an equal. Two similars make nothing you can state without looking."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="10" y="48" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="58" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">product</text><rect x="152" y="48" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">domain</text><rect x="294" y="48" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="342" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">context</text><path d="M106 70H152" stroke="#34d399" stroke-width="3"/><text x="129" y="42" font-size="15" fill="#34d399" text-anchor="middle">exact</text><path d="M248 70H294" stroke="#34d399" stroke-width="3"/><text x="271" y="42" font-size="15" fill="#34d399" text-anchor="middle">exact</text><path d="M58 94V110H342V94" fill="none" stroke="#34d399" stroke-width="2.5"/><rect x="140" y="99" width="120" height="24" fill="#0f1419"/><text x="200" y="116" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">it is exact</text><rect x="10" y="174" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="58" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">product</text><rect x="152" y="174" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">domain</text><rect x="294" y="174" width="96" height="44" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="342" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">context</text><path d="M106 196H152" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="129" y="168" font-size="15" fill="#facc15" text-anchor="middle">close</text><path d="M248 196H294" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="271" y="168" font-size="15" fill="#facc15" text-anchor="middle">close</text><path d="M58 220V236H342V220" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="140" y="225" width="120" height="24" fill="#0f1419"/><text x="200" y="242" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">who knows?</text></svg>
```

## Labelling a piece, from start to finish
Between "look for the right domain" and a label you can trust there is a method. This one is a proposal from the lesson, put together from the sources above. The case is the fraud reader.

1. **Describe it in the team's words, in one sentence.** "Reads each payment and marks the ones that look like a scam." Do not look at the industry list yet, so that it does not dictate the answer.
2. **Set aside up to three candidates.** Search by what the piece *does*, and not by its name. A single candidate is a sign of a short search.
3. **Read the definitions in full.** For each candidate, note what it includes that your piece does not do, and what your piece does that it does not include. Two empty lists give an exact relation. Items only in the first, broader. Items in both, close or related.
4. **Write the choice down with its relation, release, date, author and reason.** One line of reason already saves repeating the discussion.
5. **Ask a second person to repeat steps 2 and 3 without seeing your answer.** If the result differs, either the definition is ambiguous or the piece does two things. Both findings are worth the time.

The record fits in a few lines. The example below is for reading and was not run; the values are fictional.

```yaml
piece: payment-service
context: Payments
industry:
  reference: BIAN
  release: "13"
  domain: Payment Order
  relation: exact
  by: Lia
  on: 2026-12-26
  reason: takes and validates orders; another piece executes them
```

What does it cost? At 20 minutes per piece for the first person and 10 for the second, 120 pieces take 60 hours. The numbers are made up; measure the first ten and redo the sum. If the total is alarming, label only what the next decision requires, such as the systems in a negotiation with a supplier.

## The label that reached the board before it reached the team
Step 5 of the method, asking a second person, looks like a luxury when there is a deadline. See what it prevents. The scene is composite and fictional, with made-up numbers.

A rural credit union is negotiating with three suppliers. Aurélio, the enterprise architect, has two weeks to say what each product covers. He labels the 48 in-house systems with the sector's domains. He is alone, and marks the relation as `exact` on all of them, because the field was mandatory.

The query works. Nine systems share a domain with one of the products. In the presentation to the board, they appear in a column headed "covered by the product". One of them is debt renegotiation, which Dirce maintains with three other people. She finds out from a photograph of the screen, sent by a colleague: "are they closing you down?".

### Two lists nobody had written
Dirce could have replied in kind, with a piece on the ignorance of architects. She asks for one hour, and for step 3.

What the domain's definition includes and her system does not do: sending debts to the notary and selling the portfolio (a definition invented for this scene). What her system does and the domain does not include: rescheduling instalments by the **harvest**. In a drought year, the due date follows the crop, and not the month. Of the 3,900 renegotiated contracts, 1,130 are under that rule.

Both lists have items. By the method's table, the relation is not exact; it is close. And two "almosts" in a row, from product to domain and from domain to system, do not license the word "covered".

Dirce had something to swallow too. Payment slips, letters and reminders are half of her code, and the product does all three better. She had not told anybody that.

### Why both of them were in a hurry
Aurélio wanted to compare suppliers with one ruler. Without a common list, each describes its own product in the words that flatter it, and the credit union has already bought badly that way. His work protects every team, and none of them had ever come to thank him.

Dirce wanted not to be the last to know. She deals with families in a bad year, and she watched that part of the work vanish inside a label.

Beth Bechky studied engineers, technicians and assemblers in a manufacturing firm, around two objects: the drawings and the machines. They served to solve problems between the groups. They also served for something else: having authority over the drawing reinforced or redistributed **whose** each task was, and how legitimate each group's work appeared [@bechky2003]. We read the abstract. The step from an engineering drawing to a column in an inventory is ours, and it helps to explain why a wrong label hurt more than a typing error would. **Whoever applies the label describes the system and, without meaning to, says who can be replaced.**

### Who signs the relation
Letting each team label itself would give a house where everything is unique and nothing can be compared. Leaving it to Aurélio gives speed, and what has recently happened. They agree on the following:

- every label used in a buying decision carries two signatures, from whoever looks after the vocabulary and whoever looks after the piece;
- if the two disagree, both versions are shown, and the decision waits for a conversation with a date;
- a label with one signature may stay in the inventory, and may not go on a slide that decides something.

Doing this for 48 systems would take 48 hours, at half an hour from two people on each. They do it for the nine in the negotiation, in 9 hours. The result: five exact, three close and one that was a confusion of names.

The meeting with the suppliers slips by eight days, and a discount of 40,000 reais expires. Aurélio takes that bill to the board along with the correction, and says that the mistake in the column was his. The other 39 systems still carry one signature, and one day somebody will forget the rule and put one of them on a slide.

::: exercicio Rewrite the column heading
The column said "covered by the product". You have five exact relations, three close ones and one doubt. Write the new heading and the footnote, in four sentences at most, for a board that reads the page in thirty seconds.
:::
::: solucao
One version. Heading: "What the product can replace: 5 yes, 3 in part, 1 under study". Note: "In part means that something we use is missing. In debt renegotiation, what is missing is due dates set by the harvest, which apply to 1,130 contracts in a drought year. Each line was checked by architecture and by the team responsible, on 14 May. The version presented in April said 9, and it was wrong."

**Marking, from 0 to 5.** The heading already carries the split, without leaning on the note (1). "In part" comes with the consequence for a member of the credit union, and not with the name of the relation (1). Says who checked it and when (1). Corrects in public what was public (1). Does not use the note to defend either side (1).
:::

**One step up.** A principal looks after the "relation" column more than the "domain" column, because that is where an "almost" becomes a "yes". A director notices what her own question did: asking, in two weeks, for "a list of what the product covers" produces a list, with or without the teams. The deadline had chosen who would be heard before Aurélio opened the spreadsheet.

## Generate the drawing or draw the inventory
If the views have to agree, why not update one from the other, in both directions? Databases call this the view update problem. Nathan Foster and colleagues studied it with an object that, by a happy coincidence, they named a *lens*: a pair of functions. One, *get*, takes the view from the source. The other, *put*, receives the changed view **and the old source**, and returns the new source [@foster2007, p. 6].

Two laws say when the pair behaves well. If nobody touched the view, the source comes back the same. And whatever was changed in the view shows up when it is taken again:

$$ \text{put}(\text{get}(s), s) = s \qquad\qquad \text{get}(\text{put}(v, s)) = v $$

```python rodar
inventory = {
    "service": {"context": "Payments", "domain": "Payment Order", "reads": []},
    "runner": {"context": "Payments", "domain": "Payment Execution", "reads": ["database"]},
    "database": {"context": "Payments", "domain": "Payment Order", "reads": []},
}


def view(inventory):
    return {name: piece["context"] for name, piece in inventory.items()}


def put_back(drawing, inventory):
    empty = {"domain": "?", "reads": []}
    return {n: {**inventory.get(n, empty), "context": c} for n, c in drawing.items()}


print("untouched, it comes back the same:", put_back(view(inventory), inventory) == inventory)
drawing = {**view(inventory), "dashboard": "Platform"}
new = put_back(drawing, inventory)
print("the change shows:", view(new) == drawing)
print("what the drawing does not know:", new["dashboard"])
print("without the old inventory:", put_back(view(inventory), {})["runner"])
```

Both laws hold for our pair. The last two lines show the limit. The new dashboard came in with no domain and no links, because the drawing has nowhere to say so. And, without the old inventory, the runner lost everything we knew about it.

::: teorema What forgets cannot rebuild
If a view *get* gives the same result for two different sources, then there is no *put* function that depends on the view alone and satisfies the first law.
:::

::: demonstracao
Suppose there is a $u$ with $u(\text{get}(s)) = s$ for every source $s$. Take $s_1 \ne s_2$ with $\text{get}(s_1) = \text{get}(s_2)$. Applying $u$ to both sides, $s_1 = u(\text{get}(s_1)) = u(\text{get}(s_2)) = s_2$. A contradiction.
:::

The result is short and settles a team argument. Every useful drawing forgets something; that is what it is for. So **the drawing cannot be the source of truth about what it leaves out.** The safe path goes from the inventory to the drawings. If you prefer to edit the drawing, you need a tool that keeps the rest behind it.

## Rules that check themselves
The revision of the standard discussed by Boucké provided for correspondence rules between viewpoints, with an example that works as a template: every software component executes on at least one platform [@boucke2008, p. 77]. Yanja Dajsuren and colleagues wrote rules like this for the automotive industry, in a tool that checks them [@dajsuren2014, p. 1]. For the bank, five rules fit in one query.

```sql rodar
create table pieces (piece text, context text, domain text, release text);
insert into pieces values
  ('payment service', 'Payments', 'Payment Order',   '13'),
  ('fraud reader',    'Fraud',    null,              null),
  ('old robot',       null,       null,              null),
  ('dashboard',       'Platform', 'not applicable',  null),
  ('statement',       'Accounts', 'Current Account', null);
create table running (piece text);
insert into running values ('payment service'), ('fraud reader'), ('old robot'),
                           ('dashboard'), ('nightly spreadsheet');

select 'no context' as rule, piece from pieces where context is null
union all select 'domain left blank', piece from pieces where domain is null
union all select 'domain without release', piece from pieces
  where domain <> 'not applicable' and release is null
union all select 'drawn but not running', piece from pieces anti join running using (piece)
union all select 'running but not drawn', piece from running anti join pieces using (piece)
order by rule, piece;
```

Notice the difference between two kinds of finding. Burak Uzun, in a thesis on conformance between architecture and code, uses two names: **absence**, when what was planned does not exist, and **divergence**, when something exists that was not planned [@uzun2021, p. 15]. "Statement" is in the diagram and does not run: absence. The "nightly spreadsheet" runs and nobody drew it: divergence. The second tends to be the more dangerous, because anyone who consults only the diagram will never ask about it.

## How much contradiction to tolerate
The rules above find six problems. Do you have to empty the list before moving on? Steve Easterbrook, Anthony Finkelstein, Jeff Kramer and Bashar Nuseibeh argued that you do not. Keeping everything consistent all the time is an unnecessary burden, and it may force decisions too early. They propose checking relations one by one, at chosen moments, and *managing* what does not match [@easterbrook1994, p. 1-2].

Managing is different from ignoring. A managed contradiction has a record, a person responsible and a date. "Domain left blank on the fraud reader, with Rui, until March" is acceptable. The same blank field, with nobody attached, is a doubt that someone will have to rediscover. It is the logic of [aula:dividaregistro] applied to drawings.

# quebre
## Five mix-ups and how to recognise them
- **Domain as a C4 box.** The diagram has a box called "Party Reference Data Directory", and nobody can say where it runs. A domain is a capability, and not a program.
- **Context as a folder.** Three teams change the same context "because it is in the same repository". Without someone who decides what the words mean, the boundary is decoration.
- **Industry map as organisation chart.** A department is created for each domain. The map is one arrangement among many possible ones, as BIAN itself says, and it changes with the releases. The subject continues in [aula:areabian].
- **Container as context.** The database and the service become "two contexts" because they are in separate boxes. In this lesson's example, they are two pieces of the same model.
- **Label without a release.** "Payment Order" written in 2025 and read in 2027 may point to different things. Without the release, there is no way to know which definition the person read.

## The drawing that wants to be everything
Kruchten opened his 1995 article with a complaint that is still current. In many architecture drawings, nobody can tell whether the boxes are running programs, chunks of source code, computers or logical groupings, or whether the arrows are dependencies, control or data. Usually it is a little of each [@kruchten1995, p. 1]. Putting domain, context and container on the same sheet, with identical boxes, recreates the problem under new names.

A one-minute test: point at a box and ask "if I switch this off, what stops?". If the answer is "you cannot switch that off", it is a capability or a boundary, and not a piece. One lens can appear *on top of* another, like the context frame and the purple label in this lesson's diagram. What does not work is a box whose type nobody can name.

## What was measured about C4 in practice
Robbert Jongeling and colleagues followed an embedded systems company two years after it adopted C4. Of about 150 engineers, 48 answered. The benefits most often mentioned were the organisation of the documentation and its closeness to the code [@jongeling2025, p. 1, 8, 11]. Three findings matter to this lesson:

- About a third never look at the context and container diagrams. Use is concentrated at the lower levels [@jongeling2025, p. 10]. The higher diagrams were useful for talking to people who do not program [@jongeling2025, p. 7].
- Checking the drawing against the code remained manual, in reviews [@jongeling2025, p. 7].
- One person reports that each team interprets C4 in its own way, with uneven quality [@jongeling2025, p. 13].

The last point is repeated elsewhere. Jānis Grabis and Jānis Kampars, from Riga Technical University, analysed the diagrams of three projects and saw large variations. The way each project was organised influenced how they looked, and the authors conclude that guidance on using the method is lacking [@grabis2025, p. 6-7]. Giving everyone the same notation does not guarantee that everyone draws the same thing.

::: limite How far these studies go
The first is an account from one company, in a field for which the author of C4 says the model is perhaps less suited [@c4faq]. About 30% answered, and those who did may hold stronger opinions than those who did not. The second analyses documents, and not effects. Neither compares teams with and without C4.
:::

## What is known about combining views
Antonio Cicchetti, Federico Ciccozzi and Alfonso Pierantonio started from more than 8,600 records and analysed 40 studies on modelling with several views. They found terms with no agreement, proposals not evaluated in industrial settings and little support for keeping the *meaning* consistent between views [@cicchetti2019]. The last gap is our case. A tool checks that the "domain" field is filled in. It does not check that it is right.

On the BIAN side, we found little independent research. Sabah Al-Fedaghi and Mousa Alsulaimi, for example, discuss the notation and propose another way of representing the processes [@alfedaghi2018]. We did not find, in this search, a study that measures whether a bank that labels its systems with BIAN integrates or changes suppliers with less effort. The association publishes success stories, and it is an interested party. Treat the benefit as a reasonable hypothesis, to be tested in your case.

The closest evidence we found comes from a relative: reference architectures, which bring ready-made pieces as well as names. Silverio Martínez-Fernández and colleagues heard 28 people from nine projects at a consultancy, at least two of them in banks. For 82%, the cost of development fell. For 63%, the difficulty was the learning curve. And 22% mentioned something that recalls our swapped key: when the reference does not yet offer what the application needs, work stops and waits for it [@martinez2017, p. 6-10]. These are perceptions, from a company that sells this service, and no saving was measured there. Carrying this over to a vocabulary, which brings no ready-made piece at all, calls for double caution.

There is a related account of DDD in a large company. In a dissertation at the Technical University of Munich, Christina Schimpfle designed and tried out, with three teams at an insurer, a way of using DDD in an agile organisation. Those in charge of architecture keep the overview and moderate the workshops [@schimpfle2017, p. 123]. The link between the views, there, is a *person*, and not a document.

# agora
## Exercises
::: exercicio Which lens answers
For each question, name the lens and what it cannot say: (a) "if the customer database stops, what else stops?"; (b) "who approves changing what we call an active customer?"; (c) "does this supplier's product cover the same ground as our collateral system?".
:::
::: solucao
(a) C4, at container level: the arrows show who depends on the database. It does not say which business activity is affected; for that, add the domain label. (b) DDD: the team of the context in which "active customer" is defined. It does not say where the rule is programmed. (c) BIAN, as a common language: find the domain on both sides and compare the definitions. It does not say whether the product works well, or whether it fits your boundary.
:::

::: exercicio Store or work out
An inventory has the columns piece, context, team and cost centre. Each context has one team, and each team has one cost centre. (a) Which columns should stay in the table of pieces? (b) A context comes to be shared by two teams. What changes?
:::
::: solucao
(a) Only piece and context. The team is determined by the context, and the cost centre by the team; each goes in its own table. If they were repeated on each piece, a change of team would mean altering many rows, and one forgotten row would create a contradiction.

(b) The context no longer determines the team, and the team column goes back to the piece. Before changing the table, question the fact. Two teams in one context mean two authorities over the same model. Perhaps there are two contexts, and the table is showing you that.
:::

::: exercicio Which relation is this
Classify as exact, close, broader or related, from the point of view of the industry domain in relation to your context: (a) the domain covers payments by people and by companies, and your context deals only with people; (b) the definitions coincide, exceptions included; (c) the domain is about issuing cards, and your context is about disputing purchases made with them.
:::
::: solucao
(a) Broader: everything your context does is in the domain, which has more. (b) Exact. Record the release and who compared them, because it is the only relation that can be chained. (c) Related: there is a link, and neither contains the other. Marking (c) as "close" would make a search for card issuing bring up the wrong system.
:::

::: exercicio Determining can be chained
Prove that, if lens $f$ determines $g$ and $g$ determines $h$, then $f$ determines $h$. Then show with an example that "$f$ does not determine $g$ and $g$ does not determine $h$" lets you conclude nothing about $f$ and $h$.
:::
::: solucao
Let $p$ and $q$ have $f(p) = f(q)$. As $f$ determines $g$, we have $g(p) = g(q)$. As $g$ determines $h$, we have $h(p) = h(q)$. So $f$ determines $h$.

For the second part, take four pieces with $f = (1,1,2,2)$ and $g = (a,b,a,b)$. Then $f$ does not determine $g$, and $g$ does not determine $f$. Choosing $h = f$, lens $g$ does not determine $h$, and $f$ does. Choosing $h = (x,y,y,x)$, lens $g$ does not determine $h$, and neither does $f$. The two assumptions are the same, with opposite conclusions.
:::

::: exercicio How many combinations exist (qualifying level)
One lens uses $a$ labels and another uses $b$, all of them in use. Let $n$ be the number of pairs of labels that appear together on some piece. (a) Prove that $\max(a, b) \le n \le ab$. (b) Prove that $n = a$ if and only if the first lens determines the second. (c) Explain what $n$ close to $ab$ says about how the systems are divided.
:::
::: solucao
(a) Each of the $a$ labels of the first lens is in use, so it appears in at least one pair, and pairs with a different first label are different. So $n \ge a$. For the same reason, $n \ge b$. And there are at most $ab$ possible pairs.

(b) Let $n_i \ge 1$ be the number of pairs whose first label is $i$. Then $n = \sum_{i=1}^{a} n_i$. We have $n = a$ if and only if every $n_i = 1$, that is, if each label of the first lens appears with a single label of the second. That is the definition of determining.

(c) Almost every combination occurs: almost every context touches almost every domain. This may indicate that the contexts were divided by another criterion, such as technology or channel, or that the labels were applied carelessly. The number does not tell the two apart. It says where a conversation is worth having.
:::

## A small research plan
**Question.** Do two people who label the same systems, without talking, choose the same labels?

**Method.** Set aside 20 pieces. Ask two people who know the systems to write down the context and the BIAN domain, with the relation (exact, close, broader). Work out the agreement, discounting chance, with the kappa coefficient. Then bring the two together and record the reason for each difference.

**What to expect.** More agreement on context than on domain, if contexts are used day to day. The opposite would be a discovery: the boundary exists on paper and not in conversation.

**Threats.** Twenty pieces give a rough estimate. Two people from the same team share the same misunderstandings. And whoever labelled the first time will defend the label the second time.

# lembrar
## What is still debated
::: debate One central model or several descriptions
One tradition asks for a single repository from which all views are taken. The *ViewPoints* group saw a bottleneck in that and preferred separate descriptions, with rules between them [@easterbrook1994, p. 1]. This lesson's theorem gives an argument to each side. Generating drawings from an inventory avoids contradictions. And no inventory contains what a view has not yet asked for.

The position this lesson defends: a **small** common inventory, with piece, context and the relations written down, and freedom in the rest. The more compulsory fields there are, the more fields get filled in without thinking.
:::

::: debate Start from the industry or from the team
Starting from BIAN gives you a ready list and the risk of designing a generic bank. Starting from the contexts gives you a fit with what exists and the risk of inventing names the market does not recognise. Either order can work if the second lens is allowed to *correct* the first. The combination with the TOGAF method is in [aula:bianlimite].
:::

## Open problems
::: aberto Checking meaning
The review by Cicchetti and colleagues points out the lack of support for consistent meaning between views, and notes that the community does not appear to treat it as a priority [@cicchetti2019]. **How to investigate:** gather labels made by specialists, with their justification, and measure how often an automatic classifier is right when it uses the *definitions*, and not the names. **Threat:** definitions by the same author resemble each other, and the score may come from style. **What would change this lesson:** a method with a high score on changes of release. Our test with names got one right in five.
:::

::: aberto What the industry vocabulary improves
The effect of the label has yet to be measured. **Question:** when changing suppliers, do projects with recorded domains take less time to define the scope? **Method:** compare projects at the same bank, before and after adoption. **Threat:** adoption usually comes with a new architecture team, and the effect may be theirs.
:::

::: aberto Drawings nobody opens
In Jongeling's study, a third of the people do not look at the higher levels [@jongeling2025, p. 10]. Is that waste, or do the drawings serve another audience? **How to investigate:** record who opens each drawing and with which question, for three months. **Threat:** knowing that there is a record changes behaviour.
:::

## Three sentences to take away
The industry gives names, the team gives boundaries, the drawing shows what runs. The link between them is a written decision, with a relation, a release and an author. Every drawing forgets something, and so the source of truth lives outside it.
