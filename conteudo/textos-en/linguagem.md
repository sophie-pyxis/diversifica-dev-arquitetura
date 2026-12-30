# ideia
## A homonym is a relation, and you can draw it
"The same word, two meanings" sounds like a remark about people. It can also be written as mathematics, and that helps to separate a defect from a legitimate difference.

Florian Deissenboeck and Markus Pizka studied names in code. They start with a set of names $N$, a set of concepts $C$ and a relation $R \subseteq N \times C$ that says which name is used for which concept. A name linked to more than one concept is a *homonym*. Two names that share a concept are *synonyms*. The naming system is consistent when $R$ is a one-to-one correspondence [@deissenboeck2006, p. 267-268]. Their own example of a homonym is *book*, which you can read, or do to a flight.

::: definicao Consistency within a context
Let $K$ be the set of contexts and $R \subseteq K \times N \times C$ the relation "in context $k$, the name $n$ means the concept $c$". Context $k$ is **free of homonyms** when each name has at most one concept in $k$. It is **consistent** when, in addition, each concept has at most one name in $k$.
:::

The difference between the two versions is one letter, the $k$. In the first, "book" with two meanings is a defect. In the second, "book" may be right on both sides, and the defect becomes a different one: using the name *without saying in which context*. The authors themselves note that the set of concepts holds for a scope, which may be a program, a domain or an organisation [@deissenboeck2006, p. 266]. The extension with $k$ belongs to this lesson. It puts into symbols a sentence by Eric Evans: a model, like any expression, has meaning only in a context, and so you have to state where it applies [@evans2015, p. 2].

## Ubiquitous language does not mean the language of the whole company
"Ubiquitous" means "present everywhere", and the name misleads. Evans asks the team to use the same language in diagrams, in writing, in code and above all in speech, *within a bounded context* [@evans2015, p. 4]. It is ubiquitous across activities, not across departments.

A second sentence of his is often missed: to change the language is to change the model [@evans2015, p. 4]. If the shelf team starts to say "copy" instead of "book", the class, the table and the test change with it. A glossary that changes on its own becomes the description of a system that does not exist.

And there is a third, about where the effort goes. Translating between the jargon of those who know the subject and the jargon of those who program weakens the conversation, yet neither dialect alone can serve as the common language [@evans2015, p. 3]. So a ubiquitous language is not "talking the way the customer talks". It is a third language, one that is built, in which both sides give ground.

Not every DDD book tells this part the same way. Vlad Khononov puts the weight on one side: the ubiquitous language is the language of the business, made only of business terms, and those who know the subject must feel at home in it [@khononov2021, p. 25]. That sounds like the opposite of a third language. A few pages later he grants that the work is also one of joint creation, because the knowledge of those who live the subject has gaps that only a question brings out [@khononov2021, p. 30]. Both readings fit in one rule, which is this lesson's: the *word* comes from those who live the problem, and the *precision* is built by the two sides. "Copy" already existed on the shelf. What the team added was the decision that a copy is never a work.

## Five traditions looked at the same problem
| Tradition | What it calls the problem | What it proposes |
|---|---|---|
| Human-computer interaction | people choose different words for the same thing | accept many names on the way in [@furnas1987] |
| Code quality | the same identifier for different concepts, and the reverse | one name per concept, with a dictionary watched by a tool [@deissenboeck2006] |
| Data integration | sources that use the same field with different definitions | declare the context of each source and convert [@firat2003] |
| Requirements engineering | the vocabulary of those who live the problem is unknown to those who program | record each term with what it is and what it causes [@kaplan2000] |
| Domain-driven design | a model used where it does not hold | one model per context, and translation where they meet [@evans2015] |

Two rows seem to contradict each other. Furnas wants more names, Deissenboeck and Pizka want one. The contradiction goes away when you ask **who is using the word, and what for**. Someone who is *searching* types whatever word comes to mind, and a search box that accepts a single term fails many people. Someone who is *reading* code needs to know which concept the name refers to. Both fit in the same system: many names in the search and one name in the model. This reconciliation is this lesson's reading, not a conclusion of the studies.

## A Latin American root: the language extended lexicon
Julio Cesar Sampaio do Prado Leite, of PUC-Rio in Brazil, and colleagues in Argentina treated the language of the problem as the first product of the work before "ubiquitous language" became a well-known term. In the **language extended lexicon** (LEL), each symbol has one or more names, a *notion*, which says what it is, and an *impact*, which says how it acts or what is done to it. Symbols are subjects, objects, verbs or states [@kaplan2000, p. 73-74].

Two rules govern the writing. *Circularity* asks a definition to use other symbols of the lexicon whenever it can. *Minimal vocabulary* asks for as few outside words as possible [@kaplan2000, p. 75]. The result is a networked text: if "copy" appears in the definition of "loan", the reader can reach its definition.

The impact is the part that helps most in finding boundaries. "Book: a published work" and "book: an object made of paper" may even look compatible. But "when someone takes it, the book becomes unavailable" is true on one side only. The notion disguises the conflict that the impact reveals. The same group catalogued the defects of first versions, and one of them matters a great deal here: recording as synonyms two similar symbols that are equivalent only in *part* of the problem [@kaplan2000, p. 77].

Khononov reaches the same point from the side of the defect: a glossary keeps nouns well and behaviour badly, that is, the rules and what must never happen. He suggests adding use cases or tests written as scenarios [@khononov2021, p. 29]. The lexicon's impact is an older answer to the same gap, inside the entry itself.

The subject is still alive. In 2026, researchers linked to La Plata described the lexicon as an ontology that the computer checks while it is being written, and illustrated the idea with an airline [@alcantara2026].

## A linguist's reservation
People who study languages separate two cases that engineering tends to merge. *Homonymy* is an accident of form, like the date you eat and the date in the diary. *Polysemy* is one word with different but related meanings. Ferrari and Esuli classify *argument* as polysemy: a logical proposition for one area and a dispute for another [@ferrari2019, p. 21]. "Book" as a work and "book" as a volume is polysemy too.

This lesson uses "homonym" in the broad sense of Deissenboeck and Pizka, which covers both. To the database it makes no difference. To the conversation it does: nobody is confused by homonymy, and polysemy goes unnoticed because the meanings touch. The second is the one you have to look for.

## Three things that look like homonyms and are not
A **synonym** is the mirror-image defect: "customer" and "client" with the same data and the same rules. It does not point to a boundary. It asks for a choice. But first check that the rules really are the same: Khononov warns that, most of the time, words treated as synonyms hide different concepts [@khononov2021, p. 26]. If "member" and "reader" look like the same person, ask whether every reader pays a subscription.

A **different representation** is not a homonym either. Aykut Firat, in his PhD thesis at MIT, calls it *contextual* heterogeneity when the definition is the same and the form varies, such as a price before tax in dollars or in thousands of euros. He calls it *ontological* when the definition itself changes: price before tax and price including tax [@firat2003, p. 37-39]. The first asks for a conversion. The second asks for someone who knows the rule that links the two concepts, and sometimes there is no such rule.

**Change over time** is the third case. Firat shows a company whose "revenue", in the same database, was calculated one way before 1996 and another way afterwards [@firat2003, p. 41]. One word, one area, two meanings, separated by a date. No boundary between teams solves that. The definition needs a period of validity, like a price.

What to do *after* finding the signal belongs to the neighbouring lessons: classifying and giving an owner is in [aula:contexto2], and naming the relationship between two contexts is in [aula:mapa]. When the conflict is about a number, not an entity, see [aula:semantica]. When the definition has to be formal, see [aula:ontologia].

# imagine
The greengrocer's date and the dentist's date get one point right: nobody has to win. The two words work, each in its own shop.

The comparison misleads because the two dates have nothing to do with each other. In an organisation the hard case is the opposite: the meanings are **relatives**. The catalogue's book and the shelf's book are about the same Dom Casmurro. Because they are so close, each person hears the word, understands something reasonable and does not ask. The hour of an appointment would never slip into a table of fruit. The number of volumes slips, without a sound, into a report about works.

It also hides the work of crossing over. Between the greengrocer's and the dentist's nobody translates anything. Between the catalogue and the shelf, someone has to say which work each volume belongs to, and keep that right every day.

# preveja
## We think we agree more than we do
When the question "how many books do we have?" gets 2 and 4, the first impulse is to look for the mistake. That impulse has been measured, with words far more common than those of a system.

Louis Marti and colleagues asked 1,799 people in the United States for judgements of similarity about animals or about politicians, of the kind "which is more like a finch: a whale or a penguin?" [@marti2023, p. 83-84]. Each question appeared twice. The same person repeated the answer in 88% of cases, so it was not guesswork. Two people drawn at random agreed 50% of the time [@marti2023, p. 84].

A statistical model grouped the answers into concepts. The chance that two people were in the same group was between 14% and 70% for animals and between 13% and 33% for politicians. Then came the part that matters to anyone who designs systems: across almost the whole range, people predicted that about two thirds of the others would agree with them, *whatever the real agreement was* [@marti2023, p. 87].

Disagreeing about a meaning is common. **Not knowing that you disagree** is what lets the meeting end with everyone satisfied. A speaker's own forecast is no thermometer, because it hardly moves when agreement falls.

The study has limits. It measures animals and politicians, not working vocabulary. The sample comes from paid-task platforms, only with people who are in the United States, and the authors themselves consider it homogeneous [@marti2023, p. 90]. Colleagues in one profession may agree more. The result supports asking the question, not a figure for your organisation.

## From the agreement of a pair to the agreement of a room
Suppose a word has several meanings in circulation and a share $p_i$ of people uses meaning $i$. The chance that two people drawn at random use the same one is $A = \sum p_i^2$. For $n$ people, it is $\sum p_i^n$. Usually we have some idea of $A$ only. The rest can be bounded.

::: teorema Agreement of a room from the agreement of a pair
If people are drawn independently and $A = \sum_i p_i^2$, then, for every $n \ge 2$,
$$ A^{n-1} \le \sum_i p_i^n \le A^{n/2} $$
:::

::: demonstracao
**Left side.** Write $\sum p_i^n = \sum p_i \cdot p_i^{n-1}$. This is the average of $p_i^{n-1}$ with weights $p_i$, which add up to 1. The function $x^{n-1}$ is convex for $x \ge 0$. The average of the function is at least the function of the average (Jensen's inequality), and the average of $p_i$ with weights $p_i$ is $A$. So the sum is at least $A^{n-1}$.

**Right side.** Divide each $p_i$ by $\sqrt{A}$ and call the result $q_i$. Then $\sum q_i^2 = 1$, each $q_i \le 1$ and, for $n \ge 2$, $q_i^n \le q_i^2$. Adding up, $\sum q_i^n \le 1$, that is, $\sum p_i^n \le A^{n/2}$.
:::

```python rodar
def all_equal(shares, people):
    return sum(p**people for p in shares)


words = {
    "one meaning dominates": [0.8, 0.1, 0.1],
    "two strong meanings": [0.5, 0.5],
    "five equal meanings": [0.2] * 5,
}
print("people in the room:   2      3      5      8")
for name, shares in words.items():
    row = [all_equal(shares, n) for n in (2, 3, 5, 8)]
    print(f"{name:22}" + "  ".join(f"{100 * x:4.1f}%" for x in row))

print("bounds for 5 people, knowing only the agreement of a pair:")
for pair in (0.14, 0.50, 0.70):
    print(f"  pair {pair:.2f}: between {pair**4:.4f} and {pair**2.5:.4f}")
```

Read the second row of the table. A pair agrees half the time. In a room of five, agreement among everyone falls to 6%. The shares are made up, but the bounds hold for any shares. Even with a pair that agrees 70% of the time, the top of the study's range, five people share the meaning in at most 41% of cases. The more areas in the meeting, the less silence means agreement.

The independence assumption is strong. People who have worked together for years are not drawn at random. The model fits best the first meeting between areas, which is the very one that settles the names of the tables.

# rodar
## Finding contexts is colouring a map
In this lesson's challenge, the list shows words with more than one meaning. The next step is missing: given several areas and several words, **how many contexts are needed**, at the least?

Draw one point per area. Link two areas when they use some word with different meanings. A context free of homonyms is a group of areas with no link between them. Dividing the areas into contexts is painting the points so that linked points have different colours, one colour per context.

::: teorema The minimum number of contexts
Suppose each area uses each word with a single meaning. The smallest number of homonym-free contexts that covers all the areas is the smallest number of colours that paints the conflict graph without repeating a colour on linked points.
:::

::: demonstracao
A group of areas has a homonym when there are one word and two meanings in use within the group. Since each area has only one meaning per word, those two meanings come from two different areas, and those areas are linked in the graph. In the other direction, if two areas in the group are linked, the word that links them is a homonym in the group. So "free of homonyms" and "no link inside the group" are the same condition. A division into $k$ valid contexts is exactly a painting with $k$ colours, and the minimum of one is the minimum of the other.
:::

```python rodar
from itertools import product

meaning = {
    "catalogue": {"book": "a work", "title": "name of the work"},
    "shelf": {"book": "a volume", "reader": "who borrows books"},
    "lending": {"book": "a volume", "reader": "who borrows books"},
    "events": {"reader": "who reads aloud", "title": "name of the work"},
    "purchasing": {"book": "a line on the invoice", "title": "name of the work"},
}
areas = list(meaning)


def clash(a, b):
    return [w for w in meaning[a] if meaning[b].get(w, meaning[a][w]) != meaning[a][w]]


conflicts = {(a, b): clash(a, b) for a in areas for b in areas if a < b and clash(a, b)}
for pair, words in conflicts.items():
    print(" x ".join(pair), "->", ", ".join(words))


def divisions(k):
    valid = set()
    for colours in product(range(k), repeat=len(areas)):
        colour = dict(zip(areas, colours))
        if all(colour[a] != colour[b] for a, b in conflicts):
            groups = [tuple(a for a in areas if colour[a] == c) for c in range(k)]
            valid.add(tuple(sorted(g for g in groups if g)))
    return sorted(valid)


for k in (1, 2, 3):
    found = divisions(k)
    print(f"up to {k} context(s): {len(found)} division(s)")
for division in found:
    print("  ", " | ".join(" + ".join(g) for g in division))
```

There are five areas and three words. One context will not do, nor will two. With three, **two** equally good answers appear: events can live with purchasing or with the catalogue. The words do not break the tie.

```svg alt="Graph of five areas. Catalogue, shelf, lending and purchasing are linked by clashes of meaning, except shelf with lending. Events is linked only to shelf and lending, and has a dashed border" legenda="Each red line is a disputed word. Linked areas cannot share a colour. Events is dashed because it accepts the yellow of the catalogue or the green of purchasing: language does not decide."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M200 34L68 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 34L332 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 34L200 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M68 125L200 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 125L332 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M68 125L200 216" stroke="#fb8b8b" stroke-width="2.5"/><path d="M332 125L200 216" stroke="#fb8b8b" stroke-width="2.5"/><rect x="145" y="16" width="110" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="200" y="40" font-size="16" fill="#e6edf3" text-anchor="middle">catalogue</text><rect x="10" y="107" width="116" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="68" y="131" font-size="16" fill="#e6edf3" text-anchor="middle">shelf</text><rect x="274" y="107" width="116" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="332" y="131" font-size="16" fill="#e6edf3" text-anchor="middle">lending</text><rect x="148" y="107" width="104" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="200" y="131" font-size="16" fill="#e6edf3" text-anchor="middle">purchasing</text><rect x="145" y="198" width="110" height="36" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="3" stroke-dasharray="7 5"/><text x="200" y="222" font-size="16" fill="#e6edf3" text-anchor="middle">events</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">shelf and lending share one colour</text></svg>
```

## What the model teaches about the method
**Language forbids; it does not choose.** It says who cannot stay together. Who *should* stay together comes from somewhere else: from rules that change at the same time, from data saved together, from the team that exists. "Events + purchasing" is valid in the graph and odd in the library. Khononov says so without a graph: the consistency of the language shows the largest possible context, and dividing further is a design decision, paid for in integration [@khononov2021, p. 37-38].

**The graph sees only what was asked.** Purchasing and events have no conflict because the only word they share is "title". Ask about "supplier" and one may appear. A graph with few links may be a sign of harmony or of a short interview.

**One wrong link costs one context.** If the shelf people and the lending people describe the same volume in different words, a list that compares text creates a false conflict, and the minimum goes up. That is why comparing meanings needs people, even when the counting is done by a program.

**With many areas, no general shortcut is known.** Any graph can appear: invent a new word for each link, with one meaning at each end. So deciding whether three contexts are enough is as hard as deciding whether any given graph can be painted with three colours, an NP-complete problem [@beigel2005]. In practice this is no cause for alarm, because ten or twenty areas fit in a well-made exhaustive search. It is a vaccine against the tool that promises the optimal division of an entire company.

::: experimento Try it again with your own words
Replace the `meaning` dictionary with three areas and five words from your own work. Fill in each cell with the answer the person gave, and only then run it. Compare the number of contexts with the number of systems that exist today. If the graph asks for three and there is only one system, look inside it for a table with columns that half the areas never fill in.
:::

# linhas
## The mistake the database accepts without complaint
The example counts different things in its last two lines and shows it, because the labels were written. Remove the labels and the mistake goes through. Here, a shop records the price before tax, and a workshop records it with 10% tax. Both columns are called `price` and have the same type.

```sql rodar
create table shop (day integer, price decimal(8, 2));
create table workshop (day integer, price decimal(8, 2));
insert into shop values (1, 100.00), (2, 200.00);
insert into workshop values (1, 110.00), (2, 220.00);

select 'blind sum' as sum_made, sum(price) as total
from (select price from shop union all select price from workshop)
union all
select 'all before tax', sum(before_tax)
from (
    select price as before_tax from shop
    union all
    select cast(price / 1.10 as decimal(8, 2)) from workshop
)
order by total desc;
```

The blind sum gives 630, the sum with a single meaning gives 600, and both queries end well. The type `decimal` guarantees that these are numbers. Nothing in the table guarantees that they are numbers *of the same thing*. Whoever writes `price_with_tax` puts into the name the information that the type does not carry.

This happens with careful people's data. In Firat's thesis, two commercial financial databases were compared for the same companies. The variation recorded was 20% in net sales and 40% in the number of employees [@firat2003, p. 36]. Part of it came from including or leaving out temporary staff and people who work for subsidiaries [@firat2003, p. 40]. Neither database was wrong. One example in the thesis could have come from this lesson: in one source, "customers" adds up end customers and distributors; in another, it adds up end customers and *prospective* customers [@firat2003, p. 40].

## Translating is a function, and it has a direction
When two contexts need to talk to each other, someone writes a translation. It is worth asking what it loses.

::: teorema There and back
Let $A$ and $B$ be the sets of things each context can name, and $f: A \to B$ the translation. There is a translation back $g: B \to A$ with $g(f(a)) = a$ for every $a$ if, and only if, $f$ never takes two different things to the same one.
:::

::: demonstracao
If $f(a) = f(a')$ and $g$ exists, then $a = g(f(a)) = g(f(a')) = a'$. So $f$ does not merge different things. In the other direction, if $f$ does not merge, each $b$ that came from $A$ came from a single $a$, and we define $g(b)$ as that $a$. For any $b$ that did not come from $A$, choose any value.
:::

In the library, volumes 101, 102 and 103 all go to the work Dom Casmurro. From the shelf to the catalogue there is a function. From the catalogue to the shelf there is not: "the work Dom Casmurro" does not say *which* volume. That is why the single `Book` class breaks at `on_loan`, and the defect has a predictable direction: storing on the coarse side a fact that exists only on the fine side.

The practical rule is to ask, for each field, **on which of the two sides it has a single value**. The author has a single value per work. The folded page, per volume. The due date, per volume and per reader at the same time, and that warns you that a third concept is missing, the loan.

## From the interview to the code, in five steps
**1. Collect sentences, not definitions.** Ask "tell me what happens when a book comes back". The definition comes out polished; the sentence brings the verbs. It is the difference between notion and impact in the extended lexicon.

**2. Write the word with its area beside it.** `book@shelf`, `book@catalogue`. The ugly mark forces you to decide whose sentence it is. It is a mark for the notebook, not a class name. Khononov criticises taking the prefix into the code: nobody talks like that, and two models side by side invite mistakes [@khononov2021, p. 35]. In the code, the module boundary is what states the area.

**3. Test it with a question that separates.** "If a reader takes one, how many are left?" A good question has a different answer for each meaning. If every question gives the same answer, there is only one meaning, spoken in different accents.

**4. Give the sentence back.** State the rule in your own words and let the person correct you. Do not ask "do you agree?": the research on concepts showed that the feeling of agreement barely follows the agreement [@marti2023, p. 87].

**5. Take the name into the code on the same day.** Class name, column and test. If the name sounds odd out loud, go back to step 1. Evans asks those who know the domain to object to awkward terms, and those who program to watch for ambiguity [@evans2015, p. 3].

## Three kinds of boundary, and a dictionary settles only one
Paul Carlile proposed, in 2004, that passing knowledge between groups runs into three boundaries, each more demanding. At the *syntactic* one, you transfer. At the *semantic* one, you translate. At the *pragmatic* one, knowledge has to be transformed, and practical and political mismatches appear [@carlile2004]. Applying it to the library is this lesson's work:

| Boundary | How it shows | What settles it |
|---|---|---|
| syntactic | one area sends the date as 03/04, the other reads 4 March | an agreed format |
| semantic | "available" means holding the work or having a volume free | two words and a translation |
| pragmatic | if "available" starts to leave out reservations, one manager's indicator gets worse | a talk with whoever decides, and a trade |

Much arguing about vocabulary belongs to the third row dressed up as the second. If two people already understand both meanings and the argument goes on, the dictionary does not help. Someone will lose something by the choice, and that needs to be said out loud.

```svg alt="Four volumes on the left and two works on the right. Volumes 101, 102 and 103 point to Dom Casmurro, and 104 points to Quarto de Despejo" legenda="From left to right, each volume reaches a single work. On the way back, Dom Casmurro would have three destinations, so the translation does not exist."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="78" y="26" font-size="16" fill="#6aaeff" text-anchor="middle">volume</text><text x="318" y="26" font-size="16" fill="#facc15" text-anchor="middle">work</text><rect x="36" y="42" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="66" font-size="16" fill="#e6edf3" text-anchor="middle">101</text><path d="M122 60L236 104" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 60L236 104"/></circle><path d="M236 104l-11 -5v10z" fill="#a9b7c6"/><rect x="36" y="86" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="110" font-size="16" fill="#e6edf3" text-anchor="middle">102</text><path d="M122 104L236 104" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 104L236 104"/></circle><path d="M236 104l-11 -5v10z" fill="#a9b7c6"/><rect x="36" y="130" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="154" font-size="16" fill="#e6edf3" text-anchor="middle">103</text><path d="M122 148L236 104" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 148L236 104"/></circle><path d="M236 104l-11 -5v10z" fill="#a9b7c6"/><rect x="36" y="186" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="210" font-size="16" fill="#e6edf3" text-anchor="middle">104</text><path d="M122 204L236 204" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 204L236 204"/></circle><path d="M236 204l-11 -5v10z" fill="#a9b7c6"/><rect x="240" y="80" width="152" height="48" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="316" y="110" font-size="16" fill="#e6edf3" text-anchor="middle">Dom Casmurro</text><rect x="240" y="180" width="152" height="48" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="316" y="200" font-size="16" fill="#e6edf3" text-anchor="middle">Quarto de</text><text x="316" y="219" font-size="16" fill="#e6edf3" text-anchor="middle">Despejo</text><text x="316" y="152" font-size="15" fill="#fb8b8b" text-anchor="middle">which volume?</text></svg>
```

## "Arrived" when? One call, two clocks
The third row of the table deserves a whole scene, because it decides whether separating the meanings ever leaves the page. The scene is composite and fictional, with made-up numbers.

Four towns share an ambulance service. The contract says: "for 75% of serious calls, the ambulance arrives within 12 minutes". Here is one call, on a Tuesday:

| Time | What happened |
|---|---|
| 14:02:10 | the telephone rings |
| 14:03:25 | the control room confirms the address |
| 14:04:40 | the ambulance leaves |
| 14:13:50 | it stops at the building's gate |
| 14:17:05 | the crew is at the patient's side |

By the control room's rule, which counts from the confirmed address to the gate, it took 10 min 25 s. Target met. For the daughter who rang, it took 14 min 55 s, from the first ring until somebody knelt beside her mother. Target missed.

Thaís has been asked to create the `arrival` field in a new system. She works out the month again with both clocks, using the crews' paper forms. There were 410 serious calls. On the first clock, 338 are within 12 minutes: 82%. On the second, 213: 52%. The contract asks for 75%.

### Nobody is lying
**Nilton** coordinates the crews on the road. The clock at the gate measures what he controls. A broken lift, a porter who will not open up and a narrow staircase are not his, and the penalty in the contract would cost him an ambulance.

**Zoraide** runs the control room. She knows there is a gap after the gate, and once wanted to measure it. To do so, somebody in the crew would have to touch a screen at the worst second of the call, wearing gloves.

**The towns** signed "arrives" and pictured the patient. Nobody asked which door was meant, and the contract is three years old.

Thaís discovers the size of the word when she suggests, in a meeting, renaming the field to `arrival_at_gate`. The room goes cold. Nilton asks: "who asked for this?". The current name is no oversight. It is the place where a disagreement was stored so that everyone could go on working.

### What happened somewhere that counted this way
Gwyn Bevan and Richard Hamblin studied the British target of reaching 75% of life-threatening calls within 8 minutes. The official definition stopped the clock when the vehicle arrived at the scene. In practice, different services started the clock at different moments, and the share of calls classed as life-threatening varied fivefold from one to another [@bevan2008, sections 3.4 and 4.1]. Where a poor result turned into a public rating, a fresh analysis of the data found times "corrected" by hand in about a third of the services [@bevan2008, section 3.5].

The same article blocks the hasty conclusion that the target was worthless. The most glaring corrections would explain at most 6 points of the result, and the improvement reached 20 [@bevan2008, section 3.5]. The target sped ambulances up **and** put pressure on clocks. The British case is public and large, and reading it across to Thaís's four towns is our own step.

### Two names, and the order in which you tell people
Changing what the word means overnight would turn 82% into 52% in the middle of a contract. Keeping the short word lets the new system assert something the patient's daughter knows to be false. Thaís proposes three steps.

1. Two fields, `stopped_at_scene` and `patient_contact`. There is no `arrival` in the system.
2. The current contract goes on being measured by the first, with its full name in the report: "from confirmed address to stopping at the scene".
3. The second is measured for three months, with no target and no penalty, on a single button. The crew presses it when they can, and any delay in pressing is noted too.

The hardest part is still missing: who tells the towns, and when. Nilton wants to wait for the three months. Zoraide thinks that, if a newspaper finds out first, nobody will believe the intention was good. She writes the same day. It is costly: one mayor calls it a confession, and the renewal of the contract is delayed. For weeks, Nilton speaks to Thaís no more than he has to.

In the third month something turns up that neither clock showed by itself. Between the gate and the patient the median is 2 min 40 s, and in one group of buildings it goes past 6. The crews agree on access with the porters. It was the first time those minutes had belonged to anybody.

::: exercicio The note that goes with it
Write the note, six sentences at most, that goes with the first report carrying both fields. It will be read by the town halls, which have never seen the second number.
:::
::: solucao
One version: "Until today, 'arrival' in this report meant the ambulance stopping at the address. By that measure, the one in the contract, 82% of serious calls were within 12 minutes in March. We now also measure contact with the patient, counted from the first ring of the telephone: 52%, in an estimate made from the crews' forms. The service has not got worse; what changed is what we can see. The second number has no target yet, and we will propose one in July, with three months of data. If anybody publishes either of them, please use its full name."

**Marking, from 0 to 5.** Says what the word used to mean (1). Gives both numbers, each with its own start and end (1). Neither buries the 52% at the end nor blames those who counted the other way (1). Tells a decline apart from a change of measure (1). Says what happens now, and when (1).
:::

**One step up.** Faced with a word that chills the room, a principal stops proposing names and asks what has been signed with it. Whoever runs one of the towns recognises their own signature: the 12-minute target was announced without saying from which instant to which instant. Each side chose, in good faith, the clock on which it could stand, and the choice looked like a trick only three years later.

# quebre
## The defect grows in silence: a case told by those who lived it
The `Book` class with everything in it is born of good intentions. Deissenboeck and Pizka tell how the same defect settled in little by little, in a project of theirs with 13,000 lines. The program compared *lines* of code. Later it moved on to comparing *units*, and many names went on saying `line`. For months that was only a synonym, with no great harm. Then line comparison came back, as an option. Now `line` meant a line in one place and a unit in another. The people working there no longer understood the original meaning in many passages, and began to invent names for both concepts. The clean-up was large and, when the article came out, unfinished [@deissenboeck2006, p. 274].

Notice the sequence. Nobody *created* a homonym. Someone left a synonym for later, and the old concept returned. It is an account of a single project, told by its authors, and it counts as a mechanism, not as a statistic. The rule that comes out of it is concrete: rename when the concept changes, even if it seems to make no difference today.

## What a clear name is worth: what has been measured
Johannes Hofmeister, Janet Siegmund and Daniel Holt asked 72 C# professionals to find defects in snippets with three styles of name: words, abbreviations and letters. With words, they found on average 19% more defects per minute. Between abbreviations and letters there was no significant difference [@hofmeister2017, p. 7-8].

Read the experiment closely before you use it in an argument:

- the effect is small to medium ($d_z = 0.32$), in functions of 15 lines [@hofmeister2017, p. 8-9];
- 135 people finished, and 63 records were left out under quality criteria [@hofmeister2017, p. 3];
- the sample is of professionals in Germany, and no participant who identified as a woman remained in the final set [@hofmeister2017, p. 9];
- the authors themselves point to an earlier result, by Dawn Lawrie and colleagues, in which abbreviations came close to words, and explain the difference by the way of abbreviating: `isPriNum` keeps more of the word than `rqs` does [@hofmeister2017, p. 9].

The result supports "use words". It does **not** support "use the words of the business", or "separate the meanings", because the experiment did not compare that. The distinction matters: ubiquitous language is often defended with studies of readability, which measure something else.

And ubiquitous language itself? The review by Ozan Özkan and colleagues found it among the most used patterns in the 36 studies analysed [@ozkan2025, p. 29]. The same review notes that 17 of those studies report no concrete evaluation metric at all [@ozkan2025, p. 20]. What we have is a widely adopted practice, with favourable accounts and little measurement of its separate effect.

## Can a machine find the homonyms?
Alessio Ferrari and Andrea Esuli trained a word model for each area, on Wikipedia text, and compared the neighbours of each term. The word *argument* appeared next to *proposition* and *truth* in computing, and next to *opinion* and *criticism* in medicine [@ferrari2019, p. 21]. *Formula* appeared next to logic in computing and next to racing teams in sport [@ferrari2019, p. 23].

The evaluation compared the machine's ranking with the ranking made by people, on a scale where 0.5 is no better than chance. The best scenario reached 0.88. The average was 0.63 against the authors' scores and 0.49 against those of people hired online, in other words, the same as chance [@ferrari2019, p. 24].

The most instructive detail lies in the agreement among the people themselves. In the second group, Cohen's kappa, an index that discounts chance, was 0.09 [@ferrari2019, p. 25]. Almost none. The authors report that *ion* was marked as the same in electronics and in medicine by people who knew neither area, and conclude that the evaluation should have involved domain experts [@ferrari2019, p. 26]. This holds for your company too: someone outside both areas **does not see** the difference. Asking a neutral person to write the glossary alone is asking them not to find the homonyms.

Vaibhav Jain and colleagues, of Delhi Technological University, criticised the method for looking only at the neighbourhood: proper names such as *Michael* came out as highly ambiguous, because the neighbours change and the meaning does not. They align the models of the areas in a common space, and proper names drop down the list. The comparison they published is qualitative, and an evaluation with figures was left for later [@jain2019, p. 3-6].

One limit does not depend on the algorithm. The training texts are public and general. The difference between "available" in the catalogue and "available" on the shelf of *your* library is not in Wikipedia.

## And with large language models?
Tobias Eisenreich, Husein Jusic and Stefan Wagner tested, at a German file-transfer company, a five-step script that begins with the ubiquitous language, using three commercial models. The glossary was one of the parts that worked well, and the *questions* the model asked about the terms were praised. The reservations are useful too: some terms came out too generic, and others sounded artificial beside the way the team talks [@eisenreich2026, p. 4].

The evaluation heard three experts from the same company [@eisenreich2026, p. 4]. It is an indication, not proof. The authors warn that small errors in the first step build up in the following ones [@eisenreich2026, p. 7]. This lesson adds a risk: a fluent glossary, written without anyone discussing it, produces exactly the illusion of agreement seen in the prediction part.

## When separating was the mistake
::: limite Not every accent is a boundary
Separating has a price: a translation to write, test and maintain, and a new chance for the two sides to drift apart. The sign that you separated too much is a translation that copies field by field, with the same names. Before you divide, require the difference to show up in a **rule** or in a **life cycle**, and not only in the vocabulary. Work and volume pass the test: the work is never lent, and the volume is.
:::

The opposite mistake has a reasonable defence. Stefan Tilkov, who advises against adopting a single data model for a whole company, recognises why it appeals: converting between models looks like waste, and standardising looks sensible. His objection is about the process. Everyone insists on their own attribute, and the result is a model full of optional fields that nobody likes [@tilkov2015]. It is the opinion of an experienced consultant, with no measurement. In this search we did not find a study that compares the two choices with data.

# agora
::: exercicio Synonym, homonym, form or validity
Classify each pair and say what to do. (a) Sales says "order", and logistics says "request", with the same data and rules. (b) "Weight" in grams in one system and in kilos in another. (c) An "active student" is one who has paid, for finance, and one who has attended in the last 30 days, for the course office. (d) Until March, "delay" counted calendar days; since April, it has counted working days.
:::
::: solucao
(a) Synonym. Choose one word and rename.

(b) The same definition in a different form, Firat's contextual heterogeneity. Convert on the way in and put the unit in the name or in the type.

(c) Homonym, with different definitions. A student may be active in one sense and not in the other, and no sum links the two. Give them two names, "paid up" and "attending", and show both numbers with a label.

(d) Change over time. It is still a single word, with two periods of validity. Keep the start date of the rule and work out each delay with the rule that held on the day. A chart that crosses April has to say so.
:::

::: exercicio How many contexts
Four areas, A, B, C and D. The conflicts are A with B, B with C, C with D and D with A. How many contexts are needed? How many minimal divisions are there? And what if A and C also come into conflict?
:::
::: solucao
The graph is a square. Two colours do it, alternating: {A, C} and {B, D}. It is the only minimal division, because A's colour forces the colours of B and D, which force the colour of C.

With A and C in conflict, A, B and C are linked two by two and ask for three contexts. D conflicts with A and with C, but not with B. So D goes with B: {A}, {C}, {B, D}. Again there is only one minimal division.
:::

::: exercicio Where each field lives
A health centre has the words "vaccine" (the one in the schedule) and "dose" (the one given to somebody). Say where these live: manufacturer, recommended age, date given, batch, minimum interval between doses. Which translation between the two contexts exists, and in which direction?
:::
::: solucao
Ask on which side each field has a single value. Recommended age and minimum interval have a single value per vaccine in the schedule. Date given and batch, per dose. Manufacturer is a trap: if the schedule accepts more than one, it varies between doses of the same vaccine and lives with the dose, or with the batch, which may deserve to be a concept of its own.

The translation goes from the dose to the vaccine, because each dose is of one vaccine. The way back is not a function: "such-and-such a vaccine" does not point to a dose. A question from the schedule, such as "is this child up to date?", has to look at the doses *through* the translation.
:::

::: exercicio Is the bound reached?
The theorem of the room says that $A^{n-1} \le \sum p_i^n \le A^{n/2}$. Find shares for which the left side becomes an equality. Can the right side become an equality with $A < 1$ and $n > 2$?
:::
::: solucao
**Left.** With $m$ equal meanings, $p_i = 1/m$. Then $A = 1/m$ and $\sum p_i^n = m \cdot m^{-n} = m^{-(n-1)} = A^{n-1}$. For a given $A$, the worst case is having no dominant meaning.

**Right.** No. Equality requires $q_i^n = q_i^2$ for every $i$, that is, each $q_i$ equal to 0 or 1. Since $\sum q_i^2 = 1$, only one of them is 1, and a single share is different from zero. The shares add up to 1, so that share is 1 and $A = 1$. For $A < 1$ the bound is only approached: with $p_1$ close to $\sqrt{A}$ and the rest divided into many small parts, the contribution of the rest fades as the number of parts grows.
:::

::: exercicio Qualifying-exam level
A colleague proposes: "A context is a group of areas in which *every* shared word has the same meaning. I will merge groups two at a time, whenever there is no conflict between them, until no more merging is possible. That finds the minimum number of contexts." Show that the definition is right and that the procedure can be wrong by as much as you like.
:::
::: solucao
The definition matches "free of homonyms", by the theorem: a conflict in a group always shows up in a pair.

The procedure can stop early. Take $m$ areas $a_1, \ldots, a_m$ and $m$ areas $b_1, \ldots, b_m$, with a conflict between $a_i$ and $b_j$ whenever $i \ne j$. Two contexts do it: all the $a$ and all the $b$. But $a_1$ and $b_1$ have no conflict, and the procedure may start by merging those two, then $a_2$ with $b_2$, and so on up to $a_m$ with $b_m$. Now $\{a_1, b_1\}$ and $\{a_2, b_2\}$ cannot merge, because $a_1$ conflicts with $b_2$. The same holds for any two groups. It stops at $m$, and the optimum is 2.

The lesson for the method: the order in which you visit the areas changes the boundaries you find. Start from more than one place.
:::

## A research plan that fits in a month
**Question.** In an organisation, do the words that people in different areas define differently appear in more defects than the others?

**Method.** Choose ten nouns that are frequent in the code. Ask two people from each area, separately, for one sentence of notion and one of impact, and for a forecast of how many colleagues would answer the same. Two assessors *who know the areas* mark "same meaning" or "different meanings" without knowing whose sentence it is, and you work out the kappa between them. Then count, in a year of defect records, how many mention each word, dividing by the number of files in which it appears.

**Threats to validity.** Frequent words have more meanings and more defects, and dividing by files corrects this only in part. Ten words are few: treat the result as a case study. And asking already changes the language, so collect the definitions before you mention the aim.

# lembrar
::: debate One language or several?
**One per concept.** Deissenboeck and Pizka show that a mixture of homonyms and synonyms forces the reader to consider every possible concept of every synonym of the name [@deissenboeck2006, p. 267-268].

**One per context.** Evans argues that several models are inevitable in large projects, and that the harm comes from combining code built on different models [@evans2015, p. 2].

**A firm part, and the rest free.** Rashidah Kasauli and colleagues use the notion of a *boundary object*, created by Susan Leigh Star and James Griesemer: something plastic enough for each group to use in its own way and robust enough to keep its identity across groups [@kasauli2020, p. 2]. With practitioners from four large engineering companies, they put together a catalogue of such objects, from user stories to standards [@kasauli2020, p. 3-8].

The three positions answer different scales. Inside one team's code, the first is right. Between teams, the second. And whatever crosses the boundary, such as the code of the work, the label and the data contract, works as a boundary object: a few firm fields, and plenty of freedom around them. Firat gives the technical version of this choice: you can put everything in the common definition or leave everything in the context of each source, and both extremes are poor. He prefers a generic common definition, with the detail in the context [@firat2003, p. 42].
:::

::: aberto Can a ubiquitous language be measured?
A 2026 study classified 2,502 public repositories that use domain-driven design. The authors warn that mining code finds the *artefacts*, but not the process of agreeing on the language, which happens in conversations outside the repository [@ozkan2026, p. 39]. A quarter of the projects (25.3%) do not even make clear, in their description, which business they serve [@ozkan2026, p. 31].

**How to investigate.** Question: does the distance between the words of the conversations and those of the code predict rework? Data: authorised transcripts of meetings and the code from the same period. Method: compare the two vocabularies month by month, and see whether the distance in one month precedes the fixes in the next. Threat: transcribing changes what people say, and more mature teams have both things better for other reasons.

**What would change this lesson's conclusion.** An experiment in which teams with a single model and teams with separate models made the same sequence of changes, with equal results, would show that the cost of translation cancels the gain.
:::

::: aberto Meanings change over time
Firat left heterogeneity over time as future work in 2003 [@firat2003, p. 43]. More than twenty years later, the review by Chenxing Zhong and colleagues, with 34 studies and 63 practitioners consulted, still finds wide variation in how domain-modelling artefacts are understood, and asks for more support in acquiring and *managing* that knowledge [@zhong2024].

What is missing is a cheap way to notice that a word has begun to split **before** the defect appears. One candidate, suggested by this lesson, is to watch optional columns: when half the rows leave a field empty, there may already be two concepts in the same table. **How to test it:** take repositories that split one class into two and see whether the share of empty values rose in the months before, against similar classes that did not split. **Threat:** fields are also left empty because nobody likes filling in forms.
:::
