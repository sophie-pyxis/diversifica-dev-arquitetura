# ideia
## Four words that look like levels and answer different questions
The Sabiá group's sheet goes down like a staircase: client, company code, plant, storage location. The shape misleads a little. Each step answers a question of a different nature.

| Unit | Question | Who has the authority to answer |
|---|---|---|
| Client | Which data are real, and which are for training? | whoever runs the system |
| Company code | Who publishes financial statements? | the articles of association and accounting |
| Plant | Where do we store, make, plan and value things? | operations, together with accounting |
| Storage location | In which part of the place is the thing? | the people who walk the aisle |

SAP's documentation uses these roles. The company code meets the legal and tax requirements for reporting. The plant divides the group by production, purchasing, maintenance and planning. The storage location divides the plant where the stock physically sits [@sapestrutura]. The client is a unit with master records and tables of its own, which in business terms corresponds to a group [@sapfi].

A mistake in structure is often a mistake of **authority**: somebody answered a question that belonged to someone else. In Caruaru, a technician answered "whose shop is it?" by copying a configuration. The copy worked, the answer was wrong, and nothing on the screen told the two apart.

::: definicao The organisational structure of the system
It is the set of units, and of links between them, that decides for each posting **which report it reaches and which rule governs it**.

One part of it is a tree, in which each unit belongs to a single one above: plant and company code, sales organisation and company code. Another part is a network, in which many connect to many: plants and channels, purchasing organisations and plants.

The definition is this lesson's own. The links of each kind come from the documentation [@sapestrutura].
:::

## Words betray the people who translate them
Half the mistakes in structure begin in conversation, because the system's names already meant something else outside.

| In the system | In Portuguese | What people hear by mistake |
|---|---|---|
| client | *mandante* | the customer who buys |
| company code | *empresa* | the whole group, or the brand |
| plant | *centro* | a factory, or a cost centre |
| storage location | *depósito* | an entire warehouse building |
| controlling area | *área de contabilidade de custos* | a department |
| division | *setor de atividade* | a directorate |

The last row is treacherous. In the system, the division stands for a group of materials or services [@sapestrutura]. A director who hears "let's create a division" imagines posts, a budget and an office. The technical team imagines a two-character code.

The defence is cheap: at the first meeting, ban the system's words for ten minutes. Ask for places, owners and things. Translate afterwards, on the board, with everyone watching. It is also what makes the meeting possible for someone who has never seen the screen, and that person is often the one who knows whose shed it is.

## A storage location's address has two parts
Two of Sabiá's plants may each have a storage location called SHOP. They are two places. Today's documentation puts it in a curious way: a storage location can be assigned to several plants, and **each combination** of plant and storage location is a separate physical unit [@sapestrutura].

The documentation of more than twenty years ago said that each storage location belongs to one plant only [@sap46centro]. Do they contradict each other? Not by much. The old one speaks of the place, the new one speaks of the code. What both support is the rule for anyone who writes queries: **the storage location's code identifies nothing by itself**. The key is the pair.

The same holds further up. The plant's number is unique within the client [@sap46centro], so plant 1100 in training and plant 1100 in production are different things. [aula:sapdados] shows how far a join goes wrong when somebody forgets that column, and who filters it for you.

## The tree has a reason, and it is older than computers
Why does almost every business system draw the world as boxes inside boxes? Herbert Simon gave an answer in 1962. In many complex systems, the parts interact **a lot inside** each block and **little between** blocks. He called them nearly decomposable. In the short run, each block behaves almost on its own; in the long run, only the aggregate of the others matters [@simon1962, p. 474].

It is a good description of a plant. The stock in Tatuí changes a hundred times a day without Recife needing to know. Once a month, Recife needs to know one number.

Simon warned about the limit in the same text. In human organisations, the formal hierarchy exists only on paper; the flesh-and-blood one has many relations besides the lines of authority [@simon1962, p. 468]. The Thursday choir, in our analogy, is one of them. **The system's structure needs a tree where money is added up, and a network where work happens.** Anyone who tries to put everything into the tree ends up with a plant for every habit.

## Joining up and standardising are two decisions, and the structure shows both
Jeanne Ross, Peter Weill and David Robertson proposed a question that comes before any company code: how much do the units need to **share data**, and how much do they need to **work the same way**? They are two questions. The answers give four ways of operating [@ross2006, p. 27 to 29].

For the Sabiá group:

- They share little and work differently. The factory and the shop could have different owners. There is hardly a reason for a single system.
- They share a lot and work differently. The guitar is the same, the way of handling it is another. This asks for common master records and separate plants.
- They share little and work alike. Six similar shops that exchange nothing. This asks for a **model plant** copied six times.
- They share a lot and work alike. This asks for one process and almost no exceptions.

The authors observe that integrating forces people to agree on definitions, and give the example of the word *sale*: does it happen at the contract, at the payment or at the delivery? [@ross2006, p. 28]. It is Abel's question about how many guitars there are, one floor up.

The book offers company cases and the authors' framework; it is not an experiment. Thomas Gattiker and Dale Goodhue tested a related idea with a questionnaire in **111 plants**. The result supported the prediction: an ERP fits better when the units depend heavily on one another and differ little from one another [@gattiker2005]. We read the abstract, which doesn't give the size of the effect.

So the question "how many plants?" comes too early. Before it: *what does one unit need to know about the other, and how much of their work is really different?*

## What stays with the neighbouring lessons
[aula:sapmapa] identifies the system. [aula:sapdados] opens the tables for the order and the posting. [aula:pontaponta] follows the documents. [aula:protheusfilial] tells how another ERP solves the same question with branches. [aula:conway] discusses why systems copy the organisation of the people who build them. Here there is one subject: **which unit receives the posting, and who decided that**.

# imagine
## Where the school helps and where it gets in the way
The analogy is right about the cello. Changing cupboard doesn't touch the accounts; changing school does. And it is right about the choir, which crosses the buildings without being one of them.

It misleads in three ways.

**The cello has a single price.** In Sabiá's life, the same guitar may be worth £800 in one building and another figure in the next, because each plant keeps its own average. Taking an instrument from one building to another **of the same school** also leaves a trace in the accounts. The "Watch it unfold" part does that sum.

**The school and the address coincide.** In Brazil there is a third thing between the company and the building: the **establishment**, a site with a registration of its own. In the company registration number, the CNPJ, the first eight characters say whose it is; the next four say which site it is [@receita2026, questions 21 and 23]. School A may have three addresses and a single balance sheet. The tax office wants to know about all three.

**Nobody gains from the floor plan.** At school, how the cupboards are divided is neutral. In a company, the box in which your work appears decides whether it is seen. A shop that makes a profit inside a plant that makes a loss is invisible. That is why discussions about codes heat up without anyone saying why.

# preveja
## "Inside the same company nothing happens" is almost true
The sheet in the short part has two movements, and only the second changes Manufacturing's balance sheet. Many people take from this a rule that is too broad: *inside the company, accounting doesn't see it*.

Change the example. Twenty sets of strings leave the Recife shop and go to the Olinda workshop. Both belong to Sabiá Retail, and each is a plant. What do you predict?

The company's total doesn't change. But SAP records it: when the two plants are different valuation areas, the issue also creates an **accounting document**, valued at the price of the plant that sends. And the price at the plant that receives may change, if it works with an average price [@saptransf].

The good rule looks at the unit in which value is measured, and not at the company: **the accounting document is born when the movement crosses a valuation area**. The area can be the plant or the whole company code. SAP has recommended the plant for decades [@sap46centro], and requires the plant when production planning or product costing is used [@sapestrutura].

| Movement | Does it change the company's balance sheet? | Does it create an accounting document? |
|---|---|---|
| ASSM to DONE, in plant 1100 | no | no |
| Recife to Olinda, two of Retail's plants | not in the total | yes, if value is measured per plant |
| Tatuí to Recife, two companies | yes, in both | yes, in both |

## The sum of the channels isn't the stock
Second prediction. Kehinde counts by channel: the shop is served from Recife, the internet from Recife and Tatuí, export from Tatuí. Abel has 900 guitars. He adds up the guitars available to each channel. What does he get?

```sql rodar
create table stock (plant text, guitars int);
insert into stock values ('1100', 650), ('2100', 250);

create table serves (channel text, plant text);
insert into serves values
  ('shop', '2100'), ('internet', '2100'),
  ('internet', '1100'), ('export', '1100');

select coalesce(channel, 'SUM OF CHANNELS') as channel,
       sum(guitars) as guitars
from serves join stock using (plant)
group by rollup (channel)
order by grouping(channel), channel;
```

```svg alt="Tatuí, with 650, connects to internet and export; Recife, with 250, connects to shop and internet. The plants add up to 900 and the channels to 1,800" legenda="Count how many lines leave each plant. There are two from each, and that is why the sum on the right doubles."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M118 182L270 52" stroke="#34d399" stroke-width="4"/><rect x="272" y="30" width="114" height="44" rx="6" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="329" y="49" font-size="15" fill="#e6edf3" text-anchor="middle">shop</text><text x="329" y="68" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">250</text><path d="M118 92L270 118" stroke="#6aaeff" stroke-width="4"/><path d="M118 182L270 118" stroke="#34d399" stroke-width="4"/><rect x="272" y="96" width="114" height="44" rx="6" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="329" y="115" font-size="15" fill="#e6edf3" text-anchor="middle">internet</text><text x="329" y="134" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">900</text><path d="M118 92L270 184" stroke="#6aaeff" stroke-width="4"/><rect x="272" y="162" width="114" height="44" rx="6" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="329" y="181" font-size="15" fill="#e6edf3" text-anchor="middle">export</text><text x="329" y="200" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">650</text><rect x="14" y="72" width="104" height="48" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66" y="92" font-size="15" fill="#e6edf3" text-anchor="middle">Tatuí</text><text x="66" y="112" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">650</text><rect x="14" y="162" width="104" height="48" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="66" y="182" font-size="15" fill="#e6edf3" text-anchor="middle">Recife</text><text x="66" y="202" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">250</text><text x="66" y="240" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sum 900</text><text x="329" y="240" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">sum 1,800</text></svg>
```

He gets 1,800, twice as many, and **every row is right**. The internet really can sell all 900. The shop can sell the 250. The same guitars appear in more than one row, because the link between plant and channel is many to many: the documentation allows a plant to serve several combinations of sales organisation and channel [@sap46centro].

The theory of analytical databases has names for this. A hierarchy is **non-strict** when an item belongs to more than one group. It is **incomplete** when some item belongs to no group. Both spoil sums [@kit2012, p. 2 of the file]. In the "Line by line" part there is a short proof of when the sum can be trusted.

Notice that nothing failed. There is no error, no red row, no absurd number. The double stands out only because you knew the answer.

## The most expensive prediction: "we'll change that later"
Creating a plant takes 15 days in Sabiá's case, and it seems natural to suppose that changing its company would take another 15. What can be checked points the other way. SAP keeps a support note for the single question "how do I move a plant to a different company code". The text of the solution is closed to customers. The keywords are public: open document, material valuation, inconsistency, deletion, workaround [@sapkba1595808].

The words show you the size of the matter. The plant has gathered a history: valued stock, open orders, costs. Changing the owner means deciding what to do with all of it. We found no study that measures this cost, and we won't invent a number. The rule that remains is about order: **the question "whose is it?" is free before the first posting, and never again**.

# rodar
## Olinda's average changes without anyone buying anything
Go back to the strings. Recife has 100 sets, bought at £50 on average. Olinda bought 20 in a hurry, at £80. Recife sends 20 sets to Olinda.

```python rodar
recife = {"sets": 100, "value": 5000}
olinda = {"sets": 20, "value": 1600}


def average(plant):
    return plant["value"] / plant["sets"]


def total():
    return recife["value"] + olinda["value"]


print("before:", average(recife), average(olinda), total())

value = 20 * average(recife)
recife["sets"] -= 20
recife["value"] -= value
olinda["sets"] += 20
olinda["value"] += value
print("after: ", average(recife), average(olinda), total())

single = total() / (recife["sets"] + olinda["sets"])
separate = 10 * average(recife) + 10 * average(olinda)
print("cost of selling 10 in each place:")
print("  two plants:", separate, "| one plant:", 20 * single)
```

The company's total stayed at £6,600. Recife's average didn't change, because the sender takes out at its own price. Olinda's fell from £80 to £65. Next month the workshop will look more efficient, and nobody negotiated better with the supplier.

The program's last line shows what you lose and gain by joining the two places in one plant. Selling ten sets in each costs £1,150 with separate averages and £1,100 with a single one. The £50 difference doesn't vanish: it stays in the stock left over, and appears when that is sold. **The design changed the month in which the cost shows up.**

So "how much does the workshop cost?" depends on a decision taken before the workshop existed. Suely needs to know that when she compares Olinda with Recife. A good report shows, beside the average, the quantity that arrived by transfer.

## The price between the two companies moves the profit around
Now the movement that crosses the border. Tatuí makes guitars at £800 and sends 50 to Retail. The shop sells 20 to customers, at £1,500 each. What price does Manufacturing charge Retail?

The program tries three. It leaves out taxes, freight and the shop's expenses.

```python rodar
COST, SALE = 800, 1500
SENT, SOLD = 50, 20
UNSOLD = SENT - SOLD

print("price  Manufacturing  Retail    sum  unsold   group")
for price in (800, 1000, 1200):
    factory = SENT * (price - COST)
    retail = SOLD * (SALE - price)
    unsold = UNSOLD * (price - COST)
    total = factory + retail
    print(f"{price:>5}{factory:>15}{retail:>8}{total:>7}{unsold:>8}{total - unsold:>8}")
```

```svg alt="Three profit columns by internal price: at £800, only Retail earns 14; at £1,000, ten each; at £1,200, Manufacturing earns 20 and Retail 6. The group line stays at 14" legenda="Compare the height of the columns with the dashed line. Whatever rises above it is profit on guitars that have not left the group yet. The figures are invented."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="70" y="109.2" width="56" height="86.8" rx="6" fill="#34d399"/><text x="98" y="157.6" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">14</text><text x="98" y="218" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">£800</text><rect x="188" y="134" width="56" height="62" rx="6" fill="#34d399"/><text x="216" y="170" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">10</text><rect x="188" y="70" width="56" height="62" rx="6" fill="#6aaeff"/><text x="216" y="92" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">10</text><text x="216" y="218" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">£1,000</text><rect x="306" y="158.8" width="56" height="37.2" rx="6" fill="#34d399"/><text x="334" y="182.4" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">6</text><rect x="306" y="32.8" width="56" height="124" rx="6" fill="#6aaeff"/><text x="334" y="54.8" font-size="16" fill="#0b1220" text-anchor="middle" font-weight="700">20</text><text x="334" y="218" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">£1,200</text><path d="M40 109.2H384" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="200" y="20" font-size="15" fill="#a9b7c6" text-anchor="middle">profit in the month, in thousands</text><text x="36" y="114.2" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">14</text><rect x="20" y="236" width="16" height="16" rx="6" fill="#6aaeff"/><text x="42" y="250" font-size="15" fill="#e6edf3" text-anchor="start">Manufacturing</text><rect x="162" y="236" width="16" height="16" rx="6" fill="#34d399"/><text x="184" y="250" font-size="15" fill="#e6edf3" text-anchor="start">Retail</text><path d="M270 244H296" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="302" y="250" font-size="15" fill="#e6edf3" text-anchor="start">group</text></svg>
```

Read the rows. The sum of the two profits **goes up** when the internal price goes up: £14,000, £20,000, £26,000. The group didn't sell one more guitar. The difference is in the *unsold* column: it is the profit that Manufacturing has already counted on the 30 guitars that are still on its sister's shelf.

The Brazilian accounting standard, like the international one it follows, orders that piece to be removed when the group's accounts are put together. Revenue, expenses and results of transactions between companies in the group that are still in assets, such as stock, are eliminated in full [@cpc36, item B86(c)]. Once they are, the last column gives £14,000 at any price.

Two facts follow. **The group is indifferent to the internal price. The two managers aren't.** Between £800 and £1,200, Manufacturing goes from zero to £20,000, and Retail falls from £14,000 to £6,000. A decision about a master record, taken by someone who isn't even in the room, chooses who celebrates at the end of the month.

### The internal price also decides which sales happen
The model above hides one thing: it assumes the shop sells 20 guitars whatever happens. Change that.

A state school offers £1,100 a guitar, to buy ten. For the group, each one costs £800: £300 is left over, and the deal is good. For Retail, at an internal price of £1,200, each guitar makes a **loss of £100**. Rosângela, who runs the shops, turns it down. She did the right thing with the number she was given, and the group lost £3,000.

The economist Jack Hirshleifer dealt with this problem in 1956 and argued, in a world without taxes, for an internal price equal to the cost of producing one more unit. So say Tim Baldenius, Nahum Melumad and Stefan Reichelstein, who took up the question again with different taxes for each division. In their model, using the market price between divisions may **cut internal trade too much**, and an internal discount improves the result. Forcing the same price to serve both the tax office and management has a cost [@baldenius2003, p. 1 to 3 and abstract].

And in Brazil? Aloísio Grunow asked the country's largest manufacturers. Of the 73 that said they used an internal transfer price, 38 answered the full questionnaire [@grunow2006, p. 96]. Most started from cost and from the market. His conclusion: that price, in the way it was set, didn't motivate managers to use the company's own product, and charging too much or too little **distorts each area's result** [@grunow2006, abstract]. The survey is from 2006, and about half did not answer.

Great care is needed in Brazil: between companies, the price on the tax document has fiscal effects, and the management view doesn't authorise anyone to touch it. The price on the document is set by accounting together with the tax team. What architecture can offer is a **second label** on the posting, with the factory cost, so that management sees the £300 that the document hides.

## The same goods, three paths on the tax document
Iolanda puts a map on the table: Tatuí belongs to Manufacturing; Recife, Olinda and Caruaru belong to Retail, three addresses whose registration starts the same way. She asks Abel not to confuse the **company** with the **site**.

Sending guitars from Tatuí to Recife is an operation between two companies. Sending strings from Recife to Olinda is a transfer between sites of the same owner. A Brazilian law of 2023 says that ICMS, the state tax on goods, doesn't apply to that second movement, and deals with what happens to the credits; it also lets the company choose to treat the transfer as a taxed operation [@lc204, art. 1]. The new consumption taxes go the same way: IBS and CBS don't apply to the transfer, **with an electronic tax document still compulsory** [@lc214, art. 6, II].

So the "tax-free" movement still asks for a document, an address and a record. In the system, somebody has to know which site the thing left, and the plant alone may not say. For countries where each address reports to the tax office, SAP's documentation describes a unit of its own, the *business place*; the example we opened is Thailand's [@saplocal]. In the Brazilian configuration, ask the person from the tax team which unit carries the registration.

This part reads the law for the purposes of design, and is not tax advice. Tax rules have dates: [aula:ibscbs] looks after that.

# linhas
## Line 1: the client separates data, and doesn't separate risk
Inside client 300 is the whole group. Client 900 is for training. Master records don't pass from one to the other, and a person logs on to one client at a time [@sapfi].

The data wall is a good one, and it has a door. SAP's programming language filters the current client without being asked, and it also has commands to choose another one or to switch the filter off [@abapcliente]. The filter protects against mistakes, and not against someone who has permission to program. If two **competing** groups think of sharing a system because "each will have its own client", the conversation has to include who runs it, who programs it and what happens when the two want to upgrade in different weeks. [aula:sapmapa] deals with that date.

A useful question for Sabiá: why not put Manufacturing and Retail in separate clients? Because then the guitar that leaves one and enters the other would cross two worlds, with the product recorded twice and no shared view of costs. **The client is too thick a wall for dividing people who work together.**

## Lines 2 and 3: a plant belongs to one company code, and that is a choice made by the people who built the product
"A plant can only belong to one company code" sounds like a law of nature. Outside, there are sheds shared by two firms. The system solves it by creating **two plants at the same address**.

The choice buys a guarantee. If each plant points to a single company code, the question "on which balance sheet does this stock fall?" always has one answer. You can prove that the sums close.

::: teorema When the sum of the parts is the whole
Let $E$ be the set of stocks, each with a value $v(e)$, and let $G$ be a set of groups. Call $n(e)$ the number of groups to which $e$ belongs. Then
$$ \sum_{g \in G} \; \sum_{e \in g} v(e) = \sum_{e \in E} n(e)\, v(e) $$
The sum of the groups equals the total, for any values at all, if and only if $n(e) = 1$ for every $e$.
:::

::: demonstracao
On the left-hand side, each stock $e$ contributes $v(e)$ once for each group in which it appears, that is, $n(e)$ times. This gives the equality.

If $n(e) = 1$ always, the right-hand side is the total. For the converse, suppose that some $e_0$ has $n(e_0) \ne 1$. Give it the value 1 and the others zero. The total is 1, and the sum of the groups is $n(e_0)$, different from 1. So the equality fails for some set of values.
:::

Go back to the channels. Tatuí's 650 have $n = 2$, and so do Recife's 250. The sum gives $2 \times 900 = 1{,}800$, as the program showed. **The double wasn't bad luck. It was $n = 2$.**

The proof gives you a test to take to any dashboard: count how many groups each item belongs to. If a 2 appears, that view's total is lying. If a 0 appears, there is stock that nobody is seeing. Do the count before you draw the chart.

## The test that would have found Caruaru
The rule "one plant, one company code" guarantees that there is an answer. It doesn't guarantee that the answer is **right**. Caruaru pointed to a single company code, the wrong one.

There is a piece of data from outside the system to check it against: the site's registration. The root of the CNPJ says whose it is. The query compares what the system believes with what is on paper. The numbers are fictional.

```sql rodar
create table company (code text, root text);
insert into company values
  ('SB10', 'AA.000.001'), ('SB20', 'BB.000.002');

create table plant (code text, place text,
                    company text, cnpj text);
insert into plant values
  ('1100', 'Tatuí',   'SB10', 'AA.000.001/0001'),
  ('2100', 'Recife',  'SB20', 'BB.000.002/0001'),
  ('1200', 'Caruaru', 'SB10', 'BB.000.002/0003'),
  ('2300', 'Olinda',  'SB20', null);

select p.code, p.place, p.company as in_system,
       coalesce(d.code, 'ask') as on_paper
from plant p
left join company d on starts_with(p.cnpj, d.root)
where p.cnpj is null or d.code <> p.company
order by p.code;
```

Caruaru appears with SB10 in the system and SB20 on paper. Olinda appears with a question, because nobody filled in the registration, and an empty field mustn't pass for a right one.

```svg alt="Registration BB.000.002/0003 split into three parts: the root, which says whose it is; the order, which says which site; and the check digits" legenda="Read from left to right. The Caruaru mistake was in the blue part: the root belonged to Retail, and the plant pointed to Manufacturing."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="200" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">fictional registration of a site</text><rect x="16" y="48" width="190" height="54" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="111" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">BB.000.002</text><text x="220" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">/</text><rect x="234" y="48" width="86" height="54" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="277" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">0003</text><text x="330" y="83" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">-</text><rect x="340" y="48" width="46" height="54" rx="6" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="363" y="83" font-size="18" fill="#a9b7c6" text-anchor="middle" font-weight="700">DV</text><path d="M111 104V140M277 104V140M363 104V140" stroke="#94a3b8" stroke-width="2"/><text x="111" y="160" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">root: whose it is</text><text x="111" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">check it against the</text><text x="111" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">system company</text><text x="266" y="160" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">order: which</text><text x="266" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">site it is</text><text x="362" y="160" font-size="15" fill="#a9b7c6" text-anchor="middle">check</text></svg>
```

Three cautions. Compare **text**, and not a number: since July 2026 there have been registrations with letters, also for new branches of old companies [@receita2026, questions 4 and 17]. Run it before opening the plant for postings, and again once a month. And don't correct what it finds on your own: Caruaru's 18 guitars and 12 sales already have effects in accounting and tax, and whoever signs decides on the repair.

## Five rehearsals before you open the door
Reading aloud catches the wrong name. A rehearsal catches the rest. Before you release a new unit, run these five rehearsals in the test environment, and write down what you expect to see **beforehand**.

| Rehearsal in Olinda | What you expect | If something else comes out |
|---|---|---|
| Receive 1 set of strings from a supplier | stock and debt go up in Retail | the plant points to the wrong company code |
| Move it from one storage location to another | nothing in accounting | value is measured at a level nobody expected |
| Receive 1 set from Recife | an accounting document, Retail's total unchanged | the valuation areas aren't the ones agreed |
| Sell 1 repair through the shop channel | revenue in Retail, in the right channel | a sales link is missing |
| Ask for Suely's cost report | Olinda appears separately | the cost label wasn't filled in |

The second rehearsal is the one most likely to be forgotten, because **nothing** is expected to happen. A test whose right result is silence needs somebody to look at the silence.

The whole table fits into an hour. In Caruaru, the first rehearsal would have shown the stock going up in Manufacturing, with one set of strings instead of 18 guitars.

## Line 4: the storage location is cheap, and so it turns into a drawer
Creating a storage location takes a day. Soon there is a storage location called RETURN, another called REPAIR, another called JOHN. Each one solved somebody's problem one afternoon.

The test is to ask what the storage location describes. If it is a **place** you can walk to, it is right. If it is a **state** of the goods, such as returned or blocked, it mixes "where it is" with "how it is", and a returned guitar that stays on the front shelf has no true address. If it is a **person**, someone is asking for responsibility or protection, and that is another conversation.

In the short part's exercise, the returned guitars got a storage location because they sit on a shelf of their own. The shelf exists. If it didn't, the answer would change.

## Is it allowed to measure value by place?
An honest doubt from someone who reads the standard: if the strings are the same, why are they worth £50 in Recife and £65 in Olinda?

The standard on stock accepts weighted average cost and asks for the **same method** for stock of a similar nature and use within the entity. It adds that a difference in location, on its own, doesn't justify using different **methods** [@cpc16, items 25 and 26]. Recife and Olinda use the same method, the average; what changes is the set over which the average is taken. The standard also tells you to include the costs of bringing the stock to its place [@cpc16, item 10], and those vary with the place.

Whether your company may calculate an average per plant, and with what care at closing, is for accounting to answer, and the auditors may want to hear it. For the design, keep the distinction: **changing the method is one thing, changing the set is another**, and the system allows both with the same readiness.

## Line 5: the border between companies is also a border between signatures
When the 50 guitars go to Retail, two people begin to answer for them. One signs that she sold, the other that he bought. If three are missing on arrival, there are two truths until somebody investigates.

The group gains from this, although it looks like bureaucracy. The difference between what one says it sent and the other says it received is an **alarm**. A single company, with two storage locations, would see the same loss as a one-line stock adjustment.

## The company in the system doesn't have to be the company on paper
Abel's rule is "a company code in SAP only for those who publish a balance sheet". It is a good rule, and it isn't the only one that has been taught.

The modelling handbook SAP published in the days of R/3 carried two complete scenarios for the same invented group. In one, a company code was created for **each crossing** of legal company and business unit. The price appears on the page about plants: since each plant belongs to a single company code, the Irish subsidiary went from one plant to three, and the Czech one from one to two [@sap46cenario]. In the other scenario, the business unit was represented by a separate dimension, and fewer plants were enough.

```svg alt="On the left, one firm with three businesses becomes three companies and three plants in the system; on the right, one company, one plant and three labels" legenda="E is a company, C is a plant. The same Irish firm from the old handbook, drawn both ways. On the left, each business has a balance sheet; on the right, each posting carries a mark."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="104" y="26" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">a company per</text><text x="104" y="45" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">crossing</text><text x="300" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">one company</text><text x="300" y="45" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">and a label</text><rect x="14" y="62" width="54" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="41" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E1</text><path d="M41 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="132" width="54" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="41" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C1</text><rect x="76" y="62" width="54" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="103" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E2</text><path d="M103 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="76" y="132" width="54" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="103" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C2</text><rect x="138" y="62" width="54" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="165" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E3</text><path d="M165 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="138" y="132" width="54" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="165" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C3</text><rect x="232" y="62" width="136" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="300" y="87" font-size="15" fill="#e6edf3" text-anchor="middle">E1</text><path d="M300 104V130" stroke="#94a3b8" stroke-width="2.5"/><rect x="232" y="132" width="136" height="40" rx="6" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="300" y="157" font-size="15" fill="#e6edf3" text-anchor="middle">C1</text><circle cx="262" cy="192" r="10" fill="#f472b6"/><circle cx="300" cy="192" r="10" fill="#c084fc"/><circle cx="338" cy="192" r="10" fill="#34d399"/><text x="300" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">3 labels</text><text x="104" y="196" font-size="15" fill="#a9b7c6" text-anchor="middle">3 companies, 3 plants</text><text x="104" y="224" font-size="15" fill="#a9b7c6" text-anchor="middle">for 1 firm on paper</text><path d="M208 56V228" stroke="#334155" stroke-width="2"/></svg>
```

Today's material offers more dimensions that are not a company code: profit centre, segment, business area, functional area. For working out the same result under two accounting standards, it lists creating separate company codes as a path that is **not recommended** [@sapfi]. The direction is clear: the system's company carries the legal obligation, and the other questions get labels of their own on the posting.

The consequence for anyone who inherits an old system is practical. If there are 14 company codes in SAP and 5 companies on paper, don't conclude that somebody got it wrong. Ask which scenario was chosen, in which year and to answer what.

## The structure also decides who can see
Up to here, the boxes have served for adding up. They also serve to **close doors**. In one of the implementations Ajayi followed, the same structure that described the company was used to limit each person to the units they answered for; some saw one, others saw a country, a few saw everything [@ajayi2012, p. 129].

This changes the weight of each box. Putting Olinda inside Recife's plant doesn't only mix the cost: whoever has access to Recife begins to see, and perhaps to touch, the workshop's stock. Creating plant 2300 does the opposite, and in the first week somebody in Recife will ring to say that "the parts have disappeared".

Three questions avoid the surprise. *Who loses sight of something on the day of the change?* Tell that person beforehand, by name. *Who begins to see something they don't need?* Repair costs may reveal a salary in a team of two. *Who asks for access to everything "to make life smoother"?* Ask which task gets stuck without it.

There is a common deviation: creating a plant only to hide a number. The request comes as "we need to separate". If the question "separate so as to see, or so that somebody doesn't see?" is met with silence, the decision belongs to whoever is in charge, with a written reason. There are good reasons, such as a confidential negotiation. The system isn't the place to settle the others.

## Adding places and multiplying combinations
Why does one more plant bother people little, and one more sales organisation so much? Because the first enters a **sum**, and the second enters a **product**.

With $c$ plants, Sabiá maintains $c$ plants. If each sales organisation can use every channel and division, the possible sales areas are

$$ A = o \times k \times s $$

with $o$ organisations, $k$ channels and $s$ divisions. A new channel adds $o \times s$ areas, and not one. With 1 organisation, 3 channels and 4 divisions, there are 12. A fourth channel brings 4 more. A second organisation brings 12 more.

Nobody has to activate every combination, and the product is a ceiling. But each one you activate asks for conditions, customer records and somebody to maintain them. The rule of thumb: **before you create something that multiplies, look for something that adds**. A region label adds. An organisation per region multiplies.

## What the board looks at may become something you must publish
Suely compares factory and shop "without asking the balance sheet for permission". In companies with shares or bonds on the stock exchange, that internal look comes round in a curious way.

The Brazilian standard on segment information, which mirrors the international one, orders the parts of the business to be disclosed **in the way the people who decide follow them**. A segment is a component that has revenue and expenses, whose results are regularly reviewed by the chief operating decision maker, and for which there is separate information [@cpc22, item 5]. There are thresholds: in general, whatever passes 10% of revenue, of the result or of the assets goes in [@cpc22, item 13].

The standard also faces the matrix: when there are managers by product and managers by region, and the leadership looks at both, the company has to choose which set counts [@cpc22, item 10]. And if the internal organisation changes enough to change the segments, earlier periods have to be restated, unless the information doesn't exist and the cost would be excessive [@cpc22, item 29].

Sabiá has nothing on the stock exchange, and none of this binds it. The lesson is about design. **A management view created "only for ourselves" may one day be asked for with its history.** Keep the label on every posting from the first day, because nobody can invent it backwards.

# quebre
## Rosângela asks for a company and wants something else
Rosângela runs Retail's shops, of which there are now three. She writes to Abel: "I need each shop to be a company in SAP. I want to see each one's balance sheet. I needed it yesterday". That is three more closings a month, for companies that don't exist on paper.

Abel has the answer ready, the one from the rule: *a company code is for those who publish a balance sheet*. Before sending it, he picks up the table of internal prices.

Last half-year, the price of the guitars went from £1,000 to £1,200. In the example from the previous part, Retail's profit falls from £10,000 to £6,000, and Manufacturing's doubles. At the results meeting, the factory was applauded. Somebody remarked that "the shops need to respond".

**The request for a company was a request to be seen.** Rosângela can't explain with codes why the result got worse when sales went up. She thought that, with a balance sheet of her own, the truth would show.

Would it? No. The price of £1,200 would enter each shop's balance sheet in the same way. The solution she asked for would cost three closings and leave the injustice intact, with more decimal places.

The others have their reasons too. Iolanda fears three more signatures. Davi, at the factory, knows that the price went up and fears the conversation will turn into "the factory is expensive". Suely has the numbers that would explain everything and kept quiet, because nobody asked and because whoever shows the sum often takes the blame for it.

Abel sees two paths that can be defended.

**Answer by the rule.** "We don't create a company code without a registered company; the reports by plant are attached." It is correct, quick and protects the system. Rosângela learns that architecture is the place where you hear no. The next request will come from above.

**Answer what was being asked underneath.** Abel rings: "Creating the companies won't show you what you want to see. Can I bring Suely and a table, and we look at the internal price?". The meeting costs two hours, exposes the factory and may annoy whoever set the price. And Abel steps outside his own square: the price between companies belongs to accounting and tax.

He goes for the second, with a limit spoken aloud: *architecture shows the effect, and doesn't choose the price*. Each shop's result now has two lines, one at the internal price and one at factory cost. Nobody publishes the second. It is there so that the applause goes to the right place.

What is lost? The new line creates one argument a quarter between factory and shops, which didn't exist before because one of the parties didn't know. And Rosângela still doesn't have the company she asked for.

### What research says about quarrels like this
In 1983 Lynne Markus analysed a case of resistance to an information system and compared three explanations: the problem is in the people, in the system, or in the **meeting** of the two. The third, in which the system redistributes power in a particular organisation, served implementers better [@markus1983]. [aula:planilha] tells the case from the inside. The reading protects Rosângela from a label: she isn't "resisting standardisation". She noticed before the others that the design decides who appears.

Not all the evidence points the same way. Sonia Decoster heard from 213 people in a multinational, in a master's dissertation at the University of São Paulo. Despite the visibility an ERP gives to managers, they **did not feel more controlled**, and open information appeared together with more autonomy [@decoster2008]. It is a single organisation, with answers about people's own perceptions, and we read the abstract. Even so, it corrects the exaggeration: seeing more isn't always ruling more. The difference may lie in who is able to see. When only the factory understands the table, it is power. When both do, it is information.

::: exercicio Answer Rosângela in writing
Write Abel's answer to the request, in eight lines at most. The commercial director will read it too, in copy. Then say one thing Abel should agree with Suely **before** he sends it.
:::
::: solucao
One possible version: "Rosângela, I've read the request and I think it points to a real problem. Creating a company code for each shop adds three closings a month and wouldn't change what you saw in the result, because the price Manufacturing charges would enter each balance sheet in the same way. I have another proposal: look at each shop's result in two ways, at the internal price and at factory cost. Suely can bring the last half-year on Thursday. If you still need the three companies after that, I'll take the request to accounting with you. I'm not the one who decides the internal price; Iolanda decides it with the tax team, and the conversation with them comes next."

**To agree with Suely first:** whether she is willing to show the numbers, and with what care, because her name appears in the message. It is also worth agreeing that Davi hears about the meeting beforehand, and not through it.

**Marking, from 0 to 5.** Recognises the problem without irony (1). Explains with a fact why the requested solution doesn't solve it (1). Offers something with a date (1). Says what is outside your authority (1). Agreed it with the people you named (1).
:::

### Suely knew
One person is left over in this story. Suely had seen, back in April, that the internal price explained almost all of the shops' decline. She said nothing at the meeting where the factory was applauded.

It is tempting to call that an omission. Look from where she stands. The price was set by her boss's boss. The applause came from the chief executive. The last time she corrected a number in public, she heard "you could have told me before". The silence has a reason that makes sense, and a cost that falls on people who didn't know.

What ways out did she have? **Speaking up at once** puts the truth in the room and her boss against the wall. **Writing to her boss afterwards**, two lines and a table, gives him the chance to bring the correction as his own; if he files the paper away, Suely keeps the weight. **Changing the report** solves it by another road: if the monthly sheet already carried both lines, nobody would have needed courage in April.

The third is the strongest and the one that depends least on heroism. It requires someone with authority to approve the format in a **calm** month, when the new number brings nobody down. The price is patience: the shops spend one more quarter unfairly treated. There are cases in which you shouldn't wait. If the wrong number were going to decide dismissals or bonuses the following week, the conversation with the boss would have to happen that day, and in writing.

::: exercicio Two lines for the boss
Write the message Suely could have sent her boss on the afternoon of the meeting. Limit: five sentences, and only numbers that can be checked.
:::
::: solucao
One possible version: "Before today's result goes to the board, one detail that changes how it reads: the internal price went from £1,000 to £1,200 in the half-year. That alone takes £4,000 from Retail and puts £10,000 into Manufacturing in our example of 50 guitars. At factory cost, the group stayed the same. Would you like me to put that line in May's report, or would you rather present it yourself?"

**Marking, from 0 to 5.** Says why it matters now (1). Brings a fact that can be checked, and not an accusation (2). Leaves the reader a way out (1). Ends with a question that has a short answer (1).
:::

**One step up.** A principal reads every strange request about structure as a report that is missing. A director looks at her own applause: she praised the factory for a gain that came from its sister, and nobody in the room thought it safe to say so.

## A real case: ten centres live, and a third of the assets without detail
In June 2003, the space agency of the United States announced that its new financial module, built on SAP R/3, was working at the agency's **ten centres**. It was the third attempt to modernise its finances; the previous two had consumed 12 years and a reported 180 million dollars [@gao2003].

The audit office of Congress went to look. Of the 225 types of transaction that the agency itself considered critical, 120 had been tested and put live. **The other 105 were deferred** to meet the schedule. The full cost per programme still depended on an allocation structure whose design began after the system went live [@gao2003].

The finding that matters to this lesson goes deeper. Almost 11 of the 37 billion dollars in property and materials were with contractors. Their monthly reports didn't say how much of the spending was for building equipment. The agency posted everything as an expense and, from time to time, corrected it with a summary made by hand. The auditors noted that the asset module planned for later **wouldn't solve this**, because the information wasn't born with the detail needed [@gao2003].

The structure was live. What was missing, at the source, was the question that would give each expense its address. *No code recovers a detail that nobody collected.*

The agency disagreed with the conclusions, partly because of the date chosen for the examination; the auditors held their ground, recalling that the agency itself had declared the module fully operational that June [@gao2003]. When you read a case like this, keep both versions.

Nicholas Berente and Youngjin Yoo studied what people did in the following months. They began to **loosen the link** between what they did and what the system assumed, in time, in materials, in procedures and in interpretation. The authors don't treat this as sabotage: it was the way to meet two demands that contradicted each other, central control and local work [@berente2012]. In an earlier study of the same programme, they separate two endings. When the adjustment passes through a person or an intermediate system, it can reach a useful balance. When it stays in each person's **interpretation**, the system's data lose meaning [@berente2008]. Of both, we read the abstracts.

For Sabiá, the difference is concrete. If the shop uses the REPAIR storage location for something else and says so, there is a translation table. If each shop understands REPAIR in its own way, the report adds up different ideas under the same name.

## The new organisation chart doesn't fit into two weeks
Otávio takes over as commercial director. He divides the country into four regions and asks: "put all four into SAP by the 30th". He isn't wrong to want it: without that, the four managers will have neither target nor result.

Kehinde does the sum nobody has done. A **sales area** is the combination of sales organisation, channel and division [@sapestrutura]. Today there are 1 organisation, 3 channels and 4 divisions: 12 possible combinations. With four organisations, there would be **48**. Each customer who buys from more than one needs sales data in each. The documentation says what the sales organisation is for: it answers for the sale, and belongs to a single company code [@sapestrutura]. Otávio's regions answer for targets. They sell the same products, in the name of the same company, from the same price list.

So there are two things with the same name. The **system's structure** changes little, because it carries contracts, prices and history. The **organisation chart** changes when the board changes. Putting the second inside the first means redoing records for every new head.

The way out was a region label on the customer's record, with a start date. The four managers have their number on the 30th. The exchange has a price, and Kehinde tells Otávio: *a region as a label doesn't control who may sell to whom; if the regions come to have prices of their own, we come back here*.

The difficulty isn't invented by people who want to work less. Ola-Dapo Ajayi took part in six ERP implementations and analysed them in a professional doctorate. In the largest, an aluminium maker with hundreds of legal entities, what suited manufacturing got in the way of wholesale, and the configuration was **revisited again and again because of reorganisations** [@ajayi2012, p. 126, 127 and 129]. The system came from another supplier, and the author worked on the projects he studied, which he states as a limitation [@ajayi2012, p. 180]. Diane Strong and Olga Volkoff, in a three-year study of another implementation, named the two sides of misfit: sometimes the system **lacks** what the organisation needs, and sometimes it **imposes** what the organisation doesn't want. Control and roles are among the six domains in which this happens [@strong2010].

::: exercicio Talk to Otávio for 45 seconds
Record Kehinde's answer. Otávio is new, his hurry is legitimate, and he has never heard of a "sales area". You may not use a single acronym.
:::
::: solucao
One possible version: "On the 30th you'll have the result of the four regions, by manager, with targets. I'll do it by marking the region on each customer. I considered creating four separate sales structures, which is what the request says to the letter, and that would quadruple the records and would only be ready in months. What you lose with my way: the system won't stop a manager selling in another's region. If one day the regions have different prices, we redo the sum. May I go ahead like this?"

**Marking, from 0 to 5.** Starts with what he will have and when (2). Says what is lost (1). Says when you would change your mind (1). Asks for the decision from the person it belongs to (1). Take off a point for each acronym, and another for remarking that directors come and go.
:::

**One step up.** A principal keeps a short list of what changes with the board and what changes with the articles of association. A director who has recently arrived asks, before she draws her own boxes, how many times the previous boxes were redrawn and who redid the records at weekends.

## Whoever hosts you also lends you their shape
There is a quiet way to inherit a structure: joining another unit's system. In the Petrolco case, central accounting served about 200 companies. One of the options was to use the SAP already set up in the United States, where the clients were recorded in a certain way and everyone had to follow the standard [@cadili2005, p. 178 and 181]. The authors leave a question open: does whoever adopts a hosted system end up **imitating the organisation of the host**? [@cadili2005, p. 185].

Ole Hanseth, Claudio Ciborra and Kristin Braa went further when they looked at a large Norwegian company that implemented SAP in order to have more control. What they describe is drift, and effects nobody planned: the infrastructure grows by patches and escapes from the people who ordered it [@hanseth2001]. It is an essay with one case, of which we read the abstract. It balances the optimism of the single model.

## When this rule gets in the way
**When the paper changes faster than the system.** A company that buys another every month can't wait for three signatures per unit. It needs a ready-made model and a waiting area where the new unit can operate, marked as provisional.

**When the company is small.** One shop, one registration, one place: one plant and one storage location. Designing for the group you dream of being creates records that somebody maintains for years.

**When the exception is the business.** Consignment, work at the customer's premises, stock in transit. The guitar exists and isn't on any of Sabiá's shelves. Forcing a plant for each case hides the right question: *whose is it, and where is it?*

# agora
## For Monday: the sheet for opening a unit
When the next "open a plant for us, will you?" arrives, don't open the system. Open this sheet, with three people round it: accounting, operations and whoever asked.

1. **What does the person want to see or separate?** One sentence, in their own words.
2. **Whose is it?** The name of the company on paper and the site's registration. Without that, stop.
3. **Does it have its own stock, its own planning or its own cost?** Two "yes" answers point to a plant. None points to a storage location or a label.
4. **Who sells there, and through which channel?** If the channel exists already, use it.
5. **Which unit are we going to copy?** Only one from the same company. Read the result aloud: unit, place, owner.
6. **What will change within a year?** If the answer is "the board may reorganise", prefer a label with a date.
7. **Who signs, and in how many days?** A written deadline. A signature without a deadline is a veto.

Filled in for Olinda:

| Question | Answer |
|---|---|
| Wants to see | how much the workshop costs, apart from the shop |
| Whose it is | Sabiá Retail; registration requested on 12 March, to be confirmed |
| Its own | stock and cost, yes; planning, yes |
| Sells through | the shop channel; repairs go in as a service |
| Copied from | plant 2100, Recife, of the same company |
| May change | if it becomes a company of its own, the matter comes back |
| Signed by | accounting, stock and sales, in 5 working days |

Sabiá's rule asks for 15 days. Half of them were a queue for signatures. The written deadline shows whose queue it is, and that calls for care: the aim is to free the queue, and not to expose the person.

## Exercises
Companies, people, registrations and figures are fictional. Write before you open the solution.

::: exercicio 1. Basic: which unit, or none?
Choose between client, company code, plant, storage location, channel, or "a label on the posting". (a) "I want to know how much each line of guitars earns"; (b) "We're going to sell at the Sunday market from the same price list as the shop"; (c) "The factory's climate-controlled room has to appear separately in the count"; (d) "We've opened a firm in Portugal"; (e) "The interns need to make mistakes freely".
:::
::: solucao
(a) A label: it is a question about the product, which crosses places and companies. (b) Probably none: if the price list is the same, the market can be a detail on the order; it becomes a channel if it has a price, a deadline or a condition of its own. (c) A storage location: it is part of a place. (d) A company code, and a plant if there is stock there. (e) A training client.

Case (b) separates those who memorised from those who asked. One more channel multiplies records.
:::

::: exercicio 2. Basic: three movements, two balance sheets
Value is measured per plant. In May: 10 guitars go from ASSM to DONE in Tatuí; 5 guitars, at £800, go from Tatuí to Recife for £1,000 each; 5 sets of strings, at £50, go from Recife to Olinda. For each one, say by how much the stock changes in Manufacturing, in Retail and in the group after eliminations.
:::
::: solucao
**ASSM to DONE:** zero in all three.

**Tatuí to Recife:** Manufacturing loses $5 \times 800 = 4{,}000$. Retail gains $5 \times 1{,}000 = 5{,}000$. In the group, the stock is still £4,000: the £1,000 difference is profit not yet realised, and goes out in the elimination. The change is **zero**.

**Recife to Olinda:** Retail doesn't change in total; £250 passes from one plant to the other, with an accounting document. Manufacturing and the group, zero.

Whoever answered "£1,000 more in the group" added the two balance sheets without eliminating.
:::

::: exercicio 3. Intermediate: by how much the average moves
A plant has $q$ units at an average price $p$ and receives $x$ units by transfer, at the sender's price $r$. (a) Write the new average. (b) Show that it lies between $p$ and $r$. (c) Show that the company's total value doesn't change. (d) Olinda has 20 sets at £80. How many does it need to receive, at £50, for the average to reach £60?
:::
::: solucao
(a) $p' = \frac{qp + xr}{q + x}$.

(b) $p'$ is a weighted average of $p$ and $r$, with weights $\frac{q}{q+x}$ and $\frac{x}{q+x}$, both positive and adding up to 1. So it lies between the two.

(c) The sender loses $x\,r$, and the receiver gains $x\,r$. The sum is the same.

(d) $\frac{1{,}600 + 50x}{20 + x} = 60$ gives $1{,}600 + 50x = 1{,}200 + 60x$, and $x = 40$.

Notice the use: a manager who receives many transfers can "improve" her average without buying better. Before you reward it, ask where the fall came from.
:::

::: exercicio 4. Intermediate, spoken: the closing that won't close
Iolanda rings at 6 pm: "3 guitars are missing between what Manufacturing sent and what Retail received. Can you fix it in the system so that I can close?". You are the architect and you have the access to help. Answer in 40 seconds.
:::
::: solucao
One possible version: "I won't fix the number, because that difference is the only clue we have to the three guitars. What I can do now: list the month's shipments and show on which of them the sum diverges; it takes half an hour. With that, you decide whether to close with the difference recorded as pending, by your own judgement. Davi can count the shipment tomorrow at 8. Shall I ring him?"

**Marking, from 0 to 5.** Doesn't adjust it, and says why (2). Offers something that fits into this evening (1). Leaves the accounting decision with the person who holds it (1). Sets a next step with a time and a name (1). Take off two points for giving a lecture on internal control at six in the evening.
:::

::: exercicio 5. Advanced: the sum that closes by accident
Abel says: "I checked the sum of the channels against the total and it matched, so the view is right". Give an example in which the sum matches and the view is wrong. Then say which test he ought to run.
:::
::: solucao
Three stocks of the same value, 100. The first belongs to two channels ($n = 2$), the second to one ($n = 1$) and the third to none ($n = 0$). The channels add up to $200 + 100 + 0 = 300$, equal to the total. The view counts one twice and hides another.

The theorem says that the equality holds for **any** values only if $n(e) = 1$ always. With particular values, it may hold by coincidence. The test is to count $n(e)$ for each item and list those that give 0 and those that give 2 or more. Checking the total is necessary and not sufficient.
:::

::: exercicio 6. Advanced: the border in the middle of the purchase
Sabiá Retail buys 60% of a music school, a registered company of its own that sells Manufacturing's guitars. Someone proposes: "it belongs to the group, put it in as a plant of Retail's". Say what is wrong, which unit the school needs and which question is left for accounting.
:::
::: solucao
The school is another legal entity, with someone else owning 40%. As a plant of Retail's, its stock would fall on a balance sheet that isn't its own, and the other partner's share would disappear. It needs a **company code** in the system, with at least one plant, if it is going to operate in the same SAP. It can also be defended that it stays in its own system and sends only its numbers for consolidation, while the volume is small.

For accounting: does Retail **control** the school? The consolidation standard decides by control, and having more than half tends to point that way, but agreements between partners can change the answer. If it is consolidated, Manufacturing's sales to the school go into the eliminations, and the other partner's share has to appear.

The proposal's mistake was to swap "it is ours" for "it is us".
:::

::: exercicio 7. Advanced, written: the plant that hides
A manager asks for a new plant for a shed that already exists, with no stock of its own and no planning of its own. You ask why. He says: "internal audit looks at plant 2100 every week, and we'd like to work in peace". Write what you answer him, what you record and whom you take it to.
:::
::: solucao
**To him, without a sermon:** "A new plant won't take the shed out of the audit, because it sees the whole company, and a request with that reason will draw more attention. If the weekly visit gets in the way of the operation, that can be solved: I can help set up the report they ask for, so that they come once a month. Shall we talk to them together?"

**In the record of the request:** the unit requested, the lack of stock and planning of its own, the reason given, the decision. No adjectives and no suppositions.

**Whom you take it to:** whoever approves structures, along with the request, like any other. If there are signs that something is being hidden, and not only of weariness with visits, the path is the company's integrity channel. Investigating on your own isn't architecture's job, and may expose you and someone innocent.

**Marking, from 0 to 5.** Refuses the structure by the criterion, and not by morals (1). Separates legitimate annoyance from concealment, without accusing (2). Records the reason in the words that were said (1). Uses the right channel if there are signs (1).

**One step up.** A director notices that audit has become a burden to be avoided. She asks the auditor what those visits found in a year, and the manager how many hours they take.
:::

## A qualifying question: two groups become one
Sabiá joins the Curió group, a maker of tambourines. You receive:

- Curió has 9 company codes in SAP and 4 registered companies on paper.
- All Curió's shops are storage locations in a single plant, called BRASIL.
- The value of Curió's stock is measured per company code; Sabiá's, per plant.
- The two use different charts of accounts, and Curió's fiscal year ends in March.
- The finance director wants "one cost we can compare" in 90 days. Curió's director warns: "don't touch what works".

Write, on one page at most: what you ask before proposing; two proposals, with what each delivers in 90 days; what you don't promise; and how you talk to Curió's director.

::: solucao
**Questions first.** What role do the five company codes that aren't on paper play? They may be business units, from a scenario that SAP itself once taught. Was the single plant a choice or haste? Does anyone cost products or plan the production of tambourines? If so, the documentation asks for valuation per plant. Why does the year end in March?

**Proposal A: join at the top.** Both systems stay as they are. The numbers go up to a consolidation with a translation of accounts and calendar. In 90 days, the director has a comparable cost **by product line and by month**, with written reservations. The price is keeping two structures and a translation table with an owner.

**Proposal B: bring Curió into Sabiá's structure.** Four company codes, a plant per shop, value per plant, the same accounts and year. That is what allows a single controlling area, because it requires the same chart of accounts and the same fiscal year. It doesn't fit into 90 days: it means deciding what to do with stock, open orders and history. In 90 days, it delivers the approved design and **one** shop working.

**Don't promise:** a comparison by Curió shop before there are plants; an "equal" cost while one house uses a company average and the other a plant average. The example of the strings shows that the two give different numbers from the same facts.

**With Curió's director:** his sentence contains information. Ask what works, and for whom, and ask him to show you a closing. Take what you hear to the finance director, with credit to him. If the decision is B, he needs to know before the announcement what changes in his team's work, and to have a voice in the order of the shops.

**Criteria, from 0 to 10.** Asks the reason for the nine company codes before judging them (2). Ties the single controlling area to its two conditions (2). Separates what can be delivered in 90 days from what can't (2). Notices that the ways of measuring value prevent direct comparison (2). Treats resistance as a source of information, without giving in or running over it (2).
:::

## A research project that fits into a semester
**Question.** In Brazilian companies that use a group ERP, how often does the system's structure differ from the legal registration, and who discovers the difference?

**Method.** In 10 to 15 companies, compare the system's list of company codes and plants with the active registrations. Classify each difference: an old documented choice, an old forgotten choice, or a mistake. For each mistake, reconstruct who noticed it and through which report.

**Data.** Two lists per company and a one-hour interview with accounting. Ask only for codes and roots, without values.

**Threats.** Companies with problems tend to refuse. What looks like a mistake today may have been right before a reorganisation. And whoever classifies has to be blind to the version told by the company: use two people and compare.

# lembrar
## What is firm and what is a bet
**Documented:** each plant belongs to one company code; the sales area combines three units; several company codes in the same controlling area require the same chart of accounts and the same fiscal year; a transfer between valuation areas creates an accounting document. These are rules of the product, read in December 2026.

**Law and standard:** the elimination of results inside the group; ICMS not applying to a transfer between sites of the same owner, with the option of treating it as taxed; IBS and CBS along the same lines. Applying them to your case belongs to whoever signs for accounting and for tax.

**Proved here:** the sum of the groups can be trusted, for any values, only when each item belongs to exactly one; the average after a transfer lies between the two earlier ones; the group's profit doesn't depend on the internal price, in the example without taxes.

**Supported by studies, with limits:** the fit between interdependence and ERP, in 111 plants; the loosening of the link with the system, in one agency; the configuration revisited at each reorganisation, in one multinational.

**This lesson's reading:** a mistake in structure as a mistake of authority; the request for a company as a request to be seen; the dated label in place of the organisation chart.

**How far we read.** Of the 29 works in this lesson, eight were read only in the abstract or in the public preview. They support a good part of what is said here about power and loosening. Anyone who is going to cite those points should open the papers.

## What is in dispute today
**A single model for the whole group?** For: comparison, a lower cost to maintain, fewer places to go wrong. Against: Gattiker and Goodhue indicate that very different units gain less from integration, and Hanseth and colleagues show control escaping from the people who sought it. Both positions fit in the same rule: standardise what the units exchange with each other, and leave free what each one does alone.

**Does visibility free people or watch them?** Markus looks at those who lose power. Decoster heard people who didn't feel watched. The middle question is nearly always missing: who *understands* what they are seeing?

**Who should own the structure?** Accounting answers for balance sheets, operations live in the plants, sales think in channels. Giving it to one of them simplifies and blinds. Giving it to all creates a queue. Sabiá's three signatures are a middle way, and hold as long as they have a deadline.

## Open questions, and how to investigate
**How much does it cost to move a plant to another company code after two years of use?** We found no public number. A record of hours in five projects would already change the conversation, which today runs on fear or on optimism.

**Does a structure copied from the host change the organisation of whoever joins?** Cadili and Whitley asked for that study in 2005. You would need a portrait of posts and flows before and a year after, in units that joined and in units that waited.

**Do dated labels really deal with reorganisations?** It is this lesson's bet. The risk is gathering twenty labels that nobody fills in. Measure the share of postings with an empty label, six months after it was created.

## What would make this lesson change
A change in the product that allowed a plant in several company codes would bring down line 2. A new tax rule would change Iolanda's map. And a study showing that companies with many company codes in the system close faster would force a review of Abel's rule.

## Six questions to take with you
1. Whose is it, on paper?
2. Where is value measured?
3. How many groups does each item belong to?
4. Who sets the price between the companies, and who loses by it?
5. Does this change with the articles of association or with the board?
6. Who became invisible in this design?

The cello can change cupboard as many times as it likes. Before it crosses the yard, somebody has to say the name of the other school out loud.
